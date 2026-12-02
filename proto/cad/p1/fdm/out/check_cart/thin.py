"""P-cart check: where the nozzle ring is thinner than 0.40 in plan (layer by layer).  python3 fdm/out/check_cart/thin.py"""
import math, os, sys
import trimesh
HERE = os.path.dirname(os.path.abspath(__file__)); P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..")); sys.path.insert(0, P1)
from fdm.printcheck import layers_of
m = trimesh.load(os.path.join(P1, "fdm", "out", "stl", "M-C02_nozzle-ring.stl"), process=True)
hs, L, _ = layers_of(m, 0.2)
for z, g in zip(hs, L):
    t = g.difference(g.buffer(-0.2).buffer(0.2))
    if t.area > 0.5:
        rs = [math.hypot(*p.representative_point().coords[0]) for p in getattr(t, "geoms", [t]) if p.area > 0.05]
        print("z %.1f thin %.1f mm2 at r %.2f..%.2f (%d pieces); layer outer r %.2f" % (z, t.area, min(rs) if rs else 0, max(rs) if rs else 0, len(rs),
              max(math.hypot(*c) for c in g.exterior.coords) if hasattr(g, "exterior") else max(math.hypot(*c) for p in g.geoms for c in p.exterior.coords)))
