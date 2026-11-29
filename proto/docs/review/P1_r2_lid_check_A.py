#!/usr/bin/env python3
"""Checker A (geometry, tolerances, mechanics, manufacture): independent recomputation of the P1 r2 lower lid.

Document under check: proto/docs/P1_r2_lid_group.md (28 Nov 2026, the file of 04:25).  Every dimension below is typed
from that document's sections 3 and 4 (the page says which), not from the author's script.  Nothing is imported from
the author's script.  The author's numbers are read only in the LAST section, to list the differences: from
P1_r2_lid_check_A_author_0425.json, a copy of the values of P1_r2_lid_numbers.json as it was when it was checked
(the author's own file has been rewritten since, for the corrections that followed the draft of this check).

Section C2 goes beyond checking: it shows why a flat top ring cannot give the edge tube one place and computes a top
ring that can (the cure proposed for finding A-04).  Facts taken from research report R9 (web) are marked R9.

Run:  python3 P1_r2_lid_check_A.py            prints everything (uses the saved rubber-section results if present)
      python3 P1_r2_lid_check_A.py --fe       first computes the missing rubber-section cases (slow: about 1 to 2 min
                                              each, one processor) and saves them in P1_r2_lid_check_A_fe.json

Frame: r from the lid's axis, z up, mm.  z = 0 is the dome's outer surface at the hole edge (r 46); seat plane z -73.0.
Tags in the output:  EST = an estimate with stated bounds;  DOC = the document's value;  MINE = recomputed here.
"""
import json
import os
import sys
from math import asin, atan, atan2, acos, cos, degrees, exp, hypot, log, pi, radians, sin, sqrt, tan

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FE_FILE = os.path.join(HERE, "P1_r2_lid_check_A_fe.json")
# The comparison uses the author's numbers AS CHECKED (file of 28 November 04:25).  The author's own P1_r2_lid_numbers.json has been
# rewritten since 06:33 for the corrections that followed the draft of this check, so a copy of the checked values is kept beside this script.
AUTHOR_JSON = os.path.join(HERE, "P1_r2_lid_check_A_author_0425.json")
N = {}            # my numbers by key, for the comparison at the end
FLAGS = []        # things that do not hold


def out(s=""):
    print(s)


def head(s):
    out()
    out("=" * 110)
    out(s)
    out("=" * 110)


def num(key, val, unit="", note=""):
    N[key] = val
    if isinstance(val, float):
        out("  %-62s %11.3f %-6s %s" % (key, val, unit, note))
    else:
        out("  %-62s %11s %-6s %s" % (key, val, unit, note))
    return val


def flag(level, where, what):
    """level: B blocker, M major, m minor."""
    FLAGS.append((level, where, what))
    out("  >>> [%s] %s: %s" % ({'B': 'BLOCKER', 'M': 'MAJOR', 'm': 'minor'}[level], where, what))


def ok(name, cond, detail=""):
    out("  [%s] %s %s" % ("holds" if cond else "DOES NOT HOLD", name, detail))
    return cond


# =====================================================================================================================
# 0. THE DOCUMENT'S GEOMETRY (typed from P1_r2_lid_group.md sections 2 to 4 and 10)
# =====================================================================================================================
R_OUT = 172.0            # 3: outer sphere radius
HOLE_R = 46.0            # 3: hole dia 92.0 +0.5/0
OD = 281.0               # 3: outside diameter over the outer corners, +-1.0
T0 = 3.0                 # 3: design thickness; 3.0 to 4.2 accepted
H_DRAW = 68.3            # 3: drawing dimension C, +-2.0
SEAT_Z = -73.0
S1_T, LAND_T, S2_T, S2_SQ = 2.0, 1.2, 1.6, 1.55          # 3 "how the stack is paid for"
WEB_T = 1.0                                              # 4.1
RING_R = (123.0, 164.5)                                  # 4.1 web
LAND_R = (131.0, 143.1)
WALL_R = (143.1, 144.3)
WALL_H = 8.48                                            # 4.1: wall top above the land
Z_LAND = -69.8
Z_ROOF = Z_LAND + WALL_H                                 # -61.32
LIP_R = ((123.0, 124.2), (163.3, 164.5))                 # 4.1 edge lips, down to z -72.0
BOSS_N, BOSS_D, BOSS_R = 12, 7.5, 147.0
TOP_R, TOP_T = (139.6, 151.0), 2.0                       # 4.2
S1_R, S2_R = (124.2, 163.3), (133.0, 142.6)              # 2.2
TUBE_OD, TUBE_ID = 6.0, 4.0
G1_T, G1_SQ, G2_T, G2_SQ = 1.6, 1.5, 0.8, 0.75           # 4.3 / 4.4: "+1.5 (G1 squeezed)", "-0.75"
G1_R, G2_R = (46.3, 54.0), (46.3, 62.0)
HUB_TOP_Z, HUB_FLANGE_R, HUB_RIM_T = 3.7, 54.0, 1.2      # 4.3
SLEEVE_R_IN, SLEEVE_Z_BOT = 42.0, -7.0
THREAD_D, THREAD_P = 87.6, 1.5
THREAD_Z_TOP = 0.5
WELL_R, WELL_Z_BOT = (35.45, 36.6), -7.5
HUB_RIBS = (6, 1.0, -6.0, 3.2)                           # n, thickness, z bottom, z top
LUG = dict(angles=(90.0, 205.0, 330.0), width_deg=20.0, r=(47.5, 55.5), z=(3.0, 4.2))
COLLAR_R, COLLAR_TOP_Z = (43.95, 45.0), -0.6             # 4.4
NUT_LIP_R = 62.0
NUT_ROOF = ((44.75, -7.0), (56.0, -9.0))
POST = dict(n=6, d=3.0, r=58.0, tip_z=-14.79)
SPOKE = dict(n=3, w=2.0, r=(37.4, 43.95), z=(-10.0, -7.5), angles=(105.0, 225.0, 345.0))
BAY_R, BAY_Z = (35.5, 37.4), (-12.0, -8.0)
SLOT = dict(depth=1.1, z=(-10.6, -9.0), entry_w_deg=10.0, entry=(25.0, 145.0, 265.0), locked=(45.0, 165.0, 285.0), dip=0.3, entry_top_z=-9.0)
CAP_CONE = ((42.0, -13.5), (74.0, -17.9))                # 4.5
CAP_INNER_TOP = -12.7
CAP_T = 1.2
CHIM_R, CHIM_Z = (33.75, 35.25), (-13.75, 8.25)
MAG = dict(d=3.18, t=1.59, r=32.75, top_z=8.15, pocket_d=3.25, pocket_depth=1.7, boss_r_in=31.0, boss_w=5.0, boss_z=(6.25, 8.25))
PIN = dict(d=2.0, L=3.0, z=-9.6, proud=1.1)
LANDR = 68.8                                             # nozzle-ring land dia 137.6
RELIEF = dict(depth=0.25, z=(-20.4, -18.3))
CAP_FLANGE = dict(r=(73.2, 75.5), z=(-22.0, -20.4))
POCKET = dict(n=6, w=3.6, r=(71.2, 74.8), L=9.5, floor_z=-21.2)
SKIRT_R, SKIRT_Z_BOT, SHOULDER_Z = (71.0, 73.2), -26.8, -21.0
CORD = dict(d=2.0, groove_w=2.2, groove_depth=1.35, z=-25.0, groove_bottom_d=143.7)
KEY = dict(w=1.0, r=73.55, z=(-24.0, -22.0))
RING = dict(bore_r=68.9, bottom_z=-19.2, crest=(75.5, -16.54), nose=(76.0, -17.14), rib_w=1.5, rib_r=(72.5, 75.45), rib_n=12,
            bead_h=0.20, bead_w=0.5, gap=2.0)            # 4.6
PAD = dict(od=3.0, bore=2.0, L=8.0, n=6, r=73.0)
FRAME = dict(wall_r=(69.2, 70.3), z=(-31.0, -21.0), flange_r=73.0, flange_t=1.0, band_t=0.8, groove_depth=0.2)   # 4.7
BASKET = dict(r_in=73.65, wall=1.0, rim_top_z=-22.3, bead_h=0.4, bead_z=(-24.2, -23.2), ledge=(71.0, -31.05), dish_z=-43.0, floor_z=-42.0,
              flange_top_z=-35.65)                       # 4.8
DRUM = dict(r=61.5, foot_z=0.30, guard_z=9.5, deck_z=10.2, hall_r=33.25, hall_z=12.2, head_top_target=55.0, head_top_limit=60.0)  # 10
SEAT_PANS = (128.0, 139.0, 149.0, 158.0)
E_AL, SY_AL, G_AL, RHO_AL = 68900.0, 276.0, 26000.0, 2.70
A_AL, A_GLASS, A_SS, A_PEEK, A_POM, A_SIL = 23.6e-6, 9.0e-6, 16.5e-6, 47e-6, 110e-6, 280e-6

# =====================================================================================================================
# A. THE DOME
# =====================================================================================================================
head("A. THE DOME (Part 1a)")
ZC = -sqrt(R_OUT ** 2 - HOLE_R ** 2)


class Dome:
    """A spherical dome whose OUTER surface passes through (r 46, z 0).  R: outer radius, t: thickness."""

    def __init__(self, R=R_OUT, t=T0, od=OD):
        self.R, self.t, self.od = R, t, od
        self.zc = -sqrt(R * R - HOLE_R ** 2)
        s = od / 2 / R
        self.th = asin(s)                                 # polar angle of the edge = slope of the glass there
        self.ro, self.zo = od / 2, self.zc + R * cos(self.th)
        self.ri, self.zi = (R - t) * s, self.zc + (R - t) * cos(self.th)

    def z_out(self, r):
        return self.zc + sqrt(self.R ** 2 - r * r)

    def z_in(self, r):
        return self.zc + sqrt((self.R - self.t) ** 2 - r * r)

    @property
    def H(self):                                          # drawing dimension C: edge plane (lowest point) to the top at the hole edge
        return -self.zi

    def volume(self, hole="cylinder"):
        R, t, a = self.R, self.t, HOLE_R
        shell = lambda th0, th1: 2 * pi / 3 * (R ** 3 - (R - t) ** 3) * (cos(th0) - cos(th1))   # noqa: E731
        if hole == "cylinder":                            # hole wall parallel to the axis at r 46 (as the document's sketches)
            inside = 2 * pi / 3 * ((R ** 3 - (R * R - a * a) ** 1.5) - ((R - t) ** 3 - ((R - t) ** 2 - a * a) ** 1.5))
            return shell(0.0, self.th) - inside
        return shell(asin(a / R), self.th)                # hole wall square to the glass, r 46 on the outer surface


D0 = Dome()
num("dome.zc", ZC, "mm", "sphere centre; DOC -165.735")
num("dome.edge_slope_deg", degrees(D0.th), "deg", "DOC 54.8")
num("dome.outer_corner_r", D0.ro, "mm", "DOC 140.50")
num("dome.outer_corner_z", D0.zo, "mm", "DOC -66.52")
num("dome.inner_corner_r", D0.ri, "mm", "DOC 138.05")
num("dome.inner_corner_z", D0.zi, "mm", "DOC -68.25 (the lowest point)")
num("dome.H_edge_plane_to_hole_top", D0.H, "mm", "drawing C says 68.3; its own table says 68.2")
num("dome.slope_at_hole_deg", degrees(asin(HOLE_R / R_OUT)), "deg", "DOC 15.5")
num("dome.sagitta_outer_surface_over_outer_corners", R_OUT - R_OUT * cos(D0.th), "mm", "DOC calls this 'full cap height' 72.8")
num("dome.height_on_a_table_to_the_virtual_apex", (ZC + R_OUT) - D0.zi, "mm", "what a lid maker calls the height of the lid (3.0 mm)")
num("dome.apex_above_hole_plane", ZC + R_OUT, "mm")
v280 = Dome(od=280.0)
num("dome.square_edge_at_dia280_inner_corner_z", v280.zi, "mm", "DOC -67.56")
out("  heights above the edge plane (drawing table), outer / inner (3.0 mm):")
DRAW_TABLE = {46.0: (68.2, 65.1), 60.0: (63.7, 60.5), 70.0: (59.6, 56.3), 80.0: (54.8, 51.4), 100.0: (42.5, 38.8), 120.0: (25.7, 21.5),
              130.0: (15.1, 10.5), 138.0: (5.1, 0.0), 140.5: (1.7, None)}
tab_bad = []
for r, (do, di) in DRAW_TABLE.items():
    rr = D0.ri if r == 138.0 else r
    mo = D0.z_out(min(rr, D0.ro)) + D0.H
    mi = D0.z_in(rr) + D0.H if rr <= D0.ri + 1e-9 else None
    out("    r %6.2f   outer %7.3f (drawing %5.1f)   inner %s (drawing %s)" % (rr, mo, do, "%7.3f" % mi if mi is not None else "   -   ", di))
    if abs(mo - do) > 0.051 or (mi is not None and di is not None and abs(mi - di) > 0.051):
        tab_bad.append(r)
ok("drawing table equals the sphere within its 0.1 rounding", not tab_bad, str(tab_bad))
if abs(round(D0.H, 1) - 68.3) > 1e-9 or True:
    out("  note: C = %.3f; the table prints 68.2 (rounded down), the dimension says 68.3: the same number must appear in both" % D0.H)
out("  mass (density 2.50 g/cm3):")
for t in (3.0, 3.2, 4.0, 4.2):
    d = Dome(t=t)
    m_c, m_s = d.volume("cylinder") * 2.5e-3, d.volume("square") * 2.5e-3
    num("dome.mass_t%.1f" % t, m_c, "g", "hole wall parallel to the axis; %.1f g with the hole wall square to the glass" % m_s)
num("dome.hole_ratio_nominal", 92.0 / OD, "", "rule: 1/3 or less")
num("dome.hole_ratio_worst", 92.5 / 280.0, "", "largest hole in the smallest dome")
ok("hole / diameter <= 1/3 in the worst case", 92.5 / 280.0 <= 1 / 3)
out("  the hole wall of a pressed lid is square to the glass (the hole is cut in the flat blank, then the blank is bent):")
for t in (3.0, 3.2, 4.0, 4.2):
    dr = t * sin(asin(HOLE_R / R_OUT))
    num("dome.hole_radius_difference_top_to_bottom_t%.1f" % t, dr, "mm",
        "if dia 92.0 is taken at the TOP face, the smallest diameter is %.2f; collar of the nut is dia 90.0" % (92.0 - 2 * dr))
if 92.0 - 2 * 4.2 * sin(asin(HOLE_R / R_OUT)) < 90.0 + 0.4:
    flag('B', "glass drawing, hole B",
         "the drawing shows a hole wall parallel to the axis and does not say at which face dia 92.0 is measured. A real hole wall is tilted 15.5 deg: "
         "its diameter differs by %.2f mm (3.0) to %.2f mm (4.2) between the faces. Measured at the top face, the smallest diameter is %.2f (4.0 mm) / %.2f (4.2 mm): "
         "the nut's dia 90.0 collar touches or does not pass" % (2 * 3.0 * sin(asin(HOLE_R / R_OUT)), 2 * 4.2 * sin(asin(HOLE_R / R_OUT)),
                                                                  92.0 - 2 * 4.0 * sin(asin(HOLE_R / R_OUT)), 92.0 - 2 * 4.2 * sin(asin(HOLE_R / R_OUT))))


def dome_for_height(dH, t=T0, od=OD):
    """A sphere of another radius through the same hole circle whose drawing height C is off by dH."""
    target = Dome(t=t, od=od).H + dH
    lo, hi = od / 2 + t + 0.5, 400.0
    for _ in range(100):
        m = 0.5 * (lo + hi)
        if Dome(R=m, t=t, od=od).H > target:
            lo = m
        else:
            hi = m
    return Dome(R=0.5 * (lo + hi), t=t, od=od)


for dH in (2.0, -2.0):
    d = dome_for_height(dH)
    num("dome.sphere_radius_for_height_%+.0f" % dH, d.R, "mm", "edge slope %.2f deg, slope at the hole %.2f deg" % (degrees(d.th), degrees(asin(HOLE_R / d.R))))
# profile tolerance against height tolerance: how far is a +-2 mm dome from the R 172 sphere when both are laid on the same edge plane?
for dH in (2.0, -2.0):
    d = dome_for_height(dH)
    dev = [abs((d.z_out(r) + d.H) - (D0.z_out(r) + D0.H)) for r in np.linspace(46.0, 120.0, 75)]
    num("dome.profile_deviation_of_a_%+.0f_dome_edge_datum" % dH, max(dev), "mm", "largest, hole to r 120, both domes standing on the edge plane")
    # best fit: shift along the axis to minimise the largest deviation
    z0 = np.array([(d.z_out(r) + d.H) - (D0.z_out(r) + D0.H) for r in np.linspace(46.0, 120.0, 75)])
    num("dome.profile_deviation_of_a_%+.0f_dome_best_fit" % dH, float((z0.max() - z0.min()) / 2), "mm", "after sliding the template along the axis")

# =====================================================================================================================
# B. RIM STACK AND HUB / NUT STACK, nominal and at the ends of the glass tolerances (Part 1b)
# =====================================================================================================================
head("B. STACKS: seat plane, lid height, food room, thread, clearances (Part 1b)")
STACK = S1_T + LAND_T + S2_SQ                      # seat plane to the glass's lowest point
num("rim.stack_seat_plane_to_glass", STACK, "mm", "S1 2.0 + land 1.2 + S2 1.55")
ok("design glass sits on S2 where the stack says (-68.25)", abs(D0.zi - (SEAT_Z + STACK)) < 0.005, "glass %.3f, stack %.3f" % (D0.zi, SEAT_Z + STACK))
num("rim.z_roof", Z_ROOF, "mm", "underside of the top ring; DOC -61.32")
num("rim.roof_above_outer_corner", Z_ROOF - D0.zo, "mm", "3.0 mm nominal glass")
num("rim.wall_to_glass_outer_corner", WALL_R[0] - D0.ro, "mm", "DOC table 2.1 says 3.0; 4.1 geometry gives this")
num("rim.top_ring_overlap_on_glass_corner", D0.ro - TOP_R[0], "mm", "radial; what keeps the dome in the rim if the tube is not there")
num("rim.height_seat_plane_to_top_of_ring", Z_ROOF + TOP_T - SEAT_Z, "mm")
# screws
screw_under_ring = 10.0 - TOP_T
num("rim.M3x10_length_below_the_top_ring", screw_under_ring, "mm", "countersunk screws are measured overall, head included")
num("rim.full_thread_depth_in_boss", 8.0, "mm", "DOC 4.1; drill 9.0 deep, 0.7 of web left")
if screw_under_ring >= 8.0 - 1e-9:
    flag('M', "rim screws", "an M3 x 10 countersunk screw reaches %.1f mm below the 2.0 ring, the full thread is 8.0 deep (blind): no margin. Screw length tolerance "
         "+-0.29 (js15), countersink depth +-0.1 to 0.2: about half the screws bottom on the thread run-out before the ring sits on the wall" % screw_under_ring)
num("rim.boss_drill_floor", (Z_ROOF - 9.0) - (SEAT_Z + S1_T), "mm", "metal left under a 9.0 deep drill (flat-bottomed); a 118 deg point of dia 2.5 is 0.75 long")
# ISO 10642 M3 head: the 90 deg cone, if it ran to a sharp edge, would reach dia 6.72 at the head's top face; the real edge is dia 5.54 to
# 6.0 (R9 [web]).  The seat is on the cone, so a full head stands PROUD of a dia 6.4 countersink (an earlier draft of this check had it under
# flush: wrong).  A head at the low end of its height sits lower by about 0.3 (EST; the standard's flushness gauge: from memory, UNCONFIRMED).
proud_full = (6.72 - 6.4) / 2
num("rim.screw_head_full_size_stands_proud", proud_full, "mm", "in the dia 6.4 countersink (R9 has the same 0.16): the screw then reaches %.2f mm below the ring" % (screw_under_ring - proud_full))
num("rim.screw_head_low_size_sits_under_flush", 0.30 - proud_full, "mm", "EST: the screw then reaches %.2f mm" % (screw_under_ring - proud_full + 0.30))
num("rim.screw_reach_least", screw_under_ring - proud_full - 0.29, "mm", "full head, short screw (length 10 -0.29)")
num("rim.screw_reach_most", screw_under_ring - proud_full + 0.30 + 0.29, "mm", "low head, long screw: the full thread is 8.0 deep and blind")
num("rim.countersink_dia_for_a_flush_full_head", 6.72, "mm", "cone 1.86 deep in the 2.0 mm ring: 0.14 of plain hole left; dia 6.9 as R9 proposes leaves the head 0.09 under flush")


def lid_case(t=T0, od=OD, dH=0.0, s2=S2_SQ, label=""):
    """Glass of thickness t, diameter od, drawing height off by dH, on a seat gasket squeezed to s2.
    Everything is given in the frame of THIS glass (z 0 = its outer surface at the hole edge)."""
    d = dome_for_height(dH, t, od) if abs(dH) > 1e-9 else Dome(t=t, od=od)
    seat = d.zi - (S1_T + LAND_T + s2)
    nom = D0
    # the hub sits on the outside (G1), the nut on the inside (G2).  The nut's cone was cut for R 169: on another inner sphere
    # it seats where the two differ least; take the mean radius of the gasket, r 54
    nut_drop = nom.z_in(54.0) - d.z_in(54.0)              # how much lower the nut (and the cartridge, the basket, the magnets) sits
    nut_drop46 = nom.z_in(46.0) - d.z_in(46.0)
    hub_shift = d.z_out(50.0) - nom.z_out(50.0)           # the hub against the hole-edge datum (0 unless the sphere's radius differs)
    dish = BASKET['dish_z'] - nut_drop
    return dict(d=d, seat=seat, height=DRUM['head_top_target'] + hub_shift - seat, food=dish - seat, nut_drop=nut_drop, nut_drop46=nut_drop46,
                hub_shift=hub_shift, engage=(COLLAR_TOP_Z - nut_drop46) - (SLEEVE_Z_BOT + hub_shift),
                spoke_gap=(SLEEVE_Z_BOT + hub_shift) - (SPOKE['z'][1] - nut_drop46), ring_gap=(WELL_Z_BOT + hub_shift) - (BAY_Z[1] - nut_drop46),
                collar_gap=(D0.z_out(46.0) + G1_SQ + hub_shift) - (COLLAR_TOP_Z - nut_drop46),
                chimney_top=CHIM_Z[1] - nut_drop, guard_gap=DRUM['guard_z'] + hub_shift - (CHIM_Z[1] - nut_drop))


CASES = [("design: 3.0, dia 281.0, C nominal", {}), ("3.2 mm", dict(t=3.2)), ("4.0 mm", dict(t=4.0)), ("4.2 mm", dict(t=4.2)),
         ("C +2 mm", dict(dH=2.0)), ("C -2 mm", dict(dH=-2.0)), ("dia +1", dict(od=282.0)), ("dia -1", dict(od=280.0)),
         ("tallest: 4.2, C +2, dia +1", dict(t=4.2, dH=2.0, od=282.0)), ("lowest: 3.0, C -2, dia -1", dict(t=3.0, dH=-2.0, od=280.0)),
         ("4.0, C -2, dia -1", dict(t=4.0, dH=-2.0, od=280.0)), ("4.2, C -2, dia -1", dict(t=4.2, dH=-2.0, od=280.0))]
out("  %-30s %8s %8s %7s %8s %8s %8s %8s %8s %8s" % ("glass", "seat z", "height", "food", "nut dn", "thread", "collar", "spoke", "ring", "guard"))
TOL = {}
for name, kw in CASES:
    c = lid_case(**kw)
    TOL[name] = c
    out("  %-30s %8.2f %8.2f %7.2f %8.2f %8.2f %8.2f %8.2f %8.2f %8.2f" % (name, c['seat'], c['height'], c['food'], c['nut_drop'], c['engage'], c['collar_gap'],
                                                                           c['spoke_gap'], c['ring_gap'], c['guard_gap']))
out("  (seat z and height in the glass's own frame; height = head top at z 55.0 above the seat plane; 'thread' = collar top above the sleeve end;")
out("   collar = collar top to the hub flange; spoke = spoke top to the sleeve end; ring = bayonet ring to the well's end; guard = chimney top to the guard at z 9.5)")
c0 = TOL[CASES[0][0]]
ok("design case: seat -73.00, height 128.0, food room 30.0", abs(c0['seat'] + 73.0) < 0.005 and abs(c0['height'] - 128.0) < 0.005 and abs(c0['food'] - 30.0) < 0.005)
N['tol.table'] = {k: (round(v['seat'], 2), round(v['height'], 2), round(v['food'], 2)) for k, v in TOL.items()}
tall = TOL["tallest: 4.2, C +2, dia +1"]
low = TOL["lowest: 3.0, C -2, dia -1"]
OURS = dict(S1=0.3, RTV=0.1, land=0.05, S2=0.15, G1=0.15)           # the document's own +- values (7.4)
ours_h = OURS['S1'] + OURS['RTV'] + OURS['land'] + OURS['S2'] + OURS['G1']
num("height.tallest_glass", tall['height'], "mm", "DOC 131.4")
num("height.tallest_glass_and_our_tolerances", tall['height'] + ours_h, "mm", "DOC 132.1 (it leaves the RTV film and the land out: +0.70; with them +%.2f)" % ours_h)
num("height.head_top_z_that_stays_under_133_with_any_glass", 133.0 - (tall['height'] + ours_h) + 55.0, "mm", "DOC 55.9")
num("food.lowest_glass", low['food'], "mm", "DOC 27.3")
num("food.lowest_glass_thick", TOL["4.2, C -2, dia -1"]['food'], "mm", "a low AND thick dome: not in the document's table")
# float glass thickness tolerance and gasket tolerances on the nut-to-hub clearances
T_TOL = 0.2            # EN 572 float glass 3 to 6 mm: +-0.2 (EST from memory, UNCONFIRMED for the factory's sheet)
thin = lid_case(t=T0 - T_TOL)
g1_min, g2_min = (G1_T - 0.15) - 0.25, (G2_T - 0.08) - 0.10        # thin sheet, squeezed harder than the nominal 0.1 / 0.05
gap_spoke_worst = thin['spoke_gap'] - (G1_SQ - g1_min) - (G2_SQ - g2_min)
gap_ring_worst = thin['ring_gap'] - (G1_SQ - g1_min) - (G2_SQ - g2_min)
num("nut.spoke_to_sleeve_end_nominal_3.0", c0['spoke_gap'], "mm", "DOC 0.5")
gap_thin = thin['spoke_gap'] - (G1_SQ - (G1_T - 0.15)) - (G2_SQ - (G2_T - 0.08))
num("nut.spoke_to_sleeve_end_thin_glass_thin_sheets", gap_thin, "mm", "glass 2.8, G1 1.45 and G2 0.72 hardly squeezed (hand-tight)")
num("nut.the_same_less_general_tolerances", gap_thin - 0.4, "mm", "the spoke top and the sleeve end are untoleranced: ISO 2768-m gives +-0.2 on each")
num("nut.spoke_to_sleeve_end_thin_glass_thin_gaskets", gap_spoke_worst, "mm", "glass 2.8, G1 1.45 squeezed to 1.20, G2 0.72 squeezed to 0.62 (nut pulled hard)")
num("nut.ring_to_well_end_thin_glass_thin_gaskets", gap_ring_worst, "mm")
if gap_spoke_worst < 0.3:
    flag('M', "nut spokes and bayonet ring under the hub",
         "0.5 mm of axial room at 3.0 mm glass is all there is for the glass's own thickness tolerance (3.0 +-0.2) and the gaskets' tolerance and squeeze: "
         "worst case %.2f mm: the nut lands on the hub before it clamps the glass" % gap_spoke_worst)
num("nut.collar_to_flange_worst", thin['collar_gap'] - (G1_SQ - g1_min) - (G2_SQ - g2_min), "mm", "never closes")
num("thread.engaged_3.0", c0['engage'], "mm", "= %.2f turns; DOC 6.4 mm, 4.3 turns" % (c0['engage'] / THREAD_P))
e42 = TOL["4.2 mm"]['engage']
num("thread.engaged_4.2", e42, "mm", "= %.2f turns; DOC 5.15 mm, 3.4 turns" % (e42 / THREAD_P))
e_worst = lid_case(t=4.2 + T_TOL)['engage'] - 0.15 - 0.08
num("thread.engaged_worst", e_worst, "mm", "glass 4.4, thick G1 and G2; less 1 pitch of chamfers: %.2f mm = %.1f full turns" % (e_worst - THREAD_P, (e_worst - THREAD_P) / THREAD_P))
num("guard.chimney_top_to_guard_3.0", c0['guard_gap'], "mm", "DOC 1.25")
num("guard.chimney_top_to_guard_4.2", TOL["4.2 mm"]['guard_gap'], "mm", "DOC 2.6")
num("guard.chimney_top_to_guard_thin_glass", thin['guard_gap'] - (G1_SQ - g1_min) - (G2_SQ - g2_min), "mm", "glass 2.8 with thin gaskets")
# hole 1 mm off centre: the hub's axis is the sphere's normal at the hole centre
tilt = asin(1.0 / R_OUT)
num("hole_off_centre.hub_tilt_deg", degrees(tilt), "deg", "DOC 0.33")
num("hole_off_centre.head_top_sideways", tilt * (55.0 - ZC) - 1.0, "mm", "head top at z 55 against the rim's axis (the hub itself is 1.0 off); DOC 0.7 lean")
num("hole_off_centre.dish_edge_up_down", tilt * 41.0, "mm", "at the dish edge r 41: +- this; DOC -0.2 on one side")
num("hole_off_centre.at_r74", tilt * 74.0, "mm", "DOC +-0.4")
# edge not flat by +-0.5: the glass stands on its high spots; the 14 N of the lid cannot flatten it (section Q3)
out("  edge not flat +-0.5: the dome stands on its lowest points; elsewhere there is up to 1.0 mm between the corner and S2 (S2 cannot fill it: see C and Q4)")

# =====================================================================================================================
# C. THE EDGE TUBE IN ITS GLAND: the real cross-section (Part 1c)
# =====================================================================================================================
head("C. THE EDGE TUBE IN ITS GLAND (Part 1c)")
TUBE_RUBBER = pi / 4 * (TUBE_OD ** 2 - TUBE_ID ** 2)
TUBE_ENV = pi / 4 * TUBE_OD ** 2
num("tube.rubber_area", TUBE_RUBBER, "mm2", "6 x 4 tube: what must find room")
num("tube.envelope_area", TUBE_ENV, "mm2", "the round tube with its bore")
num("tube.flat_thickness", TUBE_OD - TUBE_ID, "mm", "two walls: a gap wider than this lets the flattened tube through")


def shoelace(p):
    p = np.array(p)
    return 0.5 * abs(float(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])))


def gland_geo(t=T0, od=OD, dH=0.0, dz=0.0, s2=S2_SQ, d_wall=0.0, d_glass=0.0, d_bore=0.0):
    """Section of the gland in the RIM's frame (land top at z -69.8).  dz: the glass edge locally higher (+) than its seat;
    d_wall: the aluminium wall and top ring moved outward by heat; d_glass: the glass edge grown outward by heat."""
    d = dome_for_height(dH, t, od) if abs(dH) > 1e-9 else Dome(t=t, od=od)
    th = d.th
    u = np.array([-cos(th), sin(th)])
    n = np.array([sin(th), cos(th)])
    ci = np.array([d.ri + d_glass, Z_LAND + s2 + dz])
    co = ci + t * n
    wall, ri = WALL_R[0] + d_wall, TOP_R[0] + d_wall + d_bore          # d_bore: the top ring's inner radius changed (proposal: -0.6)
    k = tan(th)
    r_at_roof = co[0] - (Z_ROOF - co[1]) / k
    a = wall - r_at_roof
    d_in = a * (1 + k - sqrt(1 + k * k))
    E = np.array([ri, Z_ROOF])
    gap_up = float((E - co) @ n)                                   # top ring's inner lower edge to the glass, normal
    F = E - gap_up * n                                             # its foot on the glass
    upper = [(wall, Z_ROOF), tuple(E), tuple(F), tuple(co), (wall, co[1])]
    lower = [(wall, co[1]), tuple(co), tuple(ci), (S2_R[1], ci[1]), (S2_R[1], Z_LAND), (wall, Z_LAND)]
    return dict(d=d, th=degrees(th), co=co, ci=ci, wall=wall, ri=ri, a=a, incircle=d_in, squeeze=1 - d_in / TUBE_OD, gap_up=gap_up, gap_low=wall - co[0],
                corner_below_roof=Z_ROOF - co[1], area_upper=shoelace(upper), area_lower=shoelace(lower), overlap=co[0] - ri,
                tube_stands=None)


GLAND_CASES = [("nominal", {}), ("dia +1", dict(od=282.0)), ("dia -1", dict(od=280.0)), ("3.2 mm", dict(t=3.2)), ("4.0 mm", dict(t=4.0)),
               ("4.2 mm", dict(t=4.2)), ("edge +0.5", dict(dz=0.5)), ("edge -0.5", dict(dz=-0.5)),
               ("tightest: dia +1, 4.2, edge +0.5", dict(od=282.0, t=4.2, dz=0.5)), ("loosest: dia -1, 3.0, edge -0.5", dict(od=280.0, t=3.0, dz=-0.5)),
               ("thin 2.8: dia -1, edge -0.5", dict(od=280.0, t=2.8, dz=-0.5)),
               ("C +2 (rounder)", dict(dH=2.0)), ("C -2 (flatter)", dict(dH=-2.0)),
               ("S2 3.2 on the lowest dome", dict(dH=-2.0, od=280.0, s2=3.15)), ("S2 3.2, nominal dome", dict(s2=3.15)),
               ("hot, gas medium: ring 200 C, glass 150 C", dict(d_wall=D0.ro * A_AL * 180, d_glass=D0.ro * A_GLASS * 130)),
               ("hot upper bound, loosest glass: ring 245, glass 150", dict(od=280.0, t=3.0, dz=-0.5, d_wall=D0.ro * A_AL * 225, d_glass=D0.ro * A_GLASS * 130)),
               ("bore 278.0: nominal", dict(d_bore=-0.6)), ("bore 278.0: tightest", dict(od=282.0, t=4.2, dz=0.5, d_bore=-0.6)),
               ("bore 278.0: loosest", dict(od=280.0, t=3.0, dz=-0.5, d_bore=-0.6))]
out("  %-48s %7s %8s %8s %7s %7s %8s %8s %8s" % ("glass", "slope", "incircle", "'squeeze'", "gap up", "gap low", "area up", "area low", "overlap"))
GG = {}
for name, kw in GLAND_CASES:
    g = gland_geo(**kw)
    GG[name] = g
    out("  %-48s %7.2f %8.2f %7.1f %% %7.2f %7.2f %8.1f %8.1f %8.2f" % (name, g['th'], g['incircle'], 100 * g['squeeze'], g['gap_up'], g['gap_low'],
                                                                      g['area_upper'], g['area_lower'], g['overlap']))
out("  incircle: the circle that fits between wall, top ring and glass if the top ring reached the glass (it does not);")
out("  gap up: between the top ring's inner lower edge and the glass, square to the glass; gap low: between the glass's outer corner and the wall;")
out("  area up: gland above the outer corner; area low: the cavity below it down to the seat gasket and the land; overlap: glass corner under the top ring, radial")
g0 = GG["nominal"]
num("gland.incircle_nominal", g0['incircle'], "mm", "DOC 4.28 ('29 % squeeze')")
num("gland.squeeze_min", 100 * min(g['squeeze'] for n_, g in GG.items() if not n_.startswith(("S2", "hot", "C ", "bore", "thin"))), "%", "DOC 19")
num("gland.squeeze_max", 100 * max(g['squeeze'] for n_, g in GG.items() if not n_.startswith(("S2", "hot", "C ", "bore", "thin"))), "%", "DOC 44")
num("gland.gap_up_nominal", g0['gap_up'], "mm", "DOC 'top ring to glass 2.3'; wider than the flat tube (2.0)")
num("gland.gap_low_nominal", g0['gap_low'], "mm", "wider than the flat tube (2.0)")
ok("the gland is closed against a flattened 6 x 4 tube (both gaps under 2.0 mm) at nominal", g0['gap_up'] < 2.0 and g0['gap_low'] < 2.0,
   "up %.2f, low %.2f" % (g0['gap_up'], g0['gap_low']))
flag('M', "rim gland", "the gland is not a closed triangle: the top ring ends %.2f mm (square to the glass) short of the glass and the glass's corner is %.2f mm from the wall. "
     "Both gaps are wider than the flattened tube (2.0 mm), so a percentage of the diameter does not describe it; see the computed sections" % (g0['gap_up'], g0['gap_low']))

# ---- the rubber-section model (P1_r2_lid_check_A_fe.py); results cached in P1_r2_lid_check_A_fe.json
FE = {}
if os.path.exists(FE_FILE):
    FE = json.load(open(FE_FILE))


def fe_save():
    tmp = FE_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(FE, f)
    os.replace(tmp, FE_FILE)


FE_GLAND = [(n_, f) for n_ in ("nominal",) for f in (0.0, 0.1, 0.2, 0.3, 0.6, 1.0)] + \
           [(n_, f) for n_, _ in GLAND_CASES[1:] for f in ((0.0, 0.1, 0.2, 0.3, 0.6) if n_ == "bore 278.0: nominal" else
                                                             (0.0, 0.2, 0.6) if n_.startswith("bore") else (0.0, 0.6))]
# the same cases on a finer mesh (4 x 96 elements instead of 3 x 72): the results the proposed cure rests on
FE_FINE = [("nominal", 0.0), ("nominal", 0.6), ("bore 278.0: tightest", 0.0)]


def tube_wall(r, bore=4.0, od=6.0):
    """thinnest place of the tube's wall in a computed section (from its outline and its bore), mm.
    The model has no contact of the bore with itself and its elements collapse where the tube is nipped between two hard edges:
    a wall under 0.8 of its thickness marks a result that is NOT VALID (the real force is higher)."""
    o, b = np.array(r['outline']), np.array(r['bore'])
    a, c = b, np.roll(b, -1, axis=0)
    ab = c - a
    den = (ab ** 2).sum(1)
    best = 1e9
    for pnt in o:
        t = np.clip(((pnt - a) * ab).sum(1) / den, 0.0, 1.0)
        dd = np.sqrt((((a + t[:, None] * ab) - pnt) ** 2).sum(1)).min()
        best = min(best, dd)
    return best


def fe_valid(r, wall=1.0):
    return tube_wall(r) >= 0.8 * wall
if "--fe" in sys.argv:
    import time
    import P1_r2_lid_check_A_fe as fem
    for name, fr in FE_GLAND:
        key = "gland|%s|%.1f" % (name, fr)
        if key in FE:
            continue
        g = GG[name]
        t0 = time.time()
        r = fem.gland_case(tuple(g['co']), g['th'], g['d'].t, g['wall'], Z_ROOF, g['ri'], fric=fr, s2_outer_r=S2_R[1],
                           land_drop=float(g['ci'][1] - Z_LAND), curve=(name == "nominal"))
        r['seconds'] = time.time() - t0
        FE[key] = r
        fe_save()
        print("   fe: %-60s %.0f s  roof %.3f  glass down %.3f  balance %.1e" % (key, r['seconds'], r['f_roof_up'], r['f_glass_down'], r['balance']), flush=True)
    for name, fr in FE_FINE:
        key = "glandfine|%s|%.1f" % (name, fr)
        if key in FE:
            continue
        g = GG[name]
        t0 = time.time()
        r = fem.gland_case(tuple(g['co']), g['th'], g['d'].t, g['wall'], Z_ROOF, g['ri'], fric=fr, s2_outer_r=S2_R[1],
                           land_drop=float(g['ci'][1] - Z_LAND), nr=4, nt=96)
        r['seconds'] = time.time() - t0
        FE[key] = r
        fe_save()
        print("   fe: %-60s %.0f s  roof %.3f  glass down %.3f  balance %.1e" % (key, r['seconds'], r['f_roof_up'], r['f_glass_down'], r['balance']), flush=True)
    # an alternative that was tried: the same gland with a thicker-walled tube, 6 x 3 (two walls = 3.0 mm, wider than the gaps)
    for name, fr in [(n_, f) for n_ in ("nominal", "tightest: dia +1, 4.2, edge +0.5", "loosest: dia -1, 3.0, edge -0.5") for f in (0.0, 0.6)]:
        key = "gland6x3|%s|%.1f" % (name, fr)
        if key in FE:
            continue
        g = GG[name]
        t0 = time.time()
        r = fem.gland_case(tuple(g['co']), g['th'], g['d'].t, g['wall'], Z_ROOF, g['ri'], bore=3.0, fric=fr, s2_outer_r=S2_R[1], land_drop=float(g['ci'][1] - Z_LAND), nr=4)
        r['seconds'] = time.time() - t0
        FE[key] = r
        fe_save()
        print("   fe: %-60s %.0f s  roof %.3f  glass down %.3f  balance %.1e" % (key, r['seconds'], r['f_roof_up'], r['f_glass_down'], r['balance']), flush=True)
    for (od_, bore_, sqs, pocket) in ((3.0, 2.0, (0.2, 0.4, 0.7, 1.0, 1.3, 1.6, 1.8), None), (3.0, 2.0, (0.2, 0.4, 0.7, 1.0, 1.3, 1.6, 1.8), (3.6, 0.8)),
                                      (6.0, 4.0, (0.6, 1.2, 1.8, 2.4, 3.0, 3.6), None)):
        for fr in (0.0, 0.6):
            key = "plates|%gx%g|%s|%.1f" % (od_, bore_, "pocket" if pocket else "flat", fr)
            if key in FE:
                continue
            FE[key] = fem.tube_between_plates(od_, bore_, sqs, fric=fr, pocket=pocket)
            fe_save()
            print("   fe: %s done" % key, flush=True)
    for dd in (2.0,):
        key = "cord|%g" % dd
        if key not in FE:
            FE[key] = fem.cord_between_plates(dd, (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8))
            fe_save()
            print("   fe: %s done" % key, flush=True)

MU_SIL = {"50 Shore A": 0.82, "60 Shore A": 1.20, "70 Shore A": 1.84}       # shear modulus, MPa: Gent's relation E(S) / 3  (EST, +-15 %)
out()
out("  Silicone: shear modulus by hardness (Gent's relation; EST +-15 %%): %s MPa.  The document specifies 60 to 70 Shore A." % MU_SIL)
if not any(k.startswith("gland|") for k in FE):
    out("  (rubber-section results not computed yet: run with --fe)")
else:
    out("  Computed cross-sections (forces per mm of circumference at mu = 1 MPa; multiply by the shear modulus):")
    out("  %-48s %5s %7s %7s %7s %7s %7s %7s %-13s %6s %6s %-5s %5s" % ("glass", "frict", "ring up", "gl.norm", "gl.in", "gl.down", "wall", "gasket", "on glass at", "bulge", "low", "edge?", "t min"))
    NIPPED = []
    for name, fr in FE_GLAND:
        key = "gland|%s|%.1f" % (name, fr)
        if key not in FE:
            continue
        r = FE[key]
        a, b = r['glass_face_contact_from_corner']
        tw = tube_wall(r)
        if tw < 0.8:
            NIPPED.append(key)
        out("  %-48s %5.1f %7.3f %7.3f %7.3f %7.3f %7.3f %7.3f %5.1f..%-5.1f %6.2f %6.2f %-5s %5.2f%s" % (
            name, fr, r['f_roof_up'], r['f_glass_normal'], r['f_glass_inward'], r['f_glass_down'], r['f_wall_out'], r['f_gasket_down'], a, b,
            r['up_bulge_above_roof'], r['lowest_point_above_gasket'], "yes" if r['glass_edge_face_touched'] else "no", tw,
            "  NIPPED: not valid" if tw < 0.8 else ("  (forces out of balance by %.0f %%: not used)" % (100 * r['balance'] / max(r['f_roof_up'], 1e-9)) if fr >= 1.0 else "")))
    out("  on glass at: where the tube bears on the glass's outer face, mm up from the sharp outer corner (the arris takes the first 0.7);")
    out("  bulge: how far the tube stands above the top ring's underside inside its inner edge (+ = it has come up through the gap);")
    out("  low: lowest point of the tube above the seat gasket (0 = lying on it); edge?: the tube touches the ground edge face or the arris;")
    out("  t min: the thinnest place of the tube's 1.0 mm wall.  Under 0.8 the tube is NIPPED between the ring's inner edge and the glass: the model")
    out("         has no contact of the bore with itself and its elements collapse there, so the forces of that line are too low and are not used.")
    if any(k.startswith("gland6x3|") for k in FE):
        out("  The same gland with a 6 x 3 tube (wall 1.5; two walls = 3.0 mm, wider than both gaps):")
        for k in FE:
            if k.startswith("gland6x3|"):
                r = FE[k]
                a, b = r['glass_face_contact_from_corner']
                tw = tube_wall(r)
                out("  %-48s %5s %7.3f %7.3f %7.3f %7.3f %7.3f %7.3f %5.1f..%-5.1f %6.2f %6.2f %-5s %5.2f%s" % (
                    k.split("|")[1], k.split("|")[2], r['f_roof_up'], r['f_glass_normal'], r['f_glass_inward'], r['f_glass_down'], r['f_wall_out'], r['f_gasket_down'], a, b,
                    r['up_bulge_above_roof'], r['lowest_point_above_gasket'], "yes" if r['glass_edge_face_touched'] else "no", tw,
                    "  NIPPED: not valid" if tw < 0.8 * 1.5 else ""))
    r0, r6 = FE.get("gland|nominal|0.0"), FE.get("gland|nominal|0.6")
    if r0 and r6:
        L_ROOF, L_GLASS = 2 * pi * 141.0, 2 * pi * 139.5
        for lab, mu in MU_SIL.items():
            out("  %s, nominal glass: top ring %.2f to %.2f N/mm = %.0f to %.0f N in all (%.0f to %.0f N per screw with the lever of 2.6, section I); glass held down with %.0f to %.0f N, "
                "pushed inward %.2f to %.2f N/mm" % (lab, mu * r0['f_roof_up'], mu * r6['f_roof_up'], mu * r0['f_roof_up'] * L_ROOF, mu * r6['f_roof_up'] * L_ROOF,
                                                    2.6 * mu * r0['f_roof_up'] * L_ROOF / 12, 2.6 * mu * r6['f_roof_up'] * L_ROOF / 12,
                                                    mu * min(r0['f_glass_down'], r6['f_glass_down']) * L_GLASS, mu * max(r0['f_glass_down'], r6['f_glass_down']) * L_GLASS,
                                                    mu * min(r0['f_glass_inward'], r6['f_glass_inward']), mu * max(r0['f_glass_inward'], r6['f_glass_inward'])))
        allk = [k for k in FE if k.startswith("gland|") and not k.endswith("|1.0") and not k.split("|")[1].startswith(("bore", "S2")) and k not in NIPPED]
        roofs = [FE[k]['f_roof_up'] for k in allk]
        downs = [FE[k]['f_glass_down'] for k in allk]
        out("  NIPPED (no valid force; the ring's inner edge pinches the tube against the glass): " + "; ".join("%s at friction %s" % tuple(k.split("|")[1:]) for k in NIPPED))
        out("  over every glass tolerance and friction 0 to 0.6, valid lines only (6 x 4 tube, bore as drawn): ring lifted with %.3f to %.3f, glass pushed down with %.3f to %.3f N/mm per MPa" % (
            min(roofs), max(roofs), min(downs), max(downs)))
        out("    = at 60 Shore A: ring %.2f to %.2f N/mm (%.0f to %.0f N in all), glass held down with %.0f to %.0f N; at 70 Shore A: ring %.2f to %.2f N/mm, glass %.0f to %.0f N" % (
            1.2 * min(roofs), 1.2 * max(roofs), 1.2 * min(roofs) * L_ROOF, 1.2 * max(roofs) * L_ROOF, 1.2 * min(downs) * L_GLASS, 1.2 * max(downs) * L_GLASS,
            1.84 * min(roofs), 1.84 * max(roofs), 1.84 * min(downs) * L_GLASS, 1.84 * max(downs) * L_GLASS))
        N['tube.roof_min_mu1'], N['tube.roof_max_mu1'], N['tube.down_min_mu1'], N['tube.down_max_mu1'] = min(roofs), max(roofs), min(downs), max(downs)
        N['tube.roof_force_per_mm_mu1_slip'] = r0['f_roof_up']
        N['tube.roof_force_per_mm_mu1_fric06'] = r6['f_roof_up']
        N['tube.glass_down_per_mm_mu1_slip'] = r0['f_glass_down']
        if r0.get('curve'):
            pk = max(abs(c[1]) for c in r0['curve'])
            out("  closing curve, no friction (lift of the ring above its seat, force up on the ring at mu = 1): " +
                ", ".join("%.1f: %.3f" % (c[0], abs(c[1])) for c in r0['curve'][::3]) + "; peak %.3f" % pk)
        if r6.get('curve'):
            pk = max(abs(c[1]) for c in r6['curve'])
            out("  closing curve, friction 0.6: " + ", ".join("%.1f: %.3f" % (c[0], abs(c[1])) for c in r6['curve'][::3]) + "; peak %.3f" % pk)

# ---------------------------------------------------------------------------------------------------------------------
# C2. Why a flat top ring cannot give the tube one place, and a top ring that can (the cure proposed for finding A-04)
# ---------------------------------------------------------------------------------------------------------------------
out()
out("  C2. WHY A FLAT TOP RING CANNOT GIVE THE TUBE ONE PLACE")


def free_tube(g, od=TUBE_OD):
    """The round tube lying in the V between the wall and the glass: its centre, the height of its crown, its contact on the glass."""
    th = radians(g['th'])
    u = np.array([-cos(th), sin(th)])
    n = np.array([sin(th), cos(th)])
    co = np.array(g['co'])
    apex = co + (co[0] - g['wall']) / cos(th) * u
    bis = np.array([0.0, 1.0]) + u
    bis /= np.hypot(*bis)
    c = apex + (od / 2) / sin((pi / 2 - th) / 2) * bis
    return c, c[1] + od / 2, c - (od / 2) * n


g0 = GG["nominal"]
th0 = radians(g0['th'])
U0, N0 = np.array([-cos(th0), sin(th0)]), np.array([sin(th0), cos(th0)])
out("  %-40s %9s %9s %12s %14s %13s" % ("glass", "moved*", "crown z", "ring comes", "tube touches", "of the tube's"))
out("  %-40s %9s %9s %12s %14s %13s" % ("", "", "", "down into it", "the glass at r", "6 mm, covered"))
for nme in ("loosest: dia -1, 3.0, edge -0.5", "thin 2.8: dia -1, edge -0.5", "nominal", "tightest: dia +1, 4.2, edge +0.5"):
    g = GG[nme]
    c, crown, foot = free_tube(g)
    dn = float((np.array(g['co']) - np.array(g0['co'])) @ N0)
    N["freetube.crown_z_" + nme.split(":")[0]] = crown
    out("  %-40s %+9.2f %9.2f %12.2f %14.2f %12.0f %%" % (nme, dn, crown, crown - Z_ROOF, foot[0], 100 * (g['wall'] - g['ri']) / TUBE_OD))
out("  * how far the glass's outer surface stands out from its nominal place, square to the glass (+ = towards the ring)")
dn_t = float((np.array(GG["tightest: dia +1, 4.2, edge +0.5"]['co']) - np.array(g0['co'])) @ N0)
dn_l = float((np.array(GG["thin 2.8: dia -1, edge -0.5"]['co']) - np.array(g0['co'])) @ N0)
num("gland.glass_tolerance_square_to_the_glass", dn_t - dn_l, "mm", "%+.2f / %+.2f: diameter +-1, thickness 2.8 to 4.2 (it stands on its inner corner), edge +-0.5" % (dn_t, dn_l))
num("gland.same_tolerance_as_height_of_the_tube_crown", N["freetube.crown_z_tightest"] - N["freetube.crown_z_thin 2.8"], "mm",
    "the V between the wall and the glass multiplies it by 1 / cos(slope) = %.2f; a 6 x 4 tube has about 3.0 mm of squeeze before its bore is shut" % (1 / cos(th0)))
out("  The ring's inner edge (r %.1f) lands on the crown: the tube's contact on the glass (r %.2f) and its inner third are NOT under the ring." % (TOP_R[0], free_tube(g0)[2][0]))
out("  The V's push-back on a squeezed tube points along its bisector, %.1f deg from the vertical towards the opening between ring and glass." % ((90 - g0['th']) / 2))
out("  To cover the whole tube the bore would have to be r %.1f or less, where the tightest glass already is at r %.2f at the ring's height." % (
    free_tube(g0)[2][0], GG["tightest: dia +1, 4.2, edge +0.5"]['co'][0] - (Z_ROOF - GG["tightest: dia +1, 4.2, edge +0.5"]['co'][1]) / tan(radians(GG["tightest: dia +1, 4.2, edge +0.5"]['th']))))
if "gland|bore 278.0: nominal|0.2" in FE:
    out("  Friction decides where the tube of the FLAT ring ends (nominal glass; bulge above the ring's underside, ring load per MPa):")
    for lab, pre in (("bore 279.2 as drawn", "gland|nominal|"), ("bore 278.0 (brief 10.9)", "gland|bore 278.0: nominal|")):
        row = []
        for fr in (0.0, 0.1, 0.2, 0.3, 0.6):
            r = FE.get(pre + "%.1f" % fr)
            if r:
                st = "down on the gasket" if r['lowest_point_above_gasket'] < 0.05 else ("caught under the ring" if r['up_bulge_above_roof'] < 0.8 else "up through the gap")
                row.append("%.1f: %s, %+.2f, %.3f" % (fr, st, r['up_bulge_above_roof'], r['f_roof_up']))
        out("    %-24s %s" % (lab, "; ".join(row)))
    rt = FE.get("gland|bore 278.0: tightest|0.0")
    if rt:
        out("    bore 278.0, tightest glass: slippery = jammed between the ring and the seat gasket, ring load %.3f per MPa = %.2f N/mm, %.0f N in all at 70 Shore A "
            "(glass held down with only %.0f N); any friction = NIPPED under the ring's inner edge" % (rt['f_roof_up'], 1.84 * rt['f_roof_up'], 1.84 * rt['f_roof_up'] * 2 * pi * 141.0,
                                                                                                       1.84 * rt['f_glass_down'] * 2 * pi * 139.5))
if "glandfine|nominal|0.0" in FE:
    for fr in ("0.0", "0.6"):
        a_, b_ = FE["gland|nominal|" + fr], FE.get("glandfine|nominal|" + fr)
        if b_:
            out("  mesh check, nominal, friction %s: ring load %.3f with 3 x 72 elements, %.3f with 4 x 96 (%+.1f %%); glass down %.3f / %.3f" % (
                fr, a_['f_roof_up'], b_['f_roof_up'], 100 * (b_['f_roof_up'] / a_['f_roof_up'] - 1), a_['f_glass_down'], b_['f_glass_down']))
    b_ = FE.get("glandfine|bore 278.0: tightest|0.0")
    if b_:
        a_ = FE["gland|bore 278.0: tightest|0.0"]
        out("  mesh check, bore 278.0, tightest, slippery: ring load %.3f with 3 x 72 elements, %.3f with 4 x 96 (%+.1f %%)" % (a_['f_roof_up'], b_['f_roof_up'], 100 * (b_['f_roof_up'] / a_['f_roof_up'] - 1)))

# ---- the cure: a top ring whose underside is a cone nearly parallel to the glass (the squeeze then acts square to the glass)
H_CONE = 4.2          # the cone face stands this far from the NOMINAL glass, square to it, at the point S_M
S_M = 4.3             # mm up the glass from its sharp outer corner (where the tube's middle lies)
FACE_DEG = 52.5       # slope of the cone face from the horizontal: 2.3 deg flatter than the nominal glass (54.77), so that the
#                       gap always narrows towards the bore edge (the flattest accepted dome has 53.1): a slippery tube is pushed to the wall
BORE_CONE = 138.1     # the cone face ends at this radius: long enough that the lip stands clear of the widest (most squeezed) tube
LIP, LIP_LEN = 1.0, 1.0   # a nose at the bore edge, this far proud of the face and this long: the positive stop
T_COLLAR = 1.2        # wall of the collar, square to the face (its loads are a few N per mm; 0.8 is JLCCNC's guide value for metal)
fa = radians(FACE_DEG)
UF, NF = np.array([-cos(fa), sin(fa)]), np.array([sin(fa), cos(fa)])
PM = np.array(g0['co']) + S_M * U0 + H_CONE * N0
CO_FACE = PM - H_CONE * NF


def face_z(r):
    return float(PM[1] + (PM[0] - r) * tan(fa))


def face_r(z):
    return float(PM[0] - (z - PM[1]) / tan(fa))


out()
out("  A TOP RING THAT GIVES THE TUBE ONE PLACE: underside a cone %.1f deg from the horizontal, %.1f mm from the glass as it sits (proposal)" % (FACE_DEG, H_CONE))
B_EDGE = np.array([BORE_CONE, face_z(BORE_CONE)])
B2 = B_EDGE - LIP_LEN * UF
TIP_A, TIP_B = B2 - LIP * NF + 0.3 * LIP * UF, B_EDGE - LIP * NF
# The glass as it really sits.  The stack of the document (and every section above) lets the glass stand on a SHARP inner corner on an
# unyielding gasket.  The drawing asks for an arris of 0.5 to 1.0 on that corner: the lowest point is then the end of the arris on the edge face.
for a_ in (0.5, 0.75, 1.0):
    num("seat.glass_lower_with_inner_arris_%.2f" % a_, a_ * cos(th0), "mm", "= %.2f further from the top ring, square to the glass" % (a_ * cos(th0) ** 2))
for t_ in (3.0, 4.0):
    num("seat.glass_lower_with_pencil_edge_t%.1f" % t_, (t_ / 2) * (sin(th0) + cos(th0) - 1), "mm", "fully rounded edge of radius t / 2: = %.2f further from the ring, square to the glass" % (
        (t_ / 2) * (sin(th0) + cos(th0) - 1) * cos(th0)))
SEAT_BIAS = 0.30      # EST (0.2 to 0.5): how much further from the ring, square to the glass, the real glass lies than the sharp-corner theory
H_DRAW = H_CONE - SEAT_BIAS
num("collar.face_to_theoretical_glass_on_the_drawing", H_DRAW, "mm", "= %.1f to the glass as it sits, less %.2f (EST) for the arrised edge and the give of the gasket; "
    "to be fixed from the factory's edge sketch" % (H_CONE, SEAT_BIAS))
PMD = PM - SEAT_BIAS * N0


def face_zd(r):
    return float(PMD[1] + (PMD[0] - r) * tan(fa))


def face_rd(z):
    return float(PMD[0] - (z - PMD[1]) / tan(fa))


R_NOSE = WALL_R[0] - 0.10                      # pilot nose in the wall's bore, 0.1 per side
BD = np.array([BORE_CONE, face_zd(BORE_CONE)])
B2D = BD - LIP_LEN * UF
TIPD_A, TIPD_B = B2D - LIP * NF + 0.3 * LIP * UF, BD - LIP * NF
Z_TOPFLAT = BD[1] + 1.5
r_tf = face_rd(Z_TOPFLAT - T_COLLAR / cos(fa))
r_fl = face_rd(Z_ROOF + TOP_T - T_COLLAR / cos(fa))
COLLAR = [(TOP_R[1], Z_ROOF), (R_NOSE, Z_ROOF), (R_NOSE, face_zd(R_NOSE - 0.4)), (R_NOSE - 0.4, face_zd(R_NOSE - 0.4)), tuple(B2D), tuple(TIPD_A), tuple(TIPD_B),
          (BORE_CONE, Z_TOPFLAT), (r_tf, Z_TOPFLAT), (r_fl, Z_ROOF + TOP_T), (TOP_R[1], Z_ROOF + TOP_T)]
out("  section of the collar ring for the drawing, (r, z) in the lid frame: " + "; ".join("(%.2f, %.2f)" % pt for pt in COLLAR))
out("  the same from the part's own datums, (r, height above the flange's underside): " + "; ".join("(%.2f, %+.2f)" % (pt[0], pt[1] - Z_ROOF) for pt in COLLAR))
num("collar.nose_depth", Z_ROOF - face_zd(R_NOSE - 0.4), "mm", "the pilot nose below the flange's underside, in the wall's bore (dia %.1f in dia %.1f)" % (2 * R_NOSE, 2 * WALL_R[0]))
num("collar.face_at_the_bore_edge_z", BD[1], "mm", "r %.1f" % BORE_CONE)
num("collar.lip_tip_r", TIPD_B[0], "mm", "smallest radius of the ring: dia %.1f (glass 280.0 to 282.0)" % (2 * TIPD_B[0]))
num("collar.top_z", Z_TOPFLAT, "mm", "%.1f above the wall's top; the flat ring's top was at %.2f; overall height of the part %.1f" % (
    Z_TOPFLAT - Z_ROOF, Z_ROOF + TOP_T, Z_TOPFLAT - face_zd(R_NOSE - 0.4)))
num("collar.face_length", float(np.hypot(*(np.array([R_NOSE - 0.4, face_zd(R_NOSE - 0.4)]) - B2D))), "mm",
    "between the nose and the lip; the squeezed tube is 7.0 to 7.9 mm wide: its lower end lies in the V between wall and glass, below the nose")
CONE_EXTRA = {"tightest on the flattest dome (C -2)": dict(od=282.0, t=4.2, dz=0.5, dH=-2.0),
              "thin 2.8 loosest on the roundest dome (C +2)": dict(od=280.0, t=2.8, dz=-0.5, dH=2.0)}
for nme, kw in CONE_EXTRA.items():
    GG[nme] = gland_geo(**kw)
CONE_CASES = [("nominal", (0.0, 0.2, 0.6)), ("tightest: dia +1, 4.2, edge +0.5", (0.0, 0.2, 0.6)), ("loosest: dia -1, 3.0, edge -0.5", (0.0, 0.6)),
              ("thin 2.8: dia -1, edge -0.5", (0.0, 0.6)), ("C +2 (rounder)", (0.0, 0.6)), ("C -2 (flatter)", (0.0, 0.6)),
              ("tightest on the flattest dome (C -2)", (0.0, 0.6)), ("thin 2.8 loosest on the roundest dome (C +2)", (0.0, 0.6)),
              ("hot, gas medium: ring 200 C, glass 150 C", (0.0, 0.6)), ("hot upper bound, loosest glass: ring 245, glass 150", (0.0, 0.6))]
out("  %-48s %7s %9s %9s %9s" % ("glass", "slope", "face to", "lip to", "taper"))
out("  %-48s %7s %9s %9s %9s" % ("", "", "glass", "glass", "deg"))
for nme, _ in CONE_CASES:
    g = GG[nme]
    th = radians(g['th'])
    n_ = np.array([sin(th), cos(th)])
    dr = g['wall'] - WALL_R[0]
    h_mid = float((PM + np.array([dr, 0.0]) - np.array(g['co'])) @ n_)
    h_lip = float((TIP_B + np.array([dr, 0.0]) - np.array(g['co'])) @ n_)
    g['cone_h'], g['cone_lip'] = h_mid, h_lip
    out("  %-48s %7.2f %9.2f %9.2f %9.2f" % (nme, g['th'], h_mid, h_lip, g['th'] - FACE_DEG))
out("  (gaps as the glass really sits: the drawing's %.1f plus %.2f; with the edge as sharp as the theory, every gap is %.2f smaller; with a full pencil edge about 0.15 larger)" % (
    H_DRAW, SEAT_BIAS, SEAT_BIAS))
num("collar.lip_to_glass_least", min(GG[n_]['cone_lip'] for n_, _ in CONE_CASES), "mm", "no metal near the glass (%.2f if the edge were sharp); the flat ring with bore 278.0 has 0.67" % (
    min(GG[n_]['cone_lip'] for n_, _ in CONE_CASES) - SEAT_BIAS))
num("collar.squeeze_of_the_tube_least", TUBE_OD - max(GG[n_]['cone_h'] for n_, _ in CONE_CASES), "mm", "hot upper bound, loosest glass (%.2f with a full pencil edge)" % (
    TUBE_OD - max(GG[n_]['cone_h'] for n_, _ in CONE_CASES) - 0.15))
num("collar.squeeze_of_the_tube_most", TUBE_OD - min(GG[n_]['cone_h'] for n_, _ in CONE_CASES), "mm", "tightest glass (%.2f if the edge were sharp); the tube's bore is 4.0: it is never shut" % (
    TUBE_OD - min(GG[n_]['cone_h'] for n_, _ in CONE_CASES) + SEAT_BIAS))
if "--fe" in sys.argv:
    for nme, frs in CONE_CASES:
        for fr in frs:
            key = "cone|%s|%.1f" % (nme, fr)
            if key in FE:
                continue
            g = GG[nme]
            t0 = time.time()
            r = fem.gland_cone_case(tuple(g['co']), g['th'], g['d'].t, g['wall'], H_CONE, BORE_CONE, fric=fr, s2_outer_r=S2_R[1], land_drop=float(g['ci'][1] - Z_LAND),
                                    lip=LIP, lip_len=LIP_LEN, co_nom=tuple(CO_FACE), th_nom=FACE_DEG, ring_dr=g['wall'] - WALL_R[0])
            r['seconds'] = time.time() - t0
            FE[key] = r
            fe_save()
            print("   fe: %-66s %.0f s  ring up %.3f  glass down %.3f  balance %.1e" % (key, r['seconds'], r['f_ring_up'], r['f_glass_down'], r['balance']), flush=True)
CONE_DONE = [(nme, fr) for nme, frs in CONE_CASES for fr in frs if "cone|%s|%.1f" % (nme, fr) in FE]
if CONE_DONE:
    out("  Computed sections with the collar ring (per mm at mu = 1 MPa):")
    out("  %-48s %5s %7s %7s %7s %7s %7s %9s %9s %5s" % ("glass", "frict", "ring up", "ring out", "gl.norm", "gl.down", "wall", "under lip", "> corner", "t min"))
    cu, cd, cn = [], [], []
    for nme, fr in CONE_DONE:
        r = FE["cone|%s|%.1f" % (nme, fr)]
        tw = tube_wall(r)
        bad = tw < 0.8 or r['balance'] > 0.05 * max(r['f_glass_normal'], 1e-9) or r['past_bore_edge'] > 0.0
        out("  %-48s %5.1f %7.3f %7.3f %7.3f %7.3f %7.3f %9.2f %9.2f %5.2f%s" % (nme, fr, r['f_ring_up'], r['f_ring_out'], r['f_glass_normal'], r['f_glass_down'], r['f_wall_out'],
                                                                                 -r['past_bore_edge'], r['lowest_point_above_corner'], tw, "  NOT VALID OR OUT OF PLACE" if bad else ""))
        if not bad:
            cu.append(r['f_ring_up'])
            cd.append(r['f_glass_down'])
            cn.append(r['f_glass_normal'])
    out("  under lip: how far the tube's upper end stays below the ring's inner edge, along the glass (+ = inside);  > corner: its lowest point above the glass's outer corner")
    ok("collar ring: in every computed case the tube stays between the wall and the lip, is not nipped, and holds the glass", len(cu) == len(CONE_DONE),
       "%d of %d cases" % (len(cu), len(CONE_DONE)))
    if cu:
        L_ROOF, L_GLASS = 2 * pi * 141.0, 2 * pi * 139.5
        N['cone.ring_up_min'], N['cone.ring_up_max'], N['cone.down_min'], N['cone.down_max'] = min(cu), max(cu), min(cd), max(cd)
        out("  over every case: ring lifted with %.3f to %.3f, glass pushed square to itself with %.3f to %.3f, down with %.3f to %.3f N/mm per MPa" % (
            min(cu), max(cu), min(cn), max(cn), min(cd), max(cd)))
        for lab, mu in MU_SIL.items():
            out("    %s: ring %.2f to %.2f N/mm = %.0f to %.0f N in all (%.0f to %.0f N per screw with the lever of 2.6); glass held down with %.0f to %.0f N" % (
                lab, mu * min(cu), mu * max(cu), mu * min(cu) * L_ROOF, mu * max(cu) * L_ROOF, 2.6 * mu * min(cu) * L_ROOF / 12, 2.6 * mu * max(cu) * L_ROOF / 12,
                mu * min(cd) * L_GLASS, mu * max(cd) * L_GLASS))
        for nme in ("nominal", "tightest: dia +1, 4.2, edge +0.5"):
            vals = [FE["cone|%s|%.1f" % (nme, fr)]['f_ring_up'] for fr in (0.0, 0.2, 0.6) if "cone|%s|%.1f" % (nme, fr) in FE]
            if len(vals) > 1:
                out("    %s: the ring load is %.3f to %.3f whatever the friction (flat ring, bore 278.0: %s)" % (
                    nme, min(vals), max(vals), "0.207 to 0.550" if nme == "nominal" else "0.833 slippery, nipped with friction"))

# =====================================================================================================================
# D. THE NOZZLE: gap, the floating ring, the pads, the leak past the bore, cocking, heat (Part 1d)
# =====================================================================================================================
head("D. THE NOZZLE RING (Part 1d)")


def cap_floor(r):
    """Slot floor: the cap's top (4.5), continued by the nozzle ring's top to the lip crest (4.6)."""
    (r0, z0), (r1, z1) = CAP_CONE
    if r <= 40.0:
        return CAP_INNER_TOP
    if r <= r0:
        return CAP_INNER_TOP + (r - 40.0) * (z0 - CAP_INNER_TOP) / (r0 - 40.0)
    if r <= r1:
        return z0 + (r - r0) * (z1 - z0) / (r1 - r0)
    return z1 + (r - r1) * (RING['crest'][1] - z1) / (RING['crest'][0] - r1)


def nut_roof(r):
    (r0, z0), (r1, z1) = NUT_ROOF
    if r <= r0:
        return SLEEVE_Z_BOT
    return z0 + (r - r0) * (z1 - z0) / (r1 - r0)


crest_r, crest_z = RING['crest']
num("nozzle.crest_below_glass_vertical", D0.z_in(crest_r) - crest_z, "mm", "DOC crest z -16.54 = 2.00 below the 3.0 mm glass")
th_n = asin(crest_r / (R_OUT - T0))
num("nozzle.gap_square_to_the_glass", (D0.z_in(crest_r) - crest_z) * cos(th_n), "mm", "the jet's real throat (CAD V4 uses the vertical 2.00 too: like for like)")


def nozzle_gap_on(Ri):
    """Ring made for an inner sphere R 169, sitting on a sphere of radius Ri: vertical gap at the crest."""
    f = lambda r, Rr: sqrt(Rr * Rr - r * r)            # noqa: E731
    rs = np.linspace(RING['rib_r'][0], RING['rib_r'][1], 60)
    dd = [f(r, Ri) - f(r, R_OUT - T0) for r in rs]
    return RING['gap'] + (f(crest_r, Ri) - f(crest_r, R_OUT - T0)) - min(dd)


for lab, Ri in (("3.0 mm", 169.0), ("4.0 mm", 168.0), ("4.2 mm", 167.8), ("C +2", dome_for_height(2.0).R - 3.0), ("C -2", dome_for_height(-2.0).R - 3.0),
                ("4.2 and C -2", dome_for_height(-2.0, 4.2).R - 4.2), ("4.2 and C +2", dome_for_height(2.0, 4.2).R - 4.2)):
    num("nozzle.gap_on_%s" % lab, nozzle_gap_on(Ri), "mm", "inner radius %.1f" % Ri)
out("  DOC: 2.000 / 2.000 / 2.000 / 1.999 / 2.031; total 2.00 +0.08 / -0.05")

# ---- where the ring is against the cap: nominal, and in the detent
pad_space_nom = RING['bottom_z'] - POCKET['floor_z']
num("ring.pad_space_nominal", pad_space_nom, "mm", "ring bottom -19.2 to pocket floor -21.2: squeeze %.2f of the 3.0 tube; DOC 1.0" % (PAD['od'] - pad_space_nom))
bead_top = RING['bottom_z'] + RING['bead_w']
up_travel_doc = RELIEF['z'][1] - bead_top
num("ring.up_travel_before_the_snap_bead_meets_the_land", up_travel_doc, "mm", "bead top %.2f, end of the relief %.2f; DOC says 1.1" % (bead_top, RELIEF['z'][1]))
num("ring.land_length_above_the_relief", cap_floor(LANDR) - RELIEF['z'][1], "mm", "this is the 1.1 in the document: it is the land's length, not the travel")
num("ring.detent_drop", SLOT['dip'], "mm", "locked, the pins sit in the dip: the cap is this much LOWER than the position all nozzle numbers are given for")
num("ring.pad_squeeze_locked", PAD['od'] - pad_space_nom - SLOT['dip'], "mm", "not 1.0")
num("ring.up_travel_left_when_locked", up_travel_doc - SLOT['dip'], "mm", "before the bead stops the ring short of the glass")
num("ring.down_travel_to_solid_pads", (pad_space_nom + SLOT['dip']) - (PAD['od'] - PAD['bore']), "mm", "locked; the ring would meet the cap's flange after %.2f" % (RING['bottom_z'] + SLOT['dip'] - CAP_FLANGE['z'][1]))

# ---- the float the ring needs: the document's table, and with the terms it leaves out
a_pin, b_rim = 35.9, 74.0                                # the three pins bear at r 35.9; ribs and pads are at r 73 to 75
lev_w = (1 / 3 + 2 * b_rim / (3 * a_pin)) + 2 * abs(1 / 3 - b_rim / (3 * a_pin))
lev_r = sqrt((1 / 3 + 2 * b_rim / (3 * a_pin)) ** 2 + 2 * (1 / 3 - b_rim / (3 * a_pin)) ** 2)
num("float.lever_of_three_supports_worst", lev_w, "x", "a +-d error on each of three supports at r 35.9 shows as this times d at r 74")
num("float.lever_of_three_supports_rss", lev_r, "x")
form = max(abs((dome_for_height(dh).z_in(74.0) - dome_for_height(dh).z_in(54.0)) - (D0.z_in(74.0) - D0.z_in(54.0))) for dh in (2.0, -2.0))
d42 = Dome(t=4.2)
thick = abs((d42.z_in(74.0) - d42.z_in(54.0)) - (D0.z_in(74.0) - D0.z_in(54.0)))
num("float.form_C_plus_minus_2", form, "mm", "ribs at r 74 against the nut's seat at r 54; DOC 0.167")
num("float.thickness_4.2", thick, "mm", "DOC 0.069")
h_ring = sqrt((R_OUT - T0) ** 2 - 74.0 ** 2)             # height of the rib circle above the sphere's centre
e_lat = 0.275 + 0.10                                     # chimney in the well (H9 / f8 worst) + ring on its land
lat = e_lat * 73.0 / h_ring
num("float.sideways_play_seen_at_the_pads", lat, "mm", "cap %.3f off the hub's axis: the ring must tilt %.3f deg to stay on the sphere" % (e_lat, degrees(e_lat / h_ring)))
DOC_STACK = [("G2 sheet and squeeze", 0.10), ("nut: seat to slot floor", 0.05), ("pin height", 0.05), ("cap: pin to pocket floor", 0.05), ("ring: bottom to rib tips", 0.05),
             ("pad tube diameter", 0.10), ("dome form", form), ("thickness 4.2", thick), ("waviness of the glass", 0.15)]
MY_STACK = [("G2 sheet and squeeze", 0.10, 0.10), ("G2 uneven by 0.03 round the nut (x 74 / 54)", 0.03 * 74 / 54, 0.03 * 74 / 54),
            ("nut: three slot floors +-0.05, three-point lever", 0.05 * lev_w, 0.05 * lev_r), ("three pin heights +-0.05, three-point lever", 0.05 * lev_w, 0.05 * lev_r),
            ("cap: pocket floor", 0.05, 0.05), ("ring: bottom and bead to rib tips", 0.05, 0.05), ("dome form", form, form), ("thickness 4.2", thick, thick),
            ("waviness of the glass", 0.15, 0.15), ("sideways play of the cartridge and the ring", lat, lat / 2)]
w_doc, r_doc = sum(v for _, v in DOC_STACK), sqrt(sum(v * v for _, v in DOC_STACK))
w_my, r_my = sum(v for _, v, _ in MY_STACK), sqrt(sum(v * v for _, _, v in MY_STACK))
num("float.need_worst_document_terms", w_doc, "mm", "DOC 0.79")
num("float.need_rss_document_terms", r_doc, "mm", "DOC 0.29")
for nme, w_, r_ in MY_STACK:
    out("    %-58s worst %.3f   in the root-sum-square %.3f" % (nme, w_, r_))
num("float.need_worst_mine", w_my, "mm", "position of the ring against the cap (pad diameter not counted: it changes the force, not the position)")
num("float.need_rss_mine", r_my, "mm")
# R9 (web listings, after the draft of this check): the 0.8 mm sheet for G2 is +-0.18 (McMaster) or 0 / +0.41 (Zoro), not +-0.08
for lab, tol_g2 in (("McMaster 0.8 +-0.18", 0.18 + 0.02), ("Zoro 0.8 +0.41 / 0", 0.41)):
    num("float.need_worst_with_G2_%s" % lab, w_my - 0.10 + tol_g2, "mm", "root-sum-square %.2f; R9's sheet tolerance in place of the document's +-0.08 (measure the sheet: then it is a known offset)" % (
        sqrt(r_my ** 2 - 0.10 ** 2 + tol_g2 ** 2)))
left_up = up_travel_doc - SLOT['dip']
if left_up < r_my:
    flag('B', "nozzle ring on the cap (M-C01, M-C02)",
         "locked in the detent the cap hangs 0.3 lower, so the ring already stands 0.3 above its nominal place; the snap bead meets the end of the relief after %.1f mm "
         "(the document says 1.1). That leaves %.1f mm, against %.2f mm needed statistically and %.2f worst. In most builds the ring hangs on its bead and the ribs do not "
         "reach the glass: the nozzle is then wider than 2.0 by up to %.1f mm" % (up_travel_doc, left_up, r_my, w_my, w_my - left_up))

# ---- pads: force from the section model (tube 3 x 2 between the pocket floor and the ring)
def interp(tab, sq):
    xs = [0.0] + [t['squeeze'] for t in tab]
    ys = [0.0] + [t['force'] for t in tab]
    return float(np.interp(sq, xs, ys))


PAD_LEN = PAD['L'] * PAD['n']
if "plates|3x2|flat|0.0" in FE:
    flat0, flat6 = FE["plates|3x2|flat|0.0"], FE.get("plates|3x2|flat|0.6", FE["plates|3x2|flat|0.0"])
    pk0 = FE.get("plates|3x2|pocket|0.0", flat0)
    out("  pad (tube 3 x 2) squeezed between flat faces: force per mm of tube at mu = 1 MPa, no friction / friction 0.6 / in the 3.6 x 0.8 pocket:")
    for t0_, t6_, tp_ in zip(flat0, flat6, pk0):
        out("    squeeze %.1f mm: %.4f / %.4f / %.4f N/mm; width %.2f mm; bore still %.2f mm high" % (t0_['squeeze'], t0_['force'], t6_['force'], tp_['force'], t0_['width'], t0_['bore_height']))
    thin_ring = lambda sq, E: 1.3 * sq * E * 0.5 ** 3 / (1.788 * 1.25 ** 3)        # the document's formula, per mm      # noqa: E731
    out("  six pads of 8 mm (48 mm of tube), end effects ignored (EST: the free ends make it 5 to 10 % softer):")
    for lab, sq in (("document's nominal 1.0", 1.0), ("locked in the detent 0.7", 0.7), ("locked, low by the rss stack", max(0.0, 0.7 - sqrt(r_my ** 2 + 0.1 ** 2))),
                    ("locked, high by the rss stack", 0.7 + sqrt(r_my ** 2 + 0.1 ** 2))):
        f = [interp(pk0, sq) * mu * PAD_LEN for mu in MU_SIL.values()]
        out("    %-32s squeeze %.2f: %.1f / %.1f / %.1f N at 50 / 60 / 70 Shore A (document's formula with E 4.5: %.1f N)" % (lab, sq, f[0], f[1], f[2], thin_ring(sq, 4.5) * PAD_LEN))
        N["pad.force_60A_at_%.2f" % sq] = f[1]
    num("pad.force_nominal_1.0_60A", interp(pk0, 1.0) * 1.2 * PAD_LEN, "N", "DOC 10 N (+-50 %)")
    num("pad.force_locked_60A", interp(pk0, 0.7) * 1.2 * PAD_LEN, "N", "ring weighs 0.07 N")
else:
    out("  (pad forces: run with --fe)")

# ---- the leak past the ring's bore
def slit_flow(D, h, L, dp, mu_air=2.0e-5, rho=1.1):
    """Flow through a thin annular slit (laminar friction plus 1.5 velocity heads for entry and exit), m3/s."""
    if h <= 0:
        return 0.0
    A = pi * D * h * 1e-6
    lo, hi = 0.0, 50.0
    for _ in range(60):
        v = 0.5 * (lo + hi)
        need = 12 * mu_air * (L * 1e-3) * v / (h * 1e-3) ** 2 + 1.5 * 0.5 * rho * v * v
        if need > dp:
            hi = v
        else:
            lo = v
    return v * A


Q_MED, A_NOZ = 3.9e-3, 9.13e-4
v_noz = Q_MED / A_NOZ
dp_noz = 0.5 * 1.15 * v_noz ** 2 / 0.8 ** 2
num("leak.pressure_across_the_nozzle_medium", dp_noz, "Pa", "EST: 3.9 L/s through 9.13 cm2, discharge coefficient 0.8 (the simulations have the whole dome at -23.8 Pa)")
land_len = cap_floor(LANDR) - RELIEF['z'][1]
for lab, h in (("PEEK or POM cold, as drawn (0.10 per side)", 0.10), ("PEEK at 100 C (induction)", 0.10 + 68.85 * (A_PEEK - A_AL) * 80),
               ("PEEK at 138 C (gas)", 0.10 + 68.85 * (A_PEEK - A_AL) * 118), ("POM at 100 C", 0.10 + 68.85 * (A_POM - A_AL) * 80),
               ("POM at 61 C (the gas study's induction value), as drawn", 0.10 + 68.85 * (A_POM - A_AL) * 41),
               ("POM at 61 C with the proposed 0.30 clearance", 0.15 + 68.85 * (A_POM - A_AL) * 41),
               ("PEEK at 160 C (the gas study's medium flame)", 0.10 + 68.85 * (A_PEEK - A_AL) * 140)):
    q = slit_flow(137.7, h, land_len, dp_noz)
    num("leak.%s" % lab, 1000 * q, "L/s", "gap %.2f mm per side: %.1f %% of the fresh air goes under the ring instead of through the nozzle" % (h, 100 * q / Q_MED))

# ---- can the ring cock or jam on its land?
for lab, c in (("as drawn", 0.20), ("smallest (bore and land +-0.03)", 0.14)):
    Lg = cap_floor(LANDR) - RELIEF['z'][1]
    bind = Lg * Lg / (2 * 137.7)
    num("cock.%s_diametral_clearance" % lab, c, "mm", "a ring of length %.1f on dia 137.7 can only bind if the clearance is under L^2 / 2D = %.4f mm: it cannot jam by tilting" % (Lg, bind))
num("cock.length_to_diameter", (cap_floor(LANDR) - RELIEF['z'][1]) / 137.7, "", "a washer on a spigot, not a piston")
out("  heat: diametral clearance of the ring on the land (assembled at 20 C with 0.20), and of the snap bead (0.20 interference at 20 C):")
for mat, al in (("PEEK", A_PEEK), ("POM", A_POM)):
    row = []
    for T in (-20, 0, 20, 60, 100, 138):
        dd = 137.7 * (al - A_AL) * (T - 20)
        row.append("%d C: %+.2f / bead %+.2f" % (T, 0.20 + dd, -0.20 + dd))
    out("    %-5s %s" % (mat, ";  ".join(row)))
    N["ring.clearance_%s_0C" % mat] = 0.20 + 137.7 * (al - A_AL) * (-20)
    N["ring.bead_free_above_C_%s" % mat] = 20 + 0.20 / (137.7 * (al - A_AL))
out("    (negative clearance = the ring grips the land; positive bead value = the bead no longer holds the ring on the cap)")
# sizes for an ACETAL ring (brief 10.9: acetal from JLCCNC for induction and electric hobs, "with its own bore and bead sizes")
k_pom = 137.7 * (A_POM - A_AL)                       # mm of diameter per kelvin that the acetal bore grows off the aluminium land
out("  an acetal ring grows off the land by %.4f mm of diameter per kelvin (POM-C 110e-6 per K: from memory, UNCONFIRMED; aluminium 23.6e-6):" % k_pom)
for c20, i20 in ((0.20, 0.20), (0.30, 0.90)):
    out("    bore clearance %.2f and bead interference %.2f on the diameter at 20 C%s: free on the land down to %+.0f C; clearance %.2f at 61 C (the gas study's "
        "induction value for the ring), %.2f at 100 C; the bead still overlaps by %.2f at 61 C, %.2f at 80 C, lets go at %.0f C; strain to snap it on %.2f %%" % (
            c20, i20, " (as drawn)" if c20 == 0.20 else " (PROPOSED for acetal)", 20 - c20 / k_pom, c20 + k_pom * 41, c20 + k_pom * 80,
            i20 - k_pom * 41, i20 - k_pom * 60, 20 + i20 / k_pom, 100 * i20 / 137.7))
N["ring.pom_growth_per_K"] = k_pom
if N["ring.clearance_POM_0C"] < 0:
    flag('m', "acetal nozzle ring", "at 0 C an acetal ring has %.2f mm of interference on the aluminium land (it grips; free again above about %d C); give the acetal ring 0.2 per side"
         % (-N["ring.clearance_POM_0C"], round(20 - 0.20 / (137.7 * (A_POM - A_AL)))))

# ---- thin places in the cap and the ring, from the profiles of 4.5 and 4.6
out("  thin places (JLCCNC: metal 0.8 or more, plastic 1.5 or more [R1]):")
THIN = [("cap: land wall at the relief (r 68.0 to 68.8 less 0.25)", (LANDR - 68.0) - RELIEF['depth'], 0.8),
        ("cap: shelf between the land and the skirt (z -21.0 to -20.4, r 68.8 to 71.0)", CAP_FLANGE['z'][1] - SHOULDER_Z, 0.8),
        ("cap: pad pocket's inner end to the skirt bore (r 71.2 against 71.0, over z -21.2 to -21.0)", POCKET['r'][0] - SKIRT_R[0], 0.8),
        ("cap: under the pad pocket in the flange", POCKET['floor_z'] - CAP_FLANGE['z'][0], 0.8),
        ("cap: pad pocket's outer end to the flange edge", CAP_FLANGE['r'][1] - POCKET['r'][1], 0.8),
        ("cap: skirt under the cord groove", (SKIRT_R[1] - CORD['groove_depth']) - SKIRT_R[0], 0.8),
        ("cap: magnet boss wall inside the pocket (pocket dia 3.25 at r 32.75, boss to r 31.0)", (MAG['r'] - MAG['pocket_d'] / 2) - MAG['boss_r_in'], 0.8),
        ("cap: floor under the magnet pocket", (MAG['boss_z'][1] - MAG['pocket_depth']) - MAG['boss_z'][0], 0.8),
        ("cap: chimney wall left outside the magnet pocket", CHIM_R[1] - (MAG['r'] + MAG['pocket_d'] / 2), 0.8),
        ("nozzle ring: thinnest section, at r 74 (cone -17.9, bottom -19.2)", CAP_CONE[1][1] - RING['bottom_z'], 1.5),
        ("nozzle ring: at the bore", cap_floor(RING['bore_r']) - RING['bottom_z'], 1.5),
        ("hub: sleeve wall under the thread root", (THREAD_D / 2 - 0.61343 * THREAD_P) - SLEEVE_R_IN, 0.8),
        ("nut: collar wall outside the thread", COLLAR_R[1] - COLLAR_R[0], 0.8),
        ("nut: wall behind the L-slots", BAY_R[1] - (BAY_R[0] + SLOT['depth']), 0.8),
        ("nut: ring above the L-slot roof (if the slot is made 2.3 high for a dia 2 pin)", BAY_Z[1] - (SLOT['z'][0] + PIN['d'] + 0.3), 0.8),
        ("seat ring: floor under the 9.0 deep tapped hole", (Z_ROOF - 9.0) - (SEAT_Z + S1_T), 0.8)]
for nme, v, lim in THIN:
    out("    %-86s %5.2f mm  %s" % (nme, v, "" if v >= lim - 1e-9 else "<-- under %.1f" % lim))
    N["thin." + nme.split(":")[0] + ":" + nme.split(":")[1][:40]] = v
thin_bad = [nme for nme, v, lim in THIN if v < lim - 1e-9]
flag('M', "thin walls", "%d places are under JLCCNC's stated minimum (list above); the worst: magnet boss wall %.3f mm, pocket-to-bore sliver %.1f mm, magnet floor %.1f mm, "
     "land wall %.2f mm, shelf %.1f mm, nozzle ring %.1f mm" % (len(thin_bad), THIN[6][1], THIN[2][1], THIN[7][1], THIN[0][1], THIN[1][1], THIN[9][1]))

# =====================================================================================================================
# E. THE CARTRIDGE'S BAYONET (Part 1e)
# =====================================================================================================================
head("E. THE BAYONET (Part 1e)")
pin_bot, pin_top = PIN['z'] - PIN['d'] / 2, PIN['z'] + PIN['d'] / 2
num("bayonet.pin_underside_z", pin_bot, "mm", "DOC: = slot floor -10.6")
num("bayonet.pin_top_z", pin_top, "mm")
num("bayonet.slot_height", SLOT['z'][1] - SLOT['z'][0], "mm", "horizontal leg z -10.6 to -9.0 (CAD V4's 1.6 mm slot, made for a 1.0 mm ear)")
num("bayonet.pin_diameter_minus_slot_height", PIN['d'] - (SLOT['z'][1] - SLOT['z'][0]), "mm", "positive = the pin is taller than the slot")
num("bayonet.entry_leg_top_minus_pin_top_when_on_the_floor", SLOT['entry_top_z'] - pin_top, "mm", "negative = the pin cannot rise to the floor's level in the entry leg")
if PIN['d'] > SLOT['z'][1] - SLOT['z'][0]:
    flag('B', "nut M-H02 L-slots against the dia 2 ear pins",
         "the horizontal legs are 1.6 high (z -10.6 to -9.0) and the entry legs end at z -9.0, but the ear is a dia 2.0 pin whose top is at z %.1f when it stands on the floor: "
         "the pin is %.1f mm too tall. The cartridge cannot be turned into its lock. A 2.3 high slot leaves %.1f mm of ring above it" % (
             pin_top, PIN['d'] - (SLOT['z'][1] - SLOT['z'][0]), BAY_Z[1] - (SLOT['z'][0] + PIN['d'] + 0.3)))
tip_r = CHIM_R[1] + PIN['proud']
num("bayonet.pin_tip_r", tip_r, "mm", "chimney r 35.25 + 1.1 proud")
num("bayonet.radial_engagement", tip_r - BAY_R[0], "mm", "pin over the slot floor; DOC 0.85")
num("bayonet.tip_to_slot_bottom", BAY_R[0] + SLOT['depth'] - tip_r, "mm", "DOC 0.25")
num("bayonet.ring_bore_to_chimney", BAY_R[0] - CHIM_R[1], "mm", "per side; DOC 0.25, 'does not guide'")
well_play = (2 * WELL_R[0] + 0.074 - (2 * CHIM_R[1] - 0.076)) / 2
num("bayonet.chimney_play_in_the_well_worst", well_play, "mm", "per side: bore dia 70.9 H9 (+0.074) on dia 70.5 f8 (-0.076)")
thread_play = 0.5 * (0.032 + 0.160 + 0.212 + 0.20)
num("bayonet.nut_sideways_play_on_the_thread_loose", thread_play, "mm", "per side before tightening, largest 6g/6H with the two 0.10 allowances; taken up when the nut is tight")
ecc = well_play + 0.05
num("bayonet.cartridge_off_centre_in_the_ring_worst", ecc, "mm", "well play + 0.05 concentricity of the ring to the thread")
num("bayonet.least_engagement_of_a_pin", tip_r - BAY_R[0] - ecc, "mm")
num("bayonet.tip_to_slot_bottom_worst", BAY_R[0] + SLOT['depth'] - tip_r - ecc, "mm", "negative = the pin's tip rubs the slot's bottom on one side")
num("bayonet.entry_leg_width", radians(SLOT['entry_w_deg']) * BAY_R[0], "mm", "10 deg at r 35.5, for a dia 2.0 pin")
num("bayonet.turn_arc_at_the_pins", radians(20.0) * 35.9, "mm", "20 deg")
# what holds it locked: the pads (and the weight) press the pins into the 0.3 dip with a 30 deg ramp
W_CART = (0.156 + 0.075) * 9.81                      # cartridge 156 g + basket and mesh 75 g (document's masses)
for lab, f_pad in (("pads 5 N (60 A, locked)", 5.0 if "pad.force_60A_at_0.70" not in N else N["pad.force_60A_at_0.70"]), ("pads gone", 0.0)):
    Fz = f_pad + W_CART
    for mu_f in (0.15, 0.5):
        phi = atan(mu_f)
        t_unlock = Fz * tan(radians(30.0) + phi) * 0.0359
        t_hold = Fz * tan(max(0.0, radians(30.0) - phi)) * 0.0359
        out("    %-26s friction %.2f: %.1f N on the pins; torque to climb out of the detent %.2f N m; torque the detent resists by itself %.2f N m" % (lab, mu_f, Fz, t_unlock, t_hold))
num("bayonet.cartridge_weight", W_CART, "N")
# loads on the three pins
a_stop = 0.63 ** 2 / (2 * 0.0004)                    # 20 mm drop (0.63 m/s) stopped in 0.4 mm of silicone (see Q4): mean
for lab, F in (("pads at their highest (18 N) + weight", 18.0 + W_CART), ("set down hard: 50 g mean on 0.23 kg", 0.231 * a_stop),
               ("set down hard: 100 g peak", 2 * 0.231 * a_stop)):
    f1 = F / 3
    tau = f1 / (pi * PIN['d'] ** 2 / 4)
    arm = (tip_r - BAY_R[0]) / 2 + (BAY_R[0] - CHIM_R[1])
    sig_b = f1 * arm / (pi * PIN['d'] ** 3 / 32)
    brg = f1 / (PIN['d'] * 1.5) + 6 * f1 * (arm + 0.75) / (PIN['d'] * 1.5 ** 2)
    spoke_M = f1 * (SPOKE['r'][1] - SPOKE['r'][0])
    spoke_Z = SPOKE['w'] * (SPOKE['z'][1] - SPOKE['z'][0]) ** 2 / 6
    out("    %-40s %6.1f N per pin: pin shear %5.1f MPa, pin bending %5.1f MPa, edge pressure in the 1.5 mm wall %5.1f MPa, spoke root %5.1f to %5.1f MPa" % (
        lab, f1, tau, sig_b, brg, 0.5 * spoke_M / spoke_Z, spoke_M / spoke_Z))
num("bayonet.set_down_deceleration_mean", a_stop / 9.81, "g", "EST: 20 mm fall stopped in 0.4 mm")
# the fit of the pins
out("  pins dia 2 m6 (+0.002 / +0.008) in holes dia 2 H7 (0 / +0.010): from 0.008 mm of clearance to 0.008 mm of interference (a transition fit)")
for c_an in (5, 10, 15):
    out("    hole anodised %d micrometres (grows inward by half of it): fit from %+.3f to %+.3f mm (negative = interference)" % (c_an, 0.008 - c_an / 1000, -0.008 - c_an / 1000))
p_fit = lambda dlt: (dlt / PIN['d']) * E_AL / (1.0 + 0.33 + (E_AL / 193000.0) * (1 - 0.3))        # noqa: E731
for dlt in (0.003, 0.008):
    p = p_fit(dlt)
    out("    interference %.3f mm: pressure %.0f MPa, push-out force %.0f N (friction 0.15) in a 1.5 mm wall" % (dlt, p, p * pi * PIN['d'] * 1.5 * 0.15))
num("bayonet.pin_fit_lost_hot", PIN['d'] * (A_AL - A_SS) * 150, "mm", "aluminium hole grows more than a stainless pin over 150 K")
out("  keyseat cutter dia 6 x 1.6 in the dia 71 bore: 1.1 deep cut -> neck dia %.1f or less; reach from the ring's lower face %.1f mm, from the collar top %.1f mm"
    % (6.0 - 2 * (SLOT['depth'] + 0.2), SLOT['z'][1] - BAY_Z[0], COLLAR_TOP_Z - SLOT['z'][0]))

# =====================================================================================================================
# F. FLOW AREAS against cad/out_v4/checks.txt (Part 1f)
# =====================================================================================================================
head("F. FLOW AREAS against CAD V4 (Part 1f); cm2, 3.0 mm glass, cartridge at the document's nominal height")
V4 = dict(shadow=18.93, skirt=17.90, underdeck=17.15, annulus=13.17, slot_in=17.15, posts=21.98, up_lip=19.08, nozzle=9.25, cone=12.67, mesh=25.98,
          dish=30.01, flange=14.61, media=1082.27, entry=15.03, mouth=15.52, honey=34.21)        # typed from cad/out_v4/checks.txt
DOC_F = dict(shadow=19.51, skirt=17.90, underdeck=17.15, annulus=13.01, slot_in=17.00, posts=21.98, up_lip=19.08, nozzle=9.13, cone=12.89, mesh=25.98,
             dish=28.34, flange=14.61, entry=15.03, mouth=15.52, honey=33.91)
MINE = {}


def cone_area(p, q):
    """Area of the cone frustum swept by the line p-q (r, z) round the axis."""
    return pi * (p[0] + q[0]) * hypot(p[0] - q[0], p[1] - q[1])


def foot_on_sphere(p, R, zc=ZC):
    d = hypot(p[0], p[1] - zc)
    return (p[0] * R / d, zc + (p[1] - zc) * R / d), d - R


# shadow gap: CAD V4's number is the distance from the drum foot's OUTER corner (61.5, 0.30) to the frit (0.16 above the glass)
ft, g_out = foot_on_sphere((DRUM['r'], DRUM['foot_z']), R_OUT)
MINE['shadow'] = 2 * pi * DRUM['r'] * g_out / 100
num("flow.shadow_gap_normal_distance", g_out, "mm", "bare glass; CAD V4 4.90 with its frit and contact gaps (0.16)")
ok("CAD V4's 18.93 is reproduced with a 0.16 frit", abs(2 * pi * DRUM['r'] * (g_out - 0.16) / 100 - 18.93) < 0.03, "%.2f" % (2 * pi * DRUM['r'] * (g_out - 0.16) / 100))
ft14, g14 = foot_on_sphere((DRUM['r'], 0.14), R_OUT)
num("flow.shadow_gap_with_foot_at_0.14", 2 * pi * DRUM['r'] * g14 / 100, "cm2", "DOC: 'foot at z 0.14 gives V4's 18.93'")
# inlet path under the skirt: narrowest at the foot's INNER corner (61.0, 0.30) (CAD V4: r 61.0, 4.74 mm)
fi, g_in = foot_on_sphere((61.0, DRUM['foot_z']), R_OUT)
MINE['skirt'] = cone_area((61.0, DRUM['foot_z']), fi) / 100
ok("CAD V4's 17.90 is reproduced with the frit", abs(pi * (61.0 + fi[0]) * (g_in - 0.16) / 100 - 17.90) < 0.06, "%.2f (gap %.2f)" % (pi * (61.0 + fi[0]) * (g_in - 0.16) / 100, g_in - 0.16))
MINE['underdeck'] = 2 * pi * 42.0 * (DRUM['deck_z'] - HUB_TOP_Z) / 100
MINE['annulus'] = (pi * (SLEEVE_R_IN ** 2 - WELL_R[1] ** 2) - HUB_RIBS[0] * HUB_RIBS[1] * (SLEEVE_R_IN - WELL_R[1])) / 100
MINE['slot_in'] = (2 * pi * 42.0 * (SLEEVE_Z_BOT - cap_floor(42.0)) - SPOKE['n'] * SPOKE['w'] * (SPOKE['z'][1] - SPOKE['z'][0])) / 100
MINE['posts'] = (2 * pi * POST['r'] - POST['n'] * POST['d']) * (nut_roof(POST['r']) - cap_floor(POST['r'])) / 100
MINE['up_lip'] = 2 * pi * 74.0 * (D0.z_in(74.0) - cap_floor(74.0)) / 100
MINE['nozzle'] = (2 * pi * crest_r - RING['rib_n'] * RING['rib_w']) * RING['gap'] / 100
MINE['cone'] = 12.89          # [DN] 2.2: 116 slots 1.5 x 7.81 less the rounded ends; checked below
MINE['mesh'] = 25.98          # not changed by this document
MINE['dish'] = 2 * pi * 41.0 * (FRAME['z'][0] - BASKET['floor_z']) / 100
MINE['flange'] = 2 * pi * 50.0 * (FRAME['z'][0] - BASKET['flange_top_z']) / 100
MINE['entry'] = 2 * pi * 33.0 * (CHIM_Z[0] - FRAME['z'][1]) / 100
MINE['mouth'] = 2 * pi * 37.9 * ((-14.5 + (37.9 - 38.0) * (0.75 / 2.75)) - FRAME['z'][1]) / 100
MINE['honey'] = (pi * 33.0 ** 2 - 3 * MAG['boss_w'] * (33.0 - MAG['boss_r_in'])) / 100
slots = 116 * (1.5 * 7.81 - (1 - pi / 4) * 1.5 ** 2) / 100
num("flow.cone_slots_own_count", slots, "cm2", "116 slots 1.5 wide, 7.81 long with round ends: [DN] 12.89")
out("  %-44s %8s %8s %8s %8s %8s" % ("section", "CAD V4", "DOC", "MINE", "vs V4", "vs DOC"))
NAMES = dict(shadow="shadow gap at the drum foot (outer corner)", skirt="inlet path under the skirt (inner corner)", underdeck="under-deck channel r 42",
             annulus="hub annulus net of 6 ribs", slot_in="slot inlet r 42 net of 3 spokes", posts="slot at the posts r 58", up_lip="slot upstream of the lip r 74",
             nozzle="air-wash nozzle net of 12 ribs", cone="basket cone, open", mesh="mesh face", dish="dirty plenum over the dish",
             flange="dirty plenum over the flange", entry="clean plenum entry at the carbon rim", mouth="clean plenum under the flared mouth", honey="carbon face")
for k, nme in NAMES.items():
    out("  %-44s %8.2f %8.2f %8.2f %+7.1f%% %+7.1f%%" % (nme, V4[k], DOC_F[k], MINE[k], 100 * (MINE[k] / V4[k] - 1), 100 * (MINE[k] / DOC_F[k] - 1)))
    N["flow." + k] = MINE[k]
if abs(MINE['skirt'] / DOC_F['skirt'] - 1) > 0.01:
    flag('m', "section 6, row 'inlet path under the drum skirt'", "the document keeps 17.90 (difference 0), but that section is narrowest between the drum foot's inner corner "
         "and the glass and loses the same 0.16 mm frit as the shadow gap: %.2f cm2 (+%.1f %%)" % (MINE['skirt'], 100 * (MINE['skirt'] / V4['skirt'] - 1)))
# a section the table does not have: between the bayonet ring's top outer corner and the sleeve's end
for lab, drop in (("3.0 mm glass", 0.0), ("3.0 mm, locked in the detent", SLOT['dip']), ("4.2 mm glass", TOL["4.2 mm"]['nut_drop46'])):
    p, q = (BAY_R[1], BAY_Z[1] - drop), (SLEEVE_R_IN, SLEEVE_Z_BOT)
    if "detent" in lab:
        p = (BAY_R[1], BAY_Z[1])                       # the ring is part of the nut: the detent moves the cap, not the ring
    a_turn = (cone_area(p, q) - SPOKE['n'] * SPOKE['w'] * hypot(p[0] - q[0], p[1] - q[1])) / 100
    num("flow.turn_between_ring_corner_and_sleeve_end_%s" % lab, a_turn, "cm2", "%.2f mm wide; annulus above it %.2f" % (hypot(p[0] - q[0], p[1] - q[1]), MINE['annulus']))
if N["flow.turn_between_ring_corner_and_sleeve_end_3.0 mm glass"] < 0.97 * MINE['annulus']:
    flag('m', "fresh-air path under the hub", "the bayonet ring (r 37.4, top z -8.0) stands 0.8 mm into the annulus's outlet, 1.0 mm below the sleeve's end: a section of %.1f cm2 "
         "(annulus %.2f, CAD V4 13.17) that section 6 does not list" % (N["flow.turn_between_ring_corner_and_sleeve_end_3.0 mm glass"], MINE['annulus']))
for t in (3.2, 4.0, 4.2):
    dz = TOL["%.1f mm" % t]['nut_drop46']
    num("flow.slot_inlet_t%.1f" % t, (2 * pi * 42.0 * (SLEEVE_Z_BOT - cap_floor(42.0) + dz) - 15.0) / 100, "cm2", "DOC %.2f" % {3.2: 17.55, 4.0: 19.75, 4.2: 20.30}[t])
num("flow.media_my_count", 46 * 2 * hypot(10.0 - 0.45, 1.5) * (pi * 69.0 / 2) / 100, "cm2", "46 pleats, same simple count as the document (964); ruled")
num("flow.slot_height_outside_the_nut_lip_r62", D0.z_in(62.0) - cap_floor(62.0), "mm", "DOC 7.7")
num("flow.roof_step_at_the_nut_lip", (D0.z_in(62.0)) - (D0.z_in(62.0) - G2_SQ - 0.4), "mm", "DOC 1.15")
num("nut.thickness_at_r62_before_the_chamfer", (D0.z_in(62.0) - G2_SQ) - nut_roof(62.0), "mm")
num("nut.post_tip_clear_of_the_cap", POST['tip_z'] - cap_floor(POST['r'] - POST['d'] / 2), "mm", "DOC 0.7; %.1f when locked in the detent" % (POST['tip_z'] - cap_floor(POST['r'] - POST['d'] / 2) + SLOT['dip']))

# =====================================================================================================================
# G. THE MAGNETS AND THE HALL SWITCH (Part 1g)
# =====================================================================================================================
head("G. MAGNETS AT THE HALL ELEMENT (Part 1g)")
from scipy.special import ellipe, ellipk       # noqa: E402

BR_20 = 1.30               # N42SH remanence at 20 C, T (range 1.28 to 1.32)
TC_BR = -0.0012            # per K, reversible (N42SH: -0.11 to -0.12 %/K)
_GLX, _GLW = np.polynomial.legendre.leggauss(48)


def bz_cyl(rho, z, a=MAG['d'] / 2, t=MAG['t'], Br=BR_20):
    """Axial field (T) of an axially magnetised cylinder (radius a, thickness t, top face at z = 0) at radius rho, height z
    above the top face: the magnet as a current sheet on its side, summed loop by loop (complete elliptic integrals)."""
    zs = -t / 2 + t / 2 * _GLX                       # loop heights from -t to 0
    ws = t / 2 * _GLW
    zeta = z - zs
    rho = max(rho, 1e-9)
    q = (a + rho) ** 2 + zeta ** 2
    m = 4 * a * rho / q
    b = (ellipk(m) + (a * a - rho * rho - zeta ** 2) / ((a - rho) ** 2 + zeta ** 2) * ellipe(m)) / np.sqrt(q)
    return float(Br / (2 * pi) * np.sum(ws * b))


def bz_axis(z, a=MAG['d'] / 2, t=MAG['t'], Br=BR_20):
    return Br / 2 * ((z + t) / hypot(z + t, a) - z / hypot(z, a))


ok("loop sum equals the closed form on the axis", abs(bz_cyl(0.0, 4.05) - bz_axis(4.05)) < 1e-6, "%.3f mT against %.3f mT" % (1e3 * bz_cyl(0.0, 4.05), 1e3 * bz_axis(4.05)))
gap0 = DRUM['hall_z'] - MAG['top_z']
num("hall.gap_as_drawn", gap0, "mm", "element z 12.2, magnet face z 8.15; DOC 4.05")
B_OP_MAX, B_RP_MIN = 4.0, 1.2          # TMAG5231C1: operate 2.0 / 3.0 / 4.0 mT; release = operate - 0.8 hysteresis (hall board DESIGN.md; release UNCONFIRMED)
kT = lambda T: 1 + TC_BR * (T - 20)    # noqa: E731
HALL_CASES = [("3.0 mm, cold, on the floor (the document's case)", gap0, 0.5, 20),
              ("3.0 mm, cold, LOCKED in the detent (0.3 lower)", gap0 + SLOT['dip'], 0.5, 20),
              ("3.0 mm worst: 0.5 further, 1.2 off, 125 C, locked", gap0 + SLOT['dip'] + 0.5, 1.2, 125),
              ("4.0 mm worst", gap0 + SLOT['dip'] + 0.5 + TOL["4.0 mm"]['nut_drop'], 1.2, 125),
              ("4.2 mm worst", gap0 + SLOT['dip'] + 0.5 + TOL["4.2 mm"]['nut_drop'], 1.2, 125),
              ("4.2 mm worst, document's way (no detent)", gap0 + 0.5 + TOL["4.2 mm"]['nut_drop'], 1.2, 125),
              ("asked position r 32.75, z 11.7: 3.0 mm worst", 11.7 - MAG['top_z'] + SLOT['dip'] + 0.5, 1.2 - 0.5, 125),
              ("asked position: 4.2 mm worst", 11.7 - MAG['top_z'] + SLOT['dip'] + 0.5 + TOL["4.2 mm"]['nut_drop'], 1.2 - 0.5, 125),
              ("captive pocket from below, roof 0.8 (face z 7.45, r 32.1), Hall LEFT at r 33.25, z 12.2: 4.2 worst",
               12.2 - 7.45 + SLOT['dip'] + 0.5 + TOL["4.2 mm"]['nut_drop'], 1.2 + 0.65, 125),
              ("the same with the Hall element MOVED to r 32.1, z 11.5: 4.2 worst", 11.5 - 7.45 + SLOT['dip'] + 0.5 + TOL["4.2 mm"]['nut_drop'], 0.7, 125),
              ("the same, Hall moved, 3.0 mm cold nominal (locked)", 11.5 - 7.45 + SLOT['dip'], 0.0, 20),
              ("pocket from below at r 32.75 with a 0.3 roof (face z 7.95), Hall left: 4.2 worst", 12.2 - 7.95 + SLOT['dip'] + 0.5 + TOL["4.2 mm"]['nut_drop'], 1.2, 125)]
for lab, g, off, T in HALL_CASES:
    b = 1e3 * bz_cyl(off, g) * kT(T)
    b_min = 1e3 * bz_cyl(off, g, Br=1.28) * kT(T)
    num("hall.%s" % lab, b, "mT", "gap %.2f, %.1f off axis, %d C: %.1f x the 4.0 mT operate point (%.1f x with the weakest N42SH)" % (g, off, T, b / B_OP_MAX, b_min / B_OP_MAX))
out("  DOC: 20.1 / 12.4 / 7.5 / 6.9 mT (5.0 / 3.1 / 1.9 / 1.7 x), computed with an approximate off-axis factor")
d_unl = 2 * MAG['r'] * sin(radians(10.0))
for lab, g, T in (("3.0 mm", gap0, 20), ("thin glass, 0.6 closer", gap0 - 0.6, 20)):
    b = 1e3 * bz_cyl(d_unl, g) * kT(T)
    num("hall.unlocked_%s" % lab, b, "mT", "magnet turned 20 deg away (%.2f mm sideways): must be inside +-%.1f mT (release, UNCONFIRMED)" % (d_unl, B_RP_MIN))
# how far must the cartridge turn before the switch releases, and where does it operate?  (the switch is omnipolar)
for lab, g in (("3.0 mm, locked", gap0 + SLOT['dip']), ("4.2 mm, locked", gap0 + SLOT['dip'] + TOL["4.2 mm"]['nut_drop'])):
    angs = np.linspace(0, 20, 201)
    bb = np.array([abs(1e3 * bz_cyl(hypot(2 * MAG['r'] * sin(radians(a_) / 2), 0.5), g)) for a_ in angs])
    a_op = angs[np.argmax(bb < B_OP_MAX)] if (bb < B_OP_MAX).any() else 20.0
    a_rp = angs[np.argmax(bb < B_RP_MIN)] if (bb < B_RP_MIN).any() else 20.0
    out("    %-16s field falls under the 4.0 mT operate maximum at %.1f deg of turn and under 1.2 mT at %.1f deg (lock = 20 deg)" % (lab, a_op, a_rp))
# hot magnets: reversible loss, and the knee (irreversible loss) for a disc of length / diameter 0.5
Pc = 1.3                               # permeance coefficient of a disc with L/D = 0.5 (EST 1.2 to 1.5)
for T in (125, 150, 172):
    Br_T = BR_20 * kT(T)
    Hcj_T = 1592e3 * (1 - 0.0055 * (T - 20))        # N42SH: Hcj >= 20 kOe at 20 C, -0.55 %/K (typical; EST)
    Hd = Br_T / (4e-7 * pi * (Pc + 1.05))
    out("    %d C: field falls reversibly to %.0f %%; working point %.0f kA/m against a knee near %.0f kA/m: %s" % (
        T, 100 * kT(T), Hd / 1e3, 0.9 * Hcj_T / 1e3, "no lasting loss" if Hd < 0.9 * Hcj_T else "LASTING LOSS (the magnet is partly demagnetised)"))
# pull of steel on a loose magnet (dipole and its image in a steel face)
m_dip = BR_20 / (4e-7 * pi) * pi * (MAG['d'] / 2e3) ** 2 * (MAG['t'] / 1e3)       # A m2
w_mag = 7.5e3 * pi * (MAG['d'] / 2e3) ** 2 * (MAG['t'] / 1e3) * 9.81
num("magnet.weight", 1e3 * w_mag, "mN", "%.3f g" % (1e3 * w_mag / 9.81))
f_img = lambda dist_mm, k=1.0: k * 3 * 4e-7 * pi * m_dip ** 2 / (2 * pi * (2 * dist_mm / 1e3) ** 4)     # noqa: E731
for lab, dist, k in (("motor's steel bell, 20 mm from the magnet", 20.0, 1.0), ("steel face 5 mm away (a knife, a pan) ", 5.0, 1.0), ("steel face 2 mm away", 2.0, 1.0),
                     ("stainless 304 guard 2.2 mm above (weakly magnetic, thin, perforated: factor 0.002 to 0.03)", 2.2, 0.03)):
    num("magnet.pull_%s" % lab, 1e3 * f_img(dist, k), "mN", "= %.2f x its weight (EST, order of magnitude)" % (f_img(dist, k) / w_mag))
num("magnet.pull_on_contact_with_steel", 2.2, "N", "EST from makers' pull tables for a 1/8 x 1/16 in N42 disc (about 0.5 lb): %.0f x its weight" % (2.2 / w_mag))
num("magnet.room_to_rise_3.0", c0['guard_gap'] + (MAG['boss_z'][1] - MAG['top_z']), "mm", "pocket 1.7 deep: a loose magnet stays in it (magnet 1.59 thick)")
num("magnet.room_to_rise_4.2", TOL["4.2 mm"]['guard_gap'] + (MAG['boss_z'][1] - MAG['top_z']), "mm", "more than the pocket's 1.7 depth: a loose magnet can leave the pocket under the guard")
num("magnet.guard_hole_against_magnet", 4.0 - MAG['d'], "mm", "the guard's dia 4 holes pass a dia 3.18 magnet")

# =====================================================================================================================
# H. MASSES, part by part: density x my own volume from the profiles of section 4 (Part 1h)
# =====================================================================================================================
head("H. MASSES (Part 1h)")


def pappus(poly):
    """Volume of the solid of revolution of a closed (r, z) polygon: 2 pi x (area) x (radius of its centroid)."""
    p = np.array(poly, float)
    x, y = p[:, 0], p[:, 1]
    x1, y1 = np.roll(x, -1), np.roll(y, -1)
    cr = x * y1 - x1 * y
    A = 0.5 * np.sum(cr)
    cx = np.sum((x + x1) * cr) / (6 * A)
    return abs(2 * pi * cx * A)


def tube_vol(r0, r1, h):
    return pi * (r1 * r1 - r0 * r0) * h


RHO_SIL, RHO_PEEK, RHO_POM, RHO_SS = 1.20, 1.31, 1.41, 7.9
MASS = {}
# seat ring M-D02
z_web_top = SEAT_Z + S1_T + WEB_T
seg = 3.75 ** 2 * acos((3.75 - (WALL_R[1] - (BOSS_R - 3.75))) / 3.75) - (3.75 - (WALL_R[1] - (BOSS_R - 3.75))) * sqrt(2 * 3.75 * (WALL_R[1] - (BOSS_R - 3.75)) - (WALL_R[1] - (BOSS_R - 3.75)) ** 2)
boss_area = pi * 3.75 ** 2 - seg
v_seat = (tube_vol(RING_R[0], RING_R[1], WEB_T) + tube_vol(LAND_R[0], LAND_R[1], LAND_T - WEB_T) + tube_vol(WALL_R[0], WALL_R[1], Z_ROOF - z_web_top)
          + BOSS_N * (boss_area * (Z_ROOF - z_web_top) - pi * 1.25 ** 2 * 9.0)
          + tube_vol(*LIP_R[0], 1.0) + tube_vol(*LIP_R[1], 1.0))
MASS["M-D02 seat ring"] = (v_seat * RHO_AL / 1000, 147.0)
csk = pi / 3 * 1.5 * (3.2 ** 2 + 3.2 * 1.7 + 1.7 ** 2) + pi * 1.7 ** 2 * 0.5
v_top = tube_vol(TOP_R[0], TOP_R[1], TOP_T) - 12 * csk - 0.5 * 0.6 * 0.6 * 2 * pi * (TOP_R[0] + 0.2)
MASS["M-D05 top ring"] = (v_top * RHO_AL / 1000, 56.0)
v_collar = pappus(COLLAR) - 12 * csk
num("collar.mass", v_collar * RHO_AL / 1000, "g", "the proposed collar ring (section C2) against %.1f g for the flat ring: %+.1f g; cut from plate %.0f mm thick" % (
    v_top * RHO_AL / 1000, (v_collar - v_top) * RHO_AL / 1000, 8.0))
num("collar.section_area", shoelace(COLLAR), "mm2", "flat ring %.1f" % ((TOP_R[1] - TOP_R[0]) * TOP_T))
MASS["S1 pan silicone 2.0"] = (tube_vol(S1_R[0], S1_R[1], S1_T) * RHO_SIL / 1000, 85.0)
MASS["S2 seat gasket 1.6"] = (tube_vol(S2_R[0], S2_R[1], S2_T) * RHO_SIL / 1000, 16.0)
L_TUBE = 2 * pi * (WALL_R[0] - TUBE_OD / 2)
MASS["S3 edge tube 6 x 4, 880 mm"] = (TUBE_RUBBER * L_TUBE * RHO_SIL / 1000, 17.0)
MASS["12 screws M3 x 10 and RTV film"] = (12 * 0.44 + 3.0, 9.0)
# hub M-H01
zf = lambda r: D0.z_out(r) + G1_SQ          # noqa: E731   flange underside (G1 squeezed)
r_pitch = THREAD_D / 2 - 0.32476 * THREAD_P
hub_poly = [(SLEEVE_R_IN, HUB_TOP_Z), (47.0, HUB_TOP_Z), (51.0, 1.23), (54.0, zf(54.0) + HUB_RIM_T), (54.0, zf(54.0)), (46.0, zf(46.0)), (42.7, zf(46.0)),
            (42.7, THREAD_Z_TOP), (r_pitch, THREAD_Z_TOP), (r_pitch, SLEEVE_Z_BOT), (SLEEVE_R_IN, SLEEVE_Z_BOT)]
v_hub = (pappus(hub_poly) + tube_vol(WELL_R[0], WELL_R[1], HUB_TOP_Z - WELL_Z_BOT) + HUB_RIBS[0] * HUB_RIBS[1] * (SLEEVE_R_IN - WELL_R[1]) * (HUB_RIBS[3] - HUB_RIBS[2])
         + 3 * (LUG['width_deg'] / 360) * tube_vol(LUG['r'][0], LUG['r'][1], LUG['z'][1] - LUG['z'][0]))
MASS["M-H01 hub"] = (v_hub * RHO_AL / 1000, 37.0)
num("hub.flange_top_at_r54", zf(54.0) + HUB_RIM_T, "mm", "DOC 0.27")
num("hub.flange_underside_at_r54", zf(54.0), "mm", "DOC -0.93")
# nut M-H02
zn = lambda r: D0.z_in(r) - G2_SQ           # noqa: E731   nut top face
num("nut.top_face_at_r46", zn(46.0), "mm", "DOC -3.87")
num("nut.top_face_at_r62", zn(62.0), "mm", "DOC -9.27")
r_pn = r_pitch + 0.05
nut_poly = [(r_pn, SLEEVE_Z_BOT), (NUT_ROOF[0][0], SLEEVE_Z_BOT), (NUT_LIP_R - 0.5, nut_roof(NUT_LIP_R - 0.5)), (NUT_LIP_R, zn(NUT_LIP_R) - 0.4), (NUT_LIP_R, zn(NUT_LIP_R)),
            (54.0, zn(54.0)), (46.0, zn(46.0)), (COLLAR_R[1], zn(46.0)), (COLLAR_R[1], COLLAR_TOP_Z), (r_pn, COLLAR_TOP_Z)]
v_nut = (pappus(nut_poly) + POST['n'] * pi * (POST['d'] / 2) ** 2 * (nut_roof(POST['r']) - POST['tip_z'])
         + SPOKE['n'] * SPOKE['w'] * (SPOKE['z'][1] - SPOKE['z'][0]) * (SPOKE['r'][1] - SPOKE['r'][0])
         + tube_vol(BAY_R[0], BAY_R[1], BAY_Z[1] - BAY_Z[0]) - 3 * radians(30.0) * 36.05 * SLOT['depth'] * 1.6)
MASS["M-H02 clamp nut with bayonet ring"] = (v_nut * RHO_AL / 1000, 44.0)
MASS["G1 hub gasket"] = (tube_vol(G1_R[0], G1_R[1], G1_T) * RHO_SIL / 1000, None)
MASS["G2 nut gasket and centring band"] = ((tube_vol(G2_R[0], G2_R[1], G2_T) + 283 * 4 * 0.8) * RHO_SIL / 1000, None)
# cap with chimney M-C01 (profile of 4.5)
cap_poly = [(35.25, -12.7), (40.0, -12.7), (42.0, -13.5), (LANDR, cap_floor(LANDR)), (LANDR, -20.4), (75.5, -20.4), (75.5, -22.0), (73.2, -22.0), (73.2, -26.8), (71.0, -26.8),
            (71.0, -21.0), (68.0, -21.0), (68.0, cap_floor(68.0) - CAP_T), (42.0, -14.7), (38.0, -14.5), (35.25, -13.75)]
v_cap = (pappus(cap_poly) + tube_vol(CHIM_R[0], CHIM_R[1], CHIM_Z[1] - CHIM_Z[0]) + 3 * MAG['boss_w'] * (CHIM_R[0] - MAG['boss_r_in']) * 2.0 - 3 * pi * (MAG['pocket_d'] / 2) ** 2 * MAG['pocket_depth']
         - 2 * pi * (SKIRT_R[1] - CORD['groove_depth'] / 2) * CORD['groove_depth'] * CORD['groove_w'] - POCKET['n'] * POCKET['w'] * POCKET['L'] * 0.8
         - tube_vol(LANDR - RELIEF['depth'], LANDR, RELIEF['z'][1] - RELIEF['z'][0]) + 3 * KEY['w'] * 0.35 * 2.0)
MASS["M-C01 cap with chimney"] = (v_cap * RHO_AL / 1000, 78.0)
ring_poly = [(RING['bore_r'], cap_floor(RING['bore_r'])), (74.0, -17.9), RING['crest'], RING['nose'], (75.5, -17.74), (75.5, RING['bottom_z']), (RING['bore_r'], RING['bottom_z'])]
rib_h = np.mean([D0.z_in(r) - cap_floor(r) for r in np.linspace(RING['rib_r'][0], RING['rib_r'][1], 20)])
v_ring = pappus(ring_poly) + RING['rib_n'] * RING['rib_w'] * (RING['rib_r'][1] - RING['rib_r'][0]) * rib_h
MASS["M-C02 nozzle ring, PEEK"] = (v_ring * RHO_PEEK / 1000, 7.0)
comb = 2 * 1.4 * 2.0 * 2 * sqrt(69.2 ** 2 - 30.0 ** 2)
v_frame = tube_vol(*FRAME['wall_r'], FRAME['z'][1] - FRAME['z'][0]) + tube_vol(FRAME['wall_r'][1], FRAME['flange_r'], FRAME['flange_t']) + comb
MASS["M-C04 filter frame"] = (v_frame * RHO_AL / 1000, 18.0)
# basket M-K01 from the profile of [DN] 2.1 with the rim at -22.3 (wall 1.0 everywhere)
v_bk = (pi * 41.0 ** 2 * 1.0 + 2 * pi * 45.5 * hypot(9.0, 6.35) * 1.0 * cos(atan(6.35 / 9.0)) / cos(atan(6.35 / 9.0)) - 116 * (1.5 * 7.81 - 0.483) * 1.0
        + tube_vol(50.0, BASKET['r_in'], 1.0) + tube_vol(BASKET['r_in'], BASKET['r_in'] + 1.0, BASKET['rim_top_z'] - (-36.9)) + tube_vol(71.0, BASKET['r_in'], 1.0)
        + 2 * pi * 73.45 * 0.5 * 0.4 * 1.0)
MASS["M-K01 basket"] = (v_bk * RHO_AL / 1000, 68.0)
MASS["mesh sleeve and retainer (DN: 4.3 + 3.0)"] = (7.3, 7.0)
MASS["carbon plug (document's estimate)"] = (25.0, 25.0)
MASS["pleat pack and sealant (document's estimate)"] = (21.0, 21.0)
MASS["pads, cord, bands, pins, magnets"] = (6 * 0.008 * pi / 4 * 5 * RHO_SIL + pi * 458 * RHO_SIL / 1000 + (441 * 5 * 0.8 + 208 * 20 * 0.8) * RHO_SIL / 1000 + 3 * 0.074 + 3 * 0.095, 6.0)
out("  %-48s %9s %9s" % ("part", "MINE g", "DOC g"))
tot_m = tot_d = 0.0
for k, (m_, d_) in MASS.items():
    out("  %-48s %9.1f %9s %s" % (k, m_, "%.0f" % d_ if d_ is not None else "-", "" if d_ is None or abs(m_ / d_ - 1) < 0.10 else "<-- differs by %+.0f %%" % (100 * (m_ / d_ - 1))))
    tot_m += m_
    N["mass." + k] = m_
doc_no_glass = 651.0
num("mass.lower_lid_without_glass", tot_m, "g", "DOC 651")
for t, dg in ((3.0, 1180), (3.2, 1214), (4.0, 1352)):
    num("mass.lower_lid_t%.1f" % t, tot_m + N["dome.mass_t%.1f" % t], "g", "DOC %d" % dg)
num("mass.rim", sum(MASS[k][0] for k in list(MASS)[:6]), "g", "DOC 328")
# what the web thickness costs (Q3)
a_brim = pi * (RING_R[1] ** 2 - WALL_R[1] ** 2) + pi * (LAND_R[0] ** 2 - RING_R[0] ** 2)
a_all = pi * (RING_R[1] ** 2 - RING_R[0] ** 2)
num("mass.web_1.2_everywhere_adds", (a_all - pi * (LAND_R[1] ** 2 - LAND_R[0] ** 2)) * 0.2 * RHO_AL / 1000, "g", "DOC says +25 g; the land is 1.2 already")
num("mass.brim_1.5_outside_the_wall_only_adds", pi * (RING_R[1] ** 2 - WALL_R[1] ** 2) * 0.5 * RHO_AL / 1000, "g", "inner web and land unchanged: no change of the stack")
num("mass.web_1.5_everywhere_adds", ((a_all - pi * (LAND_R[1] ** 2 - LAND_R[0] ** 2)) * 0.5 + pi * (LAND_R[1] ** 2 - LAND_R[0] ** 2) * 0.3) * RHO_AL / 1000, "g", "and lifts the glass 0.3")
num("mass.stock_plate_340x340x12", 340 * 340 * 12 * RHO_AL / 1000, "g", "the seat ring is %.1f %% of it" % (100 * MASS["M-D02 seat ring"][0] / (340 * 340 * 12 * RHO_AL / 1000)))
num("mass.stock_bar_155x40_for_the_cap", pi / 4 * 155 ** 2 * 40 * RHO_AL / 1000, "g", "the cap is %.1f %% of it" % (100 * MASS["M-C01 cap with chimney"][0] / (pi / 4 * 155 ** 2 * 40 * RHO_AL / 1000)))

# =====================================================================================================================
# I. STRENGTH AND STIFFNESS (Part 1i)
# =====================================================================================================================
head("I. STRENGTH AND STIFFNESS (Part 1i)")
M_LID = 1.45                       # kg, the document's figure for the whole lid with 3.0 mm glass
W_LID = M_LID * 9.81
# 1. the brim
Lb = RING_R[1] - WALL_R[1]
b_eff = 20.0 + 2 * Lb
for t_ in (1.0, 1.2, 1.5):
    sig = 6 * (2 * W_LID) * Lb / (b_eff * t_ ** 2)
    defl = (2 * W_LID) * Lb ** 3 / (3 * E_AL * b_eff * t_ ** 3 / 12)
    # holding the lid LEVEL by one side: the hand must also carry the moment of the lid's weight about the grip (r about 150)
    M_grip = W_LID * 150.0
    sig_g = 6 * M_grip / ((80.0 + 2 * Lb) * t_ ** 2)
    out("    brim %.1f mm: document's case (2 x weight at the edge over %.0f mm) %.0f MPa, %.2f mm; lid held level by one side (moment %.1f N m over %.0f mm of brim) %.0f MPa, "
        "%.0f MPa with the factor 2" % (t_, b_eff, sig, defl, M_grip / 1000, 80.0 + 2 * Lb, sig_g, 2 * sig_g))
    N["brim.sigma_doc_case_t%.1f" % t_] = sig
    N["brim.sigma_level_hold_t%.1f" % t_] = sig_g
out("    (limit used by the document: 184 MPa = two thirds of the yield of 6061-T6; DOC 57 MPa and 0.23 mm for 1.0 mm)")
if 2 * N["brim.sigma_level_hold_t1.0"] > 184.0:
    flag('m', "brim, one-hand lift", "the document checks only a vertical pull of twice the weight at the edge (57 MPa). If the lid is held level by one side, the hand also "
         "puts %.1f N m into the 1.0 mm brim: %.0f MPa static, %.0f MPa with the same factor 2 (limit 184)" % (W_LID * 0.15, N["brim.sigma_level_hold_t1.0"], 2 * N["brim.sigma_level_hold_t1.0"]))
# 2. the top ring between two screws, with the roof loads of the section model
span = 2 * pi * BOSS_R / BOSS_N
I_top = (TOP_R[1] - TOP_R[0]) * TOP_T ** 3 / 12
num("topring.span_between_screws", span, "mm", "DOC 77")
roof_cases = {}
for nme in ("nominal", "tightest: dia +1, 4.2, edge +0.5", "S2 3.2, nominal dome"):
    vals = [FE[k]['f_roof_up'] for k in ("gland|%s|0.0" % nme, "gland|%s|0.6" % nme) if k in FE]
    if vals:
        roof_cases[nme] = max(vals)
for nme, f1 in roof_cases.items():
    for lab, mu in (("60 A", 1.20), ("70 A", 1.84)):
        w = f1 * mu
        sag = w * span ** 4 / (384 * E_AL * I_top)
        sig = w * span ** 2 / 12 * (TOP_T / 2) / I_top
        pry = 1 + (BOSS_R - 141.0) / ((BOSS_R + BOSS_D / 2) - BOSS_R)
        out("    top ring, %-34s %s: roof load %.2f N/mm, sag between screws %.3f mm, stress %.0f MPa, screw pull %.0f N (lever factor %.1f about the boss's outer edge)" % (
            nme, lab, w, sag, sig, w * span * pry, pry))
        N["topring.sag_%s_%s" % (nme, lab)] = sag
out("    DOC: sag 0.11 mm and 41 MPa with its 0.64 N/mm; screw 30 to 47 N")
if 'cone.ring_up_max' in N:
    # the proposed collar ring: its flange is the same 2.0 x 7.9 strip as before outside the wall; the cone part adds depth (stiffer)
    cpoly = np.array(COLLAR)
    xs, ys = cpoly[:, 0], cpoly[:, 1]
    x1, y1 = np.roll(xs, -1), np.roll(ys, -1)
    cr = xs * y1 - x1 * ys
    A_c = 0.5 * np.sum(cr)
    cy = np.sum((ys + y1) * cr) / (6 * A_c)
    Ixx0 = np.sum((ys ** 2 + ys * y1 + y1 ** 2) * cr) / 12
    I_col = abs(Ixx0 - A_c * cy ** 2)
    num("collar.section_Ix", I_col, "mm4", "bending between the screws; the flat ring has %.1f" % I_top)
    for lab, mu in (("60 A", 1.20), ("70 A", 1.84)):
        w = N['cone.ring_up_max'] * mu
        wo = max(FE[k]['f_ring_out'] for k in FE if k.startswith("cone|")) * mu
        out("    collar ring, highest load %s: lifted with %.2f N/mm: sag between screws %.4f mm, screw pull %.0f N (lever %.1f); pushed outward with %.2f N/mm: hoop stress %.1f MPa" % (
            lab, w, w * span ** 4 / (384 * E_AL * I_col), w * span * pry, pry, wo, wo * 141.0 / abs(A_c)))
# 3. the seat ring's section: twist (rolling) and out-of-plane waviness
parts = [("web", RING_R[1] - RING_R[0], WEB_T, 0.5 * (RING_R[0] + RING_R[1]), WEB_T / 2, 'h'),
         ("land step", LAND_R[1] - LAND_R[0], LAND_T - WEB_T, 0.5 * (LAND_R[0] + LAND_R[1]), WEB_T + (LAND_T - WEB_T) / 2, 'h'),
         ("wall", WALL_R[1] - WALL_R[0], Z_ROOF - z_web_top, 0.5 * (WALL_R[0] + WALL_R[1]), WEB_T + (Z_ROOF - z_web_top) / 2, 'v')]
top_part = ("top ring", TOP_R[1] - TOP_R[0], TOP_T, 0.5 * (TOP_R[0] + TOP_R[1]), WEB_T + (Z_ROOF - z_web_top) + TOP_T / 2, 'h')


def section_props(pp):
    A = sum(b * h for _, b, h, _, _, _ in pp)
    zc = sum(b * h * z for _, b, h, _, z, _ in pp) / A
    Ix = sum(b * h ** 3 / 12 + b * h * (z - zc) ** 2 for _, b, h, _, z, _ in pp)
    J = sum((max(b, h) * min(b, h) ** 3) / 3 for _, b, h, _, _, _ in pp)
    return A, zc, Ix, J


A_s, zc_s, Ix_s, J_s = section_props(parts)
A_t, zc_t, Ix_t, J_t = section_props(parts + [top_part])
Ix_flat = (RING_R[1] - RING_R[0]) * WEB_T ** 3 / 12
num("ring.section_Ix_seat_ring", Ix_s, "mm4", "bending out of the ring's plane; DOC 248; a flat 1.0 strip %.1f" % Ix_flat)
num("ring.section_torsion_J_seat_ring", J_s, "mm4", "open thin section: very soft in twist")
num("ring.section_Ix_with_top_ring", Ix_t, "mm4", "if the 12 screws make them act as one (upper bound)")
Gam = (zc_t and (WEB_T + (Z_ROOF - z_web_top)) ** 2 * ((RING_R[1] - RING_R[0]) ** 3 / 12) * (TOP_T * (TOP_R[1] - TOP_R[0]) ** 3 / 12) /
       ((RING_R[1] - RING_R[0]) ** 3 / 12 + TOP_T * (TOP_R[1] - TOP_R[0]) ** 3 / 12))
R_RING = 141.0
for nm, arm in zip(("10 in", "12.5 in"), (abs(SEAT_PANS[0] - D0.ri), abs(SEAT_PANS[3] - D0.ri))):
    m_t = W_LID * arm / (2 * pi * R_RING)
    num("ring.roll_edge_%s_pan" % nm, m_t * R_RING ** 2 / (E_AL * Ix_s) * (RING_R[1] - R_RING), "mm", "all round (axisymmetric) rolling under the lid's weight; DOC 0.004 / 0.009")


def wavy(n, EI, GJ, p0=1.0, R=R_RING):
    return p0 * R ** 4 / (n * n - 1) ** 2 * (1 / EI + 1 / (n * n * GJ))


p_w = W_LID / (2 * pi * R_RING)
num("ring.weight_as_a_line_load", p_w, "N/mm", "the whole lid, %.1f N, spread round the seat" % W_LID)
for lab, EI, GJ in (("seat ring alone", E_AL * Ix_s, G_AL * J_s), ("seat ring + top ring acting as one", E_AL * Ix_t, G_AL * J_t + E_AL * Gam * 4 / R_RING ** 2)):
    for n in (2, 3):
        c = wavy(n, EI, GJ)
        out("    %-36s waviness with %d waves: %.1f mm per N/mm of load amplitude; a 0.5 mm wave is flattened by %.4f N/mm = %.1f x the lid's weight" % (lab, n, c, 0.5 / c, 0.5 / c / p_w))
        N["ring.compliance_n%d_%s" % (n, lab)] = c
out("    (out-of-plane bending and twist of a ring, w0 = p0 R^4 / (n^2-1)^2 x (1/EI + 1/(n^2 GJ)); EST: the bosses and the glass are left out)")
# the glass itself as a spring: pinched-hemisphere benchmark scaled (delta = 4.04 P R^2 / (E t^3) for four alternating loads on a hemisphere);
# a cap of 55 degrees is stiffer (EST 2 to 5 times)
c_gl = 4.04 * R_OUT ** 2 / (70000.0 * T0 ** 3)
num("glass.edge_wave_compliance_hemisphere", c_gl, "mm/N", "EST upper bound; the 55 deg cap about %.3f to %.3f mm/N" % (c_gl / 5, c_gl / 2))
num("glass.sag_of_the_edge_under_the_lid_on_two_high_points", c_gl / 2 * W_LID / 4, "mm", "EST: 14 N cannot flatten an edge that is 0.5 to 1.0 out of flat")
# 4. M3 in 6061
As_m3 = 0.75 * pi * 3.0 * 6.0 * 0.7
num("m3.strip_load_6mm_in_6061", As_m3 * 207.0, "N", "EST: 6 mm engaged, 70 %% thread, shear 207 MPa; an A2-70 M3 screw breaks at about %.0f N" % (5.03 * 700))
# 5. the big thread
Hth = 0.866025 * THREAD_P
d2 = THREAD_D - 0.649519 * THREAD_P
d1 = THREAD_D - 1.082532 * THREAD_P
num("thread.pitch_diameter", d2, "mm", "M87.6 x 1.5 basic")
num("thread.minor_diameter_nut", d1, "mm", "DOC 85.976")
num("thread.root_diameter_hub", THREAD_D - 2 * 0.61343 * THREAD_P, "mm", "DOC 85.76")
play_max = 0.032 + 0.160 + 0.212 + 0.20
overlap_r = 0.625 * Hth - play_max / 2
for Le in (c0['engage'] - THREAD_P, e_worst - THREAD_P):
    As = pi * d2 * Le * 0.5 * (overlap_r / (0.625 * Hth))
    out("    thread, %.2f mm of full engagement: shear area %.0f mm2 (loosest fit), strips at about %.0f kN; the clamp load is under 1 kN" % (Le, As, As * 207 / 1000))
num("thread.radial_overlap_loosest", overlap_r, "mm", "of 0.81 basic")
out("    anodising on a 60 degree thread: the pitch diameter changes by 4 x the growth per face; growth = half the coating (EST 40 to 50 %):")
for c_an in (5, 10, 25):
    dpd = 4 * c_an / 2 / 1000
    out("      coating %2d micrometres: each part %.3f mm, both together %.3f mm; least clearance of 6g/6H (0.032) becomes %+.3f mm bare-cut, %+.3f mm with the two 0.10 allowances"
        % (c_an, dpd, 2 * dpd, 0.032 - 2 * dpd, 0.232 - 2 * dpd))
num("thread.largest_clearance_with_allowances", play_max, "mm", "on the pitch diameter, before anodising; %.3f after 10 micrometres" % (play_max - 0.04))
# 6. the hub's well on six ribs
rib_A = HUB_RIBS[1] * (HUB_RIBS[3] - HUB_RIBS[2])
for lab, F in (("sideways push on the cartridge, 50 N", 50.0), ("drum pressed down on the well's rim, 100 N", 100.0)):
    num("hub.rib_stress_%s" % lab, F / (2 * rib_A), "MPa", "carried by two of the six ribs (9.2 x 1.0 each)")
# 7. the 1.2 mm cone wall of the cap, as a flat ring plate clamped at the chimney side and loaded round its outer edge
def ring_plate(W, a=70.0, b=40.0, t=CAP_T, nu=0.33):
    D = E_AL * t ** 3 / (12 * (1 - nu * nu))
    K = W / (8 * pi * D)
    # psi = K r (2 ln r - 1) + C1 r / 2 + C2 / r ;  psi(b) = 0 ; M_r(a) = 0
    A_ = np.array([[b / 2, 1 / b], [(1 + nu) / 2, -(1 - nu) / a ** 2]])
    B_ = np.array([-K * b * (2 * log(b) - 1), -K * ((1 + nu) * 2 * log(a) + (1 - nu))])
    C1, C2 = np.linalg.solve(A_, B_)
    rs = np.linspace(b, a, 400)
    psi = K * rs * (2 * np.log(rs) - 1) + C1 * rs / 2 + C2 / rs
    defl = abs(float(np.sum(0.5 * (psi[1:] + psi[:-1]) * np.diff(rs))))
    Mb = D * abs(K * ((1 + nu) * 2 * log(b) + (1 - nu)) + C1 * (1 + nu) / 2 - C2 * (1 - nu) / b ** 2)
    return defl, 6 * Mb / t ** 2


for lab, W in (("pads at 18 N", 18.0), ("set down hard, 0.17 kg outboard at 50 g", 0.17 * a_stop), ("the same at 100 g", 2 * 0.17 * a_stop)):
    dfl, sg = ring_plate(W)
    num("cap.cone_wall_%s" % lab, dfl, "mm", "edge deflection; stress at the inner edge %.0f MPa (flat-plate estimate: the 8 deg cone is stiffer)" % sg)

# =====================================================================================================================
# J. HEAT (Part 1j)
# =====================================================================================================================
head("J. HEAT GROWTH, hot and cold (Part 1j)")
for lab, Tr, Tg in (("induction", 110, 95), ("gas, medium flame", 200, 150), ("gas, medium, upper bound", 245, 150), ("gas, high flame (not allowed)", 300, 210),
                    ("heating up fast: ring ahead of the glass", 150, 60), ("cooling: glass still hot", 60, 140), ("cold store", -20, -20)):
    dgap = D0.ro * (A_AL * (Tr - 20) - A_GLASS * (Tg - 20))
    ovl = (D0.ro * (1 + A_GLASS * (Tg - 20))) - (TOP_R[0] * (1 + A_AL * (Tr - 20)))
    ovl_small = (140.0 * (1 + A_GLASS * (Tg - 20))) - ((TOP_R[0] + 0.1) * (1 + A_AL * (Tr - 20)))
    out("    %-42s ring %4d C, glass edge %4d C: gland opens %+.2f mm; glass corner under the top ring %.2f mm (%.2f with the smallest glass and the ring at +0.1)" % (
        lab, Tr, Tg, dgap, ovl, ovl_small))
    N["heat.gland_opens_%s" % lab] = dgap
    N["heat.overlap_small_glass_%s" % lab] = ovl_small
out("    DOC: gland opens 0.20 / 0.43 / 0.58 / 0.69 mm")
for lab, Th, Tg in (("gas, fresh-air side 135 C, glass at the hole 115 C", 135, 115), ("fan off over a flame: hub 250, glass 150", 250, 150), ("cold store -20", -20, -20)):
    d_ = COLLAR_R[1] * A_AL * (Th - 20) - HOLE_R * A_GLASS * (Tg - 20)
    out("    hub and nut in the hole, %-48s radial clearance 1.00 -> %.2f mm (0.8 band: %.2f free)" % (lab, 1.0 - d_, 1.0 - d_ - 0.8 * (1 + A_SIL * (Th - 20))))
clampL = T0 + G1_SQ + G2_SQ
for dT in (80, 115):
    grow = (G1_SQ + G2_SQ) * A_SIL * dT + T0 * A_GLASS * dT - clampL * A_AL * dT
    num("heat.gaskets_grow_into_the_clamp_dT%d" % dT, grow, "mm", "silicone 280e-6/K against the aluminium span of %.2f mm; the clamp's own elastic squeeze is far smaller (Q6)" % clampL)
num("heat.cord_grows_dT100", CORD['d'] * A_SIL * 100, "mm", "on the basket cord's diameter: squeeze 0.20 -> %.2f" % (0.20 + CORD['d'] * A_SIL * 100))
num("heat.S1_strain_against_the_ring_at_200C", 100 * (A_SIL - A_AL) * 180, "%", "the bonded pan silicone wants to be this much longer than the aluminium: shear in the RTV film, harmless")
num("heat.tube_rubber_grows_at_150C", 100 * 3 * A_SIL * 130, "%", "by volume: %.1f mm2 more rubber in the gland section" % (TUBE_RUBBER * 3 * A_SIL * 130))

# =====================================================================================================================
# Q. THE LEAD'S QUESTIONS: the extra numbers (Part 4)
# =====================================================================================================================
head("Q3. THE SEAT ON A PAN: what 14 N can and cannot flatten")
E_SIL60 = 3.6
for wp in (3.0, 6.0):
    S = wp / (2 * S1_T)
    Ec = 4 / 3 * E_SIL60 * (1 + S * S)
    k_line = Ec * wp / S1_T
    num("pan.S1_stiffness_under_a_%.0f_mm_rim" % wp, k_line, "N/mm2", "per mm of rim and per mm of squeeze (60 A sheet between the pan and the ring)")
    num("pan.S1_squeeze_under_the_whole_lid_%.0f_mm_rim" % wp, W_LID / (k_line * 2 * pi * 149.0), "mm", "12 in pan, perfectly flat seat: the silicone sheet does not conform")
P_DOME = 23.8          # Pa below the room inside the dome at Medium (analysis/cfd/fix/fix_final.md: "dome air at -23.8 Pa"; its seated rim seeps 0.10 L/s,
                       # and its "leaky seat" case takes 1.5 L/s at the seat: the air-wash then fails its criterion)
for gap_avg in (0.028, 0.10, 0.25, 0.50, 0.75):
    A_leak = gap_avg * 2 * pi * 149.0 * 1e-6
    Nf = 3.9e-3
    for _ in range(60):
        dp = P_DOME * (Nf / 3.9e-3) ** 2
        Lk = 0.6 * A_leak * sqrt(2 * dp / 1.15)
        Nf = 0.5 * Nf + 0.5 * (4.0e-3 - Lk)
    num("pan.rim_leak_at_mean_gap_%.3f" % gap_avg, 1000 * Lk, "L/s", "EST: of the fan's 4.0 L/s; the nozzle then gets %.2f L/s (simulations: 0.10 L/s seated; 1.5 L/s is their failing 'leaky seat')" % (1000 * Nf))

head("Q4. THE GLASS ON ITS INNER CORNER")


def hertz_line(q, rho, E=E_SIL60, nu=0.5):
    b = sqrt(4 * q * rho * (1 - nu * nu) / (pi * E))
    return b, 2 * q / (pi * b)


L_S2 = 2 * pi * D0.ri
q_w = (M_LID - 0.33) * 9.81 / L_S2
num("corner.line_load_from_the_weight", q_w, "N/mm", "glass, hub, cartridge, drum and head on the seat gasket, all round")
if "gland|nominal|0.0" in FE:
    qs = [FE[k]['f_glass_down'] for k in FE if k.startswith("gland|") and not k.endswith("|1.0")]
    q_tube_lo, q_tube_hi = min(qs) * 0.82, max(qs) * 1.84
else:
    q_tube_lo, q_tube_hi = 0.1, 0.5
num("corner.line_load_from_the_tube_low", q_tube_lo, "N/mm", "50 A, the least of the computed sections")
num("corner.line_load_from_the_tube_high", q_tube_hi, "N/mm", "70 A, the most")
for lab, q in (("static, low", q_w + q_tube_lo), ("static, high", q_w + q_tube_hi)):
    for rho in (0.3, 0.75):
        b, p0 = hertz_line(q, rho)
        out("    %-14s %.2f N/mm on an arris of radius %.2f: contact %.2f mm wide, peak pressure %.2f MPa" % (lab, q, rho, 2 * b, p0))
num("corner.bending_stress_in_the_edge_static", 6 * (q_tube_hi * 3.5) / T0 ** 2, "MPa", "tube force on the outer face about 3.5 mm from the reaction: negligible")
# hard set-down: 1.45 kg from 20 mm; springs: S1 under the pan rim (series) and the S2 line contact
E_drop = M_LID * 9.81 * 20.0                               # N mm
k1 = 4 / 3 * E_SIL60 * (1 + (4.0 / (2 * S1_T)) ** 2) * 4.0 / S1_T * 2 * pi * 149.0        # 4 mm wide rim, 12 in pan
k2 = 1.3 * E_SIL60 / (1 - 0.25) * L_S2                    # line contact on a layer: about 1.3 E* per unit length (EST)
for lab, kk in (("contact all round", 1 / (1 / k1 + 1 / k2)), ("contact on three places of 40 mm (a seat that is not flat)", 1 / (1 / (k1 * 120 / (2 * pi * 149)) + 1 / (k2 * 120 / L_S2)))):
    x = sqrt(2 * E_drop / kk)
    F = kk * x
    out("    set-down, %-58s stiffness %.0f N/mm, stop in %.2f mm, peak force %.0f N = %.0f g" % (lab, kk, x, F, F / W_LID))
    share = F * (M_LID - 0.33) / M_LID
    Lc = L_S2 if "all round" in lab else 120.0
    b, p0 = hertz_line(share / Lc, 0.75)
    out("        through the seat gasket: %.1f N/mm; arris radius 0.75: contact %.2f mm wide, peak pressure %.1f MPa%s" % (
        share / Lc, 2 * b, p0, "" if 2 * b < S2_T else " (wider than the 1.6 mm sheet is thick: the sheet bottoms, pressure higher)"))
    N["setdown.peak_force_%s" % lab[:12]] = F
num("corner.one_hand_level_hold_edge_moment", W_LID * 150.0 / 100.0, "N mm/mm", "2.1 N m carried into the glass edge over about 100 mm")
for t_ in (3.0, 4.0):
    num("corner.one_hand_level_hold_glass_bending_t%.1f" % t_, 6 * (W_LID * 150.0 / 100.0) / t_ ** 2, "MPa", "EST; tempered edge: design value about 50 MPa, breaks above about 120")
num("land.cone_instead_of_flat_height_change_per_mm_of_diameter", 0.5 * (tan(D0.th) + tan(pi / 2 - D0.th)), "mm", "a land cut to the edge face's 35 deg; the flat land: %.2f" % (0.5 * tan(D0.th)))

head("Q5. CAN THE DOME LEAVE THE RIM?")
for lab, od_, ring_id, Tr, Tg in (("nominal, cold", 281.0, 279.2, 20, 20), ("smallest glass, ring +0.2, cold", 280.0, 279.4, 20, 20),
                                  ("smallest glass, induction", 280.0, 279.4, 110, 95), ("smallest glass, gas medium", 280.0, 279.4, 200, 150),
                                  ("smallest glass, gas upper bound", 280.0, 279.4, 245, 150), ("nominal glass, gas upper bound", 281.0, 279.2, 245, 150)):
    g_ = od_ * (1 + A_GLASS * (Tg - 20))
    r_ = ring_id * (1 + A_AL * (Tr - 20))
    num("captive.%s" % lab, g_ - r_, "mm", "glass diameter minus the top ring's bore: %s" % ("a round disc cannot pass a smaller round hole: captive by metal" if g_ > r_ else "NOT captive by metal: only the tube holds the rim on the glass"))
num("captive.rise_before_glass_meets_the_ring_edge", g0['gap_up'] / cos(D0.th), "mm", "tube missing: the glass lifts this far, then bears on the ring's inner edge (metal on glass)")
num("captive.sideways_room_without_the_tube", g0['gap_low'], "mm", "glass corner to the wall (metal)")
num("captive.top_ring_span_with_one_screw_out", 2 * span, "mm", "sag there grows 16-fold: about %.1f mm with the 60 A nominal load" % (16 * N.get("topring.sag_nominal_60 A", 0.045)))

head("Q6. THE CLAMP NUT: which way the bayonets turn it, what holds it, what a hand can do")
lead = atan(THREAD_P / (pi * d2))
out("  Right-hand thread, nut screwed on from below: it tightens when turned clockwise SEEN FROM BELOW = counter-clockwise seen from above = + in the document's angles.")
out("  Cartridge (acts on the nut): lock = +20 deg (entry at 25, locked at 45; 'clockwise seen from below')  -> a lock turn pushed against its stop TIGHTENS the nut;")
out("                               unlock = -20 deg -> an unlock turn against a sticking bayonet or against the entry stop LOOSENS the nut.")
out("  Drum (acts on the hub, CAD V4 hooks: lock = -30 deg, the hook's leg stops on the lug; unlock = +30 deg):")
out("                               hub turned - against the nut = nut turned + against the hub -> a lock turn against its stop TIGHTENS;")
out("                               hub turned + -> an unlock turn against a sticking bayonet LOOSENS.  So with a right-hand thread both unlock turns loosen.")
for lab, wid, thk, r0_, r1_ in (("G1 (1.6 mm, r 46.3 to 54)", G1_R[1] - G1_R[0], G1_SQ, *G1_R), ("G2 (0.8 mm, r 46.3 to 62)", G2_R[1] - G2_R[0], G2_SQ, *G2_R)):
    S = wid / (2 * thk)
    A_ = pi * (r1_ ** 2 - r0_ ** 2)
    k_slip, k_stick = 4 / 3 * E_SIL60 * A_ / thk, min(4 / 3 * E_SIL60 * (1 + S * S), 300.0) * A_ / thk
    out("    %-28s shape factor %.1f: stiffness %.0f N/mm if the rubber can slide on its faces, %.0f N/mm if it cannot" % (lab, S, k_slip, k_stick))
    N["gasket.k_slip_" + lab[:2]] = k_slip
    N["gasket.k_stick_" + lab[:2]] = k_stick
k_lo = 1 / (1 / N["gasket.k_slip_G1"] + 1 / N["gasket.k_slip_G2"])
k_hi = 1 / (1 / N["gasket.k_stick_G1"] + 1 / N["gasket.k_stick_G2"])
num("clamp.stiffness_low", k_lo, "N/mm", "both gaskets in series, sliding faces")
num("clamp.stiffness_high", k_hi, "N/mm", "faces that cannot slide")
num("clamp.force_for_a_true_quarter_turn", k_lo * 0.25 * THREAD_P, "N", "0.375 mm of squeeze on flat, even gaskets: not reachable by hand (document: 'a further quarter turn')")
r_g1, r_g2 = 0.5 * sum(G1_R), 0.5 * sum(G2_R)
thr = lambda mu_t, sign: d2 / 2 * (mu_t / cos(radians(30.0)) + sign * tan(lead))       # noqa: E731  torque arm of the thread, mm
out("  torque = clamp force x (thread arm + friction radius under the nut).  The nut turns on G2 (silicone): that friction dominates.")
for lab, mu_t, mu_b in (("thread greased 0.15, G2 dry on the nut 0.8", 0.15, 0.8), ("thread 0.15, nut face 0.5", 0.15, 0.5), ("thread dry anodised 0.3, nut face 0.5", 0.3, 0.5),
                        ("everything greasy 0.12 / 0.2", 0.12, 0.2), ("the document's 'nut factor 0.2'", None, None)):
    if mu_t is None:
        arm_t, arm_l = 0.2 * THREAD_D, 0.2 * THREAD_D * 0.8
    else:
        arm_t, arm_l = thr(mu_t, +1) + mu_b * r_g2, thr(mu_t, -1) + mu_b * r_g2
    F4 = 4000.0 / arm_t
    out("    %-44s 4 N m gives %4.0f N of clamp (%.3f MPa on G1, elastic squeeze %.3f to %.3f mm); loosening torque while fresh %.1f N m" % (
        lab, F4, F4 / (pi * (G1_R[1] ** 2 - G1_R[0] ** 2)), F4 / k_hi, F4 / k_lo, F4 * arm_l / 1000))
    N["clamp.F_at_4Nm_" + lab[:20]] = F4
grow = N["heat.gaskets_grow_into_the_clamp_dT115"]
num("clamp.thermal_mismatch_against_elastic_squeeze", grow / (N["clamp.F_at_4Nm_thread 0.15, nut fac"] / k_lo), "x",
    "hot, the gaskets grow %.3f mm into a joint whose whole elastic squeeze is %.3f mm or less: they creep, and cold again the preload is gone" % (grow, N["clamp.F_at_4Nm_thread 0.15, nut fac"] / k_lo))
for lab, F in (("fresh, 115 N", 115.0), ("relaxed to a third", 38.0), ("preload gone, weight of hub, cartridge, drum and head only (5.4 N)", 5.4)):
    for mu in (0.6, 0.2):
        t_nut = F * (thr(0.15, -1) + mu * r_g2) / 1000
        t_hub = F * (thr(0.15, -1) + mu * r_g1) / 1000
        t_both = F * mu * (r_g1 + r_g2) / 1000
        out("    %-66s friction %.1f: nut loosens at %.2f N m (through the cartridge), hub unscrews at %.2f N m (through the drum), hub and nut spin together in the hole at %.2f N m"
            % (lab, mu, t_nut, t_hub, t_both))
for lab, D_, Fg, mu in (("drum dia 123, dry hand", 123.0, 250.0, 0.45), ("drum dia 123, strong grip", 123.0, 400.0, 0.5), ("grip head dia 80", 80.0, 300.0, 0.5),
                        ("basket dia 147 from below, greasy", 147.0, 150.0, 0.25), ("basket dia 147, dry or gloved", 147.0, 250.0, 0.5)):
    num("hand.torque_%s" % lab, mu * Fg * D_ / 2 / 1000, "N m", "EST: grip force %.0f N x friction %.2f x radius" % (Fg, mu))
out("  -> a hand reaches 3 to 12 N m; the fresh joint resists 1.6 to 4 N m and the relaxed joint almost nothing: the nut needs a positive lock.")
# the lock that fits: three dog-point set screws in lumps on the nut's inner edge, into notches in the hub sleeve's end
T_LOCK = 12000.0
F_dog = T_LOCK / 42.9
num("lock.force_on_one_dog_point_at_12_N_m", F_dog, "N", "M3 dog point dia 2.0 at r 42.9 in a notch of the sleeve's end")
num("lock.bearing_on_the_notch_wall", F_dog / (2.0 * 1.0), "MPa", "dog 1.0 mm deep in the notch; 6061-T6 bearing yield about 380")
num("lock.screw_bending", F_dog * 1.2 / (pi * 2.4 ** 3 / 32), "MPa", "M3 core dia 2.4, load 1.2 mm above the lump; A2-70 yield 450")
num("lock.sleeve_end_wall", THREAD_D / 2 - SLEEVE_R_IN, "mm", "r 42.0 to 43.8: wide enough for a dia 2.0 dog at r 42.9 (0.9 of it is thread: stop the thread 1.5 short)")
num("lock.vernier_step", 12.0 / 3, "deg", "30 notches at 12 deg, three screws 4 deg out of step: %.3f mm of nut travel per step" % (THREAD_P * 4 / 360))
num("lock.gap_lump_to_sleeve_end_3.0", c0['spoke_gap'], "mm", "and %.2f at 4.2 mm glass: M3 x 6 dog-point reaches both" % TOL["4.2 mm"]['spoke_gap'])
num("lock.slot_inlet_lost_to_three_lumps", 3 * (6.0 - 2.0) * 2.5 / 100, "cm2", "of 17.0 if the lumps sit on the spokes")
# a spring that keeps a preload: one ring of the 3 x 2 tube beside a narrower G1
if "plates|3x2|flat|0.0" in FE:
    for sq in (1.3, 1.5):
        f = interp(FE["plates|3x2|flat|0.0"], sq) * 1.2 * 2 * pi * 48.0
        num("spring.tube_ring_under_the_hub_flange_squeeze_%.1f" % sq, f, "N", "3 x 2 tube, 60 A, one turn at r 48 (r 49.8 on the corrected drawing, see below) beside a narrowed G1; travel left about %.1f mm" % (1.9 - sq))
# The corrected glass drawing (r3, 06:18) puts the hole's 92.0 at the INNER face, as finding A-01 asked.  The hole is then larger at the TOP face,
# and the flat glass under the hub's flange (r 46.0 to 54.0) starts further out: the spring ring's place must follow.
sl_h = asin(46.0 / (D0.R - T0)) if hasattr(D0, 'R') else radians(15.512)
for lab, t_, hole, arr in (("3.0 mm, hole 92.0, arris 0.5", 3.0, 92.0, 0.5), ("3.2 mm, hole 92.25, arris 0.75", 3.2, 92.25, 0.75), ("4.2 mm, hole 92.5, arris 1.0", 4.2, 92.5, 1.0)):
    r_top = hole / 2 + t_ * sin(sl_h)
    flat0 = r_top + arr
    num("flange_land.%s" % lab, 54.0 - flat0, "mm", "hole at the top face dia %.2f; flat glass from r %.2f to the flange's edge r 54.0" % (2 * r_top, flat0))
flat_worst = 92.5 / 2 + 4.2 * sin(sl_h) + 1.0
num("flange_land.spring_ring_centre_r", flat_worst + 0.3 + 1.0, "mm", "so that the tube's 2 mm wide footprint starts 0.3 outside the worst arris; squeezed it is 3.8 to 4.0 wide (r %.1f to %.1f)" % (
    flat_worst + 1.3 - 2.0, flat_worst + 1.3 + 2.0))
num("flange_land.G1_width_left", 54.0 - (flat_worst + 1.3 + 2.0 + 0.2), "mm", "G1 as the hard stop outside the tube, to r 54.0; bearing %.2f MPa at 230 N" % (230.0 / (2 * pi * 53.0 * (54.0 - (flat_worst + 1.3 + 2.0 + 0.2)))))

head("Q7. COMPRESSION SET: what is left after 100 hours hot")
out("  Typical compression set of general-purpose silicone rubber (ASTM D395 B, 25 % squeeze), from makers' data sheets as remembered (UNCONFIRMED for the bought tube and cord):")
out("    22 h at 175 C: 10 to 30 % (post-cured grades), 40 to 60 % (cheap or not post-cured tubing);  70 h at 150 C: 15 to 35 %;  22 h at 100 C: 5 to 10 %.")
CS = {"about 96 C (induction rim)": (0.05, 0.15), "131 to 138 C (gas, fresh-air side)": (0.12, 0.35), "137 C (gas, edge tube)": (0.12, 0.35), "172 C (gas, exhaust side)": (0.25, 0.60)}
RELAX = (0.05, 0.15)          # physical stress relaxation on top of the set (EST)
for lab, (lo, hi) in CS.items():
    out("    100 h at %-34s set %2.0f to %2.0f %% of the squeeze; force left about %2.0f to %2.0f %%" % (lab, 100 * lo, 100 * hi, 100 * (1 - hi - RELAX[1]), 100 * (1 - lo - RELAX[0])))
if "gland|nominal|0.0" in FE:
    for key, lab in (("gland|nominal|0.0", "nominal, tube down"), ("gland|nominal|0.6", "nominal, tube up"), ("gland|loosest: dia -1, 3.0, edge -0.5|0.0", "loosest, tube down"),
                     ("gland|hot upper bound, loosest glass: ring 245, glass 150|0.0", "loosest and hottest")):
        if key in FE:
            f = FE[key]['f_glass_down'] * 1.2 * 2 * pi * 139.5
            out("    edge tube, %-22s glass held down with %4.0f N new (60 A); after 100 h on gas %3.0f to %3.0f N; the rim weighs 3.2 N" % (lab, f, f * (1 - 0.35 - 0.15), f * (1 - 0.12 - 0.05)))
if "pad.force_60A_at_0.70" in N:
    f = N["pad.force_60A_at_0.70"]
    out("    nozzle pads, locked (0.7 squeeze): %.1f N new; after 100 h on gas %.1f to %.1f N; the ring weighs 0.07 N.  Their free height falls by %.2f to %.2f mm: that much less reach upward"
        % (f, f * (1 - 0.35 - 0.15), f * (1 - 0.12 - 0.05), 0.12 * 0.7, 0.35 * 0.7))
out("    basket cord: squeezed 0.20 mm on the plain wall; a set of 35 % leaves 0.13 mm; over the bead 0.53 instead of 0.60 mm: it still clicks")
out("    G1 and G2: flat gaskets have no travel to lose (elastic squeeze 0.002 to 0.04 mm): any set, and the heat growth of 0.04 to 0.06 mm, takes the whole preload (Q6)")

head("Q8. ANODISED ALUMINIUM ON ANODISED ALUMINIUM")
out("  growth per face = about half the coating: 5 um coating -> 2.5 um; 10 -> 5; 25 (hard) -> 12.5.  On a diameter: twice that; on a 60 deg thread's pitch diameter: four times.")
# (name, least clearance, largest clearance, loss of clearance in mm per micrometre of coating, use)
FITS = [("thread M87.6 x 1.5, hub in nut (both anodised)", 0.032 + 0.20, play_max, 0.004, "slides when assembled, then clamped"),
        ("chimney dia 70.5 f8 in well dia 70.9 H9 (both)", 0.40 + 0.030, 0.40 + 0.074 + 0.076, 0.002, "slides 20 mm in and turns 20 deg, light load"),
        ("chimney in the nut's bayonet ring, dia 70.5 in 71.0 (both)", 0.50, 0.50 + 0.076, 0.002, "may touch on one side, light"),
        ("basket bore dia 147.3 on cap skirt dia 146.4 (both)", 0.90, 1.00, 0.002, "never meant to touch"),
        ("basket bead dia 146.5 over cap skirt dia 146.4 (both)", 0.10 - 0.10, 0.10 + 0.30, 0.002, "passes at every fitting of the basket"),
        ("frame dia 140.6 in skirt bore dia 142.0 (both)", 1.40, 1.50, 0.002, "silicone band between"),
        ("plastic nozzle ring bore 137.8 on land dia 137.6 (land only)", 0.20, 0.26, 0.001, "floats"),
        ("M3 6H tapped holes with bought 6g screws (hole only)", 0.020, 0.150, 0.002, "seat ring bosses"),
        ("dia 2 H7 holes with m6 pins (hole only)", -0.008, 0.008, 0.001, "ear pins")]
for nme, cmin, cmax, loss, use in FITS:
    row = ["%2d um: %+.3f" % (c, cmin - loss * c) for c in (5, 10, 25)]
    out("    %-60s clearance on diameter %+.3f to %+.3f; least after anodising %s   (%s)" % (nme, cmin, cmax, "; ".join(row), use))
out("  heat: both parts aluminium, so a fit only changes if the two parts differ in temperature:")
for nme, D_, dT in (("chimney (exhaust side, 172 C) in the hub's well (fresh air, 131 C), gas", 70.5, 41), ("the same on induction: chimney 100 C, well 40 C", 70.5, 60),
                    ("cap skirt (130 C) inside the basket (200 C): the basket is outside, it loosens", 146.4, -70)):
    out("    %-78s inner part grows %+.3f mm more on the diameter" % (nme, D_ * A_AL * dT))

head("Q1 / Q2. EARS AND MAGNETS")
out("  ear as machined on the chimney (2.0 wide, 1.3 high, 1.1 proud) under the set-down load of 76 N: shear %.0f MPa, bending %.0f MPa (6061-T6 yield 276)"
    % (76.4 / (2.0 * 1.3), 76.4 * 0.7 / (2.0 * 1.3 ** 2 / 6)))
out("  ear under the pads and the weight (7 N on three ears, 2.4 N each on about 2 x 0.85 mm): %.1f MPa of contact pressure: far below what cracks an anodised film" % (2.4 / (2.0 * 0.85)))
num("ears.slot_stack_with_1.3_ears", 0.9 + 1.6 + 1.0, "mm", "floor web 0.9 + slot 1.6 + roof web 1.0 = ring z -12.0 to -8.5: 1.0 mm under the well instead of 0.5")
r_pocket_max = CHIM_R[0] - MAG['d'] / 2 - 0.035
num("magnet.largest_radius_for_a_pocket_milled_from_below", r_pocket_max, "mm", "the cutter must pass up the dia 67.5 bore: pocket tangent to the bore wall")
num("magnet.tool_reach_from_below", MAG['boss_z'][0] - CHIM_Z[0] + MAG['pocket_depth'], "mm", "dia 3 end mill, %.1f x its diameter" % ((MAG['boss_z'][0] - CHIM_Z[0] + MAG['pocket_depth']) / 3.0))
num("magnet.roof_left_over_a_pocket_from_below", MAG['boss_z'][1] - MAG['boss_z'][0] - MAG['pocket_depth'], "mm", "boss 2.0 high, pocket 1.7: the magnet face is then at z %.2f" % (MAG['boss_z'][1] - 0.3))

# =====================================================================================================================
# K. THE BASKET'S HOLD ON THE CORD, THE FRAME'S BAND, THE CARBON'S WRAP (found while checking 7.5 and 4.7)
# =====================================================================================================================
head("K. BASKET CORD, FRAME BAND, CARBON WRAP")


def lindley(e, d, E):
    """Load per mm of an O-ring cord of diameter d squeezed by the fraction e between flat faces (Lindley 1967)."""
    return E * d * (1.25 * e ** 1.5 + 50.0 * e ** 6)


cord_ro = CORD['groove_bottom_d'] / 2 + CORD['d']
sq_wall = cord_ro - BASKET['r_in']
sq_bead = cord_ro - (BASKET['r_in'] - BASKET['bead_h'])
L_CORD = 2 * pi * (CORD['groove_bottom_d'] / 2 + CORD['d'] / 2)
num("basket.cord_squeeze_on_the_wall", sq_wall, "mm", "DOC 0.20 (0.07 to 0.33)")
num("basket.cord_squeeze_over_the_bead", sq_bead, "mm", "DOC 0.60 (0.42 to 0.78)")
num("basket.cord_length", L_CORD, "mm", "DOC 458")
if "cord|2" in FE:
    out("  check of Lindley's formula against the section model (cord dia 2.0, mu = 1 MPa so E = 3 MPa, plane strain):")
    for r in FE["cord|2"]:
        out("    squeeze %.1f mm: model %.3f N/mm, Lindley %.3f N/mm" % (r['squeeze'], r['force'], lindley(r['squeeze'] / 2.0, 2.0, 3.0)))
for lab, E in (("60 A", 3.6), ("70 A", 5.5)):
    q_wall, q_mid, q_top = lindley(sq_wall / 2, 2.0, E), lindley((sq_wall + sq_bead) / 4, 2.0, E), lindley(sq_bead / 2, 2.0, E)
    slide = [mu * q_wall * L_CORD for mu in (0.2, 0.6)]
    snap = [q_mid * L_CORD * tan(radians(45.0) + atan(mu)) for mu in (0.2, 0.6)]
    out("    cord %s: %.2f N/mm on the plain wall (%.0f N all round), %.2f N/mm half-way up the bead's flank, %.2f N/mm on its crest (%.0f N all round)" % (
        lab, q_wall, q_wall * L_CORD, q_mid, q_top, q_top * L_CORD))
    out("             to slide the basket on the plain wall: %.0f to %.0f N (friction 0.2 to 0.6); to pass the bead: %.0f to %.0f N.  DOC: 'light drag', pull-off 35 N, 'a pull of 2 to 5 kg'" % (
        slide[0], slide[1], snap[0], snap[1]))
    N["basket.snap_force_low_%s" % lab] = snap[0]
    arcs = 30.0
    out("             with the bead on three arcs of 10 mm only and no squeeze on the plain wall: %.0f to %.0f N" % (snap[0] * arcs / L_CORD, snap[1] * arcs / L_CORD))
if N["basket.snap_force_low_60 A"] > 100.0:
    flag('M', "basket on the cord (M-K01, M-C01, S5)", "a solid 2 mm cord squeezed all round is far stiffer than the document's 0.9 N/mm per mm: %.0f N of radial force on the plain wall and "
         "%.0f N or more to push the bead past it (document: 35 N). The basket cannot be put on or pulled off by hand" % (lindley(sq_wall / 2, 2.0, 3.6) * L_CORD, N["basket.snap_force_low_60 A"]))
num("basket.bead_to_skirt_radial_clearance", (BASKET['r_in'] - BASKET['bead_h']) - SKIRT_R[1], "mm", "aluminium bead over the aluminium skirt at every fitting; skirt dia 146.4 has no tolerance in 4.5")
num("basket.key_to_bore_clearance", BASKET['r_in'] - KEY['r'], "mm", "the keys (to r 73.55) do not reach the basket's wall: they engage only the bead")
num("basket.key_engagement_radial", KEY['r'] - (BASKET['r_in'] - BASKET['bead_h']), "mm", "x %.1f mm axial (bead z -24.2..-23.2 against key z -24.0..-22.0)" % (BASKET['bead_z'][1] - KEY['z'][0]))
for T_ in (0.5, 5.0):
    f_key = T_ * 1000 / 73.4 / 3
    num("basket.key_bearing_at_%.1f_N_m" % T_, f_key / ((KEY['r'] - (BASKET['r_in'] - BASKET['bead_h'])) * (BASKET['bead_z'][1] - KEY['z'][0])), "MPa", "three keys; 6061-T6 bearing yield about 380")
gap_band = SKIRT_R[0] - FRAME['wall_r'][1]
num("frame.gap_to_the_skirt_bore", gap_band, "mm", "band 0.8 (+-0.08)")
num("frame.band_squeeze_in_its_0.2_groove", FRAME['band_t'] - (gap_band + FRAME['groove_depth']), "mm", "negative = loose: the groove of 4.7 takes the squeeze away (the document's script leaves the groove out: +0.10)")
S_b = 5.0 / (2 * 0.8)
p_band = 4 / 3 * E_SIL60 * (1 + S_b ** 2) * (0.1 / 0.8)
num("frame.band_pressure_at_0.1_squeeze", p_band, "MPa", "a 5 x 0.8 band squeezed 0.1 between two walls (shape factor %.1f): %.0f N all round, %.0f N to push the frame in (friction 0.3)" % (
    S_b, p_band * 5 * 441, 0.3 * p_band * 5 * 441))
num("carbon.wrap_fit", 33.0 + 0.8 - CHIM_R[0], "mm", "radial interference of the dia 66 plug with its 0.8 wrap in the dia 67.5 bore; a hand-cored plug is +-0.5: fit by trimming")
flag('m', "frame band G7 and carbon wrap G8", "a flat silicone band squeezed between two rigid walls is not a spring: 0.1 mm of squeeze needs %.0f N all round; with the 0.2 groove the band is loose by 0.1. "
     "Design both as slip fits and hold the frame and the plug by something else (the basket's ledge holds the frame already)" % (p_band * 5 * 441))

# =====================================================================================================================
# M. MANUFACTURE: numbers used in Part 2 of the report
# =====================================================================================================================
head("M. MANUFACTURE NUMBERS (Part 2)")
num("hub.neck_wall_at_the_thread_relief_groove", 85.4 / 2 - (45.0 - sqrt(9.0 - (1.5 - 0.7) ** 2)), "mm", "groove dia 85.4 at z 1.5 against the R3 mouth of the annulus (centre r 45.0, z 0.7): under 0.8")
num("hub.neck_wall_at_the_groove_bottom", 85.4 / 2 - SLEEVE_R_IN, "mm", "at z 0.5")
num("hub.annulus_slot_depth_over_width", (HUB_TOP_Z - WELL_Z_BOT) / (SLEEVE_R_IN - WELL_R[1]), "", "5.4 wide, 11.2 deep: an easy milling ratio")
num("hub.rib_height_over_thickness", (HUB_RIBS[3] - HUB_RIBS[2]) / HUB_RIBS[1], "", "ribs held at both ends")
num("hub.space_under_the_lugs", LUG['z'][0] - (zf(54.0) + HUB_RIM_T), "mm", "at r 54: an undercut seen from above; turned as a groove from outside before the lugs are milled")
num("seat.wall_height_over_thickness", (Z_ROOF - z_web_top) / (WALL_R[1] - WALL_R[0]), "", "1.2 x 8.7 wall, dia 288")
num("seat.web_width_over_thickness", (RING_R[1] - RING_R[0]) / WEB_T, "", "41.5 wide, 1.0 thick, dia 329")
num("frame.comb_bar_length", 2 * sqrt(69.2 ** 2 - 30.0 ** 2), "mm", "1.4 x 2.0 bars across the opening: slender")
num("nut.lip_edge", 0.4, "mm", "at dia 124: under the 0.8 minimum")
num("ring.rib_height", float(rib_h), "mm", "PEEK ribs 1.5 wide on a section 1.3 thick")
num("cap.chimney_height_over_wall", (CHIM_Z[1] - CHIM_Z[0]) / (CHIM_R[1] - CHIM_R[0]), "", "1.5 wall, 22 tall, dia 70.5")
# the spanner M-X06 on the nut: does a flat plate 140 x 140 with a 130 mm handle fit inside the dome at the posts?
z_plate = -10.0
r_free = sqrt((R_OUT - T0) ** 2 - (z_plate - ZC) ** 2)
num("spanner.dome_inner_radius_at_the_posts", r_free, "mm", "at z -10 (posts span z -9.4 to -14.8 at r 58)")
num("spanner.plate_half_diagonal", 70.0 * sqrt(2.0), "mm", "plate 140 x 140; its handle reaches r 200")
if 70.0 * sqrt(2.0) > r_free:
    flag('M', "spanner M-X06 on the nut", "a flat plate 140 x 140 with a radial 130 mm handle cannot lie on the nut's posts: at their height the glass is at r %.0f. "
         "The nut cannot be tightened with the tool as drawn" % r_free)
num("spanner.post_bending_at_10_N_m", (10000.0 / 58.0 / 6) * 3.0 / (pi * 3.0 ** 3 / 32), "MPa", "six dia 3 posts, load 3 mm from the root")
# tube joint on a solid plug
num("tube.joint_plug_extra_force", lindley(0.29, 6.0, E_SIL60) * 20.0, "N", "a 20 mm plug of 4 mm cord makes the tube solid there: local load on the top ring (EST)")
num("tube.joint_plug_ring_lift", lindley(0.29, 6.0, E_SIL60) * 20.0 * span ** 3 / (192 * E_AL * I_top), "mm", "if the joint lies between two screws")

head("P3. WHICH MACHINED DIMENSIONS FOLLOW THE SPHERE (Part 3)")
out("  if a factory offers its own mould (another radius, same dia 281 and 3.0 mm), these dimensions of our parts change:")
out("  %-10s %9s %9s %12s %12s %10s %10s %10s" % ("outer R", "C", "edge", "hub flange", "nut face", "rib sphere", "slot at 74", "roof above"))
out("  %-10s %9s %9s %12s %12s %10s %10s %10s" % ("", "(height)", "slope", "cone", "cone", "radius", "(cap as is)", "corner"))
for Rr in (160.0, 165.0, 172.0, 180.0, 190.0):
    d = Dome(R=Rr)
    fl = degrees(atan((d.z_out(46.0) - d.z_out(54.0)) / 8.0))
    nf = degrees(atan((d.z_in(46.0) - d.z_in(62.0)) / 16.0))
    slot74 = d.z_in(74.0) - d.z_in(54.0) + (D0.z_in(54.0) - cap_floor(74.0))      # cartridge hangs from the nut's seat (r 54)
    out("  %-10.0f %9.2f %8.2f° %11.2f° %11.2f° %10.1f %10.2f %10.2f" % (Rr, d.H, degrees(d.th), fl, nf, Rr - T0, slot74, 5.2))
out("  (hub flange underside 16.9 deg and nut top face 18.6 deg are cut for R 172; the nozzle ring's rib tops lie on R 169; the seat ring's wall height 8.48 and the")
out("   top ring's bore 279.2 follow the edge's slope and C; the cap's cone sets the slot height 4.10 at r 74 only on R 169)")

# =====================================================================================================================
# Z. COMPARISON WITH THE AUTHOR'S NUMBERS (read only now; the values of P1_r2_lid_numbers.json as it was at 04:25, see AUTHOR_JSON)
# =====================================================================================================================
head("Z. MY NUMBERS AGAINST THE AUTHOR'S, as checked: file of 28 November 04:25 (differences over 1 % or 0.05 mm are marked)")
if os.path.exists(AUTHOR_JSON):
    AU = json.load(open(AUTHOR_JSON))["NUM"]
    tol_au = {r[0]: r for r in AU.get("tol.table", [])}
    PAIRS = [("dome.zc", "glass.zc", "mm"), ("dome.edge_slope_deg", "glass.edge_theta", "deg"), ("dome.outer_corner_z", "glass.outer_corner_z", "mm"),
             ("dome.inner_corner_r", "glass.inner_corner_r", "mm"), ("dome.inner_corner_z", "glass.inner_corner_z", "mm"),
             ("dome.sagitta_outer_surface_over_outer_corners", "glass.full_cap_height", "mm"), ("dome.slope_at_hole_deg", "glass.slope_at_hole", "deg"),
             ("dome.square_edge_at_dia280_inner_corner_z", "glass.V4_real_edge_inner_corner_z", "mm"),
             ("dome.mass_t3.0", "glass.mass_t3.0", "g"), ("dome.mass_t3.2", "glass.mass_t3.2", "g"), ("dome.mass_t4.0", "glass.mass_t4.0", "g"), ("dome.mass_t4.2", "glass.mass_t4.2", "g"),
             ("rim.z_roof", "rim.z_roof", "mm"), ("gland.incircle_nominal", "rim.gland_incircle", "mm"), ("gland.squeeze_min", "rim.tube_squeeze_min", "%"),
             ("gland.squeeze_max", "rim.tube_squeeze_max", "%"), ("gland.gap_up_nominal", "rim.top_ring_to_glass_gap_nominal", "mm"),
             ("thread.minor_diameter_nut", "thread.int_minor_d", "mm"), ("thread.root_diameter_hub", "thread.ext_root_d", "mm"),
             ("hub.flange_top_at_r54", "hub.flange_top_at_r54", "mm"), ("float.need_worst_document_terms", "float.worst", "mm"), ("float.need_rss_document_terms", "float.rss", "mm"),
             ("hall.gap_as_drawn", "hall.gap_nominal", "mm"),
             ("hall.3.0 mm, cold, on the floor (the document's case)", "hall.field_nominal_25C", "mT"),
             ("flow.shadow", "flow.shadow", "cm2"), ("flow.underdeck", "flow.underdeck", "cm2"), ("flow.annulus", "flow.annulus", "cm2"), ("flow.slot_in", "flow.slot_in", "cm2"),
             ("flow.posts", "flow.posts", "cm2"), ("flow.up_lip", "flow.up_lip", "cm2"), ("flow.nozzle", "flow.nozzle", "cm2"), ("flow.dish", "flow.dish", "cm2"),
             ("flow.flange", "flow.flange", "cm2"), ("flow.entry", "flow.entry", "cm2"), ("flow.mouth", "flow.mouth", "cm2"), ("flow.honey", "flow.honey", "cm2"),
             ("height.tallest_glass_and_our_tolerances", "height.tallest_with_target_head", "mm"), ("food.lowest_glass", "food.room_lowest_dome_no_shim", "mm"),
             ("thread.engaged_3.0", None, "mm"), ("ring.section_Ix_seat_ring", "rim.section_I_with_wall", "mm4"),
             ("brim.sigma_doc_case_t1.0", "rim.brim_stress_hand_lift_x2", "MPa"), ("topring.span_between_screws", "rim.top_ring_span_between_screws", "mm"),
             ("mass.rim", "mass.rim", "g"), ("mass.lower_lid_t3.0", "mass.lower_lid_t3.0", "g"), ("mass.lower_lid_t4.0", "mass.lower_lid_t4.0", "g")]
    AUX = {"thread.engaged_3.0": 6.40}
    ndiff = 0
    out("  %-58s %12s %12s %10s" % ("quantity", "MINE", "AUTHOR", "difference"))
    for mk, ak, unit in PAIRS:
        if mk not in N:
            continue
        a = AU.get(ak) if ak else AUX.get(mk)
        if a is None:
            continue
        m_ = N[mk]
        dabs = m_ - a
        drel = 100 * (m_ / a - 1) if abs(a) > 1e-9 else 0.0
        big = (abs(drel) > 1.0 and abs(dabs) > 0.005) or (unit == "mm" and abs(dabs) > 0.05)
        ndiff += big
        out("  %-58s %12.3f %12.3f %+9.3f %s (%+.1f %%) %s" % (mk, m_, a, dabs, unit, drel, "<-- DIFFERENT" if big else ""))
    # forces the author estimates by formula, against the section model
    if "gland|nominal|0.0" in FE:
        mine_lo, mine_hi = 1.2 * FE["gland|nominal|0.0"]['f_roof_up'] * 2 * pi * 141.0, 1.84 * FE["gland|nominal|0.6"]['f_roof_up'] * 2 * pi * 141.0
        out("  %-58s %5.0f..%-5.0f %12.1f   N  <-- DIFFERENT (author: 'about 370 N in all', a thin-ring formula x 1.5 with E 4.5 MPa)" % ("tube: force that closes the top ring (60 to 70 A)", mine_lo, mine_hi, AU["rim.tube_total_force_nominal"]))
        ndiff += 1
    if "pad.force_nominal_1.0_60A" in N:
        out("  %-58s %12.1f %12.1f   N  <-- DIFFERENT (author: thin-ring formula x 1.3 with E 4.5 MPa)" % ("pads: preload at 1.0 mm squeeze (60 A)", N["pad.force_nominal_1.0_60A"], AU["pad.preload_nominal"]))
        ndiff += 1
    out("  %-58s %12.1f %12.1f   N  <-- DIFFERENT (see Q6: the nut turns on silicone, not on a greased washer)" % ("nut: clamp force at 4 N m", N["clamp.F_at_4Nm_thread 0.15, nut fac"], AU["nut.axial_force_at_4Nm"]))
    out("  %-58s %12s %12.1f   N  <-- DIFFERENT (O-ring load by Lindley's formula: hundreds of N to pass the bead all round; see the report)" % ("basket: pull-off force", "see report", AU["basket.pull_off_force"]))
    out("  seat plane / height / food room, case by case (MINE | AUTHOR):")
    MAP = {"design: 3.0, dia 281.0, C nominal": "design: 3.0 mm, OD 281.0, nominal height", "3.2 mm": "3.2 mm", "4.0 mm": "4.0 mm", "4.2 mm": "4.2 mm", "C +2 mm": "height +2 mm",
           "C -2 mm": "height -2 mm", "dia +1": "diameter +1 mm", "dia -1": "diameter -1 mm", "tallest: 4.2, C +2, dia +1": "tallest: 4.2 mm, +2 mm, +1 mm",
           "lowest: 3.0, C -2, dia -1": "lowest: 3.0 mm, -2 mm, -1 mm", "4.0, C -2, dia -1": "4.0 mm, -2 mm, -1 mm"}
    for mk, ak in MAP.items():
        m_, a = N['tol.table'][mk], tol_au.get(ak)
        if a:
            dmax = max(abs(m_[i] - a[i + 1]) for i in range(3))
            out("    %-30s %7.2f %7.2f %6.2f | %7.2f %7.2f %6.2f   largest difference %.2f %s" % (mk, m_[0], m_[1], m_[2], a[1], a[2], a[3], dmax, "<-- over 0.05" if dmax > 0.05 else ""))
            ndiff += dmax > 0.05
    out("  %d differences over the threshold (1 %% or 0.05 mm)." % ndiff)
else:
    out("  author's numbers file not found: %s" % AUTHOR_JSON)

head("LIST OF WHAT DOES NOT HOLD (from this script; the report adds the findings that need no arithmetic)")
seen = set()
for lev, where, what in sorted(FLAGS, key=lambda f: "BMm".index(f[0])):
    if (where, what) in seen:
        continue
    seen.add((where, what))
    out("  [%s] %s: %s" % ({'B': 'BLOCKER', 'M': 'MAJOR', 'm': 'minor'}[lev], where, what))

# =====================================================================================================================
# FIGURE: the computed tube sections in the real gland (python3 P1_r2_lid_check_A.py --fig)
# =====================================================================================================================
if "--fig" in sys.argv:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon

    PANELS = [("gland|nominal|0.0", "FLAT RING as drawn: nominal glass, slippery (friction 0)"),
              ("gland|nominal|0.6", "FLAT RING as drawn: nominal glass, dry (friction 0.6)"),
              ("gland|tightest: dia +1, 4.2, edge +0.5|0.6", "FLAT RING as drawn: tightest glass, dry: NIPPED, forces not valid"),
              ("gland|bore 278.0: nominal|0.2", "FLAT RING, bore 278.0: nominal glass, friction 0.2 (caught)"),
              ("gland|bore 278.0: tightest|0.0", "FLAT RING, bore 278.0: tightest glass, slippery (jammed)"),
              ("gland6x3|nominal|0.0", "FLAT RING as drawn with a 6 x 3 tube: nominal glass, slippery"),
              ("cone|nominal|0.0", "COLLAR RING (proposal): nominal glass, slippery"),
              ("cone|nominal|0.6", "COLLAR RING (proposal): nominal glass, dry"),
              ("cone|tightest: dia +1, 4.2, edge +0.5|0.6", "COLLAR RING (proposal): tightest glass, dry"),
              ("cone|thin 2.8: dia -1, edge -0.5|0.0", "COLLAR RING (proposal): loosest 2.8 mm glass, slippery"),
              ("cone|hot upper bound, loosest glass: ring 245, glass 150|0.0", "COLLAR RING (proposal): hot (ring 245 C), loosest glass, slippery"),
              ("cone|tightest on the flattest dome (C -2)|0.0", "COLLAR RING (proposal): tightest glass on the flattest dome, slippery")]
    PANELS = [(k, t) for k, t in PANELS if k in FE]
    ncol = 3
    nrow = (len(PANELS) + ncol - 1) // ncol
    fig, axs = plt.subplots(nrow, ncol, figsize=(5.4 * ncol, 6.6 * nrow))
    axs = np.atleast_2d(axs)
    COL = {"glass": "#9fd3e6", "gasket": "#e8a33d", "wall": "#b9bec6", "land": "#b9bec6", "top ring": "#8d949e"}
    for ax in axs.ravel():
        ax.axis("off")
    for ax, (k, title) in zip(axs.ravel(), PANELS):
        g = FE[k]
        ax.axis("on")
        for nme, v in g["bodies"].items():
            ax.add_patch(Polygon(v, closed=True, facecolor=COL.get(nme, "#b9bec6"), edgecolor="k", lw=0.6))
        ax.add_patch(Polygon(g["outline"], closed=True, facecolor="#d9773d", edgecolor="k", lw=0.8))
        ax.add_patch(Polygon(g["bore"], closed=True, facecolor="white", edgecolor="k", lw=0.8))
        ax.set_xlim(134.5, 146.5)
        ax.set_ylim(-71.0, -53.5)
        ax.set_aspect("equal")
        ax.grid(True, lw=0.3)
        ax.set_title("%s\nper mm at 70 Shore A: ring lifted with %.2f N, glass pushed down %.2f, inward %.2f" % (
            title, 1.84 * g.get("f_roof_up", g.get("f_ring_up", 0.0)), 1.84 * g["f_glass_down"], 1.84 * g["f_glass_inward"]), fontsize=8)
        ax.text(135.0, -56.0, "glass", fontsize=8)
        ax.text(144.6, -55.0, "top ring", fontsize=8)
        ax.text(144.6, -66.0, "wall", fontsize=8)
        ax.text(135.0, -69.6, "seat gasket S2", fontsize=8)
        ax.set_xlabel("r (mm)")
        ax.set_ylabel("z (mm)")
    fig.suptitle("Checker A: the edge tube in the rim's gland as computed (plane-strain rubber section, own model). Not a manufacturing drawing.", fontsize=10)
    fig.tight_layout()
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(HERE, "P1_r2_lid_check_A_gland." + ext), dpi=90)
    out()
    out("wrote P1_r2_lid_check_A_gland.png and .svg")
