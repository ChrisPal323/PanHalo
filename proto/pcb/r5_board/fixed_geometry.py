#!/usr/bin/env python3
"""Fixed geometry of board 20 for the layout engineer, and a check that the fixed parts fit each other.
Model coordinates: seen from above, x right, y to the back (USB), angles counter-clockwise from +x.
KiCad: x_k = 100 + x, y_k = 100 - y. Writes reports/fixed_positions.csv, reports/outline.csv, reports/fixed_geometry.txt."""
import csv
import math
import os
import re
import sys

from shapely.affinity import rotate, translate
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = "/opt/kicad9-root/usr/share/kicad/footprints"
MOUTH = 46.08                 # y of the socket's mouth, as in the CAD model


def tang_box(r0, r1, w, ang):  # box from radius r0 to r1, w wide, at angle ang
    return rotate(box(r0, -w / 2, r1, w / 2), ang, origin=(0, 0))


disc = Point(0, 0).buffer(44.0, quad_segs=180)
nend = MOUTH - 6.60
usb = unary_union([box(-4.62, nend, 4.62, 47)] +
                  [Point(s * 4.22, nend - 0.35 + 0.40 - 0.0).buffer(0.40, quad_segs=24) for s in (-1, 1)] +     # relief for the router at the corners
                  [box(min(s * 4.0, s * 6.30), 43.05, max(s * 4.0, s * 6.30), 47) for s in (-1, 1)])            # room for the unused front pegs
cuts = {"USB notch": usb, "wire notch 112": tang_box(41.5, 47, 8.0, 112)}
for a in (270, 0, 180, 75):
    cuts[f"cap leg notch {a}"] = tang_box(41.9, 47, 8.6, a)
board = disc.difference(unary_union(list(cuts.values())))
assert board.geom_type == "Polygon", board.geom_type

# ------------------------------------------------ LED ring: 36, group 1 starts at the back and goes clockwise
ang = [98 + 0.0] + [105 + 10 * k for k in range(34)] + [442]             # the model's even ring, 98 .. 82+360
ang = [a - 360 if a > 360 else a for a in ang]
MOVE = {98: 101.4, 105: 105.8, 115: 118.2, 82: 78.4, 75: 73.0}           # moved for the socket, the wires and the motor pads
R_LED = {105.8: 40.6, 118.2: 40.6}
leds = []
for a in sorted((MOVE.get(a, a) for a in ang), key=lambda a: (90 - a) % 360):
    leds.append((a, R_LED.get(a, 40.9)))


def fp_shapes(path):
    """pads and courtyard box of a footprint, footprint coordinates with y UP"""
    t = open(path).read()
    pads = []
    for m in re.finditer(r'\(pad "([^"]*)" (\w+) (\w+)\s*\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)\s*\(size ([\d.]+) ([\d.]+)\)', t):
        x, y, r, w, h = float(m[4]), -float(m[5]), float(m[6] or 0), float(m[7]), float(m[8])
        pads.append((m[1], rotate(box(x - w / 2, y - h / 2, x + w / 2, y + h / 2), r)))
    xs, ys = [], []
    for m in re.finditer(r'\(fp_(?:line|rect|poly)((?:(?!\(fp_).)*?)\(layer "F\.CrtYd"\)', t, re.S):
        for q in re.finditer(r'\((?:start|end|xy) ([-\d.]+) ([-\d.]+)\)', m[1]):
            xs.append(float(q[1])); ys.append(-float(q[2]))
    return pads, (box(min(xs), min(ys), max(xs), max(ys)) if xs else None)


def place(shape, x, y, r):
    return translate(rotate(shape, r, origin=(0, 0)), x, y)


LIB = os.path.join(HERE, "lib", "p20.pretty")
fps = {"LED": fp_shapes(f"{FPS}/LED_SMD.pretty/LED_0603_1608Metric.kicad_mod"), "J1": fp_shapes(f"{LIB}/USB_C_SHOUHAN_16P_CB0.8.kicad_mod"),
       "J2": fp_shapes(f"{LIB}/MotorPads_3.kicad_mod"), "SW1": fp_shapes(f"{LIB}/SW_Push_1P1T_XKB_TS-1187A.kicad_mod")}
pol = lambda r, a: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
fixed = [("J1", "J1", 0.0, MOUTH, 180.0), ("SW1", "SW1", 0.0, 0.0, 0.0), ("J2", "J2", *pol(38.6, 112), 22.0)]
for i, (a, r) in enumerate(leds):
    fixed.append((f"D{11 + i}", "LED", *pol(r, a), (a - 90) % 360))

out, bad = [], []
items = []
for ref, k, x, y, r in fixed:
    pads, cy = fps[k]
    items.append((ref, [(n, place(p, x, y, r)) for n, p in pads], place(cy, x, y, r) if cy else None))
# courtyard of the socket is not a rectangle: use its real outline
cyJ = Polygon([(-6.42, 8.15), (6.42, 8.15), (6.42, 4.9), (6.1, 4.9), (6.1, -0.25), (-6.1, -0.25), (-6.1, 4.9), (-6.42, 4.9)])
items[0] = (items[0][0], items[0][1], place(cyJ, 0, MOUTH, 180))
rim = board.exterior
edge = []
for ref, pads, cy in items:
    d = min(p.distance(rim) if board.contains(p) else -1 for _, p in pads)
    edge.append((d, ref))
    # revision 4: the socket's 16 signal lands stand at the maker's place, 0.20 from the end of the notch (JLC's limit); all else keeps 0.30
    need = {n: (0.30 if ref != "J1" or n == "S1" else 0.20) for n, _ in pads}
    if any((p.distance(rim) if board.contains(p) else -1) < need[n] - 0.001 for n, p in pads):
        bad.append(f"{ref}: copper {d:.3f} from the board edge ({min(need.values()):.2f} needed)")
near = []
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        d = min(p.distance(q) for _, p in items[i][1] for _, q in items[j][1])
        near.append((d, items[i][0], items[j][0]))
        if d < 0.2:
            bad.append(f"{items[i][0]}-{items[j][0]}: pads {d:.3f} apart")
        if items[i][2] and items[j][2] and items[i][2].intersection(items[j][2]).area > 1e-6:
            bad.append(f"{items[i][0]}-{items[j][0]}: courtyards overlap")
# the three motor wires lie straight from the notch to their pads: no LED under them (wire 1.7 wide)
for k in (-2.0, 0, 2.0):
    wire = rotate(box(38, k - 0.85, 47, k + 0.85), 112, origin=(0, 0))
    for ref, pads, cy in items:
        if ref.startswith("D") and any(p.intersects(wire) for _, p in pads):
            bad.append(f"{ref} lies under a motor wire")
    if not cuts["wire notch 112"].buffer(0.01).contains(rotate(box(41.6, k - 0.85, 44, k + 0.85), 112, origin=(0, 0))):
        bad.append("a motor wire does not fit the wire notch")
out.append(f"board: one piece, area {board.area:.0f} mm2, box x {board.bounds[0]:.2f}..{board.bounds[2]:.2f}, y {board.bounds[1]:.2f}..{board.bounds[3]:.2f}")
out.append("least copper to edge: " + ", ".join(f"{r} {d:.2f}" for d, r in sorted(edge)[:5]))
out.append("closest pads of different fixed parts: " + ", ".join(f"{a}-{b} {d:.2f}" for d, a, b in sorted(near)[:5]))
sp = [(a - b) % 360 for (a, _), (b, _) in zip(leds, leds[1:] + leds[:1])]
out.append("LED spacing around the ring (degrees, even = 10): " + ", ".join(f"{s:.1f}" for s in sp if abs(s - 10) > 0.01))
out.append("problems: " + (str(len(bad)) if bad else "none"))
out += bad
os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
with open(os.path.join(HERE, "reports", "fixed_positions.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ref", "x_model", "y_model", "rotation_deg", "x_kicad", "y_kicad", "angle_on_ring", "radius", "group"])
    for ref, k, x, y, r in fixed:
        i = int(ref[1:]) - 11 if k == "LED" else None
        w.writerow([ref, f"{x:.3f}", f"{y:.3f}", f"{r:.1f}", f"{100 + x:.3f}", f"{100 - y:.3f}"] + ([leds[i][0], leds[i][1], i // 12 + 1] if k == "LED" else ["", "", ""]))
with open(os.path.join(HERE, "reports", "outline.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["x_model", "y_model", "x_kicad", "y_kicad"])
    for x, y in rim.simplify(0.002).coords:
        w.writerow([f"{x:.3f}", f"{y:.3f}", f"{100 + x:.3f}", f"{100 - y:.3f}"])
open(os.path.join(HERE, "reports", "fixed_geometry.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(1 if bad else 0)
