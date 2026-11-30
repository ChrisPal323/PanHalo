"""Review of R4_joint.md: independent recomputation of the joint's key numbers (no CAD).

    cd proto/docs/r4/review/R4_joint && python3 rj_calc.py      # writes rj_calc.out

Inputs are the definition's parameter block (joint/r4_joint_params.py) and its stated plunger data (UNCONFIRMED). Every
material value marked (est.) is this reviewer's estimate.
"""
import os
import sys
from math import asin, atan, cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "joint")))
from r4_joint_params import R4  # noqa: E402

LOG = []


def out(s=""):
    print(s)
    LOG.append(s)


A = R4["lug_angles"]
W = R4["lug_w_deg"]
r_tr = R4["track_r"]
z_seat = R4["lug_z"][0]
Z_HEAD_TOP, Z_HEAD_MID = 54.6, 46.0              # params.py head_top_z; the definition's push height
k_pl = (10.2 - 4.0) / 0.8                       # N/mm, from the definition's plunger data (UNCONFIRMED)
W_UP = 2.1                                      # upper lid weight, N (definition)


def f_pl(push):
    return 4.0 + k_pl * push if push > 0 else 0.0


# ---------------------------------------------------------------- C1 tilt threshold (three-seat base, preload upward)
out("C1  sideways push on the head that starts to tilt the drum (seat plane z %.1f)" % z_seat)


def hold_moment(Fp, Fseal, model):
    """Least holding moment about an edge of the seat polygon. model 'point': seats at r 56.55 on the block centres (the
    definition); 'hull': the ends of the seat patches at r 57.9 (the outer edge of the seat band)."""
    pts = []
    for a, w in zip(A, W):
        if model == "point":
            pts.append((56.55, a))
        else:
            pts += [(57.9, a - w / 2), (57.9, a + w / 2)]
    xy = [(r * cos(radians(t)), r * sin(radians(t))) for r, t in pts]
    best = 1e9
    n = len(xy)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            (x1, y1), (x2, y2) = xy[i], xy[j]
            nx, ny = (y2 - y1), -(x2 - x1)
            L = sqrt(nx * nx + ny * ny)
            nx, ny = nx / L, ny / L
            d = nx * x1 + ny * y1
            if any(nx * x + ny * y > d + 1e-6 for x, y in xy):
                continue                      # not a hull edge
            m = sum(Fp * (d - (nx * r_tr * cos(radians(a)) + ny * r_tr * sin(radians(a)))) for a in A) + (Fseal - W_UP) * d
            best = min(best, m)
    return best / 1000.0                       # N m


rows = [("flush, nominal (ball in pocket 0.25)", f_pl(0.25)), ("flush, likely low print (0.05)", f_pl(0.05)),
        ("rigid: half a turn in (0.60)", f_pl(0.60)), ("rigid, likely low print (0.40)", f_pl(0.40))]
for name, Fp in rows:
    s = "    %-38s plungers 3 x %.2f N:" % (name, Fp)
    for model in ("point", "hull"):
        m = hold_moment(Fp, 4.9, model)
        s += "  %s %.3f N m = %.1f N at the head's top (%.1f at z 46)" % (model, m, m / ((Z_HEAD_TOP - z_seat) / 1000), m / ((Z_HEAD_MID - z_seat) / 1000))
    out(s)
need = 20.0 * (Z_HEAD_TOP - z_seat) / 1000
for model in ("point", "hull"):
    m1 = hold_moment(1.0, 4.9, model) - hold_moment(0.0, 4.9, model)
    m0 = hold_moment(0.0, 4.9, model)
    out("    for 20 N at the head's top (%.3f N m), %s model: each plunger %.1f N, three %.1f N" % (need, model, (need - m0) / m1, 3 * (need - m0) / m1))
out("    pressing straight down on the head: moves once the push passes plungers + seal - weight: flush nominal %.1f N, likely low %.1f N, rigid %.1f N"
    % (3 * f_pl(0.25) + 4.9 - W_UP, 3 * f_pl(0.05) + 3.2 - W_UP, 3 * f_pl(0.60) + 4.9 - W_UP))

# ---------------------------------------------------------------- C2 sideways location
out("\nC2  sideways location of the locked drum (nothing radial fits closer than 0.5 mm: lug end to thick wall 0.50, foot to post 0.60)")
for name, Fp in (("flush nominal", f_pl(0.25)), ("rigid", f_pl(0.60))):
    N = 3 * Fp + 4.9 - W_UP
    for st, mu, mub in (("greasy", 0.12, 0.05), ("dry 20 C", 0.30, 0.12), ("dry 100 C", 0.40, 0.15)):
        fr = mu * N
        balls = 3 * Fp * max(0.0, tan(radians(14.83) - atan(mub)))
        out("    %-14s %-9s seat friction %.1f N; balls at the pocket's mouth (after about 0.45 mm of travel) at most %.1f N more" % (name, st, fr, balls))
out("    -> a sideways force of 3 to 11 N at the joint moves the drum until a lug end meets the thick wall (0.12 to 0.88 mm, 0.5 nominal)")
for beta in (30.0, 45.0):
    for st, mu in (("greasy", 0.12), ("dry 20 C", 0.30)):
        P = 3 * f_pl(0.60) + 4.9 - W_UP
        cap = P * tan(radians(beta) - atan(mu))
        tq = P * mu * 0.0566 / cos(radians(beta))
        out("    option: seat faces as a %.0f deg cone, rigid preload %.1f N, %-8s: sideways hold %.1f N (est.), seat friction torque %.2f N m (flat seat %.2f)"
            % (beta, P, st, cap, tq, P * mu * 0.0566))

# ---------------------------------------------------------------- C3 detent push onto the stop
out("\nC3  does the ball push the drum onto its stop? Ball R %.2f in a spherical pocket R %.1f, depth %.2f" % (1.25, R4["dimple"][0], R4["dimple"][1]))
Rp, hp = R4["dimple"][0], R4["dimple"][1]
a_mouth = sqrt(2 * Rp * hp - hp * hp)
for x in (0.05, 0.10, 0.20, 0.30, 0.45):
    c = min(1.0, x * Rp / (Rp - 1.25) / Rp)
    slope = degrees(asin(c))
    Fp = f_pl(0.25)
    out("    ball centre %.2f mm before the pocket centre: slope %.1f deg; push per ball %.2f N frictionless, %.2f N greasy (mu 0.05), %.2f N dry (mu 0.12)"
        % (x, slope, Fp * tan(radians(slope)), Fp * max(0, tan(radians(slope) - atan(0.05))), Fp * max(0, tan(radians(slope) - atan(0.12)))))
out("    pocket mouth radius %.2f mm; the ball stays on the pocket's face while its centre is within %.2f mm" % (a_mouth, a_mouth * (Rp - 1.25) / Rp))
for fl in (20.0, 25.0):
    Fp = f_pl(0.25)
    out("    option: conical pocket, %.0f deg flanks: push per ball %.2f N dry; detent share of the unlock torque %.2f N m dry (now 0.34)"
        % (fl, Fp * tan(radians(fl) - atan(0.12)), 3 * Fp * tan(radians(fl) + atan(0.12)) * r_tr / 1000))

# ---------------------------------------------------------------- C4 torque at the rigid setting against brief 10.28
out("\nC4  twist torque, the definition's formula, rigid setting (ball 0.70 on the track, 0.60 in the pocket), soft sponge 4.9 N")


def torque(push_track, push_pocket, mu, mub, Fseal=4.9):
    Fl = 3 * f_pl(push_track)
    Fu = 3 * f_pl(push_pocket)
    lock = (Fl + Fseal - W_UP) * mu * 0.05655 + Fl * 0.0483 * tan(radians(7.8) + atan(mub)) + Fseal * mu * 0.03625
    unlock = (Fu + Fseal - W_UP) * mu * 0.05655 + Fu * 0.0483 * tan(radians(14.83) + atan(mub)) + Fseal * mu * 0.03625
    return lock, unlock


for name, dt in (("nominal print", 0.0), ("likely high print (+0.20)", 0.20)):
    for st, mu, mub, lim in (("greasy", 0.12, 0.05, 1.0), ("dry 20 C", 0.30, 0.12, 1.0), ("dry 100 C", 0.40, 0.15, 1.3)):
        lo, un = torque(0.70 + dt, 0.60 + dt, mu, mub)
        out("    %-26s %-9s lock %.2f, unlock %.2f N m (brief 10.28 limit %.1f)%s" % (name, st, lo, un, lim, "  OVER" if max(lo, un) > lim else ""))
lo, un = torque(0.35, 0.25, 0.30, 0.12)
out("    check against the definition's table (flush, nominal, dry 20 C: 0.70 / 0.74): %.2f / %.2f" % (lo, un))

# ---------------------------------------------------------------- C5 column screw
out("\nC5  column screw M3 x 8 into the insert, clamping steel sleeve on brass (R4_joint 7.2, guide step D5 'snug, then a quarter turn')")
As = 5.03
for T in (0.4, 0.6):
    for K in (0.2, 0.3):
        out("    %.1f N m, nut factor %.1f: clamp %.0f N" % (T, K, T / (K * 0.003)))
for k in (50.0, 150.0):
    out("    a quarter turn past snug = %.3f mm of stretch; with a joint stiffness of %.0f kN/mm (est., all metal): %.1f kN" % (0.5 / 4, k, 0.125 * k))
out("    M3 stainless A2-70: proof load %.1f kN, breaking load %.1f kN; rotation from snug to 0.8 kN at 50 to 150 kN/mm: %.0f to %.0f deg"
    % (450 * As / 1000, 700 * As / 1000, 0.8 / 150 / 0.5 * 360, 0.8 / 50 / 0.5 * 360))

# ---------------------------------------------------------------- C6 RTV under the sleeve flange
out("\nC6  the cured RTV108 ring under each sleeve flange (0.40 thick nominal, 0.10 to 0.70)")
S = 25.0
E = 0.0981 * (56 + 7.62336 * S) / (0.137505 * (254 - 2.54 * S))
A_f = pi / 4 * (6.6 ** 2 - 5.3 ** 2)
for t in (0.10, 0.40, 0.70):
    sf = A_f / (pi * (6.6 + 5.3) * t)
    Ec = E * (1 + 2 * 0.75 * sf * sf)
    for F, name in ((13.7 / 4, "lid hanging, static"), (12.4, "shock case")):
        out("    layer %.2f, %-20s %.1f N per column: %.2f MPa, compression %.3f mm (Shore A %.0f, E %.2f MPa, shape factor %.2f, est.)"
            % (t, name, F, F / A_f, min(t, t * F / A_f / Ec), S, E, sf))

# ---------------------------------------------------------------- C7 plunger boss
out("\nC7  plunger boss dia %.1f round a self-cut M4 thread in a dia %.1f hole" % (R4["boss"][1], R4["boss_hole"][0]))
out("    wall outside the thread crests (dia 4.0): %.2f mm; boss dia / thread dia %.2f (thread-forming in plastics: 2.0 to 2.5, est.)"
    % ((R4["boss"][1] - 4.0) / 2, R4["boss"][1] / 4.0))
dal = 0.35 / 58.0 / 80.0
for dz, name in ((0.0, "nominal"), (-0.35, "worst print")):
    c0 = 51.6 - (R4["boss"][0] + R4["boss"][1] / 2) + dz
    out("    boss to post inner face (r 51.6), %-11s cold %.2f mm; at 100 C (nylon grows %.2f more than aluminium at r 51) %.2f mm; drum 0.35 off centre: %.2f"
        % (name, c0, 51.1 * dal * 80, c0 - 51.1 * dal * 80, c0 - 51.1 * dal * 80 - 0.35))

# ---------------------------------------------------------------- C8 carrying the lid by its head, glass upright
out("\nC8  the lid carried by its head with the glass upright (to the sink): the lower lid's weight across the joint (est.)")
for zc in (-30.0, -45.0, -60.0):
    m = 13.73 * (z_seat - zc) / 1000
    out("    lower-lid centre of mass at z %.0f (est.): moment on the joint %.2f N m (flush nominal holds %.2f to %.2f; rigid %.2f to %.2f)"
        % (zc, m, hold_moment(f_pl(0.25), 4.9, "point"), hold_moment(f_pl(0.25), 4.9, "hull"), hold_moment(f_pl(0.60), 4.9, "point"), hold_moment(f_pl(0.60), 4.9, "hull")))

with open(os.path.join(HERE, "rj_calc.out"), "w") as f:
    f.write("\n".join(LOG) + "\n")
