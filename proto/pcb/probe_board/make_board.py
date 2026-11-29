"""Probe board M-E04 (PanHalo P1), revision 1: build P1_M-E04_probe-board.kicad_pcb.

Run inside the KiCad chroot after make_schematic.py and the netlist export:
    kicad-cli sch export netlist --format kicadsexpr -o P1_M-E04_probe-board.net P1_M-E04_probe-board.kicad_sch
    kpython make_board.py

Board [DEF 5.4]: body 12.0 x 8.0 with a neck 2.0 wide x 10.0 long from the middle of one short side (22.0 long),
0.8 mm, 2 layers, every part on one face. On the neck nothing but two 0.15 mm tracks, one on each face.
Board frame: x from the neck's tip (0) to the body's free end (22), y across. KiCad page = (100 + x, 100 - y);
the drill/place origin is the outline box's bottom-left corner, board (0, -4). Every track is drawn here.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import pcbnew  # noqa: E402
from kicadgen import kipcb  # noqa: E402

kipcb.PROJECT_LIBS["sensor"] = os.path.join(HERE, "..", "lib_sensor", "sensor.pretty")
from kicadgen.kipcb import BoardBuilder, mm, pt  # noqa: E402

NAME = "P1_M-E04_probe-board"
NECK_L, NECK_W, BODY_L, BODY_W = 10.0, 2.0, 12.0, 8.0
LTOT = NECK_L + BODY_L
R_BODY, R_FILLET = 0.5, 0.5
# outline corners, counter-clockwise, with the radius at each (0 = sharp; the neck's tip is square)
CORNERS = [((0.0, -NECK_W / 2), 0.0), ((NECK_L, -NECK_W / 2), R_FILLET), ((NECK_L, -BODY_W / 2), R_BODY),
           ((LTOT, -BODY_W / 2), R_BODY), ((LTOT, BODY_W / 2), R_BODY), ((NECK_L, BODY_W / 2), R_BODY),
           ((NECK_L, NECK_W / 2), R_FILLET), ((0.0, NECK_W / 2), 0.0)]


def P(x, y):
    return (100.0 + x, 100.0 - y)


PLACE = {"RT1": (1.2, 0.0, 0), "J1": (19.4, 0.0, 90), "TP1": (12.6, -2.4, 0), "TP2": (12.6, 2.4, 0)}
EXPECT = {("RT1", "1"): (0.69, 0.0), ("RT1", "2"): (1.71, 0.0), ("J1", "1"): (17.0, -0.625), ("J1", "2"): (17.0, 0.625)}
W_NECK = 0.15          # the JLC 2-layer rule file's smallest track (DESIGN.md 5.1)
VA, VB = (2.6, -0.35), (14.2, 1.6)
TRACKS = [
    ("T_SENSE", "F", [(1.71, 0.0), (2.11, 0.4), (10.5, 0.4), (11.5, -0.625), (12.6, -0.625)]),
    ("T_SENSE", "F", [(12.6, -0.625), (17.0, -0.625)]),
    ("T_SENSE", "F", [(12.6, -0.625), (12.6, -2.4)]),                       # TP1
    ("T_RETURN", "F", [(0.69, 0.0), (1.0, -0.58), (2.3, -0.58), VA]),
    ("T_RETURN", "B", [VA, (10.4, -0.35), (12.0, 1.6), VB]),
    ("T_RETURN", "F", [VB, (15.2, 0.625), (17.0, 0.625)]),
    ("T_RETURN", "F", [VB, (12.6, 2.4)]),                                    # TP2
]
# Break-off tabs of the delivery panel (panel.py): (edge, from, to) in the board frame: on the body's long edges only,
# clear of the neck, the socket's nail pads (x 18.4 to 21.4) and the test pads.
TABS = [("y-", 11.0, 13.0), ("y-", 15.0, 17.0), ("y+", 11.0, 13.0), ("y+", 15.0, 17.0)]
SILK_TOP = [("T", 13.9, -2.4), ("R", 13.9, 2.4)]
SILK_BOT = [("M-E04 R1", 18.0, 2.5), ("2026-11-28", 16.5, -1.6)]


def outline(b, width=0.1):
    """Edge.Cuts from CORNERS: straight edges and a 90-degree arc at every rounded corner (convex or concave)."""
    n = len(CORNERS)
    pts = []
    for i, ((x, y), r) in enumerate(CORNERS):
        (xp, yp), _ = CORNERS[i - 1]
        (xn, yn), _ = CORNERS[(i + 1) % n]
        d1 = ((x - xp) / math.hypot(x - xp, y - yp), (y - yp) / math.hypot(x - xp, y - yp))
        d2 = ((xn - x) / math.hypot(xn - x, yn - y), (yn - y) / math.hypot(xn - x, yn - y))
        if r == 0:
            pts.append(((x, y), (x, y), None))
            continue
        t1 = (x - r * d1[0], y - r * d1[1])
        t2 = (x + r * d2[0], y + r * d2[1])
        c = (x - r * d1[0] + r * d2[0], y - r * d1[1] + r * d2[1])
        k = math.hypot(x - c[0], y - c[1])
        mid = (c[0] + r * (x - c[0]) / k, c[1] + r * (y - c[1]) / k)
        pts.append((t1, t2, mid))
    for i, (t1, t2, mid) in enumerate(pts):
        if mid is not None:
            s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_ARC)
            s.SetArcGeometry(pt(*P(*t1)), pt(*P(*mid)), pt(*P(*t2)))
            s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(width)); b.Add(s)
        a = t2
        c = pts[(i + 1) % n][0]
        if math.dist(a, c) > 1e-6:
            s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT)
            s.SetStart(pt(*P(*a))); s.SetEnd(pt(*P(*c)))
            s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(width)); b.Add(s)


def main():
    bb = BoardBuilder(os.path.join(HERE, NAME + ".kicad_pcb"), NAME + ".kicad_sch",
                      title="PanHalo P1 probe board M-E04", rev="1", date="2026-11-28", company="PanHalo",
                      thickness=0.8, layers=2)
    bb.load_netlist(os.path.join(HERE, NAME + ".net"),
                    extra_fields=("LCSC", "MPN", "Manufacturer", "JLC_Tier", "LCSC_Status", "JLC_Rotation",
                                  "JLC_Assemble", "Temp_Rating", "Second_Choice"))
    b = bb.board
    outline(b)
    x0, y1 = P(0, -BODY_W / 2)
    bb.outline = (P(0, BODY_W / 2)[0], P(0, BODY_W / 2)[1], P(LTOT, 0)[0], y1)
    b.GetDesignSettings().SetAuxOrigin(pt(x0, y1))
    for ref, (x, y, r) in PLACE.items():
        bb.place(ref, *P(x, y), r)

    def padxy(ref, num):
        for p_ in bb.fps[ref].Pads():
            if p_.GetNumber() == str(num):
                v = p_.GetPosition()
                return (round(pcbnew.ToMM(v.x) - 100.0, 4), round(100.0 - pcbnew.ToMM(v.y), 4))
        raise KeyError(f"{ref}.{num}")

    for (ref, num), xy in EXPECT.items():
        got = padxy(ref, num)
        if math.dist(got, xy) > 1e-3:
            raise SystemExit(f"{ref}.{num} at {got}, expected {xy}")
    for n, layer, pts in TRACKS:
        for a, c in zip(pts[:-1], pts[1:]):
            t = pcbnew.PCB_TRACK(b)
            t.SetStart(pt(*P(*a))); t.SetEnd(pt(*P(*c))); t.SetWidth(mm(W_NECK))
            t.SetLayer(pcbnew.F_Cu if layer == "F" else pcbnew.B_Cu)
            t.SetNet(bb.nets[n] if n in bb.nets else bb.nets["/" + n])
            b.Add(t)
    for xy in (VA, VB):
        v = pcbnew.PCB_VIA(b)
        v.SetPosition(pt(*P(*xy))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3))
        v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
        v.SetNet(bb.nets["T_RETURN"] if "T_RETURN" in bb.nets else bb.nets["/T_RETURN"])
        b.Add(v)
    for fp in b.GetFootprints():
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
    for s_, x, y in SILK_TOP:
        bb.text(s_, *P(x, y), layer=pcbnew.F_SilkS, size=1.0, thick=0.15)
    for s_, x, y in SILK_BOT:
        bb.text(s_, *P(x, y), layer=pcbnew.B_SilkS, size=1.0, thick=0.15)
    bb.save()
    bb.board = pcbnew.LoadBoard(bb.pcb_path)
    bb.board.BuildConnectivity()
    print("unconnected:", bb.board.GetConnectivity().GetUnconnectedCount(False))


if __name__ == "__main__":
    main()
