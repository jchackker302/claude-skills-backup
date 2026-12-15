import re, sys
# usage: says_gate.py SCRIPT.md
# 1) every "SHOT · NAME" section needs a SAYS line with exact quoted words, or "SAYS: none"; no meaning-only VO lines
# 2) no numbering and no timestamps in a script (standing rule: scripts and VO lists have no numbering or timestamps unless asked)
t = open(sys.argv[1], encoding="utf-8").read()
bad = []
for pat, msg in [(r"\d+\.\d+\s*s\b", "timestamp"), (r"(?m)^(SHOT|BEAT) \d", "numbered shot or beat"), (r"(?m)^\d+[.)] ", "numbered line")]:
    for m in re.finditer(pat, t):
        bad.append(f"{msg}: '{m.group(0)}' at char {m.start()}")
shots = [x for x in re.split(r"(?m)^(?=SHOT · )", t) if x.startswith("SHOT · ")]
for s in shots:
    head = s.splitlines()[0]
    if "Designer (VO)" in s:
        bad.append(f"{head[:30]}: 'Designer (VO)' line has no SAYS exact words")
    elif not re.search(r'^SAYS( \(Gulf Arabic\))?: ("[^"]+"|none)$', s, re.M):
        bad.append(f"{head[:30]}: missing SAYS line with exact words")
print("RESULT: FAIL" if bad else "RESULT: PASS")
for b in bad: print("FIX THIS PART:", b)
sys.exit(1 if bad else 0)
