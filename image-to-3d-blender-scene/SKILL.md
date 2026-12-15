---
name: image-to-3d-blender-scene
description: Analyze any reference image (technical cutaway diagram, product render, real photo) and procedurally reconstruct it as a full Blender 3D scene — geometry, layout, scale, and materials — not just a single texture. Pipeline is Analyze -> Plan -> Measure -> Build -> Render/Verify, ending in a ready-to-run bpy script. Use when Jayson wants to recreate an image's content as an actual 3D scene in Blender, not describe it as a generation prompt. Trigger phrases: "recreate this in Blender", "3D diagram to Blender", "procedural scene from this image", "copy this image to 3D", "rebuild this cutaway in Blender".
---

# Image → 3D Blender Scene Reconstruction

Turns any reference image into a **procedurally built** Blender scene — real
geometry, real scale, real materials — reconstructed piece by piece, not
recreated by pasting the image as a background plate or texture. The
deliverable is a runnable `.py` scene-build script plus a config JSON that
documents every measurement/decision made along the way.

**Relationship to `image-to-blender-texture`:** that skill builds one
procedural *material* from a photo of a surface. This skill builds the
*scene* — the objects, their layout, their scale, and the cutaway/reveal
geometry that shows what's inside — and calls out to that skill for each
object's material rather than duplicating material logic here. Run the
material skill first for every distinct surface in the image, THEN run this
skill's scene builder, so the material names it references already exist.

## The 5-phase pipeline

### Phase 1 — Image Analysis

Look at the reference image and answer these before touching any config:

1. **What TYPE of image is this?** Technical cutaway/cross-section diagram
   (flat lighting, no shadows, often no background) vs. a real photo
   (directional lighting, depth of field, environmental context) vs. a
   product render (studio lighting, clean background). This decides the
   `lighting` preset and whether cutaway booleans are even relevant (real
   photos rarely show literal cutaways; diagrams almost always do).
2. **What are the distinct objects/materials?** List every visually
   separate element — each will become one entry in the scene plan's
   `objects` array. Don't merge things that read as materially different
   even if geometrically simple (e.g. two different paver colors meeting
   at a seam are TWO objects, not one with a gradient).
3. **What's the spatial arrangement?** Which objects sit on top of/beside/
   inside which others? Sketch the hierarchy in words before assigning any
   coordinates — this becomes the `position_m` values in Phase 3.
4. **Is there a cutaway/reveal?** If the image shows an interior cross-
   section (common in installation/technical diagrams), identify which
   solid volume has a corner/quadrant removed to reveal what's inside —
   this maps to `cutaway_box` with a `cutaway_dimensions_m` /
   `cutaway_position_m` pair.
5. **Is there loose/scattered material?** Gravel, aggregate, mulch, fallen
   leaves, crushed stone — anything made of many small discrete pieces
   needs real instanced geometry (`scatter_geo`), never a flat texture; a
   2D pattern can't cast the individual per-piece shadows that sell "loose
   material" from any angle except straight-down.
6. **Camera angle and lighting style?** Isometric 3-quarter (most technical
   diagrams), top-down, or eye-level perspective? Flat/shadowless studio
   lighting, a single directional sun, or three-point? Match this in the
   `camera`/`lighting` config fields — getting this wrong makes an
   otherwise-correct scene look nothing like the reference.

### Phase 2 — Planning

Decompose the object list from Phase 1 into a build plan: for each object,
decide its primitive `type` (see the table below) and which other objects it
depends on positionally (build dependency order matters less here than in
most 3D work since everything is placed by absolute coordinate, but note it
anyway — it catches planning mistakes before they become measurement
mistakes).

| `type` | Use for | Key params |
|---|---|---|
| `box` | Any simple rectangular solid | `dimensions_m`, `position_m` |
| `cutaway_box` | A solid with a cross-section reveal cut into it | adds `cutaway_dimensions_m`, `cutaway_position_m` |
| `slab` | Thin flat panels — pavers, tiles, sheet material | same as `box`, just semantically thin |
| `cylinder` | Pipes, posts, round columns | `radius_m`, `height_m` |
| `stacked_wall` | Masonry/block walls with visible course lines | `dimensions_m`, `course_height_m` (builds via Array modifier so joint lines actually read) |
| `scatter_geo` | Gravel, aggregate, leaves, any loose material | `bounds_m`, `density_per_m3`/`density_per_m2`, `piece_scale_m`, `piece_shape` |

If the reference has an element that doesn't fit any of these primitives,
don't force it — note it as a manual step in the plan and add a new builder
function to `scripts/generate_scene_script.py`'s `BUILDERS` dict (each is a
short, self-contained function; follow the existing ones as a template).

### Phase 3 — Measuring (scale calibration)

Real-world scale is what makes a reconstruction read as "this specific
thing" instead of "a generic version of this thing." See
`references/measurement-defaults.md` for standard real-world sizes of common
elements (paver thickness, pipe diameters, block sizes, etc.) — use it to
anchor scale when the image itself gives no explicit reference:

1. Pick the object in frame you're most confident about the real size of.
2. Measure its pixel dimensions, compute `meters_per_pixel`.
3. Apply that ratio to every other object's measured pixel bounding box.
4. Write every dimension into the scene plan JSON in meters (Blender's
   native unit) — this is also the artifact that lets someone else check
   your measurements later, so don't skip writing it down even for
   "obvious" sizes.

### Phase 4 — Build (generate + run the script)

Fill a scene-plan JSON (see `references/worked-example-drainage-cutaway.json`
for a complete real example) and run the generator:

```bash
python "C:/Users/MARKETING.USB/.claude/skills/image-to-3d-blender-scene/scripts/generate_scene_script.py" --plan scene_plan.json --out scene_script.py
```

This does NOT need Blender to run — it just writes a `.py` file. Then, in
Blender:

1. First run every material script from `image-to-blender-texture` that this
   plan's `material_ref` fields point to, so those material names exist in
   `bpy.data.materials`.
2. Scripting workspace → open `scene_script.py` → Run. Or headless:
   `blender --background --python scene_script.py`.
3. The script clears the default scene, builds every object via boolean/
   array/geometry-nodes as specified, places the camera per the analyzed
   angle, sets up matching lighting, and leaves the scene ready to render
   (F12).

### Phase 5 — Render & Verify

Render a still from the constructed camera and compare side-by-side against
the original reference. Check specifically:

- **Silhouette match** — do object outlines/proportions line up?
- **Cutaway alignment** — does the reveal show the same interior
  relationships (what's stacked on what, what's inside what)?
- **Scale plausibility** — does anything look obviously too big/small
  relative to its neighbors?
- **Material read** — even before fine-tuning materials, do surfaces
  broadly look like the right kind of thing (matte vs. glossy, rough vs.
  smooth)?

Iterate by editing the scene-plan JSON (not the generated script directly —
regenerate from the plan so the JSON stays the single source of truth) and
re-running Phase 4.

## Honesty about accuracy

This produces a **close structural match**, not a laser-scanned duplicate —
same tradeoff as `image-to-blender-texture`. Primitive-based reconstruction
(boxes, cylinders, arrays, scatter) captures proportion, layout, and material
character faithfully; it will not capture organic/freeform geometry (a
naturalistic rock formation, hand-carved detail) without manual sculpting on
top. Say so explicitly if the reference has elements outside what the
primitive set can represent, rather than silently producing a rough
approximation and calling it exact.

## Output structure (per reconstruction)

```
<project>/
  scene_plan.json          the single source of truth — every measurement + decision
  scene_script.py          generated by generate_scene_script.py, ready to run in Blender
  materials/*.py           generated by image-to-blender-texture, one per material_ref
  render_comparison.png    side-by-side: reference image | rendered reconstruction
```
