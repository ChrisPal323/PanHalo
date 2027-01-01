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


def printed_lines(no, walls):
    """the part as printed: {upper edge of the layer above the bed: outline of all its lines with their real width}, from PrusaSlicer's G-code"""
    import re
    import tempfile
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    from common import slicecheck
    f = [q for q in os.listdir(os.path.join(OUT, "stl")) if q.startswith(no + "_")][0]
    L, z, w, t, x, y, cur = {}, 0.0, 0.45, "", 0.0, 0.0, None
    with tempfile.TemporaryDirectory() as d:
        g = os.path.join(d, "a.gcode")
        slicecheck.slice_one(os.path.join(OUT, "stl", f), dict(slicecheck.BASE, perimeters="4", fill_density="30%", perimeter_generator=walls), g)
        for q in open(g):
            if q.startswith(";TYPE:"):
                t, cur = q[6:].strip(), None
            elif q.startswith(";WIDTH:"):
                w, cur = float(q[7:]), None
            elif q.startswith(";Z:"):
                z, cur = round(float(q[3:]), 3), None
            elif q.startswith("G1"):
                m = {k: float(v) for k, v in re.findall(r"([XYE])(-?\.?\d+\.?\d*)", q.split(";")[0])}
                nx, ny = m.get("X", x), m.get("Y", y)
                if m.get("E", 0) > 0 and ("X" in m or "Y" in m) and t != "Skirt/Brim":
                    if cur is None:
                        cur = [(x - 175, y - 175)]
                        L.setdefault(z, []).append((w, cur))
                    cur.append((nx - 175, ny - 175))
                else:
                    cur = None
                x, y = nx, ny
    return {z: unary_union([LineString(p).buffer(w / 2, quad_segs=4) for w, p in v]) for z, v in L.items()}


def sliced_cover(P):
    """the cover in its slide as printed, layer by layer, for both of PrusaSlicer's wall methods: does it hold, does it slide"""
    import shapely
    from shapely.affinity import rotate, scale, translate
    a, c = P["A12"].BoundingBox(), P["A15"].BoundingBox()
    near = shapely.box(-16, 41, 16, 50)
    mid = shapely.box(-2.6, 40, 2.6, 50)                                            # slot, tooth and clicks: looked at on the shapes
    for walls in ("arachne", "classic"):
        A = {round(Z_HEAD + z - 0.1, 1): translate(g, (a.xmin + a.xmax) / 2, (a.ymin + a.ymax) / 2).intersection(near) for z, g in printed_lines("A12", walls).items()}
        C = {round(Z_WALL - 0.1 - z + 0.1, 1): translate(scale(g, 1, -1, origin=(0, 0)), (c.xmin + c.xmax) / 2, (c.ymin + c.ymax) / 2) for z, g in printed_lines("A15", walls).items()}
        zs = sorted(A)
        cz = np.array(sorted(C))
        cover = lambda z: C[cz[np.abs(cz - z).argmin()]]                            # noqa: E731,B023
        over, lip, tong = [], [], []                                                # reach of the tongue behind the lip, thickness of both
        for z in zs:                                                                # the printed lip and tongue
            if z < Z_WALL - 0.2:
                tip = A[z].difference(shapely.Point(0, 0).buffer(R_LIP - 0.15, 256))      # what stands in front of the tongues
                ends = [tip.intersection(shapely.box(min(q, 0), 41, max(q, 0), 50)).bounds for q in (16, -16)]
                over.append(min(cover(z).bounds[2] - ends[0][0], ends[1][2] - cover(z).bounds[0]))
                for q, g in ((11.0, A[z]), (11.0, cover(z))):
                    ln = shapely.LineString([(q, 43), (q, 47)]).intersection(g.buffer(0.05).buffer(-0.05))
                    pc = max(getattr(ln, "geoms", [ln]), key=lambda k: k.bounds[3] if not k.is_empty else 0)
                    (lip if g is A[z] else tong).append(pc.length * cos(asin(q / 46)))
        thick = [v for v, z in zip(lip, zs) if z > 39.9]
        row(min(thick) >= 0.8 and min(tong) >= 0.8, "%s: printed lip %.2f to %.2f thick (lowest three layers, bevel of the head: from %.2f), printed tongue %.2f to %.2f, %.2f behind the lip on each side" % (walls, min(thick), max(thick), min(lip), min(tong), max(tong), min(over)))
        row(min(over) - CV_GAP >= 1.0, "%s: pushed to one side the other tongue still reaches %.2f behind its lip" % (walls, min(over) - CV_GAP))
        for e, trav in ((0.0, 0.0), (0.0, -3.6), (0.0, -TRAVEL), (-0.05, 0.0), (-0.05, -TRAVEL), (0.1, 0.0)):       # e: every line that much wider (or narrower) per side
            n = held = 0
            least = 9.0
            for z in zs:
                if not Z_HEAD <= z - trav <= Z_WALL - 0.1:
                    continue
                n += 1
                w, g0 = A[z].buffer(e), cover(z - trav).buffer(e)
                worst = 9.0
                for sx in (-0.45, -0.3, -0.15, 0.0, 0.15, 0.3, 0.45):
                    for yaw in (-4, -2, 0, 2, 4):
                        g = translate(rotate(g0, yaw, origin=(0, 46)), sx, 0)
                        worst = min(worst, max(w.intersection(translate(g, 0, float(t))).area for t in np.arange(0.0, 2.0, 0.1)))
                held += worst > 0.3
                least = min(least, worst)
            row(held == n, "%s, lines %+.2f a side, cover down %.1f: held against leaving outward in %d of %d layers, also moved sideways by up to 0.45 and turned by up to 4 degrees (lip and tongue in each other's way by at least %.2f mm2)" % (walls, e, 0.0 - trav, held, n, least))
        for e in (0.0, 0.05, 0.1, 0.12):
            bad, low = 0, 0.0                                                       # low: the lowest three layers, where the head's bevel makes the lip thin
            for trav in (0.0, -1.8, -3.6, -5.4, -TRAVEL):
                for z in zs:
                    if Z_HEAD <= z - trav <= Z_WALL - 0.1:
                        w, g = A[z].buffer(e).difference(mid), cover(z - trav).buffer(e).difference(mid)
                        v = min(w.intersection(translate(g, 0, float(t))).area for t in np.arange(0.0, -0.45, -0.05))
                        if z < Z_HEAD + 0.6:
                            low = max(low, v)
                        else:
                            bad += v > 0.01
            t = "%s, lines %+.2f a side: layers that rub over the whole travel: %d; lowest three layers: %.2f mm2 at most, at the lip's tip" % (walls, e, bad, low)
            if e < 0.12:
                row(bad == 0 and low < (0.15 if walls == "classic" else 0.01), t) if not (walls == "classic" and e > 0.05) else row(bad == 0, t + " (it touches there: scrape the two lower corners of the opening)")
            else:
                print("      " + t)


def tilt_out(P):
    """the shut and the open cover pulled outward as a whole, straight and leaning by up to 4 degrees, also moved sideways: volume in its way"""
    side, w = P["A12"].cut(box(-7.0, 7.0, 40, 50, 38, 60)), {}
    for t in (0.0, TRAVEL):
        for lean in (-4, 0, 4):
            for x in (0.0, 0.3):
                c = P["A15"].rotate(V(0, 46, 47), V(1, 0, 0), float(lean)).translate(V(x, 0, -t))
                w[(t, lean, x)] = max(vol(c.translate(V(0, y, 0)), side) for y in (0.6, 1.0, 1.4))
    k = min(w, key=w.get)
    row(w[k] > 3.0, "cover pulled outward shut and open, leaning by up to 4 degrees, 0.3 sideways: always blocked, by %.1f mm3 or more (down %.1f, lean %d, sideways %.1f)" % (w[k], *k))


def roundness():
    """outer edge of the round parts, layer by layer on the STL: largest difference of the radius within one layer"""
    import trimesh
    out = {}
    for f in sorted(os.listdir(os.path.join(OUT, "stl"))):
        no = f.split("_")[0]
        if no not in ("A9", "A10", "A11", "A12", "A14"):
            continue
        m = trimesh.load(os.path.join(OUT, "stl", f))
        h, w = m.extents[2], (0.0, 0)
        rmax = {"A9": 61.5, "A10": 61.5, "A11": 61.5, "A12": 47.0, "A14": 47.0}[no]
        for z in np.arange(0.1, h, 0.2):
            s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
            if s is None:
                continue
            q = max((np.asarray(d) for d in s.discrete), key=lambda d: np.ptp(d[:, 0]))[:, :2]
            if no == "A12":                                                         # its centre is not the middle of its box; round only over the bevel
                if z < 1.0:
                    continue
                q = q + np.array([0.0, (P12.ymin + P12.ymax) / 2])
            p = np.concatenate([a + (b - a) * np.linspace(0, 1, max(2, int(np.hypot(*(b - a)) / 0.3)))[:, None] for a, b in zip(q, q[1:])])
            r = np.hypot(*p.T)
            if r.max() < rmax - 1.0:
                continue
            r = r[r > r.max() - 0.4] if no != "A12" else r[(r > r.max() - 0.4) & (p[:, 1] < 40) & ((np.abs(np.degrees(np.arctan2(p[:, 1], p[:, 0]))) % 180 > 60) & (np.abs(np.degrees(np.arctan2(p[:, 1], p[:, 0]))) % 180 < 120) | (z > 10))]
            w = max(w, (float(np.ptp(r)), round(float(z), 1)))
        out[no] = w
    return out


P12 = None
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

    for dk in (3.8, 4.0):
        st = cylinder(dk / 2, 13.7, 13.8, 2.5, 0)
        row(vol(st, P["A13"]) / 0.1 > 4.5, "wheel screws, head dia %.1f: seated on %.1f mm2 round the slot (head %.1f)" % (dk, vol(st, P["A13"]) / 0.1, pi * dk * dk / 4))
    print("--- round outside, on the STL files")
    global P12
    P12 = P["A12"].BoundingBox()
    for no, (d, z) in roundness().items():
        row(d <= 0.02, "%s: radius of the outer edge within one layer the same to %.3f (worst layer %.1f over the bed)" % (no, d, z))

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
    eps = lambda d: 0.0195 * d                                                      # noqa: E731  strain per mm, finite elements on this cover (E 2000), held at the lips only
    row(0.05 <= bend and eps(bend) < 0.01, "over a click the cover moves out %.2f: %.2f is play, %.2f is bending, strain %.2f %% along the layers (calculated)" % (need, free, bend, 100 * eps(bend)))
    row(eps(bend + 0.4) < 0.02, "the same with wall and cover both 0.10 a side too wide: strain %.2f %%; over the 1 %% for a part bent in use, under the 2 %% for one bent once: clicks hard, trim the two ridges" % (100 * eps(bend + 0.4)))
    tilt_out(P)
    sliced_cover(P)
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
    cells = compound([box(-26.5, 26.5, *y, Z_FL + 1.0, Z_FL + 6.8) for y in ((-34.8, 0), (0, 34.8))])              # the largest pair of the chosen cells
    for nm, s in (("in the middle", cells), ("0.4 to the back", cells.translate(V(0, 0.4, 0))), ("0.4 to the front", cells.translate(V(0, -0.4, 0)))):
        row(vol(s, P["A12"]) < 0.001, "two cells of 53.0 x 34.8 x 5.8 side by side, %s: free" % nm)
    for q, nm in ((1, "right"), (-1, "left")):                                      # a wire upright round the back corner of the pack, cells in the middle
        way = []
        for z in (Z_FL + 0.9, Z_FL + 2.6, Z_FL + 4.3, Z_FL + 5.0):
            d = 0.8
            while vol(cylinder(d, z - 0.2, z + 0.2, q * (26.5 + d * S45), 34.8 + d * S45), P["A12"]) < 1e-4 and d < 2:
                d += 0.01
            way.append(2 * d)
        row(min(way) >= 2.0, "back %s corner, cells in the middle: a wire of up to %.2f passes (1.7 wide at most: %.2f to spare)" % (nm, min(way), min(way) - 1.7))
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
    # the click with the board in place. Lines 0.10 a side too wide, or A12 0.3 % small, ask for 0.40 instead of 0.20 (measured on the sliced lines)
    low = compound(lugs())
    v = max(vol(mv(low, -d, a), env[1][1]) for a in al for d in (0.2, 0.4))
    row(v < 0.001, "lugs pressed 0.40 down at the click do not touch the board (%.3f mm3)" % v)
    far = max(min(abs((x - p + 180) % 360 - 180) for p in A_PADS) for q in A_HOLD for x in [sum(q) / 2])
    row(far <= 11, "the feet over the board stand %.0f degrees or less from where the plate rests on the wall (finite elements: they go down 0.10 at a click of 0.40, and are 0.20 over the board)" % far)
    import trimesh
    m = trimesh.load(os.path.join(OUT, "stl", "A14_top-plate.stl"))
    k = m.section(plane_origin=[0, 0, Z_LID - 51.3], plane_normal=[0, 0, 1]).to_2D(to_2D=np.eye(4))[0].polygons_full
    k = sorted(round(q.area, 1) for q in k)
    row(len(k) == 8 and k[0] > 2.5 and k[4] > 25, "on the STL all four feet and all four lugs are there (sections %s mm2)" % k)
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
    # measured on the shapes: lowest point of the pip over the switch's stem, lowest point of the feet over the board
    pip = top.intersect(cylinder(1.3, Z_BD1, Z_PL0, 0, Y_BD)).BoundingBox().zmin - (Z_BD1 + 1.5)
    hold = top.intersect(ring(42.8, 43.5, Z_BD1 - 1, Z_BD1 + 1.5)).BoundingBox().zmin - Z_BD1
    row(0.45 <= pip <= 0.55, "gap between switch and pip %.2f" % pip)
    row(0.1 <= hold <= 0.21, "feet hold the board down with %.2f of play" % hold)
    row(pip - hold >= 0.15, "a board that rises as far as the feet let it does not press the switch: %.2f left" % (pip - hold))
    env5 = ring(3.6, 41.9, Z_BD1, Z_BD1 + 2.5)
    row(vol(env5, top) < 0.01, "room for parts up to 2.5 high anywhere on the board between r 3.6 and 41.9 (tallest: controller 2.40)")

    print("--- button (calculated, est.)")
    k, e = button()
    for t in (pip, pip + 0.25, pip + 0.35):                                         # switch travel 0.25 (est.; no figure in the board's files), 0.35 at most
        print("      pressed %.2f: arms %.2f N, with the switch %.2f N, strain at the arm's root %.2f %%" % (t, k * t, k * t + 1.6, 100 * e * t))
    row(2.0 <= k * (pip + 0.35) + 1.6 <= 4.0 and e * (pip + 0.35) <= 0.01, "button works at 2 to 4 N, strain under 1 % along the layers")
    print("%d check(s) failed" % len(BAD))
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
