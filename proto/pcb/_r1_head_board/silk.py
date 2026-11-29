"""Head board silkscreen, revision B (run with kpython after make_board.py; it can be re-run on its own).

Hides every footprint's reference and value text (the fabrication layer keeps them) and writes the labels a
person needs: board name, revision and date on both sides; every connector with its pin 1 and its signals;
BOOT, RESET and the user button; every test pad; the bench jumper; the front of the board.
Text 1.0 mm high, 0.15 mm stroke (JLC minimum, recalled). Top-side text reads normally from above;
bottom-side text is mirrored (it reads correctly from below).

Each label has a preferred position; if its box would touch a pad's solder-mask opening, a footprint's own
silkscreen, another label or the board edge, it is moved to the nearest free spot (spiral search, up to
4 mm). Labels that find no spot are reported and the script exits with an error.
"""
import math
import os
import sys

import pcbnew
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.environ.get("PANHALO_E1_PCB", os.path.join(HERE, "P1_M-E01_head-board.kicad_pcb"))
CX, CY = 150.0, 150.0
REV, DATE = "B", "2026-11-27"

b = pcbnew.LoadBoard(PCB)


def page(x, y):
    return pcbnew.VECTOR2I(pcbnew.FromMM(CX + x), pcbnew.FromMM(CY - y))


def cad(v):
    return (pcbnew.ToMM(v.x) - CX, CY - pcbnew.ToMM(v.y))


# remove the texts an earlier run of this script added (they are the only board-level silk texts)
for d in list(b.GetDrawings()):
    if d.GetClass() == "PCB_TEXT" and d.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS):
        b.Delete(d)
for fp in b.GetFootprints():
    fp.Reference().SetVisible(False)
    fp.Value().SetVisible(False)

BOARD = Point(0, 0).buffer(41.0, 256).intersection(box(-50, -50, 50, 40.6)).buffer(-0.6)
SILK = (pcbnew.F_SilkS, pcbnew.B_SilkS)
MASK_OF = {pcbnew.F_SilkS: pcbnew.F_Mask, pcbnew.B_SilkS: pcbnew.B_Mask}
CU_OF = {pcbnew.F_SilkS: pcbnew.F_Cu, pcbnew.B_SilkS: pcbnew.B_Cu}


def shape_geom(g):
    """A footprint's silkscreen graphic as a shapely geometry (its stroke included)."""
    w = max(pcbnew.ToMM(g.GetWidth()), 0.1) / 2
    st = g.GetShape()
    if st == pcbnew.SHAPE_T_SEGMENT:
        return LineString([cad(g.GetStart()), cad(g.GetEnd())]).buffer(w, 4)
    if st == pcbnew.SHAPE_T_CIRCLE:
        c = Point(cad(g.GetCenter()))
        r = pcbnew.ToMM(g.GetRadius())
        return c.buffer(r + w, 16) if g.IsFilled() else c.buffer(r + w, 16).difference(c.buffer(max(r - w, 0), 16))
    if st == pcbnew.SHAPE_T_ARC:
        pts = [cad(g.GetStart()), cad(g.GetArcMid()), cad(g.GetEnd())]
        return LineString(pts).buffer(w, 4)
    if st in (pcbnew.SHAPE_T_POLY, pcbnew.SHAPE_T_RECT):
        corners = [cad(v) for v in g.GetCorners()] if st == pcbnew.SHAPE_T_RECT else None
        if corners is None:
            sh = g.GetPolyShape()
            ol = sh.Outline(0)
            corners = [cad(ol.CPoint(k)) for k in range(ol.PointCount())]
        pg = Polygon(corners)
        return pg.buffer(w, 4) if g.IsFilled() else pg.exterior.buffer(w, 4)
    bb = g.GetBoundingBox()
    (x0, y0), (x1, y1) = cad(bb.GetOrigin()), cad(bb.GetEnd())
    return box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


# exposed copper (solder-mask openings) and holes on each side
openings = {s: [] for s in SILK}
for fp in b.GetFootprints():
    for p in fp.Pads():
        for s in SILK:
            if p.IsOnLayer(MASK_OF[s]) or p.HasHole():
                lay = CU_OF[s] if p.IsOnLayer(CU_OF[s]) else (pcbnew.F_Cu if p.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu)
                sh = p.GetEffectivePolygon(lay, pcbnew.ERROR_INSIDE)
                for i in range(sh.OutlineCount()):
                    ol = sh.Outline(i)
                    pts = [cad(ol.CPoint(k)) for k in range(ol.PointCount())]
                    if len(pts) >= 3:
                        openings[s].append(Polygon(pts).buffer(0.12))
# vias are tented (no mask opening): ink may cross them
for s in SILK:
    openings[s] = unary_union(openings[s])

# footprint silkscreen: keep a graphic only if it stays clear of exposed copper, of the board edge and of the
# silkscreen of other footprints already kept (KiCad's DRC would warn otherwise, and the release fails on warnings)
EDGE_OK = Point(0, 0).buffer(41.0, 256).intersection(box(-50, -50, 50, 40.6)).buffer(-0.35)
kept = {s: [] for s in SILK}
dropped = 0
for fp in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
    mine = {s: [] for s in SILK}
    for g in fp.GraphicalItems():
        s = g.GetLayer()
        if s not in SILK or g.GetClass() != "PCB_SHAPE":
            continue
        geom = shape_geom(g)
        others = unary_union(kept[s]) if kept[s] else None
        if geom.intersects(openings[s]) or not EDGE_OK.contains(geom) or (others is not None and geom.distance(others) < 0.1):
            g.SetLayer(pcbnew.F_Fab if s == pcbnew.F_SilkS else pcbnew.B_Fab)   # kept on the fabrication drawing
            dropped += 1
        else:
            mine[s].append(geom)
    for s in SILK:
        kept[s] += mine[s]
print(f"silk: {dropped} footprint silkscreen graphics moved to the fabrication layer (on pads, at the edge or over another part's silk)")
obst = {s: unary_union([openings[s]] + kept[s]) for s in SILK}
placed = {pcbnew.F_SilkS: [], pcbnew.B_SilkS: []}
problems = []


def text(s, x, y, side="F", rot=0, size=1.0, just=None, search=4.0, alts=()):
    layer = pcbnew.F_SilkS if side == "F" else pcbnew.B_SilkS
    t = pcbnew.PCB_TEXT(b)
    t.SetText(s)
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(size), pcbnew.FromMM(size)))
    t.SetTextThickness(pcbnew.FromMM(0.15))
    t.SetTextAngleDegrees(rot)
    if just == "left":
        t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    elif just == "right":
        t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT)
    if side == "B":
        t.SetMirrored(True)
    cands = [(0.0, 0.0)] + [(ax - x, ay - y) for ax, ay in alts]
    r = 0.25
    while r <= search:
        for k in range(16):
            a = 2 * math.pi * k / 16
            cands.append((r * math.cos(a), r * math.sin(a)))
        r += 0.25
    for dx, dy in cands:
        t.SetPosition(page(x + dx, y + dy))
        bb = t.GetBoundingBox()
        (x0, y0), (x1, y1) = cad(bb.GetOrigin()), cad(bb.GetEnd())
        tb = box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        if not BOARD.contains(tb) or tb.intersects(obst[layer]) or any(tb.distance(o) < 0.25 for o in placed[layer]):
            continue
        b.Add(t)
        placed[layer].append(tb)
        return t
    problems.append(f"{side}: '{s}' near ({x:.1f}, {y:.1f}): no free spot")
    return None


def pad_xy(ref, num):
    for fp in b.GetFootprints():
        if fp.GetReference() == ref:
            for p in fp.Pads():
                if p.GetNumber() == str(num):
                    return cad(p.GetPosition())
    raise KeyError((ref, num))


def fp_xy(ref):
    for fp in b.GetFootprints():
        if fp.GetReference() == ref:
            return cad(fp.GetPosition())
    raise KeyError(ref)


# ================================================================ TOP side
text("PanHalo P1 M-E01", 0, -4.3)                 # under the button cap, below the user button
text(f"HEAD BOARD REV {REV}", 0, -5.9)
text(DATE, 0, -7.5)
text("FRONT", 0, -36.5)
text("USB-C", 0, 35.6)
text("BOOT", fp_xy("SW2")[0], 33.4)
text("RESET", fp_xy("SW3")[0], 33.4)
text("USER BUTTON", 0, 3.7)
# cable header pins on the top side (they are the test points of the cable signals)
for i in range(12):
    x, y = pad_xy("J2", i + 1)
    text(f"{i + 1}", x, y - 1.6, search=1.2)
x1, y1 = pad_xy("J2", 1)
text("J2", x1 + 2.0, y1 + 0.6, alts=[(x1 + 2.2, y1 - 1.6)])
text("J2: 1-2 VBAT_SW  3-4 GND  5 FAN_EN", 0, 21.0, size=1.0, alts=[(0, 20.2)])
text("6 PWM  7 TACH  8 NTC_EX  9 CART", 0, 19.3, size=1.0, alts=[(0, 18.6)])
text("10 SDA_C  11 SCL_C", 0, 17.6, size=1.0, alts=[(0, 17.0), (-3.0, 17.6), (3.0, 17.6)])
text("12 3V3_SW", 0, 15.9, size=1.0, alts=[(-4.0, 16.0), (4.0, 16.0), (0, 13.0)])
# battery header pins (top side): the pack's red lead goes to pin 1
x, y = pad_xy("J1", 1)
text("+1", x + 2.3, y, alts=[(x - 2.0, y - 1.6), (x + 1.5, y - 1.8)])
x, y = pad_xy("J1", 2)
text("-2", x + 2.3, y, alts=[(x + 1.5, y + 1.8), (x - 2.0, y + 1.8)])
text("J1", x + 2.2, (y + pad_xy("J1", 1)[1]) / 2, alts=[(x + 2.6, y - 1.9), (x - 2.4, y - 1.9), (x + 1.0, y + 2.6)])
# cell probe header
x, y = pad_xy("J3", 1)
text("J3 CELL NTC", x - 1.2, y + 2.4)
# bench jumper
x, y = pad_xy("JP1", 1)
text("JP1 BENCH", x - 2.3, y - 1.3, just="right")
# test pads: name of the signal beside each
LAB = {"TP1": "GND", "TP2": "GND", "TP3": "BAT", "TP4": "VSYS", "TP5": "3V3", "TP6": "VBUS", "TP11": "CE",
       "TP12": "PGOOD", "TP13": "CHG", "TP14": "TS", "TP20": "GND"}
for ref, lab in LAB.items():
    x, y = pad_xy(ref, 1)
    r = math.hypot(x, y)
    if ref == "TP3":
        text(lab, x + 1.0, y - 1.6)
        continue
    ux, uy = (x / r, y / r) if r > 1 else (0, 1)
    text(lab, x + ux * 1.9, y + uy * 1.9, search=2.5, alts=[(x - ux * 1.9, y - uy * 1.9), (x + 2.2, y), (x - 2.2, y)])

# ================================================================ BOTTOM side (mirrored text)
text(f"PanHalo P1 M-E01 REV {REV}", 2.0, 6.0, side="B")
text(f"{DATE} BOTTOM", 2.0, 4.2, side="B")
text("J1 BATTERY: 1 = + RED", 12.0, -6.5, side="B")
text("2 = - BLACK", 12.0, -8.2, side="B")
text("METER THE PACK FIRST", 12.0, -9.9, side="B")
x, y = pad_xy("J2", 1)
text("PIN 1", x + 2.0, y - 4.4, side="B")
text("J2 CABLE: PIN 1 TO PIN 1", -2.0, 9.0, side="B")
x, y = pad_xy("J3", 1)
text("J3 CELL PROBE", x - 1.3, y - 3.6, side="B")
text("J4 USB-C", 0, 27.8, side="B", search=3.0, alts=[(-9.5, 33.0), (9.0, 33.2), (0, 31.3)])
x, y = pad_xy("JP1", 1)
text("JP1 BENCH ONLY", x - 1.3, y + 2.4, side="B")
text("NO SHUNT FOR COOKING", -14.0, 2.0, side="B")
text("ESP32-C3", 0, -17.6, side="B")
text("TH1 FACES THE PACK", -3.5, -2.2, side="B")

if problems:
    print("silk: labels without a free spot:\n  " + "\n  ".join(problems))
pcbnew.SaveBoard(PCB, b)
print(f"silk: {len(placed[pcbnew.F_SilkS])} top and {len(placed[pcbnew.B_SilkS])} bottom labels written to", PCB)
sys.exit(1 if problems else 0)
