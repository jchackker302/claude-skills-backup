"""SPOTTING (step 1 of the pipeline). Reads the OPEN Blender scene over the live socket and writes spotting.json:
every real motion cluster (parts that start/stop moving within a 12-frame window), with its object count and kind.
Bricks = prefixes B3/B4/B5 (stone parts). Big assemblies = ISL roots, leaves/pages. Mechanics = grill, drawers, knobs, flames.
Usage: python spot.py <out.json>
"""
import socket, json, sys, collections
CODE = r'''
import bpy, json, collections
exec(open(r"C:\Users\MARKETING.USB\Documents\Animation Library\anim_lib.py").read())
def motion(o):
    s_,e_=10**9,-1
    for f in _fcs(o):
        ks=list(f.keyframe_points)
        if not ks: continue
        v0=ks[0].co[1]; mv=[k.co[0] for k in ks if abs(k.co[1]-v0)>1e-5]
        if mv: s_=min(s_,int(min(mv))); e_=max(e_,int(max(mv)))
    return (s_,e_) if e_>=0 else None
rows=[]
for o in bpy.data.objects:
    if o.animation_data and o.animation_data.action and _fcs(o):
        m=motion(o)
        if m: rows.append((o.name, m[0], m[1]))
print(json.dumps(rows))
'''
def run():
    s=socket.create_connection(("127.0.0.1",9876),5); s.settimeout(120)
    s.sendall(json.dumps({"type":"execute_code","params":{"code":CODE}}).encode())
    return json.loads(json.loads(s.recv(1<<20).decode())["result"]["result"])
def kind(name):
    if name.startswith(("B3","B4","B5")): return "brick"
    if name.startswith(("ISL","Leaf","Page","MadeU")): return "assembly"
    if name.startswith(("CAM",)): return "camera"
    return "mechanic"
def cluster(rows, window=12):
    out=[]
    for kindname in ("brick","assembly","mechanic","camera"):
        items=sorted([(s,e,n) for n,s,e in rows if kind(n)==kindname])
        groups=[]
        for s,e,n in items:
            if groups and s-groups[-1]["start"]<=window:
                g=groups[-1]; g["end"]=max(g["end"],e); g["objects"].append(n)
            else: groups.append({"kind":kindname,"start":s,"end":e,"objects":[n]})
        out+=groups
    return sorted(out,key=lambda g:g["start"])
if __name__=="__main__":
    rows=run(); ev=cluster(rows)
    json.dump({"clusters":ev,"objects_moving":len(rows)},open(sys.argv[1],"w"),indent=1)
    c=collections.Counter(g["kind"] for g in ev)
    print("objects moving:",len(rows),"clusters:",dict(c))
