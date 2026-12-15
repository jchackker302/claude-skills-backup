"""grain_shader.py - exec inside Blender. Asphalt-style procedural aggregate base (TheDucky3D recipe, adapted to Ducon slabs).

One material, no geometry: Voronoi DISTANCE_TO_EDGE = thin crevice between grains (flat, compressed, no overlap),
Voronoi F1 colour = one tone per grain, Noise = warp of the cell grid (irregular grains) + soft cloud, Bump = crevice relief.
Real scale: object coordinates are metres, cell_mm = mean grain pitch.

Use:  ns = {}; exec(open(this).read(), ns); ns["apply"](obj, P); ns["render_crop"](scene, path, size_m=0.04, px=1024)
"""
import bpy, json


def build(P):
    nm = "MAT_GrainBase_" + P["name"]
    if nm in bpy.data.materials: bpy.data.materials.remove(bpy.data.materials[nm])
    m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links

    def mth(op, a, b=None):
        n = N.new("ShaderNodeMath"); n.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L.new(v, n.inputs[i])
        return n.outputs[0]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
    s = 1000.0 / P["cell_mm"]; mp.inputs["Scale"].default_value = (s, s, s)
    mp.inputs["Location"].default_value = (P["seed"] * 13.7, P["seed"] * 5.3, P["seed"] * 2.1)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = P.get("warp_scale", 1.6); nz.inputs["Detail"].default_value = 2.0
    L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    nzc = N.new("ShaderNodeVectorMath"); nzc.operation = "SUBTRACT"; L.new(nz.outputs["Color"], nzc.inputs[0]); nzc.inputs[1].default_value = (0.5, 0.5, 0.5)
    sc_ = N.new("ShaderNodeVectorMath"); sc_.operation = "SCALE"; L.new(nzc.outputs[0], sc_.inputs[0]); sc_.inputs["Scale"].default_value = P["warp"]
    vec = N.new("ShaderNodeVectorMath"); vec.operation = "ADD"; L.new(mp.outputs["Vector"], vec.inputs[0]); L.new(sc_.outputs[0], vec.inputs[1])
    ve = N.new("ShaderNodeTexVoronoi"); ve.feature = "DISTANCE_TO_EDGE"; vc = N.new("ShaderNodeTexVoronoi"); vc.feature = "F1"
    for v in (ve, vc):
        v.voronoi_dimensions = "3D"; v.inputs["Scale"].default_value = 1.0; v.inputs["Randomness"].default_value = 1.0; L.new(vec.outputs[0], v.inputs["Vector"])
    mk = N.new("ShaderNodeMapRange"); mk.clamp = True; L.new(ve.outputs["Distance"], mk.inputs["Value"])
    mk.inputs["From Min"].default_value = P["gap"] * 0.5; mk.inputs["From Max"].default_value = P["gap"] * 0.5 + P["edge_soft"]
    sp = N.new("ShaderNodeSeparateColor"); L.new(vc.outputs["Color"], sp.inputs["Color"])
    tn = N.new("ShaderNodeMapRange"); tn.clamp = True; L.new(sp.outputs[0], tn.inputs["Value"])
    tn.inputs["To Min"].default_value = P["tone_lo"]; tn.inputs["To Max"].default_value = P["tone_hi"]
    cl = N.new("ShaderNodeTexNoise"); cl.inputs["Scale"].default_value = P["cloud_scale"]; cl.inputs["Detail"].default_value = 3.0; L.new(tc.outputs["Object"], cl.inputs["Vector"])
    tone = mth("ADD", tn.outputs["Result"], mth("MULTIPLY", mth("SUBTRACT", cl.outputs["Fac"], 0.5), P["cloud_amt"]))
    # broken crevices: the dark gap line only shows where a noise says so (real grains touch in many places)
    bn = N.new("ShaderNodeTexNoise"); bn.inputs["Scale"].default_value = P.get("break_scale", 2.5); bn.inputs["Detail"].default_value = 4.0
    L.new(vec.outputs[0], bn.inputs["Vector"])
    br = N.new("ShaderNodeMapRange"); br.clamp = True; L.new(bn.outputs["Fac"], br.inputs["Value"])
    br.inputs["From Min"].default_value = P.get("break_lo", 0.42); br.inputs["From Max"].default_value = P.get("break_hi", 0.62)
    fac = mth("SUBTRACT", 1.0, mth("MULTIPLY", mth("SUBTRACT", 1.0, mk.outputs["Result"]), br.outputs["Result"]))
    col = N.new("ShaderNodeMix"); col.data_type = "FLOAT"; L.new(fac, col.inputs[0])
    col.inputs[2].default_value = P["crevice"]; L.new(tone, col.inputs[3])
    cc = N.new("ShaderNodeCombineColor"); [L.new(col.outputs[0], cc.inputs[i]) for i in range(3)]
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = P["bump"]; bump.inputs["Distance"].default_value = P.get("bump_dist", 0.0002)
    # relief: rounded grain shoulder, wider than the (thin) dark crevice -> lit/shaded edges like the real surface
    hk = N.new("ShaderNodeMapRange"); hk.clamp = True; L.new(ve.outputs["Distance"], hk.inputs["Value"])
    hk.inputs["From Min"].default_value = P["gap"] * 0.5; hk.inputs["From Max"].default_value = P["gap"] * 0.5 + P.get("height_soft", P["edge_soft"])
    hs = N.new("ShaderNodeMath"); hs.operation = "POWER"; L.new(hk.outputs["Result"], hs.inputs[0]); hs.inputs[1].default_value = 0.6
    # dome: every grain bulges (highest at its centre), like the pebbles in the asphalt recipe; dome=0 -> flat top
    dn = N.new("ShaderNodeMapRange"); dn.clamp = True; L.new(vc.outputs["Distance"], dn.inputs["Value"])
    dn.inputs["From Min"].default_value = 0.0; dn.inputs["From Max"].default_value = P.get("dome_r", 0.75)
    dn.inputs["To Min"].default_value = 1.0; dn.inputs["To Max"].default_value = 0.0
    dsq = mth("POWER", dn.outputs["Result"], 0.5)                       # rounded cap
    dome = mth("ADD", mth("MULTIPLY", dsq, P.get("dome", 0.0)), 1.0 - P.get("dome", 0.0))
    L.new(mth("MULTIPLY", hs.outputs[0], dome), bump.inputs["Height"])
    b = N.new("ShaderNodeBsdfPrincipled"); out = N.new("ShaderNodeOutputMaterial")
    L.new(cc.outputs["Color"], b.inputs["Base Color"]); L.new(bump.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 1.0
    for k in ("Specular IOR Level", "Specular"):
        if k in b.inputs: b.inputs[k].default_value = 0.0
    L.new(b.outputs["BSDF"], out.inputs["Surface"])
    m["params"] = json.dumps(P)
    return m


def build_tutorial(P):
    """EXACT TheDucky3D 'procedural asphalt' structure (YouTube short 6ViYbD3Tvyo), at real slab scale:
       Noise(Scale, Detail 12, Rough 0.8) -> ColorRamp(Linear) -> Mix(dark, light) -> Base Color   (cloudy tone)
       Voronoi(DISTANCE_TO_EDGE) -> ColorRamp(B-Spline) -> Bump -> Normal                          (every grain bulges)
       Grains exist ONLY in the bump (no painted crevice lines). Matte."""
    nm = "MAT_Tutorial_" + P["name"]
    if nm in bpy.data.materials: bpy.data.materials.remove(bpy.data.materials[nm])
    m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
    mp.inputs["Location"].default_value = (P["seed"] * 1.37, P["seed"] * 0.53, P["seed"] * 0.21)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    # (1) colour: noise cloud
    nz = N.new("ShaderNodeTexNoise"); nz.noise_dimensions = "3D"
    nz.inputs["Scale"].default_value = P["noise_scale"]; nz.inputs["Detail"].default_value = 12.0
    nz.inputs["Roughness"].default_value = 0.8; nz.inputs["Distortion"].default_value = 0.0
    L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.interpolation = "LINEAR"
    cr.color_ramp.elements[0].position = P["ramp_lo"]; cr.color_ramp.elements[1].position = P["ramp_hi"]
    L.new(nz.outputs["Fac"], cr.inputs["Fac"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"
    L.new(cr.outputs["Color"], mx.inputs[0])
    mx.inputs[6].default_value = (P["dark"],) * 3 + (1,); mx.inputs[7].default_value = (P["light"],) * 3 + (1,)
    # (2) grains: voronoi distance-to-edge -> b-spline ramp -> bump
    vs = N.new("ShaderNodeVectorMath"); vs.operation = "SCALE"; vs.inputs["Scale"].default_value = 1000.0 / P["cell_mm"]
    L.new(mp.outputs["Vector"], vs.inputs[0])
    vo = N.new("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "3D"; vo.feature = "DISTANCE_TO_EDGE"
    vo.inputs["Scale"].default_value = 1.0; vo.inputs["Randomness"].default_value = 1.0
    L.new(vs.outputs[0], vo.inputs["Vector"])
    vr = N.new("ShaderNodeValToRGB"); vr.color_ramp.interpolation = "B_SPLINE"
    vr.color_ramp.elements[0].position = 0.0; vr.color_ramp.elements[1].position = P["bulge_w"]
    L.new(vo.outputs["Distance"], vr.inputs["Fac"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = P["bump"]; bp.inputs["Distance"].default_value = P["bump_dist"]
    height = vr.outputs["Color"]
    if P.get("dome", 0) > 0:          # rounded pebble: dome from the grain centre x the clean tutorial edge
        vf = N.new("ShaderNodeTexVoronoi"); vf.voronoi_dimensions = "3D"; vf.feature = "F1"
        vf.inputs["Scale"].default_value = 1.0; vf.inputs["Randomness"].default_value = 1.0; L.new(vs.outputs[0], vf.inputs["Vector"])
        dr = N.new("ShaderNodeMapRange"); dr.clamp = True; L.new(vf.outputs["Distance"], dr.inputs["Value"])
        dr.inputs["From Max"].default_value = P.get("dome_r", 0.8); dr.inputs["To Min"].default_value = 1.0; dr.inputs["To Max"].default_value = 0.0
        sq = N.new("ShaderNodeMath"); sq.operation = "POWER"; L.new(dr.outputs["Result"], sq.inputs[0]); sq.inputs[1].default_value = 0.5
        bl = N.new("ShaderNodeMath"); bl.operation = "MULTIPLY_ADD"; L.new(sq.outputs[0], bl.inputs[0]); bl.inputs[1].default_value = P["dome"]; bl.inputs[2].default_value = 1.0 - P["dome"]
        sep = N.new("ShaderNodeSeparateColor"); L.new(vr.outputs["Color"], sep.inputs["Color"])
        mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; L.new(sep.outputs[0], mu.inputs[0]); L.new(bl.outputs[0], mu.inputs[1])
        height = sq.outputs[0] if P.get("pure_dome") else mu.outputs[0]
    L.new(height, bp.inputs["Height"])
    b = N.new("ShaderNodeBsdfPrincipled"); out = N.new("ShaderNodeOutputMaterial")
    L.new(mx.outputs[2], b.inputs["Base Color"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 1.0
    for k in ("Specular IOR Level", "Specular"):
        if k in b.inputs: b.inputs[k].default_value = 0.0
    L.new(b.outputs["BSDF"], out.inputs["Surface"])
    m["params"] = json.dumps(P)
    return m


def organize(mat):
    """Clean, readable node tree: delete nodes that do not reach the Material Output, put every node in a column by its
    distance from the output (left = inputs, right = output), give clear labels and wrap the groups in coloured frames."""
    nt = mat.node_tree; N, L = nt.nodes, nt.links
    for n in [n for n in N if n.type == "FRAME"]: N.remove(n)
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL")
    # keep only nodes that feed the output
    keep, stack = {out.name}, [out]
    while stack:
        n = stack.pop()
        for s in n.inputs:
            for lk in s.links:
                if lk.from_node.name not in keep: keep.add(lk.from_node.name); stack.append(lk.from_node)
    for n in [n for n in N if n.name not in keep]: N.remove(n)
    # column = longest path to the output
    col = {out.name: 0}; changed = True
    while changed:
        changed = False
        for lk in L:
            c = col.get(lk.to_node.name)
            if c is not None and col.get(lk.from_node.name, -1) < c + 1:
                col[lk.from_node.name] = c + 1; changed = True
    # role of each node -> row band + frame
    def role(n):
        t = n.bl_idname
        if t in ("ShaderNodeTexCoord", "ShaderNodeMapping"): return "COORD"
        if t in ("ShaderNodeOutputMaterial", "ShaderNodeBsdfPrincipled", "ShaderNodeBump"): return "SHADER"
        # follow downstream: does it end in Base Color or in Bump?
        seen, st = set(), [n]
        while st:
            x = st.pop()
            for s in x.outputs:
                for lk in s.links:
                    if lk.to_node.bl_idname == "ShaderNodeBump": return "GRAIN"
                    if lk.to_node.bl_idname == "ShaderNodeBsdfPrincipled" and lk.to_socket.name == "Base Color": return "COLOUR"
                    if lk.to_node.name not in seen: seen.add(lk.to_node.name); st.append(lk.to_node)
        return "GRAIN"
    LABEL = {"ShaderNodeTexNoise": "Noise - tone cloud", "ShaderNodeMix": "Mix - dark / light", "ShaderNodeTexCoord": "Texture Coordinate (Object = real metres)",
             "ShaderNodeMapping": "Mapping - seed offset", "ShaderNodeBump": "Bump - grain relief", "ShaderNodeBsdfPrincipled": "Principled - matte"}
    for n in N:
        if n.bl_idname == "ShaderNodeTexVoronoi": n.label = "Voronoi F1 - grain centre" if n.feature == "F1" else "Voronoi edge - grain border"
        elif n.bl_idname == "ShaderNodeVectorMath" and n.operation == "SCALE": n.label = "Grain size (1 / cell)"
        elif n.bl_idname == "ShaderNodeValToRGB": n.label = "Ramp - cloud contrast" if role(n) == "COLOUR" else "Ramp - grain profile"
        elif n.bl_idname == "ShaderNodeMapRange": n.label = "Dome radius"
        elif n.bl_idname == "ShaderNodeMath" and n.operation == "POWER": n.label = "Dome roundness"
        elif n.bl_idname in LABEL: n.label = LABEL[n.bl_idname]
    BASE_Y = {"COLOUR": 650.0, "COORD": 0.0, "SHADER": 0.0, "GRAIN": -650.0}    # tone row on top, grains row below
    maxc = max(col.values()); rows = {}
    roles = {n.name: role(n) for n in N}
    gmax = max(c for nm, c in col.items() if roles.get(nm) in ("COLOUR", "GRAIN"))
    for n in N:
        r = roles[n.name]; c = col.get(n.name, 0)
        if r == "COORD": x = 0.0                                   # inputs: far left
        elif r == "SHADER": x = (gmax + 1 + (2 - min(c, 2))) * 280.0  # shader block: far right
        else: x = (gmax - c + 1) * 280.0
        key = (round(x), r); i = rows.get(key, 0); rows[key] = i + 1
        n.location = (x, BASE_Y[r] - i * 260.0)
        n["role"] = r
    FR = {"COORD": ("1  COORDINATES (real scale)", (0.25, 0.25, 0.25)), "COLOUR": ("2  TONE  (Noise cloud -> Ramp -> Mix)", (0.20, 0.30, 0.45)),
          "GRAIN": ("3  GRAINS  (Voronoi dome -> Bump)", (0.42, 0.30, 0.18)), "SHADER": ("4  SHADER (matte)", (0.18, 0.36, 0.22))}
    for r, (label, colr) in FR.items():
        f = N.new("NodeFrame"); f.label = label; f.use_custom_color = True; f.color = colr; f.label_size = 20
        for n in N:
            if n.get("role") == r: n.parent = f
    return mat


def apply_tutorial(obj, P):
    m = build_tutorial(P); organize(m); obj.data.materials.clear(); obj.data.materials.append(m); return m


def apply(obj, P):
    m = build(P); obj.data.materials.clear(); obj.data.materials.append(m); return m


def render_crop(sc, path, size_m=0.04, px=1024, samples=32):
    c = sc.camera; old = c.data.ortho_scale
    c.data.ortho_scale = size_m; sc.render.resolution_x = sc.render.resolution_y = px; sc.cycles.samples = samples
    sc.render.filepath = path; bpy.ops.render.render(write_still=True); c.data.ortho_scale = old
