# Ducon Misty-F 600x600x80 slab - 100% procedural material (no image textures).
# Reference: D:\DCIM\106MSDCF\05_Misty-F\JPG\DSC00047.JPG (shot 2026-10-09, open shade)
#
# How the real slab is built (read from the photo) and how this file copies it:
#   LAYER 1  exposed aggregate  - mid-grey concrete body full of ~1-1.5 mm sand grains,
#                                 light grains raised, dark pores sunk between them
#   LAYER 2  "mist" cement wash - lighter blue-grey film poured on top, flowing in
#                                 VERTICAL curtains; its edge breaks into grain-sized
#                                 dots instead of a clean line (the key Misty look)
#   RELIEF   real displacement  - grains up, pores down, wash slightly fills pores
#
# Run headless:
#   blender --background --python misty_f_material.py -- <params.json|none> <out_dir> <tile|pallet|hero>
import bpy, sys, json, os

P = {
    # LAYER 1 aggregate tones (sRGB hex, measured from the photo)
    "agg_dark": "#7C8285", "agg_mid": "#92989B", "agg_light": "#ABB1B3",
    # LAYER 2 wash tones
    "wash_dark": "#A3AAAD", "wash_light": "#BAC1C3",
    # pore colour (dark specks)
    "pore": "#6A7073", "pore_amount": 0.10,
    # macro curtain mask
    "curtain_scale": 1.3, "curtain_stretch": 5.0, "curtain_detail": 9.0, "curtain_rough": 0.66,
    "warp": 0.12, "coverage": 0.50, "edge_soft": 0.035, "edge_break": 0.22,
    "macro_tint": 0.35,       # how much large-scale noise shades each layer
    # micro grain
    "grain_scale": 650.0, "grain_soft_scale": 900.0, "grain_contrast": 1.0,
    "clump_scale": 160.0, "w_grain": 0.45, "w_soft": 0.3, "w_clump": 0.5, "gt_center": 0.45, "wash_t": 0.47, "grain_jitter": 0.9, "wash_grain": 1.0,
    # surface
    "rough": 0.92, "disp_mm": 0.6, "bump_strength": 0.25,
    "filter_width": 2.2, "samples": 64,
    "res": 1400, "tile_ortho": 0.56, "threads": 0, "save_blend": True,
}
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if argv and os.path.isfile(argv[0]):
    P.update(json.load(open(argv[0])))
OUT = argv[1] if len(argv) > 1 else os.path.dirname(os.path.abspath(__file__))
MODE = argv[2] if len(argv) > 2 else "tile"


def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def build_material():
    m = bpy.data.materials.new("Ducon_Misty-F_Slab")
    m.use_nodes = True
    try:
        m.displacement_method = 'BOTH'
    except Exception:
        m.cycles.displacement_method = 'BOTH'
    nt = m.node_tree; N = nt.nodes; L = nt.links
    N.clear()

    def n(t, x, y, **kw):
        k = N.new(t); k.location = (x, y)
        for a, v in kw.items():
            setattr(k, a, v)
        return k

    def math(op, a, b, x, y, clamp=False):
        k = n('ShaderNodeMath', x, y, operation=op); k.use_clamp = clamp
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                k.inputs[i].default_value = v
            else:
                L.new(v, k.inputs[i])
        return k.outputs[0]

    def ramp(src, stops, x, y, interp='LINEAR'):
        r = n('ShaderNodeValToRGB', x, y); cr = r.color_ramp; cr.interpolation = interp
        cr.elements[0].position, cr.elements[0].color = stops[0][0], lin(stops[0][1])
        cr.elements[1].position, cr.elements[1].color = stops[-1][0], lin(stops[-1][1])
        for pos, col in stops[1:-1]:
            cr.elements.new(pos).color = lin(col)
        L.new(src, r.inputs[0])
        return r.outputs['Color']

    def mix(a, b, fac, x, y):
        k = n('ShaderNodeMix', x, y); k.data_type = 'RGBA'; k.blend_type = 'MIX'
        for sock, v in (('Factor', fac), ('A', a), ('B', b)):
            if isinstance(v, (int, float)):
                k.inputs[sock].default_value = v
            else:
                L.new(v, k.inputs[sock])
        return k.outputs['Result']

    # ---------- coordinates: object space + per-slab random offset (A/B/C/D never copies)
    tc = n('ShaderNodeTexCoord', -2400, 0)
    oi = n('ShaderNodeObjectInfo', -2400, -250)
    off = n('ShaderNodeVectorMath', -2200, -250, operation='SCALE')
    L.new(oi.outputs['Random'], off.inputs[0]); off.inputs['Scale'].default_value = 37.0
    co = n('ShaderNodeVectorMath', -2050, 0, operation='ADD')
    L.new(tc.outputs['Object'], co.inputs[0]); L.new(off.outputs[0], co.inputs[1])
    C = co.outputs[0]

    # ---------- micro grain field (sand grains ~1-1.5 mm)
    vor = n('ShaderNodeTexVoronoi', -1800, -400, feature='F1')
    vor.inputs['Scale'].default_value = P['grain_scale']; vor.inputs['Randomness'].default_value = 1.0
    # jitter grain shapes so they are irregular sand grains, not round dots
    jn = n('ShaderNodeTexNoise', -2000, -400)
    jn.inputs['Scale'].default_value = P['grain_scale'] * 1.8; jn.inputs['Detail'].default_value = 1.0
    L.new(C, jn.inputs['Vector'])
    jv = n('ShaderNodeVectorMath', -1900, -500, operation='SCALE')
    L.new(jn.outputs['Color'], jv.inputs[0]); jv.inputs['Scale'].default_value = P['grain_jitter'] / P['grain_scale']
    ja = n('ShaderNodeVectorMath', -1850, -400, operation='ADD')
    L.new(C, ja.inputs[0]); L.new(jv.outputs[0], ja.inputs[1])
    L.new(ja.outputs[0], vor.inputs['Vector'])
    cell = n('ShaderNodeSeparateColor', -1600, -400); L.new(vor.outputs['Color'], cell.inputs[0])
    # dome: 1 at grain centre -> 0 at its edge (makes rounded grains, not flat flecks)
    dome = math('SUBTRACT', 1.0, math('MULTIPLY', vor.outputs['Distance'], 1.6, -1600, -600), -1400, -600)
    dome = math('MAXIMUM', dome, 0.0, -1250, -600)
    soft = n('ShaderNodeTexNoise', -1800, -800)
    soft.inputs['Scale'].default_value = P['grain_soft_scale']; soft.inputs['Detail'].default_value = 2.0
    L.new(C, soft.inputs['Vector'])
    # grain tone 0..1 = random per grain, shaped by dome, roughened by fine noise
    # mid-scale clumping (3-10 mm) seen between grains in the photo
    clump = n('ShaderNodeTexNoise', -1800, -1000)
    clump.inputs['Scale'].default_value = P['clump_scale']; clump.inputs['Detail'].default_value = 3.0
    L.new(C, clump.inputs['Vector'])
    sd = math('POWER', dome, 0.5, -1250, -700)
    gt = math('MULTIPLY', cell.outputs[0], sd, -1100, -450)
    gt = math('ADD', math('MULTIPLY', gt, P['w_grain'], -1000, -450),
              math('ADD', math('MULTIPLY', soft.outputs['Fac'], P['w_soft'], -1100, -800),
                   math('MULTIPLY', clump.outputs['Fac'], P['w_clump'], -1100, -1000), -950, -900), -850, -500)
    gt = math('MULTIPLY', math('SUBTRACT', gt, P['gt_center'], -750, -500), P['grain_contrast'], -650, -500)
    gt = math('ADD', gt, 0.5, -550, -500, clamp=True)
    # pores: grains with lowest random value become dark sunk pores
    pore = math('LESS_THAN', cell.outputs[0], P['pore_amount'], -1250, -250)
    pore = math('MULTIPLY', pore, dome, -1100, -250)

    # ---------- macro curtain mask (wash layer)
    warpn = n('ShaderNodeTexNoise', -1800, 500)
    warpn.inputs['Scale'].default_value = 2.5; warpn.inputs['Detail'].default_value = 3.0
    L.new(C, warpn.inputs['Vector'])
    wv = n('ShaderNodeVectorMath', -1600, 500, operation='SCALE')
    L.new(warpn.outputs['Color'], wv.inputs[0]); wv.inputs['Scale'].default_value = P['warp']
    wc = n('ShaderNodeVectorMath', -1450, 400, operation='ADD')
    L.new(C, wc.inputs[0]); L.new(wv.outputs[0], wc.inputs[1])
    mp = n('ShaderNodeMapping', -1300, 400)
    mp.inputs['Scale'].default_value = (P['curtain_stretch'], 1.0, 1.0)   # long in Y = vertical curtains
    L.new(wc.outputs[0], mp.inputs[0])
    cn = n('ShaderNodeTexNoise', -1100, 400)
    cn.inputs['Scale'].default_value = P['curtain_scale']
    cn.inputs['Detail'].default_value = P['curtain_detail']
    cn.inputs['Roughness'].default_value = P['curtain_rough']
    L.new(mp.outputs[0], cn.inputs['Vector'])
    # edge break-up: grain field pushes the threshold so the wash edge dissolves into dots
    eb = math('MULTIPLY', math('SUBTRACT', gt, 0.45, -900, 200), P['edge_break'], -750, 200)
    mraw = math('ADD', cn.outputs['Fac'], eb, -600, 350)
    mr = n('ShaderNodeMapRange', -450, 350)
    t = P['wash_t']
    mr.inputs['From Min'].default_value = t - P['edge_soft']
    mr.inputs['From Max'].default_value = t + P['edge_soft']
    L.new(mraw, mr.inputs['Value'])
    WASH = mr.outputs['Result']

    # large-scale tint inside each layer (wash thickness / aggregate density variation)
    big = n('ShaderNodeTexNoise', -1100, 800)
    big.inputs['Scale'].default_value = 3.0; big.inputs['Detail'].default_value = 4.0
    L.new(mp.outputs[0], big.inputs['Vector'])
    tint = math('MULTIPLY', math('SUBTRACT', big.outputs['Fac'], 0.5, -900, 800), P['macro_tint'], -750, 800)

    # ---------- colours
    agg_v = math('ADD', gt, tint, -600, -300, clamp=True)
    AGG = ramp(agg_v, [(0.15, P['agg_dark']), (0.45, P['agg_mid']), (0.85, P['agg_light'])], -350, -300)
    # wash keeps the grain underneath it: centred grain contrast + thickness tint
    wg = math('MULTIPLY', math('SUBTRACT', gt, 0.5, -700, 0), P['wash_grain'], -600, 0)
    wash_v = math('ADD', wg, math('ADD', tint, 0.5, -600, 100), -450, 0, clamp=True)
    WASHC = ramp(wash_v, [(0.1, P['wash_dark']), (0.9, P['wash_light'])], -300, 0)
    col = mix(AGG, WASHC, WASH, 0, 0)
    pm = n('ShaderNodeMix', 200, 0); pm.data_type = 'RGBA'
    L.new(pore, pm.inputs['Factor']); L.new(col, pm.inputs['A'])
    pm.inputs['B'].default_value = lin(P['pore'])
    col = pm.outputs['Result']
    bsdf = n('ShaderNodeBsdfPrincipled', 500, 0)
    bsdf.inputs['Roughness'].default_value = P['rough']
    bsdf.inputs['Specular IOR Level'].default_value = 0.25
    L.new(col, bsdf.inputs['Base Color'])
    out = n('ShaderNodeOutputMaterial', 800, 0)
    L.new(bsdf.outputs[0], out.inputs['Surface'])

    # ---------- relief: grains up, pores down, wash fills pores a little
    h = math('SUBTRACT', math('MULTIPLY', dome, 0.7, -300, -700), math('MULTIPLY', pore, 0.9, -300, -850), -150, -750)
    h = math('ADD', h, math('MULTIPLY', soft.outputs['Fac'], 0.3, -150, -900), 0, -800)
    h = math('ADD', h, math('MULTIPLY', WASH, 0.15, 0, -950), 150, -850)
    disp = n('ShaderNodeDisplacement', 500, -700)
    disp.inputs['Midlevel'].default_value = 0.5
    disp.inputs['Scale'].default_value = P['disp_mm'] / 1000.0
    L.new(h, disp.inputs['Height'])
    L.new(disp.outputs[0], out.inputs['Displacement'])
    return m


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    mat = build_material()
    s.render.engine = 'CYCLES'; s.cycles.samples = P['samples']; s.cycles.use_denoising = False
    s.render.filter_size = P['filter_width']          # mimic the photo's lens/JPEG softness
    try:
        s.cycles.feature_set = 'EXPERIMENTAL'
    except Exception:
        pass
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    w = bpy.data.worlds.new("OpenShade"); s.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = 1.0
    if MODE == "tile":
        spots, ortho = [(0, 0)], P['tile_ortho']
    else:
        spots, ortho = [(-0.3, 0.3), (0.3, 0.3), (-0.3, -0.3), (0.3, -0.3)], 1.25
    for i, (x, y) in enumerate(spots):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, -0.04))
        o = bpy.context.object; o.name = f"Misty-F_600x600_{'ABCD'[i]}"
        o.scale = (0.596, 0.596, 0.08); bpy.ops.object.transform_apply(scale=True)
        bev = o.modifiers.new("edge", 'BEVEL'); bev.width = 0.002; bev.segments = 2
        sub = o.modifiers.new("micro_relief", 'SUBSURF'); sub.subdivision_type = 'SIMPLE'
        sub.levels = 2; sub.render_levels = 2
        for target in (sub, o.cycles):
            for prop in ('use_adaptive_subdivision',):
                if hasattr(target, prop):
                    setattr(target, prop, True)
        if hasattr(sub, 'adaptive_pixel_size'):
            sub.adaptive_pixel_size = 1.0
        o.data.materials.append(mat)
    if hasattr(s.cycles, 'dicing_rate'):
        s.cycles.dicing_rate = 1.0
    cam = bpy.data.cameras.new("TopDown"); cam.type = 'ORTHO'; cam.ortho_scale = ortho
    c = bpy.data.objects.new("TopDown", cam); s.collection.objects.link(c)
    c.location = (0, 0, 1); s.camera = c
    s.render.resolution_x = s.render.resolution_y = int(P['res'])
    if P['threads']:
        s.render.threads_mode = 'FIXED'; s.render.threads = int(P['threads'])
    s.render.image_settings.file_format = 'PNG'
    s.render.filepath = os.path.join(OUT, f"render_{MODE}.png")
    bpy.ops.render.render(write_still=True)
    if P['save_blend']:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "Misty-F_procedural.blend"))


if __name__ == "__main__":
    main()
