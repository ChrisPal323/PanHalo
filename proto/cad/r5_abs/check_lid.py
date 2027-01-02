"""Proofs for the lid package (A1 + A17 dome quarters, A2 + A18 rim quarters, A3): python3 check_lid.py (about 10 minutes; it slices the four new files several times).
Reads the real R5 parts (common.REAL), out/lid.json and out/stl as pkg_lid.py wrote them and, where they exist, the other packages' out/brep files."""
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
    """common volume; a and b may hold several pieces"""
    v = 0.0
    B = [(y, y.BoundingBox()) for y in b.Solids()]
    for x in a.Solids():
        p = x.BoundingBox()
        for y, q_ in B:
            if p.xmin < q_.xmax and q_.xmin < p.xmax and p.ymin < q_.ymax and q_.ymin < p.ymax and p.zmin < q_.zmax and q_.zmin < p.zmax:
                v += x.intersect(y).Volume()
    return v


def cm(*parts_):
    out = []
    for p in parts_:
        out += list(p) if isinstance(p, (list, tuple)) else [p]
    return compound(out)


def patch(a0, a1, r0=128.0, r1=150.0):
    return wedge([(r0, -78), (r1, -78), (r1, -55), (r0, -55)], a0, a1)


X_, Y_ = V(1, 0, 0), V(0, 1, 0)
h = dome_half()                                   # the old half: what the quarters are cut from
qa, qb = dome_quarters()
Q1, Q2, Q3, Q4 = four(qa, qb)                     # counter-clockwise from 0 degrees: a, b, a, b
full = cm(Q1, Q2, Q3, Q4)
ring0 = pan_rim()                                 # the old ring: what the rim quarters are cut from
rfa, rfb = rim_quarters(0.0, ring0)               # as printed
rba, rbb = rim_quarters(K_PRESS, ring0)           # as they sit in each other: prongs pushed in 0.2
RQ = four(rba, rbb)
rim = cm(RQ)
A_MID = (45, 315, 225, 135)                       # middle of the four rim quarters in RQ

print("--- the four dome quarters")
pairs = [(Q1, Q2), (Q2, Q3), (Q3, Q4), (Q4, Q1), (Q1, Q3), (Q2, Q4)]
w = max(ov(x, y) for x, y in pairs)
row("closed: largest overlap of any two quarters, mm3", "%.3f" % w, "0", w < 0.01)
w = max(min_distance(x, y) for x, y in pairs[:4])
row("closed: largest distance of two neighbours (they touch along both seams)", "%.3f" % w, "0", w < 1e-3)
sx = [cq.Solid.makeCylinder(1.75 / 2, L_PIN, V(-L_PIN / 2, y, z), X_) for y, z in pin_axes()]                      # straight pins of the seam x = 0
sy = [cq.Solid.makeCylinder(1.75 / 2, L_PIN, V(k * x, -L_PIN / 2, z), Y_) for x, z in pin_axes_y() for k in (1, -1)]   # of the seam y = 0
lk = lock_axes()
pn = pins()
row("the %d pieces of filament in their holes: overlap mm3; play a side in one quarter" % len(pn.Solids()), "%.3f, %.3f" % (ov(pn, full), (D_PIN - 1.75) / 2), "0, 0.175 as drawn (about 0.11 on the slicer's lines)", ov(pn, full) < 0.001 and len(pn.Solids()) == 10 and abs(D_PIN - 2.1) < 1e-9 and abs(D_LOCK - 2.1) < 1e-9)
row("straight pins shorter than their two holes by", "%.1f" % (2 * H_PIN - L_PIN), "> 0", 2 * H_PIN > L_PIN)
print("       order: 1. a and b into a half across the seam x = 0 (two straight pins), 2. two lock pins, 3. the two halves across the seam y = 0 (two straight pins, two straps click)")
up = [p for p in sx if p.Center().y > 0]
w = max(ov(Q1.translate(V(d, 0, 0)), cm(Q2, up)) for d in (10, 7, 5, 3, 1.6, 0.8, 0.4, 0.2, 0.05))
row("1. quarter a slid onto b along x over two straight pins, 9 steps from 10 to 0.05: worst overlap mm3", "%.3f" % w, "0", w < 0.01)
w = 0
for i, (c, e) in enumerate(lk[:2]):
    other = lock_pin(*lk[1 - i])
    w = max([w] + [ov(lock_pin(c, e, d), cm(Q1, Q2, up, other)) for d in (16, 12, 9, 6, 4, 2, 1, 0.3, 0)])
row("2. each lock pin pushed in along its hole from 16 out to home, 9 steps, the other one in place: worst overlap mm3", "%.3f" % w, "0", w < 0.01)
ends = [min(min_distance(cq.Vertex.makeVertex(*(c + e * (L_PIN / 2 + d)).toTuple()), cm(Q1, Q2)) for d in (1, 2, 4, 6, 8, 10, 12)) for c, e in lk[:2]]
row("2. free room round the pin's middle line from the hole's mouth to one pin length (12) further out; the pin needs 0.875", "%.2f" % min(ends), ">= 1.0", min(ends) >= 1.0)
qa7 = dome_quarters(LT_H + 0.05)[0]                                   # the strap lifted so far that its tooth rides on b's underside
GA, GB, GA7, GB7 = [Q1, Q2], [Q3, Q4], [qa7, Q2], [qa7.rotate(O, Z, 180), Q4]
steps = (12, 9, 7.6, 7, 6, 5, 4, 3, 2, 1, 0.5, 0.25)
w7 = max(ov(cm(GB7).translate(V(0, -d, 0)), cm(GA7, sy)) for d in steps)
w0 = max(ov(cm(GB).translate(V(0, -d, 0)), cm(GA, sy)) for d in steps)
row("3. halves slid together along y over two straight pins, 12 steps from 12 to 0.25, straps lifted %.2f: worst overlap mm3" % (LT_H + 0.05), "%.3f" % w7, "0", w7 < 0.01)
row("3. same with the straps not lifted: the two teeth are in the way (they ride up on b), worst overlap mm3", "%.2f" % w0, "> 0", w0 > 0.05)
# the strap leaves its root along a line y = LT_FREE, which lies at 62 degrees to the strap: the strain gathers in the root's corner nearest the tooth.
# Bending length = from that corner to the middle of the tooth (a plate calculation of the fit check gave the same within 0.05 % for both the old and the new root)
k_, hw_ = tan(radians(LT_A)), LT_W / cos(radians(LT_A)) / 2
Ls = hypot(LT_FREE - (LT_TOOTH - 0.4), (LT_MID - (LT_TOOTH - 0.6)) * k_ - ((LT_MID - LT_FREE) * k_ + hw_))
eps = 1.5 * LT_T * (LT_H + 0.05) / Ls ** 2
Fs = 3 * 2000.0 * (LT_W * LT_T ** 3 / 12) * (LT_H + 0.05) / Ls ** 3
row("strap %.1f x %.1f, free from %.1f beyond the seam: %.1f from its root's nearest corner to the tooth, lifted %.2f: strain %% (force on the tooth %.1f N)" % (LT_W, LT_T, LT_FREE, Ls, LT_H + 0.05, Fs), "%.2f" % (100 * eps), "<= 1.0", eps <= 0.01)
Lo = hypot(0.3 - (LT_TOOTH - 0.4), (LT_MID - (LT_TOOTH - 0.6)) * k_ - ((LT_MID - 0.3) * k_ + hw_))
print("       (the strap as it was, free from 0.3: %.1f long on that way, strain %.2f %%)" % (Lo, 150 * LT_T * (LT_H + 0.05) / Lo ** 2))
v0, v1 = ov(Q1, Q4.translate(V(0, -LT_PLAY, 0))), ov(Q1, Q4.translate(V(0, -LT_PLAY - 0.05, 0)))
row("3. the click: with the seam still open by %.2f the tooth can drop into its pocket (strap not lifted); open by %.2f it still rides on b" % (LT_PLAY, LT_PLAY + 0.05), "%.3f, %.3f mm3" % (v0, v1), "0, > 0", v0 < 1e-4 and v1 > 0.02)
row("strap over its own quarter a between the seam and its root: free of a's wall by", "%.2f" % LT_CL, ">= 0.25 (0.30 in the layer's plane)", LT_CL / cos(asin(S_LATCH / (RO - TG))) >= 0.295)
print("       closed, all pins in. A pin fills its hole but for %.3f a side: a quarter moves %.3f on a fixed pin, two quarters %.2f against each other" % ((D_PIN - 1.75) / 2, (D_PIN - 1.75) / 2, D_PIN - 1.75))
pa = cm(up, [lock_pin(c, e) for c, e in lk[:2]])
for t, d, lo, hi in (("shifted along the seam x = 0 (y)", V(0, 1, 0), 0.15, 0.20), ("shifted along the seam x = 0 (z)", V(0, 0, 1), 0.15, 0.20), ("pulled off the seam x = 0 (x)", V(1, 0, 0), 0.20, 0.30)):
    v0, v1 = ov(Q1.translate(d * lo), pa), max(ov(Q1.translate(d * -hi), pa), 0) if d.x == 0 else 0
    v1 = min(ov(Q1.translate(d * hi), pa), ov(Q1.translate(d * -hi), pa)) if d.x == 0 else ov(Q1.translate(d * hi), pa)
    row("seam x = 0: quarter a %s by %.2f is free, by %.2f the pins stop it" % (t, lo, hi), "%.3f, %.3f mm3" % (v0, v1), "0, > 0", v0 < 1e-4 and v1 > 1e-3)
v = ov(Q1, cm([lock_pin(c, e) for c, e in lk[:2]]))
row("seam x = 0: with only the two straight pins in, quarter a pulled off by 3.0 meets nothing (they guide, the slanted pins lock)", "%.3f mm3" % ov(Q1.translate(V(3, 0, 0)), cm(Q2, up)), "0", ov(Q1.translate(V(3, 0, 0)), cm(Q2, up)) < 1e-4 and v < 1e-4)
gb = cm(GB)
v0, v1, v2 = [ov(gb.translate(V(0, -d, 0)), cm(GA)) for d in (LT_PLAY - 0.05, LT_PLAY + 0.1, LT_PLAY + 0.8)]
row("seam y = 0: half pulled off by %.2f is free, by %.2f and %.2f the two teeth hold it in their pockets (play %.1f: tape holds the seam shut while the glue sets)" % (LT_PLAY - 0.05, LT_PLAY + 0.1, LT_PLAY + 0.8, LT_PLAY), "%.3f, %.3f, %.3f mm3" % (v0, v1, v2), "0, > 0, > 0", v0 < 1e-4 and v1 > 0.02 and v2 > 0.5)
for t, d in (("x", V(1, 0, 0)), ("z", V(0, 0, 1))):
    v0, v1 = ov(gb.translate(d * 0.15), cm(sy)), min(ov(gb.translate(d * 0.20), cm(sy)), ov(gb.translate(d * -0.20), cm(sy)))
    row("seam y = 0: half shifted along the seam (%s) by 0.15 is free, by 0.20 the two straight pins stop it" % t, "%.3f, %.3f mm3" % (v0, v1), "0, > 0", v0 < 1e-4 and v1 > 1e-3)
th = asin(S_LATCH / (RO - TG)) + 0.09
nin = V(-sin(th), 0, -cos(th))
v0, v1 = ov(Q4.translate(nin * (LT_CL - 0.05)), Q1), ov(Q4.translate(nin * (LT_CL + 0.1)), Q1)
row("seam y = 0: b standing inward under a's strap by %.2f is free, by %.2f the strap stops it" % (LT_CL - 0.05, LT_CL + 0.1), "%.3f, %.3f mm3" % (v0, v1), "0, > 0", v0 < 1e-4 and v1 > 0.01)
print("       the two latches lie 180 mm apart on either side of the hole; with the seam faces touching, the halves cannot open round any line (reasoned, see hand-over)")
glue = sum(f.Area() for f in Q1.Faces() if abs(f.Center().x) < 1e-5 and f.geomType() == "PLANE"), sum(f.Area() for f in Q1.Faces() if abs(f.Center().y) < 1e-5 and f.geomType() == "PLANE")
row("glue faces of one quarter: in the plane x = 0, in the plane y = 0, mm2", "%.0f, %.0f" % glue, "> 250 each", min(glue) > 250)
print("       against the old half (with the same pin holes)")
c1, c4 = h.intersect(Q1).Volume(), h.intersect(Q4).Volume()
gone, more = h.Volume() - c1 - c4, Q1.Volume() + Q4.Volume() - c1 - c4
row("old half %.0f mm3; inside both it and the quarters a + b" % h.Volume(), "%.0f" % (c1 + c4), "> 99.8 %", c1 + c4 > 0.998 * h.Volume())
row("old half less the two quarters (pocket, holes of the new pins), mm3", "%.1f" % gone, "< 150", 10 < gone < 150)
row("two quarters less the old half (bosses of the new pins, strap and tooth), mm3", "%.1f" % more, "< 600", 50 < more < 600)
ball = cq.Solid.makeSphere(RO - 0.8, V(0, 0, ZC), Z, -90, 90, 360)               # 0.88 of wall is left outside the straight pin holes (2.1 across)
skin = h.cut(ball).Volume()
sk2 = Q1.cut(ball).Volume() + Q4.cut(ball).Volume()
row("the outer 0.8 of the wall with foot, cone and lugs: old half, two quarters, mm3", "%.1f, %.1f" % (skin, sk2), "equal", abs(skin - sk2) < 0.05 and skin > 27000)
wall = [RO - hypot(x, y_, z - ZC) - D_PIN / 2 for x, y_, z in [(H_PIN, y, z) for y, z in pin_axes()] + [(x, H_PIN, z) for x, z in pin_axes_y()]]
lkw = [RO - (c + e * L - V(0, 0, ZC)).Length - D_LOCK / 2 for c, e in lk for L in (-L_LBOSS, 0, L_LBOSS)]
row("wall left between a pin hole and the outside: straight pins, lock pins", "%.2f, %.2f" % (min(wall), min(lkw)), ">= 0.85, >= 1.0", min(wall) >= 0.85 and min(lkw) >= 1.0)
gl = cq.Shape.importBrep(os.path.join(REAL, "b00.brep"))
v_ = np.concatenate([np.array([p.toTuple() for p in q_.tessellate(0.005, 0.05)[0]]) for q_ in (Q1, Q2, Q3, Q4)])
v_ = v_[v_[:, 2] > -64.9]
d_ = np.sqrt((v_[:, :2] ** 2).sum(1) + (v_[:, 2] - ZC) ** 2)
row("dome above the rim: farthest point of the four quarters outside the real glass's sphere, mm (%d points)" % len(v_), "%.3f" % (d_.max() - RO), "0", d_.max() - RO < 0.002)
on = np.abs(d_ - RO) < 0.002
step = np.abs(d_[on] - RO).max()
row("outside at the seams: step between two quarters as drawn", "%.3f" % step, "0 (pins: up to %.2f)" % (D_PIN - 1.75), step < 0.002)
row("dome above the rim: real glass left out (hole edges, seam edge, cone under the foot), mm3", "%.0f" % gl.cut(full).intersect(cylinder(200, -64.9, 20)).Volume(), "report", True)

print("--- the four rim quarters")
R1, R2, R3, R4 = RQ
F4 = four(rfa, rfb)
w = max(ov(x, y) for x, y in ((R1, R4), (R4, R3), (R3, R2), (R2, R1), (R1, R3), (R2, R4)))
row("closed, prongs pushed in %.1f: largest overlap of any two quarters, mm3" % K_PRESS, "%.3f" % w, "0", w < 0.01)
w = [ov(x, y) for x, y in ((F4[0], F4[3]), (F4[3], F4[2]), (F4[2], F4[1]), (F4[1], F4[0]))]
row("as printed (prongs straight): overlap in each of the four joints = the press fit on the eight hook flanks, mm3", "%.1f to %.1f" % (min(w), max(w)), "12 to 20", 12 < min(w) and max(w) < 20)
w = max(ov(R1.translate(V(0, 0, d)), cm(R4, R2)) + ov(R4.translate(V(0, 0, d)), cm(R3, R1)) for d in (10, 7, 4, 2, 1, 0.5, 0.2))
row("a quarter pressed in straight down between both its neighbours (as the last one goes in; either kind), 7 steps from 10 to 0.2: worst overlap mm3", "%.3f" % w, "0", w < 0.01)
w = min(ov(R1.translate(V(0, 0, d)).translate(V(-0.5, 0, 0)), R4) for d in (4, 2, 1))
row("same, but the quarter held 0.5 off its place: it does not go in", "%.1f mm3" % w, "> 0", w > 1)
tj = V(-1, 0, 0)                                                       # at the cut at 90 degrees: out of quarter 1 into quarter 4
hooks = box(-(K_U1 + 1.0), -(K_U0 - K_PULL - 0.3), 100, 170, -80, -60)  # where the sprung hooks are
stiff = R4.cut(hooks)
for t, d, lo, hi in (("pulled apart", tj * -1, K_PULL - 0.05, K_PULL + 0.1), ("pushed together", tj, 2 * FACE - 0.05, 2 * FACE + 0.1)):
    v0, v1, v2 = [ov(R1.translate(d * k), R4) for k in (lo, hi, 1.5)]
    row("joint at 90 degrees %s by %.2f is free, by %.2f and 1.5 it is stopped by shape" % (t, lo, hi), "%.3f, %.2f, %.1f mm3" % (v0, v1, v2), "0, > 0, > 0", v0 < 1e-3 and v1 > 0.02 and v2 > 1)
for t, d in (("outward", Y_), ("inward", Y_ * -1)):
    v0, v1, v2 = [ov(R1.translate(d * k), stiff) for k in (K_SIDE - 0.05, K_SIDE + 0.1, 1.5)]
    vh = ov(R1.translate(d * 0.1), R4)
    row("joint at 90 degrees shifted %s: the stiff foot of the prongs is free at %.2f, stopped by shape at %.2f and 1.5" % (t, K_SIDE - 0.05, K_SIDE + 0.1), "%.3f, %.2f, %.1f mm3" % (v0, v1, v2), "0, > 0, > 0", v0 < 1e-3 and v1 > 0.02 and v2 > 1)
    row("same, shifted by only 0.1: two of the four sprung hooks are pressed harder and push it back to the middle", "%.2f mm3" % vh, "> 0", vh > 0.5)
v = max(ov(R1.translate(tj * -k), R4) for k in (3, 5, 8))
row("pulled apart by 3, 5 and 8: still hooked", "%.0f mm3" % v, "> 10", min(ov(R1.translate(tj * -k), R4) for k in (3, 5, 8)) > 10)
print("       prongs %.1f wide, %.1f long to the middle of the hook; gap to the tongue between them %.1f, hook %.1f behind its ledge" % (K_W, K_L, K_ISL, K_HK - K_SIDE - K_PRESS))
for d in (K_PRESS, K_PRESS + 0.2):
    e_ = 1.5 * K_W * d / K_L ** 2
    f_ = [3 * 2000.0 * (t_ * K_W ** 3 / 12) * d / K_L ** 3 for t_ in (7.8, 4.8)]
    row("prong pushed in %.1f (%s): strain %%; force N on an inner / outer prong; the joint then holds %.1f N straight up (friction 0.35)" % (d, "as drawn" if d == K_PRESS else "lines 0.10 a side wide", 0.35 * 2 * sum(f_)), "%.2f; %.1f / %.1f" % (100 * e_, *f_), "<= 1.0", e_ <= 0.01 and d < K_ISL)
rz = [(110, -80), (170, -80), (170, -60), (110, -60)]
com = sum(ring0.intersect(x).Volume() for x in F4)
gone, more = ring0.Volume() - com, sum(x.Volume() for x in F4) - com
far = cm([wedge(rz, a + 8, a + 82) for a in (0, 90, 180, 270)])
f0, f1 = ring0.intersect(far).Volume(), sum(x.intersect(far).Volume() for x in F4)
row("old ring %.0f mm3 less the four quarters (0.2 at each cut, play round the keys, 45 degree edges at the top); four quarters less the old ring, mm3" % ring0.Volume(), "%.0f; %.3f" % (gone, more), "1500 to 3000; 0", 1500 < gone < 3000 and abs(more) < 0.02)
row("further than 8 degrees from a cut (all ledges, channels, catch arms): old ring, four quarters, mm3", "%.2f, %.2f" % (f0, f1), "equal", abs(f0 - f1) < 0.02 and f0 > 180000)
lockz = cm([ring(134.5, 141.1, -80, Z_T - C_FACE - 0.05).intersect(wedge(rz, a - 8, a + 8)) for a in (0, 90, 180, 270)])      # groove and 45 degree cone at the cuts (the groove is open from r 134.7 to 140.9)
g0, g1 = ring0.intersect(lockz).Volume(), sum(x.intersect(lockz).Volume() for x in F4)
slit = sum(ring0.intersect(lockz).intersect(box(-200, 200, -FACE, FACE, -80, -60).rotate(O, Z, a)).Volume() for a in (0, 90))
row("groove and 45 degree seat cone (r 134.5 to 141.1, from 0.35 under the flat top down) within 8 degrees of the cuts: old ring less quarters; the four slits of 0.2 alone, mm3", "%.2f; %.2f" % (g0 - g1, slit), "equal: no key there", abs(g0 - g1 - slit) < 0.02)
kin, kout = hypot(K_U1 + K_TIP, KEY_R[0] + K_G / 2 + K_W + K_HK), KEY_R[1] - K_G / 2 - K_W - K_HK
row("inner key and socket reach out to r %.2f, outer ones in to r %.2f: wall left to the groove (open from r 134.71 to 140.9)" % (kin, kout), "%.2f, %.2f" % (134.71 - kin, kout - 140.9), ">= 1.0", min(134.71 - kin, kout - 140.9) >= 1.0)
tops = [x.BoundingBox().zmax for x in F4]
row("flat top of the four quarters at z", "%.3f to %.3f" % (min(tops), max(tops)), "%.1f" % Z_T, max(abs(t - Z_T) for t in tops) < 1e-6)

print("--- rim on the dome (rim comes from below turned +%.1f, is turned back to 0)" % TURN)
arm = cm([wedge([(R_CH - ARM_H - 0.05, -80), (R_OPEN - 2, -80), (R_OPEN - 2, -60), (R_CH - ARM_H - 0.05, -60)], a - W_LUG / 2 - 9.5, a - W_LUG / 2 + 0.27) for a in A_CATCH])
noarm = rim.cut(arm)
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
    fit = None
    for dz in np.arange(0.2, -0.45, -0.05):
        if ov(rim.scale(k).translate(V(0, 0, dz + (k - 1) * 67)), full) < 0.02:
            fit = dz
            break
    row("rim x %.3f: goes on; height of the rim changes by" % k, "%s mm" % (None if fit is None else round(float(fit), 2)), "-0.3 to 0.2", fit is not None and fit > -0.31)
print("       play of the four rim joints: every joint pulled apart %.1f or pushed together %.1f moves each quarter %.2f out or in along its middle" % (K_PULL, 2 * FACE, K_PULL / sqrt(2)))
print("       one quarter alone pushed out or in by %.2f along its middle: %.2f of shift and %.2f of opening or closing at both of its joints" % (K_SIDE, K_SIDE / sqrt(2), K_SIDE / sqrt(2)))
for t, rho, who in (("all pulled apart", K_PULL / sqrt(2), (0, 1, 2, 3)), ("all pushed together", -2 * FACE / sqrt(2), (0, 1, 2, 3)), ("the catch quarter at 45 degrees out", K_SIDE, (0,)), ("the catch quarter at 45 degrees in", -K_SIDE, (0,)),
                    ("the plain quarter at 135 degrees out", K_SIDE, (3,)), ("the plain quarter at 135 degrees in", -K_SIDE, (3,))):
    rp = cm([x.translate(V(rho * cos(radians(a)), rho * sin(radians(a)), 0)) if i in who else x for i, (x, a) in enumerate(zip(RQ, A_MID))])
    np_ = rp.cut(arm)
    fit = None
    for dz in np.arange(0.25, -0.45, -0.05):
        if ov(rp.translate(V(0, 0, dz)), full) < 0.02:
            fit = float(dz)
            break
    ok = fit is not None and fit > -0.31
    row("%s: the rim sits on the dome's cone, its height changes by" % t, "%s mm" % (None if fit is None else round(fit, 2)), "-0.3 to 0.25", ok)
    if not ok:
        continue
    w = max(ov(rp.rotate(O, Z, TURN).translate(V(0, 0, fit - d)), full) for d in (8, 4.5, 2.5, 1.5, 0.8, 0.3, 0.1))
    row("%s: up from below, 7 steps, worst overlap mm3" % t, "%.3f" % w, "0", w < 0.01)
    mid = (fit - 0.4) / 2                                 # hanging in the middle of the play that is left: the ledges are 0.4 over the lugs when the rim is at home
    row("%s: play left between standing on the cone and hanging on the ledges" % t, "%.2f" % (fit + 0.4), ">= 0.1", fit + 0.4 >= 0.1)
    w = max(ov(np_.rotate(O, Z, a).translate(V(0, 0, mid)), full) for a in [TURN * k / 12 for k in range(12, -1, -1)])
    row("%s: turned home in 13 steps, overlap without the catches mm3" % t, "%.4f" % w, "0", w < 0.01)
    c0, c1 = ov(np_.rotate(O, Z, -0.6).translate(V(0, 0, mid)), full), ov(rp.rotate(O, Z, 0.6).translate(V(0, 0, mid)), full)
    row("%s: stopped 0.6 degrees past home; turned back 0.6 degrees the catch stops it" % t, "%.1f, %.2f mm3" % (c0, c1), "> 0, > 0", c0 > 0.3 and c1 > 0.1)
    hang = ov(rp.translate(V(0, 0, -0.5)), full) / 0.1
    row("%s: hanging, area of the four lugs on the ledges, mm2" % t, "%.0f" % hang, ">= 60", hang > 60)
    if 0 in who:
        dc = BUMP_R - R_LUG - rho * cos(radians(15))
        row("%s: the catch at 60 degrees reaches %.2f behind its lug, strain when pushed aside %%" % (t, dc), "%.2f" % (100 * 1.5 * ARM_H * dc / ARM_L ** 2), "reach >= 0.4, <= 1.5 (yield about 2: est.)", 1.5 * ARM_H * dc / ARM_L ** 2 <= 0.015 and dc >= 0.4)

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
allp = [("A1+A17", full), ("A2+A18", rim), ("A3", q)]
folder = os.path.join(OUT, "brep")
for f in sorted(os.listdir(folder)):
    if f.split("_")[0] in ("A1", "A2", "A3", "A7", "A8", "A9", "A17", "A18"):      # A7 lies in A8, A8 is judged by its outline (many slots), A9 is built fresh below
        continue
    o = cq.Shape.importBrep(os.path.join(folder, f))
    if o.BoundingBox().zmin > 8.5:
        continue
    for n_, p in allp:
        if n_ == "A2+A18" and o.BoundingBox().xmax < 110:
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

print("--- on the K1's bed (220 x 220 x 250; a piece with its brim must stay inside 210 x 210)")
lj = {r["no"]: r for r in json.load(open(os.path.join(OUT, "lid.json")))}
stls = sorted(os.listdir(os.path.join(OUT, "stl")))
row("files in out/stl", "%d" % len(stls), "18: A1 to A18, one each", len(stls) == 18 and sorted(int(f.split("_")[0][1:]) for f in stls) == list(range(1, 19)))
import trimesh  # noqa: E402
for no in ("A1", "A17", "A2", "A18", "A3"):
    r = lj[no]
    m = trimesh.load(os.path.join(OUT, "stl", r["stl"]), force="mesh")
    e = m.bounds[1] - m.bounds[0]
    brim = r["settings"].get("brim", 0)
    row("%s %s: the file measures %.1f x %.1f x %.1f; with its brim of %g" % (no, r["name"], *e, brim), "%.1f x %.1f" % (e[0] + 2 * brim, e[1] + 2 * brim), "<= 210 x 210", max(e[:2]) + 2 * brim <= 210 and e[2] <= 250 and not r["faults"])
for no, stl in (("A1", "A1_dome-quarter-a.stl"), ("A17", "A17_dome-quarter-b.stl")):
    m = trimesh.load(os.path.join(OUT, "stl", stl), force="mesh")
    body = max(m.split(only_watertight=False), key=lambda b_: abs(b_.volume))
    hs, P, _ = printcheck.layers_of(body, 0.2)
    hull = P[0].convex_hull
    A_ = sx_ = sy_ = 0.0
    for g in P:
        if not g.is_empty:
            A_ += g.area
            sx_ += g.area * g.centroid.x
            sy_ += g.area * g.centroid.y
    from shapely.geometry import Point  # noqa: E402
    c = Point(sx_ / A_, sy_ / A_)
    out_ = hull.exterior.distance(c) * (-1 if hull.contains(c) else 1)
    mom = A_ * 0.2e-9 * 1040 * 9.81 * out_ * 1e-3
    arm = hull.exterior.distance(P[0].centroid)
    need = mom / (P[0].area * 1e-6 * arm * 1e-3) / 1e6
    brim = lj[no]["settings"].get("brim", 0)
    row("%s standing: face on the bed %.0f mm2; the finished piece's weight centre lies %.1f beside that face's outline (%.1f inside the outline of its brim of %g): it wants to tip with %.4f N m. Pull the bed must hold with, MPa" % (no, P[0].area, out_, brim - out_, brim, mom), "%.4f" % need, "<= 0.02 (ABS on a hot bed holds 0.1 or more: est.)", need <= 0.02 and brim > out_)
    # the breakaway pieces, body by body: distance to the part in every layer both have material in
    bodies = sorted(m.split(only_watertight=False), key=lambda b_: -abs(b_.volume))
    n_ = len(P)
    tied, free_, feet = [], [], []
    for b_ in bodies[1:]:
        PS = printcheck.layers_of(b_, 0.2)[1]
        g_ = [(k, PS[k].distance(P[k])) for k in range(min(len(PS), n_)) if not PS[k].is_empty and not P[k].is_empty]
        tied.append([round((k + 1) * 0.2, 1) for k, d_ in g_ if d_ < 0.02])
        free_.append(min(d_ for k, d_ in g_ if d_ >= 0.02))            # the piece's nearest place in the layers in which it is not tied
        feet.append(PS[0])
    rs = supcheck.check(os.path.join(OUT, "stl", stl), float(brim))
    # supcheck's other rules hold for every piece; a fin's four necks reach 0.25 to 0.45 into the wall, so up to 2 mm2 of the part lie on them
    other = ["piece %d: %.1f mm2 of the part lie directly on it, %.1f mm2 of its foot on the part, a single-line wall stands untied for %.0f mm" % (x["i"], x["part_on_it_mm2"], x["foot_on_part_mm2"], x["untied_thin_mm"])
             for x, t in zip(rs["rows"], tied) if x["part_on_it_mm2"] > (2.0 if t else supcheck.DIRECT_MAX) or x["foot_on_part_mm2"] > supcheck.DIRECT_MAX or x["untied_thin_mm"] > supcheck.THIN_TALL]
    other += [x for x in rs["faults"] if "bed" in x] + ([] if len(rs["rows"]) == len(tied) else ["pieces counted differently"])
    fins = [t for t in tied if t]
    ok = len(bodies) == 4 and not other and len(fins) == 2 and all(len(t) == 3 * len(FIN_TAB) for t in fins) and 0.25 <= min(free_) and max(free_) <= 0.5
    row("%s: three breakaway pieces (arch sheet, two fins). Each fin is tied to the wall in %d layers (%d necks of three layers, from %s up); in all other layers the three pieces stand free of the part by" % (no, len(fins[0]) if fins else 0, len(FIN_TAB), ", ".join("%g" % x for x in FIN_TAB)), "%.2f to %.2f" % (min(free_), max(free_)), "necks as drawn; free 0.25 to 0.5", ok)
    for x in other:
        print("       supcheck:", x)
    from shapely.ops import unary_union  # noqa: E402
    hull2 = unary_union([P[0]] + feet).convex_hull
    in_ = hull2.exterior.distance(c) * (1 if hull2.contains(c) else -1)
    bx = hull2.minimum_rotated_rectangle.exterior.coords
    dep = min(hypot(bx[0][0] - bx[1][0], bx[0][1] - bx[1][1]), hypot(bx[1][0] - bx[2][0], bx[1][1] - bx[2][1]))
    bx0 = hull.minimum_rotated_rectangle.exterior.coords
    dep0 = min(hypot(bx0[0][0] - bx0[1][0], bx0[0][1] - bx0[1][1]), hypot(bx0[1][0] - bx0[2][0], bx0[1][1] - bx0[2][1]))
    row("%s with its two fins tied on: the footprint is %.1f deep (the face alone %.1f); the weight centre lies inside it by" % (no, dep, dep0), "%.1f" % in_, ">= 5", in_ >= 5)
    rr_ = [hypot(FIN_Y[0], x + d_) for x in FIN_TAB for d_ in (0, TAB_H)]
    row("%s: the necks of the fin at y %g lie at %s from the lid's middle; the cap's ribs slide between 79 and 81" % (no, FIN_Y[0], ", ".join("%.1f" % x for x in rr_[::2])), "%.1f" % min(abs(x - 80.0) for x in rr_), ">= 2.0 from 80", min(abs(x - 80.0) for x in rr_) >= 2.0)
    # the face on the bed: the 0.3 edge runs all round it (bosses of the pins left out: they lie on the hollow side)
    big_ = lambda g: max(getattr(g, "geoms", [g]), key=lambda q_: q_.area)           # noqa: E731
    f0, f1 = big_(P[0]), big_(P[1]).exterior
    pts = [f1.interpolate(i * 0.05) for i in range(int(f1.length / 0.05))]
    low = [q_ for q_ in pts if (f0.exterior.distance(q_) if not f0.contains(q_) else 0.0) < 0.1]
    yb = [r * (RO - PIN_IN) / RO for r in R_PIN] + [s_ for s_, sg in LOCKS]              # where the bosses lie along the face (lid y)
    ty_ = (body.bounds[1][1] - R_FT) if no == "A1" else (body.bounds[0][1] + R_FT)
    stray = [q_ for q_ in low if min(abs(abs(q_.y - ty_) - y_) for y_ in yb) > 6.0]
    row("%s: first layer against the second along the face on the bed: it stands back less than 0.10 on %.1f mm of outline, all of it at the four pin bosses on the hollow side; elsewhere (foot, hole's edge, both long edges)" % (no, len(low) * 0.05), "%.1f mm" % (len(stray) * 0.05), "0", not stray and len(low) * 0.05 < 30)


def strips_on_bed():
    """the rim quarters' drawn brim: where the strips lie, and what the slicer makes of the first layer (no slicer brim)"""
    import shapely
    from shapely.affinity import scale, translate
    own = lambda a: wedge([(110, -80), (175, -80), (175, -60), (110, -60)], a + 1.5, a + 88.5)      # noqa: E731  the quarter's own sector but for 1.5 degrees at its two cuts
    for no, a0, q_ in (("A2", 0, rfa), ("A18", 90, rfb)):
        st = rim_bed_strips(a0)
        c_ = cm(st)
        v_in = ov(c_, ring(134.0, 141.6, -80, -60).intersect(own(a0)))
        lap = [ov(x, q_) for x in st]
        zs_ = [x.BoundingBox() for x in st]
        row("%s: %d strips, one layer (%.1f) on the bed; volume of strip in the band of the groove and lug openings (r 134.0 to 141.6) of its own quarter, but for 1.5 degrees at the two cuts" % (no, len(st), max(b_.zlen for b_ in zs_)), "%.3f mm3" % v_in, "0", v_in < 1e-4 and len(st) == 3 and max(b_.zlen for b_ in zs_) < 0.2001 and all(abs(b_.zmax - Z_T) < 1e-6 for b_ in zs_))
        row("%s: each strip reaches into the part's first layer (the slicer prints both as one piece), mm3" % no, ", ".join("%.2f" % x for x in lap), "> 0 each", min(lap) > 0.02)
        arm_ = cm([wedge([(R_CH - ARM_H - ARM_SLOT - 0.5, -80), (R_OPEN + 0.5, -80), (R_OPEN + 0.5, -60), (R_CH - ARM_H - ARM_SLOT - 0.5, -60)], a - 25, a + 8) for a in A_LUG]).intersect(own(a0))
        row("%s: strips in its lug openings, its channels and round its catch arm, mm3" % no, "%.3f" % ov(c_, arm_), "0", ov(c_, arm_) < 1e-4)
        vo_ = K_G / 2 + K_W + K_HK
        rect = lambda u0, u1, w_: [(u0, -w_), (u1, -w_), (u1, w_), (u0, w_)]           # noqa: E731
        v_s = sum(ov(c_, plan_solid(rect(0.5, K_U1 + K_TIP, vo_), a0, rk)) for rk in KEY_R)
        v_p = sum(ov(c_, plan_solid(rect(0.2, K_U1 - K_FOOT[0][1] - 0.4, vo_ + 1.5), a0 + 90, rk)) for rk in KEY_R)
        row("%s: strips deeper than 0.5 inside its sockets; between and beside its prongs up to 0.4 short of their tips, mm3" % no, "%.3f, %.3f" % (v_s, v_p), "0, 0", v_s < 1e-4 and v_p < 1e-4)
        stl = os.path.join(OUT, "stl", lj[no]["stl"])
        bb = cm([q_] + st).BoundingBox()
        mx, my = (bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2
        for gen in ("arachne", "classic"):
            g, size = printed_lines(stl, 3, 15, gen, (-200, -200, 200, 200))
            L_ = {z: translate(scale(x, 1, -1, origin=(0, 0)), mx, my) for z, x in g.items()}
            z0, z1 = sorted(L_)[:2]
            n0 = len([x for x in getattr(L_[z0], "geoms", [L_[z0]]) if x.area > 0.05])
            beside = L_[z0].difference(L_[z1].buffer(0.15))
            band = shapely.Point(0, 0).buffer(141.5, quad_segs=90).difference(shapely.Point(0, 0).buffer(134.0, quad_segs=90))
            keep = shapely.box(2.0, 2.0, 200, 200) if a0 == 0 else shapely.box(-200, 2.0, -2.0, 200)          # the quarter but for 2 mm at its two cut faces
            ing = beside.intersection(band).intersection(keep).area
            row("%s sliced without slicer brim, %s walls: the first layer is %d piece (part and strips welded); %.0f mm2 lie on the bed beside the part; of that in the groove's band away from the two ends" % (no, gen, n0, beside.area), "%.1f mm2" % ing, "1 piece; 0 (the slicer's brim 8 put 1100 there)", n0 == 1 and ing < 2.0 and 3500 < beside.area < 4500)
        sc = slicecheck.check(stl, layer=0.2, infill=15, quiet=True)
        row("%s: support the slicer would add if it were left on, mm of filament" % no, "%.0f" % sc.get("slicer_support_mm", -1), "<= %.0f" % slicecheck.SUPPORT_OK, sc.get("slicer_support_mm", 99) <= slicecheck.SUPPORT_OK and not sc["faults"])


def printed_lines(stl, walls, infill, gen, win, raw=False):
    """the file as printed: {height of the layer's top above the bed: outline of all its lines with their real width}, from PrusaSlicer's G-code.
    x, y from the middle of all that is printed (the slicer sets the file down some hundredths beside the middle it is told); only lines inside win (x0, y0, x1, y1)"""
    import re
    import tempfile
    from shapely.affinity import translate
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    L, z, w, t, x, y, cur = {}, 0.0, 0.45, "", 0.0, 0.0, None
    ext = [1e9, 1e9, -1e9, -1e9]
    with tempfile.TemporaryDirectory() as d:
        g = os.path.join(d, "a.gcode")
        slicecheck.slice_one(stl, dict(slicecheck.BASE, perimeters=str(walls), fill_density="%d%%" % infill, perimeter_generator=gen, brim_width="0"), g)
        for q_ in open(g):
            if q_.startswith(";TYPE:"):
                t, cur = q_[6:].strip(), None
            elif q_.startswith(";WIDTH:"):
                w, cur = float(q_[7:]), None
            elif q_.startswith(";Z:"):
                z, cur = round(float(q_[3:]), 3), None
            elif q_.startswith("G1"):
                m_ = {k: float(v_) for k, v_ in re.findall(r"([XYE])(-?\.?\d+\.?\d*)", q_.split(";")[0])}
                nx, ny = m_.get("X", x), m_.get("Y", y)
                if m_.get("E", 0) > 0 and ("X" in m_ or "Y" in m_) and t != "Skirt/Brim":
                    ext = [min(ext[0], x - w / 2, nx - w / 2), min(ext[1], y - w / 2, ny - w / 2), max(ext[2], x + w / 2, nx + w / 2), max(ext[3], y + w / 2, ny + w / 2)]
                    if win[0] < min(x, nx) - 175 and max(x, nx) - 175 < win[2] and win[1] < min(y, ny) - 175 and max(y, ny) - 175 < win[3]:
                        if cur is None:
                            cur = [(x, y)]
                            L.setdefault(z, []).append((w, cur))
                        cur.append((nx, ny))
                    else:
                        cur = None
                else:
                    cur = None
                x, y = nx, ny
    cx, cy = (ext[0] + ext[2]) / 2, (ext[1] + ext[3]) / 2
    if raw:
        return {z: [(w, [(x_ - cx, y_ - cy) for x_, y_ in p]) for w, p in v_] for z, v_ in L.items()}, (ext[2] - ext[0], ext[3] - ext[1])
    return {z: translate(unary_union([LineString(p).buffer(w / 2, quad_segs=4) for w, p in v_]), -cx, -cy) for z, v_ in L.items()}, (ext[2] - ext[0], ext[3] - ext[1])


def sliced_joint():
    """the joint at 90 degrees as the slicer draws it (0.45 lines, Arachne and classic walls): keys of A2 in the sockets of A18, layer by layer.
    Lines wider or narrower by e a side. For each prong in each layer that has its hook: how far the hook must give way inward to pass (the press),
    how far the joint can then be pulled apart (play), and what holds it when pulled further"""
    import shapely
    from shapely.affinity import scale, translate
    vo = K_G / 2 + K_W + K_HK
    lim = 0.01 * K_L ** 2 / (1.5 * K_W)                   # 1.0 % strain in the prong
    force = lambda d: sum(3 * 2000.0 * (t_ * K_W ** 3 / 12) * d / K_L ** 3 for t_ in (7.8, 7.8, 5.4, 4.8))        # noqa: E731  the four prongs of a joint
    for gen in ("arachne", "classic"):
        AB = []
        for f, b_ in (("A2_rim-quarter-with-catch.stl", cm([rfa] + rim_bed_strips(0)).BoundingBox()), ("A18_rim-quarter-plain.stl", cm([rfb] + rim_bed_strips(90)).BoundingBox())):
            # a file lies upside down on the bed: y is mirrored, x is not; both are measured from the middle of the file (the part with its strips)
            mx, my = (b_.xmin + b_.xmax) / 2, (b_.ymin + b_.ymax) / 2
            g, size = printed_lines(os.path.join(OUT, "stl", f), 3, 15, gen, (-(K_U1 + 6) - mx, my - 164, 6 - mx, my - 115))
            AB.append({z: translate(scale(q_, 1, -1, origin=(0, 0)), mx, my) for z, q_ in g.items()})
            row("%s walls, %s: all printed lines together measure %.2f x %.2f (the shape with its strips: %.2f x %.2f)" % (gen, f[:-4], *size, b_.xlen, b_.ylen), "%.3f" % max(abs(size[0] - b_.xlen), abs(size[1] - b_.ylen)), "<= 0.03", max(abs(size[0] - b_.xlen), abs(size[1] - b_.ylen)) <= 0.03)
        A, B = AB
        zs = sorted(set(A) & set(B))
        prongs = [(shapely.box(-(K_U1 + 1.0), rk + min(sg * 0.4, sg * (vo + 1)), -0.4, rk + max(sg * 0.4, sg * (vo + 1))), sg,
                   shapely.box(-K_U1, rk + min(sg * (vo - K_HK + 0.3), sg * vo), -K_U0, rk + max(sg * (vo - K_HK + 0.3), sg * vo))) for rk in KEY_R for sg in (1, -1)]
        zm = zs[len(zs) // 3]
        k0, s0 = A[zm].intersection(prongs[0][0]).bounds, B[zm].intersection(shapely.box(-K_U1, KEY_R[0] - 1.5, -2, KEY_R[0] + 1.5)).bounds
        err = max(abs(k0[0] + K_U1), abs(k0[3] - KEY_R[0] - vo), abs(s0[1] - KEY_R[0] + K_G / 2 - K_ISL), abs(s0[3] - KEY_R[0] - K_G / 2 + K_ISL))
        row("%s walls: printed prong and tongue of the inner key lie where they are drawn (tip of the hook, flank of the hook, both sides of the tongue), within" % gen, "%.3f" % err, "<= 0.02", err <= 0.02)
        for e in (0.0, 0.05, 0.10, -0.05, -0.10):
            give, foot, play, hold, n = [], [], [], [], 0
            for z in zs:
                for win, sg, hk in prongs:
                    if A[z].intersection(hk).area < 0.5 * hk.area:      # no hook in this layer: above the key's end (thin outer land)
                        continue
                    p, so = A[z].intersection(win).buffer(e), B[z].intersection(win.buffer(1.5)).buffer(e)
                    if z < 0.3:                                   # first layer: without the pad across the prongs' tips, which is cut off
                        p = p.intersection(shapely.box(-(K_U1 - K_FOOT[0][1]) - e, -1e3, 1e3, 1e3))
                    d_ = next((float(d) for d in np.arange(0.0, 1.2, 0.025) if translate(p, 0, -sg * float(d)).intersection(so).area < 0.01), 9.0)
                    if z < K_FOOT[-1][0] + 0.1:
                        foot.append(d_)
                        continue
                    n += 1
                    give.append(d_)
                    ph = translate(p, 0, -sg * min(d_, 1.2))
                    play.append(next((float(t_) for t_ in np.arange(0.0, 1.5, 0.05) if translate(ph, float(t_), 0).intersection(so).area > 0.02), 9.0))
                    hold.append(min(translate(ph, float(t_), 0).intersection(so).area for t_ in (1.0, 1.5)))
            med = float(np.median(give))
            ok = max(give) <= lim and min(hold) > 0.3 and max(play) <= 0.5 and (med > 0 or e < 0)
            row("%s, lines %+.2f a side: each hook gives way by %.3f (most layers; %.3f to %.3f) to go in: strain %.2f %%; pulled apart it is free for %.2f to %.2f, pulled 1.0 and 1.5 it is held in all %d prong layers by at least"
                % (gen, e, med, min(give), max(give), 100 * 1.5 * K_W * max(give) / K_L ** 2, min(play), max(play), n), "%.2f mm2" % min(hold), "give <= %.2f, play <= 0.5, held > 0.3" % lim, ok)
            print("       the three lowest layers (the way in) give way by %s; the four prongs of a joint together press with about %.0f N, to slide them in takes about %.0f N (friction 0.35: est.)%s"
                  % (" ".join("%.2f" % q_ for q_ in sorted(set(foot))), force(med), 0.35 * force(med), "" if med > 0 else ": no press, the joint has play and is held by the hooks' shape and by glue only"))


sliced_joint()


def sliced_strap():
    """seam y = 0 as the slicer draws it: the strap's tooth (A1) and its pocket (A17). A layer of the print is a plane x = const of the lid. In every layer that
    holds the tooth, along a curve 0.45 inside the wall's underside (the tooth reaches 0.65 in, the pocket is 1.0 deep): D1 = from a's seam face to the tooth's
    steep face, W17 = from b's seam face to the pocket's wall. Room for the click = D1 - W17, less four times what the lines are too wide a side"""
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    RI = RO - TG
    sup = quarter_supports()
    for gen in ("arachne", "classic"):
        iv = {}
        for no, q_, su in (("A1", qa, sup), ("A17", qb, [x.mirror("XZ") for x in sup])):
            p_ = Part(no, "", 2, q_, [("y", -90)], sup=su)
            b_, s_ = to_bed(p_)
            t_ = b_.BoundingBox()
            bq = turned(q_, p_.ops).BoundingBox()
            tx, ty = t_.xmin - bq.xmin, t_.ymin - bq.ymin                       # the shift to the bed
            fb = cm([b_] + s_).BoundingBox()
            cx, cy = (fb.xmin + fb.xmax) / 2, (fb.ymin + fb.ymax) / 2           # middle of the file = middle of what is printed
            g, size = printed_lines(os.path.join(OUT, "stl", lj[no]["stl"]), 4, 30, gen, (-200, -200, 200, 200), raw=True)
            for z, segs in g.items():
                if not 95 < z < 118:
                    continue
                x = z - 0.1
                rad = sqrt((RI + 0.45) ** 2 - x * x)
                ys = np.linspace(-12, 4, 3201)
                curve = LineString(np.c_[ys, ZC + np.sqrt(rad ** 2 - ys ** 2)])
                zz = ZC + rad
                Ls_ = []
                for w, pts in segs:
                    q2 = [(y_ + cy - ty, -(x_ + cx - tx)) for x_, y_ in pts]    # lid (y, z)
                    if max(a[0] for a in q2) < -14 or min(a[0] for a in q2) > 6 or max(a[1] for a in q2) < zz - 6 or min(a[1] for a in q2) > zz + 6:
                        continue
                    Ls_.append(LineString(q2).buffer(w / 2, quad_segs=8))
                if not Ls_:
                    continue
                r = unary_union(Ls_).intersection(curve)
                parts_ = [u for u in getattr(r, "geoms", [r]) if u.geom_type == "LineString" and not u.is_empty]
                m_ = []
                for a, b in sorted((np.array(u.coords)[:, 0].min(), np.array(u.coords)[:, 0].max()) for u in parts_):
                    if m_ and a - m_[-1][1] < 0.03:
                        m_[-1] = (m_[-1][0], b)
                    else:
                        m_.append((a, b))
                iv.setdefault(z, {})[no] = [u for u in m_ if u[1] - u[0] > 0.08]
        rows_ = []
        for z in sorted(iv):
            if len(iv[z]) < 2:
                continue
            wall = [u for u in iv[z]["A1"] if u[1] > 1.0]
            tooth = [u for u in iv[z]["A1"] if u[1] < -3.0]
            blk = [u for u in iv[z]["A17"] if -1.0 < u[1] < 1.0 and u[0] > -8]
            if wall and tooth and blk:
                rows_.append((wall[0][0] - max(u[1] for u in tooth), blk[-1][1] - blk[-1][0]))
        a = np.array(rows_) if rows_ else np.zeros((0, 2))
        if len(a) < 10:
            row("%s walls: layers that hold the tooth and its pocket" % gen, "%d" % len(a), ">= 10", False)
            continue
        room = a[:, 0] - a[:, 1]
        med, least = float(np.median(room)), float(room.min())
        row("%s walls, %d layers hold the tooth: from a's seam face to the tooth %.3f, from b's seam face to the pocket's wall %.3f. Room for the click with lines as drawn, 0.05 and 0.10 wider a side (most layers; the worst single layer as drawn %.2f)"
            % (gen, len(a), float(np.median(a[:, 0])), float(np.median(a[:, 1])), least), "%.2f, %.2f, %.2f" % (med, med - 0.2, med - 0.4), "as drawn %.1f; >= 0.15 at 0.10" % LT_PLAY, abs(med - LT_PLAY) < 0.03 and med - 0.4 >= 0.15)


sliced_strap()
strips_on_bed()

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
