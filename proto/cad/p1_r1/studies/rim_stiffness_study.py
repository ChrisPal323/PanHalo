"""Rim stack (rule 8: 1.0 / 2.0 / 1.0): stiffness and stress of the thin rings.

Run: python3 rim_stiffness_study.py        (numpy only)

Model (estimates):
- Each 1.0 mm 5052 ring is an axisymmetric thin annular plate (Kirchhoff): clamped at the outer screw
  circle (r 165.5, the spacer stack and the nut), free at its inner edge, loaded by a line load at the middle
  of the dome gasket (r 144.5). The general solution w = A + B r^2 + C ln r + E r^2 ln r is solved piecewise.
- Case A, assembly: the spacer stack leaves 5.5 mm between the rings where the free stack (two 1.6 mm
  gaskets and the 3.0 mm flange) is 6.2 mm: 0.7 mm of interference shared by the two rings bending and the
  gaskets squeezing.
- Case B, the lid's weight on one side: half the lid (and a factor 2 for a dynamic set-down) carried at one
  point of the rim's outer edge (r 168) while the dome holds the flange: the seat ring cantilevers from the
  flange's edge (r 150.5) over an effective width of 40 mm (45-degree spread).
- Case C, lifted by the head: the rim parts hang from the clamp ring (the dome pulls the flange up).
- Case D, lifted by one hand at the rim: the clamp must hold the dome flange locally by friction.
Material: 5052-H32, E 70.3 GPa, nu 0.33, yield 193 MPa [standard]; allowable taken as 2/3 of yield.
Silicone 60A gasket: effective compression modulus 10 MPa (wide thin unbonded sheet, est.; range 5-30).
"""
from math import log, pi, sqrt

import numpy as np

E_AL, NU, SY = 70.3e3, 0.33, 193.0
T = 1.0
R_SCREW = 165.5
R_LOAD = 144.5
M_LID = 1.278     # kg (CAD mass budget)
M_RIM_HANGING = 0.337  # kg: seat ring, silicone, bands, hardware, lower gasket (CAD), hanging from the clamp ring


def plate(ra, rb, r0, t=T, P=1.0, E=E_AL, nu=NU):
    """Annular plate, free at ra, clamped at rb, line load P (N/mm, downward) at r0.
    Returns w(r) function, deflection at r0, and the max bending stress (MPa)."""
    D = E * t ** 3 / (12 * (1 - nu ** 2))
    E2 = P * r0 / (4 * D)

    def basis(r):
        # w, w', w'' of [1, r^2, ln r, r^2 ln r]
        return (np.array([1, r * r, log(r), r * r * log(r)]),
                np.array([0, 2 * r, 1 / r, 2 * r * log(r) + r]),
                np.array([0, 2, -1 / r ** 2, 2 * log(r) + 3]))
    # unknowns x = [A1, B1, C1, A2, B2, C2]; E1 = 0, E2 known
    M = np.zeros((6, 6))
    rhs = np.zeros(6)
    w, w1, w2 = basis(ra)
    # free edge: M_r = 0 -> w'' + nu w'/r = 0 (inner segment, E1 = 0)
    M[0, 0:3] = (w2 + nu * w1 / ra)[0:3]
    for k, (fa, fb) in enumerate(zip(basis(r0), basis(r0))):
        M[1 + k, 0:3] = fa[0:3]
        M[1 + k, 3:6] = -fb[0:3]
        rhs[1 + k] = fb[3] * E2
    w, w1, _ = basis(rb)
    M[4, 3:6] = w[0:3]
    rhs[4] = -w[3] * E2
    M[5, 3:6] = w1[0:3]
    rhs[5] = -w1[3] * E2
    x = np.linalg.solve(M, rhs)

    def coeffs(r):
        return (np.array([x[0], x[1], x[2], 0.0]) if r <= r0 else np.array([x[3], x[4], x[5], E2]))

    def wfun(r):
        return float(coeffs(r) @ basis(r)[0])
    smax = 0.0
    for r in np.linspace(ra, rb, 400):
        c = coeffs(r)
        _, d1, d2 = basis(r)
        wp, wpp = c @ d1, c @ d2
        Mr = -D * (wpp + nu * wp / r)
        Mt = -D * (wp / r + nu * wpp)
        smax = max(smax, 6 * abs(Mr) / t ** 2, 6 * abs(Mt) / t ** 2)
    return wfun, wfun(r0), smax


def case_a(delta=0.7, E_gasket=10.0):
    # stiffness of each ring (total force / deflection at the load line)
    out = {}
    for name, ra in (("seat ring", 114.0), ("clamp ring", 140.5)):
        _, w0, s = plate(ra, R_SCREW, R_LOAD, P=1.0)
        F_per_P = 2 * pi * R_LOAD * 1.0
        out[name] = dict(k=F_per_P / w0, s_per_N=s / F_per_P)
    A_g = pi * (150.5 ** 2 - 140.3 ** 2)          # the narrower (upper) gasket area governs
    k_g = E_gasket * A_g / (2 * 1.6)              # two gaskets in series
    k_tot = 1.0 / (1 / out["seat ring"]["k"] + 1 / out["clamp ring"]["k"] + 1 / k_g)
    F = delta * k_tot
    res = dict(F=F, squeeze=F / k_g, k_g=k_g)
    for name in out:
        res[name] = dict(k=out[name]["k"], defl=F / out[name]["k"], stress=F * out[name]["s_per_N"])
    res["pressure"] = F / A_g
    return res


def case_b(m=M_LID, dyn=2.0, b_eff=40.0, L=168.0 - 150.5):
    F = m * 9.81 / 2 * dyn
    I = b_eff * T ** 3 / 12
    d = F * L ** 3 / (3 * E_AL * I)
    s = F * L * (T / 2) / I
    return dict(F=F, defl=d, stress=s)


def case_c(m=M_RIM_HANGING, dyn=3.0):
    F = m * 9.81 * dyn
    return dict(F=F, line=F / (2 * pi * R_LOAD))


def case_d(F_clamp, m=M_LID, dyn=2.0, arc=100.0, mu=0.5):
    hold = F_clamp / (2 * pi * R_LOAD) * arc * mu
    return dict(load=m * 9.81 * dyn, hold=hold)


if __name__ == "__main__":
    print("Rim rings 5052 1.0 mm: allowable stress %.0f MPa (2/3 of yield %.0f)" % (SY * 2 / 3, SY))
    for Eg in (5.0, 10.0, 30.0):
        for dl in (0.7, 0.4):
            a = case_a(dl, Eg)
            print("A  interference %.1f, gasket E_c %4.0f MPa: clamp force %5.0f N (%.3f MPa on the gasket, squeeze %.3f mm);"
                  " seat ring %.3f mm / %5.1f MPa; clamp ring %.3f mm / %5.1f MPa" % (
                      dl, Eg, a["F"], a["pressure"], a["squeeze"], a["seat ring"]["defl"], a["seat ring"]["stress"],
                      a["clamp ring"]["defl"], a["clamp ring"]["stress"]))
    b = case_b()
    print("B  lid's weight on one side (x2 dynamic): %.1f N at the rim edge: seat ring tip %.3f mm, %.1f MPa" % (b["F"], b["defl"], b["stress"]))
    c = case_c()
    print("C  lifted by the head: rim parts hang from the clamp ring: %.1f N (x3), %.4f N/mm against the preload" % (c["F"], c["line"]))
    a = case_a(0.7, 10.0)
    d = case_d(a["F"])
    print("D  lifted by one hand at the rim: load %.1f N (x2); friction hold over 100 mm of arc %.1f N" % (d["load"], d["hold"]))
    _, w0, s = plate(114.0, R_SCREW, R_LOAD, P=1.0)
    print("   ring stiffness (seat ring, line load at r 144.5): %.0f N/mm total" % (2 * pi * R_LOAD / w0))
