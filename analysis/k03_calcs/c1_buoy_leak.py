"""Buoyancy head, stack flow, leak areas, make-up split, dome under-pressure."""
import math
from props import *

print("=== Air properties ===")
for T in (25, 40, 60, 70, 80, 100, 120, 150, 200, 230):
    print(f"T={T:4d}C rho={rho_air(T):.3f} mu={mu_air(T)*1e5:.3f}e-5 nu={nu_air(T)*1e5:.3f}e-5 k={k_air(T):.4f}")

print("\n=== Buoyancy head across dome rise H (Pa) ===")
Ta = 25.0
for H in (0.055, 0.065, 0.115):
    for Ti in (80, 100, 120, 150):
        for xv in (0.0, 0.15, 0.30):
            dp = G * H * (rho_air(Ta) - rho_mix(Ti, xv))
            print(f"H={H*1e3:5.0f}mm Ti={Ti:3d}C xv={xv:.2f}: drho={rho_air(Ta)-rho_mix(Ti,xv):.3f} dp_b={dp:.3f} Pa  v=sqrt(2dp/rho)={math.sqrt(2*dp/rho_air(Ta)):.2f} m/s")

print("\n=== Inward velocity vs dome under-pressure (ideal and with Cd) ===")
for dp in (0.2, 0.5, 1, 2, 3, 5, 8, 10, 15, 20):
    v = math.sqrt(2 * dp / rho_air(25))
    print(f"dp={dp:5.1f} Pa  v_ideal={v:.2f} m/s  v_mean(Cd0.62)={0.62*v:.2f} m/s")

print("\n=== Fan-off stack flow through two-level openings ===")
# hot gas leaves at top (air-wash path), cold enters at rim
for Ti in (80, 100, 120):
    for (CdAt, CdAb) in ((9.6e-4, 0.65e-4), (9.6e-4, 1.95e-4), (9.6e-4, 3.9e-4), (9.6e-4, 6.5e-4)):
        H = 0.065
        dp = G * H * (rho_air(Ta) - rho_air(Ti))
        # dp split: dp = dp_t + dp_b ; m = CdAt*sqrt(2 rho_i dp_t) = CdAb*sqrt(2 rho_a dp_b)
        ri, ra = rho_air(Ti), rho_air(Ta)
        # mass flow
        m = math.sqrt(2 * dp / (1 / (ri * CdAt ** 2) + 1 / (ra * CdAb ** 2)))
        print(f"Ti={Ti}C CdA_top={CdAt*1e4:.1f}cm2 CdA_rim={CdAb*1e4:.2f}cm2 dp={dp:.3f}Pa m={m*1e3:.3f} g/s  Q_out(hot)={m/ri*1e3:.3f} L/s")

print("\n=== Rim gap: laminar + inertial model, per metre and for 0.88 m rim ===")
def rim_gap_flow(h, L, dp, T=25.0, K=1.5):
    mu, rho = mu_air(T), rho_air(T)
    a = K * 0.5 * rho
    b = 12 * mu * L / h ** 2
    v = (-b + math.sqrt(b * b + 4 * a * dp)) / (2 * a)
    return v
for h in (0.1e-3, 0.2e-3, 0.3e-3, 0.5e-3, 0.75e-3, 1.0e-3, 2.0e-3):
    for dp in (2, 5, 8, 15):
        v = rim_gap_flow(h, 5e-3, dp)
        print(f"h={h*1e3:.2f}mm L=5mm dp={dp:2d}Pa v={v:.2f} m/s q={v*h*1e3:.3f} L/s/m  Q(0.88m)={v*h*0.88*1e3:.3f} L/s  Re_h={v*2*h/nu_air(25):.0f}")

print("\n=== Leak-area scenarios ===")
C = math.pi * 0.28
print("circumference 280 mm rim:", C)
scen = {
 'A best: soft silicone lip on flat rim': 0.5e-4,
 'B nominal: silicone lip, 2 small spouts or 0.2 mm waviness': 2.0e-4,
 'C hard: glass/steel on rim, 0.5 mm mean gap': C * 0.5e-3,
 'CFD default 0.75 mm uniform': C * 0.75e-3,
 'D worst: cast-iron spouts + lid tilted by handle (3 mm x 1/3 circ)': 2 * 0.9e-4 + 0.5 * 3e-3 * C / 3,
}
for k, v in scen.items():
    print(f"{k}: {v*1e4:.2f} cm2")

print("\n=== Make-up split and dome under-pressure ===")
# air-wash path: dp = K_aw * 0.5 rho U0^2, U0 = Q_aw/(2 pi r0 b)
# rim: Q = Cd*A*sqrt(2 dp/rho)
def split(Q_in, r0, b, K_aw, A_rim, Cd_rim=0.65, T=25.0):
    rho = rho_air(T)
    A_slot = 2 * math.pi * r0 * b
    CdA_aw = A_slot / math.sqrt(K_aw)
    CdA_r = Cd_rim * A_rim
    v = Q_in / (CdA_aw + CdA_r)
    dp = 0.5 * rho * v * v
    Q_aw = CdA_aw * v
    Q_r = CdA_r * v
    U0 = Q_aw / A_slot
    return dp, Q_aw, Q_r, U0
for r0 in (0.064, 0.072):
    for b in (0.003, 0.004, 0.005, 0.006):
        for A_rim in (0.5e-4, 2e-4, 4.4e-4, 6.6e-4, 10e-4):
            row = []
            for Qin in (2.6e-3, 4.3e-3, 6.4e-3):
                dp, Qaw, Qr, U0 = split(Qin, r0, b, 2.0, A_rim)
                row.append(f"Qin={Qin*1e3:.1f}: dp={dp:5.1f}Pa Qaw={Qaw*1e3:.2f} U0={U0:.2f} rim={100*Qr/Qin:4.1f}%")
            print(f"r0={r0*1e3:.0f} b={b*1e3:.0f}mm A_rim={A_rim*1e4:4.1f}cm2 | " + " | ".join(row))
        print()
