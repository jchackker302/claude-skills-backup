# Run log

## 2026-10-09: Ducon Misty-F 600x600x80 (DSC00047–49, 106MSDCF)
- Photo scale: 0.316 mm/px at the lower-slab centre (camera tilted, so the top slabs are foreshortened and not used).
- Real-vs-real baseline (6 crops): 75.6 / 92.3 / 87.1 / 91.9 / 98.6 / 98.8 → mean 90.7%.
- Hand iterations v1→v7 (before the tuner existed):
  - v1, plain noise + salt-and-pepper Voronoi: wrong. Grain contrast was 2× too high and there was no wash structure.
  - v2, two-layer model (body + vertical curtain wash + edge breakup + displacement): the structure was right but too dark, with only ~20% coverage.
  - v3–v6: fixed the grain shape (dome + jitter + clump), stopped the wash interior clamping flat, and corrected the colour.
  - v7, scored at the true scale: **82.4%**. Worst features were band 21–55 px (clump/edge contrast too strong), L_p75/p90 (too bright), and band 89–144 px (clouds too weak).
- Auto-tune: see the project folder `Desktop/Misty-F-Procedural-Texture_2026-10-09_ODL_Texture_3D_v01_JAYSON/autotune/log.csv`.

## 2026-10-22: LOCKED grain base (Jayson's own node tree)
- Path: Moonstone guide -> my procedural attempts (packed grains, Voronoi F1 dome, asphalt TUT1-4) -> Jayson built "Material.002" himself (TheDucky3D asphalt idea) and approved it: "TAMA NA ITO, ILOCK MO".
- Recorded in references/locked_grain_base/ (FORMULA.md, master .blend, approved render); rebuild script verified pixel-identical (max diff 0.0).
- Light fix: world 1.0 -> 0.15 (Sun was drowned), Sun 1.0. Render: tiling off + tile 8192 = whole frame.
- Crash: bpy.ops.render.render called inside the live GUI via MCP crashed Blender (Cycles access violation). Use background Blender for verification renders.

## 2026-10-22: Monsoon-F C (S60-099) - measurement step (started, not built yet)
Source: M:\secretary\Moving File\R&D-Marketing\BATCH_6_TEXTURE\REVIEW\S60-099_SLAB60_Monsoon-F_600x600_C_DSC00042.png
(1921 px = 600 mm -> 0.312 mm/px; extracted by ducon-catalog-texture-pipeline, enlarged x1.06)
Goal (Jayson): extract the COLOUR and the WASH of this slab and put them procedurally on top of the LOCKED grain base (G-TX7), as a COPY.
Measured (EVIDENCE, from the pixels):
- Two-tone: dark blue-grey body + light blue-white wash, both cool (Lab b = -8.7).
- Body (darkest 20% of the 6 px-blurred map): sRGB 129/137/152 = #808897
- Wash (lightest 20%): sRGB 177/187/201 = #B1BAC9
- Wash cover (Otsu on blurred L, thr 168): 50.4 %
- Streak direction: gradient energy x 0.204 vs y 0.210 -> no strong single direction overall (visual: wide soft horizontal bands with patchy, cloud-like wash).
- Cloud half-width (autocorrelation of the wash map): ~7.5 mm both axes (fine mottling); larger patches visible ~100-200 mm.
- Grain contrast (hp std): body 18.0, wash 14.3 -> wash slightly smooths the grain.
Next: build wash mask procedurally (multi-scale noise, grain-broken edge using the locked base's signal), colour body/wash with the measured hexes,
render at the same 0.312 mm/px in BACKGROUND Blender, compare side by side with the photo, show Jayson before changing anything else.

## 2026-10-22: Monsoon-F C (S60-099) wash on the LOCKED base - v5 (best so far)
Jayson: "WAG MO PIPILITIN IREPLICATE ANG MGA WASH KASI HINDI KAYA" -> do NOT invent the wash procedurally; take the wash map from the PHOTO (as with Misty-F photo_wash_maps) and lay it on the Blender texture.
Lock meaning (Jayson): the AGGREGATE texture is fixed; colours and wash patterns are free to change.
Method (scripts/wash_on_locked_base.py, run in BACKGROUND Blender, MAPS_DIR env var):
 1. Wash map from the photo: L* blurred sigma 3 px, p4 -> 0, p97 -> 1 (16-bit PNG, 1921 px). Soft haze map: anisotropic blur sx 80 / sy 10 px (horizontal bands). Files: Monsoon-F_C_wash/maps/Monsoon-F_C_wash.png and _soft.png
 2. Material = COPY of the locked material; locked nodes untouched. Added: Image Texture (UV) wash map + soft map + locked grain signal (weights 0.76 / 0.08 / 0.16) -> Color Ramp 0.45-0.55 (+ auto shift) -> Mix body colour / wash colour -> x locked tone ramp -> gain 3.0 -> Base Color.
 3. Auto-calibration (8 passes): body/wash colours so render means = photo means; threshold shift so wash cover = 50 % (done at -0.046).
Result: render body 129/137/152 and wash 177/187/201 = photo (exact), wash cover 50.0 %, wash layout = the real slab's layout. Inputs: body sRGB 122/130/140, wash 161/171/184.
v1-v3 (procedural noise washes) were rejected: pattern did not resemble the photo. Rule: use the photo's own wash map.
Known differences: edges slightly softer than the real lace edge; real sand grain is finer than the locked grain (locked = not changed).
Outputs: Desktop project / Monsoon-F_C_wash/ (v5 FINAL.png, COMPARE.jpg, result.json, SlabTextures_RE_v07_Monsoon-F_C_v5.blend)

## 2026-10-23: node tree organizer (G-TX8)
v5 was a pile of nodes. node_organizer.py v1 put all locked nodes in GRAIN and stacked 17 wash nodes in one band -> frames overlapped.
v2: roles per node type (INPUT/SHADER split out), band height computed from node heights, columns wrap at 4 nodes, check_overlap() = []. Rebuilt as v9 (SlabTextures_RE_v07_Monsoon-F_C_v9.blend): render identical to v5 (diff 0.0), 36 nodes in 5 frames, no overlaps. Seen in Blender by screenshot.
