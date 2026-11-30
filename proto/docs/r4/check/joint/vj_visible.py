"""V-joint independent check: can the column screw heads (BP-16, 18-8 stainless) be seen from outside with the upper lid ON?
Rays from points on each head's lower face out into the half space below the head; the glass counts as see-through; a ray
that hits nothing opaque within 600 mm reaches an eye outside: the head is visible from that direction.
    python3 proto/docs/r4/check/joint/vj_visible.py -> vj_visible.txt"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import compound, polar_xy  # noqa
from params import P  # noqa
L = []
def out(s):
    print(s, flush=True); L.append(s); open(os.path.join(OUT, "vj_visible.txt"), "w").write("\n".join(L) + "\n")
parts, _ = build_retry(["lid_hub_nut", "puck_drum", "puck_top", "lid_glass", "lid_cartridge", "lid_basket", "puck_fan", "lid_rim"])
occ = [p.shape for p in parts if p.shape is not None and not p.pn.startswith("KO-") and p.pn != "M-D01" and not (p.pn == "BP-16" and p.name == "column-screws")]
X = IntCurvesFace_ShapeIntersector()
X.Load(compound(occ).wrapped, 1e-6)
J = P["r4_joint"]
c = J["col"]
zh = 10.30 + 0.01          # the head's lower face (sunk 0.1 under the deck's underside z 10.2) - ray start just below it
tot, vis, dirs_vis = 0, 0, {}
for ang in c["angles"]:
    cx, cy = polar_xy(c["r"], ang)
    nv = 0
    for rr in (0.6, 1.5, 2.4):
        for k in range(0, 360, 45):
            px, py = cx + rr * math.cos(math.radians(k)), cy + rr * math.sin(math.radians(k))
            for el in (-10, -15, -20, -25, -30, -40, -50, -60, -75):
                for az in range(0, 360, 10):
                    d = (math.cos(math.radians(el)) * math.cos(math.radians(az)), math.cos(math.radians(el)) * math.sin(math.radians(az)), math.sin(math.radians(el)))
                    X.Perform(gp_Lin(gp_Pnt(px, py, zh - 0.02), gp_Dir(*d)), 1e-3, 600.0)
                    tot += 1
                    if X.NbPnt() == 0:
                        vis += 1
                        nv += 1
                        key = (ang, el, (az - ang) % 360)
                        dirs_vis[key] = dirs_vis.get(key, 0) + 1
    out("column screw at %3.0f deg: %d of %d rays from its head reach outside (glass see-through)" % (ang, nv, 3 * 8 * 9 * 36))
out("all heads: %d of %d rays visible" % (vis, tot))
for k in sorted(dirs_vis)[:60]:
    out("   visible: screw %3.0f, ray %+d deg below horizontal, heading %3d deg from the screw's own radial direction (%d points)" % (k[0], k[1], k[2], dirs_vis[k]))
out("done")
