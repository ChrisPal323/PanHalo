"""V-joint independent check: the stop block's contact on the lug flank (area from overlap at small extra turns) and the gap at
the locked position.   python3 proto/docs/r4/check/joint/vj_stop.py -> vj_stop.txt"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import common_volume, sector, min_distance  # noqa
from params import P  # noqa
J = P["r4_joint"]
L = []
def out(s):
    print(s, flush=True); L.append(s); open(os.path.join(OUT, "vj_stop.txt"), "w").write("\n".join(L) + "\n")
parts, _ = build_retry(["lid_hub_nut", "puck_drum"])
pn = {p.pn: p for p in parts}
hub, drum = pn["M-H01"].shape, pn["M-FW01"].shape
for a, h in ((90.0, 11.0), (205.0, 8.0), (330.0, 8.0)):
    hb = hub.intersect(sector(53, 60.5, 4, 9.5, a + h - 2.0, 4.0))
    db = drum.intersect(sector(53, 60.5, 4, 9.5, a + h + 2.0, 4.0))
    out("block %3.0f: stop block to lug flank, locked: least distance %.4f" % (a, min_distance(hb, db)))
    prev = None
    for t in (0.01, 0.02, 0.05, 0.1, 0.2, 0.4):
        v = common_volume(db.rotate(O, Z, -t), hb)
        out("   turned %.2f deg further (%.3f mm at r 56.5): overlap %.4f mm3 -> mean area %.1f mm2" % (t, math.radians(t) * 56.5, v, v / (math.radians(t) * 56.5)))
    # the overlap region at 0.1 deg: its extent
    x = db.rotate(O, Z, -0.1).intersect(hb)
    for s in x.Solids():
        b = s.BoundingBox()
        rs = [math.hypot(*v.toTuple()[:2]) for v in s.Vertices()]
        out("   contact piece at 0.1 deg: %.4f mm3, r %.2f..%.2f, z %.2f..%.2f" % (s.Volume(), min(rs), max(rs), b.zmin, b.zmax))
out("done")
