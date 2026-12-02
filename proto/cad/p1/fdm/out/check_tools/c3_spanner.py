"""P-tools check: spanner against the printed hub's blocks without the flange cone; where is the nearest hub material;
lowering path in 0.25 steps; spanner shifted 0.15. run from proto/cad/p1 (ulimit, timeout)."""
import os
import sys
import time
from math import atan2, cos, degrees, radians, sin, sqrt

P1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa
from cadquery import Vector as V  # noqa
from lib import box, common_volume, min_distance, ring, rot  # noqa
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa

B = os.path.join(P1, "fdm", "out", "brep")
t0 = time.time()
sp = cq.Shape.importBrep(os.path.join(B, "M-X06a_hub-spanner.brep"))
hub = cq.Shape.importBrep(os.path.join(B, "M-H01_hub.brep"))
zr = sp.BoundingBox().zmin


def nearest(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    res = []
    for i in range(1, min(d.NbSolution(), 6) + 1):
        p1, p2 = d.PointOnShape1(i), d.PointOnShape2(i)
        res.append(("%.3f" % d.Value(), "spanner (r %.2f, %.1f deg, z %.2f)" % (sqrt(p1.X() ** 2 + p1.Y() ** 2), degrees(atan2(p1.Y(), p1.X())) % 360, p1.Z()),
                    "hub (r %.2f, %.1f deg, z %.2f)" % (sqrt(p2.X() ** 2 + p2.Y() ** 2), degrees(atan2(p2.Y(), p2.X())) % 360, p2.Z())))
    return res


print("spanner underside z %.3f, top %.3f" % (zr, sp.BoundingBox().zmax))
print("nearest hub (whole):", nearest(sp, hub))
for r0, r1 in ((48.0, 48.6), (48.6, 64.0)):
    reg = hub.intersect(ring(r0, r1, zr + 0.05, 12.0))
    print("hub r %.1f..%.1f above underside+0.05: vol %.1f, nearest" % (r0, r1, reg.Volume()), nearest(sp, reg), flush=True)
blocks = hub.intersect(ring(48.6, 64.0, zr + 0.05, 12.0))
for k in range(8):
    a = radians(45 * k)
    s2 = sp.translate(V(0.15 * cos(a), 0.15 * sin(a), 0.02))
    print("shift 0.15 at %3d deg (raised 0.02 off the cone): blocks overlap %.4f dist %.3f" % (45 * k, common_volume(s2, blocks), min_distance(s2, blocks)), flush=True)
# shifted 0.15 AND turned to the stop: worst bearing with the play eaten
worst = 0.0
for i in range(49):
    dz = 12.0 - 0.25 * i
    worst = max(worst, common_volume(sp.translate(V(0, 0, dz)), hub))
print("lowered from 12.0 to 0.0 in 0.25 steps: worst overlap %.4f" % worst)
# lowered while shifted 0.3 sideways (both parts 0.15 off): where does it hang up?
for k in (0, 2, 4, 6):
    a = radians(45 * k)
    hit = None
    for i in range(49):
        dz = 12.0 - 0.25 * i
        if common_volume(sp.translate(V(0.3 * cos(a), 0.3 * sin(a), dz)), blocks) > 1e-3:
            hit = dz
            break
    print("lowered shifted 0.3 at %d deg: first block contact at dz %s" % (45 * k, hit), flush=True)
# blocks top heights and engagement
bb = blocks.BoundingBox()
print("blocks z %.2f..%.2f; spanner z %.2f..%.2f" % (bb.zmin, bb.zmax, zr, sp.BoundingBox().zmax))
for a in (90, 205, 330):
    for rr in (52.0, 53.0, 55.0, 57.0, 58.4):
        top = None
        for i in range(0, 200):
            z = 12.0 - 0.05 * i
            if hub.isInside(V(rr * cos(radians(a)), rr * sin(radians(a)), z), 1e-4):
                top = z
                break
        print("block at %d deg r %.1f: top z %s" % (a, rr, top))
print("t %.0f" % (time.time() - t0))
