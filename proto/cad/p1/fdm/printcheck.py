"""Can this STL be printed as it lies, with the slicer's supports OFF?  (printed test version of P1: FDM, PLA, 0.4 nozzle)

    python3 fdm/printcheck.py FILE.stl [FILE2.stl ...] [--layer 0.2] [--bed 350] [--png DIR] [--json OUT.json] [--quiet]

The STL must be in its print position: bed at z = 0, one part (with its designed supports) per file.
The file is cut into layers (mid-plane of every layer) and each layer is compared with the one below:

  mesh       closed, consistent, positive volume; number of separate bodies; size; lowest point at z 0; fits the bed
  first      area that lies on the bed (mm2)
  ledge      material that hangs out over the layer below by more than the 45 degree rule allows (one layer height + 0.05) and
             is held on ONE side only. Allowed reach beyond the rule: LEDGE_MAX (0.6 mm), in one layer
  slope      the same place hangs out over the rule in 3 or more layers running: a face flatter than about 50 degrees from
             the vertical. Never allowed (reshape it to 45 degrees or put a designed support under it)
  bridge     material with nothing under it that is held on two or more sides. Allowed span: BRIDGE_MAX (10 mm)
  island     material that starts in mid-air (no connection to the layer below at all): never allowed
  on-gap     material that has nothing in the layer below but lies over material TWO layers below: a face resting on a
             designed support with the one-layer gap. Allowed; its area is reported
  thin       plan area narrower than 0.40 mm (the nozzle cannot draw it) in mm2, summed over the layers: reported
  fused      gaps narrower than 0.25 mm between walls in one layer (they print as one): reported in mm2 summed over the layers

Exit code 1 if any file FAILS (mesh fault, island, ledge or bridge over its limit). The lists name the layer height z,
the place (x, y of the worst point) and the size, so that each can be found and looked at (--png draws the failed layers).
"""
import json
import math
import os
import sys

import numpy as np
import shapely
from shapely.geometry import MultiPolygon, Point, Polygon
from shapely.ops import unary_union

LEDGE_MAX = 0.6      # mm an unsupported ledge may reach beyond the 45 degree rule
BRIDGE_MAX = 10.0    # mm free span of a bridge
RULE_TOL = 0.05      # mm tolerance on the 45 degree rule (facets)
MIN_AREA = 0.04      # mm2: smaller unsupported specks are ignored
SLIVER = 0.015       # mm: unsupported strips narrower than 2 x this are ignored (facets of round faces at 45 degrees)
SLOPE_RUN = 3        # layers running in which one place may not hang out over the rule


def _polys(g):
    if g is None or g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    if isinstance(g, MultiPolygon):
        return list(g.geoms)
    return [p for p in getattr(g, "geoms", []) if isinstance(p, Polygon)]


def _clean(g, r=SLIVER):
    if g is None or g.is_empty:
        return g
    return g.buffer(-r).buffer(r)


def layers_of(mesh, h):
    """Plan polygon of every layer (cut at the layer's middle), as shapely geometry in the STL's x, y."""
    import trimesh
    zmax = mesh.bounds[1][2]
    n = max(1, int(math.ceil((zmax - 1e-6) / h)))
    heights = [(k + 0.5) * h for k in range(n)]
    out = []
    lines = trimesh.intersections.mesh_multiplane(mesh, plane_origin=[0, 0, 0], plane_normal=[0, 0, 1], heights=heights)
    segs_all, to3d, _ = lines
    for segs in segs_all:
        if segs is None or len(segs) == 0:
            out.append(Polygon())
            continue
        # the segments are in the plane's 2D frame = the STL's x, y. build_area fills the closed loops by nesting (a loop inside
        # an odd number of loops is a hole); collinear points of the fine facets are dropped (2 micron)
        ml = shapely.multilinestrings(np.asarray(segs).reshape(-1, 2, 2))
        merged = shapely.line_merge(shapely.unary_union(shapely.set_precision(ml, 1e-5)))
        res = shapely.build_area(merged)
        if res is None or res.is_empty:
            out.append(Polygon())
            continue
        res = res.simplify(0.004, preserve_topology=True)
        out.append(res if res.is_valid else res.buffer(0))
    return heights, out, to3d


def deepest(c, S, cache):
    """(distance, point) of the place in c that is farthest from the supported region S of the same layer. c is known not to lie
    within LEDGE_MAX of S. The distance is bracketed with buffers of S that are made once a layer (cache), then refined."""
    if S is None or S.is_empty:
        return float("inf"), c.representative_point()
    lo, hi = LEDGE_MAX, None
    for r in (1.2, 2.5, 5.0, 10.0, 20.0, 40.0, 80.0):
        if r not in cache:
            cache[r] = S.buffer(r)
        if cache[r].covers(c):
            hi = r
            break
        lo = r
    if hi is None:
        return 80.0, c.representative_point()
    x0, y0, x1, y1 = c.bounds

    def left(rad):
        Sl = shapely.clip_by_rect(S, x0 - rad - 0.5, y0 - rad - 0.5, x1 + rad + 0.5, y1 + rad + 0.5)
        return c if Sl.is_empty else c.difference(Sl.buffer(rad))
    for _ in range(6):
        mid = 0.5 * (lo + hi)
        if left(mid).is_empty:
            hi = mid
        else:
            lo = mid
    rest = left(max(lo - 1e-3, 0.0))
    p = rest.representative_point() if not rest.is_empty else c.representative_point()
    return hi, p


def held(c, S, pk, p, D):
    """How the unsupported patch c is held at its worst point p (distance D from the supported region S of the layer):
    returns (anchored length of c's edge, span) where span is the free length of the bridge through p (from the nearest
    support, through p, on to the support on the far side), or None if there is no material path to a support on the far
    side (then the patch is a ledge held on one side)."""
    from shapely.geometry import LineString
    from shapely.ops import nearest_points
    if S is None or S.is_empty:
        return 0.0, None
    a = c.boundary.intersection(S.buffer(0.06))
    alen = 0.0 if a.is_empty else a.length
    q = nearest_points(S, p)[0]
    ux, uy = p.x - q.x, p.y - q.y
    n = math.hypot(ux, uy)
    if n < 1e-6:
        return alen, None
    ux, uy = ux / n, uy / n
    far = Point(p.x + ux * 3 * BRIDGE_MAX, p.y + uy * 3 * BRIDGE_MAX)
    hit = LineString([p, far]).intersection(S)
    if hit.is_empty:
        return alen, None
    h = nearest_points(hit, p)[0]
    seg = LineString([p, h])
    if seg.length > 1e-6 and seg.difference(pk.buffer(0.05)).length > 0.05:
        return alen, None            # the way to the far support leaves the material
    return alen, D + p.distance(h)


def check(path, h=0.2, bed=350.0, png=None, quiet=False):
    import trimesh
    R = dict(file=os.path.basename(path), layer=h, faults=[], notes=[], rows=[])
    m = trimesh.load(path, force="mesh")
    m.merge_vertices()
    bodies = m.split(only_watertight=False)
    lo, hi = m.bounds
    size = hi - lo
    R.update(triangles=int(len(m.faces)), bodies=int(len(bodies)), volume_cm3=round(float(m.volume) / 1000.0, 3),
             size=[round(float(v), 2) for v in size], zmin=round(float(lo[2]), 4),
             centre_xy=[round(float((lo[i] + hi[i]) / 2), 2) for i in (0, 1)])
    if not m.is_watertight:
        R["faults"].append("mesh is not closed (open edges)")
    if not m.is_winding_consistent:
        R["faults"].append("mesh faces are not consistently oriented")
    if any(not b.is_watertight or b.volume <= 0 for b in bodies):
        R["faults"].append("a body of the mesh is open or inside out")
    if abs(lo[2]) > 0.002:
        R["faults"].append("lowest point is at z %.3f, not on the bed (z 0)" % lo[2])
    if size[0] > bed - 10 or size[1] > bed - 10:
        R["faults"].append("%.1f x %.1f does not fit a %g mm bed with 5 mm margin a side" % (size[0], size[1], bed))
    heights, P, _ = layers_of(m, h)
    R["layers"] = len(P)
    R["first_layer_mm2"] = round(P[0].area, 1) if P else 0.0
    if P and P[0].area < 20.0:
        R["notes"].append("only %.1f mm2 on the bed: use a brim" % P[0].area)
    d = h + RULE_TOL
    thin = fused = gap_area = 0.0
    worst_ledge = worst_bridge = worst_slope = 0.0
    bad_layers = []
    run_prev = []        # (geometry, run length) of the small ledges of the layer below
    for k in range(len(P)):
        pk = P[k]
        if pk.is_empty:
            if k < len(P) - 1 and not unary_union(P[k + 1:]).is_empty:
                pass   # an empty layer between material: the layers above are judged below (island or on-gap)
            continue
        thin += pk.difference(pk.buffer(-0.2).buffer(0.2, join_style="mitre", mitre_limit=8.0)).area
        fused += pk.buffer(0.125).buffer(-0.125).difference(pk).area
        if k == 0:
            continue
        prev = P[k - 1]
        prev2 = P[k - 2] if k >= 2 else Polygon()
        run_now = []
        prev_b = prev.buffer(d) if not prev.is_empty else Polygon()
        direct = pk.intersection(prev_b) if not prev.is_empty else Polygon()               # carried by the layer below (45 degree rule)
        G = Polygon()
        if not prev2.is_empty:                                                             # carried through the one-layer gap of a designed support
            G = pk.intersection(prev2.buffer(d)).difference(prev_b)
            G = _clean(G, 0.05)
            if G is None:
                G = Polygon()
        S = unary_union([g for g in (direct, G) if g is not None and not g.is_empty]) if (not direct.is_empty or not G.is_empty) else Polygon()
        if not G.is_empty:
            gap_area += G.area
            c0 = G.centroid
            R["rows"].append(dict(z=round(heights[k] - h / 2, 3), kind="on-gap", size=round(G.area, 2), x=round(c0.x, 2), y=round(c0.y, 2), ok=True))
        U = _clean(pk.difference(S.buffer(0.001)) if not S.is_empty else pk)
        if U is None or U.is_empty:
            run_prev = run_now
            continue
        scache = {}
        S06 = S.buffer(LEDGE_MAX) if not S.is_empty else None              # everything within one allowed ledge of held material
        S03 = S.buffer(0.3) if not S.is_empty else None
        for c in _polys(U):
            if c.area < MIN_AREA:
                continue
            if S06 is not None and S06.covers(c):                          # a small patch: within the ledge limit of held material everywhere
                in03 = S03.covers(c)
                x0, y0, x1, y1 = c.bounds
                Sl = shapely.clip_by_rect(S, x0 - 2.0, y0 - 2.0, x1 + 2.0, y1 + 2.0)
                pkl = shapely.clip_by_rect(pk, x0 - 2.0, y0 - 2.0, x1 + 2.0, y1 + 2.0)
                rest = c if (in03 or Sl.is_empty) else c.difference(Sl.buffer(0.3))
                p = (rest if not rest.is_empty else c).representative_point()
                Dp = p.distance(Sl) if not Sl.is_empty else 0.0
                alen, span = held(c, Sl, pkl, p, Dp)
                if span is not None:                                       # held on two sides: a short bridge (2 x the ledge limit at most)
                    kind, sz, ok = "bridge", round(span, 2), True
                    worst_bridge = max(worst_bridge, sz)
                else:
                    kind, sz, ok = "ledge", (0.3 if in03 else LEDGE_MAX), True
                    worst_ledge = max(worst_ledge, sz)
                    run = 1 + max([n for g, n in run_prev if g.distance(c) <= 0.6] or [0])
                    run_now.append((c, run))
                    if run >= SLOPE_RUN:
                        kind, ok = "slope", False
                        sz = round(math.degrees(math.atan((d + sz) / h)), 1)
                        worst_slope = max(worst_slope, sz)
                R["rows"].append(dict(z=round(heights[k] - h / 2, 3), kind=kind, size=sz, area=round(c.area, 2), x=round(p.x, 2), y=round(p.y, 2), ok=ok))
                if not ok:
                    bad_layers.append(k)
                continue
            D, p = deepest(c, S, scache)
            x0, y0, x1, y1 = c.bounds                                  # how it is held: judged in its own neighbourhood (everything that can hold
            m_ = 2.0 + (0.0 if math.isinf(D) else D)                    # it touches it; the far side of a bridge lies inside its box)
            Sl = shapely.clip_by_rect(S, x0 - m_, y0 - m_, x1 + m_, y1 + m_) if not S.is_empty else S
            pkl = shapely.clip_by_rect(pk, x0 - m_, y0 - m_, x1 + m_, y1 + m_)
            alen, span = held(c, Sl, pkl, p, D)
            if alen <= 0.0 or math.isinf(D):
                kind, sz, ok = "island", round(c.area, 2), False
            elif span is not None:
                kind, sz = "bridge", round(span, 2)
                ok = sz <= BRIDGE_MAX
                worst_bridge = max(worst_bridge, sz)
            else:
                kind, sz = "ledge", round(D, 3)
                ok = sz <= LEDGE_MAX
                worst_ledge = max(worst_ledge, sz)
                run = 1 + max([n for g, n in run_prev if g.distance(c) <= 0.6] or [0])
                run_now.append((c, run))
                if ok and run >= SLOPE_RUN:
                    kind, ok = "slope", False
                    sz = round(math.degrees(math.atan((d + D) / h)), 1)       # degrees from the vertical
                    worst_slope = max(worst_slope, sz)
            R["rows"].append(dict(z=round(heights[k] - h / 2, 3), kind=kind, size=sz, area=round(c.area, 2), x=round(p.x, 2), y=round(p.y, 2), ok=ok))
            if not ok:
                bad_layers.append(k)
        run_prev = run_now
    R.update(worst_slope=worst_slope, thin_mm2=round(thin, 2), fused_mm2=round(fused, 2), on_gap_mm2=round(gap_area, 1), worst_ledge=round(worst_ledge, 2), worst_bridge=round(worst_bridge, 2))
    bad = [r for r in R["rows"] if not r["ok"]]
    for kind in ("island", "ledge", "bridge", "slope"):
        n = sum(1 for r in bad if r["kind"] == kind)
        if n:
            w = max((r for r in bad if r["kind"] == kind), key=lambda r: r["size"])
            zs = sorted(r["z"] for r in bad if r["kind"] == kind)
            R["faults"].append("%d %s place(s) over the limit (z %.2f to %.2f); worst %s %.2f at z %.2f, x %.1f, y %.1f"
                               % (n, kind, zs[0], zs[-1], {"island": "area mm2", "slope": "deg from vertical"}.get(kind, "mm"), w["size"], w["z"], w["x"], w["y"]))
    R["ok"] = not R["faults"]
    if png and bad_layers:
        _draw(path, P, heights, h, sorted(set(bad_layers))[:6], R, png)
    if not quiet:
        report(R)
    return R


def _draw(path, P, heights, h, ks, R, png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(png, exist_ok=True)
    for k in ks:
        fig, ax = plt.subplots(figsize=(8, 8))
        for g, col, a in ((P[k - 1], "0.75", 1.0), (P[k], "tab:blue", 0.35)):
            for p in _polys(g):
                xs, ys = p.exterior.xy
                ax.fill(xs, ys, color=col, alpha=a, lw=0)
                for i in p.interiors:
                    xs, ys = i.xy
                    ax.fill(xs, ys, color="white", lw=0)
        for r in R["rows"]:
            if not r["ok"] and abs(r["z"] - (heights[k] - h / 2)) < 1e-6:
                ax.plot([r["x"]], [r["y"]], "rx", ms=12, mew=2)
                ax.annotate("%s %.2f" % (r["kind"], r["size"]), (r["x"], r["y"]), color="red")
        ax.set_aspect("equal")
        ax.set_title("%s  layer at z %.2f (grey: the layer below; blue: this layer; x: fault)" % (R["file"], heights[k] - h / 2), fontsize=9)
        fig.savefig(os.path.join(png, "%s_z%05.2f.png" % (os.path.splitext(R["file"])[0], heights[k] - h / 2)), dpi=110)
        plt.close(fig)


def report(R):
    print("%s: %s" % (R["file"], "ok" if R["ok"] else "FAILED"))
    print("  mesh %d triangles, %d body(ies), %.2f cm3, size %.1f x %.1f x %.1f, lowest z %.3f, %d layers of %.2f, on the bed %.0f mm2"
          % (R["triangles"], R["bodies"], R["volume_cm3"], *R["size"], R["zmin"], R["layers"], R["layer"], R["first_layer_mm2"]))
    print("  worst ledge %.2f mm (limit %.1f beyond the 45 deg rule), worst bridge %.2f mm (limit %.0f), steepest slope %s, on designed supports %.0f mm2, "
          "thinner than the nozzle %.1f mm2, fused gaps %.1f mm2" % (R["worst_ledge"], LEDGE_MAX, R["worst_bridge"], BRIDGE_MAX,
                                                               ("%.0f deg from vertical" % R["worst_slope"]) if R["worst_slope"] else "within the rule", R["on_gap_mm2"], R["thin_mm2"], R["fused_mm2"]))
    for f in R["faults"]:
        print("  FAULT: " + f)
    for n in R["notes"]:
        print("  note: " + n)
    rows = [r for r in R["rows"] if r["kind"] in ("bridge", "ledge", "island", "slope") and (not r["ok"] or r["size"] >= 0.3)]
    rows.sort(key=lambda r: (r["ok"], -r["size"]))
    for r in rows[:12]:
        print("    %-6s %6.2f %s at z %6.2f  x %7.2f  y %7.2f  %s" % (r["kind"], r["size"], {"island": "mm2", "slope": "deg"}.get(r["kind"], "mm "), r["z"], r["x"], r["y"], "" if r["ok"] else "OVER THE LIMIT"))
    if len(rows) > 12:
        print("    ... %d more places (all in the --json file)" % (len(rows) - 12))


def main(argv):
    a = list(argv)
    def opt(name, default, cast=float):
        if name in a:
            i = a.index(name)
            v = cast(a[i + 1])
            del a[i:i + 2]
            return v
        return default
    h = opt("--layer", 0.2)
    bed = opt("--bed", 350.0)
    png = opt("--png", None, str)
    js = opt("--json", None, str)
    quiet = "--quiet" in a
    files = [x for x in a if not x.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    res = [check(f, h=h, bed=bed, png=png, quiet=quiet) for f in files]
    if js:
        json.dump(res, open(js, "w"), indent=1)
    bad = [r["file"] for r in res if not r["ok"]]
    print("printcheck: %d file(s), %d FAILED%s" % (len(res), len(bad), (": " + ", ".join(bad)) if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
