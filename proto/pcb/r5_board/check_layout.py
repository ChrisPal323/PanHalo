#!/usr/bin/env python3
"""Board 20: checks of the finished board file that DRC does not make.   kpython check_layout.py [board.kicad_pcb]
The first 15 lines each stand for one fault that a review of revision 2 found. The lines H1 to H9 stand for the changes of
revision 4 (STATUS.md section 2), each measured on the board file. Writes reports/layout_check.txt (and pin1.txt), but only
when it checks the project's own board file, not a scratch copy."""
import math
import os
import sys

import pcbnew
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

import build_board as BB
import routing as R

F, B, I1, I2 = R.F, R.B, R.I1, R.I2
OWN = len(sys.argv) < 2 or os.path.abspath(sys.argv[1]) == os.path.abspath(BB.PCB)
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
if OWN:
    open(os.path.join(BB.HERE, "reports", "pin1.txt"), "w").write("\n".join(rows) + "\n")
print("\n".join(rows))

# ------------------------------------------------------------------ revision 4: one line for each change H1 to H9
LAYERS = ((F, "top"), (I1, "layer 2"), (I2, "layer 3"), (B, "bottom"))
fpr = {fp.GetReference(): fp for fp in b.GetFootprints()}
val = lambda r: fpr[r].GetValue() if r in fpr else None
fld = lambda r, k: (fpr[r].GetFieldByName(k).GetText() if r in fpr and fpr[r].GetFieldByName(k) else "")
nets = lambda r: sorted(m for a, _, m, _ in pads if a == r)
onnet = lambda net: sorted(f"{a}.{n}" for a, n, m, _ in pads if m == net)
lcsc = {fld(r, "LCSC") for r in fpr} - {""}
is_open = lambda m: m == "" or m.startswith("unconnected-")


def rings(layer, skip):
    """edges of the filled copper of every pour on this layer that is not on net skip"""
    g = []
    for z in b.Zones():
        if z.GetIsRuleArea() or not z.IsOnLayer(layer) or name(z.GetNetname()) == skip:
            continue
        s = z.GetFilledPolysList(layer)
        for i in range(s.OutlineCount()):
            for o in [s.Outline(i)] + [s.Hole(i, k) for k in range(s.HoleCount(i))]:
                q = [BB.BF(o.CPoint(k)) for k in range(o.PointCount())]
                g.append((f"pour {name(z.GetNetname())}", LineString(q + q[:1])))
    return g


def others(layer, skip, near=None, reach=3.0):
    """[(what, shape)]: copper of every net but skip on this layer: pours, tracks, vias, lands"""
    g = rings(layer, skip)
    g += [(f"track {name(t.GetNetname())}", line(t)) for t in tr if t.GetLayer() == layer and name(t.GetNetname()) != skip]
    g += [(f"via {name(v.GetNetname())}", Point(BB.BF(v.GetPosition())).buffer(mm(v.GetWidth(layer)) / 2)) for v in vias if name(v.GetNetname()) != skip]
    for a, n, m, q in pads:
        if q.IsOnLayer(layer) and (m != skip or is_open(m)):
            s = R.pad_poly(q, layer)
            if s is not None:
                g.append((f"land {a}.{n}", s))
    return [(w, s) for w, s in g if near is None or s.distance(near) < reach]


# H1 USB-present divider
ok("H1 USB-present divider R7 5.1 k, R8 10 k; the 200 k number is gone",
   val("R7") == "5.1k" and fld("R7", "LCSC") == "C25905" and nets("R7") == ["VBUS", "VBUS_SNS"] and val("R8") == "10k" and fld("R8", "LCSC") == "C25744"
   and nets("R8") == ["GND", "VBUS_SNS"] and "C25764" not in lcsc and onnet("VBUS_SNS") == ["R7.2", "R8.1", "U5.19"],
   f"R7 {val('R7')} {fld('R7', 'LCSC')} {'-'.join(nets('R7'))}; R8 {val('R8')} {fld('R8', 'LCSC')} {'-'.join(nets('R8'))}; net VBUS_SNS: {' '.join(onnet('VBUS_SNS'))}; C25764 on the board: {'C25764' in lcsc}")

# H2 U2 pin 5 open
p5 = [(m, q) for a, n, m, q in pads if a == "U2" and n == "5"]
g5 = R.pad_poly(p5[0][1], F)
vb = min([(s.distance(g5), w) for w, s in others(F, "#none", g5) if w.split()[-1] == "VBUS"] +
         [(R.pad_poly(q, F).distance(g5), f"land {a}.{n}") for a, n, m, q in pads if m == "VBUS" and q.IsOnLayer(F)])
touch = [w for w, s in others(F, "#none", g5) if s.distance(g5) < 0.127 and w != "land U2.5"]
u2 = {n: m for a, n, m, _ in pads if a == "U2"}
ok("H2 U2 pin 5 open, off the USB rail; data lines and ground still on U2",
   len(p5) == 1 and is_open(p5[0][0]) and not touch and vb[0] >= 0.2 and "U2.5" not in onnet("VBUS")
   and (u2["1"], u2["6"], u2["3"], u2["4"], u2["2"]) == ("USB_DN", "USB_DN", "USB_DP", "USB_DP", "GND"),
   f"net of pin 5: '{p5[0][0] or 'none'}'; copper touching its land: {touch or 'none'}; nearest VBUS copper {vb[0]:.2f} ({vb[1]}); pins 1,6 {u2['1']}, 3,4 {u2['3']}, 2 {u2['2']}")

# H3 cell pads: other nets' copper at least 0.50 away on all four layers
worst, per, lc = (9, "", ""), [], []
for a, n, m, q in pads:
    if a != "BT1":
        continue
    lc.append(mm(q.GetLocalClearance()) if q.GetLocalClearance() is not None else 0.0)
    for l, ln in LAYERS:
        s = R.pad_poly(q, l)
        c, r = Point(BB.BF(q.GetPosition())), mm(q.GetSize(l).x) / 2          # the pad is a circle: measure from its centre, exactly
        d = min((o.distance(c) - r, w) for w, o in others(l, m, s))
        per.append(f"{'- MID +'.split()[int(n) - 1]} {ln} {d[0]:.3f}")
        worst = min(worst, (d[0], f"{d[1]} to the {'minus middle plus'.split()[int(n) - 1]} pad", ln))
ok("H3 cell pads: other nets' copper at least 0.50 away on all four layers", worst[0] >= 0.5 and lc == [0.5] * 3,
   f"least {worst[0]:.3f} ({worst[1]}, {worst[2]}); pad clearance in the footprint {sorted(set(lc))}; " + ", ".join(per))

# H4 socket lands at the maker's place; 0.20 to the notch for them, 0.30 for all other copper
edge = [d for d in b.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts]
eo = edge[0].GetPolyShape().Outline(0)
ep = [BB.BF(eo.CPoint(k)) for k in range(eo.PointCount())]
rim = LineString(ep + ep[:1])
j1 = fpr["J1"]
mouth = BB.BF(j1.GetPosition())
sig = [(n, R.pad_poly(q, F)) for a, n, m, q in pads if a == "J1" and n != "S1"]
peg = lambda y: mouth[1] - 2.10 - y                     # distance behind the front pegs, which are 2.10 behind the mouth
y0, y1 = peg(max(s.bounds[3] for _, s in sig)), peg(min(s.bounds[1] for _, s in sig))
land_edge = min(s.distance(rim) for _, s in sig)
floor = [rim.intersection(LineString([(x, 38.0), (x, 41.0)])).y for x in (-3.7, 0.0, 3.7)]      # the straight end of the notch, between its corner reliefs
wall = [abs(rim.intersection(LineString([(s * 3.0, 41.5), (s * 6.0, 41.5)])).x) for s in (-1, 1)]    # its two side walls
slots = sorted(BB.BF(q.GetPosition()) for a, n, m, q in pads if a == "J1" and n == "S1")
rest = (9, "")
for l, ln in LAYERS:
    for w, s in others(l, "#none"):
        if not (l == F and w.startswith("land J1.") and not w.endswith(".S1")):
            d = s.distance(rim)
            if d < rest[0]:
                rest = (d, f"{w}, {ln}")
ok("H4 socket lands at the maker's place, 0.20 from the notch; every other copper 0.30 from the edge; socket, slots and notch where they were",
   len(sig) == 16 and abs(y0 - 4.70) < 0.006 and abs(y1 - 5.70) < 0.006 and land_edge >= 0.2 - 0.006 and rest[0] >= 0.3 - 0.006
   and math.dist(mouth, (0, 46.08)) < 1e-3 and abs(j1.GetOrientationDegrees() % 360 - 180) < 1e-3 and all(abs(q - 39.48) < 1e-3 for q in floor) and all(abs(q - 4.62) < 1e-3 for q in wall)
   and all(math.dist(q, w) < 1e-3 for q, w in zip(slots, [(-5.62, 39.98), (5.62, 39.98)])),
   f"{len(sig)} lands from {y0:.2f} to {y1:.2f} behind the front pegs (maker 4.70 to 5.70); lands to the edge {land_edge:.3f}; other copper to the edge {rest[0]:.3f} ({rest[1]}); "
   f"mouth at ({mouth[0]:.2f}, {mouth[1]:.2f}), notch end y {floor[1]:.2f}, {wall[0] + wall[1]:.2f} wide, slots at x {slots[0][0]:.2f} and {slots[1][0]:.2f}, y {slots[0][1]:.2f}")

# H5 L3 is FNR4020S220MT on the maker's land: two lands 1.1 x 3.7 with 1.9 between them
l3 = sorted((R.pad_poly(q, F) for a, n, m, q in pads if a == "L3"), key=lambda s: s.centroid.coords[0][::-1])
dim = sorted(sorted([s.bounds[2] - s.bounds[0], s.bounds[3] - s.bounds[1]]) for s in l3)
gap3 = l3[0].distance(l3[1])
body = Point(BB.BF(fpr["L3"].GetPosition())).buffer(2.0, cap_style=3)
nb = min((R.pad_poly(q, F).distance(body), f"{a}.{n}") for a, n, m, q in pads if a not in ("L3",) and q.IsOnLayer(F) and R.pad_poly(q, F) is not None)
ok("H5 L3 is FNR4020S220MT (C167838) on the maker's land",
   fld("L3", "LCSC") == "C167838" and fld("L3", "MPN") == "FNR4020S220MT" and val("L3") == "22uH" and str(fpr["L3"].GetFPID().GetLibItemName()) == "L_Changjiang_FNR4020S"
   and nets("L3") == ["DRV_BSW", "DRV_BUCK"] and len(l3) == 2 and abs(gap3 - 1.9) < 0.03 and all(abs(d[0] - 1.1) < 0.03 and abs(d[1] - 3.7) < 0.03 for d in dim)
   and "C167761" not in lcsc and nb[0] >= 0.2,
   f"{fld('L3', 'MPN')} {fld('L3', 'LCSC')}, land {fpr['L3'].GetFPID().GetLibItemName()}: {len(l3)} lands {dim[0][0]:.2f} x {dim[0][1]:.2f}, {gap3:.2f} between them (maker: 1.1 x 3.7, 1.9); "
   f"nearest other land to its 4.0 x 4.0 body {nb[0]:.2f} ({nb[1]})")

# H6 gate pull-down of light group 3
ok("H6 R28 2.2 k at the gate of Q6; R26 and R27 10 k",
   val("R28") == "2.2k" and fld("R28", "LCSC") == "C25879" and nets("R28") == ["GND", "LED_G3"] and onnet("LED_G3") == ["Q6.1", "R28.1", "U5.30"]
   and val("R26") == val("R27") == "10k",
   f"R28 {val('R28')} {fld('R28', 'LCSC')}; net LED_G3: {' '.join(onnet('LED_G3'))}; R26 {val('R26')}, R27 {val('R27')}")

# H7 series resistor between the button node and the controller
pin = [q for a, n, m, q in pads if a == "R30" and m == "BTN_PIN"]
d30 = math.dist(BB.BF(pin[0].GetPosition()), xy("U5", "18")) if pin else 99
ok("H7 R30 1 k between the button node and GPIO4, near U5",
   val("R30") == "1k" and fld("R30", "LCSC") == "C11702" and nets("R30") == ["BTN", "BTN_PIN"] and onnet("BTN_PIN") == ["R30.2", "U5.18"]
   and onnet("BTN") == ["C16.1", "R19.2", "R30.1", "SW1.1", "SW1.1"] and d30 <= 5.0,
   f"R30 {val('R30')} {fld('R30', 'LCSC')}; net BTN_PIN: {' '.join(onnet('BTN_PIN'))}; net BTN: {' '.join(onnet('BTN'))}; R30 to U5 pad 18: {d30:.2f}")

# H8 I2C pull-ups
ok("H8 I2C pull-ups R17, R18 5.1 k; the 4.7 k number is gone",
   val("R17") == val("R18") == "5.1k" and fld("R17", "LCSC") == fld("R18", "LCSC") == "C25905" and nets("R17") == ["+3V3", "SCL"] and nets("R18") == ["+3V3", "SDA"]
   and "C25900" not in lcsc,
   f"R17 {val('R17')} {fld('R17', 'LCSC')} {'-'.join(nets('R17'))}; R18 {val('R18')} {fld('R18', 'LCSC')} {'-'.join(nets('R18'))}; C25900 on the board: {'C25900' in lcsc}")

# H9 field only, and the count of part numbers
fitted = {fld(r, "LCSC") for r in fpr if fld(r, "LCSC") and fld(r, "JLC_Assemble") != "no"}
ok("H9 D2 marked preferred extended; 35 part numbers on the board", fld("D2", "JLC_Tier") == "preferred extended" and fld("D2", "LCSC") == "C37704" and len(fitted) == 35,
   f"D2 {fld('D2', 'LCSC')} JLC_Tier '{fld('D2', 'JLC_Tier')}'; {len(fitted)} part numbers")
tb = b.GetTitleBlock()
ok("title block says revision 4", tb.GetRevision() == "4" and tb.GetDate() == "2027-01-02", f"revision {tb.GetRevision()}, {tb.GetDate()}")
out.append(f"{bad} faults")
if OWN:
    open(os.path.join(BB.HERE, "reports", "layout_check.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(1 if bad else 0)
