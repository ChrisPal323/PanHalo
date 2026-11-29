#!/usr/bin/env python3
"""
PanHalo V2 - INTERIOR fix study: interior_results.json, interior_results.md (tables generated here, plain-language
text from interior_text.py), winner_geometry.json.

    python3 interior_report.py

Every number in the tables comes from fix/cases/fix_int_*/metrics.json (and cases/final_Q4/metrics.json for the
failed final geometry).  Document frame: r, z in mm, z = 0 at the glass top at the hole edge (r 46).
"""
import json
import math
import os
import sys
import time

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)

import interior_geom as ig  # noqa: E402

CASES = os.path.join(FIX, 'cases')


def load(name, base=CASES):
    f = os.path.join(base, name, 'metrics.json')
    return json.load(open(f)) if os.path.exists(f) else None


def criteria(m, m_low=None):
    """Section 10.5 checks on one Medium case (plus the Low case for the suction criterion)."""
    c = dict(
        short_circuit_le_20pct=m['short_circuit_pct'] <= 20.0,
        half_or_more_beyond_r120_or_below_dish=m['makeup_frac_r120_or_below_dish_pct'] >= 50.0,
        flushing_ge_2Lps=m['Q_effective_dome_Ls'] >= 2.0,
        dome_dewpoint_le_65C=m['dewpoint_dome_mean_C'] <= 65.0,
        glass_condensation_margin_ge_5K=m['condensation_margin_glass_K'] >= 5.0,
        containment_100pct=(m['backflow_total_Ls'] < 1e-6) and (m['capture_pct'] > 99.5) and (m['p_least_negative_glass_or_rim_Pa'] < 0),
    )
    if m_low is not None:
        c['dome_suction_ge_5Pa_at_low'] = m_low['p_least_negative_glass_or_rim_Pa'] <= -5.0
    return c


def rr(x, n=1):
    if x is None or isinstance(x, (bool, str)):
        return x
    if isinstance(x, (list, tuple)):
        return [rr(v, n) for v in x]
    if isinstance(x, dict):
        return {k: rr(v, n) for k, v in x.items()}
    if not np.isfinite(x):
        return None
    return round(float(x), n)


KEYS = [
    ('Q_out_Ls', 'L/s', 2), ('Q_makeup_Ls', 'L/s', 3), ('Q_ring_Ls', 'L/s', 3), ('Q_seep_Ls', 'L/s', 3),
    ('split_ring_pct_of_makeup', '%', 1), ('backflow_total_Ls', 'L/s', 4), ('u_slot_exit_bulk_ms', 'm/s', 2), ('u_slot_exit_peak_ms', 'm/s', 2),
    ('short_circuit_pct', '%', 1), ('short_circuit_rel_exit14_pct', '%', 1), ('makeup_frac_rmax_below_100_pct', '%', 1),
    ('makeup_frac_rmax_below_110_pct', '%', 1), ('makeup_frac_beyond_r120_pct', '%', 1), ('makeup_frac_below_dish_pct', '%', 1),
    ('makeup_frac_below_dish10_pct', '%', 1), ('makeup_frac_r120_or_below_dish_pct', '%', 1), ('makeup_zmin_lowest_mm', 'mm', 1),
    ('walljet_attached_to_r_mm', 'mm', 1), ('walljet_attached_full_length', '', None), ('walljet_peak_speed_ms_at_r', 'm/s', 2),
    ('Q_effective_dome_Ls', 'L/s', 2), ('air_change_time_effective_s', 's', 2), ('air_change_time_nominal_s', 's', 2),
    ('removal_effectiveness', '', 3), ('V_dome_L', 'L', 2), ('s_dome_volavg', '', 3), ('s_dome_below_dish_volavg', '', 3),
    ('s_glass_areaavg', '', 3), ('s_glass_max', '', 3),
    ('dewpoint_dome_mean_C', 'C', 1), ('dewpoint_dome_max_C', 'C', 1), ('RH_dome_massavg_pct', '%', 1), ('RH_dome_max_pct', '%', 1),
    ('dome_volume_above_saturation_pct', '%', 2), ('condensation_margin_glass_K', 'K', 1), ('condensation_margin_min_dome_walls_K', 'K', 1),
    ('RH_cart_inlet_pct', '%', 1), ('dewpoint_cart_inlet_C', 'C', 1), ('dewpoint_exhaust_C', 'C', 1),
    ('water_exhaust_can_carry_gs', 'g/s', 3), ('water_must_condense_gs', 'g/s', 3),
    ('p_dome_volavg_Pa', 'Pa', 2), ('p_least_negative_glass_or_rim_Pa', 'Pa', 2), ('dp_band_Pa', 'Pa', 1), ('dp_pack_Pa', 'Pa', 1),
    ('dp_honeycomb_Pa', 'Pa', 1), ('dp_room_to_core_Pa', 'Pa', 1), ('dp_room_to_outlet_static_Pa', 'Pa', 1),
    ('T_cart_inlet_massavg_C', 'C', 1), ('T_cart_inlet_max_C', 'C', 1), ('T_exhaust_massavg_C', 'C', 1),
    ('T_glass_areaavg_C', 'C', 1), ('T_glass_max_C', 'C', 1), ('T_glass_outer_max_C', 'C', 1), ('T_dome_volavg_C', 'C', 1),
    ('T_flange_areaavg_C', 'C', 1), ('T_flange_max_C', 'C', 1), ('T_dish_areaavg_C', 'C', 1), ('T_dish_max_C', 'C', 1),
    ('T_drum_areaavg_C', 'C', 1), ('T_cap_max_C', 'C', 1), ('T_hub_areaavg_C', 'C', 1), ('T_nut_areaavg_C', 'C', 1),
    ('T_rim_silicone_max_C', 'C', 1), ('Q_air_heat_W', 'W', 1), ('Q_glass_to_room_W', 'W', 1), ('Q_rad_emit_pan_W', 'W', 1),
    ('capture_pct', '%', 2), ('mass_imbalance_pct', '%', 4), ('energy_imbalance_pct', '%', 3), ('scalar_imbalance_pct', '%', 3),
    ('monitor_T_glass_last_pk2pk', 'K', 3), ('monitor_T_exhaust_last_pk2pk', 'K', 3), ('monitor_s_glass_last_pk2pk', '', 4),
    ('ncells', '', None), ('iterations', '', None),
]
UNITS = {k: u for k, u, n in KEYS}


def record(m):
    out = {}
    for k, u, n in KEYS:
        v = m.get(k)
        out[k] = rr(v, n) if n is not None else v
    out['residuals_final'] = {k: float('%.2e' % v) for k, v in m.get('residuals_final', {}).items() if k in ('Ux', 'Uz', 'h', 'p_rgh', 'k', 'omega', 's')}
    hist = m.get('stage_history', [])
    out['s_dome_history'] = [[h['iters'], round(h['s_dome'], 4)] for h in hist if 's_dome' in h]
    return out


def recirc_loop(m, f):
    """Closed loop when a share f of the make-up air is the lid's own (filtered) exhaust (ESTIMATE): the lid adds
    dT = T_exh - T_room to the air it breathes, so T_makeup - T_room = f dT / (1 - f) and T_exh - T_room = dT / (1 - f);
    the vapour added per pass comes round the same way (the make-up air carries f / (1 - f) times it).  Assumes the
    lid's heat pick-up does not depend on the make-up temperature (slightly pessimistic) and that nothing condenses."""
    import finalpost
    p = ig.params()
    dT = m['T_exhaust_massavg_C'] - 25.0
    Tm = 25.0 + f * dT / (1 - f)
    Te = 25.0 + dT / (1 - f)
    s_add = f / (1 - f)
    wd = float(finalpost.mixing_ratio(p, m['s_dome_volavg'] + s_add))
    xd = wd / (wd + finalpost.EPS_W)
    we = float(finalpost.mixing_ratio(p, 1.0 + s_add))
    xe = we / (we + finalpost.EPS_W)
    return dict(recirculated_share_of_makeup=f, T_makeup_C=rr(Tm, 1), T_exhaust_C=rr(Te, 1),
                T_cart_inlet_C=rr(m['T_cart_inlet_massavg_C'] + (Te - m['T_exhaust_massavg_C']), 1),
                dome_dewpoint_C=rr(float(finalpost.dew_point_w(xd * p['p_amb'])), 1),
                exhaust_dewpoint_C=rr(float(finalpost.dew_point_w(xe * p['p_amb'])), 1))


def md_table(header, rows):
    out = ['| ' + ' | '.join(header) + ' |', '| ' + ' | '.join(['---'] * len(header)) + ' |']
    for r_ in rows:
        out.append('| ' + ' | '.join('' if v is None else str(v) for v in r_) + ' |')
    return '\n'.join(out)


def f1(x, n=1):
    if x is None:
        return '-'
    if isinstance(x, bool):
        return 'yes' if x else 'no'
    return ('%.' + str(n) + 'f') % x


# ----------------------------------------------------------------------------------------------------
LADDER = [
    # name, short label, change (plain words)
    ('fix_int_base', '1. Baseline', '10.2 as written: 2.0 mm nozzle at r 76, solid drum to z -36, flange r 64-74, perforated cone (64,-36)-(60,-43), dish r < 60'),
    ('fix_int_noz3', '2. Nozzle 3.0 mm', 'exit gap 3.0 mm (jet 2.7 m/s)'),
    ('fix_int_step50', '3a. Step at r 50', 'perforated cone moved inboard to (50,-36)-(46,-43), flange r 50-74, dish r < 46 (cone 24 cm2)'),
    ('fix_int_step40', '3b. Step at r 40', 'perforated cone at (40,-36)-(36,-43), flange r 40-74, dish r < 36 (cone 19 cm2)'),
    ('fix_int_noz15', '4. Nozzle 1.5 mm', 'exit gap 1.5 mm (jet 5.4 m/s)'),
    ('fix_int_lip8', '5. Lip 8 mm longer', 'jet exit at r 84 (slot held 4.5 mm to r 76, taper to the 2.0 mm land r 81.5-84)'),
    ('fix_int_ring', '6. Hole ring r 118', 'baseline + 12 holes 10 mm through the glass at r 118'),
    ('fix_int_step50w', '3c. Step at r 50, wide cone (lead)', 'perforated cone (50,-36)-(41,-43), 32.6 cm2; flange r 50-74; dish r < 41'),
]


def ladder_rows(names_present):
    rows = []
    for nm, lab, ch in LADDER:
        m = load(nm)
        if m is None:
            continue
        c = criteria(m)
        ok = all(c.values())
        rows.append(dict(name=nm, label=lab, change=ch, metrics=m, criteria=c, meets_all_medium=ok))
    return rows


def ladder_table(rows, final_m):
    hdr = ['Case', 'Change', 'Short-circuit (%)', 'Beyond r 120 or below dish (%)', 'Lowest make-up path z (mm)',
           'Dome flushing (L/s)', 'Effective air change (s)', 'Dome dew point (C)', 'Glass condensation margin (K)',
           'Dome p mean / least neg. (Pa)', 'Room to core (Pa)', 'Band dp (Pa)', 'Exhaust (C)', 'Glass mean / max (C)', 'Verdict']
    out = []
    fm = final_m
    out.append(['final_Q4 (failed final geometry, for reference)', 'section 8 layout, band beside the slot exit',
                f1(fm['short_circuit_pct'], 0), f1(fm['makeup_frac_rmax_below_120_pct'] and 100 - fm['makeup_frac_rmax_below_120_pct'] or 0.0, 0)
                + ' / ' + f1(fm['makeup_frac_below_tray_pct'], 0), f1(fm['makeup_zmin_lowest_mm'], 1), f1(fm['Q_effective_dome_Ls'], 2),
                f1(fm['air_change_time_effective_s'], 1), f1(fm['dewpoint_dome_mean_C'], 0),
                f1(fm['condensation_margin_by_wall']['glass']['min_margin_K'], 0),
                '%s / %s' % (f1(fm['p_dome_volavg_Pa'], 1), f1(fm['p_least_negative_glass_or_rim_Pa'], 1)), f1(fm['dp_room_to_outlet_static_Pa'], 0),
                f1(fm['dp_band_Pa'], 1), f1(fm['T_exhaust_massavg_C'], 1),
                '%s / %s' % (f1(fm['T_glass_areaavg_C'], 1), f1(fm['T_glass_max_C'], 1)), 'fails'])
    for r_ in rows:
        m = r_['metrics']
        failed = [k for k, v in r_['criteria'].items() if not v]
        verdict = 'meets all Medium criteria' if not failed else 'fails: ' + ', '.join(CRIT_LABEL[k] for k in failed)
        out.append(['%s (`%s`)' % (r_['label'], r_['name']), r_['change'], f1(m['short_circuit_pct'], 1),
                    f1(m['makeup_frac_r120_or_below_dish_pct'], 0), f1(m['makeup_zmin_lowest_mm'], 1), f1(m['Q_effective_dome_Ls'], 2),
                    f1(m['air_change_time_effective_s'], 2), f1(m['dewpoint_dome_mean_C'], 1), f1(m['condensation_margin_glass_K'], 1),
                    '%s / %s' % (f1(m['p_dome_volavg_Pa'], 1), f1(m['p_least_negative_glass_or_rim_Pa'], 1)), f1(m['dp_room_to_core_Pa'], 0),
                    f1(m['dp_band_Pa'], 1), f1(m['T_exhaust_massavg_C'], 1),
                    '%s / %s' % (f1(m['T_glass_areaavg_C'], 1), f1(m['T_glass_max_C'], 1)), verdict])
    return md_table(hdr, out)


CRIT_LABEL = dict(short_circuit_le_20pct='short-circuit <= 20 %', half_or_more_beyond_r120_or_below_dish='half beyond r 120 or below the dish',
                  flushing_ge_2Lps='flushing >= 2 L/s', dome_dewpoint_le_65C='dome dew point <= 65 C',
                  glass_condensation_margin_ge_5K='glass margin >= 5 K', containment_100pct='containment 100 %',
                  dome_suction_ge_5Pa_at_low='suction >= 5 Pa at Low')


def case_desc(name):
    import interior_queue as q
    for nm, lab, ch in LADDER:
        if nm == name:
            return lab + ': ' + ch
    if name in q.MATRIX:
        return q.MATRIX[name][2]
    return name


def winner_geometry(name, m):
    import interior_run
    p = interior_run.load_params(os.path.join(CASES, name))
    g = ig.describe(p)
    g['case'] = name
    g['variant'] = p.get('variant')
    g['status'] = 'CFD result of the interior fix study (axisymmetric RANS); estimates until measured on the Rev A smoke test'
    g['porous_models'] = dict(
        pleat_pack=dict(darcy_axial_1_per_m2=p['pack_dax'], transverse_to_axial=p['pack_trans'], basis='F9/E10-low glass 46 Pa at 5.3 cm/s, 23 C, '
                        '0.108 m2 net media, pleat-channel factor 1.082'),
        honeycomb=dict(darcy_axial_1_per_m2=p['hc_d'], forchheimer_axial_1_per_m=p['hc_f'], basis='200 cpsi, wall 0.30 mm, 66 x 22 mm, fRe 28.45, K 1.0'),
        perforated_cone=dict(darcy_1_per_m2=p['band_d'], forchheimer_1_per_m=p['band_f'], layer_thickness_mm=ig.derived(p)['layer_t'],
                             K_inertial_on_gross_area=p['band_K_inertial'], basis='40 % open, 0.35 mm sheet, 3 mm holes + 2 x 40-mesh (wire 0.18 mm)'),
        makeup_entry=dict(K_on_annulus_velocity=p['entry_K'], basis='shadow gap K0.5 on 19.3 cm2 + under-deck friction + turn into the annulus K0.5 + slot posts K0.3'),
    )
    g['performance_medium'] = {k: rr(m[k], 2) for k in ('u_slot_exit_bulk_ms', 'p_dome_volavg_Pa', 'dp_band_Pa', 'dp_pack_Pa', 'dp_honeycomb_Pa',
                                                      'dp_room_to_core_Pa', 'dp_room_to_outlet_static_Pa', 'Q_effective_dome_Ls',
                                                      'short_circuit_pct', 'makeup_frac_r120_or_below_dish_pct')}
    d = ig.derived(p)
    g['summary_for_cad'] = dict(
        step_r=p['step_r'], step_dr=p['step_dr'], step_dz=p['step_dz'],
        perforated_cone_top=[p['step_r'], p['flange_z']], perforated_cone_bottom=[p['step_r'] - p['step_dr'], p['flange_z'] - p['step_dz']],
        cone_gross_area_cm2=round(d['cone_area_cm2'], 2), cone_open_area_modelled_cm2=round(0.40 * d['cone_area_cm2'], 2),
        perforation_modelled='uniform porous layer over the whole cone, 40 % open plate (K 8.37) + 2 x 40-mesh sleeve; no discrete hole rows',
        perforation_cad='R1.5 T2.0 (51 % open), holes in the middle 5 mm of the 7 mm drop, 0.35 mm sheet: about 13 cm2 open on the wide cone (lead update 3), '
                        'the same open area as modelled (0.40 x gross); the mesh sleeve then sees a higher local approach velocity (band loss estimated up to about 20 % higher)',
        dish_r_max=p['step_r'] - p['step_dr'], dish_top_z=d['dish_top'], dish_underside_z=p['dish_z'],
        flange_r=[p['step_r'], p['drum_r']], flange_underside_z=p['flange_z'], flange_top_z=d['flange_top'],
        drum_outer_r=p['drum_r'], drum_solid_from_lip_to_z=p['flange_z'],
        nozzle_exit_gap_normal_mm=p['noz_gap'], lip_r=p['lip_r'], lip_thickness_mm=p['lip_t'], land_r=[p['taper_r1'], p['lip_r']],
        taper_start_r=p['taper_r0'], cap_cone_from=[p['ann_ro'], p['cap_z']], cap_cone_slope=p['cone_slope'],
        pleat_field_r=p['pack_r'], pack_z=[p['pack_bot_z'], p['pack_top_z']], seat_plane_z=p['seat_z'],
        food_headroom_under_dish_mm=p['dish_z'] - p['seat_z'], food_headroom_under_flange_mm=p['flange_z'] - p['seat_z'],
        glass_hole_ring_used=False)
    g['as_modelled'] = dict(
        flange_underside_z='-36.0 flat from r %g to r %g (1.0 mm plate)' % (p['step_r'], p['drum_r']),
        perforated_cone='(%g, %g) to (%g, %g), %.1f cm2 gross, uniform porous layer 40 %% open = %.2f cm2 open, plus 2 x 40-mesh over the whole cone'
                        % (p['step_r'], p['flange_z'], p['step_r'] - p['step_dr'], p['flange_z'] - p['step_dz'], d['cone_area_cm2'], 0.40 * d['cone_area_cm2']),
        dish='r < %g, underside z %g, 1.0 mm plate' % (p['step_r'] - p['step_dr'], p['dish_z']),
        dirty_plenum='4.0 mm over the flange, 11.0 mm over the dish',
        nozzle='2.0 mm normal to the glass, continuous land r 73.5-76 (no ribs), exit area 2 pi 76 x 2.0 = %.2f cm2, contraction from 5.2 mm at r 68' % (2 * math.pi * 76 * 2.0 / 100),
        cap_cone='(42, -13.5), slope -0.125 to r 68, cubic contraction of the normal gap to r 73.5',
        clean_plenum_entry_cm2=round(2 * math.pi * p['chim_ri'] * (d['hc_bot'] - p['pack_top_z']) / 100, 2),
        hub_annulus_cm2='13.56 (ribs omitted)')
    g['as_built'] = dict(
        source='cad/out_v4/checks.txt and cad/PARAMS_v4.md (CAD V4, lead decisions 12.2)',
        flange_underside_z='-36.0 at r 50 falling 1.0 mm to -37.0 at r 74 (drain slope, no lip at the cone top)',
        perforated_cone='(50, -36) to (41, -43), 38 deg from horizontal, 11.40 mm slant, 32.6 cm2 gross; R1.5 T2.0, 5 rows, 717 holes in an 8.75 mm band, '
                        '0.35 mm sheet: 12.67 cm2 open (39 % of the cone); 2 x 40-mesh sleeve inside, mesh face 28.68 cm2',
        dish='r < 41 (dia 82), underside z -43',
        dirty_plenum='4.65 mm at r 50 rising to 5.65 mm at r 74; 11.6 mm over the dish',
        nozzle='2.00 mm at the lip crest r 75.5, 12 ribs 1.0 mm wide touching the glass: 9.25 cm2 net (about 4.3 m/s at Medium against 4.1 m/s modelled)',
        cap_cone='straight (42, -13.5) to (74, -17.9), slot 4.10 mm at r 74, lip crest z -16.54',
        clean_plenum_entry_cm2=15.03, hub_annulus_cm2='13.17 net of 6 ribs')
    g['as_built_vs_model'] = [
        'flange underside slopes 1 mm outward as built (flat in the model): dirty plenum 4.65-5.65 mm instead of 4.0 mm, a little less pack-feed loss; '
        'the dome side changes by 1 mm at the drum, not expected to move the jet',
        'cone open area 12.67 cm2 as built against 13.0 cm2 modelled (-2.5 %): about 0.7 Pa more by area ratio (estimate); the real holes sit in the middle '
        '8.75 mm of the 11.4 mm slant, the model spreads them over the whole cone',
        'nozzle 9.25 cm2 net of 12 ribs as built against 9.55 cm2 continuous in the model: jet about 3 % faster on average, with 12 narrow wakes behind '
        'the ribs that an axisymmetric model cannot show',
        'cap cone and contraction differ in detail (model: contraction from r 68; CAD: straight cone to r 74, then the lip crest at r 75.5); exit gap 2.0 mm in both',
        'clean-plenum entry 15.0 cm2 as built against 13.5 cm2 modelled: core loss about 1 Pa lower as built (estimate); no effect on the dome',
    ]
    g['units'] = 'mm, cm2, m/s, Pa, L/s, %'
    return g


def conv_row(name, m):
    rf = m.get('residuals_final', {})
    hist = [h for h in m.get('stage_history', []) if 's_dome' in h]
    drift = None
    if len(hist) >= 3:
        drift = 100.0 * (hist[-1]['s_dome'] - hist[-3]['s_dome']) / hist[-1]['s_dome']
    return [name, m['ncells'], m['iterations'], f1(m['mass_imbalance_pct'], 4), f1(m['energy_imbalance_pct'], 3), f1(m['scalar_imbalance_pct'], 3),
            f1(m.get('monitor_T_glass_last_pk2pk'), 3), f1(m.get('monitor_T_exhaust_last_pk2pk'), 3),
            f1(drift, 2) if drift is not None else '-', '%.1e / %.1e / %.1e' % (rf.get('Ux', np.nan), rf.get('h', np.nan), rf.get('p_rgh', np.nan))]


def main_table(cases):
    """Full results of selected cases: columns = cases."""
    rows = [
        ('Exhaust flow Q (L/s at 25 C)', 'Q_out_Ls', 2), ('Make-up through the hub / ring / seat seepage (L/s)', None, None),
        ('Nozzle exit bulk / peak speed (m/s)', None, None),
        ('Short-circuit, never beyond r 90 mm (% of make-up)', 'short_circuit_pct', 1),
        ('Never beyond r 100 / 110 mm (%)', None, None),
        ('Passes r 120 (%)', 'makeup_frac_beyond_r120_pct', 1), ('Goes below the dish, z < -43 (%)', 'makeup_frac_below_dish_pct', 1),
        ('Passes r 120 or goes below the dish (%)', 'makeup_frac_r120_or_below_dish_pct', 1),
        ('Lowest point of any make-up path (z, mm)', 'makeup_zmin_lowest_mm', 1),
        ('Wall jet attached to r (mm)', 'walljet_attached_to_r_mm', 1),
        ('Dome volume (L)', 'V_dome_L', 2), ('Dome mean fume (1 = mixed exhaust)', 's_dome_volavg', 3),
        ('Dome flushing flow Q / s_dome (L/s)', 'Q_effective_dome_Ls', 2), ('Effective air change (s)', 'air_change_time_effective_s', 2),
        ('Nominal air change V / Q (s)', 'air_change_time_nominal_s', 2), ('Fume on the glass, mean', 's_glass_areaavg', 3),
        ('Dome dew point, mean (C)', 'dewpoint_dome_mean_C', 1), ('Dome volume above saturation (%)', 'dome_volume_above_saturation_pct', 2),
        ('Dome RH, mass mean / max (%)', None, None),
        ('Condensation margin, glass (K)', 'condensation_margin_glass_K', 1), ('Condensation margin, lowest dome wall (K)', 'condensation_margin_min_dome_walls_K', 1),
        ('Cartridge inlet RH (%) / dew point (C)', None, None), ('Exhaust dew point (C)', 'dewpoint_exhaust_C', 1),
        ('Water that must condense in the lid (g/s)', 'water_must_condense_gs', 3),
        ('Dome pressure, mean (Pa)', 'p_dome_volavg_Pa', 2), ('Least negative point on glass or rim (Pa)', 'p_least_negative_glass_or_rim_Pa', 2),
        ('Backflow at any opening (L/s)', 'backflow_total_Ls', 4), ('Capture (% of the fume)', 'capture_pct', 2),
        ('Perforated cone + mesh dp (Pa)', 'dp_band_Pa', 1), ('Pleat pack dp (Pa)', 'dp_pack_Pa', 1), ('Honeycomb dp (Pa)', 'dp_honeycomb_Pa', 1),
        ('Room to core dp (room to the chimney foot, Pa)', 'dp_room_to_core_Pa', 1), ('Room to outlet dp (incl. honeycomb, Pa)', 'dp_room_to_outlet_static_Pa', 1),
        ('Cartridge inlet (pack underside) mean / max (C)', None, None), ('Exhaust mean (C)', 'T_exhaust_massavg_C', 1),
        ('Dome air mean (C)', 'T_dome_volavg_C', 1), ('Glass inner mean / max (C)', None, None), ('Glass outer max (C)', 'T_glass_outer_max_C', 1),
        ('Flange underside mean / max (C)', None, None), ('Dish underside mean / max (C)', None, None),
        ('Drum outer wall mean (C)', 'T_drum_areaavg_C', 1), ('Hub / nut mean (C)', None, None), ('Rim silicone max (C)', 'T_rim_silicone_max_C', 1),
        ('Heat to air (W)', 'Q_air_heat_W', 1), ('Glass heat to the room (W)', 'Q_glass_to_room_W', 1),
    ]
    hdr = ['Quantity'] + [lab for lab, m in cases]
    out = []
    for lab, k, n in rows:
        r_ = [lab]
        for _, m in cases:
            if k is not None:
                r_.append(f1(m.get(k), n) if not isinstance(m.get(k), bool) else f1(m.get(k)))
                continue
            if lab.startswith('Make-up through'):
                r_.append('%s / %s / %s' % (f1(m['Q_makeup_Ls'], 2), f1(m['Q_ring_Ls'], 2), f1(m['Q_seep_Ls'], 2)))
            elif lab.startswith('Nozzle exit'):
                r_.append('%s / %s' % (f1(m['u_slot_exit_bulk_ms'], 2), f1(m['u_slot_exit_peak_ms'], 2)))
            elif lab.startswith('Never beyond r 100'):
                r_.append('%s / %s' % (f1(m['makeup_frac_rmax_below_100_pct'], 1), f1(m['makeup_frac_rmax_below_110_pct'], 1)))
            elif lab.startswith('Dome RH'):
                r_.append('%s / %s' % (f1(m['RH_dome_massavg_pct'], 0), f1(m['RH_dome_max_pct'], 0)))
            elif lab.startswith('Cartridge inlet RH'):
                r_.append('%s / %s' % (f1(m['RH_cart_inlet_pct'], 0), f1(m['dewpoint_cart_inlet_C'], 1)))
            elif lab.startswith('Cartridge inlet (pack'):
                r_.append('%s / %s' % (f1(m['T_cart_inlet_massavg_C'], 1), f1(m['T_cart_inlet_max_C'], 1)))
            elif lab.startswith('Glass inner'):
                r_.append('%s / %s' % (f1(m['T_glass_areaavg_C'], 1), f1(m['T_glass_max_C'], 1)))
            elif lab.startswith('Flange'):
                r_.append('%s / %s' % (f1(m['T_flange_areaavg_C'], 1), f1(m['T_flange_max_C'], 1)))
            elif lab.startswith('Dish'):
                r_.append('%s / %s' % (f1(m['T_dish_areaavg_C'], 1), f1(m['T_dish_max_C'], 1)))
            elif lab.startswith('Hub'):
                r_.append('%s / %s' % (f1(m['T_hub_areaavg_C'], 1), f1(m['T_nut_areaavg_C'], 1)))
        out.append(r_)
    return md_table(hdr, out)


def build(winner):
    final_m = load('final_Q4', os.path.join(CFD, 'cases'))
    rows = ladder_rows(None)
    wm = load(winner)
    checks = {}
    for suf, lab in (('_hot', 'started from a still, hot dome'), ('_sc', 'started from the short-circuited final_Q4 field'),
                     ('_fine', 'finer mesh (sizes / 1.5)'), ('_Q3', 'Low 3 L/s'), ('_Q6', 'High 6 L/s')):
        m = load(winner + suf)
        checks[suf[1:]] = dict(name=winner + suf, label=lab, metrics=m)
    m_low = checks['Q3']['metrics']
    crit = criteria(wm, m_low)
    hyst = {}
    for k in ('hot', 'sc', 'fine'):
        m = checks[k]['metrics']
        if m is None:
            continue
        hyst[k] = {key: dict(winner=rr(wm[key], 3), check=rr(m[key], 3), diff=rr(m[key] - wm[key], 3))
                   for key in ('short_circuit_pct', 'makeup_frac_r120_or_below_dish_pct', 'Q_effective_dome_Ls', 's_dome_volavg',
                               'dewpoint_dome_mean_C', 'T_exhaust_massavg_C', 'T_glass_areaavg_C', 'T_glass_max_C', 'p_dome_volavg_Pa',
                               'walljet_attached_to_r_mm', 'makeup_zmin_lowest_mm', 'condensation_margin_glass_K')}
    if 'hot' in hyst and 'sc' in hyst:
        crit['no_hysteresis'] = all(abs(hyst[k]['Q_effective_dome_Ls']['diff']) < 0.1 and abs(hyst[k]['short_circuit_pct']['diff']) < 5
                                    for k in ('hot', 'sc'))
    doc = dict(
        title='PanHalo V2 interior airflow fix study (lead decisions section 10)',
        generated=time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()),
        frame='r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up; axisymmetric',
        status='CFD estimates (steady RANS, axisymmetric); to be confirmed by the Rev A smoke test',
        winner=winner, winner_variant=load_variant(winner),
        criteria_10_5=crit, criteria_met=all(crit.values()),
        ladder=[dict(name=r_['name'], label=r_['label'], change=r_['change'], criteria=r_['criteria'], meets_all_medium=r_['meets_all_medium'],
                     results=record(r_['metrics'])) for r_ in rows],
        winner_checks={k: dict(name=v['name'], label=v['label'], results=record(v['metrics']) if v['metrics'] else None) for k, v in checks.items()},
        hysteresis_and_mesh=hyst,
        failed_final_reference=dict(name='final_Q4', short_circuit_pct=final_m['short_circuit_pct'], Q_effective_dome_Ls=rr(final_m['Q_effective_dome_Ls'], 2),
                                    air_change_time_effective_s=rr(final_m['air_change_time_effective_s'], 1),
                                    dewpoint_dome_mean_C=rr(final_m['dewpoint_dome_mean_C'], 1), T_exhaust_massavg_C=rr(final_m['T_exhaust_massavg_C'], 1),
                                    T_glass_areaavg_C=rr(final_m['T_glass_areaavg_C'], 1), T_glass_max_C=rr(final_m['T_glass_max_C'], 1),
                                    p_dome_volavg_Pa=rr(final_m['p_dome_volavg_Pa'], 2), dp_room_to_core_Pa=rr(final_m['dp_room_to_outlet_static_Pa'], 1)),
        recirculation_included={str(f): recirc_loop(wm, f) for f in (0.10, 0.25)},
        units={k: UNITS[k] for k in UNITS},
    )
    return doc, rows, checks, final_m


def load_variant(name):
    try:
        return json.load(open(os.path.join(CASES, name, 'params.json'))).get('variant')
    except Exception:
        return None


def write(winner, text):
    """text: dict of narrative blocks (interior_text.TEXT), formatted with the numbers below."""
    doc, rows, checks, final_m = build(winner)
    wm = load(winner)
    doc['narrative'] = {k: v for k, v in text.items()}
    extra = {}
    for nm in EXTRA_CASES:
        m = load(nm)
        if m is not None:
            extra[nm] = dict(label=EXTRA_CASES[nm], results=record(m))
    doc['other_cases'] = extra
    doc['hand_checks'] = json.load(open(os.path.join(CASES, '_interior_hand_checks.json'))) \
        if os.path.exists(os.path.join(CASES, '_interior_hand_checks.json')) else None
    with open(os.path.join(FIX, 'interior_results.json'), 'w') as fh:
        json.dump(doc, fh, indent=1, default=float)
    g = winner_geometry(winner, wm)
    with open(os.path.join(FIX, 'winner_geometry.json'), 'w') as fh:
        json.dump(g, fh, indent=1, default=float)
    return doc, rows, checks, final_m


EXTRA_CASES = {
    'fix_int_step50_hot': 'step at r 50, started from a still hot dome (hysteresis check)',
    'fix_int_step50_sc': 'step at r 50, started from the short-circuited final_Q4 field (hysteresis check)',
    'fix_int_step50w': 'step at r 50 with a wider cone (50,-36)-(41,-43)',
    'fix_int_step50_Q3': 'step at r 50, Low 3 L/s',
    'fix_int_step50_Q6': 'step at r 50, High 6 L/s',
    'fix_int_step50_10in': 'step at r 50, 10 in pan (seat r 128)',
    'fix_int_step50_fl38': 'step at r 50, flange 2 mm lower',
    'fix_int_step50_fine': 'step at r 50, finer mesh',
    'fix_int_base_Q3': 'baseline, Low 3 L/s',
    'fix_int_base_10in': 'baseline, 10 in pan',
    'fix_int_noz15': '1.5 mm nozzle',
}


VARIANT_ROWS = [
    # name, label, change
    ('fix_int_base', '1. Baseline (10.2 as written)', '2.0 mm nozzle at r 76; perforated cone (64,-36)-(60,-43), 31.4 cm2; dish r < 60'),
    ('fix_int_noz3', '2. Nozzle 3.0 mm (neighbour)', 'exit gap 3.0 mm, jet 2.7 m/s'),
    ('fix_int_step50', '3a. Step inboard at r 50', 'cone (50,-36)-(46,-43), 24.3 cm2; flange r 50-74; dish r < 46'),
    ('fix_int_step40', '3b. Step inboard at r 40', 'cone (40,-36)-(36,-43), 19.2 cm2; flange r 40-74; dish r < 36'),
    ('fix_int_noz15', '4. Nozzle 1.5 mm', 'exit gap 1.5 mm, jet 5.4 m/s (step at r 64)'),
    ('fix_int_step50w', '3c. Step at r 50, wide cone (lead)', 'cone (50,-36)-(41,-43), 32.6 cm2; flange r 50-74; dish r < 41'),
]


def variant_table():
    hdr = ['Variant', 'Change', 'Short-circuit (%)', 'Smoke reaching the glass (fume at the glass, 1 = exhaust level)',
           'Wall jet on the glass to r (mm)', 'Passes r 120 / below the dish (%)', 'Lowest fresh-air path z (mm)',
           'Dome flushing (L/s)', 'Air change (s)', 'Dome dew point (C)', 'Glass margin (K)', 'Glass mean / max (C)',
           'Dome p (Pa)', 'Cone + mesh dp (Pa)', 'Room to core (Pa)', 'Iterations / start']
    out = []
    fm = load('final_Q4', os.path.join(CFD, 'cases'))
    out.append(['final_Q4 (failed final geometry)', 'band 0.7 mm below the slot exit', f1(fm['short_circuit_pct'], 0), f1(fm['s_glass_areaavg'], 2),
                f1(fm['walljet_attached_to_r_mm'], 0), '0 / 0', f1(fm['makeup_zmin_lowest_mm'], 0), f1(fm['Q_effective_dome_Ls'], 2),
                f1(fm['air_change_time_effective_s'], 1), f1(fm['dewpoint_dome_mean_C'], 0),
                f1(fm['condensation_margin_by_wall']['glass']['min_margin_K'], 0), '%s / %s' % (f1(fm['T_glass_areaavg_C'], 0), f1(fm['T_glass_max_C'], 0)),
                f1(fm['p_dome_volavg_Pa'], 1), f1(fm['dp_band_Pa'], 1), f1(fm['dp_room_to_outlet_static_Pa'], 0), '4200 / rest'])
    for nm, lab, ch in VARIANT_ROWS:
        m = load(nm)
        if m is None:
            continue
        start = 'rest' if nm in ('fix_int_base', 'fix_int_noz3', 'fix_int_step50') else 'base map'
        if nm == 'fix_int_step50w':
            start = 'step50 map'
        out.append([lab + ' `' + nm + '`', ch, f1(m['short_circuit_pct'], 1), f1(m['s_glass_areaavg'], 3), f1(m['walljet_attached_to_r_mm'], 0),
                    '%s / %s' % (f1(m['makeup_frac_beyond_r120_pct'], 0), f1(m['makeup_frac_below_dish_pct'], 0)), f1(m['makeup_zmin_lowest_mm'], 0),
                    f1(m['Q_effective_dome_Ls'], 2), f1(m['air_change_time_effective_s'], 2), f1(m['dewpoint_dome_mean_C'], 1),
                    f1(m['condensation_margin_glass_K'], 1), '%s / %s' % (f1(m['T_glass_areaavg_C'], 1), f1(m['T_glass_max_C'], 1)),
                    f1(m['p_dome_volavg_Pa'], 1), f1(m['dp_band_Pa'], 1), f1(m['dp_room_to_core_Pa'], 1), '%d / %s' % (m['iterations'], start)])
    return md_table(hdr, out)


def check_table(cases):
    """cases: list of (label, name)."""
    keys = [('Short-circuit (%)', 'short_circuit_pct', 1), ('Fume at the glass (1 = exhaust)', 's_glass_areaavg', 3),
            ('Wall jet on the glass to r (mm)', 'walljet_attached_to_r_mm', 1), ('Passes r 120 (%)', 'makeup_frac_beyond_r120_pct', 1),
            ('Lowest fresh-air path z (mm)', 'makeup_zmin_lowest_mm', 1), ('Dome flushing (L/s)', 'Q_effective_dome_Ls', 2),
            ('Dome mean fume', 's_dome_volavg', 3), ('Dome dew point (C)', 'dewpoint_dome_mean_C', 1),
            ('Glass mean (C)', 'T_glass_areaavg_C', 1), ('Glass max (C)', 'T_glass_max_C', 1), ('Exhaust (C)', 'T_exhaust_massavg_C', 1),
            ('Dome p mean (Pa)', 'p_dome_volavg_Pa', 2), ('Room to core (Pa)', 'dp_room_to_core_Pa', 1), ('Cells', 'ncells', None),
            ('Iterations', 'iterations', None)]
    ms = [(lab, load(nm)) for lab, nm in cases]
    ms = [(lab, m) for lab, m in ms if m is not None]
    hdr = ['Quantity'] + [lab for lab, m in ms]
    rows = []
    for lab, k, n in keys:
        rows.append([lab] + [(f1(m.get(k), n) if n is not None else str(m.get(k))) for _, m in ms])
    return md_table(hdr, rows)


def criteria_table(m, m_low):
    c = criteria(m, m_low)
    rows = [
        ['Short-circuit of the make-up air', '20 % or less', f1(m['short_circuit_pct'], 1) + ' %', c['short_circuit_le_20pct']],
        ['Make-up air passing r 120 or going below the dish before it enters the basket', 'half or more',
         '%s %% (r 120: %s %%, below the dish: %s %%)' % (f1(m['makeup_frac_r120_or_below_dish_pct'], 1), f1(m['makeup_frac_beyond_r120_pct'], 1),
                                                       f1(m['makeup_frac_below_dish_pct'], 1))   # review 2026-11-23: 1 decimal (99.5 was printed as 100), c['half_or_more_beyond_r120_or_below_dish']],
        ['Effective dome flushing', '2 L/s or more (12.2 item 5: 1.8 L/s or more with a dew point of 60 C or lower and a glass margin of 5 K or more; 1.79 L/s counts as met)',
         f1(m['Q_effective_dome_Ls'], 2) + ' L/s (finer mesh about 5 % lower)', '%s as written; %s' % ('met' if m['Q_effective_dome_Ls'] >= 2.0 else 'not met',
                                                                                 'met as ruled (12.2 item 5)' if (round(m['Q_effective_dome_Ls'], 2) >= 1.79 and m['dewpoint_dome_mean_C'] <= 60) else 'not met as ruled')],
        ['Dome dew point (dome mean)', '65 C or lower', f1(m['dewpoint_dome_mean_C'], 1) + ' C', c['dome_dewpoint_le_65C']],
        ['Condensation margin on the glass (local: wall temperature minus the dew point of the air next to it, lowest point)', '5 K or more',
         f1(m['condensation_margin_glass_K'], 1) + ' K', c['glass_condensation_margin_ge_5K']],
        ['Containment', '100 %', 'capture %s %%, backflow %s L/s, highest pressure on glass or rim %s Pa' % (f1(m['capture_pct'], 1), f1(m['backflow_total_Ls'], 3),
                                                                                                         f1(m['p_least_negative_glass_or_rim_Pa'], 1)), c['containment_100pct']],
    ]
    rows.append(['Fume level at the glass (added by 12.2 item 5)', '0.1 or less of the exhaust level', f1(m['s_glass_areaavg'], 3), m['s_glass_areaavg'] <= 0.1])
    rows.append(['Air-wash jet attached along the glass (added by 12.2 item 5)', 'to r 115 or beyond', 'r ' + f1(m['walljet_attached_to_r_mm'], 0),
                 m['walljet_attached_to_r_mm'] >= 115.0])
    if m_low is not None:
        rows.append(['Dome suction at Low (least negative point on glass or rim; the Low run is on step50, same pattern)', '5 Pa or more', f1(-m_low['p_least_negative_glass_or_rim_Pa'], 1) + ' Pa',
                     c['dome_suction_ge_5Pa_at_low']])
    return md_table(['Criterion (10.5)', 'Target', 'Winner, Medium', 'Met'], [[a, b, cc, (f1(d) if isinstance(d, bool) else d)] for a, b, cc, d in rows])


def pack_table(names):
    hdr = ['Case', 'Pack dp (Pa)', 'Share of the pack flow through the outer half of the pack area (%)', 'Highest local face flux / mean (at r, mm)',
           'Lowest local face flux / mean', 'Cone + mesh dp (Pa)', 'Mean approach speed on the cone (m/s)', 'Share of the cone inflow through its upper half (%)']
    rows = []
    for lab, nm in names:
        m = load(nm)
        if m is None or 'pack_inflow_outer_half_area_pct' not in m:
            continue
        rows.append([lab, f1(m['dp_pack_Pa'], 1), f1(m['pack_inflow_outer_half_area_pct'], 1),
                     '%s (%s)' % (f1(m['pack_face_flux_max_over_mean'], 2), 'centre' if m['pack_face_flux_max_at_r_mm'] < 12 else 'r %s' % f1(m['pack_face_flux_max_at_r_mm'], 0)), f1(m['pack_face_flux_min_over_mean'], 2),
                     f1(m['dp_band_Pa'], 1), f1(m['band_face_velocity_mean_ms'], 2), f1(m['band_inflow_upper_half_pct'], 0)])
    return md_table(hdr, rows)


def conv_table(names):
    hdr = ['Case', 'Cells', 'Iterations', 'Mass imbalance (%)', 'Energy imbalance (%)', 'Fume imbalance (%)', 'Glass T pk-pk, last 600 it (K)',
           'Exhaust T pk-pk (K)', 'Dome fume change over the last 2 radiation stages (%)', 'Final initial residuals Ux / h / p_rgh']
    rows = []
    for nm in names:
        m = load(nm)
        if m is None:
            continue
        rows.append(conv_row(nm, m))
    return md_table(hdr, rows)


def hand_table(name):
    f = os.path.join(CASES, '_interior_hand_checks.json')
    if not os.path.exists(f):
        return ''
    h = json.load(open(f)).get(name)
    if not h:
        return ''
    lab = dict(nozzle_exit_bulk_ms='Nozzle exit bulk speed (m/s)', dome_pressure_Pa='Dome pressure, mean (Pa)', pack_dp_Pa='Pleat pack dp (Pa)',
               band_dp_Pa='Perforated cone + mesh dp (Pa)', honeycomb_dp_Pa='Honeycomb dp (Pa)', exhaust_T_C='Exhaust temperature (C)',
               dome_dewpoint_C='Dome dew point (C)', exhaust_dewpoint_C='Exhaust dew point (C)', sink_speed_20mm_ms='Speed induced by the cone 20 mm away (m/s)',
               jet_Froude_exit='Densimetric Froude number of the jet at the exit')
    rows = []
    for k, v in h.items():
        hv = v.get('hand')
        hs = ('%s to %s' % (f1(hv[0], 1), f1(hv[1], 1))) if isinstance(hv, list) else f1(hv, 2)
        rows.append([lab.get(k, k), f1(v['cfd'], 2) if v.get('cfd') is not None else '-', hs, v['method'] + ((' (compare: %s)' % v['compare']) if v.get('compare') else '')])
    return md_table(['Quantity', 'CFD', 'Hand estimate', 'Method'], rows)


def T_warm(m, Tm, frac=(0.7, 1.0)):
    """Exhaust / cartridge-inlet estimate with make-up air at Tm instead of 25 C (ESTIMATE): the 25 C-inlet value plus
    70-100 % of the make-up rise (warmer air picks up a little less heat from the pan)."""
    d = Tm - 25.0
    return [m['T_exhaust_massavg_C'] + frac[0] * d, m['T_exhaust_massavg_C'] + frac[1] * d], \
        [m['T_cart_inlet_massavg_C'] + frac[0] * d, m['T_cart_inlet_massavg_C'] + frac[1] * d]


def write_md(winner, top_note=''):
    import interior_text as tx
    doc, rows, checks, final_m = write(winner, {})
    wm = load(winner)
    m3 = load(winner + '_Q3') or load('fix_int_step50_Q3')
    hot, sc, fine = load('fix_int_step50_hot'), load('fix_int_step50_sc'), load('fix_int_step50_fine')
    s50 = load('fix_int_step50')
    base = load('fix_int_base')
    L = []
    w = L.append
    w('# PanHalo V2 interior airflow fix: does the fresh air now sweep the dome?')
    w('')
    w('Interior fix study for `docs/V2_lead_decisions.md` section 10 (10.2 baseline, 10.4 fallbacks, 10.5 criteria) with the lead\'s rulings of 23 Nov '
      '(`fix/00_LEAD_RULING_READ_ME.md`). Generated by `analysis/cfd/fix/interior_report.py` from `fix/cases/fix_int_*/metrics.json` (%s). '
      'Frame: r, z in mm, z = 0 at the glass top at the hole edge (r 46). Steady RANS (k-omega SST), buoyant air, surface radiation, axisymmetric, '
      'the reviewed set-up of the final runs. Pan floor 230 C, wall 180 C, seated rim (0.1 L/s seepage), room 25 C and 50 %% RH, 0.3 g/s of water from '
      'the pan floor. **Every temperature is for 25 C make-up air** (see "Temperatures with the real make-up air"). All numbers are estimates from a model, '
      'not measurements.' % doc['generated'])
    w('')
    if top_note:
        w(top_note)
        w('')
    return L, doc, wm, m3, hot, sc, fine, s50, base, final_m
