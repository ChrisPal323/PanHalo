"""V-joint independent check: how the drum top M-T01 is located on the lower drum M-FW01 sideways and in twist.

The column screws clamp only metal (head, flanged sleeve, insert); the nylon joint faces at z 17.0 touch but are not clamped.
So the drum top + inserts + screws + sleeves are moved as one body sideways and turned about the axis, and their overlap with
the lower drum is measured (RTV108 not modelled).

    python3 proto/docs/r4/check/joint/vj_halves.py   -> vj_halves.txt
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import common_volume, compound, min_distance, polar_xy  # noqa

LINES = []


def out(s=""):
    print(s, flush=True)
    LINES.append(s)
    open(os.path.join(OUT, "vj_halves.txt"), "w").write("\n".join(LINES) + "\n")


parts, _ = build_retry(["puck_drum", "puck_top"])
pn = {}
for p in parts:
    pn.setdefault(p.pn + ":" + p.name, p)
top = pn["M-T01:drum-top"].shape
drum = pn["M-FW01:lower-drum"].shape
body = compound([pn[k].shape for k in ("M-T01:drum-top", "BP-70:column-inserts", "BP-16:column-screws", "M-S01:column-sleeve")])
out("drum top to lower drum, as modelled: least distance %.4f; common volume %.4f mm3" % (min_distance(top, drum), common_volume(top, drum)))
c = common_volume(top.translate(V(0, 0, -0.05)), drum)
out("drum top moved 0.05 down: common volume %.3f mm3 -> contact area %.1f mm2 (the joint faces)" % (c, c / 0.05))
for d in (0.03, 0.05, 0.10, 0.15, 0.20, 0.30):
    vs = []
    for a in (0, 45, 90, 135, 180, 225, 270, 315):
        dx, dy = polar_xy(d, float(a))
        vs.append(common_volume(body.translate(V(dx, dy, 0)), drum))
    out("drum top + inserts + screws + sleeves moved %.2f sideways (8 directions): overlap with the lower drum min %.4f max %.4f mm3" % (d, min(vs), max(vs)))
for t in (0.05, 0.1, 0.17, 0.25, 0.35):
    v = common_volume(body.rotate(O, Z, t), drum)
    v2 = common_volume(body.rotate(O, Z, -t), drum)
    out("turned %.2f deg (%.3f mm at r 51.2): overlap %.4f / %.4f mm3" % (t, t * 3.14159 / 180 * 51.2, v, v2))
# barrel in its hole: radial play on the solids
sl = pn["M-S01:column-sleeve"].shape
out("sleeve barrels to the lower drum: least distance %.4f (radial play of the barrel dia 5.0 in the hole dia 5.3)" % min_distance(sl, drum))
out("done")
