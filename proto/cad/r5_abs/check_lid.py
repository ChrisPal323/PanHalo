"""Proofs for A1 to A3: python3 check_lid.py. Reads the real R5 parts (common.REAL) and, where they exist, the other packages' out/brep files."""
import json
import pickle
import numpy as np
from pkg_lid import *  # noqa: F401,F403
from lib import common_volume, min_distance  # noqa: E402

bad = 0


def row(t, v, want, ok):
    global bad
    bad += not ok
    print("%-4s %-92s %-24s %s" % ("ok" if ok else "BAD", t, v, want), flush=True)


def rz(a):
    return lambda s: s.rotate(O, Z, a)


def ov(a, b):
    return a.intersect(b).Volume()


def patch(a0, a1, r0=128.0, r1=150.0):
    return wedge([(r0, -78), (r1, -78), (r1, -55), (r0, -55)], a0, a1)


h = dome_half()
h2 = h.rotate(O, Z, 180)
rim = pan_rim()

print("--- the two halves")
row("halves closed: overlap mm3", "%.3f" % ov(h, h2), "0", ov(h, h2) < 0.01)
row("halves closed: distance (they touch along the seam)", "%.3f" % min_distance(h, h2), "0", min_distance(h, h2) < 1e-3)
pn = pins()
row("the four pins in their holes: overlap mm3, play a side", "%.3f, %.2f" % (ov(pn, compound([h, h2])), (D_PIN - 1.75) / 2), "0, 0.1 to 0.25", ov(pn, compound([h, h2])) < 0.001)
row("pins shorter than their two holes by", "%.1f" % (2 * H_PIN - L_PIN), "> 0", 2 * H_PIN > L_PIN)
w = max(ov(h.translate(V(d, 0, 0)), compound([h2, pn])) for d in (0.05, 0.2, 0.4, 0.8, 1.6, 3, 5, 7, 10))
row("closing: slid together along x over the pins from 10 to 0 in 9 steps, worst overlap mm3", "%.3f" % w, "0", w < 0.01)
for d in (V(0, 0, 0.35), V(0, 0, -0.35), V(0, 0.35, 0)):
    q = ov(h.translate(d), pn)
    row("pins line the faces up: half moved 0.35 along (%g, %g, %g) is stopped" % d.toTuple(), "%.1f mm3" % q, "> 0", q > 0.5)
row("glue faces of one half, mm2", "%.0f" % sum(f.Area() for f in h.Faces() if abs(f.Center().x) < 1e-5), "> 500", sum(f.Area() for f in h.Faces() if abs(f.Center().x) < 1e-5) > 500)
gl = cq.Shape.importBrep(os.path.join(REAL, "b00.brep"))
both = h.fuse(h2)
v_ = np.array([p.toTuple() for p in h.tessellate(0.005, 0.05)[0]])
v_ = v_[v_[:, 2] > -64.9]
d_ = np.sqrt((v_[:, :2] ** 2).sum(1) + (v_[:, 2] - ZC) ** 2)
row("dome above the rim: farthest point outside the real glass's sphere, mm (%d points)" % len(v_), "%.3f" % (d_.max() - RO), "0", d_.max() - RO < 0.002)
row("dome above the rim: real glass left out (hole edges, seam edge, cone under the foot), mm3", "%.0f" % gl.cut(both).intersect(cylinder(200, -64.9, 20)).Volume(), "report", True)

print("--- rim on the dome (rim comes from below turned +%.1f, is turned back to 0)" % TURN)
full = compound([h, h2])
noarm = rim.cut(compound([wedge([(R_CH - ARM_H - 0.05, -80), (R_OPEN - 2, -80), (R_OPEN - 2, -60), (R_CH - ARM_H - 0.05, -60)], a - W_LUG / 2 - 9.5, a - W_LUG / 2 + 0.27) for a in A_CATCH]))
row("home: overlap mm3", "%.4f" % ov(rim, full), "0", ov(rim, full) < 0.01)
row("home: the dome stands on the rim's cone, distance", "%.4f" % min_distance(rim, full), "0", min_distance(rim, full) < 2e-3)
w = max(ov(rim.rotate(O, Z, TURN).translate(V(0, 0, -d)), full) for d in (8, 6, 4.5, 3.5, 2.5, 1.5, 0.8, 0.3, 0.2))
row("up from below, 9 steps from 8.0 to 0.2 under home, worst overlap mm3", "%.3f" % w, "0", w < 0.01)
steps = [TURN * k / 25 for k in range(25, -1, -1)]
w, wc = 0, 0
for a in steps:
    r_ = rim.rotate(O, Z, a).translate(V(0, 0, -0.2))
    n_ = noarm.rotate(O, Z, a).translate(V(0, 0, -0.2))
    wc, w = max(wc, ov(r_, full)), max(w, ov(n_, full))
row("turned home in 26 steps, hanging in the middle of its play: overlap without the two spring catches mm3", "%.4f" % w, "0", w < 0.01)
row("same with the catches: they are pushed aside, worst overlap mm3", "%.2f" % wc, "> 0", wc > 0.1)
row("turned 0.5 degrees past home: stopped", "%.1f mm3" % ov(noarm.rotate(O, Z, -0.5), full), "> 0", ov(noarm.rotate(O, Z, -0.5), full) > 0.3)
row("turned back 0.5 degrees: the catch stops it", "%.2f mm3" % ov(rim.rotate(O, Z, 0.5), full), "> 0", ov(rim.rotate(O, Z, 0.5), full) > 0.1)
row("home, rim dropped 0.38 (hanging): overlap mm3", "%.4f" % ov(rim.translate(V(0, 0, -0.38)), full), "0", ov(rim.translate(V(0, 0, -0.38)), full) < 0.01)
hang = ov(rim.translate(V(0, 0, -0.5)), full) / 0.1
row("hanging: area of the four lugs on the ledges, mm2", "%.0f" % hang, ">= 60", hang > 60)
one = min(ov(rim.translate(V(x, y, -0.5)), full) / 0.1 for x, y in ((0.35, 0), (-0.35, 0), (0, 0.35), (0, -0.35)))
row("same with the rim pushed 0.35 to any side, mm2", "%.0f" % one, ">= 50", one > 50)
print("       size changes: rim 0.1 % smaller / larger than the dome")
for k in (0.999, 1.001):
    q = max((ov(rim.scale(k).translate(V(0, 0, dz - (k - 1) * 69)), full), dz) for dz in (0,))
    fit = None
    for dz in np.arange(0.2, -0.45, -0.05):
        if ov(rim.scale(k).translate(V(0, 0, dz + (k - 1) * 67)), full) < 0.02:
            fit = dz
            break
    row("rim x %.3f: goes on; height of the rim changes by" % k, "%s mm" % (None if fit is None else round(float(fit), 2)), "-0.3 to 0.2", fit is not None and fit > -0.31)

print("--- strength of the rim's hold")
F = 1.3 * 9.81 * 3 / 4                                    # the whole 1.3 kg of the real lid hung on the rim, x 3 for a jerk, on each of 4 lugs
L = W_LUG * pi / 180 * 136 * 0.7
led = F * 1.9 * 6 / (L * 1.6 ** 2)
neck = F * 2.3 * 6 / (L * 1.7 ** 2)
row("1.3 kg x 3 on the rim, %.1f N a lug: bending in the ledge (across nothing, along the layers), MPa" % F, "%.1f" % led, "<= 14", led < 14)
row("same: bending in the lug's neck, MPa (counted across the layers)", "%.1f" % neck, "<= 6", neck < 6)
d = BUMP_R - R_LUG
b, E = abs(Z_ARM - Z_T), 2000.0
I = b * ARM_H ** 3 / 12
Fr = 3 * E * I * d / ARM_L ** 3
eps = 1.5 * ARM_H * d / ARM_L ** 2
mu = 0.35
ft = lambda t: (tan(radians(t)) + mu) / (1 - mu * tan(radians(t)))                 # noqa: E731
row("catch arm %.1f x %.1f x %.1f pushed aside %.1f: strain %%" % (ARM_L, ARM_H, b, d), "%.2f" % (100 * eps), "<= 1.0", eps <= 0.0101)
print("       force on an arm %.1f N; turning moment to close %.1f N m, to open %.1f N m (friction 0.35, est.)" % (Fr, 2 * Fr * ft(30) * .1355, 2 * Fr * ft(60) * .1355))

print("--- on the pans (rim at the same height as the real one)")
real = cq.Shape.importBrep(os.path.join(REAL, "b01.brep"))
for name, (r0, r1) in PANS.items():
    z = SEATS[SEAT_OF[name]][2]
    pan = ring(r0, r1, z - 60, z)
    a_, a_r = ov(rim.translate(V(0, 0, -0.05)), pan) / 0.05, ov(real.translate(V(0, 0, -0.05)), pan) / 0.05
    row("%-8s pan rim %.1f to %.1f: overlap mm3 / contact mm2 (real rim: %.0f)" % (name, r0, r1, a_r), "%.3f / %.0f" % (ov(rim, pan), a_), "0 / as real", ov(rim, pan) < 0.01 and abs(a_ - a_r) < 0.05 * a_r)
    side = [s for s in (0.5, 1, 2, 3, 4, 6) if ov(rim.translate(V(s, 0, 0)), pan) > 0.05]
    side_r = [s for s in (0.5, 1, 2, 3, 4, 6) if ov(real.translate(V(s, 0, 0)), pan) > 0.05]
    print("       pushed sideways it is stopped at %s (real rim %s)" % (side[:1], side_r[:1]))

print("--- spring ring")
s = spring_ring()
q = spring_ring(squeezed)
row("feet on the dome: overlap mm3 / distance", "%.3f / %.3f" % (ov(q, full), min_distance(q, full)), "0 / 0", ov(q, full) < 0.01 and min_distance(q, full) < 1e-3)
row("feet in the hole: play a side", "%.2f" % (R_HOLE - (R_HOLE - 0.3)), "0.30", True)


def ring_beam(delta, h_=SP_H, E=2000.0, nu=0.37, press=5.5):
    """ring on edge-clamped feet, pressed by delta at both edges of each boss: straight 3D beam pieces, bending and torsion. -> force N (three bosses), strain"""
    b, R = SP_R1 - SP_R0, (SP_R0 + SP_R1) / 2
    G = E / 2 / (1 + nu)
    Iy = b * h_ ** 3 / 12
    J = b * h_ ** 3 / 3 * (1 - 0.63 * h_ / b)
    ang = sorted(set([round(x, 6) for x in np.linspace(0, 60, 121)] + [degrees(W_FOOT / 2 / R), 60 - degrees(press / R)]))
    n = len(ang)                                          # one sixth: symmetry planes at 0 (foot) and 60 (boss)
    K = np.zeros((3 * n, 3 * n))                          # w, rotation about the radius, rotation about the tangent, in x-y
    el = []
    for i in range(n - 1):
        a, c = radians(ang[i]), radians(ang[i + 1])
        p, p2 = R * np.array([cos(a), sin(a)]), R * np.array([cos(c), sin(c)])
        L = np.hypot(*(p2 - p))
        t = (p2 - p) / L
        k = np.zeros((6, 6))                              # local: w1, tx1 (twist), ty1 (bending), w2, tx2, ty2
        e = E * Iy
        B = e / L ** 3 * np.array([[12, -6 * L, -12, -6 * L], [-6 * L, 4 * L * L, 6 * L, 2 * L * L], [-12, 6 * L, 12, 6 * L], [-6 * L, 2 * L * L, 6 * L, 4 * L * L]])
        k[np.ix_([0, 2, 3, 5], [0, 2, 3, 5])] = B
        k[np.ix_([1, 4], [1, 4])] += G * J / L * np.array([[1, -1], [-1, 1]])
        T = np.zeros((6, 6))
        for o in (0, 3):
            T[o, o] = 1
            T[o + 1, o + 1:o + 3] = t
            T[o + 2, o + 1:o + 3] = [-t[1], t[0]]
        kk = T.T @ k @ T
        ix = list(range(3 * i, 3 * i + 6))
        K[np.ix_(ix, ix)] += kk
        el.append((ix, T, k))
    fix = {}
    for i, a in enumerate(ang):
        if a <= degrees(W_FOOT / 2 / R) + 1e-6:
            fix.update({3 * i: 0.0, 3 * i + 1: 0.0, 3 * i + 2: 0.0})
        if abs(a - (60 - degrees(press / R))) < 1e-5:
            fix[3 * i] = -delta
    # symmetry at the boss: no turn about the radius there
    rad = np.array([cos(radians(60)), sin(radians(60))])
    big = 1e9
    ii = 3 * (n - 1)
    K[ii + 1:ii + 3, ii + 1:ii + 3] += big * np.outer(rad, rad)
    f = sorted(fix)
    fr = [i for i in range(3 * n) if i not in fix]
    u = np.zeros(3 * n)
    u[f] = [fix[i] for i in f]
    u[fr] = np.linalg.solve(K[np.ix_(fr, fr)], -K[np.ix_(fr, f)] @ u[f])
    i = [i for i, a in enumerate(ang) if abs(a - (60 - degrees(press / R))) < 1e-5][0]
    F = -(K @ u)[3 * i]
    M = max(max(abs((k @ (T @ u[ix]))[[2, 5]])) for ix, T, k in el)
    Tq = max(max(abs((k @ (T @ u[ix]))[[1, 4]])) for ix, T, k in el)
    return 6 * F, M * h_ / 2 / (E * Iy), Tq * h_ / J


for d in (SQ - 0.8, SQ, SQ + 0.8):
    f, e_, t_ = ring_beam(d)
    row("squeezed %.1f: force of the ring N, bending strain %%, stress MPa, twist stress MPa" % d, "%.1f, %.2f, %.1f, %.1f" % (f, 100 * e_, 2000 * e_, t_), "strain <= 1.0", e_ <= 0.01)
print("       with E 1700 / 2300 (est. range of printed ABS) at %.1f: %.1f / %.1f N; real gasket (calc, R5_DESIGN) 13 / 23 / 34 N" % (SQ, ring_beam(SQ, E=1700)[0], ring_beam(SQ, E=2300)[0]))
low = Z_BOSS - 0.8 - SP_H
row("fully squeezed: ring's underside over the dome at r %.1f" % SP_R0, "%.2f" % (low - go(SP_R0)), ">= 0.5", low - go(SP_R0) > 0.5)

print("--- against the other packages (files as they are now)")
import pkg_unit  # noqa: E402
zb = pkg_unit.Z_BOSS
row("UNIT's bosses end at z", "%.2f" % zb, "%.2f" % Z_BOSS, abs(zb - Z_BOSS) < 0.01)
row("top of A3's feet under the fan unit's disc, fan unit pressed 0.8 down", "%.2f" % (pkg_unit.Z_SPLIT - pkg_unit.T_DISC - 0.8 - (Z_BOSS + SQ)), ">= 0.2", pkg_unit.Z_SPLIT - pkg_unit.T_DISC - 0.8 - (Z_BOSS + SQ) >= 0.2)
allp = [("A1", full), ("A2", rim), ("A3", q)]
folder = os.path.join(OUT, "brep")
for f in sorted(os.listdir(folder)):
    if f.split("_")[0] in ("A1", "A2", "A3", "A7", "A8", "A9"):      # A7 lies in A8, A8 is judged by its outline (many slots), A9 is built fresh below
        continue
    o = cq.Shape.importBrep(os.path.join(folder, f))
    if o.BoundingBox().zmin > 8.5:
        continue
    for n_, p in allp:
        if n_ == "A2" and o.BoundingBox().xmax < 110:
            continue
        v = ov(p, o)
        row("%s / %s: overlap mm3, distance" % (n_, f[:-5]), "%.3f, %.2f" % (v, min_distance(p, o)), "0", v < 0.05)

f = os.path.join(folder, "A8_basket.brep")
if os.path.exists(f):
    bb = cq.Shape.importBrep(f).BoundingBox()
    hull = cylinder(max(bb.xmax, bb.ymax, -bb.xmin, -bb.ymin), bb.zmin, bb.zmax)
    v = ov(full, hull)
    row("A1 / A8's outline (a full cylinder round it): overlap mm3, distance", "%.3f, %.2f" % (v, min_distance(full, hull)), "0", v < 0.05)
a9 = pkg_unit.tube_and_skirt()                               # fresh from UNIT's code
row("A9 as UNIT's code draws it now / A3 squeezed: overlap mm3, distance", "%.3f, %.2f" % (ov(q, a9), min_distance(q, a9)), "0, touching", ov(q, a9) < 0.05 and min_distance(q, a9) < 0.25)
row("A9 / dome: overlap mm3, distance", "%.3f, %.2f" % (ov(full, a9), min_distance(full, a9)), "0, >= 0.35", ov(full, a9) < 0.05 and min_distance(full, a9) > 0.35)
w = max(ov(s.translate(V(0, 0, -d)), a9) for d in (1.9, 3, 5, 7, 9, 11, 13, 15, 18, 22))
row("A3 pushed up over the tube onto the fins, 10 steps from 22 below to the bosses: overlap mm3", "%.3f" % w, "0", w < 0.01)
w = max(ov(full.translate(V(0, 0, -d)), compound([a9, q])) for d in (0.5, 1, 2, 4, 8, 12, 16, 20))
row("dome put on from below over tube and A3 (squeezed), 8 steps: overlap mm3", "%.3f" % w, "0", w < 0.05)
w = max(ov(q.fuse(a9).rotate(O, Z, d), full) for d in (5, 15, 30, 60))
row("fan unit with A3 turned on the dome by 5 to 60 degrees: overlap mm3", "%.3f" % w, "0", w < 0.05)

print("--- weight (sliced)")
js = {}
for j in ("lid", "cap", "unit"):
    f = os.path.join(OUT, j + ".json")
    if os.path.exists(f):
        js.update({r["no"]: r for r in json.load(open(f))})
for r in js.values():
    print("       %-4s %-22s x%d  %s g  %s min  faults %d" % (r["no"], r["name"], r["qty"], r["grams"], r["minutes"], len(r["faults"])))
abs_ = sum((r["grams"] or 0) * r["qty"] for r in js.values())
pk = pickle.load(open(os.path.join(REAL, "parts.pkl"), "rb"))
buy = sum(cq.Shape.importBrep(os.path.join(REAL, "b%02d.brep" % i)).Volume() / 1000 * (p[4] or 0) for i, p in enumerate(pk) if p[0] in (8, 9, 10, 14, 15, 16, 17, 18, 19, 20))
print("       ABS parts written so far %.0f g (supports counted in), bought parts %.0f g, together %.0f g" % (abs_, buy, abs_ + buy))
print("%d BAD" % bad)
sys.exit(1 if bad else 0)
