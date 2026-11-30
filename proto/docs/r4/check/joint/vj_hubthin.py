"""V-joint independent check: the two thin places the ray method found on the hub M-H01 and the pilot sleeve M-F02, probed.
    python3 proto/docs/r4/check/joint/vj_hubthin.py -> vj_hubthin.txt"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import common_volume, sector, ring, min_distance  # noqa
from params import P  # noqa
import r4_checks_joint as RJ  # noqa
L = []
def out(s):
    print(s, flush=True); L.append(s); open(os.path.join(OUT, "vj_hubthin.txt"), "w").write("\n".join(L) + "\n")
parts, _ = build_retry(["lid_hub_nut", "puck_drum"])
pn = {}
for p in parts:
    pn.setdefault(p.pn, p)
hub, slv = pn["M-H01"].shape, pn["M-F02"].shape
for a in (343.0, 344.0, 345.0, 103.0, 104.0, 105.0, 218.0, 219.0):
    for r in (45.5, 46.0, 46.7, 47.6, 48.5):
        out("hub probe z at r %.1f a %.0f: %s" % (r, a, ["%.2f-%.2f" % iv for iv in RJ.probe_z(hub, r, a, -10, 12)]))
for a in (213.0, 212.5, 213.5, 101.0, 100.5, 322.0, 322.5):
    out("hub probe r at z 5.35, a %.1f: %s" % (a, ["%.3f-%.3f" % iv for iv in RJ.probe_r(hub, 5.35, a, 50, 60)]))
    out("hub probe r at z 5.60, a %.1f: %s" % (a, ["%.3f-%.3f" % iv for iv in RJ.probe_r(hub, 5.60, a, 50, 60)]))
    out("hub probe z at r 54.7, a %.1f: %s" % (a, ["%.3f-%.3f" % iv for iv in RJ.probe_z(hub, 54.7, a, -2, 10)]))
# angular extent at r 54.7, z 5.35 near the flank of block 205 (flank at 213)
x = hub.intersect(ring(54.69, 54.71, 5.34, 5.36)).intersect(sector(50, 60, 5, 6, 213.0, 6.0))
for s in x.Solids():
    angs = [math.degrees(math.atan2(v.toTuple()[1], v.toTuple()[0])) % 360 for v in s.Vertices()]
    out("hub at r 54.7, z 5.35 near 213 deg: piece from %.3f to %.3f deg" % (min(angs), max(angs)))
out("faces of the hub: %d; small faces (area < 0.05 mm2): %d" % (len(hub.Faces()), sum(1 for f in hub.Faces() if f.Area() < 0.05)))
for f in sorted(hub.Faces(), key=lambda f: f.Area())[:12]:
    c = f.Center()
    out("   face area %.4f at r %.2f a %.1f z %.2f type %s" % (f.Area(), math.hypot(c.x, c.y), math.degrees(math.atan2(c.y, c.x)) % 360, c.z, f.geomType()))
for z in (9.9, 9.6):
    for a in (0, 5, 9, 10, 11, 12, 14, 20, 60):
        out("sleeve probe r at z %.1f a %d: %s" % (z, a, ["%.3f-%.3f" % iv for iv in RJ.probe_r(slv, z, float(a), 30, 45)]))
out("done")
