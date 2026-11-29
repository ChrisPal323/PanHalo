"""K11_calc.py - arithmetic behind K11_regulatory.md (PanHalo V2 compliance report).

Run:  python3 K11_calc.py
Every number printed here appears in the report with the same inputs.
Inputs tagged MED/LOW in the report (regulatory formulas, recalled limits) are
recalled values and must be verified; the arithmetic itself is exact.
"""
import math


def section(title):
    print("\n=== " + title + " ===")


# ---------------------------------------------------------------- A. battery
section("A. Battery energy and transport thresholds (cell limit 20 Wh)")
for name, ah, v in [
    ("18650 NMC 3.0 Ah", 3.0, 3.6),
    ("18650 NMC 3.5 Ah", 3.5, 3.6),
    ("21700 NMC 5.0 Ah", 5.0, 3.6),
    ("18650 LFP 1.6 Ah", 1.6, 3.2),
    ("26650 LFP 3.3 Ah", 3.3, 3.2),
]:
    wh = ah * v
    print(f"{name}: {wh:.1f} Wh; margin to 20 Wh limit x{20 / wh:.2f}")

# ------------------------------------------------------- B. DOE charger rule
section("B. DOE battery charger, class 2 (<=100 Wh, <4 V): UEC <= 0.1440*E + 2.95")
E_B = 10.8          # Wh, usable battery energy
AH = 3.0            # Ah
N_CHARGES = 0.54    # charges per day (recalled DOE usage profile, class 2)
T_AM = 7.82         # h/day active + maintenance
T_SB = 5.29         # h/day standby
T_CHG = 3.5         # h per full charge at about 1 A
limit = 0.1440 * E_B + 2.95
print(f"limit for {E_B} Wh: {limit:.2f} kWh/yr")
for label, e_in in (
    ("linear charger from 5 V", AH / 0.99 * 5.0),
    ("switching charger, 90 %", AH / 0.99 * 3.85 / 0.90),
):
    loss = e_in - E_B
    for p_idle in (0.05, 0.15):
        charge = 365 * N_CHARGES * loss / 1000
        maint = 365 * (T_AM - N_CHARGES * T_CHG) * p_idle / 1000
        standby = 365 * T_SB * 0.05 / 1000
        total = charge + maint + standby
        print(f"{label}: E_in {e_in:.1f} Wh, loss {loss:.1f} Wh; idle {p_idle * 1000:.0f} mW"
              f" -> {charge:.2f} + {maint:.2f} + {standby:.2f} = {total:.2f} kWh/yr"
              f" (margin x{limit / total:.1f})")

# ------------------------------------------------ C. fault power, fuse sizing
section("C. Cell current at 8 W boost and fault power through the fuse")
for vb in (3.0, 3.6, 4.2):
    print(f"V_cell {vb} V: I = 8 / (0.88 x {vb}) = {8 / (0.88 * vb):.2f} A")
for i_fuse in (3.0, 4.0, 5.0):
    print(f"fuse {i_fuse} A: {i_fuse * 3.7:.1f} W at 3.7 V, {i_fuse * 4.2:.1f} W at 4.2 V"
          "  (IEC 62368-1 lines: 15 W and 100 W)")

# --------------------------------------------------------------- D. acoustics
section("D. Sound pressure at 1 m -> sound power")
add = 10 * math.log10(2 * math.pi * 1.0 ** 2)
print(f"hemisphere over a reflecting plane: L_W = L_p + {add:.2f} dB -> 45 dBA = {45 + add:.1f} dB(A)")

# ------------------------------------------- E. EU range-hood metrics (LOW)
section("E. EU 65/2014 + 66/2014 metrics if they applied (formulas recalled, LOW)")
Q, P, W, WL = 18.0, 120.0, 3.0, 0.2     # m3/h, Pa, W, W
fde = Q * P / (3600 * W) * 100
f = 2 - fde * 3.6 / 100
aec = (W * 60 * f + WL * 120) / 60000 * 365
saec = 0.55 * (W + WL) + 15.3
print(f"FDE {fde:.1f} %, f {f:.2f}, AEC {aec:.2f} kWh/yr, SAEC {saec:.2f}, EEI {aec / saec * 100:.1f}")

# -------------------------------------------------- F. fan-off steaming case
section("F. Fan-off steaming: reverse flow through the air-wash annulus")
RHO_STEAM, H_FG = 0.598, 2257.0          # kg/m3 at 100 C, J/g
a_ann = math.pi * 0.105 * 0.003          # 105 mm diameter, 3 mm gap
print(f"annulus area {a_ann * 1e6:.0f} mm2")
for mdot in (0.2, 0.4, 1.0):             # g/s
    q = mdot / 1000 / RHO_STEAM
    v = q / a_ann
    dp = 0.5 * RHO_STEAM * (v / 0.6) ** 2
    print(f"steam {mdot} g/s: {q * 1000:.2f} L/s, {v:.2f} m/s, dp {dp:.2f} Pa, latent {mdot * H_FG:.0f} W")
print(f"lid lift-off pressure, 1.0 kg on 300 mm: {1.0 * 9.81 / (math.pi * 0.15 ** 2):.0f} Pa")
for p_cond in (100, 300, 500):
    print(f"puck base 300 J/K, 25->90 C at {p_cond} W condensing: {300 * 65 / p_cond:.0f} s")

section("G. Knob / cell thermal budget")
c_knob = 47 * 0.95 + 40 * 1.5            # J/K: 47 g cell, 40 g plastic
a_knob = math.pi * 0.06 * 0.05 + math.pi * 0.03 ** 2
print(f"thermal mass {c_knob:.0f} J/K, surface {a_knob * 1e4:.0f} cm2")
r_neck = 0.02 / (0.35 * math.pi * 0.04 * 0.002)
print(f"PPS neck resistance {r_neck:.0f} K/W -> {90 / r_neck:.2f} W at 90 K")
for h in (20, 50):                       # W/m2K in a 90 C plume
    tau = c_knob / (h * a_knob)
    t80 = tau * math.log((90 - 25) / (90 - 80))
    print(f"h {h}: initial {h * a_knob * 65:.0f} W, time constant {tau:.0f} s,"
          f" 25->80 C in {t80 / 60:.1f} min")
for q_lps in (3, 5, 7.5):
    print(f"make-up air {q_lps} L/s carries {1.2 * 1005 * q_lps / 1000:.1f} W/K")

section("H. Lock lugs, exhaust slot, suction force")
shear_area = 3 * 8 * 3                   # mm2
print(f"3 lugs 8x3 mm = {shear_area} mm2; at 30 MPa {shear_area * 30} N (x{shear_area * 30 / 100:.0f} over 100 N)")
slot = math.pi * 0.110 * 0.004
for q_lps in (3, 5, 7.5):
    print(f"slot 110 mm x 4 mm: {q_lps} L/s -> {q_lps / 1000 / slot:.1f} m/s")
print(f"suction at 15 Pa on 300 mm dome: {15 * math.pi * 0.15 ** 2:.2f} N")

# ------------------------------------------------------------------ I. budget
section("I. Stage budgets (USD, low / high)")
stages = {
    "(i) pilot": [(150, 400), (65, 4000), (350, 700), (600, 2500), (150, 400), (0, 600), (20, 100)],
    "(ii) 300 units DTC": [(1500, 3500), (1500, 4000), (0, 8000), (0, 2500), (500, 2000),
                           (300, 1200), (300, 8000), (2000, 6000), (500, 2500), (700, 3000)],
    "(iii) Kickstarter US+CA": [(12000, 25000), (3000, 6000), (1500, 3500), (0, 12000), (800, 2000),
                                (5000, 15000), (800, 2000), (3000, 10000), (10000, 20000), (500, 3000)],
    "EU/UK add-on": [(4000, 10000), (1500, 4000), (1000, 3000), (1000, 3000), (400, 1500),
                     (2000, 6000), (800, 2500), (1500, 4000)],
}
totals = {}
for name, items in stages.items():
    lo, hi = sum(i[0] for i in items), sum(i[1] for i in items)
    totals[name] = (lo, hi)
    print(f"{name}: {lo:,} to {hi:,}")
lo3, hi3 = totals["(iii) Kickstarter US+CA"]
for n in (2000, 3000, 5000):
    print(f"stage (iii) per unit at {n}: {lo3 / n:.1f} to {hi3 / n:.1f}")
path = [totals[k] for k in ("(i) pilot", "(ii) 300 units DTC", "(iii) Kickstarter US+CA")]
print(f"US/CA path total: {sum(p[0] for p in path):,} to {sum(p[1] for p in path):,}")
eu = totals["EU/UK add-on"]
print(f"with EU/UK: {sum(p[0] for p in path) + eu[0]:,} to {sum(p[1] for p in path) + eu[1]:,}")
