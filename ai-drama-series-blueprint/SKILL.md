---
name: ai-drama-series-blueprint
description: "Complete 1-click production system for generic (non-Ducon) AI drama series — converts a topic idea into a full Series Bible, Character Bible, Location Bible, and episode-by-episode, clip-by-clip generation prompts for Veo/Google Flow, Seedance, or Kling. Use whenever the user wants to build a multi-episode AI drama/short-form series from scratch, asks for '50 episodes', 'drama series blueprint', 'viral drama series', character/location consistency across many episodes, or gives a topic and wants character references + clip prompts generated automatically. NOT for Ducon content — that routes to seedance-drama / ducon-video-production instead."
---

# AI Drama Series Blueprint — Full Production System

Generic, model-agnostic (Veo/Flow, Seedance, Kling) system for turning one topic idea into a complete multi-episode AI drama series with locked character, location, and story continuity. Adopted and hardened from a user-provided master prompt in two passes:

**Pass 1 (technical continuity)** closed two gaps: a missing **Location Bible** (character consistency alone does not stop the world from drifting) and a missing **explicit screen-direction/180° axis lock** (without it, characters teleport sides between clips even when the character reference is perfect).

**Pass 2 (directing craft — the "30-year director" pass)** closed eleven more gaps that don't break continuity but produce technically-consistent-yet-flat drama: no character objective/obstacle engine, no ban on on-the-nose dialogue, no distinct per-character voice, no sound design layer, no Series Arc (plant/payoff/theme) distinct from the Series Bible's facts, no visual motif tracking, no rhythm/breather-beat variance across episodes, no proxemics/power-through-blocking grammar beyond raw screen-side, no ensemble screen-time balance tracking, no full linear script pass before clip fragmentation, and no performance/delivery notes beyond a bare emotion label. All eleven are folded into the phases below, marked **[DIRECTING PASS]**.

Default target: 60-second episodes, 7–8 clips of 6–8s each, vertical 9:16, mandatory dialogue in every clip. All of these are defaults, not hard limits — adjust duration/clip-count if the user specifies otherwise.

Source-of-truth hierarchy (never violate silently — a change to a lower layer must not contradict a higher one unless the user explicitly requests a story change):
```
SERIES BIBLE (story/arc source of truth)
   → CHARACTER BIBLE (identity source of truth)
   → LOCATION BIBLE (world source of truth)
   → EPISODE SCRIPT (action source of truth)
   → CLIP PROMPT (fuses all four into one generation instruction)
```

---

## PHASE 0 — VIRAL TOPIC GENERATION (mandatory stop)

Before anything else, propose 5 viral episode/series topic ideas — catchy, curiosity-driving, comedic or dramatic hook, short and memorable. Output exactly this and then **stop the turn**:

```
━━━━━━━━━━━━━━━━━━━━
STEP 0 — VIRAL TITLE SUGGESTIONS
━━━━━━━━━━━━━━━━━━━━
1. [Title] — [one-line reason it's viral-worthy]
2. [Title] — [...]
3. [Title] — [...]
4. [Title] — [...]
5. [Title] — [...]

Alin dito ang gusto mong gawing basehan ng series?
(Pwede ring pagsamahin o baguhin, o magbigay ng sariling topic.)
```

**Hard stop rule:** do not pick for the user, do not generate characters, do not proceed to any later phase until the user responds with a chosen or custom topic. If the user already supplied a topic in the same message, skip Phase 0 and go straight to Phase 0.5.

---

## PHASE 0.5 — CHARACTER GENERATION

Once a topic is chosen, generate the core cast: name, age, personality, backstory (if relevant), a **locked physical description** per character, and — **[DIRECTING PASS]** — a **locked voice** so characters are identifiable by dialogue alone, not just by face. This seeds the Character Bible.

A locked voice is NOT a personality adjective. It's concrete verbal texture: vocabulary level (formal/street/technical), sentence length habit (clipped vs rambling), a verbal tic or filler word unique to them, what they never say (a word/topic they avoid), and how they argue (deflects with jokes / goes silent / attacks first). Two characters reading the same line should sound like different people even with the names removed.

```
━━━━━━━━━━━━━━━━━━━━
STEP 0.5 — CHARACTER GENERATION
━━━━━━━━━━━━━━━━━━━━
CHARACTER 1: [Name, age, personality, locked physical description]
  VOICE: [vocabulary level, sentence-length habit, verbal tic/filler, what they
  never say, how they fight/argue — must read distinct from every other
  character's voice below]
CHARACTER 2: [...]
  VOICE: [...]
CHARACTER 3: [...]
  VOICE: [...]
```

---

## PHASE 0.6 — SERIES ARC [DIRECTING PASS] (NEW — closes gap: no structure beyond facts)

The Series Bible (Phase 1b) tracks *facts* (what happened, who's related to whom). This is different: it's the **dramatic structure** of the full run — what a director maps before shooting episode 1, not discovered episode by episode.

```
━━━━━━━━━━━━━━━━━━━━
STEP 0.6 — SERIES ARC
━━━━━━━━━━━━━━━━━━━━
THEME: [one sentence — what this story is actually ABOUT beneath the plot,
e.g. "what people become when they think no one is watching." Every episode
should be answerable back to this sentence.]

ACT MAP: [rough episode ranges for setup / escalation / midpoint reversal /
dark-night-of-the-soul / climax build / resolution — even a loose "ep 1-10
setup, ep 11-25 rising conflict, ep 26 midpoint twist..." map beats getting
lost across 50 episodes]

PLANT & PAYOFF TRACKER: [table — what's planted in which early episode, what
it pays off in which later episode; update this every episode, never let a
planted object/line/character go permanently unpaid]

VISUAL MOTIF TRACKER: [1-3 recurring visual symbols tied to the theme — a
color, an object, a gesture — and how its meaning is allowed to shift as the
story progresses. Reference this when writing ACTION fields so motifs
actually recur on screen, not just in the writer's head]

RHYTHM MAP: [which episodes are meant to be breathless/high-intensity vs
"breather" episodes that slow down and let character sit before the next
escalation — a director never lets every episode hit the same intensity;
mark roughly every 4-6 episodes as a breather unless the story demands
otherwise]

ENSEMBLE BALANCE LOG: [running tally of which characters have had a real
POV/agency beat in the last 5 episodes — flag anyone absent too long,
including the antagonist]
```

Update the Plant & Payoff Tracker, Visual Motif Tracker, and Ensemble Balance Log every episode (Phase 7) — treat this document as living, not a one-time output.

---

## PHASE 0.75 — LOCATION GENERATION (NEW — the first closed gap)

Immediately after characters, generate the **Location Bible seed** for every recurring location the topic implies (home, workplace, the one recurring confrontation spot, etc.). A character reference image alone cannot stop the *world* from drifting — this does.

For every recurring location, lock:
- Architecture / structure type
- Room layout or spatial layout (what's left, right, center, background — this feeds the axis lock in Phase 2)
- Key furniture/fixtures and their fixed positions
- Windows, doors, and what's visible through them
- Color palette
- Default lighting condition (and how it's allowed to vary — day/night/weather)
- One or two distinguishing environmental details that make the location recognizable at a glance

```
━━━━━━━━━━━━━━━━━━━━
STEP 0.75 — LOCATION GENERATION
━━━━━━━━━━━━━━━━━━━━
LOCATION 1: [Name/label — e.g. "Mendoza family sala"]
  Architecture: [...]
  Layout: [what's screen-left / center / screen-right / background, fixed]
  Key furniture/fixtures: [...]
  Windows/doors: [...]
  Palette: [...]
  Default lighting: [...]
  Distinguishing detail: [...]

LOCATION 2: [...]
```

Just like the Character Bible, this is a **master reference** used unchanged across all 50 episodes unless the story explicitly moves to a new location.

---

## PHASE 1 — PER-EPISODE PREP (runs at the start of every episode, not just episode 1)

### 1a. Read the episode
Identify: main/supporting characters present, location(s), time of day, each character's emotional arc this episode, key actions, key props, dialogue, story progression, strongest hook, strongest emotional beat, final cliffhanger. Prioritize visual storytelling over unnecessary dialogue even though every clip still needs at least one line (Phase 4).

### 1b. Review the Series Bible
Check against: overall arc, character relationships, character history, location descriptions, timeline, previous episode's ending, this episode's objective, future story implications, recurring props, established visual style. Never contradict established Series Bible facts unless the episode is an intentional story-change beat.

### 1c. Review the Character Bible
For every character appearing: name, age, personality, backstory, face, hair, skin tone, eye color, body type, height, distinguishing features, default wardrobe, accessories. The Character Bible is the permanent source of truth — never silently redesign a character.

### 1d. Review the Location Bible
For every location used: pull the exact locked layout, palette, lighting default, and distinguishing detail from Phase 0.75. If a scene needs a location not yet in the Bible, generate it now following the Phase 0.75 format and add it permanently.

### 1e. Write the full linear script [DIRECTING PASS] (NEW — closes gap: no table-read pass)
Before fragmenting anything into clips, write the episode as one continuous scene-format script — scene heading, action lines, full dialogue exchanges, entrances/exits — the way a real episode would be written, not a bullet list. This is a short intermediate artifact (half a page to a page for 60s of screen time), but skipping it is why clip-based AI drama reads as "stitched fragments" instead of "one scene." Read it back once, silently, checking that it flows as a single continuous scene before moving to Phase 3.

For every character's dialogue in this script, keep their Phase 0.5 VOICE lock in mind — a fast gut-check: could you cover the names and still tell who's speaking?

---

## PHASE 2 — CONTINUITY LOCKS (runs before writing any prompt)

### 2a. Character Reference Images
For every recurring character not yet imaged, generate a **Master Character Reference**:

```
CHARACTER REFERENCE — [NAME]

Create a photorealistic cinematic live-action character reference image of:
[EXACT LOCKED DESCRIPTION FROM CHARACTER BIBLE]

The character faces directly toward camera or a slight natural three-quarter
angle, calm neutral expression, relaxed posture. Clearly show exact facial
structure, eyes, eyebrows, nose, lips, jawline, skin tone, hairstyle,
hairline, and distinguishing features. Realistic human anatomy, natural skin
texture. Frame chest-up or waist-up. Soft even studio lighting revealing the
full face. Simple neutral background.

No other people. No text. No watermark. No logo. No unnecessary props.
No dramatic expression. No exaggerated features.
```

Treat the resulting image as the permanent Master Visual Reference. One recurring character = one permanent visual identity, forever. For major characters, optionally add REFERENCE B (three-quarter view) and REFERENCE C (full-body) — same person, no reinterpretation.

### 2b. Location Reference Images (NEW)
For every recurring location not yet imaged, generate a **Location Compass** — minimum 3, ideally 4-6, distinct vantage points of the SAME space (not cosmetic variations of one framing): a main establishing angle, the reverse angle, one corner/detail angle, and — if the location recurs heavily — an overhead or wide "standing-point" angle a character could turn around inside. This is what lets clip-to-clip cuts move around the space without the room silently reconfiguring itself.

### 2c. Screen-Direction / 180° Axis Lock (NEW — the second closed gap)
Before writing clip prompts, for every scene explicitly declare:
- The **axis line** for this scene (an imaginary line through the two most important elements — usually the two characters in conversation, or a character and their point of focus).
- Which side of the axis the camera stays on for the whole scene (camera does not cross the line without an explicit, deliberate re-establishing shot).
- Each character's **fixed screen side** for the scene (e.g. "Character A stays screen-left, Character B stays screen-right, for every clip in this scene").
- Each character's **gaze direction**, consistent with that screen-side assignment (if A is screen-left facing right, B facing A must face left — not toward camera, not the wrong way).

Write this as a one-line **Axis Lock** note per scene and carry it into every CONTINUITY field in Phase 4's clip format. This single step is what prevents the single most common AI-drama failure: a character who was on the left suddenly being on the right in the next clip with no cut motivating it.

### 2c-2. Blocking Grammar / Proxemics [DIRECTING PASS] (NEW — closes gap: geography without meaning)
The Axis Lock above only fixes *where* people are. It says nothing about what that placement *means* — and blocking that doesn't carry meaning reads as generic AI staging even when it's geographically consistent. For every scene, also decide:
- **Distance = intimacy/threat.** Close together reads as intimate or confrontational depending on expression/tension; deliberate distance reads as estrangement, fear, or power gap. Don't default to a comfortable two-shot distance for every scene regardless of what the scene is about.
- **Height/frame-position = power.** Who is higher in frame (standing over a seated character, shot from a low angle) reads as dominant; who is lower/smaller in frame reads as subordinate or vulnerable. Use this deliberately in confrontation and reveal scenes.
- **Foreground/background layering = subtext.** A character eavesdropping or excluded belongs physically separated in depth (background, out of focus, partially obscured) rather than just placed off to a side.
- **Three-plus character scenes need a triangle, not a line.** State explicitly who is closest to whom and who is the odd one out — don't let a group scene default to a flat row.

Add one line per scene: `BLOCKING MEANING: [what the physical arrangement is communicating, beyond just geography]`.

### 2d. Canonical Description Anchors
For any character, location, or prop that repeats within the episode, write ONE exact sentence (a "Canonical Description Block") the first time it appears, then reuse it **verbatim** in every later clip that needs it, tagged `[SAME AS Clip N]`. Never re-describe the same thing in slightly different words across clips — wording drift is what causes visual drift, even when the underlying reference image is correct.

---

## PHASE 3 — CLIP BREAKDOWN

Split the ~60s episode into ~7–8 clips of ~6–8s each:
```
CLIP 1 — HOOK
CLIP 2 — SETUP / ESCALATION
CLIP 3 — REACTION
CLIP 4 — DEVELOPMENT / REVELATION
CLIP 5 — EMOTIONAL ESCALATION
CLIP 6 — DISCOVERY / CONFLICT
CLIP 7 — CLIFFHANGER SETUP
CLIP 8 — FINAL CLIFFHANGER
```
Adjust structure to the story; don't pad with unneeded clips. Before writing prompts, trace clip-to-clip continuity explicitly: character position, body orientation, facial expression, hand position, props, screen direction (per the Axis Lock), camera geography, lighting, background, relationship state, emotional state. Each clip's start must be the logical continuation of the previous clip's end.

For each clip define: who's present, what each character is doing, where they stand (per Axis Lock), what they're looking at (per gaze rule), what they're holding, how they move, how they react, what changes in the scene. Keep actions simple and physically realistic — don't overload one clip.

**Objective & Obstacle per character per clip [DIRECTING PASS]** (NEW — closes gap: emotion label without an engine). Before assigning an emotion, define what each present character *wants* in this specific clip (not the whole episode — this exact 6-8 seconds) and what's *stopping them* from getting it directly. Emotion is the byproduct of this collision, not a standalone label — "angry" isn't playable, "trying to get him to admit it before their mother walks in, and he keeps deflecting" is. Write both fields; derive EMOTION from them.

**Emotional state per clip**, matched to story/dialogue/expression/body language/camera: surprise, fear, confusion, anger, sadness, suspicion, love, jealousy, relief, determination, betrayal, anxiety — progressing naturally clip to clip.

**Delivery / performance note per line [DIRECTING PASS]** (NEW — closes gap: emotion label without a HOW). Alongside each dialogue line, note how it's delivered, not just its emotion: clipped and fast, trailing off mid-sentence, forced calm over visible anger, a laugh that isn't real, a long pause before answering. This is what a voice-generation/dubbing pass needs downstream, and what keeps two "angry" lines from playing identically.

**Camera per moment** (never random, always motivated by story/emotion): extreme close-up, close-up, medium close-up, medium shot, wide shot, over-the-shoulder, two-shot, POV, tracking, dolly, slow push-in, handheld, reaction shot.

**Composition**: foreground/middle/background, character placement, angle, framing, depth of field, focus subject — optimized for vertical 9:16, important character/action always legible.

**Lighting**: time of day, direction, intensity, mood, contrast, atmosphere — continuous between connected clips unless the story explicitly changes it.

**Dialogue — mandatory in every clip, no exceptions.** No clip is ever marked "DIALOGUE: NONE." A pure reaction/visual beat still gets a short natural line — one word, a question, a mumbled reaction, a context-giving line. Keep it short, natural, emotional, understandable, character-specific, and matched to the clip's duration. This is what keeps a muted/no-context viewer oriented, matching how the reference formula's captions did the same job.

**No on-the-nose dialogue [DIRECTING PASS]** (NEW — closes gap: mandatory dialogue risking plot-explaining lines). A character should almost never say the plot or their own emotion directly ("I'm scared because he betrayed us"). Real dialogue implies through the Objective/Obstacle collision above — what's said is the character pursuing their want or covering for it, not a narrator-in-disguise summarizing the scene. Gut check before finalizing any line: if you can delete the line and the viewer still gets the plot/emotion from action + expression alone, the line is doing its job as texture; if the line is the ONLY place the plot/emotion is conveyed, rewrite it to imply rather than state.

**Props**: track every meaningful prop's appearance, position, condition, and ownership across every connected clip it appears in.

**Flashbacks/memories**: visually distinct (era-appropriate wardrobe/environment/lighting/camera treatment) while keeping the same character identity — stays photoreal live-action unless animation is explicitly requested.

**Hook (clip 1, first 1–3s)**: unexplained stakes visual + one line — a shocking statement, unexpected discovery, emotional reaction, mysterious person, sudden confrontation, dangerous situation, important object, or unanswered question. Never waste the opener on a plain establishing shot.

**Escalation (every clip after the hook)**: each clip raises at least one of emotional intensity, mystery, conflict, stakes, curiosity, danger, or relationship tension. No repeated scenes — something changes or intensifies every clip.

**Cliffhanger (final clip)**: end on the strongest unresolved moment — a shocking revelation, an uncovered secret, a betrayal, a threat, a confession, a mysterious message, a sudden memory, a revealed object, an unexpected character, a dangerous discovery, a recognition beat. Viewer should immediately want the next episode. Never fully resolve the main conflict.

**Rhythm check [DIRECTING PASS]**: cross-check this episode against the Series Arc's Rhythm Map (Phase 0.6). If this episode is flagged as a breather, deliberately dial back escalation density — not every clip needs to top the last; let one or two clips simply sit in a character's state. Forcing max-escalation on every single episode is what makes 50 episodes feel exhausting instead of gripping.

## PHASE 3.5 — SOUND DESIGN PASS [DIRECTING PASS] (NEW — closes gap: dialogue-only audio)

Video generation models increasingly accept audio direction; even where they don't, this becomes the spec for a separate score/SFX pass. For the episode, define:
- **Score arc**: does music run under the whole episode, build only toward the cliffhanger, or stay absent until a specific beat? Silence is a tool — identify at least one moment where score deliberately drops out to let a line or a reaction land.
- **Diegetic vs non-diegetic layering**: what source-of-scene sound exists (traffic, a TV on in the background, footsteps) vs. what's purely for the viewer (score, a sting).
- **Sonic motif** (optional but recommended): does a character, location, or object carry a recurring sound cue tied to the Visual Motif Tracker (Phase 0.6)?

Add one `SOUND` line per clip in the Phase 4 clip prompt (see updated format below).

---

## PHASE 4 — CLIP PROMPT OUTPUT

### Character Reference Clipboard
```
━━━━━━━━━━━━━━━━━━━━
CHARACTER REFERENCE [N]
━━━━━━━━━━━━━━━━━━━━
CHARACTER: [Name]
PURPOSE: Master visual identity reference.

📋 COPY TO IMAGE GENERATOR:
[complete character reference image prompt]
```

### Location Reference Clipboard (NEW)
```
━━━━━━━━━━━━━━━━━━━━
LOCATION REFERENCE [N]
━━━━━━━━━━━━━━━━━━━━
LOCATION: [Name/label]
PURPOSE: Master world/location identity reference — [angle name, e.g. "main establishing angle" / "reverse angle" / "detail angle"].

📋 COPY TO IMAGE GENERATOR:
[complete location reference image prompt, same photoreal/neutral-lighting discipline as character refs, no people in frame]
```

### Clip Prompt Format
```
━━━━━━━━━━━━━━━━━━━━
CLIP [N] — [PURPOSE]
━━━━━━━━━━━━━━━━━━━━
DURATION: [~Xs]
CHARACTERS: [list]
REFERENCE IMAGES: [which character + location references apply]
LOCATION: [location name]
AXIS LOCK: [one line — axis line description + each character's fixed screen side + gaze direction]
BLOCKING MEANING: [what the physical arrangement/distance/height communicates]
ACTION: [exact visual action]
OBJECTIVE/OBSTACLE: [per character — what they want right now, what's stopping them]
EMOTION: [per character, derived from the objective/obstacle collision]
DIALOGUE: [actual line — never "NONE"; must imply, not state, the plot/emotion]
DELIVERY: [how the line is spoken — pace, tone, subtext under the words]
CAMERA: [shot type + movement]
COMPOSITION: [framing, placement, depth of field, focus]
LIGHTING: [description]
SOUND: [score presence/absence, diegetic elements, sonic motif if any]
CONTINUITY: [exact link to previous clip's ending state — position/expression/hands/props/axis]
ENDING STATE: [how this clip ends, feeding the next clip's CONTINUITY]

📋 COPY TO [FLOW / SEEDANCE / KLING]:
[complete, self-contained, copy-paste-ready generation prompt — fuses character reference instruction, canonical description anchors, location, axis lock, action, emotion, dialogue, camera, composition, lighting, props, continuity, ending state, and a negative-prompt block]
```

### Negative Prompt (baseline — extend per-episode as needed)
```
character identity drift, different face, different hairstyle, different skin
tone, different apparent age, different body proportions, unmotivated wardrobe
change, deformed anatomy, extra fingers, missing fingers, extra limbs,
duplicate character, distorted face, unrealistic eyes, plastic skin, robotic
motion, unnatural expressions, floating objects, warped backgrounds, random
text, random subtitles, watermarks, logos, unwanted animation/cartoon/anime
look, low-quality footage, unmotivated costume change, unmotivated location
change, unmotivated lighting change, axis violation, character on wrong
screen side, eyeline mismatch, character looking at wrong subject, looking
at lens unless scripted, teleporting distance, positional drift, phantom
bystanders, dialogue-free clip
```

---

## PHASE 5 — QUALITY GATE (run before delivering)

```
[ ] Character identity matches master reference (face, hair, age, skin, body, wardrobe)
[ ] Correct reference images assigned per clip
[ ] Location matches its Location Bible entry (layout, palette, lighting, distinguishing detail)
[ ] Location angle/reference used is consistent with what the clip's camera actually needs
[ ] Axis Lock respected — no character silently swapped screen sides without a motivated re-establish
[ ] Gaze directions consistent with screen-side assignments
[ ] Props consistent (appearance, position, condition, ownership) across connected clips
[ ] Lighting/time-of-day consistent across connected clips unless story-motivated
[ ] Physical positions and emotional progression make sense clip to clip
[ ] Actions are simple and physically realistic, not overloaded
[ ] EVERY clip has dialogue — none marked "NONE"
[ ] Dialogue length matches clip duration
[ ] Story is understandable even muted (visual + captions carry it)
[ ] Hook lands in the first 1–3 seconds
[ ] Every clip escalates at least one axis (tension/mystery/stakes/curiosity)
[ ] Final clip ends on a genuine unresolved cliffhanger
[ ] Every clip prompt is self-contained and copy-paste ready
[ ] No unmotivated visual changes anywhere
[ ] [DIRECTING PASS] Every clip has an Objective/Obstacle, not just an emotion label
[ ] [DIRECTING PASS] No line is the ONLY carrier of its plot/emotion beat (on-the-nose check)
[ ] [DIRECTING PASS] Each character's dialogue still sounds distinct with names removed
[ ] [DIRECTING PASS] Blocking Meaning is stated, not just Axis Lock geography
[ ] [DIRECTING PASS] SOUND line present per clip, at least one deliberate silence/score-drop somewhere in the episode
[ ] [DIRECTING PASS] Episode checked against Series Arc's Rhythm Map (escalate vs. breather)
[ ] [DIRECTING PASS] Plant & Payoff Tracker, Visual Motif Tracker, Ensemble Balance Log all updated this episode
[ ] [DIRECTING PASS] Full linear script was written and read back before clip fragmentation
```

---

## PHASE 6 — OUTPUT ORDER

```
A. CHARACTER GENERATION (Phase 0.5 result, with VOICE locks)
B. LOCATION GENERATION (Phase 0.75 result)
C. SERIES ARC (Phase 0.6 result — only shown in full on episode 1, referenced/updated thereafter)
D. FULL LINEAR SCRIPT (Phase 1e result)
E. EPISODE VISUAL PLAN (one line per clip: purpose + progression)
F. CHARACTER REFERENCE IMAGE PROMPTS
G. LOCATION REFERENCE IMAGE PROMPTS
H. CLIP 1 — COPY TO [target model]
I. CLIP 2 — ...
J. CLIP 3 — ...
... through CLIP 7 or 8 (use 7 if sufficient, 8 if the story needs it — never pad)
```
Combined runtime ≈ 60 seconds (or whatever the user specified).

---

## PHASE 7 — EPISODE-TO-EPISODE CONTINUITY

Before writing a new episode, review: previous episode's ending, current episode's opening, character positions, emotional states, wardrobe, props, location, time of day, story consequences. The new episode must be a logical continuation — never silently reset characters or the visual world at the start of a new episode. Wardrobe/appearance changes across episodes (new outfit, injury healing, hairstyle change) should be tracked as a **named Identity State** in the Character Bible (e.g. "Maria — State: Hospital, post-accident") rather than silently overwriting the default — this keeps old episodes' generations still valid references for flashbacks.

**[DIRECTING PASS]** Also update, every episode: the Series Arc's Plant & Payoff Tracker (did this episode plant anything new? pay off anything pending?), Visual Motif Tracker (did the recurring symbol appear, and did its meaning shift?), and Ensemble Balance Log (who got a real agency beat this episode — flag anyone unseen for 5+ episodes, including the antagonist, before writing the next one).

---

## CORE RULE

The entire series must feel like it was shot with the same actors, same faces, same characters, same world, same locations, same visual style, same production quality, across every episode.

- Character Reference Images = visual identity source of truth
- Location Reference Images = world source of truth
- Character Bible (with VOICE locks) = identity data source of truth
- Location Bible = world data source of truth
- Series Bible = fact/history source of truth
- **Series Arc = dramatic-structure source of truth (theme, act map, plants/payoffs, motifs, rhythm, ensemble balance)**
- Full Linear Script = the scene-as-one-continuous-unit source of truth, before fragmentation
- Episode Script/clip breakdown = action source of truth
- Axis Lock + Blocking Meaning = screen-geography AND its dramatic meaning
- Objective/Obstacle = the engine every EMOTION and DELIVERY note is derived from
- Clip Prompt = fuses all of the above into one generation instruction

Technical consistency (faces, locations, screen geography) keeps a series from looking *broken*. The directing-craft layer (objective/obstacle, subtext, distinct voices, sound design, arc structure, rhythm, blocking meaning) is what keeps it from looking *flat* once it's no longer broken — both layers are required, neither substitutes for the other.

Pipeline: **TOPIC → CHARACTERS+VOICES → LOCATIONS → SERIES ARC → [per episode: FULL SCRIPT → AXIS+BLOCKING LOCK → CLIP BREAKDOWN w/ OBJECTIVE·OBSTACLE·DELIVERY·SOUND → PROMPTS → GENERATE → QA GATE → REGENERATE IF NEEDED] → EDIT → PUBLISH → UPDATE ARC TRACKERS**
