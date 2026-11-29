#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: the OPEN PAN reference (cases gas/cases/gas_op_*).

The founder's comparison needs the air over the food in an open pan, on induction and on gas.  This runs the
exterior model of gas_ext.py (unchanged solver, schemes, burner boundary condition, mesh rules, schedule, trap start)
with the lid, rim and puck taken away: the room sees the pan's inside.  New patches:
    pan_floor_in  the pan floor inside (fixed at the floor temperature: 230 C, 250 C on the high flame)
    pan_wall_in   the inner wall (fixed at the wall temperature: 180 C induction, 230 / 250 C gas)
    pan_rim_top   the rim land (wall temperature)
There is no water source in this model (the solver's water tracer carries the flame water only); the food's water is
added afterwards from the measured through-flow of the pan cavity (open_metrics).  No radiation in the exterior model:
the food top's radiative exchange is estimated in the report.

    python3 gas_int_open.py run NAME       (registry gas_int_ext_cases.json, key open_pan=true)
    python3 gas_int_open.py post NAME
"""
import json
import os
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
if GAS not in sys.path:
    sys.path.insert(0, GAS)
import gas_int_ext as GX      # noqa: E402  (sets the registry; glass_ref hooks unused here)
import gas_ext as GE          # noqa: E402
import phcase                 # noqa: E402
import phfoam                 # noqa: E402
import phgeom                 # noqa: E402
import phpost                 # noqa: E402

GE.GDEF.update(open_pan=False)
WATER_GS = 0.3
_CP, _R = 1010.0, 287.0
ALPHA_OVER_MU = (_CP - _R) * (1.32 + 1.77 * _R / (_CP - _R)) / _CP      # kappa / (cp mu), Eucken, as OpenFOAM sutherland
NEW = ['pan_floor_in', 'pan_wall_in', 'pan_rim_top']
for n_ in NEW:
    if n_ not in GE.WALL_NAMES:
        GE.WALL_NAMES.append(n_)
_outline = GE.outline_gas


def outline_open(p, e):
    d = phgeom.final_derived(p)
    zf = d['z_floor']
    zpb = zf - 3.0
    Rf, Zt = e['R_far'], e['Z_top']
    L = []
    if e['hob'] == 'gas':
        zh = zpb - e['hob_drop']
        rb = e['r_box']
        L.append((rb, zh, 'hob'))
        L.append((Rf, zh, 'far_side'))
    else:
        L.append((p['R_floor'] + 3.0, zpb, 'cooktop'))
        L.append((Rf, zpb, 'far_side'))
    L.append((Rf, Zt, 'far_top'))
    L.append((0.0, Zt, 'axis'))
    L.append((0.0, zf, 'pan_floor_in'))
    L.append((p['R_floor'], zf, 'pan_wall_in'))
    L.append((d['r_pan_in'], d['z_pr'], 'pan_rim_top'))
    L.append((d['r_pan_out'], d['z_pr'], 'pan_out'))
    L.append((p['R_floor'] + 3.0 + 1.5, zpb + 2.0, 'pan_out'))
    if e['hob'] == 'gas':
        L.append((p['R_floor'] + 3.0, zpb, 'pan_out'))
        L.append((rb, zpb, 'flame_in'))
        L.append((rb, zpb - e['flame_gap'], 'burner'))
        L.append((rb, zh + e['sink_h'], 'air_sink'))
    return [GE.X._dedupe(L)]


def outline_gas(p, e):
    return outline_open(p, e) if e.get('open_pan') else _outline(p, e)


GE.outline_gas = outline_gas
_write_geo = GE.write_geo


def write_geo(p, e, geo, msh):
    """gas_ext.write_geo; for the open pan the near-wall refinement list (drum, glass, rim in the lid cases) is empty,
    so it is pointed at the pan's inner surfaces instead (same 0.35 mm first size and growth)."""
    _write_geo(p, e, geo, msh)
    if not e.get('open_pan'):
        return
    import re
    txt = open(geo).read()
    ids = []
    for nm in NEW:
        mm = re.search(r'Physical Curve\("%s", \d+\) = \{([^}]*)\};' % nm, txt)
        if mm:
            ids += [x.strip() for x in mm.group(1).split(',') if x.strip()]
    txt = txt.replace('Field[3].CurvesList = {};', 'Field[3].CurvesList = {%s};' % ', '.join(ids))
    open(geo, 'w').write(txt)


GE.write_geo = write_geo
_write_case = GE.write_case


def write_case(p, e, case, topo, st, warm):
    info = _write_case(p, e, case, topo, st, warm)
    if e.get('open_pan'):
        d = phgeom.final_derived(p)
        Tf = (e.get('T_floor_in') or (230.0 if e['hob'] != 'gas' else e['T_wall'])) + 273.15
        Tw = e['T_wall'] + 273.15
        upd = {}
        for n in NEW:
            if topo.has(n):
                upd[n] = 'type fixedValue;\nvalue uniform %.6g;' % (Tf if n == 'pan_floor_in' else Tw)
        phfoam.rewrite_boundary(os.path.join(case, '0', 'T'), upd)
        # the food's water: the lid-exhaust tracer s is unused in an open pan, so it carries the 0.3 g/s from the pan
        # floor as a water mass fraction above the room's (fixed flux J = 0.3 g/s / floor area; the scalarTransport
        # diffusivity at the wall is alphaD * kappa / cp = 1.4477 mu for Sutherland air with the Eucken conductivity)
        J = WATER_GS * 1e-3 / (np.pi * (p['R_floor'] * 1e-3) ** 2)
        mu = phcase.mu_suth(Tf)
        grad = J / (ALPHA_OVER_MU * mu)
        phfoam.rewrite_boundary(os.path.join(case, '0', 's'),
                                {'pan_floor_in': 'type fixedGradient;\ngradient uniform %.9g;\nvalue uniform 0;' % grad})
        info['open_pan'] = dict(T_floor_C=Tf - 273.15, T_wall_C=Tw - 273.15, z_floor_mm=d['z_floor'], z_rim_mm=d['z_pr'],
                                water_gs=WATER_GS, water_flux_kg_m2s=J, s_gradient=grad)
    return info


GE.write_case = write_case
GE.GDEF.update(T_floor_in=None)
_write_ctrl = GE.write_ctrl


def write_ctrl(case, end, avg_start=None, every=1, has_inlet=True):
    _write_ctrl(case, end, avg_start=avg_start, every=every, has_inlet=has_inlet)
    bnd = os.path.join(case, 'constant', 'polyMesh', 'boundary')
    if os.path.exists(bnd) and 'glass_top' not in open(bnd).read():
        fn = os.path.join(case, 'system', 'controlDict')
        txt = open(fn).read()
        i = txt.find('    mon_glass')
        if i >= 0:
            depth, j = 0, txt.index('{', i)
            k = j
            while True:
                if txt[k] == '{':
                    depth += 1
                elif txt[k] == '}':
                    depth -= 1
                    if depth == 0:
                        break
                k += 1
            txt = txt[:i] + txt[k + 1:]
            open(fn, 'w').write(txt)


GE.write_ctrl = write_ctrl
_metrics = GE.metrics


def open_metrics(name):
    case = os.path.join(GE.CASES, name)
    e = GE.case_params(name)
    p = GE.base_p()
    d = phgeom.final_derived(p)
    mean = os.path.exists(os.path.join(case, phfoam.latest_time(case), 'TMean'))
    c = phpost.Case(case, p, mean=mean)
    t = c.t
    full = t.full
    cr, cz = t.c_r * 1e3, t.c_z * 1e3
    T = c.cell('T') - 273.15
    sf = c.cell('sf')
    sw = c.cell('sw')
    U = c.cell('U')
    rho = c.rho_cells()
    vol = t.c_vol
    zf, zr = d['z_floor'], d['z_pr']
    m = dict(name=name, label=e['label'], open_pan=True, plain=False, fields='iteration-averaged' if mean else 'last iteration',
             ncells=int(t.ncell), z_floor_mm=zf, z_rim_mm=zr, hob=e['hob'], T_wall_C=e['T_wall'])
    zones = {
        'food_layer_0_20mm_r115': (cz > zf) & (cz < zf + 20.0) & (cr < 115.0),
        'food_top_5_25mm_r115': (cz > zf + 5.0) & (cz < zf + 25.0) & (cr < 115.0),
        'tall_food_40_70mm_r115': (cz >= zf + 40.0) & (cz <= zf + 70.0) & (cr < 115.0),
        'pan_cavity_below_rim': (cz > zf) & (cz < zr) & (cr < d['r_pan_in']),
        'above_pan_0_50mm_r115': (cz >= zr) & (cz < zr + 50.0) & (cr < 115.0),
    }
    import gas_int as GI
    sfood = np.clip(c.cell('s'), 0.0, None)          # food water mass fraction above the room's
    Y_room = 0.009786868096976657
    zs = {}
    for k, msk in zones.items():
        if not msk.any():
            continue
        w = rho[msk] * vol[msk]
        sp = np.hypot(U[msk, 0], U[msk, 2])
        Y = Y_room + float(np.sum((sw[msk] + sfood[msk]) * w) / np.sum(w))
        wr = Y / (1.0 - Y)
        Tm = float(np.sum(T[msk] * w) / np.sum(w))
        Td = GI.dew_from_w(wr)
        xm = wr / (wr + 0.621945)
        import finalpost
        RH = 100.0 * float(xm * 101325.0 / finalpost.p_sat_w(Tm))
        zs[k] = dict(T_mean_C=Tm, T_max_C=float(T[msk].max()), T_min_C=float(T[msk].min()),
                     flamegas_mean=float(np.sum(sf[msk] * w) / np.sum(w)), flamegas_max=float(sf[msk].max()),
                     sw_flame_mean=float(np.sum(sw[msk] * w) / np.sum(w)), water_food_mean=float(np.sum(sfood[msk] * w) / np.sum(w)),
                     w_mean=wr, dewpoint_mean_C=Td, RH_at_mean_state_pct=RH, wet_bulb_C=float(GI.wet_bulb(Tm, wr)),
                     speed_mean_ms=float(np.sum(sp * w) / np.sum(w)), speed_max_ms=float(sp.max()))
    m['zones'] = zs
    # flow through the rim plane (z = z_pr, r < r_pan_in): up and down, kg/s full circle, by cell velocities
    from scipy.interpolate import LinearNDInterpolator
    P = np.c_[cr, cz]
    rr = np.linspace(0.5, d['r_pan_in'] - 0.5, 300)
    zz = np.full_like(rr, zr - 0.5)
    fU = LinearNDInterpolator(P, U[:, 2])
    fR = LinearNDInterpolator(P, rho)
    fT = LinearNDInterpolator(P, T)
    fS = LinearNDInterpolator(P, sf)
    uz, rh, Tl, Sl = fU(rr, zz), fR(rr, zz), fT(rr, zz), fS(rr, zz)
    dA = 2 * np.pi * rr * 1e-3 * (rr[1] - rr[0]) * 1e-3
    up = np.nansum(np.where(uz > 0, rh * uz, 0.0) * dA)
    dn = -np.nansum(np.where(uz < 0, rh * uz, 0.0) * dA)
    m['rim_plane_up_gs'] = float(up * 1e3)
    m['rim_plane_down_gs'] = float(dn * 1e3)
    m['rim_plane_down_T_C'] = float(np.nansum(np.where(uz < 0, -rh * uz * Tl, 0.0) * dA) / max(dn, 1e-12))
    m['rim_plane_down_flamegas'] = float(np.nansum(np.where(uz < 0, -rh * uz * Sl, 0.0) * dA) / max(dn, 1e-12))
    # wall heat into the air (W) by patch, if written
    if c.has('wallHeatFlux'):
        whf = c.lat('wallHeatFlux')
        m['Q_wall_W'] = {nm: float(np.sum(whf[t.patch_slice(nm)] * t.f_area[t.patch_slice(nm)]))
                         for nm in t.patch_order if t.patches[nm][0] == 'wall'}
    # probes on the axis over the food
    pr = {}
    for dz in (5.0, 10.0, 20.0, 30.0, 40.0, 60.0, 80.0, 120.0):
        pr['axis_dz%d' % dz] = dict(T_C=float(fT(2.0, zf + dz)), flamegas=float(fS(2.0, zf + dz)))
        pr['r80_dz%d' % dz] = dict(T_C=float(fT(80.0, zf + dz)), flamegas=float(fS(80.0, zf + dz)))
    m['probes'] = pr
    phi = c.lat('phi')
    tot, trf = 0.0, 0.0
    for nm in t.patch_order:
        if nm in ('front', 'back') or t.patches[nm][0] != 'patch':
            continue
        sl = t.patch_slice(nm)
        tot += float(np.sum(phi[sl])) * full
        if t.has('flame_in'):
            trf += float(np.sum(phi[sl] * c.lat('sf')[sl])) * full
    m['mass_imbalance_gs'] = tot * 1e3
    wout = 0.0
    sb = c.lat('s')
    for nm in GE.OPEN + ['air_sink']:
        if t.has(nm):
            sl = t.patch_slice(nm)
            wout += float(np.sum(np.maximum(phi[sl], 0.0) * sb[sl])) * full
    m['food_water_out_gs'] = wout * 1e3
    m['food_water_balance_pct'] = 100.0 * (wout * 1e3 - WATER_GS) / WATER_GS
    if t.has('flame_in'):
        fs = t.patch_slice('flame_in')
        m['flamegas_imbalance_pct'] = 100 * trf / (-float(np.sum(phi[fs])) * full)
    return m


def metrics(name):
    e = GE.case_params(name)
    if e.get('open_pan'):
        return open_metrics(name)
    return _metrics(name)


GE.metrics = metrics

if __name__ == '__main__':
    cmd, name = sys.argv[1], sys.argv[2]
    if cmd == 'run':
        print('# python3 gas_int_open.py run %s   (registry %s)' % (name, os.path.basename(GX.REG)), flush=True)
        try:
            GE.run(name)
        except KeyError:
            pass                                     # gas_ext.run's closing print expects lid metrics; metrics.json is written
        m = json.load(open(os.path.join(GE.CASES, name, 'metrics.json')))
        print('[%s] DONE open pan: food layer %.1f C, tall food %.1f C, flame gas over the food %.1f %%' % (
            name, m['zones']['food_layer_0_20mm_r115']['T_mean_C'], m['zones']['tall_food_40_70mm_r115']['T_mean_C'],
            100 * m['zones']['food_layer_0_20mm_r115']['flamegas_mean']), flush=True)
    else:
        m = metrics(name)
        json.dump(m, open(os.path.join(GE.CASES, name, 'metrics.json'), 'w'), indent=1, sort_keys=True, default=float)
        print(json.dumps({k: v for k, v in m.items() if k != 'probes'}, indent=1, default=float))
