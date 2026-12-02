"""Where do the drum top's support tops come nearer than 0.15 under the part? (area by radius band)"""
import math, os, sys
import numpy as np, trimesh
P1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
m = trimesh.load(os.path.join(P1, "fdm/out/stl/M-T01_drum-top.stl"), force="mesh"); m.merge_vertices()
b = sorted(m.split(only_watertight=False), key=lambda q: -q.volume)
part, s = b[0], b[1]
up = s.face_normals[:, 2] > 0.9
cen, ar = s.triangles_center[up], s.area_faces[up]
locs, ri, _ = part.ray.intersects_location(cen + [0, 0, 1e-4], np.tile([0, 0, 1.0], (len(cen), 1)), multiple_hits=False)
g = np.full(len(cen), 99.0)
for L, r in zip(locs, ri): g[r] = L[2] - cen[r][2]
k = g < 0.15
r = np.hypot(cen[k, 0], cen[k, 1])
for lo in range(20, 64, 2):
    q = (r >= lo) & (r < lo + 2)
    if q.any(): print("r %2d-%2d: %.1f mm2 with gap %.3f..%.3f, z %.1f..%.1f" % (lo, lo + 2, ar[k][q].sum(), g[k][q].min(), g[k][q].max(), cen[k][q][:, 2].min(), cen[k][q][:, 2].max()))
# normal of the part face above them
