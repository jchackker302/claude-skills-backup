# 🧠 DUCON TRANSFORMATION VIDEO — THE CORRECT LOGIC (read FIRST, every time)

> Consolidated Jul 13 2026 after repeated framing mistakes. This is the single mental model.
> If any prompt/image contradicts this logic → it is WRONG. Fix before generating.

## THE ONE-LINE TRUTH
**A finished house is already there. Only its bare yard gets a Ducon makeover. The video shows the YARD transforming — the house never changes.**

## THE MENTAL MODEL (never deviate)
1. **Subject = ONE villa property.** A complete, fully-built modern villa PLUS its own yard/
   driveway/garden, all inside ONE perimeter wall. The villa is a prominent anchor in frame.
2. **The house is DONE.** Never built, renovated, scaffolded, re-faced, or started from scratch.
   It looks identical in the BEFORE and the AFTER.
3. **The yard is the canvas.** In the BEFORE it is clean, flat, bare leveled sand — no design.
   In the AFTER it is full of Ducon products. The transformation = the ground changing.
4. **NOT a vacant lot.** Never a separate empty walled lot with the house as a neighbour.
   The bare ground must clearly BELONG to this villa (its front/side/back yard).

## 🔑 CONSISTENCY — THE ANCHOR-IMAGE RULE (most important; locked Jul 13 2026)
BEFORE and AFTER (and every frame) must be the SAME scene — same villa, same camera angle, same
neighbours, same wall, gate, street, sky. ONLY the yard content changes.
- **NEVER generate BEFORE and AFTER as two separate text-to-image runs** — they will differ in angle,
  neighbours, and building position. That is the #1 consistency failure.
- **Workflow:** generate ONE anchor image (the BEFORE), then produce the AFTER — and every other
  frame — by IMAGE-TO-IMAGE editing of that same anchor (image input), instructing it to change ONLY
  the yard while keeping everything else identical.
- Text-only models (Z Image) are fine for the FIRST anchor draft, but the AFTER / derived frames need
  an image-input model (e.g. Nano Banana Pro) fed the anchor image so angle + surroundings stay locked.
- Consistency > cost here: a consistent pair on an image-input model beats a cheap-but-mismatched pair.

## FRAMING (locked)
- Elevated aerial ~55° looking DOWN INTO the compound (like the Ducon reel).
- The yard/ground plane is FULLY READABLE from above (that's where the design will show).
- Villa prominent (upper/back portion); its bare yard fills the lower two-thirds.
- NOT flat 90° top-down (reads as empty land). NOT far/low (yard foreshortens, can't see design).
- Same camera/angle for BEFORE and AFTER so they line up.

## LOOK (locked)
- **CLEAN Dubai.** Clean roads, sidewalk, wall, yard. No dirt, mud, trash, debris, stains, messy tracks.
- **MATTE only.** Every Ducon product (and all surfaces) rough/matte/non-reflective. Never shiny,
  glossy, polished, wet-look, mirror.
- Bright natural midday sun, soft warm shadows, light haze, subtle realism (no plastic AI look),
  but cleaner always wins over "gritty realism."

## PRODUCTS (locked — Ducon DB only)
Ducon makes ONLY: pergolas, pavers, walkpaths/walkways, stone furniture, slabs, artificial turf,
fountains, outdoor kitchens, seating/wall systems, terrains. NEVER buildings/houses.
The AFTER yard features REAL Ducon products from `ducon_marketing_ops.db` (e.g. Decado grey
herringbone paver driveway, walkpaths, pergola, stone furniture, turf) — matte, DB-accurate.

## THE STORY (6 × 5s clips, stitched in Premiere)
BEFORE (house + bare yard) → materials arrive (DAF crane, bundles, crane-only unload) →
base/excavation → pavers laid row by row (the DNA beat) → softscape + water (turf, palms, pool) →
REVEAL (finished yard, house unchanged). Villa identical start to finish.

## PRODUCTION RULES (locked)
- 3-tier model choice (matches DNA manual §10 + audit E3 — do not simplify to 2-tier):
  1. NEW anchor image (no reference needed) = Z Image (~0.15cr).
  2. Derived/consistency shot (needs the anchor as reference) = nano_banana (~1cr). Z Image
     CANNOT take an image input — never use it here even as a "cheap draft."
  3. FINAL approved render only, after Jayson gives a fresh GO on the draft = Nano Banana Pro (2cr+).
- NEVER generate in Higgsfield without Jayson's GO. Always draft first.
- NEVER add the DUCON logo — Jayson adds it in post.
- Every generation runs the auto-audit (`ducon-auto-audit.md`) first; any FAIL blocks it.

## NEW CLIENT JOB PROTOCOL (every new job, not just the approved demo)
The Jul 13 approved reference below is ONE example, not a permanent stand-in for every job.
- If Jayson supplies real site photos of the actual client villa/yard → that photo IS the anchor.
  Use it directly as the image-to-image base. Never substitute the generic approved villa.
- If no site photo exists yet → generate a NEW anchor (Z Image draft) matching the brief, get
  Jayson's GO on it, THEN treat that approved anchor as this job's fixed reference for every
  derived frame. Never reuse a different job's anchor across jobs.
- Each client job gets its own anchor. The "APPROVED REFERENCE" section below documents the
  first validated example of the workflow, not a shared villa for all future videos.

## APPROVED REFERENCE
- BEFORE composition APPROVED by Jayson Jul 13 2026 = one villa property, finished villa prominent
  at top, its own bare sand yard + driveway inside the same wall, gate to clean sidewalk/street,
  elevated ~55° aerial, clean, matte. (draft id 5f5f9736)
