"""P-rim check, scratch: the printed dome against the r4 parts under and over it (cartridge, nozzle ring, basket, lower drum):
overlap, distance, and the same for the r4 glass (so the change made by the dome is seen)."""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sect import P1, load  # noqa: E402

from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402

T0 = time.time()


def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    return d.Value()


dome = load("M-D01_dome")
mods = sys.argv[1:] or ["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"]
from review.r4_tools import build  # noqa: E402

parts, _ = build(mods)
print("[%.0f s] built %d parts of %s" % (time.time() - T0, len(parts), mods), flush=True)
glass = [p for p in parts if p.pn == "M-D01"][0].shape
for p in parts:
    if p.shape is None or p.pn in ("M-D01",) or p.pn.startswith("KO-"):
        continue
    try:
        o = dome.intersect(p.shape).Volume()
        dd = dist(dome, p.shape)
        dg = dist(glass, p.shape)
        flag = "  <-- CHANGED" if (o > 0.01 or abs(dd - dg) > 0.01) else ""
        print("  %-12s %-24s overlap %8.3f  dist dome %7.3f  dist r4 glass %7.3f%s" % (p.pn, p.name[:24], o, dd, dg, flag), flush=True)
    except Exception as e:  # noqa
        print("  %-12s %-24s failed %s" % (p.pn, p.name, e))
print("[%.0f s] done" % (time.time() - T0))
