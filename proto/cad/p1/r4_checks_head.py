"""PanHalo P1, round r4: the head package's check rows (R4_head.md 10.3 HEAD-M.., R4_head_light_port.md C3 LP-..), measured on
the built solids of puck_head (with boards, puck_top, harness as neighbours), with one row for every finding of the
independent check (head_check.md F1-F15) and the geometry audit (head_geometry_audit.md HG-1..HG-15) that the corrections
answered (row ids HEAD-F.. and HEAD-HG..), so that they cannot come back. Run:  python3 r4_checks_head.py  [--quick]
--quick skips the cap's sweep (HEAD-M04/M05) and runs the port's ray test on a 0.4 grid instead of 0.2.
--follow-up (brief 10.44, F-head-2 follow-up): --quick without the ray test (LP-16, HEAD-F3), OV2, OV3, LP-01 and LP-02a (rows
whose parts the follow-up did not change); the rows of 10.44 (HEAD-F9a-d, HEAD-F12a-c, HEAD-M14) always run.
Brief 10.54 item 2 (the four small parts outsourced): rows HEAD-S1 to HEAD-S8 always run, and LP-01, LP-02a, HEAD-OV2, HEAD-OV3 run in
--follow-up too (the tray and the segments changed). --sweep runs ONLY the turning-on sweep HEAD-M04/M05 (several minutes).
Writes out/r4_checks_head.txt and .json (--sweep: out/r4_checks_head_sweep.txt and .json).
"""
import os
import sys
from math import cos, degrees, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import puck_head as PH  # noqa: E402
from lib import box, common_volume, compound, cut_all, cylinder, min_distance, ring, sector  # noqa: E402
from review.r4_tools import Rows, build  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
R = PH.R
TOL = 1e-3


def mv(s, dz, ang):
    return s.rotate(O, Z, ang).translate(V(0, 0, dz))


def z_down(shape, r, ang, z_hi, z_lo):
    """Lowest z of shape's material in a thin vertical prism at (r, ang) between z_lo and z_hi (the underside seen from below)."""
    p = box(r - 0.01, r + 0.01, -0.01, 0.01, z_lo, z_hi).rotate(O, Z, ang)
    c = shape.intersect(p)
    return c.BoundingBox().zmin if c.Volume() > 1e-9 else None


def z_up(shape, r, ang, z_lo, z_hi):
    p = box(r - 0.01, r + 0.01, -0.01, 0.01, z_lo, z_hi).rotate(O, Z, ang)
    c = shape.intersect(p)
    return c.BoundingBox().zmax if c.Volume() > 1e-9 else None


# ---- ray test of the open USB port (LP-16; adapted from the independent check's vh_rays.py part A): lines on a grid over the
# opening's outer plane (y 40.6), from 25 directions into the head; the first solid met is counted
from collections import Counter  # noqa: E402
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector  # noqa: E402
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt  # noqa: E402
import math as _m  # noqa: E402



def ray_prep(shapes):
    XS = []
    for n, s in shapes:
        X = IntCurvesFace_ShapeIntersector(); X.Load(s.wrapped, 1e-6)
        bb = s.BoundingBox()
        XS.append((n, X, (bb.xmin - 0.05, bb.xmax + 0.05, bb.ymin - 0.05, bb.ymax + 0.05, bb.zmin - 0.05, bb.zmax + 0.05)))
    return XS


def box_hit(p, d, b):
    tmin, tmax = 0.0, 1e9
    for i in range(3):
        lo, hi = b[2 * i], b[2 * i + 1]
        if abs(d[i]) < 1e-12:
            if p[i] < lo or p[i] > hi:
                return False
        else:
            t1, t2 = (lo - p[i]) / d[i], (hi - p[i]) / d[i]
            if t1 > t2:
                t1, t2 = t2, t1
            tmin, tmax = max(tmin, t1), min(tmax, t2)
            if tmin > tmax:
                return False
    return True


def first_hit(XS, p, d, tmin=1e-3):
    best = (1e9, None)
    ln = gp_Lin(gp_Pnt(*p), gp_Dir(*d))
    for n, X, b in XS:
        if not box_hit(p, d, b):
            continue
        X.Perform(ln, tmin, best[0])
        if X.IsDone():
            for i in range(1, X.NbPnt() + 1):
                w = X.WParameter(i)
                if tmin < w < best[0]:
                    best = (w, n)
    return best


def port_rays(XS, step=0.2, els=(0, 30, -30, 60, -60), azs=(0, 30, -30, 60, -60), allowed=("cap", "base", "J4", "outside", "nothing")):
    tot = Counter(); bad = []
    for el in els:
        for az in azs:
            a, e = _m.radians(az), _m.radians(el)
            d = (_m.sin(a) * _m.cos(e), -_m.cos(a) * _m.cos(e), -_m.sin(e))
            nx = int(round(6.8 / step)); nz = int(round(10.2 / step))
            for ix in range(-nx, nx + 1):
                for iz in range(0, nz + 1):
                    x, z = step * ix, 42.9 + step * iz
                    q = (x, 40.6, z)
                    p = (q[0] - 30 * d[0], q[1] - 30 * d[1], q[2] - 30 * d[2])
                    w, n = first_hit(XS, p, d)
                    if n is None:
                        key = "nothing"
                    elif w < 29.0:
                        key = "outside"
                    else:
                        key = n
                    tot[key] += 1
                    if not (key.startswith(allowed) or "J4" in key or "drum-top" in key):
                        hp = (p[0] + w * d[0], p[1] + w * d[1], p[2] + w * d[2])
                        bad.append((el, az, key, tuple(round(v, 2) for v in q), tuple(round(v, 2) for v in hp)))
    return tot, bad


def r_out(shape, ang, z, r_lo, r_hi, w=0.02, h=0.02):
    """Largest radius in [r_lo, r_hi] where shape has material on the ray at angle ang, height z (bisection on thin prisms)."""
    def has(r0, r1):
        p = box(r0, r1, -w / 2, w / 2, z - h / 2, z + h / 2).rotate(O, Z, ang)
        return shape.intersect(p).Volume() > 1e-10
    if not has(r_lo, r_hi):
        return None
    lo, hi = r_lo, r_hi
    for _ in range(18):
        m = 0.5 * (lo + hi)
        if has(m, r_hi):
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def r_in(shape, ang, z, r_lo, r_hi, w=0.02, h=0.02):
    """Smallest radius in [r_lo, r_hi] where shape has material on the ray at angle ang, height z."""
    def has(r0, r1):
        p = box(r0, r1, -w / 2, w / 2, z - h / 2, z + h / 2).rotate(O, Z, ang)
        return shape.intersect(p).Volume() > 1e-10
    if not has(r_lo, r_hi):
        return None
    lo, hi = r_lo, r_hi
    for _ in range(18):
        m = 0.5 * (lo + hi)
        if has(r_lo, m):
            hi = m
        else:
            lo = m
    return 0.5 * (lo + hi)


def land_split(base):
    """Brief 10.44 item 2: the four crush lands as they stand on the built base, and the base without them (the lands' zones
    outside the stepped wall hold nothing else)."""
    zones = PH.crush_lands(zone=True)
    return [base.intersect(z) for z in zones], cut_all(base, zones)


def rows_f9(T, cap, base, bolt_in, turning, tongue_zone):
    """Brief 10.44 item 2 (check F9): the crush lands on the solids. (a) lowered at the entry angle: 0; (b) turned home in 0.5 deg
    steps: 0 until the last 2 deg, then only the lands' designed press; (c) locked and moved 0.05 sideways in 8 directions: it
    always bites into a land (free side play 0.00); (d) interference at the worst printing sizes (as the joint's JC-F1a)."""
    import math
    lands, base_nl = land_split(base)
    L = compound(lands)
    bsw_nl = base_nl.cut(tongue_zone).fuse(bolt_in)
    mov0 = compound(turning)
    TURN = PH.TURN
    va, vo = 0.0, 0.0
    for dz in (17, 13, 9, 6, 4, 2, 1, 0.5, 0.0):
        m = mv(mov0, dz, -TURN)
        va, vo = max(va, common_volume(m, L)), max(vo, common_volume(m, bsw_nl))
    dl = min_distance(mv(cap, 0.0, -TURN), L)
    T.add("HEAD-F9a", "10.44 item 2: cap, button, segments, cover lowered at the entry angle (-12 deg) from 17 mm to the seat (9 steps): overlap with the four crush lands / "
          "with the rest of the base and the pushed-in bolt (mm3) / cap to the lands at the seat (mm)", "%.4f / %.4f / %.3f" % (va, vo, dl), "0 / 0 / > 0.1",
          va < TOL and vo < TOL and dl > 0.1, "lands: 4 (54.5, 131, 229, 305.5 deg keys), each under its pad's end wall when locked")
    steps = [-TURN + 0.5 * k for k in range(int(round(2 * TURN)) + 1)]
    vl, vo2 = [], 0.0
    for a in steps:
        m = mv(mov0, 0.0, a)
        vl.append(common_volume(m, L))
        vo2 = max(vo2, common_volume(m, bsw_nl))
    first = next((a for a, v in zip(steps, vl) if v > TOL), 99.0)
    before = max(v for a, v in zip(steps, vl) if a <= -2.0)
    last = [(a, v) for a, v in zip(steps, vl) if a > -2.0]
    T.add("HEAD-F9b", "10.44 item 2: turned from the entry angle to home in 0.5 deg steps (25): overlap with the lands up to -2.0 deg (max) / first step with contact (deg) / "
          "overlap with the lands at %s deg (mm3, 4 lands) / with everything else at any step (mm3)" % ", ".join("%g" % a for a, v in last),
          "%.4f / %g / %s / %.4f" % (before, first, " ".join("%.3f" % v for a, v in last), vo2), "0 / -1.5 or later / designed press only / 0",
          before < TOL and first > -2.0 and vo2 < TOL and all(v > TOL for a, v in last), "the pads ride onto the lands only in the last 1.95 deg (lead-in 30 deg)")
    v0 = [common_volume(cap, l) for l in lands]
    incs, tots = [], []
    for k in range(8):
        ang = math.radians(45.0 * k)
        cm = cap.translate(V(0.05 * math.cos(ang), 0.05 * math.sin(ang), 0.0))
        vk = [common_volume(cm, l) for l in lands]
        incs.append(max(b - a for a, b in zip(v0, vk)))
        tots.append(sum(vk))
    T.add("HEAD-F9c", "10.44 item 2 / F9: locked: press per land (mm3) / cap moved 0.05 sideways in 8 directions (0, 45 .. 315 deg): smallest growth of the most-pressed land (mm3) "
          "/ total press range (mm3) = free side play", "%s / %.3f / %.2f-%.2f" % (" ".join("%.3f" % v for v in v0), min(incs), min(tots), max(tots)),
          "> 0 each / > 0 in every direction (play 0.00)", all(v > TOL for v in v0) and min(incs) > TOL, "free side play 0.00 at nominal sizes (was 0.30: HEAD-M09)")
    il = []
    for K, l in zip(R["key_deg"], lands):
        bb = l.BoundingBox()
        mid = math.degrees(math.atan2(0.5 * (bb.ymin + bb.ymax), 0.5 * (bb.xmin + bb.xmax)))
        le = PH.pad_span(K)[1]
        am = le - 0.9                                                                   # on the land's top (le - 1.69 to le - 0.17)
        il.append(r_out(base, am, 42.0, 37.0, 38.3) - r_in(cap, am, 42.0, 37.0, 38.6))
    i_n = min(il)
    tol_ = 0.3                                                                          # MJF +-0.3 on a diameter (as row JC-F1a)
    T.add("HEAD-F9d", "10.44 item 2: land top r - pad face r (measured, 4 lands) / interference per side with MJF +-0.3 on the land's diameter (as JC-F1a) / "
          "with both printed parts at their worst (mm)", "%.3f-%.3f / %.2f to %.2f / %.2f to %.2f" % (min(il), max(il), i_n - tol_ / 2, max(il) + tol_ / 2, i_n - tol_, max(il) + tol_),
          "%.2f +-0.01 nominal (10.44 item 2; raised from 0.10 to 0.15 by brief 10.46 so that a land still touches at the worst small print)" % (R["fix"]["crush_land"][1] - 0.30),
          all(abs(i - (R["fix"]["crush_land"][1] - 0.30)) <= 0.01 for i in il),
          "small end: up to %.2f (one part) / %.2f (both) of side play is left; large end: the first fitting shaves %.2f / %.2f off each land (est.)" % (max(0, tol_ / 2 - i_n), max(0, tol_ - i_n), i_n + tol_ / 2, i_n + tol_))
    return lands, base_nl


def rows_f12(T, cap, base, cover):
    """Brief 10.44 item 3 / 10.40 item 10 (check F12): one even ring of raised grip ribs; nothing else of the cap moves."""
    import math
    plain, _ = PH.build_cap(ribs=False)
    r1 = R["cap_wall_r"][1]
    pr, w, pitch, z0, z1, (g0, g1), dd = X12 = R["fix"]["grip_ring"]
    band = ring(r1 - 0.001, r1 + pr + 0.01, z0 - 0.001, z1 + 0.001)
    added, removed = cap.cut(plain), plain.cut(cap)
    v_add, v_rem = added.Volume(), removed.Volume()
    v_out = v_add - common_volume(added, band)
    cut41 = cap.intersect(ring(r1 + 0.05, r1 + 0.2, 40.95, 41.05))
    angs = sorted(math.degrees(math.atan2(0.5 * (b.BoundingBox().ymin + b.BoundingBox().ymax), 0.5 * (b.BoundingBox().xmin + b.BoundingBox().xmax))) % 360.0 for b in cut41.Solids())
    gaps = [(b - a) for a, b in zip(angs, angs[1:])] + [angs[0] + 360.0 - angs[-1]]
    even = [g for g in gaps if g < 10.0]
    proud = r_out(cap, 3.0, 45.0, 39.5, 41.0) - r1
    wid = cap.intersect(ring(r1 + 0.05, r1 + 0.2, 44.9, 45.1)).intersect(sector(39.0, 41.0, 44.0, 46.0, 3.0, 2.0)).rotate(O, Z, -3.0).BoundingBox().ylen
    zr = cap.intersect(sector(r1 + 0.05, r1 + 0.2, 38.0, 53.0, 3.0, 1.0)).BoundingBox()
    T.add("HEAD-F12a", "10.44 item 3: cap one valid solid / ribs counted at z 41 / pitch min-max (deg) / gap at the USB port (deg) / proud at 3 deg / width / z from-to (mm)",
          "%d %s / %d / %.2f-%.2f / %.1f / %.3f / %.3f / %.2f-%.2f" % (len(cap.Solids()), cap.isValid(), len(angs), min(even), max(even), max(gaps), proud, wid, zr.zmin, zr.zmax),
          "1 True / 113 / 3.00 / one gap / %.2f / %.2f / 40.0-51.0 (brief 10.48 item 4: 0.40 x 0.80)" % (pr, w), len(cap.Solids()) == 1 and cap.isValid() and len(angs) == 113 and max(even) - min(even) < 0.02
          and sum(1 for g in gaps if g >= 10.0) == 1 and abs(proud - pr) <= 0.01 and abs(wid - w) <= 0.01 and abs(zr.zmin - z0) <= 0.01 and abs(zr.zmax - z1) <= 0.01,
          "one even band all round; the 7 ribs over the port's span (81-99 deg) left out")
    T.add("HEAD-F12b", "10.44 item 3: cap material removed by the ring (no skin thinner) / added outside the band r 40.0-40.25, z 40-51 (nothing else moves) / added (mm3)",
          "%.4f / %.4f / %.1f" % (v_rem, v_out, v_add), "0 / 0 / info", v_rem < TOL and v_out < TOL, "the grooves in patches are gone (the wall is whole r 38.5-40.0 again)")
    ribs = compound(PH.grip_ribs())
    d_foot = min_distance(ribs, base)
    d_port = min_distance(ribs, PH.usb_cuts()[0])
    d_cov = min_distance(ribs, cover)
    T.add("HEAD-F12c", "10.44 item 3: ribs to the base's foot (shadow line below, mm) / to the USB opening's edge / to the closed cover (mm)", "%.2f / %.2f / %.2f" % (d_foot, d_port, d_cov),
          "1.0 or more / 0.5 or more / > 0", d_foot >= 1.0 and d_port >= 0.5 and d_cov > 0.0, "the plain disc dia 4 round the pinhole: row HEAD-M12e")


def rows_final(T, base, bolt, segs):
    """Brief 10.48 item 3 (final check F6): the thin places corrected. Measured on the solids, except the sheet's webs, which are
    measured on the window list the model cuts (the same list)."""
    import math
    lug = [bolt.intersect(box(-36.0, -31.0, y_ - 0.01, y_ + 0.01, 39.49, 39.51)).BoundingBox().xlen for y_ in (0.0, 1.5, 2.4)]
    T.add("HEAD-FF6a", "F6: latch bolt's stop lug, radial thickness at y 0 / 1.5 / 2.4 (z 39.5) (the final check read 0.92 at its corners)",
          " / ".join("%.3f" % v for v in lug), "1.00 or more", min(lug) >= 0.995)
    nsol = [len(sg.Faces()) for sg in segs.Solids()]
    T.add("HEAD-FF6b", "F6 / 10.54: window segments' end ribs (were 0.47 across): deleted; faces per segment (a plain bar: 5 profile faces + 2 ends)", " / ".join(str(n) for n in nsol),
          "7 each (no ribs: brief 10.54 item 2, the hold is HEAD-S4)", all(n == 7 for n in nsol))
    X = R["fix"]
    t, ri, ro, cl = PH.OUT["sheet"]
    rects = PH.sheet_web_bridges([(x0 - cl, x1 + cl, y0 - cl, y1 + cl) for _, x0, x1, y0, y1, _ in X["sheet_windows"]], ri, ro + 0.1, X["sheet_min_web"])
    comp = list(range(len(rects)))                                                     # holes: rectangles that overlap or touch are one hole

    def root(k):
        while comp[k] != k:
            k = comp[k]
        return k
    gp = lambda a, c: (max(c[0] - a[1], a[0] - c[1]), max(c[2] - a[3], a[2] - c[3]))  # noqa: E731
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            gx, gy = gp(rects[i], rects[j])
            if gx <= 1e-6 and gy <= 1e-6:
                comp[root(i)] = root(j)
    web = 99.0
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            if root(i) != root(j):
                gx, gy = gp(rects[i], rects[j])
                web = min(web, math.hypot(max(gx, 0.0), max(gy, 0.0)))
    sheet, _, cs_ = PH.sheet_and_pads(51.92)
    poly = PH.sheet_polygon(rects, ri, ro + 0.5)
    thin = poly.difference(poly.buffer(-0.395, 8).buffer(0.395, 8))
    tw = [g.area for g in getattr(thin, "geoms", [thin]) if g.area > 0.0]
    T.add("HEAD-FF6c", "F6 / 10.54: tray floor sheet 0.8: rectangle windows after joining / narrowest web between two rectangles (mm) / sheet one solid / pads / "
          "the sheet's plan opened again by 0.79: largest piece removed (mm2; corner rounding only)",
          "%d / %.2f / %d / %d / %.4f" % (len(rects), web, len(sheet.Solids()), len(cs_), max(tw) if tw else 0.0),
          "- / 0.80 or more / 1 / HEAD-M14 decides / under 0.01 (no web under 0.8 left: brief 10.54 item 2)", web >= 0.8 and len(sheet.Solids()) == 1 and (max(tw) if tw else 0.0) < 0.01,
          "the sheet in plan is opened by 0.8 (puck_head.sheet_polygon): every web, peninsula or wedge narrower than 0.8 is cut away by construction")
    v_sl = common_volume(base, box(4.621, 4.64, 28.9, 29.095, 47.46, 51.0))         # above the shelf (z 47.44)
    T.add("HEAD-FF6d", "F6: head base: material at x 4.62 to 4.64 beside the +x back fin (the 0.01 sliver of the final check) (mm3)", v_sl, "0", v_sl < 1e-6)


def row_m14(T, top_comps):
    """Brief 10.38 item 2 / 10.44 item 4: 30 N point load on the plate between pads (est.); the crowded strip at the back (y 24 to 30) named."""
    import math
    _, _, cs = PH.sheet_and_pads(51.92)
    Dp = 1100.0 * 1.0 ** 3 / (12 * (1 - 0.4 ** 2))                                      # PA12 at 60 C, E 1100 MPa (est.), plate 1.0
    worst14, strip = (9e9, ""), (9e9, "")
    for n, s_ in top_comps:
        bb = s_.BoundingBox()
        xc, yc = 0.5 * (bb.xmin + bb.xmax), 0.5 * (bb.ymin + bb.ymax)
        rc = math.hypot(xc, yc)
        if rc < 12.5 or rc > 34.4:
            continue
        ds = sorted(math.hypot(xc - u, yc - w_) for u, w_ in cs)
        a3 = ds[2]
        w_ss = 30.0 * a3 ** 2 / (16 * math.pi * Dp) * (3.4 / 1.4)
        w_cl = 30.0 * a3 ** 2 / (16 * math.pi * Dp)
        top_max = bb.zmax + (0.1 if 52.85 < bb.zmax < 52.95 else 0.0)                  # 1.0 parts: 1.1 at most (10.26 item 3); L1 is drawn at its 1.2
        clear = 53.6 - (53.6 - PH.OUT["pad"][1]) - top_max                            # brief 10.54: pads 0.30 under the plate (were 0.20)
        margin = clear - w_cl                                                           # brief 10.56 item 3: at nominal sizes (the 0.1 of 10.31 item 5 is shown apart)
        txt = "%s (y %.1f): free circle r %.1f (3rd pad), sag %.2f (continuous plate, clamped bay; %.2f if simply supported), clearance after the pads %.2f" % (n.split()[0], yc, a3, w_cl, w_ss, clear)
        if margin < worst14[0]:
            worst14 = (margin, txt)
        if 24.0 <= yc <= 30.0 and margin < strip[0]:
            strip = (margin, txt)
    T.add("HEAD-M14", "F10 / 10.38 item 2 / 10.44 item 4 / 10.56 item 3: 30 N point load on the plate between pads (E 1100 MPa at 60 C, est.): smallest of clearance - sag over "
          "each top-face part, at nominal sizes, anywhere / in the crowded strip y 24-30 (mm); with the 0.1 of 10.31 item 5 taken off: anywhere / strip (mm)",
          "%.3f / %.3f; %.3f / %.3f" % (worst14[0], strip[0], worst14[0] - 0.1, strip[0] - 0.1),
          "0 or more at nominal sizes (brief 10.56 item 3: no contact at nominal sizes; at unfavourable sizes the plate may touch that part's top lightly; accepted for P1; "
          "the pads stay 0.30 under the plate; the reserve aluminium disc of 10.31 item 5 stays on record)",
          worst14[0] >= 0.0 and strip[0] >= 0.0, "worst: %s; strip y 24-30: %s" % (worst14[1], strip[1]))
    return cs


def sweep_rows(T, turning, base_nl, tongue_zone, bolt_in, comps, pcb, pack, tray, SW1):
    import math
    # sweep: the turning parts (cap, button, segments, cover) lowered 17 mm at 12 deg before home, then turned home in 1 deg steps;
    # overlap volumes against the base with the bolt pushed in, the bare board, the board's parts near the cap's path, pack, tray
    def near(s):
        bb = s.BoundingBox()
        rmax = max(math.hypot(x, y) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax))
        return rmax > 34.0 or bb.zmax > 52.5
    comp_near = compound([s for n, s in comps if near(s) and "SW1" not in n])
    bsw = base_nl.cut(tongue_zone).fuse(bolt_in)                                    # the crush lands' designed press (last 2 deg): row HEAD-F9b
    mov0 = compound(turning)
    obst = dict(base=bsw, board=compound(pcb), parts=comp_near, pack=pack, tray=tray, switch=SW1)
    ovs = {k: 0.0 for k in obst}
    dmin = {k: 9e9 for k in obst}
    steps = [(dz, -PH.TURN) for dz in (17, 13, 9, 6, 4, 2, 1, 0.5, 0.0)] + [(0.0, -PH.TURN + a) for a in range(1, 13)]
    for dz, a in steps:
        m = mv(mov0, dz, a)
        for k, o in obst.items():
            v = common_volume(m, o)
            ovs[k] = max(ovs[k], v if k != "switch" else 0.0)
            if (k in ("board", "parts", "tray", "switch") and dz <= 2.0 and (dz > 0.0 or a % 2 == 0)) or (k in ("parts", "tray") and dz > 2.0):   # distances at 2 deg steps of the turn;
                # tray and parts over the whole way down (brief 10.58: the cap's pads slide past the tray's baffles from 14 mm up to 1.2 mm above home)
                dmin[k] = min(dmin[k], min_distance(m, o))
    T.add("HEAD-M04", "sweep (17 mm down at -12 deg, then turned home in 1 deg steps): overlap with base+bolt pushed in / board / parts near the path / pack / tray (mm3)",
          " / ".join("%.3f" % ovs[k] for k in ("base", "board", "parts", "pack", "tray")), "0 at every step", all(v < 0.01 for v in ovs.values()), "%d steps" % len(steps))
    T.add("HEAD-M05", "sweep: smallest distance to the board (last 2 mm and the turn) / parts, SW1 apart (whole way down and the turn) / tray (whole way down and the turn) / SW1 (mm)",
          " / ".join("%.3f" % dmin[k] for k in ("board", "parts", "tray", "switch")),
          "0.40 / 0.30 / 0.30 / 0.15 (tray 0.30: brief 10.54, 10.58)", dmin["board"] >= 0.39 and dmin["parts"] >= 0.299 and dmin["tray"] >= 0.299 and dmin["switch"] >= 0.14,
          "F14: SW1 separate (the button's designed 0.15). Brief 10.58: the pads' inner faces (r 37.70) pass the baffles and end walls (r 37.40); the button's skirt is cut back over Q4, Q5, Q7 through the whole turn")


def btn_pressed_rows(T, btn, top_comps):
    """Brief 10.56 item 1: the button's centre pressed 0.5 down (its solid moved), the membrane taken as a straight band from the centre's
    edge to the skirt (r 10.8); distances to every top-face part at its largest height (+0.1 on the 1.0 parts, 10.26 item 3). The switch
    SW1: its plunger is what the pad presses (apart); its body (5.1 x 5.1, top 53.0) is listed apart: the switch bottoms out after
    0.15 + 0.25 of travel (est., UNCONFIRMED), so 0.40 is the deepest the centre goes in use."""
    O_ = PH.OUT
    b_ = O_["btn_centre_r"]
    tt, a_ = O_["btn_membrane"]
    sec_ = list(O_["btn_section"])
    z_low = min(z for r, z in sec_ if b_ - 1e-6 <= r <= 6.0 + 1e-6 and z < 53.9)              # membrane underside under the face (53.5)
    z_ring = min(z for r, z in sec_ if 6.6 <= r <= a_ - 1e-6 and z > 53.6)                    # underside beyond the step (53.85)
    z_top_ring = 54.45

    def pressed(dz):
        centre = btn.intersect(cylinder(b_, 52.0, 56.0)).translate(V(0, 0, -dz))
        if dz == 0.0:                                                                     # at rest: the membrane as drawn
            return centre, btn.intersect(ring(b_, a_, 52.0, 56.0))
        band = PH.poly_profile([(b_, z_low - dz), (a_, z_ring), (a_, z_top_ring), (b_, 54.1 - dz)], "band").revolve()
        return centre, band
    out = {}
    for dz in (0.0, 0.40, 0.50):
        centre, band = pressed(dz)
        worst, wn = 9e9, ""
        for n, s_ in top_comps:
            al = 0.1 if 52.85 < s_.BoundingBox().zmax < 52.95 else 0.0
            if "SW1" in n:
                body = compound([x for x in s_.Solids() if x.BoundingBox().zmax < 53.2])
                out[(dz, "sw_band")] = min_distance(band, body)
                out[(dz, "sw_centre")] = min_distance(centre, body)
                continue
            d_ = min(min_distance(centre, s_), min_distance(band, s_)) - al
            if d_ < worst:
                worst, wn = d_, n.split()[0]
        out[(dz, "worst")] = (worst, wn)
    w0, w5 = out[(0.0, "worst")], out[(0.50, "worst")]
    T.add("HEAD-S9", "10.56 item 1: button pressed: smallest distance of centre and membrane to every board part but the switch, at their largest heights (+0.1 on the 1.0 parts), "
          "at rest / centre pressed 0.5 (membrane a straight band from the centre's edge r %.1f to the skirt r %.1f) (mm) / membrane band to the switch's body pressed 0.5 / "
          "centre to the switch's body pressed 0.40 (switch bottomed, est.) / 0.50 (mm)" % (b_, a_),
          "%.3f (%s) / %.3f (%s) / %.3f / %.3f / %.3f" % (w0[0], w0[1], w5[0], w5[1], out[(0.50, "sw_band")], out[(0.40, "sw_centre")], out[(0.50, "sw_centre")]),
          "0.15 or more / 0.15 or more / 0.15 or more / 0.15 / info (the switch stops the centre at 0.40, est.)",
          w0[0] >= 0.149 and w5[0] >= 0.149 and out[(0.50, "sw_band")] >= 0.149 and out[(0.40, "sw_centre")] >= 0.149,
          "the centre covers the switch's body (corners r 3.61); its pad presses the plunger by design (0.15 at rest, row HEAD-M16); the centre's underside 53.55 is "
          "the same as before over the body. Q2 (top 53.0 at its largest, nearest corner r 5.2) is the part that limits the membrane: with 0.8 under the face the band "
          "would come within 0.02 to 0.05 of it")


def rows_small(T, by, cap, tray, segs, btn, cover, comps):
    """Brief 10.54 item 2: the four small parts outsourced (tray and segments SLS PA12 white, button and cover MJF TPU 88A black)."""
    import math
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "review"))
    from geom_tools import analyse_solid
    O_ = PH.OUT

    scans = {}
    def thinnest(shape, keep=lambda P: True, opp=-0.9):
        if id(shape) not in scans:
            scans[id(shape)] = (shape, analyse_solid(shape, n=6, gap_max=3.0))            # one scan a part (the shape is kept, so its id is not reused)
        A = scans[id(shape)][1]
        w = [x for x in A["walls"] if x["opp"] < opp and keep(x["at"])]
        g = [x["g"] for x in A["gaps"]]
        return (min(w, key=lambda x: x["t"]) if w else None), (min(g) if g else 99.0), len(A["knife"])
    rr = lambda P: math.hypot(P[0], P[1])  # noqa: E731
    wt, gt, kt = thinnest(tray)
    ws, gs, ks = thinnest(segs.Solids()[0])
    bc_ = O_["btn_centre_r"]                                                         # brief 10.56 item 1: stiff centre r 0-3.9, membrane 0.6 outside it
    wb_out, _, _ = thinnest(btn, keep=lambda P: rr(P) > bc_ + 0.05)
    wb_in, _, _ = thinnest(btn, keep=lambda P: rr(P) <= bc_ + 0.05)
    wc, gc, kc = thinnest(cover)
    wc_body, _, _ = thinnest(cover, keep=lambda P: rr(P) > 39.2)
    T.add("HEAD-S1", "10.54 / 10.56: thinnest wall between near-parallel faces (ray scan, 6 x 6 points a face): tray / one segment / button outside the centre (r > %.1f) / "
          "button centre (r 0-%.1f) / cover / cover in the opening (r > 39.2) (mm)" % (bc_, bc_), "%.3f / %.3f / %.3f / %.3f / %.3f / %.3f" % (wt["t"], ws["t"], wb_out["t"], wb_in["t"], wc["t"], wc_body["t"]),
          "0.70 (the 18 baffles: brief 10.58 item 1; every other tray wall 0.80, row HEAD-S2) / 0.80 / 0.60 (membrane: brief 10.56 item 1, 0.6 at the least; 0.8 cannot clear Q2 pressed, row HEAD-S9) / "
          "0.55 (accepted, brief 10.56 item 4) / 0.60 (flange and bead) / 0.80",
          wt["t"] >= 0.695 and ws["t"] >= 0.79 and wb_out["t"] >= 0.595 and wb_in["t"] >= 0.545 and wc["t"] >= 0.6 and wc_body["t"] >= 0.79,
          "smallest gap inside a part: tray %.3f (wedge notches where a window's straight side meets the hoop's round face), segment %.2f, cover %.2f; not seen by this scan "
          "(faces at 45 deg): the tray lugs' rim beside the countersink on the trim side r 37.4, 0.46 (not changed: lead)" % (gt, gs, gc))
    leds = [s_ for n, s_ in comps if 35.4 < rr(((s_.BoundingBox().xmin + s_.BoundingBox().xmax) / 2, (s_.BoundingBox().ymin + s_.BoundingBox().ymax) / 2)) < 36.8]
    dled = min(min_distance(tray, l_) for l_ in leds)
    a6 = 6.0
    b_in, b_out = r_in(tray, a6, 52.9, 36.6, 37.8), r_out(tray, a6, 52.9, 36.6, 37.8)
    dseg = min_distance(segs, tray)
    wt_rest, _, _ = thinnest(tray, keep=lambda P: rr(P) <= 36.5)                      # every tray wall inside the baffles' band (hoop, chamber walls, end walls, strips, sheet)
    T.add("HEAD-S2", "10.58 item 1: baffles: inner / outer radius at the LED at 6 deg, z 52.9 / tray to the %d LED bodies / segments to the tray / thinnest tray wall inside r 36.5 (mm)" % len(leds),
          "%.3f / %.3f / %.3f / %.3f / %.3f" % (b_in, b_out, dled, dseg, wt_rest["t"]), "36.70 / 37.40 (0.70 thick) / 0.19 or more / 0.30 or more / 0.80",
          abs(b_in - 36.70) <= 0.01 and abs(b_out - 37.40) <= 0.01 and dled >= 0.188 and dseg >= 0.298 and wt_rest["t"] >= 0.79,
          "the LED bodies' faces stand at r 36.50, their boxes' corners reach r 36.51; 1.1 tall (allowance). The outer face r 37.40 is 0.30 inside the cap's pads (r 37.70) as they slide down: row HEAD-M05")
    zt_ = tray.BoundingBox().zmax
    _, _, cs_ = PH.sheet_and_pads(51.93)
    sh_ = [(z_up(tray, 20.0, a_, 51.0, 53.5) or 0) - (z_down(tray, 20.0, a_, 53.5, 51.0) or 0) for a_ in range(0, 360, 15)]
    sh_t = min(v for v in sh_ if v > 0.05)                                            # the sheet where it is whole (pads stand 1.37 over the board; windows read 0)
    T.add("HEAD-S3", "10.54: tray top (pads, walls, baffles) z / pads / floor sheet thickness at r 20, -70 deg (mm)", "%.3f / %d / %.3f" % (zt_, len(cs_), sh_t),
          "53.30 (0.30 under the plate 53.6) / HEAD-M14 decides / 0.80", abs(zt_ - 53.3) <= 0.005 and abs(sh_t - 0.8) <= 0.01)
    ends = []
    for gd in PH.GROUPS:
        probe = ring(38.49, 38.51, 52.45, 52.55)
        sg_ = segs.intersect(probe.intersect(sector(38.0, 39.0, 52.0, 53.0, gd + 34.0, 4.0)))
        cp_ = cap.intersect(probe.intersect(sector(38.0, 39.0, 52.0, 53.0, gd + 34.0, 4.0)))
        def ang(sh, hi):
            pts = [v.toTuple() for v in sh.Vertices()]
            a_ = [(math.degrees(math.atan2(y, x)) - gd + 540.0) % 360.0 - 180.0 for x, y, z in pts]
            return max(a_) if hi else min(a_)
        ends.append((ang(cp_, False) - ang(sg_, True)) * math.radians(1.0) * 38.5)
    g_ = min(ends)
    dmin_sc = min_distance(segs, cap)
    T.add("HEAD-S4", "10.54: segment hold: end gap a end along the arc at r 38.5 (3 segments) / at the large print end (segment +0.3 long, slot -0.3: -0.3 a end) / small end (+0.3 a end) / "
          "segment to the cap's lips (mm)", "%.3f / %.3f / %.3f / %.3f" % (g_, g_ - 0.3, max(ends) + 0.3, dmin_sc), "0.35 / 0.0 or more (never binds) / info / 0.03 (rests on the lower lip)",
          abs(g_ - 0.35) <= 0.02 and g_ - 0.3 >= 0.0 and abs(dmin_sc - 0.03) <= 0.01,
          "no crush fit can hold over +-0.3 on both parts (0.05 to 0.65 a end); each segment is fixed with two dots of clear silicone adhesive from inside, which also fill the end gaps: lead to rule")
    # brief 10.56 item 1: click force (est.). Annular plate of constant thickness t, OUTER edge CLAMPED at the skirt (r a = 10.8), INNER edge
    # GUIDED (no slope) on a rigid centre (r b), total load W on the centre (Roark, table 11.2 case 1L; Timoshenko, plate with a rigid boss):
    #   y = 3 W (1 - nu^2) / (4 pi E t^3) * [ (a^2 - b^2) - 4 a^2 b^2 ln^2(a/b) / (a^2 - b^2) ]      ->  k = W / y
    # Lower bound: no stiff centre at all (the 0.55 centre bends like the 0.6 membrane): clamped solid plate, central load,
    #   y = 3 W (1 - nu^2) a^2 / (4 pi E t^3)
    E, nu = O_["btn_E"], O_["btn_nu"]
    tt, a_ = O_["btn_membrane"]
    b_ = O_["btn_centre_r"]
    lnab = math.log(a_ / b_)
    yk = 3 * (1 - nu ** 2) / (4 * math.pi * E * tt ** 3) * ((a_ ** 2 - b_ ** 2) - 4 * a_ ** 2 * b_ ** 2 * lnab ** 2 / (a_ ** 2 - b_ ** 2))
    k_ = 1.0 / yk
    k0 = 1.0 / (3 * (1 - nu ** 2) * a_ ** 2 / (4 * math.pi * E * tt ** 3))
    trav = 0.15 + O_["btn_travel"]
    f_ = 1.6 + k_ * trav
    T.add("HEAD-S5", "10.56 item 1: button click force (est.): membrane %.2f TPU 88A free from r %.1f to r %.1f (%.1f wide), outer edge clamped at the skirt, inner edge guided on a "
          "rigid centre: spring rate (N/mm) / travel to the click (0.15 + switch travel, mm) / force = 1.6 N switch + membrane (N) / the same with NO stiff centre (lower bound, N)"
          % (tt, b_, a_, a_ - b_), "%.2f / %.2f / %.2f / %.2f" % (k_, trav, f_, 1.6 + k0 * trav), "2.5 to 4 N (brief 10.56 item 1)", 2.5 <= f_ <= 4.0,
          "y = 3 W (1 - nu^2) / (4 pi E t^3) [(a^2 - b^2) - 4 a^2 b^2 ln^2(a/b) / (a^2 - b^2)] (Roark table 11.2 case 1L); E %.0f MPa (BASF Ultrasint TPU01 data sheet, typical, "
          "search result), Poisson %.2f (est.), switch travel %.2f (est., UNCONFIRMED); the centre (0.55) is not stiffer than the membrane (0.6): it is held flat by the finger "
          "(face dia 12); if it bent like the membrane, y = 3 W (1 - nu^2) a^2 / (4 pi E t^3) gives the lower figure; was 12.1 N (ring 0.8, r 6.0-10.8)" % (E, nu, O_["btn_travel"]))
    w, h, zc = PH.L["port_open"]
    cw, cb, cr = O_["counterbore"]
    stop_out = cover.intersect(ring(39.3, 40.5, 45.75, 56.0))                        # the stopper only (above the tongue and the strap)
    dgap = min_distance(stop_out, cap)
    bead_x = cover.intersect(ring(38.6, 39.1, 48.8, 49.0)).BoundingBox()
    ov_x = max(abs(bead_x.xmin), abs(bead_x.xmax)) - w / 2
    T.add("HEAD-S6", "10.54: cover: stopper to the opening's sides (measured, mm a side) / bead overlap behind the 0.8 outer lip at the ends, mid-height (mm); with +-0.15 a side on each part: "
          "body from squeezed to clear / bead overlap least", "%.3f / %.3f; %.2f to %.2f / %.2f" % (dgap, ov_x, dgap - 0.3, dgap + 0.3, ov_x - 0.3),
          "0.05 / 0.65; squeezed 0.25 at most / 0.3 or more (holds over the whole tolerance)", abs(dgap - 0.05) <= 0.01 and ov_x - 0.3 >= 0.3,
          "TPU 88A: the 0.6 bead squeezes through the 13.2 x 7.3 opening and sits in the cap's counterbore along both ends (tapering to 0 at the top) and the bottom, where the "
          "anchor flange also holds; no bead at the top edge (nail scallop 0.55): peeled out from the top with a fingernail (force not estimated)")
    xl = 7.0
    al = 90.0 - math.degrees(xl / 39.5)
    lip = (r_out(cap, al, 48.9, 38.4, 40.2) or 0) - (r_in(cap, al, 48.9, 38.4, 40.2) or 0)
    wall_a = (r_out(cap, 90.0 - math.degrees(3.5 / 39.0), 44.0, 38.4, 40.2) or 0) - (r_in(cap, 90.0 - math.degrees(3.5 / 39.0), 44.0, 38.4, 40.2) or 0)
    T.add("HEAD-S7", "10.54: cap: outer lip in front of the counterbore at x 7.0 / wall behind the anchor recess at x 3.5, z 44.0 (mm)", "%.3f / %.3f" % (lip, wall_a), "0.80 or more / 0.80 or more",
          lip >= 0.795 and wall_a >= 0.795, "the opening as seen from outside (13.2 x 7.3, r 39.2-40.0) and the cap's outside are unchanged")
    procs = {k.split(":")[0]: by[k].process for k in by if k.split(":")[0] in ("M-G03", "M-G06", "M-G07", "M-G08") and by[k].name != "usb-cover-open"}
    T.add("HEAD-S8", "10.54: process keys: tray / segments / button / cover", " / ".join(procs.get(k, "?") for k in ("M-G06", "M-G08", "M-G03", "M-G07")),
          "SLS_PA12 / SLS_PA12 / MJF_TPU / MJF_TPU", [procs.get(k) for k in ("M-G06", "M-G08", "M-G03", "M-G07")] == ["SLS_PA12", "SLS_PA12", "MJF_TPU", "MJF_TPU"])


def run_sweep():
    """Brief 10.54: ONLY the turning-on sweep HEAD-M04 / HEAD-M05 (the cap with button, segments and cover lowered and turned home)."""
    T = Rows("head")
    T.add("HEAD-RUN", "this run: --sweep (brief 10.54): only the sweep rows HEAD-M04 / HEAD-M05", "partial", "info", True)
    parts, D = build(["puck_head", "boards"])
    by = {"%s:%s" % (p.pn, p.name): p for p in parts}
    g = lambda k: by[k].shape  # noqa: E731
    cap, base, btn = g("M-G02:head-cap"), g("M-G01:head-base"), g("M-G03:button")
    tray, segs, cover = g("M-G06:light-tray"), g("M-G08:window-segments"), g("M-G07:usb-cover")
    hb = next(p for p in parts if p.name == "head-board")
    subs = [(s_["name"], s_["shape"]) for s_ in hb.subs]
    comps = [(n, s_) for n, s_ in subs if " board " not in n and "PCB" not in n]
    pcb = [s_ for n, s_ in subs if " board " in n or "PCB" in n]
    pack = g("BP-52:pack")
    SW1 = next(s_ for n, s_ in comps if "SW1" in n)
    bolt_in = PH.build_bolt(R["bolt_travel"])
    tongue_zone = sector(31.0, 33.6, 41.0, 50.0, 192.0, 34.0)
    _, base_nl = land_split(base)
    sweep_rows(T, [cap, btn, segs, cover], base_nl, tongue_zone, bolt_in, comps, pcb, pack, tray, SW1)
    return T


def run(quick=False, follow_up=False):
    import math
    T = Rows("head")
    if follow_up:
        quick = True
        T.add("HEAD-RUN", "this run: --follow-up (brief 10.44, 10.54): NOT run: the sweep HEAD-M04/M05 (python3 r4_checks_head.py --sweep), the ray test LP-16 and HEAD-F3", "partial", "info", True)
    parts, D = build(["puck_head", "boards", "puck_top", "harness"])
    by = {"%s:%s" % (p.pn, p.name): p for p in parts}
    g = lambda k: by[k].shape  # noqa: E731
    X = R["fix"]
    cap, base, bolt, btn = g("M-G02:head-cap"), g("M-G01:head-base"), g("M-G09:latch-bolt"), g("M-G03:button")
    tray, segs, cover = g("M-G06:light-tray"), g("M-G08:window-segments"), g("M-G07:usb-cover")
    hb = by["M-E01:head-board"] if "M-E01:head-board" in by else next(p for p in parts if p.name == "head-board")
    subs = [(s["name"], s["shape"]) for s in hb.subs]
    comps = [(n, s) for n, s in subs if " board " not in n and "PCB" not in n]
    pcb = [s for n, s in subs if " board " in n or "PCB" in n]
    top_comps = [(n, s) for n, s in comps if s.BoundingBox().zmin > 51.85]
    under_comps = [(n, s) for n, s in comps if s.BoundingBox().zmax < 50.95]
    pack = g("BP-52:pack")
    J4 = next(s for n, s in comps if "J4" in n)
    SW1 = next(s for n, s in comps if "SW1" in n)
    bolt_in = PH.build_bolt(R["bolt_travel"])
    turning = [cap, btn, segs, cover]
    tongue_zone = sector(31.0, 33.6, 41.0, 50.0, 192.0, 34.0)                    # the free tongue's place beside the bolt's inner end (preload)

    # ---- height and envelope
    zt = cap.BoundingBox().zmax
    T.add("HEAD-M01", "head top z (cap)", zt, "54.60 +-0.01", abs(zt - 54.6) <= 0.01, "127.60 above the seat plane; python3 params.py: 127.60 nominal")
    v = common_volume(cap, cylinder(R["pass_r"] - 0.005, 30, 51.9))
    T.add("HEAD-M02", "cap material inside r 37.70 below z 51.9 (mm3)", v, "0", v < TOL)
    vb = 0.0
    for a in (45, 135, 225, 315):                                                     # the post's own span (+-6.6 deg) less the key beside it (K +- KW + 0.3)
        lo, hi = a - 6.6, a + 6.6
        K = min(R["key_deg"], key=lambda k: abs(k - a))
        klo, khi = K - PH.KW - 0.3, K + PH.KW + 0.3
        lo, hi = (lo, min(hi, klo)) if K > a else (max(lo, khi), hi)
        if hi > lo:
            vb += common_volume(base, ring(R["post_trim_r"] + 0.005, 41, 38.55, 51.9).intersect(sector(30, 41, 30, 56, 0.5 * (lo + hi), hi - lo)))
    T.add("HEAD-M03a", "posts: base material outside r 37.40 over each post's span, the key beside it apart (mm3)", vb, "0", vb < TOL, "F14: window corrected (it took in the keys)")
    vt = common_volume(tray, ring(38.2 + 0.005, 41, 51.9, 56))
    T.add("HEAD-M03b", "tray material outside r 38.20 (mm3)", vt, "0", vt < TOL)

    # ---- static overlaps of every head part with every other and the neighbours
    head_keys = [k for k in by if by[k].owner == "puck" and k.split(":")[0] in ("M-G01", "M-G02", "M-G03", "M-G05", "M-G06", "M-G07", "M-G08", "M-G09", "M-S02",
                                                                              "BP-16", "BP-52", "BP-56", "BP-57", "BP-59", "BP-71")]
    neigh = [k for k in by if k.split(":")[0] in ("M-T01", "BP-70") or by[k].name in ("pack-wires", "supply-wires", "head-cable")]
    by_design = {frozenset(("M-G01:head-base", "M-G09:latch-bolt")): (10.0, 18.0, "tongue preload 0.4 x 5.0 x 8.0"),
                 frozenset(("M-G02:head-cap", "M-G03:button")): (0.0, 0.01, "button's cone press"),
                 frozenset(("M-G01:head-base", "M-G02:head-cap")): (2.9, 3.9, "four crush lands 0.15 into the pads' faces, 10.44 item 2 and 10.46 (3.38 mm3; it was 2.17 at 0.10)")}
    worst, pairs, design = 0.0, [], []
    ks = head_keys + neigh
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            if a in neigh and b in neigh:
                continue
            pa, pb = by[a].shape, by[b].shape
            v = common_volume(pa, pb)
            pn = {a.split(":")[0], b.split(":")[0]}
            if pn in ({"BP-71", "M-G01"}, {"BP-59", "BP-71"}, {"BP-16", "BP-70"}, {"BP-16", "M-S02"}):
                continue
            bd = by_design.get(frozenset((a, b)))
            if bd:
                design.append("%s/%s %.3f (%s)" % (a.split(":")[0], b.split(":")[0], v, bd[2]))
                if not (bd[0] <= v <= bd[1]):
                    pairs.append("%s/%s %.3f outside %.2f-%.2f" % (a, b, v, bd[0], bd[1]))
                continue
            if v >= 0.01:
                pairs.append("%s/%s %.3f" % (a, b, v))
                worst = max(worst, v)
    T.add("HEAD-OV1", "overlap between head parts and with drum top, collar inserts, wires (mm3; screws in inserts and the by-design presses excepted)", worst, "0",
          not pairs, "; ".join(pairs[:6]) if pairs else "by design: " + "; ".join(design))
    if True:                                                                          # brief 10.54: the tray and segments changed, OV2 and OV3 run in --follow-up too
        worst_c, wn = 0.0, ""
        for k in head_keys:
            for n, s in comps:
                v = common_volume(by[k].shape, s)
                if v > worst_c:
                    worst_c, wn = v, "%s/%s" % (k, n)
        T.add("HEAD-OV2", "overlap of head parts with every board component (mm3)", worst_c, "0", worst_c < 0.01, wn)
        vpcb = max(common_volume(by[k].shape, s) for k in head_keys if not k.startswith("BP-59") for s in pcb) if pcb else 0.0
        T.add("HEAD-OV3", "overlap of head parts with the bare board (screws excepted) (mm3)", vpcb, "0", vpcb < 0.01)
    vw_ = common_volume(base, g("BP-55:supply-wires"))
    T.add("HEAD-F11b", "supply wire '+' to the shroud's cheek (mm3 / smallest distance)", "%.3f / %.3f" % (vw_, min_distance(base, g("BP-55:supply-wires"))), "0 / > 0",
          vw_ < TOL, "the +x cheek starts at y 29.1, behind the wire's entry into J3 (10.38 item 6)")

    # ---- closure
    for K in R["key_deg"]:
        rk = z_down(base, 38.15, K, 44.0, 40.0)
        rt = z_down(base, R["key_tip_r"] - 0.02, K, 44.0, 40.0)
        lip = z_up(cap, 38.15, K, 39.5, 43.5)
        T.add("HEAD-M33/%g" % K, "key underside drop r 38.15 to the tip r 38.83 / cone angle (deg)", (rk - rt) if rk and rt else -1,
              "0.25 +-0.03 over 0.68 mm (20 deg)", rk is not None and rt is not None and abs((rk - rt) - 0.68 * PH.T20) < 0.03,
              "%.2f deg" % degrees(math.atan((rk - rt) / 0.68)) if rk and rt else "")
        T.add("HEAD-M07/%g" % K, "locked: key underside to lip top at r 38.15 (bearing band), key centre (mm)", (rk - lip) if rk and lip else -1, "0.00 to 0.03",
              rk is not None and lip is not None and -0.005 <= rk - lip <= 0.03)
        sl = sector(37.0, 41.0, 39.0, 50.0, K, 2 * PH.KW + 1)
        d = min_distance(cap.intersect(sl), base.intersect(sl))
        T.add("HEAD-M09k/%g" % K, "locked: cap to base round the key (smallest distance, mm)", d, "0.00 to 0.03 (lip on key)", d <= 0.03)
        skin_ok = common_volume(cap, sector(39.2 + 0.005, 39.995, 42.5, 49.0, K + 6.0, 20.0))
        full = sector(39.2 + 0.005, 39.995, 42.5, 49.0, K + 6.0, 20.0).Volume()
        T.add("HEAD-M08/%g" % K, "skin 0.80 outside the pocket whole (share of r 39.2-40.0 that is nylon)", skin_ok / full, "1.00", skin_ok / full > 0.999)
        tip = r_out(base, K, 45.0, 37.0, 39.5)
        pad = r_in(cap, K, 40.5, 36.0, 39.5)
        bear0 = r_in(cap.intersect(sector(36, 41, 38.9, 43.5, K, 2.0)), K, (lip or 41.0) - 0.01, 37.0, 39.2, h=0.01)
        T.add("HEAD-M06/%g" % K, "hooked overlap: key tip r - pad's inner face r (measured) / bearing width (key tip - start of the lip's top)", "%.3f / %.3f" % (tip - pad, tip - (bear0 or 99)),
              "1.15 +-0.02 / 0.70 or more", abs(tip - pad - 1.15) <= 0.02 and tip - (bear0 or 99) >= 0.70, "F14: measured on the solids; bearing 0.75 x 8 = 6.0 mm2 a key with the R0.5 key root and its lip relief")
        zl_line = z_down(base, 38.6, K, 44.0, 40.0) + PH.T20 * (38.6 - 37.55)
        zr_ = z_down(base, 37.55, K, 44.0, 39.0)
        T.add("HEAD-M25k/%g" % K, "key root round R0.5: underside at r 37.55 below the cone's line (mm; 0.30 for R0.5)", zl_line - zr_ if zr_ else -1, "0.25 to 0.35",
              zr_ is not None and 0.25 <= zl_line - zr_ <= 0.35, "10.38 item 4")
    # brief 10.44 item 2 (F9): the four crush lands; item 3 (F12): the ring of grip ribs
    lands, base_nl = rows_f9(T, cap, base, bolt_in, turning, tongue_zone)
    rows_f12(T, cap, base, cover)
    rows_final(T, base, bolt, segs)
    rows_small(T, by, cap, tray, segs, btn, cover, comps)
    # wrong way round: every placement that puts a key under another key's entry channel
    worst_w, ok_right = 9e9, max(common_volume(mv(cap, dz, -PH.TURN), base) for dz in (0.0, 1.5, 3.0, 5.0))
    for Ki in R["key_deg"]:
        for Kj in R["key_deg"]:
            if Ki == Kj:
                continue
            worst_w = min(worst_w, max(common_volume(mv(cap, dz, Kj - Ki - PH.TURN), base) for dz in (0.0, 1.5, 3.0, 5.0)))
    T.add("HEAD-M10", "cap placed with any key under another key's entry channel (12 placements), lowered from 5 mm to its seat: smallest of the largest overlaps (mm3) / the right placement",
          "%.2f / %.4f" % (worst_w, ok_right), "> 1 / 0", worst_w > 1.0 and ok_right < 0.01, "F14: was 180 deg only, at the seat only (a key can sit in a wrong pocket at the seat: the descent is what stops it)")
    # bolt
    db = min_distance(cap, bolt)
    walls = base.intersect(box(-37.4, -34.05, -4.0, 4.0, 40.6, 49.8))
    dg = min_distance(walls, bolt)
    T.add("HEAD-M11", "bolt out: to the cap's slot / to its guide's pocket walls (smallest distance, mm)", "%.3f / %.3f" % (db, dg), "0.13-0.17 / 0.13-0.17",
          0.13 <= db <= 0.17 and 0.13 <= dg <= 0.17, "F14: measured on the pocket's walls (the lug's stop contact and the tongue's preload are rows M12f, M12h)")
    di = min_distance(cap, bolt_in)
    T.add("HEAD-M12a", "bolt pushed in 1.6: to the cap (mm)", di, "0.30 or more", di >= 0.29)
    dip = min(min_distance(bolt_in, pack), min(min_distance(bolt_in, s) for n, s in under_comps))
    T.add("HEAD-M12b", "bolt pushed in: to the pack and the board's underside parts (mm)", dip, "0.30 or more", dip >= 0.3)
    rod = PH.release_rod()
    v_rc = common_volume(rod, cap)
    v_rb = common_volume(rod, bolt_in)
    T.add("HEAD-M12c", "F1 / 10.38 item 1: rod dia 1.5 through the cap's pinhole, tip at r 37.40 (bolt tip 0.30 inside the latch pad's face): overlap with the cap / with the pushed bolt (mm3)",
          "%.4f / %.4f" % (v_rc, v_rb), "0 / 0 (touching)", v_rc < TOL and v_rb < TOL)
    worst_t, dmin_t = 0.0, 9e9
    for k in range(1, 25):
        a = -0.5 * k
        r_, c_ = rod.rotate(O, Z, a), cap.rotate(O, Z, a)
        worst_t = max(worst_t, common_volume(r_, base), common_volume(c_, base_nl.fuse(bolt_in)))     # the lands' designed press in the last 2 deg: row HEAD-F9b
        dmin_t = min(dmin_t, min_distance(r_, base))
    T.add("HEAD-M12d", "F2: cap turned open 12 deg in 0.5 deg steps with the rod in place: overlap with base and pushed bolt (mm3) / rod to the base (mm)", "%.4f / %.3f" % (worst_t, dmin_t),
          "0 / 0.30 or more", worst_t < 0.01 and dmin_t >= 0.3, "guide cut back to r 36.9 on the rod's path; the crush lands' designed press is row HEAD-F9b")
    ribs_ = compound(PH.grip_ribs())
    dph = min_distance(PH.pinhole(r0=39.9, r1=40.5), ribs_)
    zs_ = PH.R["fix"]["pinhole"][1] + 1.6
    skin = r_out(cap, 180.0, zs_, 38.0, 40.5) - r_in(cap, 180.0, zs_, 37.0, 40.5)
    T.add("HEAD-M12e", "pinhole: plain nylon round it on the outer face to the nearest grip rib (disc dia 4, 10.44 item 3) / skin it passes (mm)", "%.2f / %.2f" % (dph, skin), "1.0 or more / 0.8 (ruled)",
          dph >= 0.995 and skin >= 0.78)
    vstop = common_volume(base.cut(tongue_zone), bolt.translate(V(-0.05, 0, 0)))
    T.add("HEAD-M12f", "HG-1: bolt moved 0.05 outward overlaps the guide at its lug (the stop works) (mm3)", vstop, "> 0", vstop > 1e-3)
    gw = (r_out(base, 180.0, 39.5, 33.5, 38.0) or 0) - 34.0
    T.add("HEAD-HG1", "HG-1: the stop wall behind the bolt's lug: guide r 34.0 to its face (mm)", gw, "1.0 or more", gw >= 1.0, "was a 0.40 roof ledge")
    tg = r_out(base, 200.0, 45.0, 31.0, 34.5)
    gb = r_in(base, 186.0, 45.0, 33.5, 37.0)
    T.add("HEAD-M12h", "F2: tongue as printed: outer face r (free) - the bolt's inner end r 33.0 = preload (mm)", (tg or 0) - 33.0, "0.40 +-0.02", tg is not None and abs(tg - 33.4) <= 0.02)
    T.add("HEAD-HG6", "HG-6: slit between the free tongue and the guide's back face (mm)", (gb or 0) - (r_out(base, 186.0, 45.0, 31.0, 33.8) or 0), "0.6 or more",
          gb is not None and gb - r_out(base, 186.0, 45.0, 31.0, 33.8) >= 0.59)
    E60, I_ = 1000.0, 8.0 * 1.2 ** 3 / 12.0
    k_t = 3 * E60 * I_ / 20.0 ** 3
    T.add("HEAD-M12g", "F2: tongue's push on the bolt in its last 0.4 mm (hot, est.) / the bolt's friction (0.3 x its weight)", "%.2f N / %.4f N" % (k_t * 0.4, 0.3 * 0.29e-3 * 9.81),
          "push > 10 x friction", k_t * 0.4 > 10 * 0.3 * 0.29e-3 * 9.81, "free length 20 (the r3 root block that cut it to 7.7 mm is gone); 1.7 N and 15 MPa (est., 23 C) when the key pushes it 2.0")
    vfoot = common_volume(base, cylinder(1.0, 36.0, 38.6, -37.0, 0.0))
    T.add("HEAD-HG12", "HG-12: the foot's release hole is gone (base material in the old hole dia 2.0 at r 37.0, 180 deg) (mm3)", vfoot, "full (6.3)", vfoot > 6.0)
    # bolt first, keys second (closing direction = cap turned further counter-clockwise)
    vb1 = common_volume(mv(cap, 0.0, 0.30), bolt)
    vk1 = common_volume(mv(cap, 0.0, 0.30), base_nl)
    T.add("HEAD-M34", "cap turned 0.30 deg on past home: bolt overlap > 0 while keys still 0 (mm3; the crush lands apart: HEAD-F9b)", "%.3f / %.3f" % (vb1, vk1), "> 0 / 0", vb1 > 0 and vk1 < TOL)
    # shadow line and foot
    zc0 = cap.BoundingBox().zmin
    zf = z_up(base, 39.8, 300.0, 36.0, 39.0)
    T.add("HEAD-M27", "shadow line: cap's bottom edge to the foot's top (mm)", zc0 - zf, "0.50 +-0.02", abs(zc0 - zf - 0.5) <= 0.02)
    t_in = z_up(base, 38.0, 300.0, 36.0, 39.0) - z_down(base, 38.0, 300.0, 39.0, 35.0)
    t_gr = z_up(base, 38.75, 300.0, 36.0, 39.0) - z_down(base, 38.75, 300.0, 39.0, 35.0)
    lip_in = r_in(base, 300.0, 38.3, 38.6, 40.1)
    T.add("HEAD-M28", "foot thickness inside the groove (r 38.0) / under the groove (r 38.75) (mm)", "%.2f / %.2f" % (t_in, t_gr), "2.0 / 1.5", abs(t_in - 2.0) < 0.02 and abs(t_gr - 1.5) < 0.02,
          "F14: measured (was hard-coded)")
    T.add("HEAD-HG5", "HG-5 / F7: the foot's outer lip beside the groove (r from groove to 40.0, mm)", 40.0 - (lip_in or 40.0), "1.0 or more", lip_in is not None and 40.0 - lip_in >= 0.99,
          "groove r 38.5-39.0 x 0.5 (10.40 item 3)")
    fill9 = min(common_volume(base, sector(r - 0.04, r + 0.04, 38.6, 39.9, a, 0.3)) / sector(r - 0.04, r + 0.04, 38.6, 39.9, a, 0.3).Volume()
                for a in (54.0, 126.0, 233.0, 306.0) for r in (33.85, 33.95, 34.05))
    T.add("HEAD-HG9", "HG-9: the 0.15 slits beside the floor screws' clearances (r 33.9-34.0 at 54/126/233/306 deg, z 38.6-39.9): share of nylon", fill9, "1.00 (closed)",
          fill9 > 0.999, "key root at r 33.5")
    dt = by["M-T01:drum-top"].shape
    zdt = max(z_up(dt, r, a, 20.0, 36.5) or 0 for r in (36.0, 38.0, 39.9) for a in (0.0, 180.0))
    T.add("HEAD-M24", "finger room on the grip sides (0 / 180 deg) at r 36 to 39.9: foot underside 36.5 to the drum top (mm)", 36.5 - zdt, "8.0 or more (brief 10.28 item 5)",
          36.5 - zdt >= 8.0, "the definition's 9.5 is replaced by 10.28 item 5; the drum top (joint package) rose under the foot (10.36 and its later corrections): 9.40 at 23:40, now this value")
    # sideways play of the locked cap (F9): cap's bore and pads to the rim wall, all round away from the keys and the bolt
    ring_z = (42.6, 44.4)
    keep = [(K - PH.KW - 4.5, K + PH.KW + 4.5) for K in R["key_deg"]] + [(165.0, 195.0), (60.0, 120.0)] + \
        [(PH.pad_span(K)[1] - 7.0, PH.pad_span(K)[1] + 1.0) for K in R["key_deg"]]          # every 4 deg window that holds a crush land (10.44 item 2; LE - 2.74 to LE - 0.17): row HEAD-F9c
    dmin9 = 9e9
    for a in range(0, 360, 4):
        if any(lo <= a <= hi or lo <= a - 360 <= hi for lo, hi in keep):
            continue
        sl = sector(35.5, 40.5, ring_z[0], ring_z[1], a + 2.0, 4.0)
        cb, bb_ = cap.intersect(sl), base.intersect(sl)
        if cb.Volume() > 1e-6 and bb_.Volume() > 1e-6:
            dmin9 = min(dmin9, min_distance(cb, bb_))
    T.add("HEAD-M09", "locked cap to the base's rim wall all round, away from keys, bolt, port and the four crush lands (smallest distance, mm)",
          dmin9, "0.30 +-0.02 (as defined)", abs(dmin9 - 0.30) <= 0.02, "the free sideways play is 0.00 now: the crush lands centre the cap (10.44 item 2, row HEAD-F9c)")
    sk = base.intersect(sector(37.0, 38.3, 38.4, 39.4, 0.0, 66.0))
    T.add("HEAD-F13", "F13: black skirt in the shadow line at 0 deg (-33..+33): base material r 37.2-38.2, z 38.5-39.3 (mm3) / to the pack (mm)",
          "%.1f / %.3f" % (sk.Volume(), min_distance(sk, pack)), "> 30 / 0.2 or more", sk.Volume() > 30 and min_distance(sk, pack) >= 0.2)
    # top plate, button
    dpl = min(min_distance(cap, s) for n, s in top_comps)
    T.add("HEAD-M13", "cap (plate, slots) to every top-face part (mm)", dpl, "0.40 or more (L1 0.50)", dpl >= 0.4)
    dpt = min_distance(cap, tray)
    T.add("HEAD-M15", "F10 / 10.54: cap's plate to the tray (pads, walls, baffles; unloaded gap, mm)", dpt, "0.30 +-0.02 (brief 10.54 item 2; was 0.20)", abs(dpt - 0.3) <= 0.02,
          "pads 0.3 under the plate: the cap's press stop (10.38 item 2); the SLS tolerance is larger")
    # plate sag over each top-face part, between the pads (est.; 10.44 item 4)
    cs = row_m14(T, top_comps)
    nn = [sorted(math.hypot(x - u, y - w_) for u, w_ in cs)[1] for x, y in cs]
    T.add("LP-22", "plate pads: count / largest gap to the nearest pad (mm)", "%d / %.2f" % (len(cs), max(nn)), "> 30 / 10 or less", len(cs) > 30 and max(nn) <= 10.0)
    live = PH.sheet_windows_from_board(subs)
    same = sorted(live) == sorted(tuple(r) for r in X["sheet_windows"])
    T.add("LP-21", "the floor sheet's part windows equal the live board model's top-face parts (10.38 item 2: it follows the board)", "%d / %d" % (len(live), len(X["sheet_windows"])),
          "equal", same, "if not: python3 puck_head.py --sheet-windows and paste into params_r4_head.py")
    dsw = min_distance(btn, SW1)
    T.add("HEAD-M16", "button pad to the switch's top (mm)", dsw, "0.15 +-0.01", abs(dsw - 0.15) <= 0.011)
    dbo = min(min_distance(btn, s) - (0.1 if 52.85 < s.BoundingBox().zmax < 52.95 else 0.0) for n, s in top_comps if "SW1" not in n)
    T.add("HEAD-M17", "button to every other top-face part, at their largest heights (+0.1 on the 1.0 parts) (mm)", dbo, "0.30 or more (10.26 item 3)", dbo >= 0.299)
    T.add("HEAD-M18", "button face below the head's top (mm)", zt - z_up(btn, 2.0, 0.0, 53.0, 55.0), "0.50 +-0.01", abs(zt - z_up(btn, 2.0, 0.0, 53.0, 55.0) - 0.5) <= 0.01)
    t5 = z_up(btn, 5.0, 30.0, 53.0, 55.0) - z_down(btn, 5.0, 30.0, 55.0, 53.0)
    t8 = z_up(btn, 9.0, 30.0, 53.0, 55.0) - z_down(btn, 9.0, 30.0, 55.0, 53.0)
    T.add("HEAD-HG7", "HG-7 / F5 / 10.56: button's membrane thickness at r 5.0 (under the face) / r 9.0 (mm)", "%.3f / %.3f" % (t5, t8),
          "0.60 +-0.01 (TPU 88A, brief 10.56 item 1: 0.6 at the least; was 0.8 from r 6.0)", abs(t5 - 0.6) <= 0.01 and abs(t8 - 0.6) <= 0.01)
    btn_pressed_rows(T, btn, top_comps)
    vup = common_volume(btn.translate(V(0, 0, 0.3)), cap)
    vdn = common_volume(btn.translate(V(0, 0, -0.1)), cap)
    bead = r_out(btn, 90.0, 53.1, 11.0, 12.5) - 11.6
    bead2 = r_out(btn, 35.0, 53.45, 10.0, 12.5) - 11.6
    broot = (z_up(btn, 11.65, 90.0, 52.5, 53.61) or 0) - (z_down(btn, 11.65, 90.0, 53.61, 52.5) or 0)
    T.add("HEAD-F6", "F6 / HG-4 / 10.54: button pulled up 0.3 / pushed down 0.1: overlap with the cap (mm3) / bead proud of the hole's lower edge (90 deg) / its height at r 11.65 "
          "(root) / over Q4, Q5, Q7 (mm)", "%.3f / %.3f / %.2f / %.2f / %.2f" % (vup, vdn, bead, broot, bead2), "> 0 / > 0 / 0.40 / 0.55 or more / 0.00 (no bead there)",
          vup > 0.05 and vdn > 0.05 and abs(bead - 0.4) <= 0.02 and broot >= 0.55 and bead2 <= 0.01,
          "bead 0.4 proud, 0.6 tall at its root (z 53.0-53.6), 0.2 at its tip; none over the three transistors at home or in the turn (it would be 0.3, under the 0.6 rule): it holds on 285 deg (brief 10.58 item 2)")
    vl = common_volume(cap, ring(11.0, 12.2, 52.5, 53.59))
    T.add("HEAD-HG4", "HG-4: the cap's three snap lips are gone (cap material under the plate at r 11.0-12.2) (mm3)", vl, "0", vl < TOL)
    # screws
    ins2 = g("BP-71:post-inserts").BoundingBox()
    sc2 = g("BP-59:tray-screws").BoundingBox()
    T.add("HEAD-M19", "M2 screw: thread in the insert / head under the lug top z 53.2 (mm)", "%.2f / %.2f" % (ins2.zmax - sc2.zmin, 51.9 + R["lug_t"] - sc2.zmax),
          "3.7 +-0.1 / 0 to 0.2", abs(ins2.zmax - sc2.zmin - 3.7) <= 0.1 and 0 <= 51.9 + R["lug_t"] - sc2.zmax <= 0.2)
    from bought import fasteners as F
    hole = [F.insert_hole_cutter(PH.M2_INSERT, x, y, z_open=50.9, up=False) for x, y in PH.POSTS]
    dn = min(min_distance(h, ring(R["post_trim_r"], 45, 45.0, 50.9)) for h in hole)
    T.add("HEAD-M20", "nylon between each M2 insert hole and the post's flat (mm)", dn, "0.80 or more", dn >= 0.79)
    ci = by["BP-70:collar-inserts"].shape.BoundingBox()
    s3 = g("BP-16:collar-screws").BoundingBox()
    x3, y3 = P_collar = PH.P["collar_nuts"][0][0]
    a3_ = degrees(math.atan2(y3, x3))
    hb_z = z_up(dt, math.hypot(x3, y3), a3_, 24.0, s3.zmin + 0.01)
    T.add("HEAD-M22", "M3 screw: thread in the insert / tip to the hole's floor (measured) (mm)", "%.2f / %.2f" % (ci.zmax - s3.zmin, s3.zmin - (hb_z or 0)), "3.6 or more / 1.0 or more",
          ci.zmax - s3.zmin >= 3.6 and hb_z is not None and s3.zmin - hb_z >= 1.0, "F14: hole floor z %.2f read from the drum top" % (hb_z or 0))
    # tray, light
    if True:                                                                          # brief 10.54: run in --follow-up too
        def is_led(s):                                                                # the 18 white LEDs on the light ring r 36.1 (as in row HEAD-S2)
            b_ = s.BoundingBox()
            return 35.4 < math.hypot((b_.xmin + b_.xmax) / 2, (b_.ymin + b_.ymax) / 2) < 36.8
        d_all = [(min_distance(tray, s), is_led(s)) for n, s in top_comps]
        dtr = min(d for d, led in d_all if not led)
        dtl = min(d for d, led in d_all if led)
        T.add("LP-01", "tray (walls, baffles, floor sheet, pads) to every part on the board's top face but the LEDs / to the %d white LEDs (mm)" % sum(1 for d, led in d_all if led),
              "%.3f / %.3f" % (dtr, dtl), "0.30 or more / 0.19 or more (brief 10.58 item 1: baffles r 36.70-37.40)", dtr >= 0.299 and dtl >= 0.188)
        dsg = min(min_distance(segs, s) for n, s in top_comps)
        T.add("LP-02a", "window segments to every top-face part (mm)", dsg, "0.30 or more", dsg >= 0.3)
    dst = min_distance(segs, tray)
    T.add("LP-02b", "window segments to the tray's baffles and end walls (mm)", dst, "0.30 or more", dst >= 0.29)
    T.add("LP-03", "tray: one valid solid", len(tray.Solids()), "1", len(tray.Solids()) == 1 and tray.isValid())
    seg_ok = all(sg.isValid() for sg in segs.Solids()) and len(segs.Solids()) == 3
    vseg = common_volume(segs, cap)
    T.add("LP-10", "window segments: three valid solids / overlap with the cap (mm3)", "%d / %.4f" % (len(segs.Solids()), vseg), "3 / 0 (brief 10.54: no crush ribs; HEAD-S4)",
          seg_ok and vseg < TOL, "held by two dots of clear silicone adhesive each (lead to rule): HEAD-S4")
    rs = None
    for k in range(0, 80):
        r = 39.95 - 0.01 * k
        zz = z_up(cap, r, 0.0, 51.0, 55.0)
        if zz is None or zz < 92.4 - r - 0.02:
            rs = r
            break
    T.add("LP-07", "black chamfer below the band: chamfer's lower edge to where the slot starts, along the chamfer (mm)", (40.0 - rs) * 2 ** 0.5 if rs else -1, "0.5 or more",
          rs is not None and (40.0 - rs) * 2 ** 0.5 >= 0.5)
    # port
    boot, shell = PH.usb_plug_envelope()
    dpo = min_distance(boot, cap)
    T.add("LP-11", "opening to the plug body 12.35 x 6.5 seated (mm)", dpo, "0.35 or more", dpo >= 0.35)
    vc = common_volume(cover, cylinder(R["cap_wall_r"][0] - 0.005, 30, 60))
    T.add("LP-12", "cover: material inside r 38.5 (mm3)", vc, "0", vc < TOL)
    win = base.intersect(box(-6.0, 6.0, 36.9, 38.3, 46.0, 52.0))
    dab = min_distance(win.intersect(box(-6, 6, 36, 39, 50.85, 52)), J4)
    dsd = min_distance(win.intersect(box(3.0, 6, 36, 39, 46, 50.85)).fuse(win.intersect(box(-6, -3.0, 36, 39, 46, 50.85))), J4)
    dbl = min_distance(win.intersect(box(-2.8, 2.8, 36, 39, 46, 48.0)), J4)
    T.add("LP-13", "F14 / F3: shroud's window to the socket's shell: above (brow) / at the rounded sides / below (mm)", "%.3f / %.3f / %.3f" % (dab, dsd, dbl), "0.05 / 0.15 / 0.15 (+-0.02)",
          abs(dab - 0.05) <= 0.02 and abs(dsd - 0.15) <= 0.02 and abs(dbl - 0.15) <= 0.02, "window follows the shell's stadium (was a rectangle with open corners)")
    T.add("HEAD-HG2", "HG-2: base is one solid with one shell (no sealed hollow)", "%d / %d" % (len(base.Solids()), len(base.Shells())), "1 / 1", len(base.Solids()) == 1 and len(base.Shells()) == 1)
    vfin = common_volume(base, ring(37.0, 37.44, 50.93, 51.25).intersect(box(-3.4, 3.4, 30.0, 40.0, 50.0, 52.0)))
    T.add("HEAD-HG3", "HG-3 / F4: base material in front of the band's back face r 37.45 under the brow's lead-in (a fin) (mm3)", vfin, "0", vfin < 1e-3, "lead-in is a revolved cut")
    # cover
    cov_open = D["puck_head"]["show"]["usb-cover-open"].shape
    t_fl = [r_out(cover, 90.0 - degrees(xx / 38.7), 43.5, 38.4, 39.5) - 38.52 for xx in (3.0, 3.9)]
    t_st = r_out(cover, 90.0, 43.2, 38.4, 39.8) - 38.52
    T.add("HEAD-HG8", "HG-8 / F8 / 10.54: cover's anchor flange thickness at x 3.0 / x 3.9 (mm) / strap in the notch at x 0 (mm)", "%.2f / %.2f / %.2f" % (t_fl[0], t_fl[1], t_st),
          "0.64 / 0.64 / 0.80 (+-0.03; brief 10.54: 0.8, 0.6 at the least where 0.8 cannot fit: the flange)", all(abs(t - 0.64) <= 0.03 for t in t_fl) and abs(t_st - 0.8) <= 0.03)
    T.add("HEAD-HG11", "HG-11: cover, closed / drawn open: solids", "%d / %d" % (len(cover.Solids()), len(cov_open.Solids())), "1 / 1",
          len(cover.Solids()) == 1 and len(cov_open.Solids()) == 1)
    vco = common_volume(cover, cap)
    T.add("HEAD-F11c", "F11c: cover to cap (overlap mm3 / smallest distance mm)", "%.4f / %.3f" % (vco, min_distance(cover, cap)), "0 / > 0", vco < TOL)
    # the open port's ray test (LP-16, F3, 10.40 item 6)
    if not follow_up:
        nb_shapes = [(k, by[k].shape) for k in by if k.split(":")[0] in ("M-T01", "BP-70") or by[k].name in ("pack-wires", "supply-wires", "head-cable")]
        shp = [("cap", cap), ("base", base), ("bolt", bolt), ("tray", tray), ("pack", pack), ("plate", g("M-G05:spreader-plate"))] + \
              [(("BOARD " + n) if (" board " in n or "PCB" in n) else n, s) for n, s in subs] + nb_shapes
        XS = ray_prep(shp)
        tot, bad = port_rays(XS, step=0.4 if quick else 0.2)
        ntot = sum(tot.values())
        nparts = sum(1 for b in bad if not b[2].startswith("BOARD"))
        nboard = sum(1 for b in bad if b[2].startswith("BOARD"))
        inside = all(abs(b[4][0]) <= 5.0 for b in bad if b[2].startswith("BOARD"))
        T.add("LP-16", "open port, %d lines from 25 directions (grid %.1f): lines that reach a board part other than J4, the pack, a wire / the bare board (share)" % (ntot, 0.4 if quick else 0.2),
              "%d / %d (%.3f %%)" % (nparts, nboard, 100.0 * nboard / ntot), "0 / 0.1 % or less, all within the 10 mm marker strip", nparts == 0 and nboard <= 0.001 * ntot and inside,
              "the board lines pass the socket's sliding gaps (0.05 over the shell, 0.15 ring) and meet its edge or underside at |x| <= 3.6: lead to rule (10.40 item 6)")
        T.add("HEAD-F3", "F3: lines through the open port that reach the ESP32 module U1", sum(1 for b in bad if "U1" in b[2]), "0", not any("U1" in b[2] for b in bad), "was 4 (level, straight on)")
    # masses
    ms = {p.pn: p.mass() for p in parts if p.pn in ("M-G01", "M-G02", "M-G03", "M-G06", "M-G08", "M-G07", "M-G09")}
    T.add("HEAD-MASS", "masses (g): base / cap / bolt / button / tray / 3 segments / cover", " / ".join("%.2f" % ms[k] for k in ("M-G01", "M-G02", "M-G09", "M-G03", "M-G06", "M-G08", "M-G07")),
          "info", True)
    if not quick:
        sweep_rows(T, turning, base_nl, tongue_zone, bolt_in, comps, pcb, pack, tray, SW1)
    return T


if __name__ == "__main__":
    if "--sweep" in sys.argv:
        T_ = run_sweep()
        T_.package = "head_sweep"
        sys.exit(T_.report())
    sys.exit(run(quick="--quick" in sys.argv, follow_up="--follow-up" in sys.argv).report())
