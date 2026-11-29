"""Reviewer's pad dump: for every footprint on a board, list pads in footprint coordinates
(as placed, rotation removed), plus board position, rotation and side. Usage:
kpython dump_pads.py board.kicad_pcb out.json"""
import sys, json, math, pcbnew
b = pcbnew.LoadBoard(sys.argv[1])
out = {}
for fp in b.GetFootprints():
    ref = fp.GetReference()
    pos = fp.GetPosition(); rot = fp.GetOrientationDegrees()
    a = -math.radians(rot)
    pads = []
    for p in fp.Pads():
        pp = p.GetPosition()
        dx = (pp.x - pos.x) / 1e6; dy = (pp.y - pos.y) / 1e6
        # undo footprint rotation (KiCad: y down, ccw positive angle)
        lx = dx * math.cos(a) + dy * math.sin(a)
        ly = -dx * math.sin(a) + dy * math.cos(a)
        if fp.IsFlipped():
            lx = -lx
        s = p.GetSize()
        net = p.GetNetname()
        pads.append([p.GetNumber(), round(lx, 3), round(ly, 3), round(s.x / 1e6, 3), round(s.y / 1e6, 3),
                     round((p.GetOrientationDegrees() - rot) % 180, 1), net,
                     round(p.GetDrillSize().x / 1e6, 3)])
    out[ref] = dict(lib=str(fp.GetFPID().GetUniStringLibId()), value=fp.GetValue(),
                    x=round(pos.x / 1e6, 3), y=round(pos.y / 1e6, 3), rot=rot,
                    side='B' if fp.IsFlipped() else 'T', pads=pads)
json.dump(out, open(sys.argv[2], 'w'), indent=0)
print(len(out), 'footprints')
