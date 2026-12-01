"""V-final: can the key reach each screw at its assembly step? Spot check of ten steps of proto/guide/ASSEMBLY.md on the
READ-BACK shapes (cache of vf_readback.py). For every screw (or plunger) of the step: 9 lines (the axis and 8 at 0.6 mm
round it, inside a 2.0 mm key's hexagon) leave the drive end along the direction the key comes from; only the parts that
are fitted before or at that step are present. A line that meets a present part within 100 mm is blocked (part and
distance are listed). Steps and which parts are present follow the guide's order.

    python3 vf_access.py <cache dir>       -> vf_access.txt (here)
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vf_rays import Scene, load, solids  # noqa: E402
from OCP.BRepBndLib import BRepBndLib  # noqa: E402
from OCP.Bnd import Bnd_Box  # noqa: E402

RIM = ("M-D0", "S2 ", "S3 ")
LOWER_HUB = RIM + ("S1 ", "M-H0", "G1 ", "G2 ", "G6 ", "S7 ")
FAN = ("M-FW02", "M-FW03", "M-FW05", "BP-59 clamp", "BP-59 cup", "BP-50 fan motor", "BP-50 motor leads")
DRUMTOP = ("M-T01", "BP-70", "BP-42", "M-T02", "BP-59 motor", "BP-30", "E2", "BP-16 fan board", "BP-54 fan board plugs")
LOWDRUM = ("M-FW01", "M-F01", "M-F02", "BP-57 guard", "BP-72", "M-F04", "M-S01", "BP-16 column")
HEAD_BASE = ("M-G01", "M-G09", "M-S02", "BP-57 floor", "BP-16 collar", "BP-71")

STEPS = [
    # (step, target name prefix, key direction, present prefixes)
    ("L8  rim screws from below", "BP-17", (0, 0, -1), RIM + ("BP-17",)),
    ("L12 nut lock screw from below", "BP-50(lid)", (0, 0, -1), LOWER_HUB + ("BP-17", "BP-50(lid)")),
    ("U1  wheel clamp-ring screws from above", "BP-59 clamp", (0, 0, 1), ("M-FW02", "M-FW03", "M-FW05", "BP-59 clamp")),
    ("U2  cup screws from below through the wheel's eye", "BP-59 cup", (0, 0, -1), FAN),
    ("U3  motor screws from above into the base", "BP-59 motor", (0, 0, 1), FAN + ("M-T02", "BP-59 motor")),
    ("U8  fan-board screws from above", "BP-16 fan board", (0, 0, 1), FAN + DRUMTOP),
    ("U12 plungers from above into the lower drum", "BP-72", (0, 0, 1), ("M-FW01", "M-F01", "M-F02", "BP-57 guard", "BP-72")),
    ("U16 column screws from below (caps out)", "BP-16 column", (0, 0, -1), FAN + DRUMTOP + LOWDRUM),
    ("H2  collar screws from above", "BP-16 collar", (0, 0, 1), FAN + DRUMTOP + LOWDRUM + ("M-F05",) + HEAD_BASE),
    ("H5  tray screws from above", "BP-59 tray", (0, 0, 1), FAN + DRUMTOP + LOWDRUM + ("M-F05",) + HEAD_BASE + (
        "BP-56", "BP-57 head", "M-G05", "BP-52", "E1", "M-G06", "BP-59 tray", "BP-54 head", "BP-55")),
]


def main(cache):
    rows = json.load(open(os.path.join(cache, "index.json")))
    L = []
    for step, tgt, d, present in STEPS:
        sel = [r for r in rows if r["name"].startswith(present) and not r["name"].startswith("M-D01")]
        sc = Scene(cache, sel)
        trow = [r for r in rows if r["name"].startswith(tgt)][0]
        res = []
        for k, so in enumerate(solids(load(cache, trow["file"]))):
            b = Bnd_Box()
            BRepBndLib.AddOptimal_s(so, b, True, False)
            x0, y0, z0, x1, y1, z1 = b.Get()
            if z1 - z0 < 1.0:          # washers
                continue
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            z = (z1 + 0.05) if d[2] > 0 else (z0 - 0.05)
            worst = None
            for i in range(9):
                r = 0.0 if i == 0 else 0.6
                a = math.radians(45 * i)
                p = (cx + r * math.cos(a), cy + r * math.sin(a), z)
                w, n, hp = sc.first_hit(p, d, tmax=100.0)
                if n is not None and (worst is None or w < worst[0]):
                    worst = (w, n.split("#")[0])
            res.append("solid %d at (%.1f, %.1f): %s" % (k, cx, cy, "clear 100 mm" if worst is None else "BLOCKED at %.1f mm by %s" % worst))
        L.append("%-50s %s" % (step, " | ".join(res)))
        print(L[-1], flush=True)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_access.txt"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
