#!/usr/bin/env python3
"""
Exterior fix study: collect the fix_* exterior cases into exterior_results.json, exterior_geometry.json,
exterior_results.md and the before/after figure.

    python3 ext_report.py [--figs]
"""
import argparse
import datetime
import json
import math
import os
import sys

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, FIX)
sys.path.insert(0, os.path.dirname(FIX))

import ext_fix   # noqa: E402
import ext_heat  # noqa: E402
import phgeom    # noqa: E402

CASES = ext_fix.CASES
OUT_JSON = os.path.join(FIX, 'exterior_results.json')
OUT_MD = os.path.join(FIX, 'exterior_results.md')
OUT_GEOM = os.path.join(FIX, 'exterior_geometry.json')
OUT_FIG = os.path.join(FIX, 'exterior_before_after.png')

REC = 'fix_a30_fromB'           # recommended variant, Medium (its iteration-averaged state)
BEFORE = 'fix_failed_70u'       # failed geometry at the same conditions, captured state

# report order and grouping: (group, case)
ORDER = [
    ('setup', 'fix_failed_repro'), ('setup', 'fix_failed_repro_oldbc'), ('setup', 'fix_failed_repro_hydro'),
    ('failed', 'fix_failed_70u'), ('failed', 'fix_failed_70'),
    ('baseline', 'fix_base10'), ('baseline', 'fix_base15'), ('baseline', 'fix_base20'),
    ('baseline', 'fix_base10_fromA'), ('baseline', 'fix_base15_fromB'), ('baseline', 'fix_base20_fromB'),
    ('baseline', 'fix_base15_T30'), ('baseline', 'fix_base20_T30_fromB'), ('baseline', 'fix_base15_T45'),
    ('angle', 'fix_a25_fromB'), ('angle', 'fix_a25_T30_fromB'), ('angle', 'fix_a30'), ('angle', 'fix_a30_fromB'), ('angle', 'fix_a30_cont'),
    ('a30', 'fix_a30_T45_fromB'), ('a30', 'fix_a30_T45'), ('a30', 'fix_a30_T30_fromB'), ('a30', 'fix_a30_T30'),
    ('a30', 'fix_a30_Q3_fromB'), ('a30', 'fix_a30_Q3'), ('a30', 'fix_a30_Q6_fromB'), ('a30', 'fix_a30_Q6'),
    ('a30', 'fix_a30_Q6_T45_fromB'),
    ('checks', 'fix_a30_fine_fromB'), ('checks', 'fix_duct10'), ('checks', 'fix_a30_duct_fromB'), ('checks', 'fix_a30_duct'), ('checks', 'fix_a30_hotglass'), ('checks', 'fix_a30_intglass_fromB'),
    ('checks', 'fix_a30_warmcap'), ('checks', 'fix_a30_Q3_warmcap'),
    ('fallback', 'fix_seamhi_fromB'), ('fallback', 'fix_lip3_fromB'), ('fallback', 'fix_shield_fromB'), ('fallback', 'fix_flare_fromB'),
]

TARGET_PCT = 10.0


def V(x, unit, note=None):
    d = dict(value=None if x is None else (round(float(x), 4) if isinstance(x, (float, np.floating)) else x), unit=unit)
    if note:
        d['note'] = note
    return d


def load(name):
    case = os.path.join(CASES, name)
    mp = os.path.join(case, 'metrics.json')
    if not os.path.exists(mp):
        return None
    m = json.load(open(mp))
    st = json.load(open(os.path.join(case, 'ext_setup.json')))
    e = ext_fix.fix_params({k: v for k, v in st['e'].items() if k in ext_fix.DEF})
    return dict(name=name, m=m, st=st, e=e)


def history(name):
    """Inlet-tracer history (iteration, s) from postProcessing/mon_gap, and the excursions into the captured pattern
    (upward crossings of s = 0.2 after the first 100 iterations)."""
    import glob
    rows = []
    for f in sorted(glob.glob(os.path.join(CASES, name, 'postProcessing', 'mon_gap', '*', '*.dat'))):
        for ln in open(f):
            if ln.startswith('#'):
                continue
            t = ln.split()
            if len(t) >= 3:
                rows.append((float(t[0]), float(t[2])))
    if not rows:
        return None
    a = np.array(sorted(rows))
    it, sv = a[:, 0], a[:, 1]
    k = it > 100
    up = int(np.sum((sv[k][1:] > 0.2) & (sv[k][:-1] <= 0.2)))
    hi = it[(sv > 0.1)]
    return dict(n_excursions=up, s_max_after_100=float(sv[k].max()) if k.any() else None,
                last_iteration_above_0p1=float(hi.max()) if len(hi) else None, final_s=float(sv[-1]), iterations=float(it[-1]))


def start_kind(c):
    e = c['e']
    if e.get('init_from'):
        src = e['init_from']
        return 'from captured state (%s)' % src if src in ('fix_base10', 'fix_duct10') else 'from escaped state (%s)' % src
    return 'cold start' + ('' if e.get('hydro_init', True) else ' (uniform initial p, as ext_case.py)')


def geom_text(c):
    e = c['e']
    if e['geometry'] == 'failed':
        return 'failed final geometry: reveal z %g..%g aimed %g deg, inlet band z %g..%g on the puck side' % (
            e['rev_bot'], e['rev_top'], e['rev_deg'], e['gap_bot'], e['gap_top'])
    t = 'drum: seam z %g..%g aimed %g deg' % (e['rev_bot'], e['rev_top'], e['rev_deg'])
    if e['lip_out']:
        t += ', %g mm proud lip' % e['lip_out']
    if e['shield']:
        t += ', inlet shield'
    if e['flare']:
        t += ', flared foot'
    if e['seam_duct']:
        t += ', seam as a %g mm inclined passage' % e['seam_duct']
    if e['refine'] != 1.0:
        t += ', mesh / %g' % e['refine']
    return t


def state(m):
    if (m.get('monitor_s_makeup_last_pk2pk') or 0.0) > 0.1:
        return 'switching (no steady state)'
    return 'captured' if m['recirc_pct_of_exhaust'] > 50 else ('escaped' if m['recirc_pct_of_exhaust'] < TARGET_PCT else 'partial')


def case_json(c):
    m, e, st = c['m'], c['e'], c['st']
    ic = st['ic']
    rho = 1.18371
    return dict(
        name=c['name'], label=st['label'], geometry=geom_text(c), start=start_kind(c),
        inputs=dict(exhaust_flow=V(ic['mdot_out'] / rho * 1e3, 'L/s at 25 C'), makeup_flow=V(ic['mdot_makeup'] / rho * 1e3, 'L/s at 25 C'),
                    exhaust_temperature=V(ic['T_exh_C'], 'C'), glass=ic.get('glass_kind', 'final_Q4'),
                    rim_top_temperature=V(ic['T_rim_C'], 'C'), drum_top_temperature=V(ic.get('T_cap_C'), 'C', 'None = adiabatic'),
                    jet_speed=V(m.get('jet_speed_ms'), 'm/s', 'face velocity magnitude at the seam')),
        results=dict(
            state=state(m),
            exhaust_drawn_back_into_inlet=V(m['recirc_pct_of_exhaust'], '% of the exhaust'),
            exhaust_share_of_makeup_air=V(m['makeup_exhaust_fraction_pct'], '% of the make-up air'),
            makeup_air_temperature_mean=V(m['T_makeup_C'], 'C', 'mass-flow average at the hub annulus top (interior inlet face)'),
            makeup_air_temperature_max=V(m['T_makeup_max_C'], 'C', 'largest face value at the hub annulus top'),
            makeup_rise_over_room=V(m['dT_makeup_K'], 'K'),
            makeup_rise_from_recirculated_exhaust=V(m['dT_makeup_from_recirc_K'], 'K'),
            inlet_mouth_inflow_temperature=V(m.get('mouth_T_inflow_avg_C'), 'C', 'drum geometry: at r 61.8 mm across the shadow gap'),
        ),
        convergence=dict(
            cells=m['ncells'], fields=m['fields'], inlet_tracer_history=history(c['name']),
            tracer_at_inlet_pk2pk_last600=V(m.get('monitor_s_makeup_last_pk2pk'), 'fraction'),
            makeup_T_pk2pk_last600=V(m.get('monitor_T_makeup_last_pk2pk_K'), 'K'),
            tracer_balance=V(m.get('tracer_imbalance_pct'), '% of the exhaust tracer'),
            mass_balance=V(m.get('mass_imbalance_gs'), 'g/s'),
            residuals_final=m.get('residuals_final'),
        ))


def exposure_json(m):
    ex = m['exposure']

    def z(k, where):
        v = ex.get(k)
        if not v:
            return None
        return dict(where=where, air_T_mean=V(v['T_mean_C'], 'C'), air_T_max=V(v['T_max_C'], 'C'),
                    speed_mean=V(v['speed_mean_ms'], 'm/s'), speed_max=V(v['speed_max_ms'], 'm/s'),
                    exhaust_share_max=V(100 * v['s_max'], '%'))
    out = dict(
        hand_from_above=z('above_head_0_10mm', 'air within 10 mm above the head top (r < 37 mm)'),
        above_head_10_30mm=z('above_head_10_30mm', 'air 10-30 mm above the head (r < 47 mm)'),
        hand_from_side=z('beside_head_0_10mm', 'air within 10 mm of the head side (r 37-47 mm, z 37-60 mm)'),
        under_head_rim=z('under_head_neck', 'the recess under the head around the neck (r 25-37 mm, z 27-37 mm)'),
        air_around_head=z('shell_5mm_around_head', 'a 5 mm shell around the head (top, side and underside)'),
        forearm_reaching_from_side=z('forearm_side_z40_80_r40_150', 'r 37-150 mm, z 40-80 mm (where a forearm reaching for the head passes; it crosses the exhaust jet)'),
        head_surface=dict((k, dict(T_mean=V(v['T_mean_C'], 'C'), T_max=V(v['T_max_C'], 'C'))) for k, v in ex['head_surface'].items()),
        profiles=ex.get('profiles'),
        note=('Undisturbed mean flow without a hand; the head and drum are adiabatic (no heat from the cell, the electronics or '
              'the exhaust inside the drum, no radiation), so the head surface temperature equals the local air temperature.'))
    out['jet_path'] = {k: dict(z_of_exhaust_max=V(v['z_smax'], 'mm'), exhaust_share=V(100 * v['s_max'], '%'), T=V(v['T_C'], 'C'),
                               speed=V(v['speed_ms'], 'm/s')) for k, v in m.get('jet_path', {}).items()}
    return out


def recommended_geometry(c):
    e = c['e']
    a = e['rev_deg']
    p = ext_fix.base_p()
    G = phgeom.FinalGlass(p)
    return {
        'status': 'recommended exterior geometry from the CFD fix study (axisymmetric model); CAD to confirm the internal make-up path',
        'frame': 'r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up; diameters in mm',
        'drum': dict(outer_diameter=2 * e['puck_r'], z_bottom=e['foot_z'], z_top=e['puck_top'], top_edge_radius=e['top_R'],
                     note='one drum, near-vertical side; three bands in elevation: head, neck, drum'),
        'clean_air_outlet_seam': dict(
            z_bottom_on_drum_face=e['rev_bot'], z_top_on_drum_face=e['rev_top'], height_on_face=e['rev_top'] - e['rev_bot'],
            aim_above_horizontal_deg=a,
            aim_tolerance_deg=('-3 / +3. Started from the captured pattern: 30 deg let go at every exhaust temperature tested with no '
                               'excursion; 25 and 20 deg let go when hot but fell back for a while at switch-on (30 C exhaust); 15 deg '
                               'stayed captured. Steeper than 30 deg was not run; it would warm the air round the head further'),
            passage_normal_width=round((e['rev_top'] - e['rev_bot']) * math.cos(math.radians(a)), 2),
            passage_length_min=6.0,
            lower_lip='sharp: 1.5 mm wall, outer edge radius 0.2 mm or less, no chamfer or round on the outer face below the seam',
            upper_lip='cap band above the seam is the R%g top edge (z %g..%g)' % (e['top_R'], e['rev_top'], e['puck_top']),
            struts='recessed, matte black, as few and as thin as the moulding allows (the model is a continuous 360-degree slot)',
            bulk_speed_medium_m_s=round(c['m'].get('jet_speed_ms', float('nan')), 2)),
        'fresh_air_inlet_shadow_gap': dict(
            drum_foot_z=e['foot_z'], glass_top_z_at_drum_radius=round(G.top(e['puck_r']), 2),
            gap_height_vertical=round(e['foot_z'] - G.top(e['puck_r']), 2),
            gap_area_cm2=round(2 * math.pi * e['puck_r'] * (e['foot_z'] - G.top(e['puck_r'])) / 100.0, 1),
            skirt_wall_thickness=e['skirt_t'],
            note='open all round down to the glass, drawing inward along the glass; no ledge, skirt or proud lip needed'),
        'internal_make_up_path_as_modelled': dict(
            deck_underside_z=e['deck_z'], hub_outer_face_r=e['hub_r'], hub_top_z=e['hub_top'], annulus_r=[e['ann_ri'], e['ann_ro']],
            note=('placeholder used only to place the model sink inside the drum; with its sharp hub step and 90-degree turn it '
                  'loses about 10 Pa of total pressure at Medium (interior model budget 4.4 Pa including the slot posts): '
                  'round the hub step and the turn into the annulus, keep the path area 17 cm2 or more')),
        'neck': dict(diameter=2 * e['neck_r'], z=[e['puck_top'], e['head_bot']]),
        'grip_head': dict(diameter=2 * e['head_r'], z=[e['head_bot'], e['head_top']], top_edge_chamfer_45deg=e['head_ch']),
        'not_needed': ['proud lip under the seam', 'inlet shield or downward skirt', 'higher seam'],
    }


def collect():
    cases = []
    for grp, nm in ORDER:
        c = load(nm)
        if c is not None:
            c['group'] = grp
            cases.append(c)
    return cases


def write_json(cases):
    by = {c['name']: c for c in cases}
    doc = dict(
        title='PanHalo V2 exterior fix study: exhaust re-ingestion at the drum puck',
        generated=datetime.date.today().isoformat(),
        generator='analysis/cfd/fix/ext_report.py from fix/cases/fix_*/metrics.json',
        frame='axisymmetric; r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up',
        method=dict(
            solver='OpenFOAM v1912 buoyantSimpleFoam (rebuilt binaries, analysis/cfd/tools), steady RANS, k-omega SST with low-Re wall treatment, '
                   'buoyant perfect-gas air, no radiation; fvSchemes / fvSolution as the reviewed interior cases (phcase.write_system)',
            domain='room air above and around the lid, r 0-420 mm, from the cooktop plane (z -127) to z +420; 5-degree wedge',
            boundaries=('seam: fixed velocity at the angle of aim carrying the exhaust mass flow at the exhaust temperature, tracer 1; '
                        'make-up sink: flowRateOutletVelocity (review fix) at the top of the hub annulus (r 36.5-42, z +3.7) inside the drum, '
                        'reached through the open shadow gap and a placeholder channel; glass top: fixed temperature profile; '
                        'rim top 126.4 C; pan outer wall 180 C; drum, neck, head, cooktop adiabatic; room boundaries at hydrostatic total pressure, 25 C'),
            schedule='cold start: 300 first-order + 2100 second-order + 600 averaged iterations (jet and sink ramped over 200); '
                     'warm start (hysteresis tests): fields of another case interpolated onto the mesh, jet and sink at full strength, '
                     '1800 + 600 averaged second-order iterations',
            initial_pressure=('hydrostatic (this study). The uniform initial p of ext_case.py puts the room about 5 Pa out of balance with '
                              'its open boundaries and drives a spurious 17 kg/s side-to-top through-flow in the first iterations; '
                              'the drum cases diverged with it.'),
            mesh='gmsh quad-dominant, wall cells 0.35-0.6 mm, 1.2 mm box around the drum (r 36-150, z -14..80), about 20 500 cells; '
                 'refinement check with all sizes / 1.5',
            metrics=('exhaust drawn back = (tracer flux into the make-up sink) / (exhaust flux) ; exhaust share of make-up = mass-averaged '
                     'tracer at the sink; make-up temperature = mass-averaged at the sink (min / max over its faces)')),
        assumptions=dict(
            glass_outer_temperature=('swept dome: inner glass of the provisional air-wash runs T_Q3 and T_Q5 averaged (Medium), mapped '
                                     'onto the final glass (hole 52->46, slot exit 64->76, edge 140->140), outer surface with 3.0 mm glass; '
                                     'outer surface 26 C at the hole, 31 C at the drum, 38 C at r 76, 51 C at r 90, 65 C at r 120, '
                                     'peak 85 C at r 135 (estimate)'),
            exhaust_temperature='70 C (working air-wash, provisional cases 65-75 C); check at 45 C and at 30 C (switch-on); Low 75 C, High 63 C (estimates from the provisional runs)',
            flows='Medium 4.0 L/s out, 3.9 L/s in (0.1 L/s seeps in at the seated rim); Low 3.0 / 2.9; High 6.0 / 5.9 (at 25 C)',
            rim_and_pan='silicone rim top 126.4 C (value of the reviewed exterior case); pan outer wall 180 C; cooktop adiabatic (induction-like; no gas flame)'),
        cases=[dict(group=c['group'], **case_json(c)) for c in cases],
    )
    if REC in by:
        c = by[REC]
        rec = dict(name=REC, label=c['st']['label'], geometry=recommended_geometry(c),
                   medium=case_json(c)['results'], exposure_medium=exposure_json(c['m']))
        try:
            rec['heat_budget_medium_W'] = {k: round(v, 2) for k, v in ext_heat.budget(REC).items()}
        except Exception as ex:      # noqa: BLE001
            rec['heat_budget_medium_W'] = str(ex)
        for nm, key in (('fix_a30_Q3_fromB', 'low'), ('fix_a30_Q6_fromB', 'high')):
            if nm in by:
                rec[key] = case_json(by[nm])['results']
                rec['exposure_' + key] = exposure_json(by[nm]['m'])
        a30 = [case_json(x) for x in cases if x['name'].startswith('fix_a30')]
        rec['robustness'] = [dict(name=x['name'], label=x['label'], start=x['start'], state=x['results']['state'],
                                  exhaust_drawn_back=x['results']['exhaust_drawn_back_into_inlet'],
                                  makeup_T=x['results']['makeup_air_temperature_mean']) for x in a30]
        worst = max(0.0, max(x['results']['exhaust_drawn_back_into_inlet']['value'] for x in a30))
        rec['worst_case_drawn_back_pct'] = worst
        doc['recommended'] = rec
        doc['criterion'] = dict(target='10 % or less of the exhaust drawn back into the inlet (lead decisions 10.3 item 4)',
                                met=bool(worst <= TARGET_PCT),
                                basis='every 30-degree case run, including starts from the captured state of the 10-degree baseline')
    # set-up checks, angle / hysteresis map, what was not run
    def rp(nm):
        return round(max(0.0, by[nm]['m']['recirc_pct_of_exhaust']), 2) if nm in by else None
    doc['setup_checks'] = dict(
        reproduction_of_final_ext=dict(case='fix_failed_repro', drawn_back_pct=rp('fix_failed_repro'), reviewed_value_pct=90.64,
                                       note='byte-identical gmsh input, same result to every printed digit'),
        reproduction_of_73pct=dict(case='fix_failed_repro_oldbc', drawn_back_pct=rp('fix_failed_repro_oldbc'),
                                   note='pre-review flowRateInletVelocity sink (superseded by the review); identical to cases/_prereview_final_ext'),
        startup_initial_pressure=dict(
            finding='uniform initial p (ext_case.py) puts the room about 5 Pa out of hydrostatic balance with the open boundaries; '
                    'spurious 17 kg/s through-flow in the first iterations; drum cases diverged; fixed by a hydrostatic initial p',
            failed_geometry_70C_uniform_start_pct=rp('fix_failed_70u'), failed_geometry_70C_hydrostatic_start_pct=rp('fix_failed_70'),
            failed_geometry_final_ext_inputs_hydrostatic_start_pct=rp('fix_failed_repro_hydro')))
    amap = []
    for nm in ('fix_base10', 'fix_base15', 'fix_base20', 'fix_base15_fromB', 'fix_base20_fromB', 'fix_base15_T30', 'fix_base20_T30_fromB',
               'fix_a25_fromB', 'fix_a25_T30_fromB', 'fix_a30_fromB', 'fix_a30_T45_fromB', 'fix_a30_T30_fromB'):
        if nm in by:
            c = by[nm]
            amap.append(dict(case=nm, angle_deg=c['e']['rev_deg'], exhaust_C=c['st']['ic']['T_exh_C'], start=start_kind(c),
                             final_pattern=state(c['m']), drawn_back_pct=rp(nm), history=history(nm)))
    doc['angle_and_hysteresis'] = dict(
        summary=('Two patterns (escaped / captured). Hot (70 C): a captured pattern holds on at 15 deg and lets go at 20, 25 and 30 deg. '
                 'Switch-on (30 C): 15 deg starts captured; 20 and 25 deg let go after 2 and 1 excursions; 30 deg lets go with none.'),
        cases=amap)
    doc['not_run'] = [
        dict(name=n, reason='lead fallback not needed once the 30-degree seam passed every test (case defined in ext_fix.py)')
        for n in ('fix_seamhi_fromB', 'fix_lip3_fromB', 'fix_shield_fromB', 'fix_flare_fromB')] + [
        dict(name=n, reason='dropped for machine time; the stricter start from the captured pattern was run instead')
        for n in ('fix_a30', 'fix_a30_T30', 'fix_base10_fromA')] + [
        dict(name='fix_a30_hotglass', reason='dropped for machine time; the interior fix glass (up to 110 C near the rim) was run instead')]
    doc['not_run'] = [x for x in doc['not_run'] if x['name'] not in by]
    doc['limitations'] = [
        'axisymmetric, steady RANS; continuous 360-degree seam; still air (no draughts, hood or hand); the two-pattern behaviour is a '
        'model result to be confirmed by a smoke test',
        'hysteresis tested from one captured state (fix_base10) interpolated onto each case',
        'no transient run',
        'glass temperature estimated (swept-dome profile from the provisional runs); interior fix glass run as a check; one-way coupling',
        'pan outer wall 180 C, cooktop adiabatic (no gas flame)',
        'drum, neck, head adiabatic, no radiation in the room model; warm drum shell bounded by one run at 60 C',
        'make-up path inside the drum is a placeholder',
        'Low / High exhaust temperatures are estimates']
    json.dump(doc, open(OUT_JSON, 'w'), indent=1)
    if REC in by:
        json.dump(doc['recommended']['geometry'], open(OUT_GEOM, 'w'), indent=1)
    return doc


# ----------------------------------------------------------------------------------------------------------------
# markdown tables
# ----------------------------------------------------------------------------------------------------------------
def f1(x, nd=1):
    if x is None:
        return 'n/a'
    if isinstance(x, dict):
        x = x.get('value')
        if x is None:
            return 'n/a'
    if abs(x) < 0.05 and nd == 1:
        return '0.0'
    return ('%.' + str(nd) + 'f') % x


def table_cases(cases, groups):
    rows = ['| Case | Geometry | Start | Exhaust (C) | Flow out / in (L/s) | Pattern | Exhaust drawn back (% of exhaust) | Exhaust share of make-up (%) | Make-up air mean / max (C) | Inlet tracer pk-pk, last 600 it |',
            '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    for c in cases:
        if c['group'] not in groups:
            continue
        j = case_json(c)
        r, i, cv = j['results'], j['inputs'], j['convergence']
        rows.append('| `%s` | %s | %s | %s | %s / %s | %s | %s | %s | %s / %s | %s |' % (
            c['name'], j['geometry'], j['start'], f1(i['exhaust_temperature']), f1(i['exhaust_flow'], 2), f1(i['makeup_flow'], 2),
            r['state'], f1(r['exhaust_drawn_back_into_inlet']), f1(r['exhaust_share_of_makeup_air']),
            f1(r['makeup_air_temperature_mean']), f1(r['makeup_air_temperature_max']),
            '%.1e' % cv['tracer_at_inlet_pk2pk_last600']['value'] if cv['tracer_at_inlet_pk2pk_last600']['value'] is not None else 'n/a'))
    return '\n'.join(rows)


def table_exposure(ex):
    rows = ['| Where | Air temperature mean / max (C) | Air speed mean / max (m/s) | Exhaust share, max (%) |', '| --- | --- | --- | --- |']
    for k, lab in (('hand_from_above', 'Hand gripping from above: 0-10 mm over the head top'),
                   ('above_head_10_30mm', 'Palm and fingers 10-30 mm over the head'),
                   ('hand_from_side', 'Hand gripping from the side: 0-10 mm beside the head'),
                   ('under_head_rim', 'Fingertips under the head rim (recess around the neck)'),
                   ('air_around_head', 'Air around the head (5 mm shell): battery environment'),
                   ('forearm_reaching_from_side', 'Forearm reaching in from the side (r 37-150, z 40-80 mm)')):
        v = ex.get(k)
        if not v:
            continue
        rows.append('| %s | %s / %s | %s / %s | %s |' % (lab, f1(v['air_T_mean']), f1(v['air_T_max']), f1(v['speed_mean'], 2),
                                                        f1(v['speed_max'], 2), f1(v['exhaust_share_max'], 0)))
    hs = ex.get('head_surface', {})
    if hs:
        rows.append('| Head surface (adiabatic: equals the air next to it), top / side / underside mean | %s / %s / %s | - | - |' % tuple(
            f1(hs.get(k, {}).get('T_mean')) for k in ('top', 'side', 'bottom')))
    return '\n'.join(rows)


def write_md(doc, cases):
    by = {c['name']: c for c in cases}

    def M(nm, key='recirc_pct_of_exhaust'):
        c = by.get(nm)
        return None if c is None else c['m'].get(key)

    def P(nm):
        x = M(nm)
        return 'not run' if x is None else ('%.1f %%' % (0.0 if abs(x) < 0.05 else x))

    def T(nm, key='T_makeup_C'):
        x = M(nm, key)
        return 'n/a' if x is None else '%.1f C' % x

    def pk(nm):
        x = M(nm, 'monitor_s_makeup_last_pk2pk')
        return None if x is None else x

    rec = doc.get('recommended', {})
    ex = rec.get('exposure_medium', {})
    L = []
    w = L.append
    w('# PanHalo V2 exterior fix: does the clean-air outlet feed the fresh-air inlet?')
    w('')
    w('Exterior fix study for lead decisions section 10.3. Generated by `analysis/cfd/fix/ext_report.py` from the cases in '
      '`analysis/cfd/fix/cases/fix_*` (%s). Frame: r, z in mm, z = 0 at the glass top at the hole edge (r 46). All numbers are '
      'estimates from an axisymmetric, steady RANS model of still room air (no draughts, no hand, no struts in the seam); '
      'they are not measurements.' % doc['generated'])
    w('')
    # ------------------------------------------------------------------ plain language
    w('## The answer in plain words')
    w('')
    met = doc.get('criterion', {}).get('met')
    w('**Target (10.3 item 4): 10 %% or less of the exhaust drawn back into the inlet. Met with the seam aimed 30 degrees up: '
      '%s at Medium, %s at Low and %s at High, from every start tried. Not met reliably by the drum as drawn '
      '(seam 10-20 degrees up).**' % (P(REC), P('fix_a30_Q3_fromB'), P('fix_a30_Q6_fromB')) if met else
      '**Target (10.3 item 4): 10 % or less of the exhaust drawn back into the inlet. NOT met in every case; see below.**')
    w('')
    w('1. **The air outside the lid can settle into two different patterns.** In the *escaped* pattern the warm jet from the seam '
      'rises away from the lid and the fresh-air gap at the foot of the drum takes room air that runs up the glass. In the '
      '*captured* pattern the jet curls straight down into a vortex beside the drum, about 25 mm across, and the gap swallows it: '
      '%s of the exhaust comes back in. The same lid can run in either pattern; which one it ends up in depends on how it got there '
      '(switch-on, a disturbance). A design is only safe if the captured pattern cannot survive.' % P('fix_base15_fromB'))
    w('2. **The failed final geometry: the 10.1 finding stands.** Its 73 %% (lead decisions 10.1) was computed with a make-up sink '
      'condition that the review later corrected; with the corrected condition the same run gives %s (both reproduced here digit '
      'for digit, which checks this set-up). With its own inputs (a 32 C exhaust, because its dome was not swept) it is captured '
      'whichever way the model is started (%s from the corrected start-up). Only with a hot 70 C exhaust can it run either way '
      '(%s from the old start-up, %s from the corrected one), and nothing holds it in the escaped pattern. Its outlet and inlet '
      'were 10 mm apart; the drum moves them about 19 mm apart, which on its own is not enough (point 3).'
      % (P('fix_failed_repro'), P('fix_failed_repro_hydro'), P('fix_failed_70u'), P('fix_failed_70')))
    def H(nm):
        return history(nm) if nm in by else None

    h20, h25, h30 = H('fix_base20_T30_fromB'), H('fix_a25_T30_fromB'), H('fix_a30_T30_fromB')

    def exc(h):
        if not h:
            return 'not run'
        if h['n_excursions'] == 0:
            return 'no excursion'
        return '%d excursion%s back into the captured pattern (up to %.0f %% exhaust in the make-up air) before letting go' % (
            h['n_excursions'], '' if h['n_excursions'] == 1 else 's', 100 * h['s_max_after_100'])
    w('3. **The drum as drawn (seam 10-20 degrees up) is on a knife edge.** At 10 degrees it runs captured from a clean start (%s). '
      'At 15 degrees it escapes from a clean hot start (%s), but once captured it stays captured at 70 C (%s), and switched on with a '
      'still-cool exhaust (30 C: fan running before the pan is hot) it starts captured (%s). A 15-degree lid would therefore most '
      'likely run captured for the whole session. At 20 degrees a captured pattern lets go when hot (%s), but only just: at '
      'switch-on it made %s.' % (P('fix_base10'), P('fix_base15'), P('fix_base15_fromB'), P('fix_base15_T30'), P('fix_base20_fromB'),
                                 exc(h20).replace(' excursion', ' excursion', 1)))
    w('4. **Aiming the seam 30 degrees up (the lead\'s first fallback) removes the captured pattern** in every case run, all started '
      'from the captured pattern of the 10-degree drum: 70 C exhaust %s, 45 C %s, 30 C switch-on %s (%s), Low %s, High %s, '
      'High with a 45 C exhaust %s. 25 degrees lets go when hot (%s) but at switch-on made %s. So, when hot, a captured pattern can hold on '
      'up to an angle somewhere between 15 and 20 degrees; at switch-on the jet still falls back for a while up to somewhere between '
      '25 and 30 degrees. 30 degrees is the lowest angle tested that never fell back. '
      'Being captured for a moment at switch-on is harmless in itself (the air is filtered and cool); what matters is that it lets '
      'go when hot, which 25 and 30 degrees both do. Recommended: 30 degrees, not below 27 (tolerance -3 / +3 degrees). The later '
      'fallbacks (seam higher, proud lip, inlet skirt) are not needed and were not run to a result.'
      % (P(REC), P('fix_a30_T45_fromB'), P('fix_a30_T30_fromB'), exc(h30), P('fix_a30_Q3_fromB'), P('fix_a30_Q6_fromB'),
         P('fix_a30_Q6_T45_fromB'), P('fix_a25_fromB'), exc(h25)))
    mk = rec.get('medium', {})
    hb = rec.get('heat_budget_medium_W', {})
    w('5. **The make-up air is still warm, but not from the exhaust.** With the 30-degree seam the make-up air reaches the hub at '
      '%s on average (local maximum %s) at Medium, %s above the 25 C room, and none of that is exhaust. It comes from the pan: its '
      'outer wall (180 C) heats about %.0f W of air, and that warm layer (about 10 mm thick, 60-80 C) wraps round the silicone rim, '
      'climbs the glass dome and is drawn into the gap at the top. The glass itself is cooler than this layer and takes heat out of it '
      '(%.0f W). On a gas hob the flame gases would do the same, more strongly (not modelled). The interior model should therefore '
      'breathe about %s at Medium (%s at Low, %s at High), not 25 C; that raises the exhaust by up to the same amount (estimate, '
      'one-way; a little less in practice, because warmer air picks up less heat in the dome).'
      % (f1(mk.get('makeup_air_temperature_mean')) + ' C', f1(mk.get('makeup_air_temperature_max')) + ' C',
         f1(mk.get('makeup_rise_over_room')) + ' K', hb.get('wall_pan_out_W', float('nan')), -hb.get('wall_glass_top_W', float('nan')),
         f1(mk.get('makeup_air_temperature_mean')) + ' C', T('fix_a30_Q3_fromB'), T('fix_a30_Q6_fromB')))
    if ex:
        ha, hs_, sh, fa = ex.get('hand_from_above', {}), ex.get('hand_from_side', {}), ex.get('air_around_head', {}), ex.get('forearm_reaching_from_side', {})
        w('6. **Head, hand and battery.** The rising ring-shaped jet closes over the drum top and traps a slow, warm, recirculating '
          'bubble of air around the neck and head; about half of it is (filtered) exhaust. At Medium with a 70 C exhaust:')
        def tt(v):
            a_, b_ = f1(v.get('air_T_mean'), 0), f1(v.get('air_T_max'), 0)
            return 'about %s C' % a_ if a_ == b_ else 'about %s C (up to %s C)' % (a_, b_)
        w('   * hand gripping the head **from above**: air %s, moving at up to %s m/s;' % (tt(ha), f1(ha.get('speed_max'), 1)))
        w('   * hand gripping **from the side**: air %s at up to %s m/s next to the head; the forearm reaching in crosses the '
          'exhaust jet itself 25-55 mm out from the drum face, up to %s C at up to %s m/s;' % (
              tt(hs_), f1(hs_.get('speed_max'), 1), f1(fa.get('air_T_max'), 0), f1(fa.get('speed_max'), 1)))
        wc = by.get('fix_a30_warmcap')
        fn = by.get('fix_a30_fine_fromB')
        mesh_txt = ''
        alt = [(nm, by[nm]['m']['exposure']['shell_5mm_around_head']['T_mean_C']) for nm in ('fix_a30_fine_fromB', 'fix_a30_duct_fromB') if nm in by]
        if alt:
            vals = [sh['air_T_mean']['value']] + [v for _, v in alt]
            mesh_txt = (' (%s-%s C across the checks: finer mesh %s C, seam modelled as a passage %s C)'
                        % (f1(min(vals), 0), f1(max(vals), 0),
                           f1(dict(alt).get('fix_a30_fine_fromB'), 0) if 'fix_a30_fine_fromB' in dict(alt) else 'n/a',
                           f1(dict(alt).get('fix_a30_duct_fromB'), 0) if 'fix_a30_duct_fromB' in dict(alt) else 'n/a'))
        wtxt = ''
        if wc is not None:
            wtxt = (' If the drum top, cap band and neck run at 60 C (warmed by the exhaust inside the drum; estimate, not modelled '
                    'in the base runs), the air round the head rises to about %s C, and to about %s C in the still recess under the '
                    'head next to the neck, above the 55 C live-cell abort: a thermal break between neck and head matters.' % (f1(wc['m']['exposure']['shell_5mm_around_head']['T_mean_C'], 0),
                                                f1(wc['m']['exposure']['under_head_neck']['T_mean_C'], 0)))
        w('   * **air around the head (battery)**: %s%s, moving at up to %s m/s. With adiabatic walls the head surface and, over '
          'a long session, the cell would settle near this temperature before adding the cell\'s own heat.%s Against lead decisions '
          '9.5 (Medium): below the 65 C discharge cut-off and the 55 C live-cell test abort, but above the 43 C charging limit, so '
          'charging after cooking waits until the head cools. With a 15-degree seam (escaped pattern) the bubble was about %s; a '
          'steeper jet closes over the head sooner and keeps it warmer. A kitchen draught would ventilate the bubble; this still-air, '
          'axisymmetric figure is the warm end.' % (
              tt(sh), mesh_txt, f1(sh.get('speed_max'), 1), wtxt,
              ('%s C' % f1(by['fix_base15']['m']['exposure']['shell_5mm_around_head']['T_mean_C'], 0)) if 'fix_base15' in by else 'n/a'))
        lo, hi_ = by.get('fix_a30_Q3_fromB'), by.get('fix_a30_Q6_fromB')
        if lo is not None and hi_ is not None:
            shl, shh = lo['m']['exposure']['shell_5mm_around_head'], hi_['m']['exposure']['shell_5mm_around_head']
            w('   * **the bubble is warmest at Low**: air round the head about %s C at Low (3 L/s, 75 C exhaust) and about %s C at High '
              '(6 L/s, 63 C exhaust). At Low that is close to the 55 C live-cell test abort of 9.5 and leaves about 10 K to the 65 C '
              'discharge cut-off before the cell\'s own heat; on a long Low session the cell would approach that air temperature. If that '
              'is too warm the lever is the exhaust temperature (speed), not the seam angle, which must stay at 30 degrees; a thermal '
              'break in the neck and insulation round the cell slow the cell\'s rise but do not change the air temperature.%s'
              % (f1(shl['T_mean_C'], 0), f1(shh['T_mean_C'], 0),
                 (' Worst case run (Low, drum top, cap band and neck at 65 C, estimate): air round the head about %s C, about %s C in '
                  'the recess under the head: above the 55 C live-cell abort and close to the 65 C cut-off.'
                  % (f1(by['fix_a30_Q3_warmcap']['m']['exposure']['shell_5mm_around_head']['T_mean_C'], 0),
                     f1(by['fix_a30_Q3_warmcap']['m']['exposure']['under_head_neck']['T_mean_C'], 0)))
                 if 'fix_a30_Q3_warmcap' in by else ''))
        lo_fa = by['fix_a30_Q3_fromB']['m']['exposure']['forearm_side_z40_80_r40_150']['T_max_C'] if 'fix_a30_Q3_fromB' in by else None
        w('   * for touch: 45-55 C air at walking-pace speeds or less feels warm, not hot; the plastic head would sit at about the same '
          'temperature. The hottest air a hand can meet is the jet itself (up to about %s C at Medium, %s C at Low) a few centimetres '
          'out from the seam.' % (f1(fa.get('air_T_max'), 0), f1(lo_fa, 0)))
    w('7. **What to build** (`exterior_geometry.json`): the drum of 10.3 unchanged except the seam passage, which is inclined '
      '30 degrees up (same 4 mm seam on the face at z +19 to +23, passage about 3.5 mm wide normal to the flow, at least 6 mm long, '
      'sharp lower lip). Inlet: the open shadow gap at the drum foot, nothing added. No proud lip, skirt or higher seam is needed.')
    w('8. **What to check on the Rev A mule**: smoke at the seam with a thermocouple in the shadow gap, at switch-on (cool) and hot, '
      'and after waving a hand or a sheet of card past the drum to try to trip it into the captured pattern; one 15-degree and one '
      '30-degree seam insert if the printed puck allows, because the model says the difference is decisive. Also log the '
      'make-up air and head temperatures over a 20-minute sear.')
    w('')
    # ------------------------------------------------------------------ tables
    w('## Results')
    w('')
    w('"Exhaust drawn back" is the share of the exhaust mass flow that re-enters through the fresh-air inlet (tracer flux into the '
      'make-up sink divided by the exhaust flux). "Exhaust share of make-up" is the share of the make-up air that is exhaust. Pattern: '
      'escaped (below 10 %), captured (above 50 %), switching (inlet tracer swings by more than 0.1 over the last 600 iterations: no '
      'steady state; the numbers are window averages). Start: cold = from rest with jet and sink ramped up; from captured = the '
      'converged captured field of the 10-degree drum (`fix_base10`; `fix_duct10` for the seam-passage model) interpolated onto the '
      'case, jet and sink at full strength.')
    w('')
    w('### Recommended: drum with the seam aimed 30 degrees up')
    w('')
    rows = ['| Speed | Exhaust out / make-up in (L/s) | Exhaust temperature (C) | Start | Exhaust drawn back (%) | Exhaust share of make-up (%) | Make-up air mean / max (C) |',
            '| --- | --- | --- | --- | --- | --- | --- |']
    for nm, lab in (('fix_a30_Q3_fromB', 'Low'), (REC, 'Medium'), ('fix_a30_Q6_fromB', 'High'), ('fix_a30_T45_fromB', 'Medium, 45 C exhaust'),
                    ('fix_a30_T30_fromB', 'Medium, 30 C exhaust (switch-on)'), ('fix_a30_Q6_T45_fromB', 'High, 45 C exhaust'),
                    ('fix_a30', 'Medium, cold start'), ('fix_a30_T30', 'Medium, 30 C exhaust, cold start')):
        c = by.get(nm)
        if c is None:
            continue
        j = case_json(c)
        rows.append('| %s | %s / %s | %s | %s | %s | %s | %s / %s |' % (
            lab, f1(j['inputs']['exhaust_flow'], 1), f1(j['inputs']['makeup_flow'], 1), f1(j['inputs']['exhaust_temperature'], 0),
            j['start'].split(' (')[0], f1(j['results']['exhaust_drawn_back_into_inlet']), f1(j['results']['exhaust_share_of_makeup_air']),
            f1(j['results']['makeup_air_temperature_mean']), f1(j['results']['makeup_air_temperature_max'])))
    w('\n'.join(rows))
    w('')
    if ex:
        w('### Hand and head (recommended, Medium, 70 C exhaust)')
        w('')
        w(table_exposure(ex))
        w('')
        for nm, lab in (('fix_a30_Q6_fromB', 'High (63 C exhaust)'), ('fix_a30_Q3_fromB', 'Low (75 C exhaust)'),
                        ('fix_a30_warmcap', 'Medium, drum top / cap band / neck at 60 C')):
            c = by.get(nm)
            if c is not None:
                sx = c['m']['exposure']['shell_5mm_around_head']
                w('* %s: air around the head %s C mean (max %s C).' % (lab, f1(sx['T_mean_C']), f1(sx['T_max_C'])))
        jp = ex.get('jet_path', {})
        if jp:
            w('* Exhaust jet path (height of the highest exhaust share at each radius): ' + '; '.join(
                'r %s mm: z %s mm, %s %% exhaust, %s C' % (k[1:], f1(v['z_of_exhaust_max'], 0), f1(v['exhaust_share'], 0), f1(v['T'], 0))
                for k, v in sorted(jp.items(), key=lambda kv: float(kv[0][1:])) if v['exhaust_share']['value'] > 5))
        w('')
    w('### All cases')
    w('')
    w(table_cases(cases, ('setup', 'failed', 'baseline', 'angle', 'a30', 'checks', 'fallback')))
    w('')
    if hb:
        w('### Heat budget of the room air (recommended, Medium)')
        w('')
        w('Wall convection into the air: pan outer wall %.1f W, silicone rim top %.1f W, glass top %.1f W (negative: the glass takes heat '
          'out of the warm layer running up it); total %.1f W. Enthalpy carried in by the make-up air: %.1f W; net enthalpy out of the room '
          'boundaries %.1f W (balance %.2f W). The exhaust brings %.1f W (relative to 25 C), all of which leaves through the top of the room.'
          % (hb['wall_pan_out_W'], hb['wall_rim_top_W'], hb['wall_glass_top_W'], hb['wall_total_W'], hb['enthalpy_inlet_gap_W'],
             hb['enthalpy_net_out_W'], hb['wall_total_W'] - hb['enthalpy_net_out_W'], -hb['enthalpy_reveal_W']))
        w('')
    return L


def write_md_tail(doc, cases, L):
    by = {c['name']: c for c in cases}
    w = L.append

    def P(nm):
        c = by.get(nm)
        if c is None:
            return 'not run'
        x = c['m']['recirc_pct_of_exhaust']
        return '%.2f %%' % (0.0 if abs(x) < 0.005 else x)
    w('## Set-up checks')
    w('')
    w('* **Same set-up as the reviewed exterior case.** `ext_fix.py` reuses `ext_case.py` (README 14.5 / 14.9): boundary-condition '
      'types, `fvSchemes` / `fvSolution` from `phcase.write_system`, the staged schedule, the metrics function. With the failed '
      'geometry and the inputs of `cases/final_ext` it writes a byte-identical gmsh input and reproduces the reviewed result to every '
      'printed digit: %s of the exhaust drawn back (final_ext 90.64 %%), make-up 35.59 C (`fix_failed_repro`).' % P('fix_failed_repro'))
    w('* **Where 73 %% came from.** Lead decisions 10.1 quote 73 %%: that is the pre-review run with the make-up sink imposed by '
      '`flowRateInletVelocity` (negative flow), which the review replaced. Re-running that condition gives %s '
      '(`fix_failed_repro_oldbc`; README 14.9 records 72.7 %%). The corrected figure for the failed geometry is 91 %%, i.e. worse.'
      % P('fix_failed_repro_oldbc'))
    w('* **Start-up defect found and fixed (initial condition only).** `ext_case.py` starts from a uniform `p`. buoyantSimpleFoam '
      'recomputes `p_rgh = p - rho g h` from it, so the room starts about 5 Pa out of hydrostatic balance with its open boundaries '
      '(which carry the hydrostatic total pressure). In the first iterations this drives a spurious side-to-top through-flow of '
      'about 17 kg/s with 50-200 m/s at the open boundaries; the failed geometry survived it, the drum cases diverged at iteration 21. '
      'This study starts from the hydrostatic `p` (`hydro_init`), which removes the transient (open-boundary exchange about 1 g/s, '
      'peak speed about 1 m/s in the first 60 iterations). Because the flow can be bistable the start-up can matter: the failed '
      'geometry at 70 C gives %s from the old start and %s from the hydrostatic one; with the final_ext inputs (32 C exhaust) both '
      'starts give the same answer (%s and %s), so the reviewed result is not a start-up artefact. All hysteresis tests in this '
      'study start from a deliberately captured field, so they do not depend on the start-up either.'
      % (P('fix_failed_70u'), P('fix_failed_70'), P('fix_failed_repro'), P('fix_failed_repro_hydro')))
    fn, ba = by.get('fix_a30_fine_fromB'), by.get(REC)
    if fn is not None and ba is not None:
        w('* **Mesh.** All cell sizes divided by 1.5 (%d instead of %d cells), started captured: %s drawn back (baseline mesh %s); '
          'make-up %.2f C (max %.1f C) against %.2f C (max %.1f C); air around the head %.2f C against %.2f C; jet centre at r 100 mm '
          'z %.0f against %.0f mm; hottest air on the forearm path %.0f against %.0f C. The re-ingestion and make-up results are '
          'mesh-independent; the head-bubble temperature rises by about 1.5 K on the finer mesh, so read the head figures as '
          '"about 45-48 C" at Medium (with the seam-passage check).' % (
              fn['m']['ncells'], ba['m']['ncells'], P('fix_a30_fine_fromB'), P(REC), fn['m']['T_makeup_C'], fn['m']['T_makeup_max_C'],
              ba['m']['T_makeup_C'], ba['m']['T_makeup_max_C'], fn['m']['exposure']['shell_5mm_around_head']['T_mean_C'],
              ba['m']['exposure']['shell_5mm_around_head']['T_mean_C'], fn['m']['jet_path']['r100']['z_smax'],
              ba['m']['jet_path']['r100']['z_smax'], fn['m']['exposure']['forearm_side_z40_80_r40_150']['T_max_C'],
              ba['m']['exposure']['forearm_side_z40_80_r40_150']['T_max_C']))
    dd = [(nm, by[nm]) for nm in ('fix_a30_duct_fromB', 'fix_a30_duct') if nm in by]
    if dd:
        d10 = by.get('fix_duct10')
        w('* **Seam model.** The seam is normally an angled velocity on the drum face. Modelled instead as a 6 mm passage inclined '
          'through the wall (flow imposed at its inner end, so the jet leaves past real lips, about 3.5 mm wide normal to the flow): '
          + '; '.join('%s: %s drawn back, make-up %.2f C, air around the head %.2f C' % (
              'started from a captured field' if nm == 'fix_a30_duct_fromB' else 'cold start', P(nm), c['m']['T_makeup_C'],
              c['m']['exposure']['shell_5mm_around_head']['T_mean_C']) for nm, c in dd) + '.'
          + (' The captured field came from the same passage geometry at 10 degrees (`fix_duct10`: %s drawn back, %s).'
             % (P('fix_duct10'), state(d10['m'])) if d10 is not None else '')
          + ' (Three earlier attempts to start the passage case from the captured field of the face-velocity mesh diverged at '
          'iterations 1, 151 and about 170: the new passage cells had no counterpart on that mesh. They are kept as '
          '`cases/_diverged_fix_a30_duct_fromB*`.)')
    hg = by.get('fix_a30_hotglass')
    if hg is not None:
        w('* **Glass temperature.** Glass outer surface at 85 C everywhere instead of the swept-dome profile: %s drawn back, make-up '
          '%.1f C (max %.1f C).' % (P('fix_a30_hotglass'), hg['m']['T_makeup_C'], hg['m']['T_makeup_max_C']))
    ig = by.get('fix_a30_intglass_fromB')
    if ig is not None:
        w('* **Consistency with the interior fix study.** The interior fix baseline (`fix_int_base`, snapshot in '
          '`cases/_glass_profile_fix_int_base.json`) gives an exhaust of about 60 C and an outer glass of about 25 C near the hub, '
          '47 C at r 90 and 108-110 C at r 120-124, hotter near the rim than the swept profile assumed here. The recommended drum on '
          'those boundary conditions, started captured: %s drawn back, make-up %.1f C (max %.1f C), air around the head %.1f C.'
          % (P('fix_a30_intglass_fromB'), ig['m']['T_makeup_C'], ig['m']['T_makeup_max_C'], ig['m']['exposure']['shell_5mm_around_head']['T_mean_C']))
    co = by.get('fix_a30_cont')
    if co is not None and ba is not None:
        w('* **Convergence of the head figures.** Continuing the recommended case by 3000 further iterations: make-up %.2f C '
          '(was %.2f C), air around the head %.2f C (was %.2f C), drawn back %s: converged. The head-bubble temperature still '
          'depends a little on the route to the escaped pattern (two escaped runs at 20 degrees reached from different starts differ '
          'by 0.8 K) and on the mesh (+1.5 K finer): about +-1-2 K in all.'
          % (co['m']['T_makeup_C'], ba['m']['T_makeup_C'], co['m']['exposure']['shell_5mm_around_head']['T_mean_C'],
             ba['m']['exposure']['shell_5mm_around_head']['T_mean_C'], P('fix_a30_cont')))
    imb = sorted(((abs(c['m'].get('tracer_imbalance_pct') or 0), c['name']) for c in cases), reverse=True)
    big = [(v, n) for v, n in imb if v > 0.5]
    rest = max([v for v, n in imb if v <= 0.5] or [0.0])
    w('* **Balances.** Tracer: the exhaust tracer leaving through the room boundaries and the sink equals the tracer entering at the '
      'seam to within %.2f %% in every case%s. Mass: within %.1e g/s. Energy (recommended case): wall heat equals net enthalpy out to '
      'within 0.2 W.' % (rest, ''.join(' except `%s` (%.1f %%: it let go of the captured pattern late and the room was still clearing '
                                       'the tracer stored during its excursions)' % (n, v) for v, n in big),
                         max(abs(c['m'].get('mass_imbalance_gs') or 0) for c in cases)))
    w('* **Convergence.** Escaped cases settle within a few hundred iterations; the inlet tracer then varies by less than 1e-4 over '
      'the 600 averaged iterations. Captured cases are steady to about 0.01-0.05 in the inlet tracer. Cases marked "switching" have '
      'no steady state; their numbers are window averages.')
    w('')
    w('## Method')
    w('')
    for k, v in doc['method'].items():
        w('* **%s**: %s' % (k.replace('_', ' '), v))
    for k, v in doc['assumptions'].items():
        w('* **%s** (assumption): %s' % (k.replace('_', ' '), v))
    w('* **Geometry (drum)**: drum r 61.5 from z 0 to +27, R4 top edge; seam on the face z +19 to +23; neck r 25 (z +27 to +37); head '
      'r 37 (z +37 to +60) with a 2 mm 45-degree top chamfer; shadow gap open from the drum foot (z 0) to the glass (z -5.1 at r 61.5), '
      'skirt wall 1.5 mm; inside the drum a placeholder make-up path (deck underside z +10, hub step at r 56 up to z +3.7) to the sink '
      'at the top of the hub annulus. Glass R 172 outer, 3.0 mm; silicone rim and 30 cm pan as in `ext_case.py`.')
    w('')
    w('## Limitations')
    w('')
    for t in (
        'Axisymmetric and steady (RANS with iteration averaging). The seam is a continuous 360-degree slot (struts not modelled), '
        'there are no cross-draughts, cooker-hood flows, people or hands. The two-pattern behaviour is a property of this model; in a '
        'real kitchen the flow is unsteady and three-dimensional, and the captured pattern may come and go rather than lock in. The '
        'model says the 10-20 degree seam is close to the edge and the 30-degree seam is well clear of it; a smoke test must confirm.',
        'Hysteresis was tested from one captured state (the converged 10-degree drum, `fix_base10`; for the seam-passage model the '
        '10-degree passage drum, `fix_duct10`), interpolated onto each case. A different disturbance could in principle find another '
        'state; none was found for 25-30 degrees.',
        'No transient (buoyantPimpleFoam) run; the "switching" of the 20-degree case is in pseudo-time and only shows that no steady '
        'state exists there.',
        'Glass temperature: estimated swept-dome profile from the provisional runs (the interior fix study had no results when this '
        'study started); the interior fix baseline\'s glass (hotter near the rim, up to 110 C) and exhaust (60 C) were run as a '
        'check. One-way coupling: the interior runs breathe 25 C air, while this study finds about 37 C make-up air at Medium.',
        'Pan outer wall fixed at 180 C, cooktop adiabatic (induction-like). A gas flame adds a large flow of hot gas around the pan that '
        'would climb the dome to the inlet in the same way; the make-up temperature on gas could be much higher (not modelled).',
        'Drum, neck and head adiabatic, no radiation in the room model: the head figures are for air temperature only. The drum shell '
        'warmed by the exhaust inside it was bounded by two runs with the drum top, cap band and neck at 60 C (Medium) and 65 C (Low). '
        'The drum shadows the '
        'glass from the head, so glass radiation onto the head is small (estimate).',
        'The make-up path inside the drum is a placeholder; its pressure loss (about 10 Pa at Medium) is indicative only.',
        'Exhaust temperatures at Low and High (75 and 63 C) are estimates from the provisional swept-dome runs.'):
        w('* ' + t)
    w('')
    if doc.get('not_run'):
        w('## Not run')
        w('')
        for x in doc['not_run']:
            w('* `%s`: %s.' % (x['name'], x['reason']))
        w('')
    w('## Files')
    w('')
    w('* `ext_fix.py`: case generator and runner (geometry, boundary conditions, warm start, metrics); case registry `CASES_DEF`.')
    w('* `ext_heat.py`: heat budget of a case. `ext_figs.py`: figures. `ext_report.py`: this report, `exterior_results.json`, '
      '`exterior_geometry.json`, `exterior_before_after.png`.')
    w('* `cases/fix_*`: case directories (mesh, final fields with iteration averages, logs, `ext_setup.json`, `metrics.json`).')
    w('')
    open(OUT_MD, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--figs', action='store_true')
    a = ap.parse_args()
    cs = collect()
    d = write_json(cs)
    print('cases:', [c['name'] for c in cs])
    write_md_tail(d, cs, write_md(d, cs))
    if a.figs:
        import ext_figs
        ext_figs.before_after(BEFORE, REC, OUT_FIG, titles=['Before: failed final geometry (inlet 10 mm under the outlet)', 'After: recommended drum, seam aimed 30° up'])

