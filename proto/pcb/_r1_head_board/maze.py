"""A small grid router for the head board (runs inside the KiCad chroot, imported by routing.py).

It finishes the connections Freerouting leaves unrouted on this crowded round board.

Method:
  - the board is rasterised at 0.05 mm per cell on the two outer layers;
  - for a track of width w, a cell is HARD-blocked if a pad, a zone, a locked (scripted) track or via, a hole,
    a rule area or the board edge of another net is closer than the clearance plus w/2 (exact distances: the
    obstacles are buffered with shapely before rasterising); it is SOFT-blocked if only an autorouted
    (unlocked) track or via of another net is that close;
  - A* search over the cells of both layers, 8 directions, with a via move where a 0.6/0.3 mm via fits; a soft
    cell costs extra, so a route goes through autorouted copper only when there is no reasonable way round;
  - autorouted copper the new route passes through is ripped up, and its net is queued to be routed again
    (rip-up and re-route), until every net is one piece or the attempt budget is used up;
  - the cell path is shortened by line-of-sight checks on the masks, so tracks run at any angle with the
    clearance kept. KiCad's DRC checks the result like every other track.
Coordinates: the CAD frame of DESIGN.md (board centre at 0, 0; y up).
"""
import heapq
import math

import numpy as np
import pcbnew
from PIL import Image, ImageDraw
from shapely.geometry import LineString, MultiPoint, Point, Polygon
from shapely.ops import unary_union

RES = 0.05            # mm per cell
X0 = Y0 = -41.6
N = int(round(83.2 / RES))
F, B, I1, I2 = pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu
LAYERS = (F, I1, I2, B)      # rev B2: all four layers carry wires (In1's ground plane stays whole where routing.py says)
NL = len(LAYERS)
CLR = 0.23            # copper clearance used here (rules: 0.2 for signals; margin for the grid)
HOLE_CLR = 0.28       # hole edge to copper (rules: 0.25)
EDGE_CLR = 0.33       # copper to the board edge (rules: 0.3)
VIA_D, VIA_DRILL = 0.6, 0.3
HOLE_HOLE = 0.53      # hole edge to hole edge (rules: 0.5)
SOFT_COST = 120.0     # extra cost per soft cell entered (crossing a track costs about 100 mm of detour)
VIA_COST = 40.0       # cost of a via (40 cells = 2 mm of track)
EMPTY = Point(1e3, 1e3).buffer(0.01)


def _px(x, y):
    return ((x - X0) / RES, (y - Y0) / RES)


def raster(geom):
    """Boolean mask [row = y index, col = x index] of a shapely (multi)polygon."""
    if geom is None or geom.is_empty:
        return np.zeros((N, N), dtype=bool)
    polys = [g for g in getattr(geom, "geoms", [geom]) if g.geom_type == "Polygon" and not g.is_empty]
    polys.sort(key=lambda p: -p.area)
    img = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(img)
    for p in polys:
        d.polygon([_px(*c) for c in p.exterior.coords], fill=255)
        for h in p.interiors:
            d.polygon([_px(*c) for c in h.coords], fill=0)
    return np.array(img) > 0


def cell_xy(r, c):
    return (X0 + (c + 0.5) * RES, Y0 + (r + 0.5) * RES)


def _poly_of(cad, sh):
    polys = []
    for i in range(sh.OutlineCount()):
        ol = sh.Outline(i)
        pts = [cad(ol.CPoint(k)) for k in range(ol.PointCount())]
        if len(pts) >= 3:
            polys.append(Polygon(pts).buffer(0))
    return unary_union(polys) if polys else None


def _zone_poly(cad, z):
    ol = z.Outline().Outline(0)
    return Polygon([cad(ol.CPoint(k)) for k in range(ol.PointCount())])


class Item:
    __slots__ = ("net", "layers", "geom", "hole", "soft", "ref", "name", "anchors")

    def __init__(self, net, layers, geom, hole=None, soft=False, ref=None, name="", anchors=()):
        self.net, self.layers, self.geom, self.hole, self.soft, self.ref, self.name = \
            net, layers, geom, hole, soft, ref, name
        self.anchors = list(anchors)


def board_items(board, cad):
    """Every piece of copper on F and B, every hole, as Items. Tracks and vias that are not locked are 'soft'
    (they came from an autorouter and may be ripped up)."""
    items = []
    for fp in board.GetFootprints():
        for p in fp.Pads():
            net = p.GetNetname().lstrip("/")
            name = f"{fp.GetReference()}.{p.GetNumber()}"
            hole = None
            if p.HasHole():
                hole = (cad(p.GetPosition()), pcbnew.ToMM(max(p.GetDrillSize().x, p.GetDrillSize().y)) / 2)
            geoms = {}
            for layer in LAYERS:
                if p.IsOnLayer(layer):
                    g = _poly_of(cad, p.GetEffectivePolygon(layer, pcbnew.ERROR_INSIDE))
                    if g is not None:
                        geoms[layer] = g
            first = True
            for layer, g in geoms.items():
                items.append(Item(net if net else f"~{name}", set(LAYERS) if p.HasHole() else {layer}, g,
                                  hole if first else None, False, None, name, [cad(p.GetPosition())]))
                first = False
            if not geoms and hole:
                items.append(Item(None, set(), None, hole, False, None, name))
    for t in board.GetTracks():
        net = t.GetNetname().lstrip("/")
        soft = not t.IsLocked()
        if t.GetClass() == "PCB_VIA":
            c = cad(t.GetPosition())
            items.append(Item(net, set(LAYERS), Point(c).buffer(pcbnew.ToMM(t.GetWidth(F)) / 2, 16),
                              (c, pcbnew.ToMM(t.GetDrillValue()) / 2), soft, t, "via", [c]))
        elif t.GetLayer() in LAYERS:
            a, e = cad(t.GetStart()), cad(t.GetEnd())
            items.append(Item(net, {t.GetLayer()}, LineString([a, e]).buffer(pcbnew.ToMM(t.GetWidth()) / 2, 8),
                              None, soft, t, "track", [a, e]))
    for z in board.Zones():
        if z.GetIsRuleArea() or z.GetLayer() not in LAYERS or z.GetAssignedPriority() <= 0:
            continue
        items.append(Item(z.GetNetname().lstrip("/"), {z.GetLayer()}, _zone_poly(cad, z), None, False, None, "zone"))
    return items


def rule_areas(board, cad):
    keep = {L: [] for L in LAYERS}
    keep["via"] = []
    zones = list(board.Zones())
    for fp in board.GetFootprints():                 # keep-outs that come with a footprint (the module's antenna)
        zones += list(fp.Zones())
    for z in zones:
        if not z.GetIsRuleArea():
            continue
        pg = _zone_poly(cad, z)
        if z.GetDoNotAllowTracks():
            for layer in LAYERS:
                if z.IsOnLayer(layer):
                    keep[layer].append(pg)
        if z.GetDoNotAllowVias():
            keep["via"].append(pg)
    return keep


def class_clearance(net):
    """Net-class clearance of the project (P1_M-E01_head-board.kicad_pro): HighCurrent 0.25, USB 0.15,
    Power and Default 0.2 mm."""
    n = (net or "").lstrip("/")
    if n.startswith(("BAT_", "SW_")) or n in ("VBAT_SW", "FAN_12V"):
        return 0.25
    if n.startswith("USB_D"):
        return 0.15
    return 0.20


def _buffered(geoms_nets, net, extra):
    """Union of the geometries, each grown by the clearance that applies between it and the routed net."""
    own = class_clearance(net)
    groups = {}
    for g, n in geoms_nets:
        groups.setdefault(max(own, class_clearance(n)), []).append(g)
    parts = [unary_union(gs).buffer(c + 0.03 + extra, 8) for c, gs in groups.items()]
    return unary_union(parts) if parts else None


def masks(items, keep, outline, net, width):
    """(hard[F/B], soft[F/B], via_hard, via_soft) boolean masks for a track of this width on this net."""
    half = width / 2
    hard, soft = {}, {}
    inside = raster(Polygon(outline).buffer(-(EDGE_CLR + half)))
    for layer in LAYERS:
        h_geoms = [(it.geom, it.net) for it in items if it.geom is not None and layer in it.layers and it.net != net and not it.soft]
        s_geoms = [(it.geom, it.net) for it in items if it.geom is not None and layer in it.layers and it.net != net and it.soft]
        holes = [Point(it.hole[0]).buffer(it.hole[1] + HOLE_CLR + half, 16) for it in items
                 if it.hole and it.net != net and not it.soft]
        parts = [_buffered(h_geoms, net, half)]
        if holes:
            parts.append(unary_union(holes))
        if keep[layer]:
            parts.append(unary_union(keep[layer]).buffer(half, 8))
        hard[layer] = raster(unary_union([p for p in parts if p is not None])) | ~inside
        soft[layer] = raster(_buffered(s_geoms, net, half)) if s_geoms else np.zeros((N, N), bool)
    vr = VIA_D / 2
    hv = [_buffered([(it.geom, it.net) for it in items if it.geom is not None and it.net != net and not it.soft], net, vr),
          unary_union([Point(it.hole[0]).buffer(it.hole[1] + HOLE_HOLE + VIA_DRILL / 2, 16)
                       for it in items if it.hole and not it.soft])]
    for k in LAYERS + ("via",):
        if keep[k]:
            hv.append(unary_union(keep[k]).buffer(vr, 8))
    via_hard = raster(unary_union(hv)) | ~raster(Polygon(outline).buffer(-(EDGE_CLR + vr)))
    sh = [Point(it.hole[0]).buffer(it.hole[1] + HOLE_HOLE + VIA_DRILL / 2, 16) for it in items if it.hole and it.soft]
    sv = [(it.geom, it.net) for it in items if it.geom is not None and it.net != net and it.soft]
    via_soft = raster(unary_union([_buffered(sv, net, vr)] + sh)) if sv else np.zeros((N, N), bool)
    return hard, soft, via_hard, via_soft


def astar(hard, soft, via_hard, via_soft, starts, targets, max_expand=8_000_000, hist=None):
    """starts/targets: dict layer -> boolean mask. Returns [(layer_index, r, c), ...] or None."""
    hb = np.stack([hard[L] for L in LAYERS])
    sb = np.stack([soft[L] for L in LAYERS])
    tg = np.stack([targets[L] for L in LAYERS])
    st = np.stack([starts[L] for L in LAYERS])
    free = ~hb | tg | st
    sb = sb & ~tg & ~st
    tr, tc = np.nonzero(tg.any(axis=0))
    if len(tr) == 0:
        return None
    r0, r1, c0, c1 = tr.min(), tr.max(), tc.min(), tc.max()

    def h(r, c):
        dr = 0 if r0 <= r <= r1 else min(abs(r - r0), abs(r - r1))
        dc = 0 if c0 <= c <= c1 else min(abs(c - c0), abs(c - c1))
        return math.hypot(dr, dc)

    g = np.full((NL, N, N), np.inf, dtype=np.float32)
    parent = {}
    heap = []
    for l in range(NL):
        rs, cs = np.nonzero(st[l])
        for r, c in zip(rs.tolist(), cs.tolist()):
            g[l, r, c] = 0.0
            heapq.heappush(heap, (h(r, c), 0.0, l, r, c))
    moves = [(-1, 0, 1.0), (1, 0, 1.0), (0, -1, 1.0), (0, 1, 1.0),
             (-1, -1, 1.4142), (-1, 1, 1.4142), (1, -1, 1.4142), (1, 1, 1.4142)]
    n = 0
    while heap:
        f, gc, l, r, c = heapq.heappop(heap)
        if gc > g[l, r, c]:
            continue
        if tg[l, r, c]:
            path = [(l, r, c)]
            while (l, r, c) in parent:
                l, r, c = parent[(l, r, c)]
                path.append((l, r, c))
            return path[::-1]
        n += 1
        if n > max_expand:
            return None
        for dr, dc, w in moves:
            rr, cc = r + dr, c + dc
            if 0 <= rr < N and 0 <= cc < N and free[l, rr, cc]:
                if dr and dc and not (free[l, r + dr, c] and free[l, r, c + dc]):
                    continue
                ng = gc + w + (SOFT_COST if sb[l, rr, cc] else 0.0) + (hist[l, rr, cc] if hist is not None else 0.0)
                if ng < g[l, rr, cc]:
                    g[l, rr, cc] = ng
                    parent[(l, rr, cc)] = (l, r, c)
                    heapq.heappush(heap, (ng + 1.3 * h(rr, cc), ng, l, rr, cc))
        if not via_hard[r, c] and not st[:, r, c].any() and not tg[:, r, c].any():
            for o in range(NL):
                if o == l or not free[o, r, c]:
                    continue
                ng = gc + VIA_COST + (20 * SOFT_COST if via_soft[r, c] else 0.0)
                if ng < g[o, r, c]:
                    g[o, r, c] = ng
                    parent[(o, r, c)] = (l, r, c)
                    heapq.heappush(heap, (ng + 1.3 * h(r, c), ng, o, r, c))
    return None


def _los(free, a, b):
    (ra, ca), (rb, cb) = a, b
    n = int(max(abs(ra - rb), abs(ca - cb)) * 2) + 1
    for k in range(n + 1):
        t = k / n
        if not free[int(round(ra + (rb - ra) * t)), int(round(ca + (cb - ca) * t))]:
            return False
    return True


def split_runs(path):
    layer_of = {i: L for i, L in enumerate(LAYERS)}
    runs, vias, cur = [], [], [path[0]]
    for p in path[1:]:
        if p[0] != cur[-1][0]:
            runs.append((layer_of[cur[0][0]], [(r, c) for _, r, c in cur]))
            vias.append(cell_xy(p[1], p[2]))
            cur = [p]
        else:
            cur.append(p)
    runs.append((layer_of[cur[0][0]], [(r, c) for _, r, c in cur]))
    return runs, vias


def shorten(runs, hard, soft, starts, targets):
    out = []
    for layer, cells in runs:
        free = (~hard[layer] & ~soft[layer]) | starts[layer] | targets[layer]
        for r, c in cells:          # the path's own cells are free by construction
            free[r, c] = True
        pts = [cells[0]]
        i = 0
        while i < len(cells) - 1:
            j = len(cells) - 1
            while j > i + 1 and not _los(free, cells[i], cells[j]):
                j -= 1
            pts.append(cells[j])
            i = j
        out.append((layer, [cell_xy(r, c) for r, c in pts]))
    return out


def add_route(board, page, net, runs, vias, width):
    netobj = board.FindNet(net) or board.FindNet("/" + net)
    for layer, pts in runs:
        # drop intermediate points that would leave one-cell stubs (KiCad flags those as dangling ends)
        keep = [pts[0]]
        for q in pts[1:-1]:
            if math.dist(q, keep[-1]) >= 0.06:
                keep.append(q)
        if len(keep) > 1 and math.dist(keep[-1], pts[-1]) < 0.06:
            keep.pop()
        keep.append(pts[-1])
        pts = keep
        for a, c in zip(pts[:-1], pts[1:]):
            if math.dist(a, c) < 1e-6:
                continue
            t = pcbnew.PCB_TRACK(board)
            t.SetStart(page(*a))
            t.SetEnd(page(*c))
            t.SetWidth(pcbnew.FromMM(width))
            t.SetLayer(layer)
            t.SetNet(netobj)
            board.Add(t)
    for xy in vias:
        v = pcbnew.PCB_VIA(board)
        v.SetPosition(page(*xy))
        v.SetWidth(pcbnew.FromMM(VIA_D))
        v.SetDrill(pcbnew.FromMM(VIA_DRILL))
        v.SetViaType(pcbnew.VIATYPE_THROUGH)
        v.SetLayerPair(F, B)
        v.SetNet(netobj)
        board.Add(v)


def islands(its):
    n = len(its)
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def touches(a, b):
        """KiCad's rule: connected if an anchor (track end, via centre, pad centre) of one lies in the other."""
        if not (a.layers & b.layers):
            return False
        if a.geom.distance(b.geom) > 1e-3:
            return False
        if a.name == "zone" or b.name == "zone" or (a.name not in ("track", "via") and b.name not in ("track", "via")):
            return True        # zones fill round what they touch; two pads that overlap are one copper
        return any(b.geom.distance(Point(p)) < 1e-4 for p in a.anchors) or \
            any(a.geom.distance(Point(p)) < 1e-4 for p in b.anchors)
    for i in range(n):
        for j in range(i + 1, n):
            if touches(its[i], its[j]):
                parent[find(i)] = find(j)
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(its[i])
    return list(groups.values())


def anchor_plane_pads(board, page, cad, outline, plane_nets, widths, log):
    """GND and +3V3 reach their inner planes through vias and plated holes. Every piece of their copper with
    no via and no plated hole (a pad the fan-out could not give a via) is routed to the nearest piece that
    has one. Returns the pieces left unanchored."""
    keep = rule_areas(board, cad)
    left = []
    for net in plane_nets:
        for attempt in range(40):
            items = board_items(board, cad)
            isl = islands([it for it in items if it.net == net and it.geom is not None])
            anchored = [g for g in isl if any(it.hole for it in g)]
            loose = [g for g in isl if not any(it.hole for it in g)]
            if not loose or not anchored:
                break
            src = loose[0]
            rest = [it for g in anchored for it in g]
            w = widths.get(net, 0.3)
            hard, soft, via_hard, via_soft = masks(items, keep, outline, net, w)
            mk = lambda group, layer: raster(unary_union([it.geom.buffer(-0.04) for it in group if layer in it.layers] or [EMPTY]))
            starts, anchors = {L: mk(src, L) for L in LAYERS}, {L: mk(rest, L) for L in LAYERS}
            # a new via of this net also anchors the piece: A* may end on an existing anchor or on any cell where
            # a via fits (then a via is added there)
            via_here = ~via_hard & ~via_soft
            for L in LAYERS:
                via_here &= ~hard[L] & ~soft[L]
            via_here &= ~raster(unary_union([it.geom for it in src]).buffer(VIA_D / 2 + 0.15))   # no via in a pad
            targets = {L: anchors[L] | via_here for L in LAYERS}
            path = astar(hard, soft, via_hard, via_soft, starts, targets)
            what = ", ".join(it.name for it in src if it.name not in ("track", "via", "zone"))
            if path is None:
                log.append(f"maze: {net}: NO PATH to a plane via from [{what}]")
                left.append(what)
                # mark it as handled so the loop moves on
                break
            runs, vias = split_runs(path)
            l_end, r_end, c_end = path[-1]
            if not anchors[LAYERS[l_end]][r_end, c_end]:
                vias.append(cell_xy(r_end, c_end))
            segs = shorten(runs, hard, soft, starts, targets)
            add_route(board, page, net, segs, vias, w)
            length = sum(math.dist(a, c) for _, pts in segs for a, c in zip(pts[:-1], pts[1:]))
            log.append(f"maze: {net}: [{what}] joined to the plane with {length:.1f} mm of track, {len(vias)} new via(s)")
            print(log[-1], flush=True)
    return left


def route_leftovers(board, page, cad, outline, skip, widths, log, default_width=0.2, budget=260):
    """Join every net's copper islands (nets in skip are left to their planes and pours), ripping up
    autorouted copper where needed. Returns the nets still in pieces."""
    keep = rule_areas(board, cad)
    names = sorted({p.GetNetname().lstrip("/") for fp in board.GetFootprints() for p in fp.Pads()} - set(skip) - {""})
    queue = [n for n in names if not n.startswith("unconnected")]
    tries = {}
    attempts = 0
    hist = np.zeros((NL, N, N), dtype=np.float32)      # negotiated congestion: cells fought over cost more
    while queue and attempts < budget:
        net = queue.pop(0)
        items = board_items(board, cad)
        mine = [it for it in items if it.net == net and it.geom is not None]
        isl = islands(mine)
        dead = [g for g in isl if all(it.name in ("track", "via") for it in g)]
        if dead and len(isl) > 1:
            for g in dead:
                for it in g:
                    if it.ref is not None and it.soft:
                        board.Delete(it.ref)
            log.append(f"maze: {net}: removed {sum(len(g) for g in dead)} dangling piece(s)")
            queue.insert(0, net)
            continue
        if len(isl) <= 1:
            continue
        attempts += 1
        tries[net] = tries.get(net, 0) + 1
        if tries[net] > 10:
            log.append(f"maze: {net}: given up after 10 attempts")
            continue
        isl.sort(key=lambda g: -sum(it.geom.area for it in g))
        src, rest = isl[1], [it for g in isl[:1] + isl[2:] for it in g]
        w = widths.get(net, default_width)
        hard, soft, via_hard, via_soft = masks(items, keep, outline, net, w)

        def mk(group, layer):
            return raster(unary_union([it.geom.buffer(-0.04) for it in group if layer in it.layers] or [EMPTY]))
        starts = {L: mk(src, L) for L in LAYERS}
        targets = {L: mk(rest, L) for L in LAYERS}
        path = astar(hard, soft, via_hard, via_soft, starts, targets, hist=hist)
        what = ", ".join(it.name for it in src if it.name not in ("track", "via", "zone")) or "tracks"
        if path is not None:
            for l, r, c in path:                      # raise the cost of every contested cell on the way
                if soft[LAYERS[l]][r, c]:
                    hist[l, max(r - 4, 0):r + 5, max(c - 4, 0):c + 5] += 15.0
        if path is None:
            log.append(f"maze: {net}: NO PATH from [{what}] (width {w})")
            print(log[-1], flush=True)
            continue
        runs, vias = split_runs(path)
        # rip up the autorouted copper of other nets that the route passes through
        lines = {L: [] for L in LAYERS}
        for layer, cells in runs:
            pts = [cell_xy(r, c) for r, c in cells]
            lines[layer].append(LineString(pts) if len(pts) > 1 else Point(pts[0]))
        ripped = set()
        for it in items:
            if not it.soft or it.net == net or it.ref is None:
                continue
            hit = False
            for layer in LAYERS:
                if layer in it.layers and lines[layer]:
                    if unary_union(lines[layer]).distance(it.geom) < max(class_clearance(net), class_clearance(it.net)) + 0.03 + w / 2 - 1e-3:
                        hit = True
            if vias and it.geom.distance(MultiPoint(vias)) < max(class_clearance(net), class_clearance(it.net)) + 0.03 + VIA_D / 2 - 1e-3:
                hit = True
            if it.hole and vias and Point(it.hole[0]).distance(MultiPoint(vias)) < it.hole[1] + HOLE_HOLE + VIA_DRILL / 2:
                hit = True
            if hit:
                board.Delete(it.ref)
                ripped.add(it.net)
        if ripped:
            items = board_items(board, cad)
            hard, soft, via_hard, via_soft = masks(items, keep, outline, net, w)
        segs = shorten(runs, hard, soft, starts, targets)
        add_route(board, page, net, segs, vias, w)
        length = sum(math.dist(a, c) for _, pts in segs for a, c in zip(pts[:-1], pts[1:]))
        log.append(f"maze: {net}: joined [{what}] with {length:.1f} mm, {len(vias)} via(s), width {w}"
                   + (f"; ripped up parts of {sorted(ripped)}" if ripped else ""))
        print(log[-1], flush=True)
        queue.insert(0, net)                 # check this net again (it may have more islands)
        for r in sorted(ripped):
            if r not in queue:
                queue.append(r)
    left = []
    for net in names:
        if net.startswith("unconnected"):
            continue
        its = [it for it in board_items(board, cad) if it.net == net and it.geom is not None]
        if len(islands(its)) > 1:
            left.append(net)
    return left


def cleanup_dangling(board, cad, skip, log):
    """Remove pieces of signal copper that end in the air: a track with an end touching nothing of its own net,
    a via touching fewer than two other items of its net (escapes the autorouter did not use, rip-up
    leftovers). Plane nets (skip) are left alone: their vias end in the planes."""
    removed = 0
    for _ in range(30):
        items = board_items(board, cad)
        by_net = {}
        for it in items:
            if it.geom is not None and it.net not in skip:
                by_net.setdefault(it.net, []).append(it)
        dead = []
        for net, its in by_net.items():
            for it in its:
                if it.ref is None:
                    continue
                others = [o for o in its if o is not it]
                if it.name == "via":
                    c = Point(it.anchors[0])
                    n = sum(1 for o in others if o.geom.distance(c) < 1e-4 or
                            any(it.geom.distance(Point(p)) < 1e-4 for p in o.anchors))
                    if n < 2:
                        dead.append(it)
                else:
                    t = it.ref
                    layer = t.GetLayer()
                    for end in (cad(t.GetStart()), cad(t.GetEnd())):
                        pe = Point(end)
                        if not any(layer in o.layers and (o.geom.distance(pe) < 1e-4 or
                                                          any(it.geom.distance(Point(p)) < 1e-4 and
                                                              math.dist(p, end) < 1e-3 for p in o.anchors))
                                   for o in others):
                            dead.append(it)
                            break
        if not dead:
            break
        for it in dead:
            board.Delete(it.ref)
        removed += len(dead)
    log.append(f"cleanup: removed {removed} dangling track or via piece(s)")
    return removed
