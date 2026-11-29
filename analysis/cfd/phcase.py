"""
PanHalo V2 - OpenFOAM (v1912) case writer for the axisymmetric dome-interior model.

Solver: buoyantSimpleFoam (steady) or buoyantPimpleFoam (transient), perfect-gas air,
k-omega SST with low-Re wall treatment, passive "fume" scalar via the scalarTransport
function object, surface-to-surface radiation supplied as a prescribed boundary
field qrExt (computed by phrad.py, see README).
"""
import math
import os

import numpy as np

import phfoam
import phgeom

R_AIR = 8314.47 / 28.96       # J/kgK
CP_AIR = 1010.0               # J/kgK
SUTH_AS, SUTH_TS = 1.4792e-06, 116.0
G = 9.81


def mu_suth(T):
    return SUTH_AS * math.sqrt(T) / (1.0 + SUTH_TS / T)


def rho_amb(p):
    return p['p_amb'] / (R_AIR * (p['T_amb'] + 273.15))


def mdot_out(p):
    """Exhaust mass flow (kg/s, full 360 deg)."""
    return rho_amb(p) * p['Q_Ls'] * 1e-3


def _w(case, rel, cls, body):
    path = os.path.join(case, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as fh:
        fh.write(phfoam.header(cls, os.path.dirname(rel), os.path.basename(rel)))
        fh.write(body)
        fh.write('\n// ************************************************************************* //\n')


def _bf(entries, topo):
    """entries: dict patch -> text block; adds wedge patches. Only patches present in the mesh are written."""
    out = ['boundaryField', '{']
    for name in topo.patch_order:
        if name in ('front', 'back'):
            out.append('    %s\n    {\n        type            wedge;\n    }' % name)
            continue
        if name not in entries:
            raise KeyError('no boundary condition for patch %s' % name)
        out.append('    %s\n    {\n%s\n    }' % (name, '\n'.join('        ' + l for l in entries[name].strip().split('\n'))))
    out.append('}')
    return '\n'.join(out)


ADIABATIC_RAD = ['glass_edge', 'hole_edge', 'seal', 'basket_ann', 'flange_tip', 'basket_out', 'band', 'cart_rim']
COUPLED = ['tray_top', 'tray_bottom', 'flange_top', 'flange_bottom']
WALLS = phgeom.WALL_PATCHES
INLETS = ['rim_inlet', 'airwash_inlet']
# final geometry: walls that are adiabatic and re-radiating (module parts), walls with a heat loss to the room
FINAL_ADIABATIC_RAD = ['nut', 'hub', 'cap', 'basket_out', 'band', 'tray', 'cart_wall']


def adiabatic_rad(p):
    return FINAL_ADIABATIC_RAD if phgeom.is_final(p) else ADIABATIC_RAD


def lossy_walls(p):
    """Walls with a heat loss U (W/m2K) to the room, plus radiation."""
    d = {'glass': U_ext(p)}
    if phgeom.is_final(p):
        d['rim_seal'] = p['U_rim']
    return d


def pressure_inlets(p):
    if phgeom.is_final(p):
        return ['makeup_inlet'] + (['rim_inlet'] if p['seep_mode'] == 'gap' else [])
    return INLETS


def flow_inlets(p):
    """Inlets with a prescribed inflow (final geometry, seated rim: fixed seepage)."""
    return ['rim_inlet'] if (phgeom.is_final(p) and p['seep_mode'] == 'fixed') else []


def U_ext(p):
    """Overall coefficient glass inner surface -> room (glass conduction + outside film), W/m2K."""
    return 1.0 / (1.0 / p['h_ext'] + p['t_glass'] * 1e-3 / p['k_glass'])


def rad_wall_bc(p, U, h_r, T_wall, rad_on=True):
    """Wall temperature BC with heat loss U (T_w - T_amb) to the room and surface radiation.

    The net absorbed radiative flux is linearised about the last wall temperature T*:
        q_abs(T_w) = q_abs(T*) - h_r (T_w - T*),   h_r = 4 eps sigma T*^3
    which fits OpenFOAM's externalWallHeatFluxTemperature in 'coefficient' mode with
        h = U + h_r (per face),  Ta = T_amb,  qr = qrExt = q_abs(T*) + h_r (T* - T_amb).
    At convergence (T_w = T*) this is exactly  q_conv,gas + q_abs = U (T_w - T_amb).
    h_r, T_wall: per-face arrays or None / scalar for the initial files.
    """
    import numpy as _np
    Ta = p['T_amb'] + 273.15
    val = ('uniform %.6g' % T_wall) if _np.isscalar(T_wall) else phfoam.fmt_list(T_wall).rstrip()
    if not rad_on:
        if U <= 0.0:
            return 'type            zeroGradient;'
        return ('type            externalWallHeatFluxTemperature;\nmode            coefficient;\n'
                'Ta              constant %.6g;\nh               uniform %.9g;\nkappaMethod     fluidThermo;\n'
                'value           %s;' % (Ta, U, val))
    if h_r is None:
        h_r = 4.0 * 0.5 * 5.670374419e-8 * 330.0 ** 3
    h = U + h_r
    hs = ('uniform %.9g' % h) if _np.isscalar(h) else phfoam.fmt_list(h).rstrip()
    return ('type            externalWallHeatFluxTemperature;\nmode            coefficient;\n'
            'Ta              constant %.6g;\nh               %s;\nkappaMethod     fluidThermo;\n'
            'qr              qrExt;\nqrRelaxation    1;\nrelaxation      1;\nvalue           %s;' % (Ta, hs, val))


def write_fields(p, case, topo, T_init=None, time_dir='0'):
    Ta = p['T_amb'] + 273.15
    Tf = p['T_floor'] + 273.15
    Tw = p['T_wall'] + 273.15
    Ti = (T_init if T_init is not None else p['T_amb'] + 35.0 + 273.15)
    ra = rho_amb(p)
    md = mdot_out(p)
    md_w = md / topo.full
    pres = [n for n in topo.patch_order if n not in ('front', 'back')]

    # ---------------- U
    e = {}
    PIN, FIN_ = pressure_inlets(p), flow_inlets(p)
    for n in pres:
        if n in WALLS:
            e[n] = 'type            noSlip;'
        elif n in PIN:
            e[n] = 'type            pressureInletOutletVelocity;\nvalue           uniform (0 0 0);'
        elif n in FIN_:
            e[n] = ('type            flowRateInletVelocity;\nmassFlowRate    constant %.9g;\n'
                    'rhoInlet        %.6g;\nvalue           uniform (0 0 0);' % (ra * p['seep_Ls'] * 1e-3 / topo.full, ra))
        elif n == 'outlet':
            ramp = p.get('ramp_iters', 0)
            if ramp:
                mf = 'table ((0 0) (%g %.9g) (1e9 %.9g))' % (ramp, -md_w, -md_w)
            else:
                mf = 'constant %.9g' % (-md_w)
            e[n] = ('type            flowRateInletVelocity;\nmassFlowRate    %s;\n'
                    'rhoInlet        %.6g;\nvalue           uniform (0 0 0);' % (mf, ra))
    _w(case, time_dir + '/U', 'volVectorField',
       'dimensions      [0 1 -1 0 0 0 0];\n\ninternalField   uniform (0 0 0);\n\n' + _bf(e, topo))

    # ---------------- p_rgh, p
    e = {}
    for n in pres:
        if n in PIN:
            sl = topo.patch_slice(n)
            p0 = p['p_amb'] - ra * G * topo.f_zc[sl]
            e[n] = ('type            prghTotalPressure;\np0              %s;\nvalue           uniform %.9g;'
                    % (phfoam.fmt_list(p0).rstrip(), p['p_amb']))
        else:
            e[n] = 'type            fixedFluxPressure;\nvalue           uniform %.9g;' % p['p_amb']
    _w(case, time_dir + '/p_rgh', 'volScalarField',
       'dimensions      [1 -1 -2 0 0 0 0];\n\ninternalField   uniform %.9g;\n\n' % p['p_amb'] + _bf(e, topo))
    e = {n: 'type            calculated;\nvalue           uniform %.9g;' % p['p_amb'] for n in pres}
    _w(case, time_dir + '/p', 'volScalarField',
       'dimensions      [1 -1 -2 0 0 0 0];\n\ninternalField   uniform %.9g;\n\n' % p['p_amb'] + _bf(e, topo))

    # ---------------- T
    e = {}
    rad_on = bool(p['radiation'])
    for n in pres:
        if n == 'pan_floor':
            e[n] = 'type            fixedValue;\nvalue           uniform %.6g;' % Tf
        elif n in ('pan_wall', 'pan_rim'):
            e[n] = 'type            fixedValue;\nvalue           uniform %.6g;' % Tw
        elif n in lossy_walls(p):
            e[n] = rad_wall_bc(p, lossy_walls(p)[n], None, Ti, rad_on)
        elif n in adiabatic_rad(p):
            e[n] = rad_wall_bc(p, 0.0, None, Ti, rad_on)
        elif n in COUPLED:
            e[n] = ('type            compressible::turbulentTemperatureRadCoupledMixed;\nTnbr            T;\n'
                    'kappaMethod     fluidThermo;\nqrNbr           %s;\nqr              %s;\n'
                    'value           uniform %.6g;' % ('qrExt' if rad_on else 'none', 'qrExt' if rad_on else 'none', Ti))
        elif n in PIN:
            # review check: optional make-up air temperature (exterior recirculation); default = room air
            Tin = (p['T_makeup'] + 273.15) if (n == 'makeup_inlet' and p.get('T_makeup') is not None) else Ta
            e[n] = 'type            inletOutlet;\ninletValue      uniform %.6g;\nvalue           uniform %.6g;' % (Tin, Tin)
        elif n in FIN_:
            e[n] = 'type            fixedValue;\nvalue           uniform %.6g;' % Ta
        elif n == 'outlet':
            e[n] = 'type            zeroGradient;'
    _w(case, time_dir + '/T', 'volScalarField',
       'dimensions      [0 0 0 1 0 0 0];\n\ninternalField   uniform %.6g;\n\n' % Ti + _bf(e, topo))

    # ---------------- turbulence
    k0, om0 = 1.0e-4, 50.0
    e = {}
    for n in pres:
        if n in WALLS:
            e[n] = 'type            kLowReWallFunction;\nvalue           uniform 1e-10;'
        elif n in PIN or n in FIN_:
            e[n] = 'type            turbulentIntensityKineticEnergyInlet;\nintensity       0.03;\nvalue           uniform %g;' % k0
        else:
            e[n] = 'type            zeroGradient;'
    _w(case, time_dir + '/k', 'volScalarField',
       'dimensions      [0 2 -2 0 0 0 0];\n\ninternalField   uniform %g;\n\n' % k0 + _bf(e, topo))
    e = {}
    for n in pres:
        if n in WALLS:
            e[n] = 'type            omegaWallFunction;\nvalue           uniform %g;' % om0
        elif n in PIN or n in FIN_:
            e[n] = ('type            turbulentMixingLengthFrequencyInlet;\nmixingLength    0.0005;\nk               k;\n'
                    'value           uniform %g;' % om0)
        else:
            e[n] = 'type            zeroGradient;'
    _w(case, time_dir + '/omega', 'volScalarField',
       'dimensions      [0 0 -1 0 0 0 0];\n\ninternalField   uniform %g;\n\n' % om0 + _bf(e, topo))
    e = {}
    for n in pres:
        if n in WALLS:
            e[n] = 'type            nutLowReWallFunction;\nvalue           uniform 0;'
        else:
            e[n] = 'type            calculated;\nvalue           uniform 0;'
    _w(case, time_dir + '/nut', 'volScalarField',
       'dimensions      [0 2 -1 0 0 0 0];\n\ninternalField   uniform 0;\n\n' + _bf(e, topo))
    e = {}
    for n in pres:
        if n in WALLS:
            e[n] = 'type            compressible::alphatWallFunction;\nPrt             0.85;\nvalue           uniform 0;'
        else:
            e[n] = 'type            calculated;\nvalue           uniform 0;'
    _w(case, time_dir + '/alphat', 'volScalarField',
       'dimensions      [1 -1 -1 0 0 0 0];\n\ninternalField   uniform 0;\n\n' + _bf(e, topo))

    # ---------------- fume scalar (fixed flux from the pan floor; s = 1 == fully mixed exhaust)
    A_floor = math.pi * (p['R_floor'] * 1e-3) ** 2
    J = md / A_floor                           # scalar flux so that mixed-out exhaust value is 1
    grad = J * p['Sc'] / mu_suth(Tf)
    e = {}
    for n in pres:
        if n == 'pan_floor':
            e[n] = 'type            fixedGradient;\ngradient        uniform %.9g;' % grad
        elif n in WALLS:
            e[n] = 'type            zeroGradient;'
        elif n in PIN:
            e[n] = 'type            inletOutlet;\ninletValue      uniform 0;\nvalue           uniform 0;'
        elif n in FIN_:
            e[n] = 'type            fixedValue;\nvalue           uniform 0;'
        else:
            e[n] = 'type            zeroGradient;'
    _w(case, time_dir + '/s', 'volScalarField',
       'dimensions      [0 0 0 0 0 0 0];\n\ninternalField   uniform 0;\n\n' + _bf(e, topo))

    write_qr(case, topo, None, time_dir)


def write_qr(case, topo, qr_by_patch, time_dir):
    """qr_by_patch: dict patch -> array of absorbed radiative flux (W/m2, +ve into the wall)."""
    pres = [n for n in topo.patch_order if n not in ('front', 'back')]
    e = {}
    for n in pres:
        if qr_by_patch is not None and n in qr_by_patch:
            e[n] = 'type            calculated;\nvalue           %s;' % phfoam.fmt_list(qr_by_patch[n]).rstrip()
        else:
            e[n] = 'type            calculated;\nvalue           uniform 0;'
    body = 'dimensions      [1 0 -3 0 0 0 0];\n\ninternalField   uniform 0;\n\n' + _bf(e, topo)
    _w(case, time_dir + '/qrExt', 'volScalarField', body)
    # master copy: qrExt is loaded by the readFields function object and is not written by the
    # solver, so run_case.py copies this file into every time directory it restarts from
    _w(case, 'qrExt.master', 'volScalarField', body)


def write_constant(p, case):
    _w(case, 'constant/thermophysicalProperties', 'dictionary', """thermoType
{
    type            heRhoThermo;
    mixture         pureMixture;
    transport       sutherland;
    thermo          hConst;
    equationOfState perfectGas;
    specie          specie;
    energy          sensibleEnthalpy;
}

pRef            %.9g;

mixture
{
    specie          { molWeight 28.96; }
    thermodynamics  { Cp %.6g; Hf 0; }
    transport       { As %.6g; Ts %.6g; }
}
""" % (p['p_amb'], CP_AIR, SUTH_AS, SUTH_TS))
    lam = bool(p.get('laminar', False))
    if lam:
        _w(case, 'constant/turbulenceProperties', 'dictionary', 'simulationType  laminar;\n')
    else:
        _w(case, 'constant/turbulenceProperties', 'dictionary', """simulationType  RAS;

RAS
{
    RASModel        kOmegaSST;
    turbulence      on;
    printCoeffs     on;
}
""")
    _w(case, 'constant/g', 'uniformDimensionedVectorField',
       'dimensions      [0 1 -2 0 0 0 0];\nvalue           (0 0 -%.6g);\n' % G)
    _w(case, 'constant/radiationProperties', 'dictionary', 'radiation       off;\nradiationModel  none;\n')
    if phgeom.is_final(p):
        write_fvoptions(p, case)


def write_fvoptions(p, case):
    """Porous zones of the final geometry (explicitPorositySource, DarcyForchheimer):
    pack  : radial pleat pack, Darcy d (1/m2) radial = azimuthal (axisymmetric tensor), axial x pack_axial;
    entry : lumped entry loss of the make-up path (puck foot gap, under-deck channel, turn into the
            annulus, slot posts) as a Forchheimer term f = K / L on the annulus velocity."""
    dp = p['pack_d']
    fK = p['entry_K'] / (p['entry_L'] * 1e-3)
    blk = []
    for nm, dd, ff in (('pack', (dp, dp, dp * p['pack_axial']), (0, 0, 0)), ('entry', (0, 0, 0), (fK, fK, fK))):
        blk.append("""%s
{
    type            explicitPorositySource;
    active          yes;
    explicitPorositySourceCoeffs
    {
        selectionMode   cellZone;
        cellZone        %s;
        type            DarcyForchheimer;
        d               (%.9g %.9g %.9g);
        f               (%.9g %.9g %.9g);
        coordinateSystem
        {
            origin  (0 0 0);
            e1      (1 0 0);
            e2      (0 1 0);
        }
    }
}
""" % ((nm + 'Porosity', nm) + tuple(dd) + tuple(ff)))
    _w(case, 'constant/fvOptions', 'dictionary', '\n'.join(blk))


def monitors(topo):
    blk = []

    def sfv(name, patch, op, fields, weight=None):
        s = ['    %s' % name, '    {', '        type            surfaceFieldValue;',
             '        libs            (fieldFunctionObjects);', '        regionType      patch;',
             '        name            %s;' % patch, '        operation       %s;' % op]
        if weight:
            s.append('        weightField     %s;' % weight)
        s += ['        fields          (%s);' % ' '.join(fields), '        writeFields     false;',
              '        log             false;', '        executeControl  timeStep;', '        executeInterval 5;',
              '        writeControl    timeStep;', '        writeInterval   5;', '    }']
        blk.append('\n'.join(s))

    sfv('mon_outlet', 'outlet', 'weightedAverage', ['T', 's'], 'phi')
    sfv('mon_outlet_p', 'outlet', 'areaAverage', ['p_rgh'])
    sfv('mon_glass', 'glass', 'areaAverage', ['T', 's', 'p_rgh'])
    sfv('mon_rim_phi', 'rim_inlet', 'sum', ['phi'])
    if topo.has('airwash_inlet'):
        sfv('mon_aw_phi', 'airwash_inlet', 'sum', ['phi'])
    if topo.has('makeup_inlet'):
        sfv('mon_aw_phi', 'makeup_inlet', 'sum', ['phi'])
    sfv('mon_tray', 'tray' if topo.has('tray') else 'tray_bottom', 'areaAverage', ['T'])
    return '\n'.join(blk)


def write_system(p, case, topo, end_time, write_interval=None, transient=None, start_avg=None):
    """Write system/controlDict, fvSchemes, fvSolution.

    transient : None  -> steady SIMPLE (buoyantSimpleFoam), end_time in iterations
                dict  -> buoyantPimpleFoam; keys dt, maxCo, maxDeltaT, nOuter, nCorr; end_time in seconds
    start_avg : iteration / time from which fieldAverage accumulates means (None = no averaging)
    """
    lam = bool(p.get('laminar', False))
    steady = transient is None
    aD = 1.0 / p['Sc']
    aDt = 1.0 / p['Sct']
    avg = start_avg is not None
    fo = ["""    readQr
    {
        type            readFields;
        libs            (fieldFunctionObjects);
        fields          (qrExt);
        readOnStart     true;
        executeControl  none;
        writeControl    none;
    }
    fume
    {
        type            scalarTransport;
        libs            (solverFunctionObjects);
        field           s;
        rho             rho;
        phi             phi;
        alphaD          %.6g;
        alphaDt         %.6g;
        nCorr           0;
        resetOnStartUp  false;
        schemesField    s;
        log             false;
        executeControl  timeStep;
        executeInterval 1;
        writeControl    writeTime;
    }
    wallHeatFlux
    {
        type            wallHeatFlux;
        libs            (fieldFunctionObjects);
        log             false;
        executeControl  %s;
        writeControl    writeTime;
    }
""" % (aD, aDt, 'timeStep' if avg else 'writeTime')]
    if not lam:
        fo.append("""    yPlus
    {
        type            yPlus;
        libs            (fieldFunctionObjects);
        log             false;
        executeControl  writeTime;
        writeControl    writeTime;
    }
""")
    fo.append(monitors(topo))
    if avg:
        flds = ['U', 'T', 'p', 'p_rgh', 's', 'phi', 'wallHeatFlux'] + ([] if lam else ['nut'])
        fo.append("""
    fieldAverage1
    {
        type            fieldAverage;
        libs            (fieldFunctionObjects);
        timeStart       %.9g;
        executeControl  timeStep;
        executeInterval 1;
        writeControl    writeTime;
        restartOnRestart false;
        restartOnOutput false;
        fields
        (
%s
        );
    }
""" % (start_avg, '\n'.join('            %s { mean on; prime2Mean %s; base time; }' % (f, 'on' if f == 'T' else 'off') for f in flds)))
    functions = 'functions\n{\n' + '\n'.join(fo) + '\n}\n'
    if steady:
        # OpenFOAM only writes the last step if it is a multiple of writeInterval, so stages are
        # multiples of 50 iterations and only the most recent write is kept.
        wi = write_interval or 50
        assert end_time % wi == 0, 'stage end must be a multiple of the write interval'
        ctrl = """application     buoyantSimpleFoam;
startFrom       latestTime;
startTime       0;
stopAt          endTime;
endTime         %d;
deltaT          1;
writeControl    timeStep;
writeInterval   %d;
purgeWrite      1;
writeFormat     ascii;
writePrecision  10;
writeCompression off;
timeFormat      general;
timePrecision   8;
runTimeModifiable false;

""" % (end_time, wi)
    else:
        ctrl = """application     buoyantPimpleFoam;
startFrom       latestTime;
startTime       0;
stopAt          endTime;
endTime         %.9g;
deltaT          %.6g;
writeControl    adjustableRunTime;
writeInterval   %.9g;
purgeWrite      1;
writeFormat     ascii;
writePrecision  10;
writeCompression off;
timeFormat      general;
timePrecision   10;
runTimeModifiable false;
adjustTimeStep  yes;
maxCo           %.6g;
maxDeltaT       %.6g;

""" % (end_time, transient.get('dt', 1e-4), write_interval or 0.5, transient.get('maxCo', 5.0), transient.get('maxDeltaT', 2e-3))
    _w(case, 'system/controlDict', 'dictionary', ctrl + functions)

    bnd = 'bounded ' if steady else ''
    hi = bool(p.get('second_order', True))
    cU = 'linearUpwind limited' if hi else 'upwind'
    # Review fix (see README "Review log"): h and the fume scalar s use linearUpwind, which OpenFOAM
    # implements as an implicit upwind matrix plus an explicit (conservative) face correction.  The
    # previous limitedLinear matrices are not diagonally dominant at high cell Peclet number;
    # fvMatrix::relax() (called even with factor 1) then inflates the diagonal and adds a deferred
    # source (D - D0)*psi_old, so the iterates stagnated away from the discrete solution and the
    # energy and scalar balances stayed open by up to 18 % / 22 %.
    cS = 'linearUpwind limited' if hi else 'upwind'
    cT = 'limitedLinear 1' if hi else 'upwind'          # k, omega (turbulence), unchanged
    cK = 'linear' if hi else 'upwind'
    _w(case, 'system/fvSchemes', 'dictionary', """ddtSchemes
{
    default         %s;
}

gradSchemes
{
    default         Gauss linear;
    limited         cellLimited Gauss linear 1;
    grad(U)         $limited;
    grad(h)         $limited;
    grad(k)         $limited;
    grad(omega)     $limited;
    grad(s)         $limited;
}

divSchemes
{
    default         none;
    div(phi,U)      %sGauss %s;
    div(phi,h)      %sGauss %s;
    div(phi,K)      %sGauss %s;
    div(phi,k)      %sGauss %s;
    div(phi,omega)  %sGauss %s;
    div(phi,s)      %sGauss %s;
    div(((rho*nuEff)*dev2(T(grad(U))))) Gauss linear;
}

laplacianSchemes
{
    default         Gauss linear corrected;
}

interpolationSchemes
{
    default         linear;
}

snGradSchemes
{
    default         corrected;
}

wallDist
{
    method          meshWave;
}
""" % ('steadyState' if steady else 'Euler', bnd, cU, bnd, cS, bnd, cK, bnd, cT, bnd, cT, bnd, cS))

    rx = p.get('relax', {})
    # Review fix: h and s are no longer under-relaxed (factor 1): with the diagonally dominant
    # linearUpwind matrix relax(1) is a no-op, so every iteration solves the exact discrete energy
    # and scalar equations for the current flow and both global balances close.
    rU, rh, rp, rt, rrho = rx.get('U', 0.5), rx.get('h', 1.0), rx.get('p_rgh', 0.5), rx.get('turb', 0.6), rx.get('rho', 0.3)
    rs = rx.get('s', 1.0)
    if steady:
        algo = """SIMPLE
{
    nNonOrthogonalCorrectors 1;
    momentumPredictor yes;
    consistent      no;
}

relaxationFactors
{
    fields
    {
        p_rgh           %g;
        rho             %g;
    }
    equations
    {
        U               %g;
        h               %g;
        "(k|omega)"     %g;
        s               %g;
    }
}
""" % (rp, rrho, rU, rh, rt, rs)
    else:
        nO = int(transient.get('nOuter', 1))
        if nO > 1:
            rel = """relaxationFactors
{
    fields
    {
        p_rgh           0.7;
        p_rghFinal      1;
    }
    equations
    {
        "(U|h|k|omega)"      0.8;
        "(U|h|k|omega)Final" 1;
    }
}
"""
        else:
            rel = """relaxationFactors
{
    equations
    {
        "(U|h|k|omega).*"    1;
    }
}
"""
        algo = """PIMPLE
{
    momentumPredictor yes;
    nOuterCorrectors %d;
    nCorrectors     %d;
    nNonOrthogonalCorrectors 1;
}

%s""" % (nO, int(transient.get('nCorr', 2)), rel)
    _w(case, 'system/fvSolution', 'dictionary', """solvers
{
    "rho.*"
    {
        solver          diagonal;
    }
    p_rgh
    {
        // p_rgh is an absolute pressure (~1e5 Pa) carrying variations of ~1e-2..10 Pa, so the
        // normalised residual has a round-off floor; maxIter stops the solver idling there.
        solver          GAMG;
        smoother        DICGaussSeidel;
        tolerance       1e-9;
        relTol          0.01;
        maxIter         40;
    }
    p_rghFinal
    {
        $p_rgh;
        relTol          0.001;
        maxIter         40;
    }
    "(U|h|k|omega|s)"
    {
        solver          PBiCGStab;
        preconditioner  DILU;
        tolerance       1e-10;
        relTol          0.05;
    }
    "(U|h|k|omega|s)Final"
    {
        solver          PBiCGStab;
        preconditioner  DILU;
        tolerance       1e-10;
        relTol          0.001;
    }
}

%s""" % algo)


def set_end_time(case, end_time, write_interval=None):
    """Patch endTime / writeInterval in an existing controlDict."""
    import re
    path = os.path.join(case, 'system', 'controlDict')
    with open(path) as fh:
        txt = fh.read()
    txt = re.sub(r'endTime\s+[\d\.eE+-]+;', 'endTime         %.9g;' % end_time, txt, count=1)
    if write_interval is not None:
        txt = re.sub(r'writeInterval\s+[\d\.eE+-]+;', 'writeInterval   %.9g;' % write_interval, txt, count=1)
    with open(path, 'w') as fh:
        fh.write(txt)
