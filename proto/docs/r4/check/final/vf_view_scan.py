"""V-final: lines from the viewer (orthographic, as a picture) aimed at each fastener inside the drum, the column pockets and
the hub, from outside; FULL read-back scene, glass see-through. Views: azimuth within +-60 deg of the part's own outward
direction (15 deg steps), elevations -10, 0, 10, 20, 30, 40 deg; a 0.5 mm grid over the part's box. A line whose first
part met is the fastener = it is seen.  python3 vf_view_scan.py <cache>   -> vf_view_scan.txt"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vf_rays import Scene, load, solids
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
cache = sys.argv[1]
rows = json.load(open(os.path.join(cache, "index.json")))
sc = Scene(cache, rows)
TGT = tuple(sys.argv[2].split(",")) if len(sys.argv) > 2 else ("BP-16 fan board", "BP-16 column", "M-S01", "BP-70 column", "BP-70 collar", "BP-59 motor", "BP-59 clamp", "BP-59 cup", "BP-50(lid)")
ONLY_FIRST = "--first" in sys.argv
L = []
ELS = (0, 15, 30, 45) if "--first" in sys.argv else (-10, 0, 10, 20, 30, 40)
for r in rows:
    if not r["name"].startswith(TGT):
        continue
    for k, so in enumerate(solids(load(cache, r["file"]))):
        if ONLY_FIRST and k > 0:
            break
        b = Bnd_Box(); BRepBndLib.Add_s(so, b); x0, y0, z0, x1, y1, z1 = b.Get()
        C = np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
        hw = max(x1 - x0, y1 - y0, z1 - z0) / 2 + 0.3
        a0 = math.degrees(math.atan2(C[1], C[0])) if math.hypot(C[0], C[1]) > 3 else 0.0
        azs = [a0 + da for da in range(-60, 61, 15)] if math.hypot(C[0], C[1]) > 3 else list(range(0, 360, 30))
        seen = []
        for el in ELS:
            for az in azs:
                e, a = math.radians(el), math.radians(az)
                d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
                up = np.array([0, 0, 1.0]) - d * d[2]; up /= np.linalg.norm(up); right = np.cross(up, d)
                n = 0
                for sx in np.arange(-hw, hw + 1e-9, 0.5):
                    for sy in np.arange(-hw, hw + 1e-9, 0.5):
                        p = C + sx * right + sy * up + 300 * d
                        w, nm, hp = sc.first_hit(tuple(p), tuple(-d), tmax=600)
                        if nm == "%s#%d" % (r["name"], k) or (nm and nm.startswith(r["name"][:12]) and nm.split("#")[0] == r["name"]):
                            n += 1
                if n:
                    seen.append((el, round(az) % 360, n))
        L.append("%-58s #%d at (%.1f, %.1f, %.1f): seen from %d of %d views %s" % (r["name"][:58], k, C[0], C[1], C[2], len(seen), len(ELS) * len(azs),
                 ("; ".join("el %d az %d: %d lines" % s for s in seen[:8])) if seen else ""))
        print(L[-1], flush=True)
        sc.reorder()
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_view_scan%s.txt" % ("_2" if ONLY_FIRST else "")), "w").write("\n".join(L) + "\n")
