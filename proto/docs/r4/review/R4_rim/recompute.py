"""Independent recomputation of the key numbers of proto/docs/r4/R4_rim.md (review R4_rim_review.md).
Pure arithmetic from the definition's stated sizes; no code of the definition is used.
    python3 proto/docs/r4/review/R4_rim/recompute.py
"""
from math import pi, sqrt, tan, radians, ceil

out = []
def row(name, val, note=""):
    s = "%-78s %s  %s" % (name, val, note)
    out.append(s); print(s)

# ---------------- frame (lid_rim.py / params.py of r3)
Z_WEB_BOT, Z_WEB_TOP, Z_ROOF, Z_TOP = -71.0, -69.8, -61.32, -59.32
R_GW_OUT, R_OW_IN = 145.5, 150.8                     # channel between the walls
R_CH, W_CH = 0.5 * (R_GW_OUT + R_OW_IN), R_OW_IN - R_GW_OUT
row("channel mid radius / width", "%.2f / %.2f" % (R_CH, W_CH))

# ---------------- 1. head depth in the countersink (90 deg head in 90 deg csk: lateral offset e lifts the head by e)
d = 3.0
def head_top_under(csk, dk, k, e=0.0):
    band = k - (dk - d) / 2.0                         # cylindrical band above the cone (fasteners.py and the definition draw it)
    cone_top_depth = (csk - dk) / 2.0                 # where the csk diameter equals the head's cone top diameter
    return cone_top_depth - band - e                  # >0 = under flush
heads = {"McMaster 6.0x1.7": (6.0, 1.7), "ISO 10642 sharp 6.72, k 1.86": (6.72, 1.86), "small 5.7x1.45 (est.)": (5.7, 1.45)}
for csk in (6.8, 6.9):
    for nm, (dk, k) in heads.items():
        row("head under flush, csk %.1f, %s" % (csk, nm), "%.2f" % head_top_under(csk, dk, k))
# fasteners.csk_seat(pn, u) returns head_d + 2u: what depth does that really give?
u = 0.2
csk_f = 6.0 + 2 * u
row("fasteners.csk_seat('92125A128', 0.2) -> dia / real head depth in it", "%.2f / %.2f" % (csk_f, head_top_under(csk_f, 6.0, 1.7)),
    "(asked 0.20: the 0.2 band is ignored)")
# misalignment between csk axis and thread axis after the ring is pulled to the best place: holes +-0.1 to bay, bosses +-0.05,
# boss circle +-0.10 on dia (+-0.05 on r): residual per screw up to about 0.15 (est.)
for e in (0.10, 0.15):
    row("head depth with %.2f of csk-to-thread offset: McMaster in 6.8 / ISO sharp in 6.8" % e,
        "%.2f / %.2f" % (head_top_under(6.8, 6.0, 1.7, e), head_top_under(6.8, 6.72, 1.86, e)), "(negative = proud)")

# ---------------- 2. pad, boss, gap
pad, boss, wall_h = 1.25, 7.00, Z_ROOF - Z_WEB_TOP
row("wall height above web top", "%.2f" % wall_h)
row("boss end to pad nominal / least / most", "%.2f / %.2f / %.2f" % (wall_h - boss - pad, (wall_h - 0.05) - boss - pad, (wall_h + 0.05) - (boss - 0.1) - (pad - 0.1)))
row("metal under the head web+pad / cone depth csk 6.8 to 3.4 / plain hole left", "%.2f / %.2f / %.2f" % (1.2 + pad, (6.8 - 3.4) / 2, 1.2 + pad - (6.8 - 3.4) / 2))
row("boss to each wall nominal (dia 4.8 in 5.3)", "%.2f" % ((W_CH - 4.8) / 2))

# ---------------- 3. screw length, engagement, bottoming
L, Ltol, lead_in, point = 8.0, 0.29, 0.4, 0.5
def stack(head_under, Lscr, boss_len, ring_dz):
    z_head = Z_WEB_BOT + head_under
    z_tip = z_head + Lscr
    z_boss = Z_ROOF + ring_dz - boss_len
    eng = (z_tip - point) - (z_boss + lead_in)
    return z_tip, z_boss, eng
zt, zb, e_nom = stack(0.20, L, 7.0, 0.0)
row("screw tip z / boss end z / engaged (nominal)", "%.2f / %.2f / %.2f" % (zt, zb, e_nom))
_, _, e_min = stack(0.04, L - Ltol, 6.9, +0.05)
row("engaged least (short screw, ISO max head, short boss, ring high)", "%.2f" % e_min)
zt_hi, _, _ = stack(0.50, L + Ltol, 7.0, -0.05)
zb_lo = Z_ROOF - 0.05 - 7.0
row("full thread needed from boss end, nominal / worst (long screw, small head, long boss, ring low)", "%.2f / %.2f" % (zt - zb, zt_hi - zb_lo))
row("margin to FULL THREAD 6.5 MIN at worst", "%.2f" % (6.5 - (zt_hi - zb_lo)))
for nm, ch in (("bottoming tap, 1.5 pitches chamfer", 0.75), ("bottoming tap, 2 pitches", 1.0), ("plug tap, 4 pitches", 2.0)):
    full = 7.3 - ch
    row("drill 7.3 full dia, %s: full thread / worst margin" % nm, "%.2f / %.2f" % (full, full - (zt_hi - zb_lo)), "(negative = screw jams in the tap's lead)")
tip = 1.25 / tan(radians(59.0))
row("metal over the drill: full dia / point (118 deg, dia 2.5)", "%.2f / %.2f" % (Z_TOP - (zb + 7.3), Z_TOP - (zb + 7.3 + tip)))
# 10 mm screw (R13's proposal): where would the tip be?
row("M3 x 10 tip z (head 0.2 under) / top face", "%.2f / %.2f" % (Z_WEB_BOT + 0.2 + 10.0, Z_TOP))

# ---------------- 4. strength (est.)
As = 5.03                                             # M3 tensile stress area
row("A2-70 screw: break / proof load", "%.0f / %.0f N" % (As * 700, As * 450))
for T, K in ((0.6, 0.25), (1.0, 0.25), (1.5, 0.25)):
    F = T / (K * 0.003)
    row("hand torque %.1f N m (K %.2f) -> screw tension / screw stress" % (T, K), "%.0f N / %.0f MPa" % (F, F / As))
strip = pi * 3.0 * e_min * 0.875 * 207.0
row("strip load of 6061 thread at least engagement (0.875 pi d L, 207 MPa shear)", "%.0f N" % strip)
A_root = pi / 4 * (4.8 ** 2 - 3.0 ** 2)            # boss root plane: hole there is the tap's lead, up to 3.0
for F in (800.0, 1200.0, 2000.0):
    s = F / A_root
    row("boss root tension at %.0f N: nominal / x Kt 2.6 (R0.2, est.) / x Kt 1.9 (R0.5, est.)" % F, "%.0f / %.0f / %.0f MPa" % (s, 2.6 * s, 1.9 * s), "(6061-T6 yield 276)")
# lateral: boss as a cantilever 7 long, load at mid-length
Zb = pi * (4.8 ** 4 - 3.0 ** 4) / (32 * 4.8)
row("boss section modulus / lateral load to yield at 3.5 mm lever", "%.1f mm3 / %.0f N" % (Zb, Zb * 276 / 3.5))
row("friction before the top ring slides on the walls (12 x 800 N x mu 0.3)", "%.0f N" % (12 * 800 * 0.3))

# ---------------- 5. boss root radius R0.5 with a 0.6 x 45 break on the walls' channel-side top edges at the bays
rb = 2.4
for R, brk in ((0.2, 0.2), (0.5, 0.2), (0.5, 0.5), (0.5, 0.6)):
    # fillet arc centre (rb+R, R) in (radial distance from boss axis, height below plate); wall chamfer line x + h = 2.65 + brk
    c = 2.65 + brk
    # max of x + h on the fillet's quarter arc = rb + R (its two end points)
    gap_line = (c - (rb + R)) / sqrt(2)
    row("root R%.1f, wall break %.1f x 45: least distance root fillet to wall edge (nominal)" % (R, brk), "%.3f" % gap_line)
row("wall land at a bay with a 0.6 break: gland wall (1.2 - 0.6 - 0.2) / outer wall (1.2 - 0.6 - 0.3 V)", "%.1f / %.1f" % (1.2 - 0.6 - 0.2, 1.2 - 0.6 - 0.3))

# ---------------- 6. stop place against the hole
row("boss axis past the hole axis at the stop / screw play in dia 3.4", "0.25 / %.2f" % ((3.4 - 3.0) / 2))

# ---------------- 7. mass of the top ring change (analytic)
rho = 2.70e-3
bosses = 12 * pi / 4 * 4.8 ** 2 * 7.0
holes = 12 * (pi / 4 * 2.5 ** 2 * 7.3 + pi / 3 * 1.25 ** 2 * tip)
csk3 = 418.7                                          # r3 countersinks + holes (definition's solid value)
row("top ring: + bosses - blind holes + filled r3 countersinks", "%+.1f g (definition: 62.3 -> 66.3 = +4.0)" % ((bosses - holes + csk3) * rho))
# seat ring: per screw, r3 web block (equal-area length 6.5 + 2R - W pi/4) minus tapped hole, against r4 stop web + pad - csk
Re = 2.65
def block(len_mid): return (len_mid + 2 * Re - W_CH * pi / 4) * W_CH * wall_h
r3 = block(6.5) - pi / 4 * 2.5 ** 2 * (Z_ROOF - Z_WEB_BOT)
cone = pi / 3 * 1.7 * (3.4 ** 2 + 3.4 * 1.7 + 1.7 ** 2)
r4 = block(2.5) + 6.65 * W_CH * pad - cone - pi / 4 * 3.4 ** 2 * 0.75
row("seat ring per screw r4 - r3, x12", "%+.1f g (definition: 189.2 -> 185.0 = -4.2)" % (12 * (r4 - r3) * rho))

# ---------------- 8. pans and S1
row("pan that seals on the screw circle", "dia %.1f mm = %.2f in" % (2 * R_CH, 2 * R_CH / 25.4))
row("pan band on S1 (10 to 12.5 in, rim radius)", "r %.1f to %.1f" % (5 * 25.4, 6.25 * 25.4))
s1_od = 326.0
for sheet in (500.0, 914.4):
    n = int(sheet // s1_od) ** 2
    row("S1 rings (dia %.0f) from a %.0f mm square sheet" % (s1_od, sheet), "%d" % n)
q = 14.0 / (pi * 2 * R_CH)
row("line load of a 1.4 kg lid on a pan rim at the screw circle", "%.3f N/mm" % q)

# ---------------- 9. heat: clamp change
Lg, da, dT = 4.6, (23.6 - 17.3) * 1e-6, 150.0
row("grip-length mismatch at +150 K (al loop vs stainless, grip 4.6)", "%.1f um -> about %.2f kN at 80 kN/mm (est.)" % (Lg * da * dT * 1e3, Lg * da * dT * 80))

# ---------------- 10. turning the top ring if the tube touches it
Ftube = 0.2 * 2 * pi * 141.3
row("tube on the ring at 0.2 N/mm: normal force / torque to turn the ring (mu 0.5 to 1.0)", "%.0f N / %.1f to %.1f N m" % (Ftube, 0.5 * Ftube * 0.1413, 1.0 * Ftube * 0.1413))
row("travel at r 148 for a 30 deg turn", "%.0f mm" % (radians(30) * 148.15))

open(__file__.replace(".py", ".out"), "w").write("\n".join(out) + "\n")
