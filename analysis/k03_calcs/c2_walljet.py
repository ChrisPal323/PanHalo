"""Radial wall jet along the dome: integral model, Reynolds/Richardson checks, film dilution."""
import math
import numpy as np
from scipy import integrate, special
from props import *

# ---- Verhoff wall-jet profile integrals
f = lambda e: 1.4794 * e ** (1 / 7) * (1 - special.erf(0.67753 * e))
I1 = integrate.quad(f, 0, 12)[0]
I2 = integrate.quad(lambda e: f(e) ** 2, 0, 12)[0]
es = np.linspace(1e-4, 3, 30001)
fm = f(es)
print(f"Verhoff profile: I1={I1:.4f} I2={I2:.4f} max f={fm.max():.4f} at eta={es[fm.argmax()]:.3f} f(1)={f(1.0):.4f}")
# scalar profile for adiabatic wall: g = exp(-ln2*(eta/1.1)^2)
g = lambda e: math.exp(-math.log(2) * (e / 1.1) ** 2)
Iuc = integrate.quad(lambda e: f(e) * g(e), 0, 12)[0]
print(f"I_uc (velocity x scalar)={Iuc:.4f}  wall-to-mixed-mean ratio I1/Iuc={I1/Iuc:.3f}")


# ---- dome geometry path: flat ceiling from r0 to r_flat, then quarter ellipse to (R_rim, H below)
def dome_path(r0, r_flat=66e-3, R_rim=140e-3, H=65e-3, n=2000):
    """return arrays s, r, Rc (radius of curvature) along inner glass from r0 to rim"""
    pts = []
    if r0 < r_flat:
        for x in np.linspace(r0, r_flat, 50, endpoint=False):
            pts.append((x, 0.0))
    a = R_rim - r_flat
    b = H
    t0 = 0.0
    if r0 > r_flat:
        t0 = math.asin(min(1.0, (r0 - r_flat) / a))
    for t in np.linspace(t0, math.pi / 2, n):
        pts.append((r_flat + a * math.sin(t), -b * (1 - math.cos(t))))
    pts = np.array(pts)
    ds = np.hypot(np.diff(pts[:, 0]), np.diff(pts[:, 1]))
    s = np.concatenate([[0], np.cumsum(ds)])
    return s, pts[:, 0], pts[:, 1]


def walljet(Q_aw, r0, b, T_jet=25.0, T_dome=100.0, k_spread=0.09, cf=0.012, core_len=6.0, H=65e-3, verbose=False):
    s, r, z = dome_path(r0, H=H)
    nu = nu_air(T_jet)
    U0 = Q_aw / (2 * math.pi * r0 * b)
    M0 = Q_aw * U0
    sc = core_len * b
    out = []
    M = M0
    lam = 1.0
    y_c = None
    for i in range(len(s)):
        if i > 0:
            dsi = s[i] - s[i - 1]
        else:
            dsi = 0.0
        if s[i] <= sc:
            um = U0
            y = lam * b * r0 / (r[i] * I2)     # momentum-equivalent half width
            y_c = y
            s_c_actual = s[i]
        else:
            y = y_c + k_spread * (s[i] - s_c_actual)
            um = math.sqrt(lam * M0 / (2 * math.pi * r[i] * y * I2))
            um = min(um, U0)
        # friction loss
        lam -= cf * dsi / (2 * y * I2) * lam
        Q = 2 * math.pi * r[i] * um * y * I1
        Q = max(Q, Q_aw)
        out.append((s[i], r[i], z[i], um, y, Q, lam))
    out = np.array(out)
    return U0, out


def report(Q_aw, r0, b, T_dome=100.0, **kw):
    U0, o = walljet(Q_aw, r0, b, **kw)
    nu = nu_air(25.0)
    Re_b = U0 * b / nu
    gp = G * (rho_air(25.0) - rho_air(T_dome)) / rho_air(25.0)
    res = {}
    for frac in (0.25, 0.5, 0.75, 1.0):
        i = min(len(o) - 1, int(frac * (len(o) - 1)))
        s, r, z, um, y, Q, lam = o[i]
        dil = Q / Q_aw
        cw = min(1.0, (I1 / Iuc) / dil)
        # local temperature excess fraction ~ cw ; local reduced gravity
        Ri = gp * cw * y / um ** 2
        res[frac] = (s, r, um, y, dil, cw, Ri, lam)
    return U0, Re_b, res


print("\nPath length from r0=64 mm to rim (r_flat=66, R_rim=140, H=65):", dome_path(0.064)[0][-1])
print("Path length from r0=72 mm to rim:", dome_path(0.072)[0][-1])
print("Path length H=55:", dome_path(0.064, H=55e-3)[0][-1])

print("\n=== Turbulent integral model (k=0.09, cf=0.012, core 6b) ===")
for r0 in (0.064, 0.072):
    for b in (0.003, 0.004, 0.005, 0.006):
        for Q_aw in (1.6e-3, 2.4e-3, 4.0e-3, 6.0e-3):
            U0, Re_b, res = report(Q_aw, r0, b)
            s, r, um, y, dil, cw, Ri, lam = res[1.0]
            sm, rm, umm, ym, dilm, cwm, Rim, lamm = res[0.5]
            print(f"r0={r0*1e3:.0f} b={b*1e3:.0f} Qaw={Q_aw*1e3:.1f} L/s: U0={U0:.2f} Re_b={Re_b:4.0f} q0={0.5*rho_air(25)*U0**2:.2f}Pa | mid(s={sm*1e3:.0f}mm r={rm*1e3:.0f}): um={umm:.2f} y={ym*1e3:.1f} dil={dilm:.2f} cw={cwm:.2f} Ri={Rim:.4f} | rim(s={s*1e3:.0f}): um={um:.2f} ({um/U0:.2f}U0) y={y*1e3:.1f}mm dil={dil:.2f} cw={cw:.2f} Ri={Ri:.4f} lam={lam:.2f}")
        print()

print("=== Sensitivity: spreading rate 0.07 / 0.09 / 0.12 (concave wall), b=4, r0=64, Qaw=4 ===")
for k in (0.07, 0.09, 0.12, 0.15):
    U0, Re_b, res = report(4.0e-3, 0.064, 0.004, k_spread=k)
    s, r, um, y, dil, cw, Ri, lam = res[1.0]
    print(f"k={k}: rim um={um:.2f} ({um/U0:.2f}U0) y={y*1e3:.1f} dil={dil:.2f} cw={cw:.2f}")

print("\n=== Film profile along path, b=4, r0=64, Qaw=4.0 L/s ===")
U0, o = walljet(4.0e-3, 0.064, 0.004)
for i in range(0, len(o), len(o) // 12):
    s, r, z, um, y, Q, lam = o[i]
    dil = Q / 4.0e-3
    cw = min(1.0, (I1 / Iuc) / dil)
    print(f"s={s*1e3:6.1f} r={r*1e3:6.1f} z={z*1e3:6.1f} um={um:.2f} y={y*1e3:5.2f} dil={dil:.2f} cw={cw:.2f}")

print("\n=== Slot Reynolds number Re_b = Q/(2 pi r0 nu): independent of b ===")
for r0 in (0.055, 0.064, 0.072):
    for Q in (1.6e-3, 2.4e-3, 4.0e-3, 6.0e-3):
        for T in (25, 80):
            print(f"r0={r0*1e3:.0f} Q={Q*1e3:.1f} T={T}: Re_b={Q/(2*math.pi*r0*nu_air(T)):.0f}", end=" | ")
        print()

print("\n=== Centrifugal vs buoyancy on concave dome: u^2/Rc vs g' ===")
for um in (0.3, 0.5, 1.0, 1.5):
    for Rc in (0.057, 0.084):
        print(f"um={um} Rc={Rc*1e3:.0f}mm u2/Rc={um**2/Rc:.1f} m/s2 (g' ~ {G*(rho_air(25)-rho_air(100))/rho_air(25):.2f})")

print("\n=== Grimitlyn-type separation distance x_s = 0.4 m sqrt(A0)/sqrt(n Ar0) (LOW confidence coefficients) ===")
for b in (0.003, 0.004, 0.006):
    for Q in (1.6e-3, 2.4e-3, 4.0e-3, 6.0e-3):
        r0 = 0.064
        A0 = 2 * math.pi * r0 * b
        U0 = Q / A0
        Tm = 0.5 * (25 + 100) + 273.15
        Ar0 = G * (100 - 25) / Tm * math.sqrt(A0) / U0 ** 2
        xs = 0.4 * 1.3 * math.sqrt(A0) / math.sqrt(1.1 * Ar0)
        print(f"b={b*1e3:.0f} Q={Q*1e3:.1f}: U0={U0:.2f} Ar0={Ar0:.4f} x_s={xs*1e3:.0f} mm")

print("\n=== Laminar viscous layer thickness at rim: 5 sqrt(nu s/U0) ===")
for U0 in (1.0, 1.5, 2.5, 3.5):
    print(f"U0={U0}: delta_BL={5*math.sqrt(nu_air(40)*0.111/U0)*1e3:.1f} mm ; inviscid thickness b r0/r for b=4: {4*64/140:.1f} mm")

print("\n=== Glauert laminar radial wall jet similarity (far field) check ===")
for (Q, b) in ((2.4e-3, 0.004), (4.0e-3, 0.004), (4.0e-3, 0.003)):
    r0 = 0.064
    U0 = Q / (2 * math.pi * r0 * b)
    F = 0.5 * r0 ** 2 * U0 ** 3 * b ** 2
    nu = nu_air(40)
    for r in (0.1, 0.14, 0.3):
        um = math.sqrt(15 * F / (2 * nu * r ** 3)) * 2 ** (-5 / 3)
        delta = 2.029 / (135 * F / (32 * nu ** 3 * r ** 5)) ** 0.25
        print(f"Q={Q*1e3:.1f} b={b*1e3:.0f} U0={U0:.2f}: r={r}: um_sim={um:.2f} m/s (um/U0={um/U0:.2f}) y_max={delta*1e3:.2f} mm")

print("\n=== Droplet response: relaxation time, stopping distance, settling velocity (oil 900 kg/m3, air 80C) ===")
mu = mu_air(80)
for d in (0.1e-6, 0.3e-6, 1e-6, 3e-6, 5e-6, 10e-6, 30e-6, 100e-6, 300e-6, 1000e-6):
    lam_mfp = 0.0664e-6 * (353.15 / 293.15) * (1.0)  # mean free path approx at 80C
    Kn = 2 * lam_mfp / d
    Cc = 1 + Kn * (1.257 + 0.4 * math.exp(-1.1 / Kn))
    tau = 900 * d ** 2 * Cc / (18 * mu)
    vts = tau * G
    # Reynolds correction for large droplets (Schiller-Naumann iteration)
    v = vts
    for _ in range(50):
        Re = rho_air(80) * v * d / mu
        fcorr = 1 + 0.15 * Re ** 0.687 if Re > 0 else 1
        v = vts / fcorr
    print(f"d={d*1e6:7.1f} um: tau={tau:.3e} s  v_settle={v*1e3:9.4f} mm/s  stop dist at 2 m/s={tau*2*1e3:9.4f} mm (Stokes)")

print("\n=== Mesh impaction: Stk on wire d_w, U through mesh ===")
for dw in (0.4e-3, 0.2e-3, 0.1e-3):
    for U in (1.0, 2.0, 4.0):
        row = []
        for d in (1e-6, 2e-6, 3e-6, 5e-6, 10e-6, 20e-6):
            tau = 900 * d ** 2 / (18 * mu)
            Stk = tau * U / dw
            eta = (Stk / (Stk + 0.25)) ** 2 if Stk > 0.08 else 0.0
            row.append(f"{d*1e6:.0f}um:Stk={Stk:.2f},eta={eta:.2f}")
        print(f"dw={dw*1e3:.1f}mm U={U}: " + " ".join(row))
