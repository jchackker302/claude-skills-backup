"""pack_grains.py - place individual aggregate grains on a slab face at REAL scale, with a hard NO-OVERLAP rule.

Every grain is a circle of diameter d (mm) that fully contains the chip; two grains never touch, merge or stack:
    centre distance >= 0.5*(d_i + d_j)*1.04 + gap       (periodic, so the face tiles seamlessly)
Sizes: many fines, few coarse:  d = dmin + (dmax-dmin) * r**skew   (r uniform 0..1)

  python pack_grains.py --out grains.npz [--T 596] [--dmin 0.35] [--dmax 1.8] [--skew 2.4] [--coverage 0.5]
                        [--gap 0.04] [--seed 1]
Writes npz: x, y, d (mm), tone, variant, rot_x, rot_y, rot_z, sx, sy, sz, zc (mm) + meta. Prints the verified minimum clearance.
"""
import argparse, math, time
import numpy as np
from scipy.spatial import cKDTree

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True); ap.add_argument("--T", type=float, default=596.0)
ap.add_argument("--dmin", type=float, default=0.35); ap.add_argument("--dmax", type=float, default=1.8)
ap.add_argument("--skew", type=float, default=2.4); ap.add_argument("--coverage", type=float, default=0.50)
ap.add_argument("--gap", type=float, default=0.04); ap.add_argument("--seed", type=int, default=1); ap.add_argument("--variants", type=int, default=5); ap.add_argument("--inside", action="store_true", help="keep only grains fully inside the box (no wrap-around)")
a = ap.parse_args()
T, GAP, FAC = a.T, a.gap, 1.04
rng = np.random.default_rng(a.seed)
need = a.coverage * T * T
pool = np.sort(a.dmin + (a.dmax - a.dmin) * rng.random(int(need / 0.25)) ** a.skew)[::-1]
X = np.zeros(0); Y = np.zeros(0); D = np.zeros(0); area = 0.0; i = 0; B = 6000; t0 = time.time()
dmax_ = float(pool[0])
while i < len(pool) and area < need:
    d = pool[i:i + B]; i += B
    todo = np.arange(len(d))
    for _round in range(5):
        if len(todo) == 0: break
        cx = rng.random(len(todo)) * T; cy = rng.random(len(todo)) * T; cd = d[todo]
        ok = np.ones(len(todo), bool)
        if len(X):
            tree = cKDTree(np.stack([X, Y], 1), boxsize=T)
            nb = tree.query_ball_point(np.stack([cx, cy], 1), r=0.5 * (cd.max() + dmax_) * FAC + GAP)
            for k, lst in enumerate(nb):
                if not lst: continue
                lst = np.asarray(lst); dx = np.abs(cx[k] - X[lst]); dx = np.minimum(dx, T - dx); dy = np.abs(cy[k] - Y[lst]); dy = np.minimum(dy, T - dy)
                if np.any(np.hypot(dx, dy) < 0.5 * (cd[k] + D[lst]) * FAC + GAP): ok[k] = False
        idx = np.where(ok)[0]
        if len(idx):                                   # resolve conflicts INSIDE this round, larger grain wins
            bt = cKDTree(np.stack([cx[idx], cy[idx]], 1), boxsize=T); keep = np.ones(len(idx), bool)
            nb = bt.query_ball_point(np.stack([cx[idx], cy[idx]], 1), r=0.5 * (cd[idx].max() * 2) * FAC + GAP)
            for k, lst in enumerate(nb):
                if not keep[k]: continue
                for j in lst:
                    if j <= k or not keep[j]: continue
                    ddx = abs(cx[idx[k]] - cx[idx[j]]); ddx = min(ddx, T - ddx); ddy = abs(cy[idx[k]] - cy[idx[j]]); ddy = min(ddy, T - ddy)
                    if math.hypot(ddx, ddy) < 0.5 * (cd[idx[k]] + cd[idx[j]]) * FAC + GAP: keep[j] = False
            idx = idx[keep]
        X = np.concatenate([X, cx[idx]]); Y = np.concatenate([Y, cy[idx]]); D = np.concatenate([D, cd[idx]]); area += float(np.sum(np.pi * (cd[idx] / 2) ** 2))
        placed = np.zeros(len(todo), bool); placed[idx] = True; todo = todo[~placed]
    if (i // B) % 10 == 0: print(f"grains {len(X)} coverage {area / (T * T):.3f} pool {i}/{len(pool)} {time.time() - t0:.0f}s", flush=True)
n = len(X)
# ---- verify the no-overlap rule on the final set
tr = cKDTree(np.stack([X, Y], 1), boxsize=T); pr = tr.query_pairs(r=a.dmax * FAC + GAP + 0.2, output_type="ndarray")
dx = np.abs(X[pr[:, 0]] - X[pr[:, 1]]); dx = np.minimum(dx, T - dx); dy = np.abs(Y[pr[:, 0]] - Y[pr[:, 1]]); dy = np.minimum(dy, T - dy)
clr = np.hypot(dx, dy) - 0.5 * (D[pr[:, 0]] + D[pr[:, 1]])
print(f"VERIFY: grains {n}, coverage {area / (T * T):.3f}, min clearance between any two grains {clr.min() * 1000:.1f} um (must be > 0), pairs checked {len(pr)}")
assert clr.min() > 0, "OVERLAP FOUND"
if a.inside:                                   # box with walls: grains must lie fully inside [0,T]
    k = (X - D / 2 > a.gap) & (X + D / 2 < T - a.gap) & (Y - D / 2 > a.gap) & (Y + D / 2 < T - a.gap)
    X, Y, D = X[k], Y[k], D[k]; n = len(X); print("inside the box:", n)
# ---- per-grain look (random but seeded)
tone = np.clip(rng.beta(2.2, 2.0, n), 0, 1); variant = rng.integers(0, a.variants, n)
rot = np.stack([rng.normal(0, 0.12, n), rng.normal(0, 0.12, n), rng.random(n) * math.tau], 1)
sx = D; sy = D * rng.uniform(0.85, 1.0, n); sz = D * rng.uniform(0.8, 1.1, n)
zc = D * (0.5 * 0.5 - 0.10 + 0.3 * (rng.random(n) - 0.5))
np.savez(a.out, x=X, y=Y, d=D, tone=tone, variant=variant, rot=rot, sx=sx, sy=sy, sz=sz, zc=zc, T=T, seed=a.seed, gap=GAP, coverage=area / (T * T), min_clearance_um=clr.min() * 1000)
print("saved", a.out)
