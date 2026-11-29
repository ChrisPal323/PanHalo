#!/usr/bin/env python3
"""
PanHalo V2 CFD - code verification of the tool chain used for the study.

    python3 verify.py [all|recon|pipe|cavity|radiation]

 recon     : velocity reconstruction from face fluxes (the operation that is broken in the
             stock Ubuntu build of OpenFOAM v1912) - rebuilt solver vs. independent Python
 pipe      : laminar Hagen-Poiseuille flow in a wedge (axisymmetric discretisation, mesh writer)
 cavity    : buoyant flow in a differentially heated square cavity vs. de Vahl Davis benchmark
 radiation : ring view factors and grey-body exchange vs. closed-form solutions

Results are written to cases/_verification/verification.json
"""
import json
import math
import os
import shutil
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from collections import OrderedDict

import phcase
import phfoam
import phgeom
import phmesh
import phpost
import phrad
from run_case import foam, foam_env, clean_times

VDIR = os.path.join(HERE, 'cases', '_verification')


def rect_mesh(x, z, names):
    """Structured quads on the tensor grid x (nx+1), z (nz+1). names: dict(left,right,bottom,top) -> patch or None."""
    nx, nz = len(x) - 1, len(z) - 1
    X, Z = np.meshgrid(x, z)
    xy = np.column_stack([X.ravel(), Z.ravel()])

    def nid(i, j):
        return i + j * (nx + 1)
    cells, bed = [], {}
    for j in range(nz):
        for i in range(nx):
            cells.append([nid(i, j), nid(i + 1, j), nid(i + 1, j + 1), nid(i, j + 1)])
    for j in range(nz):
        if names.get('left'):
            bed[tuple(sorted((nid(0, j), nid(0, j + 1))))] = names['left']
        if names.get('right'):
            bed[tuple(sorted((nid(nx, j), nid(nx, j + 1))))] = names['right']
    for i in range(nx):
        if names.get('bottom'):
            bed[tuple(sorted((nid(i, 0), nid(i + 1, 0))))] = names['bottom']
        if names.get('top'):
            bed[tuple(sorted((nid(i, nz), nid(i + 1, nz))))] = names['top']
    return xy, cells, bed


def _w(case, rel, cls, body):
    phcase._w(case, rel, cls, body)


def _bf(topo, entries, constraint):
    out = ['boundaryField', '{']
    for nm in topo.patch_order:
        if nm in ('front', 'back'):
            out.append('    %s { type %s; }' % (nm, constraint))
        else:
            out.append('    %s\n    {\n        %s\n    }' % (nm, entries[nm].replace('\n', '\n        ')))
    out.append('}')
    return '\n'.join(out)


def common_files(case, end, closed=False, g=9.81, conv='linearUpwind limited'):
    _w(case, 'constant/thermophysicalProperties', 'dictionary', """thermoType
{
    type heRhoThermo; mixture pureMixture; transport sutherland; thermo hConst;
    equationOfState perfectGas; specie specie; energy sensibleEnthalpy;
}
pRef 100000;
mixture
{
    specie { molWeight 28.96; }
    thermodynamics { Cp %g; Hf 0; }
    transport { As %g; Ts %g; }
}
""" % (phcase.CP_AIR, phcase.SUTH_AS, phcase.SUTH_TS))
    _w(case, 'constant/turbulenceProperties', 'dictionary', 'simulationType laminar;\n')
    _w(case, 'constant/g', 'uniformDimensionedVectorField', 'dimensions [0 1 -2 0 0 0 0];\nvalue (0 0 -%g);\n' % g)
    _w(case, 'constant/radiationProperties', 'dictionary', 'radiation off;\nradiationModel none;\n')
    _w(case, 'system/controlDict', 'dictionary', """application buoyantSimpleFoam;
startFrom latestTime; startTime 0; stopAt endTime; endTime %d; deltaT 1;
writeControl timeStep; writeInterval %d; purgeWrite 0; writeFormat ascii; writePrecision 12;
writeCompression off; timeFormat general; timePrecision 8; runTimeModifiable false;
functions
{
    wallHeatFlux { type wallHeatFlux; libs (fieldFunctionObjects); log false; executeControl writeTime; writeControl writeTime; }
}
""" % (end, end))
    _w(case, 'system/fvSchemes', 'dictionary', """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; limited cellLimited Gauss linear 1; }
divSchemes
{
    default none;
    div(phi,U) bounded Gauss %s;
    div(phi,h) bounded Gauss %s;
    div(phi,K) bounded Gauss linear;
    div(((rho*nuEff)*dev2(T(grad(U))))) Gauss linear;
}
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
""" % (conv, conv))
    _w(case, 'system/fvSolution', 'dictionary', """solvers
{
    p_rgh { solver GAMG; smoother DICGaussSeidel; tolerance 1e-11; relTol 0.01; maxIter 30; }
    "(U|h)" { solver PBiCGStab; preconditioner DILU; tolerance 1e-12; relTol 0.05; }
    Phi { solver GAMG; smoother DICGaussSeidel; tolerance 1e-12; relTol 0.001; }
}
SIMPLE
{
    nNonOrthogonalCorrectors 0;
    momentumPredictor yes;
    %s
}
potentialFlow { nNonOrthogonalCorrectors 4; }
relaxationFactors
{
    fields { p_rgh 0.7; rho 1; }
    equations { U 0.5; h 0.9; }
}
""" % ('pRefCell 0; pRefValue 100000;' if closed else ''))


# ----------------------------------------------------------------------------
def verify_pipe(nr=24, nz=160):
    case = os.path.join(VDIR, 'pipe')
    if os.path.isdir(case):
        shutil.rmtree(case)
    R, L, Um, T0 = 0.010, 0.30, 0.10, 300.0
    x = np.linspace(0, R, nr + 1)
    z = np.linspace(0, L, nz + 1)
    xy, cells, bed = rect_mesh(x * 1e3, z * 1e3, dict(right='wall', bottom='inlet', top='outlet'))
    topo_d = phmesh.build_wedge(xy, cells, bed, 5.0, case, OrderedDict([('wall', 'wall'), ('inlet', 'patch'), ('outlet', 'patch')]))
    phmesh.save_topo(topo_d, os.path.join(case, 'mesh2d.npz'))
    t = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    common_files(case, 1500)
    e = dict(wall='type noSlip;', inlet='type fixedValue;\nvalue uniform (0 0 %g);' % Um,
             outlet='type inletOutlet;\ninletValue uniform (0 0 0);\nvalue uniform (0 0 0);')
    _w(case, '0/U', 'volVectorField', 'dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (0 0 %g);\n' % Um + _bf(t, e, 'wedge'))
    e = dict(wall='type fixedFluxPressure;\nvalue uniform 1e5;', inlet='type fixedFluxPressure;\nvalue uniform 1e5;',
             outlet='type fixedValue;\nvalue uniform 1e5;')
    _w(case, '0/p_rgh', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField uniform 1e5;\n' + _bf(t, e, 'wedge'))
    e = {k: 'type calculated;\nvalue uniform 1e5;' for k in ('wall', 'inlet', 'outlet')}
    _w(case, '0/p', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField uniform 1e5;\n' + _bf(t, e, 'wedge'))
    e = dict(wall='type zeroGradient;', inlet='type fixedValue;\nvalue uniform %g;' % T0,
             outlet='type inletOutlet;\ninletValue uniform %g;\nvalue uniform %g;' % (T0, T0))
    _w(case, '0/T', 'volScalarField', 'dimensions [0 0 0 1 0 0 0];\ninternalField uniform %g;\n' % T0 + _bf(t, e, 'wedge'))
    assert foam(['checkMesh'], case, 'log.checkMesh', append=False) == 0
    rc = foam(['buoyantSimpleFoam'], case, 'log.solver', append=False)
    assert rc == 0, 'pipe solver failed'
    td = phfoam.latest_time(case)
    U = phfoam.Field(os.path.join(case, td, 'U')).internal_array(t.ncell)
    prgh = phfoam.Field(os.path.join(case, td, 'p_rgh')).internal_array(t.ncell)
    r3, z3 = phpost.c_r3(t), phpost.c_z3(t)
    # developed profile near z = 0.9 L
    zc = np.unique(np.round(t.c_z, 9))
    zsel = zc[np.argmin(np.abs(zc - 0.9 * L))]
    sel = np.abs(t.c_z - zsel) < 1e-9
    exact = 2 * Um * (1 - (r3[sel] / R) ** 2)
    err_prof = float(np.sqrt(np.mean((U[sel, 2] - exact) ** 2)) / (2 * Um))
    # pressure gradient between 0.6 L and 0.9 L at the innermost cells
    inner = t.c_r < (R / nr)
    za, zb = zc[np.argmin(np.abs(zc - 0.6 * L))], zc[np.argmin(np.abs(zc - 0.9 * L))]
    pa = float(prgh[inner & (np.abs(t.c_z - za) < 1e-9)][0])
    pb = float(prgh[inner & (np.abs(t.c_z - zb) < 1e-9)][0])
    rho = 1e5 / (phcase.R_AIR * T0)
    mu = phcase.mu_suth(T0)
    dpdz = (pb - pa) / (zb - za)
    dpdz_exact = -8 * mu * Um / R ** 2
    res = dict(Re=float(rho * Um * 2 * R / mu), u_centre_num=float(U[sel, 2].max()), u_centre_exact=2 * Um,
               profile_rms_err_rel=err_prof, dpdz_num=dpdz, dpdz_exact=dpdz_exact,
               dpdz_err_pct=100 * (dpdz / dpdz_exact - 1), cells=int(t.ncell),
               max_azimuthal_velocity=float(np.abs(U[:, 1]).max()))
    print('pipe:', json.dumps(res, indent=1))
    clean_times(case)
    return res


# ----------------------------------------------------------------------------
def verify_cavity(Ra_target=1e5, n=80, iters=6000):
    case = os.path.join(VDIR, 'cavity_Ra%.0e' % Ra_target)
    if os.path.isdir(case):
        shutil.rmtree(case)
    T0, dT = 300.0, 4.0
    rho = 1e5 / (phcase.R_AIR * T0)
    mu = phcase.mu_suth(T0)
    kap = float(phpost.kappa_air(T0))
    nu, alpha = mu / rho, kap / (rho * phcase.CP_AIR)
    Pr = nu / alpha
    L = (Ra_target * nu * alpha / (9.81 * dT / T0)) ** (1.0 / 3.0)
    s = np.linspace(-1, 1, n + 1)
    x = 0.5 * L * (1 + np.tanh(1.6 * s) / math.tanh(1.6))
    xy, cells, bed = rect_mesh(x * 1e3, x * 1e3, dict(left='hot', right='cold', bottom='adiab', top='adiab'))
    topo_d = phmesh.build_wedge(xy, cells, bed, 5.0, case, OrderedDict([('hot', 'wall'), ('cold', 'wall'), ('adiab', 'wall')]),
                                planar=0.01)
    phmesh.save_topo(topo_d, os.path.join(case, 'mesh2d.npz'))
    t = phmesh.Topo(os.path.join(case, 'mesh2d.npz'))
    common_files(case, iters, closed=True)
    names = ('hot', 'cold', 'adiab')
    e = {k: 'type noSlip;' for k in names}
    _w(case, '0/U', 'volVectorField', 'dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (0 0 0);\n' + _bf(t, e, 'empty'))
    e = {k: 'type fixedFluxPressure;\nvalue uniform 1e5;' for k in names}
    _w(case, '0/p_rgh', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField uniform 1e5;\n' + _bf(t, e, 'empty'))
    e = {k: 'type calculated;\nvalue uniform 1e5;' for k in names}
    _w(case, '0/p', 'volScalarField', 'dimensions [1 -1 -2 0 0 0 0];\ninternalField uniform 1e5;\n' + _bf(t, e, 'empty'))
    e = dict(hot='type fixedValue;\nvalue uniform %.6f;' % (T0 + dT / 2), cold='type fixedValue;\nvalue uniform %.6f;' % (T0 - dT / 2),
             adiab='type zeroGradient;')
    _w(case, '0/T', 'volScalarField', 'dimensions [0 0 0 1 0 0 0];\ninternalField uniform %g;\n' % T0 + _bf(t, e, 'empty'))
    assert foam(['checkMesh'], case, 'log.checkMesh', append=False) == 0
    rc = foam(['buoyantSimpleFoam'], case, 'log.solver', append=False)
    assert rc == 0, 'cavity solver failed'
    td = phfoam.latest_time(case)
    T = phfoam.Field(os.path.join(case, td, 'T'))
    Tc = T.internal_array(t.ncell)
    depth = 0.01
    out = {}
    for nm in ('hot', 'cold'):
        sl = t.patch_slice(nm)
        own = t.owner[sl]
        Tw = T.patch(nm, n=sl.stop - sl.start)
        dn = np.abs(t.f_rc[sl] - t.c_r[own])               # planar: cell centre = polygon centroid
        q = phpost.kappa_air(Tw) * (Tw - Tc[own]) / dn      # W/m2 into the fluid
        Q = float(np.sum(q * t.f_len[sl]) * depth)
        out['Q_%s_python_W' % nm] = Q
        whf = phfoam.Field(os.path.join(case, td, 'wallHeatFlux')).patch(nm, n=sl.stop - sl.start)
        out['Q_%s_wallHeatFluxFO_W' % nm] = float(np.sum(whf * t.f_len[sl]) * depth)
    Nu = out['Q_hot_python_W'] / (depth * L) * L / (kap * dT)
    bench = {1e4: 2.243, 1e5: 4.519, 1e6: 8.800}[Ra_target]
    arr = phpost.parse_log(os.path.join(case, 'log.solver'))
    out.update(Ra=Ra_target, Pr=Pr, L_m=L, dT_K=dT, Nu_num=Nu, Nu_benchmark=bench, Nu_err_pct=100 * (Nu / bench - 1),
               hot_cold_imbalance_pct=100 * (out['Q_hot_python_W'] + out['Q_cold_python_W']) / out['Q_hot_python_W'],
               FO_vs_python_pct=100 * (out['Q_hot_wallHeatFluxFO_W'] / out['Q_hot_python_W'] - 1),
               cells=int(t.ncell), iterations=int(len(arr['time'])),
               residual_h_final=float(arr['h'][-1]), residual_p_final=float(arr['p_rgh'][-1]))
    print('cavity:', json.dumps(out, indent=1))
    clean_times(case)
    return out


# ----------------------------------------------------------------------------
def verify_recon():
    """potentialFoam on the baseline PanHalo mesh: rebuilt binary and stock binary vs. Python reconstruction."""
    case = os.path.join(VDIR, 'recon')
    if os.path.isdir(case):
        shutil.rmtree(case)
    p = phgeom.params()
    t = phmesh.make_mesh(p, case)
    common_files(case, 1)
    w = p['Q_Ls'] * 1e-3 / (math.pi * (p['R_cart'] * 1e-3) ** 2)
    e = {}
    for nm in t.patch_order:
        if nm in ('front', 'back'):
            continue
        if t.patches[nm][0] == 'wall':
            e[nm] = 'type noSlip;'
        elif nm == 'outlet':
            e[nm] = 'type fixedValue;\nvalue uniform (0 0 %.6g);' % w
        else:
            e[nm] = 'type zeroGradient;'
    out = {}
    for label, stock in (('rebuilt', False), ('stock_ubuntu', True)):
        if os.path.isdir(os.path.join(case, '0')):
            shutil.rmtree(os.path.join(case, '0'))
        _w(case, '0/U', 'volVectorField', 'dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (0 0 0);\n' + _bf(t, e, 'wedge'))
        if stock:
            env = dict(os.environ)
            env.update(WM_PROJECT='OpenFOAM', WM_PROJECT_DIR='/usr/share/openfoam', WM_PROJECT_VERSION='v1912')
            with open(os.path.join(case, 'log.potentialFoam.' + label), 'w') as fh:
                subprocess.run(['/usr/bin/potentialFoam', '-pName', 'pPot', '-writephi'], cwd=case, env=env, stdout=fh, stderr=subprocess.STDOUT)
        else:
            foam(['potentialFoam', '-pName', 'pPot', '-writephi'], case, 'log.potentialFoam.' + label, append=False)
        U = phfoam.Field(os.path.join(case, '0', 'U')).internal_array(t.ncell)
        phi = phfoam.Field(os.path.join(case, '0', 'phi'))
        # independent reconstruction: U = inv(sum n n |S|) . sum n phi   (lateral faces only carry flux)
        ph = np.zeros(t.n_lat)
        ph[:t.n_int] = phi.internal_array(t.n_int)
        for nm in t.patch_order:
            if nm not in ('front', 'back'):
                ph[t.patch_slice(nm)] = phi.patch(nm, n=t.patches[nm][2])
        Aw = t.f_area / t.full
        nrm = np.column_stack([t.f_nr, t.f_nz])
        Tm = np.zeros((t.ncell, 2, 2))
        rhs = np.zeros((t.ncell, 2))
        outer = nrm[:, :, None] * nrm[:, None, :] * Aw[:, None, None]
        np.add.at(Tm, t.owner, outer)
        np.add.at(Tm, t.neigh, outer[:t.n_int])
        np.add.at(rhs, t.owner, nrm * ph[:, None])
        np.add.at(rhs, t.neigh, nrm[:t.n_int] * ph[:t.n_int, None])
        # wedge faces add sin^2(2.5 deg) * 2 * area to the radial diagonal
        Tm[:, 0, 0] += 2.0 * t.c_area * math.sin(math.radians(2.5)) ** 2 / math.cos(math.radians(2.5))
        Upy = np.linalg.solve(Tm, rhs[:, :, None])[:, :, 0]
        out[label] = dict(max_abs_U_m_s=float(np.linalg.norm(U, axis=1).max()),
                          max_diff_radial=float(np.abs(U[:, 0] - Upy[:, 0]).max()),
                          max_diff_axial=float(np.abs(U[:, 2] - Upy[:, 1]).max()),
                          python_max_abs_U=float(np.linalg.norm(Upy, axis=1).max()))
    print('recon:', json.dumps(out, indent=1))
    shutil.rmtree(case)
    return out


# ----------------------------------------------------------------------------
def verify_radiation():
    out = {}
    tests = phrad.self_test(ds=3e-3, verbose=False)
    out['view_factors'] = [dict(case=n, numeric=a, exact=b) for (n, a, b) in tests]
    # grey exchange in a closed cylinder: floor (T1, e1), side (T2, e2), top (T3, e3)
    R, H = 0.12, 0.065
    el, grp = phrad._poly_rings([(0, 0), (R, 0), (R, H), (0, H)], 3e-3)
    F = phrad.enforce(phrad.view_factors(el), el.area)
    eps = np.where(grp == 0, 0.8, np.where(grp == 1, 0.3, 0.9))
    T = np.where(grp == 0, 503.15, np.where(grp == 1, 400.0, 340.0))
    num = phrad.radiosity(F, el.area, eps, T)
    Qn = [float(np.sum(num['q_abs'][grp == k] * el.area[grp == k])) for k in (0, 1, 2)]
    # exact 3-surface network with analytic view factors
    A = np.array([math.pi * R * R, 2 * math.pi * R * H, math.pi * R * R])
    F13 = phrad.F_disc_disc(R, R, H)
    F12 = 1 - F13
    F21 = A[0] * F12 / A[1]
    F22 = 1 - 2 * F21
    Fx = np.array([[0, F12, F13], [F21, F22, F21], [F13, F12, 0]])
    e3 = np.array([0.8, 0.3, 0.9])
    T3 = np.array([503.15, 400.0, 340.0])
    ex = phrad.radiosity(Fx, A, e3, T3)
    Qe = [float(ex['q_abs'][k] * A[k]) for k in range(3)]
    out['grey_cylinder'] = dict(Q_abs_numeric_W=Qn, Q_abs_exact_W=Qe,
                                max_err_pct=float(max(abs(a - b) / abs(b) for a, b in zip(Qn, Qe)) * 100),
                                note='numeric uses non-uniform radiosity along each wall, exact assumes uniform radiosity per wall')
    print('radiation:', json.dumps(out, indent=1))
    return out


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    os.makedirs(VDIR, exist_ok=True)
    jf = os.path.join(VDIR, 'verification.json')
    res = json.load(open(jf)) if os.path.exists(jf) else {}
    if what in ('all', 'recon'):
        res['recon'] = verify_recon()
    if what in ('all', 'pipe'):
        res['pipe'] = verify_pipe()
    if what in ('all', 'cavity'):
        res['cavity_1e5'] = verify_cavity(1e5)
        res['cavity_1e6'] = verify_cavity(1e6, n=100, iters=8000)
    if what in ('all', 'radiation'):
        res['radiation'] = verify_radiation()
    json.dump(res, open(jf, 'w'), indent=1, sort_keys=True)
