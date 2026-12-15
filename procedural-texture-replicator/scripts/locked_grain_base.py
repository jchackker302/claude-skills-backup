"""locked_grain_base.py - JAYSON'S LOCKED GRAIN BASE FORMULA (approved 2026-10-22: "ITO ANG GUSTO KONG TEXTURE! TAMA NA ITO! ILOCK MO").
DO NOT CHANGE ANY NUMBER, NODE OR LINK IN THIS FILE. It rebuilds the approved material exactly (pixel-identical, verified).
Source: SlabTextures_RE_v06_tutorial_TUT4.blend, scene AGG_PROC, material "Material.002" on SLAB_596x596.

Run inside Blender:
    ns = {}; exec(open(r"<this file>").read(), ns)
    mat = ns["build_locked_grain_base"]()                 # returns the material "LOCKED_GrainBase"
    ns["setup_locked_scene"](scene, slab_obj)             # optional: the approved light / camera / render settings
"""
import bpy, math

NAME = "LOCKED_GrainBase"


def build_locked_grain_base(name=NAME):
    if name in bpy.data.materials:
        return bpy.data.materials[name]                      # never overwrite the locked one
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links
    tc = N.new("ShaderNodeTexCoord"); tc.location = (-1400, 0)
    mp = N.new("ShaderNodeMapping"); mp.vector_type = "POINT"; mp.location = (-1200, 0)
    # A) cloud mask: Noise -> Color Ramp
    nz = N.new("ShaderNodeTexNoise"); nz.noise_dimensions = "3D"; nz.noise_type = "FBM"; nz.normalize = True; nz.location = (-950, 250)
    nz.inputs["Scale"].default_value = 7.899999618530273; nz.inputs["Detail"].default_value = 14.999999046325684
    nz.inputs["Roughness"].default_value = 1.0; nz.inputs["Lacunarity"].default_value = 2.0; nz.inputs["Distortion"].default_value = 0.0
    r1 = N.new("ShaderNodeValToRGB"); r1.location = (-700, 250); c = r1.color_ramp; c.interpolation = "LINEAR"; c.color_mode = "RGB"
    c.elements[0].position = 0.39999982714653015; c.elements[0].color = (0.14248673617839813, 0.14248673617839813, 0.14248673617839813, 1.0)
    c.elements[1].position = 0.5636367201805115; c.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    # B) grains: Voronoi Distance to Edge (Scale 350 on UV 0..1 = 600 mm -> 1.71 mm grain pitch)
    vo = N.new("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "3D"; vo.feature = "DISTANCE_TO_EDGE"; vo.distance = "EUCLIDEAN"
    vo.normalize = False; vo.location = (-950, -150)
    vo.inputs["Scale"].default_value = 350.0; vo.inputs["Detail"].default_value = 0.0; vo.inputs["Roughness"].default_value = 0.5
    vo.inputs["Lacunarity"].default_value = 2.0; vo.inputs["Randomness"].default_value = 1.0
    # C) combine: Mix (A = cloud ramp, B = voronoi edge, Factor 0.8917) -> height AND colour
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MIX"; mx.clamp_factor = True; mx.location = (-450, 0)
    mx.inputs["Factor"].default_value = 0.8916666507720947
    r2 = N.new("ShaderNodeValToRGB"); r2.location = (-200, 200); c2 = r2.color_ramp; c2.interpolation = "LINEAR"; c2.color_mode = "RGB"
    c2.elements[0].position = 0.040909089148044586; c2.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    c2.elements[1].position = 0.09545464813709259; c2.elements[1].color = (0.2570433020591736, 0.2570433020591736, 0.2570433020591736, 1.0)
    e3 = c2.elements.new(0.2454541027545929); e3.color = (0.9082849025726318, 0.9137758612632751, 1.0, 1.0)
    bp = N.new("ShaderNodeBump"); bp.invert = True; bp.location = (-200, -200)
    bp.inputs["Strength"].default_value = 1.0; bp.inputs["Distance"].default_value = 1.0
    if "Filter Width" in bp.inputs: bp.inputs["Filter Width"].default_value = 1.0
    b = N.new("ShaderNodeBsdfPrincipled"); b.location = (100, 0)
    b.inputs["Metallic"].default_value = 0.0; b.inputs["Roughness"].default_value = 0.5; b.inputs["IOR"].default_value = 1.5
    if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = 0.5
    out = N.new("ShaderNodeOutputMaterial"); out.target = "ALL"; out.location = (400, 0)
    L.new(tc.outputs["UV"], mp.inputs["Vector"])
    L.new(mp.outputs["Vector"], vo.inputs["Vector"]); L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    L.new(nz.outputs["Fac"], r1.inputs["Fac"])
    L.new(r1.outputs["Color"], mx.inputs["A"] if "A" in mx.inputs else mx.inputs[6])
    L.new(vo.outputs["Distance"], [s for s in mx.inputs if s.identifier == "B_Color"][0])
    res = [s for s in mx.outputs if s.identifier == "Result_Color"][0]
    L.new(res, bp.inputs["Height"]); L.new(res, r2.inputs["Fac"])
    L.new(r2.outputs["Color"], b.inputs["Base Color"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    L.new(b.outputs["BSDF"], out.inputs["Surface"])
    m["LOCKED"] = "Jayson 2026-10-22 - do not edit"
    return m


def setup_locked_scene(sc, slab):
    """Approved render setup: slab 600x600 mm plane with UV 0..1, top ortho camera, Sun 1.0 + weak white world 0.15."""
    sc.render.engine = "CYCLES"; sc.cycles.samples = 32; sc.cycles.use_denoising = False
    sc.cycles.use_auto_tile = False; sc.cycles.tile_size = 8192          # whole frame, not tiles
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0.0; sc.view_settings.gamma = 1.0
    sc.render.resolution_x = sc.render.resolution_y = 3000
    sun = bpy.data.objects.get("Sun")
    if not sun:
        ld = bpy.data.lights.new("Sun", "SUN"); sun = bpy.data.objects.new("Sun", ld); sc.collection.objects.link(sun)
    sun.data.energy = 1.0; sun.data.angle = 0.009180432185530663; sun.data.color = (1, 1, 1)
    sun.rotation_euler = (-0.4411635994911194, -0.6241680979728699, -0.007854425348341465)
    sun.location = (-0.6135812401771545, 0.4730197489261627, 0.4284740686416626)
    w = sc.world or bpy.data.worlds.new("W_AGG"); sc.world = w; w.use_nodes = True
    bg = [n for n in w.node_tree.nodes if n.type == "BACKGROUND"][0]
    bg.inputs["Color"].default_value = (1, 1, 1, 1); bg.inputs["Strength"].default_value = 0.15
    slab.data.materials.clear(); slab.data.materials.append(build_locked_grain_base())
