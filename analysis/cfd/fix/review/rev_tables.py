#!/usr/bin/env python3
"""Independent review (2026-11-23): print the markdown rows of the hysteresis, mesh / turbulence and exterior tables
of review_section.md from review/compare.json (rev_compare.py) and the laminar snapshots."""
import json, os
RV = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(RV, 'compare.json')))
I, E = C['interior'], C['exterior']
snap = json.load(open(os.path.join(RV, 'snapshots_fix_rev_Q4_lam.json'))) if os.path.exists(os.path.join(RV, 'snapshots_fix_rev_Q4_lam.json')) else []


def v(case, k, nd=2, unit=''):
    r = I.get(case, {})
    if k not in r or r[k] is None:
        return 'pending' if r.get('status') == 'not finished' else '-'
    x = r[k]
    return ('%.*f' % (nd, x)) + unit


def rng(k, nd):
    xs = [s[k] for s in snap if s.get(k) is not None]
    return '' if not xs else ' (%.*f-%.*f)' % (nd, min(xs), nd, max(xs))


ROWS = [('Short-circuit, contour method / review trace (%)', lambda c: '%s / %s' % (v(c, 'short_circuit_pct', 1), v(c, 'review_trace_short_circuit_pct', 1)), None, None),
        ('Fresh air passing r 120 or below the dish, review trace (%)', lambda c: v(c, 'review_trace_r120_or_below_dish_pct', 1), None, None),
        ('Jet on the glass to r (mm)', lambda c: v(c, 'walljet_attached_to_r_mm', 1), 'walljet_attached_to_r_mm', 0),
        ('Fume at the glass, mean / max', lambda c: '%s / %s' % (v(c, 's_glass_areaavg', 3), v(c, 's_glass_max', 3)), 's_glass_areaavg', 2),
        ('Lowest fresh-air path above the pan floor, trace (mm)', lambda c: v(c, 'review_trace_lowest_above_pan_floor_mm', 1), None, None),
        ('Dome mean fume', lambda c: v(c, 's_dome_volavg', 3), 's_dome_volavg', 2),
        ('Dome flushing (L/s)', lambda c: v(c, 'Q_effective_dome_Ls', 3), 'Q_effective_dome_Ls', 2),
        ('Dome dew point, mass basis / volume basis (C)', lambda c: '%s / %s' % (v(c, 'dewpoint_dome_mean_C', 1), v(c, 'dewpoint_volume_basis_C', 1)), 'dewpoint_dome_mean_C', 1),
        ('Dew point 10-20 mm over the pan floor (C)', lambda c: v(c, 'dewpoint_10_20mm_over_floor_C', 1), None, None),
        ('Glass mean / max (C)', lambda c: '%s / %s' % (v(c, 'T_glass_areaavg_C', 1), v(c, 'T_glass_max_C', 1)), 'T_glass_areaavg_C', 0),
        ('Dome air mean (C)', lambda c: v(c, 'T_dome_volavg_C', 1), None, None),
        ('Exhaust (C)', lambda c: v(c, 'T_exhaust_massavg_C', 2), 'T_exhaust_massavg_C', 1),
        ('Dome p mean / least negative on glass or rim (Pa)', lambda c: '%s / %s' % (v(c, 'p_dome_volavg_Pa', 2), v(c, 'p_least_negative_glass_or_rim_Pa', 2)), None, None),
        ('Room to core (Pa)', lambda c: v(c, 'dp_room_to_core_Pa', 1), None, None),
        ('Jet u_max / half-width at r 100 (m/s / mm)', lambda c: '%s / %s' % (v(c, 'jet_umax_r100_ms', 2), v(c, 'jet_halfwidth_r100_mm', 1)), None, None),
        ('nut / nu, largest in the jet r 80-100', lambda c: v(c, 'jet_nut_over_nu_max_r80_100', 1), None, None),
        ('Energy / fume imbalance (%)', lambda c: '%s / %s' % (v(c, 'energy_imbalance_pct', 3), v(c, 'scalar_imbalance_pct', 3)), None, None),
        ('Glass T / exhaust T pk-pk in the window (K)', lambda c: '%s / %s' % (v(c, 'monitor_T_glass_last_pk2pk', 3), v(c, 'monitor_T_exhaust_last_pk2pk', 3)), None, None),
        ('Cells / iterations', lambda c: '%s / %s' % (v(c, 'ncells', 0), v(c, 'iterations', 0)), None, None)]


def table(cases, snap_case=None):
    out = []
    for lab, fn, sk, nd in ROWS:
        cells = []
        for c in cases:
            s = fn(c)
            if c == snap_case and sk:
                s += rng(sk, nd)
            cells.append(s)
        out.append('| %s | %s |' % (lab, ' | '.join(cells)))
    return '\n'.join(out)


print('HYSTERESIS')
print(table(['fix_cpl_Q4', 'fix_cpl_Q4_sc', 'fix_rev_Q4_hot', 'fix_rev_Q4_sep']))
print()
print('MESH')
print(table(['fix_cpl_Q4', 'fix_rev_Q4_fine', 'fix_rev_Q4_jet', 'fix_rev_Q4_lam', 'fix_rev_Q4_turb'], snap_case='fix_rev_Q4_lam'))
print()
print('EXTERIOR')
for c in ['fix_a25_T30_fromB', 'fix_a30_T30_fromB', 'fix_rev_a27_T30_fromB', 'fix_rev_a27_fromB', 'fix_rev_a30_Q3_T30_fromB', 'fix_rev_a27_Q3_T30_fromB',
          'fix_rev_a30_lam_fromB', 'fix_rev_a30_lam_T30_fromB']:
    r = E.get(c, {})
    if r.get('status') == 'not finished' or not r:
        print('| `%s` | pending |' % c)
        continue
    print('| `%s` | %.0f | %.1f | %.0f | captured (%s) | %s | %s | %.2f |' % (
        c, r['rev_deg'], r['Q_out'] or 4.0, r['T_exh_C'], r['start'], r.get('excursions', '-'),
        ('%.3f' % r['makeup_tracer_max_after_it100']) if r.get('makeup_tracer_max_after_it100') is not None else '-', r['recirc_pct_of_exhaust']))
