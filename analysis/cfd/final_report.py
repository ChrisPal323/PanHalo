#!/usr/bin/env python3
"""
PanHalo V2 - outputs of the FINAL-geometry CFD for the web page (analysis/cfd/final/).

    python3 final_report.py            # everything that has finished
    python3 final_report.py --figs     # also the three field figures of the Medium case
    python3 final_report.py --stream   # also streamlines_medium.json

Document frame throughout: r, z in mm, z = 0 at the glass top surface at the hole edge (r 46).
"""
import argparse
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import phcase
import phfoam
import phgeom
import phpost

OUT = os.path.join(HERE, 'final')
CASES = os.path.join(HERE, 'cases')

CASE_LIST = [
    ('final_Q4', 'Medium 4 L/s (baseline)', 'Medium, seated rim (0.1 L/s seepage), pan floor 230 C, pan wall 180 C'),
    ('final_Q3', 'Low 3 L/s', 'Low, otherwise as baseline'),
    ('final_Q6', 'High 6 L/s', 'High, otherwise as baseline'),
    ('final_Q4_leaky', 'Medium, leaky seat', 'Medium with a 0.75 mm gap all round the seat, open to the room'),
    ('final_Q4_pan260', 'Medium, 260 C pan', 'Medium with the pan floor at 260 C (wall 210 C)'),
    ('final_Q4_band205', 'Medium, band top at z -20.5', 'Fix study: perforated band starts at z -20.5 instead of -18 (as CAD v3); started, then stopped during its view-factor computation in favour of the cap-lip studies (time box)'),
    ('final_Q4_lip', 'Medium, cap lip +10 mm', 'Fix study: cartridge cap (slot floor) extended 10 mm beyond r 72 parallel to the glass, overhanging the band'),
    ('final_Q4_lipband', 'Medium, lip +10 mm and band z -26..-33', 'Fix study: 10 mm cap lip plus the band reduced to z -26 to -33 (2 rows, 40 % open); view factors with 3 x 96 quadrature. The model also closed the gap behind the band above z -26, which halves the pleat area in use: its room-to-core pressure drop (and pack loss) is not representative, while the flow outside the basket is not affected by it'),
]


def load(name):
    f = os.path.join(CASES, name, 'metrics.json')
    return json.load(open(f)) if os.path.exists(f) else None


def V(x, unit, note=None):
    d = {'value': (None if x is None or (isinstance(x, float) and not math.isfinite(x)) else (float('%.5g' % x) if isinstance(x, float) else x)), 'unit': unit}
    if note:
        d['note'] = note
    return d


# ----------------------------------------------------------------------------------------------------
# results JSON
# ----------------------------------------------------------------------------------------------------
SNAP_UNITS = {'T_exhaust_massavg_C': 'C', 'T_glass_areaavg_C': 'C', 'T_glass_max_C': 'C', 'p_dome_volavg_Pa': 'Pa',
              'p_least_negative_glass_or_rim_Pa': 'Pa', 'Q_makeup_Ls': 'L/s', 'Q_seep_Ls': 'L/s', 'capture_pct': '%',
              's_glass_areaavg': 'fraction of mixed exhaust concentration', 'short_circuit_pct': '%', 'energy_imbalance_pct': '%'}


def check_units(obj, path='', bad=None):
    """List every number in the results JSON that is not the 'value' of a {value, unit} pair."""
    bad = [] if bad is None else bad
    if isinstance(obj, dict):
        if 'value' in obj and 'unit' in obj:
            return bad
        for k, v in obj.items():
            check_units(v, path + '/' + str(k), bad)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            check_units(v, path + '[%d]' % i, bad)
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        bad.append(path)
    return bad


def case_record(m):
    cm = m['condensation_margin_by_wall']
    r = {
        'description': None,
        'operating_point': {
            'Q_exhaust': V(m['Q_out_Ls'], 'L/s at 25 C'),
            'pan_floor': V(m['params'].get('T_floor', 230.0), 'C'),
            'pan_wall': V(m['params'].get('T_wall', 180.0), 'C'),
            'rim': m['params'].get('seep_mode'),
        },
        'pressure': {
            'dome_mean_gauge': V(m['p_dome_volavg_Pa'], 'Pa', 'volume mean of the dome air, relative to the room at the same height'),
            'dome_least_negative_gauge': V(m['p_dome_max_Pa'], 'Pa', 'highest gauge pressure anywhere in the dome air'),
            'glass_least_negative_gauge': V(m['p_glass_max_Pa'], 'Pa'),
            'glass_least_negative_at_rz': V(m['p_glass_max_at_rz_mm'], 'mm'),
            'rim_least_negative_gauge': V(m['p_rimseal_max_Pa'], 'Pa', 'silicone rim underside'),
            'glass_or_rim_least_negative_gauge': V(m['p_least_negative_glass_or_rim_Pa'], 'Pa'),
            'inside_rim_opening_gauge': V(m.get('p_rim_opening_inner_Pa'), 'Pa'),
            'room_to_clean_core_static': V(m['dp_room_to_outlet_static_Pa'], 'Pa', 'make-up path + dome + band + pleat pack (fan sees this plus carbon, guard, wheel, collector)'),
            'pleat_pack_drop': V(m['dp_pack_Pa'], 'Pa'),
            'band_drop': V(m['dp_band_Pa'], 'Pa'),
        },
        'flow': {
            'makeup_airwash': V(m['Q_makeup_Ls'], 'L/s at 25 C'),
            'rim_seepage': V(m['Q_seep_Ls'], 'L/s at 25 C'),
            'makeup_share': V(m['split_makeup_pct'], '%'),
            'seepage_share': V(m['split_seep_pct'], '%'),
            'backflow_at_openings': V(m['Q_makeup_backflow_Ls'] + m['Q_seep_backflow_Ls'], 'L/s'),
            'rim_inward_velocity_mean': V(m['u_seep_mean_ms'], 'm/s'),
            'rim_inward_velocity_min': V(m['u_seep_min_ms'], 'm/s', 'negative would mean outflow somewhere on the rim opening'),
            'slot_exit_velocity_bulk': V(m['u_slot_exit_bulk_ms'], 'm/s', 'make-up flow / (2 pi 72 mm x 4.5 mm)'),
            'slot_exit_velocity_peak': V(m['u_slot_exit_peak_ms'], 'm/s'),
            'walljet_attached_to_r': V(m['walljet_attached_to_r_mm'], 'mm', 'first radius beyond the slot exit where the near-glass flow reverses; fin face at 124.3'),
            'walljet_attached_full_length': m['walljet_attached_full_length'],
            'walljet_peak_speed_at_r': {k: V(v, 'm/s') for k, v in m['walljet_peak_speed_ms_at_r'].items()},
            'short_circuit': V(m['short_circuit_pct'], '% of make-up air', 'mean-flow streamlines from the hub annulus that never get beyond r 90 mm before entering the band'),
            'makeup_reach_below_r80': V(m['makeup_frac_rmax_below_80_pct'], '%'),
            'makeup_reach_below_r100': V(m['makeup_frac_rmax_below_100_pct'], '%'),
            'makeup_reach_below_r120': V(m['makeup_frac_rmax_below_120_pct'], '%'),
            'makeup_reaching_below_tray': V(m['makeup_frac_below_tray_pct'], '%', 'make-up streamlines that dip below the tray underside z -36 before entering the band'),
            'makeup_reaching_below_rim_plane': V(m['makeup_frac_below_rim_pct'], '%', 'below the seat plane z -73.4, i.e. into the pan'),
            'makeup_lowest_z': V(m['makeup_zmin_lowest_mm'], 'mm'),
            'band_slot_flow_share_top_to_bottom': V(m['band_slot_flow_share_pct'], '%'),
            'dome_volume': V(m['V_dome_L'], 'L'),
            'air_change_time_nominal': V(m['air_change_time_nominal_s'], 's', 'dome volume / Q at 25 C'),
            'air_change_time_hot': V(m['air_change_time_hot_s'], 's', 'dome volume / volume flow at the dome mean density'),
            'air_change_time_effective': V(m['air_change_time_effective_s'], 's', 'nominal time x dome mean fume concentration (what the dome air actually sees)'),
            'removal_effectiveness': V(m['removal_effectiveness'], '-', 'exhaust / dome mean fume concentration; 1 = fully mixed dome'),
            'effective_dome_flushing_flow': V(m['Q_effective_dome_Ls'], 'L/s at 25 C'),
        },
        'temperature': {
            'cartridge_inlet_massavg': V(m['T_cart_inlet_massavg_C'], 'C', 'gas entering the pleat pack (outer face r 70)'),
            'cartridge_inlet_local_max': V(m['T_cart_inlet_max_C'], 'C'),
            'exhaust_massavg': V(m['T_exhaust_massavg_C'], 'C', 'clean core leaving the pack (to carbon and fan)'),
            'exhaust_local_max': V(m['T_exhaust_max_C'], 'C', 'outlet-face maximum; sits in a boundary-condition artefact of the model outlet (review), not usable'),
            'glass_inner_mean': V(m['T_glass_areaavg_C'], 'C'),
            'glass_inner_max': V(m['T_glass_max_C'], 'C'),
            'glass_outer_mean': V(m['T_glass_outer_areaavg_C'], 'C'),
            'glass_outer_max': V(m['T_glass_outer_max_C'], 'C'),
            'hub_mean': V(m['T_hub_areaavg_C'], 'C'), 'hub_max': V(m['T_hub_max_C'], 'C'),
            'nut_mean': V(m['T_nut_areaavg_C'], 'C'), 'nut_max': V(m['T_nut_max_C'], 'C'),
            'cartridge_cap_slotfloor_mean': V(m['T_cap_slotfloor_areaavg_C'], 'C'), 'cartridge_cap_max': V(m['T_cap_max_C'], 'C'),
            'basket_outer_mean': V(m['T_basket_out_areaavg_C'], 'C'), 'tray_mean': V(m['T_tray_areaavg_C'], 'C'), 'tray_max': V(m['T_tray_max_C'], 'C'),
            'rim_silicone_mean': V(m['T_rim_seal_areaavg_C'], 'C'), 'rim_silicone_max': V(m['T_rim_seal_max_C'], 'C'),
            'dome_air_mean': V(m['T_dome_volavg_C'], 'C'),
            'slot_exit_air': V(m['T_slot_exit_air_C'], 'C'),
        },
        'heat': {
            'picked_up_by_air': V(m['Q_air_heat_W'], 'W', 'mdot cp (T_exhaust - 25 C)'),
            'convective_by_wall': {k: V(v, 'W') for k, v in m.get('Q_conv_by_patch_W', {}).items()},
            'radiation_absorbed_by_wall': {k: V(v, 'W') for k, v in m['Q_rad_abs_by_patch_W'].items()},
            'glass_to_room': V(m['Q_glass_to_room_W'], 'W'),
        },
        'fume': {
            'capture': V(m['capture_pct'], '%', 'scalar leaving through the cartridge / emitted'),
            'escape_via_makeup': V(m['escape_makeup_pct'], '%'),
            'escape_via_rim': V(m['escape_seep_pct'], '%'),
            'glass_mean': V(m['s_glass_areaavg'], 'fraction of mixed exhaust concentration'),
            'glass_max': V(m['s_glass_max'], 'fraction of mixed exhaust concentration'),
            'dome_mean': V(m['s_dome_volavg'], 'fraction of mixed exhaust concentration'),
        },
        'humidity_at_0p3_gs': {
            'method': m.get('humidity_method', 'passive scalar added to the vapour mass fraction, capped at 0.9 (pre-review method)'),
            'dome_vapour_massfrac_mean': V(m['vapour_massfrac_dome_mean'], 'kg water / kg gas',
                                           'passive scalar read as a mixing ratio (review fix, no cap); above about 0.3 the passive model is no longer valid (read: the dome fills with steam)'),
            'dome_vapour_mixing_ratio_mean': V(m.get('vapour_mixing_ratio_dome_mean'), 'kg water / kg dry air'),
            'dome_vapour_molefrac_mean': V(m.get('vapour_molefrac_dome_mean'), 'mol water / mol gas'),
            'water_exhaust_can_carry': V(m.get('water_exhaust_can_carry_gs'), 'g/s', 'as vapour, at the (dry-model) exhaust temperature, net of the room humidity'),
            'water_must_condense_inside_lid': V(m.get('water_must_condense_gs'), 'g/s', 'of the 0.3 g/s evaporated; water mass balance at the exhaust temperature'),
            'latent_heat_of_that_condensate': V(m.get('latent_heat_of_condensate_W'), 'W', 'released on the parts where it condenses; not in the (dry) CFD'),
            'dome_RH_mean': V(m['RH_dome_massavg_pct'], '%'),
            'dome_RH_local_max': V(m['RH_dome_max_pct'], '%'),
            'dome_RH_at_mean_state': V(m['RH_dome_at_mean_state_pct'], '%', 'from the mass-mean vapour content at the mean dome temperature'),
            'dome_volume_above_saturation': V(m['dome_volume_above_saturation_pct'], '% of dome volume', 'passive vapour above saturation = would condense (fog)'),
            'dome_dewpoint_mean': V(m['dewpoint_dome_mean_C'], 'C'),
            'dome_dewpoint_local_max': V(m['dewpoint_dome_max_C'], 'C'),
            'cartridge_inlet_RH': V(m['RH_cart_inlet_pct'], '%'),
            'cartridge_inlet_dewpoint': V(m['dewpoint_cart_inlet_C'], 'C'),
            'exhaust_RH': V(m['RH_exhaust_pct'], '%'),
            'condensation_margin_min_by_wall': {k: V(v['min_margin_K'], 'K', 'wall T minus local dew point; < 0 = condensation') for k, v in cm.items()},
        },
        'numerics': {
            'cells': V(m['ncells'], 'cells'), 'iterations': V(m.get('iterations'), 'SIMPLE iterations'),
            'fields': m['fields'],
            'mass_imbalance': V(m['mass_imbalance_pct'], '%'),
            'energy_imbalance': V(m.get('energy_imbalance_pct'), '%'),
            'energy_imbalance_W': V(m.get('energy_imbalance_W'), 'W'),
            'scalar_imbalance': V(m['scalar_imbalance_pct'], '%'),
            'exhaust_T_pk2pk_last600': V(m.get('monitor_T_exhaust_last_pk2pk_K'), 'K'),
            'glass_T_pk2pk_last600': V(m.get('monitor_T_glass_last_pk2pk_K'), 'K'),
            'makeup_flow_pk2pk_last600': V(m.get('monitor_Q_makeup_last_pk2pk_Ls'), 'L/s'),
            'residuals_final_initial': {k: V(v, '-', 'initial residual of the last iteration') for k, v in m['residuals_final'].items()},
            'radiation_last_update': ({'glass_absorbed': V(m['radiation_history'][-1]['Q_glass_abs_W'], 'W'),
                                       'glass_absorbed_unrelaxed': V(m['radiation_history'][-1]['Q_glass_abs_unrelaxed_W'], 'W'),
                                       'max_flux_change': V(m['radiation_history'][-1]['dq_max'], 'W/m2'),
                                       'enclosure_balance': V(m['radiation_history'][-1]['balance_W'], 'W')} if m['radiation_history'] else None),
            'snapshot_last_iteration': {k: V(v, SNAP_UNITS.get(k, '-')) for k, v in m['snapshot_last_iteration'].items()},
        },
    }
    return r


def write_json(cases, ext):
    doc = {
        'title': 'PanHalo V2 final geometry - axisymmetric CFD results',
        'date': '2026-11-23',
        'frame': 'r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up',
        'value_format': 'every number is {"value": x, "unit": u}; null = not computed',
        'scalars': {'fume': 'passive scalar from the pan floor; 1 = the fully mixed exhaust concentration',
                    'water': '0.3 g/s from the pan floor carried like the fume scalar (post-processed, no condensation or latent heat)',
                    'room': '25 C, 50 % RH, 101325 Pa'},
        'model': 'steady RANS k-omega SST, buoyant perfect-gas air, 5-degree axisymmetric wedge, own surface-to-surface radiation, '
                 'pleat pack and under-deck entry loss as porous zones; fields averaged over the last 600 iterations',
        'cases': {},
        'not_run': [],
    }
    for name, label, desc in CASE_LIST:
        m = cases.get(name)
        if m is None:
            doc['not_run'].append(dict(name=name, label=label, description=desc))
            continue
        r = case_record(m)
        r['description'] = desc
        r['label'] = label
        doc['cases'][name] = r
    if ext is not None:
        doc['exterior'] = {
            'description': 'room air above the lid at Medium: exhaust reveal jet (r 61.5, z +19..+24, 15 deg up) and the make-up inlet gap (r 61.5, z +3.7..+9.5) as a sink; warm glass, hot pan outer wall, buoyancy, open room',
            'exhaust_drawn_back_into_inlet': V(ext['recirc_pct_of_exhaust'], '% of the exhaust mass flow'),
            'exhaust_fraction_in_makeup_air': V(ext['makeup_exhaust_fraction_pct'], '% of the make-up air'),
            'makeup_air_temperature': V(ext['T_makeup_C'], 'C'),
            'makeup_air_temperature_rise': V(ext['dT_makeup_K'], 'K'),
            'makeup_air_local_max': V(ext['T_makeup_max_C'], 'C'),
            'rise_explained_by_recirculation': V(ext['dT_makeup_from_recirc_K'], 'K'),
            'exhaust_temperature_used': V(ext['T_exhaust_C'], 'C'),
            'cells': V(ext['ncells'], 'cells'), 'fields': ext['fields'],
            'mass_imbalance': V(ext['mass_imbalance_gs'], 'g/s'),
            'tracer_pk2pk_last600': V(ext.get('monitor_s_makeup_last_pk2pk'), 'fraction'),
            'T_makeup_pk2pk_last600': V(ext.get('monitor_T_makeup_last_pk2pk_K'), 'K'),
            'tracer_imbalance': V(ext.get('tracer_imbalance_pct'), '%'),
            'inlet_gap_static_gauge': V(ext.get('p_gap_static_gauge_Pa'), 'Pa'),
            'max_speed_in_room_domain': V(ext.get('max_speed_ms'), 'm/s'),
            'residuals_final_initial': {k: V(v, '-', 'initial residual of the last iteration') for k, v in ext['residuals_final'].items()},
            'sink_boundary_condition': 'flowRateOutletVelocity (review fix; pre-review flowRateInletVelocity with negative flow, see review notes)',
        }
        variants = {}
        for nm, lab in (('_prereview_final_ext', 'pre-review sink boundary condition (flowRateInletVelocity): superseded'),
                        ('_review_final_ext_lowgap', 'review sensitivity: make-up opening extended down to the glass top'),
                        ('_review_final_ext_hot', 'review check: exhaust imposed at 70 C (a working air-wash)')):
            v = load(nm)
            if v is None:
                continue
            variants[nm] = {'description': lab,
                            'exhaust_temperature_used': V(v['T_exhaust_C'], 'C'),
                            'exhaust_drawn_back_into_inlet': V(v['recirc_pct_of_exhaust'], '% of the exhaust mass flow'),
                            'exhaust_fraction_in_makeup_air': V(v['makeup_exhaust_fraction_pct'], '% of the make-up air'),
                            'makeup_air_temperature': V(v['T_makeup_C'], 'C'),
                            'rise_explained_by_recirculation': V(v['dT_makeup_from_recirc_K'], 'K'),
                            'max_speed_in_room_domain': V(v.get('max_speed_ms'), 'm/s')}
        doc['exterior']['variants'] = variants
        b = cases.get('final_Q4')
        if b is not None:
            ce = coupled_estimate(b, ext, load('_review_final_ext_hot'), load('_review_final_Q4_makeup70'))
            doc['exterior']['closed_loop_estimate'] = {
                'note': 'closed loop of lid + own recirculation in still air (review): exterior shares interpolated between the 32 C and 70 C '
                        'exhaust runs, interior heat pick-up between the 25 C and 70 C make-up runs, linear extrapolation beyond; '
                        'order of magnitude only, not a coupled CFD run',
                'interior_with_70C_makeup': ({'exhaust': V(load('_review_final_Q4_makeup70')['T_exhaust_massavg_C'], 'C'),
                                              'glass_inner_mean': V(load('_review_final_Q4_makeup70')['T_glass_areaavg_C'], 'C'),
                                              'glass_inner_max': V(load('_review_final_Q4_makeup70')['T_glass_max_C'], 'C'),
                                              'dome_air_mean': V(load('_review_final_Q4_makeup70')['T_dome_volavg_C'], 'C'),
                                              'dome_mean_gauge': V(load('_review_final_Q4_makeup70')['p_dome_volavg_Pa'], 'Pa'),
                                              'short_circuit': V(load('_review_final_Q4_makeup70')['short_circuit_pct'], '%'),
                                              'case': '_review_final_Q4_makeup70'} if load('_review_final_Q4_makeup70') else None),
                'loop_gain_1_over_1_minus_f': V(ce['gain'], '-'),
                'exhaust_share_at_fixed_point': V(100.0 * ce['f'], '%'),
                'makeup_air_temperature': V(ce['T_makeup'], 'C'),
                'exhaust_temperature': V(ce['T_exhaust'], 'C'),
                'exhaust_dewpoint': V(ce['dew_exhaust'], 'C'),
                'beyond_computed_range': ce['extrapolated']}
    else:
        doc['not_run'].append(dict(name='final_ext', label='Exterior', description='room air above the lid'))
    bad = check_units(doc)
    if bad:
        raise RuntimeError('numbers without units in final_results.json: %s' % bad[:10])
    with open(os.path.join(OUT, 'final_results.json'), 'w') as fh:
        json.dump(doc, fh, indent=1)
    return doc


# ----------------------------------------------------------------------------------------------------
# streamlines
# ----------------------------------------------------------------------------------------------------
class Field2D(object):
    """Mean meridional velocity interpolated linearly on the mesh triangulation (node values)."""

    def __init__(self, case, p):
        import matplotlib.tri as mtri
        import phplot
        c = phpost.Case(case, p, mean=True)
        t = c.t
        self.c, self.t = c, t
        Uc = c.cell('U')
        nn = len(t.rz)
        acc = np.zeros((nn, 2))
        wsum = np.zeros(nn)
        for i, cl in enumerate(t.cells):
            cl = cl[cl >= 0]
            acc[cl] += t.c_area[i] * Uc[i, [0, 2]]
            wsum[cl] += t.c_area[i]
        un = acc / wsum[:, None]
        # no-slip nodes on walls
        wall = np.zeros(nn, bool)
        for nm in t.patch_order:
            if nm in ('front', 'back'):
                continue
            if t.patches[nm][0] == 'wall':
                wall[np.unique(t.f_edge[t.patch_slice(nm)].ravel())] = True
        un[wall] = 0.0
        self.tri = phplot._triangulation(t)
        self.fr = mtri.LinearTriInterpolator(self.tri, un[:, 0])
        self.fz = mtri.LinearTriInterpolator(self.tri, un[:, 1])

    def __call__(self, r, z):
        a, b = self.fr(r, z), self.fz(r, z)
        if np.ma.is_masked(a) or np.ma.is_masked(b):
            return None
        return np.array([float(a), float(b)])


def trace(F, p, r0, z0, ds=0.4, max_len=4000.0, max_time=12.0, max_loops=2):
    """RK4 along the mean velocity, step of ds mm in space. Stops in the clean core outlet, outside the
    domain, at stagnation, or after max_time seconds of travel."""
    pts, spd = [(r0, z0)], []
    x = np.array([r0, z0], float)
    tt = 0.0
    L = 0.0
    u = F(*x)
    if u is None:
        return None
    spd.append(float(np.hypot(*u)))
    ang0 = None
    turns = 0.0
    reason = 'max_time'
    while L < max_len and tt < max_time:
        def vel(y):
            v = F(*y)
            return None if v is None else v
        k1 = vel(x)
        if k1 is None or np.hypot(*k1) < 1e-4:
            reason = 'stagnation' if k1 is not None else 'boundary'
            break
        dx = None
        for frac in (1.0, 0.5, 0.25, 0.125, 0.0625):      # halve the step near walls / sharp corners
            h = frac * ds / np.hypot(*k1) * 1e-3          # s  (velocity m/s, positions mm)
            k2 = vel(x + 0.5 * h * k1 * 1e3)
            k3 = vel(x + 0.5 * h * k2 * 1e3) if k2 is not None else None
            k4 = vel(x + h * k3 * 1e3) if k3 is not None else None
            if k4 is not None and F(*(x + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0 * 1e3)) is not None:
                dx = h * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0 * 1e3
                break
        if dx is None:
            reason = 'boundary'
            break
        x = x + dx
        tt += h
        L += float(np.hypot(*dx))
        u = F(*x)
        if u is None:
            reason = 'boundary'
            break
        pts.append((float(x[0]), float(x[1])))
        spd.append(float(np.hypot(*u)))
        # loop counter (direction of travel)
        a = math.atan2(dx[1], dx[0])
        if ang0 is not None:
            da = (a - ang0 + math.pi) % (2 * math.pi) - math.pi
            turns += da / (2 * math.pi)
        ang0 = a
        if abs(turns) > max_loops + 0.25:
            reason = 'recirculating'
            break
        if x[0] < p['pack_ri'] and x[1] > p['pack_top'] - 0.6:
            reason = 'outlet'
            break
    return dict(points=np.array(pts), speed=np.array(spd), time=tt, length=L, end=reason, turns=turns)


def resample(sl, nmax=120):
    P, S = sl['points'], sl['speed']
    if len(P) < 2:
        return P, S
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    n = min(nmax, len(P))
    s = np.linspace(0, d[-1], n)
    return np.column_stack([np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])]), np.interp(s, d, S)


def streamlines(name='final_Q4', n_makeup=15, n_fume=15):
    case = os.path.join(CASES, name)
    p = phgeom.params(**json.load(open(os.path.join(case, 'params.json'))))
    F = Field2D(case, p)
    t = F.t
    d = phgeom.final_derived(p)
    out = []
    # make-up seeds: equal shares of the inlet mass flow across the hub annulus
    phi = F.c.lat('phi')
    sl_ = t.patch_slice('makeup_inlet')
    rr = t.f_rc[sl_] * 1e3
    o = np.argsort(rr)
    cum = np.concatenate([[0], np.cumsum(-phi[sl_][o])])
    edges = np.concatenate([[p['ann_ri']], 0.5 * (rr[o][1:] + rr[o][:-1]), [p['ann_ro']]])
    for k in range(n_makeup):
        q = (k + 0.5) / n_makeup * cum[-1]
        r0 = float(np.interp(q, cum, edges))
        res = trace(F, p, r0, p['ann_top'] - 0.3, max_time=10.0)
        if res is None:
            continue
        P, S = resample(res)
        out.append(dict(kind='makeup', seed_mass_fraction=round((k + 0.5) / n_makeup, 4), end=res['end'],
                        travel_time_s=round(res['time'], 3), points=[[round(a, 2), round(b, 2)] for a, b in P],
                        speed_m_s=[round(float(v), 4) for v in S]))
    # fume seeds: 1.5 mm above the pan floor
    for k in range(n_fume):
        r0 = 5.0 + (p['R_floor'] - 10.0) * k / (n_fume - 1)
        res = trace(F, p, r0, d['z_floor'] + 1.5, max_time=12.0, max_loops=2)
        if res is None:
            continue
        P, S = resample(res)
        out.append(dict(kind='fume', seed_r_mm=round(r0, 2), end=res['end'], travel_time_s=round(res['time'], 3),
                        points=[[round(a, 2), round(b, 2)] for a, b in P], speed_m_s=[round(float(v), 4) for v in S]))
    meta = dict(case=name, frame='r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up',
                field='iteration-averaged mean velocity (meridional components; no swirl in this axisymmetric model)',
                method='RK4 along the mean velocity (linear interpolation on the mesh, no-slip walls), 0.4 mm steps, resampled by arc length to <= 120 points',
                seeds='make-up: hub annulus inlet (z +3.4), equal shares of its mass flow; fume: 1.5 mm above the pan floor, r 5..120 mm',
                end_codes=dict(outlet='reached the clean core at the top of the pleat pack (captured)', recirculating='circled more than twice in a closed mean-flow cell (mean flow alone does not carry it out; turbulent mixing does)',
                               max_time='travel time limit reached', boundary='left the interpolation domain at a wall', stagnation='mean velocity below 0.1 mm/s'),
                count=dict(makeup=sum(1 for s in out if s['kind'] == 'makeup'), fume=sum(1 for s in out if s['kind'] == 'fume')))
    with open(os.path.join(OUT, 'streamlines_medium.json'), 'w') as fh:
        json.dump(dict(meta=meta, streamlines=out), fh, separators=(',', ':'))
    return out


# ----------------------------------------------------------------------------------------------------
# figures
# ----------------------------------------------------------------------------------------------------
def figures(name='final_Q4', lines=None):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.colors import LogNorm, Normalize
    from matplotlib.patches import Polygon
    import phplot
    case = os.path.join(CASES, name)
    p = phgeom.params(**json.load(open(os.path.join(case, 'params.json'))))
    c = phpost.Case(case, p, mean=True)
    t = c.t
    polys = phplot._polys(t)
    U = np.linalg.norm(c.cell('U'), axis=1)
    T = c.cell('T') - 273.15
    s = c.cell('s')
    sol = phgeom.final_solids(p)
    d = phgeom.final_derived(p)
    INK, MUT, SOLID = '#1d1d1b', '#6b6a66', '#d9d8d2'
    xl, yl = (0.0, 172.0), (d['z_floor'] - 8.0, 10.0)

    def base(values, cmap, norm, label, fname, ticks=None, fmt=None, extra=None):
        fig = plt.figure(figsize=(12.0, 12.0 * (yl[1] - yl[0]) / (xl[1] - xl[0]) * 0.86 + 0.7), dpi=150)
        ax = fig.add_axes([0.055, 0.08, 0.80, 0.90])
        pc = PolyCollection(polys, array=values, cmap=cmap, norm=norm, edgecolors='face', linewidths=0.15)
        ax.add_collection(pc)
        for k, v in sol.items():
            for pg in (v if isinstance(v[0][0], (list, tuple)) else [v]):
                if k == 'pack':      # porous pleat pack: fluid in the model, drawn as an outline only
                    ax.add_patch(Polygon(np.array(pg, float), closed=True, facecolor='none', edgecolor=INK, linewidth=0.7,
                                         linestyle=(0, (2, 1.5)), zorder=6))
                else:
                    ax.add_patch(Polygon(np.array(pg, float), closed=True, facecolor=SOLID, edgecolor=INK, linewidth=0.9, zorder=6))
        # puck outline above the glass (context, not part of the domain)
        ax.add_patch(Polygon(np.array([(0, 3.7), (61.5, 3.7), (61.5, 27.0), (25.0, 27.0), (25.0, 32.0), (0, 32.0)]), closed=True,
                             facecolor='none', edgecolor=MUT, linewidth=0.8, linestyle=(0, (3, 2)), zorder=6))
        if extra:
            extra(ax)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect('equal')
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
        ax.set_xlabel('r (mm)', color=MUT)
        ax.set_ylabel('z (mm)', color=MUT)
        ax.tick_params(colors=MUT, labelsize=9)
        cax = fig.add_axes([0.875, 0.25, 0.018, 0.55])
        cb = fig.colorbar(pc, cax=cax, ticks=ticks)
        cb.set_label(label, color=INK)
        cb.outline.set_visible(False)
        cb.ax.tick_params(colors=MUT, labelsize=9)
        if fmt:
            cb.ax.set_yticklabels([fmt(x) for x in ticks])
        fig.savefig(os.path.join(OUT, fname), dpi=150, facecolor='white')
        plt.close(fig)

    def draw_lines(ax):
        if not lines:
            return
        for sl in lines:
            P = np.array(sl['points'])
            col = 'white' if sl['kind'] == 'makeup' else '#ffb000'
            ax.plot(P[:, 0], P[:, 1], color=col, lw=0.8, alpha=0.9, zorder=5)
            if len(P) > 12:
                i = len(P) // 3
                ax.annotate('', xy=P[i + 1], xytext=P[i], arrowprops=dict(arrowstyle='-|>', color=col, lw=0.8, mutation_scale=9), zorder=5)
    vmax = float(np.ceil(np.percentile(U, 99.8) * 2) / 2)
    base(U, 'viridis', Normalize(0, vmax), 'speed (m/s); white: make-up air paths, amber: fume paths', 'medium_velocity.png',
         ticks=list(np.arange(0, vmax + 1e-9, 0.5)), extra=draw_lines)
    tmax = float(np.ceil(np.percentile(T, 99.9) / 10) * 10)
    base(T, 'inferno', Normalize(25, max(tmax, 120)), 'gas temperature (°C)', 'medium_temperature.png',
         ticks=[25, 50, 75, 100, 125, 150, 175, 200, 225][:int((max(tmax, 120) - 25) // 25) + 1])
    base(np.clip(s, 1e-3, None), 'magma', LogNorm(1e-2, 100), 'fume concentration (1 = fully mixed exhaust)', 'medium_fume.png',
         ticks=[0.01, 0.1, 1, 10, 100], fmt=lambda x: ('%g' % x))


# ----------------------------------------------------------------------------------------------------
# markdown
# ----------------------------------------------------------------------------------------------------
def _v(x, nd=1):
    if isinstance(x, dict):
        x = x.get('value')
    if x is None:
        return 'n/a'
    if isinstance(x, list):
        return ' / '.join(_v(y, nd) for y in x)
    out = ('%.' + str(nd) + 'f') % x
    return out[1:] if out.startswith('-') and float(out) == 0.0 else out


def write_md(doc):
    C = doc['cases']
    L = []
    w = L.append
    w('# PanHalo V2 final geometry: CFD results')
    w('')
    w('Generated by `final_report.py` from `cases/final_*/metrics.json` (%s). Frame: r, z in mm, z = 0 at the glass top at the hole edge. '
      'Steady RANS (k-omega SST), buoyant air, surface radiation, axisymmetric. Fields are averages over the last 600 iterations. '
      'Fume and water are passive scalars from the pan floor; fume 1 = the fully mixed exhaust concentration. Room 25 C, 50 %% RH.' % doc['date'])
    w('')
    names = [n for n, _, _ in CASE_LIST if n in C]
    w('**Geometry status.** These runs use `docs/V2_lead_decisions.md` section 8 (the binding geometry when this work started). Section 9 of that file, added while the runs were in progress, replaces the radial pleat pack with a flat mini-pleat disc and also changes the dome side: cap cone to r 74 at z -17.5 (exit about 4 mm), cap skirt down to about z -21, basket 148 mm with the perforated band at z -22.5 to -34. That layout was **not** run. Its band starts about 5 mm below the slot exit, behind a short skirt. The variants run here with the band further from the exit (10 mm lip; lip plus band from z -26) still short-circuit completely. That suggests, but does not prove, that the section-9 layout will too. The section-9 remark that the dome-side flow is the same should not be relied on for the short-circuit question; it needs its own run.')
    w('')
    if 'final_Q4' in C:
        b = C['final_Q4']
        w('## Answers to the founder\'s questions (Medium, 4 L/s, 230 C pan, seated rim)')
        w('')
        f = b['flow']
        w('**Where does the air under the lid come from?** %s L/s of room air enters through the gap at the foot of the puck, runs down the '
          'hub annulus and leaves the slot under the glass at r 72 (%s m/s on average, %s m/s peak). Only %s L/s (%s %%) seeps in at the '
          'seated rim. The dome holds %s litres; if the through-flow swept it, the air would be replaced every %s s.'
          % (_v(f['makeup_airwash'], 2), _v(f['slot_exit_velocity_bulk'], 2), _v(f['slot_exit_velocity_peak'], 2), _v(f['rim_seepage'], 2),
             _v(f['seepage_share'], 1), _v(f['dome_volume'], 1), _v(f['air_change_time_nominal'], 2)))
        w('')
        sc = f['short_circuit']['value']
        if sc is not None and sc > 50:
            w('**In this geometry it does not sweep the dome.** %s %% of the make-up air (by mass, mean-flow paths) turns straight down into the basket '
              'band, which starts 0.7 mm below the slot exit floor, without getting beyond r 90 mm; %s %% never gets beyond r 120 mm and %s %% '
              'gets below the tray. The jet stays on the glass only to r %s mm. The dome air is renewed only by turbulent mixing at the edge of '
              'this short-circuit stream: judged by the fume it carries, the dome is flushed by about %s L/s, so its air is replaced about every '
              '%s s instead of %s s. This is the main open risk named in the lead decisions, and this model confirms it. See the fix study below.'
              % (_v(sc, 0), _v(f['makeup_reach_below_r120'], 0), _v(f['makeup_reaching_below_tray'], 0), _v(f['walljet_attached_to_r'], 0),
                 _v(f['effective_dome_flushing_flow'], 2), _v(f['air_change_time_effective'], 0), _v(f['air_change_time_nominal'], 2)))
        elif sc is not None:
            w('**Does it sweep the dome?** %s %% of the make-up air (by mass, mean-flow paths) short-circuits into the band without getting beyond '
              'r 90 mm; the wall jet stays on the glass to r %s mm. Judged by the fume it carries, the dome is flushed by about %s L/s '
              '(air replaced about every %s s).' % (_v(sc, 0), _v(f['walljet_attached_to_r'], 0), _v(f['effective_dome_flushing_flow'], 2),
                                                   _v(f['air_change_time_effective'], 1)))
        w('')
        p_ = b['pressure']
        w('**Does the dome stay under suction?** Yes. The mean gauge pressure of the dome air is %s Pa; the least negative point on the glass '
          'is %s Pa and on the silicone rim %s Pa. Every opening flows inward (backflow %s L/s), and all of the fume leaves through the cartridge '
          '(%s %% of the emission, fume balance error %s %%; escape through the openings below %s %%). The suction comes from the make-up path '
          'loss, so it does not depend on whether the air-wash sweeps the dome.%s'
          % (_v(p_['dome_mean_gauge'], 1), _v(p_['glass_least_negative_gauge'], 1), _v(p_['rim_least_negative_gauge'], 1),
             _v(f['backflow_at_openings'], 3), _v(b['fume']['capture'], 1), _v(b['numerics']['scalar_imbalance'], 2),
             '0.001' if max(abs(b['fume']['escape_via_makeup']['value']), abs(b['fume']['escape_via_rim']['value'])) < 1e-3 else _v(max(b['fume']['escape_via_makeup']['value'], b['fume']['escape_via_rim']['value']), 3),
             ''.join([' Other cases (dome mean / least negative point on glass or rim): '] +
                     ['; '.join('%s %s / %s Pa' % (C[n]['label'], _v(C[n]['pressure']['dome_mean_gauge'], 1),
                                                   _v(C[n]['pressure']['glass_or_rim_least_negative_gauge'], 1))
                                for n in ('final_Q3', 'final_Q6', 'final_Q4_leaky', 'final_Q4_pan260') if n in C)] + ['.'])
             if any(n in C for n in ('final_Q3', 'final_Q6', 'final_Q4_leaky', 'final_Q4_pan260')) else ''))
        w('')
        h = b['humidity_at_0p3_gs']
        tt = b['temperature']
        cmw = h['condensation_margin_min_by_wall']
        w('**Does steam build up?** With 0.3 g/s of water from the pan, the dome air carries on average %s times the vapour concentration of the '
          'exhaust: dew point %s C. Because the dome air is also hot (%s C mean), its mean relative humidity is %s %%, but %s %% of the dome volume '
          'is above saturation and the most humid spot reaches %s %% RH. Condensation margin (wall temperature minus the dew point of the gas next '
          'to it, lowest point on each part): glass %s K, silicone rim %s K, cartridge cap %s K, basket %s K, hub %s K, nut %s K. Negative means water '
          'condenses there (the model carries the vapour passively, without condensation). The gas entering the cartridge is at %s %% RH '
          '(dew point %s C at %s C).'
          % (_v(b['fume']['dome_mean'], 1), _v(h['dome_dewpoint_mean'], 0), _v(tt['dome_air_mean'], 0), _v(h['dome_RH_mean'], 0),
             _v(h['dome_volume_above_saturation'], 1), _v(h['dome_RH_local_max'], 0), _v(cmw['glass'], 0), _v(cmw['rim_seal'], 0),
             _v(cmw['cap'], 0), _v(cmw['basket_out'], 0), _v(cmw['hub'], 0), _v(cmw['nut'], 0),
             _v(h['cartridge_inlet_RH'], 0), _v(h['cartridge_inlet_dewpoint'], 0), _v(tt['cartridge_inlet_massavg'], 0)))
        yv = h['dome_vapour_massfrac_mean']['value']
        if yv is not None and yv > 0.3:
            w('Read the dome humidity numbers as qualitative: the passive vapour in the dome reaches a mean mass fraction of %s (mole fraction %s), '
              'far beyond what a passive scalar can represent. The real level would be set by condensation on the cool parts, by the volume and '
              'buoyancy of the steam and by its latent heat, none of which is modelled. The plain answer is yes: in this geometry the dome air is '
              'mostly steam (dew point about %s C). Food in it would steam rather than sear, water condenses on the glass next to the hub and on the '
              'basket, and the mixed gas entering the cartridge is supersaturated (it is cool, because the fresh air bypasses the dome), so the '
              'pleat pack would get wet.' % (_v(yv, 2), _v(h['dome_vapour_molefrac_mean'], 2), _v(h['dome_dewpoint_mean'], 0)))
        wc = h.get('water_must_condense_inside_lid', {}).get('value')
        if wc is not None and wc > 0.005:
            w('Water mass balance (independent of the dome details): the exhaust flow can carry %s g/s of the 0.3 g/s as vapour at %s C, so about '
              '%s g/s (%s %%) has to condense inside the lid (glass, basket, pleat pack) and drain or soak in. That condensate gives up about %s W '
              'of latent heat where it lands, several times the %s W the dry model carries out in the air: the real parts would run hotter than '
              'this dry model shows.' % (_v(h['water_exhaust_can_carry'], 2), _v(tt['exhaust_massavg'], 0), _v(wc, 2), _v(100.0 * wc / 0.3, 0),
                                         _v(h['latent_heat_of_that_condensate'], 0), _v(b['heat']['picked_up_by_air'], 0)))
        w('')
        w('**How hot does the exhaust get?** With room air (25 C) at the inlet, the gas leaving the pleat pack towards the carbon and fan is %s C '
          'on average (the gas entering the pack peaks locally at %s C); the air carries away %s W. The glass inner surface averages %s C '
          '(maximum %s C; outer surface maximum %s C); the dome air averages %s C.'
          % (_v(tt['exhaust_massavg'], 1), _v(tt['cartridge_inlet_local_max'], 0), _v(b['heat']['picked_up_by_air'], 0), _v(tt['glass_inner_mean'], 1),
             _v(tt['glass_inner_max'], 1), _v(tt['glass_outer_max'], 1), _v(tt['dome_air_mean'], 0)))
        if sc is not None and sc > 50:
            w('A cool exhaust is a symptom of the short-circuit here, not a benefit: the fresh air bypasses the hot dome, so the heat leaves '
              'through the glass and rim instead. The exhaust is only about %s K warmer than whatever air enters the inlet gap, and in still '
              'air that is mostly the lid\'s own exhaust (next answer), so the 25 C-inlet figure is a lower bound. (The local maximum at the '
              'outlet face, %s C, sits in a boundary-condition artefact of the model outlet and is not quoted; see the review notes.)'
              % (_v(tt['exhaust_massavg']['value'] - 25.0, 0), _v(tt['exhaust_local_max'], 0)))
        w('')
        if 'exterior' in doc:
            e = doc['exterior']
            w('**Does the exhaust come back in?** In the room-air model above the lid, %s %% of the exhaust leaving the reveal is drawn back into '
              'the inlet gap; the make-up air is %s C, %s K above the room (local maximum %s C).'
              % (_v(e['exhaust_drawn_back_into_inlet'], 1), _v(e['makeup_air_temperature'], 1), _v(e['makeup_air_temperature_rise'], 1),
                 _v(e['makeup_air_local_max'], 1)))
            fr = e['exhaust_fraction_in_makeup_air']['value']
            if fr is not None and fr > 20:
                w('So about %s %% of the "fresh" make-up air is the lid\'s own exhaust: the 15-degree jet from the reveal curls down into a '
                  'trapped vortex beside the puck and the inlet gap, 10 mm below the reveal, draws from that vortex. The recirculated air has '
                  'passed the filter and carbon, so this does not release fumes to the room by itself, but it returns heat and all of its '
                  'water vapour to the dome and leaves little dilution with room air. Of the %s K rise, %s K comes from the recirculated '
                  'exhaust; the rest is room air warmed by the hot glass and pan.' % (_v(fr, 0), _v(e['makeup_air_temperature_rise'], 1),
                                                                                       _v(e['rise_explained_by_recirculation'], 1)))
                hv = e.get('variants', {}).get('_review_final_ext_hot')
                ce = e.get('closed_loop_estimate')
                txt = ('These are one-way numbers: the exterior case was fed the %s C exhaust of the interior case, and the interior cases breathe '
                       '25 C room air. ' % _v(e['exhaust_temperature_used'], 1))
                if hv:
                    txt += ('A hotter jet does not break the loop: with the exhaust imposed at %s C the exhaust share of the make-up air is still '
                            '%s %% and the make-up air is %s C. ' % (_v(hv['exhaust_temperature_used'], 0), _v(hv['exhaust_fraction_in_makeup_air'], 1),
                                                                    _v(hv['makeup_air_temperature'], 1)))
                if ce and ce['makeup_air_temperature']['value'] is not None:
                    txt += ('Because almost all of the make-up air is exhaust, whatever heat and water the lid adds comes back about %s times; '
                            'closing the loop with the review runs gives make-up air of roughly %s C and an exhaust of roughly %s C in still air%s. '
                            'That figure is an order of magnitude only (it is very sensitive to the recirculated share, which comes from an '
                            'axisymmetric, draught-free model), but the direction is robust: as drawn, the reveal must be moved away from, or '
                            'shielded from, the inlet gap. Measure the inlet-gap temperature on the Rev A mule early.'
                            % (_v(ce['loop_gain_1_over_1_minus_f'], 0), _v(ce['makeup_air_temperature'], 0), _v(ce['exhaust_temperature'], 0),
                               ' (extrapolated beyond the runs)' if ce.get('beyond_computed_range') else ''))
                w(txt)
            w('')
        fixes = [n for n in ('final_Q4_lip', 'final_Q4_lipband', 'final_Q4_band205') if n in C]
        if fixes:
            w('## Fix study (Medium, 230 C pan)')
            w('')
            row_ = lambda cells: w('| ' + ' | '.join(cells) + ' |')
            row_(['Case', 'Short-circuit (%)', 'Make-up beyond r 120 (%)', 'Make-up below the tray (%)', 'Jet attached to r (mm)',
                  'Dome flushing flow (L/s)', 'Effective air change (s)', 'Dome air mean (C)', 'Glass in mean / max (C)', 'Exhaust (C)',
                  'Dome dew point (C)', 'Dome volume above saturation (%)', 'Min glass condensation margin (K)', 'Dome p (Pa)', 'Room to core dp (Pa)'])
            row_(['---'] * 15)
            for n in ['final_Q4'] + fixes:
                r = C[n]
                f_, t_, h_ = r['flow'], r['temperature'], r['humidity_at_0p3_gs']
                row_([r['label'], _v(f_['short_circuit'], 0), _v(100.0 - f_['makeup_reach_below_r120']['value'], 0), _v(f_['makeup_reaching_below_tray'], 0),
                      _v(f_['walljet_attached_to_r'], 0), _v(f_['effective_dome_flushing_flow'], 2), _v(f_['air_change_time_effective'], 1),
                      _v(t_['dome_air_mean'], 0), _v(t_['glass_inner_mean']) + ' / ' + _v(t_['glass_inner_max']), _v(t_['exhaust_massavg']),
                      _v(h_['dome_dewpoint_mean'], 0), _v(h_['dome_volume_above_saturation'], 1), _v(h_['condensation_margin_min_by_wall']['glass'], 0),
                      _v(r['pressure']['dome_mean_gauge'], 1), _v(r['pressure']['room_to_clean_core_static'], 1)])
            w('')
            ok = [n for n in fixes if C[n]['flow']['short_circuit']['value'] is not None and C[n]['flow']['short_circuit']['value'] < 50]
            if ok:
                w('**Fix found in this model:** %s. Short-circuit %s %%.' % (', '.join(C[n]['label'] for n in ok),
                                                                          ', '.join(_v(C[n]['flow']['short_circuit'], 0) for n in ok)))
            else:
                w('**No tested variant removes the short-circuit.** Extending the cap lip moves the jet exit outward and improves the dome flushing, '
                  'but the jet still curls back into the band. The band draws %s L/s right beside a %s m/s, 4.5 mm jet; the jet cannot hold on '
                  'to the glass against that sink. The remedy has to separate the two: put a deflector flange or shroud between the slot exit and '
                  'the band so that dome air enters the band from below (as in the provisional geometry, which showed no short-circuit), or move '
                  'the dirty-air entry to the lower basket or its underside, or make the jet much faster. Each needs a CFD run like these, and a '
                  'smoke test on the Rev A mule, before the basket and cartridge cap are frozen.'
                  % (_v(b['flow']['makeup_airwash'], 1), _v(b['flow']['slot_exit_velocity_bulk'], 1)))
            w('')
    # ---- tables
    def row(cells):
        w('| ' + ' | '.join(cells) + ' |')
    w('## Case results')
    w('')
    row(['Case', 'Q (L/s)', 'Dome p mean (Pa)', 'Least neg. glass / rim (Pa)', 'Make-up / seepage (L/s)', 'Rim inflow u mean / min (m/s)',
         'Slot exit u bulk / peak (m/s)', 'Jet attached to r (mm)', 'Short-circuit (%)', 'Make-up beyond r 120 (%)', 'Room to core dp (Pa)'])
    row(['---'] * 11)
    for n in names:
        r = C[n]
        f, p_ = r['flow'], r['pressure']
        row([r['label'], _v(r['operating_point']['Q_exhaust'], 1), _v(p_['dome_mean_gauge'], 1),
             _v(p_['glass_least_negative_gauge'], 1) + ' / ' + _v(p_['rim_least_negative_gauge'], 1),
             _v(f['makeup_airwash'], 2) + ' / ' + _v(f['rim_seepage'], 3), _v(f['rim_inward_velocity_mean'], 2) + ' / ' + _v(f['rim_inward_velocity_min'], 2),
             _v(f['slot_exit_velocity_bulk'], 2) + ' / ' + _v(f['slot_exit_velocity_peak'], 2), _v(f['walljet_attached_to_r'], 0),
             _v(f['short_circuit'], 0), _v(100.0 - f['makeup_reach_below_r120']['value'], 0), _v(p_['room_to_clean_core_static'], 1)])
    w('')
    row(['Case', 'Cartridge inlet mean / max (C)', 'Exhaust mean / outlet-face max* (C)', 'Glass in mean / max (C)', 'Glass out max (C)', 'Hub / nut / cap mean (C)',
         'Tray mean (C)', 'Rim silicone max (C)', 'Heat to air (W)', 'Dome air mean (C)'])
    row(['---'] * 10)
    for n in names:
        r = C[n]
        t_ = r['temperature']
        row([r['label'], _v(t_['cartridge_inlet_massavg']) + ' / ' + _v(t_['cartridge_inlet_local_max']), _v(t_['exhaust_massavg']) + ' / ' + _v(t_['exhaust_local_max']),
             _v(t_['glass_inner_mean']) + ' / ' + _v(t_['glass_inner_max']), _v(t_['glass_outer_max']),
             _v(t_['hub_mean']) + ' / ' + _v(t_['nut_mean']) + ' / ' + _v(t_['cartridge_cap_slotfloor_mean']), _v(t_['tray_mean']),
             _v(t_['rim_silicone_max']), _v(r['heat']['picked_up_by_air'], 0), _v(t_['dome_air_mean'])])
    w('')
    w('\\* The outlet-face maximum sits in a boundary-condition artefact of the model outlet (review notes) and is not a usable result; the '
      'means and the cartridge-inlet values are not affected. All cases breathe 25 C room air at the inlet (see the exterior answer).')
    w('')
    row(['Case', 'Capture (%)', 'Fume on glass mean / max', 'Fume dome mean', 'Dome RH mean / max (%)', 'Dome dew point mean (C)',
         'Cartridge inlet RH (%) / dew pt (C)', 'Min condensation margin glass / rim / cap / basket (K)', 'Air change (s, nominal / hot)'])
    row(['---'] * 9)
    for n in names:
        r = C[n]
        h = r['humidity_at_0p3_gs']
        cm = h['condensation_margin_min_by_wall']
        row([r['label'], _v(r['fume']['capture'], 1), _v(r['fume']['glass_mean'], 2) + ' / ' + _v(r['fume']['glass_max'], 2), _v(r['fume']['dome_mean'], 2),
             _v(h['dome_RH_mean'], 0) + ' / ' + _v(h['dome_RH_local_max'], 0), _v(h['dome_dewpoint_mean'], 0),
             _v(h['cartridge_inlet_RH'], 0) + ' / ' + _v(h['cartridge_inlet_dewpoint'], 0),
             ' / '.join(_v(cm.get(k), 0) for k in ('glass', 'rim_seal', 'cap', 'basket_out')),
             _v(r['flow']['air_change_time_nominal'], 2) + ' / ' + _v(r['flow']['air_change_time_hot'], 2)])
    w('')
    w('## Convergence and balances')
    w('')
    row(['Case', 'Cells', 'Iterations', 'Mass imbalance (%)', 'Energy imbalance (% / W)', 'Fume imbalance (%)', 'Exhaust T pk-pk, last 600 it (K)',
         'Glass T pk-pk (K)', 'Make-up flow pk-pk (L/s)', 'Final initial residuals U / h / p_rgh'])
    row(['---'] * 10)
    for n in names:
        r = C[n]['numerics']
        rf = r['residuals_final_initial']
        row([C[n]['label'], str(r['cells']['value']), str(r['iterations']['value']), _v(r['mass_imbalance'], 4), _v(r['energy_imbalance'], 2) + ' / ' + _v(r['energy_imbalance_W'], 2),
             _v(r['scalar_imbalance'], 2), _v(r['exhaust_T_pk2pk_last600'], 3), _v(r['glass_T_pk2pk_last600'], 3),
             '%.1e' % r['makeup_flow_pk2pk_last600']['value'] if r['makeup_flow_pk2pk_last600']['value'] is not None else 'n/a',
             '%.1e / %.1e / %.1e' % tuple(rf[k]['value'] if k in rf else float('nan') for k in ('Ux', 'h', 'p_rgh'))])
    w('')
    if 'exterior' in doc:
        e = doc['exterior']
        w('## Exterior (room air above the lid, Medium)')
        w('')
        row(['Case', 'Exhaust drawn back into the inlet gap (% of exhaust)', 'Exhaust share of the make-up air (%)', 'Make-up air T mean / max (C)',
             'Rise over room (K)', 'Of which explained by recirculated exhaust (K)', 'Exhaust T used (C)', 'Cells', 'Tracer pk-pk last 600 it'])
        row(['---'] * 9)
        row(['`final_ext` (corrected sink condition)', _v(e['exhaust_drawn_back_into_inlet'], 2), _v(e['exhaust_fraction_in_makeup_air'], 2),
             _v(e['makeup_air_temperature'], 1) + ' / ' + _v(e['makeup_air_local_max'], 1),
             _v(e['makeup_air_temperature_rise'], 2), _v(e['rise_explained_by_recirculation'], 2), _v(e['exhaust_temperature_used'], 1), str(e['cells']['value']),
             _v(e['tracer_pk2pk_last600'], 4)])
        for nm, v in e.get('variants', {}).items():
            row(['`%s`: %s' % (nm, v['description']), _v(v['exhaust_drawn_back_into_inlet'], 2), _v(v['exhaust_fraction_in_makeup_air'], 2),
                 _v(v['makeup_air_temperature'], 1), _v(v['makeup_air_temperature']['value'] - 25.0, 2), _v(v['rise_explained_by_recirculation'], 2),
                 _v(v['exhaust_temperature_used'], 1), '13057', 'n/a'])
        w('')
    if doc['not_run']:
        w('## Not run')
        w('')
        for x in doc['not_run']:
            w('- `%s` (%s): %s' % (x['name'], x['label'], x['description']))
        w('')
    w('## Cases')
    w('')
    for n in names:
        w('- `%s`: %s' % (n, C[n]['description']))
    w('')
    L += review_notes(doc)
    with open(os.path.join(OUT, 'final_results.md'), 'w') as fh:
        fh.write('\n'.join(L) + '\n')


# ----------------------------------------------------------------------------------------------------
# independent review notes (appended to final_results.md; numbers are read from the case metrics)
# ----------------------------------------------------------------------------------------------------
# values of the pre-review humidity post-processing (mass-fraction reading of the scalar, capped at 0.9, Magnus
# saturation curve), copied from cases/final_Q4/metrics.json and cases/final_Q4_leaky/metrics.json before they were
# recomputed; kept here only to document the change
PRE_REVIEW_HUMIDITY = {
    'final_Q4': dict(cart_RH=239.7, cart_dew=48.4, dome_dew=96.4, dome_RH_max=333.7, glass_margin=-23.8, basket_margin=-20.7,
                     dome_Y=0.847),
    'final_Q4_leaky': dict(dome_dew=68.1),
}


def coupled_estimate(base, ext, hot=None, warm=None):
    """Closed loop of the lid and its own exterior recirculation (still room air), from the separate interior and
    exterior runs (review; not a coupled CFD run):
        T_m - T_a = f(T_x) (T_x - T_a) + dT_w(T_x)   exterior: f = exhaust share of the make-up air, dT_w = make-up rise
                                                      not explained by the recirculated exhaust (hot glass / pan plume)
        T_x = T_m + dT_i(T_m)                         interior: heat picked up by the air between inlet and exhaust
    f and dT_w are interpolated linearly in the exhaust temperature between the exterior runs (`ext`, `hot`), dT_i
    linearly in the make-up temperature between the interior runs with 25 C (`base`) and warm (`warm`) make-up air;
    one run each = held constant.  The fixed point is found by bisection; 'extrapolated' = outside the run range.
    With constant f and dT_i: T_m - T_a = (f dT_i + dT_w) / (1 - f).  Water: w_x - w_a = (water / mdot) / (1 - f)."""
    Ta = 25.0

    def lin(x, x0, y0, x1, y1):
        return y0 if x1 is None or abs(x1 - x0) < 1e-9 else y0 + (x - x0) * (y1 - y0) / (x1 - x0)
    e0 = (ext['T_exhaust_C'], ext['makeup_exhaust_fraction_pct'] / 100.0, ext['dT_makeup_K'] - ext['dT_makeup_from_recirc_K'])
    e1 = (hot['T_exhaust_C'], hot['makeup_exhaust_fraction_pct'] / 100.0, hot['dT_makeup_K'] - hot['dT_makeup_from_recirc_K']) if hot else (None, None, None)
    i0 = (Ta, base['T_exhaust_massavg_C'] - Ta)
    i1 = (warm['T_makeup_C'], warm['T_exhaust_massavg_C'] - warm['T_makeup_C']) if warm else (None, None)
    f_of = lambda Tx: min(max(lin(Tx, e0[0], e0[1], e1[0], e1[1]), 0.0), 0.999)      # noqa: E731
    w_of = lambda Tx: lin(Tx, e0[0], e0[2], e1[0], e1[2])                              # noqa: E731
    d_of = lambda Tm: max(lin(Tm, i0[0], i0[1], i1[0], i1[1]), 0.0)                    # noqa: E731

    def g(Tm):
        Tx = Tm + d_of(Tm)
        return Ta + f_of(Tx) * (Tx - Ta) + w_of(Tx) - Tm
    lo, hi = Ta, 400.0
    if g(hi) > 0:
        Tm = float('inf')
    else:
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
        Tm = 0.5 * (lo + hi)
    Tx = Tm + d_of(Tm) if math.isfinite(Tm) else float('inf')
    f = f_of(Tx) if math.isfinite(Tx) else f_of(e1[0] or e0[0])
    xmax = max(e0[0], e1[0] or e0[0])
    mmax = max(Ta, i1[0] or Ta)
    import finalpost
    p = phgeom.params(geom='final')
    w_a = float(finalpost.mixing_ratio(p, 0.0))
    dw = p['water_gs'] * 1e-3 / phcase.mdot_out(p)
    wx = w_a + dw / (1.0 - f)
    pv = wx / (wx + finalpost.EPS_W) * p['p_amb']
    f25 = e0[1]
    lin_Tm = Ta + (f25 * i0[1] + e0[2]) / (1.0 - f25)
    return dict(f=f, dT_i=(d_of(Tm) if math.isfinite(Tm) else None), dT_w=(w_of(Tx) if math.isfinite(Tx) else None), T_makeup=Tm, T_exhaust=Tx,
                gain=1.0 / (1.0 - f), w_exhaust=wx, extrapolated=bool(Tx > xmax + 0.5 or Tm > mmax + 0.5),
                range_exhaust_C=[e0[0], xmax], range_makeup_C=[Ta, mmax], T_makeup_constant_coefficients=lin_Tm,
                dew_exhaust=float(finalpost.dew_point_w(pv)),
                dew_exhaust_oneway=float(finalpost.dew_point_w((w_a + dw) / (w_a + dw + finalpost.EPS_W) * p['p_amb'])))


def review_notes(doc):
    C = doc['cases']
    L = []
    w = L.append
    if 'final_Q4' not in C:
        return L
    base = load('final_Q4')
    rep = load('_review_final_Q4_fresh')
    pre_ext = load('_prereview_final_ext')
    ext = load('final_ext')
    hot = load('_review_final_ext_hot')
    e0f = ext['makeup_exhaust_fraction_pct'] / 100.0 if ext is not None else float('nan')
    p = phgeom.params(geom='final')
    d = phgeom.final_derived(p)
    G = d['G']
    rho = phcase.rho_amb(p)
    row = lambda cells: w('| ' + ' | '.join(cells) + ' |')        # noqa: E731
    w('## Independent review (2026-11-23)')
    w('')
    w('Scope: the `geom=final` preset against lead decisions section 8 and spec section 3 (item by item), boundary conditions, the porous '
      'pleat zone and band against the spec pressure drops, wedge normalisation, convergence and balances, gap and slot resolution, the '
      'short-circuit metric, the humidity post-processing, the exterior set-up and the streamline export; a from-scratch re-run of the '
      'baseline; one hand calculation per headline number. Fixes were made in place and every affected output was regenerated; '
      'the numbers in the sections above are the corrected ones.')
    w('')
    # ---- reproduction
    w('### Baseline re-run from scratch')
    w('')
    if rep is not None:
        w('`cases/_review_final_Q4_fresh`: the unchanged generator and the `run_final.py` schedule (4200 iterations) from an empty directory.')
        w('')
        row(['Quantity', '`final_Q4`', 'Re-run', 'Difference'])
        row(['---'] * 4)
        for k, lab, nd in (('T_exhaust_massavg_C', 'Exhaust mean (C)', 2), ('T_glass_areaavg_C', 'Glass inner mean (C)', 2),
                           ('T_glass_max_C', 'Glass inner max (C)', 2), ('T_dome_volavg_C', 'Dome air mean (C)', 2),
                           ('p_dome_volavg_Pa', 'Dome pressure (Pa)', 3), ('dp_pack_Pa', 'Pleat pack drop (Pa)', 2),
                           ('short_circuit_pct', 'Short-circuit (%)', 0), ('s_dome_volavg', 'Fume, dome mean', 3),
                           ('air_change_time_effective_s', 'Effective air change (s)', 2), ('energy_imbalance_pct', 'Energy imbalance (%)', 3),
                           ('scalar_imbalance_pct', 'Fume imbalance (%)', 3)):
            a, b = base.get(k), rep.get(k)
            if a is None or b is None:
                continue
            row([lab, ('%.' + str(nd) + 'f') % a, ('%.' + str(nd) + 'f') % b, '%.2g' % (b - a)])
        w('')
        w('The solver is deterministic on this machine: the re-run reproduced the logged monitors of `final_Q4` digit for digit at every '
          'stage, so the baseline does not depend on the lost first run. This shows reproducibility, not accuracy: the run-to-run spread '
          'of a different start (the 3-4 K peak-to-peak swing of the mean glass temperature over the averaging window) remains the '
          'uncertainty of the unsteady dome values.')
    else:
        w('Not completed.')
    w('')
    # ---- defects
    w('### Defects found and fixed')
    w('')
    if pre_ext is not None and ext is not None:
        w('1. **Exterior make-up sink: wrong outflow boundary condition (major).** `ext_case.py` imposed the make-up sink at the inlet gap with '
          '`flowRateInletVelocity` and a negative flow. That condition forces a purely normal face velocity, so momentum arriving along the '
          'puck wall could not leave through the sink: the first cell layer carried a %.1f m/s sheet along the gap face (the jet itself is '
          '2.2 m/s) and it fed a 3-4 m/s up-flow along the puck wall into the base of the reveal jet, i.e. into the trapped vortex. Fixed with '
          '`flowRateOutletVelocity` (tangential velocity extrapolated, normal component scaled to the mass flow) and re-run (`cases/final_ext`; '
          'the old case is kept as `cases/_prereview_final_ext`). Result: exhaust drawn back into the inlet gap %.1f %% -> %.1f %% of the exhaust; '
          'exhaust share of the make-up air %.1f %% -> %.1f %%; make-up air %.1f C -> %.1f C; largest speed in the room domain %.1f -> %.1f m/s. '
          'Tracer balance of the corrected case %.3f %%.'
          % (pre_ext['max_speed_ms'], pre_ext['recirc_pct_of_exhaust'], ext['recirc_pct_of_exhaust'], pre_ext['makeup_exhaust_fraction_pct'],
             ext['makeup_exhaust_fraction_pct'], pre_ext['T_makeup_C'], ext['T_makeup_C'], pre_ext['max_speed_ms'], ext.get('max_speed_ms', float('nan')),
             ext.get('tracer_imbalance_pct', float('nan'))))
    b = base
    pre = PRE_REVIEW_HUMIDITY['final_Q4']
    cm = b['condensation_margin_by_wall']
    w('2. **Humidity post-processing (moderate; changes the steam numbers).** (a) `finalpost.humid` added `s x water / mdot` to the vapour '
      '*mass fraction*. The CFD carrier is dry air and the scalar is carried per unit carrier mass, so that quantity is a *mixing ratio* '
      '(kg water per kg dry air). In the dome (s about 22) the mass-fraction reading went above 1 and had to be capped at 0.9, so the '
      'reported dome dew point (96 C) was set by the cap. (b) The Magnus saturation curve used for RH and dew points is a fit for about '
      '-40 to 50 C; it over-predicts the saturation pressure by 3 %% at 100 C, 7 %% at 150 C and 15 %% at 230 C. Fixed: mixing ratio, '
      'x_v = w / (w + 0.622), IAPWS-IF97 saturation line, no cap; all final cases re-post-processed from their stored fields '
      '(no solver run needed). Medium: cartridge-inlet RH %.0f %% -> %.0f %%, its dew point %.1f -> %.1f C; dome mean dew point %.0f -> %.0f C; '
      'dome RH local max %.0f -> %.0f %%; dome vapour mass fraction %.2f (capped) -> %.2f (mole fraction %.2f); lowest condensation margin on '
      'the glass %.0f -> %.0f K and on the basket %.0f -> %.0f K. Leaky seat: dome dew point %.0f -> %.0f C. Flow, pressure, temperature and '
      'fume results are unchanged.'
      % (pre['cart_RH'], b['RH_cart_inlet_pct'], pre['cart_dew'], b['dewpoint_cart_inlet_C'], pre['dome_dew'], b['dewpoint_dome_mean_C'],
         pre['dome_RH_max'], b['RH_dome_max_pct'], pre['dome_Y'], b['vapour_massfrac_dome_mean'], b['vapour_molefrac_dome_mean'],
         pre['glass_margin'], cm['glass']['min_margin_K'], pre['basket_margin'], cm['basket_out']['min_margin_K'],
         PRE_REVIEW_HUMIDITY['final_Q4_leaky']['dome_dew'], load('final_Q4_leaky')['dewpoint_dome_mean_C'] if load('final_Q4_leaky') else float('nan')))
    w('3. **Water mass balance and latent heat were not stated (moderate, interpretation).** At Medium the exhaust (%.1f C in the dry model) '
      'can carry only %.2f g/s of the 0.3 g/s as vapour, so about %.2f g/s must condense inside the lid, releasing about %.0f W of latent '
      'heat on the parts where it lands; the dry CFD carries %.0f W out in the air. Added to the metrics and to the steam answer above.'
      % (b['T_exhaust_massavg_C'], b['water_exhaust_can_carry_gs'], b['water_must_condense_gs'], b['latent_heat_of_condensate_W'], b['Q_air_heat_W']))
    if ext is not None:
        warm = load('_review_final_Q4_makeup70')
        ce = coupled_estimate(b, ext, hot, warm)
        w('4. **Exterior recirculation was read one way only (major, interpretation).** The interior cases breathe 25 C room air and the '
          'exterior case was fed the exhaust of that interior case, so its make-up temperature is only the first step of a feedback loop. '
          'With a share f = %.2f of the make-up air being the lid\'s own exhaust, heat and water the lid adds come back amplified by '
          '1 / (1 - f) = %.0f. Two check runs bound the loop: the corrected exterior with the exhaust imposed at %.0f C '
          '(`cases/_review_final_ext_hot`: exhaust share %.1f %% against %.1f %% at %.1f C, so a hotter, more buoyant jet does not break the '
          'loop; make-up air %.1f C), and the interior with %.0f C make-up air (`cases/_review_final_Q4_makeup70`%s). '
          % (e0f, 1.0 / (1.0 - e0f), hot['T_exhaust_C'] if hot else float('nan'), hot['makeup_exhaust_fraction_pct'] if hot else float('nan'),
             ext['makeup_exhaust_fraction_pct'], ext['T_exhaust_C'], hot['T_makeup_C'] if hot else float('nan'),
             warm['T_makeup_C'] if warm else 70.0,
             (': exhaust %.1f C, so the air picks up %.1f K instead of %.1f K; dome %.0f C, glass %.0f C mean' %
              (warm['T_exhaust_massavg_C'], warm['T_exhaust_massavg_C'] - warm['T_makeup_C'], b['T_exhaust_massavg_C'] - 25.0,
               warm['T_dome_volavg_C'], warm['T_glass_areaavg_C'])) if warm else ', not finished'))
        if math.isfinite(ce['T_makeup']):
            w('   Closing the loop with these (`coupled_estimate` in `final_report.py`, linear between the runs) puts the make-up air at '
              'about %.0f C and the exhaust at about %.0f C in still room air%s, against 25 C and %.1f C in the one-way results; water '
              'accumulates the same way (exhaust dew point about %.0f C instead of %.0f C, if nothing condensed). %s'
              % (ce['T_makeup'], ce['T_exhaust'], ' (extrapolated beyond the runs, which span make-up air 25-%.0f C)' % ce['range_makeup_C'][1]
                 if ce['extrapolated'] else '', b['T_exhaust_massavg_C'], ce['dew_exhaust'], ce['dew_exhaust_oneway'],
                 'Treat this as an order of magnitude, not a prediction: the loop gain makes it extremely sensitive to f, and f comes '
                 'from an axisymmetric, draught-free model. What is robust is the direction: in still air the lid breathes mostly its '
                 'own exhaust, and the hub, nut, deck, fan and exhaust sensor would run far hotter than the one-way numbers.'))
        else:
            w('   A linear closed loop does not settle below 400 C with these coefficients; read it as: in still air the loop would run '
              'far hotter than the one-way numbers, limited by effects these runs do not contain.')
    w('5. **Builder summary only (minor).** The summary compared the glass temperatures with the 85 C continuous / 100 C excursion '
      'figures, which are the hot-side part rating (build and test plan, spec R12), not a glass limit; that comparison is not '
      'repeated here.')
    w('')
    # ---- found, not fixed
    w('### Found and documented, not fixed (no re-run)')
    w('')
    w('* **Seated-rim inflow face conducts heat out (minor).** The fixed seepage enters through the seat slit at a fixed 25 C, at '
      '%.2f m/s, right beside the 180 C pan rim. The steep gradient at that face conducts %.1f W *out* of the domain (all cases with the '
      'seated rim; 1.7 W in the leaky case). The energy balance counts it, so it closes, but physically that heat would be picked up by '
      'the incoming air and carried back in: the dry-model heat to the air (%.0f W) is up to %.1f W low and the exhaust up to %.1f K low. '
      'The seepage air leaves the slit at about 160 C, so the prescribed 0.1 L/s seepage also brings about 16 W into the dome.'
      % (b['u_seep_mean_ms'], b['Q_cond_out_openings_W'], b['Q_air_heat_W'], b['Q_cond_out_openings_W'],
         b['Q_cond_out_openings_W'] / (b['mdot_out_gs'] * 1e-3 * phcase.CP_AIR)))
    w('* **Interior outlet uses the same inflow-type condition (minor).** The clean-core outlet (`flowRateInletVelocity`, negative flow) '
      'forces a purely axial face velocity; the radial inflow from the pack piles up as a 10-16 m/s spike in the first cell layer under the '
      'outlet face. It is downstream of the pleat pack and does not reach the dome; the mass-mean exhaust temperature is exact by '
      'conservation, but the reported local exhaust maximum and the outlet static pressure (about 1.4 Pa below the core mean) carry it.')
    w('* **Leaky-seat fume field still drifting (minor).** The glass fume of `final_Q4_leaky` was still rising by about 1-2 % per 300 '
      'iterations at the end (1.59, 1.63, 1.66, 1.68 over the last four windows); its fume, effective air change and humidity values are '
      'probably a few per cent low. The 260 C case settled within about +-1 K (glass mean) over its last 900 iterations.')
    w('* **Hub, nut and cap temperatures (25-27 C)** are those of adiabatic walls washed by 25 C make-up air. With the recirculated make-up '
      'air of the exterior case they would sit at least at the make-up temperature; conduction from the glass is not modelled.')
    w('')
    # ---- hand checks
    w('### Hand checks of the headline numbers (Medium)')
    w('')
    Q = b['Q_makeup_Ls'] * 1e-3
    A_ann = math.pi * ((p['ann_ro'] * 1e-3) ** 2 - (p['ann_ri'] * 1e-3) ** 2)
    q_ann = 0.5 * rho * (Q / A_ann) ** 2
    U_ex = Q / (2 * math.pi * 0.072 * 0.0045)
    q_ex = 0.5 * rho * U_ex ** 2
    lo = 0.9 * q_ann + 0.5 * q_ann + 0.8 + 1.5 * q_ex
    hi = 0.9 * q_ann + 1.0 * q_ann + 0.8 + 2.0 * q_ex
    T_g = b['T_cart_inlet_massavg_C']
    Qv = b['mdot_out_gs'] * 1e-3 / (p['p_amb'] / (phcase.R_AIR * (T_g + 273.15)))
    r_ = np.linspace(p['pack_ri'], p['pack_ro'], 4001)
    h_ = np.array([d['pack_top'](x) for x in r_]) - p['pack_bot']
    I_cut = float(np.sum(0.5 * (1 / (r_[1:] * h_[1:]) + 1 / (r_[:-1] * h_[:-1])) * np.diff(r_))) * 1e3     # 1/m (r, h in mm)
    I_full = math.log(p['pack_ro'] / p['pack_ri']) / 18e-3
    mu = phcase.mu_suth(T_g + 273.15)
    dp_full = mu * p['pack_d'] * Qv / (2 * math.pi) * I_full
    dp_cut = mu * p['pack_d'] * Qv / (2 * math.pi) * I_cut
    A_m = 77 * 2 * 0.039 * 0.018 * 0.95
    dp_media = 46.0 * (Qv / A_m) / 0.053 * 1.40 * mu / phcase.mu_suth(296.15)
    U_b = 4.0e-3 / (2 * math.pi * 0.0725 * 4 * 1.5e-3)
    A_gl = 2 * math.pi * 0.169 * (G.under(d['r_lip']) - G.under(p['fin_r'])) * 1e-3
    sig = 5.670374e-8
    e_eff = 1 / (1 / 0.8 + 1 / 0.9 - 1)
    q_rad = [e_eff * sig * (503.15 ** 4 - (T + 273.15) ** 4) * math.pi * 0.125 ** 2 for T in (b['T_glass_areaavg_C'], b['T_rim_seal_areaavg_C'])]
    import finalpost
    w_a = float(finalpost.mixing_ratio(p, 0.0))
    dw = p['water_gs'] * 1e-3 / phcase.mdot_out(p)
    pv = (w_a + dw) / (w_a + dw + finalpost.EPS_W) * p['p_amb']
    wd = w_a + b['s_dome_volavg'] * dw
    pvd = wd / (wd + finalpost.EPS_W) * p['p_amb']
    row(['Quantity', 'CFD', 'Hand estimate', 'Method'])
    row(['---'] * 4)
    row(['Dome under-pressure (Pa)', '%.1f' % -b['p_dome_volavg_Pa'], '%.1f-%.1f' % (lo, hi),
         'entry K 0.9 + 90-degree turn into the slot K 0.5-1.0 (annulus %.2f m/s) + friction and nut lip 0.8 Pa + jet exit loss 1.5-2.0 x %.1f Pa '
         '(bulk %.2f m/s, peak %.1f m/s)' % (Q / A_ann, q_ex, U_ex, b['u_slot_exit_peak_ms'])])
    if 'final_Q3' in C and 'final_Q6' in C:
        row(['Dome pressure at Low / High (Pa)', '%.1f / %.1f' % (-load('final_Q3')['p_dome_volavg_Pa'], -load('final_Q6')['p_dome_volavg_Pa']),
             '%.1f / %.1f' % (-b['p_dome_volavg_Pa'] * (2.9 / 3.9) ** 2, -b['p_dome_volavg_Pa'] * (5.9 / 3.9) ** 2), 'Medium value scaled with Q squared'])
    row(['Slot exit bulk velocity (m/s)', '%.2f' % b['u_slot_exit_bulk_ms'], '%.2f' % U_ex, 'Q / (2 pi 72 mm x 4.5 mm)'])
    q_line = 4.0e-3 / (2 * math.pi * 0.0725)
    row(['Short-circuit (%)', '%.0f' % b['short_circuit_pct'], 'expected: total',
         'the band is a line sink of %.1e m2/s per metre of circumference 1.8 mm below the exit floor; at 3-5 mm from it the induced '
         'velocity q / (pi d) is %.2f-%.2f m/s, 30-50 %% of the %.1f m/s jet, and the slots themselves run at %.2f m/s: a 4.5 mm wall jet '
         'cannot stay on the glass past a sink that strong and that close' % (q_line, q_line / (math.pi * 0.005), q_line / (math.pi * 0.003), U_ex, U_b)])
    A_f = math.pi * 0.125 ** 2
    row(['Dome air mean (C)', '%.0f' % b['T_dome_volavg_C'], 'h %.1f W/m2K' % (b['Q_conv_by_patch_W']['pan_floor'] / (A_f * (230.0 - b['T_dome_volavg_C']))),
         'pan floor convection %.1f W over %.3f m2 at (230 C - dome mean) gives a coefficient typical of a hot plate facing up (5-8 W/m2K)'
         % (b['Q_conv_by_patch_W']['pan_floor'], A_f)])
    row(['Glass inner mean (C)', '%.1f' % b['T_glass_areaavg_C'], '%.1f' % (25.0 + b['Q_rad_abs_by_patch_W']['glass'] / (A_gl * phcase.U_ext(p))),
         'radiation balance: absorbed %.1f W / (U %.1f W/m2K x %.4f m2) + 25 C (net convection on the glass is only %.2f W)'
         % (b['Q_rad_abs_by_patch_W']['glass'], phcase.U_ext(p), A_gl, b['Q_conv_by_patch_W']['glass'])])
    row(['Pleat pack drop (Pa)', '%.1f' % b['dp_pack_Pa'], '%.1f-%.1f' % (min(dp_full, dp_media), dp_cut),
         'media 46 Pa at 5.3 cm/s x pleat factor 1.40 on 0.103 m2 at %.1f C (%.1f); Darcy integral over the modelled zone, whose top is cut '
         'under the conical cap (%.1f)' % (T_g, dp_media, dp_cut)])
    row(['Band drop (Pa)', '%.1f' % b['dp_band_Pa'], '%.1f-%.1f' % (0.5 * rho * (U_b / 0.7) ** 2, 0.5 * rho * (U_b / 0.6) ** 2),
         'sharp-edged slots, %.2f m/s through 40 %% open area, Cd 0.6-0.7 (spec: band 1.1 + mesh 1.1 Pa; mesh not modelled)' % U_b])
    row(['Exhaust temperature (C)', '%.2f' % b['T_exhaust_massavg_C'],
         '%.2f' % (25.0 + (b['Q_conv_total_W'] - b['Q_cond_out_openings_W']) / (b['mdot_out_gs'] * 1e-3 * phcase.CP_AIR)),
         'energy balance: 25 C + (wall convection %.1f W - conduction out of the seat-slit face %.1f W) / (mdot cp)'
         % (b['Q_conv_total_W'], b['Q_cond_out_openings_W'])])
    row(['Glass heat to the room (W)', '%.1f' % b['Q_glass_to_room_W'], '%.1f' % (phcase.U_ext(p) * (b['T_glass_areaavg_C'] - 25) * A_gl),
         'U %.1f W/m2K x %.4f m2 x (mean inner glass - 25 C); the glass absorbs %.1f W of radiation' % (phcase.U_ext(p), A_gl, b['Q_rad_abs_by_patch_W']['glass'])])
    row(['Net radiation from the pan (W)', '%.1f' % b['Q_rad_emit_pan_W'], '%.0f-%.0f' % (min(q_rad), max(q_rad)),
         'grey parallel plates, 230 C floor (eps 0.8, 0.049 m2) to surroundings at the glass / rim mean temperature'])
    row(['Exhaust dew point (C)', '%.1f' % b['dewpoint_exhaust_C'], '%.1f' % float(finalpost.dew_point_w(pv)),
         'mixing ratio %.4f (room) + 0.3 g/s / %.2f g/s = %.4f kg/kg' % (w_a, b['mdot_out_gs'], w_a + dw)])
    row(['Water that must condense (g/s)', '%.2f' % b['water_must_condense_gs'], '%.2f' % b['water_must_condense_gs'],
         'same balance: saturation mixing ratio at %.1f C limits the vapour the exhaust can carry' % b['T_exhaust_massavg_C']])
    row(['Dome dew point (C)', '%.0f' % b['dewpoint_dome_mean_C'], '%.0f' % float(finalpost.dew_point_w(pvd)),
         'dome flushed by %.2f L/s (= 4 L/s / dome fume %.1f) carrying 0.3 g/s: mixing ratio %.2f' % (b['Q_effective_dome_Ls'], b['s_dome_volavg'], wd)])
    if ext is not None:
        row(['Exterior tracer balance (%)', '%.3f' % ext.get('tracer_imbalance_pct', float('nan')), '0', 'reveal source = gap + room boundaries'])
    w('')
    # ---- geometry
    w('### Geometry check against lead decisions section 8 and spec section 3')
    w('')
    row(['Item', 'Documents', 'Model (`params(geom=\'final\')`)', 'Verdict'])
    row(['---'] * 4)
    row(['Glass', '280 mm, 3.0 mm, spherical R 172, edge z -66, hole 92 mm',
         'outer R 172 / inner R 169 concentric, top z %.2f at r 140, hole edge r 46 at z 0' % G.top(140.0), 'matches'])
    row(['Make-up annulus', 'r 36.5-42, z +3.7 to -7.0, 13.2 cm2 net of 6 ribs', 'r 36.5-42, z +3.7 to -7.0, %.2f cm2 (ribs omitted)' % (A_ann * 1e4),
         'matches (+3 % area)'])
    row(['Sleeve end, well, chimney', 'sleeve r 42-44.75 to z -7.0; well to z -12; chimney r 35', 'same', 'matches'])
    row(['Slot', '6.5 mm at r 42, 4.5 mm exit at r 72; floor = cap top from z -13.5',
         'floor z -13.5 at r <= 42, CAD v3 quadratic to z %.2f at r 72; roof: sleeve, nut line, glass (z %.2f at r 72); 5.6 mm at r 56'
         % (d['floor'](72.0), G.under(72.0)), 'matches (exit 4.5 mm measured vertically, 4.07 mm normal to the glass)'])
    row(['Nut', 'lip to the glass, posts moved out', 'underside from z -7.0 (r 44.75) to -9.0 (r 56), lip meets the glass at r %.1f; posts not modelled' % d['r_lip'],
         'matches CAD v3'])
    row(['Basket and band', '145 mm; band z -18 to -33, about 40 % open', 'r 72.5, 0.5 mm wall; 4 annular slots of 1.5 mm, z %.2f to %.2f' % (d['slot_zt'][0], d['slot_zb'][-1]),
         'matches (the top slot starts 1.8 mm below the exit floor; the real holes start at -18)'])
    row(['Pleat pack', 'OD 140 / ID 62, z -15.5 to -33.5', 'r 31-70, z -33.5 to -15.5 inside r 42, top 2 mm under the sloping cap beyond (%.1f mm tall at r 70)'
         % (d['pack_top'](70.0) - p['pack_bot']), 'deviation forced by section 8 itself: the slot floor at r 70 is at z %.1f, above which an 18 mm pack cannot fit' % d['floor'](70.0)])
    row(['Bottom cap, tray', 'bottom cap to z -34.5, tray underside z -36', 'solid from z -33.5 to -36', 'matches'])
    row(['Rim and pan', 'seats r 128 / 139 / 149 / 158; 30 mm headroom tray to the 10 in seat',
         '12 in pan seated at r 149 (seat plane z -73.4, CAD v3); 10 in foot at z -66 (headroom %.0f mm)' % (p['tray_z'] - p['fin_z']),
         'matches; the 12 in pan is a choice (largest common size)'])
    w('')
    # ---- checked and correct
    w('### Checked and found correct')
    w('')
    w('* **Wedge normalisation:** full = pi / tan(2.5 deg) from the mesh; exhaust %.4f L/s, make-up + seepage %.4f L/s at 25 C; mass imbalance '
      '%.1e %%. Pack and entry zone volumes x full equal the annular volumes (entry exact; pack 6 %% less because of the cut top).'
      % (b['Q_out_Ls'], b['Q_makeup_Ls'] + b['Q_seep_Ls'], b['mass_imbalance_pct']))
    w('* **Porous zones:** OpenFOAM v1912 DarcyForchheimer multiplies f by 0.5 internally (source checked), so f = K / L gives K x 0.5 rho U2: '
      'the entry zone loses %.2f Pa at %.2f m/s (K 0.90). d = 8.96e7 1/m2 reproduces 46 Pa x 1.40 on 0.103 m2 for an 18 mm zone (table above). '
      'The band has no porous loss; its slot loss (%.1f Pa) already exceeds the spec band + mesh budget (2.2 Pa). Against spec 5.2 / 6.1: the '
      'pack drop of %.1f Pa is for the cool (%.0f C) gas of the short-circuit; scaled to the hot Normal state of the spec (74 C) it is about %.0f Pa, '
      'against 55 Pa (media 43 + channels 13) in the spec, because section 8 gives 0.103 instead of 0.118 m2, a pleat factor of 1.40 instead '
      'of 1.29 and a pack cut under the sloping cap. That is a design finding (it agrees with lead decisions 9.2), not a CFD error.'
      % (0.9 * q_ann, Q / A_ann, b['dp_band_Pa'], b['dp_pack_Pa'], T_g,
         b['dp_pack_Pa'] * (347.15 / (T_g + 273.15)) * phcase.mu_suth(347.15) / phcase.mu_suth(T_g + 273.15)))
    w('* **Boundary conditions:** make-up inlet at the hydrostatic ambient total pressure (static %.2f Pa = -0.5 rho U2 at the face); seepage fixed '
      'flow and 25 C; outlet fixed mass flow rho(25 C) Q; gravity -z; gauge pressures relative to the hydrostatic room at the same height; '
      'fume flux scaled so the outlet mean is 1 (capture %.2f %%). Warm-started cases re-impose the outlet, pan and seat-opening conditions.'
      % (b['p_makeup_inlet_static_Pa'], b['capture_pct']))
    w('* **Resolution (cell-polygon counts, bounding-box method):** slot 24-33 cells across (r 42-72), 8 across the 0.75 mm seat slit, 12-14 per '
      '1.5 mm band slot, 22 across the annulus. Adequate; no refinement study on this geometry.')
    w('* **Short-circuit metric:** 200 equal mass slices of the make-up inlet, each followed along a contour of the mean Stokes stream '
      'function (closure error %.1e) until it enters the band; rmax < 90 mm counts as short-circuit; the 80 / 100 / 110 / 120 mm fractions '
      'are reported too (all 100 %% at every speed). In a steady axisymmetric mean flow all make-up streamlines must end at the outlet; '
      'the metric measures their route, which is the right question. It is a mean-flow measure; turbulent exchange is what the fume-based '
      'flushing flow (%.2f L/s) captures.' % (b['psi_closure_err_rel'], b['Q_effective_dome_Ls']))
    w('* **Streamline export:** document frame in mm, speeds in m/s, traced forward from the seeds; the 15 make-up lines start at z +3.4 in '
      'the hub annulus at equal mass shares and the 15 fume lines 1.5 mm above the pan floor (z %.2f). 13 make-up lines end in the clean '
      'core and 2 stop on a band land (`boundary`); the fume lines end as recirculating, at the band, or by the time limit. End codes are '
      'honest. Unchanged by the review (the baseline fields did not change).' % (d['z_floor'] + 1.5))
    w('* **Convergence statements:** the 3-4 K peak-to-peak swing of the mean glass temperature in the baseline, Low and High is real and '
      'is reported; window means over the last 1800 iterations stay within about 1.5 K. Balances: mass < 1e-5 %, energy < 0.13 % (with the '
      'seat-face conduction counted), fume < 0.1 %.')
    w('')
    w('### Remaining caveats')
    w('')
    w('* The short-circuit is a strong, robust result of this model and of the section 8 layout (band top 0.7 mm below the slot exit floor). '
      'Section 9 changed the dome side; it was not run.')
    w('* All humidity numbers are passive-scalar estimates; with condensation, steam volume, buoyancy and latent heat the dome would differ. '
      'The water mass balance at the exhaust does not depend on these.')
    w('* The exterior case is axisymmetric still air (no draughts, no cooktop hood, full-circle reveal, the make-up opening modelled as a '
      '5.8 mm band from z +3.7 to +9.5 rather than the shadow gap down to the glass); its recirculation share is uncertain and drives the '
      'closed-loop estimate by 1 / (1 - f).')
    w('* A sensitivity run with the make-up opening extended down to the glass (`_review_final_ext_lowgap`, `ext_case.py --gap-to-glass`) '
      'diverged in the first ten iterations three times (default, 0.5 mm face above the glass, softer start) and was not completed; the '
      'sink-position sensitivity of the recirculation share is therefore not known.')
    w('* No mesh study and no transient run on the final geometry.')
    w('')
    return L


def update_readme(doc):
    """Replace the block between FINAL_SUMMARY markers in README.md with a generated summary."""
    C = doc['cases']
    L = []
    w = L.append
    w('*Generated by `final_report.py` from `final/final_results.json`; details, convergence and the plain-language answers are in '
      '`final/final_results.md`.*')
    w('')
    w('| Case | Dome p mean / least neg. glass (Pa) | Make-up / seep (L/s) | Short-circuit (%) | Effective air change (s) | Dome air (C) | '
      'Exhaust mean / outlet-face max* (C) | Glass in mean / max (C) | Dome dew point (C) | Energy / fume balance (%) |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for n, label, _ in CASE_LIST:
        if n not in C:
            continue
        r = C[n]
        f, p_, t_, h_, nm = r['flow'], r['pressure'], r['temperature'], r['humidity_at_0p3_gs'], r['numerics']
        w('| %s | %s / %s | %s / %s | %s | %s | %s | %s / %s | %s / %s | %s | %s / %s |' % (
            label, _v(p_['dome_mean_gauge'], 1), _v(p_['glass_least_negative_gauge'], 1), _v(f['makeup_airwash'], 2), _v(f['rim_seepage'], 3),
            _v(f['short_circuit'], 0), _v(f['air_change_time_effective'], 1), _v(t_['dome_air_mean'], 0), _v(t_['exhaust_massavg'], 1),
            _v(t_['exhaust_local_max'], 1), _v(t_['glass_inner_mean'], 1), _v(t_['glass_inner_max'], 1), _v(h_['dome_dewpoint_mean'], 0),
            _v(nm['energy_imbalance'], 2), _v(nm['scalar_imbalance'], 2)))
    if 'exterior' in doc:
        e = doc['exterior']
        w('')
        w('Exterior (Medium, corrected sink condition): %s %% of the exhaust is drawn back into the inlet gap (%s %% of the make-up air is '
          'exhaust); make-up air %s C (+%s K over the room) one-way, with the 32 C exhaust of the 25 C-inlet interior case.'
          % (_v(e['exhaust_drawn_back_into_inlet'], 1), _v(e['exhaust_fraction_in_makeup_air'], 1), _v(e['makeup_air_temperature'], 1),
             _v(e['makeup_air_temperature_rise'], 1)))
        ce = e.get('closed_loop_estimate')
        if ce and ce['makeup_air_temperature']['value'] is not None:
            w('Closed loop in still air (review estimate, extrapolated, order of magnitude only): make-up air about %s C, exhaust about %s C.'
              % (_v(ce['makeup_air_temperature'], 0), _v(ce['exhaust_temperature'], 0)))
        w('')
        w('\\* Outlet-face maximum: boundary-condition artefact, not usable (14.9). '
          'Humidity values in this table use the review-corrected post-processing (mixing ratio, IAPWS-IF97); review notes: '
          '`final/final_results.md`, section "Independent review", and 14.9 below.')
    if doc['not_run']:
        w('')
        w('Not run: ' + ', '.join('`%s`' % x['name'] for x in doc['not_run']) + ' (reasons in `final/final_results.md`).')
    path = os.path.join(HERE, 'README.md')
    txt = open(path).read()
    a, b = '<!-- FINAL_SUMMARY_START -->', '<!-- FINAL_SUMMARY_END -->'
    i, j = txt.index(a), txt.index(b)
    txt = txt[:i + len(a)] + '\n' + '\n'.join(L) + '\n' + txt[j:]
    open(path, 'w').write(txt)


# ----------------------------------------------------------------------------------------------------
if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--figs', action='store_true')
    ap.add_argument('--stream', action='store_true')
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    cases = {n: load(n) for n, _, _ in CASE_LIST}
    cases = {k: v for k, v in cases.items() if v is not None}
    ext = load('final_ext')
    doc = write_json(cases, ext)
    write_md(doc)
    update_readme(doc)
    lines = None
    if a.stream and 'final_Q4' in cases:
        lines = streamlines()
    if a.figs and 'final_Q4' in cases:
        if lines is None and os.path.exists(os.path.join(OUT, 'streamlines_medium.json')):
            lines = json.load(open(os.path.join(OUT, 'streamlines_medium.json')))['streamlines']
        figures(lines=lines)
    print('cases:', sorted(cases), 'exterior:', ext is not None)
