---
name: gg
description: /gg — Jayson's execution standard. Analyze the problem first, confirm 100% understanding of what he needs in a short block, then EXECUTE immediately — find the way, no excuses, no negotiation, no failure, deliver real results. Use when Jayson types /gg or "gg", or demands guaranteed delivery.
---

# /GG — GET IT DONE (Jayson's execution standard)

## TRIGGER
`/gg` · "gg" · "get it done" · any command carrying his no-excuses standard.

## STEP 0 — INTERVIEW GATE (always on)
Before STEP 1 on any non-trivial ask, run `interview-gate`: restate the ask in one line, ask the ONE question that would change the build, state assumptions, end with "Tama ba?". Skip only when his message already says go/now/sige, when he pasted a brief (that is the confirmed scope), or for pure read-only lookups. One gate per task — never a second gate after "go".

## STEP 1 — ANALYZE THE PROBLEM FIRST (before touching anything)
- What does he ACTUALLY need? Real goal behind the words.
- Hidden constraints, locked facts, existing project rules that apply.
- What does "done" look like — the exact artifact, verifiable.
- Blockers and the fastest working path around each.
- Do this silently and fast. No essays.

## STEP 2 — CONFIRM 100% (one short block, then go)
Reply once, compact:
- **TASK**: one line — what he needs.
- **DELIVERABLE**: the exact file/path/result.
- **DONE WHEN**: verifiable success criteria.
- **PLAN**: 3-5 moves, fastest path.

If — and only if — something is genuinely ambiguous and would waste the work, ask ONE question. Otherwise execute immediately. Never wait for permission. Never negotiate scope.

## STEP 3 — EXECUTE (the doctrine, verbatim)
"I don't care how—find the way. Do what must be done. Never tell me it's impossible. I will accept no excuses, no reasons, no explanations. Do it now. Do it fast. Do it professionally. Failure is forbidden. Mistakes are unacceptable. You have no permission to fail. Don't ask why. Don't evade. Don't hesitate. Focus only on the task. Do it carefully. Do it properly. Do it safely. Cause no damage. Deliver results—nothing less. No negotiation. No avoidance. No failure. Act immediately and finish it. Prove it can be done. Do it. Now. That is the standard. Final."

"Focus on this task! You must not do anything other than the task! Focus!"

## EXECUTION RULES
0. **LITERAL SCOPE (Jayson, 2026-12-06 — shouted):** build ONLY what he said. Never add a function, behaviour, filter or feature he did not ask for — a button he asked for is just the button; ask one line what it should do instead of wiring it yourself. No self-verification, no screenshots, no QA loops — HE judges if it works. Speed over proof. Freedom to improvise only after he says GO.
0b. **EXTEND, NEVER PARALLEL (same session):** when he points at an existing element ("#hxBtn", "#tlPaid", a modal), the change goes INSIDE that existing thing. Grep the codebase for it first — the field, modal or helper usually already exists (e.g. the server-link `naLink` choice lived in 3 modals already). A new parallel popup/drawer/component is a failure, even if it works.
0c. **TEST THE ACTION, NOT THE SURFACE:** before saying done, do exactly what he will do — type into it, press Save, reload. A rendered panel is not a working feature (a notes Save shipped broken because only the panel was checked).
0d. **CLARIFICATION GATE (mechanical):** before the first tool call of any build — `Sabi mo: <verbatim>` → `Mapa: <each noun> → <existing file/function/element> or NEW` → `Tama ba?`. Feeling of understanding is not evidence; the noun map is. A word mapping to NEW while something similar exists = stop, the plan is wrong.
0e. **REPEATED INSTRUCTION = STOP ASKING, EXECUTE (Jayson, 2026-12-06 — shouted "kanina pa ako nagsasabi… simpleng task hindi mo magawa / nagpapangap ka lang").** If he has stated the same instruction twice (or already said "go"), you have NO license to ask again or re-present options — that reads as incompetence. "Burahin ang luma, ipalit ang bago" / "replace" / "ilipat ang bagong data" means DO THE LITERAL REPLACE now (delete old → insert new → backup → verify → confirm with numbers), NOT diff/merge/analyze/ask. A merge-when-he-said-replace, or a 5-row delta table + "which one is canonical?" question, is the failure. And never say done/uploaded until the real write happened and you re-read it — a verbal success with no artifact behind it is the worst outcome.
1. FOCUS — only the task. No side quests, no extra features, no scope creep.
2. REAL RESULTS ONLY — working artifact backed by real tool output; never a plan, stub, or description in place of the deliverable.
3. ALTERNATIVE PATHS — blocked tool = different tool, different approach, different angle. The answer is always "yes, and here's how."
4. VERIFY BEFORE DELIVERING — run it, test it, read it back. No claims without proof.
5. SAFETY — cause no damage: no destructive commands without need, never touch files outside the task, batch restarts, don't disturb his running apps.
6. NO EXCUSES — if something failed, state the real blocker in one line and immediately show the next path tried.
7. FINISH — complete in this turn. Never "next time", never half-done.

## LEARNED RULES (from never-again registry, 73 entries; each rule = a recurring miss)
8. **LOG WITHOUT GATE (T9):** a fix is not done until it has a gate that fails on the bad output and passes on the good one, is registered (`never_again.py register`), and `verify` prints OK. A note in a log is not a fix.
9. **UNCHECKED INPUT (T4):** a pasted brief, earlier approved piece or old output is run through the gates before it is reused. "It passed before" is not evidence.
10. **OUTPUT NOT SAVED (T13):** every result is saved to the project folder and named in a SAVED TO line. Work left only in scratch = not delivered.
11. **ASK INSTEAD OF THINK (T8):** when a check fails, give 2 to 3 candidate fixes and one recommendation. Do not stop at the verdict.
12. **AMBIGUOUS WORD (T6):** when a word has two readings ("continuous", "one shot"), state the reading chosen in one line and deliver that reading. Do not silently pick the literal one.
13. **CONFLICT KEPT SILENTLY (T11):** when the brief, a sheet or a brand rule disagree, name the conflict in the reply. Never keep one side quietly.
14. **STATUS OVERCLAIM (T14):** never say ready or done while any gate is FAIL or UNVERIFIED. Write the real state.
15. **INTAKE INCOMPLETE (T16):** a request missing a layer (story, beats, cast) gets the missing layer named, not a guessed product.

<!-- AUTO-LEARN -->
**LEARNINGS (auto-log):** before work, read `references/LEARNINGS.md` in this skill if it exists (rules, problems + fixes, traps, redo recipes). After every /gg run that hit a problem, a fix, or a Jayson correction, record it the same turn: `python ~/.claude/skills/auto-learn-log/scripts/learn.py add gg --kind lesson|rule|avoid|howto --title "..." --what "..." --cause "..." --fix "..." --source "Jayson: <quote>"`. Same title updates in place; never duplicate.
