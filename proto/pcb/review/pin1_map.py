"""Reviewer: where pin 1 (or the polarity pin) of every polarised part lands, in the placement file's frame
(origin = drill/place origin, X right, Y up, seen from the top of the board, bottom parts seen through the board).
kpython pin1_map.py board.kicad_pcb cpl.csv"""
import sys, csv, math, pcbnew
b = pcbnew.LoadBoard(sys.argv[1])
ox, oy = [v / 1e6 for v in b.GetDesignSettings().GetAuxOrigin()]
cpl = {r['Designator']: r for r in csv.DictReader(open(sys.argv[2]))}
POL = ('U', 'Q', 'D', 'J', 'BZ', 'SW')
def compass(dx, dy):
    a = math.degrees(math.atan2(dy, dx)) % 360
    names = ['right', 'upper-right', 'top', 'upper-left', 'left', 'lower-left', 'bottom', 'lower-right']
    return names[int(((a + 22.5) % 360) // 45)], a
for fp in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
    ref = fp.GetReference()
    if ref not in cpl or not ref.startswith(POL) or ref.startswith('JP'):
        continue
    pads = [p for p in fp.Pads() if p.GetNumber() in ('1', 'A1', 'K')] or [p for p in fp.Pads() if p.GetNumber()]
    p1 = pads[0]
    # centre of copper (all numbered pads), as JLC's preview centres the part
    ps = [p for p in fp.Pads() if p.GetNumber()]
    cx = sum(p.GetPosition().x for p in ps) / len(ps) / 1e6
    cy = sum(p.GetPosition().y for p in ps) / len(ps) / 1e6
    px, py = p1.GetPosition().x / 1e6, p1.GetPosition().y / 1e6
    name, ang = compass(px - cx, -(py - cy))
    r = cpl[ref]
    print(f"{ref:5s} {fp.GetValue()[:18]:18s} {r['Layer']:6s} rot {r['Rotation']:>4s}  pin {p1.GetNumber()} ({p1.GetNetname()[:12]}) "
          f"at {name} of the part ({ang:.0f} deg), CPL pos ({float(r['Mid X']):.2f},{float(r['Mid Y']):.2f}), "
          f"pin-1 pad at ({px-ox:.2f},{-(py-oy):.2f})")
