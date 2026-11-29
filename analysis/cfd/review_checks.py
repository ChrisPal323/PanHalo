#!/usr/bin/env python3
"""
PanHalo V2 - reviewer's independent hand calculations against the CFD metrics.

    python3 review_checks.py            # prints the table, writes cases/_review_checks.json

1. Orifice / slot equations for the dome under-pressure from the computed opening flows.
2. Energy balance: exhaust temperature from the computed wall heat input, T = T_amb + Q / (m cp).
3. Bulk velocities: air-wash slot exit, annulus, rim gap, cartridge face = Q / area.
4. Grey parallel-plate radiation from the pan floor to the glass (upper bound for the glass load).
All inputs are the case parameters and the CFD flow split; nothing is fitted to the CFD pressures.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import phcase  # noqa: E402
import phgeom  # noqa: E402

SIGMA = 5.670374419e-8


def mu(Tc):
    return phcase.mu_suth(Tc + 273.15)


def check(name):
    d = os.path.join(HERE, 'cases', name)
    m = json.load(open(os.path.join(d, 'metrics.json')))
    p = phgeom.params(**json.load(open(os.path.join(d, 'params.json'))))
    ra = phcase.rho_amb(p)
    out = dict(case=name)
    # ---------------- 3. bulk velocities
    Qaw, Qrim = m['Q_aw_Ls'] * 1e-3, m['Q_rim_Ls'] * 1e-3
    Ro = (p['R_rim'] + p['rim_land']) * 1e-3
    A_rim = 2 * math.pi * Ro * p['lift'] * 1e-3
    out['u_rim_hand'] = Qrim / A_rim
    out['u_rim_cfd'] = m['u_rim_mean']
    if p['scheme'].upper() == 'T':
        A_ann = math.pi * ((p['R_hole'] * 1e-3) ** 2 - (p['R_basket_o'] * 1e-3) ** 2)
        A_slot_in = 2 * math.pi * p['R_hole'] * 1e-3 * p['slot_h'] * 1e-3      # narrowest section
        A_slot_out = 2 * math.pi * p['R_flange'] * 1e-3 * p['slot_h'] * 1e-3
        out['u_annulus_hand'] = Qaw / A_ann
        out['u_annulus_cfd'] = m['u_aw_mean']
        out['u_slot_exit_hand'] = Qaw / A_slot_out
        out['u_slot_entry_hand'] = Qaw / A_slot_in
        # ---------------- 1a. air-wash path as one sharp orifice at the slot entry, Cd 0.6-0.7
        dyn = 0.5 * ra * (Qaw / A_slot_in) ** 2
        out['dp_aw_orifice_Cd0p6_Pa'] = dyn / 0.6 ** 2
        out['dp_aw_orifice_Cd0p7_Pa'] = dyn / 0.7 ** 2
        out['Cd_aw_effective'] = Qaw / (A_slot_in * math.sqrt(2 * max(-m['p_dome_volavg_Pa'], 1e-9) / ra))
    # ---------------- 1b. rim leak as a short laminar slot: entry (K=0.5) + Poiseuille + exit KE,
    # cold (25 C) and with gas properties at 100 C (the gap air is heated by the rim land)
    for lab, Tg in (('cold', p['T_amb']), ('warm100C', 100.0)):
        rho = p['p_amb'] / (phcase.R_AIR * (Tg + 273.15))
        u = Qrim * ra / rho / A_rim
        h = p['lift'] * 1e-3
        dp = 1.5 * 0.5 * rho * u ** 2 + 12 * mu(Tg) * p['rim_land'] * 1e-3 * u / h ** 2
        out['dp_rim_slot_%s_Pa' % lab] = dp
    out['dp_rim_cfd_Pa'] = -m['p_rim_inside_Pa']
    out['dp_dome_cfd_Pa'] = -m['p_dome_volavg_Pa']
    # ---------------- 2. energy
    md = m['mdot_out_gs'] * 1e-3
    out['T_face_from_wall_heat_hand_C'] = p['T_amb'] + (m['Q_conv_total_W'] - m.get('Q_cond_out_openings_W', 0.0)) / (md * phcase.CP_AIR)
    out['T_face_cfd_C'] = m['T_cart_massavg_C']
    out['energy_imbalance_pct'] = m.get('energy_imbalance_pct')
    # ---------------- 3b. cartridge face velocity at the computed gas density
    rho_f = p['p_amb'] / (phcase.R_AIR * (m['T_cart_massavg_C'] + 273.15))
    out['u_cart_face_hand'] = md / rho_f / (math.pi * (p['R_cart'] * 1e-3) ** 2)
    out['u_cart_face_cfd'] = m['u_cart_face_mean']
    # ---------------- 4. pan floor -> glass, grey parallel plates (upper bound for the floor share)
    Tf, Tgl = p['T_floor'] + 273.15, m['T_glass_areaavg_C'] + 273.15
    q = SIGMA * (Tf ** 4 - Tgl ** 4) / (1 / p['eps_pan'] + 1 / p['eps_glass'] - 1)
    out['Q_rad_floor_to_glass_plates_W'] = q * math.pi * (p['R_floor'] * 1e-3) ** 2
    out['Q_rad_glass_abs_cfd_W'] = m['Q_rad_abs_glass_W']
    out['Q_rad_pan_net_cfd_W'] = m['Q_rad_emit_pan_W']
    return out


def main():
    names = [n for n in ('T_Q3', 'T_Q5', 'T_Q7p5', 'R_Q5', 'T_Q5_gap0p25', 'T_Q5_gap2', 'T_Q5_slot3', 'T_Q5_slot6')
             if os.path.exists(os.path.join(HERE, 'cases', n, 'metrics.json'))]
    res = [check(n) for n in names]
    keys = [k for k in res[0] if k != 'case']
    for r in res[1:]:
        keys += [k for k in r if k not in keys and k != 'case']
    w = max(len(k) for k in keys)
    print(' ' * w + ''.join('%14s' % r['case'] for r in res))
    for k in keys:
        print(k.ljust(w) + ''.join('%14s' % ('%.3g' % r[k] if isinstance(r.get(k), float) else '-') for r in res))
    with open(os.path.join(HERE, 'cases', '_review_checks.json'), 'w') as fh:
        json.dump(res, fh, indent=1)


if __name__ == '__main__':
    main()
