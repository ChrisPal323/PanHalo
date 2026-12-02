"""P-cart check: the cap's designed supports, layer by layer, part and each support piece sliced SEPARATELY (my own code; only
printcheck.layers_of is used to cut the layers).   python3 fdm/out/check_cart/supports.py"""
import json
import math
import os
import sys

import trimesh
from shapely.geometry import Polygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
from fdm.printcheck import layers_of  # noqa: E402

H = 0.2
stl = os.path.join(P1, "fdm", "out", "stl", "M-C01_cartridge-cap.stl")
m = trimesh.load(stl, process=True)
bodies = sorted(m.split(only_watertight=False), key=lambda b: -abs(b.volume))
part, sups = bodies[0], bodies[1:]
print("bodies %d; part %.2f cm3 z %.2f..%.2f; supports %.2f cm3" % (len(bodies), abs(part.volume) / 1e3, part.bounds[0][2], part.bounds[1][2],
                                                                  sum(abs(s.volume) for s in sups) / 1e3))
E = Polygon()


def where(g):
    if g.is_empty:
        return ""
    c = g.representative_point()
    return "r %.2f, %d deg" % (math.hypot(c.x, c.y), round(math.degrees(math.atan2(c.y, c.x)) % 360))


Lp = list(layers_of(part, H)[1])
info = []
Ls_all = []
for i, s in enumerate(sups):
    L = list(layers_of(s, H)[1])
    Ls_all.append(L)
    c = s.centroid
    first = L[0].area if L else 0
    # contact area of the top: area of the support's top layer pieces that lie under part material
    info.append(dict(i=i, cm3=round(abs(s.volume) / 1e3, 2), zmin=round(s.bounds[0][2], 3), zmax=round(s.bounds[1][2], 3),
                     where=where(Polygon([(c[0] - .01, c[1] - .01), (c[0] + .01, c[1] - .01), (c[0], c[1] + .01)])),
                     first_layer_mm2=round(first, 1), size=[round(x, 1) for x in (s.extents)]))
n = max([len(Lp)] + [len(L) for L in Ls_all])
Lp += [E] * (n - len(Lp))
for L in Ls_all:
    L += [E] * (n - len(L))
Ls = [unary_union([L[k] for L in Ls_all]) for k in range(n)]

rows = []
tot = dict(contact0=0.0, ongap=0.0, gap2=0.0, near03=0.0, near025=0.0, overlap=0.0, sup_on_part=0.0, sup_island=0.0, pieces_near04=0.0)
for k in range(n):
    z = (k + 0.5) * H
    p, s = Lp[k], Ls[k]
    pb = Lp[k - 1] if k >= 1 else E
    sb = Ls[k - 1] if k >= 1 else E
    sbb = Ls[k - 2] if k >= 2 else E
    s3 = Ls[k - 3] if k >= 3 else E
    new = p.difference(pb.buffer(0.25)) if k >= 1 else E
    r = dict(z=round(z, 2))
    c0 = new.intersection(sb)
    r["contact0"] = c0.area
    r["ongap"] = new.difference(sb).intersection(sbb).area
    c2 = new.difference(sb).difference(sbb).intersection(s3)
    r["gap2"] = c2.area
    r["near03"] = s.intersection(p.buffer(0.3)).area
    n025 = s.intersection(p.buffer(0.25))
    r["near025"] = n025.area
    r["overlap"] = s.intersection(p).area
    if k >= 1:
        sn = s.difference(sb.buffer(0.25))
        r["sup_on_part"] = sn.intersection(pb.union(Lp[k - 2] if k >= 2 else E)).area
        r["sup_island"] = sn.difference(pb).difference(Lp[k - 2] if k >= 2 else E).area
    else:
        r["sup_on_part"] = r["sup_island"] = 0.0
    # two different support pieces closer than 0.25 in one layer (they would print joined)
    near = 0.0
    for a in range(len(Ls_all)):
        ga = Ls_all[a][k]
        if ga.is_empty:
            continue
        for b in range(a + 1, len(Ls_all)):
            gb = Ls_all[b][k]
            if gb.is_empty or ga.distance(gb) > 0.25:
                continue
            near += ga.buffer(0.25).intersection(gb).area
    r["pieces_near04"] = near
    r["w_contact0"] = where(c0)
    r["w_near025"] = where(n025)
    r["w_gap2"] = where(c2)
    for key in tot:
        tot[key] += r[key]
    rows.append(r)

print("per support piece:")
for d in info:
    print("  ", d)
print("totals over all layers (mm2):", {k: round(v, 1) for k, v in tot.items()})
print("layers with part directly on support (contact0 > 0.5 mm2), two empty layers (gap2 > 0.5), support within 0.25 of the part (near025 > 0.5):")
for r in rows:
    if r["contact0"] > 0.5 or r["gap2"] > 0.5 or r["near025"] > 0.5 or r["overlap"] > 0.01 or r["sup_island"] > 0.5 or r["sup_on_part"] > 0.5 or r["pieces_near04"] > 0.5:
        print("  z %.2f contact0 %.1f (%s) gap2 %.1f (%s) near025 %.1f (%s) near03 %.1f overlap %.2f on_part %.1f island %.1f pieces<0.25 %.1f" % (
            r["z"], r["contact0"], r["w_contact0"], r["gap2"], r["w_gap2"], r["near025"], r["w_near025"], r["near03"], r["overlap"],
            r["sup_on_part"], r["sup_island"], r["pieces_near04"]))
json.dump(dict(info=info, tot=tot, rows=rows), open(os.path.join(HERE, "supports.json"), "w"), indent=0)
