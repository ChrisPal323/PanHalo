"""P-top check: pictures of the STL files themselves (part grey, supports orange), from above and from below.
    bash -c "ulimit -v 4500000; timeout 600 python3 fdm/out/check_top/pics.py M-T02_hat [M-FW02_fan-wheel ...]"
"""
import os
import sys

import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import renders_simple as R  # noqa: E402

_orig = R.tris


def _tris(shape, tol=0.08, ang=0.12):
    if isinstance(shape, trimesh.Trimesh):
        return np.asarray(shape.triangles)
    return _orig(shape, tol, ang)


R.tris = _tris
GREY, ORANGE = (0.62, 0.64, 0.66, 1.0), (0.95, 0.55, 0.10, 1.0)


def main(keys):
    os.makedirs(os.path.join(HERE, "png"), exist_ok=True)
    for key in keys:
        m = trimesh.load(os.path.join(P1, "fdm", "out", "stl", key + ".stl"), force="mesh")
        m.merge_vertices()
        b = sorted(m.split(only_watertight=False), key=lambda x: -x.volume)
        its = [(b[0], GREY)] + [(s, ORANGE) for s in b[1:]]
        R.draw(its, os.path.join(HERE, "png", key + "_above.png"), 35, -55, key + " STL from above (grey part, orange supports)")
        R.draw(its, os.path.join(HERE, "png", key + "_below.png"), -55, -55, key + " STL from below (bed side)", light_from=[0.3, -0.4, -0.85])
        R.draw([(b[0], GREY)], os.path.join(HERE, "png", key + "_part_below.png"), -55, -55, key + " part alone from below (supports removed)", light_from=[0.3, -0.4, -0.85])
        if len(b) > 1:
            R.draw([(s, ORANGE) for s in b[1:]], os.path.join(HERE, "png", key + "_supports.png"), 35, -55, key + " supports alone (%d pieces)" % (len(b) - 1))
        print(key, "done", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
