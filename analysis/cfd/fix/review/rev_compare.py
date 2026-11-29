#!/usr/bin/env python3
"""Independent review (2026-11-23): compare the review runs (cases fix_rev_*) with the reported coupled Medium case
and print / store the comparison tables used in review_section.md.  Runs rev_shortcircuit.py, rev_humidity.py and
rev_jet.py on every finished interior case first (if their outputs are missing)."""
import json, os, subprocess, sys
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RV = os.path.join(FIX, 'review')
CASES = os.path.join(FIX, 'cases')

INTERIOR = [('fix_cpl_Q4', 'reported: warm start from the 25 C winner'),
            ('fix_cpl_Q4_sc', 'reported: start from the short-circuited final_Q4 field'),
            ('fix_rev_Q4_hot', 'review: still, hot dome (150 C, at rest)'),
            ('fix_rev_Q4_sep', 'review: start from the separated-jet field of fix_int_base (jet off the glass at r 108)'),
            ('fix_rev_Q4_fine', 'review: mesh with all sizes / 1.5'),
            ('fix_rev_Q4_jet', 'review: nozzle 28 cells across, wall-jet cells half as coarse'),
            ('fix_rev_Q4_lam', 'review: laminar (no turbulence model)'),
            ('fix_rev_Q4_turb', 'review: make-up inflow 10 % intensity, 1 mm mixing length')]
KEYS = ['ncells', 'iterations', 'short_circuit_pct', 'makeup_frac_r120_or_below_dish_pct', 'walljet_attached_to_r_mm',
        's_glass_areaavg', 's_glass_max', 's_dome_volavg', 'Q_effective_dome_Ls', 'dewpoint_dome_mean_C', 'T_exhaust_massavg_C',
        'T_glass_areaavg_C', 'T_glass_max_C', 'T_dome_volavg_C', 'p_dome_volavg_Pa', 'p_least_negative_glass_or_rim_Pa',
        'dp_room_to_core_Pa', 'u_slot_exit_peak_ms', 'mass_imbalance_pct', 'energy_imbalance_pct', 'scalar_imbalance_pct',
        'monitor_T_exhaust_last_pk2pk', 'monitor_T_glass_last_pk2pk', 'monitor_s_glass_last_pk2pk', 'makeup_zmin_lowest_mm']


def run(script, case):
    out = os.path.join(RV, '%s_%s.json' % (script.replace('rev_', '').replace('.py', ''), case))
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(os.path.join(CASES, case, 'metrics.json')):
        subprocess.run([sys.executable, os.path.join(RV, script), case], stdout=subprocess.DEVNULL, check=False)
    return json.load(open(out)) if os.path.exists(out) else None


res = dict(interior={})
for case, label in INTERIOR:
    mf = os.path.join(CASES, case, 'metrics.json')
    if not os.path.exists(mf):
        res['interior'][case] = dict(label=label, status='not finished')
        continue
    m = json.load(open(mf))
    row = dict(label=label, **{k: m.get(k) for k in KEYS})
    sc = run('rev_shortcircuit.py', case)
    hu = run('rev_humidity.py', case)
    jt = run('rev_jet.py', case)
    if sc:
        row['review_trace_short_circuit_pct'] = sc['short_circuit_rmax_below_90_pct']
        row['review_trace_r120_or_below_dish_pct'] = sc['r120_or_below_dish_pct']
        row['review_trace_lowest_above_pan_floor_mm'] = sc['lowest_above_pan_floor_mm']
    if hu:
        row['dewpoint_volume_basis_C'] = hu['dewpoint_of_volume_mean_C']
        L = hu['layers_over_the_food']
        row['dewpoint_10_20mm_over_floor_C'] = L['10-20 mm above the pan floor']['dewpoint_C']
        row['dewpoint_20_33mm_over_floor_C'] = L['20-33 mm above the pan floor']['dewpoint_C']
    if jt:
        row['jet_nut_over_nu_max_r80_100'] = max(p_['nut_over_nu_max_in_jet'] for p_ in jt['profiles_normal_to_glass'] if 80 <= p_['r_mm'] <= 100)
        row['jet_umax_r100_ms'] = [p_['u_max_ms'] for p_ in jt['profiles_normal_to_glass'] if p_['r_mm'] == 100.0][0]
        row['jet_halfwidth_r100_mm'] = [p_['half_width_mm'] for p_ in jt['profiles_normal_to_glass'] if p_['r_mm'] == 100.0][0]
    hist = m.get('stage_history', [])
    sd = [h['s_dome'] for h in hist if h.get('stage', '').startswith(('rad', 'final'))]
    if len(sd) >= 3:
        row['s_dome_change_last_two_stages_pct'] = 100.0 * (sd[-1] - sd[-3]) / sd[-3]
    res['interior'][case] = row

EXT = ['fix_rev_a27_T30_fromB', 'fix_rev_a27_fromB', 'fix_rev_a30_Q3_T30_fromB', 'fix_rev_a27_Q3_T30_fromB', 'fix_rev_a30_lam_fromB', 'fix_rev_a30_lam_T30_fromB', 'fix_rev_ext_Q4_head',
       'fix_a25_T30_fromB', 'fix_a30_T30_fromB', 'fix_a30_fromB', 'fix_a25_fromB']
res['exterior'] = {}
for case in EXT:
    mf = os.path.join(CASES, case, 'metrics.json')
    if not os.path.exists(mf):
        res['exterior'][case] = dict(status='not finished')
        continue
    m = json.load(open(mf))
    st = json.load(open(os.path.join(CASES, case, 'ext_setup.json')))
    row = dict(label=st.get('label'), rev_deg=st['e'].get('rev_deg'), T_exh_C=st['ic'].get('T_exh_C'), Q_out=st['e'].get('Q_out'),
               start=st['e'].get('init_from'), recirc_pct_of_exhaust=m.get('recirc_pct_of_exhaust'),
               makeup_exhaust_fraction_pct=m.get('makeup_exhaust_fraction_pct'), T_makeup_C=m.get('T_makeup_C'),
               tracer_imbalance_pct=m.get('tracer_imbalance_pct'), makeup_tracer_pk2pk=m.get('monitor_s_makeup_last_pk2pk'))
    # excursions back towards the captured pattern during the run (make-up tracer monitor)
    try:
        sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
        import ext_report
        h = ext_report.history(case)        # the exterior study's own definition: upward crossings of s = 0.2 after it 100
        if h:
            row['excursions'] = h['n_excursions']
            row['makeup_tracer_max_after_it100'] = h['s_max_after_100']
            row['last_iteration_tracer_above_0p1'] = h['last_iteration_above_0p1']
    except Exception as ex:                 # noqa: BLE001
        row['history_error'] = str(ex)
    res['exterior'][case] = row
json.dump(res, open(os.path.join(RV, 'compare.json'), 'w'), indent=1, default=float)
for case, row in res['interior'].items():
    print(case, json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}))
for case, row in res['exterior'].items():
    print(case, json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}))
