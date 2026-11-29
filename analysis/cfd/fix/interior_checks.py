#!/usr/bin/env python3
"""
PanHalo V2 - INTERIOR fix study: one hand calculation per headline number (writes cases/_interior_hand_checks.json).

    python3 interior_checks.py fix_int_noz15 fix_int_base
"""
import json
import math
import os
import sys

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)

import finalpost  # noqa: E402
import phcase  # noqa: E402
import interior_run  # noqa: E402
import interior_geom as ig  # noqa: E402

CASES = os.path.join(FIX, 'cases')


def suth(T):
    return phcase.mu_suth(T + 273.15)


def rho(T, p=101325.0):
    return p / (phcase.R_AIR * (T + 273.15))


def checks(name):
    case = os.path.join(CASES, name)
    p = interior_run.load_params(case)
    m = json.load(open(os.path.join(case, 'metrics.json')))
    d = ig.derived(p)
    out = {}
    ra = phcase.rho_amb(p)
    Qm = m['Q_makeup_Ls'] * 1e-3
    md = phcase.mdot_out(p)
    # 1 nozzle exit speed
    A_ex = 2 * math.pi * p['lip_r'] * 1e-3 * p['noz_gap'] * 1e-3
    out['nozzle_exit_bulk_ms'] = dict(cfd=m['u_slot_exit_bulk_ms'], hand=Qm / A_ex, method='Q_makeup / (2 pi r_lip gap)')
    # 2 dome under-pressure: entry K + annulus friction + turn into the slot + slot friction + nozzle exit dynamic head
    A_ann = math.pi * (p['ann_ro'] ** 2 - p['ann_ri'] ** 2) * 1e-6
    q_ann = 0.5 * ra * (Qm / A_ann) ** 2
    A_si = 2 * math.pi * 42e-3 * 6.5e-3
    q_si = 0.5 * ra * (Qm / A_si) ** 2
    q_ex = 0.5 * ra * (Qm / A_ex) ** 2
    lo = p['entry_K'] * q_ann + 0.3 + 0.5 * q_si + 0.3 + 1.05 * q_ex
    hi = p['entry_K'] * q_ann + 0.8 + 0.9 * q_si + 0.7 + 1.25 * q_ex
    out['dome_pressure_Pa'] = dict(cfd=m['p_dome_volavg_Pa'], hand=[-hi, -lo],
                                   method='entry K %.2f x q_annulus (%.1f Pa) + annulus friction 0.3-0.8 + turn into the slot K 0.5-0.9 x q (%.1f Pa) '
                                          '+ slot friction 0.3-0.7 + nozzle exit 1.05-1.25 x q_exit (%.1f Pa; kinetic-energy factor of the exit profile)'
                                   % (p['entry_K'], q_ann, q_si, q_ex))
    # 3 pack, band, honeycomb with the gas temperature at the pack inlet
    Tg = m['T_cart_inlet_massavg_C']
    mu, rg = suth(Tg), rho(Tg)
    Qg = md / rg
    U = Qg / (math.pi * (p['pack_r'] * 1e-3) ** 2)
    out['pack_dp_Pa'] = dict(cfd=m['dp_pack_Pa'], hand=mu * p['pack_dax'] * U * (p['pack_top_z'] - p['pack_bot_z']) * 1e-3,
                             method='Darcy mu d U L, uniform face velocity %.3f m/s at %.1f C (46 Pa at 5.3 cm/s, 23 C on 0.108 m2, x 1.082)' % (U, Tg))
    Ub = Qg / (d['cone_area_cm2'] * 1e-4)
    tl = d['layer_t'] * 1e-3
    out['band_dp_Pa'] = dict(cfd=m['dp_band_Pa'], hand=(mu * p['band_d'] * Ub + 0.5 * rg * p['band_f'] * Ub * Ub) * tl,
                             method='perforated plate K %.2f + 2 x 40-mesh on the gross cone area %.1f cm2, approach %.2f m/s' % (p['band_K_perforated'], d['cone_area_cm2'], Ub))
    Uh = Qg / (math.pi * (p['chim_ri'] * 1e-3) ** 2)
    Lm = (p['hc_top'] - d['hc_bot']) * 1e-3
    out['honeycomb_dp_Pa'] = dict(cfd=m['dp_honeycomb_Pa'], hand=(mu * p['hc_d'] * Uh + 0.5 * rg * p['hc_f'] * Uh * Uh) * Lm,
                                  method='laminar channels fRe 28.45 + K 1.0 (v3_spec_sizing.py), face %.2f m/s' % Uh)
    # 4 exhaust temperature by energy balance
    out['exhaust_T_C'] = dict(cfd=m['T_exhaust_massavg_C'], hand=p['T_amb'] + m['Q_air_heat_in_lid_W'] / (md * phcase.CP_AIR),
                              method='25 C + (wall convection - conduction out of the openings) / (mdot cp)')
    # 5 dome dew point from the flushing flow
    w = float(finalpost.mixing_ratio(p, m['s_dome_volavg']))
    x = w / (w + finalpost.EPS_W)
    out['dome_dewpoint_C'] = dict(cfd=m['dewpoint_dome_mean_C'], hand=float(finalpost.dew_point_w(x * p['p_amb'])),
                                  method='mixing ratio 0.0099 + s_dome %.2f x 0.3 g/s / %.2f g/s (dome flushed by Q / s_dome)' % (m['s_dome_volavg'], md * 1e3))
    # 6 exhaust dew point and condensation in the exhaust
    we = float(finalpost.mixing_ratio(p, 1.0))
    xe = we / (we + finalpost.EPS_W)
    out['exhaust_dewpoint_C'] = dict(cfd=m['dewpoint_exhaust_C'], hand=float(finalpost.dew_point_w(xe * p['p_amb'])), method='mixing ratio 0.0099 + 0.3 / mdot')
    # 7 jet momentum vs the pull of the sink: line-sink speed 20 mm from the cone
    q_line = md / ra / (2 * math.pi * 0.062)
    out['sink_speed_20mm_ms'] = dict(hand=q_line / (math.pi * 0.020), method='half-plane line sink of 4 L/s spread round r 62 mm: q / (pi d) at d 20 mm',
                                     compare='nozzle jet %.1f m/s' % (Qm / A_ex))
    # 8 densimetric Froude number of the jet at the exit (cold jet under warm dome air)
    Td = m['T_dome_volavg_C']
    gp = 9.81 * (rho(25.0) - rho(Td)) / rho(Td)
    out['jet_Froude_exit'] = dict(hand=(Qm / A_ex) / math.sqrt(gp * p['noz_gap'] * 1e-3),
                                  method="U / sqrt(g' h) with g' from the 25 C jet in %.0f C dome air" % Td)
    return out


if __name__ == '__main__':
    names = sys.argv[1:] or ['fix_int_base']
    interior_run.install()
    res = {n: checks(n) for n in names}
    with open(os.path.join(CASES, '_interior_hand_checks.json'), 'w') as fh:
        json.dump(res, fh, indent=1, default=float)
    for n, r in res.items():
        print('==', n)
        for k, v in r.items():
            print('  %-24s cfd %-22s hand %s' % (k, v.get('cfd'), v.get('hand')))
