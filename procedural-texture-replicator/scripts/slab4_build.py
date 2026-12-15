"""slab4_build.py - 4-LAYER Ducon slab texture from one 2x2 top-down photo.

  LAYER 1  base aggregate   clean colourless 4K shoot base (F- or R-finish, mould A-D)
  LAYER 2  color            body colour of the slab
  LAYER 3  soft wash        blurry vertical-streak haze  (own colour + amount)
  LAYER 4  normal wash      sharp wash, edge broken grain by grain (own colour)

Run inside Blender (headless):
  blender -b --factory-startup --python slab4_build.py -- <work_dir> <product> <finish F|R>
Needs in <work_dir>: {A..D}_wash.png, {A..D}_soft.png, colors.json  (written by slab4_pipeline.py)
Writes <work_dir>/<product>_4layer.blend and bakes TEXTURES_4K/<product>_slab-{k}_albedo_4K.png
"""
import bpy, sys, json, os

argv = sys.argv[sys.argv.index("--") + 1:]
WD, PROD, FIN = argv[0], argv[1], argv[2]
BAKE_ONLY = os.environ.get("SLABS", "ABCD")
LIB = r"C:\Users\MARKETING.USB\Documents\VAULT 01\03 Reference Library\Ducon Aggregate Base"
BASES = {"F": {"A": "F-finish/AGGBASE_F_mould-A_clean_from-IrisF-S60-025.png", "B": "F-finish/AGGBASE_F_mould-B_clean_from-IrisF-S60-026.png",
               "C": "F-finish/AGGBASE_F_mould-C_clean_from-IrisF-S60-027.png", "D": "F-finish/AGGBASE_F_mould-D_clean_from-IrisF-S60-028.png"},
         "R": {"A": "R-finish/AGGBASE_R_mould-A_clean_from-MonsoonR-S60-093.png", "B": "R-finish/AGGBASE_R_mould-B_clean_from-MonsoonR-S60-094.png",
               "C": "R-finish/AGGBASE_R_mould-C_clean_from-MonsoonR-S60-095.png", "D": "R-finish/AGGBASE_R_mould-D_clean_from-MonsoonR-S60-096.png"}}
COL = json.load(open(os.path.join(WD, "colors.json")))   # {"A": {"color":..,"soft":..,"wash":..,"soft_amt":..}, ...}
SIZE = 0.596


def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def img(path):
    im = bpy.data.images.load(path, check_existing=True); im.colorspace_settings.name = 'Non-Color'; return im


def layer_group():
    g = bpy.data.node_groups.get("DUCON_Slab4Layer")
    if g: return g
    g = bpy.data.node_groups.new("DUCON_Slab4Layer", 'ShaderNodeTree')
    io = g.interface
    for nm, t, v in (("1 Base Aggregate", 'NodeSocketFloat', 0.57), ("Base Mean", 'NodeSocketFloat', 0.57), ("Grain Contrast", 'NodeSocketFloat', 1.45),
                     ("2 Color", 'NodeSocketColor', (0.3, 0.32, 0.33, 1)),
                     ("3 Soft Wash Map", 'NodeSocketFloat', 0.0), ("3 Soft Wash Color", 'NodeSocketColor', (0.4, 0.42, 0.43, 1)), ("3 Soft Wash Amount", 'NodeSocketFloat', 0.6),
                     ("4 Wash Map", 'NodeSocketFloat', 0.0), ("4 Wash Color", 'NodeSocketColor', (0.45, 0.48, 0.49, 1)),
                     ("4 Edge Break", 'NodeSocketFloat', 2.5), ("4 Sharpness", 'NodeSocketFloat', 0.08)):
        s = io.new_socket(nm, in_out='INPUT', socket_type=t); s.default_value = v
    io.new_socket("Albedo", in_out='OUTPUT', socket_type='NodeSocketColor')
    io.new_socket("Height", in_out='OUTPUT', socket_type='NodeSocketFloat')
    N, L = g.nodes, g.links
    gi = N.new('NodeGroupInput'); gi.location = (-900, 0); go = N.new('NodeGroupOutput'); go.location = (900, 0)

    def m(op, a, b, x, y, clamp=False):
        k = N.new('ShaderNodeMath'); k.operation = op; k.location = (x, y); k.use_clamp = clamp
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): k.inputs[i].default_value = v
            else: L.new(v, k.inputs[i])
        return k.outputs[0]

    def mix(fac, a, b, x, y, blend='MIX'):
        k = N.new('ShaderNodeMix'); k.data_type = 'RGBA'; k.blend_type = blend; k.location = (x, y)
        L.new(fac, k.inputs['Factor']) if not isinstance(fac, (int, float)) else setattr(k.inputs['Factor'], 'default_value', fac)
        L.new(a, k.inputs['A']); L.new(b, k.inputs['B']); return k.outputs['Result']

    base = gi.outputs["1 Base Aggregate"]
    dd = m('SUBTRACT', base, gi.outputs["Base Mean"], -700, -200)                 # grain detail around 0
    # layer 3: soft wash = soft map x amount
    sf = m('MULTIPLY', gi.outputs["3 Soft Wash Map"], gi.outputs["3 Soft Wash Amount"], -500, 200, clamp=True)
    c23 = mix(sf, gi.outputs["2 Color"], gi.outputs["3 Soft Wash Color"], -300, 200)
    # layer 4: sharp wash, edge broken by the base grains
    eb = m('MULTIPLY', dd, gi.outputs["4 Edge Break"], -500, -200)
    wv = m('ADD', gi.outputs["4 Wash Map"], eb, -350, -200)
    lo = m('SUBTRACT', 0.5, gi.outputs["4 Sharpness"], -350, -350); hi = m('ADD', 0.5, gi.outputs["4 Sharpness"], -350, -450)
    mr = N.new('ShaderNodeMapRange'); mr.location = (-150, -250)
    L.new(wv, mr.inputs['Value']); L.new(lo, mr.inputs['From Min']); L.new(hi, mr.inputs['From Max'])
    c4 = mix(mr.outputs['Result'], c23, gi.outputs["4 Wash Color"], 50, 100)
    # layer 1 on top: real grains + their shadows modulate everything
    gm = m('MULTIPLY', dd, gi.outputs["Grain Contrast"], -150, -600)
    gm = m('DIVIDE', gm, gi.outputs["Base Mean"], 0, -600); gm = m('ADD', gm, 1.0, 150, -600)
    cv = N.new('ShaderNodeCombineXYZ'); cv.location = (300, -600)
    for i in range(3): L.new(gm, cv.inputs[i])
    out = mix(1.0, c4, cv.outputs[0], 450, 50, 'MULTIPLY')
    L.new(out, go.inputs["Albedo"]); L.new(base, go.inputs["Height"])
    return g


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; g = layer_group()
    w = bpy.data.worlds.new("Shade"); s.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    for i, (k, (x, y)) in enumerate({"A": (-0.3, 0.3), "B": (0.3, 0.3), "C": (-0.3, -0.3), "D": (0.3, -0.3)}.items()):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, -0.04)); o = bpy.context.object
        o.name = f"{PROD}_600x600_{k}"; o.scale = (SIZE, SIZE, 0.08); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        b = o.modifiers.new("edge", 'BEVEL'); b.width = 0.002; b.segments = 2
        mat = bpy.data.materials.new(f"{PROD}_{k}"); mat.use_nodes = True; N, L = mat.node_tree.nodes, mat.node_tree.links; N.clear()
        out = N.new('ShaderNodeOutputMaterial'); out.location = (900, 0)
        bs = N.new('ShaderNodeBsdfPrincipled'); bs.location = (600, 0)
        bs.inputs['Roughness'].default_value = 1.0; bs.inputs['Specular IOR Level'].default_value = 0.0    # never shiny
        L.new(bs.outputs[0], out.inputs[0])
        tc = N.new('ShaderNodeTexCoord'); tc.location = (-900, 0)
        sc = N.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; sc.inputs['Scale'].default_value = 1 / SIZE; sc.location = (-750, 0)
        ad = N.new('ShaderNodeVectorMath'); ad.operation = 'ADD'; ad.inputs[1].default_value = (0.5, 0.5, 0); ad.location = (-600, 0)
        L.new(tc.outputs['Object'], sc.inputs[0]); L.new(sc.outputs[0], ad.inputs[0])

        def tex(name, path, y, ext):
            t = N.new('ShaderNodeTexImage'); t.name = name; t.image = img(path); t.extension = ext; t.interpolation = 'Cubic'
            t.location = (-400, y); L.new(ad.outputs[0], t.inputs[0]); return t
        tb = tex("L1_base", os.path.join(LIB, BASES[FIN][k]), 300, 'REPEAT')
        ts = tex("L3_soft", os.path.join(WD, f"{k}_soft.png"), 0, 'EXTEND')
        tw = tex("L4_wash", os.path.join(WD, f"{k}_wash.png"), -300, 'EXTEND')
        gn = N.new('ShaderNodeGroup'); gn.node_tree = g; gn.name = "LAYERS"; gn.location = (200, 0)
        L.new(tb.outputs['Color'], gn.inputs["1 Base Aggregate"]); L.new(ts.outputs['Color'], gn.inputs["3 Soft Wash Map"])
        L.new(tw.outputs['Color'], gn.inputs["4 Wash Map"]); L.new(gn.outputs["Albedo"], bs.inputs['Base Color'])
        bp = N.new('ShaderNodeBump'); bp.location = (400, -300); bp.inputs['Strength'].default_value = 0.25; bp.inputs['Distance'].default_value = 0.0003   # weak: the REAL photo grains carry the aggregate (G-TX6)
        L.new(gn.outputs["Height"], bp.inputs['Height']); L.new(bp.outputs[0], bs.inputs['Normal'])
        o.data.materials.append(mat)
    cam = bpy.data.cameras.new("TopDown"); cam.type = 'ORTHO'; cam.ortho_scale = 1.25
    c = bpy.data.objects.new("TopDown", cam); s.collection.objects.link(c); c.location = (0, 0, 1.5); s.camera = c


def apply_colors():
    for k in "ABCD":
        N = bpy.data.materials[f"{PROD}_{k}"].node_tree.nodes; gn = N["LAYERS"]; C = COL[k]
        gn.inputs["2 Color"].default_value = lin(C["color"]); gn.inputs["3 Soft Wash Color"].default_value = lin(C["soft"])
        gn.inputs["4 Wash Color"].default_value = lin(C["wash"]); gn.inputs["3 Soft Wash Amount"].default_value = C.get("soft_amt", 0.6)
        PR = COL.get("params", {})   # look controls: watercolor (soft) <-> harsh
        gn.inputs["4 Sharpness"].default_value = PR.get("sharpness", 0.08); gn.inputs["4 Edge Break"].default_value = PR.get("edge_break", 2.5)
        gn.inputs["Grain Contrast"].default_value = PR.get("grain", 1.45)
        # base mean of this mould
        im = N["L1_base"].image; import numpy as np
        px = np.empty(len(im.pixels), dtype=np.float32); im.pixels.foreach_get(px); gn.inputs["Base Mean"].default_value = float(px[0::4].mean())


def bake():
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 4; s.cycles.use_denoising = False
    s.render.bake.use_pass_direct = False; s.render.bake.use_pass_indirect = False; s.render.bake.margin = 0
    s.render.image_settings.color_depth = '16'
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'   # save albedo as plain sRGB
    od = os.path.join(WD, "TEXTURES_4K"); os.makedirs(od, exist_ok=True)
    for k in BAKE_ONLY:
        o = bpy.data.objects[f"{PROD}_600x600_{k}"]; me = o.data; N = o.active_material.node_tree.nodes
        uv = me.uv_layers.get("TOP") or me.uv_layers.new(name="TOP"); me.uv_layers.active = uv; uv.active_render = True   # bake uses the RENDER uv
        for poly in me.polygons:
            for li in poly.loop_indices:
                v = me.vertices[me.loops[li].vertex_index].co
                uv.data[li].uv = ((v.x / SIZE) + 0.5, (v.y / SIZE) + 0.5) if poly.normal.z > 0.9 else (0.0, 0.0)
        RES = int(os.environ.get("BAKE_RES", "4096"))   # 1024 while calibrating, 4096 for delivery
        im = bpy.data.images.new(f"bk_{k}", RES, RES, float_buffer=True)
        t = N.new('ShaderNodeTexImage'); t.image = im; N.active = t
        for ob in bpy.data.objects: ob.select_set(False)
        o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, use_clear=True)
        im.save_render(os.path.join(od, f"{PROD}_slab-{k}_albedo_4K.png"), scene=s); N.remove(t); print("baked", k)


blend = os.path.join(WD, f"{PROD}_4layer.blend")
if os.path.exists(blend):
    bpy.ops.wm.open_mainfile(filepath=blend)
else:
    build()
apply_colors()
bake()
bpy.ops.wm.save_as_mainfile(filepath=blend)
