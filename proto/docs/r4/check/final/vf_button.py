"""V-final: the button's face and dish, measured on the read-back STEP: lines straight down at radii 0 to 20 mm (four
directions) give the top surface's height (first part met). python3 vf_button.py <cache>"""
import json, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vf_rays import Scene
cache = sys.argv[1]
rows = [r for r in json.load(open(os.path.join(cache, "index.json"))) if r["bbox"][5] > 50 and r["bbox"][2] < 56]
sc = Scene(cache, rows)
L = []
for ang in (0, 90, 180, 270, 45):
    line = []
    for r in (0, 2, 4, 5, 5.5, 6, 6.5, 7, 8, 9, 10, 11, 11.5, 12, 12.5, 13, 14, 16, 20):
        p = (r * math.cos(math.radians(ang)), r * math.sin(math.radians(ang)), 70.0)
        w, n, hp = sc.first_hit(p, (0, 0, -1.0))
        line.append("r%-4g %.2f %s" % (r, 70.0 - w, (n or "-").split(" ")[0]))
    L.append("angle %3d: " % ang + " | ".join(line))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_button.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
