#!/usr/bin/env python3
"""Power board M-E02 (PanHalo P1), revision C (28 Nov 2026): the calculations behind DESIGN.md.

Revision C adds the motor driver MCF8316A (sections 15-22) and the gas case (plate up to 125 C).

    python3 calcs.py            -> prints every number and writes reports/calcs.txt

Every result is an ESTIMATE. Inputs are tagged where they come from:
  [WEB]   seen in a web search result while this board was designed (24, 27 or 28 Nov 2026)
  [R3]    proto/research/R3_fan_motor_driver.md
  [ARCH]  proto/docs/P1_architecture.md
  [R2]    proto/research/R2_bought_parts.md
  [rec]   recalled from memory (unconfirmed)
  [est]   an engineering estimate made here
"""
import math
import os

OUT = []


def p(s=""):
    OUT.append(s)
    print(s)


def hdr(s):
    p()
    p("=" * 78)
    p(s)
    p("=" * 78)


# ---------------------------------------------------------------- inputs
VOUT_NOM = 12.0
VREF = 1.204            # TPS61088 FB reference, V [WEB TI electrical table]
R_FB_TOP, R_FB_BOT = 200e3, 22e3
VOUT = VREF * (1 + R_FB_TOP / R_FB_BOT)
FSW = 500e3             # with RFREQ = 301 kOhm at 3.6 V -> 12 V [WEB]; 300 kOhm used (E24)
L = 3.3e-6              # Sunlord MWSA0603S-3R3MT [WEB DigiKey: 3.3 uH, Isat 9.5 A, DCR 22 mOhm max]
L_TOL = 0.20
DCR_MAX = 0.022
ISAT = 9.5
ETA = {"central": 0.90, "pessimistic": 0.87}   # boost efficiency at 3-8 W [est]
R_CELL = 0.035          # cell + pack protection [ARCH 5.5]
R_HEAD = 0.035          # head path: leads, terminal, Q2, F1, Q1, copper [ARCH 5.5] (target 0.022)
R_CABLE = 0.033         # 12-way XH cable, both ways [ARCH 5.5]
R_PB = 0.005            # power board copper, input side (est)
FAN_P = {               # fan electrical power at 12 V [ARCH 4.3]
    "Low clean": 3.1, "Low filter due": 4.4,
    "Medium clean": 5.7, "Medium filter due": 7.7,
    "High (8 W cap)": 8.0,
}

# ---------------------------------------------------------------- 1 output voltage
hdr("1. Boost output voltage (TPS61088, FB divider)")
p(f"VREF {VREF} V [WEB]; R_top {R_FB_TOP/1e3:.0f} k, R_bot {R_FB_BOT/1e3:.0f} k (1 %)")
p(f"VOUT = VREF x (1 + Rt/Rb) = {VOUT:.3f} V")
lo = 1.186 * (1 + R_FB_TOP * 0.99 / (R_FB_BOT * 1.01))
hi = 1.222 * (1 + R_FB_TOP * 1.01 / (R_FB_BOT * 0.99))
p(f"with VREF 1.186-1.222 V (+-1.5 %, est.) and 1 % resistors: {lo:.2f} to {hi:.2f} V "
  f"(blower rated 10.8-13.2 V [R2])")
p(f"divider current {VOUT/(R_FB_TOP+R_FB_BOT)*1e6:.0f} uA, {VOUT**2/(R_FB_TOP+R_FB_BOT)*1e3:.2f} mW")

# ---------------------------------------------------------------- 2 currents along the chain
hdr("2. Currents: cell -> head -> cable -> power board -> boost (per fan setting)")
R_TOT = R_CELL + R_HEAD + R_CABLE + R_PB


def chain(p_fan, v_oc, eta):
    """Solve I from V_oc - I*R = V_in and V_in * I * eta = P_fan."""
    pin = p_fan / eta
    disc = v_oc ** 2 - 4 * R_TOT * pin
    if disc < 0:
        return None
    i = (v_oc - math.sqrt(disc)) / (2 * R_TOT)
    return i, v_oc - i * R_TOT


p(f"series resistance cell to boost input {R_TOT*1e3:.0f} mOhm (cell {R_CELL*1e3:.0f}, head {R_HEAD*1e3:.0f}, "
  f"cable {R_CABLE*1e3:.0f}, board {R_PB*1e3:.0f})")
p(f"{'setting':22s} {'P_fan':>6s} {'cell V':>7s} {'I in':>6s} {'V board':>8s}  (eta central {ETA['central']})")
worst = 0
for name, pf in FAN_P.items():
    for voc in (4.0, 3.7, 3.5, 3.3, 3.1):
        r = chain(pf, voc, ETA["central"])
        if r:
            i, vin = r
            worst = max(worst, i)
            p(f"{name:22s} {pf:6.1f} {voc:7.2f} {i:6.2f} {vin:8.2f}")
p("Firmware limits [ARCH 5.10]: High only above 3.50 V, Low only below 3.30 V, stop 3.10 V (user) / 3.00 V.")
p("So the real worst case is High at 3.5 V and Medium filter-due at 3.3 V:")
for name, pf, voc in (("High at 3.5 V", 8.0, 3.5), ("Medium due at 3.3 V", 7.7, 3.3), ("Low due at 3.1 V", 4.4, 3.1)):
    for k, e in ETA.items():
        i, vin = chain(pf, voc, e)
        p(f"  {name:22s} eta {k:11s}: I = {i:.2f} A, V_board = {vin:.2f} V")

# eFuse-limited fault case: firmware cap failed, fan pulls the eFuse limit
I_EF_NOM = 904.5 / 1200 + 0.005        # TPS2596 ILM 1.2 kOhm, fit through [WEB] data points
I_EF_MAX = I_EF_NOM * 1.104
I_EF_MIN = I_EF_NOM * 0.896
p()
p(f"Fault case: firmware cap lost, the fan pulls the eFuse limit (max {I_EF_MAX:.3f} A at {VOUT:.2f} V = "
  f"{I_EF_MAX*VOUT:.1f} W):")
for voc in (4.2, 3.5, 3.1):
    r = chain(I_EF_MAX * VOUT, voc, ETA["pessimistic"])
    if r:
        i, vin = r
        worst = max(worst, i)
        p(f"  cell {voc:.1f} V: I = {i:.2f} A, V_board = {vin:.2f} V")
p(f"Worst input current used for copper and contacts: {worst:.2f} A (the head's 5 A fuse is the backstop)")
I_DESIGN = 4.5

# ---------------------------------------------------------------- 3 boost operating point
hdr("3. Boost: duty, inductor ripple, peak current, current limit")


def boost_point(vin, pout, eta, lval=L):
    d = 1 - vin * eta / VOUT
    iin = pout / eta / vin
    ripple = vin * d / (lval * FSW)
    return d, iin, ripple, iin + ripple / 2, iin - ripple / 2


p(f"L {L*1e6:.1f} uH (-{L_TOL*100:.0f} %), f_sw {FSW/1e3:.0f} kHz")
p(f"{'case':34s} {'D':>5s} {'I_in':>6s} {'dI p-p':>7s} {'I_pk':>6s} {'I_valley':>8s}")
cases = [("Low 3.1 W, Vin 3.6 V", 3.6, 3.1), ("Medium 5.7 W, Vin 3.4 V", 3.4, 5.7),
         ("Medium due 7.7 W, Vin 2.95 V", 2.95, 7.7), ("High 8 W, Vin 3.15 V", 3.15, 8.0),
         ("High 8 W, Vin 2.9 V", 2.9, 8.0),
         (f"eFuse max {I_EF_MAX*VOUT:.1f} W, Vin 2.75 V", 2.75, I_EF_MAX * VOUT)]
pk_worst = 0
for name, vin, po in cases:
    d, iin, rp, pk, vl = boost_point(vin, po, ETA["pessimistic"], L * (1 - L_TOL))
    pk_worst = max(pk_worst, pk)
    p(f"{name:34s} {d:5.3f} {iin:6.2f} {rp:7.2f} {pk:6.2f} {vl:8.2f}")
R_ILIM = 150e3
I_LIM_T = 1.19e6 / R_ILIM - 1.6     # FPWM (MODE = GND), E2E FAQ form of the datasheet equation [WEB]
p()
p(f"R_ILIM {R_ILIM/1e3:.0f} k: I_LIM (peak, forced PWM) = 1.19e6/R - 1.6 = {I_LIM_T:.2f} A typ, "
  f"{I_LIM_T-1.3:.2f} A min, {I_LIM_T+1.1:.2f} A max  [WEB: E2E FAQ; offsets -1.3 / +1.1 A]")
p(f"normal worst peak (8 W, 2.9 V, L -20 %) {[boost_point(2.9, 8.0, 0.87, L*0.8)][0][3]:.2f} A < min limit "
  f"{I_LIM_T-1.3:.2f} A : OK")
p(f"eFuse-max corner peak {pk_worst:.2f} A vs min limit {I_LIM_T-1.3:.2f} A: the boost may limit only in this "
  "double-fault corner (output then droops; no damage)")
p(f"inductor Isat {ISAT} A > max limit {I_LIM_T+1.1:.2f} A : OK (margin {ISAT-(I_LIM_T+1.1):.2f} A)")

# ---------------------------------------------------------------- 4 output capacitor, RHPZ, compensation
hdr("4. Output capacitor, right-half-plane zero, compensation (type II on COMP)")
C_OUT_NOM = 4 * 10e-6           # 4 x 10 uF 25 V X7R 1206
C_OUT_EFF = 4 * 4.5e-6          # about 45 % left at 12 V DC bias (1206 25 V X7R, est.)
p(f"C_out {C_OUT_NOM*1e6:.0f} uF nominal, about {C_OUT_EFF*1e6:.0f} uF effective at 12 V (est.)")
for name, vin, po in cases[2:5]:
    d, iin, rp, pk, vl = boost_point(vin, po, 0.87)
    iout = po / VOUT
    dv = iout * d / (FSW * C_OUT_EFF)
    irms = iout * math.sqrt(d / (1 - d))
    p(f"  {name:30s} output ripple {dv*1e3:5.0f} mV p-p, cap ripple current {irms:.2f} A rms")
R_SENSE = 0.08                  # internal current-sense gain, Ohm [rec, TI boost family]
G_EA = 190e-6                   # error-amplifier transconductance, S [rec]
F_C = 6e3
d_nom = 1 - 3.3 * 0.9 / VOUT
r_c = 2 * math.pi * VOUT * R_SENSE * F_C * C_OUT_EFF / ((1 - d_nom) * VREF * G_EA)
p(f"crossover target {F_C/1e3:.0f} kHz; R_C = 2 pi Vout Rsense fc Cout / ((1-D) Vref Gea) = {r_c/1e3:.1f} k "
  "-> 10 k used")
R_C = 10e3
for vin in (2.75, 3.3, 4.2):
    d = 1 - vin * 0.9 / VOUT
    fc = R_C * (1 - d) * VREF * G_EA / (2 * math.pi * VOUT * R_SENSE * C_OUT_EFF)
    for po in (3.1, 8.0, I_EF_MAX * VOUT):
        ro = VOUT ** 2 / po
        frhpz = ro * (1 - d) ** 2 / (2 * math.pi * L)
        p(f"  Vin {vin:.2f} V, P {po:4.1f} W: f_c {fc/1e3:5.1f} kHz, f_RHPZ {frhpz/1e3:6.1f} kHz, "
          f"ratio {frhpz/fc:4.1f}")
ro8 = VOUT ** 2 / 8.0
fp = 2 / (2 * math.pi * ro8 * C_OUT_EFF)
cc = ro8 * C_OUT_EFF / (2 * R_C)
p(f"load pole at 8 W {fp:.0f} Hz; C_C = Ro Cout / (2 Rc) = {cc*1e9:.1f} nF -> 22 nF used "
  f"(zero at {1/(2*math.pi*R_C*22e-9):.0f} Hz)")
p(f"C_P = 100 pF: high-frequency pole at {1/(2*math.pi*R_C*100e-12)/1e3:.0f} kHz")
p("If Rsense or Gea differ by 2x from the recalled values, f_c moves to 2.5-12 kHz; the RHPZ stays above")
p("about 34 kHz, so the phase margin stays above about 45 deg (est.).")
C_SS = 22e-9                     # 22 nF (TI suggests 47 nF for most uses [WEB]; 22 nF reuses a known part)
p(f"soft start: C_SS {C_SS*1e9:.0f} nF, I_SS 5 uA [WEB] -> t_SS = C Vref / I = {C_SS*VREF/5e-6*1e3:.1f} ms")
p(f"inrush into C_out during soft start {C_OUT_EFF*VOUT/(C_SS*VREF/5e-6)*1e3:.0f} mA (plus the fan ramp)")

# ---------------------------------------------------------------- 5 eFuse
hdr("5. eFuse TPS259621 on the 12 V fan line: current limit that holds the fan to the 8 W rule")
p("ILM data points [WEB]: 453 Ohm -> 2.01 A, 909 Ohm -> 1.01 A, 7.87 kOhm -> 0.13 A; fit I = 904.5/R + 0.005")
for r in (1100, 1200, 1300):
    i = 904.5 / r + 0.005
    p(f"  R_ILM {r} Ohm: I_LIM {i:.3f} A (+-10.4 %: {i*0.896:.3f}-{i*1.104:.3f} A) -> fan power at {VOUT:.2f} V "
      f"{i*0.896*VOUT:.1f}-{i*1.104*VOUT:.1f} W")
p(f"chosen 1.2 kOhm: lowest limit {I_EF_MIN*VOUT:.2f} W > 8.0 W cap (the firmware's cap never meets it); "
  f"highest {I_EF_MAX*VOUT:.1f} W")
p(f"fast trip (short circuit) at about 1.5 x I_LIM = {1.5*I_EF_NOM:.2f} A [WEB]")
p(f"normal loss at 8 W: I^2 R = {(8/VOUT)**2*0.089*1e3:.0f} mW (89 mOhm [WEB LCSC])")

# ---------------------------------------------------------------- 6 losses and temperatures
hdr("6. Boost losses into the plate (blower era, plate 80 / 95 / 110 C; revision C: see section 16)")
I_IN_8W = chain(8.0, 3.5, 0.9)[0]
p_ic = 0.35          # TPS61088 own loss at 8 W out (conduction ~0.09, switching ~0.08, drive/quiescent, est.)
p_l = DCR_MAX * (I_IN_8W ** 2 + (boost_point(3.15, 8.0, 0.9)[2]) ** 2 / 12)
p_ef = (8 / VOUT) ** 2 * 0.089
p_sh = (8 / VOUT) ** 2 * 0.020
p_xh = 4 * (I_IN_8W / 2) ** 2 * 0.010     # 4 contacts carrying the input current, 10 mOhm each (XH max, rec)
p_cu = I_IN_8W ** 2 * R_PB
tot = p_ic + p_l + p_ef + p_sh + p_xh + p_cu
p(f"at High (8 W) with I_in {I_IN_8W:.2f} A: IC {p_ic:.2f} W, inductor {p_l:.2f} W, eFuse {p_ef:.3f} W, "
  f"shunt {p_sh:.3f} W, XH contacts {p_xh:.2f} W, copper {p_cu:.3f} W -> {tot:.2f} W into the board/plate")
p(f"overall boost efficiency implied: {8/(8+p_ic+p_l+0.05):.3f} (0.87-0.92 used elsewhere)")
TH = {"boost junction (25 K/W to plate, 18-35)": (p_ic, 25, 35),
      "inductor body (40 K/W, est.)": (p_l, 40, 50),
      "eFuse junction (45 K/W, est.)": (p_ef, 45, 60),
      "INA219, LM75, small parts (+5 K over plate from the board's heat, est.)": (0.125, 40, 40)}
p(f"{'part':70s} {'80':>6s} {'95':>6s} {'110':>6s}  rating")
rating = {"boost junction (25 K/W to plate, 18-35)": "TPS61088-Q1 grade 1: TA 125, TJ 150 C [WEB]; commercial TJ 125",
          "inductor body (40 K/W, est.)": "125 C incl. self-heating",
          "eFuse junction (45 K/W, est.)": "TJ 125 C",
          "INA219, LM75, small parts (+5 K over plate from the board's heat, est.)": "125 C"}
for k, (pw, th, th_hot) in TH.items():
    vals = [tp + pw * th for tp in (80, 95, 110)]
    p(f"{k:70s} {vals[0]:6.0f} {vals[1]:6.0f} {vals[2]:6.0f}  {rating[k]}")
p("Note: the plate reaches 110 C only in a fan-off soak or a hot wake, when the fan restarts at Low")
p(f"(boost loss about {0.35*3.1/8:.2f} W, junction about 110 + 4 = 114 C). At High the plate is cooled by")
p("the exhaust (63 C gas at High over a 230 C pan [ARCH 4.3]); 95 C is a pessimistic plate value then.")

# ---------------------------------------------------------------- 7 copper widths
hdr("7. Copper widths (IPC-2221 outer layer, 1 oz = 35 um)")


def ipc_width_mm(i, dt):
    area_mil2 = (i / (0.048 * dt ** 0.44)) ** (1 / 0.725)
    return area_mil2 / 1.378 * 0.0254


for name, i in (("VBAT_SW / GND input, design 4.5 A", I_DESIGN), ("VBAT_SW normal worst 3.3 A", 3.3),
                ("switch node peak 7.4 A (rms about 4 A)", 4.0), ("12 V fan line 0.9 A", 0.9),
                ("signals", 0.05)):
    p(f"  {name:42s} 10 K rise: {ipc_width_mm(i, 10):5.2f} mm   20 K rise: {ipc_width_mm(i, 20):5.2f} mm")
p("Used: input VBAT_SW and GND as copper pours (top 6 mm wide or more, plus the bottom GND plane);")
p("12 V fan path 1.0 mm tracks; signals 0.2-0.25 mm.")
p(f"Vias: one 0.3 mm via (20 um plating) carries about 1 A (rec); input current {I_DESIGN} A -> 6 vias or more "
  "per layer change (pours on both layers, so few changes are needed).")

# ---------------------------------------------------------------- 8 INA219 settings for the firmware
hdr("8. INA219 settings for the firmware (U3, address 0x40)")
RSH = 0.020
cur_lsb = 50e-6
cal = int(0.04096 / (cur_lsb * RSH))
p(f"shunt {RSH*1e3:.0f} mOhm 1 %; PGA /1 (+-40 mV -> {0.04/RSH:.1f} A full scale); BRNG 16 V")
p(f"Current_LSB {cur_lsb*1e6:.0f} uA -> CAL = trunc(0.04096 / (Current_LSB x Rshunt)) = {cal} (0x{cal:04X}); "
  f"Power_LSB = 20 x Current_LSB = {20*cur_lsb*1e3:.1f} mW")
p(f"at 8 W: shunt voltage {8/VOUT*RSH*1e3:.1f} mV, current register {int(8/VOUT/cur_lsb)}, power register "
  f"{int(8/(20*cur_lsb))}")
p("Bus voltage is read at IN- = +12V_FAN (after the thermostat): 0 V with FAN_EN high = thermostat open or eFuse off.")

# ---------------------------------------------------------------- 9 signals
hdr("9. Signal networks (revision C; the tach and FG path is in section 20)")
p("PWM (spare blower, bench): Q1 2N7002 open drain on the blower's PWM wire; gate 100 Ohm series, 100 k pull-down;")
p("  FAN_PWM high = blower PWM wire low = 0 % duty (inverted); the blower's own pull-up sets the high.")
p("PWM to the motor driver: FAN_PWM through 10 k to SPEED/WAKE, 100 k to GND (section 21).")
p("PWM to the ESC fall-back: FAN_PWM through 1 k to J8 pin 1 (section 21).")
p("CART: 1 k series from the Hall output to the cable; pull-up 100 k at the head [ARCH]; no capacitor and no clamp")
p("  on CART, because a shorted capacitor or clamp would read 'cartridge present' (unsafe failure).")
p(f"Hall supply: 100 Ohm 0603 in series: {5e-6*100*1e3:.2f} mV drop at the Hall's 5 uA average (TMAG5231, est.);")
p(f"  a short in the Hall cable -> {3.3/100*1e3:.0f} mA, {3.3**2/100:.2f} W in a 0.1 W 0603 for as long as the fault lasts:")
p("  the resistor may open (safe: the tab is then unpowered and CART reads 'no cartridge'); +3V3_SW stays up.")
p("FAN_EN: 100 k pull-down here (and at the head) [ARCH]; it enables the boost, the eFuse and (through Q3) the")
p("  MCF8316A's bridge. The LM75 OS output is not used (its 80 C power-up limit would block the fan in a hot wake).")

# ---------------------------------------------------------------- 10 exhaust probe reference
hdr("10. Exhaust probe (divider at the head: 47 k to +3V3 [ARCH 5.6]), reference values")
B, R25 = 3950, 100e3
for t in (20, 25, 72, 85, 110, 120, 150):
    r = R25 * math.exp(B * (1 / (t + 273.15) - 1 / 298.15))
    v = 3.3 * r / (r + 47e3)
    p(f"  {t:4d} C: probe {r/1e3:8.2f} k, NTC_EXH {v:5.3f} V")

# ---------------------------------------------------------------- 11 ADS1115: exhaust probe read on this board
hdr("11. ADS1115 (U5, 0x49): the exhaust probe read on this board, ratiometric, against the local ground")
R_PU = 47e3          # the head's pull-up on NTC_EXH to its +3V3 [ARCH 5.6]
R_GND_CABLE = 0.016  # two cable ground wires in parallel with their four contacts (head job's estimate)
p("The fan's return current flows through the cable's two ground wires and lifts this board's ground above the")
p("head's. The probe's lower end is on this board's ground, its pull-up at the head: the head's ADC reads high.")
for i_ret in (1.0, 2.0, 3.0):
    dv = i_ret * R_GND_CABLE
    for t in (72, 150):
        r = R25 * math.exp(B * (1 / (t + 273.15) - 1 / 298.15))
        v_true = 3.3 * r / (r + R_PU)
        v_head = dv + (3.3 - dv) * r / (r + R_PU)
        r_app = R_PU * v_head / (3.3 - v_head)
        t_app = 1 / (1 / 298.15 + math.log(r_app / R25) / B) - 273.15
        p(f"  return {i_ret:.0f} A, offset {dv*1e3:4.0f} mV, exhaust {t:3d} C: head reads {t_app:6.1f} C "
          f"(error {t_app-t:+5.1f} K)")
p("On this board the ADS1115 measures AIN0 = NTC_EXH and AIN1 = +3V3_SW, both against its own ground.")
p("+3V3_SW comes from the head's +3V3 through Q4 (about 1 mV drop at 5 mA) and its own cable wire (no ground-current")
p("error on a supply wire carrying 5 mA): so V(AIN1) = 3.3 - offset and V(AIN0) = (3.3 - offset) x Rp/(Rp + 47 k).")
p("  Rp = 47 k x V0 / (V1 - V0): the offset cancels exactly; the error is the 47 k tolerance (1 %, about 0.25 K at")
p("  150 C) and the probe's own +-1 %.")
p("Resolution, PGA +-4.096 V (LSB 125 uV) for AIN1 and for AIN0 above 1 V; PGA +-1.024 V (31 uV) below 1 V;")
p("PGA +-0.256 V (7.8 uV) below 0.25 V:")
for t in (25, 72, 120, 150, 200):
    r = R25 * math.exp(B * (1 / (t + 273.15) - 1 / 298.15))
    v = 3.3 * r / (r + R_PU)
    lsb = 125e-6 if v > 1.0 else (31.25e-6 if v > 0.25 else 7.8125e-6)
    r2 = R25 * math.exp(B * (1 / (t + 1 + 273.15) - 1 / 298.15))
    dvdt = abs(3.3 * r2 / (r2 + R_PU) - v)
    p(f"  {t:4d} C: probe {r/1e3:8.2f} k, AIN0 {v:5.3f} V, {dvdt*1e3:6.2f} mV/K, resolution {lsb/dvdt*1e3:6.1f} mK")
p("AIN2 = TSTAT_A (eFuse output) through 100 k / 22 k: 12.15 V -> "
  f"{12.15*22/122:.3f} V; tells 'eFuse on, thermostat open' (TSTAT_A 12 V, +12V_FAN 0 V)")
p("  from 'eFuse off or tripped' (both 0 V). Load 0.1 mA. If +3V3_SW is off while TSTAT_A is up (it cannot be:")
p(f"  FAN_EN needs +3V3_SW), the pin's clamp would take {(12.15*22/122-0.3)/(100e3*22e3/122e3)*1e3:.2f} mA: harmless.")
p("AIN3 = VBAT_SW through 100 k / 100 k: 4.2 V -> 2.10 V. With the head's battery reading and the INA219's fan power,")
p("  the firmware sees the drop along head path + cable at a known current: a contact that loosens in the heat")
p("  shows as a rising resistance before it overheats (log it; warn above 1.5 x the first-run value).")
p("Input RC: 1 k + 100 nF on AIN0 (0.1 ms; the head's 100 nF is at the other end of the wire), 1 k + 10 nF on AIN1,")
p("  AIN2 and AIN3 (dividers already high-impedance; 10 nF holds the sampling charge).")

# ---------------------------------------------------------------- 12 Hall switch field (Hall board M-E03)
hdr("12. Hall board: field at the TMAG5231C1D from the chimney magnet (N42SH 3.18 x 1.59 mm)")
BR = 1.30            # N42SH remanence, T [rec]
RM, LM = 3.175 / 2, 1.5875
TCB = -0.0012        # NdFeB remanence temperature coefficient, 1/K [rec]


def bz_axis(z):
    """On-axis field of a cylinder magnet at distance z (mm) from its face."""
    return BR / 2 * ((z + LM) / math.hypot(z + LM, RM) - z / math.hypot(z, RM))


def bz_dipole(x, z):
    """Vertical component of a point dipole at lateral x, height z (mm) above the magnet centre."""
    m = BR * math.pi * RM ** 2 * LM * 1e-9 / (4 * math.pi * 1e-7)
    r = math.hypot(x, z) * 1e-3
    c = z * 1e-3 / r
    return 1e-7 * m / r ** 3 * (3 * c * c - 1)


GAP = 4.3            # magnet top to Hall element [INTERFACES IF-4]
b0 = bz_axis(GAP)
p(f"on axis, {GAP} mm above the magnet's face: {b0*1e3:.1f} mT at 25 C; {b0*(1+TCB*95)*1e3:.1f} mT at 120 C")
for dx in (0.5, 1.0, 1.5):
    f = bz_dipole(dx, GAP + LM / 2) / bz_dipole(0, GAP + LM / 2)
    p(f"  laterally {dx} mm off the axis: x {f:.2f} -> {b0*f*(1+TCB*95)*1e3:.1f} mT at 120 C")
for dz in (0.3, 0.5):
    p(f"  {dz} mm further away (pocket, tab and part tolerances): {bz_axis(GAP+dz)*(1+TCB*95)*1e3:.1f} mT at 120 C")
b_hot_worst = bz_axis(GAP + 0.5) * (1 + TCB * 95) * bz_dipole(1.0, GAP + 0.5 + LM / 2) / bz_dipole(0, GAP + 0.5 + LM / 2)
p(f"worst locked case (1.0 mm off, 0.5 mm further, 120 C): {b_hot_worst*1e3:.1f} mT")
BOP_MAX, BRP_MIN_EST = 4.0, 1.0
p(f"TMAG5231C1D: B_OP 2.0 / 3.0 / 4.0 mT (min/typ/max at 25 C) [WEB]; hysteresis 0.8 mT typ [WEB] -> B_RP about")
p(f"  2.2 mT typ, {BRP_MIN_EST} mT min (est., the B_RP table and the drift over temperature were not read: UNCONFIRMED)")
p(f"  margin locked: {b_hot_worst*1e3:.1f} / {BOP_MAX} = {b_hot_worst*1e3/BOP_MAX:.1f} x")
arc = 2 * 33.25 * math.sin(math.radians(10))
b_unl = abs(bz_dipole(arc, GAP + LM / 2))
p(f"cartridge unlocked (turned 20 deg): magnet {arc:.1f} mm away -> |Bz| {b_unl*1e3:.2f} mT at 25 C; "
  f"margin to B_RP min {BRP_MIN_EST/(b_unl*1e3):.1f} x")
p("  (the B1D version, 1.9-3.8 mT, would leave only about 1.1 x here; C1D is chosen for the balance)")
p("Sampling 20 Hz [WEB]: the switch reacts within about 50 ms of the cartridge turning. Supply current about")
p("  1-2 uA average at 20 Hz (est.).")

# ---------------------------------------------------------------- 13 hot wake, Q1 grade
hdr("13. Hot wake: the fan must start on a hot board to remove the heat")
for tb in (110, 120):
    p_low = 0.35 * 3.1 / 8
    p(f"board at {tb} C, fan restarts at Low: boost loss about {p_low:.2f} W -> junction {tb+p_low*25:.0f} C "
      f"(TPS61088-Q1 TJ max 150 C [WEB grade 1]: margin {150-tb-p_low*25:.0f} K; commercial TPS61088: "
      f"{125-tb-p_low*25:+.0f} K)")
p("eFuse at Low: 0.26 A x 0.089 Ohm x 0.26 A = 6 mW -> junction = board temperature (TJ 125 C spec):")
p("  the board itself must stay at or below 120 C; this is the design envelope (ruling: parts rated 125 C).")

# ---------------------------------------------------------------- 14 cable header J1
hdr("14. Cable header J1 (JST XH, 12-way): contact heating")
for name, pf, voc in (("Medium due at 3.3 V", 7.7, 3.3), ("High at 3.5 V", 8.0, 3.5)):
    i, vin = chain(pf, voc, ETA["pessimistic"])
    p(f"  {name}: {i:.2f} A on two contacts -> {i/2:.2f} A each; 4 contacts x 10 mOhm (max, rec) -> "
      f"{4*(i/2)**2*0.010*1e3:.0f} mW in the header")
p("  XH rating 3 A per contact, -25 to +85 C including the rise [R2, rec]: 1.5 A per contact is half the rating,")
p("  but the board end sits at 80-110 C, above the 85 C rating: an open item for the lead (section 9 of DESIGN.md).")


# ================================================================ REVISION C: the motor driver and the gas case
PLATES = (80.0, 110.0, 125.0)       # plate temperatures: induction typical, earlier worst, gas (lead, 27 Nov)
KV, RM_LL, I0_10V = 1490.0, 0.21, 0.43   # Scorpion SII-2205-1490: KV [R3], Rm about 0.21 Ohm (scaled from the
                                         # 1585's 0.182 [R3], est.), no-load 0.43 A at 10 V (est. [R3])
N_FREE10 = KV * 10.0
P_NL10 = I0_10V * 10.0                   # no-load loss at 14,900 rpm
R_SW25 = 0.095 / 2                       # MCF8316A 95 mOhm HS + LS at 25 C [WEB-R3]: one switch about 47.5 mOhm
J_ROT = 1.5e-5                           # wheel 18.5 g + adapter + bell, kg m2 (est. from R3 5.4: 18.5 g at r 25 mm + bell)
VDC = 12.15


def rsw(tj):
    """MOSFET on-resistance rises about 0.4 %/K (est., typical for TI integrated FETs)."""
    return R_SW25 * (1 + 0.004 * (tj - 25))


def motor_point(n_rpm, t_shaft, tj=130.0, f_pwm=40e3, slew=125e6, ripple=0.2):
    """Return (I_phase_rms, P_motor_in, P_mcf, P_in, I_bus) for shaft torque t_shaft (N m) at n_rpm, FOC with Id = 0.
    Back-EMF: line-line peak = n / KV (DC KV rating) -> phase rms = n / (KV sqrt 6)."""
    w = n_rpm * 2 * math.pi / 60
    p_nl = P_NL10 * (n_rpm / N_FREE10) ** 1.5
    p_em = t_shaft * w + p_nl
    e_ph = n_rpm / (KV * math.sqrt(6))
    i_ph = p_em / (3 * e_ph)
    i2 = i_ph ** 2 * (1 + ripple)                  # PWM ripple of a low-inductance motor adds about 20 % to I^2 (est.)
    p_cu = 3 * i2 * RM_LL / 2
    p_cond = 3 * i2 * rsw(tj)
    t_sw = VDC / slew
    p_swi = 3 * 2 * 0.5 * VDC * (0.9 * i_ph) * t_sw * f_pwm
    p_sup = 0.10                                   # buck + LDOs + charge pump + gate drive (est.)
    p_mcf = p_cond + p_swi + p_sup
    p_in = p_em + p_cu + p_mcf
    return i_ph, p_em + p_cu, p_mcf, p_in, p_in / VDC


hdr("15. MCF8316A and motor: currents and losses at the fan's operating points (estimates)")
p(f"Motor: KV {KV:.0f}, Rm(line-line) {RM_LL} Ohm (est.), no-load loss {P_NL10:.1f} W at {N_FREE10:.0f} rpm scaled with "
  "speed^1.5 [R3 method]. Driver: one switch 47.5 mOhm at 25 C (+0.4 %/K), slew 125 V/us, PWM 40 kHz (est. settings).")
POINTS = [  # (name, rpm, shaft W)  from R3 table 1.2 (central fan efficiency 0.35 / rough wheel 0.28)
    ("Induction Low clean", 4276, 1.10), ("Induction Medium clean", 5092, 1.96), ("Induction Medium filter due", 5866, 3.51),
    ("Induction High clean", 6720, 4.71), ("Gas 125 C Medium due (rough)", 6974, 5.02),
    ("Gas 125 C High clean", 8147, 7.05), ("Gas 125 C High due (central)", 9206, 8.81),
]
p(f"{'point':34s} {'rpm':>6s} {'shaft W':>7s} {'I_ph rms':>8s} {'MCF W':>6s} {'P_in W':>7s} {'I_bus A':>7s}")
for name, n, ps in POINTS:
    t = ps / (n * 2 * math.pi / 60)
    i_ph, pm, pmcf, pin, ib = motor_point(n, t)
    p(f"{name:34s} {n:6d} {ps:7.2f} {i_ph:8.2f} {pmcf:6.2f} {pin:7.2f} {ib:7.2f}")
p("At the 8 W cap (the firmware's measured cap; the eFuse's hardware limit is 8.4-10.3 W):")
lo, hi = 1000.0, 12000.0
for _ in range(60):                      # find the speed on the gas High-due curve (P ~ n^3) where P_in = 8 W
    mid = (lo + hi) / 2
    ps = 8.81 * (mid / 9206) ** 3
    if motor_point(mid, ps / (mid * 2 * math.pi / 60))[3] > 8.0:
        hi = mid
    else:
        lo = mid
N_CAP = lo
PS_CAP = 8.81 * (N_CAP / 9206) ** 3
I_PH_CAP, _, P_MCF_CAP, _, I_BUS_CAP = motor_point(N_CAP, PS_CAP / (N_CAP * 2 * math.pi / 60))
p(f"  gas High, filter due, held at 8.0 W: {N_CAP:.0f} rpm, shaft {PS_CAP:.2f} W, phase current {I_PH_CAP:.2f} A rms, "
  f"MCF8316A loss {P_MCF_CAP:.2f} W, bus current {I_BUS_CAP:.2f} A")
for f_pwm, slew in ((25e3, 125e6), (40e3, 50e6), (75e3, 125e6), (75e3, 50e6)):
    pm = motor_point(N_CAP, PS_CAP / (N_CAP * 2 * math.pi / 60), f_pwm=f_pwm, slew=slew)[2]
    p(f"  sensitivity: PWM {f_pwm/1e3:.0f} kHz, slew {slew/1e6:.0f} V/us -> MCF8316A loss {pm:.2f} W")
P_MCF_DESIGN = 1.0
p(f"Design value for the heat budget: {P_MCF_DESIGN:.1f} W in the MCF8316A at the 8 W cap (covers 75 kHz at 125 V/us).")

hdr("16. Temperatures at plate 80 / 110 / 125 C (gas case: lead's working figure 27 Nov)")
# thermal resistance chip -> plate, built up from the layout (est.)
K_PAD = 1.5          # gap pad BP-30 thermal conductivity, W/mK (UNCONFIRMED; 1.5-3 typical for 150 C pads)
T_PAD = 0.4e-3       # compressed thickness
def via_r(n, drill=0.3, plating=20e-6, length=1.6e-3):
    a = math.pi * ((drill / 2 * 1e-3 + plating) ** 2 - (drill / 2 * 1e-3) ** 2)
    return length / (385 * a) / n
TH = {}
A_ISL_U6, A_ISL_U1 = 62e-6, 120e-6      # plate islands under U6 and under U1 + L1 (islands.json), m2
th_mcf = 1.5 + via_r(24) + 3.0 + T_PAD / (K_PAD * A_ISL_U6)
th_u1 = 2.0 + via_r(8) + 3.0 + T_PAD / (K_PAD * A_ISL_U1 / 2)
TH["U6 MCF8316A junction"] = (P_MCF_DESIGN, th_mcf, 150, "TA -40..125 C, TJ -40..150 C [WEB]")
P_U1 = 0.35
TH["U1 TPS61088-Q1 junction"] = (P_U1, th_u1, 150, "grade 1: TA 125, TJ 150 C [WEB]")
P_L1 = 0.21
TH["L1 3.3 uH inductor (body)"] = (P_L1, 35.0, 125, "125 C incl. self-heating [WEB DigiKey]")
P_U2 = (8 / VOUT) ** 2 * 0.089 * 1.5
TH["U2 TPS259621 eFuse junction"] = (P_U2, 30.0, 125, "TJ -40..125 C recommended [WEB]")
TH["U3 INA219, U4 LM75B, U5 ADS1115 (mW)"] = (0.0, 0.0, 125, "TA 125 C (INA219, ADS1115 rec; LM75B [WEB])")
TH["Q1-Q5 2N7002 (uW-mW)"] = (0.0, 0.0, 150, "TJ 150 C [rec]")
TH["Ceramic capacitors X7R"] = (0.0, 0.0, 125, "X7R: -55..125 C")
TH["Thick-film resistors, shunt"] = (0.0, 0.0, 155, "-55..155 C [rec]")
TH["J3/J7 DEGSON 15EDGRC-3.5 + plugs (PA66)"] = (0.0, 0.0, 105, "-40..105 C [WEB]")
TH["J1, J5 JST XH; J4 JST PH; J2/J8 pin headers"] = (0.0, 0.0, 85, "XH/PH -25..85 C incl. self-heating [R2, rec]; headers 105 C [rec]")
p(f"Thermal resistances to the plate (est.): MCF8316A {th_mcf:.1f} K/W (24 vias {via_r(24):.1f}), TPS61088 "
  f"{th_u1:.1f} K/W (8 vias {via_r(8):.1f}), gap pad k {K_PAD} W/mK {T_PAD*1e3:.1f} mm")
LOCAL = 3.0          # local rise of the board area round the hot parts (mutual heating, est.)
p(f"{'part':46s} {'loss W':>6s} {'80':>6s} {'110':>6s} {'125':>6s} {'limit':>6s}  rating")
for k, (pw, th, lim, rat) in TH.items():
    vals = [tp + LOCAL + pw * th for tp in PLATES]
    flag = "  OVER at 125" if vals[2] > lim else ""
    p(f"{k:46s} {pw:6.2f} {vals[0]:6.0f} {vals[1]:6.0f} {vals[2]:6.0f} {lim:6.0f}  {rat}{flag}")
TOT = P_MCF_DESIGN + P_U1 + P_L1 + P_U2 + (8 / VOUT) ** 2 * 0.020 + 0.08
A_ISL = A_ISL_U6 + A_ISL_U1 + 3 * math.pi * 4.5e-3 ** 2
p(f"Heat into the plate at the 8 W cap: about {TOT:.2f} W (MCF {P_MCF_DESIGN}, boost IC {P_U1}, inductor {P_L1}, eFuse, "
  f"shunt, contacts). The plate touches the board only on its islands (about {A_ISL*1e6:.0f} mm2 of gap pad); the "
  f"mean rise across the pad is {TOT * T_PAD / (K_PAD * A_ISL):.1f} K: the board follows the plate; the hot spots above matter.")
for k in (1.5, 3.0):
    t6 = 1.5 + via_r(24) + 3.0 + T_PAD / (k * A_ISL_U6)
    p(f"  gap pad k {k} W/mK: MCF8316A junction at a 125 C plate = {125 + LOCAL + P_MCF_DESIGN * t6:.0f} C at 1.0 W, "
      f"{125 + LOCAL + P_MCF_CAP * t6:.0f} C at {P_MCF_CAP:.2f} W (40 kHz, 125 V/us)")
p("The board cannot run cooler than the plate it sits on: at 125 C the power ICs stay inside their 150 C junction")
p("ratings, while the small ICs, the X7R capacitors, the eFuse, the inductor and above all the connectors are at or")
p("above their ratings (rows marked OVER). DESIGN.md section 7 and the issues for the lead say what follows.")

hdr("17. Motor start-up and speed-up against the eFuse (8 W rule)")
p("Start (align / open loop) with a phase current limit of 2 A (est. setting): copper loss "
  f"{3 * 2.0**2 / 2 * RM_LL / 2:.2f} W + driver {3 * 2.0**2 / 2 * rsw(60):.2f} W + supply 0.1 W -> bus current "
  f"{(3 * 2.0**2 / 2 * RM_LL / 2 + 3 * 2.0**2 / 2 * rsw(60) + 0.1) / VDC:.2f} A: far below the eFuse's 0.69 A.")
p(f"Speed-up: rotor inertia J about {J_ROT:.1e} kg m2 (est.). Extra power at the top of a linear ramp = J w alpha")
p("(it comes on top of the air's power at that speed, and the 8.4 W lowest eFuse limit leaves only 0.4 W over the cap):")
for t_ramp in (1.0, 2.0, 5.0, 10.0, 20.0):
    w = N_CAP * 2 * math.pi / 60
    extra = J_ROT * w * (w / t_ramp)
    p(f"  0 -> {N_CAP:.0f} rpm in {t_ramp:4.1f} s ({N_CAP/t_ramp:5.0f} rpm/s): +{extra:5.2f} W at the end of the ramp")
p("So near the cap the speed-up must be slow: the firmware's measured cap (INA219, 1 Hz loop) includes the acceleration")
p("power, and the chip's closed-loop acceleration is set to 400 rpm/s or less (+0.5 W at 7,800 rpm). If the eFuse")
p("limits all the same, VM sags, the chip's speed loop saturates, the eFuse heats and retries (TPS259621): a slower")
p("start, no damage. The start itself (align, open loop) takes under 0.1 A from the 12 V rail.")
p(f"Kinetic energy at {N_CAP:.0f} rpm: {0.5 * J_ROT * (N_CAP*2*math.pi/60)**2:.1f} J. A fast commanded slow-down would")
p("pump it back into VM: the chip's anti-voltage-surge (AVS) must stay on and deceleration must be slower than the")
p("wheel's own coast-down (it loses about 7 W to the air at the top speed). See DESIGN.md 3.13.")

hdr("18. MCF8316A supply capacitors (VM = +12V_FAN)")
C_VM_EFF = 3 * 4.5e-6            # 3 x 10 uF 25 V X7R 1206 at 12 V (about 45 % left, est.)
I_PK = I_PH_CAP * math.sqrt(2)
for f_pwm in (25e3, 40e3, 75e3):
    dv = I_PK * 0.5 / (2 * f_pwm * C_VM_EFF)
    p(f"  PWM {f_pwm/1e3:.0f} kHz: VM ripple about {dv:.2f} V p-p with {C_VM_EFF*1e6:.1f} uF effective "
      f"(+ the boost side's capacitors behind about 0.25 Ohm, not counted)")
I_CAP_RMS = 0.55 * I_PH_CAP
p(f"Capacitor ripple current about {I_CAP_RMS:.2f} A rms shared by three 1206 parts (each rated about 2 A rms, rec)")
p("Charge pump: 47 nF 50 V X7R between CPH and CPL (rated >= 2 x VM [WEB]); 1 uF 16 V X7R from CP to VM [WEB].")
p("AVDD and DVDD: 1 uF X7R each (16 V parts: about 0.85 uF left at 3.3 V, inside TI's 0.7-1.3 uF [WEB, MCF8316C note]).")
p("Buck: 22 uH (TI FAQ: 0-50 mA load; the datasheet says 22 uH for up to 20 mA [WEB]); the chip's own load only.")
p("  FB_BK capacitor: 2 x 10 uF 25 V X7R 1206 (about 17 uF at 3.3 V; TI pairs 22 uF with its buck [WEB]).")

hdr("19. Motor phase copper and the motor terminal")
for name, i in (("phase current at the 8 W cap (rms)", I_PH_CAP), ("start-up limit (2 A peak -> 1.41 A rms)", 1.41),
                ("chip's 8 A peak (short-circuit until its own protection acts)", 8.0)):
    p(f"  {name:58s} {i:5.2f} A: 10 K rise outer 1 oz {ipc_width_mm(i, 10):.2f} mm")
p("Used: OUTA/B/C 1.0 mm on the top layer (plus a parallel 1.0 mm on the bottom where they run side by side).")
p("Motor terminal J7: DEGSON 15EDGRC-3.5-03P header + 15EDGK-3.5-03P plug, 8 A class (Phoenix MC 1,5 rating, rec),")
p("  wire 28-16 AWG (rec); the motor's leads are about 20 AWG (UNCONFIRMED, R3 4.4): fits.")

hdr("20. Speed pulse (FG) and the spare blower's tach on one wire (FAN_TACH)")
R_PU_T, R_PU_RAW, R_FG = 10e3, 10e3, 470.0
v_fg_low = 3.3 * R_FG / (R_FG + 1 / (1 / R_PU_T + 1 / R_PU_RAW))
p("FAN_TACH: 10 k to +3V3_SW here; the blower's TACH_RAW: 10 k to +3V3_SW; Q2 (2N7002, gate on +3V3_SW) joins")
p("  them as a level shifter (drain TACH_RAW, source FAN_TACH). FG (open drain [WEB]) reaches FAN_TACH through 470 Ohm.")
p(f"  FG low, no blower: FAN_TACH = 3.3 x 470 / (470 + 5 k) = {v_fg_low:.2f} V (ESP32 low below 0.83 V, rec): OK")
p(f"  FG sink current {3.3/(R_FG + 5e3)*1e3:.2f} mA (open-drain outputs sink several mA, rec)")
p("  Blower tach low (its open collector), FG released: Q2's body diode then channel pull FAN_TACH to about 0.1 V.")
p("  Nothing fitted / FG released: both lines high (3.3 V). No module ever holds the line low by being absent, which")
p("  is what revision B's inverting buffer did (absent blower -> buffer on -> FAN_TACH stuck low -> no FG).")
p(f"  12 V screwed onto TACH_RAW by mistake: Q2 off (VGS 0, VDS 8.7 V of 60 V); {(12-3.3)/R_PU_RAW*1e3:.2f} mA back into")
p("  +3V3_SW through R11: the ESP32 pin and FG never see more than 3.3 V.")
p("  FG pull-up voltage limit 5.5 V [WEB]: 3.3 V used. Unpowered chip (VM 0 V): up to "
  f"{3.3/(R_FG+R_PU_T)*1e3:.2f} mA into FG if it clamps to its own rail (harmless; the fan is off then).")

hdr("21. I2C to the MCF8316A through its own isolator; control pins")
p("Q4/Q5 2N7002: gates on AVDD (the chip's 3.3 V, present only while VM is up), sources on the chip side (4.7 k to AVDD),")
p("  drains on the cable-side bus (4.7 k to +3V3_SW at the head). VM off: VGS = 0, the bus never sees the unpowered chip.")
p(f"  Chip side low level when the head pulls low: about 0.1 V (head board calc 14 for the same circuit); AVDD load "
  f"{2*3.3/4.7e3*1e3:.1f} mA (pull-ups) + {3.3/10e3*1e3:.2f} mA (nFAULT) + {3.3/10e3*1e3:.2f} mA (DRVOFF) = "
  f"{(2*3.3/4.7e3+2*3.3/10e3)*1e3:.1f} mA")
p("SPEED/WAKE: FAN_PWM through 10 k, 100 k to GND: high = 3.3 x 100/110.5 = 2.99 V; an unpowered chip takes at most")
p(f"  {(3.3-0.6)/10.47e3*1e3:.2f} mA (head board's advice: 10 k, not 0 Ohm).")
p("DRVOFF: 10 k to AVDD, Q3 (2N7002) to GND with its gate on FAN_EN (about 2.75 V high: head's 10 k against two 100 k):")
p(f"  Q3 on at VGS 2.75 V (threshold 1.0-2.5 V, rec) -> DRVOFF below {3.3*50/(10e3+50):.2f} V even at 50 Ohm; FAN_EN low or Q3")
p("  open -> DRVOFF high -> all six FETs off (coast) [WEB]. BRAKE (active high [WEB]), DIR, EXT_WD, EXT_CLK: 10 k to GND.")
p("nFAULT: open drain [WEB], 10 k to AVDD, to test pad TP-MFLT only (no free cable pin); the ESP32 reads the same faults")
p("  from the chip's fault registers over I2C.")
p("ESC fall-back J8: FAN_PWM through 1 k to J8 pin 1 (servo pulse 1-2 ms at 50-400 Hz from the ESP32's LEDC);")
p("  pin 2 (the servo plug's red wire, the ESC's own 5 V output) is NOT connected; pin 3 GND. A plug pushed on")
p("  reversed puts only GND / signal on the wrong pins: no damage, no start.")

os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports"), exist_ok=True)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "calcs.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
