#!/usr/bin/env python3
"""Result sections of gas_exterior.md and the content of gas_exterior.json (numbers from gas_exterior_cases.json)."""
import json
import os

import numpy as np

import gas_report_tables as RT

GAS = os.path.dirname(os.path.abspath(__file__))
f0, f1 = RT.f0, RT.f1


def C(D, n):
    return D['cases'].get(n)


def v(D, n, key, fmt='%.0f', default='not run'):
    c = C(D, n)
    if not c or c.get(key) is None:
        return default
    return fmt % c[key]


# ------------------------------------------------------------------------------------------------------------------
def plain_words(D):
    import gas_plain
    return gas_plain.text(D)


# ------------------------------------------------------------------------------------------------------------------
def results_section(D):
    t = ['## 3. What the lid breathes on gas, and how hot its surroundings get (fixed V2 exterior)\n']
    t.append('All four columns: Medium fan (4.0 L/s out, 3.9 L/s in), seam aimed 30 degrees up, 12 in pan, still room air at 25 C. '
             '"Flame gas" is the share of the air that left the burner (the rest is room air it has mixed with, and, where '
             'stated, the lid\'s own exhaust). The lid exhaust temperature is the estimate of section 2.\n')
    t.append(RT.main_table(D, ['gas_ind_Q4', 'gas_M_Q4', 'gas_H_Q4', 'gas_Ms_Q4'],
                           ['Induction (reference)', 'Gas, medium flame 1.8 kW', 'Gas, high flame 3.5 kW',
                            'Gas, medium flame, 20 % more heat in the gas (sensitivity)']))
    t.append('\n**Fan speed on the medium flame** (V2 exterior; induction Medium for reference):\n')
    t.append(RT.option_table(D, [('Gas medium flame, Low 3 L/s', 'gas_M_Q3'), ('Induction, Medium 4 L/s', 'gas_ind_Q4'),
                                 ('Gas medium flame, Medium 4 L/s', 'gas_M_Q4'), ('Gas medium flame, High 6 L/s', 'gas_M_Q6')]))
    t.append('\nInduction at Low and High, from the fix study\'s coupled runs (`fix/fix_final.md`): air into the lid 41.7 C and 31.8 C, '
             'air round the head 54.6 C and 39.0 C, no exhaust drawn back (the induction reference here reproduces its Medium case).')
    t.append('\n**Where the heat goes** (room air round the lid, W; the lid exhaust and the inlet are counted relative to 25 C):\n')
    t.append(RT.budget_table(D, ['gas_ind_Q4', 'gas_M_Q4', 'gas_H_Q4'], ['Induction', 'Gas, medium flame', 'Gas, high flame']))
    m, h = C(D, 'gas_M_Q4'), C(D, 'gas_H_Q4')
    if m and h:
        t.append('\nThe pan wall takes %.0f W (medium) and %.0f W (high) from the flue gas as it climbs it, so the total thermal '
                 'efficiency in the model is %.0f %% and %.0f %% (base %.0f %% and %.0f %% plus the wall). Of the burner\'s heat, '
                 '%.0f W (medium) and %.0f W (high) still rise past the rim.\n'
                 % (m['Q_pan_wall_from_gas_W'], h['Q_pan_wall_from_gas_W'], 100 * m['eta_total'], 100 * h['eta_total'],
                    100 * m['flame_bc']['eta_base'], 100 * h['flame_bc']['eta_base'],
                    m['Q_flue_in_model_W'] - m['Q_pan_wall_from_gas_W'], h['Q_flue_in_model_W'] - h['Q_pan_wall_from_gas_W']))
    return '\n'.join(t)


# ------------------------------------------------------------------------------------------------------------------
def options_section(D, cost_table):
    t = ['## 4. Design options\n']
    t.append('Every gas option started from the trap state (`gas_trap`); every induction option from the captured exhaust pattern of '
             '`fix_base10`, as in the fix study. Medium fan. Exhaust drawn back on induction is the fix study\'s pass/fail number '
             '(target 10 % or less, 0.0 % for the fixed V2 exterior).\n')
    rows = [('**Fixed V2 exterior**', None)]
    groups = [
        ('V2 exterior as fixed', 'gas_M_Q4', 'gas_H_Q4', 'gas_ind_Q4'),
        ('(a) flat rim deflector to r 185', 'gas_M_R185', 'gas_H_R185', 'gas_ind_R185'),
        ('(a) flat rim deflector to r 200', 'gas_M_R200', 'gas_H_R200', 'gas_ind_R200'),
        ('(b) r 185 with a 15 mm turned-down lip', 'gas_M_R185L', 'gas_H_R185L', 'gas_ind_R185L'),
        ('(b) r 200 with a 15 mm turned-down lip', 'gas_M_R200L', 'gas_H_R200L', 'gas_ind_R200L'),
        ('(c) intake under the head top cap', 'gas_M_top', 'gas_H_top', 'gas_ind_top'),
        ('(d1) intake on top, seam aimed 30 deg down the dome (exhaust curtain)', 'gas_M_topdn', 'gas_H_topdn', 'gas_ind_topdn'),
        ('(d2) visor intake: disc r 70-110, inlet on its rim, 8.5 mm chimney', 'gas_M_visor', 'gas_H_visor', 'gas_ind_visor'),
        ('(d2b) visor intake: disc r 85-125, inlet on its top face r 105-125, 23.5 mm chimney', 'gas_M_visor2', 'gas_H_visor2', 'gas_ind_visor2'),
        ('(d2c) as (d2b), inlet r 92-112 and a 12 mm fence at the disc edge', 'gas_M_visor3', 'gas_H_visor3', 'gas_ind_visor3'),
        ('(d2d) larger visor: disc r 85-140, inlet on its top face r 115-140', 'gas_M_visor4', 'gas_H_visor4', 'gas_ind_visor4'),
        ('(d2e) as (d2b) with the inlet at r 100-115 and the outer 10 mm of the top face closed', 'gas_M_visor5', 'gas_H_visor5', 'gas_ind_visor5'),
        ('(d2b) combined with the r 200 deflector and lip', 'gas_M_visor2R', None, None),
    ]
    spec = []
    for lab, nm, nh, ni in groups:
        for x, suf in ((nm, ', medium flame'), (nh, ', high flame'), (ni, ', induction')):
            import gas_plain as _GP
            if x and (x in D['cases'] or x in _GP.REQUIRED):
                spec.append((lab + suf, x))
    t.append(RT.option_table(D, spec))
    t.append('\n**Robustness of the visor intake (d2b)** across fan speeds (induction cases started from the captured exhaust pattern of '
             '`fix_base10`, gas cases from the trap state):\n')
    t.append(RT.option_table(D, [('Induction, Low 3 L/s', 'gas_ind_visor2_Q3'), ('Induction, Medium 4 L/s', 'gas_ind_visor2'),
                                 ('Induction, High 6 L/s', 'gas_ind_visor2_Q6'),
                                 ('Gas medium flame, Medium 4 L/s', 'gas_M_visor2'), ('Gas medium flame, High 6 L/s', 'gas_M_visor2_Q6'),
                                 ('Gas high flame, Medium 4 L/s', 'gas_H_visor2')] if True else []))
    t.append('\n**What each option costs in size and mass** (estimates):\n')
    t.append(cost_table)
    import gas_plain
    t.append('\n' + gas_plain.options_text(D))
    return '\n'.join(t)


def draught_section(D):
    import gas_plain
    t = ['## 5. A draught: how much the closed-plume picture changes\n']
    t.append('The axisymmetric model can only represent a draught that is the same all round the lid. The case draws air up out '
             'of the top of the model room at 0.3 m/s averaged over its 0.84 m width (about 166 L/s, a range hood at a moderate '
             'setting), fed from the sides of the room; it is ramped in over 300 iterations from the still-air solution.\n')
    spec = [('Gas medium flame, still air', 'gas_M_Q4'), ('Gas medium flame, draught 0.3 m/s', 'gas_M_Q4_dr'),
            ('Gas medium flame, draught 0.15 m/s', 'gas_M_Q4_dr15'), ('Gas high flame, still air', 'gas_H_Q4'),
            ('Gas high flame, draught 0.3 m/s', 'gas_H_Q4_dr'), ('Gas medium flame, r 200 deflector with lip, draught 0.3 m/s', 'gas_M_R200L_dr'),
            ('Induction, still air', 'gas_ind_Q4'), ('Induction, draught 0.3 m/s', 'gas_ind_Q4_dr')]
    t.append(RT.option_table(D, [x for x in spec if x[1] in D['cases']]))
    t.append('\n' + gas_plain.draught_text(D))
    return '\n'.join(t)


def handover_section(D):
    t = ['## 6. For the gas interior study: what the lid breathes and what the glass sees\n']
    t.append('The exterior gives the interior its inputs at the fresh-air inlet and on the outside of the glass. Glass: the model '
             'below is the outside heat-transfer coefficient h and the gas reference temperature T_ref (q into the glass = h (T_ref '
             '- T_glass,outside)), found from two runs that differ only in how strongly the interior pulls the glass temperature '
             '(U_in 35 and 20 W/m2K). Use it as the outside condition of the interior glass instead of 12 W/m2K to a 25 C room. '
             'Bands with too small a temperature change between the two runs are left out.\n')
    rows = []
    for nm, lab in (('gas_M_Q4', 'medium flame'), ('gas_H_Q4', 'high flame')):
        hx = D.get('glass_outside_h', {}).get(nm)
        c = C(D, nm)
        if not c:
            continue
        for b in c['glass_bands']:
            hb = None
            if hx:
                hb = next((x for x in hx['bands'] if x['r0'] == b['r0']), None)
            rows.append([lab, 'r %d-%d' % (b['r0'], b['r1']), f0(b['T_outer_C']), f0(b['T_gas3_C']), f0(b['q_Wm2']),
                         f1(hb['h_Wm2K']) if hb else '-', f0(hb['T_ref_C']) if hb else '-', '%.0f' % (100 * b['sf3'])])
    t.append(RT.table(['Flame', 'Glass band', 'Glass outside (C)', 'Gas 3 mm off (C)', 'Heat into the glass (W/m2)', 'h (W/m2K)',
                       'T_ref (C)', 'Flame gas 3 mm off (%)'], rows))
    rows = []
    for nm, lab in (('gas_ind_Q4', 'Induction, Medium'), ('gas_M_Q4', 'Gas medium flame, Medium'), ('gas_H_Q4', 'Gas high flame, Medium'),
                    ('gas_M_Q3', 'Gas medium flame, Low'), ('gas_M_Q6', 'Gas medium flame, High')):
        c = C(D, nm)
        if not c:
            continue
        rows.append([lab, f1(c['makeup_T_C']), f1(c['makeup_T_max_C']), f1(c['makeup_flamegas_pct']), f0(c['makeup_CO2_ppm_above_room']),
                     f1(c['makeup_dew_point_C']), f1(c['exhaust_drawn_back_pct']), f0(c['rim']['rim_lip']['T_mean_C']),
                     f0(c['T_exh_est_C'])])
    t.append('\nInlet and rim (the interior model breathes this air instead of the 36.7 C of the induction design basis):\n')
    t.append(RT.table(['Case', 'Make-up air mean (C)', 'warmest (C)', 'Flame gas (%)', 'CO2 above room (ppm)', 'Dew point (C)',
                       'Exhaust drawn back (%)', 'Silicone lip outside (C)', 'Exhaust temperature assumed here (C)'], rows))
    t.append('\nThe 0.1 L/s that seeps in where the rim sits on the pan comes, on gas, from the hottest gas there is: about %s %% flame '
             'gas, at the temperature of the gas under the brim (200 to 300 C at the medium flame). The interior model fixes that '
             'seepage at 25 C; on gas it should be at least 200 C (estimate).\n'
             % (f0(100 * D['cases']['gas_M_Q4'].get('sf_seep_assumed', float('nan'))) if 'gas_M_Q4' in D['cases'] and
                D['cases']['gas_M_Q4'].get('sf_seep_assumed') is not None else '80'))
    return '\n'.join(t)


def checks_section(D):
    import gas_plain
    t = ['## 7. Checks\n']
    t.append(gas_plain.checks_text(D))
    t.append('\n' + RT.checks_table(D))
    return '\n'.join(t)


def files_section(D):
    return """## 9. Files and re-run

* `gas_exterior.md`, `gas_exterior.json`: this report and its key numbers; `gas_exterior_cases.json`: every case's numbers.
* `gas_burner_bc.py`, `burner_bc.json`: the burner boundary condition (section 1).
* `gas_ext.py`: case generator, runner, metrics (reuses `fix/ext_fix.py`, `ext_case.py`, `phcase.py`, `phmesh.py`,
  `phpost.py`); `gas_cases.json`: the case registry (label, parameters, start state of every case).
* `gas_tables.py`, `gas_report_tables.py`, `gas_report_static.py`, `gas_summary.py`, `gas_plain.py`, `gas_report.py`: tables and
  this report. `gas_figs.py`: figures.
* Figures: `gas_temperature.png`, `gas_flamegas.png` (air temperature and flame-gas share: the V2 exterior at the medium and
  high flame and the best option, the visor intake (d2b), at both flames); `gas_options_temperature.png` (options (b), (c),
  (d1), (d2b) at the medium flame, and the V2 exterior and the visor on induction).
* `cases/gas_*`: case folders (mesh, final fields with iteration averages, `log.solver`, `ext_setup.json`, `updates.json`,
  `metrics.json`); `cases/<name>.run.log`; `cases/_queue*.log`: the order the cases ran in.

```bash
cd /home/user/panhalo/analysis/cfd/gas
python3 gas_burner_bc.py                       # burner boundary condition
nice python3 gas_ext.py run gas_trap           # trap state, then any case of gas_cases.json:
python3 gas_ext.py queue gas_M_Q4 gas_H_Q4 -j 2   # at most two solvers, finished cases skipped
python3 gas_ext.py post gas_M_Q4               # recompute metrics.json
python3 gas_report.py                          # this report and the json
python3 gas_figs.py temperature gas_M_Q4 gas_H_Q4 gas_M_visor2 gas_H_visor2 --ncol 2 --out gas_temperature.png
```
"""


def json_out(D):
    import gas_plain
    b = json.load(open(os.path.join(GAS, 'burner_bc.json')))
    keep = ['makeup_T_C', 'makeup_T_max_C', 'makeup_flamegas_pct', 'makeup_CO2_ppm_above_room', 'makeup_dew_point_C',
            'exhaust_drawn_back_pct', 'makeup_exhaust_share_pct', 'T_exh_est_C', 'head_shell_T_mean_C', 'head_shell_T_max_C',
            'under_head_T_mean_C', 'head_shell_flamegas_mean_pct', 'forearm_T_max_C', 'glass_outer_T_mean_C', 'glass_outer_T_max_C',
            'glass_Q_from_outside_W', 'glass_bands', 'dome_edge', 'rim', 'eta_total', 'Q_pan_wall_from_gas_W', 'T_wall_C',
            'rim_R', 'lip_drop', 'intake', 'draught', 'fan', 'flame', 'hob', 'label']
    cases = {n: {k: c.get(k) for k in keep} for n, c in D['cases'].items()}
    units = dict(temperatures='C', shares='percent of the air (mass)', CO2='ppm by volume above the room', heat_flux='W/m2',
                 heat='W', lengths='mm')
    return dict(title='PanHalo V2 on a gas hob: exterior (room air round the lid)', date='2026-11-27',
                status='complete' if gas_plain.complete(D) else 'partial: some cases not run (marked)',
                note='Every number is a model estimate (axisymmetric steady RANS), not a measurement.',
                units=units, burner_bc={k: b[k] for k in ('M', 'H', 'Ms')}, burner_uncertainty_band={'medium': b['_band_medium'], 'high': b['_band_high']},
                headline=gas_plain.headline(D), cases=cases,
                glass_outside_h={k: (v['bands'] if v else None) for k, v in D.get('glass_outside_h', {}).items()},
                for_interior=gas_plain.for_interior(D), issues_for_lead=gas_plain.issues(D))


def plain_section(D):
    """Prediction for the founder's quick test of PROTO_BRIEF 10.5 item 11 (plain glass lid on their gas burner,
    thermometer 2 to 3 cm above the knob), from the plain-lid cases gas_M_plain / gas_H_plain."""
    import json as _j
    rows = []
    got = {}
    for nm, lab in (('gas_M_plain', 'medium flame 1.8 kW'), ('gas_H_plain', 'high flame 3.5 kW')):
        f = os.path.join(GAS, 'cases', nm, 'metrics.json')
        if not os.path.exists(f):
            rows.append([lab, 'not run', '-', '-', '-'])
            continue
        m = _j.load(open(f))
        got[nm] = m
        pr = m['probes_above_knob']
        rows.append([lab, '%.0f' % pr['r2_dz20']['T_C'], '%.0f' % pr['r2_dz30']['T_C'], '%.0f' % pr['r20_dz25']['T_C'],
                     '%.0f' % m['robin']['glass_top']['T_max_C']])
    t = ['\n### 5.1 What the model predicts for the founder\'s quick test (prototype brief 10.5 item 11)\n']
    t.append('The brief asks the founder to hold a thermometer probe 2 to 3 cm above the knob of a plain glass lid on a 12 in pan '
             'over their own gas burner. Two cases give the model\'s answer: the same lid with no fan, no exhaust and no inlet (the '
             'drum and grip head stand in for a knob), medium and high flame, still air. The inside of the glass keeps the fan-on '
             'interior response of section 2 (a plain lid\'s dome runs hotter inside, so the glass would be a little hotter; the air '
             'above the knob is set by the flue gas). Estimates, not measurements.\n')
    t.append(RT.table(['Flame', 'Air 20 mm above the knob, on its axis (C)', '30 mm above (C)', '25 mm above, 20 mm off the axis (C)',
                       'Outer glass, hottest (C)'], rows))
    if 'gas_M_plain' in got:
        v = got['gas_M_plain']['probes_above_knob']['r2_dz25']['T_C']
        t.append('\nHow to read the founder\'s reading against it: the model, with its closed ring of flue gas, gives about %.0f C at '
                 'the medium flame. A reading close to that means the real kitchen behaves like the model and everything in this report '
                 'applies as it stands; a reading far below it (the brief\'s "under about 60 C") means the real plume is more broken up than '
                 'the axisymmetric model makes it, and the inlet temperatures here are pessimistic by a similar share. One reading, one '
                 'stove: repeat it with the burner at the flame the founder sears at, and with the hood on and off.' % v)
    return '\n'.join(t)
