"""
PanHalo V2 - post-processing of the FINAL-geometry cases (cases/final_*).

Coordinates are the document frame of the design documents: z = 0 at the glass top surface at the
hole edge (r 46 mm), z up, r and z in mm.  Every number is evaluated in Python from the written
OpenFOAM fields (iteration-averaged means where present) on the 2-D topology of the wedge mesh.
"""
import json
import math
import os
import time

import numpy as np

import phcase
import phfoam
import phgeom
import phpost

G = phcase.G
M_W, M_A = 18.015, 28.96
CP = phcase.CP_AIR


def _wavg(x, w):
    return float(np.sum(x * w) / np.sum(w))


# ---- saturation line of water, IAPWS-IF97 region 4 (review fix: the Magnus fit of phpost.p_sat is valid only
# below about 50 C; it over-predicts p_sat by 3 % at 100 C, 7 % at 150 C and 15 % at 230 C, which under-stated the
# RH of the hot dome air).  phpost.p_sat is left unchanged for the provisional cases (all their humidity numbers
# are below 60 C, where the two agree within 0.5 %).
_IF97 = (0.11670521452767e4, -0.72421316703206e6, -0.17073846940092e2, 0.12020824702470e5, -0.32325550322333e7,
         0.14915108613530e2, -0.48232657361591e4, 0.40511340542057e6, -0.23855557567849, 0.65017534844798e3)
EPS_W = M_W / M_A


def p_sat_w(Tc):
    """Saturation pressure of water (Pa) at Tc (C), IAPWS-IF97 eq. 30, 0.01..373.9 C."""
    n = _IF97
    T = np.clip(np.asarray(Tc, float) + 273.15, 273.16, 647.096)
    th = T + n[8] / (T - n[9])
    A = th * th + n[0] * th + n[1]
    B = n[2] * th * th + n[3] * th + n[4]
    C = n[5] * th * th + n[6] * th + n[7]
    return (2.0 * C / (-B + np.sqrt(B * B - 4.0 * A * C))) ** 4 * 1e6


def dew_point_w(pv):
    """Dew point (C) = saturation temperature at the vapour partial pressure pv (Pa), IAPWS-IF97 eq. 31;
    Magnus (over water) below 611.66 Pa."""
    n = _IF97
    pv = np.asarray(pv, float)
    ps = np.clip(pv, 611.657, 22.064e6) * 1e-6
    b = ps ** 0.25
    E = b * b + n[2] * b + n[5]
    F = n[0] * b * b + n[3] * b + n[6]
    G = n[1] * b * b + n[4] * b + n[7]
    D = 2.0 * G / (-F - np.sqrt(F * F - 4.0 * E * G))
    T = 0.5 * (n[9] + D - np.sqrt((n[9] + D) ** 2 - 4.0 * (n[8] + n[9] * D))) - 273.15
    return np.where(pv < 611.657, phpost.dew_point(pv), T)


def mixing_ratio(p, s):
    """Water mixing ratio w (kg water per kg dry air) from the passive scalar.  The CFD carrier is dry air (the
    water adds no mass), and s is the scalar per unit carrier mass with s = 1 the fully mixed exhaust, so
    s * water / mdot_out is a mixing ratio, not a mass fraction (review fix: the original code added it to the
    mass fraction and had to cap the result at 0.9)."""
    pv_amb = p['RH_amb'] * p_sat_w(p['T_amb'])
    w_amb = EPS_W * pv_amb / (p['p_amb'] - pv_amb)
    dw = p['water_gs'] * 1e-3 / phcase.mdot_out(p)
    return np.maximum(w_amb + np.asarray(s, float) * dw, 0.0)


def humid(p, s, T_C, p_abs=None):
    """Water vapour from the passive fume scalar (see mixing_ratio).
    Returns (mass fraction Y = w / (1 + w), partial pressure pv, RH at the local temperature, dew point C)."""
    p_abs = p['p_amb'] if p_abs is None else p_abs
    w = mixing_ratio(p, s)
    x = w / (w + EPS_W)
    pv = x * p_abs
    RH = pv / p_sat_w(np.asarray(T_C, float))
    return w / (1.0 + w), pv, RH, dew_point_w(pv)


def regions(p, rr, zz):
    """Masks (mm coordinates) of the dome, the make-up path (annulus + slot), the module interior, the rim gap."""
    d = phgeom.final_derived(p)
    fl = np.vectorize(d['floor'])(np.clip(rr, 0, p['cap_r']))
    makeup = (rr < p['cap_r']) & (zz > fl)
    if p['cap_lip'] > 0:
        G = d['G']
        ext = (rr >= p['cap_r']) & (rr < d['r_exit']) & (zz > np.array([G.under(x) for x in np.clip(rr, 0, 139)]) - p['slot_h_exit'])
        makeup |= ext
    module = (rr < p['basket_r']) & (zz < fl) & (zz > p['tray_z'])
    gap = (rr > d['r_pan_in'] - 1e-6) & (zz < p['seat_z'])
    dome = ~makeup & ~module & ~gap
    return dict(dome=dome, makeup=makeup, module=module, gap=gap)


def metrics(case_dir, p, time_=None, mean=False):
    c = phpost.Case(case_dir, p, time_, mean)
    t = c.t
    d = phgeom.final_derived(p)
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
    reg = regions(p, cr, cz)
    dome = reg['dome']

    # ---------------- flows
    md_out = float(np.sum(phi[sl('outlet')]) * full)
    m['mdot_out_gs'] = md_out * 1e3
    m['Q_out_Ls'] = md_out / ra * 1e3
    tot_in = 0.0
    for nm, key in (('makeup_inlet', 'makeup'), ('rim_inlet', 'seep')):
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
    m['split_makeup_pct'] = 100.0 * m['Q_makeup_Ls'] / (m['Q_makeup_Ls'] + m['Q_seep_Ls'])
    m['split_seep_pct'] = 100.0 - m['split_makeup_pct']
    m['mass_imbalance_pct'] = 100.0 * (tot_in - md_out) / md_out
    A_exit = 2 * math.pi * d['r_exit'] * 1e-3 * p['slot_h_exit'] * 1e-3
    m['u_slot_exit_bulk_ms'] = m['Q_makeup_Ls'] * 1e-3 / A_exit
    m['A_slot_exit_cm2'] = A_exit * 1e4
    sel = (np.abs(cr - d['r_exit']) < 0.6) & (cz > d['z_exit_floor']) & (cz < d['z_exit_roof'])
    m['u_slot_exit_peak_ms'] = float(np.linalg.norm(Uc[sel], axis=1).max()) if sel.any() else float('nan')

    # ---------------- pressures (gauge = relative to the hydrostatic ambient at the same height)
    m['V_dome_L'] = float(np.sum(t.c_vol[dome]) * 1e3)
    m['p_dome_volavg_Pa'] = _wavg(pg_c[dome], t.c_vol[dome])
    m['p_dome_max_Pa'] = float(pg_c[dome].max())
    m['p_dome_min_Pa'] = float(pg_c[dome].min())
    for nm, key in (('glass', 'glass'), ('rim_seal', 'rimseal'), ('pan_wall', 'panwall')):
        s_ = np.arange(t.n_lat)[sl(nm)]
        if nm == 'rim_seal':
            # rim faces inside the pan only (the land over the seat gap belongs to the leak channel)
            s_ = s_[t.f_rc[s_] * 1e3 < d['r_pan_in'] - 1e-6]
        m['p_%s_areaavg_Pa' % key] = _wavg(pg_b[s_], area[s_])
        m['p_%s_max_Pa' % key] = float(pg_b[s_].max())
        i = int(np.argmax(pg_b[s_]))
        m['p_%s_max_at_rz_mm' % key] = [float(t.f_rc[s_][i] * 1e3), float(t.f_zc[s_][i] * 1e3)]
    m['p_least_negative_glass_or_rim_Pa'] = max(m['p_glass_max_Pa'], m['p_rimseal_max_Pa'])
    s_ = sl('rim_inlet')
    m['p_rim_opening_inner_Pa'] = None
    inner = (np.abs(cr - d['r_pan_in']) < 1.0) & (cz > d['z_pr'] - 3.0) & (cz < p['seat_z'] + 0.01) & dome
    if inner.any():
        m['p_rim_opening_inner_Pa'] = _wavg(pg_c[inner], t.c_vol[inner])
    o = sl('outlet')
    u_out = phi[o] / (rho_b[o] * A_w[o])
    m['p_outlet_static_Pa'] = _wavg(pg_b[o], area[o])
    m['p_outlet_total_Pa'] = _wavg(pg_b[o] + 0.5 * rho_b[o] * u_out ** 2, phi[o])
    # make-up inlet static pressure (the porous entry loss sits just below it)
    mi = sl('makeup_inlet')
    m['p_makeup_inlet_static_Pa'] = _wavg(pg_b[mi], area[mi])
    # pressure at the pack outer face and across the pack (cells next to the embedded lines)
    band_out = (np.abs(cr - (p['basket_r'] + 1.0)) < 1.0) & (cz < p['band_top']) & (cz > p['band_bot'])
    pk_o = (cr > p['pack_ro']) & (cr < d['R_bi']) & (cz < p['band_top']) & (cz > p['pack_bot'])
    core = (cr < p['pack_ri'] - 1.0) & (cz > p['pack_bot']) & (cz < p['pack_top'])
    m['p_outside_band_Pa'] = _wavg(pg_c[band_out], t.c_vol[band_out])
    m['p_pack_outer_gap_Pa'] = _wavg(pg_c[pk_o], t.c_vol[pk_o])
    m['p_core_Pa'] = _wavg(pg_c[core], t.c_vol[core])
    m['dp_band_Pa'] = m['p_outside_band_Pa'] - m['p_pack_outer_gap_Pa']
    m['dp_pack_Pa'] = m['p_pack_outer_gap_Pa'] - m['p_core_Pa']
    m['dp_room_to_outlet_static_Pa'] = -m['p_outlet_static_Pa']

    # ---------------- temperatures
    m['T_exhaust_massavg_C'] = _wavg(Tb[o], phi[o]) - 273.15
    m['T_exhaust_max_C'] = float(Tb[o].max()) - 273.15
    # cartridge inlet = pack outer face (embedded line r = pack_ro): internal faces, upwind cell value
    fi = np.arange(t.n_int)
    on = (np.abs(t.f_rc[fi] * 1e3 - p['pack_ro']) < 1e-3) & (np.abs(t.f_nz[fi]) < 1e-6)
    fi = fi[on]
    ph = phi[fi]
    own, nei = t.owner[fi], t.neigh[fi]
    up = np.where(ph > 0, own, nei)
    flux_in = np.abs(ph)
    Tin = Tc[up]
    m['T_cart_inlet_massavg_C'] = _wavg(Tin, flux_in) - 273.15
    m['T_cart_inlet_max_C'] = float(Tin[flux_in > 1e-3 * flux_in.max()].max()) - 273.15
    m['s_cart_inlet_massavg'] = _wavg(sc[up], flux_in)
    m['pack_inlet_flux_check'] = float(np.sum(flux_in) * full / md_out)
    zf = t.f_zc[fi] * 1e3
    m['pack_inflow_z_profile'] = [[float(z), float(q)] for z, q in zip(zf[np.argsort(zf)], (flux_in * full / md_out)[np.argsort(zf)])]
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
    for nm in ('hub', 'nut', 'cap', 'rim_seal', 'tray', 'basket_out', 'band', 'cart_wall'):
        s_ = sl(nm)
        m['T_%s_areaavg_C' % nm] = _wavg(Tb[s_], area[s_]) - 273.15
        m['T_%s_max_C' % nm] = float(Tb[s_].max()) - 273.15
    # the cap: slot-floor part (r <= cap_r, top side) and its outer edge separately
    s_ = sl('cap')
    top = (t.f_rc[s_] * 1e3 < p['cap_r'] - 0.05) & (t.f_rc[s_] * 1e3 > p['ann_ro'] - 0.05)
    m['T_cap_slotfloor_areaavg_C'] = _wavg(Tb[s_][top], area[s_][top]) - 273.15
    m['T_cap_edge_max_C'] = float(Tb[s_][~top].max()) - 273.15 if (~top).any() else float('nan')
    m['T_dome_volavg_C'] = _wavg(Tc[dome], t.c_vol[dome]) - 273.15
    m['T_dome_max_C'] = float(Tc[dome].max()) - 273.15
    m['T_gas_max_C'] = float(Tc.max()) - 273.15
    mk = reg['makeup']
    sx = (np.abs(cr - (d['r_exit'] - 1.0)) < 1.0) & (cz > d['z_exit_floor'] - 0.5) & (cz < d['z_exit_roof'] + 0.5)
    m['T_slot_exit_air_C'] = _wavg(Tc[sx], t.c_vol[sx]) - 273.15 if sx.any() else float('nan')

    # ---------------- heat
    inl = ['makeup_inlet', 'rim_inlet']
    H = 0.0
    for nm in inl + ['outlet']:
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
        for nm in inl:
            s_ = sl(nm)
            own_ = t.owner[s_]
            dn = np.abs((t.f_rc[s_] - phpost.c_r3(t)[own_]) * t.f_nr[s_] + (t.f_zc[s_] - phpost.c_z3(t)[own_]) * t.f_nz[s_])
            kk = phpost.kappa_air(Tb[s_]) + CP * at_c[own_]
            Qd += float(np.sum(kk * (Tc[own_] - Tb[s_]) / dn * area[s_]))
        m['Q_cond_out_openings_W'] = Qd
        m['energy_imbalance_W'] = m['Q_conv_total_W'] - H - Qd
        m['energy_imbalance_pct'] = 100.0 * m['energy_imbalance_W'] / m['Q_conv_total_W']
        # enthalpy brought in through the openings relative to the room (non-zero only with warm make-up air, T_makeup)
        H_in = -sum(float(np.sum(phi[sl(nm)] * CP * (Tb[sl(nm)] - Tamb))) * full for nm in inl)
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

    # ---------------- fume scalar
    S_emit = phcase.mdot_out(p)
    cap = float(np.sum(phi[o] * sb[o])) * full
    m['s_exhaust_massavg'] = cap / md_out
    esc = 0.0
    nut_b = c.lat('nut', default=0.0) if c.has('nut') else np.zeros(t.n_lat)
    for nm, key in (('makeup_inlet', 'makeup'), ('rim_inlet', 'seep')):
        s_ = sl(nm)
        f = phi[s_]
        ec = float(np.sum(np.maximum(f, 0.0) * sb[s_])) * full
        own_ = t.owner[s_]
        dn = np.abs((t.f_rc[s_] - phpost.c_r3(t)[own_]) * t.f_nr[s_] + (t.f_zc[s_] - phpost.c_z3(t)[own_]) * t.f_nz[s_])
        Deff = phpost.mu_air(Tb[s_]) / p['Sc'] + rho_b[s_] * nut_b[s_] / p['Sct']
        ed = float(np.sum(Deff * (sc[own_] - sb[s_]) / dn * area[s_]))
        m['escape_%s_pct' % key] = 100.0 * (ec + ed) / S_emit
        esc += ec + ed
    m['capture_pct'] = 100.0 * cap / S_emit
    m['scalar_imbalance_pct'] = 100.0 * (S_emit - cap - esc) / S_emit
    m['s_glass_areaavg'] = _wavg(sb[g], area[g])
    m['s_glass_max'] = float(sb[g].max())
    m['s_dome_volavg'] = _wavg(sc[dome], t.c_vol[dome])
    m['s_dome_max'] = float(sc[dome].max())

    # ---------------- water vapour (0.3 g/s from the pan floor, carried like the fume scalar)
    rho_c = c.rho_cells()
    Y, pv, RH, Td = humid(p, sc, Tc - 273.15)
    wdm = rho_c * t.c_vol                    # carrier (dry-air) mass of each cell
    m['RH_dome_massavg_pct'] = 100.0 * _wavg(RH[dome], wdm[dome])
    m['RH_dome_max_pct'] = 100.0 * float(RH[dome].max())
    wm = _wavg(mixing_ratio(p, sc)[dome], wdm[dome])          # dry-air-mass mean mixing ratio
    xm = wm / (wm + EPS_W)
    m['dewpoint_dome_mean_C'] = float(dew_point_w(xm * p['p_amb']))
    m['RH_dome_at_mean_state_pct'] = 100.0 * float(xm * p['p_amb'] / p_sat_w(m['T_dome_volavg_C']))
    m['dome_volume_above_saturation_pct'] = 100.0 * float(np.sum(t.c_vol[dome & (RH > 1.0)]) / np.sum(t.c_vol[dome]))
    m['dewpoint_dome_max_C'] = float(Td[dome].max())
    m['vapour_massfrac_dome_mean'] = float(wm / (1.0 + wm))
    m['vapour_mixing_ratio_dome_mean'] = float(wm)
    m['vapour_molefrac_dome_mean'] = float(xm)
    m['humidity_method'] = ('passive scalar as a mixing ratio w = w_amb + s * water / mdot (kg water / kg dry air), '
                            'x_v = w / (w + 0.622), IAPWS-IF97 saturation line (review fix; no cap)')
    _, _, RHi, Tdi = humid(p, m['s_cart_inlet_massavg'], m['T_cart_inlet_massavg_C'])
    m['RH_cart_inlet_pct'] = 100.0 * float(RHi)
    m['dewpoint_cart_inlet_C'] = float(Tdi)
    _, _, RHo, Tdo = humid(p, m['s_exhaust_massavg'], m['T_exhaust_massavg_C'])
    m['RH_exhaust_pct'] = 100.0 * float(RHo)
    m['dewpoint_exhaust_C'] = float(Tdo)
    # water mass balance (review): how much of the evaporated water the exhaust can carry away as vapour at its
    # (dry-model) temperature; the rest must condense inside the lid, releasing latent heat this model omits
    ps_ex = p_sat_w(m['T_exhaust_massavg_C'])
    w_sat_ex = EPS_W * ps_ex / (p['p_amb'] - ps_ex)
    w_amb = float(mixing_ratio(p, 0.0))
    cap_gs = md_out * max(w_sat_ex - w_amb, 0.0) * 1e3
    m['water_exhaust_can_carry_gs'] = min(cap_gs, p['water_gs'])
    m['water_must_condense_gs'] = max(p['water_gs'] - cap_gs, 0.0)
    m['latent_heat_of_condensate_W'] = m['water_must_condense_gs'] * 1e-3 * 2.40e6
    # condensation margin on every wall: wall temperature minus the dew point of the gas next to it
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

    # ---------------- air change of the dome
    Qv_hot = md_out / _wavg(rho_c[dome], t.c_vol[dome])
    m['air_change_time_nominal_s'] = m['V_dome_L'] / m['Q_out_Ls']
    m['air_change_time_hot_s'] = m['V_dome_L'] * 1e-3 / Qv_hot
    # effective exchange from the fume scalar: in steady state the emission S leaves at the mixed exhaust
    # concentration (s = 1); a dome mean concentration s_dome means the dome is flushed as if by Q / s_dome
    # (contaminant-removal effectiveness eps = 1 / s_dome; eps = 1 for a fully mixed dome)
    m['removal_effectiveness'] = 1.0 / m['s_dome_volavg'] if m['s_dome_volavg'] > 0 else float('nan')
    m['Q_effective_dome_Ls'] = m['Q_out_Ls'] * m['removal_effectiveness']
    m['air_change_time_effective_s'] = m['air_change_time_nominal_s'] * m['s_dome_volavg']

    # ---------------- wall jet along the glass (first-cell tangential velocity, outward = +)
    own_g = t.owner[g]
    nr, nz = t.f_nr[g], t.f_nz[g]
    ut = Uc[own_g, 0] * nz - Uc[own_g, 2] * nr
    rg = t.f_rc[g] * 1e3
    order = np.argsort(rg)
    rg_s, ut_s = rg[order], ut[order]
    m['glass_ut_profile'] = [[float(a), float(b)] for a, b in zip(rg_s[::3], ut_s[::3])]
    after = rg_s > d['r_exit'] + 1.0
    rev = np.nonzero(after & (ut_s <= 0.0))[0]
    m['walljet_attached_to_r_mm'] = float(rg_s[rev[0]]) if len(rev) else float(rg_s[after].max())
    m['walljet_attached_full_length'] = bool(len(rev) == 0)
    G_ = d['G']
    m['walljet_attached_to_z_mm'] = float(G_.under(min(m['walljet_attached_to_r_mm'], p['fin_r'])))
    # jet peak speed at selected radii: max |U| within 12 mm normal to the glass
    jp = {}
    zc_ = G_.zc
    for rq in (80.0, 90.0, 100.0, 110.0, 120.0):
        dist = G_.Ri - np.hypot(cr, cz - zc_)
        ang = np.abs(np.arctan2(cr, cz - zc_) - math.atan2(rq, G_.under(rq) - zc_))
        selj = (dist > 0) & (dist < 12.0) & (ang < 1.2 / G_.Ri) & dome
        jp['%d' % rq] = float(np.linalg.norm(Uc[selj], axis=1).max()) if selj.any() else float('nan')
    m['walljet_peak_speed_ms_at_r'] = jp

    # ---------------- stream function: make-up streamline reach and short-circuit
    psi, err = c.stream_function()
    m['psi_closure_err_rel'] = float(err / md_out)
    m.update(makeup_paths(c, p, psi, md_out, d))
    m['ncells'] = int(t.ncell)
    m['time'] = c.time
    return m


def makeup_paths(c, p, psi, md_out, d, n=200):
    """Trace contours of the Stokes stream function from the make-up inlet (n equal mass slices) and record each
    streamline's largest radius and lowest height before it reaches the module.  A slice that never gets further
    out than r_sc from the axis is counted as short-circuiting into the basket band."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import phplot
    t = c.t
    tri = phplot._triangulation(t)
    nodes = np.unique(t.f_edge[t.patch_slice('makeup_inlet')].ravel())
    lo, hi = psi[nodes].min(), psi[nodes].max()
    levels = lo + (hi - lo) * (np.arange(n) + 0.5) / n
    P_in = np.column_stack([t.f_rc[t.patch_slice('makeup_inlet')], t.f_zc[t.patch_slice('makeup_inlet')]]) * 1e3
    fig, ax = plt.subplots()
    cs = ax.tricontour(tri, psi, levels=np.sort(levels))
    rmax, zmin, slot = [], [], []
    zt, zb = d['slot_zt'], d['slot_zb']
    for segs in cs.allsegs:
        best, dbest = None, np.inf
        for sg in segs:
            dd = np.min(np.hypot(sg[[0, -1], 0][:, None] - P_in[None, :, 0], sg[[0, -1], 1][:, None] - P_in[None, :, 1]))
            if dd < dbest:
                best, dbest = sg, dd
        if best is None or dbest > 2.0:
            rmax.append(np.nan), zmin.append(np.nan), slot.append(-1)
            continue
        if np.hypot(best[0, 0] - P_in[:, 0], best[0, 1] - P_in[:, 1]).min() > np.hypot(best[-1, 0] - P_in[:, 0], best[-1, 1] - P_in[:, 1]).min():
            best = best[::-1]
        # cut at the first entry into the module (r < basket outer radius and below the band top)
        inside = (best[:, 0] < p['basket_r'] - 0.01) & (best[:, 1] < p['band_top']) & (best[:, 1] > p['band_bot'] - 3.0)
        k = int(np.argmax(inside)) if inside.any() else len(best)
        seg = best[:max(k, 2)]
        rmax.append(seg[:, 0].max())
        zmin.append(seg[:, 1].min())
        js = -1
        if inside.any():
            ze = best[k, 1]
            for j in range(len(zt)):
                if zb[j] - 0.3 <= ze <= zt[j] + 0.3:
                    js = j
        slot.append(js)
    plt.close(fig)
    rmax, zmin, slot = np.array(rmax), np.array(zmin), np.array(slot)
    ok = np.isfinite(rmax)
    out = {}
    out['makeup_paths_n'] = int(ok.sum())
    out['makeup_paths_rmax_mm'] = [float(x) for x in rmax]
    out['makeup_paths_zmin_mm'] = [float(x) for x in zmin]
    for thr in (80, 90, 100, 110, 120):
        out['makeup_frac_rmax_below_%d_pct' % thr] = float(100.0 * np.mean(rmax[ok] < thr))
    out['short_circuit_pct'] = out['makeup_frac_rmax_below_90_pct']
    out['makeup_frac_below_tray_pct'] = float(100.0 * np.mean(zmin[ok] < p['tray_z']))
    out['makeup_frac_below_rim_pct'] = float(100.0 * np.mean(zmin[ok] < p['seat_z']))
    out['makeup_zmin_lowest_mm'] = float(np.nanmin(zmin))
    out['makeup_entry_slot_share_pct'] = [float(100.0 * np.mean(slot[ok] == j)) for j in range(len(zt))]
    # flow through each band slot (psi difference across the slot at the outer face)
    rz = t.rz * 1e3
    share = []
    for j in range(len(zt)):
        a = np.argmin(np.hypot(rz[:, 0] - p['basket_r'], rz[:, 1] - zt[j]))
        b = np.argmin(np.hypot(rz[:, 0] - p['basket_r'], rz[:, 1] - zb[j]))
        share.append(float(100.0 * abs(psi[a] - psi[b]) / md_out))
    out['band_slot_flow_share_pct'] = share
    return out


# ----------------------------------------------------------------------------------------------------
def finish_case(name, case, p, a, hist, rad_hist, rad, t0):
    td = phfoam.latest_time(case)
    has_mean = os.path.exists(os.path.join(case, td, 'TMean'))
    m = metrics(case, p, mean=has_mean)
    m['fields'] = 'iteration-averaged over the final %d iterations' % a.it_final if has_mean else 'last iteration'
    snap = metrics(case, p, mean=False)
    m['snapshot_last_iteration'] = {k: snap[k] for k in ('T_exhaust_massavg_C', 'T_glass_areaavg_C', 'T_glass_max_C', 'p_dome_volavg_Pa',
                                                         'p_least_negative_glass_or_rim_Pa', 'Q_makeup_Ls', 'Q_seep_Ls', 'capture_pct',
                                                         's_glass_areaavg', 'short_circuit_pct', 'energy_imbalance_pct')}
    m['name'] = name
    m['params'] = {k: p[k] for k in ('geom', 'Q_Ls', 'T_floor', 'T_wall', 'lift', 'seep_mode', 'seep_Ls', 'band_top', 'cap_lip',
                                     'cap_lip_drop', 'pack_d', 'entry_K', 'refine', 'radiation')}
    m['stage_history'] = hist
    m['radiation_history'] = rad_hist
    if rad is not None:
        m['viewfactor_quality'] = rad.quality
    arr = phpost.parse_log(os.path.join(case, 'log.solver'))
    nlast = min(200, len(arr['time']))
    m['residuals_final'] = {k: float(v[-1]) for k, v in arr.items() if k != 'time' and len(v)}
    m['residuals_max_last200'] = {k: float(np.nanmax(v[-nlast:])) for k, v in arr.items() if k != 'time' and len(v)}
    m['iterations'] = int(round(float(td)))
    for mon, key, col, off in (('mon_outlet', 'T_exhaust', 1, 273.15), ('mon_glass', 'T_glass', 1, 273.15)):
        cols, dat = phpost.read_monitor(case, mon)
        if dat is not None and len(dat) > 10:
            last = dat[dat[:, 0] > dat[-1, 0] - a.it_final]
            m['monitor_%s_last_mean_C' % key] = float(last[:, col].mean() - off)
            m['monitor_%s_last_pk2pk_K' % key] = float(last[:, col].max() - last[:, col].min())
    cols, dat = phpost.read_monitor(case, 'mon_aw_phi')
    if dat is not None and len(dat) > 10:
        last = dat[dat[:, 0] > dat[-1, 0] - a.it_final]
        tt = phpost.Case(case, p).t
        q = -last[:, 1] * tt.full / phcase.rho_amb(p) * 1e3
        m['monitor_Q_makeup_last_pk2pk_Ls'] = float(q.max() - q.min())
    m['wall_time_s'] = time.time() - t0
    mf = os.path.join(case, 'metrics.json')
    if getattr(a, 'post_only', False) and os.path.exists(mf):
        # re-post-processing only: keep the solver wall time of the original run
        old = json.load(open(mf))
        m['wall_time_s'] = old.get('wall_time_s', m['wall_time_s'])
        m['postprocessed_again'] = 'metrics recomputed from the stored fields (%s)' % time.strftime('%Y-%m-%d %H:%M')
    with open(mf, 'w') as fh:
        json.dump(m, fh, indent=1, sort_keys=True)
    print('[%s] done in %.0f s: T_exh %.1f C (cart in %.1f), glass %.1f C (max %.1f), dome %.2f Pa (least neg %.2f), makeup %.2f / seep %.3f L/s, '
          'short-circuit %.0f %%, capture %.1f %%, mass err %.3f %%, energy err %.2f %%, scalar err %.2f %%'
          % (name, m['wall_time_s'], m['T_exhaust_massavg_C'], m['T_cart_inlet_massavg_C'], m['T_glass_areaavg_C'], m['T_glass_max_C'],
             m['p_dome_volavg_Pa'], m['p_least_negative_glass_or_rim_Pa'], m['Q_makeup_Ls'], m['Q_seep_Ls'], m['short_circuit_pct'],
             m['capture_pct'], m['mass_imbalance_pct'], m.get('energy_imbalance_pct', float('nan')), m['scalar_imbalance_pct']), flush=True)
    return m
