"""P-drum check: the lower drum's designed support, layer by layer, part and support sliced SEPARATELY (my own code; uses only
printcheck.layers_of to cut layers).  python3 fdm/out/check_drum/supports.py"""
import json
import math
import os
import sys

import numpy as np
import trimesh
from shapely.geometry import Point
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
from fdm.printcheck import layers_of  # noqa: E402

H = 0.2
stl = os.path.join(P1, "fdm", "out", "stl", "M-FW01_lower-drum.stl")
m = trimesh.load(stl, process=True)
bodies = m.split(only_watertight=False)
bodies = sorted(bodies, key=lambda b: -abs(b.volume))
print("bodies", len(bodies), [round(abs(b.volume) / 1000, 2) for b in bodies])
vols = [abs(b.volume) for b in bodies]
# support = the one of about 23.5 cm3
isup = min(range(len(bodies)), key=lambda i: abs(vols[i] - 23490))
sup = bodies[isup]
part = [b for i, b in enumerate(bodies) if i != isup][0]
print("part %.2f cm3, support %.2f cm3; support z %.2f..%.2f" % (abs(part.volume) / 1000, abs(sup.volume) / 1000, sup.bounds[0][2], sup.bounds[1][2]))
Lp = list(layers_of(part, H)[1])
Ls = list(layers_of(sup, H)[1])
n = max(len(Lp), len(Ls))
from shapely.geometry import Polygon
E = Polygon()
Lp += [E] * (n - len(Lp))
Ls += [E] * (n - len(Ls))
out = []


def where(g):
    if g.is_empty:
        return ""
    c = g.representative_point()
    return "r %.1f, %d deg" % (math.hypot(c.x, c.y), round(math.degrees(math.atan2(c.y, c.x)) % 360))


tot = dict(contact0=0.0, gap2=0.0, near03=0.0, near025=0.0, sup_on_part=0.0, sup_island=0.0)
for k in range(n):
    z = (k + 0.5) * H
    p, s = Lp[k], Ls[k]
    pb = Lp[k - 1] if k >= 1 else E
    pbb = Lp[k - 2] if k >= 2 else E
    sb = Ls[k - 1] if k >= 1 else E
    sbb = Ls[k - 2] if k >= 2 else E
    new = p.difference(pb.buffer(0.25)) if k >= 1 else E          # part material with no part under it (overhang beyond the 45 deg reach)
    row = dict(z=round(z, 2))
    # (a) part lying DIRECTLY on the support (no empty layer): fused
    c0 = new.intersection(sb)
    row["contact0"] = round(c0.area, 2)
    # (b) part over support two layers down (the designed 0.2 gap): ok
    c1 = new.difference(sb).intersection(sbb)
    row["ongap"] = round(c1.area, 2)
    # (c) part with two or more empty layers over the support (support three layers down only)
    s3 = Ls[k - 3] if k >= 3 else E
    c2 = new.difference(sb).difference(sbb).intersection(s3)
    row["gap2"] = round(c2.area, 2)
    # (d) plan distance part <-> support in the same layer
    row["near03"] = round(s.intersection(p.buffer(0.3)).area, 2)
    row["near025"] = round(s.intersection(p.buffer(0.25)).area, 2)
    row["overlap"] = round(s.intersection(p).area, 3)
    # (e) support material that does not stand on support below (k >= 1): on the part, or an island
    if k >= 1:
        sn = s.difference(sb.buffer(0.25))
        row["sup_on_part"] = round(sn.intersection(pbb.union(pb)).area, 2)
        row["sup_island"] = round(sn.difference(pb).difference(pbb).area, 2)
    else:
        row["sup_on_part"] = row["sup_island"] = 0.0
    row["where_contact0"] = where(c0)
    row["where_near025"] = where(s.intersection(p.buffer(0.25)))
    row["where_gap2"] = where(c2)
    row["where_island"] = where(s.difference(sb.buffer(0.25)).difference(pb).difference(pbb)) if k >= 1 else ""
    row["sup_area"] = round(s.area, 1)
    row["sup_pieces"] = len(getattr(s, "geoms", [s])) if not s.is_empty else 0
    out.append(row)
    for key in ("contact0", "gap2", "near03", "near025", "sup_on_part", "sup_island"):
        tot[key] += row[key]
json.dump(out, open(os.path.join(HERE, "supports.json"), "w"), indent=0)
print("totals mm2 over layers:", {k: round(v, 1) for k, v in tot.items()})
for r in out:
    if r["contact0"] > 0.5 or r["gap2"] > 0.5 or r["near025"] > 0.5 or r["sup_island"] > 0.5 or r["sup_on_part"] > 0.5 or r["overlap"] > 0.01 or r["ongap"] > 0.5:
        print(r)
# support's first layer: pieces on the bed
s0 = Ls[0]
print("support first layer: %.1f mm2 in %d pieces" % (s0.area, len(getattr(s0, "geoms", [s0]))))
# post-to-web tie: support area per layer at the centre (r < 12)
for k in (0, 5, 10, 14, 15, 16, 20, 40, 59):
    if k < n:
        cz = Ls[k].intersection(Point(0, 0).buffer(29.0))
        print("z %.1f: support inside r 29: %.1f mm2" % ((k + 0.5) * H, cz.area))
