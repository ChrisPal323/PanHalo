"""Review of R4_cartridge.md and R4_cartridge_use.md (first round): own hand calculations, no CAD.
Run:  python3 proto/docs/r4/review/R4_cart/rc_calc.py      writes rc_calc.out next to this file.
Frame: r from the lid axis, z up, mm. (est.) = estimate. Every input is the definition's number unless said.
"""
import os
from math import pi, sqrt, sin, cos, radians, degrees, ceil, asin

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------- 1. the folded lip's tip against the end of the skirt bore
say("1. Lip G11 folded in the skirt bore: where does its tip end? (rigid flap of thickness 0.8 turning about the lower")
say("   rib's outer top corner; its outer top corner touches the bore; the tip's lowest corner is reported)")
BORE, BORE_END = 70.85, -27.0 + 0.2          # the bore's lower edge has R0.2: the straight bore ends 0.2 above z -27.0
T = 0.8


def tip(hinge_r, hinge_z, outer_r, bore=BORE):
    L = outer_r - hinge_r
    room = bore - hinge_r
    # solve L cos th + T sin th = room for th in (0, 90)
    lo, hi = 0.0, pi / 2
    for _ in range(60):
        th = (lo + hi) / 2
        if L * cos(th) + T * sin(th) > room:
            lo = th
        else:
            hi = th
    return degrees(th), hinge_z - L * sin(th), L, room


A_AL, DT = 23.6e-6, 84.0
cases = []
for label, dr_h, dr_lip, a_pa, dz in (
        ("cold, nominal, on the ledge (-0.05)", 0.0, 0.0, None, -0.05),
        ("cold, print large (+0.21 r), lip cut +0.3, on the ledge", 0.21, 0.3, None, -0.05),
        ("cold, print large, lip +0.3, ribs printed 0.3 low, on the ledge", 0.21, 0.3, None, -0.35),
        ("hot 104 C nominal (110 ppm/K), on the ledge", None, None, 110e-6, -0.05),
        ("hot 104 C, 150 ppm/K, print large, lip +0.3, on the ledge", None, None, 150e-6, -0.05)):
    hr, orr = 69.0, 71.8
    if a_pa is None:
        hr, orr = hr + dr_h, orr + dr_lip
    else:
        g = (a_pa - A_AL) * DT
        extra = 0.21 if "large" in label else 0.0
        lipx = 0.3 if "lip +0.3" in label else 0.0
        hr = 69.0 + extra + g * 69.0
        orr = 71.8 + extra + lipx + g * 69.0          # the lip is stretched on the ring: its edge follows the ring
    for raise_by in (0.0, 0.6):
        th, zt, L, room = tip(hr, -24.0 + dz + raise_by, orr)
        cases.append((label, raise_by, th, zt))
        say("   %-62s groove raised %.1f: free %.2f, room %.2f, fold %4.1f deg, tip z %.2f, margin to the bore's end %.2f"
            % (label, raise_by, L, room, th, zt, zt - BORE_END))

# ---------------------------------------------------------------- 2. spokes: real section heights and stress
say("\n2. Spokes: section along the definition's lines (top 1.0 under the cap, underside on the fold tips) and stress")
cap_pts = [(33.25, -14.75), (35.25, -14.75), (38.0, -15.5), (42.0, -15.7), (66.6, -19.08)]


def lin(pts, r):
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        if a <= r <= b:
            return za + (zb - za) * (r - a) / (b - a)


def under(r):
    return -21.0 if r >= 45 else -21.0 + (45 - r) / (45 - 33.25) * 2.25


def width(r):
    if r <= 50:
        return 2.0
    if r >= 64.5:
        return 5.0
    return 2.0 + 3.0 * (r - 50) / 14.5


for F_label, F_tot in (("cup+carbon 30 g x shock 3", 0.030 * 9.81 * 3), ("10 N push on the cup (definition's case)", 10.0)):
    say("   load: %s = %.2f N on three spokes" % (F_label, F_tot))
    for r in (33.25, 35.25, 40.0, 45.0, 50.0, 55.0, 60.0, 64.5, 66.6):
        h = lin(cap_pts, r) - under(r)
        b = width(r)
        arm = r - 33.25
        M = F_tot / 3 * arm if arm > 0 else 0.0
        # guided cantilever (cup cannot tilt with three spokes): moment at each end about half of the free cantilever
        sig_free = M / (b * h * h / 6) if M else 0.0
        say("     r %5.2f: width %.2f, height %.2f, smaller side %.2f; free-cantilever stress %.1f MPa (guided: about %.1f; and at the cup end the guided moment is %.1f MPa)"
            % (r, b, h, min(b, h), sig_free, sig_free / 2, (F_tot / 3 * (64.5 - 33.25) / 2) / (2.0 * 4.0 ** 2 / 6) if r == 33.25 else 0.0))

# ---------------------------------------------------------------- 3. pleat count and the potting beads
say("\n3. Pleat pack dia 134: pleats needed, and the two potting beads against the pack's edge")
n_need = ceil(134.0 / 3.0)
say("   44 pleats at 3.0 cover %.0f mm; the disc is 134: %.1f mm uncovered at each side across the folds; %d pleats cover it" % (44 * 3.0, (134 - 132) / 2, n_need))
chord = 2 * sqrt(67.0 ** 2 - 66.0 ** 2)
say("   with 44 pleats the two strips with no media are crescents %.0f mm long, 1.0 deep (inside the 2.5 potting band: only sealant there)" % chord)
slant = sqrt(1.5 ** 2 + 10.0 ** 2)
say("   strip for 45 pleats: %.0f mm (+10) ; for 44: %.0f mm" % (45 * 2 * slant + 10, 44 * 2 * slant + 10))
crest = 67.2 - 0.5
say("   bead crest r %.2f; pack r 67.0: the pack's edge must pass %.2f mm of interference over each bead (two beads, the first 1.5 mm from the flange end)" % (crest, 67.0 - crest))
for rp in (67.0, 66.6):
    a = pi * (rp - 2.5) ** 2 / 100
    say("   pack r %.1f: open face inside the potting %.1f cm2 (%.1f %% of r 67.0)" % (rp, a, 100 * a / (pi * 64.5 ** 2 / 100)))

# ---------------------------------------------------------------- 4. the cup jams when it is pulled off centre (drawer rule)
say("\n4. Cup in the chimney when the cartridge is pulled by one side: drawer rule, it jams if the pull's offset e > L / (2 mu)")
L_eng = 4.95 - (-13.75)
for mu in (0.3, 0.5, 0.8):
    e = L_eng / (2 * mu)
    frac = e / 68.5
    say("   engaged length %.1f, mu %.1f: jams if e > %.1f mm; the tabs are at r 68.5: the two pulls may differ by %.0f %% at most" % (L_eng, mu, e, 100 * frac))

# ---------------------------------------------------------------- 5. air past the carbon at the edge of the pad discs (laminar annulus)
say("\n5. Air past the carbon round the pad discs (discs cut to dia 64.0 in the cup bore dia 64.5; laminar annulus, x2.5 if off centre)")
MU = 2.15e-5
for dp in (8.0, 15.0, 50.0):
    for h in (0.25, 0.5):
        q = pi * 64.25e-3 * (h * 1e-3) ** 3 * dp / (12 * MU * 15.5e-3) * 1000
        say("   carbon loss %4.0f Pa, gap %.2f: %.3f L/s = %.1f %% of Medium (%.1f %% off centre)" % (dp, h, q, 100 * q / 5.1, 250 * q / 5.1))

# ---------------------------------------------------------------- 6. do the pleats stand? one pleat wall as a plate cantilever from the beaded fold
say("\n6. Pleat walls with pitch beads on the dirty face only: deflection of a wall under the pack's loss")
say("   wall 10 mm from the beaded (dirty) fold to the free clean fold, 0.45 thick; the pressure difference between")
say("   neighbouring channels is taken as the pack's loss at High (34.7 Pa, first build); free channel half-width at the clean face about 1.05 mm")
t = 0.45
for E in (5.0, 20.0, 50.0):
    Dp = E * t ** 3 / (12 * (1 - 0.3 ** 2))
    q = 34.7e-6
    d = q * 10.0 ** 4 / (8 * Dp)
    say("   media bending modulus %4.0f MPa (est., hot PP non-woven is low): tip deflection %.2f mm (%.0f %% of the channel's half-width)" % (E, d, 100 * d / 1.05))

# ---------------------------------------------------------------- 7. flow areas recomputed
say("\n7. Flow areas recomputed by hand (cm2)")
r3 = 2 * pi * 33.0 * 7.25 / 100
out_c = (2 * pi * 33.31 * 7.25 - 3 * 2.0 * 4.0) / 100
h_foot = -13.75 - (-18.75 + (33.25 - 32.19) / 3.75 * 4.99)
in_c = (2 * pi * 32.19 * 7.25 - 3 * 2.0 * h_foot) / 100
say("   r3 entry %.2f; r4 outside the cup %.2f (%+.1f %%); inside the cup wall %.2f (%+.1f %%), spoke foot %.2f high there" % (
    r3, out_c, 100 * (out_c / r3 - 1), in_c, 100 * (in_c / r3 - 1), h_foot))
say("   carbon face pi 3.225^2 = %.2f (r3 33.65: %+.1f %%)" % (pi * 3.225 ** 2, 100 * (pi * 3.225 ** 2 / 33.65 - 1)))
say("   pack open face inside a 2.5 potting ring: dia 134 %.1f, dia 138 %.1f (%+.1f %%)" % (
    pi * 6.45 ** 2, pi * 6.65 ** 2, 100 * (6.45 ** 2 / 6.65 ** 2 - 1)))
say("   face velocity on the carbon at Medium %.2f m/s, High %.2f m/s; superficial residence in 15.5 mm: %.0f / %.0f ms" % (
    5.1e-3 / (pi * 0.03225 ** 2), 7.2e-3 / (pi * 0.03225 ** 2), 15.5 / (5.1e-3 / (pi * 0.03225 ** 2)), 15.5 / (7.2e-3 / (pi * 0.03225 ** 2))))
say("   suction on the pack at High: 35 Pa x %.0f cm2 = %.2f N upward (definition 0.5 N)" % (pi * 6.7 ** 2, 35 * pi * 0.067 ** 2))

# ---------------------------------------------------------------- 8. thermal gaps recomputed
say("\n8. Thermal growth 20 -> 104 C, radial (PA12 110 ppm/K est., bound 150; aluminium 23.6)")
for name, r_n, r_al, tol in (("upper rib r 69.2 / bore 70.85", 69.2, 70.85, 0.21), ("flange r 72.5 / basket 73.65", 72.5, 73.65, 0.22),
                             ("cup r 33.25 / chimney 33.75", 33.25, 33.75, 0.15)):
    for a in (110e-6, 150e-6):
        g = (a - A_AL) * DT * r_n
        say("   %-32s %3.0f ppm/K: growth %.2f, hot gap %.2f, with print large %.2f" % (name, a * 1e6, g, r_al - r_n - g, r_al - r_n - g - tol))
say("   gas (the r3 gas study puts the cartridge at 160 to 166 C; R9 item 8): cup gap with 110 ppm/K at 165 C: %.2f, print large %.2f" % (
    0.5 - (110e-6 - A_AL) * 145 * 33.25, 0.5 - (110e-6 - A_AL) * 145 * 33.25 - 0.15))

# ---------------------------------------------------------------- 9. making-step load on the spokes (cartridge standing on its cup while the dirty face is potted)
say("\n9. Potting the dirty face with the cartridge standing on its cup: a 5 N push of the nozzle at the ring (one spoke takes most)")
for share in (1.0, 0.5):
    M = 5.0 * share * (64.5 - 33.25)
    say("   share %.1f: moment %.0f N mm; stress at the cup end (2.0 x 4.0) %.1f MPa; at the web (5.0 x 3.2) %.1f MPa" % (
        share, M, M / (2.0 * 16 / 6), M / (5.0 * 3.21 ** 2 / 6)))

open(os.path.join(HERE, "rc_calc.out"), "w").write("\n".join(OUT) + "\n")

# ---------------------------------------------------------------- 10. clean-face pitch beads (fix of F2): do lines x = +-X miss the spokes?
say("\n10. Clean-face beads 2 wide, 1.0 high (top z -20.0) along x = +-X, folds parallel to the 0-degree spoke:")
say("    smallest vertical room between a bead's top and a spoke's underside where they cross in plan")
from math import atan2


def spoke_under_full(r):
    if r >= 33.25:
        return under(r)
    return -18.75 + (33.25 - r) / 3.75 * 4.99        # the foot's underside, up to z -13.76 at r 29.5


for X in (15.0, 20.0, 30.0):
    worst = 99.0
    for sx in (-1, 1):
        for xb in [sx * X + d / 10.0 for d in range(-10, 11)]:
            for ang in (0.0, 120.0, 240.0):
                for i in range(0, 375):
                    r = 29.5 + i * 0.1
                    w = width(r) if r >= 33.25 else 2.0
                    cx, cy = r * cos(radians(ang)), r * sin(radians(ang))
                    # the spoke's plan strip: points within w/2 of the radial line
                    nx, ny = -sin(radians(ang)), cos(radians(ang))
                    for s in (-w / 2, 0.0, w / 2):
                        px = cx + s * nx
                        if abs(px - xb) < 0.05 and r <= 66.6:
                            worst = min(worst, spoke_under_full(r) - (-20.0))
    say("    X = %4.1f: smallest room %.2f mm %s" % (X, worst, "(touches)" if worst <= 0.05 else ""))
open(os.path.join(HERE, "rc_calc.out"), "w").write("\n".join(OUT) + "\n")
