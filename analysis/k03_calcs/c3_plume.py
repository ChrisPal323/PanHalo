"""Thermal plume above a 28-30 cm pan: VDI/Skistad, Heskestad, MTT, Hemeon; convective power estimate; tilt mode."""
import math
from props import *

Ta = 25.0
rho_a = rho_air(Ta)
T_a = Ta + 273.15


def nat_conv_plate_up(D, Ts, Ta=25.0):
    """Hot plate facing up, L = A/P = D/4. Returns h, Q."""
    Tf = 0.5 * (Ts + Ta)
    L = D / 4
    nu, k = nu_air(Tf), k_air(Tf)
    alpha = k / (rho_air(Tf) * CP_AIR)
    beta = 1 / (Tf + 273.15)
    Ra = G * beta * (Ts - Ta) * L ** 3 / (nu * alpha)
    Nu = 0.54 * Ra ** 0.25 if Ra < 1e7 else 0.15 * Ra ** (1 / 3)
    h = Nu * k / L
    A = math.pi * D ** 2 / 4
    return Ra, Nu, h, h * A * (Ts - Ta)


print("=== Natural convection from an open hot pan (dry), D=0.28 m ===")
for Ts in (180, 200, 230, 260, 300):
    Ra, Nu, h, Q = nat_conv_plate_up(0.28, Ts)
    print(f"Ts={Ts}C Ra={Ra:.2e} Nu={Nu:.1f} h={h:.1f} W/m2K Qconv={Q:.0f} W")

print("\n=== Buoyancy flux equivalents ===")
B_perW = G / (rho_a * CP_AIR * T_a)
print(f"B per W sensible = {B_perW:.3e} m4/s3 per W")
for mv in (0.1e-3, 0.3e-3, 0.5e-3, 1.0e-3):
    Vv = mv / M_H2O * R_U * 373.15 / P_ATM
    rho_v = P_ATM * M_H2O / (R_U * 373.15)
    B = G * Vv * (rho_a - rho_v) / rho_a
    print(f"steam {mv*1e3:.1f} g/s: volume {Vv*1e3:.2f} L/s at 100C, B={B:.2e} -> equivalent sensible {B/B_perW:.0f} W")


def q_vdi(Qc, z, D, k=0.005, z0f=1.7):
    return k * Qc ** (1 / 3) * (z + z0f * D) ** (5 / 3)


def heskestad(Qc_W, z, D, chi_c=1.0):
    Qc = Qc_W / 1000.0
    Q = Qc / chi_c
    z0 = -1.02 * D + 0.083 * Q ** 0.4
    zz = z - z0
    m = 0.071 * Qc ** (1 / 3) * zz ** (5 / 3) * (1 + 0.026 * Qc ** (2 / 3) * zz ** (-5 / 3))
    dT0 = 9.1 * (T_a / (G * 1.006 ** 2 * rho_a ** 2)) ** (1 / 3) * Qc ** (2 / 3) * zz ** (-5 / 3)
    u0 = 3.4 * (G / (1.006 * rho_a * T_a)) ** (1 / 3) * Qc ** (1 / 3) * zz ** (-1 / 3)
    dTm = Qc_W / (m * CP_AIR)
    V = m / rho_air(Ta + dTm)
    return z0, m, V, dT0, u0, dTm


def mtt(Qc, z, D, alpha=0.13, z0f=1.7):
    B = B_perW * Qc
    C = (6 * alpha / 5) * (9 * alpha / 10) ** (1 / 3) * math.pi ** (2 / 3)
    return C, C * B ** (1 / 3) * (z + z0f * D) ** (5 / 3)


def hemeon_low_canopy(Df_m, dT_K):
    Df = Df_m / 0.3048
    dtF = dT_K * 1.8
    cfm = 4.7 * Df ** 2.33 * dtF ** 0.42
    return cfm * 0.47195e-3


print("\nMTT coefficient C for alpha=0.10,0.13,0.15:", [round(mtt(1, 1, 0, a)[0], 4) for a in (0.10, 0.13, 0.15)])
print("Skistad 0.005 in B-form: C =", 0.005 / B_perW ** (1 / 3))
print("Heskestad 0.071 in B-form: C =", 0.071 / rho_a / (B_perW * 1000) ** (1 / 3))

D = 0.28
print(f"\n=== Plume volume flow (L/s), D={D} m ===")
print("Qc[W]  z[m] | VDI(1.7D) VDI(1.26D) | Heskestad V  dT0  u0  dTmean | VDI dTmean")
for Qc in (150, 250, 400, 700, 1000, 1500, 2500):
    for z in (0.05, 0.10, 0.15, 0.20, 0.30):
        v1 = q_vdi(Qc, z, D)
        v2 = q_vdi(Qc, z, D, z0f=1.26)
        z0, m, V, dT0, u0, dTm = heskestad(Qc, z, D)
        dT_vdi = Qc / (rho_a * CP_AIR * v1)
        print(f"{Qc:5d} {z:5.2f} | {v1*1e3:6.1f} {v2*1e3:6.1f} | {V*1e3:6.1f} {dT0:6.0f} {u0:5.2f} {dTm:6.0f} | {dT_vdi:5.0f}")
    print()

print("=== D = 0.30 m, selected ===")
for Qc in (250, 1000, 2500):
    for z in (0.05, 0.15, 0.30):
        v1 = q_vdi(Qc, z, 0.30)
        z0, m, V, dT0, u0, dTm = heskestad(Qc, z, 0.30)
        print(f"Qc={Qc} z={z}: VDI {v1*1e3:.1f} L/s ; Heskestad {V*1e3:.1f} L/s")

print("\n=== Hemeon low canopy (Q = 4.7 Df^2.33 dt^0.42 cfm) ===")
for Df in (0.28, 0.30, 0.40, 0.58):
    for Ts in (200, 230, 260):
        q = hemeon_low_canopy(Df, Ts - 25)
        print(f"Df={Df} m Ts={Ts}C: {q*1e3:.1f} L/s ({q/0.47195e-3:.0f} cfm)")

print("\n=== ACGIH canopy Q = 1.4 P H V ===")
P = math.pi * 0.28
for H in (0.05, 0.10, 0.15, 0.30, 0.60):
    for V in (0.25, 0.5):
        print(f"H={H} V={V}: Q={1.4*P*H*V*1e3:.0f} L/s ({1.4*P*H*V/0.47195e-3:.0f} cfm)")

print("\n=== DallaValle centreline velocity for unflanged opening v = Q/(10x^2 + A) ===")
for Q in (5e-3, 7.5e-3):
    A = math.pi * 0.05 ** 2
    for x in (0.0, 0.025, 0.05, 0.10, 0.15):
        print(f"Q={Q*1e3} L/s A={A*1e4:.1f} cm2 x={x*1e3:.0f} mm: v={Q/(10*x*x+A):.3f} m/s")

print("\n=== Tilt mode: open crescent area and required flow ===")
R = 0.14
for hmax in (0.02, 0.03, 0.04, 0.06, 0.08):
    A = math.pi * R * hmax   # integral of h(theta)=hmax(1-cos)/2 over circumference
    gp = G * (rho_a - rho_air(90)) / rho_a
    v_b = math.sqrt(gp * hmax)
    print(f"tilt {hmax*1e3:.0f} mm: open area {A*1e4:.0f} cm2 ; sqrt(g'h)={v_b:.2f} m/s ; Q for mean inflow 0.3/0.5 m/s = {0.3*A*1e3:.1f}/{0.5*A*1e3:.1f} L/s ; mean inflow at 7.5 L/s = {7.5e-3/A:.2f} m/s")

print("\n=== Air-curtain deflection modulus (Hayes-Stoecker) for an 'air wall' concept ===")
for H in (0.06, 0.10, 0.15):
    for Dm in (0.15, 0.3, 0.5):
        drho = rho_a - rho_air(100)
        J = Dm * G * H ** 2 * drho  # rho b u^2 per unit width
        for b in (0.003,):
            u = math.sqrt(J / (rho_a * b))
            q = u * b * math.pi * 0.30
            print(f"H={H} Dm={Dm}: momentum {J*1e3:.2f} mN/m -> b=3mm u={u:.2f} m/s curtain flow={q*1e3:.1f} L/s (perimeter 0.94 m)")

print("\n=== Push-pull tank guide: 75 cfm/ft2 exhaust; lateral slot 50-150 cfm/ft2 ===")
A = math.pi * 0.14 ** 2
for c in (50, 75, 100, 150):
    print(f"{c} cfm/ft2 -> {c*0.47195e-3/0.092903*A*1e3:.1f} L/s for {A*1e4:.0f} cm2 pan")

print("\n=== Gas-burner external plume temperature at lid top ===")
for Pin_kW, eff in ((1.2, 0.45), (2.0, 0.40), (2.6, 0.40), (3.5, 0.38), (4.4, 0.35)):
    Qc = Pin_kW * 1000 * (1 - eff) * 0.85
    for z in (0.10, 0.15, 0.20):
        v1 = q_vdi(Qc, z, 0.30)
        z0, m, V, dT0, u0, dTm = heskestad(Qc, z, 0.30)
        dT_v = Qc / (rho_a * CP_AIR * v1)
        print(f"burner {Pin_kW} kW eff {eff}: Qc={Qc:.0f} W z={z}: VDI flow {v1*1e3:.1f} L/s mean dT {dT_v:.0f} K ; Heskestad flow {V*1e3:.1f} L/s mean dT {dTm:.0f} K, centreline dT {dT0:.0f} K")
    print()
