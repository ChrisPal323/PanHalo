#!/usr/bin/env python3
"""Independent review (2026-11-23): dome humidity of a fix case from its stored fields.
(a) the reported dome dew point (dry-air-mass mean of the mixing ratio) against the volume mean that the flushing
    flow Q / s_dome uses; (b) the humidity over the food (layers above the pan floor), which is what decides
    sear or steam; (c) the passive-scalar limits: vapour mole fraction, the buoyancy the vapour would add, the
    volume of the steam itself."""
import json, math, os, sys
import numpy as np
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import phpost, phcase, finalpost
import interior_geom as ig

case = sys.argv[1] if len(sys.argv) > 1 else 'fix_cpl_Q4'
cdir = os.path.join(FIX, 'cases', case)
p = ig.params(); p.update(json.load(open(os.path.join(cdir, 'params.json'))))
c = phpost.Case(cdir, p, None, True)
t = c.t
cr, cz = t.c_r * 1e3, t.c_z * 1e3
reg = ig.regions(p, cr, cz)
dome = reg['dome']
s = c.cell('s'); T = c.cell('T') - 273.15
rho = c.rho_cells(); V = t.c_vol
d = ig.derived(p)
w = finalpost.mixing_ratio(p, s)
EPS = finalpost.EPS_W
def dew_of_w(wm):
    x = wm / (wm + EPS)
    return float(finalpost.dew_point_w(x * p['p_amb'])), float(x)
out = dict(case=case)
sv = float(np.sum(s[dome] * V[dome]) / np.sum(V[dome]))
sm = float(np.sum(s[dome] * rho[dome] * V[dome]) / np.sum(rho[dome] * V[dome]))
out['s_dome_volume_mean'] = sv
out['s_dome_dryair_mass_mean'] = sm
out['dewpoint_of_volume_mean_C'], out['x_v_volume_mean'] = dew_of_w(float(finalpost.mixing_ratio(p, sv)))
out['dewpoint_of_mass_mean_C (as reported)'], out['x_v_mass_mean'] = dew_of_w(float(finalpost.mixing_ratio(p, sm)))
_, pv, RH, Td = finalpost.humid(p, s, T)
out['mean_of_local_dewpoints_volume_C'] = float(np.sum(Td[dome] * V[dome]) / np.sum(V[dome]))
out['dome_volume_L'] = float(np.sum(V[dome]) * 1e3)
# volume share of the dome whose local dew point exceeds 60 / 65 / 70 C
for th in (60, 65, 70):
    out['dome_volume_share_dewpoint_above_%d_pct' % th] = float(100 * np.sum(V[dome & (Td > th)]) / np.sum(V[dome]))
# the pan: cells below the seat plane inside the pan wall (r < pan rim), layered above the floor
zf = d['z_floor']
inpan = dome & (cz < p['seat_z'])
out['pan_volume_L'] = float(np.sum(V[inpan]) * 1e3)
out['pan_share_of_dome_pct'] = float(100 * np.sum(V[inpan]) / np.sum(V[dome]))
lay = {}
for a, b in ((0, 5), (5, 10), (10, 20), (20, 33), (33, 50), (50, 200)):
    m_ = dome & (cz >= zf + a) & (cz < zf + b)
    if not m_.any():
        continue
    sl = float(np.sum(s[m_] * V[m_]) / np.sum(V[m_]))
    Tl = float(np.sum(T[m_] * V[m_]) / np.sum(V[m_]))
    dp_, x_ = dew_of_w(float(finalpost.mixing_ratio(p, sl)))
    lay['%d-%d mm above the pan floor' % (a, b)] = dict(s_vol_mean=round(sl, 3), T_mean_C=round(Tl, 1), dewpoint_C=round(dp_, 1),
                                                       x_v=round(x_, 3), RH_pct=round(100 * x_ * p['p_amb'] / float(finalpost.p_sat_w(Tl)), 1),
                                                       volume_L=round(float(np.sum(V[m_]) * 1e3), 3))
out['layers_over_the_food'] = lay
# food surface: first cell over the pan floor (s and T)
fl = dome & (cz < zf + 1.0) & (cr < p['R_floor'])
sf = float(np.sum(s[fl] * V[fl]) / np.sum(V[fl]))
out['first_cell_over_floor_s'] = sf
out['first_cell_over_floor_dewpoint_C'], out['first_cell_over_floor_x_v'] = dew_of_w(float(finalpost.mixing_ratio(p, sf)))
out['dome_local_dewpoint_max_C'] = float(Td[dome].max())
out['dome_x_v_max'] = float((w / (w + EPS))[dome].max())
# passive-scalar limits
xm = out['x_v_volume_mean']
out['vapour_density_deficit_at_dome_mean_pct'] = 100 * xm * (1 - 18.015 / 28.96)
Tm = float(np.sum(T[dome] * V[dome]) / np.sum(V[dome])) + 273.15
out['equivalent_temperature_rise_of_that_deficit_K'] = Tm * xm * (1 - 18.015 / 28.96) / (1 - xm * (1 - 18.015 / 28.96))
mdot = phcase.mdot_out(p)
n_air = mdot / 28.96e-3
n_w = p['water_gs'] * 1e-3 / 18.015e-3
out['steam_volume_flow_at_100C_Ls'] = n_w * 8.314 * 373.15 / p['p_amb'] * 1e3
out['steam_molar_share_of_exhaust_pct'] = 100 * n_w / (n_air + n_w)
# if the fan held the volume flow at the fan, the dry air (and the flushing) would drop by this share:
f = n_air / (n_air + n_w)
out['dry_air_reduction_if_fan_holds_volume_pct'] = 100 * (1 - f)
wv = float(finalpost.mixing_ratio(p, sv / f)); wm_ = float(finalpost.mixing_ratio(p, sm / f))
out['dewpoint_volume_mean_with_steam_volume_C'] = dew_of_w(wv)[0]
out['dewpoint_mass_mean_with_steam_volume_C'] = dew_of_w(wm_)[0]
# flushing needed for 60 C / 65 C dome dew points (consistent definition: s = Q / Q_flush)
for target in (60.0, 65.0):
    ps = float(finalpost.p_sat_w(target)); x = ps / p['p_amb']; wt = EPS * x / (1 - x)
    w0 = float(finalpost.mixing_ratio(p, 0.0)); dw = p['water_gs'] * 1e-3 / mdot
    s_t = (wt - w0) / dw
    out['flushing_for_dewpoint_%d_Ls' % target] = p['Q_Ls'] / s_t
out['Q_flush_volume_mean_Ls'] = p['Q_Ls'] / sv
out['Q_flush_mass_mean_Ls'] = p['Q_Ls'] / sm
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(FIX, 'review', 'humidity_%s.json' % case), 'w'), indent=1)
