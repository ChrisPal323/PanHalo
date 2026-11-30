"""Free height over the head board's top face: tallest top-face parts, and the clearance of each tall part (>= 1.0 mm) and of
the LEDs to the r3 head parts above them (cap, light arcs, button).  cd proto/cad/p1 && python3 ../../docs/r4/check/boards/v_boards_topspace.py"""
import os, sys
P1 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1); os.chdir(P1)
import boards
from review.r4_tools import build
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
h = boards.head_board()
nb, _ = build(["puck_head"])
above = [q for q in nb if q.pn in ("M-G02", "M-G06", "M-G03")]
tall = sorted([s for s in h.subs[1:] if s["info"]["face"] == "top" and s["info"]["top"] >= 0.99], key=lambda s: -s["info"]["top"])
for s in tall:
    i = s["info"]
    ds = []
    for q in above:
        d = BRepExtrema_DistShapeShape(s["shape"].wrapped, q.shape.wrapped); d.Perform()
        ds.append("%s %.3f" % (q.pn, d.Value()))
    print("%-5s %-34s h %.2f at (%.1f, %.1f)  clearance to %s" % (i["ref"], i["fp"][:34], i["top"], i["xy"][0], i["xy"][1], ", ".join(ds)))
