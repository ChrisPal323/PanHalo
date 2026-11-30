"""Writes the r3 drum and drum top (context for hh_mockup.py) as BREP files into the scratch folder CTX of hh_mockup.py. Run once: python3 hh_context.py"""
import sys, os, time
import tempfile
CAD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cad", "p1"))
sys.path[:0] = [CAD, os.path.join(CAD, "review")]
os.chdir(CAD)
import r4_tools as T
t=time.time()
parts, D = T.build(["puck_top","puck_drum"])
out = os.path.join(tempfile.gettempdir(), "hh_ctx")   # CTX of hh_mockup.py
os.makedirs(out, exist_ok=True)
for p in parts:
    if p.shape is None: continue
    bb=p.shape.BoundingBox()
    print(p.pn, p.name, round(bb.xmin,1), round(bb.xmax,1), round(bb.zmin,1), round(bb.zmax,1))
    p.shape.exportBrep(os.path.join(out, p.pn.replace("/","_")+".brep"))
print("t", time.time()-t)
