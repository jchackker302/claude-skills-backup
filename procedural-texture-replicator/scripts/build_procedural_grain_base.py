"""build_procedural_grain_base.py - run INSIDE Blender (exec). Fast, resolution-independent aggregate base, grain by grain, no geometry.

Every grain = one Voronoi cell, shrunk by its own random inset (Distance-To-Edge), so neighbouring grains can NEVER touch,
merge or overlap: a clean cement gap always separates them. The cell polygon gives the angular chip shape. Each grain has
its own random grey tone and its own tilt/dome (reads as a lit facet with a small shadow side). Pure shader maths, so it
stays razor sharp at any zoom and costs almost nothing in the viewport.

Namespace in:  OUT_DIR (str), VARIATIONS (list of dicts, optional), REAL_MM (slab size, default 596)
Params (per variation): seed, cell_mm (mean grain pitch), gap (cell units), inset_rand, tilt, dome, tone_lo, tone_hi, matrix, depth
Builds scene "AGG_PROC": plane REAL_MM x REAL_MM (true size), camera, sun + fill, material per variation. Returns names.
"""
import bpy, math, os

REAL_MM = globals().get("REAL_MM", 596.0)
OUT_DIR = globals().get("OUT_DIR", "")
DEFAULT = [
    dict(name="V1", seed=11, cell_mm=0.80, gap=0.10, inset_rand=0.16, tilt=0.55, dome=0.55, tone_lo=0.17, tone_hi=0.60, matrix=0.07, depth=0.5),
    dict(name="V2", seed=23, cell_mm=0.86, gap=0.12, inset_rand=0.18, tilt=0.50, dome=0.60, tone_lo=0.16, tone_hi=0.62, matrix=0.07, depth=0.5),
    dict(name="V3", seed=37, cell_mm=0.92, gap=0.09, inset_rand=0.14, tilt=0.60, dome=0.50, tone_lo=0.18, tone_hi=0.58, matrix=0.08, depth=0.5),
    dict(name="V4", seed=51, cell_mm=0.84, gap=0.11, inset_rand=0.20, tilt=0.52, dome=0.58, tone_lo=0.15, tone_hi=0.63, matrix=0.07, depth=0.5),
    dict(name="V5", seed=67, cell_mm=0.78, gap=0.13, inset_rand=0.15, tilt=0.58, dome=0.52, tone_lo=0.17, tone_hi=0.60, matrix=0.08, depth=0.5),
]
VARIATIONS = globals().get("VARIATIONS", DEFAULT)

sc = bpy.data.scenes.get("AGG_PROC") or bpy.data.scenes.new("AGG_PROC")
bpy.context.window.scene = sc
for o in list(sc.objects): bpy.data.objects.remove(o, do_unlink=True)


def math_(nt, op, a=None, b=None, c=None, clamp=False):
    n = nt.nodes.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: nt.links.new(v, n.inputs[i])
    return n.outputs[0]


def make_material(P):
    nm = f"MAT_AggBase_{P['name']}"
    if nm in bpy.data.materials: bpy.data.materials.remove(bpy.data.materials[nm])
    m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links
    out = N.new("ShaderNodeOutputMaterial"); bsdf = N.new("ShaderNodeBsdfPrincipled")
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
    s = 1000.0 / P["cell_mm"]                       # cells per metre (object coords are metres): 1 cell = cell_mm
    mp.inputs["Scale"].default_value = (s, s, 0.0); mp.inputs["Location"].default_value = (P["seed"] * 7.31, P["seed"] * 3.17, 0.0)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    va = N.new("ShaderNodeTexVoronoi"); va.voronoi_dimensions = "3D"; va.feature = "F1"; va.distance = "EUCLIDEAN"
    vb = N.new("ShaderNodeTexVoronoi"); vb.voronoi_dimensions = "3D"; vb.feature = "DISTANCE_TO_EDGE"
    for v in (va, vb):
        v.inputs["Scale"].default_value = 1.0; v.inputs["Randomness"].default_value = 1.0; L.new(mp.outputs["Vector"], v.inputs["Vector"])
    sep = N.new("ShaderNodeSeparateColor"); L.new(va.outputs["Color"], sep.inputs["Color"])
    R, G, B = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    # per-grain inset = gap + random extra  (bigger inset = smaller grain)  -> grain mask from distance to the cell border
    inset = math_(nt, "ADD", P["gap"], math_(nt, "MULTIPLY", math_(nt, "SUBTRACT", 1.0, R), P["inset_rand"]))
    d = math_(nt, "SUBTRACT", vb.outputs["Distance"], inset)
    mask = N.new("ShaderNodeMapRange"); mask.clamp = True
    L.new(d, mask.inputs["Value"]); mask.inputs["From Min"].default_value = 0.0; mask.inputs["From Max"].default_value = 0.025
    # tilt + dome height per grain (cell units, relative to the grain's own feature point)
    rel = N.new("ShaderNodeVectorMath"); rel.operation = "SUBTRACT"; L.new(mp.outputs["Vector"], rel.inputs[0]); L.new(va.outputs["Position"], rel.inputs[1])
    tx = math_(nt, "MULTIPLY", math_(nt, "SUBTRACT", G, 0.5), 2.0 * P["tilt"]); ty = math_(nt, "MULTIPLY", math_(nt, "SUBTRACT", B, 0.5), 2.0 * P["tilt"])
    cx = N.new("ShaderNodeCombineXYZ"); L.new(tx, cx.inputs[0]); L.new(ty, cx.inputs[1])
    dot = N.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; L.new(rel.outputs[0], dot.inputs[0]); L.new(cx.outputs[0], dot.inputs[1])
    r2 = N.new("ShaderNodeVectorMath"); r2.operation = "DOT_PRODUCT"; L.new(rel.outputs[0], r2.inputs[0]); L.new(rel.outputs[0], r2.inputs[1])
    hg = math_(nt, "SUBTRACT", dot.outputs["Value"], math_(nt, "MULTIPLY", r2.outputs["Value"], P["dome"]))
    # height: grains stand above the matrix; matrix is lowered by `depth`
    h = math_(nt, "ADD", math_(nt, "MULTIPLY", mask.outputs["Result"], math_(nt, "ADD", hg, P["depth"])), 0.0)
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 1.0; bump.inputs["Distance"].default_value = 0.00035
    L.new(h, bump.inputs["Height"])
    # colour: per-grain grey tone, matrix darker; colourless (R=G=B)
    tone = N.new("ShaderNodeMapRange"); tone.clamp = True; L.new(G, tone.inputs["Value"]); tone.inputs["To Min"].default_value = P["tone_lo"]; tone.inputs["To Max"].default_value = P["tone_hi"]
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; L.new(mask.outputs["Result"], mix.inputs[0])
    mix.inputs[6].default_value = (P["matrix"],) * 3 + (1,)
    cc = N.new("ShaderNodeCombineColor"); [L.new(tone.outputs["Result"], cc.inputs[i]) for i in range(3)]
    L.new(cc.outputs["Color"], mix.inputs[7]); L.new(mix.outputs[2], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 1.0
    for k in ("Specular IOR Level", "Specular"):
        if k in bsdf.inputs: bsdf.inputs[k].default_value = 0.0
    L.new(bump.outputs["Normal"], bsdf.inputs["Normal"]); L.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


# ---- true-size slab face (metres), camera, light
bpy.ops.mesh.primitive_plane_add(size=REAL_MM / 1000.0); pl = bpy.context.active_object; pl.name = f"SLAB_{REAL_MM:.0f}x{REAL_MM:.0f}"
if pl.name not in sc.objects: sc.collection.objects.link(pl)
cd = bpy.data.cameras.new("CAM_Top"); cd.type = "ORTHO"; cd.ortho_scale = REAL_MM / 1000.0; cam = bpy.data.objects.new("CAM_Top", cd); sc.collection.objects.link(cam)
cam.location = (0, 0, 1.0); sc.camera = cam
ld = bpy.data.lights.new("SUN", "SUN"); ld.energy = 2.0; ld.angle = math.radians(10); lo = bpy.data.objects.new("SUN", ld); sc.collection.objects.link(lo)
lo.rotation_euler = (math.radians(55), 0, math.radians(30))
w = bpy.data.worlds.get("W_AGG") or bpy.data.worlds.new("W_AGG"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (1, 1, 1, 1); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.5; sc.world = w
sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = False; sc.view_settings.view_transform = "Standard"; sc.render.filter_size = 1.0
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"; sc.render.image_settings.color_depth = "16"
mats = [make_material(P) for P in VARIATIONS]
pl.data.materials.clear(); pl.data.materials.append(mats[0])
RESULT = {"materials": [m.name for m in mats], "plane_m": tuple(round(x, 3) for x in pl.dimensions)}
