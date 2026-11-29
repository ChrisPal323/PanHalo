#!/usr/bin/env python3
"""
PanHalo V2 gas study, EXTERIOR: the room air round the lid on a gas hob (cases gas/cases/gas_*).

Reuses the reviewed exterior set-up of `fix/ext_fix.py` / `fix/final_ext.py` (README 14.5, 14.9, 15.2, 15.3):
axisymmetric 5-degree wedge, buoyantSimpleFoam (rebuilt v1912), steady RANS k-omega SST with low-Re walls, buoyant
perfect-gas air (cp 1010), no gas radiation, the same fvSchemes / fvSolution (phcase.write_system via
ext_case._schemes), hydrostatic initial p, flowRateOutletVelocity make-up sink, seam as an angled fixed-velocity face
carrying the exhaust mass flow, open room boundaries at hydrostatic total pressure, 25 C.  The drum geometry is
ext_fix.outline_drum unchanged (drum r 61.5, seam z +19..+23 aimed 30 degrees up, open shadow gap at the drum foot,
make-up path to the top of the hub annulus).

What this study adds (everything is switchable; induction cases use the same new boundary conditions):

  * gas burner (hob='gas'): the hob plane is moved 35 mm below the pan base (pan supports); the burner and its
    flames are a closed box under the pan (r < 126) whose upper 15 mm, right under the pan base at the pan's bottom
    edge, is the flue-gas inlet (radial, fixed mass flow, enthalpy flux and composition from gas_burner_bc.py) and
    whose lowest 10 mm on the hob is a sink taking the room air the burner burns and is diluted with;
  * three passive scalars: s (the lid's own exhaust, 1 at the seam), sf (flame gas, 1 at the flue inlet),
    sw (water vapour mass fraction above the room's, from the flame and from the lid exhaust's food water);
  * glass outer surface no longer at a fixed temperature: a Robin condition that stands for the lid interior and
    radiation to the room (externalWallHeatFluxTemperature, coefficient mode, with a per-face extra flux qrExt):
        q_gas->glass = H (T_o - T_aeff),  H = U_in + h_r(T_o),
        T_aeff = [h_r T_room + q_ind(r) + U_in T_o,ind(r) + U_mu (T_makeup - T_makeup,ind)] / H
    T_o,ind(r), q_ind(r) = 12 (T_o,ind - 25): outer glass temperature and the heat the inside delivered through it in
    the coupled induction interior case of the same fan speed (fix_cpl_Q3/Q4/Q6); U_in = 35 W/m2K the interior's
    response to a warmer glass (from fix_cpl_Q4_glassout: 11.1 W less loss, +6.3 K on 0.0438 m2, referred to the
    outer surface through the 3 mm glass); U_mu = 25 W/m2K for warmer air-wash air; h_r linearised radiation to the
    room (emissivity 0.9), updated from the current glass temperature between stages;
  * silicone rim (no longer at a fixed temperature): 'rim_lip' (lip and bead round the glass edge) Robin with
    conduction 50 W/m2K to the rim body behind it (T_back = interior rim of the induction case + 0.6 (T_wall - 180))
    plus radiation; 'rim_brim' (the 1.1 mm outer brim, both faces in the room air) radiation only (no conduction
    relief: an upper bound for a thin silicone brim); 'deflector' (option rims: stainless ring, emissivity 0.4)
    radiation only;
  * pan outer wall at the gas wall temperature of the flame case (estimate, see gas_burner_bc.py);
  * exhaust temperature estimated from the make-up air and the extra heat through the glass (updated between
    stages; the gas interior study computes it properly):
        T_exh = T_exh,ind + 0.77 (T_mu - T_mu,ind) + 0.72 dQ_glass/(m cp) + 0.12 (T_wall - 180)
    with the exhaust water = room water + the food's 0.3 g/s + the flame water drawn in with the make-up air;
  * options: wider flat rim (rim_R) as a stainless deflector, turned-down lip (lip_drop), fresh-air intake under the
    grip head's top cap (intake='top', drum foot gap closed), seam angle, draught (air drawn up at the top boundary);
  * start: from the trap state (gas_trap_*: captured exhaust pattern of the 10-degree drum with the flame gas wrapped
    round the dome) or, for induction, from the captured field of fix_base10, interpolated onto each mesh.

    python3 gas_ext.py run NAME          # one case (registry: gas_cases.json)
    python3 gas_ext.py queue NAME ...    # at most 2 solvers on the machine (counts every 'gas_ext.py run')
    python3 gas_ext.py post NAME         # recompute metrics.json
"""
import argparse
import copy
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from collections import OrderedDict

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(GAS)
FIX = os.path.join(CFD, 'fix')
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)
sys.path.insert(0, GAS)

import ext_case        # noqa: E402
import ext_fix as X    # noqa: E402
import phcase          # noqa: E402
import phfoam          # noqa: E402
import phgeom          # noqa: E402
import phmesh          # noqa: E402
import phpost          # noqa: E402
import run_case        # noqa: E402
import gas_burner_bc as BB   # noqa: E402

CASES = os.path.join(GAS, 'cases')
REG = os.path.join(GAS, 'gas_cases.json')
MM = 1e-3
SIGMA = 5.670374419e-8
T_ROOM = 25.0
OPEN = ['far_side', 'far_top']
ROBIN = ['glass_top', 'rim_lip', 'rim_brim', 'deflector']
WALL_NAMES = ['glass_top', 'rim_lip', 'rim_brim', 'deflector', 'pan_out', 'cooktop', 'hob', 'burner', 'puck', 'cap', 'head', 'visor']

# induction coupled reference by fan speed (fix_final: exterior fix_cpl_ext_*, interior fix_cpl_*)
FAN = {
    'Q3': dict(Q_out=3.0, Q_makeup=2.9, T_exh_ind=76.55234511514817, T_mu_ind=41.6930553397317, T_rim_ind=113.6101305382719, glass_src='fix_cpl_Q3'),
    'Q4': dict(Q_out=4.0, Q_makeup=3.9, T_exh_ind=68.3487900513822, T_mu_ind=36.5086073213356, T_rim_ind=110.79710388198885, glass_src='fix_cpl_Q4'),
    'Q6': dict(Q_out=6.0, Q_makeup=5.9, T_exh_ind=59.8943368155405, T_mu_ind=31.81105073427875, T_rim_ind=107.21947242314485, glass_src='fix_cpl_Q6'),
}
FOOD_WATER_GS = 0.3

GDEF = dict(
    hob='gas', flame='M', flame_over=None,
    hob_drop=35.0, flame_gap=15.0, r_box=126.0, sink_h=10.0,
    T_wall=None, fan='Q4', T_exh=None,
    U_in=35.0, U_mu=25.0, U_lip=50.0, eps_glass=0.9, eps_sil=0.9, eps_defl=0.4, under_view=0.5,
    rim_R=166.0, lip_drop=0.0, lip_t=1.2,
    intake='foot', top_slot=(50.5, 58.0),
    visor=dict(r0=70.0, r1=110.0, z0=10.0, z1=14.0),   # intake='visor': floating annular disc, inlet = its outer face
    draught=0.0,
    boxes=[dict(r0=36.0, r1=150.0, z0=-14.0, z1=80.0, h=1.2, th=40.0),
           dict(r0=100.0, r1=235.0, z0=-170.0, z1=10.0, h=2.5, th=40.0),
           dict(r0=0.0, r1=260.0, z0=-20.0, z1=260.0, h=4.5, th=60.0)],
    n_upd=3, it_stage=600,
)
TRAP_SRC = 'fix_base10'


# ------------------------------------------------------------------------------------------------------------
def registry():
    return json.load(open(REG)) if os.path.exists(REG) else {}


def case_params(name):
    spec = registry()[name]
    e = copy.deepcopy(X.DEF)
    e.update(copy.deepcopy(GDEF))
    e['rev_deg'] = 30.0
    e['box'] = None
    for k, v in spec.items():
        if k in ('label', 'note', 'init_state_from_src'):
            continue
        if k not in e:
            raise KeyError('unknown parameter %r in %s' % (k, name))
        e[k] = v
    fan = FAN[e['fan']]
    e['Q_out'], e['Q_makeup'] = fan['Q_out'], fan['Q_makeup']
    if e['hob'] == 'gas':
        fc = dict(BB.CASES[e['flame']])
        if e['flame_over']:
            fc.update(e['flame_over'])
        e['_flame'] = BB.burner_case(fc['Q_kW'], fc['eta_base'], fc['lam'], fc['f_loss'], fc['label'])
        e['_flame']['T_wall_C'] = fc['T_wall']
        if e['T_wall'] is None:
            e['T_wall'] = fc['T_wall']
    else:
        e['_flame'] = None
        if e['T_wall'] is None:
            e['T_wall'] = 180.0
    e['label'] = spec.get('label', name)
    return e


def base_p():
    return X.base_p()


_GLASS_CACHE = {}


def ind_glass(fan):
    """(r_mm, T_C) outer glass of the coupled induction interior case of this fan speed (cached on disk)."""
    if fan in _GLASS_CACHE:
        return _GLASS_CACHE[fan]
    fn = os.path.join(GAS, 'ref_glass_%s.json' % fan)
    if not os.path.exists(fn):
        import final_ext
        prof = final_ext.interior_outer_glass(FAN[fan]['glass_src'])
        json.dump(dict(src=FAN[fan]['glass_src'], profile_r_mm_T_C=prof), open(fn, 'w'), indent=1)
    prof = json.load(open(fn))['profile_r_mm_T_C']
    _GLASS_CACHE[fan] = np.array(prof, float)
    return _GLASS_CACHE[fan]


# ------------------------------------------------------------------------------------------------------------
# geometry
# ------------------------------------------------------------------------------------------------------------
def outline_gas(p, e):
    """Outer loop (CCW, fluid on the left), document frame (mm); each entry names the segment that starts there."""
    G = phgeom.FinalGlass(p)
    d = phgeom.final_derived(p)
    L = []
    zpb = d['z_floor'] - 3.0                          # pan base underside (the cooktop plane of the fix study)
    Rf, Zt = e['R_far'], e['Z_top']
    gas = e['hob'] == 'gas'
    if gas:
        zh = zpb - e['hob_drop']
        rb = e['r_box']
        L.append((rb, zh, 'hob'))
        L.append((Rf, zh, 'far_side'))
    else:
        L.append((p['R_floor'] + 3.0, zpb, 'cooktop'))
        L.append((Rf, zpb, 'far_side'))
    L.append((Rf, Zt, 'far_top'))
    L.append((0.0, Zt, 'axis'))
    hr, ht, hb, ch = e['head_r'], e['head_top'], e['head_bot'], e['head_ch']
    L.append((0.0, ht, 'head'))
    L.append((hr - ch, ht, 'head'))
    L.append((hr, ht - ch, 'head'))
    if e['intake'] == 'top':
        z0, z1 = e['top_slot']
        L.append((hr, z1, 'inlet_gap'))
        L.append((hr, z0, 'head'))
    L.append((hr, hb, 'head'))
    L.append((e['neck_r'], hb, 'cap'))
    R0, zt, Rr = e['puck_r'], e['puck_top'], e['top_R']
    L.append((e['neck_r'], zt, 'cap'))
    n = 8
    for i in range(n):
        a = 0.5 * math.pi * i / n
        L.append((R0 - Rr + Rr * math.sin(a), zt - Rr + Rr * math.cos(a), 'cap'))
    L.append((R0, zt - Rr, 'cap'))
    L.append((R0, e['rev_top'], 'puck' if e['intake'] == 'none' else 'reveal'))
    L.append((R0, e['rev_bot'], 'puck'))
    if e['intake'] in ('top', 'visor', 'none'):
        # fresh-air inlet moved (head top cap, or the visor disc): the drum skirt comes down onto the glass, no gap
        r_g0 = R0
    else:
        L.append((R0, e['foot_z'], 'puck'))
        L.append((R0 - e['skirt_t'], e['foot_z'], 'puck'))
        L.append((R0 - e['skirt_t'], e['deck_z'], 'puck'))
        L.append((e['ann_ri'], e['deck_z'], 'puck'))
        L.append((e['ann_ri'], e['hub_top'], 'inlet_gap'))
        L.append((e['ann_ro'], e['hub_top'], 'puck'))
        L.append((e['hub_r'], e['hub_top'], 'puck'))
        r_g0 = e['hub_r']
    n = 40
    for i in range(n + 1):
        r = r_g0 + (p['g_edge'] - 1.0 - r_g0) * i / n
        L.append((r, G.top(r), 'glass_top' if i < n else 'rim_lip'))
    ze = G.top(p['g_edge'])
    L.append((p['g_edge'] + 1.2, ze + 0.3, 'rim_lip'))
    L.append((p['g_edge'] + 1.5, p['seat_z'] + 2.0, 'rim_brim'))
    R = e['rim_R']
    ztop, zund = p['seat_z'] + 0.8, p['seat_z'] - 0.8
    if R <= 166.0 + 1e-6:
        L.append((166.0, ztop, 'rim_brim'))
        L.append((166.0, zund, 'rim_brim'))
    else:
        L.append((166.0, ztop, 'deflector'))
        if e['lip_drop'] > 0:
            L.append((R, ztop, 'deflector'))
            L.append((R, ztop - e['lip_drop'], 'deflector'))
            L.append((R - e['lip_t'], ztop - e['lip_drop'], 'deflector'))
            L.append((R - e['lip_t'], zund, 'deflector'))
        else:
            L.append((R, ztop, 'deflector'))
            L.append((R, zund, 'deflector'))
        L.append((166.0, zund, 'rim_brim'))
    L.append((d['r_pan_out'], p['seat_z'], 'pan_out'))
    L.append((d['r_pan_out'], d['z_pr'], 'pan_out'))
    L.append((p['R_floor'] + 3.0 + 1.5, zpb + 2.0, 'pan_out'))
    if gas:
        L.append((p['R_floor'] + 3.0, zpb, 'pan_out'))
        L.append((rb, zpb, 'flame_in'))
        L.append((rb, zpb - e['flame_gap'], 'burner'))
        L.append((rb, zh + e['sink_h'], 'air_sink'))
    loops = [X._dedupe(L)]
    if e['intake'] == 'visor':
        # floating annular disc (held by ribs in 3D): underside, inner edge and top are walls, the outer face is the
        # fresh-air inlet; the gap between the drum and the disc's inner edge is a chimney for the hot layer
        v = e['visor']
        if v.get('face', 'outer') == 'top' and v.get('fence_h'):
            # inlet on the top face between r_in and r_in2; an upturned fence at the outer edge (height fence_h)
            tf = v.get('fence_t', 1.5)
            loops.append([(v['r0'], v['z0'], 'visor'), (v['r0'], v['z1'], 'visor'), (v['r_in'], v['z1'], 'inlet_gap'),
                          (v['r_in2'], v['z1'], 'visor'), (v['r1'] - tf, v['z1'], 'visor'),
                          (v['r1'] - tf, v['z1'] + v['fence_h'], 'visor'), (v['r1'], v['z1'] + v['fence_h'], 'visor'),
                          (v['r1'], v['z0'], 'visor')])
        elif v.get('face', 'outer') == 'top' and v.get('r_in2'):
            # inlet on the top face between r_in and r_in2, solid top face outside it, no fence
            loops.append([(v['r0'], v['z0'], 'visor'), (v['r0'], v['z1'], 'visor'), (v['r_in'], v['z1'], 'inlet_gap'),
                          (v['r_in2'], v['z1'], 'visor'), (v['r1'], v['z1'], 'visor'), (v['r1'], v['z0'], 'visor')])
        elif v.get('face', 'outer') == 'top':
            # inlet on the disc's top face between r_in and r1 (facing up), outer edge closed
            loops.append([(v['r0'], v['z0'], 'visor'), (v['r0'], v['z1'], 'visor'), (v['r_in'], v['z1'], 'inlet_gap'),
                          (v['r1'], v['z1'], 'visor'), (v['r1'], v['z0'], 'visor')])
        else:
            loops.append([(v['r0'], v['z0'], 'visor'), (v['r0'], v['z1'], 'visor'), (v['r1'], v['z1'], 'inlet_gap'),
                          (v['r1'], v['z0'], 'visor')])
    return loops


def write_geo(p, e, geo, msh):
    loops = outline_gas(p, e)
    f = 1.0 / e['refine']
    pts, pid, lines = [], {}, []
    loop_ids = []

    def P(r, z):
        k = (round(r, 7), round(z, 7))
        if k not in pid:
            pts.append((r, z))
            pid[k] = len(pts)
        return pid[k]
    for L in loops:
        ids = []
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
        loop_ids.append(ids)
    hc = e['h_core'] * f
    o = ['SetFactory("Built-in");']
    for i, (r, z) in enumerate(pts):
        o.append('Point(%d) = {%.9g, %.9g, 0, %g};' % (i + 1, r, z, hc))
    for (lid, a, b, nm) in lines:
        o.append('Line(%d) = {%d, %d};' % (lid, a, b))
    for j, ids in enumerate(loop_ids):
        o.append('Curve Loop(%d) = {%s};' % (j + 1, ', '.join(str(x) for x in ids)))
    o.append('Plane Surface(1) = {%s};' % ', '.join(str(j + 1) for j in range(len(loop_ids))))
    names = []
    for l in lines:
        if l[3] not in names:
            names.append(l[3])
    for k, nm in enumerate(names):
        o.append('Physical Curve("%s", %d) = {%s};' % (nm, k + 1, ', '.join(str(l[0]) for l in lines if l[3] == nm)))
    o.append('Physical Surface("fluid", 100) = {1};')
    wall = [str(l[0]) for l in lines if l[3] in WALL_NAMES + ['reveal', 'inlet_gap', 'flame_in', 'air_sink']
            and l[3] not in ('cooktop', 'hob')]
    fine = [str(l[0]) for l in lines if l[3] in ('reveal', 'inlet_gap', 'puck', 'glass_top', 'cap', 'rim_lip', 'rim_brim', 'deflector', 'visor')]
    o.append('Field[1] = Distance; Field[1].CurvesList = {%s}; Field[1].Sampling = 40;' % ', '.join(wall))
    o.append('Field[2] = MathEval; Field[2].F = "Min(%g, %g + %g*F1)";' % (hc, e['h_wall'] * f, e['growth']))
    o.append('Field[3] = Distance; Field[3].CurvesList = {%s}; Field[3].Sampling = 60;' % ', '.join(fine))
    o.append('Field[4] = MathEval; Field[4].F = "Min(%g, %g + %g*F3)";' % (hc, e['h_fine'] * f, e['growth'] * 0.6))
    fl = [2, 4]
    for j, b in enumerate(e['boxes'] or []):
        k = 10 + j
        o.append('Field[%d] = Box; Field[%d].VIn = %g; Field[%d].VOut = %g; Field[%d].XMin = %g; Field[%d].XMax = %g; '
                 'Field[%d].YMin = %g; Field[%d].YMax = %g; Field[%d].Thickness = %g;'
                 % (k, k, b['h'] * f, k, hc, k, b['r0'], k, b['r1'], k, b['z0'], k, b['z1'], k, b['th']))
        fl.append(k)
    o.append('Field[5] = Min; Field[5].FieldsList = {%s};' % ', '.join(str(x) for x in fl))
    o.append('Background Field = 5;')
    o += ['Mesh.MeshSizeExtendFromBoundary = 0;', 'Mesh.MeshSizeFromPoints = 0;', 'Mesh.MeshSizeFromCurvature = 0;',
          'Mesh.Algorithm = 6;', 'Mesh.RecombineAll = 1;', 'Mesh.RecombinationAlgorithm = 1;', 'Mesh.Smoothing = 20;',
          'Mesh.MshFileVersion = 2.2;', 'Mesh 2;', 'Save "%s";' % msh]
    open(geo, 'w').write('\n'.join(o) + '\n')


# ------------------------------------------------------------------------------------------------------------
# boundary conditions
# ------------------------------------------------------------------------------------------------------------
def h_rad(Tc, eps):
    T = np.asarray(Tc, float) + 273.15
    Tr = T_ROOM + 273.15
    dT = T - Tr
    lin = 4 * eps * SIGMA * T ** 3
    with np.errstate(invalid='ignore', divide='ignore'):
        h = np.where(np.abs(dT) > 0.05, eps * SIGMA * (T ** 4 - Tr ** 4) / np.where(np.abs(dT) > 0.05, dT, 1.0), lin)
    return h


def robin_coeffs(p, e, topo, nm, Tface_C, st):
    """H (W/m2K) and qr (W/m2) per face of a Robin patch; st: state dict (T_mu_C)."""
    sl = topo.patch_slice(nm)
    r = topo.f_rc[sl] / MM
    T = np.asarray(Tface_C, float)
    if nm == 'glass_top':
        g = ind_glass(e['fan'])
        To_ind = np.interp(r, g[:, 0], g[:, 1])
        q_ind = 12.0 * (To_ind - T_ROOM)
        hr = h_rad(T, e['eps_glass'])
        dmu = st['T_mu_C'] - FAN[e['fan']]['T_mu_ind']
        H = e['U_in'] + hr
        Taeff = (hr * T_ROOM + q_ind + e['U_in'] * To_ind + e['U_mu'] * dmu) / H
    elif nm == 'rim_lip':
        hr = h_rad(T, e['eps_sil'])
        Tback = FAN[e['fan']]['T_rim_ind'] + 0.6 * (e['T_wall'] - 180.0)
        H = e['U_lip'] + hr
        Taeff = (e['U_lip'] * Tback + hr * T_ROOM) / H
    else:
        eps = e['eps_sil'] if nm == 'rim_brim' else e['eps_defl']
        # faces whose fluid side is below (outward normal up into the solid): underside, half view to the room
        under = topo.f_nz[sl] > 0.3
        eff = np.where(under, eps * e['under_view'], eps)
        hr = np.array([float(h_rad(t, ee)) for t, ee in zip(T, eff)])
        H = np.maximum(hr, 1e-3)
        Taeff = np.full_like(T, T_ROOM)
    qr = H * (Taeff - T_ROOM)
    return H, qr, Taeff


def robin_body(H, Tface_C):
    return ('type            externalWallHeatFluxTemperature;\nmode            coefficient;\n'
            'Ta              constant %.6g;\nh               %s;\nkappaMethod     fluidThermo;\n'
            'qr              qrExt;\nqrRelaxation    1;\nrelaxation      1;\nvalue           %s;'
            % (T_ROOM + 273.15, phfoam.fmt_list(H).rstrip(), phfoam.fmt_list(np.asarray(Tface_C) + 273.15).rstrip()))


def write_qr(case, topo, time_dir, qr_by_patch):
    pres = [n for n in topo.patch_order if n not in ('front', 'back')]
    ent = {}
    for n in pres:
        if n in qr_by_patch:
            ent[n] = 'type            calculated;\nvalue           %s;' % phfoam.fmt_list(qr_by_patch[n]).rstrip()
        else:
            ent[n] = 'type            calculated;\nvalue           uniform 0;'
    phcase._w(case, time_dir + '/qrExt', 'volScalarField',
              'dimensions      [1 0 -3 0 0 0 0];\n\ninternalField   uniform 0;\n\n' + ext_case.bf(ent, topo))


def exhaust_state(p, e, st):
    """Exhaust temperature (C) and its water excess (mass fraction) from the current make-up state (estimate)."""
    fan = FAN[e['fan']]
    if e['T_exh'] is not None:
        Tex = float(e['T_exh'])
    else:
        m_out = fan['Q_out'] * 1e-3 * phcase.rho_amb(p)
        Tex = (fan['T_exh_ind'] + 0.77 * (st['T_mu_C'] - fan['T_mu_ind']) +
               0.72 * st.get('dQ_glass_W', 0.0) / (m_out * phcase.CP_AIR) + 0.12 * (e['T_wall'] - 180.0))
    m_out = fan['Q_out'] * 1e-3 * phcase.rho_amb(p)
    m_mu = fan['Q_makeup'] * 1e-3 * phcase.rho_amb(p)
    sw_exh = (FOOD_WATER_GS * 1e-3 + m_mu * st.get('sw_mu', 0.0)) / m_out
    return Tex, sw_exh


def reveal_U(p, e, Tex, full_strength=True):
    T_ex = Tex + 273.15
    rho_ex = p['p_amb'] / (phcase.R_AIR * T_ex)
    A_rev = 2 * math.pi * e['puck_r'] * MM * (e['rev_top'] - e['rev_bot']) * MM
    a = math.radians(e['rev_deg'])
    md = e['Q_out'] * 1e-3 * phcase.rho_amb(p)
    V = md / (rho_ex * A_rev * math.cos(a))
    vx, vz = V * math.cos(a), V * math.sin(a)
    if full_strength:
        return 'type uniformFixedValue;\nuniformValue constant (%.9g 0 %.9g);\nvalue uniform (%.9g 0 %.9g);' % (vx, vz, vx, vz), V
    return ('type uniformFixedValue;\nuniformValue table ((0 (0 0 0)) (200 (%.9g 0 %.9g)) (1e9 (%.9g 0 %.9g)));\nvalue uniform (0 0 0);'
            % (vx, vz, vx, vz)), V


def flame_U(p, e, topo, full_strength=True):
    fl = e['_flame']
    Tm = fl['T_edge_model_C'] + 273.15
    rho = p['p_amb'] / (phcase.R_AIR * Tm)
    A = 2 * math.pi * e['r_box'] * MM * e['flame_gap'] * MM
    V = fl['m_flue_gs'] * 1e-3 / (rho * A)
    if full_strength:
        return 'type uniformFixedValue;\nuniformValue constant (%.9g 0 0);\nvalue uniform (%.9g 0 0);' % (V, V), V
    return ('type uniformFixedValue;\nuniformValue table ((0 (0 0 0)) (200 (%.9g 0 0)) (1e9 (%.9g 0 0)));\nvalue uniform (0 0 0);'
            % (V, V)), V


def write_case(p, e, case, topo, st, warm):
    Ta = T_ROOM + 273.15
    ra = phcase.rho_amb(p)
    full = topo.full
    pres = [n for n in topo.patch_order if n not in ('front', 'back')]
    w = lambda rel, cls, body: phcase._w(case, rel, cls, body)       # noqa: E731
    bf = ext_case.bf
    Tex, sw_exh = exhaust_state(p, e, st)
    st['T_exh_C'], st['sw_exh'] = Tex, sw_exh
    fl = e['_flame']
    U, P, T, K, O, NU, AT, S, SF, SW = ({} for _ in range(10))
    info = {}
    for n in pres:
        wall = n in WALL_NAMES
        if wall:
            U[n] = 'type noSlip;'
        elif n == 'reveal':
            U[n], info['V_reveal'] = reveal_U(p, e, Tex, full_strength=warm)
        elif n == 'flame_in':
            U[n], info['V_flame'] = flame_U(p, e, topo, full_strength=warm)
        elif n in ('inlet_gap', 'air_sink'):
            md = (e['Q_makeup'] * 1e-3 * ra) if n == 'inlet_gap' else fl['m_air_burner_gs'] * 1e-3
            mf = md / full
            r0 = mf if warm else 0.0
            U[n] = ('type flowRateOutletVelocity;\nmassFlowRate table ((0 %.9g) (200 %.9g) (1e9 %.9g));\nrhoOutlet %.6g;\nvalue uniform (0 0 0);'
                    % (r0, mf, mf, ra))
        elif n == 'far_top' and e['draught'] > 0:
            # draught: air drawn up out of the top boundary (range hood), ramped in over 300 iterations
            md = ra * e['draught'] * math.pi * (e['R_far'] * MM) ** 2 / full
            U[n] = ('type flowRateOutletVelocity;\nmassFlowRate table ((0 0) (300 %.9g) (1e9 %.9g));\nrhoOutlet %.6g;\nvalue uniform (0 0 0);'
                    % (md, md, ra))
        else:
            U[n] = 'type pressureInletOutletVelocity;\nvalue uniform (0 0 0);'
        # pressure
        if n in OPEN and not (n == 'far_top' and e['draught'] > 0):
            sl = topo.patch_slice(n)
            p0 = p['p_amb'] - ra * phcase.G * topo.f_zc[sl]
            P[n] = 'type prghTotalPressure;\np0 %s;\nvalue uniform %.9g;' % (phfoam.fmt_list(p0).rstrip(), p['p_amb'])
        else:
            P[n] = 'type fixedFluxPressure;\nvalue uniform %.9g;' % p['p_amb']
        # temperature
        if n in ROBIN:
            T[n] = None                      # filled below
        elif n == 'pan_out':
            T[n] = 'type fixedValue;\nvalue uniform %.6g;' % (e['T_wall'] + 273.15)
        elif n == 'reveal':
            T[n] = 'type fixedValue;\nvalue uniform %.6g;' % (Tex + 273.15)
        elif n == 'flame_in':
            T[n] = 'type fixedValue;\nvalue uniform %.6g;' % (fl['T_edge_model_C'] + 273.15)
        elif wall or n in ('inlet_gap', 'air_sink'):
            T[n] = 'type zeroGradient;'
        else:
            T[n] = 'type inletOutlet;\ninletValue uniform %.6g;\nvalue uniform %.6g;' % (Ta, Ta)
        # turbulence and scalars
        k0, om0 = 1e-4, 10.0
        if wall:
            K[n] = 'type kLowReWallFunction;\nvalue uniform 1e-10;'
            O[n] = 'type omegaWallFunction;\nvalue uniform %g;' % om0
            NU[n] = 'type nutLowReWallFunction;\nvalue uniform 0;'
            AT[n] = 'type compressible::alphatWallFunction;\nPrt 0.85;\nvalue uniform 0;'
            S[n] = SF[n] = SW[n] = 'type zeroGradient;'
        elif n in ('reveal', 'flame_in'):
            inten, ml = (0.05, 0.0005) if n == 'reveal' else (0.10, 0.003)
            K[n] = 'type turbulentIntensityKineticEnergyInlet;\nintensity %g;\nvalue uniform %g;' % (inten, k0)
            O[n] = 'type turbulentMixingLengthFrequencyInlet;\nmixingLength %g;\nk k;\nvalue uniform %g;' % (ml, om0)
            NU[n] = 'type calculated;\nvalue uniform 0;'
            AT[n] = 'type calculated;\nvalue uniform 0;'
            if n == 'reveal':
                S[n] = 'type fixedValue;\nvalue uniform 1;'
                SF[n] = 'type fixedValue;\nvalue uniform 0;'
                SW[n] = 'type fixedValue;\nvalue uniform %.9g;' % sw_exh
            else:
                S[n] = 'type fixedValue;\nvalue uniform 0;'
                SF[n] = 'type fixedValue;\nvalue uniform 1;'
                SW[n] = 'type fixedValue;\nvalue uniform %.9g;' % fl['dY_H2O_over_room']
        elif n in ('inlet_gap', 'air_sink'):
            K[n] = O[n] = 'type zeroGradient;'
            NU[n] = AT[n] = 'type calculated;\nvalue uniform 0;'
            S[n] = SF[n] = SW[n] = 'type zeroGradient;'
        else:
            K[n] = 'type inletOutlet;\ninletValue uniform %g;\nvalue uniform %g;' % (k0, k0)
            O[n] = 'type inletOutlet;\ninletValue uniform %g;\nvalue uniform %g;' % (om0, om0)
            NU[n] = AT[n] = 'type calculated;\nvalue uniform 0;'
            S[n] = SF[n] = SW[n] = 'type inletOutlet;\ninletValue uniform 0;\nvalue uniform 0;'
    # Robin walls: initial face temperature guess
    qr = {}
    for n in pres:
        if n in ROBIN:
            sl = topo.patch_slice(n)
            if n == 'glass_top':
                g = ind_glass(e['fan'])
                T0 = np.interp(topo.f_rc[sl] / MM, g[:, 0], g[:, 1])
            elif n == 'rim_lip':
                T0 = np.full(sl.stop - sl.start, FAN[e['fan']]['T_rim_ind'])
            else:
                T0 = np.full(sl.stop - sl.start, 100.0)
            H, q, _ = robin_coeffs(p, e, topo, n, T0, st)
            T[n] = robin_body(H, T0)
            qr[n] = q
    w('0/U', 'volVectorField', 'dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (0 0 0);\n' + bf(U, topo))
    w('0/p_rgh', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField uniform %.9g;\n' % p['p_amb'] + bf(P, topo))
    pin = p['p_amb'] - ra * phcase.G * topo.c_z
    pb = {n: 'type calculated;\nvalue %s;' % phfoam.fmt_list(p['p_amb'] - ra * phcase.G * topo.f_zc[topo.patch_slice(n)]).rstrip()
          for n in pres}
    w('0/p', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField %s;\n' % phfoam.fmt_list(pin).rstrip() + bf(pb, topo))
    w('0/T', 'volScalarField', 'dimensions [0 0 0 1 0 0 0];\ninternalField uniform %.6g;\n' % Ta + bf(T, topo))
    w('0/k', 'volScalarField', 'dimensions [0 2 -2 0 0 0 0];\ninternalField uniform 1e-4;\n' + bf(K, topo))
    w('0/omega', 'volScalarField', 'dimensions [0 0 -1 0 0 0 0];\ninternalField uniform 10;\n' + bf(O, topo))
    w('0/nut', 'volScalarField', 'dimensions [0 2 -1 0 0 0 0];\ninternalField uniform 0;\n' + bf(NU, topo))
    w('0/alphat', 'volScalarField', 'dimensions [1 -1 -1 0 0 0 0];\ninternalField uniform 0;\n' + bf(AT, topo))
    for fld, D in (('s', S), ('sf', SF), ('sw', SW)):
        w('0/' + fld, 'volScalarField', 'dimensions [0 0 0 0 0 0 0];\ninternalField uniform 0;\n' + bf(D, topo))
    write_qr(case, topo, '0', qr)
    q = dict(p)
    q['radiation'] = False
    q['geom'] = 'exterior'
    phcase.write_constant(q, case)
    return info


def scalar_solver(case):
    """Linear-solver controls for the three passive scalars (s, sf, sw share the 's' entry through schemesField).
    Only the inner linear solve is looser than the reviewed '(U|h|k|omega|s)' entry (relTol 0.1, at most 25 sweeps
    instead of relTol 0.05): the steady SIMPLE loop re-solves every iteration, so the converged field is unchanged;
    the tracer balances in metrics.json check it."""
    fn = os.path.join(case, 'system', 'fvSolution')
    txt = open(fn).read()
    if '    s\n    {' in txt:
        return
    add = ('    s\n    {\n        solver          PBiCGStab;\n        preconditioner  DILU;\n        tolerance       1e-10;\n'
           '        relTol          0.1;\n        maxIter         25;\n    }\n'
           '    sFinal\n    {\n        $s;\n    }\n')
    i = txt.index('solvers')
    j = txt.index('{', i)
    txt = txt[:j + 1] + '\n' + add + txt[j + 1:]
    open(fn, 'w').write(txt)


def write_ctrl(case, end, avg_start=None, every=1, has_inlet=True):
    def st(name, field):
        return """    %s
    {
        type            scalarTransport;
        libs            (solverFunctionObjects);
        field           %s;
        rho             rho;
        phi             phi;
        alphaD          1;
        alphaDt         1.17647;
        nCorr           0;
        resetOnStartUp  false;
        schemesField    s;
        log             false;
        executeControl  timeStep;
        executeInterval %d;
        writeControl    writeTime;
    }
""" % (name, field, every)
    fo = """    readQr
    {
        type            readFields;
        libs            (fieldFunctionObjects);
        fields          (qrExt);
        readOnStart     true;
        executeControl  none;
        writeControl    none;
    }
""" + st('fume', 's') + st('flamegas', 'sf') + st('water', 'sw') + ("""    mon_gap
    {
        type            surfaceFieldValue;
        libs            (fieldFunctionObjects);
        regionType      patch;
        name            inlet_gap;
        operation       weightedAverage;
        weightField     phi;
        fields          (T s sf sw);
        writeFields     false;
        log             false;
        executeControl  timeStep;
        executeInterval 5;
        writeControl    timeStep;
        writeInterval   5;
    }
""" if has_inlet else '') + """    mon_glass
    {
        type            surfaceFieldValue;
        libs            (fieldFunctionObjects);
        regionType      patch;
        name            glass_top;
        operation       areaAverage;
        fields          (T sf);
        writeFields     false;
        log             false;
        executeControl  timeStep;
        executeInterval 5;
        writeControl    timeStep;
        writeInterval   5;
    }
"""
    if avg_start is not None:
        fo += """    fieldAverage1
    {
        type            fieldAverage;
        libs            (fieldFunctionObjects);
        timeStart       %d;
        executeControl  timeStep;
        executeInterval 1;
        writeControl    writeTime;
        restartOnRestart false;
        restartOnOutput false;
        fields
        (
            U { mean on; prime2Mean off; base time; }
            T { mean on; prime2Mean off; base time; }
            p { mean on; prime2Mean off; base time; }
            s { mean on; prime2Mean off; base time; }
            sf { mean on; prime2Mean off; base time; }
            sw { mean on; prime2Mean off; base time; }
            phi { mean on; prime2Mean off; base time; }
        );
    }
""" % avg_start
    ctrl = """application     buoyantSimpleFoam;
startFrom       latestTime;
startTime       0;
stopAt          endTime;
endTime         %d;
deltaT          1;
writeControl    timeStep;
writeInterval   100;
purgeWrite      1;
writeFormat     ascii;
writePrecision  10;
writeCompression off;
timeFormat      general;
timePrecision   8;
runTimeModifiable false;

functions
{
%s}
""" % (end, fo)
    phcase._w(case, 'system/controlDict', 'dictionary', ctrl)


def src_dir(name):
    for d in (CASES, X.CASES):
        if os.path.isdir(os.path.join(d, name)):
            return os.path.join(d, name)
    raise SystemExit('source case %s not found' % name)


def warm_fields(case, topo, src_name):
    """Interpolate the converged fields of another case (gas or fix study) onto this mesh (as ext_fix.warm_fields;
    fields missing in the source, e.g. sf and sw of a fix case, start at zero)."""
    from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
    from scipy.spatial import cKDTree
    src = src_dir(src_name)
    ts = phfoam.latest_time(src)
    stp = phmesh.Topo(os.path.join(src, 'mesh2d.npz'))
    P0 = np.c_[stp.c_r, stp.c_z]
    P1 = np.c_[topo.c_r, topo.c_z]
    same = stp.ncell == topo.ncell and np.allclose(P0, P1)
    dist, _ = cKDTree(P0).query(P1)
    solid_before = dist > 1.0e-3
    for fld in ('U', 'p_rgh', 'p', 'T', 'k', 'omega', 'nut', 'alphat', 's', 'sf', 'sw'):
        fp = os.path.join(src, ts, fld)
        if not os.path.exists(fp):
            continue
        F = phfoam.Field(fp)
        v = F.internal_array(stp.ncell)
        if np.ndim(v) == 0:
            v = np.full(stp.ncell, float(v)) if fld != 'U' else np.tile(np.asarray(v, float), (stp.ncell, 1))
        v = np.asarray(v, float)
        if same:
            w_ = v
        else:
            cols = v.reshape(stp.ncell, -1)
            out = np.empty((topo.ncell, cols.shape[1]))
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
            # cells that were solid (or outside) in the source start at rest
            w_[solid_before] = 0.0
        if fld == 'p':
            # keep the hydrostatic part exact where the source had no fluid
            ra = 101325.0 / (phcase.R_AIR * 298.15)
            w_ = np.where(solid_before, 101325.0 - ra * phcase.G * topo.c_z, w_)
        if fld in ('k', 'omega', 'nut', 'alphat'):
            w_ = np.maximum(w_, 0.0 if fld in ('nut', 'alphat') else 1e-12)
        if fld in ('s', 'sf', 'sw'):
            w_ = np.clip(w_, 0.0, None)
        path = os.path.join(case, '0', fld)
        txt = open(path).read()
        new = 'internalField   %s;' % phfoam.fmt_list(w_, vec=(fld == 'U')).rstrip()
        txt = re.sub(r'internalField\s+(uniform\s+[^;]+|nonuniform[^;]+);', lambda m_: new, txt, count=1)
        open(path, 'w').write(txt)
    return dict(src=src_name, time=ts, same_mesh=bool(same), n_new_cells=int(solid_before.sum()))


# ------------------------------------------------------------------------------------------------------------
# state read between stages, and the boundary updates
# ------------------------------------------------------------------------------------------------------------
def read_state(case, p, e, topo, mean=False):
    c = phpost.Case(case, p, mean=mean)
    phi = c.lat('phi')
    Tb = c.lat('T') - 273.15
    if topo.has('inlet_gap'):
        gs = topo.patch_slice('inlet_gap')
        w = phi[gs]
        st = dict(T_mu_C=float(np.sum(w * Tb[gs]) / np.sum(w)))
        for f in ('s', 'sf', 'sw'):
            try:
                st[f + '_mu'] = float(np.sum(w * c.lat(f)[gs]) / np.sum(w))
            except Exception:      # noqa: BLE001
                st[f + '_mu'] = 0.0
    else:
        st = dict(T_mu_C=FAN[e['fan']]['T_mu_ind'], s_mu=0.0, sf_mu=0.0, sw_mu=0.0)
    faces = {}
    for n in ROBIN:
        if topo.has(n):
            faces[n] = Tb[topo.patch_slice(n)]
    st['faces_T'] = faces
    # extra heat into the interior through the glass relative to the induction state (U_in part only)
    if 'glass_top' in faces:
        sl = topo.patch_slice('glass_top')
        g = ind_glass(e['fan'])
        To_ind = np.interp(topo.f_rc[sl] / MM, g[:, 0], g[:, 1])
        st['dQ_glass_W'] = float(np.sum(e['U_in'] * (faces['glass_top'] - To_ind) * topo.f_area[sl]))
    return st


def apply_updates(case, p, e, topo, tdir, st):
    """Rewrite the Robin coefficients (radiation linearisation, make-up air), the exhaust temperature and water."""
    Tex, sw_exh = exhaust_state(p, e, st)
    st['T_exh_C'], st['sw_exh'] = Tex, sw_exh
    new_T, qr = {}, {}
    for n, Tf in st['faces_T'].items():
        H, q, _ = robin_coeffs(p, e, topo, n, Tf, st)
        new_T[n] = robin_body(H, Tf)
        qr[n] = q
    new_T['reveal'] = 'type fixedValue;\nvalue uniform %.6g;' % (Tex + 273.15)
    phfoam.rewrite_boundary(os.path.join(case, tdir, 'T'), new_T)
    body, V = reveal_U(p, e, Tex, full_strength=True)
    phfoam.rewrite_boundary(os.path.join(case, tdir, 'U'), {'reveal': body})
    phfoam.rewrite_boundary(os.path.join(case, tdir, 'sw'), {'reveal': 'type fixedValue;\nvalue uniform %.9g;' % sw_exh})
    write_qr(case, topo, tdir, qr)
    return dict(T_exh_C=Tex, sw_exh=sw_exh, V_reveal=V, T_mu_C=st['T_mu_C'], sf_mu=st.get('sf_mu'), s_mu=st.get('s_mu'),
                dQ_glass_W=st.get('dQ_glass_W'),
                glass_T_mean_C=float(np.mean(st['faces_T'].get('glass_top', [np.nan]))))


def full_strength_bcs(case, p, e, topo, tdir):
    """After a ramped start: replace the ramp tables by constants (so a restart at any time is at full strength)."""
    ra = phcase.rho_amb(p)
    upd = {}
    for n in topo.patch_order:
        if n == 'flame_in':
            upd[n] = flame_U(p, e, topo, True)[0]
    if upd:
        phfoam.rewrite_boundary(os.path.join(case, tdir, 'U'), upd)


# ------------------------------------------------------------------------------------------------------------
def foam(cmd, case, log, append=True):
    exe = os.path.join(run_case.FIX, 'bin', cmd[0])
    if not os.path.exists(exe):
        exe = cmd[0]
    with open(os.path.join(case, log), 'a' if append else 'w') as fh:
        r = subprocess.run(['nice', '-n', '10', exe] + cmd[1:], cwd=case, env=run_case.foam_env(), stdout=fh,
                           stderr=subprocess.STDOUT)
    return r.returncode


def run(name):
    spec = registry()[name]
    e = case_params(name)
    p = base_p()
    case = os.path.join(CASES, name)
    if os.path.isdir(case):
        shutil.rmtree(case)
    os.makedirs(os.path.join(case, 'system'), exist_ok=True)
    t0 = time.time()
    geo, msh = os.path.join(case, 'mesh2d.geo'), os.path.join(case, 'mesh2d.msh')
    write_geo(p, e, geo, msh)
    phmesh.run_gmsh(geo, os.path.join(case, 'log.gmsh'))
    xy, cells, bedges = phmesh.read_msh2(msh)
    present = set(nm for L_ in outline_gas(p, e) for (_, _, nm) in L_)
    order = [n for n in WALL_NAMES if n in present]
    pt = OrderedDict([(n, 'wall') for n in order] +
                     [(n, 'patch') for n in ('reveal', 'inlet_gap', 'flame_in', 'air_sink') if n in present] +
                     [(n, 'patch') for n in OPEN])
    topo = phmesh.build_wedge(xy, cells, bedges, p['wedge_deg'], case, pt)
    phmesh.save_topo(topo, os.path.join(case, 'mesh2d.npz'))
    os.remove(msh)
    topo = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    init = spec.get('init_from')
    warm = bool(init)
    st = dict(T_mu_C=FAN[e['fan']]['T_mu_ind'], sw_mu=0.0)
    if init and spec.get('init_state_from_src', True):
        try:
            sm = json.load(open(os.path.join(src_dir(init), 'metrics.json')))
            st['T_mu_C'] = sm.get('T_makeup_C', st['T_mu_C'])
            st['sw_mu'] = sm.get('sw_makeup_massavg', 0.0)
        except Exception:      # noqa: BLE001
            pass
    info = write_case(p, e, case, topo, st, warm=(True if warm else False))
    if warm:
        info['warm_start'] = warm_fields(case, topo, init)
    ext_case._schemes(dict(p), case)
    write_ctrl(case, 50)
    foam(['checkMesh'], case, 'log.checkMesh', append=False)
    ok = 'Mesh OK' in open(os.path.join(case, 'log.checkMesh')).read()
    fl = e['_flame']
    print('[%s] %s: %d cells, checkMesh %s; seam %.2f m/s at %.1f C%s' %
          (name, e['label'], topo.ncell, 'OK' if ok else 'FAILED', info.get('V_reveal', 0.0), st['T_exh_C'],
           ('; flue %.3f g/s at %.0f C (model), %.2f m/s' % (fl['m_flue_gs'], fl['T_edge_model_C'], info['V_flame'])) if fl else ''), flush=True)
    es = {k: v for k, v in e.items()}
    json.dump(dict(name=name, label=e['label'], e=es, spec=spec, info=info, st0={k: v for k, v in st.items() if k != 'faces_T'}),
              open(os.path.join(case, 'ext_setup.json'), 'w'), indent=1, default=float)
    if not ok:
        raise SystemExit('[%s] checkMesh failed' % name)
    rx1 = dict(U=0.3, h=0.5, p_rgh=0.3, turb=0.5, rho=0.05)
    if spec.get('soft_start'):
        rx1 = dict(U=0.15, h=0.2, p_rgh=0.15, turb=0.3, rho=0.02)
    n_st = e['it_stage']
    stages = []
    if not warm or spec.get('soft_start'):
        stages.append((300, False, rx1, False))
    for i in range(e['n_upd']):
        stages.append((n_st, True, None, True))
    stages.append((e['it_avg'], True, 'avg', False))
    it = 0
    log_upd = []
    last_qr = os.path.join(case, '0', 'qrExt')
    for k, (n_it, so, rx, upd_after) in enumerate(stages):
        q = dict(p)
        q['second_order'] = so
        if isinstance(rx, dict):
            q['relax'] = rx
        ext_case._schemes(q, case)
        scalar_solver(case)
        write_ctrl(case, it + n_it, avg_start=it if rx == 'avg' else None, every=1 if rx == 'avg' else 2,
                   has_inlet=topo.has('inlet_gap'))
        tdir = phfoam.latest_time(case)
        if tdir != '0' and not os.path.exists(os.path.join(case, tdir, 'qrExt')):
            shutil.copy(os.path.join(case, '0', 'qrExt'), os.path.join(case, tdir, 'qrExt'))
        ts = time.time()
        rc = foam(['buoyantSimpleFoam'], case, 'log.solver')
        run_case.clean_times(case)
        it += n_it
        if rc != 0:
            raise SystemExit('[%s] solver failed (rc %d) in stage %d' % (name, rc, k))
        tdir = phfoam.latest_time(case)
        if k == 0 and not warm:
            full_strength_bcs(case, p, e, topo, tdir)
        if upd_after:
            st = read_state(case, p, e, topo)
            u = apply_updates(case, p, e, topo, tdir, st)
            u['it'] = it
            log_upd.append(u)
        else:
            # the solver does not write qrExt: carry the one applied in this stage (last update, or the initial one)
            if not os.path.exists(os.path.join(case, tdir, 'qrExt')):
                shutil.copy(last_qr, os.path.join(case, tdir, 'qrExt'))
        last_qr = os.path.join(case, '_qrExt_applied')
        shutil.copy(os.path.join(case, tdir, 'qrExt'), last_qr)
        print('[%s] stage to it=%d done (%.0f s)%s' % (name, it, time.time() - ts,
              ('; make-up %.1f C, flame gas %.1f %%, exhaust %.1f %%, exhaust %.1f C, glass %.1f C' %
               (log_upd[-1]['T_mu_C'], 100 * (log_upd[-1]['sf_mu'] or 0), 100 * (log_upd[-1]['s_mu'] or 0), log_upd[-1]['T_exh_C'],
                log_upd[-1]['glass_T_mean_C'])) if upd_after else ''), flush=True)
    json.dump(log_upd, open(os.path.join(case, 'updates.json'), 'w'), indent=1)
    m = metrics(name)
    m['wall_time_s'] = time.time() - t0
    json.dump(m, open(os.path.join(case, 'metrics.json'), 'w'), indent=1, sort_keys=True, default=float)
    if m.get('plain'):
        print('[%s] DONE plain lid: air 20-30 mm above the knob %.1f C, glass max %.0f C' % (name, m['knob_probe_20_30mm_T_C'],
              m['robin']['glass_top']['T_max_C']), flush=True)
        return m
    print('[%s] DONE make-up %.1f C (max %.1f), flame gas %.1f %%, exhaust back %.2f %%, dew %.1f C, glass max %.0f C, brim max %.0f C'
          % (name, m['T_makeup_C'], m['T_makeup_max_C'], m['sf_makeup_pct'], m['recirc_pct_of_exhaust'], m['dew_point_makeup_C'],
             m['glass']['T_outer_max_C'], m['rim']['rim_brim']['T_max_C']), flush=True)
    return m


# ------------------------------------------------------------------------------------------------------------
# metrics
# ------------------------------------------------------------------------------------------------------------
def _interp(t, values):
    from scipy.interpolate import LinearNDInterpolator
    return LinearNDInterpolator(np.c_[t.c_r * 1e3, t.c_z * 1e3], values)


def water_dew(Y_excess, sf=0.0, flame=None):
    """Dew point (C) from the water mass fraction excess over the room."""
    Yw = BB.room_water()[1] + Y_excess
    return BB.dew_point_from_Y(Yw)


def plain_metrics(name, e, p):
    """Plain lid (no fan, no exhaust, no inlet): air above and beside the knob (the drum and head stand in for a
    plain lid's knob), glass and rim, balances."""
    case = os.path.join(CASES, name)
    mean = os.path.exists(os.path.join(case, phfoam.latest_time(case), 'TMean'))
    c = phpost.Case(case, p, mean=mean)
    t = c.t
    full = t.full
    phi = c.lat('phi')
    Tb = c.lat('T')
    T = c.cell('T')
    sfc = c.cell('sf')
    m = dict(label=e['label'], fields='iteration-averaged' if mean else 'last iteration', ncells=int(t.ncell), plain=True)
    fT, fS = _interp(t, T - 273.15), _interp(t, sfc)
    Uc = c.cell('U')
    fV = _interp(t, np.hypot(Uc[:, 0], Uc[:, 2]))
    ht = e['head_top']
    probes = {}
    for dz in (10.0, 20.0, 25.0, 30.0, 50.0, 100.0):
        for rr in (2.0, 20.0, 35.0):
            probes['r%d_dz%d' % (rr, dz)] = dict(r=rr, z=ht + dz, T_C=float(fT(rr, ht + dz)), sf=float(fS(rr, ht + dz)),
                                                  speed=float(fV(rr, ht + dz)))
    m['probes_above_knob'] = probes
    m['knob_probe_20_30mm_T_C'] = float(np.mean([probes[k]['T_C'] for k in probes if k.startswith('r2_dz2') or k.startswith('r2_dz3')]))
    hs = t.patch_slice('head')
    m['knob_surface_T_mean_C'] = float(np.sum((Tb[hs] - 273.15) * t.f_area[hs]) / np.sum(t.f_area[hs]))
    st = dict(T_mu_C=FAN[e['fan']]['T_mu_ind'])
    rob = {}
    for nm in ROBIN:
        if not t.has(nm):
            continue
        sl = t.patch_slice(nm)
        Tf = Tb[sl] - 273.15
        H, qr, Taeff = robin_coeffs(p, e, t, nm, Tf, st)
        A = t.f_area[sl]
        rob[nm] = dict(T_mean_C=float(np.sum(Tf * A) / np.sum(A)), T_max_C=float(Tf.max()), Q_into_wall_W=float(np.sum(H * (Tf - Taeff) * A)))
    m['robin'] = rob
    tot, trf = 0.0, 0.0
    for nm in t.patch_order:
        if nm in ('front', 'back') or t.patches[nm][0] != 'patch':
            continue
        sl = t.patch_slice(nm)
        tot += float(np.sum(phi[sl])) * full
        trf += float(np.sum(phi[sl] * c.lat('sf')[sl])) * full
    m['mass_imbalance_gs'] = tot * 1e3
    fs = t.patch_slice('flame_in')
    m['flamegas_imbalance_pct'] = 100 * trf / (-float(np.sum(phi[fs])) * full)
    return m


def metrics(name):
    case = os.path.join(CASES, name)
    stp = json.load(open(os.path.join(case, 'ext_setup.json')))
    e = case_params(name)
    if e['intake'] == 'none':
        return plain_metrics(name, e, base_p())
    p = base_p()
    mean = os.path.exists(os.path.join(case, phfoam.latest_time(case), 'TMean'))
    c = phpost.Case(case, p, mean=mean)
    t = c.t
    full = t.full
    phi = c.lat('phi')
    Tb = c.lat('T')
    sb, sfb, swb = c.lat('s'), c.lat('sf'), c.lat('sw')
    m = dict(label=e['label'], fields='iteration-averaged' if mean else 'last iteration', ncells=int(t.ncell))
    upd = json.load(open(os.path.join(case, 'updates.json'))) if os.path.exists(os.path.join(case, 'updates.json')) else []
    m['updates'] = upd
    last = upd[-1] if upd else stp['st0']
    m['T_exh_C'] = last.get('T_exh_C', stp['st0'].get('T_exh_C'))
    m['sw_exh'] = last.get('sw_exh')
    m['flame'] = e['_flame']
    m['T_wall_C'] = e['T_wall']
    m['fan'] = e['fan']
    # --- make-up inlet
    gs = t.patch_slice('inlet_gap')
    rv = t.patch_slice('reveal')
    md_gap = float(np.sum(phi[gs])) * full
    md_rev = -float(np.sum(phi[rv])) * full
    wg = phi[gs]
    m['mdot_gap_gs'] = md_gap * 1e3
    m['mdot_reveal_gs'] = md_rev * 1e3
    m['s_makeup_massavg'] = float(np.sum(wg * sb[gs]) / np.sum(wg))
    # Flame gas that has passed through the lid.  The solver carries sf = 0 at the seam; the lid's exhaust really
    # contains the flame gas it drew in (and the flame gas in the 0.1 L/s seeping in at the seated rim).  The
    # scalars are passive and linear, so the total is exact by superposition: sf_tot = sf + c s, with c the flame-gas
    # share of the exhaust, c = (m_in sf_in,tot + m_seep sf_seep) / m_out and sf_in,tot = sf_in + c s_in, i.e.
    # c = (m_in sf_in + m_seep sf_seep) / (m_out - m_in s_in)  (exact also when exhaust is drawn back).
    sf_in_raw = float(np.sum(wg * sfb[gs]) / np.sum(wg))
    s_in = float(np.sum(wg * sb[gs]) / np.sum(wg))
    m_seep = max(md_rev - md_gap, 0.0)
    try:
        from scipy.interpolate import LinearNDInterpolator as _LI
        sf_seep = float(_LI(np.c_[t.c_r * 1e3, t.c_z * 1e3], c.cell('sf'))(153.0, -75.0))
        if not np.isfinite(sf_seep):
            sf_seep = 0.0
    except Exception:      # noqa: BLE001
        sf_seep = 0.0
    c_ex = (md_gap * sf_in_raw + m_seep * sf_seep) / max(md_rev - md_gap * s_in, 1e-12)
    m['sf_in_exhaust'] = c_ex
    m['sf_seep_assumed'] = sf_seep
    m['sf_makeup_raw'] = sf_in_raw
    sfb = sfb + c_ex * sb
    m['sf_makeup_massavg'] = float(np.sum(wg * sfb[gs]) / np.sum(wg))
    m['sw_makeup_massavg'] = float(np.sum(wg * swb[gs]) / np.sum(wg))
    m['sf_makeup_pct'] = 100 * m['sf_makeup_massavg']
    m['sf_makeup_max'] = float(sfb[gs].max())
    m['recirc_pct_of_exhaust'] = 100.0 * m['s_makeup_massavg'] * md_gap / md_rev
    m['makeup_exhaust_fraction_pct'] = 100.0 * m['s_makeup_massavg']
    m['T_makeup_C'] = float(np.sum(wg * Tb[gs]) / np.sum(wg)) - 273.15
    m['T_makeup_max_C'] = float(Tb[gs].max()) - 273.15
    m['dT_makeup_K'] = m['T_makeup_C'] - T_ROOM
    m['dew_point_makeup_C'] = water_dew(m['sw_makeup_massavg'])
    m['dew_point_room_C'] = water_dew(0.0)
    if e['_flame']:
        fl = e['_flame']
        m['CO2_makeup_molefrac_pct'] = 100 * m['sf_makeup_massavg'] * fl['X_CO2']
        m['CO2_makeup_ppm_above_room'] = 1e6 * m['sf_makeup_massavg'] * fl['X_CO2']
        m['sw_from_flame_makeup'] = m['sf_makeup_massavg'] * fl['dY_H2O_over_room']
        # share of the make-up temperature rise that the flame gas alone would explain (perfect mixing, no wall heat)
        m['dT_makeup_from_flamegas_K'] = m['sf_makeup_massavg'] * (fl['T_edge_model_C'] - T_ROOM)
    # --- balances
    tot = 0.0
    trc = {'s': 0.0, 'sf': 0.0, 'sw': 0.0}
    for nm in t.patch_order:
        if nm in ('front', 'back') or t.patches[nm][0] != 'patch':
            continue
        sl = t.patch_slice(nm)
        tot += float(np.sum(phi[sl])) * full
        for f, arr in (('s', sb), ('sf', sfb), ('sw', swb)):
            trc[f] += float(np.sum(phi[sl] * arr[sl])) * full
    m['mass_imbalance_gs'] = tot * 1e3
    m['tracer_imbalance_pct'] = 100 * trc['s'] / max(md_rev, 1e-12)
    if e['_flame']:
        fs = t.patch_slice('flame_in')
        md_fl = -float(np.sum(phi[fs])) * full
        m['mdot_flame_gs'] = md_fl * 1e3
        m['flamegas_imbalance_pct'] = 100 * trc['sf'] / md_fl      # raw sf (0 at the seam): flame inlet vs all outlets
        sk = t.patch_slice('air_sink')
        m['mdot_air_sink_gs'] = float(np.sum(phi[sk])) * full * 1e3
        m['air_sink_T_C'] = float(np.sum(phi[sk] * Tb[sk]) / np.sum(phi[sk])) - 273.15
        m['air_sink_sf'] = float(np.sum(phi[sk] * sfb[sk]) / np.sum(phi[sk]))
    src_w = (FOOD_WATER_GS * 1e-3 + md_gap * m['sw_makeup_massavg']) if True else 0.0
    m['water_imbalance_gs'] = trc['sw'] * 1e3
    # --- heat budget by patch: walls by laminar conduction at the wall (first cells in the viscous sublayer), Robin
    # walls also from their boundary condition; open patches by enthalpy (cp 1010, relative to 25 C)
    T = c.cell('T')
    hb = {}
    for nm in t.patch_order:
        if nm in ('front', 'back'):
            continue
        sl = t.patch_slice(nm)
        if t.patches[nm][0] == 'wall':
            ow = t.owner[sl]
            dn = np.abs((t.c_r[ow] - t.f_rc[sl]) * t.f_nr[sl] + (t.c_z[ow] - t.f_zc[sl]) * t.f_nz[sl])
            k = phpost.kappa_air(Tb[sl])
            q = k * (Tb[sl] - T[ow]) / np.maximum(dn, 1e-9)          # W/m2, + = wall heats the air
            hb['wall_' + nm + '_W'] = float(np.nansum(q * t.f_area[sl]))
        else:
            hb['enthalpy_' + nm + '_W'] = float(np.sum(phi[sl] * phcase.CP_AIR * (Tb[sl] - (T_ROOM + 273.15))) * full)
            # conduction (laminar + turbulent) through the face, + = into the domain
            ow = t.owner[sl]
            dn = np.abs((t.c_r[ow] - t.f_rc[sl]) * t.f_nr[sl] + (t.c_z[ow] - t.f_zc[sl]) * t.f_nz[sl])
            try:
                at = np.asarray(phfoam.Field(os.path.join(case, phfoam.latest_time(case), 'alphat')).patch(nm, n=sl.stop - sl.start), float)
            except Exception:      # noqa: BLE001
                at = np.zeros(sl.stop - sl.start)
            kap = phpost.kappa_air(Tb[sl]) + at * phcase.CP_AIR
            hb['diffusion_' + nm + '_W'] = float(np.sum(kap * (Tb[sl] - T[t.owner[sl]]) / np.maximum(dn, 1e-9) * t.f_area[sl]))
    hb['wall_total_W'] = sum(v for k, v in hb.items() if k.startswith('wall_'))
    hb['enthalpy_net_out_W'] = sum(v for k, v in hb.items() if k.startswith('enthalpy_'))
    hb['diffusion_in_W'] = sum(v for k, v in hb.items() if k.startswith('diffusion_') and k != 'diffusion_in_W')
    hb['balance_convective_only_W'] = hb['wall_total_W'] - hb['enthalpy_net_out_W']
    hb['balance_W'] = hb['wall_total_W'] + hb['diffusion_in_W'] - hb['enthalpy_net_out_W']
    m['heat_budget_W'] = hb
    if e['_flame']:
        fl = e['_flame']
        Qf = fl['Q_fuel_kW'] * 1e3
        Q_wall = -hb.get('wall_pan_out_W', 0.0)          # heat the pan wall takes from the gas
        m['eta_total'] = (fl['Q_pan_base_W'] + Q_wall) / Qf
        m['Q_pan_wall_from_gas_W'] = Q_wall
        m['Q_flue_in_model_W'] = -hb.get('enthalpy_flame_in_W', 0.0)
    # --- Robin walls: face temperature, flux into the wall from the BC, gas temperature beside it
    sf_cell = c.cell('sf') + m['sf_in_exhaust'] * c.cell('s')
    fT = _interp(t, T - 273.15)
    fSF = _interp(t, sf_cell)
    Uc = c.cell('U')
    fV = _interp(t, np.hypot(Uc[:, 0], Uc[:, 2]))
    st = dict(T_mu_C=last.get('T_mu_C', m['T_makeup_C']))
    rob = {}
    for nm in ROBIN:
        if not t.has(nm):
            continue
        sl = t.patch_slice(nm)
        Tf = Tb[sl] - 273.15
        H, qr, Taeff = robin_coeffs(p, e, t, nm, Tf, st)
        try:
            # h actually applied in the last stage (T file); the ambient T_aeff depends only on the case and the make-up
            # temperature of the last update, so it is recomputed (checked: reproduces the solver's wall flux face by face)
            tl = phfoam.latest_time(case)
            Ha = np.asarray(phfoam.Field(os.path.join(case, tl, 'T')).patch(nm, key='h', n=sl.stop - sl.start), float)
            if Ha.shape == Tf.shape:
                H = Ha
        except Exception:      # noqa: BLE001
            pass
        q_bc = H * (Tf - Taeff)                         # W/m2 from the gas into the wall (BC)
        ow = t.owner[sl]
        dn = np.abs((t.c_r[ow] - t.f_rc[sl]) * t.f_nr[sl] + (t.c_z[ow] - t.f_zc[sl]) * t.f_nz[sl])
        q_cd = phpost.kappa_air(Tb[sl]) * (T[ow] - Tb[sl]) / np.maximum(dn, 1e-9)
        rr, zz = t.f_rc[sl] / MM, t.f_zc[sl] / MM
        nr, nz = t.f_nr[sl], t.f_nz[sl]
        g3 = fT(rr - 3.0 * nr, zz - 3.0 * nz)
        g10 = fT(rr - 10.0 * nr, zz - 10.0 * nz)
        sf3 = fSF(rr - 3.0 * nr, zz - 3.0 * nz)
        v10 = fV(rr - 10.0 * nr, zz - 10.0 * nz)
        A = t.f_area[sl]
        o = np.argsort(rr + 1e-3 * zz)
        rob[nm] = dict(T_mean_C=float(np.sum(Tf * A) / np.sum(A)), T_max_C=float(Tf.max()), T_min_C=float(Tf.min()),
                       Q_into_wall_bc_W=float(np.sum(q_bc * A)), Q_into_wall_cond_W=float(np.sum(q_cd * A)),
                       area_m2=float(np.sum(A)),
                       profile=[dict(r=float(a), z=float(b), T_wall_C=float(cc), q_Wm2=float(dd), T_gas3_C=float(ee),
                                     T_gas10_C=float(ff), sf3=float(gg), v10=float(hh), H=float(ii), T_aeff_C=float(jj))
                                for a, b, cc, dd, ee, ff, gg, hh, ii, jj in
                                zip(rr[o], zz[o], Tf[o], q_bc[o], g3[o], g10[o], sf3[o], v10[o], H[o], Taeff[o])])
    m['robin'] = rob
    # glass summary: outer surface, gas beside it, heat flux, by bands from the drum to the rim
    G = rob['glass_top']
    pr = G['profile']
    rr = np.array([x['r'] for x in pr])
    A_by = None
    gl = dict(T_outer_mean_C=G['T_mean_C'], T_outer_max_C=G['T_max_C'], Q_into_glass_W=G['Q_into_wall_bc_W'],
              Q_into_glass_cond_W=G['Q_into_wall_cond_W'])
    bands = [(56, 75), (75, 95), (95, 115), (115, 130), (130, 139)]
    sl = t.patch_slice('glass_top')
    Af = t.f_area[sl]
    rf = t.f_rc[sl] / MM
    o = np.argsort(rf)
    Af = Af[o]
    gl['bands'] = []
    for a, b in bands:
        k = (rr >= a) & (rr < b)
        if not np.any(k):
            continue
        w_ = Af[k]
        gl['bands'].append(dict(r0=a, r1=b, T_outer_C=float(np.sum(np.array([x['T_wall_C'] for x in pr])[k] * w_) / np.sum(w_)),
                                T_gas3_C=float(np.nanmean(np.array([x['T_gas3_C'] for x in pr])[k])),
                                T_gas10_C=float(np.nanmean(np.array([x['T_gas10_C'] for x in pr])[k])),
                                q_Wm2=float(np.sum(np.array([x['q_Wm2'] for x in pr])[k] * w_) / np.sum(w_)),
                                sf3=float(np.nanmean(np.array([x['sf3'] for x in pr])[k]))))
    # induction-reference glass for comparison
    g = ind_glass(e['fan'])
    gl['T_outer_induction_coupled_ref_mean_C'] = float(np.sum(np.interp(rr, g[:, 0], g[:, 1]) * Af) / np.sum(Af))
    m['glass'] = gl
    m['rim'] = {nm: dict(T_mean_C=rob[nm]['T_mean_C'], T_max_C=rob[nm]['T_max_C'], Q_into_wall_W=rob[nm]['Q_into_wall_bc_W'],
                         T_gas3_max_C=float(np.nanmax([x['T_gas3_C'] for x in rob[nm]['profile']])),
                         T_gas3_mean_C=float(np.nanmean([x['T_gas3_C'] for x in rob[nm]['profile']])))
                for nm in ('rim_lip', 'rim_brim', 'deflector') if nm in rob}
    # dome edge: glass r 130-139
    k = rr >= 130
    m['dome_edge'] = dict(T_outer_max_C=float(np.max(np.array([x['T_wall_C'] for x in pr])[k])),
                          T_gas3_max_C=float(np.nanmax(np.array([x['T_gas3_C'] for x in pr])[k])),
                          q_max_Wm2=float(np.max(np.array([x['q_Wm2'] for x in pr])[k])),
                          sf3_max=float(np.nanmax(np.array([x['sf3'] for x in pr])[k])))
    # --- air round the neck and head, hand, forearm
    Tc = T - 273.15
    sc, sfc, swc = c.cell('s'), sf_cell, c.cell('sw')
    spd = np.hypot(Uc[:, 0], Uc[:, 2])
    r, z = t.c_r / MM, t.c_z / MM
    hr, ht, hbt = e['head_r'], e['head_top'], e['head_bot']

    def zone(mask):
        if not np.any(mask):
            return None
        vol = t.c_vol[mask]
        return dict(T_mean_C=float(np.sum(Tc[mask] * vol) / np.sum(vol)), T_max_C=float(Tc[mask].max()),
                    speed_mean_ms=float(np.sum(spd[mask] * vol) / np.sum(vol)), speed_max_ms=float(spd[mask].max()),
                    s_max=float(sc[mask].max()), sf_mean=float(np.sum(sfc[mask] * vol) / np.sum(vol)), sf_max=float(sfc[mask].max()),
                    dew_point_mean_C=water_dew(float(np.sum(swc[mask] * vol) / np.sum(vol))), ncells=int(mask.sum()))
    ex = {}
    ex['above_head_0_10mm'] = zone((r < hr) & (z > ht) & (z < ht + 10))
    ex['beside_head_0_10mm'] = zone((r > hr) & (r < hr + 10) & (z > hbt) & (z < ht))
    ex['under_head_neck'] = zone((r > e['neck_r']) & (r < hr) & (z > e['puck_top']) & (z < hbt))
    ex['shell_5mm_around_head'] = zone(((r < hr + 5) & (z > ht) & (z < ht + 5)) | ((r > hr) & (r < hr + 5) & (z > hbt - 5) & (z < ht + 5))
                                       | ((r > e['neck_r']) & (r < hr) & (z > hbt - 5) & (z < hbt)))
    ex['forearm_side_z40_80_r40_150'] = zone((r > hr) & (r < 150) & (z > 40) & (z < 80))
    ex['over_glass_10mm'] = zone((r > e['puck_r'] + 2) & (r < 138) & (z < np.array([phgeom.FinalGlass(p).top(min(max(x, 46.0), 139.0)) for x in r]) + 10)
                                 & (z > -70))
    hs = t.patch_slice('head')
    Th = Tb[hs] - 273.15
    m['head_surface_T_mean_C'] = float(np.sum(Th * t.f_area[hs]) / np.sum(t.f_area[hs]))
    m['exposure'] = ex
    # --- plume: vertical lines, and the jet of the lid exhaust
    plume = {}
    for rl in (150.0, 160.0, 175.0, 200.0):
        zz = np.array([-120, -100, -90, -80, -75, -70, -60, -40, -20, 0, 20, 50, 100, 200.0])
        rr_ = np.full_like(zz, rl)
        plume['r%d' % rl] = dict(z=zz.tolist(), T_C=fT(rr_, zz).tolist(), sf=fSF(rr_, zz).tolist(), speed=fV(rr_, zz).tolist())
    zz = np.array([65, 80, 100, 150, 200, 300, 400.0])
    plume['axis_r5'] = dict(z=zz.tolist(), T_C=fT(np.full_like(zz, 5.0), zz).tolist(), sf=fSF(np.full_like(zz, 5.0), zz).tolist(),
                            speed=fV(np.full_like(zz, 5.0), zz).tolist())
    # where does the warm air above the dome come from: horizontal line just above the glass at z -20, -40
    m['plume'] = plume
    jet = {}
    for rl in (70.0, 80.0, 100.0, 120.0, 150.0):
        mask = (np.abs(r - rl) < 1.5) & (z > -20)
        if np.any(mask):
            i = np.argmax(np.where(mask, sc, -1))
            jet['r%d' % rl] = dict(z_smax=float(z[i]), s_max=float(sc[i]), T_C=float(Tc[i]), speed_ms=float(spd[i]))
    m['jet_path'] = jet
    # mouth of the fresh-air gap: where the air comes from (foot intake only)
    if e['intake'] == 'foot':
        Gl = phgeom.FinalGlass(p)
        R0 = e['puck_r'] + 0.3
        zz = np.linspace(Gl.top(R0) + 0.05, e['foot_z'] - 0.05, 60)
        fU = _interp(t, Uc[:, 0])
        ur = fU(np.full_like(zz, R0), zz)
        wgt = np.clip(-ur, 0, None)
        if np.nansum(wgt) > 0:
            m['mouth_T_inflow_C'] = float(np.nansum(wgt * fT(np.full_like(zz, R0), zz)) / np.nansum(wgt))
            m['mouth_sf_inflow'] = float(np.nansum(wgt * fSF(np.full_like(zz, R0), zz)) / np.nansum(wgt))
    # --- convergence monitors
    cols, dat = phpost.read_monitor(case, 'mon_gap')
    if dat is not None and len(dat) > 10:
        lastw = dat[dat[:, 0] > dat[-1, 0] - 600]
        m['monitor_last600'] = dict(T_pk2pk_K=float(np.ptp(lastw[:, 1])), s_pk2pk=float(np.ptp(lastw[:, 2])),
                                    sf_pk2pk=float(np.ptp(lastw[:, 3])) if lastw.shape[1] > 3 else None,
                                    T_mean_C=float(lastw[:, 1].mean()) - 273.15, sf_mean=float(lastw[:, 3].mean()) if lastw.shape[1] > 3 else None)
        prev = dat[(dat[:, 0] > dat[-1, 0] - 1200) & (dat[:, 0] <= dat[-1, 0] - 600)]
        if len(prev):
            m['monitor_prev600'] = dict(T_mean_C=float(prev[:, 1].mean()) - 273.15, sf_mean=float(prev[:, 3].mean()) if prev.shape[1] > 3 else None)
    arr = phpost.parse_log(os.path.join(case, 'log.solver'))
    m['residuals_final'] = {k: float(v[-1]) for k, v in arr.items() if k != 'time' and len(v)}
    m['max_speed_ms'] = float(spd.max())
    try:
        psi, err = c.stream_function()
        m['psi_closure_err_gs'] = float(err) * 1e3
    except Exception:          # noqa: BLE001
        m['psi_closure_err_gs'] = None
    return m


# ------------------------------------------------------------------------------------------------------------
def n_running():
    r = subprocess.run(['pgrep', '-f', 'gas_ext.py run '], stdout=subprocess.PIPE, text=True)
    return len([x for x in r.stdout.split() if x.strip()])


def done(nm):
    return os.path.exists(os.path.join(CASES, nm, 'metrics.json'))


def running_names():
    r = subprocess.run(['pgrep', '-af', 'gas_ext.py run '], stdout=subprocess.PIPE, text=True)
    out = set()
    for line in r.stdout.splitlines():
        parts = line.split()
        if 'run' in parts:
            out.update(parts[parts.index('run') + 1:])
    return out


def queue(names, jobs):
    """Run cases in order, at most `jobs` solvers on the machine; a case whose init_from source is not finished
    waits; finished cases (metrics.json) are skipped, so the queue can be restarted after a machine restart."""
    busy = running_names()
    pend = [n for n in names if not done(n) and n not in busy]     # a case already running elsewhere is not restarted
    procs = []
    reg = registry()
    while pend or procs:
        started = False
        for nm in list(pend):
            if n_running() >= jobs:
                break
            src = reg[nm].get('init_from')
            if src and src.startswith('gas_') and not done(src):
                continue
            if nm in running_names():
                pend.remove(nm)
                continue
            log = open(os.path.join(CASES, nm + '.run.log'), 'w')
            pr = subprocess.Popen([sys.executable, os.path.abspath(__file__), 'run', nm], stdout=log, stderr=subprocess.STDOUT)
            procs.append((nm, pr, log))
            pend.remove(nm)
            print(time.strftime('%H:%M:%S'), 'started', nm, flush=True)
            started = True
            time.sleep(3)
        time.sleep(10)
        for x in list(procs):
            if x[1].poll() is not None:
                x[2].close()
                print(time.strftime('%H:%M:%S'), 'finished', x[0], 'rc', x[1].returncode, flush=True)
                procs.remove(x)
        if not procs and pend and not started and n_running() == 0:
            # remaining cases wait for sources that failed
            blocked = [n for n in pend if reg[n].get('init_from', '').startswith('gas_') and not done(reg[n]['init_from'])]
            if len(blocked) == len(pend):
                print('blocked (sources failed):', pend, flush=True)
                break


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
            mf = os.path.join(CASES, nm, 'metrics.json')
            if os.path.exists(mf):
                m['wall_time_s'] = json.load(open(mf)).get('wall_time_s')
            json.dump(m, open(mf, 'w'), indent=1, sort_keys=True, default=float)
            print(nm, {k: v for k, v in m.items() if not isinstance(v, (dict, list))})
