"""Layout study for the top face (B-0 resolution). Prints conflicts and draws reports/layout_study.png."""
import math, sys
from shapely.geometry import Point, box
from shapely.ops import unary_union
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from geom import *

P = {}   # name -> dict(shapes)
# terminals: wago(poles, cx, cy, ang): local +x = wire entry
WAGO = dict(J1=(3, 10.35, 10.35, 270), J2=(2, -0.10, 11.95, 90), J3=(2, 0.95, -0.70, 0))
cfg = dict(J4=(6, 4.5, -14.9, 180, "up"), J5=(5, 13.4, -11.2, 225, "down"), J6=(2, 18.6, -4.8, 270, "down"), J7=(2, -4.0, -12.0, 180, "up"))
if len(sys.argv) > 1:
    exec(open(sys.argv[1]).read())
for k, v in WAGO.items():
    P[k] = dict(kind="wago", g=wago(*v))
pbs = {k: picoblade(*v[:4]) for k, v in cfg.items()}
for k, v in pbs.items():
    v["bend"] = wire_bend_zone(v); v["way"] = cfg[k][4]

edge_ok = disc(24.7)
from shapely.geometry import Polygon
def sector(r0, r1, a0, a1, n=40):
    pts = [(r1*math.cos(math.radians(a0+(a1-a0)*i/n)), r1*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    pts += [(r0*math.cos(math.radians(a1-(a1-a0)*i/n)), r0*math.sin(math.radians(a1-(a1-a0)*i/n))) for i in range(n+1)]
    return Polygon(pts)
UNDER = {f"pilaster{lo:g}": sector(24.0, 26.5, lo, hi) for lo, hi in PILASTERS}
UNDER.update({f"post{a}": Point(*xy).buffer(3.25 + 0.3) for a, xy in HOLES.items()})
UNDER["boss"] = disc(15.3)
UNDER["thermostat"] = rot(box(19.5-3.7-0.3, -10.3, 19.5+3.7+0.3, 10.3), 75)
probs = []
# keep-outs
heads = {f"H{a}": Point(*xy).buffer(HEAD_R + 0.3) for a, xy in HOLES.items()}
fixed = dict(SLOT=SLOT.buffer(0.3), **heads)
items = {}
for k, v in P.items():
    body, pads = v["g"]
    items[k] = unary_union([body] + pads)
for k, g in globals().get('BLOCKS', {}).items():
    items[k] = g
for k, v in pbs.items():
    items[k] = unary_union([v["body"]] + v["pads"])
    items[k + "_plug"] = v["plug"]
for name, g in items.items():
    if not g.within(edge_ok):
        probs.append(f"{name} outside r 24.7 (max r {max(math.hypot(*c) for c in g.exterior.coords) if g.geom_type=='Polygon' else '?'})")
names = list(items) + list(fixed)
allg = dict(items, **fixed)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        if a.split("_")[0] == b.split("_")[0]:
            continue
        if a in fixed and b in fixed:
            continue
        ov = allg[a].intersection(allg[b]).area
        if ov > 1e-6:
            probs.append(f"overlap {a} x {b}: {ov:.2f} mm2")
kid = kidney_front()
for k, v in pbs.items():
    bz = v["bend"]
    far = max(math.hypot(*c) for c in bz.exterior.coords)
    if far > R_BORE - 0.2:
        probs.append(f"{k} wire bend reaches r {far:.2f} (bore 26.0)")
    if v["way"] == "up":
        rz = riser_zone(v)
        if not rz.within(kid.buffer(0.05)):
            probs.append(f"{k} wires go up outside the front kidney slot ({rz.difference(kid).area:.1f} mm2 outside)")
    else:
        drop = bz.buffer(0.1)
        for nm, ob in UNDER.items():
            if drop.intersection(ob).area > 1e-6:
                probs.append(f"{k} down-wires hit {nm} under the board")
    for name, g in list(items.items()) + list(fixed.items()):
        if name.split("_")[0] == k:
            continue
        if bz.intersection(g).area > 1e-6:
            probs.append(f"{k} wire bend hits {name}")
print("\n".join(probs) if probs else "no conflicts")
# free area estimate on top for electronics
used = unary_union(list(items.values()) + list(fixed.values()) + [v["bend"] for v in pbs.values()])
lane = box(7.5, -4.6, 17.0, -2.4)   # thermostat leads from the slot to J3
free = disc(24.5).difference(used).difference(lane)
inner = free.intersection(disc(15))
print(f"free top area outside the lane: {free.area:.0f} mm2, of which inside r 15: {inner.area:.0f} mm2; lane free {disc(24.5).intersection(lane).difference(used).area:.0f}")
fig, ax = plt.subplots(figsize=(9, 9))
def draw(g, **kw):
    gs = getattr(g, "geoms", [g])
    for p in gs:
        x, y = p.exterior.xy; ax.fill(x, y, **kw)
draw(disc(R_BORE), fc="none", ec="grey", ls="--")
draw(disc(R_BOARD), fc="#e8f4e8", ec="k")
draw(disc(15), fc="none", ec="orange", ls=":")
draw(kid, fc="#ffe0e0", ec="r", alpha=.5)
draw(lane.intersection(disc(25)), fc="#f0f0ff", ec="b", alpha=.4)
for k, g in fixed.items(): draw(g, fc="#ccc", ec="k")
for k, g in items.items():
    draw(g, fc="#ffd27f" if "plug" not in k else "#9fd", ec="k", alpha=.8)
    c = g.centroid; ax.text(c.x, c.y, k.replace("_plug", "p"), ha="center", va="center", fontsize=8)
for v in pbs.values(): draw(v["bend"], fc="#f99", ec="r", alpha=.7)
ax.set_aspect("equal"); ax.set_xlim(-27, 27); ax.set_ylim(-27, 27); ax.grid(alpha=.3)
plt.savefig("reports/layout_study.png", dpi=80)
