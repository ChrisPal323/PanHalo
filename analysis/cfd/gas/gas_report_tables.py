#!/usr/bin/env python3
"""Markdown tables of the gas exterior study, from gas_exterior_cases.json (written by gas_tables.py)."""
import json
import os

GAS = os.path.dirname(os.path.abspath(__file__))


def load():
    return json.load(open(os.path.join(GAS, 'gas_exterior_cases.json')))


def f0(x):
    return '-' if x is None else '%.0f' % x


def f1(x):
    if x is None:
        return '-'
    return '%.1f' % (0.0 if abs(x) < 0.05 else x)


def f2(x):
    return '-' if x is None else '%.2f' % x


def table(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join(['---'] * len(head)) + ' |']
    for r in rows:
        out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    return '\n'.join(out)


def band(r, r0):
    for b in r['glass_bands']:
        if b['r0'] == r0:
            return b
    return None


def main_table(D, names, heads):
    C = D['cases']
    cs = [C.get(n) for n in names]
    rows = []

    def row(label, fn):
        rows.append([label] + [fn(c) if c else 'not run' for c in cs])
    row('Air drawn into the lid at the gap: mean / warmest (C)', lambda c: '%s / %s' % (f1(c['makeup_T_C']), f1(c['makeup_T_max_C'])))
    row('Share of that air that is flame gas: mean / most (%)', lambda c: '%s / %s' % (f1(c['makeup_flamegas_pct']), f1(c['makeup_flamegas_max_pct'])))
    row('CO2 it carries above the room (ppm, from the flame-gas share)', lambda c: f0(c['makeup_CO2_ppm_above_room']))
    row('Water it carries: dew point (C; room 13.9 C)', lambda c: f1(c['makeup_dew_point_C']))
    row('Rise the flame gas alone would explain (K)', lambda c: f1(c['makeup_dT_from_flamegas_K']))
    row('Lid exhaust drawn back into the inlet (%)', lambda c: f1(c['exhaust_drawn_back_pct']))
    row('Exhaust temperature used (C, estimate)', lambda c: f1(c['T_exh_est_C']))
    row('Air round the grip head (5 mm shell): mean / most (C)', lambda c: '%s / %s' % (f1(c['head_shell_T_mean_C']), f1(c['head_shell_T_max_C'])))
    row('Air in the recess under the head, round the neck (C)', lambda c: f1(c['under_head_T_mean_C']))
    row('Flame gas round the head (%, mean)', lambda c: f1(c['head_shell_flamegas_mean_pct']))
    row('Forearm path beside the head, warmest air (C)', lambda c: f1(c['forearm_T_max_C']))
    row('Outer glass surface: mean / hottest (C)', lambda c: '%s / %s' % (f1(c['glass_outer_T_mean_C']), f1(c['glass_outer_T_max_C'])))
    row('Heat the room air gives the glass, whole dome (W; - = glass heats the air)', lambda c: f1(c['glass_Q_from_outside_W']))
    for r0, lab in ((56, 'drum foot r 56-75'), (75, 'r 75-95'), (95, 'r 95-115'), (115, 'r 115-130'), (130, 'dome edge r 130-139')):
        row('Gas 3 mm off the glass, %s (C)' % lab, lambda c, r0=r0: f0(band(c, r0)['T_gas3_C']) if band(c, r0) else '-')
    for r0, lab in ((56, 'drum foot r 56-75'), (75, 'r 75-95'), (95, 'r 95-115'), (115, 'r 115-130'), (130, 'dome edge r 130-139')):
        row('Heat flux into the glass, %s (W/m2)' % lab, lambda c, r0=r0: f0(band(c, r0)['q_Wm2']) if band(c, r0) else '-')
    row('Dome edge (r 130-139): hottest glass / hottest gas 3 mm off (C)', lambda c: '%s / %s' % (f0(c['dome_edge']['T_outer_max_C']), f0(c['dome_edge']['T_gas3_max_C'])))
    row('Silicone lip round the glass edge: mean / hottest (C)', lambda c: '%s / %s' % (f0(c['rim']['rim_lip']['T_mean_C']), f0(c['rim']['rim_lip']['T_max_C'])))
    row('Silicone brim (outer rim ring): mean / hottest (C, upper bound)', lambda c: '%s / %s' % (f0(c['rim']['rim_brim']['T_mean_C']), f0(c['rim']['rim_brim']['T_max_C'])))
    row('Gas 3 mm off the brim: mean / hottest (C)', lambda c: '%s / %s' % (f0(c['rim']['rim_brim']['T_gas3_mean_C']), f0(c['rim']['rim_brim']['T_gas3_max_C'])))
    row('Steel deflector ring: mean / hottest (C)', lambda c: ('%s / %s' % (f0(c['rim']['deflector']['T_mean_C']), f0(c['rim']['deflector']['T_max_C'])))
        if 'deflector' in c['rim'] else '-')
    return table(['Quantity'] + heads, rows)


def option_table(D, rows_spec):
    """rows_spec: list of (label, case name)."""
    C = D['cases']
    head = ['Case', 'Air into the lid (C)', 'Flame gas in it (%)', 'Dew point (C)', 'Exhaust drawn back (%)', 'Air round the head (C)',
            'Glass hottest (C)', 'Brim hottest (C)', 'Deflector hottest (C)']
    rows = []
    for lab, n in rows_spec:
        c = C.get(n)
        if not c:
            rows.append([lab + ' `%s`' % n] + ['not run'] * (len(head) - 1))
            continue
        rows.append([lab + ' `%s`' % n, f1(c['makeup_T_C']), f1(c['makeup_flamegas_pct']), f1(c['makeup_dew_point_C']),
                     f1(c['exhaust_drawn_back_pct']), f1(c['head_shell_T_mean_C']), f0(c['glass_outer_T_max_C']),
                     f0(c['rim']['rim_brim']['T_max_C']), f0(c['rim']['deflector']['T_max_C']) if 'deflector' in c['rim'] else '-'])
    return table(head, rows)


def checks_table(D):
    C = D['cases']
    head = ['Case', 'Cells', 'Mass imbalance (g/s)', 'Exhaust tracer imbalance (%)', 'Flame-gas tracer imbalance (%)',
            'Energy balance (W)', 'Make-up T change, last two 600-it windows (K)', 'Make-up T pk-pk, last 600 it (K)',
            'Flame-gas share pk-pk, last 600 it', 'Wall time (min)']
    rows = []
    for n, c in C.items():
        ml, mp = c.get('monitor_last600') or {}, c.get('monitor_prev600') or {}
        dT = (ml.get('T_mean_C') - mp.get('T_mean_C')) if ml.get('T_mean_C') is not None and mp.get('T_mean_C') is not None else None
        rows.append(['`%s`' % n, c['ncells'], '%.1e' % c['mass_imbalance_gs'], f2(c['tracer_imbalance_pct']),
                     f2(c['flamegas_imbalance_pct']) if c.get('flamegas_imbalance_pct') is not None else '-',
                     f2(c['heat_budget_W']['balance_W']), f2(dT), f2(ml.get('T_pk2pk_K')),
                     ('%.4f' % ml['sf_pk2pk']) if ml.get('sf_pk2pk') is not None else '-',
                     f0((c.get('wall_time_s') or 0) / 60)])
    return table(head, rows)


def budget_table(D, names, heads):
    C = D['cases']
    keys = [('enthalpy_flame_in_W', 'Flue gas in at the pan edge (enthalpy, relative to 25 C)', -1),
            ('wall_pan_out_W', 'Pan outer wall to the air (- = the pan takes heat from the gas)', 1),
            ('wall_glass_top_W', 'Glass to the air (- = the glass takes heat)', 1),
            ('wall_rim_lip_W', 'Silicone lip to the air', 1), ('wall_rim_brim_W', 'Silicone brim to the air', 1),
            ('wall_deflector_W', 'Deflector to the air', 1),
            ('enthalpy_reveal_W', 'Lid exhaust in (enthalpy)', -1), ('enthalpy_inlet_gap_W', 'Drawn into the lid at the inlet', 1),
            ('enthalpy_air_sink_W', 'Taken in by the burner (room air)', 1),
            ('enthalpy_far_top_W', 'Leaving through the top of the room', 1), ('enthalpy_far_side_W', 'Leaving through the side of the room', 1),
            ('balance_W', 'Balance (walls - net enthalpy out)', 1)]
    rows = []
    for k, lab, sg in keys:
        r = [lab]
        for n in names:
            c = C.get(n)
            if not c:
                r.append('not run')
                continue
            v = c['heat_budget_W'].get(k)
            r.append(f0(sg * v) if v is not None else '-')
        rows.append(r)
    return table(['Heat flow (W)'] + heads, rows)
