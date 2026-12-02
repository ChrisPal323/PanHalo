"""P-cart check: where the cap is nearest the printed hub and the nut's ring bore.  python3 fdm/out/check_cart/near.py"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..")); sys.path.insert(0, P1)
import cadquery as cq
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from lib import ring
B = os.path.join(P1, "fdm", "out", "brep")
cap = cq.Shape.importBrep(os.path.join(B, "M-C01_cartridge-cap.brep"))
for n in ("M-H01_hub", "M-H02_clamp-nut"):
    o = cq.Shape.importBrep(os.path.join(B, n + ".brep"))
    for zz in ((-14, -8), (-8, 9)):
        c = cap.intersect(ring(33.0, 36.0, zz[0], zz[1]))
        d = BRepExtrema_DistShapeShape(c.wrapped, o.wrapped); d.Perform()
        p1, p2 = d.PointOnShape1(1), d.PointOnShape2(1)
        print("%s, cap chimney z %s: nearest %.3f at cap r %.2f z %.2f -> r %.2f z %.2f" % (n, zz, d.Value(), math.hypot(p1.X(), p1.Y()), p1.Z(), math.hypot(p2.X(), p2.Y()), p2.Z()))
