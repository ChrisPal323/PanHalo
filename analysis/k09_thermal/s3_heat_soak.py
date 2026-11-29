"""K09 script 3: heat-soak transient after the fan stops with the lid left on a hot pan.
Lumped nodes: pan, (hob residual), glass, basket+collar, cartridge, puck-lower (fan deck+fan), puck-upper, knob+cell.
Dome gas is a quasi-steady node.  Temperatures in deg C; radiation uses kelvin.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp

SIG = 5.670374e-8
RF, RR, HP = 0.120, 0.140, 0.050
A_F = math.pi * RF ** 2
A_W = math.pi * (RF + RR) * math.hypot(RR - RF, HP)
A_O = math.pi * RR ** 2
A_GL = 0.0732
A_T = math.pi * 0.046 ** 2
A_B = 2 * A_T + 2 * math.pi * 0.046 * 0.035       # basket convective area (tray 2 faces + band)
A_SIDE, A_BOT = 0.050, 0.045                      # pan outside


def K(c):
    return c + 273.15


def run(*, C_pan=1730.0, Tp0=260.0, hold_pan=False, hob=None, G_mount=0.30, G_neck=0.025,
        eps_pan=0.9, alpha_t=0.5, t_end=2400.0, T_amb=25.0, beta_env=0.25, C_gl=492.0,
        init=None, shield2=False, label=""):
    eps_gl = 0.88
    eps1_s = eps_pan
    eps1 = eps1_s / (eps1_s + (1 - eps1_s) * A_O / (A_F + A_W))
    Rtot = (1 - eps1) / (eps1 * A_O) + 1 / (A_O * 0.90) + (1 - eps_gl) / (eps_gl * A_GL)
    # heat capacities J/K
    C_b, C_c, C_pl, C_pu, C_k = 55.0, 60.0, 190.0, 80.0, 110.0
    # conductances W/K
    G_bg = 0.10        # collar <-> glass through silicone gasket
    G_bc = 0.05 if not shield2 else 0.025   # basket/tray -> cartridge (radiation + stagnant gas)
    G_cf = 0.03        # cartridge -> fan deck
    G_pl_a = 0.09      # puck lower shell -> surrounding air
    G_pl_pu = 0.08     # puck lower -> upper
    G_pu_a = 0.15      # upper shell -> air
    G_k_a = 0.09       # knob -> air
    # closed-dome convection coefficients
    h_pf, h_w, h_i, h_b = 8.0, 5.0, 6.0, 5.0

    if init is None:
        init = dict(Tgl=103.0, Tb=99.0, Tc=65.0, Tpl=55.0, Tpu=45.0, Tk=35.0)
    Th0 = hob['T0'] if hob else T_amb
    y0 = [Tp0, Th0, init['Tgl'], init['Tb'], init['Tc'], init['Tpl'], init['Tpu'], init['Tk']]

    def gas_T(Tp, Tgl, Tb):
        Tw = Tp - 40.0
        num = h_pf * A_F * Tp + h_w * A_W * Tw + h_i * A_GL * Tgl + h_b * A_B * Tb
        den = h_pf * A_F + h_w * A_W + h_i * A_GL + h_b * A_B
        return num / den

    def f(t, y):
        Tp, Th, Tgl, Tb, Tc, Tpl, Tpu, Tk = y
        Tw = Tp - 40.0
        Tg = gas_T(Tp, Tgl, Tb)
        Tg_top = Tg + 0.2 * (Tp - Tg)                 # basket sits in the rising core
        Tenv = T_amb + beta_env * (Tgl - T_amb)       # air around the module (dome boundary-layer plume)
        E1 = (A_F * SIG * K(Tp) ** 4 + A_W * SIG * K(Tw) ** 4) / (A_F + A_W)
        Q_rad_gl = (E1 - SIG * K(Tgl) ** 4) / Rtot
        # tray radiation exchange with pan floor
        ex = 1.0 / (1.0 / alpha_t + 1.0 / eps_pan - 1.0)
        Q_rad_t = 0.75 * ex * A_T * SIG * (K(Tp) ** 4 - K(Tb) ** 4)
        # pan external losses
        hr = 0.9 * SIG * (K(Tp) ** 2 + K(T_amb) ** 2) * (K(Tp) + K(T_amb))
        Q_ext = A_SIDE * (7.0 + hr) * (Tp - T_amb) + A_BOT * (5.0 + 0.5 * hr) * (Tp - T_amb)
        Q_pg = h_pf * A_F * (Tp - Tg) + h_w * A_W * (Tw - Tg)
        Q_hob = hob['G'] * (Th - Tp) if hob else 0.0
        dTp = 0.0 if hold_pan else (-Q_ext - Q_rad_gl - Q_rad_t - Q_pg + Q_hob) / C_pan
        dTh = (-(Q_hob) - hob['G_loss'] * (Th - T_amb)) / hob['C'] if hob else 0.0
        # glass
        dTo = max(Tgl - T_amb, 0.1)
        Q_gl_out = 2.6 * dTo ** 0.25 * A_GL * dTo + eps_gl * SIG * A_GL * (K(Tgl) ** 4 - K(T_amb) ** 4)
        dTgl = (Q_rad_gl + h_i * A_GL * (Tg - Tgl) + 0.2 * (Tw - Tgl) + G_bg * (Tb - Tgl) - Q_gl_out) / C_gl
        # basket + collar
        dTb = (Q_rad_t + h_b * A_B * (Tg_top - Tb) - G_bg * (Tb - Tgl) - G_mount * (Tb - Tpl) - G_bc * (Tb - Tc)) / C_b
        # cartridge
        dTc = (G_bc * (Tb - Tc) - G_cf * (Tc - Tpl)) / C_c
        # puck lower
        dTpl = (G_mount * (Tb - Tpl) + G_cf * (Tc - Tpl) - G_pl_a * (Tpl - Tenv) - G_pl_pu * (Tpl - Tpu)) / C_pl
        dTpu = (G_pl_pu * (Tpl - Tpu) - G_pu_a * (Tpu - Tenv) - G_neck * (Tpu - Tk)) / C_pu
        Tenv_k = T_amb + 0.6 * beta_env * (Tgl - T_amb)
        dTk = (G_neck * (Tpu - Tk) - G_k_a * (Tk - Tenv_k)) / C_k
        return [dTp, dTh, dTgl, dTb, dTc, dTpl, dTpu, dTk]

    sol = solve_ivp(f, (0, t_end), y0, max_step=5.0, dense_output=True, rtol=1e-6)
    t = np.linspace(0, t_end, int(t_end / 10) + 1)
    Y = sol.sol(t)
    names = ["pan", "hob", "glass", "basket", "cartridge", "puck_lower", "puck_upper", "knob_cell"]
    out = {}
    print(f"\n{label}  (G_mount={G_mount} W/K, G_neck={G_neck} W/K, alpha_tray={alpha_t})")
    print("   t[min]  " + "  ".join(f"{n:>10s}" for n in names if n != 'hob' or hob))
    for tm in (0, 2, 5, 10, 15, 20, 30, 40):
        if tm * 60 > t_end:
            continue
        i = int(tm * 6)
        vals = [Y[j, i] for j, n in enumerate(names) if n != 'hob' or hob]
        print(f"   {tm:5d}   " + "  ".join(f"{v:10.0f}" for v in vals))
    for j, n in enumerate(names):
        out[n + "_max"] = float(Y[j].max())
        out[n + "_tmax_min"] = float(t[Y[j].argmax()] / 60)
    print("   peaks: " + "; ".join(f"{n} {out[n+'_max']:.0f} C @ {out[n+'_tmax_min']:.0f} min" for n in names[2:]))
    return out


if __name__ == "__main__":
    print("=== A. Burner OFF, cast-iron 12 in (C=1730 J/K) at 260 C, lid left on, fan stopped at t=0 ===")
    run(G_mount=0.30, label="A1 naive mount (collar clamped metal-to-plastic)")
    run(G_mount=0.06, label="A2 isolated mount (3 lugs + gasket + air gap)")
    run(G_mount=0.06, alpha_t=0.85, label="A3 isolated mount, dirty tray")
    run(G_mount=0.06, alpha_t=0.2, shield2=True, label="A4 isolated mount, clean tray + second shield")
    print("\n=== B. Radiant-electric residual heat: hob mass 700 J/K at 450 C coupled 4 W/K to pan ===")
    run(G_mount=0.06, hob=dict(T0=450.0, C=700.0, G=4.0, G_loss=1.5), label="B1 isolated mount")
    run(G_mount=0.30, hob=dict(T0=450.0, C=700.0, G=4.0, G_loss=1.5), label="B2 naive mount")
    print("\n=== C. Light tri-ply pan (C=800 J/K) at 260 C, burner off ===")
    run(C_pan=800.0, G_mount=0.06, label="C1 isolated mount")
    print("\n=== D. Burner left ON, pan held at temperature, fan OFF (dead battery / user forgot), dry ===")
    run(hold_pan=True, Tp0=230.0, G_mount=0.30, t_end=3600.0, label="D1 pan held 230 C, naive mount, 60 min")
    run(hold_pan=True, Tp0=230.0, G_mount=0.06, t_end=3600.0, label="D2 pan held 230 C, isolated mount, 60 min")
    run(hold_pan=True, Tp0=230.0, G_mount=0.06, G_neck=0.06, t_end=3600.0, label="D3 as D2 but stiff/short neck")
    run(hold_pan=True, Tp0=180.0, G_mount=0.06, t_end=3600.0, label="D4 pan held 180 C, isolated mount, 60 min")
    run(hold_pan=True, Tp0=230.0, G_mount=0.06, t_end=3600.0, beta_env=0.5, label="D5 as D2 but hot surroundings (gas, beta=0.5)")
    print("\n=== E. Cold start soak: lid put on a 290 C pan with module at room temperature, fan never started, burner off ===")
    run(Tp0=290.0, G_mount=0.06, init=dict(Tgl=25, Tb=25, Tc=25, Tpl=25, Tpu=25, Tk=25), label="E1 isolated mount")
