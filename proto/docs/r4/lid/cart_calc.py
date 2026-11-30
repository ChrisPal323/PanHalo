"""Round r4, cartridge definition, Revision B (closed): the hand calculations of R4_cartridge.md in one script.
  python3 proto/docs/r4/lid/cart_calc.py      prints every number and writes cart_calc.json (runs in a second, no CAD)
Sections: A lip seal G11 (stretched washer, tip height, forces), B leak flows, C thermal growth, D pressure loss,
E strength (spokes as a fixed-guided beam of varying section, tabs, hook lips, ribs), F carbon and life,
G clean-face pitch beads against the spokes. Revision B takes the three reviews into account
(R4_cart_review.md, R4_cart_review_physics.md, R4_cart_review_hands.md); the formulas for the woven cloth (Wieghardt)
and the fibre pad (Davies with an inertia term) are the physics review's, coded again here.
Every elastic figure of silicone and hot nylon, every friction value and the pad's structure are estimates (est.).
"""
import json
import os
from math import cos, degrees, pi, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
N = {}
MU_AIR, RHO_AIR = 2.15e-5, 0.95          # air at about 95 C
A_AL, A_PA, A_PA_HI, A_SIL = 23.6e-6, 110e-6, 150e-6, 300e-6   # 1/K; PA12 est. 80 to 150 (UNCONFIRMED); silicone est. 250 to 310
DT = 104.0 - 20.0
FLOWS = (("Low", 4.0), ("Medium", 5.1), ("High", 7.2))

# ------------------------------------------------------------------ Revision B geometry used below (R4_cartridge.md 10.2)
G = dict(ring_r=(67.2, 68.4), ring_top=-21.4, rib_r=69.0, rib_up=(-22.8, -21.8), groove=(-23.7, -22.8), rib_lo=(-24.7, -23.7),
         bore_r=70.85, bore_end_z=-26.80, ledge_z=-31.05, flange_z=-31.0, upstop=0.40,
         g11_cut=(134.0, 140.5), sheet_t=(0.70, 0.80, 0.98),      # cut inside / outside dia; sheet measured 0.70 to 0.90 (r2), bound 0.98
         tab_r=(67.0, 69.5), tab_len=14.0, tab_z=(-35.3, -31.0), hook=(65.5, -35.3, -33.3),
         cup_r=(32.25, 33.25), cup_len=18.7)


# ------------------------------------------------------------------ A. the lip washer G11
def lip_case(d_i, d_o, t, dr_print=0.0, dcut=0.0, oval=0.0, off=0.0, dz_rib=0.0, hot=False, a_pa=A_PA, z_frame=0.0):
    """Stretched washer on the groove bottom (r 68.4), folding down over the lower rib's outer top corner (r 69.0, z -23.7).
    Rigid flap of thickness t hinged at that corner; its outer top corner touches the bore. Returns interference, fold
    angle and the height of the lowest point of the tip against the end of the bore's straight part (z -26.80).
    dcut: error of the cut WIDTH (both edges together, + = wider); dr_print: printed radius error of the ring."""
    ri, ro = d_i / 2.0, d_o / 2.0
    w0 = ro - ri + dcut
    rg = G["ring_r"][1] + dr_print
    rh = G["rib_r"] + dr_print
    rb = G["bore_r"]
    if hot:
        rg *= 1 + a_pa * DT
        rh *= 1 + a_pa * DT
        rb *= 1 + A_AL * DT
        eps = rg / (ri * (1 + A_SIL * DT)) - 1                 # hoop stretch left on the groove when hot
        w = w0 * (1 + A_SIL * DT) * (1 - 0.5 * eps)            # rubber: width shrinks by half the hoop stretch
    else:
        eps = rg / ri - 1
        w = w0 * (1 - 0.5 * eps)
    rt = rg + w + oval + off                                   # mounted tip radius, relaxed (flat)
    rh += oval + off
    L, i, room = rt - rh, rt - rb, rb - rh
    out = dict(stretch_pct=100 * eps, free_len=L, interference=i, room=room)
    if i <= 0:
        out.update(touch=False)
        return out
    lo, hi = 0.0, pi / 2
    f = lambda th: rh + L * cos(th) + t * sin(th) - rb         # noqa: E731
    if f(hi) > 0:
        th = hi
    else:
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) > 0 else (lo, m)
        th = (lo + hi) / 2
    zh = G["groove"][0] + dz_rib + z_frame
    ztip = zh - L * sin(th)
    out.update(touch=True, fold_deg=degrees(th), tip_z=ztip, margin_to_bore_end=ztip - G["bore_end_z"])
    return out


print("A. lip washer G11: cut from the 0.8 silicone sheet as a ring inside dia %.1f, outside dia %.1f; stretched 2 %% onto the groove bottom (r 68.4);"
      " folds down over the lower rib's corner (r 69.0, z -23.7) onto the skirt bore r 70.85 (straight to z -26.80)" % G["g11_cut"])
di, do = G["g11_cut"]
TOL_CUT = 0.30          # width error, both edges, cut between the two faces of template M-X08 (est. +-0.15 an edge)
cases = [("cold, nominal, frame on the ledge", dict(t=0.8)),
         ("cold, nominal, frame at its up stop (+0.40)", dict(t=0.8, z_frame=0.40)),
         ("cold, worst narrow side: print small, cut narrow, ring 0.2 oval", dict(t=0.70, dr_print=-0.21, dcut=-TOL_CUT, oval=-0.2)),
         ("cold, same, RSS of the three", dict(t=0.8, dcut=-sqrt(0.21 ** 2 + TOL_CUT ** 2 + 0.2 ** 2))),
         ("cold, ring also 0.5 off centre, narrow side (see note)", dict(t=0.8, off=-0.5)),
         ("cold, worst wide side: print large, cut wide, oval", dict(t=0.98, dr_print=0.21, dcut=TOL_CUT, oval=0.2)),
         ("hot 104 C, nominal (PA12 110 ppm/K), on the ledge", dict(t=0.8, hot=True)),
         ("hot, nominal, at the up stop", dict(t=0.8, hot=True, z_frame=0.40)),
         ("hot, PA12 150 ppm/K, otherwise nominal, on the ledge", dict(t=0.8, hot=True, a_pa=A_PA_HI)),
         ("hot, RSS of print, cut, oval, ribs 0.3 low, on the ledge", dict(t=0.9, hot=True, dcut=sqrt(0.21 ** 2 + TOL_CUT ** 2 + 0.2 ** 2), dz_rib=-0.15)),
         ("hot, linear worst: 150 ppm/K, print large, cut wide, oval, ribs 0.3 low, sheet 0.98, on the ledge",
          dict(t=0.98, hot=True, a_pa=A_PA_HI, dr_print=0.21, dcut=TOL_CUT, oval=0.2, dz_rib=-0.3))]
lipr = {}
for lab, kw in cases:
    r = lip_case(di, do, **kw)
    lipr[lab] = r
    if not r["touch"]:
        print("  %-92s interference %.2f: NO CONTACT" % (lab, r["interference"]))
        continue
    print("  %-92s stretch %.1f %%, free %.2f, interference %.2f, fold %.0f deg, tip z %.2f, %+.2f to the bore's end, room %.2f" % (
        lab, r["stretch_pct"], r["free_len"], r["interference"], r["fold_deg"], r["tip_z"], r["margin_to_bore_end"], r["room"]))
print("  note: a frame off centre in the cup's 0.5 gap cannot stay there: where the lip loses contact it pushes nothing,")
print("        so the lip on the other side pushes the frame back until it touches all round (the cup allows +-0.5)")
# Revision A for comparison (flat washer 136.8 / 143.6 not stretched, hinge z -24.0), the reviews' finding
ra = []
for lab, hot, a_pa in (("Rev A, hot nominal, silicone grows freely", True, A_PA),):
    ri, ro = 68.4, 71.8
    rh, rb = 69.0 * (1 + a_pa * DT), 70.85 * (1 + A_AL * DT)
    rt = ro * (1 + A_SIL * DT)
    L = rt - rh
    lo, hi = 0.0, pi / 2
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if rh + L * cos(m) + 0.8 * sin(m) - rb > 0 else (lo, m)
    zt = -24.0 - L * sin(lo)
    ra.append(zt - G["bore_end_z"])
    print("  for comparison, %s: interference %.2f, tip %+.2f to the bore's end (the reviews' F1 / F3)" % (lab, rt - rb, zt - G["bore_end_z"]))
N["lip"] = lipr
N["lip_revA_hot_margin"] = ra[0]
# hoop strain at the tip after folding: + means tension (no wrinkles)
rt_m = 68.4 + (do - di) / 2 * (1 - 0.5 * (68.4 / 67.0 - 1))
hoop_tip = (G["bore_r"] - 0.4) / (rt_m / (1 + (68.4 / 67.0 - 1))) - 1
N["lip_tip_hoop_pct"] = 100 * hoop_tip
print("  hoop strain of the folded tip against the cut ring: %+.1f %% (tension: it cannot wrinkle; Rev A had 2 to 4 %% compression)" % (100 * hoop_tip))
# forces: a lip bent through a large angle pushes about pi^2 D / (4 L^2) per mm (physics review F4), D = E t^3 / 12 (1 - nu^2)
L_cold = lipr["cold, nominal, frame on the ledge"]["free_len"]
forces = {}
for shore, E in (("50A", 2.5), ("60A", 3.6), ("70A", 5.5)):
    D = E * 0.8 ** 3 / 12 / 0.75
    q = pi ** 2 * D / (4 * L_cold ** 2)
    Fn = q * 2 * pi * G["bore_r"]
    forces[shore] = dict(line_N_per_mm=q, normal_N=Fn)
    print("  sheet %s: line load %.3f N/mm, normal force %.0f N all round; drag %.0f N oiled (mu 0.3) to %.0f N dry (mu 1.0)" % (shore, q, Fn, 0.3 * Fn, Fn))
N["lip_force"] = forces
print("  basket off, lid upright: weight 0.46 to 0.60 N against at least %.0f N of oiled drag (50A): %.0f times" % (0.3 * forces["50A"]["normal_N"], 0.3 * forces["50A"]["normal_N"] / 0.6))
# retention on the groove: 2 % stretch; the washer must pass the upper rib (dia 138.0) when fitted
print("  fitting: the washer (inside dia %.1f) passes the upper rib (dia 138.0) at %.1f %% stretch, then sits at %.1f %%; hot it keeps %.1f %%"
      % (di, 100 * (138.0 / di - 1), 100 * (136.8 / di - 1), lipr["hot 104 C, nominal (PA12 110 ppm/K), on the ledge"]["stretch_pct"]))

# ------------------------------------------------------------------ B. leak flows (laminar slot)


def slot(D_mm, h_mm, L_mm, dp):
    return pi * D_mm * 1e-3 * (h_mm * 1e-3) ** 3 * dp / (12 * MU_AIR * L_mm * 1e-3) * 1000   # L/s


print("\nB. leak paths (laminar slot; pack 24 Pa, carbon stack with its cloth 35 Pa at Medium 5.1 L/s)")
leak = {"ring_no_seal": slot(141.7, 0.45, 5.6, 24)}
print("  ring WITHOUT a working seal (0.45 x 5.6): %.2f L/s = %.0f %% of Medium past the pack: the seal is needed" % (leak["ring_no_seal"], 100 * leak["ring_no_seal"] / 5.1))
for h in (0.26, 0.50):
    q = slot(67.5, h, G["cup_len"], 35)
    leak["cup_%.2f" % h] = q
    print("  cup in the chimney, gap %.2f x 18.7: %.3f L/s = %.1f %% of Medium past the carbon (x 2.5 fully off centre: %.1f %%)" % (h, q, 100 * q / 5.1, 250 * q / 5.1))
print("  pad disc cut dia 65.5 in the cup bore 64.5: 0.5 of squeeze in diameter, no edge gap (Rev A: discs dia 64.0 left 0.25, 1 to 19 % past the carbon)")
print("  honeycomb dia 64.0 in the bore 64.5, gap 0.25 x 15.5, 12 Pa: %.1f %% of Medium" % (100 * slot(64.25, 0.25, 15.5, 12) / 5.1))
print("  basket notch: deleted, so the room outside the flange is closed by the cord S5 as in r3; no path round the grease mesh")
N["leak_Lps"] = leak

# ------------------------------------------------------------------ C. thermal growth
print("\nC. thermal growth 20 -> 104 C, radial (gap = aluminium - nylon; print +-0.21 on the radius)")
th = {}
for name, r_ny, r_al, tol in (("upper and lower rib r 69.0 / skirt bore r 70.85", 69.0, 70.85, 0.21),
                              ("flange r 72.5 / basket bore r 73.65", 72.5, 73.65, 0.22),
                              ("tab corner r %.2f / ledge lip r 71.0" % sqrt(69.5 ** 2 + 7.0 ** 2), sqrt(69.5 ** 2 + 7.0 ** 2), 71.0, 0.21),
                              ("cup r 33.25 / chimney bore r 33.75", 33.25, 33.75, 0.15)):
    cold = r_al - r_ny
    g = (A_PA - A_AL) * DT * r_ny
    g2 = (A_PA_HI - A_AL) * DT * r_ny
    th[name] = dict(cold=cold, hot=cold - g, worst=cold - tol - g2)
    print("  %-50s cold %.2f  hot %.2f  worst (150 ppm/K, print large) %.2f" % (name, cold, cold - g, cold - tol - g2))
step_hot = 69.2 * (1 + A_AL * DT)
rib_hot = 69.0 * (1 + A_PA * DT)
print("  upper rib against the roof's step (r 69.2): hot the rib reaches r %.2f, the step %.2f: the rib's top must stay 0.4 under the ring's top"
      " (z -21.8), so that it meets the outer roof (z -21.4) no earlier than the ring meets the inner roof" % (rib_hot, step_hot))
print("  axial: the 9.6 ring grows %.2f more than the cap: up stop 0.40 -> %.2f hot" % ((A_PA - A_AL) * DT * 9.6, 0.40 - (A_PA - A_AL) * DT * 9.6))
N["thermal"] = th

# ------------------------------------------------------------------ D. pressure loss, clean, air at 95 C
print("\nD. pressure loss, clean, air at 95 C")
KT = 1.012
A_R3, A_R4 = pi * 66.5 ** 2, pi * 64.5 ** 2
ar = A_R3 / A_R4
FACE_C = pi * 3.225 ** 2          # cup bore dia 64.5: 32.67 cm2
GRID_OPEN = 27.3


def pack(F, Q, area_ratio=1.0):     # R12 6.3 model: 3.4 Pa channel + 1.247 x flat figure at Medium
    return KT * (1.247 * F * (Q / 5.1) * area_ratio + 3.4 * (Q / 5.1 * area_ratio) ** 1.5)


def wieghardt(Q, face_cm2, d=0.25e-3, mesh=40):
    pitch = 25.4e-3 / mesh
    a = ((pitch - d) / pitch) ** 2
    v = Q * 1e-3 / (face_cm2 * 1e-4)
    re = RHO_AIR * v * d / (MU_AIR * a)
    return 6.5 * (1 - a) / a ** 2 * re ** (-1 / 3.0) * 0.5 * RHO_AIR * v ** 2


def davies(Q, depth_mm, alpha, d_um, face_cm2=FACE_C):
    U = Q * 1e-3 / (face_cm2 * 1e-4)
    d = d_um * 1e-6
    re = RHO_AIR * U * d / MU_AIR
    return MU_AIR * U * depth_mm * 1e-3 * 64 * alpha ** 1.5 * (1 + 56 * alpha ** 3) / d ** 2 * (1 + re / 4.0)


def honey(Q, h=15.5):               # R5: 15 Pa at Medium for 66 x 20 on 34.21 cm2; laminar cells
    return 15.0 * (Q / 5.1) * (34.21 / (FACE_C)) * (h / 20.0)


PAD = (("open: solidity 3 %, fibres 100 um", 0.03, 100), ("central: 6.5 %, 100 um", 0.065, 100), ("dense: 6.5 %, 50 um", 0.065, 50))
rows = {}
for lab, q in FLOWS:
    mesh = wieghardt(q, FACE_C) + wieghardt(q, GRID_OPEN)
    pk = pack(15, q, ar)
    hc = honey(q)
    one = [davies(q, 3.2, a_, d_) for _, a_, d_ in PAD]
    five = [davies(q, 15.5, a_, d_) for _, a_, d_ in PAD]
    rows[lab] = dict(pack_filtrete=pk, pack_pleatex=pack(11, q, ar), cloth_two=mesh, honeycomb=hc, pad_one=one, pad_five=five,
                     total_honey=pk + mesh + hc, total_one_pad=[pk + mesh + x for x in one], total_five_pads_revA=[pk + mesh + x for x in five],
                     product=pack(11, q, ar) + mesh + hc)
r3 = {"Low": (59.7, 105), "Medium": (76.5, 135), "High": (108.9, 191)}
print("  %-8s %8s %8s %8s %18s %8s %22s %22s %8s %14s" % ("", "pack", "2 cloth", "honey", "one pad disc", "P1 honey", "P1 fallback (one pad)", "Rev A five pads", "product", "r3 clean/due"))
for lab, _ in FLOWS:
    r = rows[lab]
    print("  %-8s %8.1f %8.1f %8.1f %6.0f/%3.0f/%3.0f %10.1f %10.0f/%3.0f/%3.0f %10.0f/%3.0f/%3.0f %8.1f %8.0f / %3.0f" % (
        lab, r["pack_filtrete"], r["cloth_two"], r["honeycomb"], *r["pad_one"], r["total_honey"], *r["total_one_pad"], *r["total_five_pads_revA"],
        r["product"], *r3[lab]))
print("  pad columns: open / central / dense structure (Davies with inertia; the pad's fibres and carbon share are not known)")
print("  verdict: the honeycomb build and the product stay under the r3 clean basis at every speed; one pad disc stays under the r3")
print("  'filter due' line at Medium even if dense (%.0f Pa against 135); five pads (Rev A) do not (up to %.0f Pa)" % (
    rows["Medium"]["total_one_pad"][2], rows["Medium"]["total_five_pads_revA"][2]))
N["pressure_Pa"] = rows
N["r3_basis_clean_due"] = r3

# ------------------------------------------------------------------ E. strength
print("\nE. strength (PA12: 48 MPa at 20 C, about 24 MPa and 400 MPa modulus at 110 C, est.; brief 10.15: 3 MPa long, 12 MPa shock;"
      " a hand load at room temperature is held to a third of 48, 16 MPa)")


def cap_under(r):
    pts = [(35.25, -13.75), (38.0, -14.5), (42.0, -14.7), (67.6, -18.22)]
    for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
        if r0 <= r <= r1:
            return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
    return -13.75 if r < 35.25 else -21.0


def spoke_section(r, rev):
    top = (-14.75 if r < 35.25 else cap_under(r) - 1.0)
    if rev == "A":
        bot = -21.0 if r >= 45.0 else -18.75 + (-21.0 + 18.75) * (r - 33.25) / (45.0 - 33.25)
        b = 2.0 if r <= 50.0 else 2.0 + 3.0 * (r - 50.0) / 14.5
    else:
        bot = -21.0 if r >= 45.0 else -20.25
        b = 2.0 if r <= 50.0 else 2.0 + 6.0 * (r - 50.0) / 14.5        # Rev B: 8.0 wide at the web (r 64.5)
    return b, top - bot


def spoke_beam(P, rev, E=1700.0):
    """One spoke fixed at the web (r 64.5) and guided at the cup (r 33.25, the cup moves without turning): load P at the cup."""
    n = 400
    x0, x1 = 33.25, 64.5
    xs = [x0 + (x1 - x0) * (k + 0.5) / n for k in range(n)]
    dx = (x1 - x0) / n
    secs = [spoke_section(x, rev) for x in xs]
    EI = [E * b * h ** 3 / 12 for b, h in secs]
    # M(s) = M0 - P s, s from the web inward; zero end rotation: sum (M0 - P s)/EI = 0
    s = [x1 - x for x in xs]
    a = sum(dx / e for e in EI)
    bsum = sum(si * dx / e for si, e in zip(s, EI))
    M0 = P * bsum / a
    sig = [abs(M0 - P * si) / (b * h * h / 6) for si, (b, h) in zip(s, secs)]
    k = max(range(n), key=lambda j: sig[j])
    defl = sum((M0 - P * si) * si * dx / e for si, e in zip(s, EI))
    return max(sig), xs[k], abs(defl)


st = {}
for rev in ("A", "B"):
    for lab, Ptot, E in (("weight of cup and carbon 40 g x 3, 110 C", 0.040 * 9.81 * 3, 400.0), ("a 10 N push on the cup, 20 C", 10.0, 1700.0),
                         ("a 30 N push on the cup (a thumb), 20 C", 30.0, 1700.0)):
        smax, rmax, d = spoke_beam(Ptot / 3, rev, E)
        st["spokes_rev%s_%s" % (rev, lab)] = dict(stress=smax, at_r=rmax, cup_moves=d)
        print("  spokes Rev %s, %-42s peak %.1f MPa at r %.1f; the cup moves %.2f mm" % (rev, lab, smax, rmax, d))
    b0, h0 = spoke_section(33.3, rev)
    b1, h1 = spoke_section(64.4, rev)
    print("  spokes Rev %s: section %.1f x %.1f at the cup, %.1f x %.1f at the web" % (rev, b0, h0, b1, h1))
# energy a spoke set stores before 48 MPa (a cartridge falling on its cup): compare Rev A / Rev B
for rev in ("A", "B"):
    smax, _, d = spoke_beam(1.0, rev, 1700.0)
    Pcrit = 48.0 / smax
    U = 0.5 * 3 * Pcrit * d * Pcrit / 1000        # J, three spokes
    hfall = U / (0.036 * 9.81)
    st["drop_rev" + rev] = dict(P_break_per_spoke=Pcrit, energy_J=U, fall_m=hfall)
    print("  Rev %s: a spoke breaks near %.0f N; the three store %.3f J: a fall of %.2f m onto the cup (ring side 36 g)" % (rev, Pcrit, U, hfall))
# tabs: pull and pinch
t_th = G["tab_r"][1] - G["tab_r"][0]
pull = 51.0                                        # the dry 70A drag, the hardest pull
st["tab_tension"] = pull / 2 * 3 / (t_th * G["tab_len"])
pinch = 10.0 * 4.3 * 3 / (G["tab_len"] * t_th ** 2 / 6)
hook_M = pull / 2 * 0.75
hook = hook_M * 3 / (G["tab_len"] * 2.0 ** 2 / 6)
st.update(tab_pinch=pinch, hook=hook)
print("  finger tabs %.1f thick x %.0f long: %.0f N pull on two tabs x 3: %.1f MPa; 10 N sideways pinch at the tip x 3: %.1f MPa" % (t_th, G["tab_len"], pull, st["tab_tension"], pinch))
print("  hook lip 2.0 thick, 1.5 proud: a fingernail pulls %.0f N on one tab, x 3: %.1f MPa at its root" % (pull / 2, hook))
q_rib = forces["70A"]["line_N_per_mm"]
print("  lip ribs: 1.0 thick, 0.6 proud (stubs, shorter than thick): %.2f N/mm of lip push bends them %.2f MPa" % (q_rib, 6 * q_rib * 0.6 / 1.0 ** 2))
print("  basket pushed on over a seated cartridge: 74 N on the ring's top face (r 67.2 to 68.4) %.2f MPa" % (74 / (pi * (68.4 ** 2 - 67.2 ** 2))))
N["strength"] = st

# ------------------------------------------------------------------ F. carbon and life (R12 3.1 method: 2 to 4 % of the carbon's mass, 0.2 to 1 mg/min of frying; central 3 %, 0.45 mg/min)
print("\nF. carbon and life")
vol = pi * 3.2 ** 2 * 1.55
car = {}
for lab, lo, hi in (("honeycomb dia 64 x 15.5 (P1 and product)", 10.8, 18.0), ("one pad disc dia 65.5 x 3.2 (P1 fallback)", 0.30, 0.42),
                    ("five pad discs (Rev A)", 1.4, 2.0)):
    mid = (lo + hi) / 2
    life_c = mid * 0.03 * 1000 / 0.45 / 60
    life_lo = lo * 0.02 * 1000 / 1.0 / 60
    life_hi = hi * 0.04 * 1000 / 0.2 / 60
    car[lab] = dict(g=(lo, hi), life_h=(life_lo, life_c, life_hi))
    print("  %-46s carbon %.1f to %.1f g: smell life %.1f to %.0f h of frying, central %.1f h" % (lab, lo, hi, life_lo, life_hi, life_c))
print("  the pleat pack: 4 to 40 g of grease per m2 at 20 h (use file 4.3, est.): the counter's 20 h stays the first value (ruling 10.29 item 4)")
N["carbon"] = car

# ------------------------------------------------------------------ G. clean-face pitch beads against the spokes' feet
print("\nG. two clean-face pitch beads, 2.0 wide, 1.0 high (top z -20.0), across the folds at x = +-13 (folds parallel to the 0-degree spoke)")
beads = {}
for X in (13.0, 15.0):
    worst = 99.0
    for ang in (120.0, 240.0):
        ca, sa = cos(radians(ang)), sin(radians(ang))
        for k in range(2001):
            t_ = 20.0 + 30.0 * k / 2000
            for side in (-1.0, 0.0, 1.0):
                x = t_ * ca - side * sa * 1.0
                if abs(abs(x) - X) > 1.0:
                    continue
                if t_ < 29.5:
                    continue
                if t_ <= 33.25:
                    zb = -13.76 + (-18.75 + 13.76) * (t_ - 29.5) / 3.75
                else:
                    zb = -20.25
                worst = min(worst, zb - (-20.0))
    beads[X] = worst
    print("  beads at x = +-%.0f: smallest room under a spoke or its foot %.2f mm%s" % (X, worst, "" if worst > 0.3 else "  (too close)"))
N["beads_room"] = beads
json.dump(N, open(os.path.join(HERE, "cart_calc.json"), "w"), indent=1, default=str)
