"""slab4_pipeline.py - one command: 2x2 product photo -> calibrated 4-layer 4K slab textures.

  python slab4_pipeline.py <photo.jpg> <work_dir> <product> <F|R> [--iters 4]

Steps: rectify 4 slabs + sharp wash maps (extract_wash_maps.py) -> soft wash maps
(vertical-streak blur OF THE WASH MAP, i.e. the haze around the wash) -> initial colours
measured from the photo -> Blender build/bake (slab4_build.py) -> per-slab, per-layer colour
calibration against the photo (body / soft haze / sharp wash regions) -> repeat.
"""
import sys, os, json, subprocess, argparse
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BLENDER = r"C:\Users\MARKETING.USB\AppData\Local\Programs\Blender Foundation\Blender 5.2\blender.exe"
ap = argparse.ArgumentParser(); ap.add_argument("photo"); ap.add_argument("wd"); ap.add_argument("product"); ap.add_argument("finish")
ap.add_argument("--iters", type=int, default=4); ap.add_argument("--sharpness", type=float, default=0.3); ap.add_argument("--edge_break", type=float, default=0.8); ap.add_argument("--grain", type=float, default=1.2); ap.add_argument("--soft_sx", type=float, default=10); ap.add_argument("--soft_sy", type=float, default=90)
a = ap.parse_args(); os.makedirs(a.wd, exist_ok=True)

s2l = lambda x: np.where(x / 255 <= 0.04045, (x / 255) / 12.92, ((x / 255 + 0.055) / 1.055) ** 2.4)
def l2s(v): return 1.055 * v ** (1 / 2.4) - 0.055 if v > 0.0031308 else v * 12.92
def hexc(rgb): return "#%02X%02X%02X" % tuple(int(round(min(255, max(0, c)))) for c in rgb)
def hex2(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)

# 1. rectify + sharp wash maps
subprocess.run([sys.executable, "-I", os.path.join(HERE, "extract_wash_maps.py"), a.photo, a.wd, ""], check=True)

# 2. soft wash map = anisotropic (vertical) blur of the wash map -> the haze around/under the wash
def blur_aniso(x, sx, sy):
    fy = np.fft.fftfreq(x.shape[0])[:, None]; fx = np.fft.fftfreq(x.shape[1])[None, :]
    return np.real(np.fft.ifft2(np.fft.fft2(x) * np.exp(-2 * np.pi ** 2 * ((sy * fy) ** 2 + (sx * fx) ** 2))))
for k in "ABCD":
    wm = np.asarray(Image.open(f"{a.wd}/{k}_wash.png")).astype(np.float32) / 65535
    # streak direction auto: long blur ALONG the streaks (vertical in Misty, horizontal in Monsoon)
    gy, gx = np.gradient(blur_aniso(wm, 4, 4)); vertical = np.abs(gx).mean() > np.abs(gy).mean()
    sx, sy = (a.soft_sx, a.soft_sy) if vertical else (a.soft_sy, a.soft_sx)
    print(k, "streaks", "vertical" if vertical else "horizontal")
    sm = blur_aniso(wm, sx, sy); lo, hi = np.percentile(sm, 3), np.percentile(sm, 97)
    Image.fromarray((np.clip((sm - lo) / (hi - lo), 0, 1) * 65535).astype(np.uint16)).save(f"{a.wd}/{k}_soft.png")

def regions(k):
    wm = np.asarray(Image.open(f"{a.wd}/{k}_wash.png")).astype(float) / 65535
    sm = np.asarray(Image.open(f"{a.wd}/{k}_soft.png")).astype(float) / 65535
    return {"color": (wm < 0.25) & (sm < 0.35), "soft": (wm < 0.4) & (sm > 0.55), "wash": wm > 0.8}

# 3. initial colours straight from the photo regions
col = {}
for k in "ABCD":
    ph = np.asarray(Image.open(f"{a.wd}/{k}_rectified.png").convert("RGB")).astype(float); R = regions(k)
    col[k] = {r: hexc(ph[m].mean(0)) for r, m in R.items()}; col[k]["soft_amt"] = 1.0
col["params"] = {"sharpness": a.sharpness, "edge_break": a.edge_break, "grain": a.grain}   # watercolor defaults
json.dump(col, open(f"{a.wd}/colors.json", "w"), indent=1)

# 4. build + calibrate loop
for it in range(a.iters):
    os.environ["BAKE_RES"] = "1024"          # fast calibration bakes
    subprocess.run([BLENDER, "-b", "--factory-startup", "--python", os.path.join(HERE, "slab4_build.py"), "--", a.wd, a.product, a.finish],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    rep = {}
    for k in "ABCD":
        ph = np.asarray(Image.open(f"{a.wd}/{k}_rectified.png").convert("RGB")).astype(float)
        t = np.asarray(Image.open(f"{a.wd}/TEXTURES_4K/{a.product}_slab-{k}_albedo_4K.png")).astype(float)
        t = (t / (65535 if t.max() > 255 else 255) * 255)[..., :3]; rep[k] = {}
        if t.shape[0] != ph.shape[0]:      # compare at the calibration resolution
            ph = np.asarray(Image.fromarray(ph.astype(np.uint8)).resize(t.shape[:2][::-1], Image.LANCZOS)).astype(float)
        R = {r: np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize(t.shape[:2][::-1], Image.NEAREST)) > 127 for r, m in regions(k).items()}
        for r, m in R.items():
            p, q = ph[m].mean(0), t[m].mean(0); g = s2l(p) / s2l(q)
            c = s2l(hex2(col[k][r])) * g; col[k][r] = hexc([l2s(min(1, v)) * 255 for v in c])
            rep[k][r] = round(float(np.abs(p - q).max()), 1)
    json.dump(col, open(f"{a.wd}/colors.json", "w"), indent=1)
    print(f"iter {it + 1}: max RGB error per region", json.dumps(rep), flush=True)
# final bake with last colours, full 4K
os.environ["BAKE_RES"] = "4096"
subprocess.run([BLENDER, "-b", "--factory-startup", "--python", os.path.join(HERE, "slab4_build.py"), "--", a.wd, a.product, a.finish],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
print("done ->", os.path.join(a.wd, "TEXTURES_4K"))
