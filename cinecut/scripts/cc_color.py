"""cc_color — log detection, shot-to-shot colour matching and a cinematic look, all baked into per-shot .cube LUTs.
Pipeline per shot:  [S-Log3 decode -> Rec709]  ->  Reinhard match in Lab to the edit's target  ->  cinematic look.
The same .cube is applied in the preview render and exported for Premiere/Resolve (Lumetri 'Input LUT')."""
import os
import numpy as np

# ---------- transfer functions ----------
def srgb_to_lin(c): return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def lin_to_srgb(c):
    c = np.clip(c, 0, None)
    return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)

M_RGB2XYZ = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .0721750], [.0193339, .1191920, .9503041]])
M_XYZ2RGB = np.linalg.inv(M_RGB2XYZ)
WHITE = np.array([.95047, 1., 1.08883])

def rgb_to_lab(rgb):
    xyz = (srgb_to_lin(np.clip(rgb, 0, 1)) @ M_RGB2XYZ.T) / WHITE
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def lab_to_rgb(lab):
    fy = (lab[..., 0] + 16) / 116; fx = fy + lab[..., 1] / 500; fz = fy - lab[..., 2] / 200
    f = np.stack([fx, fy, fz], -1)
    xyz = np.where(f ** 3 > .008856, f ** 3, (f - 16 / 116) / 7.787) * WHITE
    return np.clip(lin_to_srgb(xyz @ M_XYZ2RGB.T), 0, 1)

# Sony S-Log3 / S-Gamut3.Cine -> Rec709 (official curve + Sony matrix), filmic tone-map so highlights roll off softly
SG3C_TO_709 = np.array([[1.6269474, -.5401385, -.0868089], [-.1785155, 1.4179409, -.2394254], [-.0444361, -.1959199, 1.2403560]])
def slog3_to_lin(x):
    x = np.asarray(x, np.float64)
    return np.where(x >= 171.2102946929 / 1023, (10 ** ((x * 1023 - 420) / 261.5)) * (.18 + .01) - .01,
                    (x * 1023 - 95) * .01125000 / (171.2102946929 - 95))
def lin_to_slog3(y):            # only used to fabricate test footage
    y = np.asarray(y, np.float64)
    return np.where(y >= .01125, (420 + np.log10((y + .01) / (.18 + .01)) * 261.5) / 1023, (y * (171.2102946929 - 95) / .01125 + 95) / 1023)
def filmic(x):                  # ACES-fitted (Narkowicz), white-balanced so 0.18 stays mid-grey-ish
    a, b, c, d, e = 2.51, .03, 2.43, .59, .14
    return np.clip(x * (a * x + b) / (x * (c * x + d) + e), 0, 1)
def slog3_to_709(rgb):
    lin = slog3_to_lin(rgb) @ SG3C_TO_709.T
    return np.clip(lin_to_srgb(filmic(np.clip(lin, 0, None) * 1.25)), 0, 1)

# ---------- detection ----------
def detect_log(path, f):
    """'slog3' from Sony sidecar/filename, 'flat' when the picture is log-like (washed, no blacks), else None."""
    base = os.path.splitext(path)[0]
    for side in (base + 'M01.XML', base + 'M01.xml', base + '.XML', base + '.xml'):
        if os.path.exists(side):
            try:
                t = open(side, encoding='utf-8', errors='ignore').read().lower()
                if 's-log3' in t or 'slog3' in t: return 'slog3'
                if 's-log' in t or 'slog' in t: return 'flat'
            except OSError: pass
    n = os.path.basename(path).lower()
    if 'slog3' in n or 's-log3' in n: return 'slog3'
    if any(k in n for k in ('slog', 'vlog', 'v-log', 'clog', 'c-log', 'dlog', 'd-log', 'flog', 'f-log', 'applelog', 'logc')): return 'flat'
    y = f @ np.array([.299, .587, .114], np.float32)
    lo, hi = np.percentile(y, 1), np.percentile(y, 99)
    sat = (f.max(-1) - f.min(-1)).mean()
    # log = lifted blacks + compressed highlights but still a real tonal spread (a foggy/flat scene has no spread)
    if .06 < lo < .26 and hi < .78 and .22 < hi - lo < .62 and sat < .35: return 'flat'
    return None

def to_display(f, log):
    """what the picture looks like after the log decode (used for scoring + stats)."""
    if log == 'slog3': return slog3_to_709(f).astype(np.float32)
    if log == 'flat':                                   # unknown log: honest levels stretch, Reinhard does the rest
        y = f @ np.array([.299, .587, .114], np.float32)
        lo, hi = np.percentile(y, .5), np.percentile(y, 99.5)
        return np.clip((f - lo) / max(hi - lo, .1), 0, 1).astype(np.float32)
    return f

def lab_stats(f):
    """Lm am bm Ls as bs | grey_a grey_b grey_frac  — grey = near-neutral pixels, the honest white-balance reference
    (gray-world on a green lawn would push it magenta; neutral pixels don't lie)."""
    lab = rgb_to_lab(f.reshape(-1, 3)[::3])
    chroma = np.hypot(lab[:, 1], lab[:, 2])
    g = lab[(chroma < 12) & (lab[:, 0] > 20) & (lab[:, 0] < 92)]
    ga, gb, gf = (g[:, 1].mean(), g[:, 2].mean(), len(g) / len(lab)) if len(g) > 50 else (0., 0., 0.)
    return [float(v) for v in np.r_[lab.mean(0), lab.std(0), ga, gb, gf]]

# ---------- target + LUT ----------
def target_stats(stats_list, look='cinematic'):
    """one exposure / contrast / saturation for the whole edit + a neutral(-warm) white point."""
    s = np.median(np.array([x[:6] for x in stats_list]), 0)
    Lm, _, _, Ls, as_, bs = s
    if look == 'cinematic':
        Lm = float(np.clip(Lm, 40, 52)); Ls = float(np.clip(Ls, 19, 26))
        as_ = float(np.clip(as_, 7, 16)); bs = float(np.clip(bs, 9, 20))
        return [Lm, Ls, as_, bs, .5, 3.0]                            # greys land slightly warm
    return [float(Lm), float(Ls), float(as_), float(bs), 0., 0.]

def look_curve(rgb, look):
    if look != 'cinematic': return rgb
    y = rgb @ np.array([.2126, .7152, .0722])
    s = y * y * (3 - 2 * y)                                         # gentle filmic S
    y2 = .72 * y + .28 * s
    rgb = rgb * ((y2 + 1e-4) / (y + 1e-4))[..., None]
    w_sh = ((1 - y2) ** 2)[..., None]; w_hi = (y2 ** 2)[..., None]  # teal shadows / warm highlights, subtle
    rgb = rgb + w_sh * np.array([-.018, .004, .022]) + w_hi * np.array([.022, .006, -.018])
    g = rgb @ np.array([.2126, .7152, .0722])
    ext = (np.abs(2 * g - 1) ** 3)[..., None]                       # film-like desat in deep shadows / hot highlights
    return np.clip(g[..., None] + (rgb - g[..., None]) * (1 - .35 * ext), 0, 1)

def shot_transform(rgb, log, src, tgt, strength=.8, look='cinematic'):
    # src stats are measured in the same space: S-Log3 after decode, everything else (incl. unknown 'flat' log) raw —
    # for flat footage the Reinhard L/a/b std stretch is what restores contrast + saturation.
    if log == 'slog3': rgb = slog3_to_709(rgb)
    lab = rgb_to_lab(rgb)
    Lm, am, bm, Ls, as_, bs = src[:6]
    ga, gb, gf = (src[6:9] if len(src) >= 9 else (0, 0, 0))
    tL, tLs, tas, tbs, twa, twb = tgt
    kL = float(np.clip(tLs / max(Ls, 1e-3), .6, 2.4))                # contrast match (log footage gets the big stretch)
    cmax = 2.3 if log else 1.7                                        # log footage needs the bigger saturation restore
    ka = float(np.clip(tas / max(as_, 1e-3), .75, cmax)); kb = float(np.clip(tbs / max(bs, 1e-3), .75, cmax))   # saturation match
    wb = min(1., gf / .04)                                           # trust the white balance only if the shot has real greys
    sa = np.clip((twa - ga) * wb, -10, 10); sb = np.clip((twb - gb) * wb, -12, 12)
    out = np.stack([(lab[..., 0] - Lm) * kL + tL,
                    (lab[..., 1] + sa) * ka, (lab[..., 2] + sb) * kb], -1)   # chroma scales around neutral: scene colours survive
    lab = lab + strength * (out - lab)
    return look_curve(lab_to_rgb(lab), look)

def write_cube(path, fn, n=33):
    g = np.linspace(0, 1, n)
    b, gg, r = np.meshgrid(g, g, g, indexing='ij')                  # .cube order: red changes fastest
    rgb = np.stack([r, gg, b], -1).reshape(-1, 3)
    out = fn(rgb)
    with open(path, 'w') as fh:
        fh.write(f'TITLE "cinecut"\nLUT_3D_SIZE {n}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        fh.write('\n'.join(f'{a:.6f} {b_:.6f} {c:.6f}' for a, b_, c in out))
        fh.write('\n')
    return path
