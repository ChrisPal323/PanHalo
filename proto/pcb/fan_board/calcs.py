#!/usr/bin/env python3
"""Fan board M-E02 (PanHalo P1): the calculations behind DESIGN.md.   python3 calcs.py  -> reports/calcs.txt

Every result is an ESTIMATE. Source tags: [DEF x] design definition docs/P1_architecture_r2.md section x;
[R10] research R10 (MCF8316A, datasheet SLLSFI0C rev C, read again here from a GitHub copy, SHA eed08c89...);
[WEB] seen in a web search result 28 Nov 2026; [R1] first-revision power board note (web-sourced there);
[rec] recalled, unconfirmed; [est] engineering estimate made here.
"""
import math, os

OUT = []
def p(s=""):
    OUT.append(s); print(s)
def hdr(s):
    p(); p("=" * 100); p(s); p("=" * 100)

# ------------------------------------------------------------------ inputs
VREF, VREF_TOL = 1.204, 0.015          # TPS61088 FB reference [R1 WEB]; tolerance est.
RT, RB = 200e3, 30.9e3                 # [DEF 5.3]
FSW = 500e3                            # 301 k on FSW [R1 WEB, for 3.6 -> 12 V]; at 9 V out UNCONFIRMED (bench: scope SW)
L, LTOL, DCR, ISAT = 3.3e-6, 0.20, 0.022, 9.5   # Sunlord MWSA0603S-3R3MT [R1 WEB]
HEAD_R = 0.192 - 0.060 - 0.027        # cell 60 and PCB 27 mOhm are inside the pack: board-to-terminal path [DEF 5.7]
# speeds: (name, open-cell V, battery A, W at 9 V, motor loss W, driver W) [DEF 5.7]
SPEEDS = [("Low", 3.7, 0.67, 2.10, 0.72, 0.26), ("Low, filter due", 3.7, 0.94, 2.90, 0.93, 0.31),
          ("Medium", 3.9, 1.01, 3.32, 0.99, 0.35), ("Medium", 3.7, 1.08, 3.32, 0.99, 0.35),
          ("Medium", 3.3, 1.25, 3.32, 0.99, 0.35), ("Medium, filter due", 3.7, 1.50, 4.53, 1.27, 0.43),
          ("High at 2.0 A", 3.7, 2.00, 5.82, 1.48, 0.54)]
VOUT = VREF * (1 + RT / RB)

hdr("1. Step-up output (TPS61088-Q1, FB 200 k / 30.9 k, 1 %)")
lo = VREF * (1 - VREF_TOL) * (1 + RT * 0.99 / (RB * 1.01))
hi = VREF * (1 + VREF_TOL) * (1 + RT * 1.01 / (RB * 0.99))
p(f"VOUT = 1.204 x (1 + 200/30.9) = {VOUT:.3f} V; with VREF +-1.5 % and 1 % resistors {lo:.2f} .. {hi:.2f} V")
p(f"(definition: 9.0 V +-2 %; the cautious corner {lo:.2f} V leaves {100*(lo/9.0*1.30-1):.0f} % of the 30 % speed headroom"
  " if speed scales with VM [est])")
p(f"divider current {VOUT/(RT+RB)*1e6:.0f} uA")

hdr("2. Step-up operating points (efficiency from DEF 5.7 losses; board input = cell V - I x path)")
def bp(vin, iin, lval=L):
    d = 1 - vin * 0.88 / VOUT
    rip = vin * d / (lval * FSW)
    return d, rip, iin + rip / 2, iin - rip / 2
p(f"{'case':24s} {'cell V':>6s} {'I bat':>6s} {'V board':>7s} {'D':>5s} {'ripple':>6s} {'I peak':>7s} {'(L-20%)':>8s}")
pk_worst = 0
for name, voc, ib, w9, _, _ in SPEEDS + [("High at 2.0 A, low cell", 3.10, 2.00, 5.0, 0, 0)]:
    vin = voc - ib * (0.060 + 0.027) - ib * HEAD_R   # cell + pcm + head path + wires
    d, rip, pk, val = bp(vin, ib)
    d2, rip2, pk2, _ = bp(vin, ib, L * (1 - LTOL))
    pk_worst = max(pk_worst, pk2)
    p(f"{name:24s} {voc:6.2f} {ib:6.2f} {vin:7.2f} {d:5.2f} {rip:6.2f} {pk:7.2f} {pk2:8.2f}")
p(f"highest normal peak switch current (L -20 %): {pk_worst:.2f} A")
p()
p("Peak current limit (ILIM resistor), forced PWM (MODE to GND) [WEB, TI datasheets SLVSE52A / SLVSCM8D]:")
p("  TPS61088-Q1:  I_LIM = 549 k / R - 1.6 A  (49.9 k -> 11.0 A PFM, 9.4 A forced PWM); worst case up to 1.5 A lower")
p("  TPS61088:     I_LIM = 1.19 M / R - 1.6 A (100 k -> 11.9 A PFM, 10.3 A forced PWM); worst case up to 1.3 A lower")
p("  The two grades need DIFFERENT resistors for the same limit.")
for grade, k, dmin in (("Q1 (fitted)", 549e3, 1.5), ("commercial", 1.19e6, 1.3)):
    for r in ((90.9e3, 82e3, 100e3) if "Q1" in grade else (196e3, 180e3, 220e3)):
        it = k / r - 1.6
        p(f"  {grade:12s} R {r/1e3:6.1f} k: typ {it:4.2f} A, min {it-dmin:4.2f} A, max ~{it+dmin:4.2f} A (upper spread est. = lower)")
IT = 549e3 / 90.9e3 - 1.6
p(f"Chosen: Q1 90.9 k (typ {IT:.2f} A; min {IT-1.5:.2f} A > {pk_worst:.2f} A normal peak). If the commercial grade is fitted,")
p(f"R_ILIM must be 196 k (typ {1.19e6/196e3-1.6:.2f} A). A '3 A peak' limit [DEF 5.3] is NOT possible: with a 1.5 A spread")
p("its minimum (1.5 A) would cut Medium. The hardware battery-current ceiling is the eFuse (section 4).")
p(f"Inductor Isat {ISAT} A > highest limit ~{IT+1.5:.1f} A: OK. Rated -55..125 C incl. self-heating [R1 WEB].")

hdr("3. Output capacitors and loop (type II on COMP) at 9 V")
C_EFF = 3 * 6.0e-6        # 3 x 10 uF 25 V X7R 1206 at 9 V: about 60 % left [est]
R_SENSE, G_EA = 0.08, 190e-6   # [rec, as R1]
for vin, w in ((3.0, 5.82), (3.6, 3.32), (4.1, 2.10)):
    d = 1 - vin * 0.88 / VOUT
    ro = VOUT ** 2 / w
    for rc in (10e3,):
        fc = rc * (1 - d) * VREF * G_EA / (2 * math.pi * VOUT * R_SENSE * C_EFF)
        frhpz = ro * (1 - d) ** 2 / (2 * math.pi * L)
        p(f"Vin {vin:.1f} V, {w:.2f} W: f_c {fc/1e3:5.1f} kHz (Rc 10 k), RHPZ {frhpz/1e3:6.1f} kHz, ratio {frhpz/fc:4.1f};"
          f" ripple {w/VOUT*d/(FSW*C_EFF)*1e3:4.0f} mV p-p")
ro = VOUT ** 2 / 5.82
p(f"load pole at High {1/(math.pi*ro*C_EFF):.0f} Hz; Cc = Ro Cout / (2 Rc) = {ro*C_EFF/(2*10e3)*1e9:.1f} nF -> 15 nF;"
  f" Cp 100 pF (pole {1/(2*math.pi*10e3*100e-12)/1e3:.0f} kHz)")
p("Soft start 22 nF x 1.204 V / 5 uA = %.1f ms [R1 WEB]." % (22e-9 * 1.204 / 5e-6 * 1e3))
p("EN: tied to VIN through 100 k (the head board switches the supply; no FAN_EN wire reaches this board).")

hdr("4. eFuse TPS259621 (R_ILM 1.00 k), the battery-current ceiling, and the thermostat")
I_EF = 913.0 / 1000.0
p(f"data points [R1 WEB]: 453 Ohm 2.01 A, 909 Ohm 1.01 A -> I = 913/R; 1.00 k: {I_EF:.3f} A +-10.4 % = "
  f"{I_EF*0.896:.3f} .. {I_EF*1.104:.3f} A")
p(f"High needs {5.82/VOUT:.3f} A at 9 V: margin to the minimum limit {100*(I_EF*0.896/(5.82/VOUT)-1):.0f} %")
for vc in (4.1, 3.7, 3.3, 3.1):
    w = I_EF * 1.104 * VOUT
    ib = w / 0.86 / vc
    p(f"  limit at its maximum, cell {vc:.1f} V: {w:.1f} W at 9 V -> about {ib:.2f} A from the pack (eff 0.86 est.)")
p("OVCSEL must stay OPEN: open = 13.7-13.8 V clamp; to GND = 3.8 V; 400 k to GND = 5.7 V [WEB TI TPS25962x].")
p("EN/UVLO divider 100 k / 22 k from the 9 V rail: on at %.2f V rising if the threshold is 1.20 V [rec]." % (1.2 * 122 / 22))
p(f"Thermostat current at High {5.82/VOUT:.2f} A, at the eFuse maximum {I_EF*1.104:.2f} A (KSD9700 class: 5 A AC, DC UNCONFIRMED).")
p(f"Shunt 20 mOhm: {20e-3*(5.82/VOUT)**2*1e3:.0f} mW at High, {20e-3*(5.82/VOUT)*1e3:.1f} mV; INA219 PGA /1 (40 mV), CAL 0xA000 "
  "(Current_LSB 50 uA, max 1.6 A).")

hdr("5. Motor driver losses and junction temperature (MCF8316A, VM 9.0 V)")
KV, POLES = 1800, 7                    # FlyFishRC Flash 2004 [DEF 3.4, R6]
RDS_25, RDS_150 = 0.095, 0.140         # high + low side, typ [R10, DS 6.5]
def drv(rpm, p_in_motor, tj=120.0, f=60e3, slew=200e6):
    w = rpm * 2 * math.pi / 60
    kt = 60 / (2 * math.pi * KV)            # N m / A (DC-equivalent)
    torque = p_in_motor * 0.80 / w          # motor eff ~0.80 at these points [est]
    i_pk = torque / kt * 1.10 + 0.25        # + no-load current [est]
    i_rms = i_pk / math.sqrt(2)
    rds = RDS_25 + (RDS_150 - RDS_25) * (tj - 25) / 125
    p_cond = 3 * i_rms ** 2 * rds / 2       # each phase: one of its two switches conducts at a time (R = (Rhs+Rls)/2)
    p_sw = 3 * 0.5 * VOUT * i_pk * 0.64 * 2 * (VOUT / slew) * f
    p_dt = 3 * 2 * 0.7 * i_pk * 0.64 * 100e-9 * f
    p_own = 0.027 * 5.0                     # chip supply from the 5 V buck output (27 mA typ, resistor mode)
    return i_rms, p_cond, p_sw, p_dt, p_own
p(f"{'speed':16s} {'rpm':>6s} {'I rms':>6s} {'cond':>5s} {'sw':>5s} {'dead':>5s} {'own':>5s} {'chip W':>6s}  (+0.11 W in the 22 Ohm 1206)")
TJ_CASES = []
for name, rpm, pin in (("Low", 4295, 2.10 - 0.26), ("Medium", 5116, 3.32 - 0.35), ("High at 2.0 A", 6756, 5.82 - 0.54)):
    i, a, b, c, d = drv(rpm, pin)
    tot = a + b + c + d
    TJ_CASES.append((name, tot))
    p(f"{name:16s} {rpm:6d} {i:6.2f} {a:5.2f} {b:5.2f} {c:5.2f} {d:5.2f} {tot:6.2f}")
p("The definition's figures (0.26 / 0.35 / 0.54 W) are of the same size. R10 T16 gives about 1.5 W at 2.1 A rms (a heavier")
p("operating point); it is carried below as the pessimistic bound.")
TH_JA_HAT = 2.0 + 4.0 + 6.0     # junction-pad 2.0 [R10 DS]; 16 vias 0.3 + planes ~4 [est]; board-to-hat through pad share ~6 [est]
p(f"junction to hat about {TH_JA_HAT:.0f} K/W (2.0 junction-pad [DS] + 4 vias and planes + 6 board and thermal pad share) [est]")
for hat in (97, 105, 115):
    row = ", ".join(f"{n} {hat + w*TH_JA_HAT:.0f} C" for n, w in TJ_CASES)
    p(f"  hat {hat} C: {row}; R10's 1.5 W case {hat + 1.5*TH_JA_HAT:.0f} C   (TJ max 150 C, warning 160, shutdown 175 min)")
p("Buck resistor 22 Ohm 1206: 0.11 W average, up to 0.7 W pulses [R10]. Ratings derated linearly from 70 C to 0 at 155 C:")
for prat, nm in ((0.25, "standard 1206 (0.25 W)"), (0.5, "Vishay CRCW1206..HP as listed by RS (0.5 W)"), (0.75, "same, as listed by LCSC (0.75 W)")):
    p("  %-46s allowed at 105 / 110 / 115 C: %.3f / %.3f / %.3f W -> load %.0f / %.0f / %.0f %%" % (nm,
      *[prat*(155-t)/85 for t in (105,110,115)], *[100*0.11/(prat*(155-t)/85) for t in (105,110,115)]))
p("  Chosen: Vishay CRCW120622R0FKEAHP, high-power 1206 (LCSC C844025 [WEB]): the standard 1206 would run at 93 % at 115 C.")

hdr("6. Step-up converter loss split and temperatures (balance of section 7; split 65 % chip, 35 % inductor [est])")
for name, voc, ib, w9, _, _ in (SPEEDS[0], SPEEDS[3], SPEEDS[-1]):
    i9 = w9 / VOUT
    su = voc * ib - ib ** 2 * 0.192 - w9 - i9 ** 2 * 0.124
    for hat in (97, 105, 115):
        p(f"{name:16s} loss {su:.2f} W, hat {hat} C: U2 junction {hat + 0.65*su*22:5.0f} C (22 K/W est.), "
          f"L1 {hat + 0.35*su*30:5.0f} C (30 K/W est.)")
p("Ratings: TPS61088-Q1 TJ 150 C (grade 1, TA 125 C) [R1 WEB]; inductor 125 C incl. self-heating [R1 WEB]. At a 115 C hat at")
p("High the inductor would reach about 123 C: the firmware's hat rule (stop at 105 C for 30 s / 110 C at once) keeps it below.")
hdr("7. Heat released on the fan board (goes into the hat through the thermal pad)")
p(f"{'speed':22s} {'driver':>6s} {'buck R':>6s} {'step-up':>7s} {'fuse+shunt':>10s} {'total':>6s}  (DEF 5.7 fan board column)")
for name, voc, ib, w9, ml, dw in SPEEDS:
    i9 = w9 / VOUT
    fs = i9 ** 2 * (0.089 + 0.020)                       # eFuse 89 mOhm [R1 WEB] + shunt, on the board
    su = voc * ib - ib ** 2 * 0.192 - w9 - fs - i9 ** 2 * 0.015 - 0.11 * 0   # energy balance of DEF 5.7's own numbers
    tot = dw + 0.11 + su + fs
    p(f"{name:22s} {dw:6.2f} {0.11:6.2f} {su:7.2f} {fs:10.3f} {tot:6.2f}")
p("Definition 5.7 (fan board column): Low 0.60, Medium 0.80 (at 3.7 V), High 1.34 W. The difference is the step-up: 5.7's")
p("own columns do not balance (at High 3.7 V x 2.0 A - 2.0^2 x 0.192 = 6.63 W reach the board, 5.82 W leave at 9 V, so the")
p("step-up and the eFuse/shunt take about 0.76 W, not 0.58 + 0.07). The energy balance is used here; High is +11 %,")
p("Medium +12 %, Low +12 %: the hat gets 0.06 to 0.12 W more than 5.8 assumed: up to +3.5 K at the hat (29 K/W flange to air,")
p("no other path, pessimistic): pessimistic hat at High 97 -> 100.5 C, still 4.5 K under the 105 C stop.")
p("(the motor's own loss goes into the hat through the motor's base, not through the board)")

hdr("8. Copper widths (IPC-2221; outer 1 oz 35 um, inner 0.5 oz 17.5 um)")
def w_ext(i, dt): return ((i / (0.048 * dt ** 0.44)) ** (1 / 0.725)) / 1.378 * 0.0254
def w_int(i, dt): return ((i / (0.024 * dt ** 0.44)) ** (1 / 0.725)) / 0.689 * 0.0254
for name, i in (("VBAT_SW in (2.6 A design, eFuse ceiling)", 2.6), ("step-up switch node (rms ~2.3 A)", 2.3),
                ("9 V / VM line (1.0 A, eFuse max)", 1.0), ("motor phase (2.1 A rms, R10 bound)", 2.1), ("signals", 0.05)):
    p(f"  {name:44s} outer 10 K {w_ext(i,10):5.2f} mm, 20 K {w_ext(i,20):5.2f} mm; inner 0.5 oz 10 K {w_int(i,10):5.2f} mm")
p("Used: VBAT_SW, SW and GND as top pours >= 2.0 mm; 9 V/VM >= 0.8 mm; phases >= 1.0 mm top + parallel copper on In2.")

hdr("9. I2C: rise times, isolators")
for name, c, r in (("cable side (head 4.7 k pull-ups, 100 mm cable + tracks + 4 chips)", 115e-12, 4.7e3),
                   ("driver side (4.7 k to AVDD, ~15 pF)", 15e-12, 4.7e3)):
    p(f"  {name:66s}: t_r = 0.8473 R C = {0.8473*r*c*1e9:4.0f} ns (100 kHz limit 1000 ns)")
p("  Driver isolator Q1/Q2 (2N7002, gates on AVDD): AVDD 0 V -> Vgs <= 0 on both FETs whatever the bus does; the body")
p("  diodes point from the chip side to the bus side, so a chip side held low (unpowered chip) cannot pull the bus low.")
p("  With AVDD 3.3 V and Vth 1.0-2.5 V the FET conducts once the bus side is pulled below about 0.8 V (body diode first).")

hdr("10. Temperature inputs (NTC 10 k, B 3380, 3.3 k 0.1 % pull-up to +3V3_SW, ADS1115 FSR 4.096 V)")
def ntc(t, b=3380.0): return 10e3 * math.exp(b * (1 / (t + 273.15) - 1 / 298.15))
for t in (25, 60, 100, 105, 110, 125, 130, 150):
    r = ntc(t); v = 3.3 * r / (r + 3300)
    dv = 3.3 * ntc(t + 1) / (ntc(t + 1) + 3300) - v
    p(f"  {t:4d} C: R {r:7.0f} Ohm, V {v:5.3f} V, {abs(dv)*1e3:5.1f} mV/K = {abs(dv)/125e-6:5.0f} LSB/K (16-bit, 125 uV)")
p("  Probe open: V -> 3.3 V (reads below -20 C: 'probe open'); short: 0 V.")
p(f"  VM divider 100 k / 33 k: 9.0 V -> {9*33/133:.3f} V; 13.3 V (TVS) -> {13.3*33/133:.2f} V; 20 V -> {20*33/133:.2f} V "
  "(above VDD + 0.3: clamped by the ADC's input diode through 100 k, 41 uA, harmless)")

hdr("11. Interlock levels (Hall output push-pull, TMAG5231, on +3V3_SW)")
p(f"  DRVOFF: 10 k to +3V3_SW, 1 k to HALL. Hall low -> DRVOFF = 3.3 x 1/11 = {3.3/11:.2f} V + V_OL (< 0.83 V logic low [R10 DS])")
p(f"  Hall output sink current when low: 3.3/11 k + 3.3/10 k (Q3 gate pull-up) = {(3.3/11e3+3.3/10e3)*1e3:.2f} mA")
p("  Hall high / unplugged: DRVOFF 3.3 V (> 2.15 V high), Q3 on -> eFuse EN at 0 V -> no 9 V on VM, no 9 V on the ESC pads")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "calcs.txt"), "w").write("\n".join(OUT) + "\n")
