---
name: image-realism-default
description: >
  ALWAYS-ON default quality layer for ANY image-generation prompt Jayson builds
  (Nano Banana Pro, Higgsfield Soul, Midjourney, Kling image, Ducon character/scene
  sheets, car/villa stills, ads). Auto-injects anti-AI / anti-plastic realism so
  outputs "feel shot, not generated." Trigger on ANY request to write/edit an image
  prompt, character sheet, scene prompt, or "make it realistic / not plastic / not AI".
  Encodes the core principle (imperfection matched to the target look), two proven
  realism recipes (candid phone-real + luxury editorial), the waxy-studio danger zone
  to avoid, the anti-AI realism cue block, and the anti-plastic negative list. Apply by
  default to every image prompt unless Jayson says "raw / no realism layer".
---

# Image Realism — Default Quality Layer

## THE LAW
Every image prompt Jayson writes gets a realism layer by default. AI looks fake because
it is **too clean** (poreless skin, perfect symmetry, sterile lens, soft glow). Realism =
**add back the imperfections a real camera + real world have** — matched to the target look.
Never ship a "default AI portrait" (soft, waxy, flat-studio, glowing) — that is the fake zone.

## CORE PRINCIPLE (derived from real image teardowns, 2026-07-28)
> Realism ≠ VHS. Realism ≠ "perfect." Realism = **the RIGHT kind of imperfection for the
> look you want.** Same imperfection helps one shot and hurts another — context decides.

Proof from two real AI images studied:
- **Candid car selfie** = looked REAL → flat light + casual crop + phone softness + gritty skin + mundane setting.
- **Studio portrait (tiara/sailor)** = looked FAKE → same flat light BUT + waxy smooth skin + soft dreamy glow + plastic costume. → the "AI portrait" danger zone.

## PICK THE RECIPE BY SHOT TYPE

### Recipe A — CANDID / PHONE-REAL (UGC, lifestyle, casual moments)
Best when the shot should feel *grabbed*, authentic, everyday.
Inject:
- amateur phone-selfie framing, slightly off-center / high or low angle, imperfect crop
- flat natural ambient light (window/overcast), no studio key
- mild phone-sensor softness, faint compression noise
- gritty real skin — visible pores, uneven tone, faint redness, minor blemishes, NO airbrush
- mundane real environment with believable clutter (car interior, room, street)
- flyaway hairs, relaxed unposed expression, natural asymmetry
- real catchlights, natural (off-white) sclera

### Recipe B — LUXURY EDITORIAL (hero shots, Ducon ad, premium, "expensive")
Best for rich/clean/magazine looks (Ferrari, villa, Bleu-de-Chanel man). SHARP, not soft.
Inject:
- real full-frame camera + 85mm f/1.8 (portrait) or 24–35mm (scene); shallow DOF, tack-sharp eyes
- directional soft key light with believable shadow falloff — NOT flat, NOT shadowless
- skin: visible pores + subsurface scattering + natural asymmetry + faint imperfections; NO wax
- subtle film grain / sensor noise in shadows, faint chromatic aberration on hi-contrast edges, gentle vignette
- realistic fabric weave + natural wrinkles/creases (linen, leather, silk)
- natural true-to-life color grade — NOT oversaturated, NOT beauty-filter, NOT HDR

### DANGER ZONE — never default here
soft dreamy studio + smooth/waxy skin + shadowless flat light + glow = instant "AI portrait."
If a prompt is drifting here, switch to Recipe A or B.

## ANTI-AI REALISM CUE BLOCK (paste into every human image prompt)
```
authentic real photograph, shot on a real camera, NOT an AI render.
Skin: visible pores, natural micro-texture, subsurface scattering, subtle uneven tone,
faint natural redness (nose/cheeks/ears), a few real imperfections (small mole/freckle),
light natural oil sheen on T-zone. Natural facial asymmetry (eyes/brows not identical).
Moist realistic eyes with genuine catchlights, natural off-white sclera with faint veins.
Individual hair strands with a few flyaways; beard with real stubble texture and visible skin.
Real optics: shallow depth of field, fine film grain / subtle sensor noise, faint chromatic
aberration, gentle vignette. Natural directional light with believable soft shadows.
Natural true-to-life color, not oversaturated, no beauty filter.
```

## ANTI-PLASTIC NEGATIVE LIST (append to every image prompt's negatives)
```
plastic skin, waxy skin, airbrushed skin, poreless skin, over-smoothed skin, glossy shiny skin,
wax figure, mannequin, doll-like, uncanny valley, CGI, 3D render, video game character,
cartoon, illustration, perfect facial symmetry, dead glassy eyes, lifeless AI stare,
pure white sclera, fake perfect teeth, beauty filter, Instagram filter, heavy retouching,
overprocessed HDR, oversaturated colors, painted helmet hair, soft dreamy glow, flat shadowless studio glow
```

## NON-HUMAN SUBJECTS (cars, villas, pavers, products)
Pair with `anti-ai-look-outdoor-landscaping` (10 rules): micro-dust in joints, subsurface
scatter on plants, edge micro-chips, asymmetry, chromatic aberration + vignette. Same law:
add believable imperfection, keep it sharp and premium.

## HOW TO APPLY (default behavior)
1. On ANY image-prompt build/edit → detect shot type (candid vs editorial vs non-human).
2. Inject the matching recipe + the anti-AI cue block + the anti-plastic negatives.
3. For consistent human characters, prefer **Higgsfield Soul ID** (realism trained-in) over
   hand-locking; use this layer on top for Nano Banana / Midjourney / Kling image.
4. Skip ONLY if Jayson says "raw / no realism layer / keep it clean-render".

## PAIRS WITH
`anti-ai-look-outdoor-landscaping` (non-human surfaces) · `higgsfield-soul-id` (trained
character consistency) · `nano-banana-pro-prompts-recommend` · `cinematic-director`
(shot/lighting direction) · Ducon ad workflow.
