#!/usr/bin/env python3
"""cinecut — autonomous assembly editor. All heavy work here; the LLM only reads tiny text + contact sheets.
  scan FOLDER                 G0 asset gate: finds the best moments inside every clip (even long takes), log/HDR detect, sheets
  peek FOLDER c012 c040       strip of every candidate moment of those clips (labels cXXX@sec) for precise picks
  make FOLDER --plan p.json   G2 plan gate -> G3 assemble (color match, sound design) -> G4 QC
  auto FOLDER [--script s.txt] no-plan mode (pure algorithm)
  doctor                      check ffmpeg / tts / fonts on this machine
Outputs: preview .cc.mp4 + <name>_project/ (timeline.xml for Premiere/Resolve, per-shot .cube LUTs, sfx, narration, shotlist.csv)
"""
import argparse, csv, json, os, re, subprocess as sp, sys, tempfile, shutil, hashlib, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cc_color, cc_sound, cc_xml, cc_fetch

VID = ('.mp4', '.mov', '.mkv', '.webm', '.m4v', '.avi', '.mts', '.m2ts', '.3gp', '.mxf')
AUD = ('.mp3', '.wav', '.m4a', '.aac', '.flac', '.ogg')
W, H = 160, 90
CPU = os.cpu_count() or 4
JOBS = max(2, min(CPU, 8))          # each ffmpeg is multi-threaded: more workers only thrash RAM/disk
AR = re.compile('[\u0600-\u06FF]')
CACHE_V = 'v7'   # bump whenever analyze() changes -> old scores re-computed automatically
SKILL = os.path.dirname(HERE)
FPS = 30                            # set per edit: 24 for the cinematic look (film cadence), 30 otherwise

def run(cmd, timeout=None):
    try: r = sp.run(cmd, stdout=sp.PIPE, stderr=sp.PIPE, timeout=timeout)
    except FileNotFoundError: raise RuntimeError(f'{cmd[0]} not installed / not on PATH')
    except sp.TimeoutExpired: raise RuntimeError(f'{os.path.basename(cmd[0])} timed out after {timeout}s')
    if r.returncode:
        raise RuntimeError(f"{os.path.basename(cmd[0])} failed: {r.stderr.decode('utf-8', 'replace').strip()[-600:]}")
    return r

def probe(p):
    """-> (duration, (w,h)|None, has_audio)"""
    try:
        o = json.loads(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height:stream_disposition=attached_pic',
                            '-of', 'json', p], timeout=60).stdout)
        st = o.get('streams', [])
        v = next((s for s in st if s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic')), None)
        return float(o.get('format', {}).get('duration') or 0), (v['width'], v['height']) if v else None, any(s['codec_type'] == 'audio' for s in st)
    except Exception: return 0.0, None, False

HDR_TF = ('smpte2084', 'arib-std-b67')          # PQ / HLG: iPhone & Android shoot HDR by default
TM = 'zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,'
_memo = {}
def is_hdr(p):
    try: return run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_transfer',
                     '-of', 'csv=p=0', p], timeout=30).stdout.decode().strip() in HDR_TF
    except Exception: return False

def has_filter(name):
    if 'filters' not in _memo:
        try: _memo['filters'] = run(['ffmpeg', '-hide_banner', '-filters']).stdout.decode()
        except Exception: _memo['filters'] = ''
    return f' {name} ' in _memo['filters']
def can_tonemap(): return has_filter('zscale') and has_filter('tonemap')

def src_fps(p):
    try:
        a, b = run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=avg_frame_rate',
                    '-of', 'csv=p=0', p], timeout=30).stdout.decode().strip().split('/')
        return float(a) / float(b or 1)
    except Exception: return 30.

def online():
    if 'net' not in _memo:
        try: cc_fetch._get('https://api.openverse.org/v1/audio/?q=whoosh&page_size=1', timeout=6); _memo['net'] = True
        except Exception: _memo['net'] = bool(os.environ.get('FREESOUND_API_KEY')) and False
    return _memo['net']

def reframe(p, ss, d, rw, rh, hdr):
    """smart reframe: when the source aspect differs from the delivery (16:9 -> 9:16), keep the SUBJECT in frame
    (detail + colour + motion saliency over 3 frames) instead of a dumb centre crop. Returns (axis, centre 0..1) or None."""
    try:
        vf = (TM if hdr and can_tonemap() else '') + f'fps={3 / max(d, .3):.4f},scale=192:-2'
        raw = run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', p, '-t', f'{max(d, .3):.3f}', '-an', '-vf', vf, '-frames:v', '3',
                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], timeout=120).stdout
        hdr_probe = run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', p, '-frames:v', '1', '-vf', 'scale=192:-2', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], timeout=60).stdout
        h = len(hdr_probe) // 192
        if h < 8: return None
        n = len(raw) // (192 * h * 3)
        if n < 1: return None
        f = np.frombuffer(raw[:n * 192 * h * 3], np.uint8).reshape(n, h, 192, 3).astype(np.float32) / 255
    except Exception: return None
    src_ar, dst_ar = 192 / h, rw / rh
    if abs(src_ar - dst_ar) / dst_ar < .06: return None
    y = luma(f)
    sal = np.abs(np.gradient(y, axis=1)) + np.abs(np.gradient(y, axis=2)) + .5 * (f.max(-1) - f.min(-1))
    if n > 1: sal = sal + 2 * np.abs(np.diff(y, axis=0)).mean(0)[None]
    sal = sal.mean(0)
    if src_ar > dst_ar:                                               # wider source -> pick the best horizontal window
        prof = sal.mean(0); win = max(1, int(round(192 * dst_ar / src_ar)))
        cs = np.convolve(prof, np.ones(win), 'valid'); cs *= 1 - .15 * np.abs(np.linspace(-1, 1, len(cs)))   # mild centre prior
        return 'x', float((np.argmax(cs) + win / 2) / 192)
    prof = sal.mean(1); win = max(1, int(round(h * src_ar / dst_ar)))
    cs = np.convolve(prof, np.ones(win), 'valid'); cs *= 1 - .25 * np.linspace(0, 1, len(cs))                 # faces/horizons sit high
    return 'y', float((np.argmax(cs) + win / 2) / h)

def ramp_expr(r0, r1, f1, f2, d):
    """eased speed ramp. r = output seconds per input second (r<1 fast, r>1 slow-mo); r changes linearly between f1..f2
    (fractions of the input). Returns (setpts expression, input seconds needed to fill d output seconds)."""
    def out(T, Tin):
        T1, T2 = f1 * Tin, f2 * Tin; D = max(T2 - T1, 1e-6)
        if T < T1: return r0 * T
        if T < T2: return r0 * T1 + r0 * (T - T1) + (r1 - r0) * (T - T1) ** 2 / (2 * D)
        return r0 * T1 + r0 * D + (r1 - r0) * D / 2 + r1 * (T - T2)
    lo, hi = .01, d * 10
    for _ in range(60):                                              # bisection: out(Tin, Tin) == d
        mid = (lo + hi) / 2
        if out(mid, mid) < d: lo = mid
        else: hi = mid
    Tin = hi; T1, T2 = f1 * Tin, f2 * Tin; D = max(T2 - T1, 1e-6)
    A = r0 * T1; B = A + r0 * D + (r1 - r0) * D / 2
    e = (f'if(lt(T,{T1:.4f}),{r0:.4f}*T,if(lt(T,{T2:.4f}),{A:.4f}+{r0:.4f}*(T-{T1:.4f})+{(r1 - r0) / (2 * D):.5f}*(T-{T1:.4f})*(T-{T1:.4f}),'
         f'{B:.4f}+{r1:.4f}*(T-{T2:.4f})))')
    return f"setpts=PTS-STARTPTS,setpts='({e})/TB',", Tin

def loudness(p):
    try:
        e = sp.run(['ffmpeg', '-hide_banner', '-i', p, '-vn', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                   stderr=sp.PIPE, text=True, errors='replace', timeout=600).stderr
        return json.loads(e[e.rindex('{'):e.rindex('}') + 1])
    except Exception: return None

def word_in(w, txt): return re.search(r'(?<!\w)' + re.escape(w.lower()) + r'(?!\w)', txt) is not None

def font():
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf',
              '/Library/Fonts/Arial Unicode.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/Library/Fonts/Arial.ttf',
              'C:/Windows/Fonts/arialbd.ttf', 'C:/Windows/Fonts/arial.ttf', 'C:/Windows/Fonts/segoeui.ttf'):
        if os.path.exists(f): return f
    return None

def esc(p): return p.replace('\\', '/').replace(':', '\\:').replace("'", "\\'")

def read_json(p):
    try: return json.load(open(p, encoding='utf-8-sig'))            # -sig: Windows Notepad BOM
    except json.JSONDecodeError as e: sys.exit(f'G2 FAIL: {os.path.basename(p)} is not valid JSON (line {e.lineno}: {e.msg})')
    except OSError as e: sys.exit(f'G2 FAIL: cannot read {p}: {e}')

def workdir(fo):
    d = os.path.join(fo, '.cinecut')
    try:
        os.makedirs(d, exist_ok=True); t = os.path.join(d, '.w'); open(t, 'w').close(); os.remove(t); return d
    except OSError:
        d = os.path.join(os.path.expanduser('~'), '.cache', 'cinecut', hashlib.md5(fo.encode()).hexdigest()[:12])
        os.makedirs(d, exist_ok=True); return d

def save_json(p, obj):          # atomic: a crash or a 2nd user mid-write never corrupts the cache
    t = f'{p}.{os.getpid()}.tmp'; json.dump(obj, open(t, 'w', encoding='utf-8')); os.replace(t, p)

def luma(f): return f @ np.array([.299, .587, .114], np.float32)

# ---------- shot analysis: finds the best MOMENTS inside each clip ----------
def frames(p, fps, d, hdr):
    pre = ['-skip_frame', 'nokey'] if d > 120 else []                # long clips: keyframes only -> 10x faster
    vf = (TM if hdr and can_tonemap() else '') + f'fps={fps},scale={W}:{H}'
    raw = run(['ffmpeg', '-v', 'error'] + pre + ['-i', p, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
              timeout=max(300, d * 2)).stdout
    n = len(raw) // (W * H * 3)
    return np.frombuffer(raw[:n * W * H * 3], np.uint8).reshape(n, H, W, 3).astype(np.float32) / 255

def analyze(p, d, hdr):
    """-> (wins, log, why_rejected). Each win = a usable moment: start, len, score, motion, jitter, size, signature, colour stats."""
    fps = 2 if d < 120 else 240 / d
    f = frames(p, fps, d, hdr)
    if len(f) < 2: return [], None, 'undecodable'
    y0 = luma(f)
    if y0.mean() < .025 or y0.std((1, 2)).mean() < .012: return [], None, 'black/blank'   # night shots (~.05) stay
    log = cc_color.detect_log(p, f)
    fd = cc_color.to_display(f, log)                                 # judge the picture as it will look, not the flat log
    fs = cc_color.to_display(f, 'slog3') if log == 'slog3' else f   # colour-stat space (matches the LUT input)
    y = luma(fd)
    lapi = np.abs(4 * y[:, 1:-1, 1:-1] - y[:, :-2, 1:-1] - y[:, 2:, 1:-1] - y[:, 1:-1, :-2] - y[:, 1:-1, 2:])
    sharp = np.clip(lapi.mean((1, 2)) / .06, 0, 1)
    contrast = np.clip(y.std((1, 2)) / .25, 0, 1)
    rg = fd[..., 0] - fd[..., 1]; yb = .5 * (fd[..., 0] + fd[..., 1]) - fd[..., 2]
    color = np.clip((np.hypot(rg.std((1, 2)), yb.std((1, 2))) + .3 * np.hypot(rg.mean((1, 2)), yb.mean((1, 2)))) / .25, 0, 1)
    expo = 1 - np.clip(np.abs(y.mean((1, 2)) - .42) / .42, 0, 1)
    clipped = ((y > .98).mean((1, 2)) + (y < .02).mean((1, 2)))      # blown highlights / crushed blacks
    g = np.abs(np.diff(y, axis=2))
    thirds = np.clip((g[:, :, W//3-8:W//3+8].mean((1, 2)) + g[:, :, 2*W//3-8:2*W//3+8].mean((1, 2))) / (2 * g.mean((1, 2)) + 1e-6) - .8, 0, 1)
    mot = np.r_[0, np.abs(np.diff(y, axis=0)).mean((1, 2))] * min(1, fps / 2) ** 0
    smooth = np.exp(-((mot - .025) / .03) ** 2)                      # slow deliberate camera = cinematic
    rel = lapi.mean((1, 2)) / (np.percentile(lapi.mean((1, 2)), 90) + 1e-6)   # focus relative to this clip's sharpest moment
    soft = np.clip(.6 - rel, 0, .6) / .6
    s = -.45*soft + .25*sharp + .15*contrast + .2*color + .15*expo + .1*thirds + .15*smooth - .6*np.clip(clipped * 4, 0, 1)
    tiles = lapi[:, :80, :150].reshape(len(f), 8, 10, 15, 10).mean((2, 4))
    detail = (tiles > .03).mean((1, 2))                              # detail spread -> shot size
    sig = y[:, :84, :160].reshape(len(f), 6, 14, 8, 20).mean((2, 4)).reshape(len(f), 48)
    F = np.fft.fft2(y - y.mean((1, 2), keepdims=True))             # global pan direction between samples (phase correlation)
    R = F[1:] * np.conj(F[:-1]); R /= np.abs(R) + 1e-9
    pk = np.abs(np.fft.ifft2(R)).reshape(len(f) - 1, -1).argmax(1)
    dxs = (pk % W).astype(float); dxs[dxs > W / 2] -= W
    dx = np.r_[0, dxs]                                              # +: picture content moves right
    cut = mot > .15                                                  # whip-pan / hard cut / shake inside the take
    n = max(1, int(round(2.5 * fps)))
    if len(s) >= n:
        k1 = np.ones(n) / n
        ws = np.convolve(s, k1, 'valid'); bad = np.convolve(cut.astype(float), np.ones(n), 'valid') > 0
        mm = np.convolve(mot, k1, 'valid'); jit = np.sqrt(np.maximum(np.convolve(mot ** 2, k1, 'valid') - mm ** 2, 0))
    else:
        n = len(s); ws = np.array([s.mean()]); bad = np.array([cut.any() and len(s) > 2]); mm = np.array([mot.mean()]); jit = np.array([mot.std()])
    ws = ws - 15 * jit - .5 * np.clip((mm - .055) / .05, 0, 1)        # handheld jitter / frantic camera kills 'cinematic'
    ws[bad] -= 5
    kmax = min(12, 2 + int(d / 15))
    out, used, sigs = [], np.zeros(len(s), bool), []
    for i in np.argsort(-ws):
        if len(out) >= kmax: break
        t = i / fps
        if used[i:i + n].any() or t + .6 > d or ws[i] < -2: continue
        sg = sig[i:i + n].mean(0)
        if any(np.abs(sg - o).mean() < .035 for o in sigs): continue  # same framing as a moment we already have
        used[max(0, i - n):i + 2 * n] = True; sigs.append(sg)
        dt = detail[i:i + n].mean()
        out.append(dict(start=round(t, 2), len=round(min(n / fps, d - t), 2), score=round(float(ws[i]), 4),
                        motion=round(float(np.clip(mm[i] / .08, 0, 1)), 4), jit=round(float(jit[i]), 4),
                        size='wide' if dt > .5 else 'close' if dt < .22 else 'med', dx=round(float(np.median(dx[i:i + n])), 2),
                        sig=[int(v * 255) for v in sg], lab=[round(v, 2) for v in cc_color.lab_stats(fs[i:i + n])]))
    return out, log, (None if out else 'no stable moment')

def index(fo):
    """G0 asset gate. Cached by path+size+mtime. IDs are PERMANENT per file (never shift when files are added)."""
    wd = workdir(fo); cp = os.path.join(wd, 'cache.json')
    files = sorted(os.path.join(r, f) for r, ds, fs in os.walk(fo) for f in fs
                   if f.lower().endswith(VID) and not f.startswith('.') and not f.lower().endswith(('.cc.mp4', '.cc.mov'))
                   and '.cinecut' not in os.path.relpath(r, fo).split(os.sep) and not r.endswith('_project'))
    try: cache = json.load(open(cp, encoding='utf-8'))
    except Exception: cache = {}
    ids = cache.pop('_ids', {}); nxt = cache.pop('_next', len(ids))
    def one(p):
        try: st = os.stat(p)
        except OSError: return None, None
        key = hashlib.md5(f'{CACHE_V}|{p}|{st.st_size}|{st.st_mtime}'.encode()).hexdigest()
        if key in cache: return key, cache[key]
        d, wh, au = probe(p)
        if not wh: return key, dict(file=p, bad='no video stream / corrupt')
        if d < 0.8: return key, dict(file=p, bad='too short')
        hdr = is_hdr(p)
        try: wins, log, why = analyze(p, d, hdr)
        except Exception as e: return key, dict(file=p, bad='decode error ' + str(e)[-80:])
        if why: return key, dict(file=p, bad=why)
        return key, dict(file=p, dur=d, wh=wh, audio=au, hdr=hdr, log=log, wins=wins)
    with ThreadPoolExecutor(JOBS) as ex: res = {k: v for k, v in ex.map(one, files) if k}
    assets = []
    for _, a in sorted(res.items(), key=lambda kv: kv[1]['file']):
        rel = os.path.relpath(a['file'], fo)
        if rel not in ids: ids[rel] = f'c{nxt:03d}'; nxt += 1
        assets.append(dict(a, id=ids[rel]))
    try: save_json(cp, dict(res, _ids=ids, _next=nxt))
    except OSError: pass
    return assets, wd

def _grab(src, t, o, label, ff, w=384, h=216):
    lab = f",drawtext=text='{label}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6" + (f":fontfile='{esc(ff)}'" if ff else '')
    for vf in (f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:-1:-1{lab}', f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:-1:-1'):
        sp.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', src, '-frames:v', '1', '-vf', vf, o], stderr=sp.DEVNULL)
        if os.path.exists(o): return o
    return None

def _tile(thumbs, wd, prefix, cols=4):
    th = os.path.join(wd, 'th_' + prefix); shutil.rmtree(th, ignore_errors=True); os.makedirs(th)
    for i, t in enumerate(thumbs): os.replace(t, os.path.join(th, f'{i:05d}.jpg'))
    out = []
    for s in range(0, len(thumbs), cols * 4):
        o = os.path.join(wd, f'{prefix}_{s // (cols * 4):02d}.jpg')
        sp.run(['ffmpeg', '-v', 'error', '-y', '-start_number', str(s), '-i', os.path.join(th, '%05d.jpg'), '-frames:v', '1',
                '-vf', f'tile={cols}x4:padding=4:color=black', '-q:v', '5', o]); out.append(o)
    shutil.rmtree(th, ignore_errors=True)
    return out

def sheets(wd, assets):
    """1 labelled best moment per clip, 4x4 grid per JPG -> 200 clips = 13 images. Reused when the asset set is unchanged."""
    good = [a for a in assets if 'bad' not in a and a['wins']]
    sig = hashlib.md5('|'.join(f"{a['id']}{a['file']}{a['dur']}" for a in good).encode()).hexdigest()
    sf = os.path.join(wd, 'sheets.sig')
    old = sorted(f for f in os.listdir(wd) if f.startswith('sheet_'))
    if old and os.path.exists(sf) and open(sf).read() == sig: return [os.path.join(wd, f) for f in old]
    for f in old: os.remove(os.path.join(wd, f))
    tmp = os.path.join(wd, 'tmpth'); os.makedirs(tmp, exist_ok=True); ff = font()
    def one(a):
        w0 = a['wins'][0]
        tag = ' LOG' if a.get('log') else ' HDR' if a.get('hdr') else ''
        return _grab(a['file'], min(w0['start'] + w0['len'] / 2, a['dur'] - .1), os.path.join(tmp, a['id'] + '.jpg'),
                     f"{a['id']} {a['dur']:.0f}s{tag}", ff)
    with ThreadPoolExecutor(JOBS) as ex: th = [t for t in ex.map(one, good) if t]
    out = _tile(th, wd, 'sheet'); shutil.rmtree(tmp, ignore_errors=True); open(sf, 'w').write(sig)
    return out

def peek(wd, assets, ids):
    """every candidate moment of the given clips -> labels 'c012@45' usable directly in plan clips."""
    by = {a['id']: a for a in assets if 'bad' not in a}
    tmp = os.path.join(wd, 'tmppk'); os.makedirs(tmp, exist_ok=True); ff = font(); jobs = []
    for i in ids:
        a = by.get(i)
        if not a: print(f'unknown id {i}'); continue
        for w in sorted(a['wins'], key=lambda w: w['start']):
            jobs.append((a, w))
    def one(j):
        a, w = j; t = w['start'] + w['len'] / 2
        return _grab(a['file'], t, os.path.join(tmp, f"{a['id']}_{int(w['start'] * 10):06d}.jpg"), f"{a['id']}@{int(w['start'])} {w['size']}", ff, 320, 180)
    with ThreadPoolExecutor(JOBS) as ex: th = [t for t in ex.map(one, jobs) if t]
    out = _tile(th, wd, 'peek', cols=4); shutil.rmtree(tmp, ignore_errors=True)
    return out

# ---------- rhythm: music beats, or a built-in story arc when there is no music ----------
def beats(music, sr=11025, hop=256):
    x = np.frombuffer(run(['ffmpeg', '-v', 'error', '-i', music, '-vn', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-']).stdout, np.float32)
    mlen = len(x) / sr
    if mlen < 3 or not np.isfinite(x).all() or np.abs(x).max() < 1e-4: raise RuntimeError('music too short or silent')
    nf = 1024; fr = (len(x) - nf) // hop
    idx = np.arange(nf)[None] + hop * np.arange(fr)[:, None]
    S = np.log1p(10 * np.abs(np.fft.rfft(x[idx] * np.hanning(nf), axis=1)))
    flux = np.r_[0, np.maximum(0, np.diff(S, axis=0)).sum(1)]; flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    rms = np.sqrt((x[idx] ** 2).mean(1)); fps = sr / hop
    ac = np.correlate(flux, flux, 'full')[len(flux) - 1:] if len(flux) < 60000 else \
        np.fft.irfft(np.abs(np.fft.rfft(flux, 2 * len(flux))) ** 2)[:len(flux)]
    lags = np.arange(int(fps * 60 / 180), min(int(fps * 60 / 70), len(ac) - 1))
    period = int(lags[np.argmax(ac[lags] * np.exp(-.5 * np.log2(60 * fps / lags / 120) ** 2))])
    phase = max(range(period), key=lambda p: flux[p::period].sum())
    b, pos = [], phase
    while pos < len(flux):
        lo = max(0, pos - 3); pk = lo + int(np.argmax(flux[lo:pos + 4])); b.append(pk); pos = pk + period
    bt = np.array(b) / fps
    en = np.array([rms[int(t * fps):int(t * fps) + period].mean() for t in bt]); en /= en.max() + 1e-9
    return bt, en, 60 * fps / period, mlen

def loop_beats(bt, en, mlen, total):
    if mlen >= total: return bt, en
    k = int(np.ceil(total / mlen))
    return np.concatenate([bt + i * mlen for i in range(k)]), np.tile(en, k)

def story_arc(total, step=.5):
    """no music: HOOK fast -> BUILD rising -> PEAK fast -> RESOLVE slow. Same shape a trailer editor cuts to."""
    bt = np.arange(0, total, step); x = bt / max(total, 1e-6)
    en = np.select([x < .12, x < .55, x < .82], [.85, .35 + .45 * (x - .12) / .43, 1.0], .2)
    return bt, en

def find_peak(bt, en, total):
    if len(en) < 12: return None
    es = np.convolve(en, np.ones(4) / 4, 'same'); k = 8
    rise = np.r_[np.zeros(k), es[k:] - es[:-k]]
    ok = (bt > .3 * total) & (bt < .85 * total)
    if not ok.any(): return None
    i = int(np.argmax(np.where(ok, rise, -9)))
    return float(bt[i]) if rise[i] > .05 else None

def cut_points(bt, en, total, pace=1.0, min_shot=.55):
    hi, lo = np.percentile(en, 75), np.percentile(en, 35)
    cuts, i = [0.0], 0
    while i < len(bt):
        i += max(1, round((1 if en[i] >= hi else 4 if en[i] < lo else 2) / pace))   # drop=every beat, calm=every bar
        if i < len(bt) and bt[i] - cuts[-1] >= min_shot and bt[i] < total - min_shot: cuts.append(float(bt[i]))
    if len(cuts) == 1: cuts += [float(t) for t in np.arange(2.5 / pace, total - min_shot, 2.5 / pace)]
    return cuts + [total]

def force_cut(cuts, t, min_gap=.6):
    if t is None or t <= min_gap or t >= cuts[-1] - .3: return cuts
    near = min(cuts, key=lambda c: abs(c - t))
    if abs(near - t) < min_gap:
        if 0 < near < cuts[-1]: cuts = [c for c in cuts if c != near]
        else: return cuts
    return sorted(set(cuts + [t]))

# ---------- narration ----------
def tts(lines, voice, rate, tmp):
    """edge-tts (neural) -> espeak-ng fallback. Returns [(path|None, dur, engine)]."""
    def ok(p): return p and os.path.exists(p) and os.path.getsize(p) > 1000 and probe(p)[0] > .2
    dead = []
    def one(a):
        i, line = a; o = os.path.join(tmp, f'narration_{i + 1:02d}.mp3')
        if shutil.which('edge-tts'):
            for attempt in range(3):
                if dead: break
                try:
                    run(['edge-tts', f'--voice={voice}', f'--rate={rate}', f'--text={line}', f'--write-media={o}'], timeout=60)
                    if ok(o): return o, 'edge'
                except Exception as e:
                    m = str(e)
                    if any(k in m for k in ('Name or service', 'getaddrinfo', 'Cannot connect', 'No audio', 'Invalid voice', 'not found')):
                        dead.append(m); print(f'G3 WARN edge-tts unavailable: {m[-100:]}'); break
                    time.sleep(1.5 * (attempt + 1))
        for e in ('espeak-ng', 'espeak'):
            if shutil.which(e):
                w = o[:-4] + '.wav'
                try: run([e, '-v', 'ar' if AR.search(line) else 'en', '-s', '150', '-w', w, '--', line], timeout=60)
                except Exception: continue
                if ok(w): return w, 'espeak'
        return None, 'none'
    if not lines: return []
    outs = [one((0, lines[0]))]
    with ThreadPoolExecutor(4) as ex: outs += list(ex.map(one, list(enumerate(lines))[1:]))
    return [(o, probe(o)[0] if o else 0, eng) for o, eng in outs]

# ---------- G2 plan gate ----------
def brand(plan):
    n = plan.get('brand')
    if not n: return None
    f = n if os.path.exists(n) else os.path.join(SKILL, 'brand', f'{n}.json')
    if not os.path.exists(f): sys.exit(f'G2 FAIL: brand file not found: {n}')
    return read_json(f)

def clip_ref(c): return str(c).split('@')[0]

def gate_plan(plan, ids, fo):
    errs = []
    lines = plan.get('lines', [])
    if not isinstance(lines, list): errs.append('plan.lines must be a list'); lines = []
    for i, l in enumerate(lines):
        if not isinstance(l, dict): errs.append(f'line{i}: must be an object'); continue
        txt = str(l.get('text', ''))
        if not txt.strip(): errs.append(f'line{i}: empty text')
        if len(txt.split()) > 25: errs.append(f'line{i}: >25 words (too slow)')
        cl = l.get('clips', [])
        if not isinstance(cl, list): errs.append(f'line{i}: clips must be a list'); continue
        bad = [c for c in cl if clip_ref(c) not in ids]
        if bad: errs.append(f'line{i}: unknown clips {bad}')
        bad_t = [c for c in cl if '@' in str(c) and not re.fullmatch(r'c\d+@\d+(\.\d+)?', str(c))]
        if bad_t: errs.append(f'line{i}: bad moment refs {bad_t} (use c012@45)')
        if AR.search(txt) and not str(plan.get('voice', '')).startswith('ar-'): print(f'G2 WARN line{i} Arabic text but voice is not ar-*')
    for k in ('sequence', 'avoid'):
        v = plan.get(k, [])
        if not isinstance(v, list) or [c for c in v if clip_ref(c) not in ids]: errs.append(f'{k} must be a list of known clip ids')
    if plan.get('ratio', '16:9') not in ('16:9', '9:16', '1:1'): errs.append('ratio must be 16:9|9:16|1:1')
    f_ = plan.get('formats')
    if f_ is not None and (not isinstance(f_, list) or not f_ or any(r not in ('16:9', '9:16', '1:1') for r in f_)): errs.append('formats must be a list of 16:9|9:16|1:1')
    if plan.get('stabilize', 'auto') not in ('auto', 'all', 'off'): errs.append('stabilize must be auto|all|off')
    if plan.get('subs', 'en') not in ('en', 'ar', 'both', 'none'): errs.append('subs must be en|ar|both|none')
    if plan.get('sound', 'auto') not in ('auto', 'music', 'sfx', 'nat', 'none'): errs.append('sound must be auto|music|sfx|nat|none')
    if plan.get('grade', 'cinematic') not in ('cinematic', 'match', 'none', True, False): errs.append('grade must be cinematic|match|none')
    for k, lo, hi in (('pace', .3, 4), ('duration', 3, 3600)):
        v = plan.get(k)
        if v is not None and (not isinstance(v, (int, float)) or not lo <= v <= hi): errs.append(f'{k} must be a number {lo}-{hi}')
    b = brand(plan)
    if b:
        txt = ' '.join(str(l.get('text', '')) + ' ' + str(l.get('text_ar', '')) for l in lines if isinstance(l, dict)).lower() + ' ' + str(plan.get('cta', '')).lower()
        errs += [f'banned phrase "{w}"' for w in b.get('banned', []) if word_in(w, txt)]
        for w in b.get('warn', []):
            if word_in(w, txt): print(f'G2 WARN "{w}" -> check brand/ducon-rules.md')
        dv = b.get('divisions', {}).get(plan.get('division', ''))
        if dv is None: errs.append(f'division must be one of {list(b.get("divisions", {}))}')
        else:
            for k in ('logo', 'cta'):
                if dv.get(k) and not plan.get(k): plan[k] = dv[k]
            if dv.get('cta_required') and not plan.get('cta'): errs.append('this division needs on-screen cta (WhatsApp number)')
            if not plan.get('cta') and not plan.get('no_cta'):
                errs.append('every Ducon video ends with a CTA: set "cta" text, or make last line a CTA voiceover + "no_cta":true')
            if not plan.get('logo'): print('G2 WARN no logo set: Lama requires the division logo to show')
        plan.setdefault('hook', b.get('hook_max_sec', 1.5))
    if plan.get('subs') in ('ar', 'both') and not all(isinstance(l, dict) and l.get('text_ar') for l in lines):
        errs.append('subs ar/both needs text_ar on every line')
    for k in ('logo', 'music'):
        p = plan.get(k)
        if p and not os.path.isabs(p): p = plan[k] = os.path.join(fo, p)
        if p and not os.path.exists(p): errs.append(f'{k} not found {p}')
    return errs

# ---------- subtitles + logo + CTA ----------
def write_srt(path, spans, key, maxw=6):
    f = lambda x: f'{int(x // 3600):02}:{int(x % 3600 // 60):02}:{int(x % 60):02},{int(round(x % 1 * 1000)) % 1000:03}'
    out, n = [], 0
    for a, _, l, _, d in spans:
        w = str(l[key]).split(); t = a; chunks, cur = [], []
        for x in w:
            cur.append(x)
            if x[-1] in '.,!?،؛:' or len(cur) >= maxw: chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        for c in chunks:
            dd = d * len(c) / len(w); n += 1
            out.append(f'{n}\n{f(t)} --> {f(t + dd)}\n{" ".join(c)}\n'); t += dd
    open(path, 'w', encoding='utf-8').write('\n'.join(out)); return path

def finish(out, plan, srts, rw, rh, total, tmp, preset):
    vf, ins = [], ['-i', out]
    which = plan.get('subs', 'en' if 'en' in srts else 'none')
    ff = font(); fname = 'DejaVu Sans' if ff and 'DejaVu' in ff else 'Arial'
    for lang in (['en', 'ar'] if which == 'both' else [which]):
        if lang in srts:
            safe = os.path.join(tmp, f'sub_{lang}.srt'); shutil.copy(srts[lang], safe)
            mv = 40 if lang == 'en' or which != 'both' else 75
            vf.append(f"subtitles='{esc(safe)}':force_style='FontName={fname},Fontsize={11 if rh > rw else 15},Bold=1,Outline=1.5,Shadow=0,MarginV={mv},Alignment=2,WrapStyle=2'")
    if plan.get('cta'):
        cta = str(plan['cta']).strip(); tf = os.path.join(tmp, 'cta.txt'); open(tf, 'w', encoding='utf-8').write(cta)
        fz = min(int(min(rw, rh) * .05), int(rw * .88 / (.6 * max(len(cta), 1))))
        vf.append(f"drawtext=textfile='{esc(tf)}'" + (f":fontfile='{esc(ff)}'" if ff else '') +
                  f":expansion=none:fontsize={fz}:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw={fz // 2}"
                  f":x=(w-tw)/2:y=h*0.62:enable='gte(t,{max(0, total - 3.5):.2f})'")
    if plan.get('title'):                                            # lower-third: project name, fades in at 1s, out at 4.5s
        alpha = "if(lt(t,1),0,if(lt(t,1.5),(t-1)/0.5,if(lt(t,4),1,if(lt(t,4.5),(4.5-t)/0.5,0))))"
        for j, (txt, sz, yy) in enumerate(((plan['title'], .042, .80), (plan.get('subtitle', ''), .026, .80 + .055))):
            if not str(txt).strip(): continue
            tf = os.path.join(tmp, f'title{j}.txt'); open(tf, 'w', encoding='utf-8').write(str(txt).strip())
            fz = int(min(rw, rh) * sz * (1.6 if rh > rw else 1))
            vf.append(f"drawtext=textfile='{esc(tf)}'" + (f":fontfile='{esc(ff)}'" if ff else '') +
                      f":expansion=none:fontsize={fz}:fontcolor=white:shadowcolor=black@0.6:shadowx=2:shadowy=2"
                      f":x=w*0.07:y=h*{yy if rh <= rw else yy - .12:.3f}:alpha='{alpha}'")
    if plan.get('fade_out', True): vf.append(f'fade=t=out:st={max(0, total - .5):.3f}:d=0.5')
    chain = ','.join(vf) or 'null'
    if plan.get('logo'):
        ins += ['-i', plan['logo']]; lw = int(min(rw, rh) * .2)
        fc = f'[1:v]scale={lw}:-1,format=rgba[lg];[0:v]{chain}[b];[b][lg]overlay=W-w-{rw // 30}:{rh // 30}:eof_action=repeat[v]'
    else: fc = f'[0:v]{chain}[v]'
    tgt = float(plan.get('loudness', -14))                           # social platforms normalise to about -14 LUFS
    m = loudness(out); af = f'loudnorm=I={tgt}:TP=-1.5:LRA=11'
    if m:
        af += (f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
               f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    if plan.get('fade_out', True): af += f',afade=t=out:st={max(0, total - .6):.3f}:d=0.6'
    tmpo = os.path.join(tmp, 'fin.mp4')
    q = ['-preset', 'ultrafast', '-crf', '20'] if preset == 'ultrafast' else ['-preset', 'medium', '-crf', '17', '-tune', 'film']
    run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[v]', '-map', '0:a', '-c:v', 'libx264'] + q +
        ['-pix_fmt', 'yuv420p', '-af', af, '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-t', f'{total:.3f}', '-movflags', '+faststart', tmpo])
    shutil.move(tmpo, out)

# ---------- G4 QC ----------
def qc(out, total, nslots, nar, spans, nlines):
    d, wh, au = probe(out); fails = []
    if not wh: return ['output has no video stream']
    if nslots and total / nslots > 3.5 and total < 120: fails.append(f'avg shot {total / nslots:.1f}s = too slow, raise pace')
    if abs(d - total) > .5: fails.append(f'duration {d:.1f}!={total:.1f}')
    bl = sp.run(['ffmpeg', '-i', out, '-vf', 'blackdetect=d=0.4:pix_th=0.08', '-an', '-f', 'null', '-'], stderr=sp.PIPE, text=True, errors='replace').stderr
    if bl.count('black_start') > 0: fails.append(f'{bl.count("black_start")} black gaps')
    vd = sp.run(['ffmpeg', '-i', out, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], stderr=sp.PIPE, text=True, errors='replace').stderr
    mx = next((float(l.split(':')[1].split()[0]) for l in vd.splitlines() if 'max_volume' in l), None)
    mean = next((float(l.split(':')[1].split()[0]) for l in vd.splitlines() if 'mean_volume' in l), None)
    if mx is not None and mx > -0.1: fails.append(f'clipping {mx}dB')
    if mean is not None and mean < -45: fails.append(f'audio almost silent ({mean}dB)')
    lm = loudness(out)
    if lm and abs(float(lm['input_i']) + 14) > 2: fails.append(f"loudness {lm['input_i']} LUFS (target -14)")
    bad = sum(1 for p, _, _ in nar if not p)
    if bad: fails.append(f'tts failed {bad}/{len(nar)} lines (internet? edge-tts voice name?)')
    if len(spans) < nlines - bad: fails.append(f'only {len(spans)}/{nlines} narration lines fit -> set "duration" or shorten lines')
    if any(e == 'espeak' for _, _, e in nar): fails.append('used robotic espeak voice (edge-tts unavailable) - not for publishing')
    return fails

# ---------- the editor: picks a moment for every slot like a pro would ----------
def choose(slots, pool, en_at, roles, owner, plan):
    best = pool[0]['score'] if pool else 0
    floor = max(.3, .6 * best)                                       # a pro reuses a great moment before showing a soft/shaky one
    good_pool = [w for w in pool if w['score'] >= floor] or pool[:3]
    top = good_pool[:max(len(slots) * 2 + 6, 12)]
    avoid = {clip_ref(c) for c in plan.get('avoid', [])}
    seq = [clip_ref(c) for c in plan.get('sequence', [])]
    used, picks, hist, inpts = {}, [], [], {}
    def sigd(a, b): return np.abs(np.array(a['sig']) - np.array(b['sig'])).mean() / 255
    for si, (st, d) in enumerate(slots):
        e, role = en_at(st), roles[si]
        ln = owner(st); want = [str(c) for c in ((ln or {}).get('clips') or [])]
        cand = []
        for c in want:
            cid, _, at = c.partition('@')
            ws = [w for w in pool if w['id'] == cid]
            if at and ws:
                t = float(at); w = min(ws, key=lambda w: abs(w['start'] - t))
                if abs(w['start'] - t) > 3: w = dict(w, start=t, len=2.5)
                ws = [w]
            cand += [w for w in ws if w not in cand]
        forced = si < len(seq) and any(w['id'] == seq[si] for w in pool)
        if forced:                                                   # the director's explicit order wins
            cand = [w for w in pool if w['id'] == seq[si]]
            if '@' in plan['sequence'][si]:
                t = float(plan['sequence'][si].split('@')[1]); cand = [min(cand, key=lambda w: abs(w['start'] - t))]
        elif len({w['id'] for w in cand}) < 2: cand += [w for w in top if w not in cand]
        if not forced: cand = [w for w in cand if w['score'] >= floor or w['id'] in {c.partition('@')[0] for c in want if '@' in c}] or cand
        cand = [w for w in cand if w['id'] not in avoid] or cand
        prev = hist[-1] if hist else None
        def cost(w):
            c = -w['score'] + .8 * abs(w['motion'] - e) + 2.5 * w.get('jit', 0)
            c += 1.5 * used.get((w['id'], w['start']), 0)
            if any(h['id'] == w['id'] and abs(h['start'] - w['start']) < 1 for h in hist[-6:]): c += 3   # same moment again too soon
            if prev:
                if w['id'] == prev['id']: c += 2.0                       # jump cut
                if w['size'] == prev['size']: c += .35                   # no two wides / two closes in a row
                if (prev['size'], w['size']) in (('wide', 'med'), ('med', 'close'), ('close', 'wide'), ('wide', 'close')): c -= .15
            for h in hist[-3:]:
                if sigd(w, h) < .06: c += 1.2                            # looks like a shot we just used
            if w['dur'] - w['start'] < d: c += 5                          # not enough footage left
            if prev and abs(w.get('dx', 0)) > 1 and abs(prev.get('dx', 0)) > 1:   # screen direction: never collide two moves
                c += .45 if np.sign(w['dx']) != np.sign(prev['dx']) else -.2
            if role == 'open': c += -.6 * w['score'] - (.2 if w['size'] == 'wide' else 0) + .15 * w['motion']   # cold open on the strongest image
            elif role == 'close': c += (-.4 if w['size'] == 'wide' else .1) + .4 * w['motion'] - .3 * w['score']
            elif role == 'peak': c -= .5 * w['motion']
            if d > 2.5 and w['size'] == 'close': c += .2
            if d < .9 and w['size'] == 'wide' and w['motion'] < .2: c += .2
            return c
        w = min(cand, key=cost)
        k = used.get((w['id'], w['start']), 0); used[(w['id'], w['start'])] = k + 1
        slack = max(0, w.get('len', 2.5) - d); hi = max(0, w['dur'] - d - .05)
        opts = [min(hi, max(0, w['start'] + o)) for o in (slack / 2, 0, slack, d, -d, 2 * d, -2 * d, 3 * d)]
        prev_in = inpts.setdefault(w['id'], [])
        ss = max(opts, key=lambda o: min([abs(o - q) for q in prev_in] + [99]) - .01 * opts.index(o)) if prev_in else opts[0]
        prev_in.append(ss)                                           # a reuse always shows a part of the take we haven't seen
        picks.append((w, ss, role)); hist.append(w)
    return picks

# ---------- assemble ----------
def build(fo, assets, A, plan):
    tmp = tempfile.mkdtemp(prefix='cc_')
    try: _build(fo, assets, A, plan, tmp)
    finally: shutil.rmtree(tmp, ignore_errors=True)

def _build(fo, assets, A, plan, tmp):
    global FPS
    g0 = plan.get('grade', 'cinematic')
    FPS = int(plan.get('fps') or (24 if g0 in ('cinematic', True) and not A.nograde else 30)); cc_xml.TB = FPS
    good = {a['id']: a for a in assets if 'bad' not in a and a['wins']}
    out = os.path.abspath(A.out); os.makedirs(os.path.dirname(out), exist_ok=True)
    base = out[:-7] if out.endswith('.cc.mp4') else os.path.splitext(out)[0]
    proj = base + '_project'; os.makedirs(os.path.join(proj, 'luts'), exist_ok=True); os.makedirs(os.path.join(proj, 'audio'), exist_ok=True)
    music = plan.get('music') or A.music
    sound = plan.get('sound', 'auto')
    lines = plan.get('lines', [])
    nar = tts([str(l['text']) for l in lines], plan.get('voice', A.voice), plan.get('rate', '-5%'), tmp) if lines else []
    gap, t0 = .45, .3
    nar_len = t0 + sum(d + gap for _, d, _ in nar)
    est = float(A.dur or plan.get('duration') or (nar_len + 2 if nar else 30))
    net = plan.get('online', True) and online()
    credit_items, mrec, bt = [], None, None
    if sound in ('auto', 'music') and not music:                       # the sound director goes crate-digging
        cands = [os.path.join(fo, f) for f in sorted(os.listdir(fo)) if f.lower().endswith(AUD) and not f.startswith('.')] + cc_fetch.user_music(fo)
        mood = plan.get('music_mood')
        if not cands and (mood or sound == 'music'):
            cands = cc_fetch.fetch('music', mood or 'cinematic inspiring', want=4, offline=not net)
        pk = cc_fetch.pick_music(cands, mood, est, beats) if cands else None
        if pk:
            music, (bt, en, bpm, mlen) = pk
            mrec = next((c for c in cands if isinstance(c, dict) and c['file'] == music), None)
            if mrec: credit_items.append(mrec)
    if sound == 'auto': sound = 'music' if music else 'sfx'
    if sound != 'music': music = None
    bpm, mlen, moff = (bpm, mlen, 0.) if music and bt is not None else (120, 0, 0.)
    if music and bt is None:
        try: bt, en, bpm, mlen = beats(music)
        except Exception as e: print(f'G3 WARN music unusable ({str(e)[-80:]}) -> SFX sound design instead'); music = None; sound = 'sfx'
    total = float(A.dur or plan.get('duration') or (nar_len + 2 if nar else (min(mlen, 45) if music else 30)))
    if music and mlen > total + 1:                                    # back-time: pick the stretch of the track that builds to our peak
        best, bo = -9, 0.
        for o in [b for b in bt if b <= mlen - total] + [mlen - total]:
            m_ = (bt >= o) & (bt < o + total)
            if m_.sum() < 4: continue
            e_ = en[m_]; L = len(e_)
            sc = e_[int(L * .5):int(L * .85) + 1].mean() - .5 * e_[:max(1, int(L * .15))].mean() + (.25 if abs(o - (mlen - total)) < .5 else 0)
            if sc > best: best, bo = sc, float(o)
        moff = bo; keep = bt >= moff; bt, en = bt[keep] - moff, en[keep]
    if music: bt, en = loop_beats(bt, en, mlen - moff, total); peak = find_peak(bt, en, total)
    else: bt, en = story_arc(total); peak = .55 * total
    cuts = cut_points(bt, en, total, plan.get('pace', 1.0))
    hk = plan.get('hook', 1.5)
    if len(cuts) > 2 and cuts[1] > hk:
        near = [b for b in bt if .6 <= b <= hk]; cuts = force_cut(cuts, float(near[-1]) if near else hk)
    if peak: peak = min(cuts[1:-1], key=lambda c: abs(c - peak)) if len(cuts) > 2 else None
    cta_t = total - 3.5 if total > 8 else None
    if cta_t: cuts = force_cut(cuts, cta_t)                          # clean hero shot under the CTA / logo
    cuts = sorted(set(round(c * FPS) / FPS for c in cuts))
    slots = [(cuts[i], cuts[i + 1] - cuts[i]) for i in range(len(cuts) - 1)]
    best = max((w['score'] for a in good.values() for w in a['wins']), default=0)
    uniq = sum(1 for a in good.values() for w in a['wins'] if w['score'] >= max(.3, .6 * best))
    if uniq < .8 * len(slots) and not plan.get('pace_lock'):           # thin footage: hold shots longer instead of repeating them
        pace2 = max(.35, plan.get('pace', 1.0) * uniq / (.8 * len(slots)))
        cuts = cut_points(bt, en, total, pace2)
        if len(cuts) > 2 and cuts[1] > hk: cuts = force_cut(cuts, hk)
        if cta_t: cuts = force_cut(cuts, cta_t)
        cuts = sorted(set(round(c * FPS) / FPS for c in cuts))
        slots = [(cuts[i], cuts[i + 1] - cuts[i]) for i in range(len(cuts) - 1)]
        print(f'G3 NOTE only {uniq} strong moments -> pace {plan.get("pace", 1.0)} -> {pace2:.2f} (longer holds, no repeats)')
    if peak and len(cuts) > 2: peak = min(cuts[1:-1], key=lambda c: abs(c - peak))
    def en_at(t): return float(en[min(np.searchsorted(bt, t), len(en) - 1)])
    roles = ['open' if i == 0 else 'close' if (cta_t and st >= cta_t - .05) or i == len(slots) - 1 else
             'peak' if peak and peak <= st < peak + .25 * total else 'build' for i, (st, d) in enumerate(slots)]

    spans, t = [], t0
    for (p, d, _), l in zip(nar, lines):
        if p and t + d <= total: spans.append((t, t + d + gap, l, p, d))
        if p: t += d + gap
    def owner(s): return next((x[2] for x in spans if x[0] - .3 <= s < x[1]), None)
    if not spans and lines:                                           # no voice (tts failed): still honour each line's clips in order
        per = total / len(lines)
        def owner(s): return lines[min(int(s // per), len(lines) - 1)]

    pool = sorted([dict(w, id=i, file=a['file'], dur=a['dur'], log=a.get('log'), hdr=a.get('hdr'), audio=a.get('audio'), wh=a.get('wh'))
                   for i, a in good.items() for w in a['wins']], key=lambda w: -w['score'])
    picks = choose(slots, pool, en_at, roles, owner, plan)

    # ---- colour: match every shot to one target, then the cinematic look; one .cube per moment ----
    grade = plan.get('grade', 'cinematic'); grade = 'none' if grade is False or A.nograde else 'cinematic' if grade is True else grade
    luts = {}
    if grade != 'none':
        tgt = cc_color.target_stats([w['lab'] for w, _, _ in picks], grade)
        def mk(w):
            key = (w['id'], w['start'])
            p = os.path.join(proj, 'luts', f"{w['id']}_{int(w['start'] * 10):05d}.cube")
            cc_color.write_cube(p, lambda rgb: cc_color.shot_transform(rgb, w['log'], w['lab'], tgt, 1.0 if w['log'] else .8, grade))
            return key, p
        uniq = {(w['id'], w['start']): w for w, _, _ in picks}
        with ThreadPoolExecutor(JOBS) as ex: luts = dict(ex.map(mk, uniq.values()))

    ratio = plan.get('ratio', A.ratio)
    rw, rh = {'16:9': (1920, 1080), '9:16': (1080, 1920), '1:1': (1080, 1080)}[ratio]
    bh = int((rh - rw / 2.39) / 2)
    bars = f',drawbox=y=0:w=iw:h={bh}:c=black:t=fill,drawbox=y=ih-{bh}:w=iw:h={bh}:c=black:t=fill' if (plan.get('bars') or A.bars) and ratio == '16:9' else ''
    preset = 'ultrafast' if A.fast else 'veryfast'
    need = total * (rw * rh / 2.07e6) * 7e6
    free = shutil.disk_usage(tmp).free
    if free < need: raise RuntimeError(f'not enough temp disk: need ~{need / 1e9:.1f}GB, free {free / 1e9:.1f}GB (set TMPDIR to a bigger drive)')
    zs = can_tonemap()
    if any(w['hdr'] for w, _, _ in picks) and not zs: print('G3 WARN HDR clips but ffmpeg lacks zscale -> colors may look washed out')
    nat_lvl = {'music': .12, 'sfx': .35, 'nat': .8, 'none': .5}[sound]
    slowmo = plan.get('slowmo', grade == 'cinematic')
    speed, ramps = {}, {}
    for i, (w, ss, role) in enumerate(picks):                          # real slow motion only from high-frame-rate footage
        if slowmo and (role in ('open', 'close') or (w['motion'] < .5 and slots[i][1] >= 1.2)):
            sf = src_fps(w['file'])
            if sf >= 47:
                if role == 'close' and plan.get('ramps', grade == 'cinematic') and slots[i][1] >= 1.8:
                    ramps[i] = ('glide', 1.0, min(sf / FPS, 2.5), .3, .6)       # hero: real time, then glides into slow motion
                else: speed[i] = min(sf / FPS, 2.5)
    if plan.get('ramps', grade == 'cinematic') and peak:
        for i, (st, d) in enumerate(slots):                           # the shot that lands on the peak hit: fast -> eases to normal
            if abs(st - peak) < .05 and i not in speed and i not in ramps and d >= .8:
                ramps[i] = ('land', .4, 1.0, 0., .45)
    stab = plan.get('stabilize', 'auto'); vs = has_filter('vidstabdetect') and has_filter('vidstabtransform')
    lead = round(.25 * FPS) / FPS if sound != 'none' else 0              # J-cut: next shot's sound arrives ~6 frames early
    frames_info, stabbed = {}, set()
    def render(i):
        (st, d), (w, ss, _) = slots[i], picks[i]
        o = os.path.join(tmp, f's{i:05d}.ts'); nf = round(d * FPS); k = speed.get(i, 1)
        rpre, tin = '', d / k
        if i in ramps:
            _, r0, r1, f1, f2 = ramps[i]; rpre, tin = ramp_expr(r0, r1, f1, f2, d); k = d / tin if tin else 1
            ss = max(0, min(ss, w['dur'] - tin - .05))
        pre = (TM if w['hdr'] and zs else '') + ('scale=-2:1080,' if (w.get('wh') or (0, 0))[1] > 1200 else '')
        if stab == 'all' or (stab == 'auto' and w.get('jit', 0) > .005):   # handheld -> stabilised (2-pass vidstab, auto zoom hides edges)
            if vs:
                trf = os.path.join(tmp, f's{i:05d}.trf')
                try:
                    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', w['file'], '-t', f'{tin + .1:.3f}', '-an', '-vf',
                         pre + f"vidstabdetect=shakiness=6:accuracy=9:result='{esc(trf)}'", '-f', 'null', '-'], timeout=600)
                    pre += f"vidstabtransform=input='{esc(trf)}':smoothing=18:optzoom=1:zoomspeed=0.25:interpol=bicubic,"
                except RuntimeError: pre += 'deshake=rx=32:ry=32,'
            else: pre += 'deshake=rx=32:ry=32,'
            stabbed.add(i)
        dark = w['lab'][0] < 38
        pre += 'hqdn3d=2.5:2:6:6,' if (w['log'] or dark) else 'hqdn3d=1:1:3:3,'    # clean: stronger where the grade lifts noise
        lut = luts.get((w['id'], w['start']))
        rf = reframe(w['file'], ss, d / k, rw, rh, w['hdr']) if plan.get('reframe', True) else None
        frames_info[i] = rf
        if rf and rf[0] == 'x': geo = f"scale=-2:{rh},crop={rw}:{rh}:x='max(0,min(iw-ow,{rf[1]:.4f}*iw-ow/2))':y=0"
        elif rf: geo = f"scale={rw}:-2,crop={rw}:{rh}:x=0:y='max(0,min(ih-oh,{rf[1]:.4f}*ih-oh/2))'"
        else: geo = f'scale={rw}:{rh}:force_original_aspect_ratio=increase,crop={rw}:{rh}'
        vf = pre + (rpre or (f'setpts={k:.4f}*PTS,' if k > 1 else '')) + \
             f'{geo},fps={FPS},setsar=1' + \
             (f",lut3d=file='{esc(lut)}'" if lut else '') + ',cas=0.3' * has_filter('cas') + f'{bars},tpad=stop_mode=clone:stop_duration={d:.3f},format=yuv420p'
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', w['file'], '-frames:v', str(nf), '-an', '-sn', '-dn', '-vf', vf,
             '-c:v', 'libx264', '-preset', preset, '-crf', '20' if A.fast else '15', o], timeout=900)
        a = os.path.join(tmp, f's{i:05d}.wav'); dd = nf / FPS          # natural sound of the same moment, de-clicked
        if w['audio'] and k == 1 and i not in ramps:
            try:
                run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, ss - lead):.3f}', '-i', w['file'], '-vn', '-ac', '2', '-ar', '48000', '-af',
                     f'highpass=f=90,lowpass=f=12000,afade=t=in:d=0.03,afade=t=out:st={max(0, dd - .05):.3f}:d=0.05,apad', '-t', f'{dd:.4f}',
                     '-c:a', 'pcm_s16le', a], timeout=300); return o, a
            except RuntimeError: pass
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{dd:.4f}', '-c:a', 'pcm_s16le', a])
        return o, a
    with ThreadPoolExecutor(JOBS) as ex: parts = list(ex.map(render, range(len(slots))))
    def concat(files, dst, extra):
        lst = dst + '.txt'
        open(lst, 'w', encoding='utf-8').write(''.join("file '" + p.replace('\\', '/').replace("'", "'\\''") + "'\n" for p in files))
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst] + extra + [dst])
    vid = os.path.join(tmp, 'v.mp4'); concat([p for p, _ in parts], vid, ['-c', 'copy'])
    nat0 = os.path.join(tmp, 'nat0.wav'); concat([a for _, a in parts], nat0, ['-c', 'copy'])
    nat = os.path.join(tmp, 'nat.wav')                                  # shift the whole bed `lead` earlier = J-cuts, in sync inside each shot
    run(['ffmpeg', '-v', 'error', '-y', '-i', nat0, '-af', f'atrim=start={lead:.4f},asetpts=PTS-STARTPTS,apad', '-t', f'{total:.4f}', '-c:a', 'pcm_s16le', nat])

    # ---- sound design ----
    sig_change = {}
    for i in range(1, len(picks)):
        sig_change[round(slots[i][0], 3)] = float(np.abs(np.array(picks[i][0]['sig']) - np.array(picks[i - 1][0]['sig'])).mean() / 255)
    events = []
    if sound in ('sfx', 'music', 'nat') and plan.get('sfx', True):
        lib = cc_sound.library(SKILL, fo, online=net, used=credit_items)
        hook_end = cuts[1] if len(cuts) > 2 else None
        events = cc_sound.place(lib, cuts, total, peak if total > 10 else None, hook_end, cta_t, 'music' if sound in ('music', 'nat') else 'sfx', sig_change)
    bedf = None
    if sound == 'sfx' and plan.get('atmos', True):                    # no music -> never dead air
        bedf = cc_sound.atmos(os.path.join(tmp, 'atmos.wav'), total, peak if total > 10 else None, cuts[1] if len(cuts) > 2 else None, cta_t)

    ins, fc, k = ['-i', vid], [], 1
    bed = []
    if music:
        ins += ['-stream_loop', '-1', '-i', music]
        fc.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={moff:.3f},asetpts=PTS-STARTPTS,atrim=0:{total},'
                  f'afade=t=in:d={.05 if moff else 1},afade=t=out:st={max(0, total - 2.5)}:d=2.5,volume=0.9[m]')
        bed.append('[m]'); k += 1
    amb = None
    if plan.get('ambience') and sound != 'none':                      # real location sound bed (birds, water, city, site)
        got = cc_fetch.fetch('ambience', plan['ambience'], want=1, offline=not net)
        if got:
            amb = got[0]['file']; credit_items.append(got[0])
            ins += ['-stream_loop', '-1', '-i', amb]
            fc.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{total},afade=t=in:d=1.5,volume={.12 if music else .3}[amb]')
            bed.append('[amb]'); k += 1
        else: print('SOUND NOTE ambience not found (offline?) -> skipped')
    ins += ['-i', nat]; fc.append(f'[{k}:a]volume={nat_lvl},acompressor=threshold=0.1:ratio=3:attack=10:release=200[nat]'); bed.append('[nat]'); k += 1
    if bedf:
        ins += ['-i', bedf]; fc.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.32[atm]'); bed.append('[atm]'); k += 1
    fc.append(f"{''.join(bed)}amix=inputs={len(bed)}:normalize=0[bed]" if len(bed) > 1 else f'{bed[0]}anull[bed]')
    labs = []
    for n, (a, b, l, p, d) in enumerate(spans):
        ins += ['-i', p]; ms = int(a * 1000)
        fc.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},apad[n{n}]'); labs.append(f'[n{n}]'); k += 1
    final = ['[bd]']
    if labs:
        fc.append(f"{''.join(labs)}amix=inputs={len(labs)}:normalize=0,atrim=0:{total},asplit=2[v][sc]")
        fc.append('[bed][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[bd]'); final.append('[v]')
    else: fc.append('[bed]anull[bd]')
    fx = []
    for n, (p, st, vol, kind) in enumerate(events):
        ins += ['-i', p]; ms = int(st * 1000)
        fc.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={ms}|{ms},apad[f{n}]'); fx.append(f'[f{n}]'); k += 1
    if fx: fc.append(f"{''.join(fx)}amix=inputs={len(fx)}:normalize=0[fx]"); final.append('[fx]')
    fc.append(f"{''.join(final)}amix=inputs={len(final)}:normalize=0,atrim=0:{total},alimiter=limit=0.89[a]" if len(final) > 1
              else f"[bd]atrim=0:{total},alimiter=limit=0.89[a]")
    run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]', '-c:a', 'aac', '-b:a', '192k',
         '-c:v', 'copy', '-t', f'{total:.3f}', '-movflags', '+faststart', out])

    srts = {}
    for lang, key in (('en', 'text'), ('ar', 'text_ar')):
        if spans and all(l.get(key) for _, _, l, _, _ in spans): srts[lang] = write_srt(f'{base}.{lang}.srt', spans, key, 4 if rh > rw else 7)
    finish(out, plan, srts, rw, rh, total, tmp, preset)
    bi = max(range(len(picks)), key=lambda i: picks[i][0]['score'] - picks[i][0]['motion'] + (.3 if picks[i][0]['size'] == 'wide' else 0))
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{slots[bi][0] + slots[bi][1] / 2:.2f}', '-i', out, '-frames:v', '1', '-q:v', '2', base + '.thumb.jpg'])
    if plan.get('whatsapp'):
        run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'scale=-2:720' if rw >= rh else 'scale=720:-2', '-c:v', 'libx264',
             '-preset', 'veryfast', '-crf', '28', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', base + '.wa.cc.mp4'])

    rspeed = {i: ramp_expr(*ramps[i][1:], slots[i][1])[1] and slots[i][1] / ramp_expr(*ramps[i][1:], slots[i][1])[1] for i in ramps}
    # ---- editable project for Premiere / Resolve ----
    ad = os.path.join(proj, 'audio'); keep = {}
    def keep_copy(p):
        if p not in keep:
            q = os.path.join(ad, os.path.basename(p))
            if os.path.abspath(p) != os.path.abspath(q): shutil.copy(p, q)
            keep[p] = q
        return keep[p]
    shots = [dict(file=w['file'], src_in=ss, dur=d, seq_in=st, src_dur=w['dur'], has_audio=bool(w['audio']), wh=tuple(w['wh'] or (rw, rh)),
                  label=f"{w['id']} {w['size']}", vol=nat_lvl, speed=speed.get(i, 1) if i not in ramps else rspeed.get(i, 1)) for i, ((st, d), (w, ss, _)) in enumerate(zip(slots, picks))]
    at = {'SFX': [dict(file=keep_copy(p), seq_in=st, dur=probe(p)[0], src_dur=probe(p)[0], vol=vol) for p, st, vol, _ in events],
          'Narration': [dict(file=keep_copy(p), seq_in=a, dur=d, src_dur=d, vol=1) for a, _, _, p, d in spans]}
    if bedf: at['Atmos'] = [dict(file=keep_copy(bedf), seq_in=0, dur=total, src_dur=total, vol=.32)]
    if amb: at['Ambience'] = [dict(file=keep_copy(amb), seq_in=0, dur=min(total, probe(amb)[0]), src_dur=probe(amb)[0], vol=.3)]
    if music:
        seg = mlen - moff
        at['Music'] = [dict(file=music, seq_in=i * seg, dur=min(seg, total - i * seg), src_in=moff, src_dur=mlen, vol=.9) for i in range(int(np.ceil(total / seg)))]
    used_files = {p for p, _, _, _ in events} | {music, amb}
    uniq_cr = list({e['file']: e for e in credit_items if isinstance(e, dict) and e.get('file') in used_files}.values())
    cr = cc_fetch.credits(os.path.join(proj, 'credits.txt'), uniq_cr)
    if cr: print(f'CREDITS {cr} (CC BY lines must go in the caption)')
    cc_xml.export(os.path.join(proj, 'timeline.xml'), os.path.basename(base), rw, rh, total, shots, at)
    with open(os.path.join(proj, 'shotlist.csv'), 'w', newline='', encoding='utf-8') as fh:
        wr = csv.writer(fh); wr.writerow(['shot', 'seq_in', 'seq_out', 'clip', 'file', 'src_in', 'src_out', 'role', 'size', 'score', 'motion', 'log', 'lut', 'speed', 'reframe'])
        for n, ((st, d), (w, ss, role)) in enumerate(zip(slots, picks), 1):
            k = speed.get(n - 1, 1) if n - 1 not in ramps else rspeed[n - 1]
            wr.writerow([n, f'{st:.2f}', f'{st + d:.2f}', w['id'], w['file'], f'{ss:.2f}', f'{ss + d / k:.2f}', role, w['size'],
                         f"{w['score']:.2f}", f"{w['motion']:.2f}", w['log'] or '', os.path.basename(luts.get((w['id'], w['start']), '')),
                         (f'ramp-{ramps[n - 1][0]}' if n - 1 in ramps else f'{100 / k:.0f}%') + (' stab' if n - 1 in stabbed else ''), '' if not frames_info.get(n - 1) else f"{frames_info[n - 1][0]}={frames_info[n - 1][1]:.2f}"])

    fails = qc(out, total, len(slots), nar, spans, len(lines))
    logs = sum(1 for w, _, _ in picks if w['log'])
    print(f'G3 OK {out} | {total:.1f}s | {len(slots)} shots from {len({w["id"] for w, _, _ in picks})} clips | sound={sound}'
          + (f' {bpm:.0f}bpm' if music else '') + f' sfx={len(events)} | grade={grade}' + (f' ({logs} log shots converted)' if logs else '')
          + (f' | music back-timed +{moff:.1f}s' if moff else '') + (' | ambience' if amb else '') + f' | {FPS}fps' + (f' | {len(speed)} slow-mo' if speed else '') + (f' | {len(ramps)} ramps' if ramps else '') + (f' | {len(stabbed)} stabilised' if stabbed else '') + f' | {len(spans)}/{len(lines)} narr lines' + (f' | music looped x{int(np.ceil(total / mlen))}' if music and mlen < total else ''))
    print(f'PROJECT {proj} (timeline.xml -> Premiere/Resolve: File > Import; luts/ per shot; shotlist.csv)')
    print('G4 QC PASS' if not fails else 'G4 QC FIX: ' + '; '.join(fails))

def doctor():
    ok = True
    for t in ('ffmpeg', 'ffprobe'):
        if not shutil.which(t): print(f'MISSING {t}'); ok = False
    if ok:
        print(run(['ffmpeg', '-version']).stdout.decode().split('\n')[0])
        miss = [x for x in ('subtitles', 'drawtext', 'sidechaincompress', 'tpad', 'lut3d') if not has_filter(x)]
        if 'libx264' not in run(['ffmpeg', '-hide_banner', '-encoders']).stdout.decode(): miss.append('libx264')
        print('filters OK' if not miss else f'MISSING ffmpeg features: {miss} -> install a full ffmpeg build'); ok &= not miss
        print('HDR tonemap:', 'yes' if can_tonemap() else 'no (zscale missing) - HDR phone clips may look washed out')
    print('tts:', 'edge-tts' if shutil.which('edge-tts') else 'NO edge-tts (pip install edge-tts)', '|',
          'espeak fallback' if shutil.which('espeak-ng') or shutil.which('espeak') else 'no offline fallback')
    print('font:', font() or 'NONE found (labels/CTA may fail)')
    print('numpy', np.__version__, '| python', sys.version.split()[0])
    sys.exit(0 if ok else 1)

def main():
    a = argparse.ArgumentParser()
    a.add_argument('cmd', choices=['scan', 'peek', 'make', 'auto', 'doctor']); a.add_argument('folder', nargs='?')
    a.add_argument('ids', nargs='*')
    a.add_argument('--plan'); a.add_argument('--script'); a.add_argument('--music')
    a.add_argument('--out', default=None); a.add_argument('--dur', type=float, default=0)
    a.add_argument('--ratio', default='16:9', choices=['16:9', '9:16', '1:1'])
    a.add_argument('--voice', default='en-US-AndrewMultilingualNeural')
    a.add_argument('--bars', action='store_true'); a.add_argument('--nograde', action='store_true'); a.add_argument('--fast', action='store_true')
    A = a.parse_args()
    if A.cmd == 'doctor': return doctor()
    if not A.folder or not os.path.isdir(A.folder): sys.exit(f'G0 FAIL: folder not found: {A.folder}')
    for t in ('ffmpeg', 'ffprobe'):
        if not shutil.which(t): sys.exit(f'G0 FAIL: {t} not installed (run: cinecut.py doctor)')
    fo = os.path.abspath(A.folder)
    A.out = A.out or os.path.join(fo, 'final.cc.mp4')
    if A.music and not os.path.exists(A.music): sys.exit(f'G0 FAIL: music not found {A.music}')
    assets, wd = index(fo)
    bad = [a for a in assets if 'bad' in a]; good = [a for a in assets if 'bad' not in a and a['wins']]
    if not good: sys.exit('G0 FAIL: no usable videos' + (f' ({len(bad)} rejected)' if bad else ''))
    if A.cmd == 'scan':
        sh = sheets(wd, assets)
        mus = [f for f in os.listdir(fo) if f.lower().endswith(AUD) and not f.startswith('.')]
        print(f'G0 PASS {len(good)} usable / {len(bad)} rejected' + (' (' + ', '.join(f'{os.path.basename(b["file"])}:{b["bad"][:30]}' for b in bad[:5]) + (' ...' if len(bad) > 5 else '') + ')' if bad else ''))
        nl = sum(1 for a in good if a.get('log')); nh = sum(1 for a in good if a.get('hdr'))
        print('music:', ', '.join(mus[:5]) or 'NONE (SFX sound design will be used)', f'| log clips: {nl} | hdr clips: {nh}')
        print('id dur score motion size moments flags | top 40')
        for x in sorted(good, key=lambda a: -a['wins'][0]['score'])[:40]:
            w0 = x['wins'][0]
            print(f"{x['id']} {x['dur']:.0f} {w0['score']:.2f} {max(w['motion'] for w in x['wins']):.2f} {w0['size']} {len(x['wins'])}"
                  + (' LOG' if x.get('log') else '') + (' HDR' if x.get('hdr') else '') + ('' if x.get('audio') else ' mute'))
        print(f'SHEETS {len(sh)} in {wd} (sheet_00.jpg .. sheet_{len(sh) - 1:02d}.jpg)')
        return
    if A.cmd == 'peek':
        if not A.ids: sys.exit('usage: peek FOLDER c012 c040')
        pk = peek(wd, assets, A.ids)
        print(f'PEEK {len(pk)} in {wd} (peek_00.jpg ..) labels cXXX@sec usable in plan clips')
        return
    try:
        if A.cmd == 'make':
            if not A.plan: sys.exit('G2 FAIL: --plan required')
            plan = read_json(A.plan)
            if not isinstance(plan, dict): sys.exit('G2 FAIL: plan must be a JSON object')
            errs = gate_plan(plan, {a['id'] for a in good}, fo)
            if errs: sys.exit('G2 FAIL: ' + '; '.join(errs))
            print('G2 PASS plan')
        else:
            lines = [l.strip() for l in open(A.script, encoding='utf-8-sig') if l.strip() and not l.lstrip().startswith('#')] if A.script else []
            plan = dict(lines=[dict(text=l) for l in lines])
        fmts = plan.get('formats') or [plan.get('ratio', A.ratio)]
        if len(fmts) == 1: plan['ratio'] = fmts[0]; build(fo, assets, A, plan)
        else:                                                         # one brief -> every delivery format
            base_out = A.out
            for r in fmts:
                stem = base_out[:-7] if base_out.endswith('.cc.mp4') else os.path.splitext(base_out)[0]
                A.out = f"{stem}_{r.replace(':', 'x')}.cc.mp4"; print(f'== {r}')
                build(fo, assets, A, dict(plan, ratio=r))
    except RuntimeError as e: sys.exit(f'G3 FAIL: {e}')
    except OSError as e: sys.exit(f'G3 FAIL: disk/permission error: {e}')

if __name__ == '__main__': main()
