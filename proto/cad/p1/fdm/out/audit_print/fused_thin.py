"""A-print audit: where are printcheck's 'fused' (gaps under 0.25 that print as one) and 'thin' (under 0.40) areas, and
between which bodies (part / support).  Also draws each file from above and below (part grey, supports orange).

    python3 fdm/out/audit_print/fused_thin.py STL [STL ...] [--draw]
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import numpy as np
import trimesh
from shapely.geometry import Polygon
from shapely.ops import unary_union
from fdm.printcheck import layers_of, _polys

H = 0.2


class Tess:
    def __init__(self, m):
        self.m = m

    def tessellate(self, tol, ang):
        class P:
            __slots__ = ("x", "y", "z")
        vs = []
        for v in self.m.vertices:
            p = P(); p.x, p.y, p.z = float(v[0]), float(v[1]), float(v[2]); vs.append(p)
        return vs, [tuple(int(i) for i in f) for f in self.m.faces]


def pick(P, k, n):
    return P[k] if k < len(P) else Polygon()


def run(path, draw=False):
    m = trimesh.load(path, force="mesh")
    m.merge_vertices()
    bodies = sorted(m.split(only_watertight=False), key=lambda b: -abs(b.volume))
    part, sups = bodies[0], bodies[1:]
    name = os.path.splitext(os.path.basename(path))[0]
    if draw:
        import renders_simple as rs
        items = [(Tess(part), (0.62, 0.64, 0.67, 1.0))] + [(Tess(s), (0.93, 0.55, 0.13, 1.0)) for s in sups]
        od = os.path.join(HERE, "png")
        os.makedirs(od, exist_ok=True)
        rs.draw(items, os.path.join(od, name + "_above.png"), 35, -60, name + " as printed, from above (grey part, orange support)")
        rs.draw(items, os.path.join(od, name + "_below.png"), -35, -60, name + " as printed, from below (bed side)", light_from=[0.3, -0.4, -0.85])
    _, PP, _ = layers_of(part, H)
    PS = []
    for s in sups:
        _, L, _ = layers_of(s, H)
        PS.append(L)
    n = int(math.ceil((m.bounds[1][2] - 1e-6) / H))
    out = dict(file=os.path.basename(path), fused=dict(part_part=0.0, part_sup=0.0, sup_sup=0.0), thin=dict(part=0.0, sup=0.0),
               part_sup_places=[], thin_part_places=[], part_part_places=[])
    for k in range(n):
        pp = pick(PP, k, n)
        ss = [pick(L, k, n) for L in PS]
        ss = [g for g in ss if not g.is_empty]
        sp = unary_union(ss) if ss else Polygon()
        allg = unary_union([g for g in [pp, sp] if not g.is_empty]) if (not pp.is_empty or not sp.is_empty) else Polygon()
        if allg.is_empty:
            continue
        F = allg.buffer(0.125).buffer(-0.125).difference(allg)
        for c in _polys(F):
            if c.area < 0.01:
                continue
            dp = c.distance(pp) if not pp.is_empty else 9
            ds = c.distance(sp) if not sp.is_empty else 9
            # which sides: touches part and support
            tp = (not pp.is_empty) and c.buffer(0.02).intersection(pp).area > 1e-4
            tsup = (not sp.is_empty) and c.buffer(0.02).intersection(sp).area > 1e-4
            if tp and tsup:
                key = "part_sup"
            elif tp:
                key = "part_part"
            else:
                key = "sup_sup"
            out["fused"][key] += c.area
            q = c.representative_point()
            row = (round(k * H + H / 2, 1), round(math.hypot(q.x, q.y), 2), round(math.degrees(math.atan2(q.y, q.x)) % 360, 1), round(c.area, 3))
            if key == "part_sup":
                out["part_sup_places"].append(row)
            elif key == "part_part":
                out["part_part_places"].append(row)
        for g, key in ((pp, "part"), (sp, "sup")):
            if g.is_empty:
                continue
            T = g.difference(g.buffer(-0.2).buffer(0.2, join_style="mitre", mitre_limit=8.0))
            out["thin"][key] += T.area
            if key == "part":
                for c in _polys(T):
                    if c.area > 0.3:
                        q = c.representative_point()
                        out["thin_part_places"].append((round(k * H + H / 2, 1), round(math.hypot(q.x, q.y), 2),
                                                        round(math.degrees(math.atan2(q.y, q.x)) % 360, 1), round(c.area, 2)))
    for k2 in out["fused"]:
        out["fused"][k2] = round(out["fused"][k2], 2)
    for k2 in out["thin"]:
        out["thin"][k2] = round(out["thin"][k2], 2)
    ps = out["part_sup_places"]
    print(out["file"], json.dumps(out["fused"]), "thin", json.dumps(out["thin"]))
    def summ(rows, label):
        if not rows:
            return
        rows = sorted(rows, key=lambda r: -r[3])
        zs = [r[0] for r in rows]
        print("   %s: %d places, z %.1f to %.1f, r %.1f to %.1f; largest: %s" % (label, len(rows), min(zs), max(zs),
              min(r[1] for r in rows), max(r[1] for r in rows), rows[:6]))
    summ(ps, "part-support fused")
    summ(out["part_part_places"], "part-part fused")
    summ(out["thin_part_places"], "part thin")
    sys.stdout.flush()
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    draw = "--draw" in a
    files = [x for x in a if not x.startswith("--")]
    res = [run(f, draw) for f in files]
    json.dump(res, open(os.path.join(HERE, "fused_thin.json"), "w"), indent=1)
