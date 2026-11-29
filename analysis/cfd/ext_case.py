#!/usr/bin/env python3
"""
PanHalo V2 - EXTERIOR case of the final geometry: the room air above the lid.

Question: how much of the warm exhaust leaving the 360-degree reveal is drawn back into the make-up
inlet gap at the puck foot, and how much warmer is the make-up air than the room?

Axisymmetric 5-degree wedge, steady RANS (k-omega SST, low-Re walls), buoyant perfect-gas air,
document frame (z = 0 at the glass top at the hole edge, mm).

  * exhaust reveal  r 61.5, z +19..+24: velocity inlet aimed 15 deg up, mass flow of the case (4 L/s at
    25 C reference), at the exhaust temperature of the interior case, tracer s = 1
  * make-up gap     r 61.5, z +3.7..+9.5: sink with the make-up mass flow of the interior case
    (outflow from this domain), tracer and temperature leave freely
  * glass top surface: fixed temperature profile = outer glass surface of the interior case
  * silicone rim top: fixed at the interior rim temperature; pan outer wall at the pan wall temperature
  * puck, neck, head: adiabatic; cooktop plane (pan-floor level): adiabatic
  * room: open side and top boundaries at hydrostatic ambient total pressure, 25 C, tracer 0

    python3 ext_case.py NAME --from final_Q4 [--it 3000]
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import phcase
import phfoam
import phgeom
import phmesh
import phpost
import run_case

MM = 1e-3
WALLS = ['glass_top', 'rim_top', 'pan_out', 'cooktop', 'puck', 'head']
OPEN = ['far_side', 'far_top']


def outline(p, e):
    """Outer loop (CCW, fluid on the left) in the document frame (mm)."""
    G = phgeom.FinalGlass(p)
    d = phgeom.final_derived(p)
    L = []
    zb = d['z_floor'] - 3.0                      # cooktop plane under the pan
    Rf, Zt = e['R_far'], e['Z_top']
    # cooktop from the pan foot outward
    r_foot = p['R_floor'] + 3.0
    L.append((r_foot, zb, 'cooktop'))
    L.append((Rf, zb, 'far_side'))
    L.append((Rf, Zt, 'far_top'))
    L.append((0.0, Zt, 'axis'))
    # head (r 37, z +37..+60), neck r 25, puck top +27, puck side r 61.5
    L.append((0.0, e['head_top'], 'head'))
    L.append((e['head_r'] - 2.0, e['head_top'], 'head'))
    L.append((e['head_r'], e['head_top'] - 2.0, 'head'))
    L.append((e['head_r'], e['head_bot'], 'head'))
    L.append((e['neck_r'], e['head_bot'], 'head'))
    L.append((e['neck_r'], e['puck_top'], 'puck'))
    L.append((e['puck_r'] - 6.0, e['puck_top'], 'puck'))
    L.append((e['puck_r'] - 1.8, e['puck_top'] - 0.9, 'puck'))
    L.append((e['puck_r'], e['puck_top'] - 3.0, 'puck'))
    L.append((e['puck_r'], e['rev_top'], 'reveal'))
    L.append((e['puck_r'], e['rev_bot'], 'puck'))
    L.append((e['puck_r'], e['gap_top'], 'inlet_gap'))
    if e['gap_bot'] > G.top(e['puck_r']) + 0.01:
        L.append((e['puck_r'], e['gap_bot'], 'puck'))
    # (review variant --gap-to-glass: the opening reaches down to the glass top, no solid face below it)
    L.append((e['puck_r'], G.top(e['puck_r']), 'glass_top'))
    # glass top surface out to the edge
    n = 30
    for i in range(1, n + 1):
        r = e['puck_r'] + (p['g_edge'] - 1.0 - e['puck_r']) * i / n
        L.append((r, G.top(r), 'glass_top' if i < n else 'rim_top'))
    # silicone rim: lip over the edge, wrap, flange top to the nose, underside back to the pan outer wall
    ze = G.top(p['g_edge'])
    L.append((p['g_edge'] + 1.2, ze + 0.3, 'rim_top'))
    L.append((p['g_edge'] + 1.5, p['seat_z'] + 2.0, 'rim_top'))
    L.append((166.0, p['seat_z'] + 0.8, 'rim_top'))
    L.append((166.0, p['seat_z'] - 0.8, 'rim_top'))
    L.append((d['r_pan_out'], p['seat_z'], 'pan_out'))
    # pan outer wall (3 mm wall, flared) down to the foot
    L.append((d['r_pan_out'], d['z_pr'], 'pan_out'))
    L.append((p['R_floor'] + 3.0 + 1.5, zb + 2.0, 'pan_out'))
    return [L]


def ext_params(p_int, m_int, **over):
    e = dict(R_far=420.0, Z_top=420.0, puck_r=61.5, puck_top=27.0, neck_r=25.0, head_bot=37.0, head_top=60.0, head_r=37.0,
             gap_bot=3.7, gap_top=9.5, rev_bot=19.0, rev_top=24.0, rev_deg=15.0,
             h_fine=0.35, h_wall=0.6, growth=0.12, h_core=10.0, it=3000, it_avg=600)
    e.update(over)
    return e


def write_geo(p, e, geo, msh):
    loops = outline(p, e)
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
        ns = max(1, int(math.ceil(ln / 8.0)))
        for k in range(ns):
            a = (r1 + (r2 - r1) * k / ns, z1 + (z2 - z1) * k / ns)
            b = (r1 + (r2 - r1) * (k + 1) / ns, z1 + (z2 - z1) * (k + 1) / ns)
            lines.append((len(lines) + 1, P(*a), P(*b), nm))
            ids.append(len(lines))
    o = ['SetFactory("Built-in");']
    for i, (r, z) in enumerate(pts):
        o.append('Point(%d) = {%.9g, %.9g, 0, %g};' % (i + 1, r, z, e['h_core']))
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
    fine = [str(l[0]) for l in lines if l[3] in ('reveal', 'inlet_gap', 'puck', 'glass_top')]
    o.append('Field[1] = Distance; Field[1].CurvesList = {%s}; Field[1].Sampling = 40;' % ', '.join(wall))
    o.append('Field[2] = MathEval; Field[2].F = "Min(%g, %g + %g*F1)";' % (e['h_core'], e['h_wall'], e['growth']))
    o.append('Field[3] = Distance; Field[3].CurvesList = {%s}; Field[3].Sampling = 60;' % ', '.join(fine))
    o.append('Field[4] = MathEval; Field[4].F = "Min(%g, %g + %g*F3)";' % (e['h_core'], e['h_fine'], e['growth'] * 0.6))
    o.append('Field[5] = Min; Field[5].FieldsList = {2, 4};')
    o.append('Background Field = 5;')
    o += ['Mesh.MeshSizeExtendFromBoundary = 0;', 'Mesh.MeshSizeFromPoints = 0;', 'Mesh.MeshSizeFromCurvature = 0;',
          'Mesh.Algorithm = 6;', 'Mesh.RecombineAll = 1;', 'Mesh.RecombinationAlgorithm = 1;', 'Mesh.Smoothing = 20;',
          'Mesh.MshFileVersion = 2.2;', 'Mesh 2;', 'Save "%s";' % msh]
    open(geo, 'w').write('\n'.join(o) + '\n')


def bf(entries, topo):
    out = ['boundaryField', '{']
    for nm in topo.patch_order:
        if nm in ('front', 'back'):
            out.append('    %s\n    {\n        type            wedge;\n    }' % nm)
        else:
            out.append('    %s\n    {\n%s\n    }' % (nm, '\n'.join('        ' + l for l in entries[nm].strip().split('\n'))))
    out.append('}')
    return '\n'.join(out)


def write_case(p, e, case, topo, ic):
    """ic: dict(T_exh_C, mdot_out, mdot_makeup, glass_T_profile [(r_mm, T_C)], T_rim_C)."""
    Ta = p['T_amb'] + 273.15
    ra = phcase.rho_amb(p)
    full = topo.full
    pres = [n for n in topo.patch_order if n not in ('front', 'back')]
    w = lambda rel, cls, body: phcase._w(case, rel, cls, body)       # noqa: E731
    # reveal jet: fixed velocity vector, 15 deg up, mass flow mdot_out at the exhaust temperature
    T_ex = ic['T_exh_C'] + 273.15
    rho_ex = p['p_amb'] / (phcase.R_AIR * T_ex)
    A_rev = 2 * math.pi * e['puck_r'] * MM * (e['rev_top'] - e['rev_bot']) * MM
    a = math.radians(e['rev_deg'])
    V = ic['mdot_out'] / (rho_ex * A_rev * math.cos(a))
    U = {}
    for n in pres:
        if n in WALLS:
            U[n] = 'type noSlip;'
        elif n == 'reveal':
            # ramped over the first 200 iterations (start-up shock), like the interior outlet
            U[n] = ('type uniformFixedValue;\nuniformValue table ((0 (0 0 0)) (200 (%.9g 0 %.9g)) (1e9 (%.9g 0 %.9g)));\nvalue uniform (0 0 0);'
                    % (V * math.cos(a), V * math.sin(a), V * math.cos(a), V * math.sin(a)))
        elif n == 'inlet_gap':
            # Review fix (README 14.9): the sink is an OUTFLOW face, so it uses flowRateOutletVelocity, which keeps the
            # tangential velocity of the adjacent cells and scales only the normal component to the mass flow.  The
            # original flowRateInletVelocity (negative flow) forced a purely normal face velocity; tangential
            # momentum arriving along the puck wall could not leave and built up a spurious 7.5 m/s sheet in the
            # first cell layer, which fed a 3-4 m/s up-flow along the puck wall into the reveal jet.
            mf = ic['mdot_makeup'] / full
            U[n] = ('type flowRateOutletVelocity;\nmassFlowRate table ((0 0) (200 %.9g) (1e9 %.9g));\nrhoOutlet %.6g;\nvalue uniform (0 0 0);'
                    % (mf, mf, ra))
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
        elif n in ('puck', 'head', 'cooktop', 'inlet_gap'):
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
    q['geom'] = 'exterior'          # no porous zones (fvOptions) in this domain
    phcase.write_constant(q, case)
    return dict(V_reveal=V, A_reveal_cm2=A_rev * 1e4, rho_exh=rho_ex)


def write_ctrl(p, case, end, avg_start=None):
    q = dict(p)
    q['radiation'] = False
    q['geom'] = 'provisional'
    fo = """    fume
    {
        type            scalarTransport;
        libs            (solverFunctionObjects);
        field           s;
        rho             rho;
        phi             phi;
        alphaD          1;
        alphaDt         1.17647;
        nCorr           0;
        resetOnStartUp  false;
        schemesField    s;
        log             false;
        executeControl  timeStep;
        executeInterval 1;
        writeControl    writeTime;
    }
    mon_gap
    {
        type            surfaceFieldValue;
        libs            (fieldFunctionObjects);
        regionType      patch;
        name            inlet_gap;
        operation       weightedAverage;
        weightField     phi;
        fields          (T s);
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
writeInterval   50;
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


def _schemes(q, case):
    """fvSchemes / fvSolution identical to the interior cases (written by phcase.write_system)."""
    class _T(object):
        patch_order = []

        def has(self, n):
            return False
    import phcase as pc
    tmp = os.path.join(case, '_sys_tmp')
    os.makedirs(tmp, exist_ok=True)
    orig = pc.monitors
    pc.monitors = lambda topo: ''
    try:
        pc.write_system(q, tmp, _T(), end_time=50)
    finally:
        pc.monitors = orig
    for f in ('fvSchemes', 'fvSolution'):
        shutil.copy(os.path.join(tmp, 'system', f), os.path.join(case, 'system', f))
    shutil.rmtree(tmp)


def run(name, src, a):
    case = os.path.join(HERE, 'cases', name)
    mi = json.load(open(os.path.join(HERE, 'cases', src, 'metrics.json')))
    p = phgeom.params(**json.load(open(os.path.join(HERE, 'cases', src, 'params.json'))))
    e = ext_params(p, mi)
    if getattr(a, 'gap_to_glass', False):
        # review sensitivity: the make-up opening spans the whole shadow gap from the glass top up to the deck (+9.5)
        # (0.5 mm short of the glass: a 0.5 mm puck face keeps the sink from meeting the sloping glass in an acute corner,
        #  where the first attempt diverged at iteration 7)
        e['gap_bot'] = phgeom.FinalGlass(p).top(e['puck_r']) + 0.5
    # interior results feeding the boundary conditions
    gp = interior_glass_profile(src, p)
    ic = dict(T_exh_C=mi['T_exhaust_massavg_C'], mdot_out=mi['mdot_out_gs'] * 1e-3,
              mdot_makeup=mi['Q_makeup_Ls'] * 1e-3 * phcase.rho_amb(p), glass_T_profile=gp,
              T_rim_C=mi['T_rim_seal_areaavg_C'])
    if getattr(a, 'T_exh', None) is not None:
        # coupling check (review): exhaust temperature imposed instead of the interior case's value
        ic['T_exh_C'] = float(a.T_exh)
        ic['T_exh_note'] = 'imposed with --T-exh (interior case %s gave %.2f C)' % (src, mi['T_exhaust_massavg_C'])
    if a.fresh and os.path.isdir(case):
        shutil.rmtree(case)
    os.makedirs(os.path.join(case, 'system'), exist_ok=True)
    t0 = time.time()
    geo, msh = os.path.join(case, 'mesh2d.geo'), os.path.join(case, 'mesh2d.msh')
    write_geo(p, e, geo, msh)
    phmesh.run_gmsh(geo, os.path.join(case, 'log.gmsh'))
    xy, cells, bedges = phmesh.read_msh2(msh)
    from collections import OrderedDict
    pt = OrderedDict([(n, 'wall') for n in WALLS] + [('reveal', 'patch'), ('inlet_gap', 'patch')] + [(n, 'patch') for n in OPEN])
    topo = phmesh.build_wedge(xy, cells, bedges, p['wedge_deg'], case, pt)
    phmesh.save_topo(topo, os.path.join(case, 'mesh2d.npz'))
    os.remove(msh)
    topo = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    info = write_case(p, e, case, topo, ic)
    _schemes(dict(p), case)
    write_ctrl(p, case, 50)                     # checkMesh needs system/ files
    rc = run_case.foam(['checkMesh'], case, 'log.checkMesh', append=False)
    ok = 'Mesh OK' in open(os.path.join(case, 'log.checkMesh')).read()
    print('[%s] mesh %d cells, checkMesh %s; reveal jet %.2f m/s at %.1f C, sink %.3f g/s' %
          (name, topo.ncell, 'OK' if ok else 'FAILED', info['V_reveal'], ic['T_exh_C'], ic['mdot_makeup'] * 1e3), flush=True)
    json.dump(dict(e=e, ic=ic, info=info, src=src), open(os.path.join(case, 'ext_setup.json'), 'w'), indent=1)
    # stage 1: first order, relaxed; stage 2: second order; stage 3: averaging
    rx1 = dict(U=0.3, h=0.5, p_rgh=0.3, turb=0.5, rho=0.05)
    if getattr(a, 'soft_start', False):
        # review: gentler first stage (the open-to-the-glass sink variant diverged at iteration 5-7 with the default)
        rx1 = dict(U=0.15, h=0.2, p_rgh=0.15, turb=0.3, rho=0.02)
    stages = [(300, False, rx1), (a.it - 300 - a.it_avg, True, None), (a.it_avg, True, 'avg')]
    it = 0
    for n_it, so, rx in stages:
        q = dict(p)
        q['second_order'] = so
        if isinstance(rx, dict):
            q['relax'] = rx
        _schemes(q, case)
        write_ctrl(p, case, it + n_it, avg_start=it if rx == 'avg' else None)
        ts = time.time()
        rc = run_case.foam(['buoyantSimpleFoam'], case, 'log.solver')
        run_case.clean_times(case)
        it += n_it
        if rc != 0:
            raise SystemExit('[%s] solver failed (rc %d)' % (name, rc))
        print('[%s] stage to it=%d done (%.0f s)' % (name, it, time.time() - ts), flush=True)
    m = ext_metrics(case, p, e, ic)
    m['wall_time_s'] = time.time() - t0
    json.dump(m, open(os.path.join(case, 'metrics.json'), 'w'), indent=1, sort_keys=True)
    print('[%s] recirculation: %.2f %% of the exhaust is drawn back; make-up air %.2f C (+%.2f K); exhaust tracer in the make-up %.3f'
          % (name, m['recirc_pct_of_exhaust'], m['T_makeup_C'], m['dT_makeup_K'], m['s_makeup_massavg']), flush=True)
    return m


def interior_glass_profile(src, p):
    """Outer glass surface temperature vs r from the interior case (iteration-averaged)."""
    case = os.path.join(HERE, 'cases', src)
    c = phpost.Case(case, p, mean=True)
    t = c.t
    g = t.patch_slice('glass')
    Tb = c.lat('T')[g]
    U = phcase.U_ext(p)
    Tout = Tb - U * (Tb - c.Tamb) * (p['t_glass'] * 1e-3 / p['k_glass']) - 273.15
    r = t.f_rc[g] * 1e3
    o = np.argsort(r)
    r, Tout = r[o], Tout[o]
    # the outer surface spans r 46..140; the interior glass patch spans r_lip..fin_r: extend flat at both ends
    prof = [(40.0, float(Tout[0]))] + [(float(a), float(b)) for a, b in zip(r[::4], Tout[::4])] + [(141.0, float(Tout[-1]))]
    return prof


def ext_metrics(case, p, e, ic):
    c = phpost.Case(case, p, mean=os.path.exists(os.path.join(case, phfoam.latest_time(case), 'TMean')))
    t = c.t
    phi = c.lat('phi')
    Tb = c.lat('T')
    sb = c.lat('s')
    full = t.full
    m = {}
    gs = t.patch_slice('inlet_gap')
    rv = t.patch_slice('reveal')
    md_gap = float(np.sum(phi[gs])) * full
    md_rev = -float(np.sum(phi[rv])) * full
    m['mdot_gap_gs'] = md_gap * 1e3
    m['mdot_reveal_gs'] = md_rev * 1e3
    m['s_makeup_massavg'] = float(np.sum(phi[gs] * sb[gs]) / np.sum(phi[gs]))
    m['s_makeup_max'] = float(sb[gs].max())
    m['recirc_pct_of_exhaust'] = 100.0 * m['s_makeup_massavg'] * md_gap / md_rev
    m['makeup_exhaust_fraction_pct'] = 100.0 * m['s_makeup_massavg']
    m['T_makeup_C'] = float(np.sum(phi[gs] * Tb[gs]) / np.sum(phi[gs])) - 273.15
    m['T_makeup_max_C'] = float(Tb[gs].max()) - 273.15
    m['dT_makeup_K'] = m['T_makeup_C'] - p['T_amb']
    m['dT_makeup_from_recirc_K'] = m['s_makeup_massavg'] * (ic['T_exh_C'] - p['T_amb'])
    m['T_exhaust_C'] = ic['T_exh_C']
    m['fields'] = 'iteration-averaged' if c.mean else 'last iteration'
    m['ncells'] = int(t.ncell)
    # mass balance over the open boundaries
    tot = 0.0
    for nm in t.patch_order:
        if nm in ('front', 'back'):
            continue
        if t.patches[nm][0] == 'patch':
            tot += float(np.sum(phi[t.patch_slice(nm)])) * full
    m['mass_imbalance_gs'] = tot * 1e3
    # tracer balance (review): convective tracer flux through every open patch; the reveal is the only source
    trc = {nm: float(np.sum(phi[t.patch_slice(nm)] * sb[t.patch_slice(nm)])) * full for nm in t.patch_order
           if nm not in ('front', 'back') and t.patches[nm][0] == 'patch'}
    m['tracer_flux_by_patch_gs'] = {k: v * 1e3 for k, v in trc.items()}
    m['tracer_imbalance_pct'] = 100.0 * sum(trc.values()) / md_rev
    # static gauge pressure at the inlet gap (the interior model assumes ambient total pressure there)
    pb = c.lat('p')
    m['p_gap_static_gauge_Pa'] = float(np.sum((pb[gs] - (p['p_amb'] - phcase.rho_amb(p) * phcase.G * t.f_zc[gs])) * t.f_area[gs]) / np.sum(t.f_area[gs]))
    U_c = c.cell('U')
    m['max_speed_ms'] = float(np.hypot(U_c[:, 0], U_c[:, 2]).max())
    arr = phpost.parse_log(os.path.join(case, 'log.solver'))
    m['residuals_final'] = {k: float(v[-1]) for k, v in arr.items() if k != 'time' and len(v)}
    cols, dat = phpost.read_monitor(case, 'mon_gap')
    if dat is not None and len(dat) > 10:
        last = dat[dat[:, 0] > dat[-1, 0] - 600]
        m['monitor_T_makeup_last_pk2pk_K'] = float(last[:, 1].max() - last[:, 1].min())
        m['monitor_s_makeup_last_pk2pk'] = float(last[:, 2].max() - last[:, 2].min())
        m['monitor_s_makeup_last_mean'] = float(last[:, 2].mean())
    return m


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--from', dest='src', default='final_Q4')
    ap.add_argument('--it', type=int, default=3000)
    ap.add_argument('--it-avg', type=int, default=600)
    ap.add_argument('--fresh', action='store_true')
    ap.add_argument('--post-only', action='store_true')
    ap.add_argument('--gap-to-glass', dest='gap_to_glass', action='store_true',
                    help='review sensitivity: the make-up opening reaches down to the glass top (no solid face below it)')
    ap.add_argument('--soft-start', dest='soft_start', action='store_true', help='stronger under-relaxation in the first-order stage')
    ap.add_argument('--T-exh', dest='T_exh', type=float, default=None,
                    help='impose this exhaust temperature (C) instead of the interior case value (coupling check)')
    a = ap.parse_args()
    if a.post_only:
        case = os.path.join(HERE, 'cases', a.name)
        st = json.load(open(os.path.join(case, 'ext_setup.json')))
        p = phgeom.params(**json.load(open(os.path.join(HERE, 'cases', st['src'], 'params.json'))))
        m = ext_metrics(case, p, st['e'], st['ic'])
        json.dump(m, open(os.path.join(case, 'metrics.json'), 'w'), indent=1, sort_keys=True)
        print(json.dumps({k: v for k, v in m.items() if not isinstance(v, dict)}, indent=1))
    else:
        run(a.name, a.src, a)
