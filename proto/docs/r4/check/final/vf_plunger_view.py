"""V-final: is a ball plunger (BP-72, stainless) seen through the fresh-air inlet? For each plunger, views from every
10 deg of azimuth at elevations -10 to +2 deg (orthographic lines from outside, FULL read-back scene, glass see-through)
aimed at a 6 x 3 mm window round the plunger's lower end; counts the lines that end on a plunger.
python3 vf_plunger_view.py <cache>  -> vf_plunger_view.txt"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vf_rays import Scene, load, solids
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
cache = sys.argv[1]
rows = json.load(open(os.path.join(cache, "index.json")))
sc = Scene(cache, rows)
pl = [r for r in rows if r["name"].startswith("BP-72")][0]
L = []
for k, so in enumerate(solids(load(cache, pl["file"]))):
    b = Bnd_Box(); BRepBndLib.Add_s(so, b); x0, y0, z0, x1, y1, z1 = b.Get()
    C = np.array([(x0 + x1) / 2, (y0 + y1) / 2, z0 + 1.5])
    seen = []
    for el in (-10, -8, -6, -5, -4, -3, -2, -1, 0, 2):
        for az in range(0, 360, 10):
            e, a = math.radians(el), math.radians(az)
            d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
            up = np.array([0, 0, 1.0]) - d * d[2]; up /= np.linalg.norm(up); right = np.cross(up, d)
            n = 0
            for sx in np.arange(-3, 3.01, 0.3):
                for sy in np.arange(-1.5, 1.51, 0.3):
                    p = C + sx * right + sy * up + 300 * d
                    w, nm, hp = sc.first_hit(tuple(p), tuple(-d), tmax=600)
                    if nm and nm.startswith("BP-72"):
                        n += 1
            if n:
                seen.append((el, az, n))
    L.append("plunger %d at (%.1f, %.1f), lower end z %.2f: seen from %d of 360 views; %s" % (k, C[0], C[1], z0, len(seen),
             "; ".join("el %d az %d: %d lines" % s for s in seen[:12])))
    print(L[-1], flush=True)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_plunger_view.txt"), "w").write("\n".join(L) + "\n")
