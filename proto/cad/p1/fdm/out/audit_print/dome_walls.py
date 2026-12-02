"""A-print audit: how high do the dome web's walls stand alone (one line thick, untied) before a sheet ties them?
For one web piece of the dome and of the test slice: layer by layer, the separate islands of the piece, their width
(smallest of the minimum rotated rectangle) and length.

    python3 fdm/out/audit_print/dome_walls.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
import trimesh
from fdm.printcheck import layers_of, _polys

STL = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "..", "..", "build_proto", "stl"))


def dims(p):
    r = p.minimum_rotated_rectangle
    c = list(r.exterior.coords)
    e = sorted(math.dist(c[j], c[j + 1]) for j in range(2))
    return e[0], e[1]


for f in ("01_M-D01_dome-test-slice.stl", "04_M-D01_dome.stl"):
    m = trimesh.load(os.path.join(STL, f), force="mesh")
    m.merge_vertices()
    b = sorted(m.split(only_watertight=False), key=lambda x: -abs(x.volume))
    s = b[1]
    _, P, _ = layers_of(s, 0.2)
    print("##", f, "web piece 1, %.2f cm3" % (s.volume / 1000))
    prev = None
    for k, g in enumerate(P):
        if g.is_empty:
            continue
        ps = sorted(_polys(g), key=lambda q: -q.area)
        sig = len(ps)
        if k % 25 == 0 or sig != prev:
            desc = []
            for q in ps[:9]:
                c = q.representative_point()
                w = q.area / max(q.length / 2.0, 1e-6)       # mean width of a strip: area / half its perimeter
                desc.append("r%.1f w%.2f L%.0f" % (math.hypot(c.x, c.y), w, q.length / 2.0))
            print("  z %5.1f: %d islands; %s" % (k * 0.2, sig, "; ".join(desc)))
        prev = sig
