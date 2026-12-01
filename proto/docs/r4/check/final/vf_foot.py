"""V-final: the lower drum's foot (the edge seen in the fresh-air inlet): horizontal lines from outside towards the axis
at several heights; the solid's entry and exit radii give the wall's section. Also the same for the glass top and the hub
below it (what is under the foot).  python3 vf_foot.py <cache> [part] [angle]"""
import json, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vf_rays import load, solids
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt
cache = sys.argv[1]; name = sys.argv[2] if len(sys.argv) > 2 else "M-FW01"; ang = float(sys.argv[3]) if len(sys.argv) > 3 else 180.0
r = [r for r in json.load(open(os.path.join(cache, "index.json"))) if r["name"].startswith(name)][0]
X = IntCurvesFace_ShapeIntersector(); X.Load(solids(load(cache, r["file"]))[0], 1e-7)
c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
L = []
for z in (0.32, 0.36, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70, 0.80, 1.0, 1.2, 1.5, 2.0, 3.0):
    X.Perform(gp_Lin(gp_Pnt(70 * c, 70 * s, z), gp_Dir(-c, -s, 0)), 0, 30)
    rs = sorted(70 - X.WParameter(i) for i in range(1, X.NbPnt() + 1))[::-1]
    L.append("z %.2f: crossings at r %s -> outer wall %s" % (z, ", ".join("%.3f" % v for v in rs), ("%.3f" % (rs[0] - rs[1])) if len(rs) > 1 else "-"))
out = "%s at %.0f deg\n" % (name, ang) + "\n".join(L)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_foot.txt"), "w").write(out + "\n")
print(out)
