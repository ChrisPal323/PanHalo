"""Writes the r3 drum and drum top (context for hh_mockup.py) as BREP files into the scratch folder CTX of hh_mockup.py. Run once: python3 hh_context.py"""
import sys, os, time
sys.path.insert(0, "/home/user/PanHalo/proto/cad/p1"); sys.path.insert(0, "/home/user/PanHalo/proto/cad/p1/review")
import r4_tools as T
t=time.time()
parts, D = T.build(["puck_top","puck_drum"])
out="/tmp/claude-0/-home-user-PanHalo/80a5c16f-7489-518b-8071-7e48a3ca7124/scratchpad/ctx"
os.makedirs(out, exist_ok=True)
for p in parts:
    if p.shape is None: continue
    bb=p.shape.BoundingBox()
    print(p.pn, p.name, round(bb.xmin,1), round(bb.xmax,1), round(bb.zmin,1), round(bb.zmax,1))
    p.shape.exportBrep(os.path.join(out, p.pn.replace("/","_")+".brep"))
print("t", time.time()-t)
