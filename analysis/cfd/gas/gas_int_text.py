#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: text of gas_interior.md and the content of gas_interior.json.
Called by gas_int_report.py; every number is taken from the assembled data (no number is typed in by hand except the
stated assumptions, which are named as such).
"""
import json
import os
import time

import numpy as np

import gas_int_founder as FD
import gas_int_report as R
import gas_int_tables as TB
from gas_int_tables import f0, f1, f2, f3, md_table

GAS = R.GAS
SIGMA = 5.670374419e-8


def g(d, *keys, default=None):
    for k in keys:
        if d is None:
            return default
        d = d.get(k) if isinstance(d, dict) else None
    return default if d is None else d


def food_flux(r, T_food=FD.T_FOOD):
    fo = r.get('food_top') or r['food']           # the air at the top of a 2 cm steak (5 to 25 mm above the floor)
    G = g(r, 'radiation_on_food', 'G_floor_centre_Wm2')
    return FD.food_top(fo['T_mean_C'], fo['w_mean'], G=G, T_food=T_food)


def fan_points(sel, ind):
    import gas_int_fan as FN
    pts = {}
    for op, s in sel.items():
        r = s['rec']
        pts[op] = (r['T_makeup_C'], r['T_exhaust_C'], r['Q_Ls'])
    for k, r in ind.items():
        pts['ind_' + k] = (r['T_makeup_C'], r['T_exhaust_C'], r['Q_Ls'])
    return FN.table(pts), FN.induction_rpm()


def write(D):
    sel, ind = R.selection(D)
    I, X = D['interior'], D['exterior']
    crow, checks = R.coupling_rows(D, sel)
    fan, rpm = fan_points(sel, ind)
    ec = json.load(open(os.path.join(GAS, 'gas_exterior_cases.json')))['cases']
    out = {}
    L = []
    A = L.append
    today = time.strftime('%Y-%m-%d')

    def S(op):
        return sel.get(op, {}).get('rec')

    # ---------------------------------------------------------------- founder's table data
    plain_ind = FD.plain_lid(230.0, 180.0)
    plain_M = FD.plain_lid(230.0, 230.0, FD.band_means('M'))
    plain_H = FD.plain_lid(250.0, 250.0, FD.band_means('H'))
    op_ind = X.get('gas_op_ind', {}).get('metrics') if X.get('gas_op_ind') else None
    op_M = X.get('gas_op_M', {}).get('metrics') if X.get('gas_op_M') else None
    op_H = X.get('gas_op_H', {}).get('metrics') if X.get('gas_op_H') else None
    FT = []          # rows: dict(situation, food_T, tall_T, dew, RH, glass, q_dry, q_cond, removes, steams, source)

    def open_row(name, m, Twall, src):
        if not m:
            return None
        fo, ta = m['zones']['food_layer_0_20mm_r115'], m['zones']['tall_food_40_70mm_r115']
        G, Fo = FD.open_pan_radiation(Twall)
        ff = FD.food_top(fo['T_mean_C'], fo['w_mean'], G=G)
        return dict(situation=name, food_T=fo['T_mean_C'], tall_T=ta['T_mean_C'], dew=fo['dewpoint_mean_C'], RH=fo['RH_at_mean_state_pct'],
                    wet_bulb=fo['wet_bulb_C'], flamegas=fo['flamegas_mean'], glass='no lid', q_dry=ff['q_dry_Wm2'], q_rad=ff['q_rad_Wm2'],
                    q_conv=ff['q_conv_Wm2'], q_cond=ff['q_condensation_Wm2'], T_rad=ff['T_radiant_C'], heat_removed='all of it, to the kitchen',
                    source=src)

    def plain_row(name, pl, src):
        dlo, dhi = pl['dew_point_range_C']
        Td = 0.5 * (dlo + dhi)
        w = FD.w_sat(Td)
        ff = FD.food_top(pl['T_gas_C'], w, T_rad=pl['T_module_C'] * 0.5 + pl['T_glass_in_C'] * 0.5)
        import gas_int as GI
        import finalpost
        x_v = w / (w + 0.621945)
        RHp = 100.0 * float(x_v * 101325.0 / finalpost.p_sat_w(pl['T_gas_C']))
        return dict(situation=name, food_T=pl['T_gas_C'], tall_T=pl['T_gas_C'], dew=Td, dew_range=(dlo, dhi), RH=RHp,
                    wet_bulb=float(GI.wet_bulb(pl['T_gas_C'], w)),
                    glass='steam condenses on it and drips back', q_dry=ff['q_dry_Wm2'], q_rad=ff['q_rad_Wm2'], q_conv=ff['q_conv_Wm2'],
                    q_cond=ff['q_condensation_Wm2'], T_rad=ff['T_radiant_C'], heat_removed='none by air (only through the glass)', source=src)

    def lid_row(name, r, src):
        if r is None:
            return None
        ff = food_flux(r)
        washed = r['fume_glass'] <= 0.1 and r['jet_to_r_mm'] >= 115.0
        glass = ('clear (%.0f K above the dew point)' % r['cond_margin_glass_K']) if r['cond_margin_glass_K'] >= 5 else 'fogs'
        return dict(situation=name, case=r['name'], food_T=r['food']['T_mean_C'], tall_T=r['tall']['T_mean_C'], dew=r['food']['dewpoint_mean_C'],
                    dew_dome=r['dew_dome_C'], RH=r['food']['RH_at_mean_state_pct'], wet_bulb=r['food']['wet_bulb_C'], glass=glass, washed=washed,
                    q_dry=ff['q_dry_Wm2'], q_rad=ff['q_rad_Wm2'], q_conv=ff['q_conv_Wm2'], q_cond=ff['q_condensation_Wm2'], T_rad=ff['T_radiant_C'],
                    T_dome=r['T_dome_volavg_C'], dew_food_top=(r.get('food_top') or {}).get('dewpoint_mean_C'), T_air_in=r['T_makeup_C'], T_exh=r['T_exhaust_C'],
                    heat_removed='%.0f W picked up inside' % r['heat']['air_pickup_in_lid_W'],
                    pickup_W=r['heat']['air_pickup_in_lid_W'], pan_W=r['heat']['pan_total_W'], glass_in_W=r['heat']['glass_in_from_outside_W'],
                    source=src)

    FT.append(open_row('Open pan, induction', op_ind, 180.0, 'CFD (open-pan case `gas_op_ind`, this study) + radiation estimate'))
    FT.append(open_row('Open pan, gas medium flame', op_M, 230.0, 'CFD (`gas_op_M`) + radiation estimate'))
    FT.append(open_row('Open pan, gas high flame', op_H, 250.0, 'CFD (`gas_op_H`) + radiation estimate'))
    FT.append(plain_row('Plain glass lid, induction', plain_ind, '1-D model (fan off), V2_design_spec.md 6.3 dew point 86-97 C'))
    FT.append(plain_row('Plain glass lid, gas medium flame', plain_M, '1-D model (fan off) with the gas pan and glass-outside condition'))
    FT.append(plain_row('Plain glass lid, gas high flame', plain_H, '1-D model (fan off) with the gas pan and glass-outside condition'))
    FT.append(lid_row('PanHalo, induction, Medium', ind.get('Q4'), 'fix study coupled CFD `fix_cpl_Q4`'))
    FT.append(lid_row('PanHalo, gas medium flame, Medium, V2', S('M_Q4'), 'this study, coupled CFD'))
    FT.append(lid_row('PanHalo, gas medium flame, Medium, visor', S('Mv_Q4'), 'this study, coupled CFD'))
    FT.append(lid_row('PanHalo, gas medium flame, High, visor', S('Mv_Q6'), 'this study, coupled CFD'))
    FT.append(lid_row('PanHalo, gas high flame, Medium, V2', S('H_Q4'), 'this study, coupled CFD'))
    FT.append(lid_row('PanHalo, gas high flame, High, visor', S('Hv_Q6'), 'this study, coupled CFD'))
    FT = [x for x in FT if x]
    out['founder_table'] = FT
    out['plain_lid'] = dict(induction=plain_ind, gas_medium=plain_M, gas_high=plain_H)

    # ---------------------------------------------------------------- write
    import gas_int_words as W
    L += W.header(today)
    L += W.plain_words(sel, ind, FT, fan, rpm, X, ec, checks, D)
    L += W.founder_section(FT)
    L += W.section_method(sel, ind, D, ec, X)
    L += W.section_results(sel, ind)
    L += W.section_fan(sel, ind, fan, rpm)
    L += W.section_better(sel, ind, D, fan)
    rc, sr = W.section_rule_costs(sel, ind, fan)
    L += rc
    out['speed_rule'] = sr
    out['issues'] = W.issues(sel, ind, FT, fan, D, sr)
    out['limits'] = W.limits_list()
    L += W.section_checks(sel, D, crow, checks, ind)
    L += W.section_limits()
    L += ['## 7. Issues for the lead', ''] + ['%d. %s' % (i + 1, x) for i, x in enumerate(out['issues'])] + ['']
    L += W.section_files()
    open(os.path.join(GAS, 'gas_interior.md'), 'w').write('\n'.join(L) + '\n')
    k, n = W.plan_status()
    out['status'] = 'complete' if k >= n else 'INTERIM: %d of %d planned jobs finished at %s UTC; numbers will change' % (k, n, time.strftime('%H:%M'))
    js = W.json_out(sel, ind, FT, fan, rpm, D, checks, out)
    json.dump(js, open(os.path.join(GAS, 'gas_interior.json'), 'w'), indent=1, default=float)
    print('wrote gas_interior.md (%d lines) and gas_interior.json' % len(L))
