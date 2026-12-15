"""cc_sound — a video that works with NO music: synthesized whoosh / boom / riser / hit + natural clip sound,
placed by editor rules (sound sells the big visual changes, not every cut). Drop your own files named
whoosh*.wav / boom*.wav / riser*.wav / hit*.wav into <skill>/sfx/user/ or <asset folder>/sfx/ to override."""
import os, glob, wave
import numpy as np

SR = 48000

def _write(path, x):
    x = np.clip(x / (np.abs(x).max() + 1e-9) * .7, -1, 1)          # -3 dBFS peak
    if x.ndim == 1: x = np.stack([x, x], 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())

def _onepole(x, a):              # time-varying one-pole lowpass (a: per-sample coefficient 0..1)
    y = np.empty_like(x); s = 0.
    for i in range(len(x)): s += a[i] * (x[i] - s); y[i] = s
    return y

def _whoosh(seed, dur=.9, peak=.42):
    r = np.random.default_rng(seed); n = int(SR * dur); t = np.arange(n) / SR
    env = np.where(t < peak, (t / peak) ** 2.2, np.exp(-(t - peak) * 7))
    cut = .004 + .06 * env                                            # band rises toward the peak -> 'air' passing by
    lo = _onepole(_onepole(r.standard_normal(n), cut), cut)            # 2-pole: body ~ 300-2k Hz
    band = lo - _onepole(lo, np.full(n, .006))                        # remove sub rumble
    x = band * env
    pan = np.clip(t / dur, 0, 1)
    return np.stack([x * (1 - .6 * pan), x * (.4 + .6 * pan)], 1)

def _boom(seed, dur=2.2):
    r = np.random.default_rng(seed); n = int(SR * dur); t = np.arange(n) / SR
    f = 34 + 46 * np.exp(-t * 3.5)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.8)
    click = _onepole(r.standard_normal(n), np.full(n, .08)) * np.exp(-t * 120) * .6   # soft transient, no hiss
    rumble = _onepole(_onepole(r.standard_normal(n), np.full(n, .003)), np.full(n, .003)) * np.exp(-t * 1.3) * 40
    return np.tanh(1.1 * (body + click + rumble))

def _riser(seed, dur=3.0):
    r = np.random.default_rng(seed); n = int(SR * dur); t = np.arange(n) / SR
    env = (t / dur) ** 2.4
    f = 110 * (6 ** (t / dur))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    cut = .006 + .09 * (t / dur) ** 1.5                               # noise opens up as it rises
    noise = _onepole(_onepole(r.standard_normal(n), cut), cut) * 6
    x = (tone * .5 + noise) * env
    x[-int(SR * .015):] *= np.linspace(1, 0, int(SR * .015))          # hard stop exactly at the hit
    return x

def _hit(seed, dur=.7):
    r = np.random.default_rng(seed); n = int(SR * dur); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * np.cumsum(60 + 80 * np.exp(-t * 30)) / SR) * np.exp(-t * 7)
    snap = _onepole(r.standard_normal(n), np.full(n, .12)) * np.exp(-t * 60)
    return np.tanh(1.6 * (thump + .5 * snap))

_mo = {}
def moment_of(p, kind):
    """where the 'hit' is inside a real recording: loudest point for whoosh/hit/boom, the end for a riser."""
    if p in _mo: return _mo[p]
    try:
        with wave.open(p) as w:
            sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels())[:, 0] / 32768
        env = np.convolve(np.abs(x), np.ones(480) / 480, 'same')
        m = len(x) / sr - .02 if kind == 'riser' else (int(np.argmax(env)) / sr if kind == 'whoosh' else float(np.argmax(env > env.max() * .5)) / sr)
    except Exception: m = {'whoosh': .45, 'riser': 3.0}.get(kind, 0.)
    _mo[p] = m; return m

LIB = {'whoosh': (_whoosh, 3), 'boom': (_boom, 2), 'riser': (_riser, 1), 'hit': (_hit, 2)}
PEAK_AT = {'whoosh': .42, 'boom': .0, 'riser': 3.0, 'hit': .0}       # where the 'moment' is inside each file

def library(skill_dir, asset_dir, online=True, used=None, log=print):
    """priority: your own sfx files > real recorded SFX from the free library (downloaded once, cached) > synthesized."""
    gen = os.path.join(skill_dir, 'sfx', 'gen'); os.makedirs(gen, exist_ok=True)
    lib = {}
    for kind, (fn, k) in LIB.items():
        user = sorted(glob.glob(os.path.join(asset_dir, 'sfx', kind + '*.wav')) + glob.glob(os.path.join(skill_dir, 'sfx', 'user', kind + '*.wav')))
        if user: lib[kind] = [(p, None) for p in user]; continue
        if True:
            try:
                import cc_fetch
                got = cc_fetch.fetch(kind, kind, want=3, log=log, offline=not online)
                if got:
                    lib[kind] = [(e['file'], None) for e in got]
                    if used is not None: used.extend(got)
                    continue
            except Exception as e: log(f'SOUND WARN library {kind}: {str(e)[:60]}')
        lib[kind] = []
        for i in range(k):
            p = os.path.join(gen, f'{kind}_{i + 1}.wav')
            if not os.path.exists(p): _write(p, fn(1000 + i))
            lib[kind].append((p, PEAK_AT[kind]))
    return lib

def place(lib, cuts, total, peak_t, hook_end, cta_t, mode, sig_change):
    """Editor rules -> [(file, start_sec, volume, kind)].
    - boom on frame 1 (the hook lands), riser that ENDS on the peak cut + boom/hit on it,
    - whoosh only on the biggest visual changes (max 1 per ~3s), whoosh + hit into the CTA/logo end card.
    mode 'music' keeps it to 3 accents so the track stays the star."""
    ev, last = [], -9.
    pick = {k: 0 for k in lib}
    def take(kind):
        lst = lib[kind]; p, pk = lst[pick[kind] % len(lst)]; pick[kind] += 1
        return p, (pk if pk is not None else moment_of(p, kind))
    def add(kind, moment, vol):
        p, pk = take(kind); st = moment - pk
        if st >= 0 and moment <= total: ev.append((p, st, vol, kind))
    add('boom', .02, .55 if mode == 'music' else .8)
    if peak_t and peak_t > 4:
        add('riser', peak_t, .45 if mode == 'music' else .6); add('hit', peak_t, .7); last = peak_t
    if mode != 'music':
        inner = [c for c in cuts[1:-1] if c > 1.2 and c < cta_t - 1.5 and (not peak_t or abs(c - peak_t) > 2.5)]
        inner.sort(key=lambda c: -sig_change.get(round(c, 3), 0))
        budget = max(2, int(total / 6))
        taken = [hook_end] if hook_end and hook_end > 1 else []
        for c in sorted(inner[:budget * 2], key=lambda c: -sig_change.get(round(c, 3), 0)):
            if len(taken) >= budget: break
            if all(abs(c - x) > 3 for x in taken + ([peak_t] if peak_t else [])): taken.append(c)
        for c in taken: add('whoosh', c, .45)
    if cta_t and cta_t > 3:
        add('whoosh', cta_t, .4); add('boom', cta_t, .5 if mode == 'music' else .7)
    return sorted(ev, key=lambda e: e[1])

def atmos(path, total, peak_t, hook_end, cta_t, seed=7, sr=16000):
    """cinematic bed so a no-music edit never has dead air: low drone (root+fifth+octave) + airy band noise,
    swelling from the hook to the peak, a 0.35s 'suck-out' of silence right before the peak hit, then settling under the CTA."""
    r = np.random.default_rng(seed); n = int(sr * total); t = np.arange(n, dtype=np.float32) / sr
    lfo = .75 + .25 * np.sin(2 * np.pi * t / 7.3)
    drone = sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in ((55, 1, 0), (82.4, .55, 1.3), (110, .35, 2.1), (164.8, .12, .7)))
    spec = np.fft.rfft(r.standard_normal(n).astype(np.float32)); fr = np.fft.rfftfreq(n, 1 / sr)
    spec *= np.exp(-((np.log2(np.maximum(fr, 1) / 450)) ** 2) / .8)          # soft band around 450 Hz: 'air', not hiss
    air = np.fft.irfft(spec, n).astype(np.float32); air /= np.abs(air).max() + 1e-9
    x = (drone / 2.1 * .8 + air * .5) * lfo
    he = hook_end or 1.5; pk = peak_t or .55 * total; ct = cta_t or total - 3
    env = np.interp(t, [0, 1.0, he, max(he + .1, pk - .4), pk - .35, pk - .34, pk, pk + .05, max(pk + .1, ct), total - 1.2, total],
                       [0, .35, .35, .8, .8, 0, 0, .7, .45, .35, 0])
    x = (x * env).astype(np.float32)
    x = np.clip(x / (np.abs(x).max() + 1e-9) * .5, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype('<i2').tobytes())
    return path
