#!/usr/bin/env python3
"""Hall board M-E03 (P1, revision 2 design): every number of DESIGN.md section 3, computed.

    python3 calcs.py            (plain Python 3; writes reports/calcs.txt)

Sources: TI TMAG5231 data sheet SLYS042D (Sept 2022) [DS]; design definition docs/P1_architecture_r2.md [DEF] and its
check script docs/P1_r2_checks.py (the field model of the lower-lid definition, copied below unchanged) [CHK];
Murata NCU15XH103F6SRC (10 k, B25/50 3380 K, -55..150 C) [WEB 28 Nov]; the fan board's inputs
(fan_board/DESIGN.md: 3.3 k 0.1 % pull-up to +3V3_SW, 100 nF, ADS1115 at 4.096 V full scale) [FB].
(est.) marks an estimate.
"""
import math
import os

OUT = []


def out(s=""):
    OUT.append(s)
    print(s)


# ---------------------------------------------------------------- 1. field at the Hall element
def hall_field(gap, off=0.0, hot=1.0, br=1.30):
    """[CHK] Field (mT) of the cartridge magnet (dia 3.18 x 1.59, N42SH) at 'gap' mm above its face, 'off' mm off
    its axis, times the hot factor (Br 1.30 T, off-axis 1 - 1.5 (off/gap)^2, 0.885 at 125 C)."""
    R, t = 3.18 / 2, 1.59
    b = 1000 * br / 2 * ((gap + t) / math.hypot(gap + t, R) - gap / math.hypot(gap, R))
    return b * max(0.0, 1 - 1.5 * (off / gap) ** 2) * hot


BOP_MAX, BRP_MIN = 4.0, 1.2          # mT, TMAG5231Cxx at 25 C [DS 7.6]; typical curves flat to 125 C [DS fig 7-5]
TOP, MAG = 10.8, 7.45                # board top face z, magnet top face z with 3.0 mm glass [DEF 3.3, 3.9]
G42, LOWER = 1.27, 0.5               # 4.2 mm glass puts the magnet 1.27 further away; the lower lid's own 0.5 [CHK]
UP_DEF = dict(lug=0.1, print_hook_to_pocket=0.3, board=0.08, element_depth=0.1)   # [CHK] HALL_UP
OFF = dict(board_in_pocket=0.2, pocket_print=0.3, drum_off_centre=0.6)            # [CHK] HALL_OFF_UP
# the element, from the data sheet: 0.25 +-0.05 above the package's underside [DS fig 8-6]; solder joint under an
# X2SON 0.03 +-0.02 (est.)
EL_NOM, EL_TOL, SOLDER, SOLDER_TOL = 0.25, 0.05, 0.03, 0.02

out("1. FIELD AT THE HALL ELEMENT (lower-lid field model, copied from docs/P1_r2_checks.py)")
el_def = 0.2
el_nom = EL_NOM + SOLDER
el_max = EL_NOM + EL_TOL + SOLDER + SOLDER_TOL
out(f"  element above the board's top face: definition 0.20 (+0.10 tolerance); data sheet {EL_NOM:.2f} +-{EL_TOL:.2f}"
    f" + solder {SOLDER:.2f} +-{SOLDER_TOL:.2f} (est.) = {el_nom:.2f} nominal, {el_max:.2f} at most")
out(f"  element z: {TOP + el_nom:.2f} nominal, {TOP + el_max:.2f} at most (brief 10.8: z 11.5 or lower)")
off_s = 1.0 + sum(OFF.values())
off_r = math.sqrt(1.0 + sum(v * v for v in OFF.values()))
rows = []
for label, el, other in (("definition (element 0.20 + 0.10)", el_def, dict(UP_DEF)),
                         ("data sheet (element 0.28 + 0.07)", el_nom,
                          dict(lug=0.1, print_hook_to_pocket=0.3, board=0.08, element_depth=el_max - el_nom))):
    gap0 = TOP + el - MAG
    s = sum(other.values())
    r = math.sqrt(sum(v * v for v in other.values()))
    for case, g, o, k in (("3.0 mm glass, cold, nominal", gap0, 0.0, 1.0),
                          ("4.2 mm, hot, every tolerance at its worst", gap0 + G42 + LOWER + s, off_s, 0.885),
                          ("4.2 mm, hot, upper lid as root sum of squares", gap0 + G42 + LOWER + r, off_r, 0.885)):
        b = hall_field(g, o, k)
        rows.append((label, case, g, o, b))
        out(f"  {label:34s} {case:46s} gap {g:5.2f}  off {o:3.1f}  {b:5.1f} mT = {b / BOP_MAX:4.2f} x BOP max")
worst = [r for r in rows if r[0].startswith("data") and "worst" in r[1]][0]
out(f"  RESULT: worst case {worst[4]:.2f} mT = {worst[4] / BOP_MAX:.2f} x the 4.0 mT highest operate point "
    f"(brief 10.8 asks 1.4 x): {'MET' if worst[4] >= 1.4 * BOP_MAX else 'NOT MET'}")
# unlocked: the magnet is 11.1 mm away along the rim (2.8 mm glass: 0.12 nearer); z component of a dipole
Br, R, t = 1.30, 1.59, 1.59
V = math.pi * R * R * t
gz = TOP + el_nom - MAG - 0.12
r = math.hypot(gz, 11.1)
c = gz / r
bz = Br * V / (4 * math.pi * r ** 3) * (3 * c * c - 1) * 1000
out(f"  cartridge turned to unlock (magnet 11.1 mm along the rim, {gz:.2f} below): z-field {abs(bz):.2f} mT "
    f"(dipole, est.) against the lowest release point {BRP_MIN} mT: {BRP_MIN / abs(bz):.1f} x margin")
out(f"  (the definition's on-line bound: {hall_field(math.hypot(gz, 11.1)):.2f} mT; the sensor responds to the z "
    f"component only [DS 5-1: orientation Z])")

# ---------------------------------------------------------------- 2. supply and output
out("\n2. HALL SWITCH SUPPLY AND OUTPUT")
icc_avg, icc_pk, t_act, period = 2e-6, 2e-3, 75e-6, 50e-3
r_cable = 2 * 0.1 * 0.213              # 28 AWG copper 0.213 Ohm/m, 100 mm, out and back
out(f"  current: {icc_avg * 1e6:.0f} uA average (3 uA max), {icc_pk * 1e3:.1f} mA peak for {t_act * 1e6:.0f} us every "
    f"{period * 1e3:.0f} ms [DS 7.5]")
out(f"  drop on the 100 mm drum cable ({r_cable * 1000:.0f} mOhm): {icc_pk * r_cable * 1000:.2f} mV at the peak")
c1 = 100e-9 * 0.85                     # X7R 0402 at 100 C and 3.3 V bias (est. -15 %)
out(f"  C1 100 nF X7R (about {c1 * 1e9:.0f} nF hot and biased, est.) alone would carry a full peak with "
    f"{icc_pk * t_act / c1:.2f} V droop; with the cable's {r_cable * 1000:.0f} mOhm in parallel the droop is "
    f"millivolts. TI asks 0.1 uF or more at VCC [DS 9.3]")
i_low = 0.63e-3                         # fan board: R11 10 k + DRVOFF 10 k + 1 k + Q3 gate pull-up [FB]
vol = 0.3 * i_low / 0.5e-3
out(f"  output low into the fan board's pull-ups: {i_low * 1e3:.2f} mA [FB] -> VOL {vol:.2f} V at most (0.3 V at 0.5 mA "
    f"[DS 7.5], scaled), against DRVOFF's 0.83 V low threshold and the 2N7002's 1 V minimum gate threshold")
out(f"  output current limit 5 mA [DS 7.3]: used {i_low / 5e-3 * 100:.0f} %")

# ---------------------------------------------------------------- 3. deck sensor (and the intake probe on J2)
out("\n3. NTC 10 k B 3380 (Murata NCU15XH103F6SRC) ON THE FAN BOARD'S 3.3 k PULL-UP")
B, R25, RPU, VREF = 3380.0, 10e3, 3.3e3, 3.3


def r_ntc(tc):
    return R25 * math.exp(B * (1 / (tc + 273.15) - 1 / 298.15))


lsb = 4.096 / 32768
for tc in (25, 60, 80, 100, 110, 125, 150):
    rn = r_ntc(tc)
    v = VREF * rn / (rn + RPU)
    dv = (VREF * r_ntc(tc + 0.5) / (r_ntc(tc + 0.5) + RPU) - VREF * r_ntc(tc - 0.5) / (r_ntc(tc - 0.5) + RPU))
    i = VREF / (rn + RPU)
    p = i * i * rn
    out(f"  {tc:3d} C: {rn / 1e3:6.2f} k  {v:5.3f} V  {dv * 1e3:6.1f} mV/K = {abs(dv) / lsb:5.0f} LSB/K  "
        f"self-heating {p * 1e3:4.2f} mW -> {p / 1e-3:4.2f} K at 1 mW/K (est.)")
out("  (B25/50 model; the firmware should use Murata's R-T table: at 100 C it gives about 0.97 k (recalled, UNCONFIRMED) against this model's "
    f"{r_ntc(100) / 1e3:.3f} k)")
out("  tolerance: R25 +-1 %, B +-1 % -> about +-0.7 K at 100 C (est. from Murata's tolerance class F)")

# ---------------------------------------------------------------- 4. copper
out("\n4. COPPER")
out("  largest current on the board: 2 mA (the switch's sampling peak); every track 0.20 mm (GND 0.30 mm, the Power-class")
out("  floor): IPC-2221 outer layer, 1 oz, 0.2 mm carries about 0.7 A for 10 K rise (est.): no heating")

os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports"), exist_ok=True)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "calcs.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
