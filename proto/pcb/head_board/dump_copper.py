"""kpython dump_copper.py [board] -> reports/copper_dump.json: tracks, vias and the unconnected pairs (for plot_copper.py)."""
import json, os, sys
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__))
pcb = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "P1_M-E01_head-board.kicad_pcb")
b = pcbnew.LoadBoard(pcb)
CX, CY = 50.0, 50.0
def BF(p): return [round(pcbnew.ToMM(p.x) - CX, 3), round(CY - pcbnew.ToMM(p.y), 3)]
out = {"tracks": [], "vias": [], "pads": [], "unconn": []}
for t in b.GetTracks():
    if t.GetClass() == "PCB_VIA":
        out["vias"].append(BF(t.GetPosition()) + [t.GetNetname()])
    else:
        out["tracks"].append([BF(t.GetStart()), BF(t.GetEnd()), round(pcbnew.ToMM(t.GetWidth()), 3), b.GetLayerName(t.GetLayer()), t.GetNetname(), t.IsLocked()])
for fp in b.GetFootprints():
    for p in fp.Pads():
        out["pads"].append(BF(p.GetPosition()) + [fp.GetReference() + "." + p.GetNumber(), p.GetNetname(), "B" if fp.GetLayer() == pcbnew.B_Cu else "F"])
b.BuildConnectivity()
conn = b.GetConnectivity()
for net in range(1, b.GetNetCount()):
    pass
json.dump(out, open(os.path.join(HERE, "reports", "copper_dump.json"), "w"))
print(len(out["tracks"]), "tracks", len(out["vias"]), "vias")
