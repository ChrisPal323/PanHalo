"""T-update: where the plunger holes of the lower drum open (assembled frame), and the plug's place."""
import math, cadquery as cq
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
def load(p):
    s = TopoDS_Shape(); BRepTools.Read_s(s, p, BRep_Builder()); return cq.Shape.cast(s)
d = load("fdm/out/brep/M-FW01_lower-drum.brep")
pl = load("fdm/out/brep/M-F04_plunger-plugs.brep")
bb = d.BoundingBox(); print("drum z %.2f..%.2f" % (bb.zmin, bb.zmax))
for s in pl.Solids():
    b = s.BoundingBox(); x, y = (b.xmin + b.xmax) / 2, (b.ymin + b.ymax) / 2
    print("plug at r %.2f ang %.1f z %.2f..%.2f" % (math.hypot(x, y), math.degrees(math.atan2(y, x)) % 360, b.zmin, b.zmax))
    # vertical probe along the hole axis: solid / empty along z
    prev = None; out = []
    for i in range(0, 200):
        z = 0.0 + i * 0.1
        inside = d.isInside(cq.Vector(x, y, z), 0.01)
        if inside != prev: out.append((round(z, 1), inside)); prev = inside
    print("  on axis (z, solid?):", out)
    # ring at r 2.5 round the axis: where the boss's wall is
    prev = None; out = []
    for i in range(0, 200):
        z = i * 0.1
        inside = d.isInside(cq.Vector(x + 2.5, y, z), 0.01)
        if inside != prev: out.append((round(z, 1), inside)); prev = inside
    print("  at 2.5 off axis (z, solid?):", out)
