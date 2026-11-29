#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: the report gas_interior.md and its numbers gas_interior.json.

    python3 gas_int_collect.py        # every finished case -> gas_interior_cases.json (slow part: radiation per case)
    python3 gas_int_report.py         # tables, founder's table, fan model, report

The text blocks are in gas_int_text.py; every number in them comes from the data assembled here.
"""
import json
import os
import sys
import time

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GAS)
import gas_int_tables as TB      # noqa: E402
from gas_int_tables import f0, f1, f2, f3, md_table   # noqa: E402

CASES = os.path.join(GAS, 'cases')


def load_data(recollect=False):
    fn = os.path.join(GAS, 'gas_interior_cases.json')
    if recollect or not os.path.exists(fn):
        import gas_int_collect
        return gas_int_collect.collect()
    return json.load(open(fn))


# ------------------------------------------------------------------------------------------------------------------
def selection(D):
    """Operating points -> final interior record (+ the coupled exterior), and the induction references."""
    I = D['interior']
    X = D['exterior']
    sel = {}
    for op in TB.OPS + TB.OPTION_OPS:
        nm = TB.final_interior(op)
        if nm and nm in I:
            cx = TB.coupled_exterior(op)
            sel[op] = dict(op=op, int=nm, rec=I[nm], ext=X.get(cx) if cx else None, ext_name=cx,
                           first=I.get('gas_i%s' % op))
    ind = {k: D['induction'][v] for k, v in TB.IND.items() if v in D['induction']}
    return sel, ind


def coupling_rows(D, sel):
    """Each operating point, in the order run: exterior -> interior -> exterior (-> interior) and the check."""
    I, X = D['interior'], D['exterior']
    ext_reg = json.load(open(os.path.join(GAS, 'gas_int_ext_cases.json'))) if os.path.exists(os.path.join(GAS, 'gas_int_ext_cases.json')) else {}
    ec = json.load(open(os.path.join(GAS, 'gas_exterior_cases.json')))['cases']
    rows, checks = [], {}
    for op, s in sel.items():
        r1 = s['first']
        if r1 is None:
            continue
        e0 = r1['ext']
        if e0 in ec:
            x = ec[e0]
            rows.append([TB.op_label(op, True), 'exterior', '`%s`' % e0, 'exhaust %.1f C (estimate of the exterior study)' % x['T_exh_est_C'],
                         'make-up %.1f C, flame gas %.1f %%, exhaust back %.2f %%' % (x['makeup_T_C'], x['makeup_flamegas_pct'], x['exhaust_drawn_back_pct'])])
        elif e0 in X:
            x = X[e0]
            rows.append([TB.op_label(op, True), 'exterior', '`%s`' % e0, 'exhaust %.1f C (estimate, first pass)' % (x['T_exh_used_C'] or float('nan')),
                         'make-up %.1f C, flame gas %.1f %%, exhaust back %.2f %%' % (x['T_makeup_C'], x['flamegas_pct'], x['exhaust_back_pct'])])
        rows.append([TB.op_label(op, True), 'interior', '`%s`' % r1['name'], 'make-up %.1f C, seepage %.0f C' % (r1['T_makeup_C'], r1['T_seat_in_C'] or 25.0),
                     'exhaust %.1f C, glass in %.1f C (outer %.1f C), rim %.1f C' % (r1['T_exhaust_C'], r1['glass']['T_in_mean_C'], r1['glass']['T_out_mean_C'],
                                                                                    r1['rim_seal'].get('T_mean_C', float('nan')))])
        c1 = X.get('gas_cx_%s_c1' % op)
        if c1:
            rows.append([TB.op_label(op, True), 'exterior', '`gas_cx_%s_c1`' % op, 'exhaust %.1f C, glass and rim of `%s`' % (c1['spec'].get('T_exh'), r1['name']),
                         'make-up %.1f C, flame gas %.1f %%, exhaust back %.2f %%' % (c1['T_makeup_C'], c1['flamegas_pct'], c1['exhaust_back_pct'])])
        r2 = I.get('gas_i%s_c2' % op)
        last_int, last_ext = r1, c1
        if r2:
            rows.append([TB.op_label(op, True), 'interior', '`%s`' % r2['name'], 'make-up %.1f C (from `gas_cx_%s_c1`)' % (r2['T_makeup_C'], op),
                         'exhaust %.1f C, glass in %.1f C (outer %.1f C)' % (r2['T_exhaust_C'], r2['glass']['T_in_mean_C'], r2['glass']['T_out_mean_C'])])
            last_int = r2
            c2 = X.get('gas_cx_%s_c2' % op)
            if c2:
                rows.append([TB.op_label(op, True), 'exterior', '`gas_cx_%s_c2`' % op, 'exhaust %.1f C' % c2['spec'].get('T_exh'),
                             'make-up %.1f C' % c2['T_makeup_C']])
                last_ext = c2
        if r2 and last_ext is c1:
            d_mu = c1['T_makeup_C'] - r1['T_makeup_C']
            checks[op] = dict(d_makeup_K_pass1=d_mu, agree=None, last_interior=r2['name'], last_exterior=c1['name'],
                              note='pass 2 took the make-up air of the pass-1 coupled exterior; its own exterior check was run at the Medium points only')
            rows.append([TB.op_label(op, True), '**check**', '', 'pass 1 against its coupled exterior; pass 2 then used that exterior',
                         'make-up %+.2f K after pass 1 -> pass 2 run; pass-2 exterior not re-run (at the four Medium points it moved the '
                         'make-up air by 0.3 K or less)' % d_mu])
            continue
        if last_ext:
            d_mu = last_ext['T_makeup_C'] - last_int['T_makeup_C']
            d_ex = (last_ext['spec'].get('T_exh') or last_int['T_exhaust_C']) - last_int['T_exhaust_C']
            sk = os.path.join(CASES, '_gas_int_skipped', 'gas_i%s_c2' % op)
            info = json.load(open(sk)) if os.path.exists(sk) else {}
            checks[op] = dict(d_makeup_K=d_mu, d_exhaust_K=d_ex, d_Tref_K=info.get('d_Tref_mean_K'),
                              agree=abs(d_mu) <= 2.0, last_interior=last_int['name'], last_exterior=last_ext['name'])
            rows.append([TB.op_label(op, True), '**check**', '', 'last interior against the exterior run with its outputs',
                         'make-up %+.2f K, exhaust %+.2f K%s; **%s**' % (d_mu, d_ex, (', glass reference %+.1f K' % info['d_Tref_mean_K']) if info else '',
                                                                       'agree within 2 K' if abs(d_mu) <= 2.0 else 'not within 2 K')])
    return rows, checks


# ------------------------------------------------------------------------------------------------------------------
def rows_heat(cases):
    out = []
    for lab, r in cases:
        h = r['heat']
        out.append([lab, f1(r['T_makeup_C']), f0(h['pan_total_W']), f0(h['glass_in_from_outside_W']), f0(h['rim_in_from_outside_W']),
                    f0(h['air_pickup_in_lid_W']), f1(r['T_exhaust_C']), f0(h['exhaust_enthalpy_above_room_W']),
                    f0(100.0 * h['air_pickup_in_lid_W'] / max(h['exhaust_enthalpy_above_room_W'], 1e-9))])
    return md_table(['Case', 'Air in (C)', 'Pan puts in (W)', 'Glass brings in from outside (W)', 'Rim brings in (W)',
                     'Air picks up inside (W)', 'Exhaust (C)', 'Exhaust carries above room (W)', 'of it picked up inside (%)'], out)


def rows_air(cases):
    out = []
    for lab, r in cases:
        d, fo, t = r['dome'], r['food'], r['tall']
        out.append([lab, '%s / %s / %s' % (f0(r['T_dome_volavg_C']), f0(d['dewpoint_mean_C']), f0(d['RH_at_mean_state_pct'])),
                    '%s / %s / %s / %s' % (f0(fo['T_mean_C']), f0(fo['dewpoint_mean_C']), f0(fo['RH_at_mean_state_pct']), f0(fo['wet_bulb_C'])),
                    '%s / %s / %s' % (f0(t['T_mean_C']), f0(t['dewpoint_mean_C']), f0(t['RH_at_mean_state_pct'])),
                    f0(r['dew_dome_C']), f0(r.get('RH_dome_max_pct'))])
    return md_table(['Case', 'Dome: air (volume mean) / dew point (C) / RH (%)', 'Over the food, lowest 20 mm: air / dew point / RH (%) / wet bulb (C)',
                     'Tall food, 40-70 mm: air / dew point (C) / RH (%)', 'Dome dew point, reviewed definition (C)', 'Highest RH anywhere (%)'], out)


def rows_parts(cases):
    out = []
    for lab, r in cases:
        g = r['glass']
        out.append([lab, '%s / %s / %s' % (f0(g['T_in_mean_C']), f0(g['T_in_max_C']), f0(g['T_in_edge_max_C'])),
                    '%s / %s / %s' % (f0(g['T_out_mean_C']), f0(g['T_out_max_C']), f0(g['T_out_edge_max_C'])),
                    '%s / %s' % (f0(r['T_cart_in_mean_C']), f0(r['T_cart_in_max_C'])), f1(r['T_exhaust_C']),
                    '%s / %s' % (f0(r['T_dish_mean_C']), f0(r['T_dish_max_C'])), f0(r['T_rim_sil_max_C'])])
    return md_table(['Case', 'Glass inside: mean / hottest / edge (C)', 'Glass outside: mean / hottest / edge (C)',
                     'Air entering the cartridge: mean / hottest (C)', 'Exhaust (C)', 'Drip dish: mean / hottest (C)', 'Silicone rim inside, hottest (C)'], out)


def rows_path(cases):
    out = []
    for lab, r in cases:
        washed = (r['fume_glass'] <= 0.1) and (r['jet_to_r_mm'] >= 115.0)
        clear = r['cond_margin_glass_K'] >= 5.0
        out.append([lab, '%s / %s' % (f1(r['p_dome_Pa']), f1(r['p_least_neg_Pa'])), f1(r['capture_pct']), f1(r['short_circuit_pct']),
                    f0(r['jet_to_r_mm']), f3(r['fume_glass']), f2(r['flushing_Ls']),
                    '%s / %s' % (f0(r['cond_margin_glass_K']), f0(r['cond_margin_min_walls_K'])), f3(r['water_must_condense_gs']),
                    ('washed' if washed else 'NOT washed') + ', ' + ('clear' if clear else 'FOGS')])
    return md_table(['Case', 'Dome gauge pressure: mean / least negative point on glass or rim (Pa)', 'Fume captured (%)', 'Short-circuit (%)', 'Air-wash on the glass to r (mm)',
                     'Fume at the glass (exhaust = 1)', 'Dome flushing (L/s)', 'Condensation margin glass / all walls (K)', 'Water that must condense (g/s)',
                     'Glass'], out)


def rows_conv(sel):
    out = []
    for op, s in sel.items():
        for nm in (s['first']['name'] if s['first'] else None, s['int'] if s['int'] != (s['first'] or {}).get('name') else None):
            if not nm:
                continue
            r = s['rec'] if nm == s['int'] else s['first']
            c = r['conv']
            out.append(['`%s`' % nm, c.get('iterations'), f3(c['mass_pct']), f2(r['heat'].get('energy_imbalance_W')), f3(c['scalar_pct']),
                        f2(c.get('dT_exh_last_two_rad_stages_K')), f2(c.get('ds_dome_last_two_rad_stages_pct')),
                        f3(c.get('exh_pk2pk')), f2(r['heat'].get('glass_balance_residual_W'))])
    return md_table(['Interior case', 'Iterations (cumulative)', 'Mass imbalance (%)', 'Energy imbalance (W)', 'Fume imbalance (%)',
                     'Exhaust change over the last radiation stage (K)', 'Dome fume change over the last radiation stage (%)',
                     'Exhaust pk-pk, last 600 it (K)', 'Glass balance residual (W)'], out)


if __name__ == '__main__':
    import gas_int_text
    D = load_data(recollect='--collect' in sys.argv)
    gas_int_text.write(D)
