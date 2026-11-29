#!/usr/bin/env python3
"""Checker B for P1_r2_lid_group.md: independent numbers (building it, using it, heat, safety, faults).

Run:  python3 proto/docs/review/P1_r2_lid_check_B_calcs.py
It loads the author's P1_r2_lid_checks.py (without running its printout) only to reuse the glass geometry functions
and parameters, so that a disagreement is about the design, not about two different spheres. Every other number here
is computed independently. EST = estimate made here. Frame as the document: z = 0 at the outer glass surface at r 46.
"""
import os
import runpy
from math import asin, atan, cos, degrees, hypot, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
LID = runpy.run_path(os.path.join(HERE, "..", "P1_r2_lid_checks.py"), run_name="lidcheck")
P = LID["P"]
z_out, z_in, edge, dome_alt = LID["z_out"], LID["z_in"], LID["edge"], LID["dome_alt"]
Z_WEB_TOP, Z_ROOF, ZC = LID["Z_WEB_TOP"], LID["Z_ROOF"], LID["ZC"]
R0 = P["gl_R"]
RH = P["gl_hole_d"] / 2
OUT = []


def say(s=""):
    OUT.append(s)
    print(s)


def head(s):
    say("")
    say("=" * 110)
    say(s)
    say("=" * 110)


# ---------------------------------------------------------------------------------------------------------------
head("B1. BAYONET: ear pin against the L-slot (axial). The author's script checks only the radial engagement.")
pin_d = P["ear_pin_d"]
pin_lo, pin_hi = P["ear_z"] - pin_d / 2, P["ear_z"] + pin_d / 2
slot_lo, slot_hi = P["bay_slot_z"]
say("  pin dia %.2f, axis z %.2f -> pin spans z %.2f to %.2f" % (pin_d, P["ear_z"], pin_lo, pin_hi))
say("  horizontal leg z %.2f to %.2f = %.2f high; entry leg open up to z %.2f" % (slot_lo, slot_hi, slot_hi - slot_lo, slot_hi))
say("  -> the pin is %.2f mm TALLER than the slot: it cannot enter the horizontal leg (document 2.1 claims 0.3 axial play)"
    % (pin_d - (slot_hi - slot_lo)))
need = pin_d + 0.3
say("  slot needed for 0.3 axial play: %.2f high, i.e. z %.2f to %.2f; ring top is z %.2f -> %.2f of ring left above the slot"
    % (need, slot_lo, slot_lo + need, P["bay_z"][1], P["bay_z"][1] - (slot_lo + need)))
say("  option: pin dia 1.5 m6 (ISO 2338), axis z %.2f, slot z %.2f to %.2f (1.80 high, 0.3 play), %.2f of ring above"
    % (slot_lo + 0.75, slot_lo, slot_lo + 1.8, P["bay_z"][1] - (slot_lo + 1.8)))
F_pad_max = 18.0
tau15 = F_pad_max / 3 / (pi * 1.5 ** 2 / 4)
say("  shear in a 1.5 pin at the 18 N pad maximum: %.1f MPa (A2 allows > 200)" % tau15)
# protrusion
wall = P["chim_r"][1] - P["chim_r"][0]
prot = P["ear_tip_r"] - P["chim_r"][1]
inside = P["ear_pin_len"] - wall - prot
say("  pin length %.1f, chimney wall %.2f, protrusion %.2f -> %.2f of pin stands INSIDE the bore (r %.2f)"
    % (P["ear_pin_len"], wall, prot, inside, P["chim_r"][0] - inside))
carbon_wrap_r = P["honey_r"] + 0.8
say("  wrapped carbon plug outer radius %.2f against the pin ends at r %.2f: %.2f mm interference while it is pushed past"
    % (carbon_wrap_r, P["chim_r"][0] - inside, carbon_wrap_r - (P["chim_r"][0] - inside)))
say("  radial room at the slot bottom: %.2f; a pin pressed flush inside (1.5 proud) hits the slot bottom by %.2f"
    % (P["bay_r"][0] + P["bay_slot_depth"] - P["ear_tip_r"], (P["chim_r"][1] + 1.5) - (P["bay_r"][0] + P["bay_slot_depth"])))

# ---------------------------------------------------------------------------------------------------------------
head("B2. MAGNET POCKETS in the chimney bosses (document 4.5)")
pk_d, pk_r = 3.25, P["magnet_r"]
boss_in = 31.0
w_in = (pk_r - pk_d / 2) - boss_in
w_out = P["chim_r"][1] - (pk_r + pk_d / 2)
w_side = (5.0 - pk_d) / 2
say("  pocket dia %.2f at r %.2f in a boss from r %.1f to the chimney outside r %.2f" % (pk_d, pk_r, boss_in, P["chim_r"][1]))
say("  walls: inner %.3f, outer %.3f, sides %.3f (JLCCNC metal minimum 0.8 [R1])" % (w_in, w_out, w_side))
say("  -> inner wall %.3f mm: below the minimum by %.2f. Boss to r 30.0 gives %.3f" % (w_in, 0.8 - w_in, (pk_r - pk_d / 2) - 30.0))
a_extra = 3 * 5.0 * 1.0
say("  cost of the longer boss on the carbon face: -%.2f cm2 of 33.91 (%.1f %%)" % (a_extra / 100, 100 * a_extra / 3391))

# ---------------------------------------------------------------------------------------------------------------
head("B3. NUT SPANNER M-X06 inside the dome: does a flat 140 x 140 plate reach the posts?")
post_tip = -14.79
r_roof58 = -7.0 - (58.0 - 44.75) * (2.0 / 11.25)
say("  posts at r 58 hang from the slot roof (z %.2f) to z %.2f" % (r_roof58, post_tip))
for t in (3.0, 4.2):
    rows = []
    for r in (62.0, 65.0, 66.0, 70.0, 80.0, 99.0):
        rows.append("r %.0f: %.1f" % (r, z_in(r, t)))
    say("  glass inner surface z (%.1f mm glass): %s" % (t, ", ".join(rows)))
# plate top face must be above the post tip by >= 2 mm to drive the posts: top <= -12.8 at most
for top in (-12.0, -12.8):
    # radius where the inner surface reaches the plate's top face
    lo, hi = 46.0, 140.0
    for _ in range(60):
        m = 0.5 * (lo + hi)
        if z_in(m, 3.0) > top:
            lo = m
        else:
            hi = m
    say("  plate top face at z %.1f (posts engaged %.1f mm): the glass comes down to it at r %.1f -> any plate wider than"
        " dia %.0f collides; M-X06 is 140 x 140 (r 70 at the flats, r 99 at the corners) with a 130 mm handle"
        % (top, top - post_tip, m, 2 * m))
say("  -> the nut spanner as drawn cannot be fitted. A key of dia 124 or less at the posts, with its lever below the glass,"
    " or holding the posts by hand while the hub spanner turns the hub, is needed.")

# ---------------------------------------------------------------------------------------------------------------
head("B4. RIM SCREWS: tip against the tapped depth (document 4.1, 4.2)")
k_max, dk_th = 1.86, 6.72              # ISO 10642 M3: head height max, theoretical head dia (recalled; check the standard)
cs = 6.4
proud = (dk_th - cs) / 2               # 90 degree countersink: head stands proud by half the diameter difference
for L_tol in (-0.29, 0.0, +0.29):      # js15 length tolerance for 10 mm (recalled)
    for sink in (cs, dk_th + 0.2):
        pr = (dk_th - sink) / 2
        tip = (10.0 + L_tol) - P["top_t"] - pr
        say("  M3 x 10%+.2f, countersink dia %.2f (head %+.2f proud): tip %.2f below the ring underside; full thread 8.0 -> margin %+.2f"
            % (L_tol, sink, pr, tip, 8.0 - tip))
say("  -> no margin when the heads are made flush (as the drawing asks). Fix: tap through the web (web 1.0 under a 9.0 drill:"
    " 0.68 left) so that the thread is full to the bottom, or M3 x 8 with a longer starting screw.")

# ---------------------------------------------------------------------------------------------------------------
head("B5. S1 BOND: the RTV film and the recess")
A_s1 = pi * (163.3 ** 2 - 124.2 ** 2)
for g in (3.0, 8.0):
    say("  %.0f g of RTV108 (1.04 g/cm3) over %.0f cm2: film %.3f mm" % (g, A_s1 / 100, g / 1.04 * 1000 / A_s1))
say("  S1 is cut to r 124.2 / 163.3 = exactly the recess between the lips (0.0 clearance); knife error est. +-0.3 to 0.5")

# ---------------------------------------------------------------------------------------------------------------
head("B6. SEAT GASKET S2 CHOICE against the rim's gland (document 11.1 rule, 5, 9)")


def edge_geo(od, t, dH):
    """Edge of a dome whose outer sphere is R' (height off by dH), same hole plane. Returns sphere radius, slope,
    inner corner z in the hole frame, outer corner offset from the inner corner (dr, dz)."""
    Rp = R0 if abs(dH) < 1e-9 else dome_alt(dH)[0]
    zc = -sqrt(Rp * Rp - RH * RH)
    s = (od / 2) / Rp
    c = sqrt(1 - s * s)
    zi = zc + (Rp - t) * c
    return dict(R=Rp, th=asin(s), zi=zi, ro=od / 2, ri=(Rp - t) * s, dz=t * c, zc=zc)


def gland2(od, t, dH, wave, s2sq):
    e = edge_geo(od, t, dH)
    z_ic = Z_WEB_TOP + s2sq + wave            # inner corner on S2 (wave: local edge height)
    z_oc = z_ic + e["dz"]
    k = tan(e["th"])
    r_g_roof = e["ro"] - (Z_ROOF - z_oc) / k
    a = P["wall_r"][0] - r_g_roof
    b = a * k
    d_in = a + b - hypot(a, b)
    contact_below_roof = (a - d_in / 2) * sin(e["th"])
    corner_below_roof = Z_ROOF - z_oc
    gap_ring = (P["top_r"][0] - r_g_roof) * sin(e["th"])
    return dict(sq=1 - d_in / P["tube_od"], gap=gap_ring, arris=corner_below_roof - contact_below_roof)


def h_meas(od, t, dH):
    """What the founder measures on a table: top surface at the hole edge above the lowest point (inner corner)."""
    return -edge_geo(od, t, dH)["zi"]


def food_height(od, t, dH, s2sq):
    e = edge_geo(od, t, dH)
    stack = P["s1_t"] + P["web_t"] + s2sq
    z_seat = e["zi"] - stack
    Rp, zc = e["R"], e["zc"]
    zin54 = zc + sqrt((Rp - t) ** 2 - 54.0 ** 2)
    dish = P["bk_dish_under_z"] + (zin54 - z_in(54.0, 3.0))
    return dish - z_seat, P["head_top_target_z"] - z_seat


S2_SQ = {1.6: 1.55, 2.4: 2.33, 3.2: 3.10}     # squeezed thickness EST (author: 1.6 -> 1.55)
worst = dict(sq_max=(0, None), sq_min=(1, None), gap_min=(9, None), arris_min=(9, None), food_min=(99, None), h_max=(0, None))
count = dict(total=0, rejected=0)
rows = []
for t in (2.8, 3.0, 3.2, 4.0, 4.2):
    for od in (280.0, 281.0, 282.0):
        for dH in (-2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0):
            H = h_meas(od, t, dH)
            if not (66.3 <= H <= 70.3):
                count["rejected"] += 1
                continue
            change = (H - 68.25) - 1.05 * (t - 3.0)
            s2 = 1.6 if change >= 0 else (2.4 if change >= -0.8 else 3.2)
            food, hgt = food_height(od, t, dH, S2_SQ[s2])
            for wave in (-0.5, 0.0, 0.5):
                g = gland2(od, t, dH, wave, S2_SQ[s2])
                count["total"] += 1
                case = (t, od, dH, wave, s2, round(H, 2))
                if g["sq"] > worst["sq_max"][0]:
                    worst["sq_max"] = (g["sq"], case)
                if g["sq"] < worst["sq_min"][0]:
                    worst["sq_min"] = (g["sq"], case)
                if g["gap"] < worst["gap_min"][0]:
                    worst["gap_min"] = (g["gap"], case)
                if g["arris"] < worst["arris_min"][0]:
                    worst["arris_min"] = (g["arris"], case)
            if food < worst["food_min"][0]:
                worst["food_min"] = (food, (t, od, dH, s2, round(H, 2)))
            if hgt > worst["h_max"][0]:
                worst["h_max"] = (hgt, (t, od, dH, s2, round(H, 2)))
say("  domes that pass the arrival check 66.3 <= H <= 70.3: %d glass cases x 3 edge waves; %d (t, OD, dH) combinations rejected"
    % (count["total"] // 3, count["rejected"]))
say("  case = (thickness, OD, height error of the mould, local edge wave, S2 chosen by the rule, measured H)")
say("  tube squeeze max %.1f %% at %s (limit about 55 %%)" % (100 * worst["sq_max"][0], worst["sq_max"][1]))
say("  tube squeeze min %.1f %% at %s" % (100 * worst["sq_min"][0], worst["sq_min"][1]))
say("  top ring to glass, smallest normal gap %.2f mm at %s (author's limit 0.4; step-5 pass band 1.2 to 3)"
    % (worst["gap_min"][0], worst["gap_min"][1]))
say("  tube contact above the glass corner, smallest %.2f mm at %s (author's limit 1.0)" % (worst["arris_min"][0], worst["arris_min"][1]))
say("  food room smallest %.2f mm at %s" % (worst["food_min"][0], worst["food_min"][1]))
say("  head height (head built to z 55.0) largest %.2f mm at %s; +0.7 own stack = %.2f"
    % (worst["h_max"][0], worst["h_max"][1], worst["h_max"][0] + 0.7))
# the extreme the document names
for name, (od, t, dH) in (("thick, wide, low mould (4.2, 282, -1.5)", (282.0, 4.2, -1.5)),
                          ("thick, nominal OD, low (4.2, 281, -2.0)", (281.0, 4.2, -2.0)),
                          ("thin, narrow, low (3.0, 280, -1.0)", (280.0, 3.0, -1.0))):
    H = h_meas(od, t, dH)
    change = (H - 68.25) - 1.05 * (t - 3.0)
    s2 = 1.6 if change >= 0 else (2.4 if change >= -0.8 else 3.2)
    g = gland2(od, t, dH, 0.5, S2_SQ[s2])
    f, hh = food_height(od, t, dH, S2_SQ[s2])
    say("  %-42s H %.2f change %+.2f -> S2 %.1f: squeeze (wave +0.5) %.0f %%, ring gap %.2f, arris %.2f, food %.2f, height %.2f"
        % (name, H, change, s2, 100 * g["sq"], g["gap"], g["arris"], f, hh))

# alternatives: take the food-room shim under the seat ring (S1 3.0 mm instead of 2.0) and keep S2 thin
def run_rule(rule):
    fmin = 99
    w = dict(sq=0.0, gap=9.0, ar=9.0)
    n = 0
    for t in (2.8, 3.0, 3.2, 3.4, 4.0, 4.2):
        for od in (280.0, 280.5, 281.0, 281.5, 282.0):
            for dH in [x / 4 for x in range(-8, 9)]:
                H = h_meas(od, t, dH)
                if not (66.3 <= H <= 70.3):
                    continue
                ch = (H - 68.25) - 1.05 * (t - 3.0)
                s1_add, s2 = rule(ch, t, od)
                f, hh = food_height(od, t, dH, S2_SQ[s2])
                fmin = min(fmin, f + s1_add)
                n += 1
                for wave in (-0.5, 0.0, 0.5):
                    g = gland2(od, t, dH, wave, S2_SQ[s2])
                    w["sq"] = max(w["sq"], g["sq"])
                    w["gap"] = min(w["gap"], g["gap"])
                    w["ar"] = min(w["ar"], g["arris"])
    return fmin, w, n


RULES = [
    ("document: S2 1.6 / 2.4 / 3.2", lambda ch, t, od: (0.0, 1.6 if ch >= 0 else (2.4 if ch >= -0.8 else 3.2))),
    ("S1 3.0 when change < 0; S2 always 1.6", lambda ch, t, od: (1.0 if ch < 0 else 0.0, 1.6)),
    ("S1 3.0 when change < 0; + S2 2.4 when change < -1.0, t <= 3.4, OD <= 281.5",
     lambda ch, t, od: (1.0 if ch < 0 else 0.0, 2.4 if (ch < -1.0 and t <= 3.4 and od <= 281.5) else 1.6)),
    ("S1 3.0 when change < 0; + S2 2.4 when change < -1.0 (any glass)",
     lambda ch, t, od: (1.0 if ch < 0 else 0.0, 2.4 if ch < -1.0 else 1.6)),
]
say("  shim rules over a finer grid (t 2.8 to 4.2, OD 280 to 282 by 0.5, mould height -2 to +2 by 0.25, edge wave +-0.5):")
for name, rule in RULES:
    fmin, w, n = run_rule(rule)
    say("  %-76s domes %d: food room min %.2f; squeeze max %.1f %%; ring gap min %.2f; contact above corner min %.2f"
        % (name, n, fmin, 100 * w["sq"], w["gap"], w["ar"]))

# ---------------------------------------------------------------------------------------------------------------
head("B7. THINNER THAN 3.0: a '3 mm' float glass at its -0.2 tolerance (EN 572-2: +-0.2, recalled)")
h28 = LID["hubstack"](2.8)
dz = -(z_in(46.0, 2.8) - z_in(46.0, 3.0))
say("  cartridge and nut sit %.2f mm HIGHER than with 3.0 mm glass" % -dz)
say("  spokes to sleeve end %.2f (3.0: 0.50); bayonet ring to well bottom %.2f (0.50); chimney top to guard %.2f (1.25)"
    % (0.5 + dz, 0.5 + dz, 1.25 + dz))
say("  -> all positive: 2.8 to 3.0 mm glass works, but the arrival check (3.0 to 4.2) would reject it")

# ---------------------------------------------------------------------------------------------------------------
head("B8. HALL SWITCH against the turn of the cartridge (magnet as two charged discs, numerical; EST)")
Br = 1.30
a_m, h_m = P["magnet_d"] / 2, P["magnet_t"]


def bz(x, gap, n_r=24, n_t=48):
    """Bz (mT) at lateral offset x and height gap above the top face of an axially magnetised disc magnet."""
    tot = 0.0
    for zf, sgn in ((0.0, 1.0), (-h_m, -1.0)):
        dz_ = gap - zf
        for i in range(n_r):
            r = (i + 0.5) * a_m / n_r
            dA = (a_m / n_r) * r * (2 * pi / n_t)
            for j in range(n_t):
                th = (j + 0.5) * 2 * pi / n_t
                dx = x - r * cos(th)
                dy = -r * sin(th)
                d3 = (dx * dx + dy * dy + dz_ * dz_) ** 1.5
                tot += sgn * dz_ / d3 * dA
    return Br / (4 * pi) * tot * 1000.0


say("  check against the on-axis formula at a 4.05 mm gap: numerical %.1f mT" % bz(0.0, 4.05))
r_h, r_m = P["hall_r"], P["magnet_r"]
for label, gap, k in (("3.0 mm glass, 25 C", 4.05, 1.0), ("4.2 mm glass, +0.5, 125 C", 4.05 + 1.34 + 0.5, 0.885)):
    row = []
    for ang in (0, 3, 6, 9, 12, 14, 17, 20):
        x = sqrt(r_h ** 2 + r_m ** 2 - 2 * r_h * r_m * cos(radians(ang)))
        row.append("%d deg %.1f" % (ang, k * bz(x, gap)))
    say("  %-28s |Bz| by turn from the locked position: %s" % (label, "; ".join(row)))
say("  TMAG5231C1: operate 2.0 to 4.0 mT, hysteresis about 0.8 mT [hall_board DESIGN.md]. Pins are fully under the slot roof"
    " from about 13.4 deg before the lock (entry leg 20-30 deg, pin 3.2 deg wide at r 36).")

# ---------------------------------------------------------------------------------------------------------------
head("B9. CLAMP NUT: what a quarter turn and a hand pull do (EST; silicone gasket compression with shape factor)")
E_sil = 4.0          # MPa, 60 Shore A (EST)
k_gent = 0.57
A1 = pi * (54.0 ** 2 - 46.3 ** 2)
A2 = pi * (62.0 ** 2 - 46.3 ** 2)
S1f = (54.0 - 46.3) / (2 * 1.6)
S2f = (62.0 - 46.3) / (2 * 0.8)
Ec1 = E_sil * (1 + 2 * k_gent * S1f ** 2)
Ec2 = E_sil * (1 + 2 * k_gent * S2f ** 2)
k1 = Ec1 * A1 / 1.6
k2 = Ec2 * A2 / 0.8
kser = 1 / (1 / k1 + 1 / k2)
say("  G1 shape factor %.1f, G2 %.1f; compression moduli %.0f / %.0f MPa; stiffness %.0f / %.0f N/mm; in series %.0f N/mm"
    % (S1f, S2f, Ec1, Ec2, k1, k2, kser))
for ang in (10, 30, 90):
    d = 1.5 * ang / 360
    F = kser * d
    say("  %2d deg past full face contact = %.3f mm: clamp about %.0f N, nut torque about %.0f N m (nut factor 0.2)"
        % (ang, d, F, 0.2 * F * 0.0876))
for T in (4.0, 10.0, 39.0):
    F = T / (0.2 * 0.0876)
    sig_b = 6 * F * (54.53 - 50.25) / (2 * pi * 52.4) / 3.0 ** 2
    say("  hand torque %4.0f N m -> clamp %5.0f N, gasket pressure G1 %.2f MPa, glass bending at the hub (offset 4.3 mm, 3.0 mm glass)"
        " about %.0f MPa (EST upper bound)" % (T, F, F / A1, sig_b))
say("  tempered soda-lime: >= 69 MPa surface compression (ASTM C1048 minimum, R4); hole-edge thermal stress on gas about 16 MPa (R4 1.4, 40 K)")
# loosening torques
for F in (230.0, 50.0):
    T_nut = F * (0.15 * 43.0 / 0.866 - 1.5 / (2 * pi) + 0.5 * 54.5) / 1000
    T_hub = F * (0.15 * 43.0 / 0.866 - 1.5 / (2 * pi) + 0.5 * 50.25) / 1000
    say("  clamp %3.0f N: torque that turns the nut loose about %.1f N m; that turns the hub loose about %.1f N m (EST, mu 0.5 on silicone)"
        % (F, T_nut, T_hub))
say("  torque a cook puts into a stuck cartridge through a dia 149 basket: 3 to 10 N m (EST); it acts in the nut's LOOSENING sense")

# ---------------------------------------------------------------------------------------------------------------
head("B10. RFQ question c / drawing note 9: what 'within 5 mm at r 100 and 3 degrees at the hole' allows (spheres, EST)")


def heights(Rp, t=3.0, od=281.0):
    zc = -sqrt(Rp * Rp - RH * RH)
    s = (od / 2) / Rp
    c = sqrt(1 - s * s)
    zi_c = zc + (Rp - t) * c                                  # inner corner = edge plane
    h_in100 = zc + sqrt((Rp - t) ** 2 - 100 ** 2) - zi_c
    return dict(H=-zi_c, h_in100=h_in100, slope=degrees(asin(RH / Rp)))


ref = heights(R0)
say("  R 172: H %.2f, inner height at r 100 %.2f, slope at the hole %.2f deg" % (ref["H"], ref["h_in100"], ref["slope"]))
for target in (-5.0, +5.0):
    lo, hi = 120.0, 400.0
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if heights(m)["h_in100"] - ref["h_in100"] > target:
            lo = m
        else:
            hi = m
    h = heights(m)
    dH_hole = h["H"] - ref["H"]
    say("  inner height at r 100 %+.0f mm -> sphere R %.1f: height at the hole %+.2f mm, slope %.2f deg (%+.2f)"
        % (target, m, dH_hole, h["slope"], h["slope"] - ref["slope"]))
    say("      -> food room %+.1f mm (30 -> %.1f) or lid height %+.1f mm (128 -> %.1f)" % (dH_hole, 30 + dH_hole, dH_hole, 128 + dH_hole))
# G2 wedge for a slope error
for dslope in (0.3, 1.0, 3.0):
    Rs = RH / sin(radians(ref["slope"] + dslope))
    drop_design = z_in(62.0, 3.0) - z_in(46.0, 3.0)
    drop_glass = sqrt((Rs - 3) ** 2 - 62 ** 2) - sqrt((Rs - 3) ** 2 - 46 ** 2)
    wedge = abs(drop_design - drop_glass)
    say("  slope %+.1f deg steeper: G2 (0.8 sheet, 0.75 squeezed) sees a wedge of %.2f mm between r 46 and r 62%s"
        % (dslope, wedge, "  -> metal on glass" if wedge > 0.75 else ""))

# ---------------------------------------------------------------------------------------------------------------
head("B11. MASS with the upper lid as now computed (243 g, P1_r2_checks.py) instead of the 210 g the lid document used")
for t in (3.0, 3.2, 4.0, 4.2):
    low = LID["glass_mass"](t) + LID["RIM"] + LID["HUB"] + LID["CART"] + LID["BASK"]
    say("  glass %.1f mm: lower lid %.0f g, whole lid %.0f g (target 1,300)" % (t, low, low + 243.0))

# ---------------------------------------------------------------------------------------------------------------
head("B12. FILTER PACK 12 mm deep (brief 7.2: the frame accepts 10 to 12 mm): clean plenum entry at the carbon rim")
for depth in (10.0, 12.0):
    top = P["pack_z"][0] + depth
    a = 2 * pi * P["honey_r"] * (P["honey_z"][0] - top) / 100
    say("  pack %.0f mm: top z %.1f, entry height %.2f, area %.2f cm2 (V4 15.03)" % (depth, top, P["honey_z"][0] - top, a))

# ---------------------------------------------------------------------------------------------------------------
head("B13. GLASS BREAKS: what falls (masses from the author's table, upper lid 243 g)")
module = 36.5 + 44.3 + 4.7 + 6.2 + LID["CART"] + LID["BASK"] + 243.0
say("  hub, nut, gaskets, cartridge, basket, drum, neck, head with the pack: about %.0f g; largest dia 149 (basket) against"
    " the rim's opening dia 246: it falls through into the pan; the rim ring (%.0f g) stays on the pan" % (module, LID["RIM"]))
say("  drop from the food room: the dish lands about 30 mm + the depth of the food lower; the head then sits about 55 to 85 mm"
    " above the pan floor, inside the pan wall (EST)")

# ---------------------------------------------------------------------------------------------------------------
head("B14. DROP from counter height (0.9 m) onto tiles (EST)")
for m_lid in (1.42, 1.60):
    E = m_lid * 9.81 * 0.9
    say("  lid %.2f kg: %.1f J; landing on the flat rim through S1 (stopping 1 to 2 mm): %.0f to %.0f g peak (EST)"
        % (m_lid, E, 0.9 / 0.002, 0.9 / 0.001))

# ---------------------------------------------------------------------------------------------------------------
head("B15. TOUCH: contact burn thresholds (EN ISO 13732-1, values recalled: CHECK the standard) against the parts")
thr = [("bare or anodised metal", 65, 58, 55, 51), ("glass", 75, 66, 62, 56), ("plastics (nylon, PEEK)", 80, 72, 67, 60),
       ("silicone rubber (est. as plastics)", 80, 72, 67, 60)]
say("  %-36s %6s %6s %6s %6s" % ("surface", "1 s", "4 s", "10 s", "1 min"))
for n, a, b, c, d in thr:
    say("  %-36s %5d C %5d C %5d C %5d C" % (n, a, b, c, d))
parts = [("rim: seat ring, top ring, screw heads (6061, A2)", "80 to 115 (est. [R1])", "160 to 245 (lid doc 8; brim gas 206 mean)"),
         ("outer glass", "69 mean, 87 hottest [gas_exterior]", "135 mean, 154 hottest"),
         ("air beside the head (forearm path)", "61 warmest", "158 warmest"),
         ("air round the grip head", "47", "130"),
         ("basket dish after cooking", "92 to 117 [V4 CFD]", "unknown (lid doc assumes 150 to 200)")]
for n, i, g in parts:
    say("  %-50s induction %-34s gas medium %s" % (n, i, g))
# cooling time of the rim after lifting (lumped, still air, EST)
C_rim = 0.203 * 900.0
for hA in (0.8, 1.5):
    tau = C_rim / hA
    t50 = tau * __import__("math").log((110 - 25) / (50 - 25))
    say("  rim ring alone (203 g aluminium, hA %.1f W/K): time constant %.0f s; 110 -> 50 C in about %.0f min (EST, glass and"
        " S1 slow it)" % (hA, tau, t50 / 60))

# ---------------------------------------------------------------------------------------------------------------
head("B16. PAN FIT: what touches what (seat plane z -73.0; S1 r 124.2 to 163.3; lips r 123.0-124.2 and 163.3-164.5 at z -72.0)")
for name, r_out, w in (("10 in, thin rolled rim", 127.0, 2.5), ("10 in cast iron, 5 mm rim", 127.0, 5.0), ("24 cm (9.4 in) pan", 120.0, 3.0),
                       ("12.5 in, flared", 158.75, 3.0), ("13 in", 165.1, 3.0)):
    r_in = r_out - w
    if r_out < 123.0:
        verdict = "INSIDE the ring's opening: the lid drops into the pan and rests on the glass (not allowed)"
    elif r_out > 164.5:
        verdict = "outside the ring: the lid falls in"
    elif r_in < 124.2:
        verdict = "seals on S1 from r 124.2 to %.1f (%.1f mm); the inner lip is 1.0 above the rim, no contact" % (r_out, r_out - 124.2)
    elif r_out > 163.3:
        verdict = "seals on S1 to r 163.3 only"
    else:
        verdict = "seals on S1 over the whole rim width"
    say("  %-28s rim r %.1f to %.1f: %s" % (name, r_in, r_out, verdict))
w_lid = 1.42 * 9.81
for nm, r in (("10 in", 127.0), ("12.5 in", 158.75)):
    q = w_lid / (2 * pi * r)
    say("  lid weight on a %s rim: %.3f N/mm of rim; a thin rim (contact 1 mm) presses S1 about %.3f mm (E 4 MPa, EST)"
        % (nm, q, q / 1.0 / 4.0 * 2.0))
say("  brim beyond a 10 in rim: %.0f mm (to r 164.5); beyond a 12.5 in rim: %.0f mm" % (164.5 - 127.0, 164.5 - 158.75))

# ---------------------------------------------------------------------------------------------------------------
head("B17. SHEET SIZES for the cut silicone parts")
for n, L, sheet in (("G6 centring band 4 x 283", 283, 305), ("G7 frame band 5 x 441", 441, 305), ("G8 carbon wrap 20 x 208", 208, 305)):
    say("  %-28s length %d on a %d x %d sheet (diagonal %.0f): %s" % (n, L, sheet, sheet, sheet * 2 ** 0.5,
        "fits" if L <= sheet else ("only on the diagonal" if L <= sheet * 2 ** 0.5 - 10 else "DOES NOT FIT in one piece")))
say("  G8 length 208 against the plug's circumference with the wrap (r 33.4): %.1f -> butt gap %.1f mm"
    % (2 * pi * 33.4, 2 * pi * 33.4 - 208))

say("")
say("done")
