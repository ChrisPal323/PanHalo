"""P-head check: fits and overlaps measured on the printed solids in fdm/out/brep/ (assembled position) against the r4 neighbours.
Own measurements: OCC booleans and distances via lib.common_volume / lib.min_distance, sections by plane cuts."""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import box, common_volume, compound, cylinder, min_distance, ring, sector  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
BREP = os.path.join(P1, "fdm", "out", "brep")
RES = {}
t0 = time.time()


def load(key):
    s = cq.Shape.importBrep(os.path.join(BREP, key + ".brep"))
    return s


def say(k, v):
    RES[k] = v
    print("%-40s %s   (%.0f s)" % (k, v, time.time() - t0), flush=True)


base = load("M-G01_head-base")
cap = load("M-G02_head-cap")
btn = load("M-G03_button")
plate = load("M-G05_spreader-plate")
tray = load("M-G06_light-tray")
plug = load("M-G07_usb-plug")
seg0 = load("M-G08_window-segment")
bolt = load("M-G09_latch-bolt")

import params_r4_head  # noqa: E402
L = params_r4_head.light()
G = L["groups_deg"]
segs = [seg0.rotate(O, Z, g - G[0]) for g in G]
say("groups_deg", list(G))

# ---------------------------------------------------------------- r4 neighbours
from review.r4_tools import build  # noqa: E402
r4, _ = build(["puck_head"])
by = {}
for p in r4:
    by.setdefault(p.name, p.shape)
say("r4 head parts", sorted(by))
screws = by["collar-screws"]
ins = by["post-inserts"]
tscr = by["tray-screws"]
pack = by["pack"]
import boards  # noqa: E402
hb = next(p for p in boards.build()[0] if p.name == "head-board")
board = hb.shape
say("board bbox z", (round(board.BoundingBox().zmin, 2), round(board.BoundingBox().zmax, 2)))
top, _ = build(["puck_top"])
mt = [p for p in top if p.pn == "M-T01"][0].shape
say("drum top bbox z", (round(mt.BoundingBox().zmin, 2), round(mt.BoundingBox().zmax, 2)))
oth = [(p.pn, p.name) for p in top]
say("puck_top parts", oth)

# ---------------------------------------------------------------- pairwise overlaps in the package
items = dict(base=base, cap=cap, button=btn, plate=plate, tray=tray, plug=plug, seg1=segs[0], seg2=segs[1], seg3=segs[2], bolt=bolt)
names = list(items)
ov = {}
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        v = common_volume(items[a], items[b])
        if v > 0.001:
            ov["%s/%s" % (a, b)] = round(v, 3)
say("package overlaps > 0.001 mm3", ov)

nb = dict(collar_screws=screws, post_inserts=ins, tray_screws=tscr, pack=pack, board=board, drum_top=mt)
ov2 = {}
for a in names:
    for b, s in nb.items():
        v = common_volume(items[a], s)
        if v > 0.001:
            ov2["%s/%s" % (a, b)] = round(v, 3)
say("overlaps with r4 neighbours > 0.001 mm3", ov2)
dd = {}
for a in ("base", "plate", "tray", "cap", "button", "bolt"):
    for b in ("collar_screws", "post_inserts", "tray_screws", "pack", "drum_top"):
        dd["%s/%s" % (a, b)] = round(min_distance(items[a], nb[b]), 3)
say("distances to neighbours", dd)

# ---------------------------------------------------------------- against r4 (same part numbers) in the zones that meet others
r4b, r4c = by["head-base"], by["head-cap"]
POSTS = [(sx * 24.7, sy * 24.7) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
pz = compound([cylinder(5.0, 38.5, 51.5).translate(V(x, y, 0)) for x, y in POSTS])
say("posts zone: printed-r4 / r4-printed (mm3)", (round(base.intersect(pz).cut(r4b).Volume(), 3), round(r4b.intersect(pz).cut(base).Volume(), 3)))
oz = ring(39.9, 42.0, 38.0, 56.0)
say("cap outside r>39.9: printed-r4 / r4-printed (mm3)", (round(cap.intersect(oz).cut(r4c).Volume(), 3), round(r4c.intersect(oz).cut(cap).Volume(), 3)))
tz = cylinder(37.9, 54.0, 56.0)
say("cap top z>54: printed-r4 / r4-printed (mm3)", (round(cap.intersect(tz).cut(r4c).Volume(), 3), round(r4c.intersect(tz).cut(cap).Volume(), 3)))
kz = compound([cylinder(41.0, 38.2, 50.0).intersect(cylinder(41.0, 38.2, 50.0))])
keys = base.intersect(ring(37.41, 39.5, 41.0, 49.5))
r4keys = r4b.intersect(ring(37.41, 39.5, 41.0, 49.5))
say("base keys r>37.41 z 41-49.5: printed-r4 / r4-printed (mm3)", (round(keys.cut(r4keys).Volume(), 3), round(r4keys.cut(keys).Volume(), 3)))
# ---------------------------------------------------------------- the tongue on the neck top
arm = base.intersect(ring(32.19, 33.41, 36.9, 37.3)).intersect(sector(0.0, 40.0, 36.0, 38.0, 196.0, 44.0))
say("tongue foot z 37.0-37.3: volume (mm3)", round(arm.Volume(), 3))
foot = arm.translate(V(0, 0, -0.3))
say("drum top under the tongue's foot (shifted 0.3 down) common (mm3) / foot alone", (round(common_volume(foot, mt), 3), round(foot.Volume(), 3)))
for dx in (0.0, 1.0, 2.0):
    say("tongue foot moved %.1f in +x (bolt pushed): drum top under it (mm3)" % dx, round(common_volume(foot.translate(V(dx, 0, 0)), mt), 3))
say("tongue foot to drum top distance", round(min_distance(arm, mt), 3))
json.dump(RES, open(os.path.join(HERE, "fits.json"), "w"), indent=1, default=str)
print("done %.0f s" % (time.time() - t0))
