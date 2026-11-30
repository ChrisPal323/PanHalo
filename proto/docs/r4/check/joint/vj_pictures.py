"""V-joint independent check: pictures (true colours, G1 drawn black as ruled; and diagnostic pictures with every screw,
insert, plunger and sleeve of the package in bright magenta so that any one that can be seen stands out).

    python3 proto/docs/r4/check/joint/vj_pictures.py [names...]   -> proto/docs/r4/check/joint/png/vj_*.png
"""
import copy
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import box  # noqa
from review.r4_tools import picture  # noqa
import renders_simple as RS  # noqa

PNG = os.path.join(OUT, "png")
os.makedirs(PNG, exist_ok=True)
MODS = ["lid_hub_nut", "puck_drum", "puck_top", "lid_glass", "lid_cartridge", "lid_basket", "puck_fan", "puck_head", "lid_rim"]
parts, _ = build_retry(MODS)
parts = [p for p in parts if p.shape is not None and not p.pn.startswith("KO-")]
FAST = ("BP-16", "BP-70", "BP-72", "M-S01", "BP-17", "BP-71", "BP-50", "BP-59", "BP-57")
MAG = (1.0, 0.0, 1.0, 1.0)
WANT = set(sys.argv[1:])


def col(p, diag=False):
    if diag and p.pn in FAST and not p.name.startswith(("guard-ring", "head-silicone", "floor-washers")):
        return MAG
    if p.pn == "G1":
        return (0.13, 0.13, 0.14, 1.0)
    return RS.colour(p)


def its(ps, diag=False):
    o = []
    for p in ps:
        if p.pn in ("M-E01", "M-E02"):
            continue                      # boards: inside the head, not seen from outside; left out for speed
        o.append((p.shape, col(p, diag)))
    return o


def rotp(ps, deg):
    o = []
    for p in ps:
        q = copy.copy(p)
        q.shape = p.shape.rotate(O, Z, deg)
        q.subs = []
        o.append(q)
    return o


def sec(ps, deg, diag=False, cut_y=0.0):
    half = box(-400, 400, cut_y, 400, -200, 200)
    o = []
    for p in rotp(ps, deg):
        try:
            x = p.shape.intersect(half)
            if x.Volume() > 1e-6:
                o.append((x, col(p, diag)))
        except Exception:  # noqa
            pass
    return o


def pic(name, *a, **k):
    if WANT and name not in WANT:
        return
    path = os.path.join(PNG, "vj_%s.png" % name)
    try:
        picture(*a, **k) if False else picture(a[0], path, *a[1:], **k)
        print("written", path, flush=True)
    except Exception as e:  # noqa
        print("FAILED", name, e, flush=True)


far = ("S1", "S2", "S3")
allp = [p for p in parts if p.pn not in far]
near = [p for p in parts if p.pn not in ("M-D02", "M-D05", "S1", "S2", "S3", "BP-17")]
lower = [p for p in near if p.group == "lid" and p.pn != "M-D01"]
upper = [p for p in near if p.group != "lid"]
P_ = lambda r, a, z: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)  # noqa

# 2. the inlet, at a block, at an opening/rail, at the key block, three eye heights
for a, tag in ((330.0, "block330"), (125.0, "rail125"), (90.0, "key90"), (60.0, "open60")):
    for e in (0, 8, 20):
        pic("inlet_%s_%02d" % (tag, e), its(near, True), e, a, "V-joint: inlet gap at %.0f deg, eye %d deg above (fasteners magenta)" % (a, e),
            centre=P_(61.5, a, 2.0), half_w=22)
pic("inlet_below_-10_330", its(near, True), -10, 330, "V-joint: inlet region at 330 deg from 10 deg below, through the glass (fasteners magenta)",
    centre=P_(58.0, 330, 2.0), half_w=22, below=True)
pic("inlet_below_-25_125", its(near, True), -25, 125, "V-joint: column 125 region from 25 deg below, through the glass (fasteners magenta)",
    centre=P_(55.0, 125, 4.0), half_w=22, below=True)
# 3. the exhaust seam at each column (fasteners magenta)
for a in (40.0, 125.0, 225.0, 310.0):
    for e in (25, 40):
        pic("seam_col%03d_%02d" % (a, e), its(upper, True), e, a, "V-joint: exhaust seam at the column at %.0f deg, from outside %d deg above (fasteners magenta)" % (a, e),
            centre=P_(54.0, a, 16.0), half_w=14)
# 4. under the head (collar), fasteners magenta
pic("collar_under_head_10", its(allp, True), 10, -150, "V-joint: under the head, the collar ring (fasteners magenta)", centre=(0, 0, 33), half_w=45)
pic("collar_under_head_-5", its(allp, True), -5, 30, "V-joint: under the head from slightly below (fasteners magenta)", centre=(0, 0, 33), half_w=45, below=True)
# 5. the parts as the cook sees them after the twist: lower lid from above, upper lid from below (true colours)
pic("lower_above_45", its(lower), 45, -110, "V-joint: lower lid alone from above (upper lid twisted off)", centre=(0, 0, 0), half_w=72)
pic("block330_close", its([p for p in lower if p.pn in ("M-H01", "G1", "M-D01")]), 30, 300, "V-joint: block at 330 deg close", centre=P_(53, 330, 4), half_w=14)
pic("block90_close_low", its([p for p in lower if p.pn in ("M-H01", "G1", "M-D01")]), 8, 135, "V-joint: key block from low, ramp side", centre=P_(52, 90, 4), half_w=14)
pic("upper_below_-50", its(upper), -50, -60, "V-joint: upper lid alone from below (true colours)", centre=(0, 0, 8), half_w=72, below=True)
pic("upper_below_-50_diag", its(upper, True), -50, -60, "V-joint: upper lid alone from below (fasteners magenta)", centre=(0, 0, 8), half_w=72, below=True)
pic("claw205_below", its([p for p in upper if p.pn in ("M-FW01", "M-F02", "BP-72", "M-F04")]), -60, 205, "V-joint: claw at 205 from below",
    centre=P_(55, 205, 5), half_w=16, below=True)
# 6. sections (true colours)
pic("sec_lug90", sec(near, -90.0), 0, -90, "V-joint: section at the key block 90 deg (drum locked)", centre=(52, 0, 6), half_w=12)
pic("sec_lug330", sec(near, -330.0), 0, -90, "V-joint: section at the block 330 deg", centre=(52, 0, 6), half_w=12)
pic("sec_stop", sec(near, -(90.0 + 11.0 + 4.0)), 0, -90, "V-joint: section through the stop block (105 deg)", centre=(54, 0, 6), half_w=12)
pic("sec_rail150", sec(near, -150.0), 0, -90, "V-joint: section through a closed arc with rail (150 deg)", centre=(54, 0, 6), half_w=12)
pic("sec_col125", sec(near, -125.0, True), 0, -90, "V-joint: section through the column 125 deg (fasteners magenta)", centre=(51.2, 0, 15), half_w=12)
pic("sec_collar", sec(near, -math.degrees(math.atan2(26.5, -16.0)), True), 0, -90, "V-joint: section through the collar insert at (-16, 26.5)", centre=(31, 0, 33), half_w=10)
pic("sec_pilot", sec(near, -60.0), 0, -90, "V-joint: section through the pilot sleeve and a catch (60 deg)", centre=(40, 0, 6), half_w=9)
pic("sec_neck", sec(near, 0.0), 0, -90, "V-joint: section through the neck foot and skin (0 deg)", centre=(36, 0, 27), half_w=14)
# 1. the whole lid as the founder turns it in a STEP viewer (diagnostic colours: magenta = a fastener)
pic("whole_side_0", its(allp, True), 0, -90, "V-joint: whole lid, side, eye level (fasteners magenta)")
pic("whole_low_-20", its(allp, True), -20, -60, "V-joint: whole lid from 20 deg below (fasteners magenta)", below=True)
pic("whole_below_-60", its(allp, True), -60, -120, "V-joint: whole lid from 60 deg below, through the glass (fasteners magenta)", below=True)
pic("whole_below_-89", its(allp, True), -89, -90, "V-joint: whole lid from straight below (fasteners magenta)", below=True)
pic("whole_above_60", its(allp, True), 60, -60, "V-joint: whole lid from 60 deg above (fasteners magenta)")
print("done")
