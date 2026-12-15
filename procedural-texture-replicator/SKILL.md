---
name: procedural-texture-replicator
description: Replicates the COLOUR and TEXTURE of a real material photo (Ducon slab, paver, block, concrete, stone) as a 100% procedural Blender material (no image textures). It works in a measured closed loop. It analyses the photo's structure (body + wash + grains + pores + relief) and builds a layered node material with real displacement for the fine aggregate. It renders in Blender at the photo's exact mm-per-pixel, scores a fingerprint against several real crops (colour, tone, contrast per wavelength band, direction, coverage), and auto-tunes until it is statistically indistinguishable from a real slab. Trigger: "ireplicate mo ang texture sa blender", "replicate this texture/color in Blender", "gawin mong procedural", "100% similar texture", "fine aggregate texture", "Blender material from this photo", any Ducon product photo + Blender.
---

# Procedural Texture Replicator (closed loop, measured)

Built 2026-10-09 on the Misty-F challenge (DSC00047). It supersedes `image-to-blender-texture`
for any "make it look the same" request. That older skill has no measurement and no sRGB→linear
conversion, so its colours come out washed out.

## ★★ GATE G-TX7: LOCKED GRAIN BASE (Jayson, 2026-10-22: "ITO ANG GUSTO KONG TEXTURE! TAMA NA ITO! WALA KANA BABAGUHIN ILOCK MO!")
The aggregate BASE texture is FINAL and LOCKED. Jayson built it himself (Blender node tree "Material.002").
- Full formula + exact values + links + light + render settings: `references/locked_grain_base/FORMULA.md`
- Rebuild (pixel-identical, verified diff 0.0): `scripts/locked_grain_base.py` -> `build_locked_grain_base()`, `setup_locked_scene()`
- Master .blend: `references/locked_grain_base/LOCKED_GrainBase_MASTER_2026-10-22.blend` (+ read-only copy in the Desktop project folder)
- Summary: UV coords -> Voronoi DISTANCE_TO_EDGE scale 350 (1.71 mm grains on 600 mm) + Noise fBM scale 7.9 / detail 15 / rough 1.0 -> Ramp(0.40 grey0.1425 -> 0.5636 white);
  Mix Factor 0.8917 (A=noise ramp, B=voronoi) -> Bump (str 1, dist 1, INVERT on) AND -> Ramp B (0.0409 black, 0.0955 grey 0.257, 0.2455 cool white) -> Base Color.
  Principled defaults (rough 0.5). Light: Sun 1.0, World white 0.15. Cycles 32 spp, Standard view, 3000 px, tiling OFF + tile 8192 (whole frame).
**Wash on top of the locked base (Jayson, 2026-10-22):** the aggregate is locked; colour and wash are free. Do NOT invent the wash with noise ("hindi kaya"): extract the slab's own wash map + soft haze map from its photo and apply them as image textures on a COPY of the locked material. Script: `scripts/wash_on_locked_base.py` (background Blender, `MAPS_DIR`), result and recipe in `references/LOG.md` (Monsoon-F C v5).

**Rules:** never change any value/link/light of it; new work (colour, wash, variations) goes on top or in a COPY; variations need Jayson's OK;
verify rebuilds with a 0-pixel-difference render; never render from a Python timer in the live GUI (crashed Blender 2026-10-22) - verify with `blender -b`.

## GATE G-TX8: ALWAYS-ORGANIZED NODE TREES (Jayson, 2026-10-22/23: "SA SKILL ALWAYS ORGANIZED ITO", "ITO O ORGANIZED PALAGI PARA MADALI MAKIT")
**Error:** the v5 material came out as a pile: nodes on top of each other, no frames, default names.
**Rule:** every material this skill builds or edits ends with `scripts/node_organizer.py -> organize(mat, roles, labels)`, then `check_overlap(mat)` must return `[]`.
- 5 coloured, titled frames: INPUT (UV) | WASH (photo wash map + soft haze) | GRAIN (LOCKED base) | COLOUR (body -> wash) | SHADER (bump, principled, output).
- Left -> right = data flow. WASH / GRAIN / COLOUR are stacked top -> bottom in their own bands; band height is COMPUTED from the nodes, so frames never overlap. Columns taller than 4 nodes wrap into extra columns.
- Every node gets a readable label (locked ones start with "LOCKED ...").
- Only position / label / frame / parent change. Proof after organising: render diff vs the previous render = 0.
- To look at it: open the file in a NEW Blender with the MCP start script (opening a file from inside via MCP drops the connection), select the slab, node editor -> `view_selected` (do it twice if blank). Do not change viewport shading to Material/Rendered via script (Blender hung/closed once).

## The one idea that makes this work
**"Similar" is MEASURED, never eyeballed.** A procedural material can never reproduce the photo's
exact grains (they are random). What it CAN match is the texture's **fingerprint**: colour, tone
range, contrast at every scale from 0.6 mm to 12 cm, direction of streaks, and how much of the
surface is light wash. The tolerance for each feature is the **natural difference between real
slabs of the same product**. That makes "100%" an honest claim: the render is as close to the
photo as another real slab would be.

Calibration fact (Misty-F): real slab vs real slab scores **76–99% (mean 91%)**. A render at
≥91% is "as similar as a real slab". Always report the real-vs-real number next to the render's score.

## GATE G-TX2: BASE FIRST, REAL AGGREGATE (Jayson correction, 2026-10-09, non-negotiable)
**Error:** "hindi ka muna gumawa ng realistic na aggregate base texture". I built the clouds and the
colour first, on top of 2D Voronoi "dots", and then tuned numbers on a fake base. The score reached 93.9%,
but at 1:1 the surface did not look like concrete.
**Root cause:** I treated the texture as a pattern instead of a material. A concrete face is literally
*millions of crushed sand grains packed together*: rough, angular, with pits. A 2D noise cannot
cast the tiny shadows that make it read as rough.
**Gate (must pass before ANY wash/cloud/colour layer is added):**
1. Build the aggregate as REAL GEOMETRY with Geometry Nodes (`GN_FineAggregate`): angular convex-hull chips
   (8 variants, flattened), Poisson-packed (min spacing ≈ 0.4–0.55 mm), skewed size distribution (many fines,
   few coarse grains), embedded 10–20 %, random Z rotation and a small tilt. Put a cement matrix with pits underneath.
2. Light it like the photo: open-shade sky plus a soft side light, so every grain has a lit top and a dark crevice.
3. Validate it ALONE on a test patch against the darkest *pure-body* window of the photo, at the same mm/px, with the
   camera softness emulated (Gaussian ~0.8 px at full res). It must match the mean colour, the high-pass contrast
   (±10 %), the skew sign (dark crevices dominate → slightly negative) and the autocorrelation at 1–3 px.
4. Only then add the wash. Use ONE world-space mask shared by grains and cement (`SH_MistyWash`), with per-grain random
   nudge so the edge dissolves grain by grain. The tuner may only touch wash and colour params; the base stays locked.

Misty-F validated base: 48k grains per 16 cm patch (~1.9 M/m², ~670k per slab). Grain tones `#828A8D/#99A0A3/
#ABB2B4/#C4CACC` (stops 0/.10/.72/.96). Matrix `#3C4245→#62686B`. Size 0.6–2.4 mm, skew 2.0, spacing 0.55 mm, embed 0.2.
Result: high-pass std 12.4 vs photo 14.1, skew −0.16 vs −0.09, ac1 0.87 vs 0.85.

## GATE G-TX3: SCORE THE SHAPE, AGAINST THE ACTUAL PHOTO (Jayson, 2026-10-09: "ok naman pero hindi parin katulad")
**Error:** the score said 97% but it still did not look the same.
**Root cause:**
1. The band fingerprint measures contrast per scale, but is blind to the SHAPE of the wash. Misty wash is a lace-like network: about 43% cover, about 15 dark holes per 100k px, ragged edges. Mine was a few soft blobs (21% cover, 2 holes).
2. The tolerance came from 6 crops of DIFFERENT slabs, whose cover ranges from 25% to 74%. That is so loose that almost anything passes.

**Gate:**
- Always include `scripts/shape.py` features (cover, edge, patches, holes, vlen) in the score. `measure.py` does this automatically when the reference has `shape_thr`.
- When the request is "make it look like THIS photo", build a STRICT reference: 4–6 windows from that one photo, with `tol_scale` 0.5.
- Report strict and loose scores separately. Never quote the loose score as "looks the same".

## GATE G-TX4: GRAIN SHADOWS, NOT FLAT (Jayson, 2026-10-09: "ang kulang is shadow, makita na aggregate nga, hindi flat")
**Error:** the grains were too flat (flaky, deeply embedded) and lit by a soft high light, so the surface read as a flat print.
**Root cause:** I matched colour and contrast but never measured SHADOWS. The aggregate is only visible through the
lit-top / dark-crevice pattern of every grain.
**Gate:** run the shadow check (`shadow.py` logic: high-pass with an 8 px blur on a pure-body window, camera blur 0.8 px).
The render must match the photo within ±10% on: hp_std, shadow_frac (hp<−18), highlight_frac (hp>18), p1/p5/p95,
and the skew sign. The recipe that passed for Misty-F:
- chips: icosahedron (subdiv 1) with vertices jittered, then convex hull. The result is ANGULAR, not round. Thickness z 0.55–0.85.
- Embed 0.05, Height Jitter 0.45 (random Z per grain ±0.5 × jitter × size), tilt ±0.6 rad.
- Light: sun with 10° angular size, 55° from vertical (35° elevation), energy 2.0, plus a world fill of 0.5.

Result: hp_std 15.0 vs 14.1–14.6, shadow 11.7% vs 9.6–10.8%, highlight 9.9% vs 8.9–9.7%, p1/p5/p95 −34/−25/24 vs −34/−24/23.

## ★ CURRENT BEST METHOD (2026-10-09, approved direction "yan parang ganyan"): OWN SHOOT BASE + PHOTO WASH LAYOUT, 4K
1. **Base = Ducon's own texture photoshoot**, never self-built grains:
   - Library: `VAULT 01/03 Reference Library/Ducon Aggregate Base/`
     - `F-finish` (flat): from Iris-F S60-025..028 = moulds A–D. Misty-F, Iris-F, Coral-F, Lilly-F and the other -F slabs share the same moulds.
     - `R-finish` (riven): from Monsoon-R S60-093..096.
   - Shoot sources: `M:\secretary\Moving File\R&D-Marketing\BATCH_1..4_TEXTURE`. These are READ ONLY: copy them, never edit them. Copies are in `source_copies/`.
   - Built with `scripts/make_seamless_base.py --keep_mm 20` (4096 px, 0.14 mm/px):
     - greyscale
     - large tonal patches removed (no dark-to-white shading)
     - natural grain contrast kept, NOT embossed
     - row/column stitch steps removed
     - tileable
2. **Wash layout** = `scripts/extract_wash_maps.py`: auto-rectifies the 4 slabs of a 2×2 photo into 4096 maps. The photo itself only has about 1900 px per slab, so the map is the LAYOUT only. The material breaks the wash edge on the 4K base grains, which keeps it sharp at 4K.
3. **Material** (per slab `MistyF_A..D`):
   - Colour: body/wash RGB mixed by (wash map + base detail), then multiplied by base/mean × ~1.45, so grain contrast matches the photo (hp std 13.0 vs 13.1).
   - Bump: 0.25 from the base.
   - Surface: roughness 1, specular 0. Nothing shiny, ever.
   - Scale: one base tile = one slab (scale 1/0.596). A 576 mm tile on a 596 mm slab shows a repeat line.
4. **Calibrate colours:**
   - `calib.py`: pixel-aligned against the rectified photo slab. Fit body/wash separately until both are within ±1 RGB.
   - Use the LOWER slabs: the top slabs are darkened by the camera angle.
5. **Deliver at 4K:** bake the albedo per slab to a 4096² 16-bit PNG (`bake_4k.py`) into `TEXTURES_4K/`, and run a line check (row/col step < 1%).
5b. **Misty wash = 2 layers** (Jayson, 2026-10-09): a SHARP wash with a grain-broken edge, plus a SOFT haze underneath that reads as soft VERTICAL streaks.
   - Material: wash factor = mix(sharp ramp 0.42–0.58, wide ramp 0.05–0.95, 0.45).
   - `scripts/extract_soft_maps.py` (anisotropic blur, σx 8, σy 70 px) gives the soft streak map that drives the body tone.
   - Calibrate 3 regions on the baked albedo (`cal3.py`): body (wash < 0.25), haze (0.35–0.68), wash (> 0.8).
6. **Never:**
   - round black pit dots
   - low-res maps
   - lines or seams
   - GN million-grain scenes in the viewport (lag)

## GATE G-TX5: NO BLACK DOTS, NO LOW-RES PATTERNS (Jayson, 2026-10-09: "pangit, bakit may dots dots na itim, masyadong low res ang patterns")
**Error 1:** pits were rendered as round near-black discs. Real pits are soft grey shadow pockets that are barely visible at
viewing distance. Never paint pits as dark dots. Pits come only from REAL relief (a scanned height map, or holes in
the grain geometry), lit by the scene, never from a dark colour.
**Error 2:** the wash map was taken from a ~1900 px photo slab and then blurred 5 px. Upscaled in Blender, it looks soft and low-res.
The photo-derived map is for the LAYOUT only (where the wash is). The edge detail must be generated at high resolution:
threshold (low-res photo map + high-frequency procedural noise) so the edges are crisp at any zoom.
**Error 3:** I built the grain base myself when a clean scanned base exists. Jayson's advice: "humagilap ka ng pinaka
malinis na high-res aggregate flat surface, yun ang gamitin mo as base". First check CC0 scan libraries (Poly Haven
API `api.polyhaven.com/assets?type=textures&categories=concrete`, then ambientCG) for a flat fine-aggregate scan with 8K
Diffuse + Displacement + Normal (about 0.25 mm/px). Use its relief and detail as the base, then recolour it to the measured Ducon colours.
Downloads need Jayson's OK (file name, source, size).

## Workflow

### 1. Read the material, layer by layer (before any node)
Look at the overview, then a 1:1 crop at native resolution. Name the PHYSICAL layers, not "noise":

| Layer | Misty-F answer | Node mechanism |
|---|---|---|
| Body / aggregate | mid-grey concrete, ~1–1.5 mm sand grains, light grains raised | Voronoi cells (random tone per grain) × dome (round shape) + jitter (irregular shape) + clump noise 3–10 mm |
| Pores | small dark sunk pits | lowest-random cells → dark colour + negative height |
| Surface wash | lighter blue-grey cement film poured in VERTICAL curtains | domain-warped Noise stretched in X (= long in Y) → Map Range threshold |
| Wash edge | dissolves into grain-sized dots, not a clean line | the grain field is added to the mask BEFORE the threshold (`edge_break`) |
| Relief | grains up, pores down, wash fills pores | Displacement node, method BOTH, adaptive subdivision |
| Optics | photo is slightly soft (lens + JPEG) | Cycles `filter_size` ≈ 2.2 |

### 2. Measure the photo (never guess numbers)
- **Pixel scale:** find the slab edges or joint on a row through the crop centre. Then mm/px = 596 / slab width in px. For DSC00047 it was **0.316 mm/px**. The camera tilt matters: use the lower slabs, because the top ones are foreshortened.
- **Reference crops:** use 4–6 square crops (1000 px), fully inside slabs and away from joints, taken from 2–3 frames. Write them to `presets/<product>_ref_spec.json`.
- `python scripts/measure.py ref presets/<p>_ref_spec.json presets/<p>_ref.json` prints the real-vs-real scores.

### 3. Build the material
Template: `templates/layered_aggregate_wash_slab.py`, a self-contained bpy script. Every number is in `P`, and
`--params json` overrides it. Colours are sRGB hex taken from the photo and converted to LINEAR inside
the script. **Forgetting this conversion makes everything look washed out.** The view transform must be **Standard**, not
AgX/Filmic, and the world is a uniform white sky of strength 1. That models "open shade", so rendered
pixel ≈ albedo and the photo's hex values can be used directly.

For a new product family, copy the template and change only the layer section that differs
(e.g. pinstripe ribs = a Wave texture added to the height, a riven face = a large-scale Voronoi
height). Keep the `P` contract: `res`, `tile_ortho`, `samples`, `threads`, `save_blend`.

### 4. Close the loop
```
python scripts/autotune.py --blender "<blender.exe>" --template templates/<t>.py \
  --params presets/<p>_start.json --ref presets/<p>_ref.json --tune presets/<p>_tune.json \
  --out "<project>/autotune" --rounds 45 --par 4 --threads 6
```
- It renders at the photo's mm/px (`tile_ortho = size × mm_per_px`) so the scales match 1:1.
- Every round it applies a per-channel linear colour gain (mean RGB locks in after 1–2 rounds) and tests ±step on the tunable params, 8 renders at a time (4 parallel × 6 threads on a 24-core PC).
- Run it in the background. `log.csv`, `best.json` and `best.png` update after each improvement.
- `python scripts/measure.py score ref.json render.png sheet.jpg` gives a per-feature report sorted worst-first, plus a 2×2 comparison sheet (top = full crop, bottom = 1:1 zoom).

### 5. Read the worst features and fix the MODEL, not just the numbers
If the tuner stalls below the real-vs-real level, the node structure is missing a phenomenon:

| Worst feature | Meaning | Structural fix |
|---|---|---|
| `band_2-3px` / `3-5px` | grain size or sharpness is wrong | `grain_scale`, `filter_width`, grain dome power |
| `band_8-34px` | clump / wash-edge texture is wrong | `clump_scale`, `w_clump`, `edge_break` |
| `band_55-400px` | cloud size or strength is wrong | `curtain_scale`, `macro_tint`, `wash_t` |
| `aniso_macro` | streak direction or length is wrong | `curtain_stretch` (>1 = vertical curtains) |
| `cov_p10/p90` | too much or too little wash | `wash_t`, wash colours |
| `tint_light/dark` | hue differs between wash and body | separate wash vs body hex values |

### 6. Deliver in the LIVE Blender
Jayson wants it built in the Blender on his screen, not only headless. Start the GUI with the MCP server:
```
blender.exe --python-expr "import bpy\ndef _go():\n    bpy.ops.blmcp.server_start()\nbpy.app.timers.register(_go, first_interval=3)"
```
(the MCP extension lives in `%APPDATA%/Blender Foundation/Blender/5.2/extensions/user_default/mcp`, port 9876).
Then `runpy.run_path(template, run_name="lib")` → `build_material()` and build the 2×2 slab scene
with `CAM_TopDown_Pallet` + `CAM_Macro_Grain` (a grazing angle that shows the aggregate relief).
Set the viewport to Rendered + camera view. Save the `.blend` to the Desktop project folder.

## Gotchas (learned the hard way)
- Blender 5.2: `cycles.feature_set` no longer exists. Adaptive subdivision is a property of the Subsurf modifier (`use_adaptive_subdivision`).
- A Voronoi grain with a CONSTANT colour ramp looks like salt-and-pepper "digital dots". Use dome shape + jitter + mid-scale clump noise, and a LINEAR ramp.
- Do not clamp the grain inside the wash. Centre it (`gt − 0.5`), or the wash becomes a flat, grainless film.
- Score at the photo's real mm/px. A render at the wrong scale can look right overall and still have the wrong grain size.
- Never present a pixel-identical claim. Present the score, the real-vs-real baseline and the comparison sheet.

## Files
- `scripts/measure.py`: fingerprint, reference builder, scorer, comparison sheet
- `scripts/autotune.py`: closed-loop tuner (Blender headless, parallel)
- `templates/layered_aggregate_wash_slab.py`: body + pores + curtain wash + displacement slab material
- `presets/misty-f_*`: Misty-F reference spec, fingerprint, tune ranges, start and best params
- `references/LOG.md`: run history and scores per product

## GATE G-TX6: soft colour ≠ flat relief (Jayson, 2026-10-09: "bakit hindi mo sinunod ang standard natin na may aggregate texture")
**Error:** to get the soft watercolour wash, I also lowered the grain contrast and kept the bump at 0.25 / 0.3 mm. The render looked flat and the aggregate was invisible.
**Gate:** softness belongs to LAYERS 3 and 4 (the wash). LAYER 1 (aggregate) stays visible through the REAL photo grains (their real colour and shadows): grain contrast about 1.2. The bump stays WEAK (0.25 / 0.3 mm). A strong bump from the image (1.0 / 1.2 mm) made fake wormy embossing, and Jayson rejected it ("mukha bang aggregate yan?"). Never fake the relief; never change an approved setting without a side-by-side check against the real photo. Always check a close-up render (85 mm lens, low sun) before delivering.

> **Shader formulas (2026-10-31):** the `shader-art-coding` skill (186 tested GLSL functions) is installed. For any NEW procedural material or effect, search it first (`python -I ~/.claude/skills/shader-art-coding/scripts/glsl_tools.py search <words>`) and translate the formula to Blender nodes with `ducon-blender-skill/references/shader-skills-bridge.md`. Official brick materials stay locked.


<!-- AUTO-LEARN -->
**LEARNINGS (auto-log):** before work, read `references/LEARNINGS.md` in this skill (rules, problems + fixes, traps, redo recipes). New lessons are added with `python ~/.claude/skills/auto-learn-log/scripts/learn.py add procedural-texture-replicator ...`.
