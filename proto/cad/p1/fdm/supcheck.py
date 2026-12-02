"""Designed supports checked body by body (lead's tool, from the print audit's sup_audit.py, finding A-print-8).

printcheck slices all bodies of a file as one, so a support that is fused to the part passes it. This tool takes the
bodies apart: the largest by volume is the part, the others are support pieces (and one-layer bed ears).

    python3 fdm/supcheck.py FILE.stl [FILE.stl ...] [--brim MM] [--json OUT]

Per support piece, layer by layer (0.2, cut at the layer's mid-plane as printcheck does):
  plan gap     smallest distance to the part in any layer both have material in            fault under PLAN_MIN
  on the part  area of the part lying directly on the piece's top (no empty layer)          fault over DIRECT_MAX
  foot on part area of the piece's foot lying directly on the part (no empty layer)         fault over DIRECT_MAX
  thin walls   a wall of the piece under THIN_W wide (one line) that rises more than THIN_TALL with
               nothing tying it to another wall (a 0.5 fin taller than 40 mm must be tied)   fault
Part: its own area on the bed, with every piece that touches it in the first layer (bed ears) counted in:
  bed hold     under HOLD_MIN with no brim asked, for a part taller than HOLD_TALL          fault
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import trimesh  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402
from shapely.ops import nearest_points  # noqa: E402

try:
    from fdm.printcheck import layers_of
except ImportError:                                             # run as a script from fdm/
    from printcheck import layers_of

H = 0.2
PLAN_MIN = 0.25          # rule 0.30 in plan; 0.05 for the tessellation
DIRECT_MAX = 1.0         # mm2 a piece
THIN_W = 0.7             # a wall narrower than this is one line
THIN_TALL = 40.0         # mm of untied height allowed
HOLD_MIN = 300.0         # mm2 on the bed
HOLD_TALL = 15.0         # mm: lower parts do not tip
EAR_TOUCH = 0.1          # a piece nearer than this to the part in the first layer holds it down (a bed ear)


def _comps(p):
    if p.is_empty:
        return []
    return [g for g in (p.geoms if hasattr(p, "geoms") else [p]) if g.area > 0.02]


def _width(g):
    return 2.0 * g.area / max(g.length, 1e-9)                  # a long thin wall: area / half its perimeter


def check(path, brim=0.0):
    m = trimesh.load(path, force="mesh")
    m.merge_vertices()
    bodies = sorted(m.split(only_watertight=False), key=lambda b: -abs(b.volume))
    part, sups = bodies[0], bodies[1:]
    n = int(math.ceil((m.bounds[1][2] - 1e-6) / H))

    def lay(b):
        _, P, _ = layers_of(b, H)
        return list(P) + [Polygon()] * (n + 3 - len(P))

    PP = lay(part)
    faults, rows = [], []
    hold = PP[0].area
    for i, b in enumerate(sups):
        PS = lay(b)
        ks = [k for k in range(n) if not PS[k].is_empty]
        if not ks:
            continue
        kf, kt = ks[0], ks[-1]
        if kf == 0 and not PP[0].is_empty and PS[0].distance(PP[0]) <= EAR_TOUCH:
            hold += PS[0].area                                  # a bed ear (or a piece welded to the part's first layer)
            if kt <= 1:
                rows.append(dict(i=i, ear=True, mm2=round(PS[0].area, 1)))
                continue
        gap, at, direct, foot = 1e9, None, 0.0, 0.0
        for k in ks:
            ps = PS[k]
            if not PP[k].is_empty:
                near = PP[k].intersection(ps.envelope.buffer(2.0))
                if not near.is_empty:
                    d = ps.distance(near)
                    if d < gap:
                        q = nearest_points(ps, near)[0]
                        gap, at = d, (round(k * H, 1), round(q.x, 1), round(q.y, 1))
            top = ps.difference(PS[k + 1]) if not PS[k + 1].is_empty else ps
            if top.area > 1e-4 and not PP[k + 1].is_empty:
                direct += top.intersection(PP[k + 1]).area
            if k > 0:
                bot = ps.difference(PS[k - 1]) if not PS[k - 1].is_empty else ps
                if bot.area > 1e-4 and not PP[k - 1].is_empty:
                    foot += bot.intersection(PP[k - 1]).area
        # single-line walls with no tie: the walls are the thin separate bodies of the layer 1 mm over the foot; in a layer above,
        # a wall is tied when the material over it also reaches another wall or is no longer one line wide
        k1 = min(kf + int(round(1.0 / H)), kt)
        walls = [g for g in _comps(PS[k1]) if _width(g) < THIN_W]
        zone = [g.buffer(0.3) for g in walls]
        run = [0.0] * len(walls)
        best = [0.0] * len(walls)
        for k in range(k1, kt + 1):
            cs = _comps(PS[k])
            for j, zj in enumerate(zone):
                over = [c for c in cs if c.intersects(zj)]
                if not over:
                    run[j] = 0.0                                # the wall has ended
                    continue
                tied = any(_width(c) >= THIN_W or any(c.intersects(zo) for jo, zo in enumerate(zone) if jo != j) for c in over)
                run[j] = 0.0 if tied else run[j] + H
                best[j] = max(best[j], run[j])
        untied = max(best) if best else 0.0
        row = dict(i=i, foot_z=round(kf * H, 1), top_z=round((kt + 1) * H, 1), plan_gap=round(gap, 3) if gap < 1e8 else None, gap_at=at,
                   part_on_it_mm2=round(direct, 2), foot_on_part_mm2=round(foot, 2), untied_thin_mm=round(untied, 1))
        rows.append(row)
        if gap < PLAN_MIN:
            faults.append("support %d is %.2f from the part in plan at z %.1f (x %.1f, y %.1f): under %.2f it welds on" % ((i, gap) + at + (PLAN_MIN,)))
        if direct > DIRECT_MAX:
            faults.append("%.1f mm2 of the part lies directly on support %d (no empty layer)" % (direct, i))
        if foot > DIRECT_MAX:
            faults.append("%.1f mm2 of support %d's foot lies directly on the part (no empty layer)" % (foot, i))
        if untied > THIN_TALL:
            faults.append("support %d: a single-line wall stands untied for %.0f mm (more than %.0f): tie it to its neighbour" % (i, untied, THIN_TALL))
    size = part.bounds[1] - part.bounds[0]
    if hold < HOLD_MIN and float(size[2]) > HOLD_TALL and not brim:
        faults.append("the part holds the bed on %.0f mm2 only (it is %.0f mm tall, no brim asked): bed ears or a brim" % (hold, float(size[2])))
    return dict(file=os.path.basename(path), bodies=len(bodies), bed_hold_mm2=round(hold, 1), part_height=round(float(size[2]), 1),
                rows=rows, faults=faults, ok=not faults)


def main():
    a = sys.argv[1:]
    js, brim = None, 0.0
    if "--json" in a:
        i = a.index("--json")
        js = a[i + 1]
        del a[i:i + 2]
    if "--brim" in a:
        i = a.index("--brim")
        brim = float(a[i + 1])
        del a[i:i + 2]
    out = []
    for f in a:
        r = check(f, brim)
        out.append(r)
        print("%-44s %s  bodies %d, bed hold %.0f mm2%s" % (r["file"], "ok    " if r["ok"] else "FAILED", r["bodies"], r["bed_hold_mm2"],
                                                           "".join("\n    FAULT: " + x for x in r["faults"])))
        sys.stdout.flush()
    if js:
        json.dump(out, open(js, "w"), indent=1)
    return 0 if all(r["ok"] for r in out) else 1


if __name__ == "__main__":
    sys.exit(main())
