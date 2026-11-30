"""R4 joint: preload, twist torque and strength by calculation (brief 10.17 items 1 to 3; task items 3 and 4).

    cd proto/docs/r4/joint && python3 r4_joint_calc.py        # prints the tables, writes r4_joint_calc.out and .json

Every input is in the table INP below with its source. Values marked (est.) are estimates; the plunger's forces and the
sponge's firmness are UNCONFIRMED (see R4_joint.md, risks). Formulas are written out where they are used.
"""
import json
import math
import os
import sys
from math import asin, atan, cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "cad", "p1")))
sys.path.insert(0, HERE)
from params import P, glass_top  # noqa: E402
from r4_joint_params import R4  # noqa: E402

LOG = []
RES = {}


def out(s=""):
    print(s)
    LOG.append(s)


INP = dict(
    # loads [brief 10.17 item 1; arch 3.7]
    W_hook=45.0,                  # N on the three feet: lower lid 1.40 kg x 9.81 x shock 3 = 41 N, sized for 45 N
    W_above=45.0 + 0.15 * 9.81 * 3,   # N above the feet: plus drum, hat, motor, wheel, fan board (0.15 kg) at the same shock [arch 3.7]
    W_static=1.374 * 9.81,        # N: the heaviest lower lid (4.0 mm glass), no shock [params lid_mass_t4]
    F_side=50.0,                  # N sideways on the head [brief 10.17 item 1]
    z_push=54.6,                  # height of the sideways push: the head's top [brief 10.28 item 1; review F5]
    T_abuse=5.0,                  # N m at the hard stop without damage [brief 10.19 item 1]
    W_upper=0.218 * 9.81,         # N: the upper lid's own weight (218 g, out/checks_p1.json mass rows)
    # nylon MJF PA12 [brief 10.15; arch 3.7; R1]
    s_shock=12.0,                 # MPa allowed in a shock (shock factor 3 in the load, nylon at 110 C) [brief 10.15]
    s_long=3.0,                   # MPa allowed for long [brief 10.15]
    s_y130=10.0,                  # MPa yield at 130 C (est.) [arch 3.7]
    E_hot=300.0,                  # MPa short-time modulus at 130 C (est.; 1,700 at 23 C [R1])
    E_creep=120.0,                # MPa creep modulus, 1,000 h at 100 to 130 C (est.)
    # 6061-T6 hub
    s_al=215.0,                   # MPa yield at 130 C (est.; 240 to 275 at 23 C)
    # friction (est.): PA12 on black anodised 6061 / steel ball on anodised 6061 / slip ring (PA12) on the anodised rim
    mu=dict(greasy=(0.12, 0.05, 0.12), dry_20C=(0.30, 0.12, 0.30), dry_100C=(0.40, 0.15, 0.40)),
    # sponge of the fresh-air seal: pressure at 25 % squeeze (est.; ASTM D1056 soft 2A1 14 to 34 kPa, medium 2A2 34 to 62 kPa)
    sponge_kPa=dict(soft=24.0, medium=48.0),
    # print tolerance of one MJF dimension: likely / guaranteed [R1 6.1]
    tol_print=(0.15, 0.30),
)


# ============================================================================================ geometry from the parameter block
WL = min(R4["lug_w_deg"])                                           # the narrow lugs carry the same load as the key lug: sized on them
pl = R4["plunger"]
K_PL = (pl["f_comp"] - pl["f_ext"]) / pl["travel"]                # N/mm per plunger
ZTR = P["hub_top_z"]
DT = R4["detent"]
C_TRACK = pl["travel"] - R4["stop_play"]                          # ball pushed in on the track: the body stands stop_play over the track ('rigid' setting)
DROP = DT["rest"] * tan(radians(DT["flank_deg"])) - pl["ball_d"] / 2 * (1.0 / cos(radians(DT["flank_deg"])) - 1.0)   # ball tip below the track at its rest place on the flank
C_POCKET = C_TRACK - DROP                                         # pushed in on the detent flank, locked
R_P = R4["track_r"] / 1000.0
band = (R4["foot_r"][0] + R4["foot_chamfer"], R4["lug_r"][1] - R4["lug_edge_chamfer"])   # seat band r 55.2 to 57.9
R_F = 0.5 * (band[0] + band[1]) / 1000.0
RAMP = degrees(atan((ZTR - R4["ramp_low_z"]) / (R4["track_r"] * (sin(radians(R4["ramp_deg"][1])) - sin(radians(R4["ramp_deg"][0]))))))
GAMMA = DT["flank_deg"]                                           # the detent's flank: the ball climbs it to unlock
Z_SEAT = R4["lug_z"][0]
Z_TOP = 54.6                                                      # the head's top [brief 10.28 item 1 names it]
LIMIT_RT, LIMIT_HOT = 1.0, 1.3                                    # N m [brief 10.28 item 1]


def f_plunger(c, scale=1.0):
    """Force of one plunger with its ball pushed in c (mm); 0 if the ball does not touch. scale: spring scatter."""
    return 0.0 if c <= 0 else scale * (pl["f_ext"] + K_PL * min(c, pl["travel"]))


# ============================================================================================ A. preload
def sec_preload():
    out("== A. PRELOAD (drum pushed up against the three lugs by the three plungers; revision B: no sponge) ==")
    out("  plunger %s (UNCONFIRMED data): %.1f N at first touch, %.1f N pushed flush, travel %.1f mm -> rate %.2f N/mm each" % (pl["pn"], pl["f_ext"], pl["f_comp"], pl["travel"], K_PL))
    out("  setting ('rigid', brief 10.28 item 1): body turned in until it touches the tongue with the drum locked, then back one eighth of a turn = %.4f mm" % R4["stop_play"])
    out("  ball pushed in: %.4f mm on the track, %.4f mm on the detent flank (tip %.3f below the track at the rest place %.2f past the flank's edge)" % (C_TRACK, C_POCKET, DROP, DT["rest"]))
    out("  travel left before the ball is solid: %.4f mm on the track (the body touches the tongue first: the ball cannot bottom)" % (pl["travel"] - C_TRACK))
    tab = []
    out("  %-44s %10s %12s %14s" % ("case", "ball in", "one plunger", "three, N"))
    for name, c, sc in (("nominal", C_POCKET, 1.0), ("spring 20 % weak (est. scatter)", C_POCKET, 0.8), ("spring 20 % strong", C_POCKET, 1.2),
                        ("set one sixteenth of a turn too far back", C_POCKET - 0.044, 1.0), ("ball at the flank's top (stop 0.45 early)", C_POCKET + DROP - 0.03, 1.0),
                        ("ball at the flank's foot (stop 0.45 late)", C_POCKET - 0.12, 1.0)):
        f = f_plunger(c, sc)
        out("  %-44s %10.3f %12.2f %14.1f" % (name, c, f, 3 * f))
        tab.append((name, round(c, 4), round(f, 2), round(3 * f, 2)))
    out("  the printed step from the foot's top to the boss face is no longer in this chain: the body is set against the hub itself")
    RES["preload"] = dict(rows=tab, k=K_PL, c_track=C_TRACK, c_locked=C_POCKET, drop=DROP)
    return 0.0, 0.0


# ============================================================================================ B. torque
def torque(sc, mu, c_tr=None, c_dk=None):
    mu_s, mu_b, _ = mu
    W = INP["W_upper"]
    ft = f_plunger(C_TRACK if c_tr is None else c_tr, sc)
    fd = f_plunger(C_POCKET if c_dk is None else c_dk, sc)
    n_tr = max(0.0, 3 * ft - W)
    n_dk = max(0.0, 3 * fd - W)
    phi = degrees(atan(mu_b))
    t_lock = n_tr * mu_s * R_F + 3 * ft * R_P * tan(radians(RAMP + phi))
    t_track = n_tr * mu_s * R_F + 3 * ft * R_P * mu_b
    t_unlock = n_dk * mu_s * R_F + 3 * fd * R_P * tan(radians(GAMMA + phi))
    t_detent = 3 * fd * R_P * tan(radians(GAMMA + phi))
    pull = 3 * fd * tan(radians(max(0.0, GAMMA - phi)))           # tangential force of the three balls pushing the drum onto its stop, N at the track radius
    return t_lock, t_track, t_unlock, t_detent, pull, n_dk


def sec_torque(Fs, Fm):
    out("\n== B. TWIST TORQUE (N m) ==")
    out("  radii: seat band r %.1f to %.1f (mean %.2f); ball track r %.1f. No sponge and no slip ring any more: the pilot sleeve carries no load while turning" % (band[0], band[1], R_F * 1000, R_P * 1000))
    out("  ramp %.2f deg (%.2f mm over %.0f deg of turn); detent flank %.0f deg, %.1f long" % (RAMP, ZTR - R4["ramp_low_z"], R4["ramp_deg"][1] - R4["ramp_deg"][0], GAMMA, DT["flank_len"]))
    out("  T lock   = N seat x mu seat x r seat + F plungers x r track x tan(ramp + ball friction angle)")
    out("  T unlock = the same with the detent flank in place of the ramp. Free turn before the ramp: the drum's own weight only, under 0.02 N m")
    out("  limits [brief 10.28 item 1]: %.1f N m at room temperature, %.1f N m dry at 100 C" % (LIMIT_RT, LIMIT_HOT))
    tab = []
    cases = [("nominal", 1.0, None, None), ("spring 20 % strong", 1.2, None, None), ("spring 20 % weak", 0.8, None, None),
             ("set a quarter turn back instead of an eighth", 1.0, C_TRACK - 0.0875, C_POCKET - 0.0875)]
    out("  %-44s %-9s %7s %7s %8s %8s %9s %8s" % ("case", "state", "lock", "slide", "unlock", "detent", "pull, N", "N seat"))
    for name, sc, ct, cd in cases:
        for st, mu in INP["mu"].items():
            t = torque(sc, mu, ct, cd)
            lim = LIMIT_HOT if st == "dry_100C" else LIMIT_RT
            flag = "" if max(t[0], t[2]) <= lim else "  <-- over %.1f" % lim
            out("  %-44s %-9s %7.2f %7.2f %8.2f %8.2f %9.1f %8.1f%s" % (name, st, t[0], t[1], t[2], t[3], t[4], t[5], flag))
            tab.append((name, st) + tuple(round(x, 3) for x in t))
    RES["torque"] = tab
    # with PTFE grease on the three seat faces only (care step): seat friction 0.12, balls dry
    for st, mu in (("seats greased, 20 C", (0.12, 0.12, 0)), ("seats greased, 100 C", (0.12, 0.15, 0))):
        t = torque(1.2, mu)
        out("  spring 20 %% strong, %-22s lock %.2f, unlock %.2f" % (st + ":", t[0], t[2]))
    # Hertz pressure of the ball on the anodised track
    Es = 1.0 / ((1 - 0.3 ** 2) / 200e3 + (1 - 0.33 ** 2) / 69e3)
    F = f_plunger(C_TRACK)
    p0 = (6 * F * Es ** 2 / (pi ** 3 * (pl["ball_d"] / 2) ** 2)) ** (1.0 / 3.0)
    out("  ball on the flat track: %.1f N, Hertz peak pressure %.0f MPa (est.): the balls polish a bright line on each tongue" % (F, p0))
    RES["hertz_track"] = p0
    # the detent's window
    lh = DT["flank_len"] * cos(radians(DT["flank_deg"]))
    s_min = pl["ball_d"] / 2 * tan(radians(DT["flank_deg"] / 2))
    incl = radians(180.0 - DT["flank_deg"] - DT["back_deg"])
    s_max = lh - (pl["ball_d"] / 2 / sin(incl / 2)) * sin(radians((DT["back_deg"] - DT["flank_deg"]) / 2))
    out("  detent window: the ball's centre is wholly on the flank from %.2f to %.2f mm past the flank's top edge; rest place %.2f: room %.2f before, %.2f after "
        "(stop tolerance of the prints: likely +-0.20, worst +-0.35)" % (s_min, s_max, DT["rest"], DT["rest"] - s_min, s_max - DT["rest"]))
    RES["detent_window"] = (round(s_min, 3), round(s_max, 3))


# ============================================================================================ C. tilt, sideways, carrying
def sec_tilt(Fs):
    out("\n== C. PUSH ON THE HEAD'S TOP (z %.1f), SIDEWAYS LOCATION, CARRYING ==" % Z_TOP)
    A = R4["lug_angles"]
    rf = R_F * 1000
    feet = [(rf * cos(radians(a)), rf * sin(radians(a))) for a in A]
    pls = [(R4["track_r"] * cos(radians(a)), R4["track_r"] * sin(radians(a))) for a in A]
    arm = Z_TOP - Z_SEAT
    worst = None
    for sc_name, sc in (("nominal", 1.0), ("spring 20 % weak", 0.8)):
        fp = f_plunger(C_POCKET, sc)
        for i in range(3):
            a, b = feet[i], feet[(i + 1) % 3]                # the two feet that stay in contact
            c = feet[(i + 2) % 3]
            nx, ny = -(b[1] - a[1]), (b[0] - a[0])
            L = math.hypot(nx, ny)
            nx, ny = nx / L, ny / L
            if (c[0] - a[0]) * nx + (c[1] - a[1]) * ny < 0:
                nx, ny = -nx, -ny                             # normal pointing to the foot that opens
            d = lambda p: (p[0] - a[0]) * nx + (p[1] - a[1]) * ny    # noqa: E731
            m = sum(fp * d(p) for p in pls) - INP["W_upper"] * d((0.0, 0.0))      # N mm holding moment about the pivot line, lid upright on a pan
            d_stop = d(pls[(i + 2) % 3])                      # the down stop = the plunger body at the opening claw
            row = (A[i], A[(i + 1) % 3], A[(i + 2) % 3], d((0, 0)), m / 1000.0, m / arm, d_stop, sc_name)
            if sc == 1.0:
                out("  pivot on the feet at %3.0f and %3.0f deg (line %.1f mm from the axis); the foot at %3.0f opens: holding moment %.2f N m = %.1f N at the head's top (arm %.1f mm); down stop %.1f mm from the line" % (
                    row[0], row[1], row[3], row[2], row[4], row[5], arm, row[6]))
            if sc == 1.0 and (worst is None or row[4] < worst[4]):
                worst = row
            if sc != 1.0 and row[0] == worst[0]:
                out("  %s: %.2f N m = %.1f N at the head's top" % (sc_name, row[4], row[5]))
    out("  TILT: no movement up to %.1f N at the head's top (lead's rule: 20 N). Past that the drum tilts until the plunger body meets the tongue:" % worst[5])
    p = R4["stop_play"]
    tilt = p / worst[6]
    d_tilt = tilt * arm
    out("    play %.4f mm at the stop (r %.1f), %.1f mm from the pivot line: %.3f deg = %.3f mm sideways at the head's top" % (p, R4["track_r"], worst[6], degrees(tilt), d_tilt))
    M50 = INP["F_side"] * arm / 1000.0
    f_stop = (M50 - worst[4]) * 1000.0 / worst[6]
    a_body = pi * (2.0 ** 2 - 1.25 ** 2) - 1.2
    out("    at 50 N (%.2f N m) the stop carries %.0f N: steel on aluminium, %.1f mm2: %.1f MPa; the boss on its pad gives about %.3f mm more (est.)" % (M50, f_stop, a_body, f_stop / a_body, 0.14 * (1.3 / 2.1) ** 3 * f_stop / 17.0))
    d_boss = 0.14 * (1.3 / 2.1) ** 3 * f_stop / 17.0 * arm / worst[6]
    q = R4["pilot"]
    c_lo = (q["bore_d"] - R4["rim_reg"]["d"]) / 2.0
    c_hi = c_lo + 0.05
    out("  SIDEWAYS: the pilot sleeve on the hub's register: radial clearance %.2f to %.2f mm (bore dia %.2f %s on dia %.2f %s), the same hot (both aluminium)" % (
        c_lo, c_hi, q["bore_d"], q["bore_tol"], R4["rim_reg"]["d"], R4["rim_reg"]["tol"]))
    for st, mu in INP["mu"].items():
        n = 3 * f_plunger(C_POCKET) - INP["W_upper"]
        out("    inside that clearance only seat friction holds: %-9s %.1f N" % (st, n * mu[0]))
    out("  HEAD'S TOP AT 50 N, all causes: tilt %.3f + boss %.3f + pilot %.2f to %.2f = %.2f to %.2f mm (lead's rule: 0.15)" % (
        d_tilt, d_boss, c_lo, c_hi, d_tilt + d_boss + c_lo, d_tilt + d_boss + c_hi))
    out("    revision A at its 'rigid' setting: 0.36 to 0.62 mm (physics review row 16)")
    dT = c_lo / (23e-6 * R4["rim_reg"]["d"] / 2.0)
    out("  a cold sleeve on a hot hub: the fit closes when the hub is %.0f K warmer than the sleeve (least clearance); it frees itself as the thin skirt warms" % dT)
    # leak through the pilot fit
    for c in (c_lo, c_hi):
        Lf = ZTR - q["foot_z"] - q["bore_chamfer"] - R4["rim_reg"]["chamfer"]
        Q = pi * R4["rim_reg"]["d"] / 1000 * (c / 1000) ** 3 * 80.0 / (12 * 1.85e-5 * Lf / 1000.0) * 1000.0
        out("    leak through the fit at %.2f clearance, 80 Pa, %.1f mm long: %.3f l/s = %.1f %% of 3.4 l/s (centred; up to 2.5 times off centre)" % (c, Lf, Q, 100 * Q / 3.4))
    # carrying the lid by its head, tilted: the lower lid hangs from the joint
    Wl = INP["W_static"]
    out("  CARRYING by the head, lid tilted (90 deg = glass upright); lower lid %.1f N, its centre of mass 48 mm under the seat plane (est.; range 35 to 65):" % Wl)
    fp3 = 3 * f_plunger(C_POCKET)
    for th in (30.0, 45.0, 60.0, 90.0):
        hold = (fp3 + Wl * cos(radians(th))) * worst[3] / 1000.0
        dem = [Wl * sin(radians(th)) * h / 1000.0 for h in (35.0, 48.0, 65.0)]
        out("    %2.0f deg: tilting moment %.2f / %.2f / %.2f N m against %.2f N m of hold -> %s; sideways %.1f N on the pilot (hard)" % (
            th, dem[0], dem[1], dem[2], hold, "holds" if hold > dem[2] else ("holds at 48, opens by the stop's play at 65" if hold > dem[1] else "opens by the stop's play"), Wl * sin(radians(th))))
    RES["tilt"] = dict(hold_Nm=worst[4], hold_N_at_top=worst[5], lever=worst[6], M50=M50, d_tilt=d_tilt, d_boss=d_boss, pilot=(c_lo, c_hi),
                       top_50N=(d_tilt + d_boss + c_lo, d_tilt + d_boss + c_hi), stop_N=f_stop)
    return worst


# ============================================================================================ D. strength
def sec_strength(Fs):
    out("\n== D. STRENGTH, SECTION BY SECTION ==")
    W, Wa = INP["W_hook"], INP["W_above"]
    rows = []

    def row(el, case, what, stress, limit, note=""):
        sf = limit / stress if stress > 0 else float("inf")
        rows.append((el, case, what, stress, limit, sf, note))

    # ---- lifting, top to bottom
    out("  lifting case: %.0f N on the feet, %.1f N above them (shock factor 3 in the load); nylon limit %.0f MPa in a shock [brief 10.15], yield %.0f MPa at 130 C (est.)" % (
        W, Wa, INP["s_shock"], INP["s_y130"]))
    # 1 collar inserts (four M3 at r 31.0): pull-out per insert; design value hot 200 N (R13 1.3, est.)
    row("collar, 4 x M3 insert (R4_head)", "lift", "pull-out per insert (N against 200 N hot, est.)", Wa / 4, 200.0, "the head definition owns the collar")
    # 2 neck wall dia 56 / 52
    rn, rb = P["neck"][0], P["neck"][1]
    a_wall = pi * (rn ** 2 - rb ** 2)
    z_neck = pi * ((2 * rn) ** 4 - (2 * rb) ** 4) / (32 * 2 * rn)
    row("neck wall dia 56 / 52", "lift", "tension", Wa / a_wall, INP["s_shock"])
    row("neck wall", "carried on edge", "bending, %.0f N x 90 mm" % Wa, Wa * 90.0 / z_neck, INP["s_shock"])
    m_neck = INP["F_side"] * (INP["z_push"] - 27.0)
    row("neck wall at its foot (z 27)", "side 50 N", "bending, 50 N x %.0f mm" % (INP["z_push"] - 27.0), m_neck / z_neck, INP["s_shock"])
    # 3 skin as a ring plate between the neck's foot and the cap band [arch 3.7 formula; Timoshenko plate with a rigid central plug, clamped rim]
    k_tab = [(1.25, 0.115), (1.5, 0.220), (2.0, 0.405), (3.0, 0.703)]
    a_o = 56.0
    for fil, t, tag in ((3.5, 1.5, "brief 10.28 item 5 (R3.5 foot, 1.5 skin)"), (3.5, 1.8, "the same with the skin 1.8 at the foot"),
                        (P["up14"]["foot_R"], 1.30, "r3 model (R%.0f foot, 0.30 relief under it: skin 1.30)" % P["up14"]["foot_R"])):
        b_i = 28.0 + fil
        ratio = a_o / b_i
        kk = next(k0 + (k1 - k0) * (ratio - r0) / (r1 - r0) for (r0, k0), (r1, k1) in zip(k_tab, k_tab[1:]) if r0 <= ratio <= r1)
        row("drum-top skin, ring plate", "lift", "bending at the neck's foot, %s, k %.3f" % (tag, kk), kk * Wa / t ** 2, INP["s_shock"],
            "outside this definition (M-T01): for the lead")
        # sideways: plate with a rigid hub under a moment, rim fixed (Roark, trunnion loading): sigma = beta M / (a t^2)
        bt_tab = [(0.3, 2.947), (0.4, 2.062), (0.5, 1.489), (0.6, 1.067), (0.7, 0.731)]      # recalled from Roark, not re-opened: est.
        ba = b_i / a_o
        beta = next(k0 + (k1 - k0) * (ba - r0) / (r1 - r0) for (r0, k0), (r1, k1) in zip(bt_tab, bt_tab[1:]) if r0 <= ba <= r1)
        m_skin = INP["F_side"] * (INP["z_push"] - 26.3)
        row("drum-top skin, ring plate", "side 50 N", "bending at the neck's foot, %s, beta %.2f (est.)" % (tag, beta), beta * m_skin / (a_o * t ** 2), INP["s_shock"],
            "outside this definition (M-T01): for the lead")
    # 4 cap band as a ring on four columns [arch 3.7]
    I_band = 5.5 * 5.0 ** 3 / 12 - 2.7 * 2.2 ** 3 / 12
    c = P["cols"]
    spans = [(b - a) % 360 for a, b in zip(c["angles"], c["angles"][1:] + c["angles"][:1])]
    k_ring = 0.0342 * (max(spans) / 90.0) ** 2
    row("cap band, ring on 4 columns", "lift", "bending, longest span %.0f deg" % max(spans), k_ring * Wa * 56.0 * 2.5 / I_band, INP["s_shock"])
    # 5 columns: insert, screw, sleeve flange, pocket roof, stub
    C = R4["col"]
    row("column, M3 insert in the drum top", "lift", "pull-out per insert (N against 200 N hot, est.)", Wa / 4, 200.0, "the clamp itself is steel on brass: no load on the nylon")
    a_fl = pi * (C["sleeve"]["flange_d"] ** 2 - C["hole_d"] ** 2) / 4
    row("column, sleeve flange on the pocket floor", "lift", "bearing (%.1f mm2 each)" % a_fl, Wa / 4 / a_fl, INP["s_shock"])
    t_roof = C["split_z"] - C["pocket"][1]
    row("column, nylon over the pocket (%.1f thick)" % t_roof, "lift", "shear round dia %.1f" % C["pocket"][0], Wa / 4 / (pi * C["pocket"][0] * t_roof), INP["s_shock"] * 0.58)
    a_stub = pi * (C["stub_d"][0] ** 2 - C["pocket"][0] ** 2) / 4
    row("column stub wall dia %.1f / %.1f" % (C["stub_d"][0], C["pocket"][0]), "lift", "tension", Wa / 4 / a_stub, INP["s_shock"])
    row("column screw M3 18-8 (stress area 5.03 mm2)", "lift + clamp 0.5 N m", "tension, clamp 833 N (K 0.2, est.) plus the lift (against proof 450 MPa)", (833.0 + Wa / 4) / 5.03, 450.0)
    m_col = INP["F_side"] * (INP["z_push"] - C["split_z"])
    lev = 2 * C["r"] * cos(radians(min(spans) / 2.0))
    row("columns, joint plane z 17", "side 50 N", "pull per column on the far side (N against 200 N), lever %.0f mm" % lev, m_col / lev / 2, 200.0)
    row("column sleeve in its hole", "side 50 N", "bearing of 50 N / 4 on dia 5.0 x %.1f" % t_roof, INP["F_side"] / 4 / (5.0 * t_roof), INP["s_shock"])
    # 6 lower drum: ring beam, thick wall, foot
    F1 = W / 3
    wl = radians(WL) * 0.5 * (R4["wall_r"] + 61.5)            # the lug's width of wall at its mid radius
    t_w = 61.5 - R4["wall_r"]
    row("skirt wall above a foot (%.1f thick)" % t_w, "lift", "tension, %.0f deg of wall" % WL, F1 / (wl * t_w), INP["s_shock"])
    e = 0.5 * (R4["wall_r"] + 61.5) - R_F * 1000
    L_w = R4["beam"][1] - R4["foot_z"][1]
    row("skirt wall above a foot", "lift", "bending by the foot's moment %.0f N x %.2f mm (%.0f deg of wall; shelf, beam not counted)" % (F1, e, WL), 6 * F1 * e / (wl * t_w ** 2), INP["s_shock"])
    th = F1 * e * L_w / (INP["E_hot"] * wl * t_w ** 3 / 12)
    out("    stiffness: the 2.5 wall between foot and ring beam (%.1f long) turns %.4f rad under %.0f N per foot at 130 C: the foot's inner end drops %.3f mm (est.; shelf and neighbouring wall not counted)" % (
        L_w, th, F1, th * (R4["wall_r"] - R4["foot_r"][0])))
    arm_f = R4["wall_r"] - R_F * 1000
    bf = radians(WL + R4["foot_margin"]) * R4["wall_r"]
    row("foot at its root (3.0 x %.1f)" % bf, "lift", "bending, load %.2f mm from the wall" % arm_f, 6 * F1 * arm_f / (bf * 3.0 ** 2), INP["s_shock"])
    row("foot at its root", "lift, R1.0 root, Kt 1.5 (est.)", "peak", 1.5 * 6 * F1 * arm_f / (bf * 3.0 ** 2), INP["s_shock"])
    row("foot", "lift", "shear (1.5 F / A)", 1.5 * F1 / (bf * 3.0), INP["s_shock"] * 0.58)
    a_band = (band[1] - band[0]) * radians(WL) * R_F * 1000
    row("seat face foot / lug (%.1f mm2 each)" % a_band, "lift", "bearing", F1 / a_band, INP["s_shock"])
    row("seat face foot / lug", "static weight %.1f N" % INP["W_static"], "bearing, long term", INP["W_static"] / 3 / a_band, INP["s_long"])
    n_pre = 3 * f_plunger(C_POCKET) - INP["W_upper"]
    row("seat face foot / lug", "preload %.1f N" % n_pre, "bearing, permanent", n_pre / 3 / a_band, INP["s_long"])
    row("foot at its root", "preload %.1f N" % n_pre, "bending, permanent", 6 * (n_pre / 3) * arm_f / (bf * 3.0 ** 2), INP["s_long"])
    row("skirt wall above a foot", "preload %.1f N" % n_pre, "bending, permanent", 6 * (n_pre / 3) * e / (wl * t_w ** 2), INP["s_long"])
    # creep under the preload
    thc = (n_pre / 3) * e * L_w / (INP["E_creep"] * wl * t_w ** 3 / 12)
    dfoot = (n_pre / 3) * arm_f ** 3 / (3 * INP["E_creep"] * bf * 27.0 / 12)
    dcr = thc * (R4["wall_r"] - R_F * 1000) + dfoot
    out("    creep under the preload (%.1f N per foot, creep modulus %.0f MPa, est.): wall turns %.4f rad, foot bends %.4f mm: the seat band sinks %.3f mm; "
        "the plungers follow it (their bodies move with the drum). The neighbouring wall and the shelf are not counted: the real figure is smaller." % (
            n_pre / 3, INP["E_creep"], thc, dfoot, dcr))
    RES["creep_mm"] = dcr
    # boss under the plunger: the plunger pushes up into the blind hole
    # deck round the plunger boss: the physics review's own plate derivation gave 3.4 to 3.9 MPa for the 1.3 deck under 8.75 N (jp_calc row 23);
    # a clamped plate's stress goes with 1 / t2 and its deflection with 1 / t3: scaled to the pad (deck 2.1 thick, dia 11)
    t_pad = P["deck_top"][1][2] - R4["pad"][1]
    fpk = f_plunger(C_TRACK)
    row("deck pad round the plunger boss (%.1f thick)" % t_pad, "plunger %.1f N, permanent" % fpk, "plate bending at the boss, 3.9 MPa x (1.3 / t)2 x F / 8.75 (est.)", 3.9 * (1.3 / t_pad) ** 2 * fpk / 8.75, INP["s_long"])
    row("deck, 1.3 thick, at the pad's edge", "plunger %.1f N, permanent" % fpk, "plate bending, about 0.45 of the boss-edge moment (est.)", 0.45 * 3.9 * fpk / 8.75, INP["s_long"])
    row("plunger thread in the nylon (dia 3.5 hole, 8.2 long, half engaged)", "stop load 110 N (knock)", "shear of the nylon thread, area pi x 3.75 x 8.2 x 0.4", 110.0 / (pi * 3.75 * 8.2 * 0.4), INP["s_shock"] * 0.58)
    out("    creep of the down stop's play (1,000 h hot, creep modulus %.0f MPa, est.): deck with the pad 0.18 x (1.3 / %.1f)3 = %.3f mm (rev A: 0.18), wall above the foot %.3f mm: play %.3f -> about %.2f mm if never re-set" % (
        INP["E_creep"], t_pad, 0.18 * (1.3 / t_pad) ** 3, dcr, R4["stop_play"], R4["stop_play"] + 0.18 * (1.3 / t_pad) ** 3 + dcr))
    RES["stop_play_after_creep"] = R4["stop_play"] + 0.18 * (1.3 / t_pad) ** 3 + dcr
    # pilot sleeve
    row("pilot fit, aluminium on aluminium (dia 72.5 x 0.9)", "side 50 N", "bearing on the projected area", INP["F_side"] / (72.5 * 0.9), INP["s_al"])
    row("pilot sleeve's rim on the drum's land (nylon, dia 77.2 x 0.6)", "side 50 N", "bearing on the projected area", INP["F_side"] / (77.2 * 0.6), INP["s_shock"])
    # 7 hub: lug, post
    bl = radians(WL) * R4["lug_r"][0]
    arm_l = R_F * 1000 - R4["lug_r"][0]
    row("hub lug at its root (3.0 x %.1f, 6061)" % bl, "lift", "bending, load %.2f mm from the root" % arm_l, 6 * F1 * arm_l / (bl * 9.0), INP["s_al"])
    row("hub lug", "lift", "shear", 1.5 * F1 / (bl * 3.0), INP["s_al"] * 0.58)
    tp = R4["stem_r"][1] - R4["stem_r"][0]
    bp = radians(WL) * 0.5 * sum(R4["stem_r"])
    arm_p = R_F * 1000 - 0.5 * sum(R4["stem_r"])
    row("hub post (%.1f x %.1f, 6061)" % (tp, bp), "lift", "tension + bending, load %.2f mm from its mid plane" % arm_p, F1 / (tp * bp) + 6 * F1 * arm_p / (bp * tp ** 2), INP["s_al"])
    # 8 stop: abuse torque
    Ft = INP["T_abuse"] / R_F
    a_stop = 3.0 * (R4["lug_r"][1] - R4["foot_r"][0] - 0.4)          # the lug's corner radius R1.0 takes 0.4 of the flank
    row("stop block on the lug's flank (%.1f mm2)" % a_stop, "5 N m on ONE block", "bearing", Ft / a_stop, INP["s_shock"])
    row("stop block on the lug's flank", "5 N m on three blocks", "bearing", Ft / 3 / a_stop, INP["s_shock"])
    h_web = P["deck_z0_outer"] - R4["foot_z"][1]
    t_web = radians(R4["web_w_deg"]) * R_F * 1000
    row("stop block as a rib from the wall (%.1f x %.1f)" % (t_web, h_web), "5 N m on ONE block", "bending (deck and ring beam not counted)", 6 * Ft * arm_f / (h_web * t_web ** 2), INP["s_shock"])
    row("stop block as a rib from the wall", "1.3 N m twist, one block", "bending", 6 * (1.3 / R_F) * arm_f / (h_web * t_web ** 2), INP["s_shock"])
    # 9 sideways: shear at the joint
    row("lug end on the thick wall", "side 50 N on one lug", "bearing (3.0 x 8 mm projected)", INP["F_side"] / 24.0, INP["s_shock"])
    # 10 glass
    Mg = INP["F_side"] * (INP["z_push"] + 1.5)
    row("glass round the hole (3.0 mm, tempered)", "side 50 N", "plate bending, beta 2.5 M / (a t2), a 140.5 (est.; the dome is stiffer)", 2.5 * Mg / (140.5 * 9.0), 40.0, "40 MPa = design value for tempered soda-lime (est.)")
    I_g1 = pi / 4 * (54.0 ** 4 - 50.0 ** 4)
    row("gasket G1 under the flange (r 50 to 54)", "side 50 N", "pressure change at the edge (MPa against the clamp's 0.14, est.)", Mg * 54.0 / I_g1, 0.14, "the gasket stays squeezed all round")
    w_rim = (0.158 + 0.064 + 0.25) * 9.81 * 3
    w_gl = 0.528 * 9.81 * 3
    row("glass hanging from the hub and nut", "lift", "plate bending, 1.5 W / t2 (est.; rim %.0f N at the edge, glass %.0f N)" % (w_rim, w_gl), 1.5 * (w_rim + w_gl) / 9.0, 40.0)
    out("  %-44s %-30s %-74s %9s %7s %7s" % ("element", "case", "what", "value", "limit", "factor"))
    tab = []
    for el, case, what, s, lim, sf, note in rows:
        out("  %-44s %-30s %-74s %9.2f %7.1f %7.1f  %s" % (el[:44], case[:30], what[:74], s, lim, sf, note))
        tab.append((el, case, what, round(s, 3), lim, round(sf, 2), note))
    RES["strength"] = tab
    weak = min((r for r in rows if "outside this definition" not in r[6]), key=lambda r: r[5])
    out("  smallest factor among this definition's own sections: %.1f (%s, %s)" % (weak[5], weak[0], weak[1]))
    weak2 = min(rows, key=lambda r: r[5])
    out("  smallest factor of the whole path: %.2f (%s, %s, %s)" % (weak2[5], weak2[0], weak2[1], weak2[2]))
    RES["weakest_own"] = (weak[0], weak[1], round(weak[5], 2))
    RES["weakest_all"] = (weak2[0], weak2[1], weak2[2], round(weak2[5], 2))


def main():
    out("R4 JOINT CALCULATIONS, REVISION B")
    Fs, Fm = sec_preload()
    sec_torque(Fs, Fm)
    sec_tilt(Fs)
    sec_strength(Fs)
    open(os.path.join(HERE, "r4_joint_calc.out"), "w").write("\n".join(LOG) + "\n")
    json.dump(RES, open(os.path.join(HERE, "r4_joint_calc.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
