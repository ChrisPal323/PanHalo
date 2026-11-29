#!/usr/bin/env python3
"""Probe board M-E04 (P1): the numbers of DESIGN.md section 3, computed.

    python3 calcs.py            (plain Python 3; writes reports/calcs.txt)

The neck is treated as a straight fin (FR-4 0.8 mm thick, 2.0 mm wide, 10 mm long, two copper tracks of 35 um, one
on each face), cooled by the air on all four sides, with the board's body at its root. The sensor at the tip reads
the tip; the reading error is the fraction 1 / cosh(mL) of the body-to-air difference (adiabatic tip, est.).
Material data (est.): copper 390 W/mK; FR-4 in plane 0.8 W/mK, 1,900 kg/m3, 1,150 J/kgK.
The NTC and the fan board's input are as the Hall board's (hall_board/calcs.py section 3).
"""
import math
import os

OUT = []


def out(s=""):
    OUT.append(s)
    print(s)


K_CU, K_FR, T_CU = 390.0, 0.8, 35e-6
W, T, L = 2.0e-3, 0.8e-3, 10e-3
P = 2 * (W + T)
A_FR = W * T
out("1. NECK AS A FIN: reading error as a share of (body temperature - air temperature)")
out(f"   {'tracks (mm)':12s}" + "".join(f"   h={h:3d} W/m2K" for h in (30, 50, 100, 200)))
res = {}
for wt in (0.10, 0.13, 0.15, 0.20):
    kA = K_FR * A_FR + 2 * K_CU * wt * 1e-3 * T_CU
    row = []
    for h in (30, 50, 100, 200):
        m = math.sqrt(h * P / kA)
        row.append(1 / math.cosh(m * L))
    res[wt] = row
    out(f"   {wt:5.2f}       " + "".join(f"   {e * 100:10.1f} %" for e in row))
out("   (h: about 30 in still air, 50-100 in the fan's air at 2-5 m/s, est.; the definition's 'within about 10 %')")
out(f"   0.15 mm tracks (the JLC rule file's minimum here) against 0.13: +{(res[0.15][1] - res[0.13][1]) * 100:.1f} points "
    f"at h 50, +{(res[0.15][2] - res[0.13][2]) * 100:.1f} at h 100")
out("   example: exhaust air 110 C, probe body 95 C (est.): at h 100 the tip reads "
    f"{110 - 15 * res[0.15][2]:.1f} C (0.15 mm tracks)")

out("\n2. SELF-HEATING AND RESPONSE")
for h in (50, 100):
    kA = K_FR * A_FR + 2 * K_CU * 0.15e-3 * T_CU
    g_fin = math.sqrt(h * P * kA)
    g_tip = h * 2 * (1.0e-3 * 0.5e-3 + 1.0e-3 * 0.5e-3 + 0.5e-3 * 0.5e-3)
    out(f"   h {h}: tip conductance to air about {(g_fin + g_tip) * 1e3:.2f} mW/K (fin + the NTC's own faces); "
        f"0.82 mW (the NTC's highest, at 60 C) warms it {0.82e-3 / (g_fin + g_tip):.2f} K (est.)")
rho_c = 1900 * 1150
for h in (50, 100):
    tau = rho_c * A_FR / (h * P)
    out(f"   time constant of the neck's tip at h {h}: about {tau:.0f} s (est.; the rules act over 20 to 60 s)")

out("\n3. CURRENT")
out("   largest current 0.8 mA (3.3 V over 3.3 k + the NTC at 60 C): any track width carries it")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "calcs.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
