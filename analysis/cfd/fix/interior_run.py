#!/usr/bin/env python3
"""
PanHalo V2 - INTERIOR airflow fix study (docs/V2_lead_decisions.md section 10.2 / 10.4 / 10.5): run one case.

    python3 interior_run.py NAME [key=value ...] [options]

Reuses the reviewed set-up of the final-geometry runs unchanged: buoyantSimpleFoam (OpenFOAM v1912, rebuilt
binaries), k-omega SST with low-Re walls, perfect-gas air, the review-corrected schemes (linearUpwind for U, h, s;
no h / s relaxation) and relaxation factors (phcase.write_system), ring view-factor radiation with explicit
coupling (phrad, run_case.radiation_update), passive fume scalar, 600-iteration averaging, the same staged
schedule.  New here: the geometry (interior_geom), the mesh boxes (interior_mesh), the porous zones (flat pack,
honeycomb, perforated cone with its mesh sleeve, make-up entry loss) and the post-processing (interior_post).

Cases live in fix/cases/ and are named fix_int_*.  Solvers are started with nice (the whole driver runs under
nice; children inherit it).
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import time

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)
sys.path.insert(0, os.path.join(os.path.dirname(CFD), 'model'))

import phcase    # noqa: E402
import phfoam    # noqa: E402
import phgeom    # noqa: E402
import phmesh    # noqa: E402
import phpost    # noqa: E402
import phrad     # noqa: E402
import run_case  # noqa: E402
import interior_geom as ig   # noqa: E402
import interior_mesh as im   # noqa: E402

CASES = os.path.join(FIX, 'cases')
VF_CACHE = os.path.join(CASES, '_viewfactors_interior')


# ------------------------------------------------------------------------------------------------------
# resistances (all written into the case's params.json)
# ------------------------------------------------------------------------------------------------------
def resistances(p):
    """Porous coefficients (OpenFOAM DarcyForchheimer: dp / L = mu d U + 0.5 rho f |U| U, U superficial).

    pack      flat mini-pleat disc, flow vertical only.  Media F9/E10-low glass: 46 Pa at 5.3 cm/s and 23 C
              (analysis/model/data/filter_media.json, MERV15_glass, as v3_spec_sizing.py), on the net media area
              (10.2.3: 0.108 m2 for the 138 mm field), times the clean pleat-channel factor 1.082
              (v3_spec_results.json pack.pf_clean).  Darcy only (laminar media); viscosity follows the gas.
    honeycomb 200 cpsi carbon honeycomb, wall 0.30 mm, laminar square channels fRe 28.45 + K 1.0 on the channel
              velocity (v3_spec_sizing.py), for the 22 mm plug, spread over the modelled length.
    band      perforated cone 40 % open, 0.35 mm sheet, 3 mm holes (Idelchik, panhalo_model.K_perforated, on the
              gross approach velocity) + 2 x 40-mesh sleeve, wire 0.18 mm (panhalo_model.K_screen in its
              Re_wire < 50 branch: 22 / Re + zeta_q per layer -> viscous + inertial part), over the layer thickness.
    entry     make-up entry loss on the annulus velocity, Forchheimer f = K / L (as final runs)."""
    import panhalo_model as pm
    d = ig.derived(p)
    out = {}
    mu23 = phcase.mu_suth(296.15)
    R_media = 46.0 / (mu23 * 0.053)
    A_face = math.pi * (p['pack_r'] * 1e-3) ** 2
    Lp = (p['pack_top_z'] - p['pack_bot_z']) * 1e-3
    out['pack_dax'] = R_media * A_face / p['media_area_m2'] * p['media_pf'] / Lp
    pitch = 0.0254 / math.sqrt(200.0)
    ch = pitch - 0.30e-3
    OFA = (ch / pitch) ** 2
    Lm = (p['hc_top'] - d['hc_bot']) * 1e-3
    out['hc_d'] = 28.45 / (ch * ch * OFA) * (p['hc_L'] * 1e-3) / Lm
    out['hc_f'] = 1.0 / OFA ** 2 / Lm
    K_perf = pm.K_perforated(0.40, 0.35 / 3.0)
    fm = pm.screen_open_fraction(0.18e-3, 40.0)
    zq = 1.3 * (1.0 - fm) + (1.0 / fm - 1.0) ** 2
    tl = d['layer_t'] * 1e-3
    out['band_d'] = 2.0 * 11.0 * fm / 0.18e-3 / tl
    out['band_f'] = (K_perf + 2.0 * zq) / tl
    out['band_K_inertial'] = K_perf + 2.0 * zq
    out['band_K_perforated'] = K_perf
    return out


def write_fvoptions(p, case):
    dax = p['pack_dax']
    fK = p['entry_K'] / (p['entry_L'] * 1e-3)
    zones = [
        ('pack', (dax * p['pack_trans'], dax * p['pack_trans'], dax), (0, 0, 0)),
        ('honeycomb', (p['hc_d'] * p['hc_trans'], p['hc_d'] * p['hc_trans'], p['hc_d']), (p['hc_f'] * p['hc_trans'], p['hc_f'] * p['hc_trans'], p['hc_f'])),
        ('entry', (0, 0, 0), (fK, fK, fK)),
        ('band', (p['band_d'],) * 3, (p['band_f'],) * 3),
    ]
    blk = []
    for nm, dd, ff in zones:
        blk.append("""%s
{
    type            explicitPorositySource;
    active          yes;
    explicitPorositySourceCoeffs
    {
        selectionMode   cellZone;
        cellZone        %s;
        type            DarcyForchheimer;
        d               (%.9g %.9g %.9g);
        f               (%.9g %.9g %.9g);
        coordinateSystem
        {
            origin  (0 0 0);
            e1      (1 0 0);
            e2      (0 1 0);
        }
    }
}
""" % ((nm + 'Porosity', nm) + tuple(dd) + tuple(ff)))
    phcase._w(case, 'constant/fvOptions', 'dictionary', '\n'.join(blk))


# ------------------------------------------------------------------------------------------------------
def install():
    """Point the reviewed final-geometry code paths at the interior-fix geometry."""
    if getattr(phgeom, '_interior_installed', False):
        return
    phgeom.build_final = ig.build
    phgeom.final_derived = ig.derived
    phgeom.final_zones = ig.zones
    phgeom.final_solids = ig.solids
    phcase.write_fvoptions = write_fvoptions
    _pi = phcase.pressure_inlets
    phcase.pressure_inlets = lambda p: _pi(p) + (['ring_inlet'] if p.get('ring_r', 0) > 0 else [])
    phrad.OPENINGS = tuple(phrad.OPENINGS) + ('ring_inlet',)
    run_case.CASES = CASES
    _iw = run_case.initial_wall_T

    def initial_wall_T(p, topo):
        T = _iw(p, topo)
        for nm in topo.patch_order:
            if nm in ('front', 'back'):
                continue
            s_ = topo.patch_slice(nm)
            if np.isnan(T[s_]).any():
                T[s_] = (p['T_amb'] if nm.endswith('inlet') else 90.0) + 273.15
        return T
    run_case.initial_wall_T = initial_wall_T
    phgeom._interior_installed = True


def load_params(case):
    q = json.load(open(os.path.join(case, 'params.json')))
    p = ig.params()
    for k, v in q.items():
        p[k] = v
    return p


def map_fields(src, case, p, topo, td='0'):
    """Initial state mapped from another case (any mesh, same document frame): internal fields of U, T, p, p_rgh,
    k, omega, nut, alphat, s by linear interpolation between source cell centres (nearest outside their hull)."""
    from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
    ps = json.load(open(os.path.join(src, 'params.json')))
    ts = phmesh.Topo(os.path.join(src, 'mesh2d.npz'))
    tds = phfoam.latest_time(src)
    P = np.column_stack([ts.c_r, ts.c_z])
    Q = np.column_stack([topo.c_r, topo.c_z])
    for fld in ('U', 'T', 'p', 'p_rgh', 'k', 'omega', 'nut', 'alphat', 's'):
        fs = os.path.join(src, tds, fld + 'Mean') if os.path.exists(os.path.join(src, tds, fld + 'Mean')) else os.path.join(src, tds, fld)
        if not os.path.exists(fs):
            continue
        v = phfoam.Field(fs).internal_array(ts.ncell)
        v = np.asarray(v, float)
        if v.ndim == 1:
            li = LinearNDInterpolator(P, v)(Q)
            nn = NearestNDInterpolator(P, v)(Q)
            out = np.where(np.isfinite(li), li, nn)
            body = phfoam.fmt_list(out)
        else:
            out = np.zeros((topo.ncell, 3))
            for k in (0, 2):
                li = LinearNDInterpolator(P, v[:, k])(Q)
                nn = NearestNDInterpolator(P, v[:, k])(Q)
                out[:, k] = np.where(np.isfinite(li), li, nn)
            sp = np.linalg.norm(out, axis=1)
            out *= np.minimum(1.0, 6.0 / np.maximum(sp, 1e-12))[:, None]   # clip the source's outlet-face spike
            body = phfoam.fmt_list(out, vec=True)
        path = os.path.join(case, td, fld)
        txt = open(path).read()
        i = txt.index('internalField')
        j = txt.index(';', i)
        txt = txt[:i] + 'internalField   ' + body + txt[j:]
        with open(path, 'w') as fh:
            fh.write(txt)
    with open(os.path.join(case, 'mapped_start.txt'), 'w') as fh:
        fh.write('initial internal fields mapped from %s (iteration %s, %s) by linear interpolation of cell values\n'
                 % (src, tds, ps.get('variant', ps.get('geom'))))


def run(name, over, a):
    install()
    case = os.path.join(CASES, name)
    if a.post_only or a.extend:
        p = load_params(case)
    else:
        p = ig.params(**over)
        p.update(resistances(p))
    t0 = time.time()
    if a.fresh and os.path.isdir(case):
        shutil.rmtree(case)
    if a.init_from and not os.path.exists(os.path.join(case, 'mesh2d.npz')):
        run_case.warm_start(a.init_from, case, p)
    new = not os.path.exists(os.path.join(case, 'mesh2d.npz'))
    if new:
        topo = im.make_mesh(p, case)
        phcase.write_constant(p, case)
        Ti = (a.T_init + 273.15) if a.T_init is not None else None
        phcase.write_fields(p, case, topo, T_init=Ti)
        phcase.write_system(p, case, topo, end_time=50)
        if a.map_from:
            map_fields(os.path.join(CASES, a.map_from) if not os.path.isabs(a.map_from) else a.map_from, case, p, topo)
        run_case.foam(['checkMesh'], case, 'log.checkMesh', append=False)
        ok = 'Mesh OK' in open(os.path.join(case, 'log.checkMesh')).read()
        print('[%s] mesh: %d cells, zones %s, checkMesh %s' % (name, topo.ncell, getattr(topo, 'zone_info', {}), 'OK' if ok else 'FAILED'), flush=True)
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
            info, _ = run_case.radiation_update(case, p, topo, rad, 1.0, time_dir='0', first=True)
            print('[%s] initial radiation guess: glass absorbs %.1f W' % (name, info['Q_glass_abs_W']), flush=True)

    def stage(n_it, second_order, relax=None, label='', avg=False):
        td = phfoam.latest_time(case)
        end = int(round(float(td))) + n_it
        q = dict(p)
        q['second_order'] = second_order
        if relax:
            q['relax'] = relax
        phcase.write_system(q, case, topo, end_time=end, write_interval=None, start_avg=int(round(float(td))) if avg else None)
        if not os.path.exists(os.path.join(case, td, 'qrExt')):
            shutil.copy(os.path.join(case, 'qrExt.master'), os.path.join(case, td, 'qrExt'))
        if avg:
            for f in os.listdir(os.path.join(case, td)):
                if f.endswith('Mean'):
                    os.remove(os.path.join(case, td, f))
        ts = time.time()
        rc = run_case.foam(['buoyantSimpleFoam'], case, 'log.solver')
        run_case.clean_times(case)
        _td = phfoam.latest_time(case)
        if os.path.exists(os.path.join(case, 'qrExt.master')) and not os.path.exists(os.path.join(case, _td, 'qrExt')):
            shutil.copy(os.path.join(case, 'qrExt.master'), os.path.join(case, _td, 'qrExt'))
        if rc != 0:
            tail = subprocess.run(['tail', '-25', os.path.join(case, 'log.solver')], capture_output=True, text=True).stdout
            raise SystemExit('[%s] solver failed in stage %s (rc=%d)\n%s' % (name, label, rc, tail))
        mon = run_case.quick_monitors(case, p)
        c = phpost.Case(case, p)
        reg = ig.regions(p, c.t.c_r * 1e3, c.t.c_z * 1e3)
        sc = c.cell('s')
        mon['s_dome'] = float(np.sum(sc[reg['dome']] * c.t.c_vol[reg['dome']]) / np.sum(c.t.c_vol[reg['dome']]))
        mon.update(stage=label, iters=end, wall_s=time.time() - ts)
        hist.append(mon)
        print('[%s] %-10s it=%5d  T_exh=%.2f C  T_glass=%.2f C  s_dome=%.3f  Q_mk=%.3f  Q_rim=%.3f L/s  (%.0f s)'
              % (name, label, end, mon['T_cart'], mon['T_glass'], mon['s_dome'], mon.get('Q_aw', 0.0), mon['Q_rim'], mon['wall_s']), flush=True)
        return mon

    rad_hist = []
    if a.extend:
        mf = os.path.join(case, 'metrics.json')
        old = json.load(open(mf)) if os.path.exists(mf) else {}
        hist[:] = old.get('stage_history', [])
        rad_hist = old.get('radiation_history', [])
        if os.path.exists(mf):
            os.rename(mf, mf.replace('metrics.json', 'metrics_before_extension_it%s.json' % phfoam.latest_time(case)))
    if a.post_only:
        mf = os.path.join(case, 'metrics.json')
        old = json.load(open(mf)) if os.path.exists(mf) else {}
        hist[:] = old.get('stage_history', [])
        rad_hist = old.get('radiation_history', [])
    else:
        if (new and not a.skip_first_order) or a.restart_from_zero:
            stage(a.it_start, False, relax=dict(U=0.3, h=0.5, p_rgh=0.3, turb=0.5, rho=0.05), label='start-1st')
        stage(a.it_main, True, label='2nd-order')
        if rad is not None:
            for k in range(a.n_rad):
                info, _ = run_case.radiation_update(case, p, topo, rad, a.rad_relax)
                rad_hist.append(info)
                print('[%s] radiation update %d: glass absorbs %.1f W (unrelaxed %.1f), max dq %.1f W/m2, enclosure balance %.2e W'
                      % (name, k + 1, info['Q_glass_abs_W'], info['Q_glass_abs_unrelaxed_W'], info['dq_max'], info['balance_W']), flush=True)
                stage(a.it_rad, True, label='rad-%d' % (k + 1))
        stage(a.it_final, True, label='final-avg', avg=True)
    import interior_post
    return interior_post.finish_case(name, case, p, a, hist, rad_hist, rad, t0)


def parse_kv(items):
    out = {}
    base = ig.params()
    for it in items:
        k, v = it.split('=', 1)
        if k not in base:
            raise SystemExit('unknown parameter %s' % k)
        dflt = base[k]
        if isinstance(dflt, bool):
            out[k] = v.lower() in ('1', 'true', 'yes', 'on')
        elif isinstance(dflt, int) and not isinstance(dflt, bool):
            out[k] = int(v)
        elif isinstance(dflt, float):
            out[k] = float(v)
        elif dflt is None:
            out[k] = None if v.lower() == 'none' else float(v)
        else:
            out[k] = v
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('kv', nargs='*')
    ap.add_argument('--it-start', type=int, default=300)
    ap.add_argument('--it-main', type=int, default=1300)
    ap.add_argument('--it-rad', type=int, default=400)
    ap.add_argument('--n-rad', type=int, default=5)
    ap.add_argument('--it-final', type=int, default=600)
    ap.add_argument('--rad-relax', type=float, default=0.7)
    ap.add_argument('--fresh', action='store_true')
    ap.add_argument('--restart-from-zero', action='store_true')
    ap.add_argument('--skip-first-order', action='store_true')
    ap.add_argument('--post-only', action='store_true')
    ap.add_argument('--extend', action='store_true', help='existing case: continue (it-main + n-rad x it-rad + it-final) with its stored parameters')
    ap.add_argument('--init-from', default=None, help='warm start from a converged fix_int case (same mesh)')
    ap.add_argument('--map-from', default=None, help='initial fields mapped from another case directory (any mesh)')
    ap.add_argument('--T-init', type=float, default=None, help='initial gas temperature (C) of a fresh case')
    a = ap.parse_args()
    run(a.name, parse_kv(a.kv), a)
