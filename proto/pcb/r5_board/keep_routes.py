"""Board 20: write down the autorouter's tracks and vias of an older board file, so that the next revision can keep them.
   kpython keep_routes.py old_board.kicad_pcb "revision 3"      -> kept_routes.json
The autorouter (gridroute) finds new paths for every net each time it runs, also far from a change. Revision 4 was to change
only what its list of changes asks for, so routing.kept() puts the old paths back first, net by net, where they still fit; the
autorouter then routes only the nets that are left open. Autorouted copper is known by its lock: scripted tracks and vias are
locked, the autorouter's are not; the loose GND vias are the stitching vias of routing.stitch() and are not kept here.
Run it once, on the board file of the revision before; the file it writes belongs to the project."""
import hashlib
import json
import os
import sys

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
b = pcbnew.LoadBoard(sys.argv[1])
M = lambda p: [round(pcbnew.ToMM(p.x) - 100, 4), round(100 - pcbnew.ToMM(p.y), 4)]
tracks, vias = [], []
for t in b.GetTracks():
    n = t.GetNetname().lstrip("/")
    if t.IsLocked() or n in ("GND", "VBAT"):
        continue
    if t.GetClass() == "PCB_VIA":
        vias.append([n] + M(t.GetPosition()) + [round(pcbnew.ToMM(t.GetWidth(pcbnew.F_Cu)), 4), round(pcbnew.ToMM(t.GetDrillValue()), 4)])
    else:
        tracks.append([n, "F" if t.GetLayer() == pcbnew.F_Cu else "B", round(pcbnew.ToMM(t.GetWidth()), 4)] + M(t.GetStart()) + M(t.GetEnd()))
out = {"from": sys.argv[2] if len(sys.argv) > 2 else os.path.basename(sys.argv[1]), "board_sha256": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest(),
       "frame": "model frame, mm: x right, y to the back (USB); KiCad x = 100 + x, y = 100 - y",
       "tracks": sorted(tracks), "vias": sorted(vias)}
json.dump(out, open(os.path.join(HERE, "kept_routes.json"), "w"), indent=0)
print(f"{len(tracks)} track pieces and {len(vias)} vias of {len({t[0] for t in tracks})} nets written to kept_routes.json")
