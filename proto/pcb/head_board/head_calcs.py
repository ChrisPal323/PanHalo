#!/usr/bin/env python3
"""M-E01 r2 calculations (python3 head_calcs.py > head_calcs.out). Every input marked (DS) is a datasheet value as
recalled or as the first revision used it, (def) from the design definition, (est.) an estimate. All UNCONFIRMED
until checked against the makers' datasheets; DESIGN.md lists them."""
import math

out = []


def say(s=""):
    out.append(s)


def ntc(r25, beta, t_c):
    return r25 * math.exp(beta * (1 / (t_c + 273.15) - 1 / 298.15))


def t_of_r(r25, beta, r):
    return 1 / (1 / 298.15 + math.log(r / r25) / beta) - 273.15


say("1. Charger BQ24075 (constants as the first revision: K_ISET 890 A.ohm, K_ILIM 1550 A.ohm, K_TMR 48 s/kohm,")
say("   TS current 75 uA, TS window 0.30-2.10 V (DS, recalled; K08 audit agreed))")
iset = 890 / 1000.0
ilim = 1550 / 1200.0
tmr = 48 * 68
say(f"   R12 1.0 k: fast charge {iset:.2f} A; R15 1.2 k: input limit in ILIM mode {ilim:.2f} A; USB500 mode 0.50 A")
sysload = 0.09
say(f"   on a 500 mA port: cell gets about {0.5 - sysload:.2f} A (system load {sysload} A est.)")
say(f"   R16 68 k: precharge timer {tmr / 60:.0f} min, fast-charge timer {10 * tmr / 3600:.1f} h")
lo, hi = 2.10 / 75e-6, 0.30 / 75e-6
say(f"   TS: NTC between {hi / 1e3:.1f} k and {lo / 1e3:.1f} k allowed -> with TH1 10 k B3950: "
    f"{t_of_r(10e3, 3950, lo):.1f} C to {t_of_r(10e3, 3950, hi):.1f} C (firmware narrows to 5-43 C)")
for vb in (3.0, 3.6, 4.1):
    say(f"   charger loss at 5.0 V in, {iset:.2f} A, cell {vb} V: {(5.0 - vb) * iset:.2f} W (fan off while charging)")
say()
say("2. Battery path (2.0 A held by the firmware; 5 A fuses). Resistances (est., 25 C; copper +16 % at 65 C):")
rho1 = 0.49e-3          # ohm per square, 1 oz (35 um) copper at 20 C
r_fuse = 0.0110         # Littelfuse 0466005 cold resistance (est., series about 10-12 mOhm at 5 A)
r_q1 = 0.0100           # CSD25402Q3A at VGS -3.3 to -3.7 V (est. from 8-10 mOhm at -4.5 V)
r_q2 = 0.0046           # CSD17581Q3A at VGS 3.3-3.7 V (est.)
bands = {"VBAT band F.Cu, F2 -> Q1 (34 mm x 3.2 mm)": 34 / 3.2, "VBAT band F.Cu, F1 -> Q1 (35 mm x 3.2 mm)": 35 / 3.2,
         "VBATN B.Cu, J2 -> Q2 (30 mm x 3.0-4.0 mm)": 30 / 3.6, "VBATN B.Cu, J1 -> Q2 (27 mm x 4.0 / 1.2 mm)": 22 / 4.0 + 5 / 1.2,
         "pad stubs, vias (2 x 2 vias, 4 tabs)": 4.0}
for k, sq in bands.items():
    say(f"   {k}: {sq:.1f} squares = {sq * rho1 * 1e3:.1f} mOhm")
for pack, a, b in (("Jauch on J2", "VBAT band F.Cu, F2 -> Q1 (34 mm x 3.2 mm)", "VBATN B.Cu, J2 -> Q2 (30 mm x 3.0-4.0 mm)"),
                   ("USE on J1", "VBAT band F.Cu, F1 -> Q1 (35 mm x 3.2 mm)", "VBATN B.Cu, J1 -> Q2 (27 mm x 4.0 / 1.2 mm)")):
    cu = (bands[a] + bands[b] + bands["pad stubs, vias (2 x 2 vias, 4 tabs)"]) * rho1
    tot = r_fuse + r_q1 + r_q2 + cu
    say(f"   {pack}: fuse {r_fuse * 1e3:.0f} + Q1 {r_q1 * 1e3:.0f} + Q2 {r_q2 * 1e3:.1f} + copper {cu * 1e3:.1f} = {tot * 1e3:.1f} mOhm "
        f"(at 65 C copper: {(tot + cu * 0.16) * 1e3:.1f}); definition: 34 or less")
    for i in (0.67, 1.08, 2.0):
        say(f"      at {i:.2f} A: {i * i * tot * 1e3:.0f} mW in the path")
say("   IPC-2221 width for 2.0 A at 10 K rise, 1 oz outer: "
    f"{(2.0 / (0.048 * 10 ** 0.44)) ** (1 / 0.725) / 1.378 * 0.0254:.2f} mm (the bands are 3.0-4.0 mm; 1.2 mm stubs)")
say(f"   5 A fuse: I2t clears a short in ms; the 1.2 mm stub carries 5 A for that time (est. well within)")
say()
say("3. Heat on the head board (definition 5.7; the cell's own resistance and leads are not on the board):")
logic = {"Low": 0.08, "Medium": 0.10, "High": 0.12}
for sp, i in (("Low", 0.67), ("Medium", 1.08), ("High", 2.0)):
    r = r_fuse + r_q1 + r_q2 + 0.010
    q = logic[sp] + i * i * r
    say(f"   {sp}: battery {i:.2f} A -> path {i * i * r * 1e3:.0f} mW + controller, 3.3 V converter, ring {logic[sp]:.2f} W (def) = {q:.2f} W on the board")
say()
say("4. Fan supply switch Q1 soft start (as the first revision): R5 100 k, R6 10 k, C4 47 nF gate-drain, Q8 2N7002W")
vg = 3.7 * 100 / 110
say(f"   gate drive at 3.7 V: {vg:.2f} V (91 %); slew about I_g / C4 = {(3.7 - 2.0) / 10e3 / 47e-9 / 1e3:.1f} V/ms (plateau 2.0 V est.)")
say(f"   ramp to 3.7 V in about {3.7 / ((3.7 - 2.0) / 10e3 / 47e-9) * 1e3:.2f} ms; into the fan board's input capacitance "
    f"(about 66 uF est.): {66e-6 * (3.7 - 2.0) / 10e3 / 47e-9:.2f} A")
say()
say("5. Sensors RT1, RT2 (10 k B3950 0402) with 10 k 0.1 % to 3.3 V, ESP32-C3 ADC (11 dB, 0-2.5 V usable est.)")
for t in (0, 25, 45, 55, 60, 85):
    r = ntc(10e3, 3950, t)
    v = 3.3 * r / (r + 10e3)
    dv = 3.3 * (ntc(10e3, 3950, t + 0.5) / (ntc(10e3, 3950, t + 0.5) + 10e3) - ntc(10e3, 3950, t - 0.5) / (ntc(10e3, 3950, t - 0.5) + 10e3))
    say(f"   {t:3d} C: NTC {r / 1e3:6.2f} k -> {v:.2f} V, {dv * 1e3:+.1f} mV/K")
say("   BATSENSE 100 k / 100 k: 4.2 V -> 2.10 V, 3.0 V -> 1.50 V; source 50 k with 100 nF (5 ms): sample slowly")
say()
say("6. I2C: 4.7 k pull-ups both sides of the isolator (Q12/Q13 2N7002W, gates on +3V3_SW)")
c_ctrl = 5 + 5 + 5 + 10 + 15
say(f"   controller side about {c_ctrl} pF (module, AW9523B, LIS2DH12, two FET drains, tracks; est.): rise 0.85 RC = "
    f"{0.85 * 4.7e3 * c_ctrl * 1e-12 * 1e9:.0f} ns")
say(f"   cable side 115 pF (def): {0.85 * 4.7e3 * 115e-12 * 1e9:.0f} ns (standard mode allows 1000 ns: 100 kHz)")
say("   +3V3_SW off: gate 0 V, the FETs are off and their body diodes point from cable side to controller side; an")
say("   unpowered fan board (lines at 0 V) cannot pull the controller's lines below about 3.3 V - 0 = no conduction")
say()
say("7. Light ring (AW9523B, ISEL 1/2: 18.5 mA full scale per port, DS recalled): white port 10 mA = 4 x 2.5 mA,")
say("   amber and red 2.5 mA; all on: 45 mA from 3.3 V. Headroom white: 3.3 - 2.75 (Vf est.) - 0.08 (33 ohm) = 0.47 V")
say()
say("8. Buzzer: SN74LVC1G132 NAND-Schmitt RC oscillator, R47 56 k, C28 4.7 nF (thresholds 1.75 / 1.0 V at 3.3 V, est.)")
vtp, vtn = 1.75, 1.0
rc = 56e3 * 4.7e-9
per = rc * (math.log((3.3 - vtn) / (3.3 - vtp)) + math.log(vtp / vtn))
def f_osc(vp, vn):
    return 1 / (rc * (math.log((3.3 - vn) / (3.3 - vp)) + math.log(vp / vn)))


say(f"   period {per * 1e6:.0f} us -> {1 / per / 1e3:.2f} kHz typical; spread with hysteresis 0.4-1.2 V "
    f"(VT+ 1.6 / VT- 1.2 to VT+ 2.0 / VT- 0.8, est.): {f_osc(2.0, 0.8) / 1e3:.1f} to {f_osc(1.6, 1.2) / 1e3:.1f} kHz "
    "(transducer peak 4 kHz: quieter off it, never silent)")
say(f"   coil current through Q9 + R49 22 ohm (coil about 16 ohm, est.): peak {3.3 / 38:.3f} A, average about {3.3 / 38 / 2:.3f} A while sounding")
say()
say("9. 3.3 V buck-boost TPS63001 with L1 2.2 uH (DFE252010F, 2.3 A rated, 97 mOhm): load 80 mA typical, 0.35-0.43 A")
say("   radio peaks (est.); switch limit about 1.7 A (DS recalled); inductor loss at 0.1 A rms: "
    f"{0.1 ** 2 * 0.097 * 1e3:.1f} mW, at 0.43 A: {0.43 ** 2 * 0.097 * 1e3:.0f} mW")
open(__file__.replace("head_calcs.py", "head_calcs.out"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
