#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: collect every finished case into one record each (gas_interior_cases.json).

Reads: gas_int_cases.json (interior registry) and cases/gas_i*/metrics.json; gas_int_ext_cases.json and
cases/gas_cx_*/metrics.json (coupled exterior); cases/gas_op_*/metrics.json (open pan); gas_int_indref.json (the
induction reference cases of the fix study, post-processed the same way); gas_exterior_cases.json (the exterior study).
Adds, per interior case, what the food top sees by radiation (irradiation on the pan floor at r < 100 mm from the
reviewed ring view-factor model with the case's wall temperatures).
"""
import json
import os
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GAS)
CASES = os.path.join(GAS, 'cases')
SIGMA = 5.670374419e-8


def g_(d, *ks):
    for k in ks:
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d


def load(fn):
    return json.load(open(fn)) if os.path.exists(fn) else {}


def done_int(nm):
    m = load(os.path.join(CASES, nm, 'metrics.json'))
    return m if 'gas' in m else None


def irradiation(case_dir, mean=True):
    """Irradiation G (W/m2) on the pan floor at r < 100 mm, and its equivalent black-body temperature."""
    import gas_int as GI
    import phmesh
    import phpost
    import phrad
    p = GI.IR.load_params(case_dir)
    GI.IR.install()
    topo = phmesh.Topo(os.path.join(case_dir, 'mesh2d.npz'))
    rad = phrad.RadModel(p, topo, cache_dir=GI.IR.VF_CACHE, verbose=False)
    c = phpost.Case(case_dir, p, mean=mean)
    Tf = c.lat('T')
    res = rad.solve(Tf)
    el = rad.el
    rm = 0.5 * (el.ra + el.rb) * 1e3
    sel = (rad.patch == 'pan_floor') & (rm < 100.0)
    G = float(np.sum(res['G'][sel] * el.area[sel]) / np.sum(el.area[sel]))
    # share of the irradiation by source patch (F G decomposition: G_i = sum_j F_ij J_j)
    share = {}
    Fs = rad.F[sel]
    Ai = el.area[sel]
    for nm in np.unique(rad.patch):
        mj = rad.patch == nm
        share[str(nm)] = float(np.sum((Fs[:, mj] @ res['J'][mj]) * Ai) / np.sum(Ai))
    return dict(G_floor_centre_Wm2=G, T_radiant_C=(G / SIGMA) ** 0.25 - 273.15, G_by_source_Wm2=share)


def int_record(nm, reg):
    m = done_int(nm)
    if m is None:
        return None
    g = m['gas']
    z = g['zones']
    gp = m.get('gas_params', {})
    e = reg.get(nm, {})
    qc, qr = m.get('Q_conv_by_patch_W', {}), m.get('Q_rad_abs_by_patch_W', {})
    pan_c = sum(qc.get(n, 0.0) for n in ('pan_floor', 'pan_wall', 'pan_rim'))
    pan_r = -sum(qr.get(n, 0.0) for n in ('pan_floor', 'pan_wall', 'pan_rim'))
    rim = g.get('rim_seal', {})
    rec = dict(
        name=nm, label=e.get('label', nm), flame=e.get('flame'), fan=e.get('fan'), ext=e.get('ext'),
        visor=('visor' in (e.get('ext') or '') or (nm.startswith('gas_i') and 'v_' in nm[5:9])),
        inputs=dict(e.get('kv', {}), **{k: v for k, v in (e.get('info') or {}).items()}),
        Q_Ls=m['Q_out_Ls'], Q_makeup_Ls=m['Q_makeup_Ls'], Q_seep_Ls=m['Q_seep_Ls'],
        T_makeup_C=gp.get('T_makeup'), T_seat_in_C=gp.get('T_seat_in'), T_floor_C=gp.get('T_floor'), T_wall_C=gp.get('T_wall'),
        heat=dict(pan_conv_W=pan_c, pan_rad_W=pan_r, pan_total_W=pan_c + pan_r,
                  glass_in_from_outside_W=-m['Q_glass_to_room_W'],
                  rim_in_from_outside_W=-rim.get('Q_out_W', 0.0),
                  air_pickup_in_lid_W=m.get('Q_air_heat_in_lid_W'), exhaust_enthalpy_above_room_W=m['Q_air_heat_W'],
                  makeup_enthalpy_above_room_W=m.get('H_in_openings_W'),
                  outside_input_glass_W=g.get('Q_outside_input_glass_W'), outside_input_rim_W=g.get('Q_outside_input_rim_W'),
                  glass_balance_residual_W=m.get('glass_balance_residual_W'), energy_imbalance_W=m.get('energy_imbalance_W'),
                  energy_imbalance_pct=m.get('energy_imbalance_pct'), Q_conv_by_patch_W=qc, Q_rad_abs_by_patch_W=qr),
        T_exhaust_C=m['T_exhaust_massavg_C'], T_exhaust_max_C=m['T_exhaust_max_C'],
        T_cart_in_mean_C=m['T_cart_inlet_massavg_C'], T_cart_in_max_C=m['T_cart_inlet_max_C'],
        T_dome_volavg_C=m['T_dome_volavg_C'], T_dome_max_C=m['T_dome_max_C'],
        dome=z.get('dome'), food=z.get('food_layer_0_20mm_r115'), food_all=z.get('food_layer_0_20mm_all'),
        food_top=z.get('food_top_5_25mm_r115'), tall=z.get('tall_food_40_70mm_r115'), tall_all=z.get('tall_food_40_70mm_all'),
        upper=z.get('upper_dome_above_rim'),
        dew_dome_C=m['dewpoint_dome_mean_C'], dew_dome_max_C=m['dewpoint_dome_max_C'], RH_dome_massavg_pct=m['RH_dome_massavg_pct'],
        RH_dome_max_pct=m['RH_dome_max_pct'], dome_above_saturation_pct=m['dome_volume_above_saturation_pct'],
        dew_exhaust_C=m['dewpoint_exhaust_C'], RH_cart_in_pct=m['RH_cart_inlet_pct'],
        water_must_condense_gs=m['water_must_condense_gs'],
        glass=g['glass'], cond_margin_glass_K=m['condensation_margin_glass_K'],
        cond_margin_min_walls_K=m['condensation_margin_min_dome_walls_K'],
        fume_glass=m['s_glass_areaavg'], fume_glass_max=m['s_glass_max'], jet_to_r_mm=m['walljet_attached_to_r_mm'],
        short_circuit_pct=m['short_circuit_pct'], r120_or_below_dish_pct=m['makeup_frac_r120_or_below_dish_pct'],
        flushing_Ls=m['Q_effective_dome_Ls'], capture_pct=m['capture_pct'],
        p_dome_Pa=m['p_dome_volavg_Pa'], p_least_neg_Pa=m['p_least_negative_glass_or_rim_Pa'],
        dp_room_to_core_Pa=m['dp_room_to_core_Pa'], backflow_Ls=m['backflow_total_Ls'],
        T_dish_mean_C=m['T_dish_areaavg_C'], T_dish_max_C=m['T_dish_max_C'], T_flange_max_C=m['T_flange_max_C'],
        T_drum_mean_C=m['T_drum_areaavg_C'], T_rim_sil_max_C=m['T_rim_silicone_max_C'], rim_seal=rim,
        T_hub_C=m.get('T_hub_areaavg_C'), T_cap_max_C=m.get('T_cap_max_C'),
        conv=dict(mass_pct=m['mass_imbalance_pct'], energy_pct=m.get('energy_imbalance_pct'), scalar_pct=m['scalar_imbalance_pct'],
                  iterations=m.get('iterations'), stages=[dict(stage=s['stage'], it=s['iters'], T_exh=s['T_cart'], T_glass=s['T_glass'],
                                                               s_dome=s['s_dome']) for s in m.get('stage_history', [])],
                  exh_pk2pk=m.get('monitor_T_exhaust_last_pk2pk'), glass_pk2pk=m.get('monitor_T_glass_last_pk2pk'),
                  residuals=m.get('residuals_final')),
    )
    st = rec['conv']['stages']
    if len(st) >= 3:
        rec['conv']['dT_exh_last_two_rad_stages_K'] = st[-2]['T_exh'] - st[-3]['T_exh']
        rec['conv']['ds_dome_last_two_rad_stages_pct'] = 100.0 * (st[-2]['s_dome'] - st[-3]['s_dome']) / st[-3]['s_dome']
    try:
        rec['radiation_on_food'] = irradiation(os.path.join(CASES, nm))
    except Exception as err:      # noqa: BLE001
        rec['radiation_on_food'] = dict(error=repr(err))
    return rec


def ind_records():
    d = load(os.path.join(GAS, 'gas_int_indref.json'))
    out = {}
    import gas_int as GI
    for nm, v in d.items():
        m = v['metrics']
        g = v['gas']
        z = g['zones']
        qc, qr = v['Q_conv_by_patch_W'], v['Q_rad_abs_by_patch_W']
        pan_c = sum(qc.get(n, 0.0) for n in ('pan_floor', 'pan_wall', 'pan_rim'))
        pan_r = -sum(qr.get(n, 0.0) for n in ('pan_floor', 'pan_wall', 'pan_rim'))
        rec = dict(name=nm, label='Induction (fix study, coupled), ' + {'fix_cpl_Q3': 'Low 3 L/s', 'fix_cpl_Q4': 'Medium 4 L/s',
                                                                        'fix_cpl_Q6': 'High 6 L/s'}[nm],
                   flame='ind', fan={'fix_cpl_Q3': 'Q3', 'fix_cpl_Q4': 'Q4', 'fix_cpl_Q6': 'Q6'}[nm], visor=False,
                   Q_Ls=m['Q_out_Ls'], T_makeup_C=m['T_makeup_C'], T_seat_in_C=25.0, T_floor_C=230.0, T_wall_C=180.0,
                   heat=dict(pan_conv_W=pan_c, pan_rad_W=pan_r, pan_total_W=pan_c + pan_r, glass_in_from_outside_W=-m['Q_glass_to_room_W'],
                             rim_in_from_outside_W=-g['rim_seal']['Q_out_W'], air_pickup_in_lid_W=m['Q_air_heat_in_lid_W'],
                             exhaust_enthalpy_above_room_W=m['Q_air_heat_W'], makeup_enthalpy_above_room_W=m['H_in_openings_W'],
                             energy_imbalance_pct=m.get('energy_imbalance_pct')),
                   T_exhaust_C=m['T_exhaust_massavg_C'], T_cart_in_mean_C=m['T_cart_inlet_massavg_C'], T_cart_in_max_C=m['T_cart_inlet_max_C'],
                   T_dome_volavg_C=m['T_dome_volavg_C'], dome=z['dome'], food=z['food_layer_0_20mm_r115'],
                   food_top=z.get('food_top_5_25mm_r115'), tall=z['tall_food_40_70mm_r115'], upper=z.get('upper_dome_above_rim'),
                   dew_dome_C=m['dewpoint_dome_mean_C'], RH_dome_massavg_pct=m['RH_dome_massavg_pct'], RH_dome_max_pct=m['RH_dome_max_pct'],
                   dew_exhaust_C=m['dewpoint_exhaust_C'], glass=g['glass'], cond_margin_glass_K=m['condensation_margin_glass_K'],
                   cond_margin_min_walls_K=m['condensation_margin_min_dome_walls_K'], fume_glass=m['s_glass_areaavg'],
                   jet_to_r_mm=m['walljet_attached_to_r_mm'], flushing_Ls=m['Q_effective_dome_Ls'], capture_pct=m['capture_pct'],
                   p_dome_Pa=m['p_dome_volavg_Pa'], p_least_neg_Pa=m['p_least_negative_glass_or_rim_Pa'],
                   T_dish_mean_C=m['T_dish_areaavg_C'], T_dish_max_C=m['T_dish_max_C'], T_rim_sil_max_C=m['T_rim_silicone_max_C'],
                   short_circuit_pct=m['short_circuit_pct'], water_must_condense_gs=m['water_must_condense_gs'])
        try:
            rec['radiation_on_food'] = irradiation(os.path.join(GI.FIX_CASES, nm))
        except Exception as err:      # noqa: BLE001
            rec['radiation_on_food'] = dict(error=repr(err))
        out[nm] = rec
    return out


def ext_records():
    reg = load(os.path.join(GAS, 'gas_int_ext_cases.json'))
    out = {}
    for nm in reg:
        m = load(os.path.join(CASES, nm, 'metrics.json'))
        if not m:
            continue
        if m.get('open_pan'):
            out[nm] = dict(name=nm, label=reg[nm].get('label'), open_pan=True, metrics=m)
            continue
        if 'T_makeup_C' not in m:
            continue
        out[nm] = dict(name=nm, label=reg[nm].get('label'), spec=reg[nm], T_makeup_C=m['T_makeup_C'], T_makeup_max_C=m['T_makeup_max_C'],
                       flamegas_pct=m['sf_makeup_pct'], dew_makeup_C=m['dew_point_makeup_C'], exhaust_back_pct=m['recirc_pct_of_exhaust'],
                       T_exh_used_C=m.get('T_exh_C', reg[nm].get('T_exh')),
                       head_air_mean_C=g_(m, 'exposure', 'shell_5mm_around_head', 'T_mean_C'),
                       head_air_max_C=g_(m, 'exposure', 'shell_5mm_around_head', 'T_max_C'),
                       under_head_C=g_(m, 'exposure', 'under_head_neck', 'T_mean_C'),
                       head_surface_C=m.get('head_surface_T_mean_C'), T_exh_C=m.get('T_exh_C'),
                       exposure=m.get('exposure'),
                       glass_outer_mean_C=m['glass']['T_outer_mean_C'], glass_outer_max_C=m['glass']['T_outer_max_C'],
                       Q_into_glass_W=m['glass']['Q_into_glass_W'], rim=m.get('rim'), metrics_keys=sorted(m.keys()))
    return out


def collect(with_rad=True):
    reg = load(os.path.join(GAS, 'gas_int_cases.json'))
    ints = {}
    for nm in sorted(reg):
        r = int_record(nm, reg)
        if r:
            ints[nm] = r
    out = dict(interior=ints, induction=ind_records(), exterior=ext_records())
    json.dump(out, open(os.path.join(GAS, 'gas_interior_cases.json'), 'w'), indent=1, default=float)
    return out


if __name__ == '__main__':
    o = collect()
    for nm, r in o['interior'].items():
        print('%-16s mu %5.1f exh %5.1f cart %5.1f/%5.1f dome %5.1f food %5.1f (dew %4.1f RH %4.1f) tall %5.1f glass %5.1f/%5.1f out %5.1f/%5.1f dew %4.1f p %5.1f'
              % (nm, r['T_makeup_C'], r['T_exhaust_C'], r['T_cart_in_mean_C'], r['T_cart_in_max_C'], r['T_dome_volavg_C'],
                 r['food']['T_mean_C'], r['food']['dewpoint_mean_C'], r['food']['RH_at_mean_state_pct'], r['tall']['T_mean_C'],
                 r['glass']['T_in_mean_C'], r['glass']['T_in_max_C'], r['glass']['T_out_mean_C'], r['glass']['T_out_max_C'],
                 r['dew_dome_C'], r['p_dome_Pa']))
    for nm, r in o['induction'].items():
        print('%-16s mu %5.1f exh %5.1f dome %5.1f food %5.1f tall %5.1f G %s' % (nm, r['T_makeup_C'], r['T_exhaust_C'], r['T_dome_volavg_C'],
              r['food']['T_mean_C'], r['tall']['T_mean_C'], r['radiation_on_food'].get('T_radiant_C')))
    for nm, r in o['exterior'].items():
        print(nm, {k: r.get(k) for k in ('T_makeup_C', 'flamegas_pct', 'exhaust_back_pct', 'head_air_mean_C')})
