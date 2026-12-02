"""P-hubnut follow-up (2 December): pictures of the nut's changed places (ring bore r 34.95, post foot chamfers), from the print STL.
    python3 fdm/out/hubnut_followup/pics.py"""
import os
import sys

import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
os.chdir(P1)
import renders_simple as R  # noqa: E402

grey = (0.62, 0.64, 0.66, 1.0)
_tris0 = R.tris
R.tris = lambda shape, tol=0.08, ang=0.12: np.asarray(shape.triangles) if isinstance(shape, trimesh.Trimesh) else _tris0(shape, tol, ang)
m = trimesh.load(os.path.join(P1, "fdm", "out", "stl", "M-H02_clamp-nut.stl"), process=True)
part = sorted(m.split(only_watertight=False), key=lambda x: -abs(x.volume))[0]
R.draw([(part, grey)], os.path.join(HERE, "nut_part_below.png"), -55, -60, "M-H02 part alone, from below (bore r 34.95, post foot chamfers)",
       light_from=[0.3, -0.4, -0.85])
# close-up: a box round one key post and one slot, from below
b = part.bounds
cx, cy = 0.5 * (b[0][0] + b[1][0]), 0.5 * (b[0][1] + b[1][1])
for tag, (x, y) in (("post", (58.0 * np.cos(np.radians(35.0)), 58.0 * np.sin(np.radians(35.0)))),
                    ("slot", (35.7 * np.cos(np.radians(50.0)), 35.7 * np.sin(np.radians(50.0))))):
    lo = np.array([cx + x - 9.0, cy + y - 9.0, -1.0]); hi = np.array([cx + x + 9.0, cy + y + 9.0, 20.0])
    piece = part.slice_plane(lo, [1, 0, 0], cap=False).slice_plane(lo, [0, 1, 0], cap=False)
    piece = piece.slice_plane(hi, [-1, 0, 0], cap=False).slice_plane(hi, [0, -1, 0], cap=False)
    R.draw([(piece, grey)], os.path.join(HERE, "nut_%s_below.png" % tag), -40, -60, "M-H02 %s, from below (close-up)" % tag,
           light_from=[0.3, -0.4, -0.85])
print("pictures done")
