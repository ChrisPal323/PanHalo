#!/usr/bin/env python3
"""
PanHalo V2 - EXTERIOR fix study (lead decisions section 10.3): room air above the lid with the drum puck.

Question: with the drum puck (fresh-air inlet = shadow gap at the drum foot, clean-air outlet = 4 mm seam at
z +19..+23), how much of the exhaust is drawn back into the inlet, and how warm is the make-up air?

Same reviewed set-up as `../ext_case.py` (README 14.5 / 14.9): axisymmetric 5-degree wedge, steady RANS
(k-omega SST, low-Re walls), buoyant perfect-gas air, no radiation, passive tracer s = 1 on the exhaust,
same fvSchemes / fvSolution (written by phcase.write_system), same staged schedule (300 first order, second
order, 600 iterations averaged), jet and sink ramped over the first 200 iterations, sink with
flowRateOutletVelocity (the review fix).  Document frame: r, z in mm, z = 0 at the glass top at the hole edge.

Differences from ext_case.py (all switchable, so the failed geometry can be reproduced exactly):
  * geometry 'drum' (new outline): drum r 61.5 from z 0 to +27 with an R4 top edge, 4 mm seam, open shadow gap
    between the drum foot (z 0) and the glass, and the make-up path inside the drum down to the top of the hub
    annulus (r 36.5..42, z +3.7), where the sink sits (= the make-up inlet face of the interior model);
    geometry 'failed' uses ext_case.outline unchanged.
  * exhaust temperature, glass temperature profile, flows are inputs (no interior case needed).
  * optional refinement box around the drum, optional proud lip, inclined seam passage, inlet shield.
  * solvers started with `nice`; cases live in fix/cases.

    python3 ext_fix.py run NAME            # NAME from CASES below
    python3 ext_fix.py queue NAME ... -j 2 # at most 2 solvers at a time
    python3 ext_fix.py post NAME           # recompute metrics.json
"""
import argparse
import copy
import json
import math
import os
import shutil
import subprocess
import sys
import time
from collections import OrderedDict

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)

import ext_case  # noqa: E402
import phcase    # noqa: E402
import phfoam    # noqa: E402
import phgeom    # noqa: E402
import phmesh    # noqa: E402
import phpost    # noqa: E402
import run_case  # noqa: E402

CASES = os.path.join(FIX, 'cases')
MM = 1e-3
WALLS = ['glass_top', 'rim_top', 'pan_out', 'cooktop', 'puck', 'cap', 'head']
OPEN = ['far_side', 'far_top']

DEF = dict(
    geometry='drum',            # 'drum' (lead decisions 10.3) or 'failed' (final geometry, ext_case.outline)
    R_far=420.0, Z_top=420.0,   # room domain (as ext_case)
    # grip head and neck (lead decisions 8.5, 10.3): head r 37, z +37..+60, 2 mm 45-degree top chamfer (halo)
    head_r=37.0, head_bot=37.0, head_top=60.0, head_ch=2.0, neck_r=25.0,
    # drum
    puck_r=61.5, puck_top=27.0, top_R=4.0,
    rev_bot=19.0, rev_top=23.0, rev_deg=15.0,
    seam_duct=0.0,              # > 0: seam modelled as an inclined passage of this length (mm) through the drum wall
    lip_out=0.0, lip_t=1.5,     # proud lip under the seam: projection beyond the drum face, thickness (mm)
    cap_out=0.0,                # cap band above the seam stands proud by this much (upper lip / visor), mm
    # drum foot and make-up path inside the drum (estimate; CAD to confirm)
    foot_z=0.0, skirt_t=1.5, deck_z=10.0, hub_r=56.0, hub_top=3.7, ann_ri=36.5, ann_ro=42.0,
    shield=None,                # dict(z0, out, drop, t): thin plate from the drum face at z0, out radially, then down
    flare=None,                 # dict(z0, r1, z1, t): conical foot skirt from the drum face (puck_r, z0) to the tip (r1, z1)
    # failed geometry only (ext_case defaults)
    gap_bot=3.7, gap_top=9.5,
    # operating point
    Q_out=4.0, Q_makeup=3.9,    # L/s at 25 C: Medium (seated rim seepage 0.1 L/s)
    mdot_out=None, mdot_makeup=None,   # kg/s; override Q_* (reproduction of final_ext)
    T_exh=70.0,                 # exhaust temperature (C)
    glass='swept',              # outer glass temperature: 'swept' | 'final_Q4' | 'swept+15' | 'uniform85'
    T_rim=126.43325762726943,   # silicone rim top (C): the value used by the reviewed exterior case
    T_cap=None,                 # None: drum top / cap band / neck adiabatic; else fixed temperature (C)
    sink_bc='outlet',           # 'outlet' (review fix) | 'inlet_old' (pre-review flowRateInletVelocity, reproduction only)
    # mesh (ext_case values) + optional refinement box
    h_fine=0.35, h_wall=0.6, growth=0.12, h_core=10.0, box=None, refine=1.0,
    # solver
    it=3000, it_avg=600, soft_start=False,
    hydro_init=True,            # hydrostatic initial p (False = ext_case.py initial condition, exact reproduction)
    init_from=None,             # hysteresis test: start from the converged fields of this fix case (interpolated onto
                                # this mesh), jet and sink at full strength from iteration 0, no first-order stage
)

BOX = dict(r0=36.0, r1=150.0, z0=-14.0, z1=80.0, h=1.2, th=40.0)

# ------------------------------------------------------------------------------------------------------------
# case registry
# ------------------------------------------------------------------------------------------------------------
REPRO = dict(geometry='failed', rev_top=24.0, rev_bot=19.0, rev_deg=15.0, glass='final_Q4', hydro_init=False,
             T_exh=32.26426971730234, mdot_out=0.004734845114784119, mdot_makeup=0.004616474282565316)
CASES_DEF = OrderedDict([
    # reproduction of the reviewed failed-geometry exterior case (cases/final_ext), identical inputs and mesh
    ('fix_failed_repro', dict(REPRO, label='Failed geometry, reproduction of final_ext (32 C exhaust, stagnant-dome glass)')),
    ('fix_failed_repro_oldbc', dict(REPRO, sink_bc='inlet_old',
                                    label='Failed geometry, pre-review sink condition (reproduces the 73 % figure)')),
    ('fix_failed_repro_hydro', dict(REPRO, hydro_init=True,
                                    label='Failed geometry, final_ext inputs, hydrostatic initial p (start-up check)')),
    ('fix_base15_T30', dict(rev_deg=15.0, box=BOX, T_exh=30.0,
                            label='Drum 15 deg, exhaust 30 C (switch-on: fan running before the pan is hot)')),
    # failed geometry at the conditions of this study (70 C exhaust, swept-dome glass), with the study mesh
    ('fix_failed_70', dict(geometry='failed', rev_top=24.0, rev_bot=19.0, rev_deg=15.0, box=BOX,
                           label='Failed geometry, 70 C exhaust, swept-dome glass')),
    ('fix_failed_70u', dict(geometry='failed', rev_top=24.0, rev_bot=19.0, rev_deg=15.0, box=BOX, hydro_init=False,
                            label='Failed geometry, 70 C exhaust, swept-dome glass, uniform initial p (start-up check)')),
    # drum baseline (lead decisions 10.3)
    ('fix_base10', dict(rev_deg=10.0, box=BOX, label='Drum baseline, seam z 19-23 aimed 10 deg up')),
    ('fix_base20', dict(rev_deg=20.0, box=BOX, label='Drum baseline, seam z 19-23 aimed 20 deg up')),
    ('fix_base15', dict(rev_deg=15.0, box=BOX, label='Drum baseline, seam z 19-23 aimed 15 deg up')),
    # hysteresis: the drum flow is bistable (jet escapes upward, or jet captured in a vortex that feeds the inlet);
    # *_fromB starts from the captured state of fix_base10, *_fromA from the escaped state of fix_base15
    ('fix_base15_fromB', dict(rev_deg=15.0, box=BOX, init_from='fix_base10', label='Drum 15 deg, started from the captured-jet state')),
    ('fix_base20_fromB', dict(rev_deg=20.0, box=BOX, init_from='fix_base10', label='Drum 20 deg, started from the captured-jet state')),
    ('fix_base10_fromA', dict(rev_deg=10.0, box=BOX, init_from='fix_base15', label='Drum 10 deg, started from the escaped-jet state')),
    ('fix_a30', dict(rev_deg=30.0, box=BOX, label='Drum, seam aimed 30 deg up')),
    ('fix_a30_fromB', dict(rev_deg=30.0, box=BOX, init_from='fix_base10', label='Drum 30 deg, started from the captured-jet state')),
    # 30-degree seam (lead decisions 10.3 first fallback): robustness, all started from the captured state unless noted
    ('fix_a25_fromB', dict(rev_deg=25.0, box=BOX, init_from='fix_base10', label='Drum 25 deg, started from the captured-jet state')),
    ('fix_base20_T30_fromB', dict(rev_deg=20.0, box=BOX, T_exh=30.0, init_from='fix_base10',
                                  label='Drum 20 deg, exhaust 30 C (switch-on), started captured')),
    ('fix_a25_T30_fromB', dict(rev_deg=25.0, box=BOX, T_exh=30.0, init_from='fix_base10',
                               label='Drum 25 deg, exhaust 30 C (switch-on), started captured')),
    ('fix_a30_T45_fromB', dict(rev_deg=30.0, box=BOX, T_exh=45.0, init_from='fix_base10', label='Drum 30 deg, exhaust 45 C, started captured')),
    ('fix_a30_T30_fromB', dict(rev_deg=30.0, box=BOX, T_exh=30.0, init_from='fix_base10',
                               label='Drum 30 deg, exhaust 30 C (switch-on), started captured')),
    ('fix_a30_T30', dict(rev_deg=30.0, box=BOX, T_exh=30.0, label='Drum 30 deg, exhaust 30 C (switch-on), cold start')),
    ('fix_a30_T45', dict(rev_deg=30.0, box=BOX, T_exh=45.0, label='Drum 30 deg, exhaust 45 C, cold start')),
    ('fix_a30_Q3_fromB', dict(rev_deg=30.0, box=BOX, Q_out=3.0, Q_makeup=2.9, T_exh=75.0, init_from='fix_base10',
                              label='Drum 30 deg, Low 3 L/s, exhaust 75 C, started captured')),
    ('fix_a30_Q6_fromB', dict(rev_deg=30.0, box=BOX, Q_out=6.0, Q_makeup=5.9, T_exh=63.0, init_from='fix_base10',
                              label='Drum 30 deg, High 6 L/s, exhaust 63 C, started captured')),
    ('fix_a30_Q3', dict(rev_deg=30.0, box=BOX, Q_out=3.0, Q_makeup=2.9, T_exh=75.0, label='Drum 30 deg, Low 3 L/s, exhaust 75 C')),
    ('fix_a30_Q6', dict(rev_deg=30.0, box=BOX, Q_out=6.0, Q_makeup=5.9, T_exh=63.0, label='Drum 30 deg, High 6 L/s, exhaust 63 C')),
    ('fix_a30_Q6_T45_fromB', dict(rev_deg=30.0, box=BOX, Q_out=6.0, Q_makeup=5.9, T_exh=45.0, init_from='fix_base10',
                                  label='Drum 30 deg, High 6 L/s, exhaust 45 C, started captured')),
    ('fix_a30_fine_fromB', dict(rev_deg=30.0, box=BOX, refine=1.5, init_from='fix_base10',
                                label='Drum 30 deg, mesh refined (all sizes / 1.5), started captured')),
    ('fix_a30_duct', dict(rev_deg=30.0, box=BOX, seam_duct=6.0, label='Drum 30 deg, seam as a 6 mm inclined passage, cold start')),
    ('fix_duct10', dict(rev_deg=10.0, box=BOX, seam_duct=6.0, label='Drum 10 deg, seam as a 6 mm inclined passage, cold start (source of a captured field on the passage mesh)')),
    ('fix_a30_duct_fromB', dict(rev_deg=30.0, box=BOX, seam_duct=6.0, init_from='fix_duct10',
                                label='Drum 30 deg, seam as a 6 mm inclined passage, started from the captured field of fix_duct10 (same mesh)')),
    ('fix_a30_duct_fromB_nn', dict(rev_deg=30.0, box=BOX, seam_duct=6.0, init_from='fix_base10', soft_start=True, it=2700,
                                   label='Drum 30 deg, seam as a 6 mm inclined passage, started captured (passage cells filled from the nearest fluid cell)')),
    ('fix_a30_duct_fromB_soft', dict(rev_deg=30.0, box=BOX, seam_duct=6.0, init_from='fix_base10', soft_start=True, it=2700,
                                     label='Drum 30 deg, seam as a 6 mm inclined passage, started captured (relaxed first stage)')),
    ('fix_a30_cont', dict(rev_deg=30.0, box=BOX, init_from='fix_a30_fromB', it=3000,
                          label='Drum 30 deg, continuation of fix_a30_fromB by 3000 iterations (convergence of the head bubble)')),
    ('fix_a30_intglass_fromB', dict(rev_deg=30.0, box=BOX, glass='interior_fix', T_exh=60.0, init_from='fix_base10',
                                    label='Drum 30 deg, glass and exhaust (60 C) of the interior fix study baseline, started captured')),
    ('fix_a30_Q3_warmcap', dict(rev_deg=30.0, box=BOX, Q_out=3.0, Q_makeup=2.9, T_exh=75.0, T_cap=65.0, init_from='fix_a30_Q3_fromB',
                                label='Drum 30 deg, Low 3 L/s, exhaust 75 C, drum top / cap band / neck at 65 C (battery worst case, estimate)')),
    ('fix_a30_warmcap', dict(rev_deg=30.0, box=BOX, T_cap=60.0, init_from='fix_a30_fromB',
                             label='Drum 30 deg, drum top, cap band and neck at 60 C (estimate of the exhaust-warmed shell)')),
    ('fix_a30_hotglass', dict(rev_deg=30.0, box=BOX, glass='uniform85', init_from='fix_base10',
                              label='Drum 30 deg, glass outer surface 85 C everywhere, started captured')),
    # lead decisions 10.3 fallbacks (in the lead's order), each tested from the captured state of fix_base10
    ('fix_seamhi_fromB', dict(rev_deg=15.0, box=BOX, rev_bot=21.0, rev_top=25.0, top_R=2.0, init_from='fix_base10',
                              label='Drum 15 deg, seam higher (z 21-25, R2 top edge), started captured')),
    ('fix_lip3_fromB', dict(rev_deg=15.0, box=BOX, lip_out=3.0, init_from='fix_base10',
                            label='Drum 15 deg, 3 mm proud lip under the seam, started captured')),
    ('fix_shield_fromB', dict(rev_deg=15.0, box=BOX, shield=dict(z0=2.0, out=6.0, drop=3.0, t=1.2), init_from='fix_base10',
                              label='Drum 15 deg, inlet shield (6 mm ledge at z +2 with a 3 mm downward skirt), started captured')),
    ('fix_flare_fromB', dict(rev_deg=15.0, box=BOX, flare=dict(z0=4.0, r1=66.5, z1=-2.4, t=1.2), init_from='fix_base10',
                             label='Drum 15 deg, flared foot skirt (from z +4 at r 61.5 to r 66.5, z -2.4), started captured')),
    # robustness of the 15-degree drum (exhaust temperature, speeds, mesh, seam model, glass, warm drum top)
    ('fix_base15_T45', dict(rev_deg=15.0, box=BOX, T_exh=45.0, label='Drum 15 deg, exhaust 45 C')),
    ('fix_base10_T45', dict(rev_deg=10.0, box=BOX, T_exh=45.0, label='Drum 10 deg, exhaust 45 C')),
    ('fix_base20_T45', dict(rev_deg=20.0, box=BOX, T_exh=45.0, label='Drum 20 deg, exhaust 45 C')),
    # Low / High: exhaust temperature estimated from the provisional swept-dome runs (face mean 74.6 C at 3 L/s,
    # 66.5 C at 5 L/s, 60.5 C at 7.5 L/s): about 75 C at Low and 63 C at High
    ('fix_rec_Q3', dict(rev_deg=15.0, box=BOX, Q_out=3.0, Q_makeup=2.9, T_exh=75.0, label='Drum 15 deg, Low 3 L/s, exhaust 75 C')),
    ('fix_rec_Q6', dict(rev_deg=15.0, box=BOX, Q_out=6.0, Q_makeup=5.9, T_exh=63.0, label='Drum 15 deg, High 6 L/s, exhaust 63 C')),
    ('fix_rec_Q6_T45', dict(rev_deg=15.0, box=BOX, Q_out=6.0, Q_makeup=5.9, T_exh=45.0, label='Drum 15 deg, High 6 L/s, exhaust 45 C')),
    ('fix_rec_fine', dict(rev_deg=15.0, box=BOX, refine=1.5, label='Drum 15 deg, mesh refined (all sizes / 1.5)')),
    ('fix_rec_duct', dict(rev_deg=15.0, box=BOX, seam_duct=6.0,
                          label='Drum 15 deg, seam modelled as a 6 mm inclined passage (flow set at its inner end)')),
    ('fix_rec_hotglass', dict(rev_deg=15.0, box=BOX, glass='uniform85', label='Drum 15 deg, glass outer surface 85 C everywhere')),
    ('fix_rec_warmcap', dict(rev_deg=15.0, box=BOX, T_cap=60.0,
                             label='Drum 15 deg, drum top, cap band and neck at 60 C (warmed by the exhaust inside)')),
])


def case_def(name):
    if name in CASES_DEF:
        return dict(CASES_DEF[name])
    reg = os.path.join(FIX, 'cases_extra.json')
    if os.path.exists(reg):
        ex = json.load(open(reg))
        if name in ex:
            return dict(ex[name])
    raise SystemExit('unknown case %s' % name)


def fix_params(over):
    e = copy.deepcopy(DEF)
    for k, v in over.items():
        if k == 'label':
            continue
        if k not in e:
            raise KeyError('unknown parameter %r' % k)
        e[k] = v
    return e


def base_p():
    """Final-geometry parameters (glass, rim, pan) of the reviewed interior baseline."""
    return phgeom.params(**json.load(open(os.path.join(CFD, 'cases', 'final_Q4', 'params.json'))))


# ------------------------------------------------------------------------------------------------------------
# glass temperature of a swept dome (estimate from the provisional runs, README sections 1-13)
# ------------------------------------------------------------------------------------------------------------
def swept_glass_profile(p, dT=0.0):
    """Outer glass surface temperature (r_mm, T_C) of a swept dome at Medium.

    Source: inner glass temperature of the provisional air-wash cases T_Q3 and T_Q5 (glass inner mean 71.5 / 62.4 C,
    max 93.4 / 84.5 C), averaged (= Medium 4 L/s by linear interpolation in Q). The provisional radius is mapped
    piecewise linearly onto the final glass so that the slot exit (provisional r 64) lands on the new nozzle lip
    (r 76, lead decisions 10.2 item 4): hole 52 -> 46, exit 64 -> 76, edge 140 -> 140.  Outer surface from the inner
    one with the 3.0 mm glass: T_out = T_in - U (T_in - T_room) t / k."""
    prof = []
    for c in ('T_Q3', 'T_Q5'):
        q = phgeom.params(**json.load(open(os.path.join(CFD, 'cases', c, 'params.json'))))
        C = phpost.Case(os.path.join(CFD, 'cases', c), q, mean=True)
        g = C.t.patch_slice('glass')
        r = C.t.f_rc[g] * 1e3
        T = C.lat('T')[g] - 273.15
        o = np.argsort(r)
        prof.append((r[o], T[o]))
    rp = np.linspace(52.0, 140.0, 177)
    Tin = 0.5 * (np.interp(rp, *prof[0]) + np.interp(rp, *prof[1]))
    rf = np.interp(rp, [52.0, 64.0, 140.0], [46.0, 76.0, 140.0])
    U = phcase.U_ext(p)
    Tout = Tin - U * (Tin - p['T_amb']) * p['t_glass'] * 1e-3 / p['k_glass'] + dT
    out = [(40.0, float(Tout[0]))] + [(float(a), float(b)) for a, b in zip(rf, Tout)] + [(141.0, float(Tout[-1]))]
    return out


def glass_profile(p, kind):
    if kind == 'final_Q4':
        return ext_case.interior_glass_profile('final_Q4', p)
    if kind == 'swept':
        return swept_glass_profile(p)
    if kind == 'swept+15':
        return swept_glass_profile(p, 15.0)
    if kind == 'uniform85':
        return [(40.0, 85.0), (141.0, 85.0)]
    if kind == 'interior_fix':
        # snapshot of the interior fix study's baseline (cases/_glass_profile_fix_int_base.json)
        return [tuple(x) for x in json.load(open(os.path.join(CASES, '_glass_profile_fix_int_base.json')))['profile_r_mm_T_C']]
    raise ValueError(kind)


# ------------------------------------------------------------------------------------------------------------
# geometry
# ------------------------------------------------------------------------------------------------------------
def outline_drum(p, e):
    """Outer loop (CCW, fluid on the left), document frame (mm).  Each entry (r, z, name) names the segment that
    starts at that point."""
    G = phgeom.FinalGlass(p)
    d = phgeom.final_derived(p)
    L = []
    zb = d['z_floor'] - 3.0                      # cooktop plane under the pan (as ext_case)
    Rf, Zt = e['R_far'], e['Z_top']
    L.append((p['R_floor'] + 3.0, zb, 'cooktop'))
    L.append((Rf, zb, 'far_side'))
    L.append((Rf, Zt, 'far_top'))
    L.append((0.0, Zt, 'axis'))
    # grip head (top with the 45-degree halo chamfer), underside, neck
    hr, ht, hb, ch = e['head_r'], e['head_top'], e['head_bot'], e['head_ch']
    L.append((0.0, ht, 'head'))
    L.append((hr - ch, ht, 'head'))
    L.append((hr, ht - ch, 'head'))
    L.append((hr, hb, 'head'))
    L.append((e['neck_r'], hb, 'cap'))
    # drum top with an R(top_R) edge, cap band down to the seam
    R0, zt, Rr = e['puck_r'], e['puck_top'], e['top_R']
    co = e['cap_out']
    Rc = R0 + co                                 # cap band radius (proud upper lip / visor if cap_out > 0)
    L.append((e['neck_r'], zt, 'cap'))
    n = 8
    for i in range(n):
        a = 0.5 * math.pi * i / n
        L.append((Rc - Rr + Rr * math.sin(a), zt - Rr + Rr * math.cos(a), 'cap'))
    L.append((Rc, zt - Rr, 'cap'))
    a = math.radians(e['rev_deg'])
    if co > 0:
        L.append((Rc, e['rev_top'], 'cap'))      # visor underside back to the drum face
    # seam
    if e['seam_duct'] > 0:
        Ld = e['seam_duct']
        dz = Ld * math.tan(a)
        L.append((R0, e['rev_top'], 'puck'))
        L.append((R0 - Ld, e['rev_top'] - dz, 'reveal'))
        L.append((R0 - Ld, e['rev_bot'] - dz, 'puck'))
    else:
        L.append((R0, e['rev_top'], 'reveal'))
    # lower lip
    L.append((R0, e['rev_bot'], 'puck'))
    if e['lip_out'] > 0:
        L.append((R0 + e['lip_out'], e['rev_bot'], 'puck'))
        L.append((R0 + e['lip_out'], e['rev_bot'] - e['lip_t'], 'puck'))
        L.append((R0, e['rev_bot'] - e['lip_t'], 'puck'))
    # inlet shield (thin plate out from the drum face, then down) or foot flare
    sh = e['shield']
    if sh:
        t = sh['t']
        L.append((R0, sh['z0'], 'puck'))
        L.append((R0 + sh['out'], sh['z0'], 'puck'))
        L.append((R0 + sh['out'], sh['z0'] - sh['drop'], 'puck'))
        L.append((R0 + sh['out'] - t, sh['z0'] - sh['drop'], 'puck'))
        L.append((R0 + sh['out'] - t, sh['z0'] - t, 'puck'))
        L.append((R0, sh['z0'] - t, 'puck'))
    fl = e['flare']
    if fl:
        # conical skirt of normal thickness t from the drum face at z0 to the tip (r1, z1); inner face back to the
        # skirt inner wall (puck_r - skirt_t), drum foot replaced by the flare
        t = fl['t']
        dr, dzf = fl['r1'] - R0, fl['z1'] - fl['z0']
        ln = math.hypot(dr, dzf)
        nr, nz = -dzf / ln, dr / ln                   # unit normal pointing up-outward... (left of the outer line)
        # offset of the inner surface: towards the inside (down-inward) by t
        ir, iz = -nr * t, -nz * t
        L.append((R0, fl['z0'], 'puck'))
        L.append((fl['r1'], fl['z1'], 'puck'))
        L.append((fl['r1'] + ir, fl['z1'] + iz, 'puck'))
        # inner face back to the skirt inner wall
        k = (R0 - e['skirt_t'] - (fl['r1'] + ir)) / dr
        zi = fl['z1'] + iz + k * dzf
        L.append((R0 - e['skirt_t'], zi, 'puck'))
        L.append((R0 - e['skirt_t'], e['deck_z'], 'puck'))
    else:
        L.append((R0, e['foot_z'], 'puck'))
        L.append((R0 - e['skirt_t'], e['foot_z'], 'puck'))
        L.append((R0 - e['skirt_t'], e['deck_z'], 'puck'))
    # deck underside, chimney wall, sink (top of the hub annulus), hub top, hub face
    L.append((e['ann_ri'], e['deck_z'], 'puck'))
    L.append((e['ann_ri'], e['hub_top'], 'inlet_gap'))
    L.append((e['ann_ro'], e['hub_top'], 'puck'))
    L.append((e['hub_r'], e['hub_top'], 'puck'))
    # glass top from the hub out to the edge (under the drum too: frit band)
    r0 = e['hub_r']
    n = 40
    for i in range(n + 1):
        r = r0 + (p['g_edge'] - 1.0 - r0) * i / n
        L.append((r, G.top(r), 'glass_top' if i < n else 'rim_top'))
    ze = G.top(p['g_edge'])
    L.append((p['g_edge'] + 1.2, ze + 0.3, 'rim_top'))
    L.append((p['g_edge'] + 1.5, p['seat_z'] + 2.0, 'rim_top'))
    L.append((166.0, p['seat_z'] + 0.8, 'rim_top'))
    L.append((166.0, p['seat_z'] - 0.8, 'rim_top'))
    L.append((d['r_pan_out'], p['seat_z'], 'pan_out'))
    L.append((d['r_pan_out'], d['z_pr'], 'pan_out'))
    L.append((p['R_floor'] + 3.0 + 1.5, zb + 2.0, 'pan_out'))
    return [_dedupe(L)]


def _dedupe(L):
    out = []
    for q in L:
        if out and abs(out[-1][0] - q[0]) < 1e-9 and abs(out[-1][1] - q[1]) < 1e-9:
            out[-1] = (q[0], q[1], q[2])          # keep the later name (it names the segment that follows)
            continue
        out.append(q)
    return out


def outline(p, e):
    if e['geometry'] == 'failed':
        ee = ext_case.ext_params(p, {})
        for k in ('R_far', 'Z_top', 'puck_r', 'puck_top', 'neck_r', 'head_bot', 'head_top', 'head_r', 'gap_bot', 'gap_top',
                  'rev_bot', 'rev_top'):
            ee[k] = e[k] if k not in ('puck_top',) else ee[k]
        return ext_case.outline(p, ee)
    return outline_drum(p, e)


def write_geo(p, e, geo, msh):
    """As ext_case.write_geo (identical output without a box and with refine 1), plus the optional box."""
    loops = outline(p, e)
    f = 1.0 / e['refine']
    pts, pid, lines, ids = [], {}, [], []

    def P(r, z):
        k = (round(r, 7), round(z, 7))
        if k not in pid:
            pts.append((r, z))
            pid[k] = len(pts)
        return pid[k]
    L = loops[0]
    for i in range(len(L)):
        r1, z1, nm = L[i]
        r2, z2, _ = L[(i + 1) % len(L)]
        ln = math.hypot(r2 - r1, z2 - z1)
        ns = max(1, int(math.ceil(ln / (8.0 * f))))
        for k in range(ns):
            a = (r1 + (r2 - r1) * k / ns, z1 + (z2 - z1) * k / ns)
            b = (r1 + (r2 - r1) * (k + 1) / ns, z1 + (z2 - z1) * (k + 1) / ns)
            lines.append((len(lines) + 1, P(*a), P(*b), nm))
            ids.append(len(lines))
    hc = e['h_core'] * f
    o = ['SetFactory("Built-in");']
    for i, (r, z) in enumerate(pts):
        o.append('Point(%d) = {%.9g, %.9g, 0, %g};' % (i + 1, r, z, hc))
    for (lid, a, b, nm) in lines:
        o.append('Line(%d) = {%d, %d};' % (lid, a, b))
    o.append('Curve Loop(1) = {%s};' % ', '.join(str(x) for x in ids))
    o.append('Plane Surface(1) = {1};')
    names = []
    for l in lines:
        if l[3] not in names:
            names.append(l[3])
    for k, nm in enumerate(names):
        o.append('Physical Curve("%s", %d) = {%s};' % (nm, k + 1, ', '.join(str(l[0]) for l in lines if l[3] == nm)))
    o.append('Physical Surface("fluid", 100) = {1};')
    wall = [str(l[0]) for l in lines if l[3] in WALLS + ['reveal', 'inlet_gap'] and l[3] not in ('cooktop',)]
    fine = [str(l[0]) for l in lines if l[3] in ('reveal', 'inlet_gap', 'puck', 'glass_top', 'cap')]
    o.append('Field[1] = Distance; Field[1].CurvesList = {%s}; Field[1].Sampling = 40;' % ', '.join(wall))
    o.append('Field[2] = MathEval; Field[2].F = "Min(%g, %g + %g*F1)";' % (hc, e['h_wall'] * f, e['growth']))
    o.append('Field[3] = Distance; Field[3].CurvesList = {%s}; Field[3].Sampling = 60;' % ', '.join(fine))
    o.append('Field[4] = MathEval; Field[4].F = "Min(%g, %g + %g*F3)";' % (hc, e['h_fine'] * f, e['growth'] * 0.6))
    if e.get('box'):
        b = e['box']
        o.append('Field[6] = Box; Field[6].VIn = %g; Field[6].VOut = %g; Field[6].XMin = %g; Field[6].XMax = %g; '
                 'Field[6].YMin = %g; Field[6].YMax = %g; Field[6].Thickness = %g;' % (b['h'] * f, hc, b['r0'], b['r1'], b['z0'], b['z1'], b['th']))
        o.append('Field[5] = Min; Field[5].FieldsList = {2, 4, 6};')
    else:
        o.append('Field[5] = Min; Field[5].FieldsList = {2, 4};')
    o.append('Background Field = 5;')
    o += ['Mesh.MeshSizeExtendFromBoundary = 0;', 'Mesh.MeshSizeFromPoints = 0;', 'Mesh.MeshSizeFromCurvature = 0;',
          'Mesh.Algorithm = 6;', 'Mesh.RecombineAll = 1;', 'Mesh.RecombinationAlgorithm = 1;', 'Mesh.Smoothing = 20;',
          'Mesh.MshFileVersion = 2.2;', 'Mesh 2;', 'Save "%s";' % msh]
    open(geo, 'w').write('\n'.join(o) + '\n')


# ------------------------------------------------------------------------------------------------------------
# case files (boundary conditions as ext_case.write_case; adds the 'cap' wall and the sink options)
# ------------------------------------------------------------------------------------------------------------
def write_case(p, e, case, topo, ic):
    Ta = p['T_amb'] + 273.15
    ra = phcase.rho_amb(p)
    full = topo.full
    pres = [n for n in topo.patch_order if n not in ('front', 'back')]
    w = lambda rel, cls, body: phcase._w(case, rel, cls, body)       # noqa: E731
    bf = ext_case.bf
    T_ex = ic['T_exh_C'] + 273.15
    rho_ex = p['p_amb'] / (phcase.R_AIR * T_ex)
    if e['geometry'] == 'failed':
        r_rev = e['puck_r']
    else:
        r_rev = e['puck_r'] - e['seam_duct']
    A_rev = 2 * math.pi * r_rev * MM * (e['rev_top'] - e['rev_bot']) * MM
    a = math.radians(e['rev_deg'])
    V = ic['mdot_out'] / (rho_ex * A_rev * math.cos(a))
    U = {}
    for n in pres:
        if n in WALLS:
            U[n] = 'type noSlip;'
        elif n == 'reveal':
            t0 = 0 if e.get('init_from') else 200      # no ramp for a warm start (hysteresis test)
            v0 = (V * math.cos(a), V * math.sin(a)) if t0 == 0 else (0.0, 0.0)
            args = v0 + (max(t0, 1),) + (V * math.cos(a), V * math.sin(a), V * math.cos(a), V * math.sin(a))
            U[n] = ('type uniformFixedValue;\nuniformValue table ((0 (%.9g 0 %.9g)) (%d (%.9g 0 %.9g)) (1e9 (%.9g 0 %.9g)));\nvalue uniform (0 0 0);'
                    % args)
        elif n == 'inlet_gap':
            mf = ic['mdot_makeup'] / full
            r0 = mf if e.get('init_from') else 0.0
            if e['sink_bc'] == 'inlet_old':
                U[n] = ('type flowRateInletVelocity;\nmassFlowRate table ((0 0) (200 %.9g) (1e9 %.9g));\nrhoInlet %.6g;\nvalue uniform (0 0 0);'
                        % (-mf, -mf, ra))
            else:
                U[n] = ('type flowRateOutletVelocity;\nmassFlowRate table ((0 %.9g) (200 %.9g) (1e9 %.9g));\nrhoOutlet %.6g;\nvalue uniform (0 0 0);'
                        % (r0, mf, mf, ra))
        else:
            U[n] = 'type pressureInletOutletVelocity;\nvalue uniform (0 0 0);'
    w('0/U', 'volVectorField', 'dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (0 0 0);\n' + bf(U, topo))
    P = {}
    for n in pres:
        if n in OPEN:
            sl = topo.patch_slice(n)
            p0 = p['p_amb'] - ra * phcase.G * topo.f_zc[sl]
            P[n] = 'type prghTotalPressure;\np0 %s;\nvalue uniform %.9g;' % (phfoam.fmt_list(p0).rstrip(), p['p_amb'])
        else:
            P[n] = 'type fixedFluxPressure;\nvalue uniform %.9g;' % p['p_amb']
    w('0/p_rgh', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField uniform %.9g;\n' % p['p_amb'] + bf(P, topo))
    if e.get('hydro_init', True):
        # Initial condition only: hydrostatic p (= p_amb - rho_amb g z), so that p_rgh = p - rho gh, which
        # buoyantSimpleFoam recomputes from p at start-up, is uniform and matches the open boundaries.  With the
        # uniform p of ext_case.py the interior starts about 5 Pa out of balance with the open boundaries over the
        # 0.55 m tall room, which drives a spurious side-to-top through-flow of about 17 kg/s and 50-200 m/s at the
        # open boundaries in the first iterations (found in this study; the failed geometry survives it, the drum
        # geometry diverged at iteration 21).
        pin = p['p_amb'] - ra * phcase.G * topo.c_z
        pb = {n: 'type calculated;\nvalue %s;' % phfoam.fmt_list(p['p_amb'] - ra * phcase.G * topo.f_zc[topo.patch_slice(n)]).rstrip()
              for n in pres}
        w('0/p', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField %s;\n' % phfoam.fmt_list(pin).rstrip() + bf(pb, topo))
    else:
        w('0/p', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField uniform %.9g;\n' % p['p_amb'] +
          bf({n: 'type calculated;\nvalue uniform %.9g;' % p['p_amb'] for n in pres}, topo))
    T = {}
    gr, gT = np.array(ic['glass_T_profile']).T
    for n in pres:
        if n == 'glass_top':
            sl = topo.patch_slice(n)
            Tf = np.interp(topo.f_rc[sl] / MM, gr, gT) + 273.15
            T[n] = 'type fixedValue;\nvalue %s;' % phfoam.fmt_list(Tf).rstrip()
        elif n == 'rim_top':
            T[n] = 'type fixedValue;\nvalue uniform %.6g;' % (ic['T_rim_C'] + 273.15)
        elif n == 'pan_out':
            T[n] = 'type fixedValue;\nvalue uniform %.6g;' % (p['T_wall'] + 273.15)
        elif n == 'reveal':
            T[n] = 'type fixedValue;\nvalue uniform %.6g;' % T_ex
        elif n == 'cap' and ic.get('T_cap_C') is not None:
            T[n] = 'type fixedValue;\nvalue uniform %.6g;' % (ic['T_cap_C'] + 273.15)
        elif n in ('puck', 'cap', 'head', 'cooktop', 'inlet_gap'):
            T[n] = 'type zeroGradient;'
        else:
            T[n] = 'type inletOutlet;\ninletValue uniform %.6g;\nvalue uniform %.6g;' % (Ta, Ta)
    w('0/T', 'volScalarField', 'dimensions [0 0 0 1 0 0 0];\ninternalField uniform %.6g;\n' % Ta + bf(T, topo))
    k0, om0 = 1e-4, 10.0
    K, O, NU, AT, S = {}, {}, {}, {}, {}
    for n in pres:
        if n in WALLS:
            K[n] = 'type kLowReWallFunction;\nvalue uniform 1e-10;'
            O[n] = 'type omegaWallFunction;\nvalue uniform %g;' % om0
            NU[n] = 'type nutLowReWallFunction;\nvalue uniform 0;'
            AT[n] = 'type compressible::alphatWallFunction;\nPrt 0.85;\nvalue uniform 0;'
            S[n] = 'type zeroGradient;'
        elif n == 'reveal':
            K[n] = 'type turbulentIntensityKineticEnergyInlet;\nintensity 0.05;\nvalue uniform %g;' % k0
            O[n] = 'type turbulentMixingLengthFrequencyInlet;\nmixingLength 0.0005;\nk k;\nvalue uniform %g;' % om0
            NU[n] = 'type calculated;\nvalue uniform 0;'
            AT[n] = 'type calculated;\nvalue uniform 0;'
            S[n] = 'type fixedValue;\nvalue uniform 1;'
        elif n == 'inlet_gap':
            K[n] = 'type zeroGradient;'
            O[n] = 'type zeroGradient;'
            NU[n] = 'type calculated;\nvalue uniform 0;'
            AT[n] = 'type calculated;\nvalue uniform 0;'
            S[n] = 'type zeroGradient;'
        else:
            K[n] = 'type inletOutlet;\ninletValue uniform %g;\nvalue uniform %g;' % (k0, k0)
            O[n] = 'type inletOutlet;\ninletValue uniform %g;\nvalue uniform %g;' % (om0, om0)
            NU[n] = 'type calculated;\nvalue uniform 0;'
            AT[n] = 'type calculated;\nvalue uniform 0;'
            S[n] = 'type inletOutlet;\ninletValue uniform 0;\nvalue uniform 0;'
    w('0/k', 'volScalarField', 'dimensions [0 2 -2 0 0 0 0];\ninternalField uniform %g;\n' % k0 + bf(K, topo))
    w('0/omega', 'volScalarField', 'dimensions [0 0 -1 0 0 0 0];\ninternalField uniform %g;\n' % om0 + bf(O, topo))
    w('0/nut', 'volScalarField', 'dimensions [0 2 -1 0 0 0 0];\ninternalField uniform 0;\n' + bf(NU, topo))
    w('0/alphat', 'volScalarField', 'dimensions [1 -1 -1 0 0 0 0];\ninternalField uniform 0;\n' + bf(AT, topo))
    w('0/s', 'volScalarField', 'dimensions [0 0 0 0 0 0 0];\ninternalField uniform 0;\n' + bf(S, topo))
    q = dict(p)
    q['radiation'] = False
    q['geom'] = 'exterior'
    phcase.write_constant(q, case)
    return dict(V_reveal=V, A_reveal_cm2=A_rev * 1e4, rho_exh=rho_ex, r_reveal_mm=r_rev)


def warm_fields(case, topo, src_name):
    """Replace the internalField of every 0/ field with the converged (last-iteration) field of fix case
    `src_name`, linearly interpolated onto this mesh (nearest cell outside the source's convex hull)."""
    import re
    from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
    src = os.path.join(CASES, src_name)
    ts = phfoam.latest_time(src)
    st = phmesh.Topo(os.path.join(src, 'mesh2d.npz'))
    P0 = np.c_[st.c_r, st.c_z]
    P1 = np.c_[topo.c_r, topo.c_z]
    same = st.ncell == topo.ncell and np.allclose(P0, P1)
    for fld in ('U', 'p_rgh', 'p', 'T', 'k', 'omega', 'nut', 'alphat', 's'):
        F = phfoam.Field(os.path.join(src, ts, fld))
        v = F.internal_array(st.ncell)
        if np.ndim(v) == 0:
            v = np.full(st.ncell, float(v)) if fld != 'U' else np.tile(np.asarray(v, float), (st.ncell, 1))
        v = np.asarray(v, float)
        if same:
            w_ = v
        else:
            cols = v.reshape(st.ncell, -1)
            out = np.empty((topo.ncell, cols.shape[1]))
            from scipy.spatial import cKDTree
            dist, _ = cKDTree(P0).query(P1)
            solid_before = dist > 1.0e-3        # target cell > 1 mm from any source cell centre: it was solid in the source
            for j in range(cols.shape[1]):
                li = LinearNDInterpolator(P0, cols[:, j])(P1)
                bad = np.isnan(li) | solid_before
                if bad.any():
                    li[bad] = NearestNDInterpolator(P0, cols[:, j])(P1[bad])
                out[:, j] = li
            w_ = out if fld == 'U' else out[:, 0]
        if fld == 'U':
            w_ = np.asarray(w_).reshape(-1, 3)
            w_[:, 1] = 0.0
        if fld in ('k', 'omega', 'nut', 'alphat'):
            w_ = np.maximum(w_, 0.0 if fld in ('nut', 'alphat') else 1e-12)
        path = os.path.join(case, '0', fld)
        txt = open(path).read()
        new = 'internalField   %s;' % phfoam.fmt_list(w_, vec=(fld == 'U')).rstrip()
        txt = re.sub(r'internalField\s+(uniform\s+[^;]+|nonuniform[^;]+);', lambda m_: new, txt, count=1)
        open(path, 'w').write(txt)
    return dict(src=src_name, time=ts, same_mesh=bool(same))


def foam(cmd, case, log, append=True):
    """run_case.foam with `nice` (shared machine)."""
    exe = os.path.join(run_case.FIX, 'bin', cmd[0])
    if not os.path.exists(exe):
        exe = cmd[0]
    with open(os.path.join(case, log), 'a' if append else 'w') as fh:
        r = subprocess.run(['nice', '-n', '10', exe] + cmd[1:], cwd=case, env=run_case.foam_env(), stdout=fh,
                           stderr=subprocess.STDOUT)
    return r.returncode


def make_ic(p, e):
    ra = phcase.rho_amb(p)
    ic = dict(T_exh_C=float(e['T_exh']),
              mdot_out=e['mdot_out'] if e['mdot_out'] is not None else e['Q_out'] * 1e-3 * ra,
              mdot_makeup=e['mdot_makeup'] if e['mdot_makeup'] is not None else e['Q_makeup'] * 1e-3 * ra,
              glass_T_profile=glass_profile(p, e['glass']), glass_kind=e['glass'],
              T_rim_C=float(e['T_rim']), T_cap_C=e['T_cap'])
    return ic


def run(name, fresh=True):
    over = case_def(name)
    label = over.get('label', name)
    e = fix_params(over)
    if e.get('init_from') and 'it' not in over:
        e['it'] = 2400            # warm start: 1800 + 600 averaged (the state settles within about 500 iterations)
    p = base_p()
    case = os.path.join(CASES, name)
    if os.path.isdir(case):
        if not fresh:
            raise SystemExit('%s exists' % case)
        shutil.rmtree(case)
    os.makedirs(os.path.join(case, 'system'), exist_ok=True)
    t0 = time.time()
    ic = make_ic(p, e)
    geo, msh = os.path.join(case, 'mesh2d.geo'), os.path.join(case, 'mesh2d.msh')
    write_geo(p, e, geo, msh)
    phmesh.run_gmsh(geo, os.path.join(case, 'log.gmsh'))
    xy, cells, bedges = phmesh.read_msh2(msh)
    pt = OrderedDict([(n, 'wall') for n in WALLS] + [('reveal', 'patch'), ('inlet_gap', 'patch')] + [(n, 'patch') for n in OPEN])
    topo = phmesh.build_wedge(xy, cells, bedges, p['wedge_deg'], case, pt)
    phmesh.save_topo(topo, os.path.join(case, 'mesh2d.npz'))
    os.remove(msh)
    topo = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    info = write_case(p, e, case, topo, ic)
    if e.get('init_from'):
        info['warm_start'] = warm_fields(case, topo, e['init_from'])
    ext_case._schemes(dict(p), case)
    ext_case.write_ctrl(p, case, 50)
    foam(['checkMesh'], case, 'log.checkMesh', append=False)
    ok = 'Mesh OK' in open(os.path.join(case, 'log.checkMesh')).read()
    print('[%s] %s: mesh %d cells, checkMesh %s; jet %.2f m/s at %.1f C, sink %.3f g/s' %
          (name, label, topo.ncell, 'OK' if ok else 'FAILED', info['V_reveal'], ic['T_exh_C'], ic['mdot_makeup'] * 1e3), flush=True)
    json.dump(dict(name=name, label=label, e=e, ic=ic, info=info, src_params='cases/final_Q4/params.json'),
              open(os.path.join(case, 'ext_setup.json'), 'w'), indent=1)
    if not ok:
        raise SystemExit('[%s] checkMesh failed' % name)
    rx1 = dict(U=0.3, h=0.5, p_rgh=0.3, turb=0.5, rho=0.05)
    if e['soft_start']:
        rx1 = dict(U=0.15, h=0.2, p_rgh=0.15, turb=0.3, rho=0.02)
    stages = [(300, False, rx1), (e['it'] - 300 - e['it_avg'], True, None), (e['it_avg'], True, 'avg')]
    if e.get('init_from'):
        stages = [(e['it'] - e['it_avg'], True, None), (e['it_avg'], True, 'avg')]
        if e['soft_start']:
            # warm start onto a mesh with new fluid regions (e.g. the seam passage inside the old drum wall): a relaxed
            # first-order stage first, so the interpolated field can adjust before the second-order solve
            stages = [(300, False, rx1), (e['it'] - 300 - e['it_avg'], True, None), (e['it_avg'], True, 'avg')]
    it = 0
    for n_it, so, rx in stages:
        q = dict(p)
        q['second_order'] = so
        if isinstance(rx, dict):
            q['relax'] = rx
        ext_case._schemes(q, case)
        ext_case.write_ctrl(p, case, it + n_it, avg_start=it if rx == 'avg' else None)
        ts = time.time()
        rc = foam(['buoyantSimpleFoam'], case, 'log.solver')
        run_case.clean_times(case)
        it += n_it
        if rc != 0:
            raise SystemExit('[%s] solver failed (rc %d)' % (name, rc))
        print('[%s] stage to it=%d done (%.0f s)' % (name, it, time.time() - ts), flush=True)
    m = metrics(name)
    m['wall_time_s'] = time.time() - t0
    json.dump(m, open(os.path.join(case, 'metrics.json'), 'w'), indent=1, sort_keys=True)
    print('[%s] recirculation %.2f %% of the exhaust; exhaust share of make-up %.2f %%; make-up %.2f C (max %.2f C)'
          % (name, m['recirc_pct_of_exhaust'], m['makeup_exhaust_fraction_pct'], m['T_makeup_C'], m['T_makeup_max_C']), flush=True)
    return m


# ------------------------------------------------------------------------------------------------------------
# metrics
# ------------------------------------------------------------------------------------------------------------
def _interp_cells(t, values):
    from scipy.interpolate import LinearNDInterpolator
    pts = np.c_[t.c_r * 1e3, t.c_z * 1e3]
    return LinearNDInterpolator(pts, values)


def metrics(name):
    case = os.path.join(CASES, name)
    st = json.load(open(os.path.join(case, 'ext_setup.json')))
    p = base_p()
    e, ic = st['e'], st['ic']
    m = ext_case.ext_metrics(case, p, e, ic)
    m['label'] = st['label']
    m['T_exh_C'] = ic['T_exh_C']
    m['glass_kind'] = ic.get('glass_kind')
    m['jet_speed_ms'] = st['info']['V_reveal']
    c = phpost.Case(case, p, mean=m['fields'] == 'iteration-averaged')
    t = c.t
    Uc = c.cell('U')
    spd = np.hypot(Uc[:, 0], Uc[:, 2])
    Tc = c.cell('T') - 273.15
    sc = c.cell('s')
    r, z = t.c_r * 1e3, t.c_z * 1e3
    # stream-function closure (mean flow)
    try:
        psi, err = c.stream_function()
        m['psi_closure_err_gs'] = float(err) * 1e3
    except Exception as ex:      # noqa: BLE001
        m['psi_closure_err_gs'] = None
    # make-up path: where does the inlet air come from? tracer and T at the drum foot opening (line r = puck_r,
    # from the glass to the drum foot), mass-flow weighted over the inflowing part
    G = phgeom.FinalGlass(p)
    fT, fS, fU = _interp_cells(t, Tc), _interp_cells(t, sc), _interp_cells(t, Uc[:, 0])
    if e['geometry'] == 'drum' and not e.get('flare'):
        R0 = e['puck_r'] + 0.3
        zz = np.linspace(G.top(R0) + 0.05, e['foot_z'] - 0.05, 60)
        ur = fU(np.full_like(zz, R0), zz)
        ss = fS(np.full_like(zz, R0), zz)
        TT = fT(np.full_like(zz, R0), zz)
        wgt = np.clip(-ur, 0, None)
        if np.nansum(wgt) > 0:
            m['mouth_s_inflow_avg'] = float(np.nansum(wgt * ss) / np.nansum(wgt))
            m['mouth_T_inflow_avg_C'] = float(np.nansum(wgt * TT) / np.nansum(wgt))
            m['mouth_u_in_max_ms'] = float(np.nanmax(-ur))
    # hand / head exposure (undisturbed mean field; the hand itself would change it)
    hr, ht, hb = e['head_r'], e['head_top'], e['head_bot']
    ex = {}

    def zone(mask):
        if not np.any(mask):
            return None
        vol = t.c_vol[mask]
        return dict(T_mean_C=float(np.sum(Tc[mask] * vol) / np.sum(vol)), T_max_C=float(Tc[mask].max()),
                    speed_mean_ms=float(np.sum(spd[mask] * vol) / np.sum(vol)), speed_max_ms=float(spd[mask].max()),
                    s_max=float(sc[mask].max()), ncells=int(mask.sum()))
    ex['above_head_0_10mm'] = zone((r < hr) & (z > ht) & (z < ht + 10))
    ex['above_head_10_30mm'] = zone((r < hr + 10) & (z > ht + 10) & (z < ht + 30))
    ex['beside_head_0_10mm'] = zone((r > hr) & (r < hr + 10) & (z > hb) & (z < ht))
    ex['under_head_neck'] = zone((r > e['neck_r']) & (r < hr) & (z > e['puck_top']) & (z < hb))
    ex['shell_5mm_around_head'] = zone(((r < hr + 5) & (z > ht) & (z < ht + 5)) | ((r > hr) & (r < hr + 5) & (z > hb - 5) & (z < ht + 5))
                                       | ((r > e['neck_r']) & (r < hr) & (z > hb - 5) & (z < hb)))
    ex['forearm_side_z40_80_r40_150'] = zone((r > hr) & (r < 150) & (z > 40) & (z < 80))
    # adiabatic head surface temperature (zeroGradient wall = adjacent gas)
    hs = t.patch_slice('head')
    Th = c.lat('T')[hs] - 273.15
    fa = t.f_area[hs]
    fr, fz = t.f_rc[hs] * 1e3, t.f_zc[hs] * 1e3
    parts = dict(top=fz > ht - e['head_ch'] - 0.01, side=(fz < ht - e['head_ch'] + 0.01) & (fr > hr - 0.01) & (fz > hb + 0.01),
                 bottom=fz < hb + 0.01)
    ex['head_surface'] = {k: dict(T_mean_C=float(np.sum(Th[v] * fa[v]) / np.sum(fa[v])), T_max_C=float(Th[v].max()))
                          for k, v in parts.items() if np.any(v)}
    # profiles: vertical above the head axis and beside the head; horizontal lines for a forearm
    prof = {}
    zz = np.array([62, 65, 70, 80, 100, 150.0])
    prof['axis_r5'] = dict(z=zz.tolist(), T_C=fT(np.full_like(zz, 5.0), zz).tolist(), speed_ms=_interp_cells(t, spd)(np.full_like(zz, 5.0), zz).tolist())
    zz = np.array([40, 45, 50, 55, 58.0])
    for rr in (40.0, 45.0):
        prof['beside_r%d' % rr] = dict(z=zz.tolist(), T_C=fT(np.full_like(zz, rr), zz).tolist(), speed_ms=_interp_cells(t, spd)(np.full_like(zz, rr), zz).tolist())
    rr = np.array([40, 50, 60, 70, 80, 100, 120, 150.0])
    for zl in (30.0, 45.0, 60.0):
        prof['horizontal_z%d' % zl] = dict(r=rr.tolist(), T_C=fT(rr, np.full_like(rr, zl)).tolist(), speed_ms=_interp_cells(t, spd)(rr, np.full_like(rr, zl)).tolist(),
                                            s=fS(rr, np.full_like(rr, zl)).tolist())
    ex['profiles'] = prof
    m['exposure'] = ex
    # exhaust jet path: height of the tracer maximum at several radii, and its value
    jet = {}
    for rr in (70.0, 80.0, 100.0, 120.0, 150.0, 200.0):
        mask = (np.abs(r - rr) < 1.5) & (z > -20)
        if np.any(mask):
            i = np.argmax(np.where(mask, sc, -1))
            jet['r%d' % rr] = dict(z_smax=float(z[i]), s_max=float(sc[i]), T_C=float(Tc[i]), speed_ms=float(spd[i]))
    m['jet_path'] = jet
    # where does the air feeding the inlet come from: tracer max in the region below the seam next to the drum
    near = (r > e['puck_r']) & (r < e['puck_r'] + 15) & (z > G.top(e['puck_r']) - 2) & (z < e['rev_bot'])
    m['near_drum_below_seam'] = zone(near)
    return m


# ------------------------------------------------------------------------------------------------------------
def queue(names, jobs):
    """Run cases with at most `jobs` solvers at a time (each case is a separate process)."""
    pend = list(names)
    procs = []

    def n_running():
        # every 'ext_fix.py run' process on the machine (also those of another queue), so that at most `jobs`
        # of this study's solvers run at a time
        r = subprocess.run(['pgrep', '-f', 'ext_fix.py run '], stdout=subprocess.PIPE, text=True)
        return len([x for x in r.stdout.split() if x.strip()])
    while pend or procs:
        while pend and n_running() < jobs:
            nm = pend.pop(0)
            log = open(os.path.join(CASES, nm + '.run.log'), 'w')
            pr = subprocess.Popen([sys.executable, os.path.abspath(__file__), 'run', nm], stdout=log, stderr=subprocess.STDOUT)
            procs.append((nm, pr, log))
            print('started', nm, flush=True)
        time.sleep(5)
        for x in list(procs):
            if x[1].poll() is not None:
                x[2].close()
                print('finished', x[0], 'rc', x[1].returncode, flush=True)
                procs.remove(x)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['run', 'queue', 'post'])
    ap.add_argument('names', nargs='+')
    ap.add_argument('-j', type=int, default=2)
    a = ap.parse_args()
    os.makedirs(CASES, exist_ok=True)
    if a.cmd == 'run':
        for nm in a.names:
            run(nm)
    elif a.cmd == 'queue':
        queue(a.names, min(a.j, 2))
    else:
        for nm in a.names:
            m = metrics(nm)
            old = os.path.join(CASES, nm, 'metrics.json')
            if os.path.exists(old):
                m['wall_time_s'] = json.load(open(old)).get('wall_time_s')
            json.dump(m, open(old, 'w'), indent=1, sort_keys=True)
            print(json.dumps({k: v for k, v in m.items() if not isinstance(v, (dict, list))}, indent=1))
