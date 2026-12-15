"""Usage: python extract_wash_maps.py <photo.jpg> <out_dir> [prefix]
Rectify the 4 slabs of a 2x2 top-down photo and extract the EXACT wash map of each.
Output per slab: <ABCD>_rectified.png (colour, 2048 px = 596 mm) and <ABCD>_wash.png (16-bit,
0 = bare aggregate body, 1 = full wash), used as the wash mask in Blender."""
import sys, json, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
SRC = sys.argv[1]; OUT = sys.argv[2]; PREFIX = sys.argv[3] if len(sys.argv) > 3 else ""; N = 4096
import os
im = Image.open(SRC).convert("RGB"); a = np.asarray(im).astype(float)
R, G, B = a[..., 0], a[..., 1], a[..., 2]; L = a.mean(2)
m = ndi.binary_opening(((B - R) > 2) & (L > 105), iterations=3)
lab, n = ndi.label(m); sizes = ndi.sum(m, lab, range(1, n + 1))
ids = np.argsort(sizes)[::-1][:4] + 1
slabs = []
for i in ids:
    comp = ndi.binary_fill_holes(lab == i); ys, xs = np.nonzero(comp)
    # corners = extreme points along the diagonals
    s, d = xs + ys, xs - ys
    tl = (xs[s.argmin()], ys[s.argmin()]); br = (xs[s.argmax()], ys[s.argmax()])
    tr = (xs[d.argmax()], ys[d.argmax()]); bl = (xs[d.argmin()], ys[d.argmin()])
    slabs.append(dict(cx=xs.mean(), cy=ys.mean(), corners=[tl, tr, br, bl]))
CORNERS_JSON = os.environ.get("CORNERS_JSON")
if CORNERS_JSON:   # manual override for dark products / hard backgrounds: {"A":[[x,y]x4 TL,TR,BR,BL],...}
    cj = json.load(open(CORNERS_JSON))
    slabs = [dict(name=k, corners=[tuple(p) for p in v], cx=np.mean([p[0] for p in v]), cy=np.mean([p[1] for p in v])) for k, v in cj.items()]
# name by position: A top-left, B top-right, C bottom-left, D bottom-right (Blender layout)
cy_med = np.median([s["cy"] for s in slabs]); cx_med = np.median([s["cx"] for s in slabs])
for s in ([] if CORNERS_JSON else slabs):
    s["name"] = ("A" if s["cx"] < cx_med else "B") if s["cy"] < cy_med else ("C" if s["cx"] < cx_med else "D")

def homography(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
    h = np.linalg.svd(np.array(A, float))[2][-1]; return (h / h[-1]).reshape(3, 3)

info = {}
inset = 24   # px trimmed inside each edge (bevel / joint shadow)
for s in slabs:
    dst = [(0, 0), (N, 0), (N, N), (0, N)]
    H = homography(dst, [tuple(map(float, c)) for c in s["corners"]])   # output px -> photo px
    coeffs = (H.flatten()[:8]).tolist()
    rect = im.transform((N, N), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    rect = rect.crop((inset, inset, N - inset, N - inset)).resize((N, N), Image.BICUBIC)
    rect.save(f"{OUT}/{PREFIX}{s['name']}_rectified.png")
    Lr = np.asarray(rect.convert("L")).astype(float)
    # wash thickness: smooth out single grains (~3 px) but keep the lace edges, then
    # map the body level (p15) -> 0 and the full-wash level (p92) -> 1
    Ls = np.asarray(Image.fromarray(Lr.astype("uint8")).filter(ImageFilter.GaussianBlur(4.0))).astype(float)
    lo, hi = np.percentile(Ls, 4), np.percentile(Ls, 97)
    w = np.clip((Ls - lo) / (hi - lo), 0, 1)
    Image.fromarray((w * 65535).astype("uint16")).save(f"{OUT}/{PREFIX}{s['name']}_wash.png")
    info[s["name"]] = dict(corners=[list(map(int, c)) for c in s["corners"]], body_L=round(lo, 1), wash_L=round(hi, 1),
                           cover=round(float((w > 0.5).mean()), 3))
for k in info: info[k]["source"] = SRC
json.dump(info, open(f"{OUT}/{PREFIX}wash_maps.json", "w"), indent=1); print(json.dumps(info, indent=1))
