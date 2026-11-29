"""Figures of the routed head board for DESIGN.md section 9 (run with kpython after make_board.py and silk.py).

    kpython layout_stats.py      -> reports/layout_stats.txt
"""
import math
import os
from collections import defaultdict

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
b = pcbnew.LoadBoard(os.path.join(HERE, "P1_M-E01_head-board.kicad_pcb"))
CX = CY = 150.0


def cad(v):
    return (pcbnew.ToMM(v.x) - CX, CY - pcbnew.ToMM(v.y))


out = []
bb = b.GetBoardEdgesBoundingBox()
out.append(f"outline box: {pcbnew.ToMM(bb.GetWidth()):.2f} x {pcbnew.ToMM(bb.GetHeight()):.2f} mm; "
           f"copper layers {b.GetCopperLayerCount()}; thickness {pcbnew.ToMM(b.GetDesignSettings().GetBoardThickness()):.2f} mm")
n_f = sum(1 for fp in b.GetFootprints() if fp.GetLayer() == pcbnew.F_Cu)
n_b = sum(1 for fp in b.GetFootprints() if fp.GetLayer() == pcbnew.B_Cu)
out.append(f"footprints: {n_f} top, {n_b} bottom")
length = defaultdict(float)
count = defaultdict(int)
vias = 0
minw = {}
for t in b.GetTracks():
    if t.GetClass() == "PCB_VIA":
        vias += 1
        continue
    ln = b.GetLayerName(t.GetLayer())
    length[ln] += pcbnew.ToMM(t.GetLength())
    count[ln] += 1
    net = t.GetNetname().lstrip("/")
    w = pcbnew.ToMM(t.GetWidth())
    minw[net] = min(minw.get(net, 9), w)
for ln in sorted(length):
    out.append(f"tracks on {ln}: {count[ln]} segments, {length[ln]:.0f} mm")
out.append(f"vias: {vias} (0.6/0.3 mm)")
for net in ("VBUS", "VSYS", "+3V3", "+3V3_SW", "BAT_P", "BAT_RAW_P", "BAT_RAW_N", "VBAT_SW", "GND", "BB_L1", "BB_L2"):
    if net in minw:
        out.append(f"narrowest track on {net}: {minw[net]:.3f} mm")
for z in b.Zones():
    if z.GetIsRuleArea():
        continue
    for lay in z.GetLayerSet().Seq():
        if z.HasFilledPolysForLayer(lay):
            area = z.GetFilledPolysList(lay).Area() / 1e12
            out.append(f"zone {z.GetNetname().lstrip('/'):10s} on {b.GetLayerName(lay)}: {area:.0f} mm2 filled")
out.append("test pads:")
for fp in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
    if fp.GetReference().startswith("TP"):
        x, y = cad(fp.GetPosition())
        out.append(f"  {fp.GetReference():5s} {fp.Pads()[0].GetNetname().lstrip('/'):8s} at ({x:6.2f}, {y:6.2f})")
open(os.path.join(HERE, "reports", "layout_stats.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
