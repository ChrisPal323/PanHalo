#!/usr/bin/env python3
"""python3 for_cad.py: copy the board's STEP to proto/pcb/for_cad/ and write the outline, holes, connectors and
tallest parts as text for the CAD job (from reports/board_dump.json and the check_layout height table)."""
import json
import math
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0]]
import check_layout as CL  # noqa: E402  (runs the layout checks too)

OUT = os.path.join(HERE, "..", "for_cad")
os.makedirs(OUT, exist_ok=True)
step = os.path.join(HERE, "fab", "P1_M-E01_head-board.step")
if os.path.exists(step):
    shutil.copy(step, os.path.join(OUT, "P1_M-E01_head-board.step"))
P = CL.P
L = ["M-E01 head board, revision 2 (28 Nov 2026): mechanical summary for the CAD job",
     "Frame: design definition 5.2 (mm from the board centre, +x right, +y = back of the head, seen from above).",
     "STEP file P1_M-E01_head-board.step: origin at the outline box's bottom-left corner, so the board centre is at",
     "STEP (37.3, 37.3). STEP z = 0 is the underside of KiCad's board body, which is the dielectric only (0.91 mm):",
     "top-face parts stand on z 0.91, underside parts hang below z 0 (lowest z -5.59, J1). The real board is 1.0 mm",
     "(+-10 %) with copper and mask: in the head its underside is at z 50.9 and its top face at z 51.9.",
     "The STEP's box is 75.25 long in y because the USB-C mouth stands 0.7 beyond the board edge at +y.",
     "", "OUTLINE: circle dia 74.6 centred (0, 0).",
     "SLOTS (cap tabs): 3.4 wide, from r 23.1 to r 26.5, centred on 90, 210 and 330 degrees; corners R0.5.",
     "HOLES: 4 x dia 2.4 plain, at (24.7, 24.7), (-24.7, 24.7), (-24.7, -24.7), (24.7, -24.7); no copper within r 1.9.",
     "", "UNDERSIDE PARTS (body box x0..x1, y0..y1, height below the board; mating):"]
MATE = {"J1": "PH plug enters from -y (mouth at y -29.75)", "J2": "wires enter from +x at x -6.1 (pole 1 + at y 24.15)",
        "J3": "wires enter from -x at x +6.1 (pole 1 + at y 28.15)", "J4": "USB-C plug from +y (mouth at y 38.0)",
        "J5": "PicoBlade plug from BELOW (vertical socket); pin 1 at (10.44, -31.42)", "U1": "antenna at x -10.9..-5.5",
        "BZ1": "sound hole downward"}
for ref in ("U1", "J1", "J2", "J3", "J4", "J5", "BZ1", "D20", "U5", "U7", "RT2", "TH1"):
    f = P[ref]["fab"] or P[ref]["crt"]
    xs, ys = [x for x, y in f], [y for x, y in f]
    s = 0.05 if P[ref]["fab"] else 0.0
    if ref in ("J2", "J3"):              # the fab layer's wire-entry arrow is not body: WAGO body 13.10 x 7.90
        cx = P[ref]["xy"][0]
        xs = [cx - 6.55 - s, cx + 6.55 + s]
    L.append(f"  {ref:4s} {P[ref]['value'][:24]:24s} x {min(xs) + s:7.2f}..{max(xs) - s:7.2f}  y {min(ys) + s:7.2f}..{max(ys) - s:7.2f}"
             f"  h {CL.height(P[ref]['fpid']):4.2f}  {MATE.get(ref, '')}")
L.append("")
for side, name in (("F", "TOP FACE"), ("B", "UNDERSIDE")):
    hs = sorted(((CL.height(p["fpid"]), r) for r, p in P.items() if p["side"] == side), reverse=True)[:6]
    L.append(f"TALLEST ON THE {name}: " + ", ".join(f"{r} {h:.2f}" for h, r in hs))
L += ["Top face: nothing over 1.1 mm except SW1 (1.5) at (0, 0); LEDs 0.8 at r 36.1.",
      "Underside over the pack (|y| < 21.9): only RT2 (18, -2) and TH1 (18, 2), 0402, 0.4 mm.",
      "Keep metal away from the antenna: x -14.3..-5.5, y < -21.9 (the module's antenna end and its keep-out).",
      ""]
open(os.path.join(OUT, "P1_M-E01_head-board_outline.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
