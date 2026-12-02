"""P-cart check: fits, overlaps, master faces and motion paths, measured by my own code on the solids in fdm/out/brep/ (and the r4
cap from the r4 builder for the master-face comparison).   python3 fdm/out/check_cart/fits.py [static|bay|ring|lug|all]"""
import os
import sys
import time
from math import cos, radians, sin

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import box, common_volume, compound, cylinder, min_distance, ring, rot, sector  # noqa: E402
from params import P  # noqa: E402

B = os.path.join(P1, "fdm", "out", "brep")
NR = P["nut_rot"]
T0 = time.time()


def ld(n):
    f = os.path.join(B, n + ".brep")
    return cq.Shape.importBrep(f) if os.path.exists(f) else None


def say(*a):
    print("[%5.0f s]" % (time.time() - T0), *a, flush=True)


def up(s, dz):
    return s.translate(V(0, 0, dz))


def turn(s, deg):
    return s.rotate(V(0, 0, 0), V(0, 0, 1), deg)


cap, rng, grd = ld("M-C01_cartridge-cap"), ld("M-C02_nozzle-ring"), ld("M-C11_top-grid")
nut, hub, dome = ld("M-H02_clamp-nut"), ld("M-H01_hub"), ld("M-D01_dome")
f02, fw01 = ld("M-F02_pilot-sleeve"), ld("M-FW01_lower-drum")
what = sys.argv[1] if len(sys.argv) > 1 else "all"

if what in ("static", "all"):
    say("== static: bounding boxes (lid frame)")
    for n, s in (("cap", cap), ("ring", rng), ("grid", grd)):
        bb = s.BoundingBox()
        say("%-5s vol %.2f cm3  x %.2f..%.2f  z %.3f..%.3f  solids %d valid %s" % (n, s.Volume() / 1e3, bb.xmin, bb.xmax, bb.zmin, bb.zmax, len(s.Solids()), s.isValid()))
    say("== static: overlap (mm3) / nearest (mm), every pair")
    mine = [("cap", cap), ("ring", rng), ("grid", grd)]
    others = [("nut", nut), ("hub", hub), ("dome", dome), ("pilot sleeve", f02), ("lower drum", fw01)]
    for i, (a, sa) in enumerate(mine):
        for b, sb in mine[i + 1:] + others:
            if sb is None:
                say("%s / %s: brep missing" % (a, b))
                continue
            say("%-5s / %-13s overlap %.4f  nearest %.3f" % (a, b, common_volume(sa, sb), min_distance(sa, sb)))
    # the ring on its rests: rests' tops vs ring underside
    rests = cap.intersect(ring(72.0, 75.0, -21.0, -19.0))
    say("rest tops z max %.3f; ring z min %.3f; rests to ring nearest %.4f" % (rests.BoundingBox().zmax, rng.BoundingBox().zmin, min_distance(rests, rng)))
    land = cap.intersect(ring(68.0, 69.0, -18.0, -16.0))
    say("cap land (r 68-69, z -18..-16) to ring: nearest %.3f; land z %.3f..%.3f" % (min_distance(land, rng), land.BoundingBox().zmin, land.BoundingBox().zmax))
    # master faces: the chimney's outside above z -8.0 (pilot bore interface, cart keeps r4)
    import lid_cartridge as LC
    r4cap = rot(LC.build_cap()[0], NR)
    zone = ring(33.8, 36.5, -8.0, 9.0)
    a, b = cap.intersect(zone), r4cap.intersect(zone)
    say("chimney zone r 33.8-36.5, z -8..9: printed %.2f mm3, r4 %.2f mm3, printed-r4 %.4f, r4-printed %.4f" % (a.Volume(), b.Volume(), a.cut(b).Volume(), b.cut(a).Volume()))
    zone2 = ring(35.0, 36.5, -12.7, -8.0)
    a, b = cap.intersect(zone2), r4cap.intersect(zone2)
    say("chimney zone r 35-36.5 z -12.7..-8 (ears and band): printed-r4 %.2f, r4-printed %.2f" % (a.cut(b).Volume(), b.cut(a).Volume()))
    zone3 = cylinder(100, -40, 20).cut(cylinder(36.5, -40, 20))
    a, b = cap.intersect(zone3), r4cap.intersect(zone3)
    say("cap outside r 36.5: printed-r4 %.1f mm3, r4-printed %.1f mm3 (body changes: rests, band, slots, keys, groove)" % (a.cut(b).Volume(), b.cut(a).Volume()))
    d = min_distance(r4cap, dome)
    say("r4 cap to the printed dome nearest %.3f (printed cap: see above)" % d)

if what in ("bay", "all"):
    zone = cylinder(64.0, -16.0, -6.0)
    cz = cap.intersect(zone)
    nz = nut.intersect(cylinder(70.0, -16.0, -5.0))
    turnang = P["cart_turn"]
    ride = 0.4                      # upper floor z -10.8, dip floor -11.2

    def path(c, tag, lift_extra=0.0, step_deg=0.5):
        worst, nearest, n = 0.0, 99.0, 0
        where = ""
        for k in range(31):                                   # up the leg from 3.0 below riding, 0.1 steps
            dz = ride + lift_extra - 3.0 + 0.1 * k
            s = up(turn(c, -turnang), dz)
            v = common_volume(s, nz)
            if v > worst:
                worst, where = v, "leg dz %.2f" % dz
            n += 1
        k = 0
        while k * step_deg <= turnang + 1e-9:
            s = up(turn(c, -turnang + k * step_deg), ride + lift_extra + 0.02)
            v = common_volume(s, nz)
            if v > worst:
                worst, where = v, "turn %.1f deg" % (k * step_deg)
            nearest = min(nearest, min_distance(s, nz))
            n += 1
            k += 1
        for k in range(9):                                    # drop 0.05 steps
            s = up(c, ride + lift_extra - 0.05 * k)
            v = common_volume(s, nz)
            if v > worst:
                worst, where = v, "drop %.2f" % (ride - 0.05 * k)
            n += 1
        say("%s: %d steps, worst overlap %.4f mm3 (%s), nearest while turning (riding +0.02) %.3f" % (tag, n, worst, where, nearest))

    path(cz, "bayonet, nominal cap zone r<64 against the nut")
    # ear zone only (outside the chimney r 35.31), grown 0.15 as a union of shifted copies (tangential, radial, up, down)
    ez = cap.intersect(ring(35.32, 37.0, -11.6, -9.6))
    say("ear zone solids %d, vol %.2f" % (len(ez.Solids()), ez.Volume()))
    ears = ez.Solids()
    grown = []
    for e in ears:
        c = e.Center()
        a = cq.Vector(c.x, c.y, 0).normalized()
        t = cq.Vector(-a.y, a.x, 0)
        cps = [e] + [e.translate(v) for v in (t * 0.15, t * -0.15, a * 0.15, V(0, 0, 0.15), V(0, 0, -0.15))]
        g = cps[0]
        for x in cps[1:]:
            g = g.fuse(x)
        grown.append(g)
    G = compound(grown)
    say("grown ears vol %.2f (nominal %.2f)" % (G.Volume(), ez.Volume()))
    # the grown ear rides on its grown underside: 0.15 higher
    path(G, "bayonet, ears grown 0.15 (flanks, tip, top, underside), nut nominal", lift_extra=0.15, step_deg=1.0)
    # off centre: the cap shifted 0.20 (its locating play) towards each ear in turn, nominal ears
    for i, e in enumerate(ears):
        c = e.Center()
        a = cq.Vector(c.x, c.y, 0).normalized()
        sh = compound(ears).translate(a * 0.20)
        path(sh, "bayonet, cap 0.20 off centre towards ear %d" % i, step_deg=1.0)
    # bearing of each ear on the dip floor, ear moved inward by s (cap off centre, ear tip printed small, nut bore large)
    for s_ in (0.0, 0.20, 0.35, 0.50):
        out = []
        for e in ears:
            c = e.Center()
            a = cq.Vector(c.x, c.y, 0).normalized()
            slab = e.intersect(box(-80, 80, -80, 80, -11.21, -11.15)).translate(a * -s_).translate(V(0, 0, -0.07))
            v = common_volume(slab, nut)
            out.append(v / 0.06)
        say("ear inward %.2f: bearing area on the nut's dip floor per ear (mm2): %s" % (s_, ", ".join("%.2f" % x for x in out)))
    eb = ez.BoundingBox()
    say("ear zone z %.3f..%.3f" % (eb.zmin, eb.zmax))

if what in ("ring", "all"):
    # the cap and ring ride 0.4 higher while the ears pass over the upper floor (lid right way up): rigid rests push the ring up
    ringz = rng
    dz_ = dome.intersect(ring(60.0, 85.0, -25.0, 0.0))
    for lift in (0.0, 0.1, 0.2, 0.3, 0.4, 0.55):
        for deg in (0.0, -10.0, -20.0):
            s = up(turn(ringz, deg), lift)
            v = common_volume(s, dz_)
            d = min_distance(s, dz_) if v < 1e-6 else 0.0
            say("ring lifted %.2f, turned %.0f: overlap with the dome %.3f mm3, nearest %.3f" % (lift, deg, v, d))
    # where is the ring nearest the dome
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    ds = BRepExtrema_DistShapeShape(rng.wrapped, dz_.wrapped)
    ds.Perform()
    p1, p2 = ds.PointOnShape1(1), ds.PointOnShape2(1)
    say("ring nearest the dome at (%.2f, %.2f, %.2f) -> (%.2f, %.2f, %.2f)" % (p1.X(), p1.Y(), p1.Z(), p2.X(), p2.Y(), p2.Z()))
    # cap alone riding: cap vs dome, hub
    for lift in (0.4, 0.55):
        s = up(turn(cap, -10.0), lift)
        say("cap lifted %.2f turned -10: overlap dome %.3f hub %.3f; nearest hub %.3f" % (lift, common_volume(s, dz_), common_volume(s, hub), min_distance(s, hub)))

if what in ("lug", "all"):
    # basket lug proxy (hand-over plan: 4.0 wide, tip r 72.30, flat seat to r 73.05 at z -25.4, 45 deg underside out to r 73.75,
    # top -24.2), cap frame -> lid frame by nut_rot; the cap's L-slots: leg at a - 4, dip at a (a = 30, 150, 270)
    def lug(a):
        pts = [(72.30, -25.4), (73.05, -25.4), (73.75, -26.1), (73.75, -24.2), (72.30, -24.2)]
        w = cq.Workplane("XZ").polyline(pts).close().extrude(2.0, both=True).val()
        return rot(w, a + NR)
    L = compound([lug(a) for a in (30.0, 150.0, 270.0)])
    cz = cap.intersect(ring(70.0, 76.0, -28.0, -21.0))
    worst, n, where, nearest = 0.0, 0, "", 99.0
    for k in range(41):
        dz = 0.4 - 4.0 + 0.1 * k
        v = common_volume(up(turn(L, -4.0), dz), cz)
        if v > worst:
            worst, where = v, "leg %.2f" % dz
        n += 1
    for k in range(17):
        s = up(turn(L, -4.0 + 0.25 * k), 0.42)
        v = common_volume(s, cz)
        if v > worst:
            worst, where = v, "turn %.2f" % (0.25 * k)
        nearest = min(nearest, min_distance(s, cz))
        n += 1
    for k in range(9):
        v = common_volume(up(L, 0.4 - 0.05 * k), cz)
        if v > worst:
            worst, where = v, "drop"
        n += 1
    say("basket lug proxy in the cap's L-slots: %d steps, worst overlap %.4f (%s), nearest while turning %.3f" % (n, worst, where, nearest))
    d0 = min_distance(L, cz)
    say("lug proxy seated: nearest cap face %.3f, overlap %.4f" % (d0, common_volume(L, cz)))
    # how far may the seated lug turn clockwise before it meets the dip's end (detent): and how far ccw
    for dd in (-0.5, -1.0, -1.5, -2.0, 0.5, 1.0):
        say("seated lug turned %.1f deg: overlap %.3f" % (dd, common_volume(turn(L, dd), cz)))
