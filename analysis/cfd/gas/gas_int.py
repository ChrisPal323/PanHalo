#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR: the inside of the dome on a gas hob (cases gas/cases/gas_i*).

Runs the reviewed interior set-up of the fix study unchanged (fix/interior_run.py through fix/final_int.py: the chosen
basket `fix_int_step50w` / `fix_cpl_*`, buoyantSimpleFoam v1912 rebuilt binaries, k-omega SST low-Re, ring view-factor
radiation, passive fume scalar, the same schemes, relaxation and staged schedule, iteration averaging) with the
boundary conditions a gas flame gives.  Everything new is process-local and switchable; with none of the new keys set
the run is fix/final_int.py exactly.

New keys (all non-mesh, so a case warm-starts from the coupled induction case of the same fan speed):
  T_makeup   (existing) temperature of the air the lid breathes, at the top of the hub annulus (exterior study)
  T_seat_in  (final_int) temperature of the 0.1 L/s that seeps in at the seated rim (exterior: gas under the brim)
  T_floor, T_wall (existing) pan floor and pan wall/rim on gas (exterior study section 1: 230 C medium, 250 C high)
  w_in       water mixing ratio (kg/kg dry air) of the air coming in (make-up + seepage, flow-weighted; flame water);
             < 0 = room air (25 C, 50 % RH) as before.  Water stays a passive post-processing quantity:
             w = w_in + s * water / mdot, s the fume scalar (s = 1 = mixed exhaust).
  gas_ext    exterior case whose outer-glass profile (convective heat q into the glass at its outer temperature T_o,
             per face, metrics.json robin.glass_top.profile) gives the outside of the glass.  The outer surface sees
                 q_in,conv = h_c(r) (T_ref(r) - T_o),   T_ref = T_o,ext + q_ext / h_c   (gas side, exterior model)
                 q_out,rad = h_r(T_o) (T_o - 25 C)       (radiation to the room, eps 0.9, as the exterior's Robin)
             with h_c(r) from the exterior's pair of runs that differ only in the interior pull (gas_exterior.md
             section 6; key gas_h = 'M' or 'H').  On the inner face this is the reviewed condition
                 q_loss = U (T_i - 25) - U q_x / h_ext,  h_ext = h_c + h_r,  q_x = h_c (T_ref - 25),
                 U = 1 / (1 / h_ext + t / k)
             written per face (U, q_x refreshed at every radiation update from the current glass temperature).
  T_rim_out  outside reference temperature of the silicone rim's loss U_rim (T - T_rim_out) (exterior: lip
             surface); < 0 = room as before.

    nice python3 gas_int.py NAME key=value ... [--init-from CASE] [schedule options]   (as interior_run.py)

Post-processing adds (metrics.json key "gas"): the outer glass from the gas condition, the glass edge, the air over
the food (lowest 20 mm above the pan floor, r < 115 mm) and at the height of tall food (40 to 70 mm above the floor),
their dew point and relative humidity, and the outer-glass profile the coupled exterior run needs.
"""
import json
import math
import os
import shutil
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(GAS)
FIX = os.path.join(CFD, 'fix')
for d_ in (GAS, FIX, CFD, os.path.join(os.path.dirname(CFD), 'model')):
    if d_ not in sys.path:
        sys.path.insert(0, d_)

import final_int            # noqa: E402,F401  (T_seat_in, glass_out sensitivity hooks, metrics wrapper)
import interior_geom as ig  # noqa: E402
import interior_post        # noqa: E402
import interior_run as IR   # noqa: E402
import finalpost            # noqa: E402
import phcase               # noqa: E402
import phfoam               # noqa: E402
import phpost               # noqa: E402
import run_case             # noqa: E402

GAS_CASES = os.path.join(GAS, 'cases')
FIX_CASES = os.path.join(FIX, 'cases')
SIGMA = 5.670374419e-8
EPS_OUT = 0.9            # outer glass emissivity, as the exterior's Robin condition
HBANDS_FILE = os.path.join(GAS, 'gas_exterior_cases.json')
H_SRC = {'M': 'gas_M_Q4', 'H': 'gas_H_Q4'}

# ---------------------------------------------------------------------------------------------------------------
# where cases live: new cases in gas/cases; view-factor cache copied once (same geometry -> same keys)
# ---------------------------------------------------------------------------------------------------------------
IR.CASES = GAS_CASES
IR.VF_CACHE = os.path.join(GAS_CASES, '_viewfactors_interior')
if not os.path.isdir(IR.VF_CACHE):
    shutil.copytree(os.path.join(FIX_CASES, '_viewfactors_interior'), IR.VF_CACHE)

ig.FIXDEF.update(w_in=-1.0, gas_ext='', gas_h='', T_rim_out=-1.0, gas_note='')
run_case.NON_MESH_KEYS.update({'w_in', 'gas_ext', 'gas_h', 'T_rim_out', 'gas_note', 'T_seat_in', 'glass_out_hc'})


def _on(p):
    return bool(p.get('gas_ext'))


# ---------------------------------------------------------------------------------------------------------------
# outside of the glass on gas
# ---------------------------------------------------------------------------------------------------------------
_H_CACHE = {}


def h_bands(key):
    if key not in _H_CACHE:
        d = json.load(open(HBANDS_FILE))['glass_outside_h'][H_SRC[key]]['bands']
        rc = np.array([0.5 * (b['r0'] + b['r1']) for b in d])
        h = np.array([b['h_Wm2K'] for b in d])
        _H_CACHE[key] = (rc, h)
    return _H_CACHE[key]


def ext_profile(name):
    """(r_outer mm, T_o C, q W/m2 convective into the glass) of an exterior case, sorted by r."""
    m = json.load(open(os.path.join(GAS_CASES, name, 'metrics.json')))
    pr = m['robin']['glass_top']['profile']
    r = np.array([x['r'] for x in pr])
    To = np.array([x['T_wall_C'] for x in pr])
    q = np.array([x['q_Wm2'] for x in pr])
    o = np.argsort(r)
    return r[o], To[o], q[o]


def h_rad_out(To_C):
    T = np.asarray(To_C, float) + 273.15
    Tr = 298.15
    dT = np.where(np.abs(T - Tr) > 0.05, T - Tr, 0.05)
    return EPS_OUT * SIGMA * (T ** 4 - Tr ** 4) / dT


def glass_outside(p, topo, Ti_K, To_prev_C=None):
    """Per glass face (inner face order): U, q_add (W/m2, added to qrExt), T_o (C), h_c, T_ref, h_r."""
    g = topo.patch_slice('glass')
    Gf = p['gR_out'] / (p['gR_out'] - p['t_glass'])
    r_o = topo.f_rc[g] * 1e3 * Gf
    re, Toe, qe = ext_profile(p['gas_ext'])
    rc, hb = h_bands(p['gas_h'])
    hc_e = np.interp(re, rc, hb)
    Tref_e = Toe + qe / hc_e
    hc = np.interp(r_o, rc, hb)
    Tref = np.interp(r_o, re, Tref_e)
    Ti = np.asarray(Ti_K, float) - 273.15
    To = Ti - 3.0 if To_prev_C is None else np.asarray(To_prev_C, float)
    kt = p['k_glass'] / (p['t_glass'] * 1e-3)
    for _ in range(30):
        hr = h_rad_out(To)
        hx = hc + hr
        qx = hc * (Tref - p['T_amb'])
        To_new = (kt * Ti + hx * p['T_amb'] + qx) / (kt + hx)
        if np.max(np.abs(To_new - To)) < 1e-6:
            To = To_new
            break
        To = To_new
    hr = h_rad_out(To)
    hx = hc + hr
    qx = hc * (Tref - p['T_amb'])
    U = 1.0 / (1.0 / hx + 1.0 / kt)
    q_add = U * qx / hx
    return dict(U=U, q_add=q_add, T_o=To, h_c=hc, T_ref=Tref, h_r=hr, r_o=r_o)


_GAS = dict(U=None, q_add=None, rim_q=None)
_lossy = phcase.lossy_walls


def lossy_walls(p):
    d = _lossy(p)
    if _on(p) and _GAS['U'] is not None:
        d['glass'] = _GAS['U']
    return d


phcase.lossy_walls = lossy_walls
_rad_update = run_case.radiation_update     # final_int's wrapper of the reviewed update


def radiation_update(case, p, topo, rad, relax, time_dir=None, first=False):
    if _on(p):
        td = time_dir or phfoam.latest_time(case)
        if first:
            Tf = run_case.initial_wall_T(p, topo)
        else:
            Tf = phpost.Case(case, p, td).lat('T')
        g = topo.patch_slice('glass')
        prev = None
        fn = os.path.join(case, 'gasglass.json')
        if os.path.exists(fn):
            try:
                old = json.load(open(fn))
                if len(old['T_o']) == g.stop - g.start:
                    prev = np.array(old['T_o'])
            except Exception:      # noqa: BLE001
                prev = None
        go = glass_outside(p, topo, Tf[g], prev)
        _GAS['U'], _GAS['q_add'] = go['U'], go['q_add']
        A = topo.f_area[g]
        rim = None
        if p.get('T_rim_out', -1.0) >= 0 and topo.has('rim_seal'):
            rim = p['U_rim'] * (p['T_rim_out'] - p['T_amb'])
        _GAS['rim_q'] = rim
        json.dump(dict(gas_ext=p['gas_ext'], gas_h=p['gas_h'], time=td,
                       U=list(map(float, go['U'])), q_add=list(map(float, go['q_add'])), T_o=list(map(float, go['T_o'])),
                       h_c=list(map(float, go['h_c'])), T_ref=list(map(float, go['T_ref'])), h_r=list(map(float, go['h_r'])),
                       r_o=list(map(float, go['r_o'])), rim_q_add_Wm2=rim,
                       q_add_total_W=float(np.sum(go['q_add'] * A)),
                       T_ref_areaavg_C=float(np.sum(go['T_ref'] * A) / np.sum(A)),
                       U_areaavg=float(np.sum(go['U'] * A) / np.sum(A))),
                  open(fn, 'w'), indent=0)
    return _rad_update(case, p, topo, rad, relax, time_dir=time_dir, first=first)


run_case.radiation_update = radiation_update
_write_qr = phcase.write_qr       # final_int's wrapper


def write_qr(case, topo, qr_by_patch, time_dir):
    if qr_by_patch is not None and (_GAS['q_add'] is not None or _GAS['rim_q'] is not None):
        qr_by_patch = dict(qr_by_patch)
        if _GAS['q_add'] is not None and 'glass' in qr_by_patch:
            qr_by_patch['glass'] = qr_by_patch['glass'] + _GAS['q_add']
        if _GAS['rim_q'] is not None and 'rim_seal' in qr_by_patch:
            qr_by_patch['rim_seal'] = qr_by_patch['rim_seal'] + _GAS['rim_q']
    return _write_qr(case, topo, qr_by_patch, time_dir)


phcase.write_qr = write_qr

# ---------------------------------------------------------------------------------------------------------------
# water: the air coming in carries the flame's water (passive, as the reviewed post-processing)
# ---------------------------------------------------------------------------------------------------------------
_mr = finalpost.mixing_ratio


def mixing_ratio(p, s):
    w_in = p.get('w_in', -1.0)
    if w_in is not None and w_in >= 0.0:
        dw = p['water_gs'] * 1e-3 / phcase.mdot_out(p)
        return np.maximum(w_in + np.asarray(s, float) * dw, 0.0)
    return _mr(p, s)


finalpost.mixing_ratio = mixing_ratio
interior_post.mixing_ratio = mixing_ratio


def w_from_dew(Td_C, p_amb=101325.0):
    pv = float(finalpost.p_sat_w(Td_C))
    return finalpost.EPS_W * pv / (p_amb - pv)


def dew_from_w(w, p_amb=101325.0):
    x = w / (w + finalpost.EPS_W)
    return float(finalpost.dew_point_w(x * p_amb))


def wet_bulb(T_C, w, p_amb=101325.0):
    """Thermodynamic wet-bulb temperature (C) of moist air at T_C with mixing ratio w (psychrometric balance,
    cp_a 1006, cp_v 1860, h_fg(T) 2.501e6 - 2369 T)."""
    from scipy.optimize import brentq

    def f(Tw):
        ws = w_from_dew(Tw, p_amb)
        hfg = 2.501e6 - 2369.0 * Tw
        return (1006.0 + 1860.0 * w) * (T_C - Tw) - (ws - w) * hfg
    hi = min(T_C, 99.9)
    lo = -10.0
    if f(hi) > 0:
        return hi
    return brentq(f, lo, hi)


# ---------------------------------------------------------------------------------------------------------------
# post-processing additions
# ---------------------------------------------------------------------------------------------------------------
_metrics = interior_post.metrics


def zone_stats(p, c, mask, Tc, sc, rho_c, vol, Uc):
    w = rho_c[mask] * vol[mask]
    T = float(np.sum(Tc[mask] * w) / np.sum(w)) - 273.15
    wr = mixing_ratio(p, sc[mask])
    wm = float(np.sum(wr * w) / np.sum(w))
    Td = dew_from_w(wm, p['p_amb'])
    xm = wm / (wm + finalpost.EPS_W)
    RH = 100.0 * float(xm * p['p_amb'] / finalpost.p_sat_w(T))
    _, _, RHl, Tdl = finalpost.humid(p, sc[mask], Tc[mask] - 273.15)
    sp = np.linalg.norm(Uc[mask], axis=1)
    return dict(T_mean_C=T, T_max_C=float(Tc[mask].max() - 273.15), T_min_C=float(Tc[mask].min() - 273.15),
                w_mean=wm, dewpoint_mean_C=Td, dewpoint_max_C=float(np.max(Tdl)), RH_at_mean_state_pct=RH,
                RH_max_pct=float(100.0 * np.max(RHl)), wet_bulb_C=float(wet_bulb(T, wm, p['p_amb'])),
                speed_mean_ms=float(np.sum(sp * w) / np.sum(w)), speed_max_ms=float(sp.max()),
                fume_mean=float(np.sum(sc[mask] * w) / np.sum(w)), volume_L=float(np.sum(vol[mask]) * 1e3))


def gas_extra(case_dir, p, time_=None, mean=False):
    c = phpost.Case(case_dir, p, time_, mean)
    t = c.t
    d = ig.derived(p)
    cr, cz = t.c_r * 1e3, t.c_z * 1e3
    reg = ig.regions(p, cr, cz)
    dome = reg['dome']
    Tc, sc, Uc = c.cell('T'), c.cell('s'), c.cell('U')
    rho_c = c.rho_cells()
    vol = t.c_vol
    zf = d['z_floor']
    out = dict(z_floor_mm=float(zf))
    zones = {
        'dome': dome,
        'food_layer_0_20mm_r115': dome & (cz < zf + 20.0) & (cr < 115.0),
        'food_layer_0_20mm_all': dome & (cz < zf + 20.0),
        'food_top_5_25mm_r115': dome & (cz > zf + 5.0) & (cz < zf + 25.0) & (cr < 115.0),
        'tall_food_40_70mm_r115': dome & (cz >= zf + 40.0) & (cz <= zf + 70.0) & (cr < 115.0),
        'tall_food_40_70mm_all': dome & (cz >= zf + 40.0) & (cz <= zf + 70.0),
        'upper_dome_above_rim': dome & (cz > p['seat_z']),
    }
    out['zones'] = {k: zone_stats(p, c, v, Tc, sc, rho_c, vol, Uc) for k, v in zones.items() if v.any()}
    # glass, inner and outer, with the gas outside condition
    Tb = c.lat('T')
    g = t.patch_slice('glass')
    A = t.f_area[g]
    Ti = Tb[g] - 273.15
    fn = os.path.join(case_dir, 'gasglass.json')
    if _on(p) and os.path.exists(fn):
        gg = json.load(open(fn))
        U, qa = np.array(gg['U']), np.array(gg['q_add'])
        h_c, Tref = np.array(gg['h_c']), np.array(gg['T_ref'])
    else:
        U, qa = np.full(len(Ti), phcase.U_ext(p)), np.zeros(len(Ti))
        h_c, Tref = np.full(len(Ti), np.nan), np.full(len(Ti), np.nan)
    q_loss = U * (Ti - p['T_amb']) - qa                     # W/m2 leaving the inner face outward (conduction through)
    To = Ti - q_loss * p['t_glass'] * 1e-3 / p['k_glass']
    r_i = t.f_rc[g] * 1e3
    r_o = r_i * p['gR_out'] / (p['gR_out'] - p['t_glass'])
    edge = r_i >= r_i.max() - 10.0            # outer 10 mm of the exposed inner glass (the rim silicone covers the rest)
    out['glass'] = dict(
        T_in_mean_C=float(np.sum(Ti * A) / np.sum(A)), T_in_max_C=float(Ti.max()), T_in_min_C=float(Ti.min()),
        T_out_mean_C=float(np.sum(To * A) / np.sum(A)), T_out_max_C=float(To.max()), T_out_min_C=float(To.min()),
        T_in_edge_mean_C=float(np.sum(Ti[edge] * A[edge]) / np.sum(A[edge])), T_in_edge_max_C=float(Ti[edge].max()),
        T_out_edge_mean_C=float(np.sum(To[edge] * A[edge]) / np.sum(A[edge])), T_out_edge_max_C=float(To[edge].max()),
        r_in_of_max_C=float(r_i[int(np.argmax(Ti))]),
        Q_out_through_glass_W=float(np.sum(q_loss * A)),         # + = the dome loses heat through the glass
        Q_outside_input_W=float(np.sum(qa * A)),                 # the q_add part carried in qrExt
        area_inner_m2=float(np.sum(A)))
    o = np.argsort(r_o)
    out['glass_profile_outer'] = [[float(a), float(b), float(cc), float(dd)] for a, b, cc, dd in
                                  zip(r_o[o], To[o], (q_loss * p['gR_out'] ** 0 * ((p['gR_out'] - p['t_glass']) / p['gR_out']) ** 2)[o],
                                      Ti[o])]
    out['glass_profile_outer_note'] = ('[r_outer mm, T_outer C, conduction outward at the outer surface W/m2 (inner flux x '
                                       '(R_in/R_out)^2), T_inner C]; for the coupled exterior Robin reference')
    # rim seal
    if t.has('rim_seal'):
        s_ = t.patch_slice('rim_seal')
        Ar = t.f_area[s_]
        Tr = Tb[s_] - 273.15
        Tref_r = p['T_rim_out'] if p.get('T_rim_out', -1.0) >= 0 else p['T_amb']
        out['rim_seal'] = dict(T_mean_C=float(np.sum(Tr * Ar) / np.sum(Ar)), T_max_C=float(Tr.max()),
                               Q_out_W=float(np.sum(p['U_rim'] * (Tr - Tref_r) * Ar)), T_outside_ref_C=float(Tref_r),
                               Q_outside_input_W=float(np.sum(p['U_rim'] * (Tref_r - p['T_amb']) * Ar)) if _on(p) else 0.0)
    return out


def metrics(case_dir, p, time_=None, mean=False):
    m = _metrics(case_dir, p, time_, mean)
    try:
        ex = gas_extra(case_dir, p, time_, mean)
    except Exception as err:      # noqa: BLE001
        ex = dict(error=repr(err))
    m['gas'] = ex
    if 'glass' in ex:
        m['T_glass_outer_areaavg_C'] = ex['glass']['T_out_mean_C']
        m['T_glass_outer_max_C'] = ex['glass']['T_out_max_C']
        m['Q_glass_to_room_W'] = ex['glass']['Q_out_through_glass_W']
        # the applied qrExt of the glass and the rim seal carries the outside heat input (q_add): take it out of the
        # radiation bookkeeping so that Q_rad_abs is radiation only, and close the glass balance with it
        Qr, Qw = dict(m.get('Q_rad_abs_by_patch_W', {})), m.get('Q_conv_by_patch_W', {})
        ex['Q_outside_input_glass_W'] = ex['glass'].get('Q_outside_input_W', 0.0)
        ex['Q_outside_input_rim_W'] = ex.get('rim_seal', {}).get('Q_outside_input_W', 0.0)
        if 'glass' in Qr:
            Qr['glass'] -= ex['Q_outside_input_glass_W']
        if 'rim_seal' in Qr:
            Qr['rim_seal'] -= ex['Q_outside_input_rim_W']
        m['Q_rad_abs_by_patch_applied_W'] = m.get('Q_rad_abs_by_patch_W', {})
        m['Q_rad_abs_by_patch_W'] = Qr
        m['Q_rad_emit_pan_W'] = -(Qr.get('pan_floor', 0.0) + Qr.get('pan_wall', 0.0) + Qr.get('pan_rim', 0.0))
        if 'glass' in Qr and 'glass' in Qw:
            m['glass_balance_residual_W'] = Qr['glass'] - Qw['glass'] - m['Q_glass_to_room_W']
    m['gas_params'] = {k: p.get(k) for k in ('T_makeup', 'T_seat_in', 'T_floor', 'T_wall', 'w_in', 'gas_ext', 'gas_h',
                                             'T_rim_out', 'gas_note', 'Q_Ls', 'seep_Ls', 'water_gs')}
    return m


interior_post.metrics = metrics


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('kv', nargs='*')
    ap.add_argument('--it-start', type=int, default=300)
    ap.add_argument('--it-main', type=int, default=300)
    ap.add_argument('--it-rad', type=int, default=500)
    ap.add_argument('--n-rad', type=int, default=7)
    ap.add_argument('--it-final', type=int, default=600)
    ap.add_argument('--rad-relax', type=float, default=0.7)
    ap.add_argument('--fresh', action='store_true')
    ap.add_argument('--restart-from-zero', action='store_true')
    ap.add_argument('--skip-first-order', action='store_true')
    ap.add_argument('--post-only', action='store_true')
    ap.add_argument('--extend', action='store_true')
    ap.add_argument('--init-from', default=None, help='warm start: a case in gas/cases or fix/cases (same mesh)')
    ap.add_argument('--map-from', default=None)
    ap.add_argument('--T-init', type=float, default=None)
    a = ap.parse_args()
    if a.init_from and not os.path.isabs(a.init_from):
        for d_ in (GAS_CASES, FIX_CASES):
            if os.path.isdir(os.path.join(d_, a.init_from)):
                a.init_from = os.path.join(d_, a.init_from)
                break
    over = IR.parse_kv(a.kv)
    if a.post_only or a.extend:
        p0 = IR.load_params(os.path.join(GAS_CASES, a.name))
        gfn = os.path.join(GAS_CASES, a.name, 'gasglass.json')
        if _on(p0) and os.path.exists(gfn):
            gg = json.load(open(gfn))
            _GAS['U'], _GAS['q_add'] = np.array(gg['U']), np.array(gg['q_add'])
            _GAS['rim_q'] = gg.get('rim_q_add_Wm2')
    IR.run(a.name, over, a)
