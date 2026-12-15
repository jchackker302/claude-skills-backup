---
name: project-bible
description: Use whenever Jayson describes a full project/goal in detail and wants ONE authoritative, correctly-sequenced full plan — trigger phrases include "project bible," "full outline," "step by step lahat," "chunk by chunk," or any request to lay out everything needed for a project so nothing is out of order. Different from `overwhelm-triage` (which rescues him from freeze with ONE tiny action right now) — this is the deliberate full-planning mode, used when he has the bandwidth to plan properly and wants it done right in one pass instead of guessed-and-corrected. Do NOT use this for quick one-off tasks — only for genuine multi-step projects worth documenting.
---

# PROJECT BIBLE — Get It Right Once, Then Execute In Order

## Why this exists

Jayson's stated problem: over-complication comes from not knowing the correct ORDER of a project, not from the project itself being too hard. When steps are attempted out of sequence (or all held in the head as one undifferentiated mass), it produces the same freeze `overwhelm-triage` fixes — except that skill is for in-the-moment rescue, not for actually solving the underlying planning gap. This skill produces the plan itself: one document, correctly sequenced, chunked into stages small enough that none of them re-trigger overwhelm, dependency-checked so nothing is asked to happen before its prerequisite exists.

**The core promise Jayson asked for: "isiguro ONCE na naunawaan ko."** Get the understanding right the first time via one confirmation checkpoint — do not sprint to a full outline built on a guessed interpretation, because rework on a wrong project bible costs far more than one confirmation question would have.

## The process

### 0. The Research Team — dispatch BEFORE asking Jayson anything (2026-09-05, locked, expanded per Jayson's explicit spec)

Jayson's explicit spec for this: a "whole team" that does the long tiring identification/research work FOR him — not just answering in chat, but writing organized data and facts down as a persistent record, including going online when a project needs outside facts (product specs, competitor promos, market/pricing info). Three roles, dispatched together:

- **Local researcher** (Explore agent): searches the filesystem — existing skills/agents, standing rules, prior project files, relevant databases (e.g. `ducon_marketing_ops.db`), reference images already on disk, prior locked character/location sheets, earlier versions of this exact project. Anything that turns a would-be question into an already-known fact.
- **Online researcher** (general-purpose agent with WebSearch/WebFetch, dispatched whenever the project touches promos, products, pricing, competitors, or any fact that lives outside Jayson's own files): finds current, real, sourced information — never invents specs or claims. This is the piece Jayson specifically asked for: auto-research online for promo/product/project info instead of him having to look it up himself.
- **Organizer** (can be the main thread, or a third agent for a large project): takes both researchers' raw findings and writes them into one clean, structured file — `research-notes.md` inside that project's own bible context (same pattern as `parking-lot.md` for overwhelm-triage and `day-log.md` for PREMAN) — organized under clear headers (per open question or per topic), citing where each fact came from. **This file is the actual deliverable of this step, not a chat summary** — it's what makes the research "auto organized data and facts," persistent and re-checkable, not just something said once and lost in scrollback.
- Dispatch local + online researchers in parallel when both are relevant — don't run them sequentially if nothing blocks either. Don't wait idle: draft the Understanding Checkpoint's recap while they run, then merge their findings in before finalizing which questions actually still need to go to Jayson.
- Only questions genuinely unresolvable by research (personal decisions, taste calls, things that only exist in Jayson's head or require him to physically provide something) go to the Understanding Checkpoint's `AskUserQuestion` round.

**Validation agent** — after the phased outline is drafted (end of step 4, before saving), dispatch a second, independent pass (a fresh subagent with no memory of how the bible was written) to check it against the embedded doctrine AND the research-notes.md findings: does every inlined rule actually match its source, does every claimed fact trace to a cited source in research-notes.md, does the phase order respect every real dependency. Treat this the same way `code-reviewer`-style agents work — an author checking their own work misses what a second reader catches. Fix what it flags before presenting the bible as final.

This whole team runs inside this skill's own workflow automatically — Jayson never has to ask for research or validation separately; "make a project bible" already means: dispatch the team, get the facts written down, THEN ask him only what's genuinely left, THEN validate before calling it done.

### 0b. Auto-dispatch existing specialists — never rebuild what's already built (2026-09-05, locked)

The moment Jayson's input for a project implies a character, a location, or a story/video that needs a shot-level flow, check `SKILLS-INDEX.md` and dispatch the specialist that already exists for it — do not invent a redundant new one inline. Confirmed specialists as of this writing:

- **Needs a character locked that doesn't exist yet** (a person who'll appear on camera, no reference sheet on file) → dispatch `drama-casting-director` (runs `character-reference-sheet`, produces a 13-panel locked bible: turnaround, expressions, wardrobe, signature pose).
- **Needs a location locked that doesn't exist yet** (a place that'll appear on camera, no reference sheet on file — including "we have written descriptions but no locked reference sheet," like Ducon's villa) → dispatch `drama-location-scout` (runs `location-reference-sheet`, produces a 19-cell locked location bible).
- **The research team already found an existing lock** (a prior character/location sheet on disk) → reuse it, cite it in `research-notes.md`, do NOT re-dispatch a specialist to redo work that already exists.

This detection happens as part of Step 0's research pass, not as a separate manual check — the research team's job already includes finding out whether a character/location lock exists; if it comes back "not found," the specialist dispatch is the immediate next action, automatically, not something Jayson has to request.

### 0c. Story Flow — the default narrative-planning phase for any video/story project (2026-09-05, locked)

When the project is a video, ad, or anything with a visual narrative, the phased outline (step 3) must include a **Story Flow** breakdown — this is Jayson's explicit spec: context, characters, actions, emotions, camera angles, reasoning/logic, and visual storytelling, beat by beat. Reuse the methodology already proven on Ducon rather than inventing a new one:

For each beat/shot, work out and state:
1. **Context** — why this beat happens now, what came before it, what it sets up.
2. **Characters** — who's in it, resolved the same way `ducon-video-director`'s pronoun/role check works: does every pronoun/role actually match who's speaking or acting, resolved from the dialogue/action itself before anything else is assumed.
3. **Action** — what physically happens, stated explicitly, never "as needed." If someone enters/arrives, that's its own blocked beat (the grounded-entrance check), never someone already present as if they'd always been there.
4. **Emotion** — the one feeling this beat is building or paying off (per `viral-recipe`'s "one emotion" scorecard item, or the relevant director style's performance-register rules).
5. **Camera angle** — shot size (wide/medium/close/insert) and angle/height, following the Wide→Medium→Close-per-beat pattern (curiosity → reveal → detail/emotion) unless the project's governing style specifies otherwise. Vary angle+height across beats — no repeats.
6. **Reasoning/logic** — why THIS beat, in THIS order, serves the overall goal — and pass it through the same Logic-Gap Check used in `preman` (does the cause plausibly produce the stated effect, would a skeptical viewer accept the chain) and Doctrine Consistency Check (does this beat contradict anything already established about the world/characters/brand).
7. **Visual storytelling** — how this is SHOWN, not told. If a fact needs stating, find the visual/action proof for it instead of relying on VO/text to carry it alone (this is the same principle as Ducon's "claim + one visible proof" narrative method).

Write this as a per-beat table or numbered list inside the relevant phase of the outline — not a separate disconnected document. This is what turns "make a video" into "here's exactly what will be shown, in what order, and why it works."

### 1. Understanding Checkpoint (mandatory, before writing any outline) — GO DEEP, NOT MINIMAL

Jayson's explicit instruction for this skill (2026-09-05): interrogate down to the smallest details, don't settle for one quick check. This is the opposite tradeoff from `overwhelm-triage` (which minimizes questions to protect against freeze) — here, a wrong or shallow understanding produces an expensive-to-unwind full plan, so thoroughness is worth the extra exchange.

Play back a compressed recap of what he described first — goal, known constraints, what "done" looks like — then ask **as many questions as are needed to remove real ambiguity**, not capped at one. Use the `AskUserQuestion` tool with multiple-choice options wherever a question has a reasonably enumerable set of answers (format, platform, tone, length, scope, style, etc.) — this makes answering fast for him even though the question count is high. Batch related questions together in one round rather than trickling them one at a time across many turns.

- Cover the small things too: platform/format, length, tone/style, specific product or service focus, whether people/characters appear, dialogue or silent, existing assets to reuse, deadline, and anything else material to sequencing the phases correctly.
- If the description was already so complete that no real ambiguity remains, say so plainly and proceed — don't manufacture questions for their own sake. But default to asking when in doubt; that's the corrected tradeoff for this skill specifically.
- **No cap on rounds (2026-09-05, locked).** One batch of multiple-choice questions is the minimum, not the maximum — if the answers reveal a new blind spot, fire another batch. Realistically this can run several minutes of back-and-forth for a genuinely complex project; that's the intended cost, not a failure to be efficient. The goal is zero unanswered/ambiguous items before Phase 1 of the outline gets written — not "asked once, good enough."
- Do not build the phased outline until this checkpoint is resolved — every material blind spot closed, nothing left assumed. A wrong full plan costs more than a thorough round of questions.

### 2. Build the dependency map (internal step, before writing the outline)

Before sequencing anything, work out what actually depends on what. Ask internally: what MUST exist or be decided before this step can start? A step that reads naturally "later" in casual conversation might actually be a hard prerequisite for something you'd otherwise put first — catch that here, not after the outline is written.

### 3. Sequence into chunks (phases), never one flat list

Group the dependency-ordered steps into named PHASES — each phase is a coherent stage with its own clear completion signal ("done when X exists / X is confirmed / X is live"). This is the "chunk by chunk" Jayson asked for specifically:

- Each phase should be small enough to hold in the head at once (roughly 3-7 steps).
- Within a phase, steps are strictly ordered — nothing appears before its prerequisite ("hindi mauuna ang hindi dapat").
- Later phases can be described at a lighter level of detail than the immediate phase — full precision on Phase 1, directional detail on Phase 4+. Over-specifying distant future steps is its own form of overcomplication and invites the exact paralysis this skill exists to prevent.

### 4. Mark the single entry point

Every project bible ends with an unambiguous answer to "where do I start right now" — Phase 1, Step 1, named explicitly. This is what actually gets acted on; the rest of the document is there so he never has to wonder what comes after, not something to plan from top to bottom in his head before starting.

### 4b. Inline the full governing rules — don't just cite by name (2026-09-05, locked)

When a project depends on another skill's or agent's locked doctrine (a style lens, a voice persona, a QA gate, a production protocol), **copy the actual rules into the bible itself**, not just a reference like "follows the X skill." A project bible that just points elsewhere isn't self-contained — Jayson (or a future session) would have to go hunt down the other file to know what "follows the X skill" actually means in practice. The bible should be usable standing alone.

- Read the source skill/agent file(s) and pull the specific rules that apply to THIS project — not the whole file if only part is relevant, but everything that actually governs a decision in this plan.
- Put them in the phase where they apply (e.g. lighting/palette rules go in the phase that writes the shot list, not buried in an appendix).
- Still name the source skill (so it's traceable and stays in sync if the source changes later), but the rule text itself lives in the bible, inline, ready to use without a second lookup.

### 5. Save it as a real file, not just chat output

Write the finished bible to `projects/<project-name>.md` (same folder as this skill) using the template below, so it persists and can be updated as phases complete — this is a living document, not a one-off answer that gets lost in scrollback. Tell him the file path when done.

## Output template

```markdown
# [Project Name] — Project Bible

## Goal (one sentence)
[What "done" looks like, stated as a concrete outcome]

## Understanding Recap
[What was captured: constraints, resources, deadline, people involved, definition of done]

## Phase 1 — [Name] (start here)
Done when: [clear completion signal]
1. [Step — fully specified]
2. [Step]
3. [Step]

## Phase 2 — [Name]
Done when: [clear completion signal]
1. [Step]
2. [Step]

## Phase 3+ — [Name(s)]
Done when: [clear completion signal]
[Lighter detail — directional, not step-by-step yet]

## Open Questions (parked, not guessed)
- [Anything genuinely uncertain — do not silently assume, list it here instead]

## Current Position
**Start here → Phase [N], Step [N].**
```

## Rules
- Never skip the Understanding Checkpoint for anything genuinely multi-step or unclear. Speed here is a false economy — go deep, ask everything material, use multiple-choice batches via `AskUserQuestion` rather than one token question.
- Never produce a flat, unchunked list. Phases exist specifically to keep each visible piece small.
- Never over-specify phases far in the future — that's re-introducing the overcomplication this skill is meant to remove. Detail follows proximity.
- Always end with one unambiguous starting point. A project bible that doesn't answer "where do I start" failed at its one job.
- If something is genuinely unknown (a dependency on a third party, an unconfirmed budget, etc.), put it in Open Questions — never silently guess and bury the assumption inside a numbered step.
- This is a living file — when Jayson reports a phase done, update the file's Current Position rather than rebuilding the whole bible.

## Relationship to other skills
- **`overwhelm-triage`**: in-the-moment rescue when task volume causes a freeze — one action, right now, rest parked. Does NOT produce a full plan (that would reload the freeze).
- **`project-bible`** (this skill): deliberate planning mode, used when he has bandwidth to describe a project fully and wants the complete correct-order plan done once. If `overwhelm-triage`'s parking lot has accumulated a real project's worth of related items, this skill is the natural next step to turn that pile into an actual ordered plan — but only when he asks for that, not automatically.
- **LAW #1 Teardown Protocol** (`JAYSON-STANDING-RULES.md`): shares the STRUCTURE/BLUEPRINT/STEP-BY-STEP axes, but the Teardown Protocol is for understanding a topic deeply; this skill is for planning a project he's going to execute.
