"""P-rim check, scratch: the dome's STL in print position: bodies, the web's gaps to the dome in a section, contact length,
and where printcheck's 'thin' and 'fused' areas lie (all STL files of the package). Own code; uses printcheck.layers_of only."""
import os
import sys
from math import pi, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import numpy as np  # noqa: E402
import trimesh  # noqa: E402
from shapely.geometry import LineString, MultiLineString, Polygon, box as sbox  # noqa: E402
from shapely.ops import polygonize, unary_union  # noqa: E402

STL = os.path.join(P1, "fdm", "out", "stl")


def sect_xz(mesh, y=0.0):
    segs = trimesh.intersections.mesh_plane(mesh, plane_normal=[0, 1, 0], plane_origin=[0, y, 0])
    lines = [((a[0], a[2]), (b[0], b[2])) for a, b in segs]
    polys = list(polygonize(unary_union(MultiLineString(lines))))
    res = Polygon()
    for p in sorted(polys, key=lambda p: -p.area):
        res = res.symmetric_difference(p)
    return res.buffer(0)


def intervals(g, line):
    x = g.intersection(line)
    out = []
    for s in getattr(x, "geoms", [x]):
        if not s.is_empty and s.length > 0:
            c = list(s.coords)
            out.append((min(p[0] for p in c), max(p[0] for p in c), min(p[1] for p in c), max(p[1] for p in c)))
    return sorted(out)


if "--dome" in sys.argv or len(sys.argv) == 1:
    m = trimesh.load(os.path.join(STL, "M-D01_dome.stl"), force="mesh")
    m.merge_vertices()
    bodies = m.split(only_watertight=False)
    print("dome STL: %d bodies" % len(bodies))
    for b in sorted(bodies, key=lambda b: -b.volume):
        lo, hi = b.bounds
        print("  body vol %.2f cm3 watertight %s x %.2f..%.2f z %.3f..%.3f" % (b.volume / 1000, b.is_watertight, lo[0], hi[0], lo[2], hi[2]))
    dome_b = max(bodies, key=lambda b: b.bounds[1][0] - b.bounds[0][0])
    web_b = [b for b in bodies if b is not dome_b]
    web = trimesh.util.concatenate(web_b) if web_b else None
    D = sect_xz(dome_b)
    W = sect_xz(web)
    D = D.intersection(sbox(0, -1, 200, 100))
    W = W.intersection(sbox(0, -1, 200, 100))
    print("section y 0, x > 0: dome/web distance %.3f" % D.distance(W))
    # every vertical strip of the web (rings): top z, and the dome's underside above it
    rows = []
    for x in np.arange(30.0, 80.0, 0.05):
        v = LineString([(x, -1), (x, 100)])
        wi = intervals(W, v)
        if not wi:
            continue
        wt = max(i[3] for i in wi)
        di = [i for i in intervals(D, v) if i[2] > wt - 0.01]
        if not di:
            rows.append((x, wt, None))
            continue
        rows.append((x, wt, min(i[2] for i in di) - wt))
    gaps = [g for _, _, g in rows if g is not None]
    nohit = [x for x, _, g in rows if g is None]
    print("web strips sampled %d: gap web top -> dome above: min %.3f max %.3f; strips with nothing above: %s" % (len(rows), min(gaps), max(gaps), (min(nohit), max(nohit)) if nohit else "-"))
    hist = {}
    for g in gaps:
        k = round(g, 1)
        hist[k] = hist.get(k, 0) + 1
    print("  gap histogram (0.1 bins):", sorted(hist.items()))
    # side by side: horizontal gaps between web and dome in each layer
    worst = (9, None)
    for z in np.arange(0.1, 70.0, 0.2):
        h = LineString([(0, z), (200, z)])
        wi, di = intervals(W, h), intervals(D, h)
        for a in wi:
            for b in di:
                g = max(b[0] - a[1], a[0] - b[1])
                if g < worst[0]:
                    worst = (g, (round(z, 2), a, b))
    print("least horizontal gap web/dome in one layer: %.3f at %s" % worst)
    # rings and their tops
    ring_x = []
    z = 40.0
    for a in intervals(W, LineString([(0, z), (200, z)])):
        ring_x.append((round(a[0], 2), round(a[1], 2)))
    print("web at z 40 (x > 0): %d strips: %s" % (len(ring_x), ring_x))
    for zz in (5.0, 20.0, 55.0, 60.0, 63.0, 66.0):
        print("  web at z %.0f: %d strips, dome %s" % (zz, len(intervals(W, LineString([(0, zz), (200, zz)]))),
                                                     [(round(a[0], 2), round(a[1], 2)) for a in intervals(D, LineString([(0, zz), (200, zz)]))]))
    # contact length: rings whose top has dome 0.2 above (whole circle)
    L = 0.0
    for a in intervals(W, LineString([(0, 62.0), (200, 62.0)])):
        pass
    tops = {}
    for x, wt, g in rows:
        if g is not None and g < 0.45:
            tops.setdefault(round(wt, 1), []).append(x)
    clen = sum(2 * pi * (sum(xs) / len(xs)) * 0.05 * len(xs) for xs in tops.values())
    print("web top area under the dome with a gap < 0.45: %.0f mm2 (est. from the section, revolved)" % clen)
    # tabs: anything of the web inside r 45
    print("web inside x 45 at z 1..9:", [(round(a[0], 2), round(a[1], 2), round(a[2], 2), round(a[3], 2)) for a in intervals(W, LineString([(0, 4.0), (60, 4.0)]))])
    np.save(os.path.join(HERE, "dome_sect_rows.npy"), np.array([(x, wt, -1 if g is None else g) for x, wt, g in rows]))

if "--layers" in sys.argv:
    from fdm.printcheck import layers_of
    for f in sys.argv[sys.argv.index("--layers") + 1:]:
        m = trimesh.load(os.path.join(STL, f), force="mesh")
        m.merge_vertices()
        hs, P, _ = layers_of(m, 0.2)
        thin, fused = [], []
        for z, pk in zip(hs, P):
            if pk.is_empty:
                continue
            t = pk.difference(pk.buffer(-0.2).buffer(0.2, join_style="mitre", mitre_limit=8.0))
            fu = pk.buffer(0.125).buffer(-0.125).difference(pk)
            if t.area > 0.05:
                c = t.centroid
                thin.append((round(z, 2), round(t.area, 2), round(c.x, 1), round(c.y, 1), round(sqrt(c.x ** 2 + c.y ** 2), 1)))
            if fu.area > 0.05:
                c = fu.centroid
                fused.append((round(z, 2), round(fu.area, 2), round(c.x, 1), round(c.y, 1), round(sqrt(c.x ** 2 + c.y ** 2), 1)))
        print("%s: thin in %d layers, total %.1f mm2; fused in %d layers, total %.1f mm2" % (f, len(thin), sum(t[1] for t in thin), len(fused), sum(t[1] for t in fused)))
        for name, L in (("thin", thin), ("fused", fused)):
            for r in sorted(L, key=lambda r: -r[1])[:8]:
                print("   %-5s z %6.2f area %7.2f centroid x %7.1f y %7.1f r %6.1f" % ((name,) + r))
            zs = [r[0] for r in L]
            if zs:
                print("   %s z range %.2f..%.2f" % (name, min(zs), max(zs)))
