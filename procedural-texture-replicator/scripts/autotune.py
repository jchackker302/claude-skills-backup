"""autotune.py - closed-loop tuner: Blender render -> fingerprint score -> adjust -> repeat.

  python autotune.py --blender <blender.exe> --template <material.py> --params <start.json>
                     --ref <ref.json> --tune <tune.json> --out <dir> [--rounds 40] [--par 4]

tune.json: {"param_name": [min, max, step], ...}  (numeric params only)
Colour params (values starting with '#') are corrected every round by a per-channel
linear gain so the render's mean RGB matches the reference exactly.

The template must accept:  blender --background --python T -- params.json outdir tile
and honour params: res, tile_ortho (metres), samples, threads, save_blend.
Writes <out>/best.json, <out>/best.png, <out>/log.csv after every improvement.
"""
import argparse, json, os, subprocess, shutil, csv, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageFilter
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("measure", os.path.join(HERE, "measure.py"))
measure = importlib.util.module_from_spec(spec); spec.loader.exec_module(measure)


def s2l(x): return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
def l2s(x): return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 0), 1 / 2.4) - 0.055)


def hex2lin(h):
    h = h.lstrip('#'); return s2l(np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]))


def lin2hex(v):
    c = np.clip(np.round(l2s(np.clip(v, 0, 1)) * 255), 0, 255).astype(int)
    return "#%02X%02X%02X" % tuple(c)


class Runner:
    def __init__(a, args, ref):
        a.args, a.ref, a.n = args, ref, 0
        a.mm = ref["spec"]["mm_per_px"]; a.size = ref["spec"]["size"] // ref["spec"].get("down", 1)

    def render(a, params):
        a.n += 1
        d = os.path.join(a.args.out, "runs", f"r{a.n:04d}"); os.makedirs(d, exist_ok=True)
        p = dict(params); p.update(res=a.size, tile_ortho=a.size * a.mm / 1000.0,
                                   samples=a.args.samples, threads=a.args.threads, save_blend=False)
        pj = os.path.join(d, "p.json"); json.dump(p, open(pj, "w"), indent=1)
        if a.args.blend:   # scene mode: open the .blend, runner script applies params
            cmd = [a.args.blender, "--background", a.args.blend, "--python", a.args.template, "--", pj, d, "tile"]
        else:              # material-template mode: script builds everything itself
            cmd = [a.args.blender, "--background", "--factory-startup", "--python", a.args.template, "--", pj, d, "tile"]
        subprocess.run(cmd,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900)
        png = os.path.join(d, "render_tile.png")
        im = Image.open(png).convert("RGB")
        if a.args.optics > 0:   # emulate the photo camera's lens/JPEG softness
            im = im.filter(ImageFilter.GaussianBlur(a.args.optics))
        img = np.asarray(im).astype(float)
        fp = measure.fingerprint(img, a.ref.get("shape_thr"))
        sc, per = measure.score(a.ref["features"], fp)
        return sc, per, fp, png

    def batch(a, plist):
        with ThreadPoolExecutor(max_workers=a.args.par) as ex:
            return list(ex.map(a.render, plist))


def colour_fix(params, fp, ref):
    tgt = s2l(np.array([ref["features"][f"mean_{c}"]["mean"] for c in "RGB"]) / 255)
    cur = s2l(np.array([fp[f"mean_{c}"][0] for c in "RGB"]) / 255)
    g = tgt / np.maximum(cur, 1e-6)
    out = dict(params)
    for k, v in params.items():
        if isinstance(v, str) and v.startswith('#'):
            out[k] = lin2hex(hex2lin(v) * g)
    return out


def main():
    ap = argparse.ArgumentParser()
    for k in ("blender", "template", "params", "ref", "tune", "out"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--rounds", type=int, default=40)
    ap.add_argument("--par", type=int, default=4)
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--samples", type=int, default=32)
    ap.add_argument("--target", type=float, default=99.5)
    ap.add_argument("--blend", default="")
    ap.add_argument("--optics", type=float, default=0.0)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    ref = json.load(open(args.ref)); tune = json.load(open(args.tune))
    params = json.load(open(args.params))
    R = Runner(args, ref)
    best_s, best_per, best_fp, best_png = R.render(params)
    log = open(os.path.join(args.out, "log.csv"), "a", newline=""); W = csv.writer(log)
    W.writerow(["time", "round", "score", "change"])

    def save(change):
        json.dump(params, open(os.path.join(args.out, "best.json"), "w"), indent=1)
        shutil.copy(best_png, os.path.join(args.out, "best.png"))
        W.writerow([time.strftime("%H:%M:%S"), rnd, round(best_s, 2), change]); log.flush()
        print(f"[{rnd:3d}] {best_s:6.2f}%  {change}", flush=True)

    rnd = 0; save("start")
    names = list(tune.keys()); steps = {k: tune[k][2] for k in names}; idx = 0
    while rnd < args.rounds and best_s < args.target:
        rnd += 1
        # candidates: colour correction + (param +/- step) for the next few params
        cands = [("colour gain", colour_fix(params, best_fp, ref))]
        while len(cands) < args.par * 2:
            k = names[idx % len(names)]; idx += 1
            lo, hi, _ = tune[k]
            for sgn in (+1, -1):
                v = float(np.clip(params[k] + sgn * steps[k], lo, hi))
                if v != params[k]:
                    c = dict(params); c[k] = round(v, 5); cands.append((f"{k} {params[k]}->{c[k]}", c))
        res = R.batch([c for _, c in cands])
        order = np.argsort([-r[0] for r in res])
        i = int(order[0])
        if res[i][0] > best_s + 0.05:
            best_s, best_per, best_fp, best_png = res[i]; params = cands[i][1]; save(cands[i][0])
            # also try to stack the 2nd-best improving change on top next round (greedy)
        else:
            for name, _ in cands[1:]:
                k = name.split(" ")[0]
                steps[k] = steps[k] * 0.6
            print(f"[{rnd:3d}] no gain ({best_s:.2f}%), shrinking steps", flush=True)
    worst = sorted(best_per.items(), key=lambda kv: kv[1][2])[:6]
    print("BEST", round(best_s, 2), "worst features:", worst)


if __name__ == "__main__":
    main()
