#!/usr/bin/env python
"""
Takes the visual-analysis parameters of a reference photo (base/dark/light colors,
grain scale, roughness range, bump strength, pattern type) and generates a ready-to-run
Blender Python script that builds the full procedural node tree automatically.

This script does NOT need Blender or bpy to run — it just writes a .py file.
The OUTPUT file is what you paste into Blender's Scripting workspace (or run with
`blender --background --python output.py` if you want it headless) — bpy only exists
inside Blender's own bundled Python, never in a system Python.

Usage:
    python generate_material_script.py --config config.json --out material_script.py

Or edit the DEFAULT_CONFIG below and run with no args for a quick one-off.
"""
import json
import sys
import argparse

DEFAULT_CONFIG = {
    "material_name": "Ducon_Paver_Terracotta",
    "pattern_type": "isotropic",       # isotropic | aggregate | directional
    "base_color_dark": "#4A3527",
    "base_color_mid": "#8B5A45",
    "base_color_light": "#A67C5F",
    "noise_scale_macro": 40.0,
    "noise_scale_micro": 120.0,
    "noise_detail": 6.0,
    "roughness_low": 0.55,
    "roughness_high": 0.85,
    "specular_ior_level": 0.2,
    "bump_scale": 150.0,
    "bump_strength": 0.2,
    "bump_distance": 0.05,
    "needs_pockmarks": True,           # small pitted holes (exposed aggregate look)
    "needs_scatter": False,            # True for loose gravel / crushed stone
    "scatter_density": 1000,           # points per m^2, only used if needs_scatter
}


def hex_to_rgb01(hex_str):
    hex_str = hex_str.lstrip("#")
    r = int(hex_str[0:2], 16) / 255.0
    g = int(hex_str[2:4], 16) / 255.0
    b = int(hex_str[4:6], 16) / 255.0
    return (r, g, b, 1.0)


def build_script(cfg):
    dark = hex_to_rgb01(cfg["base_color_dark"])
    mid = hex_to_rgb01(cfg["base_color_mid"])
    light = hex_to_rgb01(cfg["base_color_light"])
    name = cfg["material_name"]
    pattern = cfg["pattern_type"]

    lines = []
    a = lines.append

    a("import bpy")
    a("")
    a(f"MAT_NAME = {name!r}")
    a("mat = bpy.data.materials.get(MAT_NAME) or bpy.data.materials.new(MAT_NAME)")
    a("mat.use_nodes = True")
    a("nt = mat.node_tree")
    a("nt.nodes.clear()")
    a("links = nt.links")
    a("")
    a("def node(type_id, x, y, **props):")
    a("    n = nt.nodes.new(type_id)")
    a("    n.location = (x, y)")
    a("    for k, v in props.items():")
    a("        setattr(n, k, v)")
    a("    return n")
    a("")
    a("output = node('ShaderNodeOutputMaterial', 900, 0)")
    a("bsdf = node('ShaderNodeBsdfPrincipled', 650, 0)")
    a(f"bsdf.inputs['Specular IOR Level'].default_value = {cfg['specular_ior_level']}")
    a("bsdf.inputs['Metallic'].default_value = 0.0")
    a("links.new(bsdf.outputs['BSDF'], output.inputs['Surface'])")
    a("")
    a("tex_coord = node('ShaderNodeTexCoord', -900, 0)")
    a("mapping = node('ShaderNodeMapping', -700, 0)")
    a("links.new(tex_coord.outputs['Generated'], mapping.inputs['Vector'])")
    a("")

    # ---- CHAIN A: base color ----
    a("# --- CHAIN A: base color (macro variation) ---")
    a(f"noise_macro = node('ShaderNodeTexNoise', -500, 300, label='Macro Noise')")
    a(f"noise_macro.inputs['Scale'].default_value = {cfg['noise_scale_macro']}")
    a(f"noise_macro.inputs['Detail'].default_value = {cfg['noise_detail']}")
    a("links.new(mapping.outputs['Vector'], noise_macro.inputs['Vector'])")
    a("")
    a("ramp_color = node('ShaderNodeValToRGB', -250, 300, label='Base Color Ramp')")
    a("ramp_color.color_ramp.elements[0].position = 0.0")
    a(f"ramp_color.color_ramp.elements[0].color = {dark}")
    a("ramp_color.color_ramp.elements[1].position = 1.0")
    a(f"ramp_color.color_ramp.elements[1].color = {light}")
    a("mid_stop = ramp_color.color_ramp.elements.new(0.5)")
    a(f"mid_stop.color = {mid}")
    a("links.new(noise_macro.outputs['Fac'], ramp_color.inputs['Fac'])")
    a("")

    if pattern == "aggregate":
        a("# pattern_type='aggregate' -> add Voronoi speckle for crushed-stone look")
        a("voronoi_speck = node('ShaderNodeTexVoronoi', -500, 150, label='Aggregate Speckle')")
        a(f"voronoi_speck.inputs['Scale'].default_value = {cfg['noise_scale_micro']}")
        a("voronoi_speck.distance = 'EUCLIDEAN'")
        a("links.new(mapping.outputs['Vector'], voronoi_speck.inputs['Vector'])")
        a("speck_mix = node('ShaderNodeMixRGB', -250, 150, blend_type='MULTIPLY')")
        a("speck_mix.inputs['Fac'].default_value = 0.15")
        a("links.new(ramp_color.outputs['Color'], speck_mix.inputs['Color1'])")
        a("links.new(voronoi_speck.outputs['Distance'], speck_mix.inputs['Color2'])")
        a("base_color_final = speck_mix.outputs['Color']")
    elif pattern == "directional":
        a("# pattern_type='directional' -> stretch macro noise along one axis")
        a("mapping.inputs['Scale'].default_value[1] = 4.0  # stretch Y to fake grain direction")
        a("base_color_final = ramp_color.outputs['Color']")
    else:
        a("# pattern_type='isotropic' -> add fine secondary speckle noise")
        a("noise_micro = node('ShaderNodeTexNoise', -500, 150, label='Micro Speckle')")
        a(f"noise_micro.inputs['Scale'].default_value = {cfg['noise_scale_micro']}")
        a("noise_micro.inputs['Detail'].default_value = 2.0")
        a("links.new(mapping.outputs['Vector'], noise_micro.inputs['Vector'])")
        a("speck_mix = node('ShaderNodeMixRGB', -250, 150, blend_type='MULTIPLY')")
        a("speck_mix.inputs['Fac'].default_value = 0.15")
        a("links.new(ramp_color.outputs['Color'], speck_mix.inputs['Color1'])")
        a("links.new(noise_micro.outputs['Fac'], speck_mix.inputs['Color2'])")
        a("base_color_final = speck_mix.outputs['Color']")

    a("links.new(base_color_final, bsdf.inputs['Base Color'])")
    a("")

    # ---- CHAIN B: roughness ----
    a("# --- CHAIN B: roughness (reuses macro noise Fac) ---")
    a("ramp_rough = node('ShaderNodeValToRGB', -250, 0, label='Roughness Ramp')")
    a(f"ramp_rough.color_ramp.elements[0].position = 0.0")
    a(f"ramp_rough.color_ramp.elements[0].color = ({cfg['roughness_low']}, {cfg['roughness_low']}, {cfg['roughness_low']}, 1.0)")
    a(f"ramp_rough.color_ramp.elements[1].position = 1.0")
    a(f"ramp_rough.color_ramp.elements[1].color = ({cfg['roughness_high']}, {cfg['roughness_high']}, {cfg['roughness_high']}, 1.0)")
    a("links.new(noise_macro.outputs['Fac'], ramp_rough.inputs['Fac'])")
    a("links.new(ramp_rough.outputs['Color'], bsdf.inputs['Roughness'])")
    a("")

    # ---- CHAIN C: bump ----
    a("# --- CHAIN C: bump / micro-detail normal ---")
    a("noise_bump = node('ShaderNodeTexNoise', -500, -250, label='Bump Detail')")
    a(f"noise_bump.inputs['Scale'].default_value = {cfg['bump_scale']}")
    a("noise_bump.inputs['Detail'].default_value = 8.0")
    a("links.new(mapping.outputs['Vector'], noise_bump.inputs['Vector'])")
    a("bump_fac_source = noise_bump.outputs['Fac']")

    if cfg.get("needs_pockmarks"):
        a("# needs_pockmarks=True -> layer in Voronoi F1 for small pitted holes")
        a("voronoi_pock = node('ShaderNodeTexVoronoi', -500, -400, label='Pockmarks')")
        a(f"voronoi_pock.inputs['Scale'].default_value = {cfg['bump_scale'] * 1.3}")
        a("voronoi_pock.distance = 'EUCLIDEAN'")
        a("links.new(mapping.outputs['Vector'], voronoi_pock.inputs['Vector'])")
        a("pock_invert = node('ShaderNodeInvert', -250, -400)")
        a("links.new(voronoi_pock.outputs['Distance'], pock_invert.inputs['Color'])")
        a("bump_combine = node('ShaderNodeMixRGB', -100, -300, blend_type='MULTIPLY')")
        a("bump_combine.inputs['Fac'].default_value = 0.5")
        a("links.new(noise_bump.outputs['Fac'], bump_combine.inputs['Color1'])")
        a("links.new(pock_invert.outputs['Color'], bump_combine.inputs['Color2'])")
        a("bump_fac_source = bump_combine.outputs['Color']")

    a("bump = node('ShaderNodeBump', 200, -300)")
    a(f"bump.inputs['Strength'].default_value = {cfg['bump_strength']}")
    a(f"bump.inputs['Distance'].default_value = {cfg['bump_distance']}")
    a("links.new(bump_fac_source, bump.inputs['Height'])")
    a("links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])")
    a("")
    a("print(f'Material \"{MAT_NAME}\" built with', len(nt.nodes), 'nodes.')")

    if cfg.get("needs_scatter"):
        a("")
        a("# =====================================================================")
        a("# SCATTER SETUP (loose gravel / crushed stone) — apply to a separate")
        a("# ground-plane object, NOT this material's own object. Select your")
        a("# ground plane, then run this section.")
        a("# =====================================================================")
        a("obj = bpy.context.active_object")
        a("if obj is None:")
        a("    print('No active object selected — select your ground plane before running the scatter section.')")
        a("else:")
        a("    gn_mod = obj.modifiers.new(name='GravelScatter', type='NODES')")
        a("    node_group = bpy.data.node_groups.new('GravelScatterGroup', 'GeometryNodeTree')")
        a("    gn_mod.node_group = node_group")
        a("    gn_nodes = node_group.nodes")
        a("    gn_links = node_group.links")
        a("    group_in = gn_nodes.new('NodeGroupInput')")
        a("    group_out = gn_nodes.new('NodeGroupOutput')")
        a("    node_group.interface.new_socket(name='Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')")
        a("    node_group.interface.new_socket(name='Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')")
        a("    distribute = gn_nodes.new('GeometryNodeDistributePointsOnFaces')")
        a(f"    distribute.inputs['Density'].default_value = {cfg['scatter_density']}")
        a("    instance = gn_nodes.new('GeometryNodeInstanceOnPoints')")
        a("    rotate_rand = gn_nodes.new('FunctionNodeRandomValue')")
        a("    rotate_rand.data_type = 'FLOAT_VECTOR'")
        a("    gn_links.new(group_in.outputs[0], distribute.inputs['Mesh'])")
        a("    gn_links.new(distribute.outputs['Points'], instance.inputs['Points'])")
        a("    gn_links.new(rotate_rand.outputs['Value'], instance.inputs['Rotation'])")
        a("    gn_links.new(instance.outputs['Instances'], group_out.inputs[0])")
        a("    print('Scatter node group created. Plug in your rock mesh(es) into')")
        a("    print(\"Instance on Points > Instance manually inside Blender's Geometry Nodes editor.\")")

    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--config", help="Path to a JSON config file (see DEFAULT_CONFIG for shape)")
    p.add_argument("--out", default="material_script.py", help="Output .py path to paste into Blender")
    args = p.parse_args()

    cfg = dict(DEFAULT_CONFIG)
    if args.config:
        with open(args.config, "r", encoding="utf-8") as f:
            cfg.update(json.load(f))

    script = build_script(cfg)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(script)

    print(f"Wrote {args.out} ({len(script.splitlines())} lines).")
    print("Paste this into Blender's Scripting workspace and click Run, or:")
    print(f'  blender --background --python "{args.out}"')


if __name__ == "__main__":
    main()
