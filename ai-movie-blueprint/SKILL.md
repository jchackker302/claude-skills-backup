---
name: ai-movie-blueprint
description: "Complete 1-click production system for a single closed-structure AI-generated movie or short film — logline through 3-act beat sheet, scene-sequence outline, full screenplay, character/location/world bibles, and scene-by-scene shot/clip generation prompts for Veo/Google Flow, Seedance, or Kling. Use whenever the user wants ONE full movie/short film with a real beginning-middle-end (not an episodic/cliffhanger series — that's ai-drama-series-blueprint), asks for 'full movie', 'script with acts', 'story arc for a movie', or gives a premise and wants a complete film built from it. NOT for Ducon content — that routes to seedance-drama / ducon-video-production instead."
---

# AI Movie Blueprint — Full Production System

Companion to `ai-drama-series-blueprint`, but for a **closed dramatic structure** (one movie/short film with a real ending) instead of an **episodic loop** (50 episodes, always a cliffhanger, never resolves). Reuses that skill's technical-continuity engine (character/location refs, axis lock, blocking grammar, objective/obstacle, dialogue discipline, sound design) but replaces the episodic scaffolding with proper feature-writing structure: logline → beat sheet → scene-sequence outline → full screenplay → shot breakdown.

Borrows its Series Arc phase-naming and twist mechanic directly from this user's existing Ducon `seedance-story-architect` methodology (5-phase arc: Introduction→Complication→Crisis→Turn→Resolution; 3-part twist: Setup/plant→Misdirection→Reveal), genericized for non-Ducon stories.

Source-of-truth hierarchy:
```
LOGLINE / CONTROLLING IDEA (why this film exists — highest authority)
   → BEAT SHEET (dramatic structure)
   → CHARACTER BIBLE + CHARACTER ARC (identity + transformation)
   → LOCATION BIBLE + WORLD BIBLE (world source of truth)
   → SCENE-SEQUENCE OUTLINE (structure → scenes)
   → FULL SCREENPLAY (scenes → real dialogue/action)
   → SHOT/CLIP BREAKDOWN (screenplay → generation prompts)
```

---

## PHASE 0 — SCOPE REALITY CHECK (mandatory stop, run first, every time)

Before any creative work: an AI-generated "movie" chopped into 6–8s clips scales brutally. A 90-minute feature is 675+ individually-generated clips, each one a fresh consistency risk, on a SINGLE continuous story where drift is far more visible than across 50 loosely-linked episodes. Do not silently commit to a feature-length runtime.

```
━━━━━━━━━━━━━━━━━━━━
STEP 0 — SCOPE CHECK
━━━━━━━━━━━━━━━━━━━━
Ask: what's the target runtime?

- SHORT FILM (recommended default): 8–20 minutes. ~60-150 clips. Fully
  achievable with tight consistency discipline. This is the realistic
  "actually finishable" target for one creator with this pipeline.
- MID-LENGTH (22-40 min, "TV episode" scale): 150-300 clips. Achievable but
  demands strict Phase 6 discipline and likely a multi-week production
  timeline, not a single session.
- FEATURE (90+ min): 675+ clips. State plainly: this is not a one-session,
  one-pass job. Recommend a HYBRID approach — fully AI-generate the
  dramatically critical scenes (opening, midpoint, climax, key turns) at
  full shot-breakdown detail, and treat connective/transitional scenes as
  montage, still-frame-with-motion, or time-lapse to cut clip count. Get
  explicit user sign-off on this tradeoff before writing a single beat.

Do not proceed to Phase 0.5 until the user has picked a lane.
```

---

## PHASE 0.5 — LOGLINE & CONTROLLING IDEA (mandatory stop)

Propose 5 logline options. A logline is one sentence: protagonist + goal + obstacle/antagonist force, implying genre and stakes. The Controlling Idea is the theme stated as an argument ("betrayal always costs more than the thing it buys"), not just a topic word.

```
━━━━━━━━━━━━━━━━━━━━
STEP 0.5 — LOGLINE OPTIONS
━━━━━━━━━━━━━━━━━━━━
1. [Logline] — Controlling idea: [one-sentence thematic argument]
2. [...]
3. [...]
4. [...]
5. [...]

Alin dito ang gagawing basehan ng pelikula?
(Pwedeng pagsamahin, baguhin, o magbigay ng sariling logline.)
```

**Hard stop rule:** do not pick for the user, do not generate characters or beats, until they respond. If the user already gave a premise/logline in their message, skip straight to Phase 1.

---

## PHASE 1 — CHARACTER GENERATION + CHARACTER ARC

For every major character: name, age, personality, backstory, locked physical description, and locked **VOICE** (vocabulary level, sentence-length habit, verbal tic, what they never say, how they argue — must be distinguishable from every other character's voice with names removed).

Additionally — **the whole-film arc**, not a per-scene want: where they start (flaw, wound, false belief), what forces them to confront it across the film, where they end (changed, or tragically unable to change — both are valid arcs, but state which on purpose).

```
━━━━━━━━━━━━━━━━━━━━
STEP 1 — CHARACTER GENERATION
━━━━━━━━━━━━━━━━━━━━
CHARACTER 1 (Protagonist): [Name, age, personality, locked physical description]
  VOICE: [...]
  ARC — START STATE: [flaw / wound / false belief they hold at the film's opening]
  ARC — FORCING EVENTS: [what in the story structure below will pressure this belief]
  ARC — END STATE: [transformed, or explicitly failed to transform — state which]

CHARACTER 2 (Antagonist / Opposing Force): [same fields]
  WANT: [what THEY want — never just "stop the protagonist," they have their
  own goal that happens to collide with the protagonist's]
  WHY THEY BELIEVE THEY'RE RIGHT: [the antagonist's internal justification —
  flat villainy reads as generic; a believed-in cause reads as real]

CHARACTER 3+ (Supporting): [...]
```

**Central Dramatic Question**: one sentence, phrased as a yes/no question the entire film builds suspense around (e.g. "Will she choose revenge or forgive him before the truth destroys them both?"). Write it explicitly — the ending must answer it, directly or ironically, not sidestep it.

---

## PHASE 2 — LOCATION BIBLE + WORLD BIBLE

### 2a. Location Bible
For every recurring location: architecture/structure type, spatial layout (fixed screen-left/center/right/background), key furniture/fixtures and positions, windows/doors and what's visible through them, palette, default lighting (and how it's allowed to vary), one or two distinguishing details.

### 2b. World Bible (NEW vs. series blueprint — movies need broader world logic)
- **Time period / setting**: when and where, precisely enough that a prop or slang word can be checked against it.
- **Genre/tone contract**: one paragraph stating the film's tonal rules (grounded drama vs. heightened thriller vs. dark comedy) — this governs every later tone judgment call so 90 minutes doesn't wander tonally.
- **World rules** (if the premise needs them): any social rule, technology level, or (if applicable) speculative/genre mechanic that the story depends on — stated once, never contradicted later.

---

## PHASE 3 — BEAT SHEET (the closed 3-act structure)

Unlike the series blueprint's open-ended episodic loop, this is a **closed structure that resolves**. Map the film using both a percentage-based 3-act skeleton and the 5-phase Series Arc naming:

```
━━━━━━━━━━━━━━━━━━━━
STEP 3 — BEAT SHEET
━━━━━━━━━━━━━━━━━━━━
ACT 1 — SETUP (~0-25% runtime) / Series Arc phase: INTRODUCTION
  - Opening image / status quo
  - Inciting incident (the event that breaks the status quo)
  - Plot Point 1 / first act break (protagonist commits to the goal — point
    of no return)

ACT 2A — RISING ACTION (~25-50%) / Series Arc phase: COMPLICATION
  - Escalating obstacles, first real confrontation with the antagonist force
  - Midpoint (a false victory or false defeat that raises stakes and often
    flips the protagonist's approach)

ACT 2B — DEEPENING CONFLICT (~50-75%) / Series Arc phase: CRISIS
  - Stakes escalate further, allies/resources are lost, the antagonist
    force gains ground
  - All-Is-Lost moment (the low point — the goal looks unreachable)

ACT 3 — RESOLUTION (~75-100%) / Series Arc phases: TURN → RESOLUTION
  - Plot Point 2 (the protagonist finds what they need — usually tied to
    their Character Arc change — to attempt the climax)
  - Climax (the Central Dramatic Question gets answered, directly)
  - Denouement (aftermath, new status quo, final image — should mirror or
    invert the opening image on purpose)

PLOT TWIST MAP: for every planned twist — where it's PLANTED (must read as
neutral/incidental the first time, never telegraphed), where the
MISDIRECTION sits (what the audience is led to believe instead), and where
it PAYS OFF (which beat above). Never write a reveal with no earlier plant.

VISUAL MOTIF REGISTRY: 1-2 recurring symbols/objects/colors/gestures tied to
the Controlling Idea, with a planned plant beat and payoff beat each.

BREATHER BEAT PLACEMENT: at least one deliberate low-intensity beat after
each act's local tension peak, before its next escalation — intensity is a
wave across the whole film, never a flat climb from beat 1.
```

State every structural choice explicitly — why this beat is a breather, why this twist lands here. This phase costs nothing (pure writing) and is the cheapest place to fix a structural problem; do not shortcut it to save time.

---

## PHASE 4 — SCENE-SEQUENCE OUTLINE

Convert the beat sheet into an actual scene list. A short film runs roughly 15-30 scenes; group them into sequences (a sequence = a run of scenes unified by one dramatic goal, the classic "8-sequence" structure scales down naturally for shorter runtimes — use as many sequences as the Phase 0 scope needs, not a forced 8).

```
━━━━━━━━━━━━━━━━━━━━
STEP 4 — SCENE LIST
━━━━━━━━━━━━━━━━━━━━
SEQUENCE 1 — [name / dramatic goal of this sequence]
  Scene 1: [Location, characters present, dramatic function (what changes),
  approx runtime]
  Scene 2: [...]

SEQUENCE 2 — [...]
  ...
```

Every scene must earn its place: what changes by its end that wasn't true at its start (information revealed, relationship shifted, decision made, stakes raised). Cut any scene that doesn't move the Central Dramatic Question or a Character Arc forward.

---

## PHASE 5 — FULL SCREENPLAY DRAFT

Write the actual screenplay, scene by scene, from the outline — industry format (INT./EXT. LOCATION – TIME, action lines, character names, dialogue), using the ~1-page-equals-1-minute rule to self-check runtime against the Phase 0 scope target.

Every line of dialogue must honor: the speaking character's VOICE lock (Phase 1), their current Objective/Obstacle in that scene, and the **no-on-the-nose rule** — characters pursue what they want or cover for it, they don't narrate the plot or their own feelings directly. Gut check per line: if it's the ONLY place a plot/emotion beat is conveyed, rewrite it to imply rather than state.

This screenplay is the real creative deliverable — read it once straight through, silently, before moving to shot breakdown. If it doesn't work as a script on the page, no amount of clip-level polish fixes it downstream.

---

## PHASE 6 — CONTINUITY LOCKS (before any generation prompt)

### 6a. Character Reference Images
Master Character Reference per major character (photoreal, neutral-lit, chest-up or waist-up, calm neutral expression, simple background — see `ai-drama-series-blueprint` Phase 2a for the exact image-prompt template, reused verbatim here). One character = one permanent visual identity across the entire film. Add REFERENCE B (three-quarter) and REFERENCE C (full-body) for the protagonist and antagonist at minimum.

### 6b. Location Reference Images
Location Compass per recurring location — 3-6 distinct vantage points of the same space (main angle, reverse angle, detail angle, and a wide "standing-point" angle for heavily-used spaces). Same discipline as the series blueprint's Phase 2b.

### 6c. Screen-Direction / 180° Axis Lock — per SCENE, and checked at every ACT BREAK
For every scene: the axis line, which side of it the camera stays on, each character's fixed screen side, and consistent gaze direction. **Additionally (movie-specific):** at every act-break/sequence transition, explicitly re-confirm the axis and each present character's last-known screen position from the previous time they appeared — a single continuous story makes an axis violation across a 20-scene gap far more noticeable than in a chopped-up episode series.

### 6d. Blocking Grammar / Proxemics
Distance = intimacy/threat, height/frame-position = power, foreground/background layering = subtext, 3+ character scenes get a triangle not a line. One `BLOCKING MEANING` line per scene.

### 6e. Canonical Description Anchors
One exact sentence per recurring character/location/prop the first time it appears in the screenplay; reuse verbatim in every later shot prompt, tagged `[SAME AS Scene N]`. Never let wording drift across 15-30+ scenes — this is the single biggest silent cause of visual drift over a long, continuous story.

---

## PHASE 7 — SOUND DESIGN PASS (whole-film arc, not per-episode)

- **Score arc across the full film**: where music builds, where it drops to silence (at least once, deliberately, at a major emotional beat), whether a musical theme is attached to the protagonist/antagonist/relationship and how it varies (major/minor, tempo) as the Character Arc changes.
- **Diegetic vs non-diegetic layering** per sequence.
- **Sonic motif** tied to the Visual Motif Registry (Phase 3), if used.

---

## PHASE 8 — SHOT/CLIP BREAKDOWN (per scene)

For each scene, break into clips (duration per clip matched to the target model's limits, typically 6-10s). Per clip:

```
━━━━━━━━━━━━━━━━━━━━
SCENE [N] / CLIP [N] — [purpose within the scene]
━━━━━━━━━━━━━━━━━━━━
DURATION: [~Xs]
CHARACTERS: [list]
REFERENCE IMAGES: [character + location refs used]
LOCATION: [name]
AXIS LOCK: [axis line + fixed screen sides + gaze directions]
BLOCKING MEANING: [what the physical arrangement communicates]
ACTION: [exact visual action]
OBJECTIVE/OBSTACLE: [per character present — what they want right now, what stops them]
EMOTION: [per character, derived from the above]
DIALOGUE: [actual line, or legitimately none if the scene calls for silence —
unlike the episodic series blueprint, a movie CAN have dialogue-free clips
when silence serves the moment; state the reason when omitting a line]
DELIVERY: [pace, tone, subtext under the words]
CAMERA: [shot type + movement, motivated by story/emotion]
COMPOSITION: [framing, placement, depth of field, focus — aspect ratio per
target platform]
LIGHTING: [description, continuous with the scene unless story-motivated change]
SOUND: [score presence/absence, diegetic elements, sonic motif]
CONTINUITY: [exact link to previous clip's/scene's ending state]
ENDING STATE: [feeds next clip's CONTINUITY]

📋 COPY TO [FLOW / SEEDANCE / KLING]:
[complete, self-contained, copy-paste-ready prompt + negative-prompt block —
same negative-prompt baseline as ai-drama-series-blueprint Phase 4]
```

Note the one deliberate departure from the series blueprint: dialogue is not force-mandatory in every single clip here, because a closed dramatic film legitimately uses silence (a held reaction shot, a wordless act break) — the series blueprint's "no NONE" rule exists to keep a muted short-form viewer oriented across many separate episodes, which matters less inside one continuous film with real scene context.

---

## PHASE 9 — QUALITY GATE

```
STRUCTURE-LEVEL
[ ] Logline and Controlling Idea are stated and every scene traces back to them
[ ] Central Dramatic Question is explicitly answered by the climax
[ ] All 3 acts present with real percentage-appropriate weight (not a rushed Act 3)
[ ] Every planted twist has a payoff; no orphaned reveals
[ ] Visual motifs actually recur on screen at their planned beats
[ ] Protagonist's Character Arc start state and end state are both dramatized on screen, not just stated
[ ] Antagonist has their own want and internal justification, not generic villainy
[ ] Intensity follows a wave (breather beats present), not a flat climb or flat plateau
[ ] Opening image and final image relate on purpose (mirror or invert)

SCENE/SCREENPLAY-LEVEL
[ ] Every scene changes something; none are filler
[ ] No line of dialogue is the ONLY carrier of its plot/emotion beat
[ ] Each character's dialogue reads distinct with names removed
[ ] Screenplay page count roughly matches the Phase 0 scope's target runtime

SHOT-LEVEL (per ai-drama-series-blueprint discipline, applied per scene)
[ ] Character identity matches master reference throughout
[ ] Location matches its Location Bible entry
[ ] Axis Lock respected within scenes AND re-confirmed across act breaks
[ ] Blocking Meaning stated, not just geography
[ ] Props consistent in appearance/position/condition/ownership
[ ] Lighting/time-of-day consistent unless story-motivated
[ ] SOUND line present per clip; at least one deliberate silence in the film
[ ] Every clip prompt is self-contained and copy-paste ready
[ ] No unmotivated visual changes anywhere
```

---

## PHASE 10 — OUTPUT ORDER

```
A. SCOPE DECISION (Phase 0)
B. LOGLINE + CONTROLLING IDEA (Phase 0.5)
C. CHARACTER GENERATION + ARCS + CENTRAL DRAMATIC QUESTION (Phase 1)
D. LOCATION BIBLE + WORLD BIBLE (Phase 2)
E. BEAT SHEET (Phase 3 — full act structure, twist map, motif registry, breather placement)
F. SCENE-SEQUENCE OUTLINE (Phase 4)
G. FULL SCREENPLAY (Phase 5)
H. CHARACTER REFERENCE IMAGE PROMPTS (Phase 6a)
I. LOCATION REFERENCE IMAGE PROMPTS (Phase 6b)
J. SCENE 1 shot/clip breakdown — COPY TO [target model] (Phase 8)
K. SCENE 2 — ...
... through every scene in the outline
```

For a feature-scope hybrid (Phase 0 HYBRID lane): fully break down only the dramatically critical scenes flagged in Phase 0; note connective scenes as "montage/time-lapse treatment, not individually shot-broken" with a one-line description each.

---

## CORE RULE

A series survives by never resolving. A movie survives by resolving completely and on purpose. Every phase above exists to make that resolution earned — the logline states what's being resolved, the beat sheet paces the resolution, the character arc makes it personal, the twist map makes it surprising-but-fair, and the continuity locks make sure the audience never gets pulled out of the story by a face, a room, or a screen side that silently changed.

Technical consistency keeps the film from looking *broken*. Structure (logline → beat sheet → arc → screenplay) is what makes it a *movie* instead of a long series of consistent-looking clips.

Pipeline: **SCOPE → LOGLINE → CHARACTERS+ARCS+WORLD → BEAT SHEET → SCENE OUTLINE → SCREENPLAY → REFERENCE IMAGES → [per scene: AXIS+BLOCKING LOCK → SHOT BREAKDOWN w/ OBJECTIVE·OBSTACLE·DELIVERY·SOUND → PROMPTS → GENERATE → QA GATE → REGENERATE IF NEEDED] → EDIT → PUBLISH**
