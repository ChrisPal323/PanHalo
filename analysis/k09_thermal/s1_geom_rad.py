"""K09 script 1: dome geometry/mass and radiation view-factor numbers."""
import math

SIG = 5.670374e-8

# ---------------- dome geometry (silhouette-study parameters) ----------------
a = 0.150          # glass edge radius, m
r_hole = 0.055     # hole radius (dia 110); also report 0.052 (dia 104)
rise = 0.055       # rise of glass at hole edge above rim plane


def sphere_R(a, h):
    return (a * a + h * h) / (2 * h)


def solve_H(a, r_hole, rise):
    lo, hi = rise, rise + 0.06
    for _ in range(80):
        H = 0.5 * (lo + hi)
        R = sphere_R(a, H)
        z = math.sqrt(R * R - r_hole ** 2) - (R - H)
        if z > rise:
            hi = H
        else:
            lo = H
    return H


for rh in (0.052, 0.055):
    H = solve_H(a, rh, rise)
    R = sphere_R(a, H)
    A_zone = 2 * math.pi * R * rise            # sphere zone area between rim plane and hole plane
    A_cap_full = math.pi * (a * a + H * H)
    print(f"hole r={rh*1e3:.0f} mm: apex sag H={H*1e3:.1f} mm, R_sph={R*1e3:.1f} mm, "
          f"zone area={A_zone:.4f} m2, full cap={A_cap_full:.4f} m2, hole plane area={math.pi*rh**2:.4f}")

H = solve_H(a, 0.055, rise)
R = sphere_R(a, H)
A_dome = 2 * math.pi * R * rise
print("\nDome area used for mass:", round(A_dome, 4), "m2")

# flat disc reference (300 mm disc with 110 hole)
A_flat = math.pi * (a * a - 0.055 ** 2)
print("Flat disc area:", round(A_flat, 4))

mats = [
    # name, density kg/m3, thickness mm
    ("Tempered soda-lime 4.0", 2500, 4.0),
    ("Tempered soda-lime 3.2", 2500, 3.2),
    ("Borosilicate 3.3 pressed 4.0", 2230, 4.0),
    ("Borosilicate 3.3 pressed 5.0", 2230, 5.0),
    ("Glass-ceramic (LAS) 4.0", 2550, 4.0),
    ("PC 3.0", 1200, 3.0),
    ("Tritan 3.0", 1180, 3.0),
    ("PCTG 3.0", 1230, 3.0),
    ("PMP/TPX 3.0", 833, 3.0),
    ("PSU 3.0", 1240, 3.0),
    ("PES 3.0", 1370, 3.0),
    ("PPSU 3.0", 1290, 3.0),
    ("PPSU 2.5", 1290, 2.5),
    ("PEI 3.0", 1270, 3.0),
    ("Clear LSR 4.0", 1100, 4.0),
    ("Stainless 304 0.5 (opaque mule)", 7900, 0.5),
]
print("\nDome mass (area %.4f m2):" % A_dome)
for n, rho, t in mats:
    print(f"  {n:34s} {A_dome * t * 1e-3 * rho * 1e3:6.0f} g")

# dome volume + pan volume -> residence time
V_cap = math.pi * H / 6 * (3 * a * a + H * H)
Rf, Rr, Hp = 0.120, 0.140, 0.050
V_pan = math.pi * Hp / 3 * (Rf * Rf + Rf * Rr + Rr * Rr)
print(f"\nV_cap={V_cap*1e3:.2f} L, V_pan={V_pan*1e3:.2f} L, total={1e3*(V_cap+V_pan):.2f} L")
for Q in (3, 5, 7.5):
    V = (V_cap + V_pan) * 1e3 - 0.6
    print(f"  Q={Q} L/s: residence time {V/Q:.2f} s, air changes/min {60*Q/V:.0f}")

# ---------------- blackbody numbers ----------------
print("\nBlackbody emissive power:")
for Tc in (25, 60, 100, 120, 150, 180, 200, 230, 250, 260, 290, 320):
    T = Tc + 273.15
    print(f"  {Tc:4d} C: {SIG*T**4:7.0f} W/m2 ; Wien peak {2898/T:5.2f} um")


# fraction of blackbody radiation below lambda (series formula)
def bb_fraction(lam_um, T):
    c2 = 14387.77  # um K
    z = c2 / (lam_um * T)
    s = 0.0
    for n in range(1, 200):
        s += math.exp(-n * z) / n * (z ** 3 + 3 * z * z / n + 6 * z / n ** 2 + 6 / n ** 3)
    return 15 / math.pi ** 4 * s


print("\nFraction of pan emission at wavelengths shorter than glass cut-offs:")
for Tc in (230, 260, 290):
    T = Tc + 273.15
    print(f"  {Tc} C: <2.7um {bb_fraction(2.7,T)*100:.2f}% ; <4.5um {bb_fraction(4.5,T)*100:.1f}% ; <5 um {bb_fraction(5,T)*100:.1f}%")


# ---------------- view factors ----------------
def F_disc_disc(r1, r2, h):
    """coaxial parallel discs, F from disc1 (radius r1) to disc2 (radius r2), separation h"""
    R1, R2 = r1 / h, r2 / h
    S = 1 + (1 + R2 * R2) / (R1 * R1)
    return 0.5 * (S - math.sqrt(S * S - 4 * (r2 / r1) ** 2))


print("\nView factor: small tray (r=46 mm) -> pan floor disc (r=120) and -> pan opening-equivalent disc (r=140 at floor level)")
print(" h_mm  F(tray->floor120)  F(point on axis->floor120)  F(tray->140)")
for h_mm in (50, 65, 80, 95, 110):
    h = h_mm * 1e-3
    F_t = F_disc_disc(0.046, 0.120, h)
    F_p = 0.12 ** 2 / (0.12 ** 2 + h * h)
    F_t140 = F_disc_disc(0.046, 0.140, h)
    print(f" {h_mm:4d}   {F_t:6.3f}             {F_p:6.3f}                    {F_t140:6.3f}")

print("\nIrradiation on tray underside G = F*eps_p*sigma*Tp^4 (W/m2) and absorbed power for tray area 66.5 cm2")
A_t = math.pi * 0.046 ** 2
for eps_p, label in ((0.90, "cast iron / carbon steel / dark nonstick"), (0.45, "stainless with oil film")):
    print(f"  pan emissivity {eps_p} ({label})")
    for Tc in (230, 260, 290):
        T = Tc + 273.15
        row = []
        for h_mm in (50, 65, 80, 110):
            F = F_disc_disc(0.046, 0.120, h_mm * 1e-3)
            G = F * eps_p * SIG * T ** 4
            row.append(f"h={h_mm}: G={G:5.0f} (abs a=0.2: {0.2*G*A_t:4.1f} W, a=0.8: {0.8*G*A_t:4.1f} W)")
        print(f"    Tp={Tc} C  " + " | ".join(row))

# Tray equilibrium temperature: absorbs alpha*G on bottom, loses by convection both sides to gas at Tg and re-radiates
print("\nTray equilibrium temperature (radiative gain vs convection to gas both sides + re-radiation):")


def tray_T(G, alpha, Tg_c, h_bot, h_top, eps_top=0.3, T_sink_top_c=60.0):
    Tg = Tg_c + 273.15
    Ts = T_sink_top_c + 273.15
    lo, hi = Tg, 800.0
    for _ in range(100):
        T = 0.5 * (lo + hi)
        # bottom: absorbs alpha*G, emits alpha*sigma*T^4 (grey), convects
        net = alpha * G - alpha * SIG * T ** 4 - h_bot * (T - Tg) - h_top * (T - Tg) - eps_top * SIG * (T ** 4 - Ts ** 4)
        if net > 0:
            lo = T
        else:
            hi = T
    return T - 273.15


for case, Tp, eps_p, Tg, hb, ht in (
        ("fan on 5 L/s, cast iron 260 C", 260, 0.9, 70, 12, 20),
        ("fan on 5 L/s, cast iron 290 C", 290, 0.9, 80, 12, 20),
        ("fan OFF (soak), cast iron 260 C", 260, 0.9, 150, 6, 3),
        ("fan OFF (soak), cast iron 290 C", 290, 0.9, 165, 6, 3)):
    Tk = Tp + 273.15
    F = F_disc_disc(0.046, 0.120, 0.065)
    # incident from pan (emitted) ; treat pan as grey: G = F*eps*sigma*T^4 + (1-F) * surroundings at ~glass temp 120 C
    G = F * eps_p * SIG * Tk ** 4 + (1 - F) * 0.9 * SIG * (120 + 273.15) ** 4
    out = [f"{case:34s} G={G:5.0f} W/m2:"]
    for alpha in (0.15, 0.3, 0.6, 0.85):
        out.append(f"a={alpha}: {tray_T(G, alpha, Tg, hb, ht):5.0f} C")
    print("  " + "  ".join(out))
