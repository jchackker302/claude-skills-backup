---
name: vertical-reels-master-rules
description: Condensed master rulebook for ANY vertical reel / storyboard / AI video-image prompting task (Ducon or generic) — the ONE root principle (mentioning a thing = an instruction to render it), the 4 hard rules (zero-mention off-screen objects, camera physics, approach-shot trope override, portrait/backlight bias), the banned-words list, the real-negative-prompt technique, and the script/dialogue duration-fit formula. Read this FIRST as a fast pre-flight check before writing any storyboard panel or video-generation prompt, then go to the full source skills (`gaze-direction-gate`, `ai-video-spatial-gates`, `omni-flash-technique-log`) for worked examples and edge cases. Auto-trigger whenever writing/reviewing image or video generation prompts, multi-panel storyboards, or shot lists.
metadata:
  tags: prompting, storyboard, video-generation, image-generation, spatial-gates, quality-gate, master-rules
---

# VERTICAL REELS / STORYBOARD / VIDEO PROMPTING — MASTER RULES
Packed 2026-09-20/21. Source skills: `gaze-direction-gate`, `ai-video-spatial-gates`, `omni-flash-technique-log` (full detail, worked examples, and the growing bad-phrase/confirmed-pattern registries live in those three skills — read them when a new bug/edge case shows up that isn't covered by this summary). No story bible content here — rules and technique only.

## THE ONE ROOT PRINCIPLE
**To an image/video model, mentioning a thing = an instruction to render it.** No grammatical role (gaze target, background note, distant thing, thing behind the camera) keeps a named thing off-screen. Every rule below is a consequence of this one fact.

## HARD RULE #1 — IF IT IS NOT IN THE FRAME, DO NOT MENTION IT
If the camera faces the character front-on and they're reacting to something off-camera: describe ONLY their face/eyes/body/expression. Never name, position, or describe the object — not even as the target of a gaze. "He looks up, past the camera" = correct. "He looks up at the fireworks" = wrong, the word alone pulls it into frame.

## HARD RULE #2 — CAMERA PHYSICS MUST BE POSSIBLE
A camera can't show what's behind its own lens. Front-facing shot of a character + landmark also claimed visible "ahead of them" = physically impossible, landmark is actually behind the camera. Use side/three-quarter or behind-character angles when both face and landmark must show.

## HARD RULE #3 — APPROACH + MOVING = BEHIND-THE-CHARACTER SHOT, NOT OPTIONAL
Front-facing or three-quarter camera on a character running/moving TOWARD a landmark triggers the trained "hero escapes explosion" cliché — the landmark renders behind the runner even when the story says approach. The only shot that can't be hijacked by this: camera behind the character, following, landmark growing ahead of them.

## HARD RULE #4 — PORTRAIT/BACKLIGHT BIAS (separate from #3)
Even a STATIONARY front-facing reaction shot can pull a landmark/light source in behind the subject as a rim-light/backdrop-glow — a whole stock-photo genre on its own ("person facing camera, fireworks glowing behind them"). Hits still shots too, not just moving ones. Same fix: zero mention (Hard Rule #1).

## BANNED WORDS / PHRASES (always — this list only grows)
- **"professional photography style"** — directly triggers the backlight-bias convention. Use "photorealistic image, high detail film grain, natural lighting" instead.
- **"cinematic," "professional," "alive," "vibrant," "dynamic," "epic," "dramatic"** — vague mood/genre words, no fixed visual meaning, model fills in its own cliché. Test: can this word be pointed at with a finger in a real photo? If no, cut it, describe the literal visible thing.
- **"behind his shoulder" / "behind him" / "ahead of him" for a landmark that's actually the character's destination** — the word "behind" gets taken literally even when meant as photography jargon for "background." Use pure frame-position language instead: "in the upper part of the frame, to the right side."
- **Basic English only, always.** No slang, no double-meaning words, no idioms/metaphors. Short, literal sentences — a diffusion model renders words literally, it does not get figurative language.

## NEGATIVE-PROMPT TECHNIQUE (confirmed working)
- Main descriptive text: always zero-mention (Hard Rule #1).
- **Real, separate negative-prompt field** (a tool's actual negative-prompt input — Midjourney `--no`, SDXL `negative_prompt`, or Nano Banana/Seedream/Kling's own separate field if it has one): legitimate, confirmed working ON TOP OF zero-mention main text. Use it to explicitly list what must not appear per box/shot (e.g. "fireworks, building, explosion, orange glow, bright light source, sky glow").
- **ANTI-PATTERN — never write "NO FIREWORKS VISIBLE" etc. INLINE inside the main descriptive paragraph.** Many model text encoders don't parse negation reliably — it can make the named thing MORE likely to appear, not less (the "don't think of an elephant" failure). Only use negation through a tool's real separate field, never as extra text in the main prompt.

## SCRIPT/DIALOGUE DURATION FIT (Gate S4)
```
usableSpeakingWindow = shotDurationSeconds - 0.5   (buffer: reaction beat + clean cut)
wordsPerSecond = 2.3 normal | 1.8 whispered/shocked | 3.0 shouted/urgent
maxWords = floor(usableSpeakingWindow × wordsPerSecond)
```
Count the actual words in the line, compare to maxWords for that shot's duration/pace.

**BANNED FIXES — do not do these, ever:**
- Never shorten, paraphrase, or edit Jayson's exact given script line to make it fit.
- Never split one line across two shots / across a hard cut — a line stays whole in one shot, start to finish.

**ONLY valid fixes:** (1) lengthen that shot's time slot and shrink others to compensate (keep total duration fixed), or (2) reduce total shot/cell count (fold a silent beat into the start of the next shot as one continuous take instead of its own cut) to free up time.

**Before counting words:** echo the line back CHARACTER-FOR-CHARACTER exactly as given, first. Do not retype/paraphrase from memory while computing the budget — that's how words get silently changed.

## APPLIES EQUALLY TO
Static image storyboards (2x2 grid, 1x3 column, etc.) AND video generation prompts (Kling/Seedance single-block, multi-shot, hard-cut format). Every shot gets the exact same checks as every panel/box/cell.

## REFERENCE IMAGES — NEVER TOUCH
Never modify, crop, recompress, delete, or silently drop a reference image (character face, location, product). If a change is ever needed, ask first, state exactly what and why, wait for yes. Default = pass every reference image through untouched, and restate "must match the reference photo exactly, do not change" in every prompt that uses one.

## NO PR LANGUAGE ON RESULTS
Never describe a fix/output as "perfect," "great," "flawless," etc. before it's actually been rendered/tested. Report facts only: what changed, what check passed/failed, what's still unverified. If it hasn't been generated yet, say so plainly.

## CONFIRMED-WORKING PATTERN, FULL EXAMPLE
Zero-mention main text + separate negative-prompt line per box, on a 3-4 panel storyboard with front-facing reaction shots (no object mentioned) bookended by behind-character shots (object visible, growing closer) — rendered clean, confirmed directly against actual output more than once (James/fireworks storyboard, raiders-mocking storyboard). This is the default template to reuse for any new beat.
