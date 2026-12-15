---
name: ai-video-prompt-consistency-gate
description: Run on EVERY AI video/image generation prompt before it is delivered or generated. Catches self-contradictions between prompt fields (a FACTS block that disagrees with a shot's ACTION), unexplained state transitions, output-spec conflicts, negative-prompt self-sabotage, element overload, and per-shot variable overload — the defect classes that make a technically well-written prompt still fail at render time. Complements `ai-video-spatial-gates` (gaze/landmark/distance defects) and `gaze-direction-gate`; run all that apply, never one as a replacement for another. Built 2026-09-22 after Jayson caught 10 live defects in a delivered 30s Seedance prompt that had already passed an 8/8 Realism QA and a 16-item logic-gap taxonomy.
---

# AI Video Prompt Consistency Gate

## Why this exists

On 2026-09-22 a 30s Ducon Seedance prompt was delivered after passing:
- the seedance-prompting 8-gate Realism QA (scored 8/8),
- the ducon-video-production 16-item logic-gap taxonomy,
- the full Compliance Gate.

Jayson then found **10 real defects in it by hand.** Every existing gate passed it
because every existing gate checks the prompt **against reality** (is the physics right,
is the product real, is the eyeline possible). None of them checked the prompt
**against itself**, or asked **how much work one shot is asking the model to do.**

That is this skill's job. It is not a realism check. It is a self-consistency and
load check.

---

---

# PART 0 — RENDER-CONFIRMED ARCHITECTURE RULES (2026-09-22)

**These are not theory. These are failures observed in an actual paid render** of the
30s Ducon prompt, reported by Jayson after generation. They override any contradicting
guidance in any other skill, including `seedance-prompting`.

## A1 — ★ ONE GENERATION = ONE SHOT. NEVER MULTI-SHOT IN ONE PROMPT.

**CONFIRMED FAILURE:** a 30s prompt containing 8 timestamped shots with hard cuts was
submitted as one generation. The model **blended, skipped, and hallucinated** across the
shot boundaries — it did not cut. Specific observed damage: the continuous dolly-in of
Shot 5 came out as a jump cut; the daylight transition came out as a background flash;
the 0:24 cut ignored all preceding spatial depth.

**The rule:** current video models cannot interpret a shot list. Timestamps like `[0s]`
`[4s]` `[7s]`, "hard cut", and multi-scene direction inside one prompt are not
instructions to the model — they are noise that dilutes every real instruction in the
block.

**Write one prompt per shot. One generation per shot. Cut them in the edit.**

**This explicitly overrides** the "SEEDANCE 2.0 EXCEPTION — MULTI-SHOT WITHIN ONE
PROMPT" claim in `seedance-prompting` Non-Negotiable #12. That claim is disproven by
render evidence. Do not follow it.

**Corollary — prompt length:** a single-shot prompt stays inside the model's word limit
(Seedance 60-100 words). The 30s prompt was roughly 1,200 words. Length alone guaranteed
that the later instructions were never read.

## A2 — ★ NEGATIVE PROMPT TOKEN BUDGET: 8-12 TERMS MAXIMUM, PER SHOT

**CONFIRMED FAILURE:** a negative block of roughly 60 stacked terms (forbidding location
swaps, gestures, camera moves, miniatures, wardrobe changes, etc. all at once) caused the
model to **ignore the negative prompt entirely.** Attention weight is finite — every term
added divides it.

**The rule:**
- Maximum 8-12 negative terms per shot.
- Only terms relevant to THAT shot's specific failure mode. A shot with no character in
  it does not need `wardrobe change`. A static shot does not need `camera pan` listed
  five different ways.
- Never paste a global boilerplate negative block into every shot.
- Rank them: if you cannot justify a term as this shot's top-10 risk, delete it.

**Anti-pattern:** treating the negative prompt as a safety blanket. A long negative list
is not more protection — it is less, because it turns all of them off.

## A3 — PROP-STATE PRE-EXISTENCE

**CONFIRMED FAILURE:** the red marker circle was **already on the blueprint before the
finger/marker touched it.** The model renders the end-state of a described action from
frame one rather than performing the action.

**The rule:** for any shot whose subject is a mark being made, an object being placed, or
a state being changed, explicitly state the **starting** state as empty/absent in the
same prompt: "the paper is completely blank and unmarked at the start of the shot; the
red line appears only as the marker tip moves." Never describe only the action — describe
the before-state too.

## A4 — VFX CONTAINMENT / CHARACTER CLIPPING

**CONFIRMED FAILURE:** the amber wireframe was meant to rise from the tabletop as a flat
plan. Instead it **enveloped the character**, trapping him inside a wireframe cage.

**The rule:** any volumetric/holographic/growing element needs an explicit spatial
boundary AND an explicit exclusion of the character's body: "the wireframe stays entirely
on the tabletop surface, contained within the edges of the paper, never rising above
table height, never touching, overlapping, or surrounding the man's body." Put
`hologram surrounding the character, wireframe overlapping the body, character inside
the hologram` in that shot's short negative.

**Safest version:** keep the character out of frame entirely for any heavy-VFX shot. A
shot that has both a character and a growing volumetric effect is asking for the
clipping.

## A6 — ★ STATE-ANCHORED STAGING, NOT TIME-ANCHORED

**CONFIRMED FAILURE (2026-09-22, Jayson):** in a 30s prompt with multiple sequential
transformation stages marked only by timestamps (`[11s]` `[14s]` `[18s]`), the model
**merged the stages** — running later transformations early and blurring the boundaries
between them.

**Root cause:** a timestamp is a *suggestion* to a generator. It has no mechanism to
check "have I finished stage two yet?" There is nothing to measure completion against.

**The rule:** every transformation stage must declare an explicit **START STATE** and
**END STATE**, and the timestamp becomes secondary. A state is a checkable condition;
a time is not.

```
[14s] SECTION 6 — STAGE TWO
START STATE: flat glowing outlines float above the paper. No volume anywhere.
END STATE: a translucent 3D wireframe stands on the table. Still fully translucent,
no solid surface, no texture, no colour anywhere yet.
ACTION: [the single change that takes it from start to end]
```

Add to the prompt a governing line above the sections: *"The film moves through N defined
states. Each section must BEGIN in its stated start state and END in its stated end state.
The states must not merge, overlap or run ahead."* Add `stages merging, transformation
running ahead of its section` to the negative.

**This is the single highest-leverage fix for any multi-stage transformation prompt.**

---

## A5 — MINIMAL-MOVEMENT INSTRUCTIONS ARE NOT OBEYED

**CONFIRMED FAILURE:** "takes one step forward" was rendered as the subject **walking
multiple paces out of deep darkness.** Similarly "eyes directed down at all times" was
rendered as **direct eye contact with the lens** in the opening seconds.

**The rule:** a model will not execute a precisely scoped small movement on request. If
a movement must be small, **start the shot with the movement already complete** — frame
him already standing at the table, already looking down. Then the only instruction is a
pose, not a motion, and there is nothing to overshoot.

For gaze specifically: do not write the word for the thing you do not want. Instead of
"never looks at the camera," write what he IS doing — "head tilted down, gaze fixed on
the paper directly below his face." (This is Gate S0's mention=rendering principle
applied to gaze. Cross-check `ai-video-spatial-gates`.)

---

## Gate C0 — CORE PRINCIPLE: TWO FIELDS THAT DISAGREE = THE MODEL PICKS ONE AT RANDOM

A generation prompt is a stack of claims. `CONTEXT-FACTS` makes claims. `BLOCKING`
makes claims. `ACTION` makes claims. `CAMERA` makes claims. The negative prompt makes
claims. **The model does not resolve conflicts between them — it silently satisfies
whichever one won the embedding, and the other is lost.**

A contradiction is therefore not a cosmetic tidiness issue. It is a coin flip
introduced into the render, and you will not know which way it landed until you have
paid for the generation.

**The check is mechanical: read every field, extract every claim it makes about the
same entity, and confirm no two claims about that entity disagree.** Do this per
entity (each character, each prop, the camera, the environment, the output spec),
not per paragraph.

---

## THE 11 GATES

### Gate C1 — Position/Timeline Contradiction
**Defect:** `CONTEXT-FACTS` states a position with a time qualifier ("stands behind the
table from 0:02 onward") while a shot's `ACTION` covering that time shows them still
in transit ("walks forward toward the table" over 0:00-0:04).

**Check:** For every character, build the implied position at every timestamp from the
FACTS block, then from each shot's ACTION. Any disagreement is a fail.

**Fix pattern:** Shrink the movement so the FACTS timing is achievable — "starts one
step behind the table" instead of "starts three metres upstage" — or change the FACTS
timing to match the action. Never leave both.

---

### Gate C2 — Unexplained State/Environment Transition
**Defect:** The prompt establishes a closed state ("dark enclosed studio, night
interior, no windows") and later requires a different state ("bright daylight villa")
with **no stated mechanism connecting them.** The model resolves this as a teleport,
a hard location swap, or a garbled morph.

**Check:** For every change of environment, lighting state, time of day, or scale,
ask: *is the transition itself described, or only its two endpoints?*

**Fix pattern:** Name the transition as its own event — "the darkness dissolves into
daylight as one continuous lighting change within the same space" — or hard-cut to a
new setup and stop pretending it is continuous.

---

### Gate C3 — Gaze/Pose Conflict
**Defect:** A global constraint ("eyes directed DOWN at all times") collides with a
shot requirement ("head lifting", "we see his eye in macro"). The model resolves it by
having the character look at the lens — the single most common and most ruinous
failure in character work.

**Check:** For every shot, confirm the required framing is achievable **without
violating any global gaze/pose lock.** If the shot needs to see a feature the lock
hides, the lock and the shot are in conflict.

**Fix pattern:** Make the motion minimal and re-state the lock inside the shot — "head
lifts minimally, gaze remains downward." Never let a shot silently override a global
lock.

---

### Gate C4 — Technically High-Risk Camera Move
**Defect:** A move that is trivial in live action or post but is a known weak point for
video models — an unbroken push from medium shot to extreme macro, a move that crosses
a scale boundary, a move that must stay perfectly continuous across a big change.

**Check:** For every camera move, ask: *how many times does the subject's apparent
scale multiply across this move?* Large multiples in one unbroken move are high risk.

**Fix pattern for a generation prompt:** do NOT reach for post-production concepts like
"hidden optical blend" or "invisible stitch" — a generator has no timeline and cannot
act on them. Instead use **explicit temporal continuity plus one simple causal action**:
state a single steady move with named start and end framings, and let the cut do the
rest. If the move is still too large, split it into two shots at a hard cut.

---

### Gate C5 — Scale Ambiguity (the Toy-World defect)
**Defect:** Something grows, shrinks, or is viewed at a changing scale, and the prompt
never states which scale is real. The model renders a miniature/diorama/toy version
of what should be a full-size environment.

**Check:** Any time scale changes, confirm the prompt explicitly says what the END
scale is in real-world terms.

**Fix pattern:** "reads as a real full-size environment a person could walk into, never
a small model on a table" — and put `miniature model, toy world, diorama, tabletop
scale model` in the negative.

---

### Gate C6 — Entity Appearance/Exit Without Mechanism
**Defect:** `Headcount` changes between shots ("1 person" → "zero people from 0:22")
with no stated reason. The model may keep them, duplicate them, or dissolve them
mid-frame.

**Check:** Every entity that appears or disappears needs either (a) an on-screen
mechanism, or (b) a hard cut to a setup where they are simply not present.

**Fix pattern:** Prefer (b) — a hard cut to a new angle removes an entity with zero
generator effort. Do not write an on-screen exit unless the exit itself matters.

---

### Gate C7 — Static/Animate Conflict
**Defect:** `BLOCKING` says a character holds still while `EMOTION` or `ACTION` implies
activity ("watching his idea take form"). The model animates the body.

**Check:** Wherever stillness is required, confirm nothing else in the shot invites
motion.

**Fix pattern:** Say what may move and what may not, explicitly: "body remains
completely still — no steps, no gestures, no turning, no leaning. Only his facial
expression changes." Add `character walking/gesturing/leaning during shot N` to the
negative.

---

### Gate C8 — Output Spec Conflict
**Defect:** The `GENERATE:` line names one resolution while the quality suffix names
another ("1080x1920" + "4K, Ultra HD"). Boilerplate suffixes are the usual culprit —
they get pasted in without being reconciled against the explicit spec.

**Check:** Scan the whole prompt for every resolution, aspect ratio, frame rate, and
duration claim. There must be exactly one of each.

**Fix pattern:** Keep the explicit `GENERATE:` line as the single source of truth and
strip any conflicting term from the suffix.

---

### Gate C9 — Element Overload / No Hierarchy
**Defect:** A single shot lists many distinct objects to render or transform with no
stated priority. The model distributes attention evenly, and the elements that
actually matter come out as weak as the trivial ones.

**Check:** Count distinct nameable elements per shot. More than about four with no
hierarchy is a fail.

**Fix pattern:** Rank them in the prompt itself, in words:
```
PRIMARY, established first and most clearly: [the 1-2 things that carry the shot]
SECONDARY, appearing as the structure completes: [supporting elements]
TERTIARY, minor accents only: [dressing]
```

---

### Gate C10 — Negative-Prompt Self-Sabotage
**Defect:** The negative prompt forbids something the positive prompt requires. The
canonical case: `no CGI, no 3D render` in the negative while the shot's whole point is
a glowing holographic wireframe. The negative can suppress the hero element entirely.

**Check:** Read the negative list against the positive prompt line by line. Any term
that describes something the prompt asks for is a fail. Watch especially for
copy-pasted boilerplate negative blocks.

**Fix pattern:** Narrow the term to the failure mode you actually mean — `game-like CGI
appearance, video game render, cartoon shading, plastic look` instead of a blanket
`CGI, 3D render`. Keep the aesthetic complaint, drop the structural ban.

---

### Gate C11 — ★ PER-SHOT VARIABLE LOAD BUDGET (the highest-value gate)
**Defect:** One shot is asked to change many independent things at once. Each addition
multiplies failure probability; the shot becomes the single point where the whole
piece breaks.

**The count:** for each shot, count how many of these change **within that one shot**:
1. Object growth/scale change
2. Materialization / state change of a surface
3. Lighting or time-of-day change
4. Camera movement
5. Environment/location change
6. Character motion
7. Character entrance/exit
8. Focus change

**The budget:**

| Variables | Risk | Action |
|---|---|---|
| 1 | Safe | Ship it |
| 2 | Acceptable | Ship it, they should be causally linked |
| 3 | Elevated | Justify each one; drop any that is decorative |
| 4+ | **High — expect failure** | **Split the shot** |

**Fix pattern:** split at a hard cut and let each resulting shot carry one or two
variables. Sequence them so each shot *finishes* its change before the next begins, and
state that explicitly in the next shot — "continues directly from the end of Shot N:
the structure is already fully solid and unchanged. NO further growth happens here."

This ordering is what preserves the *perception* of one continuous transformation while
only ever asking the generator to solve one problem at a time.

---

---

# PART 3 — DECLARATION INTEGRITY GATES (D1-D7)

Added 2026-09-22 from a second live QA pass by Jayson on an already-corrected prompt.
His summary of the class: **"the biggest errors are continuity/logic conflicts, not
wording."** These catch a declaration that is contradicted, unenforced, or left
unresolved elsewhere in the same prompt.

### D1 — Scope Declaration vs Structural Instruction
**Defect:** a FACTS-level declaration is contradicted by the prompt's own structure —
e.g. `Location: ONE single place` while the body contains `HARD CUT` to a different
setup. The model cannot tell whether it is allowed to change anything.
**Fix:** declare what stays fixed and what is permitted to change, separately: *"one
single physical place for the entire film. What changes is the camera position and the
time of day, never the place itself."*

### D2 — Global Constraint vs Shot Requirement (same attribute)
**Defect:** a global lock is written in absolute terms ("gaze fixed down at all times")
while a specific shot needs that attribute visible or altered (a macro of the eye).
The model resolves the collision unpredictably — usually by breaking the lock.
**Fix:** re-state the lock *inside* the shot that stresses it, in that shot's own terms:
*"the eye is angled downward, looking at something below it, not toward the lens and not
upward."* Generalises Gate C3 from gaze to any attribute.

### D3 — Multi-Element State Ambiguity
**Defect:** a transformation is described for one element on a surface while other
elements on that same surface are left unaddressed — "the printed black lines begin to
glow and lift" says nothing about the red marker circle drawn earlier. The model guesses,
and often transforms everything.
**Fix:** for every transformation, name what does NOT transform and state its unchanged
condition: *"the red marker circle has NOT lifted and does NOT glow — it remains printed
flat on the paper, ordinary red ink."* Put the wrong behaviour in the negative.

### D4 — Directional Ambiguity in a Sweep / Wave / Travel
**Defect:** a travelling effect is described relationally ("from the near edge backward
toward the pergola") in a scene whose geometry makes "near" and "backward" ambiguous.
**Fix:** define origin and destination as named, unambiguous points, plus the direction
relative to camera: *"it begins at the very nearest edge of the walkway, the end closest
to the camera and furthest from the pergola, and moves away from the camera, up the
walkway, ending at the pergola at the far end."*

### D5 — Continuity Assertion Without Enforcement Criteria
**Defect:** the prompt asserts continuity ("the same walkway seen in daylight") without
giving the model any criteria to satisfy it. An assertion is not an instruction — the
model has nothing to match against, so it invents.
**Fix:** convert the assertion into a checklist of matching attributes: *"every major
architectural element must match — same slab size and layout, same grass strip spacing,
same pergola proportions, same pillar positions. This is an exact geometric continuation,
not a similar garden."* Where possible, supply the real reference image as a keyframe —
an image is stronger than any wording.

### D6 — Orphan Prop
**Defect:** a prop is introduced for set dressing and never resolved. Unresolved props
drift, move, disappear, or get picked up.
**Fix:** every named prop gets a stated fate, even if the fate is "nothing": *"they remain
completely stationary and untouched for the entire film. Nobody picks them up and they
never move."* Extends Gate A3 from prop *origin* to prop *persistence*.

### D7 — Reference-Lock Paraphrase Risk
**Defect:** a character reference image exists, yet the prompt describes the wardrobe in
words ("white cord tassel ties"). Any description is an interpretation, and the model
follows the words over the image where they diverge.
**Fix:** defer to the image rather than re-describing it: *"wardrobe matches the attached
character reference image exactly — do not reinterpret, restyle or redesign any garment,
headwear or detail."* Describe in words only what the image cannot show.

### D8 — Metaphor Literalization (atmospheric change written as physical action)
**Defect:** a change in light, exposure, mood or atmosphere is described using
physical-action verbs — "the darkness **peels back** and **falls away** from the top of
frame," "shadow **creeps** across," "silence **descends**." The model has no concept of
figurative language: it renders darkness as a physical sheet that visibly peels off.

**The rule:** a generator literalises every verb. If a thing cannot physically move, do
not give it a verb of motion.

**Fix:** describe the change in the language of exposure and light, and explicitly deny
any physical change:
> ❌ "the black studio darkness overhead peels back and falls away, and daylight floods
>    down into the space behind it"
> ✅ "the exposure transitions from cold studio darkness to full natural daylight. This is
>    a lighting change only — no physical element moves, opens, retracts or is removed
>    from the scene, and the architecture stays exactly as it is."

Add `darkness as a physical object, sheet or curtain moving, ceiling opening, roof
retracting` to the negative for that shot.

**Related, same root cause:** the standing rule that a camera rig must never be named to
describe camera movement ("drone shot", "gimbal move") because the rig renders as a
literal object in frame. Both are the same failure — **the model has no figurative
register.** Scan every prompt for verbs attached to non-physical subjects: light,
darkness, silence, time, mood, energy, focus, attention.

### D9 — Camera Roll Written as Subject Rotation (2026-10-24, majlis build prompt)
**Defect:** "the courtyard spins into view, upside down, then rotates upright" gives the
rotation verb to the BUILT subject, so the model may literally rotate the building/yard.
**Fix:** give every tilt/roll to the camera and pin the subject: *"every tilt and roll
comes from the camera; the ground and everything built on it stay level and fixed."*
Same for "sky sweeps past" → "the sky passes as the camera rolls." Negative:
`rotating building, tilting ground`.

### D10 — Level/Volume Change Without a Ground Mechanism (2026-10-24)
**Defect:** a FLAT start state (bare land) must end in a SUNKEN or RAISED end state, but
the prompt never says how the ground level changes; the model pastes the pit in or keeps
it flat. **Fix:** name the earthwork as its own state change ("the burst lifts the sand
out of the rectangle and leaves a clean pit about 45 cm deep with straight sides") and
give each zone a build order that a real crew would follow (excavate → retaining walls →
caps → floor → steps → deck → planting → furniture). Pair with the ZONE MAP + PLACEMENT
RULES block (memory `assembly_placement_zone_rule`).

### D11 — Orientation Word Planted Late (RENDER-CONFIRMED 2026-10-24, majlis gen 1)
**Defect:** State 5 said "the roll turns from upside-down toward upright" and State 5 END
said "nearly upright". The render rolled INTO upside-down at 16-18 s and held the last 2 s
inverted (sky at the bottom). Mentioning the bad orientation in a late state = rendering it
(S0), and a hedge ("nearly") gives no target.
**Fix:** never write upside-down/inverted/tilted in the last two states. State the final
orientation positively and absolutely in the last two states: *"the horizon is level, the
sky fills the top of the frame and the ground the bottom."* Negative: `inverted frame,
upside-down ending`.

### D12 — Material Bleed Between Neighbouring Zones (RENDER-CONFIRMED 2026-10-24)
**Defect:** the prompt named "long linear grey-blend pavers" for the steps right next to
"large light-grey riven slabs" for the floor. The render laid the floor with dark linear
pavers first (11.5-12.7 s), then dropped the large slabs ON TOP of them, overlapping and
tilted (12.7-13.8 s) — a filled spot refilled. **Fix:** each surface is laid ONCE, in one
pass, and the prompt says so ("the floor is laid once, in one pass, with one material");
name a second material only inside its own zone sentence, never in the same action
sentence as the floor. Negative: `second layer of paving, slabs landing on pavers`.

---

## MANDATORY OUTPUT FORMAT

Never report this audit as prose. Always show the table, every gate, every shot:

```
─── PROMPT CONSISTENCY GATE ─────────────────────
C1  Position/timeline contradiction   ✅/❌ — [note]
C2  Unexplained state transition      ✅/❌ — [note]
C3  Gaze/pose conflict                ✅/❌ — [note]
C4  High-risk camera move             ✅/❌ — [note]
C5  Scale ambiguity                   ✅/❌ — [note]
C6  Entity exit without mechanism     ✅/❌ — [note]
C7  Static/animate conflict           ✅/❌ — [note]
C8  Output spec conflict              ✅/❌ — [note]
C9  Element overload / hierarchy      ✅/❌ — [note]
C10 Negative-prompt self-sabotage     ✅/❌ — [note]
C11 Variable load per shot            [table: shot → count → verdict]
D1  Scope decl vs structure           ✅/❌ — [note]
D2  Global lock vs shot requirement   ✅/❌ — [note]
D3  Multi-element state ambiguity     ✅/❌ — [note]
D4  Sweep/travel direction defined    ✅/❌ — [note]
D5  Continuity has enforcement criteria ✅/❌ — [note]
D6  Orphan props resolved             ✅/❌ — [note]
D7  Reference-lock not paraphrased    ✅/❌ — [note]
D8  No metaphor literalization        ✅/❌ — [note: scan verbs on light/dark/time/mood]
A6  State-anchored, not time-anchored ✅/❌ — [note]
─────────────────────────────────────────────────
RESULT: [X/20] — [PASS / FIX BEFORE DELIVERY]
HIGHEST-RISK SHOT: [shot N] — [why]
─────────────────────────────────────────────────
```

**Always name the highest-risk shot, even on a full pass.** On the 2026-09-22 Ducon
prompt that shot carried 7 variables and was correctly identified as roughly a 70%
failure risk before a single credit was spent.

---

## WHEN TO RUN

- On every AI video/image generation prompt, before delivery to Jayson.
- Again before any generation call, if the prompt changed after delivery.
- On any prompt inherited from an older plan file before reusing it.

Run alongside, never instead of:
- `ai-video-spatial-gates` (S0-S3: mention=rendering, landmark scale, facing ambiguity)
- `gaze-direction-gate`
- the project's own gates (e.g. ducon-video-production's 16-item logic-gap taxonomy,
  seedance-prompting's 8-gate Realism QA + Compliance Gate)

Those check the prompt against reality. This one checks the prompt against itself, and
checks how much you are asking of one shot.

---

## MODEL-SPECIFIC NOTE — GENERATORS ARE NOT EDITORS

A video generator has no timeline, no layers, and no post-production stage. Any
instruction that only makes sense to an editor is dead text to it:

| Dead to a generator | Use instead |
|---|---|
| "hidden optical blend" | one steady move with named start/end framings |
| "invisible stitch", "seamless join" | a hard cut |
| "cross-dissolve between A and B" | describe the change as one continuous action |
| "we hide the cut in the flash" | split into two shots, accept the cut |
| "match cut from the previous clip" | re-state the full end-state of the previous clip |

Write causal actions the model can perform inside one continuous take, and use hard
cuts for everything else.
