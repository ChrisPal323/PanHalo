"""P-tools check: fit-test sizes measured on the brep solids by slab sections (own code), and pictures of every print body
from above and from below. run from proto/cad/p1 (ulimit, timeout)."""
import os
import sys
import time

P1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa
from cadquery import Vector as V  # noqa
from lib import box, common_volume, min_distance  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(P1, "fdm", "out", "brep")
t0 = time.time()
L = lambda n: cq.Shape.importBrep(os.path.join(B, n + ".brep"))  # noqa
bolt, rng, plate = L("M-X20a_fit-test-bolt"), L("M-X20b_fit-test-ring"), L("M-X20c_fit-test-plate")
blk = L("M-X10_practice-block")


def slab(shape, x0, x1, y0, y1, z):
    return shape.intersect(box(x0, x1, y0, y1, z - 0.01, z + 0.01))


def gap_x(shape, x, y, z, L_=15.0):
    """free width along x through (x, y, z): from the material on the left to the material on the right"""
    lo = hi = None
    for i in range(1, int(L_ / 0.005)):
        d = i * 0.005
        if hi is None and shape.isInside(V(x + d, y, z), 1e-6):
            hi = x + d
        if lo is None and shape.isInside(V(x - d, y, z), 1e-6):
            lo = x - d
        if lo is not None and hi is not None:
            break
    return None if lo is None or hi is None else hi - lo


# pin outer dia (bolt), z 12 .. 17
for z in (11.6, 12.0, 14.0, 16.0, 16.8, 17.2):
    s = slab(bolt, -15, 15, -15, 15, z)
    bb = s.BoundingBox()
    print("bolt section z %.1f: %.3f x %.3f" % (z, bb.xlen, bb.ylen))
# plate holes at several z
for d, (x, y) in ((20.4, (0.0, 0.0)), (20.6, (28.0, 0.0))):
    for z in (0.05, 0.2, 0.45, 1.0, 3.0, 5.5, 5.8, 5.95):
        print("plate hole %.1f at z %.2f: free width along x %.3f" % (d, z, gap_x(plate, x, y, z)))
# slot width and length
for z in (0.05, 0.3, 1.0, 4.0, 7.9):
    print("slot at z %.2f: width x %.3f" % (z, gap_x(plate, 34.0, -21.0, z)))
# lug thickness and width (ring frame), at r 25 and r 29
for xx in (21.0, 25.0, 29.0):
    s = slab(rng, xx - 0.01, xx + 0.01, -10, 10, 4.7)
    s2 = rng.intersect(box(xx - 0.01, xx + 0.01, -10, 10, 0, 12))
    print("lug at x %.1f: width (y) at mid-height %.3f, thickness (z) %.3f (z %.3f..%.3f)" % (xx, s.BoundingBox().ylen, s2.BoundingBox().zlen, s2.BoundingBox().zmin, s2.BoundingBox().zmax))
s = slab(rng, 20, 32, -10, 10, 3.21)
print("lug at its bed face z 3.21: width %.3f" % s.BoundingBox().ylen)
# ring outer radius and thread zone check
s = slab(rng, -25, 25, -25, 25, 6.4)
print("ring section z 6.4 bbox %.2f x %.2f" % (s.BoundingBox().xlen, s.BoundingBox().ylen))
# bed-face chamfers of the plate's holes and the block's through holes (wider at z 0.05 than at 1.0?)
for nm, (x, y) in (("blk M3 self", (-12.0, -4.5)), ("blk M2 self", (-2.0, -4.5)), ("blk plunger", (9.0, -4.5))):
    print("%s: free width at z 0.05 %.3f, at 1.0 %.3f, at 9.95 %.3f" % (nm, gap_x(blk, x, y, 0.05), gap_x(blk, x, y, 1.0), gap_x(blk, x, y, 9.95)))
print("t %.0f" % (time.time() - t0), flush=True)

# ---------------------------------------------------------------- pictures, print position, above and below
import json  # noqa
from fdm.tools import apply_ops  # noqa
from review.r4_tools import picture  # noqa
parts = json.load(open(os.path.join(P1, "fdm", "out", "tools_parts.json")))
parts = parts if isinstance(parts, list) else parts.get("parts", [])
names = {"M-X06a": "M-X06a_hub-spanner", "M-X06b": "M-X06b_nut-key", "M-X10": "M-X10_practice-block",
         "M-X20a": "M-X20a_fit-test-bolt", "M-X20b": "M-X20b_fit-test-ring", "M-X20c": "M-X20c_fit-test-plate"}
for p in parts:
    pn = p.get("pn")
    ops = p.get("ops")
    if pn not in names:
        continue
    body = L(names[pn])
    pb = apply_ops(body, [tuple(o) for o in ops]) if ops is not None else None
    if pb is None:
        print(pn, "no ops in json: skipped")
        continue
    bb = pb.BoundingBox()
    print("%s print body bbox z %.3f..%.3f x %.2f..%.2f y %.2f..%.2f" % (pn, bb.zmin, bb.zmax, bb.xmin, bb.xmax, bb.ymin, bb.ymax))
    its = [(pb, (0.62, 0.64, 0.66, 1.0))]
    picture(its, os.path.join(HERE, "png", pn + "_above.png"), 55, -60, pn + " print position, from above")
    picture(its, os.path.join(HERE, "png", pn + "_below.png"), -45, -60, pn + " print position, from below (bed face)", below=True)
print("t %.0f" % (time.time() - t0))
