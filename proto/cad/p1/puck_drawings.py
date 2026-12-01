"""PanHalo P1 - drawings of the upper lid's machined and sheet parts (for the machining and sheet-metal shops), with the lower lid's drawing helpers
(lid_drawings.py): one PDF per machined part (hat, hub cup, clamp ring, column sleeve, floor spacer); a PDF and a DXF per
sheet part (inlet guard, spreader plate). Drawing issue B (29 Nov 2026, brief 10.14 and the audits): hat holes (G-7), hub cup
recess and black anodise (G-4, L-11), clamp ring bore and black anodise (G-8, L-11), spreader plate as a strip (G-5). The
polycarbonate top ring is gone: the head cap M-G02 is printed (MJF, STEP only, like every printed part).

    python3 puck_drawings.py [M-T02 M-FW03 ...]     all drawings, or only the named part numbers

Every thread is stated (tapped holes are at tap-drill size in the STEP); untoleranced sizes ISO 2768-m; aluminium
"Type II, 8-15 um, NO bead blasting" [brief 10.8 item 4]; stainless sleeves and spacers: no finish [brief 10.11 item 1].
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import lid_drawings as LD  # noqa: E402
from params import P  # noqa: E402

G1 = ""   # no measuring gates (brief 10.12 item 5): the hat is cut for the motor's published height


def hat_spec(o):
    zs = P["z_bell"] + P["motor_H"] + o
    return dict(views=[(0.0, (0, 28), (24.5, 31.5)), (15.0, (0, 28), (24.5, 31.5))], plan=True, qty=2, colour="black", gate=False,
                material="aluminium 6061-T6 bar dia 55", process="CNC turning and milling",
                dims=[("h", (0.0, 25.5), (25.9, 25.5), -0.6, "dia 51.8 -0.05/-0.10 (A)"), ("v", (13.0, 25.5), (13.0, zs), 0.0, ""),
                      ("v", (14.5, zs), (14.5, 30.25), 1.0, "ceiling %.2f" % (30.25 - zs))],
                balloons=[("A", (25.9, 26.2)), ("B", (13.8, zs)), ("C", (15.0, 30.25)), ("D", (21.0, 30.6))],
                rows=[("A", "Flange OD (in a printed opening with 3 crush ribs)", "dia 51.8", "-0.05 / -0.10"),
                      ("B", "MOTOR SEAT: pocket ceiling underside to flange underside (motor height %.1f as published)" % (P["motor_H"] + o), "%.2f" % (zs - 25.5), "+-0.05 (class C)"),
                      ("C", "Boss top (dia 30.0) below the post tops", "0.35", "+-0.05 (thermal pad squeeze)"),
                      ("D", "3 x M3-6H BLIND, full thread 3.7 deep; tap drill 2.5 FLAT-BOTTOMED 4.2 deep (0.9 of metal left under it); posts dia 6.5 on r 21.0 at 15/135/255 deg", "M3 x 0.5", "must not break through the flange"),
                      ("E", "Motor pocket", "dia 27.6", "+0.10 / 0"),
                      ("F", "4 x dia 2.2 THRU, 90 deg countersink to dia 4.4 from the top, on dia 12.0 at 45 + 90k deg (opposite holes 12.0 apart)", "dia 4.4", "+0.1 / 0 (motor maker's '12 x 12' pattern)"),
                      ("G", "Lead slot through boss and ceiling, r 8.0-15.0 at 0 deg", "4.6 wide", "+0.1 / 0"),
                      ("H", "Key notch in the flange rim at 180 deg (inside corners R 0.5 max: the printed key is 3.0 wide); centre relief", "3.8 x 1.2; dia 7 thru", "+0.1 / 0"),
                      ("", "MASK before anodising: motor seat, post tops, all threads", "-", "-")])


def cup_spec():
    return dict(views=[(0.0, (0, 20), (13.0, 24.0)), (30.0, (0, 20), (13.0, 24.0))], plan=True, qty=2, colour="black", gate=False,
                material="aluminium 6061-T6 bar dia 40", process="CNC turning and milling",
                dims=[("v", (15.0, 13.6), (15.0, 23.2), 2.0, "9.6"), ("h", (0.0, 23.2), (15.0, 23.2), 0.6, "spigot dia 30.0 (A)")],
                balloons=[("A", (15.0, 22.8)), ("B", (0.75, 14.2)), ("C", (19.0, 21.5)), ("D", (17.0, 20.8))],
                rows=[("A", "Spigot (top 0.9 of the wall above the flange)", "dia 30.0", "-0.02 / -0.05"),
                      ("B", "Shaft bore THRU, after anodising (MASK); H7 over the 0.9 of floor under the recess F", "dia 1.50 H7", "+0.010 / 0"),
                      ("C", "Flange top face square to the bore", "0.02", "perpendicularity to B"),
                      ("D", "3 x M2-6H THRU in the flange on dia 34 at 0/120/240 deg (tap drill 1.6)", "M2 x 0.4", "MASK. M2 threads required (no nut fall-back: a nut does not fit under the flange)"),
                      ("E", "2 x dia 2.2 THRU, 90 deg countersink to dia 3.6 from BELOW, at x +-2.5 (motor maker's spacing); the 0.65 webs to bore B are intended", "dia 3.6", "+0.1 / 0; do not cut into bore B"),
                      ("F", "6 x dia 3.0 THRU on dia 18; recess dia 9 x 0.3 in the floor's top face, reaching bore B (no collar left)", "-", "-"),
                      ("G", "Floor 1.2 (z 13.6-14.8); wall dia 28.0 inside", "1.2", "+-0.05")])


def clamp_spec():
    return dict(views=[(60.0, (13, 21), (21.8, 24.6)), (0.0, (13, 21), (21.8, 24.6))], plan=True, qty=2, colour="black", gate=False,
                material="aluminium 6061-T6 plate 2 mm or bar", process="CNC milling",
                dims=[("v", (19.3, 23.25), (19.3, 24.25), 0.6, "1.00 +-0.03 (A)"), ("v", (17.0, 22.30), (17.0, 23.25), -1.6, "0.95 +-0.02 (B)")],
                balloons=[("A", (19.3, 23.8)), ("B", (17.0, 22.5)), ("C", (17.0, 24.25))],
                rows=[("A", "Ring r 14.2-19.3 (bore dia 28.4, OD dia 38.6)", "1.00", "+-0.03"),
                      ("B", "3 SOLID pins dia 2.8 on dia 34 at 60/180/300 deg, below the ring", "0.95 long", "+-0.02 (sets the 0.05 squeeze of the nylon); dia -0.05 / -0.10"),
                      ("C", "3 x dia 2.2 THRU on dia 34 at 0/120/240 deg, 90 deg countersink to dia 4.0 with a 0.2 cylindrical band; the 0.3 land to the OD is intended", "dia 4.0", "+0.1 / 0 (M2 head flush)"),
                      ("", "Flatness", "0.02", "-")])


def ring_spec():
    return dict(views=[(45.0, (22, 41), (51.5, 55.0)), (0.0, (22, 41), (51.5, 55.0))], plan=True, qty=2, colour=None, gate=False,
                material="clear polycarbonate plate 3 mm (NOT acrylic)", process="CNC machining of plastic",
                dims=[("v", (40.0, 53.1), (40.0, 54.6), 0.8, "1.5 +-0.05 (A)"), ("v", (34.93, 51.9), (34.93, 53.1), -2.5, "1.2 +-0.05 (B)")],
                balloons=[("A", (39.0, 53.8)), ("B", (34.93, 52.4)), ("C", (34.93, 54.6))],
                rows=[("A", "Ring r 24.3-40.0 (ID 48.6 +-0.1, OD 80.0 +-0.1), 0.8 x 45 chamfer on the outer top edge", "1.5", "+-0.05"),
                      ("B", "4 bosses dia 7.0 below the ring at (+-24.7, +-24.7)", "1.2", "+-0.05 (sets the head height)"),
                      ("C", "4 x dia 2.2 THRU, 90 deg countersink to dia 4.0 with a 0.2 band, from the top", "dia 4.0", "+0.1 / 0"),
                      ("", "FINISH: bead-blast ALL faces (frosted, it is the light ring); no alcohol or solvent cleaning (PC crazes)", "-", "-")])


def turned_spec(pn, L, tol_txt):
    return dict(views=[(0.0, (0, 4.0), (-0.8, L + 0.8))], plan=True, qty=6, colour=None, gate=False,
                material="stainless steel SUS304 (A2) round bar dia 6", process="CNC turning",
                dims=[("v", (2.5, 0.0), (2.5, L), 0.8, "%.2f +-0.05 (A)" % L), ("h", (0.0, L), (2.5, L), 0.4, "dia 5.0 (B)")],
                balloons=[("A", (2.5, L / 2)), ("B", (2.5, L)), ("C", (1.6, L / 2))],
                rows=[("A", "Length, both end faces flat and square to the bore", "%.2f" % L, "+-0.05 " + tol_txt),
                      ("B", "Outside diameter", "dia 5.0", "ISO 2768-m (+-0.1)"),
                      ("C", "Bore THRU (plain, no thread)", "dia 3.2", "ISO 2768-m (+-0.1)"),
                      ("", "Edges", "0.2 x 45", "both ends, inside and outside; no burrs"),
                      ("", "FINISH: none (as machined, clean, deburred). No coating, no plating.", "-", "-")])


def flanged_sleeve_spec():
    """M-S01 r4 (R4_joint 7.1, brief 10.37 items 1 and 5d)."""
    return dict(views=[(0.0, (0, 4.2), (-0.6, 4.3))], plan=True, qty=6, colour=None, gate=False,
                material="stainless steel SUS304 (A2) round bar dia 7", process="CNC turning",
                dims=[("v", (2.5, 0.0), (2.5, 3.7), 1.2, "3.70 +-0.03 (A)"), ("h", (0.0, 3.7), (2.5, 3.7), 0.4, "dia 5.00 (B)")],
                balloons=[("A", (2.5, 1.9)), ("B", (2.5, 3.0)), ("C", (1.6, 2.0)), ("D", (3.3, 0.4))],
                rows=[("A", "Overall length, both end faces flat and square to the bore", "3.70", "+-0.03 (the screw clamps steel on brass through it)"),
                      ("B", "Barrel outside diameter (held by crush ribs in the printed drum)", "dia 5.00", "0 / -0.05"),
                      ("C", "Bore THRU (plain, no thread)", "dia 3.2", "ISO 2768-m (+-0.1)"),
                      ("D", "Flange", "dia 6.6 x 0.80", "dia +-0.1; thickness +-0.03"),
                      ("", "Edges", "0.2 x 45", "both ends and the flange, inside and outside; no burrs"),
                      ("", "FINISH: none (as machined, clean, deburred). No coating, no plating.", "-", "-")])


def pilot_sleeve_spec():
    """M-F02 r4 pilot sleeve (R4_joint 2.3, brief 10.32 items 2 and 5, 10.37 item 5b and 5c). Sections at 60 deg (full) and 0 deg (a notch)."""
    return dict(views=[(60.0, (34.5, 40.5), (1.0, 10.8)), (0.0, (34.5, 40.5), (1.0, 10.8))], plan=True, qty=2, colour="black", gate=False,
                material="aluminium 6061-T6 bar", process="CNC turning and milling (three notches)",
                dims=[],
                balloons=[("A", (36.3, 3.2)), ("B", (39.5, 9.0)), ("C", (39.1, 9.8)), ("D", (37.1, 5.0)), ("E", (38.0, 9.0), 1)],
                rows=[("A", "Pilot bore (slides over the hub's register dia 72.50), z 1.9 to 4.6, 0.5 x 45 at its mouth", "dia 72.60",
                       "+0.05 / 0 AFTER anodising, Ra 1.6; concentric with B within 0.05"),
                      ("B", "Flange outside, z 8.5 to 9.5", "dia 79.0", "+-0.05"),
                      ("C", "Rim on the flange, r 38.7 to 39.5, up to z 10.1", "wall 0.80", "+-0.05; please confirm you can turn it"),
                      ("D", "Skirt outside, z 1.9 to 8.5 (wall over the bore)", "dia 74.20", "+-0.05 (wall 0.80); please confirm you can turn it"),
                      ("E", "3 notches at 0, 120, 240 deg through flange and rim, flat at r 38.0", "6.6 wide", "+-0.1; inside corners R1.0; sides parallel"),
                      ("", "FINISH: black anodise Type II 8-15 um, NO bead blasting; all sizes after anodising", "-", "-")])


def _single(pn, name, L, title):
    from lib import Part, cylinder
    s = cylinder(2.5, 0.0, L).cut(cylinder(1.6, -1.0, L + 1.0))
    return Part(pn, name, title, "puck", "CNC_STEEL", "stainless steel SUS304", shape=s, density=P["rho"]["SS"])


def main(only=None):
    """only: list of part numbers to draw (default all)."""
    import assembly
    t0 = time.time()
    want = (lambda pn: not only or pn in only)  # noqa: E731
    parts, derived, _ = assembly.build(verbose=False, only=["puck_fan", "puck_head", "puck_drum"])
    by = {p.pn: p for p in parts}
    out = []
    if want("M-T02"):
        out.append(LD.drawing("M-T02", by, hat_spec(0.0)))
    for pn, sp, extra in (("M-FW03", cup_spec(), G1), ("M-FW05", clamp_spec(), "")):
        if not want(pn):
            continue
        out.append(LD.drawing(pn, by, sp))
        if extra:
            _gate(out[-1], extra)
    for pn, notes in (("M-F01", ["Inlet guard: 304 stainless 0.5. 511 holes dia 2.4 on a 2.9 hexagonal pitch, none with its edge outside r 35.5, none within 0.5 of the six "
                                 "pip positions (r 35.5 at 0 + 60k deg). Every hole dia 2.4 +-0.1 (rule: 2.5 or smaller over r 29-35, brief 10.8). OD dia 73.3 +-0.1. "
                                 "Deburr both faces; flat within 0.2."]),
                      ("M-G05", ["Spreader plate: 5052 aluminium 0.5, bright. A strip of a dia 72.4 +0 / -0.2 disc, 34.8 wide (|y| <= 17.4), corners R1.0. Two notches 2.2 "
                                 "wide from the long edges at x -21.5 (to |y| 9.4, round bottoms) and one open notch 2.2 wide at x +34.5 to the round end. Cut "
                                 "straight across at x -30.5 for |y| < 9.0 (the latch bolt's guide stands there). No web under 0.5. Deburr, break edges; flat "
                                 "within 0.3. Drawing issue C (round r4, 30 Nov 2026: dia 72.4, was 73.6; the cut at the guide)."])):
        if not want(pn):
            continue
        prt = by[pn]
        bb = prt.shape.BoundingBox()
        face = prt.shape.faces("<Z") if hasattr(prt.shape, "faces") else None
        wp = cq.Workplane("XY").add(prt.shape.translate(V(0, 0, -bb.zmin)).faces("<Z"))
        path, dxf = LD.sheet_drawing(pn, prt, wp, notes)
        out += [path, dxf]
    import puck_head
    import puck_drum
    if want("M-S01"):                                                          # r4 (joint package): flanged sleeve
        prt = puck_drum.Part("M-S01", "column-sleeve", "Column sleeve r4, flanged: barrel dia 5.00 x 2.90, flange dia 6.6 x 0.80, bore 3.2, SUS304", "puck",
                             "CNC_STEEL", "stainless steel SUS304", shape=puck_drum.column_sleeve_local(), density=P["rho"]["SS"])
        LD.GENERAL.append("Quantity 6 (4 used, 2 spare). No finish: SUS304 as machined, deburred.")
        try:
            out.append(LD.drawing("M-S01", {"M-S01": prt}, flanged_sleeve_spec()))
        finally:
            LD.GENERAL.pop()
    if want("M-F02"):                                                          # r4 (joint package): turned pilot sleeve
        out.append(LD.drawing("M-F02", {"M-F02": by["M-F02"]}, pilot_sleeve_spec()))
    for pn, name, L, tol_txt, title in (("M-S02", "floor-spacer", puck_head.SPACER_H, "(0.05 under the head floor's 3.0 boss)", "Head-floor spacer dia 5 x 2.95, bore 3.2, SUS304"),):
        if not want(pn):
            continue
        prt = _single(pn, name, L, title)
        LD.GENERAL.append("Quantity 6 (4 used, 2 spare). No finish: SUS304 as machined, deburred.")
        try:
            out.append(LD.drawing(pn, {pn: prt}, turned_spec(pn, L, tol_txt)))
        finally:
            LD.GENERAL.pop()
    print("  %d drawing files in %.0f s" % (len(out), time.time() - t0))
    for f in out:
        print("   ", os.path.relpath(f, os.path.dirname(os.path.abspath(__file__))))
    return out


def _gate(path, text):
    """The lid helper's title block takes its gate text from a constant; the G1 note is written on the drawing's first line by re-saving
    is not possible with matplotlib, so the gate is stated in the file name list of PARTS_PUCK.md and in the drawing's notes (GENERAL)."""
    return path


if __name__ == "__main__":
    main(sys.argv[1:] or None)
