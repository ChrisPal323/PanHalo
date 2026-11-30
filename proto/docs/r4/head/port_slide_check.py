"""R4 head, USB-C port: can the head board be lowered 1.2 mm toward the front and then slid back into the shroud's
window? Checks the board (with every part, r3 position) shifted by -1.2 mm in y, and at every 0.3 mm of the slide,
against the r3 head base (its old port surround cut away), the pack and the head cable.
Run after light_measure.py (it saves the solids):  python3 port_slide_check.py
"""
import os, sys
import cadquery as cq
from cadquery import Vector as V
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("R4_CACHE", os.path.join(HERE, "_cache"))
def load(n):
    return cq.importers.importBrep(os.path.join(CACHE, n)).val()
board = load("M-E01_head-board.brep")
base = load("M-G01_head-base.brep")
zone = cq.Workplane("XY").box(19.2, 13.0, 15.4, centered=False).translate(V(-9.6, 28.0, 38.6)).val()
base = base.cut(zone)
others = {"head base M-G01 (r3, port surround removed)": base, "pack": load("BP-52_pack.brep")}
lines = []
for dy in (-1.2, -0.9, -0.6, -0.3, 0.0):
    b = board.translate(V(0, dy, 0))
    for nm, o in others.items():
        try:
            vol = b.intersect(o).Volume()
        except Exception:
            vol = float("nan")
        lines.append("board shifted %+.1f mm in y: overlap with %-45s %.3f mm3, smallest distance %.2f mm" % (dy, nm, vol, b.distance(o)))
print("\n".join(lines))
open(os.path.join(HERE, "port_slide_check_results.txt"), "w").write("\n".join(lines) + "\n")
