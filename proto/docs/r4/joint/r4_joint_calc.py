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
    z_push=46.0,                  # height of the sideways push: mid height of the head (z 37.0 to 54.6)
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
C_TRACK = ZTR - (R4["boss"][2] - R4["plunger_set"] - pl["travel"])  # ball compression on the track
C_POCKET = C_TRACK - R4["dimple"][1]                              # in the detent pocket
R_P = R4["track_r"] / 1000.0
band = (R4["foot_r"][0] + R4["foot_chamfer"], R4["lug_r"][1] - R4["lug_edge_chamfer"])   # seat band r 55.2 to 57.9
R_F = 0.5 * (band[0] + band[1]) / 1000.0
R_R = 0.5 * (R4["slip_ring"][0] + P["well_r"][1]) / 1000.0        # slip ring on the rim
RAMP = degrees(atan(R4["ramp_drop"] / (R4["track_r"] * (sin(radians(R4["ramp_deg"][1])) - sin(radians(R4["ramp_deg"][0]))))))
Rd, hd, _ = R4["dimple"]
GAMMA = degrees(asin(sqrt(2 * Rd * hd - hd * hd) / Rd))            # steepest slope of the pocket, at its mouth


def f_plunger(c):
    """Force of one plunger at compression c (mm); 0 if the ball does not touch."""
    return 0.0 if c <= 0 else pl["f_ext"] + K_PL * min(c, pl["travel"])


def seal_force(grade="soft", squeeze=None):
    """Sponge ring 3.2 thick between the sleeve foot and the slip ring: force at a given squeeze (mm), linear in the squeeze
    about the 25 % value (est.)."""
    r0, r1 = R4["seal_r"]
    area = pi * (r1 ** 2 - r0 ** 2)
    gap = R4["sleeve_foot_z"] - ZTR - R4["slip_ring"][2]
    sq = (3.2 - gap) if squeeze is None else squeeze
    return max(0.0, area * INP["sponge_kPa"][grade] / 1000.0 * (sq / 3.2) / 0.25), area, gap, sq


# ============================================================================================ A. preload
def sec_preload():
    out("== A. PRELOAD (drum pushed up against the three lugs) ==")
    out("  plunger %s (UNCONFIRMED data): %.1f N extended, %.1f N compressed, travel %.1f mm -> rate %.2f N/mm each" % (pl["pn"], pl["f_ext"], pl["f_comp"], pl["travel"], K_PL))
    out("  ball compression: %.2f mm on the track, %.2f mm in the pocket (body end flush with the boss face, boss face %.2f over the track)" % (
        C_TRACK, C_POCKET, R4["boss"][2] - ZTR))
    Fs, area, gap, sq = seal_force("soft")
    Fm = seal_force("medium")[0]
    out("  seal: sponge ring r %.1f to %.1f (%.0f mm2), 3.2 thick in a %.2f gap: squeeze %.2f mm (%.0f %%): %.1f N with soft sponge, %.1f N with medium (est.)" % (
        R4["seal_r"][0], R4["seal_r"][1], area, gap, sq, 100 * sq / 3.2, Fs, Fm))
    # tolerance chain of the ball's compression: printed step foot top -> boss face; hub lug underside -> track; setting; pocket depth; nose
    chain = [("printed step, foot top to boss face (%.2f)" % (R4["foot_z"][1] - R4["boss"][2]), INP["tol_print"][0], INP["tol_print"][1]),
             ("hub, lug underside to track (machined)", 0.05, 0.05), ("plunger set flush by eye and straight edge", 0.10, 0.10),
             ("pocket depth", 0.03, 0.03), ("ball's stand-out (plunger maker, est.)", 0.05, 0.05)]
    likely = sqrt(sum(a * a for _, a, _ in chain))
    worst = sum(b for _, _, b in chain)
    for n, a, b in chain:
        out("    tolerance: %-52s likely +-%.2f   worst +-%.2f" % (n, a, b))
    out("    ball compression in the pocket: %.2f nominal; likely %.2f to %.2f (root sum of squares +-%.2f); worst %.2f to %.2f (straight sum +-%.2f)" % (
        C_POCKET, C_POCKET - likely, C_POCKET + likely, likely, C_POCKET - worst, C_POCKET + worst, worst))
    rows = []
    for name, c in (("nominal", C_POCKET), ("likely low", C_POCKET - likely), ("likely high", C_POCKET + likely), ("worst low", C_POCKET - worst), ("worst high", C_POCKET + worst)):
        fp = 3 * f_plunger(c)
        rows.append((name, c, fp))
    # seal tolerance: sleeve (print) + foot-to-land (print) + hub
    sl_likely, sl_worst = sqrt(2 * INP["tol_print"][0] ** 2 + 0.07 ** 2), 2 * INP["tol_print"][1] + 0.1
    out("    seal squeeze: %.2f nominal; likely %.2f to %.2f; worst %.2f to %.2f (two prints and the hub)" % (sq, sq - sl_likely, sq + sl_likely, sq - sl_worst, sq + sl_worst))
    out("  %-12s %12s %14s %16s %16s %18s" % ("case", "ball comp.", "3 plungers N", "seal soft N", "total soft N", "total medium N"))
    tab = []
    for (name, c, fp), dsq in zip(rows, (0.0, -sl_likely, sl_likely, -sl_worst, sl_worst)):
        fs = seal_force("soft", sq + dsq)[0]
        fm = seal_force("medium", sq + dsq)[0]
        out("  %-12s %12.2f %14.1f %16.1f %16.1f %18.1f" % (name, c, fp, fs, fp + fs, fp + fm))
        tab.append((name, round(c, 3), round(fp, 2), round(fs, 2), round(fp + fs, 2), round(fp + fm, 2)))
    RES["preload"] = dict(rows=tab, k=K_PL, c_track=C_TRACK, c_pocket=C_POCKET, seal_soft=Fs, seal_medium=Fm, likely=likely, worst=worst)
    out("  trim: one quarter turn of a plunger (M4 x 0.7) moves it 0.175 mm = %.2f N each, %.1f N for three" % (0.175 * K_PL, 3 * 0.175 * K_PL))
    out("  'rigid' setting: every plunger half a turn in from flush (body 0.35 proud, 0.10 over the track): pocket compression %.2f, three plungers %.1f N, "
        "down-stop play 0.10 on steel" % (C_POCKET + 0.35, 3 * f_plunger(C_POCKET + 0.35)))
    return Fs, Fm


# ============================================================================================ B. torque
def torque(fp_each_track, fp_each_pocket, f_seal, mu):
    mu_s, mu_b, mu_r = mu
    W = INP["W_upper"]
    n_tr = max(0.0, 3 * fp_each_track + f_seal - W)
    n_pk = max(0.0, 3 * fp_each_pocket + f_seal - W)
    phi = degrees(atan(mu_b))
    t_free = max(0.0, f_seal - W) * mu_s * R_F + f_seal * mu_r * R_R            # feet rubbing under the lugs by the seal's push only
    t_lock = n_tr * mu_s * R_F + 3 * fp_each_track * R_P * tan(radians(RAMP + phi)) + f_seal * mu_r * R_R
    t_track = n_tr * mu_s * R_F + 3 * fp_each_track * R_P * mu_b + f_seal * mu_r * R_R
    t_unlock = n_pk * mu_s * R_F + 3 * fp_each_pocket * R_P * tan(radians(GAMMA + phi)) + f_seal * mu_r * R_R
    t_detent = 3 * fp_each_pocket * R_P * tan(radians(GAMMA + phi))
    return t_free, t_lock, t_track, t_unlock, t_detent, n_pk


def sec_torque(Fs, Fm):
    out("\n== B. TWIST TORQUE (N m) ==")
    out("  radii: seat band r %.1f to %.1f (mean %.2f); ball track r %.1f; slip ring on the rim r %.2f" % (band[0], band[1], R_F * 1000, R_P * 1000, R_R * 1000))
    out("  ramp %.1f deg (%.2f mm over %.0f deg of turn); pocket: sphere R%.1f, %.2f deep, steepest slope %.1f deg at its mouth, mouth dia %.2f" % (
        RAMP, R4["ramp_drop"], R4["ramp_deg"][1] - R4["ramp_deg"][0], Rd, hd, GAMMA, 2 * sqrt(2 * Rd * hd - hd * hd)))
    out("  T lock   = N seat x mu seat x r seat + F plungers x r track x tan(ramp + ball friction angle) + F seal x mu x r rim")
    out("  T unlock = the same with the pocket's steepest slope in place of the ramp")
    tab = []
    cases = [("nominal, soft sponge", C_TRACK, C_POCKET, Fs), ("nominal, medium sponge", C_TRACK, C_POCKET, Fm),
             ("likely low (ball -0.20, seal low)", C_TRACK - 0.20, C_POCKET - 0.20, 0.7 * Fs), ("likely high (ball +0.20, seal high, medium)", C_TRACK + 0.20, C_POCKET + 0.20, 1.3 * Fm),
             ("trimmed -1/4 turn, soft sponge", C_TRACK - 0.175, C_POCKET - 0.175, Fs), ("'rigid' +1/2 turn, soft sponge", C_TRACK + 0.35, C_POCKET + 0.35, Fs)]
    out("  %-44s %-9s %7s %7s %7s %8s %8s %8s" % ("case", "state", "free", "lock", "slide", "unlock", "detent", "N seat"))
    for name, ct, cp, fs in cases:
        for st, mu in INP["mu"].items():
            t = torque(f_plunger(ct), f_plunger(cp), fs, mu)
            flag = "" if (0.3 <= t[3] <= 0.8 and t[1] <= 0.8) else "  <-- outside 0.3 to 0.8"
            out("  %-44s %-9s %7.2f %7.2f %7.2f %8.2f %8.2f %8.1f%s" % (name, st, t[0], t[1], t[2], t[3], t[4], t[5], flag))
            tab.append((name, st) + tuple(round(x, 3) for x in t))
    RES["torque"] = tab
    # the detent's force
    fp = f_plunger(C_POCKET)
    for st, mu in INP["mu"].items():
        phi = degrees(atan(mu[1]))
        out("  detent, %-9s: tangential force to leave the pockets %.1f N at r %.1f (three balls, %.2f N each pressing down); it pulls the drum into the stop with up to %.1f N" % (
            st, 3 * fp * tan(radians(GAMMA + phi)), R_P * 1000, fp, 3 * fp * tan(radians(max(0.0, GAMMA - phi)))))
    # the physical limit behind the brief's two numbers
    out("  why 25 N and 0.8 N m meet only when the faces are not both dry and hot: friction alone under N = 25 N at r %.1f is %.2f N m at mu 0.40, %.2f at 0.30, %.2f at 0.12" % (
        R_F * 1000, 25 * 0.40 * R_F, 25 * 0.30 * R_F, 25 * 0.12 * R_F))
    # Hertz pressure of the ball on the anodised track
    Es = 1.0 / ((1 - 0.3 ** 2) / 200e3 + (1 - 0.33 ** 2) / 69e3)
    for nm, F, Reff in (("on the flat track", f_plunger(C_TRACK), pl["ball_d"] / 2), ("in the pocket (R3 against R1.25)", f_plunger(C_POCKET), 1.0 / (1.0 / (pl["ball_d"] / 2) - 1.0 / Rd))):
        p0 = (6 * F * Es ** 2 / (pi ** 3 * Reff ** 2)) ** (1.0 / 3.0)
        out("  ball contact %s: %.1f N, Hertz peak pressure %.0f MPa (est.; 6061-T6 starts to yield under the surface at about 1.6 x 240 = 380 MPa)" % (nm, F, p0))
        RES["hertz_" + nm.split()[0] + "_" + nm.split()[-1]] = p0


# ============================================================================================ C. tilt
def sec_tilt(Fs):
    out("\n== C. SIDEWAYS PUSH ON THE HEAD: when does the drum start to tilt, and how far can it go ==")
    A = R4["lug_angles"]
    rf = R_F * 1000
    feet = [(rf * cos(radians(a)), rf * sin(radians(a))) for a in A]
    pls = [(R4["track_r"] * cos(radians(a)), R4["track_r"] * sin(radians(a))) for a in A]
    fp = f_plunger(C_POCKET)
    arm = INP["z_push"] - R4["lug_z"][0]
    worst = None
    for i in range(3):
        a, b = feet[i], feet[(i + 1) % 3]                # the two feet that stay in contact
        c = feet[(i + 2) % 3]
        nx, ny = -(b[1] - a[1]), (b[0] - a[0])
        L = math.hypot(nx, ny)
        nx, ny = nx / L, ny / L
        if (c[0] - a[0]) * nx + (c[1] - a[1]) * ny < 0:
            nx, ny = -nx, -ny                             # normal pointing to the foot that opens
        d = lambda p: (p[0] - a[0]) * nx + (p[1] - a[1]) * ny    # noqa: E731
        m = sum(fp * d(p) for p in pls) + (Fs - INP["W_upper"]) * d((0.0, 0.0))      # N mm restoring moment about the pivot line
        d_stop = d((R4["beam"][0][0] + 0.6) * cos(radians(A[(i + 2) % 3])) if False else (57.9 * cos(radians(A[(i + 2) % 3])), 57.9 * sin(radians(A[(i + 2) % 3]))))
        row = (A[i], A[(i + 1) % 3], A[(i + 2) % 3], d((0, 0)), m / 1000.0, m / arm, d_stop)
        out("  pivot on the feet at %3.0f and %3.0f deg (line %.1f mm from the axis); the foot at %3.0f opens: holding moment %.2f N m = %.1f N at the head (z %.0f, arm %.1f mm); down stop %.0f mm from the line" % (
            row[0], row[1], row[3], row[2], row[4], row[5], INP["z_push"], arm, row[6]))
        if worst is None or row[4] < worst[4]:
            worst = row
    M = INP["F_side"] * arm / 1000.0
    out("  the 50 N push is %.2f N m about the seat plane (z %.1f). The smallest holding moment is %.2f N m (%.1f N at the head)." % (M, R4["lug_z"][0], worst[4], worst[5]))
    dn = R4["beam"][1] - R4["lug_z"][1]
    for nm, dd in (("nominal", dn), ("least, worst print", max(0.05, dn - INP["tol_print"][1] - 0.05)), ("most, worst print", dn + INP["tol_print"][1] + 0.05)):
        tilt = dd / worst[6]
        out("  beyond that the drum tilts until the ring beam meets the lug top: play %.2f mm (%s) = %.2f deg = %.2f mm sideways at the head's top (z 54.6)" % (
            dd, nm, degrees(tilt), tilt * (54.6 - R4["lug_z"][0])))
    f_stop = (M - worst[4]) * 1000.0 / worst[6]
    out("  at 50 N the down stop then carries %.0f N (nylon on the lug top, %.0f mm2: %.1f MPa) and each of the two feet up to %.0f N" % (
        f_stop, 1.3 * radians(WL) * 57.25, f_stop / (1.3 * radians(WL) * 57.25), (f_stop + 3 * fp + Fs) / 2))
    out("  with the 'rigid' setting the play is 0.10 mm on the steel plunger bodies: %.2f deg, %.2f mm at the head's top" % (degrees(0.10 / (worst[3] + R4["track_r"])), 0.10 / (worst[3] + R4["track_r"]) * (54.6 - R4["lug_z"][0])))
    # what the lid on a pan can pass on
    Wlid = (1.194 + 0.218) * 9.81
    out("  on a pan the whole lid (%.1f N) slides at mu x W = %.1f N (mu 0.6) to %.1f N (mu 1.0), or tips about the rim at about %.1f N (10 in pan, r 128, push at 119 mm above the seat):" % (
        Wlid, 0.6 * Wlid, Wlid, Wlid * 128.0 / 119.0))
    out("  so a lid that only sits on a pan cannot pass more than about %.0f N sideways to the joint; the 50 N case needs the rim to be held." % (Wlid * 128.0 / 119.0))
    RES["tilt"] = dict(hold_Nm=worst[4], hold_N_at_head=worst[5], lever=worst[6], M50=M)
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
    for fil, t, tag in ((5.0, 1.5, "definition (R5 foot, 1.5 skin)"), (P["up14"]["foot_R"], 1.5, "r3 model (R%.0f foot, 1.5 skin)" % P["up14"]["foot_R"]),
                        (P["up14"]["foot_R"], 1.30, "r3 model with the 0.30 relief of REVIEW R-3 under the foot (skin 1.30 at r 30)")):
        b_i = 28.0 + fil
        ratio = a_o / b_i
        kk = next(k0 + (k1 - k0) * (ratio - r0) / (r1 - r0) for (r0, k0), (r1, k1) in zip(k_tab, k_tab[1:]) if r0 <= ratio <= r1)
        row("drum-top skin, ring plate", "lift", "bending at the neck's foot, %s, k %.3f" % (tag, kk), kk * Wa / t ** 2, INP["s_shock"],
            "outside this definition: for the lead" if t < 1.5 or fil < 5 else "")
        # sideways: plate with a rigid hub under a moment, rim fixed (Roark, trunnion loading): sigma = beta M / (a t^2)
        bt_tab = [(0.3, 2.947), (0.4, 2.062), (0.5, 1.489), (0.6, 1.067), (0.7, 0.731)]      # recalled from Roark, not re-opened: est.
        ba = b_i / a_o
        beta = next(k0 + (k1 - k0) * (ba - r0) / (r1 - r0) for (r0, k0), (r1, k1) in zip(bt_tab, bt_tab[1:]) if r0 <= ba <= r1)
        m_skin = INP["F_side"] * (INP["z_push"] - 26.3)
        row("drum-top skin, ring plate", "side 50 N", "bending at the neck's foot, %s, beta %.2f (est.)" % (tag, beta), beta * m_skin / (a_o * t ** 2), INP["s_shock"],
            "outside this definition: for the lead" if t < 1.5 or fil < 5 else "")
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
    row("column screw M3 (stress area 5.03 mm2)", "lift", "tension added to the clamp load (against 12.9 proof 970 MPa)", Wa / 4 / 5.03, 970.0)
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
    n_pre = 3 * f_plunger(C_POCKET) + Fs - INP["W_upper"]
    row("seat face foot / lug", "preload %.1f N" % n_pre, "bearing, permanent", n_pre / 3 / a_band, INP["s_long"])
    row("foot at its root", "preload %.1f N" % n_pre, "bending, permanent", 6 * (n_pre / 3) * arm_f / (bf * 3.0 ** 2), INP["s_long"])
    row("skirt wall above a foot", "preload %.1f N" % n_pre, "bending, permanent", 6 * (n_pre / 3) * e / (wl * t_w ** 2), INP["s_long"])
    # creep under the preload
    thc = (n_pre / 3) * e * L_w / (INP["E_creep"] * wl * t_w ** 3 / 12)
    dfoot = (n_pre / 3) * arm_f ** 3 / (3 * INP["E_creep"] * bf * 27.0 / 12)
    dcr = thc * (R4["wall_r"] - R_F * 1000) + dfoot
    out("    creep under the preload (%.1f N per foot, creep modulus %.0f MPa, est.): wall turns %.4f rad, foot bends %.4f mm: the seat band sinks %.3f mm; "
        "three plungers lose %.1f N of %.1f N (%.0f %%). The neighbouring wall and the shelf are not counted: the real figure is smaller." % (
            n_pre / 3, INP["E_creep"], thc, dfoot, dcr, 3 * dcr * K_PL, 3 * f_plunger(C_POCKET), 100 * 3 * dcr * K_PL / (3 * f_plunger(C_POCKET))))
    RES["creep_mm"] = dcr
    # boss under the plunger: the plunger pushes up into the blind hole
    a_boss = pi * (R4["boss_hole"][0] / 2) ** 2
    row("plunger boss, blind end", "plunger fully compressed %.1f N" % pl["f_comp"], "bearing of the body's end (permanent)", pl["f_comp"] / a_boss, INP["s_long"])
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
    a_stop = 3.0 * (R4["lug_r"][1] - R4["foot_r"][0])
    row("stop block on the lug's flank (%.1f mm2)" % a_stop, "5 N m on ONE block", "bearing", Ft / a_stop, INP["s_shock"])
    row("stop block on the lug's flank", "5 N m on three blocks", "bearing", Ft / 3 / a_stop, INP["s_shock"])
    h_web = P["deck_z0_outer"] - R4["foot_z"][1]
    t_web = radians(R4["web_w_deg"]) * R_F * 1000
    row("stop block as a rib from the wall (%.1f x %.1f)" % (t_web, h_web), "5 N m on ONE block", "bending (deck and ring beam not counted)", 6 * Ft * arm_f / (h_web * t_web ** 2), INP["s_shock"])
    row("stop block as a rib from the wall", "0.8 N m twist, one block", "bending", 6 * (0.8 / R_F) * arm_f / (h_web * t_web ** 2), INP["s_shock"])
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
    out("R4 JOINT CALCULATIONS")
    Fs, Fm = sec_preload()
    sec_torque(Fs, Fm)
    sec_tilt(Fs)
    sec_strength(Fs)
    open(os.path.join(HERE, "r4_joint_calc.out"), "w").write("\n".join(LOG) + "\n")
    json.dump(RES, open(os.path.join(HERE, "r4_joint_calc.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
