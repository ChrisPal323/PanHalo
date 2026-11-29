"""Dump the head board's geometry to JSON for plot_board.py and the layout checks (run with kpython).

    kpython board_dump.py [board.kicad_pcb] [out.json]

Coordinates are in the CAD frame of DESIGN.md: board centre at (0, 0), x to the right, y up (toward the
USB-C), seen from the top; bottom-side parts are given at their top-view position.
"""
import json
import os
import sys

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "P1_M-E01_head-board.kicad_pcb")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "reports", "board_dump.json")
CX, CY = 150.0, 150.0


def c(v):
    return (round(pcbnew.ToMM(v.x) - CX, 4), round(CY - pcbnew.ToMM(v.y), 4))


def poly_pts(sps):
    out = []
    for i in range(sps.OutlineCount()):
        ol = sps.Outline(i)
        out.append([c(ol.CPoint(k)) for k in range(ol.PointCount())])
    return out


b = pcbnew.LoadBoard(PCB)
data = {"footprints": [], "tracks": [], "vias": [], "zones": [], "drawings": []}
for fp in b.GetFootprints():
    side = "B" if fp.GetLayer() == pcbnew.B_Cu else "F"
    cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == "B" else pcbnew.F_CrtYd)
    pads = []
    for p in fp.Pads():
        sh = p.GetEffectivePolygon(pcbnew.F_Cu if side == "F" or p.HasHole() else pcbnew.B_Cu, pcbnew.ERROR_INSIDE) \
            if hasattr(p, "GetEffectivePolygon") else None
        pads.append({"num": p.GetNumber(), "net": p.GetNetname(), "xy": c(p.GetPosition()),
                     "hole": p.HasHole(), "drill": round(pcbnew.ToMM(p.GetDrillSize().x), 3),
                     "size": [round(pcbnew.ToMM(p.GetSize().x), 3), round(pcbnew.ToMM(p.GetSize().y), 3)],
                     "poly": poly_pts(sh) if sh is not None else []})
    data["footprints"].append({"ref": fp.GetReference(), "value": fp.GetValue(), "side": side,
                               "xy": c(fp.GetPosition()), "rot": fp.GetOrientationDegrees(),
                               "fpid": fp.GetFPIDAsString(),
                               "courtyard": poly_pts(cy) if cy.OutlineCount() else [], "pads": pads})
for t in b.GetTracks():
    if t.GetClass() == "PCB_VIA":
        data["vias"].append({"xy": c(t.GetPosition()), "d": round(pcbnew.ToMM(t.GetWidth(pcbnew.F_Cu)), 3),
                             "drill": round(pcbnew.ToMM(t.GetDrillValue()), 3), "net": t.GetNetname()})
    else:
        data["tracks"].append({"a": c(t.GetStart()), "b": c(t.GetEnd()), "w": round(pcbnew.ToMM(t.GetWidth()), 3),
                               "layer": "F" if t.GetLayer() == pcbnew.F_Cu else "B", "net": t.GetNetname(),
                               "locked": t.IsLocked()})
for z in b.Zones():
    layers = [b.GetLayerName(l) for l in z.GetLayerSet().Seq()]
    item = {"net": z.GetNetname(), "layers": layers, "rule_area": z.GetIsRuleArea(),
            "outline": poly_pts(z.Outline()), "filled": {}}
    for l in z.GetLayerSet().Seq():
        if z.HasFilledPolysForLayer(l):
            item["filled"][b.GetLayerName(l)] = poly_pts(z.GetFilledPolysList(l))
    data["zones"].append(item)
for d in b.GetDrawings():
    if d.GetClass() in ("PCB_TEXT",):
        data["drawings"].append({"text": d.GetText(), "xy": c(d.GetPosition()), "layer": b.GetLayerName(d.GetLayer())})
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(data, open(OUT, "w"))
print(f"board_dump: {len(data['footprints'])} footprints, {len(data['tracks'])} tracks, {len(data['vias'])} vias, "
      f"{len(data['zones'])} zones -> {OUT}")
