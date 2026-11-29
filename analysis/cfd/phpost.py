"""
PanHalo V2 - post-processing of a finished OpenFOAM case into engineering metrics.

Everything is evaluated in Python straight from the written fields (boundary values and
face fluxes) on the known 2-D topology, so the numbers do not depend on any OpenFOAM
post-processing utility.
"""
import math
import os
import re

import numpy as np

import phcase
import phfoam
import phgeom
import phmesh

G = phcase.G
M_W, M_A = 18.015, 28.96


def kappa_air(T):
    """Thermal conductivity as used by OpenFOAM's sutherland transport (modified Eucken)."""
    T = np.asarray(T, float)
    mu = phcase.SUTH_AS * np.sqrt(T) / (1.0 + phcase.SUTH_TS / T)
    cv = phcase.CP_AIR - phcase.R_AIR
    return mu * cv * (1.32 + 1.77 * phcase.R_AIR / cv)


def mu_air(T):
    T = np.asarray(T, float)
    return phcase.SUTH_AS * np.sqrt(T) / (1.0 + phcase.SUTH_TS / T)


def p_sat(Tc):
    """Saturation pressure of water (Pa), Magnus (Alduchov-Eskridge)."""
    return 610.94 * np.exp(17.625 * Tc / (Tc + 243.04))


def dew_point(pv):
    pv = np.maximum(pv, 1e-3)
    a = np.log(pv / 610.94)
    return 243.04 * a / (17.625 - a)


class Case(object):
    """Fields of one time directory mapped onto the 2-D topology."""

    def __init__(self, case_dir, p, time=None, mean=False):
        self.dir = case_dir
        self.p = p
        self.t = phmesh.Topo(os.path.join(case_dir, 'mesh2d.npz'))
        self.time = time or phfoam.latest_time(case_dir)
        self.mean = mean
        t = self.t
        self._f = {}
        self.rho_amb = phcase.rho_amb(p)
        self.Tamb = p['T_amb'] + 273.15

    # ---------------- raw access
    def field(self, name):
        if name not in self._f:
            fn = name + ('Mean' if self.mean and os.path.exists(os.path.join(self.dir, self.time, name + 'Mean')) else '')
            self._f[name] = phfoam.Field(os.path.join(self.dir, self.time, fn))
        return self._f[name]

    def has(self, name):
        return os.path.exists(os.path.join(self.dir, self.time, name))

    def cell(self, name):
        return self.field(name).internal_array(self.t.ncell)

    def bnd(self, name, patch):
        ty, st, n = self.t.patches[patch]
        return self.field(name).patch(patch, n=n)

    def lat(self, name, default=np.nan):
        """Array over all lateral faces: internal faces = NaN (or phi internal), boundary = patch values."""
        t = self.t
        out = np.full(t.n_lat, default, float)
        F = self.field(name)
        if name == 'phi':
            out[:t.n_int] = F.internal_array(t.n_int)
        cellv = None
        for nm in t.patch_order:
            if nm in ('front', 'back'):
                continue
            ty, st, n = t.patches[nm]
            try:
                out[st:st + n] = F.patch(nm, n=n)
            except KeyError:
                # zeroGradient patches carry no 'value' entry: the face value is the owner cell value
                if name != 'phi' and 'zeroGradient' in F.bdict.get(nm, ''):
                    if cellv is None:
                        cellv = F.internal_array(t.ncell)
                    if np.ndim(cellv) == 1:
                        out[st:st + n] = cellv[t.owner[st:st + n]]
        return out

    # ---------------- derived
    def p_gauge_cells(self):
        return self.cell('p') - (self.p['p_amb'] - self.rho_amb * G * self.t.c_z)

    def rho_cells(self):
        return self.cell('p') / (phcase.R_AIR * self.cell('T'))

    def stream_function(self):
        """Stokes stream function at the 2-D nodes (kg/s over 360 deg), zero on the axis below the tray."""
        t = self.t
        phi = self.lat('phi') * t.full
        nn = len(t.rz)
        # adjacency: node -> list of (other node, dpsi)
        adj = [[] for _ in range(nn)]
        a, b = t.f_edge[:, 0], t.f_edge[:, 1]
        for i in range(t.n_lat):
            adj[a[i]].append((b[i], -phi[i]))
            adj[b[i]].append((a[i], phi[i]))
        # axis edges carry no flux: connect consecutive axis nodes
        ax = np.nonzero(t.rz[:, 0] < 1e-9)[0]
        ax = ax[np.argsort(t.rz[ax, 1])]
        psi = np.full(nn, np.nan)
        start = ax[0]
        psi[start] = 0.0
        stack = [start]
        while stack:
            i = stack.pop()
            for (j, d) in adj[i]:
                if np.isnan(psi[j]):
                    psi[j] = psi[i] + d
                    stack.append(j)
        # closure diagnostic: largest inconsistency over all edges
        err = np.nanmax(np.abs(psi[b] - psi[a] + phi))
        return psi, err


def _wavg(x, w):
    return float(np.sum(x * w) / np.sum(w))


def metrics(case_dir, p, time=None, mean=False, rad=None):
    """Return a flat dict of engineering metrics for the case."""
    c = Case(case_dir, p, time, mean)
    t = c.t
    d = phgeom.derived(p)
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
    A_wedge = area / full

    def sl(nm):
        return t.patch_slice(nm)

    # ---------------- mass flows
    md_out = float(np.sum(phi[sl('outlet')]) * full)
    m['mdot_out_gs'] = md_out * 1e3
    m['Q_out_Ls'] = md_out / ra * 1e3
    inl = [nm for nm in ('airwash_inlet', 'rim_inlet') if t.has(nm)]
    tot_in = 0.0
    for nm in inl:
        f = phi[sl(nm)]
        net_in = -float(np.sum(f)) * full
        back = float(np.sum(np.maximum(f, 0.0))) * full
        key = 'aw' if nm == 'airwash_inlet' else 'rim'
        m['Q_%s_Ls' % key] = net_in / ra * 1e3
        m['Q_%s_backflow_Ls' % key] = back / ra * 1e3
        tot_in += net_in
        un = -f / (rho_b[sl(nm)] * A_wedge[sl(nm)])           # inward normal velocity per face
        m['u_%s_mean' % key] = float(np.sum(un * area[sl(nm)]) / np.sum(area[sl(nm)]))
        m['u_%s_min' % key] = float(un.min())
        m['u_%s_max' % key] = float(un.max())
        m['A_%s_cm2' % key] = float(np.sum(area[sl(nm)]) * 1e4)
    if 'Q_aw_Ls' not in m:
        m['Q_aw_Ls'] = 0.0
        m['Q_aw_backflow_Ls'] = 0.0
    m['split_aw_pct'] = 100.0 * m['Q_aw_Ls'] / (m['Q_aw_Ls'] + m['Q_rim_Ls'])
    m['split_rim_pct'] = 100.0 - m['split_aw_pct']
    m['mass_imbalance_pct'] = 100.0 * (tot_in - md_out) / md_out
    if t.has('airwash_inlet'):
        m['u_slot_exit_bulk'] = (m['Q_aw_Ls'] * 1e-3) / (2 * math.pi * p['R_flange'] * 1e-3 * p['slot_h'] * 1e-3)

    # ---------------- pressures
    pg_c = c.p_gauge_cells()
    pg_b = pb - (p['p_amb'] - ra * G * t.f_zc)
    # dome interior: below ceiling, outside the basket interior, inside the rim radius
    cr, cz = t.c_r * 1e3, t.c_z * 1e3
    dome = (cz < d['z_ceil']) & (cr < p['R_rim']) & ~((cr < d['R_bi']) & (cz > d['z_tray']))
    if p['scheme'].upper() == 'T':
        dome &= ~((cz > d['z_fl_top']) & (cr < p['R_flange']))
    m['p_dome_volavg_Pa'] = _wavg(pg_c[dome], t.c_vol[dome])
    g = sl('glass')
    m['p_glass_areaavg_Pa'] = _wavg(pg_b[g], area[g])
    m['p_glass_max_Pa'] = float(pg_b[g].max())
    m['p_glass_min_Pa'] = float(pg_b[g].min())
    rim = (np.abs(cr - (p['R_rim'] - 3.0)) < 3.0) & (np.abs(cz - d['z_lid']) < 3.0)
    m['p_rim_inside_Pa'] = _wavg(pg_c[rim], t.c_vol[rim]) if rim.any() else float('nan')
    pw = sl('pan_wall')
    top = t.f_zc[pw] > (p['H_pan'] - 8.0) * 1e-3
    m['p_panwall_top_Pa'] = _wavg(pg_b[pw][top], area[pw][top])
    o = sl('outlet')
    u_out = phi[o] / (rho_b[o] * A_wedge[o])
    m['p_cart_static_Pa'] = _wavg(pg_b[o], area[o])
    m['p_cart_total_Pa'] = _wavg(pg_b[o] + 0.5 * rho_b[o] * u_out ** 2, phi[o])
    m['dp_amb_to_cart_static_Pa'] = -m['p_cart_static_Pa']
    m['dp_amb_to_cart_total_Pa'] = -m['p_cart_total_Pa']
    m['u_cart_face_mean'] = _wavg(u_out, area[o])

    # ---------------- temperatures
    m['T_cart_massavg_C'] = _wavg(Tb[o], phi[o]) - 273.15
    m['T_cart_max_C'] = float(Tb[o].max()) - 273.15
    m['T_cart_min_C'] = float(Tb[o].min()) - 273.15
    m['T_glass_areaavg_C'] = _wavg(Tb[g], area[g]) - 273.15
    m['T_glass_max_C'] = float(Tb[g].max()) - 273.15
    m['T_glass_min_C'] = float(Tb[g].min()) - 273.15
    # outside surface of the glass (through the glass layer)
    U_ext = 1.0 / (1.0 / p['h_ext'] + p['t_glass'] * 1e-3 / p['k_glass'])
    q_cond = U_ext * (Tb[g] - Tamb)
    T_out = Tb[g] - q_cond * (p['t_glass'] * 1e-3 / p['k_glass'])
    m['T_glass_outer_areaavg_C'] = _wavg(T_out, area[g]) - 273.15
    m['T_glass_outer_max_C'] = float(T_out.max()) - 273.15
    m['Q_glass_to_room_W'] = float(np.sum(q_cond * area[g]))
    for nm, key in (('tray_bottom', 'tray'), ('flange_bottom', 'flange'), ('basket_out', 'basket_out'), ('band', 'band')):
        if t.has(nm):
            s_ = sl(nm)
            m['T_%s_areaavg_C' % key] = _wavg(Tb[s_], area[s_]) - 273.15
            m['T_%s_max_C' % key] = float(Tb[s_].max()) - 273.15
    Tc = c.cell('T')
    m['T_dome_volavg_C'] = _wavg(Tc[dome], t.c_vol[dome]) - 273.15
    m['T_gas_max_C'] = float(Tc.max()) - 273.15

    # ---------------- heat
    cp = phcase.CP_AIR
    H = 0.0
    for nm in inl + ['outlet']:
        H += float(np.sum(phi[sl(nm)] * cp * (Tb[sl(nm)] - Tamb))) * full
    m['H_net_out_W'] = H
    whf = c.lat('wallHeatFlux') if c.has('wallHeatFlux') else None
    Qw = {}
    if whf is not None:
        for nm in t.patch_order:
            if t.patches[nm][0] != 'wall':
                continue
            Qw[nm] = float(np.sum(whf[sl(nm)] * area[sl(nm)]))
        m['Q_conv_by_patch_W'] = Qw
        m['Q_conv_total_W'] = float(sum(Qw.values()))
        m['Q_conv_pan_floor_W'] = Qw.get('pan_floor', 0.0)
        m['Q_conv_pan_wall_W'] = Qw.get('pan_wall', 0.0) + Qw.get('pan_rim', 0.0)
        m['Q_conv_glass_W'] = Qw.get('glass', 0.0)
        m['Q_conv_basket_W'] = float(sum(v for k, v in Qw.items() if k not in ('pan_floor', 'pan_wall', 'pan_rim', 'glass')))
        # conduction (laminar + turbulent) out through the open boundaries (outlet is zeroGradient)
        Qd = 0.0
        at_c = c.cell('alphat') if c.has('alphat') else np.zeros(t.ncell)
        Tcell = c.cell('T')
        for nm in inl:
            s_ = sl(nm)
            own = t.owner[s_]
            dn = np.abs((t.f_rc[s_] - c_r3(t)[own]) * t.f_nr[s_] + (t.f_zc[s_] - c_z3(t)[own]) * t.f_nz[s_])
            kk = kappa_air(Tb[s_]) + phcase.CP_AIR * at_c[own]
            Qd += float(np.sum(kk * (Tcell[own] - Tb[s_]) / dn * area[s_]))
        m['Q_cond_out_openings_W'] = Qd
        m['energy_imbalance_pct'] = 100.0 * (m['Q_conv_total_W'] - H - Qd) / m['Q_conv_total_W'] if abs(H) > 1e-9 else float('nan')
        m['energy_imbalance_W'] = m['Q_conv_total_W'] - H - Qd
        m['energy_imbalance_J_per_g'] = m['energy_imbalance_W'] / (md_out * 1e3)
        # exhaust temperature implied by the wall heat input (lower bound of the bracket; the
        # enthalpy-flux value T_cart_massavg_C is the upper bound while the energy balance is open)
        m['T_cart_from_wall_heat_C'] = p['T_amb'] + (m['Q_conv_total_W'] - Qd) / (md_out * phcase.CP_AIR)
        m['h_conv_pan_floor_Wm2K'] = Qw.get('pan_floor', 0.0) / np.sum(area[sl('pan_floor')]) / (p['T_floor'] + 273.15 - (m['T_dome_volavg_C'] + 273.15))
    qr = applied_qabs(c)
    Qr = {}
    for nm in t.patch_order:
        if t.patches[nm][0] != 'wall':
            continue
        Qr[nm] = float(np.sum(qr[sl(nm)] * area[sl(nm)]))
    m['Q_rad_abs_by_patch_W'] = Qr
    m['Q_rad_abs_glass_W'] = Qr.get('glass', 0.0)
    m['q_rad_abs_glass_avg_Wm2'] = Qr.get('glass', 0.0) / float(np.sum(area[g]))
    m['Q_rad_emit_pan_W'] = -(Qr.get('pan_floor', 0.0) + Qr.get('pan_wall', 0.0) + Qr.get('pan_rim', 0.0))
    if whf is not None:
        # glass surface balance: radiation absorbed + (heat from gas = -Q_conv_glass) = conduction to room
        m['glass_balance_residual_W'] = m['Q_rad_abs_glass_W'] - Qw.get('glass', 0.0) - m['Q_glass_to_room_W']
        m['Q_pan_total_W'] = m['Q_conv_pan_floor_W'] + m['Q_conv_pan_wall_W'] + m['Q_rad_emit_pan_W']

    # ---------------- fume scalar
    S_emit = phcase.mdot_out(p)                # scalar units / s by construction (s = 1 == mixed exhaust)
    cap = float(np.sum(phi[o] * sb[o])) * full
    m['s_out_massavg'] = cap / md_out
    esc_conv = 0.0
    esc_diff = 0.0
    nut_b = c.lat('nut', default=0.0) if c.has('nut') else np.zeros(t.n_lat)
    sc = c.cell('s')
    for nm in inl:
        s_ = sl(nm)
        f = phi[s_]
        ec = float(np.sum(np.maximum(f, 0.0) * sb[s_])) * full
        # diffusive leakage against the inflow (fixed value 0 on inflow faces)
        own = t.owner[s_]
        dn = np.abs((t.f_rc[s_] - c_r3(t)[own]) * t.f_nr[s_] + (t.f_zc[s_] - c_z3(t)[own]) * t.f_nz[s_])
        Deff = mu_air(Tb[s_]) / p['Sc'] + rho_b[s_] * nut_b[s_] / p['Sct']
        ed = float(np.sum(Deff * (sc[own] - sb[s_]) / dn * area[s_]))
        key = 'aw' if nm == 'airwash_inlet' else 'rim'
        m['escape_%s_conv_pct' % key] = 100.0 * ec / S_emit
        m['escape_%s_diff_pct' % key] = 100.0 * ed / S_emit
        esc_conv += ec
        esc_diff += ed
    m['capture_pct'] = 100.0 * cap / S_emit
    m['escape_conv_pct'] = 100.0 * esc_conv / S_emit
    m['escape_diff_pct'] = 100.0 * esc_diff / S_emit
    m['scalar_imbalance_pct'] = 100.0 * (S_emit - cap - esc_conv - esc_diff) / S_emit
    m['s_glass_areaavg'] = _wavg(sb[g], area[g])
    m['s_glass_max'] = float(sb[g].max())
    m['s_glass_areaavg_abs5'] = m['s_glass_areaavg'] * 5.0 / p['Q_Ls']      # per unit emission, referred to 5 L/s
    m['s_dome_volavg'] = _wavg(sc[dome], t.c_vol[dome])
    m['s_max'] = float(sc.max())

    # ---------------- water vapour / fogging (post-processing of the passive scalar)
    x_amb = p['RH_amb'] * p_sat(p['T_amb']) / p['p_amb']
    Y_amb = x_amb * M_W / (x_amb * M_W + (1 - x_amb) * M_A)
    dY = p['water_gs'] * 1e-3 / phcase.mdot_out(p)
    Yg = np.clip(Y_amb + sb[g] * dY, 0, 0.9)
    xg = (Yg / M_W) / (Yg / M_W + (1 - Yg) / M_A)
    Td = dew_point(xg * p['p_amb'])
    margin = (Tb[g] - 273.15) - Td
    m['fog_margin_min_K'] = float(margin.min())
    m['fog_area_pct'] = 100.0 * float(np.sum(area[g][margin < 0]) / np.sum(area[g]))
    Yo = Y_amb + m['s_out_massavg'] * dY
    xo = (Yo / M_W) / (Yo / M_W + (1 - Yo) / M_A)
    m['dewpoint_exhaust_C'] = float(dew_point(xo * p['p_amb']))
    m['RH_exhaust_pct'] = 100.0 * float(xo * p['p_amb'] / p_sat(m['T_cart_massavg_C']))

    # ---------------- turbulence / resolution
    if c.has('nut'):
        nut = c.cell('nut')
        nu = mu_air(Tc) / c.rho_cells()
        m['nut_over_nu_max'] = float((nut / nu).max())
        m['nut_over_nu_volavg'] = _wavg(nut / nu, t.c_vol)
    if c.has('yPlus'):
        yp = c.lat('yPlus')
        w = np.array([t.patches[nm][0] == 'wall' for nm in t.patch_order if nm not in ('front', 'back')])
        vals, ars = [], []
        for nm in t.patch_order:
            if t.patches[nm][0] == 'wall':
                vals.append(yp[sl(nm)])
                ars.append(area[sl(nm)])
        vals, ars = np.concatenate(vals), np.concatenate(ars)
        m['yplus_max'] = float(np.nanmax(vals))
        m['yplus_areaavg'] = _wavg(vals, ars)
    Uc = c.cell('U')
    m['U_max'] = float(np.linalg.norm(Uc, axis=1).max())
    psi, err = c.stream_function()
    m['psi_closure_err_rel'] = float(err / md_out)
    m.update(flow_topology(c, p, psi, md_out))
    m['ncells'] = int(t.ncell)
    m['time'] = c.time
    return m


def applied_qabs(c):
    """Net absorbed radiative flux (W/m2) actually applied by the wall boundary conditions, per lateral face.

    For the linearised walls qrExt holds q_abs(T*) + h_r (T* - T_amb) and the boundary condition
    removes h_r (T_w - T_amb), so the applied flux is qrExt - h_r (T_w - T_amb).
    """
    t = c.t
    p = c.p
    if not c.has('qrExt') or not p['radiation']:
        return np.zeros(t.n_lat)
    q = c.lat('qrExt', default=0.0)
    Tb = c.lat('T')
    Ta = p['T_amb'] + 273.15
    lossy = phcase.lossy_walls(p)
    for nm in t.patch_order:
        if nm in lossy or nm in phcase.adiabatic_rad(p):
            sl = t.patch_slice(nm)
            h = phfoam.Field(os.path.join(c.dir, c.time, 'T')).patch(nm, key='h', n=sl.stop - sl.start)
            U = lossy.get(nm, 0.0)
            q[sl] = q[sl] - (h - U) * (Tb[sl] - Ta)
    return q


def c_r3(t):
    """Radial coordinate of the 3-D (wedge) cell centroid (as OpenFOAM computes it)."""
    if not hasattr(t, '_cr3'):
        _centroids3(t)
    return t._cr3


def c_z3(t):
    if not hasattr(t, '_cz3'):
        _centroids3(t)
    return t._cz3


def _centroids3(t):
    cr = np.zeros(t.ncell)
    cz = np.zeros(t.ncell)
    for i, c in enumerate(t.cells):
        c = c[c >= 0]
        P = t.rz[c]
        # fan triangulation about vertex 0, exact moments of r*dA
        v, mr, mz = 0.0, 0.0, 0.0
        for k in range(1, len(c) - 1):
            r = P[[0, k, k + 1], 0]
            z = P[[0, k, k + 1], 1]
            A = 0.5 * ((r[1] - r[0]) * (z[2] - z[0]) - (r[2] - r[0]) * (z[1] - z[0]))
            sr = r.sum()
            v += A * sr / 3.0                                        # int r dA
            mr += A * (sr * sr + (r * r).sum()) / 12.0               # int r^2 dA
            mz += A * (sr * z.sum() + (r * z).sum()) / 12.0          # int r z dA
        cr[i] = mr / v
        cz[i] = mz / v
    t._cr3, t._cz3 = cr, cz


# ----------------------------------------------------------------------------
# solver log
# ----------------------------------------------------------------------------
RES = re.compile(r'Solving for (\w+), Initial residual = ([\d\.eE+-]+), Final residual = ([\d\.eE+-]+)')


def parse_log(path):
    """Initial residuals per iteration (first solve of each variable in each step)."""
    its, cur = [], None
    times = []
    cont = []
    with open(path) as fh:
        for line in fh:
            if line.startswith('Time = '):
                if cur is not None:
                    its.append(cur)
                cur = {}
                times.append(float(line.split('=')[1]))
            elif cur is not None:
                mm = RES.search(line)
                if mm and mm.group(1) not in cur:
                    cur[mm.group(1)] = float(mm.group(2))
                elif line.startswith('time step continuity errors'):
                    q = re.search(r'sum local = ([\d\.eE+-]+), global = ([\d\.eE+-]+)', line)
                    if q:
                        cur['cont_local'] = float(q.group(1))
                        cur['cont_global'] = float(q.group(2))
    if cur:
        its.append(cur)
    keys = sorted(set(k for it in its for k in it))
    arr = {k: np.array([it.get(k, np.nan) for it in its]) for k in keys}
    arr['time'] = np.array(times[:len(its)])
    return arr


def read_monitor(case_dir, name):
    """postProcessing/<name>/<t0>/surfaceFieldValue.dat (several restarts concatenated)."""
    base = os.path.join(case_dir, 'postProcessing', name)
    if not os.path.isdir(base):
        return None, None
    rows = []
    cols = None
    for td in sorted(os.listdir(base), key=lambda x: float(x)):
        for fn in sorted(os.listdir(os.path.join(base, td))):
            if not fn.endswith('.dat'):
                continue
            with open(os.path.join(base, td, fn)) as fh:
                for line in fh:
                    if line.startswith('#'):
                        if 'Time' in line:
                            cols = line.lstrip('#').split()
                        continue
                    v = line.split()
                    if v:
                        try:
                            rows.append([float(x) for x in v])
                        except ValueError:
                            pass
    if not rows:
        return cols, None
    n = min(len(r) for r in rows)
    a = np.array([r[:n] for r in rows])
    # keep the last entry for duplicated times (restart overlaps)
    _, idx = np.unique(a[::-1, 0], return_index=True)
    a = a[::-1][idx]
    return cols, a


def flow_topology(c, p, psi, md_out, n=20):
    """Where the through-flow goes, from contours of the Stokes stream function (mean flow).

    For every inlet stream the psi range between the two edges of the opening is sampled at n
    levels; each streamline's largest radius and lowest height are recorded.  An air-wash
    streamline that turns back to the basket before reaching 80 % of the rim radius counts as
    short-circuiting.  throughflow_zmin_mm = lowest point reached by any through-flow streamline
    (how close fresh air gets to the pan floor / food).
    """
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import phplot
    t = c.t
    tri = phplot._triangulation(t)
    out = {}

    # inlet face centres (mm): only the contour piece that starts at an inlet is a through-flow
    # streamline; closed loops of recirculation cells can carry the same psi value
    ins = [nm for nm in ('airwash_inlet', 'rim_inlet') if t.has(nm)]
    P_in = np.concatenate([np.column_stack([t.f_rc[t.patch_slice(nm)], t.f_zc[t.patch_slice(nm)]]) * 1e3 for nm in ins])

    def reach(lo, hi, nlev):
        levels = lo + (hi - lo) * (np.arange(nlev) + 0.5) / nlev
        fig, ax = plt.subplots()
        cs = ax.tricontour(tri, psi, levels=np.sort(levels))
        rmax, zmin = [], []
        for segs in cs.allsegs:
            best, dbest = None, np.inf
            for sg in segs:
                dmin = min(np.min(np.hypot(sg[[0, -1], 0][:, None] - P_in[None, :, 0], sg[[0, -1], 1][:, None] - P_in[None, :, 1])), np.inf)
                if dmin < dbest:
                    best, dbest = sg, dmin
            if best is None or dbest > 2.0:
                rmax.append(np.nan)
                zmin.append(np.nan)
            else:
                rmax.append(best[:, 0].max())
                zmin.append(best[:, 1].min())
        plt.close(fig)
        return np.array(rmax), np.array(zmin)

    for nm, key in (('airwash_inlet', 'aw'), ('rim_inlet', 'rim')):
        if not t.has(nm):
            continue
        nodes = np.unique(t.f_edge[t.patch_slice(nm)].ravel())
        lo, hi = psi[nodes].min(), psi[nodes].max()
        if hi - lo <= 0:
            continue
        rmax, zmin = reach(lo, hi, n)
        out['%s_stream_rmax_min_mm' % key] = float(np.nanmin(rmax))
        out['%s_stream_zmin_range_mm' % key] = [float(np.nanmin(zmin)), float(np.nanmax(zmin))]
        if key == 'aw':
            out['aw_short_circuit_pct'] = float(100.0 * np.mean(rmax < 0.8 * p['R_rim']))
    rmax, zmin = reach(0.0, md_out, 2 * n)
    out['throughflow_zmin_mm'] = float(np.nanmin(zmin))
    return out
