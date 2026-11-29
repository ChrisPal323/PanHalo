"""Hall board M-E03 (PanHalo P1), revision 2: build P1_M-E03_hall-board.kicad_pcb.

Run inside the KiCad chroot after make_schematic.py and the netlist export:
    kicad-cli sch export netlist --format kicadsexpr -o P1_M-E03_hall-board.net P1_M-E03_hall-board.kicad_sch
    kpython make_board.py

Board [DEF 5.4]: 26.0 x 12.0 x 0.8 mm, corners R1, 2 layers, every part on the top face, all vias tented.
Board frame used below: x from the inner end (r 30.5) outward along the 270 degree line, y across (+y with the swirl).
KiCad page = (100 + x, 100 - y); the drill/place origin is the outline's bottom-left corner, board (0, -6).
Every track is drawn here (eight short nets; nothing is autorouted). Ground is poured on both faces.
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

NAME = "P1_M-E03_hall-board"
L, W = 26.0, 12.0


def P(x, y):
    return (100.0 + x, 100.0 - y)


# ref: (x, y, KiCad rotation) in the board frame [DEF 5.4 for U1, RT1, J1, J2]
PLACE = {
    "U1": (1.6, 0.0, 180),       # chip centre r 32.1; GND/VCC end toward -y, OUT/NC toward +y
    "C1": (1.6, -2.05, 0),       # pad 1 (+3V3_SW) at x 1.12 under U1's VCC pin
    "RT1": (9.5, 0.0, 270),      # deck sensor r 40; pad 1 (T_DECK) toward +y
    "J1": (18.2, 3.4, 180),      # body (nails) x 12.5..23.9, y 1.8..6.0, mouth at the +y edge
    "J2": (16.325, -3.4, 0),     # body x 12.5..20.15, y -6.0..-1.8, mouth at the -y edge
    "TP1": (2.0, -4.6, 0),       # +3V3_SW
    "TP2": (6.4, -4.0, 0),       # GND
    "TP3": (2.0, 4.6, 0),        # HALL
    "TP4": (10.8, 2.6, 0),       # T_DECK
    "TP5": (11.0, -2.6, 0),      # T_INTAKE
}
# expected pad centres (board frame) after placement: checked, so a rotation slip cannot pass unnoticed
EXPECT = {("U1", "1"): (1.85, -0.775), ("U1", "4"): (1.35, -0.775), ("U1", "3"): (1.35, 0.775),
          ("U1", "2"): (1.85, 0.775), ("C1", "1"): (1.12, -2.05), ("C1", "2"): (2.08, -2.05),
          ("RT1", "1"): (9.5, 0.51), ("RT1", "2"): (9.5, -0.51),
          ("J1", "1"): (20.7, 1.0), ("J1", "2"): (19.45, 1.0), ("J1", "3"): (18.2, 1.0), ("J1", "4"): (16.95, 1.0),
          ("J1", "5"): (15.7, 1.0), ("J2", "1"): (15.7, -1.0), ("J2", "2"): (16.95, -1.0)}

VIA_Y = 2.45          # vias under J1's body, one above each contact that leaves it
VIAS = {               # net: points (board frame)
    "T_INTAKE": [(14.6, -1.0), (16.95, VIA_Y)],
    "HALL": [(1.6, 3.4), (18.2, VIA_Y)],
    "+3V3_SW": [(1.1, -3.4), (20.7, VIA_Y)],
    "GND": [(19.45, VIA_Y), (16.95, -2.45), (3.0, -2.05),
            (4.6, 0.0), (7.5, -2.2), (7.5, 2.2), (23.0, -2.5), (23.5, 0.8), (25.0, 4.6), (14.0, 0.0)],
}
TRACKS = [   # (net, layer, width, points)
    # U1's supply and its capacitor
    ("+3V3_SW", "F", 0.2, [(1.1, -3.4), (1.12, -2.05), (1.35, -1.4), (1.35, -0.775)]),
    ("+3V3_SW", "F", 0.2, [(1.1, -3.4), (2.0, -4.6)]),                                   # TP1
    ("GND", "F", 0.3, [(1.85, -0.2), (1.85, -0.775)]),                                    # thermal pad to pin 1
    ("GND", "F", 0.3, [(1.85, -0.775), (1.85, -1.4), (2.08, -2.05), (3.0, -2.05)]),      # pin 1, C1, via
    # the switch's output
    ("HALL", "F", 0.2, [(1.35, 0.775), (1.35, 2.6), (1.6, 3.4)]),
    ("HALL", "F", 0.2, [(1.6, 3.4), (2.0, 4.6)]),                                          # TP3
    ("HALL", "B", 0.2, [(1.6, 3.4), (18.2, 3.4), (18.2, VIA_Y)]),
    ("HALL", "F", 0.2, [(18.2, VIA_Y), (18.2, 1.0)]),
    # supply from the drum cable, on the underside
    ("+3V3_SW", "B", 0.2, [(20.7, VIA_Y), (20.7, -3.4), (1.1, -3.4)]),
    ("+3V3_SW", "F", 0.2, [(20.7, VIA_Y), (20.7, 1.0)]),
    # deck sensor
    ("T_DECK", "F", 0.2, [(15.7, 1.0), (10.8, 1.0)]),
    ("T_DECK", "F", 0.2, [(10.8, 1.0), (10.3, 1.0), (9.5, 0.51)]),
    ("T_DECK", "F", 0.2, [(10.8, 1.0), (10.8, 2.6)]),                                     # TP4
    # intake probe: J2 pin 1 to J1 pin 4, under the board
    ("T_INTAKE", "F", 0.2, [(15.7, -1.0), (14.6, -1.0)]),
    ("T_INTAKE", "B", 0.2, [(14.6, -1.0), (16.95, 1.35), (16.95, VIA_Y)]),
    ("T_INTAKE", "F", 0.2, [(16.95, VIA_Y), (16.95, 1.0)]),
    ("T_INTAKE", "F", 0.2, [(14.6, -1.0), (12.0, -1.0), (11.0, -2.6)]),                   # TP5
    # grounds of the sockets and the deck sensor
    ("GND", "F", 0.3, [(19.45, 1.0), (19.45, VIA_Y)]),
    ("GND", "F", 0.3, [(16.95, -1.0), (16.95, -2.45)]),
]
SILK_TOP = [("3V3", 4.0, -4.6), ("G", 7.6, -4.0), ("HALL", 4.6, 4.6), ("DECK", 10.0, 4.6), ("INT", 10.4, -4.4),
            ("DRUM", 23.3, -0.9), ("INTAKE", 23.2, -4.6)]
# Break-off tabs of the delivery panel (panel.py): (edge, from, to) in the board frame. No copper within 1.1 mm of the
# edge there (the mouse-bite holes reach 0.5 mm into the board; JLC hole-to-copper 0.25 mm).
TABS = [("y-", 5.5, 8.5), ("y+", 5.5, 8.5), ("x+", -1.5, 1.5)]
TAB_KEEPOUT = 1.1
SILK_BOT = [("M-E03 HALL R2", 9.0, 1.4), ("2026-11-28", 9.0, -1.4)]


def main():
    bb = BoardBuilder(os.path.join(HERE, NAME + ".kicad_pcb"), NAME + ".kicad_sch",
                      title="PanHalo P1 Hall board M-E03", rev="2", date="2026-11-28", company="PanHalo",
                      thickness=0.8, layers=2)
    bb.load_netlist(os.path.join(HERE, NAME + ".net"),
                    extra_fields=("LCSC", "MPN", "Manufacturer", "JLC_Tier", "LCSC_Status", "JLC_Rotation",
                                  "JLC_Assemble", "Temp_Rating", "Second_Choice"))
    x0, y0 = P(0, W / 2)
    x1, y1 = P(L, -W / 2)
    bb.outline_rect(x0, y0, x1, y1, r=1.0)
    for ref, (x, y, r) in PLACE.items():
        bb.place(ref, *P(x, y), r)
    b = bb.board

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

    def net(n):
        return bb.nets[n] if n in bb.nets else bb.nets["/" + n]

    for n, w, layer, pts in ((t[0], t[2], t[1], t[3]) for t in TRACKS):
        for a, c in zip(pts[:-1], pts[1:]):
            t = pcbnew.PCB_TRACK(b)
            t.SetStart(pt(*P(*a)))
            t.SetEnd(pt(*P(*c)))
            t.SetWidth(mm(w))
            t.SetLayer(pcbnew.F_Cu if layer == "F" else pcbnew.B_Cu)
            t.SetNet(net(n))
            b.Add(t)
    for n, pts in VIAS.items():
        for xy in pts:
            v = pcbnew.PCB_VIA(b)
            v.SetPosition(pt(*P(*xy)))
            v.SetWidth(mm(0.6))
            v.SetDrill(mm(0.3))
            v.SetViaType(pcbnew.VIATYPE_THROUGH)
            v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            v.SetNet(net(n))
            b.Add(v)
    # copper keep-outs at the panel's break-off tabs (both faces)
    for edge, a0, a1 in TABS:
        if edge in ("y-", "y+"):
            yy = (-W / 2, -W / 2 + TAB_KEEPOUT) if edge == "y-" else (W / 2 - TAB_KEEPOUT, W / 2)
            box = (a0 - 0.5, yy[0], a1 + 0.5, yy[1])
        else:
            box = (L - TAB_KEEPOUT, a0 - 0.5, L, a1 + 0.5)
        z = pcbnew.ZONE(b)
        z.SetIsRuleArea(True)
        z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowCopperPour(True)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)   # the panel's plain holes may sit here
        ls = pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu); ls.AddLayer(pcbnew.B_Cu)
        z.SetLayerSet(ls)
        ol = z.Outline(); ol.NewOutline()
        for (xx, yv) in ((box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])):
            ol.Append(mm(P(xx, yv)[0]), mm(P(xx, yv)[1]))
        b.Add(z)
    # ground on both faces; every ground pad joined solid (small pads cannot take two thermal spokes)
    bb.pour("GND", pcbnew.F_Cu, inset=0.3, clearance=0.3)
    bb.pour("GND", pcbnew.B_Cu, inset=0.3, clearance=0.3)
    for ref in ("U1", "C1", "RT1", "J1", "J2", "TP2"):
        for p_ in bb.fps[ref].Pads():
            if p_.GetNetname().lstrip("/") == "GND":
                p_.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    # silkscreen: references hidden; plain labels 1.0 mm
    for fp in b.GetFootprints():
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
    for s_, x, y in SILK_TOP:
        bb.text(s_, *P(x, y), layer=pcbnew.F_SilkS, size=1.0, thick=0.15)
    for s_, x, y in SILK_BOT:
        bb.text(s_, *P(x, y), layer=pcbnew.B_SilkS, size=1.0, thick=0.15)
    bb.fill_zones()
    bb.save()
    bb.board.BuildConnectivity()
    print("unconnected:", bb.board.GetConnectivity().GetUnconnectedCount(False))


if __name__ == "__main__":
    main()
