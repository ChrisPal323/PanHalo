#!/usr/bin/env python3
"""P1 lower lid (everything below the fan drum): the numbers of P1_r2_lid_group.md, revision 3.

Run:  python3 P1_r2_lid_checks.py          prints every number and asserts the ones that must hold (exit 1 on a failure)
      python3 P1_r2_lid_checks.py --json   also writes P1_r2_lid_numbers.json

Revision 3 (28 November 2026) follows the lead's rulings in PROTO_BRIEF.md 10.8 item 2 and 10.9 and the two checks
docs/review/P1_r2_lid_check_A.md and _B.md.  Rubber forces use the checker's computed sections (check A, finite-element
curves of force per mm of length per MPa of shear modulus), not the thin-ring formula of revision 2.

Frame: r from the lid's axis, z up, mm.  z = 0 at the dome's OUTER sphere at r 46.0 (the frame of the brief).
The pans sit on the seat plane z = -73.0.  EVERY HEIGHT OF THE CARTRIDGE IS FOR THE LOCKED STATE (ears in the detent).
Closing check (28 November 2026): nozzle-ring temperature and material decision (section 5), low and tall moulds in the gland
cases (F25), lock-screw dog and frame-band checks.  EST = estimate.  Pure Python.
"""
import json
import sys
from math import asin, atan, cos, degrees, hypot, pi, radians, sin, sqrt, tan

OUT, NUM, FAILS = [], {}, []


def say(s=""):
    OUT.append(s)


def put(key, val, unit="", note=""):
    NUM[key] = val
    say(("  %-60s %10.3f %-5s %s" if isinstance(val, float) else "  %-60s %10s %-5s %s") % (key, val, unit, note))


def check(name, ok, detail=""):
    say("  [%s] %s %s" % ("ok" if ok else "FAIL", name, detail))
    if not ok:
        FAILS.append(name)


def interp(tab, x):
    """Piecewise-linear table look-up, linear from the origin below the first point, extrapolated above the last."""
    if x <= 0:
        return 0.0
    pts = [(0.0, 0.0)] + list(tab)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    return y1 + (y1 - y0) * (x - x1) / (x1 - x0)


# Rubber sections computed by check A (plane strain, large strain): squeeze (mm) -> force per mm of length per MPa of shear modulus
FE_TUBE_6x4 = [(0.6, 0.0594), (1.2, 0.1102), (1.8, 0.1608), (2.4, 0.2332), (3.0, 0.3553), (3.6, 0.5756)]
FE_TUBE_3x2 = [(0.2, 0.0202), (0.4, 0.0384), (0.7, 0.0632), (1.0, 0.0906), (1.3, 0.1333), (1.6, 0.2061), (1.8, 0.2878)]
FE_CORD_2 = [(0.1, 0.1219), (0.2, 0.3007), (0.3, 0.5348), (0.4, 0.8384), (0.5, 1.2273), (0.6, 1.7271)]
G60, G70 = 1.20, 1.84          # shear modulus of 60 and 70 Shore A silicone, MPa (check A, EST +-15 %)

# =====================================================================================================
# 1. PARAMETERS
# =====================================================================================================
P = dict(
    seat_z=-73.0, seat_r=(128.0, 139.0, 149.0, 158.0), pan_band=(125.0, 162.0),
    # ---- glass dome M-D01
    gl_R=172.0, gl_t=3.0, gl_hole_d=92.0,      # hole: SMALLEST diameter, at the inner face (finding A-01); wall square to the glass
    gl_od=281.0, gl_t_accept=(2.8, 4.2),
    # ---- rim (A-04 cure: the tube lies on the seat gasket between the glass edge and the wall, wholly under the top ring)
    s1_t=2.0, web_t=1.2, s2_t=1.6, s2_squeezed=1.55,
    ring_r=(123.0, 164.5), lip_w=1.2, lip_h=1.0,
    wall_r=(144.3, 145.5), roof_above_corner=5.2,
    boss_n=12, boss_r=148.0, boss_d=6.5,
    s2_r=(133.0, 144.1),
    tube_od=6.0, tube_id=4.0,
    top_r=(139.0, 152.0), top_t=2.0, csk_d=(6.5, 6.6),
    # ---- hub M-H01 / nut M-H02
    g1_t=1.6, g1_sq=1.5, g2_t=0.8, g2_sq=0.75, g1_r=(50.0, 54.0), g2_r=(46.3, 62.0),
    spring_r=48.0, spring_groove=(4.4, 0.2),
    hub_top_z=3.7, hub_flange_r=54.0, hub_skirt_t=1.2,
    sleeve_r_in=42.0, thread_major_d=87.6, thread_pitch=1.5, sleeve_z_bot=-7.0, relief_groove_d=85.8,
    notch_n=12, notch=(2.2, 1.2),
    collar_r_out=45.0, collar_top_below_glass_top=0.6,
    well_r=(35.45, 36.6), well_z_bot=-7.0, rib_n=6, rib_t=1.0,
    lug_angles=(90.0, 205.0, 330.0), lug_w_deg=20.0, lug_r=(47.5, 55.5), lug_z=(3.0, 4.2),
    nut_lip_r=62.0, nut_lip_t=0.8, nut_roof=(44.75, -7.0, 56.0, -9.0),
    post_n=6, post_d=3.0, post_r=58.0, post_clear=0.7,
    spoke_angles=(105.0, 235.0, 5.0), spoke_w=3.0, spoke_z=(-10.5, -8.0), spoke_r=(37.4, 43.95),
    lump_d=6.0, lump_r=42.9, lump_z=(-11.0, -8.0), lock_screw_len=6.0, lock_dog=(2.0, 1.5),
    sight_angles=(135.0, 265.0, 35.0), sight_notch=(2.2, 0.5),
    bay_r=(35.5, 37.4), bay_z=(-12.0, -8.3), bay_slot_z=(-10.8, -9.2), bay_dip=0.3, bay_slot_depth=1.1,
    lslot_angles=(45.0, 165.0, 285.0), lslot_turn=20.0,
    key_disc_d=128.0, key_t=2.0,
    # ---- cartridge (LOCKED state)
    cap_cone=((42.0, -13.5), (74.0, -17.9)), cap_inner_top=-12.7, cap_t=1.2,
    chim_r=(33.75, 35.25), chim_z=(-13.75, 8.25), honey_r=33.0, honey_z=(-13.75, 5.75),
    ear=(2.0, 1.3, 1.1), ear_under_z=-11.1,
    magnet_d=3.18, magnet_t=1.59, magnet_r=32.1, magnet_top_z=7.45, magnet_angles=(270.0, 30.0, 150.0),
    boss_mag=(29.6, 5.5, 5.75, 8.25), pocket_mag=(3.25, 1.7),
    nozzle_r=76.0, nozzle_gap=2.0, rib_n_noz=12, rib_w=1.5, rib_r0=72.5,
    ring_r_in=68.9, ring_land_r=68.8, land_wall_r_in=67.6, ring_bottom_z=-19.4, ring_bore_d=137.8, bead_in_d=dict(acetal=137.3, peek=137.4),
    relief_z=(-20.4, -17.9), bead=(0.2, 0.3),
    flat_z=-20.4, ledge_z=-21.4, ledge_r=(71.2, 75.5), flange_bottom_z=-22.2,
    pad_od=3.0, pad_id=2.0, pad_n=6, pad_len=8.0, pad_r=73.3,
    skirt_r=(70.85, 73.0), skirt_z_bot=-27.0, cap_shoulder_z=-21.4,
    cord_d=2.0, cord_groove_bottom_d=143.3, cord_z=-25.2,
    key_r_out=74.2, key_z=(-24.2, -22.2),
    frame_r=(69.2, 70.1), frame_z=(-31.0, -21.4), band_groove=0.1, frame_flange_r=73.0, frame_flange_t=1.0, band_t=0.8, comb_w=2.0,
    pack_r=69.0, pack_z=(-31.0, -21.0), pleat_pitch=3.0, pleat_n=46, media_t=0.45,
    # ---- basket M-K01
    bk_r_in=73.65, bk_t=1.0, bk_top_z=-22.5, bk_bead=(0.4, 1.0, -23.4), bk_bead_arcs=(3, 10.0), bk_ledge=(71.0, -31.05),
    bk_dish_under_z=-43.0, bk_flange_top_z=-35.65, bk_slots=116, bk_slot_w=1.5,
    # ---- interface upward (PROTO_BRIEF 10.8 item 2)
    puck_r=61.5, drum_z0=0.30, deck_z0_outer=10.2, guard_z=(9.5, 10.0), hall_r=32.1, hall_z=11.5,
    head_top_z=54.6,
)
R = P["gl_R"]
RH = P["gl_hole_d"] / 2
ZC = -sqrt(R * R - RH * RH)


def z_out(r):
    return ZC + sqrt(R * R - r * r)


def z_in(r, t=None):
    t = P["gl_t"] if t is None else t
    return ZC + sqrt((R - t) ** 2 - r * r)


def edge(od=None, t=None):
    od = P["gl_od"] if od is None else od
    t = P["gl_t"] if t is None else t
    s = od / 2 / R
    c = sqrt(1 - s * s)
    return dict(th=degrees(asin(s)), ro=od / 2, zo=ZC + R * c, ri=(R - t) * s, zi=ZC + (R - t) * c, s=s, c=c)


def hole(t=None):
    """Hole cut in the flat blank: its wall points at the sphere's centre.  Smallest diameter at the inner face."""
    t = P["gl_t"] if t is None else t
    th = asin(RH / (R - t))
    return dict(th=degrees(th), r_in=RH, z_in=ZC + (R - t) * cos(th), r_out=R * sin(th), z_out=ZC + R * cos(th))


def glass_mass(t, od=None, rho=2.5):
    od = P["gl_od"] if od is None else od
    return 2 * pi / 3 * (R ** 3 - (R - t) ** 3) * (cos(asin(RH / (R - t))) - cos(asin(od / 2 / R))) * rho / 1000.0


# =====================================================================================================
# 2. GLASS
# =====================================================================================================
say("=" * 110)
say("2. GLASS DOME M-D01")
E0, H0 = edge(), hole()
put("glass.edge_slope", E0["th"], "deg")
put("glass.outer_corner_r", E0["ro"], "mm")
put("glass.outer_corner_z", E0["zo"], "mm")
put("glass.inner_corner_r", E0["ri"], "mm")
put("glass.inner_corner_z", E0["zi"], "mm", "lowest point: the glass stands on it")
put("glass.plate_to_frame_zero", -E0["zi"], "mm", "plate to the outer sphere at r 46.0 (the frame's z 0)")
put("glass.hole_wall_slope", H0["th"], "deg")
put("glass.hole_d_outer_face_3.0", 2 * H0["r_out"], "mm", "the hole is wider at the outer face")
put("glass.hole_d_outer_face_4.2", 2 * hole(4.2)["r_out"], "mm")
put("glass.hole_upper_edge_z", H0["z_out"], "mm", "the real upper edge of the hole lies this far below the frame's z 0")
put("glass.C_on_drawing", H0["z_out"] - E0["zi"], "mm", "plate to the top face at the upper edge of the hole: 68.0 on the drawing")
put("glass.height_at_r100", z_out(100.0) - E0["zi"], "mm", "second check height on the drawing: 42.5")
put("glass.standing_height_to_apex", ZC + R - E0["zi"], "mm")
put("glass.hole_ratio", P["gl_hole_d"] / P["gl_od"], "", "rule of thumb 1/3")
for t in (3.0, 3.2, 4.0, 4.2):
    put("glass.mass_t%.1f" % t, glass_mass(t), "g")
check("collar dia 90.0 with its 0.8 band passes the smallest hole 92.0", 2 * P["collar_r_out"] + 2 * 0.8 <= P["gl_hole_d"] - 0.3,
      "%.1f in %.1f" % (2 * P["collar_r_out"] + 1.6, P["gl_hole_d"]))
check("drawing value C 68.0 = computed %.2f" % (H0["z_out"] - E0["zi"]), abs(H0["z_out"] - E0["zi"] - 68.0) < 0.05)

# =====================================================================================================
# 3. RIM
# =====================================================================================================
say("=" * 110)
say("3. RIM: seat ring M-D02, top ring M-D05, S1, S2, edge tube S3")
Z_SEAT = P["seat_z"]
Z_WEB_BOT = Z_SEAT + P["s1_t"]
Z_WEB_TOP = Z_WEB_BOT + P["web_t"]
Z_S2_TOP = Z_WEB_TOP + P["s2_squeezed"]
Z_ROOF = E0["zo"] + P["roof_above_corner"]
put("rim.z_web_top", Z_WEB_TOP, "mm", "web 1.2 everywhere, one plane")
put("rim.z_roof", Z_ROOF, "mm", "wall top = underside of the top ring")
put("rim.wall_height", Z_ROOF - Z_WEB_TOP, "mm", "drawing: 8.48 +-0.05")
check("3.0 mm glass at nominal diameter rests on S2 at the design height", abs(Z_S2_TOP - E0["zi"]) < 0.05)
TH = radians(E0["th"])


def gland(od=281.0, t=3.0, wave=0.0, s2=None, grow=0.0, at_roof=False, Rm=None):
    """The edge tube lies on S2 between the glass edge and the wall.  Returns its squeeze against the glass (interference of
    the free 6 mm circle with the glass), the top ring's distance from the glass, and where the tube is.
    grow: radial growth of the aluminium ring against the glass when hot.  Rm: outer radius of a factory's own mould (F25: low and tall moulds)."""
    s2 = P["s2_squeezed"] if s2 is None else s2
    e = edge(od, t)
    if Rm is not None:                                     # another sphere: only the edge slope and t * cos change (the glass stands on S2)
        s_ = od / 2 / Rm
        e = dict(th=degrees(asin(s_)), ro=od / 2, zi=0.0, zo=t * sqrt(1 - s_ * s_))
    lift = (Z_WEB_TOP + s2 + wave) - e["zi"]
    zo, ro = e["zo"] + lift, e["ro"]                       # outer corner in the rim
    th = radians(e["th"])
    rw = P["wall_r"][0] + grow
    cz = (Z_ROOF - 3.0) if at_roof else (Z_WEB_TOP + s2 + 3.0)   # tube centre: on S2, or pushed up under the roof
    cr = rw - 3.0
    # distance from the tube's centre to the glass: the outer surface above the corner, the edge face below it
    dx, dz = cr - ro, cz - zo
    along = -dx * cos(th) * 0 + (-dx * sin(pi / 2 - th) + dz * cos(pi / 2 - th))   # along the surface, up-inward from the corner
    u = (-cos(th), sin(th))                                # unit vector up the outer surface from the corner
    along = dx * u[0] + dz * u[1]
    if along >= 0:
        dist = abs(dx * u[1] - dz * u[0])
    else:
        dist = hypot(dx, dz)
    squeeze = 3.0 - dist
    r_glass_roof = ro - (Z_ROOF - zo) / tan(th)
    ring_gap = (P["top_r"][0] + grow - r_glass_roof) * sin(th)
    return dict(squeeze=squeeze, pct=100 * squeeze / 6.0, ring_gap=ring_gap, corner_to_wall=rw - ro, contact_above_corner=max(along, 0.0),
                tube_top_r=cr, tube_top_below_roof=Z_ROOF - (cz + 3.0), zo=zo)


CASES = [("nominal 3.0 / 281.0", dict()), ("dia 282", dict(od=282.0)), ("dia 280", dict(od=280.0)), ("2.8 mm", dict(t=2.8)),
         ("3.2 mm", dict(t=3.2)), ("4.0 mm", dict(t=4.0)), ("4.2 mm", dict(t=4.2)), ("edge +0.5", dict(wave=0.5)), ("edge -0.5", dict(wave=-0.5)),
         ("tightest: 282, 4.2, edge +0.5", dict(od=282.0, t=4.2, wave=0.5)), ("loosest: 280, 2.8, edge -0.5", dict(od=280.0, t=2.8, wave=-0.5)),
         ("S2 2.4 under thin narrow glass (3.4, 281.5)", dict(od=281.5, t=3.4, s2=2.35)),
         ("hot, gas medium, nominal glass", dict(grow=0.43)), ("hot, gas upper bound, loosest glass", dict(od=280.0, t=2.8, wave=-0.5, grow=0.58)),
         ("low mould (C -2), 4.2, dia 280, edge -0.5 (F25)", dict(od=280.0, t=4.2, wave=-0.5, Rm="low")),
         ("low mould (C -2), 2.8, dia 280, edge -0.5", dict(od=280.0, t=2.8, wave=-0.5, Rm="low")),
         ("tall mould (C +2), 4.2, dia 282, edge +0.5", dict(od=282.0, t=4.2, wave=0.5, Rm="tall"))]
GL = []
_RM = {}
for name, kw in CASES:
    if kw.get("Rm") in ("low", "tall"):                   # mould radius for C -2 / +2 at the same diameter (bisection, as dome_alt below)
        dH = -2.0 if kw["Rm"] == "low" else 2.0
        lo_, hi_ = 150.0, 230.0
        for _ in range(80):
            m_ = 0.5 * (lo_ + hi_)
            if sqrt(m_ * m_ - RH * RH) - sqrt(m_ * m_ - (kw["od"] / 2) ** 2) > -edge(kw["od"], 3.0)["zo"] + dH:
                lo_ = m_
            else:
                hi_ = m_
        kw = dict(kw, Rm=m_)
        _RM[name] = round(m_, 1)
    g = gland(**kw)
    f60 = interp(FE_TUBE_6x4, g["squeeze"]) * G60
    GL.append((name, g, f60))
    say("    %-44s tube squeezed %.2f mm (%4.1f %%)  %.2f N/mm at 60 A   top ring %.2f from the glass   corner to wall %.2f" % (
        name, g["squeeze"], g["pct"], f60, g["ring_gap"], g["corner_to_wall"]))
NUM["rim.mould_radii_low_tall"] = _RM
NUM["rim.gland_cases"] = [(n, round(g["squeeze"], 2), round(g["pct"], 1), round(f, 3), round(g["ring_gap"], 2)) for n, g, f in GL]
g0 = GL[0][1]
cold = [g for n, g, f in GL if "hot" not in n]
put("rim.tube_squeeze_nominal", g0["squeeze"], "mm", "%.0f %% of the 6 mm tube" % g0["pct"])
put("rim.tube_squeeze_min_cold", min(g["squeeze"] for g in cold), "mm")
put("rim.tube_squeeze_max", max(g["squeeze"] for g in cold), "mm")
L_TUBE = 2 * pi * (P["wall_r"][0] - 3.0)
put("rim.tube_length", L_TUBE, "mm", "centre line; cut 890 so that it lies against the wall")
F_RAD_NOM = interp(FE_TUBE_6x4, g0["squeeze"])
put("rim.tube_radial_force_nominal_60A", F_RAD_NOM * G60 * L_TUBE, "N", "EST, all round (it centres the glass)")
put("rim.tube_radial_force_nominal_70A", F_RAD_NOM * G70 * L_TUBE, "N", "the first-choice tube is 70 Shore A (R9)")
put("rim.glass_hold_down_nominal_60A", F_RAD_NOM * G60 * L_TUBE * 0.55, "N", "EST: the tube bears on the glass above its corner; about 0.55 of the push is downward")
check("the tube is squeezed 0.4 mm or more by every cold glass the arrival check accepts", min(g["squeeze"] for g in cold) >= 0.4,
      "min %.2f" % min(g["squeeze"] for g in cold))
check("the tube is never squeezed more than 3.0 mm (its bore is 4.0)", max(g["squeeze"] for g in cold) <= 3.0, "max %.2f" % max(g["squeeze"] for g in cold))
check("ONE PLACE, top: the free tube's top lies 2 mm or more outboard of the top ring's bore (the ring covers it)",
      g0["tube_top_r"] - P["top_r"][0] >= 2.0, "tube top at r %.1f, bore r %.1f" % (g0["tube_top_r"], P["top_r"][0]))
check("ONE PLACE, bottom: the seat gasket S2 reaches the wall (0.2 gap): the tube cannot drop beside the glass edge",
      P["wall_r"][0] - P["s2_r"][1] <= 0.25 and P["s2_r"][0] < E0["ri"] - 3.0)
check("the tube lying on S2 does not touch the roof (the ring closes on metal without squeezing it): 0.5 mm or more of room",
      g0["tube_top_below_roof"] >= 0.5, "%.2f" % g0["tube_top_below_roof"])
check("top ring 0.4 mm or more from the glass, square to it, at the tightest glass", min(g["ring_gap"] for g in cold) >= 0.4,
      "min %.2f (nominal %.2f)" % (min(g["ring_gap"] for g in cold), g0["ring_gap"]))
check("glass corner 1.5 mm or more from the aluminium wall at every glass", min(g["corner_to_wall"] for n, g, f in GL) >= 1.5)
# top ring bore against the smallest glass, hot (A-11): diameters
for nm, t_ring, t_glass in (("cold", 20.0, 20.0), ("induction", 110.0, 95.0), ("gas medium", 200.0, 150.0), ("gas upper bound", 245.0, 150.0)):
    d = 280.0 * (1 + 9.0e-6 * (t_glass - 20)) - (2 * P["top_r"][0] + 0.2) * (1 + 23.6e-6 * (t_ring - 20))
    say("    smallest glass (280.0) minus the top ring's bore (278.0 +0.2), %-16s %+.2f mm" % (nm, d))
    NUM["rim.glass_minus_bore_%s" % nm] = round(d, 2)
check("the smallest glass stays larger than the top ring's bore at the gas upper bound (held by metal)", NUM["rim.glass_minus_bore_gas upper bound"] >= 0.5)
# rim screws: M3 x 10 countersunk, tapped right through the boss and the web
for nm, dk in (("largest head (6.72 sharp)", 6.72), ("smallest real head (5.6, check A)", 5.6)):
    for cs in P["csk_d"]:
        proud = (dk - cs) / 2
        say("    countersink %.1f, %-34s head %+.2f mm (+ proud, - under flush)" % (cs, nm, proud))
        NUM["rim.head_proud_%s_%.1f" % (nm[:8], cs)] = round(proud, 2)
check("a real M3 head sits between 0.1 proud and 0.5 under flush in a dia 6.5 +0.1 / 0 countersink",
      (6.72 - P["csk_d"][0]) / 2 <= 0.115 and (5.6 - P["csk_d"][1]) / 2 >= -0.5)
reach = 10.29 - P["top_t"] + (6.72 - P["csk_d"][0]) / 2
thread_path = (Z_ROOF - Z_WEB_TOP) + P["web_t"]
put("rim.screw_reach_below_ring_max", reach, "mm", "M3 x 10, +0.29 long, head at its highest")
put("rim.thread_path_boss_and_web", thread_path, "mm", "tapped right through; S1 (2.0) below")
check("rim screws cannot bottom (tapped through; the tip stays inside the web)", reach < thread_path)
check("rim screws engage 6 mm or more of thread", (9.71 - P["top_t"] - 0.5) >= 6.0)
g_roof = gland(od=280.0, t=2.8, wave=-0.5, at_roof=True)
put("rim.tube_squeeze_loosest_if_pushed_up_to_the_roof", g_roof["squeeze"], "mm", "it still touches the glass")
check("the tube still touches the loosest glass if it has been pushed up under the roof", g_roof["squeeze"] > 0.2)

# =====================================================================================================
# 4. HUB M-H01, CLAMP NUT M-H02
# =====================================================================================================
say("=" * 110)
say("4. HUB AND NUT")
TH_P = P["thread_pitch"]
ROOT_R = P["thread_major_d"] / 2 - 0.61343 * TH_P
put("thread.ext_root_d", 2 * ROOT_R, "mm", "M87.6 x 1.5")
put("hub.sleeve_wall_under_thread_root", ROOT_R - P["sleeve_r_in"], "mm")
put("hub.neck_at_relief_groove", P["relief_groove_d"] / 2 - P["sleeve_r_in"], "mm", "groove dia 85.8; the R3 of the annulus mouth starts above it, at z 1.5")
put("nut.collar_wall_outside_thread", P["collar_r_out"] - (P["thread_major_d"] / 2 + 0.15), "mm")


def nut_shift(t):
    """How much lower (+) the nut sits than with 3.0 mm glass."""
    return z_in(46.0, 3.0) - z_in(46.0, t)


def turns(t):
    collar_top = -P["collar_top_below_glass_top"] - nut_shift(t)
    return (collar_top - P["sleeve_z_bot"]) / TH_P


for t in (2.8, 3.0, 3.2, 4.0, 4.2):
    say("    glass %.1f: nut %+.2f mm lower; thread engaged %.1f turns" % (t, nut_shift(t), turns(t)))
    NUM["nut.turns_t%.1f" % t] = round(turns(t), 2)
    NUM["nut.shift_t%.1f" % t] = round(nut_shift(t), 3)
check("thread engaged 3 turns or more at 4.2 mm glass", turns(4.2) >= 3.0, "%.1f" % turns(4.2))
# clearances between the nut and the hub (A-06): spokes and lumps under the sleeve end, bayonet ring under the well
SHEET = 0.19        # thin sheets: G1 -0.16 (10 %), G2 -0.03 squeeze: the nut comes this much closer to the hub (check A)
for t in (3.0, 2.8):
    up = -nut_shift(t)                                   # nut higher with thin glass
    c_spoke = P["sleeve_z_bot"] - (P["spoke_z"][1] + up)
    c_lump = P["sleeve_z_bot"] - (P["lump_z"][1] + up)
    c_ring = P["well_z_bot"] - (P["bay_z"][1] + up)
    say("    glass %.1f: sleeve end to spokes %.2f, to lock lumps %.2f; well to bayonet ring %.2f (thin sheets take %.2f more)" % (t, c_spoke, c_lump, c_ring, SHEET))
    NUM["nut.clear_spoke_t%.1f" % t] = round(c_spoke, 2)
    NUM["nut.clear_ring_t%.1f" % t] = round(c_ring, 2)
check("1.0 mm or more between nut and hub at 3.0 mm glass (A-06)", NUM["nut.clear_spoke_t3.0"] >= 1.0 and NUM["nut.clear_ring_t3.0"] >= 1.0)
check("nut still clear of the hub at 2.8 mm glass with thin sheets and +-0.2 on both parts", NUM["nut.clear_spoke_t2.8"] - SHEET - 0.4 > 0.1,
      "%.2f left" % (NUM["nut.clear_spoke_t2.8"] - SHEET - 0.4))
# the lock: an M3 x 6 dog-point screw in a lump of the nut, run up into one of 12 notches in the sleeve's end
offs = sorted(a % 30.0 for a in P["spoke_angles"])
put("lock.screw_offsets_within_a_notch_pitch", "%s deg" % offs, "", "12 notches every 30 deg: one screw meets a notch every 10 deg of nut position")
check("the three lock screws are 10 degrees out of step", [round(b - a) for a, b in zip(offs, offs[1:])] == [10, 10])
put("lock.nut_travel_per_10_deg", TH_P * 10 / 360, "mm")
notch_roof = P["sleeve_z_bot"] + P["notch"][1]
for t in (2.8, 3.0, 4.2):
    lump_top = P["lump_z"][1] - nut_shift(t)
    lump_bot = P["lump_z"][0] - nut_shift(t)
    tip = notch_roof - 0.125                               # dog run up until it touches, then backed off a quarter turn (pitch 0.5)
    bottom = tip - P["lock_screw_len"]
    in_notch = tip - P["sleeve_z_bot"]
    thread_top = tip - P["lock_dog"][1]                    # threaded part of the screw: below the dog
    engaged = min(thread_top, lump_top) - max(bottom, lump_bot)
    say("    glass %.1f: dog %.2f mm into the notch; %.2f mm of thread in the lump; screw end %.2f below the lump" % (t, in_notch, engaged, lump_bot - bottom))
    NUM["lock.engaged_t%.1f" % t] = round(engaged, 2)
    NUM["lock.in_notch_t%.1f" % t] = round(in_notch, 2)
check("lock screw: 1.0 mm or more in the notch and 2.5 mm or more of thread in the lump from 2.8 to 4.2 mm glass",
      all(NUM["lock.engaged_t%.1f" % t] >= 2.5 and NUM["lock.in_notch_t%.1f" % t] >= 1.0 for t in (2.8, 3.0, 4.2)))
check("lock screw M3 x 6 ISO 4028: its dog (1.5 to 1.75 long, dia 1.75 to 2.0 [web: Accu SSD-M3-6-A2 listing]) is longer than the notch is deep and narrower than it: the tip stops on the notch roof",
      1.5 > P["notch"][1] and 2.0 < P["notch"][0])
put("lock.dog_bearing_at_12Nm", 12.0 / (P["lump_r"] / 1000) / (P["lock_dog"][0] * 1.0), "MPa", "one dog, 1.0 mm in the notch; 6061 bearing yield about 380 (check A: 140 at 2 mm of depth)")
# the spring under the hub flange: one ring of the 3 x 2 tube beside the narrowed gasket G1
SPRING_SQ = P["pad_od"] - (P["g1_sq"] + P["spring_groove"][1])
L_SPRING = 2 * pi * P["spring_r"]
F_SPRING = interp(FE_TUBE_3x2, SPRING_SQ) * G60 * L_SPRING
put("hub.spring_ring_squeeze", SPRING_SQ, "mm", "3 x 2 tube in a 0.2 deep groove, G1 (1.5 squeezed) as the stop")
put("hub.spring_ring_length", L_SPRING, "mm")
put("hub.spring_ring_force_60A", F_SPRING, "N", "EST; it keeps the joint loaded when the flat gaskets have set")
put("hub.torque_before_it_turns_in_the_hole_dry", F_SPRING * 0.6 * 0.104 / 2 + F_SPRING * 0.6 * 0.104 / 2, "N m", "EST, friction 0.6 on both faces of the glass at r 52; about a third of it when greasy")
# tightening torque and the glass
F_AX = 115.0
put("nut.clamp_at_4Nm", F_AX, "N", "check A: 78 to 234 N depending on the gaskets' friction")
# the last 10 degrees to a notch are turned with the nut key alone (lid upside down): does the hub stay still?
T_THREAD = F_AX * (TH_P / (2 * pi) + 0.12 * (P["thread_major_d"] / 2 - 0.49) / cos(radians(30))) / 1000
T_GRIP_DRY, T_GRIP_GREASY = F_AX * 0.6 * 0.050, F_AX * 0.2 * 0.050
put("nut.thread_torque_at_the_clamp", T_THREAD, "N m", "EST, greased thread, friction 0.12")
put("hub.grip_on_the_glass_dry", T_GRIP_DRY, "N m", "EST, friction 0.6 under the flange at r 50; %.1f N m if the gaskets are greasy" % T_GRIP_GREASY)
check("the hub stays still when the clamped nut is turned on with the nut key alone (dry gaskets: 2 times or more)", T_GRIP_DRY >= 2 * T_THREAD)
check("the three sight notches stand 30 degrees after the three lumps (a hub notch under a lump shows as a notch at the sight)",
      sorted((a - b) % 360 for a, b in zip(P["sight_angles"], P["spoke_angles"])) == [30.0, 30.0, 30.0])
put("nut.pressure_on_glass_at_4Nm", 234.0 / (pi * (54.0 ** 2 - 50.0 ** 2)), "MPa", "narrowed G1 (r 50 to 54), highest clamp")


def roof(r):
    r0, z0, r1, z1 = P["nut_roof"]
    if r <= r0:
        return P["sleeve_z_bot"]
    if r <= P["nut_lip_r"]:
        return z0 - (r - r0) * (z0 - z1) / (r1 - r0)
    return z_in(r)


Z_LIP = z_in(P["nozzle_r"] - 0.5) - P["nozzle_gap"]


def floor(r):
    (r0c, z0c), (r1c, z1c) = P["cap_cone"]
    if r <= 40.0:
        return P["cap_inner_top"]
    if r <= r0c:
        return P["cap_inner_top"] + (r - 40.0) * (z0c - P["cap_inner_top"]) / (r0c - 40.0)
    if r <= r1c:
        return z0c + (r - r0c) * (z1c - z0c) / (r1c - r0c)
    return z1c + (r - r1c) * (Z_LIP - z1c) / (P["nozzle_r"] - 0.5 - r1c)


put("nut.roof_step_at_lip", P["nut_lip_t"] + P["g2_sq"], "mm", "lip edge 0.8 (JLCCNC minimum); V4 0.7")
put("nut.post_tip_z", floor(P["post_r"] - 1.5) + P["post_clear"], "mm")
# the nut key (disc dia 128 under the glass, on the posts): clear of the glass and of the nut's lip
key_top = floor(P["post_r"] - 1.5) + P["post_clear"] + 2.5      # the disc sits 2.5 mm up the posts
r_k = P["key_disc_d"] / 2
put("key.top_face_z", key_top, "mm")
put("key.edge_to_glass", z_in(r_k) - key_top, "mm", "disc edge r 64 under the inner surface")
put("key.to_nut_lip", roof(62.0) - key_top, "mm")
check("nut key clear of the glass by 2 mm or more and of the nut's lip by 1 mm or more", z_in(r_k) - key_top >= 2.0 and roof(62.0) - key_top >= 1.0)

# =====================================================================================================
# 5. CARTRIDGE (all heights LOCKED: ear underside at the bottom of the detent)
# =====================================================================================================
say("=" * 110)
say("5. CARTRIDGE")
ear_w, ear_h, ear_p = P["ear"]
slot_floor, slot_roof = P["bay_slot_z"]
dip_floor = slot_floor - P["bay_dip"]
ear_top_locked = P["ear_under_z"] + ear_h
put("ear.underside_locked", P["ear_under_z"], "mm", "= bottom of the 0.3 detent dip")
put("ear.axial_play_on_the_slot_floor", slot_roof - (slot_floor + ear_h), "mm", "while turning")
put("ear.top_below_slot_roof_locked", slot_roof - ear_top_locked, "mm")
ear_tip = P["chim_r"][1] + ear_p
put("ear.radial_engagement", ear_tip - P["bay_r"][0], "mm")
put("ear.tip_to_slot_bottom", P["bay_r"][0] + P["bay_slot_depth"] - ear_tip, "mm")
check("ear in its slot AXIALLY: 0.3 play on the floor, locked in the dip, ring wall 0.9 above and below the slot",
      abs(dip_floor - P["ear_under_z"]) < 1e-9 and slot_roof - (slot_floor + ear_h) >= 0.25 and P["bay_z"][1] - slot_roof >= 0.8 and dip_floor - P["bay_z"][0] >= 0.8)
check("ear in its slot RADIALLY: 0.8 engaged, 0.2 or more off the slot bottom, 0.8 of ring left behind the slot",
      ear_tip - P["bay_r"][0] >= 0.8 and P["bay_r"][0] + P["bay_slot_depth"] - ear_tip >= 0.2 and P["bay_r"][1] - P["bay_r"][0] - P["bay_slot_depth"] >= 0.8 - 1e-9)
put("ear.bending_at_hard_set_down", 95.0, "MPa", "check A: 76 N per ear; 6061 yield 276")
put("cap.inner_top_to_bayonet_ring_locked", P["bay_z"][0] - P["cap_inner_top"], "mm")
put("cap.inner_top_to_bayonet_ring_while_turning", P["bay_z"][0] - P["cap_inner_top"] - P["bay_dip"], "mm")
# ---- the lock screw's lower end against the cap, and why only ONE lock screw is fitted
r_edge = P["lump_r"] - 1.5                                  # inner edge of the M3 screw: the cap is highest there
screw_bot = notch_roof - 0.125 - P["lock_screw_len"]        # the fitted screw is fixed to the hub
for t in (2.8, 3.0, 4.2):
    cap_turn = floor(r_edge) - nut_shift(t) + P["bay_dip"]                        # the cap hangs on the nut; 0.3 higher while it is turned
    cap_up = cap_turn + (slot_roof - (slot_floor + ear_h))                         # pushed up until the ears meet the slot roof
    NUM["lock.screw_end_to_cap_t%.1f" % t] = (round(screw_bot - (floor(r_edge) - nut_shift(t)), 2), round(screw_bot - cap_turn, 2), round(screw_bot - cap_up, 2))
    say("    glass %.1f: lock screw's lower end above the cap: %.2f locked, %.2f while turning, %.2f with the cap pushed up to the slot roof"
        % ((t,) + NUM["lock.screw_end_to_cap_t%.1f" % t]))
check("the fitted lock screw stays 0.4 or more above the cap in every state from 2.8 to 4.2 mm glass", min(NUM["lock.screw_end_to_cap_t%.1f" % t][2] for t in (2.8, 3.0, 4.2)) >= 0.4)
put("lock.lump_to_cap_while_turning", P["lump_z"][0] - (floor(P["lump_r"] - P["lump_d"] / 2) + P["bay_dip"]), "mm")
room_parked = (P["sleeve_z_bot"] - 0.2) - (floor(r_edge) + P["bay_dip"] + 0.2)
put("lock.room_for_a_parked_screw_t3.0", room_parked, "mm", "between the cap while it is turned and the sleeve's end, 0.2 clear at each end: a 6.0 mm screw does not fit")
check("a second, parked lock screw does NOT fit at 3.0 mm glass: ONE screw is fitted, the other two lumps stay empty", room_parked < P["lock_screw_len"])
# ---- the nozzle ring's float.  Stack as check A wrote it (1d), worst and root-sum-square
FLOAT = [("G2 sheet and its squeeze (sheet measured on arrival)", 0.10, 0.10), ("G2 uneven round the nut, seen at r 74", 0.04, 0.04),
         ("nut: seat to the three slot floors (three-point lever)", 0.12, 0.09), ("three ear heights (lever)", 0.12, 0.09),
         ("cap: ledge", 0.05, 0.05), ("ring: bottom to rib tips (two set-ups in plastic: check A Part 2)", 0.10, 0.10), ("dome form, C +-2", 0.172, 0.172),
         ("glass 4.2 instead of 3.0", 0.069, 0.069), ("waviness of the glass", 0.15, 0.15),
         ("sideways play of chimney and ring (the ring tilts 0.14 deg)", 0.18, 0.09)]
F_WORST = sum(a for _, a, b in FLOAT)
F_RSS = sqrt(sum(b * b for _, a, b in FLOAT))
put("float.worst", F_WORST, "mm", "+-, arithmetic (check A: 1.05 with 0.05 for the ring's own height; 0.10 is what two set-ups give)")
put("float.rss", F_RSS, "mm", "+-, root-sum-square (check A: 0.31)")
bead_top = P["ring_bottom_z"] + P["bead"][1]
UP = P["relief_z"][1] - bead_top
DOWN = P["ring_bottom_z"] - P["flat_z"]
put("ring.travel_up_locked", UP, "mm", "until the snap bead meets the end of the relief")
put("ring.travel_down_locked", DOWN, "mm", "until the ring sits on the cap's flat")
check("nozzle ring: 1.0 mm or more of travel upward when locked (A-03)", UP >= 1.0)
check("nozzle ring travel covers the root-sum-square stack 3 times, up and down", UP >= 3 * F_RSS and DOWN >= 3 * F_RSS)
put("ring.shortfall_at_the_arithmetic_worst", max(0.0, F_WORST - min(UP, DOWN)), "mm", "the ten errors all at their limits, all one way")
put("ring.sideways_play_on_land", P["ring_r_in"] - P["ring_land_r"], "mm", "per side, PEEK ring cold")
# ---- spring: full ring of the 3 x 2 tube (ruled first choice) against 40 N, then the fall-back: six pads on an open ledge
PAD_NOM = P["pad_od"] - (P["ring_bottom_z"] - P["ledge_z"])
put("pad.squeeze_locked", PAD_NOM, "mm")
L_FULL = 2 * pi * P["pad_r"]
W_CART = 2.5                                              # N: cartridge and basket carried while locking (EST)
say("    FULL RING of the 3 x 2 tube (%.0f mm) as the spring: push to lock = tube force + %.1f N of weight" % (L_FULL, W_CART))
full = {}
for nm, s in (("locked, nominal", PAD_NOM), ("while turning (0.3 higher), nominal", PAD_NOM + 0.3), ("while turning, root-sum-square high", PAD_NOM + 0.3 + F_RSS),
              ("while turning, arithmetic worst", PAD_NOM + 0.3 + F_WORST)):
    f60, f70 = interp(FE_TUBE_3x2, s) * G60 * L_FULL, interp(FE_TUBE_3x2, s) * G70 * L_FULL
    full[nm] = (f60 + W_CART, f70 + W_CART)
    say("      %-40s squeeze %.2f: %.0f N at 60 Shore A, %.0f N at 70" % (nm, s, f60 + W_CART, f70 + W_CART))
NUM["fullring.push"] = {k: (round(a), round(b)) for k, (a, b) in full.items()}
FULL_OK = full["while turning, arithmetic worst"][0] <= 40.0
put("fullring.meets_40N_at_the_worst_stack", "yes" if FULL_OK else "NO", "", "ruling 10.9: if not, six pads bonded on an open ledge")
say("    SIX PADS (8 mm each, bonded on the open ledge): %.0f mm of tube" % (P["pad_n"] * P["pad_len"]))
L_PADS = P["pad_n"] * P["pad_len"]
pads = {}
for nm, s in (("locked, nominal", PAD_NOM), ("locked, root-sum-square low", PAD_NOM - F_RSS), ("locked, root-sum-square high", PAD_NOM + F_RSS),
              ("while turning, nominal", PAD_NOM + 0.3), ("while turning, root-sum-square high", PAD_NOM + 0.3 + F_RSS), ("pads flat (1.8)", 1.8)):
    f60, f70 = interp(FE_TUBE_3x2, s) * G60 * L_PADS, interp(FE_TUBE_3x2, s) * G70 * L_PADS
    pads[nm] = (f60, f70)
    say("      %-40s squeeze %.2f: %.1f N at 60 Shore A, %.1f N at 70" % (nm, s, f60, f70))
NUM["pads.force"] = {k: (round(a, 1), round(b, 1)) for k, (a, b) in pads.items()}
PUSH = pads["pads flat (1.8)"][1] + W_CART
put("lock.push_force_worst_with_pads", PUSH, "N", "pads flat, 70 Shore A, plus the cartridge's weight")
put("lock.push_force_nominal_with_pads", pads["while turning, nominal"][0] + W_CART, "N")
check("the full tube ring does NOT keep the push under 40 N at the worst stack: the fall-back (six pads) is used", not FULL_OK)
check("push to lock the cartridge 40 N or less at the worst stack with the six pads", PUSH <= 40.0, "%.0f N" % PUSH)
check("pad preload at the root-sum-square low end 20 times the ring's weight (0.07 N) or more", pads["locked, root-sum-square low"][0] >= 1.4)
# ---- leak past the ring's bore (check A, EST): share of the fresh air that misses the nozzle
NUM["ring.leak_share_percent"] = {"PEEK or acetal cold (0.10 per side)": 0.7, "PEEK 100 C": 6, "PEEK 138 C": 9, "acetal 100 C (bore 137.8)": 25}
say("    leak under the ring (check A): 0.7 % cold; PEEK 6 % at 100 C, 9 % at 138 C; acetal 25 % at 100 C: the pads do not seal it")
# ---- bore and bead of the plastic ring on the aluminium land against temperature (EST: expansion values from data sheets)
A_AL, A_POM, A_PEEK = 23.6e-6, 110e-6, 47e-6
LEAK_PTS = [(0.10, 0.7), (0.229, 6.0), (0.290, 9.0), (0.576, 25.0)]     # check A's four estimates: radial gap (mm) -> share (%)


def leak_share(g):
    """Log-log interpolation through check A's four points (EST)."""
    from math import log, exp
    pts = LEAK_PTS
    if g <= pts[0][0]:
        return pts[0][1] * (g / pts[0][0]) ** 3
    for (g0_, s0_), (g1_, s1_) in zip(pts, pts[1:]):
        if g <= g1_:
            return exp(log(s0_) + (log(s1_) - log(s0_)) * (log(g) - log(g0_)) / (log(g1_) - log(g0_)))
    (g0_, s0_), (g1_, s1_) = pts[-2], pts[-1]
    return min(60.0, exp(log(s1_) + (log(s1_) - log(s0_)) / (log(g1_) - log(g0_)) * (log(g) - log(g1_))))


RING_FIT = {}
for mat, a_r in (("acetal", A_POM), ("peek", A_PEEK)):
    g20 = P["ring_bore_d"] / 2 - P["ring_land_r"]                 # radial gap at 20 C, bore at its low limit
    per_k = (a_r - A_AL) * P["ring_land_r"]                       # the gap grows this much per kelvin
    t_grip = 20.0 - g20 / per_k                                   # below this the ring grips the land
    overlap = P["ring_land_r"] - P["bead_in_d"][mat] / 2          # the bead reaches this far under the land's edge
    t_bead = 20.0 + overlap / per_k                               # above this the bead no longer holds the ring on the cap
    row = dict(gap20=round(g20, 3), per_K=round(per_k, 5), grips_below_C=round(t_grip), bead_overlap=round(overlap, 3), bead_lets_go_above_C=round(t_bead))
    for T in (20, 60, 100, 138):
        g = g20 + per_k * (T - 20)
        row["gap_%dC" % T] = round(g, 2)
        row["leak_%dC_percent" % T] = round(leak_share(g), 1)
    RING_FIT[mat] = row
    say("    %-6s ring, bore dia %.1f: gap %.2f at 20 C, %.2f at 60 C, %.2f at 100 C; grips the land below %d C; bead lets go above %d C; leak %.1f / %.0f / %.0f %% (20 / 60 / 100 C, EST)"
        % (mat, P["ring_bore_d"], g20, row["gap_60C"], row["gap_100C"], row["grips_below_C"], row["bead_lets_go_above_C"], row["leak_20C_percent"], row["leak_60C_percent"], row["leak_100C_percent"]))
NUM["ring.fit_on_land"] = RING_FIT
g138 = 138.0 / 2 - P["ring_land_r"]
NUM["ring.acetal_bore_138.0_instead"] = dict(leak_20C=round(leak_share(g138), 1), leak_60C=round(leak_share(g138 + (A_POM - A_AL) * P["ring_land_r"] * 40), 1),
                                              leak_100C=round(leak_share(g138 + (A_POM - A_AL) * P["ring_land_r"] * 80), 1), grips_below_C=round(20 - g138 / ((A_POM - A_AL) * P["ring_land_r"])))
say("    a larger acetal bore (dia 138.0) was weighed and refused: leak %s" % NUM["ring.acetal_bore_138.0_instead"])
# ---- ring material decision (closing check, 28 Nov): the ring's temperature on induction from the definition's own temperatures
# (section 8, induction column: fresh air ~ hub and nut 37 to 41 C; cap 72 to 102 C; dome air at the nose ~ glass inner face 87 to 104 C),
# then the share of the fresh air that bypasses the nozzle for an ACETAL ring whose bore is sized to slide freely at 15 C.  All EST.
K_AIR, K_POM, K_PEEK, H_BOT, H_NOSE = 0.029, 0.31, 0.25, 21.0, 30.0       # W/m K; W/m2 K (2 mm of air plus radiation; jet-swept nose)
_top_path = [(68.9, floor(68.9)), (74.0, -17.9), (75.5, Z_LIP), (76.0, Z_LIP - 0.6)]
A_TOP = sum(2 * pi * 0.5 * (r0 + r1) * hypot(r1 - r0, z1 - z0) for (r0, z0), (r1, z1) in zip(_top_path, _top_path[1:])) * 1e-6
A_BORE = 2 * pi * P["ring_r_in"] * (floor(68.9) - P["ring_bottom_z"]) * 1e-6
A_BOT = pi * (75.5 ** 2 - P["ring_r_in"] ** 2) * 1e-6
A_NOSE = 2 * pi * 75.7 * (0.78 + (Z_LIP - 1.2 - P["ring_bottom_z"])) * 1e-6
A_COND, L_COND = 2 * pi * 70.5 * 1.9e-3 * 1e-3, 3.3e-3                    # ring body from the bore to its middle
RING_T = {}
for nm, h_top, t_f, t_cap, t_dome, gap_b in (("low", 50.0, 37.0, 72.0, 87.0, 0.10), ("mid", 42.0, 39.0, 87.0, 95.0, 0.20), ("high", 35.0, 41.0, 102.0, 104.0, 0.30)):
    g_top, g_bot, g_nose = h_top * A_TOP, H_BOT * A_BOT, H_NOSE * A_NOSE
    g_bore = 1 / (1 / (K_AIR / (gap_b * 1e-3) * A_BORE) + 1 / (K_POM * A_COND / L_COND))
    t_r = (g_top * t_f + (g_bore + g_bot) * t_cap + g_nose * t_dome) / (g_top + g_bore + g_bot + g_nose)
    RING_T[nm] = dict(ring=round(t_r, 1), cap=t_cap, fresh=t_f, dome=t_dome, h_top=h_top,
                      G_W_per_K=dict(top=round(g_top, 3), bore=round(g_bore, 3), bottom=round(g_bot, 3), nose=round(g_nose, 3)))
    say("    nozzle ring on induction, %-4s estimate: fresh air %.0f C, cap %.0f C, dome air %.0f C -> ring %.0f C (EST)" % (nm, t_f, t_cap, t_dome, t_r))
NUM["ring.temperature_induction_C"] = RING_T
GAP_10PCT = 0.311                                          # radial gap at which leak_share() reaches 10 %
put("ring.gap_for_10_percent_bypass", GAP_10PCT, "mm", "per side; check A's leak points, log-log")
check("10 %% bypass gap is %.3f mm (leak_share)" % GAP_10PCT, abs(leak_share(GAP_10PCT) - 10.0) < 0.1)
LAND_D = (2 * P["ring_land_r"] - 0.05, 2 * P["ring_land_r"])               # land dia 137.60 0 / -0.05


def bypass(mat_alpha, bore_min, t_ring, t_cap, loose=True):
    """Radial gap and bypass share; bore +0.05 / 0, land 0 / -0.05.  loose: bore at its top limit, land at its bottom limit."""
    g20 = ((bore_min + 0.05) - LAND_D[0]) / 2 if loose else (bore_min - LAND_D[1]) / 2
    g = g20 + P["ring_land_r"] * (mat_alpha * (t_ring - 20) - A_AL * (t_cap - 20))
    return g, leak_share(g) if g > 0 else 0.0


# acetal bore sized so that the TIGHT pair (bore at its low limit, land at its top limit) still has 0.010 per side at 15 C
# (a washer 2.2 long on dia 137.7 binds below L^2 / 2D = 0.018 on the diameter)
ACETAL_BORE = LAND_D[1] + 2 * (0.010 + (A_POM - A_AL) * P["ring_land_r"] * 5.0)
ACETAL_BORE = round(ACETAL_BORE + 0.0049, 2)
DEC = {}
for mat, a_r, bore in (("acetal, bore sized for 15 C", A_POM, ACETAL_BORE), ("PEEK, bore 137.80", A_PEEK, P["ring_bore_d"]), ("acetal, bore 137.80 (cold-check ring)", A_POM, P["ring_bore_d"])):
    g15, _ = bypass(a_r, bore, 15.0, 15.0, loose=False)
    row = dict(bore=bore, tight_gap_15C=round(g15, 3))
    for nm in ("low", "mid", "high"):
        rt = RING_T[nm]
        g_n = 0.5 * (bypass(a_r, bore, rt["ring"], rt["cap"], False)[0] + bypass(a_r, bore, rt["ring"], rt["cap"], True)[0])
        g_l, s_l = bypass(a_r, bore, rt["ring"], rt["cap"], True)
        row[nm] = dict(gap_nominal=round(g_n, 3), bypass_nominal=round(leak_share(g_n), 1), gap_loose=round(g_l, 3), bypass_loose=round(s_l, 1))
    g_gas, s_gas = bypass(a_r, bore, 138.0, 166.0, True)
    row["gas_medium_loose"] = dict(gap=round(g_gas, 3), bypass=round(s_gas, 1))
    DEC[mat] = row
    say("    %-28s bore %.2f +0.05/0: 0.%03d per side at 15 C (tight pair); bypass on induction, nominal / loose: low %.1f / %.1f %%, mid %.1f / %.1f %%, high %.1f / %.1f %%; gas medium %.1f %% (EST)"
        % (mat, bore, round(g15 * 1000), row["low"]["bypass_nominal"], row["low"]["bypass_loose"], row["mid"]["bypass_nominal"], row["mid"]["bypass_loose"],
           row["high"]["bypass_nominal"], row["high"]["bypass_loose"], s_gas))
NUM["ring.material_decision_numbers"] = DEC
AC = DEC["acetal, bore sized for 15 C"]
ACETAL_OK = AC["tight_gap_15C"] >= 0.009 and AC["high"]["bypass_loose"] <= 10.0
PK = DEC["PEEK, bore 137.80"]
PEEK_OK = PK["tight_gap_15C"] >= 0.009 and PK["high"]["bypass_loose"] <= 10.0
put("ring.decision", "PEEK baseline (outside shop); acetal for cold fit checks" if not ACETAL_OK else "acetal baseline", "",
    "rule: bypass 10 % or less on induction (high estimate, loose pair), free at 15 C (tight pair)")
check("ACETAL cannot keep the bypass at 10 %% or less on induction (high estimate %.0f C, loose pair: %.1f %%; mid %.1f %%): PEEK is the baseline ring"
      % (RING_T["high"]["ring"], AC["high"]["bypass_loose"], AC["mid"]["bypass_loose"]), not ACETAL_OK)
check("PEEK ring (bore 137.80): free at 15 C and bypass 10 %% or less on induction at the high estimate (%.1f %%)" % PK["high"]["bypass_loose"], PEEK_OK)
check("the plastic ring is free on the land from 5 C upward (both materials)", max(RING_FIT[m_]["grips_below_C"] for m_ in RING_FIT) <= 5)
check("the bead overlaps the land by 0.10 or more and snaps over it with 0.5 % of hoop strain or less", all(0.10 <= RING_FIT[m_]["bead_overlap"] <= 0.005 * P["ring_land_r"] for m_ in RING_FIT))
# ---- nozzle gap on other inner spheres (ribs 3 mm long follow the glass)
def gap_at_crest(Ri):
    zi_ = lambda r, Rr: sqrt(Rr * Rr - r * r)            # noqa: E731
    rs = [P["rib_r0"] + i * (P["nozzle_r"] - 0.55 - P["rib_r0"]) / 20 for i in range(21)]
    off = min(zi_(r, Ri) - zi_(r, 169.0) for r in rs)
    return P["nozzle_gap"] + (zi_(75.5, Ri) - zi_(75.5, 169.0)) - off


def dome_alt(dH):
    ro, target = P["gl_od"] / 2, -E0["zo"] + dH
    lo, hi = 150.0, 230.0
    for _ in range(80):
        m_ = 0.5 * (lo + hi)
        if sqrt(m_ * m_ - RH * RH) - sqrt(m_ * m_ - ro * ro) > target:
            lo = m_
        else:
            hi = m_
    return m_


gaps = [gap_at_crest(x) for x in (168.0, 167.8, 169.2, dome_alt(2.0) - 3.0, dome_alt(-2.0) - 3.0, dome_alt(-2.0) - 4.2)]
put("nozzle.gap_min", min(gaps), "mm")
put("nozzle.gap_max", max(gaps), "mm", "provided the ribs reach the glass (the float above)")
check("nozzle gap 2.00 +0.08 / -0.05 on every accepted dome", min(gaps) >= 1.95 and max(gaps) <= 2.08)
A_NOZ = (2 * pi * (P["nozzle_r"] - 0.5) - P["rib_n_noz"] * P["rib_w"]) * P["nozzle_gap"]
# ---- magnets and Hall switch (brief 10.8: magnets r 32.1, face z 7.45; element r 32.1, z 11.5 or lower)
def b_axis(z, Br=1.30):
    rad, t = P["magnet_d"] / 2, P["magnet_t"]
    return Br / 2 * ((z + t) / hypot(z + t, rad) - z / hypot(z, rad)) * 1000.0


def b_off(z, off):
    return b_axis(z) * max(0.0, 1 - 1.5 * (off / z) ** 2)


HALL_GAP = P["hall_z"] - P["magnet_top_z"]
put("hall.gap_nominal", HALL_GAP, "mm")
HC = []
for nm, t, extra, off, k in (("3.0 mm glass, cold, nominal", 3.0, 0.0, 0.0, 1.0), ("3.0 mm, worst (0.5 further, 1.0 off axis, 125 C)", 3.0, 0.5, 1.0, 0.885),
                             ("4.2 mm, worst", 4.2, 0.5, 1.0, 0.885)):
    z = HALL_GAP + (z_in(54.0, 3.0) - z_in(54.0, t)) * 1.0 + extra
    b = b_off(z, off) * k
    HC.append((nm, round(z, 2), round(b, 1), round(b / 4.0, 2)))
    say("    Hall %-48s gap %.2f mm  field %.1f mT = %.1f x the 4.0 mT highest operate point" % (nm, z, b, b / 4.0))
NUM["hall.cases"] = HC
check("Hall field 1.4 times the highest operate point or more with 4.2 mm glass, hot (brief 10.8)", HC[-1][3] >= 1.4, "%.2f x" % HC[-1][3])
put("hall.magnet_moves_when_unlocked", 2 * P["magnet_r"] * sin(radians(P["lslot_turn"] / 2)), "mm")
# ---- magnet pocket and boss walls
bm_r, bm_w, bm_z0, bm_z1 = P["boss_mag"]
pk_d, pk_h = P["pocket_mag"]
put("magnet.pocket_inner_wall", (P["magnet_r"] - pk_d / 2) - bm_r, "mm")
put("magnet.pocket_roof", bm_z1 - (bm_z0 + pk_h), "mm")
put("magnet.pocket_tangent_to_bore", P["chim_r"][0] - (P["magnet_r"] + pk_d / 2), "mm", "0 = the cutter comes up the bore without cutting a flute")
check("magnet face at z 7.45 under a closed roof of 0.8", abs(bm_z0 + pk_h - P["magnet_top_z"]) < 1e-9 and bm_z1 - (bm_z0 + pk_h) >= 0.8 - 1e-9)
# ---- chimney top to the guard (interface)
for nm, t, thin in (("3.0 mm glass", 3.0, 0.0), ("2.8 mm glass and thin gaskets", 2.8, 0.19), ("4.2 mm glass", 4.2, 0.0)):
    top = P["chim_z"][1] - nut_shift(t) + thin + (0.3 if "2.8" in nm else 0.0)      # + 0.3: cartridge on the slot floor while turning
    say("    chimney top to the guard (z 9.5), %-30s %.2f mm" % (nm, P["guard_z"][0] - top))
    NUM["chimney.to_guard_%s" % nm] = round(P["guard_z"][0] - top, 2)
check("chimney top never reaches the guard (0.5 mm or more with 2.8 mm glass, thin gaskets, while turning)", NUM["chimney.to_guard_2.8 mm glass and thin gaskets"] >= 0.5)

# =====================================================================================================
# 6. BASKET, FRAME
# =====================================================================================================
say("=" * 110)
say("6. BASKET AND FRAME")
cord_or = P["cord_groove_bottom_d"] / 2 + P["cord_d"]
put("basket.cord_outer_radius", cord_or, "mm", "basket bore r 73.65: line to line on the plain wall")
sq_bead = cord_or - (P["bk_r_in"] - P["bk_bead"][0])
n_arc, l_arc = P["bk_bead_arcs"]
F_RAD_BEAD = interp(FE_CORD_2, sq_bead) * n_arc * l_arc
put("basket.cord_squeeze_over_bead", sq_bead, "mm", "on three arcs of 10 mm only")
put("basket.radial_force_on_the_three_arcs_60A", F_RAD_BEAD * G60, "N", "computed section of check A")
PULL_LO = F_RAD_BEAD * G60 * (1.0 + 0.2)                 # 45 degree flank plus friction 0.2 (greasy)
PULL_HI = F_RAD_BEAD * G70 * (1.0 + 0.6)                 # 70 Shore A, dry
put("basket.pull_off_force_low", PULL_LO, "N", "60 Shore A, greasy (check A: 37 to 99 N at 60 A)")
put("basket.pull_off_force_high", PULL_HI, "N", "70 Shore A, dry")
check("basket pull-off between 20 and 110 N (it weighs 1.1 N with grease)", 20.0 <= PULL_LO and PULL_HI <= 110.0, "%.0f to %.0f N" % (PULL_LO, PULL_HI))
put("basket.bead_to_skirt_clearance", (P["bk_r_in"] - P["bk_bead"][0]) - P["skirt_r"][1], "mm", "per side (skirt dia 146.0)")
put("basket.key_engagement_in_notch", P["key_r_out"] - P["bk_r_in"], "mm", "keys reach through the wall's notches (F19)")
put("basket.rim_top_below_cap_flange", P["flange_bottom_z"] - P["bk_top_z"], "mm")
check("basket: bead clears the skirt by 0.2 or more per side, keys 0.5 into the notches, rim 0.3 under the flange",
      (P["bk_r_in"] - P["bk_bead"][0]) - P["skirt_r"][1] >= 0.2 and P["key_r_out"] - P["bk_r_in"] >= 0.5 and P["flange_bottom_z"] - P["bk_top_z"] >= 0.3 - 1e-9)
put("frame.G10_gap_hanging_on_the_cord", P["frame_z"][0] - P["bk_ledge"][1], "mm", "the ledge carries the frame; < 0.5")
put("frame.slip_fit_in_skirt", P["skirt_r"][0] - (P["frame_r"][1] - P["band_groove"] + P["band_t"]), "mm", "per side, over the 0.8 band in its 0.1 deep groove: a slip fit, the basket's ledge holds the frame")
check("frame band G7 is a slip fit in the skirt (0 to 0.1 per side; the basket's ledge holds the frame, F10 / A-20)",
      0.0 <= P["skirt_r"][0] - (P["frame_r"][1] - P["band_groove"] + P["band_t"]) <= 0.1)
put("food.room_under_dish", P["bk_dish_under_z"] - Z_SEAT, "mm")

# =====================================================================================================
# 7. EVERY THIN WALL against 0.8 mm (metal) and 1.5 mm (plastic)  (A-07)
# =====================================================================================================
say("=" * 110)
say("7. THIN WALLS")
ring_t_74 = -17.9 - P["ring_bottom_z"]
WALLS = [("seat ring web", P["web_t"], 0.8), ("seat ring gland wall", P["wall_r"][1] - P["wall_r"][0], 0.8), ("seat ring lips", P["lip_w"], 0.8),
         ("seat ring boss wall round the M3 thread", (P["boss_d"] - 3.0) / 2, 0.8),
         ("top ring under the countersink (plain dia 3.4 left)", P["top_t"] - (P["csk_d"][1] - 3.4) / 2, 0.3),
         ("hub sleeve under the thread root", ROOT_R - P["sleeve_r_in"], 0.8), ("hub neck at the relief groove", P["relief_groove_d"] / 2 - P["sleeve_r_in"], 0.8),
         ("hub well wall", P["well_r"][1] - P["well_r"][0], 0.8), ("hub ribs", P["rib_t"], 0.8),
         ("nut collar outside the thread", P["collar_r_out"] - (P["thread_major_d"] / 2 + 0.15), 0.8), ("nut lip edge", P["nut_lip_t"], 0.8),
         ("nut bayonet ring behind the slots", P["bay_r"][1] - P["bay_r"][0] - P["bay_slot_depth"], 0.8),
         ("nut bayonet ring above the slots", P["bay_z"][1] - slot_roof, 0.8), ("nut bayonet ring under the detent", dip_floor - P["bay_z"][0], 0.8),
         ("nut lump wall round the M3 thread", (P["lump_d"] - 3.0) / 2, 0.8),
         ("cap wall under the slot floor", P["cap_t"], 0.8), ("cap chimney wall", P["chim_r"][1] - P["chim_r"][0], 0.8),
         ("cap land wall at the relief", P["ring_land_r"] - 0.25 - P["land_wall_r_in"], 0.8), ("cap shelf between the flat and the skirt-bore shoulder", P["flat_z"] - P["cap_shoulder_z"], 0.8),
         ("cap flange under the pad ledge", P["ledge_z"] - P["flange_bottom_z"], 0.8),
         ("cap skirt under the cord groove", P["cord_groove_bottom_d"] / 2 - P["skirt_r"][0], 0.8),
         ("magnet pocket inner wall", (P["magnet_r"] - pk_d / 2) - bm_r, 0.8), ("magnet pocket roof", bm_z1 - (bm_z0 + pk_h), 0.8),
         ("frame wall at the band groove", P["frame_r"][1] - P["frame_r"][0] - P["band_groove"], 0.8), ("frame flange", P["frame_flange_t"], 0.8), ("basket wall", P["bk_t"], 0.8), ("basket slot webs (first CAD run)", 0.81, 0.8),
         ("nozzle ring section at r 74 (plastic)", ring_t_74, 1.5), ("nozzle ring ribs (plastic)", P["rib_w"], 1.5)]
for nm, v, lim in WALLS:
    say("    %-58s %.2f  (minimum %.1f)%s" % (nm, v, lim, "" if v >= lim - 1e-9 else "   <-- UNDER"))
NUM["walls"] = [(n, round(v, 3), lim) for n, v, lim in WALLS]
check("every wall at or over its minimum (0.8 metal, 1.5 plastic; 0.3 of plain hole under a countersink)", all(v >= lim - 1e-9 for _, v, lim in WALLS),
      str([n for n, v, lim in WALLS if v < lim - 1e-9]))

# =====================================================================================================
# 8. FLOW AREAS against CAD V4 (cm2), 3.0 mm glass, cartridge locked
# =====================================================================================================
say("=" * 110)
say("8. FLOW AREAS")
V4 = dict(shadow=18.93, skirt=17.90, underdeck=17.15, annulus=13.17, slot_in=17.15, posts=21.98, up_lip=19.08, nozzle=9.25,
          cone=12.67, mesh=25.98, dish=30.01, flange=14.61, entry=15.03, mouth=15.52, honey=34.21)
FLOW = []


def fa(key, name, a, why=""):
    d = 100 * (a / V4[key] - 1)
    FLOW.append((name, V4[key], round(a, 2), round(d, 1), why))
    say("    %-56s V4 %6.2f  P1 %6.2f  %+5.1f %%  %s" % (name, V4[key], a, d, why))
    NUM["flow." + key] = round(a, 2)


gap_v = P["drum_z0"] - z_out(P["puck_r"])
fa("shadow", "shadow gap at the drum foot (z 0.30, no frit)", 2 * pi * P["puck_r"] * gap_v * cos(atan(P["puck_r"] / sqrt(R * R - P["puck_r"] ** 2))) / 100, "V4 had a 0.16 frit")
fa("skirt", "inlet path under the drum skirt", 18.47, "check A recomputed it without the frit (+3.2 %)")
fa("underdeck", "under-deck channel at r 42", 2 * pi * 42.0 * (P["deck_z0_outer"] - P["hub_top_z"]) / 100)
A_ann = pi * (P["sleeve_r_in"] ** 2 - P["well_r"][1] ** 2) - P["rib_n"] * P["rib_t"] * (P["sleeve_r_in"] - P["well_r"][1])
fa("annulus", "hub annulus net of 6 ribs", A_ann / 100)
# between the bayonet ring's top outer corner (chamfered 1 x 45) and the sleeve's inner end corner: check A's unlisted section
c_r, c_z = P["bay_r"][1] - 0.5, P["bay_z"][1] - 0.5         # middle of the 1 x 45 chamfer
d_turn = hypot(P["sleeve_r_in"] - c_r, P["sleeve_z_bot"] - c_z)
A_turn = 2 * pi * 0.5 * (P["sleeve_r_in"] + c_r) * d_turn - 3 * P["spoke_w"] * d_turn
put("flow.turn_under_the_sleeve_end", A_turn / 100, "cm2", "new section (A-18): ring corner chamfered 1 x 45; check A 12.9; the nozzle is 9.13")
A_in = 2 * pi * 42.0 * (roof(42.0) - floor(42.0)) - 3 * P["spoke_w"] * (P["spoke_z"][1] - P["spoke_z"][0]) - 3 * 6.0 * 0.5
fa("slot_in", "slot inlet r 42, net of 3 spokes and lumps", A_in / 100)
fa("posts", "slot at the posts r 58", (2 * pi * 58.0 - 6 * 3.0) * (roof(58.0) - floor(58.0)) / 100)
fa("up_lip", "slot upstream of the lip r 74", 2 * pi * 74.0 * (roof(74.0) - floor(74.0)) / 100)
fa("nozzle", "air-wash nozzle 2.0, net of 12 ribs 1.5 wide", A_NOZ / 100, "ribs 1.5 (plastic minimum)")
fa("cone", "basket cone: 116 slots 1.5 wide", 12.89)
fa("mesh", "flame-trap mesh face", 25.98)
fa("dish", "dirty plenum over the dish", 2 * pi * 41.0 * (P["pack_z"][0] - (P["bk_dish_under_z"] + P["bk_t"])) / 100, "1.0 mm aluminium dish, food room kept")
fa("flange", "dirty plenum over the flange r 50", 2 * pi * 50.0 * (P["pack_z"][0] - P["bk_flange_top_z"]) / 100)
fa("entry", "clean plenum entry at the carbon rim (10 mm pack)", 2 * pi * P["honey_r"] * (P["honey_z"][0] - P["pack_z"][1]) / 100)
put("flow.entry_with_a_12_mm_pack", 2 * pi * P["honey_r"] * (P["honey_z"][0] - P["pack_z"][1] - 2.0) / 100, "cm2", "F21: 28 % less; use 10 mm packs")
fa("mouth", "clean plenum under the flared mouth", 15.52)
fa("honey", "carbon face dia 66, less 3 magnet bosses", (pi * P["honey_r"] ** 2 - 3 * bm_w * (P["honey_r"] - bm_r)) / 100)
NUM["flow.table"] = FLOW
bad = [n for n, v, a, d, w in FLOW if abs(d) > 3.0]
check("every throat within 3 % of CAD V4 except the two no-frit rows (+3.0, +3.2) and the dish plenum (-5.6)",
      all(("shadow" in n) or ("skirt" in n) or ("dish" in n) for n in bad), str(bad))
check("the nozzle is the narrowest section of the fresh-air path", A_NOZ / 100 < min(A_ann, A_in, A_turn) / 100)

# =====================================================================================================
# 9. GLASS TOLERANCES: seat plane, height, food room; shims
# =====================================================================================================
say("=" * 110)
say("9. GLASS TOLERANCES")


def lid_case(t=3.0, od=281.0, dH=0.0, s2=None, s1=None):
    s2 = P["s2_squeezed"] if s2 is None else s2
    s1 = P["s1_t"] if s1 is None else s1
    e = edge(od, t)
    z_seat = e["zi"] - dH - (s1 + P["web_t"] + s2)
    dish = P["bk_dish_under_z"] - nut_shift(t)
    return dict(seat=z_seat, height=P["head_top_z"] - z_seat, food=dish - z_seat)


TOL = []
for name, kw in (("design: 3.0 mm, dia 281.0, nominal height", {}), ("2.8 mm", dict(t=2.8)), ("3.2 mm", dict(t=3.2)), ("4.0 mm", dict(t=4.0)), ("4.2 mm", dict(t=4.2)),
                 ("height +2", dict(dH=2.0)), ("height -2", dict(dH=-2.0)), ("dia +1", dict(od=282.0)), ("dia -1", dict(od=280.0)),
                 ("tallest: 4.2, +2, +1", dict(t=4.2, dH=2.0, od=282.0)), ("lowest: 2.8, -2, -1", dict(t=2.8, dH=-2.0, od=280.0)),
                 ("lowest with S1 3.0 and S2 2.4", dict(t=2.8, dH=-2.0, od=280.0, s1=3.0, s2=2.35)),
                 ("low and thick: 4.2, -2, -1", dict(t=4.2, dH=-2.0, od=280.0)), ("low and thick with S1 3.0", dict(t=4.2, dH=-2.0, od=280.0, s1=3.0))):
    c = lid_case(**kw)
    TOL.append((name, round(c["seat"], 2), round(c["height"], 2), round(c["food"], 2)))
    say("    %-44s seat plane z %7.2f   head top %6.2f above it   food room %5.2f" % (name, c["seat"], c["height"], c["food"]))
NUM["tol.table"] = TOL
c0 = lid_case()
check("design: seat plane -73.00, head top (z 54.6) 127.6 above it, food room 30.0", abs(c0["seat"] + 73.0) < 0.01 and abs(c0["height"] - 127.6) < 0.01 and abs(c0["food"] - 30.0) < 0.01)
STACK_TOL = 0.3 + 0.1 + 0.28 + 0.16                         # S1, web, S2 (R9: +-0.28), G1
tall = lid_case(t=4.2, dH=2.0, od=282.0)
put("height.tallest_glass", tall["height"], "mm")
put("height.tallest_with_our_sheet_tolerances", tall["height"] + STACK_TOL, "mm", "limit 133.0")
put("height.margin_left", 133.0 - tall["height"] - STACK_TOL, "mm")
check("tallest glass with the thick shims stays under 133.0", tall["height"] + STACK_TOL <= 133.0)
check("a low dome shimmed with S1 3.0 and S2 2.4 stays under 133.0", lid_case(t=2.8, dH=-2.0, od=280.0, s1=3.0, s2=2.35)["height"] <= 133.0)
put("food.room_smallest_no_shim", min(t[3] for t in TOL), "mm", "low and thick dome (check A: 26.8)")
put("food.room_low_thick_with_S1_3.0", lid_case(t=4.2, dH=-2.0, od=280.0, s1=3.0)["food"], "mm")
put("food.room_low_thin_with_both_shims", lid_case(t=2.8, dH=-2.0, od=280.0, s1=3.0, s2=2.35)["food"], "mm")
put("food.rule_constant", 1.055, "", "food-room change = (C - 68.0) - 1.05 x (t - 3.0), C read at the hole's upper edge")

# =====================================================================================================
# 10. RIM: stiffness and heat
# =====================================================================================================
say("=" * 110)
say("10. RIM STIFFNESS AND HEAT")
E_AL, SY = 68.9e3, 276.0
M_LID = 1.45
Lc = P["ring_r"][1] - P["wall_r"][1]
b_eff = 20.0 + 2 * Lc
I_w = b_eff * P["web_t"] ** 3 / 12
F_h = M_LID * 9.81 * 2.0
put("rim.brim_cantilever", Lc, "mm")
put("rim.brim_stress_vertical_pull_x2", F_h * Lc * (P["web_t"] / 2) / I_w, "MPa")
# held level by one side (A-19): the lid's weight at its centre of gravity (r 0) against one hand at the brim: moment through about 100 mm of rim
M_level = M_LID * 9.81 * (P["ring_r"][1] - 10.0) / 1000.0      # N m
sig_level = M_level * 1000 / (100.0 * P["web_t"] ** 2 / 6)
put("rim.brim_stress_held_level_by_one_side", sig_level, "MPa", "x1; check A: 106 at web 1.0; allowed 184 (2/3 of yield)")
check("brim held level by one side: under 2/3 of yield with the factor 2 (check A: 148 MPa; still: carry the lid by its head)", 2 * sig_level < 2 / 3 * SY, "%.0f MPa with the factor 2" % (2 * sig_level))
h_wall = Z_ROOF - Z_WEB_TOP
A_web, A_wall = (P["ring_r"][1] - P["ring_r"][0]) * P["web_t"], (P["wall_r"][1] - P["wall_r"][0]) * h_wall
zc_s = (A_web * P["web_t"] / 2 + A_wall * (P["web_t"] + h_wall / 2)) / (A_web + A_wall)
I_sec = ((P["ring_r"][1] - P["ring_r"][0]) * P["web_t"] ** 3 / 12 + A_web * (zc_s - P["web_t"] / 2) ** 2
         + (P["wall_r"][1] - P["wall_r"][0]) * h_wall ** 3 / 12 + A_wall * (P["web_t"] + h_wall / 2 - zc_s) ** 2)
put("rim.section_I_with_wall", I_sec, "mm4", "a flat 1.2 ring alone: %.1f" % ((P["ring_r"][1] - P["ring_r"][0]) * P["web_t"] ** 3 / 12))
span = 2 * pi * P["boss_r"] / P["boss_n"]
put("rim.top_ring_span_between_screws", span, "mm", "the tube does not load the ring when it lies on S2; if pushed up it lifts with 0.2 N/mm at most")
I_top = (P["top_r"][1] - P["top_r"][0]) * P["top_t"] ** 3 / 12
put("rim.top_ring_sag_if_the_tube_pushes_up", 0.2 * span ** 4 / (384 * E_AL * I_top), "mm")
put("rim.seat_leak_at_0.25_mm_mean_gap", 0.75, "L/s", "check A, EST: of the fan's 4.0; measure the rim leak in every air test")

# =====================================================================================================
# 11. MASS
# =====================================================================================================
say("=" * 110)
say("11. MASS (EST)")
RHO = dict(al=2.70, sil=1.20, pom=1.41, peek=1.31)


def rev(poly):
    a = cx = 0.0
    n = len(poly)
    for k in range(n):
        (x0, y0), (x1, y1) = poly[k], poly[(k + 1) % n]
        cr = x0 * y1 - x1 * y0
        a += cr
        cx += (x0 + x1) * cr
    a *= 0.5
    return abs(2 * pi * (cx / (6 * a)) * a)


def ring_v(r0, r1, h):
    return pi * (r1 * r1 - r0 * r0) * abs(h)


MASS = []


def m(pn, name, vol, rho, fixed=None):
    g = fixed if fixed is not None else vol * rho / 1000.0
    MASS.append((pn, name, round(g, 1)))
    return g


v_seat = (ring_v(P["ring_r"][0], P["ring_r"][1], P["web_t"]) + ring_v(P["wall_r"][0], P["wall_r"][1], h_wall) + 12 * 22.0 * h_wall
          + ring_v(P["ring_r"][0], P["ring_r"][0] + 1.2, 1.0) + ring_v(P["ring_r"][1] - 1.2, P["ring_r"][1], 1.0))
RIM = (m("M-D02", "seat ring, 6061", v_seat, RHO["al"]) + m("M-D05", "top ring, 6061", ring_v(P["top_r"][0], P["top_r"][1], P["top_t"]) - 12 * 20.0, RHO["al"])
       + m("S1", "pan silicone 2.0", ring_v(124.5, 163.0, P["s1_t"]), RHO["sil"]) + m("S2", "seat gasket 1.6", ring_v(P["s2_r"][0], P["s2_r"][1], 1.6), RHO["sil"])
       + m("S3", "edge tube 6 x 4", pi * (9 - 4) * L_TUBE, RHO["sil"]) + m("BP-17", "12 x M3 x 10 countersunk, RTV", 0, 0, fixed=14.0))
zf = lambda r: z_out(r) + P["g1_sq"]                      # noqa: E731
hub_poly = [(42.0, 3.7), (47.0, 3.7), (51.0, zf(51.0) + 1.2), (54.0, zf(54.0) + 1.2), (54.0, zf(54.0)), (46.0, zf(46.0)), (43.8, zf(46.0)), (43.8, -7.0), (42.0, -7.0)]
v_hub = rev(hub_poly) + ring_v(P["well_r"][0], P["well_r"][1], 3.7 - P["well_z_bot"]) + 6 * 1.0 * 5.4 * 9.2 + 3 * (20 / 360) * pi * (55.5 ** 2 - 47.5 ** 2) * 1.2 - 0.5 * 2 * pi * 43.4 * 0.9 * 8.0
zn = lambda r: z_in(r) - P["g2_sq"]                        # noqa: E731
nut_poly = [(43.95, -7.0), (44.75, -7.0), (62.0, zn(62.0) - 0.8), (62.0, zn(62.0)), (54.0, zn(54.0)), (46.0, zn(46.0)), (45.0, zn(46.0)), (45.0, -0.6), (43.95, -0.6)]
v_nut = rev(nut_poly) + 6 * pi * 1.5 ** 2 * 5.5 + 3 * 3.0 * 2.5 * 6.5 + 3 * pi * 9 * 3.0 + ring_v(P["bay_r"][0], P["bay_r"][1], 3.7)
HUB = (m("M-H01", "hub, 6061", v_hub, RHO["al"]) + m("M-H02", "clamp nut with bayonet ring, 6061", v_nut, RHO["al"])
       + m("G1 G2 G6 S7", "gaskets, band, spring ring, lock screw", 0, 0, fixed=10.0))
cap_poly = [(35.25, -12.7), (40.0, -12.7), (42.0, -13.5), (68.8, floor(68.8)), (68.8, -20.4), (71.2, -20.4), (71.2, -21.4), (75.5, -21.4), (75.5, -22.2), (73.0, -22.2),
            (73.0, -27.0), (70.85, -27.0), (70.85, -21.4), (69.2, -21.4), (69.2, -21.0), (67.6, -21.0), (67.6, floor(67.6) - 1.2), (42.0, -14.7), (38.0, -14.5), (35.25, -13.75)]
v_cap = rev(cap_poly) + ring_v(P["chim_r"][0], P["chim_r"][1], 22.0) + 3 * bm_w * (P["chim_r"][0] - bm_r) * 2.5 + 3 * 2.0 * 1.3 * 1.1
ring_poly = [(68.9, floor(68.9)), (74.0, -17.9), (75.5, Z_LIP), (76.0, Z_LIP - 0.6), (75.5, Z_LIP - 1.2), (75.5, P["ring_bottom_z"]), (68.9, P["ring_bottom_z"])]
v_ring = rev(ring_poly) + 12 * 1.5 * 3.0 * 2.2
v_frame = ring_v(P["frame_r"][0], P["frame_r"][1], 9.6) + ring_v(P["frame_r"][1], P["frame_flange_r"], 1.0) + 2 * 2.0 * 2.0 * 124.7
CART = (m("M-C01", "cap with chimney, 6061", v_cap, RHO["al"]) + m("M-C02", "nozzle ring, POM-C (PEEK: x 0.93)", v_ring, RHO["pom"]) + m("M-C04", "filter frame, 6061", v_frame, RHO["al"])
        + m("BP-06", "carbon plug dia 66 x 19.5", 0, 0, fixed=24.5) + m("BP-05", "pleat pack and sealant", 0, 0, fixed=21.0) + m("-", "pads, cord, bands, magnets", 0, 0, fixed=5.0))
BASK = m("M-K01", "basket, 6061 (first CAD run, rim 2.8 shorter)", 0, 0, fixed=70.8 - 2 * pi * 74.15 * 1.0 * 2.8 * 2.7 / 1000) + m("BP-28", "mesh sleeve bonded with RTV", 0, 0, fixed=5.5)
for pn, name, g in MASS:
    say("    %-14s %-50s %7.1f g" % (pn, name, g))
NUM["mass.table"] = MASS
put("mass.rim", RIM, "g")
put("mass.hub_nut", HUB, "g")
put("mass.cartridge", CART, "g")
put("mass.basket", BASK, "g")
for t in (3.0, 3.2, 4.0, 4.2):
    put("mass.lower_lid_t%.1f" % t, glass_mass(t) + RIM + HUB + CART + BASK, "g")
check("lower lid with 4.0 mm glass at or under the 1.40 kg of brief 10.8 (drum hooks' load case)", glass_mass(4.0) + RIM + HUB + CART + BASK <= 1400.0)

if __name__ == "__main__":
    print("\n".join(OUT))
    print("\nFAILS:", FAILS if FAILS else "none")
    if "--json" in sys.argv:
        import os
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "P1_r2_lid_numbers.json"), "w") as f:
            json.dump(dict(revision="r3, 28 Nov 2026 (closed)", P=P, NUM=NUM), f, indent=1, default=str)
        print("wrote P1_r2_lid_numbers.json")
    sys.exit(1 if FAILS else 0)
