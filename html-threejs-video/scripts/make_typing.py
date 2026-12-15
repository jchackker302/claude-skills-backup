"""Build a keystroke track whose taps land exactly on the characters that appear on screen.
Usage: python make_typing.py "<request text>" <typing_seconds> <out_dir> [source_wav] [alt_wav]
 - cuts REAL keystroke slices out of a typing recording (no time-stretching)
 - reuses the recording's own rhythm (pauses between words), scaled to <typing_seconds>
 - writes typing_keystrokes_synced.wav, typing_keystrokes_ALT.wav and keys.json (seconds after typing start)
Then paste keys.json into KEYS in build_screens.py (see SKILL.md 'Patch points').
Lesson: uniform / very fast taps sound like an endless machine gun. Keep avg gap >= 0.14 s with real pauses.
"""
import subprocess, sys, json, os, random, wave
import numpy as np
SR = 44100
txt, target, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__)); aud = os.path.join(here, '..', 'assets', 'audio')
src = sys.argv[4] if len(sys.argv) > 4 else os.path.join(aud, 'youtube-x_nSJ96i_lA_apple-iphone-typing-mrssoundfx.wav')
alt = sys.argv[5] if len(sys.argv) > 5 else os.path.join(aud, 'mixkit-soft-typing-on-a-digital-keyboard-1396.wav')
os.makedirs(out, exist_ok=True)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, dtype=np.float32)
def onsets(x, fr, gap):
    hop = int(0.004 * SR); env = np.array([np.abs(x[i:i + hop]).max() for i in range(0, len(x) - hop, hop)])
    th = max(env.max() * fr, np.median(env) * 4); on = []; last = -99
    for i in range(1, len(env) - 1):
        if env[i] > th and env[i] >= env[i - 1] and env[i] >= env[i + 1] and i - last > int(gap / 0.004): on.append(i); last = i
    return on, hop
def slices(x, on, hop):
    sl = []
    for i in on:
        s = max(0, i * hop - int(0.004 * SR)); seg = x[s:s + int(0.12 * SR)].copy(); seg *= np.linspace(1, 0, len(seg)) ** 0.5
        pk = np.abs(seg).max()
        if pk > 0: sl.append(seg / pk * 0.6)
    return sl
def write(path, a):
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
N = len(txt)
x = load(src); on, hop = onsets(x, 0.15, 0.045); ts = [i * 0.004 for i in on]
seq = ts[:]
while len(seq) < N: seq = seq + [seq[-1] + 0.30 + (t - ts[0]) for t in ts]    # second pass after a natural word gap
seq = seq[:N]; sc = target / (seq[-1] - seq[0]); kt = [(t - seq[0]) * sc for t in seq]
sl = slices(x, on, hop); idx = [i % len(ts) for i in range(N)]
o = np.zeros(int((kt[-1] + 0.5) * SR), dtype=np.float32)
for t, i in zip(kt, idx): s = int(t * SR); o[s:s + len(sl[i])] += sl[i]
write(os.path.join(out, 'typing_keystrokes_synced.wav'), o)
x2 = load(alt); on2, hop2 = onsets(x2, 0.2, 0.05); sl2 = slices(x2, on2, hop2); random.seed(3)
o2 = np.zeros(int((kt[-1] + 0.5) * SR), dtype=np.float32)
for t in kt:
    seg = random.choice(sl2) * random.uniform(0.8, 1.0); s = int(t * SR); o2[s:s + len(seg)] += seg
write(os.path.join(out, 'typing_keystrokes_ALT.wav'), o2)
json.dump([round(v, 3) for v in kt], open(os.path.join(out, 'keys.json'), 'w'))
print('chars', N, 'avg gap', round(target / (N - 1), 3), 'min', round(float(min(np.diff(kt))), 3), 'max', round(float(max(np.diff(kt))), 3))
