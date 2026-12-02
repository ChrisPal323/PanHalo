"""P-rim check, scratch: layer by layer (printcheck's slicing at mid-layer), where the dome's material lies over the web:
in the layer right below (0 empty layers: fused), two below (one empty layer: as designed), three below (two empty layers).
Also dome and web side by side in one layer closer than 0.3 / 0.25 in plan."""
import os
import sys
from math import hypot

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import trimesh  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402

from fdm.printcheck import layers_of  # noqa: E402

m = trimesh.load(os.path.join(P1, "fdm", "out", "stl", "M-D01_dome.stl"), force="mesh")
m.merge_vertices()
bodies = m.split(only_watertight=False)
dome = max(bodies, key=lambda b: b.bounds[1][0] - b.bounds[0][0])
web = [b for b in bodies if b is not dome][0]
h = 0.2
hd, D, _ = layers_of(dome, h)
hw, W, _ = layers_of(web, h)
n = max(len(D), len(W))
D += [Polygon()] * (n - len(D))
W += [Polygon()] * (n - len(W))
tot = {1: 0.0, 2: 0.0, 3: 0.0}
fused_rows, side_rows = [], []
for k in range(1, n):
    if D[k].is_empty:
        continue
    new = D[k].difference(D[k - 1].buffer(0.25)) if not D[k - 1].is_empty else D[k]     # dome material not carried by the dome below
    for j in (1, 2, 3):
        if k - j < 0 or W[k - j].is_empty:
            continue
        a = new.intersection(W[k - j].buffer(-0.01))
        for i in range(1, j):
            if not W[k - i].is_empty:
                a = a.difference(W[k - i])
        if a.area > 0.01:
            tot[j] += a.area
            if j == 1:
                c = a.centroid
                fused_rows.append((round(hd[k] - h / 2, 2), round(a.area, 1), round(a.bounds[2], 2), round(max(hypot(p.representative_point().x, p.representative_point().y) for p in getattr(a, "geoms", [a])), 2)))
    # side by side in one layer
    if not W[k].is_empty:
        d = D[k].distance(W[k])
        if d < 0.3:
            side_rows.append((round(hd[k] - h / 2, 2), round(d, 3)))
print("dome material first printed over the web: right on it (0 empty layers, FUSED) %.0f mm2; over one empty layer %.0f mm2; over two empty layers %.0f mm2"
      % (tot[1], tot[2], tot[3]))
print("layers with fused contact (z, mm2, r of centroid):", fused_rows[:40], "... %d layers" % len(fused_rows))
print("layers where dome and web stand side by side closer than 0.3 in plan (z, gap):", side_rows[:5], "...", side_rows[-5:], "%d layers" % len(side_rows))
