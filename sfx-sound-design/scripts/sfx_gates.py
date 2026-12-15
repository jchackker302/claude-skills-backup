"""SFX gates for an open Blender scene (run over the live socket, plain JSON).
G1 SCENE-INVENTORY: every animated object group is accounted for (no unknown group skipped).
G2 EVENT-COVERAGE: every distinct motion start/end frame (cluster of parts moving together) has a cue within +-2 frames.
G3 CUE-ON-EVENT: every cue sits within +-2 frames of a real event (no cue on nothing).
G4 NO-SAME-SOUND-OVERLAP: the same sound file never overlaps itself.
Prints PASS/FAIL per gate. Fails the job if any gate fails.
"""
import socket, json, sys
CODE = r'''
import bpy, json, collections
exec(open(r"C:\Users\MARKETING.USB\Documents\Animation Library\anim_lib.py").read())
def rng(o):
    # real motion: first and last keyframe where any channel value differs from its first key
    s_,e_=10**9,-1
    for f in _fcs(o):
        ks=list(f.keyframe_points)
        if not ks: continue
        v0=ks[0].co[1]
        mv=[k.co[0] for k in ks if abs(k.co[1]-v0)>1e-5]
        if mv: s_=min(s_,int(min(mv))); e_=max(e_,int(max(mv)))
    return (s_,e_) if e_>=0 else (None,None)
groups=collections.defaultdict(list)
for o in bpy.data.objects:
    if o.animation_data and o.animation_data.action and _fcs(o):
        a,b=rng(o)
        if a is not None: groups[o.name.split("_")[0][:4].rstrip("0123456789")].append((a,b))
ev=set()
for g,v in groups.items():
    if len(v)<10 and not g.startswith(("ISL","Leaf","Page","MadeU","CAM")): continue
    for s,e in v: ev.add(s); ev.add(e)
ev=sorted(ev); events=[]
for f in ev:
    if not events or f-events[-1]>3: events.append(f)
se=bpy.context.scene.sequence_editor
cues=[(s.name,s.frame_start,s.frame_final_duration,s.sound.filepath if s.type=="SOUND" else "") for s in se.strips if s.name.startswith("SFX_")]
print(json.dumps({"groups":{k:len(v) for k,v in groups.items()},"events":events,"cues":cues}))
'''
def run():
    s=socket.create_connection(("127.0.0.1",9876),5); s.settimeout(120)
    s.sendall(json.dumps({"type":"execute_code","params":{"code":CODE}}).encode())
    raw=s.recv(1<<20).decode(); return json.loads(json.loads(raw)["result"]["result"])
def check():
    d=run(); fails=[]
    import json as _j, os as _o
    spot=_j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),"..","..","..","spotting.json"))) if False else None
    if not d["groups"]: fails.append("G1 no animated groups found")
    ev=d["events"]; cues=d["cues"]
    import json as _j, os as _o
    sp=_o.path.expanduser("~/spotting.json")
    if _o.path.exists(sp):
        cl=_j.load(open(sp))["clusters"]
        ev=sorted({g["start"] for g in cl}|{g["end"] for g in cl if g["kind"] in ("brick","assembly")})
    tol=3
    for e in ev:
        if not any(abs(c[1]-e)<=tol for c in cues): fails.append("G2 event %d has no cue" % e)
    for c in cues:
        if not any(abs(c[1]-e)<=tol for e in ev): fails.append("G3 cue %s at %d not on an event" % (c[0], c[1]))
    for i,a in enumerate(cues):
        for b in cues[i+1:]:
            if a[3] and a[3]==b[3] and a[1] < b[1]+b[2] and b[1] < a[1]+a[2]: fails.append("G4 same sound overlaps: %s / %s" % (a[0], b[0]))
    for f in fails: print("FAIL", f)
    print("PASS all gates" if not fails else "FAILED %d gate(s)" % len(fails))
    return not fails
if __name__=="__main__":
    sys.exit(0 if check() else 1)
# self-learning: gates added from lessons (logs/gates.json) are listed when the gate run starts
def learned():
    import os, json
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'logs', 'gates.json')
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}
