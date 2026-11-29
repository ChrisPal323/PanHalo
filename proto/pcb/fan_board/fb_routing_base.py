"""Generic routing helpers copied from the head board job (proto/pcb/head_board/routing.py, 28 Nov 2026) for the fan board.
Only the helpers are used (Ctx, prepare_dsn, freeroute, fix_thin_tracks, remove_dangling); the board-specific
functions of the head board are not called. Original header follows.
M-E01 r2 copper (called by build_board.py route; KiCad chroot). Board frame as placement.py.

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
EDGE_MARGIN_UM = 200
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


def fanout_planes(c, nets=("GND", "+3V3"), inside=None):
    """Every pad of the plane nets (GND to In1, +3V3 to In2) gets a via beside it (or inside it when the pad is a
    large thermal pad) and a short stub, unless the pad already touches a via of its net. Candidates are tried
    nearest first; a via keeps 0.15 mm from other nets' copper on both outer layers, 0.85 mm centre to centre from
    other vias (hole to hole 0.55) and stays out of rule areas; its stub keeps 0.15 mm from other copper."""
    b = c.b
    b.BuildConnectivity()
    R_V = 0.3
    cop = {F: [], B: [], I2: []}   # (net, shape) of all copper on the outer layers and In2 (fan board: In2 carries VM, phases)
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
            for L in (F, B, I2):
                cop[L].append((t.GetNetname(), Point(xy).buffer(pcbnew.ToMM(t.GetWidth(F)) / 2)))
        else:
            L = t.GetLayer()
            if L in (F, B, I2):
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
    inside = inside if inside is not None else Point(0, 0).buffer(37.3 - 0.75, 180)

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
                if disk.intersects(other_c(F, net)) or disk.intersects(other_c(B, net)) or disk.intersects(other_c(I2, net)):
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
                for LL in (F, B, I2):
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
    # fan board run 3: every current-carrying path is drawn by script (fb_local); what the router still joins on the
    # Power-class nets (dividers, test pads, the fall-back pads, C17) takes 0.3 mm (the class floor) and 0.6/0.3 vias
    m = re.search(r"\(class Power ", t)
    if m:
        e = _block_end(t, m.start())
        blk = t[m.start():e].replace("(width 500)", "(width 300)").replace("Via[0-3]_800:400_um", "Via[0-3]_600:300_um")
        t = t[:m.start()] + blk + t[e:]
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
    log += fanout_planes(c)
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
