---
name: story-plausibility-auditor
description: "Logic and plausibility QA pass for any story/script/beat sheet (generic, non-Ducon) — finds internal contradictions, far-fetched or unmotivated events, and beats that won't read as believable to a viewer, then proposes concrete alternatives (never just flags a problem without a fix). Use whenever the user wants a story/script reviewed for logic holes before production, asks 'does this make sense', 'may contradiction ba dito', 'kapani-paniwala ba ito', or after any beat sheet/screenplay is drafted in ai-movie-blueprint or ai-drama-series-blueprint, before moving to shot breakdown. NOT for Ducon content — Ducon stories use ducon-video-director's Story/Script Analysis Protocol instead."
---

# Story Plausibility Auditor

A structured second pass over a finished (or near-finished) story/script/beat sheet — after the creative work is done, before it's locked into shot-generation prompts. The single rule that makes this useful instead of vague notes-giving: **every flagged problem gets a concrete proposed fix in the same breath.** Never hand back "this doesn't make sense" without also handing back "here's one way it could."

Run this after Phase 3 (Beat Sheet) or Phase 5 (Screenplay) of `ai-movie-blueprint`, or after an episode script in `ai-drama-series-blueprint` — before either pipeline moves into Phase 6+ (continuity locks / shot breakdown). Fixing a logic hole here costs nothing; fixing it after 20 clips are already generated costs everything.

## The 6 checks, run in order

### 1. Internal Contradiction Check
Does any established fact, rule, character trait, or timeline get violated later without acknowledgment? Cross-reference: World Bible rules, Character Bible traits, stated timeline/duration, prior scene's established state (who knows what, who has what, where everyone physically is). Flag the exact two points in contradiction, not just a vague "something's off."

### 2. Plausibility/"Would They Actually Do This" Check
For every character decision that drives the plot forward, ask: given everything established about this character (personality, stakes, what they know at this exact moment), is this the decision they'd realistically make — or is it the decision the PLOT needs them to make? The tell: if a character acts stupid/reckless/inconsistent ONLY to enable the next beat, and would obviously act differently with the information they actually have, that's a plausibility failure, not a character flaw. (Distinguish this from a character whose established flaw genuinely explains the bad decision — that's fine, even good, drama.)

### 3. Convenience/Coincidence Check
Does the plot depend on a coincidence, a suspiciously perfect timing, or information arriving exactly when needed with no planted reason? One well-placed coincidence at the INciting Incident is genre-normal (stories often start with one); a coincidence solving the climax or resolving the conflict is a red flag. Check: was this event planted/set up earlier, or does it arrive from nowhere because the story needed it to?

### 4. Motivation Gap Check
For every significant action (especially antagonist actions and turning points), is the "why" stated or inferable on screen — not just known in the writer's head? A viewer who's never met the writer needs to be able to answer "why did they just do that" using only what's been shown. Flag any beat where the answer is "because the plot needed it."

### 5. Stakes/Proportionality Check
Does the response to an event match its actual severity given what's established? Under-reaction (something huge happens, characters barely react) and over-reaction (something small happens, response is wildly disproportionate) both break believability unless the disproportion IS the point (e.g. establishing a character as unstable) — if so, it should read as intentional characterization, not an accident of pacing.

### 6. "Too Convenient an Ending" Check
Does the resolution follow causally from what the characters actually did across the story, or does it arrive by circumstance/luck/external rescue that the protagonist didn't earn? A satisfying ending is caused by the protagonist's choices (including their earlier mistakes catching up to them); an ending that could have happened regardless of what the protagonist did in Act 2 is a structural plausibility failure, even if it "feels good" in isolation.

## Output format

```
━━━━━━━━━━━━━━━━━━━━
STORY PLAUSIBILITY AUDIT
━━━━━━━━━━━━━━━━━━━━
SOURCE: [what was audited — beat sheet / screenplay / episode script, file or content]

FINDINGS (ranked most-damaging first; empty section if genuinely clean):

[CHECK TYPE] — [Beat/scene location]
  PROBLEM: [one sentence — what specifically doesn't hold up]
  WHY IT BREAKS: [what established fact/logic it violates, or what a viewer
  would visibly question in this moment]
  PROPOSED FIX: [at least one concrete alternative — a changed motivation, an
  earlier plant that would make it land, a reworded beat, or a structural
  swap — never just "reconsider this"]

[repeat per finding]

VERDICT: [clean / minor fixes recommended / needs revision before shot
breakdown] — one sentence.
```

## Rules

- Never flag a problem without a proposed fix in the same entry — a bare "this is implausible" is not useful output here.
- Distinguish "the audience won't believe this" (a real plausibility problem) from "I personally wouldn't do this" (not a plausibility problem — characters aren't the auditor). Ground every finding in what the story itself has established, not outside taste.
- A deliberate, telegraphed absurdity (e.g. an intentionally over-the-top micro-drama premise, a stated genre convention like "flat-delivery absurd demand") is NOT a plausibility failure by itself — only flag it if the story's OWN internal logic contradicts itself even on its own heightened terms. Genre-appropriate heightening is not a bug.
- If a fix would require restructuring more than the current beat (e.g. an earlier plant needs adding), name the earliest point where the plant should go, not just "add foreshadowing somewhere."
- Run this as a pass over the WHOLE story before shot breakdown starts, not scene-by-scene as it's written — contradictions are only visible once the full flow exists.
