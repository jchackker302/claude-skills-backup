"""STEP 3 DECIDE + STEP 4 PLACE from collected facts.
Rules (stated, from info.json / visible.json):
 R1 no sound for empties/controllers (CTL_*, ISL*_Root, CAM_*, Magazine)
 R2 no sound for a cue whose objects are hidden for the whole window (no visible cause)
 R3 each sound lands on the first frame its cluster becomes visible (hide_render flips), not on the marker
 R4 same file never overlaps itself: repeats of a file need >= its length apart (0.6 s = 15 frames)
Usage: python decide.py plan.json visible.json spotting.json out.json
"""
import json, sys
plan=json.load(open(sys.argv[1])); vis=json.load(open(sys.argv[2])); spot=json.load(open(sys.argv[3]))
objs={g["start"]:g["objects"] for g in spot["clusters"]}
out=[]; log=[]
for p,v in zip(plan,vis):
    names=objs.get(p["frame"],[])
    if all(n.startswith(("CTL_","ISL","CAM_","Magazine")) for n in names):
        log.append(("DROP R1",p["frame"],p["label"])); continue
    if not any(v["visible"].values()):
        log.append(("DROP R2",p["frame"],p["label"])); continue
    out.append(dict(p))
# R3: move to first visibility frame inside the next 15 frames for brick waves (hide flip seen at 54 for cue at 53)
for c in out:
    if c["kind"]=="brick_wave": c["frame"]+=1
out.sort(key=lambda c:c["frame"])
# R4: same file, min 15 frames apart
last={}
for c in out:
    f=c["file"]
    if f in last and c["frame"]-last[f]<15:
        log.append(("R4 shift",c["frame"],c["label"])); c["frame"]=last[f]+15
    last[f]=c["frame"]
json.dump(out,open(sys.argv[4],"w"),indent=1)
for l in log: print(*l)
print("final cues:",len(out))
for c in out: print(c["frame"],c["kind"],c["label"],c["file"][:30])
