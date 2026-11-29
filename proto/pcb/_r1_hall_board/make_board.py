"""Hall board M-E03 (PanHalo P1), revision C: build hall_board.kicad_pcb.

Run inside the KiCad chroot after make_schematic.py and the netlist export:
    kicad-cli sch export netlist --format kicadsexpr -o hall_board.net hall_board.kicad_sch
    kpython make_board.py

Board (INTERFACES B4, changed in revision C: 12 mm wide, board_interfaces.md HB3-1): a 24 x 12 mm tab, 0.8 mm thick,
2 layers, all parts on the top side, SMD only (the tab lies flat in a 0.5 mm pocket on the drum's deck).
Tab frame used below: x along the tab from its inner end (r 30.0) to its outer end (r 54.0), y across it, top side up.
In the lid's CAD frame the tab lies along 270 degrees: CAD x = -(y), CAD y = -(30 + x).
The Hall switch sits at x 3.25 (r 33.25), the locating hole at x 11.0 (r 41.0), the cable connector at the outer end.
KiCad page: page = (100 + x, 106 - y); the drill/place origin is the outline's bottom-left corner (page (100, 112)).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import pcbnew  # noqa: E402
from kicadgen import kipcb  # noqa: E402

kipcb.PROJECT_LIBS["lib_power"] = os.path.join(HERE, "..", "lib_power", "pwr.pretty")
from kicadgen.kipcb import BoardBuilder, mm, pt  # noqa: E402

L_TAB, W_TAB = 24.0, 12.0


def P(x, y):
    return (100.0 + x, 106.0 - y)


PLACE = {"U1": (3.25, 0.0, 180), "C1": (3.25, -2.1, 0), "H1": (11.0, 0.0, 0), "J1": (18.9, 0.0, 90)}


def main():
    bb = BoardBuilder(os.path.join(HERE, "hall_board.kicad_pcb"), "hall_board.kicad_sch",
                      title="PanHalo P1 Hall board M-E03", rev="C", date="2026-11-28", company="PanHalo",
                      thickness=0.8, layers=2)
    bb.load_netlist(os.path.join(HERE, "hall_board.net"),
                    extra_fields=("LCSC", "MPN", "Manufacturer", "JLC_Tier", "LCSC_Status", "JLC_Rotation",
                                  "JLC_Offset", "Temp_Rating", "Second_Choice"))
    x0, y0 = P(0, W_TAB / 2)
    x1, y1 = P(L_TAB, -W_TAB / 2)
    bb.outline_rect(x0, y0, x1, y1, r=1.0)
    for ref, (x, y, r) in PLACE.items():
        bb.place(ref, *P(x, y), r)
    b = bb.board
    # copper keep-out round the locating hole (a printed peg; 0.8 mm of clear laminate round it)
    z = pcbnew.ZONE(b)
    z.SetIsRuleArea(True)
    z.SetDoNotAllowTracks(True)
    z.SetDoNotAllowVias(True)
    z.SetDoNotAllowCopperPour(True)
    z.SetDoNotAllowPads(False)
    z.SetDoNotAllowFootprints(False)
    ls = pcbnew.LSET()
    ls.AddLayer(pcbnew.F_Cu)
    ls.AddLayer(pcbnew.B_Cu)
    z.SetLayerSet(ls)
    import math
    ol = z.Outline()
    ol.NewOutline()
    for k in range(32):
        a = 2 * math.pi * k / 32
        px, py = P(11.0 + 2.4 * math.cos(a), 2.4 * math.sin(a))
        ol.Append(mm(px), mm(py))
    b.Add(z)
    # three short tracks drawn by script (0.3 mm; the X2SON pads are 0.25 mm wide), ground poured on both layers
    def pad(ref, num):
        for p_ in bb.fps[ref].Pads():
            if p_.GetNumber() == str(num):
                v = p_.GetPosition()
                return (pcbnew.ToMM(v.x) - 100.0, 106.0 - pcbnew.ToMM(v.y))
        raise KeyError(f"{ref}.{num}")

    def track(net, pts, w=0.3, layer=pcbnew.F_Cu):
        n = bb.nets[net] if net in bb.nets else bb.nets["/" + net]
        for a_, c_ in zip(pts[:-1], pts[1:]):
            t = pcbnew.PCB_TRACK(b)
            t.SetStart(pt(*P(*a_)))
            t.SetEnd(pt(*P(*c_)))
            t.SetWidth(mm(w))
            t.SetLayer(layer)
            t.SetNet(n)
            b.Add(t)

    def via(net, xy):
        n = bb.nets[net] if net in bb.nets else bb.nets["/" + net]
        v = pcbnew.PCB_VIA(b)
        v.SetPosition(pt(*P(*xy)))
        v.SetWidth(mm(0.6))
        v.SetDrill(mm(0.3))
        v.SetViaType(pcbnew.VIATYPE_THROUGH)
        v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
        v.SetNet(n)
        b.Add(v)

    vcc, out, gnd = pad("U1", 4), pad("U1", 3), pad("U1", 1)
    c1v, c1g = pad("C1", 1), pad("C1", 2)
    j1, j3 = pad("J1", 1), pad("J1", 3)
    track("HALL_VCC", [vcc, (vcc[0], -1.4), (c1v[0], -1.4), c1v])
    track("HALL_VCC", [c1v, (c1v[0], -3.7), (13.2, -3.7), (14.6, j1[1])])
    track("HALL_OUT", [out, (out[0], 3.7), (13.2, 3.7), (14.6, j3[1])])
    track("GND", [gnd, (gnd[0] + 0.9, gnd[1])], 0.3)
    track("GND", [c1g, (c1g[0] + 0.9, c1g[1])], 0.3)
    for xy in ((gnd[0] + 0.9, gnd[1]), (c1g[0] + 0.9, c1g[1]), (6.5, 0.0), (18.9, 0.0), (21.0, 0.0)):
        via("GND", xy)
    bb.pour("GND", pcbnew.F_Cu, inset=0.3, clearance=0.25)
    bb.pour("GND", pcbnew.B_Cu, inset=0.3, clearance=0.25)
    # silkscreen: hide references; plain labels (1.0 mm text)
    for fp in b.GetFootprints():
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
    for s_, x, y, rot in (("M-E03 C", 7.0, 5.0, 0), ("1", 12.6, -1.9, 0)):
        bb.text(s_, *P(x, y), layer=pcbnew.F_SilkS, size=1.0, thick=0.15, rot=rot)
    for s_, x, y in (("HALL M-E03", 7.5, 4.3), ("rev C 2026-11-28", 12.0, -4.3)):
        bb.text(s_, *P(x, y), layer=pcbnew.B_SilkS, size=1.0, thick=0.15)
    bb.fill_zones()
    bb.save()
    bb.board.BuildConnectivity()
    print("unconnected:", bb.board.GetConnectivity().GetUnconnectedCount(False))


if __name__ == "__main__":
    main()
