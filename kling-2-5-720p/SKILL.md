---
name: kling-2-5-720p
description: >
  Complete operating manual for Kling 2.5 Turbo Standard (720p) — Jayson's
  locked video model on Freepik. Specs, hard limits, the full motion/direction
  failure catalog, the conflict-free image+prompt system, prompt formula,
  negative-prompt block, a troubleshooting table, the locked "One-Team
  Transformation" 13-beat Ducon narrative template (Section 8m), and the
  mandatory Magnific-Space-only workflow rule (Section 0 — no manual/ad-hoc
  generation, everything runs through Space MCP tools). Auto-trigger on any
  Kling 2.5 video task, Method 1 reel build, image-to-video prompt, or a
  Ducon "one team / start to finish" reel request.
---

# KLING 2.5 TURBO STANDARD (720p) — OPERATING MANUAL

This is the model Jayson actually uses: Kling 2.5 Turbo **Standard** tier on
Freepik, **720p**. Not Pro, not 1080p, not 2.6. Every prompt, every reel build,
every image-to-video job runs through the rules in this file.

When the user mentions Kling, a car reel, Method 1, or hands an image to animate,
apply this skill without being asked.

---

## 0. MANDATORY WORKFLOW — EVERYTHING RUNS INSIDE A MAGNIFIC SPACE (LOCKED, 2026-09-04, Jayson explicit)

**No manual/ad-hoc generation.** Every image and video call in this skill —
character sheets, location sheets, storyboard grids, individual Kling clips,
chained sequences, the full 8m 13-beat template — is executed through the
**Magnific MCP's Space tools**, not as standalone one-off calls.

**Jayson's own words:** "wala kang ibang gagawin kungi sa space ka gagawa.
gamit ang mcp. hindi ka gagawa mano mano.. lahat sa space" — nothing else,
work happens in the Space, use the MCP, never do it by hand, everything
goes through the Space.

### What this means in practice

- Build/extend the project's **Space** first (`spaces_create` /
  `spaces_show` / `spaces_state` / `spaces_get_nodes`) before generating
  anything — the Space is the working canvas/node-graph, not a single
  disconnected `images_generate` or `video_generate` call.
- Add prompts, references, and generation nodes to the Space
  (`spaces_edit`, `spaces_add_creations`) rather than firing
  `images_generate`/`video_generate` directly in isolation.
- Execute generation through `spaces_run` / `spaces_run_status`, and check
  cost before running with `simulate_spaces` / `simulate_cost` per the
  existing Line Producer budget-gate discipline already locked elsewhere in
  the Ducon pipeline.
- Chained Kling sequences (Section 4 rule 7, Section 8j's cross-clip
  consistency, the 8m template's 13 beats) are chained AS NODES inside one
  Space — not as separate untracked tool calls — so references, Canonical
  Description Blocks, and prior-clip end-states stay attached to the
  project instead of living only in the conversation.
- `spaces_edit`'s known limitation (can't write `multi_prompt` — see the
  Ducon memory `magnific_spaces_edit_multiprompt_limitation`) still applies
  inside this workflow: fall back to hard-cut `[SHOT N]` labels inside the
  single prompt field when a Space node needs multiple shots, don't retry
  the same phrasing more than twice.
- This governs ALL Ducon/Kling work, not just this skill file — any other
  skill or agent that calls Magnific image/video tools for Ducon should
  build inside the Space too, never bypass it with a direct one-off call.

### Access note

The Magnific MCP currently requires the user to authorize it (via their
`claude mcp` / `/mcp` setup) before any of its tools — including the Space
tools — can actually be called. If a Space call is attempted and the server
isn't authorized yet, tell Jayson directly rather than falling back to a
manual/standalone generation call as a workaround.

---

## 1. HARD SPECS — non-negotiable

| Spec | Value |
|---|---|
| Output resolution | **720p — hard cap, cannot raise in Standard tier** |
| Duration | 5s or 10s only |
| Modes | text-to-video, image-to-video |
| Native audio | **NONE** — all SFX/music added in post (Premiere) |
| Pro-vs-Std gap | resolution ONLY — prompt understanding + motion timing are identical to Pro |

Standard tier is NOT a dumb model. Its "brain" (prompt comprehension, narrative
coherence, motion timing) equals Pro. The single sacrifice is 720p resolution.

### 720p workflow consequence
IG Reels native = 1080x1920. Kling outputs 720p. Always:
1. Render the 720p clip from Kling.
2. In Premiere/After Effects: upscale to 1080p + light detail-preserving sharpen.
3. 720p source that is clean (single subject, slow motion) upscales well.
   Fast-motion / dense-detail 720p upscales poorly — keep shots slow & simple.
4. Phone-first IG viewing hides most 720p softness. Do not panic about it.

---

## 2. THE #1 BUG — image vs prompt direction conflict

**Symptom Jayson hit:** reference image shows a car already driving; prompt
says a different direction; result = car decelerates, stops, U-turns, then
follows the prompt direction.

**Root cause:** Kling image-to-video obeys TWO authorities:
- **Reference image** sets the first frame AND its *implied momentum* (a car
  with motion blur / forward lean / angled stance carries a built-in motion
  vector).
- **Prompt** sets what happens after frame one.

When they disagree, the model cannot satisfy both, so it manufactures a
transition — stop + reverse + U-turn — to bridge the contradiction. The car
is not glitching; it is literally trying to obey both instructions at once.

**Iron rule:** the reference image and the prompt must describe the SAME
direction and the SAME intent. If they fight, you get the U-turn.

---

## 3. MOTION & DIRECTION FAILURE CATALOG

Every known way Kling motion goes wrong, with the fix.

| # | Failure | Cause | Fix |
|---|---|---|---|
| 1 | Car stops + U-turns back | image direction ≠ prompt direction | match image stance to prompt direction |
| 2 | Everything slow-motion | no speed verb → model defaults to "cinematic slow-mo" | add speed verb: "accelerating hard", "at full speed" |
| 3 | Subject/camera motion mix-up | prompt moves both subject AND camera | pick ONE dominant motion per clip |
| 4 | Cause-effect chain breaks | multi-step action ("drift, then straighten, then go") | one action per 5s clip |
| 5 | Reference direction lock | car faces left in image, won't re-face naturally | shoot the ref image already facing the target direction |
| 6 | Wheels static / spinning wrong | weak rotational physics | slower vehicle speed, or isolate wheel as own macro shot |
| 7 | Car floats / slides | no ground-contact cue | prompt "tires gripping asphalt, weight on suspension"; negative: floating, sliding |
| 8 | Background parallax wrong | bg moves implying opposite car direction | keep camera move simple, slow speeds |
| 9 | Parked image won't drive | ref image too static, zero implied motion | give the ref image a slight motion hint (lean, blur, angled wheels) |
| 10 | Body morphs during turns | shape/wheels distort while turning | avoid turns; favor straight travel or locked-off detail shots |

Also general (non-direction) artifacts: morphing, melting, distorted forms,
extra limbs, flicker, jitter, static/frozen frames, AI shimmer, color shift
from the source image, garbled on-screen text. Temporal consistency is the
model's weakest trait (scored ~6.8/10). Multi-subject scenes collapse first.

---

## 4. THE CONFLICT-FREE SYSTEM — how to drive Kling 2.5 right

1. **Reference image matches the wanted direction.** Want the car moving
   right? The ref image car is already angled/leaning right with a faint
   motion hint. The image is the strongest authority for frame one — obey it.
2. **One action, one direction, per clip.** 5s. No "and then".
3. **Always include a speed verb** for moving cars: "accelerating hard",
   "full speed", "rockets forward" — never just "the car moves".
4. **Pick subject motion OR camera motion** as dominant. Never command both
   in one clip.
5. **Prompt = motion instruction ONLY.** Do NOT re-describe what is already
   in the image (car, color, environment). Re-describing confuses the model.
6. **Always attach the negative-prompt block** (Section 6).
7. **Long driving shot = chain of 5s clips, same direction**, end frame of
   clip A → start frame of clip B. Never one long generation.
8. **Favor Kling's sweet spot:** single subject, slow deliberate motion,
   gloss/reflection, locked-off or slow-push detail shots. This is exactly
   the zp_cinema wet-GT3RS style — calm b-roll, one car. Stay there.

---

## 5. PROMPT FORMULA — CAMERA TRANSFORM NODE STYLE (LOCKED STANDARD)

Jayson's locked Kling prompting style as of 2026-05-19. Every Kling clip is
written as a parametric "Camera Transform node" directive. Kling reads it as
natural language (it has no real keyframe engine) but the parametric wording
forces clean, linear, smooth motion and pins every quality requirement.

### Template
```
Camera Transform node — Input @img1; Timeline 0.00s→5.00s;
Keyframe 0.00s: camera position [axis]=0.00 m;
Keyframe 5.00s: camera position [axis]=[value] m ([plain-language move]);
Interpolation Linear (no easing, no speed ramp); Duration 5 s;
Frame rate 60 fps; Keep focal length constant;
Car stays completely still, only the camera moves;
Movement raw and perfectly smooth, no stutter; No flickering;
No frame jitter; Disable any text or overlay.
NEGATIVE: <negative block, Section 6>
```

### Axis key
- Z negative = push in / forward · Z positive = pull back / zoom out
- X = lateral drift (left/right) · Y = rise/lower

### Rules baked into the style
- ONE move per clip, one axis. Never two.
- `Interpolation Linear (no easing, no speed ramp)` — always. Jayson's
  no-ramp rule.
- `Frame rate 60 fps`, `raw and perfectly smooth`, `No flickering`,
  `No frame jitter` — always present.
- `Car stays completely still, only the camera moves` for any parked-car
  image (stops Kling trying to drive a static car → morph / U-turn).
- For a genuinely moving car, replace that line with the car's single
  motion + speed verb + direction matching the image.
- NEGATIVE block always attached.

### Good example
```
Camera Transform node — Input @img1; Timeline 0.00s→5.00s;
Keyframe 0.00s: camera position X=0.00 m;
Keyframe 5.00s: camera position X=+0.60 m (slow lateral drift right across
the front of the car, ground level);
Interpolation Linear (no easing, no speed ramp); Duration 5 s;
Frame rate 60 fps; Keep focal length constant;
Car stays completely still, only the camera moves;
Movement raw and perfectly smooth, no stutter; No flickering;
No frame jitter; Disable any text or overlay.
```

Bad (causes U-turn / chaos): multi-step, multi-axis, both car and camera
moving, easing/speed-ramp, re-describing the image contents.

---

## 5b. HUMAN SUBJECTS — SILENT VISUAL STORYTELLING (no dialogue, no lip-sync)

Added 2026-09-03. The Camera Transform formula above was written car-first,
but applies equally to human subjects (e.g. a Ducon homeowner character) —
with one hard addition specific to people: **the character never speaks.**

**Why:** Kling 2.5 has no native audio (Section 1) — any implied dialogue in
the prompt is wasted and confuses the model, since there's no voice track to
sync to. Separately, Ducon's own production rule locks this the same way:
no characters speak on camera in AI-generated video, no dialogue, no
lip-sync — decision/emotional beats are shown through look/action only. Both
reasons point to the same rule: **write these clips as pure visual/physical
storytelling**, the way a silent-film beat would be blocked — expression,
posture, gesture, and camera work carry the meaning, never implied speech.

**How to apply — human-subject variant of the template:**
```
Camera Transform node — Input @img1; Timeline 0.00s→5.00s;
Keyframe 0.00s: camera position [axis]=0.00 m;
Keyframe 5.00s: camera position [axis]=[value] m ([plain-language move]);
Interpolation Linear (no easing, no speed ramp); Duration 5 s;
Frame rate 60 fps; Keep focal length constant;
Subject performs one continuous physical action only ([e.g. "walks forward
naturally, weight shifting foot to foot," "one hand rests on the counter,"
"settles into a relaxed seated posture"]) — no dialogue, no mouth movement,
calm/neutral or naturally expressive face, no speaking;
Movement raw and perfectly smooth, no stutter; No flickering;
No frame jitter; Disable any text or overlay.
NEGATIVE: talking, lip movement, mouth open mid-speech, dialogue, subtitle,
speech bubble, [+ standard negative block, Section 6]
```

**Rules:**
- Describe the ONE physical action the subject performs (walking, resting a
  hand, sitting down) — same "one action per clip" discipline as the car
  rules (Section 4, rule 2).
- Explicitly negative-prompt talking/lip movement/dialogue every time a
  person is in frame — don't assume silence is the default; state it.
- Camera vs. subject motion stays mutually exclusive per clip, same as the
  car rules (Section 4, rule 4) — either the camera moves and the subject
  holds a static pose, or the subject performs the one physical action while
  the camera stays static/simple.
- This does not ban emotional expression — a face can be warm, relieved,
  thoughtful, etc. — it bans the ACT of speaking (moving lips, implied
  audible words).

---

## 5c. ANTI-ERRORS — the F1–F19 taxonomy, Kling-adapted, MANDATORY pre-check

Added 2026-09-03 so these never repeat. Cross-referenced from
`cinematic-director/references/failure-modes.md`'s full taxonomy — this
section translates the parts that actually hit Kling 2.5 image-to-video
work (cars AND human subjects) into concrete prompt rules. Run the
checklist at the bottom before every single generation, not just when
something already went wrong.

| Code | Name | Kling-specific trigger | The rule that prevents it |
|---|---|---|---|
| **F1** | Identity Drift | Face/wardrobe/color changes mid-clip or between chained clips | Restate identity as NOUNS not adjectives every time ("same Emirati man from the character reference, same white kandura" — not "the handsome man"). Keep clips ≤5s. Never regenerate a face from scratch mid-project — always reference the locked character sheet. |
| **F2** | No Motion / Slideshow | Prompt describes a picture, not an event — Kling defaults to a static push over a still plate | Every clip needs an actual physical event, not a mood. Give the subject a weight shift or the ONE named action mid-gesture already (Section 5b) — never a subject "at rest." |
| **F3** | Warping/Morph Mush | Subject motion + camera motion + environment motion all at once | Section 4 rule 4 already bans this — ONE dominant motion per clip, never combine car/subject motion with camera motion. |
| **F4** | Wrong/Absent Action | Prompt describes a mental state ("he feels relieved") instead of a body mechanic | Ask "what would a camera actually see?" before writing the action line. Never prompt an emotion word alone — always pair it with the physical action that shows it. |
| **F5** | No End State | Clip stops mid-gesture, no terminal pose named | Every human-subject prompt (Section 5b) must end with an explicit terminal sentence: "ends with [body part] in [position]." Match duration to the action — a walk needs ~3s, a sit-down ~2.5s, plus a 0.5-1s hold. |
| **F6** | Camera Chaos | Multiple camera verbs, or no camera instruction at all | Already the Section 4/5 hard rule — ONE camera behavior per clip, named, with a magnitude. State "locked" explicitly rather than leaving it silent — silence reads as license to drift. |
| **F7** | Continuity Break / Eyeline Mismatch | Character's gaze/position contradicts what's shown behind them; next clip doesn't match the last clip's state | State the inherited state explicitly at the top of every chained clip's prompt — position, hand state, gaze, light direction. For eyeline specifically: state character's standing position, facing direction, AND camera position relative to both (Looking-AT / Reverse-reaction / Over-the-shoulder — pick one, name it). |
| **F9** | Extra People/Objects Appearing | Open/deep background (a courtyard, a street) gives the model room to invent bodies | State the count explicitly: "exactly one person in frame, no one else enters." Prefer a background with a near, readable edge (a wall, a pergola post) over open depth where population isn't wanted. |
| **F10** | Anatomy Failure (hands, limbs, teeth) | Hands doing precision work, or small in frame | Keep hands together/closed/in contact with the body/or out of frame when possible. If a hand action is essential (e.g. touching the counter, touching the ground), keep it simple contact, not manipulation — never "counts coins" or "unwraps" style precision tasks. |
| **F11** | Text/Watermark Artifacts | Keyframe or scene type carries lettering (signage, screens) or a stock-photo look | Negative-prompt text/watermark/logo/subtitle on every node (already in Section 6). Never rely on Kling to render legible signage. |
| **F12** | Lighting/Color Drift | No named light source, or subject rotates so the key "follows the face" instead of staying fixed to the room | Name the light source, side, and quality explicitly every time: "bright clean daylight, sun camera-[left/right], no color/exposure change through the clip." Ducon default: no golden hour, no day-to-night drift. |
| **F13** | Speed Wrong | No pace instruction — Kling defaults toward slow/floaty, not brisk, when unstated | Give the pace a physical referent: "walking at a natural pace, roughly one step per 0.6s" — not just "walks." Always state "constant speed, no ramp" per the Interpolation Linear rule already locked in Section 5. |
| **F14** | Physics Violation | Full contact/impact events (a hand slamming something, an object dropping) inside one clip | Show the anticipation, not the event — the hand approaching, weight shifting — or split the contact moment onto a cut between two clips, never inside one generation. |
| **F15** | Audio/Lip-Sync Mismatch | Any implied dialogue on a human subject | Already the hard Section 5b rule — Kling has no audio, and Ducon characters never speak on camera. Always in the negative prompt: talking, lip movement, dialogue. |
| **F16** | Style Drift | Style described in mood-adjectives ("cinematic," "moody") which reinterpret differently per generation | Convert style into mechanics every time — named lighting quality, named palette, matte/non-reflective surface note — never just an adjective. Reuse the SAME wording verbatim across chained clips in one project (see the Cross-Shot Consistency discipline already established for image prompts). |
| **F17** | Framing/Crop Error | Portrait 9:16 output crops wrong relative to a differently-shaped keyframe | Generate the reference/keyframe image at the SAME aspect ratio as the delivery (9:16), never crop a 16:9 keyframe into 9:16 after the fact. State headroom/safe-zone explicitly per the mobile-drama framing rules already established. |
| **F18** | Seam/Loop Artifact | Chaining 5s clips end-to-end for a longer sequence | Write the next clip's opening state as a literal continuation of the previous clip's last frame — same exposure, same pose mid-motion, never "reset" the subject to a fresh starting pose. |
| **F19** | Object Permanence Break | A held/handled prop (a cup, a tool) gets occluded then re-revealed inside one clip | Keep any prop continuously visible and unoccluded for the whole clip if it matters. If it must be covered and revealed, put that transition on a CUT between two clips, never inside one generation. |

### F20–F22 — Ducon/Kling-specific additions (found 2026-09-03, beyond the base F1-F19 taxonomy)

| Code | Name | Symptom | Cause | Fix |
|---|---|---|---|---|
| **F20** | Setting/Environment Drift | Character starts in the correct location (e.g. the villa courtyard) but later shots in the same sequence show him somewhere else entirely — desert, generic outdoor space, unrelated background | Weak/inconsistent location reference weight per shot; the model falls back to a training-data stereotype default (Gulf/Emirati-coded subjects bias toward "desert" backgrounds) when the location isn't reinforced strongly enough in every single prompt | Paste the Location Canonical Block (Section 8j) into EVERY prompt, not just the first. Attach the location reference image to every node. State explicitly: "same villa courtyard as reference, never a desert or open sand landscape, boundary wall/pergola/turf always visible." |
| **F21** | Gaze/Eye-Contact Violation | Character looks at camera despite a "no eye contact"/"never looks at camera" negative prompt | Negative-only instructions are weaker than positive direction — telling the model what NOT to do doesn't tell it what TO do instead, so gaze defaults toward the camera (the statistically common case in training data) | Always pair the negative with a positive redirect: state exactly where the eyes ARE — "his eyes are on the ground / on his own hand / on the middle distance ahead — never toward camera." A stated positive target beats a bare negative every time. |
| **F22** | Action Over-Interpretation / Plausibility Break | Asked for a subtle action ("touch the ground") but the model escalates to something implausible ("lies down on the ground") — breaking real-world logic (a white kandura should not touch dirt) | The action instruction didn't state its own physical LIMIT — "touch the ground" is ambiguous about how much of the body goes down, so the model fills the gap with whatever's statistically plausible for "a person interacting with the ground," which includes kneeling/lying | State the physical limit explicitly, every time a ground-level or unusual-posture action is asked for: name what does NOT happen as well as what does. E.g. "crouches, knees bent, torso upright — does NOT sit, kneel fully, or lie down. Kandura stays clean and off the dirt throughout." Treat any action near ground level, water, or mess as requiring an explicit plausibility boundary. |

### MANDATORY pre-generation checklist — run before every Kling call

- [ ] Identity restated as nouns (character sheet reference), not adjectives (F1)
- [ ] Exactly ONE physical action or ONE camera move named, not both (F3/F6)
- [ ] The action is a body mechanic, not a mental state (F4)
- [ ] An explicit terminal/end-state sentence is present (F5)
- [ ] If chained to a previous clip: opening state matches the prior clip's last frame exactly (F7/F18)
- [ ] Eyeline/position/facing/camera-relationship stated explicitly if a gaze is involved (F7)
- [ ] Person count stated explicitly if background has open depth (F9)
- [ ] Hands kept simple/together/in-contact, not doing precision tasks (F10)
- [ ] Light source, side, and quality named; no drift stated (F12)
- [ ] Pace has a physical referent, not just a verb (F13)
- [ ] No dialogue, no lip movement, no mouth-open — always in negative (F15)
- [ ] Style described as mechanics (lighting/palette/surface), not mood adjectives (F16)
- [ ] Keyframe/reference image is already at the delivery aspect ratio (F17)
- [ ] Any handled prop stays unoccluded for the full clip, or the occlusion is on a cut (F19)
- [ ] Location Canonical Block pasted verbatim + location reference attached, this exact shot, not just the first in the sequence (F20)
- [ ] Gaze target stated as a POSITIVE instruction (where the eyes ARE), not just a camera-look negative (F21)
- [ ] Any ground-level/unusual-posture/mess-adjacent action has an explicit physical LIMIT stated — what does NOT happen (F22)
- [ ] Full negative-prompt block attached (Section 6)

If any box fails, fix the prompt before spending a generation — every one of
these was caught the hard way once already; this list exists so it's never
caught the hard way twice.

---

## 6. NEGATIVE-PROMPT BLOCK — paste into every video node

```
reversing, U-turn, stopping, direction change, slow motion (unless wanted),
floating, sliding, wheels not spinning, morphing, melting, distorted body,
extra wheels, extra limbs, flicker, jitter, frozen frame, AI shimmer,
warped shape, color shift, garbled text, low detail
```

Per Jayson's standing rule: a negative block goes in EVERY video node, plus
the desert-dust / 96%-window-tint rules from his realism memory.

---

## 7. TROUBLESHOOTING TABLE

| Problem | Immediate fix |
|---|---|
| Car U-turns / drives backward | re-shoot ref image facing the prompt direction; remove conflicting direction words |
| Output too slow / floaty | add speed verb; remove any "cinematic / slow" wording |
| Car won't move at all | ref image too static — add a motion hint to the image |
| Wheels look stuck | lower car speed, or split the wheel into its own macro clip |
| Car slides / floats | add ground-contact cue; add floating+sliding to negative prompt |
| Body morphs on a turn | cut the turn — use straight travel or a locked-off shot |
| Color looks off vs image | expected (image-to-video color drift) — fix in Premiere color grade |
| Detail soft / blurry | 720p limit — keep motion slow, upscale + sharpen in post |
| Text unreadable | never put text inside Kling — add it in Premiere/After Effects |
| 10s clip drifts/morphs late | use 5s clips and chain them instead |

---

## 8. SHOT-TYPE LIBRARY — full storytelling vocabulary

Expanded 2026-09-03. Use director language, not "video of a car" or "video
of a man". Every shot choice below exists to answer one question: **what
does the audience now understand or feel that they couldn't a second
ago?** Pick the shot type FOR that reason, not for variety's own sake.

### 8a. Shot Sizes — what the frame includes, and why

| Shot | Frame includes | Storytelling job |
|---|---|---|
| **Extreme Wide (EWS)** | Subject tiny in a large environment | Scale, isolation, "this is the whole world" establishing |
| **Wide/Establishing (WS)** | Full figure + surrounding space | Geography — where are we, what's the layout |
| **Full Shot (FS)** | Full figure, head to feet, little extra space | Body language, physical action readable in full |
| **Medium Wide (MWS)** | Roughly knees-up | Balances body language with some facial read |
| **Medium (MS)** | Waist-up | The default "conversation" size — relationship between people/objects |
| **Medium Close-Up (MCU)** | Chest-up | Emotion becomes readable, still shows some gesture |
| **Close-Up (CU)** | Face fills most of frame | Pure emotion, reaction, the moment the audience should feel something |
| **Extreme Close-Up (ECU)** | A detail — eyes, hands, a texture | Evidentiary/sensory — proof, tension, or texture the wide shot can't sell |

### 8b. Camera Angles — where the camera sits vertically, and why

| Angle | Description | Storytelling job |
|---|---|---|
| **Eye-Level** | Camera at subject's natural eye height | Neutral, equal footing with the audience — the default for most beats |
| **High Angle** | Camera above, looking down | Subject reads smaller/vulnerable, or simply reveals ground-plane geography |
| **Low Angle** | Camera below, looking up | Subject reads larger/more powerful, more imposing |
| **Worm's-Eye View** | Camera near ground level, looking sharply up | Extreme version of low angle — used sparingly, makes ordinary things feel monumental |
| **Bird's-Eye / Overhead** | Camera directly above, looking straight down | Pure geography/layout — no emotional read, purely informational |
| **Dutch/Canted Angle** | Camera tilted off the horizontal | Unease, disorientation — avoid for calm/premium brand tone unless deliberately unsettling |

### 8c. Camera-to-Subject Relationship — whose "view" this is

| Type | Description | Storytelling job |
|---|---|---|
| **Over-the-Shoulder (OTS)** | Camera behind one subject's shoulder, framing what/who they face | Conversational geography, whose perspective we're sharing |
| **Point-of-View (POV)** | Camera IS the character's own eyes | Full subjective immersion — rare, used for a specific reveal |
| **Two-Shot** | Two subjects share the frame | Relationship, comparison, shared reaction |
| **Reverse Angle** | Camera flips ~180° from the previous shot to show what was behind it | Shot/reverse-shot coverage — pairs with the Eyeline Consistency rules already locked in this skill |

### 8d. Depth & Composition Techniques — how the frame itself carries meaning

| Technique | Description | Storytelling job |
|---|---|---|
| **Foreground Framing** ("frame within a frame") | An out-of-focus element sits between camera and subject | Adds depth/parallax, makes the shot feel observed rather than staged — see Layered Composition below |
| **Shallow Depth of Field (Bokeh)** | Subject sharp, background/foreground soft | Isolates the subject, sells lens realism, avoids the flat "everything in focus" AI-look |
| **Deep Focus** | Everything sharp, foreground to background | Geography/context shots — lets the audience read the whole space at once |
| **Leading Lines** | Architectural or natural lines drawing the eye toward the subject | Directs attention without needing a camera move |
| **Negative Space** | Large empty area balancing a small subject | Isolation, calm, or scale — pairs well with Ducon's premium/quiet tone |
| **Layered Composition ("WKW-style")** | Combines foreground framing + varied angle (OTS/low-angle) + shallow DOF together, deliberately | The umbrella technique — makes a shot read as documentary/observational rather than AI-flat. Already the locked Mode B technique for Ducon product/b-roll reveals (`ducon-vlog-documentary-framing.md`). Use for reveal/proof beats, not for the calm establishing wides. |

### 8e. Camera Movements (existing table, kept)

**Camera moves:** pan (horizontal sweep) / tilt (vertical) / dolly (push-pull)
/ zoom / orbit (circle subject) / tracking (follow subject) / handheld
(naturalistic). Pick ONE dominant move per clip — see Section 4 rule 4 and
Section 5c's F3/F6 anti-error entries.

### 8f. Lens, Lighting, Color (existing tables, kept)

**Lens / film feel:** wide 24-35mm (epic, immersive) / standard 50mm (natural)
/ telephoto 85-200mm (compressed, intimate) / macro (detail) / 35mm film (warm
grain) / digital cinema (clean).

**Lighting:** golden hour (warm sidelight) / high key (bright even) / low key
(dark dramatic) / rim-backlight (separation) / practicals (on-screen sources)
/ neon-LED (saturated).

**Color grade:** warm / cool / desaturated vintage / saturated bold / high
contrast / teal-orange cinematic.

### 8g. How to choose — a decision order, not a menu

1. **What does this beat need the audience to understand or feel?** (Section
   8a picks the size, 8b picks the angle)
2. **Whose perspective is this?** (Section 8c — is this neutral coverage, or
   someone's specific POV/OTS?)
3. **Does this shot need to feel observed (documentary) or geographic
   (informational)?** (Section 8d — layered composition for the former,
   deep focus for the latter)
4. **Does anything need to move, or does the moment need to hold?** (Section
   8e — pick ONE move or none)
5. Only then write the lens/lighting/color mechanics (8f) — these are the
   LAST layer, never the starting point of a shot decision.

**Good vs bad:**
- Bad: `video of a car driving`
- Good: `Slow lateral tracking shot, the car accelerating hard to the right,
  35mm film grain, low golden-hour light, warm grade.`
- Bad: `video of a man in his backyard`
- Good: `Medium close-up, eye-level, foreground framing through an
  out-of-focus pergola post, shallow depth of field — he rests one hand on
  the stone counter, bright clean daylight, sun camera-left.`

---

## 8g2. THE PRE-PRODUCTION LOCK — mandatory gate BEFORE any shot list (director self-audit, 2026-09-03)

**Do not write a single shot, prompt, or Section 8l row until both items
below are answered explicitly, in writing.** This section exists because a
real project in this skill's own history produced a technically-correct
but hollow sequence — every individual shot passed every checklist in
Section 5c/8, and the whole thing still read as generic, directionless
b-roll. The cause: building bottom-up (shot mechanics first) instead of
top-down (story spine first). Section 8h's story-moments (Rule 1) already
assumes a controlling idea exists — this section is the missing step that
actually produces one.

### Item 1 — The Controlling Idea (one sentence, locked before anything else)

What is the ONE thing the audience should feel or understand after the
entire sequence — not a topic, not a feature list, an actual single idea
that every shot either serves or gets cut for not serving.

**Test it:** if you can't state it in one sentence, or if the sentence
lists multiple things ("show the product AND make them feel good AND
explain the process"), it's not locked yet — keep narrowing until it's one
idea only.

**Bad (a topic, not an idea):** "Show that Ducon does everything for the
outdoor space."
**Good (an actual idea):** "You stop managing this the moment you hand it
to us."

### Item 2 — The Protagonist Want (specific, never generic)

What does THIS character specifically want — not "a nicer yard," a
particular, concrete desire that a specific person would actually have.
Generic wants produce generic shots (a person vaguely walking around
looking content); specific wants produce specific, motivated actions.

**Bad (generic):** "He wants his backyard to look better."
**Good (specific):** "He wants one evening a week where guests come over
and he isn't the one explaining what's unfinished."

Once the want is specific, an obstacle usually falls out of it naturally
(what's stopping him from having that evening), and that obstacle is what
the brand/solution resolves — this is what gives shots actual motivation
instead of illustrative content.

### How this gate changes downstream work

- Section 8h Rule 1 (story-moments) becomes easy once these two are
  locked — moments get chosen because they serve the Controlling Idea and
  dramatize the specific Want, not because they're "reasonable things that
  could happen in this scene."
- Section 8l's shot list template gets a new implicit test on every row:
  does this shot serve the Controlling Idea? If a technically well-formed
  shot doesn't serve it, cut it, even if nothing else is wrong with it.
- Prevents the exact failure this section is named for: fixing individual
  shots repeatedly (wrong ground material, wrong pose, wrong angle) while
  the sequence still feels hollow, because the fixes were all mechanical
  and none of them addressed the missing spine.

### The whole-sequence review pass (do this even when it feels done)

Checking each shot against Section 5c's checklist is necessary but not
sufficient — it catches technical errors, not narrative hollowness. Once
all shots in a sequence are drafted, run ONE more pass: read/watch the
whole sequence in order, beat to beat, and ask only "does this, as a
whole, land the Controlling Idea?" — not "is each shot individually good."
A sequence can pass every individual shot's checklist and still fail this
pass; if it does, the fix is almost never a shot-level tweak, it's usually
that Item 1 or Item 2 above was never actually locked, or was too generic
to give the shots real motivation.

---

## 8h. VISUAL STORYTELLING FRAMEWORK — sequencing shots into a story, not a shot list

Added 2026-09-03. Section 8 gives the vocabulary (what a shot IS). This
section is the missing piece — HOW to sequence multiple shots so they read
as a story instead of a collection of nice-looking clips. A shot list where
every shot is individually well-composed can still fail as a story if the
sequencing logic is missing.

### Rule 1 — Story-moments FIRST, camera SECOND

Before assigning any shot type from Section 8, break the beat into its
actual story-moments — the smallest chain of "and then..." that makes the
beat's meaning land. Only after that chain exists do you pick which shot
size/angle serves each moment.

**Test:** if someone saw only your sequence of shots, no other context,
would they understand what's happening and why, in order? If the answer is
"you'd need to already know the story," a moment is missing or two moments
are too similar to read as distinct — fix the story-moments before touching
camera language.

**Worked pattern (fear/discovery beat, any subject):**
```
Moment 1: calm approach, nothing wrong yet
Moment 2: something catches attention, subject stops/slows
Moment 3: first look at the trigger — neutral, not yet reacting
Moment 4: the emotional turn — recognition/realization happens
Moment 5: the physical response begins
Moment 6: resolution — exit, settle, or transition to the next beat
```
This is the same 6-moment discipline already proven on the Beat 1 sequence
built for the Total Outdoor Solution project (crouch-and-inspect-the-ground
beat) — reuse this shape for any discovery/realization beat, adjust the
count for simpler beats (a 3-4 moment chain is fine for a smaller beat, 6 is
not a mandatory number, it's a ceiling for a beat carrying real complexity).

### Rule 2 — Action → Reaction → Conclusion (the beat isn't over until all three land)

A shot showing a CAUSE (a fact, an object, a change) without also showing
the character's REACTION is just information, not story. A reaction with no
CONCLUSION (what the character now believes/decides/does about it) leaves
the sequence with nothing for the next beat to build on.

- **Cause:** what does the character see/encounter?
- **Reaction:** a real physical/facial response — see the Grounded Comedy/
  Realistic Performance rule already established (genuine, not cartoonish)
- **Conclusion:** what does the character DO as a result — this is what
  hands off cleanly into the next beat

Skipping straight from cause to the next beat's cause (no reaction, no
conclusion shown) is the single most common way a technically well-shot
sequence still reads as disconnected clips instead of a scene.

### Rule 3 — Escalation, not repetition

Each shot in a sequence should advance SOMETHING relative to the one before
it — stakes, proximity, information, or emotional intensity. A sequence
where shot 3 shows "more of the same thing" shot 2 already showed reads as
padding, even if both shots are individually well-composed. If a beat
genuinely needs to sit in one state for a moment (a deliberate pause before
a turn), that's a legitimate choice — but name it as a deliberate hold, not
an accidental repeat.

### Rule 4 — Motivated transitions: cut ON motion, never on a settled beat

When chaining multiple Kling clips into a sequence, the cut point between
clip A and clip B should land WHILE something is moving in clip A (a hand
starting to reach, a head starting to turn) — never after that movement has
already finished and settled. A cut on a completed, static beat reads as
inert; a cut mid-motion carries energy across the edit.

This also matters for how you WRITE clip A's end state (Section 5c, F5/F18):
if the cut is meant to land mid-motion, clip A's terminal sentence should
describe that in-progress state explicitly ("ends mid-step, weight still
transferring") rather than a fully resolved pose — then clip B opens by
continuing exactly that motion (F18's fix).

### Rule 5 — Every shot answers "what does the audience now know that they
didn't a second ago?"

Restated from Section 8's opening line because it's the actual filter for
Rule 3 (escalation) — if a candidate shot doesn't answer this question with
something NEW, cut it or merge it into a neighboring shot. This is what
keeps a sequence tight instead of padded with technically-nice but
redundant coverage.

### Worked mini-example — applying all 5 rules to a 3-shot beat

Beat: homeowner discovers the outdoor kitchen counter needs cleaning before
guests arrive.

```
Shot 1 (Rule 1, moment 1-2: approach + notice):
Medium wide, eye-level. He walks toward the outdoor kitchen, slows as his
eyes land on the counter surface — a light layer of dust visible.
Ends mid-step, still slowing, eyes already on the counter (motivated
transition point for the cut — Rule 4).

Shot 2 (Rule 1, moment 3-4: reaction; Rule 2: cause+reaction shown):
Close-up. His hand touches the counter surface, fingertips coming away
dusty. A brief, genuine flicker of mild concern crosses his face — not
exaggerated (per the Grounded Performance rule). Ends with his hand still
on the counter, already beginning to reach for a cloth just out of frame.

Shot 3 (Rule 1, moment 5-6: response + conclusion; Rule 3: escalation from
"noticing" to "acting"):
Medium shot. He wipes the counter in one clean motion, cloth already
mid-stroke as the shot opens (continuing shot 2's reach). Ends with the
counter visibly clean, cloth still in hand — a clear conclusion state that
hands off cleanly to whatever beat comes next.
```

Notice: three shots, three DIFFERENT pieces of new information (there's a
problem → he's confronting it physically → it's resolved), each cut lands
mid-motion, and the whole thing reads as one continuous scene rather than
three separate clips because each shot's opening state continues the
previous shot's ending state.

---

## 8h2. THE WONG KAR-WAI LENS — enhanced framing/composition module (LOCKED)

**LOCKED 2026-09-03 — Jayson explicit approval ("parang mas ok itong wong
kar wai style. good lock sa kling skill").** This module is confirmed as
the default enhancement for human-subject Kling work, applied per the
decision table at the end of this section — not optional flavor, the
standing approach going forward whenever a beat's type matches the table.

Formalizes what the Ducon knowledge base already
references informally ("WKW-style layered foreground") into concrete,
reusable Kling composition techniques — the actual MECHANICS Wong Kar-wai
uses, stripped of his neon/melancholy mood (per the existing Ducon lock:
clean daylight, no neon, no sadness) and kept within Kling's one-move-per-
clip constraint (Section 4 rule 4).

### Technique 1 — Obstructed/Fragmented Framing

Never give the subject a fully clean, unobstructed frame when intimacy or
observation is the goal. Place a foreground element BETWEEN camera and
subject — a gate bar, a doorframe edge, a pergola post, a window frame,
foliage — soft and out of focus, partially obscuring the subject. This is
the single most identifiable WKW mechanic and directly extends Section 8d's
Foreground Framing entry.

**Why it works:** it makes the camera feel like it's CATCHING a private
moment rather than STAGING one — the obstruction implies the audience
wasn't necessarily meant to see this, which reads as more real, less
performed.

**Kling application:** since Kling permits only one motion per clip, the
foreground element itself should be STATIC (part of the environment, not
something moving) while the one permitted motion is either the subject or
a slow camera drift — never animate the foreground obstruction itself.

```
Composition: [foreground element — e.g. "an out-of-focus pergola post"]
sits between camera and subject, soft, unfocused, occupying the left third
of frame. Subject visible through the gap, sharp, mid-action.
```

### Technique 2 — Off-Center, Asymmetrical Composition

WKW almost never centers a subject. Push the subject toward one third of
the frame (rule-of-thirds taken further than usual), leaving deliberately
unbalanced negative space on the other side — the empty space itself
carries weight/meaning (isolation, waiting, the space where someone/
something else belongs).

**When to use:** solo character beats where isolation or anticipation is
the emotional note — e.g. Beat 1's discovery sequence, where he's alone in
a large unused space. Do NOT use for the payoff/family beats later in the
project, where centered, balanced framing better serves "belonging."

### Technique 3 — Reflections as a Compositional Layer

Glass, water, polished surfaces used to show the subject twice — once
direct, once reflected — adding a second, softer "read" of the same
moment in one frame. Ducon's own water feature (the villa fountain) is a
built-in opportunity for this once the project reaches its "proof" beats.

**Ducon constraint carried over:** surfaces stay matte/non-reflective per
the brand lock EXCEPT where the reflection itself is the intentional
subject (still water, glass) — this is a deliberate exception, not a
contradiction of the matte-surface rule, and should be named as such in
the prompt: "the fountain's still water surface is the one intentional
reflective element in frame; all other surfaces remain matte."

### Technique 4 — Intimate Proximity (closer than comfortable)

WKW's camera sits closer to subjects than a "polite" documentary distance
— not quite invasive, but noticeably nearer than a neutral MCU/CU would
default to. This creates tension/intimacy even in a calm scene.

**Kling application:** when writing a Close-Up (Section 8a), push slightly
tighter than the standard "face fills most of frame" — crop closer to the
edges of the face than feels immediately comfortable, without cropping
into the F17 framing-error territory (Section 5c).

### Technique 5 — Glimpsed Motion (partial visibility)

Rather than a full-body shot of a subject moving through space, let them
be partially visible — moving in and out of frame edges, behind
obstructions, glimpsed through gaps — rather than a clean, fully-framed
walk. The audience pieces together the action rather than being shown all
of it directly.

**Caution:** this technique trades clarity for mood — do not use it for
beats where the audience needs unambiguous geography/action (e.g. proof/
demonstration beats). Reserve it for emotional/atmospheric beats only,
per Section 8g's decision order (what does the audience need to feel vs.
understand).

### Technique 6 — Environmental Framing Devices (use the location itself)

Rather than an artificial foreground prop, use the ACTUAL architecture of
the established location as the framing device — a gate, a pergola beam, a
doorway — anything already in the Location Canonical Block (Section 8j).
This keeps Technique 1 grounded in real, consistent geography instead of
inventing a new foreground element per shot.

**Applied to this project specifically:** the villa's gate (Beat 1's own
location) and the pergola's structural posts (Beats 5/7/8's location) are
the natural WKW-framing devices already available — use them before
inventing anything new.

### When to apply this module vs. the plainer Section 8 defaults

| Beat type | WKW Lens? |
|---|---|
| Solo emotional/discovery beats (Beat 1) | Yes — Technique 1, 2, 5 |
| Proof/demonstration beats (product visible, needs clarity) | No — plain deep focus, Section 8d default |
| Payoff/family/belonging beats | Partial — Technique 3 (reflections) yes, Technique 2 (isolating asymmetry) no |
| Brand/logo close beats | No — clean, centered, legible |

This is a MOOD TOOL, not a default — per Section 8g's decision order, only
reach for it when the beat's emotional need calls for intimacy/observation
over clarity/geography.

---

## 8i. THE 180° LINE OF ACTION — mandatory for any 2+ subject scene

Added 2026-09-03 (director self-audit gap). Everything in Section 8c/8h
assumes ONE subject or a single subject-plus-environment. The moment a
scene has two subjects interacting (or a subject and a second character
entering later), an invisible axis runs through them, and the camera must
stay on ONE side of it for the whole scene.

**Why this matters even in single-clip Kling work:** if a sequence chains
multiple 5s clips of the same two subjects, and the camera crosses the line
between clips without a motivated reason, the subjects appear to swap
screen sides — reads as a spatial error even though each individual clip is
fine.

**How to apply:**
1. Before writing any multi-subject sequence, state the axis explicitly:
   "Axis runs between [Subject A] and [Subject B]. Camera stays on the
   [street-side/garden-side/etc.] of this line for every clip in this
   scene."
2. Every clip's prompt states each subject's screen position relative to
   that axis ("Subject A remains frame-left, Subject B remains frame-right,
   matching the established axis") — the same explicit-position discipline
   already used for eyeline (Section 5c, F7).
3. Crossing the line is only ever a deliberate, NAMED choice — a subject
   physically walks around the other, or a reveal requires the flip. Never
   let it happen silently between two chained clips that were meant to
   read as continuous.
4. Add to the negative prompt for any multi-subject scene: `subjects
   swapping screen-left/screen-right position between clips without
   motivated movement`.

---

## 8j. CANONICAL DESCRIPTION BLOCKS — cross-clip consistency for chained sequences

Added 2026-09-03 (director self-audit gap). Section 5c's F1 (Identity
Drift) covers drift WITHIN one clip. This section covers a separate, easy-
to-miss failure: wording drift ACROSS multiple separate Kling generations
in the same project. Two prompts describing the same character/location in
slightly different words is itself a consistency risk, even with the same
reference image attached each time — inconsistent wording is a weaker
signal than identical wording.

**The fix — build these ONCE per project, then reuse verbatim:**

1. **Character Canonical Block** — one fixed paragraph (appearance,
   wardrobe, distinguishing features) written once, then pasted
   word-for-word into every clip's prompt that includes that character.
   Never re-describe from memory or "for variety" — identical wording is a
   consistency signal the model can lock onto.
2. **Location Canonical Block** — same discipline for any recurring
   environment: fixed architecture/materials/fixed set-dressing, pasted
   verbatim into every clip set there.
3. **"SAME AS" anchor line** — every clip after the first in a sequence
   adds: `"SAME [character] as the previous clip — identical face, identical
   wardrobe, no redesign"` and/or `"SAME location as the previous clip —
   identical architecture, no environment change unless staged as a beat
   transition."`
4. **Attach the reference image to EVERY clip**, not just the first —
   references do not carry over automatically between separate generation
   calls.

**Example — Canonical Block for this skill's own worked project (Total
Outdoor Solution homeowner):**
```
CANONICAL CHARACTER: same Emirati man from the character reference — white
kandura with standing collar and center front placket, white farkha tassel
hanging on the chest, white ghutra with a sharp peaked fold at the
forehead, black double-coiled agal, black open sandals, short trimmed
beard, warm approachable expression. No sunglasses.
```
Paste this exact block into every clip prompt featuring him — never
shorten it to "the Emirati man" or re-describe his outfit from memory.

---

## 8k. ACTOR INTENTION / SUBTEXT — the tool that makes "genuine" actually achievable

Added 2026-09-03 (director self-audit gap). This skill and the wider Ducon
rules repeatedly say performance should be "genuine, not exaggerated" —
correct, but a bare instruction like that under-specifies what a real
director actually gives a performer. A director doesn't say "look
genuinely concerned" — they give an INTENTION (what the character is
trying to DO or get), because playing the intention, not the emotion
directly, is what produces a real-looking result instead of an
illustrative one.

**How to apply:** for any beat with real weight, add an `INTENTION:` line
to the prompt, separate from the visible action — it informs HOW the
action is performed without changing what's visually described.

```
ACTION: he crouches and drags a hand across the bare dirt.
INTENTION: he's not just checking the ground — he's quietly confirming
what he already suspected is true, and doesn't love being right.
```

The visible output is the same physical action either way — but writing
the intention shapes the model's read on pacing, weight, and micro-
expression toward something that reads as lived-in rather than performed.
This is especially valuable for the F4 anti-error (wrong/absent action,
Section 5c) — an intention line is a second, complementary check that the
action is grounded in a real reason, not just a described mechanic.

**Rule of thumb:** subtext beats are often served BETTER by restraint than
amplification — a character trying to appear calm while quietly worried
reads as more real than a character just playing "worried." State the
tension between the surface behavior and the underlying intention when
that gap is the point of the beat.

---

## 8l. SHOT LIST TEMPLATE — fillable, per-project

Added 2026-09-03 (director self-audit gap). Every rule above is prose
discipline; this is the actual working document a director fills in before
generating anything. Copy this table per project/sequence and complete
every column before writing a single Kling prompt — an empty cell is a
decision not yet made, not a shortcut.

| # | Story-moment (Rule 1, 8h) | Shot size (8a) | Angle (8b) | Relationship (8c) | Composition (8d) | Camera move (8e) | Action (one only) | Intention (8k) | Duration | End state (F5) | Cut-in motivated by (F18) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |  |  |  |  |  |

**Filled example (from the Section 8h worked mini-example, shot 1):**

| # | Story-moment | Shot size | Angle | Relationship | Composition | Camera move | Action | Intention | Duration | End state | Cut-in motivated by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Approach + notice | Medium Wide | Eye-level | Neutral coverage | Deep focus (geography) | None (locked) | Walks toward kitchen, slows as eyes land on counter | Anticipating it'll be fine, then it isn't | 4s | Mid-step, still slowing, eyes on counter | His eyes still moving toward the counter |

Run the Section 5c pre-generation checklist against each completed row
before generating that shot.

---

## 8m. THE "ONE-TEAM TRANSFORMATION" SEQUENCE — locked narrative template (Ducon)

Added 2026-09-04, reverse-engineered from Ducon's own finished 41s vertical
ad (`-building-an-outdoor-space-can.mp4`) — a real, already-shipped piece
that visually proves the "we handle the whole thing together, start to
finish" VO/script concept. Locked here as the default structural template
whenever Jayson asks for a Ducon "one team" / "start to finish" reel, so it
doesn't need to be re-derived from scratch each time.

**Named pattern:** *Chaptered day-to-night transformation, told through one
recurring POV character — no camera movement, all pacing from hard cuts
plus a single embedded lighting time-lapse.*

### Why this template exists (the mechanics behind it)

- **Zero camera movement across every shot** — every single shot in the
  source is locked-off static. All energy comes from CUTTING rhythm, not
  camera motion. This is the cheapest, most Kling-consistency-safe pattern
  available (pairs directly with Section 4 rule 4 — one dominant motion per
  clip, and here the dominant motion is almost always none at all).
- **One consistent hero character carries the whole arc** — same identity,
  same wardrobe, present in nearly every shot, from office/planning through
  to the finished night reveal. This is the audience's anchor — apply the
  Canonical Description Block discipline (Section 8j) to keep him identical
  across every chained clip.
- **A recurring "through-the-window" POV device** — 3 consecutive shots use
  the exact same window framing to observe progressive stages of outdoor
  construction (delivery → structure going up → surface work). Reusing one
  static framing across multiple time-jumps implies elapsed time without
  ever having to change camera setup — very cheap, very safe.
- **The day→dusk lighting shift happens INSIDE one held shot**, not as a
  hard cut — this is the sequence's actual reveal engine, same trick as a
  classic transformation timelapse, but with a live subject still in frame.
  Once dusk begins, every later shot stays dusk/night — never reverts
  (ties directly to the F12 anti-error, Section 5c: no lighting drift/
  reversal once a arc has committed to a direction).
- **Average shot length ~2-3s** — fast enough to read as a story montage,
  not a lingering documentary pace.
- **Final beat is full night with architectural lighting on**, immediately
  followed by a cut to black + logo card — a clean, deliberate "reward"
  beat, not a fade.

### The 13-beat structure (adapt subject/location, keep the shape)

```
1. Interior — hero at work/planning stage, on a call, documents visible
2. Interior close-up — hands on paperwork/detail
3. Interior wide — hero walking, still engaged in the call
4. Entry/threshold — hero greets a second character (uniform/vest = trade
   professional), a plan/tablet visible between them
5-7. Through-a-window POV — hero watches progressive stages of outdoor
   work (delivery truck → structure/frame going up → surface/paving work),
   SAME window framing held across all three beats
8. SAME SHOT AS #7 — embed a lighting time-lapse: day fades to dusk within
   this single continuous take (the reveal engine — do not cut this)
9. Exterior wide, golden hour — hero walks the finished space, greets the
   second character again
10. Exterior seated — hero relaxed in the finished space, ambient lights
   visible
11. Interior-to-exterior threshold — hero opens a door onto the finished
   space, dusk/early night
12. Close-up — hero using a finished amenity (grill/fire feature/water
   feature — whatever the project's actual hero amenity is)
13. Full night wide — final reveal shot, architectural lighting on, hero
   present, then cut to black + logo card
```

### Kling-specific application notes

- Since every shot is locked-off static, this template is UNUSUALLY cheap
  and safe to generate on Kling — there is no camera-move failure surface
  to manage (Section 3's failure catalog barely applies when the camera
  never moves).
- Beat 8 (the embedded day→dusk shift) is the one shot in this template
  that pushes past Kling's normal capability — Kling does not natively
  render a lighting time-lapse inside a single 5-10s generation. Treat beat
  8 as either (a) a Premiere/After Effects post-production lighting grade
  transition applied across 2-3 near-identical Kling generations of the
  same static frame at different simulated times of day, stitched with a
  cross-dissolve, or (b) a single longer/separately-sourced timelapse plate
  composited in post. Do not attempt to force one Kling generation to carry
  the full day-to-dusk shift — that is an F12/F16 risk (lighting drift the
  model wasn't asked for correctly, or style drift from an under-specified
  mood word).
- Every other beat (1-7, 9-13) is a standard single-action, locked-camera
  Kling clip — apply Section 5c's full pre-generation checklist to each one
  individually, and use the Section 8l shot list template to plan the whole
  sequence before generating anything.
- Apply the Canonical Description Block (Section 8j) for the hero character
  across ALL 13 beats — identical wording every time, plus the reference
  image attached to every single generation call, not just the first.
- Beats 5-7's repeated window framing is a strong candidate for the
  Location Canonical Block (Section 8j) too — lock the window/frame
  geometry description once, reuse verbatim for all three beats.

### When to reach for this template

Use whenever Jayson asks for a Ducon reel built around the "one team /
one plan, start to finish" message — this is the proven, already-shipped
visual structure for that specific script idea. For other Ducon messages
(pure product hero shots, testimonial-style, single-location before/after),
this is not automatically the right shape — check with the story/script
first per the existing Ducon Story/Script Analysis Protocol before forcing
this template onto a different message.

---

## 8n. MOBILE-DRAMA HIGH-DENSITY SHOT FORMAT (viral portrait reels)

Added 2026-09-04, Jayson explicit: "we need as many as possible shots. all
kinds. wide, medium, closeups. i need it portrait viral format. like what
you see in mobile dramas." This is a DIFFERENT density target from Section
8m's "One Team" template (13 static beats over 41s) — use this format when
the brief calls for viral/social mobile-drama pacing rather than a calm
brand-film pace. Check with Jayson which density a given project wants;
don't assume one over the other.

**What this means concretely:**
- **Shot COUNT is high** — a single story beat that would be one static
  shot in Section 8m becomes 2-4 shots here (e.g. "homeowner approaches the
  car" splits into a wide establishing shot, a medium walking shot, and a
  close-up hand-on-mirror shot, instead of one locked-off wide).
- **Shot SIZE varies constantly** — deliberately cycle through wide/
  medium/close-up/extreme-close-up (Section 8a) within a single beat, not
  one size held for the whole beat. This is the actual mechanic of "mobile
  drama" pacing: rapid size changes read as high energy even when every
  individual shot is a locked-off static Kling clip (Section 4 rule 4
  still applies — one dominant motion per clip, camera stays simple).
- **Portrait 9:16 throughout** — generate every reference/keyframe at 9:16
  from the start (F17, Section 5c) — never crop a 16:9 keyframe after the
  fact.
- **Still silent/no-talking** — this format does not relax the
  `ducon-narration-formula` no-dialogue rule. More shots means more visual
  beats to literally match to the VO line playing over them (see that
  skill's bidirectional literal-matching rule) — narration and picture
  still describe each other exactly, just across more, shorter cuts.
- **Cut pace is fast** — average shot length drops versus Section 8m's
  ~2-3s; mobile-drama cutting often runs 1-2s per shot for non-emotional
  beats, holding slightly longer (2-3s) only on a reaction/emotional close-
  up that needs to register.

**How to build one:** take the narration line-by-line (per
`ducon-narration-formula`), and for EACH line ask "what are the 2-4 shots,
at different sizes, that together show this literally?" instead of "what
is the one shot that shows this?" Section 8h's story-moments discipline
and Section 8l's shot list template still apply — this format just
produces more ROWS per story-moment, not a different planning process.

**When to use vs. Section 8m:** 8m (sparse, ~13 static beats, day-to-night
reveal) suits a calmer brand-film reel. This section (dense, 20+ shots,
constant size variation) suits IG/FB Reels and other viral/social-first
placements, or whenever Jayson explicitly asks for "mobile drama" style or
"as many shots as possible."

---

## 9. HARD DON'TS

- Don't expect audio — Kling 2.5 outputs silent.
- Don't put on-screen text inside the generation.
- Don't animate multiple cars moving at once — one subject per clip.
- Don't command subject motion + camera motion together.
- Don't write multi-step actions ("drift, then stop, then go").
- Don't re-describe the image contents in the prompt — motion only.
- Don't fight the reference image's direction — match it.
- Don't generate one long clip — chain short ones.

---

## 10. SOURCES (verified May 2026)

- Freepik Kling 2.5 docs — freepik.com/ai/docs/kling-2-5
- Kling 2.5 Turbo Std spec — wavespeed.ai (kling-v2.5-turbo-std)
- Curious Refuge honest review — curiousrefuge.com
- Kling AI prompt/negative guide — ambienceai.com
- Atlas Cloud image-to-video guide — atlascloud.ai
- Vicsee tested image-to-video prompts — vicsee.com
