#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: table helpers and case selection for the report (gas_int_report.py).
"""
import json
import os

GAS = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(GAS, 'cases')

FLAME = {'M': 'medium flame 1.8 kW', 'H': 'high flame 3.5 kW', 'ind': 'induction'}
FANN = {'Q3': 'Low 3 L/s', 'Q4': 'Medium 4 L/s', 'Q6': 'High 6 L/s', 'Q8': '8 L/s (option)'}
OPS = ['M_Q3', 'M_Q4', 'M_Q6', 'Mv_Q3', 'Mv_Q4', 'Mv_Q6', 'H_Q3', 'H_Q4', 'H_Q6', 'Hv_Q3', 'Hv_Q4', 'Hv_Q6']
OPTION_OPS = ['M_Q8', 'Mv_Q8']
IND = {'Q3': 'fix_cpl_Q3', 'Q4': 'fix_cpl_Q4', 'Q6': 'fix_cpl_Q6'}


def op_label(op, short=False):
    f = op.split('_')[0]
    fan = op.split('_')[1]
    vis = f.endswith('v')
    fl = f[0]
    if short:
        return '%s, %s, %s' % ({'M': 'gas medium', 'H': 'gas high'}[fl], 'visor' if vis else 'V2', FANN[fan].split(' ')[0])
    return 'Gas, %s, %s, %s' % (FLAME[fl], 'visor intake (d2b)' if vis else 'V2 exterior', FANN[fan])


def done(nm, key):
    f = os.path.join(CASES, nm, 'metrics.json')
    if not os.path.exists(f):
        return False
    return key in json.load(open(f))


def skipped(nm):
    return os.path.exists(os.path.join(CASES, '_gas_int_skipped', nm))


def final_interior(op):
    """The last interior pass of an operating point (c2 if it ran, else the first pass)."""
    if done('gas_i%s_c2' % op, 'gas'):
        return 'gas_i%s_c2' % op
    if done('gas_i%s' % op, 'gas'):
        return 'gas_i%s' % op
    return None


def coupled_exterior(op):
    """The exterior run with the last interior's outputs (c2 check if it exists, else c1)."""
    for nm in ('gas_cx_%s_c2' % op, 'gas_cx_%s_c1' % op):
        if done(nm, 'T_makeup_C'):
            return nm
    return None


def f0(x):
    return '-' if x is None else '%.0f' % x


def f1(x):
    return '-' if x is None else '%.1f' % x


def f2(x):
    return '-' if x is None else '%.2f' % x


def f3(x):
    return '-' if x is None else '%.3f' % x


def md_table(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join(['---'] * len(head)) + ' |']
    for r in rows:
        out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    return '\n'.join(out)
