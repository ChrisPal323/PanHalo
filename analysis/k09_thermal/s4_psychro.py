"""K09 script 4: psychrometrics of the swept dome + start-up fog estimate."""
import math
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_dome_balance as m

P = 101325.0
RA, RV = 287.05, 461.5


def psat(Tc):
    """Buck (1981) saturation vapour pressure over water, Pa"""
    return 611.21 * math.exp((18.678 - Tc / 234.5) * (Tc / (257.14 + Tc)))


def W_from_pv(pv):
    return 0.62198 * pv / (P - pv)


def pv_from_W(W):
    return W * P / (0.62198 + W)


def dewpoint(pv):
    lo, hi = -20.0, 100.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if psat(mid) > pv:
            hi = mid
        else:
            lo = mid
    return mid


T_amb, RH_amb = 25.0, 0.50
pv_amb = RH_amb * psat(T_amb)
W_amb = W_from_pv(pv_amb)
print(f"Ambient 25 C / 50% RH: pv={pv_amb:.0f} Pa, W={W_amb*1e3:.2f} g/kg, dew point {dewpoint(pv_amb):.1f} C")
print("psat table (kPa):", {t: round(psat(t) / 1e3, 2) for t in (20, 25, 30, 40, 45, 50, 55, 60, 70, 80, 90, 100)})
print("W_sat table (g/kg):", {t: round(W_from_pv(psat(t)) * 1e3, 1) for t in (25, 30, 40, 50, 60, 70, 80, 90)})

print("\nTABLE C1  Dew point of dome/exhaust mixture. Q = fan volumetric flow at 60 C exhaust; vapour volume subtracted.")
print("  mw g/s | " + " | ".join(f"Q={q:>4} L/s: ma g/s  W g/kg  Tdp  RH@60C  vap vol%" for q in (3, 5, 7.5)))
for mw in (0.05, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1.0):
    row = f"  {mw:5.2f}  | "
    cells = []
    for q in (3, 5, 7.5):
        Tex = 333.15
        Qv = mw * 1e-3 * RV * Tex / P
        Qa = q * 1e-3 - Qv
        ma = Qa * P / (RA * Tex)
        W = W_amb + mw * 1e-3 / ma / (1 + W_amb)   # per kg dry air (ma ~ moist ambient air)
        pv = pv_from_W(W)
        cells.append(f"            {ma*1e3:5.2f}  {W*1e3:6.1f}  {dewpoint(pv):4.1f}  {100*pv/psat(60):5.0f}%   {100*Qv/(q*1e-3):4.1f}")
    print(row + " | ".join(cells))

print("\nTABLE C2  Max evaporation (g/s) the through-flow can carry with NO condensation on a surface at T_surf")
print("  T_surf C | " + " | ".join(f"Q={q} L/s" for q in (3, 5, 7.5)))
for Ts in (25, 30, 35, 40, 45, 50, 55, 60, 70, 80):
    Ws = W_from_pv(psat(Ts))
    cells = []
    for q in (3, 5, 7.5):
        # solve mw such that W = Ws with vapour volume accounted (exhaust at 60 C)
        lo, hi = 0.0, 5.0
        for _ in range(60):
            mw = 0.5 * (lo + hi)
            Qv = mw * 1e-3 * RV * 333.15 / P
            ma = max(q * 1e-3 - Qv, 1e-9) * P / (RA * 333.15)
            W = W_amb + mw * 1e-3 / ma
            if W > Ws:
                hi = mw
            else:
                lo = mw
        cells.append(f"{mw:6.2f}")
    print(f"    {Ts:3d}    | " + "  |  ".join(cells))

print("\nTABLE C3  Coupled energy + moisture model (searing, cast iron 240 C, 40% floor covered, air-wash, ambient 25 C/50%)")
print("  mw g/s  Q L/s |  T_exh  T_glass  T_dew  margin(Tgl-Tdp)  RH at exhaust  RH at 45 C spot")
for mw in (0.1, 0.2, 0.3, 0.5, 0.8):
    for q in (3, 5, 7.5):
        r = m.solve(240, q, airwash=True, f_food=0.4, mw_gs=mw)
        ma = r['ma_gs'] * 1e-3
        W = W_amb + mw * 1e-3 / ma
        pv = pv_from_W(W)
        Td = dewpoint(pv)
        print(f"  {mw:4.2f}   {q:4}  |  {r['Tg']:5.0f}   {r['Tgl']:5.0f}   {Td:5.1f}     {r['Tgl']-Td:6.0f}        {100*pv/psat(r['Tg']):5.0f}%        {min(100*pv/psat(45),999):5.0f}%")

# vapour pressure deficit ratio dome vs open pan
print("\nTABLE C4  Evaporation driving force (psat(Ts) - pv_bulk) relative to an open pan in a 25 C / 50% room")
print("  bulk dew point:      " + "  ".join(f"{d:>5} C" for d in (20, 30, 40, 45, 50, 55, 60, 95)))
for Ts in (40, 50, 60, 80, 100):
    row = []
    for d in (20, 30, 40, 45, 50, 55, 60, 95):
        ratio = (psat(Ts) - psat(d)) / (psat(Ts) - pv_amb)
        row.append(f"{ratio:7.2f}")
    print(f"  wet surface {Ts:3d} C:  " + "  ".join(row))

# start-up fog: glass warm-up with fan on from cold glass
print("\nTABLE C5  Glass warm-up from 25 C after the lid goes onto a hot pan (minutes to reach temperature)")
SIG = 5.670374e-8


def warmup(Tp_c, q, f_food, mw, C_gl, eps_pan=0.9):
    # explicit integration using the s2 sub-balances with quasi-steady gas and tray
    from scipy.optimize import fsolve
    Tp = Tp_c + 273.15
    Tw = Tp - 50
    Tamb = 298.15
    Tfood = 333.15
    eps_floor = (1 - f_food) * eps_pan + f_food * 0.95
    E_floor = ((1 - f_food) * eps_pan * SIG * Tp ** 4 + f_food * 0.95 * SIG * Tfood ** 4) / eps_floor
    eps_c = (m.A_F * eps_floor + m.A_W * eps_pan) / (m.A_F + m.A_W)
    E1 = (m.A_F * eps_floor * E_floor + m.A_W * eps_pan * SIG * Tw ** 4) / (m.A_F * eps_floor + m.A_W * eps_pan)
    eps1 = eps_c / (eps_c + (1 - eps_c) * m.A_O / (m.A_F + m.A_W))
    eps_gl = 0.88
    Rtot = (1 - eps1) / (eps1 * m.A_O) + 1 / (m.A_O * 0.9) + (1 - eps_gl) / (eps_gl * m.A_GL)
    Tgl = 298.15
    t = 0.0
    dt = 1.0
    marks = {}
    targets = [40, 45, 50, 55, 60, 70, 80]
    while t < 1800 and len(marks) < len(targets):
        # quasi-steady gas temperature (air-wash if q>0 else closed)
        def gas(Tg):
            Tg = float(Tg[0]) if hasattr(Tg, '__len__') else Tg
            if q > 0:
                ma = max(q * 1e-3 - mw * 1e-3 * RV * Tg / P, 1e-6) * P / (RA * Tg)
                Tfilm = Tg - 0.6 * (Tg - Tamb)
                hi = 13.0
            else:
                ma, Tfilm, hi = 0.0, Tg, 6.0
            src = (10.0 * m.A_F * (1 - f_food) * (Tp - Tg) + 10.0 * m.A_F * f_food * (Tfood - Tg) + 7.0 * m.A_W * (Tw - Tg)
                   + hi * m.A_GL * (Tgl - Tfilm) + mw * 1e-3 * 1900 * (373.15 - Tg))
            return src - ma * 1006 * (Tg - Tamb)
        Tg = fsolve(gas, 330.0)[0]
        if q > 0:
            Tfilm, hi = Tg - 0.6 * (Tg - Tamb), 13.0
        else:
            Tfilm, hi = Tg, 6.0
        Q_rad = (E1 - SIG * Tgl ** 4) / Rtot
        dT = max(Tgl - Tamb, 0.1)
        Q_out = 2.6 * dT ** 0.25 * m.A_GL * dT + eps_gl * SIG * m.A_GL * (Tgl ** 4 - Tamb ** 4)
        dTgl = (Q_rad + 0.2 * (Tw - Tgl) + hi * m.A_GL * (Tfilm - Tgl) - Q_out) / C_gl
        Tgl += dTgl * dt
        t += dt
        for tg in targets:
            if tg not in marks and Tgl - 273.15 >= tg:
                marks[tg] = t / 60
    return marks


for label, kw in (("bare cast iron 230 C preheat, fan 3 L/s, 3.2 mm glass (492 J/K)", dict(Tp_c=230, q=3, f_food=0.0, mw=0.0, C_gl=492)),
                  ("bare cast iron 230 C preheat, fan 3 L/s, 4.0 mm glass (615 J/K)", dict(Tp_c=230, q=3, f_food=0.0, mw=0.0, C_gl=615)),
                  ("bare cast iron 230 C preheat, fan OFF, 4.0 mm glass", dict(Tp_c=230, q=0, f_food=0.0, mw=0.0, C_gl=615)),
                  ("searing 240 C, 40% food, 0.25 g/s, fan 5 L/s, 3.2 mm glass", dict(Tp_c=240, q=5, f_food=0.4, mw=0.25, C_gl=492)),
                  ("searing 240 C, 40% food, 0.25 g/s, fan 5 L/s, 4.0 mm glass", dict(Tp_c=240, q=5, f_food=0.4, mw=0.25, C_gl=615)),
                  ("stainless pan (eps 0.45) 240 C, 40% food, 0.25 g/s, 5 L/s, 4.0 mm", dict(Tp_c=240, q=5, f_food=0.4, mw=0.25, C_gl=615, eps_pan=0.45)),
                  ("gentle: nonstick 160 C, 50% food, 0.15 g/s, fan 3 L/s, 4.0 mm", dict(Tp_c=160, q=3, f_food=0.5, mw=0.15, C_gl=615))):
    mk = warmup(**kw)
    print(f"  {label:68s}: " + ", ".join(f"{k} C @ {v:.1f} min" for k, v in mk.items()))

print("\nBurner-limited evaporation ceiling (all pan heat into evaporation, h_fg 2257 J/g):")
for name, Pin, eff in (("gas 9k BTU/h (2.64 kW)", 2640, 0.38), ("gas 15k BTU/h (4.4 kW)", 4400, 0.35), ("gas 18k BTU/h (5.3 kW)", 5300, 0.35),
                       ("radiant electric 2.1 kW", 2100, 0.74), ("induction 1.8 kW (120 V portable)", 1800, 0.85), ("induction 3.7 kW (240 V zone)", 3700, 0.85)):
    print(f"  {name:36s}: into pan {Pin*eff:5.0f} W -> max {Pin*eff/2257:4.2f} g/s (steam volume at 100 C: {Pin*eff/2257*1.694:4.2f} L/s)")
