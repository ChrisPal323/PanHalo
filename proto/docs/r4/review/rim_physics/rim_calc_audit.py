"""Independent recomputation of the engineering numbers of the r4 rim definition (proto/docs/r4/R4_rim.md):
threads, boss, clamp, countersink, tolerances, thermal, stiffness, drop, S1 sheet. Pure arithmetic; every input is
listed with its source in INPUTS. Geometry measured on solids is in rim_geom_audit.py / .json.

    python3 rim_calc_audit.py        (writes rim_calc_audit.json beside this file)
"""
import json
import os
from math import asin, atan, cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}


def say(k, v, note=""):
    OUT[k] = v
    s = ("%.3f" % v) if isinstance(v, float) else str(v)
    print("  %-78s %s %s" % (k, s, note))


# ------------------------------------------------------------------ inputs (source)
E_AL, E_SS = 68900.0, 193000.0          # MPa; 6061-T6 and 304 (handbook values)
A_AL, A_SS, A_GL = 23.6e-6, 17.3e-6, 9.0e-6   # 1/K; 6061, 304, soda-lime tempered glass (r3 script uses 23.6 and 9.0)
# 6061-T6, tensile at temperature after 10,000 h at that temperature (ASM / Aluminum Association typical table, from
# memory, est.): T C -> (UTS, YS) MPa. Short exposures are stronger; these are the conservative values.
AL_T = {24: (310, 276), 100: (290, 262), 149: (234, 214), 204: (131, 103), 260: (51, 34)}
SHEAR_RATIO = 0.65                      # ultimate shear / UTS for 6061-T6 (207 / 310 = 0.67)
SCREW_UTS = {"A2-70 (ISO 3506)": 700.0, "18-8, 70 ksi as McMaster tables print for 18-8 (R13 snippet)": 483.0}
AS_M3, D3_M3, D2_M3 = 5.03, 2.387, 2.675   # stress area, minor dia (ext.), pitch dia (basic)
DSMIN_6G, ENMAX_6H, P_M3 = 2.874, 2.775, 0.5   # M3 6g major dia min, M3 6H pitch dia max (ISO 965-2), pitch
ENG_NOM, ENG_MIN = 4.62, 4.02           # thread engaged, from the definition (re-derived below)
BOSS_D, BOSS_D_MIN, BOSS_L, TAP_D = 4.8, 4.70, 7.0, 2.5
D_INT_MAJ = (3.00, 3.10)                 # internal thread major dia: 6H minimum 3.000; a tap cuts about 3.05 to 3.10 (est.)
RS, N = 148.15, 12
T_NM = 0.6                               # definition 6.2 (est.)


def interp_T(T, i):
    ks = sorted(AL_T)
    if T <= ks[0]:
        return AL_T[ks[0]][i]
    for a, b in zip(ks, ks[1:]):
        if a <= T <= b:
            return AL_T[a][i] + (AL_T[b][i] - AL_T[a][i]) * (T - a) / (b - a)
    return AL_T[ks[-1]][i]


def main():
    print("1. clamp force from the tightening torque (countersunk head: bearing friction on a 90 deg cone, factor 1/sin 45)")
    rh = (1.7 + 3.0) / 2                         # mean radius of the head's contact on the cone
    F = {}
    for T in (0.4, 0.6, 1.0):
        for mu in (0.10, 0.15, 0.25):
            k = P_M3 / (2 * pi) + mu * D2_M3 / (2 * cos(radians(30))) + mu * rh / sin(radians(45))
            F[(T, mu)] = T * 1000 / k
            say("preload at %.1f N m, friction %.2f, N" % (T, mu), F[(T, mu)])
    F06 = (F[(0.6, 0.25)], F[(0.6, 0.15)], F[(0.6, 0.10)])
    for nm, uts in SCREW_UTS.items():
        say("screw breaking load, %s, N" % nm, AS_M3 * uts)
    # equivalent stress in the screw while tightening at 1.0 N m, mu 0.10
    Fh = F[(1.0, 0.10)]
    Tt = Fh * (P_M3 / (2 * pi) + 0.10 * D2_M3 / (2 * cos(radians(30))))
    ds = (D2_M3 + D3_M3) / 2
    s_ax, tau = Fh / AS_M3, 16 * Tt / (pi * ds ** 3)
    say("screw at 1.0 N m, mu 0.10: axial / torsion / von Mises, MPa", "%.0f / %.0f / %.0f" % (s_ax, tau, sqrt(s_ax ** 2 + 3 * tau ** 2)))

    print("\n2. thread stripping of the 6061 boss (internal thread shear area, FED-STD-H28 / Machinery's Handbook form)")
    def An(L):
        n = 1 / P_M3
        return pi * n * L * DSMIN_6G * (1 / (2 * n) + 0.57735 * (DSMIN_6G - ENMAX_6H))
    for L in (ENG_NOM, ENG_MIN):
        say("shear area at %.2f mm engaged, mm2 (definition used pi*3*L*0.875 = %.1f)" % (L, pi * 3 * L * 0.875), An(L))
    for T in (24, 100, 149, 204, 245):
        tau_u = SHEAR_RATIO * interp_T(T, 0)
        say("strip load at %.2f mm, aluminium at %d C (shear %.0f MPa), N" % (ENG_MIN, T, tau_u), An(ENG_MIN) * tau_u)
    say("strip / screw break (A2-70) at 24 C", An(ENG_MIN) * SHEAR_RATIO * 310 / (AS_M3 * 700))
    say("strip / screw break (70 ksi 18-8) at 24 C", An(ENG_MIN) * SHEAR_RATIO * 310 / (AS_M3 * 483))
    k_strip = P_M3 / (2 * pi) + 0.10 * D2_M3 / (2 * cos(radians(30))) + 0.10 * rh / sin(radians(45))
    say("torque that would strip the boss at mu 0.10 (a 2.0 key / socket gives at about 1.5 to 2 N m, est.), N m", An(ENG_MIN) * 207 * k_strip / 1000)

    print("\n3. thermal change of the clamp (folded path: walls up 8.6, boss down 4.3; net = screw length 4.35)")
    L_net = 4.35
    k_s = E_SS * 4.47 / (L_net + 0.5 * 3 + 0.5 * 3)        # screw incl. head and engaged-thread compliance (VDI 2230 style, est.)
    k_walls = E_AL * 42.0 / 8.63                             # walls 2 x 1.2 x 12 + stop web 2.5 x 5.3 (est.)
    k_boss = E_AL * 11.5 / 4.28
    k_floor = 200000.0                                       # pad/web under the head, plate in bending and shear (est.)
    k_m = 1 / (1 / k_walls + 1 / k_boss + 1 / k_floor)
    k_j = k_s * k_m / (k_s + k_m)
    say("stiffness screw / members / in series, kN per mm", "%.0f / %.0f / %.0f" % (k_s / 1000, k_m / 1000, k_j / 1000))
    for dT in (90, 150, 180, 225):
        say("clamp gain at dT %d K (aluminium grows more), N" % dT, (A_AL - A_SS) * dT * L_net * k_j)

    print("\n4. the boss: tension, hoop, root, bending")
    A_thr = pi / 4 * (BOSS_D_MIN ** 2 - D_INT_MAJ[1] ** 2)
    A_root = pi / 4 * (BOSS_D_MIN ** 2 - TAP_D ** 2)
    say("boss net area beside the thread (dia 4.70 min / thread major 3.10) / at the root (tap drill), mm2", "%.2f / %.2f" % (A_thr, A_root))
    hot = {T: F06[2] + (A_AL - A_SS) * (T - 20) * L_net * k_j for T in (115, 200, 245)}
    for nm, Fx in (("0.6 N m, mu 0.15, cold", F06[1]), ("0.6 N m, mu 0.10, cold", F06[2]), ("1.0 N m, mu 0.10, cold", F[(1.0, 0.10)]),
                   ("0.6 N m mu 0.10, induction 115 C", hot[115]), ("0.6 N m mu 0.10, gas 200 C", hot[200]), ("0.6 N m mu 0.10, gas 245 C", hot[245])):
        say("boss tension beside the thread, %s (F %.0f N), MPa" % (nm, Fx), Fx / A_thr)
    say("yield of 6061-T6 at 24 / 115 / 200 / 245 C (10,000 h values), MPa", "%.0f / %.0f / %.0f / %.0f" % tuple(interp_T(t, 1) for t in (24, 115, 200, 245)))
    Kt_r02, Kt_r05 = 2.3, 1.75           # shoulder fillet in tension, r/d 0.04 and 0.10 (Peterson, read by eye, est.)
    say("peak at the root R0.2 (Kt %.2f) / R0.5 (Kt %.2f), 1.0 N m mu 0.10 cold, MPa" % (Kt_r02, Kt_r05), "%.0f / %.0f" % (Kt_r02 * F[(1.0, 0.10)] / A_root, Kt_r05 * F[(1.0, 0.10)] / A_root))
    p = F06[2] * tan(radians(30)) / (pi * D2_M3 * ENG_MIN)
    ro, ri = BOSS_D_MIN / 2, D_INT_MAJ[1] / 2
    hoop = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
    say("hoop stress at the bore of the boss (0.6 N m, mu 0.10; definition 35 MPa at 1,000 N), MPa", hoop)
    sx = F06[2] / A_thr
    say("von Mises in the boss wall, axial + hoop (+ radial -p), same case, MPa", sqrt(0.5 * ((sx - hoop) ** 2 + (hoop + p) ** 2 + (sx + p) ** 2)))
    I_thr = pi * (BOSS_D ** 4 - 3.0 ** 4) / 64
    I_root = pi * (BOSS_D ** 4 - TAP_D ** 4) / 64
    Z_root = I_root / (BOSS_D / 2)
    Zp_root = (BOSS_D ** 3 - TAP_D ** 3) / 6
    arm = 7.0 - (0.4 + ENG_NOM / 2)
    say("boss bending: Z / Zp at the root, mm3; arm to the thread centroid, mm", "%.2f / %.2f / %.2f" % (Z_root, Zp_root, arm))
    say("side force on the thread for first yield / full plastic at the root (276 MPa), N", "%.0f / %.0f" % (276 * Z_root / arm, 276 * Zp_root / arm))
    k_lat = 3 * E_AL * I_thr / arm ** 3
    say("boss side stiffness at the thread centroid, N per mm", k_lat)

    print("\n5. head in the countersink: flush, with angle tolerance, position mismatch and tilt")
    def head_depth(Dc, ac, Re, land, ah, r_in=1.7):
        """Depth of the head's top below the face (+ = under flush). Countersink dia Dc at the face, included angle ac;
        head: real edge radius Re, cylindrical land height, included angle ah. Contact on the first point that touches."""
        tc, th = 1 / tan(radians(ac / 2)), 1 / tan(radians(ah / 2))
        Rc = Dc / 2
        return min((Rc - r) * tc - land - (Re - r) * th for r in (r_in, Re))
    heads = {"McMaster 92125A128, 6.0 x 1.7 (edge 3.0, land 0.2)": (3.0, 0.2), "ISO 10642 theoretical max 6.72 x 1.86 (sharp)": (3.36, 0.0),
             "ISO 10642 smallest real head 5.54 (est. land 0.1)": (2.77, 0.1)}
    rows = []
    for Dc in (6.8, 6.9, 7.0, 7.1):
        for nm, (Re, land) in heads.items():
            nom = head_depth(Dc, 90, Re, land, 90)
            worst = min(head_depth(Dc, ac, Re, land, ah) for ac in (89, 91) for ah in (88, 90))
            rows.append((Dc, nm, nom, worst))
            say("csk dia %.1f, %s: nominal / worst angle (csk 90+-1, head 88..90)" % (Dc, nm[:24]), "%.3f / %.3f" % (nom, worst))
    OUT["head_rows"] = rows
    for d in (0.05, 0.10):
        say("head raised by a centre offset of %.2f between countersink and boss thread (45 deg flank), mm" % d, d)
    # radial wedge force when the circles of countersinks and bosses differ (systematic): ring hoop takes it up
    A_top, A_seat = 26.0, 90.0
    k_top = 2 * pi * E_AL * A_top / (N * RS)          # radial stiffness of the top ring per screw for 12 equal radial loads
    k_seat = 2 * pi * E_AL * A_seat / (N * RS)
    k_pair = 1 / (1 / k_top + 1 / k_seat)
    say("ring pair radial stiffness per screw (hoop), N per mm", k_pair)
    for d in (0.05, 0.10):
        P_need = d * k_pair
        P_max = 0.74 * F06[2]
        P = min(P_need, P_max)
        say("circle mismatch %.2f on the radius: side force on each boss, N (wedge can give %.0f)" % (d, P_max), P)
        say("  boss root bending stress from it (no Kt / Kt 2.3 at R0.2), MPa", "%.0f / %.0f" % (P * arm / Z_root, 2.3 * P * arm / Z_root))

    print("\n6. tolerance stacks")
    say("boss end to pad, least / most (wall 8.48+-0.05, boss 7.00 0/-0.10, pad 1.25 0/-0.10)", "%.2f / %.2f" % (8.43 - 7.0 - 1.25, 8.53 - 6.9 - 1.15))
    elastic = 1000 * (4.28 / (E_AL * 11.5) + 8.63 / (E_AL * 42.0)) + 0.003
    say("  less elastic closing at 1 kN (boss stretch, wall squeeze, pad lift), mm", elastic)
    say("  anodise 8-15 um on the four faces: net change of the gap, mm", 0.0, "(two faces raise the ring, two close the gap)")
    # boss to the walls
    for nm, chan, circ, place, csk in (("drawing as defined (channel faces not located: wall 1.2 general +-0.10)", 0.15, 0.05, 0.05, 0.10),
                                      ("definition's own stack (walls +-0.05)", 0.05, 0.05, 0.05, 0.0),
                                      ("proposed: channel faces dia +-0.05, circles +-0.05, csk on hole 0.05", 0.025, 0.025, 0.025, 0.05)):
        say("boss to wall, least: %s, mm" % nm, 0.25 - chan - circ - place - csk)
    # drill floor under the seen face
    tip = 1.25 / tan(radians(59))
    say("drill point length (118 deg, dia 2.5), mm", tip)
    say("metal over the drill point: nominal / short boss 6.90 and plate 1.95, mm", "%.2f / %.2f" % (2.0 + 7.0 - 7.3 - tip, 1.95 + 6.90 - 7.3 - tip))
    # screw tip and engagement
    z_wb, z_roof = -71.0, -61.32
    for nm, under, Ls, wall, boss in (("least engagement", 0.04, 8 - 0.29, +0.05, 6.90), ("nominal", 0.20, 8.0, 0.0, 7.0)):
        tip_z = z_wb + under + Ls
        zb = z_roof + wall - boss
        say("thread engaged, %s, mm" % nm, (tip_z - 0.5) - (zb + 0.4))
    tip_hi = z_wb + 0.55 + 8.29
    say("screw tip to end of full thread, least (small head 0.55 under, long screw, long boss, low ring), mm", (z_roof - 0.05 - 7.0 + 6.5) - tip_hi)

    print("\n7. flatness and stiffness between screws")
    span = 2 * pi * RS / N
    I_top = 13 * 2 ** 3 / 12
    say("top ring span between screws, mm", span)
    say("top ring sag under the tube's 0.2 N/mm, built-in ends, mm", 0.2 * span ** 4 / (384 * E_AL * I_top))
    for n in (2, 3):
        a = 0.25
        say("free-state warp 0.5 (amplitude 0.25, %d lobes) pulled down at 12 screws: gap left between screws (chord rule), mm" % n,
            (n ** 2 * a) * (2 * pi / N) ** 2 / 8)

    print("\n8. thermal: glass against the top ring's bore (r3 numbers; r4 changes no size)")
    for nm, tr, tg in (("cold", 20, 20), ("induction", 110, 95), ("gas medium", 200, 150), ("gas upper bound", 245, 150)):
        say("smallest glass 280.0 minus bore 278.2, %s, mm (dia)" % nm, 280.0 * (1 + A_GL * (tg - 20)) - 278.2 * (1 + A_AL * (tr - 20)))
    say("ring-to-ring temperature lag: diffusion time over the 8.5 mm walls, s", (8.48e-3) ** 2 / 6.9e-5)
    say("ring-to-ring temperature difference that would close the 0.25 boss gap, K", 0.25 / (A_AL * RS))

    print("\n9. separating loads against the clamp (per screw)")
    say("tube pushing up on the ring (0.2 N/mm upper bound, r3), N", 0.2 * span)
    say("top ring's own weight x 900 g in a flat drop (66 g), N", 0.066 * 9.81 * 900 / N)
    say("preload per screw at 0.6 N m (mu 0.25 / 0.15 / 0.10), N", "%.0f / %.0f / %.0f" % F06)
    say("friction in the joint, 12 screws, mu 0.3, preload at mu 0.15, N", 0.3 * N * F06[1])

    print("\n10. drop of the whole lid on its rim (est.)")
    m, h = 1.41, 0.9
    say("energy of a 0.9 m fall, 1.41 kg, J", m * 9.81 * h)
    say("energy of the rim metal alone (0.35 kg; glass and hub follow on the soft tube), J", 0.35 * 9.81 * h)
    # crush of an aluminium edge on tile: F = 830 MPa x 69.7 d^1.5 (edge on plane, ring R 152 at 45 deg, est.)
    for E_J in (3.1, 12.4):
        d = (E_J * 1000 / 23160) ** 0.4
        say("dent depth / peak force for %.1f J, mm / kN" % E_J, "%.2f / %.1f" % (d, 57.9 * d ** 1.5))
    say("joint's in-plane capacity: friction + 12 bosses at first yield (no Kt), kN", (0.3 * N * F06[1] + N * 276 * Z_root / arm) / 1000)

    print("\n11. pan silicone S1: rings per bought sheet")
    for w, hgt in ((500, 500), (914, 914)):
        say("S1 rings of dia 326 from a %d x %d sheet" % (w, hgt), (w // 326) * (hgt // 326))
    json.dump(OUT, open(os.path.join(HERE, "rim_calc_audit.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
