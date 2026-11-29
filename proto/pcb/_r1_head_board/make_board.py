"""PanHalo P1 head board M-E01, revision B: build P1_M-E01_head-board.kicad_pcb from the schematic's netlist.

Run inside the KiCad chroot after make_schematic.py and the netlist export:
    kicad-cli sch export netlist --format kicadsexpr -o P1_M-E01_head-board.net P1_M-E01_head-board.kicad_sch
    kpython make_board.py                 (PANHALO_E1_STAGE=place stops after placement, for a look)

Board: 4 copper layers (F.Cu signals and ground pour; In1.Cu solid ground plane; In2.Cu signals + a +3V3 filler pour;
B.Cu signals, battery-path pours and ground pour), 1.6 mm FR-4, parts on both sides (JLC Standard assembly).
Outline: a disc of 82.0 mm with a flat at y +40.6 for the USB-C (INTERFACES section 3).
Steps: outline, placement (placement.py), checks of the parts whose direction matters, then routing.py:
keep-outs, scripted power copper, ground and +3V3 fan-out vias, Freerouting for the signal nets, pours.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
import pcbnew  # noqa: E402
from kicadgen import kipcb  # noqa: E402
from kicadgen.kipcb import BoardBuilder  # noqa: E402
from placement import P, USB_Y, J1_PIN1, J2_PIN1, MODULE  # noqa: E402

kipcb.PROJECT_LIBS["e1_head"] = os.path.join(HERE, "lib", "e1_head.pretty")
NAME = "P1_M-E01_head-board"
STAGE = os.environ.get("PANHALO_E1_STAGE", "full")
CX, CY = 150.0, 150.0          # page position of the board centre
R_BOARD = 41.0
Y_FLAT = 40.6
X_FLAT = math.sqrt(R_BOARD ** 2 - Y_FLAT ** 2)
DNP = {"R24"}                  # fitted only with the TPS63000 second source


def page(x, y):
    return pcbnew.VECTOR2I(pcbnew.FromMM(CX + x), pcbnew.FromMM(CY - y))


def cad(v):
    return (pcbnew.ToMM(v.x) - CX, CY - pcbnew.ToMM(v.y))


bb = BoardBuilder(os.path.join(HERE, NAME + ".kicad_pcb"), NAME + ".kicad_sch",
                  title="PanHalo P1 head board M-E01", rev="B", date="2026-11-27", company="PanHalo", layers=4)
comps, nets = bb.load_netlist(os.path.join(HERE, NAME + ".net"))
board = bb.board
# inner layers are planes (Freerouting does not route on them)
board.SetLayerType(pcbnew.In1_Cu, pcbnew.LT_POWER)
board.SetLayerType(pcbnew.In2_Cu, pcbnew.LT_SIGNAL)   # rev B2: a third signal layer
board.SetLayerName(pcbnew.In1_Cu, "In1.Cu")
board.SetLayerName(pcbnew.In2_Cu, "In2.Cu")

# ---- outline: the Ø82 disc with the flat at y +40.6; drill/place origin at the bottom-left of its box
arc = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_ARC)
arc.SetArcGeometry(page(X_FLAT, Y_FLAT), page(0.0, -R_BOARD), page(-X_FLAT, Y_FLAT))
arc.SetLayer(pcbnew.Edge_Cuts)
arc.SetWidth(pcbnew.FromMM(0.1))
board.Add(arc)
flat = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT)
flat.SetStart(page(-X_FLAT, Y_FLAT))
flat.SetEnd(page(X_FLAT, Y_FLAT))
flat.SetLayer(pcbnew.Edge_Cuts)
flat.SetWidth(pcbnew.FromMM(0.1))
board.Add(flat)
bb.outline = (CX - R_BOARD, CY - Y_FLAT, CX + R_BOARD, CY + R_BOARD)
board.GetDesignSettings().SetAuxOrigin(page(-R_BOARD, -R_BOARD))

# ---- placement
missing = sorted(set(bb.fps) - set(P))
if missing:
    raise SystemExit(f"no placement for: {missing}")
for ref, (x, y, rot, side) in P.items():
    fp = bb.fps[ref]
    fp.SetPosition(page(x, y))
    fp.SetOrientationDegrees(rot)
    if side == "B":
        fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
for ref in DNP:
    bb.fps[ref].SetDNP(True)
    bb.fps[ref].SetExcludedFromBOM(True)
    bb.fps[ref].SetExcludedFromPosFiles(True)


def pad_xy(ref, num):
    ps = [p for p in bb.fps[ref].Pads() if p.GetNumber() == str(num)]
    return cad(ps[0].GetPosition())


def fab_box(ref):
    """The part's fabrication-layer outline box in the CAD frame (its body)."""
    fp = bb.fps[ref]
    lay = pcbnew.B_Fab if fp.GetLayer() == pcbnew.B_Cu else pcbnew.F_Fab
    xs, ys = [], []
    for g in fp.GraphicalItems():
        if g.GetLayer() == lay:
            bx = g.GetBoundingBox()
            for v in (bx.GetOrigin(), bx.GetEnd()):
                x, y = cad(v)
                xs.append(x)
                ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)


# ---- direction checks (the parts whose orientation matters mechanically or electrically)
errs = []
jx = [pad_xy("J2", n) for n in range(1, 13)]
if not all(jx[i][0] > jx[i + 1][0] for i in range(11)) or abs(jx[0][0] - J2_PIN1[0]) > 0.01 \
        or any(abs(p[1] - J2_PIN1[1]) > 0.01 for p in jx):
    errs.append(f"J2 pins not from pin 1 at {J2_PIN1} toward -x: {jx}")
j2b = fab_box("J2")
if not (j2b[1] < J2_PIN1[1] - 3.0 and j2b[3] < J2_PIN1[1] + 2.6):
    errs.append(f"J2 body's deep side should face -y: fab box {j2b}")
a6 = pad_xy("J4", "A6")
j4 = fab_box("J4")
if not (a6[1] < USB_Y - 3.5 and abs(j4[3] - 41.10) < 0.05):
    errs.append(f"J4: contacts should be at the rear (A6 at {a6}) and the mouth at y 41.10 (fab box {j4})")
p1, p2 = pad_xy("J1", 1), pad_xy("J1", 2)
j1b = fab_box("J1")
if not (abs(p1[0] - J1_PIN1[0]) < 0.01 and abs(p1[1] - J1_PIN1[1]) < 0.01 and abs(p2[0] - p1[0]) < 0.01
        and p2[1] > p1[1] + 3.7 and j1b[0] < p1[0] - 8.0 and j1b[2] < p1[0] + 3.0):
    errs.append(f"J1: pin 1 {p1}, pin 2 {p2}, body {j1b}: expected pins along +y, body (mating face) toward -x")
u1p1, u1p18 = pad_xy("U1", 1), pad_xy("U1", 18)
u1b = fab_box("U1")
if not (u1p1[0] < 0 and u1p18[0] > 0 and abs(u1b[1] - (-39.60)) < 0.1 and abs(u1b[3] - (-19.50)) < 0.1):
    errs.append(f"U1: pin 1 {u1p1}, pin 18 {u1p18}, body {u1b}: expected antenna end at y -39.6")
if errs:
    raise SystemExit("placement direction checks failed:\n  " + "\n  ".join(errs))
print("direction checks: J1, J2, J4, U1 as intended")
print(f"  J1 pins {p1} {p2}; J2 pin 1 {jx[0]}, pin 12 {jx[11]}; J4 A6 {a6}; U1 pin 1 {u1p1}, pin 18 {u1p18}")

if STAGE == "place":
    bb.save()
    print("placement saved:", bb.pcb_path)
    sys.exit(0)

import routing  # noqa: E402  (keep-outs, power copper, fan-out vias, autorouting, pours)
routing.run(bb, page, cad, pad_xy, HERE)
