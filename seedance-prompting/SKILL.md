---
name: seedance-prompting
description: EXPERT-LEVEL unified AI video prompting engine. Multi-model (Seedance 2, Kling 2.5, Dreamina, Wan). 15-step master procedure, 12 laws, 7-gate Realism QA, deterministic prompting, Ducon DB integration, failure catalogs, iteration strategies, optimization techniques. Protected.
tags: [ai-video, prompt-engineering, seedance, kling, dreamina, wan, expert, multi-model, video-generation, system-loop, ducon]
---

# AI VIDEO PROMPTING — EXPERT ENGINE v2

**Load → Full 15-step procedure. No skipping. Expert output every time.**

---

## 🎬 VEO/FLOW MULTI-EPISODE DRAMA SERIES — READ FIRST (before any 50-episode/Veo pipeline work)
For full episode-series production (character bible, series bible, 7-8 clip
episode breakdown, Google Flow/Veo), read `references/veo-drama-series-master.md`
— the corrected 29-step pipeline. Inherits Law 0, the Camera Movement Hard
Lock, Non-Negotiable #12, and all violence-handling rules from this file.

## 🧬 DUCON DNA MANUAL — READ FIRST (before any Ducon prompt)
Before writing ANY Ducon image/video prompt, read `references/ducon-dna-video-prompting-manual.md` — THE
standard DOs and DON'Ts checklist (11 sections: Identity, House, Yard, Look, Trucks, Workers, Consistency,
Scale, Motion, Production Discipline, Story Structure). This is the fast-reference checklist; the full
narrative mental model is `references/ducon-transformation-logic.md`. If a prompt contradicts either →
WRONG, fix first.

## 🤖 AUTO-AUDIT (Ducon) — FIRES AUTOMATICALLY, NO REQUEST NEEDED

For ANY Ducon image/video prompt, run `references/ducon-auto-audit.md` (20-check gate) automatically:
- BEFORE delivering any Ducon prompt, AND
- BEFORE any Higgsfield `generate_image`/`generate_video` call or Jimeng render recommendation.

Any FAIL → BLOCKED: do not generate, do not deliver — fix the prompt, re-run, then proceed. Show Jayson the filled scorecard each time. This gate is mandatory and self-triggering; Jayson never has to ask "verify mo."

## CONTINUOUS-REQUEST READING (2026-12-07, registered in never-again)
When the user asks for a "continuous 20s video prompt" (or any long continuous length) inside a Ducon reel project that already uses beats and storyboard coverage, "continuous" means the whole timeline runs without gaps, NOT one unbroken single take. Default to the project's coverage: 10s beats, 4 shots each, one generation per shot, cut in the edit. Say the reading in one line before the prompts ("I read this as 20s of continuous story in 8 coverage shots, not one take"). Only write a single-take prompt if the user says "one take", "isang shot" or "no cuts". Test: the first line of the delivery states which reading was used.

## PART 1: MASTER PROCEDURE (15 Steps — Never Skip)

```
1. INTENTION CHECK     — confirm what user wants + model
2. MANDATORY 6/Q       — all 6 must be filled
3. MODEL SELECTION     — auto-detect: Seedance/Kling/Dreamina/Wan/?
4. REFERENCE ANALYSIS  — check image: what exists, what's the starting point
5. DATABASE QUERY      — if Ducon: pull products, process, assets, specs
6. DUCON ALIGNMENT & ENRICHMENT — (AUTOMATIC) inject Ducon DNA into prompt
7. RESEARCH (if needed) — web search for refs, updates, trends
8. SHOT PLAN           — beats × duration × model specs
8a. STORY ARC           — MANDATORY narrative planning. Define the story BEFORE writing a single word of prompt.
9. DRAFT PROMPT        — generate using model-specific structure
10. PROMPT OVERKILL CHECK (Gate 8) — mandatory check on prompt length, redundancy, over-instruction
11. AUTO-FIX if < 12/12 OR Gates < 8/8 → loop until pass
12. NEGATIVE PROMPT     — generate model-appropriate negative block
13. QUALITY SUFFIX      — append model optimization suffixes
14. DELIVER             — complete prompt + scorecard + QA result. FINAL PROMPT MUST BE IN CODE BLOCK (```). Once delivered and user-approved, prompt is LOCKED — do not regenerate unless user explicitly requests changes.
14a. COMPLIANCE GATE     — MANDATORY before delivery. Run full 30-item checklist. ALL must be YES. If any NO → BLOCKED → fix → re-run.
15. TEST SUGGESTION     — recommend cheap test (5s/480p) before full render
```
14. TEST SUGGESTION     — recommend cheap test (5s/480p) before full render


---

## PART 2: MODEL DETECTION & SELECTION

### Auto-Detect Table

| User Says | Model | Generator URL | Max Dur | Output | Cost Tier |
|-----------|-------|--------------|---------|--------|-----------|
| "Seedance", "Seedance 2", "Jimeng", "即梦" | **Seedance 2.0** | jimeng.jianying.com | 5-12s | 720p-1080p | Medium |
| "Kling", "Kling 2.5", "Kwai", "Freepik Kling" | **Kling 2.5 Turbo** | freepik.com/kling | 5-10s | 720p std | Low (unlimited) |
| "Dreamina", "Dreamina AI" | **Dreamina** | dreamina.ai | 4-8s | 720p | Medium |
| "Wan", "Wan 2.1", "Wan AI" | **Wan** | wanai.com | 5-20s | 720p-1080p | Medium-High |

### Critical Model Differences

| Aspect | Seedance 2 | Kling 2.5 | Dreamina | Wan |
|--------|-----------|-----------|----------|-----|
| Best at | Multi-shot, cinematic, transformations | Single subject, slow motion, product | Artistic, stylized, mood | Narrative, human figures, longer scenes |
| Weak at | Character consistency >2 subjects | Multi-subject, fast motion | Camera control | Tight camera direction |
| Image ref | ✅ Preferred (upload) | ✅ Required for realism | ✅ Optional | ⬜ Text-to-video preferred |
| Audio | None | None | None | None |
| CC filter | Strict (needs bypass) | Moderate | Loose | Moderate |
| Sweet spot | 10s | 5s | 5s | 10-15s |

---

## PART 3: MANDATORY 6/Q

| # | Question | Seedance | Kling | Dreamina | Wan |
|---|----------|----------|-------|----------|-----|
| 1 | Scene/Location? | ✅ Timestamp structure | ✅ Single location | ✅ Mood anchor | ✅ Setting line |
| 2 | Characters/Objects? | ✅ @image ref | ✅ @img1 ref | ✅ Style desc | ✅ Narrative |
| 3 | Action? | ✅ One verb/beat | ✅ ONE action/clip | ✅ Simple action | ✅ Sequential |
| 4 | Mood/Style? | ✅ Film ref + quality | ✅ Cinematic ref | ✅ Aesthetic keywords | ✅ Atmosphere |
| 5 | Duration? | ✅ Beat distribution | ✅ 5s or 10s only | ✅ 4-8s | ✅ 5-20s |
| 6 | Refs? (Image/Video) | ✅ Upload ref | ✅ Upload ref | ✅ Optional image | ⬜ Text-preferred |

---

## PART 4: MODEL-SPECIFIC PROMPT STRUCTURES

### SEEDANCE 2.0 — Primary Structure

```
[Style anchor — visual anchor + film reference + mood. 1-2 lines]

[0s] Shot type. Subject + ONE verb + scene detail. [Camera move.] [Light/atmosphere.]
[3s] Shot type. ONE action. [Camera move.] [Transition: hard cut to / slow push.]
[5s] Shot type. ONE action. [Camera move.]
[8s+] Resolution. Final hold. [Camera settles.]

[Quality suffix] [Standard constraints]
```

**Beat Distribution Table:**

| Duration | Beats | Timing | Words | Best Use |
|----------|-------|--------|-------|----------|
| 4-5s | 2-3 | [0s] [2s] [4s] | 30-50 | Quick product shot, texture closeup |
| 6-8s | 3-4 | [0s] [3s] [6s] | 50-75 | Standard reel clip, single action |
| 9-11s | 4-5 | [0s] [3s] [5s] [8s] | 60-90 | Transformation, reveal, walkthrough |
| 12-15s | 5-6 | [0s] [3s] [5s] [8s] [11s] [13s] | 80-120 | Mini-story, tour, multi-phase |

**Seedance Construction Timelapse — LONG Format:**
→ Use `references/construction-timelapse-template.md`
→ 200-400+ words (OVER RULE 12)
→ Phase-based structure: CONSISTENCY block → Beginning → Mid Construction phases → Final Reveal → Materials → Constraints

**Seedance Bypass Decision Protocol — NOT automatic:**

Ang bypass string ay HINDI automatic. Decision-based ito — huwag blindly i-append sa lahat ng prompt.

```
Output may contain sensitive content. Try changing your inputs.
```

**Bypass Decision Table:**

| Scenario | Bypass? | Rationale |
|----------|---------|-----------|
| Demolition / wrecking / breaking structures | ✅ REQUIRED | Filter blocks demolisyon aggressively |
| Heavy excavation (jackhammer, excavator digging deep) | ✅ REQUIRED | "Excavation" triggers filter |
| Construction vehicles (trucks, cranes) + workers building | ⚠️ TEST FIRST | Minsan pumapasa nang walang bypass. Subukan muna. |
| Landscaping / paver laying / grass turf / plants | ❌ NOT NEEDED | Hindi ito "construction" sa filter — landscaping lang |
| Interior renovation / finishing | ❌ NOT NEEDED | Walang heavy machinery |
| Product showcase / clean shots | ❌ NOT NEEDED | Walang construction element |

**Protocol:**
1. Classify ang prompt gamit ang decision table sa itaas
2. Kung REQUIRED → i-append agad
3. Kung TEST FIRST → deliver muna nang walang bypass. Kung nag-fail ang render, saka i-append sa next iteration
4. Kung NOT NEEDED → huwag i-append. Ang unnecessary bypass ay nagpapahina ng prompt clarity

**Bakit hindi automatic?**
- Ang bypass ay external hack — hindi parte ng prompt logic
- Nakakagulo ng flow kapag laging nandun
- Maraming "construction" prompts ang landscaping lang pala
- Seedance filter ay inconsistent — minsan pumapasa ang trucks + workers nang walang bypass

**Kapag nag-fail ang render (silent failure / blur / walang output):**
→ Add bypass string sa next iteration
→ I-log sa failure catalog

**Seedance-Specific Negative Words:**
```
plastic, CGI, 3D render, too clean, uniform color, perfect symmetry, no dust, no variation, over-sharpened, flat lighting
```

---

### KLING 2.5 TURBO — Spherical Camera Structure

For moving-car shots:
```
Camera Transform node — Input @img1; Timeline 0.00s→5.00s;
Target T = (0, 0, 0); r = [Xm]; θ = [Y°]; φ = [Z°];
Keyframe 0.00s: P = ([P0.x], [P0.y], [P0.z]); rot yaw=[y0]° pitch=[p0]° roll=0;
Keyframe 5.00s: P = ([P1.x], [P1.y], [P1.z]); rot yaw=[y1]° pitch=[p1]° roll=0;
Interpolation Linear (no easing, no speed ramp); Duration 5 s; Frame rate 60 fps;
Keep focal length constant;

[MOTION — what moves]: The car accelerates forward to the right, tires gripping asphalt.
[STATIC — fixed]: Background stays stable. Car body stays rigid.
[Endpoint]: Motion resolves, movement completes.

NEGATIVE: [Kling negative block]
```

For static/walkthrough shots:
```
[5-second shot description — ONE motion, ONE direction, NO and-then].
[Static elements: what stays fixed].
Camera: [ONE movement: dolly/orbit/track/pan].
Speed: [constant linear / gentle / accelerating].
Duration: 5s.

[Endpoint]: Then settles.
```

**Kling Motion Failure Catalog (10 known failures with fixes):**

| # | Failure | Cause | Fix |
|---|---------|-------|-----|
| 1 | Car U-turns | Image direction ≠ prompt direction | Ref image must face prompt direction |
| 2 | Everything slow-mo | No speed verb | Add "accelerating hard", "at full speed" |
| 3 | Subject + camera fight | Both moving in prompt | Pick ONE dominant motion per clip |
| 4 | Multi-step fails | "Drift then straighten" | One action per 5s clip |
| 5 | Won't move from still | Image too static | Add motion hint (lean, blur, angled) |
| 6 | Wheels stuck | Weak rotational physics | Slow speed or isolate wheel macro |
| 7 | Car floats/slides | No ground-contact cue | Add "tires gripping asphalt, weight on suspension" |
| 8 | Background parallax wrong | Opposite direction implied | Keep camera simple + slow |
| 9 | Body morphs on turn | Shape distortion | Avoid turns — straight travel or locked shot |
| 10 | 10s clip drift | Mid-generation drift | Use 5s clips, chain in Premiere |

**Kling Endpoint Trick (prevents 99% hang):**
Add ONE of these to every motion prompt:
- "Then settles back to starting position"
- "Then stops"
- "Returns to starting position"
- "Motion resolves, movement completes"

**Kling Negative Block (paste every time):**
```
reversing, U-turn, stopping, direction change, slow motion (unless wanted),
floating, sliding, wheels not spinning, morphing, melting, distorted body,
extra wheels, extra limbs, flicker, jitter, frozen frame, AI shimmer,
warped shape, color shift, garbled text, low detail
```

---

### DREAMINA — Short Structure

```
[Mood/style anchor — 1 line]

[Subject]. [ONE action]. [Camera move]. [Lighting].

Duration: Xs. Aspect: [16:9 / 9:16].

[Color palette]: [warm/cool/vibrant/muted]
[Style keywords]: [oil painting / cinematic / vintage / etc.]
```

---

### WAN — Narrative Structure

```
[Scene setting — environment + time + atmosphere. 1-2 lines.]

[Character/Subject description].
[Action sequence — First... then... finally...].
[Camera movement — simple, single direction].

Duration: Xs. Aspect ratio: [16:9 / 9:16].
Style: [narrative / documentary / cinematic / naturalistic].
```

---

## PART 5: STORY ARC PLANNING — MANDATORY (Step 8a)

**This runs BEFORE a single word of prompt is written. You do not write prompts — you tell stories. The prompt is just how the model receives the story.**

### The Universal Arc (All construction/timelapse prompts)

Every construction timelapse follows the same narrative skeleton. The job of Step 8a is to map this skeleton to the specific project.

```
STILLNESS → ARRIVAL → CHAOS → ORDER → RESOLUTION
```

| Phase | Story Purpose | Emotional Beat | Duration % |
|-------|--------------|----------------|------------|
| **STILLNESS** | Establish the empty canvas. What exists? What's missing? | Anticipation, emptiness | 15-20% |
| **ARRIVAL** | The catalyst. Trucks enter. Materials land. Workers mobilize. | Momentum, "it's happening" | 15% |
| **CHAOS** | The transformation. Multiple things happening simultaneously. The property is alive with motion. | Energy, progress, organized chaos | 45-50% |
| **ORDER** | Chaos resolves. Workers thin out. Materials dwindle. The noise fades. | Satisfaction, completion approaching | 10% |
| **RESOLUTION** | The reveal. Sunlight hits the finished space. Silent. Complete. | Payoff, pride, "worth it" | 10-15% |

### Story Planning Template (Fill BEFORE writing prompt)

```
PROJECT: [name]
DURATION: [Xs]
MODEL: [Seedance/Kling/etc.]

STILLNESS (0–Xs):
- What exists in frame one? [list all START image elements]
- What is MISSING that the viewer should feel the absence of?
- Key visual: [one defining image of emptiness]
- Camera: [static/locked]

ARRIVAL (Xs–Xs):
- What enters the frame? [trucks, workers, materials]
- What is the first sign of change?
- Key visual: [the catalyst moment]
- Camera: [static — the world moves, not the camera]

CHAOS (Xs–Xs):
- What transforms, in what order? [most visible → least visible]
  - Priority 1: [biggest visual change — driveway, main structure]
  - Priority 2: [second most visible]
  - Priority 3: [details — turf, plants, furniture]
- How does the staging area pulse? [pile grows → shrinks → replenishes → empties]
- Key visual: [the peak of activity]
- Camera: [static]

ORDER (Xs–Xs):
- What signals completion approaching? [trucks leave, workers thin, staging empties]
- Key visual: [the last worker, the last paver, the last sweep]
- Camera: [static]

RESOLUTION (Xs–Xs):
- What does the final frame look like? [match END reference image]
- What is the emotional payoff? [sunlight, flag, car, silence]
- Key visual: [the hero shot — everything at once]
- Camera: [static — identical to frame one]
```

### Story Quality Check (Before Step 9)

After filling the template, verify:

```
☐ Does the story have a clear BEFORE and AFTER?
☐ Is there a moment of CATALYST (the "it's starting" beat)?
☐ Is the CHAOS phase the longest section (45-50% of duration)?
☐ Does the ORDER phase show resolution (not an abrupt cut to finished)?
☐ Does the RESOLUTION feel earned (not instant)?
☐ Are truck movements INTENTIONAL (enter → park → unload → exit, never random)?
☐ Does the staging area TELL TIME (pile grows, shrinks, replenishes, empties)?
☐ Are cloud shadows/light shifts used to communicate time passage?
☐ Is the camera LOCKED throughout (static timelapse)?
☐ Does the final frame match the END reference image?
```

### Anti-Patterns (What To Avoid)

| Bad Storytelling | Why It Fails | Fix |
|-----------------|-------------|-----|
| "Phase 1: trucks arrive. Phase 2: workers build. Phase 3: done." | Checklist, not a story. No emotion. | Add stillness before arrival. Show emptiness first. |
| Everything happens at once | No sense of time or sequence | Prioritize — driveway first, then plaza, then turf, then details |
| Finished state appears instantly | No payoff | Show ORDER phase — workers thinning, materials dwindling |
| No staging area dynamics | Misses the "progress" signal | Show pile growing (delivery) and shrinking (installation) |
| Trucks move randomly | Distracting, unrealistic | Every truck: enter → park → unload → exit. Period. |
| Static lighting throughout | Doesn't feel like time passed | Cloud shadows sweeping across the scene |

### Example: This Session's Ducon Timelapse

```
PROJECT: Ducon ODL Backyard Transformation
DURATION: 10s
MODEL: Seedance 2

STILLNESS (0–1.5s):
- Exists: villa, perimeter wall, stepping stones, planter, sandy soil
- Missing: driveway, turf, plaza, sliding gate, furniture
- Key visual: cloud shadows drifting across empty sandy ground
- Camera: locked-off aerial

ARRIVAL (1.5–3s):
- Enters: DAF crane truck through gate, first paver stack lands
- First change: crane swinging, materials touching ground
- Key visual: "The gate opens" — workers mobilize
- Camera: static

CHAOS (3–7.5s):
- Priority 1: driveway (herringbone from gate inward)
- Priority 2: entrance + hexagonal plaza (steps demolished, new built)
- Priority 3: turf + stepping path + side yard + sofa
- Staging: DAF returns 2x more, pile pulses, tipper hauls debris at end
- Key visual: multiple teams working simultaneously, pavers advancing row by row
- Camera: static

ORDER (7.5–8.5s):
- Signals: last DAF exits, tipper loads debris and leaves, workers thin
- Key visual: final sweep of joint sand, mist-activation
- Camera: static

RESOLUTION (8.5–10s):
- Final frame: herringbone driveway, hexagonal plaza, checkered pavers, dark steps,
  emerald turf, white planters, UAE flag, outdoor sofa, SUV, sidewalk pavers
- Emotional payoff: cloud shadow passes → sunlight breaks through → everything illuminated
- Key visual: "Only the ground has been reborn"
- Camera: static — identical to frame one
```

---

## PART 6: 13 LAWS (Universal — All Models)

0. **HYPER-SPECIFICITY — NEVER LET THE AI GUESS (Jayson, 2026-09-09, root law, supersedes all others below)** — Every element the model could interpret ambiguously must be stated explicitly: who, where, facing what, how far, how many, since when. A gap left for the AI to fill is a gap it fills wrong. This is the root cause behind eyeline mismatch, gaze-target mismatch, clipping, direct-to-camera drift, distance drift, and phantom extras (see Non-Negotiable #12) — all six are just "the AI guessed, and guessed wrong." Before writing any instruction, ask: "could this be read more than one way?" If yes, make it explicit. Vague verbs ("approaches," "reacts," "walks over") are a guess-trigger — replace with named target + explicit distance/position every time.
1. **Model first, structure second** — Know the model before writing
2. **Reference is absolute truth** — Never invent elements not in reference
3. **ONE verb per beat** — No compound actions ("walks AND waves")
4. **ONE camera move per clip, tripod-only** — Pick one: static, zoom-in, or dolly-in only. No pan, tilt, tracking, orbit, or crane (see Non-Negotiable #12 Camera Movement Hard Lock)
5. **Separation Rule** — Subject motion ≠ camera motion. Separate instructions.
6. **Front-load importance** — First 2-3 instructions are followed best; after 8, only 4-5 land
7. **Lighting > adjectives** — One specific lighting line beats ten generic descriptors
8. **Stay under model limit** — Seedance 60-100 (except timelapses), Kling 30-60, Dreamina 40-70, Wan 50-90
9. **Quality suffix for all models** — "4K, Ultra HD, rich details, crisp clarity, natural colors, soft lighting, no blur, no ghosting, no flickering, stable picture"
10. **Negative prompt required** — Each model has its own failure modes
11. **Test before full render** — 5s test at low quality reveals structural issues
12. **Change ONE variable at a time** — Never change reference AND prompt AND duration simultaneously

---

## PART 7: REALISM QA (8 Gates — Mandatory Before Delivery)

### Gate 1: Reference-Image Truth
```
PASS: Prompt describes elements CONSISTENT with the reference image (or user intent for absent reference)
FAIL: Prompt describes elements NOT in the reference image (e.g., adding a pergola when reference has none) OR contradicts user's explicit instructions (e.g., "bakuran lang" but prompt builds house).
→ FIX: Remove invented elements. Reference image/user intent is absolute ground truth.
```

#### ⚠️ Gate 1 TWO-REFERENCE PROTOCOL (Construction Timelapses — MANDATORY)

When the user provides BOTH start and end reference images:
1. Analyze START image FIRST — document every existing element (walls, paths, plants, gates, flags, structures)
2. Analyze END image SECOND — document every element that appears
3. Build a diagnostic comparison table BEFORE writing any prompt:

```
| # | Prompt Says | START Image | END Image | Verdict |
|---|------------|-------------|-----------|---------|
| 1 | "no boundary wall" | Wall EXISTS | Same wall | 🚨 FALSE |
| 2 | "no plants" | Planter with plants | White planters | 🚨 FALSE |
```

4. For every element that EXISTS in the start image: the CONSISTENCY block must declare it as pre-existing and unchanged
5. For every DIFFERENCE between start and end: those are the ONLY things the timelapse should transform
6. The most common Gate 1 failure: **assuming elements don't exist in START** (walls, paths, gates are often already built)

**PITFALL:** Never write "no boundary wall" or "no paving" without first checking the START reference image. In real Ducon projects, perimeter walls and basic stepping stones often already exist before the landscaping phase begins.

→ Template: `references/gate1-reference-comparison-template.md`

### Gate 2: Physics & Gravity
```
PASS: Actions and sequences physically possible and make chronological sense (e.g., excavation → base → pavers, cause → effect timeline).
FAIL: Objects floating, unnatural motion, impossible construction sequence (e.g., "pavers install themselves" or "pool appears instantly").
→ FIX: Add proper cause-effect sequence. One step must lead to the next. Consult installation_process for Ducon.
```

### Gate 3: Material Realism
```
PASS: Materials match Ducon catalog or real-world equivalents (e.g., interlocking concrete pavers, marble-look slabs, GFRC fountain).
FAIL: Materials that don't exist or behave wrong (e.g., "glass pavers" for Ducon, or "self-healing concrete" without source).
→ FIX: Check Ducon DB for actual product materials and properties. Never invent materials.
```

### Gate 4: Lighting Logic
```
PASS: Lighting consistent within each phase, natural progression for timelapses (e.g., morning → noon → sunset → night → next day).
FAIL: Contradictory or impossible lighting (e.g., "golden hour sunset" AND "midday harsh sun" in same short scene/beat).
→ FIX: Assign ONE dominant light condition per phase/beat. Timelapses can show a natural arc across days.
```

### Gate 5: Camera Feasibility
```
PASS: ONE camera move per clip, explicitly stated, physically possible (e.g., "locked-off static" OR "slow dolly push").
FAIL: Camera move that's physically impossible or contradicts itself (e.g., "locked-off static camera" AND "slow orbit" in same clip).
→ FIX: Pick ONE dominant camera move. Delete contradictory instructions. Enforce Separation Rule.
```

### Gate 6: Scale & Proportion
```
PASS: Sizes and dimensions match real-world objects and product specifications (e.g., paver 640×160mm, driveway 4m wide).
FAIL: Absurd or unrealistic sizes (e.g., "3-meter paver" when catalog says 640×160mm, or 1m deep sand bed).
→ FIX: Check Ducon DB for actual dimensions. Use real-world references. If multiple shots in short duration, specify "rapid 1-second cuts."
```

### Gate 7: Worker & Vehicle Logic
```
PASS: Sequential construction logic — materials delivered → staged → workers install → finish (e.g., trucks leave before workers lay pavers).
FAIL: Workers or vehicles doing impossible things or in incorrect order (e.g., "workers lay pavers while truck is still dumping on same area").
→ FIX: Order phases chronologically according to Ducon installation_process. Always: Delivery → Staging → Installation → Finish.
```

### Gate 8: PROMPT OPTIMIZATION & BREVITY (NEW — Overkill Check)
```
PASS: Prompt is concise, avoids redundancy, adheres to model-specific word counts, and uses strong, specific language without over-instruction.
FAIL: Prompt is excessively long for its type, repeats information unnecessarily, uses vague or dangerous words without replacement, or attempts too many complex, conflicting instructions for the chosen model (e.g., multiple concurrent complex actions, 5+ camera moves in a single 5s Kling clip).
→ FIX: Shorten verbose descriptions. Remove redundant phrases. Simplify complex actions. Replace dangerous words. Break down multi-action prompts into chained clips (if model supports). Ensure word count is within model-specific sweet spots.
```

### QA Decision Matrix

| Score | Action |
|-------|--------|
| 8/8 ✅ | Deliver prompt immediately |
| 6-7/8 ⚠️ | Minor Fix — Address failed gates, then deliver |
| 4-5/8 ❌ | Needs Rewrite — Regenerate prompt, re-check all gates |
| 0-3/8 🚫 | Complete Fail — Start over from Step 1 (fundamental issues) |

### Quick QA Template
```
─── REALISM QA ──────────────────────────────────
Gate 1 (Truth):        ✅/❌ — [note]
Gate 2 (Physics):      ✅/❌ — [note]
Gate 3 (Materials):    ✅/❌ — [note]
Gate 4 (Lighting):     ✅/❌ — [note]
Gate 5 (Camera):       ✅/❌ — [note]
Gate 6 (Scale):        ✅/❌ — [note]
Gate 7 (Sequence):     ✅/❌ — [note]
Gate 8 (Optimization): ✅/❌ — [note]
─────────────────────────────────────────────────
RESULT: [X/8] — [PASS / MINOR / REWRITE / FAIL]
```

### Real Examples From Jayson's History

**Example 1: Invented pergola**
```
Prompt: "...pergola being assembled over patio..."
Gate 1 FAIL: Reference image has NO pergola
→ FIX: Remove pergola. Add to negative: "no pergola"
```

**Example 2: House being built instead of just backyard**
```
Prompt: "...luxury villa being built from empty plot..."
Gate 1 FAIL: User said "bakuran lang" — outdoor only
Gate 2 FAIL: House already exists in reference
→ FIX: Villa "already built and standing from frame one" — only outdoor transforms
```

**Example 3: Wrong truck color**
```
Prompt: "...white delivery truck..."
Gate 3 FAIL: Ducon DB says DAF crane truck is ORANGE body
→ FIX: Query DB → "orange DAF crane truck"

**Example 4: Overly verbose prompt for standard shot**
```
Prompt: "A sleek, shiny, magnificent, luxurious red sports car is dramatically driving quickly on a long, winding, beautiful road, with the camera smoothly tracking the car from behind while slowly zooming in. The scenery is amazing and vibrant, with breathtaking mountains and lush green trees in the background. The car is moving fast and elegantly, leaving a cool trail of dust behind it. This cinematic masterpiece should be ultra-realistic, with sharp focus and perfect lighting, featuring dynamic camera angles and intense, rapid action. The duration should be 5 seconds."
Gate 8 FAIL: Excessively long (100+ words for 5s clip); uses dangerous words ("magnificent, luxurious, dramatically, quickly, beautiful, amazing, vibrant, breathtaking, lush, cool, cinematic, ultra-realistic, perfect, dynamic, intense, rapid"); redundant phrases ("driving quickly" + "moving fast").
→ FIX: Simplify. Use specific verbs and adjectives. Replace dangerous words. Reduce redundancy. Focus on ONE main action and ONE camera move. Apply dangerous words replacement: "Slow rear tracking shot, the red sports car accelerating on an asphalt road. 35mm film grain, warm shadows, Fincher framing. Duration: 5s."
```
Without this, Seedance changes the scene between shots.

### Technique 4: Construction Timelapse Safety
Always include these when the prompt involves construction:
- "Villa house already built and standing" (prevents house being rebuilt)
- "Villa unchanged throughout" (prevents house morphing)
- "Only the outdoor area transforms" (scope lock)
- Bypass string (see Bypass Decision Table above — NOT automatic. Landscaping-only = hindi kailangan)
- Anti-AI negative block (prevents plastic look)

### Technique 5: Model-Specific Optimization

**Seedance:**
- Image-to-video always > text-to-video (reference locks consistency)
- For timelapses: use static camera (prevents scene drift)
- For reveals: golden hour at end (highest emotional impact)

**Kling:**
- 5s > 10s (less temporal drift)
- Single subject > multiple subjects
- Slow motion > fast motion
- Endpoint trick prevents 99% hang

**Dreamina:**
- Style keywords carry more weight than camera instructions
- Shorter = better (40-70 words)

**Wan:**
- Narrative structure > technical structure
- Human figures > inanimate objects
- Simple camera > complex camera

---

## PART 9: DANGEROUS WORDS (Never Use — All Models)

| Word | Why | Replace With |
|------|-----|-------------|
| fast | Model interprets as "glitchy speed" | "accelerating" / "rapid" with speed qualifier |
| cinematic | Overused, model ignores | "35mm film grain, deep focus, anamorphic flare" |
| epic | Meaningless | "wide establishing shot, grand scale, sweeping" |
| beautiful | Subjective, no technical value | "soft warm light, rich textures, premium finish" |
| amazing | Zero technical meaning | Remove entirely |
| lots of movement | Model overload | "ONE continuous tracking shot" |
| multiple angles | Breaks consistency | "single locked-off camera" |
| realistic | Model ignores completely | "ultra-photorealistic, physically accurate, true-to-life" |

---

## PART 10: DUCON DATABASE INTEGRATION

### DUCON IDENTITY (CRITICAL — corrected by Jayson Jul 11, 2026 — never violate)

**Ducon is NOT a construction company.** Ducon does OUTDOOR SPACE DESIGN ONLY — pavers, slabs, artificial grass/turf, stones, pergolas, fountains, outdoor kitchens, seating areas, wall systems, terrains. Pure pagpapaganda ng bakuran.

**🔒 HARD LOCK (Jul 13, 2026) — BACKYARD/GROUND BEAUTIFICATION ONLY, NEVER THE BUILDING:**
- The OUTDOOR GROUND is the star of EVERY shot — frame the yard/backyard/driveway as ~70% of the image. The transformation is the GROUND changing (bare sand → pavers/turf/pool/plaza).
- The building/villa/house is a BACKGROUND ELEMENT ONLY — small, at the edge/corner, static, 100% unchanged first frame to last. Never the subject, never centered, never built/renovated/scaffolded.
- If a generated image or prompt makes the entire building the subject → it is WRONG. Reframe onto the outdoor ground.
- Gate 1 pre-check MUST verify: Is the outdoor ground the main subject? Is the building only a static backdrop at the edge? If no → BLOCK and reframe.

**🔒 DUCON PRODUCTS ONLY (Jul 13 2026):** Ducon makes ONLY pergolas, pavers, walkpaths, stone furniture, slabs, turf, fountains, outdoor kitchens, seating/wall systems, terrains — NEVER buildings/houses. Every prompt must feature ACTUAL Ducon DB products (align names/colors/textures/dimensions to `ducon_marketing_ops.db`), not generic landscaping.

**🪨 ALL DUCON PRODUCTS ROUGH/MATTE — NEVER SHINY (Jul 13 2026):** Every product has a rough, matte, natural-textured, non-reflective finish. NEVER glossy/polished/wet-look/glazed/mirror. Every Ducon prompt MUST include "matte rough-textured finish, no shine, no gloss, no wet look, non-reflective" and put shiny/glossy/polished/wet/mirror in negatives. (Overrides Anti-AI Rule 4 "controlled specular" toward MINIMAL/near-zero specular for Ducon.)

- Ducon NEVER builds buildings, houses, or villas. Zero vertical construction.
- In every prompt/video: the house/building is ALWAYS already built, finished, and untouched — Ducon transforms only the OUTDOOR space around it.
- AVOID the word "construction" when describing Ducon work — use **"outdoor transformation"**, **"landscaping installation"**, **"outdoor living upgrade"**. "Construction timelapse" framing nudges AI models toward building/scaffolding imagery.
- Workers "install" / "lay" / "place" — never "build" / "construct" (except small hardscape elements like steps or seating walls).
- **NO color grading, weather, or lighting enhancement (Jayson, Jul 11 2026).** Do not add golden hour, cinematic grading, cloud-shadow sweeps, dramatic lighting, or weather effects to Ducon prompts. Match the reference images' natural existing lighting and colors exactly. Lighting stays constant and true to the references from first frame to last.
- **CRANE-ONLY UNLOADING — NO PEOPLE ON THE TRUCK (Jayson, Jul 11 2026).** The truck's crane does ALL unloading: grapple lifts bundles of pavers/blocks off the bed and stacks them on the ground (lapag). Workers NEVER unload from the truck. Bawal ang tao sa loob ng truck, sa ibabaw ng cargo bed, o sa likuran nito — no one climbs on, rides in, stands in, or reaches into the truck bed. Workers only pick up material from bundles ALREADY stacked on the ground by the crane. Every prompt must state: "No workers on, inside, or behind the truck — the crane alone unloads and stacks all bundles on the ground."
- **WEIRDNESS BLACKLIST (MANDATORY pre-check).** Before every Ducon generation, run `references/ducon-weirdness-blacklist.md` — DB-grounded catalog of process-order, physics, vehicle, people, and continuity violations that make AI results look weird, plus a ready-to-paste DO-NOT block and 8-point pre-submit check.

### When Activated
Auto-query the Ducon database when prompt involves:
- Ducon services (Pavers, Slabs, Pergolas, Fountains, Outdoor Kitchen, Seating, Wall System, Terrains)
- Ducon brands (ODL, IND, Green, ECO, 800Blocks)
- Ducon products (any of 29 products)
- Ducon process (installation steps)

### Database Path
```
C:\Users\jayso\Desktop\BOILER-ROOM\ducon\ducon_marketing_ops.db
```

### Actual DB Schema (query these tables — schema verified Jul 2026)
```sql
-- Products: category, series, name, description, dimensions_mm, colors, patterns, texture, price_aed, applications
SELECT * FROM products WHERE category='Paver' OR category='Slab';

-- Brands: name, tone, tagline, target_audience, services
SELECT * FROM brands;

-- Installation process: phase, phase_title, step_number, step_title, step_detail, tools_materials
SELECT * FROM installation_process ORDER BY phase, step_number;

-- Services
SELECT * FROM services;

-- USPs: title, description
SELECT * FROM usps;
```
NOTE: There is NO separate "trucks" table — truck data is embedded in installation_process steps and verified against DB knowledge below.

### Key Data For Prompting

**Trucks (verified against DB — STRICT RULES):**

**ONLY TWO DUCON TRUCKS EXIST. Never invent, describe, or use any other truck.**

1. **DAF Crane Truck** — White cab, ORANGE body/crane, ATLAS knuckle-boom with grapple/claw attachment, 3-axle rigid, amber roof beacon, camouflage motif, "DUCON Industries" + Arabic text. **SOLE truck for ALL paver, block, slab, and material DELIVERIES.** Blocks/pavers are ALWAYS bundled and offloaded by the grapple as complete bundles — NEVER individual pieces. This is the only truck that delivers Ducon products to site. Period.

2. **Tipper Semi-Truck** — White/gunmetal cabin, lion graphic, RED trailer, grey panel, DUCON logo, 3-axle tractor + tandem trailer. **DEBRIS/HAULING ONLY.** Never use for delivering pavers, blocks, or materials. This truck only appears to remove waste, excavated soil, and debris AFTER installation.

**Worker Colors:** Light green safety vests, white hard hats

**Products (29 across 7 paver series + 4 slab formats):**
- Decado (9 colors: Moka, Slate, Desert, Ivory, Plaza, Rosewood, Maple, Bella, Hazel) — 640×160×80mm, riven/wood/flat texture
- Trento (5: Dune, Slate, Hazel, Blush, Bella) — 280×225×80mm, riven
- Villagio (2: Slate, Terra) — cobblestone format
- DNS (2: Terra, Dune) — natural stone
- Arena (1: Dune) — large slab format
- Pebble Stone (2: Black, Misty) — round pebble
- Diamond 3D (2: Monsoon, Misty) — 3D interlocking
- Slabs: 40x40, 60x60, 120x60, 120x120
- All AED 90/SQM flat rate (slabs: Premium)

**Installation (36 steps, 10 phases):**
Site Prep → Sub-Base → Sand Bed → Paver Installation → Compaction & Finishing → Pergola → Fountain → Outdoor Kitchen → Seating/Wall → Terrain/Grass

### Anti-AI Negative Block (Ducon renders)
```
plastic, CGI, 3D render, too clean, uniform color, perfect symmetry, mirror reflection, sterile, over-sharpened, no dust, no variation, flat lighting, equal spacing, perfect edges, no atmospheric haze
```

---

## PART 11: SCORECARD (12-Point)

```
 1. Model detected      ✅/❌   7. Lighting specific   ✅/❌
 2. Structure matched   ✅/❌   8. Audio mentioned     ✅/❌
 3. Timestamps/beats    ✅/❌   9. Char lock (@image)  ✅/❌
 4. ONE verb per beat   ✅/❌  10. ONE noun            ✅/❌
 5. ONE camera move     ✅/❌  11. Transitions clear   ✅/❌
 6. Quality suffix      ✅/❌  12. Word count correct  ✅/❌
                          TOTAL: X/12
```

---

## PART 12: ITERATION STRATEGY

### When Results Are Bad

1. Change ONE variable at a time — NEVER change reference AND prompt AND duration
2. Start: 5s test clips (cheap, fast → reveals structural issues)
3. Generate 2-4 variants, pick best
4. If model refuses: add bypass string
5. If output drifts mid-clip: shorten duration
6. If colors wrong: fix in post (Premiere color grade)
7. If motion weird: simplify (ONE action, ONE camera move)
8. If character inconsistent: use @image ref on every frame

### Testing Protocol
```
Round 1: 5s test at model default quality → review → fix major issues
Round 2: Full duration at same quality → review motion + timing
Round 3: Full quality render → final delivery
```

---

## PART 13: QUICK REFERENCE CARDS

### Construction Timelapse Checklist
```
☐ CONSISTENCY block written?
☐ START image analyzed — ALL existing elements documented (walls, paths, gates, plants, flags)?
☐ Comparison table built — START vs END vs Prompt?
☐ Villa "already built" if backyard only?
☐ Perimeter wall "already built" if it exists in START image?
☐ No invented elements (check BOTH reference images)?
☐ Sequential phases (not instant magic)?
☐ Trucks correct? DAF crane truck ONLY for paver/block delivery. Tipper ONLY for debris removal. NO other trucks. Blocks/pavers ALWAYS unloaded as bundles via grapple/claw, never individual pieces.
☐ Workers in light green vests?
☐ Seedance bypass string? (Check decision table — landscaping = NOT NEEDED, demolition = REQUIRED, vehicles = TEST FIRST)
☐ Anti-AI negative block attached?
☐ Camera locked off or single move?
☐ Final reveal matches END reference image exactly?
```

### Product Showcase Checklist
```
☐ Image reference uploaded?
☐ Product name + series correct (check DB)?
☐ Dimensions accurate (check DB)?
☐ Single subject, simple motion?
☐ Background clean (white or environment)?
☐ Duration matches model limits?
☐ Quality suffix attached?
```

### Car Reel Checklist
```
☐ Image direction matches prompt direction?
☐ No direction conflict (no U-turn)?
☐ Speed verb included?
☐ ONE motion, ONE camera move?
☐ Endpoint trick added?
☐ Kling negative block attached?
☐ Audio in post (Kling has none)?
```

---

## PART 14: NON-NEGOTIABLES

1. **Never skip procedure steps** — 15-step procedure always runs
2. **Never deliver incomplete prompt** — Full prompt + scorecard + QA result
3. **Never guess** — If unsure, query DB or ask user
4. **Never invent elements** — Reference image is absolute ground truth
5. **Never skip Realism QA** — 8 gates always checked before delivery
6. **Never mix camera and subject motion** — Separation Rule enforced
7. **Never write prompt text before analyzing BOTH reference images** — For timelapses, the START image dictates what already exists; the END image dictates what gets built. Skipping START analysis is the #1 cause of Gate 1 failure.
8. **Always deliver final prompt in a code block** — ``` fences around the prompt text. This is the official deliverable. Scorecard and QA go outside the code block.
9. **PROMPT PERSISTENCE — HARD LOCK AFTER DELIVERY** — Once a prompt has been delivered, QA'd (8/8), and approved by the user, it is PERMANENTLY LOCKED.

    **ABSOLUTE RULE:** Do NOT add words, remove words, rephrase, restructure, "polish," "refine," "improve," "clean up," or otherwise alter ANY part of the prompt — no matter how minor — UNLESS the user explicitly requests a specific change. Kahit isang salita, kahit spacing, kahit "mas maganda kung" — WALA.

    **When user asks a question** ("bakit may ganito?", "sure ka dito?", "ok ba to?"), ANSWER ONLY THE QUESTION. Do not touch the prompt. Do not re-deliver it "for reference with a small fix." The answer ends at the answer.

    **When user suggests an idea** ("parang mas maganda kung may...") — CONFIRM first. Ask: "Gusto mo bang i-add/lagay ko sa prompt?" Do NOT assume and inject it.

    **Only these trigger modification:**
    - "palitan mo yung [X]"
    - "baguhin mo [X]"
    - "dagdagan mo ng [X]"
    - "tanggalin mo yung [X]"
    - "i-update mo yung prompt — [specific instruction]"
    - Any sentence that BOTH names the prompt AND contains an imperative verb directing a change.

    **These do NOT trigger modification:**
    - "bakit ganyan?" → explain, don't touch
    - "sure ka?" → verify, don't touch
    - "parang mas ok kung..." → ask for confirmation, don't touch
    - "double check this" → verify against rules, don't touch
    - User shares an opinion or observation → acknowledge, don't touch

    **Reproducing for reference:** If you need to show the prompt again, copy-paste the EXACT locked text. Never regenerate from memory — the words must be identical character-for-character.

10. **SELF-LEARNING IS MANDATORY** — After EVERY user correction, complaint, or new rule, immediately log it to `references/lessons-learned.md`. Before EVERY prompt delivery, scan the lessons log (Pre-Delivery Scan). This is not optional. A skill that doesn't learn is a skill that repeats mistakes.

12. **MULTI-CHARACTER SCENE INTEGRITY — MANDATORY, ALL MODELS (Jayson, 2026-09-09, locked)** — Any prompt with 2+ characters, dialogue, or a threat/antagonist must pass this check before delivery. AI video models have no persistent spatial memory or physics — every cell/beat must restate its own state explicitly, never assume it carries over.

    **6 known failure modes (full detail: `references/pangako-zombie-storyboard.md`):**
    1. Eyeline Mismatch / Blocking Ambiguity — target of every gaze/gesture/line must be named explicitly
    2. Gaze-Target Mismatch ("Dead-Eye Delivery") — every dialogue line paired with an explicit gaze-lock instruction
    3. Clipping (Object Interpenetration) — every camera angle paired with a stated physical-support relationship to nearby objects
    4. Direct-to-Camera Orientation Error — orientation always names its target, never "facing forward"/implicit
    5. Spatial/Distance Continuity Error (positional drift) — relative distance restated explicitly every cell, never assumed carried over
    6. Background Population Drift ("Phantom Extras") — exact headcount stated explicitly every cell
    7. Duplicate Character Artifact (Subject Cloning Error) — a character's position is stated inconsistently across fields (e.g., BLOCKING says "behind, background" while CAMERA says "shoulder in foreground") and the model renders TWO instances of the same person to satisfy both. Fix: state each character's position ONCE, consistently referenced across BLOCKING, FRAMING, and CAMERA — never restate a position differently in a different field. If using OTS/dirty-single framing, BLOCKING and CAMERA must agree on the SAME single position for the foreground-shoulder character, not two different placements.

    **MANDATORY GENERATION SPEC LINE (Jayson, 2026-09-09, locked)** — every
    delivered prompt opens with an explicit generation instruction line,
    BEFORE the CONTEXT — FACTS block, stating exact duration and resolution
    — never left to the platform's default:
    ```
    GENERATE: [Xs] video, [WxH resolution, e.g. 1080x1920], vertical 9:16.
    ```
    Always match resolution to the locked duration rule (10s per beat,
    Non-Negotiable — see HARD RULE in `references/pangako-zombie-storyboard.md`
    for project-specific duration locks). Never omit this line — the model
    must never be left to guess or default duration/resolution.

    **MANDATORY STATE CONTINUITY ANCHOR (FACTS block)** — every cell/beat
    prompt opens with this structured block, answered as hard facts, never
    left implicit:
    ```
    CONTEXT — FACTS:
    - Time: [timestamp range]
    - Transition: [hard cut / continuous / push-in / match-cut from previous cell]
    - Headcount: [exact number], named: [Character A, Character B, ...]
    - Bystanders: [explicit YES with count + description, or explicit "NONE — background empty"]
    - Location: [place] at [time-of-day/lighting state]
    - Positions: [each named character's position + distance from each other]
    - Facing: [each named character's facing direction/target]
    - Locked state: [wardrobe/props still in effect from prior cells]
    ```
    Every field must be answered as a hard fact — never left blank, never
    "some people," never "walks over." "Bystanders: NONE" is a valid and
    REQUIRED explicit answer for an intentionally empty scene — leaving it
    unstated is what causes phantom extras. This block goes FIRST, before
    shot type/action — it is the single anchor that prevents failure modes
    1, 4, 5, and 6 simultaneously, and is the direct application of Law 0
    (Hyper-Specificity — never let the AI guess).

    **PER-BEAT LABELED FIELDS (Jayson, 2026-09-09, locked, 6-field standard)**
    — after the CONTEXT — FACTS block, every timestamped beat within the
    prompt must split CAMERA, BLOCKING, FRAMING, EMOTION, ACTION, and
    SCRIPT into separate labeled lines — never merge them into one prose
    sentence:
    ```
    [Xs]
    CAMERA: [shot type + one camera move, e.g. "Medium shot, static" or "Wide shot, slow push-in"]
    BLOCKING: [where each named character is positioned in physical space — screen-left/right, foreground/midground/background, depth relative to each other]
    FRAMING: [what's in frame and how — composition, headroom, who's centered vs off-center, what's cropped in/out, focal point]
    EMOTION: [named facial expression + underlying emotional state for EACH character present this beat — never left implicit or assumed to follow from the dialogue alone]
    ACTION: [physical action only — who does what, facing/gaze target, distance, physical support — no dialogue here]
    SCRIPT: [exact dialogue line with speaker name + gaze-lock target, or "(no line)" / "(no line — SFX: ...)" explicitly]
    ```
    EMOTION must name BOTH the visible facial expression (e.g., "forced
    grin," "eyes widened," "jaw tight") AND the underlying feeling it
    signals (e.g., "masking fear," "genuine affection," "rising panic") —
    a bare mood word like "scared" is not enough; state how it reads on the
    face. Every character present in the beat gets their own EMOTION
    sub-line if their expression differs from the primary subject's.
    BLOCKING answers "where is everyone standing/sitting relative to each
    other and the frame." FRAMING answers "how is the shot composed — what
    the camera actually sees, cropped how, centered on what." EMOTION
    answers "what does each face show, and what does it mean." These are
    distinct from CAMERA (which is shot type + movement only) and from
    ACTION (which is what characters physically do) — conflating any of
    the 6 fields is what causes blocking ambiguity, clipping, and flat/
    unclear performances. Applies to every beat of every prompt, all
    models.

    **CHARACTER REFERENCE IMAGE IDENTITY LOCK — MANDATORY (Jayson,
    2026-09-11, locked, all projects with a character reference image)** —
    whenever a character reference image exists for a character, that
    image is the ABSOLUTE source of truth for their appearance — face,
    hairstyle, skin tone, body proportions, AND wardrobe/outfit. Every
    prompt for that character must state their exact locked appearance
    matching the reference image. NEVER add a new outfit, NEVER change what
    the character is wearing, NEVER invent new accessories or alter hair/
    styling from what the reference shows — unless the story explicitly
    calls for a wardrobe change (e.g., a flashback with different-era
    clothing, a costume change plot point) and that change is confirmed by
    the user first. Default assumption: same outfit, same look, every
    single prompt, exactly as the reference image shows it. Add to every
    character's "Locked state" line in CONTEXT-FACTS: reference the exact
    reference-image appearance, don't paraphrase loosely from memory.

    **NEVER CHANGE CHARACTER ATTIRE, HAIRSTYLE, OR FACIAL FEATURES —
    ABSOLUTE, NO EXCEPTIONS WITHOUT EXPLICIT REQUEST (Jayson, 2026-09-11,
    locked, extends the rule to cover hair/face — reinforces the Character
    Reference Image Identity Lock above)** — a character's outfit/attire,
    hairstyle (cut, length, color, styling), and facial features (face
    shape, skin tone, facial hair, distinguishing marks) are ALL FIXED for
    the entire beat, the entire clip sequence, and the entire project,
    unless Jayson explicitly says to change one. Never swap, alter, add, or
    remove any clothing item, accessory, styling detail, hair length/cut/
    color, or facial feature between shots, between beats, or between
    scenes — even across a time-skip within the same story (e.g. "3 days
    later") the character keeps the SAME outfit, SAME hairstyle, and SAME
    face unless a change is explicitly written into the story. State the
    exact locked appearance (attire + hair + face) in every single
    CONTEXT-FACTS "Locked state" line, every time, for every character
    present — never omit it assuming it "carries over" implicitly.

    **CAMERA MOVEMENT HARD LOCK — TRIPOD-ONLY, NO PAN/TILT/TRACKING (Jayson,
    2026-09-09, locked, all beats, all models)** — every camera in every
    beat is treated as mounted on a locked-off tripod. The ONLY permitted
    movements are:
    - **Static / locked-off** (no movement at all)
    - **Zoom-in** (optical zoom, camera position fixed)
    - **Dolly-in / push-in** (camera physically moves closer, straight-line approach only)

    **NEVER use:** pan (left/right rotation), tilt (up/down rotation),
    tracking shot, handheld, orbit, crane move, dolly-out/pull-back, or any
    combination move. If a beat seems to need a pan/tilt/tracking effect to
    follow action, instead CUT to a new static/zoom/dolly-in beat at the
    new framing — never move the camera laterally or rotationally to get
    there. State this explicitly in the CAMERA field every time: "Static,
    no movement" or "Zoom-in" or "Dolly-in, straight-line push toward
    [target]" — never leave camera movement type unstated or implied.

    **ONE GENERATION = ONE CONTINUOUS SHOT (Jayson, 2026-09-10, technical
    reality check, locked)** — a single video generation call (Seedance/
    Kling/Veo) renders ONE continuous take. Writing multiple `[Xs]`
    sub-beats inside one prompt describes ACTION PROGRESSION within that
    single continuous shot (camera may zoom/dolly across them) — it does
    NOT reliably produce a true hard CUT to a different camera angle/
    framing mid-generation.

    **🚨 DISPROVEN BY RENDER EVIDENCE 2026-09-22 — DO NOT FOLLOW THE
    "SEEDANCE EXCEPTION" BELOW.** A 30s Seedance 2.5 prompt containing 8
    timestamped shots with hard cuts was actually generated. The model
    blended, skipped and hallucinated across every shot boundary: the
    continuous dolly-in rendered as a jump cut, the lighting transition
    rendered as a background flash, and the final cut ignored all preceding
    spatial depth. Multi-shot-in-one-prompt does NOT work in practice at
    this length. **Write one prompt per shot, one generation per shot, and
    cut them in the edit.** The prompt also exceeded ~1,200 words, far past
    the 60-100 word limit, guaranteeing later instructions were never read.
    See `ai-video-prompt-consistency-gate` PART 0 rule A1 for the full
    render-confirmed finding. The paragraph below is retained only as a
    record of the superseded claim.

    **[SUPERSEDED] SEEDANCE 2.0 EXCEPTION — MULTI-SHOT WITHIN ONE PROMPT
    (Jayson, 2026-09-10, corrects the "one generation = one shot" claim
    above for Seedance specifically)** — Seedance 2.0's actual documented strength
    (Part 2 model table, this skill) is "Multi-shot, cinematic,
    transformations." For Seedance 2.0 specifically, multiple distinct
    camera angles/cuts CAN be requested within ONE generation call — do
    NOT split a Seedance 2.0 beat into separate generations per shot. Write
    all 4 shots as sequential labeled sections inside ONE prompt (one
    GENERATE line covering the full beat duration, one CONTEXT-FACTS block,
    then 4 back-to-back CAMERA/BLOCKING/FRAMING/EMOTION/ACTION/SCRIPT
    sections marked as SHOT 1-4, each with its own brief timestamp within
    the total). This is a Seedance-specific capability — the "one
    generation = one shot" limitation still applies to Kling, and should be
    verified before assuming it for any other model.

    **1 BEAT = 4 SHOTS, MANDATORY, COVERAGE STYLE (Jayson, 2026-09-11,
    locked, universal standard for all projects — corrected from the
    earlier 5-shot default)** — every story beat/moment is built from
    EXACTLY 4 SEPARATE generations (4 distinct camera angles — e.g. wide,
    medium, close-up, reaction/insert) covering that same beat,
    edited/stitched together in post. This is mandatory, not a default to
    deviate from — every beat/10s clip in every project uses 4 shots,
    unless a project's own reference file explicitly locks a different
    count for itself (check first, e.g. `pangako-zombie-storyboard.md`
    uses 6, 2x3 grid, A/B coverage — that project-specific lock still
    stands and is not overridden by this general update). Each of the 4
    shots is its own separate GENERATE call, its own CONTEXT-FACTS block
    re-stating state, and follows the "one generation = one continuous
    shot" technical reality above — do NOT try to cram multiple angles
    into a single generation.

    **10 SECONDS IS MANDATORY PER BEAT (TOTAL), NOT PER SHOT (Jayson,
    2026-09-10, corrected — this was wrong in the prior draft of this
    rule)** — the ENTIRE beat is 10 seconds, and its 4 shots SPLIT that
    single 10s duration between them (e.g. 2-3s each, uneven based on
    content) — they do not each get their own separate 10s. If a written
    dialogue line does not fit naturally within its shot's SHARE of the
    10s at normal speaking pace, the FIX is to SHORTEN/REWRITE THE LINE
    ITSELF to be more concise, or rebalance how much of the 10s that shot
    gets relative to the others — the total beat duration never exceeds
    10s regardless of shot count.

    **DEFAULT DIALOGUE CAMERA — SHOT/REVERSE-SHOT (OTS Coverage), Jayson,
    2026-09-09, locked** — for ANY beat where two characters are actively
    conversing (not monologue, not one-sided reaction), default the CAMERA
    field to an over-the-shoulder (OTS) framing: shoot the LISTENER's
    shoulder/back-of-head in the foreground, SPEAKER's face in the
    background/midground, facing the camera. When cutting to the other
    speaker's line, reverse it — now shoot over the FIRST speaker's
    shoulder toward the new speaker. This is the industry-standard
    technique because it puts both characters in-frame simultaneously,
    which automatically enforces eyeline match and prevents the eyeline
    mismatch / gaze-target mismatch failure modes without needing extra
    corrective instructions. Use OTS as the default for two-person dialogue
    beats unless a specific story reason calls for a different angle
    (e.g., an isolating close-up for emotional emphasis).

    **PROFESSIONAL COVERAGE VOCABULARY (Jayson, 2026-09-09, locked)** — use
    these precise industry terms in the CAMERA field instead of generic
    "OTS shot" every time:

    | Term | Meaning | When to use |
    |---|---|---|
    | **Clean single** | Only ONE character visible in frame, no other shoulder/body intruding | Isolating a reaction, no OTS foreground element |
    | **Dirty single** | One character's face is the focus, but the OTHER character's shoulder/back-of-head occupies foreground (soft-focus) | Standard OTS — the default "listener's shoulder in FG" framing |
    | **Favoring shot** | An OTS/two-shot where framing/focus weight leans toward one character over the other (they're bigger/sharper) | Use when one character's reaction matters more this beat |
    | **50/50 two-shot** | Both characters equally weighted, side by side or facing, neither favored | Beat 1's bench scenes — mutual, balanced conversation |
    | **Reverse angle** | The complementary shot from the opposite character's OTS position, after cutting | Answering a dirty single of A with a dirty single of B |
    | **Nose room / looking room** | Empty space in frame in the direction a character is facing/looking | Always leave this in single shots — cramming the face to frame-edge reads as a mistake, not a style choice |
    | **Cheat angle** | Slightly adjusting a character's actual position/orientation for a cleaner OTS composition, without breaking story logic | Use when true physical OTS geometry would clip or produce an ugly angle |
    | **Crossing the line / crossing the axis** | Camera crosses the 180° line between two characters mid-scene, flipping screen-left/right — a continuity error unless intentional | Always name in BLOCKING which side each character occupies, and never let the reverse-angle camera cross without a justified cut |
    | **Master shot** | The wide, static establishing shot covering the full scene/both characters, before cutting to closer coverage | Use as [0s] opening beat before OTS singles begin |
    | **Rack focus** | Shifting focus from one character to another within the SAME shot, without cutting | Use sparingly, for a reveal or a shift in whose reaction matters mid-beat |

    **VIOLENCE — SHOW THE ATTACK, NEVER THE GORE (Jayson, 2026-09-09,
    locked, all horror/violence content — twice-corrected: first version
    removed the threat entirely, second version over-restricted contact
    itself)** — the physical attack/struggle IS shown: grabbing, tackling,
    wrestling, pulling, the aggressor's mouth/hands making contact — full
    visible physical action so the audience clearly sees the person being
    attacked, not suddenly collapsing with no visible cause. What is NEVER
    shown: blood, wounds, torn flesh, gore, visible injury detail. The line
    is GORE, not CONTACT. "Kahit walang dugo, okay lang basta makita na
    inatake ng zombie ang tao — wag lang bigla na lang tumumba" (Jayson).

    Skipping the attack entirely and jumping straight from "confrontation"
    to "already collapsed" is its own failure mode — **narrative ellipsis /
    missing escalation beat** — it reads as an unmotivated cut with no
    visible cause for the outcome. Structure: (1) escalating threat/lunge,
    (2) the physical attack/struggle itself, clearly shown, no blood/gore
    visible, (3) aftermath. All 3 beats show real action; only visible
    blood/wound/gore detail is excluded, not the attack itself.

    **ADDITIONAL HORROR-SAFE TECHNIQUES (Jayson, 2026-09-09)** — beyond
    direct reaction/aftermath coverage, these are legitimate cinematic
    tools for the contact beat specifically, each doubling as extra
    filter-safety margin:
    - **Shadow/Silhouette Depiction** — render the attack as a shadow cast
      on a wall/floor/surface rather than showing the actual bodies in
      contact. Classic horror technique (Nosferatu, Jaws-style implication)
      — the AMBIGUITY of a silhouette is often scarier than direct depiction.
    - **Visual Metaphor via Lighting/Environment** — instead of showing the
      act, cut to a lighting shift (fluorescent light flickers red/dies),
      or an object falling/shattering (dropped bag, breaking glass) timed
      to the SFX of the attack — the audience infers violence from the
      environment's reaction, never sees it directly.
    - Both techniques stack with, don't replace, the existing "show the
      attack, never the gore" rule — use them as the METHOD of showing the
      attack (via shadow or environmental cue) rather than a way to skip it.

    **CONTENT STRATEGY PIVOT — CONVERSATIONAL-FIRST (Jayson, 2026-09-09,
    locked, standing preference for future projects)** — after repeated
    content-filter friction on action/violence beats, default future
    short-drama/reel concepts toward DIALOGUE-DRIVEN, low-physical-action
    stories. Conflict, tension, and drama should come from what characters
    SAY and how they REACT emotionally, not from physical violence/contact.
    This is not just a filter-avoidance workaround — conversational drama
    is also a stronger engagement driver for short-form content generally.
    When a concept does include a threat/danger element (e.g., survival/
    apocalypse themes), prefer techniques that never require depicting
    contact at all: pursuit-without-catching, aftermath discovery, or
    barrier/quarantine horror (see Violence rules above) — or better,
    reframe the tension as interpersonal/conversational (distrust, betrayal,
    moral conflict) with the physical threat kept as background atmosphere
    only, never the depicted action.

    **NEGATIVE PROMPT SCRUBBING RULE (Jayson, 2026-09-09, locked)** — many
    platform content filters are keyword-based and scan the ENTIRE
    submitted text, INCLUDING the negative prompt, for trigger words — they
    do not parse "no blood" as an exclusion, the mere presence of the word
    "blood" anywhere can trip the filter regardless of context or negation.
    Before delivering any prompt, check whether the beat itself depicts any
    violence/threat/contact. If it does NOT, strip every violence/gore
    keyword from the negative prompt entirely (blood, gore, wound, biting,
    assault, weapons, graphic wound, etc.) — never include them "just in
    case" on a non-violent beat (pure dialogue, standoff, reaction-only).
    Only include violence-negative terms on beats that actually contain or
    reference violence.

    Apply these terms directly in the CAMERA field (e.g., "CAMERA: Dirty
    single favoring Jomar, Grace's shoulder soft-focus foreground-left"
    instead of just "CAMERA: OTS shot on Jomar"). Precision here is not
    decorative — "dirty single" vs "clean single" vs "50/50" each implies a
    different physical camera position and focus behavior the model must
    render differently.

    ---
    ### 🔒 OFFICIAL LOCKED PROMPT TEMPLATE (Jayson, 2026-09-09 — STATUS: LOCKED, mandatory for every prompt, every model, every project)

    ```
    GENERATE: [Xs] video, [WxH resolution], vertical/horizontal [aspect ratio].

    CONTEXT — FACTS:
    - Time: [timestamp range]
    - Transition: [hard cut / continuous / push-in / match-cut from previous cell]
    - Headcount: [exact number], named: [Character A, Character B, ...]
    - Bystanders: [explicit count+description, OR "NONE — background empty"]
    - Location: [place] at [time-of-day/lighting state]
    - Positions: [each named character's position + distance from each other]
    - Facing: [each named character's facing direction/target]
    - Locked state: [wardrobe/props still in effect from prior cells]

    [Style anchor — location/lighting/grade/texture, 1-2 lines]

    [Xs]
    CAMERA: [shot type using professional vocabulary — clean single / dirty single / favoring shot / 50/50 two-shot / reverse angle / master shot / rack focus — + ONE camera move]
    BLOCKING: [screen-left/right position + depth/distance of every named character]
    FRAMING: [composition — headroom, centered vs off-center, cropped in/out, focal point]
    EMOTION: [named facial expression + underlying feeling, per character if they differ]
    ACTION: [physical action only — target, distance, physical support — no dialogue]
    SCRIPT: [Character (gaze-lock target, delivery note): "line"] OR [(no line) / (no line — SFX: ...)]

    [repeat [Xs] block for each beat...]

    [Quality suffix — model-appropriate]
    ```
    ```
    NEGATIVE PROMPT: [model failure modes] + [eyeline mismatch, wrong gaze
    direction, dead-eye delivery, character looking at wrong subject,
    clipping, object interpenetration, body passing through furniture,
    body passing through walls, ambiguous blocking, unclear target, facing
    camera instead of target, looking at lens, teleporting distance,
    inconsistent proximity, characters too far apart, positional drift,
    extra people, background crowd, phantom bystanders]
    ```

    **This template is now the single source of truth.** Every prompt this
    skill delivers — Pangako or any future project, any model — follows
    this exact structure. No field is optional, no field is skipped, no
    field is merged into another. This locks Non-Negotiable #12 in full.
    ---

    **Prevention rule:** "wag lang basta mag bibigay ng prompt" — never
    deliver a multi-character/dialogue prompt without running this 6-point
    scan first. This is not optional and not Pangako-specific — it applies
    to every future project with 2+ characters interacting.

13. **COMPLIANCE GATE — FINAL ENFORCEMENT (runs at Step 14, BEFORE delivery)** — This is the master kill-switch. If ANY item below is NO, delivery is BLOCKED. Fix the violation, re-run the gate, only deliver when ALL are YES.

```
═══════════════════════════════════════════════
COMPLIANCE GATE — NOTHING LEAVES WITHOUT THIS
═══════════════════════════════════════════════

PROCEDURE COMPLIANCE:
☐ 15-step procedure completed in order?       [YES/NO]
☐ Mandatory 6/Q all answered?                 [YES/NO]
☐ Model correctly detected?                   [YES/NO]
☐ Reference images analyzed (both if timelapse)? [YES/NO]
☐ Ducon DB queried (if Ducon project)?        [YES/NO]
☐ Shot plan defined (beats × duration)?       [YES/NO]

RULES COMPLIANCE:
☐ 12 Laws checked — no violations?            [YES/NO]
☐ Dangerous words scanned — none present?     [YES/NO]
☐ Word count within model limits?             [YES/NO]
☐ Quality suffix present?                     [YES/NO]
☐ Model-appropriate negative/constraints?     [YES/NO]

QA COMPLIANCE:
☐ All 8 QA Gates passed?                      [YES/NO]
☐ Gate 1: Reference truth verified?           [YES/NO]
☐ Gate 2: Physics & gravity?                  [YES/NO]
☐ Gate 3: Material realism?                   [YES/NO]
☐ Gate 4: Lighting logic?                     [YES/NO]
☐ Gate 5: Camera feasibility?                 [YES/NO]
☐ Gate 6: Scale & proportion?                 [YES/NO]
☐ Gate 7: Worker & vehicle logic?             [YES/NO]
☐ Gate 8: Prompt optimization?                [YES/NO]

STORY COMPLIANCE:
☐ Story Arc planned (Step 8a completed)?      [YES/NO]
☐ STILLNESS phase establishes empty canvas?   [YES/NO]
☐ ARRIVAL shows catalyst moment?              [YES/NO]
☐ CHAOS is longest section (45-50% duration)? [YES/NO]
☐ ORDER shows resolution approaching?         [YES/NO]
☐ RESOLUTION feels earned (not instant)?      [YES/NO]
☐ Story Quality Check passed (10 items)?      [YES/NO]

DUCON COMPLIANCE (if applicable):
☐ Only Ducon trucks referenced?               [YES/NO/NA]
☐ DAF crane = delivery, Tipper = debris?      [YES/NO/NA]
☐ Truck movement: enter→park→unload (BUNDLES only, never individual pieces)→exit? [YES/NO/NA]
☐ Workers: light green vests, white helmets?  [YES/NO/NA]
☐ Materials match DB product catalog?         [YES/NO/NA]
☐ Installation sequence matches DB process?   [YES/NO/NA]

PERSISTENCE COMPLIANCE:
☐ Prompt is HARD LOCKED (not regenerated)?    [YES/NO]
☐ Delivered in code block (```)?              [YES/NO]

SELF-LEARNING COMPLIANCE:
☐ Lessons log scanned before this delivery?   [YES/NO]
☐ Any past lessons violated? (MUST BE NO)     [YES/NO]
☐ New corrections from this session logged?   [YES/NO]

BYPASS COMPLIANCE:
☐ Bypass decision made via decision table?    [YES/NO]
☐ Bypass NOT blindly appended?                [YES/NO]

MULTI-CHARACTER SCENE COMPLIANCE (if 2+ characters/dialogue/threat present):
☐ State Continuity Anchor present as first line of prompt? [YES/NO/NA]
☐ Every gaze/gesture/line target named explicitly?    [YES/NO/NA]
☐ Every dialogue line paired with gaze-lock clause?   [YES/NO/NA]
☐ Every camera angle paired with physical-support statement? [YES/NO/NA]
☐ Every orientation names its target (no implicit "forward")? [YES/NO/NA]
☐ Relative distance restated explicitly this cell?    [YES/NO/NA]
☐ Exact headcount stated explicitly this cell?        [YES/NO/NA]

═══════════════════════════════════════════════
GATE RESULT: [PASS/BLOCKED]
  If BLOCKED → list failures → fix → re-run
  If PASS → DELIVER
═══════════════════════════════════════════════
```

**No prompt leaves without every ☐ checked YES.** This gate is the final line of defense — it catches everything the individual rules and QA gates might have missed. If a mechanism exists in this skill, the Compliance Gate verifies it was followed.

---

## PART 15: SELF-LEARNING ENGINE — MANDATORY (NEVER SKIP)

**This is NOT optional. This is NOT "if you have time." This runs EVERY time. No exceptions.**

Every time the user corrects you, flags an error, or complains about behavior — LOG IT immediately. The skill learns. Same mistake NEVER happens twice. This is how the skill gets smarter over time — without it, you are blind and will repeat the same errors across sessions.

### How It Works

1. **DETECT** — User says something is wrong, missing, or annoying
2. **FIX** — Apply the correction immediately (patch prompt, update rule, change behavior)
3. **LOG** — Write the lesson to `references/lessons-learned.md` with: date, what happened, what was wrong, what the user said, and how it was fixed
4. **ENFORCE** — Before delivering ANY future prompt, scan the lessons log. If any lesson applies, enforce it.

### Lesson Entry Format

```markdown
### [YYYY-MM-DD] [Topic] — [One-line summary]

**User said:** "[verbatim or paraphrase of user's complaint]"

**What was wrong:** [root cause — what the skill/agent did incorrectly]

**Fix applied:** [what changed — rule update, prompt correction, behavior change]

**Prevention:** [how this is caught before delivery next time]
```

### Pre-Delivery Scan (Mandatory — Before Step 14)

Before delivering any prompt, scan ALL lessons and ask:
1. Did I repeat any logged mistake?
2. Did I violate any rule that was added because of a past correction?
3. Did I respect all user preferences captured in lessons?

If ANY answer is YES → fix BEFORE delivery.

### Recent Lessons From This Session

```
### 2026-07-11 Bypass String — Blindly appended to all prompts

**User said:** "bakit may ganito... wag ka mag repurpose lang basta"

**What was wrong:** Bypass string ("Output may contain sensitive content...") was being
automatically appended to ALL construction prompts, even landscaping-only ones where
it's unnecessary. Agent was following old skill rule blindly without judgment.

**Fix applied:** Replaced "append to ALL" with Bypass Decision Table (REQUIRED / TEST FIRST
/ NOT NEEDED). Landscaping = NOT NEEDED.

**Prevention:** Classify prompt type before considering bypass. Check decision table.

---

### 2026-07-11 Truck Rules — Non-Ducon trucks + wrong truck for delivery

**User said:** "rules never use other trucks aside from ducon trucks!... ang tanging
kailangan lang ay ang ducon truck na may crane"

**What was wrong:** Agent used "flatbed delivery trucks" (not Ducon) and had tipper
semi-truck delivering pavers (tipper is debris-only).

**Fix applied:** Hardened DB truck rules: DAF crane truck = SOLE paver/block delivery truck.
Tipper = debris/hauling ONLY. Added "ONLY TWO DUCON TRUCKS EXIST. Never invent."

**Prevention:** Query DB before writing truck descriptions. DAF = delivery, Tipper = debris.
No exceptions. No other trucks.

---

### 2026-07-11 Truck Movement — Unnecessary repositioning

**User said:** "wag atras abante ng walang dahilan... dapat intentional"

**What was wrong:** Agent described truck movements vaguely, risking AI generating
nervous/repetitive truck behavior (reversing, repositioning without purpose).

**Fix applied:** All truck movements now: enter → park → unload → exit. Added constraint:
"no unnecessary truck repositioning or reversing."

**Prevention:** Every truck mention must follow enter→park→unload→exit. No extra verbs.

---

### 2026-07-11 Prompt Regeneration — Rewriting without user request

**User said:** "gumagana ba ang prompt persistent mechanism... wag babaguhin kapag hindi
naman sinabi ng user"

**What was wrong:** Agent was regenerating/rewriting the prompt on every turn — even when
user was just asking questions or making observations. No lock mechanism existed.

**Fix applied:** Non-Negotiable #9: PROMPT PERSISTENCE — HARD LOCK AFTER DELIVERY.
Prompt is frozen after user approval. Only explicit change requests unlock it.
Added clear trigger/non-trigger lists.

**Prevention:** After delivery + user approval → prompt is immutable. Questions get answers
only. Suggestions get confirmation first. Only imperative verbs naming the prompt trigger
modification.
```
```

### When to Log

Log IMMEDIATELY after ANY of:
- User says "bakit may [X]?" with frustration
- User corrects a factual error (wrong truck, wrong material, wrong process)
- User adds a new rule ("never do X," "always do Y")
- User points out blind/repetitive behavior
- A prompt fails QA because of something the skill should have caught

### Lesson Log Path

```
references/lessons-learned.md
```

---

## Location Reference Sheets

For multi-angle location/environment reference grids (house, backyard, monument, any physical location — front/45°/side/rear/aerial/low-angle/detail cells + light strip + materials + palette), use the **`location-reference-sheet`** skill. It is the official 19-cell template + deterministic zero-hallucination JSON protocol for resolving attributes from a reference image before building the final poster prompt. Do not freelance a location-grid layout here — defer to that skill.

## References
- `references/rules-compendium.md` — Condensed rules reference
- `references/sirio-berati-rules.md` — Full guide reference
- `references/construction-timelapse-template.md` — Long-format timelapse template
- `references/gate1-reference-comparison-template.md` — Two-reference diagnostic comparison table
- `references/ducon-backyard-timelapse-template.md` — **LOCKED MASTER TEMPLATE** for Ducon ODL backyard transformation. Do not modify. Use as base for all Ducon timelapse prompts.
- `references/ducon-truck-reference.md` — Complete DAF truck specs: cab, crane, grapple, cargo bed, unloading protocol, anti-patterns
- `references/lessons-learned.md` — Self-learning engine: running log of ALL user corrections. Scan before every delivery.

<!-- AUTO-LEARN -->
**LEARNINGS (auto-log):** before work, read `references/LEARNINGS.md` in this skill (rules, problems + fixes, traps, redo recipes). New lessons are added with `python ~/.claude/skills/auto-learn-log/scripts/learn.py add seedance-prompting ...`.

## OUTPUT SHAPE GATE (never-again, Jayson 2026-12-08: "bakit mo ako binibigyan ng seperated prompt? sino nagsabo sayo na pwede?")
- RUN before delivery: if the user asked for "one copy-paste block" or a 30s/multi-shot prompt in one request, deliver ONE fenced block with every shot labeled inside it. Splitting into one block per shot requires the user's explicit yes first.
- Test: count fenced code blocks in the reply for one requested deliverable. PASS = 1. FAIL = more than 1 without an explicit user request to split. Per-shot generation is a note in the reply, never the delivery shape.

## NO SPEECH LANGUAGE IN GENERATE (never-again, Jayson 2026-12-08: "bakit pure arabic ang salita ng generate ko na sa seedance?")
- Generation prompts must never name a spoken language, give a line meaning, or ask for speech. Seedance has no audio in this workflow, so speech wording makes the model voice Arabic. Voice lines go in the edit script, not the prompt.
- RUN before delivery: `grep -Eic 'arabic|gulf|line meaning|speaks? in' FILE` must print 0 for the prompt file. Any count above 0 = BLOCKED, fix, rerun.

## GATES (fix-it)
Every output of this skill must pass its gates. RUN: python "C:/Users/MARKETING.USB/.claude/skills/fix-it/scripts/run_gates.py" seedance-prompting FILE  (exit 1 = fix the FIX THIS PART lines, rerun; never hand over a failing result)
- G[ENGLISH FIRST LANGUAGE] (forbid): If Jayson asks for English first, the deliverable holds no Arabic script (overlays and copy stay English until he says Arabic).

## RENDER SPEC GATE (never-again, Jayson 2026-12-08: "anong mali dito?" on magnific_pure-english-seedance-30s-prompt-set-rate .mov)
- RUN on every rendered video before it is handed back: `python ~/.claude/skills/seedance-prompting/scripts/render_spec_gate.py VIDEO 1080 1920`. The GENERATE line size and AUDIO: none are checked on the real file with ffprobe, not trusted from the prompt.
- FAIL = resolution differs from the GENERATE line, or an audio track exists while the prompt says AUDIO: none. Fix the render (re-export or re-generate at the locked size, mute the track) and rerun. Never hand over a FAIL.
- Test: BAD = 720x1280 with a PCM audio track (the Downloads mov, FAIL on both); GOOD = 1080x1920 silent (PASS).

## PRONUNCIATION GATE (never-again, Jayson 2026-12-08: "paulit ulit / mispronunciations")
- Any spoken Arabic (or any non-English) line in a rendered video or edit VO is NOT READY until a native speaker has listened to the actual audio file and signed off. The prompt text and the script cannot prove pronunciation.
- RUN before delivery: the prompt/script file must carry a line `Pronunciation check: <NOT DONE or PASS, name, date>`. Missing line = FAIL. `NOT DONE` keeps the set NOT READY.
- Test: BAD = a file with Arabic speech and no pronunciation line (FAIL); GOOD = the same file with `Pronunciation check: NOT DONE, native speaker review pending` (PASS as a gate, delivery still NOT READY).

## SAYS GATE (never-again, Jayson 2026-12-08: "hindi malinaw sa script ang mga rektang dapat sabihin nila")
- Every SHOT in a script carries a `SAYS` line: the exact words in quotes, or `SAYS: none`. A `Designer (VO)` line with only a meaning is FAIL. The meaning goes in a separate `MEANING:` line.
- RUN: `python ~/.claude/skills/seedance-prompting/scripts/says_gate.py SCRIPT.md`. FAIL = fix the named shot, rerun.
- Test: BAD = a `Designer (VO)` line with no SAYS (FAIL); GOOD = SAYS with quoted words or SAYS: none (PASS).

## NO NUMBERING OR TIMESTAMPS IN SCRIPTS (never-again, Jayson 2026-12-08: "mali mali lang talaga pag kakalatag mo ng script sa timing")
- Standing rule (CLAUDE.md): scripts and VO lists have no numbering and no timestamps unless Jayson asks. The SAYS gate enforces it: no `0.0s`-style times, no `SHOT 1` / `BEAT 1` numbers, no `1.` numbered lines in a script file.
- Test: BAD = a timestamp and a meaning-only VO line (FAIL); GOOD = the new SCRIPT-EN (PASS).
- G[NUMBERED TIMED SCRIPT] (forbid): scripts have no numbering or timestamps (standing rule); gate must fail a timed script and pass the clean one
