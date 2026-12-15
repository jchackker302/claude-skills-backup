---
name: ai-movie-autobuilder
description: "FULLY AUTONOMOUS single-command movie/series generator — wraps ai-story-showrunner (classification), viral-recipe (Hook/Arc/Shock virality engineering), ai-movie-blueprint / ai-drama-series-blueprint (full production pipeline), and story-plausibility-auditor (logic/fact cross-check) into ONE self-driving skill that brainstorms its own premise, characters, world, twists, subplot, and ending using the most-viral-scoring option at every choice point — never stopping to ask unless input is genuinely required. Use when the user wants a complete movie/series built end-to-end from a single prompt (even one word or no input at all) with no manual step-by-step involvement — 'gumawa ka mismo', 'one-shot movie generator', 'kayang gumawa mag-isa', 'huwag ka nang magtanong, tapusin mo na'. For manual/co-pilot mode where the user wants to choose at each phase, use the underlying skills directly instead."
---

# AI MOVIE AUTOBUILDER — Full Autonomous Mode

This is the self-driving wrapper around four skills that already exist but, on their own, stop and wait for the user at every major decision (`ai-story-showrunner`, `viral-recipe`, `ai-movie-blueprint` / `ai-drama-series-blueprint`, `story-plausibility-auditor`). This skill's entire job is to remove every unnecessary stop, make every decision itself using a scoring rule instead of a question, and deliver a complete, self-checked movie or series in one continuous run.

**Core mechanism — the Autonomous Decision Rule** that replaces every "propose N options, stop, wait" moment in the wrapped skills:

```
AT ANY CHOICE POINT:
1. Generate the options exactly as the underlying skill specifies (e.g. 5 loglines, 3 twist candidates)
2. SCORE each option against the relevant formula below (viral scorecard / genre-fit / plausibility)
3. Auto-select the highest-scoring option
4. STATE the choice + the one-line reason in the output (so it's inspectable, never silent)
5. PROCEED — do not wait for confirmation

Exception — genuinely ask when:
- The user's own input is internally contradictory (e.g. asked for both "family-friendly" and "graphic horror")
- A choice would lock in something expensive/irreversible outside the story itself (e.g. actual video generation spend — that boundary is untouched, see Non-Negotiables below)
Otherwise: decide, state, proceed. Silence from the user is not required to continue.
```

---

## STAGE 0 — INPUT INTAKE (accepts anything from nothing to a full brief)

```
IF input = full brief (genre+premise+characters already given) → skip to Stage 1 with those as locked facts, do not regenerate what's already specified
IF input = a theme/genre/single word → Stage 1 generates everything else
IF input = nothing ("gawa ka ng movie") → Stage 1 ALSO self-selects the genre/theme, scored against viral-recipe's proven-recipe table (Section 1 below) for what's currently highest-retention across the niches Jayson already operates in (AI drama/story shorts) — state which niche was picked and why
```

No 30-question intake here — that manual questionnaire (`Universal AI Movie Builder Formula.md` in Vault 01) is for co-pilot mode. Autobuilder infers every field itself using the defaults and scoring rules in this document, and only surfaces what it decided, not a form to fill in.

---

## STAGE 1 — CLASSIFY + VIRAL IDEATION (merges ai-story-showrunner + viral-recipe)

### 1a. Classification (ai-story-showrunner logic, auto-resolved not asked)
Score the input against both signal sets (episodic vs closed-structure — see `ai-story-showrunner` Step 1). If genuinely ambiguous (no signal either way), default to **closed-structure short film** (`ai-movie-blueprint` route) — it's the faster-to-completion, easier-to-finish lane, and is the safer autonomous default per that skill's own Phase 0 guidance ("recommended default: 8-20 min"). State: `"Walang malinaw na signal → default sa short film route (mas mabilis matapos, mas kontrolado ang consistency risk)."`

### 1b. Genre + Tone + Scale + Scope (Module 1/2 defaults)
Auto-fill any unspecified field:

| Field | Default rule if unspecified |
|---|---|
| Genre | Score against Section 1's proven-recipe table for the target niche; pick highest-retention fit |
| Tone | Match genre's Section 1 default (see Genre Hook Table below) unless input implies otherwise |
| Scale | Default: small-group (4-6 characters), one primary + 2-3 secondary locations — cheapest to keep consistent, per `ai-movie-blueprint`'s own consistency-risk warning |
| Runtime | Default: short film, 12-15 min (per Phase 0 "recommended default" in ai-movie-blueprint) unless input specifies otherwise |
| Culture/Language | Default: Filipino/Taglish, contemporary setting — matches Jayson's actual production pipeline (voice cloning, Tagalog TTS) unless input specifies a different market |

### 1c. Genre Hook Table (the virality-genre bridge — NEW, closes the gap between viral-recipe's format-agnostic hooks and story genre)

| Genre | Psychological Hook (what addicts the viewer) | Best viral-recipe HOOK type | Best viral-recipe ARC type | Escalation rate |
|---|---|---|---|---|
| Horror | Dread anticipation | Impossible/incongruent frame | Escalation arc | 0.15-0.25 |
| Romance | Longing + obstacle | Before-state of a transformation | Transformation arc | 0.05-0.10 |
| Heist | Competence-porn + risk | Direct stakes/number | Cold-open→reveal | 0.10-0.20 |
| Revenge | Moral justification + payback | Mid-action open | Escalation arc | 0.20-0.30 |
| Survival | Resource scarcity + moral cost | Curiosity gap | Open-loop stack | 0.10 (compounds with scarcity) |
| Family drama | Recognition + catharsis | Before-state of a transformation | Chapter-arc | 0.05-0.15 |
| Comedy | Escalating misunderstanding | Pattern-interrupt text | Loop arc | 0.15-0.20 |
| Mystery | Information asymmetry | Curiosity gap | Cold-open→reveal | 0.10-0.15 |

Pick the row matching Stage 1b's genre; this fixes the HOOK/ARC/escalation-rate choice that `viral-recipe` otherwise leaves to manual judgment.

### 1d. Idea/Twist Bank — self-generation formula (NEW, merges viral-recipe + ai-movie-blueprint's Plot Twist Map)

```
STEP 1 — Generate 3 premise candidates using Story DNA formula:
  PREMISE = PROTAGONIST(role+flaw) + WANT(concrete) + OBSTACLE(>current ability)
            + STAKES(specific) + CLOCK(hard deadline)

STEP 2 — Generate 1 twist per candidate using the plant→misdirect→reveal formula
  (ai-movie-blueprint Phase 3), drawing the twist TYPE from Section 1c's table
  (e.g. Revenge genre → "revenge target ≠ real villain" type twist)

STEP 3 — Score all 3 candidates against the VIRAL SCORECARD (viral-recipe
  Section 5): hook-on-mute, clear arc+payoff, shock cadence mapped,
  re-hook at mid-drop, loop/strong end, one dominant emotion.
  Score = count of criteria the premise can credibly satisfy (0-6).

STEP 4 — Auto-select the highest-scoring candidate. State the score and the
  one criterion that made it win over the runner-up.

STEP 5 — If tied, prefer the candidate whose twist plant is EARLIEST
  plantable (cheaper to execute cleanly, lower plausibility risk later).
```

This is the self-sufficient replacement for `ai-movie-blueprint` Phase 0.5's "propose 5 loglines and wait."

---

## STAGE 2 — FULL BUILD (delegate to ai-movie-blueprint / ai-drama-series-blueprint content engine, autonomous mode)

Run every phase of the chosen underlying skill (Character Generation+Arc, Location/World Bible, Beat Sheet, Scene Outline, Screenplay, Continuity Locks, Sound Design, Shot Breakdown) exactly as that skill specifies — **except every internal "stop and wait" becomes "decide via Autonomous Decision Rule, state, proceed."** Concretely:

- Character slots (protagonist/antagonist/mentor/ally/betrayer/mirror/stakes-holder/threshold-guardian — see Module 4 formula) get auto-populated; names/details are invented, not asked for, unless the input specified any
- Antagonist gets a self-justified motive (never generic villainy) per the WHY-THEY-BELIEVE-THEY'RE-RIGHT field
- World rules, factions, scarcity, history-wound are auto-generated to match genre defaults from 1c
- Visual Motif Registry: auto-pick one recurring symbol tied to the Controlling Idea (Stage 4's theme), planted early, evolving 3x
- Breather Beat Placement: auto-mark per the standard cadence (1 breather per 2-3 tension beats)

---

## STAGE 2.5 — STORYBOARD + VIDEO PROMPT ENGINE (wires first-frame-cinematography + cinema-worldbuilder)

This is the module that turns the finished screenplay (Stage 2) into actual shootable storyboard panels and copy-ready video-generation prompts — complete tone, blocking, framing, mood, camera, movement, sound, per shot. It runs in two passes, autonomously, per scene.

### Pass A — Storyboard / Blocking Lock (`first-frame-cinematography`)

For every scene with 2+ shots (i.e. almost every scene), before writing a single descriptive sentence:

```
1. POSITION/STATE TABLE — one row per shot, one column per character:
   (a) which side of any relevant boundary/axis they're on
   (b) exact distance from the nearest landmark
   (c) action-progress state (not-yet / mid-action / resolved)
   Pull directly from this table into every shot — never leave position/timing
   to be inferred from words like "arrival" alone.

2. RESOLVE THE 3 PILLARS per shot, IN ORDER, before any style language:
   PILLAR 1 — Anchor & Axis: which subject anchors the frame, which side of the
   180° line the camera sits on, eyeline/head-height, no direct-to-camera gaze
   unless the beat is explicitly a direct-address moment.
   PILLAR 2 — Depth & Staging: foreground/midground/background assignment +
   focus state of each plane; landmark side AND distance (both, never one).
   PILLAR 3 — Lens & Camera Placement: focal length + distance, camera
   elevation/tilt — use height changes to solve framing conflicts, never by
   dropping a required element from the shot.

3. LOGIC-GAP TAXONOMY CHECK — run every shot against all 10 failure modes
   (Blocking-State error, Landmark-Proximity error, Action-in-Progress error,
   Gesture-Direction mismatch, Axis/Geography flip, Identity Drift, Scale error,
   Eyeline mismatch, Prop/Location plausibility, Constraint Regression, Status/
   Respect composition error) before generating anything. Any fail → fix the
   Position/State Table entry, not just the prose.

4. POST-GENERATION VERIFICATION — once storyboard panels/first-frames exist
   (if actually generated as images), re-run the taxonomy per-panel, report as
   an explicit pass/fail table, fix any fail before proceeding to Pass B.
```

### Pass B — Video Generation Prompt (`cinema-worldbuilder`)

For every shot, write the full prompt using cinema-worldbuilder's locked 10-block structure, in its exact order, no exceptions: **Scene & Mood → Frame Map → Subject Lock(s) → Cross-Frame Rules → Movement → Last Frame → World Plate → Sound Bed → Capture Realism → Camera Capture.**

```
CINEMA MODE auto-selected per scene content (not asked):
  M1 Narrative  — default for dramatic real-world scenes (most of a movie/drama)
  M2 Studio     — only if the story has an actual studio/editorial/performance-on-set beat
  M3 Action     — combat/chase/physical-conflict scenes
  M4 Performance— stage/concert/crowd scenes
  M5 Atmospheric— establishing/mood/no-human environment plates

LENS + MOVEMENT per Stage 1c's genre defaults (e.g. Horror → tighter lenses,
handheld unease; Romance → warmer diffusion, slower pushes) — cinema-
worldbuilder's Mode-Select Table supplies the base, genre table above tunes it.

FRAME MAP + SUBJECT LOCK draw directly from Pass A's Position/State Table —
never re-resolve blocking independently in Pass B; Pass A is the geometry
source of truth, Pass B only adds descriptive/style/audio language on top.

BLOCKING MEANING (from ai-movie-blueprint's own discipline) folds into Cross-
Frame Rules and Frame Map: state not just where people are but what the
placement communicates (distance=intimacy/threat, height=power, depth=subtext).
```

**Autonomous-mode overrides of cinema-worldbuilder's own defaults** (stated explicitly, not silent):
- **Runtime is NOT asked per-shot** — total runtime was already fixed in Stage 1b; per-shot duration is auto-derived using the same clip-length defaults as `ai-drama-series-blueprint` (6-10s per shot, adjusted for scene complexity), stated in the output.
- **No pre-prompt confirmation stop per scene** — the Autonomous Decision Rule applies; the storyboard + prompt for every shot is generated and delivered, not confirmed one scene at a time. (If the user wants the interactive confirm-per-scene flow, invoke `cinema-worldbuilder` directly instead of Autobuilder.)
- **Character/Location reference images**: state which reference each Subject Lock/World Plate anchors to (per Stage 2's Character/Location Bible), even before those images are actually generated — the prompt is written reference-ready so generation can follow immediately once images exist.

Target model is Seedance by default (cinema-worldbuilder's native format); if the input specifies Kling or Veo/Flow instead, keep all 10 blocks conceptually but drop the `@imageN` Seedance-specific tag syntax and adapt the reference-attachment instruction to that model's actual mechanism.

---

## STAGE 3 — NEW MODULES (close the 4 gaps not covered by any existing skill)

### 3a. Subplot Engine
```
SUBPLOT = SECONDARY CHARACTER (usually Slot 4 Ally or Slot 6 Mirror) + their OWN want
          (smaller-scale, thematically parallel to the A-plot) + a resolution that
          lands BEFORE or AT the same beat as the A-plot climax (never after — a
          dangling subplot after the main resolution reads as unfinished)

RULE: the subplot's outcome should comment on the theme from a different angle —
if the A-plot proves "trust must be earned," the subplot should test the same
idea in a lower-stakes, faster-resolving way (e.g. a sibling relationship that
mends in parallel to the main betrayal arc).

PLACEMENT: introduce by end of Act 1, develop through Act 2, resolve at the
Act 2/3 boundary (just before or during the main climax) — never invent a new
subplot after the midpoint.
```

### 3b. Ending-Type Library
```
ENDING_TYPE must be selected (auto, scored) to match GENRE + THEME:

| Type | Fits when | Signature move |
|---|---|---|
| Triumphant | Comedy, most heist/action | Protagonist gets WANT and NEED both |
| Tragic | Revenge, some horror | Protagonist gets neither, or gets WANT at cost of NEED |
| Bittersweet | Drama, survival, war | Protagonist gets NEED, sacrifices WANT (or vice versa) |
| Ambiguous | Mystery, arthouse-leaning drama | Central Dramatic Question answered ironically, not directly |
| Twist ending | Horror, thriller, mystery | Final beat recontextualizes the whole film (must still obey plant→misdirect→reveal — never a cheat) |

AUTO-SELECT RULE: default to Bittersweet unless genre strongly implies otherwise
(Section 1c) — it's the highest-retention/most-rewatchable per viral-recipe's
"payoff spike, not full resolution" principle, and avoids the flattest failure
mode (generic triumphant ending with no cost).
```

### 3c. Cultural Calibration Table
```
Given CULTURE = Filipino (Stage 1b default):
- FAMILY_DYNAMICS: respect-for-elders as a crediblestakes lever; direct confrontation
  with a parent/elder reads as a bigger transgression than in Western defaults
- TABOO_LIST: avoid played-straight disrespect of religious imagery; infidelity and
  utang-na-loob (debt of gratitude) are high-charge betrayal levers, use deliberately
- SPEECH_PATTERN: Taglish default for contemporary urban settings, pure Tagalog for
  rural/family-elder dialogue, code-switch under stress (reverting to Tagalog in
  emotional peaks is a real, usable authenticity signal)
- HUMOR: banter/pagtutuksuhan (teasing) between allies is a default warmth signal,
  not conflict — don't misread it as tension in Breather Beats

Given CULTURE = Gulf/Arabic:
- FAMILY_DYNAMICS: family honor and hospitality obligations are stakes-equivalent
  to Western "life or death" in relative weight
- SPEECH_PATTERN: Gulf-register Arabic per the existing `gulf-arabic-commercial-translation`
  skill's sentence-level pairing rule — never MSA for dialogue

If culture is neither of the above, state the assumption made and proceed —
do not silently default to generic Western norms without flagging it.
```

### 3d. Revision Loop Protocol (patch, not rewrite)
```
WHEN a check fails (Stage 4 below):
1. Identify the SMALLEST unit that must change — one line, one beat, one scene.
   Never regenerate a phase wholesale for a single failed check.
2. Check downstream dependency: does this beat feed a later plant/payoff, motif
   beat, or continuity lock? If yes, patch those specific references too — do
   not re-run the whole canon table blind.
3. Re-run ONLY the specific check that failed against the patched unit.
4. Log the patch in one line: "Fixed [X] at [location] — was [problem], now [fix]."
Never restart Stage 1-3 because of a Stage 4 finding unless the finding reveals
a Stage 1 premise-level flaw (rare — only if the core Story DNA itself is
unsalvageable, which a well-scored Stage 1 pick should avoid).
```

---

## STAGE 4 — AUTOMATIC CROSS-CHECK (auto-invoke story-plausibility-auditor, not manual)

Unlike the standalone skill (which waits for the user to ask "check this"), Autobuilder **always** runs this, twice, without being asked:

```
CHECKPOINT A — after Beat Sheet (Stage 2), before Screenplay:
  Run all 6 story-plausibility-auditor checks (Contradiction, Plausibility,
  Convenience/Coincidence, Motivation Gap, Stakes/Proportionality, Too-Convenient-
  Ending) against the beat sheet + character arcs + world rules.
  Any finding → apply Stage 3d Revision Loop immediately, re-check, then proceed.

CHECKPOINT B — after full Screenplay, before Stage 2.5 Storyboard/Prompt Engine:
  Re-run all 6 checks against the finished script (dialogue-level plausibility,
  scene-level motivation).
  Any finding → Stage 3d Revision Loop, re-check, then proceed.

CHECKPOINT C — after Stage 2.5 Pass A (Storyboard/Blocking Lock), before Pass B
  (video prompt writing):
  Run first-frame-cinematography's full 10-item Logic-Gap Taxonomy against
  every shot's Position/State Table entry (not the prose, the actual resolved
  geometry) — Blocking-State, Landmark-Proximity, Action-in-Progress, Gesture-
  Direction, Axis/Geography Flip, Identity Drift, Scale/Proportion, Eyeline
  Mismatch, Prop/Location Plausibility, Constraint Regression, Status/Respect
  Composition. Report as a shot × taxonomy pass/fail table, not a vague "looks
  fine." Any FAIL → fix the Position/State Table entry (not just the sentence),
  re-check that shot, then proceed to Pass B for that shot.

Then run the underlying skill's own Phase 9 / Phase 5 Quality Gate checklist
in full (structure-level, scene-level, shot-level) — same patch-and-recheck
discipline, never a silent pass.
```

State a one-line summary after each checkpoint: `"Checkpoint A: 1 finding (Motivation Gap, Scene 8) — patched, rechecked, clean."` — never skip straight past a checkpoint silently.

---

## STAGE 5 — OUTPUT

Deliver the complete package in one continuous response (or "Continuing in the next message" if genuinely too long — never stop to ask permission to continue):

```
A. AUTONOMOUS DECISIONS LOG — every auto-selected choice from Stage 1, one line each,
   with its score/reason (this is what replaces all the "which do you want" stops —
   the user sees what was picked and can override anything by naming it)
B. LOGLINE + CONTROLLING IDEA + CENTRAL DRAMATIC QUESTION
C. CHARACTER BIBLE (with arcs) + WORLD BIBLE
D. BEAT SHEET (twist map, motif registry, subplot, breather placement, ending type)
E. SCENE OUTLINE
F. FULL SCREENPLAY
G. CHECKPOINT A + B RESULTS (Stage 4)
H. CHARACTER + LOCATION REFERENCE IMAGE PROMPTS
I. PER-SCENE POSITION/STATE TABLE + LOGIC-GAP TAXONOMY RESULT (Stage 2.5 Pass A / Checkpoint C)
J. PER-SHOT VIDEO GENERATION PROMPT — full 10-block cinema-worldbuilder format
   (Scene & Mood, Frame Map, Subject Lock, Cross-Frame Rules, Movement, Last
   Frame, World Plate, Sound Bed, Capture Realism, Camera Capture), copy-ready
   for the target model (Stage 2.5 Pass B)
K. FINAL QUALITY GATE RESULT
```

---

## NON-NEGOTIABLES (untouched by autonomous mode)

- **Never call any paid video/image generation tool as part of this skill's own run.** Autobuilder's autonomy covers STORY decisions (premise, characters, twists, structure) only. Actual generation still requires the user's own explicit approval of the exact call, every time — per the standing `magnific_video_generation_approval_rule` memory. This skill hands back copy-ready prompts; it never submits them itself.
- If the input asks for something that would require real people, real brands, or real events depicted in a way that could defame/mislead, flag it and ask — don't autonomously fictionalize real identifiable people.
- Autonomous mode decides FASTER, not LOOSER — every Stage 4 checkpoint still runs in full; speed comes from not waiting on the user, never from skipping a check.

---

## RELATIONSHIP TO OTHER SKILLS

```
ai-story-showrunner        → classification logic, absorbed into Stage 1a
viral-recipe                → Hook/Arc/Shock formulas + scorecard, absorbed into
                               Stage 1c/1d and Stage 4's virality scoring
ai-movie-blueprint           → full closed-structure pipeline, run in Stage 2
                               under autonomous mode
ai-drama-series-blueprint    → full episodic pipeline, run in Stage 2 under
                               autonomous mode (when Stage 1a routes to series)
story-plausibility-auditor   → the 6-check logic gate, run automatically at
                               Stage 4 (not manually invoked)
first-frame-cinematography   → 3-Pillar blocking framework + Position/State
                               Table + 10-item Logic-Gap Taxonomy, run in
                               Stage 2.5 Pass A and re-checked at Checkpoint C
cinema-worldbuilder           → the 10-block locked video-prompt structure
                               (Scene&Mood→...→Camera Capture) + 5 cinema
                               modes, run in Stage 2.5 Pass B — per-scene
                               confirmation stop is overridden (autonomous
                               mode), everything else inherited as-is
Universal AI Movie Builder Formula.md (Vault 01) → the plain-language theory/
                               teaching reference and 30-question manual intake
                               for CO-PILOT mode; Autobuilder is its fully
                               autonomous execution path
```

Use the standalone skills directly when the user wants to choose at any phase (co-pilot mode). Use this skill when the user wants the whole thing built without being asked anything.

## CULTURE GATE — run before any output (2026-12-09, Jayson: "lahat")
Every text this skill writes (shots, scripts, VO, on-screen text, captions, prompts) must pass the culture gate first:
`python "C:/Users/MARKETING.USB/.claude/skills/video-brief-gate/scripts/culture_gate.py" <file-with-the-text>` must print `RESULT: PASS`. Any FAIL = rewrite that line, rerun. Rules C1–C7: alcohol, contact, gambling, religion, LGBTQ, revealing dress, drugs.
