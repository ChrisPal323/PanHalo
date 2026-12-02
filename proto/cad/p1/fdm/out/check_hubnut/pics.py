"""P-hubnut check: pictures of the two print files (STL, as printed) from above and below, alone and with support, and sections.
    python3 fdm/out/check_hubnut/pics.py"""
import os
import sys

import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
os.chdir(P1)
import renders_simple as R  # noqa: E402

grey, orange = (0.62, 0.64, 0.66, 1.0), (0.95, 0.55, 0.10, 1.0)
_tris0 = R.tris
R.tris = lambda shape, tol=0.08, ang=0.12: np.asarray(shape.triangles) if isinstance(shape, trimesh.Trimesh) else _tris0(shape, tol, ang)
out = os.path.join(HERE, "png")
os.makedirs(out, exist_ok=True)


def half(m, n, o):
    return m.slice_plane(o, n, cap=True)


for fn, tag in (("M-H01_hub.stl", "hub"), ("M-H02_clamp-nut.stl", "nut")):
    m = trimesh.load(os.path.join(P1, "fdm", "out", "stl", fn), process=True)
    b = sorted(m.split(only_watertight=False), key=lambda x: -abs(x.volume))
    part, sup = b[0], trimesh.util.concatenate(b[1:])
    R.draw([(part, grey), (sup, orange)], os.path.join(out, tag + "_above.png"), 40, -60, fn + " as printed, from above")
    R.draw([(part, grey), (sup, orange)], os.path.join(out, tag + "_below.png"), -55, -60, fn + " as printed, from below", light_from=[0.3, -0.4, -0.85])
    R.draw([(part, grey)], os.path.join(out, tag + "_part_below.png"), -55, -60, fn + " part alone, from below", light_from=[0.3, -0.4, -0.85])
    R.draw([(sup, orange)], os.path.join(out, tag + "_support_alone.png"), 40, -60, fn + " support alone, from above")
    for ang in (90.0, 150.0, 240.0):
        a = np.radians(ang)
        nrm = [-np.sin(a), np.cos(a), 0.0]           # plane through the axis at angle ang, keep the far side
        try:
            ps = half(part, nrm, [0, 0, 0])
            ss = half(sup, nrm, [0, 0, 0])
            R.draw([(ps, grey), (ss, orange)], os.path.join(out, "%s_section_%03d.png" % (tag, ang)), 0, ang - 90.0,
                   "%s cut through the axis at %d deg (print position)" % (fn, ang))
        except Exception as e:  # noqa
            print("section", tag, ang, e)
print("pictures done")
