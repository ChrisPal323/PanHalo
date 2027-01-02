#!/usr/bin/env python3
"""Board 20: build the board from the netlist and placement.py.   kpython build_board.py place|route|finish ..."""
import csv
import math
import os
import sys

import pcbnew
from shapely.geometry import Polygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
from kicadgen import kipcb  # noqa: E402
from kicadgen.kipcb import BoardBuilder, mm, pt  # noqa: E402
import placement as PL  # noqa: E402

kipcb.PROJECT_LIBS["p20"] = os.path.join(HERE, "lib", "p20.pretty")
NAME = "P1_R5_board20"
PCB = os.path.join(HERE, NAME + ".kicad_pcb")
K = lambda x, y: (100 + x, 100 - y)
BF = lambda p: (pcbnew.ToMM(p.x) - 100, 100 - pcbnew.ToMM(p.y))
RIM = [(float(r["x_model"]), float(r["y_model"])) for r in csv.DictReader(open(os.path.join(HERE, "reports", "outline.csv")))]
SHAPE = Polygon(RIM)


def outline(bb):
    b = bb.board
    pts = RIM if RIM[0] != RIM[-1] else RIM[:-1]
    s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_POLY)
    v = pcbnew.VECTOR_VECTOR2I()
    for p in pts:
        v.append(pt(*K(*p)))
    s.SetPolyPoints(v)
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.05))
    s.SetFilled(False)
    b.Add(s)
    x0, y0, x1, y1 = SHAPE.bounds
    b.GetDesignSettings().SetAuxOrigin(pt(*K(x0, y0)))
    bb.outline = (100 + x0, 100 - y1, 100 + x1, 100 - y0)


def build_place():
    bb = BoardBuilder(PCB, NAME + ".kicad_sch", title="PanHalo R5 board 20", rev="4", date="2027-01-02", company="PanHalo", thickness=1.0, layers=4)
    bb.load_netlist(os.path.join(HERE, NAME + ".net"), extra_fields=("LCSC", "MPN", "Manufacturer", "JLC_Tier", "LCSC_Status", "JLC_Rotation", "JLC_Offset"))
    miss = set(bb.fps) ^ set(PL.P)
    if miss:
        raise SystemExit(f"placement and netlist differ: {sorted(miss)}")
    for ref, (x, y, r) in PL.P.items():
        bb.place(ref, *K(x, y), rot=r)
    for i, (x, y) in enumerate(PL.FID):
        fp = kipcb.load_footprint("Fiducial:Fiducial_1mm_Mask2mm")
        fp.SetReference(f"FID{i + 1}")
        fp.SetAttributes(fp.GetAttributes() | pcbnew.FP_BOARD_ONLY | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
        bb.board.Add(fp)
        fp.SetPosition(pt(*K(x, y)))
        bb.fps[f"FID{i + 1}"] = fp
    outline(bb)
    return bb


def crt(fp):
    o = fp.GetCourtyard(pcbnew.F_CrtYd)
    if not o.OutlineCount():
        return None
    return unary_union([Polygon([BF(o.Outline(k).CPoint(i)) for i in range(o.Outline(k).PointCount())]).buffer(0) for k in range(o.OutlineCount())])


def check_place(bb):
    c = {r: crt(f) for r, f in bb.fps.items()}
    refs = [r for r in sorted(c) if c[r] is not None]
    n = 0
    for i, a in enumerate(refs):
        if a != "J1" and not SHAPE.buffer(-0.0).contains(c[a]):
            print("courtyard over the edge:", a, round(c[a].difference(SHAPE).area, 2)); n += 1
        for b in refs[i + 1:]:
            ar = c[a].intersection(c[b]).area
            if ar > 1e-3:
                print("overlap", a, b, round(ar, 2)); n += 1
    print("placement problems:", n)


if __name__ == "__main__":
    bb = build_place()
    check_place(bb)
    if sys.argv[1] == "place":
        bb.save()
    elif sys.argv[1] == "route":
        import routing
        routing.run(bb)
    elif sys.argv[1] == "finish":
        import routing
        routing.finish(bb)
