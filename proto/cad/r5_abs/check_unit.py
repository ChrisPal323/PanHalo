"""UNIT: proofs on the shapes themselves. python3 check_unit.py        prints one line per check; exit code 1 if one fails
The bought parts come from the real model (cad/r5, folder R5_REAL); the board has the outline, LEDs, switch and socket of pcb/r5_board."""
import pickle
import sys

import numpy as np
from math import atan2, degrees, hypot
from scipy.spatial import cKDTree

from pkg_unit import *  # noqa: F401,F403
import pkg_unit as U

BAD = []


def row(ok, text):
    print(("ok    " if ok else "FAIL  ") + text, flush=True)
    if not ok:
        BAD.append(text)


def vol(a, b):
    try:
        return sum(s.Volume() for s in a.intersect(b).Solids())
    except Exception:                                                               # noqa: BLE001  nothing in common
        return 0.0


def mv(s, z=0.0, a=0.0, y=0.0):
    s = s.rotate(O, Z, a) if a else s
    return s.translate(V(0, y, z)) if (z or y) else s


def sweep(name, moving, fixed, zs, lim=0.02):
    w = max((vol(mv(moving, z), f), z, n) for z in zs for n, f in fixed)
    row(w[0] <= lim, "%s: largest overlap on the way %.3f mm3 (z %+.1f, %s)" % (name, *w))


def bought():
    P = pickle.load(open(os.path.join(REAL, "parts.pkl"), "rb"))
    g = {}
    for i, p in enumerate(P):
        if p[0] in (14, 18, 19) and p[1] != "Motor wires":
            g[p[1]] = cq.Shape.importBrep(os.path.join(REAL, "b%02d.brep" % i))
    return g


def board20():
    """pcb/r5_board/fixed_geometry.py: outline and fixed parts; the other parts as in the real model's drawing"""
    pts = [(float(r["x_model"]), float(r["y_model"])) for r in csv.DictReader(open(os.path.join(HERE, "..", "..", "pcb", "r5_board", "reports", "outline.csv")))]
    if pts[0] == pts[-1]:
        pts.pop()
    pcb = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x, y, Z_BD0) for x, y in pts], close=True), [], V(0, 0, 1.0))
    t = Z_BD1
    shell = cq.Workplane("XZ").center(0, t + 0.78).slot2D(8.94, 3.16).extrude(6.5).val().translate(V(0, 46.08, 0))
    mouth = cq.Workplane("XZ").center(0, t + 0.78).slot2D(8.34, 2.56).extrude(6.0).val().translate(V(0, 46.09, 0))
    usb = shell.cut(mouth).fuse(box(-3.35, 3.35, 40.2, 45.2, t + 0.43, t + 1.13)).fuse(box(4.3, 5.72, 43.4, 44.6, t - 1.0, t + 0.3)).fuse(box(-5.72, -4.3, 43.4, 44.6, t - 1.0, t + 0.3))
    sw = box(-2.55, 2.55, -2.55, 2.55, t, t + 1.1).fuse(cylinder(1.3, t + 1, t + 1.5))
    led = [box(-0.8, 0.8, -0.4, 0.4, t, t + 0.72).rotate(O, Z, a + 90).translate(V(*polar_xy(r, a), 0)) for a, r in leds()]
    tall = [box(-30.3, -13.7, -16.6, -3.4, t, t + 2.4), box(18.7, 25.3, 21.7, 28.3, t, t + 2.7)]        # controller, largest coil allowed (2.7)
    mvb = lambda s: s.translate(V(0, Y_BD, 0))                                      # noqa: E731
    return mvb(pcb), mvb(usb), mvb(compound([sw] + tall)), mvb(compound(led))


def rz(shape, n=1):
    """points of the surface, as (r, z)"""
    v, t = shape.tessellate(0.02, 0.05)
    p = np.array([(q.x, q.y, q.z) for q in v])
    a = [p]
    T = np.array(t)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        A, B = p[T[:, i]], p[T[:, j]]
        L = np.linalg.norm(A - B, axis=1)
        for k in range(1, 40):
            m = L > 0.25 * k
            if not m.any():
                break
            f = (0.25 * k / L[m])[:, None]
            a.append(A[m] * (1 - f) + B[m] * f)
    a = np.concatenate(a)
    return np.c_[np.hypot(a[:, 0], a[:, 1]), a[:, 2]]


def button():
    """arms as curved beams (bending and twist), root at the plate, end guided by the button; E 2000 MPa, est."""
    E, G = 2000.0, 740.0
    R, w, t = (ARM_R0 + ARM_R1) / 2, ARM_R1 - ARM_R0, T_ARM
    th = radians(106 - 14 - 4)
    Iy, J = w * t ** 3 / 12, w * t ** 3 * (1 / 3 - 0.21 * t / w)
    n = 60
    K = np.zeros((3 * (n + 1),) * 2)                                                # deflection z, turn about x, turn about y
    for i in range(n):
        a0, a1 = th * i / n, th * (i + 1) / n
        x0, y0, x1, y1 = R * cos(a0), R * sin(a0), R * cos(a1), R * sin(a1)
        L = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
        c, s = (x1 - x0) / L, (y1 - y0) / L
        a, b, d = 12 * E * Iy / L ** 3, 6 * E * Iy / L ** 2, E * Iy / L
        q = G * J / L
        k = np.array([[a, 0, b, -a, 0, b], [0, q, 0, 0, -q, 0], [b, 0, 4 * d, -b, 0, 2 * d], [-a, 0, -b, a, 0, -b], [0, -q, 0, 0, q, 0], [b, 0, 2 * d, -b, 0, 4 * d]])
        T1 = np.array([[1, 0, 0], [0, c, s], [0, -s, c]])                           # local: slope positive = dz/ds
        T1[2] *= 1
        T = np.zeros((6, 6)); T[:3, :3] = T1; T[3:, 3:] = T1
        ix = list(range(3 * i, 3 * i + 6))
        K[np.ix_(ix, ix)] += T.T @ k @ T
    free = list(range(3, 3 * n))
    u = np.zeros(3 * (n + 1)); u[3 * n] = 1.0
    u[free] = np.linalg.solve(K[np.ix_(free, free)], -K[np.ix_(free, [3 * n])][:, 0])
    f = K @ u
    M = max(abs(f[2]), abs(f[1]), sqrt(f[1] ** 2 + f[2] ** 2))
    return 3 * f[3 * n], M / (w * t * t / 6) / E                                    # N per mm for three arms; strain at the root per mm


SINK = (CSK - 5.6) / 2                      # a real head (dia 5.6 here) lies this deep in its countersink of dia 6.4


def main():
    P = {p.no: p.body for p in make()}
    B = bought()
    motor = compound([B[k] for k in B if k.startswith("Motor")])
    batt = compound([B["Battery cells"], B["Battery protection strip"]]).translate(V(0, 0, H_UP))
    pad = B["Foil-faced foam pad"].translate(V(0, 0, H_UP))
    pcb, usb, tall, led = board20()
    wheel = compound([P["A13"], P["A16"]])
    m2 = compound([R5.screw(2.0, 5.0, 3.8, 1.3, *polar_xy(6, 45 + 90 * i), Z_BLOCK, False, .75) for i in range(4)])
    body_s = compound([cone(5.6, 3.0, Z_CSK + SINK, Z_CSK + SINK + 1.3, *polar_xy(R_FEET, a)).fuse(cylinder(1.3, Z_CSK + SINK, Z_CSK + SINK + 20, *polar_xy(R_FEET, a))) for a in A_BOSS])      # M3 x 20, core of the thread
    neck_s = compound([cone(3.0, 5.6, Z_FL - SINK - 1.3, Z_FL - SINK, *polar_xy(R_NECK_S, a)).fuse(cylinder(1.3, Z_FL - SINK - 10, Z_FL - SINK, *polar_xy(R_NECK_S, a))) for a in A_NECK])     # M3 x 10

    print("--- everything at home")
    A = dict(P, motor=motor, battery=batt, pad=pad, pcb=pcb, socket=usb, parts=tall, LEDs=led, m2=m2, body_screws=body_s, neck_screws=neck_s)
    ks = list(A)
    worst = max((vol(A[a], A[b]), a, b) for i, a in enumerate(ks) for b in ks[i + 1:] if {a, b} != {"m2", "motor"})
    row(worst[0] < 0.05, "largest overlap of any two pieces %.3f mm3 (%s, %s)" % worst)
    print("--- build order")
    sweep("motor up into the roof", motor, [("A11", P["A11"])], np.arange(-18, 0.1, 2))
    drv = compound([cylinder(2.1, Z_BLOCK + 0.01, 60, *polar_xy(6.0, 45 + 90 * i)) for i in range(4)])
    row(vol(drv, P["A11"]) < 0.01, "motor screws: a driver of dia 4.2 reaches all four from the neck")
    sweep("wheel up onto the motor", wheel, [("A11", P["A11"])], np.arange(-18, 0.1, 2))
    drv = compound([cylinder(1.9, -20, 13.59, x, 0) for x in (-2.5, 2.5)])
    row(vol(drv, wheel) < 0.01, "wheel screws: a driver reaches both from below while the vent plate is off")
    sweep("vent plate up over the wheel", P["A10"], [("A11", P["A11"]), ("wheel", wheel), ("motor", motor)], np.arange(-18, 0.1, 1))
    drv = compound([cylinder(3.0, -40, Z_CSK, *polar_xy(R_FEET, a)) for a in A_BOSS])
    row(vol(drv, P["A9"]) < 0.01, "body screws: a driver of dia 6 reaches all three from below")
    sweep("head down onto the neck", P["A12"], [("A11", P["A11"])], (0, 2, 6, 12))
    drv = compound([cylinder(3.1, Z_FL + 0.01, 70, *polar_xy(R_NECK_S, a)) for a in A_NECK])
    row(vol(drv, P["A12"]) < 0.01, "neck screws: a driver of dia 6.2 reaches all three from above")

    print("--- countersunk screws with real heads, seated: tip against the end of its hole")
    for nm, z0, end, L in (("body screws M3 x 20", Z_CSK, Z_ROOF0 + 2.6, 20), ("neck screws M3 x 10", -Z_FL, -(Z_HEAD - 9.6), 10)):
        for dk in (5.5, 6.0):
            tip = z0 + (CSK - dk) / 2 + L
            row(end - tip >= 0.3, "%s, head dia %.1f: %.2f left in front of the tip (a 0.4 longer screw leaves %.2f)" % (nm, dk, end - tip, end - tip - 0.4))
    print("--- one position only for A10")
    for a in (120, 240):
        q = P["A10"].rotate(O, Z, a)
        row(vol(q, P["A11"]) > 5, "A10 turned by %d degrees: its pip meets the roof (%.1f mm3), it stands 1.0 off" % (a, vol(q, P["A11"])))
    print("--- fan wheel")
    W = rz(wheel)
    for n in ("A10", "A11"):
        d, i = cKDTree(rz(P[n])).query(W)
        k = int(d.argmin())
        row(d[k] >= 0.8, "wheel turns free of %s: %.2f (at r %.1f, z %.1f), any angle" % (n, d[k], *W[k]))
    f = P["A10"].intersect(cylinder(35, 9.0, 9.1))
    ap = pi * 30.7 ** 2 - f.intersect(cylinder(30.7, 8, 10)).Volume() / 0.1
    row(ap > 2124 * 0.95, "grille open %.0f mm2 (R5: 2432 up to r 35; the wheel's eye r 26: 2124)" % ap)

    print("--- USB cover")
    cv = P["A15"]
    zs = np.arange(0, 15.1, 0.5)
    o = [(vol(mv(cv, z), P["A12"]), z) for z in zs]
    row(vol(cv, P["A12"]) < 0.01, "cover shut: no overlap with the wall")
    row(all(v < 0.01 for v, z in o if z > 1.5), "cover goes in from above, before the board (free above the click)")
    print("      slide down, overlap mm3 by travel:", " ".join("%.1f:%.2f" % (t, vol(mv(cv, -t), P["A12"])) for t in np.arange(0, TRAVEL + 0.01, 0.4)))
    row(vol(mv(cv, -TRAVEL), P["A12"]) < 0.02, "cover open at %.1f: free" % TRAVEL)
    row(vol(mv(cv, -TRAVEL - 0.3), P["A12"]) > 0.3, "cover cannot go further down (tooth on the slot's floor)")
    row(vol(mv(cv, 0.4), mv(P["A14"])) > 0.3, "cover cannot come up out of the wall (top plate over it)")
    o = [vol(mv(cv, -t, 0, 0.6), P["A12"]) for t in (0, 3.6, TRAVEL)]
    row(min(o) > 1.0, "cover cannot be pulled out backwards (moved out 0.6: overlap %.2f shut, %.2f half, %.2f open)" % tuple(o))
    row(vol(mv(cv, -TRAVEL), P["A11"]) < 0.01 and vol(mv(cv, -TRAVEL), P["A14"]) < 0.01, "open cover clear of roof, neck and top plate")
    row(vol(cv, usb) < 0.01 and all(vol(mv(cv, -t), usb) < 0.01 for t in np.arange(0, 7.3, 0.6)), "cover passes the socket")
    ts, ys = np.arange(0, TRAVEL + 0.01, 0.3), np.arange(0, 0.81, 0.05)
    slot = P["A12"].intersect(box(-2.6, 2.6, 40, 50, 38, 60))                       # slot and clicks only
    side = P["A12"].cut(box(-7.0, 7.0, 40, 50, 38, 60))                             # the two dovetails only
    need = max(min(float(y) for y in ys if vol(mv(cv, -t, 0, y), slot) < 0.003) for t in ts)
    free = max(float(y) for y in ys if vol(mv(cv, -3.6, 0, y), side) < 0.003)
    bend = max(0.0, need - free)
    eps = 6 * 1.0 * bend / (2 * CV_HW) ** 2
    row(0.05 <= bend and eps < 0.01, "over a click the cover moves out %.2f: %.2f is play, %.2f is bending, strain %.2f %% along the layers (plate 20 wide, 1.0 thick, calculated)" % (need, free, bend, 100 * eps))
    zc, ym = Z_BD1 + 0.78, 46.08 + Y_BD
    plug = box(-6.25, 6.25, ym + 0.35, ym + 25, zc - 3.5, zc + 3.5)
    plug = plug.fuse(cq.Workplane("XZ").center(0, zc).slot2D(8.25, 2.4).extrude(6.0).val().translate(V(0, ym + 0.5, 0)))
    for n, s in (("A12", P["A12"]), ("A14", P["A14"]), ("open cover", mv(cv, -TRAVEL))):
        v = vol(plug, s)
        row(v < 0.05, "plug body 12.5 x 7 pushed in to 0.35 from the socket's mouth, against %s: %.3f mm3" % (n, v))

    print("--- motor wires (three, dia 1.35)")
    L = []
    for i in range(3):
        o = (i - 1) * 1.5
        f = lambda r, z: (*[p + q for p, q in zip(polar_xy(r, A_WIRE), polar_xy(o * (2.2 / 1.5 if r > 20 else 1), A_WIRE - 90))], z)       # noqa: E731,B023
        L.append(R5.poly_wire([(o, 10.1, 27.4), (o, 12.0, 27.4), (o, 12.0, 30.0), f(12.6, 36.0), f(12.6, 40.2), f(13.6, 40.95), f(16, 40.95), f(38.6, 40.95), f(39.8, 42.6), f(42.3, 47.4), f(42.3, 50.8), f(39.6, 50.8)], 1.35))
    w = max((vol(s, A[k]), k) for s in L for k in ("A11", "A12", "A13", "A14", "A15", "battery", "pcb", "socket", "parts", "LEDs"))
    row(w[0] < 0.05, "wires lie free from the motor through neck, trench and notch to the pads: largest overlap %.3f mm3 (%s)" % w)

    print("--- battery, board, top plate")
    sweep("battery down", compound([batt, pad]), [("A12", P["A12"]), ("cover", cv)], np.arange(0, 16.1, 2))
    sweep("board down", compound([pcb, usb]), [("A12", P["A12"]), ("cover", cv), ("battery", batt)], np.arange(0, 8.1, 0.5))
    seat = pcb.intersect(P["A12"].translate(V(0, 0, 0.05)))
    row(seat.Volume() / 0.05 > 100, "board rests on %.0f mm2 of ledge" % (seat.Volume() / 0.05))
    row(vol(pcb.rotate(O, Z, 1.5), P["A12"]) > 0.05 and vol(pcb.rotate(O, Z, -1.5), P["A12"]) > 0.05, "board cannot turn (keys in its four notches)")
    top = P["A14"]
    env = [("A12", P["A12"]), ("board", compound([pcb, usb, tall, led])), ("cover", cv)]
    sweep("top plate down, turned %+.0f" % LK_TURN, mv(top, 0, LK_TURN), env, np.arange(0, 8.1, 0.5))

    def lift(a):
        """least play needed: how far the plate must be pressed down (its lugs bend) to pass at this angle"""
        lug = mv(compound(lugs()), 0, a)
        for d in np.arange(0, 0.6, 0.05):
            if vol(mv(lug, -d), P["A12"]) < 0.003:
                return round(float(d), 2)
        return 9.0
    al = [14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1.5, 1, 0.5, 0]
    L = [lift(a) for a in al]
    print("      lugs must give, by angle: " + " ".join("%g:%.2f" % q for q in zip(al, L)))
    row(max(L) <= 0.3 and max(L) >= 0.1 and L[-1] == 0, "top plate turns shut over a click of %.2f and sits free at home" % max(L))
    row(vol(mv(top, 0, -0.6), P["A12"]) > 0.02, "stop at home: it cannot turn further")
    row(vol(mv(top, 0.5), P["A12"]) > 0.5, "shut plate cannot be lifted")
    row(max(vol(mv(top, 0, a), s) for a in range(0, 15, 2) for n, s in env[1:]) < 0.01, "turning plate touches no part of the board and not the cover")
    ang = lambda x, y: degrees(atan2(y - Y_BD, x)) % 360                            # noqa: E731
    H, D = hole_xy(), led_xy()
    row(vol(compound([cylinder(0.75, Z_BD1, 60, x, y) for x, y in H]), top) < 0.001, "36 light holes, one even ring, open right through")
    far = [(ang(*h), ang(*d)) for h, d in zip(H, D) if hypot(h[0] - d[0], h[1] - d[1]) > 0.3]
    row(len(far) == 5 and all(any(p0 + 1 < min(q) and max(q) < p1 - 1 for p0, p1 in LIGHT_POCKETS) for q in far), "31 LEDs right under their hole; the five near the socket share a pocket with theirs (hole, LED): " + " ".join("%.0f:%.1f" % q for q in far))
    row(vol(compound([cylinder(0.35, Z_BD1 + 0.73, Z_PL0 + 1.3, x, y) for x, y in D]), top) < 0.001, "every LED shines into its funnel or pocket")
    for dr, nm in ((40.5 - 40.9, "r 40.5"), (41.8 - 40.9, "r 41.8")):
        c = compound([cylinder(0.2, Z_BD1 + 0.73, 60, *[q + d for q, d in zip((x, y), polar_xy(dr, a))]) for (x, y), (a, _) in zip(led_xy(), leds()) if not 70 < a < 120])
        row(vol(c, top) < 0.6 * vol(c, box(-60, 60, -60, 60, Z_PL0, Z_LID)), "LEDs at %s still shine straight into the funnels" % nm)
    # measured on the shapes: lowest point of the pip over the switch's stem, lowest point of the lugs over the board
    pip = top.intersect(cylinder(1.3, Z_BD1, Z_PL0, 0, Y_BD)).BoundingBox().zmin - (Z_BD1 + 1.5)
    hold = top.intersect(ring(42.8, 43.5, Z_BD1 - 1, Z_BD1 + 1.5)).BoundingBox().zmin - Z_BD1
    row(0.05 <= pip <= 0.15, "gap between switch and pip %.2f" % pip)
    row(0.2 <= hold <= 0.4, "lugs hold the board down with %.2f of play (taken up by three dots of silicone under the board)" % hold)
    env5 = ring(3.6, 41.9, Z_BD1, Z_BD1 + 2.5)
    row(vol(env5, top) < 0.01, "room for parts up to 2.5 high anywhere on the board between r 3.6 and 41.9 (tallest: controller 2.40)")

    print("--- button (calculated, est.)")
    k, e = button()
    for t in (0.35, 0.6):
        print("      pressed %.2f: arms %.2f N, with the switch %.2f N, strain at the arm's root %.2f %%" % (t, k * t, k * t + 1.6, 100 * e * t))
    row(2.0 <= k * 0.35 + 1.6 <= 4.0 and e * 0.6 <= 0.01, "button works at 2 to 4 N, strain under 1 % along the layers")
    print("%d check(s) failed" % len(BAD))
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
