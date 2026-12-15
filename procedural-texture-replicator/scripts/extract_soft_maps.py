"""Soft wash layer (the blurry haze UNDER the sharp wash): heavy blur of the rectified slab
luminance -> 0..1 (p3..p97). Usage: python extract_soft_maps.py <maps_dir> [prefix] [sigma_x=8] [sigma_y=70]  (soft VERTICAL streak layer)"""
import sys, numpy as np
from PIL import Image, ImageFilter
d = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else ""; sx = float(sys.argv[3]) if len(sys.argv) > 3 else 8; sy = float(sys.argv[4]) if len(sys.argv) > 4 else 70
for k in "ABCD":
    L = np.asarray(Image.open(f"{d}/{pre}{k}_rectified.png").convert("L")).astype(np.float32)
    n = L.shape[0]; f = np.fft.fftfreq(n)
    g = np.exp(-2 * np.pi ** 2 * ((sy * f[:, None]) ** 2 + (sx * f[None, :]) ** 2))   # vertical streaks: long in y, narrow in x
    S = np.real(np.fft.ifft2(np.fft.fft2(np.pad(L, 0, mode="edge")) * g))
    lo, hi = np.percentile(S, 3), np.percentile(S, 97)
    s = np.clip((S - lo) / (hi - lo), 0, 1)
    Image.fromarray((s * 65535).astype(np.uint16)).save(f"{d}/{pre}{k}_soft.png"); print(k, "soft", s.shape)
