"""Concept C: every number the text relies on (areas, height, masses, glass and cap loads, heat, fire, counts, cost).
Calculated or estimated, nothing measured. Run: python3 concept_C_checks.py"""
import math, sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from shapely.geometry import Point
from shapely.prepared import prep
import concept_C_geom as G
sys.path.insert(0, '/home/user/panhalo/proto/docs')
pi = math.pi


def h(t):
    print('\n== ' + t)


# ------------------------------------------------------------------------------------------------ 1 areas
h('1 FLOW AREAS (cm2)')
rin, rout = G.ANN_IN, G.ANN_OUT
gross = pi * (rout**2 - rin**2) / 100
net = gross - G.GUSSETS * G.GUSSET_T * (rout - rin) / 100
gap_z = 0.3 - G.sph(61.5)
print(f'shadow gap at r 61.5: {gap_z:.2f} vertical, {2*pi*61.5*gap_z*math.cos(math.asin(61.5/172))/100:.2f} (square to the glass)')
for r in (44.0, 48.0, 52.0):
    top = np.interp(r, [43.3, 44.3, 47.2, 51.0, 54.5], [3.25, 3.7, 3.7, 2.0, .75])
    a = (2 * pi * r - G.GUSSETS * G.GUSSET_T) * (G.DECK_Z - top) / 100
    if r == 52.0:
        a -= 3 * 7.0 * 0.0 / 100
    print(f'under the deck at r {r:.0f}: {a:.1f}')
print(f'hub ring r {rin} to {rout}: {gross:.2f} gross, {net:.2f} net of {G.GUSSETS} gussets')
slot42 = 2 * pi * 46 * (G.sph(46.0, -3) - 1.5 - G.cone(46.0)) * math.cos(math.radians(15)) / 100 if hasattr(G, 'cone') else 0
print(f'slot over the cap at r 46 (under the gasket leg): {slot42:.1f};  at r 62: {2*pi*62*(G.sph(62,-3)-G.cone(62))*math.cos(math.radians(14))/100:.1f}')
noz = (2 * pi * G.NOZ_R - G.NOZ_RIBS * G.NOZ_RIB_W) * G.NOZ_GAP / 100
print(f'nozzle at r {G.NOZ_R}: {noz:.2f} net of {G.NOZ_RIBS} ribs; at 4.0 L/s total (3.9 through it) {3.9e-3/(noz*1e-4):.2f} m/s')
for d in (-.2, .2):
    print(f'   gap {G.NOZ_GAP+d:.1f}: {noz*(G.NOZ_GAP+d)/G.NOZ_GAP:.2f} cm2, {3.9e-3/(noz*1e-4)*G.NOZ_GAP/(G.NOZ_GAP+d):.2f} m/s')
sw, sl, n = 3.0, 9.4, 49
a1 = sw * sl - (sw**2 - pi * sw**2 / 4)
print(f'basket cone: {n} slots {sw} x {sl}: {n*a1/100:.2f}; web at r 41.8 {2*pi*41.8/n-sw:.2f} mm')
pk = 68.9 / 69.0
print(f'mesh disc under the pleats: {pi*68.9**2/100:.0f} (r4 sleeve 26); pleat field x{pk**2:.3f} -> {881*pk**2:.0f} of 881 cm2')
print(f'carbon face {pi*31.95**2/100:.1f};  clean way into the chimney at r 34: {2*pi*34*(21.2-15.0)/100:.1f} (flow study 13.5)')
gr = pi * 32.4**2 - sum(pi * ((r + 1.2)**2 - r**2) for r in (6.2, 12.8, 19.4, 26.0)) - pi * 1.2**2 - 8 * 1.2 * (32.4 - 1.2 - 4 * 1.2)
print(f'inlet grille: {gr/100:.1f} (r4 guard 23.1); widest opening 5.4 mm')
seam = (2 * pi * G.SEAM_RI - G.VANES * G.VANE_T) * G.SEAM_W / 100
print(f'exhaust seam at r {G.SEAM_RI}: {seam:.2f} net of {G.VANES} vanes of {G.VANE_T}; width {G.SEAM_W} (r4 3.92); height on the face {G.dz:.2f} (r4 4.53)')
print(f'vane pitch at r 57.5: {2*pi*57.5/G.VANES:.1f} mm; wheel tip to vane {G.SEAM_RI-40:.1f} mm')

# ------------------------------------------------------------------------------------------------ 2 height
h('2 HEIGHT')
print(f'head top z {G.Z_TOP:.1f} -> {G.Z_TOP-G.SEAT:.1f} mm above the pan rim (limit 133)')
up = [('body: skin to board ledge, printed', .3), ('base: foot to post face, printed', .3), ('light ring and disc', .15), ('board', .1)]
s = sum(v for _, v in up)
for nm, lid in (('design glass 3.0-3.2', 3.5), ('worst glass allowed 4.2', 4.226)):
    print(f'worst case with {nm}: +{lid} lower lid [r4 file] +{s:.2f} upper = {G.Z_TOP-G.SEAT+lid+s:.2f}')
print(f'finger gap {G.HEAD_Z0-27.0:.1f} at the neck, {G.HEAD_Z0-26.85:.1f} further out; overhang {G.HEAD_R-G.NECK_R:.1f} (r4 9.8 / 4.8)')
print(f'room for the pack to swell: {G.FOAM+G.TAPE-0.5:.2f} mm (foam and tape pressed to 0.5) with an {G.PACK_T} mm pack (15 % = {0.15*G.PACK_T:.2f})')

# ------------------------------------------------------------------------------------------------ 3 masses
h('3 MASS (g)')
v = {k: G.vol(p) for k, p in G.parts.items()}
mass = [('glass (r4 file)', 528.0), ('rim, solid cast silicone 1.15', v['rim'] * 1.15), ('hole gasket', v['gasket'] * 1.2),
        ('base, PA12 1.01 (+6 cm3 gussets, grille, posts)', (v['base'] + 6) * 1.01), ('cap, PA12 (+1 threads, ribs)', (v['cap'] + 1) * 1.01),
        ('ring seal', v['ring seal'] * .6), ('basket, 316L 1.2 mm, less slots', (v['basket'] - n * a1 / 100 * .12) * 7.95),
        ('mesh disc 304, 60 mesh', pi * 7.27**2 * .044), ('cartridge: frame, pleats, carbon', (v['frame'] + 1.5) * 1.01 + 11 + 14),
        ('body, PA12 (+4 vanes, posts, hooks)', (v['body'] + 4) * 1.01), ('motor with leads', 16.6), ('wheel', (v['wheel'] + 3.6) * 1.01),
        ('screws', 4.0), ('temperature bead', 1.0), ('battery (40 est.)', 40.0), ('foam', v['foam'] * .3), ('board', 17.0),
        ('light ring with button', 4.5), ('top disc 6061', v['disc'] * 2.7), ('gap pad', 1.6)]
tot = 0
for nm, m in mass:
    tot += m
    print(f'  {nm:48s} {m:6.1f}')
print(f'  TOTAL prototype {tot:.0f} g (r4 1,456);  product with a 71 g drawn basket and a 120 g cored rim: {tot - mass[6][1] - mass[1][1] + 71 + 120:.0f} g')
hang = tot - sum(m for nm, m in mass if nm.split(',')[0].split(' ')[0] in ('body', 'motor', 'wheel', 'battery', 'foam', 'board', 'light', 'top', 'gap', 'screws'))
print(f'  hanging below the three drum screws: {hang:.0f} g; x 3 shock = {hang*3*9.81/1000:.0f} N')


# ------------------------------------------------------------------------------------------------ 4 axisymmetric FE on a pixel mesh
def axi(poly, E, nu, hh, fix, load, stiff=None):
    """4-node axisymmetric elements, side hh. fix(r,z)->(bool r, bool z); load(r,z)->weight, total 1 N down (-z) spread by weight.
    stiff: a second polygon meshed together with the first, 1,000 times stiffer (the glass in its silicone rim)."""
    ps = prep(stiff) if stiff is not None else None
    pp = prep(poly if stiff is None else poly.union(stiff).buffer(.03))
    r0, z0, r1, z1 = (poly if stiff is None else poly.union(stiff)).bounds
    r0 = math.floor(r0 / hh) * hh
    z0 = math.floor(z0 / hh) * hh
    nr, nz = int(math.ceil((r1 - r0) / hh)), int(math.ceil((z1 - z0) / hh))
    ids, els, fac = {}, [], []
    for i in range(nr):
        for j in range(nz):
            if pp.contains(Point(r0 + (i + .5) * hh, z0 + (j + .5) * hh)):
                q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                els.append([ids.setdefault(k, len(ids)) for k in q])
                fac.append(1000. if ps is not None and ps.contains(Point(r0 + (i + .5) * hh, z0 + (j + .5) * hh)) else 1.)
    xy = np.zeros((len(ids), 2))
    for (i, j), k in ids.items():
        xy[k] = (r0 + i * hh, z0 + j * hh)
    c = E / ((1 + nu) * (1 - 2 * nu))
    D = c * np.array([[1 - nu, nu, nu, 0], [nu, 1 - nu, nu, 0], [nu, nu, 1 - nu, 0], [0, 0, 0, (1 - 2 * nu) / 2]])
    g = 1 / math.sqrt(3)
    I, J, V = [], [], []

    def Bm(xi, et, rc):
        N = .25 * np.array([(1 - xi) * (1 - et), (1 + xi) * (1 - et), (1 + xi) * (1 + et), (1 - xi) * (1 + et)])
        dr = .25 * np.array([-(1 - et), (1 - et), (1 + et), -(1 + et)]) * 2 / hh
        dzz = .25 * np.array([-(1 - xi), -(1 + xi), (1 + xi), (1 - xi)]) * 2 / hh
        r = rc + xi * hh / 2
        B = np.zeros((4, 8))
        B[0, 0::2] = dr; B[1, 1::2] = dzz; B[2, 0::2] = N / r; B[3, 0::2] = dzz; B[3, 1::2] = dr
        return B, r
    for e, fe in zip(els, fac):
        rc = xy[e][:, 0].mean()
        K = np.zeros((8, 8))
        for a in (-g, g):
            for b in (-g, g):
                B, r = Bm(a, b, rc)
                Bs = B.copy()
                B0, _ = Bm(0, 0, rc)
                Bs[3] = B0[3]                       # reduced shear: no locking in bending
                K += fe * Bs.T @ D @ Bs * 2 * pi * r * hh * hh / 4
        d = np.array([[2 * k, 2 * k + 1] for k in e]).ravel()
        I += np.repeat(d, 8).tolist(); J += np.tile(d, 8).tolist(); V += K.ravel().tolist()
    N = 2 * len(ids)
    K = sp.csr_matrix((V, (I, J)), (N, N))
    w = np.array([load(*p) for p in xy])
    f = np.zeros(N)
    f[1::2] = -w / abs(w[w > 0].sum())
    if (w < 0).any():
        f[1::2] = np.where(w > 0, -w / w[w > 0].sum(), -w / abs(w[w < 0].sum()))
    fr = np.array([fix(*p) for p in xy])
    free = np.ones(N, bool)
    free[0::2] &= ~fr[:, 0]; free[1::2] &= ~fr[:, 1]
    u = np.zeros(N)
    u[free] = spl.spsolve(K[free][:, free], f[free])
    smax = 0
    where = None
    for e in els:
        rc = xy[e][:, 0].mean()
        B, _ = Bm(0, 0, rc)
        d = np.array([[2 * k, 2 * k + 1] for k in e]).ravel()
        sg = D @ B @ u[d]
        m = max(abs(sg[0]), abs(sg[1]), abs(sg[2]))
        if m > smax:
            smax, where = m, (rc, xy[e][:, 1].mean())
    return u, smax, where, xy


h('4 CLAMP: cap, glass, rim (axisymmetric finite elements, 1 N unit load, scaled)')
Fc = 45.0
cap = G.parts['cap']
E70 = 700.0
u, s1, w1, xy = axi(cap, E70, .4, .45, lambda r, z: (False, r > 34.3 and -1.5 < z < 7.2 and r < 34.9), lambda r, z: 1.0 if (74.8 < r < 76.1 and z > -17.5) else 0.0)
tip = u[1::2][(xy[:, 0] > 74.8) & (xy[:, 1] > -17.5)].mean()
print(f'cap, PA12 at 70 C (E {E70:.0f} MPa, est.): lip moves {abs(tip)*Fc:.2f} mm at {Fc:.0f} N clamp; largest stress {s1*Fc:.1f} MPa at r {w1[0]:.0f}, z {w1[1]:.0f}')
gl = G.parts['glass']
u, s2, w2, xy = axi(gl, 70000., .22, .5, lambda r, z: (False, z < -67.6 and r > 137), lambda r, z: (1.0 if (r < 54.2 and abs(math.hypot(r, z - G.ZC) - 172) < .45) else (-1.0 if (73.0 < r < 75.8 and abs(math.hypot(r, z - G.ZC) - 169) < .45) else 0.0)))
print(f'glass: {s2*Fc:.2f} MPa at {Fc:.0f} N, {s2*300:.1f} MPa at 300 N (at r {w2[0]:.0f}); tempered glass carries about 60 (est., r4 files: 90-120 built-in compression)')
rim = G.parts['rim']
foot = G.parts['glass'].intersection(__import__('shapely').geometry.box(120, -70, 142, -50))
for sr, nm in ((158.0, '12.5 in pan'), (128.0, '10 in pan')):
    u, s3, w3, xy = axi(rim, 3.2, .48, .5, lambda r, z, sr=sr: (False, abs(r - sr) < 1.0 and abs(z + 73) < .3), lambda r, z: 1.0 if (r < 129.5 and z > -54) else 0.0, foot)
    q = u[1::2][(xy[:, 0] < 129.5) & (xy[:, 1] > -54)].mean()
    print(f'rim on a {nm}: glass sinks {abs(q)*tot/1000*9.81:.2f} mm under the lid\'s own weight, {abs(q)*30:.1f} mm with 30 N of hand push (silicone 60 A, E 3.2 MPa est.)')
lam = math.atan(9.0 / (2 * pi * 35.1))
for mu_t, mu_g, nm in ((.25, .25, 'dry'), (.1, .1, 'greasy')):
    k = .0351 * math.tan(lam + math.atan(mu_t)) + mu_g * .0745
    print(f'thread lead 9, {nm}: {Fc:.0f} N clamp needs {Fc*k:.1f} N m by hand; 5 N m gives {5/k:.0f} N (glass {s2*5/k:.0f} MPa)')
print(f'ratchet step 10 deg = {9/36:.2f} mm of travel; self-locking: lead angle {math.degrees(lam):.1f} deg, friction angle at mu 0.1 {math.degrees(math.atan(.1)):.1f}')
print(f'dome error: thread travel 4.5 mm (180 deg) covers glass 2.8 to 4.2 (1.4) and shape +-0.5')

# ------------------------------------------------------------------------------------------------ 5 heat
h('5 HEAT: battery pocket with ONE board under the metal top disc (steady state; same outside coefficients as r4)')
import P1_r2_checks as C
HR = C.E.H_R


def pocket(sp_, k=1, disc=True, foam_under=1.5e-3, bigpad=True, qcut=0.0):
    """foam_under: silicone foam between pack and head floor (m); 0 = foam above the pack instead."""
    op = C.op_point(sp_)
    tt, ts_, tu = C.air_ind(sp_)
    tw = C.head_deriv(sp_, C.BASE, 1, .25)[1]['t_wall']
    ho = [x * (1.0, 1.0, .7)[k] for x in C.H_OUT_IND]
    A_top = pi * .0384**2 + (0 if not disc else pi * (.041**2 - .0384**2))
    A_side = 2 * pi * .041 * .0128
    A_un = pi * (.041**2 - .027**2)
    # motor on the nylon body: no hat
    g_mg = C.GS['g_mg'][k] + .010
    Tm = op['t_gas'] + op['q_motor'] / g_mg
    # nodes: T top disc + board, N pack, S shell
    gT = ho[0] * A_top; gTr = HR * .85 * A_top
    if not disc:                                             # plastic cap: board to outside through an air gap and nylon
        rs = 1 / (1 / (1.7e-3 / .028 + 1e-9) * 0 + (.028 / 1.7e-3 + 5.5) * A_top)
        ro = .0015 / .25 / A_top
        x = 1 / (gT + gTr) + rs + ro
        f = (1 / x) / (gT + gTr)
        gT *= f; gTr *= f
    Ap = 62e-3 * 38.5e-3
    gNT = (.06 / 1.8e-3 if not foam_under else 1 / (.3e-3 / .06 + 1e-3 / .3)) * Ap   # pack to board: 0.3 soft tape, board 1.0
    rf = foam_under / .06
    g_out = 1 / (1.5e-3 / .25 + .1e-3 / .028 + rf) * 6.8e-4  # pack to the floor outside the neck
    g_neck = (1 / (1 / 9.2 + rf) * 9.1 + 1 / (1 / 8.3 + rf) * 8.0) * 1e-4   # pack to the neck cavity: open 9.1 cm2, floor 8.0 cm2
    gTS = .06
    g_lead = 390 * 3 * .2e-6 / .06
    gSs, gSu = ho[1] * A_side, ho[2] * A_un
    gSroom = HR * .6 * A_side
    gSw = HR * .3 * A_side + HR * .85 * .85 * A_un + .3 * C.A_WALL / .012
    q_top = op['q_board'] + op['q_head'] - op['q_cell'] - .04
    q_n = op['q_cell'] + .04                                 # cell and its protection board
    # board to disc: bigpad = soft C-shaped pad, 25 cm2, k 3, 1.0 mm mean; else one 25 x 25 pad on the power chips. Second term: spreading in the board (est.)
    gBT = 1 / (1 / (3 * 25e-4 / 1.0e-3) + .35) if bigpad else 1 / (1 / (3 * 6.25e-4 / 1.0e-3 + .028 / 1.7e-3 * 38e-4) + .9)
    q_top -= qcut
    gBS = .02                                                # board edge on the nylon ledge
    # nodes: disc D, pack N, shell S, board B
    A = np.array([[gT + gTr + gBT + gTS, 0, -gTS, -gBT],
                  [0, gNT + g_out + g_neck, -g_out, -gNT],
                  [-gTS, -g_out, gTS + g_out + gBS + gSs + gSu + gSroom + gSw, -gBS],
                  [-gBT, -gNT, -gBS, gBT + gNT + gBS + g_lead]])
    Tcav = .5 * (Tm + tw)
    b = np.array([gT * tt + gTr * 25, q_n + g_neck * Tcav, gSs * ts_ + gSu * tu + gSroom * 25 + gSw * tw, q_top + g_lead * Tm])
    T = np.linalg.solve(A, b)
    return T, Tm, q_top, op


r4 = {}
for s_ in ('Low', 'Medium', 'High'):
    r4[s_] = C.head_model(s_, C.BASE)['N']
    a, tm, q, op = pocket(s_)
    b, _, _, _ = pocket(s_, 2)
    c, _, _, _ = pocket(s_, 1, False)
    f0 = pocket(s_, 1, True, 0)[0]
    sp1 = pocket(s_, 1, True, 1.5e-3, False)[0]
    cut = {'Low': .30, 'Medium': .40, 'High': .70}[s_]
    two = [pocket(s_, kk, True, 1.5e-3, True, cut)[0][1] for kk in (1, 2)]
    print(f'{s_:6s}: heat into the board {q:.2f} W; pack {a[1]:.1f} C (pessimistic {b[1]:.1f}); top disc {a[0]:.1f} ({b[0]:.1f}); shell {a[2]:.1f}; motor {tm:.0f} (pess. {pocket(s_,2)[1]:.0f}) | r4 model pack {r4[s_]:.1f} | board {a[3]:.1f} | same with a plastic cap: pack {c[1]:.1f}, board {c[3]:.0f} | foam above the pack {f0[1]:.1f} | small pad {sp1[1]:.1f} | two cells in series, {cut} W less (est.): {two[0]:.1f} ({two[1]:.1f})')
print('chips: 1.0 mm gap pad k 3 over 2 x 1 cm2 -> about', round(.8 * .001 / (3 * 2e-4), 1), 'K at Medium,', round(1.34 * .001 / (3 * 2e-4), 1), 'K at High above the disc, plus about 10 K inside the board (est.)')
print(f'motor windings: motor body + about 10 K (est.)')

# ------------------------------------------------------------------------------------------------ 6 fire stop
h('6 FIRE STOP: bead in the exhaust')
rho, cp = 2500., 800.
for d in (1.5, 2.4):
    v_, kk = 5.0, .035
    Re = v_ * d * 1e-3 / 3e-5
    Nu = 2 + .6 * Re**.5 * .7**(1 / 3)
    hc = Nu * kk / (d * 1e-3)
    tau = rho * cp * d * 1e-3 / 6 / hc
    print(f'bead {d} mm: time constant {tau:.1f} s; from 70 C to 110 C in gas of 200 / 300 C: {-tau*math.log(1-40/130):.1f} / {-tau*math.log(1-40/230):.1f} s')
C_, A_, h_ = 2.5 * .45, 1.05e-4, 41
tau = C_ / (h_ * A_)
print(f'a standard small thermostat (2.5 g) sunk in the drum top: time constant {tau:.0f} s -> {-tau*math.log(1-40/130):.0f} / {-tau*math.log(1-40/230):.0f} s')

# ------------------------------------------------------------------------------------------------ 7 twist safety
h('7 TWISTING A STUCK LID')
print(f'fan unit slides on the glass at about {Fc*.5*.050 + Fc*.25*.0745:.1f} N m ({Fc:.0f} N clamp); r4 lid turns on the pan at about 1.1 N m')
print(f'latch finger load at 1.1 N m of rib drag: {1.1/.0351:.0f} N -> {1.1/.0351/(8*2):.1f} MPa on 8 x 2 mm')
w = tot / 1000 * 9.81
print(f'ridge: to climb a 2 mm step (60 deg flank, mu 0.3) the push must be about {w*(math.tan(math.radians(60))+.3)/(1-.3*math.tan(math.radians(60))):.0f} N against {w*.5:.0f} N on a flat ring (mu 0.5)')
print(f'drum screws: 3 x M3 thread-forming, 9 mm in nylon: {hang*3*9.81/1000/3:.0f} N each, shear on the thread cylinder {hang*3*9.81/1000/3/(pi*3*9*.5):.2f} MPa')

# ------------------------------------------------------------------------------------------------ 8 counts and cost
h('8 COUNTS AND COST (all prices estimates, USD)')
# no, name, pieces, class (M made for us, C cut by hand from stock, B bought, F fastener), prototype low, high (two of each made part, three cartridges, as r4), product at 1,000
LIST = [
    (1, 'glass dome', 1, 'M', 60, 750, 3.35), (2, 'silicone rim', 1, 'M', 75, 250, 2.69), (3, 'hole gasket', 1, 'C', 10, 25, .20),
    (4, 'base', 1, 'M', 40, 70, 1.75), (5, 'cap', 1, 'M', 35, 65, 1.10), (6, 'ring seal', 1, 'C', 6, 15, .17), (7, 'basket', 1, 'M', 120, 400, 3.60),
    (8, 'mesh disc', 1, 'C', 10, 20, .35), (9, 'cartridge frame', 1, 'M', 25, 45, .60), (10, 'pleat pack', 1, 'C', 60, 96, 1.00), (11, 'carbon plug', 1, 'B', 40, 40, .60),
    (12, 'body', 1, 'M', 45, 80, 2.05), (13, 'wheel', 1, 'M', 15, 30, 0), (14, 'motor (product: whole fan)', 1, 'B', 44, 44, 4.50), (15, 'motor screws', 4, 'F', 8, 8, .04),
    (16, 'wheel screws', 2, 'F', 6, 6, .02), (17, 'drum screws', 3, 'F', 8, 12, .04), (18, 'temperature bead', 1, 'B', 5, 12, .45), (19, 'battery', 1, 'B', 17, 34, 3.92),
    (20, 'foam', 1, 'C', 8, 15, .08), (21, 'board', 1, 'M', 190, 290, 6.30), (22, 'light ring with button', 1, 'M', 12, 30, .55), (23, 'gap pad', 1, 'C', 8, 15, .12), (24, 'top disc', 1, 'M', 25, 60, .45)]
kinds, pcs = len(LIST), sum(x[2] for x in LIST)
print(f'kinds {kinds}, pieces {pcs}, made {sum(x[3]=="M" for x in LIST)}, cut {sum(x[3]=="C" for x in LIST)}, bought {sum(x[3]=="B" for x in LIST)}, fastener kinds {sum(x[3]=="F" for x in LIST)}, fasteners {sum(x[2] for x in LIST if x[3]=="F")}')
lo, hi, pr = (sum(x[i] for x in LIST) for i in (4, 5, 6))
lo += 15; hi += 40                                       # sealant, tape, wire, connectors
print(f'prototype order: {lo:.0f} to {hi:.0f}, middle {(lo+hi)/2:.0f} (r4 2,500 to 4,900, middle 3,700); without the glass: {lo-60:.0f} to {hi-750:.0f}')
print(f'product materials at 1,000: {pr:.2f} + packaging 3.40 = {pr+3.40:.2f} (earlier product design 42.31): {(1-(pr+3.4)/42.31)*100:.0f} % less')
r4k, r4p = {'1a': (7, 18), '1b': (7, 7), '1c': (6, 11), '1d': (6, 7), '1e': (12, 31), '1f': (17, 31), '1g': (18, 42)}, 0
print('r4 kinds', sum(a for a, _ in r4k.values()), 'pieces', sum(b for _, b in r4k.values()))
q_pa, area = 75.0, 3 * 1.0 * 2.0
print(f'leak past the chimney thread: 3 grooves 1 x 2 mm under {q_pa:.0f} Pa -> {area*1e-6*.6*math.sqrt(2*q_pa/1.1)*1000:.2f} L/s; an unsealed 0.3 mm ring gap would leak {2*pi*35*.3*1e-6*.6*math.sqrt(2*q_pa/1.1)*1000:.2f} L/s')
