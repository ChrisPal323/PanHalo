"""Moisture (dew point, RH at filter, exhaust fog), dome heat balance, steam bursts, glass warm-up."""
import math
from props import *

Ta = 25.0
RH_a = 0.5
w_a = w_from_pv(RH_a * psat(Ta))
rho_a = rho_air(Ta)
print(f"ambient: pv={RH_a*psat(Ta):.0f} Pa w={w_a*1e3:.1f} g/kg dewpoint={dewpoint_from_pv(RH_a*psat(Ta)):.1f} C")

print("\n=== Dew point of dome/exhaust gas vs make-up flow (std L/s) and evaporation rate ===")
print("Qstd  mv[g/s] | w[g/kg]  pv[kPa]  Tdp[C] | RH at 55/60/65/70/80 C | vapour vol frac")
for Q in (2.0, 3.0, 4.0, 5.0, 6.0, 7.5, 10.0, 15.0):
    for mv in (0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 1.5):
        ma = rho_a * Q * 1e-3 / (1 + w_a)  # dry air kg/s
        w = w_a + mv * 1e-3 / ma
        pv = pv_from_w(w)
        tdp = dewpoint_from_pv(pv)
        rhs = [min(9.99, pv / psat(T)) for T in (55, 60, 65, 70, 80)]
        print(f"{Q:5.1f} {mv:5.2f} | {w*1e3:6.1f} {pv/1e3:6.2f} {tdp:6.1f} | " + " ".join(f"{r*100:4.0f}%" for r in rhs) + f" | {pv/P_ATM*100:4.1f}%")
    print()

print("=== Actual volumetric flow at cartridge/fan for std make-up flow ===")
for Q in (3.0, 5.0, 7.5):
    for (Tex, mv) in ((55, 0.3), (60, 0.3), (70, 0.3), (70, 1.0), (100, 0.3), (120, 0.3)):
        Vair = Q * (Tex + 273.15) / (Ta + 273.15)
        Vv = mv * 1e-3 / M_H2O * R_U * (Tex + 273.15) / P_ATM * 1e3
        print(f"Qstd={Q} Tex={Tex} mv={mv}: V_air={Vair:.2f} + V_vap={Vv:.2f} = {Vair+Vv:.2f} L/s actual ({(Vair+Vv)/Q:.2f}x)")
    print()

print("=== Exhaust fog check: does mixing line (exhaust -> room 22C/45%RH) cross saturation? ===")
Tr = 22.0
w_r = w_from_pv(0.45 * psat(Tr))
def fog(Tex, w_ex):
    worst = 0
    for i in range(1, 200):
        f = i / 200
        # mix on dry-air mass basis, enthalpy ~ linear in T (approx, ignoring vapour cp difference)
        T = Tr + f * (Tex - Tr)
        w = w_r + f * (w_ex - w_r)
        ws = w_from_pv(psat(T))
        worst = max(worst, w / ws)
    return worst
for Q in (3.0, 5.0, 7.5):
    ma = rho_a * Q * 1e-3 / (1 + w_a)
    for Tex in (50, 60, 70, 80):
        # find max mv with no fog
        lo, hi = 0.0, 5.0
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            w_ex = w_a + mid * 1e-3 / ma
            if w_ex >= w_from_pv(min(psat(Tex), 0.999 * P_ATM)):
                hi = mid
                continue
            if fog(Tex, w_ex) > 1.0:
                hi = mid
            else:
                lo = mid
        mv_sat = (w_from_pv(psat(Tex)) - w_a) * ma * 1e3
        print(f"Qstd={Q} Tex={Tex}: max evaporation without visible exhaust fog ~ {lo:.2f} g/s ; saturation in exhaust itself at {mv_sat:.2f} g/s")
    print()

print("=== Lumped dome heat balance: exhaust temperature ===")
def dome_T(Qstd, T_in=25.0, T_floor=230.0, T_wall=175.0, T_food=80.0, mv=0.3e-3, A_floor_exp=0.020, A_wall=0.044,
           A_food=0.025, h_ref=15.0, Q_glass=36.0, Q_tray=10.0, Q_rimgas=0.0, verbose=False):
    m = rho_a * Qstd * 1e-3
    h = h_ref * (Qstd / 5.0) ** 0.6
    h = max(h, 9.0)
    # glass/tray pickup scale weakly
    qg = Q_glass * (Qstd / 5.0) ** 0.4
    a = h * (A_floor_exp + A_wall + A_food) + mv * CP_VAP + m * CP_AIR
    b = h * (A_floor_exp * T_floor + A_wall * T_wall + A_food * T_food) + mv * CP_VAP * 100.0 + qg + Q_tray + Q_rimgas + m * CP_AIR * T_in
    T = b / a
    Qtot = m * CP_AIR * (T - T_in)
    return T, Qtot, h
for label, kw in (
    ("electric/induction, pan 230C, nominal", dict()),
    ("electric/induction, pan 260C, little food", dict(T_floor=260.0, T_wall=200.0, A_floor_exp=0.032, A_food=0.012)),
    ("electric, low load (pan 200C, mostly covered)", dict(T_floor=200.0, T_wall=150.0, A_floor_exp=0.012, A_food=0.033)),
    ("gas medium: make-up 60C + rim flue gas 60 W", dict(T_in=60.0, Q_rimgas=60.0, T_wall=200.0)),
    ("gas high: make-up 100C + rim flue gas 150 W", dict(T_in=100.0, Q_rimgas=150.0, T_wall=220.0)),
    ("gas high, tight rim: make-up 100C", dict(T_in=100.0, Q_rimgas=20.0, T_wall=220.0)),
):
    row = []
    for Q in (3.0, 4.0, 5.0, 6.0, 7.5, 10.0):
        T, Qt, h = dome_T(Q, **kw)
        row.append(f"{Q}:{T:5.1f}C/{Qt:4.0f}W")
    print(f"{label:55s} " + "  ".join(row))

print("\n=== Glass temperature: steady state and warm-up ===")
sig = 5.670e-8
def glass_T(G_irr, h_in, T_in_gas, h_ext=13.0, Ta=25.0, eps=0.9):
    T = 350.0
    for _ in range(200):
        emit = eps * sig * T ** 4 - eps * sig * (Ta + 273.15) ** 4 * 0  # inside emission back to cavity
        net = eps * G_irr - eps * sig * T ** 4 + eps * sig * (T_in_gas + 273.15) ** 4 * 0.0
        # inside: absorbed irradiation - own emission (cavity surfaces are hot; G_irr includes all incoming)
        Tn = (net + h_in * (T_in_gas + 273.15) + h_ext * (Ta + 273.15)) / (h_in + h_ext)
        T = 0.5 * T + 0.5 * Tn
    return T - 273.15
for Tp, Tw in ((200, 150), (230, 175), (260, 200)):
    # irradiation on glass centre region: floor view ~0.6 (half exposed at Tp, half food at 90C), walls 0.25, rest glass/basket ~ self
    Gf = 0.8 * sig * (Tp + 273.15) ** 4
    Gfood = 0.95 * sig * (90 + 273.15) ** 4
    Gw = 0.8 * sig * (Tw + 273.15) ** 4
    for frac_exp in (0.4, 1.0):
        G_irr = 0.6 * (frac_exp * Gf + (1 - frac_exp) * Gfood) + 0.25 * Gw + 0.15 * 0.9 * sig * (80 + 273.15) ** 4
        t_wash = glass_T(G_irr, 15.0, 45.0)
        t_nowash = glass_T(G_irr, 8.0, 120.0)
        print(f"pan {Tp}C exposed {frac_exp:.1f}: irradiation {G_irr:.0f} W/m2 -> glass with air-wash {t_wash:.0f} C ; without (dome gas 120C) {t_nowash:.0f} C")

print("\nGlass warm-up time to pass dew point (4 mm soda-lime, 8.4 kJ/m2K):")
C_g = 0.004 * 2500 * 840
for q_net in (600, 1000, 1500, 2000):
    for dT in (20, 25, 30):
        print(f"q_net={q_net} W/m2 dT={dT} K: t={C_g*dT/q_net:.0f} s", end=" | ")
    print()

print("\n=== Steam bursts ===")
for label, m_pan, cp, dT in (("cast iron 12in 3.5 kg", 3.5, 460, 130), ("carbon steel 1.8 kg", 1.8, 470, 130), ("tri-ply SS 1.3 kg", 1.3, 600, 130), ("nonstick Al 0.9 kg", 0.9, 900, 110)):
    E = m_pan * cp * dT
    m_evap = E / (4186 * 80 + H_FG)
    print(f"{label}: stored heat above 100C = {E/1e3:.0f} kJ -> can boil off {m_evap*1e3:.0f} g of 20C water with no burner input")
for mv in (0.5, 1, 2, 5, 10):
    V = mv * 1e-3 / M_H2O * R_U * 373.15 / P_ATM * 1e3
    print(f"steam {mv} g/s = {V:.1f} L/s at 100C")
print("Dome free volume estimate:")
Vpan = math.pi / 3 * 0.05 * (0.12 ** 2 + 0.12 * 0.14 + 0.14 ** 2)
Vdome = 0.72 * math.pi * 0.14 ** 2 * 0.065
print(f"pan frustum {Vpan*1e3:.2f} L, dome ~{Vdome*1e3:.2f} L, total {1e3*(Vpan+Vdome):.2f} L (minus food and basket ~0.6 L)")
print("Overpressure during burst (outflow through rim + reversed air-wash path):")
for mv in (1, 2, 5, 10):
    Vgen = mv * 1e-3 / M_H2O * R_U * 373.15 / P_ATM
    for Qfan in (5e-3, 7.5e-3):
        Qfan_hot = Qfan * 1.2
        excess = Vgen - Qfan_hot
        for CdA in (9.6e-4 + 1.3e-4, 9.6e-4 + 4.3e-4):
            if excess > 0:
                dp = 0.5 * 0.7 * (excess / CdA) ** 2
                print(f"mv={mv} g/s Vgen={Vgen*1e3:.1f} L/s fan={Qfan*1e3} std L/s: excess {excess*1e3:.1f} L/s through CdA={CdA*1e4:.1f} cm2 -> +{dp:.2f} Pa")
            else:
                print(f"mv={mv} g/s Vgen={Vgen*1e3:.1f} L/s fan={Qfan*1e3} std L/s: contained (make-up reduced to {-excess*1e3:.1f} L/s hot-equivalent)")
print("Lid weight pressure: 0.9 kg on 0.0616 m2 =", 0.9 * G / 0.0616, "Pa")

print("\n=== Oxygen-limited fire size supported by through-flow ===")
for Q in (3, 5, 7.5):
    mO2 = rho_a * Q * 1e-3 * 0.232
    print(f"{Q} L/s -> O2 {mO2*1e3:.2f} g/s -> up to {mO2*13.1e3:.1f} kW")

print("\n=== Semi-volatile vapour pass-through (palmitic acid, two Clausius-Clapeyron slopes) ===")
for T in (40, 50, 60, 70, 80, 100, 120):
    for dH_R in (8417.0, 12028.0):
        P = 133.3 * math.exp(-dH_R * (1 / (T + 273.15) - 1 / 426.75))
        c = P * 0.2564 / (R_U * (T + 273.15)) * 1e6
        print(f"T={T}C dH/R={dH_R:.0f}: Psat={P:.3f} Pa csat={c:.1f} mg/m3 -> at 6 L/s: {c*6e-3*60:.2f} mg/min", end=" || ")
    print()
