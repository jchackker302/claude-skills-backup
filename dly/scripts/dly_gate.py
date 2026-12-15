"""dly_gate.py - pass/fail on a /dly report.

Usage: python dly_gate.py REPORT.txt      exit 0 = PASS, 1 = FAIL, 2 = usage
Checks the DLY block labels, exactly one THE THING, the necessity clause,
a real-run PROOF marker, and a NOT DONE line.
"""
import re
import sys

LABELS = ["GOAL", "THE THING", "WHY NECESSARY", "DONE", "PROOF", "NOT DONE"]
PROOF_MARK = re.compile(r"RESULT:|exit=|\bline \d+\b|[A-Za-z]:[\\/]|\.(?:md|py|txt|json|csv|jpg|png|html)\b", re.I)


def check(text):
    fails = []
    if not re.search(r"^\s*DLY\s*$", text, re.M):
        fails.append("missing the DLY header line")
    for label in LABELS:
        if not re.search(r"^\s*" + re.escape(label) + r"\s*(\(.*?\))?\s*:\s*\S", text, re.M):
            fails.append(f"missing or empty label: {label}")
    things = re.findall(r"^\s*THE THING\s*(?:\(.*?\))?\s*:\s*(.+)$", text, re.M)
    if len(things) != 1:
        fails.append(f"THE THING must appear exactly once (found {len(things)})")
    why = re.search(r"^\s*WHY NECESSARY\s*:\s*(.+)$", text, re.M)
    if why and "without it" not in why.group(1).lower():
        fails.append("WHY NECESSARY must say 'without it, ...' (the necessity test)")
    proof = re.search(r"^\s*PROOF\s*:\s*(.+)$", text, re.M)
    if proof and not PROOF_MARK.search(proof.group(1)):
        fails.append("PROOF has no real-run marker (RESULT:, exit=, file path, or line N)")
    return fails


def main():
    if len(sys.argv) != 2:
        print("usage: python dly_gate.py REPORT.txt")
        return 2
    text = open(sys.argv[1], encoding="utf-8-sig", errors="replace").read()
    fails = check(text)
    for f in fails:
        print("FAIL", f)
    print("RESULT: FAIL" if fails else "RESULT: PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
