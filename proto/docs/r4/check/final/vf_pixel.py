"""V-final: what is seen at given picture points? Lines from the viewer's side (orthographic, as renders_simple) into the
FULL read-back scene (glass see-through); prints the first part met.  python3 vf_pixel.py <cache> elev azim cx cy cz sx0 sx1 sy0 sy1 step"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vf_rays import Scene
cache = sys.argv[1]
el, az = float(sys.argv[2]), float(sys.argv[3]); C = np.array([float(v) for v in sys.argv[4:7]])
sx0, sx1, sy0, sy1, st = [float(v) for v in sys.argv[7:12]]
e, a = math.radians(el), math.radians(az)
d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
up = np.array([0, 0, 1.0]) - d * d[2]; up /= np.linalg.norm(up); right = np.cross(up, d)
rows = json.load(open(os.path.join(cache, "index.json")))
sc = Scene(cache, rows)
from collections import Counter
c = Counter()
for sx in np.arange(sx0, sx1 + 1e-9, st):
    for sy in np.arange(sy0, sy1 + 1e-9, st):
        p = C + sx * right + sy * up + 300 * d
        w, n, hp = sc.first_hit(tuple(p), tuple(-d), tmax=600)
        c[(n or "nothing").split("#")[0]] += 1
print(dict(c.most_common()))
