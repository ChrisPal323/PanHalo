#!/usr/bin/env python3
"""
PanHalo V2 - COUPLED FINAL runs, exterior side (room air above and around the lid).

Reuses the reviewed exterior fix set-up of `ext_fix.py` unchanged (geometry 'drum', seam aimed 30 degrees up,
k-omega SST, buoyant air, no radiation, hydrostatic initial p, flowRateOutletVelocity make-up sink, staged
schedule, metrics).  What this wrapper adds, all in-process (ext_fix.py itself is not edited):

  * glass outer temperature taken from a coupled interior case (kind 'int:<fix case>'): outer surface of the
    iteration-averaged interior glass, T_out = T_in - U (T_in - T_room) t / k, as ext_case.interior_glass_profile;
  * silicone rim top temperature = area mean of the interior rim seal (as the reviewed exterior case);
  * exhaust temperature and flows from the coupled interior case;
  * operating-point overrides of the pan (wall temperature for the 260 C pan, 10 in pan geometry);
  * optional seat-gap sink (leaky-seat case): the 0.75 mm opening between the pan rim and the silicone land,
    which ext_fix draws as part of the 180 C pan wall, becomes a second sink with the interior's rim inflow;
    its mass-averaged inflow temperature is the coupled boundary condition of the interior rim opening.

Cases are defined in final_ext_cases.json (written by final_couple.py).  Every case starts from the captured
pattern of fix_base10 (the strictest start used by the exterior study).  Solvers run under nice.

    python3 final_ext.py run NAME
    python3 final_ext.py post NAME
"""
import argparse
import json
import math
import os
import shutil
import sys
import time
from collections import OrderedDict

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)

import ext_case  # noqa: E402
import ext_fix as X  # noqa: E402
import phcase  # noqa: E402
import phfoam  # noqa: E402
import phgeom  # noqa: E402
import phmesh  # noqa: E402
import phpost  # noqa: E402
import run_case  # noqa: E402

CASES = X.CASES
REG = os.path.join(FIX, 'final_ext_cases.json')
_ORIG_BASE_P = X.base_p
_ORIG_GLASS = X.glass_profile
_ORIG_OUTLINE = X.outline


def registry():
    return json.load(open(REG)) if os.path.exists(REG) else {}


def interior_params(name):
    """Parameters of an interior case.  interior_run.install() is NOT called here: it re-points phgeom.final_derived at
    the interior geometry, which the exterior outline (ext_fix.outline_drum) must not see."""
    import interior_geom as ig
    q = json.load(open(os.path.join(CASES, name, 'params.json')))
    p = ig.params()
    p.update(q)
    return p


def interior_outer_glass(name):
    """(r_mm, T_C) of the outer glass surface of a coupled interior case (iteration-averaged), extended flat to
    r 40 and r 141 (the interior glass patch spans the nut lip to the 10 in fin), as ext_case.interior_glass_profile."""
    q = interior_params(name)
    c = phpost.Case(os.path.join(CASES, name), q, mean=True)
    t = c.t
    g = t.patch_slice('glass')
    Tb = c.lat('T')[g]
    U = phcase.U_ext(q)
    Tout = Tb - U * (Tb - c.Tamb) * (q['t_glass'] * 1e-3 / q['k_glass']) - 273.15
    r = t.f_rc[g] * 1e3
    o = np.argsort(r)
    r, Tout = r[o], Tout[o]
    return [(40.0, float(Tout[0]))] + [(float(a), float(b)) for a, b in zip(r[::4], Tout[::4])] + [(141.0, float(Tout[-1]))]


def install(spec):
    """Point ext_fix at this case's operating point (process-local monkey patches)."""
    p_over = dict(spec.get('p_over') or {})

    def base_p():
        p = _ORIG_BASE_P()
        p.update(p_over)
        return p
    X.base_p = base_p

    def glass_profile(p, kind):
        if isinstance(kind, str) and kind.startswith('int:'):
            return interior_outer_glass(kind[4:])
        return _ORIG_GLASS(p, kind)
    X.glass_profile = glass_profile

    seat = spec.get('seat')

    def outline(p, e):
        loops = _ORIG_OUTLINE(p, e)
        if not seat:
            return loops
        d = phgeom.final_derived(p)
        L = loops[0]
        hit = 0
        for i, (r, z, nm) in enumerate(L):
            if abs(r - d['r_pan_out']) < 1e-6 and abs(z - p['seat_z']) < 1e-6 and nm == 'pan_out':
                L[i] = (r, z, 'seat_gap')          # the segment from here down to the pan rim top = the seat opening
                hit += 1
        if hit != 1:
            raise SystemExit('seat opening not found in the outline (%d)' % hit)
        return loops
    X.outline = outline


def run(name):
    spec = registry()[name]
    install(spec)
    over = dict(spec['e'])
    label = spec.get('label', name)
    e = X.fix_params(over)
    if e.get('init_from') and 'it' not in over:
        e['it'] = 2400
    p = X.base_p()
    case = os.path.join(CASES, name)
    if os.path.isdir(case):
        shutil.rmtree(case)
    os.makedirs(os.path.join(case, 'system'), exist_ok=True)
    t0 = time.time()
    ic = X.make_ic(p, e)
    seat = spec.get('seat')
    geo, msh = os.path.join(case, 'mesh2d.geo'), os.path.join(case, 'mesh2d.msh')
    X.write_geo(p, e, geo, msh)
    phmesh.run_gmsh(geo, os.path.join(case, 'log.gmsh'))
    xy, cells, bedges = phmesh.read_msh2(msh)
    pt = OrderedDict([(n, 'wall') for n in X.WALLS] + [('reveal', 'patch'), ('inlet_gap', 'patch')] +
                     ([('seat_gap', 'patch')] if seat else []) + [(n, 'patch') for n in X.OPEN])
    topo = phmesh.build_wedge(xy, cells, bedges, p['wedge_deg'], case, pt)
    phmesh.save_topo(topo, os.path.join(case, 'mesh2d.npz'))
    os.remove(msh)
    topo = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    info = X.write_case(p, e, case, topo, ic)
    if seat:
        mf = seat['mdot_kgs'] / topo.full
        r0 = mf if e.get('init_from') else 0.0
        ra = phcase.rho_amb(p)
        phfoam.rewrite_boundary(os.path.join(case, '0', 'U'), {'seat_gap': (
            'type flowRateOutletVelocity;\nmassFlowRate table ((0 %.9g) (200 %.9g) (1e9 %.9g));\nrhoOutlet %.6g;\nvalue uniform (0 0 0);'
            % (r0, mf, mf, ra))})
        for fld in ('k', 'omega'):
            phfoam.rewrite_boundary(os.path.join(case, '0', fld), {'seat_gap': 'type zeroGradient;'})
        phfoam.rewrite_boundary(os.path.join(case, '0', 'T'), {'seat_gap': 'type zeroGradient;'})
        phfoam.rewrite_boundary(os.path.join(case, '0', 's'), {'seat_gap': 'type zeroGradient;'})
        info['seat_sink_kgs'] = seat['mdot_kgs']
    if e.get('init_from'):
        info['warm_start'] = X.warm_fields(case, topo, e['init_from'])
    ext_case._schemes(dict(p), case)
    ext_case.write_ctrl(p, case, 50)
    X.foam(['checkMesh'], case, 'log.checkMesh', append=False)
    ok = 'Mesh OK' in open(os.path.join(case, 'log.checkMesh')).read()
    print('[%s] %s: mesh %d cells, checkMesh %s; jet %.2f m/s at %.1f C, sink %.3f g/s%s' %
          (name, label, topo.ncell, 'OK' if ok else 'FAILED', info['V_reveal'], ic['T_exh_C'], ic['mdot_makeup'] * 1e3,
           (', seat sink %.3f g/s' % (seat['mdot_kgs'] * 1e3)) if seat else ''), flush=True)
    ic_store = dict(ic)
    json.dump(dict(name=name, label=label, e=e, ic=ic_store, info=info, spec=spec, src_params='cases/final_Q4/params.json + p_over'),
              open(os.path.join(case, 'ext_setup.json'), 'w'), indent=1)
    if not ok:
        raise SystemExit('[%s] checkMesh failed' % name)
    rx1 = dict(U=0.3, h=0.5, p_rgh=0.3, turb=0.5, rho=0.05)
    stages = [(300, False, rx1), (e['it'] - 300 - e['it_avg'], True, None), (e['it_avg'], True, 'avg')]
    if e.get('init_from'):
        stages = [(e['it'] - e['it_avg'], True, None), (e['it_avg'], True, 'avg')]
    it = 0
    for n_it, so, rx in stages:
        q = dict(p)
        q['second_order'] = so
        if isinstance(rx, dict):
            q['relax'] = rx
        ext_case._schemes(q, case)
        ext_case.write_ctrl(p, case, it + n_it, avg_start=it if rx == 'avg' else None)
        ts = time.time()
        rc = X.foam(['buoyantSimpleFoam'], case, 'log.solver')
        run_case.clean_times(case)
        it += n_it
        if rc != 0:
            raise SystemExit('[%s] solver failed (rc %d)' % (name, rc))
        print('[%s] stage to it=%d done (%.0f s)' % (name, it, time.time() - ts), flush=True)
    m = metrics(name)
    m['wall_time_s'] = time.time() - t0
    json.dump(m, open(os.path.join(case, 'metrics.json'), 'w'), indent=1, sort_keys=True)
    print('[%s] recirculation %.2f %% of the exhaust; exhaust share of make-up %.2f %%; make-up %.2f C (max %.2f C)%s'
          % (name, m['recirc_pct_of_exhaust'], m['makeup_exhaust_fraction_pct'], m['T_makeup_C'], m['T_makeup_max_C'],
             ('; seat inflow %.2f C, exhaust share %.2f %%' % (m['T_seat_C'], m['seat_exhaust_fraction_pct'])) if 'T_seat_C' in m else ''), flush=True)
    return m


def glass_heat(name, p):
    """Convective heat flux from the room air into the glass top (W/m2, + into the glass) and the adjacent air
    temperature, per glass face, plus the room-air heat budget by patch (ext_heat.py method)."""
    case = os.path.join(CASES, name)
    c = phpost.Case(case, p, mean=True)
    t = c.t
    T = c.cell('T')
    Tb = c.lat('T')
    sl = t.patch_slice('glass_top')
    ow = t.owner[sl]
    dn = np.abs((t.c_r[ow] - t.f_rc[sl]) * t.f_nr[sl] + (t.c_z[ow] - t.f_zc[sl]) * t.f_nz[sl])
    q = phpost.kappa_air(Tb[sl]) * (T[ow] - Tb[sl]) / np.maximum(dn, 1e-9)
    r = t.f_rc[sl] * 1e3
    o = np.argsort(r)
    # air temperature 3 mm off the glass (outside the thin conduction layer), along the outward normal
    from scipy.interpolate import LinearNDInterpolator
    f = LinearNDInterpolator(np.c_[t.c_r * 1e3, t.c_z * 1e3], T - 273.15)
    rr, zz = t.f_rc[sl] * 1e3, t.f_zc[sl] * 1e3
    # air temperature 3 mm off the glass along its normal, on whichever side lies in the room-air domain
    Ta_a = f(rr - 3.0 * t.f_nr[sl], zz - 3.0 * t.f_nz[sl])
    Ta_b = f(rr + 3.0 * t.f_nr[sl], zz + 3.0 * t.f_nz[sl])
    Ta3 = Ta_a if np.sum(np.isfinite(Ta_a)) >= np.sum(np.isfinite(Ta_b)) else Ta_b
    prof = [[float(a), float(b), float(cc), float(dd)] for a, b, cc, dd in zip(r[o][::2], q[o][::2], (Tb[sl] - 273.15)[o][::2], Ta3[o][::2])]
    # f_area is the full 360-degree face area (phmesh), so no wedge factor here
    return dict(Q_glass_top_from_air_W=float(np.sum(q * t.f_area[sl])),
                profile_r_q_Tglass_Tair3mm=prof)


def metrics(name):
    spec = registry()[name]
    install(spec)
    m = X.metrics(name)
    p = X.base_p()
    case = os.path.join(CASES, name)
    c = phpost.Case(case, p, mean=True)
    t = c.t
    phi = c.lat('phi')
    Tb = c.lat('T')
    sb = c.lat('s')
    if t.has('seat_gap'):
        sl = t.patch_slice('seat_gap')
        md = float(np.sum(phi[sl])) * t.full
        m['mdot_seat_gs'] = md * 1e3
        m['T_seat_C'] = float(np.sum(phi[sl] * Tb[sl]) / np.sum(phi[sl])) - 273.15
        m['T_seat_max_C'] = float(Tb[sl].max()) - 273.15
        m['seat_exhaust_fraction_pct'] = 100.0 * float(np.sum(phi[sl] * sb[sl]) / np.sum(phi[sl]))
    try:
        import ext_heat          # uses ext_fix.base_p, i.e. the operating point installed above
        m['heat_budget_W'] = ext_heat.budget(name)
    except Exception as ex:      # noqa: BLE001
        m['heat_budget_W'] = 'failed: %s' % ex
    m['glass_heat'] = glass_heat(name, p)
    m['coupling_inputs'] = dict(T_exh_C=spec['e'].get('T_exh'), glass=spec['e'].get('glass'), T_rim_C=spec['e'].get('T_rim'),
                                Q_out_Ls=spec['e'].get('Q_out'), Q_makeup_Ls=spec['e'].get('Q_makeup'), p_over=spec.get('p_over'),
                                seat=spec.get('seat'), src_interior=spec.get('src_interior'))
    m['label'] = spec.get('label', name)
    return m


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['run', 'post'])
    ap.add_argument('names', nargs='+')
    a = ap.parse_args()
    for nm in a.names:
        if a.cmd == 'run':
            run(nm)
        else:
            m = metrics(nm)
            mf = os.path.join(CASES, nm, 'metrics.json')
            if os.path.exists(mf):
                m['wall_time_s'] = json.load(open(mf)).get('wall_time_s')
            json.dump(m, open(mf, 'w'), indent=1, sort_keys=True)
            print(nm, {k: v for k, v in m.items() if not isinstance(v, (dict, list))})
