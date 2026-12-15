---
name: image-to-blender-procedural-texture
description: Analyze a reference photo of any material (brick, paver, rock, concrete, gravel) and generate a ready-to-run Blender Python script that builds the matching procedural node material — Noise/Voronoi textures, ColorRamps, Bump, and Geometry Nodes scatter for loose aggregate. Use when Jayson wants to digitally replicate a real-world texture in Blender using nodes/modifiers, not by pasting the photo itself as an image texture.
---

# Image → Blender Procedural Texture

Turns a reference photo into a **procedural** Blender material — built entirely from
Noise/Voronoi/ColorRamp/Bump nodes (and Geometry Nodes scatter for loose material like
gravel), never by using the photo itself as an Image Texture. The goal is a material that
*reads* the same as the reference, is infinitely tileable, and stays fully editable
(color, scale, roughness) after the fact — the tradeoff for that editability is that this
is a close visual match, not a pixel-identical copy (see "Honesty about accuracy" below).

## Step 1 — Image analysis (do this before touching Blender)

Look at the reference photo and answer six questions. Every answer maps directly to a
parameter in Step 2's config — this is not a vibe check, it's a spec extraction.

| # | Question | Feeds into |
|---|---|---|
| 1 | **Base color range** — what are the darkest, middle, and lightest tones actually present? Give 3 hex values, not one "average" color. | `base_color_dark/mid/light` |
| 2 | **Grain size & density** — fine/medium/coarse, and how tightly packed? | `noise_scale_macro`, `noise_scale_micro` |
| 3 | **Macro pattern** — isotropic (same in every direction), aggregate/speckled (crushed-stone look), or directional (wood grain, brushed metal)? | `pattern_type` |
| 4 | **Micro-roughness** — are the dark spots real pits/holes, or just color? If real pits with visible depth, `needs_pockmarks: true`. | `needs_pockmarks` |
| 5 | **Sheen** — matte, satin, or glossy? Look for any specular highlight at all. | `specular_ior_level`, `roughness_low/high` |
| 6 | **Is the material a solid surface or loose scattered pieces** (gravel, crushed stone, mulch)? Loose material needs real 3D geometry scatter, not a flat texture — a 2D noise pattern cannot cast the individual shadows that sell "loose rocks" at any angle other than straight-down. | `needs_scatter` |

If real directional lighting/shadow is visible in the photo (not flat studio light), you
can additionally infer true relative height from shadow length/darkness instead of
guessing bump strength — use this when available, it's more reliable than eyeballing.

## Step 2 — Generate the material script

Fill a JSON config from the Step 1 answers and run the generator:

```bash
python "C:/Users/MARKETING.USB/.claude/skills/image-to-blender-texture/scripts/generate_material_script.py" --config <config.json> --out <material_name>.py
```

Config shape (see `scripts/generate_material_script.py`'s `DEFAULT_CONFIG` for the full
reference):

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
  "needs_scatter": false,
  "scatter_density": 1000
}
```

`pattern_type` controls which node chain gets built for base color:
- `isotropic` → macro Noise + a second fine Noise layer for speckle (paver, concrete)
- `aggregate` → macro Noise + Voronoi speckle mixed in (crushed stone, terrazzo)
- `directional` → macro Noise stretched along one axis (wood grain, brushed metal)

## Step 3 — Run the generated script in Blender

The generator writes a plain `.py` file — it does NOT need Blender to run (it's just
building text), but the file it produces DOES need `bpy`, which only exists inside
Blender's own bundled Python. Two ways to run it:

1. **Scripting workspace (interactive, recommended for iteration):** open Blender →
   Scripting tab → open the generated `.py` → click Run. The material appears in
   `bpy.data.materials`, ready to assign to any object.
2. **Headless:** `blender --background --python "<material_name>.py"` — useful for
   batch-generating several materials without opening the UI.

If `needs_scatter` was true, the script also builds a Geometry Nodes group on
whatever object is active when you run it — select your ground-plane object FIRST,
then run. The generated group leaves the "Instance on Points > Instance" socket
unconnected on purpose: plug in your own small rock mesh(es) there manually inside the
Geometry Nodes editor, since the script can't safely guess which mesh in your scene is
meant to be scattered.

## Step 4 — Compare against the reference and iterate

Render a quick preview and hold it next to the reference photo. Common fixes, and which
parameter to touch:

| What's off | Fix |
|---|---|
| Pattern repeats/tiles visibly | Increase `noise_detail` or lower `noise_scale_macro` |
| Looks too smooth/plasticky | Increase `bump_strength`, widen `roughness_low`→`roughness_high` gap |
| Speckle looks like static, not real grain | Switch `pattern_type` to `aggregate` for Voronoi-based speckle instead of pure Noise |
| Colors read flat, no depth | Widen the gap between `base_color_dark` and `base_color_light`, or add a third mid-tone stop |
| Loose material looks painted-on, not real | Set `needs_scatter: true` — a flat texture cannot sell individual rock shadows at a grazing angle |

## Honesty about accuracy (read before promising a result to Jayson)

**This is a close visual match, not a 100% pixel-identical replication.** A single
reference photo bakes lighting, shadow, and highlight into one flat image — there is no
way to fully separate the material's true color/roughness/height from that one photo
without multiple lighting angles or measurement equipment. Procedural noise nodes
*approximate* the pattern; they do not reproduce the literal captured pixels.

What this method DOES deliver, reliably: a material that reads correctly at typical
render distances, tiles infinitely with no seams, and stays fully editable (recolor,
rescale, restyle) after generation — three things a literal photo-texture can't do as
well. If a shot needs the reference photo's EXACT pixels (e.g. a hero macro insert where
the specific pattern matters), that calls for a different technique — using the photo
itself as an Image Texture node with derived roughness/normal maps — not this procedural
approach. Flag that distinction to Jayson rather than quietly picking one.

## Notes

- Built 2026-08-11 per Jayson's explicit direction: procedural node/modifier replication
  in Blender, not photo-extraction. See `references/analysis-worked-examples.md` for the
  three real analyses this generator was validated against (terracotta paver, black
  aggregate corner cap, loose gravel).
