"""P-rim check, scratch: own pictures of the print solids (brep moved by the ops of rim_parts.json): seat ring from below, top ring boss close-up."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sect import P1, load  # noqa
from fdm.tools import apply_ops  # noqa
from review.r4_tools import picture  # noqa
from lib import box  # noqa
rows = {r["pn"] + "_" + r["name"]: r for r in json.load(open(os.path.join(P1, "fdm", "out", "rim_parts.json")))}
grey, orange = (0.62, 0.64, 0.66, 1.0), (0.95, 0.55, 0.1, 1.0)
s = apply_ops(load("M-D02_seat-ring"), [tuple(o) for o in rows["M-D02_seat-ring"]["ops"]])
piece = s.intersect(box(100, 170, -40, 60, -1, 20))
picture([(piece, grey)], os.path.join(HERE, "seat_below.png"), -55, -100, "M-D02 seat ring in print position, seen from below (bed face): counterbores", below=True)
picture([(piece, grey)], os.path.join(HERE, "seat_above.png"), 40, -100, "M-D02 seat ring in print position, from above: bays, pads, stop webs")
t = apply_ops(load("M-D05_top-ring"), [tuple(o) for o in rows["M-D05_top-ring"]["ops"]])
piece = t.intersect(box(100, 170, -40, 60, -1, 20))
picture([(piece, grey)], os.path.join(HERE, "top_bosses.png"), 35, -100, "M-D05 top ring in print position: bosses up")
print("ok")
