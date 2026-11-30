"""V-joint independent check: is a column screw seen from below through the glass and the inlet gap? Only the column screws
(BP-16) magenta; the pan silicone and the rim left out (they are outside r 140).
    python3 proto/docs/r4/check/joint/vj_pic_col.py -> png/vj_colscrew_*.png"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from review.r4_tools import picture  # noqa
import renders_simple as RS  # noqa
parts, _ = build_retry(["lid_hub_nut", "puck_drum", "puck_top", "lid_glass", "lid_cartridge", "lid_basket", "puck_fan"])
its = []
for p in parts:
    if p.shape is None or p.pn.startswith("KO-") or p.pn in ("M-E01", "M-E02"):
        continue
    c = (1.0, 0.0, 1.0, 1.0) if (p.pn == "BP-16" and p.name == "column-screws") else ((0.0, 0.8, 0.0, 1.0) if p.pn in ("BP-72", "BP-50") else
         ((0.13, 0.13, 0.14, 1.0) if p.pn == "G1" else RS.colour(p)))
    its.append((p.shape, c))
P_ = lambda r, a, z: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)  # noqa
PNG = os.path.join(OUT, "png")
for name, e, az, cen, hw in (("vj_colscrew_-20_-60", -20, -60, P_(51.2, 40, 6), 30), ("vj_colscrew_-15_40", -15, 40, P_(51.2, 40, 6), 25),
                             ("vj_colscrew_-30_20", -30, 20, P_(51.2, 40, 6), 25), ("vj_colscrew_-8_40", -8, 40, P_(51.2, 40, 6), 25)):
    picture(its, os.path.join(PNG, name + ".png"), e, az, "V-joint: column screws magenta, motor and plungers green; from %d deg below, azim %d" % (-e, az),
            centre=cen, half_w=hw, below=True)
    print("written", name, flush=True)
