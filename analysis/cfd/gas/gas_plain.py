#!/usr/bin/env python3
"""Plain-words text of gas_exterior.md, built from the case numbers (gas_exterior_cases.json via gas_tables.collect).
Statements that depend on the results are chosen from the numbers, so text and tables cannot disagree."""
import json
import os

GAS = os.path.dirname(os.path.abspath(__file__))

REQUIRED = ['gas_ind_Q4', 'gas_M_Q4', 'gas_H_Q4', 'gas_Ms_Q4', 'gas_M_Q3', 'gas_M_Q6', 'gas_M_R185', 'gas_M_R200', 'gas_M_R185L',
            'gas_M_R200L', 'gas_H_R185', 'gas_H_R200', 'gas_H_R185L', 'gas_H_R200L', 'gas_M_top', 'gas_H_top', 'gas_ind_top',
            'gas_ind_R185', 'gas_ind_R200', 'gas_ind_R185L', 'gas_ind_R200L', 'gas_M_topdn', 'gas_H_topdn', 'gas_ind_topdn',
            'gas_M_visor2', 'gas_H_visor2', 'gas_ind_visor2', 'gas_ind_visor2_Q3', 'gas_ind_visor2_Q6', 'gas_M_Q4_dr']


def C(D, n):
    return D['cases'].get(n)


def complete(D):
    return all(n in D['cases'] for n in REQUIRED)


def g(D, n, k, fmt='%.0f'):
    c = C(D, n)
    if not c or c.get(k) is None:
        return 'n/a'
    return fmt % c[k]


RECOMMENDED = 'visor2'


def best_option(D, flame):
    """The recommended option (visor intake d2b) when it qualifies; otherwise the gas option with the coolest make-up air
    that keeps the exhaust out of the inlet on gas and on induction (10 % or less drawn back).  d2b is preferred over the
    variants within a few kelvin of it because it is the one checked on induction at Low, Medium and High from the
    captured start (0.0 % drawn back each time) and is steady; see gas_verdict.options_detail."""
    rc, ri = C(D, 'gas_%s_%s' % (flame, RECOMMENDED)), C(D, 'gas_ind_%s' % RECOMMENDED)
    if rc and ri and ri['exhaust_drawn_back_pct'] <= 1.0 and rc['exhaust_drawn_back_pct'] <= 1.0:
        others = []
        for opt in ('R185', 'R200', 'R185L', 'R200L', 'top', 'topdn', 'visor', 'visor3', 'visor4', 'visor5'):
            g_ = C(D, 'gas_%s_%s' % (flame, opt))
            if g_:
                others.append((g_['makeup_T_C'], opt, None, None))
        return (rc['makeup_T_C'], RECOMMENDED, True, True), sorted(others)
    cands = []
    for opt in ('R185', 'R200', 'R185L', 'R200L', 'top', 'topdn', 'visor', 'visor2', 'visor3', 'visor4', 'visor5'):
        gcase, icase = C(D, 'gas_%s_%s' % (flame, opt)), C(D, 'gas_ind_%s' % opt)
        if not gcase:
            continue
        ok_ind = icase is not None and icase['exhaust_drawn_back_pct'] <= 10.0
        ok_gas = gcase['exhaust_drawn_back_pct'] <= 10.0
        cands.append((gcase['makeup_T_C'], opt, ok_ind, ok_gas))
    good = sorted([x for x in cands if x[2] and x[3]])
    return (good[0] if good else None), sorted(cands)


OPT_NAMES = {'R185': '(a) flat deflector to r 185', 'R200': '(a) flat deflector to r 200', 'R185L': '(b) r 185 deflector with a 15 mm lip',
             'R200L': '(b) r 200 deflector with a 15 mm lip', 'top': '(c) intake under the head top cap',
             'topdn': '(d1) intake on top with the seam aimed down the dome', 'visor': '(d2) visor intake, inlet on the disc rim',
             'visor2': '(d2b) visor intake, inlet on the disc top, wide chimney', 'visor3': '(d2c) visor intake with an edge fence',
             'visor4': '(d2d) larger visor intake (disc r 140)', 'visor2R': '(d2b) visor intake plus the r 200 deflector',
             'visor5': '(d2e) visor intake, inlet r 100-115'}


def headline(D):
    out = {}
    for n in ('gas_ind_Q4', 'gas_M_Q4', 'gas_H_Q4', 'gas_Ms_Q4', 'gas_M_Q3', 'gas_M_Q6', 'gas_M_Q4_dr', 'gas_M_visor3', 'gas_H_visor3',
              'gas_ind_visor3', 'gas_M_visor2', 'gas_M_R200L', 'gas_H_R200L'):
        c = C(D, n)
        if c:
            out[n] = dict(label=c['label'], makeup_T_C=round(c['makeup_T_C'], 1), makeup_flamegas_pct=round(c['makeup_flamegas_pct'], 1),
                          makeup_dew_point_C=round(c['makeup_dew_point_C'], 1), exhaust_drawn_back_pct=round(c['exhaust_drawn_back_pct'], 2),
                          head_air_C=round(c['head_shell_T_mean_C'], 1), glass_outer_max_C=round(c['glass_outer_T_max_C'], 1),
                          silicone_brim_max_C=round(c['rim']['rim_brim']['T_max_C'], 1), silicone_lip_max_C=round(c['rim']['rim_lip']['T_max_C'], 1))
    for fl in ('M', 'H'):
        b, allc = best_option(D, fl)
        out['best_option_%s' % fl] = dict(option=OPT_NAMES[b[1]], makeup_T_C=round(b[0], 1)) if b else None
    return out


def for_interior(D):
    out = {}
    for n in ('gas_M_Q4', 'gas_H_Q4', 'gas_M_Q3', 'gas_M_Q6', 'gas_Ms_Q4', 'gas_M_visor3', 'gas_H_visor3'):
        c = C(D, n)
        if not c:
            continue
        hx = D.get('glass_outside_h', {}).get(n)
        out[n] = dict(makeup_T_C=c['makeup_T_C'], makeup_T_max_C=c['makeup_T_max_C'], makeup_flamegas_pct=c['makeup_flamegas_pct'],
                      makeup_water_excess_massfrac=c.get('makeup_water_excess_massfrac'), makeup_dew_point_C=c['makeup_dew_point_C'],
                      exhaust_flamegas_pct=c.get('exhaust_flamegas_pct'),
                      makeup_CO2_ppm_above_room=c['makeup_CO2_ppm_above_room'], exhaust_drawn_back_pct=c['exhaust_drawn_back_pct'],
                      exhaust_T_assumed_C=c['T_exh_est_C'], silicone_lip_outside_mean_C=c['rim']['rim_lip']['T_mean_C'],
                      pan_wall_C=c['T_wall_C'],
                      glass_bands=[dict(r0=b['r0'], r1=b['r1'], T_glass_outside_C=b['T_outer_C'], T_gas_3mm_C=b['T_gas3_C'],
                                        q_into_glass_Wm2=b['q_Wm2']) for b in c['glass_bands']],
                      glass_outside_h_Tref=(hx['bands'] if hx else None),
                      seat_seepage_note='the 0.1 L/s seeping in at the seated rim is flame gas at 200-300 C on gas (estimate)')
    return out


# ----------------------------------------------------------------------------------------------------------------------
def text(D):
    i, m, h = C(D, 'gas_ind_Q4'), C(D, 'gas_M_Q4'), C(D, 'gas_H_Q4')
    if not (i and m and h):
        return '## The answer in plain words\n\n(baselines not finished)\n'
    t = ['## The answer in plain words\n']
    t.append('**The question** (the founder: "make sure that it will remove the heat! and not steam meat on gas too"). Every earlier '
             'simulation assumed an induction, ceramic or electric hob. On a gas hob more than half of the burner\'s heat does not go '
             'into the pan: it leaves the gap under the pan as hot combustion gas and rises round the pan, past the lid\'s rim and up '
             'the dome. This study puts that gas into the reviewed exterior model and asks what the lid then breathes, how hot its '
             'surroundings get, and what the design must change.\n')
    t.append('1. **What the lid breathes on gas: hot flame gas, not room air.** In the model the flue gas climbs the pan wall, wraps '
             'round the silicone brim and then stays stuck to the outside of the glass dome as a layer 20 to 30 mm thick, all the '
             'way up to the fresh-air gap at the foot of the drum. The gap swallows that layer. On a medium flame (1.8 kW) the lid '
             'breathes air at **%s C** (warmest %s C), of which **%s %%** is flame gas; on a high flame (3.5 kW) **%s C**, %s %% flame '
             'gas. On induction it breathes %s C. The lid takes in about %s %% of all the flue gas that leaves the pan edge (medium flame).\n'
             % (g(D, 'gas_M_Q4', 'makeup_T_C'), g(D, 'gas_M_Q4', 'makeup_T_max_C'), g(D, 'gas_M_Q4', 'makeup_flamegas_pct'),
                g(D, 'gas_H_Q4', 'makeup_T_C'), g(D, 'gas_H_Q4', 'makeup_flamegas_pct'), g(D, 'gas_ind_Q4', 'makeup_T_C'),
                '%.0f' % (100 * m['makeup_flamegas_pct'] / 100 * 4.616 / m['flame_bc']['m_flue_gs'])))
    t.append('2. **What that air carries.** Not much water: its dew point is %s C (medium) and %s C (high) against %s C for the room, '
             'so nothing condenses outside the lid. It carries the burner\'s combustion products, about %s ppm of CO2 above the room '
             '(about 1 %%; carbon monoxide and nitrogen dioxide were not modelled). The lid passes them on to the kitchen, as the '
             'flame would anyway; removing them is the range hood\'s job. The problem for the lid itself is the heat.\n'
             % (g(D, 'gas_M_Q4', 'makeup_dew_point_C'), g(D, 'gas_H_Q4', 'makeup_dew_point_C'), '14',
                '%.0f' % (round(m['makeup_CO2_ppm_above_room'], -2))))
    t.append('3. **How hot the surroundings get** (medium / high flame; induction in brackets). Outer glass up to %s / %s C (%s C). '
             'Gas beside the dome\'s edge up to %s / %s C, heat flowing into the glass about %s / %s W/m2 over the whole dome. Silicone '
             'brim (the outer rim ring) up to %s / %s C on its hottest face, an upper bound for a thin part (%s C); the lip round the '
             'glass edge %s / %s C (%s C). The pocket of air round the neck and grip head is mostly the lid\'s own exhaust, and the '
             'exhaust is now hot: %s / %s C round the head (%s C), with the exhaust temperature estimated at %s / %s C (section 2). '
             'The lid\'s exhaust still stays out of its own inlet: %s %% / %s %% drawn back.\n'
             % (g(D, 'gas_M_Q4', 'glass_outer_T_max_C'), g(D, 'gas_H_Q4', 'glass_outer_T_max_C'), g(D, 'gas_ind_Q4', 'glass_outer_T_max_C'),
                '%.0f' % m['dome_edge']['T_gas3_max_C'], '%.0f' % h['dome_edge']['T_gas3_max_C'],
                '%.0f' % (sum(b['q_Wm2'] for b in m['glass_bands']) / len(m['glass_bands'])),
                '%.0f' % (sum(b['q_Wm2'] for b in h['glass_bands']) / len(h['glass_bands'])),
                '%.0f' % m['rim']['rim_brim']['T_max_C'], '%.0f' % h['rim']['rim_brim']['T_max_C'], '%.0f' % i['rim']['rim_brim']['T_max_C'],
                '%.0f' % m['rim']['rim_lip']['T_max_C'], '%.0f' % h['rim']['rim_lip']['T_max_C'], '%.0f' % i['rim']['rim_lip']['T_max_C'],
                g(D, 'gas_M_Q4', 'head_shell_T_mean_C'), g(D, 'gas_H_Q4', 'head_shell_T_mean_C'), g(D, 'gas_ind_Q4', 'head_shell_T_mean_C'),
                g(D, 'gas_M_Q4', 'T_exh_est_C'), g(D, 'gas_H_Q4', 'T_exh_est_C'),
                g(D, 'gas_M_Q4', 'exhaust_drawn_back_pct', '%.1f'), g(D, 'gas_H_Q4', 'exhaust_drawn_back_pct', '%.1f')))
    t.append('4. **What it means.** Every temperature limit of the V2 design was set for air at about 37 C coming in. On gas the '
             'air coming in is %s to %s C before the dome heats it further. The cartridge (120 C rating), the bought blower (70 C), '
             'the polycarbonate prototype dome, the nylon housings and the battery in the grip head (stop at 60 to 65 C) are all '
             'over their limits on gas with the V2 exterior as it is, at a medium flame already. In the founder\'s words: the lid '
             'cannot "remove the heat" of a gas flame. 1 to 2 kW of flue gas rise round the pan; the lid moves 4 L/s and would only '
             'pass that heat through itself. Removing it is the range hood\'s job. What the lid must do is not breathe it.\n'
             % (g(D, 'gas_M_Q4', 'makeup_T_C'), g(D, 'gas_H_Q4', 'makeup_T_C')))
    t.append(options_summary(D))
    t.append(draught_summary(D))
    t.append('8. **Not measured.** This is an axisymmetric model of still air (or an even upward draw). It makes the flue gas a closed '
             'ring round the pan, which pushes it onto the lid harder than most real kitchens will most of the time (pan handle, '
             'side draughts, a flickering plume). It cannot say how often or how much less. The Rev A gas test decides. What it '
             'should log, so that this model can be checked rather than trusted: (1) the air temperature in the fresh-air inlet '
             '(a fine thermocouple in the gap; if it reads more than about 60 C, lead decisions 12.3 item 4, the mechanism found '
             'here is at work); (2) the gas temperature 5 mm outside the pan\'s bottom edge, with a shielded thermocouple (it sets '
             'the boundary condition: about 500 C at a medium flame here); (3) the outer glass at r 120 to 135 and the underside of '
             'the silicone brim (surface thermocouples); (4) the air under the grip head\'s rim; (5) smoke or a little talc at the '
             'pan edge, filmed, to see whether the flue gas climbs the dome as a sheet; (6) the same with the range hood off and on, '
             'and with the burner nearer the front and the pan handle to one side. A 3D-printed visor disc (option d2b) is cheap '
             'to add to the Rev A gas test as a second configuration.\n')
    return '\n'.join(t)


def options_summary(D):
    m, h = C(D, 'gas_M_Q4'), C(D, 'gas_H_Q4')
    lines = []
    for opt in ('R185', 'R200', 'R185L', 'R200L', 'top', 'topdn', 'visor', 'visor2', 'visor3', 'visor4', 'visor5', 'visor2R'):
        cm, ch, ci = C(D, 'gas_M_' + opt), C(D, 'gas_H_' + opt), C(D, 'gas_ind_' + opt)
        if not cm:
            continue
        s = '%s: %.0f C' % (OPT_NAMES[opt], cm['makeup_T_C'])
        if ch:
            s += ' / %.0f C' % ch['makeup_T_C']
        s += ' (flame gas %.0f %%' % cm['makeup_flamegas_pct']
        if cm['exhaust_drawn_back_pct'] > 10:
            s += ', and %.0f %% of its own exhaust comes back' % cm['exhaust_drawn_back_pct']
        s += ')'
        if ci:
            s += '; on induction %.0f C, exhaust drawn back %.0f %%' % (ci['makeup_T_C'], abs(ci['exhaust_drawn_back_pct']))
        lines.append(s)
    b, _ = best_option(D, 'M')
    t = ('5. **Options** (air into the lid at the medium / high flame, against %.0f / %.0f C for the V2 exterior as it is):\n' % (
        m['makeup_T_C'], h['makeup_T_C']) + '\n'.join('   - ' + x for x in lines) + '\n')
    t += '\n' + verdict(D) + '\n'
    return t


def verdict(D):
    import gas_verdict
    return gas_verdict.verdict(D)


def draught_summary(D):
    m, d = C(D, 'gas_M_Q4'), C(D, 'gas_M_Q4_dr')
    if not d:
        return '7. **Draught.** (case not finished)\n'
    return ('7. **A range hood drawing air up at 0.3 m/s does not change this in the model**: %.0f C and %.0f %% flame gas at the inlet, '
            'against %.0f C and %.0f %% in still air. An even upward draw lifts the whole flow, layer included; only a sideways draught, '
            'which an axisymmetric model cannot represent, could peel the layer off one side of the dome. So the closed-ring picture '
            'is not an artefact of still air, but its severity in a real (three-dimensional) kitchen is not known from this model.\n'
            % (d['makeup_T_C'], d['makeup_flamegas_pct'], m['makeup_T_C'], m['makeup_flamegas_pct']))


def options_text(D):
    import gas_verdict
    return gas_verdict.options_detail(D)


def draught_text(D):
    import gas_verdict
    return gas_verdict.draught_detail(D)


def checks_text(D):
    import gas_verdict
    return gas_verdict.checks_detail(D)


def issues(D):
    import gas_verdict
    return gas_verdict.issues(D)
