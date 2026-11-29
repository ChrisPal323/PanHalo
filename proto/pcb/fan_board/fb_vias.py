"""kpython fb_vias.py board.kicad_pcb NET [x y r]
Finds where a through via (0.6/0.3 mm) of NET fits: clear of every other net's copper on all four layers (rule 0.15 mm
plus the grid router's margin), of holes, of via keep-out rule areas and of the edge. Without x y r it lists the
copper islands of NET that are not joined to its largest piece (pads, tracks, zone fills; same test as DRC's
"unconnected") and, for each, the via spots that lie inside that island's copper (nearest its centre first).
With x y r: the free via spots within r mm of (x, y). Used to stitch ground islands to the In1 plane (DESIGN.md 11)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
import numpy as np
import pcbnew
from shapely.geometry import Polygon, Point, LineString
from shapely.strtree import STRtree
import fb_maze
from fb_routing_base import BF
from fb_route import board_poly

CU = [pcbnew.F_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu, pcbnew.B_Cu]


def net_islands(b, net):
    items = []                       # (layer, geom, label, key)
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetNetname().lstrip("/") != net:
                continue
            for L in CU:
                if not p.IsOnLayer(L):
                    continue
                poly = pcbnew.SHAPE_POLY_SET()
                p.TransformShapeToPolygon(poly, L, 0, pcbnew.FromMM(0.005), pcbnew.ERROR_INSIDE)
                for i in range(poly.OutlineCount()):
                    o = poly.Outline(i)
                    items.append((L, Polygon([BF(o.CPoint(k)) for k in range(o.PointCount())]).buffer(0.001),
                                  f"{fp.GetReference()}.{p.GetNumber()}", fp.GetReference() + "." + p.GetNumber()))
    for t in b.GetTracks():
        if t.GetNetname().lstrip("/") != net:
            continue
        if t.GetClass() == "PCB_VIA":
            for L in CU:
                items.append((L, Point(BF(t.GetPosition())).buffer(0.3), "via@%.2f,%.2f" % BF(t.GetPosition()), id(t)))
        else:
            items.append((t.GetLayer(), LineString([BF(t.GetStart()), BF(t.GetEnd())]).buffer(pcbnew.ToMM(t.GetWidth()) / 2),
                          "trk@%.2f,%.2f" % BF(t.GetStart()), id(t)))
    for z in b.Zones():
        if z.GetIsRuleArea() or z.GetNetname().lstrip("/") != net:
            continue
        for L in CU:
            if not z.IsOnLayer(L):
                continue
            fl = z.GetFilledPolysList(L)
            for i in range(fl.OutlineCount()):
                o = fl.Outline(i)
                holes = []
                for j in range(fl.HoleCount(i)):
                    h = fl.Hole(i, j)
                    holes.append([BF(h.CPoint(k)) for k in range(h.PointCount())])
                g = Polygon([BF(o.CPoint(k)) for k in range(o.PointCount())], holes).buffer(0.001)
                items.append((L, g, f"zone {b.GetLayerName(L)} {g.area:.2f} mm2", None))
    par = list(range(len(items)))

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    first = {}
    for i, it in enumerate(items):
        if it[3] is not None:
            if it[3] in first:
                par[find(i)] = find(first[it[3]])
            else:
                first[it[3]] = i
    tree = STRtree([it[1] for it in items])
    for i, it in enumerate(items):
        for j in tree.query(it[1]):
            j = int(j)
            if j > i and items[j][0] == it[0] and items[j][1].intersects(it[1]):
                if it[3] is None and items[j][3] is None and items[j][1].intersection(it[1]).area < 0.005:
                    continue                 # two fill pieces only touching (a fill's own outline seam)
                par[find(i)] = find(j)
    groups = {}
    for i in range(len(items)):
        groups.setdefault(find(i), []).append(items[i])
    return sorted(groups.values(), key=lambda g: -sum(x[1].area for x in g))


def free_via_cells(b, net):
    keep = fb_maze.rule_areas(b, BF)
    items = fb_maze.board_items(b, BF)
    hard, soft, via_hard, via_soft = fb_maze.masks(items, keep, board_poly(), net, 0.15)
    return ~(via_hard | via_soft)


def spots(free, region, centre, n=6):
    out = []
    c0, r0 = map(int, fb_maze._px(*region.bounds[:2]))
    c1, r1 = map(int, fb_maze._px(*region.bounds[2:]))
    for r in range(max(0, min(r0, r1)), min(fb_maze.N, max(r0, r1) + 1)):
        for c in range(max(0, min(c0, c1)), min(fb_maze.N, max(c0, c1) + 1)):
            if free[r, c]:
                x, y = fb_maze.cell_xy(r, c)
                if region.contains(Point(x, y)):
                    out.append((Point(x, y).distance(centre), round(x, 2), round(y, 2)))
    out.sort()
    picked = []
    for d, x, y in out:
        if all(abs(x - px) + abs(y - py) > 0.4 for _, px, py in picked):
            picked.append((d, x, y))
        if len(picked) >= n:
            break
    return picked


if __name__ == "__main__":
    b = pcbnew.LoadBoard(sys.argv[1])
    net = sys.argv[2]
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    free = free_via_cells(b, net)
    if len(sys.argv) > 5:
        x, y, r = map(float, sys.argv[3:6])
        print(spots(free, Point(x, y).buffer(r), Point(x, y), 10))
        sys.exit(0)
    gs = net_islands(b, net)
    print(net, "pieces:", len(gs))
    for g in gs[1:]:
        from shapely.ops import unary_union
        reg = unary_union([x[1] for x in g])
        names = sorted({x[2] for x in g})
        print(names[:8], "->", spots(free, reg, reg.centroid))
