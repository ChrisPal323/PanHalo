#!/usr/bin/env python3
"""
PanHalo V2 - run one axisymmetric dome-interior CFD case end to end.

    python3 run_case.py NAME [key=value ...] [options]

    NAME          case directory name under cases/
    key=value     any parameter of phgeom.DEFAULTS (Q_Ls=7.5 slot_h=3 scheme=R lift=2 T_floor=260 ...)

Steps: mesh (gmsh -> wedge polyMesh) -> checkMesh -> case files -> staged steady solve
(first-order start, second-order, explicit surface-to-surface radiation updates) ->
metrics.json -> figures in figs/.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import phcase
import phfoam
import phgeom
import phmesh
import phpost
import phrad

FIX = os.path.join(HERE, 'tools', 'of1912fix')
CASES = os.path.join(HERE, 'cases')
FIGS = os.path.join(HERE, 'figs')
VF_CACHE = os.path.join(HERE, 'cases', '_viewfactors')


def foam_env():
    env = dict(os.environ)
    env['WM_PROJECT'] = 'OpenFOAM'
    env['WM_PROJECT_DIR'] = '/usr/share/openfoam'
    env['WM_PROJECT_VERSION'] = 'v1912'
    env['FOAM_SIGFPE'] = '1'
    env.pop('PWD', None)
    env['LD_LIBRARY_PATH'] = os.pathsep.join([os.path.join(FIX, 'lib'), '/usr/lib/openmpi-system', '/usr/lib',
                                              env.get('LD_LIBRARY_PATH', '')])
    return env


def foam(cmd, case, log, append=True):
    exe = os.path.join(FIX, 'bin', cmd[0])
    if not os.path.exists(exe):
        exe = cmd[0]
    with open(os.path.join(case, log), 'a' if append else 'w') as fh:
        r = subprocess.run([exe] + cmd[1:], cwd=case, env=foam_env(), stdout=fh, stderr=subprocess.STDOUT)
    return r.returncode


def clean_times(case, keep_last=1):
    ts = [t for t in phfoam.time_dirs(case) if float(t) != 0.0]
    for t in ts[:-keep_last] if keep_last else ts:
        shutil.rmtree(os.path.join(case, t))


def parse_kv(items):
    out = {}
    for it in items:
        k, v = it.split('=', 1)
        if k not in phgeom.DEFAULTS:
            raise SystemExit('unknown parameter %s' % k)
        d = phgeom.DEFAULTS[k]
        if isinstance(d, bool):
            out[k] = v.lower() in ('1', 'true', 'yes', 'on')
        elif isinstance(d, int):
            out[k] = int(v)
        elif isinstance(d, float):
            out[k] = float(v)
        elif isinstance(d, dict):
            out[k] = json.loads(v)
        elif d is None:
            out[k] = None if v.lower() == 'none' else float(v)
        else:
            out[k] = v
    return out


# parameters that do not change the mesh (a case differing only in these can be warm-started)
NON_MESH_KEYS = {'Q_Ls', 'T_floor', 'T_wall', 'T_amb', 'T_makeup', 'h_ext', 'k_glass', 'eps_pan', 'eps_glass', 'eps_ss',
                 'eps_cart', 'Sc', 'Sct', 'water_gs', 'RH_amb', 'ramp_iters', 'second_order', 'relax',
                 'seep_mode', 'seep_Ls', 'U_rim', 'vf_ng', 'vf_nphi'}


def warm_start(src_name, case, p):
    """Continuation: copy the converged fields of case `src_name` (same mesh) and re-impose the
    operating-point boundary conditions of p (exhaust flow, pan temperatures, fume flux)."""
    src = os.path.join(CASES, src_name)
    ps = json.load(open(os.path.join(src, 'params.json')))

    def norm(v):
        return json.loads(json.dumps(v))           # tuples -> lists, as stored in params.json
    # keys added to DEFAULTS after the source case was written take their default value
    diff = [k for k in p if k not in NON_MESH_KEYS and norm(ps.get(k, phgeom.DEFAULTS.get(k))) != norm(p[k])]
    if diff:
        raise SystemExit('cannot warm-start from %s: mesh parameters differ (%s)' % (src_name, diff))
    os.makedirs(case)
    for f in ('constant', 'system'):
        shutil.copytree(os.path.join(src, f), os.path.join(case, f))
    for f in ('mesh2d.npz', 'mesh2d.geo', 'log.checkMesh', 'log.gmsh', 'rad_state.npz', 'qrExt.master'):
        if os.path.exists(os.path.join(src, f)):
            shutil.copy(os.path.join(src, f), os.path.join(case, f))
    td = phfoam.latest_time(src)
    shutil.copytree(os.path.join(src, td), os.path.join(case, td))
    for f in ('uniform',):
        shutil.rmtree(os.path.join(case, td, f), ignore_errors=True)
    for f in os.listdir(os.path.join(case, td)):
        if f.endswith('Mean'):
            os.remove(os.path.join(case, td, f))
    topo = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    # generate the 0/ files for the new operating point and transplant the changed patch BCs
    tmp = os.path.join(case, '_bc_tmp')
    phcase.write_fields(p, tmp, topo, time_dir='0')
    trans = [('U', ['outlet']), ('s', ['pan_floor']), ('T', ['pan_floor', 'pan_wall', 'pan_rim'])]
    if phgeom.is_final(p):
        # final geometry: the rim opening may switch between fixed seepage and an open gap
        trans = [('U', ['outlet', 'rim_inlet']), ('s', ['pan_floor', 'rim_inlet']), ('T', ['pan_floor', 'pan_wall', 'pan_rim', 'rim_inlet', 'makeup_inlet']),
                 ('p_rgh', ['rim_inlet']), ('k', ['rim_inlet']), ('omega', ['rim_inlet'])]
    for fld, patches in trans:
        F = phfoam.Field(os.path.join(tmp, '0', fld))
        bodies = {nm: F.bdict[nm].strip().strip('{}') for nm in patches if nm in F.bdict}
        phfoam.rewrite_boundary(os.path.join(case, td, fld), bodies)
    shutil.rmtree(tmp)
    with open(os.path.join(case, 'warm_start.txt'), 'w') as fh:
        fh.write('initial fields copied from %s at iteration %s; operating-point BCs re-imposed\n' % (src_name, td))
    print('[%s] warm start from %s (iteration %s)' % (os.path.basename(case), src_name, td), flush=True)


def initial_wall_T(p, topo):
    """First guess of wall temperatures (K) for the first radiation solve."""
    T = np.full(topo.n_lat, np.nan)
    guess = {'pan_floor': p['T_floor'], 'pan_wall': p['T_wall'], 'pan_rim': p['T_wall'], 'glass': 70.0,
             'glass_edge': 90.0, 'hole_edge': 40.0, 'seal': 70.0, 'basket_ann': 40.0, 'flange_top': 45.0,
             'flange_tip': 60.0, 'flange_bottom': 60.0, 'basket_out': 90.0, 'band': 90.0, 'cart_rim': 70.0,
             'tray_top': 100.0, 'tray_bottom': 100.0, 'rim_inlet': p['T_amb'], 'airwash_inlet': p['T_amb'],
             'outlet': 70.0,
             'rim_seal': 110.0, 'nut': 35.0, 'hub': 30.0, 'cap': 35.0, 'tray': 120.0, 'cart_wall': 70.0,
             'makeup_inlet': p['T_amb']}
    for nm in topo.patch_order:
        if nm in guess:
            T[topo.patch_slice(nm)] = guess[nm] + 273.15
    return T


def radiation_update(case, p, topo, rad, relax, time_dir=None, first=False):
    """Recompute the radiative exchange from the current wall temperatures and write it into the
    latest time directory: field qrExt and the linearised wall boundary conditions of T."""
    td = time_dir or phfoam.latest_time(case)
    state = os.path.join(case, 'rad_state.npz')
    if first:
        Tf = initial_wall_T(p, topo)
        q_old = None
    else:
        c = phpost.Case(case, p, td)
        Tf = c.lat('T')
        Tf[topo.patch_slice('outlet')] = np.maximum(Tf[topo.patch_slice('outlet')], 250.0)
        q_old = np.load(state)['q_abs'] if os.path.exists(state) else None
    res = rad.solve(Tf)
    q = res['q_face']
    if q_old is not None:
        q = relax * q + (1.0 - relax) * q_old
    np.savez_compressed(state, q_abs=q, T_lin=Tf)
    Ta = p['T_amb'] + 273.15
    qr_by, bodies = {}, {}
    for nm in topo.patch_order:
        if nm in ('front', 'back'):
            continue
        sl = topo.patch_slice(nm)
        lossy = phcase.lossy_walls(p)
        if nm in lossy or nm in phcase.adiabatic_rad(p):
            eps = p[phrad.EPS_KEY[nm]]
            h_r = 4.0 * eps * phrad.SIGMA * Tf[sl] ** 3
            qr_by[nm] = q[sl] + h_r * (Tf[sl] - Ta)
            U = lossy.get(nm, 0.0)
            bodies[nm] = phcase.rad_wall_bc(p, U, h_r, Tf[sl], True)
        else:
            qr_by[nm] = q[sl]
    phcase.write_qr(case, topo, qr_by, td)
    phfoam.rewrite_boundary(os.path.join(case, td, 'T'), bodies)
    g = topo.patch_slice('glass')
    info = dict(Q_glass_abs_W=float(np.sum(q[g] * topo.f_area[g])),
                Q_glass_abs_unrelaxed_W=res['Q_patch'].get('glass', 0.0),
                Q_cart_face_abs_W=res['Q_patch'].get('outlet', 0.0),
                balance_W=res['balance'],
                dq_max=float(np.max(np.abs(q - q_old))) if q_old is not None else float('nan'),
                dq_glass_rms=float(np.sqrt(np.mean((q[g] - q_old[g]) ** 2))) if q_old is not None else float('nan'))
    return info, res


def quick_monitors(case, p):
    c = phpost.Case(case, p)
    t = c.t
    phi = c.lat('phi')
    Tb = c.lat('T')
    o, g = t.patch_slice('outlet'), t.patch_slice('glass')
    out = dict(T_cart=float(np.sum(Tb[o] * phi[o]) / np.sum(phi[o])) - 273.15,
               T_glass=float(np.sum(Tb[g] * t.f_area[g]) / np.sum(t.f_area[g])) - 273.15,
               Q_rim=-float(np.sum(phi[t.patch_slice('rim_inlet')])) * t.full / c.rho_amb * 1e3)
    for nm in ('airwash_inlet', 'makeup_inlet'):
        if t.has(nm):
            out['Q_aw'] = -float(np.sum(phi[t.patch_slice(nm)])) * t.full / c.rho_amb * 1e3
    return out


def run(name, over, a):
    case = os.path.join(CASES, name)
    if a.post_only:
        p = phgeom.params(**json.load(open(os.path.join(case, 'params.json'))))
    else:
        p = phgeom.params(**over)
    t0 = time.time()
    if a.fresh and os.path.isdir(case):
        shutil.rmtree(case)
    if a.init_from and not os.path.exists(os.path.join(case, 'mesh2d.npz')):
        warm_start(a.init_from, case, p)
    new = not os.path.exists(os.path.join(case, 'mesh2d.npz'))
    if new:
        topo = phmesh.make_mesh(p, case)
        phcase.write_constant(p, case)
        phcase.write_fields(p, case, topo)
        phcase.write_system(p, case, topo, end_time=50)
        rc = foam(['checkMesh'], case, 'log.checkMesh', append=False)
        ok = 'Mesh OK' in open(os.path.join(case, 'log.checkMesh')).read()
        print('[%s] mesh: %d cells, checkMesh %s' % (name, topo.ncell, 'OK' if ok else 'FAILED'), flush=True)
        if not ok:
            raise SystemExit('checkMesh failed')
    else:
        topo = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    with open(os.path.join(case, 'params.json'), 'w') as fh:
        json.dump(p, fh, indent=1, sort_keys=True)

    rad = None
    hist = []
    if p['radiation']:
        rad = phrad.RadModel(p, topo, cache_dir=VF_CACHE, verbose=True)
        print('[%s] radiation: %d ring elements, raw view-factor row sums %.4f..%.4f, reciprocity err %.2e'
              % (name, rad.el.n, rad.quality['rowsum_min'], rad.quality['rowsum_max'], rad.quality['recip_err']), flush=True)
        if new:
            info, _ = radiation_update(case, p, topo, rad, 1.0, time_dir='0', first=True)
            print('[%s] initial radiation guess: glass absorbs %.1f W' % (name, info['Q_glass_abs_W']), flush=True)

    def stage(n_it, second_order, relax=None, label='', avg=False):
        td = phfoam.latest_time(case)
        end = int(round(float(td))) + n_it
        q = dict(p)
        q['second_order'] = second_order
        if relax:
            q['relax'] = relax
        # avg: fieldAverage accumulates iteration-averaged fields over this stage (steady RANS of a
        # buoyant enclosure flow does not settle to a fixed point; the mean is the reported result)
        phcase.write_system(q, case, topo, end_time=end, write_interval=None,
                            start_avg=int(round(float(td))) if avg else None)
        if not os.path.exists(os.path.join(case, td, 'qrExt')):
            shutil.copy(os.path.join(case, 'qrExt.master'), os.path.join(case, td, 'qrExt'))
        if avg:
            for f in os.listdir(os.path.join(case, td)):
                if f.endswith('Mean'):
                    os.remove(os.path.join(case, td, f))
        ts = time.time()
        rc = foam(['buoyantSimpleFoam'], case, 'log.solver')
        clean_times(case)
        _td = phfoam.latest_time(case)
        if os.path.exists(os.path.join(case, 'qrExt.master')) and not os.path.exists(os.path.join(case, _td, 'qrExt')):
            shutil.copy(os.path.join(case, 'qrExt.master'), os.path.join(case, _td, 'qrExt'))
        if rc != 0:
            tail = subprocess.run(['tail', '-25', os.path.join(case, 'log.solver')], capture_output=True, text=True).stdout
            raise SystemExit('[%s] solver failed in stage %s (rc=%d)\n%s' % (name, label, rc, tail))
        mon = quick_monitors(case, p)
        mon.update(stage=label, iters=end, wall_s=time.time() - ts)
        hist.append(mon)
        print('[%s] %-10s it=%5d  T_cart=%.2f C  T_glass=%.2f C  Q_aw=%.3f  Q_rim=%.3f L/s  (%.0f s)'
              % (name, label, end, mon['T_cart'], mon['T_glass'], mon.get('Q_aw', 0.0), mon['Q_rim'], mon['wall_s']), flush=True)
        return mon

    rad_hist = []
    if a.post_only:
        mf = os.path.join(case, 'metrics.json')
        old = json.load(open(mf)) if os.path.exists(mf) else {}
        hist[:] = old.get('stage_history', [])
        rad_hist = old.get('radiation_history', [])
        a.it_final = int(old.get('fields', 'x 600').split('final ')[-1].split(' ')[0]) if old.get('fields', '').startswith('iteration') else a.it_final
    elif a.avg_only:
        mf = os.path.join(case, 'metrics.json')
        old = json.load(open(mf)) if os.path.exists(mf) else {}
        hist[:] = old.get('stage_history', [])
        rad_hist = old.get('radiation_history', [])
        stage(a.it_final, True, label='final-avg', avg=True)
    else:
        if new or a.restart_from_zero:
            stage(a.it_start, False, relax=dict(U=0.3, h=0.5, p_rgh=0.3, turb=0.5, rho=0.05), label='start-1st')
        stage(a.it_main, True, label='2nd-order')
        if rad is not None:
            for k in range(a.n_rad):
                info, _ = radiation_update(case, p, topo, rad, a.rad_relax)
                rad_hist.append(info)
                print('[%s] radiation update %d: glass absorbs %.1f W (unrelaxed %.1f), max dq %.1f W/m2, enclosure balance %.2e W'
                      % (name, k + 1, info['Q_glass_abs_W'], info['Q_glass_abs_unrelaxed_W'], info['dq_max'], info['balance_W']), flush=True)
                stage(a.it_rad, True, label='rad-%d' % (k + 1))
        stage(a.it_final, True, label='final-avg', avg=True)

    td = phfoam.latest_time(case)
    has_mean = os.path.exists(os.path.join(case, td, 'TMean'))
    if phgeom.is_final(p):
        import finalpost
        return finalpost.finish_case(name, case, p, a, hist, rad_hist, rad, t0)
    m = phpost.metrics(case, p, mean=has_mean)
    m['fields'] = 'iteration-averaged over the final %d iterations' % a.it_final if has_mean else 'last iteration'
    snap = phpost.metrics(case, p, mean=False)
    m['snapshot_last_iteration'] = {k: snap[k] for k in ('T_cart_massavg_C', 'T_glass_areaavg_C', 'T_glass_max_C',
                                                         'p_dome_volavg_Pa', 'Q_aw_Ls', 'Q_rim_Ls', 'capture_pct',
                                                         's_glass_areaavg', 'energy_imbalance_pct') if k in snap}
    m['name'] = name
    m['params'] = {k: p[k] for k in ('scheme', 'Q_Ls', 'slot_h', 'lift', 'T_floor', 'T_wall', 'refine', 'radiation', 'laminar')}
    m['stage_history'] = hist
    m['radiation_history'] = rad_hist
    if rad is not None:
        m['viewfactor_quality'] = rad.quality
    arr = phpost.parse_log(os.path.join(case, 'log.solver'))
    nlast = min(200, len(arr['time']))
    m['residuals_final'] = {k: float(v[-1]) for k, v in arr.items() if k not in ('time',) and len(v)}
    m['residuals_max_last200'] = {k: float(np.nanmax(v[-nlast:])) for k, v in arr.items() if k not in ('time',) and len(v)}
    for mon, key, col, off in (('mon_outlet', 'T_cart', 1, 273.15), ('mon_glass', 'T_glass', 1, 273.15)):
        cols, dat = phpost.read_monitor(case, mon)
        if dat is not None and len(dat) > 10:
            last = dat[dat[:, 0] > dat[-1, 0] - a.it_final]
            m['monitor_%s_last_mean_C' % key] = float(last[:, col].mean() - off)
            m['monitor_%s_last_pk2pk_K' % key] = float(last[:, col].max() - last[:, col].min())
    m['wall_time_s'] = time.time() - t0
    with open(os.path.join(case, 'metrics.json'), 'w') as fh:
        json.dump(m, fh, indent=1, sort_keys=True)
    print('[%s] done in %.0f s: T_cart %.1f C, glass %.1f C (max %.1f), dome %.2f Pa, split aw %.0f %%, capture %.1f %%, '
          'mass err %.3f %%, energy err %.2f %%' % (name, m['wall_time_s'], m['T_cart_massavg_C'], m['T_glass_areaavg_C'],
                                                     m['T_glass_max_C'], m['p_dome_volavg_Pa'], m['split_aw_pct'], m['capture_pct'],
                                                     m['mass_imbalance_pct'], m.get('energy_imbalance_pct', float('nan'))), flush=True)
    if not a.no_figs:
        make_figs(name, p)
    return m


def case_title(name, p):
    sch = 'scheme T (air-wash + rim leak)' if p['scheme'].upper() == 'T' else 'scheme R (rim make-up only)'
    s = '%s  -  %s, Q = %g L/s, pan floor %g °C' % (name, sch, p['Q_Ls'], p['T_floor'])
    sub = 'rim gap %.2f mm' % p['lift']
    if p['scheme'].upper() == 'T':
        sub += ', air-wash slot %.1f mm' % p['slot_h']
    sub += ', pan wall %g °C, room %g °C' % (p['T_wall'], p['T_amb'])
    return s, sub


def make_figs(name, p):
    import phplot
    os.makedirs(FIGS, exist_ok=True)
    case = os.path.join(CASES, name)
    title, sub = case_title(name, p)
    mean = os.path.exists(os.path.join(case, phfoam.latest_time(case), 'TMean'))
    if mean:
        sub += '  |  iteration-averaged fields'
    phplot.section_figure(case, p, title, os.path.join(FIGS, '%s_section.png' % name), mean=mean, subtitle=sub)
    phplot.zoom_figure(case, p, title, os.path.join(FIGS, '%s_zoom.png' % name), mean=mean, subtitle=sub)
    phplot.convergence_figure(case, title + '  -  convergence', os.path.join(FIGS, '%s_convergence.png' % name))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('kv', nargs='*')
    ap.add_argument('--it-start', type=int, default=400)
    ap.add_argument('--it-main', type=int, default=800)
    ap.add_argument('--it-rad', type=int, default=400)
    ap.add_argument('--n-rad', type=int, default=4)
    ap.add_argument('--it-final', type=int, default=600)
    ap.add_argument('--rad-relax', type=float, default=0.7)
    ap.add_argument('--fresh', action='store_true', help='delete an existing case directory first')
    ap.add_argument('--restart-from-zero', action='store_true')
    ap.add_argument('--no-figs', action='store_true')
    ap.add_argument('--post-only', action='store_true', help='existing case: only recompute metrics.json and figures')
    ap.add_argument('--avg-only', action='store_true', help='existing case: run one averaging stage (--it-final) and re-post-process')
    ap.add_argument('--init-from', default=None, help='warm start from this converged case (same mesh)')
    a = ap.parse_args()
    run(a.name, parse_kv(a.kv), a)
