"""wash_on_locked_base.py - run in BACKGROUND Blender:
   blender -b <project.blend> --python wash_on_locked_base.py -- <out_dir> <photo.png> <name>

Makes a COPY of the locked grain material ("Material.002" / "LOCKED_GrainBase") and adds, on top of it only:
   COLOUR layer : body colour -> wash colour, driven by a wash mask
   WASH mask    : big cloud noise (patches) + fine noise (mottle) + a little of the locked grain signal (so the wash edge is broken grain by grain)
The locked nodes (Voronoi, Noise, Mix, Ramps, Bump, light) are NOT modified. Colour is calibrated against the photo
(body = darkest 20 % of the 6 px blurred photo, wash = lightest 20 %), then the render is compared 1:1.
"""
import bpy, sys, os, json, numpy as np, math

out_dir, photo, name = sys.argv[sys.argv.index("--") + 1:][:3]
PARAMS = dict(big_scale=3.2, big_detail=7.0, big_rough=0.62, big_dist=0.35, mid_scale=13.0, mid_w=0.25, fine_scale=70.0, fine_detail=4.0, fine_w=0.14,
              grain_w=0.24, soft_w=0.30, thr_lo=0.43, thr_hi=0.57, gain=3.0, aniso=(1.0, 1.9, 1.0), cover_target=0.50)
if os.environ.get("WASH_PARAMS"): PARAMS.update(json.loads(os.environ["WASH_PARAMS"]))


def lin(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


sc = bpy.data.scenes["AGG_PROC"]; bpy.context.window.scene = sc
slab = bpy.data.objects["SLAB_596x596"]
src = bpy.data.materials.get("LOCKED_GrainBase") or bpy.data.materials["Material.002"]
mat = src.copy(); mat.name = "WASH_" + name; nt = mat.node_tree; N, L = nt.nodes, nt.links
rampB = [n for n in N if n.bl_idname == "ShaderNodeValToRGB" and len(n.color_ramp.elements) == 3][0]
mixn = [n for n in N if n.bl_idname == "ShaderNodeMix"][0]
mapn = [n for n in N if n.bl_idname == "ShaderNodeMapping"][0]
bsdf = [n for n in N if n.bl_idname == "ShaderNodeBsdfPrincipled"][0]
mix_res = [s for s in mixn.outputs if s.identifier == "Result_Color"][0]
LOCKED_NODES = {n.name for n in N}                          # the nodes copied from the locked material
for l in list(bsdf.inputs["Base Color"].links): L.remove(l)

def nz(scale, detail, rough, dist, off, aniso=(1, 1, 1)):
    n = N.new("ShaderNodeTexNoise"); n.noise_dimensions = "3D"; n.noise_type = "FBM"; n.normalize = True
    n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; n.inputs["Roughness"].default_value = rough
    n.inputs["Distortion"].default_value = dist
    st = N.new("ShaderNodeVectorMath"); st.operation = "MULTIPLY"; st.inputs[1].default_value = aniso; L.new(mapn.outputs["Vector"], st.inputs[0])
    ad = N.new("ShaderNodeVectorMath"); ad.operation = "ADD"; ad.inputs[1].default_value = off; L.new(st.outputs[0], ad.inputs[0]); L.new(ad.outputs[0], n.inputs["Vector"])
    return n
big = nz(PARAMS["big_scale"], PARAMS["big_detail"], PARAMS["big_rough"], PARAMS["big_dist"], (11.3, 4.7, 2.2), tuple(PARAMS["aniso"])); big.label = "WASH big bands"
mid = nz(PARAMS["mid_scale"], 6.0, 0.6, 0.2, (7.7, 1.9, 9.1), tuple(PARAMS["aniso"])); mid.label = "WASH mid patches"
fine = nz(PARAMS["fine_scale"], PARAMS["fine_detail"], 0.55, 0.0, (3.1, 8.8, 5.5)); fine.label = "WASH fine mottle"
sepg = N.new("ShaderNodeSeparateColor"); L.new(mix_res, sepg.inputs["Color"]); sepg.label = "locked grain signal"
MAPS = os.environ.get("MAPS_DIR", "")
def imgnode(path, label):
    im = bpy.data.images.load(path, check_existing=False); im.colorspace_settings.name = "Non-Color"
    t = N.new("ShaderNodeTexImage"); t.image = im; t.label = label; t.interpolation = "Cubic"; t.extension = "EXTEND"
    L.new(uvn.outputs["UV"], t.inputs["Vector"]); return t
uvn = [n for n in N if n.bl_idname == "ShaderNodeTexCoord"][0]
def m(op, a, b):
    n = N.new("ShaderNodeMath"); n.operation = op
    for i, v in enumerate((a, b)):
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L.new(v, n.inputs[i])
    return n.outputs[0]
f_w = PARAMS["fine_w"]; g_w = PARAMS["grain_w"]; mi_w = PARAMS["mid_w"]
if MAPS:     # WASH FROM THE PHOTO: the real slab's own wash map (layout) + soft haze map, edge broken by the locked grain signal
    wmap = imgnode(os.path.join(MAPS, name.rsplit("_v", 1)[0] + "_wash.png"), "PHOTO wash map")
    smap = imgnode(os.path.join(MAPS, name.rsplit("_v", 1)[0] + "_soft.png"), "PHOTO soft haze map")
    s_w = PARAMS["soft_w"]
    s = m("ADD", m("ADD", m("MULTIPLY", wmap.outputs["Color"], 1.0 - s_w - g_w), m("MULTIPLY", smap.outputs["Color"], s_w)), m("MULTIPLY", sepg.outputs[0], g_w))
else:
    s = m("ADD", m("ADD", m("MULTIPLY", big.outputs["Fac"], 1.0 - f_w - g_w - mi_w), m("MULTIPLY", mid.outputs["Fac"], mi_w)),
          m("ADD", m("MULTIPLY", fine.outputs["Fac"], f_w), m("MULTIPLY", sepg.outputs[0], g_w)))
wr = N.new("ShaderNodeValToRGB"); wr.label = "WASH mask threshold"; wr.color_ramp.interpolation = "LINEAR"
wr.color_ramp.elements[0].position = PARAMS["thr_lo"]; wr.color_ramp.elements[1].position = PARAMS["thr_hi"]
L.new(s, wr.inputs["Fac"])
tint = N.new("ShaderNodeMix"); tint.data_type = "RGBA"; tint.label = "COLOUR body -> wash"; tint.clamp_factor = True
L.new(wr.outputs["Color"], tint.inputs["Factor"])
mul = N.new("ShaderNodeVectorMath"); mul.operation = "MULTIPLY"; mul.label = "tone x colour"
L.new(tint.outputs["Result"] if "Result" in tint.outputs else tint.outputs[2], mul.inputs[0]); L.new(rampB.outputs["Color"], mul.inputs[1])
gn = N.new("ShaderNodeVectorMath"); gn.operation = "SCALE"; gn.label = "gain"; L.new(mul.outputs[0], gn.inputs[0]); gn.inputs["Scale"].default_value = PARAMS["gain"]
L.new(gn.outputs[0], bsdf.inputs["Base Color"])

# ---- ALWAYS ORGANIZED (skill rule): roles + readable labels, then organize()
import importlib.util
_sp = importlib.util.spec_from_file_location("node_organizer", os.path.join(os.path.dirname(os.path.abspath(__file__)), "node_organizer.py"))
_no = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_no)
_ROLE = {}; _LAB = {}
for _n in N:
    if _n.name in LOCKED_NODES:
        if _n.bl_idname in ("ShaderNodeTexCoord", "ShaderNodeMapping"): _ROLE[_n.name] = "INPUT"
        elif _n.bl_idname in ("ShaderNodeBump", "ShaderNodeBsdfPrincipled", "ShaderNodeOutputMaterial"): _ROLE[_n.name] = "SHADER"
        else: _ROLE[_n.name] = "GRAIN"
    elif _n.bl_idname in ("ShaderNodeTexImage", "ShaderNodeMath", "ShaderNodeTexNoise", "ShaderNodeSeparateColor") or _n is wr or (_n.bl_idname == "ShaderNodeVectorMath" and _n not in (mul, gn)):
        _ROLE[_n.name] = "WASH"
    elif _n in (tint, mul, gn):
        _ROLE[_n.name] = "COLOUR"
for _n in N:
    if _n.name in LOCKED_NODES:
        _names = {"ShaderNodeTexCoord": "Texture Coordinate (UV)", "ShaderNodeMapping": "Mapping", "ShaderNodeTexVoronoi": "LOCKED Voronoi edge (grains, scale 350)",
                  "ShaderNodeTexNoise": "LOCKED Noise (cloud, scale 7.9)", "ShaderNodeMix": "LOCKED Mix 0.8917 (grain + cloud)", "ShaderNodeBump": "LOCKED Bump (inverted)",
                  "ShaderNodeBsdfPrincipled": "Principled BSDF (matte)", "ShaderNodeOutputMaterial": "Material Output"}
        if _n.bl_idname == "ShaderNodeValToRGB": _LAB[_n.name] = "LOCKED Ramp B (tone)" if len(_n.color_ramp.elements) == 3 else "LOCKED Ramp A (cloud)"
        else: _LAB[_n.name] = _names.get(_n.bl_idname, _n.name)
    elif _n.bl_idname == "ShaderNodeMath" and not _n.label: _LAB[_n.name] = "wash mix: " + _n.operation.lower()
    elif _n.bl_idname == "ShaderNodeVectorMath" and not _n.label: _LAB[_n.name] = "stretch/offset " + _n.operation.lower()
_no.organize(mat, _ROLE, _LAB)
_bad = _no.check_overlap(mat); print('FRAME_OVERLAPS', _bad)

# photo targets (numpy only: Blender's Python has no cv2)
def gblur(a, sigma):
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.fftfreq(a.shape[1])[None, :]
    return np.real(np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * np.pi ** 2 * sigma ** 2 * (fx ** 2 + fy ** 2))))
def Lstar(rgb255):                                   # rgb 0..255 sRGB -> CIE L*
    c = rgb255 / 255.0; l = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    Y = 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]
    return np.where(Y > 0.008856, 116 * np.cbrt(Y) - 16, 903.3 * Y)
RES = 1024
pim = bpy.data.images.load(photo, check_existing=False); pim.colorspace_settings.name = "Non-Color"; pim.scale(RES, RES)
photo_rgb = np.array(pim.pixels[:]).reshape(RES, RES, 4)[::-1, :, :3] * 255.0
Ls = gblur(Lstar(photo_rgb), 6 * RES / 1921)
lo_m = Ls < np.percentile(Ls, 20); hi_m = Ls > np.percentile(Ls, 80)
body_t = photo_rgb[lo_m].mean(0); wash_t = photo_rgb[hi_m].mean(0)

slab.data.materials[0] = mat
cam = sc.camera; cam.data.ortho_scale = 0.6
sc.render.resolution_x = sc.render.resolution_y = RES; sc.cycles.samples = 24; sc.cycles.use_denoising = False
sc.cycles.use_auto_tile = False; sc.cycles.tile_size = 8192
body_c = body_t.copy(); wash_c = wash_t.copy()
def set_cols():
    tint.inputs[6].default_value = tuple(lin(body_c)) + (1,); tint.inputs[7].default_value = tuple(lin(wash_c)) + (1,)
def render(path):
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(path, check_existing=False); im.colorspace_settings.name = "Non-Color"
    a = np.array(im.pixels[:]).reshape(RES, RES, 4)[::-1, :, :3] * 255.0; bpy.data.images.remove(im)
    return a                                          # file is already sRGB (Standard view transform)
def stats(img):
    Lb = gblur(Lstar(img), 6 * RES / 1921); lo = Lb < np.percentile(Lb, 20); hi = Lb > np.percentile(Lb, 80)
    return img[lo].mean(0), img[hi].mean(0), float(Lstar(img).std())
log = []
def coverage(img, b_m, w_m):
    Lb = gblur(Lstar(img), 6 * RES / 1921); mid = 0.5 * (Lstar(b_m[None, None, :])[0, 0] + Lstar(w_m[None, None, :])[0, 0]); return float((Lb > mid).mean())
shift = 0.0
for it in range(8):
    wr.color_ramp.elements[0].position = PARAMS["thr_lo"] + shift; wr.color_ramp.elements[1].position = PARAMS["thr_hi"] + shift
    set_cols(); img = render(os.path.join(out_dir, f"{name}_iter{it}.png"))
    b_m, w_m, _ = stats(img); cov = coverage(img, b_m, w_m); log.append((it, b_m.round(1).tolist(), w_m.round(1).tolist(), round(cov, 3), round(shift, 3)))
    body_c = np.clip(body_c * (body_t / np.maximum(b_m, 1)) ** 0.9, 0, 255); wash_c = np.clip(wash_c * (wash_t / np.maximum(w_m, 1)) ** 0.9, 0, 255)
    shift += (cov - PARAMS["cover_target"]) * 0.5                  # more coverage than target -> raise threshold
wr.color_ramp.elements[0].position = PARAMS["thr_lo"] + shift; wr.color_ramp.elements[1].position = PARAMS["thr_hi"] + shift
set_cols(); img = render(os.path.join(out_dir, f"{name}_FINAL.png"))
final_cov = coverage(img, *stats(img)[:2])
b_m, w_m, lstd = stats(img)
pim.filepath_raw = os.path.join(out_dir, f"{name}_REAL_1024.png"); pim.file_format = "PNG"; pim.save()
res = dict(target_body=body_t.round(1).tolist(), target_wash=wash_t.round(1).tolist(), render_body=b_m.round(1).tolist(), render_wash=w_m.round(1).tolist(),
           body_input=body_c.round(1).tolist(), wash_input=wash_c.round(1).tolist(), iter_log=log, params=PARAMS, final_cover=round(final_cov, 3), thr_shift=round(shift, 3))
json.dump(res, open(os.path.join(out_dir, f"{name}_result.json"), "w"), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, f"SlabTextures_RE_v07_{name}.blend"))
print("RESULT", json.dumps({k: res[k] for k in ("target_body", "target_wash", "render_body", "render_wash")}))
