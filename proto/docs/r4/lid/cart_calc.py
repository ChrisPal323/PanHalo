"""Round r4, cartridge definition: the hand calculations of R4_cartridge.md in one script (no CAD needed, runs in a second).
  python3 proto/docs/r4/lid/cart_calc.py      prints every number and writes cart_calc.json
Sections: A lip seal (squeeze range, forces), B leak flows, C thermal growth, D pressure loss, E strength, F carbon.
All elastic data of silicone and hot nylon are estimates (est.).
"""
import json
import os
from math import acos, cos, degrees, pi, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
N = {}
MU_AIR = 2.15e-5        # Pa s at about 95 C
RHO_AIR = 0.95          # kg/m3 at about 95 C

# ---------------------------------------------------------------- C. thermal growth (needed first: it sets the gaps)
A_AL, A_PA = 23.6e-6, 110e-6            # 1/K; MJF PA12 est. 100 to 150 (UNCONFIRMED)
A_PA_HI = 150e-6
DT = 104.0 - 20.0
print("C. thermal growth of the printed frame against the aluminium cap and basket, 20 -> 104 C (radial, mm)")
therm = {}
for name, r_nylon, r_al, tol in (("baseline ring r 70.4 in the skirt bore r 70.85", 70.4, 70.85, 0.21),
                                 ("r4 ring wall r 68.4 in the skirt bore", 68.4, 70.85, 0.21),
                                 ("r4 upper rib r 69.2 in the skirt bore", 69.2, 70.85, 0.21),
                                 ("r4 flange r 72.5 in the basket bore r 73.65", 72.5, 73.65, 0.22),
                                 ("r4 finger tab corner r 69.85 inside the ledge lip r 71.0", 69.85, 71.0, 0.21),
                                 ("r4 cup r 33.25 in the chimney bore r 33.75", 33.25, 33.75, 0.15)):
    cold = r_al - r_nylon
    g = (A_PA - A_AL) * DT * r_nylon
    g_hi = (A_PA_HI - A_AL) * DT * r_nylon
    therm[name] = dict(cold=cold, growth=g, hot=cold - g, hot_worst=cold - tol - g_hi)
    print("  %-48s cold gap %.2f (+-%.2f print)  growth %.2f (%.2f at 150 ppm/K)  hot gap %.2f  worst %.2f" % (
        name, cold, tol, g, g_hi, cold - g, cold - tol - g_hi))
N["thermal"] = therm
N["axial_growth_cup_mm"] = (A_PA - A_AL) * DT * 35.95
print("  axial: the frame is 35.95 high (flange underside to cup top): it grows %.2f more than the cap (cup-top clearance 0.80)" % N["axial_growth_cup_mm"])

# ---------------------------------------------------------------- A. the lip seal G11
E_SIL = 5.0             # MPa, silicone sheet about 70 Shore A (est.; 60 Shore A is about 3.6)
t = 0.8
R_BORE = 70.85
print("\nA. lip washer G11 (0.8 silicone, flat annulus r 68.4 to 71.8 in the groove between two ribs; hinge at the lower rib r 69.0)")
lip = {}
for label, hinge, tip in (("cold, nominal", 69.0, 71.8), ("cold, print small + lip cut small", 69.0 - 0.21, 71.8 - 0.3),
                          ("cold, small and the ring 0.4 out of round (narrow side)", 69.0 - 0.21 - 0.4, 71.8 - 0.3 - 0.4),
                          ("cold, print large + lip cut large", 69.0 + 0.21, 71.8 + 0.3), ("hot 104 C, nominal", 69.0 + 0.50, 71.8 + 0.52),
                          ("hot 104 C, print large + cut large, 150 ppm/K", 69.0 + 0.21 + 0.75, 71.8 + 0.3 + 0.78)):
    L = tip - hinge
    span = R_BORE - hinge
    interf = tip - R_BORE
    if interf <= 0:
        lip[label] = dict(interference=interf, note="does not touch")
        print("  %-46s interference %.2f: DOES NOT TOUCH" % (label, interf))
        continue
    th = acos(max(-1.0, min(1.0, span / L)))
    Rb = L / th                                         # bend radius if the lip curves evenly
    M = E_SIL * t ** 3 / 12.0 / Rb                      # N mm per mm
    q = M / (L * sin(th) + 1e-9) if th > 0.2 else M / L  # line load on the bore, N/mm (moment / lever arm along the wall)
    q = max(q, M / L)
    Fn = q * 2 * pi * R_BORE
    lip[label] = dict(free_len=L, interference=interf, fold_deg=degrees(th), strain=t / (2 * Rb), normal_N=Fn,
                      drag_N=(0.3 * Fn, 0.8 * Fn), room=span)
    print("  %-46s free %.2f, interference %.2f, folds %.0f deg, strain %.0f %%, normal %.0f N, drag %.0f to %.0f N (mu 0.3 greasy to 0.8 dry), radial room %.2f (lip 0.8)" % (
        label, L, interf, degrees(th), 100 * t / (2 * Rb), Fn, 0.3 * Fn, 0.8 * Fn, span))
N["lip"] = lip
# what a flat solid band would need (the r3 way), to show why it is not used
gap_lo, gap_hi = 0.45 - 0.21, 0.45 + 0.21
print("  for comparison, baseline band 0.8 in the baseline gap 0.45 +-0.21 cold: squeeze %.2f to %.2f mm = %.0f to %.0f %% of the band; hot the gap is %.2f to %.2f" % (
    0.8 - gap_hi, 0.8 - gap_lo, 100 * (0.8 - gap_hi) / 0.8, 100 * (0.8 - gap_lo) / 0.8, gap_lo - 0.51, gap_hi - 0.51))
band_area = 2 * pi * 70.85 * 4.5
print("  a 4.5 wide solid band squeezed 20 %% needs about %.0f N of radial force (E %.0f MPa x 0.2 x %.0f mm2), far beyond a hand" % (E_SIL * 0.2 * band_area, E_SIL, band_area))

# ---------------------------------------------------------------- B. leak flows (laminar slot: Q = pi D h^3 dp / (12 mu L))


def slot(D_mm, h_mm, L_mm, dp):
    return pi * D_mm * 1e-3 * (h_mm * 1e-3) ** 3 * dp / (12 * MU_AIR * L_mm * 1e-3) * 1000   # L/s


print("\nB. leak paths (laminar slot flow; pack loss 24 Pa, carbon loss 13 Pa at Medium 5.1 L/s)")
leak = {}
leak["ring_no_seal_baseline"] = slot(141.7, 0.45, 5.6, 24)
print("  baseline ring WITHOUT a working seal (gap 0.45 x 5.6 long): %.2f L/s = %.0f %% of Medium past the pack: a seal is needed" % (
    leak["ring_no_seal_baseline"], 100 * leak["ring_no_seal_baseline"] / 5.1))
for h in (0.26, 0.50, 0.65):
    q = slot(67.5, h, 18.7, 13)
    leak["cup_gap_%.2f" % h] = q
    print("  cup in the chimney, no seal, gap %.2f x 18.7 long: %.3f L/s = %.1f %% of Medium past the carbon (x 2.5 if fully off centre: %.1f %%)" % (
        h, q, 100 * q / 5.1, 250 * q / 5.1))
N["leak_Lps"] = leak

# ---------------------------------------------------------------- D. pressure loss (R12 section 6.3 model, recomputed)
print("\nD. pressure loss, clean, air at 95 C. Model of R12 6.3: pack(Medium) = 3.4 Pa channel + 1.247 x flat figure; media term ~ flow, channel term ~ flow^1.5; x 1.012 for 95 C")
KT = 1.012
A_R3, A_R4 = pi * 66.5 ** 2, pi * 64.5 ** 2          # open faces inside a 2.5 potting ring: r3 dia 138, r4 dia 134
ar = A_R3 / A_R4
FLOWS = (("Low", 4.0), ("Medium", 5.1), ("High", 7.2))


def pack(F, Q, area_ratio=1.0):
    return KT * (1.247 * F * (Q / 5.1) * area_ratio + 3.4 * (Q / 5.1 * area_ratio) ** 1.5)


chk = [pack(46, q) for _, q in FLOWS]
print("  check against R12's table, rule media 46 Pa, r3 pack: %.1f / %.1f / %.1f Pa (R12: 47.9 / 61.5 / 87.8)" % tuple(chk))
face_r3, face_r4 = 34.21, pi * 3.225 ** 2
h_r3, h_r4 = 20.0, 15.5


def honey(Q, face, h):                                 # R5: 15 Pa at Medium for the 66 x 20 plug; laminar cells: ~ velocity x depth
    return 15.0 * (Q / 5.1) * (face_r3 / face) * (h / h_r3)


def pads(Q, lo_mid_hi=1):                              # first-build polyester carbon pad, two discs squeezed 20 -> 16: est. 4 / 8 / 15 Pa at Medium
    return (4.0, 8.0, 15.0)[lo_mid_hi] * (Q / 5.1)


def scrims(Q):                                         # two closing discs (40-mesh cloth or scrim) at 1.56 m/s: 4 to 8 Pa each at Medium (est., the use definition's figure): 12 taken
    return 12.0 * (Q / 5.1)


rows = {}
rows["r3 basis: rule media 46 Pa + honeycomb 66 x 20"] = [pack(46, q) + honey(q, face_r3, h_r3) for _, q in FLOWS]
rows["r4 first build: Filtrete (15 Pa est.) + pad discs + 2 closing discs"] = [pack(15, q, ar) + pads(q) + scrims(q) for _, q in FLOWS]
rows["   the same, worst (media 20 Pa, pads 15 Pa)"] = [pack(20, q, ar) + pads(q, 2) + scrims(q) for _, q in FLOWS]
rows["r4 product: Pleatex (11 Pa) + honeycomb 64 x 16 + 2 closing discs"] = [pack(11, q, ar) + honey(q, face_r4, h_r4) + scrims(q) for _, q in FLOWS]
rows["   pack alone, Filtrete, dia 134"] = [pack(15, q, ar) for _, q in FLOWS]
rows["   pack alone, Filtrete, dia 138 (R12)"] = [pack(15, q) for _, q in FLOWS]
rows["   pack alone, Pleatex, dia 134"] = [pack(11, q, ar) for _, q in FLOWS]
rows["   honeycomb 64 x 16 alone"] = [honey(q, face_r4, h_r4) for _, q in FLOWS]
for k, v in rows.items():
    print("  %-62s Low %5.1f  Medium %5.1f  High %5.1f Pa" % (k, v[0], v[1], v[2]))
N["pressure_Pa"] = rows
N["area_ratio_r3_over_r4"] = ar
v_face = 5.1e-3 / (A_R4 * 6.741 * 1e-6)
print("  media face velocity at Medium, dia 134: %.1f cm/s (r3 dia 138: %.1f)" % (100 * v_face, 100 * 5.1e-3 / (A_R3 * 6.741 * 1e-6)))

# ---------------------------------------------------------------- E. strength of the printed frame (PA12; limits of brief 10.15: 3 MPa long, 12 MPa shock)
print("\nE. strength")
st = {}
m_cup = 0.030                                          # kg: cup, carbon, grids, scrims (est.)
W_out = 5.0 * 2.2 ** 2 / 6                             # spoke at the web's end r 64.5: 5.0 wide x 2.2 high
W_in = 2.0 * 4.0 ** 2 / 6                              # spoke at the cup: 2.0 wide x 4.0 high
span = 64.5 - 33.25
for label, F in (("weight of cup and carbon x 3 (shock)", m_cup * 9.81 * 3), ("a 10 N push on the cup (mishandling)", 10.0)):
    Mb = F / 3 * span / 2                              # each spoke fixed at the web, guided at the cup
    st[label] = dict(M=Mb, s_out=Mb / W_out, s_in=Mb / W_in)
    print("  spokes, %-38s M %.1f N mm per spoke: %.1f MPa at the web end, %.1f MPa at the cup" % (label, Mb, Mb / W_out, Mb / W_in))
pull = 20.0
st["tab_tension_MPa"] = pull / 2 * 3 / (2.0 * 14.0)
print("  finger tabs: 20 N pull on two tabs x 3 shock: %.1f MPa tension at the root (2.0 x 14 mm)" % st["tab_tension_MPa"])
q_lip = 0.05                                           # N/mm line load of the lip on the upper rib region
print("  lip ribs: line load about %.2f N/mm on a rib 1.0 thick, 0.8 proud: bending %.2f MPa" % (q_lip, 6 * q_lip * 0.8 / 1.0 ** 2))
dp, A_pack = 35.0, pi * 67.0 ** 2
print("  suction on the pack at High: %.0f Pa x %.0f cm2 = %.2f N upward; cartridge weight about 0.6 N: it stays on the ledge" % (dp, A_pack / 100, dp * A_pack * 1e-6))
N["strength"] = st

# ---------------------------------------------------------------- F. carbon
vol = pi * 32.0 ** 2 * 15.5 / 1000
vol_r3 = pi * 33.0 ** 2 * 20.0 / 1000
print("\nF. carbon in the cup: dia 64 x 15.5 (clear height 16.5 less two 0.5 mesh discs) = %.1f cm3 (R12's plug 66 x 20 = %.1f cm3: x %.2f)" % (vol, vol_r3, vol / vol_r3))
print("  first build, polyester carbon pad discs: about %.1f g of carbon (R12: 3 g in the 66 x 20 plug)" % (3.0 * vol / vol_r3))
print("  honeycomb disc dia 64 x 16: block %.0f to %.0f g, carbon about %.0f to %.0f g (R12: 15 to 25 g in 66 x 20)" % (
    vol * 0.35, vol * 0.45, 15 * vol / vol_r3, 25 * vol / vol_r3))
N["carbon"] = dict(vol_cm3=vol, ratio=vol / vol_r3, pad_g=3.0 * vol / vol_r3, honey_g=(15 * vol / vol_r3, 25 * vol / vol_r3))
json.dump(N, open(os.path.join(HERE, "cart_calc.json"), "w"), indent=1, default=str)
