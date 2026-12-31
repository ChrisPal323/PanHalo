#!/usr/bin/env python3
"""Board 20: checks of the finished board file that DRC does not make.   kpython check_layout.py [board.kicad_pcb]
Each line stands for one fault that a review of revision 2 found. Writes reports/layout_check.txt."""
import math
import os
import sys

import pcbnew
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

import build_board as BB
import routing as R

F, B, I1, I2 = R.F, R.B, R.I1, R.I2
b = pcbnew.LoadBoard(sys.argv[1] if len(sys.argv) > 1 else BB.PCB)
name = lambda n: n.lstrip("/")
out, bad = [], 0


def ok(what, cond, ev):
    global bad
    bad += not cond
    out.append(f"{'PASS' if cond else 'FAIL'}  {what}: {ev}")


pads = [(fp.GetReference(), p.GetNumber(), name(p.GetNetname()), p) for fp in b.GetFootprints() for p in fp.Pads()]
xy = lambda r, n: next(BB.BF(p.GetPosition()) for a, m, _, p in pads if a == r and m == n)
poly = {(r, n, i): R.pad_poly(p, F) for i, (r, n, _, p) in enumerate(pads) if p.IsOnLayer(F)}
tr = [t for t in b.GetTracks() if t.GetClass() != "PCB_VIA"]
vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]
line = lambda t: LineString([BB.BF(t.GetStart()), BB.BF(t.GetEnd())]).buffer(pcbnew.ToMM(t.GetWidth()) / 2)
on = lambda net, layer: [t for t in tr if name(t.GetNetname()) == net and t.GetLayer() == layer]
mm = lambda q: pcbnew.ToMM(q)

# 1. vias and solder lands. Heat lands (the big ones under U3, U4, U5, U6) have vias on purpose
heat = {("U3", "25"), ("U4", "9"), ("U5", "49"), ("U6", "41")}
lands = [(r, n, poly[(r, n, i)]) for i, (r, n, _, p) in enumerate(pads) if p.IsOnLayer(F) and p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD and p.IsOnLayer(pcbnew.F_Mask)
         and (r, n) not in heat and poly[(r, n, i)] is not None and p.GetDrillSize().x == 0]
near = []
for v in vias:
    q = Point(BB.BF(v.GetPosition()))
    for r, n, g in lands:
        d = g.distance(q) - mm(v.GetDrillValue()) / 2
        if d < 0.15:
            near.append(f"{r}.{n} {d:.2f}")
ok("no via hole within 0.15 of a solder land (own net too)", not near, f"{len(vias)} vias, {len(near)} too near {near[:8]}")

# 2. charger: switching copper and the middle-cell wire
ok("charger switching net CHG_SW only on the top", not [t for l in (B, I1, I2) for t in on("CHG_SW", l)] and not [v for v in vias if name(v.GetNetname()) == "CHG_SW"], "looked for tracks below and vias")
allshape = lambda net: [(None if t.GetClass() == "PCB_VIA" else t.GetLayer(), Point(BB.BF(t.GetPosition())).buffer(mm(t.GetWidth(F)) / 2) if t.GetClass() == "PCB_VIA" else line(t)) for t in b.GetTracks() if name(t.GetNetname()) == net]
mid = allshape("CHG_MID")
gap = min(p.distance(q) for n in ("CHG_SW", "CHG_BTST") for l, p in allshape(n) for k, q in mid if l == k or l is None or k is None)
xl = min(p.distance(q) for n in ("CHG_SW", "CHG_BTST") for l, p in allshape(n) for k, q in mid)
length = sum(mm(t.GetLength()) for t in tr if name(t.GetNetname()) == "CHG_MID")
ok("middle-cell sense wire at least 1.0 from the charger's switching tracks", gap >= 1.0, f"{gap:.2f} on one layer, {xl:.2f} seen from above; the wire is {length:.1f} long")
ok("its 330 ohm resistor stands at the chip", math.dist(xy("U3", "9"), xy("R9", "2")) < 2.0, f"pin 9 to R9 {math.dist(xy('U3', '9'), xy('R9', '2')):.2f}")

# 3. motor driver
d = {k: math.dist(xy("U6", p), xy(c, "1")) for k, p, c in (("DVDD, C19", "1", "C19"), ("AVDD, C20", "27", "C20"))}
ok("driver's own capacitors within 2.0 of their pins", max(d.values()) < 2.0, ", ".join(f"{k} {v:.1f}" for k, v in d.items()))
w = [(mm(t.GetLength()), mm(t.GetWidth())) for t in on("DRV_BUCK", F)]
thin = sum(l for l, q in w if q < 0.45)
ok("driver feedback track 0.5 wide except at the pin", thin < 1.4, f"{thin:.1f} of {sum(l for l, _ in w):.1f} is thinner")
gnd = []
for z in b.Zones():
    if not z.GetIsRuleArea() and name(z.GetNetname()) == "GND" and z.IsOnLayer(F):
        s = z.GetFilledPolysList(F)
        gnd += [Polygon([BB.BF(s.Outline(i).CPoint(k)) for k in range(s.Outline(i).PointCount())]).buffer(0) for i in range(s.OutlineCount())]
probe = LineString([(-10.6, 23.2), (-10.6, 24.7)])
ok("ground copper between the driver's switching and feedback tracks", any(g.intersects(probe) and g.contains(Point(-10.4, 24.01)) for g in gnd), "at x -10.4, y 24.0")

# 4. aerial: what is left in front of the module, inside the board
zone = box(-45, -8.2, -39.25, 8.2)
under = R.ANT
area = {}
for l, n in ((F, "top"), (I1, "layer 2"), (I2, "layer 3"), (B, "bottom")):
    g = []
    for z in b.Zones():
        if not z.GetIsRuleArea() and z.IsOnLayer(l):
            s = z.GetFilledPolysList(l)
            g += [Polygon([BB.BF(s.Outline(i).CPoint(k)) for k in range(s.Outline(i).PointCount())]).buffer(0) for i in range(s.OutlineCount())]
    g += [line(t) for t in tr if t.GetLayer() == l] + [Point(BB.BF(v.GetPosition())).buffer(0.3) for v in vias]
    if l == F:
        g += [q for (r, _, _), q in poly.items() if q is not None and r != "U5"]
    u = unary_union(g)
    area[n] = (u.intersection(zone).area, u.intersection(under).area)
ok("aerial: no copper under it on any layer", all(v[1] < 0.01 for v in area.values()), ", ".join(f"{k} {v[1]:.2f}" for k, v in area.items()) + " mm2")
ok("aerial: no plane in front of it", area["layer 2"][0] < 1 and area["layer 3"][0] < 1 and area["bottom"][0] < 6, "copper left in front: " + ", ".join(f"{k} {v[0]:.1f}" for k, v in area.items()) + " mm2 (revision 2 had 48 on layer 3)")

# 5. cell holes
h = {n: xy("BT1", n) for n in "123"}
g = {n: next(poly[(r, m, i)] for i, (r, m, _, p) in enumerate(pads) if r == "BT1" and m == n) for n in "123"}
gaps = {a + c: g[a].distance(g[c]) for a, c in ("12", "13", "23")}
ok("cell holes at least 4.5 apart, solder lands at least 2.0", min(math.dist(h[a], h[c]) for a, c in ("12", "13", "23")) >= 4.5 and min(gaps.values()) >= 2.0,
   f"minus-plus {math.dist(h['1'], h['3']):.2f} (gap {gaps['13']:.2f}), minus-middle {math.dist(h['1'], h['2']):.2f}, middle-plus {math.dist(h['2'], h['3']):.2f}")
low = min(p[1] for p in h.values()) - 0.85
ok("cell holes behind the cells in both lids", low > 34.9 + 0.4, f"lowest hole edge y {low:.2f}; the cells end at 34.4 (R5) and 34.9 (ABS, board sits 0.5 forward)")
bare = min((g[n].distance(q), f"{r}.{m}", n) for n in "123" for r, m, q in lands)
ok("solder iron: nearest other land to a cell land", bare[0] >= 1.2, f"{bare[0]:.2f} ({bare[1]} to hole {bare[2]})")
hole = [Point(h[n]).buffer(1.2) for n in "13"]
dm = min(line(t).distance(q) for t in on("PACK_MID", B) for q in hole)
ok("middle-wire track on the bottom away from the minus and plus rings", dm >= 1.0, f"{dm:.2f}")

# 6. motor lands beside the two LEDs (body 1.6 x 0.8)
from shapely.affinity import rotate, translate  # noqa: E402
led = {r: translate(rotate(box(-0.8, -0.4, 0.8, 0.4), b.FindFootprintByReference(r).GetOrientationDegrees(), origin=(0, 0)), *BB.BF(b.FindFootprintByReference(r).GetPosition())) for r in ("D44", "D45")}
m = min((q.distance(poly[(r, n, i)]), x) for x, q in led.items() for i, (r, n, _, p) in enumerate(pads) if r == "J2")
ok("motor lands to the LED bodies beside them", m[0] >= 0.9, f"{m[0]:.2f} at {m[1]} (revision 2: 0.80 by the same measure)")
# table for the board house's preview: where pin 1 lies, seen from above with the USB socket at the top
side = lambda v, w: " ".join(x for x in (("top" if w > 0.35 else "bottom" if w < -0.35 else ""), ("right" if v > 0.35 else "left" if v < -0.35 else "")) if x)
rows = []
for r in ["U1", "U2", "U3", "U4", "U5", "U6"] + [f"Q{i}" for i in range(1, 9)] + ["D1", "D2"]:
    c = b.FindFootprintByReference(r)
    one = [BB.BF(p.GetPosition()) for a, m, _, p in pads if a == r and m == "1"][0]
    allp = [BB.BF(p.GetPosition()) for a, m, _, p in pads if a == r and m]
    cx, cy = [(min(q[i] for q in allp) + max(q[i] for q in allp)) / 2 for i in (0, 1)]
    k = max(abs(one[0] - cx), abs(one[1] - cy))
    three = [BB.BF(p.GetPosition()) for a, m, _, p in pads if a == r and m == "3"][0] if r[0] == "Q" or r == "D2" else None
    rows.append(f"{r}: pin 1 {side((one[0] - cx) / k, (one[1] - cy) / k)}" + (f"; single leg (pin 3) {side(*[(three[i] - (cx, cy)[i]) / max(abs(three[0] - cx), abs(three[1] - cy)) for i in (0, 1)])}" if three else ""))
ccw = 0
for i in range(11, 47):
    k1, k2 = xy(f"D{i}", "1"), xy(f"D{i}", "2")
    ccw += k2[0] * k1[1] - k2[1] * k1[0] > 0
ok("all 36 LEDs point the same way round the ring", ccw == 36, f"cathode (pin 1) at the counter-clockwise end in {ccw} of 36, seen from above")
open(os.path.join(BB.HERE, "reports", "pin1.txt"), "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
out.append(f"{bad} faults")
open(os.path.join(BB.HERE, "reports", "layout_check.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(1 if bad else 0)
