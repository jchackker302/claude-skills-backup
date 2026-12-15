#!/usr/bin/env python
"""
Takes a scene-plan JSON (the output of the Analyze -> Plan -> Measure phases in
SKILL.md) and generates a ready-to-run Blender Python script that builds the
full 3D scene: geometry, cutaways, scatter, camera, and lighting.

This script does NOT need Blender or bpy to run — it just writes a .py file.
The OUTPUT file is what you run inside Blender (Scripting workspace, or
`blender --background --python output.py`) — bpy only exists inside Blender's
own bundled Python, never in a system Python.

Object materials are referenced by name only (`material_ref`) — this script
does not build materials. Generate those separately with the sibling skill
`image-to-blender-texture` (scripts/generate_material_script.py) and run that
script BEFORE this one, or in the same Blender session, so the material names
already exist in bpy.data.materials when this scene script assigns them.

Usage:
    python generate_scene_script.py --plan scene_plan.json --out scene_script.py

Or edit DEFAULT_PLAN below and run with no args for a quick one-off.
"""
import json
import argparse

DEFAULT_PLAN = {
    "scene_name": "reference_scene",
    "camera": {"angle": "isometric_45", "distance_m": 2.5, "height_m": 1.8, "target": [0, 0, 0]},
    "lighting": "flat_studio",   # flat_studio | directional_sun | three_point
    "objects": [
        {
            "type": "cutaway_box",
            "name": "ground_base",
            "dimensions_m": [1.0, 1.0, 0.3],
            "position_m": [0, 0, -0.15],
            "cutaway_dimensions_m": [0.5, 0.5, 0.35],
            "cutaway_position_m": [0.25, 0.25, -0.15],
            "material_ref": None,
        }
    ],
}


# ============================================================
# Per-object-type builder snippets. Each returns a list of bpy
# statement strings that construct + name + position that object.
# Extend this dict to add new primitive types as new diagrams need them.
# ============================================================

def _box(o):
    dx, dy, dz = o["dimensions_m"]
    px, py, pz = o["position_m"]
    lines = [
        f"bpy.ops.mesh.primitive_cube_add(size=1, location=({px}, {py}, {pz}))",
        f"obj = bpy.context.active_object",
        f"obj.name = '{o['name']}'",
        f"obj.scale = ({dx/2}, {dy/2}, {dz/2})",
        f"bpy.ops.object.transform_apply(scale=True)",
    ]
    return lines


def _cutaway_box(o):
    """A solid box with a second box boolean-subtracted from one corner —
    this is THE core trick for every cross-section/cutaway diagram: model
    the full volume, then cut away the quadrant the reference image reveals."""
    dx, dy, dz = o["dimensions_m"]
    px, py, pz = o["position_m"]
    cdx, cdy, cdz = o["cutaway_dimensions_m"]
    cpx, cpy, cpz = o["cutaway_position_m"]
    name = o["name"]
    lines = [
        f"bpy.ops.mesh.primitive_cube_add(size=1, location=({px}, {py}, {pz}))",
        f"obj = bpy.context.active_object",
        f"obj.name = '{name}'",
        f"obj.scale = ({dx/2}, {dy/2}, {dz/2})",
        f"bpy.ops.object.transform_apply(scale=True)",
        f"bpy.ops.mesh.primitive_cube_add(size=1, location=({cpx}, {cpy}, {cpz}))",
        f"cutter = bpy.context.active_object",
        f"cutter.name = '{name}_cutter'",
        f"cutter.scale = ({cdx/2}, {cdy/2}, {cdz/2})",
        f"bpy.ops.object.transform_apply(scale=True)",
        f"mod = obj.modifiers.new(name='cutaway', type='BOOLEAN')",
        f"mod.operation = 'DIFFERENCE'",
        f"mod.object = cutter",
        f"bpy.context.view_layer.objects.active = obj",
        f"bpy.ops.object.modifier_apply(modifier='cutaway')",
        f"bpy.data.objects.remove(cutter, do_unlink=True)",
    ]
    return lines


def _slab(o):
    """Thin flat rectangular prism — pavers, tiles, sheet materials."""
    return _box(o)


def _cylinder(o):
    r = o["radius_m"]
    h = o["height_m"]
    px, py, pz = o["position_m"]
    name = o["name"]
    lines = [
        f"bpy.ops.mesh.primitive_cylinder_add(radius={r}, depth={h}, location=({px}, {py}, {pz}))",
        f"obj = bpy.context.active_object",
        f"obj.name = '{name}'",
    ]
    return lines


def _stacked_wall(o):
    """A wall/pillar built from a vertical array of block courses — use an
    Array modifier along Z on a single block unit so the joint lines read
    as real stacked masonry, not one smooth extruded volume."""
    dx, dy, dz = o["dimensions_m"]
    px, py, pz = o["position_m"]
    course_height = o.get("course_height_m", 0.15)
    n_courses = max(1, int(round(dz / course_height)))
    name = o["name"]
    lines = [
        f"bpy.ops.mesh.primitive_cube_add(size=1, location=({px}, {py}, {pz - dz/2 + course_height/2}))",
        f"obj = bpy.context.active_object",
        f"obj.name = '{name}'",
        f"obj.scale = ({dx/2}, {dy/2}, {course_height/2 * 0.94})",  # slight gap for joint line
        f"bpy.ops.object.transform_apply(scale=True)",
        f"mod = obj.modifiers.new(name='courses', type='ARRAY')",
        f"mod.count = {n_courses}",
        f"mod.relative_offset_display_size = (0, 0, 1.0/0.94)",
        f"bpy.ops.object.modifier_apply(modifier='courses')",
    ]
    return lines


def _bar_array(o):
    """A repeated array of thin parallel bars along one axis — grill grates,
    fence slats, louvers. Generalizes the same Array-modifier trick used by
    _stacked_wall but along a caller-specified axis instead of always Z."""
    dx, dy, dz = o["bar_dimensions_m"]
    px, py, pz = o["position_m"]
    axis = o.get("array_axis", "y")  # which axis the bars repeat along
    gap = o.get("gap_m", 0.02)
    count = o["count"]
    name = o["name"]
    axis_idx = {"x": 0, "y": 1, "z": 2}[axis]
    offset_vec = [0, 0, 0]
    span = {"x": dx, "y": dy, "z": dz}[axis]
    offset_vec[axis_idx] = 1.0 + gap / span
    lines = [
        f"bpy.ops.mesh.primitive_cube_add(size=1, location=({px}, {py}, {pz}))",
        f"obj = bpy.context.active_object",
        f"obj.name = '{name}'",
        f"obj.scale = ({dx/2}, {dy/2}, {dz/2})",
        f"bpy.ops.object.transform_apply(scale=True)",
        f"mod = obj.modifiers.new(name='bars', type='ARRAY')",
        f"mod.count = {count}",
        f"mod.relative_offset_display_size = ({offset_vec[0]}, {offset_vec[1]}, {offset_vec[2]})",
        f"bpy.ops.object.modifier_apply(modifier='bars')",
    ]
    return lines


def _scatter_geo(o):
    """
    Geometry-Nodes point-scatter for loose material (gravel backfill,
    aggregate base texture, fallen leaves) — a flat texture cannot cast the
    individual per-piece shadows that sell "loose scattered material" at
    any angle other than straight-down, so this always uses real instanced
    geometry, matching the same reasoning as the image-to-blender-texture
    skill's `needs_scatter` flag.
    """
    dx, dy, dz = o["bounds_m"]
    px, py, pz = o["position_m"]
    density = o.get("density_per_m3", o.get("density_per_m2", 1000))
    piece_scale = o.get("piece_scale_m", 0.02)
    piece_shape = o.get("piece_shape", "rock")  # rock | leaf
    name = o["name"]

    lines = [
        f"bpy.ops.mesh.primitive_cube_add(size=1, location=({px}, {py}, {pz}))",
        f"domain = bpy.context.active_object",
        f"domain.name = '{name}_domain'",
        f"domain.scale = ({dx/2}, {dy/2}, {dz/2})",
        f"bpy.ops.object.transform_apply(scale=True)",
        f"gn_mod = domain.modifiers.new(name='scatter', type='NODES')",
        f"gn_group = bpy.data.node_groups.new('{name}_scatter_nodes', 'GeometryNodeTree')",
        f"gn_mod.node_group = gn_group",
        f"gn_group.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')",
        f"gn_group.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')",
        f"nodes = gn_group.nodes",
        f"links = gn_group.links",
        f"n_in = nodes.new('NodeGroupInput')",
        f"n_out = nodes.new('NodeGroupOutput')",
        f"n_distribute = nodes.new('GeometryNodeDistributePointsOnFaces')",
        f"n_distribute.inputs['Density'].default_value = {density}",
        f"n_instance = nodes.new('GeometryNodeInstanceOnPoints')",
        (f"n_source = nodes.new('GeometryNodeMeshIcoSphere')" if piece_shape == "rock"
         else f"n_source = nodes.new('GeometryNodeMeshCircle')"),
        f"n_source.inputs[{'1' if piece_shape == 'rock' else 0}].default_value = {piece_scale}"
        if piece_shape == "rock" else f"n_source.inputs['Radius'].default_value = {piece_scale}",
        f"n_rot_rand = nodes.new('FunctionNodeRandomValue')",
        f"n_rot_rand.data_type = 'FLOAT_VECTOR'",
        f"n_rot_rand.inputs[0].default_value = (0, 0, 0)",
        f"n_rot_rand.inputs[1].default_value = (6.283, 6.283, 6.283)",
        f"n_scale_rand = nodes.new('FunctionNodeRandomValue')",
        f"n_scale_rand.inputs['Min'].default_value = 0.6",
        f"n_scale_rand.inputs['Max'].default_value = 1.4",
        f"links.new(n_in.outputs[0], n_distribute.inputs['Mesh'])",
        f"links.new(n_distribute.outputs['Points'], n_instance.inputs['Points'])",
        f"links.new(n_source.outputs['Mesh'], n_instance.inputs['Instance'])",
        f"links.new(n_rot_rand.outputs['Value'], n_instance.inputs['Rotation'])",
        f"links.new(n_scale_rand.outputs['Value'], n_instance.inputs['Scale'])",
        f"links.new(n_instance.outputs['Instances'], n_out.inputs[0])",
        f"domain.hide_render = False",
        f"domain.display_type = 'WIRE'  # hide the bounding domain mesh itself, keep instances visible",
    ]
    return lines


BUILDERS = {
    "box": _box,
    "cutaway_box": _cutaway_box,
    "slab": _slab,
    "cylinder": _cylinder,
    "stacked_wall": _stacked_wall,
    "bar_array": _bar_array,
    "scatter_geo": _scatter_geo,
}


CAMERA_PRESETS = {
    # angle name -> (elevation_deg, notes)
    "isometric_45": 45.0,
    "top_down": 89.0,
    "eye_level": 5.0,
    "three_quarter_low": 25.0,
}


def build_camera_lines(cam_cfg):
    import math
    angle_name = cam_cfg.get("angle", "isometric_45")
    elev = CAMERA_PRESETS.get(angle_name, 45.0)
    dist = cam_cfg.get("distance_m", 2.5)
    height = cam_cfg.get("height_m", dist * math.sin(math.radians(elev)))
    horiz = dist * math.cos(math.radians(elev))
    tx, ty, tz = cam_cfg.get("target", [0, 0, 0])
    # horizontal azimuth around the target — defaults to 45deg (classic isometric
    # 3/4 view); set azimuth_deg=0 for a straight-on frontal shot, 90 for a pure
    # side view, etc.
    azimuth = math.radians(cam_cfg.get("azimuth_deg", 45.0))
    cx = tx + horiz * math.sin(azimuth)
    cy = ty - horiz * math.cos(azimuth)
    cz = tz + height
    lines = [
        f"bpy.ops.object.camera_add(location=({cx}, {cy}, {cz}))",
        f"cam = bpy.context.active_object",
        f"cam.name = 'ReferenceCamera'",
        f"direction = mathutils.Vector(({tx}, {ty}, {tz})) - cam.location",
        f"rot_quat = direction.to_track_quat('-Z', 'Y')",
        f"cam.rotation_euler = rot_quat.to_euler()",
        f"bpy.context.scene.camera = cam",
    ]
    return lines


def build_lighting_lines(style):
    if style == "flat_studio":
        return [
            "bpy.ops.object.light_add(type='AREA', location=(2, -2, 3))",
            "key = bpy.context.active_object; key.data.energy = 400; key.data.size = 3",
            "bpy.ops.object.light_add(type='AREA', location=(-2, 2, 3))",
            "fill = bpy.context.active_object; fill.data.energy = 200; fill.data.size = 3",
            "bpy.ops.object.light_add(type='AREA', location=(0, 0, 4))",
            "top = bpy.context.active_object; top.data.energy = 150; top.data.size = 4",
        ]
    if style == "directional_sun":
        return [
            "bpy.ops.object.light_add(type='SUN', location=(3, -3, 5))",
            "sun = bpy.context.active_object; sun.data.energy = 3.0",
            "sun.rotation_euler = (0.9, 0.0, 0.8)",
        ]
    if style == "three_point":
        return [
            "bpy.ops.object.light_add(type='AREA', location=(3, -2, 3))",
            "key = bpy.context.active_object; key.data.energy = 500",
            "bpy.ops.object.light_add(type='AREA', location=(-3, -1, 2))",
            "fill = bpy.context.active_object; fill.data.energy = 150",
            "bpy.ops.object.light_add(type='AREA', location=(0, 3, 3))",
            "rim = bpy.context.active_object; rim.data.energy = 250",
        ]
    return []


def build_script(plan):
    lines = []
    a = lines.append

    a("import bpy")
    a("import mathutils")
    a("")
    a("# ============================================================")
    a(f"# Scene: {plan['scene_name']}")
    a("# Generated by image-to-3d-blender-scene/scripts/generate_scene_script.py")
    a("# Run this INSIDE Blender (Scripting workspace) or headless:")
    a("#   blender --background --python this_file.py")
    a("# Materials referenced by name must already exist in bpy.data.materials —")
    a("# generate them first with the image-to-blender-texture skill.")
    a("# ============================================================")
    a("")
    a("# clear default scene objects (cube/camera/light) for a clean build")
    a("bpy.ops.object.select_all(action='SELECT')")
    a("bpy.ops.object.delete(use_global=False)")
    a("")

    for o in plan["objects"]:
        builder = BUILDERS.get(o["type"])
        if builder is None:
            a(f"# WARNING: unknown object type '{o['type']}' for '{o.get('name')}' — skipped")
            continue
        a(f"# --- {o['name']} ({o['type']}) ---")
        for line in builder(o):
            a(line)
        mat_ref = o.get("material_ref")
        if mat_ref:
            a(f"if '{mat_ref}' in bpy.data.materials:")
            a(f"    obj.data.materials.append(bpy.data.materials['{mat_ref}'])")
            a(f"else:")
            a(f"    print('WARNING: material {mat_ref} not found - generate it first with image-to-blender-texture')")
        a("")

    a("# --- camera ---")
    for line in build_camera_lines(plan.get("camera", {})):
        a(line)
    a("")

    a("# --- lighting ---")
    for line in build_lighting_lines(plan.get("lighting", "flat_studio")):
        a(line)
    a("")

    a("# --- world background (neutral grey, avoids color-cast on matte materials) ---")
    a("world = bpy.data.worlds.new('SceneWorld') if not bpy.data.worlds else bpy.data.worlds[0]")
    a("bpy.context.scene.world = world")
    a("world.node_tree.nodes['Background'].inputs[0].default_value = (0.9, 0.9, 0.9, 1.0)")
    a("world.node_tree.nodes['Background'].inputs[1].default_value = 1.0")
    a("")
    a("print('Scene build complete. Press F12 or use Render > Render Image to preview.')")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", help="path to scene_plan.json")
    parser.add_argument("--out", default="scene_script.py")
    args = parser.parse_args()

    if args.plan:
        with open(args.plan) as f:
            plan = json.load(f)
    else:
        plan = DEFAULT_PLAN

    script_text = build_script(plan)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(script_text)
    print(f"Wrote {args.out} ({len(plan['objects'])} objects)")


if __name__ == "__main__":
    main()
