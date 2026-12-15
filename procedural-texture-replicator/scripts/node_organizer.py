"""node_organizer.py - ALWAYS-ON rule of the skill (Jayson, 2026-10-22: "SA SKILL ALWAYS ORGANIZED ITO").
Every material this skill builds or edits must end with organize(): a readable node tree, never a pile.

  organize(mat, roles, labels=None)
    roles  : {node_name: ROLE}  ROLE in INPUT / WASH / GRAIN / COLOUR / SHADER
    labels : {node_name: "readable label"}
Only POSITION, LABEL, FRAME and PARENT are touched. Values and links are never changed (proof: render diff = 0).

Layout (v2, 2026-10-23 - heights are COMPUTED, frames can never overlap):
   far left  : INPUT frame
   middle    : WASH / GRAIN / COLOUR frames stacked top -> bottom; inside a band, left -> right = data flow
   far right : SHADER frame (Bump, Principled, Output) centred vertically
   Each band's height = the tallest column of that band (sum of node heights + gaps), so the next band starts below it.
"""
import bpy

BANDS = ["WASH", "GRAIN", "COLOUR"]
TITLE = {"INPUT": "1  INPUT  (UV = 600 mm slab)", "WASH": "2  WASH  (photo wash map + soft haze)",
         "GRAIN": "3  GRAIN  (LOCKED aggregate base - do not change)", "COLOUR": "4  COLOUR  (body -> wash)", "SHADER": "5  SHADER  (matte, bump)"}
RGB = {"INPUT": (0.25, 0.25, 0.25), "WASH": (0.20, 0.30, 0.50), "GRAIN": (0.45, 0.30, 0.16), "COLOUR": (0.40, 0.20, 0.40), "SHADER": (0.18, 0.38, 0.22)}
COL_W, V_GAP, BAND_GAP, FRAME_GAP = 330.0, 40.0, 220.0, 420.0
H = {"ShaderNodeBsdfPrincipled": 700, "ShaderNodeTexImage": 300, "ShaderNodeTexNoise": 300, "ShaderNodeTexVoronoi": 330, "ShaderNodeValToRGB": 260,
     "ShaderNodeMath": 170, "ShaderNodeVectorMath": 190, "ShaderNodeMix": 230, "ShaderNodeBump": 240, "ShaderNodeMapping": 340,
     "ShaderNodeTexCoord": 260, "ShaderNodeSeparateColor": 170, "ShaderNodeOutputMaterial": 160}


def _auto_role(n):
    t = n.bl_idname
    if t in ("ShaderNodeTexCoord", "ShaderNodeMapping"): return "INPUT"
    if t in ("ShaderNodeBsdfPrincipled", "ShaderNodeOutputMaterial", "ShaderNodeBump"): return "SHADER"
    return "GRAIN"


def _h(n):
    return max(float(n.dimensions.y), float(H.get(n.bl_idname, 220))) + V_GAP


def organize(mat, roles=None, labels=None):
    roles = roles or {}; labels = labels or {}
    nt = mat.node_tree; N, L = nt.nodes, nt.links
    for f in [n for n in N if n.type == "FRAME"]: N.remove(f)
    for n in N: n.parent = None
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL")
    col = {out.name: 0}; changed = True
    while changed:                                                     # column = longest path to the output
        changed = False
        for lk in L:
            c = col.get(lk.to_node.name)
            if c is not None and col.get(lk.from_node.name, -1) < c + 1:
                col[lk.from_node.name] = c + 1; changed = True
    for n in N:
        if n.name in labels: n.label = labels[n.name]
        n["role"] = roles.get(n.name) or _auto_role(n)
    mid = [n for n in N if n["role"] in BANDS]
    mid_cols = sorted({col.get(n.name, 0) for n in mid}, reverse=True)      # left = far from output
    CH = 4                                                                  # max nodes in one vertical stack; more -> extra columns
    import math
    width = {}                                                              # slots needed by each data-flow column
    for c in mid_cols:
        width[c] = max([math.ceil(len([n for n in mid if n["role"] == r and col.get(n.name, 0) == c]) / CH) for r in BANDS] + [1])
    xmap, slot = {}, 0
    for c in mid_cols: xmap[c] = slot; slot += width[c]
    x0 = COL_W + FRAME_GAP
    x_in, x_sh = 0.0, x0 + slot * COL_W + FRAME_GAP
    band_y, y = {}, 0.0
    for r in BANDS:
        kids = [n for n in mid if n["role"] == r]
        stacks = {}
        for n in sorted(kids, key=lambda n: n.location.y, reverse=True):
            c = col.get(n.name, 0); lst = stacks.setdefault(c, [])
            lst.append(n)
        tall = 0.0; place = []
        for c, lst in stacks.items():
            for k in range(0, len(lst), CH):
                chunk = lst[k:k + CH]; tall = max(tall, sum(_h(n) for n in chunk)); place.append((c, k // CH, chunk))
        band_y[r] = y
        for c, ci, chunk in place:
            yy = y
            for n in chunk: n.location = (x0 + (xmap[c] + ci) * COL_W, yy); yy -= _h(n)
        y -= tall + BAND_GAP
    total_h = -y
    for r, x in (("INPUT", x_in), ("SHADER", x_sh)):
        kids = sorted([n for n in N if n.get("role") == r], key=lambda n: (col.get(n.name, 0), n.location.y), reverse=False)
        kids = sorted(kids, key=lambda n: -col.get(n.name, 0))
        yy = -total_h * 0.35
        for n in kids: n.location = (x, yy); yy -= _h(n)
    for r in ["INPUT"] + BANDS + ["SHADER"]:
        kids = [n for n in N if n.get("role") == r]
        if not kids: continue
        f = N.new("NodeFrame"); f.label = TITLE[r]; f.use_custom_color = True; f.color = RGB[r]; f.label_size = 24; f.shrink = True
        for n in kids: n.parent = f
    return mat


def check_overlap(mat):
    """Returns list of overlapping frame pairs (should be empty). Uses the child nodes' estimated boxes."""
    nt = mat.node_tree; boxes = {}
    for f in [n for n in nt.nodes if n.type == "FRAME"]:
        ch = [n for n in nt.nodes if n.parent == f]
        if ch:
            boxes[f.label] = (min(n.location.x for n in ch), max(n.location.x + max(n.width, 140) for n in ch),
                              min(n.location.y - _h(n) for n in ch), max(n.location.y for n in ch))
    ks = list(boxes); bad = []
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            A, B = boxes[a], boxes[b]
            if not (A[1] < B[0] or B[1] < A[0] or A[3] < B[2] or B[3] < A[2]): bad.append((a, b))
    return bad
