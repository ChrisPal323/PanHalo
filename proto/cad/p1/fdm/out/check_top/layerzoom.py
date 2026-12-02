"""Zoomed plan of two layers of an STL round a point (my own drawing of printcheck's layers)."""
import sys, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh
P1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, P1)
from fdm.printcheck import layers_of
key, z, x, y, w = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
m = trimesh.load(os.path.join(P1, "fdm/out/stl", key + ".stl"), force="mesh"); m.merge_vertices()
b = sorted(m.split(only_watertight=False), key=lambda q: -q.volume)
part = b[0]; sup = trimesh.util.concatenate(b[1:])
k = int(round((z - 0.1) / 0.2))  # z = layer mid-height
_, PL, _ = layers_of(part, 0.2)
from shapely.ops import unary_union
SLs = [layers_of(q, 0.2)[1] for q in b[1:]]
SL = [unary_union([L[i] for L in SLs if i < len(L) and not L[i].is_empty]) for i in range(len(PL))]
fig, ax = plt.subplots(figsize=(8, 8))
def draw(g, **kw):
    for p in getattr(g, "geoms", [g]):
        if p.is_empty: continue
        xs, ys = p.exterior.xy; ax.fill(xs, ys, **kw)
        for h in p.interiors:
            xs, ys = h.xy; ax.fill(xs, ys, color="white")
for kk, col, a in ((k - 2, "0.75", 1.0), (k - 1, "0.45", 1.0)):
    if kk >= 0:
        draw(SL[kk], color="orange", alpha=0.6 if kk == k - 2 else 1.0)
        draw(PL[kk], color=col, alpha=a)
for p in getattr(PL[k], "geoms", [PL[k]]):
    if not p.is_empty:
        xs, ys = p.exterior.xy; ax.plot(xs, ys, "b-", lw=1)
        for h in p.interiors:
            xs, ys = h.xy; ax.plot(xs, ys, "b-", lw=1)
ax.plot([x], [y], "rx", ms=14)
ax.set_xlim(x - w, x + w); ax.set_ylim(y - w, y + w); ax.set_aspect("equal")
ax.set_title("%s layer z %.2f (blue outline) over layer below: part dark grey, support orange; two below: light" % (key, k * 0.2 + 0.1), fontsize=8)
out = os.path.join(os.path.dirname(__file__), "png", "%s_zoom_z%.1f_%.0f_%.0f.png" % (key, z, x, y))
fig.savefig(out, dpi=90); print(out)
