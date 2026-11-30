"""mech_measure_r3.py: facts of the r3 head that the r4 mechanics stand on, measured on the model.
Run:  cd proto/cad/p1 && python3 ../../docs/r4/head/mech_measure_r3.py
Prints: the board's outline radius, every component on the board (top face and underside) with r range, angle and z,
the posts, the collar and the pack."""
import math, sys, json
sys.path.insert(0, ".")
import assembly
parts, D, _ = assembly.build(verbose=False, only=["puck_top", "puck_head", "harness", "boards"])
P = {p.name: p for p in parts}
hb = P["head-board"]
rows = []
for s in hb.subs:
    name, shp = s["name"], s["shape"]
    bb = shp.BoundingBox()
    cx, cy = (bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2
    rmax = max(math.hypot(x, y) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax))
    rows.append(dict(name=str(name), x=(round(bb.xmin, 2), round(bb.xmax, 2)), y=(round(bb.ymin, 2), round(bb.ymax, 2)),
                     z=(round(bb.zmin, 2), round(bb.zmax, 2)), rc=round(math.hypot(cx, cy), 2),
                     ang=round(math.degrees(math.atan2(cy, cx)) % 360, 1), rmax=round(rmax, 2)))
print("sub-shapes:", len(rows))
top = [r for r in rows if r["z"][1] > 51.95]
und = [r for r in rows if r["z"][0] < 50.85]
print("\nTOP FACE (z above 51.9), tallest first:")
for r in sorted(top, key=lambda r: -r["z"][1])[:40]:
    print("  %-28s z %.2f-%.2f  rc %.1f ang %.0f  x %s y %s rmax %.2f" % (r["name"][:28], r["z"][0], r["z"][1], r["rc"], r["ang"], r["x"], r["y"], r["rmax"]))
print("\nUNDERSIDE parts whose corner reaches r > 33 (near the rim):")
for r in sorted(und, key=lambda r: -r["rmax"]):
    if r["rmax"] > 33:
        print("  %-28s z %.2f-%.2f  rc %.1f ang %.0f  x %s y %s rmax %.2f" % (r["name"][:28], r["z"][0], r["z"][1], r["rc"], r["ang"], r["x"], r["y"], r["rmax"]))
json.dump(rows, open("../../docs/r4/head/mech_board_parts.json", "w"), indent=0)
for n in ("head-base", "head-cap", "pack", "drum-top", "floor-spacer", "collar-screws", "collar-nuts"):
    bb = P[n].shape.BoundingBox()
    print(n, "x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f vol %.0f mm3" % (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax, P[n].shape.Volume()))
