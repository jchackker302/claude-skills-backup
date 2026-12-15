---
name: story-grammar-extraction
description: Reverse-engineers any proven-hooking story/script (a reference transcript, a viral video, a webnovel excerpt) into its underlying functional beat structure ("story grammar" — Propp/Rumelhart concept), then re-applies that SAME functional pattern to a different topic/genre while swapping the surface content. Use whenever Jayson hands over a reference story and says things like "gawin mo ganito," "i-reverse engineer mo," "bakit nakaka-hook ito," "gusto ko ganitong pattern pero about [X]," or asks for a fast/addictive/satisfying story structure and doesn't have time to design it from scratch. Also covers 爽文 (Shuang Wen / "satisfying fiction") — the Chinese web-fiction genre engineered specifically for emotional catharsis (pain → knowledge-advantage → competence → self-inflicted downfall of doubters) — trigger this skill whenever that emotional engine is wanted for a different subject matter.
---

# Story Grammar Extraction

Most "make my story like this one" requests fail because the AI either copies surface content (same characters, same literal events — wrong, derivative) or ignores the reference entirely and writes something generic (loses whatever made the reference work). This skill is the middle path: extract the **function** each beat performs, discard the **literal content**, then refill the same functional slots with the new project's own established material.

This is a real, named technique — not invented for this skill. **Story grammar** (Vladimir Propp's 1928 *Morphology of the Folktale*, formalized in AI/narratology research by Rumelhart 1975 and successors) treats a narrative as a sequence of *functions* (a wrong done, a hero's departure, a helper's gift, a struggle, a victory, a return) that stay constant across wildly different surface stories. Modern computational narrative-generation research calls the adaptation step **narrative planning** or **template transfer**. Say this plainly if asked what the technique is called — it is a genuine academic term, not marketing language.

## The 4-step process

### Step 1 — Segment the reference into functional beats, not plot events
Read the reference start to finish, but log it as a table of **functions with timestamps/position**, not a plot summary. For a hook/revenge/prepper-style reference, the recurring functional slots tend to be:
- **HOOK** — an audacious, specific, out-of-context action or statement that raises an immediate question, before any explanation.
- **REASON** — compressed world/character setup, delivered as tight narration, not slow dramatized scenes.
- **PAIN/WOUND** — a concrete, specific, personal injury or humiliation the audience must feel before any payoff is possible. Vague hardship doesn't work; it needs a named person, a named moment, a named cruelty.
- **KNOWLEDGE-ADVANTAGE / CERTAINTY ENGINE** — whatever gives the protagonist an edge the audience knows about (foreknowledge, a rebirth, insider intel, a countdown). Its job is to convert the audience's experience from *suspense* ("will he win?") to *anticipation* ("when does it land?").
- **COMPETENCE DISPLAY** — the protagonist doing something difficult with visible mastery, in granular, almost ASMR-level detail. This is a reward beat in itself, not filler.
- **ESCALATING SMALL WINS** — frequent, small, visible payoffs along the way, not one deferred payoff at the very end. Check the reference's actual reward cadence (how often does *something* land) — this is usually far more frequent than a first draft assumes.
- **DRAMATIC IRONY (sustained, not one-time)** — recurring reminders of the gap between what the audience/protagonist knows and what other characters don't, running through nearly every scene, not delivered once and dropped.
- **SELF-INFLICTED DOWNFALL** — the people who wronged/doubted the protagonist undo themselves, ideally by revealing their true nature to each other; the protagonist is a witness/beneficiary, not the instrument, unless the project explicitly wants a direct-revenge protagonist.
- **DOUBTER ROSTER** — usually more than one group/person gets this treatment across the piece, each a distinct "type," so the payoff reads as a pattern, not a single coincidence.
- **PUBLIC VALIDATION** — some later moment where the protagonist's competence is witnessed/confirmed by someone whose opinion now matters, standing in for vindication even without direct confrontation with the original doubters.

Not every reference has every slot, and not every slot is equally weighted — log what's actually there, don't force a checklist onto a text that doesn't use a beat.

### Step 2 — Measure the rhythm, not just the presence, of each slot
For each function, note *where* it lands (rough % into the runtime) and *how much space* it gets. The reference's pacing signature usually reveals itself here — e.g. "setup compressed into under 15% of runtime via narration, first real payoff by the 40-50% mark, not deferred to the end." This timing profile is often the single most important thing to transfer — a story can hit every functional beat and still feel slow if the rhythm is wrong.

### Step 3 — Map each function onto the new project's own locked material
For each function slot, ask: *what does this project already have, or plausibly could have, that performs this exact function?* Prefer material that's already established/locked in the project's own bible over inventing something new — the goal is finding where existing pieces already fit the slot, not writing an unrelated new story that happens to hit the same beats. Only invent new material when a slot is genuinely empty and structurally necessary.

Explicitly do NOT transfer literal mechanics that don't fit the new project's own established rules (e.g. a literal reincarnation device doesn't belong in a project that has already ruled out magic/sci-fi elements — but the *function* that device served, audience-certainty, can be served by something else entirely, like foreknowledge from a different in-world source).

### Step 4 — Generate preserving both function AND rhythm
Write the new material so it lands each function in roughly the same relative position/weight the reference used (per Step 2), using the new project's own mapped content (per Step 3). Check afterward: does a stranger reading only the new material (never having seen the reference) feel the same *shape* of pain → certainty → competence → payoff, even though every literal detail is different?

## Common failure modes to avoid

- **Content-copying instead of function-copying** — reusing named devices/mechanics from the reference (a specific magic system, a specific betrayal plot) instead of finding the new project's own equivalent. If the new project explicitly forbids a mechanic (check its own bible/lock files first), never import it even if it was central to the reference.
- **Losing the rhythm while hitting the beats** — technically including every functional slot but spacing them like a slow-burn drama instead of the reference's actual tight cadence. Always re-check Step 2's timing profile against the draft.
- **Making the protagonist's payoff feel cruel/smug** — the reference genre's "self-inflicted downfall" function depends on the protagonist staying composed/controlled, not gloating; losing that register turns satisfying into distasteful.
- **One doubter, one payoff** — under-using the "doubter roster" function flattens the payoff into a single coincidence instead of a recognizable pattern the audience can track across the whole piece.

## When this skill produced a locked pattern for a project

If this process results in a locked, project-specific device (e.g. a named emotional-engine section in a story bible), that lock is the source of truth for that project going forward — this skill is the reusable *method*, not a substitute for reading the project's own bible before writing.
