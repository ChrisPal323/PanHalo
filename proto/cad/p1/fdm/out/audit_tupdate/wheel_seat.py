"""T-update: the wheel's screw seats on the released solid: hole width along x at a few heights (ruling 71: cone dia 3.6 -> pass 2.2)."""
import cadquery as cq
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
s = TopoDS_Shape(); BRepTools.Read_s(s, "fdm/out/brep/M-FW02_fan-wheel.brep", BRep_Builder()); w = cq.Shape.cast(s)
for z in (13.45, 13.65, 13.95, 14.25, 14.35):
    runs, prev, start = [], None, None
    for i in range(0, 1601):
        x = -8.0 + i * 0.01
        ins = w.isInside(cq.Vector(x, 0, z), 0.002)
        if prev is not None and ins != prev:
            runs.append(round(x, 2))
        prev = ins
    print("z %.2f solid/empty changes along x (y 0):" % z, runs)
