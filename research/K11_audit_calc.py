"""K11_audit_calc.py - independent re-derivations behind the section
"Independent audit notes" of K11_regulatory.md (PanHalo V2).

Run:  python3 K11_audit_calc.py
Inputs that are recalled regulatory or datasheet values are marked MED/LOW in
the report and still need verifying; the arithmetic here is exact.
"""
import math


def section(title):
    print("\n=== " + title + " ===")


# ------------------------------------------------------------------ 1. DOE
section("1. DOE battery charger, class 2: two readings of the UEC scaling")
E_B = 10.8                                   # Wh
LIMIT = 0.1440 * E_B + 2.95
print(f"limit {LIMIT:.2f} kWh/yr; threshold charge time 7.82/0.54 = {7.82 / 0.54:.2f} h")
for name, e_in in (("linear charger", 3.0 / 0.99 * 5.0),
                   ("switching 90 %", 3.0 / 0.99 * 3.85 / 0.90)):
    for p_m in (0.05, 0.15):                 # W, maintenance draw
        e24 = e_in + p_m * (24 - 3.5)        # 24 h charge-and-maintenance energy
        for p_sb in sorted({0.05, p_m}):     # W, standby draw
            r1 = 365 * (0.54 * (e24 - E_B) + p_sb * 5.29) / 1000          # n charges/day
            r2 = 365 * (7.82 / 24 * (e24 - E_B) + p_sb * 5.29) / 1000     # t_a&m / t_cd
            print(f"{name}, maint {p_m * 1000:.0f} mW, standby {p_sb * 1000:.0f} mW: "
                  f"E24 {e24:.1f} Wh -> UEC {r2:.2f} to {r1:.2f} kWh/yr "
                  f"(margin x{LIMIT / r1:.1f} to x{LIMIT / r2:.1f})")
print(f"limit with a 4.10 V float (about 9.5 Wh): {0.1440 * 9.5 + 2.95:.2f} kWh/yr")

# ------------------------------------------------------- 2. fan-off steaming
section("2. Fan-off steam: pressure needed through different air-wash sections")
RHO = 0.598
areas = (("K11 annulus 105 mm x 3 mm", math.pi * 0.105 * 0.003),
         ("K03 slot entry 13 cm2", 13e-4),
         ("K03 annulus as drawn (r 52 / 45 mm)", math.pi * (0.052 ** 2 - 0.045 ** 2)),
         ("K03 annulus optimised (r 55 / 45 mm)", math.pi * (0.055 ** 2 - 0.045 ** 2)))
for label, a in areas:
    for mdot in (0.2, 1.0):                  # g/s
        v = mdot / 1000 / RHO / a
        print(f"{label}: {a * 1e4:.1f} cm2, {mdot} g/s -> {v:.2f} m/s, "
              f"{0.5 * RHO * (v / 0.6) ** 2:.2f} Pa")
print(f"lid lift-off, 1.0 kg on 300 mm: {9.81 / (math.pi * 0.15 ** 2):.0f} Pa")

# ------------------------------------------------ 3. knob and cell heating
section("3. Knob heating: dry convection against condensing steam")
C_KNOB = 47 * 0.95 + 40 * 1.5
A_KNOB = math.pi * 0.06 * 0.05 + math.pi * 0.03 ** 2
for h in (20, 50, 200, 1000):                # W/m2K; condensation is the high end
    tau = C_KNOB / (h * A_KNOB)
    print(f"h {h}: shell time constant {tau:.0f} s")
A_CELL = math.pi * 0.018 * 0.065
for gap_mm in (0.5, 1.5, 3.0):
    print(f"air gap {gap_mm} mm round an 18650: {gap_mm / 1000 / (0.03 * A_CELL):.1f} K/W")
C_CELL = 45.0                                # J/K
for r in (5, 15):                            # K/W, cell to shell
    tau = C_CELL * r
    for t_shell in (90, 100):
        times = [tau * math.log((t_shell - 25) / (t_shell - t)) / 60 for t in (60, 75, 80)]
        print(f"R {r} K/W (time constant {tau / 60:.1f} min), shell {t_shell} C: "
              f"60 C in {times[0]:.1f} min, 75 C in {times[1]:.1f}, 80 C in {times[2]:.1f}")
print(f"60 min = {3600 / (C_CELL * 15):.1f} to {3600 / (C_CELL * 5):.1f} time constants")
slug = math.pi * 0.9 ** 2 * 6.5 * 2.70 * 0.90
print(f"aluminium dummy cell 18 x 65 mm: {slug:.0f} J/K (cell about 45 J/K)")

# ---------------------------------------------------------------- 4. fuse
section("4. Fault power: fuse above its rating, and the cell upstream of it")
for i_fuse in (4.0, 5.0):
    for mult in (1.0, 1.35, 1.5, 2.0):
        print(f"{i_fuse:.0f} A fuse at {mult * 100:.0f} %: "
              f"{i_fuse * mult * 3.7:.1f} to {i_fuse * mult * 4.2:.1f} W")
print(f"3.03 A continuous: 75 % rule -> {3.03 / 0.75:.2f} A; "
      f"with a further 12.5 % thermal derating -> {3.03 / 0.75 / 0.875:.2f} A")
for r in (0.018, 0.030, 0.045, 0.110):       # ohm, total loop resistance
    print(f"loop {r * 1000:.0f} mOhm: matched-load power {4.2 ** 2 / (4 * r):.0f} W, "
          f"short-circuit current {4.2 / r:.0f} A")
print(f"more than 100 W is available when the loop is under {4.2 ** 2 / 400 * 1000:.0f} mOhm")

# ---------------------------------------------------- 5. charger thermistor
section("5. Charger thermistor window for a fixed-current input (4.0 k hot, 28 k cold)")


def t_at(r, b, r25=10e3):
    return 1 / (1 / 298.15 + math.log(r / r25) / b) - 273.15


def r_at(t, b, r25=10e3):
    return r25 * math.exp(b * (1 / (t + 273.15) - 1 / 298.15))


for b in (3435, 3950, 4100, 4250):
    print(f"B {b}: hot trip {t_at(4000, b):.1f} C, cold trip {t_at(28000, b):.1f} C")
r_par = 1 / (1 / 4000 - 1 / r_at(45, 3435))
print(f"B3435 with a parallel resistor for a 45 C hot trip: {r_par / 1000:.1f} k; "
      f"combined resistance can then never reach 28 k, so the cold trip is lost")

# ------------------------------------------------------------ 6. the rest
section("6. Mesh aperture, sound power, hood metrics")
for mesh, wire in ((30, 0.30), (30, 0.25), (40, 0.20)):
    pitch = 25.4 / mesh
    print(f"{mesh} mesh, {wire} mm wire: aperture {pitch - wire:.2f} mm, "
          f"open area {((pitch - wire) / pitch) ** 2 * 100:.0f} %")
print(f"hemisphere over a reflecting plane: L_W - L_p(1 m) = {10 * math.log10(2 * math.pi):.2f} dB")
Q, P, W, WL = 18.0, 120.0, 3.0, 0.2
fde = Q * P / (3600 * W) * 100
f = 2 - fde * 3.6 / 100
aec = (W * 60 * f + WL * 120) / 60000 * 365
saec = 0.55 * (W + WL) + 15.3
print(f"hood: air power {Q / 3600 * P:.2f} W, FDE {fde:.0f} %, f {f:.2f}, "
      f"AEC {aec:.2f} kWh/yr, SAEC {saec:.2f}, EEI {aec / saec * 100:.1f}")
