#!/usr/bin/env python3
"""Independent review (2026-11-23), lead decisions 12.6 item 12: one exterior case with the drum top, cap band, neck
and grip head at realistic wall temperatures instead of adiabatic walls, and the air temperature under and beside the
head and the convective heat flux into it.

Coupled Medium exterior (fix_cpl_ext_Q4: seam 30 deg, exhaust 68.3 C, interior-fed glass and rim) with
  * drum top, cap band and neck ('cap' patch) at T_CAP (default 66 C; 12.6 says about 62-70 C at Medium, estimate);
  * grip head ('head' patch: top, halo chamfer, side, underside) at T_HEAD (default 50 C: about the cell temperature of
    12.6 item 4 at Medium, steady; estimate).
Started from the converged escaped field of fix_cpl_ext_Q4 (same mesh).  Everything else is final_ext.py unchanged.
The convective heat into the head is computed from the stored fields: (k + cp alphat) dT/dn at the first cell."""
import copy, json, math, os, sys
import numpy as np
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import final_ext as FE
import ext_fix as X
import phpost, phcase, phmesh

NAME = sys.argv[1] if len(sys.argv) > 1 else 'fix_rev_ext_Q4_head'
T_CAP = float(os.environ.get('T_CAP', 66.0))
T_HEAD = float(os.environ.get('T_HEAD', 50.0))
reg = FE.registry()
spec = copy.deepcopy(reg['fix_cpl_ext_Q4'])
spec['e']['T_cap'] = T_CAP
spec['e']['init_from'] = 'fix_cpl_ext_Q4'
spec['label'] = 'Review (12.6 item 12): coupled Medium exterior with the drum top / cap band / neck at %.0f C and the grip head at %.0f C (estimates)' % (T_CAP, T_HEAD)
FE.registry = lambda: {NAME: spec}
_wc = X.write_case

def write_case(p, e, case, topo, ic):
    info = _wc(p, e, case, topo, ic)
    import phfoam
    phfoam.rewrite_boundary(os.path.join(case, '0', 'T'), {'head': 'type fixedValue;\nvalue uniform %.6g;' % (T_HEAD + 273.15)})
    return info
X.write_case = write_case
if '--post-only' not in sys.argv:
    FE.run(NAME)
# convective heat into the head and the cap from the stored fields
case = os.path.join(X.CASES, NAME)
p = X.base_p()
c = phpost.Case(case, p, None, True)
t = c.t
Tc = c.cell('T')
Tb = c.lat('T')
at = c.cell('alphat') if c.has('alphat') else np.zeros(t.ncell)
res = dict(case=NAME, T_cap_C=T_CAP, T_head_C=T_HEAD)
for nm in ('head', 'cap'):
    sl = t.patch_slice(nm)
    own = t.owner[sl]
    dn = np.abs((t.f_rc[sl] - phpost.c_r3(t)[own]) * t.f_nr[sl] + (t.f_zc[sl] - phpost.c_z3(t)[own]) * t.f_nz[sl])
    kk = phpost.kappa_air(Tb[sl]) + phcase.CP_AIR * at[own]
    q = kk * (Tc[own] - Tb[sl]) / dn               # W/m2 into the wall (positive = air heats the wall)
    A = t.f_area[sl]
    zc, rc = t.f_zc[sl] * 1e3, t.f_rc[sl] * 1e3
    parts = {}
    if nm == 'head':
        e = spec['e']
        hr, hb, ht = 37.0, 37.0, 60.0
        for lab, msk in (('top_and_chamfer', zc > ht - 2.05), ('side', (rc > hr - 0.05) & (zc < ht - 2.05) & (zc > hb + 0.05)), ('underside', np.abs(zc - hb) < 0.05)):
            parts[lab] = dict(W=float(np.sum(q[msk] * A[msk])), area_cm2=float(np.sum(A[msk]) * 1e4),
                              q_mean_W_m2=float(np.sum(q[msk] * A[msk]) / max(np.sum(A[msk]), 1e-30)))
    res['%s_convective_heat_in_W' % nm] = float(np.sum(q * A))
    res['%s_area_cm2' % nm] = float(np.sum(A) * 1e4)
    res['%s_parts' % nm] = parts
m = json.load(open(os.path.join(case, 'metrics.json')))
ex = m.get('exposure', {})
res['air_zones'] = {k: {kk: v[kk] for kk in ('T_mean_C', 'T_max_C', 'speed_mean_ms', 'speed_max_ms', 's_max')} for k, v in ex.items() if isinstance(v, dict) and 'T_mean_C' in v}
res['recirc_pct_of_exhaust'] = m['recirc_pct_of_exhaust']
res['T_makeup_C'] = m['T_makeup_C']
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(FIX, 'review', 'ext_head_%s.json' % NAME), 'w'), indent=1)
