"""V-joint independent check: assembly walk (parts moved to their places in order, overlap at each step) and tool access
(soldering iron along each insert's axis, screwdriver along each plunger's axis, key along each column screw's axis).

    python3 proto/docs/r4/check/joint/vj_access.py   -> vj_access.txt
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import common_volume, compound, cylinder, polar_xy, ring, min_distance  # noqa
from params import P  # noqa

J = P["r4_joint"]
LINES = []


def out(s=""):
    print(s, flush=True)
    LINES.append(s)
    open(os.path.join(OUT, "vj_access.txt"), "w").write("\n".join(LINES) + "\n")


parts, _ = build_retry(["lid_hub_nut", "puck_drum", "puck_top", "puck_fan", "lid_glass"])
pn = {}
for p in parts:
    pn.setdefault(p.pn + ":" + p.name, p)
    pn.setdefault(p.pn, p)
top, drum, hub = pn["M-T01"].shape, pn["M-FW01"].shape, pn["M-H01"].shape
out("upper-lid parts: " + ", ".join(p.pn + ":" + p.name + " step " + str(getattr(p, "asm_step", "")) for p in parts if p.group != "lid"))

# 1. soldering iron (tip dia 5.0 for 6 mm, then a barrel dia 12) along each column insert's axis, drum top alone, from below (lid frame)
c = J["col"]
for ang in c["angles"]:
    x, y = polar_xy(c["r"], ang)
    z0 = c["split_z"] + 0.3          # the insert stands 0.3 proud while it is pushed
    tip = cylinder(2.5, z0 - 6.0, z0, x, y)
    barrel = cylinder(6.0, z0 - 60.0, z0 - 6.0, x, y)
    out("column insert %3.0f: iron tip dia 5 x 6 vs bare drum top %.3f mm3; barrel dia 12 below it %.3f mm3; flat block dia 12 on the column face %.3f mm3" % (
        ang, common_volume(tip, top), common_volume(barrel, top), common_volume(cylinder(6.0, c["split_z"] - 3.0, c["split_z"], x, y), top)))
# collar inserts: from above, z 37
for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
    x, y = 16.0 * sx, 26.5 * sy
    out("collar insert (%+.0f, %+.1f): iron tip dia 5 x 6 above z 37.3 vs drum top %.3f mm3; barrel dia 12 above %.3f mm3" % (
        x, y, common_volume(cylinder(2.5, 37.3, 43.3, x, y), top), common_volume(cylinder(6.0, 43.3, 100.0, x, y), top)))
# 2. plungers driven from above with a flat screwdriver (blade 2.5, shaft dia 4, handle dia 25 from 60 mm), lower drum alone
for a in J["lug_angles"]:
    x, y = polar_xy(J["boss"][0], a)
    zt = J["boss"][3]
    out("plunger %3.0f: shaft dia 4 from the deck top z %.1f up 60 mm vs lower drum alone %.3f mm3; handle dia 25 above z %.0f %.3f mm3" % (
        a, zt, common_volume(cylinder(2.0, zt, zt + 60.0, x, y), drum), zt + 60, common_volume(cylinder(12.5, zt + 60.0, zt + 150.0, x, y), drum)))
    # the same with the guard and pilot sleeve in (step D1 before D4b)
    others = [pn[k].shape for k in ("M-F01", "M-F02", "BP-57:guard-ring") if k in pn]
    out("              with guard and pilot sleeve in: %.3f mm3" % sum(common_volume(cylinder(2.0, zt, zt + 60.0, x, y), s) for s in others))
# 3. column screws: 2.5 key along the axis from below with the upper lid upside down; long arm of the key (dia 2.5) and a hand
for ang in c["angles"]:
    x, y = polar_xy(c["r"], ang)
    out("column screw %3.0f: key dia 2.5 z -40 to 10.3 vs lower drum %.3f mm3; vs pilot sleeve %.3f; finger room (dia 14, z -40 to 0): %.3f" % (
        ang, common_volume(cylinder(1.25, -40.0, 10.25, x, y), drum), common_volume(cylinder(1.25, -40.0, 10.25, x, y), pn["M-F02"].shape),
        common_volume(cylinder(7.0, -40.0, 0.0, x, y), drum)))
# 4. assembly walk: the lower drum (with pilot sleeve, guard, plungers, plugs, sleeves) moved onto the drum top along +z (lid frame)
mov_k = ["M-FW01", "M-F02", "M-F01", "BP-57:guard-ring", "BP-72", "M-F04"]
mov = [pn[k] for k in mov_k if k in pn]
fix = [p for p in parts if p.group != "lid" and p.pn not in ("M-FW01", "M-F02", "M-F01", "BP-72", "M-F04", "M-S01", "BP-16") and not (p.pn == "BP-57" and p.name == "guard-ring")
       and p.shape is not None and not p.pn.startswith("KO-") and p.pn not in ("M-G01", "M-G02", "M-G03", "M-G06", "M-G07", "M-G08", "M-G09")]
out("lower drum set onto the drum top: moving %s; fixed %s" % ([p.pn for p in mov], [p.pn + ":" + p.name for p in fix]))
for dz in (-30, -20, -15, -10, -8, -6, -5, -4, -3, -2, -1.5, -1, -0.5, -0.2, 0.0):
    w, hits = 0.0, []
    for a in mov:
        s = a.shape.translate(V(0, 0, dz)) if dz else a.shape
        for b in fix:
            v = common_volume(s, b.shape)
            if v > 0.02:
                hits.append("%s/%s %.2f" % (a.pn, b.pn + ":" + b.name, v))
            w = max(w, v)
    out("  lower drum at dz %+5.1f: worst %.3f mm3 %s" % (dz, w, "; ".join(hits)))
# 5. hub lowered onto the glass with G1 (lower lid step), then the drum's free path: hub alone vs glass, G1, nut
for dz in (20, 10, 5, 2, 1, 0.5, 0.0):
    s = hub.translate(V(0, 0, dz)) if dz else hub
    out("  hub at dz %+5.1f: vs glass %.3f, G1 %.3f, nut %.3f mm3" % (dz, common_volume(s, pn["M-D01"].shape), common_volume(s, pn["G1"].shape), common_volume(s, pn["M-H02"].shape)))
# 6. lower drum taken off for service with the wheel on the motor (13.4 step 8): same path reversed (covered by 4)
# 7. what of M-T01 is below z 17.0 near the columns (the iron's way)
lowtop = top.intersect(ring(40.0, 62.0, -10.0, 17.0))
b = lowtop.BoundingBox() if lowtop.Solids() else None
out("drum top below z 17.0 between r 40 and 62: %s" % ("none" if b is None else "z %.2f to %.2f, volume %.1f" % (b.zmin, b.zmax, lowtop.Volume())))
out("done")
