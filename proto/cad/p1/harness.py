"""PanHalo P1 - the wiring that is not on a board [brief 10.12: "one six-wire cable plus two supply wires between the two
boards; nothing else is wired"; the motor's leads are drawn with the motor in puck_fan]:
  BP-54  six-wire ready-made PicoBlade cable, 100 mm: fan board E2-J4 (top face) up through the head floor's front kidney
         slot to the head board's vertical socket E1-J5 (plug from below)
  BP-55  two 22 AWG silicone supply wires, 140 mm: head board E1-J3 (FAN SUPPLY) down through the back kidney slot to the
         fan board's E2-J2
  BP-52  the Jauch pack's two 70 mm wires (part of the pack): from the pack's -x end at x -20.5 (the pack lies wire end at -x, pocket centred x +6.5), up over the end stop, along y +20 to
         the head board's E1-J2 (PACK WIRES, entries from +x at x -6.1)
Paths are polylines along the real routes at the cables' resting places (the slack that lets the head board be lifted
on its cables is folded and not drawn). Lengths are estimates [est.]; puck_checks compares them with the bought lengths.
Source: architecture r2 3.8, 5.5; head-board outline note (E1-J2, J3, J5); fan-board outline note (E2-J2, J4); R7 8.3.
"""
import os
import sys
from math import sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bought.connectors import WIRE28, cable_path  # noqa: E402
from lib import Part, box, compound  # noqa: E402

# r4 (full run 1 Dec, docs/r4/FULL_CHECKS_r4.md row 11): the J5 plug and the cable's end were drawn on x 8.44, 0.25 off the centre of the
# socket's cavity (J5 body x 6.59-10.79, walls 0.2, cavity x 6.79-10.59, centre 8.69 on the board model), so the plug's side stood in the
# socket's -x wall (0.570 mm3, r4_checks_boards BRD-51-E1). Plug and cable end are now on the cavity's centre: 0.05 clear a side.
J5_X = 8.69
HEAD = [(3.8, -22.4, 35.0), (3.8, -23.6, 37.0), (3.8, -23.6, 40.5), (6.0, -26.0, 42.5), (J5_X, -28.3, 43.0)]   # from the J4 plug's wire tail to the J5 plug
SUPPLY = {"+": [(-2.1, 21.0, 33.85), (-2.1, 22.5, 35.5), (2.4, 23.0, 38.0), (2.4, 23.0, 45.5), (6.1, 28.15, 48.65)],
          "-": [(1.9, 21.0, 33.85), (1.9, 22.5, 35.5), (4.6, 22.6, 38.0), (4.6, 22.6, 46.0), (6.1, 24.15, 48.65)]}
# pack wires leave the pack's -x end at mid-thickness (z 44.8, est.), rise over the end stop, run in the corridor y 18.5-21
# between the pack (y <= 17.25) and the terminals (y >= 22.2) under the head board, and turn into E1-J2 from +x
PACK = {"+": [(-21.2, 1.2, 44.8), (-22.6, 1.2, 46.4), (-22.6, 20.6, 47.4), (-4.2, 20.6, 47.4), (-4.2, 24.15, 48.4), (-6.1, 24.15, 48.4)],
        "-": [(-21.2, -1.2, 44.8), (-23.9, -1.2, 46.0), (-23.9, 19.0, 46.0), (-3.0, 27.0, 45.2), (-2.4, 28.15, 47.0), (-4.0, 28.15, 48.4),
              (-6.1, 28.15, 48.4)]}
# [REVIEW R-2] the - wire is drawn on its shortest route: from the pack's corner diagonally UNDER J2's body (J2's underside at
# z 46.4, the wire's top at 45.8) to the gap between J2 and J3, then up and back into its entry. The old route (58.1 mm) ran
# round J2 and left 4.9 mm with a 7 mm strip and none with the 16 mm folded strip of brief 10.11 item 3.
# [REVIEW R-1; brief 10.13 item 1] the 30 mm wire link in the fan board's J3 (thermostat terminal, poles at x -12.75 and
# -8.75, entries facing +y at y -3.40): 22 AWG silicone, 8 mm stripped at each end, a U of R 2 lying on the board's top face.
LINK_J3 = [(-12.75, -3.40, 33.85), (-12.75, -0.60, 33.85), (-11.6, 1.40, 33.85), (-9.9, 1.40, 33.85), (-8.75, -0.60, 33.85), (-8.75, -3.40, 33.85)]
LINK_STRIP = 8.0
PACK_STRIP = 7.0      # WAGO 2060 strip length 6-7 mm [datasheet]; 16 folded double for wire thinner than 24 AWG [brief 10.11 item 3]
W22 = dict(od=1.7, R=3.0)
J3_FACE_X = 6.1       # head board E1-J3: the face of its body with the two entries (board model)
W24 = dict(od=1.2, R=3.0)
LENGTHS = {}


def _short_of_face(pts, r, face_x=J3_FACE_X, clear=0.02):
    """r4 (full run 1 Dec, docs/r4/FULL_CHECKS_r4.md row 11): a supply wire's last run reaches J3 obliquely, so its square-cut end at
    the entry point put 0.351 / 0.546 mm3 of insulation inside J3's body (r4_checks_boards BRD-51-E1). The drawn wire now ends where
    its end disc is 0.02 short of the body's face (the stripped end, not drawn, goes on into the entry). Returns the points and the
    length cut off; the length estimate keeps it (counted to the entry, as before)."""
    a, b = pts[-2], pts[-1]
    d = [b[i] - a[i] for i in range(3)]
    ln = sqrt(sum(c * c for c in d))
    u = [c / ln for c in d]
    t = (b[0] + r * sqrt(1.0 - u[0] ** 2) - (face_x - clear)) / u[0]
    return pts[:-1] + [tuple(b[i] - t * u[i] for i in range(3))], t


def build(Pp=None):
    hc, lh = cable_path(HEAD, n=1, wire=dict(od=2.4, R=2.0))          # the six loose 28 AWG wires as a bundle dia 2.4 (est.)
    lh += 2.5 + 3.5                                                  # the wire tail drawn with the J4 plug, and the J5 plug's own length
    plug5 = box(J5_X - 1.85, J5_X + 1.85, -34.0, -22.6, 43.0, 46.45)  # J5's mated plug (3.7 wide, est.) 0.25 up into the socket's cavity
    hc = compound([hc, plug5])
    LENGTHS["head cable 6-ct"] = lh
    sw = []
    for k, pts in SUPPLY.items():
        pts_drawn, cut = _short_of_face(pts, W22["od"] / 2)
        s, ln = cable_path(pts_drawn, n=1, wire=W22)
        sw.append(s)
        LENGTHS["supply wire %s" % k] = ln + cut
    pw = []
    for k, pts in PACK.items():
        s, ln = cable_path(pts, n=1, wire=W24)
        pw.append(s)
        LENGTHS["pack wire %s" % k] = ln
    lk, ll = cable_path(LINK_J3, n=1, wire=W22)
    LENGTHS["J3 wire link"] = ll
    parts = [
        Part("BP-54", "head-cable", "Six-wire ready-made PicoBlade cable 100 mm (28 AWG): fan board J4 to head board J5, up the front kidney slot",
             "board", "BOUGHT", "Molex 15134 class, 28 AWG", shape=hc, fixed_mass=1.2, asm_step="B5", asm_with="cables", level="envelope",
             owner="puck", bought=True, unconfirmed=["ready-made cable pin order (brief 10.11 item 5: meter check before use)"]),
        Part("BP-55", "supply-wires", "Two 22 AWG silicone wires, red and black, 140 mm: head board J3 to fan board J2, up the back kidney slot",
             "board", "BOUGHT", "22 AWG silicone wire", shape=compound(sw), fixed_mass=2 * 0.14 * 5.0, asm_step="B5", asm_with="cables",
             level="envelope", owner="puck", bought=True),
        Part("BP-52", "pack-wires", "The Jauch pack's two 70 mm wires to the head board's push-in terminal J2 (part of the pack; mass in the pack)",
             "puck", "BOUGHT", "pack wires", shape=compound(pw), fixed_mass=0.0, asm_step="C3", asm_with="cables", level="envelope",
             owner="puck", bought=True, unconfirmed=["pack wire gauge (brief 10.11 item 3)", "lead exit position on the pack end (est.)"]),
        Part("BP-55", "J3-wire-link", "30 mm of the 22 AWG supply wire, 8 mm stripped each end, as a U link in the fan board's J3 [REVIEW R-1; brief 10.13 item 1]",
             "board", "BOUGHT", "22 AWG silicone wire", shape=lk, fixed_mass=0.15, asm_step="B4", asm_with="fan", level="envelope",
             owner="puck", bought=True),
    ]
    return parts, dict(lengths=dict(LENGTHS))


if __name__ == "__main__":
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        print(p.pn, p.name, p.shape.isValid(), round(bb.zmin, 2), round(bb.zmax, 2))
    print({k: round(v, 1) for k, v in D["lengths"].items()})
