"""Proof of the movements of A4 to A8 and the fan unit's tube, by common volume of the shapes at steps of each movement.
    python3 check_cap.py [lock filter basket small clash air files]        ends with the number of rows that failed"""
import os
import sys

import pkg_cap as P
from pkg_cap import *  # noqa: F401,F403

BAD = [0]
EPS = 0.02          # mm3: contact along a face or edge


def row(txt, ok, *val):
    BAD[0] += not ok
    print("%-4s %-78s %s" % ("ok" if ok else "FAIL", txt, "  ".join(str(round(v, 3)) if isinstance(v, float) else str(v) for v in val)), flush=True)


def vol(a, b):
    t = 0.0
    for x in a.Solids():
        for y in b.Solids():
            p, q = x.BoundingBox(), y.BoundingBox()
            if p.xmin < q.xmax and q.xmin < p.xmax and p.ymin < q.ymax and q.ymin < p.ymax and p.zmin < q.zmax and q.zmin < p.zmax:
                t += x.intersect(y).Volume()
    return t


up = lambda s, z: s.translate(V(0, 0, z))                                           # noqa: E731


def lock():
    """the turning is tried with the pieces that stand proud of the chimney (lugs, arms with teeth): the rest is round. Home is tried whole."""
    tube, ch = plain_tube(), chimney()
    body = compound([floor_(), ch])
    row("home: tube against cap floor and chimney", vol(tube, body) < EPS, vol(tube, body))
    lg = lugs(R_CHIM_O)
    arms = lambda q: compound(chimney(q).Solids()[1:]) if q else both_arms()        # noqa: E731
    free, pressed = compound(lg + arms(0.0).Solids()), compound(lg + arms(1.6).Solids())
    v = [vol(up(rot(tube, TURN), z), pressed) for z in (30, 24, 20, 16, 13, 10, 8, 6, 4, 2, 1, 0.5, 0)]
    row("unit drops on, turned by 20 degrees, teeth pressed in 1.6 by the bore", max(v) < EPS, max(v))
    v = [vol(up(rot(tube, TURN), z), free) for z in (30, 15, 10, 0)]
    row("... and only the teeth are in the way (mm3 with free arms, unit 30, 15, 10, 0 up)", v[0] < EPS and min(v[1:]) > .5, *v)
    v = [vol(rot(tube, a), pressed) for a in (20, 18, 16, 14, 12, 10, 8, 6, 4, 2, 1, 0.5, 0)]
    row("turn 20 to 0 degrees at home height", max(v) < EPS, max(v))
    v = [vol(rot(tube, -a), pressed) for a in (0.4, 0.9, 1.4)]
    row("stop: turning on past home by 0.4 / 0.9 / 1.4 degrees", v[0] < EPS and v[1] > 0.5, *v)
    one = compound(lg)
    lift = lambda a: max([z / 10 for z in range(0, 13) if vol(up(rot(tube, a), z / 10), one) < EPS], default=-1)      # noqa: E731
    h = [lift(a) for a in (19, 18, 17, 16, 14, 0)]
    row("ramp: the unit may stand this much too high at 19, 18, 17, 16, 14, 0 degrees", h[0] >= 0.4 and h[-1] < 0.05, *h)
    wrong = [a for a in range(0, 360, 2) if vol(up(rot(tube, a), 3.0), one) < EPS]
    row("ways in (every 2 degrees tried, unit 3 above home)", wrong == [20], wrong)
    # catches
    v = [vol(rot(tube, a), free) for a in (0.0, 0.4, 1.0, 2.0, 4.0)]
    row("locked: turning back by 0.4 / 1 / 2 / 4 degrees with free arms runs into the teeth", v[0] < EPS and v[2] > 0.5, *v)
    A = {q: arms(q / 20) for q in range(0, 40)}
    need = lambda a: min(q / 20 for q in A if vol(rot(tube, a), A[q]) < EPS)        # noqa: E731
    n2, n10 = need(4), need(12)
    row("a tooth must go in by (mm) before the unit turns back (at 4, at 12 degrees)", 1.0 < n2 <= 1.6, n2, n10)
    fr = frame()
    row("filter in: free of the chimney at home", vol(fr, ch) < EPS, vol(fr, ch))
    side = lambda f, i: max(q / 20 for q in A if vol(f, A[q].Solids()[i]) < EPS)    # noqa: E731
    for d in (0, 0.3):
        f = fr.translate(V(0, d, 0))
        t = [side(f, 0), side(f, 1)]
        row("filter in, pushed %.1f to one side (0.35 is the play): each tooth can be pressed in only by" % d, min(t) < n2 - 0.7, *t)
    q = A[int(round(side(fr, 0) * 20))]
    v = [vol(rot(tube, a), q) for a in (1, 2, 4)]
    row("... and the lock still holds: turning back 1 / 2 / 4 degrees", min(v[1:]) > 0.3, *v)
    q = A[int(round(n10 * 20)) - 1]                                                  # just touching the bore
    v = [vol(up(fr, z), q) for z in (0, -2, -4, -5, -5.6, -7, -12)]
    row("lock not home: posts meet the arms 0, 2, 4, 5 below home; free 5.6, 7, 12 below", min(v[:4]) > 0.5 and max(v[4:]) < EPS, *v)
    v = [vol(fr.translate(V(0, d, -4)), q) for d in (-1.0, -.6, 0, .6, 1.0)]
    row("... also with the filter pushed 1.0 to either side", min(v) > 0.3, *v)


def both_arms():
    arm, _ = P._arm()
    return compound([rot(arm, 90), rot(arm.mirror("XZ"), 270)])


def filt():
    cap, fr = compound([floor_()] + chimney().Solids()), frame()
    v = [vol(up(rot(fr, a), z), cap) for a in (0, 180) for z in (-40, -30, -24, -18, -12, -8, -4, -2, -1, 0, 0.9, 1.75)]
    row("filter goes up in line with the ribs (0 and 180 degrees are the same), and 1.75 past home", max(v) < EPS, max(v))
    ok = [a for a in range(0, 180, 3) if vol(up(rot(fr, a), 0.0), cap) < EPS]
    row("angles at which it can reach home (every 3 degrees tried)", ok == [0], ok)
    # only the collar and ribs under the floor matter here
    web = fr.intersect(box(-80, 80, -80, 80, -24.0, 8))
    low = lambda a: min([d / 5 for d in range(0, 15) if vol(up(rot(web, a), -d / 5), cap) < EPS], default=99)     # noqa: E731
    h = [low(a) for a in (6, 15, 30, 60, 90, 120, 165)]
    row("turned wrongly by 6, 15, 30, 60, 90, 120, 165 degrees it stays this much too low", min(h) >= 1.0, *h)
    v = [vol(up(rot(basket(), -12), z), compound(pips(R_SKIRT_O))) for z in (-1.0, -0.6)]
    row("... and with the filter 1.0 too low the basket's slots do not reach over the pips", min(v) > 0.5, *v)


def bask():
    cap, bk = compound([floor_()] + chimney().Solids()), basket()
    fr, sc = frame(), screen_plain()
    skirt = floor_()
    whole, bk = bk, bk.intersect(ring(70, 80, -36, -20))                            # the turning is tried with the basket's upper wall
    row("home: basket against cap, frame, screen", max(vol(whole, skirt), vol(whole, fr), vol(whole, sc)) < EPS)
    skirt = compound([ring(R_SKIRT_I, R_SKIRT_O, SK_END, -23)] + pips(R_SKIRT_O))
    v = [vol(up(rot(bk, -15), z), skirt) for z in (-24, -12, -8, -6, -5, -4, -3, -2, -1, -.5, 0)]
    row("push up, turned by 15 degrees", max(v) < EPS, max(v))
    rng = lambda a: [z / 10 for z in range(-6, 19) if vol(up(rot(bk, -a), z / 10), skirt) < EPS]            # noqa: E731
    for a in (15, 12, 10, 8, 6, 4, 3, 2, 1, 0):
        r = rng(a)
        print("       %4.1f degrees from home: free between %s and %s above home" % (a, r and r[0], r and r[-1]))
    lo = {a: min(rng(a), default=99) for a in (15, 12, 9, 7, 5, 4, 3, 1, 0)}
    row("turn home: lift needed at 15, 9, 5 degrees and at home", lo[15] <= 0 and lo[9] < 1 and lo[5] <= 1.05 and lo[0] <= 0, lo[15], lo[9], lo[5], lo[0])
    v = [vol(rot(bk, -a), skirt) for a in (0, 1, 2, 3)]
    row("drop-in stop: turning off without pushing up runs into the pip", v[0] < EPS and min(v[2:]) > 0.5, *v)
    v = [vol(up(rot(bk, 1.0), z), skirt) for z in (0, .5, 1.0, 1.5)]
    row("stop on the other side at any height", min(v) > 0.3, *v)
    v = [vol(up(rot(bk, -a), 1.4), skirt) for a in range(0, 16)]
    row("off again: pushed up 1.4 it turns freely 0 to 15 degrees", max(v) < EPS, max(v))
    v = [vol(up(compound([fr, sc]), z), cap) for z in (0, .5, 1, 1.4, 1.75)]
    row("filter and screen ride up with it", max(v) < EPS, max(v))


def small():
    fl, ch, bk, sc, fr = floor_(), chimney(), basket(), screen_plain(), frame()
    row("chimney against floor, home", vol(fl, ch) < EPS, vol(fl, ch))
    v = [vol(fl, up(ch, -z)) for z in (30, 20, 10, 5, 2, 1, .6, .4, .2, 0.1)]
    row("chimney goes in from below; only the three nubs are in the way (mm3)", max(v[:4]) < EPS and max(v) < 3, *v)
    v = [vol(fl, rot(ch, a)) for a in range(15, 360, 15)]
    row("chimney turned wrongly (every 15 degrees) runs into the keys", min(v) > 1.0, min(v))
    v = [vol(fl, up(ch, z)) for z in (.1, .3, .5)]
    row("pulled up, the cone holds (0.1 / 0.3 / 0.5)", v[1] > 1, *v)
    v = [vol(bk, up(sc, z)) for z in (20, 9, 4, 1.2, 1.0, .5, 0)]
    row("screen into the basket: only the three nubs touch it (mm3)", max(v[0], v[1], v[2], v[6]) < EPS and max(v) < 3, *v)
    v = [vol(bk, up(fr, z)) for z in (20, 9, 4, 1, 0)] + [vol(sc, fr)]
    row("filter frame into the basket", max(v) < EPS, max(v))


def clash():
    mine = [("A4", floor_()), ("A5", chimney()), ("A6", frame()), ("A7", screen_plain()), ("A8", basket())]
    for i in range(5):
        for j in range(i + 1, 5):
            v = vol(mine[i][1], mine[j][1])
            row("%s with %s" % (mine[i][0], mine[j][0]), v < EPS, v)
    d = os.path.join(OUT, "brep")
    others = [("glass of R5", os.path.join(REAL, "b00.brep"))] + [(f[:-5], os.path.join(d, f)) for f in sorted(os.listdir(d)) if f.split("_")[0] not in ("A4", "A5", "A6", "A7", "A8")]
    for n, f in others:
        s = cq.Shape.importBrep(f)
        for m, b in mine:
            v = vol(b, s)
            if v > 1e-6 or m == "A4" and "glass" in n:
                row("%s with %s" % (m, n), v < EPS, v)
    print("       looked at:", ", ".join(n for n, _ in others))


def air():
    g = cos(asin(R_NOZ / (RO - TG))) * (gu(R_NOZ) - CF_TOP)
    row("nozzle gap square to the glass at r 75.5", 1.8 <= g <= 2.4, g)
    gap = lambda f, r: min(hypot(k / 10, gu(r + k / 10) - f(r)) for k in range(-60, 61))      # noqa: E731
    ours, r5 = {r: gap(lambda q: CF_TOP, r) for r in range(46, 76)}, {r: gap(slot_floor, r) for r in range(46, 74)}
    row("air slot: height square to the glass at r 46, 60, 66, 70, 73 (R5 in the next row)", min(ours.values()) >= 2.0, *[ours[r] for r in (46, 60, 66, 70, 73)])
    row("... R5", True, *[r5[r] for r in (46, 60, 66, 70, 73)])
    row("... never less than the nozzle, always narrowing outward", all(ours[r] >= ours[r + 1] for r in range(46, 75)))
    ln = (SL_R1 - SL_R0) - SL_W * (1 - 3.14159 / 4)
    a = 48 * SL_W * ln * sqrt(2) / 100
    row("basket slots square to the 45 degree flank, cm2 (R5: 12.9)", a > 12.9, a)
    over = 2 * 3.14159 * 45.2 * (COL_Z + 24.4) / 100
    row("over the filter under the collar, cm2, for 55 % of the air (R5 11.8 for 74 %)", over / .55 > 12.9, over, over / .55)
    row("under the screen over the raised ring, cm2 (R5: 8.5)", True, 2 * 3.14159 * 50 * (-34.9 - APEX_Z) / 100)
    # strength of a catch arm (ABS 2100 MPa), tooth pressed 1.6
    t, h, L = ARM_RO - ARM_RI, ARM_Z1 - ARM_Z0, radians(ARM_DEG) * RM
    row("catch arm: strain % (limit 1.0), force at the tooth N", 150 * t * 1.6 / L**2 < 1.0, 150 * t * 1.6 / L**2, 3 * 2100 * h * t**3 / 12 * 1.6 / L**3)


def files():
    """the STL files themselves: true round edges, and what lies on the bed"""
    import numpy as np
    import trimesh
    ang = np.linspace(0, 2 * np.pi, 1440, endpoint=False) + 0.0004

    def layer(m, z):
        """outer radius along 1440 rays"""
        s = trimesh.intersections.mesh_plane(m, [0, 0, 1], [0, 0, z])[:, :, :2]
        n, d = np.stack([-np.sin(ang), np.cos(ang)], 1), np.stack([np.cos(ang), np.sin(ang)], 1)
        a, b = s[:, 0] @ n.T, s[:, 1] @ n.T
        with np.errstate(all="ignore"):
            r = np.where(a * b < 0, (s[:, 0] @ d.T) + ((s[:, 1] - s[:, 0]) @ d.T) * a / (a - b), 0.0)
        return r.max(0)
    for f, zmax in (("A8_basket", 99), ("A4_cap-floor", 9.5), ("A6_filter-frame", 9.9), ("A5_cap-chimney", 99)):      # over 9.5 A4 has its pips, over 9.9 A6 is no ring
        m = trimesh.load(os.path.join(OUT, "stl", f + ".stl"))
        w = []
        for k in range(int(round(min(zmax, m.bounds[1][2]) / 0.2))):
            r = layer(m, 0.2 * k + 0.1)
            if f[:2] == "A4" and 0.2 * k < 4.2:                                      # fingers under the slope: left out
                r = r[r < np.median(r) + 0.05]
            if f[:2] == "A5":                                                       # teeth, lugs, keyways: only the plain wall is judged
                r = r[abs(r - np.median(r)) < 0.1]
            w.append(np.ptp(r[r > 0]))
        row("%s: outer radius in one layer, worst spread of %d layers (mm)" % (f, len(w)), max(w) <= 0.021, float(max(w)))
    m = trimesh.load(os.path.join(OUT, "stl", "A5_cap-chimney.stl"))
    m.merge_vertices()
    n = []
    for z in (0.1, 0.3):
        c = m.section([0, 0, 1], [0, 0, z]).discrete
        a = [abs(sum(p[:-1, 0] * p[1:, 1] - p[1:, 0] * p[:-1, 1]) / 2) for p in c]
        n.append(max(a) / (3.14159 * 36.5 ** 2))
    row("A5 on the bed: the outer outline runs right round (share of a full disc) on layer 1, open again on layer 2", n[0] > 0.95 and n[1] < 0.5, *map(float, n))
    st = compound(bed_strips())
    row("... its two strips touch neither teeth nor arms: distance (they stand 0.6 apart on the bed)", st.distance(both_arms()) > 0.3, st.distance(both_arms()))


if __name__ == "__main__":
    T = dict(lock=lock, filter=filt, basket=bask, small=small, clash=clash, air=air, files=files)
    for k in sys.argv[1:] or T:
        print("---", k)
        T[k]()
    print("rows failed:", BAD[0])
    sys.exit(1 if BAD[0] else 0)
