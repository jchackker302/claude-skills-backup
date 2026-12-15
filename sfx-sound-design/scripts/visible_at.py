"""STEP 2 COLLECT: is the cluster's object actually VISIBLE in the render at the cue frame?
Evaluates hide_render keyframes at each frame (animated visibility). Output: visible flag per cue. No decisions."""
import socket, json, sys
CODE=r'''
import bpy,json
exec(open(r"C:\Users\MARKETING.USB\Documents\Animation Library\anim_lib.py").read())
cues=%s
res=[]
for frame,objs in cues:
    vis={}
    for n in objs:
        o=bpy.data.objects.get(n)
        if o is None: vis[n]=None; continue
        hr=o.hide_render
        for f in _fcs(o):
            if f.data_path=="hide_render":
                hr=bool(round(f.evaluate(frame)))
        vis[n]=not hr
    res.append({"frame":frame,"visible":vis})
print(json.dumps(res))
'''
plan=json.load(open(sys.argv[1])); spot=json.load(open(sys.argv[2]))
objs={g["start"]:g["objects"] for g in spot["clusters"]}
cues=[[p["frame"], objs.get(p["frame"],[])] for p in plan]
s=socket.create_connection(("127.0.0.1",9876),5); s.settimeout(120)
s.sendall(json.dumps({"type":"execute_code","params":{"code":CODE%json.dumps(cues)}}).encode())
res=json.loads(json.loads(s.recv(1<<20).decode())["result"]["result"])
json.dump(res,open(sys.argv[3],"w"),indent=1)
for p,r in zip(plan,res):
    anyv=any(v for v in r["visible"].values())
    print(p["frame"],p["kind"],"VISIBLE" if anyv else "HIDDEN", {k:v for k,v in list(r["visible"].items())[:3]})
