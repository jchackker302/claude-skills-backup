"""Seedance timed-prompt gate for reverse-engineered videos.
usage: vr_gate.py PROMPT.md --duration SECONDS [--tol 0.15]
Checks the timed beats: contiguous, start 0, end = source duration, closing hold present,
logo clause in header, no lettering/text words inside timed beats, no negation words inside beats.
Exit 0 = PASS, 1 = FAIL.
"""
import argparse, re, sys

BEAT = re.compile(r"\[\s*([0-9]+(?:\.[0-9]+)?)\s*[–-]\s*([0-9]+(?:\.[0-9]+)?)\s*s\s*\]")
TEXT_WORDS = re.compile(r"\b(text|caption|captions|subtitle|subtitles|watermark|lettering|title card|on-screen)\b", re.I)
LOGO_WORDS = re.compile(r"\blogo\b", re.I)
NEGATION = re.compile(r"\b(no|not|without|never|don't|avoid)\b", re.I)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt"); ap.add_argument("--duration", type=float, required=True)
    ap.add_argument("--tol", type=float, default=0.15)
    a = ap.parse_args()
    lines = open(a.prompt, encoding="utf-8").read().splitlines()
    first = next((i for i, l in enumerate(lines) if BEAT.search(l)), None)
    if first is None:
        print("FAIL no timed beats like [0–3s]"); sys.exit(1)
    header = "\n".join(lines[:first])
    beats = []
    for l in lines[first:]:
        for m in BEAT.finditer(l):
            beats.append((float(m.group(1)), float(m.group(2)), l))
    fails, warns = [], []
    if beats[0][0] != 0: fails.append(f"first beat starts at {beats[0][0]}, not 0")
    for (s1, e1, _), (s2, e2, _) in zip(beats, beats[1:]):
        if abs(e1 - s2) > a.tol: fails.append(f"gap/overlap between {e1} and {s2}")
    if abs(beats[-1][1] - a.duration) > a.tol: fails.append(f"last beat ends {beats[-1][1]}, source is {a.duration}")
    if not LOGO_WORDS.search(header): fails.append("header lacks the logo clause (ending hold for manual logo)")
    if not re.search(r"\bhold", beats[-1][2], re.I): fails.append("last beat lacks a closing hold")
    for s, e, l in beats:
        body = BEAT.sub("", l)
        if TEXT_WORDS.search(body): fails.append(f"lettering word in beat [{s}–{e}s]: {TEXT_WORDS.search(body).group(0)}")
        if LOGO_WORDS.search(body): fails.append(f"logo word in beat [{s}–{e}s]")
        if NEGATION.search(body): warns.append(f"negation in beat [{s}–{e}s]: {NEGATION.search(body).group(0)}")
    for w in warns: print("WARN", w)
    for f in fails: print("FAIL", f)
    print(f"beats={len(beats)} span={beats[0][0]}–{beats[-1][1]}s source={a.duration}s")
    print("VR GATE: " + ("PASS" if not fails else "FAIL"))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
