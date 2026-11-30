"""V-joint independent check: the round radii present at the blocks (hub) and claws (lower drum) - J3 has no package row.
    python3 proto/docs/r4/check/joint/vj_radii.py -> vj_radii.txt"""
import math, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from OCP.GeomAbs import GeomAbs_Torus, GeomAbs_Cylinder
L = []
def out(s):
    print(s, flush=True); L.append(s); open(os.path.join(OUT, "vj_radii.txt"), "w").write("\n".join(L) + "\n")
parts, _ = build_retry(["lid_hub_nut", "puck_drum"])
pn = {p.pn: p for p in parts}
for k, (r0, r1, z0, z1) in (("M-H01", (44.0, 59.0, 0.0, 9.0)), ("M-FW01", (54.0, 61.0, 2.0, 10.3))):
    c = Counter()
    for f in pn[k].shape.Faces():
        cen = f.Center()
        r = math.hypot(cen.x, cen.y)
        if not (r0 <= r <= r1 and z0 <= cen.z <= z1):
            continue
        s = BRepAdaptor_Surface(f.wrapped, True)
        t = s.GetType()
        if t == GeomAbs_Torus:
            c["torus minor R%.2f" % s.Torus().MinorRadius()] += 1
        elif t == GeomAbs_Cylinder:
            rr = s.Cylinder().Radius()
            ax = s.Cylinder().Axis().Direction()
            if abs(ax.Z()) < 0.99 or rr < 5:          # not a turned face about the lid's axis: a round
                c["cylinder R%.2f (axis z %.2f)" % (rr, ax.Z())] += 1
        else:
            c[str(f.geomType())] += 1
    out("%s faces between r %.0f-%.0f, z %.1f-%.1f: %s" % (k, r0, r1, z0, z1, ", ".join("%s x%d" % kv for kv in sorted(c.items()))))
out("done")
