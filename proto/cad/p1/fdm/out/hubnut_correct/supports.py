"""P-hubnut correct (copy of the check job's script, unchanged method): designed supports of M-H01 and M-H02, measured on the STL files (my own code; printcheck.layers_of only cuts layers).
    python3 fdm/out/hubnut_correct/supports.py
For each file: bodies, flat faces (support tops facing up, part faces facing down) with their print z and whether they are on the
0.2 grid; layer by layer part against support (contact with no gap, on-gap, two empty layers, plan distance), with the layers cut at
the mid-plane AND 0.03 above/below it (a face exactly on a mid-plane is decided by the slicer's rounding)."""
import json
import math
import os
import sys
from collections import defaultdict

import numpy as np
import trimesh
from shapely.geometry import Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
from fdm.printcheck import layers_of  # noqa: E402

H = 0.2
E = Polygon()
out = {}


def where(g):
    if g.is_empty:
        return ""
    c = g.representative_point()
    return "r %.1f, %d deg" % (math.hypot(c.x, c.y), round(math.degrees(math.atan2(c.y, c.x)) % 360))


def flat_faces(m, sign):
    """Area of faces whose normal is +z (sign 1) or -z (sign -1), grouped by z (0.01)."""
    n = m.face_normals
    sel = np.where(n[:, 2] * sign > 0.999)[0]
    acc = defaultdict(float)
    for f in sel:
        z = round(float(m.triangles[f][:, 2].mean()), 2)
        acc[z] += float(m.area_faces[f])
    return {z: a for z, a in sorted(acc.items()) if a > 0.5}


for fn in ("M-H01_hub.stl", "M-H02_clamp-nut.stl"):
    m = trimesh.load(os.path.join(P1, "fdm", "out", "stl", fn), process=True)
    bodies = sorted(m.split(only_watertight=False), key=lambda b: -abs(b.volume))
    part, sups = bodies[0], bodies[1:]
    res = dict(bodies=[round(abs(b.volume) / 1000, 3) for b in bodies], zmax_part=round(part.bounds[1][2], 3))
    sup = trimesh.util.concatenate(sups)
    res["support_z"] = [round(sup.bounds[0][2], 3), round(sup.bounds[1][2], 3)]
    up = flat_faces(sup, 1)
    dn = flat_faces(part, -1)
    res["support_tops"] = {("%.2f" % z): [round(a, 1), "grid" if abs(z / H - round(z / H)) < 0.02 else "OFF GRID (%.2f layers)" % (z / H)] for z, a in up.items()}
    res["part_down_faces"] = {("%.2f" % z): [round(a, 1), "grid" if abs(z / H - round(z / H)) < 0.02 else "OFF GRID (%.2f layers)" % (z / H)] for z, a in dn.items()}
    # every separate support piece: its plan area at the top, its bed area
    pieces = []
    for s in sups:
        pieces.append(dict(vol_cm3=round(abs(s.volume) / 1000, 3), zmin=round(s.bounds[0][2], 3), zmax=round(s.bounds[1][2], 3),
                           top_area=round(sum(flat_faces(s, 1).values()), 1)))
    res["pieces"] = pieces
    for eps in (0.0, -0.03, 0.03):
        pm, sm = part.copy(), sup.copy()
        pm.apply_translation([0, 0, -eps])
        sm.apply_translation([0, 0, -eps])        # cutting at (k + 0.5) h + eps
        Lp = list(layers_of(pm, H)[1]) if False else None
        Lp = layers_of(pm, H)
        Ls = layers_of(sm, H)
        Lp = Lp[1] if isinstance(Lp, tuple) else Lp
        Ls = Ls[1] if isinstance(Ls, tuple) else Ls
        Lp, Ls = list(Lp), list(Ls)
        n = max(len(Lp), len(Ls))
        Lp += [E] * (n - len(Lp))
        Ls += [E] * (n - len(Ls))
        tot = dict(contact0=0.0, ongap=0.0, gap2=0.0, near03=0.0, near025=0.0, overlap=0.0, sup_on_part=0.0, sup_island=0.0)
        worst = {}
        per_layer = []
        for k in range(n):
            z = (k + 0.5) * H + eps
            p, s = Lp[k], Ls[k]
            pb = Lp[k - 1] if k >= 1 else E
            sb = Ls[k - 1] if k >= 1 else E
            sbb = Ls[k - 2] if k >= 2 else E
            s3 = Ls[k - 3] if k >= 3 else E
            new = p.difference(pb.buffer(0.25)) if k >= 1 else E
            c0 = new.intersection(sb)
            c1 = new.difference(sb).intersection(sbb)
            c2 = new.difference(sb).difference(sbb).intersection(s3)
            nr = s.intersection(p.buffer(0.3))
            nr2 = s.intersection(p.buffer(0.25))
            ov = s.intersection(p)
            row = dict(z=round(z, 2), contact0=c0.area, ongap=c1.area, gap2=c2.area, near03=nr.area, near025=nr2.area, overlap=ov.area)
            if k >= 1:
                sn = s.difference(sb.buffer(0.25))
                row["sup_on_part"] = sn.intersection(pb.union(sbb)).difference(sbb).area
                row["sup_island"] = sn.difference(pb).difference(sbb).area
            for key in tot:
                v = row.get(key, 0.0)
                tot[key] += v
                if v > 0.05 and (key not in worst or v > worst[key][1]):
                    g = {"contact0": c0, "ongap": c1, "gap2": c2, "near03": nr, "near025": nr2, "overlap": ov}.get(key, E)
                    worst[key] = (round(z, 2), round(v, 2), where(g))
            if any(row.get(k_, 0) > 0.05 for k_ in ("contact0", "ongap", "gap2")):
                per_layer.append({k_: (round(v_, 2) if isinstance(v_, float) else v_) for k_, v_ in row.items()})
        res["eps %+.2f" % eps] = dict(totals={k_: round(v_, 1) for k_, v_ in tot.items()}, worst=worst, layers=per_layer if eps == 0.0 else len(per_layer))
    out[fn] = res
    print(fn, json.dumps({k: v for k, v in res.items() if not k.startswith("eps")}, indent=1))
    for k in res:
        if k.startswith("eps"):
            print(k, json.dumps(res[k]["totals"]), json.dumps(res[k]["worst"]))
json.dump(out, open(os.path.join(HERE, "supports.json"), "w"), indent=1)
