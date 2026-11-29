#!/usr/bin/env python3
"""Heat budget of an exterior case: wall convection per patch (laminar conduction at the wall: the first cells
are inside the viscous sublayer, y+ < 1-2) and enthalpy fluxes through the open patches, plus where the make-up
air's heat comes from."""
import json
import os
import sys

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, FIX)
sys.path.insert(0, os.path.dirname(FIX))
import ext_fix   # noqa: E402
import phcase    # noqa: E402
import phpost    # noqa: E402


def budget(name):
    case = os.path.join(ext_fix.CASES, name)
    p = ext_fix.base_p()
    c = phpost.Case(case, p, mean=True)
    t = c.t
    T = c.cell('T')
    Tb = c.lat('T')
    phi = c.lat('phi')
    out = {}
    for nm in t.patch_order:
        if nm in ('front', 'back'):
            continue
        sl = t.patch_slice(nm)
        if t.patches[nm][0] == 'wall':
            ow = t.owner[sl]
            # distance from the owner centre to the face line, along the face normal
            dn = np.abs((t.c_r[ow] - t.f_rc[sl]) * t.f_nr[sl] + (t.c_z[ow] - t.f_zc[sl]) * t.f_nz[sl])
            k = phpost.kappa_air(Tb[sl])
            q = k * (Tb[sl] - T[ow]) / np.maximum(dn, 1e-9) * t.f_area[sl]
            out['wall_' + nm + '_W'] = float(np.nansum(q))
        else:
            out['enthalpy_' + nm + '_W'] = float(np.sum(phi[sl] * phcase.CP_AIR * (Tb[sl] - (p['T_amb'] + 273.15))) * t.full)
    out['wall_total_W'] = sum(v for k, v in out.items() if k.startswith('wall_'))
    out['enthalpy_net_out_W'] = sum(v for k, v in out.items() if k.startswith('enthalpy_'))
    return out


if __name__ == '__main__':
    for nm in sys.argv[1:]:
        print(nm, json.dumps({k: round(v, 2) for k, v in budget(nm).items()}, indent=1))
