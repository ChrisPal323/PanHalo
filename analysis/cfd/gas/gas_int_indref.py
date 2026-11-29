#!/usr/bin/env python3
"""Induction reference for the gas interior study: the same zone and glass post-processing (gas_int.gas_extra) applied,
read-only, to the coupled induction cases of the fix study (fix/cases/fix_cpl_Q3, Q4, Q6).  Writes
gas_int_indref.json in this folder; the fix-study cases are only read."""
import json
import os
import sys

GAS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GAS)
import gas_int as GI      # noqa: E402

out = {}
for nm in ('fix_cpl_Q3', 'fix_cpl_Q4', 'fix_cpl_Q6'):
    case = os.path.join(GI.FIX_CASES, nm)
    p = GI.IR.load_params(case)
    ex = GI.gas_extra(case, p, mean=True)
    ex.pop('glass_profile_outer', None)
    m = json.load(open(os.path.join(case, 'metrics.json')))
    out[nm] = dict(gas=ex, metrics={k: m[k] for k in m if not isinstance(m[k], (list, dict))},
                   Q_conv_by_patch_W=m.get('Q_conv_by_patch_W'), Q_rad_abs_by_patch_W=m.get('Q_rad_abs_by_patch_W'),
                   condensation_margin_by_wall=m.get('condensation_margin_by_wall'))
json.dump(out, open(os.path.join(GAS, 'gas_int_indref.json'), 'w'), indent=1, default=float)
for k, v in out.items():
    z = v['gas']['zones']
    print(k, {n: (round(z[n]['T_mean_C'], 1), round(z[n]['dewpoint_mean_C'], 1), round(z[n]['RH_at_mean_state_pct'], 1), round(z[n]['wet_bulb_C'], 1))
              for n in ('dome', 'food_layer_0_20mm_r115', 'tall_food_40_70mm_r115')}, 'glass', round(v['gas']['glass']['T_in_mean_C'], 1),
          round(v['gas']['glass']['T_out_max_C'], 1))
