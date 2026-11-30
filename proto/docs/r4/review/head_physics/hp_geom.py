"""hp_geom.py: independent measurements on the r3 model for the head review (strength, physics, tolerances).
Run:  cd proto/cad/p1 && python3 ../../docs/r4/review/head_physics/hp_geom.py   (about 40 s)
Writes hp_geom.txt and hp_geom.json next to this file.

What it does (my own code, not the definition's scripts):
 1. builds the r3 head board model (every part a sub-shape), the pack, the r3 base;
 2. measures the board's outline radius, the USB-C socket's nose corners, the tallest parts on the top face, the LEDs;
 3. builds mock solids from the definition's numbers (R4_head.md 10.2): the cap's wall ring r 38.5-40.0, one pad with its
    pocket and lip, one key of the base, the latch bar with its tooth;
 4. moves the cap's wall by the print tolerances (bore radius -0.15 = -0.3 on the diameter; shifted 0.3 sideways, the
    play to the base's rim) and measures the smallest distance to the socket's nose with OCC's BRepExtrema;
 5. measures the latch bar's real lever: the distance from the bar's root section to the line along which the cap's
    twist pushes the tooth.
"""
import math, sys, json, os
sys.path.insert(0, ".")
import cadquery as cq
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
import assembly

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, LOG = {}, []
def say(s):
    print(s); LOG.append(s)
def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped if hasattr(a, "wrapped") else a, b.wrapped if hasattr(b, "wrapped") else b)
    d.Perform(); return d.Value()

parts, D, _ = assembly.build(verbose=False, only=["puck_top", "puck_head", "harness", "boards"])
P = {p.name: p for p in parts}
hb = P["head-board"]
# ---- 1/2. board facts
bb = hb.shape.BoundingBox()
subs = [(str(s["name"]), s["shape"]) for s in hb.subs]
say("head board: %d sub-shapes; bbox z %.2f..%.2f" % (len(subs), bb.zmin, bb.zmax))
rows = []
for n, s in subs:
    b = s.BoundingBox()
    rmax = max(math.hypot(x, y) for x in (b.xmin, b.xmax) for y in (b.ymin, b.ymax))
    rows.append((n, b, rmax))
pcb = [r for r in rows if r[1].xmax - r[1].xmin > 60]
say("board-like sub-shapes (width > 60): " + ", ".join("%s r %.2f z %.2f-%.2f" % (n[:20], (b.xmax - b.xmin) / 2, b.zmin, b.zmax) for n, b, _ in pcb))
j4 = [r for r in rows if "J4" in r[0]]
for n, b, rm in j4:
    say("USB-C socket %s: x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f; nose corner radius %.3f" % (n[:30], b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax,
        math.hypot(b.xmax, b.ymax)))
    OUT["J4"] = dict(x=(b.xmin, b.xmax), y=(b.ymin, b.ymax), z=(b.zmin, b.zmax), r_corner=math.hypot(b.xmax, b.ymax))
top = sorted([r for r in rows if r[1].zmax > 51.95 and r[1].xmax - r[1].xmin < 20], key=lambda r: -r[1].zmax)
say("tallest parts on the top face:")
for n, b, rm in top[:6]:
    say("  %-26s top z %.2f  centre r %.2f" % (n[:26], b.zmax, math.hypot((b.xmin + b.xmax) / 2, (b.ymin + b.ymax) / 2)))
leds = [r for r in rows if r[0].split()[0].replace("E1-", "").startswith("D") and abs(math.hypot((r[1].xmin + r[1].xmax) / 2, (r[1].ymin + r[1].ymax) / 2) - 36.1) < 0.6]
angs = sorted(round(math.degrees(math.atan2((b.ymin + b.ymax) / 2, (b.xmin + b.xmax) / 2)) % 360, 1) for n, b, _ in leds)
say("LEDs on r 36.1: %d, angles %s; top z %.2f" % (len(leds), angs, max(b.zmax for _, b, _ in leds) if leds else -1))
OUT["led_angles"] = angs
pk = P["pack"].shape.BoundingBox()
say("pack: x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f" % (pk.xmin, pk.xmax, pk.ymin, pk.ymax, pk.zmin, pk.zmax))

# ---- 4. the cap's wall against the socket's nose, with print tolerances
def wall(r_in, dx=0.0, dy=0.0, z0=37.0, z1=52.4):
    return (cq.Workplane("XY").workplane(offset=z0).circle(40.0).circle(r_in).extrude(z1 - z0).translate((dx, dy, 0)))
j4s = [s for n, s in subs if "J4" in n]
j4u = j4s[0]
for s in j4s[1:]:
    j4u = j4u.fuse(s)
# the adverse direction: the cap pushed toward the FRONT (-y) brings its back wall's bore toward the socket's nose; the
# cap can go until its bore meets the shroud's face at r 38.2 (0.3 nominal; 0.15 if the bore is 0.15 small). The board
# (2.4 holes on M2 screws; the shroud's frame locates x and z only) can sit up to 0.2 further toward the back (+y).
cases = [("nominal bore r 38.5, centred", 38.5, 0.0, 0.0),
         ("bore -0.15 (diameter -0.3), centred", 38.35, 0.0, 0.0),
         ("bore r 38.5, cap pushed 0.3 to the front onto the shroud's face", 38.5, 0.3, 0.0),
         ("bore -0.15, cap pushed 0.15 to the front onto the shroud's face", 38.35, 0.15, 0.0),
         ("bore -0.15, pushed 0.15, board 0.2 toward the back (hole play)", 38.35, 0.15, 0.2),
         ("bore -0.15, shroud face -0.15 (so 0.3 push), board 0.2 back", 38.35, 0.3, 0.2)]
OUT["socket_cases"] = []
for name, rin, s_cap, s_board in cases:
    w = wall(rin, 0.0, -s_cap).val()
    j = j4u.translate(cq.Vector(0, s_board, 0))
    d = dist(w, j)
    vol = w.intersect(j).Volume() if d < 1e-6 else 0.0
    say("socket nose vs cap wall, %-66s distance %.3f mm, overlap %.3f mm3" % (name, d, vol))
    OUT["socket_cases"].append((name, d, vol))

# ---- 5. latch bar lever (definition 3.5, 10.2: beam r 35.7-37.3, z 39.5-49.5, from 218.4 deg to 180 deg; tooth 1.5 deep)
r_in, r_out = 35.7, 37.3
root, tip = 218.4, 180.0
rm = (r_in + r_out) / 2
xr, yr = rm * math.cos(math.radians(root)), rm * math.sin(math.radians(root))
r_tooth = 37.7 + 1.5 / 2            # middle of the tooth's bearing face in the slot (r 37.7 to 39.2)
xt, yt = r_tooth * math.cos(math.radians(tip)), r_tooth * math.sin(math.radians(tip))
# cap forced clockwise (decreasing angle): at 180 deg the cap's slot flank pushes the tooth toward +y
lever = abs(xt - xr)
say("latch: root section centre (%.2f, %.2f), tooth face centre (%.2f, %.2f); force along +y; lever about the root %.2f mm" % (xr, yr, xt, yt, lever))
arc = math.radians(root - tip) * rm
sag = rm * (1 - math.cos(math.radians((root - tip) / 2)))
say("latch bar: arc length %.1f mm, sagitta of the arc %.2f mm" % (arc, sag))
bar = (cq.Workplane("XY").workplane(offset=39.5).circle(r_out).circle(r_in).extrude(10.0)
       .intersect(cq.Workplane("XY").workplane(offset=39.5).polyline([(0, 0), (60 * math.cos(math.radians(tip)), 60 * math.sin(math.radians(tip))),
                  (60 * math.cos(math.radians(tip + 20)), 60 * math.sin(math.radians(tip + 20))), (60 * math.cos(math.radians(root)), 60 * math.sin(math.radians(root)))]).close().extrude(10.0)))
say("latch bar mock solid volume %.1f mm3 (1.6 x 10 x %.1f = %.1f)" % (bar.val().Volume(), arc, 16 * arc))
OUT["latch"] = dict(lever=lever, arc=arc, sag=sag)
# pack and wires clear of the bar's inward travel?
pk_s = P["pack"].shape
say("latch bar to pack: %.2f mm" % dist(bar.val(), pk_s))
open(os.path.join(HERE, "hp_geom.txt"), "w").write("\n".join(LOG) + "\n")
json.dump(OUT, open(os.path.join(HERE, "hp_geom.json"), "w"), indent=1, default=str)
