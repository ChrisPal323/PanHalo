"""A-fit audit, step 3: screw and insert stacks measured on the printed solids with probes (thin cylinders along each screw's
axis; the axis is taken from the r4 bought screw solids, or from the printed hole where the printed part moved it).
For each hole: the printed material along the axis between two heights (0 = hole), the hole floor, the diameter at a height.
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 900 python3 fdm/out/audit_fit/a3_stacks.py"
"""
import json
import math
import os
import sys

sys.path.insert(0, os.getcwd())
import cadquery as cq  # noqa: E402

B = "fdm/out/brep/"
OUT = open("fdm/out/audit_fit/a3_stacks.txt", "w")


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


def brep(n):
    return cq.Shape.importBrep(B + n + ".brep")


def stp(n):
    return cq.importers.importStep("out/step/" + n + ".step").val()


def cyl(x, y, z0, z1, r):
    return cq.Solid.makeCylinder(r, z1 - z0, cq.Vector(x, y, z0), cq.Vector(0, 0, 1))


def vol(shape, probe):
    try:
        return shape.intersect(probe).Volume()
    except Exception:  # noqa
        return float("nan")


def floor(shape, x, y, z_from, z_to, r=0.4, step=0.1):
    """walk from z_from towards z_to in steps; first height where the part's material is met on the axis."""
    n = int(abs(z_to - z_from) / step + 0.5)
    sg = 1 if z_to > z_from else -1
    for i in range(n):
        za = z_from + sg * i * step
        zb = za + sg * step
        if vol(shape, cyl(x, y, min(za, zb), max(za, zb), r)) > 1e-4:
            return round(za, 2)
    return None


def hole_d(shape, x, y, z0, z1, rmax=3.5):
    """largest probe radius (0.05 steps) that finds no material between z0 and z1."""
    r = 0.2
    while r < rmax:
        if vol(shape, cyl(x, y, z0, z1, r + 0.05)) > 1e-4:
            return round(2 * r, 2)
        r += 0.05
    return None


def centres(shape):
    out = []
    for s in shape.Solids():
        c = s.Center()
        bb = s.BoundingBox()
        out.append((round(c.x, 2), round(c.y, 2), round(bb.zmin, 2), round(bb.zmax, 2), round(bb.xmax - bb.xmin, 2)))
    return out


# 1 nut lock: the printed lump holes (r 42.1, from the hand-over) and the hub notch over them
nut, hub = brep("M-H02_clamp-nut"), brep("M-H01_hub")
say("== lock screw")
holes = []
for a10 in range(0, 3600, 10):
    a = a10 / 10.0
    x, y = 42.1 * math.cos(math.radians(a)), 42.1 * math.sin(math.radians(a))
    if vol(nut, cyl(x, y, -11.9, -8.1, 0.6)) < 1e-4 and vol(nut, cyl(x, y, -11.9, -11.0, 2.5)) > 1:
        holes.append(a)
say("nut lump hole angles at r 42.1 (deg):", holes)
ls = stp("P1_BP-50(lid)_lock-screw_r2")
c = ls.Center()
say("r4 lock screw axis r %.2f at %.1f deg" % (math.hypot(c.x, c.y), math.degrees(math.atan2(c.y, c.x))))
for a in sorted(set(round(h) for h in holes)):
    x, y = 42.1 * math.cos(math.radians(a)), 42.1 * math.sin(math.radians(a))
    v = vol(hub, cyl(x, y, -7.1, -6.0, 1.0))
    say("  hole %.0f deg: hub material in the dog's place (dia 2.0, z -7.1 to -6.0): %.3f mm3; nut hole dia %s; lump bottom %s top %s" % (
        a, v, hole_d(nut, x, y, -11.5, -8.5), floor(nut, x, y, -13, -11), floor(nut, x, y, -7, -9)))

# 2 head: M2 post inserts and tray screws
base, tray = brep("M-G01_head-base"), brep("M-G06_light-tray")
say("== head posts (M2 inserts 4.0 long, tray screws M2 x 6)")
for (x, y, z0, z1, w) in centres(stp("P1_BP-59_tray-screws_r4")):
    say("  screw at (%.2f, %.2f): r4 screw z %.2f..%.2f; post hole dia %s at z 48; hole floor z %s; post top z %s" % (
        x, y, z0, z1, hole_d(base, x, y, 47.5, 50.5), floor(base, x, y, 50.8, 44.0), floor(base, x, y, 55.0, 49.0)))

# 3 drum top: column insert holes (from z 17.0 up) and neck insert holes (from z 37.0 down)
top = brep("M-T01_drum-top")
say("== drum top insert holes (M3 insert 4.3 long)")
for (x, y, z0, z1, w) in centres(stp("P1_BP-16_column-screws_r4")):
    say("  column (%.2f, %.2f): r4 screw z %.2f..%.2f; hole dia %s at z 18-21; hole end z %s" % (
        x, y, z0, z1, hole_d(top, x, y, 17.6, 21.0), floor(top, x, y, 17.1, 25.0)))
for (x, y, z0, z1, w) in centres(stp("P1_BP-16_collar-screws_r4")):
    if w < 6.0:
        say("  neck (%.2f, %.2f) w %.2f: r4 z %.2f..%.2f; hole dia %s at z 33-36; hole floor z %s" % (
            x, y, w, z0, z1, hole_d(top, x, y, 33.0, 36.4), floor(top, x, y, 36.9, 28.0)))
# head base bosses over the neck inserts
for (x, y, z0, z1, w) in centres(stp("P1_BP-16_collar-screws_r4")):
    if w < 6.0:
        say("  base boss (%.2f, %.2f): pass dia %s (z 37.6-40.4); boss top z %s" % (x, y, hole_d(base, x, y, 37.6, 40.4), floor(base, x, y, 45.0, 37.0)))

# 4 lower drum: column passes and head seats
drum = brep("M-FW01_lower-drum")
say("== lower drum columns (M3 x 8 low head, head 2.0 tall, dia 5.5)")
for (x, y, z0, z1, w) in centres(stp("P1_BP-16_column-screws_r4")):
    say("  column (%.2f, %.2f): pass dia %s (z 13.5-16.8); head seat z %s; pocket dia %s (z 10.4-13.2); joint face z %s" % (
        x, y, hole_d(drum, x, y, 13.5, 16.8), floor(drum, x, y, 10.4, 16.0, r=2.0), hole_d(drum, x, y, 10.4, 13.2, 4.0), floor(drum, x, y, 20.0, 15.0, r=3.5)))

# 5 hat: fan board posts (M3 x 5 self-cut, dia 2.7 x 5.0)
hat = brep("M-T02_hat")
say("== hat posts (fan board M3 x 5 button + washer 0.5)")
for (x, y, z0, z1, w) in centres(stp("P1_BP-16_fan-board-screws_r4")):
    if w < 6.0 and z1 - z0 > 3:
        say("  post (%.2f, %.2f): r4 screw z %.2f..%.2f; hole dia %s (z 26.5-30.0); hole floor z %s; post top z %s" % (
            x, y, z0, z1, hole_d(hat, x, y, 26.5, 30.0), floor(hat, x, y, 30.4, 20.0), floor(hat, x, y, 40.0, 25.0)))
say("== hat motor screw passes")
for (x, y, z0, z1, w) in centres(stp("P1_BP-59_motor-screws_r2")):
    say("  motor screw (%.2f, %.2f): r4 z %.2f..%.2f; pass dia %s (z 28.4-29.0); hat top over it z %s" % (
        x, y, z0, z1, hole_d(hat, x, y, 28.4, 29.0), floor(hat, x, y, 40.0, 25.0, r=1.9)))

# 6 rim: top ring blind holes and seat ring passes
tr, sr = brep("M-D05_top-ring"), brep("M-D02_seat-ring")
say("== rim (M3 x 8 flat head, head top at the seat ring's seat)")
for i, (x, y, z0, z1, w) in enumerate(centres(stp("P1_BP-17_rim-screws_r4"))[:3]):
    say("  screw (%.2f, %.2f): r4 z %.2f..%.2f; top ring hole dia %s; hole floor z %s; seat ring pass dia %s" % (
        x, y, z0, z1, hole_d(tr, x, y, -67.0, -63.0), floor(tr, x, y, -68.3, -55.0), hole_d(sr, x, y, -70.5, -69.0)))
# 7 key paths: a straight key (radius as given, 0.1 over the key's half size) along each screw axis from the screw head out to
# open air, against the parts that are on at that step (BUILD order with the hand-overs' changes)
say("== key paths (printed material in the key's way, mm3; 0 = free)")
drum_cs = centres(stp("P1_BP-16_column-screws_r4"))
for (x, y, z0, z1, w) in drum_cs:
    say("  2.0 key to a drum column screw from below (z -5 to 11.2) through the lower drum: %.3f" % vol(drum, cyl(x, y, -5.0, 11.2, 1.25)))
for (x, y, z0, z1, w) in centres(stp("P1_BP-16_collar-screws_r4")):
    if w < 6.0:
        say("  2.5 key to a head screw from above (z 44.4 to 70) through the head base: %.3f" % vol(base, cyl(x, y, 44.4, 70.0, 1.5)))
for (x, y, z0, z1, w) in centres(stp("P1_BP-16_fan-board-screws_r4")):
    if w < 6.0 and z1 - z0 > 3:
        say("  2.0 key to a fan board screw from above (z 33.8 to 70) through the drum top: %.3f" % vol(top, cyl(x, y, 33.8, 70.0, 1.25)))
for (x, y, z0, z1, w) in centres(stp("P1_BP-59_motor-screws_r2")):
    say("  1.3 key to a motor screw from above (z 30.3 to 70) through the drum top: %.3f" % vol(top, cyl(x, y, 30.3, 70.0, 0.85)))
for (x, y, z0, z1, w) in centres(stp("P1_BP-17_rim-screws_r4"))[:4]:
    say("  2.0 key to a rim screw from below (z -90 to -70.9) through the seat ring: %.3f" % vol(sr, cyl(x, y, -90.0, -70.9, 1.25)))
for a in sorted(set(round(h) for h in holes)):
    x, y = 42.1 * math.cos(math.radians(a)), 42.1 * math.sin(math.radians(a))
    say("  1.5 key to the lock screw at %.0f deg from below (z -30 to -12.05) through the nut: %.3f" % (a, vol(nut, cyl(x, y, -30.0, -12.05, 0.95))))
pl = stp("P1_BP-72_ball-plungers_r4")
for (x, y, z0, z1, w) in centres(pl):
    say("  plunger (%.2f, %.2f) z %.2f..%.2f: hole dia %s in the boss (z 6-9); 2 mm screwdriver from above (z 12.8 to 30) through the drum: %.3f" % (
        x, y, z0, z1, hole_d(drum, x, y, 6.0, 9.0), vol(drum, cyl(x, y, 12.8, 30.0, 1.1))))
say("A3 DONE")
