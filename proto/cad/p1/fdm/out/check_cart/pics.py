"""P-cart check: pictures of the print files themselves (STL bodies; part grey, supports orange) from above and below, and
close-ups.   python3 fdm/out/check_cart/pics.py"""
import os
import sys

import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import renders_simple as R  # noqa: E402

STL = os.path.join(P1, "fdm", "out", "stl")
PNG = os.path.join(HERE, "png")
os.makedirs(PNG, exist_ok=True)
_t0 = R.tris


def _tris(shape, tol=0.08, ang=0.12):
    if isinstance(shape, trimesh.Trimesh):
        return np.asarray(shape.triangles)
    return _t0(shape, tol, ang)


R.tris = _tris
grey, orange = (0.62, 0.64, 0.66, 1.0), (0.95, 0.55, 0.10, 1.0)


def bodies(name):
    m = trimesh.load(os.path.join(STL, name + ".stl"), process=True)
    b = sorted(m.split(only_watertight=False), key=lambda x: -abs(x.volume))
    return b[0], b[1:]


def items(part, sups, clip=None):
    its = [(part, grey)] + [(s, orange) for s in sups]
    if clip is None:
        return its
    out = []
    for m, c in its:
        k = m.slice_plane(clip[0], clip[1], cap=False)
        if k is not None and len(k.faces):
            out.append((k, c))
    return out


for name in ("M-C11_top-grid", "M-C02_nozzle-ring", "M-C01_cartridge-cap"):
    part, sups = bodies(name)
    print(name, "bodies", 1 + len(sups), "part z", part.bounds[:, 2], flush=True)
    R.draw(items(part, sups), os.path.join(PNG, name + "_above.png"), 35, -60, name + " print file, from above")
    R.draw(items(part, sups), os.path.join(PNG, name + "_below.png"), -35, -60, name + " print file, from below", light_from=[0.3, -0.4, -0.85])
    if name.startswith("M-C01"):
        # half cut (keep y > 0) seen from the front: supports under the body
        R.draw(items(part, sups, ((0, 0.0, 0), (0, 1, 0))), os.path.join(PNG, name + "_cut.png"), 12, -90, name + " cut at y 0, from the front")
        R.draw(items(part, [], ((0, 0.0, 0), (0, 1, 0))), os.path.join(PNG, name + "_cut_nosup.png"), 12, -90, name + " cut at y 0, part only")
        # supports alone from above
        R.draw([(s, orange) for s in sups], os.path.join(PNG, name + "_sup_only.png"), 50, -60, name + " designed supports alone")
        # part alone from below (what the founder sees after removing the pieces)
        R.draw([(part, grey)], os.path.join(PNG, name + "_part_below.png"), -40, -60, name + " part alone from below", light_from=[0.3, -0.4, -0.85])
print("done")
