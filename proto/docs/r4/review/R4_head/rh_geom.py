"""rh_geom.py: review of R4_head.md / R4_head_light_port.md: geometry checks on the r3 model plus the definitions' numbers.
Run:  cd proto/cad/p1 && python3 ../../docs/r4/review/R4_head/rh_geom.py   (about 40 s)
Writes rh_geom.txt next to this file. Independent of the definition's own scripts (only their numbers are typed in)."""
import math, sys, os, json
sys.path.insert(0, ".")
import cadquery as cq
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
import assembly

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rh_geom.txt")
lines = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); lines.append(s)

def sector(r0, r1, a0, a1, z0, z1):
    def pt(r, a): return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
    am = (a0 + a1) / 2.0
    w = (cq.Workplane("XY").workplane(offset=z0).moveTo(*pt(r1, a0)).threePointArc(pt(r1, am), pt(r1, a1))
         .lineTo(*pt(r0, a1)).threePointArc(pt(r0, am), pt(r0, a0)).close())
    return w.extrude(z1 - z0)
def ring(r0, r1, z0, z1):
    w = cq.Workplane("XY").workplane(offset=z0).circle(r1)
    if r0 > 0: w = w.circle(r0)
    return w.extrude(z1 - z0)
def wrap(s): return s.val().wrapped if hasattr(s, "val") else s.wrapped
def dist(a, b):
    d = BRepExtrema_DistShapeShape(wrap(a), wrap(b)); d.Perform(); return d.Value()
def common_vol(a, b):
    A = a.val() if hasattr(a, "val") else a; B = b.val() if hasattr(b, "val") else b
    try: return A.intersect(B).Volume()
    except Exception: return -1.0

parts, D, _ = assembly.build(verbose=False, only=["puck_top", "puck_head", "harness", "boards"])
P = {p.name: p for p in parts}
say("parts built:", sorted(P.keys()))

# ---------- 1. pad of the cap (definition 3.2, locked) against the port shroud (light-port B2): the two definitions together
say("\n== 1. cap pads (R4_head 3.2) against the port shroud (R4_head_light_port B2), locked and while lowering")
mm2deg = lambda mm, r=38.45: math.degrees(mm / r)
hw, sw, ew = mm2deg(8.6 / 2), mm2deg(4.0), mm2deg(2.0)
keys = (54.5, 131.0, 229.0, 305.5)
shroud = (cq.Workplane("XY").box(18.0, 6.0, 50.9 - 38.5, centered=(True, False, False)).translate((0, 34.5, 38.5))
          .intersect(ring(0, 38.2, 38.5, 50.9)))
band = (cq.Workplane("XY").box(18.0, 4.0, 53.3 - 50.9, centered=(True, False, False)).translate((0, 35.0, 50.9))
        .intersect(ring(37.45, 38.2, 50.9, 53.3)))
shr = shroud.union(band)
for K in (54.5, 131.0):
    a0, a1 = K - hw - sw, K + 12.0 + hw + ew
    for turn, label in ((0.0, "locked"), (-12.0, "lowering (12 deg clockwise of home)")):
        pad = sector(37.7, 38.6, a0 + turn, a1 + turn, 37.0, 47.1)
        say("  pad of key %.1f, %s: spans %.2f..%.2f deg; distance to the shroud %.3f mm; overlap %.3f mm3"
            % (K, label, a0 + turn, a1 + turn, dist(pad, shr), common_vol(pad, shr)))
# analytic: pad inner corner (r 37.7 at 75.89 deg) to the shroud side face x = 9.0
a = 54.5 + 12.0 + hw + ew
say("  analytic: pad's inner corner r 37.7 at %.2f deg is at x %.3f: %.3f mm from the shroud's side face x 9.0" % (a, 37.7 * math.cos(math.radians(a)), 37.7 * math.cos(math.radians(a)) - 9.0))
say("  the pad's corner is level with the shroud block (pad z 37.0 to 47.1, block z 38.5 to 50.9)")

# ---------- 2. button membrane against Q2 / Q6 (definition 5)
say("\n== 2. button insert M-G03 against the parts beside the switch")
hb = P["head-board"]
for s in hb.subs:
    n = str(s["name"])
    bb = s["shape"].BoundingBox()
    if bb.zmax < 51.95: continue
    # nearest point of the part's box to the axis
    nx = 0.0 if bb.xmin <= 0 <= bb.xmax else min(abs(bb.xmin), abs(bb.xmax))
    ny = 0.0 if bb.ymin <= 0 <= bb.ymax else min(abs(bb.ymin), abs(bb.ymax))
    rn = math.hypot(nx, ny)
    if rn < 12.4 and "SW1" not in n:
        say("  %-26s nearest r %.2f, top z %.2f: under the %s" % (n[:26], rn, bb.zmax,
            "face/boss (r<6)" if rn < 6.0 else "flexing ring (r 6 to 11.5)"))
say("  insert section (definition 5): r 0-2 z 53.55-54.10 (0.55 thick); r 2-6 z 53.65-54.10 (0.45 thick); r 6-11.5 z 53.65-54.25 (0.60 thick)")
say("  so the 'boss' r 2 to 6 is THINNER than the 'ring': it is not a rigid centre")
for top in (52.90, 53.00):
    say("  underside r 2-6 at z 53.65 reaches a part %.2f tall (top z %.2f) after %.2f mm of travel there" % (top - 51.9, top, 53.65 - top))
for sc in (-0.3, -0.1, 0.0, 0.25, 0.4, 0.6):
    gap = 0.15 + sc
    say("  stack scatter %+.2f: pad-to-switch gap %.2f, travel to the click (switch 0.25) %.2f mm" % (sc, gap, gap + 0.25))

# ---------- 3. finger room and the foot (brief 10.31 item 1; 10.28 item 5)
say("\n== 3. drum top under the head (grip sides 0 and 180 deg; lobes 90 and 270)")
dt = P["drum-top"].shape
for ang in (0.0, 180.0, 90.0, 270.0):
    row = []
    for r0 in (28.5, 30.0, 31.5, 33.0, 35.0, 37.0, 39.0):
        probe = sector(r0, r0 + 0.5, ang - 1.0, ang + 1.0, 20.0, 37.0)
        try:
            c = dt.intersect(probe.val()); zt = c.BoundingBox().zmax if c.Volume() > 1e-6 else float("nan")
        except Exception: zt = float("nan")
        row.append("r%.1f:%.2f" % (r0, zt))
    say("  angle %5.1f: drum-top top z  %s" % (ang, "  ".join(row)))
hbase = P["head-base"].shape
for ang in (0.0, 180.0):
    row = []
    for r0 in (35.0, 37.0, 38.0, 39.0, 39.5):
        probe = sector(r0, r0 + 0.5, ang - 1.0, ang + 1.0, 30.0, 45.0)
        c = hbase.intersect(probe.val())
        row.append("r%.1f:%s" % (r0, ("z %.2f-%.2f" % (c.BoundingBox().zmin, c.BoundingBox().zmax)) if c.Volume() > 1e-6 else "none"))
    say("  r3 head base at %5.1f deg: %s" % (ang, "  ".join(row)))

# ---------- 4. what lies in the latch bar's path (r 33.6 to 37.3, 176 to 222 deg, z 39.5 to 49.5)
say("\n== 4. latch zone: anything of the pack, wires or board underside where the bar moves in 2.1 mm")
zone = sector(33.3, 37.3, 176.0, 222.0, 39.2, 50.9)
for nm in ("pack", "harness", "head-wires", "pack-wires"):
    if nm in P:
        say("  %-12s distance to the zone %.2f mm" % (nm, dist(P[nm].shape, zone)))
for p in parts:
    if p.name in ("head-base", "head-cap", "drum-top", "head-board"): continue
    bb = p.shape.BoundingBox()
    if bb.zmax < 38.0 or bb.zmin > 51.0: continue
    try: d_ = dist(p.shape, zone)
    except Exception: continue
    if d_ < 3.0: say("  part %-20s %.2f mm from the zone" % (p.name, d_))
for s in hb.subs:
    bb = s["shape"].BoundingBox()
    if bb.zmin < 50.85:
        d_ = dist(s["shape"], zone)
        if d_ < 1.0: say("  board underside part %-20s %.2f mm from the zone" % (str(s["name"])[:20], d_))

# ---------- 5. collar screws and pads: the key at 54.5 beside the collar screw at 58.9
say("\n== 5. collar inserts / keys")
for (x, y) in ((16.0, 26.5), (-16.0, 26.5), (-16.0, -26.5), (16.0, -26.5)):
    say("  collar insert at (%.1f, %.1f): r %.2f, angle %.1f deg" % (x, y, math.hypot(x, y), math.degrees(math.atan2(y, x)) % 360))
for nm in ("collar-screws", "floor-spacer", "collar-nuts"):
    if nm in P:
        bb = P[nm].shape.BoundingBox(); say("  %-14s z %.2f..%.2f" % (nm, bb.zmin, bb.zmax))
bb = P["pack"].shape.BoundingBox(); say("  pack box x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f; corner r %.2f at %.1f deg"
    % (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax, math.hypot(bb.xmax, bb.ymax), math.degrees(math.atan2(bb.ymax, bb.xmax))))

open(OUT, "w").write("\n".join(lines) + "\n")
print("written", OUT)
