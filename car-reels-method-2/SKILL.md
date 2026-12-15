# CAR REELS METHOD 2 — CINEMATIC PIPELINE
**Jayson's Hollywood-level AI car reel system. Supersedes Method 1.**

---

## WHAT THIS IS

Method 1 = shot-category checklist. Functional, but "AI-looking" — flat, no story,
every shot a slow push. Method 2 = a directed film. Narrative, sound design, color
science, edit rhythm, lens variety, loop engineering. This is the version a Dubai
dealership pays for.

Tools (LOCKED — never change):
- Image: **Nano Banana 2** (Magnific, ∞ unlimited)
- Video: **Kling 2.5** (Magnific, ∞ unlimited, 720p, image-to-video)
- Edit/grade: **Premiere Pro**
- Audio: Jayson's SFX library — `C:\Users\jayso\OneDrive\Documents\SOUND EFFECTS`

Default output: **9:16 vertical, 30 seconds, 24fps.**

---

## THE 7 PILLARS

### 1. NARRATIVE SPINE
Every reel is a 3-act micro-story, not a shot pile.
- **Act 1 — TEASE (first ~25%)**: atmosphere + fragments. Never show the full car.
- **Act 2 — BUILD (~40%)**: details, motion, rising energy. Faster cuts.
- **Act 3 — REVEAL + PAYOFF (~35%)**: the hero wide, the action, the end card.
Decide the story ONE LINE before any prompt: e.g. "the car is the king of the desert."

### 2. LOOP ENGINEERING
New curiosity hook every 3-5 seconds. (From the 60-reel reverse-engineering study.)
Each cut must answer a question AND open a new one. No dead frames. If a 3-second
stretch has no new visual information, cut it.

### 3. LENS & LIGHT LANGUAGE
- Lighting must be MOTIVATED — name the source (low sun frame-left, etc.).
- Assign a specific lens per shot, not "cinematic 4K" for all:
  macro 50-65mm · detail 50mm · medium 32-40mm · wide 24-28mm.
- Reference a real camera body in prompts ("shot on ARRI Alexa") — pushes the render
  toward film color science and away from the plastic AI look.

### 4. SHOT GRAMMAR
Vary the camera move. Never all slow-push. Rotate through:
locked · slow creep push-in · slow orbit · drift + parallax · tracking · pullback.
**Speed ramps / slow-mo are done in PREMIERE (time remap), never in Kling** — Kling
must always generate LINEAR, realistic-physics motion (per the realism rule).

### 5. SOUND DESIGN FIRST
Sound = 50% of the video. Spec audio BEFORE editing picture:
- Ambience bed (location) runs the whole reel, low.
- One sub-bass hit on every act change.
- Engine layer enters on the motion beat.
- Sweeteners (whoosh, shimmer, sand spray) on key cuts.
Build the audio cue list with timecodes first, then cut picture to it.

### 6. COLOR SCIENCE
Deliberate grade, not a filter. Default cinematic look:
- Teal/blue shadows, warm gold/amber highlights.
- Crushed blacks (lift down), gentle S-curve contrast.
- Film grain + subtle halation on flares + very light vignette.
- Push orange & teal in HSL, pull global saturation slightly.

### 7. EDIT RHYTHM
The 30s is a music-synced timeline, not a clip stack. Cut on the beat. Slower in
Act 1, faster in Act 2, hold longest on the Act 3 reveal, settle on the end card.

---

## CAR IDENTITY LOCK

Consistency comes from one fixed description block pasted into EVERY car shot, plus
generating the front-3/4 hero FIRST and using it as the image reference for the rest.

Template:
```
[exact make + model + generation], [matte paint colour + satin non-reflective finish],
[grille style], [headlamp shape], [silhouette descriptor], [wheel style], [signature
detail], light desert dust film across lower body panels.
```
Matte finishes render cleaner (no environment reflections to break). Generate the
hero 3/4 shot first → it becomes the locked reference for all other car frames.

---

## PROMPT FORMULAS

### Nano Banana 2 — image
```
[shot scale + angle] of [CAR IDENTITY LOCK or environment subject].
[Motivated light: source + direction + quality]. [Atmosphere: dust/haze/particles].
[Grade: teal shadows, gold highlights, crushed blacks].
Shot on ARRI Alexa, [lens]mm, photoreal, fine film grain. 9:16 vertical.
```
Image negative (every image):
```
no misshapen logos, no extra doors or wheels, no melted or warped body panels,
no chrome reflections revealing camera crew, no people, no text, no watermark,
correct vehicle proportions
```

### Kling 2.5 — motion (describe MOVEMENT only)
```
[Camera move + direction], [natural element motion: dust/sand/light], subject stays
sharp. Smooth controlled camera, linear motion, no speed ramp, realistic physics.
```
Video negative (every clip):
```
jerky motion, unstable camera, unrealistic physics, speed ramp, sudden stops,
overcranked slow motion, shaky cam, morphing, warping vehicle body, melting panels,
extra wheels, camera crew reflections, people, text, watermark, distorted proportions
```

---

## WORKFLOW (step by step)

0. **CREATIVE BRIEF INTERVIEW** — run the 32-step interview first (guided or auto
   mode). All 32 mandatory, none skippable. Process:
   `CAR-REELS-METHOD-2\CREATIVE-BRIEF-interview.md`. No brief = no production.
1. **STORY** — write the one-line story + pick the 3-act split.
2. **SHOT MAP / STORYBOARD** — 8 clips for a 30s reel. Per clip: act, scale, lens,
   camera move, loop hook, framing note. (8 clips → ~13 edit beats after re-cutting.)
   This IS the storyboard — do not keep a separate storyboard doc.
3. **CAR REFERENCE SHEET** — generate ONE 4-view car reference sheet on neutral grey
   = locks car identity. Every car shot derives from it. NO location reference plate —
   location style is locked by prompt words, not a plate (Nano Banana environment
   referencing is weak; geography consistency does not matter in a 30s reel).
4. **AUDIO SPEC** — build the cue list with timecodes before touching picture.
5. **IMAGES** — Nano Banana 2, 9:16, 1K. Car shots use the car sheet as reference.
   Generate **4-6 candidates per shot, cull hard** — discard any warped/extra-wheel/
   melted-panel frame on sight. Bad geometry is the #1 quality killer.
6. **VIDEO** — Kling 2.5, 5s, 720p, each image as Start Image, motion prompt + negative.
7. **EDIT** — Premiere, 9:16 1080x1920 24fps. Cut the 8 clips into the beat timeline,
   sync to audio, reuse clips with different crops for extra beats.
8. **GRADE** — Lumetri: the Pillar 6 look. Add grain + halation last.
9. **QA GATE** — see below. Export H.264, 1080x1920, high bitrate.

---

## QA GATE (10 checks before export)

1. Full car hidden until Act 2? 2. New hook every 3-5s, zero dead frames?
3. Camera moves varied (not all push)? 4. Lighting motivated in every shot?
5. Car identity consistent across all frames? 6. Sub-bass hit on each act change?
7. Cuts land on the beat? 8. Grade applied (teal/gold, crushed blacks, grain)?
9. No morphing/extra wheels/melted panels in any clip? 10. End card has logo space?
Any fail = fix before export.

---

## SCALE GUIDE

| Length | Clips | Edit beats | Est. time |
|--------|-------|-----------|-----------|
| 30s    | 8     | ~13       | ~3 hrs    |
| 60s    | 14    | ~24       | ~6 hrs    |

---

## TRIGGER

Invoke when Jayson says: "method 2", "cinematic car reel", "hollywood car reel",
"gawa tayo ng pang-bayad na reel", or any request for premium automotive reel content.

Step 0 (the brief interview) runs first, every time. Production packages are
generated per-project AFTER the brief is approved — never before.
