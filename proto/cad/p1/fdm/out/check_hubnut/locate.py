"""P-hubnut check: where are the nut/dome overlap and the hub's flange-top differences against r4."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..")); sys.path.insert(0, P1); os.chdir(P1)
import cadquery as cq
from lib import ring
B = "fdm/out/brep/"
nut = cq.Shape.importBrep(B + "M-H02_clamp-nut.brep"); hub = cq.Shape.importBrep(B + "M-H01_hub.brep"); dome = cq.Shape.importBrep(B + "M-D01_dome.brep")
def show(tag, s):
    for so in s.Solids():
        bb = so.BoundingBox(); c = so.Center()
        rr = [math.hypot(v.X, v.Y) for v in so.Vertices()]
        print(tag, "vol %.3f  r %.2f..%.2f  z %.2f..%.2f  centre angle %.0f" % (so.Volume(), min(rr), max(rr), bb.zmin, bb.zmax, math.degrees(math.atan2(c.y, c.x)) % 360))
show("nut&dome", nut.intersect(dome))
import lid_hub_nut as L
r4n, _ = L.build_nut()
z = ring(43.9, 46.0, -4.0, -0.4)
show("nut-r4 collar zone", nut.intersect(z).cut(r4n))
r4h = L.build_hub().shape
z2 = ring(38.0, 56.0, 0.0, 3.75)
show("r4hub-printed", r4h.intersect(z2).cut(hub))
