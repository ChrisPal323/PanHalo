"""M-E01 r2 copper (called by build_board.py route; KiCad chroot). Board frame as placement.py.

Layers: F.Cu parts, signals, the VBAT copper and a ground fill; In1.Cu solid ground plane (Freerouting sees it as
the ground plane and only drops vias to it); In2.Cu signals and a +3V3 fill; B.Cu underside parts, the VBATN copper,
signals and a ground fill.
Order:
 1. rule areas: the module's antenna area (all layers) and its keep-out extension (inner layers and B.Cu); the four
    M2 holes (no copper within r 1.9);
 2. power copper drawn by script and locked (DESIGN.md "Layout" gives each width against its current):
      VBAT    F.Cu 3.2 mm band across y 14.2 and down x 19.6 to F1; tabs to F2, F1 and Q1's source pins
      VBAT2   J2 pole 1 (B) -> 2 vias -> F2 pin 1;  VBAT1  J1 pin 1 (B) -> 2 vias -> F1 pin 1
      VBATN   B.Cu 4.0 mm from J2 pole 2 through the wire gap and across the pack zone to J1 pin 2, under Q2's
              drain (5 vias)
      VBAT_SW Q1 drain (F) -> 4 vias -> B.Cu 1.5 mm round J3's ground pad to both pole-1 pads of J3
      GND     vias at Q2's source, J3 pole 2, J2/J3/J1 mounting tabs left unconnected (no net)
 3. Freerouting for every other connection (GND as the In1 plane);
 4. necks widened, ground and +3V3 fills, VBAT and VBATN fills over their tracks, stitching vias, fill.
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
CX, CY = 50.0, 50.0
_KEEP = []
EDGE_MARGIN_UM = 120
GND_CLASS = "kGnd"


def P(x, y):
    return pcbnew.VECTOR2I(MM(CX + x), MM(CY - y))


def BF(p):
    return pcbnew.ToMM(p.x) - CX, CY - pcbnew.ToMM(p.y)


class Ctx:
    def __init__(self, bb):
        self.bb, self.b = bb, bb.board

    def net(self, name):
        n = self.b.FindNet(name)
        if n is None or n.GetNetCode() <= 0:
            n = self.b.FindNet("/" + name)
        assert n is not None and n.GetNetCode() > 0, name
        return n

    def track(self, name, pts, w, layer=F, lock=True):
        for a, c in zip(pts[:-1], pts[1:]):
            t = pcbnew.PCB_TRACK(self.b)
            t.SetStart(P(*a)); t.SetEnd(P(*c)); t.SetWidth(MM(w)); t.SetLayer(layer)
            t.SetNet(self.net(name)); t.SetLocked(lock)
            self.b.Add(t)

    def via(self, name, xy, d=0.6, drill=0.3, lock=True):
        v = pcbnew.PCB_VIA(self.b)
        v.SetPosition(P(*xy)); v.SetWidth(MM(d)); v.SetDrill(MM(drill))
        v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(F, B)
        v.SetNet(self.net(name)); v.SetLocked(lock)
        self.b.Add(v)
        return v

    def _outline(self, z, pts):
        ol = z.Outline()
        ol.NewOutline()
        for (x, y) in pts:
            p = P(x, y)
            ol.Append(p.x, p.y)

    def zone(self, name, layer, pts, priority=1, clearance=0.3, minw=0.25, conn="full"):
        z = pcbnew.ZONE(self.b)
        z.SetLayer(layer); z.SetNet(self.net(name)); z.SetLocalClearance(MM(clearance)); z.SetMinThickness(MM(minw))
        z.SetPadConnection({"full": pcbnew.ZONE_CONNECTION_FULL, "thermal": pcbnew.ZONE_CONNECTION_THERMAL}[conn])
        z.SetThermalReliefGap(MM(0.3)); z.SetThermalReliefSpokeWidth(MM(0.35))
        z.SetAssignedPriority(priority)
        z.SetZoneName(f"{name}_{self.b.GetLayerName(layer)}")
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        self._outline(z, pts)
        self.b.Add(z)
        return z

    def keepout(self, layers, pts, name, tracks=True, vias=True, pour=True):
        z = pcbnew.ZONE(self.b)
        z.SetIsRuleArea(True)
        z.SetDoNotAllowTracks(tracks); z.SetDoNotAllowVias(vias)
        (z.SetDoNotAllowZoneFills if hasattr(z, "SetDoNotAllowZoneFills") else z.SetDoNotAllowCopperPour)(pour)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        ls = pcbnew.LSET()
        for l in layers:
            ls.AddLayer(l)
        z.SetLayerSet(ls)
        z.SetZoneName(name)
        self._outline(z, pts)
        self.b.Add(z)
        return z

    def pad(self, ref, num):
        fp = self.b.FindFootprintByReference(ref)
        return [p for p in fp.Pads() if p.GetNumber() == num]

    def pxy(self, ref, num):
        return BF(self.pad(ref, num)[0].GetPosition())


def circle(cx, cy, r, n=36):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def board_poly(inset=0.0):
    return circle(0, 0, 37.3 - inset, 180)


# ------------------------------------------------------------------ 1. rule areas
def rule_areas(c):
    ant = [(-10.9, -21.9), (-5.5, -21.9), (-5.5, -35.1), (-10.9, -35.1)]
    c.keepout([F, I1, I2, B], ant, "ANTENNA_AREA")
    ext = [(-14.3, -21.9), (-10.9, -21.9), (-10.9, -35.1), (-5.5, -35.1), (-5.5, -38), (-14.3, -38)]
    c.keepout([I1, I2, B], ext, "ANTENNA_KEEPOUT_EXT")
    c.keepout([F], ext, "ANTENNA_KEEPOUT_EXT_TOP_POUR", tracks=False, vias=True, pour=True)   # D14 and its tracks only
    for (hx, hy) in ((24.7, 24.7), (-24.7, 24.7), (-24.7, -24.7), (24.7, -24.7)):
        c.keepout([F, I1, I2, B], circle(hx, hy, 1.9, 24), f"HOLE_{hx:+.0f}_{hy:+.0f}")


# ------------------------------------------------------------------ 2. power copper
def chain(c, net, pts, w, layer):
    """Track through the points, each a node (Freerouting counts joins only at track ends or inside pads)."""
    c.track(net, pts, w, layer)


def power_copper(c):
    log = []
    f2, f1 = c.pxy("F2", "2"), c.pxy("F1", "2")
    q1s = c.pxy("Q1", "2")
    # VBAT on F.Cu: backbone split at every branch point
    chain(c, "VBAT", [(f2[0], 14.2), (17.0, 14.2)], 3.2, F)
    chain(c, "VBAT", [(17.0, 14.2), (17.0, -16.6)], 3.2, F)
    chain(c, "VBAT", [(f2[0], 14.2), f2], 1.6, F)
    chain(c, "VBAT", [(17.0, -16.6), (f1[0], -16.6), f1], 1.6, F)
    chain(c, "VBAT", [(17.0, 14.2), (17.27, 15.2)], 1.55, F)
    for k in ("1", "2", "3"):                                              # one end inside each source pin
        px, py = c.pxy("Q1", k)
        chain(c, "VBAT", [(17.27, 15.2), (px, py - 0.12)], 0.5, F)
    log.append(f"VBAT F.Cu 3.2 mm: (-17.2, 14.2) -> (17.0, 14.2) -> (17.0, -16.6); tabs to F2 {f2}, F1 {f1}, Q1 source {q1s}")
    # VBAT2: J2 pole 1 (B) -> 2 vias -> F2 pin 1 (F); both J2 pole-1 tabs joined
    j2a, j2b = (-17.9, 24.15), (-8.65, 24.15)
    n = (-17.9, 21.0)
    vias = [(-18.6, 21.0), (-17.2, 21.0)]
    for v in vias:
        c.via("VBAT2", v)
    chain(c, "VBAT2", [j2a, n], 1.6, B)
    chain(c, "VBAT2", [vias[0], n, vias[1]], 1.0, B)
    chain(c, "VBAT2", [vias[0], n, vias[1]], 1.0, F)
    chain(c, "VBAT2", [n, c.pxy("F2", "1")], 1.2, F)
    chain(c, "VBAT2", [j2a, j2b], 1.5, B)
    # VBAT1: J1 pin 1 (B) -> 2 vias -> F1 pin 1 (F)
    j1p1 = c.pxy("J1", "1")
    n = (j1p1[0], -20.2)
    vias = [(j1p1[0] - 0.6, -20.2), (j1p1[0] + 0.6, -20.2)]
    for v in vias:
        c.via("VBAT1", v)
    chain(c, "VBAT1", [j1p1, n], 1.0, B)
    chain(c, "VBAT1", [vias[0], n, vias[1]], 0.9, B)
    chain(c, "VBAT1", [vias[0], n, vias[1]], 0.9, F)
    chain(c, "VBAT1", [n, c.pxy("F1", "1")], 1.0, F)
    # VBATN on B.Cu: J2 pole 2 -> wire gap -> pack zone -> under Q2's drain -> J1 pin 2
    q2d = c.pxy("Q2", "5")
    j1p2 = c.pxy("J1", "2")
    qx = q2d[0]
    nq = (qx, 4.0)
    chain(c, "VBATN", [(-17.9, 28.15), (-8.65, 28.15)], 1.5, B)
    chain(c, "VBATN", [(-8.65, 28.15), (-3.6, 28.15), (-3.6, 27.2)], 1.5, B)
    chain(c, "VBATN", [(-3.6, 27.2), (-3.6, 21.5)], 3.0, B)
    chain(c, "VBATN", [(-3.6, 21.5), nq], 4.0, B)
    chain(c, "VBATN", [nq, (12.0, -15.6)], 4.0, B)
    chain(c, "VBATN", [(12.0, -15.6), (j1p2[0], -19.0), j1p2], 1.2, B)
    vq = [(qx - 0.8, 4.0), nq, (qx + 0.8, 4.0)]
    for v in vq:
        c.via("VBATN", v)
    chain(c, "VBATN", [vq[0], nq], 0.8, F)
    chain(c, "VBATN", [nq, vq[2]], 0.8, F)
    chain(c, "VBATN", [vq[0], nq], 0.8, B)
    chain(c, "VBATN", [nq, vq[2]], 0.8, B)
    chain(c, "VBATN", [q2d, nq], 1.8, F)
    log.append(f"VBATN B.Cu 3.0-4.0 mm: J2 pole 2 -> (-3.6, 21.5) -> {nq} -> (12.0, -15.6) -> J1 pin 2 {j1p2} (1.2 mm); 3 vias at Q2's drain")
    # Q2 source to the ground plane: pins joined, two vias east of the band
    s1, s2, s3 = (c.pxy("Q2", k) for k in ("1", "2", "3"))
    g1, g2 = (s1[0] + 1.0, s1[1]), (s1[0] + 1.8, s1[1])
    chain(c, "GND", [s3, s2, s1, g1, g2], 0.5, F)
    for v in (g1, g2):
        c.via("GND", v)
    # VBAT_SW: Q1 drain (F) -> TP8, C4 and R7; 4 vias -> B.Cu round J3's ground pad to J3 pole 1 (both tabs)
    d = c.pxy("Q1", "5")
    tp8 = c.pxy("TP8", "1")
    vx = [18.4, 19.2, 20.0, 20.8]
    for x in vx:
        c.via("VBAT_SW", (x, 19.85))
    chain(c, "VBAT_SW", [d, (d[0], 19.85), (vx[0], 19.85), (vx[1], 19.85), (vx[2], 19.85), (vx[3], 19.85), tp8], 1.5, F)
    chain(c, "VBAT_SW", [(vx[0], 19.85), (vx[1], 19.85), (vx[2], 19.85), (vx[3], 19.85), (vx[3], 28.15), (17.9, 28.15)], 1.5, B)
    chain(c, "VBAT_SW", [(17.9, 28.15), (8.65, 28.15)], 1.5, B)
    chain(c, "VBAT_SW", [c.pxy("R7", "1"), tp8], 0.8, F)
    c4v = c.pxy("C4", "2")
    chain(c, "VBAT_SW", [c4v, (18.55, c4v[1])], 0.8, F)
    chain(c, "Q1_GATE", [c.pxy("Q1", "4"), c.pxy("C4", "1")], 0.4, F)
    # J3 pole 2 (the fan supply's return): B.Cu 1.5 mm west into the wire gap, three vias
    gv = [(3.3, 23.3), (3.3, 24.15), (3.3, 25.0)]
    chain(c, "GND", [(8.65, 24.15), gv[1]], 1.5, B)
    chain(c, "GND", gv, 0.8, B)
    for v in gv:
        c.via("GND", v)
    # module fan-out (U1 on B): the +x pin row to vias at x 3.8 under the module; the -y row to vias at y -32.4
    for pin in ("12", "13", "16", "18", "19", "20", "21", "22", "23"):
        p = c.pxy("U1", pin)
        net = c.pad("U1", pin)[0].GetNetname()
        chain(c, net, [p, (3.8, p[1])], 0.25, B)
        c.via(net, (3.8, p[1]))
    for pin, vxy in (("26", (2.4, -32.4)), ("27", (1.6, -32.4)), ("30", (0.1, -32.4)), ("31", (-0.7, -32.4))):
        p = c.pxy("U1", pin)
        net = c.pad("U1", pin)[0].GetNetname()
        chain(c, net, [p, vxy], 0.25, B)
        c.via(net, vxy)
    for y in (-25.0, -28.5, -32.0):
        c.via("GND", (-3.5, y))
    log.append("U1 fan-out: 13 vias under the module (x 3.8 and y -32.4), 3 ground vias at x -3.5")
    # LED anodes that cannot have a via (D14 in the antenna keep-out, D16 over the module's pad row): a chord to the
    # neighbouring LED's anode, which has one
    for a, b_ in (("D14", "D13"), ("D16", "D15")):
        chain(c, "+3V3", [c.pxy(a, "2"), c.pxy(b_, "2")], 0.3, F)
    chain(c, "+3V3", [c.pxy("U4", "21"), c.pxy("C24", "1")], 0.3, F)
    log.append("scripted +3V3 links: D14 and D16 anodes to their neighbours' anodes, U4 pin 21 to C24")
    return log


def fanout_planes(c, nets=("GND", "+3V3")):
    """Every pad of the plane nets (GND to In1, +3V3 to In2) gets a via beside it (or inside it when the pad is a
    large thermal pad) and a short stub, unless the pad already touches a via of its net. Candidates are tried
    nearest first; a via keeps 0.15 mm from other nets' copper on both outer layers, 0.85 mm centre to centre from
    other vias (hole to hole 0.55) and stays out of rule areas; its stub keeps 0.15 mm from other copper."""
    b = c.b
    b.BuildConnectivity()
    R_V = 0.3
    cop = {F: [], B: []}           # (net, shape) of all copper on the outer layers
    for fp in b.GetFootprints():
        for p in fp.Pads():
            for L in (F, B):
                if p.IsOnLayer(L):
                    sh = pad_shape(p, L)
                    if sh is not None:
                        cop[L].append((p.GetNetname(), sh))
    vias = []
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            xy = BF(t.GetPosition())
            vias.append(xy)
            for L in (F, B):
                cop[L].append((t.GetNetname(), Point(xy).buffer(pcbnew.ToMM(t.GetWidth(F)) / 2)))
        else:
            L = t.GetLayer()
            if L in (F, B):
                cop[L].append((t.GetNetname(), LineString([BF(t.GetStart()), BF(t.GetEnd())]).buffer(pcbnew.ToMM(t.GetWidth()) / 2)))
    holes = []
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH):
                holes.append((BF(p.GetPosition()), pcbnew.ToMM(max(p.GetDrillSize().x, p.GetDrillSize().y)) / 2))
    pads_same = {}
    for fp in b.GetFootprints():
        for p in fp.Pads():
            for LL in (F, B):
                if p.IsOnLayer(LL):
                    s_ = pad_shape(p, LL)
                    if s_ is not None:
                        pads_same.setdefault((LL, p.GetNetname()), []).append((p.GetNetname(), s_))
                        pads_same.setdefault((F if LL == B else B, p.GetNetname()), []).append((p.GetNetname(), s_)) \
                            if False else None
    keep = []
    for z in b.Zones():
        if z.GetIsRuleArea():
            o = z.Outline().Outline(0)
            keep.append(Polygon([BF(o.CPoint(i)) for i in range(o.PointCount())]))
    for fp in b.GetFootprints():
        for z in fp.Zones():
            o = z.Outline().Outline(0)
            keep.append(Polygon([BF(o.CPoint(i)) for i in range(o.PointCount())]))
    keep = unary_union(keep).buffer(0.35)
    slots = []
    for d in b.GetDrawings():
        if d.GetLayer() == pcbnew.Edge_Cuts and d.GetShape() == pcbnew.SHAPE_T_SEGMENT:
            slots.append(LineString([BF(d.GetStart()), BF(d.GetEnd())]))
    slots = unary_union(slots).buffer(0.6)
    inside = Point(0, 0).buffer(37.3 - 0.75, 180)

    def other(L, net):
        return unary_union([s for n, s in cop[L] if n != net]) if cop[L] else Polygon()

    cache = {}

    def other_c(L, net):
        k = (L, net)
        if k not in cache:
            cache[k] = other(L, net)
        return cache[k]

    log, n_ok, n_fail = [], 0, 0
    for fp in b.GetFootprints():
        for p in fp.Pads():
            net = p.GetNetname()
            if net not in nets or p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD:
                continue
            if fp.GetReference() == "U1" and net == "GND":
                continue                      # the module's ground pads: B.Cu fill and the three vias at x -3.5
            L = F if p.IsOnLayer(F) else B
            sh = pad_shape(p, L)
            if sh is None:
                continue
            if any(sh.buffer(0.05).contains(Point(v)) for v in vias if Point(v).distance(sh) < 0.05) or \
                    any(n == net and Point(v).distance(sh) < 0.05 for v in vias for n in [net]) and False:
                continue
            has = False
            for t in b.GetTracks():
                if t.GetNetname() != net:
                    continue
                if t.GetClass() == "PCB_VIA" and sh.buffer(0.3).contains(Point(BF(t.GetPosition()))):
                    has = True
                    break
                if t.GetClass() == "PCB_TRACK" and t.GetLayer() == L and t.IsLocked() and \
                        (sh.contains(Point(BF(t.GetStart()))) or sh.contains(Point(BF(t.GetEnd())))):
                    has = True          # a scripted link already joins this pad
                    break
            if has:
                continue
            cx, cy = sh.centroid.x, sh.centroid.y
            big = sh.area > 1.8
            cands = [(cx, cy)] if big and sh.buffer(-0.31).contains(Point(cx, cy)) else []
            for d in (0.7, 0.85, 1.0, 1.2, 1.45, 1.75, 2.1):
                for k in range(16):
                    a = 2 * math.pi * k / 16
                    q = Point(cx + (d + max(sh.bounds[2] - sh.bounds[0], sh.bounds[3] - sh.bounds[1]) / 2 * 0.6) * math.cos(a),
                              cy + (d + max(sh.bounds[2] - sh.bounds[0], sh.bounds[3] - sh.bounds[1]) / 2 * 0.6) * math.sin(a))
                    cands.append((q.x, q.y))
            done = False
            for (vx, vy) in cands:
                v = Point(vx, vy)
                if not inside.contains(v) or keep.contains(v) or slots.intersects(v):
                    continue
                if any(math.hypot(vx - a, vy - b_) < 0.85 for a, b_ in vias):
                    continue
                if any(math.hypot(vx - hx, vy - hy) < hr + 0.15 + 0.6 for (hx, hy), hr in holes):
                    continue
                if not (big and sh.buffer(-0.31).contains(v)) and v.buffer(R_V + 0.1).intersects(sh):
                    continue                  # a via either sits well inside a large pad or clear of the pad
                if any(n_ == net and s_.area < 30 and v.buffer(R_V + 0.1).intersects(s_) and not s_.equals(sh)
                       for n_, s_ in pads_same.get((L, net), [])):
                    continue                  # nor touch another pad of its net at a corner (narrow joint)
                disk = v.buffer(R_V + 0.16)
                if disk.intersects(other_c(F, net)) or disk.intersects(other_c(B, net)):
                    continue
                stub = LineString([(cx, cy), (vx, vy)]).buffer(0.15)
                if stub.difference(sh).buffer(0.15).intersects(other_c(L, net)):
                    continue
                if any(stub.distance(Point(hx, hy)) < hr + 0.3 for (hx, hy), hr in holes):
                    continue
                c.via(net, (vx, vy))
                if not sh.contains(v):
                    c.track(net, [(cx, cy), (vx, vy)], 0.3 if not big else 0.4, L)
                vias.append((vx, vy))
                for LL in (F, B):
                    cop[LL].append((net, v.buffer(R_V)))
                cop[L].append((net, LineString([(cx, cy), (vx, vy)]).buffer(0.13)))
                cache.clear()
                n_ok += 1
                done = True
                break
            if not done:                  # fall back: a straight link to the nearest same-net copper on this layer
                same = [(s, n_) for n_, s in cop[L] if n_ == net and s.distance(sh) > 0.01]
                same.sort(key=lambda q: q[0].distance(Point(cx, cy)))
                for s, _ in same[:12]:
                    if s.distance(Point(cx, cy)) > 7.0:
                        break
                    from shapely.ops import nearest_points
                    tgt = nearest_points(s.buffer(-0.05) if s.area > 0.2 else s, Point(cx, cy))[0]
                    link = LineString([(cx, cy), (tgt.x, tgt.y)])
                    if link.buffer(0.15).difference(sh).difference(s).buffer(0.15).intersects(other_c(L, net)):
                        continue
                    if keep.intersects(link) and L == B:
                        continue
                    c.track(net, [(cx, cy), (tgt.x, tgt.y)], 0.3, L)
                    cop[L].append((net, link.buffer(0.15)))
                    cache.clear()
                    done = True
                    n_ok += 1
                    log.append(f"{fp.GetReference()}.{p.GetNumber()} ({net}) linked to nearby {net} copper")
                    break
            if not done:
                n_fail += 1
                log.append(f"no fan-out via for {fp.GetReference()}.{p.GetNumber()} ({net})")
    log.append(f"plane fan-out: {n_ok} vias placed, {n_fail} pads left to the fills")
    return log


def dsn_two_layer(path, plane_nets=("GND",), drop=("In1.Cu",)):
    """Freerouting gets a two-layer job: the inner layers (the GND and +3V3 planes, KiCad zones) leave the DSN, and
    the plane nets keep a single pin each, so their fan-out vias and stubs stay as fixed obstacles with nothing
    left to route. The outline is inset so the router's 0.2 mm gives the 0.3 mm edge rule (TOOLING 12)."""
    t = open(path).read()
    for lay in drop:
        m = re.search(r"\(layer " + re.escape(lay) + r"\s", t)
        if m:
            t = t[:m.start()] + t[_block_end(t, m.start()):]
    for kw in ("(keepout", "(plane"):          # whole blocks on an inner layer (their polygons span many lines)
        i = 0
        while True:
            j = t.find(kw, i)
            if j < 0:
                break
            e = _block_end(t, j)
            if any(d_ in t[j:e] for d_ in drop):
                t = t[:j] + t[e:]
                i = j
            else:
                i = e
    lines = []
    for l in t.split("\n"):
        if any(d_ in l for d_ in drop):
            assert l.count("(") == l.count(")"), l[:80]
            continue
        lines.append(l)
    t = "\n".join(lines)
    for k, lay in enumerate(l_ for l_ in ("F.Cu", "In1.Cu", "In2.Cu", "B.Cu") if l_ not in drop):
        t = re.sub(r"(\(layer " + re.escape(lay) + r"\s*\(type signal\)\s*\(property\s*\(index )\d+(\))", r"\g<1>%d\2" % k, t)
    # route the Power class at 0.3 mm (the class floor): the charger, VSYS and VBAT branches carry 1.3 A at most
    t = re.sub(r"(\(class Power [^\n]*\n\s*\(circuit\s*\(use_via [^)]*\)\s*\)\s*\(rule\s*\(width )500", r"\g<1>300", t)
    for name in plane_nets:
        for form in _q(name):
            m = re.search(r"\(net " + re.escape(form) + r"\s*\n\s*\(pins ([^)]*)\)", t)
            if m:
                first = m.group(1).split()[0]
                t = t[:m.start(1)] + first + t[m.end(1):]
    m = re.search(r"\(boundary\s*\(path pcb 0 ([^)]*)\)\s*\)", t)
    outline = Polygon(_coords(m.group(1)))
    inset = outline.buffer(-EDGE_MARGIN_UM, join_style=2)
    t = t[:m.start()] + "(boundary\n      (path pcb 0  " + _fmt(list(inset.exterior.coords)) + ")\n    )" + t[m.end():]
    for m in list(re.finditer(r'\(keepout "" \(polygon signal 0 ([^)]*)\)\)', t))[::-1]:
        g = Polygon(_coords(m.group(1))).buffer(EDGE_MARGIN_UM, join_style=1)
        t = t[:m.start()] + '(keepout "" (polygon signal 0  ' + _fmt(list(g.exterior.coords)) + "))" + t[m.end():]
    open(path, "w").write(t)


def remove_dangling(b):
    """After the fill: unlocked vias connected on fewer than two layers are removed (KiCad's own test)."""
    b.BuildConnectivity()
    conn = b.GetConnectivity()
    n = 0
    for t in list(b.GetTracks()):
        if t.IsLocked():
            continue
        if conn.TestTrackEndpointDangling(t, False):
            b.Remove(t)
            _KEEP.append(t)
            n += 1
    return n


# ------------------------------------------------------------------ 3. Freerouting
def _coords(text):
    v = [float(x) for x in text.split()]
    return list(zip(v[0::2], v[1::2]))


def _fmt(pts):
    return " ".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def _block_end(text, i):
    depth, k = 0, i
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


def prepare_dsn(path, gnd_names):
    """From the power board's route_power.py (TOOLING 12): ground net in a class of its own and declared as the
    In1 plane; outline inset and cut-outs grown so the router's 0.2 mm gives 0.3 mm to the edge."""
    t = open(path).read()
    for name in gnd_names:
        for form in _q(name):
            for m in list(re.finditer(r"\(plane " + re.escape(form) + r" ", t))[::-1]:
                t = t[:m.start()] + t[_block_end(t, m.start()):]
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
    present = [n for n in gnd_names if re.search(r"\(net " + re.escape(n) + r"\s*\n", t)] or [f'"{n}"' for n in gnd_names]
    j = t.find("(class ")
    t = (t[:j] + f'(class {GND_CLASS} ' + " ".join(present) +
         '\n      (circuit (use_via "Via[0-3]_600:300_um"))\n      (rule (width 300) (clearance 200))\n    )\n    ' + t[j:])
    m = re.search(r"\(boundary\s*\(path pcb 0 ([^)]*)\)\s*\)", t)
    outline = Polygon(_coords(m.group(1)))
    inset = outline.buffer(-EDGE_MARGIN_UM, join_style=2)
    t = t[:m.start()] + "(boundary\n      (path pcb 0  " + _fmt(list(inset.exterior.coords)) + ")\n    )" + t[m.end():]
    for m in list(re.finditer(r'\(keepout "" \(polygon signal 0 ([^)]*)\)\)', t))[::-1]:
        g = Polygon(_coords(m.group(1))).buffer(EDGE_MARGIN_UM, join_style=1)
        t = t[:m.start()] + '(keepout "" (polygon signal 0  ' + _fmt(list(g.exterior.coords)) + "))" + t[m.end():]
    j = t.find('\n    (via "')
    t = t[:j] + f'\n    (plane {gnd_names[0]} (polygon In1.Cu 0  ' + _fmt(list(inset.exterior.coords)) + "))" + t[j:]
    open(path, "w").write(t)


def freeroute(c, work, passes=60):
    os.makedirs(work, exist_ok=True)
    dsn, ses = os.path.join(work, "board.dsn"), os.path.join(work, "board.ses")
    if os.path.exists(ses):
        os.remove(ses)
    if not pcbnew.ExportSpecctraDSN(c.b, dsn):
        raise RuntimeError("DSN export failed")
    dsn_two_layer(dsn)
    env = {k: v for k, v in os.environ.items() if k.lower() != "https_proxy"}
    cmd = FREEROUTING + ["-de", dsn, "-do", ses, "-mp", str(passes), "-mt", "2"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=3000)
    open(os.path.join(work, "freerouting.log"), "w").write(" ".join(cmd) + "\n\n" + r.stdout + r.stderr)
    if r.returncode != 0 or not os.path.exists(ses):
        raise RuntimeError("Freerouting failed: " + (r.stdout + r.stderr)[-2000:])
    if not pcbnew.ImportSpecctraSES(c.b, ses):
        raise RuntimeError("SES import failed")
    through_vias(c.b)


def through_vias(b):
    """KiCad 9.0.8 imports Freerouting's vias of the three-layer DSN as BLIND vias spanning F.Cu-B.Cu (seen: 97 of
    them on run 7). Electrically the same, but a blind type may end up in a separate drill file: make them through."""
    n = 0
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA" and t.GetViaType() != pcbnew.VIATYPE_THROUGH:
            t.SetViaType(pcbnew.VIATYPE_THROUGH)
            t.SetLayerPair(F, B)
            n += 1
    return n


def pad_shape(p, layer):
    poly = pcbnew.SHAPE_POLY_SET()
    p.TransformShapeToPolygon(poly, layer, 0, MM(0.005), pcbnew.ERROR_INSIDE)
    if not poly.OutlineCount():
        return None
    o = poly.Outline(0)
    return Polygon([BF(o.CPoint(i)) for i in range(o.PointCount())]).buffer(0)


def fix_thin_tracks(c):
    """Freerouting necks a track where it enters a narrow pad. Below the class floor: removed if it lies inside
    same-net copper, else widened to the floor (DRC checks the result). From the power board (TOOLING 12)."""
    b = c.b
    log, same = [], {}
    for fp in b.GetFootprints():
        for p in fp.Pads():
            for layer in (F, B):
                if p.IsOnLayer(layer):
                    sh = pad_shape(p, layer)
                    if sh is not None:
                        same.setdefault((p.GetNetname(), layer), []).append(sh)
    for t in b.GetTracks():
        if t.GetClass() == "PCB_TRACK" and t.IsLocked():
            same.setdefault((t.GetNetname(), t.GetLayer()), []).append(
                LineString([BF(t.GetStart()), BF(t.GetEnd())]).buffer(pcbnew.ToMM(t.GetWidth()) / 2))
    same = {k: unary_union(v) for k, v in same.items()}
    for t in list(b.GetTracks()):
        if t.GetClass() != "PCB_TRACK" or t.IsLocked():
            continue
        w = pcbnew.ToMM(t.GetWidth())
        cls = t.GetNetClassName()
        floor = 0.8 if "HighCurrent" in cls else 0.3 if "Power" in cls else 0.127
        if w >= floor - 1e-4:
            continue
        seg = LineString([BF(t.GetStart()), BF(t.GetEnd())]) if t.GetLength() > 0 else Point(BF(t.GetStart()))
        cu = same.get((t.GetNetname(), t.GetLayer()))
        where = f"{t.GetNetname()} {b.GetLayerName(t.GetLayer())} {BF(t.GetStart())} w {w:.3f}"
        if cu is not None and cu.buffer(0.01).contains(seg):
            b.Remove(t)
            _KEEP.append(t)
            log.append("removed (inside same-net copper): " + where)
        else:
            t.SetWidth(MM(floor))
            log.append(f"widened to {floor}: " + where)
    return log


# ------------------------------------------------------------------ 4. fills
def fills(c):
    full = board_poly(0.0)
    c.zone("GND", I1, full, priority=0)
    c.zone("GND", F, full, priority=0, conn="full")
    c.zone("GND", B, full, priority=0, conn="full")
    c.zone("+3V3", I2, full, priority=0, conn="full")
    # power fills over the scripted tracks (priority over the ground fills)
    vb = unary_union([LineString([(-15.9, 14.2), (17.0, 14.2), (17.0, -16.6)]).buffer(1.6, cap_style=2, join_style=2)])
    c.zone("VBAT", F, list(vb.exterior.coords)[:-1], priority=2)
    q2d = c.pxy("Q2", "5")
    vn = LineString([(-3.6, 21.0), (q2d[0], 4.0), (12.0, -15.6)]).buffer(2.4, cap_style=2, join_style=2)
    c.zone("VBATN", B, list(vn.exterior.coords)[:-1], priority=2)


def stitch(c, step=3.0):
    """Ground vias on a grid wherever all four layers are free of other copper (keeps the fills joined)."""
    b = c.b
    b.BuildConnectivity()
    obst = []
    for t in b.GetTracks():
        w = pcbnew.ToMM(t.GetWidth()) / 2
        if t.GetClass() == "PCB_VIA":
            obst.append(Point(BF(t.GetPosition())).buffer(w + 0.35))
        else:
            obst.append(LineString([BF(t.GetStart()), BF(t.GetEnd())]).buffer(w + 0.35))
    for fp in b.GetFootprints():
        for p in fp.Pads():
            for layer in (F, B):
                if p.IsOnLayer(layer):
                    s = pad_shape(p, layer)
                    if s is not None:
                        obst.append(s.buffer(0.35))
        side = B if fp.GetLayer() == B else F
        cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == B else pcbnew.F_CrtYd)
    for z in b.Zones():
        if z.GetIsRuleArea():
            o = z.Outline().Outline(0)
            obst.append(Polygon([BF(o.CPoint(i)) for i in range(o.PointCount())]).buffer(0.4))
        elif z.GetNetname() in ("VBAT", "/VBAT", "VBATN", "/VBATN"):
            o = z.Outline().Outline(0)
            obst.append(Polygon([BF(o.CPoint(i)) for i in range(o.PointCount())]).buffer(0.4))
    obs = unary_union(obst)
    n = 0
    k = int(36 / step)
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            x, y = i * step, j * step
            if math.hypot(x, y) > 35.5:
                continue
            if obs.intersects(Point(x, y).buffer(0.3)):
                continue
            c.via("GND", (x, y), lock=False)
            n += 1
    return n


def run(bb, here, passes=40):
    c = Ctx(bb)
    reports = os.path.join(here, "reports")
    log = []
    rule_areas(c)
    log += power_copper(c)
    log += fanout_planes(c, nets=("GND", "+3V3"))
    log += fixups(c.b)                      # U4's escapes and U3's pad, before the router sees the board
    bb.save()
    freeroute(c, os.path.join(here, "route"), passes)
    log += fix_thin_tracks(c)
    fills(c)
    bb.save()
    b = pcbnew.LoadBoard(bb.pcb_path)
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    nd = remove_dangling(b)
    filler.Fill(b.Zones())
    log.append(f"{nd} dangling unlocked tracks/vias removed after the fill")
    pcbnew.SaveBoard(bb.pcb_path, b)
    b.BuildConnectivity()
    un = b.GetConnectivity().GetUnconnectedCount(False)
    log.append(f"unconnected after fill: {un}")
    open(os.path.join(reports, "routing_log.txt"), "w").write("\n".join(str(x) for x in log) + "\n")
    print("\n".join(str(x) for x in log[-8:]))


def board_outline_poly():
    """Board outline minus the three cap-tab slots (board frame), for the grid router."""
    g = Point(0, 0).buffer(37.3, 256)
    for a in (90.0, 210.0, 330.0):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        g = g.difference(Polygon([(r * ca - v * sa, r * sa + v * ca) for r, v in
                                  ((23.1, -1.7), (26.5, -1.7), (26.5, 1.7), (23.1, 1.7))]))
    return g


POWER_W = {"VBAT": 0.3, "VBAT1": 0.3, "VBAT2": 0.3, "VBATN": 0.3, "VSYS": 0.3, "VBUS": 0.3, "+3V3": 0.3,
           "+3V3_SW": 0.2, "VBAT_SW": 0.8}


def maze_stage(pcb_path, here):
    """Join every net that is still in pieces with the grid router (rip-up and re-route of autorouted copper),
    then remove dangling pieces, refill and count."""
    import maze
    b = pcbnew.LoadBoard(pcb_path)
    log = [f"{through_vias(b)} blind vias made through vias"]
    left = maze.route_leftovers(b, P, BF, board_outline_poly(), ["GND"], POWER_W, log, budget=500)
    if os.environ.get("E1_MAZE_CLEANUP", "0") == "1":   # the maze's own dangling test removed needed copper (run 7)
        maze.cleanup_dangling(b, BF, ["GND"], log)
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    nd = 0
    for _ in range(10):                                   # KiCad's own dangling test, until nothing is left
        k = remove_dangling(b)
        nd += k
        if not k:
            break
    filler.Fill(b.Zones())
    b.BuildConnectivity()
    un = b.GetConnectivity().GetUnconnectedCount(False)
    log.append(f"after the grid router: nets still in pieces {left}; {nd} dangling removed; unconnected {un}")
    pcbnew.SaveBoard(pcb_path, b)
    open(os.path.join(here, "reports", "maze_log.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(log[-6:]))


# ------------------------------------------------------------------ 5. scripted fixes after Freerouting (run 7)
def _fp(b, ref):
    return b.FindFootprintByReference(ref)


def _padxy(b, ref, num):
    return BF([p for p in _fp(b, ref).Pads() if p.GetNumber() == num][0].GetPosition())


def _tracks_at(b, xy, layer, r=0.05):
    out = []
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            if math.dist(BF(t.GetPosition()), xy) < r:
                out.append(t)
        elif t.GetLayer() == layer and (math.dist(BF(t.GetStart()), xy) < r or math.dist(BF(t.GetEnd()), xy) < r):
            out.append(t)
    return out


def _add(b, net, pts, w, layer=F, lock=True):
    n = b.FindNet(net) or b.FindNet("/" + net)
    for a, c in zip(pts[:-1], pts[1:]):
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(P(*a)); t.SetEnd(P(*c)); t.SetWidth(MM(w)); t.SetLayer(layer); t.SetNet(n); t.SetLocked(lock)
        b.Add(t)


def _via(b, net, xy):
    v = pcbnew.PCB_VIA(b)
    v.SetPosition(P(*xy)); v.SetWidth(MM(0.6)); v.SetDrill(MM(0.3))
    v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(F, B)
    v.SetNet(b.FindNet(net) or b.FindNet("/" + net)); v.SetLocked(True)
    b.Add(v)


def _drop(b, items, log, why):
    for t in items:
        if t.GetParent() is not None or True:
            b.Remove(t)
            _KEEP.append(t)
    log.append(f"fixup: removed {len(items)} item(s): {why}")


def fixups(b):
    """U4's top row was boxed in by its satellites (run 7: AW_RST_N and SDA had no way out). Scripted fixes:
    R46 turned 180 degrees so its AW_RST_N pad faces U4 pin 23 (a 1.4 mm link); the +3V3 copper between R46 and
    C24 is re-drawn round the pads (C24.1 to R46.1 diagonally, R46.1 to its plane via); the +3V3 bridge C24.1-C23.1
    is removed (C23.1 keeps its own via) to open a channel for SDA from pin 20 to a new via above C24/C23.
    Also U3's exposed pad, which no fill reaches, is tied to its ground pins 3 and 9 by 0.3 mm links."""
    log = []
    r46_1, r46_2 = _padxy(b, "R46", "1"), _padxy(b, "R46", "2")
    old = []
    for xy in (r46_1, r46_2):
        old += _tracks_at(b, xy, F, 0.45)
    # the unlocked +3V3 links R46.1-C24.1 and C24.1-C23.1-via, by their pads
    c24, c23 = _padxy(b, "C24", "1"), _padxy(b, "C23", "1")
    for t in b.GetTracks():
        if t.GetClass() == "PCB_TRACK" and t.GetLayer() == F and t.GetNetname() == "+3V3" and not t.IsLocked():
            a, c = BF(t.GetStart()), BF(t.GetEnd())
            ys = (a[1], c[1])
            if min(a[0], c[0]) > r46_1[0] - 0.1 and max(a[0], c[0]) < c23[0] + 1.0 and all(c24[1] - 0.5 < y < c24[1] + 0.8 for y in ys):
                old.append(t)
    old = list({id(t): t for t in old}.values())
    _drop(b, old, log, "copper on R46's pads and the +3V3 links between R46, C24 and C23")
    fp = _fp(b, "R46")
    fp.SetOrientationDegrees(fp.GetOrientationDegrees() + 180.0)
    r46_1, r46_2 = _padxy(b, "R46", "1"), _padxy(b, "R46", "2")
    log.append(f"fixup: R46 turned 180: pad 1 (+3V3) at {r46_1}, pad 2 (AW_RST_N) at {r46_2}")
    u23, u20, u21 = _padxy(b, "U4", "23"), _padxy(b, "U4", "20"), _padxy(b, "U4", "21")
    # AW_RST_N: pin 23 straight up, then into R46.2's lower right corner
    _add(b, "AW_RST_N", [u23, (u23[0], u23[1] + 0.6), (r46_2[0] + 0.15, r46_2[1] - 0.25)], 0.2)
    # +3V3: C24.1 up-left to R46.1 between R46.2 and C24.2; R46.1 to the plane via left of it
    pv = [BF(v.GetPosition()) for v in b.GetTracks() if v.GetClass() == "PCB_VIA" and v.GetNetname() == "+3V3"]
    pv = min(pv, key=lambda q: math.dist(q, (r46_2[0] - 1.73, r46_2[1])))
    _add(b, "+3V3", [(c24[0] - 0.25, c24[1] + 0.35), (r46_1[0] + 0.25, r46_1[1] - 0.3)], 0.3)
    _add(b, "+3V3", [r46_1, pv], 0.3)
    log.append(f"fixup: +3V3 C24.1 -> R46.1 -> plane via {pv}")
    # SDA: pin 20 up through the C24/C23 channel to a via above them
    ch = ((c24[0] + 0.475 + c23[0] - 0.45) / 2, 0)
    vxy = (c23[0] + 0.27, c24[1] + 1.38)          # clear of the VBATN band under it on B.Cu (run 7g: short)
    _add(b, "SDA", [u20, (u20[0], u20[1] + 0.55), (ch[0], u20[1] + 0.85), (ch[0], c24[1] + 1.03), vxy], 0.2)
    _via(b, "SDA", vxy)
    log.append(f"fixup: SDA from U4.20 up the channel x {ch[0]:.2f} to a via at ({vxy[0]:.2f}, {vxy[1]:.2f})")
    # U3: exposed pad to its ground pins
    ep = _padxy(b, "U3", "11")
    for k in ("3", "9"):                              # straight in from each pin, between its neighbours
        q = _padxy(b, "U3", k)
        _add(b, "GND", [(q[0], ep[1] + math.copysign(0.55, q[1] - ep[1])), q], 0.3)
    log.append("fixup: U3 exposed pad tied straight to pins 3 and 9 (0.3 mm)")
    return log


def fixup_stage(pcb_path, here):
    b = pcbnew.LoadBoard(pcb_path)
    log = fixups(b)
    pcbnew.SaveBoard(pcb_path, b)
    open(os.path.join(here, "reports", "fixup_log.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(log))


def final_fixes(b):
    """After the grid router (run 8): (1) U2's exposed pad had no ground via (the footprint copied from the first
    revision carries none): two 0.3 mm vias in it, between J3's pole pads on the underside; (2) U1 pad 14 (GND) was
    an island: a 0.3 mm link under the module to its centre ground pad, after removing a redundant +3V3 link on
    B.Cu between two plane vias that lay across that path; (3) unused fan-out vias and stubs of signal nets removed."""
    log = []
    ep = _padxy(b, "U2", "17")
    vs = [(ep[0] + dx, ep[1] + 0.4) for dx in (-0.45, 0.45)]
    hit = []
    for t in b.GetTracks():                      # autorouted copper of other nets where the vias go: re-routed after
        if t.IsLocked() or t.GetNetname() == "GND":
            continue
        w = pcbnew.ToMM(t.GetWidth(F) if t.GetClass() == "PCB_VIA" else t.GetWidth()) / 2
        g = Point(BF(t.GetPosition())) if t.GetClass() == "PCB_VIA" else LineString([BF(t.GetStart()), BF(t.GetEnd())])
        if any(g.distance(Point(v)) < 0.3 + 0.2 + w for v in vs):
            hit.append(t)
    _drop(b, hit, log, "autorouted copper where U2's ground vias go: " + ", ".join(sorted({t.GetNetname().lstrip('/') for t in hit})))
    for v in vs:
        _via(b, "GND", v)
    log.append(f"final: two GND vias in U2's exposed pad at y {ep[1] + 0.4:.2f}")
    p14 = _padxy(b, "U1", "14")
    gone = []
    for t in b.GetTracks():
        if t.GetClass() == "PCB_TRACK" and t.GetLayer() == B and t.GetNetname() == "+3V3" and not t.IsLocked():
            a, c = BF(t.GetStart()), BF(t.GetEnd())
            if all(p14[0] - 5.0 < q[0] < p14[0] - 1.2 and p14[1] - 0.8 < q[1] < p14[1] + 2.0 for q in (a, c)):
                gone.append(t)
    _drop(b, gone, log, "redundant +3V3 B.Cu link between plane vias under the module")
    _add(b, "GND", [(p14[0], p14[1] + 0.13), (p14[0] - 2.1, p14[1] + 0.13), (p14[0] - 2.6, p14[1] - 0.6)], 0.3, B)
    log.append(f"final: U1 pad 14 linked to the centre ground pad (B.Cu, 0.3 mm)")
    return log


def drop_dangling_signals(b, log):
    sig = {"Default", "USB"}
    for _ in range(10):
        b.BuildConnectivity()
        conn = b.GetConnectivity()
        dead = [t for t in b.GetTracks() if t.GetNetClassName() in sig and conn.TestTrackEndpointDangling(t, False)]
        if not dead:
            break
        _drop(b, dead, log, "dangling signal copper: " + ", ".join(sorted({t.GetNetname().lstrip('/') for t in dead})))
    return log


def final_stage(pcb_path, here):
    import maze
    b = pcbnew.LoadBoard(pcb_path)
    log = final_fixes(b)
    left = maze.route_leftovers(b, P, BF, board_outline_poly(), ["GND"], POWER_W, log, budget=200)
    log.append(f"final: grid router after the fixes, nets still in pieces {left}")
    drop_dangling_signals(b, log)
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    b.BuildConnectivity()
    log.append(f"unconnected after the final fixes: {b.GetConnectivity().GetUnconnectedCount(False)}")
    pcbnew.SaveBoard(pcb_path, b)
    open(os.path.join(here, "reports", "final_fix_log.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(log))


def add_top_antenna_pour_keepout(pcb_path):
    """Applied to the finished run-8 board (the rule is in rule_areas for later runs): no ground pour on the top face
    in the antenna keep-out extension; D14 and its two tracks stay."""
    b = pcbnew.LoadBoard(pcb_path)
    if not any(z.GetIsRuleArea() and z.GetZoneName() == "ANTENNA_KEEPOUT_EXT_TOP_POUR" for z in b.Zones()):
        class _C:
            pass
        c = _C()
        c.b = b
        c._outline = Ctx._outline.__get__(c)
        Ctx.keepout(c, [F], [(-14.3, -21.9), (-10.9, -21.9), (-10.9, -35.1), (-5.5, -35.1), (-5.5, -38), (-14.3, -38)],
                    "ANTENNA_KEEPOUT_EXT_TOP_POUR", tracks=False, vias=True, pour=True)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    pcbnew.SaveBoard(pcb_path, b)
