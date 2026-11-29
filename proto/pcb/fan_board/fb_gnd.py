"""Ground islands to the In1 plane (kpython build_board.py gnd): a ground pad or pour piece that the fills left cut off
from the rest of the ground net gets a short 0.3 mm track on its own layer to the nearest spot where a through via
fits and In1 is solid ground there, and that via. Nothing else is moved (other copper is a fixed obstacle).
Islands are found as DRC finds them: pads, tracks, vias and zone fills of one net, joined where they touch."""
from collections import deque
import math
import numpy as np
import pcbnew
from shapely.ops import unary_union
import fb_maze
import fb_vias
from fb_routing_base import BF, P

W = 0.3          # ground is in the Power class: 0.3 mm minimum


def join_islands(b, log, net="GND", reach=4.0):
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    groups = fb_vias.net_islands(b, net)
    if len(groups) <= 1:
        log.append(f"gnd: {net} is one piece")
        return 0
    keep = fb_maze.rule_areas(b, BF)
    items = fb_maze.board_items(b, BF)
    hard, soft, via_hard, via_soft = fb_maze.masks(items, keep, fb_maze_outline(), net, W)
    main = groups[0]
    in1 = unary_union([g for (L, g, lab, k) in main if L == pcbnew.In1_Cu and lab.startswith("zone")])
    in1_ok = fb_maze.raster(in1.buffer(-(fb_maze.VIA_D / 2 + 0.05)))
    pads = unary_union([it.geom for it in items if it.name not in ("track", "via", "zone") and it.geom is not None])
    no_pad = ~fb_maze.raster(pads.buffer(fb_maze.VIA_D / 2 + 0.05))
    via_ok = ~via_hard & ~via_soft & in1_ok & no_pad
    made = 0
    for g in groups[1:]:
        names = sorted({lab for (_, _, lab, _) in g if not lab.startswith(("trk", "via", "zone"))})
        best = None
        for L in sorted({x[0] for x in g}):
            if L not in fb_maze.LAYERS or L == pcbnew.In1_Cu:
                continue
            src = fb_maze.raster(unary_union([x[1].buffer(-0.04) for x in g if x[0] == L]))
            free = (~hard[L] & ~soft[L]) | src
            path = bfs(free, src, via_ok, int(reach / fb_maze.RES))
            if path is not None and (best is None or len(path) < len(best[1])):
                best = (L, path)
        if best is None:
            log.append(f"gnd: island {names} : no via spot within {reach} mm")
            continue
        L, path = best
        runs = fb_maze.shorten([(L, path)], hard, soft, {x: np.zeros_like(hard[x]) for x in fb_maze.LAYERS} | {L: free_src(g, L)},
                               {x: np.zeros_like(hard[x]) for x in fb_maze.LAYERS})
        vx, vy = fb_maze.cell_xy(*path[-1])
        fb_maze.add_route(b, P, net, runs, [(vx, vy)], W)
        length = sum(math.dist(a, c) for _, pts in runs for a, c in zip(pts[:-1], pts[1:]))
        log.append(f"gnd: island {names} on {b.GetLayerName(L)}: {length:.2f} mm track + via at ({vx:.2f}, {vy:.2f})")
        made += 1
    filler.Fill(b.Zones())
    return made


def free_src(g, L):
    return fb_maze.raster(unary_union([x[1].buffer(-0.04) for x in g if x[0] == L]))


def fb_maze_outline():
    from fb_route import board_poly
    return board_poly()


def bfs(free, src, goal, limit):
    """Breadth-first search (8 neighbours) from the source cells through free cells to the nearest goal cell."""
    N = free.shape[0]
    rs, cs = np.nonzero(src)
    if len(rs) == 0:
        return None
    r0, r1, c0, c1 = max(0, rs.min() - limit), min(N, rs.max() + limit), max(0, cs.min() - limit), min(N, cs.max() + limit)
    prev = {}
    q = deque()
    for r, c in zip(rs.tolist(), cs.tolist()):
        prev[(r, c)] = None
        q.append((r, c))
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    while q:
        r, c = q.popleft()
        if goal[r, c] and not src[r, c]:
            out = [(r, c)]
            while prev[out[-1]] is not None:
                out.append(prev[out[-1]])
            path = out[::-1]
            # start the track inside the island: keep one source cell, then the rest
            k = max(i for i, (pr, pc) in enumerate(path) if src[pr, pc])
            return path[k:]
        for dr, dc in moves:
            rr, cc = r + dr, c + dc
            if r0 <= rr < r1 and c0 <= cc < c1 and (rr, cc) not in prev and free[rr, cc]:
                if dr and dc and not (free[r + dr, c] and free[r, c + dc]):
                    continue
                prev[(rr, cc)] = (r, c)
                q.append((rr, cc))
    return None
