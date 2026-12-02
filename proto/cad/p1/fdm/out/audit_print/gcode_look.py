"""A-print audit: read the kept G-code of the three sliced files at the doubtful places.

    python3 fdm/out/audit_print/gcode_look.py
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
import trimesh
from shapely.geometry import LineString, Point
from shapely.ops import unary_union

STL = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "..", "..", "build_proto", "stl"))
GC = os.path.join(HERE, "gcode")


def moves(path):
    """(z, type, x0, y0, x1, y1, extruding) for every G1 move."""
    z = 0.0; x = y = 0.0; typ = None
    for line in open(path, errors="replace"):
        if line.startswith(";TYPE:"):
            typ = line[6:].strip(); continue
        if line.startswith(";Z:"):
            z = float(line[3:]); continue
        if not (line.startswith("G1 ") or line.startswith("G0 ")):
            continue
        mx = re.search(r"X([-\d.]+)", line); my = re.search(r"Y([-\d.]+)", line); me = re.search(r"E([-\d.]+)", line)
        nx = float(mx.group(1)) if mx else x; ny = float(my.group(1)) if my else y
        e = float(me.group(1)) if me else 0.0
        if (nx, ny) != (x, y):
            yield z, typ, x, y, nx, ny, e > 0
        x, y = nx, ny


def offset(stl):
    m = trimesh.load(os.path.join(STL, stl), force="mesh")
    lo, hi = m.bounds
    return (lo[0] + hi[0]) / 2.0 - 175.0, (lo[1] + hi[1]) / 2.0 - 175.0


def near(stl, gname, pts, rad, zs):
    ox, oy = offset(stl)
    out = {}
    for z, typ, x0, y0, x1, y1, ext in moves(os.path.join(GC, gname)):
        zr = round(z, 2)
        if zr not in zs:
            continue
        seg = LineString([(x0 + ox, y0 + oy), (x1 + ox, y1 + oy)])
        for i, p in enumerate(pts):
            if seg.distance(Point(p)) <= rad:
                out.setdefault((zr, i), []).append((typ, ext, seg))
    return out


if __name__ == "__main__":
    # 1. cartridge cap: the three ear-support foot strips (centres from sup_audit) and the cap's top face under them
    pts = [(23.4, 27.9), (-35.9, 6.3), (12.5, -34.3)]
    r = near("07_M-C01_cartridge-cap.stl", "07_M-C01_cartridge-cap_plain.gcode", pts, 1.0, {14.2, 14.4, 14.6, 14.8, 15.0})
    for (z, i), L in sorted(r.items()):
        ex = [t for t, e, s in L if e]
        print("cap ear %d, layer top z %.1f: %d extruding moves within 1.0 of the foot centre, types %s" % (i, z, len(ex), sorted(set(ex))))
    # 2. filter frame: the spoke support's fin ends against the wall at r 64.4 (z 10.0 layer), gap between extrusion centre lines
    ox, oy = offset("10_M-C10_filter-frame.stl")
    L10 = [(typ, LineString([(x0 + ox, y0 + oy), (x1 + ox, y1 + oy)])) for z, typ, x0, y0, x1, y1, ext in
           moves(os.path.join(GC, "10_M-C10_filter-frame_plain.gcode")) if round(z, 2) == 10.0 and ext]
    for ang in (5.0, 125.0, 245.0):
        c = (63.9 * math.cos(math.radians(ang)), 63.9 * math.sin(math.radians(ang)))
        segs = [(t, s) for t, s in L10 if s.distance(Point(c)) < 4.0]
        inner = [s for t, s in segs if s.length > 0 and math.hypot(*s.interpolate(0.5, normalized=True).coords[0]) > 64.3]
        fins = [s for t, s in segs if math.hypot(*s.interpolate(0.5, normalized=True).coords[0]) < 64.25]
        if inner and fins:
            d = min(f.distance(w) for f in fins for w in inner)
            print("frame at %.0f deg, layer z 10.0: %d wall moves, %d fin moves; least centre-line distance fin to wall %.3f (lines 0.45 wide: they touch below 0.45)"
                  % (ang, len(inner), len(fins), d))
        else:
            print("frame at %.0f deg: wall moves %d, fin moves %d" % (ang, len(inner), len(fins)))
    # 3. lower drum: travel moves over air and bridge lines in the deck layers z 10.0 to 11.0
    from fdm.printcheck import layers_of
    m = trimesh.load(os.path.join(STL, "12_M-FW01_lower-drum.stl"), force="mesh"); m.merge_vertices()
    _, P, _ = layers_of(m, 0.2)
    ox, oy = offset("12_M-FW01_lower-drum.stl")
    stats = {}
    BEL = {}
    for z, typ, x0, y0, x1, y1, ext in moves(os.path.join(GC, "12_M-FW01_lower-drum_plain.gcode")):
        zr = round(z, 2)
        if zr < 9.99 or zr > 11.01 or not ext:
            continue
        k = int(round(zr / 0.2)) - 1
        if k not in BEL:
            BEL[k] = unary_union([P[k - 1], P[k - 2]]).buffer(0.25)
        below = BEL[k]
        s = LineString([(x0 + ox, y0 + oy), (x1 + ox, y1 + oy)])
        free = s.difference(below)
        st = stats.setdefault((zr, typ), [0, 0.0, 0.0])
        st[0] += 1; st[1] += s.length
        fl = max([g.length for g in getattr(free, "geoms", [free])] or [0.0]) if not free.is_empty else 0.0
        st[2] = max(st[2], fl)
    for (zr, typ), (n, L, fmax) in sorted(stats.items()):
        print("drum layer top z %.1f %-24s moves %5d, length %7.0f mm, longest stretch with no material in the two layers under it %.1f mm" % (zr, typ, n, L, fmax))
