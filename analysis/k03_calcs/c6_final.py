"""Final consolidated numbers quoted in the report."""
import math
import numpy as np
from props import *
from c2_walljet import walljet, I1, I2, Iuc  # noqa (prints its own tables on import)

print("\n\n################ FINAL NUMBERS ################")
rho_a = rho_air(25)

print("\n=== Recommended slot family: r0=66 mm, K_aw=2.1, rim leak cases; std flows 3/5/7.5 ===")
def split(Qstd, r0, b, K_aw, A_rim, T_in=25.0):
    m = rho_a * Qstd * 1e-3
    rho = rho_air(T_in)
    A_slot = 2 * math.pi * r0 * b
    CdA_aw = A_slot / math.sqrt(K_aw)
    CdA_r = 0.65 * A_rim
    v = (m / rho) / (CdA_aw + CdA_r)
    dp = 0.5 * rho * v * v
    return dp, CdA_aw * v, CdA_r * v, CdA_aw * v / A_slot
for b in (0.003, 0.0035, 0.004, 0.005, 0.006):
    for A_rim in (0.5e-4, 2e-4, 6.6e-4, 10e-4):
        row = []
        for Q in (3.0, 5.0, 7.5):
            dp, Qaw, Qr, U0 = split(Q, 0.066, b, 2.1, A_rim)
            Ar = 9.80665 * (rho_a - rho_air(100)) / rho_a * b / U0 ** 2
            row.append(f"{Q}: dp={dp:5.1f} Qaw={Qaw*1e3:4.2f} U0={U0:4.2f} Ar_b={Ar:.4f} v_rim={0.65*math.sqrt(2*dp/rho_a):.2f}")
        print(f"b={b*1e3:.1f} A_rim={A_rim*1e4:4.1f} | " + " | ".join(row))
    print()

print("=== Wall jet for recommended slot b=3.5/4, r0=66 at Qaw from split (A_rim=2 cm2) ===")
for b in (0.0035, 0.004):
    for Q in (3.0, 5.0, 7.5):
        dp, Qaw, Qr, U0 = split(Q, 0.066, b, 2.1, 2e-4)
        U0_, o = walljet(Qaw, 0.066, b)
        s, r, z, um, y, Qj, lam = o[-1]
        dil = Qj / Qaw
        cw = min(1.0, (I1 / Iuc) / dil)
        gp = 9.80665 * (rho_a - rho_air(100)) / rho_a
        Ri = gp * cw * y / um ** 2
        # location where cw drops below 0.9 / 0.7
        s90 = s70 = None
        for row in o:
            d_ = row[5] / Qaw
            c_ = min(1.0, (I1 / Iuc) / d_)
            if row[0] > 6 * b:
                if s90 is None and c_ < 0.9:
                    s90 = row[0]
                if s70 is None and c_ < 0.7:
                    s70 = row[0]
        print(f"b={b*1e3:.1f} Qstd={Q}: Qaw={Qaw*1e3:.2f} U0={U0:.2f} dp={dp:.1f}Pa | rim: um={um:.2f} y={y*1e3:.1f}mm dil={dil:.2f} cw={cw:.2f} Ri={Ri:.4f} q_stag={0.5*1.0*um**2:.2f}Pa | cw<0.9 at s={s90*1e3:.0f}mm, cw<0.7 at s={s70*1e3:.0f}mm (path {s*1e3:.0f} mm)")

print("\n=== Smoke concentration and optical transmission inside the dome ===")
for G_mg_min in (1, 10, 30, 100):
    for Qhot in (6.0e-3,):
        c = G_mg_min / 60 / Qhot  # mg/m3
        sig = 4.0 * c / 1000  # 1/m with 4 m2/g
        print(f"G={G_mg_min} mg/min at {Qhot*1e3} L/s: c={c:.0f} mg/m3, extinction {sig:.3f} 1/m, transmission over 0.15 m = {math.exp(-sig*0.15)*100:.1f}%")
print("fan off: 100 mg/min into 5 L dome -> after 60 s:", 100 / 5, "mg/L = ", 100 / 5, "g/m3 -> transmission over 0.15 m:", math.exp(-4 * 20 * 0.15))
print("fan off: 10 mg/min into 5 L dome -> after 60 s: 2 g/m3 -> transmission:", math.exp(-4 * 2 * 0.15))

print("\n=== Number concentration and coagulation half-time in dome ===")
for N_min in (1e12, 1e13):
    N = N_min / 60 / 6.0e-3 / 1e6  # per cm3
    t = 2 / (1.0e-9 * N)
    print(f"{N_min:.0e}/min: N={N:.2e}/cm3, coag half-time ~{t:.0f} s vs residence ~0.8 s")

print("\n=== Room-level meaning: emission into 100 m3 apartment, losses 1.0/h ===")
V = 100.0
for M in (30, 100, 300, 1000):
    print(f"{M} mg PM2.5 event -> instantaneous well-mixed rise {M/V*1000:.0f} ug/m3")
print("CADR equivalent of 80% source removal: 4 x (0.8..1.0 /h x 100 m3) =", 4 * 80, "to", 4 * 100, "m3/h =", 4 * 80 / 1.699, "to", 4 * 100 / 1.699, "cfm")

print("\n=== Rim flue-gas ingestion on gas ===")
for A_rim in (0.5e-4, 2e-4, 4.4e-4, 6.6e-4):
    for dp in (3.0, 8.6, 15.0):
        for Tg in (200, 300):
            m = 0.65 * A_rim * math.sqrt(2 * rho_air(Tg) * dp)
            print(f"A_rim={A_rim*1e4:.1f} dp={dp} Tgas={Tg}: m={m*1e3:.2f} g/s heat vs 25C = {m*1050*(Tg-25):.0f} W", end=" | ")
        print()

print("\n=== Fan sound estimate L_WA = Ls + 10log(Q) + 20log(dp), LpA(1 m, hemi) = L_WA - 8 ===")
for Ls in (38, 42, 47):
    row = []
    for (Q, dp) in ((3.9e-3, 49), (6.0e-3, 92), (8.7e-3, 162), (6.0e-3, 65), (6.0e-3, 45), (4.9e-3, 62), (6.0e-3, 137), (8.7e-3, 227)):
        Lw = Ls + 10 * math.log10(Q) + 20 * math.log10(dp)
        row.append(f"{Q*1e3:.1f}L/s@{dp}Pa:{Lw-8:.0f}")
    print(f"Ls={Ls}: " + "  ".join(row))

print("\n=== Time-weighted capture ===")
for name, f_open_time, burst in (("steak 10 min, 2 x 15 s", 30 / 600, 1.5), ("burgers 10 min, 1 x 15 s", 15 / 600, 1.5), ("bacon 12 min, 3 x 15 s", 45 / 720, 1.5), ("saute/stir 8 min, stir every 30 s for 8 s", 8 / 30, 1.2), ("stir-fry continuous toss 50%", 0.5, 1.0)):
    fe = min(1.0, f_open_time * burst)
    for CE_open in (0.0, 0.6):
        cap = (1 - fe) * 0.98 + fe * CE_open
        print(f"{name}: emission share while open {fe*100:.0f}% ; CE_open={CE_open}: capture {cap*100:.0f}% ; x filter 0.85 -> PM removal {cap*85:.0f}% ; x 0.95 -> {cap*95:.0f}%")

print("\n=== Demister flooding velocity (Souders-Brown K=0.107 m/s) ===")
for T in (60, 100):
    print(f"T={T}: v_max = {0.107*math.sqrt((900-rho_air(T))/rho_air(T)):.2f} m/s")

print("\n=== Buoyancy velocity scale / mixed convection ===")
H = 0.115
for dT, Tf in ((130, 165), (100, 150)):
    beta = 1 / (Tf + 273.15)
    nu = nu_air(Tf)
    ub = math.sqrt(9.80665 * beta * dT * H)
    Gr = 9.80665 * beta * dT * H ** 3 / nu ** 2
    for u in (0.3, 0.6, 1.0):
        Re = u * H / nu
        print(f"dT={dT} Tf={Tf}: u_b={ub:.2f} m/s Gr={Gr:.2e} Ra={Gr*0.7:.2e}; u={u}: Re={Re:.0f} Gr/Re2={Gr/Re**2:.2f}")

print("\n=== Wood-stove air-wash comparison ===")
for kW in (6, 8):
    wood = kW / 0.75 / 4.1  # kg/h
    air = wood * 6.0 * 2.3  # kg/h  (stoich ~6 kg/kg at 18% MC, excess 2.3)
    Vair = air / 1.2 / 3.6  # L/s
    for share in (0.5, 0.7):
        for slot in (350e-3 * 5e-3, 400e-3 * 4e-3):
            print(f"{kW} kW stove: wood {wood:.1f} kg/h air {air:.0f} kg/h = {Vair:.1f} L/s ; air-wash share {share}: {Vair*share:.1f} L/s through {slot*1e4:.1f} cm2 -> {Vair*share*1e-3/slot:.1f} m/s (cold)")

print("\n=== Stack velocity at 12 Pa ===", math.sqrt(2 * 12 / 1.2))
