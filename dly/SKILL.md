---
name: dly
description: /dly "Don't Limit Yourself" - Jayson authorizes the ONE thing he did not say but the task truly needs. Finds the gap in the work, tests whether it is necessary, does only that one action, proves it, and reports in the DLY block. Use when Jayson types /dly or "dont limit yourself". Never overrides safety limits.
---

# /dly - Don't Limit Yourself (Jayson, 2026-12-11)

Calling `/dly` is Jayson's authorization for ONE action he did not name. It is not a license for more. One action per call. Every other candidate is listed, not done.

## Procedure
1. **GOAL:** one line: what the task must achieve, and its done standard (correct, not only finished).
2. **GAP SCAN:** list each unstated gap that would leave the deliverable wrong or unfinished. Sources, in order:
   - My last reply: lines marked "not done", "UNVERIFIED", "hindi pa", flags, open items.
   - Gates or checks not run, or run on only part of the input (e.g. 6 of 37 images).
   - Inputs used but never checked (a pasted brief or earlier output; T4).
   - Downstream files built from something that changed (T7).
   - Conflicts between files or rules that were kept silently (T11).
3. **NECESSITY TEST** on each gap: "Without it, is the task wrong or unfinished?" YES = necessary. "It would be nicer" = drop it.
4. **PICK ONE:** the necessary gap with the highest impact on correctness. If tied, pick the one that blocks the others.
5. **HARD LIMITS (never moved by /dly):**
   - Safety rules: money, credentials, accounts, external sends, CAPTCHAs, security settings.
   - No image or video generation without Jayson's go.
   - Delete or overwrite of his work still needs approval (`hooks/scope_gate.py` still asks).
   - Stay inside the current task's files and area.
   - EXTEND, never parallel: if a skill already owns the step, use it.
6. **DO IT** fully, then verify with a real run (gate, test, or read-back). No claim without output.
7. **REPORT** in the DLY block, exact labels (checked by `scripts/dly_gate.py`):

```
DLY
GOAL: ...
THE THING: ...   (exactly one)
WHY NECESSARY: without it, ...
DONE: ...
PROOF: <real output: RESULT: / exit= / file path + line N>
NOT DONE (other candidates): ... or none
```

## Gate
Run `python "C:/Users/MARKETING.USB/.claude/skills/dly/scripts/dly_gate.py" REPORT.txt`. FAIL on: a missing label; more than one THE THING line; WHY NECESSARY without "without it"; PROOF with no real-run marker; NOT DONE missing. Exit 0 = PASS.

## Scope exceptions
This call is the authorization. CLAUDE.md STRICT SCOPE CONTROL and `only-what-i-asked` carry a matching line: the ONE action chosen here is allowed; safety limits and delete/overwrite approval still apply.

## Pitfalls
- Two THE THING lines = scope creep. Pick one, list the rest under NOT DONE.
- "Looks done" is not PROOF. Show the gate output or the file read-back.
- A `/dly` that changes the deliverable's meaning, or adds a feature Jayson did not ask for, is not necessary; it is scope creep.

## Files
- `scripts/dly_gate.py`: pass/fail on the DLY block.
- `tests/bad_report.txt`: must FAIL. `tests/good_report.txt`: must PASS.
