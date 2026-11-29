#!/usr/bin/env python3
"""Independent review (2026-11-23): Reynolds numbers of the air-wash nozzle and wall jet, and how much eddy viscosity
the k-omega SST model puts into them (nut / nu), from the stored fields of a case.  Profiles normal to the glass at
several radii: peak speed, jet thickness (to half the peak on the outer side), nut/nu peak, fume and T."""
import json, math, os, sys
import numpy as np
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import phpost, phcase, phfoam
import interior_geom as ig
from scipy.interpolate import LinearNDInterpolator

case = sys.argv[1] if len(sys.argv) > 1 else 'fix_cpl_Q4'
cdir = os.path.join(FIX, 'cases', case)
p = ig.params(); p.update(json.load(open(os.path.join(cdir, 'params.json'))))
c = phpost.Case(cdir, p, None, True)
t = c.t
cr, cz = t.c_r * 1e3, t.c_z * 1e3
U = c.cell('U'); T = c.cell('T'); s = c.cell('s')
lam = bool(p.get('laminar', False))
nut = c.cell('nut') if (c.has('nut') and not lam) else np.zeros(t.ncell)
rho = c.rho_cells()
mu = phpost.mu_air(T)
nu = mu / rho
d = ig.derived(p); G = d['G']
pts = np.c_[cr, cz]
f = {k: LinearNDInterpolator(pts, v) for k, v in (('ur', U[:, 0]), ('uz', U[:, 2]), ('nut', nut), ('nu', nu), ('s', s), ('T', T - 273.15))}
out = dict(case=case, laminar=lam)
# nozzle: exit bulk Re on the gap and on the hydraulic diameter 2h
mk = c.lat('phi')
Q = p['Q_Ls'] - p.get('seep_Ls', 0.1)
h = p['noz_gap'] * 1e-3
A = 2 * math.pi * p['lip_r'] * 1e-3 * h
rho_in = p['p_amb'] / (phcase.R_AIR * ((p['T_makeup'] if p.get('T_makeup') is not None else p['T_amb']) + 273.15))
mdot = phcase.rho_amb(p) * Q * 1e-3
Ub = mdot / (rho_in * A)
nu_in = phpost.mu_air((p['T_makeup'] if p.get('T_makeup') is not None else 25.0) + 273.15) / rho_in
out['nozzle_bulk_speed_ms'] = Ub
out['Re_gap_U_h_over_nu'] = Ub * h / nu_in
out['Re_hydraulic_U_2h_over_nu'] = Ub * 2 * h / nu_in
prof = []
for rq in (73.0, 75.5, 77.0, 80.0, 85.0, 90.0, 100.0, 110.0, 115.0, 118.0):
    zu = G.under(rq)
    # normal from the glass toward the sphere centre
    nrm = np.array([-rq, -(zu - G.zc)]) / G.Ri
    dd = np.linspace(0.02, 12.0, 400)
    rr = rq + dd * nrm[0]; zz = zu + dd * nrm[1]
    ur, uz = f['ur'](rr, zz), f['uz'](rr, zz)
    tang = np.array([-nrm[1], nrm[0]])          # outward along the glass
    if tang[0] < 0: tang = -tang
    ut = ur * tang[0] + uz * tang[1]
    ok = np.isfinite(ut)
    if not ok.any():
        continue
    i = int(np.nanargmax(np.where(ok, ut, -1e9)))
    um = float(ut[i])
    # outer half-width: first point beyond the peak where ut < um/2
    beyond = np.nonzero((dd > dd[i]) & ok & (ut < 0.5 * um))[0]
    yh = float(dd[beyond[0]]) if len(beyond) else float('nan')
    nutr = f['nut'](rr, zz) / f['nu'](rr, zz)
    sel = ok & (dd <= (yh if np.isfinite(yh) else 6.0) * 1.5)
    prof.append(dict(r_mm=rq, u_max_ms=round(um, 3), y_umax_mm=round(float(dd[i]), 3), half_width_mm=round(yh, 3),
                     Re_jet_umax_yhalf=round(um * yh * 1e-3 / float(f['nu'](rr[i], zz[i])), 1) if np.isfinite(yh) else None,
                     nut_over_nu_max_in_jet=round(float(np.nanmax(nutr[sel])), 2), nut_over_nu_at_umax=round(float(nutr[i]), 2),
                     s_at_umax=round(float(f['s'](rr[i], zz[i])), 4), T_at_umax_C=round(float(f['T'](rr[i], zz[i])), 1),
                     s_at_2yhalf=round(float(f['s'](rq + 2 * yh * nrm[0], zu + 2 * yh * nrm[1])), 3) if np.isfinite(yh) else None))
out['profiles_normal_to_glass'] = prof
# nozzle interior: nut/nu in the land (r 73.5-76)
gc = G.Ri - np.hypot(cr, cz - G.zc)
inl = (cr > 73.5) & (cr < 76) & (gc > 0) & (gc < p['noz_gap'])
out['nozzle_nut_over_nu_max'] = float(np.max(nut[inl] / nu[inl])) if inl.any() else None
out['nozzle_nut_over_nu_mean'] = float(np.mean(nut[inl] / nu[inl])) if inl.any() else None
dome = ig.regions(p, cr, cz)['dome']
out['dome_nut_over_nu_volmean'] = float(np.sum((nut / nu)[dome] * t.c_vol[dome]) / np.sum(t.c_vol[dome]))
out['dome_nut_over_nu_max'] = float(np.max((nut / nu)[dome]))
if c.has('yPlus'):
    yp = c.lat('yPlus')
    g = t.patch_slice('glass')
    out['yplus_glass_mean_max'] = [float(np.nanmean(yp[g])), float(np.nanmax(yp[g]))]
    cp_ = t.patch_slice('cap')
    out['yplus_cap_max'] = float(np.nanmax(yp[cp_]))
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(FIX, 'review', 'jet_%s.json' % case), 'w'), indent=1)
