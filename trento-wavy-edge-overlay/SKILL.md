---
name: trento-wavy-edge-overlay
description: Generates a rectangle silhouette with a smooth, intentional wavy edge (not torn-paper jagged, not a perfect vector curve) plus fine irregular grain for organic "life," then fills it with a seamlessly mirror-tiled product texture as a transparent PNG overlay. Use whenever Jayson wants a "wavy edge" / "random wavy design" shape for Ducon/Trento (or any product) marketing graphics — trigger phrases: "wavy edge", "random wavy design", "torn paper but not torn paper", "add texture/life to the edge", "overlay this texture into this shape", "seamless tile texture", "trace the pavers", "true top-down", "cut the exact curve", complex irregular/tumbled paver shapes from a photo. For real photos of pavers use TRACED-OUTLINE MODE first.
---

# Trento Wavy-Edge Texture Overlay

## Purpose

Produces a transparent-background PNG shaped like a rectangle with a
gently undulating, organic-looking edge — filled with a real product
texture (e.g. a Trento paver face) — for use as a design overlay layer
(hero graphics, product cards, section dividers). This is NOT a torn-paper
effect: the brief that led to this skill explicitly rejected jagged/ripped
edges in favor of a smooth, intentional-looking wave with only fine grain
texture layered on top for realism.

## TRACED-OUTLINE MODE (Jayson 2026-11-16): use this FIRST for real complex paver shapes

For Trento and any other irregular / curved / tumbled paver, NEVER invent the outline with the sine-wave generator below. The real curve is in the real paver, so trace it. Order is fixed, each step must pass before the next:

1. **LEVEL 1 = plan view (X and Y only).** Build a complete, TRUE top-down view of the pavers (orthographic, camera straight above, no perspective, no side walls visible). If the photo is oblique, rectify it with a homography from the paper sheet (4 corners, order TL,TR,BR,BL; default A4 210x297 mm; the paper must lie flat on the same layer). A photo where you can see the side faces of the pavers or shadow walls is NOT top-down: say so, rectify or reshoot, do not trace it.
2. **TRUE SCALE from the paper.** px/mm comes from the paper sheet (or a known ruler), never guessed. Output must be 1 px = 1/ppm mm so the traced outline lands on paper at the exact size (print 1:1 and the piece must match).
3. **TRACE each paver's own outline** (top face only). Whatever the curve is, the cut follows it: no simplifying to polygons, no replacing with a sine wave, no straightening. Only remove pixel noise (light Gaussian on the contour).
4. **CUT** the texture/photo with that exact outline (transparent PNG per paver) and export the outlines as SVG in mm.
5. **VERIFY before saying done:** overlay the outline on the top-down image and look at every paver; check each measured length x width (mm) against the product's real size; pavers touching the photo edge are flagged `partial=1` and their size is not trusted; the SVG printed at 100% must match the paper reference.

Script: `scripts/trace_pavers_topdown.py`
```
python trace_pavers_topdown.py photo.jpg out_dir --paper "x1,y1,x2,y2,x3,y3,x4,y4" [--paper-mm 210x297] [--ppm 4]
python trace_pavers_topdown.py topdown.png out_dir --ppm 3.2     # already top-down, scale known
```
Outputs: `topdown.png`, `overlay.png` (check this), `pavers.svg` (mm, white background), `pavers.csv` (length, width, area, partial), `paver_NN.png` (cut from the photo).
**Default background = WHITE** (Jayson 2026-11-16): cut pavers and SVG sheets are delivered on plain white. Only use `--transparent` (alpha PNG) when he asks for transparent.
**Tracing method (2 passes, v2 2026-11-16 after Jayson marked v1 wrong):** pass 1 = k-means colour cut + watershed gives rough pieces. Pass 2 (`refine`) learns the real top-face colour from the CORE of every rough piece (Mahalanobis in LAB), then runs GrabCut on each piece separately (sure-FG core, sure-BG far away) and drops off-colour pixels, so cardboard, side walls and shadow no longer leak into the outline. v1 (one global colour cut) leaked into cardboard on the right and merged side walls at the bottom: do not go back to it.
Tested on a pallet photo of tumbled red pavers: the 4 full pavers follow their real curves; the cardboard leak is gone. Known residue: edges still wobble by a few px and tiny spurs can remain, and it only separates top face from side wall by colour. Always look at `overlay.png` at 2x and fix by hand-checking each piece; a stronger segmenter (SAM) is the next upgrade but needs a ~375 MB model download that Jayson must approve first. Tried and rejected: bigger spur-trim kernel (0.05) added notches.
**Big photos (`--work 1600` default):** segmentation runs on a reduced copy, outlines are scaled back to full resolution, cuts come from the full-res photo. Without `--paper` or `--ppm` the sizes are PIXELS and the script prints a warning: a photo with no paper/ruler cannot give mm.
**Test 2026-11-16 on `D:\BATCH 7\DSC03265.JPG` (4672x4672, true top-down, 72 pavers, no paper in frame): NOT good enough.** 55 pieces found of ~72; plain pieces trace well, but multi-tone pieces (light/yellow patches) get outlines that shrink inside the real face, some pieces are missed or merged, a few turn heart-shaped. Cause: the colour model learned from piece cores rejects lighter patches of the same stone. Hue-only (a,b) and speckle-texture cues were tested and also fail (side walls have the same tint; smoothed texture fills the gaps). Next step needs a real segmenter (SAM) or gap-line (edge) tracing; no SAM weights exist on this PC.
**SAM MODE (`--sam`, installed 2026-11-16, BEST METHOD):** `python trace_pavers_topdown.py photo.jpg outdir --sam` uses `facebook/sam-vit-base` (transformers `mask-generation`, weights cached after the first download). Pipeline: auto masks -> paver-sized -> greedy non-overlap by SAM score -> drop non-pavers (colour MAD > 8, solidity < 0.85, minAreaRect fill < 0.7) -> `trim_to_top_face` (cuts the shaded SIDE WALLS off each piece by the piece's own core colour, opening, largest part). Result on DSC03265: 72 of 72 pavers, no cardboard, outlines follow the real curves. JAYSON WANTS ONLY THE TOP FACE (pure orthographic top-down): never include the side walls. Residue: a few jagged edges (about 4 of 72); check overlay.png. Photo without paper = pixels only; pass `--paper` or `--ppm` for mm.
**COMPARE + IDENTIFY (Jayson 2026-11-16, mandatory when a spec sheet or product table exists):** after tracing, run `python scripts/identify_types.py <outdir> <ppm> "Typ1=148.7x104.6,Typ1.1=101.8x77.6,..." --mm`. It matches every piece to the sheet types (distance in mm, margin to 2nd best), prints counts, says which sheet types are NOT PRESENT (with the closest piece distance), flags low confidence, and writes `types_sheet.png` (labelled contact sheet) to eyeball. Look at that sheet before reporting. Scale: fit px/mm so pieces land on sheet sizes (Arena Dune photo = 3.85 px/mm). Never say a type is missing without the closest-distance evidence.
**SHAPE CHECK (`scripts/cluster_shapes.py <outdir>`):** aligns every outline (long axis; allows ONLY rotation 0/180 deg, NEVER mirror: a mirrored piece is a DIFFERENT face), pairwise IoU, clusters. Arena Dune photo: 2 clusters of 36, within-IoU 0.97, between 0.79, and the clusters equal the size types exactly (Typ1, Typ2) = independent proof of only 2 moulds in that photo. Use it together with identify_types.py.
**SHARPER (`--crops 3200`, default with `--sam`):** after the coarse pass, `refine_sam_crops` re-runs SAM per paver with a box prompt on a 3200 px copy (SAM sees about 1024 px inside, so a crop gives about 3x finer edges), trims the side walls, and ragged pieces (solidity < 0.95) get a close+open clean-up. DSC03265: 72 of 72, only 2 pieces with small wobbles on the top edge. `--crops 0` = off. Stronger options if still not enough (need a download, ask first): SAM ViT-Large/Huge or SAM 2.

The synthetic sine-wave generator (Stage 1 below) is only the fallback when there is NO photo of the real pieces, or for flat marketing shapes Jayson asks for by name ("wavy edge").

## When to use this

- Jayson gives a reference shape (even a rough torn-paper placeholder) and
  says it's supposed to represent a "random wavy edge design" for a
  product line.
- He wants a product texture (Trento or otherwise) filling an irregular
  silhouette rather than a plain rectangle crop.
- He asks to reduce/increase how "wavy" a shape is, or to add "life" /
  "texture" / "unevenness" to an edge that currently looks too clean or
  too rough.

## The two-stage model (`scripts/wavy_edge_overlay.py`)

### Stage 1 — Shape: smooth wave + fine grain, NOT noise-only jitter

`wavy_edge_with_grain()` builds each of the 4 edges as two layers added
together:

1. **The big wave** — 2 sine harmonics (second at ~28% of the first
   amplitude, so it modulates rather than competes), eased to zero at
   both endpoints with `sin(pi*t)^0.6` so adjacent edges meet at the
   corners without a visible kink. This is the "intentional design" read.
2. **Fine grain** — filtered random noise (light 5-tap smoothing kernel,
   not raw per-pixel static), amplitude roughly 20-45% of the wave's
   amplitude. This is what makes the edge look hand-cut/organic instead
   of a mathematically perfect curve. Also eased to zero at the corners.

Key parameters (`build_wavy_rect`):
- `amp` — big wave peak displacement in px. The approved "50% less wavy"
  look used `amp=10` (down from an initial `amp=20`).
- `n_waves` — how many wave cycles per edge (3.5 read as natural; much
  higher looks scalloped/decorative, much lower looks almost straight).
- `grain_amp` — fine texture peak displacement (4.5 px paired with
  `amp=10` was the approved "add life" result — roughly 45% of amp).
- `n_per_side` — sample density; the fine grain gets smoothed away if this
  is too low relative to how tightly the noise oscillates (500 was used
  at 2000x2000 canvas scale — scale proportionally for other canvas sizes).
- `seed` — vary per shape instance so a batch of overlays doesn't look
  identical/mirrored.

Don't reach for the raw torn-paper approach (pure random jitter + notches,
no dominant low-frequency wave) unless the user specifically asks for a
ripped/damaged-paper look — that reads as an accident, not a design
choice, and was explicitly rejected in the session that produced this
skill.

### Stage 2 — Fill: mirror-tiled texture through the shape as an alpha mask

`fill_shape_with_texture()`:

1. Reads the shape image's grayscale value and normalizes it between the
   background tone (~58) and fill tone (~196) into a soft 0-255 alpha —
   this preserves the shape's already-anti-aliased edge as a smooth alpha
   transition rather than re-cutting a hard edge.
2. Takes the texture's own alpha channel to find its tight bounding box,
   pads inward ~6% to avoid the photographed product's own bevel/rough
   edge pixels, then crops to that clean interior region.
3. **Mirror-tiles** that clean crop (2x2 block: original / flip-h / flip-v
   / flip-both, then repeated) across the full canvas — NOT a plain
   repeat. Mirror tiling makes adjacent tile edges match pixel-for-pixel
   at the border, which is what actually removes the visible seam; a
   plain repeat leaves a hard seam line every tile-width, which was the
   first version's confirmed bug (visible line down the middle of the
   filled shape).
4. Composites the tiled texture's RGB with the shape's alpha into the
   final RGBA output.

## Sourcing the texture input

The texture image needs REAL alpha (transparent outside the product, not
just a black/white background) for the bounding-box + tiling logic to
work. If Jayson references a product by name/code (e.g. "TRE-036",
"Bella", "Face F") match it against an existing background-removed
texture library first (e.g. `Trento_NoBG_Textures/` on Desktop) rather
than assuming you need a fresh photo — check the visible label/code in
whatever reference image he pastes or describes.

## Pitfall: PIL Read/preview tools may not render alpha

Some inline image-preview tools flatten RGBA onto an opaque background
without visibly indicating transparency — a shape that's actually
correctly masked (verified via `arr[y,x,3]`) can appear to fill the full
canvas edge-to-edge in a preview. Before concluding the alpha mask failed,
programmatically check pixel alpha values at known inside/outside
coordinates, or composite onto a synthetic checkerboard and view that
instead of trusting the raw preview.

## Output structure

Save both the bare shape (useful on its own as a mask, or for reuse with
a different texture) and the filled overlay:
- `<name>_shape.png` — the two-tone shape alone
- `<name>_overlay.png` — the shape filled with texture, transparent
  outside

## Batch mode: applying the wavy edge to a folder of existing plain crops

When the input is already a folder of pure-texture rectangular crops
(no background to strip — e.g. output from `ducon-catalog-texture-pipeline`,
or a set of per-dimension product crops) and the goal is "give all of
these the Trento wavy-edge look," use `wavy_from_self()` +
`batch_apply_wavy()` instead of the two-stage shape+fill functions:

- Each crop becomes its OWN fill texture (mirror-tiled against itself),
  since it's already clean — no separate texture source needed.
- The shape is built at that crop's own **full native resolution**, never
  downscaled to a fixed canvas — `amp`/`grain_amp` scale proportionally
  with `(w+h)/2 / 2000` so the wave "reads" the same regardless of the
  crop's actual pixel size.
- Output is always PNG (lossless, for the alpha channel), saved as
  `<original_name>_wavy.png` alongside the source.

```python
from wavy_edge_overlay import batch_apply_wavy
batch_apply_wavy(r"C:\path\to\folder", pattern="*.JPG")
```

### Output separation convention: "Trento" vs "not Trento"

Per Jayson's standing rule (see the `trento-wavy-edge-standing-rule`
memory), the wavy-edge PNG is the actual branded "Trento" deliverable —
the plain rectangular crop is just raw material. After a batch run, split
the folder into two subfolders rather than leaving everything mixed
together:
- `Trento/` — the `*_wavy.png` outputs
- `Raw_Crops_NotTrento/` — the original plain crops (kept, not deleted —
  they're the regeneration source if the wavy treatment ever needs
  different parameters)

## Standing rule — apply automatically for anything "Trento"

Jayson confirmed (2026-08-18): whenever he asks for a Trento image/texture
output, apply this skill's treatment by default — don't hand back a plain
rectangular crop unless he explicitly asks for the plain/straight-edged
version that specific time. Full detail in the
`trento-wavy-edge-standing-rule` memory file. This default is specific to
Trento; other Ducon product lines (Decado, Villagio, etc.) still default
to plain crops unless told otherwise.

## Tuning quick-reference (from the approved session)

| Look | amp | grain_amp |
|---|---|---|
| Original ("too wavy") | 20 | 0 |
| "Lessen 50%" | 10 | 0 |
| "Add life/texture" (final approved) | 10 | 4.5 |


<!-- AUTO-LEARN -->
**LEARNINGS (auto-log):** before work, read `references/LEARNINGS.md` in this skill (rules, problems + fixes, traps, redo recipes). New lessons are added with `python ~/.claude/skills/auto-learn-log/scripts/learn.py add trento-wavy-edge-overlay ...`.
