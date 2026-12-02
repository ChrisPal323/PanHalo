"""P-rim check, scratch: printed dome against r4 neighbours read from out/r4_wip/*.step (the r4 round-trip exports, assembled frame):
overlap and distance, compared with the r4 glass's distance to the same part."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sect import P1, load  # noqa
import cadquery as cq  # noqa
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa
def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped); d.Perform(); return d.Value()
W = os.path.join(P1, "out", "r4_wip")
dome = load("M-D01_dome")
glass = cq.importers.importStep(os.path.join(W, "P1_M-D01_glass-dome_r4wip.step")).val() if os.path.exists(os.path.join(W, "P1_M-D01_glass-dome_r4wip.step")) else None
if glass is None:
    import lid_glass; glass = lid_glass.build()[0][0].shape
for f in sys.argv[1:]:
    s = cq.importers.importStep(os.path.join(W, f)).val()
    bb = s.BoundingBox()
    o = dome.intersect(s).Volume()
    print("%-40s z %.1f..%.1f  overlap with dome %.3f  dist dome %.3f  dist r4 glass %.3f" % (f, bb.zmin, bb.zmax, o, dist(dome, s), dist(glass, s)), flush=True)
