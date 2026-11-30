"""Turn of the 3-lead transistors (SOT-23, SC-70): direction from the middle of pads 1-2 to pad 3 (KiCad board file) against
the drawn lone lead. Also pin 1 of a few connectors against the outline notes (to prove the KiCad -> CAD transform).
    cd proto/cad/p1 && python3 ../../docs/r4/check/boards/v_boards_pins3.py"""
import os, sys
from math import atan2, degrees
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v_boards_pins_lib import PCB, footprints, world, BM, boards  # noqa
for b, (d, fn) in PCB.items():
    fps = footprints(os.path.join(BM.PCB, d, fn))
    for ref in {"E1": ["J5", "J2", "J3"], "E2": ["J4", "J5", "J1"]}[b]:
        f = fps[ref]
        p1 = [q for q in f["pads"] if q[0] == "1"]
        wx, wy = world(f, p1[0][1], p1[0][2])
        print(b, ref, f["layer"], "rot", f["rot"], "pin 1 in CAD (%.2f, %.2f)" % (wx - 50, 50 - wy))
    p = boards.head_board() if b == "E1" else boards.fan_board()
    for s in p.subs[1:]:
        i = s["info"]
        if i["fp"] not in ("SOT-23", "SOT-323_SC-70"):
            continue
        f = fps[i["ref"]]
        pads = {n: world(f, px, py) for n, px, py in f["pads"]}
        p12 = ((pads["1"][0] + pads["2"][0]) / 2 - 50, 50 - (pads["1"][1] + pads["2"][1]) / 2)
        p3 = (pads["3"][0] - 50, 50 - pads["3"][1])
        true_dir = degrees(atan2(p3[1] - p12[1], p3[0] - p12[0]))
        leads = [x.Center() for x, c in s["pieces"][1:] if c == BM.TIN]
        lone = max(leads, key=lambda L: min(((L.x - M.x) ** 2 + (L.y - M.y) ** 2) for M in leads if M is not L))
        pair = [L for L in leads if L is not lone]
        mid = ((pair[0].x + pair[1].x) / 2, (pair[0].y + pair[1].y) / 2)
        drawn_dir = degrees(atan2(lone.y - mid[1], lone.x - mid[0]))
        err = (drawn_dir - true_dir + 180) % 360 - 180
        print("%s %-4s %-14s %-6s CPL rot %6.1f  pads 1-2 -> 3 points %4.0f deg, drawn %4.0f deg: error %4.0f deg" % (b, i["ref"], i["fp"], i["face"], f["rot"], true_dir, drawn_dir, err))
