#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR: case registry and inputs taken from the exterior cases.

An interior case is defined by the exterior case it breathes from (make-up air temperature and water, the gas at the
seat that seeps in, the outer-glass profile, the silicone lip temperature), the flame (pan temperatures, glass h bands)
and the fan speed (warm start from the coupled induction case of that speed).  `inputs(ext, flame)` reads them;
`register(...)` writes the entry to gas_int_cases.json; `command(name)` gives the gas_int.py command line.
"""
import json
import os
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(GAS)
FIX = os.path.join(CFD, 'fix')
for d_ in (GAS, FIX, CFD):
    if d_ not in sys.path:
        sys.path.insert(0, d_)

CASES = os.path.join(GAS, 'cases')
REG = os.path.join(GAS, 'gas_int_cases.json')
BURNER = json.load(open(os.path.join(GAS, 'burner_bc.json')))
PAN = {'M': dict(T_floor=230.0, T_wall=230.0), 'H': dict(T_floor=250.0, T_wall=250.0), 'ind': dict(T_floor=230.0, T_wall=180.0)}
FAN_Q = {'Q3': 3.0, 'Q4': 4.0, 'Q6': 6.0, 'Q8': 8.0}
FAN_SRC = {'Q3': 'fix_cpl_Q3', 'Q4': 'fix_cpl_Q4', 'Q6': 'fix_cpl_Q6', 'Q8': 'fix_cpl_Q6'}


def fan_Q(fan):
    """Flow (L/s of 25 C room air) of a fan key: Q3 / Q4 / Q6 / Q8, or any 'Q2p6' style key (2.6 L/s)."""
    return FAN_Q[fan] if fan in FAN_Q else float(fan[1:].replace('p', '.'))


def fan_src(fan):
    if fan in FAN_SRC:
        return FAN_SRC[fan]
    Q = fan_Q(fan)
    return 'fix_cpl_Q3' if Q < 3.5 else ('fix_cpl_Q4' if Q < 5.0 else 'fix_cpl_Q6')
GEOM_KV = ['step_r=50.0', 'step_dr=9.0', 'variant=step_at_r_50,_wide_cone']
SEAT_PT = (153.0, -75.0)      # the exterior's seat-gas sample point (gas_ext.metrics sf_seep)
Y_ROOM = BURNER['M']['Y_w_room']


def registry():
    return json.load(open(REG)) if os.path.exists(REG) else {}


def seat_gas(ext):
    """Temperature (C) and flame-gas share of the gas outside the seated rim in an exterior case (mean fields)."""
    import gas_ext as GE
    import phpost
    from scipy.interpolate import LinearNDInterpolator
    case = os.path.join(CASES, ext)
    p = GE.base_p()
    c = phpost.Case(case, p, mean=os.path.exists(os.path.join(case, __import__('phfoam').latest_time(case), 'TMean')))
    t = c.t
    P = np.c_[t.c_r * 1e3, t.c_z * 1e3]
    T = float(LinearNDInterpolator(P, c.cell('T') - 273.15)(*SEAT_PT))
    try:
        sf = float(LinearNDInterpolator(P, c.cell('sf'))(*SEAT_PT))
    except Exception:      # noqa: BLE001
        sf = 0.0
    return T, sf


def inputs(ext, flame, fan):
    """Interior inputs from an exterior case (gas/cases/<ext>/metrics.json)."""
    m = json.load(open(os.path.join(CASES, ext, 'metrics.json')))
    Tmu = m['T_makeup_C']
    sw_mu = m.get('sw_makeup_massavg', 0.0)
    T_seat, sf_seat = seat_gas(ext)
    if flame in ('M', 'H'):
        dY = BURNER[flame]['dY_H2O_over_room']
    else:
        dY = 0.0
    Y_mu = Y_ROOM + sw_mu
    Y_seat = Y_ROOM + sf_seat * dY
    w_mu, w_seat = Y_mu / (1 - Y_mu), Y_seat / (1 - Y_seat)
    Q = fan_Q(fan)
    Q_seep = 0.1
    w_in = ((Q - Q_seep) * w_mu + Q_seep * w_seat) / Q
    lip = m['rim']['rim_lip']['T_mean_C']
    return dict(T_makeup=round(Tmu, 3), T_seat_in=round(T_seat, 2), w_in=round(w_in, 6), T_rim_out=round(lip, 2),
                gas_ext=ext, gas_h=flame if flame in ('M', 'H') else '', Q_Ls=Q,
                T_floor=PAN[flame]['T_floor'], T_wall=PAN[flame]['T_wall'],
                _info=dict(w_makeup=w_mu, w_seat=w_seat, sf_seat=sf_seat, sw_makeup=sw_mu,
                           makeup_flamegas_pct=m.get('sf_makeup_pct'), exhaust_drawn_back_pct=m.get('recirc_pct_of_exhaust')))


def register(name, ext, flame, fan, label, init_from=None, extra=None, note=''):
    reg = registry()
    inp = inputs(ext, flame, fan)
    if extra:
        inp.update(extra)
    reg[name] = dict(label=label, ext=ext, flame=flame, fan=fan, init_from=init_from or fan_src(fan),
                     kv={k: v for k, v in inp.items() if not k.startswith('_')}, info=inp['_info'], note=note)
    json.dump(reg, open(REG, 'w'), indent=1, sort_keys=True)
    return reg[name]


def command(name, sched=None):
    e = registry()[name]
    kv = ['%s=%s' % (k, v) for k, v in e['kv'].items()]
    sched = sched or e.get('sched') or []
    return ['nice', '-n', '10', sys.executable, os.path.join(GAS, 'gas_int.py'), name] + GEOM_KV + kv + \
        ['--init-from', e['init_from']] + list(sched)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['inputs', 'show'])
    ap.add_argument('args', nargs='*')
    a = ap.parse_args()
    if a.cmd == 'inputs':
        print(json.dumps(inputs(a.args[0], a.args[1], a.args[2]), indent=1, default=float))
    else:
        for k, v in registry().items():
            print(k, v['label'], v['kv'])
