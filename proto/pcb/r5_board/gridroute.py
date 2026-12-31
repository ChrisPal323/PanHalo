"""Prepares the job for gridroute.cpp (exact masks per net from the real copper) and puts its paths on the board.
Clearances used: 0.20 copper to copper, 0.50 hole to hole, 0.33 copper to the board's edge."""
import math
import os
import subprocess

import numpy as np
import pcbnew
import shapely
from shapely.geometry import LineString, Point
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
RES, X0, W = 0.1, -44.0, 880
CLR, VR = 0.2, 0.3
F, B = pcbnew.F_Cu, pcbnew.B_Cu
XS = X0 + (np.arange(W) + 0.5) * RES
GX, GY = np.meshgrid(XS, XS)


def inside(shape, cnt, val=1):
    """add val to the cells whose centre lies in the shape"""
    if shape.is_empty:
        return
    x0, y0, x1, y1 = shape.bounds
    a, b = max(0, int((x0 - X0) / RES) - 1), min(W, int((x1 - X0) / RES) + 2)
    c, d = max(0, int((y0 - X0) / RES) - 1), min(W, int((y1 - X0) / RES) + 2)
    if a >= b or c >= d:
        return
    shapely.prepare(shape)
    cnt[c:d, a:b] += (shapely.contains_xy(shape, GX[c:d, a:b], GY[c:d, a:b]) * val).astype(cnt.dtype)


def route(c, R, skip=("GND", "VBAT"), wide=None, iters=60, exe=None, work=None, no_via=None):
    """c: routing.C, R: the routing module, wide: {net: track width}"""
    cu, holes = R.copper(c.b)
    wide = wide or {}
    nets = sorted({n for n, l, s in cu if not n.startswith("#")})
    # connected pieces of each net
    jobs = []
    for n in nets:
        if n in skip:
            continue
        it = [(l, s) for m, l, s in cu if m == n]
        par = list(range(len(it)))
        find = lambda i: i if par[i] == i else find(par[i])
        for i in range(len(it)):
            for j in range(i + 1, len(it)):
                if (it[i][0] is None or it[j][0] is None or it[i][0] == it[j][0]) and it[i][1].intersects(it[j][1]):
                    par[find(i)] = find(j)
        # a plated pad is listed on F and B: same place, same piece
        for i in range(len(it)):
            for j in range(i + 1, len(it)):
                if it[i][0] != it[j][0] and any(h.within(it[i][1]) and h.within(it[j][1]) for h in holes if h.intersects(it[i][1])):
                    par[find(i)] = find(j)
        groups = {}
        for i in range(len(it)):
            groups.setdefault(find(i), []).append(it[i])
        if len(groups) > 1:
            jobs.append((n, list(groups.values())))
    hs = sorted({wide.get(n, 0.2) / 2 for n, _ in jobs} | {0.1})
    tot = {(h, l): np.zeros((W, W), np.int16) for h in hs for l in (F, B)}
    totv = np.zeros((W, W), np.int16)
    own = {n: [] for n, _ in jobs}
    for n, l, s in cu:
        for h in hs:
            g = s.buffer(h + CLR - 0.005)
            for L in ((F, B) if l is None else (l,)):
                inside(g, tot[(h, L)])
        inside(s.buffer(VR + CLR), totv)
        if n in own:
            own[n].append((l, s))
    edge = {h: np.zeros((W, W), np.int16) for h in hs}
    for h in hs:
        inside(R.SHAPE.buffer(-(0.33 + h)).difference(R.ANT.buffer(h + 0.02)), edge[h])
    vok = np.zeros((W, W), np.int16)
    pads = [R.pad_poly(p, F) for fp in c.b.GetFootprints() for p in fp.Pads() if p.IsOnLayer(F) and p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]
    inside(R.SHAPE.buffer(-0.65).difference(unary_union([R.ANT.buffer(0.35), R.PAD_S.buffer(0.35)] + [h.buffer(0.67) for h in holes] +
                                                        [p.buffer(0.36) for p in pads if p is not None] + (no_via or []))), vok)
    sens = np.zeros((W, W), np.int16)
    inside(R.PAD_S.buffer(0.35), sens)
    fid = np.zeros((W, W), np.int16)
    for q in R.PL.FID:
        inside(Point(q).buffer(1.15), fid)
    path = os.path.join(work, "grid.bin")
    with open(path, "wb") as f:
        f.write(np.array([W, W, len(jobs), iters], np.int32).tobytes()); f.write(np.array([RES, CLR, VR], np.float32).tobytes())
        for k, (n, groups) in enumerate(jobs):
            h = wide.get(n, 0.2) / 2
            f.write(np.array([k], np.int32).tobytes()); f.write(np.array([h], np.float32).tobytes())
            o = {L: np.zeros((W, W), np.int16) for L in (F, B)}
            ov = np.zeros((W, W), np.int16)
            for l, s in own[n]:
                for L in ((F, B) if l is None else (l,)):
                    inside(s.buffer(h + CLR - 0.005), o[L])
                inside(s.buffer(VR + CLR), ov)
            free = {}
            for L in (F, B):
                m = (tot[(h, L)] - o[L] > 0) | (edge[h] == 0) | (fid > 0 if L == F else False)
                if L == B:
                    m = m | (sens > 0)
                free[L] = m
                f.write(m.astype(np.uint8).tobytes())
            f.write((((totv - ov) > 0) | (vok == 0)).astype(np.uint8).tobytes())
            f.write(np.array([len(groups)], np.int32).tobytes())
            for g in groups:
                cells = []
                for l, s in g:
                    m = np.zeros((W, W), np.int16)
                    q = s.buffer(-0.05)
                    inside(q if not q.is_empty else s, m)
                    for i, L in enumerate((F, B)):
                        if l is None or l == L:
                            cells += [i * W * W + int(v) for v in np.flatnonzero((m > 0) & ~free[L])]
                if not cells:
                    print("no free start cell:", n, [s.centroid.coords[0] for _, s in g][:2])
                cells = sorted(set(cells))
                f.write(np.array([len(cells)] + cells, np.int32).tobytes())
    out = os.path.join(work, "grid.txt")
    print("nets:", " ".join(f"{k}:{n}" for k, (n, g) in enumerate(jobs)), flush=True)
    r = subprocess.run([exe, path, out], capture_output=True, text=True)
    print("\n".join([l for l in r.stdout.split("\n") if "not reachable" in l and "net " in l] + r.stdout.strip().split("\n")[-4:]))
    cnt = [0, 0, 0.0]
    for line in open(out):
        v = [int(x) for x in line.split()]
        n = jobs[v[0]][0]
        w = wide.get(n, 0.2)
        pts = [((i // (W * W)), XS[i % (W * W) % W], XS[i % (W * W) // W]) for i in v[1:]]
        seg = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            if a[0] != b[0]:
                R_seg(c, n, seg, w, cnt)
                c.via(n, (a[1], a[2]), lock=False)
                cnt[1] += 1
                seg = [b]
            else:
                seg.append(b)
        R_seg(c, n, seg, w, cnt)
    print(f"{len(jobs)} nets, {cnt[0]} tracks, {cnt[1]} vias, {cnt[2]:.0f} mm")
    return r.returncode


def R_seg(c, n, seg, w, cnt):
    if len(seg) < 2:
        return
    keep = [seg[0]]
    for a, b, d in zip(seg, seg[1:], seg[2:]):
        if abs((b[1] - a[1]) * (d[2] - b[2]) - (b[2] - a[2]) * (d[1] - b[1])) > 1e-6 or (b[1] - a[1]) * (d[1] - b[1]) + (b[2] - a[2]) * (d[2] - b[2]) < 0:
            keep.append(b)
    keep.append(seg[-1])
    c.track(n, [(p[1], p[2]) for p in keep], w, F if seg[0][0] == 0 else B, lock=False)
    cnt[0] += len(keep) - 1
    cnt[2] += sum(math.dist(a[1:], b[1:]) for a, b in zip(keep, keep[1:]))
