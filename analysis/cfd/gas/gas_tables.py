#!/usr/bin/env python3
"""Collect the finished gas exterior cases into gas_exterior_cases.json (one record per case, the numbers the report
uses), and derive the outside-of-glass heat-transfer coefficient from the case pairs that differ only in the
interior response U_in.

    python3 gas_tables.py
"""
import json
import os
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GAS)
import gas_ext as GE   # noqa: E402


def rec(name):
    f = os.path.join(GE.CASES, name, 'metrics.json')
    if not os.path.exists(f):
        return None
    m = json.load(open(f))
    e = GE.case_params(name)
    ex = m['exposure']
    r = dict(name=name, label=m['label'], hob=e['hob'], flame=e['flame'] if e['hob'] == 'gas' else None, fan=e['fan'],
             Q_out_Ls=e['Q_out'], Q_makeup_Ls=e['Q_makeup'], rim_R=e['rim_R'], lip_drop=e['lip_drop'], intake=e['intake'],
             draught=e['draught'], U_in=e['U_in'], T_wall_C=e['T_wall'],
             T_exh_est_C=m['T_exh_C'],
             makeup_T_C=m['T_makeup_C'], makeup_T_max_C=m['T_makeup_max_C'],
             makeup_flamegas_pct=m['sf_makeup_pct'], makeup_flamegas_max_pct=100 * m['sf_makeup_max'],
             makeup_dew_point_C=m['dew_point_makeup_C'], makeup_water_excess_massfrac=m.get('sw_makeup_massavg'),
             exhaust_flamegas_pct=100 * m.get('sf_in_exhaust', 0.0), sf_seep_assumed=m.get('sf_seep_assumed'),
             makeup_CO2_ppm_above_room=m.get('CO2_makeup_ppm_above_room', 0.0),
             makeup_dT_from_flamegas_K=m.get('dT_makeup_from_flamegas_K', 0.0),
             exhaust_drawn_back_pct=m['recirc_pct_of_exhaust'], makeup_exhaust_share_pct=m['makeup_exhaust_fraction_pct'],
             head_shell_T_mean_C=ex['shell_5mm_around_head']['T_mean_C'], head_shell_T_max_C=ex['shell_5mm_around_head']['T_max_C'],
             head_shell_flamegas_mean_pct=100 * ex['shell_5mm_around_head']['sf_mean'],
             head_shell_exhaust_max_pct=100 * ex['shell_5mm_around_head']['s_max'],
             under_head_T_mean_C=ex['under_head_neck']['T_mean_C'] if ex.get('under_head_neck') else None,
             above_head_T_mean_C=ex['above_head_0_10mm']['T_mean_C'], beside_head_T_mean_C=ex['beside_head_0_10mm']['T_mean_C'],
             forearm_T_max_C=ex['forearm_side_z40_80_r40_150']['T_max_C'],
             over_glass_10mm_T_mean_C=ex['over_glass_10mm']['T_mean_C'] if ex.get('over_glass_10mm') else None,
             glass_outer_T_mean_C=m['glass']['T_outer_mean_C'], glass_outer_T_max_C=m['glass']['T_outer_max_C'],
             glass_Q_from_outside_W=m['glass']['Q_into_glass_W'], glass_Q_from_outside_cond_W=m['glass']['Q_into_glass_cond_W'],
             glass_bands=m['glass']['bands'],
             dome_edge=m['dome_edge'],
             rim=m['rim'],
             heat_budget_W=m['heat_budget_W'],
             mass_imbalance_gs=m['mass_imbalance_gs'], tracer_imbalance_pct=m['tracer_imbalance_pct'],
             flamegas_imbalance_pct=m.get('flamegas_imbalance_pct'), water_imbalance_gs=m.get('water_imbalance_gs'),
             eta_total=m.get('eta_total'), Q_pan_wall_from_gas_W=m.get('Q_pan_wall_from_gas_W'),
             Q_flue_in_model_W=m.get('Q_flue_in_model_W'),
             air_sink_T_C=m.get('air_sink_T_C'), air_sink_flamegas=m.get('air_sink_sf'),
             monitor_last600=m.get('monitor_last600'), monitor_prev600=m.get('monitor_prev600'),
             mouth_T_inflow_C=m.get('mouth_T_inflow_C'), mouth_flamegas_inflow=m.get('mouth_sf_inflow'),
             plume=m['plume'], jet_path=m['jet_path'], ncells=m['ncells'], wall_time_s=m.get('wall_time_s'),
             residuals_final=m.get('residuals_final'), max_speed_ms=m.get('max_speed_ms'),
             head_surface_T_mean_C=m.get('head_surface_T_mean_C'))
    if e['intake'] == 'visor':
        r['visor_faces'] = visor_faces(name, e)
    if m.get('flame'):
        r['flame_bc'] = {k: m['flame'][k] for k in ('Q_fuel_kW', 'm_flue_gs', 'T_edge_phys_C', 'T_edge_model_C', 'Q_flue_edge_W',
                                                     'eta_base', 'lambda_edge', 'X_CO2', 'Y_H2O')}
    return r


def visor_faces(name, e):
    """Surface temperatures of the visor disc (adiabatic walls: they equal the gas beside them)."""
    import phpost
    p = GE.base_p()
    c = phpost.Case(os.path.join(GE.CASES, name), p, mean=True)
    t = c.t
    sl = t.patch_slice('visor')
    T = c.lat('T')[sl] - 273.15
    z = t.f_zc[sl] * 1e3
    r = t.f_rc[sl] * 1e3
    A = t.f_area[sl]
    v = e['visor']
    out = {}
    for lab, k in (('underside', np.abs(z - v['z0']) < 0.05), ('top', np.abs(z - v['z1']) < 0.05),
                   ('inner_edge', np.abs(r - v['r0']) < 0.05)):
        if np.any(k):
            out[lab] = dict(T_mean_C=float(np.sum(T[k] * A[k]) / np.sum(A[k])), T_max_C=float(T[k].max()))
    return out


def h_outside(a, b):
    """Per-face outside heat-transfer coefficient and gas reference temperature from two cases on the same mesh
    that differ only in U_in: q = h (T_ref - T_o)."""
    ma = json.load(open(os.path.join(GE.CASES, a, 'metrics.json')))['robin']['glass_top']['profile']
    mb = json.load(open(os.path.join(GE.CASES, b, 'metrics.json')))['robin']['glass_top']['profile']
    if len(ma) != len(mb):
        return None
    out = []
    for x, y in zip(ma, mb):
        dT = y['T_wall_C'] - x['T_wall_C']
        if abs(dT) < 0.5:
            continue
        h = -(y['q_Wm2'] - x['q_Wm2']) / dT
        Tref = x['T_wall_C'] + x['q_Wm2'] / h if h > 0 else float('nan')
        out.append(dict(r=x['r'], z=x['z'], h=h, T_ref_C=Tref, T_o_a=x['T_wall_C'], q_a=x['q_Wm2'], T_gas3_a=x['T_gas3_C']))
    bands = []
    for r0, r1 in ((56, 75), (75, 95), (95, 115), (115, 130), (130, 139)):
        k = [o for o in out if r0 <= o['r'] < r1 and np.isfinite(o['T_ref_C']) and 0 < o['h'] < 500]
        if k:
            bands.append(dict(r0=r0, r1=r1, h_Wm2K=float(np.median([o['h'] for o in k])),
                              T_ref_C=float(np.median([o['T_ref_C'] for o in k])), n=len(k)))
    return dict(cases=[a, b], faces=out, bands=bands)


def collect():
    reg = GE.registry()
    allr = {}
    for nm in reg:
        if nm == 'gas_trap_M' or GE.case_params(nm)['intake'] == 'none':
            continue          # first trap attempt, discarded (exhaust estimate ran away in its captured loop); kept on disk as a record
        r = rec(nm)
        if r:
            allr[nm] = r
    hx = {}
    for a, b in (('gas_M_Q4', 'gas_M_Q4_U20'), ('gas_H_Q4', 'gas_H_Q4_U20')):
        if a in allr and b in allr:
            hx[a] = h_outside(a, b)
    out = dict(cases=allr, glass_outside_h=hx)
    json.dump(out, open(os.path.join(GAS, 'gas_exterior_cases.json'), 'w'), indent=1, default=float)
    return out


if __name__ == '__main__':
    o = collect()
    for nm, r in o['cases'].items():
        print('%-14s make-up %5.1f C (max %5.1f) flame %5.1f %% dew %5.1f C back %5.2f %% head %5.1f C glass %5.1f/%5.1f C brim %5.0f C lip %5.0f C'
              % (nm, r['makeup_T_C'], r['makeup_T_max_C'], r['makeup_flamegas_pct'], r['makeup_dew_point_C'], r['exhaust_drawn_back_pct'],
                 r['head_shell_T_mean_C'], r['glass_outer_T_mean_C'], r['glass_outer_T_max_C'], r['rim']['rim_brim']['T_max_C'],
                 r['rim']['rim_lip']['T_max_C']))
    for k, v in o['glass_outside_h'].items():
        if v:
            print(k, [(b['r0'], b['r1'], round(b['h_Wm2K'], 1), round(b['T_ref_C'], 1)) for b in v['bands']])
