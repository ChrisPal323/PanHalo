"""
PanHalo V2 - collect all case metrics into results.json / results.md and draw the summary charts.
"""
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CASES = os.path.join(HERE, 'cases')
FIGS = os.path.join(HERE, 'figs')


def load_all():
    from run_all import MATRIX
    out = {}
    order = []
    desc = {}
    for name, over, opts, d in MATRIX:
        f = os.path.join(CASES, name, 'metrics.json')
        if os.path.exists(f):
            out[name] = json.load(open(f))
            order.append(name)
            desc[name] = d
    # any extra case directories
    for name in sorted(os.listdir(CASES)):
        f = os.path.join(CASES, name, 'metrics.json')
        if name not in out and not name.startswith('_') and os.path.exists(f):
            out[name] = json.load(open(f))
            order.append(name)
            desc[name] = out[name].get('description', '')
    return out, order, desc


COLS = [
    ('Case', lambda n, m: n),
    ('Q out (L/s)', lambda n, m: '%.2f' % m['Q_out_Ls']),
    ('Dome gauge p (Pa)', lambda n, m: '%.2f' % m['p_dome_volavg_Pa']),
    ('Air-wash (L/s, %)', lambda n, m: '%.2f (%.0f %%)' % (m['Q_aw_Ls'], m['split_aw_pct'])),
    ('Rim (L/s, %)', lambda n, m: '%.2f (%.0f %%)' % (m['Q_rim_Ls'], m['split_rim_pct'])),
    ('Rim gap u mean / min (m/s)', lambda n, m: '%.2f / %.2f' % (m['u_rim_mean'], m['u_rim_min'])),
    ('dp ambient to cartridge, static / total (Pa)', lambda n, m: '%.2f / %.2f' % (m['dp_amb_to_cart_static_Pa'], m['dp_amb_to_cart_total_Pa'])),
    ('T cartridge face (C): enthalpy / from wall heat', lambda n, m: '%.1f / %.1f' % (m['T_cart_massavg_C'], m.get('T_cart_from_wall_heat_C', float('nan')))),
    ('T glass inner avg / max (C)', lambda n, m: '%.1f / %.1f' % (m['T_glass_areaavg_C'], m['T_glass_max_C'])),
    ('Heat into air (W)', lambda n, m: '%.0f' % m['H_net_out_W']),
    ('Fume on glass, s avg', lambda n, m: '%.3f' % m['s_glass_areaavg']),
    ('Fume escape via inlets (%)', lambda n, m: '%.2g' % (m['escape_conv_pct'] + m['escape_diff_pct'])),
    ('Fume s at cartridge (mixed = 1)', lambda n, m: '%.3f' % m['s_out_massavg']),
]

COLS4 = [
    ('Case', lambda n, m: n),
    ('Max gauge p on glass (Pa)', lambda n, m: '%.2f' % m['p_glass_max_Pa']),
    ('Gauge p inside rim (Pa)', lambda n, m: '%.2f' % m['p_rim_inside_Pa']),
    ('Backflow at openings (L/s)', lambda n, m: '%.3f' % (m['Q_aw_backflow_Ls'] + m['Q_rim_backflow_Ls'])),
    ('Air-wash slot exit bulk u (m/s)', lambda n, m: '%.2f' % m['u_slot_exit_bulk'] if 'u_slot_exit_bulk' in m else '-'),
    ('Air-wash streamlines short-circuiting (%)', lambda n, m: '%.0f' % m['aw_short_circuit_pct'] if 'aw_short_circuit_pct' in m else '-'),
    ('Air-wash streamlines: min of max r (mm)', lambda n, m: '%.0f' % m['aw_stream_rmax_min_mm'] if 'aw_stream_rmax_min_mm' in m else '-'),
    ('Lowest z of any through-flow streamline (mm above pan floor)', lambda n, m: '%.0f' % m['throughflow_zmin_mm'] if 'throughflow_zmin_mm' in m else '-'),
    ('Fume s glass max', lambda n, m: '%.3f' % m['s_glass_max']),
    ('Fume s dome vol-avg', lambda n, m: '%.2f' % m['s_dome_volavg']),
    ('Radiation absorbed by cartridge face (W)', lambda n, m: '%.1f' % m['radiation_history'][-1]['Q_cart_face_abs_W'] if m.get('radiation_history') else '-'),
]


def md_table(res, order, cols=COLS):
    lines = ['| ' + ' | '.join(c[0] for c in cols) + ' |', '|' + '|'.join(['---'] * len(cols)) + '|']
    for n in order:
        lines.append('| ' + ' | '.join(c[1](n, res[n]) for c in cols) + ' |')
    return '\n'.join(lines)


COLS2 = [
    ('Case', lambda n, m: n),
    ('Cells', lambda n, m: '%d' % m['ncells']),
    ('Iterations', lambda n, m: '%d' % m['stage_history'][-1]['iters']),
    ('Final residual U / h / p', lambda n, m: '%.1e / %.1e / %.1e' % (max(m['residuals_final'].get('Ux', 0), m['residuals_final'].get('Uz', 0)),
                                                                          m['residuals_final'].get('h', float('nan')), m['residuals_final'].get('p_rgh', float('nan')))),
    ('T cart drift, last stage pk-pk (K)', lambda n, m: '%.3f' % m.get('monitor_T_cart_last_pk2pk_K', float('nan'))),
    ('T glass drift (K)', lambda n, m: '%.3f' % m.get('monitor_T_glass_last_pk2pk_K', float('nan'))),
    ('Mass imbalance (%)', lambda n, m: '%+.4f' % m['mass_imbalance_pct']),
    ('Energy imbalance (% / W)', lambda n, m: '%+.2f / %+.2f' % (m.get('energy_imbalance_pct', float('nan')), m.get('energy_imbalance_W', float('nan')))),
    ('Scalar imbalance (%)', lambda n, m: '%+.2f' % m['scalar_imbalance_pct']),
    ('y+ avg / max', lambda n, m: '%.2f / %.2f' % (m.get('yplus_areaavg', float('nan')), m.get('yplus_max', float('nan')))),
    ('nut/nu max', lambda n, m: '%.1f' % m.get('nut_over_nu_max', float('nan'))),
]

COLS3 = [
    ('Case', lambda n, m: n),
    ('Pan floor conv (W)', lambda n, m: '%.0f' % m.get('Q_conv_pan_floor_W', float('nan'))),
    ('Pan wall conv (W)', lambda n, m: '%.0f' % m.get('Q_conv_pan_wall_W', float('nan'))),
    ('Glass conv to air (W)', lambda n, m: '%+.0f' % m.get('Q_conv_glass_W', float('nan'))),
    ('Basket conv (W)', lambda n, m: '%+.0f' % m.get('Q_conv_basket_W', float('nan'))),
    ('Pan net radiation (W)', lambda n, m: '%.0f' % m.get('Q_rad_emit_pan_W', float('nan'))),
    ('Glass absorbs (W)', lambda n, m: '%.0f' % m.get('Q_rad_abs_glass_W', float('nan'))),
    ('Glass to room (W)', lambda n, m: '%.0f' % m.get('Q_glass_to_room_W', float('nan'))),
    ('T tray (C)', lambda n, m: '%.0f' % m.get('T_tray_areaavg_C', float('nan'))),
    ('T glass outside avg (C)', lambda n, m: '%.0f' % m.get('T_glass_outer_areaavg_C', float('nan'))),
    ('Fog margin min (K)', lambda n, m: '%.0f' % m.get('fog_margin_min_K', float('nan'))),
    ('Exhaust dew point (C)', lambda n, m: '%.0f' % m.get('dewpoint_exhaust_C', float('nan'))),
]


def collect():
    res, order, desc = load_all()
    if not res:
        print('no results yet')
        return
    vf = os.path.join(CASES, '_verification', 'verification.json')
    out = dict(generated=time.strftime('%Y-%m-%d %H:%M:%S'),
               solver='OpenFOAM v1912 (Ubuntu source 1912.200626, rebuilt with two fixes, see tools/README.md); buoyantSimpleFoam',
               units=dict(pressure='Pa gauge relative to hydrostatic ambient at the same height', flow='L/s at 25 C, 101325 Pa',
                          temperature='deg C', scalar='s = 1 is the fully mixed exhaust concentration'),
               descriptions=desc, cases={n: res[n] for n in order},
               verification=json.load(open(vf)) if os.path.exists(vf) else None)
    with open(os.path.join(HERE, 'results.json'), 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    with open(os.path.join(HERE, 'results.md'), 'w') as fh:
        fh.write('# PanHalo V2 dome-interior CFD - results tables\n\n(generated %s by phsummary.py)\n\n' % out['generated'])
        fh.write('## Flow, pressure, temperature, fume\n\n' + md_table(res, order) + '\n\n')
        fh.write('## Containment and flow topology\n\n' + md_table(res, order, COLS4) + '\n\n')
        fh.write('## Heat budget and wall temperatures\n\n' + md_table(res, order, COLS3) + '\n\n')
        fh.write('## Convergence and balances\n\n' + md_table(res, order, COLS2) + '\n\n')
        fh.write('## Cases\n\n' + '\n'.join('- `%s` - %s' % (n, desc[n]) for n in order) + '\n')
    print('wrote results.json, results.md (%d cases)' % len(order))
    # splice the generated tables into README.md (between markers) so the README never carries retyped numbers
    rd = os.path.join(HERE, 'README.md')
    if os.path.exists(rd):
        txt = open(rd).read()
        a, b = '<!-- RESULTS_TABLES_START -->', '<!-- RESULTS_TABLES_END -->'
        if a in txt and b in txt:
            import re
            body = '\n'.join(open(os.path.join(HERE, 'results.md')).read().split('\n')[3:])
            body = re.sub(r'^## ', '#### ', body, flags=re.M)
            txt = txt[:txt.index(a) + len(a)] + '\n' + body.strip() + '\n' + txt[txt.index(b):]
            open(rd, 'w').write(txt)
            print('README.md tables updated')
    try:
        import phcharts
        phcharts.all_charts(res, order)
    except Exception as e:           # charts must never block the tables
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    collect()
