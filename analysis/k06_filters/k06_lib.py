"""K06 filter / carbon calculation library (PanHalo V2).

Independent implementation written for research/K06_filters_carbon.md.
All numbers that describe filter MEDIA or CARBON grades are recalled typical
values (see the confidence tags in the report), not datasheet values.

SI units throughout unless the name says otherwise.
"""
import math
import numpy as np

R_GAS = 8.314462
P_ATM = 101325.0
V_REF = 0.0533          # flat-sheet media test velocity, m/s (32 L/min over 100 cm2)
T_REF_C = 23.0


# ----------------------------------------------------------------------------
# air properties
# ----------------------------------------------------------------------------
def mu_air(T_C):
    T = T_C + 273.15
    return 1.716e-5 * (T / 273.15) ** 1.5 * (273.15 + 110.4) / (T + 110.4)


def rho_air(T_C, p=P_ATM):
    return p * 0.028964 / (R_GAS * (T_C + 273.15))


def nu_air(T_C):
    return mu_air(T_C) / rho_air(T_C)


# operating points handed over by K03 (actual volume flow at the cartridge, exhaust T)
MODES = {  # name: (std L/s, actual L/s at cartridge, exhaust T in C)
    "low":    (3.0, 3.9, 67.0),
    "normal": (5.0, 6.0, 59.0),
    "boost":  (7.5, 8.7, 54.0),
}


# ----------------------------------------------------------------------------
# pleat geometry
# ----------------------------------------------------------------------------
def disc_pack(D_open, depth, pitch, t_media):
    """Round panel cut from straight parallel pleats; D_open = diameter left open
    after edge potting.  Returns face area, gross media area, mouth open fraction."""
    A_face = 0.25 * math.pi * D_open ** 2
    s = math.hypot(depth, 0.5 * pitch)
    A = A_face * 2.0 * s / pitch
    return dict(A_face=A_face, A_media=A, flank=s, n=D_open / pitch,
                sigma=(pitch - 2.0 * t_media) / pitch, pitch_over_t=pitch / t_media)


def cyl_pack(D_out, D_in, H_open, pitch_in, t_media):
    """Radial-flow cylinder, pleats parallel to the axis, pitch set at the inner tips."""
    n = math.floor(math.pi * D_in / pitch_in)
    ro, ri = 0.5 * D_out, 0.5 * D_in
    s = math.sqrt(ro ** 2 + ri ** 2 - 2.0 * ro * ri * math.cos(math.pi / n))
    A = 2.0 * n * s * H_open
    return dict(A_face=math.pi * D_out * H_open, A_media=A, flank=s, n=n,
                pitch_out=math.pi * D_out / n, pitch_over_t=pitch_in / t_media)


# ----------------------------------------------------------------------------
# pleat-channel model (1-D lubrication, V pleat, finite volumes)
# ----------------------------------------------------------------------------
def pleat_factor(depth, pitch, t_media, R_media, mu, N=240, w_min_frac=0.04,
                 pitch_dn=None):
    """Ratio pack dP / ideal media-only dP for a V pleat.

    Per pitch and unit pleat length: one upstream channel (open at x = 0, closed at
    x = depth) and one downstream channel (closed at x = 0, open at x = depth),
    separated by two flanks.  Channel flow: plane Poiseuille q = -(w^3 / 12 mu) dp/dx.
    Media flux: (p_u - p_d) / R_media.  Local gap between flank surfaces:
        w_u(x) = pitch (1 - x/depth) - t,   w_d(x) = pitch_dn x/depth - t
    clipped to a small floor that stands in for rounded tips and in-plane flow.
    pitch_dn lets a cylinder pack have a wider downstream/upstream side.
    R_media in Pa s/m (= dP_ref / v_ref at the working viscosity)."""
    if pitch_dn is None:
        pitch_dn = pitch
    s = math.hypot(depth, 0.5 * pitch)
    dx = depth / N
    xf = np.linspace(0.0, depth, N + 1)                 # faces
    wmin = w_min_frac * pitch
    wu = np.maximum(pitch * (1 - xf / depth) - t_media, wmin)
    wd = np.maximum(pitch_dn * xf / depth - t_media, wmin)
    Gu = wu ** 3 / (12.0 * mu * dx)                     # conductance between cell centres
    Gd = wd ** 3 / (12.0 * mu * dx)
    Gm = 2.0 * (s / depth) * dx / R_media               # two flanks per channel
    A = np.zeros((2 * N, 2 * N))
    b = np.zeros(2 * N)
    for i in range(N):
        u, d = i, N + i
        if i == 0:
            g_in = wu[0] ** 3 / (12.0 * mu * 0.5 * dx)  # inlet plane -> first cell centre
            A[u, u] += g_in
            b[u] += g_in * 1.0                          # P_in = 1
        else:
            A[u, u] += Gu[i]; A[u, u - 1] -= Gu[i]
        if i < N - 1:
            A[u, u] += Gu[i + 1]; A[u, u + 1] -= Gu[i + 1]
        A[u, u] += Gm; A[u, d] -= Gm
        if i > 0:
            A[d, d] += Gd[i]; A[d, d - 1] -= Gd[i]
        if i < N - 1:
            A[d, d] += Gd[i + 1]; A[d, d + 1] -= Gd[i + 1]
        else:
            g_out = wd[N] ** 3 / (12.0 * mu * 0.5 * dx)
            A[d, d] += g_out                            # P_out = 0
        A[d, d] += Gm; A[d, u] -= Gm
    P = np.linalg.solve(A, b)
    g_in = wu[0] ** 3 / (12.0 * mu * 0.5 * dx)
    q = g_in * (1.0 - P[0])                             # flow per pitch for P_in = 1
    ideal = R_media / (2.0 * s)                         # dP for unit flow, media only
    v_local = (P[:N] - P[N:]) / R_media / (q / (2.0 * s))   # local/mean media velocity
    return dict(factor=(1.0 / q) / ideal, v_ratio_max=float(v_local.max()),
                v_ratio_min=float(v_local.min()))


def pack_dp(Q, T_C, geo, depth, pitch, t_media, dp_ref, extra_dp_ref=0.0,
            usable=0.93, load_mult=1.0):
    """Clean (or loaded) pressure drop of a pleat pack at flow Q (m3/s), gas at T_C.
    dp_ref: flat-sheet dP at 5.33 cm/s, 23 C.  usable: area left after hot-melt
    separators / scrim bonding.  Returns dict with media velocity and parts."""
    mu = mu_air(T_C)
    rho = rho_air(T_C)
    A = geo["A_media"] * usable
    v = Q / A
    R = (dp_ref * load_mult + extra_dp_ref) / V_REF * mu / mu_air(T_REF_C)
    pf = pleat_factor(depth, pitch, t_media, R, mu)
    dp_media = R * v
    U_face = Q / geo["A_face"]
    sig = max(geo.get("sigma", 0.7), 0.05)
    dp_inert = (0.5 * (1 - sig) + (1 - sig) ** 2) * 0.5 * rho * (U_face / sig) ** 2
    return dict(v_media=v, dp_media=dp_media, dp_channel=dp_media * (pf["factor"] - 1.0),
                dp_inert=dp_inert, dp=dp_media * pf["factor"] + dp_inert,
                factor=pf["factor"], U_face=U_face, v_ratio_max=pf["v_ratio_max"])


# ----------------------------------------------------------------------------
# media database (recalled typical flat-sheet values at 5.33 cm/s, 23 C)
#   dp: Pa (low, typical, high);  eta: MPPS efficiency of clean, UNCHARGED media
#   eta_i: initial efficiency with electret charge (if any)
# ----------------------------------------------------------------------------
MEDIA = {
    # microglass (mechanical)
    "F7g":  dict(label="microglass F7 / MERV 13",  dp=(20, 24, 28),    eta=0.33,   t=0.38e-3, electret=False),
    "F8g":  dict(label="microglass F8 / MERV 14",  dp=(34, 40, 46),    eta=0.50,   t=0.38e-3, electret=False),
    "F9g":  dict(label="microglass F9 / MERV 15",  dp=(50, 58, 65),    eta=0.68,   t=0.40e-3, electret=False),
    "E10g": dict(label="microglass E10",           dp=(75, 85, 95),    eta=0.87,   t=0.42e-3, electret=False),
    "E11g": dict(label="microglass E11",           dp=(110, 125, 145), eta=0.96,   t=0.45e-3, electret=False),
    "E12g": dict(label="microglass E12",           dp=(185, 205, 240), eta=0.996,  t=0.45e-3, electret=False),
    "H13g": dict(label="microglass H13",           dp=(280, 300, 330), eta=0.9997, t=0.48e-3, electret=False),
    # charged synthetic (PP melt-blown on PET support); eta = discharged, eta_i = as sold
    "E11e": dict(label="electret synthetic 'H11'", dp=(15, 20, 25),    eta=0.40,   eta_i=0.97,   t=0.50e-3, electret=True),
    "E12e": dict(label="electret synthetic 'H12'", dp=(22, 28, 35),    eta=0.50,   eta_i=0.995,  t=0.55e-3, electret=True),
    "H13e": dict(label="electret synthetic 'H13'", dp=(32, 42, 55),    eta=0.62,   eta_i=0.9997, t=0.60e-3, electret=True),
    # uncharged synthetic (fine melt-blown / wet-laid microfibre), LOW confidence
    "E10s": dict(label="synthetic mechanical E10", dp=(95, 120, 150),  eta=0.87,   t=0.55e-3, electret=False),
}


def eta_at(eta_ref, v, n=0.40):
    """Efficiency at media velocity v from the 5.33 cm/s value: -ln P ~ v^-n."""
    return 1.0 - (1.0 - eta_ref) ** ((V_REF / v) ** n)


def load_multiplier(m_gm2, m_double=25.0):
    """Media dP multiplier vs collected oil per unit media area (linear, LOW-MED)."""
    return 1.0 + m_gm2 / m_double


# ----------------------------------------------------------------------------
# granular beds
# ----------------------------------------------------------------------------
CARBON = {  # name: (effective Sauter diameter m, void fraction, label)
    "pellet4": (4.6e-3, 0.40, "4 mm extruded pellet"),
    "pellet3": (3.5e-3, 0.40, "3 mm extruded pellet"),
    "4x8":     (2.5e-3, 0.42, "4x8 mesh granular"),
    "6x12":    (1.8e-3, 0.42, "6x12 mesh granular"),
    "8x16":    (1.3e-3, 0.42, "8x16 mesh granular"),
    "12x30":   (0.80e-3, 0.42, "12x30 mesh granular"),
    "20x40":   (0.47e-3, 0.42, "20x40 mesh granular"),
    "30x60":   (0.30e-3, 0.45, "30x60 mesh (bonded web)"),
}
RHO_BULK = 480.0        # kg/m3 packed coconut granules
RHO_WEB = 420.0         # kg/m3 carbon layer inside a bonded web
RHO_PARTICLE = 800.0    # apparent granule density, kg/m3


def ergun(v, L, d, eps, T_C):
    mu, rho = mu_air(T_C), rho_air(T_C)
    visc = 150.0 * mu * (1 - eps) ** 2 * v / (eps ** 3 * d ** 2)
    iner = 1.75 * rho * (1 - eps) * v ** 2 / (eps ** 3 * d)
    return (visc + iner) * L, visc * L, iner * L


def bed_ntu(v, L, d, eps, T_C, D25=6.0e-6):
    """External-film NTU of a packed bed (Wakao-Funazkri).  D25: diffusivity of the
    odorant in air at 25 C (6e-6 m2/s ~ C8-C10 aldehyde; hexanal 7.5e-6; acrolein 1.1e-5)."""
    D = D25 * ((T_C + 273.15) / 298.15) ** 1.75
    nu = nu_air(T_C)
    Re = v * d / nu
    Sc = nu / D
    Sh = 2.0 + 1.1 * Sc ** (1 / 3) * Re ** 0.6
    k = Sh * D / d
    a = 6.0 * (1 - eps) / d
    ntu = k * a * L / v
    return dict(NTU=ntu, eta=1 - math.exp(-ntu), Re=Re, Sh=Sh, k=k, a=a, ebct_ms=1e3 * L / v)


def u_mf(d, T_C, rho_p=RHO_PARTICLE):
    """Minimum fluidisation velocity (Wen & Yu)."""
    mu, rho = mu_air(T_C), rho_air(T_C)
    Ar = rho * (rho_p - rho) * 9.81 * d ** 3 / mu ** 2
    Re = math.sqrt(33.7 ** 2 + 0.0408 * Ar) - 33.7
    return Re * mu / (rho * d)


# ----------------------------------------------------------------------------
# honeycomb (square channels, laminar)
# ----------------------------------------------------------------------------
def honeycomb(v_face, L, cpsi, wall, T_C, D25=6.0e-6):
    pitch = 0.0254 / math.sqrt(cpsi)
    ch = pitch - wall
    ofa = (ch / pitch) ** 2
    gsa = 4 * ch / pitch ** 2
    u = v_face / ofa
    mu, rho = mu_air(T_C), rho_air(T_C)
    D = D25 * ((T_C + 273.15) / 298.15) ** 1.75
    dp = 28.45 * mu * L * u / ch ** 2 + 1.3 * 0.5 * rho * u ** 2
    k = 2.98 * D / ch
    ntu = k * gsa * L / v_face
    return dict(pitch=pitch, ch=ch, ofa=ofa, gsa=gsa, dp=dp, NTU=ntu, eta=1 - math.exp(-ntu),
                solid_frac=1 - ofa)


# ----------------------------------------------------------------------------
# Dubinin-Radushkevich equilibrium capacity
# ----------------------------------------------------------------------------
def psat_2pt(T_K, p25, Tb_K):
    """Clausius-Clapeyron through (298.15 K, p25) and (Tb, 101.325 kPa); kPa."""
    B = math.log(101.325 / p25) / (1 / 298.15 - 1 / Tb_K)
    A = math.log(p25) + B / 298.15
    return math.exp(A - B / T_K)


def dr_capacity(p_Pa, ps_Pa, T_K, Pe, rho_liq, W0=0.45, E0=18.0e3, Pe_ref=26.2):
    """g adsorbate per g carbon.  W0 cm3/g micropore volume, E0 J/mol (benzene),
    affinity beta = (Pe / Pe_benzene)^0.9, Pe = molar refraction (cm3/mol)."""
    beta = (Pe / Pe_ref) ** 0.9
    Apot = R_GAS * T_K * math.log(max(ps_Pa / p_Pa, 1.0))
    return W0 * rho_liq * math.exp(-(Apot / (beta * E0)) ** 2)


# ----------------------------------------------------------------------------
# droplet mechanics for the grease pre-separator
# ----------------------------------------------------------------------------
def cunningham(d, T_C=60.0):
    lam = 0.066e-6 * (T_C + 273.15) / 293.15
    Kn = 2 * lam / d
    return 1 + Kn * (1.257 + 0.4 * math.exp(-1.1 / Kn))


def tau_p(d, T_C=60.0, rho_p=900.0):
    return rho_p * d ** 2 * cunningham(d, T_C) / (18.0 * mu_air(T_C))


def eta_cyl(stk_d):
    """Landahl-Herrmann single-cylinder impaction efficiency, Stk = tau U / d_wire."""
    return stk_d ** 3 / (stk_d ** 3 + 0.77 * stk_d ** 2 + 0.22)


def screen_K(beta, U, d_w, T_C):
    """Wieghardt screen loss coefficient on approach velocity (under-predicts at Re<60)."""
    Re = U * d_w / (beta * nu_air(T_C))
    return 6.5 * (1 - beta) / beta ** 2 * Re ** (-1 / 3)
