"""
PanHalo V2 - 1-D engineering model (flow network, fan, noise, thermal, moisture,
plume, battery).

Everything is parametric: geometry and assumptions live in data/params_default.json
(one dictionary), fan curves in data/fans.json, filter media in
data/filter_media.json, cells in data/batteries.json.

Conventions
-----------
* SI units inside the module (m, kg, s, Pa, W, K).  Helper arguments that are
  in other units carry a suffix (_Lps, _C, _gps, _rpm).
* "Q_ref" is the exhaust flow referred to room air (25 C, 50 % RH, 101 325 Pa).
  It is a MASS flow in disguise: m_dot = rho_ambient * Q_ref.  Every element is evaluated with its local density
  and viscosity, so the hot-gas volume flow through the filter and fan is larger
  than Q_ref.
* Pressure losses are total-pressure losses (sum of K * dynamic head).

See README.md for equations, sources, assumptions and the list of placeholders.
"""
from __future__ import annotations

import copy
import json
import math
import os
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq, root

# --------------------------------------------------------------------------
# constants
# --------------------------------------------------------------------------
G = 9.80665            # m/s2
SIGMA = 5.670374e-8    # W/m2K4
R_DA = 287.055         # J/kgK dry air
R_WV = 461.52          # J/kgK water vapour
MW_RATIO = 0.621945    # M_w / M_da
P_STD = 101325.0       # Pa
CP_WV = 1870.0         # J/kgK water vapour (0-150 C mean)
H_FG_100 = 2.257e6     # J/kg latent heat of water at 100 C
T0 = 273.15

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


def K(T_C):
    """deg C -> kelvin."""
    return T_C + T0


# --------------------------------------------------------------------------
# air properties (dry air unless a humidity ratio is given)
# --------------------------------------------------------------------------
def rho_air(T_C, p=P_STD, w=0.0):
    """Density of (moist) air [kg/m3]; w = humidity ratio kg_v/kg_da (ideal gas)."""
    return p * (1.0 + w) / (R_DA * K(T_C) * (1.0 + w / MW_RATIO))


def mu_air(T_C):
    """Dynamic viscosity [Pa.s], Sutherland law (1.716e-5 Pa.s at 273.15 K, S = 110.4 K)."""
    T = K(T_C)
    return 1.716e-5 * (T / 273.15) ** 1.5 * (273.15 + 110.4) / (T + 110.4)


def k_air(T_C):
    """Thermal conductivity [W/mK] (US Standard Atmosphere 1976 fit)."""
    T = K(T_C)
    return 2.64638e-3 * T ** 1.5 / (T + 245.4 * 10.0 ** (-12.0 / T))


def cp_air(T_C):
    """Specific heat of dry air [J/kgK], quadratic fit 250-600 K (+/-0.3 %)."""
    T = K(T_C)
    return 1002.5 + 2.75e-4 * (T - 200.0) ** 2


def nu_air(T_C, p=P_STD):
    return mu_air(T_C) / rho_air(T_C, p)


def pr_air(T_C):
    return mu_air(T_C) * cp_air(T_C) / k_air(T_C)


def alpha_air(T_C, p=P_STD):
    return k_air(T_C) / (rho_air(T_C, p) * cp_air(T_C))


# --------------------------------------------------------------------------
# psychrometrics (ASHRAE Fundamentals 2017, ch. 1: Hyland-Wexler over liquid water)
# --------------------------------------------------------------------------
_C8, _C9, _C10 = -5.8002206e3, 1.3914993, -4.8640239e-2
_C11, _C12, _C13 = 4.1764768e-5, -1.4452093e-8, 6.5459673


def p_sat(T_C):
    """Saturation pressure of water vapour over liquid water [Pa], 0-200 C."""
    T = K(np.asarray(T_C, dtype=float))
    return np.exp(_C8 / T + _C9 + _C10 * T + _C11 * T ** 2 + _C12 * T ** 3 + _C13 * np.log(T))


def humidity_ratio(p_v, p=P_STD):
    """Humidity ratio [kg_v/kg_da] from vapour partial pressure."""
    return MW_RATIO * p_v / (p - p_v)


def vapour_pressure(w, p=P_STD):
    """Vapour partial pressure [Pa] from humidity ratio."""
    return p * w / (MW_RATIO + w)


def dew_point(p_v):
    """Dew point [deg C] for a vapour partial pressure [Pa] (numerical inverse of p_sat)."""
    p_v = float(p_v)
    if p_v <= 0.0:
        return float("nan")
    lo, hi = -40.0, 200.0
    if p_v >= p_sat(hi):
        return hi
    return brentq(lambda t: float(p_sat(t)) - p_v, lo, hi, xtol=1e-6)


def w_ambient(amb):
    """Humidity ratio of the room air [kg/kg]."""
    return humidity_ratio(amb["RH"] * float(p_sat(amb["T_C"])), amb["p_Pa"])


def rho_ambient(amb):
    """Density of the (moist) room air [kg/m3] - the reference density of Q_ref."""
    return rho_air(amb["T_C"], amb["p_Pa"], w_ambient(amb))


def T_makeup(amb):
    """Temperature of the make-up air entering the lid [deg C]: room air unless
    ambient.T_makeup_C is set (e.g. 60-125 C inside a gas-burner plume)."""
    t = amb.get("T_makeup_C")
    return amb["T_C"] if t is None else t


def rho_at(amb, T_C):
    """Density [kg/m3] of air with the ambient humidity ratio at temperature T_C."""
    return rho_air(T_C, amb["p_Pa"], w_ambient(amb))


def moist_state(Q_ref, evap_kgs, T_gas_C, amb):
    """Humidity state of the exhaust stream.

    Q_ref     exhaust flow referred to the room-air density [m3/s] (total mass
              flow m = rho_ambient * Q_ref, includes the evaporated water)
    evap_kgs  water evaporated from the food/pan [kg/s]
    T_gas_C   gas temperature at the point of interest (filter face) [deg C]
    amb       dict with T_C, p_Pa, RH
    Returns dict: w, p_v, T_dew_C, RH (at T_gas_C), m_da, m_v, condensing (bool).
    """
    p = amb["p_Pa"]
    w_amb = w_ambient(amb)
    m_tot = rho_ambient(amb) * Q_ref
    m_in = max(m_tot - evap_kgs, 1e-12)            # moist ambient air drawn in
    m_da = m_in / (1.0 + w_amb)
    m_v = m_in - m_da + evap_kgs
    w = m_v / m_da
    p_v = vapour_pressure(w, p)
    ps = float(p_sat(T_gas_C))
    return dict(w=w, w_amb=w_amb, p_v=p_v, T_dew_C=dew_point(p_v), RH=p_v / ps,
                m_da=m_da, m_v=m_v, m_total=m_tot, condensing=p_v >= ps)


def fog_on_mixing(T_exh_C, w_exh, amb, n=200):
    """Does the exhaust form visible fog when it mixes with room air?

    Adiabatic mixing of two moist-air streams lies (to good accuracy) on a straight
    line in the (T, w) plane.  Returns (fogs, max supersaturation ratio p_v/p_sat on
    the mixing line)."""
    p = amb["p_Pa"]
    w_amb = humidity_ratio(amb["RH"] * float(p_sat(amb["T_C"])), p)
    f = np.linspace(0.0, 1.0, n)
    T = amb["T_C"] + f * (T_exh_C - amb["T_C"])
    w = w_amb + f * (w_exh - w_amb)
    s = vapour_pressure(w, p) / p_sat(T)
    return bool(np.max(s) > 1.0), float(np.max(s))


# --------------------------------------------------------------------------
# parameters
# --------------------------------------------------------------------------
def _deep_update(base, over):
    for key, val in over.items():
        if isinstance(val, dict) and isinstance(base.get(key), dict):
            _deep_update(base[key], val)
        else:
            base[key] = val
    return base


def _load_json(name):
    with open(os.path.join(DATA, name), "r", encoding="utf-8") as fh:
        return json.load(fh)


PRESETS = {
    # geometry as meshed in analysis/cfd (no entry gap above the annulus, rim leak
    # resolved as a 0.75 mm x 4 mm slot)
    "cfd_like": {"airwash": {"K_entry": 0.0, "K_turn_in": 0.0, "annulus_len_m": 0.010},
                 "rim_leak": {"model": "slot"}},
    # scheme R: no air-wash, all make-up air through a larger rim gap
    "scheme_R": {"scheme": "R"},
    # alternative cartridge of the brief: MERV15-class media instead of E11
    "merv15": {"cartridge": {"media": "MERV15_glass"}},
    # gas hob sensitivity: make-up air drawn from the burner plume (research/K03: 60-125 C)
    "gas_hob": {"ambient": {"T_makeup_C": 90.0}},
    # model-suggested variant B: same architecture, cheap losses removed and a larger
    # cartridge above the glass (110 mm disc, 30 mm deep mini-pleat of plain E11 media,
    # separate 8 mm granular-carbon bed on the clean side), taller/more open intake
    # band, bell-mouth fan inlet, 8 mm exhaust slot.  NOT part of the brief - an
    # illustration of what the model says is needed; see README.
    "variant_B": {
        "basket": {"band_height_m": 0.025, "band_open_frac": 0.50},
        "cartridge": {"diameter_m": 0.110, "pleat_depth_m": 0.030, "pleat_pitch_m": 0.0025,
                      "media": "E11_glass"},
        "carbon": {"mode": "bed", "bed_granule_d_m": 0.003, "bed_depth_m": 0.008,
                   "bed_face_area_m2": 0.0085},
        "fan_inlet": {"eye_d_m": 0.060, "plenum_gap_m": 0.015, "K_eye": 0.1},
        "exhaust": {"slot_h_m": 0.008, "slot_r_m": 0.060},
    },
}


def load_params(overrides=None, preset=None):
    """Return the parameter dictionary (deep copy of data/params_default.json),
    optionally with a named preset and/or a nested override dict applied."""
    p = copy.deepcopy(_load_json("params_default.json"))
    if preset:
        for name in ([preset] if isinstance(preset, str) else preset):
            _deep_update(p, copy.deepcopy(PRESETS[name]))
    if overrides:
        _deep_update(p, copy.deepcopy(overrides))
    return p


def load_media():
    return _load_json("filter_media.json")


def load_fans():
    return _load_json("fans.json")


def load_batteries():
    return _load_json("batteries.json")


# --------------------------------------------------------------------------
# derived geometry
# --------------------------------------------------------------------------
def dome_profile(p, n=400):
    """Inner glass profile from the flange edge to the rim as arrays (r, z).

    Flat ceiling from r_flange to r_flat, then a super-ellipse arc down to the rim
    (exponent 2 = quarter ellipse), same description as the CFD geometry."""
    pan, dome, aw = p["pan"], p["dome"], p["airwash"]
    z_rim = pan["height_m"]
    H = dome["rise_m"]
    r_flat, r_rim = dome["r_flat_m"], pan["r_rim_m"]
    e = dome.get("profile_exp", 2.0)
    th = np.linspace(0.5 * math.pi, 0.0, n)
    r_arc = r_flat + (r_rim - r_flat) * np.cos(th) ** (2.0 / e)
    z_arc = z_rim + H * np.sin(th) ** (2.0 / e)
    r0 = min(aw["r_flange_m"], r_flat)
    r = np.concatenate(([r0], r_arc))
    z = np.concatenate(([z_rim + H], z_arc))
    return r, z


def geom(p):
    """Derived areas and heights [SI] from the parameter dictionary."""
    pan, dome, b, aw, rl = p["pan"], p["dome"], p["basket"], p["airwash"], p["rim_leak"]
    g = {}
    g["z_rim"] = pan["height_m"]
    g["z_ceil"] = g["z_rim"] + dome["rise_m"]
    g["z_tray"] = g["z_ceil"] - b["drop_m"]
    g["z_flange"] = g["z_ceil"] - aw["slot_h_m"] - aw["flange_t_m"]
    g["z_band_mid"] = g["z_tray"] + 0.5 * b["band_height_m"]
    g["A_floor"] = math.pi * pan["r_floor_m"] ** 2
    slant = math.hypot(pan["r_rim_m"] - pan["r_floor_m"], pan["height_m"])
    g["A_wall"] = math.pi * (pan["r_floor_m"] + pan["r_rim_m"]) * slant
    g["A_open"] = math.pi * pan["r_rim_m"] ** 2
    g["A_band_gross"] = 2.0 * math.pi * b["r_outer_m"] * b["band_height_m"]
    g["A_band_open"] = g["A_band_gross"] * b["band_open_frac"]
    g["A_cart_face"] = math.pi * b["r_cart_face_m"] ** 2
    g["A_annulus"] = math.pi * (dome["r_hole_m"] ** 2 - b["r_outer_m"] ** 2)
    g["A_slot_in"] = 2.0 * math.pi * dome["r_hole_m"] * aw["slot_h_m"]
    g["A_slot_out"] = 2.0 * math.pi * aw["r_flange_m"] * aw["slot_h_m"]
    g["A_entry"] = 2.0 * math.pi * aw["entry_r_m"] * aw["entry_gap_h_m"]
    g["A_rim_leak"] = rl["gap_h_m"] * rl["circumference_m"]
    r, z = dome_profile(p)
    ds = np.hypot(np.diff(r), np.diff(z))
    g["A_glass"] = float(np.sum(math.pi * (r[1:] + r[:-1]) * ds))
    g["A_module"] = (math.pi * b["r_outer_m"] ** 2
                     + 2.0 * math.pi * b["r_outer_m"] * max(g["z_flange"] - g["z_tray"], 0.0)
                     + math.pi * max(aw["r_flange_m"] ** 2 - b["r_outer_m"] ** 2, 0.0))
    # gas volume under the lid (pan frustum + dome - module), for residence time
    v_pan = math.pi * pan["height_m"] / 3.0 * (pan["r_floor_m"] ** 2 + pan["r_rim_m"] ** 2
                                                + pan["r_floor_m"] * pan["r_rim_m"])
    v_dome = float(np.sum(-np.diff(z) * math.pi * 0.25 * (r[1:] + r[:-1]) ** 2))
    v_mod = math.pi * b["r_outer_m"] ** 2 * b["drop_m"]
    g["V_gas"] = v_pan + v_dome - v_mod
    return g


# --------------------------------------------------------------------------
# elementary pressure-loss models
# --------------------------------------------------------------------------
def dyn_head(rho, V):
    """Dynamic pressure 0.5 rho V^2 [Pa]."""
    return 0.5 * rho * V * V


def orifice_dp(mdot, A, Cd, rho):
    """Pressure drop [Pa] across an orifice: mdot = Cd A sqrt(2 rho dp)."""
    return (mdot / (Cd * A)) ** 2 / (2.0 * rho)


def orifice_mdot(dp, A, Cd, rho):
    """Mass flow [kg/s] through an orifice (signed with dp)."""
    return math.copysign(Cd * A * math.sqrt(2.0 * rho * abs(dp)), dp)


def slot_dp(mdot, h, width, land, rho, mu, K_minor=1.5):
    """Thin rectangular slot (gap h, width >> h, flow length 'land'):
    fully developed laminar Poiseuille 12 mu L V / h^2 plus inlet/exit minor losses."""
    V = mdot / (rho * h * width)
    return 12.0 * mu * land * V / h ** 2 + K_minor * dyn_head(rho, V)


def slot_mdot(dp, h, width, land, rho, mu, K_minor=1.5):
    """Inverse of slot_dp (closed-form quadratic), signed with dp."""
    a = 0.5 * rho * K_minor
    b = 12.0 * mu * land / h ** 2
    V = (-b + math.sqrt(b * b + 4.0 * a * abs(dp))) / (2.0 * a) if a > 0 else abs(dp) / b
    return math.copysign(rho * V * h * width, dp)


def K_perforated(f, l_over_d=0.0, lam=0.02):
    """Loss coefficient of a perforated plate / orifice grid referenced to the
    APPROACH (gross-area) velocity, fully turbulent (Re_hole > ~1e4..1e5).

    Idelchik, Handbook of Hydraulic Resistance, 3rd ed., Diagram 8-3 (thick-edged
    orifices); for l/d -> 0 it reduces to Diagram 8-1:
    zeta = [0.707 (1-f)^0.375 + 1 - f]^2 / f^2   (tau = 1.35 vs 1.414).
    f = open-area ratio, l_over_d = plate thickness / hole hydraulic diameter."""
    lb = float(l_over_d)
    if lb >= 2.4:
        tau = 0.0
    else:
        phi = 0.25 + 0.535 * lb ** 8 / (0.05 + lb ** 8)     # Idelchik: l^8 in numerator and denominator (review fix)
        tau = (2.4 - lb) * 10.0 ** (-phi)
    return (0.5 * (1.0 - f) ** 0.75 + tau * (1.0 - f) ** 1.375 + (1.0 - f) ** 2 + lam * lb) / f ** 2


_SCREEN_RE = np.array([50.0, 100.0, 150.0, 200.0, 300.0, 400.0, 500.0, 1000.0])
_SCREEN_K = np.array([1.44, 1.24, 1.13, 1.08, 1.03, 1.01, 1.01, 1.00])


def screen_open_fraction(wire_d, mesh_per_inch):
    """Open-area ratio of a square woven mesh."""
    pitch = 0.0254 / mesh_per_inch
    return (1.0 - wire_d / pitch) ** 2


def K_screen(f, Re_wire):
    """Loss coefficient of ONE woven wire screen referenced to the approach velocity.

    Idelchik Diagram 8-6: zeta_q = 1.3 (1-f) + (1/f - 1)^2 for Re >= 1000;
    50 <= Re < 1000: k_Re * zeta_q;  Re < 50: 22/Re + zeta_q.
    Re_wire = (V_approach / f) * d_wire / nu (velocity in the open area)."""
    zq = 1.3 * (1.0 - f) + (1.0 / f - 1.0) ** 2
    if Re_wire >= 1000.0:
        return zq
    if Re_wire >= 50.0:
        return float(np.interp(Re_wire, _SCREEN_RE, _SCREEN_K)) * zq
    return 22.0 / max(Re_wire, 1e-9) + zq


def K_screen_wieghardt(f, Re_wire):
    """Cross-check correlation (Wieghardt 1953): K = 6.5 (1-f)/f^2 * Re^(-1/3),
    Re = V_approach d / (f nu), valid 60 < Re < 1000."""
    return 6.5 * (1.0 - f) / f ** 2 * Re_wire ** (-1.0 / 3.0)


def ergun_dp(v_s, L, d_p, eps, rho, mu, sphericity=1.0):
    """Ergun (1952) pressure drop [Pa] of a packed bed.

    v_s superficial velocity, L bed depth, d_p particle diameter (x sphericity),
    eps void fraction."""
    d = d_p * sphericity
    visc = 150.0 * mu * (1.0 - eps) ** 2 * v_s / (eps ** 3 * d ** 2)
    iner = 1.75 * rho * (1.0 - eps) * v_s ** 2 / (eps ** 3 * d)
    return (visc + iner) * L


def duct_friction_factor(Re, laminar_fRe=64.0):
    """Darcy friction factor: laminar f = C/Re, turbulent Blasius; the larger is used
    (conservative through transition)."""
    Re = max(Re, 1e-9)
    return max(laminar_fRe / Re, 0.316 * Re ** -0.25)


def radial_slot_friction(Q, h, r1, r2, rho, mu):
    """Friction loss [Pa] of radial flow between parallel discs (gap h) from r1 to r2.

    Laminar (radial Poiseuille): 6 mu Q ln(r2/r1) / (pi h^3).
    Turbulent: Blasius friction with D_h = 2h integrated in closed form.
    The larger of the two is returned."""
    lam = 6.0 * mu * Q * math.log(r2 / r1) / (math.pi * h ** 3)
    c = Q / (2.0 * math.pi * h)
    turb = (0.316 * (rho * 2.0 * h / mu) ** -0.25 * c ** 1.75 * rho / (4.0 * h)
            * (4.0 / 3.0) * (r1 ** -0.75 - r2 ** -0.75))
    return max(lam, turb)


# --------------------------------------------------------------------------
# make-up air inlet: air-wash path in parallel with the rim leak
# --------------------------------------------------------------------------
def airwash_parts(mdot, p, g, T_C):
    """Loss breakdown [Pa] of the air-wash path for a mass flow [kg/s] of air at T_C."""
    aw, dome, b = p["airwash"], p["dome"], p["basket"]
    rho, mu = rho_at(p["ambient"], T_C), mu_air(T_C)
    Q = abs(mdot) / rho
    V_e, V_a = Q / g["A_entry"], Q / g["A_annulus"]
    V_si, V_so = Q / g["A_slot_in"], Q / g["A_slot_out"]
    Dh = 2.0 * (dome["r_hole_m"] - b["r_outer_m"])
    f = duct_friction_factor(rho * V_a * Dh / mu, laminar_fRe=96.0)
    return {
        "entry gap": aw["K_entry"] * dyn_head(rho, V_e),
        "turn into annulus": aw["K_turn_in"] * dyn_head(rho, V_a),
        "annulus friction": f * aw["annulus_len_m"] / Dh * dyn_head(rho, V_a),
        "turn on flange": aw["K_turn_out"] * dyn_head(rho, max(V_si, V_a)),
        "slot friction": radial_slot_friction(Q, aw["slot_h_m"], dome["r_hole_m"],
                                              aw["r_flange_m"], rho, mu),
        "slot exit": aw["K_exit"] * dyn_head(rho, V_so),
    }


def airwash_dp(mdot, p, g, T_C):
    return sum(airwash_parts(mdot, p, g, T_C).values())


def airwash_mdot(dp, p, g, T_C):
    """Inverse of airwash_dp (signed).  The path is nearly quadratic, so the
    fixed-point m <- m sqrt(dp/dp(m)) converges in a few iterations."""
    if dp == 0.0:
        return 0.0
    target = abs(dp)
    rho = rho_at(p["ambient"], T_C)
    m = g["A_slot_in"] * math.sqrt(2.0 * rho * target / 3.0)
    for _ in range(40):
        cur = airwash_dp(m, p, g, T_C)
        m_new = m * math.sqrt(target / cur)
        if abs(m_new - m) <= 1e-10 * m_new:
            m = m_new
            break
        m = m_new
    return math.copysign(m, dp)


def rim_leak_mdot(dp, p, g, T_C):
    """Signed mass flow [kg/s] through the rim leak for an under-pressure dp [Pa]."""
    rl = p["rim_leak"]
    rho, mu = rho_at(p["ambient"], T_C), mu_air(T_C)
    if p.get("scheme", "T") == "R":
        sr = p["scheme_R"]
        return orifice_mdot(dp, sr["rim_area_m2"], sr["Cd"], rho)
    if rl["model"] == "slot":
        return slot_mdot(dp, rl["gap_h_m"], rl["circumference_m"], rl["land_m"], rho, mu,
                         rl["K_slot_minor"])
    return orifice_mdot(dp, g["A_rim_leak"], rl["Cd"], rho)


def inlet_split(mdot_total, p, g=None, T_dome_C=None):
    """Solve the parallel make-up network.

    mdot_total  total make-up mass flow that must enter the dome [kg/s]
                (0 = fan off: buoyancy-driven chimney flow, in at the rim, out at the top)
    T_dome_C    mean gas temperature under the dome (stack effect); None = no stack term
    Returns dict with the dome under-pressure at rim level (dp_rim, Pa, positive =
    dome below ambient), under-pressure at the slot level (dp_top), branch mass
    flows (positive = into the dome), air-wash fraction, velocities and loss parts.
    """
    g = g or geom(p)
    amb = p["ambient"]
    T_a = T_makeup(amb)                 # temperature of the air drawn in
    rho_a = rho_ambient(amb)            # reference density for the reported volume flows
    use_aw = p["airwash"]["enabled"] and p.get("scheme", "T") != "R"
    if T_dome_C is None:
        dp_stack, T_out = 0.0, T_a
    else:
        H = g["z_ceil"] - 0.5 * p["airwash"]["slot_h_m"] - g["z_rim"]
        dp_stack = (rho_at(amb, T_a) - rho_at(amb, T_dome_C)) * G * H
        T_out = T_dome_C

    def m_leak(dp):          # inflow uses ambient air, outflow uses dome gas
        return rim_leak_mdot(dp, p, g, T_a if dp >= 0 else T_out)

    def m_aw(dp_rim):
        if not use_aw:
            return 0.0
        d = dp_rim - dp_stack
        return airwash_mdot(d, p, g, T_a if d >= 0 else T_out)

    def resid(dp):
        return m_leak(dp) + m_aw(dp) - mdot_total

    lo, hi = -10.0, 10.0
    while resid(hi) < 0.0:
        hi *= 4.0
        if hi > 1e7:
            raise RuntimeError("inlet_split: cannot bracket")
    while resid(lo) > 0.0:
        lo *= 4.0
    dp_rim = brentq(resid, lo, hi, xtol=1e-9, rtol=1e-12)
    ml, ma = m_leak(dp_rim), m_aw(dp_rim)
    out = dict(dp_rim=dp_rim, dp_top=dp_rim - dp_stack, dp_stack=dp_stack,
               m_airwash=ma, m_leak=ml,
               frac_airwash=(ma / mdot_total if mdot_total > 0 else float("nan")),
               Q_airwash=ma / rho_a, Q_leak=ml / rho_a)
    rho_in = rho_at(amb, T_a)
    out["V_slot_exit"] = abs(ma) / rho_in / g["A_slot_out"] if use_aw else 0.0
    A_leak = p["scheme_R"]["rim_area_m2"] if p.get("scheme", "T") == "R" else g["A_rim_leak"]
    out["V_leak"] = abs(ml) / rho_in / A_leak
    out["parts_airwash"] = airwash_parts(ma, p, g, T_a) if use_aw else {}
    return out


# --------------------------------------------------------------------------
# pleated particulate filter
# --------------------------------------------------------------------------
def carbon_layer_thickness(p):
    """Thickness [m] the carbon layer adds to the pleated media (combi mode only)."""
    c = p["carbon"]
    if c["mode"] != "combi":
        return 0.0
    return c["combi_areal_mass_kgm2"] / c["combi_bulk_density_kgm3"] + c["combi_scrim_t_m"]


def pleat_geometry(cart, t_media):
    """Pleat-pack geometry -> media area.

    disc (axial flow, straight parallel pleats across a round frame):
        A_media = A_face * 2 s / pitch,  s = sqrt(depth^2 + (pitch/2)^2)
        (the chord lengths of the pleats integrate to A_face / pitch).
    cylinder (radial flow, pleats parallel to the axis, pitch defined at the INNER
        tips where the pleats crowd): n = pi D_i / pitch, flank s from the law of
        cosines between an inner tip and the adjacent outer tip, A = 2 n s H.
    Returns dict (A_face, A_media_gross, A_media, n_pleats, flank_m, w_open_m,
    open_frac, feasible)."""
    d, pitch = cart["pleat_depth_m"], cart["pleat_pitch_m"]
    if cart["type"] == "disc":
        D = cart["diameter_m"] - 2.0 * cart["frame_margin_m"]
        A_face = 0.25 * math.pi * D ** 2
        s = math.hypot(d, 0.5 * pitch)
        n = D / pitch
        A_gross = A_face * 2.0 * s / pitch
        pitch_in = pitch
    elif cart["type"] == "cylinder":
        Do, H = cart["cyl_od_m"], cart["cyl_height_m"]
        Di = Do - 2.0 * d
        if Di <= 0:
            raise ValueError("pleat depth too large for the cylinder OD")
        n = math.floor(math.pi * Di / pitch)
        ro, ri = 0.5 * Do, 0.5 * Di
        s = math.sqrt(ro ** 2 + ri ** 2 - 2.0 * ro * ri * math.cos(math.pi / n))
        A_face = math.pi * Do * H            # outside-in approach area
        A_gross = 2.0 * n * s * H
        pitch_in = math.pi * Do / n          # pitch at the (upstream) outer face
    else:
        raise ValueError("cartridge type must be 'disc' or 'cylinder'")
    w_open = pitch_in - 2.0 * t_media
    w_tight = pitch - 2.0 * t_media          # tightest opening (inner tips of a cylinder)
    return dict(A_face=A_face, A_media_gross=A_gross, A_media=A_gross * cart["usable_frac"],
                n_pleats=n, flank_m=s, pitch_in_m=pitch_in, w_open_m=w_open,
                open_frac=max(w_open, 0.0) / pitch_in,
                feasible=w_tight > max(2.0 * cart["tip_width_m"], 0.25 * t_media))


def pleat_channel_factor(depth, flank, w_up, w_dn, R_over_mu, n=None):
    """Ratio (>= 1) of the pleat-pack pressure drop to the ideal media-only drop
    R_m * (mean media velocity), from a 1-D lubrication model of the pleat channels.

    Each media flank separates an upstream and a downstream channel.  Channel flow
    per flank and unit pleat height: q = -(w^3 / 24 mu) dp/dx (plane Poiseuille,
    half of a channel of local width w).  Flux through the media: (p_u - p_d)/R_m
    (Darcy).  Boundary conditions: all flow enters the upstream channel at x = 0,
    upstream tip closed, downstream channel closed at x = 0 and open at x = depth.
    The problem is linear in the flow and proportional to mu, so the ratio depends
    only on geometry and R_m / mu.

    depth, flank : pleat depth and flank length [m]
    w_up, w_dn   : arrays of local full channel widths [m] at the cell faces
                   x = 0 .. depth (same length N+1)
    R_over_mu    : media resistance / viscosity = (dp_ref / v_ref) / mu_ref [1/m]
    """
    w_up = np.asarray(w_up, dtype=float)
    w_dn = np.asarray(w_dn, dtype=float)
    N = len(w_up) - 1
    dx = depth / N
    Cu = w_up ** 3 / 24.0            # conductance * mu at faces 0..N
    Cd = w_dn ** 3 / 24.0
    kk = (flank / depth) / R_over_mu * dx      # media conductance * mu per cell
    A = np.zeros((2 * N, 2 * N))
    rhs = np.zeros(2 * N)
    for i in range(N):
        u, d = i, N + i
        # upstream cell i
        if i > 0:
            A[u, u] += Cu[i] / dx
            A[u, u - 1] -= Cu[i] / dx
        else:
            rhs[u] += 1.0                      # unit inflow q0 = 1 at x = 0
        if i < N - 1:
            A[u, u] += Cu[i + 1] / dx
            A[u, u + 1] -= Cu[i + 1] / dx
        A[u, u] += kk
        A[u, d] -= kk
        # downstream cell i
        if i > 0:
            A[d, d] += Cd[i] / dx
            A[d, d - 1] -= Cd[i] / dx
        if i < N - 1:
            A[d, d] += Cd[i + 1] / dx
            A[d, d + 1] -= Cd[i + 1] / dx
        else:
            A[d, d] += Cd[N] / (0.5 * dx)      # outflow to p = 0 at x = depth
        A[d, d] += kk
        A[d, u] -= kk
    P = np.linalg.solve(A, rhs)
    p_in = P[0] + 1.0 * (0.5 * dx) / Cu[0]     # pressure at the upstream face for q0 = 1
    ideal = R_over_mu / flank                  # R_m * (q0 / flank) / mu
    return float(p_in / ideal)


@lru_cache(maxsize=512)
def _pleat_factor_cached(depth, flank, w_open, w_tip, R_over_mu, shape, n):
    x = np.linspace(0.0, 1.0, n + 1)
    if shape == "V":
        w_up = np.maximum(w_open * (1.0 - x), w_tip)
        w_dn = np.maximum(w_open * x, w_tip)
    else:                                       # "U": rectangular channels
        w_up = np.full(n + 1, 0.5 * w_open)
        w_dn = np.full(n + 1, 0.5 * w_open)
    return pleat_channel_factor(depth, flank, w_up, w_dn, R_over_mu)


def pleat_factor(cart, geo, media, media_db_meta, extra_dp_ref=0.0, shape="V", n=160):
    """Convenience wrapper: pleat-channel factor for a cartridge/media combination."""
    v_ref = media_db_meta["v_ref_mps"]
    mu_ref = mu_air(media_db_meta["T_ref_C"])
    R_over_mu = (media["dp_ref_Pa"] + extra_dp_ref) / v_ref / mu_ref
    return _pleat_factor_cached(round(cart["pleat_depth_m"], 7), round(geo["flank_m"], 7),
                                round(geo["w_open_m"], 7), round(cart["tip_width_m"], 7),
                                round(R_over_mu, 3), shape, n)


def loading_multiplier(m_areal_gm2, m_double_gm2, exponent=1.0):
    """Media dP multiplier vs collected mass per media area:
    1 + (m / m_double)^n.  PLACEHOLDER model - needs a loading test."""
    if m_areal_gm2 <= 0.0:
        return 1.0
    return 1.0 + (m_areal_gm2 / m_double_gm2) ** exponent


def media_efficiency(eta_ref, v, v_ref=0.053, n=0.35):
    """MPPS efficiency at media velocity v from the value at v_ref:
    -ln(P) ~ v^-n (diffusion-dominated capture, n ~ 0.3-0.5; assumption)."""
    return 1.0 - (1.0 - eta_ref) ** ((v_ref / v) ** n)


# --------------------------------------------------------------------------
# activated-carbon stage
# --------------------------------------------------------------------------
def sherwood_wakao_funazkri(Re, Sc):
    """Sh = 2 + 1.1 Sc^(1/3) Re^0.6 (Wakao & Funazkri 1978), packed beds, 3 < Re < 1e4,
    Re based on superficial velocity and particle diameter."""
    return 2.0 + 1.1 * Sc ** (1.0 / 3.0) * Re ** 0.6


def carbon_ntu(v_s, L, d_p, eps, T_C, D_25=8.0e-6, sphericity=1.0, bypass=0.0, p=P_STD):
    """Single-pass removal efficiency of a granular carbon layer limited by external
    (gas-film) mass transfer: eta = (1 - bypass) (1 - exp(-NTU)), NTU = k_m a L / v_s.

    INITIAL efficiency for a WELL-ADSORBED species on fresh carbon (the granule
    surface is a perfect sink).  It ignores pore diffusion, capacity/breakthrough,
    humidity and competitive adsorption, so it is an upper bound.
    a = 6 (1 - eps) / (sphericity d_p) external area per bed volume.
    D_25: molecular diffusivity of the odorant in air at 25 C (scaled with T^1.75)."""
    rho, mu = rho_air(T_C, p), mu_air(T_C)
    D = D_25 * (K(T_C) / 298.15) ** 1.75
    Re = rho * v_s * d_p / mu
    Sc = mu / (rho * D)
    Sh = sherwood_wakao_funazkri(Re, Sc)
    k_m = Sh * D / d_p
    a = 6.0 * (1.0 - eps) / (sphericity * d_p)
    ntu = k_m * a * L / v_s
    return dict(NTU=ntu, eta=(1.0 - bypass) * (1.0 - math.exp(-ntu)), Re=Re, Sc=Sc, Sh=Sh,
                k_m=k_m, tau_s=L * eps / v_s, ebct_s=L / v_s,
                flag_low_Re=Re < 3.0, flag_shallow=L / d_p < 5.0)


# --------------------------------------------------------------------------
# system curve
# --------------------------------------------------------------------------
GROUPS = ["Make-up inlet", "Intake band + turn", "Grease mesh", "Particulate media",
          "Pleat channels", "Carbon", "Fan inlet", "Exhaust slot"]


class System:
    """Series flow network from room air to room air.

    thermal = "cooking" : gas temperature and humidity from the steady thermal model
              "cold"    : everything at ambient temperature (bench test, no heat)
              float     : fixed gas temperature [deg C] downstream of the dome
    """

    def __init__(self, params=None, thermal="cooking"):
        self.p = params if params is not None else load_params()
        self.g = geom(self.p)
        self.thermal = thermal
        self.media_db = load_media()
        self.media = self.media_db["media"][self.p["cartridge"]["media"]]
        self._cache = {}

    # ---- filter / carbon descriptors --------------------------------------
    def media_thickness(self):
        return self.media["thickness_m"] + carbon_layer_thickness(self.p)

    def pleats(self):
        return pleat_geometry(self.p["cartridge"], self.media_thickness())

    def carbon_mass(self):
        """Activated-carbon mass in the cartridge [kg]."""
        c = self.p["carbon"]
        if c["mode"] == "combi":
            return c["combi_areal_mass_kgm2"] * self.pleats()["A_media"]
        if c["mode"] == "bed":
            A = c["bed_face_area_m2"] or self.g["A_cart_face"]
            return A * c["bed_depth_m"] * c["bed_bulk_density_kgm3"]
        return 0.0

    # ---- thermodynamic state ----------------------------------------------
    def state(self, Q_ref):
        """Gas state and inlet split for an exhaust flow Q_ref [m3/s at ambient density]."""
        p, g = self.p, self.g
        amb = p["ambient"]
        m_tot = rho_ambient(amb) * Q_ref
        if self.thermal == "cooking":
            evap = p["pan"]["evap_gps"] * 1e-3
            s0 = inlet_split(max(m_tot - evap, 1e-9), p, g, None)
            th = thermal_steady(p, Q_ref, g=g, Q_airwash=s0["Q_airwash"])
            T_gas = th["T_gas_C"]
            split = inlet_split(max(m_tot - evap, 1e-9), p, g, T_gas)
        else:
            evap, th = 0.0, None
            T_gas = amb["T_C"] if self.thermal == "cold" else float(self.thermal)
            split = inlet_split(m_tot, p, g, None if self.thermal == "cold" else T_gas)
        ms = moist_state(Q_ref, evap, T_gas, amb)
        rho_g = rho_air(T_gas, amb["p_Pa"], ms["w"])
        return dict(m_total=m_tot, T_gas_C=T_gas, w=ms["w"], moist=ms, rho_gas=rho_g,
                    mu_gas=mu_air(T_gas), Q_gas=m_tot / rho_g, split=split, thermal=th)

    # ---- element losses -----------------------------------------------------
    def breakdown(self, Q_ref, eye_d=None, loading_gm2=None):
        """Pressure-loss breakdown [Pa] by element group plus the supporting numbers."""
        key = (round(float(Q_ref), 10), eye_d, loading_gm2)
        if key in self._cache:
            return self._cache[key]
        p, g = self.p, self.g
        b, cart, c = p["basket"], p["cartridge"], p["carbon"]
        st = self.state(Q_ref)
        rho, mu, Q = st["rho_gas"], st["mu_gas"], st["Q_gas"]
        dp = dict.fromkeys(GROUPS, 0.0)
        info = {}

        # (a) make-up inlet: under-pressure at band level relative to ambient
        sp = st["split"]
        H_band = g["z_band_mid"] - g["z_rim"]
        H_slot = g["z_ceil"] - 0.5 * p["airwash"]["slot_h_m"] - g["z_rim"]
        dp["Make-up inlet"] = sp["dp_rim"] - sp["dp_stack"] * (H_band / H_slot if H_slot > 0 else 0.0)

        # (b) perforated intake band + turn inside the basket
        V_b = Q / g["A_band_gross"]
        K_band = K_perforated(b["band_open_frac"], b["band_sheet_t_m"] / b["band_hole_d_m"])
        dp["Intake band + turn"] = (K_band + b["K_turn_inside"]) * dyn_head(rho, V_b)
        info["band"] = dict(K=K_band, V_approach=V_b, V_hole=V_b / b["band_open_frac"],
                            Re_hole=rho * V_b / b["band_open_frac"] * b["band_hole_d_m"] / mu)

        # (c) grease mesh pad
        mp = p["mesh_pad"]
        A_mesh = mp["face_area_m2"] or g["A_cart_face"]
        V_m = Q / A_mesh
        f_mesh = screen_open_fraction(mp["wire_d_m"], mp["mesh_per_inch"])
        Re_w = rho * (V_m / f_mesh) * mp["wire_d_m"] / mu
        K_layer = mp["K_per_layer_override"] or K_screen(f_mesh, Re_w)
        dp["Grease mesh"] = mp["n_layers"] * K_layer * dyn_head(rho, V_m)
        v_flood = 0.107 * math.sqrt((mp.get("oil_density_kgm3", 900.0) - rho) / rho)
        info["mesh"] = dict(K_layer=K_layer, open_frac=f_mesh, Re_wire=Re_w, V_face=V_m,
                            v_flood=v_flood, flood_frac=V_m / v_flood)

        # (d) pleated particulate media
        meta = self.media_db["_meta"]
        geo = self.pleats()
        v_med = Q / geo["A_media"]
        mu_ratio = mu / mu_air(meta["T_ref_C"])
        lin = (v_med / meta["v_ref_mps"]) * mu_ratio
        load = cart["loading_gm2"] if loading_gm2 is None else loading_gm2
        mult = loading_multiplier(load, cart["loading_double_gm2"], cart["loading_exponent"])
        dp["Particulate media"] = self.media["dp_ref_Pa"] * lin * mult
        extra = c["combi_dp_ref_Pa"] if c["mode"] == "combi" else 0.0
        fac = pleat_factor(cart, geo, self.media, meta, extra_dp_ref=extra)
        sig = max(geo["open_frac"], 0.05)      # geo["feasible"] is False when the pleats choke
        U_ch = Q / geo["A_face"] / sig
        K_ce = 0.5 * (1.0 - sig) ** 0.75 + (1.0 - sig) ** 2
        dp["Pleat channels"] = ((fac - 1.0) * (self.media["dp_ref_Pa"] + extra) * lin
                                + K_ce * dyn_head(rho, U_ch))
        info["filter"] = dict(geo, v_media=v_med, pleat_factor=fac, loading_mult=mult,
                              U_channel=U_ch, t_media=self.media_thickness(),
                              eta_mpps=media_efficiency(self.media["eta_mpps"], v_med,
                                                        meta["v_ref_mps"],
                                                        meta["efficiency_velocity_exponent"]))

        # (e) carbon
        if c["mode"] == "combi":
            dp["Carbon"] = c["combi_dp_ref_Pa"] * lin
            L_c = c["combi_areal_mass_kgm2"] / c["combi_bulk_density_kgm3"]
            info["carbon"] = carbon_ntu(v_med, L_c, c["combi_granule_d_m"], c["combi_void"],
                                        st["T_gas_C"], c["D_ab_25C_m2s"],
                                        bypass=c["combi_bypass_frac"], p=p["ambient"]["p_Pa"])
        elif c["mode"] == "bed":
            A_bed = c["bed_face_area_m2"] or g["A_cart_face"]
            v_s = Q / A_bed
            dp["Carbon"] = ergun_dp(v_s, c["bed_depth_m"], c["bed_granule_d_m"], c["bed_void"],
                                    rho, mu, c["bed_sphericity"])
            info["carbon"] = carbon_ntu(v_s, c["bed_depth_m"], c["bed_granule_d_m"],
                                        c["bed_void"], st["T_gas_C"], c["D_ab_25C_m2s"],
                                        sphericity=c["bed_sphericity"],
                                        bypass=c["bed_bypass_frac"], p=p["ambient"]["p_Pa"])
        else:
            info["carbon"] = None
        info["carbon_mass_kg"] = self.carbon_mass()

        # (f) fan inlet plenum and exhaust slot
        fi, ex = p["fan_inlet"], p["exhaust"]
        d_eye = eye_d or fi["eye_d_m"]
        V_eye = Q / (0.25 * math.pi * d_eye ** 2)
        V_cur = Q / (math.pi * d_eye * fi["plenum_gap_m"])
        dp["Fan inlet"] = fi["K_eye"] * dyn_head(rho, V_eye) + fi["K_curtain"] * dyn_head(rho, V_cur)
        A_ex = 2.0 * math.pi * ex["slot_r_m"] * ex["slot_h_m"] * ex["open_frac"]
        V_ex = Q / A_ex
        K_ex = ex["K_slot"] + (K_perforated(ex["grille_open_frac"]) if ex["grille_open_frac"] else 0.0)
        dp["Exhaust slot"] = K_ex * dyn_head(rho, V_ex)
        info["fan_inlet"] = dict(V_eye=V_eye, V_curtain=V_cur, d_eye=d_eye)
        info["exhaust"] = dict(V_slot=V_ex, A=A_ex)

        out = dict(Q_ref=Q_ref, dp=dp, total=sum(dp.values()), state=st, info=info,
                   feasible=geo["feasible"])
        self._cache[key] = out
        return out

    def dp_total(self, Q_ref, eye_d=None, loading_gm2=None):
        """System pressure requirement [Pa] at exhaust flow Q_ref [m3/s, ambient density]."""
        if Q_ref <= 0.0:
            return 0.0
        return self.breakdown(Q_ref, eye_d, loading_gm2)["total"]


# --------------------------------------------------------------------------
# radiation: view factors (Monte-Carlo ray casting) and gray-diffuse radiosity
# --------------------------------------------------------------------------
def view_factor_coaxial_discs(r1, r2, h):
    """F_1->2 between parallel coaxial discs of radii r1, r2 a distance h apart
    (analytic; e.g. Incropera Table 13.2 / Howell catalogue C-41)."""
    R1, R2 = r1 / h, r2 / h
    S = 1.0 + (1.0 + R2 ** 2) / R1 ** 2
    return 0.5 * (S - math.sqrt(S * S - 4.0 * (r2 / r1) ** 2))


def _trace(P, D, r_floor, r_rim, H, r_b, z_tray, z_fl, r_fl):
    """Classify rays (origin P, unit direction D) leaving the pan floor or wall.
    Returns codes 0 floor, 1 wall, 2 glass, 3 module (tray, basket side, flange)."""
    n = len(P)
    hit = np.full(n, 2, dtype=int)
    dz = D[:, 2]
    down = dz < 0.0
    if np.any(down):
        t = -P[down, 2] / dz[down]
        xy = P[down, :2] + t[:, None] * D[down, :2]
        hit[down] = np.where(np.hypot(xy[:, 0], xy[:, 1]) < r_floor, 0, 1)
    up = np.where(~down)[0]
    Pu, Du = P[up], D[up]
    dzu = np.maximum(Du[:, 2], 1e-12)

    def r_at(z):
        t = (z - Pu[:, 2]) / dzu
        xy = Pu[:, :2] + t[:, None] * Du[:, :2]
        return np.hypot(xy[:, 0], xy[:, 1])

    blocked = r_at(H) > r_rim                      # hits the pan wall before the rim plane
    tray = r_at(z_tray) < r_b
    a = Du[:, 0] ** 2 + Du[:, 1] ** 2
    bq = 2.0 * (Pu[:, 0] * Du[:, 0] + Pu[:, 1] * Du[:, 1])
    cq = Pu[:, 0] ** 2 + Pu[:, 1] ** 2 - r_b ** 2
    disc = bq * bq - 4.0 * a * cq
    ok = (disc > 0.0) & (a > 1e-14) & (cq > 0.0)   # origin outside the cylinder radius
    t1 = np.where(ok, (-bq - np.sqrt(np.where(ok, disc, 0.0))) / np.where(ok, 2.0 * a, 1.0), -1.0)
    z1 = Pu[:, 2] + t1 * Du[:, 2]
    side = ok & (t1 > 0.0) & (z1 >= z_tray) & (z1 <= z_fl)
    rf = r_at(z_fl)
    flange = (rf > r_b) & (rf < r_fl)
    res = np.where(blocked, 1, np.where(tray | side | flange, 3, 2))
    hit[up] = res
    return hit


@lru_cache(maxsize=64)
def _view_factors_mc(r_floor, r_rim, H, r_b, z_tray, z_fl, r_fl, n_rays, seed):
    rng = np.random.default_rng(seed)

    def hemi(n):
        u1, u2 = rng.random(n), rng.random(n)
        s, phi = np.sqrt(u1), 2.0 * math.pi * u2
        return s * np.cos(phi), s * np.sin(phi), np.sqrt(1.0 - u1)

    # floor: points on the +x radius (axisymmetry), normal +z
    r = r_floor * np.sqrt(rng.random(n_rays))
    a, b, c = hemi(n_rays)
    hit_f = _trace(np.column_stack([r, np.zeros(n_rays), np.zeros(n_rays)]),
                   np.column_stack([a, b, c]), r_floor, r_rim, H, r_b, z_tray, z_fl, r_fl)
    # wall (frustum): area-uniform points, inward normal n, meridional tangent t1
    u = rng.random(n_rays)
    if abs(r_rim - r_floor) > 1e-9:
        r = np.sqrt(r_floor ** 2 + u * (r_rim ** 2 - r_floor ** 2))
        z = H * (r - r_floor) / (r_rim - r_floor)
    else:
        r, z = np.full(n_rays, r_floor), H * u
    Ls = math.hypot(r_rim - r_floor, H)
    nrm = np.array([-H, 0.0, r_rim - r_floor]) / Ls
    t1 = np.array([r_rim - r_floor, 0.0, H]) / Ls
    t2 = np.array([0.0, 1.0, 0.0])
    a, b, c = hemi(n_rays)
    Dw = a[:, None] * t1 + b[:, None] * t2 + c[:, None] * nrm
    hit_w = _trace(np.column_stack([r, np.zeros(n_rays), z]), Dw,
                   r_floor, r_rim, H, r_b, z_tray, z_fl, r_fl)
    Ff = np.bincount(hit_f, minlength=4) / n_rays
    Fw = np.bincount(hit_w, minlength=4) / n_rays
    return tuple(Ff), tuple(Fw)


VF_RAYS, VF_SEED = 300000, 7     # Monte-Carlo settings used by view_factors()


def view_factors(p, g=None, n_rays=None, seed=None):
    """4-surface enclosure [floor, wall, glass, module]: areas A and view-factor
    matrix F.  Rows floor and wall come from Monte-Carlo ray casting (cosine-weighted,
    fixed seed), the others from reciprocity and closure."""
    g = g or geom(p)
    n_rays = VF_RAYS if n_rays is None else n_rays
    seed = VF_SEED if seed is None else seed
    pan, b, aw = p["pan"], p["basket"], p["airwash"]
    Ff, Fw = _view_factors_mc(pan["r_floor_m"], pan["r_rim_m"], pan["height_m"], b["r_outer_m"],
                              round(g["z_tray"], 6), round(g["z_flange"], 6), aw["r_flange_m"],
                              n_rays, seed)
    A = np.array([g["A_floor"], g["A_wall"], g["A_glass"], g["A_module"]])
    F = np.zeros((4, 4))
    F[0] = Ff
    F[1] = Fw
    mc_recip_err = abs(A[0] * Ff[1] - A[1] * Fw[0]) / (A[0] * Ff[1])
    F[1, 0] = A[0] * F[0, 1] / A[1]                 # enforce reciprocity floor<->wall
    F[1, 1] = 1.0 - F[1, 0] - F[1, 2] - F[1, 3]
    F[3, 0] = A[0] * F[0, 3] / A[3]
    F[3, 1] = A[1] * F[1, 3] / A[3]
    F[3, 2] = 1.0 - F[3, 0] - F[3, 1]
    F[2, 0] = A[0] * F[0, 2] / A[2]
    F[2, 1] = A[1] * F[1, 2] / A[2]
    F[2, 3] = A[3] * F[3, 2] / A[2]
    F[2, 2] = 1.0 - F[2, 0] - F[2, 1] - F[2, 3]
    return A, F, mc_recip_err


def radiosity_net(A, F, eps, T_C):
    """Net radiative heat LEAVING each surface [W] of a gray-diffuse enclosure."""
    eps = np.asarray(eps, dtype=float)
    Eb = SIGMA * K(np.asarray(T_C, dtype=float)) ** 4
    M = np.eye(len(A)) - (1.0 - eps)[:, None] * F
    J = np.linalg.solve(M, eps * Eb)
    return A * (J - F @ J)


# --------------------------------------------------------------------------
# convection correlations
# --------------------------------------------------------------------------
def h_natural_plate_up(Ts_C, Tinf_C, L):
    """Hot horizontal plate facing up (L = area/perimeter): Nu = 0.54 Ra^1/4
    (Ra < 1e7), 0.15 Ra^1/3 above (McAdams / Incropera eq. 9.30-9.31)."""
    Tf = 0.5 * (Ts_C + Tinf_C)
    dT = abs(Ts_C - Tinf_C)
    if dT < 1e-9:
        return 0.0
    Ra = G * dT / K(Tf) * L ** 3 / (nu_air(Tf) * alpha_air(Tf))
    Nu = 0.54 * Ra ** 0.25 if Ra < 1e7 else 0.15 * Ra ** (1.0 / 3.0)
    return Nu * k_air(Tf) / L


def h_natural_vertical(Ts_C, Tinf_C, L):
    """Vertical plate, laminar: Nu = 0.59 Ra^1/4 (McAdams)."""
    Tf = 0.5 * (Ts_C + Tinf_C)
    dT = abs(Ts_C - Tinf_C)
    if dT < 1e-9:
        return 0.0
    Ra = G * dT / K(Tf) * L ** 3 / (nu_air(Tf) * alpha_air(Tf))
    return 0.59 * Ra ** 0.25 * k_air(Tf) / L


def h_forced_plate(U, L, Tf_C):
    """Laminar flat plate average: Nu = 0.664 Re^1/2 Pr^1/3."""
    if U <= 0.0:
        return 0.0
    Re = U * L / nu_air(Tf_C)
    return 0.664 * math.sqrt(Re) * pr_air(Tf_C) ** (1.0 / 3.0) * k_air(Tf_C) / L


def h_mixed(h_nat, h_forced):
    """Churchill-type blend for assisting mixed convection: (h_n^3 + h_f^3)^(1/3)."""
    return (h_nat ** 3 + h_forced ** 3) ** (1.0 / 3.0)


# --------------------------------------------------------------------------
# steady lumped energy balance of the dome
# --------------------------------------------------------------------------
def thermal_steady(p, Q_ref, g=None, Q_airwash=None, T_floor_C=None, T_wall_C=None,
                   evap_gps=None):
    """Steady temperatures of the dome gas (= gas at the filter face), the glass and
    the lower module for an exhaust flow Q_ref [m3/s at ambient density].

    Nodes: well-mixed gas T_gas, glass inner surface T_gi (mean), module (tray +
    basket) T_mod.  Pan floor and wall temperatures are prescribed.
      gas   : m_in cp (T_gas - T_amb) = conv(floor) + conv(wall) + h_gi A_g (T_gi - T_aw)
                                        + hA_mod (T_mod - T_gas) + m_evap cp_v (T_vap - T_gas)
      glass : net radiation absorbed = h_gi A_g (T_gi - T_aw) + U_out A_g (T_gi - T_amb),
              U_out = 1 / (t/k + 1/h_ext)
      module: net radiation absorbed = hA_mod (T_mod - T_gas)
    Radiation: 4-surface gray-diffuse radiosity (floor, wall, glass, module).
    Air-wash: the glass sees a film temperature T_aw = T_gas - eta_film (T_gas - T_amb)
    and an enhanced h_gi (both PLACEHOLDER parameters to be calibrated with CFD).
    Q_airwash: air-wash volume flow [m3/s]; None -> taken from inlet_split; 0 -> no air-wash.
    """
    g = g or geom(p)
    amb, pan, dome, b = p["ambient"], p["pan"], p["dome"], p["basket"]
    T_a = amb["T_C"]
    T_in = T_makeup(amb)
    T_f = pan["T_floor_C"] if T_floor_C is None else T_floor_C
    T_w = pan["T_wall_C"] if T_wall_C is None else T_wall_C
    m_evap = (pan["evap_gps"] if evap_gps is None else evap_gps) * 1e-3
    rho_a = rho_ambient(amb)
    w_a = w_ambient(amb)
    m_in = max(rho_a * Q_ref - m_evap, 1e-9)
    if Q_airwash is None:
        Q_airwash = inlet_split(m_in, p, g, None)["Q_airwash"]
    aw_on = Q_airwash > 1e-9
    if aw_on:
        h_gi = max(dome["h_in_natural_Wm2K"], dome["h_in_airwash_Wm2K"]
                   * math.sqrt(Q_airwash / (dome["h_in_airwash_ref_Lps"] * 1e-3)))
        eta_f = dome["airwash_film_effectiveness"]
    else:
        h_gi, eta_f = dome["h_in_natural_Wm2K"], 0.0
    U_out = 1.0 / (dome["glass_t_m"] / dome["glass_k_WmK"] + 1.0 / dome["h_ext_Wm2K"])
    A, F, _ = view_factors(p, g)
    fc = pan["food_cover_frac"]
    eps_floor = (1.0 - fc) * pan["emissivity"] + fc * pan["food_emissivity"]
    Eb_floor = ((1.0 - fc) * pan["emissivity"] * K(T_f) ** 4
                + fc * pan["food_emissivity"] * K(pan["T_food_C"]) ** 4) / eps_floor
    T_floor_rad = Eb_floor ** 0.25 - T0            # effective radiating temperature
    eps = [eps_floor, pan["emissivity"], dome["glass_emissivity"], b["emissivity"]]
    L_floor = 0.5 * pan["r_floor_m"]               # area / perimeter of a disc = r/2
    L_wall = math.hypot(pan["r_rim_m"] - pan["r_floor_m"], pan["height_m"])
    hA_mod = b["hA_gas_WK"]

    def parts(x):
        T_gas, T_gi, T_mod = x
        rho_g = rho_at(amb, T_gas)
        U_in = (rho_a * Q_ref / rho_g) / (2.0 * math.pi * 0.5 * pan["r_floor_m"] * pan["height_m"])
        hf = pan["h_enhance"] * h_mixed(h_natural_plate_up(T_f, T_gas, L_floor),
                                        h_forced_plate(U_in, pan["r_floor_m"], 0.5 * (T_f + T_gas)))
        hfood = pan["h_enhance"] * h_mixed(h_natural_plate_up(pan["T_food_C"], T_gas, L_floor),
                                           h_forced_plate(U_in, pan["r_floor_m"],
                                                          0.5 * (pan["T_food_C"] + T_gas)))
        hw = pan["h_enhance"] * h_mixed(h_natural_vertical(T_w, T_gas, L_wall),
                                        h_forced_plate(U_in, L_wall, 0.5 * (T_w + T_gas)))
        q = {}
        q["floor_conv"] = (hf * A[0] * (1.0 - fc) * (T_f - T_gas)
                           + hfood * A[0] * fc * (pan["T_food_C"] - T_gas))
        q["wall_conv"] = hw * A[1] * (T_w - T_gas)
        T_aw = T_gas - eta_f * (T_gas - T_in)
        q["glass_to_gas"] = h_gi * A[2] * (T_gi - T_aw)
        q["module_to_gas"] = hA_mod * (T_mod - T_gas)
        q["vapour_sensible"] = m_evap * CP_WV * (pan["T_vapour_C"] - T_gas)
        qr = radiosity_net(A, F, eps, [T_floor_rad, T_w, T_gi, T_mod])
        q["rad_floor"], q["rad_wall"] = qr[0], qr[1]
        q["rad_to_glass"], q["rad_to_module"] = -qr[2], -qr[3]
        q["loss_to_room"] = U_out * A[2] * (T_gi - T_a)
        cp_in = (cp_air(0.5 * (T_gas + T_in)) + w_a * CP_WV) / (1.0 + w_a)  # moist make-up air
        q["exhaust_sensible"] = m_in * cp_in * (T_gas - T_in)
        return q, dict(h_floor=hf, h_wall=hw, h_glass_in=h_gi, eta_film=eta_f, U_in=U_in)

    def resid(x):
        q, _ = parts(x)
        return [q["floor_conv"] + q["wall_conv"] + q["glass_to_gas"] + q["module_to_gas"]
                + q["vapour_sensible"] - q["exhaust_sensible"],
                q["rad_to_glass"] - q["glass_to_gas"] - q["loss_to_room"],
                q["rad_to_module"] - q["module_to_gas"]]

    sol = root(resid, [0.5 * (T_in + T_f) * 0.5 + 20.0, 0.5 * (T_a + T_f), 0.5 * (T_a + T_f)],
               method="hybr", tol=1e-10)
    if not sol.success:
        sol = root(resid, [T_in + 5.0, T_in + 10.0, T_in + 10.0], method="lm", tol=1e-12)
    T_gas, T_gi, T_mod = (float(v) for v in sol.x)
    q, h = parts(sol.x)
    T_go = T_a + (T_gi - T_a) * (1.0 / dome["h_ext_Wm2K"]) * U_out
    pan_out = q["floor_conv"] + q["wall_conv"] + q["rad_floor"] + q["rad_wall"] + q["vapour_sensible"]
    closure = pan_out - q["exhaust_sensible"] - q["loss_to_room"]
    return dict(T_gas_C=T_gas, T_glass_in_C=T_gi, T_glass_out_C=T_go, T_module_C=T_mod,
                q_W=q, h=h, converged=bool(sol.success),
                residual_W=float(np.max(np.abs(resid(sol.x)))),
                closure_W=float(closure), pan_heat_W=float(pan_out), airwash_on=aw_on,
                Q_airwash=Q_airwash, T_makeup_C=T_in)


def fan_off_state(p, g=None, T_floor_C=None, T_wall_C=None, evap_gps=0.0, iters=30):
    """Fan off: buoyancy-driven chimney flow (in at the rim leak, out through the
    air-wash annulus) and the resulting dome temperatures (fixed-point iteration)."""
    g = g or geom(p)
    T = 120.0
    for _ in range(iters):
        sp = inlet_split(0.0, p, g, T)
        Qc = max(sp["Q_leak"], 1e-7)
        th = thermal_steady(p, Qc, g=g, Q_airwash=0.0, T_floor_C=T_floor_C, T_wall_C=T_wall_C,
                            evap_gps=evap_gps)
        T_new = 0.5 * T + 0.5 * th["T_gas_C"]
        if abs(T_new - T) < 1e-4:
            T = T_new
            break
        T = T_new
    th["Q_chimney"] = Qc
    th["split"] = sp
    return th


def glass_temperature_compare(p, Q_ref):
    """Glass temperature with the air-wash (scheme T) and without (scheme R)."""
    out = {}
    for name in ("T", "R"):
        pp = copy.deepcopy(p)
        pp["scheme"] = name
        th = thermal_steady(pp, Q_ref)
        out[name] = dict(T_glass_in_C=th["T_glass_in_C"], T_glass_out_C=th["T_glass_out_C"],
                         T_gas_C=th["T_gas_C"])
    return out


# --------------------------------------------------------------------------
# fans
# --------------------------------------------------------------------------
class Fan:
    """Fan curve at rated speed (data/fans.json) with affinity-law scaling.

    Q ~ N,  dP ~ N^2 rho,  P_shaft ~ N^3 rho.  Curves are static pressure vs actual
    volume flow at the catalog density (1.2 kg/m3)."""

    def __init__(self, fan_id, db=None):
        db = db or load_fans()
        d = db["fans"][fan_id]
        shape = db["shapes"][d["type"]]
        self.id, self.d, self.label, self.type = fan_id, d, d["label"], d["type"]
        self.status = d.get("status", "")
        self.rho_cat = db["_meta"]["rho_catalog_kgm3"]
        self.N_rated = d["N_rated_rpm"]
        self.P_rated = d["P_rated_W"]
        self.noise_rated = d["noise_dBA"]
        self.noise_dist = d.get("noise_distance_m", 1.0)
        self.inlet_d = d["inlet_d_mm"] * 1e-3
        self.kind = d.get("kind", "catalog")
        self.max_s = d.get("max_speed_ratio", 1.0)   # highest usable speed / rated speed
        if "curve" in d:                         # explicit datasheet points win
            self.Q = np.asarray(d["curve"]["Q_Lps"], dtype=float) * 1e-3
            self.dP = np.asarray(d["curve"]["dP_Pa"], dtype=float)
        else:
            self.Q = np.asarray(shape["phi"]) * d["Q_free_Lps"] * 1e-3
            self.dP = np.asarray(shape["psi"]) * d["dP_shutoff_Pa"]
        self.Q_free = float(self.Q[-1])
        self.dP_shutoff = float(self.dP[0])
        self._phi, self._pw = np.asarray(shape["phi"]), np.asarray(shape["power"])
        # stall boundary: interior pressure maximum if the curve has one, else the
        # tabulated knee of the fan type
        i_max = int(np.argmax(self.dP))
        self.stall_frac = (self.Q[i_max] / self.Q_free if i_max > 0
                           else d.get("stall_q_frac", shape["stall_q_frac"]))

    def dp(self, Q, s=1.0, rho=None):
        """Static pressure rise [Pa] at actual volume flow Q [m3/s], speed ratio s."""
        rho = self.rho_cat if rho is None else rho
        return s * s * (rho / self.rho_cat) * float(np.interp(Q / s, self.Q, self.dP, right=0.0)) \
            if Q / s <= self.Q_free else \
            -s * s * (rho / self.rho_cat) * (Q / s - self.Q_free) / self.Q_free * self.dP_shutoff

    def power(self, Q, s=1.0, rho=None, P_fixed=0.15):
        """Electrical input [W]: P_fixed + (P_rated - P_fixed) s^3 (rho/rho_cat) g(phi),
        g = normalised power-vs-flow shape of the fan type (1 at free air)."""
        rho = self.rho_cat if rho is None else rho
        gphi = float(np.interp(min(Q / s / self.Q_free, 1.0), self._phi, self._pw))
        return P_fixed + (self.P_rated - P_fixed) * s ** 3 * (rho / self.rho_cat) * gphi

    def stalled(self, Q, s=1.0):
        """True if the operating flow is left of the stall/knee flow at this speed."""
        return (Q / s) < self.stall_frac * self.Q_free


def operating_point(fan, system, speed_rpm=None, loading_gm2=None, P_fixed=None):
    """Intersection of the fan curve (at speed_rpm, default rated) with the system curve.

    The fan handles the hot, humid gas: it sees the actual volume flow Q_gas and the
    gas density.  Returns the highest-flow intersection (the stable one) and the
    number of intersections found."""
    s = 1.0 if speed_rpm is None else speed_rpm / fan.N_rated
    P_fixed = system.p["fan"]["P_fixed_W"] if P_fixed is None else P_fixed

    def f(Q_ref):
        bd = system.breakdown(Q_ref, fan.inlet_d, loading_gm2)
        st = bd["state"]
        return fan.dp(st["Q_gas"], s, st["rho_gas"]) - bd["total"]

    qs = np.linspace(0.01, 1.25, 63) * fan.Q_free * s
    fv = np.array([f(q) for q in qs])
    roots = [brentq(f, qs[i], qs[i + 1], xtol=1e-9) for i in range(len(qs) - 1)
             if fv[i] > 0.0 >= fv[i + 1] or fv[i] < 0.0 <= fv[i + 1]]
    if not roots:
        raise RuntimeError("no fan/system intersection found")
    Q_ref = max(roots)
    return _op_dict(fan, system, Q_ref, s, loading_gm2, P_fixed, len(roots))


def _op_dict(fan, system, Q_ref, s, loading_gm2, P_fixed, n_roots=1):
    bd = system.breakdown(Q_ref, fan.inlet_d, loading_gm2)
    st = bd["state"]
    P_el = fan.power(st["Q_gas"], s, st["rho_gas"], P_fixed)
    return dict(fan=fan.id, Q_ref=Q_ref, Q_gas=st["Q_gas"], dp=bd["total"], speed_ratio=s,
                speed_rpm=s * fan.N_rated, P_elec_W=P_el,
                eta_total=st["Q_gas"] * bd["total"] / P_el, stalled=fan.stalled(st["Q_gas"], s),
                n_intersections=n_roots, T_gas_C=st["T_gas_C"], breakdown=bd,
                feasible=s <= fan.max_s + 1e-9)


def required_speed(fan, system, Q_ref, loading_gm2=None, P_fixed=None):
    """Fan speed needed to deliver Q_ref [m3/s at ambient density] against the system.
    'feasible' is False when the speed exceeds the fan's maximum (rated speed unless the
    fan entry carries max_speed_ratio)."""
    P_fixed = system.p["fan"]["P_fixed_W"] if P_fixed is None else P_fixed
    bd = system.breakdown(Q_ref, fan.inlet_d, loading_gm2)
    st = bd["state"]
    s = brentq(lambda x: fan.dp(st["Q_gas"], x, st["rho_gas"]) - bd["total"], 0.02, 20.0, xtol=1e-9)
    return _op_dict(fan, system, Q_ref, s, loading_gm2, P_fixed)


def fan_sizing(Q_gas, dp, rho=1.0, psi=1.0, speeds_rpm=(2500, 3000, 4000, 5000, 6000)):
    """Similarity sizing of a centrifugal impeller for a duty point.

    Pressure coefficient psi = dp / (0.5 rho u^2) at the operating point (typical:
    backward-curved 0.8-1.1, forward-curved 1.4-2.0).  Returns the tip speed, the
    impeller diameter for each speed and the dimensionless specific speed
    Omega_s = omega sqrt(Q) / (dp/rho)^0.75 (centrifugal machines work best at ~0.4-1.5)."""
    u = math.sqrt(2.0 * dp / (rho * psi))
    rows = []
    for n in speeds_rpm:
        om = 2.0 * math.pi * n / 60.0
        rows.append(dict(rpm=n, D_mm=2e3 * u / om,
                         omega_s=om * math.sqrt(Q_gas) / (dp / rho) ** 0.75))
    return dict(tip_speed=u, air_power_W=Q_gas * dp, rows=rows)


# --------------------------------------------------------------------------
# noise
# --------------------------------------------------------------------------
_OCT = np.array([63.0, 125.0, 250.0, 500.0, 1000.0, 2000.0, 4000.0, 8000.0])
_A_WT = np.array([-26.2, -16.1, -8.6, -3.2, 0.0, 1.2, 1.0, -1.1])
# specific sound power levels Kw (older ASHRAE Handbook / Graham method, as recalled in
# research/K04 10.1) in the I-P form: dB re 1 pW for Q in cfm and P in in. w.g., for the
# inlet OR the outlet alone.  Octave bands 63 Hz .. 8 kHz.
_KW_IP = {"scroll_fc": np.array([53.0, 53.0, 43.0, 36.0, 36.0, 31.0, 26.0, 21.0]),
          "bc": np.array([45.0, 45.0, 43.0, 39.0, 34.0, 28.0, 24.0, 19.0])}
# I-P -> SI (Q in m3/s, P in kPa): + 10 lg(2118.88 cfm per m3/s) + 20 lg(4.01463 in.wg per kPa)
_KW_SI_OFFSET = 10.0 * math.log10(2118.88) + 20.0 * math.log10(4.01463)      # = 45.33 dB
_KW = {k: v + _KW_SI_OFFSET for k, v in _KW_IP.items()}
_BFI = {"scroll_fc": 2.0, "bc": 3.0}


def combine_levels(levels):
    """Energetic sum of incoherent sound levels [dB]."""
    lv = np.asarray([x for x in levels if x is not None and np.isfinite(x)], dtype=float)
    return float(10.0 * np.log10(np.sum(10.0 ** (lv / 10.0)))) if len(lv) else float("-inf")


def spl_at_distance(L_ref, r, r_ref=1.0):
    """Free-field point source: L(r) = L(r_ref) - 20 log10(r / r_ref)."""
    return L_ref - 20.0 * math.log10(r / r_ref)


def lw_from_spl(Lp, r, hemispherical=False):
    """Sound power level from free-field SPL at distance r: Lw = Lp + 20 log r + 11
    (full sphere) or + 8 (hemisphere over a reflecting plane)."""
    return Lp + 20.0 * math.log10(r) + (8.0 if hemispherical else 11.0)


def fan_noise(fan, s, distance_m=1.0, stalled=False, install_dB=0.0, exponent=50.0):
    """Fan sound pressure level [dBA] at a distance, scaled from the catalog rating:
    L = L_rated + 50 log10(N / N_rated)   (fan sound law, e.g. ASHRAE; exponent for
    small fans ranges 40-60).  The nominal value is the BARE fan in free field.
    Returns (nominal, low, high): band = exponent 40..60, +/-3 dB catalog/unit
    tolerance, installation effect from -6 dB (inlet side contained by filter and dome
    plus a lined exhaust path, research/K04 section 10.4) to +5 dB (untreated housing,
    inlet distortion, structure-borne noise); +5 dB (3-8) if in the stall region."""
    ls = math.log10(s)
    base = fan.noise_rated + install_dB + (5.0 if stalled else 0.0)
    nom = base + exponent * ls
    lo = base + (60.0 if s < 1.0 else 40.0) * ls - 3.0 - 6.0
    hi = base + (40.0 if s < 1.0 else 60.0) * ls + 3.0 + 5.0
    cv = lambda L: spl_at_distance(L, distance_m, fan.noise_dist)
    return cv(nom), cv(lo), cv(hi)


def ashrae_fan_lwa(Q_m3s, dp_Pa, fan_type="scroll_fc", bfi_band_hz=500.0, sides=2):
    """A-weighted sound power level [dBA re 1 pW] from the ASHRAE specific-sound-power
    method: Lw(band) = Kw + 10 log10(Q[m3/s]) + 20 log10(P[kPa]) (+BFI in the blade-pass
    band), at peak efficiency.  Kw is for the inlet or the outlet alone; sides=2 (default)
    adds both (+3 dB) for a bare fan radiating from both.  Calibrated on large HVAC fans:
    for miniature DC blowers it is a LOWER-BOUND cross-check only."""
    lw = _KW[fan_type] + 10.0 * math.log10(Q_m3s) + 20.0 * math.log10(dp_Pa / 1000.0)
    lw = lw + np.where(_OCT == bfi_band_hz, _BFI[fan_type], 0.0)
    return combine_levels(lw + _A_WT) + 10.0 * math.log10(sides)


def specific_sound_level(fan, r_hemi=False):
    """Specific sound power level L_s [dBA] of a catalogued fan, defined by
    L_WA = L_s + 10 lg(Q [m3/s]) + 20 lg(dp [Pa]) and evaluated at the knee of its
    curve (50 % of free-air flow) from the catalog dBA.  Catalog levels are measured in
    FREE FIELD 1 m from the fan (K04 10.2), i.e. spherical spreading: L_W = L_p + 11 dB at
    1 m (r_hemi=True would use +8 dB, for a level measured over a reflecting plane).
    research/K03 quotes 38-42 dB(A) for decent small blowers (K03's own audit: probably at
    or above the top of that range)."""
    Q = 0.5 * fan.Q_free
    dp = fan.dp(Q)
    lw = lw_from_spl(fan.noise_rated, fan.noise_dist, hemispherical=r_hemi)
    return lw - 10.0 * math.log10(Q) - 20.0 * math.log10(dp)


def duty_noise(Q_gas, dp, L_s=42.0, distance_m=1.0, hemispherical=False):
    """Fan noise [dBA] at a duty point from a specific sound power level (see above):
    L_p = L_s + 10 lg Q + 20 lg dp - 20 lg r - (11 free field, or 8 over a table).
    Fan-independent cross-check.  L_s = 42 dB(A) with the free-field (spherical)
    conversion reproduces research/K04's fit for catalog scroll blowers,
    LpA(1 m, bare, free-field catalog rating) = 1 + 10 lg Q[L/s] + 20 lg dp[Pa] (+/-2 dB).
    (Before the review the same numbers came from L_s = 39 with the hemispherical
    conversion, which mislabelled them as on-a-table levels and understated L_s by 3 dB.)"""
    lw = L_s + 10.0 * math.log10(Q_gas) + 20.0 * math.log10(dp)
    return lw - 20.0 * math.log10(distance_m) - (8.0 if hemispherical else 11.0)


def flow_noise_lw(v, zeta, S):
    """Regenerated flow noise of an orifice / grille / slot [dB re 1 pW], VDI 2081-type
    estimate: Lw = 10 + 60 lg(v) + 30 lg(zeta) + 10 lg(S), v = velocity in the opening
    [m/s], zeta = loss coefficient on that velocity, S = open area [m2].  +/-8 dB."""
    if v <= 0.0 or S <= 0.0:
        return float("-inf")
    return 10.0 + 60.0 * math.log10(v) + 30.0 * math.log10(max(zeta, 1e-3)) + 10.0 * math.log10(S)


def system_noise(fan, op, system, distance_m=1.0):
    """Total A-weighted level at a distance for an operating point dict (from
    operating_point / required_speed): fan (scaled catalog) + flow noise of the
    band, exhaust slot, air-wash slot and rim leak.  Returns dict."""
    p, g = system.p, system.g
    bd = op["breakdown"]
    st, info = bd["state"], bd["info"]
    nom, lo, hi = fan_noise(fan, op["speed_ratio"], distance_m, op["stalled"],
                            p["fan"]["install_noise_dB"])
    b = p["basket"]
    src = {
        "band": flow_noise_lw(info["band"]["V_hole"], info["band"]["K"] * b["band_open_frac"] ** 2,
                              g["A_band_open"]),
        "exhaust": flow_noise_lw(info["exhaust"]["V_slot"], p["exhaust"]["K_slot"],
                                 info["exhaust"]["A"]),
    }
    sp = st["split"]
    rho_a = rho_ambient(p["ambient"])
    if sp["m_airwash"] > 0:
        V_si = sp["Q_airwash"] / g["A_slot_in"]
        src["air-wash slot"] = flow_noise_lw(V_si, sp["dp_top"] / dyn_head(rho_a, V_si), g["A_slot_in"])
    if sp["m_leak"] > 0 and sp["dp_rim"] > 0:
        V_j = math.sqrt(2.0 * sp["dp_rim"] / rho_a)
        src["rim leak"] = flow_noise_lw(V_j, 1.0, sp["Q_leak"] / V_j)
    flow_lp = {k: v - 20.0 * math.log10(distance_m) - 11.0 for k, v in src.items()}
    flow_tot = combine_levels(flow_lp.values())
    return dict(fan_dBA=nom, fan_lo=lo, fan_hi=hi, flow_dBA=flow_tot, flow_sources=flow_lp,
                total_dBA=combine_levels([nom, flow_tot]),
                total_lo=combine_levels([lo, flow_tot - 8.0]),
                total_hi=combine_levels([hi, flow_tot + 8.0]), distance_m=distance_m)


# --------------------------------------------------------------------------
# plume / capture helpers
# --------------------------------------------------------------------------
def plume_flow_vdi(phi_conv_W, z, D_h, k=0.005, offset=1.26):
    """Thermal-plume volume flow [m3/s] at height z [m] above a hot appliance of
    hydraulic diameter D_h [m] releasing phi_conv_W [W] of CONVECTIVE heat:
        q = k * Phi^(1/3) * (z + offset * D_h)^(5/3)
    k = 0.005 m^(4/3) W^(-1/3) s^-1 (= 18 m^(4/3) W^(-1/3) h^-1, VDI 2052);
    offset = 1.26 (ASHRAE Handbook - HVAC Applications, kitchen ventilation) or
    1.7 (VDI 2052 virtual-origin shift)."""
    return k * phi_conv_W ** (1.0 / 3.0) * (z + offset * D_h) ** (5.0 / 3.0)


def plume_flow_mtt(phi_conv_W, z, alpha=0.13, T_amb_C=25.0, p=P_STD):
    """Morton-Taylor-Turner (1956) point-source plume, top-hat entrainment coefficient
    alpha:  Q = (6 alpha/5) (9 alpha/10)^(1/3) pi^(2/3) B^(1/3) z^(5/3),
    buoyancy flux B = g Phi / (rho cp T_amb).  alpha = 0.13 reproduces k = 0.005."""
    B = G * phi_conv_W / (rho_air(T_amb_C, p) * cp_air(T_amb_C) * K(T_amb_C))
    C = (6.0 * alpha / 5.0) * (9.0 * alpha / 10.0) ** (1.0 / 3.0) * math.pi ** (2.0 / 3.0)
    return C * B ** (1.0 / 3.0) * z ** (5.0 / 3.0)


def open_pan_convective_power(p, T_floor_C=None):
    """Natural-convection heat release [W] of the uncovered pan (floor + wall) into
    room air - the minimum plume source strength (induction hob, no burner gases)."""
    pan, amb = p["pan"], p["ambient"]
    g = geom(p)
    T_f = pan["T_floor_C"] if T_floor_C is None else T_floor_C
    T_w = pan["T_wall_C"] * (T_f / pan["T_floor_C"])
    hf = h_natural_plate_up(T_f, amb["T_C"], 0.5 * pan["r_floor_m"])
    hw = h_natural_vertical(T_w, amb["T_C"], math.hypot(pan["r_rim_m"] - pan["r_floor_m"],
                                                        pan["height_m"]))
    return hf * g["A_floor"] * (T_f - amb["T_C"]) + hw * g["A_wall"] * (T_w - amb["T_C"])


def stack_head(T_gas_C, T_amb_C, h, p=P_STD, w=0.0):
    """Buoyant stack pressure [Pa] of a column of height h: (rho_amb - rho_gas) g h
    (both at humidity ratio w)."""
    return (rho_air(T_amb_C, p, w) - rho_air(T_gas_C, p, w)) * G * h


def min_inflow_velocity(T_gas_C, T_amb_C, h, p=P_STD, w=0.0):
    """Inflow velocity [m/s] whose dynamic head equals the stack head:
    V = sqrt(2 d_rho g h / rho_amb) (densimetric velocity scale for back-flow at an
    opening at the top of a hot enclosure)."""
    return math.sqrt(2.0 * stack_head(T_gas_C, T_amb_C, h, p, w) / rho_air(T_amb_C, p, w))


def min_flow_for_top_inflow(p, T_dome_C, margin_Pa=0.0):
    """Smallest exhaust flow [m3/s, ambient density] for which the under-pressure at
    the air-wash slot stays >= margin (no hot gas escaping through the top opening)."""
    g = geom(p)
    rho_a = rho_ambient(p["ambient"])
    f = lambda Q: inlet_split(rho_a * Q, p, g, T_dome_C)["dp_top"] - margin_Pa
    return brentq(f, 1e-7, 0.05, xtol=1e-9)


def steam_burst_capacity_gps(Q_ref, T_gas_C, amb):
    """Evaporation rate [g/s] at which the steam volume generated (at 100 C, 1 atm)
    equals the exhaust volume flow - above it the dome is pressurised and puffs out."""
    rho_steam = amb["p_Pa"] / (R_WV * K(100.0))
    Q_gas = rho_ambient(amb) * Q_ref / rho_at(amb, T_gas_C)
    return 1e3 * rho_steam * Q_gas


# --------------------------------------------------------------------------
# battery
# --------------------------------------------------------------------------
def battery_runtime(cell, P_load_W, boost_eff=0.88, usable_frac=0.85, eol_frac=1.0,
                    session_min=12.0):
    """Runtime of a cell/pack feeding P_load_W through a DC-DC converter.

    usable energy = V_nom * Ah * usable_frac * eol_frac (usable_frac covers the
    cut-off under load, protection thresholds and rate/temperature effects;
    eol_frac = 0.8 for an aged cell); I^2 R heating in the cell is added to the drain."""
    E_Wh = cell["V_nom"] * cell["capacity_Ah"] * usable_frac * eol_frac
    P_cell = P_load_W / boost_eff
    I = P_cell / cell["V_nom"]
    P_drain = P_cell + I * I * cell["R_int_ohm"]
    t_h = E_Wh / P_drain
    return dict(E_usable_Wh=E_Wh, I_A=I, P_drain_W=P_drain, runtime_min=60.0 * t_h,
                sessions=60.0 * t_h / session_min, C_rate=I / cell["capacity_Ah"],
                heat_W=I * I * cell["R_int_ohm"])


# --------------------------------------------------------------------------
# transient lumped model of the module / battery
# --------------------------------------------------------------------------
def transient_module(p, Q_cook_Lps=5.0, t_cook_s=900.0, t_soak_s=1200.0, soak="off",
                     Q_runon_Lps=3.0, n_tab=7, dt_out=10.0):
    """Module and battery temperatures during a cook and the following heat-soak.

    soak = "off"       burner off, fan off (pan cools with time constant cooldown_tau_s)
           "run_on"    burner off, fan keeps running at Q_runon_Lps
           "burner_on" fan off but the pan stays hot (flat battery / user forgot)
    Nodes: lower module (tray, basket, cartridge frame), upper housing, battery.
    The gas temperature and the radiative-equilibrium temperature of the lower module
    are quasi-steady functions of the pan temperature (tabulated with thermal_steady /
    fan_off_state).  All capacities and conductances are PLACEHOLDERS (pre-CAD).
    """
    from scipy.integrate import solve_ivp
    mt, pan, amb, b = p["module_thermal"], p["pan"], p["ambient"], p["basket"]
    g = geom(p)
    T_a = amb["T_C"]
    sgrid = np.linspace(0.0, 1.0, n_tab)

    def table(mode, Q):
        Tg, Tm = [], []
        for s in sgrid:
            Tf = T_a + s * (pan["T_floor_C"] - T_a)
            Tw = T_a + s * (pan["T_wall_C"] - T_a)
            ev = pan["evap_gps"] * s if mode == "on" else 0.0
            if s < 1e-9:
                Tg.append(T_a), Tm.append(T_a)
                continue
            th = (thermal_steady(p, Q, g=g, T_floor_C=Tf, T_wall_C=Tw, evap_gps=ev)
                  if mode == "on" else fan_off_state(p, g, Tf, Tw))
            Tg.append(th["T_gas_C"]), Tm.append(th["T_module_C"])
        return np.array(Tg), np.array(Tm)

    tab_cook = table("on", Q_cook_Lps * 1e-3)
    tab_soak = table("on", Q_runon_Lps * 1e-3) if soak == "run_on" else table("off", 0.0)
    A_m = g["A_module"]

    def env(t):
        if t <= t_cook_s:
            return 1.0, tab_cook, True
        s = 1.0 if soak == "burner_on" else math.exp(-(t - t_cook_s) / pan["cooldown_tau_s"])
        return s, tab_soak, soak == "run_on"

    def rhs(t, y):
        TL, TU, TB = y
        s, tab, fan_on = env(t)
        Tg = float(np.interp(s, sgrid, tab[0]))
        Tm_eq = float(np.interp(s, sgrid, tab[1]))
        G_rad = 4.0 * SIGMA * b["emissivity"] * A_m * K(0.5 * (TL + Tm_eq)) ** 3
        hA_Ug = mt["hA_upper_gas_on_WK"] if fan_on else mt["hA_upper_gas_off_WK"]
        dTL = ((b["hA_gas_WK"] + G_rad) * (Tm_eq - TL) + mt["G_lower_upper_WK"] * (TU - TL)) / mt["C_lower_JK"]
        dTU = (hA_Ug * (Tg - TU) + mt["G_lower_upper_WK"] * (TL - TU) + mt["hA_upper_amb_WK"] * (T_a - TU)
               + mt["G_upper_batt_WK"] * (TB - TU) + (mt["heat_electronics_W"] if fan_on else 0.0)) / mt["C_upper_JK"]
        dTB = (mt["G_upper_batt_WK"] * (TU - TB) + mt["G_batt_amb_WK"] * (T_a - TB)
               + (mt["heat_batt_W"] if fan_on else 0.0)) / mt["C_batt_JK"]
        return [dTL, dTU, dTB]

    t_end = t_cook_s + t_soak_s
    t_eval = np.arange(0.0, t_end + 0.5 * dt_out, dt_out)
    sol = solve_ivp(rhs, (0.0, t_end), [T_a, T_a, T_a], t_eval=t_eval, max_step=5.0,
                    rtol=1e-6, atol=1e-6)
    s_arr = np.array([env(t)[0] for t in sol.t])
    return dict(t_s=sol.t, T_lower_C=sol.y[0], T_upper_C=sol.y[1], T_batt_C=sol.y[2],
                T_pan_C=T_a + s_arr * (pan["T_floor_C"] - T_a),
                T_batt_max_C=float(np.max(sol.y[2])), T_upper_max_C=float(np.max(sol.y[1])),
                T_lower_max_C=float(np.max(sol.y[0])), soak=soak,
                ok_discharge=bool(np.max(sol.y[2]) <= mt["T_batt_limit_discharge_C"]))


# --------------------------------------------------------------------------
# V1 (founder's current prototype) - documented loss assumptions
# --------------------------------------------------------------------------
V1_ASSUMPTIONS = {
    "holes_n": 16, "hole_d_m": 0.0055, "hole_Cd": 0.62,       # 16 x 5-6 mm make-up holes in the flat lid
    "rim_leak_area_m2": 6.6e-4, "rim_Cd": 0.61,               # same 0.75 mm rim gap as V2 (no rim seal fitted)
    "filter_d_eff_m": 0.090,                                  # 95 mm disc, ~90 mm exposed
    "screen_mesh_per_inch": 20.0, "screen_wire_d_m": 0.0004,  # 20-mesh stainless screen
    "foam_t_m": 0.004, "foam_perm_m2": 5.0e-8, "foam_forch_1pm": 300.0,  # 40 PPI reticulated foam (Darcy-Forchheimer)
    "pad_t_m": 0.003, "pad_resistance_Pa_s_m": 48.0,          # '100 micron' polyester pad: ~2500 L/dm2/min at 200 Pa
    "carbon_t_m": 0.002, "carbon_d_m": 0.0005, "carbon_void": 0.50,      # 2 mm carbon sheet as a packed layer (Ergun)
    "grid_K": 1.0,                                            # open support grid
    "eye_d_m": 0.060, "plenum_gap_m": 0.006, "K_eye": 0.5, "K_curtain": 1.0,
    "exhaust_area_m2": 1.15e-3, "K_exhaust": 1.5,             # ~24 radial slots ~3 x 16 mm (from the prototype photo)
    "_status": "ASSUMED - none of these V1 losses has been measured; see README section 'V1 model'",
}
V1_GROUPS = ["Make-up holes + rim", "Screen + foam", "100-micron pad", "Carbon sheet",
             "Fan inlet", "Exhaust slots"]


class SystemV1:
    """Series loss model of the V1 prototype with the same interface as System
    (gas at a fixed temperature, default 25 C = bench test)."""

    def __init__(self, v1=None, T_gas_C=25.0, ambient=None, sealed_rim=False):
        self.v = dict(V1_ASSUMPTIONS)
        if v1:
            self.v.update(v1)
        if sealed_rim:
            self.v["rim_leak_area_m2"] = 0.0
        self.T_gas = T_gas_C
        self.amb = ambient or {"T_C": 25.0, "p_Pa": P_STD, "RH": 0.5}
        self.p = {"fan": {"P_fixed_W": 0.15, "install_noise_dB": 0.0}}

    def breakdown(self, Q_ref, eye_d=None, loading_gm2=None):
        v, amb = self.v, self.amb
        rho_a = rho_ambient(amb)
        m = rho_a * Q_ref
        rho, mu = rho_at(amb, self.T_gas), mu_air(self.T_gas)
        Q = m / rho
        dp = dict.fromkeys(V1_GROUPS, 0.0)
        A_h = v["holes_n"] * 0.25 * math.pi * v["hole_d_m"] ** 2
        CdA = v["hole_Cd"] * A_h + v["rim_Cd"] * v["rim_leak_area_m2"]
        dp["Make-up holes + rim"] = (m / CdA) ** 2 / (2.0 * rho_a)
        V_hole = math.sqrt(2.0 * dp["Make-up holes + rim"] / rho_a)   # jet velocity in the holes
        A_f = 0.25 * math.pi * v["filter_d_eff_m"] ** 2
        V_f = Q / A_f
        f_s = screen_open_fraction(v["screen_wire_d_m"], v["screen_mesh_per_inch"])
        K_s = K_screen(f_s, rho * (V_f / f_s) * v["screen_wire_d_m"] / mu)
        foam = (mu / v["foam_perm_m2"] * V_f + rho * v["foam_forch_1pm"] * V_f ** 2) * v["foam_t_m"]
        dp["Screen + foam"] = (K_s + v["grid_K"]) * dyn_head(rho, V_f) + foam
        dp["100-micron pad"] = v["pad_resistance_Pa_s_m"] * V_f * mu / mu_air(23.0)
        dp["Carbon sheet"] = ergun_dp(V_f, v["carbon_t_m"], v["carbon_d_m"], v["carbon_void"], rho, mu)
        V_eye = Q / (0.25 * math.pi * v["eye_d_m"] ** 2)
        V_cur = Q / (math.pi * v["eye_d_m"] * v["plenum_gap_m"])
        dp["Fan inlet"] = v["K_eye"] * dyn_head(rho, V_eye) + v["K_curtain"] * dyn_head(rho, V_cur)
        V_ex = Q / v["exhaust_area_m2"]
        dp["Exhaust slots"] = v["K_exhaust"] * dyn_head(rho, V_ex)
        st = dict(m_total=m, T_gas_C=self.T_gas, rho_gas=rho, mu_gas=mu, Q_gas=Q)
        info = dict(V_hole=V_hole, A_holes=A_h, V_face=V_f, V_exhaust=V_ex,
                    hole_flow_frac=v["hole_Cd"] * A_h / CdA,
                    ebct_carbon_s=v["carbon_t_m"] / V_f)
        return dict(Q_ref=Q_ref, dp=dp, total=sum(dp.values()), state=st, info=info)

    def dp_total(self, Q_ref, eye_d=None, loading_gm2=None):
        return 0.0 if Q_ref <= 0 else self.breakdown(Q_ref)["total"]

    def noise(self, fan, op, distance_m=1.0):
        """Fan (scaled catalog) + jet noise of the make-up holes and exhaust slots."""
        info = op["breakdown"]["info"]
        nom, lo, hi = fan_noise(fan, op["speed_ratio"], distance_m, op["stalled"])
        holes = flow_noise_lw(info["V_hole"], 1.0, info["A_holes"] * self.v["hole_Cd"])
        exh = flow_noise_lw(info["V_exhaust"], self.v["K_exhaust"], self.v["exhaust_area_m2"])
        flow = combine_levels([holes, exh]) - 20.0 * math.log10(distance_m) - 11.0
        return dict(fan_dBA=nom, fan_lo=lo, fan_hi=hi, flow_dBA=flow,
                    total_dBA=combine_levels([nom, flow]),
                    total_lo=combine_levels([lo, flow - 8.0]),
                    total_hi=combine_levels([hi, flow + 8.0]), distance_m=distance_m)


# --------------------------------------------------------------------------
# configuration-level evaluation
# --------------------------------------------------------------------------
def evaluate_mode(system, fan, Q_target, cell=None, loading_gm2=None):
    """One operating mode: speed needed for Q_target; if the fan cannot reach it at
    rated speed, the achieved point at rated speed is reported instead."""
    p = system.p
    req = required_speed(fan, system, Q_target, loading_gm2)
    op = req if req["feasible"] else operating_point(fan, system, fan.max_s * fan.N_rated, loading_gm2)
    bd = op["breakdown"]
    st = bd["state"]
    n1 = system_noise(fan, op, system, 1.0)
    n05 = system_noise(fan, op, system, 0.5)
    P_load = op["P_elec_W"] + p["electronics"]["standby_W"]
    duty_dBA = duty_noise(op["Q_gas"], op["dp"])
    out = dict(Q_target_Lps=Q_target * 1e3, reached=req["feasible"], noise_duty_law_1m=duty_dBA,
               speed_needed_rpm=req["speed_rpm"], Q_Lps=op["Q_ref"] * 1e3,
               Q_gas_Lps=op["Q_gas"] * 1e3, speed_rpm=op["speed_rpm"], dp_Pa=op["dp"],
               P_fan_W=op["P_elec_W"], P_load_W=P_load, eta_total=op["eta_total"],
               stalled=op["stalled"], T_gas_C=st["T_gas_C"],
               T_dew_C=st["moist"]["T_dew_C"], RH=st["moist"]["RH"],
               dp_dome_Pa=st["split"]["dp_rim"], frac_airwash=st["split"]["frac_airwash"],
               noise_1m=(n1["total_dBA"], n1["total_lo"], n1["total_hi"]),
               noise_05m=(n05["total_dBA"], n05["total_lo"], n05["total_hi"]),
               eta_mpps=bd["info"]["filter"]["eta_mpps"],
               eta_carbon=(bd["info"]["carbon"] or {}).get("eta"), dp_parts=bd["dp"])
    fogs, sat = fog_on_mixing(st["T_gas_C"], st["w"], p["ambient"])
    out["exhaust_fog"], out["exhaust_peak_saturation"] = fogs, sat
    if st["thermal"] is not None:
        out["T_glass_in_C"] = st["thermal"]["T_glass_in_C"]
        out["T_module_C"] = st["thermal"]["T_module_C"]
    if cell is not None:
        b = p["battery"]
        out["battery"] = battery_runtime(cell, P_load, p["electronics"]["boost_eff"],
                                         b["usable_frac"], 1.0, b["session_min"])
        out["battery_eol"] = battery_runtime(cell, P_load, p["electronics"]["boost_eff"],
                                             b["usable_frac"], b["eol_frac"], b["session_min"])
    return out


def select_fan(p=None, system=None, fan_ids=None, kinds=("catalog", "target")):
    """Pick a fan from the candidates: the quietest one that reaches the 'normal' mode
    within its speed range and outside its stall region; if none does, the one that
    delivers the highest flow at its maximum speed.  kinds=("catalog",) restricts the
    choice to off-the-shelf parts; kind 'extrapolated' (fan-law extrapolations with no
    confirmed part behind them) is never selected by default.
    Returns (fan_id, reaches_normal)."""
    p = p if p is not None else load_params()
    system = system or System(p)
    q_n = p["modes_Lps"]["normal"] * 1e-3
    ok, fallback = [], []
    for fid in (fan_ids or list(load_fans()["fans"])):
        fan = Fan(fid)
        if fan.kind not in kinds:
            continue
        if fan_ids is None and fan.d.get("power_model") == "wire_to_air":
            # the V2-final spec wheel (custom_bc80_v2) is evaluated by v2_final.py with its own
            # power model; it is not a candidate for the provisional configurations here
            continue
        req = required_speed(fan, system, q_n)
        if req["feasible"] and not req["stalled"]:
            ok.append((system_noise(fan, req, system)["total_dBA"], fid))
        else:
            fallback.append((operating_point(fan, system, fan.max_s * fan.N_rated)["Q_ref"], fid))
    if ok:
        return min(ok)[1], True
    return max(fallback)[1], False


def evaluate_config(p=None, fan_id=None, cell_id=None, thermal="cooking"):
    """All three modes of a configuration.  Returns dict mode -> evaluate_mode().
    fan_id None -> p['fan']['id']; 'auto' -> select_fan()."""
    p = p if p is not None else load_params()
    system = System(p, thermal)
    fan_id = fan_id or p["fan"]["id"]
    if fan_id == "auto":
        fan_id = select_fan(p, system)[0]
    fan = Fan(fan_id)
    cell = load_batteries()["cells"][cell_id or p["battery"]["id"]]
    out = {mode: evaluate_mode(system, fan, q * 1e-3, cell) for mode, q in p["modes_Lps"].items()}
    for r in out.values():
        r["fan"] = fan_id
    return out


def rank_fans(p=None, fan_ids=None, thermal="cooking"):
    """For every fan: speed, power and noise needed for each mode (or the shortfall)."""
    p = p if p is not None else load_params()
    system = System(p, thermal)
    rows = []
    for fid in (fan_ids or list(load_fans()["fans"])):
        fan = Fan(fid)
        row = {"fan": fid}
        for mode, q in p["modes_Lps"].items():
            r = evaluate_mode(system, fan, q * 1e-3)
            row[mode] = dict(reached=r["reached"], Q_Lps=r["Q_Lps"], rpm=r["speed_rpm"],
                             P_W=r["P_fan_W"], dBA_1m=r["noise_1m"][0], stalled=r["stalled"])
        rows.append(row)
    return rows


def cooks_to_loading(p, system=None, dp_multiplier=2.0):
    """Number of cooking sessions until the particulate-media dP has risen by
    dp_multiplier (PLACEHOLDER emission rate and loading constant)."""
    system = system or System(p)
    ck, cart = p["cooking"], p["cartridge"]
    A = system.pleats()["A_media"]
    eta = system.media["eta_mpps"]
    g_per_cook = ck["pm_fine_emission_mg_min"] * 1e-3 * ck["session_min"] * eta
    gm2_target = cart["loading_double_gm2"] * (dp_multiplier - 1.0) ** (1.0 / cart["loading_exponent"])
    return dict(g_per_cook=g_per_cook, gm2_per_cook=g_per_cook / A, cooks=gm2_target * A / g_per_cook,
                mesh_g_per_cook=ck["coarse_grease_mg_min"] * 1e-3 * ck["session_min"])


def carbon_life_cooks(p, system=None, eta_carbon=None):
    """Sessions until the carbon has adsorbed its working capacity:
    m_carbon * capacity_frac / (VOC per cook * single-pass efficiency).
    PLACEHOLDER capacity; ignores humidity swings and desorption between cooks."""
    system = system or System(p)
    ck = p["cooking"]
    m_c = system.carbon_mass()
    if m_c <= 0.0:
        return dict(carbon_g=0.0, cooks=0.0, voc_g_per_cook=0.0)
    if eta_carbon is None:
        eta_carbon = system.breakdown(p["modes_Lps"]["normal"] * 1e-3)["info"]["carbon"]["eta"]
    voc = ck["voc_mg_min"] * 1e-6 * ck["session_min"] * eta_carbon          # kg adsorbed per cook
    return dict(carbon_g=1e3 * m_c, voc_g_per_cook=1e3 * voc,
                cooks=m_c * ck["carbon_capacity_frac"] / voc)


if __name__ == "__main__":
    P0 = load_params()
    res = evaluate_config(P0)
    print("fan:", res["normal"]["fan"])
    for mode, r in res.items():
        print("%-6s target %.1f L/s -> %.2f L/s at %.0f rpm, dp %.0f Pa, %.1f W, %.0f dBA @1 m, "
              "T_gas %.0f C, reached=%s" % (mode, r["Q_target_Lps"], r["Q_Lps"], r["speed_rpm"],
                                            r["dp_Pa"], r["P_fan_W"], r["noise_1m"][0],
                                            r["T_gas_C"], r["reached"]))
