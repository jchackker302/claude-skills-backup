"""shape.py - wash-pattern SHAPE metrics (what the band fingerprint cannot see).
Binarise light wash vs dark body after removing grain noise, then measure:
  cover    fraction of area that is wash
  edge     boundary length per area (1/px) -> how lacy / broken the edges are
  patches  number of separate wash islands per 100k px
  holes    number of separate body islands per 100k px
  vlen     mean vertical/horizontal extent ratio of patches (curtain shape)
"""
import sys, json, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

def shape(img_rgb, thr):
    L = np.asarray(Image.fromarray(img_rgb.astype('uint8')).convert('L').filter(ImageFilter.GaussianBlur(2.5))).astype(float)
    m = L > thr
    edge = (np.abs(np.diff(m.astype(int), axis=0)).sum() + np.abs(np.diff(m.astype(int), axis=1)).sum()) / m.size
    lab, n = ndi.label(m); labh, nh = ndi.label(~m)
    sizes = ndi.sum(m, lab, range(1, n + 1)) if n else np.array([])
    big = [i + 1 for i, s in enumerate(sizes) if s > 50]
    ratios = []
    for sl in ndi.find_objects(lab):
        if sl is None: continue
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if h * w > 400: ratios.append(h / max(w, 1))
    k = 1e5 / m.size
    return dict(cover=round(m.mean(), 3), edge=round(edge, 4), patches=round(len(big) * k, 1),
                holes=round(sum(1 for s in ndi.sum(~m, labh, range(1, nh + 1)) if s > 50) * k, 1),
                vlen=round(float(np.median(ratios)) if ratios else 0, 2))

if __name__ == "__main__":
    ref = json.load(open(sys.argv[1])); spec = ref["spec"]; down = spec.get("down", 1); s = spec["size"]
    imgs = []
    for c in spec["crops"]:
        im = Image.open(c["file"]).convert("RGB").crop((c["cx"] - s // 2, c["cy"] - s // 2, c["cx"] + s // 2, c["cy"] + s // 2))
        imgs.append(np.asarray(im.resize((s // down, s // down), Image.LANCZOS)).astype(float))
    allL = np.concatenate([(i @ [0.2126, 0.7152, 0.0722]).ravel() for i in imgs])
    thr = float(np.percentile(allL, 55))
    print("threshold", round(thr, 1))
    for i, im in enumerate(imgs): print("photo", i, shape(im, thr))
    for p in sys.argv[2:]:
        print("render", p[-40:], shape(np.asarray(Image.open(p).convert("RGB")).astype(float)[:s // down, :s // down], thr))
