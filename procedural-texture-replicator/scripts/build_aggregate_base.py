"""Build a high-res aggregate DETAIL map for a 600x600 slab from Ducon's own texture photoshoot strips.
Keeps only the grain-scale detail (real grains + their real shadows), removes colour, lighting
gradients and riven ripples, so it can be recoloured to any product.
Usage: python build_aggregate_base.py <out_dir> <variant_seed> <strip1.jpg> <strip2.jpg> ...
Output: aggbase_<seed>.png (16-bit, 0.5 = mean, +-0.5 = +-4 sigma) at 0.1714 mm/px, 3500 px = 600 mm."""
import sys, numpy as np, random
from PIL import Image, ImageFilter
out, seed, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
random.seed(seed); N = 3500; trim = 24; SIG_HP = 7.0
def detail(path):
    im = Image.open(path).convert("L"); w, h = im.size
    im = im.crop((trim, trim, w - trim, h - trim))
    a = np.asarray(im).astype(np.float32)
    lo = np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(SIG_HP))).astype(np.float32)
    hp = a - lo
    # local contrast normalisation so bright/dark strips give the same grain strength
    var = np.asarray(Image.fromarray(np.clip(hp * hp, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
    hp = hp / np.sqrt(np.maximum(var, 1.0)) * float(np.sqrt(np.maximum(var, 1.0)).mean())
    return hp
strips = [detail(f) for f in files]
canvas = np.zeros((N, N), np.float32)
H = min(st.shape[0] for st in strips)            # every row uses the same height -> no gaps
strips = [st[:H] for st in strips]
y = 0
while y < N:
    order = list(range(len(strips))); random.shuffle(order); x = 0
    while x < N:
        for i in order:
            s_ = strips[i]
            if random.random() < 0.5: s_ = s_[:, ::-1]
            if random.random() < 0.5: s_ = s_[::-1, :]
            off = random.randint(0, max(0, s_.shape[1] // 3))      # random start so rows never align
            s_ = s_[:, off:]
            take = min(s_.shape[1], N - x); hh = min(H, N - y)
            canvas[y:y + hh, x:x + take] = s_[:hh, :take]
            x += take
            if x >= N: break
    y += H
sd = canvas.std(); img = np.clip(0.5 + canvas / (8 * sd), 0, 1)
Image.fromarray((img * 65535).astype(np.uint16)).save(f"{out}/aggbase_{seed}.png")
print("saved", f"{out}/aggbase_{seed}.png", "std", round(float(sd), 2))
