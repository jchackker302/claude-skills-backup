---
name: heaven-sent
description: Use when Jayson wants a reference image turned into an image-to-video build/reveal animation where materials appear FROM ABOVE (falling from the sky) and assemble into the finished scene, camera fixed. Trigger phrases — "heaven sent", "bumagsak mula sa langit", "tetris style", "falling assembly", "gawa ka ng heaven sent prompt". Also covers the softer "elastic pop-in from the ground" variant when Jayson wants a gentler luxury reveal instead of falling blocks.
---

# Heaven Sent — Falling-Assembly Reveal Prompt

A reusable image-to-video prompt pattern: start from a reference photo's
BARE/EMPTY state, then have every structure/material/furniture piece drop
from directly above and snap into its final position — like Tetris blocks
assembling — until the frame matches the reference's finished state exactly.
Camera is always 100% fixed. Named "Heaven Sent" by Jayson (2026-07-20) —
always use this exact structure when he asks for it.

## When to use which variant

- **Tetris / rapid-fire (default "Heaven Sent")** — pieces fall fast, crisp
  snap-and-lock on impact, mechanical-puzzle rhythm. Use when Jayson says
  "heaven sent," "bumagsak mula sa langit," "tetris," "rapid fire."
- **Elastic pop-in (softer variant)** — elements rise FROM THE GROUND with a
  gentle spring/overshoot-and-settle bounce instead of falling from the sky.
  Use only when Jayson explicitly asks for "luxury/elegant/elastic" instead
  of falling blocks — see `references/elastic-popin-variant.md`.

## Required inputs before writing the prompt

1. **The reference image** — its FINISHED state is the only source of truth.
2. **Study the reference first** — list every real structure/material/
   furniture piece actually visible (flooring/pavers, structure e.g. pergola,
   built-in counters/walls, furniture, lighting fixtures, plants). Never
   invent an element that isn't in the reference (no fountain if there's no
   founture, no furniture that isn't shown, etc — this is the single most
   common mistake, always double-check against the actual image).
3. **Confirm the target model** (Kling 3.0, Seedance 2.0, etc.) — note its
   aspect-ratio enum limits (e.g. Kling 3.0 = 16:9/9:16/1:1 only, no native
   21:9) and adjust the header accordingly.
4. **Confirm total duration** — default 10s unless Jayson specifies otherwise.
5. **Ask Jayson to confirm the exact element list to include/exclude**
   (e.g. he has repeatedly asked to exclude hanging string lights while
   keeping ground/path lights — always check per-project, don't assume).

## Master prompt template

```
MODEL: [MODEL NAME] | Aspect ratio: [MATCH MODEL ENUM] | Duration: [Ns]

STRICT: This is a single continuous shot, image-to-video generation. The camera is completely fixed — zero pan, zero tilt, zero zoom, zero movement of any kind, locked to the exact same front-on framing as the reference image for the entire duration. The final frame of the video must match the reference image exactly — same [KEY ELEMENTS], same lighting, same everything[, EXCEPT (list any explicit exclusions, e.g. no hanging string lights)].

STARTING STATE (0s): The same yard/scene, same trees, same background, same camera angle as the reference — but completely empty and undesigned. [Describe the bare state: no structure, no flooring, no furniture — just the unchanged background elements.]

TETRIS-STYLE FALLING ASSEMBLY — materials drop from directly above and lock into place, building the structure piece by piece from the sky down, like blocks assembling in sequence:

[stage timing] [Flooring/hardscape material] falls from directly above [description of pieces], landing and snapping precisely into place, assembling [X] from the bottom layer upward — each piece drops straight down, impacts with a small settle-bounce, and locks flush.

[stage timing] [Vertical structure elements — posts, walls] fall vertically from above, each dropping straight down and snapping into its exact position the instant it lands.

[stage timing] [Roof/horizontal top elements] fall from above and lock into place across the tops of the vertical elements, completing the structure piece by piece.

[stage timing] [Secondary built structures — counters, walls] fall in stacked sequence, each landing and locking onto the one below it.

[stage timing] [Furniture pieces] drop from above as complete pieces, each landing with a small settle-bounce and locking into its final position.

[stage timing] [Remaining fixtures explicitly included — e.g. ground/path lights only] fall into place in quick succession, snapping into position. [Explicitly restate any excluded items here, e.g. "No hanging string lights or suspended fixtures anywhere, at any stage."]

[final stage] Final piece locks into place, everything holds completely still, matching the reference image's exact final composition, lighting, and framing.

MOTION QUALITY: every piece falls straight down from directly above at a brisk, satisfying pace, impacts with a crisp snap/settle (slight compress-and-release on landing, not a bounce-away), and locks rigidly into its exact final position immediately — precise, mechanical-puzzle-piece assembly, not a slow organic grow.

CONSISTENCY LOCK: background trees, palms, neighboring buildings, sky, and lighting/time-of-day stay completely unchanged throughout — only the falling pieces and the structure they build are in motion. No people, no construction workers, no tools, no machinery, no trucks, no cranes anywhere in the shot — pieces fall and assemble entirely on their own.

FORBIDDEN: any camera movement whatsoever; hard cuts; workers, tools, cranes, or vehicles appearing; [any explicitly excluded fixture, e.g. hanging string lights] anywhere in the shot at any stage including the final frame; pieces fading/morphing in instead of visibly falling and landing; pieces landing out of order or in the wrong final position; final frame differing from the reference image in any material, color, or layout (aside from any stated exclusions); blur or motion smear on the falling pieces; background changing independently of the falling assembly.

OUTPUT: photorealistic, sharp, 4K, smooth 24-30fps motion, single fixed uncut shot, exactly [Ns] seconds, final frame matching the reference image exactly[, except with (excluded items) not present].
```

## Hard rules (lessons already learned, do not repeat)

- **Study the reference before listing elements** — never invent a fountain,
  extra furniture, or a structure that isn't actually in the photo. Confirmed
  mistake on 2026-07-20: assumed a fountain existed when it didn't.
- **Camera is ALWAYS 100% fixed** — zero pan/tilt/zoom, stated in the very
  first sentence, not buried in a bullet list.
- **Exclusions must be repeated in three places**: the opening "same
  everything EXCEPT" line, the specific stage where that item would normally
  appear, and the FORBIDDEN list. One mention is not enough — it can leak
  back in.
- **Verify output against the prompt afterward** — compare the actual
  generated start-frame and end-frame (not two copies of the same reference
  image) against the STARTING STATE and final-match requirements. If both
  frames look identical to the finished reference, the generation failed to
  produce the transformation — flag it, don't assume success.
- **Match aspect-ratio enum to the actual target model** before finalizing —
  Kling 3.0 has no native 21:9 (16:9/9:16/1:1 only); check current model
  specs in `higgsfield-ai-prompt-skill` if unsure.

## Reference

`references/elastic-popin-variant.md` — the softer "luxury elastic pop-in
from the ground" variant, for when Jayson wants elegance instead of a
falling-blocks mechanical feel.
