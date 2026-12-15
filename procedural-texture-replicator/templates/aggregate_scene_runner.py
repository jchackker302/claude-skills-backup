# Headless runner for the REAL-AGGREGATE scene (Geometry Nodes grains + SH_MistyWash).
#   blender -b <scene.blend> --python aggregate_scene_runner.py -- params.json outdir tile
# The .blend must contain: materials AGG_grain / AGG_matrix (each with WASH_grp, WASH_col,
# WASH_amt, "Color Ramp"), slab objects "Misty-F_600x600_*", camera CAM_Score_Crop.
# Params (all optional):
#   wash_<Group Input Name with spaces as _>  -> SH_MistyWash inputs on both materials
#   grain_wash_lo/hi, matrix_wash_lo/hi (hex), grain_wash_amt, matrix_wash_amt
#   grain_c0..grain_c3 (hex, grain tone ramp), matrix_c0/c1 (hex)
#   res, tile_ortho, samples, threads, score_slab ("C")
import bpy, sys, json, os

argv = sys.argv[sys.argv.index("--") + 1:]
P = json.load(open(argv[0])); OUT = argv[1]


def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


for mname, pre in (("AGG_grain", "grain"), ("AGG_matrix", "matrix")):
    N = bpy.data.materials[mname].node_tree.nodes
    grp = N["WASH_grp"]
    for inp in grp.inputs:
        k = "wash_" + inp.name.replace(" ", "_")
        if k in P and inp.name != "Grain Random":
            inp.default_value = P[k]
    el = N["WASH_col"].color_ramp.elements
    if f"{pre}_wash_lo" in P: el[0].color = lin(P[f"{pre}_wash_lo"])
    if f"{pre}_wash_hi" in P: el[1].color = lin(P[f"{pre}_wash_hi"])
    if f"{pre}_wash_amt" in P: N["WASH_amt"].inputs[1].default_value = P[f"{pre}_wash_amt"]
    ce = N["Color Ramp"].color_ramp.elements
    for i, e in enumerate(ce):
        if f"{pre}_c{i}" in P: e.color = lin(P[f"{pre}_c{i}"])

s = bpy.context.scene
keep = "Misty-F_600x600_" + P.get("score_slab", "C")
for o in bpy.data.objects:
    if o.name.startswith("Misty-F_600x600_") or o.name == "AGG_patch":
        o.hide_render = (o.name != keep)
s.camera = bpy.data.objects["CAM_Score_Crop"]
s.camera.data.ortho_scale = P.get("tile_ortho", 0.316)
s.render.resolution_x = s.render.resolution_y = int(P.get("res", 1000))
s.cycles.samples = int(P.get("samples", 32)); s.cycles.use_denoising = False
s.render.filter_size = 1.5
if P.get("threads"):
    s.render.threads_mode = 'FIXED'; s.render.threads = int(P["threads"])
s.render.image_settings.file_format = 'PNG'
s.render.filepath = os.path.join(OUT, "render_tile.png")
bpy.ops.render.render(write_still=True)
