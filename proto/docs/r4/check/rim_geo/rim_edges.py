"""Sharp convex edges (material angle 60 to 120 deg, i.e. not broken by a chamfer or radius) of the rim's two rings, r4 against r3,
grouped by place in a 30 deg sector. Run from proto/cad/p1 after 'rim_geo.py build'. Writes out/edges.json."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rim_geo as RG  # noqa: E402
import geom_tools as G  # noqa: E402
rows, _ = RG.load()
out = {}
for r in rows:
    if r["pn"] not in ("M-D02", "M-D05"):
        continue
    res = {}
    for e, uf, fs in G.edges_with_faces(r["shape"]):
        if len(uf) != 2:
            continue
        d = G.edge_dihedral(e, uf[0], uf[1])
        if d is None or not (60.0 <= d[0] <= 120.0):
            continue
        q = RG.rza(d[1])
        k = (round(q["r"], 1), round(q["z"], 2), round(q["d_screw"], 1), G.line_or_circle(e), round(G.edge_length(e), 2))
        res[k] = res.get(k, 0) + 1
    key = "%s:%s" % (r["tag"], r["pn"])
    out[key] = [dict(r=k[0], z=k[1], d_screw=k[2], kind=k[3], length=k[4], n=v) for k, v in sorted(res.items(), key=lambda x: (x[0][1], x[0][0]))]
    print(key, sum(res.values()), "sharp convex edges in", len(res), "places")
    for x in out[key]:
        print("   ", x)
json.dump(out, open(os.path.join(HERE, "out", "edges.json"), "w"), indent=1)
