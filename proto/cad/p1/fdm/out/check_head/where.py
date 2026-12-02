"""P-head check: where are the tray/board overlap, the extra material in the posts zone, and the neck's bore under the tongue."""
import os
import sys
from math import atan2, degrees, hypot

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import box, compound, cylinder  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
BR = os.path.join(P1, "fdm", "out", "brep")
ld = lambda k: cq.Shape.importBrep(os.path.join(BR, k + ".brep"))  # noqa: E731
base, tray = ld("M-G01_head-base"), ld("M-G06_light-tray")
import boards  # noqa: E402
hb = next(p for p in boards.build()[0] if p.name == "head-board")
for s in hb.subs:
    c = tray.intersect(s["shape"])
    v = c.Volume() if c.Solids() else 0.0
    if v > 0.0005:
        bb = c.BoundingBox()
        xm, ym = 0.5 * (bb.xmin + bb.xmax), 0.5 * (bb.ymin + bb.ymax)
        print("tray x board part %-30s %.3f mm3 at r %.2f, %.1f deg, z %.2f-%.2f" % (s["name"], v, hypot(xm, ym), degrees(atan2(ym, xm)), bb.zmin, bb.zmax))
from review.r4_tools import build  # noqa: E402
r4, _ = build(["puck_head"])
r4b = next(p.shape for p in r4 if p.name == "head-base")
r4t = next(p.shape for p in r4 if p.name == "light-tray")
x = 24.7
d = base.intersect(cylinder(5.0, 38.5, 51.5).translate(V(x, x, 0))).cut(r4b)
for s in d.Solids():
    bb = s.BoundingBox()
    print("posts zone extra: %.2f mm3 x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f" % (s.Volume(), bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
print("r4 tray x board parts:")
for s in hb.subs:
    c = r4t.intersect(s["shape"])
    v = c.Volume() if c.Solids() else 0.0
    if v > 0.0005:
        print("   r4 tray x %-30s %.3f" % (s["name"], v))
top, _ = build(["puck_top"])
mt = [p for p in top if p.pn == "M-T01"][0].shape
for a in (178.0, 185.0, 195.0, 205.0, 215.0):
    p = mt.rotate(O, Z, -a).intersect(box(20.0, 40.0, -0.02, 0.02, 36.9, 36.98))
    print("drum top at z 36.94 along r at %.0f deg:" % a, sorted((round(q.BoundingBox().xmin, 2), round(q.BoundingBox().xmax, 2)) for q in p.Solids()))
# closest points between the cap (and its small parts) and the base (lands cut out) on the path
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402
from lib import sector  # noqa: E402
cap = ld("M-G02_head-cap")
LE = (75.44, 151.94, 249.94, 326.44)
lz = compound([sector(37.41, 37.9, 39.3, 44.7, a - 1.5, 5.0) for a in LE])
base_nl = base.cut(lz)
for dz, a in ((0.0, -12.0), (0.0, -11.0), (0.0, -9.0), (0.0, -2.5), (0.0, 0.0)):
    m = cap.rotate(O, Z, a).translate(V(0, 0, dz))
    ex = BRepExtrema_DistShapeShape(m.wrapped, base_nl.wrapped)
    ex.Perform()
    out = []
    for i in range(1, min(ex.NbSolution(), 6) + 1):
        p1, p2 = ex.PointOnShape1(i), ex.PointOnShape2(i)
        out.append("(r %.2f, %.1f deg, z %.2f)->(r %.2f, %.1f deg, z %.2f)" % (hypot(p1.X(), p1.Y()), degrees(atan2(p1.Y(), p1.X())), p1.Z(),
                                                                                hypot(p2.X(), p2.Y()), degrees(atan2(p2.Y(), p2.X())), p2.Z()))
    print("cap at dz %.1f a %.1f: distance %.3f  %s" % (dz, a, ex.Value(), "; ".join(out)), flush=True)
