"""V-final: the plungers' lower ends (ball and body end, z under 5.0) against the fine low-angle sweep; every mesh
triangle there is a start point (not a sample).  python3 vf_rays_plunger.py <cache>  -> vf_rays_plunger.txt"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vf_rays as V
cache = sys.argv[1]
rows = json.load(open(os.path.join(cache, "index.json")))
V.OUTF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_rays_plunger.txt")
sc = V.Scene(cache, rows)
D = [(math.cos(math.radians(e)) * math.cos(math.radians(a)), math.cos(math.radians(e)) * math.sin(math.radians(a)), math.sin(math.radians(e)))
     for e in range(-30, 1) for a in range(0, 360, 2)]
r = [r for r in rows if r["name"].startswith("BP-72")][0]
for k, so in enumerate(V.solids(V.load(cache, r["file"]))):
    key = "%s#%d" % (r["name"], k)
    tris = [t for t in V.triangles(so, 0.05) if t[0][2] < 5.0]
    vis = []
    for cen, n, a in tris[::max(1, len(tris) // 60)]:
        p = tuple(cen[i] + n[i] * 0.02 for i in range(3))
        for d in D:
            if d[0] * n[0] + d[1] * n[1] + d[2] * n[2] <= 0.02:
                continue
            if sc.any_hit(p, d, {key}) is None:
                vis.append((p, d))
                break
    V.log("plunger %d: %d of %d lower-end points visible%s" % (k, len(vis), len(tris[::max(1, len(tris) // 60)]),
          ("; e.g. at (%.2f, %.2f, %.2f) along (%.2f, %.2f, %.2f)" % (vis[0][0] + vis[0][1])) if vis else ""))
    sc.reorder()
