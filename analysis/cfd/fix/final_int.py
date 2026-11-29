#!/usr/bin/env python3
"""
PanHalo V2 - COUPLED FINAL runs, interior side.

Runs interior_run.py (the reviewed interior fix set-up, unchanged) with two process-local additions:
  * the temperature of the air entering through the rim opening can be set (parameter T_seat_in, C; None = room
    air, as before).  The coupled leaky-seat case needs it: with the seat open, the air drawn in at the pan rim
    comes from the hot layer around the pan wall, whose temperature the exterior model gives.  The make-up air
    temperature at the hub annulus is the existing parameter T_makeup;
  * sensitivity only (fix_cpl_Q4_glassout): warm room air on the outside of the glass (parameter glass_out_hc and
    the environment variable PANHALO_GLASS_EXT, see below).  With neither set, the run is interior_run.py exactly.

Same command line as interior_run.py:
    nice python3 final_int.py NAME key=value ... [--init-from CASE | --map-from CASE] [schedule options]
"""
import os
import runpy
import sys

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)

import interior_geom as ig  # noqa: E402
import phcase  # noqa: E402
import phfoam  # noqa: E402
import run_case  # noqa: E402

ig.FIXDEF['T_seat_in'] = None          # inflow temperature at the rim opening (C); None = room air (T_amb)
run_case.NON_MESH_KEYS.add('T_seat_in')
_write_fields = phcase.write_fields


def write_fields(p, case, topo, T_init=None, time_dir='0'):
    _write_fields(p, case, topo, T_init=T_init, time_dir=time_dir)
    Ts = p.get('T_seat_in')
    if Ts is not None and 'rim_inlet' in topo.patch_order:
        Tk = Ts + 273.15
        if p['seep_mode'] == 'gap':
            body = 'type            inletOutlet;\ninletValue      uniform %.6g;\nvalue           uniform %.6g;' % (Tk, Tk)
        else:
            body = 'type            fixedValue;\nvalue           uniform %.6g;' % Tk
        phfoam.rewrite_boundary(os.path.join(case, time_dir, 'T'), {'rim_inlet': body})


phcase.write_fields = write_fields


# ------------------------------------------------------------------------------------------------------------------
# Sensitivity only (case fix_cpl_Q4_glassout): warm room air on the outside of the glass.
# The reviewed glass boundary condition loses U (T_w - 25 C) to the room, U = 1 / (1 / h_ext + t / k), h_ext = 12 W/m2K
# (outside convection + radiation to a 25 C room).  The coupled exterior model shows the air climbing the outside of the
# glass at 50-95 C, so the outside convection gains heat instead.  With glass_out_hc = h_c (outside convective coefficient,
# W/m2K) set, and the exterior case named in the environment variable PANHALO_GLASS_EXT, the outer surface sees
#     q_out = h_r,o (T_o - 25) + h_c (T_o - T_aw(r)),   T_aw = T_o,ext + q_conv,ext / h_c
# where q_conv,ext(r) is the exterior model's convective flux into the glass at its outer temperature T_o,ext(r).  This
# is the reviewed condition with h_ext = h_r,o + h_c (set the case's h_ext accordingly) plus an outer heat input
# q_x = h_c (T_aw - 25 C), which reaches the inner-surface boundary condition as U q_x / h_ext and is added to qrExt.
# ------------------------------------------------------------------------------------------------------------------
ig.FIXDEF['glass_out_hc'] = None
run_case.NON_MESH_KEYS.add('glass_out_hc')
_GO = dict(q=None)
_radiation_update = run_case.radiation_update
_write_qr = phcase.write_qr


def _glass_q_add(p, topo):
    import json
    import numpy as np
    name = os.environ.get('PANHALO_GLASS_EXT')
    m = json.load(open(os.path.join(FIX, 'cases', name, 'metrics.json')))
    prof = np.array(m['glass_heat']['profile_r_q_Tglass_Tair3mm'])
    r_o, q0, To0 = prof[:, 0], prof[:, 1], prof[:, 2]
    hc = p['glass_out_hc']
    G = p['gR_out'] / (p['gR_out'] - p['t_glass'])         # inner face r -> outer face r (radial through the sphere centre)
    g = topo.patch_slice('glass')
    rr = topo.f_rc[g] * 1e3 * G
    qx = hc * (np.interp(rr, r_o, To0) - p['T_amb']) + np.interp(rr, r_o, q0)
    U = phcase.U_ext(p)
    out = U * qx / p['h_ext']
    note = dict(exterior_case=name, h_c=hc, h_ext=p['h_ext'], U=U, q_x_mean_W_m2=float(np.average(qx, weights=topo.f_area[g])),
                q_add_inner_W=float(np.sum(out * topo.f_area[g])),
                profile_r_outer_qx=[[float(a), float(b)] for a, b in zip(rr[::6], qx[::6])])
    return out, note


def radiation_update(case, p, topo, rad, relax, time_dir=None, first=False):
    if p.get('glass_out_hc'):
        import json
        _GO['q'], note = _glass_q_add(p, topo)
        json.dump(note, open(os.path.join(case, 'glassout.json'), 'w'), indent=1)
    return _radiation_update(case, p, topo, rad, relax, time_dir=time_dir, first=first)


def write_qr(case, topo, qr_by_patch, time_dir):
    if _GO['q'] is not None and qr_by_patch is not None and 'glass' in qr_by_patch:
        qr_by_patch = dict(qr_by_patch)
        qr_by_patch['glass'] = qr_by_patch['glass'] + _GO['q']
    return _write_qr(case, topo, qr_by_patch, time_dir)


run_case.radiation_update = radiation_update
phcase.write_qr = write_qr

import interior_post  # noqa: E402
_metrics = interior_post.metrics


def metrics(case_dir, p, time_=None, mean=False):
    """interior_post.metrics; with glass_out_hc the outer glass temperature and the glass heat loss include the outer
    heat input (the reviewed post-processing assumes U (T_w - 25 C) alone)."""
    m = _metrics(case_dir, p, time_, mean)
    if p.get('glass_out_hc'):
        import numpy as np
        import phpost
        c = phpost.Case(case_dir, p, time_, mean)
        t = c.t
        g = t.patch_slice('glass')
        qa, note = _glass_q_add(p, t)
        Tb = c.lat('T')[g]
        q_in = phcase.U_ext(p) * (Tb - c.Tamb) - qa
        T_out = Tb - q_in * p['t_glass'] * 1e-3 / p['k_glass']
        a = t.f_area[g]
        m['T_glass_outer_areaavg_C'] = float(np.sum(T_out * a) / np.sum(a)) - 273.15
        m['T_glass_outer_max_C'] = float(T_out.max()) - 273.15
        m['Q_glass_to_room_W'] = float(np.sum(q_in * a))
        m['glass_outside_air'] = note
    return m


interior_post.metrics = metrics

if __name__ == '__main__':
    sys.argv[0] = os.path.join(FIX, 'interior_run.py')
    runpy.run_path(os.path.join(FIX, 'interior_run.py'), run_name='__main__')
