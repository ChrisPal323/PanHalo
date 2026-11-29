#!/usr/bin/env python3
"""
PanHalo V2 - COUPLED FINAL runs of the airflow fix: fix_final.md and fix_final.json.

    python3 fix_final_report.py

Reads fix/cases/fix_cpl_*/metrics.json (interior, final_int.py), fix/cases/fix_cpl_ext_*/metrics.json (exterior,
final_ext.py), the exterior study's recommended case (fix_a30_fromB and its Low / High runs), the winner of the interior
study (fix_int_step50w, 25 C make-up air) and the failed final geometry (cfd/cases/final_Q4, final/final_results.json).
Every number is an estimate from an axisymmetric steady RANS model, not a measurement.
"""
import datetime
import json
import math
import os
import sys

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
CASES = os.path.join(FIX, 'cases')
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)

# ----------------------------------------------------------------------------------------------------------------
# case set
# ----------------------------------------------------------------------------------------------------------------
INT = [  # (case, short label, description)
    ('fix_cpl_Q4', 'Medium 4 L/s', 'Medium 4 L/s, seated rim (0.1 L/s seepage), pan floor 230 C, wall 180 C, 12 in pan (seat r 149)'),
    ('fix_cpl_Q3', 'Low 3 L/s', 'Low 3 L/s, otherwise as Medium'),
    ('fix_cpl_Q6', 'High 6 L/s', 'High 6 L/s, otherwise as Medium'),
    ('fix_cpl_Q4_leaky', 'Medium, leaky seat', 'Medium with a 0.75 mm gap all round the seat, open to the air outside the pan rim'),
    ('fix_cpl_Q4_pan260', 'Medium, 260 C pan', 'Medium with the pan floor at 260 C (wall 210 C)'),
    ('fix_cpl_Q4_10in', 'Medium, 10 in pan', 'Medium on the 10 in pan: rim r 128 at the seat plane z -73, floor 50 mm below (floor r 104, estimate: same wall flare as the 12 in pan)'),
]
LABEL = {c: l for c, l, _ in INT}
# coupling chain per operating point: steps in the order they were run; the first exterior step of Medium / Low /
# High is the exterior study's recommended case (assumed exhaust temperature and glass)
CHAIN = {
    'fix_cpl_Q4': ['ext:fix_a30_fromB', 'int:fix_cpl_Q4', 'ext:fix_cpl_ext_Q4'],
    'fix_cpl_Q3': ['ext:fix_a30_Q3_fromB', 'int:fix_cpl_Q3', 'ext:fix_cpl_ext_Q3'],
    'fix_cpl_Q6': ['ext:fix_a30_Q6_fromB', 'int:fix_cpl_Q6', 'ext:fix_cpl_ext_Q6'],
    'fix_cpl_Q4_pan260': ['ext:fix_cpl_ext_pan260', 'int:fix_cpl_Q4_pan260', 'ext:fix_cpl_ext_pan260_v', 'int:fix_cpl_Q4_pan260_i2', 'ext:fix_cpl_ext_pan260_v2'],
    'fix_cpl_Q4_10in': ['ext:fix_cpl_ext_10in', 'int:fix_cpl_Q4_10in', 'ext:fix_cpl_ext_10in_v', 'int:fix_cpl_Q4_10in_i2', 'ext:fix_cpl_ext_10in_v2'],
    'fix_cpl_Q4_leaky': ['ext:fix_cpl_ext_leaky', 'int:fix_cpl_Q4_leaky', 'ext:fix_cpl_ext_leaky_v', 'int:fix_cpl_Q4_leaky_i2', 'ext:fix_cpl_ext_leaky_v2'],
}
EXTRA_INT = {}            # filled from coupling iterations 2+ (fix_cpl_*_i2) if they exist
SENS = [('fix_cpl_Q4_glassout', 'Medium, warm air outside the glass (sensitivity)')]
WINNER = 'fix_int_step50w'
FAILED = os.path.join(CFD, 'cases', 'final_Q4')


def actual_case(op):
    """The interior case that carries the result of an operating point: the last finished interior step of its chain."""
    ints = [s_.split(':')[1] for s_ in CHAIN.get(op, []) if s_.startswith('int:')]
    done = [n for n in ints if os.path.exists(os.path.join(CASES, n, 'metrics.json'))]
    return done[-1] if done else op


def load(name):
    for d in (os.path.join(CASES, name), os.path.join(CFD, 'cases', name)):
        f = os.path.join(d, 'metrics.json')
        if os.path.exists(f):
            return json.load(open(f))
    return None


def ext_inputs(name):
    f = os.path.join(CASES, name, 'ext_setup.json')
    if not os.path.exists(f):
        return None
    s = json.load(open(f))
    return dict(T_exh=s['ic']['T_exh_C'], glass=s['ic'].get('glass_kind'), T_rim=s['ic']['T_rim_C'],
                Q_out=s['e'].get('Q_out'), Q_makeup=s['e'].get('Q_makeup'), p_over=(s.get('spec') or {}).get('p_over'),
                seat=(s.get('spec') or {}).get('seat'), init_from=s['e'].get('init_from'), label=s.get('label'))


def f(x, nd=1, unit=''):
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return 'n/a'
    s = ('%.' + str(nd) + 'f') % x
    if s.startswith('-') and float(s) == 0.0:
        s = s[1:]
    return s + unit


def V(v, unit, note=None, nd=None):
    if v is None:
        return None
    if isinstance(v, float) and nd is not None:
        v = round(v, nd)
    d = dict(value=v, unit=unit)
    if note:
        d['note'] = note
    return d


def table(header, rows):
    out = ['| ' + ' | '.join(header) + ' |', '| ' + ' | '.join('---' for _ in header) + ' |']
    for r in rows:
        out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    return '\n'.join(out)


def s_dome_drift(m):
    hist = [h for h in m.get('stage_history', []) if 's_dome' in h]
    if len(hist) >= 3:
        return 100.0 * (hist[-1]['s_dome'] - hist[-3]['s_dome']) / hist[-1]['s_dome']
    return None


def margin(m, wall):
    w = m.get('condensation_margin_by_wall', {}).get(wall)
    return w['min_margin_K'] if w else None


# ----------------------------------------------------------------------------------------------------------------
def coupling_rows():
    """Per operating point: each step with its coupling inputs and outputs; convergence of the last int / ext pair."""
    out = {}
    for op, steps in CHAIN.items():
        rows = []
        for st in steps:
            kind, name = st.split(':')
            m = load(name)
            if kind == 'ext':
                ii = ext_inputs(name)
                rows.append(dict(step=name, model='exterior', done=m is not None,
                                 T_exhaust_in_C=ii and ii['T_exh'], glass_in=ii and ii['glass'], T_rim_in_C=ii and ii['T_rim'],
                                 Q_out_Ls=ii and ii['Q_out'], Q_makeup_Ls=ii and ii['Q_makeup'], seat=ii and ii['seat'],
                                 T_makeup_out_C=m and m['T_makeup_C'], T_makeup_out_max_C=m and m['T_makeup_max_C'],
                                 exhaust_share_of_makeup_pct=m and m['makeup_exhaust_fraction_pct'],
                                 exhaust_drawn_back_pct=m and m['recirc_pct_of_exhaust'], T_seat_out_C=m and m.get('T_seat_C'),
                                 seat_exhaust_share_pct=m and m.get('seat_exhaust_fraction_pct'), start=ii and ii['init_from']))
            else:
                rows.append(dict(step=name, model='interior', done=m is not None,
                                 T_makeup_in_C=m and m['params'].get('T_makeup'), T_seat_in_C=m and m['params'].get('T_seat_in'),
                                 T_exhaust_out_C=m and m['T_exhaust_massavg_C'], T_glass_mean_out_C=m and m['T_glass_areaavg_C'],
                                 T_rim_out_C=m and m['T_rim_seal_areaavg_C'], Q_makeup_out_Ls=m and m['Q_makeup_Ls'],
                                 Q_seep_out_Ls=m and m['Q_seep_Ls']))
        # convergence: last interior vs the exterior after it (inputs/outputs), and vs the exterior before it
        ints = [i for i, r in enumerate(rows) if r['model'] == 'interior' and r['done']]
        conv = None
        if ints:
            k = ints[-1]
            ri = rows[k]
            after = [r for r in rows[k + 1:] if r['model'] == 'exterior' and r['done']]
            if after:
                re_ = after[-1]
                conv = dict(interior=ri['step'], exterior=re_['step'],
                            dT_makeup_K=re_['T_makeup_out_C'] - ri['T_makeup_in_C'],
                            dT_exhaust_K=re_['T_exhaust_in_C'] - ri['T_exhaust_out_C'])
                if ri.get('T_seat_in_C') is not None and re_.get('T_seat_out_C') is not None:
                    conv['dT_seat_K'] = re_['T_seat_out_C'] - ri['T_seat_in_C']
                conv['converged_2K'] = all(abs(v) <= 2.0 for kk, v in conv.items() if kk.startswith('dT_'))
            before = [r for r in rows[:k] if r['model'] == 'exterior' and r['done']]
            if before and conv is not None:
                conv['exhaust_moved_from_first_exterior_input_K'] = ri['T_exhaust_out_C'] - before[0]['T_exhaust_in_C']
        out[op] = dict(steps=rows, convergence=conv)
    return out


# ----------------------------------------------------------------------------------------------------------------
def case_json(name, desc, m, ext):
    p = m['params']
    mg = {w: m['condensation_margin_by_wall'][w]['min_margin_K'] for w in m.get('condensation_margin_by_wall', {})}
    c = dict(description=desc, label=LABEL.get(name, name),
             operating_point=dict(Q_exhaust=V(p['Q_Ls'], 'L/s at 25 C'), pan_floor=V(p['T_floor'], 'C'), pan_wall=V(p['T_wall'], 'C'),
                                  rim='leaky seat, open 0.75 mm gap' if p['seep_mode'] == 'gap' else 'seated (fixed seepage 0.10 L/s at 25 C)',
                                  pan_rim_r=V(json.load(open(os.path.join(CASES, name, 'params.json')))['pan_rim_r'], 'mm'),
                                  pan_floor_r=V(json.load(open(os.path.join(CASES, name, 'params.json')))['R_floor'], 'mm')),
             coupling=dict(makeup_air_temperature=V(p.get('T_makeup'), 'C', 'mass mean at the hub annulus, from the coupled exterior model', 2),
                           seat_inflow_temperature=V(p.get('T_seat_in'), 'C', 'leaky seat: air drawn in at the seat opening, from the coupled exterior model', 2),
                           exhaust_share_of_makeup=V(ext['makeup_exhaust_fraction_pct'] if ext else None, '%', 'exterior model; its water vapour would return with it', 3),
                           exterior_case=ext and ext.get('_name')),
             pressure=dict(dome_mean_gauge=V(m['p_dome_volavg_Pa'], 'Pa', 'volume mean of the dome air, relative to the room at the same height', 2),
                           glass_or_rim_least_negative_gauge=V(m['p_least_negative_glass_or_rim_Pa'], 'Pa', None, 2),
                           glass_least_negative_gauge=V(m['p_glass_max_Pa'], 'Pa', None, 2), rim_least_negative_gauge=V(m['p_rimseal_max_Pa'], 'Pa', None, 2),
                           perforated_cone_and_mesh_drop=V(m['dp_band_Pa'], 'Pa', None, 2), pleat_pack_drop=V(m['dp_pack_Pa'], 'Pa', None, 2),
                           honeycomb_drop=V(m['dp_honeycomb_Pa'], 'Pa', None, 2),
                           room_to_core=V(m['dp_room_to_core_Pa'], 'Pa', 'room to the chimney foot (after the pleat pack)', 2),
                           room_to_outlet_static=V(m['dp_room_to_outlet_static_Pa'], 'Pa', 'including the carbon honeycomb', 2)),
             flow=dict(makeup_hub=V(m['Q_makeup_Ls'], 'L/s at 25 C', None, 4), rim=V(m['Q_seep_Ls'], 'L/s at 25 C', None, 4),
                       rim_share=V(m['split_seep_pct'], '%', None, 2), backflow_at_openings=V(m['backflow_total_Ls'], 'L/s', None, 5),
                       nozzle_exit_velocity_bulk=V(m['u_slot_exit_bulk_ms'], 'm/s', 'make-up flow / (2 pi 76 mm x 2.0 mm)', 3),
                       nozzle_exit_velocity_peak=V(m['u_slot_exit_peak_ms'], 'm/s', None, 3),
                       walljet_attached_to_r=V(m['walljet_attached_to_r_mm'], 'mm', 'first radius beyond the nozzle where the near-glass flow reverses; fin face r 124.3', 1),
                       short_circuit=V(m['short_circuit_pct'], '% of make-up air', 'mean-flow paths from the hub annulus that never get beyond r 90 mm before entering the basket', 2),
                       makeup_beyond_r120=V(m['makeup_frac_beyond_r120_pct'], '%', None, 2), makeup_below_dish=V(m['makeup_frac_below_dish_pct'], '%', None, 2),
                       makeup_beyond_r120_or_below_dish=V(m['makeup_frac_r120_or_below_dish_pct'], '%', None, 2),
                       makeup_lowest_z=V(m['makeup_zmin_lowest_mm'], 'mm', None, 1),
                       dome_volume=V(m['V_dome_L'], 'L', None, 3), air_change_time_nominal=V(m['air_change_time_nominal_s'], 's', 'dome volume / Q at 25 C', 3),
                       air_change_time_effective=V(m['air_change_time_effective_s'], 's', 'nominal time x dome mean fume concentration', 3),
                       effective_dome_flushing_flow=V(m['Q_effective_dome_Ls'], 'L/s at 25 C', 'exhaust flow / dome mean fume concentration', 3)),
             temperature=dict(makeup_air=V(p.get('T_makeup'), 'C', None, 2), exhaust_massavg=V(m['T_exhaust_massavg_C'], 'C', 'gas leaving through the carbon honeycomb to the fan', 2),
                              cartridge_inlet_massavg=V(m['T_cart_inlet_massavg_C'], 'C', 'gas entering the pleat pack (underside)', 2),
                              cartridge_inlet_local_max=V(m['T_cart_inlet_max_C'], 'C', None, 2),
                              glass_inner_mean=V(m['T_glass_areaavg_C'], 'C', None, 2), glass_inner_max=V(m['T_glass_max_C'], 'C', None, 2),
                              glass_outer_mean=V(m['T_glass_outer_areaavg_C'], 'C', 'with U 11.6 W/m2K to a 25 C room (the warm air outside is not in this boundary condition)', 2),
                              glass_outer_max=V(m['T_glass_outer_max_C'], 'C', None, 2),
                              dome_air_mean=V(m['T_dome_volavg_C'], 'C', None, 2), rim_silicone_mean=V(m['T_rim_seal_areaavg_C'], 'C', None, 2),
                              rim_silicone_max=V(m['T_rim_silicone_max_C'], 'C', None, 2), dish_mean=V(m['T_dish_areaavg_C'], 'C', None, 2),
                              dish_max=V(m['T_dish_max_C'], 'C', None, 2), flange_mean=V(m['T_flange_areaavg_C'], 'C', None, 2),
                              flange_max=V(m['T_flange_max_C'], 'C', None, 2), basket_drum_mean=V(m['T_drum_areaavg_C'], 'C', None, 2),
                              hub_mean=V(m['T_hub_areaavg_C'], 'C', 'adiabatic wall in the make-up air', 2), nut_mean=V(m['T_nut_areaavg_C'], 'C', None, 2),
                              cartridge_cap_max=V(m['T_cap_max_C'], 'C', None, 2)),
             heat=dict(picked_up_in_lid=V(m.get('Q_air_heat_in_lid_W'), 'W', 'wall convection into the air inside the lid (dry model)', 2),
                       exhaust_enthalpy_over_room=V(m['Q_air_heat_W'], 'W', 'mdot cp (T_exhaust - 25 C), includes the make-up pre-heat', 2),
                       glass_to_room=V(m['Q_glass_to_room_W'], 'W', None, 2), pan_net_radiation=V(m['Q_rad_emit_pan_W'], 'W', None, 2)),
             fume=dict(capture=V(m['capture_pct'], '% of the emission', None, 3), glass_mean=V(m['s_glass_areaavg'], '-', '1 = fully mixed exhaust', 4),
                       glass_max=V(m['s_glass_max'], '-', None, 4), dome_mean=V(m['s_dome_volavg'], '-', None, 4)),
             humidity_at_0p3_gs=dict(dome_dewpoint_mean=V(m['dewpoint_dome_mean_C'], 'C', None, 2), dome_RH_mean=V(m['RH_dome_massavg_pct'], '%', None, 1),
                                     dome_RH_max=V(m['RH_dome_max_pct'], '%', None, 1),
                                     dome_volume_above_saturation=V(m['dome_volume_above_saturation_pct'], '%', None, 3),
                                     condensation_margin_glass=V(m['condensation_margin_glass_K'], 'K', 'lowest point: wall minus the dew point of the air next to it', 2),
                                     condensation_margin_lowest_dome_wall=V(m['condensation_margin_min_dome_walls_K'], 'K', None, 2),
                                     condensation_margin_by_wall=V({k: round(v, 2) for k, v in mg.items()}, 'K'),
                                     cartridge_inlet_RH=V(m['RH_cart_inlet_pct'], '%', None, 1), cartridge_inlet_dewpoint=V(m['dewpoint_cart_inlet_C'], 'C', None, 2),
                                     exhaust_dewpoint=V(m['dewpoint_exhaust_C'], 'C', None, 2), exhaust_RH=V(m['RH_exhaust_pct'], '%', None, 1),
                                     water_must_condense=V(m['water_must_condense_gs'], 'g/s', 'of the 0.3 g/s, if the exhaust cannot carry it as vapour', 4)),
             numerics=dict(cells=m['ncells'], iterations=m['iterations'], start=open(os.path.join(CASES, name, 'warm_start.txt')).read().strip()
                           if os.path.exists(os.path.join(CASES, name, 'warm_start.txt')) else
                           (open(os.path.join(CASES, name, 'mapped_start.txt')).read().strip() if os.path.exists(os.path.join(CASES, name, 'mapped_start.txt')) else 'fresh'),
                           mass_imbalance=V(m['mass_imbalance_pct'], '%', None, 5), energy_imbalance=V(m.get('energy_imbalance_pct'), '%', None, 4),
                           fume_imbalance=V(m['scalar_imbalance_pct'], '%', None, 4),
                           glass_T_pk2pk_last600=V(m.get('monitor_T_glass_last_pk2pk'), 'K', None, 4),
                           exhaust_T_pk2pk_last600=V(m.get('monitor_T_exhaust_last_pk2pk'), 'K', None, 4),
                           dome_fume_change_last_two_radiation_stages=V(s_dome_drift(m), '%', None, 3),
                           residuals_final_initial={k: float('%.2e' % v) for k, v in m.get('residuals_final', {}).items() if k in ('Ux', 'Uz', 'h', 'p_rgh', 'k', 'omega', 's')},
                           wall_time=V(m.get('wall_time_s'), 's', None, 0)))
    return c


def ext_json(name, m, ii):
    ex = m.get('exposure', {})
    sh = ex.get('shell_5mm_around_head') or {}
    hb = m.get('heat_budget_W') if isinstance(m.get('heat_budget_W'), dict) else {}
    return dict(label=m.get('label'), inputs=ii,
                exhaust_drawn_back_into_inlet=V(m['recirc_pct_of_exhaust'], '% of the exhaust', None, 3),
                exhaust_share_of_makeup=V(m['makeup_exhaust_fraction_pct'], '%', None, 3),
                makeup_air_temperature=V(m['T_makeup_C'], 'C', 'mass mean at the hub annulus top (sink)', 2),
                makeup_air_local_max=V(m['T_makeup_max_C'], 'C', None, 2),
                seat_inflow_temperature=V(m.get('T_seat_C'), 'C', None, 2),
                air_around_head_mean=V(sh.get('T_mean_C'), 'C', '5 mm shell round the grip head (battery environment), adiabatic head', 2),
                air_around_head_max=V(sh.get('T_max_C'), 'C', None, 2),
                forearm_path_max=V((ex.get('forearm_side_z40_80_r40_150') or {}).get('T_max_C'), 'C', 'r 37-150, z 40-80 mm', 2),
                heat_budget=dict(pan_outer_wall=V(hb.get('wall_pan_out_W'), 'W', None, 2), rim_top=V(hb.get('wall_rim_top_W'), 'W', None, 2),
                                 glass_top=V(hb.get('wall_glass_top_W'), 'W', 'negative: the glass takes heat out of the air', 2),
                                 makeup_enthalpy=V(hb.get('enthalpy_inlet_gap_W'), 'W', 'relative to 25 C', 2)),
                glass_from_outside_air=V((m.get('glass_heat') or {}).get('Q_glass_top_from_air_W'), 'W', 'convective heat from the room air into the glass top', 2),
                numerics=dict(cells=m.get('ncells'), tracer_imbalance=V(m.get('tracer_imbalance_pct'), '%', None, 4),
                              mass_imbalance=V(m.get('mass_imbalance_gs'), 'g/s', None, 6),
                              makeup_T_pk2pk_last600=V(m.get('monitor_T_makeup_last_pk2pk_K'), 'K', None, 4),
                              makeup_tracer_pk2pk_last600=V(m.get('monitor_s_makeup_last_pk2pk'), '-', None, 6),
                              psi_closure_err=V(m.get('psi_closure_err_gs'), 'g/s', None, 6), max_speed=V(m.get('max_speed_ms'), 'm/s', None, 3)))


# ----------------------------------------------------------------------------------------------------------------
def build():
    M = {c: load(actual_case(c)) for c, _, _ in INT}
    E = {}
    for op, steps in CHAIN.items():
        last = [s.split(':')[1] for s in steps if s.startswith('ext:') and load(s.split(':')[1])]
        if last:
            E[op] = (last[-1], load(last[-1]))
    cpl = coupling_rows()
    doc = dict(title='PanHalo V2 airflow fix - coupled final CFD (interior winner + recommended exterior)',
               date=datetime.date.today().isoformat(),
               frame='r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up',
               value_format='every number is {"value": x, "unit": u}; null = not computed',
               status='axisymmetric steady RANS estimates, not measurements',
               scalars=dict(fume='passive scalar from the pan floor; 1 = the fully mixed exhaust concentration',
                            water='0.3 g/s from the pan floor carried like the fume scalar (post-processed as a mixing ratio, IAPWS-IF97; no condensation or latent heat)',
                            room='25 C, 50 % RH, 101325 Pa, still air'),
               geometry=dict(interior='fix_int_step50w (lead decisions 12.2): perforated cone (r 50, z -36) to (r 41, z -43) under a solid flange r 50-74 '
                                      'and behind the solid drum r 74; dish r < 41; 2.0 mm air-wash nozzle at r 76; flat mini-pleat pack r <= 69, z -31 to -21; '
                                      'chimney and carbon honeycomb; seat plane z -73 (winner_geometry.json, as modelled)',
                             exterior='drum r 61.5, z 0 to +27; open shadow-gap inlet at the drum foot; 4 mm seam z +19 to +23 aimed 30 degrees up '
                                      '(lead decisions 12.1, exterior_geometry.json)'),
               model=dict(interior='OpenFOAM v1912 buoyantSimpleFoam, k-omega SST, perfect-gas air, 5-degree wedge, ring view-factor surface radiation, '
                                   'porous pack / honeycomb / perforated cone / entry loss, reviewed schemes and relaxation (interior_run.py), fields averaged over the last 600 iterations',
                          exterior='same solver and schemes, no radiation, room r 0-420 mm, z -127 to +420, hydrostatic initial p, flowRateOutletVelocity make-up sink (ext_fix.py)'),
               cases={}, exterior={}, coupling=cpl)
    for c, l, desc in INT:
        if M[c] is None:
            continue
        ext = None
        for op, (en, em) in E.items():
            if op == c:
                ext = dict(em)
                ext['_name'] = en
        doc['cases'][c] = case_json(actual_case(c), desc, M[c], ext)
        doc['cases'][c]['case'] = actual_case(c)
    for op, (en, em) in E.items():
        doc['exterior'][en] = ext_json(en, em, ext_inputs(en))
        doc['exterior'][en]['for_interior_case'] = op
    # sensitivity: warm room air on the outside of the glass
    for c, l in SENS:
        m = load(c)
        if m:
            doc['cases'][c] = case_json(c, l, m, None)
            doc['cases'][c]['sensitivity'] = True
    # reference: the winner with 25 C make-up air, and the failed final geometry
    mw = load(WINNER)
    mf = json.load(open(os.path.join(FAILED, 'metrics.json')))
    doc['reference'] = dict(winner_25C_makeup=dict(case=WINNER, exhaust=V(mw['T_exhaust_massavg_C'], 'C', None, 2), glass_mean=V(mw['T_glass_areaavg_C'], 'C', None, 2),
                                                   glass_max=V(mw['T_glass_max_C'], 'C', None, 2), flushing=V(mw['Q_effective_dome_Ls'], 'L/s', None, 3),
                                                   dome_dewpoint=V(mw['dewpoint_dome_mean_C'], 'C', None, 2), dome_p=V(mw['p_dome_volavg_Pa'], 'Pa', None, 2)),
                            failed_final_geometry=dict(case='final_Q4', short_circuit=V(mf['short_circuit_pct'], '%'), flushing=V(mf['Q_effective_dome_Ls'], 'L/s', None, 3),
                                                       air_change_effective=V(mf['air_change_time_effective_s'], 's', None, 2),
                                                       dome_dewpoint=V(mf['dewpoint_dome_mean_C'], 'C', None, 1), glass_mean=V(mf['T_glass_areaavg_C'], 'C', None, 1),
                                                       glass_max=V(mf['T_glass_max_C'], 'C', None, 1), exhaust=V(mf['T_exhaust_massavg_C'], 'C', None, 1),
                                                       dome_p=V(mf['p_dome_volavg_Pa'], 'Pa', None, 2), exhaust_drawn_back=V(90.64, '%', 'final_ext, review-corrected')))
    return doc, M, E


def readme_block(doc, M, E):
    """Summary table for analysis/cfd/README.md section 15 (between FIX_FINAL markers)."""
    L = ['*Generated by `fix/fix_final_report.py` from `fix/fix_final.json`; answers, coupling, convergence and limits are in `fix/fix_final.md`.*', '']
    rows = []
    for c, l, _ in INT:
        m = M.get(c)
        if not m:
            rows.append([l, 'not run'] + [''] * 10)
            continue
        en = E.get(c, (None, None))
        em = en[1]
        rows.append([l, f(m['params'].get('T_makeup'), 1), '%s / %s' % (f(m['p_dome_volavg_Pa'], 1), f(m['p_least_negative_glass_or_rim_Pa'], 1)),
                     f(m['short_circuit_pct'], 1), f(m['walljet_attached_to_r_mm'], 0), f(m['s_glass_areaavg'], 3), f(m['Q_effective_dome_Ls'], 2),
                     f(m['dewpoint_dome_mean_C'], 1), f(m['T_exhaust_massavg_C'], 1), '%s / %s' % (f(m['T_glass_areaavg_C'], 1), f(m['T_glass_max_C'], 1)),
                     f(m['condensation_margin_glass_K'], 1), f(em['recirc_pct_of_exhaust'], 1) if em else 'n/a'])
    L.append(table(['Case', 'Make-up air (C)', 'Dome p mean / least neg. glass or rim (Pa)', 'Short-circuit (%)', 'Jet on the glass to r (mm)',
                    'Fume at the glass', 'Dome flushing (L/s)', 'Dome dew point (C)', 'Exhaust (C)', 'Glass in mean / max (C)', 'Glass condensation margin (K)',
                    'Exhaust drawn back (%)'], rows))
    L.append('')
    cv = []
    for op, c in doc['coupling'].items():
        k = c['convergence']
        if k:
            cv.append('%s: make-up %s K, exhaust %s K%s' % (LABEL.get(op, op), f(k['dT_makeup_K'], 2), f(k['dT_exhaust_K'], 2),
                                                          (', seat air %s K' % f(k['dT_seat_K'], 2)) if 'dT_seat_K' in k else ''))
    L.append('Coupling check (exterior result minus interior input after the last iteration): ' + '; '.join(cv) + '.')
    if doc.get('not_met'):
        L.append('')
        L.append('Not met / read first: ' + ' '.join(x.replace('**', '') for x in doc['not_met']))
    return '\n'.join(L)


def update_readme(block):
    path = os.path.join(CFD, 'README.md')
    s = open(path).read()
    a, b = '<!-- FIX_FINAL_START -->', '<!-- FIX_FINAL_END -->'
    if a in s and b in s:
        i, j = s.index(a) + len(a), s.index(b)
        s = s[:i] + '\n' + block + '\n' + s[j:]
        open(path, 'w').write(s)
        return True
    return False


if __name__ == '__main__':
    import fix_final_text
    doc, M, E = build()
    md, extra = fix_final_text.write_md(doc, M, E)
    doc.update(extra)
    # independent review (2026-11-23): keep its dated section and its corrected numbers across regenerations
    _rv_md, _rv_js = os.path.join(FIX, 'review', 'review_section.md'), os.path.join(FIX, 'review', 'review.json')
    if os.path.exists(_rv_js):
        _rv = json.load(open(_rv_js))
        doc['independent_review'] = _rv
        # in-place corrections of the review, re-applied on every regeneration (each old text must occur exactly once)
        for _old, _new in _rv.get('md_replacements', []):
            if md.count(_old) == 1:
                md = md.replace(_old, _new)
            else:
                print('review correction not applied (text changed?): %r' % _old[:80])
        for _row in doc.get('criteria_medium', []):
            _note = _rv.get('criteria_notes', {}).get(_row.get('criterion'))
            if _note and _note not in _row['result']:
                _row['result'] = _row['result'] + ' ' + _note
    if os.path.exists(_rv_md):
        md = md.rstrip('\n') + '\n\n' + open(_rv_md).read()
    if update_readme(readme_block(doc, M, E)):
        print('README section 15 summary block updated')
    json.dump(doc, open(os.path.join(FIX, 'fix_final.json'), 'w'), indent=1, default=float)
    open(os.path.join(FIX, 'fix_final.md'), 'w').write(md)
    print('wrote fix_final.md, fix_final.json')
