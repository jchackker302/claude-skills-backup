"""Find WHEN things really happen in a video, so sound effects go on real events instead of guesses.
Usage: python analyze_video.py <video.mp4> <out_prefix> [--split 0.47]
Writes <out_prefix>_events.json and <out_prefix>_chart.png.
Regions: 'left' and 'right' of the split (default 47 percent), plus the whole frame for flashes and cuts.
Event types
  move   : a stretch of fast motion. t_start (onset), t_peak (fastest moment), t_end (settled). -> whoosh / swoosh candidates
  stop   : motion that ends abruptly (drops within 5 frames from a high level).             -> impact / hit candidates
  flash  : the whole frame suddenly brighter.                                              -> impact / hit candidates
  cut    : the whole frame changes at once (hard cut).                                     -> hit / swoosh candidates
  ui     : small change while the rest is quiet (an element appears or changes).           -> pop / tick / click candidates
  build  : slow, steady rise of motion for >= 0.8 s that ends in a move or stop             -> riser candidate (ends on the payoff)
Strength numbers are mean absolute pixel change on a 192x108 grey frame; bigger = more violent.
"""
import sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def load(video, W=192, H=108, fps=30):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', 'fps=%d,scale=%d:%d,format=gray' % (fps, W, H), '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W).astype(np.float32)

def sm(x, k=3): return np.convolve(x, np.ones(k) / k, mode='same')

def analyse(video, split=0.47, fps=30):
    fr = load(video, fps=fps); H, W = fr.shape[1:]
    d = np.abs(np.diff(fr, axis=0)); xs = int(W * split)
    reg = {'left': sm(d[:, :, :xs].mean(axis=(1, 2))), 'right': sm(d[:, :, xs:].mean(axis=(1, 2)))}
    glob = d.mean(axis=(1, 2)); bright = fr.mean(axis=(1, 2)); dbright = np.diff(bright)
    ev = []
    for name, e in reg.items():
        i = 0; n = len(e)
        while i < n:
            if e[i] > 1.5:
                j = i
                while j < n and e[j] > 1.0: j += 1
                seg = e[i:j]; pk = int(seg.argmax()) + i
                if seg.max() >= 4.0 and (j - i) / fps >= 0.12:
                    ev.append(dict(type='move', region=name, t_start=round((i + 1) / fps, 2), t_peak=round((pk + 1) / fps, 2), t_end=round((j + 1) / fps, 2), strength=round(float(seg.max()), 1)))
                    after = e[j:j + 5]
                    if seg.max() >= 8 and (j - pk) <= 6 and (len(after) == 0 or after.max() < 0.35 * seg.max()):
                        ev.append(dict(type='stop', region=name, t=round((j + 1) / fps, 2), strength=round(float(seg.max()), 1)))
                # slow build: steady rise over >= 0.8 s before a big move
                k0 = max(0, i - int(1.6 * fps)); pre = e[k0:i]
                if len(pre) >= 24 and seg.max() >= 8:
                    t = np.linspace(0, 1, len(pre)); c = np.corrcoef(t, pre)[0, 1] if pre.std() > 1e-6 else 0
                    if c > 0.6 and pre[-6:].mean() > pre[:6].mean() * 1.8 and pre.mean() > 0.4:
                        ev.append(dict(type='build', region=name, t_start=round((k0 + 1) / fps, 2), t_end=round((i + 1) / fps, 2), strength=round(float(pre.max()), 1)))
                i = max(j, i + 1)
            else: i += 1
    # ui pass: small, short changes in a quiet area (a bubble pops, a label appears)
    movewin = [(e['t_start'] - 0.15, e['t_end'] + 0.15) for e in ev if e['type'] == 'move']
    for name, e in reg.items():
        i = 0; n = len(e)
        while i < n:
            if e[i] > 0.5 and e[max(0, i - 9):i].max(initial=0) < 0.3:
                j = i
                while j < n and e[j] > 0.35: j += 1
                t0 = (i + 1) / fps
                if (j - i) / fps <= 0.7 and e[i:j].max() < 4.0 and not any(a_ <= t0 <= b_ for a_, b_ in movewin):
                    ev.append(dict(type='ui', region=name, t=round(t0, 2), strength=round(float(e[i:j].max()), 1)))
                i = j + 1
            else: i += 1
    for i in range(1, len(dbright)):
        if dbright[i] > 5 and dbright[i] >= dbright[i - 1]: ev.append(dict(type='flash', region='all', t=round((i + 1) / fps, 2), strength=round(float(dbright[i]), 1)))
    for i in range(1, len(glob) - 1):
        if glob[i] > 22 and glob[i] > 2.5 * max(glob[i - 1], 0.5): ev.append(dict(type='cut', region='all', t=round((i + 1) / fps, 2), strength=round(float(glob[i]), 1)))
    key = lambda e: e.get('t_peak', e.get('t', e.get('t_start', 0)))
    ev.sort(key=key)
    return ev, reg, len(fr) / fps

def chart(ev, reg, dur, path, cues=None, px=1800):
    Hc = 520; im = Image.new('RGB', (px + 120, Hc), (16, 16, 18)); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 14)
    except Exception: f = None
    X = lambda t: 60 + t / dur * px
    for s in range(int(dur) + 1):
        d.line([X(s), 30, X(s), Hc - 40], fill=(40, 40, 44)); d.text((X(s) - 6, Hc - 36), str(s), fill=(150, 150, 150), font=f)
    mx = max(max(v.max() for v in reg.values()), 1)
    cols = {'left': (232, 115, 26), 'right': (90, 160, 230)}
    for name, e in reg.items():
        pts = [(X((i + 1) / 30), 260 - e[i] / mx * 210) for i in range(len(e))]
        d.line(pts, fill=cols[name], width=2); d.text((70, 36 if name == 'left' else 54), name + ' motion', fill=cols[name], font=f)
    colt = {'move': (255, 200, 80), 'stop': (255, 80, 80), 'flash': (255, 255, 255), 'cut': (255, 0, 255), 'ui': (120, 255, 160), 'build': (200, 120, 255)}
    for e in ev:
        t = e.get('t_peak', e.get('t', e.get('t_start')))
        d.line([X(t), 262, X(t), 285], fill=colt[e['type']], width=3); d.text((X(t) - 8, 288), e['type'][0], fill=colt[e['type']], font=f)
    if cues:
        for c in cues:
            d.line([X(c['t']), 320, X(c['t']), 470], fill=(80, 200, 255), width=2); d.text((X(c['t']) + 3, 322 + (hash(c.get('label', '')) % 5) * 28), c.get('label', '')[:22], fill=(80, 200, 255), font=f)
        d.text((70, 300), 'SFX cues (peak of each sound lands on the line)', fill=(80, 200, 255), font=f)
    d.text((70, 8), 'legend: m move  s stop  f flash  c cut  u ui  b build', fill=(200, 200, 200), font=f)
    im.save(path)

if __name__ == '__main__':
    v, pre = sys.argv[1], sys.argv[2]; split = float(sys.argv[sys.argv.index('--split') + 1]) if '--split' in sys.argv else 0.47
    ev, reg, dur = analyse(v, split)
    json.dump(dict(duration=dur, events=ev), open(pre + '_events.json', 'w'), indent=1)
    chart(ev, reg, dur, pre + '_chart.png')
    print(len(ev), 'events;', 'duration', round(dur, 2))
    for e in ev: print(e)
