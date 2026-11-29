#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: the exterior runs that close the coupling (cases gas/cases/gas_cx_*).

Runs gas_ext.py unchanged (same mesh, physics, schedule, metrics) from its own registry, gas_int_ext_cases.json, so
the exterior study's registry and cases stay untouched.  Two process-local additions, both off unless set:

  glass_ref   interior case (gas_i*) whose outer glass is the reference of the glass Robin condition, in place of
              the coupled induction interior: the outer glass temperature T_o,int(r), the heat it delivers outward
              through the glass q_int(r) and its make-up temperature T_mu,int replace T_o,ind, 12 (T_o,ind - 25) and
              T_mu,ind in gas_ext.robin_coeffs (U_in = 35 and U_mu = 25 W/m2K stay the response to a deviation);
  T_rim_back  temperature behind the silicone lip (the interior's rim seal mean) in place of the induction estimate.

The exhaust temperature is fixed to the interior's (key T_exh, already in gas_ext).  Everything else, including the
exhaust water (the food's 0.3 g/s plus the water drawn in), is gas_ext.py.

    python3 gas_int_ext.py run NAME
    python3 gas_int_ext.py post NAME
    python3 gas_int_ext.py add NAME --like SRC [key=value ...]     # register a case like an exterior-study case
"""
import argparse
import copy
import json
import os
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
if GAS not in sys.path:
    sys.path.insert(0, GAS)
import gas_ext as GE     # noqa: E402

REG = os.path.join(GAS, 'gas_int_ext_cases.json')
SRC_REG = os.path.join(GAS, 'gas_cases.json')
GE.REG = REG
GE.GDEF.update(glass_ref='', T_rim_back=None)
# 8 L/s option: the induction references of High stand in for the first guess only (glass_ref replaces them)
GE.FAN.setdefault('Q8', dict(Q_out=8.0, Q_makeup=7.9, T_exh_ind=55.0, T_mu_ind=29.5, T_rim_ind=105.0, glass_src='fix_cpl_Q6'))


class _FanDict(dict):
    """Fan keys such as 'Q2p6' (2.6 L/s out, 2.5 L/s in): induction references of the nearest speed, first guess only."""

    def __missing__(self, k):
        if k.startswith('Q') and 'p' in k:
            Q = float(k[1:].replace('p', '.'))
            base = dict(self['Q3'] if Q < 3.5 else (self['Q4'] if Q < 5.0 else self['Q6']))
            base.update(Q_out=Q, Q_makeup=round(Q - 0.1, 6))
            self[k] = base
            return base
        raise KeyError(k)


GE.FAN = _FanDict(GE.FAN)

_REF = {}


def int_ref(name):
    if name not in _REF:
        m = json.load(open(os.path.join(GE.CASES, name, 'metrics.json')))
        pr = np.array(m['gas']['glass_profile_outer'], float)
        _REF[name] = dict(r=pr[:, 0], To=pr[:, 1], q=pr[:, 2], T_mu=float(m['gas_params']['T_makeup']),
                          T_rim=float(m['gas']['rim_seal']['T_mean_C']), T_exh=float(m['T_exhaust_massavg_C']))
    return _REF[name]


_rc = GE.robin_coeffs


def robin_coeffs(p, e, topo, nm, Tface_C, st):
    if nm == 'glass_top' and e.get('glass_ref'):
        ref = int_ref(e['glass_ref'])
        sl = topo.patch_slice(nm)
        r = topo.f_rc[sl] / GE.MM
        T = np.asarray(Tface_C, float)
        To_ref = np.interp(r, ref['r'], ref['To'])
        q_ref = np.interp(r, ref['r'], ref['q'])
        hr = GE.h_rad(T, e['eps_glass'])
        dmu = st['T_mu_C'] - ref['T_mu']
        H = e['U_in'] + hr
        Taeff = (hr * GE.T_ROOM + q_ref + e['U_in'] * To_ref + e['U_mu'] * dmu) / H
        return H, H * (Taeff - GE.T_ROOM), Taeff
    if nm == 'rim_lip' and e.get('T_rim_back') is not None:
        T = np.asarray(Tface_C, float)
        hr = GE.h_rad(T, e['eps_sil'])
        H = e['U_lip'] + hr
        Taeff = (e['U_lip'] * float(e['T_rim_back']) + hr * GE.T_ROOM) / H
        return H, H * (Taeff - GE.T_ROOM), Taeff
    return _rc(p, e, topo, nm, Tface_C, st)


GE.robin_coeffs = robin_coeffs


def registry():
    return json.load(open(REG)) if os.path.exists(REG) else {}


def add(name, like, over):
    """Register NAME as a copy of an exterior-study case (gas_cases.json) or of one of ours, with overrides."""
    src = json.load(open(SRC_REG))
    reg = registry()
    base = copy.deepcopy(reg[like] if like in reg else src[like])
    base.pop('note', None)
    base.update(over)
    reg[name] = base
    json.dump(reg, open(REG, 'w'), indent=1, sort_keys=True)
    return base


def couple_spec(int_name, like, init_from, label, fan=None):
    """Exterior registry entry that takes an interior case's exhaust, glass and rim as inputs."""
    ref = int_ref(int_name)
    over = dict(label=label, glass_ref=int_name, T_exh=round(ref['T_exh'], 3), T_rim_back=round(ref['T_rim'], 3),
                init_from=init_from)
    if fan:
        over['fan'] = fan
    return over


def parse_kv(items):
    out = {}
    for it in items:
        k, v = it.split('=', 1)
        try:
            out[k] = json.loads(v)
        except ValueError:
            out[k] = v
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['run', 'post', 'add', 'couple'])
    ap.add_argument('name')
    ap.add_argument('kv', nargs='*')
    ap.add_argument('--like', default=None)
    ap.add_argument('--int', dest='int_name', default=None)
    ap.add_argument('--init-from', default=None)
    ap.add_argument('--label', default=None)
    ap.add_argument('--fan', default=None)
    a = ap.parse_args()
    if a.cmd == 'run':
        print('# python3 gas_int_ext.py run %s   (registry %s)' % (a.name, os.path.basename(REG)), flush=True)
        GE.run(a.name)
    elif a.cmd == 'post':
        m = GE.metrics(a.name)
        old = os.path.join(GE.CASES, a.name, 'metrics.json')
        if os.path.exists(old):
            m['wall_time_s'] = json.load(open(old)).get('wall_time_s')
        json.dump(m, open(old, 'w'), indent=1, sort_keys=True, default=float)
        print('[%s] post: make-up %.1f C' % (a.name, m['T_makeup_C']))
    elif a.cmd == 'add':
        print(json.dumps(add(a.name, a.like, parse_kv(a.kv)), indent=1))
    elif a.cmd == 'couple':
        sp = couple_spec(a.int_name, a.like, a.init_from, a.label or a.name, a.fan)
        sp.update(parse_kv(a.kv))
        print(json.dumps(add(a.name, a.like, sp), indent=1))
