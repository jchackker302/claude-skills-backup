"""make_seamless_base.py - turn a Ducon texture-shoot photo into a clean, colourless, SEAMLESS aggregate base.

The source photo is only read (a copy is written). Steps:
  1. greyscale (colour removed)
  2. remove lighting gradients and colour clouds: subtract a large blur (keeps grains, their shadows,
     pits and the mould relief smaller than `--keep_mm`)
  3. local contrast normalisation, so bright and dark zones carry equal grain strength
  4. seamless: variance-preserving blend with a half-period rolled copy, using a weight that is 0 at the borders
  5. save 16-bit PNG (0.5 = mean) + a JSON with the scale in mm per pixel

Usage:
  python make_seamless_base.py <src.jpg> <out.png> --size_mm 600 [--keep_mm 3] [--trim 0.02]
"""
import argparse, json, numpy as np
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--size_mm", type=float, default=600.0)   # real width of the photographed face
ap.add_argument("--keep_mm", type=float, default=20.0)     # detail larger than this is removed
ap.add_argument("--trim", type=float, default=0.02)       # trim edge fraction (bevel / joint shadow)
ap.add_argument("--out_px", type=int, default=4096)       # final texture size (4K)
a = ap.parse_args()

im = Image.open(a.src).convert("L"); w, h = im.size
t = int(min(w, h) * a.trim); im = im.crop((t, t, w - t, h - t))
n = min(im.size); im = im.crop((0, 0, n, n))
mmpp = a.size_mm * (1 - 2 * a.trim) / n
L = np.asarray(im).astype(np.float32)

def blur(x, sigma):
    f = np.fft.fftfreq(x.shape[0])
    g = np.exp(-2 * (np.pi * sigma) ** 2 * (f[:, None] ** 2 + f[None, :] ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(x) * g)).astype(np.float32)

sig = a.keep_mm / mmpp / 2.0
# CLEAN, not embossed: remove only the big tonal patches (colour clouds, wash, light falloff)
# by flattening the large-scale mean and contrast; the grains keep their natural look and shadows
mean_l = blur(L, sig)
hp = L - mean_l
loc = np.sqrt(np.maximum(blur(hp * hp, sig), 1e-3))
hp = hp / loc * float(np.median(loc))                    # same grain strength everywhere
# remove stitch lines / banding in the source (row or column brightness steps); grains average to 0 per line
for _ in range(2):
    hp = hp - hp.mean(1, keepdims=True)
    hp = hp - hp.mean(0, keepdims=True)
x = np.linspace(0, 1, n, endpoint=False)
wx = np.sin(np.pi * x) ** 2
W = np.outer(wx, wx)
R = np.roll(np.roll(hp, n // 2, 0), n // 2, 1)
T = (W * hp + (1 - W) * R) / np.sqrt(W ** 2 + (1 - W) ** 2)   # tileable, variance preserving
level = float(np.median(L))                              # natural brightness of the face
out = np.clip((level + T) / 255.0, 0, 1)
img = Image.fromarray((out * 65535).astype(np.uint16)).convert("I;16")
if a.out_px and a.out_px != n:
    img = Image.fromarray((np.asarray(Image.fromarray(out.astype(np.float32), "F").resize((a.out_px, a.out_px), Image.LANCZOS)).clip(0, 1) * 65535).astype(np.uint16))
img.save(a.out)
mmpp = mmpp * n / (a.out_px or n); n = a.out_px or n
json.dump({"source": a.src, "px": n, "mm_per_px": round(mmpp, 5), "tile_mm": round(n * mmpp, 2),
           "keep_mm": a.keep_mm, "note": "colourless, clean (no tonal patches), tileable aggregate, natural grain contrast, sRGB grey levels"},
          open(a.out.rsplit(".", 1)[0] + ".json", "w"), indent=1)
print(a.out, n, "px", round(mmpp, 4), "mm/px", "tile", round(n * mmpp, 1), "mm")
