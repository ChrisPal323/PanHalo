"""P-hubnut check: motion paths with my own stepping.
    python3 fdm/out/check_hubnut/motion.py [thread|ear|grow]
thread: the printed nut (brep) screwed off the printed hub (brep) in 15 deg / 0.125 steps over two turns: full-part min distance at
        every step (distance > 0 means no overlap).
ear:    a 7.0 ear drawn from the hand-over's text, up the leg, 1 deg steps through the 20 deg turn, into the dip, against the nut brep;
        then the same ear grown 0.15 on every face.
grow:   thread rings (no lead-ins) with the flanks grown 0.15 (hub only; nut only; both), and the nut shifted 0.15 sideways."""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
os.chdir(P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import box, common_volume, cylinder, min_distance, ring, rot  # noqa: E402

t0 = time.time()
B = os.path.join(P1, "fdm", "out", "brep")
what = sys.argv[1] if len(sys.argv) > 1 else "thread"
res = {}
jf = os.path.join(HERE, "motion.json")
if os.path.exists(jf):
    res = json.load(open(jf))


def say(k, v):
    res[k] = v
    print("%-70s %s  (%.0f s)" % (k, v, time.time() - t0), flush=True)
    json.dump(res, open(jf, "w"), indent=1)


if what == "thread":
    hub = cq.Shape.importBrep(os.path.join(B, "M-H01_hub.brep"))
    nut = cq.Shape.importBrep(os.path.join(B, "M-H02_clamp-nut.brep"))
    # full parts take about 300 s a distance on the helical faces: the thread pieces of the two BREPs (cut out of the parts
    # themselves, r 42.5..45.2 in the nut's thread zone) at 24 steps of one turn, the rest of the nut at 8 steps over 2 turns
    from fdm.pkg_hubnut import thread_core
    hz = hub.intersect(ring(41.0, 44.5, -7.5, 1.0))
    nz = nut.intersect(ring(42.5, 45.2, -7.1, -0.5))
    rest = nut.cut(ring(42.5, 45.2, -7.1, -0.5))
    worst = 99.0
    for k in range(0, 24):
        a, dz = -15.0 * k, -0.125 * k
        d = min_distance(hz, rot(nz, a).translate(V(0, 0, dz)))
        worst = min(worst, d)
        say("thread step %2d (%.0f deg, dz %.3f): hub thread zone to nut thread zone (from the BREPs)" % (k, a, dz), round(d, 4))
    say("thread worst over 24 steps of one turn", round(worst, 4))
    for k in (0, 3, 6, 9, 12, 18, 24, 36):
        a, dz = -30.0 * k, -0.25 * k
        d = min_distance(hub, rot(rest, a).translate(V(0, 0, dz)))
        say("rest of the nut, step %d (%.0f deg): distance to the hub" % (k, a), round(d, 3))
    for k in (1, 2, 4):
        a, dz = 7.5 * k, 0.0625 * k
        d = min_distance(hz, rot(nz, a).translate(V(0, 0, dz)))
        d2 = min_distance(hub, rot(rest, a).translate(V(0, 0, dz)))
        say("nut %.3f higher than its seat (dome thinner): thread / rest distance" % dz, (round(d, 4), round(d2, 3)))

if what in ("ear", "ear_grown"):
    nut = cq.Shape.importBrep(os.path.join(B, "M-H02_clamp-nut.brep"))

    def ear(g=0.0):
        w, tip, z0, z1, c = 7.0 + 2 * g, 36.20 + g, -11.1 - g, -9.9 + g, 0.3
        e = box(34.9, tip + 0.5, -w / 2, w / 2, z0, z1).intersect(cylinder(tip, -20.0, 0.0))
        ch = cq.Workplane("XZ").polyline([(tip - c, z1 + 0.1), (tip + 0.1, z1 + 0.1), (tip + 0.1, z1 - c - 0.1)]).close().extrude(-10.0).translate((0, -5.0, 0)).val()
        e = e.cut(ch)
        return e.translate(V(0, 0, g)) if g else e     # grown ear still seated on the dip floor z -11.1
    for g in ((0.0,) if what == "ear" else (0.15,)):
        E = ear(g)
        worst_v, worst_d, n = 0.0, 99.0, 0
        for k, (ai, al) in enumerate(((30.0, 50.0), (150.0, 170.0), (270.0, 290.0))):
            path = [(ai, dz) for dz in (-2.0, -1.4, -1.0, -0.6, -0.3, 0.0, 0.15, 0.31)] + [(ai + d_, 0.31) for d_ in range(1, 21)] + [(al, 0.15), (al, 0.01)]
            for a, dz in path:
                e = rot(E.translate(V(0, 0, dz)), a)
                v = common_volume(e, nut)
                d = min_distance(e, nut) if v < 1e-4 else 0.0
                n += 1
                if v > worst_v:
                    worst_v = v
                    say("ear g %.2f: overlap at slot %d angle %.0f dz %.2f (mm3)" % (g, k, a, dz), round(v, 4))
                if dz > 0.2 and d < worst_d:
                    worst_d = d
                    say("ear g %.2f: nearest while riding 0.31 up, slot %d angle %.0f" % (g, k, a), round(d, 3))
            # seated: distance to everything except the dip floor
            e = rot(E.translate(V(0, 0, 0.01)), al)
            say("ear g %.2f seated in slot %d: distance to the nut above z -11.08 (ends, roof, bottom)" % (g, k),
                round(min_distance(e, nut.cut(box(-70, 70, -70, 70, -20.0, -11.08 + g))), 3))
            # how much does the ear rest on: the dip floor under the seated ear, plan area (nut top face at z -11.1 under the ear)
            fl = nut.intersect(box(-70, 70, -70, 70, -11.15, -11.1)).intersect(rot(box(30, 40, -3.5 - g, 3.5 + g, -12, 0), al)).intersect(cylinder(36.2 + g, -12, 0))
            say("ear g %.2f slot %d: floor area under the seated ear (mm2)" % (g, k), round(fl.Volume() / 0.05, 2))
        say("ear g %.2f: steps %d, worst overlap" % (g, n), round(worst_v, 4))

if what == "grow":
    from fdm.pkg_hubnut import thread_core
    p, dep, fl = 3.0, 1.0, 0.5
    rM = 87.6 / 2
    g45 = 0.15 / math.sin(math.radians(45))                       # a 45 deg flank grown 0.15 normal = 0.212 radial
    hub0 = thread_core(rM, p, dep, fl, -7.0, 0.5, 41.85)

    def nut_ring(gap):
        return ring(43.0, 46.0, -7.0, -0.6).cut(thread_core(rM + gap, p, dep, fl, -10.0, 2.5, 40.0))
    say("thread rings nominal (gap 0.35): distance", round(min_distance(hub0, nut_ring(0.35)), 4))
    hubg = thread_core(rM + g45, p, dep, fl, -7.0, 0.5, 41.85)
    say("hub flanks grown 0.15 (radial +0.212), nut nominal: distance", round(min_distance(hubg, nut_ring(0.35)), 4))
    say("hub nominal, nut flanks grown 0.15 inward (gap 0.35 - 0.212): distance", round(min_distance(hub0, nut_ring(0.35 - g45)), 4))
    vv = common_volume(hubg, nut_ring(0.35 - g45))
    say("both grown 0.15: overlap mm3 (nut centred)", round(vv, 2))
    nr = nut_ring(0.35)
    say("nut shifted 0.15 sideways (x), nominal: distance", round(min_distance(hub0, nr.translate(V(0.15, 0, 0))), 4))
    say("hub grown 0.15 and nut shifted 0.15 sideways: distance", round(min_distance(hubg, nr.translate(V(0.15, 0, 0))), 4))
print("done %.0f s" % (time.time() - t0))
