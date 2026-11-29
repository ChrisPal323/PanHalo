"""Power board M-E02 revision C: the copper stage (called by make_board.py; runs inside the KiCad chroot).

Layers: F.Cu signals + scripted power copper + ground pour; In1.Cu solid ground plane (LT_POWER: the router does not
use it); In2.Cu signals (router) + the 12 V boost rail + ground pour; B.Cu signals + ground pour.

Order:
  1. permanent rule areas: copper keep-out round the three screw holes (all layers r 2.6); no tracks on In2/B.Cu under
     the MCF8316A's and the boost's thermal pads (the ground copper there is the heat path into the plate);
  2. temporary keep-outs (F.Cu) over the battery-input and switch-node copper areas, poured after routing;
  3. the power copper drawn by script and locked (DESIGN.md section 8 gives each width and current):
       VBAT_SW   J1 pins 1-2 -> C1 -> L1 pin 1, U1 VIN, C4; vias to C2 (bottom)       top area, 2-5 mm wide
       SW_BOOST  U1 pins 4-7 -> L1 pin 2, R2, C5                                        top area, 2 mm wide or more
       +12V_BOOST U1 VOUT (pins 14-16) -> C13 -> via -> In2 1.5 mm -> via -> U2 IN (bottom)
       TSTAT_A   U2 OUT (bottom) -> via -> top 1.0 mm under J3's header -> J3 pin 1
       TSTAT_B   J3 pin 2 -> R14 pin 1 (bottom, 1.0 mm); NT1 joins the INA219's sense line at R14's pad
       +12V_FAN  R14 pin 2 -> via -> top 1.0 mm under J3/J7 -> C33 -> U6 VM pins 9-11; NT2 at R14's pad
       MOT_U/V/W U6 pins 13-14 / 16-17 / 19-20 -> J7 pins 1/2/3 (top, 0.75 mm over the pin pairs, then 1.0 mm)
       U1's thermal pad: 8 vias; U6's PGND pins 12/15/18 and GND pins 2/4/26 joined to its thermal pad
  4. ground fan-out: a via beside every ground SMD pad that has no thermal-pad vias;
  5. Freerouting for every net except GND (F.Cu, In2.Cu, B.Cu);
  6. temporary keep-outs removed; pours (VBAT_SW and SW_BOOST areas on F.Cu, GND on all four layers), ground
     stitching vias, fill, connectivity count.
Coordinates: the CAD frame of DESIGN.md (x right, y up, origin at the board centre).
"""
import math
import os
import re
import subprocess

import pcbnew
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from kicadgen.kipcb import FREEROUTING

MM = pcbnew.FromMM
F, B, I1, I2 = pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu
EXCLUDE = ["GND"]

# ---- copper areas (CAD coordinates)
Z_VBAT_F = [(10.4, 13.6), (16.9, 13.6), (16.9, 11.7), (21.0, 11.7), (21.0, 5.4), (17.3, 5.4), (17.3, 9.5),
            (10.4, 9.5)]
Z_SW_F = [(14.0, 3.55), (14.0, 5.45), (16.8, 5.45), (16.8, 4.4), (21.4, 4.4), (21.4, -0.7), (15.9, -0.7),
          (15.9, 3.55)]
POWER_ZONES = [("VBAT_SW", F, Z_VBAT_F), ("SW_BOOST", F, Z_SW_F)]
# keep the ground copper solid under the two thermal pads on the inner signal layer and the bottom
NO_POUR_U4 = [(-20.6, 11.8), (-17.4, 11.8), (-17.4, 13.5), (-20.6, 13.5)]
NO_TRACKS = [("U6_EP", [I2, B], [(-1.6, 2.6), (4.6, 2.6), (4.6, 6.6), (-1.6, 6.6)]),
             ("U1_EP", [I2, B], [(11.3, 2.9), (13.9, 2.9), (13.9, 6.3), (11.3, 6.3)])]


class Ctx:
    def __init__(self, bb, page, cad, pad_xy, here):
        self.bb, self.b, self.page, self.cad, self.pad_xy, self.here = bb, bb.board, page, cad, pad_xy, here
        self.netmap = {n.lstrip("/"): n for n in bb.nets}

    def net(self, name):
        return self.b.FindNet(self.netmap.get(name, name))

    def track(self, name, pts, w, layer=F):
        for a, c in zip(pts[:-1], pts[1:]):
            t = pcbnew.PCB_TRACK(self.b)
            t.SetStart(self.page(*a))
            t.SetEnd(self.page(*c))
            t.SetWidth(MM(w))
            t.SetLayer(layer)
            t.SetNet(self.net(name))
            t.SetLocked(True)
            self.b.Add(t)

    def via(self, name, xy, d=0.6, drill=0.3):
        v = pcbnew.PCB_VIA(self.b)
        v.SetPosition(self.page(*xy))
        v.SetWidth(MM(d))
        v.SetDrill(MM(drill))
        v.SetViaType(pcbnew.VIATYPE_THROUGH)
        v.SetLayerPair(F, B)
        v.SetNet(self.net(name))
        v.SetLocked(True)
        self.b.Add(v)
        return v

    def poly(self, zone, pts):
        ol = zone.Outline()
        ol.NewOutline()
        for (x, y) in pts:
            p = self.page(x, y)
            ol.Append(p.x, p.y)

    def zone(self, name, layer, pts, priority=1, clearance=0.3, minw=0.25, conn="full", spoke=0.8, gap=0.4):
        z = pcbnew.ZONE(self.b)
        z.SetLayer(layer)
        z.SetNet(self.net(name))
        z.SetLocalClearance(MM(clearance))
        z.SetMinThickness(MM(minw))
        z.SetPadConnection({"full": pcbnew.ZONE_CONNECTION_FULL, "thermal": pcbnew.ZONE_CONNECTION_THERMAL,
                            "tht": pcbnew.ZONE_CONNECTION_THT_THERMAL}[conn])
        z.SetThermalReliefGap(MM(gap))
        z.SetThermalReliefSpokeWidth(MM(spoke))
        z.SetAssignedPriority(priority)
        z.SetZoneName(f"{name}_{self.b.GetLayerName(layer)}")
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        self.poly(z, pts)
        self.b.Add(z)
        return z

    def keepout(self, layers, pts, name, tracks=True, vias=True, pour=True):
        z = pcbnew.ZONE(self.b)
        z.SetIsRuleArea(True)
        z.SetDoNotAllowTracks(tracks)
        z.SetDoNotAllowVias(vias)
        (z.SetDoNotAllowZoneFills if hasattr(z, "SetDoNotAllowZoneFills") else z.SetDoNotAllowCopperPour)(pour)
        z.SetDoNotAllowPads(False)
        z.SetDoNotAllowFootprints(False)
        ls = pcbnew.LSET()
        for l in layers:
            ls.AddLayer(l)
        z.SetLayerSet(ls)
        z.SetZoneName(name)
        self.poly(z, pts)
        self.b.Add(z)
        return z


def circle_pts(cx, cy, r, n=40):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


# ------------------------------------------------------------------ geometry for the via placers
def pad_shape(ctx, pad, layer):
    sh = pad.GetEffectivePolygon(layer, pcbnew.ERROR_INSIDE)
    polys = []
    for i in range(sh.OutlineCount()):
        ol = sh.Outline(i)
        pts = [ctx.cad(ol.CPoint(k)) for k in range(ol.PointCount())]
        if len(pts) >= 3:
            polys.append(Polygon(pts))
    return unary_union(polys) if polys else None


def obstacles(ctx, net_name):
    """Copper of other nets on each outer layer, every hole and via, and courtyards per side."""
    other = {F: [], B: []}
    holes = []
    court = {F: [], B: []}
    for fp in ctx.b.GetFootprints():
        side = B if fp.GetLayer() == B else F
        cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == B else pcbnew.F_CrtYd)
        for i in range(cy.OutlineCount()):
            ol = cy.Outline(i)
            pts = [ctx.cad(ol.CPoint(k)) for k in range(ol.PointCount())]
            if len(pts) >= 3:
                court[side].append((fp.GetReference(), Polygon(pts)))
        for p in fp.Pads():
            if p.HasHole():
                holes.append(Point(ctx.cad(p.GetPosition())).buffer(pcbnew.ToMM(p.GetDrillSize().x) / 2))
            for layer in (F, B):
                if not p.IsOnLayer(layer) or p.GetNetname().lstrip("/") == net_name:
                    continue
                s = pad_shape(ctx, p, layer)
                if s is not None:
                    other[layer].append(s)
    for fp in ctx.b.GetFootprints():            # copper drawn in a footprint (the net ties' bridges): no net
        for g in fp.GraphicalItems():
            if isinstance(g, pcbnew.PCB_SHAPE) and g.GetLayer() in (F, B):
                bx = g.GetBoundingBox()
                (x0, y0), (x1, y1) = ctx.cad(pcbnew.VECTOR2I(bx.GetLeft(), bx.GetBottom())), \
                    ctx.cad(pcbnew.VECTOR2I(bx.GetRight(), bx.GetTop()))
                other[g.GetLayer()].append(Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]))
    for t in ctx.b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            holes.append(Point(ctx.cad(t.GetPosition())).buffer(pcbnew.ToMM(t.GetDrillValue()) / 2))
            if t.GetNetname().lstrip("/") != net_name:
                c = Point(ctx.cad(t.GetPosition())).buffer(pcbnew.ToMM(t.GetWidth(F)) / 2)
                other[F].append(c)
                other[B].append(c)
        elif t.GetNetname().lstrip("/") != net_name and t.GetLayer() in (F, B):
            other[t.GetLayer()].append(LineString([ctx.cad(t.GetStart()), ctx.cad(t.GetEnd())])
                                       .buffer(pcbnew.ToMM(t.GetWidth()) / 2))
        elif t.GetNetname().lstrip("/") != net_name and t.GetLayer() == I2:
            # In2 copper of other nets blocks vias too
            other[F].append(LineString([ctx.cad(t.GetStart()), ctx.cad(t.GetEnd())])
                            .buffer(pcbnew.ToMM(t.GetWidth()) / 2))
    return ({k: unary_union(v) for k, v in other.items()}, unary_union(holes), court)


def via_ok(xy, obs, own_ref, keep, board, r_via=0.3, clr=0.22):
    other, holes, court = obs
    p = Point(xy)
    if not board.contains(p):
        return False
    for layer in (F, B):
        if other[layer].distance(p) < r_via + clr:
            return False
    if holes.distance(p) < 0.15 + 0.5 + 0.05:          # hole edge to hole edge 0.5 mm (via drill 0.3)
        return False
    for k in keep:
        if k.distance(p) < r_via + 0.05:
            return False
    return True


def track_clear(line, own_pad, other, half_w=0.15, clr=0.22):
    """A fan-out track from a pad's centre: the part outside its own pad keeps clr from other nets' copper."""
    tail = line.difference(own_pad.buffer(0.02))
    return tail.is_empty or other.distance(tail) >= half_w + clr


def run(bb, page, cad, pad_xy, here, holes, slot, bp):
    ctx = Ctx(bb, page, cad, pad_xy, here)
    b = ctx.b
    log = []
    b.SetLayerType(I1, pcbnew.LT_POWER)
    b.SetLayerType(I2, pcbnew.LT_SIGNAL)

    # ---- 1. permanent keep-outs
    for name, (hx, hy) in holes.items():
        ctx.keepout([F, I1, I2, B], circle_pts(hx, hy, 2.6), f"{name}_COPPER_KEEPOUT")
    keep_shapes = [Point(hx, hy).buffer(2.6) for hx, hy in holes.values()]
    for name, layers, pts in NO_TRACKS:
        ctx.keepout(layers, pts, f"{name}_NO_TRACKS", tracks=True, vias=False, pour=False)
    ctx.keepout([F], NO_POUR_U4, "U4_PINS_NO_POUR", tracks=False, vias=False, pour=True)
    (sx, sy), sw, sl = slot
    keep_shapes.append(Polygon([(sx - sw / 2, sy - sl / 2), (sx + sw / 2, sy - sl / 2), (sx + sw / 2, sy + sl / 2),
                                (sx - sw / 2, sy + sl / 2)]).buffer(0.35))

    # ---- 2. temporary keep-outs over the power areas (poured after routing)
    for n, l, p in POWER_ZONES:
        ctx.keepout([l], p, f"TEMP_{n}_{b.GetLayerName(l)}")

    # ---- 3. scripted power copper
    # VBAT_SW: J1 pins 1-2 into the area (the area itself is poured later); U1 VIN and C4 to the area
    j1a, j1b = pad_xy("J1", 1), pad_xy("J1", 2)
    ctx.track("VBAT_SW", [j1b, j1a, (13.75, 10.4), pad_xy("C1", 1)], 2.0, F)
    ctx.track("VBAT_SW", [pad_xy("C1", 1), (19.8, 9.6), pad_xy("L1", 1)], 2.0, F)
    c4 = pad_xy("C4", 1)
    ctx.track("VBAT_SW", [pad_xy("U1", 9), (14.9, 6.35), c4], 0.3, F)
    ctx.track("VBAT_SW", [c4, (17.6, c4[1])], 0.6, F)
    for xy in ((18.6, 8.6), (19.6, 8.6)):                                    # to C2 on the bottom
        ctx.via("VBAT_SW", xy)
    c2 = pad_xy("C2", 1)
    ctx.track("VBAT_SW", [(18.6, 8.6), (19.6, 8.6)], 0.8, B)
    ctx.track("VBAT_SW", [(18.6, 8.6), c2], 0.8, B)
    ctx.track("VBAT_SW", [(17.6, c4[1]), (19.8, 7.6)], 1.2, F)
    # SW_BOOST: U1 pins 4-7 (one 1.6 mm wide strip over their ends) -> L1 pin 2
    s4, s7 = pad_xy("U1", 4), pad_xy("U1", 7)
    ctx.track("SW_BOOST", [(s4[0] + 0.1, s4[1]), (s7[0] + 0.1, s7[1])], 0.35, F)
    l2 = pad_xy("L1", 2)
    ctx.track("SW_BOOST", [(14.8, 4.6), (16.9, 4.6), (16.9, 2.0), (l2[0], 2.0), l2], 1.6, F)   # 0.2 mm off the thermal pad
    ctx.track("SW_BOOST", [pad_xy("R2", 2), (16.9, pad_xy("R2", 2)[1])], 0.4, F)
    ctx.track("SW_BOOST", [pad_xy("C5", 2), (16.9, pad_xy("C5", 2)[1])], 0.4, F)
    # U1's thermal pad: 8 vias; its ground pins 13 and 20 into the pad
    e1 = pad_xy("U1", 21) if False else cad(bb.fps["U1"].GetPosition())
    for dx in (-0.4, 0.4):
        for dy in (-1.2, -0.4, 0.4, 1.2):
            ctx.via("GND", (e1[0] + dx, e1[1] + dy))
    for pin in (13, 20):
        a = pad_xy("U1", pin)
        if pin == 13:
            a = (a[0] + 0.2, a[1])       # start in the pad's inner half: 0.2 mm from the VOUT join below it
        dx, dy = e1[0] - a[0], e1[1] - a[1]
        if abs(dx) > abs(dy):
            ctx.track("GND", [a, (a[0] + math.copysign(0.75, dx), a[1])], 0.3, F)
        else:
            ctx.track("GND", [a, (a[0], a[1] + math.copysign(0.75, dy))], 0.3, F)
    # SW pins 4-7 joined at their centres (a track end between two pads is not a connection to the router)
    ctx.track("SW_BOOST", [pad_xy("U1", n) for n in (4, 5, 6, 7)], 0.3, F)
    # rev C routing: the boost's right-hand logic pins, hemmed in by the switch-node copper, get their links drawn:
    # FSW (pin 3) to R2, EN (pin 2, FAN_EN) to a via below R2, VCC (pin 1) to C6
    p3, r21 = pad_xy("U1", 3), pad_xy("R2", 1)
    ctx.track("BOOST_FSW", [p3, (p3[0] + 0.6, p3[1]), r21], 0.25, F)
    p2 = pad_xy("U1", 2)
    VEN = (15.0, 2.0)
    ctx.track("FAN_EN", [p2, (p2[0] + 0.35, p2[1]), (VEN[0], p2[1] - 0.4), VEN], 0.25, F)
    ctx.via("FAN_EN", VEN)
    p1, c61 = pad_xy("U1", 1), pad_xy("C6", 1)
    ctx.track("BOOST_VCC", [p1, (p1[0], p1[1] - 0.7), c61], 0.25, F)
    # +12V_BOOST: VOUT pins -> C13 and a via under C13's body -> In2 (1.5 mm) -> via V_B -> U2 IN (bottom)
    v14, v16 = pad_xy("U1", 14), pad_xy("U1", 16)
    ctx.track("+12V_BOOST", [v14, pad_xy("U1", 15), v16], 0.3, F)      # through each VOUT pin's centre
    c13 = pad_xy("C13", 1)
    V1 = (10.1, 5.4)         # rev C routing: above the FB/COMP escape (C13 moved up, placement_c.py)
    v15 = pad_xy("U1", 15)
    ctx.track("+12V_BOOST", [v15, V1], 0.6, F)          # from a pin centre (an end inside a pad connects)
    ctx.track("+12V_BOOST", [V1, (c13[0] + 0.3, c13[1] + 0.3), c13], 0.8, F)
    ctx.via("+12V_BOOST", V1, d=0.8, drill=0.4)
    VB = (-7.0, -7.0)
    ctx.track("+12V_BOOST", [V1, (9.2, 4.9), (9.2, -11.0), (-7.0, -11.0), VB], 1.5, I2)
    ctx.via("+12V_BOOST", VB, d=0.8, drill=0.4)
    u2in = pad_xy("U2", 4)
    ctx.track("+12V_BOOST", [VB, (u2in[0], -7.0), u2in], 1.0, B)
    # TSTAT_A: U2 OUT -> via VA -> top under J3 -> J3 pin 1
    u2out = pad_xy("U2", 5)
    VA = (-8.5, -15.0)
    ctx.track("TSTAT_A", [u2out, VA], 1.0, B)
    ctx.via("TSTAT_A", VA, d=0.8, drill=0.4)
    j31 = pad_xy("J3", 1)
    ctx.track("TSTAT_A", [VA, (j31[0], -14.25), j31], 1.0, F)
    # TSTAT_B: J3 pin 2 -> R14 pin 1 (bottom), net tie NT1 on R14's pad
    j32, r141, r142 = pad_xy("J3", 2), pad_xy("R14", 1), pad_xy("R14", 2)
    ctx.track("TSTAT_B", [j32, (j32[0], -5.8), r141], 1.0, B)
    ctx.track("TSTAT_B", [r141, pad_xy("NT1", 1)], 0.5, B)
    ctx.track("+12V_FAN", [r142, pad_xy("NT2", 1)], 0.5, B)
    # +12V_FAN: R14 pin 2 -> via VF -> top under J3/J7 -> C33 -> VM pins 9-11
    VF = (-5.0, -12.6)
    ctx.track("+12V_FAN", [r142, VF], 1.0, B)
    ctx.via("+12V_FAN", VF, d=0.8, drill=0.4)
    c33 = pad_xy("C33", 1)
    # rev C routing: the VM feed runs at y 1.0 (was 1.5) so that the charge-pump pin's via fits above it
    ctx.track("+12V_FAN", [VF, (-2.3, -9.9), (-2.3, 1.0), (-1.6, 1.0)], 1.0, F)
    ctx.track("+12V_FAN", [(-1.6, 1.0), (-0.75, 1.0), (-0.75, 2.17)], 1.0, F)
    ctx.track("+12V_FAN", [c33, (c33[0], 0.8)], 0.5, F)
    # motor phases: 0.75 mm over the pin pairs, then 1.0 mm to J7
    for (pa, pb), j, mid in (((13, 14), 1, ((1.0, 0.3), (0.0, -0.7))),
                             ((16, 17), 2, ((2.5, 0.6), (3.07, -0.2))),
                             ((19, 20), 3, ((4.0, 0.6), (6.57, -1.4)))):
        name = {1: "MOT_U", 2: "MOT_V", 3: "MOT_W"}[j]
        a, c = pad_xy("U6", pa), pad_xy("U6", pb)
        xm = (a[0] + c[0]) / 2
        # pin to pin through their centres, in two halves that meet where the 0.75 mm trunk starts: the router
        # counts a connection only where track ends meet (a T-junction is not one)
        ctx.track(name, [a, (xm, a[1])], 0.3, F)
        ctx.track(name, [(xm, a[1]), c], 0.3, F)
        ctx.track(name, [(xm, a[1]), (xm, 1.3)], 0.75, F)
        ctx.track(name, [(xm, 1.3), mid[0], mid[1], pad_xy("J7", j)], 1.0, F)
    # U6: PGND pins 12/15/18 and GND pins 2/4/26 joined to the thermal pad
    e6 = cad(bb.fps["U6"].GetPosition())
    for pin in (12, 15, 18, 2, 4, 26, 32, 33, 34, 35):      # 32-35: unused inputs tied to ground
        a = pad_xy("U6", pin)
        dx, dy = e6[0] - a[0], e6[1] - a[1]
        if abs(dx) > abs(dy):
            ctx.track("GND", [a, (a[0] + math.copysign(0.9, dx), a[1])], 0.3, F)
        else:
            ctx.track("GND", [a, (a[0], a[1] + math.copysign(0.9, dy))], 0.3, F)
    # rev C routing: the buck's two nets leave the chip's left side between C36 and C38 and round L2 (rotated so
    # that its switch pad faces the chip): SW_BK straight to L2.1, FB_BK up beside C38 and over L2 to L2.2
    p5, l21 = pad_xy("U6", 5), pad_xy("L2", 1)
    ctx.track("MOT_SW_BK", [p5, (p5[0] - 0.7, p5[1]), (-5.0, p5[1]), (l21[0], p5[1] + 0.85), l21], 0.3, F)
    p3, l22 = pad_xy("U6", 3), pad_xy("L2", 2)
    ctx.track("MOT_FB_BK", [p3, (p3[0] - 0.7, p3[1]), (-4.95, p3[1]), (-4.95, 9.2), (l22[0], 9.2), l22], 0.3, F)
    # charge-pump pins: CPL (6) straight into C36.2, CPH (7) down a lane at x -2.62 into C36.1, CP (8) to a via
    # just below the pin (C35 is reached from there by the router)
    p6, p7, p8 = pad_xy("U6", 6), pad_xy("U6", 7), pad_xy("U6", 8)
    c362, c361 = pad_xy("C36", 2), pad_xy("C36", 1)
    ctx.track("MOT_CPL", [p6, (c362[0], p6[1])], 0.2, F)
    ctx.track("MOT_CPH", [p7, (-2.62, p7[1]), (-2.62, c361[1]), c361], 0.2, F)
    VCP = (-2.0, 2.05)
    ctx.track("MOT_CP", [p8, (VCP[0], p8[1] - 0.25), VCP], 0.2, F)
    ctx.via("MOT_CP", VCP)
    # the ADS1115's SDA pin (bottom row, next to the notch) escapes under the chip's body to a via
    u59 = pad_xy("U5", 9)
    ctx.track("SDA", [u59, (u59[0], u59[1] + 2.05)], 0.2, B)       # via between TP8 and TP9 (top)
    ctx.via("SDA", (u59[0], u59[1] + 2.05))
    # VM pins 9-10-11 joined through their centres
    ctx.track("+12V_FAN", [pad_xy("U6", n) for n in (9, 10, 11)], 0.3, F)
    bb.save()

    # ---- 4. ground fan-out: a via beside each ground SMD pad (thermal pads have their own vias)
    skip = {("U6", "41"), ("U1", "21"), ("U2", "9"), ("U6", "12"), ("U6", "15"), ("U6", "18"), ("U6", "2"),
            ("U6", "32"), ("U6", "33"), ("U6", "34"), ("U6", "35"),
            ("U6", "4"), ("U6", "26"), ("U1", "13"), ("U1", "20")}
    board = Polygon(bp(0.3 + 0.35))
    placed = []
    obs = obstacles(ctx, "GND")
    reserved = [Polygon(p).buffer(0.3) for _, _, p in POWER_ZONES]
    for fp in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
        ref = fp.GetReference()
        if ref.startswith("H") or ref.startswith("NT"):
            continue
        for p in fp.Pads():
            if p.GetNetname().lstrip("/") != "GND" or p.HasHole() or p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD:
                continue
            if (ref, p.GetNumber()) in skip or not p.GetNumber():
                continue
            layer = F if fp.GetLayer() == F else B
            c = cad(p.GetPosition())
            shp = pad_shape(ctx, p, layer)
            minx, miny, maxx, maxy = shp.bounds
            cands = []
            for dist in (0.55, 0.75, 1.0, 1.3, 1.7, 2.2):
                cands += [(maxx + dist, c[1]), (minx - dist, c[1]), (c[0], maxy + dist), (c[0], miny - dist),
                          (maxx + dist * 0.7, maxy + dist * 0.7), (minx - dist * 0.7, maxy + dist * 0.7),
                          (maxx + dist * 0.7, miny - dist * 0.7), (minx - dist * 0.7, miny - dist * 0.7)]
            done = False
            for xy in cands:
                if via_ok(xy, obs, ref, keep_shapes + reserved + [Point(q).buffer(0.65) for q in placed], board) \
                        and track_clear(LineString([c, xy]), shp, obs[0][layer]):
                    ctx.via("GND", xy)
                    ctx.track("GND", [c, xy], 0.3, layer)
                    placed.append(xy)
                    log.append(f"{ref}.{p.GetNumber()} -> via at ({xy[0]:.2f}, {xy[1]:.2f})")
                    done = True
                    obs = obstacles(ctx, "GND")
                    break
            if not done:
                log.append(f"{ref}.{p.GetNumber()} -> NO VIA")
    open(os.path.join(here, "reports", "fanout.txt"), "w").write("\n".join(log) + "\n")
    print(f"ground fan-out: {sum('via at' in x for x in log)} vias, {sum('NO VIA' in x for x in log)} pads without one")
    for x in log:
        if "NO VIA" in x:
            print("  ", x)
    bb.save()
    if os.environ.get("PANHALO_E2_STAGE") == "fanout":
        print("stopped after the fan-out (PANHALO_E2_STAGE=fanout)")
        return

    # ---- 5. Freerouting for every other net
    route_dir = os.path.join(here, "route")
    os.makedirs(route_dir, exist_ok=True)
    dsn, ses = os.path.join(route_dir, "board.dsn"), os.path.join(route_dir, "board.ses")
    if os.path.exists(ses):
        os.remove(ses)
    if not pcbnew.ExportSpecctraDSN(b, dsn):
        raise RuntimeError("DSN export failed")
    prepare_dsn(dsn, [ctx.netmap.get(n, n) for n in EXCLUDE])
    env = {k: v for k, v in os.environ.items() if k.lower() != "https_proxy"}
    passes = os.environ.get("PANHALO_E2_PASSES", "40")
    cmd = FREEROUTING + ["-de", dsn, "-do", ses, "-mp", passes, "-mt", "2"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=5400)
    open(os.path.join(here, "reports", "freerouting.log"), "w").write(" ".join(cmd) + "\n\n" + r.stdout + r.stderr)
    if r.returncode != 0 or not os.path.exists(ses):
        raise RuntimeError("Freerouting failed:\n" + (r.stdout + r.stderr)[-3000:])
    if not pcbnew.ImportSpecctraSES(b, ses):
        raise RuntimeError("session import failed")
    bb.save()
    thin_log = fix_thin_tracks(ctx)
    open(os.path.join(here, "reports", "thin_tracks.txt"), "w").write("\n".join(thin_log) + "\n")
    print(f"router neck-downs: {len(thin_log)} tracks widened or removed (reports/thin_tracks.txt)")
    bb.save()

    # ---- 6. pours
    for z in list(b.Zones()):
        if z.GetIsRuleArea() and z.GetZoneName().startswith("TEMP_"):
            b.Remove(z)
            _KEEP.append(z)
    for n, l, p in POWER_ZONES:
        ctx.zone(n, l, p, priority=2)
    edge = bp(0.3)
    ctx.zone("GND", I1, edge, priority=0, conn="tht", spoke=0.5, gap=0.3, clearance=0.3)
    ctx.zone("GND", I2, edge, priority=0, conn="tht", spoke=0.5, gap=0.3, clearance=0.25)
    ctx.zone("GND", F, edge, priority=0, conn="tht", spoke=0.45, gap=0.3, clearance=0.25)
    ctx.zone("GND", B, edge, priority=0, conn="tht", spoke=0.45, gap=0.3, clearance=0.25)
    # through-hole pads of the battery input: thermal spokes 0.8 mm (JLC solders them by hand; up to 4.5 A)
    for p in bb.fps["J1"].Pads():
        if p.GetNumber() in ("1", "2", "3", "4"):
            p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_THERMAL)
            p.SetLocalThermalSpokeWidthOverride(MM(0.8))
            p.SetThermalGap(MM(0.4))
    bb.fill_zones()
    b = bb.board
    ctx.b = b
    bb.save()
    b.BuildConnectivity()
    print("unconnected after pours:", b.GetConnectivity().GetUnconnectedCount(False))
    post_route(bb, page, cad, here, slot, bp)


POWER_NETS = {"+12V_BOOST", "+12V_FAN", "TSTAT_A", "TSTAT_B", "MOT_U", "MOT_V", "MOT_W", "VBAT_SW", "SW_BOOST"}


def _one_layer_vias(b, cad, log):
    """Remove unlocked vias that touch copper of their net on one layer only (rip-up leftovers): DRC 'via
    dangling'. A via touching a pad or a pour of its net is kept."""
    import maze_power as maze
    n = 0
    zones_by_net = {z.GetNetCode() for z in b.Zones() if not z.GetIsRuleArea()}
    for v in [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA" and not t.IsLocked()]:
        if v.GetNetCode() in zones_by_net:
            continue
        c = v.GetPosition()
        pv = Point(cad(c))
        r = pcbnew.ToMM(v.GetWidth(F)) / 2
        layers = {t.GetLayer() for t in b.GetTracks() if t.GetClass() == "PCB_TRACK" and t.GetNetCode() == v.GetNetCode()
                  and LineString([cad(t.GetStart()), cad(t.GetEnd())]).distance(pv) < r + pcbnew.ToMM(t.GetWidth()) / 2}
        vc = pv.buffer(r + 0.01)
        pads = [p for fp in b.GetFootprints() for p in fp.Pads() if p.GetNetCode() == v.GetNetCode()
                and any(p.IsOnLayer(L) and (lambda g: g is not None and g.intersects(vc))(_pad_poly(p, L, cad))
                        for L in (F, B))]
        if len(layers) <= 1 and not pads:
            maze._remove(b, v)
            n += 1
            log.append(f"via on one layer only removed: {v.GetNetname()} at {cad(c)}")
    return n


def _pad_poly(p, layer, cad):
    sh = p.GetEffectivePolygon(layer, pcbnew.ERROR_INSIDE)
    polys = []
    for i in range(sh.OutlineCount()):
        ol = sh.Outline(i)
        pts = [cad(ol.CPoint(k)) for k in range(ol.PointCount())]
        if len(pts) >= 3:
            polys.append(Polygon(pts))
    return unary_union(polys) if polys else None


def post_route(bb, page, cad, here, slot, bp):
    """After Freerouting and the pours: the grid router (maze_power.py, three layers) joins what Freerouting left in
    pieces, ground pads without a via get one, dangling pieces go, vias get a 0.15 mm ring; then the pours are
    refilled. Also run alone on a routed board: PANHALO_E2_STAGE=post kpython make_board.py."""
    import maze_power as maze
    b = bb.board
    log = []
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA" and not t.IsLocked():
            d, dr = pcbnew.ToMM(t.GetWidth(F)), pcbnew.ToMM(t.GetDrillValue())
            if (d - dr) / 2 < 0.15 - 1e-4:
                t.SetDrill(MM(max(0.3, d - 0.3)))
                if d < 0.6:
                    t.SetWidth(MM(0.6))
                log.append(f"via ring: {t.GetNetname()} at {cad(t.GetPosition())} drill set to {max(0.3, d - 0.3):.2f}")
    # scripted escapes added after a board was routed (kept in step with run())
    fpu5 = next(f for f in b.GetFootprints() if f.GetReference() == "U5")
    u59 = next(cad(p.GetPosition()) for p in fpu5.Pads() if p.GetNumber() == "9")
    vxy = (u59[0], u59[1] + 2.05)
    if not any(t.GetClass() == "PCB_VIA" and math.dist(cad(t.GetPosition()), vxy) < 0.05 for t in b.GetTracks()):
        ctx3 = Ctx.__new__(Ctx)
        ctx3.b, ctx3.page = b, page
        ctx3.netmap = {"SDA": "/SDA"}
        for t in [t for t in b.GetTracks() if t.GetNetname().lstrip("/") == "SDA" and not t.IsLocked()
                  and t.GetClass() == "PCB_TRACK" and LineString([cad(t.GetStart()), cad(t.GetEnd())]).distance(
                      LineString([u59, vxy])) < 0.45]:
            maze._remove(b, t)
        ctx3.track("SDA", [u59, vxy], 0.2, B)
        ctx3.via("SDA", vxy)
        log.append("scripted: SDA escape from U5 pin 9 to a via under the chip")
    (sx, sy), sw, sl = slot
    outline = Polygon(bp(0.0)).difference(
        Polygon([(sx - sw / 2, sy - sl / 2), (sx + sw / 2, sy - sl / 2), (sx + sw / 2, sy + sl / 2),
                 (sx - sw / 2, sy + sl / 2)]))
    widths = {n: 0.3 for n in POWER_NETS}
    left = maze.route_leftovers(b, page, cad, outline, ["GND"], widths, log, budget=320)
    left_g = maze.anchor_plane_pads(b, page, cad, outline, ["GND"], {"GND": 0.3}, log)
    if left_g:
        # a ground pad still without a via: allowed to push autorouted copper aside, which is then re-routed
        ripped = set()
        left_g = maze.anchor_plane_pads(b, page, cad, outline, ["GND"], {"GND": 0.3}, log, ripup=True,
                                        ripped_out=ripped)
        if ripped:
            log.append(f"ground anchors ripped up parts of {sorted(ripped)}; routing them again")
            left = maze.route_leftovers(b, page, cad, outline, ["GND"], widths, log, budget=120)
    maze.cleanup_dangling(b, cad, ["GND"], log)
    _one_layer_vias(b, cad, log)
    # no ground pour round the LM75B's address pins: it reached pin 7 through a 0.03 mm neck (DRC connection
    # width); the pins have their own vias
    if not any(z.GetIsRuleArea() and z.GetZoneName() == "U4_PINS_NO_POUR" for z in b.Zones()):
        ctx2 = Ctx.__new__(Ctx)
        ctx2.b, ctx2.page = b, page
        ctx2.keepout([F], NO_POUR_U4, "U4_PINS_NO_POUR", tracks=False, vias=False, pour=True)
    open(os.path.join(here, "reports", "maze.txt"), "w").write(
        "\n".join(log) + f"\nnets still in pieces: {left}\nground pieces without a via: {left_g}\n")
    print(f"grid router: {len(log)} actions; nets still in pieces: {left}; ground pieces unanchored: {left_g}")
    bb.fill_zones()
    # last clean-up with KiCad's own test: unlocked tracks with a dangling end go (rip-up leftovers); what that
    # cuts is joined again by the grid router; at most three rounds
    for rnd in range(3):
        b = bb.board
        removed = 0
        for _ in range(10):
            b.BuildConnectivity()
            conn = b.GetConnectivity()
            dead = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK" and not t.IsLocked()
                    and conn.TestTrackEndpointDangling(t, False)]
            if not dead:
                break
            for t in dead:
                b.Remove(t)
                _KEEP.append(t)
            removed += len(dead)
        removed += _one_layer_vias(b, cad, log)
        print(f"round {rnd + 1}: dangling pieces removed: {removed}")
        if not removed:
            break
        left = maze.route_leftovers(b, page, cad, outline, ["GND"], widths, log, budget=80)
        maze.cleanup_dangling(b, cad, ["GND"], log)
        bb.fill_zones()
    ctx2 = Ctx.__new__(Ctx)
    ctx2.b, ctx2.cad = bb.board, cad
    thin = fix_thin_tracks(ctx2)
    log += thin
    print(f"final width check: {len(thin)} tracks widened or removed")
    open(os.path.join(here, "reports", "maze.txt"), "w").write(
        "\n".join(log) + f"\nnets still in pieces: {left}\nground pieces without a via: {left_g}\n")
    bb.fill_zones()
    bb.save()
    bb.board.BuildConnectivity()
    print("unconnected after the grid router:", bb.board.GetConnectivity().GetUnconnectedCount(False))


GND_CLASS = "GNDX"
_KEEP = []
EDGE_MARGIN_UM = 120.0      # Freerouting keeps 0.2 mm from the outline and cut-outs; JLC wants 0.3 mm (+ 0.02)


def _coords(text):
    v = [float(x) for x in text.split()]
    return list(zip(v[0::2], v[1::2]))


def _fmt(pts):
    return " ".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def prepare_dsn(path, gnd_names):
    """Rev C (after the first routing put signal tracks through the ground fan-out vias): the ground net is NOT
    removed from Freerouting's job any more: its pads, fan-out vias and stubs stay in the DSN as obstacles, it has
    a class of its own and In1 is its plane, so Freerouting only adds a via to the plane for a ground pad that has
    none. (Freerouting 2.5.0's --router.autorouter.ignore_net_classes did not keep it from routing the class.) Also:
      - the outline is inset by EDGE_MARGIN_UM and the board cut-outs (the motor-lead slot) are grown by it, so the
        router's 0.2 mm clearance gives the 0.3 mm copper-to-edge of the JLC rules;
      - In1 (the solid ground plane) is declared as a plane of the ground net."""
    t = open(path).read()
    for name in gnd_names:
        for form in _q(name):
            for m in list(re.finditer(r"\(plane " + re.escape(form) + r" ", t))[::-1]:
                e = _block_end(t, m.start())
                t = t[:m.start()] + t[e:]       # replaced by the whole-board In1 plane below
    # ground out of the existing classes ...
    drop = {f for n in gnd_names for f in _q(n)}
    out, i = [], 0
    while True:
        j = t.find("(class ", i)
        if j < 0:
            out.append(t[i:])
            break
        out.append(t[i:j])
        k = j + 1
        while True:
            if t[k] == '"':
                k = t.index('"', k + 1) + 1
                continue
            if t[k] == "(":
                break
            k += 1
        toks = re.findall(r'"[^"]*"|[^\s]+|\s+', t[j:k])
        out.append("".join(x for x in toks if x.strip() not in drop))
        i = k
    t = "".join(out)
    # ... and into a class of its own
    present = [n for n in gnd_names if re.search(r"\(net " + re.escape(n) + r"\s*\n", t)] or \
              [f'"{n}"' for n in gnd_names]
    j = t.find("(class ")
    t = (t[:j] + f'(class {GND_CLASS} ' + " ".join(present) +
         '\n      (circuit (use_via "Via[0-3]_600:300_um"))\n      (rule (width 300) (clearance 200))\n    )\n    '
         + t[j:])
    # outline inset, cut-outs grown
    m = re.search(r"\(boundary\s*\(path pcb 0 ([^)]*)\)\s*\)", t)
    outline = Polygon(_coords(m.group(1)))
    inset = outline.buffer(-EDGE_MARGIN_UM, join_style=2)
    t = t[:m.start()] + "(boundary\n      (path pcb 0  " + _fmt(list(inset.exterior.coords)) + ")\n    )" + t[m.end():]
    for m in list(re.finditer(r'\(keepout "" \(polygon signal 0 ([^)]*)\)\)', t))[::-1]:
        g = Polygon(_coords(m.group(1))).buffer(EDGE_MARGIN_UM, join_style=1)
        t = t[:m.start()] + '(keepout "" (polygon signal 0  ' + _fmt(list(g.exterior.coords)) + "))" + t[m.end():]
    # In1 is the ground plane: declared as a plane of the ground net, so Freerouting neither routes on it nor
    # treats a ground pad with a via as unconnected (a wire keep-out was tried: Freerouting also keeps vias out)
    j = t.find('\n    (via "')
    assert 0 < j < t.find("(placement"), "structure via line not found"
    t = (t[:j] + f'\n    (plane {gnd_names[0]} (polygon In1.Cu 0  ' + _fmt(list(inset.exterior.coords)) + "))" + t[j:])
    open(path, "w").write(t)


def fix_thin_tracks(ctx):
    """Freerouting necks a track down where it enters a pad narrower than the track (it cannot be switched off in
    2.5.0). A neck below the class floor (0.127 mm signal, 0.3 mm Power) is removed if it lies inside same-net
    copper (a pad or a locked track: a redundant link) and widened to the floor otherwise; DRC then checks it."""
    b = ctx.b
    log = []
    same = {}
    for fp in b.GetFootprints():
        for p in fp.Pads():
            for layer in (F, B):
                if p.IsOnLayer(layer):
                    sh = pad_shape(ctx, p, layer)
                    if sh is not None:
                        same.setdefault((p.GetNetname(), layer), []).append(sh)
    for t in b.GetTracks():
        if t.GetClass() == "PCB_TRACK" and t.IsLocked():
            same.setdefault((t.GetNetname(), t.GetLayer()), []).append(
                LineString([ctx.cad(t.GetStart()), ctx.cad(t.GetEnd())]).buffer(pcbnew.ToMM(t.GetWidth()) / 2))
    same = {k: unary_union(v) for k, v in same.items()}
    for t in list(b.GetTracks()):
        if t.GetClass() != "PCB_TRACK" or t.IsLocked():
            continue
        w = pcbnew.ToMM(t.GetWidth())
        floor = 0.3 if "Power" in t.GetNetClassName() else 0.127
        if w >= floor - 1e-4:
            continue
        seg = LineString([ctx.cad(t.GetStart()), ctx.cad(t.GetEnd())]) if t.GetLength() > 0 else \
            Point(ctx.cad(t.GetStart()))
        cu = same.get((t.GetNetname(), t.GetLayer()))
        where = f"{t.GetNetname()} {b.GetLayerName(t.GetLayer())} {ctx.cad(t.GetStart())} w {w:.3f}"
        if cu is not None and cu.buffer(0.01).contains(seg):
            b.Remove(t)
            _KEEP.append(t)                  # keep a reference: Python must not free a removed board item
            log.append("removed (inside same-net copper): " + where)
        else:
            t.SetWidth(pcbnew.FromMM(floor))
            log.append(f"widened to {floor}: " + where)
    return log


def _block_end(text, i):
    depth = 0
    k = i
    while k < len(text):
        ch = text[k]
        if ch == '"':
            k = text.index('"', k + 1)
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return k + 1
        k += 1
    raise ValueError("unbalanced")


def _q(name):
    return [name, f'"{name}"']


def edit_dsn(path, names):
    """Take the given nets out of Freerouting's job (from the head board's routing.py)."""
    t = open(path).read()
    for name in names:
        for form in _q(name):
            for m in list(re.finditer(r"\(net " + re.escape(form) + r"\s*\n", t))[::-1]:
                e = _block_end(t, m.start())
                t = t[:m.start()] + t[e:]
            for m in list(re.finditer(r"\(plane " + re.escape(form) + r" ", t))[::-1]:
                e = _block_end(t, m.start())
                t = t[:m.start()] + t[e:]
    out_lines = []
    pat = re.compile(r"\(net (" + "|".join(re.escape(f) for n in names for f in _q(n)) + r")\)")
    for line in t.split("\n"):
        s = line.strip()
        if (s.startswith("(wire") or s.startswith("(via")) and pat.search(line):
            continue
        out_lines.append(line)
    t = "\n".join(out_lines)
    drop = {f for n in names for f in _q(n)}
    out, i = [], 0
    while True:
        j = t.find("(class ", i)
        if j < 0:
            out.append(t[i:])
            break
        out.append(t[i:j])
        k = j + 1
        while True:
            if t[k] == '"':
                k = t.index('"', k + 1) + 1
                continue
            if t[k] == "(":
                break
            k += 1
        head = t[j:k]
        toks = re.findall(r'"[^"]*"|[^\s]+|\s+', head)
        out.append("".join(x for x in toks if x.strip() not in drop))
        i = k
    t = "".join(out)
    open(path, "w").write(t)
    left = [n for n in names for f in _q(n) if re.search(r"\(net " + re.escape(f) + r"\s*\n", t)]
    if left:
        raise RuntimeError(f"nets still in the DSN network: {left}")
