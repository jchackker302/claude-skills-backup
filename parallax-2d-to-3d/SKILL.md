---
name: parallax-2d-to-3d
description: Jayson's locked system for 2D-to-3D (2.5D parallax) video production — still images turned into depth-animated shots in After Effects. Composition rules, layer patterns, prompt formats (main image + layer-split), storyboard style, and AE camera specs. Apply whenever Jayson asks for 2d-to-3d, parallax, "buhayin ang image", collage-documentary reels, or storyboards for parallax videos. Works for any brand/project (Ducon, cars, personal).
---

# 2D-TO-3D PARALLAX SYSTEM (LOCKED RULES — Jayson, 2026-07-16)

## COMPOSITION RULES (bawat frame/scene — non-negotiable)

1. **Subjects per scene: 1 to 3 MAX.** Hindi laging 3 — gamitin lang kung kailangan.
2. **Dalawang layer pattern LANG:**
   - **Pattern A**: foreground / subject / background (3 layers)
   - **Pattern B**: subject / background (2 layers)
   Bawal mas kumplikado. Bawat scene i-declare kung A o B.
3. **Laging may emotion** — facial expression o body language ang nagdadala ng kwento.
   **BAWAL ang galit/anger.** Allowed: worry, doubt, curiosity, hope, wonder,
   focus, relief, joy, pride, calm.
4. **Output laging 1080x1920 (9:16)** unless sinabi ang iba.
5. **DEFAULT CAMERA QUALITY (locked, Jayson 2026-07-16): 35mm cinema film stock.**
   Bawat main-image at scene prompt, laging isama ang quality block:
   `shot on 35mm film, Kodak Vision3 500T film stock, fine organic film grain,
   halation glow on highlights, soft highlight roll-off, natural color response,
   subtle vignette` — Portra 400 look kung mas warm/portrait ang scene,
   Ektachrome kung mas crisp/saturated. HINDI plain digital-clean. Ang grain at
   halation ang nagtatago ng AI-look at nagbibigay "evidence of capture."
   Iwasan: `oversharpened, digital clean, plastic, HDR-look, oversaturated`.

## PROMPT DELIVERY RULE

Bawat shot/scene, DALAWANG prompt set LAGING kasama:
1. **MAIN IMAGE prompt** — buong frame generation/cleanup (JSON structured format)
2. **LAYER-SPLIT prompts** — per pattern:
   - Pattern A: PASS A far/background clean plate (inpainted) + PASS B subject
     cutout (PNG transparent) + PASS C foreground cutout (PNG transparent)
   - Pattern B: background clean plate + subject cutout lang
Alternative sa splitting: **element-by-element generation** (collage style) —
bawat subject/prop sariling transparent PNG generation. Mas malinis kung
collage-documentary style ang look.

## VISUAL STYLE BASE (reference: Pinterest pin 74942781296753617)

Business-documentary collage:
- B&W photo-cutout figures sa clean light-gray studio background
- Bold slab-serif text cards bilang bahagi ng composition
- Flat vector props (grids, arrows, badges, shapes)
- ISANG accent color lang; full color = payoff moments lang (emotional arc via grade)
- Symbolic staging: scale play (maliit na tao sa dambuhalang objects), spotlight
  noir moments, floating elements

## STORYBOARD FORMAT

Isang storyboard-sheet generation prompt na nagpapakita ng buong daloy:
numbered panels sa grid, caption strip bawat panel, flow arrows, margin notes
ng camera moves. Bawat panel naka-tag: pattern (A/B), subject count, emotion.

## AE CAMERA SPECS (galing sa Kling camera-transform discipline)

- Isang camera move bawat shot, isang axis: push-in / pull-back / lateral drift / orbit-arc
- **Linear interpolation, no easing, no speed ramp** — constant speed buong shot
- Z-spread ng layers: near −200 / subject 0 / far +500 (scale-compensate pagkatapos)
- Layer cutouts kailangan may inpainted na clean plate sa likod (walang butas pag gumalaw)
- Glow/light passes = hiwalay na 4th additive layer kung night scene (pulse animation)
- Transitions: match-dissolve habang gumagalaw ang camera — never static cut

## CHARACTER CASTING & CHARACTER SHEETS

Ang skill na ito ay OBLIGADONG mag-suggest ng characters kapag may kwentong
kailangan ng tao — hindi maghihintay na tanungin.

### Casting logic (paano pumili ng character)
1. **Story role muna**: sino ang kailangan ng arc? (problem-holder / guide-expert /
   beneficiary / social proof). Hindi lalagpas sa 3 recurring characters bawat video.
2. **Target audience mirror**: ang problem-holder dapat kamukha/kapareho ng viewer
   (edad, kasuotan, mundo) — siya ang "ako yan" ng manonood.
3. **Guide archetype**: ang expert/brand rep dapat mukhang kapani-paniwala sa
   industriya (uniform, tools, posture) — hindi model-looking, may texture ng totoo.
4. **Emotion casting**: piliin ang mukha/edad na kayang magdala ng required
   emotions ng storyboard (worry→wonder→joy arc, etc.). Bawal galit pa rin.
5. I-suggest ang bawat character sa format: role · itsura (edad, build, face) ·
   damit · props · default emotion range · saan lalabas na scenes.

### Character sheet rule
Kapag may character na gagamitin sa 2+ scenes → GUMAWA NG FULL CHARACTER SHEET
bago mag-generate ng kahit anong scene. Isang character sheet image = master
reference para sa consistency ng lahat ng scenes.

### Character sheet HARD RULES (Jayson, 2026-07-16)
- **PURE FLAT WHITE background LAGI** (#FFFFFF, walang gradient, walang gray,
  walang vignette sa background) — para malinis ang cutout extraction.
- **FACIAL DNA LOCK obligado** — hiwalay na block na naglilista ng eksaktong
  facial geometry: hugis ng mata + kulay, kilay, ilong (bridge/tip/width), labi,
  panga/jawline, cheekbones, hairline, beard pattern, skin tone + texture
  (pores, lines, marks), tenga, anumang distinguishing mark. Ito ang identity
  fingerprint — mas detalyado, mas consistent ang generations.
- **Facial quality spec**: realistic skin texture — visible pores, natural skin
  micro-variation, film grain sa balat (35mm rule), HINDI plastic/airbrushed.
- **Expression row minimum 4, ideally 6** — lahat ng emotions na kailangan ng
  storyboard + neutral.
- **SHEET LAYOUT STANDARD (locked, Jayson 2026-07-16 — mockup-catalog format):**
  Character sheet = LANDSCAPE (3:2 o 16:9), dalawang bahagi:
  - KALIWA: 3 malalaking full-body views — FRONT / SIDE PROFILE / BACK
  - KANAN: labeled grid boxes na may maliliit na caption bar sa ilalim ng bawat box:
    Row 1 (head): FRONT · TOP DOWN · BACK
    Row 2 (head): LEFT PROFILE · NEAR SIDE ANGLE · 3/4 VIEW
    Row 3 (macro): UPPER GARMENT FABRIC · FRONT LOWER-BODY · HIP/TAILORING DETAIL
    Row 4 (macro): LEG/SKIN DETAIL · EYE/FACIAL DETAIL · SHOES DETAIL
  Ang macro detail crops = bahagi ng DNA lock (tela, balat, mata, sapatos).
  - **EXPRESSION SHEET = hiwalay na pangalawang sheet** per character (same
    white bg, head close-ups lang, 6 emotions labeled).
  - Master sheet = FULL COLOR photoreal (kahit B&W ang project style —
    ang color master ang pinaka-kumpletong DNA; conversion sa scene level na).

### Character sheet generation prompt template
```
{"task":"character_reference_sheet","output_resolution":"1080x1920","aspect_ratio":"9:16",
"style":"[match project style — e.g. B&W documentary collage cutout / photorealistic]",
"character":{
  "id":"[CHAR_01_shortname]",
  "role":"[problem-holder / guide / beneficiary]",
  "identity":"[edad, gender, ethnicity, build, height feel]",
  "face":"[hugis ng mukha, buhok, facial hair, distinguishing features — specific para consistent]",
  "wardrobe":"[eksaktong damit, kulay, tela, footwear, accessories — hindi nagbabago across scenes]",
  "props":"[hawak/dala kung meron]"
},
"sheet_layout":"Single sheet containing: (1) full-body front view, (2) full-body 3/4 view, (3) full-body side view, (4) close-up face neutral, (5) expression row — 4 heads showing: [emotion set mula sa storyboard, hal. worry, curiosity, wonder, joy], (6) one action pose relevant to the story. All views same character, same wardrobe, identical facial identity, arranged on clean light-gray background with thin frame borders per view, labeled.",
"consistency":"Identical face, hair, build, and wardrobe across ALL views. This sheet is the master identity reference for image-to-image generation of every scene.",
"negative":["different face per view","wardrobe changes","angry expression","extra characters","props not listed","watermark","text other than labels"]}
```

### REFERENCE IMAGE RULES — identity maintenance (LOCKED, Jayson 2026-07-16)
1. **Ang reference image ang buong identity ng character** — maliban lang kung
   may explicit na text override ang user.
2. **Image source priority**: kapag walang binigay na text value para sa isang
   identity attribute → kopyahin ito nang EKSAKTO mula sa reference image.
   Bawal maglagay ng sariling value, mag-assume ng style, o gumamit ng default.
3. **No inference**: hindi nag-iimbento, nanghuhula, o nag-o-"optimize" ng
   kahit anong identity attribute. Walang beautification, walang pagpapabata/
   pagpapatanda, walang implicit na pagbabago sa mukha o buhok.
4. **Identity attributes na laging naka-lock sa image**: mukha, edad, kulay ng
   balat, facial features, body proportions, hair style, hair color, eye color.
5. **Lock integrity**: ang naka-lock ay kinokopya nang eksakto — hindi
   mababago maliban kung EXPLICIT na hilingin ng user. Kapag may hiniling na
   pagbabago, YUN LANG na field ang lumalaya; lahat ng iba nananatiling locked.
6. **Text ang nagsasalita lang sa**: pose, expression, gaze, damit (kung
   iniba), eksena, lighting, camera. HINDI ire-re-describe ang mukha sa text —
   ang re-description ay nakikipag-away sa reference at nagdudulot ng drift.
7. **Bawal ang conflicting values** — isang attribute, isang pinagmulan lang
   (image O text, hindi pareho).

### Consistency enforcement sa scenes
- Bawat scene generation na may character: i-attach ang character sheet bilang
  reference image + "match the character identity from the reference sheet
  exactly — face, hair, wardrobe" sa prompt.
- Isang character = isang sheet = isang ID (CHAR_01, CHAR_02...). Gamitin ang ID
  sa lahat ng scene prompts para walang malito.
- Kung magbabago ang damit sa kwento (hal. before/after), gumawa ng variant row
  sa parehong sheet — huwag bagong sheet.

## CROSS-REFS

- Ducon application: `ducon-video-production/references/duconize-4-step-journey-context.md`
- Kling JSON camera formats: session prompts (push-in, orbit, aerial orbit) — same axis/linear discipline
- Depth tools: AI depth map (Depth Anything / PS neural filter) o manual 3-layer split
