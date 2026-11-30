"""Lens review of R4_joint.md (strength, physics, tolerances): own recomputation by calculation.

    cd proto/docs/r4/review/joint_physics && python3 jp_calc.py     # writes jp_calc.out and jp_calc.json

Independent of joint/r4_joint_calc.py: formulas written out here; only the parameter block (r4_joint_params.R4), the r3
parameters (params.P) and fits.ALPHA are read. "(est.)" = estimate. Material data used (all est. unless noted):
  PA12 MJF: E 1,700 MPa at 23 C [R1 table], 300 MPa short-time at 110-130 C, creep modulus 120 MPa (1,000 h, 100-130 C)
  and 80 MPa (pessimistic); tensile about 48 MPa at 23 C (maker's sheet, from memory), about half at 110-130 C; brief 10.15
  limits 12 MPa shock / 3 MPa long; shear limits 0.58 x those. CTE PA12 100e-6, 6061 23e-6 per K [fits.ALPHA].
  6061-T6: 215 MPa at 130 C. 18-8 (A2-70) screw: proof about 450 MPa. RTV108 cured: Shore A about 25, E about 0.9 MPa.
Settings examined: "flush" (the definition's nominal) and "rigid" (the lead's answer to section 15: plunger body turned
in until it touches the track, then backed off 1/8 turn = 0.0875 mm on M4 x 0.7).
"""
import json
import os
import sys
from math import asin, atan, cos, degrees, exp, log, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1")))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "joint")))
from params import P  # noqa: E402
from r4_joint_params import R4  # noqa: E402
from fits import ALPHA  # noqa: E402

LOG, RES = [], {}


def out(s=""):
    print(s)
    LOG.append(s)


g = 9.81
W_UP = 0.218 * g                     # upper lid weight, N
PL = R4["plunger"]
K = (PL["f_comp"] - PL["f_ext"]) / PL["travel"]     # 7.75 N/mm (UNCONFIRMED data, lead: design with 4 to 10 N)
TRAVEL = PL["travel"]
R_T = R4["track_r"]                  # 48.3
R_S = 56.55                          # seat band centre
R_RIM = 36.25                        # slip ring on the well rim
Rp, hp = R4["dimple"][0], R4["dimple"][1]
rb = PL["ball_d"] / 2
MU = dict(greasy=(0.12, 0.05, 0.12), dry20=(0.30, 0.12, 0.30), dry100=(0.40, 0.15, 0.40))   # definition's (est.) values, kept
SEAL_AREA = pi * (R4["seal_r"][1] ** 2 - R4["seal_r"][0] ** 2)


def fpl(c, scale=1.0):
    return 0.0 if c <= 0 else scale * (PL["f_ext"] + K * min(c, TRAVEL))


def seal(sq, kpa=24.0):
    return max(0.0, SEAL_AREA * kpa / 1000.0 * (sq / 3.2) / 0.25)


# ============================================================ A. preload, flush and rigid
out("== A. PRELOAD ==")
c_tr_flush = P["hub_top_z"] - (R4["boss"][2] - TRAVEL)            # 0.35
gap_rigid = 0.7 / 8                                                # 1/8 turn back from touching the track
c_tr_rigid = TRAVEL - gap_rigid
cases = {"flush": (c_tr_flush, c_tr_flush - hp), "rigid": (c_tr_rigid, c_tr_rigid - hp)}
for nm, (ct, cp) in cases.items():
    out("  %-6s ball pushed in %.3f on the track, %.3f in the pocket: %.2f / %.2f N each, three %.1f / %.1f N; ball travel left on the track %.3f" % (
        nm, ct, cp, fpl(ct), fpl(cp), 3 * fpl(ct), 3 * fpl(cp), TRAVEL - ct))
sq_nom = 3.2 - (R4["sleeve_foot_z"] - P["hub_top_z"] - R4["slip_ring"][2])
out("  seal squeeze %.2f nominal -> %.1f N soft (24 kPa at 25 %%), %.1f N medium (48 kPa) (est.)" % (sq_nom, seal(sq_nom), seal(sq_nom, 48)))
F_rig_pk = 3 * fpl(cases["rigid"][1])
N_rig = F_rig_pk + seal(sq_nom) - W_UP
out("  rigid setting: seat force %.1f N (plungers in the pocket %.1f + seal %.1f - upper lid %.1f); independent of the printed step" % (
    N_rig, F_rig_pk, seal(sq_nom), W_UP))
out("  with the plunger's force at 4 to 10 N (lead's note) and spring scatter +-20 %% (est.): three plungers %.1f to %.1f N" % (
    0.8 * F_rig_pk, 1.2 * F_rig_pk))
RES["preload"] = dict(flush=(3 * fpl(cases["flush"][1]) + seal(sq_nom) - W_UP), rigid=N_rig)

# ============================================================ B. torque
out("\n== B. TWIST TORQUE (N m): T = N mu_s r_s + 3 F r_t tan(slope + phi_b) + F_seal mu_r r_rim ==")
ramp = degrees(atan(R4["ramp_drop"] / (R_T * (sin(radians(10)) - sin(radians(3))))))
gam = degrees(asin(sqrt(2 * Rp * hp - hp * hp) / Rp))
out("  ramp %.2f deg; pocket steepest slope %.2f deg (sphere R%.1f, %.2f deep), reached when the ball centre is %.3f from the pocket centre" % (
    ramp, gam, Rp, hp, (Rp - rb) * sin(radians(gam))))


def torque(ct, cp, fs, mu, sc=1.0):
    ms, mb, mr = mu
    ft, fp = fpl(ct, sc), fpl(cp, sc)
    nt, npk = max(0, 3 * ft + fs - W_UP), max(0, 3 * fp + fs - W_UP)
    pb = degrees(atan(mb))
    lock = (nt * ms * R_S + 3 * ft * R_T * tan(radians(ramp + pb)) + fs * mr * R_RIM) / 1000
    unlock = (npk * ms * R_S + 3 * fp * R_T * tan(radians(gam + pb)) + fs * mr * R_RIM) / 1000
    return lock, unlock


tab = []
for nm, (ct, cp) in cases.items():
    for sname, fs in (("soft sponge nominal", seal(sq_nom)), ("medium sponge likely high (0.87)", seal(0.87, 48))):
        for sc in (1.0, 1.2):
            row = [nm, sname, sc]
            for st, mu in MU.items():
                l, u = torque(ct, cp, fs, mu, sc)
                row += [round(l, 2), round(u, 2)]
            tab.append(row)
            out("  %-6s %-33s spring x%.1f | greasy %.2f / %.2f | dry 20 C %.2f / %.2f | dry 100 C %.2f / %.2f  (lock / unlock)" % tuple(row))
RES["torque"] = tab
out("  lead's limits: 1.0 N m at room temperature, 1.3 N m dry at 100 C; brief 10.17: 0.3 or more")

# ============================================================ C. detent at the stop
out("\n== C. DETENT: does the ball pull the drum into the stop? ==")
for st, mu in MU.items():
    pb = degrees(atan(mu[1]))
    out("  %-7s ball friction angle %.1f deg:" % (st, pb))
    for d in (-0.2, -0.05, 0.0, 0.15, 0.26, 0.35, 0.45, 0.5):
        beta = degrees(asin(max(-1, min(1, d / (Rp - rb))))) if abs(d) <= (Rp - rb) * sin(radians(gam)) else gam
        for nm, (ct, cp) in cases.items():
            pass
        f = 3 * fpl(cases["rigid"][1]) * tan(radians(beta - pb)) if beta > pb else 0.0
        out("     ball %+.2f mm before the pocket centre at the stop: slope %.1f deg -> pull into the stop %.2f N (rigid setting)%s" % (
            d, beta, f, "   <- the ball pushes the drum AWAY from the stop" if d < 0 else ("   <- no pull: friction holds" if f == 0 else "")))
d_need = (Rp - rb) * sin(radians(degrees(atan(0.15)) + 3.0))
out("  pull of 1 N or more dry at 100 C needs the slope >= %.1f deg: ball >= %.2f mm before the centre; the sphere ends at %.2f: window %.2f mm" % (
    degrees(atan(0.15)) + 3.0, d_need, (Rp - rb) * sin(radians(gam)), (Rp - rb) * sin(radians(gam)) - d_need))
out("  the definition's own range of this position: likely -0.05 to 0.35, worst -0.2 to 0.5 (fit table): wider than the window")

# ============================================================ D. sideways push: tilt, slip, translation
out("\n== D. SIDEWAYS PUSH ON THE HEAD ==")
z_seat = R4["lug_z"][0]
head_top = 54.6
A = R4["lug_angles"]
feet = [(R_S * cos(radians(a)), R_S * sin(radians(a))) for a in A]


def hold_moment(fp, fs):
    best = None
    for i in range(3):
        a, b, c = feet[i], feet[(i + 1) % 3], feet[(i + 2) % 3]
        nx, ny = -(b[1] - a[1]), (b[0] - a[0])
        L = sqrt(nx * nx + ny * ny)
        nx, ny = nx / L, ny / L
        if (c[0] - a[0]) * nx + (c[1] - a[1]) * ny < 0:
            nx, ny = -nx, -ny
        dd = lambda p: (p[0] - a[0]) * nx + (p[1] - a[1]) * ny      # noqa: E731
        m = sum(fp * dd((R_T * cos(radians(q)), R_T * sin(radians(q)))) for q in A) + (fs - W_UP) * dd((0, 0))
        d_pl = dd((R_T * cos(radians(A[(i + 2) % 3])), R_T * sin(radians(A[(i + 2) % 3]))))
        d_claw = dd((57.9 * cos(radians(A[(i + 2) % 3])), 57.9 * sin(radians(A[(i + 2) % 3]))))
        if best is None or m < best[0]:
            best = (m, d_pl, d_claw)
    return best


for nm, (ct, cp) in cases.items():
    m, d_pl, d_claw = hold_moment(fpl(cp), seal(sq_nom))
    for zp in (46.0, head_top):
        arm = zp - z_seat
        out("  %-6s push at z %.1f (arm %.1f): no tilt below %.1f N (holding %.2f N m); down-stop %.0f mm (plunger) / %.0f mm (claw) from the pivot line" % (
            nm, zp, arm, m / arm, m / 1000, d_pl, d_claw))
    RES["hold_" + nm] = m / 1000

# deck under the plunger boss: annular plate, clamped at r = a, rigid boss r = b guided, central load P (own derivation)


def boss_plate(Pn, E, t, a, b, nu=0.38):
    """Deflection of the boss (mm) and the largest radial bending stress (MPa) of a clamped annular plate with a rigid,
    guided boss under a central load Pn: w(r) = C1 + C2 ln r + C3 r^2 + Pn r^2 ln r / (8 pi D), solved for w'(a)=0,
    w'(b)=0, w(a)=0."""
    import numpy as np
    D = E * t ** 3 / (12 * (1 - nu * nu))
    k = Pn / (8 * pi * D)
    # w' = C2/r + 2 C3 r + k (2 r ln r + r)
    Amat = np.array([[1 / a, 2 * a], [1 / b, 2 * b]])
    rhs = -k * np.array([2 * a * log(a) + a, 2 * b * log(b) + b])
    C2, C3 = np.linalg.solve(Amat, rhs)
    w = lambda r: C2 * log(r) + C3 * r * r + k * r * r * log(r)      # noqa: E731
    defl = w(a) - w(b)
    def mr(r):
        w2 = -C2 / r ** 2 + 2 * C3 + k * (2 * log(r) + 3)
        w1 = C2 / r + 2 * C3 * r + k * (2 * r * log(r) + r)
        return -D * (w2 + nu * w1 / r)
    s = max(abs(mr(a)), abs(mr(b))) * 6 / t ** 2
    return abs(defl), s


t_deck = P["deck_top"][1][2] - P["deck_z0_outer"]
for a_pl in (8.0, 9.0):
    for nm, Pn, E in (("rigid preload, creep 1,000 h (E 120)", fpl(cases["rigid"][1]), 120.0), ("rigid preload, creep pessimistic (E 80)", fpl(cases["rigid"][1]), 80.0),
                      ("rigid preload, 23 C (E 1,700)", fpl(cases["rigid"][1]), 1700.0)):
        dfl, s = boss_plate(Pn, E, t_deck, a_pl, R4["boss"][1] / 2)
        out("  deck %.1f thick round the boss, plate radius %.0f: %-40s P %.1f N: boss moves %.3f mm, stress %.2f MPa (limit 3 long)" % (t_deck, a_pl, nm, Pn, dfl, s))
        RES["deck_%s_%d" % (nm.split(",")[1].strip().split()[0], a_pl)] = (dfl, s)

# creep of the wall above the foot under the rigid preload (definition's model, scaled), plus the deck
n_foot = N_rig / 3
wl = radians(min(R4["lug_w_deg"])) * 0.5 * (R4["wall_r"] + 61.5)
tw = 61.5 - R4["wall_r"]
e = 0.5 * (R4["wall_r"] + 61.5) - R_S
Lw = R4["beam"][1] - R4["foot_z"][1]
for Ec in (120.0, 80.0):
    th = n_foot * e * Lw / (Ec * wl * tw ** 3 / 12)
    sink = th * (R4["wall_r"] - R_S)
    dfl, _ = boss_plate(fpl(cases["rigid"][1]), Ec, t_deck, 9.0, R4["boss"][1] / 2)
    out("  creep, E %.0f: wall turns %.4f rad -> seat sinks %.3f; deck under the boss %.3f; the down-stop's play grows from %.3f to %.3f mm (est.)" % (
        Ec, th, sink, dfl, gap_rigid, gap_rigid + sink + dfl))
    RES["creep_play_E%d" % Ec] = gap_rigid + sink + dfl

# slip onset in the plane (the drum's place is held by friction and the detent only, until a radial clearance closes)
out("  in-plane: the three stop webs push in one sense only; a translation needs the drum to turn back 'unlock-wise' by s x k / r, k 0.5 to 1")
for nm, (ct, cp) in cases.items():
    fpk = fpl(cp)
    ntot = 3 * fpk + seal(sq_nom) - W_UP
    for st, mu in MU.items():
        pb = degrees(atan(mu[1]))
        beta0 = degrees(asin(0.15 / (Rp - rb)))
        mdet = 3 * fpk * tan(radians(beta0 + pb)) * R_T / 1000
        h = mu[0] * ntot + 3 * fpk * mu[1] + mdet * 0.5 / (R_S / 1000)
        out("  %-6s %-7s seat friction %.1f N + balls %.1f N + detent %.1f N -> the drum starts to slide sideways at about %.0f N at the seat (est.)" % (
            nm, st, mu[0] * ntot, 3 * fpk * mu[1], mdet * 0.5 / (R_S / 1000), h))
        RES["slip_%s_%s" % (nm, st)] = h
dT = 90.0
dal = (ALPHA["PA12"] - ALPHA["AL"]) * dT
for nm, c_lug, c_post in (("nominal", 0.50, 0.60), ("worst print", 0.88, 0.98), ("least print", 0.12, 0.22)):
    for tag, add_l, add_p in (("20 C", 0.0, 0.0), ("110 C", dal * R4["wall_r"], dal * R4["foot_r"][0])):
        cl, cp_ = c_lug + add_l, c_post + add_p
        worst = 0
        for th in range(0, 360, 1):
            # the drum's thick wall and foot ends move inward where u . e_r < 0: contact when s * max(-u.e_r) over a lug's span >= gap
            best = 1e9
            for a, w in zip(A, R4["lug_w_deg"]):
                dmin = min(abs(((th + 180 - p) + 180) % 360 - 180) for p in [a - w / 2 + w * j / 20.0 for j in range(21)])
                cc = cos(radians(dmin))
                if cc > 1e-6:
                    best = min(best, min(cl, cp_) / cc)
            worst = max(worst, best)
        out("  free sideways travel of the drum, %-11s %-6s: lug end to wall %.2f, foot end to post %.2f -> up to %.2f mm in the worst direction" % (nm, tag, cl, cp_, worst))
        RES["travel_%s_%s" % (nm, tag)] = worst

# ============================================================ E. thermal fits 20 -> 110 C
out("\n== E. THERMAL GROWTH 20 -> 110 C (PA12 drum over the 6061 hub: %.5f) ==" % dal)
fits = [("lug end r 58.5 to thick wall r 59.0 (nylon outside)", 0.50, 0.12, +dal * 59.0),
        ("foot inner end r 54.6 to post r 54.0 (nylon outside)", 0.60, 0.22, +dal * 54.6),
        ("plunger boss outer edge r 51.1 to post inner face r 51.6 (nylon INSIDE)", 0.50, 0.15, -dal * 51.1),
        ("slip ring inner edge r 35.9 on the well rim r 36.6: contact band (nylon over Al)", 0.70, 0.35, -(ALPHA["PA12"] * 35.9 - ALPHA["AL"] * 36.6) * dT),
        ("slip ring inner edge to the chimney r 35.25 (ring grows away)", 0.65, 0.30, +ALPHA["PA12"] * 35.9 * dT - ALPHA["PA12"] * 35.25 * dT)]
for nm, c0, cw, d in fits:
    out("  %-78s cold %.2f (worst %.2f)  hot %.2f (worst %.2f)" % (nm, c0, cw, c0 + d, cw + d))
RES["thermal"] = [(nm, c0, cw, c0 + d, cw + d) for nm, c0, cw, d in fits]
ang_ball = dal * R_T
out("  ball at r 48.3 moves %.2f mm radially off the pocket centre when hot: pocket depth seen by the ball %.3f instead of %.2f (est.)" % (
    ang_ball, hp - ang_ball ** 2 / (2 * (Rp - rb)), hp))
out("  axial: lug top to ring beam (3.4 printed against 3.0 machined) opens by %.3f; boss face to track changes by %.3f (negligible)" % (
    3.4 * ALPHA["PA12"] * dT - 3.0 * ALPHA["AL"] * dT, 1.15 * ALPHA["PA12"] * dT))

# ============================================================ F. sections: recomputed rows
out("\n  parameters read: lug widths %s deg, stop web %s deg, ring beam %s" % (R4["lug_w_deg"], R4["web_w_deg"], R4["beam"]))
out("\n== F. STRENGTH ROWS RECOMPUTED (lift 45 N on the feet, shock and 130 C included in the limit 12 MPa) ==")
F1 = 45.0 / 3
WMIN = min(R4["lug_w_deg"])          # narrowest lug (deg); r4_joint_params as of this run
bf = radians(WMIN) * R4["wall_r"]
arm_f = R4["wall_r"] - R_S
rows = []
rows.append(("foot root bending (3.0 x %.1f, arm %.2f)" % (bf, arm_f), 6 * F1 * arm_f / (bf * 9.0), 12))
rows.append(("foot root with R1.0, Kt 1.6 (est.)", 1.6 * 6 * F1 * arm_f / (bf * 9.0), 12))
rows.append(("skirt wall 2.5 above the foot, bending by F x e (e %.2f)" % e, 6 * F1 * e / (wl * tw ** 2), 12))
rows.append(("same, permanent under the rigid preload (%.1f N per foot)" % n_foot, 6 * n_foot * e / (wl * tw ** 2), 3))
band_a = (57.9 - 55.2) * radians(WMIN) * R_S
rows.append(("seat bearing, lift (%.0f mm2 per lug)" % band_a, F1 / band_a, 12))
bl = radians(WMIN) * 54.0
rows.append(("hub lug root, 6061 (3.0 x %.1f, arm %.2f)" % (bl, R_S - 54.0), 6 * F1 * (R_S - 54.0) / (bl * 9.0), 215))
tp, bp = 2.4, radians(WMIN) * 52.8
rows.append(("hub post, 6061 (2.4 x %.1f): tension + bending" % bp, F1 / (tp * bp) + 6 * F1 * (R_S - 52.8) / (bp * tp ** 2), 215))
Ft = 5.0 / (R_S / 1000)
rows.append(("stop web bearing, 5 N m on one web (3.0 x 3.9 = 11.7 mm2)", Ft / 11.7, 12))
tweb = radians(R4["web_w_deg"]) * R_S
rows.append(("stop web as a rib, 5 N m on one web (%.1f x 7.9, arm %.2f)" % (tweb, arm_f), 6 * Ft * arm_f / (7.9 * tweb ** 2), 12))
rows.append(("deck round the boss, rigid preload 8.7 N, long (plate radius 9)", boss_plate(fpl(cases["rigid"][1]), 120.0, t_deck, 9.0, R4["boss"][1] / 2)[1], 3))
dfl50, s50 = boss_plate(17.0, 300.0, t_deck, 9.0, R4["boss"][1] / 2)
rows.append(("deck round the boss, 17 N down-stop load at 50 N push, 130 C", s50, 12))
a_boss_wall = pi / 4 * (R4["boss"][1] ** 2 - 4.0 ** 2)
rows.append(("plunger boss under the thread (dia 5.6 / 4.0 major): 17 N axial", 17.0 / a_boss_wall, 12))
rows.append(("column screw 18-8 M3 (lead Q5): 0.5 N m clamp (K 0.2) + 12.4 N, MPa", (0.5 / (0.2 * 0.003) + 12.4) / 5.03, 450))
rows.append(("column sleeve flange on the pocket floor via RTV (12.2 mm2)", 12.35 / 12.2, 12))
for nm, s, lim in rows:
    out("  %-72s %7.2f MPa  limit %5.0f  factor %6.1f" % (nm, s, lim, lim / s if s else 0))
RES["rows"] = rows
out("  boss wall round the M4 thread: %.2f mm from the thread's major dia (%.2f from the 3.4 hole); boss dia / thread dia %.2f (thread-forming rule of thumb for nylon 2.0 to 2.5, est.)" % (
    (R4["boss"][1] - 4.0) / 2, (R4["boss"][1] - 3.4) / 2, R4["boss"][1] / 4.0))
out("  deck deflection at the boss under the 17 N down-stop load, 130 C: %.3f mm (adds to the 0.0875 play)" % dfl50)
RES["deck50"] = (dfl50, s50)

# drum-top skin at the neck's foot: the definition's formula, with the lead's Q6 (foot R3.5) and the push at the head's top
out("\n== G. DRUM-TOP SKIN AT THE NECK'S FOOT (definition's plate formulas, est.; lead's Q6: foot R3.5, relief from r 33) ==")
b_i, a_o = 28.0 + 3.5, 56.0
bt = [(0.3, 2.947), (0.4, 2.062), (0.5, 1.489), (0.6, 1.067), (0.7, 0.731)]
ba = b_i / a_o
beta = next(k0 + (k1 - k0) * (ba - r0) / (r1 - r0) for (r0, k0), (r1, k1) in zip(bt, bt[1:]) if r0 <= ba <= r1)
kt = [(1.5, 0.220), (2.0, 0.405)]
kk = 0.220 + (0.405 - 0.220) * (a_o / b_i - 1.5) / 0.5
out("  lift 49.4 N: k %.3f -> %.1f MPa at the foot (1.5 skin)" % (kk, kk * 49.4 / 1.5 ** 2))
for zp in (46.0, head_top):
    m = 50.0 * (zp - 26.3)
    out("  side 50 N at z %.1f: moment %.2f N m, beta %.2f -> %.1f MPa (limit 12)" % (zp, m / 1000, beta, beta * m / (a_o * 1.5 ** 2)))
RES["skin"] = beta * 50.0 * (head_top - 26.3) / (a_o * 1.5 ** 2)

# ============================================================ H. column: RTV under the flange
out("\n== H. COLUMN: THE LOWER DRUM HANGS ON CURED RTV ==")
E_rtv = 0.0981 * (56 + 7.66 * 25) / (0.137505 * (254 - 2.54 * 25))
A_fl = pi / 4 * (6.6 ** 2 - 5.3 ** 2)
for t_r in (0.10, 0.40, 0.70):
    S = A_fl / (pi * (6.6 + 5.3) * t_r)
    Ec = E_rtv * (1 + 2 * 0.75 * S * S)
    for nm, Fc in (("static hang (1.55 kg / 4)", 1.55 * g / 4), ("lift with shock 3", 49.4 / 4)):
        out("  RTV %.2f thick (shape factor %.1f, Ec %.1f MPa): %-26s %.1f N per column -> the lower drum drops %.3f mm" % (
            t_r, S, Ec, nm, Fc, t_r * (Fc / A_fl) / Ec))
out("  E of RTV108 from Shore A 25 by Gent's relation: %.2f MPa (est.)" % E_rtv)

open(os.path.join(HERE, "jp_calc.out"), "w").write("\n".join(LOG) + "\n")
json.dump(RES, open(os.path.join(HERE, "jp_calc.json"), "w"), indent=1, default=str)
