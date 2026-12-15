"""STEP 1 COLLECT: for every spotted cluster, record the facts the decision needs:
object type (MESH/EMPTY/CAMERA), hidden-for-render, and whether any object in the cluster is a visible mesh.
Output info.json. No decisions here."""
import socket, json, sys
CODE=r'''
import bpy,json
names=%s
out={}
for n in names:
    o=bpy.data.objects.get(n)
    out[n]=None if o is None else {"type":o.type,"hide_render":o.hide_render,"visible_mesh":o.type=="MESH" and not o.hide_render}
print(json.dumps(out))
'''
spot=json.load(open(sys.argv[1]))
names=sorted({n for g in spot["clusters"] for n in g["objects"]})
s=socket.create_connection(("127.0.0.1",9876),5); s.settimeout(120)
s.sendall(json.dumps({"type":"execute_code","params":{"code":CODE%json.dumps(names)}}).encode())
info=json.loads(json.loads(s.recv(1<<20).decode())["result"]["result"])
json.dump({"objects":info},open(sys.argv[2],"w"),indent=1)
vis=[n for n,v in info.items() if v and v["visible_mesh"]]
print("objects checked:",len(info),"| visible mesh objects:",len(vis))
