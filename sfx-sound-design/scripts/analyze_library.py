"""Describe EVERY sound in an SFX library by its SHAPE, so a sound is chosen by what it does, not by a guess.
Usage: python analyze_library.py "<library folder>" [out.csv]      (default out = <library>/_FEATURES.csv)
Per file: duration, peak_pos (0..1 where the loudest moment sits), attack_ms, decay50_ms, rms_db, centroid_hz (brightness),
onsets (count of separate transients), rise (1 = envelope climbs the whole time, -1 = falls), shape guess.
Shapes: impact | hit | tick | riser | whoosh | swell | loop_or_ambience | repeated | other
Claude cannot LISTEN, so shape + length + brightness are the evidence; offer 2 candidates when the choice is by ear.
"""
import sys, os, csv, subprocess, concurrent.futures as cf
import numpy as np
SR = 22050
def feat(p):
    try:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-t', '40', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, dtype=np.float32)
        if len(x) < 400: return None
        dur = len(x) / SR; w = int(0.01 * SR); n = len(x) // w
        env = np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(axis=1)) + 1e-9
        pk = int(env.argmax()); pk_pos = pk / n; peak = env[pk]
        pre = env[:pk + 1]; a10 = np.argmax(pre >= 0.1 * peak) if len(pre) else 0; a90 = np.argmax(pre >= 0.9 * peak) if len(pre) else 0
        post = env[pk:]; d50 = int(np.argmax(post <= 0.5 * peak)) if (post <= 0.5 * peak).any() else len(post)
        rms = 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
        X = np.abs(np.fft.rfft(x[:SR * 3])); f = np.fft.rfftfreq(len(x[:SR * 3]), 1 / SR); cen = float((X * f).sum() / (X.sum() + 1e-9))
        t = np.linspace(0, 1, n); rise = float(np.corrcoef(t, env)[0, 1]) if n > 3 else 0.0
        th = max(peak * 0.4, np.median(env) * 4); on = 0; last = -99
        for i in range(1, n - 1):
            if env[i] > th and env[i] >= env[i - 1] and env[i] >= env[i + 1] and i - last > 12: on += 1; last = i
        crest = float(peak / (np.sqrt((env ** 2).mean()) + 1e-9))
        if on >= 5 and dur >= 1.5 and crest > 2.6: shape = 'repeated'
        elif dur >= 8 and crest < 2.0: shape = 'loop_or_ambience'
        elif pk_pos >= 0.82 and rise > 0.45 and dur >= 0.9: shape = 'riser'
        elif pk_pos <= 0.06 and (d50 * 0.01) >= 0.12 and dur >= 0.4: shape = 'impact'
        elif dur <= 0.6 and pk_pos <= 0.45: shape = 'tick' if dur <= 0.3 else 'hit'
        elif 0.22 <= pk_pos <= 0.78 and dur >= 0.35 and abs(rise) < 0.55: shape = 'whoosh'
        elif 0.5 <= pk_pos < 0.82 and dur >= 1.2: shape = 'swell'
        else: shape = 'other'
        return dict(duration=round(dur, 2), peak_pos=round(pk_pos, 2), peak_s=round(pk_pos * dur, 2), attack_ms=int((a90 - a10) * 10), decay50_ms=int(d50 * 10),
                    rms_db=round(float(rms), 1), centroid_hz=int(cen), onsets=on, rise=round(rise, 2), shape=shape)
    except Exception as e:
        return None
if __name__ == '__main__':
    lib = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(lib, '_FEATURES.csv')
    files = [os.path.join(r, f) for r, _, fs in os.walk(lib) for f in fs if f.lower().endswith(('.mp3', '.wav', '.ogg', '.m4a', '.flac'))]
    rows = []
    with cf.ThreadPoolExecutor(8) as ex:
        for p, ft in zip(files, ex.map(feat, files)):
            if ft: rows.append(dict(path=os.path.relpath(p, lib).replace(os.sep, '/'), category=os.path.relpath(p, lib).split(os.sep)[0], **ft))
    keys = ['path', 'category', 'duration', 'peak_pos', 'peak_s', 'attack_ms', 'decay50_ms', 'rms_db', 'centroid_hz', 'onsets', 'rise', 'shape']
    with open(out, 'w', newline='', encoding='utf8') as fh:
        w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(len(rows), 'sounds analysed ->', out); print(Counter(r['shape'] for r in rows))
