"""V-final: fine sweep of LOW viewing directions (the fresh-air inlet and the view through the glass from the side), on
the read-back shapes. For the fasteners near the hub and the drum's foot: points on each solid, lines out at elevations
-20 to +20 deg in 1 deg steps and every 2 deg of azimuth (7380 directions, those leaving the surface); a line that meets
no other part (glass see-through) escapes = visible.   python3 vf_rays_low.py <cache>   -> vf_rays_low.txt"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vf_rays as V
cache = sys.argv[1]
rows = json.load(open(os.path.join(cache, "index.json")))
V.OUTF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_rays_low.txt")
sc = V.Scene(cache, rows)
D = []
for el in range(-20, 21):
    for az in range(0, 360, 2):
        e, a = math.radians(el), math.radians(az)
        D.append((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)))
V.log("low-angle sweep: %d directions" % len(D))
for r in rows:
    if not r["name"].startswith(("BP-72", "BP-50(lid)", "M-S01", "BP-16 column", "BP-70 column", "M-F04")):
        continue
    for k, so in enumerate(V.solids(V.load(cache, r["file"]))):
        key = "%s#%d" % (r["name"], k)
        tris = V.triangles(so)
        tris.sort(key=lambda t: -t[2])
        sample = tris[::max(1, len(tris) // 30)][:30]
        vis = []
        for cen, n, a in sample:
            p = tuple(cen[i] + n[i] * 0.02 for i in range(3))
            for d in D:
                if d[0] * n[0] + d[1] * n[1] + d[2] * n[2] <= 0.05:
                    continue
                if sc.any_hit(p, d, {key}) is None:
                    vis.append((p, d))
                    break
        V.log("  %-60s solid %d: %2d of %2d points visible%s" % (r["name"][:60], k, len(vis), len(sample),
              ("  e.g. at (%.1f, %.1f, %.1f) along (%.2f, %.2f, %.2f)" % (vis[0][0] + vis[0][1])) if vis else ""))
        sc.reorder()
V.log("done")
