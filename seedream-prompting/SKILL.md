---
name: seedream-prompting
description: Prompt formula + ref-image drift fix for Seedream 4.5 (ByteDance image model). Trigger on "seedream", "seedream 4.5", ref-image replication questions for this model.
---

# Seedream 4.5 Prompting

## Why ref-replication sometimes fails (mechanism)

Model does NOT copy-paste ref image. It re-generates from a compressed embedding (CLIP/DINO-like encoder) of the ref + text prompt, both feeding the same cross-attention layers. Text and image signal compete — whichever is stronger/clearer wins.

Failure triggers, ranked:
1. Small/fine detail (exact text, logo, hex color) — encoder compression loses pixel-level info.
2. Prompt describes something the ref doesn't show — text wins, image loses, output drifts.
3. No seed lock — diffusion sampler is probabilistic, same input still varies run to run.
4. Low-res/compressed ref upload — less signal to encode.
5. Unusual pose/angle far from training distribution — model "corrects" toward familiar poses.

Fix stack (apply in order): lock seed once good result hits → prompt only what's actually in ref, no contradicting additions → push ref-image weight/strength param higher if available (less denoise = closer copy) → upload highest-res ref possible → accept exact text/logos won't be pixel-perfect, fix in post instead of fighting the model → split complex scenes into passes (subject first, then background/comp) instead of one mega-prompt.

## Prompt formula

```
[SUBJECT] + [ACTION/POSE] + [ENVIRONMENT/SETTING] + [CAMERA] + [LIGHTING] + [STYLE/MEDIUM] + [DETAIL MODIFIERS] + [NEGATIVE/EXCLUDE]
```

1. **SUBJECT** — specific, not generic. "a 30yo woman with short black hair" > "a woman."
2. **ACTION/POSE** — one clear verb-driven action. "leaning against wall, arms crossed" > "standing around."
3. **ENVIRONMENT** — location + time + weather/atmosphere.
4. **CAMERA** — shot type + lens + angle ("medium shot, 35mm, eye-level"). Highest-leverage slot most people skip.
5. **LIGHTING** — direction + quality + color temp ("backlit, soft diffused, warm 3200K").
6. **STYLE/MEDIUM** — one style word only ("photorealistic," "cinematic film still"). Don't stack contradicting styles.
7. **DETAIL MODIFIERS** — texture/material callouts ("visible skin pores, fabric wrinkles, film grain") — reduces plastic/AI look.
8. **NEGATIVE/EXCLUDE** — if param supported ("no text, no watermark, no extra fingers").

Order matters — model weights earlier tokens heavier. SUBJECT + ACTION always first.

**Ref-image mode (img2img):** drop half the SUBJECT/ENVIRONMENT text (ref already carries it) — only specify what changes (new action, new camera angle, style shift). Overloading text when ref already shows it = text-vs-image drift fight.

**Anti-pattern:** stacking 3+ style adjectives ("hyperrealistic, 8k, cinematic, dramatic, epic, masterpiece") — junk tokens, model averages into mush. One style word, rest of budget goes to camera/lighting specificity.

## Ready-to-fill template

```
[subject desc], [action], in [environment], [time/weather].
[shot type], [lens]mm, [angle].
Lighting: [direction], [quality], [color temp].
[style/medium]. [texture/detail callouts].
```
