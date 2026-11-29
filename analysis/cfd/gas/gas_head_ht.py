#!/usr/bin/env python3
"""Gas study, battery part: heat transfer into the grip head (cases gas_hd_*).

The exterior cases (gas_ext.py) ran the drum, neck and head as adiabatic walls with no radiation, so they give the
air temperature round the head but not how strongly that air heats it. This driver re-runs chosen exterior cases
with the P1 r2 head geometry and two changes to the walls:
  * the head (top, light-ring chamfer, side, underside) is held at a fixed temperature T_w;
  * the drum top, its edge and the neck ('cap') are held at their estimated temperature on gas (a skin between the
    hot exhaust in the drum and the pocket air outside: T_cap = T_exh - 0.25 (T_exh - T_pocket), the central value of
    docs/electronics.md B7's f_wall), or left adiabatic (plain lid).
Two runs per operating point at two head temperatures give, face by face, q = h (T_ref - T_w): the heat-transfer
coefficient h and the reference temperature T_ref of the pocket air as the head sees it (the same two-run method the
exterior study used for the outside of the glass). Radiation is not in the solver (as in every exterior case); the
lumped head model of proto/docs/P1_gas_thermal.py adds it.

Nothing else changes: same solver, schemes, meshing rules, burner boundary condition and Robin glass and rim as
gas_ext.py (imported unchanged; its registry file is not edited: these specs live here). Existing cases are not
touched; every case here is new (cases/gas_hd_*). Warm-started from the converged exterior case of the same point.

Run:   nice python3 gas_head_ht.py queue            (all cases, at most 2 solvers on the machine, restart-safe)
       python3 gas_head_ht.py run gas_hd_M4_w60     (one case)
       python3 gas_head_ht.py post [names]          (head heat flux of finished cases -> head_ht.json in each)
       python3 gas_head_ht.py fit                   (h and T_ref per face -> gas_head_ht.json)

Every number is a model estimate (axisymmetric steady RANS, still air), not a measurement.
"""
import json
import os
import subprocess
import sys
import time

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GAS)
import gas_ext as G      # noqa: E402
import phfoam            # noqa: E402
import phpost            # noqa: E402

OUT = os.path.join(GAS, 'gas_head_ht.json')

# P1 r2 head and neck (proto/docs/P1_r2_checks.py, brief 10.3): head dia 80, z 37.0 to 54.6; neck dia 56
P1_GEOM = dict(head_r=40.0, head_bot=37.0, head_top=54.6, head_ch=2.0, neck_r=28.0)

# exhaust temperature and pocket air of the source exterior cases (gas_exterior_cases.json), for the drum-top value
SRC = {
    'M4': dict(src='gas_M_Q4', T_exh=171.9, T_pocket=132.2),
    'M6': dict(src='gas_M_Q6', T_exh=145.1, T_pocket=85.2),
    'H4': dict(src='gas_H_Q4', T_exh=262.6, T_pocket=220.5),
    'I4': dict(src='gas_ind_Q4', T_exh=70.6, T_pocket=47.4),
    'Mp': dict(src='gas_M_plain', T_exh=None, T_pocket=None),
    'Hp': dict(src='gas_H_plain', T_exh=None, T_pocket=None),
    # high flame at High fan was not run by the exterior study: warm-started from its Medium-fan case; the exhaust and
    # pocket values for the drum-top temperature are estimates (exterior formula: about 203 C exhaust; pocket scaled
    # from the medium flame's High/Medium ratio of rises: about 134 C)
    'H6': dict(src='gas_H_Q4', T_exh=203.0, T_pocket=134.0, over=dict(fan='Q6'),
               label='Gas, high flame 3.5 kW, High 6 L/s (not in the exterior study; warm-started from gas_H_Q4)'),
}
F_WALL = 0.25
MACHINE_MAX = 4          # solvers on the whole machine (4 CPUs, shared with the interior study): start a case only below this


def t_cap(key):
    s = SRC[key]
    if s['T_exh'] is None:
        return None
    return s['T_exh'] - F_WALL * (s['T_exh'] - s['T_pocket'])


# case name -> (operating point, head wall temperature C)
CASES_HD = {
    'gas_hd_M4_w60': ('M4', 60.0), 'gas_hd_M4_w100': ('M4', 100.0),
    'gas_hd_M6_w50': ('M6', 50.0), 'gas_hd_M6_w80': ('M6', 80.0),
    'gas_hd_H4_w100': ('H4', 100.0), 'gas_hd_H4_w160': ('H4', 160.0),
    'gas_hd_I4_w40': ('I4', 40.0), 'gas_hd_I4_w60': ('I4', 60.0),
    'gas_hd_Mp_w60': ('Mp', 60.0), 'gas_hd_Mp_w100': ('Mp', 100.0),
    'gas_hd_Hp_w100': ('Hp', 100.0), 'gas_hd_Hp_w160': ('Hp', 160.0),
    'gas_hd_H6_w60': ('H6', 60.0), 'gas_hd_H6_w120': ('H6', 120.0),
}
ORDER = ['gas_hd_M4_w60', 'gas_hd_M4_w100', 'gas_hd_M6_w50', 'gas_hd_M6_w80', 'gas_hd_H4_w100', 'gas_hd_H4_w160',
         'gas_hd_Mp_w60', 'gas_hd_Mp_w100', 'gas_hd_I4_w40', 'gas_hd_I4_w60', 'gas_hd_Hp_w100', 'gas_hd_Hp_w160']
# gas_hd_H6_* are defined but were NOT run for proto/docs/P1_gas_thermal.md: with the battery held at 2.0 A, "High" on a
# high flame delivers about 3.6 L/s, below the 4 L/s point, so the 6 L/s point is not needed. Run them by name if wanted
# (python3 gas_head_ht.py run gas_hd_H6_w60 ...); the fit would then add an H6 point and P1_gas_thermal.py would use it.


_REG0 = G.registry


def specs():
    reg = _REG0()
    out = {}
    for nm, (key, tw) in CASES_HD.items():
        base = dict(reg[SRC[key]['src']])
        sp = {k: v for k, v in base.items() if k not in ('label', 'note')}
        sp.update(P1_GEOM)
        sp.update(SRC[key].get('over', {}))
        sp['init_from'] = SRC[key]['src']
        tc = t_cap(key)
        sp['label'] = '%s; P1 r2 head held at %.0f C, drum top and neck %s' % (
            SRC[key].get('label', base.get('label', key)), tw, 'adiabatic' if tc is None else 'held at %.0f C' % tc)
        out[nm] = sp
    return out


def _registry():
    r = dict(_REG0())
    r.update(specs())
    return r


G.registry = _registry
_WC0 = G.write_case


def _write_case_hd(p, e, case, topo, st, warm):
    info = _WC0(p, e, case, topo, st, warm)
    nm = os.path.basename(case)
    if nm in CASES_HD:
        key, tw = CASES_HD[nm]
        upd = {'head': 'type fixedValue;\nvalue uniform %.6g;' % (tw + 273.15)}
        tc = t_cap(key)
        if tc is not None:
            upd['cap'] = 'type fixedValue;\nvalue uniform %.6g;' % (tc + 273.15)
        phfoam.rewrite_boundary(os.path.join(case, '0', 'T'), upd)
        info['head_wall_C'] = tw
        info['cap_wall_C'] = tc
    return info


G.write_case = _write_case_hd


# ------------------------------------------------------------------------------------------------------------
def post(name):
    """Heat flux from the air into the head and into the drum top, by face group (W, W/m2), from the near-wall
    conduction (the low-Re wall treatment resolves the wall layer: the same method gas_ext.metrics uses)."""
    case = os.path.join(G.CASES, name)
    e = G.case_params(name)
    p = G.base_p()
    mean = os.path.exists(os.path.join(case, phfoam.latest_time(case), 'TMean'))
    c = phpost.Case(case, p, mean=mean)
    t = c.t
    full = t.full
    Tb = c.lat('T')
    T = c.cell('T')
    key, tw = CASES_HD[name]
    res = dict(name=name, key=key, T_wall_head_C=tw, T_wall_cap_C=t_cap(key), fields='iteration-averaged' if mean else 'last')
    for nm in ('head', 'cap'):
        sl = t.patch_slice(nm)
        ow = t.owner[sl]
        dn = np.abs((t.c_r[ow] - t.f_rc[sl]) * t.f_nr[sl] + (t.c_z[ow] - t.f_zc[sl]) * t.f_nz[sl])
        k = phpost.kappa_air(Tb[sl])
        q = k * (T[ow] - Tb[sl]) / np.maximum(dn, 1e-9)      # W/m2, + = air heats the wall
        A = t.f_area[sl]                                     # face areas are already for the full revolution (as gas_ext.metrics uses them)
        nr, nz = t.f_nr[sl], t.f_nz[sl]
        rr, zz = t.f_rc[sl] / G.MM, t.f_zc[sl] / G.MM
        # outward normal of the boundary points into the fluid's opposite? phmesh normals point out of the domain,
        # i.e. into the wall: a head top face has n_z < 0. Group by the wall's own outward direction (-n).
        groups = {}
        if nm == 'head':
            groups['top'] = (-nz > 0.7)
            groups['chamfer'] = (-nz > 0.3) & (-nz <= 0.7)
            groups['side'] = (-nr > 0.7)
            groups['under'] = (-nz < -0.7)
        else:
            groups['neck'] = (np.abs(nr) > 0.7) & (rr < e['neck_r'] + 0.5)
            groups['drum_top'] = (-nz > 0.7)
            groups['edge_and_band'] = ~(groups['neck'] | groups['drum_top'])
        for g, msk in groups.items():
            if not np.any(msk):
                continue
            Q = float(np.sum(q[msk] * A[msk]))
            Ag = float(np.sum(A[msk]))
            res['%s_%s' % (nm, g)] = dict(Q_W=Q, area_m2=Ag, q_Wm2=Q / Ag,
                                          r_range=[float(rr[msk].min()), float(rr[msk].max())],
                                          z_range=[float(zz[msk].min()), float(zz[msk].max())])
        res[nm + '_total_W'] = float(np.sum(q * A))
    # air beside the head (as gas_ext.metrics' zones), for the record
    r, z = t.c_r / G.MM, t.c_z / G.MM
    Tc = T - 273.15
    hr, ht, hb = e['head_r'], e['head_top'], e['head_bot']

    def zone(mask):
        vol = t.c_vol[mask]
        return float(np.sum(Tc[mask] * vol) / np.sum(vol)) if np.any(mask) else None
    res['air_above_0_10'] = zone((r < hr) & (z > ht) & (z < ht + 10))
    res['air_beside_0_10'] = zone((r > hr) & (r < hr + 10) & (z > hb) & (z < ht))
    res['air_under_head'] = zone((r > e['neck_r']) & (r < hr) & (z > e['puck_top']) & (z < hb))
    try:
        m = json.load(open(os.path.join(case, 'metrics.json')))
        res['makeup_T_C'] = m.get('T_makeup_C', m.get('makeup_T_C'))
        res['T_exh_C'] = m.get('T_exh_C')
        res['recirc_pct'] = m.get('recirc_pct_of_exhaust')
        res['heat_balance_W'] = m.get('heat_budget_W', {}).get('balance_W')
    except Exception:      # noqa: BLE001
        pass
    json.dump(res, open(os.path.join(case, 'head_ht.json'), 'w'), indent=1)
    return res


def fit():
    """h and T_ref per face group from the two head temperatures of each operating point."""
    pairs = {}
    for nm, (key, tw) in CASES_HD.items():
        fn = os.path.join(G.CASES, nm, 'head_ht.json')
        if os.path.exists(fn):
            pairs.setdefault(key, []).append(json.load(open(fn)))
    out = dict(note='q = h (T_ref - T_w) per face group, from two runs with the head held at two temperatures; '
                    'convection only (radiation not in the solver). Model estimates, not measurements.',
               geometry=P1_GEOM, f_wall=F_WALL, points={})
    for key, L in sorted(pairs.items()):
        if len(L) < 2:
            continue
        L = sorted(L, key=lambda d: d['T_wall_head_C'])
        a, b = L[0], L[-1]
        pt = dict(src=SRC[key]['src'], T_cap_C=a['T_wall_cap_C'], T_w=[a['T_wall_head_C'], b['T_wall_head_C']],
                  makeup_T_C=[a.get('makeup_T_C'), b.get('makeup_T_C')], T_exh_C=a.get('T_exh_C'),
                  air_above=[a['air_above_0_10'], b['air_above_0_10']], air_beside=[a['air_beside_0_10'], b['air_beside_0_10']],
                  air_under=[a['air_under_head'], b['air_under_head']], faces={})
        for g in ('top', 'chamfer', 'side', 'under'):
            k = 'head_' + g
            if k not in a or k not in b:
                continue
            qa, qb = a[k]['q_Wm2'], b[k]['q_Wm2']
            h = (qa - qb) / (b['T_wall_head_C'] - a['T_wall_head_C'])
            Tref = a['T_wall_head_C'] + qa / h if abs(h) > 1e-9 else float('nan')
            pt['faces'][g] = dict(h_Wm2K=h, T_ref_C=Tref, area_m2=a[k]['area_m2'], q_Wm2=[qa, qb], Q_W=[a[k]['Q_W'], b[k]['Q_W']])
        for g in ('drum_top', 'neck', 'edge_and_band'):
            k = 'cap_' + g
            if k in a:
                pt['cap_' + g + '_Q_W'] = [a[k]['Q_W'], b[k]['Q_W']]
        out['points'][key] = pt
    json.dump(out, open(OUT, 'w'), indent=1)
    for key, pt in out['points'].items():
        print(key, pt['src'], 'cap %s C' % (None if pt['T_cap_C'] is None else round(pt['T_cap_C'], 1)),
              'make-up', [None if x is None else round(x, 1) for x in pt['makeup_T_C']])
        for g, f in pt['faces'].items():
            print('   %-8s h %5.1f W/m2K  T_ref %6.1f C  area %.2e m2  q %s W/m2' % (g, f['h_Wm2K'], f['T_ref_C'], f['area_m2'],
                                                                                 [round(x) for x in f['q_Wm2']]))
    return out


def n_solvers():
    r = subprocess.run(['pgrep', '-c', '-f', 'buoyantSimpleFoam'], stdout=subprocess.PIPE, text=True)
    try:
        return int(r.stdout.strip() or 0)
    except ValueError:
        return 0


def done(nm):
    return os.path.exists(os.path.join(G.CASES, nm, 'head_ht.json'))


def running_here():
    r = subprocess.run(['pgrep', '-af', 'gas_head_ht.py run '], stdout=subprocess.PIPE, text=True)
    out = set()
    for line in r.stdout.splitlines():
        parts = line.split()
        if 'run' in parts:
            out.update(parts[parts.index('run') + 1:])
    return out


def queue(names, jobs=2):
    procs = {}
    busy = running_here()
    pend = [n for n in names if not done(n) and n not in busy]
    # cases already running (started by an earlier queue) count against this job's two solvers
    while busy & set(n for n in names):
        if len(busy) < jobs:
            break
        time.sleep(30)
        busy = running_here()
    while pend or procs:
        for nm, pr in list(procs.items()):
            if pr.poll() is not None:
                del procs[nm]
                print(time.strftime('%H:%M:%S'), 'finished', nm, 'rc', pr.returncode, flush=True)
        while pend and len(procs) + len(running_here() - set(procs)) < jobs and n_solvers() < MACHINE_MAX:
            nm = pend.pop(0)
            log = open(os.path.join(G.CASES, nm + '.run.log'), 'w')
            procs[nm] = subprocess.Popen(['nice', '-n', '10', sys.executable, os.path.abspath(__file__), 'run', nm],
                                         stdout=log, stderr=subprocess.STDOUT)
            print(time.strftime('%H:%M:%S'), 'started', nm, flush=True)
            time.sleep(20)
        time.sleep(30)
    fit()


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'fit'
    args = sys.argv[2:]
    if cmd == 'run':
        for nm in args:
            G.run(nm)
            post(nm)
    elif cmd == 'post':
        for nm in (args or [n for n in ORDER if os.path.exists(os.path.join(G.CASES, n, 'metrics.json'))]):
            post(nm)
        fit()
    elif cmd == 'queue':
        queue(args or ORDER)
    elif cmd == 'fit':
        fit()
    else:
        raise SystemExit(__doc__)
