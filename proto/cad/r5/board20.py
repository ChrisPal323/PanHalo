"""The released board 20 (pcb/r5_board) as solids for the R5 model: plate from the released STEP (outline and holes), parts drawn at
their places from placement.json, socket from the maker's STEP. Frame of the model; z_top = top face of the board."""
import json, os, sys
import cadquery as cq
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "p1"))
import board_models as B                                                              # noqa: E402
PCB = os.path.normpath(os.path.join(HERE, "..", "..", "pcb", "r5_board"))
V, O, Z = cq.Vector, cq.Vector(0, 0, 0), cq.Vector(0, 0, 1)
TURN = {"SOT-23": -90, "SOT-23-6": -90, "ESP32-C3-MINI-1": -90}                        # drawn body -> footprint at 0 degrees


def _led():
    return B.chip2(1.6, 0.8, 0.6, B.LED_BODY, 0.3) + [(B._box(-0.45, 0.45, -0.35, 0.35, 0.6, 0.72), B.LENS["WHITE"])]


OWN = {"LED_0603_1608Metric": _led,
       "D_SMF": lambda: [(B._box(-1.4, 1.4, -0.9, 0.9, 0.05, 1.0), B.CHIP), (B._box(-1.41, -0.9, -0.9, 0.9, 1.0, 1.02), B.TIN),
                         (B._box(-1.9, -1.4, -0.5, 0.5, 0, 0.3), B.TIN), (B._box(1.4, 1.9, -0.5, 0.5, 0, 0.3), B.TIN)],
       "L_Changjiang_FTC252012S": lambda: B.chip2(2.5, 2.0, 1.2, B.IND_GREY, 0.45),
       "L_Changjiang_FNR3015S": lambda: B.chip2(3.0, 3.0, 1.5, B.IND_GREY, 0.6),
       "L_Changjiang_FNR4020S": lambda: B.chip2(4.0, 4.0, 2.0, B.IND_GREY, 0.8),          # board revision 4: L3
       "WSON-8-1EP_2x2mm_P0.5mm_EP0.9x1.6mm": lambda: B.nolead(2.0, 2.0, 0.8, 4, 0)}


def plate(z_top, t=1.0):
    st = cq.importers.importStep(os.path.join(PCB, "fab", "P1_R5_board20.step")).val()
    s = max(st.Solids(), key=lambda q: q.BoundingBox().xlen)
    f = max(s.Faces(), key=lambda q: q.Area() * (q.normalAt().z > 0.9))
    dx, dy = json.load(open(os.path.join(PCB, "placement.json")))["board"]["step_origin_in_model_frame"]
    holes = [w for w in f.innerWires() if w.BoundingBox().xlen > 1.0]                   # leaves the vias out
    z = f.Center().z
    p = cq.Solid.extrudeLinear(f.outerWire(), holes, V(0, 0, -t)).translate(V(dx, dy, z_top - z))
    return p, len(holes)


def parts(z_top):
    """{colour: [solids]}, and the socket's own solids are in it too"""
    out, n = {}, 0

    def put(pieces, x, y, r):
        for s, c in pieces:
            out.setdefault(tuple(c), []).append(s.rotate(O, Z, r).translate(V(x, y, z_top)))
    for p in json.load(open(os.path.join(PCB, "placement.json")))["parts"]:
        fp = p["footprint"]
        if fp.startswith("TestPoint"):
            put([(B._cyl(0.5, -0.03, 0.01), B.GOLD)], p["x"], p["y"], 0)
        elif fp == "MotorPads_3":
            continue
        elif not p["fitted"]:
            continue
        elif fp.startswith("USB_C"):
            s = cq.importers.importStep(os.path.join(PCB, "lib", "3d", fp + ".step")).val().Solids()[0]
            tongue = s.intersect(B._box(-3.6, 3.6, 0.3, 5.5, 0.78 - 0.5, 0.78 + 0.5))
            put([(s.cut(tongue), B.CAN)] + ([(tongue, B.CHIP)] if tongue.Volume() > 0.5 else []), p["x"], p["y"], p["rotation"])
            n += 1
        else:
            pcs = OWN[fp]() if fp in OWN else B.PKG[fp][0](p["value"])
            b = p["body"]
            put(pcs, b["centre_x"], b["centre_y"], p["rotation"] + TURN.get(fp, 0))
            n += 1
    return out, n
