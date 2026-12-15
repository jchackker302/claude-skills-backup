"""measure.py - texture fingerprint + similarity score for procedural-texture-replicator.

A texture is compared by a FINGERPRINT, not by pixels (a procedural material can never
reproduce the photo's exact random grains, only the same statistics):

  colour      mean R,G,B; blue-minus-red tint in light and dark zones
  tone        luminance percentiles 2..98
  scale       contrast (std) in 11 log-spaced wavelength bands, 2 px .. 400 px
              -> this is the "texture": grain size, clumping, cloud size all live here
  direction   horizontal-vs-vertical energy at micro (2-8 px) and macro (34-400 px)
  coverage    percentiles of the heavily blurred image (how much light wash vs dark body)

The reference is SEVERAL photo crops of the real product. Their spread is the natural
slab-to-slab variation and becomes the tolerance of each feature. A feature scores 100%
when the render is within that natural spread (|z| <= 1) and falls linearly to 0% at
|z| = 4. Overall similarity = mean over features. 100% therefore means "statistically
indistinguishable from another real slab of the same product".

Usage:
  python measure.py ref  <ref_spec.json> <ref_out.json>          build reference fingerprint
  python measure.py score <ref_out.json> <render.png> [sheet.jpg] score one render
"""
import sys, json
import numpy as np
from PIL import Image

BANDS = [2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 400]   # wavelength edges in px
FLOOR = {"rgb": 1.5, "pct": 2.0, "band": 0.04, "aniso": 0.04, "cov": 2.0, "tint": 0.8,
         "cover": 0.06, "edge": 0.006, "patches": 3.0, "holes": 3.0, "vlen": 0.1}


def _blur(L, sigma):
    n = L.shape[0]
    f = np.fft.fftfreq(n)
    g = np.exp(-2 * (np.pi * sigma) ** 2 * (f[:, None] ** 2 + f[None, :] ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(L) * g))


def fingerprint(rgb, thr=None):
    """rgb: float array (N, N, 3) 0..255, square. Returns dict name -> (value, kind)."""
    n = min(rgb.shape[:2]); rgb = rgb[:n, :n]
    L = rgb @ np.array([0.2126, 0.7152, 0.0722])
    F = {}
    for i, c in enumerate("RGB"):
        F[f"mean_{c}"] = (float(rgb[..., i].mean()), "rgb")
    for p in (2, 10, 25, 50, 75, 90, 98):
        F[f"L_p{p}"] = (float(np.percentile(L, p)), "pct")
    # band-limited contrast via FFT (window to avoid edge leakage)
    w = np.hanning(n)[:, None] * np.hanning(n)[None, :]
    P = np.abs(np.fft.fft2((L - L.mean()) * w)) ** 2 / (w ** 2).sum()
    fy = np.fft.fftfreq(n)[:, None]; fx = np.fft.fftfreq(n)[None, :]
    fr = np.sqrt(fx ** 2 + fy ** 2) + 1e-12
    wl = 1.0 / fr
    for a, b in zip(BANDS[:-1], BANDS[1:]):
        m = (wl >= a) & (wl < b)
        F[f"band_{a}-{b}px"] = (float(np.log10(np.sqrt(P[m].sum() / n ** 2) + 1e-6)), "band")
    # direction: energy with mostly-horizontal frequency (vertical features) vs mostly-vertical
    hor = np.abs(fx) > 2 * np.abs(fy); ver = np.abs(fy) > 2 * np.abs(fx)
    for name, (a, b) in {"micro": (2, 8), "macro": (34, 400)}.items():
        m = (wl >= a) & (wl < b)
        F[f"aniso_{name}"] = (float(np.log10((P[m & hor].sum() + 1e-9) / (P[m & ver].sum() + 1e-9))), "aniso")
    B = _blur(L, 25)
    for p in (10, 50, 90):
        F[f"cov_p{p}"] = (float(np.percentile(B, p)), "cov")
    light = B > np.percentile(B, 70); dark = B < np.percentile(B, 30)
    tint = rgb[..., 2] - rgb[..., 0]
    F["tint_light"] = (float(tint[light].mean()), "tint")
    F["tint_dark"] = (float(tint[dark].mean()), "tint")
    if thr is not None:   # wash SHAPE: coverage, lace holes, edge raggedness, patch count, curtain ratio
        import importlib.util, os
        sp = importlib.util.spec_from_file_location("shape", os.path.join(os.path.dirname(os.path.abspath(__file__)), "shape.py"))
        sh = importlib.util.module_from_spec(sp); sp.loader.exec_module(sh)
        for k, v in sh.shape(rgb, thr).items():
            F[f"shape_{k}"] = (float(v), k)
    return F


def load_crop(path, x, y, size, down=1):
    im = Image.open(path).convert("RGB").crop((x, y, x + size, y + size))
    if down > 1:   # coarser reference for fast tuning renders (mm_per_px scales with it)
        im = im.resize((size // down, size // down), Image.LANCZOS)
    return np.asarray(im).astype(float)


def build_ref(spec):
    """spec: {"size": 1000, "crops": [{"file":..., "cx":..., "cy":...}, ...]}"""
    s = spec["size"]; fps = []
    allL = []
    for c in spec["crops"]:
        a = load_crop(c["file"], c["cx"] - s // 2, c["cy"] - s // 2, s, spec.get("down", 1))
        allL.append((a @ np.array([0.2126, 0.7152, 0.0722])).ravel())
    thr = float(np.percentile(np.concatenate(allL), 55))
    for c in spec["crops"]:
        fps.append(fingerprint(load_crop(c["file"], c["cx"] - s // 2, c["cy"] - s // 2, s, spec.get("down", 1)), thr))
    ref = {}
    for k in fps[0]:
        vals = np.array([f[k][0] for f in fps]); kind = fps[0][k][1]
        ref[k] = {"mean": float(vals.mean()), "tol": float(max(vals.std(ddof=1) * spec.get("tol_scale", 1.0), FLOOR[kind])), "kind": kind}
    # leave-one-out sanity score: a real crop vs the others should score ~100
    loo = []
    for i in range(len(fps)):
        rest = [f for j, f in enumerate(fps) if j != i]
        r2 = {k: {"mean": float(np.mean([f[k][0] for f in rest])),
                  "tol": float(max(np.std([f[k][0] for f in rest], ddof=1), FLOOR[ref[k]["kind"]]))} for k in ref}
        loo.append(score(r2, fps[i])[0])
    return {"spec": spec, "features": ref, "real_vs_real_scores": loo, "shape_thr": thr}


def score(ref_feats, fp):
    per = {}
    for k, r in ref_feats.items():
        z = (fp[k][0] - r["mean"]) / r["tol"]
        per[k] = (round(fp[k][0], 3), round(z, 2), round(100 * float(np.clip(1 - (abs(z) - 1) / 3, 0, 1)), 1))
    return float(np.mean([v[2] for v in per.values()])), per


def sheet(ref_spec, render_rgb, out):
    s = ref_spec["size"]; c = ref_spec["crops"][0]
    a = load_crop(c["file"], c["cx"] - s // 2, c["cy"] - s // 2, s, ref_spec.get("down", 1))
    n = min(s, render_rgb.shape[0]); b = render_rgb[:n, :n]
    A = Image.fromarray(a.astype("uint8")); Bm = Image.fromarray(b.astype("uint8"))
    q = n // 3
    o = Image.new("RGB", (1410, 1410), "white")
    o.paste(A.resize((700, 700)), (0, 0)); o.paste(Bm.resize((700, 700)), (710, 0))
    o.paste(A.crop((q, q, 2 * q, 2 * q)).resize((700, 700), Image.NEAREST), (0, 710))
    o.paste(Bm.crop((q, q, 2 * q, 2 * q)).resize((700, 700), Image.NEAREST), (710, 710))
    o.save(out, quality=90)


if __name__ == "__main__":
    if sys.argv[1] == "ref":
        r = build_ref(json.load(open(sys.argv[2])))
        json.dump(r, open(sys.argv[3], "w"), indent=1)
        print("real-vs-real scores:", [round(x, 1) for x in r["real_vs_real_scores"]])
    else:
        ref = json.load(open(sys.argv[2]))
        img = np.asarray(Image.open(sys.argv[3]).convert("RGB")).astype(float)
        sc, per = score(ref["features"], fingerprint(img, ref.get("shape_thr")))
        print(f"SIMILARITY {sc:.1f}%")
        for k, v in sorted(per.items(), key=lambda kv: kv[1][2]):
            print(f"  {k:16} value {v[0]:9.3f}  z {v[1]:6.2f}  {v[2]:5.1f}%")
        if len(sys.argv) > 4:
            sheet(ref["spec"], img, sys.argv[4])
