"""
PanHalo V2 - COUPLED FINAL runs of the airflow fix: the markdown text of fix_final.md (called by fix_final_report.py).
Plain-language answers first, then tables, convergence and balances, limits.  Every number comes from the metrics
files; wording that depends on a result is chosen from the numbers.
"""
import json
import math
import os

import numpy as np

import fix_final_report as R

f, table = R.f, R.table


def g(m, k, nd=1, unit=''):
    return f(None if m is None else m.get(k), nd, unit)


def write_md(doc, M, E):
    L = []
    w = L.append
    extra = {}
    m4 = M.get('fix_cpl_Q4')
    m3 = M.get('fix_cpl_Q3')
    m6 = M.get('fix_cpl_Q6')
    ml = M.get('fix_cpl_Q4_leaky')
    mp = M.get('fix_cpl_Q4_pan260')
    mt = M.get('fix_cpl_Q4_10in')
    mw = R.load(R.WINNER)
    mf = json.load(open(os.path.join(R.FAILED, 'metrics.json')))
    ms = R.load('fix_cpl_Q4_glassout')
    msc = R.load('fix_cpl_Q4_sc')
    ext = {op: em for op, (en, em) in E.items()}
    extn = {op: en for op, (en, em) in E.items()}
    e4, e3, e6 = ext.get('fix_cpl_Q4'), ext.get('fix_cpl_Q3'), ext.get('fix_cpl_Q6')
    el, ep, et = ext.get('fix_cpl_Q4_leaky'), ext.get('fix_cpl_Q4_pan260'), ext.get('fix_cpl_Q4_10in')
    cpl = doc['coupling']
    zf = -73.0 - 0.75 - 50.0

    # ---------------------------------------------------------------- what is not met
    notmet = []
    if m4:
        q = m4['Q_effective_dome_Ls']
        ruled = q >= 1.8 and m4['dewpoint_dome_mean_C'] <= 60.0 and m4['condensation_margin_glass_K'] >= 5.0
        notmet.append('**Dome flushing at Medium: %s L/s against the 2 L/s of 10.5 as written: not met.** Decision 12.2 item 5 counts 1.8 L/s or more as met when '
                      'the dome dew point is 60 C or lower and the glass keeps a 5 K condensation margin: %s (dew point %s C, glass margin %s K). '
                      'The finer mesh of the interior study gave about 5 %% less flushing on the same pattern (step50: 1.82 to 1.73 L/s), so on a finer mesh '
                      'this case would be at about %s L/s (estimate)%s.'
                      % (f(q, 2), 'met as ruled' if ruled else '**not met even as ruled**', f(m4['dewpoint_dome_mean_C'], 1),
                         f(m4['condensation_margin_glass_K'], 1), f(q * 1.73 / 1.82, 2),
                         ', below the 1.8 L/s of 12.2 as well; the dew point and the glass margin, which the flushing is for, keep a wide margin'
                         if q * 1.73 / 1.82 < 1.8 else ''))
    if m3 and m3['dewpoint_dome_mean_C'] > 60.0:
        notmet.append('Low 3 L/s: dome dew point %s C, above the 60 C of 12.2 item 5 (which is set at Medium; 10.5 sets 65 C). Low has 25 %% less air for '
                      'the same 0.3 g/s of steam.' % f(m3['dewpoint_dome_mean_C'], 1))
    if m3 and -m3['p_least_negative_glass_or_rim_Pa'] < 5.0:
        notmet.append('Low 3 L/s: suction at the least negative point on glass or rim %s Pa, below the 5 Pa of 10.5.' % f(-m3['p_least_negative_glass_or_rim_Pa'], 1))
    for nm, m in (('Low', m3), ('High', m6), ('260 C pan', mp), ('10 in pan', mt), ('leaky seat', ml)):
        if m and (m['s_glass_areaavg'] > 0.1 or m['walljet_attached_to_r_mm'] < 115.0):
            notmet.append('%s: the air-wash does not keep the glass clean (fume at the glass %s, jet attached to r %s mm; 12.2 item 5 asks for 0.1 or less and r 115 '
                          'or beyond at Medium).' % (nm, f(m['s_glass_areaavg'], 3), f(m['walljet_attached_to_r_mm'], 0)))
    if m4 and (m4['s_glass_areaavg'] > 0.1 or m4['walljet_attached_to_r_mm'] < 115.0):
        notmet.append('**Medium: the air-wash does not keep the glass clean** (fume at the glass %s, jet attached to r %s mm).'
                      % (f(m4['s_glass_areaavg'], 3), f(m4['walljet_attached_to_r_mm'], 0)))
    for op, c in cpl.items():
        cv = c['convergence']
        if cv is None:
            notmet.append('Coupling of %s not completed (a run is missing).' % R.LABEL.get(op, op))
        elif not cv['converged_2K']:
            notmet.append('Coupling of %s: inside and outside differ by more than 2 K (%s).' % (
                R.LABEL.get(op, op), ', '.join('%s %s K' % (k, f(v, 2)) for k, v in cv.items() if k.startswith('dT_'))))
    for nm, m in (('Medium', m4), ('Low', m3), ('High', m6), ('260 C pan', mp), ('10 in pan', mt), ('leaky seat', ml)):
        if m and m['T_exhaust_massavg_C'] > 85.0:
            notmet.append('%s: exhaust %s C, above the 85 C step-up threshold of 9.4 (the firmware would step the fan up one speed).' % (nm, f(m['T_exhaust_massavg_C'], 1)))
    for nm, m in (('Medium', m4), ('Low', m3), ('High', m6), ('260 C pan', mp), ('10 in pan', mt), ('leaky seat', ml)):
        if m and m['T_cart_inlet_max_C'] > 110.0:
            notmet.append('%s: the gas entering the pleat pack reaches %s C locally (mean %s C), close to the 120 C continuous rating of the cartridge cap and '
                          'potting (9.4); exhaust %s C.' % (nm, f(m['T_cart_inlet_max_C'], 0), f(m['T_cart_inlet_massavg_C'], 0), f(m['T_exhaust_massavg_C'], 1)))
    for nm, e_ in (('Medium', e4), ('Low', e3), ('High', e6), ('260 C pan', ep), ('10 in pan', et), ('leaky seat', el)):
        if e_:
            sh = (e_.get('exposure') or {}).get('shell_5mm_around_head') or {}
            uh = (e_.get('exposure') or {}).get('under_head_neck') or {}
            if max(sh.get('T_mean_C', 0), uh.get('T_mean_C', 0)) > 54.5:
                notmet.append('%s: air round the grip head %s C on average and %s C in the still recess under it (exterior model, still air, adiabatic head; '
                              'before the cell\'s own heat): at or above the 55 C live-cell test abort of 9.5; the cell-temperature step-up of 12.1 item 5 '
                              '(one speed up above 52 C) is what limits it.' % (nm, f(sh.get('T_mean_C'), 1), f(uh.get('T_mean_C'), 1)))
    notmet = [x[0].upper() + x[1:] for x in notmet]
    extra['not_met'] = notmet

    # ---------------------------------------------------------------- header
    w('# PanHalo V2 airflow fix: coupled final CFD results')
    w('')
    w('Generated by `analysis/cfd/fix/fix_final_report.py` (text: `fix_final_text.py`) from `fix/cases/fix_cpl_*/metrics.json` (%s). Frame: r, z in mm, '
      'z = 0 at the glass top at the hole edge (r 46). Steady RANS (k-omega SST), buoyant air, axisymmetric; surface radiation inside the lid. Fields are '
      'averages over the last 600 iterations. Fume and water are passive scalars from the pan floor; fume 1 = the fully mixed exhaust concentration. Room 25 C, '
      '50 %% RH, still air. **Every number is a model estimate, not a measurement.** Simulated for induction, ceramic and electric hobs only: a gas flame was not '
      'modelled (lead decisions 12.1 item 4).' % doc['date'])
    w('')
    w('**What was run.** Inside: the winner of the interior fix study, `fix_int_step50w` (lead decisions 12.2): perforated cone from (r 50, z -36) to (r 41, z -43) '
      'under a solid flange (r 50 to 74) and behind the solid drum (r 74), dish r < 41, 2.0 mm air-wash nozzle at r 76, flat mini-pleat pack, carbon honeycomb, '
      'seat plane z -73 (`winner_geometry.json`, "as_modelled"). Outside: the recommended exterior of 12.1, the drum with the open shadow-gap inlet at its foot and '
      'the 4 mm seam aimed 30 degrees up (`exterior_geometry.json`). The two models were coupled through the make-up air (next paragraph and "Coupling"). '
      'Six operating points: Medium, Low and High on the 12 in pan, Medium with a leaky seat, Medium with a 260 C pan, Medium on the 10 in pan. The as-built '
      'differences listed in 12.2 (1 mm drain slope under the flange, 12.67 cm2 of real holes in the cone, 12 nozzle ribs) were not re-run.')
    w('')
    w('**Coupling.** Inside and outside are separate models joined at the fresh-air inlet. The exterior model gives the make-up air temperature at the hub '
      'annulus and the share of the make-up air that is the lid\'s own exhaust (its water vapour would come back with it); the interior model gives the exhaust '
      'temperature, the outer glass temperature and the rim temperature back to the exterior. Each operating point was iterated until both sides agreed within '
      '2 K (exhaust and make-up temperatures); every exterior run started from the captured pattern of the exterior study, the hardest start.')
    w('')
    if notmet:
        w('> **Read first: what is not met, and where a limit is close.**')
        for x in notmet:
            w('> * ' + x)
        w('')

    # ---------------------------------------------------------------- founder answers
    ans = {}
    w('## Answers to the founder\'s questions (Medium 4 L/s, 230 C pan, seated rim, 25 C kitchen, still air)')
    w('')
    if m4:
        t = []
        t.append('From the room, all the way round the lid. The fan draws %s L/s in through the shadow gap under the drum (the fresh-air inlet), and %s L/s seeps '
                 'in where the silicone rim sits on the pan.' % (f(m4['Q_makeup_Ls'], 2), f(m4['Q_seep_Ls'], 2)))
        if e4:
            t.append('The air that reaches the gap has first climbed the outside of the glass from the pan rim, and the hot pan wall has warmed it on the way: it '
                     'enters at %s C on average (%s C at the warmest point) in a 25 C kitchen. None of it is the lid\'s own exhaust (%s %%).'
                     % (f(e4['T_makeup_C'], 1), f(e4['T_makeup_max_C'], 1), f(e4['makeup_exhaust_fraction_pct'], 1)))
        t.append('Inside, it runs down the hub and leaves the 2 mm nozzle at the edge of the cartridge cap (r 76) as a thin sheet along the glass at %s m/s (up to %s m/s). '
                 'The sheet stays on the glass all the way to the rim (to r %s mm), turns down the silicone fin, sweeps inward across the pan and turns about %s mm above '
                 'the pan floor, then rises into the perforated cone under the basket.'
                 % (f(m4['u_slot_exit_bulk_ms'], 1), f(m4['u_slot_exit_peak_ms'], 1), f(m4['walljet_attached_to_r_mm'], 0), f(m4['makeup_zmin_lowest_mm'] - zf, 0)))
        t.append('Only %s %% of the fresh air takes a short cut into the basket (failed final geometry: %s %%); %s %% of it passes r 120 or goes below the dish first.'
                 % (f(m4['short_circuit_pct'], 1), f(mf['short_circuit_pct'], 0), f(m4['makeup_frac_r120_or_below_dish_pct'], 1)))
        t.append('The dome holds %s litres; the through-flow would replace it every %s s. Judged by the fume it carries, the dome is flushed by %s L/s, an effective '
                 'air change every %s s (failed final geometry: %s L/s, every %s s). The difference from the full 4 L/s is the hot layer inside the pan, below the '
                 'fresh-air loop (about half of the volume), which is renewed only by the plume rising along the hot pan wall and by mixing.'
                 % (f(m4['V_dome_L'], 1), f(m4['air_change_time_nominal_s'], 1), f(m4['Q_effective_dome_Ls'], 2), f(m4['air_change_time_effective_s'], 1),
                    f(mf['Q_effective_dome_Ls'], 2), f(mf['air_change_time_effective_s'], 0)))
        o = []
        for nm, m in (('Low', m3), ('High', m6), ('on the 10 in pan', mt), ('with a 260 C pan', mp)):
            if m:
                o.append('%s %s %% short-circuit, jet on the glass to r %s mm, flushing %s L/s' % (nm, f(m['short_circuit_pct'], 1), f(m['walljet_attached_to_r_mm'], 0),
                                                                                                   f(m['Q_effective_dome_Ls'], 2)))
        if o:
            t.append('The same pattern holds at every operating point run: ' + '; '.join(o) + '.')
        if mt:
            t.append('On the 10 in pan, the smallest seat, the sheet still runs to the rim and sweeps the pan (fume at the glass %s of the exhaust level, lowest '
                     'fresh-air path %s mm above the pan floor).' % (f(mt['s_glass_areaavg'], 3), f(mt['makeup_zmin_lowest_mm'] - zf, 0)))
        if ml:
            t.append('With a leaky seat (0.75 mm gap all round) the rim takes %s L/s (%s %% of the flow), %s%s; the hot air from the pan wall then goes '
                     'straight in at the rim instead of climbing the glass, so the air reaching the drum inlet is cooler (%s C).'
                     % (f(ml['Q_seep_Ls'], 2), f(ml['split_seep_pct'], 0),
                        'inward everywhere' if ml.get('u_seep_min_ms', -1) > 0 and ml['backflow_total_Ls'] < 1e-4 else '**with outflow at part of the gap**',
                        (', drawn from the hot layer round the pan rim at %s C' % f(ml['params'].get('T_seat_in'), 0)) if ml['params'].get('T_seat_in') else '',
                        f(ml['params'].get('T_makeup'), 1)))
        ans['where_air_comes_from'] = ' '.join(t)
        w('**Where does the air under the lid come from?** ' + ans['where_air_comes_from'])
        w('')
        t = []
        t.append('Yes, at every operating point run. At Medium the dome air is at %s Pa on average (relative to the room at the same height) and the least negative '
                 'point on the glass or rim is at %s Pa. Every opening flows inward (backflow %s L/s) and the cartridge captures %s %% of the fume.'
                 % (f(m4['p_dome_volavg_Pa'], 1), f(m4['p_least_negative_glass_or_rim_Pa'], 1), f(m4['backflow_total_Ls'], 3), f(m4['capture_pct'], 1)))
        o = []
        for nm, m in (('Low', m3), ('High', m6), ('leaky seat', ml), ('260 C pan', mp), ('10 in pan', mt)):
            if m:
                o.append('%s %s / %s Pa' % (nm, f(m['p_dome_volavg_Pa'], 1), f(m['p_least_negative_glass_or_rim_Pa'], 1)))
        t.append('Other cases (dome mean / least negative point on glass or rim): ' + '; '.join(o) + '.')
        if m3:
            t.append('At Low the weakest point still has %s Pa of suction (10.5 asks for 5 Pa or more).' % f(-m3['p_least_negative_glass_or_rim_Pa'], 1))
        t.append('The suction comes from the losses of the fresh-air path and the nozzle, so it does not depend on the hob; it is about twice that of the failed '
                 'final geometry (%s Pa), the price of the faster air-wash sheet (10.2 item 4).' % f(mf['p_dome_volavg_Pa'], 1))
        if ml:
            if ml.get('u_seep_min_ms', -1) > 0 and ml['backflow_total_Ls'] < 1e-4:
                t.append('The leaky seat lowers the suction to %s Pa on average but every point of the gap still flows inward (lowest inward speed %s m/s).'
                         % (f(-ml['p_dome_volavg_Pa'], 1), f(ml.get('u_seep_min_ms'), 2)))
            else:
                t.append('**With the leaky seat part of the gap flows outward** (backflow %s L/s, lowest inward speed %s m/s).'
                         % (f(ml['backflow_total_Ls'], 4), f(ml.get('u_seep_min_ms'), 2)))
        ans['does_dome_stay_under_suction'] = ' '.join(t)
        w('**Does the dome stay under suction?** ' + ans['does_dome_stay_under_suction'])
        w('')
        t = []
        steam_ok = m4['dewpoint_dome_mean_C'] <= 65.0 and m4['dome_volume_above_saturation_pct'] < 0.01
        t.append('%s. With 0.3 g/s of water boiling off the food, the dome air has a dew point of %s C on average (failed final geometry: about %s C, a dome full '
                 'of steam; 10.5 asks for 65 C or lower, 12.2 for 60 C at the flushing achieved). Its relative humidity is %s %% on average and %s %% at the most humid '
                 'spot%s.' % ('No' if steam_ok else 'Partly', f(m4['dewpoint_dome_mean_C'], 1), f(mf['dewpoint_dome_mean_C'], 0), f(m4['RH_dome_massavg_pct'], 0),
                              f(m4['RH_dome_max_pct'], 0),
                              '; no part of the dome is above saturation' if m4['dome_volume_above_saturation_pct'] < 0.01 else
                              '; %s %% of the dome volume is above saturation' % f(m4['dome_volume_above_saturation_pct'], 2)))
        t.append('Nothing condenses on the glass: the coolest point of the glass is %s K above the dew point of the air touching it (12.2 asks for 5 K), and the '
                 'lowest margin on any dome wall is %s K.' % (f(m4['condensation_margin_glass_K'], 1), f(m4['condensation_margin_min_dome_walls_K'], 1))
                 if m4['condensation_margin_glass_K'] > 0 else
                 'Water condenses on the glass: its coolest point is %s K below the dew point of the air touching it.' % f(-m4['condensation_margin_glass_K'], 1))
        t.append('All the water leaves as vapour: the exhaust can carry it (exhaust dew point %s C at %s C), so none has to condense in the lid or the pleat pack '
                 '(failed final geometry: about 0.2 g/s had to). The gas entering the pleat pack is at %s %% RH.'
                 % (f(m4['dewpoint_exhaust_C'], 1), f(m4['T_exhaust_massavg_C'], 1), f(m4['RH_cart_inlet_pct'], 0)))
        if e4:
            t.append('The warm make-up air is room air (no exhaust in it), so it brings heat but no extra water.')
        o = []
        for nm, m in (('Low', m3), ('High', m6), ('leaky seat', ml), ('260 C pan', mp), ('10 in pan', mt)):
            if m:
                o.append('%s %s C (glass margin %s K)' % (nm, f(m['dewpoint_dome_mean_C'], 1), f(m['condensation_margin_glass_K'], 1)))
        t.append('Dome dew point in the other cases: ' + '; '.join(o) + '. Food under the lid should sear rather than steam, provided the Rev A smoke and fog test '
                 'confirms the sweep (10.7).')
        ans['does_steam_build_up'] = ' '.join(t)
        w('**Does steam build up?** ' + ans['does_steam_build_up'])
        w('')
        t = []
        t.append('Inside the lid at Medium, breathing the %s C make-up air: the air leaving through the carbon to the fan is at %s C (with 25 C make-up air it '
                 'was %s C), the gas entering the pleat pack %s C on average and %s C at its hottest point. The glass runs at %s C on average and %s C at its hottest '
                 '(inside; the outside surface up to %s C), the silicone rim up to %s C, the basket dish %s C, the dome air %s C on average. The hub and the nut, washed by the '
                 'incoming air, sit at about the make-up temperature (%s C).'
                 % (f(m4['params']['T_makeup'], 1), f(m4['T_exhaust_massavg_C'], 1), f(mw['T_exhaust_massavg_C'], 1), f(m4['T_cart_inlet_massavg_C'], 1),
                    f(m4['T_cart_inlet_max_C'], 1), f(m4['T_glass_areaavg_C'], 1), f(m4['T_glass_max_C'], 1), f(m4['T_glass_outer_max_C'], 1),
                    f(m4['T_rim_silicone_max_C'], 1), f(m4['T_dish_areaavg_C'], 1), f(m4['T_dome_volavg_C'], 1), f(m4['T_hub_areaavg_C'], 1)))
        o = []
        for nm, m in (('Low', m3), ('High', m6), ('260 C pan', mp), ('leaky seat', ml), ('10 in pan', mt)):
            if m:
                o.append('%s: exhaust %s C, glass %s / %s C' % (nm, f(m['T_exhaust_massavg_C'], 1), f(m['T_glass_areaavg_C'], 0), f(m['T_glass_max_C'], 0)))
        t.append('; '.join(o) + '.')
        hot = max((m['T_exhaust_massavg_C'] for m in (m4, m3, m6, mp, ml, mt) if m))
        t.append('The hottest exhaust of all cases is %s C: %s the 85 C at which the firmware steps the fan up (9.4).' % (f(hot, 1), 'below' if hot < 85.0 else 'above'))
        allm = [(nm, m) for nm, m in (('Medium', m4), ('Low', m3), ('High', m6), ('260 C pan', mp), ('leaky seat', ml), ('10 in pan', mt)) if m]
        nmx, mx_ = max(allm, key=lambda x: x[1]['T_cart_inlet_max_C'])
        t.append('The hottest gas reaching the cartridge (local maximum under the pleat pack) is %s C (%s), against the 120 C continuous rating of the cap, potting '
                 'and other hot-side parts (9.4)%s.' % (f(mx_['T_cart_inlet_max_C'], 0), nmx,
                                                        ': close to it' if mx_['T_cart_inlet_max_C'] > 110 else ''))
        if mp:
            t.append('With the 260 C pan the silicone rim reaches %s C where it meets the pan rim, and the outside of the glass up to %s C.'
                     % (f(mp['T_rim_silicone_max_C'], 0), f(mp['T_glass_outer_max_C'], 0)))
        if ms:
            t.append('One effect is not in these numbers: the air outside the glass is not 25 C but the warm layer rising from the pan wall. A sensitivity run with '
                     'that air on the outside of the glass (`fix_cpl_Q4_glassout`, estimate) gives glass %s / %s C (outside surface up to %s C) and an exhaust of %s C.'
                     % (f(ms['T_glass_areaavg_C'], 1), f(ms['T_glass_max_C'], 1), f(ms['T_glass_outer_max_C'], 1), f(ms['T_exhaust_massavg_C'], 1)))
        if e4:
            sh = (e4.get('exposure') or {}).get('shell_5mm_around_head') or {}
            fa = (e4.get('exposure') or {}).get('forearm_side_z40_80_r40_150') or {}
            o = 'Outside, a hand on the grip head meets air at about %s C (exterior model, still air, head not heated by the exhaust inside the drum); the exhaust ' \
                'jet a few centimetres out from the seam is up to %s C.' % (f(sh.get('T_mean_C'), 0), f(fa.get('T_max_C'), 0))
            oo = []
            for nm, e_ in (('Low', e3), ('High', e6), ('260 C pan', ep), ('10 in pan', et), ('leaky seat', el)):
                if e_:
                    oo.append('%s %s C' % (nm, f(((e_.get('exposure') or {}).get('shell_5mm_around_head') or {}).get('T_mean_C'), 0)))
            if oo:
                o += ' Air round the head in the other cases: ' + ', '.join(oo) + ' (the hotter the exhaust, the warmer the pocket round the head).'
            t.append(o)
        ans['how_hot'] = ' '.join(t)
        w('**How hot does it get?** ' + ans['how_hot'])
        w('')
        t = []
        es = [(nm, e_) for nm, e_ in (('Medium', e4), ('Low', e3), ('High', e6), ('260 C pan', ep), ('10 in pan', et), ('leaky seat', el)) if e_]
        mx = max(e_['recirc_pct_of_exhaust'] for _, e_ in es) if es else None
        t.append('%s. With the coupled exhaust temperatures, %s of the exhaust is drawn back into the fresh-air inlet (%s), every run started from the captured '
                 'pattern in which the jet curls down into the inlet, the hardest start.'
                 % ('No' if mx is not None and mx < 1.0 else 'Partly', ('%s %%' % f(mx, 1)) if mx is not None and mx >= 0.05 else 'none',
                    ', '.join('%s %s %%' % (nm, f(e_['recirc_pct_of_exhaust'], 1)) for nm, e_ in es)))
        t.append('The 30-degree seam throws the clean warm air up and away; with the failed final geometry %s %% came back.' % f(90.6, 0))
        if e4:
            t.append('So no heat or water vapour returns with the exhaust. The make-up air is still %s C at Medium (%s), but that heat comes from the hot pan wall: the '
                     'air it warms wraps round the rim and climbs the glass to the inlet.'
                     % (f(e4['T_makeup_C'], 1), ', '.join('%s %s C' % (nm, f(e_['T_makeup_C'], 1)) for nm, e_ in es if nm != 'Medium')))
        ans['does_exhaust_come_back'] = ' '.join(t)
        w('**Does the exhaust come back in?** ' + ans['does_exhaust_come_back'])
        w('')
    extra['founder_answers'] = ans

    # ---------------------------------------------------------------- coupling table
    w('## Coupling of inside and outside')
    w('')
    w('Each operating point, in the order run. Exterior steps take the exhaust temperature, the outer glass profile ("int:" = from that interior case), the rim '
      'temperature and the flows as inputs and return the make-up temperature at the hub annulus, the exhaust share of the make-up air and, for the leaky seat, '
      'the temperature of the air drawn in at the seat. Interior steps take the make-up (and seat) temperature and return the exhaust temperature. For Medium, Low '
      'and High the first exterior step is the exterior study\'s run (assumed exhaust 70 / 75 / 63 C and an estimated swept-dome glass); for the 260 C pan, the '
      '10 in pan and the leaky seat it is a first pass with the Medium interior\'s glass and exhaust (and estimated flows for the leaky seat).')
    w('')
    rows = []
    for op, c in cpl.items():
        for r in c['steps']:
            if r['model'] == 'exterior':
                inp = 'exhaust %s C, glass %s, rim %s C, %s / %s L/s%s' % (f(r['T_exhaust_in_C'], 1), r['glass_in'], f(r['T_rim_in_C'], 1), f(r['Q_out_Ls'], 2),
                                                                         f(r['Q_makeup_Ls'], 2), (', seat %s L/s' % f(r['seat']['Q_Ls'], 2)) if r.get('seat') else '')
                out = ('make-up %s C (max %s C), exhaust share %s %%%s' % (f(r['T_makeup_out_C'], 2), f(r['T_makeup_out_max_C'], 1),
                                                                         f(r['exhaust_share_of_makeup_pct'], 2),
                                                                         (', seat air %s C' % f(r['T_seat_out_C'], 1)) if r.get('T_seat_out_C') is not None else '')
                       if r['done'] else 'not run')
            else:
                inp = 'make-up %s C%s' % (f(r['T_makeup_in_C'], 2), (', seat air %s C' % f(r['T_seat_in_C'], 1)) if r.get('T_seat_in_C') is not None else '')
                out = ('exhaust %s C, glass mean %s C, rim %s C, hub / rim inflow %s / %s L/s' % (f(r['T_exhaust_out_C'], 2), f(r['T_glass_mean_out_C'], 1),
                                                                                               f(r['T_rim_out_C'], 1), f(r['Q_makeup_out_Ls'], 2), f(r['Q_seep_out_Ls'], 2))
                       if r['done'] else 'not run')
            rows.append([R.LABEL.get(op, op), r['model'], '`%s`' % r['step'], inp, out])
        cv = c['convergence']
        if cv:
            rows.append([R.LABEL.get(op, op), '**check**', '', 'last interior against the exterior run with its outputs',
                         '%s; %s' % (', '.join('%s %s K' % (k.replace('dT_', 'difference ').replace('_K', ''), f(v, 2)) for k, v in cv.items() if k.startswith('dT_')),
                                     '**agree within 2 K**' if cv['converged_2K'] else '**NOT within 2 K**')])
    w(table(['Operating point', 'Model', 'Case', 'Inputs', 'Result'], rows))
    w('')
    big = [(op, c['convergence']) for op, c in cpl.items() if c['convergence'] and abs(c['convergence']['dT_makeup_K']) > 1.0]
    if big and m4 and mw:
        ratio = (m4['T_exhaust_massavg_C'] - mw['T_exhaust_massavg_C']) / (m4['params']['T_makeup'] - 25.0)
        w('Where the last exterior check moved the make-up temperature by more than 1 K (%s), the interior results would shift by about %s times that on the '
          'exhaust (the ratio found at Medium between 25 C and %s C make-up air), i.e. %s; within the 2 K tolerance, no further iteration was run.'
          % (', '.join('%s %s K' % (R.LABEL.get(op, op), f(cv['dT_makeup_K'], 2)) for op, cv in big), f(ratio, 2), f(m4['params']['T_makeup'], 1),
             ', '.join('%s %s K on the exhaust (estimate)' % (R.LABEL.get(op, op), f(ratio * cv['dT_makeup_K'], 1)) for op, cv in big)))
        w('')
    ex_move = [(op, c['convergence']['exhaust_moved_from_first_exterior_input_K']) for op, c in cpl.items()
               if c['convergence'] and c['convergence'].get('exhaust_moved_from_first_exterior_input_K') is not None]
    if ex_move:
        w('Exhaust temperature found by the interior against the value the first exterior step assumed: ' +
          ', '.join('%s %s K' % (R.LABEL.get(op, op), f(v, 1)) for op, v in ex_move) +
          '. The task rule re-runs the exterior when this is more than 5 K; every operating point was re-run with the interior\'s outputs anyway, which is what the '
          'check rows compare. In the escaped pattern the make-up temperature hardly depends on the exhaust temperature (exterior study: 36.7 C with a 30, 45 or 70 C '
          'exhaust), because none of the exhaust returns; it is set by the pan wall, the glass and the rim.')
        w('')

    # ---------------------------------------------------------------- criteria
    if m4:
        w('## Criteria of 10.5 (as restated in 12.2), coupled Medium case')
        w('')
        rows = [
            ['Short-circuit of the make-up air', '20 % or less', f(m4['short_circuit_pct'], 1, ' %'), 'yes' if m4['short_circuit_pct'] <= 20 else 'no'],
            ['Make-up air passing r 120 or going below the dish first', 'half or more', f(m4['makeup_frac_r120_or_below_dish_pct'], 1, ' %'),
             'yes' if m4['makeup_frac_r120_or_below_dish_pct'] >= 50 else 'no'],
            ['Effective dome flushing', '2 L/s or more (12.2 item 5: 1.8 L/s or more with a dew point of 60 C or lower and a glass margin of 5 K or more)',
             f(m4['Q_effective_dome_Ls'], 2, ' L/s'),
             ('not met as written; met as ruled' if m4['Q_effective_dome_Ls'] >= 1.8 and m4['dewpoint_dome_mean_C'] <= 60 and m4['condensation_margin_glass_K'] >= 5
              else ('yes' if m4['Q_effective_dome_Ls'] >= 2.0 else 'no'))],
            ['Dome dew point (dome mean)', '65 C or lower (12.2: 60 C with flushing below 2 L/s)', f(m4['dewpoint_dome_mean_C'], 1, ' C'),
             'yes' if m4['dewpoint_dome_mean_C'] <= 60 else ('65 C yes, 60 C no' if m4['dewpoint_dome_mean_C'] <= 65 else 'no')],
            ['Condensation margin on the glass (lowest point, local dew point)', '5 K or more', f(m4['condensation_margin_glass_K'], 1, ' K'),
             'yes' if m4['condensation_margin_glass_K'] >= 5 else 'no'],
            ['Containment', '100 %', 'capture %s %%, backflow %s L/s, highest pressure on glass or rim %s Pa' % (f(m4['capture_pct'], 1), f(m4['backflow_total_Ls'], 3),
                                                                                                         f(m4['p_least_negative_glass_or_rim_Pa'], 1)),
             'yes' if m4['backflow_total_Ls'] < 1e-4 and m4['p_least_negative_glass_or_rim_Pa'] < 0 else 'no'],
            ['Dome suction at Low (least negative point on glass or rim)', '5 Pa or more', (f(-m3['p_least_negative_glass_or_rim_Pa'], 1, ' Pa of suction') if m3 else 'not run'),
             ('yes' if m3 and -m3['p_least_negative_glass_or_rim_Pa'] >= 5 else ('no' if m3 else 'not run'))],
            ['Fume level at the glass (12.2)', '0.1 or less of the exhaust level', f(m4['s_glass_areaavg'], 3), 'yes' if m4['s_glass_areaavg'] <= 0.1 else 'no'],
            ['Air-wash jet attached along the glass (12.2)', 'to r 115 or beyond', f(m4['walljet_attached_to_r_mm'], 0, ' mm'),
             'yes' if m4['walljet_attached_to_r_mm'] >= 115 else 'no'],
            ['No hysteresis', 'same answer from a still hot dome and from the short-circuit solution',
             ('coupled winner started from the short-circuited field of the failed geometry: flushing %s against %s L/s, fume at the glass %s against %s, '
              'jet to r %s against %s mm; interior study: step50 identical from rest, a still hot dome and the short-circuit field; every exterior run here '
              'started from the captured pattern and let go' % (f(msc['Q_effective_dome_Ls'], 2), f(m4['Q_effective_dome_Ls'], 2), f(msc['s_glass_areaavg'], 3),
                                                               f(m4['s_glass_areaavg'], 3), f(msc['walljet_attached_to_r_mm'], 0), f(m4['walljet_attached_to_r_mm'], 0)))
             if msc else 'interior study (step50: identical states from rest, a still hot dome and the short-circuit field); every exterior run here started '
                         'from the captured pattern and let go',
             ('yes' if msc and abs(msc['Q_effective_dome_Ls'] - m4['Q_effective_dome_Ls']) < 0.05 and abs(msc['s_glass_areaavg'] - m4['s_glass_areaavg']) < 0.01
              else ('no' if msc else 'yes (interior study; exterior here)'))],
            ['Exhaust and make-up temperatures with the recirculated share included', 'reported', 'make-up %s C with %s %% exhaust in it; exhaust %s C'
             % (g(e4, 'T_makeup_C', 1), g(e4, 'makeup_exhaust_fraction_pct', 2), f(m4['T_exhaust_massavg_C'], 1)), 'yes'],
        ]
        w(table(['Criterion', 'Target', 'Coupled Medium', 'Met'], rows))
        w('')
        extra['criteria_medium'] = [dict(criterion=r[0], target=r[1], result=r[2], met=r[3]) for r in rows]

    # ---------------------------------------------------------------- results tables
    have = [(c, M[c]) for c, _, _ in R.INT if M.get(c)]
    if ms:
        have.append(('fix_cpl_Q4_glassout', ms))
    lab = dict(R.LABEL, fix_cpl_Q4_glassout='Medium, warm air outside the glass (sensitivity)', fix_cpl_Q4_sc='Medium, started from the short-circuit field')
    w('## Case results')
    w('')
    w(table(['Case', 'Make-up air (C)', 'Dome p mean / least neg. glass or rim (Pa)', 'Hub / rim inflow (L/s)', 'Nozzle exit bulk / peak (m/s)', 'Jet on the glass to r (mm)',
             'Short-circuit (%)', 'Passes r 120 or below the dish (%)', 'Lowest fresh-air path above the pan floor (mm)', 'Dome flushing (L/s)',
             'Effective air change (s)', 'Room to core (Pa)'],
            [[lab[c] + ' `%s`' % (R.actual_case(c) if c in R.CHAIN else c), f(m['params'].get('T_makeup'), 1) + ((' (seat air %s)' % f(m['params']['T_seat_in'], 1)) if m['params'].get('T_seat_in') else ''),
              '%s / %s' % (f(m['p_dome_volavg_Pa'], 1), f(m['p_least_negative_glass_or_rim_Pa'], 1)), '%s / %s' % (f(m['Q_makeup_Ls'], 2), f(m['Q_seep_Ls'], 3)),
              '%s / %s' % (f(m['u_slot_exit_bulk_ms'], 2), f(m['u_slot_exit_peak_ms'], 2)), f(m['walljet_attached_to_r_mm'], 0), f(m['short_circuit_pct'], 1),
              f(m['makeup_frac_r120_or_below_dish_pct'], 1), f(m['makeup_zmin_lowest_mm'] - (json.load(open(os.path.join(R.CASES, R.actual_case(c) if c in R.CHAIN else c, 'params.json')))['seat_z'] - 0.75 - 50.0), 0),
              f(m['Q_effective_dome_Ls'], 2), f(m['air_change_time_effective_s'], 2), f(m['dp_room_to_core_Pa'], 1)] for c, m in have]))
    w('')
    w(table(['Case', 'Exhaust (C)', 'Cartridge inlet mean / max (C)', 'Glass in mean / max (C)', 'Glass out max (C)', 'Dome air mean (C)', 'Rim silicone max (C)',
             'Dish mean / max (C)', 'Flange max (C)', 'Drum mean (C)', 'Hub / nut mean (C)', 'Heat into the air in the lid (W)'],
            [[lab[c], f(m['T_exhaust_massavg_C'], 1), '%s / %s' % (f(m['T_cart_inlet_massavg_C'], 1), f(m['T_cart_inlet_max_C'], 1)),
              '%s / %s' % (f(m['T_glass_areaavg_C'], 1), f(m['T_glass_max_C'], 1)), f(m['T_glass_outer_max_C'], 1), f(m['T_dome_volavg_C'], 1),
              f(m['T_rim_silicone_max_C'], 1), '%s / %s' % (f(m['T_dish_areaavg_C'], 1), f(m['T_dish_max_C'], 1)), f(m['T_flange_max_C'], 1),
              f(m['T_drum_areaavg_C'], 1), '%s / %s' % (f(m['T_hub_areaavg_C'], 1), f(m['T_nut_areaavg_C'], 1)), f(m.get('Q_air_heat_in_lid_W'), 1)] for c, m in have]))
    w('')
    w(table(['Case', 'Capture (%)', 'Fume at the glass mean / max', 'Dome mean fume', 'Dome dew point (C)', 'Dome RH mean / max (%)', 'Dome volume above saturation (%)',
             'Condensation margin glass / rim / dish / flange (K)', 'Cartridge inlet RH (%) / dew point (C)', 'Exhaust dew point (C)', 'Water that must condense (g/s)',
             'Cone + mesh / pack / honeycomb dp (Pa)'],
            [[lab[c], f(m['capture_pct'], 2), '%s / %s' % (f(m['s_glass_areaavg'], 3), f(m['s_glass_max'], 3)), f(m['s_dome_volavg'], 3),
              f(m['dewpoint_dome_mean_C'], 1), '%s / %s' % (f(m['RH_dome_massavg_pct'], 0), f(m['RH_dome_max_pct'], 0)), f(m['dome_volume_above_saturation_pct'], 2),
              ' / '.join(f(R.margin(m, wl), 1) for wl in ('glass', 'rim_seal', 'tray_bottom', 'flange_bottom')),
              '%s / %s' % (f(m['RH_cart_inlet_pct'], 0), f(m['dewpoint_cart_inlet_C'], 1)), f(m['dewpoint_exhaust_C'], 1), f(m['water_must_condense_gs'], 3),
              '%s / %s / %s' % (f(m['dp_band_Pa'], 1), f(m['dp_pack_Pa'], 1), f(m['dp_honeycomb_Pa'], 1))] for c, m in have]))
    w('')
    w('Gauge pressures are relative to the room at the same height. "Lowest fresh-air path" is the lowest point reached by any of the 200 equal-mass mean-flow '
      'paths from the hub annulus before they enter the basket. Glass outside temperatures use the reviewed boundary condition (U 11.6 W/m2K to a 25 C room) '
      'except in the sensitivity case. Hub, nut, cap, drum and cartridge walls are adiabatic in the model, so they sit at the temperature of the air washing them.')
    w('')

    # ---------------------------------------------------------------- before / after
    if m4:
        w('## Before and after (Medium)')
        w('')
        rows = [
            ['Short-circuit of the fresh air (%)', f(mf['short_circuit_pct'], 0), f(mw['short_circuit_pct'], 1), f(m4['short_circuit_pct'], 1)],
            ['Air-wash jet on the glass to r (mm)', f(mf['walljet_attached_to_r_mm'], 0), f(mw['walljet_attached_to_r_mm'], 0), f(m4['walljet_attached_to_r_mm'], 0)],
            ['Fume at the glass (1 = exhaust level)', f(mf['s_glass_areaavg'], 2), f(mw['s_glass_areaavg'], 3), f(m4['s_glass_areaavg'], 3)],
            ['Dome flushing (L/s)', f(mf['Q_effective_dome_Ls'], 2), f(mw['Q_effective_dome_Ls'], 2), f(m4['Q_effective_dome_Ls'], 2)],
            ['Effective air change (s)', f(mf['air_change_time_effective_s'], 1), f(mw['air_change_time_effective_s'], 2), f(m4['air_change_time_effective_s'], 2)],
            ['Dome dew point (C)', f(mf['dewpoint_dome_mean_C'], 0) + ' (qualitative)', f(mw['dewpoint_dome_mean_C'], 1), f(m4['dewpoint_dome_mean_C'], 1)],
            ['Glass inner mean / max (C)', '%s / %s' % (f(mf['T_glass_areaavg_C'], 0), f(mf['T_glass_max_C'], 0)),
             '%s / %s' % (f(mw['T_glass_areaavg_C'], 1), f(mw['T_glass_max_C'], 1)), '%s / %s' % (f(m4['T_glass_areaavg_C'], 1), f(m4['T_glass_max_C'], 1))],
            ['Dome air mean (C)', f(mf['T_dome_volavg_C'], 0), f(mw['T_dome_volavg_C'], 1), f(m4['T_dome_volavg_C'], 1)],
            ['Make-up air (C)', '25 (one-way; closed loop about 97, estimate)', '25', f(m4['params']['T_makeup'], 1)],
            ['Exhaust (C)', f(mf['T_exhaust_massavg_C'], 1) + ' (one-way; closed loop about 100, estimate)', f(mw['T_exhaust_massavg_C'], 1), f(m4['T_exhaust_massavg_C'], 1)],
            ['Exhaust drawn back into the inlet (%)', '91', 'not modelled', g(e4, 'recirc_pct_of_exhaust', 1)],
            ['Dome mean pressure (Pa)', f(mf['p_dome_volavg_Pa'], 1), f(mw['p_dome_volavg_Pa'], 1), f(m4['p_dome_volavg_Pa'], 1)],
            ['Water that must condense in the lid (g/s)', f(mf['water_must_condense_gs'], 2), f(mw['water_must_condense_gs'], 2), f(m4['water_must_condense_gs'], 2)],
        ]
        w(table(['Quantity', 'Failed final geometry (final_Q4 + final_ext)', 'Winner, 25 C make-up air (fix_int_step50w)', 'Winner, coupled (fix_cpl_Q4)'], rows))
        w('')
        dT_in = m4['params']['T_makeup'] - 25.0
        dT_out = m4['T_exhaust_massavg_C'] - mw['T_exhaust_massavg_C']
        w('Breathing %s C instead of 25 C air raises the exhaust by %s K, %s %% of the %s K rise of the inlet air: warmer air picks up a little less heat from the '
          'pan and glass (heat into the air in the lid %s W against %s W). The flow pattern, the short-circuit and the glass wash do not change; flushing and dew point '
          'move by %s L/s and %s K.'
          % (f(m4['params']['T_makeup'], 1), f(dT_out, 1), f(100 * dT_out / dT_in, 0), f(dT_in, 1), f(m4.get('Q_air_heat_in_lid_W'), 0),
             f(mw.get('Q_air_heat_in_lid_W'), 0), f(m4['Q_effective_dome_Ls'] - mw['Q_effective_dome_Ls'], 2), f(m4['dewpoint_dome_mean_C'] - mw['dewpoint_dome_mean_C'], 1)))
        w('')

    # ---------------------------------------------------------------- hysteresis
    if msc and m4:
        w('## Hysteresis check on the coupled winner (Medium)')
        w('')
        w('`fix_cpl_Q4_sc` is the coupled Medium case started from the short-circuited field of the failed final geometry (`final_Q4`: jet turning '
          'straight into the basket, 150 C-plus stagnant dome), mapped onto the winner\'s mesh, instead of from the converged winner.')
        w('')
        rows = [[k, f(m4[key], nd), f(msc[key], nd)] for k, key, nd in (
            ('Short-circuit (%)', 'short_circuit_pct', 1), ('Fume at the glass', 's_glass_areaavg', 4), ('Jet on the glass to r (mm)', 'walljet_attached_to_r_mm', 1),
            ('Passes r 120 or below the dish (%)', 'makeup_frac_r120_or_below_dish_pct', 1), ('Dome flushing (L/s)', 'Q_effective_dome_Ls', 3),
            ('Dome mean fume', 's_dome_volavg', 4), ('Dome dew point (C)', 'dewpoint_dome_mean_C', 2), ('Glass mean (C)', 'T_glass_areaavg_C', 2),
            ('Glass max (C)', 'T_glass_max_C', 2), ('Exhaust (C)', 'T_exhaust_massavg_C', 2), ('Dome p mean (Pa)', 'p_dome_volavg_Pa', 2),
            ('Iterations', 'iterations', 0))]
        w(table(['Quantity', 'Coupled Medium, warm start from the winner', 'Same, started from the short-circuit field'], rows))
        w('')
        same = abs(msc['Q_effective_dome_Ls'] - m4['Q_effective_dome_Ls']) < 0.05 and abs(msc['s_glass_areaavg'] - m4['s_glass_areaavg']) < 0.01 and \
            abs(msc['walljet_attached_to_r_mm'] - m4['walljet_attached_to_r_mm']) < 3
        extra['hysteresis_check'] = (('No hysteresis: started from the short-circuited field of the failed final geometry, the coupled winner ends in the same '
                                      'state (flushing %s against %s L/s, fume at the glass %s against %s, jet to r %s against %s mm).' if same else
                                      'HYSTERESIS: started from the short-circuited field, the coupled winner ends in a different state (flushing %s against %s L/s, '
                                      'fume at the glass %s against %s, jet to r %s against %s mm).')
                                     % (f(msc['Q_effective_dome_Ls'], 2), f(m4['Q_effective_dome_Ls'], 2), f(msc['s_glass_areaavg'], 3), f(m4['s_glass_areaavg'], 3),
                                        f(msc['walljet_attached_to_r_mm'], 0), f(m4['walljet_attached_to_r_mm'], 0)))
        w(extra['hysteresis_check'])
        w('')

    # ---------------------------------------------------------------- exterior
    if E:
        w('## Outside the lid with the coupled inputs')
        w('')
        rows = []
        for op, (en, em) in E.items():
            ii = R.ext_inputs(en)
            ex = em.get('exposure') or {}
            sh = ex.get('shell_5mm_around_head') or {}
            fa = ex.get('forearm_side_z40_80_r40_150') or {}
            hb = em.get('heat_budget_W') if isinstance(em.get('heat_budget_W'), dict) else {}
            rows.append([R.LABEL.get(op, op) + ' `%s`' % en, f(ii['T_exh'], 1), '%s / %s' % (f(ii['Q_out'], 2), f(ii['Q_makeup'], 2)) + ((' + seat %s' % f(ii['seat']['Q_Ls'], 2)) if ii.get('seat') else ''),
                         f(em['recirc_pct_of_exhaust'], 2), f(em['makeup_exhaust_fraction_pct'], 2), '%s / %s' % (f(em['T_makeup_C'], 1), f(em['T_makeup_max_C'], 1)),
                         f(em.get('T_seat_C'), 1) if em.get('T_seat_C') is not None else '-',
                         f(hb.get('wall_pan_out_W'), 1), f(hb.get('wall_glass_top_W'), 1), '%s / %s' % (f(sh.get('T_mean_C'), 1), f(sh.get('T_max_C'), 1)),
                         f(fa.get('T_max_C'), 1)])
        w(table(['Case', 'Exhaust in (C)', 'Exhaust / make-up flow (L/s)', 'Exhaust drawn back (%)', 'Exhaust share of make-up (%)', 'Make-up air mean / max (C)',
                 'Seat inflow air (C)', 'Pan wall heat into the room air (W)', 'Glass top heat into the air (W)', 'Air round the grip head mean / max (C)',
                 'Forearm path max (C)'], rows))
        w('')
        w('All exterior runs: seam aimed 30 degrees up, started from the converged captured field of the 10-degree drum (`fix_base10`), 2400 iterations, the last '
          '600 averaged. "Glass top heat into the air" is negative when the glass takes heat out of the warm layer climbing it. The grip head and drum are adiabatic '
          'and the exterior model has no radiation, so the head figures are air temperatures (the exterior study bounds an exhaust-warmed drum shell separately).')
        w('')

    # ---------------------------------------------------------------- sensitivity
    if ms and m4:
        w('## Sensitivity: warm air outside the glass')
        w('')
        go = ms.get('glass_outside_air') or {}
        w('The reviewed interior boundary condition lets the glass lose U (T - 25 C) to the room, U = 11.6 W/m2K (outside film 12 W/m2K: about 6.7 '
          'radiation and 5.3 convection). The coupled exterior run `%s` shows that the air on the outside of the glass is not 25 C: the layer warmed by the '
          'pan wall climbs the glass at about 50 to 90 C, and the glass takes %s W of heat out of it instead of losing about 8 W by convection. '
          '`fix_cpl_Q4_glassout` repeats the coupled Medium case with that outside air (an estimate, `final_int.py`): outside radiation to the 25 C room '
          '(6.7 W/m2K), outside convection h_c = %s W/m2K towards the local air temperature that reproduces the exterior model\'s heat flux at the coupled '
          'glass temperature (h_c from two exterior runs with different glass temperatures: about 10 to 16 W/m2K over most of the glass). With it the glass '
          'loses %s W net to the outside instead of %s W. It is a one-step sensitivity: the exterior was not re-run with the warmer glass.'
          % (go.get('exterior_case', 'fix_cpl_ext_Q4'), g(e4.get('glass_heat') if e4 else None, 'Q_glass_top_from_air_W', 1), f(go.get('h_c'), 0),
             f(ms['Q_glass_to_room_W'], 1), f(m4['Q_glass_to_room_W'], 1)))
        w('')
        rows = [[k, f(m4[key], nd), f(ms[key], nd)] for k, key, nd in (
            ('Glass inner mean (C)', 'T_glass_areaavg_C', 1), ('Glass inner max (C)', 'T_glass_max_C', 1), ('Glass outer max (C)', 'T_glass_outer_max_C', 1),
            ('Exhaust (C)', 'T_exhaust_massavg_C', 1), ('Dome air mean (C)', 'T_dome_volavg_C', 1), ('Dome dew point (C)', 'dewpoint_dome_mean_C', 1),
            ('Condensation margin glass (K)', 'condensation_margin_glass_K', 1), ('Dome flushing (L/s)', 'Q_effective_dome_Ls', 2),
            ('Fume at the glass', 's_glass_areaavg', 3), ('Jet on the glass to r (mm)', 'walljet_attached_to_r_mm', 0))]
        w(table(['Quantity', 'Coupled Medium (glass to a 25 C room)', 'Warm air outside the glass (estimate)'], rows))
        w('')

    # ---------------------------------------------------------------- convergence
    w('## Convergence and balances')
    w('')
    rows = []
    for c, m in have + ([('fix_cpl_Q4_sc', msc)] if msc else []):
        dr = R.s_dome_drift(m)
        rf = m.get('residuals_final', {})
        rows.append([R.actual_case(c) if c in R.CHAIN else c, m['ncells'], m['iterations'], f(m['mass_imbalance_pct'], 4), f(m.get('energy_imbalance_pct'), 3), f(m['scalar_imbalance_pct'], 3),
                     f(m.get('monitor_T_glass_last_pk2pk'), 3), f(m.get('monitor_T_exhaust_last_pk2pk'), 3), f(dr, 2),
                     '%.1e / %.1e / %.1e' % (rf.get('Ux', float('nan')), rf.get('h', float('nan')), rf.get('p_rgh', float('nan')))])
    w(table(['Interior case', 'Cells', 'Iterations (cumulative)', 'Mass imbalance (%)', 'Energy imbalance (%)', 'Fume imbalance (%)', 'Glass T pk-pk, last 600 it (K)',
             'Exhaust T pk-pk (K)', 'Dome fume change over the last 2 radiation stages (%)', 'Final initial residuals Ux / h / p_rgh'], rows))
    w('')
    rows = []
    for op, c in cpl.items():
        for r in c['steps']:
            if r['model'] != 'exterior' or not r['done']:
                continue
            em = R.load(r['step'])
            rows.append([r['step'], em.get('ncells'), f(em.get('tracer_imbalance_pct'), 3), '%.1e' % em.get('mass_imbalance_gs', float('nan')),
                         f(em.get('monitor_T_makeup_last_pk2pk_K'), 3), '%.1e' % (em.get('monitor_s_makeup_last_pk2pk') or 0.0), f(em.get('max_speed_ms'), 2)])
    w(table(['Exterior case', 'Cells', 'Tracer imbalance (%)', 'Mass imbalance (g/s)', 'Make-up T pk-pk, last 600 it (K)', 'Make-up tracer pk-pk', 'Largest speed (m/s)'], rows))
    w('')
    w('Interior cases warm-started from the converged winner (same mesh) or, for the 10 in pan, mapped onto a new mesh; "Iterations" counts from the start of the '
      'source case. Mass, energy and fume balances close to about 0.1 % or better; the dome-mean fume, the slowest quantity, changed by the amount shown over the '
      'last two radiation stages.')
    w('')

    # ---------------------------------------------------------------- hand checks
    if m4 and e4:
        w('## Hand checks (coupled Medium)')
        w('')
        cp = 1006.0
        md = m4['mdot_out_gs'] * 1e-3
        hb = e4.get('heat_budget_W') if isinstance(e4.get('heat_budget_W'), dict) else {}
        mmk = R.ext_inputs(extn['fix_cpl_Q4'])['Q_makeup'] * 1e-3 * 1.1839
        rows = [
            ['Exhaust temperature (C)', f(m4['T_exhaust_massavg_C'], 2), f(m4.get('T_exhaust_from_wall_heat_C'), 2),
             'energy balance: 25 C + (heat into the air in the lid + enthalpy of the %s C make-up air over 25 C) / (mdot cp)' % f(m4['params']['T_makeup'], 1)],
            ['Make-up air temperature (C)', f(e4['T_makeup_C'], 2), f(25.0 + hb.get('enthalpy_inlet_gap_W', float('nan')) / (mmk * cp), 2),
             'exterior heat budget: 25 C + enthalpy carried into the sink / (mdot cp); the pan wall puts %s W into the room air' % f(hb.get('wall_pan_out_W'), 1)],
            ['Dome pressure (Pa)', f(m4['p_dome_volavg_Pa'], 2), f(mw['p_dome_volavg_Pa'] * (273.15 + m4['params']['T_makeup']) / 298.15, 2),
             'winner at 25 C scaled with the make-up air density (same mass flow, losses go with 1 / rho)'],
            ['Dome dew point (C)', f(m4['dewpoint_dome_mean_C'], 1), None, 'dew point of mixing ratio w_room + s_dome x 0.3 g/s / mdot (volume-mean fume %s)' % f(m4['s_dome_volavg'], 2)],
            ['Exhaust dew point (C)', f(m4['dewpoint_exhaust_C'], 2), None, 'mixing ratio 0.0099 + 0.3 g/s / %s g/s' % f(m4['mdot_out_gs'], 2)],
            ['Nozzle exit bulk speed (m/s)', f(m4['u_slot_exit_bulk_ms'], 2), f(m4['Q_makeup_Ls'] * 1e-3 / (2 * math.pi * 0.076 * 0.002), 2), 'Q_makeup / (2 pi 76 mm x 2.0 mm), at 25 C density'],
        ]
        import finalpost
        import interior_run
        interior_run.install()
        p = interior_run.load_params(os.path.join(R.CASES, 'fix_cpl_Q4'))
        wv = float(finalpost.mixing_ratio(p, m4['s_dome_volavg']))
        rows[3][2] = f(float(finalpost.dew_point_w(wv / (wv + finalpost.EPS_W) * p['p_amb'])), 1)
        we = float(finalpost.mixing_ratio(p, 1.0))
        rows[4][2] = f(float(finalpost.dew_point_w(we / (we + finalpost.EPS_W) * p['p_amb'])), 2)
        w(table(['Quantity', 'CFD', 'Hand estimate', 'Method'], rows))
        w('')
        w('The dome dew point by hand uses the volume-mean fume; the CFD value is the dry-air-mass mean, which weights the cooler, cleaner upper dome more '
          '(same reading as the interior study).')
        w('')

    # ---------------------------------------------------------------- limits
    lim = [
        'Axisymmetric and steady (RANS, iteration-averaged). No draughts, cooker hood, people or hands; no transient start-up. The nozzle ribs (12), the hole '
        'pattern of the cone, the seam struts and the hub ribs cannot be represented; the as-built differences of 12.2 were not re-run.',
        'Inside and outside are coupled only through the make-up air (temperature, exhaust share, seat inflow for the leaky case) and, in the other direction, the '
        'exhaust temperature, outer glass profile and rim temperature. The interior glass still loses heat to a 25 C room through U = 11.6 W/m2K (the reviewed '
        'boundary condition), while the exterior model shows warm air (50 to 95 C) climbing the outside of the glass. '
        + ('The sensitivity run `fix_cpl_Q4_glassout` (an estimate) puts the effect at %s K on the mean glass and %s K on the exhaust.'
           % (f(ms['T_glass_areaavg_C'] - m4['T_glass_areaavg_C'], 1), f(ms['T_exhaust_massavg_C'] - m4['T_exhaust_massavg_C'], 1)) if (ms and m4) else
           'Its effect (a warmer glass) was not run; see the exterior heat flux into the glass above.'),
        'Seated-rim cases keep the reviewed fixed seepage of 0.10 L/s entering at 25 C (the seat slit heats it on the way, as the review of the final runs noted). '
        'The leaky seat takes the coupled temperature of the air outside the seat. That air comes along the underside of the silicone rim and the top of the pan '
        'wall; the exterior model holds the whole outer rim surface at the interior rim mean temperature (as the reviewed exterior case), which is probably too '
        'warm for the outer underside, so the seat inflow temperature of the leaky case is on the high side (estimate). The same assumption sets part of the '
        'make-up temperature in every case (the rim surface gives or takes up to about 13 W of the 40 to 60 W the room air picks up).',
        'Flushing on a finer mesh is about 5 % lower (interior study, same pattern); the dome-mean values (flushing, dew point) converge slowly because the hot cell '
        'inside the pan is renewed only by the wall plume and by mixing.' +
        ((' Low needed %d iterations and its dome-mean fume still fell by %s %% over the last two radiation stages, so its flushing (%s L/s) may end a few per cent '
          'higher and its dew point a little lower (estimate).' % (m3['iterations'], f(-R.s_dome_drift(m3), 2), f(m3['Q_effective_dome_Ls'], 2)))
         if m3 and R.s_dome_drift(m3) is not None and abs(R.s_dome_drift(m3)) > 0.1 else ''),
        'Passive water vapour (no condensation, latent heat or steam buoyancy). The dome humidity here is far from the passive-scalar limit that made the failed '
        'geometry\'s humidity qualitative.',
        'Pan wall held at 180 C (210 C for the 260 C pan) up to the rim; cooktop adiabatic; no gas flame. On a gas hob the flame gases would climb the dome to the '
        'inlet in the same way, more strongly: not modelled, not validated (12.1 item 4).',
        'The 10 in pan floor radius (104 mm) is an estimate (same wall flare as the 12 in pan of the final runs).',
        'Exterior: still air, adiabatic drum, neck and head, no radiation; the head figures are air temperatures before the cell\'s own heat and before an exhaust-'
        'warmed drum shell (bounded in the exterior study: about +4 K at Medium, +3 K at Low around the head).',
    ]
    extra['limits'] = lim
    w('## Limits')
    w('')
    for x in lim:
        w('* ' + x)
    w('')

    # ---------------------------------------------------------------- not run / files
    nr = [dict(name=c, label=l, reason='not finished') for c, l, _ in R.INT if not M.get(c)]
    if not ms:
        nr.append(dict(name='fix_cpl_Q4_glassout', label='warm air outside the glass (sensitivity)', reason='not run (machine time)'))
    extra['not_run'] = nr
    if nr:
        w('## Not run')
        w('')
        for x in nr:
            w('* `%s` (%s): %s' % (x['name'], x['label'], x['reason']))
        w('')
    files = ['fix_final.md, fix_final.json: this report and every number in it (value + unit)',
             'medium_velocity.png, medium_temperature.png, medium_fume.png: coupled Medium case, same style and frame as final/medium_*.png (overlay pixel for pixel)',
             'streamlines_medium.json: fresh-air and fume pathlines of the coupled Medium case, document (CAD) frame r, z in mm, same format as final/streamlines_medium.json',
             'failed_streamlines_medium.json: copy of final/streamlines_medium.json (failed final geometry) for a before / after toggle',
             'final_int.py (interior runner: interior_run.py plus the seat-inflow temperature), final_ext.py (exterior runner: ext_fix.py plus interior-fed glass, '
             'rim, pan overrides and the seat sink), final_couple.py (coupling bookkeeping), final_queue.py (job queue, at most 2 solvers), '
             'final_ext_cases.json (exterior case registry), fix_final_figs.py, fix_final_report.py, fix_final_text.py',
             'cases/fix_cpl_* (interior and exterior cases), cases/_final_queue_*.log']
    extra['files'] = files
    w('## Files (analysis/cfd/fix/)')
    w('')
    for x in files:
        w('* ' + x)
    w('')
    w('Re-run: `cd analysis/cfd/fix; nice python3 final_int.py fix_cpl_Q4 step_r=50.0 step_dr=9.0 variant=step_at_r_50,_wide_cone T_makeup=36.67 --init-from '
      'fix_int_step50w --it-main 1500 --n-rad 4 --it-rad 400 --it-final 600`; `nice python3 final_ext.py run fix_cpl_ext_Q4`; `python3 fix_final_figs.py fix_cpl_Q4`; '
      '`python3 fix_final_report.py`. Every `cases/fix_cpl_*.run.log` starts with the exact command that ran the case; `cases/_final_queue_*.log` records the order.')
    w('')
    return '\n'.join(L), extra
