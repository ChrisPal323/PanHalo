"""Lens review of the r4 cartridge (strength, physics, tolerances): the reviewer's own recomputation.

Written from first principles, not copied from the definition's cart_calc.py. Every input is named with its source;
(est.) = estimate; UNCONFIRMED = nobody has measured it. Run:  python3 proto/docs/r4/review/cart_physics/cp_calc.py
Writes cp_calc.json next to this file. Sections: A pressure, B flow areas, C lip seal, D thermal growth, E strength,
F what holds the cartridge, G carbon life, H temperatures.
"""
import json
import os
from math import pi, sqrt, acos, asin, sin, cos, degrees

HERE = os.path.dirname(os.path.abspath(__file__))
N = {}
MU, RHO = 2.15e-5, 0.95          # air at about 95 C (Sutherland; the definition's values)
Q = {"Low": 4.0e-3, "Medium": 5.1e-3, "High": 7.2e-3}   # m3/s (brief, R5)


def pr(*a):
    print(*a)


# ============================================================ A. pressure loss of pack + carbon
pr("A. PRESSURE LOSS, clean, air at 95 C")
KT = 1.012                                        # 72 -> 95 C viscosity factor (R12 6.3)


def pack(F, q, face_ratio=1.0):                   # R5/R12 pack model: 3.4 Pa channel (~flow^1.5) + 1.247 x flat figure (~flow)
    x = q / Q["Medium"] * face_ratio
    return KT * (1.247 * F * x + 3.4 * x ** 1.5)


fr = (66.5 / 64.5) ** 2                           # open faces inside a 2.5 potting ring: dia 138 -> 134
# spokes lying on the clean face's fold tips (r 45 to 66.6, 2.0 to 5.0 wide) cover outlet channels: about 3 x 2.8 cm2
spoke_cover = 3 * ((50 - 45) * 2.0 + (64.5 - 50) * 3.5 + (66.6 - 64.5) * 5.0) / 100      # cm2 of the 130.7 face
fr_sp = fr * 130.7 / (130.7 - 0.5 * spoke_cover)  # half of the covered channel outlet taken as lost (est.)
N["spoke_cover_cm2"] = spoke_cover


def wieghardt(q, face_cm2, d=0.25e-3, mesh=40):   # woven screen: K = 6.5 (1-a)/a^2 Re^-1/3 (Wieghardt; valid Re about 60 to 1000)
    pitch = 25.4e-3 / mesh
    a = ((pitch - d) / pitch) ** 2
    v = q / (face_cm2 * 1e-4)
    re = RHO * v * d / (MU * a)
    K = 6.5 * (1 - a) / a ** 2 * re ** (-1 / 3.0)
    return K * 0.5 * RHO * v ** 2, a, re


def davies(q, face_cm2, depth_mm, alpha, d_um):   # fibrous bed, Davies: dp = mu U L 64 a^1.5 (1 + 56 a^3) / d^2, x (1 + Re_f/4) inertia (est.)
    U = q / (face_cm2 * 1e-4)
    d = d_um * 1e-6
    re = RHO * U * d / MU
    return MU * U * depth_mm * 1e-3 * 64 * alpha ** 1.5 * (1 + 56 * alpha ** 3) / d ** 2 * (1 + re / 4.0)


def honey(q, face, h):                            # R5: 15 Pa at Medium for 66 x 20 on 34.21 cm2; straight laminar cells: ~ U x depth
    return 15.0 * (q / Q["Medium"]) * (34.21 / face) * (h / 20.0)


# the carbon pad (GreenR3, R12): 104 g per 16 x 48 in sheet, 1/8 in thick
sheet_m2 = (16 * 0.0254) * (48 * 0.0254)
gsm = 104 / sheet_m2
N["pad_gsm"] = gsm
pr("  carbon pad: 104 g / %.4f m2 = %.0f g/m2 (R12 table says 300 to 350: an arithmetic slip)" % (sheet_m2, gsm))
# solidity of 5 discs (16.0 mm) squeezed to 15.5: polyester 1.38 g/cm3, carbon particles about 0.8 g/cm3 envelope (est.)
alphas = []
for cf in (0.4, 0.6):
    vol = 5 * gsm * ((1 - cf) / 1.38 + cf / 0.8) / 1e6        # m3 solid per m2
    alphas.append(vol / 15.5e-3)
N["pad_solidity"] = alphas
pr("  pad stack solidity %.3f to %.3f (carbon 40 to 60 %% of its mass, est.)" % tuple(alphas))
face_c = pi * 3.225 ** 2                         # cup bore dia 64.5: 32.67 cm2
# calibration of the Davies law on a known product: a 1 in polyester furnace pad (about 120 g/m2, 30 um fibres, est.)
cal = 1.8e-5 * 1.52 * 0.0254 * 64 * (120 / 1.38 / 25400) ** 1.5 / (30e-6) ** 2 * (1 + 1.2 * 1.52 * 30e-6 / 1.8e-5 / 4)
pr("  Davies check on a 1 in polyester furnace pad at 1.52 m/s (300 ft/min): %.0f Pa (such pads are sold at about 20 to 30 Pa there, recalled)" % cal)
N["davies_check_Pa"] = cal
for a_, d_ in ((0.03, 100), (0.065, 100), (0.065, 50)):
    pr("  pad stack 15.5 mm at Medium, solidity %.3f, fibres %d um: %.0f Pa" % (a_, d_, davies(Q["Medium"], face_c, 15.5, a_, d_)))
grid_open = 27.26                                # floor grid open (B below)
rows = {}
for lab, q in Q.items():
    mesh1, a_m, re_m = wieghardt(q, face_c)
    mesh1_g = wieghardt(q, grid_open)[0]          # the disc lying on the floor grid sees the grid's open area (upper bound)
    pads_lo = davies(q, face_c, 15.5, 0.03, 100)          # most open plausible: solidity 3 %, coarse 100 um fibres
    pads_mid = davies(q, face_c, 15.5, 0.065, 100)        # solidity from the pad's mass, coarse fibres
    pads_hi = davies(q, face_c, 15.5, 0.065, 50)          # solidity from the pad's mass, 50 um fibres
    rows[lab] = dict(
        pack_filtrete=pack(15, q, fr_sp), pack_filtrete_hi=pack(20, q, fr_sp), pack_pleatex=pack(11, q, fr_sp),
        mesh_one=mesh1, mesh_one_on_grid=mesh1_g, mesh_two=mesh1 + mesh1_g,
        pads=(pads_lo, pads_mid, pads_hi), honey_64x15p5=honey(q, face_c, 15.5),
        def_closing_two=12.0 * q / Q["Medium"], def_pads=(4.0 * q / Q["Medium"], 8.0 * q / Q["Medium"], 15.0 * q / Q["Medium"]),
        r3_clean=pack(46, q) + honey(q, 34.21, 20.0),
        r3_due=KT * (1.247 * 92 * q / Q["Medium"] + 3.4 * (q / Q["Medium"]) ** 1.5) + honey(q, 34.21, 20.0))
    r = rows[lab]
    r["first_build"] = tuple(r["pack_filtrete"] + r["mesh_two"] + p for p in r["pads"])
    r["product"] = r["pack_pleatex"] + r["mesh_two"] + r["honey_64x15p5"]
    r["first_build_honey"] = r["pack_filtrete"] + r["mesh_two"] + r["honey_64x15p5"]
    pr("  %-6s mesh 40 (open %.2f, Re %.0f): %.1f Pa a disc, %.1f on the grid; definition takes %.1f for both" % (
        lab, a_m, re_m, mesh1, mesh1_g, r["def_closing_two"]))
    pr("         pad stack 5 x 3.2 -> 15.5 mm (Davies): %.0f / %.0f / %.0f Pa (solidity 3 %% / 6.5 %% / 6.5 %%, fibres 100 / 100 / 50 um); definition %.0f (%.0f to %.0f)" % (
        r["pads"][0], r["pads"][1], r["pads"][2], r["def_pads"][1], r["def_pads"][0], r["def_pads"][2]))
    pr("         pack Filtrete %.1f (20 Pa media: %.1f), Pleatex %.1f; honeycomb %.1f" % (
        r["pack_filtrete"], r["pack_filtrete_hi"], r["pack_pleatex"], r["honey_64x15p5"]))
    pr("         TOTAL first build (pads): %.0f / %.0f / %.0f Pa; first build with honeycomb %.0f; product %.0f;  r3 basis clean %.0f, filter due %.0f" % (
        r["first_build"][0], r["first_build"][1], r["first_build"][2], r["first_build_honey"], r["product"], r["r3_clean"], r["r3_due"]))
N["pressure"] = rows

# ============================================================ B. flow areas (analytic; the plenum is measured in cp_geom.py)
pr("\nB. FLOW AREAS")
bore = 32.25
face = pi * bore ** 2
hub = pi * 4.0 ** 2
rings = pi * (11.2 ** 2 - 10.0 ** 2) + pi * (22.2 ** 2 - 21.0 ** 2)
bars = (bore - 4.0 - 2.4) * (3 * 2.0 + 3 * 1.2)
fl_open = (face - hub - rings - bars) / 100
N["floor_open_cm2"] = fl_open
tg_face = pi * 32.0 ** 2
tg = pi * 32.0 ** 2 - pi * 30.4 ** 2 + pi * (16.2 ** 2 - 15.0 ** 2) + pi * 4.0 ** 2 + (30.4 - 4.0 - 1.2) * 3 * 1.5
tg_open = (face - tg - (face - tg_face)) / 100   # the top grid's outside dia 64 sits in the 64.5 bore: the 0.25 ring outside it is open too
N["top_grid_open_cm2"] = (face - tg) / 100
pack_open = pi * 64.5 ** 2 / 100
N["pack_open_face_cm2"] = pack_open
N["carbon_face_cm2"] = face / 100
pr("  carbon face (bore dia 64.5) %.2f cm2 (r3 33.65: %+.1f %%); floor grid open %.2f; top grid open %.2f (incl. the 0.25 ring round it)" % (
    face / 100, (face / 100 / 33.65 - 1) * 100, fl_open, N["top_grid_open_cm2"]))
pr("  pack open face inside the potting %.1f cm2 (r3 like for like %.1f: %+.1f %%); spokes cover %.1f cm2 of fold tips on the clean face" % (
    pack_open, pi * 66.5 ** 2 / 100, (pack_open / (pi * 66.5 ** 2 / 100) - 1) * 100, spoke_cover))

# ============================================================ C. the lip G11
pr("\nC. LIP G11: 0.8 silicone, inner r 68.4 on the groove bottom, hinge at the lower rib (r 69.0), tip r 71.8; bore r 70.85")
t = 0.8
NU = 0.5
ALPHA_SI, ALPHA_PA, ALPHA_AL = 300e-6, 110e-6, 23.6e-6     # silicone rubber about 300 ppm/K (handbook typical, recalled, est.)
DT = 84.0


def shore_E(S):                                    # Gent's relation, Shore A -> Young's modulus (MPa)
    return 0.0981 * (56 + 7.62336 * S) / (0.137505 * (254 - 2.54 * S))


def lip_cases():
    return [
        ("cold nominal", 69.0, 71.8, 70.85),
        ("cold, print small 0.21, cut small 0.3", 68.79, 71.5, 70.85),
        ("cold, as above + ring 0.4 oval (narrow side)", 68.39, 71.1, 70.85),
        ("cold nominal, ring off centre 0.5 (cup gap), narrow side", 68.5, 71.3, 70.85),
        ("cold worst: small, oval 0.2, off centre 0.5", 68.09, 70.8, 70.85),
        ("cold, print large + cut large", 69.21, 72.1, 70.85),
        ("hot 104 C nominal, lip grows as nylon (definition)", 69.0 * (1 + ALPHA_PA * DT), 71.8 * (1 + ALPHA_PA * DT), 70.85 * (1 + ALPHA_AL * DT)),
        ("hot 104 C nominal, lip grows as silicone", 69.0 * (1 + ALPHA_PA * DT), 71.8 * (1 + ALPHA_SI * DT), 70.85 * (1 + ALPHA_AL * DT)),
        ("hot, silicone, print large, cut large, PA12 150 ppm/K", 69.21 * (1 + 150e-6 * DT), 72.1 * (1 + ALPHA_SI * DT), 70.85 * (1 + ALPHA_AL * DT))]


def euler_q(E, L):
    """Normal line load of a lip that is held at its root and pushed at its tip by the bore: once it has folded it acts as a
    buckled column, so its push stays near the Euler load (clamped-free, pi^2 D / 4 L^2), about the same at any interference."""
    D = E * t ** 3 / (12 * (1 - NU ** 2))
    return pi ** 2 * D / (4 * L ** 2)


def def_q(E, L, span):
    """The definition's model (cart_calc.py A), for comparison: straight strip hinged at the rib, even curvature."""
    th = acos(max(-1.0, min(1.0, span / L)))
    Rb = L / th
    M = E * t ** 3 / 12.0 / Rb
    q = M / (L * sin(th)) if th > 0.2 else M / L
    return max(q, M / L), degrees(th)


lip = {}
for lab, rb, rt, R in lip_cases():
    L, span = rt - rb, R - rb
    row = dict(free_len=L, interference=rt - R)
    if rt <= R:
        row["touches"] = False
        lip[lab] = row
        pr("  %-56s interference %5.2f: DOES NOT TOUCH THE BORE" % (lab, rt - R))
        continue
    qd, fold = def_q(5.0, L, span)
    Fd = qd * 2 * pi * R
    Fe = {S: euler_q(shore_E(S), L) * 2 * pi * R for S in (50, 60, 70)}
    tip = (rt - R) / rt
    eps_cr = 0.425 * pi ** 2 / (12 * (1 - NU ** 2)) * (t / L) ** 2      # plate strip, one edge held, one edge free (est.)
    row.update(fold_def=fold, Fn_def=Fd, Fn_euler=Fe, hoop_tip=tip, hoop_crit=eps_cr)
    lip[lab] = row
    pr("  %-56s interf %5.2f free %.2f fold %3.0f deg | Fn definition model (70A) %4.1f N | buckled-lip model 50A/60A/70A %4.1f / %4.1f / %4.1f N | hoop at tip %.1f %% (wrinkles near %.1f %%)" % (
        lab, rt - R, L, fold, Fd, Fe[50], Fe[60], Fe[70], 100 * tip, 100 * eps_cr))
N["lip"] = lip
for k_ in (0.425, 1.28):
    pr("  wrinkling of the hot lip (free 3.97): plate-strip coefficient %.3f (root %s) -> %.1f %% hoop strain" % (
        k_, "hinged" if k_ < 1 else "clamped", 100 * k_ * pi ** 2 / (12 * (1 - NU ** 2)) * (t / 3.97) ** 2))
pr("  trimming the lip by 0.5 / 1.0 mm (the definition's remedy for a hard pull): buckled-lip push x %.2f / x %.2f; definition's own model x %.2f / x %.2f" % (
    (2.8 / 2.3) ** 2, (2.8 / 1.8) ** 2, def_q(5.0, 2.3, 1.85)[0] / def_q(5.0, 2.8, 1.85)[0], 1.0))
for tt in (0.8, 0.5):
    D = shore_E(60) * tt ** 3 / (12 * (1 - NU ** 2))
    pr("  sheet %.1f mm 60A: buckled-lip push %.1f N all round" % (tt, pi ** 2 * D / (4 * 2.8 ** 2) * 2 * pi * 70.85))
# the inner edge hot: natural inner r of the washer against the groove bottom, and the push that seats it again
ri_hot = 68.4 * (1 + ALPHA_SI * DT)
gb_hot = 68.4 * (1 + ALPHA_PA * DT)
rib_lo_hot, rib_up_hot = 69.0 * (1 + ALPHA_PA * DT), 69.2 * (1 + ALPHA_PA * DT)
E60 = shore_E(60)
q_need = (ri_hot - gb_hot) / ri_hot * E60 * (t * 3.4) / ri_hot
N["inner_edge_hot"] = dict(natural_r=ri_hot, groove_bottom=gb_hot, lower_rib=rib_lo_hot, upper_rib=rib_up_hot, q_needed=q_need)
pr("  hot: washer's natural inner r %.2f, groove bottom %.2f, rib edges %.2f / %.2f; hoop push to reseat it %.4f N/mm (the lip pushes about %.3f N/mm)" % (
    ri_hot, gb_hot, rib_lo_hot, rib_up_hot, q_need, euler_q(shore_E(60), 3.97)))

# ============================================================ D. thermal growth, radial gaps, 20 -> 104 C
pr("\nD. THERMAL GROWTH (gap = aluminium bore - nylon; print tolerance from R1 6.1: +-0.3 to 100 mm, +-0.3 % above, on the diameter)")
th = {}
for lab, rn, ra, tol in (("upper rib r 69.2 / skirt bore r 70.85", 69.2, 70.85, 0.21), ("lower rib r 69.0 (the lip's hinge)", 69.0, 70.85, 0.21),
                         ("flange r 72.5 / basket bore r 73.65", 72.5, 73.65, 0.22), ("tab corner r 69.85 / ledge lip r 71.0", 69.85, 71.0, 0.21),
                         ("cup r 33.25 / chimney r 33.75", 33.25, 33.75, 0.15), ("baseline ring r 70.4 / skirt bore", 70.4, 70.85, 0.21)):
    row = {}
    for a in (80e-6, 110e-6, 150e-6):
        g = (a - ALPHA_AL) * DT * rn
        row["%d" % round(a * 1e6)] = dict(hot=ra - rn - g, worst=ra - rn - tol - g)
    th[lab] = dict(cold=ra - rn, tol=tol, **row)
    pr("  %-40s cold %.2f  hot at 80/110/150 ppm/K: %.2f / %.2f / %.2f   worst (print large) %.2f / %.2f / %.2f" % (
        lab, ra - rn, row["80"]["hot"], row["110"]["hot"], row["150"]["hot"], row["80"]["worst"], row["110"]["worst"], row["150"]["worst"]))
N["thermal"] = th
ax = (110e-6 - ALPHA_AL) * DT * 9.6
pr("  axial: the 9.6 ring (flange underside to ring top) grows %.2f more than the cap: up stop 0.40 -> %.2f hot; with print -0.3: %.2f" % (ax, 0.40 - ax, 0.10 - ax))
N["axial_upstop_hot"] = (0.40 - ax, 0.10 - ax)

# ============================================================ E. strength of the printed frame
pr("\nE. STRENGTH (MJF PA12: 48 MPa and 1,700 MPa at 20 C, HP data sheet recalled; at 110 C about half the strength, 24 MPa,")
pr("   and about 400 MPa (est.). Brief 10.15: 3 MPa long-term, 12 MPa in a shock with factor 3, nylon at 110 C)")


def under_z(r):
    return -21.0 if r >= 45.0 else -21.0 + (45.0 - r) / (45.0 - 33.25) * 2.25


def top_z(r):
    pts = [(33.25, -14.75), (35.25, -14.75), (38.0, -15.5), (42.0, -15.7), (66.6, -19.08)]
    for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
        if r0 <= r <= r1:
            return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
    return -19.08


def width(r):
    return 2.0 if r <= 50.0 else 2.0 + 3.0 * (r - 50.0) / 14.5


n = 400
xs = [64.5 - (i + 0.5) * 31.25 / n for i in range(n)]   # radius along the spoke, web end to cup
I = [width(r) * (top_z(r) - under_z(r)) ** 3 / 12 for r in xs]
W = [width(r) * (top_z(r) - under_z(r)) ** 2 / 6 for r in xs]
dx = 31.25 / n
x = [(i + 0.5) * dx for i in range(n)]
x0 = sum(xi / Ii for xi, Ii in zip(x, I)) / sum(1 / Ii for Ii in I)       # zero-moment point of a fixed-guided beam
comp = sum((x0 - xi) ** 2 / Ii for xi, Ii in zip(x, I)) * dx              # deflection = P/E x comp
smax_per_N = max(abs(x0 - xi) / Wi for xi, Wi in zip(x, W))               # MPa per N of end load
imax = max(range(n), key=lambda i: abs(x0 - x[i]) / W[i])
N["spoke"] = dict(x0=x0, comp=comp, s_per_N=smax_per_N, at_r=xs[imax])
pr("  spoke (fixed at the web r 64.5, guided at the cup r 33.25): highest stress at r %.1f, %.2f MPa per N on one spoke" % (xs[imax], smax_per_N))
st = {}
for lab, F, E, lim in (("weight of cup + carbon, 40 g honeycomb case, x3 shock, 110 C", 0.040 * 9.81 * 3, 400, 12),
                       ("weight of cup + carbon, 40 g, long-term, 110 C", 0.040 * 9.81, 400, 3),
                       ("standing on its cup while potting: 10 N hand push, 20 C", 10.0, 1700, 48 / 3),
                       ("the same, 20 N", 20.0, 1700, 48 / 3)):
    P1 = F / 3
    s = P1 * smax_per_N
    d = P1 / E * comp
    st[lab] = dict(stress=s, defl=d, limit=lim)
    pr("  %-62s %.2f MPa (limit %.0f), cup moves %.3f mm" % (lab, s, lim, d))
# drop of the cartridge alone onto its cup: energy the three spokes take before 48 MPa (20 C)
Pb = 48.0 / smax_per_N
k1 = 1700 / comp
Ucap = 3 * Pb ** 2 / (2 * k1)
m_ring = 0.016 + 0.008 + 0.012                  # frame (most of it) + media + potting, kg (est.)
h_break = Ucap / 1000 / (m_ring * 9.81)
st["drop_on_cup"] = dict(P_break_per_spoke=Pb, energy_J=Ucap / 1000, h_break_m=h_break)
pr("  cartridge dropped onto its cup: spokes take %.3f J before 48 MPa (%.1f N a spoke): a fall of %.2f m breaks them (ring side %.0f g)" % (
    Ucap / 1000, Pb, h_break, m_ring * 1000))
# finger tab pinched sideways (thumb and finger close on it) and pulled
for tt in (2.0, 2.5):
    Wt = 14.0 * tt ** 2 / 6
    s_pinch = 10.0 * 4.3 / Wt
    st["tab_pinch_10N_%.1f" % tt] = s_pinch
    pr("  tab %.1f thick, 10 N pinch at its tip (lever 4.3): %.1f MPa, x3 shock %.1f MPa (12 MPa rule; at handling temperature PA12 about 35 to 48 MPa)" % (
        tt, s_pinch, 3 * s_pinch))
N["strength"] = st

# ============================================================ F. what holds it
pr("\nF. WHAT HOLDS THE CARTRIDGE")
Fn_lo = min(min(lip[c]["Fn_def"] * shore_E(50) / 5.0, lip[c]["Fn_euler"][50]) for c in lip if c.startswith("cold") and "Fn_def" in lip[c])
Fn_hi = max(max(lip[c]["Fn_def"], lip[c]["Fn_euler"][70]) for c in lip if c.startswith("cold") and "Fn_def" in lip[c])
pr("  lip normal force cold %.1f to %.1f N (50A to 70A, all cold cases); drag %.1f to %.1f N (mu 0.3 greasy to 1.0 dry silicone on anodise)" % (
    Fn_lo, Fn_hi, 0.3 * Fn_lo, 1.0 * Fn_hi))
for w in (0.46, 0.6):
    pr("  basket off, lid upright: weight %.2f N against the drag: %.0f to %.0f times" % (w, 0.3 * Fn_lo / w, Fn_hi / w))
N["drag_range_N"] = (0.3 * Fn_lo, 1.0 * Fn_hi)
# suction up-force on the cartridge (pack and carbon both push it toward the cap)
for lab in ("Medium", "High"):
    r = rows[lab]
    up_fb = r["pack_filtrete"] * pi * 0.067 ** 2 + (r["mesh_two"] + r["pads"][1]) * face_c * 1e-4
    pr("  %s: up-force on the first-build cartridge %.2f N (pack %.0f Pa on 141 cm2 + carbon stack %.0f Pa on 32.7 cm2), weight 0.46 N" % (
        lab, up_fb, r["pack_filtrete"], r["mesh_two"] + r["pads"][1]))
# bypass of the grease mesh through the basket's tell-tale notch when the flange stands off the ledge
slots_dp = {lab: 1.3 * 0.5 * RHO * (q / 12.89e-4) ** 2 for lab, q in Q.items()}       # slots as orifices, K 1.3 (est.)
mesh_bk = {lab: 2 * wieghardt(q, 25.98)[0] for lab, q in Q.items()}                    # two bonded 40-mesh layers
byp = {}
for gap in (0.1, 0.45, 0.75):
    G = (gap * 1e-3) ** 3 / (12 * MU * 1.5e-3)           # under the flange, 1.5 mm long (r 72.5 to 71.0), per m of width
    Cc = 4.0e-3 * (1.15e-3) ** 3 / (12 * MU)            # the 1.15 x 4.0 annulus outside the flange, along its length
    lam = sqrt(Cc / G)
    wid = 8e-3 + 2 * lam
    for lab in ("Medium", "High"):
        dp = slots_dp[lab] + mesh_bk[lab]
        qb = G * wid * dp
        byp["%.2f_%s" % (gap, lab)] = dict(dp=dp, Lps=qb * 1000, share=qb / Q[lab])
    pr("  flange %.2f off the ledge: bypass of slots + mesh (%.0f / %.0f Pa) through the notch: %.2f L/s (%.1f %%) at Medium, %.2f L/s (%.1f %%) at High" % (
        gap, slots_dp["Medium"] + mesh_bk["Medium"], slots_dp["High"] + mesh_bk["High"],
        byp["%.2f_Medium" % gap]["Lps"], 100 * byp["%.2f_Medium" % gap]["share"], byp["%.2f_High" % gap]["Lps"], 100 * byp["%.2f_High" % gap]["share"]))
N["bypass"] = byp
N["basket_path_Pa"] = {lab: slots_dp[lab] + mesh_bk[lab] for lab in Q}
# lid dropped upright on its rim: the basket (with grease 0.112 kg) and the cartridge pull on the cord detent
for m in (0.112 + 0.050, 0.112 + 0.065):
    pr("  lid dropped upright: basket + cartridge %.0f g leave the cord (36 to 74 N) above %.0f to %.0f g of deceleration" % (
        m * 1000, 36 / m / 9.81, 74 / m / 9.81))

# carbon pad discs cut to dia 64 in the 64.5 bore: edge gap bypass of the carbon
pr("  pad discs cut dia 64 in the bore 64.5: edge gap past the carbon (laminar slot, 15.5 long):")
for h in (0.25, 0.5, 0.75):
    for dp in (8.0, 50.0, 150.0):
        qq = pi * 64.25e-3 * (h * 1e-3) ** 3 * dp / (12 * MU * 15.5e-3)
        pr("     gap %.2f, stack loss %3.0f Pa: %.3f L/s = %.1f %% of Medium" % (h, dp, qq * 1000, 100 * qq / Q["Medium"]))

# ============================================================ G. carbon life
pr("\nG. CARBON LIFE (method of R12 3.1: carbon holds 2 to 4 % of its mass hot; frying gives 0.2 to 1 mg/min; central 3 % and 0.45 mg/min)")
pad_g = (5 * pi * 0.032 ** 2 * gsm * 0.4, 5 * pi * 0.032 ** 2 * gsm * 0.6)
hc_vol = pi * 3.2 ** 2 * 1.55
hc_g = (hc_vol * 0.35 * 0.62, hc_vol * 0.45 * 0.80)
life = {}
for lab, (lo, hi) in (("pad 5 discs", pad_g), ("honeycomb 64 x 15.5", hc_g)):
    mid = 0.5 * (lo + hi)
    life[lab] = dict(g=(lo, hi), h=(lo * 0.02 * 1000 / 1.0 / 60, hi * 0.04 * 1000 / 0.2 / 60), central=mid * 0.03 * 1000 / 0.45 / 60)
    pr("  %-20s carbon %.1f to %.1f g: life %.1f to %.0f h, central %.1f h" % (lab, lo, hi, life[lab]["h"][0], life[lab]["h"][1], life[lab]["central"]))
for lab, q in Q.items():
    pr("  contact time in 15.5 mm at %s: %.1f ms (r3 plug 20 mm on 34.21 cm2: %.1f ms)" % (lab, 15.5e-3 / (q / (face_c * 1e-4)) * 1000, 20e-3 / (q / 34.21e-4) * 1000))
N["life"] = life

# ============================================================ H. temperatures
pr("\nH. TEMPERATURES (air at the cartridge: induction 87 to 104 C, baseline; gas medium flame 160 to 166 C, lid definition 8 and R9)")
TT = [("frame MJF PA12", "100 to 110 long-term, 150 for minutes (brief 10.5)", 110, 150),
      ("Filtrete media, polypropylene", "shape to about 110 (oven gate), melts about 160 to 165 (PP, recalled)", 110, 160),
      ("Pleatex polyester media", "fibre 120 to 150 (recalled); binder UNCONFIRMED", 120, 150),
      ("DOWSIL 748", "149 (one distributor) to 177 (Dow)", 149, 177),
      ("lip G11, silicone sheet", "200 or more (UNCONFIRMED for 86465K21)", 200, 200),
      ("carbon pad carrier, polyester", "100 to 130 (R12, est.)", 100, 130)]
for nm, lim, lo, hi in TT:
    pr("  %-32s limit %-60s induction margin %+4.0f K; gas %+4.0f K" % (nm, lim, lo - 104, hi - 166))
N["temps"] = TT
json.dump(N, open(os.path.join(HERE, "cp_calc.json"), "w"), indent=1, default=str)

# ============================================================ C2. the lip's tip against the end of the bore (z -26.80, measured on the r3 cap)
pr("\nC2. LIP TIP HEIGHT, cartridge at its up stop (ring top on the roof z -21.0: pushed home, held by the lip, lifted by the suction);\n    straight strip hinged at the lower rib's edge; the bore's cylinder ends at z -26.80 (measured in cp_geom.py)")
BORE_END = -26.80
tipz = {}
for lab, hz, ro in (("as defined: hinge 2.6 under the ring top, at z -23.6; G11 outer dia 143.6", -23.6, 71.8),
                    ("proposal: upper rib flush with the ring top, hinge 1.9 under it (z -22.9); G11 dia 143.6", -22.9, 71.8),
                    ("proposal: hinge z -22.9; G11 outer dia 143.2", -22.9, 71.6)):
    row = {}
    for case, rb, rt, R, dz in (("cold nominal", 69.0, ro, 70.85, 0.0),
                                ("cold worst narrow side (small, cut small, oval 0.2, off centre 0.5)", 68.09, ro - 0.3 - 0.2 - 0.5 + 0.0, 70.85, 0.0),
                                ("hot nominal (silicone 300, PA12 110 ppm/K)", 69.0 * (1 + ALPHA_PA * DT), ro * (1 + ALPHA_SI * DT), 70.85 * (1 + ALPHA_AL * DT), 0.0),
                                ("hot worst (print large, cut large, PA12 150 ppm/K)", 69.21 * (1 + 150e-6 * DT), (ro + 0.3) * (1 + ALPHA_SI * DT), 70.85 * (1 + ALPHA_AL * DT), 0.0)):
        L, span = rt - rb, R - rb
        if L <= span:
            row[case] = "no contact (short by %.2f)" % (span - L)
            continue
        th = acos(span / L)
        z = hz + dz - L * sin(th)
        row[case] = "interference %.2f, fold %.0f deg, tip z %.2f (%+.2f to the bore's end)" % (rt - R, degrees(th), z, z - BORE_END)
    tipz[lab] = row
    pr("  " + lab)
    for k, v in row.items():
        pr("     %-70s %s" % (k, v))
N["lip_tip"] = tipz
json.dump(N, open(os.path.join(HERE, "cp_calc.json"), "w"), indent=1, default=str)
