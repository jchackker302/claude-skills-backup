"""PLAN (step 2). Turns spotting.json into one cue per real event, with a sound chosen by rule.
Rules (pro sound design, stated):
 - page flip (assembly, Leaf*): movement -> whoosh, peak mid-move, soft tone
 - brick wave (brick cluster): stone placement -> short impact, peak at start, deep; each wave different file (variety)
 - drawer/cabinet/grill (mechanic cluster that moves ONLY once): mechanical slide/knock, peak at start
 - burner rise (assembly ISL*_Root start): impact at start (object appears)
 - no cue for camera moves (no visible sound source)
Output plan.json: [{frame, kind, sound_key, label}]. Sounds resolved by pick_sfx.py (measured).
"""
import json, sys, os
SPOT = json.load(open(sys.argv[1])); OUT = sys.argv[2]
CHOICE = {  # chosen by pick_sfx.py + material preference; variety list = different files for repeats
 "flip": "drawers__preview_01KHX8DQP5X91YZT4BH3GSN0GB.mp3",
 "rise": "games__preview_01KJFV8QR47CZKD38C3BPXHQV3.mp3",
 "land": "games__preview_01KHY342AE3TRX567VMFSJYEW8.mp3",
 "brick": ["cartoon__preview_01KJ2CKN68C3N1FRPJNFP7H6AS.mp3","cartoon__preview_01KJ2CKNARTFRJ6T07FW8WVVPD.mp3","games__preview_01KJFV8QR47CZKD38C3BPXHQV3.mp3"],
 "mech": "doors__preview_01KHXCB2KPHVAZ2XSRWA4Z27D5.mp3",
}
plan=[]; bi=0
for g in SPOT["clusters"]:
    k=g["kind"]; s=g["start"]
    if k=="assembly" and g["objects"][0].startswith("Leaf"):
        plan.append({"frame":s,"kind":"page_flip","file":CHOICE["flip"],"label":"page flip "+str(s)})
    elif k=="assembly" and g["objects"][0].startswith("ISL"):
        plan.append({"frame":s,"kind":"burner_rise","file":CHOICE["rise"],"label":"burner rise "+str(s)})
    elif k=="brick":
        plan.append({"frame":s,"kind":"brick_wave","file":CHOICE["brick"][bi%3],"label":"brick wave %d"%s}); bi+=1
    elif k=="mechanic" and g["end"]-g["start"]<=40 and len(g["objects"])<=3:
        plan.append({"frame":s,"kind":"mechanical","file":CHOICE["mech"],"label":"%s %d"%(g["objects"][0],s)})
json.dump(plan,open(OUT,"w"),indent=1); print(len(plan),"cues planned")
for p in plan: print(p["frame"],p["kind"],p["label"])
