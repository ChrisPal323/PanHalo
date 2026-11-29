"""K09 script 2: steady-state lumped energy balance of the ventilated dome.
Unknowns: glass temperature T_gl, mixed dome-gas (= exhaust) temperature T_g, basket-tray temperature T_t.
All temperatures handled in kelvin internally, printed in deg C.
"""
import math
from scipy.optimize import fsolve

SIG = 5.670374e-8
P = 101325.0
RA, RV = 287.05, 461.5
CPA, CPV = 1006.0, 1900.0

# geometry
RF, RR, HP = 0.120, 0.140, 0.050
A_F = math.pi * RF ** 2                                   # pan floor 0.0452
A_W = math.pi * (RF + RR) * math.hypot(RR - RF, HP)       # pan wall 0.0440
A_O = math.pi * RR ** 2                                   # opening plane 0.0616
A_GL = 0.0732                                             # glass dome (one side)
A_T = math.pi * 0.046 ** 2                                # basket tray underside
F_OPEN_GL = 0.90                                          # share of opening-plane radiation that reaches glass
F_T_PAN = 0.75                                            # tray -> pan floor view factor (65 mm)
G_RIM = 0.20                                              # W/K conduction pan rim -> glass edge through silicone


def K(c):
    return c + 273.15


def solve(Tp_c, Q_fan_Ls, *, airwash=True, eps_pan=0.90, f_food=0.0, T_food_c=60.0, mw_gs=0.0,
          T_amb_c=25.0, T_in_c=None, f_leak=0.0, T_flue_c=250.0, T_out_env_c=None,
          h_pf=10.0, h_w=7.0, dT_wall=50.0, eta_film=0.6, h_i_aw=13.0, h_i_plain=8.0, h_i_closed=6.0,
          alpha_t=0.5, eps_gl=0.88, h_t=(12.0, 20.0), verbose=False):
    Tp = K(Tp_c)
    Tw = Tp - dT_wall
    Tamb = K(T_amb_c)
    Tin_aw = K(T_in_c) if T_in_c is not None else Tamb
    Tin = (1 - f_leak) * Tin_aw + f_leak * K(T_flue_c)          # mass-weighted make-up temperature
    Tout = K(T_out_env_c) if T_out_env_c is not None else Tamb  # air temperature outside the glass
    Tfood = K(T_food_c)
    mw = mw_gs * 1e-3
    closed = Q_fan_Ls <= 0

    # effective emissive power and apparent emissivity of the pan cavity seen through the opening plane
    eps_floor = (1 - f_food) * eps_pan + f_food * 0.95
    E_floor = ((1 - f_food) * eps_pan * SIG * Tp ** 4 + f_food * 0.95 * SIG * Tfood ** 4) / eps_floor
    eps_cav_surf = (A_F * eps_floor + A_W * eps_pan) / (A_F + A_W)
    E1 = (A_F * eps_floor * E_floor + A_W * eps_pan * SIG * Tw ** 4) / (A_F * eps_floor + A_W * eps_pan)
    eps1 = eps_cav_surf / (eps_cav_surf + (1 - eps_cav_surf) * A_O / (A_F + A_W))

    def eqs(x):
        Tgl, Tg, Tt = x
        # make-up air mass flow from the fan volumetric flow at exhaust conditions
        if closed:
            ma = 0.0
        else:
            Qv = mw * RV * Tg / P
            ma = max((Q_fan_Ls * 1e-3 - Qv), 1e-6) * P / (RA * Tg)
        # radiation pan cavity -> glass
        Rtot = (1 - eps1) / (eps1 * A_O) + 1 / (A_O * F_OPEN_GL) + (1 - eps_gl) / (eps_gl * A_GL)
        Q_rad_gl = (E1 - SIG * Tgl ** 4) / Rtot
        # glass inner convection
        if closed:
            hi, Tfilm = h_i_closed, Tg
        elif airwash:
            hi, Tfilm = h_i_aw, Tg - eta_film * (Tg - Tin_aw)
        else:
            hi, Tfilm = h_i_plain, Tg
        Q_gl_gas = hi * A_GL * (Tgl - Tfilm)
        # glass outer
        dT = max(Tgl - Tout, 0.1)
        h_oc = 2.6 * dT ** 0.25
        Q_out = h_oc * A_GL * (Tgl - Tout) + eps_gl * SIG * A_GL * (Tgl ** 4 - Tamb ** 4)
        Q_rim = G_RIM * (Tw - Tgl)
        e1 = Q_rad_gl + Q_rim - Q_gl_gas - Q_out
        # tray: absorbs pan radiation, convects to gas on both faces
        hb, ht = h_t if not closed else (6.0, 3.0)
        G = F_T_PAN * eps_floor * E_floor + (1 - F_T_PAN) * eps_gl * SIG * Tgl ** 4
        Q_t_abs = alpha_t * A_T * (G - SIG * Tt ** 4)
        Q_t_gas = (hb + ht) * A_T * (Tt - Tg)
        e3 = Q_t_abs - Q_t_gas
        # gas node
        Q_pf = h_pf * A_F * (1 - f_food) * (Tp - Tg)
        Q_food = h_pf * A_F * f_food * (Tfood - Tg)
        Q_w = h_w * A_W * (Tw - Tg)
        src = Q_pf + Q_food + Q_w + Q_gl_gas + Q_t_gas + mw * CPV * (373.15 - Tg)
        e2 = src - ma * CPA * (Tg - Tin)
        return [e1, e2, e3]

    x0 = [K(110), K(70 if not closed else 140), K(120)]
    Tgl, Tg, Tt = fsolve(eqs, x0, xtol=1e-10)
    # report pieces
    Rtot = (1 - eps1) / (eps1 * A_O) + 1 / (A_O * F_OPEN_GL) + (1 - eps_gl) / (eps_gl * A_GL)
    Q_rad_gl = (E1 - SIG * Tgl ** 4) / Rtot
    if closed:
        ma = 0.0
    else:
        ma = max((Q_fan_Ls * 1e-3 - mw * RV * Tg / P), 1e-6) * P / (RA * Tg)
    res = dict(Tgl=Tgl - 273.15, Tg=Tg - 273.15, Tt=Tt - 273.15, Q_rad_gl=Q_rad_gl, ma_gs=ma * 1e3,
               Q_exh=ma * CPA * (Tg - Tin), eps1=eps1)
    return res


def table(title, Tp_list, flows, **kw):
    print("\n" + title)
    print("  Tpan |" + "".join(f"  Q={q:<4} Tgl/Tex/Ttray |" for q in flows))
    for Tp in Tp_list:
        row = f"  {Tp:4d} |"
        for q in flows:
            r = solve(Tp, q, **kw)
            row += f"  {r['Tgl']:5.0f}/{r['Tg']:4.0f}/{r['Tt']:4.0f}       |"
        print(row)


if __name__ == "__main__":
    print(f"A_floor={A_F:.4f} A_wall={A_W:.4f} A_open={A_O:.4f} A_glass={A_GL:.4f} A_tray={A_T:.4f}")
    flows = (0, 3, 5, 7.5)
    Tps = (200, 230, 260, 290)
    table("CASE 1  bare cast-iron pan (eps 0.9), induction/electric, AIR-WASH make-up at 25 C  [Q=0 column = closed lid, fan off]",
          Tps, flows, airwash=True)
    table("CASE 2  bare cast-iron pan, RIM make-up only (no air-wash film), make-up at 25 C",
          Tps, flows, airwash=False)
    table("CASE 3  searing: 40% of floor covered by food (top 60 C), 0.25 g/s steam, AIR-WASH",
          Tps, flows, airwash=True, f_food=0.4, mw_gs=0.25)
    table("CASE 4  stainless pan with oil film (eps 0.45), bare, AIR-WASH",
          Tps, flows, airwash=True, eps_pan=0.45)
    table("CASE 5  GAS: air-wash inlet air 45 C, 20% of make-up is rim-leak flue gas at 250 C, air outside glass 60 C, wall only 20 K below floor",
          Tps, flows, airwash=True, T_in_c=45, f_leak=0.20, T_flue_c=250, T_out_env_c=60, dT_wall=20)
    table("CASE 6  GAS, tight rim: inlet 45 C, 5% rim leak at 250 C, outside air 60 C",
          Tps, flows, airwash=True, T_in_c=45, f_leak=0.05, T_flue_c=250, T_out_env_c=60, dT_wall=20)
    table("CASE 7  GAS severe: inlet 60 C, 35% rim leak at 300 C, outside air 80 C",
          Tps, flows, airwash=True, T_in_c=60, f_leak=0.35, T_flue_c=300, T_out_env_c=80, dT_wall=20)
    table("CASE 8  sensitivity: bare cast iron, air-wash, pan-floor h = 15 W/m2K (strong internal mixing)",
          Tps, flows, airwash=True, h_pf=15.0, h_w=10.0)
    table("CASE 9  sensitivity: air-wash film effectiveness 0.3 and h_i 10 (weak wall jet)",
          Tps, flows, airwash=True, eta_film=0.3, h_i_aw=10.0)
    table("CASE 10 dirty tray (alpha 0.85), bare cast iron, air-wash",
          Tps, flows, airwash=True, alpha_t=0.85)

    print("\nBreakdown at 260 C bare cast iron, 5 L/s, air-wash:")
    r = solve(260, 5, airwash=True)
    for k, v in r.items():
        print(f"   {k}: {v:.3f}")
    print("Breakdown at 260 C, closed lid:")
    r = solve(260, 0)
    for k, v in r.items():
        print(f"   {k}: {v:.3f}")
    print("\nFlow needed to hold exhaust <= 70 C (air-wash):")
    for label, kw in (("bare cast iron, electric", dict()),
                      ("searing 40% food 0.25 g/s", dict(f_food=0.4, mw_gs=0.25)),
                      ("gas 20% leak@250, inlet 45", dict(T_in_c=45, f_leak=0.2, T_flue_c=250, T_out_env_c=60, dT_wall=20)),
                      ("gas tight 5% leak, inlet 45", dict(T_in_c=45, f_leak=0.05, T_flue_c=250, T_out_env_c=60, dT_wall=20))):
        out = []
        for Tp in (230, 260, 290):
            lo, hi = 0.5, 40.0
            for _ in range(50):
                q = 0.5 * (lo + hi)
                if solve(Tp, q, **kw)['Tg'] > 70:
                    lo = q
                else:
                    hi = q
            out.append(f"Tp={Tp}: {q:4.1f} L/s")
        print(f"   {label:30s} " + " ; ".join(out))
