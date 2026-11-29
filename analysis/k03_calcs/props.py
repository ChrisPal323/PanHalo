"""Common property functions for the K03 calculations (SI units)."""
import math

P_ATM = 101325.0
R_U = 8.314462
M_AIR = 0.028965
M_H2O = 0.018015
G = 9.80665


def rho_air(T_C, p=P_ATM):
    return p * M_AIR / (R_U * (T_C + 273.15))


def mu_air(T_C):
    T = T_C + 273.15
    return 1.716e-5 * (T / 273.15) ** 1.5 * (273.15 + 110.4) / (T + 110.4)


def nu_air(T_C):
    return mu_air(T_C) / rho_air(T_C)


def k_air(T_C):
    T = T_C + 273.15
    # Sutherland-type fit for thermal conductivity of air
    return 0.0241 * (T / 273.15) ** 1.5 * (273.15 + 194.0) / (T + 194.0)


CP_AIR = 1006.0
CP_VAP = 1900.0
H_FG = 2.257e6


def psat(T_C):
    """Saturation pressure of water, Pa (Magnus/Alduchov-Eskridge, good 0-100 C)."""
    return 610.94 * math.exp(17.625 * T_C / (T_C + 243.04))


def dewpoint_from_pv(pv):
    x = math.log(pv / 610.94)
    return 243.04 * x / (17.625 - x)


def w_from_pv(pv, p=P_ATM):
    return 0.62198 * pv / (p - pv)


def pv_from_w(w, p=P_ATM):
    return w * p / (0.62198 + w)


def rho_mix(T_C, x_v, p=P_ATM):
    """Density of air/steam mixture, x_v = mole fraction of vapour."""
    M = x_v * M_H2O + (1 - x_v) * M_AIR
    return p * M / (R_U * (T_C + 273.15))
