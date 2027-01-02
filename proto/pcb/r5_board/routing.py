"""Board 20: all copper. Model frame. F = parts, power, signals; In1 = GND plane; In2 = VBAT plane; B = signals and GND.
Order: 1 rule areas  2 scripted power copper, LED ring, thermal vias  3 a via for every GND and VBAT pad
4 signals by gridroute (F and B only)  5 power fills, GND fills, stitching vias  6 fill."""
import json
import math
import os
import subprocess

import pcbnew
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

import placement as PL
from build_board import BF, HERE, K, NAME, PCB, SHAPE
from kicadgen.kipcb import mm, pt

F, B, I1, I2 = pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu
P = lambda x, y: pt(*K(x, y))
arc = lambda r, a0, a1, n=2.0: [PL.pol(r, a0 + (a1 - a0) * i / max(1, int(abs(a1 - a0) / n))) for i in range(max(1, int(abs(a1 - a0) / n)) + 1)]
WORK = os.environ.get("R5_WORK", "/tmp/claude-0/s/560774067880/scratchpad/pcb/route")
ANT = Polygon(arc(39.25, 168.0, 192.0) + [(-32.1, -7.6), (-32.1, 7.6)])      # under and beside the aerial, inside the light ring
ANT_POUR = Polygon(arc(50, 167.0, 193.0) + [(-32.1, -8.2), (-32.1, 8.2)])     # no plane and no pour here at all, ring included
SENS = box(-6, -20.8, 6, -11.0)                                              # planes are cut out here
PAD_S = box(-5, -19.8, 5, -12.0)                                             # bottom copper over the cells for RT1 and RT2
CELL_CLR = 0.5                # revision 4: no other net's copper nearer than this to the three cell pads BT1 (their footprint carries the
KEEP = CELL_CLR - 0.2 + 0.02  # same value as local pad clearance, for pours, planes and DRC). Router and vias keep 0.2 from a ring this wide


class C:
    def __init__(self, b):
        self.b = b

    def net(self, n):
        for q in (n, "/" + n):
            x = self.b.FindNet(q)
            if x is not None and x.GetNetCode() > 0:
                return x
        raise KeyError(n)

    def track(self, n, pts, w, layer=F, lock=True):
        for a, c in zip(pts[:-1], pts[1:]):
            if math.dist(a, c) < 1e-4:
                continue
            t = pcbnew.PCB_TRACK(self.b)
            t.SetStart(P(*a)); t.SetEnd(P(*c)); t.SetWidth(mm(w)); t.SetLayer(layer); t.SetNet(self.net(n)); t.SetLocked(lock)
            self.b.Add(t)

    def via(self, n, xy, d=0.6, drill=0.3, lock=True):
        v = pcbnew.PCB_VIA(self.b)
        v.SetPosition(P(*xy)); v.SetWidth(mm(d)); v.SetDrill(mm(drill)); v.SetViaType(pcbnew.VIATYPE_THROUGH)
        v.SetLayerPair(F, B); v.SetNet(self.net(n)); v.SetLocked(lock)
        self.b.Add(v)

    def _ol(self, z, poly):
        ol = z.Outline()
        ol.NewOutline()
        for x, y in list(poly.exterior.coords)[:-1]:
            p = P(x, y)
            ol.Append(p.x, p.y)

    def zone(self, n, layer, poly, prio=0, clr=0.25, minw=0.25, conn="full"):
        for g in getattr(poly, "geoms", [poly]):
            z = pcbnew.ZONE(self.b)
            z.SetLayer(layer); z.SetNet(self.net(n)); z.SetLocalClearance(mm(clr)); z.SetMinThickness(mm(minw))
            z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if conn == "full" else pcbnew.ZONE_CONNECTION_THERMAL)
            z.SetThermalReliefGap(mm(0.25)); z.SetThermalReliefSpokeWidth(mm(0.4)); z.SetAssignedPriority(prio)
            z.SetZoneName(f"{n}_{self.b.GetLayerName(layer)}_{prio}")
            z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
            assert not g.interiors, "zone outlines without holes only"
            self._ol(z, g)
            self.b.Add(z)

    def keepout(self, layers, poly, name, tracks=True, vias=True, pour=True):
        z = pcbnew.ZONE(self.b)
        z.SetIsRuleArea(True); z.SetDoNotAllowTracks(tracks); z.SetDoNotAllowVias(vias)
        (z.SetDoNotAllowZoneFills if hasattr(z, "SetDoNotAllowZoneFills") else z.SetDoNotAllowCopperPour)(pour)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        ls = pcbnew.LSET()
        for l in layers:
            ls.AddLayer(l)
        z.SetLayerSet(ls); z.SetZoneName(name); self._ol(z, poly)
        self.b.Add(z)

    def pads(self, ref, num):
        return [p for p in self.b.FindFootprintByReference(ref).Pads() if p.GetNumber() == str(num)]

    def xy(self, ref, num):
        return BF(self.pads(ref, num)[0].GetPosition())


def rule_areas(c):
    c.keepout([F, I1, I2, B], ANT, "aerial: no copper")
    c.keepout([F, I1, I2, B], ANT_POUR.intersection(SHAPE.buffer(3)), "in front of the aerial: no planes, no pour", tracks=False, vias=False)
    c.keepout([I1, I2], SENS, "planes stay away from the cell sensors", tracks=False, vias=False)
    c.keepout([B], PAD_S, "bottom sensor pad: no tracks", tracks=True, vias=False, pour=False)


def power(c):
    T, V, X = c.track, c.via, c.xy
    # ------------------------------------------------ F motor driver U6 (turned 180) at -14.5, 26
    ux, uy = -14.5, 26.0
    for net, pins, xb, land in (("MOT_U", ("13", "14"), -12.95, "3"), ("MOT_V", ("16", "17"), -14.5, "2"), ("MOT_W", ("19", "20"), -16.05, "1")):
        for p in pins:
            x, y = X("U6", p)
            T(net, [(x, y), (x, 30.2)], 0.3)
        T(net, [(X("U6", pins[0])[0], 30.2), (X("U6", pins[1])[0], 30.2)], 0.3)
        T(net, [(xb, 30.6), (xb, 33.2), X("J2", land)], 1.0)
    for p in ("2", "4", "12", "15", "18", "26", "32", "33"):                    # ground lands to the thermal pad
        x, y = X("U6", p)
        T("GND", [(x, y), (ux + math.copysign(1.6, x - ux), y) if abs(x - ux) > 2.2 else (x, uy + math.copysign(2.6, y - uy))], 0.3)
    for p in ("9", "10", "11"):
        x, y = X("U6", p)
        T("VBAT", [(x, y), (-11.2, y)], 0.3)
    T("VBAT", [(-11.2, 27.25), (-11.2, 28.05)], 0.3)
    T("VBAT", [(-11.0, 27.65), (-4.1, 27.65)], 1.0)
    T("VBAT", [(-6.6, 27.4), (-6.6, 26.2)], 1.0); T("VBAT", [(-6.6, 26.2), (-3.3, 26.2)], 1.0)
    T("VBAT", [X("C21", 2), (-7.3, 27.4)], 0.6)
    for x in (-5.7, -4.9, -4.1, -3.3):
        V("VBAT", (x, 26.2))
    T("GND", [X("U6", "12"), (-10.6, 28.75)], 0.4)
    g = X("C23", 2)
    T("GND", [g, (g[0], 29.75)], 0.5); V("GND", (-10.6, 29.9)); V("GND", (-10.6, 30.7)); T("GND", [(-10.6, 29.75), (-10.6, 30.7)], 0.5)
    for r in ("C24", "C25", "C26"):
        x, y = X(r, 2)
        yy = 30.75 if r == "C24" else 31.95
        T("GND", [(x, y), (x, yy)], 0.8); T("GND", [(x - 0.4, yy), (x + 0.4, yy)], 0.5)
        V("GND", (x - 0.4, yy)); V("GND", (x + 0.4, yy))
    T("DRV_CP", [X("U6", "8"), (-9.4, 26.75), X("C21", 1)], 0.25)
    T("DRV_CPH", [X("U6", "7"), (-10.7, 26.25), X("C22", 1)], 0.2)
    T("DRV_CPL", [X("U6", "6"), (-10.95, 25.75), (-10.95, 25.12), X("C22", 2)], 0.2)
    T("DRV_BSW", [X("U6", "5"), (-11.4, 25.25), (-11.4, 24.5), (-7.7, 24.5), (-7.1, 23.9)], 0.25)
    # feedback straight from the output capacitor C18, 0.5 wide, with a strip of ground between it and the switching track
    T("DRV_BUCK", [X("U6", "3"), (-11.8, 24.25), (-11.1, 23.5)], 0.25)
    T("DRV_BUCK", [(-11.05, 23.4), (-9.8, 23.4), (-9.8, 19.7), X("C18", 1)], 0.5)
    T("DRV_BUCK", [X("L3", 2), (-7.4, 20.55), (-8.6, 19.35), X("C18", 1)], 0.6)            # revision 4: L3 is 4.0 x 4.0, C18 stands 0.8 lower
    V("GND", (-9.0, 23.65))                                                    # the strip itself is a small pour, see fills()
    T("DRV_DVDD", [X("U6", "1"), (-11.65, 23.1), (-11.2, 22.65), X("C19", 1)], 0.25)
    T("DRV_AVDD", [X("U6", "27"), (-17.8, 25.8), X("C20", 1)], 0.25)
    # ------------------------------------------------ C charger U3 at 15, 13
    for p in ("21", "22"):
        x, y = X("U3", p)
        T("CHG_PMID", [(x, y), (x, 16.0)], 0.3)
    T("CHG_PMID", [(14.75, 16.1), (15.0, 16.1), X("C5", 1)], 0.5)
    T("CHG_PMID", [X("C5", 1), (14.65, 18.0), (15.1, 19.2)], 1.0)
    for p in ("19", "20"):
        x, y = X("U3", p)
        T("GND", [(x, y), (x, 14.0)], 0.3)
    T("GND", [X("U3", "19"), (16.25, 16.5)], 0.3)
    for p in ("17", "18"):
        x, y = X("U3", p)
        T("CHG_SW", [(x, y), (18.3, y)], 0.3)
    T("CHG_SW", [(18.35, 14.15), (18.35, 18.5), (17.6, 19.4)], 0.9)
    for p in ("15", "16"):
        x, y = X("U3", p)
        T("CHG_SNS", [(x, y), (18.2, y)], 0.3)
    T("CHG_SNS", [(18.0, 13.0), (19.9, 13.0)], 0.5); T("CHG_SNS", [X("C8", 1), X("C9", 1)], 1.1)
    for p in ("13", "14"):
        x, y = X("U3", p)
        T("VBAT", [(x, y), (17.7, y)], 0.3)
    # bootstrap: C6 stands with its switching end on the SW copper; only its other end crosses below, away from the middle-cell wire
    T("CHG_SW", [X("C6", 2), (18.35, 17.6)], 0.5)
    T("CHG_BTST", [X("U3", "12"), (16.25, 10.35), (16.5, 10.1)], 0.25); V("CHG_BTST", (16.5, 10.1))
    T("CHG_BTST", [(16.5, 10.1), (17.25, 10.1), (21.5, 14.35), (21.5, 17.6)], 0.25, B); V("CHG_BTST", (21.5, 17.6)); T("CHG_BTST", [(21.5, 17.6), X("C6", 1)], 0.25)
    T("CHG_REGN", [X("U3", "11"), (15.75, 9.4), X("C7", 1)], 0.25)
    T("CHG_MID", [X("U3", "9"), (14.75, 10.45), (14.3, 10.0), X("R9", 2)], 0.2)
    T("VBAT", [(17.7, 12.05), (17.7, 9.9), X("C10", 1)], 0.5)
    T("VBAT", [X("C10", 1), (17.35, 7.7)], 0.8); T("VBAT", [(17.35, 7.7), (18.5, 7.7)], 0.8)
    for x in (17.35, 18.15, 18.95):
        V("VBAT", (x, 7.6))
    T("VBAT", [(18.15, 7.6), (18.95, 7.6)], 0.8)
    for r in ("C8", "C9"):
        x, y = X(r, 2)
        T("GND", [(x, y), (24.4, y)], 0.8); V("GND", (24.4, y - 0.4)); V("GND", (24.4, y + 0.4)); T("GND", [(24.4, y - 0.4), (24.4, y + 0.4)], 0.5)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            V("GND", (15 + 0.9 * i, 13 + 0.9 * j))
    T("VBUS", [X("U3", "23"), (14.25, 15.8), (13.4, 16.35)], 0.3)
    # ------------------------------------------------ B 5 V input
    for s in (-1, 1):                                                          # revision 4: track ends on the socket's lands 0.1 higher, with the lands
        T("VBUS", [(s * 2.4, 38.7), (s * 2.4, 32.3)], 0.5)
    T("VBUS", [(-2.4, 32.2), (2.4, 32.2)], 0.8)                               # revision 4: its edge is 0.25 from U2's open pin 5
    T("VBUS", [(-1.45, 32.2), X("D1", 1), (-1.45, 15.3), (12.2, 15.3), X("C4", 1)], 1.0)
    # revision 4: U2 pin 5 is left open (no track, and the VBUS area below stops short of its land, see fills())
    T("USB_DN", [(-0.25, 38.6), (-0.25, 37.7)], 0.2); V("USB_DN", (-0.25, 37.7))        # the two halves of the socket cross here
    T("USB_DP", [(-0.75, 38.5), (-0.75, 38.15), (-0.85, 38.0), (-0.85, 37.1), (0.2, 37.1), (0.35, 37.25), (0.35, 38.0), (0.25, 38.15), (0.25, 38.5)], 0.2)
    T("USB_DP", [(-0.85, 37.1), (-0.95, 36.8), X("U2", 3)], 0.2)
    T("USB_DN", [(0.75, 38.6), (0.75, 37.2), (0.95, 36.9), X("U2", 1)], 0.2)
    x, y = X("D1", 2)
    T("GND", [(x, y), (x, 29.0)], 0.8); V("GND", (x - 0.4, 28.8)); V("GND", (x + 0.4, 28.8)); T("GND", [(x - 0.4, 28.8), (x + 0.4, 28.8)], 0.5)
    for s in (-1, 1):                                                          # shell legs to the outer ground leads
        T("GND", [(s * 5.62, 39.9), (s * 5.62, 38.5), (s * 3.2, 38.5)], 0.4)          # 0.6 from the cell pads beside it
    # ------------------------------------------------ A cells
    T("PACK_NEG", [X("BT1", 1), (4.85, 34.4), X("Q2", 2)], 1.3)
    # middle wire (no fuse in it): on the bottom, well away from the two other cell holes
    T("PACK_MID", [X("BT1", 2), (-4.0, 33.6), (1.5, 33.6), (3.6, 31.5), (7.5, 31.5), (10.0, 29.0), (10.0, 28.4)], 0.3, B); V("PACK_MID", (10.0, 28.4))
    T("PROT_DD", [X("Q2", 3), X("Q3", 3)], 1.5)
    gx, gy = X("Q3", 2)
    T("GND", [(gx, gy), (gx, 25.2)], 1.0); T("GND", [(6.0, 25.1), (8.4, 25.1)], 0.9); T("GND", [(8.0, 25.1), (8.0, 26.8), (7.3, 26.8)], 0.8)
    for q in ((6.0, 25.1), (6.8, 25.1), (7.6, 25.1), (8.4, 25.1), (8.0, 25.95), (8.0, 26.8)):
        V("GND", q)
    T("PACK_POS", [X("BT1", 3), (14.6, 35.2), (16.6, 33.9), X("F1", 1)], 1.5)
    T("PACK_FUSED", [X("F1", 2), X("Q1", 3)], 1.5)
    vx, vy = X("Q1", 2)
    T("VBAT", [(vx, vy), (20.4, 26.0)], 1.2); T("VBAT", [(vx, vy), (vx, 24.3)], 1.0); T("VBAT", [(vx, 24.2), (21.8, 24.2)], 0.9)
    for i in range(5):
        V("VBAT", (18.65 + 0.8 * i, 24.2))
    x, y = X("C3", 2)
    T("GND", [(x, y), (x, 24.6)], 0.8); V("GND", (x - 0.35, 24.5)); V("GND", (x + 0.45, 24.5)); T("GND", [(x - .35, 24.5), (x + .45, 24.5)], 0.5)
    # ------------------------------------------------ D 3.3 V
    T("BUCK_SW", [X("U4", "7"), (-25.6, -16.25), X("L2", 1)], 0.3); T("BUCK_SW", [(-25.7, -16.3), X("L2", 1)], 0.5)
    for p in ("2", "3"):
        x, y = X("U4", p)
        T("VIN_3V3", [(x, y), (-22.3, y)], 0.3)
    T("VIN_3V3", [(-22.3, -15.75), (-22.3, -16.25)], 0.3); T("VIN_3V3", [(-22.3, -16.3), X("C11", 1), X("D2", 3)], 0.6)
    T("+3V3", [X("L2", 2), X("C12", 1)], 0.8); T("+3V3", [X("U4", "6"), (-25.4, -15.75), (-26.4, -14.55), (-28.6, -14.55), X("C12", 1)], 0.3)
    T("+3V3", [X("C12", 1), X("C13", 1)], 0.8); T("+3V3", [X("C13", 1), X("U5", "3")], 0.4); T("+3V3", [X("C13", 1), X("C14", 1)], 0.4)
    for p, x in (("1", -24), ("4", -24), ("5", -24)):
        T("GND", [X("U4", p), (x, X("U4", p)[1])], 0.25 if False else 0.3)
    for d in (-0.45, 0.45):
        V("GND", (-24.0, -16.0 + d))
    x, y = X("C11", 2)
    T("GND", [X("U4", "4"), (-22.4, -15.0), (x, y)], 0.3); V("GND", (x, -13.6)); T("GND", [(x, y), (x, -13.6)], 0.6)
    for q in ((-1.98, -0.72), (0, -2.7), (1.98, -2.7), (-1.98, -4.67), (0, -4.67), (1.98, -4.67), (0, -0.72), (1.98, -0.72), (-1.98, -2.7)):
        x, y = -29.3 - q[1], q[0]                                              # U5 turned 90
        V("GND", (x, y))
    # ------------------------------------------------ E sensors: their ground land has its own vias to the bottom copper
    T("GND", [X("RT1", 2), X("RT2", 2)], 0.5)
    y = X("RT1", 2)[1]
    for x in (-3.4, -2.55, 2.55, 3.4):
        T("GND", [(math.copysign(1.3, x), y), (x, y)], 0.5); V("GND", (x, y))
    T("GND", [(3.4, y), (7.2, y)], 0.3); V("GND", (7.2, y))                    # the only link from the sensors' ground to the planes
    for x in (-1.6, -0.8, 0, 0.8, 1.6):
        V("GND", (x, y - 1.1))
        T("GND", [(x, y - 1.1), (0, y)], 0.5)


def ring(c):
    T, V, X = c.track, c.via, c.xy
    led = {n: (a, r) for n, a, r in PL.RING}
    for n, (a, r) in led.items():
        if n not in PL.INSIDE:
            T(f"LED_A{n:02d}", [X(f"D{10 + n}", 2), X(f"R{30 + n}", 2)], 0.25)
            v = PL.RVIA[n]
            T("VBAT", [X(f"R{30 + n}", 1), v], 0.3); V("VBAT", v)
    # no plane in front of the aerial: the ring resistors there hang on one thin track on the bottom, fed from one end only
    va = {n: math.degrees(math.atan2(PL.RVIA[n][1], PL.RVIA[n][0])) % 360 for n in PL.RVIA}
    dead = [a for a in va.values() if 165.5 < a < 194.5]
    feed = min(a for a in va.values() if a >= 194.5)
    T("VBAT", arc(40.9, min(dead), feed), 0.3, B)
    rk = 39.9
    for g, ks in (("LED_K1", range(1, 13)), ("LED_K2", range(13, 25)), ("LED_K3", range(25, 34))):
        angs = []
        for n in ks:
            x, y = X(f"D{10 + n}", 1)
            aa = math.degrees(math.atan2(y, x))
            angs.append(aa % 360 if g != "LED_K1" else aa)
            T(g, [(x, y), PL.pol(rk, aa)], 0.25)
        T(g, arc(rk, max(angs), min(angs)), 0.25)


# ------------------------------------------------------------------ obstacles, plane vias
def pad_poly(p, layer):
    s = pcbnew.SHAPE_POLY_SET()
    p.TransformShapeToPolygon(s, layer, 0, mm(0.005), pcbnew.ERROR_OUTSIDE)
    g = [Polygon([BF(s.Outline(i).CPoint(k)) for k in range(s.Outline(i).PointCount())]) for i in range(s.OutlineCount())]
    return unary_union(g) if g else None


def copper(b):
    """[(net name, layer or None for all, shape)], [(hole shape)]"""
    out, holes = [], []
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetDrillSize().x:
                holes.append(Point(BF(p.GetPosition())).buffer(pcbnew.ToMM(max(p.GetDrillSize().x, p.GetDrillSize().y)) / 2))
            for l in (F, B):
                if p.IsOnLayer(l):
                    g = pad_poly(p, l)
                    if g is not None:
                        out.append((p.GetNetname().lstrip("/") or f"#{fp.GetReference()}.{p.GetNumber()}", l, g))
                        if fp.GetReference() == "BT1":          # a ring that belongs to no net: tracks and vias of every net stay out of it;
                            out.append((f"#keep.BT1.{p.GetNumber()}", l, g.buffer(KEEP)))    # the cell nets leave their pads on scripted copper
    for t in b.GetTracks():
        n = t.GetNetname().lstrip("/")
        if t.GetClass() == "PCB_VIA":
            q = Point(BF(t.GetPosition()))
            out.append((n, None, q.buffer(pcbnew.ToMM(t.GetWidth(F)) / 2))); holes.append(q.buffer(pcbnew.ToMM(t.GetDrillValue()) / 2))
        else:
            out.append((n, t.GetLayer(), LineString([BF(t.GetStart()), BF(t.GetEnd())]).buffer(pcbnew.ToMM(t.GetWidth()) / 2)))
    # revision 4: always in the same order. The board file lists its parts in a different order from run to run, and the autorouter
    # starts each net at the first piece it is given, so the same input gave different paths each time
    out.sort(key=lambda q: (q[0], -1 if q[1] is None else q[1], round(q[2].centroid.x, 4), round(q[2].centroid.y, 4), round(q[2].area, 5)))
    return out, holes


def fanout(c):
    """every GND and VBAT land that no scripted via serves gets its own via, at most 2.5 away"""
    log = []
    cu, holes = copper(c.b)
    inner = SHAPE.buffer(-0.65)
    bad_area = unary_union([ANT.buffer(0.35), SENS.buffer(0.4), box(-4.5, 37.5, 4.5, 40)] + [Point(q).buffer(1.4) for q in PL.FID])
    lands = [pad_poly(p, F) for fp in c.b.GetFootprints() for p in fp.Pads() if p.IsOnLayer(F) and p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]
    lands = [g for g in lands if g is not None]
    for net in ("GND", "VBAT"):
        for fp in sorted(c.b.GetFootprints(), key=lambda f: f.GetReference()):
            ref = fp.GetReference()
            for p in fp.Pads():
                if p.GetNetname().lstrip("/") != net or p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD:
                    continue
                g = pad_poly(p, F)
                if g is None:
                    continue
                near = [(n, l, s) for n, l, s in cu if s.distance(g) < 3.6]
                own = [(l, s) for n, l, s in cu if n == net and l in (F, None)]       # joined to a via already?
                blob, todo, grown = g, own, True
                while grown:
                    hit = [q for q in todo if q[1].intersects(blob)]
                    todo = [q for q in todo if not q[1].intersects(blob)]
                    grown = bool(hit)
                    if any(l is None for l, _ in hit):
                        break
                    if hit:
                        blob = unary_union([blob] + [s for _, s in hit])
                if grown:
                    continue
                x, y = BF(p.GetPosition())
                other = unary_union([s for n, l, s in near if n != net and l in (F, None)])
                otherB = unary_union([s for n, l, s in near if n != net and l in (B, None)])
                open_ = unary_union([q for q in lands if q.distance(g) < 4])                # mask openings of all lands, own net too
                hol = unary_union([h for h in holes if h.distance(g) < 4])
                best = None
                w = 0.3 if min(g.minimum_rotated_rectangle.length / 4, 9) > 0.2 else 0.25
                for k in range(3, 26):
                    d = k * 0.1
                    for j in range(24):
                        q = (x + d * math.cos(j * math.pi / 12), y + d * math.sin(j * math.pi / 12))
                        v = Point(q).buffer(0.3)
                        if not inner.contains(Point(q)) or bad_area.intersects(v) or open_.distance(Point(q)) < 0.36:
                            continue
                        if v.distance(other) < 0.21 or v.distance(otherB) < 0.21 or Point(q).buffer(0.15).distance(hol) < 0.52:
                            continue
                        t = LineString([(x, y), q]).buffer(w / 2)
                        if t.distance(other) < 0.21 or t.intersects(ANT.buffer(0.05)):
                            continue
                        best = q
                        break
                    if best:
                        break
                if not best:
                    log.append(f"no via found for {ref}.{p.GetNumber()} {net}")
                    continue
                c.track(net, [(x, y), best], w); c.via(net, best)
                cu.append((net, F, LineString([(x, y), best]).buffer(w / 2))); cu.append((net, None, Point(best).buffer(0.3)))
                holes.append(Point(best).buffer(0.15))
    return log


def planes(c):
    s = SHAPE.buffer(-0.35)
    c.zone("GND", I1, s, 0, conn="thermal")
    c.zone("VBAT", I2, s, 0, conn="thermal")


WIDE = {n: 0.3 for n in ("VBUS", "+3V3", "VIN_3V3", "PACK_NEG", "PACK_POS", "PACK_MID", "MID_COM", "MID_SAFE", "CHG_SW", "DRV_BUCK", "VBAT")}


KEPT = os.path.join(HERE, "kept_routes.json")


def kept(c):
    """Revision 4. The autorouter's paths of revision 3 (kept_routes.json, written by keep_routes.py) go back on the board before the
    autorouter runs. They are taken path by path: a path is all the old track pieces and vias of one net that touch each other.
    A path is left out, and the autorouter finds a new one, when any piece of it now comes nearer than 0.19 to another net's copper
    (a land that moved or changed its net, a new part, a scripted track that changed, the ring around a cell pad) or when one of
    its vias comes too near a hole or a solder land. So only what the changes touch is routed anew.
    (0.19, not 0.20: the autorouter itself works to 0.195, and revision 3 has such places. A cell pad's own net may cross its ring.)"""
    if not os.path.exists(KEPT):
        return []
    from shapely.strtree import STRtree
    d = json.load(open(KEPT))
    cu, holes = copper(c.b)
    have = {n for n, _, _ in cu}
    lands = [pad_poly(p, F) for fp in c.b.GetFootprints() for p in fp.Pads() if p.IsOnLayer(F) and p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]
    lands = STRtree([g for g in lands if g is not None])
    hol = STRtree(holes)
    tree = STRtree([s for _, _, s in cu])
    L = {"F": F, "B": B}
    cell = {f"#keep.BT1.{p.GetNumber()}": p.GetNetname().lstrip("/") for fp in c.b.GetFootprints() if fp.GetReference() == "BT1" for p in fp.Pads()}
    log, used, paths = [], [0, 0], 0
    for n in sorted({q[0] for q in d["tracks"]} | {q[0] for q in d["vias"]}):
        it = [(L[q[1]], LineString([q[3:5], q[5:7]]).buffer(q[2] / 2), q) for q in d["tracks"] if q[0] == n]
        it += [(None, Point(q[1:3]).buffer(q[3] / 2), q) for q in d["vias"] if q[0] == n]
        par = list(range(len(it)))
        find = lambda i: i if par[i] == i else find(par[i])
        for i in range(len(it)):
            for j in range(i + 1, len(it)):
                if (it[i][0] is None or it[j][0] is None or it[i][0] == it[j][0]) and it[i][1].intersects(it[j][1]):
                    par[find(i)] = find(j)
        groups = {}
        for i in range(len(it)):
            groups.setdefault(find(i), []).append(it[i])
        for grp in groups.values():
            paths += 1
            why = "" if n in have else "no such net now"
            for lay, g, q in grp:
                if why:
                    break
                for i in tree.query(g.buffer(0.2)):
                    m, l, s = cu[i]
                    if m != n and cell.get(m) != n and (l is None or lay is None or l == lay) and s.distance(g) < 0.19:
                        why = f"{s.distance(g):.2f} from {m.lstrip('#')} at ({g.centroid.x:.1f}, {g.centroid.y:.1f})"
                        break
                if lay is None and not why:
                    v = Point(q[1:3])
                    if any(holes[i].distance(v) < 0.67 - 1e-4 for i in hol.query(v.buffer(0.7))) or any(lands.geometries[i].distance(v) < 0.36 - 1e-4 for i in lands.query(v.buffer(0.4))):
                        why = f"via at ({q[1]:.1f}, {q[2]:.1f}) too near a hole or a land"
            if why:
                log.append(f"routed anew: a path of {n} ({sum(1 for g in grp if g[0] is not None)} track pieces, {sum(1 for g in grp if g[0] is None)} vias): {why}")
                continue
            for lay, g, q in grp:
                if lay is None:
                    c.via(n, q[1:3], d=q[3], drill=q[4], lock=False)
                else:
                    c.track(n, [q[3:5], q[5:7]], q[2], lay, lock=False)
                used[lay is None] += 1
    log.append(f"paths of {d['from']} kept: {paths - len(log)} of {paths} paths, {used[0]} of {len(d['tracks'])} track pieces, {used[1]} of {len(d['vias'])} vias")
    return log


def signals(c):
    import gridroute
    exe = os.path.join(WORK, "gridroute")
    return gridroute.route(c, __import__("routing"), wide=WIDE, exe=exe, work=WORK, no_via=[box(-8.7, 33.4, -4.9, 35.1)])      # no via under the print MID


def run(bb):
    os.makedirs(WORK, exist_ok=True)
    c = C(bb.board)
    rule_areas(c); power(c); ring(c)
    print("\n".join(fanout(c)))
    planes(c)
    for l in (I1, I2):
        bb.board.SetLayerType(l, pcbnew.LT_POWER)
    bb.fill_zones()
    pcbnew.SaveBoard(PCB, bb.board)
    print("scripted copper saved; open connections:", bb.unrouted())
    pcbnew.SaveBoard(os.path.join(WORK, "scripted.kicad_pcb"), bb.board)
    c = C(bb.board)
    print("\n".join(kept(c)))
    signals(c)
    pcbnew.SaveBoard(PCB, bb.board)
    pcbnew.SaveBoard(os.path.join(WORK, "routed.kicad_pcb"), bb.board)
    print("routed; open connections:", bb.unrouted())


# ------------------------------------------------------------------ after the autorouter: fills, stitching, silkscreen
def fills(c):
    s = SHAPE.buffer(-0.35)
    poly = lambda *p: Polygon(p)
    slot = unary_union([SENS, box(-0.2, -45, 0.2, -20)])
    c.zone("GND", F, s.difference(slot), 0, clr=0.25, conn="thermal")
    c.zone("GND", B, s.difference(slot), 0, clr=0.25, conn="thermal")
    c.zone("GND", B, PAD_S, 5, clr=0.25)                                   # the copper pad over the cells
    c.zone("GND", F, poly((-11.2, 23.5), (-11.2, 24.5), (-8.6, 24.5), (-8.6, 23.2), (-9.4, 23.2)), 4, clr=0.2)   # ground strip between the driver converter's two tracks
    Z = lambda n, g, pr=3: c.zone(n, F, g.intersection(s), pr, clr=0.2, minw=0.25)
    Z("MOT_U", poly((-13.45, 30.1), (-11.6, 30.4), (-11.4, 36.6), (-12.6, 37.4), (-13.6, 35.8)))
    Z("MOT_V", poly((-15.0, 30.1), (-14.0, 30.1), (-13.75, 34.5), (-13.7, 36.0), (-15.0, 36.5), (-15.3, 34.6)))
    Z("MOT_W", poly((-17.4, 30.4), (-15.55, 30.1), (-15.45, 34.6), (-16.5, 36.0), (-17.7, 34.5)))
    Z("VBAT", poly((-11.4, 27.1), (-9.2, 27.1), (-9.0, 26.7), (-8.2, 26.7), (-8.0, 25.2), (-2.8, 25.2), (-2.8, 28.2), (-7.9, 28.35), (-11.4, 28.2)))
    Z("CHG_PMID", poly((14.1, 15.75), (15.4, 15.75), (15.4, 18.2), (16.0, 18.4), (16.0, 20.8), (14.6, 20.8), (14.1, 18.0)))
    Z("CHG_SW", poly((17.6, 13.62), (18.85, 13.62), (18.85, 17.3), (19.9, 17.3), (19.9, 17.9), (18.85, 17.9), (18.85, 20.8), (16.8, 20.8), (16.8, 18.5), (17.8, 18.2)))
    Z("CHG_SNS", poly((17.5, 12.6), (20.6, 12.0), (20.6, 16.5), (19.25, 16.5), (19.25, 13.4), (17.5, 13.4)))
    Z("VBUS", poly((-2.7, 31.6), (2.7, 31.6), (2.7, 33.0), (1.75, 33.0), (1.75, 32.5), (-1.75, 32.5), (-1.75, 33.0), (-2.7, 33.0)))   # cut back under U2: its pin 5 is open
    Z("VBUS", poly((-2.3, 32.0), (-0.6, 32.0), (-0.6, 16.0), (12.0, 16.0), (12.3, 17.3), (13.4, 17.3), (13.4, 15.9), (12.4, 14.7), (-2.3, 14.7)), 4)
    Z("PACK_NEG", poly((4.6, 37.7), (7.2, 37.7), (7.2, 35.1), (5.5, 34.4), (5.5, 32.3), (3.9, 32.3), (3.9, 34.8)))
    Z("PROT_DD", poly((4.5, 31.5), (6.7, 31.5), (6.7, 28.0), (4.5, 28.0)))
    Z("PACK_POS", poly((9.7, 35.5), (9.7, 37.0), (10.8, 37.5), (13.4, 36.9), (18.8, 33.4), (18.8, 31.7), (16.6, 31.7), (16.0, 33.9), (12.7, 34.9), (10.6, 34.9)))
    Z("PACK_FUSED", poly((16.6, 30.4), (18.8, 30.4), (18.8, 26.9), (16.6, 26.9)))
    Z("VBAT", poly((18.0, 26.4), (21.4, 27.4), (21.4, 24.9), (22.4, 24.7), (22.4, 23.6), (18.0, 23.6)))
    Z("+3V3", poly((-29.6, -5.7), (-28.4, -5.7), (-27.9, -9.0), (-28.2, -12.6), (-27.6, -14.7), (-27.5, -17.8), (-29.4, -17.8), (-29.6, -9.0)))
    Z("VIN_3V3", poly((-22.55, -15.5), (-22.4, -16.0), (-18.0, -16.0), (-18.0, -17.6), (-22.55, -17.6)))


def stitch(c, step=4.0, clear=()):
    """GND vias on a grid: near no other net's copper, away from the aerial, the sensors and the test pads"""
    cu, holes = copper(c.b)
    other = unary_union([s for n, l, s in cu if n != "GND"] + [s for n, l, s in cu if n == "GND" and l == F and s.area < 60 and s.area > 0.02])
    zones = unary_union([Polygon([BF(z.Outline().Outline(0).CPoint(i)) for i in range(z.Outline().Outline(0).PointCount())])
                         for z in c.b.Zones() if not z.GetIsRuleArea() and z.GetLayer() == F and z.GetNetname().lstrip("/") != "GND"])
    hol = unary_union(holes)
    ok = SHAPE.buffer(-0.9).difference(unary_union([other.buffer(0.26), zones.buffer(0.3), hol.buffer(0.55), ANT_POUR.buffer(0.4), SENS.buffer(0.5)] +
                                                   [Point(q).buffer(1.5) for q in PL.FID] + [q.buffer(0.1) for q in clear]))
    n, k = 0, int(45 / step)
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            for dx, dy in ((0, 0), (0.8, 0), (-0.8, 0), (0, 0.8), (0, -0.8)):
                q = (i * step + (step / 2 if j % 2 else 0) + dx, j * step * 0.87 + dy)
                if ok.contains(Point(q).buffer(0.3)):
                    c.via("GND", q, lock=False)
                    n += 1
                    break
    return n


def finish(bb):
    b = pcbnew.LoadBoard(os.path.join(WORK, "routed.kicad_pcb"))
    c = C(b)
    for fp in b.GetFootprints():                       # socket: ground leads and legs join the pour without spokes
        if fp.GetReference() == "J1":
            for q in fp.Pads():
                if q.GetNumber() in ("A1", "A12", "B1", "B12"):
                    q.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    import silk
    log = silk.run(b, silk.labels())
    print("labels placed")
    fills(c)
    print("stitching vias:", stitch(c, clear=silk.spots))
    bb.board = b
    bb.fill_zones()
    b = bb.board
    # stitching vias that ended up on one layer only
    b.BuildConnectivity()
    n = 0
    for t in list(b.GetTracks()):
        if t.GetClass() == "PCB_VIA" and not t.IsLocked() and b.GetConnectivity().TestTrackEndpointDangling(t, False):
            b.Delete(t); n += 1
    print("dangling vias removed:", n)
    pcbnew.SaveBoard(PCB, b)
    silk.finish(PCB, log)
