#!/usr/bin/env python3
"""
PanHalo V2 gas study, exterior: the gas burner as a boundary condition (12 in pan, flames kept under the base).

What the exterior model needs from the burner: the mass flow, temperature and composition (water, CO2) of the gas
that leaves the gap under the pan at the pan's bottom edge, the room air the burner draws in, and the pan wall
temperature.  Everything is built from an energy balance on the fuel:

    Q_fuel = Q_pan,base + Q_loss + Q_flue,edge                      (1)
    Q_flue,edge = m_flue * integral(cp_products dT, 25 C .. T_edge)   (2)
    m_flue = m_fuel * (1 + AFR_st * lambda)                            (3)

  * Q_fuel: heat input on the net (lower) calorific value; natural gas taken as methane (G20), LHV 50.0 MJ/kg.
  * Q_pan,base: heat into the pan base under the flames.  The pan wall then picks up a little more from the flue gas
    as it climbs the wall (computed by the CFD); the total thermal efficiency is eta = (Q_pan,base + Q_wall,CFD)/Q_fuel.
  * Q_loss: heat that does not leave with the gas at the pan edge: radiation from the flames and burner parts down
    and sideways, conduction into the hob (estimate 5 % of Q_fuel).
  * lambda: total air ratio of the gas at the pan edge (primary + secondary air drawn in under the pan).

Published anchors (web searches, 27 Nov 2026; result text only, pages could not be opened; see gas_exterior.md):
  * conventional atmospheric range-top burners: thermal efficiency "about 45 %", "low to mid 40s" (US patents);
    a measured hob test: about 42 % heating water in a thin pan, burner parts absorbing over 10 % in that transient test;
  * new EU gas hobs sold in 2020: average burner efficiency 62.4 % (EN 30-2-1 water test, pan matched to the burner);
  * most of the heat lost by a gas stove leaves with the flue gas; its mixing with secondary air lowers its temperature.
None of the searches returned a measured flue-gas temperature or excess-air ratio at a pan edge: those are estimates.

The CFD uses one gas (air properties, cp 1010 J/kgK).  The model inlet temperature is set so that the enthalpy
flux it carries equals Q_flue,edge (T_model = 25 + Q/(m * 1010)); the physical temperature from the real cp of the
products is reported beside it.

    python3 gas_burner_bc.py            # writes burner_bc.json and prints the table
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

LHV_CH4 = 50.0e6           # J/kg, net calorific value of methane (G20)
M = dict(CH4=16.043, O2=31.999, N2=28.014, CO2=44.010, H2O=18.015, AIR=28.96)
AIR_MOL_PER_CH4 = 2.0 / 0.21          # 9.52 mol of dry air per mol CH4 at stoichiometry
AFR_ST = AIR_MOL_PER_CH4 * M['AIR'] / M['CH4']     # 17.2 kg/kg
CP_MODEL = 1010.0
T_ROOM = 25.0
RH_ROOM = 0.50
P_AMB = 101325.0

# cp (J/mol K) of the product species at 300 / 600 / 900 K (JANAF tables, rounded); linear in between
CP_TAB = dict(N2=(29.12, 30.11, 31.43), O2=(29.39, 32.09, 34.09), CO2=(37.22, 47.32, 53.35), H2O=(33.60, 36.33, 39.94))


def p_sat(Tc):
    """IAPWS-IF97 saturation pressure (Pa), region 4."""
    n = [0.11670521452767e4, -0.72421316703206e6, -0.17073846940092e2, 0.12020824702470e5, -0.32325550322333e7,
         0.14915108613530e2, -0.48232657361591e4, 0.40511340542057e6, -0.23855557567849, 0.65017534844798e3]
    T = Tc + 273.15
    th = T + n[8] / (T - n[9])
    A = th * th + n[0] * th + n[1]
    B = n[2] * th * th + n[3] * th + n[4]
    C = n[5] * th * th + n[6] * th + n[7]
    return (2 * C / (-B + math.sqrt(B * B - 4 * A * C))) ** 4 * 1e6


def t_sat(p):
    """IAPWS-IF97 saturation temperature (C) at pressure p (Pa)."""
    n = [0.11670521452767e4, -0.72421316703206e6, -0.17073846940092e2, 0.12020824702470e5, -0.32325550322333e7,
         0.14915108613530e2, -0.48232657361591e4, 0.40511340542057e6, -0.23855557567849, 0.65017534844798e3]
    b = (p / 1e6) ** 0.25
    E = b * b + n[2] * b + n[5]
    F = n[0] * b * b + n[3] * b + n[6]
    G = n[1] * b * b + n[4] * b + n[7]
    D = 2 * G / (-F - math.sqrt(F * F - 4 * E * G))
    return (n[9] + D - math.sqrt((n[9] + D) ** 2 - 4 * (n[8] + n[9] * D))) / 2 - 273.15


def room_water():
    pv = RH_ROOM * p_sat(T_ROOM)
    w = 0.622 * pv / (P_AMB - pv)          # kg water / kg dry air
    return w, w / (1 + w)                   # mixing ratio, mass fraction


def dew_point_from_Y(Y_w, M_dry=M['AIR']):
    """Dew point (C) of a gas with water mass fraction Y_w (dry part of molar mass M_dry)."""
    if Y_w <= 0:
        return float('nan')
    x = (Y_w / M['H2O']) / (Y_w / M['H2O'] + (1 - Y_w) / M_dry)
    return t_sat(x * P_AMB)


def _cp(sp, T):
    a, b, c = CP_TAB[sp]
    if T <= 600:
        return a + (b - a) * (T - 300) / 300
    return b + (c - b) * (T - 600) / 300


def h_mol(sp, Tc):
    """Sensible enthalpy (J/mol) from 25 C to Tc."""
    T0, T1 = T_ROOM + 273.15, Tc + 273.15
    n = 200
    s = 0.0
    for i in range(n):
        Ta = T0 + (T1 - T0) * (i + 0.5) / n
        s += _cp(sp, Ta)
    return s * (T1 - T0) / n


def products(lam):
    """Moles and mass of the products per mol CH4 with total air ratio lam, humid room air."""
    w, Yw = room_water()
    n_air = AIR_MOL_PER_CH4 * lam
    n_h = n_air * w * M['AIR'] / M['H2O']
    mol = dict(CO2=1.0, H2O=2.0 + n_h, N2=0.79 * n_air, O2=0.21 * n_air - 2.0)
    mass = {k: v * M[k] for k, v in mol.items()}
    return mol, mass


def burner_case(Q_kW, eta_base, lam, f_loss=0.05, label=''):
    Q = Q_kW * 1e3
    m_fuel = Q / LHV_CH4
    mol, mass = products(lam)
    m_tot_per_mol = sum(mass.values())                     # g per mol CH4
    m_flue = m_fuel * m_tot_per_mol / M['CH4']             # kg/s
    m_air = m_flue - m_fuel                                # humid air drawn in by the burner
    Q_flue = Q * (1 - eta_base - f_loss)
    # physical edge temperature from the product enthalpy
    n_fuel = m_fuel / (M['CH4'] * 1e-3)                    # mol/s CH4
    lo, hi = T_ROOM, 2000.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        H = n_fuel * sum(mol[k] * h_mol(k, mid) for k in mol)
        if H > Q_flue:
            hi = mid
        else:
            lo = mid
    T_phys = 0.5 * (lo + hi)
    cp_mean = Q_flue / (m_flue * (T_phys - T_ROOM))
    T_model = T_ROOM + Q_flue / (m_flue * CP_MODEL)
    Y = {k: v / m_tot_per_mol for k, v in mass.items()}
    ntot = sum(mol.values())
    X = {k: v / ntot for k, v in mol.items()}
    w_room, Yw_room = room_water()
    M_dry = (m_tot_per_mol - mass['H2O']) / (ntot - mol['H2O'])
    # adiabatic flame temperature at this lambda (all heat in the gas), as a plausibility check
    lo, hi = T_ROOM, 3000.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        H = n_fuel * sum(mol[k] * h_mol(k, mid) for k in mol)
        if H > Q:
            hi = mid
        else:
            lo = mid
    T_ad = 0.5 * (lo + hi)
    return dict(label=label, Q_fuel_kW=Q_kW, m_fuel_gs=m_fuel * 1e3, lambda_edge=lam, eta_base=eta_base, f_loss=f_loss,
                Q_pan_base_W=Q * eta_base, Q_loss_W=Q * f_loss, Q_flue_edge_W=Q_flue,
                m_flue_gs=m_flue * 1e3, m_air_burner_gs=m_air * 1e3,
                T_edge_phys_C=T_phys, cp_products_mean=cp_mean, T_edge_model_C=T_model,
                T_adiabatic_at_lambda_C=T_ad,
                Y_H2O=Y['H2O'], Y_CO2=Y['CO2'], Y_O2=Y['O2'], X_H2O=X['H2O'], X_CO2=X['CO2'], X_O2=X['O2'],
                X_CO2_dry=mol['CO2'] / (ntot - mol['H2O']), dY_H2O_over_room=Y['H2O'] - Yw_room,
                dew_point_edge_C=dew_point_from_Y(Y['H2O'], M_dry), M_dry_products=M_dry,
                Y_w_room=Yw_room, w_room=w_room,
                energy_check_W=Q * eta_base + Q * f_loss + Q_flue - Q)


# operating points (estimates; see the docstring and gas_exterior.md section 1)
CASES = {
    # medium flame: 1.8 kW, base efficiency 40 % (+ about 5 % picked up by the wall in the CFD = about 45 % total),
    # 5 % radiation/burner loss, lambda 3 at the edge
    'M': dict(Q_kW=1.8, eta_base=0.40, lam=3.0, f_loss=0.05, label='medium flame 1.8 kW', T_wall=230.0),
    # high flame: 3.5 kW, base efficiency 34 % (about 38-40 % total), flames still under the base, lambda 2.5
    'H': dict(Q_kW=3.5, eta_base=0.34, lam=2.5, f_loss=0.05, label='high flame 3.5 kW', T_wall=250.0),
    # sensitivity on the medium flame: 20 % more heat in the gas at the edge (base efficiency 30 % instead of 40 %),
    # i.e. the low end of the efficiency range; same lambda
    'Ms': dict(Q_kW=1.8, eta_base=0.30, lam=3.0, f_loss=0.05, label='medium flame, low-efficiency sensitivity', T_wall=230.0),
}


def all_cases():
    out = {}
    for k, c in CASES.items():
        d = burner_case(c['Q_kW'], c['eta_base'], c['lam'], c['f_loss'], c['label'])
        d['T_wall_C'] = c['T_wall']
        out[k] = d
    # uncertainty band of the edge temperature for the medium flame: eta_base 0.30-0.50, lambda 2-4
    band = []
    for eb in (0.30, 0.40, 0.50):
        for lam in (2.0, 3.0, 4.0):
            d = burner_case(1.8, eb, lam)
            band.append(dict(eta_base=eb, lam=lam, T_edge_phys_C=d['T_edge_phys_C'], m_flue_gs=d['m_flue_gs'],
                             Q_flue_edge_W=d['Q_flue_edge_W']))
    out['_band_medium'] = band
    bandH = []
    for eb in (0.25, 0.34, 0.45):
        for lam in (1.8, 2.5, 3.5):
            d = burner_case(3.5, eb, lam)
            bandH.append(dict(eta_base=eb, lam=lam, T_edge_phys_C=d['T_edge_phys_C'], m_flue_gs=d['m_flue_gs'],
                              Q_flue_edge_W=d['Q_flue_edge_W']))
    out['_band_high'] = bandH
    return out


if __name__ == '__main__':
    out = all_cases()
    json.dump(out, open(os.path.join(HERE, 'burner_bc.json'), 'w'), indent=1, sort_keys=True)
    for k, d in out.items():
        if k.startswith('_'):
            continue
        print('%-3s %-40s m_fuel %.4f g/s  m_flue %.3f g/s  air %.3f g/s  Q_flue %.0f W  T_edge %.0f C (model %.0f C)  '
              'cp %.0f  Y_H2O %.4f  X_CO2 %.4f (dry %.4f)  dew %.1f C  T_ad %.0f C  check %.2e'
              % (k, d['label'], d['m_fuel_gs'], d['m_flue_gs'], d['m_air_burner_gs'], d['Q_flue_edge_W'], d['T_edge_phys_C'],
                 d['T_edge_model_C'], d['cp_products_mean'], d['Y_H2O'], d['X_CO2'], d['X_CO2_dry'], d['dew_point_edge_C'],
                 d['T_adiabatic_at_lambda_C'], d['energy_check_W']))
    print('band medium:', [(b['eta_base'], b['lam'], round(b['T_edge_phys_C'])) for b in out['_band_medium']])
    print('band high:', [(b['eta_base'], b['lam'], round(b['T_edge_phys_C'])) for b in out['_band_high']])
    print('room water: w %.5f Y %.5f; dew point %.1f C' % (room_water()[0], room_water()[1], dew_point_from_Y(room_water()[1])))
