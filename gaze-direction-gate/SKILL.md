---
name: gaze-direction-gate
description: MANDATORY pre-delivery gate for any multi-panel storyboard, shot list, or character-reference prompt that involves a landmark/objective (building, enemy, vehicle, light source, etc.). Verifies that every panel's character facing, gaze direction, and movement direction are logically consistent with where the landmark is and what the character's story intent is (approach vs retreat, curiosity vs flee). Catches "character running away from the thing he's supposed to be running toward" and "character looking away from the thing he's reacting to" errors BEFORE the prompt is sent to image/video generation.
metadata:
  tags: storyboard, screen-direction, eyeline, continuity, gaze, prompt-verification, spatial
---

# GAZE DIRECTION GATE — Screen Direction & Eyeline Consistency

## CORE PRINCIPLE — TO THE MODEL, MENTIONING = RENDERING (2026-09-20, read this before anything else in this file)

To an image or video generation model, there is no such thing as "naming something without showing it." Writing a word is an instruction to draw that thing somewhere in the frame. There is no grammatical role — object of a gaze, background note, thing he is thinking about, thing that is far away, thing behind the camera — that stops the model from pulling it into the picture. The model does not understand off-screen space, memory, or implication. If a word for a thing appears anywhere in a cell's or shot's text, the model will try to put that thing on screen, and it usually puts it in the wrong place.

This is the single root cause behind every version of this bug in this file: "toward the building," "past his shoulder," "looking at the fireworks," "behind the camera's position" — all different wordings, all failed the same way, because all of them named the thing.

**The only fix that works every time: if something must not appear in a shot, do not write its name, position, appearance, or any reference to it at all — not even as the target of a gaze.** Describe only what the camera actually sees in that shot. This principle is the reason the "HARD RULE — IF IT IS NOT IN THE FRAME, DO NOT MENTION IT" below exists, and it overrides every other instinct to "just describe it carefully" — careful wording does not work, zero mention works.

Same root cause, same fix, confirmed independently on a different project: see `ai-video-spatial-gates` skill's Gate S0 (EPIC SERIES Beat 4). Both skills encode the identical rule — run whichever is loaded for the current project.

---

## HARD RULE — IF IT IS NOT IN THE FRAME, DO NOT MENTION IT (2026-09-20, top priority, overrides D9 wording)

If the camera faces the character front-on (character looking toward or past the camera), the thing the character is looking at is on the OTHER side of the camera from the character — outside the frame, not visible. Do not describe that object, building, or landmark anywhere in that cell's/shot's text. Describing it invites the model to place it inside the frame, which is always wrong for this camera angle (there is no correct in-frame position for it — it is physically behind the lens).

**Rule:** for any panel/shot where the character faces the camera (front-on or near front-on) and is reacting to something off-camera, describe ONLY the character — face, eyes, body, expression, direction of gaze. Never name or describe the object/building/landmark itself in that cell — not its position, not its appearance, and not even its NAME as the target of his gaze. "He looks up, past the camera" is correct. "He looks up at the fireworks" is WRONG — the word "fireworks" alone is enough to make the model draw it inside the frame, even with zero position or appearance detail attached. Zero mention, in any form, of what he is looking at. The viewer reads what he's reacting to from earlier/later panels that DO show it from a different angle (camera behind him, or a separate establishing shot).

This replaces trying to carefully word the landmark's position (D9's frame-locking approach) for front-facing character shots — the simplest fix is to not mention the landmark at all when the camera is on that side.

Only describe the landmark in a cell where the camera is positioned so it is actually in front of the lens along with the character — behind the character (following/establishing shots), to the side at an angle where both fit in frame without contradiction, or in a dedicated cutaway shot of the landmark alone.

**Applies equally to video prompts.** This whole gate (D1–D10, the banned-phrase registry, this hard rule) is not just for static image grids — it applies the same way to video generation prompts (Kling/Seedance single-block, multi-shot, hard-cut format). Each shot in a video prompt is checked exactly like a panel/cell in an image grid: same camera-facing check, same off-frame-object rule, same banned words, same behind/ahead trap. A shot where the character faces the camera reacting to something off-screen must not describe that thing — same as a static panel.

---

## WHY THIS EXISTS

Root cause of the DEAD ON MANILA firework storyboard bug: each panel was written independently, describing camera angle and character pose, but nobody tracked WHERE THE LANDMARK IS relative to the character across panels. Result: character stood with his back to the building he was supposedly reacting to, then sprinted "toward" a building that geometry actually placed behind him. This is a spatial-logic bug, same category as gap-detector's canvas-overflow bug — must be caught by explicit calculation, not vibes.

**If a storyboard has 2+ panels sharing a landmark/objective and you have not run this gate, the storyboard is WRONG by default.**

---

## STEP 1 — IDENTIFY THE ANCHOR

For the whole sequence, find the ONE fixed story anchor everything is oriented around. Usually:
- A landmark (building, camp, vehicle, door)
- A light/event source (fireworks, explosion, sun)
- Another character or threat

Write it down: **ANCHOR = [what it is]**

If there is no shared anchor across panels, this gate does not apply — skip.

---

## STEP 2 — DECLARE INTENT PER PANEL

For each panel, state the character's STORY INTENT toward the anchor. Pick one:

| Intent | Meaning |
|---|---|
| APPROACH | character is moving/facing/looking toward anchor because they want to reach it |
| RETREAT | character is moving/facing away because they want distance from it |
| REACT | character is stationary, anchor is off in the distance, character is looking at it (awe, fear, joy) |
| IGNORE | character is deliberately not looking at anchor (used sparingly, must be justified in one line) |
| PASS-BY | anchor is incidental, not the focus of this panel |

If intent is not obvious from context, do not guess — ask the user in one sentence.

---

## STEP 3 — BUILD THE PER-PANEL TABLE

For every panel, fill this table. Do not skip columns.

| Panel | Anchor screen position | Character facing | Character gaze | Character movement | Intent | Status |
|---|---|---|---|---|---|---|

- **Anchor screen position**: where the anchor sits in frame relative to character — "ahead of him," "behind him," "off to his left," "over his shoulder."
- **Character facing**: which way character's body/chest points.
- **Character gaze**: which way character's eyes/head point — this can differ from facing (e.g., looking back over shoulder) but must be stated explicitly, never left implicit.
- **Character movement**: direction of travel, if any. "Stationary" is valid.
- **Intent**: from Step 2.

---

## STEP 4 — THE 4 CHECKS

Run these against every row:

| Check | Rule | FAIL condition |
|---|---|---|
| **D1** Gaze-Anchor Match | If intent is APPROACH or REACT, gaze direction must point toward anchor's screen position | Gaze points away from or perpendicular to anchor while intent says character cares about it |
| **D2** Movement-Intent Match | If intent is APPROACH, movement direction must reduce distance to anchor (anchor must be ahead of travel direction, not behind) | Character sprints/walks with anchor positioned behind them |
| **D3** Facing-Gaze Coherence | If character facing ≠ gaze direction, panel description must explicitly say so ("looking back over his shoulder while running forward") | Facing and gaze silently contradict with no explanation — reads as an editing error, not a choice |
| **D4** Cross-Panel Anchor Continuity | Anchor's screen-relative position (ahead/behind/left/right of character) must change CONTINUOUSLY across panels in a sequence — it cannot silently flip from "ahead of him" in panel N to "behind him" in panel N+1 unless the character explicitly turned/reversed and that turn is described | Anchor teleports sides between panels with no described turn |

---

## STEP 5 — OUTPUT FORMAT

```
GAZE DIRECTION GATE — [sequence name]
ANCHOR: [e.g. "the fireworks building"]
═══════════════════════════════════════════

| Panel | Anchor pos | Facing | Gaze | Movement | Intent | Status |
|---|---|---|---|---|---|---|
| TL | ahead, 2 blocks | toward anchor | toward anchor | stationary | REACT | PASS |
| TR | behind him | away from anchor | up/past camera | stationary | REACT | FAIL D1, D3 |
| BL | not visible | n/a | up, unclear | stationary | REACT | FAIL D1 (ambiguous) |
| BR | ahead, closer | toward anchor | toward anchor | sprinting toward | APPROACH | PASS |

VIOLATIONS:
- TR: Intent is REACT (character should be marveling at anchor) but anchor placed BEHIND him and gaze sent "past camera" — contradicts D1. Fix: put anchor ahead of him, gaze up toward it.
- BL: gaze direction vague ("up") with no anchor position stated — D1 unverifiable. Fix: state anchor is ahead/above, gaze toward it.

AUTO-FIX APPLIED:
- TR: rewrote to over-the-shoulder shot, anchor ahead down the street, character facing it, head tilted back looking at bursts directly above it.
- BL: added "distant firework bursts blurred above and ahead of him" to anchor gaze target.
```

---

## STEP 5.5 — D6 BASIC ENGLISH LOCK (mandatory, system-wide, 2026-09-20)

Diffusion models take words literally — they do not understand intent, only match words to the nearest visual pattern. Relational/advanced English words fail because there is no coordinate attached to them. This is what caused the original bug: "toward," "alongside," "ahead of him" have no fixed position, so the model guessed wrong.

**Rule: every panel description must use basic, simple, literal English only.**

| Banned | Why | Use instead |
|---|---|---|
| toward, ahead, alongside | relational, no fixed position | "in the center of the frame," "at the top of the frame," "near the bottom" |
| charges, sprints, dashes | figurative/intense verbs, inconsistent render | "runs," "his legs move fast" |
| dead-on, axis, vector, anchor | advanced/jargon, model may not map to visuals | "in the middle," "straight line," "same spot" |
| idioms, metaphors, wordplay | not visual, ignored or rendered wrong | plain literal description of what a camera would see |

**D6 check:** for every panel, re-read the sentence and ask: "Could this word confuse someone learning English?" or "Does this word have more than one meaning?" If yes — FAIL D6, replace with the simplest literal word.

This check runs on EVERY prompt in the system, not just storyboards with a shared anchor — apply D6 even when D1–D5 don't apply.

---

## STEP 5.6 — D7 CAMERA-PHYSICS FEASIBILITY CHECK (mandatory, 2026-09-20)

A camera can only show what is in front of its lens. If a panel asks for BOTH (a) a camera facing the character's face head-on, front-on, and (b) the destination landmark visible in the same frame in the direction of travel — this is IMPOSSIBLE. The landmark the character is running toward sits behind the camera in that setup, not in frame. No wording fix solves this — it needs a different shot type.

**Before writing a panel, ask: can a real camera in this exact position actually see both the character's face/front AND the landmark at the same time?**

| If you need to show | Use this camera setup | NOT this |
|---|---|---|
| Character's face while running toward a landmark | Camera to the side (three-quarter angle), landmark visible past the character's shoulder or ahead on the path | Camera dead-on in front of a runner with the landmark also "ahead" — impossible, landmark would be behind the lens |
| Character's back while running toward a landmark | Camera behind the character (over-the-shoulder / following shot) — landmark grows larger straight ahead | — |
| Both character's face AND landmark clearly, character stationary | Camera to the side, or behind character looking past their shoulder at the landmark | Camera directly behind the landmark facing the character — landmark would be behind the camera |

**D7 check:** for every panel with a camera position AND a landmark position stated, physically place yourself at the stated camera position and ask what a lens pointed at the stated subject would actually capture. If the landmark is not in the same half-space as the lens direction, FAIL D7 — change the camera angle to a side or behind-character setup instead.

---

## STEP 5.7 — D8 TROPE OVERRIDE CHECK (mandatory, 2026-09-20)

Diffusion models carry strong compositional bias from training data. One of the strongest: "person running/facing toward camera with an explosion, fire, or landmark visible behind them" — this is the standard action-movie-poster / stock-photo escape trope. If a panel asks for the character's face or front visible WHILE approaching a landmark, the model will keep placing the landmark behind the character (reading as "escaping danger") even when the words say "approaching" — because that visual pattern is trained far more often than "running toward a distant goal, goal ahead and growing."

**Rule:** if intent is APPROACH and the character is running/moving (not stationary), do NOT use a front-facing or three-quarter-facing camera. Use a behind-the-character (over-the-shoulder / following) shot as the default, not an option. This is the only setup the escape-trope cannot hijack, because there is no "face vs background" composition for the model to default to — the landmark can only be ahead of the character, growing larger, with no alternate cliché to fall into.

**D8 check:** for every panel where intent = APPROACH and character is moving, camera must be behind-the-character. If a front or three-quarter camera is used for a moving-approach panel, FAIL D8 — rewrite as a following shot.

---

## STEP 5.8 — D9 PORTRAIT BACKLIGHT BIAS CHECK (mandatory, 2026-09-20)

A second, separate bias — NOT the same as D8's escape trope. "Professional photography style" / "cinematic photography" prompt language itself trains toward a specific portrait convention: a bright or colorful light source (sunset, neon, fireworks, fire) placed BEHIND a front-facing subject as a rim light / backlight / glowing backdrop. "Person facing camera with fireworks glowing behind them" is its own huge stock-photo and portrait genre — this fires even when the character is completely STATIONARY, not just when running. D8 alone does not catch this because D8 only guards moving-approach shots; this bias hits still REACT shots too, the moment the camera faces the character's front.

**Rule:** any panel where the camera faces the character's front or three-quarter-front AND a landmark/anchor must be visible in the same shot needs explicit anti-backlight language, or the model will silently move the anchor behind the character as a glow backdrop and disconnect it from the stated geography (it may even drop the specific landmark and render generic ambient light instead).

For these panels, state explicitly:
- Where the anchor sits in the frame relative to the character (not just "ahead," but "small, in the background, over his left shoulder, in sharp focus").
- That the anchor is in focus, not a blurred glow — deny the soft-bokeh-backdrop treatment: "the building is sharp and clear in the background, not blurred."
- If possible, keep the anchor at least partly on the SAME side of the frame the character's face/gaze is pointed toward, not scattered as ambient overhead light.

**D9 check:** for every front-or-quarter-facing panel with a required anchor, does the description explicitly lock the anchor's frame position AND deny the blurred-backdrop treatment? If not, FAIL D9 — add both lines before sending the prompt.

**BANNED STYLE PHRASE:** never use "professional photography style" or "professional photography" anywhere in a prompt that also has D9 conditions (front-facing character + required anchor). That exact phrase is a confirmed trigger for the portrait-backlight bias. Use "photorealistic image, high detail film grain, natural lighting" instead. Re-check the FULL prompt text for this phrase before delivering — a fix applied to one panel does not remove a banned phrase left in the shared style block at the top.

---

## STEP 0.5 — KNOWN BAD PHRASE REGISTRY (persistent, read before writing ANY prompt)

This is a running log of phrases confirmed to cause a specific rendering error, found by testing actual output against intent. Read this list FIRST, before drafting any panel. Never use a phrase in this list. When a new phrase is caught causing a bug, ADD IT HERE immediately — this registry only grows, never gets cleared.

| Phrase | Confirmed problem | Use instead |
|---|---|---|
| "professional photography style" | Triggers portrait rim-light/backlight convention — pushes bright anchor (fireworks, fire, sunset) behind a front-facing subject as glow-backdrop, ignoring stated geography | "photorealistic image, high detail film grain, natural lighting" |
| "cinematic" | Vague style word, no fixed visual meaning, model fills it in with its own trained cliché (often the same backlight/trope bias) | Describe the literal camera position, lens distance, and light source directly instead |
| "professional" | Vague, no fixed visual meaning, same risk as above | Drop it — describe the literal thing you want (sharp focus, real-looking skin, natural light) |
| "alive" / "vibrant" / "dynamic" / "epic" / "dramatic" | Vague mood words, not literal — no camera or model can render a "mood," only a model's generic guess at one, unpredictable result | Describe the literal thing that creates that feeling: exact light color, exact body position, exact facial expression |
| "toward", "ahead of him", "alongside" (as the only spatial cue) | Relational, no fixed coordinate — model guesses direction, often wrong | State literal frame position: "in the center of the frame," "at the top," "behind his right shoulder" |
| front-facing or three-quarter camera + character running/approaching a landmark | Triggers the "hero escapes explosion" trope — landmark rendered behind the runner even when narrative says approach | Behind-the-character following shot (see D8) |

**General rule (not just this table):** any word with more than one common meaning, or any word that names a mood/feeling/genre instead of a literal visible thing, is banned from prompts. Test: can this word be pointed at with a finger in a real photo? If no — it is vague, remove it and describe the literal visible thing instead.

**CONFIRMED WORKING (2026-09-20):** the James/fireworks/building 4-box storyboard passed all checks after applying the "IF IT IS NOT IN THE FRAME, DO NOT MENTION IT" hard rule + D8 behind-character running shot + zero-mention off-frame gaze. Front-facing panels described only gaze/expression with no object name; behind-character panels kept the landmark ahead and growing. Confirmed correct in the actual rendered image, not just the prompt text.

**"Behind his shoulder" trap (added 2026-09-20, self-caught):** never write "behind his shoulder" / "over his shoulder" / "behind him" for a landmark that is actually AHEAD of the character on their path (their destination, the direction they are walking or running toward). Even though this is normal photography language for "visible in the background of a front-facing shot," a diffusion model reads the word "behind" literally and will place the landmark behind the character's body — opposite of the true geography, recreating the exact bug this gate exists to catch. When a landmark is ahead of the character's path but needs to appear in the same frame as their face, describe it with pure frame position only, no body-relative words: "the building can be seen in the upper part of the frame, to the right side, sharp and clear, still down the road he is walking on." Never use "behind," "ahead," "in front of," or "beside" relative to the character's body when describing a landmark that must visually read as their destination.

**Rule:** before delivering any prompt, scan the FULL text (style block + every panel/shot) against this table. A fix applied to one panel does not clear a banned phrase sitting elsewhere in the same prompt.

---

## STEP 6 — RECOVERY

1. If any row FAILS: do not send the prompt. Rewrite the panel's facing/gaze/movement/anchor-position language so it passes D1–D4.
2. Re-run the table on the fixed panel only — don't re-derive the whole sequence.
3. If intent itself is ambiguous (you don't know if character should approach or retreat), stop and ask the user ONE question — do not guess on a load-bearing story beat.
4. Only deliver the prompt when every row is PASS.

---

## CRITICAL RULE

**Anchor position is not decoration — it's a coordinate.** Every time a panel description says where a character is looking, moving, or facing, that direction must be checked against where the anchor actually sits in that same panel's geometry. "He looks up at the fireworks" is meaningless if the fireworks/building were just placed behind him two lines earlier.
