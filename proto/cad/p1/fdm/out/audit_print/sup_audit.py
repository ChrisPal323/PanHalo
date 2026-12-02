"""A-print audit: designed supports of each STL, measured layer by layer on the released file.

    python3 fdm/out/audit_print/sup_audit.py STL [STL ...] --json OUT

Bodies of the STL: the largest by volume is the part, the others are support pieces (closed bodies that touch nothing).
For every support piece, layer by layer (0.2, mid-plane cuts as printcheck):
  foot z, top z, height; area on the bed (layer 0); smallest plan gap to the part in any layer both occupy;
  area of the part's layer k+1 lying directly on the piece's layer k (0 empty layers = fused in z),
  area of the part over one empty layer (correct), over two empty layers (hangs 0.4);
  the piece's own area per layer (to see tall thin fins: height over the narrowest dimension of its first layer).
Part alone: first-layer area, height, plan size.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
import numpy as np
import trimesh
from shapely.geometry import Polygon
from shapely.ops import unary_union
from fdm.printcheck import layers_of, _polys

H = 0.2


def run(path):
    m = trimesh.load(path, force="mesh")
    m.merge_vertices()
    bodies = m.split(only_watertight=False)
    bodies = sorted(bodies, key=lambda b: -abs(b.volume))
    part = bodies[0]
    sups = bodies[1:]
    zmax = m.bounds[1][2]
    n = int(math.ceil((zmax - 1e-6) / H))
    def lay(b):
        hs, P, _ = layers_of(b, H)
        P = list(P) + [Polygon()] * (n - len(P))
        return P
    PP = lay(part)
    R = dict(file=os.path.basename(path), bodies=len(bodies), part_first_mm2=round(PP[0].area, 1),
             part_size=[round(float(v), 1) for v in (part.bounds[1] - part.bounds[0])],
             part_zmin=round(float(part.bounds[0][2]), 3), part_vol_cm3=round(part.volume / 1000, 2), sups=[])
    # part's lowest layer with material
    k0 = next((k for k, p in enumerate(PP) if not p.is_empty), None)
    R["part_first_layer_index"] = k0
    allsup = []
    for i, b in enumerate(sups):
        PS = lay(b)
        ks = [k for k, p in enumerate(PS) if not p.is_empty]
        if not ks:
            continue
        kf, kt = ks[0], ks[-1]
        mingap = 1e9
        at = None
        z0 = z1 = z2 = 0.0
        for k in ks:
            ps, pp = PS[k], PP[k]
            if not pp.is_empty:
                bb = ps.envelope.buffer(2.0)
                ppc = pp.intersection(bb)
                if not ppc.is_empty:
                    d = ps.distance(ppc)
                    if d < mingap:
                        mingap, at = d, (round(k * H, 1),) + tuple(round(v, 2) for v in ps.representative_point().coords[0])
        for k in ks:
            ps = PS[k]
            above1 = PP[k + 1] if k + 1 < n else Polygon()
            above2 = PP[k + 2] if k + 2 < n else Polygon()
            above3 = PP[k + 3] if k + 3 < n else Polygon()
            sup_up1 = PS[k + 1] if k + 1 < n else Polygon()
            # top of the piece in this layer: where the piece does not go on upward
            top = ps.difference(sup_up1) if not sup_up1.is_empty else ps
            if top.is_empty or top.area < 1e-4:
                continue
            if not above1.is_empty:
                z0 += top.intersection(above1).area
            if not above2.is_empty:
                a2 = top.intersection(above2)
                if not above1.is_empty:
                    a2 = a2.difference(above1)
                z1 += a2.area
            if not above3.is_empty:
                a3 = top.intersection(above3)
                for g in (above1, above2):
                    if not g.is_empty:
                        a3 = a3.difference(g)
                z2 += a3.area
        foot0 = foot1 = 0.0
        for k in ks:
            if k == 0:
                continue
            below = PS[k - 1]
            bot = PS[k].difference(below) if not below.is_empty else PS[k]
            if bot.is_empty or bot.area < 1e-4:
                continue
            if not PP[k - 1].is_empty:
                foot0 += bot.intersection(PP[k - 1]).area
            if k >= 2 and not PP[k - 2].is_empty:
                f1 = bot.intersection(PP[k - 2])
                if not PP[k - 1].is_empty:
                    f1 = f1.difference(PP[k - 1])
                foot1 += f1.area
        first = PS[kf]
        mrr = first.minimum_rotated_rectangle if not first.is_empty else None
        narrow = 0
        if mrr is not None and not mrr.is_empty and hasattr(mrr, "exterior"):
            c = list(mrr.exterior.coords)
            e = [math.dist(c[j], c[j + 1]) for j in range(4)]
            narrow = min(e)
        areas = [PS[k].area for k in ks]
        R["sups"].append(dict(i=i, foot_z=round(kf * H, 2), top_z=round((kt + 1) * H, 2), height=round((kt - kf + 1) * H, 2),
                              vol_cm3=round(b.volume / 1000, 3), first_mm2=round(first.area, 1), first_narrow=round(narrow, 2),
                              min_area_layer=round(min(areas), 2), centre=[round(float(v), 1) for v in b.centroid[:2]],
                              plan_gap_min=round(mingap, 3) if mingap < 1e8 else None, gap_at=at,
                              contact_0gap_mm2=round(z0, 2), contact_1gap_mm2=round(z1, 1), contact_2gap_mm2=round(z2, 2),
                              foot_on_part_0gap_mm2=round(foot0, 2), foot_on_part_1gap_mm2=round(foot1, 1)))
        allsup.append(PS)
    print(json.dumps({k: v for k, v in R.items() if k != "sups"}))
    for s in R["sups"]:
        print("  ", json.dumps(s))
    sys.stdout.flush()
    return R


if __name__ == "__main__":
    a = sys.argv[1:]
    js = None
    if "--json" in a:
        i = a.index("--json"); js = a[i + 1]; del a[i:i + 2]
    out = []
    for f in a:
        out.append(run(f))
        if js:
            json.dump(out, open(js, "w"), indent=1)
