"""Head board routing, revision B (called by make_board.py; runs inside the KiCad chroot).

Layers: F.Cu signals + ground pour; In1.Cu solid ground plane; In2.Cu +3V3 plane; B.Cu signals, the
battery-path pours and a ground pour. The inner layers are plane layers: Freerouting does not use them.

Order:
  1. permanent rule areas: copper keep-outs round the four screw holes (top and bottom r 4.0, inner r 2.6);
  2. power copper drawn by script, locked: the battery path as copper areas (reserved during autorouting by
     temporary keep-outs, poured afterwards), the vias and short tracks that join their pads on the other
     side, the buck-boost's switching tracks, the USB-C ground pads to its shell, ground stubs of the
     exposed pads;
  3. fan-out vias: a via beside every SMD pad on GND (to In1) and on +3V3 (to In2), and beside every LED's
     anode (to In2);
  4. Freerouting for every other net, with GND, +3V3 and the battery-path nets taken out of its job;
  5. pours (In1 GND, In2 +3V3, F/B ground, the battery-path areas), ground stitching vias, fill, and a
     connectivity count.
Coordinates: the CAD frame of DESIGN.md (x right, y up, origin at the board centre).
"""
import math
import os
import re
import subprocess

import pcbnew
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

from kicadgen.kipcb import FREEROUTING

MM = pcbnew.FromMM
F, B, I1, I2 = pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu
HOLES = [(37 * math.cos(math.radians(t)), 37 * math.sin(math.radians(t))) for t in (60, 120, 240, 300)]
PLANE_NETS = ("GND",)             # rev B2: In2 is a signal layer; +3V3 is routed as a net
# regions where the ground plane In1 carries no wire (CAD x0, y0, x1, y1): the 3.3 V converter's switching loop,
# the charger and its thermal vias, the 3 A battery ground return from the cable header to Q2
IN1_SOLID = [(14.5, -22.5, 29.5, -11.0), (22.0, 10.5, 27.5, 16.0), (4.0, 17.0, 27.0, 28.5)]
EXCLUDE = ["GND", "BAT_RAW_P", "BAT_RAW_N", "BAT_P", "VBAT_SW", "BB_L1", "BB_L2"]

# ---- battery-path copper areas (CAD coordinates; DESIGN.md section 9.2 gives the current in each)
Z_BAT_RAW_P_B = [(26.3, 12.7), (33.4, 12.7), (33.4, 16.5), (28.9, 16.5), (28.9, 25.3), (26.3, 25.3)]
Z_BAT_P_B = [(21.55, 23.38), (23.3, 23.38), (23.3, 15.9), (25.7, 15.9), (25.7, 22.8), (25.9, 22.8),
             (25.9, 28.3), (21.55, 28.3)]
Z_BAT_P_T = [(24.25, 14.15), (24.95, 14.15), (24.95, 15.55), (25.0, 15.55), (25.0, 18.3), (22.9, 18.3),
             (22.9, 15.55), (24.25, 15.55)]
Z_BAT_RAW_N_T = [(25.3, 17.7), (28.6, 17.7), (28.6, 16.8), (33.2, 16.8), (33.2, 21.2), (25.3, 21.2)]
Z_VBAT_SW_B = [(10.2, 22.6), (21.1, 22.6), (21.1, 25.45), (18.9, 25.45), (18.9, 27.6), (10.2, 27.6)]
Z_VBAT_SW_T = [(10.2, 22.4), (16.9, 22.4), (16.9, 27.6), (10.2, 27.6)]
POWER_ZONES = [("BAT_RAW_P", B, Z_BAT_RAW_P_B), ("BAT_P", B, Z_BAT_P_B), ("BAT_P", F, Z_BAT_P_T),
               ("BAT_RAW_N", F, Z_BAT_RAW_N_T), ("VBAT_SW", B, Z_VBAT_SW_B), ("VBAT_SW", F, Z_VBAT_SW_T)]
V_BAT_P_UP = [(23.6, 17.75), (24.4, 17.75)]          # bottom BAT_P lobe -> top BAT_P area (charger)
V_BAT_P_GATE = (23.1, 25.6)                          # bottom BAT_P area -> R5, R3 (top)
V_Q1_GATE = (22.2, 22.0)                             # Q1's gate (bottom) -> its gate network (top)
V_VBAT_SW = [(15.0, 25.0), (16.2, 25.0), (15.6, 25.75)]
V_Q2_GND = [(23.55, 19.0), (23.55, 19.9), (23.55, 20.8), (23.55, 21.7)]   # Q2's sources -> ground


class Ctx:
    def __init__(self, bb, page, cad, pad_xy, here):
        self.bb, self.b, self.page, self.cad, self.pad_xy, self.here = bb, bb.board, page, cad, pad_xy, here
        self.netmap = {n.lstrip("/"): n for n in bb.nets}

    def net(self, name):
        return self.b.FindNet(self.netmap.get(name, name))

    def track(self, name, pts, w, layer=B):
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


def outline_pts(inset=0.0, n=180):
    """The board outline (disc of r 41 with the flat at y 40.6), inset by the given distance."""
    r, yf = 41.0 - inset, 40.6 - inset
    pts = []
    a0 = math.asin(yf / r)
    a1 = math.pi - a0
    for k in range(n + 1):                      # from the flat's right end clockwise round to its left end
        a = a0 - (2 * math.pi - (a1 - a0)) * k / n
        pts.append((r * math.cos(a), r * math.sin(a)))
    return pts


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
    return ({k: unary_union(v) for k, v in other.items()}, unary_union(holes), court)


BOARD = Polygon(outline_pts(0.0))


def via_ok(xy, obs, own_ref, keep, r_via=0.3, clr=0.22):
    other, holes, court = obs
    p = Point(xy)
    if not BOARD.buffer(-(0.3 + r_via + 0.05)).contains(p):
        return False
    for layer in (F, B):
        if other[layer].distance(p) < r_via + clr:
            return False
    if holes.distance(p) < 0.15 + 0.5 + 0.05:          # hole edge to hole edge 0.5 mm (via drill 0.3)
        return False
    for layer in (F, B):
        for ref, pg in court[layer]:
            if ref != own_ref and pg.contains(p):
                return False
    for k in keep:
        if k.distance(p) < r_via + 0.05:
            return False
    return True


def run(bb, page, cad, pad_xy, here):
    ctx = Ctx(bb, page, cad, pad_xy, here)
    b = ctx.b
    log = []

    # ---- 1. permanent keep-outs round the screw holes
    for i, (hx, hy) in enumerate(HOLES):
        ctx.keepout([F, B], circle_pts(hx, hy, 4.0), f"HOLE{i + 1}_OUTER_KEEPOUT")
        ctx.keepout([I1, I2], circle_pts(hx, hy, 2.6), f"HOLE{i + 1}_INNER_KEEPOUT")
    keep_shapes = [Point(hx, hy).buffer(4.0) for hx, hy in HOLES]
    keep_shapes.append(box(-9.5, -45, 9.5, -33.55))                       # the module's antenna keep-out
    for i, (x0, y0, x1, y1) in enumerate(IN1_SOLID):
        ctx.keepout([I1], [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f"IN1_SOLID_{i + 1}", tracks=True, vias=False,
                    pour=False)
    power_polys = {(n, l): Polygon(p) for n, l, p in POWER_ZONES}

    # ---- 2. temporary keep-outs reserving the power areas during autorouting
    for n, l, p in POWER_ZONES:
        ctx.keepout([l], p, f"TEMP_{n}_{b.GetLayerName(l)}")

    # ---- 3. scripted power copper (locked)
    # J4: ground contacts A1/B12 and A12/B1 to the shell's through-hole legs beside them
    for sx in (-1, 1):
        g = pad_xy("J4", "A1" if sx < 0 else "B1")
        ctx.track("GND", [g, (sx * 4.05, g[1])], 0.3, B)
    # Q1's gate: pin 4 (bottom) -> via -> the gate network on the top
    q = pad_xy("Q1", 4)
    ctx.track("Q1_GATE", [q, (V_Q1_GATE[0], q[1] - 0.35), V_Q1_GATE], 0.3, B)
    ctx.via("Q1_GATE", V_Q1_GATE)
    # BAT_P: bottom area -> top for R5 and R3 (the gate pull-up and the cell-voltage divider)
    ctx.via("BAT_P", V_BAT_P_GATE)
    ctx.track("BAT_P", [pad_xy("R5", 1), V_BAT_P_GATE], 0.8, F)
    ctx.track("BAT_P", [V_BAT_P_GATE, pad_xy("R3", 1)], 0.8, F)
    # BAT_P: bottom lobe -> top area at the charger's BAT pins (charge current up to 1 A)
    for xy in V_BAT_P_UP:
        ctx.via("BAT_P", xy)
    # VBAT_SW: top area <-> bottom area (beside J2's pins 1-2, which join them too)
    for xy in V_VBAT_SW:
        ctx.via("VBAT_SW", xy)
    # Q2's sources (top) to ground: four vias to In1 and the pours
    for k in (1, 2, 3):
        s = pad_xy("Q2", k)
        ctx.track("GND", [s, (V_Q2_GND[0][0], s[1])], 0.4, F)
    for xy in V_Q2_GND:
        ctx.via("GND", xy)
    ctx.track("GND", [V_Q2_GND[0], V_Q2_GND[-1]], 0.6, F)
    # BAT_RAW_P to R1 (Q2's gate feed) on the top, from J1 pin 1's top pad
    r1 = pad_xy("R1", 1)
    ctx.track("BAT_RAW_P", [r1, (r1[0], 13.6)], 0.8, F)
    # buck-boost U3 (bottom): switch nodes to the inductor, VOUT to the output capacitors, VIN to C9
    l2, l1 = pad_xy("U3", 2), pad_xy("U3", 4)
    p2, p1 = pad_xy("L1", 2), pad_xy("L1", 1)
    ctx.track("BB_L2", [l2, (l2[0] + 0.9, l2[1])], 0.3, B)
    ctx.track("BB_L2", [(l2[0] + 0.9, l2[1]), (p2[0] - 1.4, p2[1])], 0.8, B)
    ctx.track("BB_L1", [l1, (l1[0] + 0.9, l1[1])], 0.3, B)
    ctx.track("BB_L1", [(l1[0] + 0.9, l1[1]), (p1[0] - 1.4, p1[1])], 0.8, B)
    vo, c11, c12 = pad_xy("U3", 1), pad_xy("C11", 1), pad_xy("C12", 1)
    ctx.track("+3V3", [vo, (vo[0] + 0.25, vo[1] + 0.25), (vo[0] + 0.25, c11[1])], 0.3, B)
    ctx.track("+3V3", [c11, c12], 0.6, B)
    vi, c9 = pad_xy("U3", 5), pad_xy("C9", 1)
    ctx.track("VSYS", [vi, (vi[0], c9[1])], 0.4, B)
    # exposed pads: their ground pins joined to the pad (0.3 mm, the Power-class minimum). Corner pins (U2.8,
    # U4.18, U4.24) would come within 0.15 mm of the next side's pin: they get their own via outward instead.
    for ref, pins, layer in (("U3", (3, 9), B), ("U2", (15,), F), ("U4", (9,), F)):
        ep = pad_xy(ref, 11 if ref == "U3" else (17 if ref == "U2" else 25))
        for pin in pins:
            a = pad_xy(ref, pin)
            dx, dy = ep[0] - a[0], ep[1] - a[1]
            if abs(dx) > abs(dy):
                ctx.track("GND", [a, (a[0] + math.copysign(0.75, dx), a[1])], 0.3, layer)
            else:
                ctx.track("GND", [a, (a[0], a[1] + math.copysign(0.75, dy))], 0.3, layer)
    for ref, pin, end, via in (("U2", 8, (22.6, 12.45), (21.95, 12.15)), ("U4", 18, (-24.5, -2.75), (-24.0, -2.75))):
        a = pad_xy(ref, pin)
        ctx.track("GND", [a, end, via], 0.3, F)
        ctx.via("GND", via)
    a = pad_xy("U4", 24)                              # U4's top-left GND pin straight to C23's ground pad
    ctx.track("GND", [a, (a[0], -1.1), (-28.9, -0.2), (-28.95, 0.3)], 0.3, F)

    # ---- breakouts of the fine-pitch chips (rev B2): every signal pin gets a short scripted escape out of the
    #      0.5 mm pin field, mostly to a via, so the autorouter starts from points it can reach on both layers
    def esc(net, pts, via=None, w=0.2):
        ctx.track(net, pts, w, F)
        if via:
            ctx.via(net, via)
    # charger U2 (top): left side to three vias, CE up and left to R17, TS to a via, VSYS into C7, CHG_N and
    # ILIM down the sides of C7
    esc("ILIM_HI", [pad_xy("U2", 5), (21.5, 13.95), (21.2, 14.35)], (21.2, 14.35))
    esc("CHG_EN1", [pad_xy("U2", 6), (20.35, 13.45)], (20.35, 13.45))
    esc("PGOOD_N", [pad_xy("U2", 7), (21.6, 12.95), (21.2, 12.55)], (21.2, 12.55))
    r17 = pad_xy("R17", 1)
    esc("CHG_CE", [pad_xy("U2", 4), (23.85, 15.15), (r17[0], 15.15), (r17[0], r17[1] - 0.25)])
    esc("TS_NTC", [pad_xy("U2", 1), (25.35, 14.9), (26.0, 14.9)], (26.0, 14.9))
    c7 = pad_xy("C7", 1)
    for pin in (10, 11):
        q = pad_xy("U2", pin)
        esc("VSYS", [q, (q[0], c7[1] + 0.2)], w=0.3)
    esc("CHG_N", [pad_xy("U2", 9), (23.85, 11.25), (23.35, 10.75), (23.35, 9.6)])
    r15 = pad_xy("R15", 1)
    esc("ILIM_R", [pad_xy("U2", 12), (25.35, 11.25), (25.85, 10.75), (25.85, r15[1] + 0.1), (r15[0] - 0.2, r15[1] + 0.1)])
    # LED driver U4 (top): left pins fan out to six vias at x -31.5, bottom pins to five vias at y -8.6,
    # ILIM_HI (right) to a via; RSTN straight up to R46
    for k in range(1, 7):
        q = pad_xy("U4", k)
        v = (-31.5, -1.0 - 1.2 * (k - 1))
        esc(bb.fps["U4"].FindPadByNumber(str(k)).GetNetname().lstrip("/"), [q, (-29.6, q[1]), v], v)
    for pin, vx in ((7, -29.6), (8, -28.4), (10, -27.2), (11, -26.0), (12, -24.8)):
        q = pad_xy("U4", pin)
        v = (vx, -8.6)
        esc(bb.fps["U4"].FindPadByNumber(str(pin)).GetNetname().lstrip("/"), [q, (q[0], -6.6), v], v)
    esc("ILIM_HI", [pad_xy("U4", 15), (-23.7, -4.25)], (-23.7, -4.25))
    esc("AW_RST_N", [pad_xy("U4", 23), (-27.75, pad_xy("R46", 2)[1] - 0.2)])
    e = cad(bb.fps["U2"].GetPosition())             # the charger's exposed pad: 4 vias to the ground plane
    for dx in (-0.425, 0.425):
        for dy in (-0.425, 0.425):
            ctx.via("GND", (e[0] + dx, e[1] + dy))
    # VBUS (USB supply, up to 1.3 A; 0.4-0.5 mm on 1 oz outer copper carries it at about 10 K rise).
    # It must go round the left end of J2's pin row (a wall on every layer), so it is drawn here:
    #   right contact pair -> bottom track -> D20 (TVS); join via + top track over SW3 to the left pair;
    #   left contact pair -> bottom track past U5 -> round H2's keep-out -> down x -15.9 -> along y 11.9
    #   (just above the pack strip) -> via at (28.9, 11.6) -> top -> C6 and the charger's IN pin.
    vl, vr = pad_xy("J4", "A4"), pad_xy("J4", "A9")
    d20 = pad_xy("D20", 1)
    YV = 32.2
    ctx.track("VBUS", [vr, (vr[0], YV), (d20[0] - 0.4, YV), (d20[0], d20[1] + 0.5)], 0.4, B)
    ctx.track("VBUS", [vl, (vl[0], YV), (-10.0, YV)], 0.4, B)
    V_VBUS_IN = (26.95, 12.0)                     # beside the charger's IN pin (13); C6 just below it
    YH = 10.85                                    # the long run, inside the pack strip (flat copper only)
    ctx.track("VBUS", [(-10.0, YV), (-12.0, YV), (-15.9, 28.3), (-15.9, YH), (V_VBUS_IN[0], YH), V_VBUS_IN], 0.5, B)
    for xy in ((-4.3, YV), (4.3, YV), V_VBUS_IN):
        ctx.via("VBUS", xy)
    ctx.track("VBUS", [(-4.3, YV), (-3.5, 32.75), (3.5, 32.75), (4.3, YV)], 0.4, F)
    c6 = pad_xy("C6", 1)
    ctx.track("VBUS", [V_VBUS_IN, (c6[0] - 0.2, c6[1] + 0.25)], 0.4, F)
    u13 = pad_xy("U2", 13)
    ctx.track("VBUS", [(u13[0] + 0.25, u13[1]), (26.7, u13[1]), V_VBUS_IN], 0.3, F)
    # charger: TMR (pin 14) and ISET (pin 16) straight to their resistors on the right
    p14, r16 = pad_xy("U2", 14), pad_xy("R16", 1)
    ctx.track("TMR_R", [(p14[0] + 0.25, p14[1]), (r16[0], p14[1])], 0.25, F)
    p16, r12 = pad_xy("U2", 16), pad_xy("R12", 1)
    ctx.track("ISET_R", [(p16[0] + 0.25, p16[1]), (26.8, p16[1]), (26.8, r12[1] - 0.2), (r12[0], r12[1] - 0.2)], 0.25, F)
    # LED driver U4: VDD (21) to a plane via and to C24; SDA (20) and SCL (19) escape up to vias
    p21, c24 = pad_xy("U4", 21), pad_xy("C24", 1)
    ctx.track("+3V3", [(p21[0], p21[1] + 0.3), (p21[0], -1.2), (-27.1, -0.6), (c24[0] - 0.1, c24[1] - 0.3)], 0.3, F)
    p20, p19 = pad_xy("U4", 20), pad_xy("U4", 19)
    ctx.track("SDA", [(p20[0], p20[1] + 0.3), (-26.2, -0.55)], 0.2, F)
    ctx.via("SDA", (-26.2, -0.55))
    ctx.track("SCL", [(p19[0], p19[1] + 0.3), (p19[0], -1.2), (-25.2, -0.65)], 0.2, F)
    ctx.via("SCL", (-25.2, -0.65))
    r10 = pad_xy("R10", 1)
    ctx.track("VBUS", [r10, (r10[0], YH)], 0.4, B)
    tp6 = pad_xy("TP6", 1)                            # VBUS test pad, straight above the long run
    ctx.track("VBUS", [tp6, (tp6[0], YH)], 0.4, F)
    ctx.via("VBUS", (tp6[0], YH))
    # TPS63001: EN (6) and PS/SYNC (7) are tied to VIN; join the two neighbouring pads, then to VSYS at R22
    # (the VINA filter resistor's input) and on to C9 (VIN, pin 5's capacitor) under the package
    u6, u7, r22, c9 = pad_xy("U3", 6), pad_xy("U3", 7), pad_xy("R22", 1), pad_xy("C9", 1)
    ctx.track("VSYS", [u6, u7], 0.3, B)
    ctx.track("VSYS", [u6, (18.35, u6[1]), (r22[0] + 0.2, r22[1] + 0.25), r22], 0.3, B)
    ctx.track("VSYS", [r22, (r22[0], -21.55), (c9[0], -21.55), (c9[0], c9[1] - 0.5)], 0.3, B)
    # Q2's gate: boxed in by its own ground vias and the BAT_P area, so it gets a scripted way out to R2
    q24, r21 = pad_xy("Q2", 4), pad_xy("R2", 1)
    ctx.track("Q2_GATE", [q24, (24.15, 18.4), (r21[0] + 0.25, 18.4)], 0.2, F)
    # C1 (BAT_P bulk capacitor) sits inside the BAT_P area: its ground pad gets its own via (the area fills round it)
    ctx.track("GND", [pad_xy("C1", 2), (22.35, 27.0)], 0.4, B)
    ctx.via("GND", (22.35, 27.0))
    # TP3 (BAT_P) beside the battery path, from the BAT_P via that feeds R3 and R5
    ctx.track("BAT_P", [V_BAT_P_GATE, pad_xy("TP3", 1)], 0.8, F)
    for d in ((-0.7, -0.7), (0.7, -0.7), (-0.7, 0.7), (0.7, 0.7)):       # U4's exposed pad: 4 vias
        e = pad_xy("U4", 25)
        ctx.via("GND", (e[0] + d[0], e[1] + d[1]))
    bb.save()

    # ---- 4. fan-out: a via beside each GND / +3V3 SMD pad, and beside each LED's anode
    skip = {("U2", "8"), ("U2", "15"), ("U2", "17"), ("U3", "3"), ("U3", "9"), ("U3", "11"), ("U3", "1"),
            ("U4", "9"), ("U4", "18"), ("U4", "21"), ("U4", "24"), ("U4", "25"), ("U1", "19"), ("Q2", "1"), ("Q2", "2"),
            ("Q2", "3"), ("C11", "1"), ("C1", "2"), ("J4", "A1"), ("J4", "B12"), ("J4", "A12"), ("J4", "B1")}
    reserved = [Polygon(p).buffer(0.35) for _, _, p in POWER_ZONES]
    for ref in ("U2", "U3", "U4"):                    # escape bands: 1.4 mm in front of every pin row
        fp = bb.fps[ref]
        lay = F if fp.GetLayer() == F else B
        shapes = [pad_shape(ctx, q, lay) for q in fp.Pads() if q.GetNumber() and q.IsOnLayer(lay)]
        x0, y0, x1, y1 = unary_union([s for s in shapes if s is not None]).bounds
        reserved.append(box(x0 - 1.4, y0 - 1.4, x1 + 1.4, y1 + 1.4).difference(box(x0 + 0.3, y0 + 0.3, x1 - 0.3, y1 - 0.3)))
    placed = []
    for net in PLANE_NETS:
        obs = obstacles(ctx, net)
        for fp in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
            ref = fp.GetReference()
            if ref.startswith("H"):
                continue
            for p in fp.Pads():
                if p.GetNetname().lstrip("/") != net or p.HasHole() or p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD:
                    continue
                if (ref, p.GetNumber()) in skip or not p.GetNumber():
                    continue
                if ref.startswith("D") and ref != "D20":
                    continue                                             # LED anodes: below
                layer = F if fp.GetLayer() == F else B
                c = cad(p.GetPosition())
                shp = pad_shape(ctx, p, layer)
                own = unary_union([pad_shape(ctx, q, layer) for q in fp.Pads()
                                   if q.IsOnLayer(layer) and pad_shape(ctx, q, layer) is not None]
                                  ).convex_hull.buffer(0.3)
                minx, miny, maxx, maxy = shp.bounds
                cands = []
                for dist in (0.55, 0.75, 1.0, 1.3, 1.7):
                    cands += [(maxx + dist, c[1]), (minx - dist, c[1]), (c[0], maxy + dist), (c[0], miny - dist),
                              (maxx + dist * 0.7, maxy + dist * 0.7), (minx - dist * 0.7, maxy + dist * 0.7),
                              (maxx + dist * 0.7, miny - dist * 0.7), (minx - dist * 0.7, miny - dist * 0.7)]
                done = False
                for xy in cands:
                    if own.contains(Point(xy)):
                        continue
                    stub = LineString([c, xy]).buffer(0.15 + 0.21).difference(shp.buffer(0.05))
                    if stub.intersects(obs[0][layer]):
                        continue
                    if via_ok(xy, obs, ref, keep_shapes + reserved + [Point(q).buffer(0.65) for q in placed]):
                        ctx.via(net, xy)
                        ctx.track(net, [c, xy], 0.3, layer)
                        placed.append(xy)
                        log.append(f"{ref}.{p.GetNumber()} ({net}) -> via at ({xy[0]:.2f}, {xy[1]:.2f})")
                        done = True
                        obs = obstacles(ctx, net)
                        break
                if not done:
                    log.append(f"{ref}.{p.GetNumber()} ({net}) -> NO VIA")
    open(os.path.join(here, "reports", "fanout.txt"), "w").write("\n".join(log) + "\n")
    nv = sum("via at" in x for x in log)
    print(f"fan-out: {nv} vias, {sum('NO VIA' in x for x in log)} pads without one")
    if any("NO VIA" in x for x in log):
        print("\n".join(x for x in log if "NO VIA" in x))
    bb.save()
    if os.environ.get("PANHALO_E1_STAGE") == "fanout":
        print("stopped after the fan-out (PANHALO_E1_STAGE=fanout)")
        return

    # ---- 5. Freerouting for everything else
    route_dir = os.path.join(here, "route")
    os.makedirs(route_dir, exist_ok=True)
    dsn, ses = os.path.join(route_dir, "board.dsn"), os.path.join(route_dir, "board.ses")
    if os.path.exists(ses):
        os.remove(ses)
    if not pcbnew.ExportSpecctraDSN(b, dsn):
        raise RuntimeError("DSN export failed")
    edit_dsn(dsn, [ctx.netmap.get(n, n) for n in EXCLUDE])
    env = {k: v for k, v in os.environ.items() if k.lower() != "https_proxy"}
    passes = os.environ.get("PANHALO_E1_PASSES", "40")
    cmd = FREEROUTING + ["-de", dsn, "-do", ses, "-mp", passes, "-mt", "2"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=5400)
    open(os.path.join(here, "reports", "freerouting.log"), "w").write(" ".join(cmd) + "\n\n" + r.stdout + r.stderr)
    if r.returncode != 0 or not os.path.exists(ses):
        raise RuntimeError("Freerouting failed:\n" + (r.stdout + r.stderr)[-3000:])
    if not pcbnew.ImportSpecctraSES(b, ses):
        raise RuntimeError("session import failed")
    bb.save()

    # ---- 6. remove the temporary keep-outs; pour planes, power areas and ground
    for z in list(b.Zones()):
        if z.GetIsRuleArea() and z.GetZoneName().startswith("TEMP_"):
            b.Delete(z)
    for n, l, p in POWER_ZONES:
        ctx.zone(n, l, p, priority=2)
    edge = outline_pts(0.3)
    ctx.zone("GND", I1, edge, priority=0, conn="tht", spoke=0.5, gap=0.3, clearance=0.3)
    z3 = ctx.zone("+3V3", I2, edge, priority=0, conn="tht", spoke=0.5, gap=0.3, clearance=0.3)
    z3.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)   # filler: pieces that reach no +3V3 copper go
    ctx.zone("GND", F, edge, priority=0, conn="tht", spoke=0.45, gap=0.3, clearance=0.25)
    ctx.zone("GND", B, edge, priority=0, conn="tht", spoke=0.45, gap=0.3, clearance=0.25)
    # connections Freerouting left: grid router with rip-up (maze.py)
    import maze
    mlog = []
    widths = {"VBUS": 0.4, "VSYS": 0.3, "BAT_P": 0.8, "BAT_RAW_P": 0.8, "BAT_RAW_N": 0.8, "VBAT_SW": 0.8,
              "+3V3_SW": 0.3, "+3V3": 0.3}
    left = maze.route_leftovers(b, page, cad, outline_pts(0.0), list(PLANE_NETS), widths, mlog)
    left += maze.anchor_plane_pads(b, page, cad, outline_pts(0.0), list(PLANE_NETS), {"GND": 0.3}, mlog)
    maze.cleanup_dangling(b, cad, list(PLANE_NETS), mlog)
    print(mlog[-1])
    for rnd in range(5):                        # DRC-driven repair: rip up autorouted copper in violation, reroute
        bb.save()
        bad = drc_offenders(bb.pcb_path, here)
        killed = 0
        for tr in list(b.GetTracks()):
            if not tr.IsLocked() and tr.m_Uuid.AsString() in bad:
                b.Delete(tr)
                killed += 1
        mlog.append(f"repair {rnd + 1}: {len(bad)} items in DRC errors, {killed} autorouted pieces ripped up")
        print(mlog[-1], flush=True)
        if not killed:
            break
        maze.cleanup_dangling(b, cad, list(PLANE_NETS), mlog)
        left = maze.route_leftovers(b, page, cad, outline_pts(0.0), list(PLANE_NETS), widths, mlog)
        left += maze.anchor_plane_pads(b, page, cad, outline_pts(0.0), list(PLANE_NETS), {"GND": 0.3}, mlog)
        maze.cleanup_dangling(b, cad, list(PLANE_NETS), mlog)
    open(os.path.join(here, "reports", "maze.txt"), "w").write("\n".join(mlog) + f"\nnets still in pieces: {left}\n")
    open(os.path.join(here, "reports", "maze.txt"), "w").write("\n".join(mlog) + f"\nnets still in pieces: {left}\n")
    print(f"grid router: {len(mlog)} actions; nets still in pieces: {left}")
    bb.save()
    # through-hole pads of the battery path: thermal spokes 0.8 mm wide (hand soldering at JLC, 3 A)
    for ref, pins in (("J1", ("1", "2")), ("J2", ("1", "2", "3", "4"))):
        for p in bb.fps[ref].Pads():
            if p.GetNumber() in pins:
                p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_THERMAL)
                p.SetLocalThermalSpokeWidthOverride(MM(0.8))
                p.SetThermalGap(MM(0.4))
    for p in bb.fps["J3"].Pads():                     # the probe header's ground pin: solid (inner wires pass close)
        if p.GetNumber() == "2":
            p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    bb.fill_zones()
    b = bb.board
    ctx.b = b

    # ---- 7. ground stitching vias where both outer ground pours are present
    filled = {}
    for z in b.Zones():
        if z.GetNetname().lstrip("/") == "GND" and not z.GetIsRuleArea() and z.GetLayer() in (F, B):
            l = z.GetLayer()
            sh = z.GetFilledPolysList(l)
            polys = []
            for i in range(sh.OutlineCount()):
                ol = sh.Outline(i)
                pts = [cad(ol.CPoint(k)) for k in range(ol.PointCount())]
                if len(pts) >= 3:
                    pg = Polygon(pts)
                    for h in range(sh.HoleCount(i)):
                        hl = sh.Hole(i, h)
                        hp = [cad(hl.CPoint(k)) for k in range(hl.PointCount())]
                        if len(hp) >= 3:
                            pg = pg.difference(Polygon(hp))
                    polys.append(pg)
            filled[l] = unary_union(polys)
    both = filled[F].buffer(-0.45).intersection(filled[B].buffer(-0.45))
    obs = obstacles(ctx, "GND")
    inner = unary_union([LineString([cad(tr.GetStart()), cad(tr.GetEnd())]).buffer(pcbnew.ToMM(tr.GetWidth()) / 2)
                         for tr in b.GetTracks() if tr.GetClass() != "PCB_VIA" and tr.GetLayer() in (I1, I2)
                         and tr.GetNetname().lstrip("/") != "GND"] or [Point(1e3, 1e3).buffer(0.01)])
    both = both.difference(inner.buffer(0.3 + 0.21))
    done = []
    y = -40.0
    while y <= 40.0:
        x = -40.0
        while x <= 40.0:
            if both.contains(Point(x, y)) and via_ok((x, y), obs, "", keep_shapes + [Point(q).buffer(2.8) for q in done]):
                ctx.via("GND", (x, y))
                done.append((x, y))
            x += 3.2
        y += 3.2
    print("stitching vias:", len(done))
    bb.fill_zones()
    b = bb.board
    bb.save()
    b.BuildConnectivity()
    print("unconnected after pours:", b.GetConnectivity().GetUnconnectedCount(False))
    polish(bb.pcb_path, here, page, cad)


def polish(pcb_path, here, page, cad, rounds=4):
    """After the pours: KiCad's DRC (errors) on the finished board. Autorouted copper in a copper error is ripped
    up and routed again; signal vias and tracks that end in the air (escapes the routers did not use) are
    removed; the zones are filled again; until DRC has no copper error or the rounds are used up."""
    import json
    import maze
    log = []
    widths = {"VBUS": 0.4, "VSYS": 0.3, "+3V3_SW": 0.3, "+3V3": 0.3}
    for rnd in range(rounds):
        out = os.path.join(here, "reports", "drc_polish.json")
        subprocess.run(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-error", "-o", out, pcb_path],
                       capture_output=True, text=True, timeout=900)
        d = json.load(open(out))
        rip, dangle = set(), set()
        for v in d.get("violations", []):
            for it in v["items"]:
                m = re.search(r"\[([^\]]*)\]", it.get("description", ""))
                net = m.group(1).lstrip("/") if m else ""
                if v["type"] in ("via_dangling", "track_dangling") and net not in ZONE_NETS:
                    dangle.add(it["uuid"])
                elif v["type"] in REPAIR_TYPES and v["type"] != "track_dangling":
                    rip.add(it["uuid"])
        b = pcbnew.LoadBoard(pcb_path)
        n_rip = n_dangle = 0
        for tr in list(b.GetTracks()):
            u = tr.m_Uuid.AsString()
            if u in rip and not tr.IsLocked():
                b.Delete(tr)
                n_rip += 1
            elif u in dangle:
                b.Delete(tr)
                n_dangle += 1
        log.append(f"polish {rnd + 1}: {len(rip)} items in copper errors ({n_rip} ripped), {n_dangle} dangling pieces removed")
        print(log[-1], flush=True)
        if not (n_rip or n_dangle):
            break
        maze.cleanup_dangling(b, cad, list(PLANE_NETS), log)
        left = maze.route_leftovers(b, page, cad, outline_pts(0.0), list(PLANE_NETS), widths, log)
        maze.anchor_plane_pads(b, page, cad, outline_pts(0.0), list(PLANE_NETS), {"GND": 0.3}, log)
        maze.cleanup_dangling(b, cad, list(PLANE_NETS), log)
        filler = pcbnew.ZONE_FILLER(b)
        filler.Fill(b.Zones())
        pcbnew.SaveBoard(pcb_path, b)
        if left:
            log.append(f"polish: nets still in pieces {left}")
    open(os.path.join(here, "reports", "polish.txt"), "w").write("\n".join(log) + "\n")


REPAIR_TYPES = {"clearance", "shorting_items", "tracks_crossing", "hole_to_hole", "hole_clearance", "track_width",
                "copper_edge_clearance", "items_not_allowed", "via_diameter", "annular_width", "drill_out_of_range",
                "track_dangling"}
ZONE_NETS = {"GND", "BAT_P", "BAT_RAW_P", "BAT_RAW_N", "VBAT_SW"}   # dangling before the fill is normal for these


def drc_offenders(pcb_path, here):
    out = os.path.join(here, "reports", "drc_repair.json")
    subprocess.run(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-error", "-o", out, pcb_path],
                   capture_output=True, text=True, timeout=900)
    import json
    d = json.load(open(out))
    bad = set()
    for v in d.get("violations", []):
        if v["type"] in REPAIR_TYPES and "TEMP_" not in v.get("description", ""):
            for it in v["items"]:
                m = re.search(r"\[([^\]]*)\]", it.get("description", ""))
                if v["type"] == "track_dangling" and m and m.group(1).lstrip("/") in ZONE_NETS:
                    continue
                bad.add(it.get("uuid"))
    return bad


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
    """Take the given nets out of Freerouting's job: remove their (net ...) blocks, their names from the
    (class ...) lists, their (plane ...) shapes and their (wire ...)/(via ...) wiring."""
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
    # KiCad writes through-hole padstacks with shapes on F.Cu and B.Cu only; the pads' copper is on every layer,
    # so Freerouting would run inner wires through them: copy each padstack's F.Cu shape to In1.Cu and In2.Cu
    def _inner_shapes(txt):
        out, i = [], 0
        while True:
            j = txt.find("(padstack ", i)
            if j < 0:
                out.append(txt[i:])
                break
            k = _block_end(txt, j)
            block = txt[j:k]
            shapes, q = [], 0
            while True:
                a = block.find("(shape", q)
                if a < 0:
                    break
                z = _block_end(block, a)
                shapes.append(block[a:z])
                q = z
            if any(" F.Cu " in s for s in shapes) and any(" B.Cu " in s for s in shapes) and \
                    not any("In1.Cu" in s for s in shapes):
                fs = [s for s in shapes if " F.Cu " in s]
                extra = "".join("\n      " + s.replace(" F.Cu ", f" {lay} ") for s in fs for lay in ("In1.Cu", "In2.Cu"))
                last = block.rfind(shapes[-1]) + len(shapes[-1])
                block = block[:last] + extra + block[last:]
            out.append(txt[i:j] + block)
            i = k
        return "".join(out)
    t = _inner_shapes(t)
    # In1 is the ground plane. Freerouting may run wires on it (a keep-out over the whole layer also stops it
    # placing any via), except over the regions where the plane must stay whole (IN1_SOLID)
    k = t.index("    (keepout")
    plane_keep = ""
    for x0, y0, x1, y1 in IN1_SOLID:
        X0, X1 = int(round((150 + x0) * 1000)), int(round((150 + x1) * 1000))
        Y0, Y1 = int(round(-(150 - y0) * 1000)), int(round(-(150 - y1) * 1000))
        plane_keep += f'    (wire_keepout "" (polygon In1.Cu 0  {X0} {Y0}  {X1} {Y0}  {X1} {Y1}  {X0} {Y1}  {X0} {Y0}))\n'
    t = t[:k] + plane_keep + t[k:]
    open(path, "w").write(t)
    left = [n for n in names for f in _q(n) if re.search(r"\(net " + re.escape(f) + r"\s*\n", t)]
    if left:
        raise RuntimeError(f"nets still in the DSN network: {left}")
