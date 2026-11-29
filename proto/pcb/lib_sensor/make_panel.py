"""Delivery panel for a sensor board (JLCPCB assembles single boards of 10 x 10 mm or more only, with edge rails).

    kpython make_panel.py hall_board|probe_board

Reads the released single board <board>/<NAME>.kicad_pcb and its TABS from <board>/make_board.py; writes
<board>/panel/<NAME>_panel.kicad_pcb (+ .kicad_pro, .kicad_dru copied by KiKit from the board).

Layout (panel frame: u right, v up, origin at the panel's bottom-left corner):
  a closed frame (5 mm rails left and right along the long side, 5 mm bars top and bottom), N boards stacked in v with
  2 mm routed gaps, unrotated; every board hangs on 2 to 4 tabs (substrate bridges across the gaps) cut by mouse bites
  (0.5 mm plain holes at 1.0 mm pitch, centred 0.25 mm inside the board's edge, so nothing stands proud after breaking);
  4 tooling holes 1.152 mm and 3 fiducials (1.0 mm copper, 2.0 mm opening) on the rails; "JLCJLCJLCJLC" on the top
  bar marks where JLCPCB may print its order number.
"""
import importlib.util
import os
import sys

import pcbnew
from shapely.geometry import LineString, box

from kikit.common import fromMm
from kikit.panelize import Origin, Panel

PCB = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CFG = {
    "hall_board": dict(name="P1_M-E03_hall-board", n=3, L=26.0, W=12.0, y0=-6.0),
    "probe_board": dict(name="P1_M-E04_probe-board", n=4, L=22.0, W=8.0, y0=-4.0),
}
RAIL, GAP, BAR = 5.0, 2.0, 5.0
MB_D, MB_PITCH, MB_IN = 0.5, 1.0, 0.25


def main():
    key = sys.argv[1]
    c = CFG[key]
    d = os.path.join(PCB, key)
    spec = importlib.util.spec_from_file_location("mb", os.path.join(d, "make_board.py"))
    mb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mb)
    tabs = mb.TABS
    src = os.path.join(d, c["name"] + ".kicad_pcb")
    out_dir = os.path.join(d, "panel")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, c["name"] + "_panel.kicad_pcb")
    L, W, n = c["L"], c["W"], c["n"]
    PW = RAIL + GAP + L + GAP + RAIL
    PH = BAR + GAP + n * W + (n - 1) * GAP + GAP + BAR
    X0, Y0 = 100.0, 100.0                       # page point of the panel's top-left corner

    def page(u, v):                             # panel frame -> KiCad page (mm)
        return (X0 + u, Y0 + PH - v)

    def ki(u, v):
        x, y = page(u, v)
        return pcbnew.VECTOR2I(fromMm(x), fromMm(y))

    def kbox(u0, v0, u1, v1):
        (xa, ya), (xb, yb) = page(u0, v0), page(u1, v1)
        return box(fromMm(min(xa, xb)), fromMm(min(ya, yb)), fromMm(max(xa, xb)), fromMm(max(ya, yb)))

    panel = Panel(out)
    panel.inheritDesignSettings(pcbnew.LoadBoard(src))
    panel.inheritProperties(pcbnew.LoadBoard(src))
    bu0 = RAIL + GAP                            # board frame x 0 -> panel u
    boards = []
    for i in range(n):
        bv0 = BAR + GAP + i * (W + GAP)         # board's bottom edge (board frame y = y0) -> panel v
        cu, cv = bu0 + L / 2, bv0 + W / 2
        panel.appendBoard(src, ki(cu, cv), origin=Origin.Center, tolerance=fromMm(1.0),
                          refRenamer=lambda k, ref: f"{ref}_{k}", inheritDrc=True)
        boards.append(bv0)
    # frame
    panel.appendSubstrate(kbox(0, 0, RAIL, PH))
    panel.appendSubstrate(kbox(PW - RAIL, 0, PW, PH))
    panel.appendSubstrate(kbox(0, 0, PW, BAR))
    panel.appendSubstrate(kbox(0, PH - BAR, PW, PH))
    # tabs and their mouse-bite lines; each line's direction is chosen so that shapely's offset to the 'left' (taken
    # in the page's own numbers, y down) moves the holes into the board. check_panel.py verifies every hole.
    cuts = []
    for bv0 in boards:
        for edge, a0, a1 in tabs:
            if edge == "y-":
                v = bv0
                panel.appendSubstrate(kbox(bu0 + a0, v - GAP - 0.1, bu0 + a1, v + 0.1))
                (xa, ya), (xb, yb) = page(bu0 + a1, v), page(bu0 + a0, v)
            elif edge == "y+":
                v = bv0 + W
                panel.appendSubstrate(kbox(bu0 + a0, v - 0.1, bu0 + a1, v + GAP + 0.1))
                (xa, ya), (xb, yb) = page(bu0 + a0, v), page(bu0 + a1, v)
            else:                               # "x+": the board's outer end, to the right rail
                u = bu0 + L
                vc = bv0 + (0 - c["y0"])        # board frame y 0
                panel.appendSubstrate(kbox(u - 0.1, vc + a0, u + GAP + 0.1, vc + a1))
                (xa, ya), (xb, yb) = page(u, vc + a1), page(u, vc + a0)
            cuts.append(LineString([(fromMm(xa), fromMm(ya)), (fromMm(xb), fromMm(yb))]))
    panel.makeMouseBites(cuts, fromMm(MB_D), fromMm(MB_PITCH), offset=fromMm(MB_IN), prolongation=fromMm(0))
    panel.addMillFillets(fromMm(0.5))
    panel.addCornerTooling(4, fromMm(RAIL / 2), fromMm(2.5), fromMm(1.152))
    panel.addCornerFiducials(3, fromMm(RAIL / 2), fromMm(8.0), fromMm(1.0), fromMm(2.0))
    t = pcbnew.PCB_TEXT(panel.board)
    t.SetText("JLCJLCJLCJLC")
    t.SetPosition(ki(PW / 2, PH - BAR / 2))
    t.SetLayer(pcbnew.F_SilkS)
    t.SetTextSize(pcbnew.VECTOR2I(fromMm(1.0), fromMm(1.0)))
    t.SetTextThickness(fromMm(0.15))
    panel.board.Add(t)
    t2 = pcbnew.PCB_TEXT(panel.board)
    t2.SetText(c["name"].replace("P1_", "") + " panel x" + str(n))
    t2.SetPosition(ki(PW / 2, BAR / 2))
    t2.SetLayer(pcbnew.F_SilkS)
    t2.SetTextSize(pcbnew.VECTOR2I(fromMm(1.0), fromMm(1.0)))
    t2.SetTextThickness(fromMm(0.15))
    panel.board.Add(t2)
    panel.save(reconstructArcs=True, refillAllZones=True)
    # drill/place origin at the panel's bottom-left corner (the release frame)
    b = pcbnew.LoadBoard(out)
    b.GetDesignSettings().SetAuxOrigin(ki(0, 0))
    b.GetDesignSettings().SetGridOrigin(ki(0, 0))
    pcbnew.SaveBoard(out, b)
    # KiKit rewrites the rule file (renamed rules, comments dropped): put the master copy back, unchanged
    import shutil
    shutil.copyfile(os.path.join(PCB, "tools", "jlc", "jlcpcb_2layer.kicad_dru"), out.replace(".kicad_pcb", ".kicad_dru"))
    for table, ext in (("fp-lib-table", ".pretty"), ("sym-lib-table", ".kicad_sym")):
        kind = "fp_lib_table" if table.startswith("fp") else "sym_lib_table"
        with open(os.path.join(out_dir, table), "w") as f:
            f.write(f"({kind}\n  (version 7)\n"
                    f'  (lib (name "panhalo_p1")(type "KiCad")(uri "${{KIPRJMOD}}/../../lib/panhalo_p1{ext}")(options "")(descr ""))\n'
                    f'  (lib (name "sensor")(type "KiCad")(uri "${{KIPRJMOD}}/../../lib_sensor/sensor{ext}")(options "")(descr ""))\n)\n')
    print(f"wrote {out}: {PW:.1f} x {PH:.1f} mm, {n} boards, {len(cuts)} tabs")


if __name__ == "__main__":
    main()
