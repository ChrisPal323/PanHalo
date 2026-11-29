"""
PanHalo V2 - INTERIOR fix study: post-processing (metrics of one case).

Same definitions as finalpost.py (final_results.md) wherever the geometry allows; the differences come from the
new geometry: the dirty air enters through the perforated cone (a porous layer) instead of the band slots, the
cartridge inlet is the underside of the flat pack (flow upward), and the chimney with the honeycomb is part of
the domain.  Document frame (r, z in mm, z = 0 at the glass top at the hole edge).
"""
import json
import math
import os
import time

import numpy as np

import finalpost
import phcase
import phfoam
import phpost
import interior_geom as ig

G = phcase.G
CP = phcase.CP_AIR
humid, mixing_ratio, p_sat_w, dew_point_w, EPS_W = (finalpost.humid, finalpost.mixing_ratio, finalpost.p_sat_w,
                                                    finalpost.dew_point_w, finalpost.EPS_W)


def _wavg(x, w):
    return float(np.sum(x * w) / np.sum(w))


def inlets(t):
    return [nm for nm in ('makeup_inlet', 'rim_inlet', 'ring_inlet') if t.has(nm)]


def metrics(case_dir, p, time_=None, mean=False):
    c = phpost.Case(case_dir, p, time_, mean)
    t = c.t
    d = ig.derived(p)
    Gl = d['G']
    m = {}
    full = t.full
    ra = c.rho_amb
    Tamb = c.Tamb
    phi = c.lat('phi')
    Tb = c.lat('T')
    pb = c.lat('p')
    sb = c.lat('s')
    rho_b = pb / (phcase.R_AIR * Tb)
    area = t.f_area
    A_w = area / full
    sl = t.patch_slice
    cr, cz = t.c_r * 1e3, t.c_z * 1e3
    Tc = c.cell('T')
    sc = c.cell('s')
    Uc = c.cell('U')
    pg_c = c.p_gauge_cells()
    pg_b = pb - (p['p_amb'] - ra * G * t.f_zc)
    reg = ig.regions(p, cr, cz)
    dome = reg['dome']
    INL = inlets(t)

    # ---------------- flows
    md_out = float(np.sum(phi[sl('outlet')]) * full)
    m['mdot_out_gs'] = md_out * 1e3
    m['Q_out_Ls'] = md_out / ra * 1e3
    tot_in = 0.0
    for nm in INL:
        key = {'makeup_inlet': 'makeup', 'rim_inlet': 'seep', 'ring_inlet': 'ring'}[nm]
        f = phi[sl(nm)]
        net = -float(np.sum(f)) * full
        m['Q_%s_Ls' % key] = net / ra * 1e3
        m['Q_%s_backflow_Ls' % key] = float(np.sum(np.maximum(f, 0.0))) * full / ra * 1e3
        un = -f / (rho_b[sl(nm)] * A_w[sl(nm)])
        m['u_%s_mean_ms' % key] = _wavg(un, area[sl(nm)])
        m['u_%s_min_ms' % key] = float(un.min())
        m['u_%s_max_ms' % key] = float(un.max())
        m['A_%s_cm2' % key] = float(np.sum(area[sl(nm)]) * 1e4)
        tot_in += net
    if 'Q_ring_Ls' not in m:
        m['Q_ring_Ls'] = 0.0
    m['Q_fresh_Ls'] = m['Q_makeup_Ls'] + m['Q_ring_Ls']            # make-up air = hub + hole ring (not the seepage)
    m['split_ring_pct_of_makeup'] = 100.0 * m['Q_ring_Ls'] / m['Q_fresh_Ls']
    m['split_makeup_pct'] = 100.0 * m['Q_makeup_Ls'] / (m['Q_fresh_Ls'] + m['Q_seep_Ls'])
    m['split_seep_pct'] = 100.0 * m['Q_seep_Ls'] / (m['Q_fresh_Ls'] + m['Q_seep_Ls'])
    m['backflow_total_Ls'] = sum(m.get('Q_%s_backflow_Ls' % k, 0.0) for k in ('makeup', 'seep', 'ring'))
    m['mass_imbalance_pct'] = 100.0 * (tot_in - md_out) / md_out
    A_exit = 2 * math.pi * d['r_exit'] * 1e-3 * p['noz_gap'] * 1e-3
    m['u_slot_exit_bulk_ms'] = m['Q_makeup_Ls'] * 1e-3 / A_exit
    m['A_slot_exit_cm2'] = A_exit * 1e4
    gap_c = d['G'].Ri - np.hypot(cr, cz - d['G'].zc)
    sel = (np.abs(cr - (d['r_exit'] - 0.7)) < 0.7) & (gap_c > 0) & (gap_c < p['noz_gap'])
    m['u_slot_exit_peak_ms'] = float(np.linalg.norm(Uc[sel], axis=1).max()) if sel.any() else float('nan')

    # ---------------- pressures (gauge = relative to the hydrostatic ambient at the same height)
    m['V_dome_L'] = float(np.sum(t.c_vol[dome]) * 1e3)
    m['p_dome_volavg_Pa'] = _wavg(pg_c[dome], t.c_vol[dome])
    m['p_dome_max_Pa'] = float(pg_c[dome].max())
    m['p_dome_min_Pa'] = float(pg_c[dome].min())
    for nm, key in (('glass', 'glass'), ('rim_seal', 'rimseal'), ('pan_wall', 'panwall')):
        s_ = np.arange(t.n_lat)[sl(nm)]
        if nm == 'rim_seal':
            s_ = s_[t.f_rc[s_] * 1e3 < d['r_pan_in'] - 1e-6]
        m['p_%s_areaavg_Pa' % key] = _wavg(pg_b[s_], area[s_])
        m['p_%s_max_Pa' % key] = float(pg_b[s_].max())
        i = int(np.argmax(pg_b[s_]))
        m['p_%s_max_at_rz_mm' % key] = [float(t.f_rc[s_][i] * 1e3), float(t.f_zc[s_][i] * 1e3)]
    m['p_least_negative_glass_or_rim_Pa'] = max(m['p_glass_max_Pa'], m['p_rimseal_max_Pa'])
    o = sl('outlet')
    u_out = phi[o] / (rho_b[o] * A_w[o])
    m['p_outlet_static_Pa'] = _wavg(pg_b[o], area[o])
    m['p_outlet_total_Pa'] = _wavg(pg_b[o] + 0.5 * rho_b[o] * u_out ** 2, phi[o])
    mi = sl('makeup_inlet')
    m['p_makeup_inlet_static_Pa'] = _wavg(pg_b[mi], area[mi])
    # band (cone layer): just outside its outer face (dome side) and just inside its inner face (module side)
    o_top, o_bot, i_bot, i_top = d['layer']
    ux, uz = (o_bot[0] - o_top[0]), (o_bot[1] - o_top[1])
    Lc = math.hypot(ux, uz)
    nx, nz = uz / Lc, -ux / Lc                 # outward (dome side) normal of the outer face
    if nx < 0:
        nx, nz = -nx, -nz
    s_al = ((cr - o_top[0]) * ux + (cz - o_top[1]) * uz) / Lc
    dn = (cr - o_top[0]) * nx + (cz - o_top[1]) * nz
    along = (s_al > 0.15 * Lc) & (s_al < 0.85 * Lc)
    out_b = along & (dn > 0.3) & (dn < 1.8) & dome
    in_b = along & (dn < -d['layer_t'] - 0.3) & (dn > -d['layer_t'] - 1.8) & reg['module']
    m['p_outside_band_Pa'] = _wavg(pg_c[out_b], t.c_vol[out_b])
    m['p_inside_band_Pa'] = _wavg(pg_c[in_b], t.c_vol[in_b])
    dirty = (cr < 50.0) & (cz > d['dish_top'] + 1.0) & (cz < p['pack_bot_z'] - 1.0)
    clean = (cr > 40.0) & (cr < 62.0) & (cz > p['pack_top_z'] + 0.3) & (cz < np.vectorize(d['cap_under'])(np.clip(cr, 0, 69)) - 0.3)
    foot = (cr < 28.0) & (cz > p['pack_top_z'] + 1.0) & (cz < d['hc_bot'] - 0.5)
    m['p_dirty_plenum_Pa'] = _wavg(pg_c[dirty], t.c_vol[dirty])
    m['p_clean_plenum_Pa'] = _wavg(pg_c[clean], t.c_vol[clean])
    m['p_chimney_foot_Pa'] = _wavg(pg_c[foot], t.c_vol[foot])
    m['dp_band_Pa'] = m['p_outside_band_Pa'] - m['p_inside_band_Pa']
    m['dp_pack_Pa'] = m['p_dirty_plenum_Pa'] - m['p_clean_plenum_Pa']
    m['dp_honeycomb_Pa'] = m['p_chimney_foot_Pa'] - m['p_outlet_static_Pa']
    m['dp_room_to_core_Pa'] = -m['p_chimney_foot_Pa']               # room to the chimney foot (after pack + clean plenum)
    m['dp_room_to_outlet_static_Pa'] = -m['p_outlet_static_Pa']     # including the honeycomb

    # ---------------- temperatures
    m['T_exhaust_massavg_C'] = _wavg(Tb[o], phi[o]) - 273.15
    m['T_exhaust_max_C'] = float(Tb[o].max()) - 273.15
    # cartridge inlet = pack underside (embedded line z = pack_bot_z): internal faces, upwind cell value
    fi = np.arange(t.n_int)
    on = (np.abs(t.f_zc[fi] * 1e3 - p['pack_bot_z']) < 1e-3) & (np.abs(t.f_nr[fi]) < 1e-6) & (t.f_rc[fi] * 1e3 < p['pack_r'])
    fi = fi[on]
    ph = phi[fi]
    own, nei = t.owner[fi], t.neigh[fi]
    up = np.where(ph > 0, own, nei)                 # phi > 0: flow from owner to neighbour, owner upstream
    flux_in = np.abs(ph)
    Tin = Tc[up]
    m['T_cart_inlet_massavg_C'] = _wavg(Tin, flux_in) - 273.15
    m['T_cart_inlet_max_C'] = float(Tin[flux_in > 1e-3 * flux_in.max()].max()) - 273.15
    m['s_cart_inlet_massavg'] = _wavg(sc[up], flux_in)
    m['pack_inlet_flux_check'] = float(np.sum(flux_in) * full / md_out)
    rf = t.f_rc[fi] * 1e3
    oo = np.argsort(rf)
    m['pack_inflow_r_profile'] = [[float(a), float(b)] for a, b in zip(rf[oo], (flux_in * full / md_out)[oo])]
    # uniformity of the flow into the pack (lead ruling): share through the outer half of the face AREA
    # (r > R / sqrt 2) and the highest local face mass flux against the face mean
    r_half = p['pack_r'] / math.sqrt(2.0)
    fa = t.f_area[fi]
    gflux = flux_in * full / fa                     # kg/s/m2 per face (positive in)
    m['pack_inflow_outer_half_area_pct'] = float(100.0 * np.sum(flux_in[rf > r_half]) / np.sum(flux_in))
    m['pack_face_flux_max_over_mean'] = float(gflux.max() / (np.sum(flux_in) * full / np.sum(fa)))
    m['pack_face_flux_min_over_mean'] = float(gflux.min() / (np.sum(flux_in) * full / np.sum(fa)))
    m['pack_face_flux_max_at_r_mm'] = float(rf[int(np.argmax(gflux))])
    g = sl('glass')
    m['T_glass_areaavg_C'] = _wavg(Tb[g], area[g]) - 273.15
    m['T_glass_max_C'] = float(Tb[g].max()) - 273.15
    m['T_glass_min_C'] = float(Tb[g].min()) - 273.15
    U_ext = phcase.U_ext(p)
    q_cond = U_ext * (Tb[g] - Tamb)
    T_out = Tb[g] - q_cond * (p['t_glass'] * 1e-3 / p['k_glass'])
    m['T_glass_outer_areaavg_C'] = _wavg(T_out, area[g]) - 273.15
    m['T_glass_outer_max_C'] = float(T_out.max()) - 273.15
    m['Q_glass_to_room_W'] = float(np.sum(q_cond * area[g]))
    for nm in ('hub', 'nut', 'cap', 'rim_seal', 'basket_out', 'flange_bottom', 'flange_top', 'tray_bottom', 'tray_top', 'band', 'cart_wall'):
        if not t.has(nm):
            continue
        s_ = sl(nm)
        m['T_%s_areaavg_C' % nm] = _wavg(Tb[s_], area[s_]) - 273.15
        m['T_%s_max_C' % nm] = float(Tb[s_].max()) - 273.15
    m['T_flange_areaavg_C'] = m['T_flange_bottom_areaavg_C']
    m['T_flange_max_C'] = max(m['T_flange_bottom_max_C'], m['T_flange_top_max_C'])
    m['T_dish_areaavg_C'] = m['T_tray_bottom_areaavg_C']
    m['T_dish_max_C'] = max(m['T_tray_bottom_max_C'], m['T_tray_top_max_C'])
    m['T_drum_areaavg_C'] = m['T_basket_out_areaavg_C']
    m['T_rim_silicone_max_C'] = m['T_rim_seal_max_C']
    s_ = sl('cap')
    top = (t.f_rc[s_] * 1e3 < p['lip_r'] - 0.05) & (t.f_rc[s_] * 1e3 > p['ann_ro'] - 0.05) & \
        (t.f_zc[s_] * 1e3 > np.vectorize(d['floor'])(np.clip(t.f_rc[s_] * 1e3, 0, p['lip_r'])) - 0.05)
    m['T_cap_slotfloor_areaavg_C'] = _wavg(Tb[s_][top], area[s_][top]) - 273.15
    m['T_cap_max_C'] = float(Tb[s_].max()) - 273.15
    m['T_dome_volavg_C'] = _wavg(Tc[dome], t.c_vol[dome]) - 273.15
    m['T_dome_max_C'] = float(Tc[dome].max()) - 273.15
    m['T_gas_max_C'] = float(Tc.max()) - 273.15
    sx = (np.abs(cr - (d['r_exit'] - 1.0)) < 1.0) & (gap_c > 0) & (gap_c < p['noz_gap'] + 0.2)
    m['T_slot_exit_air_C'] = _wavg(Tc[sx], t.c_vol[sx]) - 273.15 if sx.any() else float('nan')

    # ---------------- heat
    H = 0.0
    for nm in INL + ['outlet']:
        H += float(np.sum(phi[sl(nm)] * CP * (Tb[sl(nm)] - Tamb))) * full
    m['H_net_out_W'] = H
    m['Q_air_heat_W'] = md_out * CP * (m['T_exhaust_massavg_C'] - p['T_amb'])
    if c.has('wallHeatFlux'):
        whf = c.lat('wallHeatFlux')
        Qw = {nm: float(np.sum(whf[sl(nm)] * area[sl(nm)])) for nm in t.patch_order if t.patches[nm][0] == 'wall'}
        m['Q_conv_by_patch_W'] = Qw
        m['Q_conv_total_W'] = float(sum(Qw.values()))
        at_c = c.cell('alphat') if c.has('alphat') else np.zeros(t.ncell)
        Qd = 0.0
        for nm in INL:
            s_ = sl(nm)
            own_ = t.owner[s_]
            dn_ = np.abs((t.f_rc[s_] - phpost.c_r3(t)[own_]) * t.f_nr[s_] + (t.f_zc[s_] - phpost.c_z3(t)[own_]) * t.f_nz[s_])
            kk = phpost.kappa_air(Tb[s_]) + CP * at_c[own_]
            Qd += float(np.sum(kk * (Tc[own_] - Tb[s_]) / dn_ * area[s_]))
        m['Q_cond_out_openings_W'] = Qd
        m['energy_imbalance_W'] = m['Q_conv_total_W'] - H - Qd
        m['energy_imbalance_pct'] = 100.0 * m['energy_imbalance_W'] / m['Q_conv_total_W']
        H_in = -sum(float(np.sum(phi[sl(nm)] * CP * (Tb[sl(nm)] - Tamb))) * full for nm in INL)
        m['H_in_openings_W'] = H_in
        m['T_exhaust_from_wall_heat_C'] = p['T_amb'] + (m['Q_conv_total_W'] - Qd + H_in) / (md_out * CP)
        m['T_makeup_C'] = p['T_amb'] if p.get('T_makeup') is None else p['T_makeup']
        m['Q_air_heat_in_lid_W'] = m['Q_conv_total_W'] - Qd
    qr = phpost.applied_qabs(c)
    Qr = {nm: float(np.sum(qr[sl(nm)] * area[sl(nm)])) for nm in t.patch_order if t.patches[nm][0] == 'wall'}
    m['Q_rad_abs_by_patch_W'] = Qr
    m['Q_rad_emit_pan_W'] = -(Qr.get('pan_floor', 0.0) + Qr.get('pan_wall', 0.0) + Qr.get('pan_rim', 0.0))
    if 'Q_conv_by_patch_W' in m:
        Qw = m['Q_conv_by_patch_W']
        m['glass_balance_residual_W'] = Qr.get('glass', 0.0) - Qw.get('glass', 0.0) - m['Q_glass_to_room_W']
    # radiation that reaches the inside of the basket through the (radiatively transparent) cone layer
    m['Q_rad_abs_inside_module_W'] = sum(Qr.get(nm, 0.0) for nm in ('flange_top', 'tray_top', 'cart_wall'))

    # ---------------- fume scalar
    S_emit = phcase.mdot_out(p)
    cap = float(np.sum(phi[o] * sb[o])) * full
    m['s_exhaust_massavg'] = cap / md_out
    esc = 0.0
    nut_b = c.lat('nut', default=0.0) if c.has('nut') else np.zeros(t.n_lat)
    for nm in INL:
        key = {'makeup_inlet': 'makeup', 'rim_inlet': 'seep', 'ring_inlet': 'ring'}[nm]
        s_ = sl(nm)
        f = phi[s_]
        ec = float(np.sum(np.maximum(f, 0.0) * sb[s_])) * full
        own_ = t.owner[s_]
        dn_ = np.abs((t.f_rc[s_] - phpost.c_r3(t)[own_]) * t.f_nr[s_] + (t.f_zc[s_] - phpost.c_z3(t)[own_]) * t.f_nz[s_])
        Deff = phpost.mu_air(Tb[s_]) / p['Sc'] + rho_b[s_] * nut_b[s_] / p['Sct']
        ed = float(np.sum(Deff * (sc[own_] - sb[s_]) / dn_ * area[s_]))
        m['escape_%s_pct' % key] = 100.0 * (ec + ed) / S_emit
        esc += ec + ed
    m['capture_pct'] = 100.0 * cap / S_emit
    m['scalar_imbalance_pct'] = 100.0 * (S_emit - cap - esc) / S_emit
    m['s_glass_areaavg'] = _wavg(sb[g], area[g])
    m['s_glass_max'] = float(sb[g].max())
    m['s_dome_volavg'] = _wavg(sc[dome], t.c_vol[dome])
    m['s_dome_max'] = float(sc[dome].max())
    low = dome & (cz < p['dish_z'])
    m['s_dome_below_dish_volavg'] = _wavg(sc[low], t.c_vol[low])

    # ---------------- water vapour (0.3 g/s from the pan floor, carried like the fume scalar)
    rho_c = c.rho_cells()
    Y, pv, RH, Td = humid(p, sc, Tc - 273.15)
    wdm = rho_c * t.c_vol
    m['RH_dome_massavg_pct'] = 100.0 * _wavg(RH[dome], wdm[dome])
    m['RH_dome_max_pct'] = 100.0 * float(RH[dome].max())
    wm = _wavg(mixing_ratio(p, sc)[dome], wdm[dome])
    xm = wm / (wm + EPS_W)
    m['dewpoint_dome_mean_C'] = float(dew_point_w(xm * p['p_amb']))
    m['RH_dome_at_mean_state_pct'] = 100.0 * float(xm * p['p_amb'] / p_sat_w(m['T_dome_volavg_C']))
    m['dome_volume_above_saturation_pct'] = 100.0 * float(np.sum(t.c_vol[dome & (RH > 1.0)]) / np.sum(t.c_vol[dome]))
    m['dewpoint_dome_max_C'] = float(Td[dome].max())
    m['vapour_massfrac_dome_mean'] = float(wm / (1.0 + wm))
    m['vapour_mixing_ratio_dome_mean'] = float(wm)
    m['vapour_molefrac_dome_mean'] = float(xm)
    m['humidity_method'] = ('passive scalar as a mixing ratio w = w_amb + s * water / mdot (kg water / kg dry air), '
                            'x_v = w / (w + 0.622), IAPWS-IF97 saturation line (as final_results.md after its review)')
    _, _, RHi, Tdi = humid(p, m['s_cart_inlet_massavg'], m['T_cart_inlet_massavg_C'])
    m['RH_cart_inlet_pct'] = 100.0 * float(RHi)
    m['dewpoint_cart_inlet_C'] = float(Tdi)
    _, _, RHo, Tdo = humid(p, m['s_exhaust_massavg'], m['T_exhaust_massavg_C'])
    m['RH_exhaust_pct'] = 100.0 * float(RHo)
    m['dewpoint_exhaust_C'] = float(Tdo)
    ps_ex = p_sat_w(m['T_exhaust_massavg_C'])
    w_sat_ex = EPS_W * ps_ex / (p['p_amb'] - ps_ex)
    w_amb = float(mixing_ratio(p, 0.0))
    cap_gs = md_out * max(w_sat_ex - w_amb, 0.0) * 1e3
    m['water_exhaust_can_carry_gs'] = min(cap_gs, p['water_gs'])
    m['water_must_condense_gs'] = max(p['water_gs'] - cap_gs, 0.0)
    m['latent_heat_of_condensate_W'] = m['water_must_condense_gs'] * 1e-3 * 2.40e6
    marg = {}
    for nm in t.patch_order:
        if t.patches[nm][0] != 'wall':
            continue
        s_ = sl(nm)
        own_ = t.owner[s_]
        _, _, _, Tdw = humid(p, sc[own_], Tc[own_] - 273.15)
        mg = (Tb[s_] - 273.15) - Tdw
        i = int(np.argmin(mg))
        marg[nm] = dict(min_margin_K=float(mg[i]), at_rz_mm=[float(t.f_rc[s_][i] * 1e3), float(t.f_zc[s_][i] * 1e3)],
                        wall_T_C=float(Tb[s_][i] - 273.15), dewpoint_C=float(Tdw[i]),
                        area_below_dewpoint_pct=float(100.0 * np.sum(area[s_][mg < 0]) / np.sum(area[s_])))
    m['condensation_margin_by_wall'] = marg
    m['condensation_margin_glass_K'] = marg['glass']['min_margin_K']
    m['condensation_margin_min_dome_walls_K'] = min(marg[nm]['min_margin_K'] for nm in
                                                    ('glass', 'rim_seal', 'cap', 'basket_out', 'flange_bottom', 'tray_bottom', 'nut'))

    # ---------------- air change of the dome
    Qv_hot = md_out / _wavg(rho_c[dome], t.c_vol[dome])
    m['air_change_time_nominal_s'] = m['V_dome_L'] / m['Q_out_Ls']
    m['air_change_time_hot_s'] = m['V_dome_L'] * 1e-3 / Qv_hot
    m['removal_effectiveness'] = 1.0 / m['s_dome_volavg'] if m['s_dome_volavg'] > 0 else float('nan')
    m['Q_effective_dome_Ls'] = m['Q_out_Ls'] * m['removal_effectiveness']
    m['air_change_time_effective_s'] = m['air_change_time_nominal_s'] * m['s_dome_volavg']

    # ---------------- wall jet along the glass (first-cell tangential velocity, outward = +)
    own_g = t.owner[g]
    nr, nz_ = t.f_nr[g], t.f_nz[g]
    ut = Uc[own_g, 0] * nz_ - Uc[own_g, 2] * nr
    rg = t.f_rc[g] * 1e3
    order = np.argsort(rg)
    rg_s, ut_s = rg[order], ut[order]
    m['glass_ut_profile'] = [[float(a), float(b)] for a, b in zip(rg_s[::3], ut_s[::3])]
    after = rg_s > d['r_exit'] + 1.0
    rev = np.nonzero(after & (ut_s <= 0.0))[0]
    m['walljet_attached_to_r_mm'] = float(rg_s[rev[0]]) if len(rev) else float(rg_s[after].max())
    m['walljet_attached_full_length'] = bool(len(rev) == 0)
    m['walljet_attached_to_z_mm'] = float(Gl.under(min(m['walljet_attached_to_r_mm'], p['fin_r'])))
    jp = {}
    zc_ = Gl.zc
    for rq in (80.0, 90.0, 100.0, 110.0, 120.0):
        dist = Gl.Ri - np.hypot(cr, cz - zc_)
        ang = np.abs(np.arctan2(cr, cz - zc_) - math.atan2(rq, Gl.under(rq) - zc_))
        selj = (dist > 0) & (dist < 12.0) & (ang < 1.2 / Gl.Ri) & dome
        jp['%d' % rq] = float(np.linalg.norm(Uc[selj], axis=1).max()) if selj.any() else float('nan')
    m['walljet_peak_speed_ms_at_r'] = jp

    # ---------------- inflow through the cone layer (outer face), share by slant position
    fi = np.arange(t.n_int)
    a_ = t.rz[t.f_edge[fi, 0]] * 1e3
    b_ = t.rz[t.f_edge[fi, 1]] * 1e3

    def on_line(P, A, B):
        ab = np.array(B) - np.array(A)
        L_ = np.hypot(*ab)
        s_ = ((P[:, 0] - A[0]) * ab[0] + (P[:, 1] - A[1]) * ab[1]) / L_
        dd = np.abs((P[:, 0] - A[0]) * ab[1] - (P[:, 1] - A[1]) * ab[0]) / L_
        return (dd < 1e-4) & (s_ > -1e-4) & (s_ < L_ + 1e-4), s_ / L_
    oa, sa = on_line(a_, o_top, o_bot)
    ob, sb2 = on_line(b_, o_top, o_bot)
    fo = fi[oa & ob]
    fl_ = np.abs(phi[fo]) * full / md_out
    pos = 0.5 * (sa[oa & ob] + sb2[oa & ob])
    m['band_inflow_check'] = float(fl_.sum())
    m['band_inflow_upper_half_pct'] = float(100.0 * fl_[pos < 0.5].sum() / max(fl_.sum(), 1e-30))
    m['band_face_velocity_mean_ms'] = float(md_out / np.mean(rho_c[reg['layer']]) / (d['cone_area_cm2'] * 1e-4))

    # ---------------- stream function: make-up streamline reach and short-circuit
    psi, err = c.stream_function()
    m['psi_closure_err_rel'] = float(err / md_out)
    m.update(makeup_paths(c, p, psi, md_out, d))
    m['ncells'] = int(t.ncell)
    m['time'] = c.time
    return m


def makeup_paths(c, p, psi, md_out, d, n=200):
    """Contours of the Stokes stream function from each fresh-air inlet (hub annulus; hole ring if present), n equal
    mass slices in total (shared by mass flow), followed until they first enter the basket (the cone layer or the
    module interior).  Recorded per slice: largest radius and lowest height before the entry.
    Short-circuit (as final_results.md): a slice that never gets beyond r 90 mm."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import phplot
    t = c.t
    tri = phplot._triangulation(t)
    res = dict(rmax=[], zmin=[], w=[], entry=[], src=[])
    INL = [nm for nm in ('makeup_inlet', 'ring_inlet') if t.has(nm)]
    phi = c.lat('phi')
    q_in = {nm: -float(np.sum(phi[t.patch_slice(nm)])) for nm in INL}
    tot = sum(q_in.values())
    fig, ax = plt.subplots()
    for nm in INL:
        nn = max(10, int(round(n * q_in[nm] / tot)))
        nodes = np.unique(t.f_edge[t.patch_slice(nm)].ravel())
        lo, hi = psi[nodes].min(), psi[nodes].max()
        levels = lo + (hi - lo) * (np.arange(nn) + 0.5) / nn
        P_in = np.column_stack([t.f_rc[t.patch_slice(nm)], t.f_zc[t.patch_slice(nm)]]) * 1e3
        cs = ax.tricontour(tri, psi, levels=np.sort(levels))
        for segs in cs.allsegs:
            best, dbest = None, np.inf
            for sg in segs:
                dd = np.min(np.hypot(sg[[0, -1], 0][:, None] - P_in[None, :, 0], sg[[0, -1], 1][:, None] - P_in[None, :, 1]))
                if dd < dbest:
                    best, dbest = sg, dd
            res['src'].append(nm)
            res['w'].append(q_in[nm] / nn / tot)
            if best is None or dbest > 2.0:
                res['rmax'].append(np.nan), res['zmin'].append(np.nan), res['entry'].append([np.nan, np.nan])
                continue
            if np.hypot(best[0, 0] - P_in[:, 0], best[0, 1] - P_in[:, 1]).min() > np.hypot(best[-1, 0] - P_in[:, 0], best[-1, 1] - P_in[:, 1]).min():
                best = best[::-1]
            rg = ig.regions(p, best[:, 0], best[:, 1])
            inside = rg['module'] | rg['layer']
            k = int(np.argmax(inside)) if inside.any() else len(best)
            seg = best[:max(k, 2)]
            res['rmax'].append(seg[:, 0].max())
            res['zmin'].append(seg[:, 1].min())
            res['entry'].append(list(best[k]) if inside.any() else [np.nan, np.nan])
        ax.cla()
    plt.close(fig)
    rmax, zmin, w = np.array(res['rmax']), np.array(res['zmin']), np.array(res['w'])
    ok = np.isfinite(rmax)
    wn = w[ok] / w[ok].sum()
    out = {}
    out['makeup_paths_n'] = int(ok.sum())
    out['makeup_paths_rmax_mm'] = [float(x) for x in rmax]
    out['makeup_paths_zmin_mm'] = [float(x) for x in zmin]
    out['makeup_paths_entry_rz_mm'] = [[float(a), float(b)] for a, b in res['entry']]
    out['makeup_paths_source'] = res['src']
    for thr in (80, 90, 100, 110, 120):
        out['makeup_frac_rmax_below_%d_pct' % thr] = float(100.0 * np.sum(wn * (rmax[ok] < thr)))
    out['short_circuit_pct'] = out['makeup_frac_rmax_below_90_pct']
    rx = d['r_exit']
    out['short_circuit_rel_exit14_pct'] = float(100.0 * np.sum(wn * (rmax[ok] < rx + 14.0)))
    out['makeup_frac_beyond_r120_pct'] = float(100.0 * np.sum(wn * (rmax[ok] >= 120.0)))
    out['makeup_frac_below_dish_pct'] = float(100.0 * np.sum(wn * (zmin[ok] < p['dish_z'])))
    out['makeup_frac_below_dish10_pct'] = float(100.0 * np.sum(wn * (zmin[ok] < p['dish_z'] - 10.0)))
    out['makeup_frac_r120_or_below_dish_pct'] = float(100.0 * np.sum(wn * ((rmax[ok] >= 120.0) | (zmin[ok] < p['dish_z']))))
    out['makeup_frac_below_rim_pct'] = float(100.0 * np.sum(wn * (zmin[ok] < p['seat_z'])))
    out['makeup_zmin_lowest_mm'] = float(np.nanmin(zmin))
    return out


# ----------------------------------------------------------------------------------------------------
def finish_case(name, case, p, a, hist, rad_hist, rad, t0):
    td = phfoam.latest_time(case)
    has_mean = os.path.exists(os.path.join(case, td, 'TMean'))
    m = metrics(case, p, mean=has_mean)
    m['fields'] = 'iteration-averaged over the final %d iterations' % a.it_final if has_mean else 'last iteration'
    snap = metrics(case, p, mean=False)
    m['snapshot_last_iteration'] = {k: snap[k] for k in ('T_exhaust_massavg_C', 'T_glass_areaavg_C', 'T_glass_max_C', 'p_dome_volavg_Pa',
                                                         'p_least_negative_glass_or_rim_Pa', 'Q_makeup_Ls', 'Q_seep_Ls', 'Q_ring_Ls',
                                                         'capture_pct', 's_dome_volavg', 's_glass_areaavg', 'short_circuit_pct',
                                                         'makeup_frac_r120_or_below_dish_pct', 'energy_imbalance_pct')}
    m['name'] = name
    m['params'] = {k: p[k] for k in sorted(ig.FIXDEF) if k in p}
    m['params'].update({k: p[k] for k in ('Q_Ls', 'T_floor', 'T_wall', 'lift', 'seep_mode', 'seep_Ls', 'refine', 'radiation', 'T_makeup')})
    m['geometry'] = ig.describe(p)
    m['stage_history'] = hist
    m['radiation_history'] = rad_hist
    if rad is not None:
        m['viewfactor_quality'] = rad.quality
    arr = phpost.parse_log(os.path.join(case, 'log.solver'))
    nlast = min(200, len(arr['time']))
    m['residuals_final'] = {k: float(v[-1]) for k, v in arr.items() if k != 'time' and len(v)}
    m['residuals_max_last200'] = {k: float(np.nanmax(v[-nlast:])) for k, v in arr.items() if k != 'time' and len(v)}
    m['iterations'] = int(round(float(td)))
    for mon, key, col, off in (('mon_outlet', 'T_exhaust', 1, 273.15), ('mon_glass', 'T_glass', 1, 273.15), ('mon_glass', 's_glass', 2, 0.0)):
        cols, dat = phpost.read_monitor(case, mon)
        if dat is not None and len(dat) > 10:
            last = dat[dat[:, 0] > dat[-1, 0] - a.it_final]
            m['monitor_%s_last_mean' % key] = float(last[:, col].mean() - off)
            m['monitor_%s_last_pk2pk' % key] = float(last[:, col].max() - last[:, col].min())
    cols, dat = phpost.read_monitor(case, 'mon_aw_phi')
    if dat is not None and len(dat) > 10:
        last = dat[dat[:, 0] > dat[-1, 0] - a.it_final]
        tt = phpost.Case(case, p).t
        q = -last[:, 1] * tt.full / phcase.rho_amb(p) * 1e3
        m['monitor_Q_makeup_last_pk2pk_Ls'] = float(q.max() - q.min())
    m['wall_time_s'] = time.time() - t0
    mf = os.path.join(case, 'metrics.json')
    if getattr(a, 'post_only', False) and os.path.exists(mf):
        old = json.load(open(mf))
        m['wall_time_s'] = old.get('wall_time_s', m['wall_time_s'])
        m['postprocessed_again'] = 'metrics recomputed from the stored fields (%s)' % time.strftime('%Y-%m-%d %H:%M')
    with open(mf, 'w') as fh:
        json.dump(m, fh, indent=1, sort_keys=True, default=float)
    print('[%s] done in %.0f s: T_exh %.1f C (cart in %.1f), glass %.1f C (max %.1f), dome %.2f Pa, makeup %.2f / ring %.2f / seep %.3f L/s, '
          'short-circuit %.0f %%, r120|below dish %.0f %%, flushing %.2f L/s, dew %.0f C, capture %.1f %%, mass %.3f %%, energy %.2f %%, scalar %.2f %%'
          % (name, m['wall_time_s'], m['T_exhaust_massavg_C'], m['T_cart_inlet_massavg_C'], m['T_glass_areaavg_C'], m['T_glass_max_C'],
             m['p_dome_volavg_Pa'], m['Q_makeup_Ls'], m['Q_ring_Ls'], m['Q_seep_Ls'], m['short_circuit_pct'],
             m['makeup_frac_r120_or_below_dish_pct'], m['Q_effective_dome_Ls'], m['dewpoint_dome_mean_C'],
             m['capture_pct'], m['mass_imbalance_pct'], m.get('energy_imbalance_pct', float('nan')), m['scalar_imbalance_pct']), flush=True)
    return m
