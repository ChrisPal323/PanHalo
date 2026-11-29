#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: the short calculations behind the founder's table (estimates).

  plain_lid(...)  a plain closed glass lid (no fan) with the reviewed 1-D model (analysis/model/panhalo_model.py,
                  fan_off_state: buoyancy-driven leak, dome gas, glass and module temperatures; plain_lid_moisture in
                  v2_final.py: dew point of the dome air for a natural exchange of 0.05 to 0.3 L/s).  On gas the pan
                  wall is at the gas wall temperature and the glass outside sees the flame-gas layer of the exterior
                  study: an effective outside temperature T_eff = (h_c T_ref + h_r 25) / (h_c + h_r) with h_ext = h_c + h_r
                  (area means of the exterior bands, gas_exterior.md section 6).
  food_top(...)   heat into the top of a food at 60 C from the air over it (convection, h about 8 W/m2K at the
                  low air speeds found, estimate) and from the surfaces it sees (irradiation from the CFD's radiation
                  model, emissivity of the food 0.9), plus the condensation that would occur on it while it is colder
                  than the local dew point.
"""
import copy
import os
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(os.path.dirname(os.path.dirname(GAS)), 'model')
for d_ in (GAS, MODEL, os.path.dirname(GAS), os.path.join(os.path.dirname(GAS), 'fix')):
    if d_ not in sys.path:
        sys.path.insert(0, d_)

SIGMA = 5.670374419e-8
H_FOOD = 8.0          # W/m2K, convection to a food top at the low air speeds of the dome (0.2 to 0.6 m/s), estimate
EPS_FOOD = 0.9
T_FOOD = 60.0         # C, top of a steak part-way through the cook (estimate, for comparison only)


def band_means(flame):
    import json
    d = json.load(open(os.path.join(GAS, 'gas_exterior.json')))
    gh = json.load(open(os.path.join(GAS, 'gas_exterior_cases.json')))['glass_outside_h']['gas_%s_Q4' % flame]['bands']
    h = float(np.mean([b['h_Wm2K'] for b in gh]))
    Tref = float(np.mean([b['T_ref_C'] for b in gh]))
    return h, Tref


def plain_lid(T_floor, T_wall, glass_outside=None, evap_gps=0.3):
    """glass_outside: None (25 C room, h_ext 12) or (h_c, T_ref) of the flame-gas layer."""
    import panhalo_model as m
    import v2_final as v
    pp = m.load_params()
    h_r = 10.0
    note = 'glass outside: 25 C room, h 12 W/m2K'
    if glass_outside is not None:
        hc, Tref = glass_outside
        # radiation from the outer glass to the room, linearised at about 150 C (eps 0.9)
        Teff = (hc * Tref + h_r * 25.0) / (hc + h_r)
        pp = copy.deepcopy(pp)
        pp['dome']['h_ext_Wm2K'] = hc + h_r
        pp['ambient']['T_C'] = Teff
        pp['ambient']['RH'] = 0.0
        note = 'glass outside: flame-gas layer h_c %.1f W/m2K, T_ref %.0f C, radiation h_r %.0f W/m2K to 25 C: T_eff %.0f C' % (hc, Tref, h_r, Teff)
    st = m.fan_off_state(pp, T_floor_C=T_floor, T_wall_C=T_wall, evap_gps=evap_gps)
    p2 = v.load_v2()
    dews = {Q: v.plain_lid_moisture(evap_gps, Q, p2)['T_dew_C'] for Q in (0.05, 0.1, 0.19, 0.3)}
    return dict(T_gas_C=float(st['T_gas_C']), T_glass_in_C=float(st['T_glass_in_C']), T_glass_out_C=float(st['T_glass_out_C']),
                T_module_C=float(st['T_module_C']), pan_heat_W=float(st['pan_heat_W']), dew_point_C_by_exchange_Lps=dews,
                dew_point_range_C=(min(dews.values()), max(dews.values())), note=note,
                method='1-D model, panhalo_model.fan_off_state and v2_final.plain_lid_moisture (estimate)')


def w_sat(T_C):
    import finalpost
    pv = float(finalpost.p_sat_w(T_C))
    return 0.621945 * pv / (101325.0 - pv)


def food_top(T_air, w_air, G=None, T_rad=None, T_food=T_FOOD, h=H_FOOD):
    """Heat flux into the top of a food at T_food (W/m2, + = into the food)."""
    if G is None:
        G = SIGMA * (T_rad + 273.15) ** 4
    q_conv = h * (T_air - T_food)
    q_rad = EPS_FOOD * (G - SIGMA * (T_food + 273.15) ** 4)
    # condensation while the food top is colder than the dew point (heat-mass analogy, Le about 1, estimate;
    # capped as a heat flux: in a steam-rich atmosphere it is limited by the food, not the gas side)
    dw = w_air - w_sat(T_food)
    m_c = max(dw, 0.0) * h / 1010.0
    q_lat = m_c * 2.36e6
    return dict(q_conv_Wm2=q_conv, q_rad_Wm2=q_rad, q_dry_Wm2=q_conv + q_rad, condensing=bool(dw > 0),
                q_condensation_Wm2=q_lat, condensate_g_m2_min=m_c * 1e3 * 60.0, T_radiant_C=(G / SIGMA) ** 0.25 - 273.15)


def open_pan_radiation(T_wall_C, R=0.1475, H=0.050, eps_pan=0.8):
    """Irradiation on the food top at the middle of an open pan: the opening (the kitchen, 25 C) and the pan's
    inner wall (view factor from a point at the floor centre to the opening disc R at height H)."""
    F_open = R * R / (R * R + H * H)
    G = F_open * SIGMA * 298.15 ** 4 + (1 - F_open) * (eps_pan * SIGMA * (T_wall_C + 273.15) ** 4 + (1 - eps_pan) * SIGMA * 298.15 ** 4)
    return G, F_open


if __name__ == '__main__':
    print(plain_lid(230, 180))
    for fl, (Tf, Tw) in (('M', (230, 230)), ('H', (250, 250))):
        print(fl, plain_lid(Tf, Tw, band_means(fl)))
    print(open_pan_radiation(180), open_pan_radiation(230))
