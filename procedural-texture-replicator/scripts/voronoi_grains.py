"""voronoi_grains.py - COMPRESSED flat aggregate surface: emitter seeds -> every grain grows to its neighbour, a thin gap stays.

Physical idea (Jayson, 2026-10-22): an emitter drops grains into a 600x600 box and the slab is pressed flat. Pressed grains
fill the space up to a thin cement gap, never overlapping, never stacking, never touching. That is a Voronoi tessellation of
the seed points with every cell shrunk by a constant gap. Each cell = one flat-topped angular grain.

  python voronoi_grains.py --out patch.npz --W 50 --H 50 --cell 0.62 --gap 0.05 --seed 1 [--fines 0.35]
     W,H, cell (mean grain pitch), gap (clear gap between neighbours, total) in mm
     fines = share of seeds dropped in a second, denser pass (gives the many-fines / few-coarse mix)
Writes npz: verts (N,2) mm, face_start, face_len, tone (per grain 0..1), area (mm2), W, H.
"""
import argparse, numpy as np
from scipy.spatial import Voronoi

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True); ap.add_argument("--W", type=float, default=50); ap.add_argument("--H", type=float, default=50)
ap.add_argument("--cell", type=float, default=0.62); ap.add_argument("--gap", type=float, default=0.05)
ap.add_argument("--seed", type=int, default=1); ap.add_argument("--fines", type=float, default=0.35)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
W, H = a.W, a.H
n = int(W * H / (a.cell ** 2))
nf = int(n * a.fines)
pts = np.concatenate([rng.random((n - nf, 2)) * [W, H],
                      # fines: clustered near existing seeds -> small cells between bigger ones
                      (rng.random((nf, 2)) * [W, H])])
m = 3.0                                                     # mirror margin so border cells are closed
ext = np.concatenate([pts, pts[pts[:, 0] < m] * [-1, 1], np.c_[2 * W - pts[pts[:, 0] > W - m][:, 0], pts[pts[:, 0] > W - m][:, 1]],
                      pts[pts[:, 1] < m] * [1, -1], np.c_[pts[pts[:, 1] > H - m][:, 0], 2 * H - pts[pts[:, 1] > H - m][:, 1]]])
vor = Voronoi(ext)
V, FS, FL, A = [], [], [], []
half = a.gap / 2.0
for i in range(len(pts)):
    reg = vor.regions[vor.point_region[i]]
    if not reg or -1 in reg: continue
    poly = vor.vertices[reg]
    # order CCW around the seed
    c = poly.mean(0); ang = np.arctan2(poly[:, 1] - c[1], poly[:, 0] - c[0]); poly = poly[np.argsort(ang)]
    # shrink: move every edge inward by gap/2 (offset polygon), via intersecting the shifted edge lines
    k = len(poly); nv = []
    for j in range(k):
        p0, p1, p2 = poly[j - 1], poly[j], poly[(j + 1) % k]
        d1 = p1 - p0; d2 = p2 - p1
        n1 = np.array([-d1[1], d1[0]]); n2 = np.array([-d2[1], d2[0]])
        n1 /= np.linalg.norm(n1) + 1e-12; n2 /= np.linalg.norm(n2) + 1e-12
        a1 = p0 + n1 * half; a2 = p1 + n2 * half
        M = np.array([d1, -d2]).T
        try: t = np.linalg.solve(M, a2 - a1); nv.append(a1 + d1 * t[0])
        except np.linalg.LinAlgError: nv.append(p1 + (n1 + n2) * half)
    nv = np.array(nv)
    ar = 0.5 * np.sum(nv[:, 0] * np.roll(nv[:, 1], -1) - np.roll(nv[:, 0], -1) * nv[:, 1])
    if ar <= 0.0004:                    # cell smaller than the gap: no grain there (cement only)
        continue
    # keep cells inside the box only (border grains clipped by the box wall are dropped)
    if nv[:, 0].min() < 0 or nv[:, 1].min() < 0 or nv[:, 0].max() > W or nv[:, 1].max() > H: continue
    FS.append(len(V)); FL.append(len(nv)); V.extend(nv.tolist()); A.append(ar)
V = np.array(V); FS = np.array(FS); FL = np.array(FL); A = np.array(A)
tone = np.clip(rng.beta(3.0, 2.2, len(FS)), 0, 1)
cov = A.sum() / (W * H)
print(f"grains {len(FS)}  coverage {cov:.3f}  mean area {A.mean():.3f} mm2 (eq. diam {2*np.sqrt(A.mean()/np.pi):.2f} mm)  min {A.min():.4f}  max {A.max():.3f}")
np.savez(a.out, verts=V, face_start=FS, face_len=FL, tone=tone, area=A, W=W, H=H, gap=a.gap, cell=a.cell, seed=a.seed)
