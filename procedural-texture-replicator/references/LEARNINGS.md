# LEARNINGS (auto-written by auto-learn-log; newest last; read this BEFORE doing the work)

Kinds: RULE = what Jayson said to always/never do. LESSON = a problem hit and how it was fixed. AVOID = a trap. HOWTO = a working recipe to redo.

### [2026-11-09] HOWTO: Multi-colour aggregate slabs: per-grain colour
- Source: Documents/Ivory-Slab-Texture
- What: Ivory slab = many small grains of different colours, not one colour + shade
- Fix: Copy of LOCKED_GrainBase (grain nodes untouched) + Voronoi F1 same scale/randomness on same Mapping -> Separate Color R -> CONSTANT ramp, one stop per grain colour at cumulative share (k-means 6 on photo) -> Multiply with Ramp B as thin edge shade (0.085 dark, 0.115 white; Mix range 0.083-0.39, measure via emission EXR). Mapping 2.6 (~0.66 mm grains), bump 0.1, exposure +1.45 under locked sun. Positive skew = grains too big or ramp too wide.

### [2026-11-09] LESSON: Extract grain colours: matrix + specks, not k-means on pixels
- Source: Documents/Ivory-Slab-Texture/ivory_grain_palette.json
- What: K-means/GMM on slab pixels gives a near-uniform grey ramp; BIC never settles, because each pixel mixes 1-2 grains (+ export sharpening, JPEG 4:2:0 kills 1px chroma)
- Fix: Lab, local median 7px (x2 at higher res) = matrix colour; dE>8 blobs = specks; take each speck's peak-dE pixel, GMM on offsets with BIC. Use the highest-res photo (DSC03031 0.34 mm/px). Cross-check two sources with dE2000 (Ivory: matrix 0.37, dark 1.27, white 0.96). Ivory = matrix #b4b2ae 70% + dark specks L52-63 + white specks L81-82.

### [2026-11-10] HOWTO: Riven layer size from actual slab
- Source: Jayson: iadjust mo ang riven texture para mamatch sa actual
- What: Actual Ducon riven (Blush-R artboards, 600mm slab): streak length ~126mm, height ~33mm, aniso ~4, soft symmetric. Noise 3D Scale 3 with Mapping scale (0.26,1.35,0), Detail 2, Rough 0.55, Lac 2.0, ramp 0.35/0.75 EASE gives Lx129 Ly29. Measure mask via background Blender on a copy (emission of ramp, ortho cam), autocorrelation half-width. 16-bit PNG: normalise with numpy, PIL convert('L') clips to white. bl.py output truncates at 6000 chars: write JSON beside the .blend.

### [2026-11-10] RULE: Riven relief must be soft, not sharp
- Source: Jayson: gawin mas soft wag sobrang sharp ng riven
- What: Jayson wants riven soft: wide ramp (0.22/0.88 EASE), dark stop lifted to ~0.45 grey (shallower), noise Detail 1 Roughness 0.4. Matching size alone is not enough; avoid hard edges and deep lows.

### [2026-11-11] LESSON: Texture crops from pallet photos: hi-res reprocess recipe
- Source: Jayson: SORA ANG SATURATION, PANGIT NA
- What: Re-extract from the original JPG, one Lanczos4 warp at 2x the longest source edge, W:H = paper mm ratio, 16-bit PNG, new folder. White balance: do NOT use the white paper photo (auto WB + close-up makes paper far bluer than the stone shot, gains R x1.4-2.3 would turn stones orange); use the session's neutral grey products (Moonstone, Phantom, Waves, Trento Plaza: linear R/G 0.82, B/G 1.19). Saturation +50% after WB is too much for Jayson (pangit); +20% max, show an options sheet.

### [2026-11-11] LESSON: BATCH 7 slab 120x60 names: DSC03103 beige lined = Waves, DSC02996-03016 grey streaky = Plaza, DSC03034 plain = Ivory
- Source: Jayson: mali ito ang waves! / ito plaza ivory malinis
- What: The old TEXTURE_OUTPUTS manifest had Plaza and Waves swapped. Check names against the schedule paper: the finger points at the product about to be shot (DSC03095 points at Waves, Plaza already ticked). Never trust an inherited manifest label without reading the paper.

### [2026-11-17] RULE: Slab bump: no stretch, seamless, no warp
- Source: Jayson: BAKIT SOBRANG STRECH NG BUMP DAPAT YAN SEEMLESS AT HINDI WARP
- What: Bump from a non-square height map on a 3D slab must be seamless and unstretched on every face
- Cause: BOX projection with one Mapping node gave 4707 vs 2913 px/m on side faces
- Fix: Hand-built triplanar: per-plane Combine XYZ, u scale 1/(0.6*W/H), v scale 1/0.6, hard switch by abs object normal, one image copy larger than the slab
- Avoid: Never use UV or BOX projection for map bumps on a slab; verify equal px/m on all axes

### [2026-11-17] RULE: No dark lines between colours
- Source: Jayson: MAGALING ANG GAWA NMO PERO DAPAT WALNG LINE S APAGITAN NG GMA KULAY
- What: Locked ramp B starts at black, so Voronoi distance-to-edge paints dark outlines between grains; Jayson wants NO lines between colours
- Fix: On the COPY set ramp stop0 colour = stop1 grey; relief comes from bump only; locked original untouched
- Avoid: Never leave black grain-edge outlines in colour on Arena/Dune stones
