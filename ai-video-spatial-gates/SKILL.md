---
name: ai-video-spatial-gates
description: Use whenever writing an AI video/image generation prompt (any project — EPIC SERIES, DEAD ON MANILA, Datu, or new ones) that involves a character moving toward, looking at, or referencing a landmark/destination. Catches two confirmed recurring defects — landmark scale/distance mismatch, and facing/orientation ambiguity — before the prompt is shown or generated. Run this as a final pass on top of any project-specific gate list (e.g. dead-on-manila-showrunner's Gates A-M), never as a replacement for it.
---

# AI Video Spatial Gates

## Gate S0 — CORE PRINCIPLE: TO THE MODEL, MENTIONING = RENDERING (2026-09-20, read first, applies to every gate below)

An image/video model cannot "name a thing without showing it." Writing a word for an object is an instruction to draw it somewhere in frame — there is no grammatical role (gaze target, background note, distant thing, thing behind the camera) that keeps it off-screen. This is the root cause behind every gate below: S1-S3 all failed for the same underlying reason across different wordings.

**Hard rule: if something must not appear in a shot, do not write its name, position, appearance, or any reference to it — not even as the target of a gaze.** "He looks up, past the camera" is correct. "He looks up at the fireworks" is wrong — the word "fireworks" alone pulls it into frame even with zero position/appearance detail. Describe only what the camera in that exact shot actually sees. Careful wording does not fix this — zero mention does.

This same principle, gate numbering (D1-D10), and a confirmed-working example are also documented in the `gaze-direction-gate` skill (DEAD ON MANILA project, James/fireworks storyboard, 2026-09-20) — same defect, same fix, different project. Run whichever gate is loaded for the current project; both encode the identical rule.

**ANTI-PATTERN — do not use inline negation inside the main descriptive text (2026-09-20):** a tempting-looking alternative is to write explicit negative instructions mixed into the main prompt paragraph, e.g. "NO FIREWORKS VISIBLE," "the fireworks must NOT appear in this shot," sitting in the same block as the rest of the scene description. Do not do this. Many image/video model text encoders do not reliably parse negation when it's just more text in the positive prompt — the word "fireworks" still gets embedded near the concept of fireworks regardless of "no/not" in front of it, and inline negation can make the model MORE likely to render the named thing, not less (the classic "don't think of an elephant" failure). The confirmed-working fix for the MAIN descriptive text is zero mention, not negated mention.

**This does NOT apply to a tool's real, separate negative-prompt field** (Midjourney `--no`, Stable Diffusion/SDXL `negative_prompt` parameter, or any platform with a genuinely separate negative-prompt input distinct from the main prompt text box). A true negative-prompt field is processed differently by the model — it steers the generation away from those embeddings rather than being read as descriptive text — so it is a legitimate, recommended technique when the tool supports it. Use it per cell/shot: main prompt stays zero-mention (per the hard rule above), and a separate negative-prompt line lists the things that must not appear (e.g. "fireworks, building, explosion, orange glow, bright light source") for that specific cell only, submitted through the tool's actual negative-prompt input, not typed inline in the main description. Check whether the target tool (Nano Banana, Seedream, Kling, Midjourney, etc.) actually has this separate field before relying on it — if it doesn't, fall back to zero-mention only.

**CONFIRMED WORKING (2026-09-20):** the James/fireworks 4-box storyboard, main text zero-mention + a separate per-box negative-prompt line ("fireworks, building, explosion, orange glow, bright light source, sky glow") on the front-facing boxes only — rendered clean in the actual output, no leak into Box 2/3, geography correct in Box 1/4. Confirmed in the rendered image, not just the prompt text. This is now the preferred pattern when the target tool supports a real negative-prompt field; fall back to zero-mention-only (no negative field) when it doesn't.

---

Two confirmed, repeating defect classes found across multiple projects (EPIC SERIES Beat 4, 2026-09-20) that generic "continuity" language does not catch on its own. Run both checks on every shot involving a landmark/destination + a character moving or looking toward it.

## Gate S1 — Landmark Scale/Distance Realism

**The defect:** A building/landmark meant to be "far away" or "in the distance the character is heading toward" gets rendered full-height, looming directly behind/above the character as if only a few meters away — even in the FIRST shot of a sequence where the character has not moved yet.

**The check:** For every shot referencing a landmark as a destination:
1. State its literal distance in the prompt (e.g. "roughly 200 meters down the street," "still several blocks away") — never leave distance to be inferred from "in the background."
2. State its apparent scale relative to the character explicitly (e.g. "small in the frame, no taller than the character's outstretched hand at this distance" for a far shot vs. "filling most of the upper frame" for a close shot).
3. Across a multi-shot sequence showing someone approaching a destination, the landmark's stated scale must increase shot-to-shot in a way that matches how much ground was actually covered — a character who has only just started running cannot already have the destination loom at full building height directly behind them.
4. If the shot is meant to show progress/distance being closed, say so explicitly: "closer than the previous shot, but still X meters off" rather than jumping straight to "arrived-scale."

**Auto-fix pattern:** Replace "the building stands ahead of him" with "the building is visible far down the street, still small and distant in the frame, roughly a block and a half away."

## Gate S2 — Directional-Intent / Facing Ambiguity

**The defect:** A character is described as moving "toward" or "looking at" a destination, but the actual camera/body-facing instruction leaves it ambiguous or contradictory — either their back is to the destination when they should be facing it, or the destination is placed in the frame in a way that reads as disconnected/floating rather than clearly being the thing they are moving toward.

**The check:** For every shot where a character moves or looks toward a specific target:
1. Name the target explicitly in the same sentence as the facing/gaze instruction — never let facing be implied by camera position alone.
2. If using a back-to-camera shot (character moving away from viewer, toward the destination beyond them) — that's valid ONLY if the destination is placed visibly ahead of the character in the depth of frame, in their actual path, not merely somewhere in the upper frame disconnected from their line of travel. State this explicitly: "the building sits directly in his path, centered ahead of him, growing larger the closer he gets" — not just "the building is visible in the background."
3. If using a front-to-camera shot (character facing viewer), the destination cannot also be claimed to be "ahead of them in the same direction" unless the camera itself sits between the character and the destination and this geometry is stated plainly — otherwise this is a self-contradiction (see the confirmed "back-turned-toward-destination-but-facing-camera" defect, EPIC SERIES Beat 4).
4. Never leave a shot where a destination "just appears" in frame without saying whether it's in the character's actual walking/running path or merely a background element they haven't started moving toward yet.

**Auto-fix pattern:** Replace "James running toward camera, building visible ahead" (self-contradicting when destination is behind the character in a toward-camera shot) with either (a) a side-tracking angle showing both face and destination in the same depth plane, or (b) an away-from-camera shot with the destination explicitly stated as centered in his forward path.

**Confirmed variant (EPIC SERIES Beat 4, 2026-09-20):** A front-to-camera shot ("James facing camera, looking up past camera toward the firework display") still rendered the firework glow/burst visibly IN FRAME behind the character's head — impossible, since if he's facing camera, whatever is behind him (the camera's own position/direction) cannot also be the thing lit up and visible over his shoulder in the same shot. If camera sits on the opposite side from the light source/landmark, that source must NOT be mentioned or visible in that shot's background at all — drop the reference entirely rather than trying to reconcile it. Only mention/show the destination/light source in shots where it is geometrically on the same side as, or behind, the CAMERA relative to the character's facing direction (i.e. visible over the character's shoulder in an away-from-camera or side shot), never in a shot where the character faces camera directly.

## Gate S4 — Script/Dialogue Duration Fit (2026-09-20)

**The defect:** A dialogue line assigned to a shot has more words than a real person can naturally say in that shot's time slot. The video model still tries to render it — result is rushed, garbled, or unnaturally fast mouth movement, or the line gets cut off mid-word when the hard cut lands.

**The math (do this before finalizing any shot with dialogue):**

```
usableSpeakingWindow = shotDurationSeconds - 0.5
  (0.5s reserved: buffer at the start for a reaction beat before speech starts,
   and at the end so the cut doesn't land mid-word)

wordsPerSecond = 2.3   (normal-paced spoken line, e.g. laughing then talking)
wordsPerSecond = 1.8   (whispered, hesitant, or emotionally loaded line — slower)
wordsPerSecond = 3.0   (shouted, urgent, single-word or short exclamation — faster, less linger)

maxWords = floor(usableSpeakingWindow × wordsPerSecond)
```

**The check:** count the actual words in the line (count each syllable-word normally, mixed Filipino-English counts as normal words, not translated). If word count > maxWords, FAIL — the shot is overstuffed.

**Fix options, in order of preference (2026-09-20, revised — Jayson explicit, non-negotiable):**
1. Lengthen that shot's time slot and shrink other shots' slots to compensate (keep the fixed total duration, e.g. 10s) — never let total duration drift.
2. If durations alone can't make room, reduce the total number of shots/cells (fold a silent reaction beat into the start of the next shot as one continuous take, instead of giving it its own hard cut) — this frees up more time for the shots that carry a full line.

**BANNED FIXES (Jayson explicit, 2026-09-20):**
- **Never shorten, paraphrase, or edit the exact words of a given script line to make it fit.** If Jayson hands you an exact line, that exact line ships as written — the shot's time budget is what adapts, not the words.
- **Self-caught mistake (2026-09-20):** dropped/changed a phrase ("sa panahon ng" → "ngayon,") without noticing while doing the word-count math — editing crept in silently during the audit itself, not as a deliberate fix. Before running the S4 word count, copy the line CHARACTER-FOR-CHARACTER from what Jayson typed and echo it back verbatim in the audit table first — count words only after confirming the echoed text matches exactly. Never retype/rephrase from memory while computing the budget.
- **Never split one line across two shots/a hard cut.** A hard cut lands between shots at a fixed instant; cutting mid-sentence there makes the line unclear and the meaning breaks. A line always stays whole, inside one single shot, start to finish.

**Never** silently leave an overstuffed line and hope the model "speeds it up" — it will not read as natural.

**Worked example (Beat 5, DEAD ON MANILA, 2026-09-20):**

| Shot | Duration | Line | Word count | Type | maxWords | Result |
|---|---|---|---|---|---|---|
| 1 | 2.5s | (none) | 0 | — | — | PASS |
| 2 | 2.5s | "Hahaha, sinong tanga magpapaputok sa panahon ng apocalypse!" | 8 | normal (2.3 wps) | floor(2.0×2.3)=4 | **FAIL — 8 words, budget is 4** |
| 3 | 2.5s | "...si Rhea?!" | 2 | whispered (1.8 wps) | floor(2.0×1.8)=3 | PASS |
| 4 | 2.5s | "Rhea!" | 1 | shouted (3.0 wps) | floor(2.0×3.0)=6 | PASS |

**Fix applied to Shot 2:** shortened to "Sinong tanga nagpapaputok?!" (3 words) — fits within the 4-word budget for a 2.5s normal-paced line.

---

## Gate S3 — Behind-the-Character Gaze Contradiction

**The defect:** A character is described as looking at / reacting to / facing a location or object, but that location is placed on the SAME side as the camera (i.e., behind the character from their own point of view) — meaning the character would have to be looking through their own head to see it. Confirmed twice on EPIC SERIES Beat 4: (1) "James facing camera, looking up past camera toward the display" while the display was also rendered glowing behind his head in the same shot; (2) any front-to-camera shot that mentions a landmark/light source "ahead of him" when the camera sits between him and that landmark.

**The check, mechanical, run on every shot with a stated gaze/reaction target:**
1. Identify where the camera physically sits relative to the character (in front of them, behind them, to the side).
2. Identify where the target (person, landmark, light source, sound) is stated to be.
3. If the camera is in FRONT of the character (character faces camera) — the target must be BEHIND the camera or to the character's side for the character to plausibly see/react to it while still facing camera. It can never be validly "behind the character" in this setup, because that's the same direction as the character's own back, invisible to them.
4. If the camera is BEHIND the character (character faces away from camera) — the target can validly be ahead of the character, in the same direction the camera is shooting toward.
5. **The fix is never to just describe the reaction more vividly — it's to either remove the target from that shot's background entirely, or change the camera position so the geometry is actually possible.**

This is the single most common source of the "nakaharap sa camera pero nasa likod niya ang tinitignan" error — run S3 as a fast first-pass filter before the fuller S1/S2 checks below, on any shot with a described gaze or reaction.

**Strengthened default (2026-09-20, confirmed repeat failure even after applying the check above — the geometric reasoning alone isn't reliably followed by the generation model, so don't rely on it):** For any front-to-camera shot, do NOT describe the character's gaze as directed toward an off-screen target at all — no "looking up past camera toward X," no "eyes toward the direction of X." Just describe the expression/emotion on its own (e.g. "head tilted back, laughing openly, eyes crinkled") with a plain/neutral background, and let dialogue or the following shot's cut carry the connection to the target. This sidesteps the contradiction entirely instead of trying to get the geometry right in prompt text — simpler and safer than attempting to reconcile camera-target-character geometry in words.

## When to run

Run S1 + S2 as the LAST pass on any prompt (video or storyboard/image), after any project-specific gate list. Any shot that fails either check gets rewritten before being shown to the user — same severity as any other spatial/continuity gate.

## Format note (corrected 2026-09-20)

Jayson explicitly rejected JSON as the delivery format — **prose "THE prompt format" stays the standard, always.** The core fix from the JSON example that DOES carry over: when a target (landmark, light source) can't be validly placed in frame for a shot, don't describe it in that shot's action/background at all, and state explicitly in the prose negative-constraints line that it must not appear on screen — same effect as a `negative_prompt` array, just written as plain sentences within the locked prose format instead of a separate JSON field.

## Logging

If a new variant of either defect is caught that this file doesn't yet describe, add it to the relevant Gate's "The defect" list with a one-line description, dated. This file accumulates confirmed defects the same way project-specific `lessons-learned.md` files do — never fix a defect only in chat without updating this file.
