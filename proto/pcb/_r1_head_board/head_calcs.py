#!/usr/bin/env python3
"""PanHalo P1 head board (M-E01), revision B: the design calculations behind DESIGN.md.

Run:  python3 head_calcs.py        (plain Python 3, no packages)

Every input is listed at the top with its source tag:
  [DS-recalled]  a datasheet value recalled from memory, not read in this workspace (UNCONFIRMED)
  [arch]         docs/P1_architecture.md
  [R2]           research/R2_bought_parts.md
  [est.]         an estimate made here
All results are estimates.
"""
import math

T0 = 273.15

# ---------------------------------------------------------------- inputs
CELL_V = (3.0, 3.3, 3.7, 4.2)          # cell range used for checks [arch 5.10]
I_HIGH = 3.09                          # A from the cell, High at the 8 W cap, 3.3 V cell [arch 5.5]
I_MED = 2.13                           # A, Medium clean filter, 3.3 V cell [arch 5.5]
I_MED_DUE = 2.95                       # A, Medium filter due, 3.3 V cell [arch 5.5]
I_FAULT_BOOST = 6.0                    # A, boost current limit seen from the cell (est.) [arch 5.4]

# BQ24075 constants [DS-recalled, K08 audit "MED"]
K_ISET = 890.0      # A*ohm: I_CHG = K_ISET / R_ISET
K_ILIM = 1550.0     # A*ohm: I_IN = K_ILIM / R_ILIM
K_TMR = 48.0        # s per kohm: t_PRECHG = K_TMR * R_TMR; t_FASTCHG = 10 * t_PRECHG
I_TS = 75e-6        # A sourced by TS
V_TS_HOT, V_TS_COLD = 0.30, 2.10    # V: TS window limits

# chosen values
R_ISET1 = 1000.0    # rev B2: one fixed ISET resistor (R12); the switched second one is gone
I_USB500 = 0.475    # A, input limit in USB500 mode (450-500 mA [DS-recalled])
I_SYS_TYP = 0.06    # A drawn from VSYS by the 3.3 V converter at 80 mA out (est.)
R_ILIM = 1200.0
R_TMR = 68e3                  # rev B: 9.1 h, so a 0.5 A charge of a 3 Ah cell finishes before the timer
NTC_TS_R25, NTC_TS_B = 10e3, 3950.0      # board thermistor TH1 under the pack
PROBE_R25, PROBE_B = 100e3, 3950.0       # BP-04 probes [R2]
R_PU_EXH, R_PU_CELL = 47e3, 100e3        # NTC pull-ups to +3V3 [arch 5.6]
V3 = 3.30
ADC_MAX = 2.45                           # V: top of the ESP32-C3 ADC's calibrated range at 11 dB [DS-recalled]

# path resistances (est., at 3.3-3.7 V gate drive, 25-50 C)
R_PATH = {
    "battery plug and header J1 (two contacts, est.)": 0.006,
    "fuse F1, Littelfuse 0466005 (cold, est. 10-15)": 0.012,
    "Q2 CSD17581Q3AT at Vgs 3.0-3.7 V (est.)": 0.005,
    "Q1 CSD25402Q3A at Vgs -2.7 to -3.4 V (est. 9-13)": 0.011,
    "copper incl. the ground return (section 6b)": 0.006,
}
R_CELL_PACK = 0.035      # cell and pack protection [arch 5.5]
R_CABLE_GND = 0.0165     # two 24 AWG wires of 150 mm plus XH contacts, in parallel (est.)


def ntc_r(r25, b, t_c):
    return r25 * math.exp(b * (1.0 / (t_c + T0) - 1.0 / (25.0 + T0)))


def ntc_t(r25, b, r):
    return 1.0 / (1.0 / (25.0 + T0) + math.log(r / r25) / b) - T0


def ipc2221_width_mm(i_a, dt_k=10.0, oz=1.0, k=0.048):
    """IPC-2221 external-layer track width (mm) for current i_a and rise dt_k."""
    area_mil2 = (i_a / (k * dt_k ** 0.44)) ** (1.0 / 0.725)
    th_mil = 1.378 * oz
    return area_mil2 / th_mil * 0.0254


def section(t):
    print("\n" + t + "\n" + "-" * len(t))


section("1. Charger BQ24075 set-points")
i_hi = K_ISET / R_ISET1
i_lo = I_USB500 - I_SYS_TYP
print(f"charge current set by ISET:            {i_hi:.3f} A   (R_ISET {R_ISET1:.0f} ohm), reached with ILIM_HI on")
print(f"charge current with ILIM_HI off (USB500 input limit, the default): about {i_lo:.2f} A "
      f"({I_USB500:.3f} A in minus about {I_SYS_TYP:.2f} A for the board)")
print(f"input limit, ILIM mode (EN2=1, EN1=0): {K_ILIM / R_ILIM:.2f} A   (R_ILIM {R_ILIM:.0f} ohm)")
print("input limit, default (EN2=0, EN1=1):   0.50 A class (USB500)  [DS-recalled truth table]")
t_pre = K_TMR * R_TMR / 1e3
print(f"safety timers: precharge {t_pre / 60:.0f} min, fast charge {10 * t_pre / 3600:.1f} h (R_TMR {R_TMR / 1e3:.0f} k)")
for vb in (5.0, 5.25):
    for vbat in (3.0, 3.6, 4.0):
        print(f"  linear loss at VBUS {vb} V, cell {vbat} V: 1.0 A -> {(vb - vbat) * i_hi:.2f} W, "
              f"0.5 A -> {(vb - vbat) * i_lo:.2f} W")
r_hot, r_cold = V_TS_HOT / I_TS, V_TS_COLD / I_TS
print(f"TS window with a 10 k B{NTC_TS_B:.0f} NTC: hot trip at R = {r_hot:.0f} ohm -> "
      f"{ntc_t(NTC_TS_R25, NTC_TS_B, r_hot):.1f} C; cold trip at R = {r_cold:.0f} ohm -> "
      f"{ntc_t(NTC_TS_R25, NTC_TS_B, r_cold):.1f} C")
for b in (3380.0, 3435.0, 3950.0, 4250.0):
    print(f"   (for comparison, B {b:.0f}: {ntc_t(NTC_TS_R25, b, r_cold):.1f} to {ntc_t(NTC_TS_R25, b, r_hot):.1f} C)")
print(f"TS at 25 C: {I_TS * NTC_TS_R25:.2f} V")

section("2. Probe dividers (100K B3950) at the ESP32-C3 ADC")
for name, rpu, temps in (("NTC_EXH, 47 k to +3V3 (exhaust)", R_PU_EXH, (19, 25, 45, 50, 72, 85, 110, 120, 150)),
                         ("NTC_CELL, 100 k to +3V3 (cell)", R_PU_CELL, (0, 5, 25, 38, 43, 52, 55, 60))):
    print(name)
    for t in temps:
        r = ntc_r(PROBE_R25, PROBE_B, t)
        v = V3 * r / (r + rpu)
        flag = "  (above the ADC's calibrated range: reads as cold/open)" if v > ADC_MAX else ""
        print(f"   {t:4.0f} C  R {r / 1e3:7.2f} k  V {v:5.3f}{flag}")
    i_max = V3 / rpu
    print(f"   divider current at most {i_max * 1e6:.0f} uA (probe shorted); open probe reads {V3:.2f} V")

section("3. Ground offset in the exhaust reading while the fan runs (issue for the lead)")
for i in (I_MED, I_HIGH):
    dv = i * R_CABLE_GND
    for t in (72.0, 150.0):
        r = ntc_r(PROBE_R25, PROBE_B, t)
        v = V3 * r / (r + R_PU_EXH) + dv
        r_seen = v * R_PU_EXH / (V3 - v)
        print(f"   cell current {i:.2f} A -> cable GND drop {dv * 1e3:4.1f} mV: a true {t:.0f} C reads "
              f"{ntc_t(PROBE_R25, PROBE_B, r_seen):6.1f} C")

section("4. Battery voltage divider (100 k / 100 k)")
for v in CELL_V:
    print(f"   cell {v:.2f} V -> ADC {v / 2:.3f} V; divider current {v / 200e3 * 1e6:.1f} uA")

section("5. Series path, battery plug to cable pins 1-2 (High at the 8 W cap)")
r_tot = sum(R_PATH.values())
for k, v in R_PATH.items():
    print(f"   {k:48s} {v * 1e3:5.1f} mOhm -> {I_HIGH ** 2 * v * 1e3:5.0f} mW at {I_HIGH} A")
print(f"   total {r_tot * 1e3:.1f} mOhm (architecture limit 35, target 22) -> {I_HIGH ** 2 * r_tot:.2f} W at High, "
      f"{I_MED ** 2 * r_tot:.2f} W at Medium, {I_MED_DUE ** 2 * r_tot:.2f} W at Medium with the filter due")
print(f"   cell and pack ({R_CELL_PACK * 1e3:.0f} mOhm): {I_HIGH ** 2 * R_CELL_PACK:.2f} W at High")
print(f"   voltage drop on the board path at High: {I_HIGH * r_tot * 1e3:.0f} mV")

section("6. Copper width for the battery path (IPC-2221, outer layer, 1 oz)")
for i in (I_MED, I_HIGH, 5.0, I_FAULT_BOOST):
    print(f"   {i:4.2f} A: {ipc2221_width_mm(i, 10):.2f} mm for 10 K rise, {ipc2221_width_mm(i, 20):.2f} mm for 20 K")
print("   chosen (rev B, 4 layers): copper areas (pours) 2.4-4.7 mm wide for BAT_RAW_P, BAT_P, VBAT_SW and "
      "BAT_RAW_N; the return through the solid ground plane In1 and both outer ground pours")

section("6b. Copper resistance of the battery path as laid out (rev B; 1 oz outer 35 um, 0.5 oz inner 17.5 um)")
RHO = 1.72e-8
def r_strip(l_mm, w_mm, t_um):
    return RHO * l_mm * 1e-3 / (w_mm * 1e-3 * t_um * 1e-6)
segs = [("BAT_RAW_P, J1 pin 1 to F1 (bottom, 2.6 x 12 mm)", r_strip(12, 2.6, 35)),
        ("BAT_P, F1 to Q1's sources (bottom, 4 x 4 mm)", r_strip(4, 4, 35)),
        ("VBAT_SW, Q1's drain to J2 pins 1-2 (bottom 4.7 mm and top 4.5 mm in parallel, 8 mm)",
         1 / (1 / r_strip(8, 4.7, 35) + 1 / r_strip(8, 4.5, 35))),
        ("BAT_RAW_N, J1 pin 2 to Q2's drain (top, 3.5 x 6 mm)", r_strip(6, 3.5, 35)),
        ("GND return, J2 pins 3-4 to Q2 (In1 10 x 18 mm, outer pours in parallel, est.)",
         1 / (1 / r_strip(18, 10, 17.5) + 1 / r_strip(18, 6, 35))),
        ("Q2's four source vias (0.3 mm drill, 1.6 mm, 20 um plating)", RHO * 1.6e-3 / (math.pi * 0.3e-3 * 20e-6) / 4)]
for name, r in segs:
    print(f"   {name:86s} {r * 1e3:5.2f} mOhm")
print(f"   total copper {sum(r for _, r in segs) * 1e3:.1f} mOhm (R_PATH uses 6)")

section("7. Q1 battery-rail switch: gate drive and soft start")
R_PU_Q1, R_G_Q1, C_GD_Q1 = 100e3, 10e3, 47e-9
for v in CELL_V:
    vgs = -v * R_PU_Q1 / (R_PU_Q1 + R_G_Q1)
    print(f"   cell {v:.1f} V: final Vgs {vgs:.2f} V")
v = 3.7
vth_thev = v * R_G_Q1 / (R_PU_Q1 + R_G_Q1)
r_thev = R_PU_Q1 * R_G_Q1 / (R_PU_Q1 + R_G_Q1)
v_plateau = v - 1.3          # gate voltage on the Miller plateau, |Vgs| about 1.3 V (est.)
i_g = (v_plateau - vth_thev) / r_thev
slew = i_g / C_GD_Q1
print(f"   at 3.7 V: Miller current {i_g * 1e3:.2f} mA -> VBAT_SW slew {slew / 1e3:.1f} V/ms, "
      f"ramp {v / slew * 1e3:.2f} ms")
for c in (47e-6, 100e-6, 220e-6):
    print(f"   inrush into {c * 1e6:.0f} uF on the power board: {c * slew:.2f} A")
print(f"   turn-off time constant {R_PU_Q1 * (C_GD_Q1 + 2e-9) * 1e3:.1f} ms (the boost stops at the same moment, "
      "so Q1 carries no current while it turns off)")
print(f"   drive current while on: {3.7 / (R_PU_Q1 + R_G_Q1) * 1e6:.0f} uA; while off: 0")

section("8. +3V3_SW switch Q4 (AO3401A) soft start")
R_PU_Q4, R_G_Q4, C_GD_Q4 = 100e3, 10e3, 47e-9
vgs = -V3 * R_PU_Q4 / (R_PU_Q4 + R_G_Q4)
r_thev = R_PU_Q4 * R_G_Q4 / (R_PU_Q4 + R_G_Q4)
i_g = (V3 - 1.0 - V3 * R_G_Q4 / (R_PU_Q4 + R_G_Q4)) / r_thev
print(f"   final Vgs {vgs:.2f} V; slew {i_g / C_GD_Q4 / 1e3:.1f} V/ms; inrush into 10 uF "
      f"{10e-6 * i_g / C_GD_Q4 * 1e3:.0f} mA")

section("9. FAN_EN net levels")
R_SER, R_PD_HEAD, R_PD_PWR = 1e3, 100e3, 100e3
r_pd = R_PD_HEAD * R_PD_PWR / (R_PD_HEAD + R_PD_PWR)
print(f"   MCU high: {V3 * r_pd / (r_pd + R_SER):.2f} V on the net (both 100 k pull-downs fitted); "
      f"{V3 * R_PD_HEAD / (R_PD_HEAD + R_SER):.2f} V with the power board unplugged")
print(f"   MCU high against an interlock FET: {V3 / R_SER * 1e3:.1f} mA from the pin")
print("   MCU erased, in reset or download mode: pin high-impedance -> net 0 V (pull-downs)")
print(f"   Q_USB gate from VBUS (10 k / 22 k): {5.0 * 22 / 32:.2f} V at 5 V, {20.0 * 22 / 32:.1f} V with a 20 V fault "
      "(2N7002 is rated +-20 V)")

section("10. I2C rise time (4.7 k pull-ups)")
for name, c in (("head side (module, AW9523B, 2N7002 drains, traces)", 40e-12),
                ("cable side (2N7002 sources, 150 mm cable, power-board chips)", 80e-12)):
    print(f"   {name}: {0.8473 * 4.7e3 * c * 1e9:.0f} ns (standard mode limit 1000 ns, fast mode 300 ns)")

section("11. Light ring (AW9523B constant-current LED mode)")
I_MAX_AW = 37e-3   # A per port at ISEL = full [DS-recalled]
for isel, f in (("1/1", 1.0), ("3/4", 0.75), ("1/2", 0.5), ("1/4", 0.25)):
    print(f"   ISEL {isel}: full scale {I_MAX_AW * f * 1e3:.2f} mA, step {I_MAX_AW * f / 256 * 1e6:.0f} uA")
print("   chosen: ISEL 1/2 (18.5 mA full scale): a white channel (4 LEDs in parallel) at 10 mA = DIM 138, "
      "2.5 mA per LED; amber and red (one LED each) at 2.5 mA = DIM 35")
for vf in (2.6, 2.75, 2.9, 3.0):
    print(f"   white Vf {vf:.2f} V at 2.5 mA: headroom left for the driver {V3 - vf - 2.5e-3 * 33:.2f} V "
          "(33 ohm ballast)")
for vf in (1.9, 2.0, 2.1):
    print(f"   amber/red Vf {vf:.2f} V: headroom {V3 - vf - 2.5e-3 * 68:.2f} V (68 ohm ballast)")
print("   worst power-up default (port driven low as a plain GPIO, about 25 ohm, no current control):")
for vf, r, n, what in ((3.0, 33, 4, "white channel, 4 LEDs"), (2.05, 68, 1, "amber or red LED")):
    i_led = (V3 - vf) / (r + 25 * n)
    print(f"     {what}: about {i_led * 1e3:.0f} mA per LED, {n * i_led * 1e3:.0f} mA into the port "
          "(LED ratings 20 mA or more)")
total = 12 * 2.5e-3 + 6 * 2.5e-3
print(f"   all 18 LEDs at 2.5 mA: {total * 1e3:.0f} mA, {total * V3 * 1e3:.0f} mW from +3V3")

section("11b. Charger U2 heat and junction temperature while charging (fan off)")
THETA_JA_U2 = 47.0    # C/W, VQFN-16 3 x 3 on a 4-layer board with thermal vias [DS-recalled class figure]
for vbus, vbat, i in ((5.0, 3.0, i_hi), (5.0, 3.6, i_hi), (5.0, 3.6, i_lo), (5.0, 4.0, i_hi)):
    p = (vbus - vbat) * i
    print(f"   VBUS {vbus} V, cell {vbat} V, {i:.2f} A: {p:.2f} W -> junction {THETA_JA_U2 * p:.0f} K above the head air"
          f" (thermal regulation from about 125 C [DS-recalled])")

section("11c. TPS63001 inductor and capacitors")
F_SW = 1.5e6          # Hz [DS-recalled]
L = 2.2e-6
V_OUT = 3.3
for vin in (4.9, 4.2, 3.7):
    d_i = V_OUT * (vin - V_OUT) / (vin * F_SW * L)
    print(f"   buck mode, VIN {vin} V: ripple {d_i:.2f} A peak to peak")
for vin in (3.0, 2.8):
    d_i = vin * (V_OUT - vin) / (V_OUT * F_SW * L)
    i_l = 0.45 * V_OUT / (vin * 0.88)
    print(f"   boost mode, VIN {vin} V: ripple {d_i:.2f} A; inductor current at 0.45 A out {i_l:.2f} A + "
          f"{d_i / 2:.2f} A -> SWPA4030S2R2NT rated 2.95 A (listing): margin large")
print("   output: 2 x 22 uF 0805 X5R -> about 2 x 10 uF at 3.3 V after DC bias (est.), above the 15 uF class "
      "recommendation [DS-recalled]")

section("11d. USB input")
for v in (4.0, 4.4, 5.0, 5.25, 20.0):
    print(f"   VBUS {v:5.2f} V -> Q5 gate {v * 22 / 32:5.2f} V (2N7002: on above 2.5 V worst case, rated +-20 V)")
print("   SMAJ22A: stand-off 22 V, breakdown 24.4 V min, clamp 35.5 V at 11.3 A [DS-recalled class figures]; "
      "a 20 V fault does not reach it; the BQ24075 blocks above about 6.6 V and survives 28 V [DS-recalled]")
print("   JP1 fitted (bench): VBUS -> 10 k -> ground: 0.5 mA, 2.5 mW at 5 V")

section("12. 3.3 V rail TPS63001 load budget")
loads = {"ESP32-C3 at 80 MHz, radio off (est.)": 0.025, "ESP32-C3 radio transmit peaks (if BLE used)": 0.35,
         "LED ring all on": 0.045, "AW9523B": 0.001, "dividers and pull-ups": 0.001,
         "+3V3_SW: Hall tab, INA219, LM75, tach and I2C pull-ups (est.)": 0.010}
for k, v in loads.items():
    print(f"   {k:58s} {v * 1e3:6.0f} mA")
print(f"   typical {(0.025 + 0.045 + 0.012) * 1e3:.0f} mA, peak {sum(loads.values()) * 1e3:.0f} mA; TPS63001 gives "
      "about 1 A in buck mode and about 0.8 A in boost mode from 2.4 V up [DS-recalled]: margin over 40 %")

section("13. Heat released in the head while the fan runs (adds to the cell's own)")
for name, i in (("Medium", I_MED), ("Medium, filter due", I_MED_DUE), ("High at 8 W", I_HIGH)):
    p_path = i ** 2 * r_tot
    p_cell = i ** 2 * R_CELL_PACK
    print(f"   {name:20s} board path {p_path:.2f} W, cell and pack {p_cell:.2f} W, electronics 0.11-0.18 W "
          f"-> total {p_path + p_cell + 0.11:.2f}-{p_path + p_cell + 0.18:.2f} W")

# ================================================================== revision B2 (27 Nov 2026, lead's note)
# The fan becomes Module W (Scorpion SII-2205 on a TI MCF8316A driver ON THE POWER BOARD), and on gas the
# grip head's inside air may reach about 70 C (lead's working figure until the gas study reports).

section("14. The power board's MCF8316A against the head board's FAN_PWM, FAN_TACH, FAN_EN and I2C")
ADDR = {"AW9523B LED driver (head, controller side), AD0 = AD1 = GND": 0x58,
        "INA219 fan monitor (power board) [arch 5.6]": 0x40,
        "LM75B board temperature (power board) [arch 5.6]": 0x48,
        "ADS1115 exhaust ADC (power board rev B, ADDR to VDD)": 0x49,
        "MCF8316A fan driver (power board), default [DS-recalled, R3: 0x01, UNCONFIRMED]": 0x01}
print("   I2C addresses on the one bus (the isolator joins both halves whenever +3V3_SW is on):")
for k, v in ADDR.items():
    print(f"     0x{v:02X}  {k}")
vals = list(ADDR.values())
print(f"   clash: {'NONE' if len(set(vals)) == len(vals) else 'YES'}  (0x01 lies in the I2C reserved block "
      "0x00-0x07: a bus scanner may skip it; the ESP32-C3's I2C hardware addresses it normally [recalled])")
# cable-side bus capacitance, rev B2
C_PIN = 10e-12      # per device pin, I2C class figure [DS-recalled]
c_cable_side = (4 * C_PIN            # INA219, LM75B, ADS1115, MCF8316A
                + 2 * 15e-12         # 2N7002 source and its share of the isolator (Coss class)
                + 15e-12             # 150 mm of loose 24 AWG wire to the neighbouring wires (est. 100 pF/m)
                + 25e-12)            # traces on both boards, the JST SH port of the power board (est.)
for rpu in (4.7e3, 2.2e3):
    tr = 0.8473 * rpu * c_cable_side
    print(f"   cable side with the MCF8316A: about {c_cable_side * 1e12:.0f} pF, pull-up {rpu / 1e3:.1f} k -> rise "
          f"{tr * 1e9:.0f} ns (standard mode 1000 ns: {'OK' if tr < 1e-6 else 'NO'}; fast mode 300 ns: "
          f"{'OK' if tr < 300e-9 else 'NO'})")
print("   -> the firmware runs the bus at 100 kHz (standard mode). 4.7 k stays: low-level margin through the "
      "2N7002 isolator is better with less current (below)")
BETA_2N7002 = 0.03          # A/V^2, linear-region gain of a 2N7002 (est. from its 7.5 ohm at 10 V class rating)
for vth in (1.0, 1.6, 2.1, 2.5):        # 2N7002 threshold: 1.0 min, 2.5 max [DS-recalled]
    # controller pulls its side (drain) low: the channel then sees Vgs = 3.3 V minus the cable side's own level
    rds = 1.0 / (BETA_2N7002 * (V3 - vth))
    v_low = V3 / 4.7e3 * rds + 0.10      # pull-up current through the channel, plus the ESP32's own VOL (est.)
    print(f"   2N7002 Vth {vth:.1f} V: channel about {rds:4.0f} ohm -> controller-driven low on the cable side about "
          f"{v_low:.2f} V (I2C VIL max 0.3 x 3.3 = 0.99 V)")
# FAN_PWM into the MCF8316A's SPEED pin
print("   FAN_PWM: GPIO21 push-pull 0 / 3.3 V through 470 ohm; MCF8316A SPEED as a PWM input: VIH about 1.5-2.2 V, "
      "PWM about 0.3-95 kHz [DS-recalled, UNCONFIRMED]; 25 kHz from LEDC is inside")
print(f"   GPIO21 idles HIGH while the boot ROM prints (and all the time with an erased chip): into an UNPOWERED "
      f"MCF8316A the 470 ohm alone would allow up to {(V3 - 0.6) / 470 * 1e3:.1f} mA of injection; "
      f"with 10 k on the power board {(V3 - 0.6) / 10.47e3 * 1e3:.2f} mA. FAN_EN is low then, so VM = 0 V "
      "and the motor cannot turn")
# FAN_TACH from the FG open-drain output
R_TACH_PU, R_TACH_S, C_TACH = 10e3, 1e3, 1e-9
tau_r, tau_f = (R_TACH_PU + R_TACH_S) * C_TACH, R_TACH_S * C_TACH
print(f"   FAN_TACH: FG (open drain) wired-OR with the blower's tach buffer, 10 k pull-up on the power board; "
      f"head filter 1 k + 1 nF: rise tau {tau_r * 1e6:.0f} us, fall tau {tau_f * 1e6:.0f} us")
for rpm, fgdiv in ((4300, 1), (12000, 1), (12850, 1)):
    f_e = rpm / 60 * 7                    # 7 pole pairs (14 poles) [R3]
    print(f"     {rpm:6d} rpm: electrical {f_e:6.0f} Hz -> FG (one pulse per electrical cycle, est.) half-period "
          f"{0.5e6 / f_e / fgdiv:5.0f} us; the 5-tau rise uses {5 * tau_r / (0.5 / f_e) * 100:3.0f} % of it; "
          f"firmware's 100 us debounce {'OK' if 0.5e6 / f_e > 150 else 'TOO LONG'}")
print("   FAN_EN: unchanged. It enables Q1 here and the boost on the power board; the MCF8316A has VM only while it "
      "is high (all four hardware vetoes therefore stop Module W as they stop the blower)")

section("15. Gas case: inside of the grip head at up to 70 C (lead's working figure, 27 Nov)")
T_HEAD = 70.0
RATING = [  # part, rated ambient max C, self-heating at the 8 W cap (K, est.), source
    ("U1 ESP32-C3-WROOM-02-N4 module", 85, 5, "DS-recalled; the -H4 variant is rated 105 C, same pads"),
    ("U2 BQ24075 charger (no charging above 47 C; USB system current only)", 85, 7, "DS-recalled"),
    ("U3 TPS63001 buck-boost", 85, 3, "DS-recalled"),
    ("U4 AW9523B LED driver", 85, 1, "DS-recalled"),
    ("U5 USBLC6-2SC6", 125, 0, "DS-recalled"),
    ("Q1 CSD25402Q3A, Q2 CSD17581Q3A (junction 150 C)", 150, 8, "DS-recalled; I^2 R at 3.1 A, 50 K/W on copper"),
    ("small MOSFETs AO3400A, AO3401A, 2N7002 (junction 150 C)", 150, 1, "DS-recalled"),
    ("F1 Littelfuse 0466005 (with re-rating, below)", 125, 10, "DS-recalled"),
    ("LEDs KT-0603W, KT-0603R, Everlight 19-217", 85, 1, "recalled"),
    ("X5R capacitors (CL10A105, CL21A106, CL21A226)", 85, 0, "recalled; X7R parts 125 C"),
    ("0603 thick-film resistors (full power to 70 C)", 155, 0, "recalled"),
    ("L1 Sunlord SWPA4030S2R2NT", 125, 2, "recalled"),
    ("TH1 NTC 0603 (Fenghua CMFA)", 125, 0, "listing seen 27 Nov"),
    ("J1 Kangnex 3.81 mm pluggable terminal", 105, 10, "recalled"),
    ("J2, J3 JST XH (rating includes the contacts' own rise)", 85, 8, "JST recalled; 1.55 A per contact"),
    ("J4 HRO TYPE-C-31-M-12 (no current while hot: fan blocked with USB in)", 85, 0, "recalled"),
    ("SW1-SW3 XKB TS-1187A tactile switches", 70, 0, "UNCONFIRMED: -20..70 or -25..85 C class; read it"),
]
for name, tmax, rise, src in RATING:
    t = T_HEAD + rise
    m = tmax - t
    flag = "OK" if m >= 10 else ("THIN" if m >= 0 else "OVER")
    print(f"   {name:74s} {t:5.0f} C vs {tmax:3d} C: margin {m:4.0f} K  {flag}  [{src}]")
# fuse re-rating and XH contact rise with the fan current
FUSE_RERATE_70 = 0.90       # Littelfuse thin-film chip fuse re-rating at 70 C, about 0.9 [DS-recalled, UNCONFIRMED]
I_FUSE_MAX = 5.0 * FUSE_RERATE_70 * 0.75     # 75 % operating rule on top of the re-rating
print(f"   F1 5 A at 70 C: re-rated {5.0 * FUSE_RERATE_70:.1f} A; continuous at 75 % of that {I_FUSE_MAX:.2f} A")
XH_RISE_3A = 30.0           # K at 3 A per contact, 22-24 AWG (est. from the 85 C rating with a 55 C ambient basis)
for name, p_fan in (("Module W Medium, induction (3.3 W at the wire, R3)", 3.3),
                    ("8 W cap (Module B High, or Module W High)", 8.0 / 0.89),
                    ("gas High, clean filter, 10.2 W at the wire (R3)", 10.2 / 0.89),
                    ("gas High, filter due, 13.7 W at the wire (R3)", 13.7 / 0.89)):
    v_cell = 3.3
    i_cell = p_fan / v_cell * 1.03                   # plus the path and cable losses, about 3 % (est.)
    i_pin = i_cell / 2
    t_xh = T_HEAD + XH_RISE_3A * (i_pin / 3.0) ** 2
    print(f"   {name:56s}: {i_cell:4.2f} A from a 3.3 V cell; F1 {'OK' if i_cell <= I_FUSE_MAX else 'OVER'} "
          f"({i_cell / I_FUSE_MAX * 100:3.0f} % of {I_FUSE_MAX:.2f} A); XH contacts {i_pin:.2f} A each -> about "
          f"{t_xh:.0f} C ({'OK' if t_xh <= 85 else 'OVER 85 C'}); board path {i_cell ** 2 * r_tot:.2f} W")

section("16. Cell probe and charger TS when the head is warm (USB plugged in after a gas cook)")
for t in (25, 40, 43, 47, 50, 60, 70, 80):
    r_ts = ntc_r(NTC_TS_R25, NTC_TS_B, t)
    v_ts = I_TS * r_ts
    r_p = ntc_r(PROBE_R25, PROBE_B, t)
    v_p = V3 * r_p / (r_p + R_PU_CELL)
    ts_state = "charge allowed" if V_TS_HOT < v_ts < V_TS_COLD else "SUSPENDED (hot)" if v_ts <= V_TS_HOT else "SUSPENDED (cold)"
    fw = "charge (5-43 C)" if 5 <= t <= 43 else "CE held high: waiting to charge"
    print(f"   {t:3d} C: TH1 {r_ts / 1e3:5.2f} k -> TS {v_ts:5.3f} V: {ts_state:16s} | NTC_CELL {v_p:5.3f} V "
          f"({'in the ADC range' if 0.10 < v_p < ADC_MAX else 'OUT of range'}): firmware {fw}")
dv = []
for t in (69.5, 70.5):
    r_p = ntc_r(PROBE_R25, PROBE_B, t)
    dv.append(V3 * r_p / (r_p + R_PU_CELL))
print(f"   resolution of NTC_CELL at 70 C: {abs(dv[1] - dv[0]) * 1e3:.1f} mV/K (ADC step about 0.6 mV): fine")
print("   probe shorted: 0 V (fault); probe open: 3.3 V (fault); a hot cell (0.3-0.7 V) is told apart from both")
print("   both checks block charging while warm: the charger itself above 47 C on TH1 (no firmware needed), the "
      "firmware above 43 C on the cell probe; charging starts by itself when both have cooled")
