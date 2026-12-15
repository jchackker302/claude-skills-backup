---
name: image_to_blender_worked_examples
description: Three real image-analysis-to-config examples this skill's generator was built and validated against — terracotta paver (isotropic), black aggregate corner cap (aggregate + directional bloom), loose crushed gravel (scatter). Use as calibration reference when analyzing a new material photo.
---

# Worked Examples

## Example 1 — Terracotta paver (isotropic, pockmarked)

Reference: flat top-down photo, warm rust/terracotta paver, fine speckled grain, no
visible directional light.

| Analysis question | Answer |
|---|---|
| Base color range | dark #4A3527, mid #8B5A45, light #A67C5F |
| Grain | fine-to-medium, dense, isotropic |
| Micro-roughness | real small pits (exposed aggregate), not just color |
| Sheen | fully matte, zero specular highlight anywhere |
| Loose or solid | solid surface |

```json
{
  "material_name": "Ducon_Terracotta_Paver",
  "pattern_type": "isotropic",
  "base_color_dark": "#4A3527",
  "base_color_mid": "#8B5A45",
  "base_color_light": "#A67C5F",
  "noise_scale_macro": 40.0,
  "noise_scale_micro": 120.0,
  "roughness_low": 0.55,
  "roughness_high": 0.85,
  "bump_scale": 150.0,
  "bump_strength": 0.2,
  "needs_pockmarks": true,
  "needs_scatter": false
}
```

## Example 2 — Black aggregate corner cap (with chalky bloom streak)

Reference: matte black pyramidal corner piece, rougher aggregate than the paver, visible
whitish chalky streaks (efflorescence/dust) running in one direction, visible geometry
seam down the middle.

Key difference from Example 1: the bloom streak is DIRECTIONAL even though the base
aggregate grain is isotropic — this needed an extra manual node chain (not yet a generator
config field) mixed on top via Overlay/Screen blend at low Fac (0.2-0.3), using a Noise
Texture stretched along one axis via the Mapping node's non-uniform Scale. The visible
seam was built as real mesh geometry (two halves joined), not as a texture line — texture
seams never read as convincingly sharp as an actual mesh edge under grazing light.

```json
{
  "material_name": "Ducon_Black_Aggregate_Cap",
  "pattern_type": "aggregate",
  "base_color_dark": "#0D0D0D",
  "base_color_mid": "#2A2A2A",
  "base_color_light": "#3D3D3D",
  "noise_scale_macro": 60.0,
  "noise_scale_micro": 200.0,
  "roughness_low": 0.6,
  "roughness_high": 0.9,
  "bump_scale": 180.0,
  "bump_strength": 0.25,
  "needs_pockmarks": true,
  "needs_scatter": false
}
```
Manual addition after generation: a stretched-Noise + hard-cutoff ColorRamp mixed via
Overlay (Fac 0.25) into the Base Color output, for the chalky streak — not yet
parameterized in the generator; add by hand in the Shader Editor when a photo shows this.

## Example 3 — Loose crushed gravel (scatter, not texture)

Reference: mixed grey crushed stone, irregular sizes, clearly individual pieces with
their own cast shadows even from directly overhead.

This is the case that rules out a flat texture entirely — individual stone shadows and
silhouette edges cannot be faked by a 2D bump map at any grazing angle. Requires actual
geometry instancing.

```json
{
  "material_name": "Ducon_Gravel_Aggregate",
  "pattern_type": "aggregate",
  "base_color_dark": "#4A4A4A",
  "base_color_mid": "#6A6A6A",
  "base_color_light": "#8A8A8A",
  "noise_scale_macro": 50.0,
  "noise_scale_micro": 150.0,
  "roughness_low": 0.5,
  "roughness_high": 0.75,
  "needs_pockmarks": false,
  "needs_scatter": true,
  "scatter_density": 900
}
```

After running: select the ground-plane object BEFORE running the script (the Geometry
Nodes modifier attaches to whatever's active). Then, inside the Geometry Nodes editor,
manually wire 4-6 small pre-modeled irregular rock meshes into the generated group's
"Instance on Points" node — the script deliberately leaves this unconnected since it
cannot safely guess which mesh in the scene is the rock.
