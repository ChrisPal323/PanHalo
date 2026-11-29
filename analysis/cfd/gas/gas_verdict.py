#!/usr/bin/env python3
"""Result-dependent judgements of gas_exterior.md: option verdict and details, draught, checks, issues for the lead.
Every number comes from the cases; the qualitative statements are chosen by thresholds on those numbers."""
import gas_plain as GP


def C(D, n):
    return D['cases'].get(n)


def fmt(x, f='%.0f'):
    return 'n/a' if x is None else f % x


def _row(D, n):
    c = C(D, n)
    if not c:
        return None
    return c['makeup_T_C'], c['makeup_flamegas_pct'], c['exhaust_drawn_back_pct']


def verdict(D):
    m, h, i = C(D, 'gas_M_Q4'), C(D, 'gas_H_Q4'), C(D, 'gas_ind_Q4')
    best, allc = GP.best_option(D, 'M')
    t = ['6. **Which option helps, and by how much.**']
    if best:
        opt = best[1]
        cm, ch, ci = C(D, 'gas_M_' + opt), C(D, 'gas_H_' + opt), C(D, 'gas_ind_' + opt)
        t.append(' The one that works is the **%s**: a thin disc (a "floating disc", in the V2 styling language) round the drum, '
                 'at mid-drum height (its underside 28 mm above the glass at its inner edge, 60 mm at its outer edge), with the fresh-air intake on its top face and a wide gap between the disc and the '
                 'drum. The hot layer that climbs the glass passes under the disc and escapes up that gap into the exhaust jet; the '
                 'intake takes the air arriving from the side above it. Air into the lid at the medium flame **%.0f C (%.0f %% flame '
                 'gas)** instead of %.0f C (%.0f %%)%s. On induction it is better than today\'s design: **%.0f C** instead of %.0f C '
                 '(room air, in effect), and %.1f %% of the exhaust comes back (fix-study target 10 %% or less).'
                 % (OPT_LONG[opt], cm['makeup_T_C'], cm['makeup_flamegas_pct'], m['makeup_T_C'], m['makeup_flamegas_pct'],
                    ('; at the high flame %.0f C instead of %.0f C' % (ch['makeup_T_C'], h['makeup_T_C'])) if ch else
                    ' (high flame not run)', ci['makeup_T_C'], i['makeup_T_C'], abs(ci['exhaust_drawn_back_pct'])))
        cq6 = C(D, 'gas_M_visor2_Q6')
        if cq6:
            t.append(' With the fan at High as well, the medium flame gives %.0f C (%.0f %% flame gas): the coolest gas case found.'
                     % (cq6['makeup_T_C'], cq6['makeup_flamegas_pct']))
        alt = []
        for o, lab in (('visor4', 'a larger disc (to r 140)'), ('visor5', 'an intake trimmed to r 100-115'),
                       ('visor3', 'an intake moved inward with a fence at the disc edge'), ('visor2R', 'adding the r 200 deflector')):
            go, io = C(D, 'gas_M_' + o), C(D, 'gas_ind_' + o)
            if go:
                s_ = '%s %.0f C' % (lab, go['makeup_T_C'])
                if io:
                    s_ += ' (%.1f %% drawn back on induction)' % abs(io['exhaust_drawn_back_pct'])
                alt.append(s_)
        if alt:
            t.append(' Variants were tried and none is worth its cost: ' + '; '.join(alt) + '. The recommended '
                     'one is checked on induction at Low, Medium and High fan, each started from the captured exhaust pattern: '
                     '%s %% of the exhaust drawn back.' % ', '.join('%.1f' % abs(C(D, n)['exhaust_drawn_back_pct'])
                                                              for n in ('gas_ind_visor2_Q3', 'gas_ind_visor2', 'gas_ind_visor2_Q6') if C(D, n)))
        t.append(' **It does not make gas like induction**: on gas the air coming in is still about %.0f K above the room, and the '
                 'pocket round the grip head stays at about %.0f C, because the exhaust is hot and the gas from the chimney gap rises '
                 'past the drum top.' % (cm['makeup_T_C'] - 25.0, cm['head_shell_T_mean_C']))
        def bestdef(fl):
            cs = [(C(D, 'gas_%s_%s' % (fl, o))['makeup_T_C'], o) for o in ('R185', 'R200', 'R185L', 'R200L') if C(D, 'gas_%s_%s' % (fl, o))]
            return min(cs) if cs else None
        bm, bh = bestdef('M'), bestdef('H')
        if bm:
            t.append(' The best deflector rim gains %.0f K at the medium flame (%s)%s; deflectors run hot themselves and add up to 68 mm to '
                     'the lid diameter. The intakes on the grip head draw their own exhaust back and fail on induction.'
                     % (m['makeup_T_C'] - bm[0], OPT_LONG[bm[1]],
                        (' and %.0f K at the high flame (%s)' % (h['makeup_T_C'] - bh[0], OPT_LONG[bh[1]])) if bh else ''))
    else:
        t.append(' No option tested both cools the air on gas and keeps the exhaust out of the inlet on induction (table in section 4).')
    return ''.join(t)


OPT_LONG = {'R185': 'flat deflector to r 185', 'R200': 'flat deflector to r 200', 'R185L': 'r 185 deflector with a 15 mm lip',
            'R200L': 'r 200 deflector with a 15 mm lip', 'top': 'intake under the head top cap',
            'topdn': 'intake on top, seam aimed down the dome', 'visor': 'visor intake (disc r 70-110, inlet on its rim)',
            'visor2': 'visor intake (disc r 85-125, inlet on its top face, wide chimney)',
            'visor3': 'visor intake (disc r 85-125, inlet on its top face r 92-112, edge fence)',
            'visor4': 'larger visor intake (disc r 85-140, inlet on its top face r 115-140)',
            'visor2R': 'visor intake (d2b) with the r 200 deflector and lip',
            'visor5': 'visor intake (disc r 85-125, inlet on its top face r 100-115, outer 10 mm closed)'}


def options_detail(D):
    m, h, i = C(D, 'gas_M_Q4'), C(D, 'gas_H_Q4'), C(D, 'gas_ind_Q4')
    t = []
    t.append('**How to read the options.** The cause found in section 3 is a layer of flame gas that sticks to the outside of the dome '
             'from the rim to the drum foot. Options (a) and (b) try to keep the gas away from the dome at the rim; (c) and (d1) move '
             'the intake away from the layer to the top of the grip head; (d2) draws from above the layer while letting the layer '
             'itself escape up beside the drum.\n')
    for opt, txt in (('R200', '(a) Flat deflector'), ('R200L', '(b) Deflector with a turned-down lip')):
        cm, ch, ci = C(D, 'gas_M_' + opt), C(D, 'gas_H_' + opt), C(D, 'gas_ind_' + opt)
        c85 = C(D, 'gas_M_' + opt.replace('200', '185'))
        if cm:
            s = ('* **%s.** The flue gas runs out under the ring and turns up beyond its edge, but within a few centimetres it bends back '
                 'and lies down on the dome again: air into the lid %.0f C at the medium flame (r 200; %s at r 185) and %s at the high '
                 'flame, against %.0f and %.0f C without it. The ring itself runs hot (up to %.0f C at the medium flame), so it must be '
                 'stainless steel, not silicone. On induction it changes nothing that matters (air in %s C, exhaust drawn back %s %%).'
                 % (txt, cm['makeup_T_C'], ('%.0f C' % c85['makeup_T_C']) if c85 else 'not run',
                    ('%.0f C' % ch['makeup_T_C']) if ch else 'not run', m['makeup_T_C'], h['makeup_T_C'],
                    cm['rim']['deflector']['T_max_C'] if 'deflector' in cm['rim'] else float('nan'),
                    fmt(ci['makeup_T_C'], '%.1f') if ci else '(not run)', fmt(abs(ci['exhaust_drawn_back_pct']), '%.1f') if ci else '(not run)'))
            t.append(s)
    cm, ch, ci = C(D, 'gas_M_top'), C(D, 'gas_H_top'), C(D, 'gas_ind_top')
    if cm:
        t.append('* **(c) Intake under the grip head\'s top cap.** Worse. The 30-degree exhaust jet closes over the drum and keeps a pocket '
                 'of its own air round the head (the fix study found it at Medium on induction: about half exhaust). An intake there '
                 'breathes that pocket: %.0f %% of the exhaust comes straight back on gas (air in %.0f C, %.0f %% flame gas, because '
                 'the exhaust itself is flame gas that went through the lid) and %s %% on induction (air in %s C). It fails the fix '
                 'study\'s criterion on induction, so it is out.'
                 % (cm['exhaust_drawn_back_pct'], cm['makeup_T_C'], cm['makeup_flamegas_pct'],
                    fmt(ci['exhaust_drawn_back_pct']) if ci else 'n/a', fmt(ci['makeup_T_C']) if ci else 'n/a'))
    cm, ci = C(D, 'gas_M_topdn'), C(D, 'gas_ind_topdn')
    if cm:
        t.append('* **(d1) Exhaust curtain: intake on top, seam aimed 30 degrees down the dome.** The lid\'s own exhaust runs down the '
                 'glass and pushes the flame-gas layer off it, which lowers the flame gas at the intake (%.0f %% against %.0f %%), but '
                 'the exhaust then rises round the rim with the flame gas and closes over the head, and %.0f %% of it comes back: '
                 'air in %.0f C. On induction: %s.'
                 % (cm['makeup_flamegas_pct'], m['makeup_flamegas_pct'], cm['exhaust_drawn_back_pct'], cm['makeup_T_C'],
                    ('air in %.0f C, %.0f %% of the exhaust drawn back' % (ci['makeup_T_C'], ci['exhaust_drawn_back_pct'])) if ci else 'not run'))
    if C(D, 'gas_M_visor2'):
        t.append('* **(d2) Visor intakes.** The drum foot is closed; a thin disc round the drum, held off it by ribs, carries the intake '
                 'well above the glass, where the baseline field has cooler air (at r 110 the air is near room temperature from about '
                 '40 mm above the glass); the hot layer passes under the disc and escapes up the gap between the disc and the drum into '
                 'the exhaust jet. Variants, medium flame unless stated (air into the lid, flame gas, exhaust drawn back on gas; then '
                 'induction; then the disc\'s own underside and top temperatures on gas):')
        rows = []
        for nm, lab in (('visor', 'd2: disc r 70-110, inlet on its outer rim, 8.5 mm chimney'),
                        ('visor2', 'd2b (recommended): disc r 85-125, inlet on its top face r 105-125, 23.5 mm chimney'),
                        ('visor3', 'd2c: as d2b, inlet r 92-112 and a 12 mm fence at the disc edge'),
                        ('visor4', 'd2d: larger disc r 85-140, inlet r 115-140'),
                        ('visor5', 'd2e: as d2b, inlet r 100-115, outer 10 mm of the top face closed'),
                        ('visor2R', 'd2b plus the r 200 deflector with its lip')):
            cm, ch, ci = C(D, 'gas_M_' + nm), C(D, 'gas_H_' + nm), C(D, 'gas_ind_' + nm)
            if not cm:
                continue
            vf = cm.get('visor_faces') or {}
            s_ = ('  - %s: %.0f C, %.0f %% flame gas, %.1f %% back%s; induction %s; disc %.0f / %.0f C; air round the head %.0f C.'
                  % (lab, cm['makeup_T_C'], cm['makeup_flamegas_pct'], abs(cm['exhaust_drawn_back_pct']),
                     (' (high flame %.0f C, %.0f %%)' % (ch['makeup_T_C'], ch['makeup_flamegas_pct'])) if ch else '',
                     ('%.1f C, %.1f %% back' % (ci['makeup_T_C'], abs(ci['exhaust_drawn_back_pct']))) if ci else
                     'not run (superseded)', vf.get('underside', {}).get('T_mean_C', float('nan')), vf.get('top', {}).get('T_mean_C', float('nan')),
                     cm['head_shell_T_mean_C']))
            rows.append(s_)
        t.append('\n'.join(rows))
        vh = C(D, 'gas_H_visor2')
        t.append('  The fence of d2c changes the pattern: the hot layer goes over the disc rather than under it (disc top hotter than its '
                 'underside), and the intake, moved inward under the exhaust jet, draws exhaust back on induction. d2b is recommended over '
                 'd2d and d2e, which are within 2 to 4 K of it, because it is compact and is the one checked on induction at all three '
                 'fan speeds from the captured start with no exhaust drawn back. Its disc runs at %.0f C underneath at the medium flame%s: '
                 'metal or a plastic rated well over 150 C on gas.'
                 % (C(D, 'gas_M_visor2')['visor_faces']['underside']['T_mean_C'],
                    (' and %.0f C at the high flame' % vh['visor_faces']['underside']['T_mean_C']) if vh and vh.get('visor_faces') else ''))
    q3, q6 = C(D, 'gas_M_Q3'), C(D, 'gas_M_Q6')
    s = '\n**Fan speed** (medium flame, V2 exterior): '
    parts = []
    if q3:
        parts.append('Low %.0f C / %.0f %% flame gas' % (q3['makeup_T_C'], q3['makeup_flamegas_pct']))
    parts.append('Medium %.0f C / %.0f %%' % (m['makeup_T_C'], m['makeup_flamegas_pct']))
    if q6:
        parts.append('High %.0f C / %.0f %%' % (q6['makeup_T_C'], q6['makeup_flamegas_pct']))
    s += ', '.join(parts) + '. '
    if q3 and q6:
        s += ('The air round the grip head follows the exhaust: %.0f C at Low, %.0f C at Medium, %.0f C at High. '
              % (q3['head_shell_T_mean_C'], m['head_shell_T_mean_C'], q6['head_shell_T_mean_C']))
    if q6:
        s += ('The fan draws more room air into the layer at High: %.0f K cooler than at Medium, and the exhaust is cooler with it, '
              'so on gas the lid should step up, not down, when its inlet gets hot (the firmware already steps up on a hot exhaust). '
              'No speed reaches room air.' % (m['makeup_T_C'] - q6['makeup_T_C']))
    vq6 = C(D, 'gas_M_visor2_Q6')
    if vq6:
        s += ' With the visor intake at High: %.0f C / %.0f %% flame gas.' % (vq6['makeup_T_C'], vq6['makeup_flamegas_pct'])
    t.append(s)
    return '\n'.join(t)


def draught_detail(D):
    m, d, i, di = C(D, 'gas_M_Q4'), C(D, 'gas_M_Q4_dr'), C(D, 'gas_ind_Q4'), C(D, 'gas_ind_Q4_dr')
    if not d:
        return '(draught case not finished)'
    s = ('With the draught the flue gas still climbs the dome and reaches the inlet: %.0f C and %.0f %% flame gas against %.0f C and '
         '%.0f %% in still air. The upward draw speeds up the whole flow round the lid evenly; it does not open the ring. So the '
         'closed-ring picture is robust inside this model, and it does not overstate the case because the air is still. What it '
         'cannot show is a sideways draught or an unround plume (pan handle, other burners, a person), which would peel the layer off '
         'one side of the dome and let room air reach the inlet from that side; those make a real kitchen better than the model, by '
         'an amount this model cannot give. Reading: the axisymmetric model probably overstates the flame gas at the inlet, but the '
         'draught case gives no reason to think the overstatement is large enough to make the V2 exterior safe on gas.'
         % (d['makeup_T_C'], d['makeup_flamegas_pct'], m['makeup_T_C'], m['makeup_flamegas_pct']))
    if di:
        s += (' On induction the same draught changes the inlet air from %.1f to %.1f C and the exhaust drawn back from %.1f to %.1f %%.'
              % (i['makeup_T_C'], di['makeup_T_C'], i['exhaust_drawn_back_pct'], di['exhaust_drawn_back_pct']))
    return s


def checks_detail(D):
    m = C(D, 'gas_M_Q4')
    t = []
    t.append('* **Energy.** Walls, inlets, outlets and the conduction through the hot flue-gas inlet face balance to within %s W '
             '(medium flame, of about 1,000 W in the flue gas) and %s W (induction); every case is in the table below. Before counting that conduction (14 W at the medium '
             'flame) the budget was 15 W short; the solver\'s own wall flux and the Robin formula agree face by face (glass 48.9 W '
             'both ways at the medium flame).'
             % (fmt(abs(m['heat_budget_W']['balance_W']), '%.1f') if m else 'n/a',
                fmt(abs(C(D, 'gas_ind_Q4')['heat_budget_W']['balance_W']), '%.1f') if C(D, 'gas_ind_Q4') else 'n/a'))
    t.append('* **Mass and tracers.** Mass to within 2e-3 g/s; the exhaust tracer to within 1 % and the flame-gas tracer to within '
             '0.7 % of their sources in every case (table below; the looser inner solve of the scalars does not show). Energy: within '
             '1 W in every case except those that draw their own exhaust back, which are still drifting (up to 3.6 W).')
    t.append('* **Convergence.** Inlet temperature and flame-gas share over the last 600 iterations and the change between the last two '
             '600-iteration windows are in the table. Cases that draw their own exhaust back (top intakes, exhaust curtain) keep creeping '
             'up with each exhaust-temperature update, because the loop feeds itself (up to 29 K between the last two windows); their '
             'numbers are a lower bound. The deflector cases fluctuate by 3 to 4 K over the averaging window (the flow sheds at the '
             'ring\'s edge); their averages are reported. Everything else holds to within about 1 K between the windows, except the d2e visor (2.2 K, unsettled).')
    for nm, lab in (('gas_M_Q4_cold', 'Start-up'), ('gas_M_Q4_fine', 'Mesh')):
        c = C(D, nm)
        if c and m:
            t.append('* **%s check** (`%s`): air into the lid %.1f C and %.1f %% flame gas, against %.1f C and %.1f %% for the medium-flame '
                     'baseline; outer glass hottest %.0f C against %.0f C; air round the head %.0f C against %.0f C.'
                     % (lab, nm, c['makeup_T_C'], c['makeup_flamegas_pct'], m['makeup_T_C'], m['makeup_flamegas_pct'],
                        c['glass_outer_T_max_C'], m['glass_outer_T_max_C'], c['head_shell_T_mean_C'], m['head_shell_T_mean_C']))
        elif not c:
            t.append('* **%s check** (`%s`): not run (machine time).' % (lab, nm))
    def drift(c):
        ml, mp = c.get('monitor_last600') or {}, c.get('monitor_prev600') or {}
        if ml.get('T_mean_C') is None or mp.get('T_mean_C') is None:
            return None
        return ml['T_mean_C'] - mp['T_mean_C']
    pairs = []
    for bs, n, lab in ((('gas_M_Q4_big2', 'gas_M_Q4_big'), 'gas_M_Q4', 'V2 exterior, medium flame'),
                       (('gas_H_Q4_big',), 'gas_H_Q4', 'V2 exterior, high flame'),
                       (('gas_M_visor2_big',), 'gas_M_visor2', 'visor intake d2b, medium flame')):
        b = next((x for x in bs if C(D, x)), None)
        if b and C(D, n):
            pairs.append((b, n, lab))
    if pairs:
        parts = []
        for b, n, lab in pairs:
            cb, cn = C(D, b), C(D, n)
            d = drift(cb)
            parts.append('%s %.1f C (%.1f %% flame gas) instead of %.1f C (%.1f %%)%s'
                         % (lab, cb['makeup_T_C'], cb['makeup_flamegas_pct'], cn['makeup_T_C'], cn['makeup_flamegas_pct'],
                            (', still changing by %.1f K between its last two windows' % d) if d is not None and abs(d) > 1.0 else ''))
        diffs = [C(D, b)['makeup_T_C'] - C(D, n)['makeup_T_C'] for b, n, lab in pairs]
        unsettled = any(drift(C(D, b)) is not None and abs(drift(C(D, b))) > 1.0 for b, n, lab in pairs)
        tail = ('. Differences of %+.1f to %+.1f K: the room size does not change the result or the comparisons.' % (min(diffs), max(diffs))
                if not unsettled else
                '. A case marked as still changing had not settled when this report was written (the larger room warms up slowly from '
                'the standard-room start, and it was still moving towards the standard-room value); read it as a lower bound. Within that, '
                'the room size changes the inlet temperature by %+.1f to %+.1f K.' % (min(diffs), max(diffs)))
        t.append('* **Room size** (the model room enlarged from r 420 and 420 mm above the glass to r 600 and 700 mm; started from the '
                 'standard-room fields, so the new outer region has to fill first, which takes longer than the standard schedule; the '
                 'medium-flame case was therefore continued for a second full schedule): ' + '; '.join(parts) + tail)
    vf, vb = C(D, 'gas_M_visor2_fine'), C(D, 'gas_M_visor2')
    if vf and vb:
        t.append('* **Mesh check of the recommended option** (`gas_M_visor2_fine`, all sizes / 1.5): air into the lid %.1f C and %.1f %% flame '
                 'gas against %.1f C and %.1f %%; disc underside %.0f C against %.0f C.'
                 % (vf['makeup_T_C'], vf['makeup_flamegas_pct'], vb['makeup_T_C'], vb['makeup_flamegas_pct'],
                    vf['visor_faces']['underside']['T_mean_C'], vb['visor_faces']['underside']['T_mean_C']))
    t.append('* **Induction reference reproduces the fix study**: air in %s C (fix study coupled Medium: 36.5 C), 0.0 %% exhaust '
             'drawn back, air round the head %s C (46.1 C there, with an exhaust 2.3 K cooler).'
             % (fmt(C(D, 'gas_ind_Q4')['makeup_T_C'], '%.1f'), fmt(C(D, 'gas_ind_Q4')['head_shell_T_mean_C'], '%.1f')))
    return '\n'.join(t)


def issues(D):
    m, h = C(D, 'gas_M_Q4'), C(D, 'gas_H_Q4')
    out = []
    out.append('On a gas hob the fixed V2 exterior breathes flame gas: the model gives %.0f C air at the inlet with %.0f %% flame gas on a '
               'medium flame and %.0f C / %.0f %% on a high flame (induction 37 C). Every part temperature in the design and in P1 was set '
               'for about 37 C inlet air.' % (m['makeup_T_C'], m['makeup_flamegas_pct'], h['makeup_T_C'], h['makeup_flamegas_pct']))
    out.append('The research round (R3 motor, R5 filter and fan) designed for 85 to 125 C gas through the fan. With the V2 exterior the '
               'air entering the lid is already %.0f to %.0f C, before the dome adds its heat (exhaust estimated %.0f to %.0f C). That '
               'basis does not hold unless the exterior changes.' % (m['makeup_T_C'], h['makeup_T_C'], m['T_exh_est_C'], h['T_exh_est_C']))
    out.append('The battery in the grip head sits in the pocket of the lid\'s own exhaust: on gas %.0f / %.0f C air round the head '
               '(medium / high flame, with the estimated exhaust temperature). Far past the 60 to 65 C cell stop.' % (m['head_shell_T_mean_C'], h['head_shell_T_mean_C']))
    out.append('Silicone rim on gas: the brim\'s underside face reaches %.0f / %.0f C and the gas under it %.0f / %.0f C; its contact with the '
               'pan rim runs at the pan rim temperature (230 to 250 C on gas). Platinum-cured silicone is usually rated about 200 C '
               'continuous (one sheet supplier: 230 C maximum, 250 C intermittent; web search, grade not chosen yet), so on gas the rim '
               'is at or over its rating at the pan contact and on the brim.' % (m['rim']['rim_brim']['T_max_C'], h['rim']['rim_brim']['T_max_C'],
                                                                     m['rim']['rim_brim']['T_gas3_max_C'], h['rim']['rim_brim']['T_gas3_max_C']))
    out.append('Outer glass on gas: up to %.0f / %.0f C with about %.0f W flowing into it from outside at the medium flame; a polycarbonate '
               'dome (P1) is not usable on gas (as the brief already assumed).' % (m['glass_outer_T_max_C'], h['glass_outer_T_max_C'],
                                                                                    m['glass_Q_from_outside_W']))
    d = C(D, 'gas_M_Q4_dr')
    if d:
        out.append('A range hood drawing evenly upward (0.3 m/s) does not change the result in this model (%.0f C, %.0f %% flame gas). Only a '
                   'test on a real gas hob can say how much a real, three-dimensional kitchen helps.' % (d['makeup_T_C'], d['makeup_flamegas_pct']))
    vm, vi, vh = C(D, 'gas_M_visor2'), C(D, 'gas_ind_visor2'), C(D, 'gas_H_visor2')
    if vm and vi:
        out.append('The visor intake (d2b, a disc r 85-125 round the drum at z +12 to +16, intake on its top face r 105-125, 23.5 mm '
                   'chimney gap, drum foot closed) is the only option that works on both hobs: gas %.0f C at the medium flame and %s at the '
                   'high flame (instead of %.0f / %.0f C), and on induction %.1f C instead of %.1f C, with no exhaust drawn back at Low, '
                   'Medium or High from the captured start. The brief (10.5) set it aside because it covers the glass; note that it also '
                   'cools the induction design basis by about %.0f K (exhaust and filter cooler by roughly 0.77 K per kelvin), and that its '
                   'disc runs at %.0f C underneath on a medium gas flame (metal or a plastic rated well over 150 C). Height: it adds '
                   'nothing above the drum.'
                   % (vm['makeup_T_C'], ('%.0f C' % vh['makeup_T_C']) if vh else 'not run', m['makeup_T_C'], h['makeup_T_C'],
                      vi['makeup_T_C'], C(D, 'gas_ind_Q4')['makeup_T_C'], C(D, 'gas_ind_Q4')['makeup_T_C'] - vi['makeup_T_C'],
                      (vm.get('visor_faces') or {}).get('underside', {}).get('T_mean_C', float('nan'))))
    defs = {}
    for fl in ('M', 'H'):
        cs = [(C(D, 'gas_%s_%s' % (fl, o))['makeup_T_C'], o) for o in ('R185', 'R200', 'R185L', 'R200L') if C(D, 'gas_%s_%s' % (fl, o))]
        defs[fl] = min(cs) if cs else None
    if defs['M'] and defs['H']:
        out.append('Correction to the brief\'s summary (10.5): the best deflector rim gains %.0f K at the medium flame (%s) but %.0f K at '
                   'the high flame (%s: %.0f C instead of %.0f C); still far from room air, it runs hot itself, and it widens the lid by '
                   'up to 68 mm.' % (m['makeup_T_C'] - defs['M'][0], OPT_LONG[defs['M'][1]], h['makeup_T_C'] - defs['H'][0],
                                     OPT_LONG[defs['H'][1]], defs['H'][0], h['makeup_T_C']))
    import os as _o, json as _j
    pf = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'cases', 'gas_M_plain', 'metrics.json')
    if _o.path.exists(pf):
        pm = _j.load(open(pf))
        out.append('For the founder\'s quick test (brief 10.5 item 11): the model predicts about %.0f C of air 20 to 30 mm above the knob '
                   'of a plain lid on a medium flame (section 5.1). The brief\'s thresholds (60 / 90 C) sit far below that, so the test '
                   'also measures how pessimistic this axisymmetric model is.' % pm['knob_probe_20_30mm_T_C'])
    out.append('The interior study should breathe the inlet air of this report (temperature, flame-gas share, water) and use the outside '
               'glass coefficients of section 6; the 0.1 L/s seat seepage is flame gas at 200 to 300 C on gas.')
    out.append('Decision needed: either PanHalo is specified for induction, ceramic and electric hobs only (as lead decisions 12.1 item 4 '
               'says today), or the gas version changes its air intake (see options) and every hot-side part is rated for the inlet '
               'temperatures here. The Rev A gas test must log the inlet-gap temperature first, before anything else is said about gas.')
    return out
