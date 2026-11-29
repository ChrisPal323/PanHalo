"""
PanHalo V2 - axisymmetric surface-to-surface radiation (transparent gas, diffuse grey walls).

The built-in OpenFOAM radiation models are not usable on a one-cell wedge:
  * viewFactor ray-traces the actual wedge faces, i.e. a 5 degree slice, not a body of revolution;
  * fvDOM transports every ray direction with "wedge" (zero-gradient) conditions on the
    scalar intensity, which is the *planar* 2-D problem, not the axisymmetric one.
So the exchange is solved here: every wall strip of the half section is a conical ring
(frustum).  Ring-to-ring view factors are integrated numerically including shadowing by any
other ring surface, the radiosity system is solved for the current wall temperatures, and the
net absorbed flux (W/m2, positive into the wall) is handed to the CFD as the boundary field
"qrExt" used by the wall temperature boundary conditions.

All geometry in metres.
"""
import hashlib
import math
import os

import numpy as np

SIGMA = 5.670374419e-8


class Rings(object):
    """A set of ring elements (frusta) given by generator segments a->b with the fluid on the LEFT."""

    def __init__(self, ra, za, rb, zb):
        self.ra, self.za, self.rb, self.zb = [np.asarray(x, float) for x in (ra, za, rb, zb)]
        dr, dz = self.rb - self.ra, self.zb - self.za
        self.len = np.hypot(dr, dz)
        self.nr = -dz / self.len          # normal into the fluid (left of a->b)
        self.nz = dr / self.len
        self.area = math.pi * (self.ra + self.rb) * self.len
        self.n = len(self.ra)


def _gauss(n):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (x + 1.0), 0.5 * w


def _blocked(P, Q, blk, eps=1e-7):
    """P, Q: (m,3) ray end points. blk: (ra, za, rb, zb) arrays of blocker frusta. Returns bool (m,)."""
    m = len(P)
    d = Q - P
    px, pz = P[:, 0], P[:, 2]
    dx, dy, dz = d[:, 0], d[:, 1], d[:, 2]
    a_h = dx * dx + dy * dy
    hit = np.zeros(m, bool)
    ra, za, rb, zb = blk
    for k in range(len(ra)):
        Dr, Dz = rb[k] - ra[k], zb[k] - za[k]
        if abs(Dz) < 1e-12:
            # annulus in the plane z = za
            with np.errstate(divide='ignore', invalid='ignore'):
                t = (za[k] - pz) / dz
            ok = np.isfinite(t) & (t > eps) & (t < 1 - eps)
            if not ok.any():
                continue
            tt = np.where(ok, t, 0.5)
            r2 = (px + tt * dx) ** 2 + (tt * dy) ** 2
            lo, hi = min(ra[k], rb[k]), max(ra[k], rb[k])
            hit |= ok & (r2 > lo * lo) & (r2 < hi * hi)
            continue
        u0 = (pz - za[k]) / Dz
        u1 = dz / Dz
        c0 = ra[k] + Dr * u0
        c1 = Dr * u1
        A = a_h - c1 * c1
        B = 2.0 * (px * dx - c0 * c1)
        C = px * px - c0 * c0
        disc = B * B - 4.0 * A * C
        ok = disc > 0.0
        if not ok.any():
            continue
        sq = np.sqrt(np.where(ok, disc, 0.0))
        small = np.abs(A) < 1e-14 * (np.abs(B) + 1e-300)
        A_ = np.where(small, 1.0, A)
        for sgn in (-1.0, 1.0):
            t = np.where(small, -C / np.where(np.abs(B) > 0, B, 1.0), (-B + sgn * sq) / (2.0 * A_))
            u = u0 + u1 * t
            rf = c0 + c1 * t
            hit |= ok & (t > eps) & (t < 1 - eps) & (u > 0.0) & (u < 1.0) & (rf >= 0.0)
    return hit


def view_factors(el, blockers=None, ng=4, nphi=192, pphi=2.0, chunk=400000, verbose=False):
    """Ring-to-ring view factor matrix F[i, j] (from i to j) by direct numerical integration.

    el       : Rings (emitting / receiving elements)
    blockers : Rings used for shadowing (default: el itself)
    Returns raw F (no reciprocity / closure enforcement).
    """
    blk = el if blockers is None else blockers
    B = (blk.ra, blk.za, blk.rb, blk.zb)
    n = el.n
    g, wg = _gauss(ng)
    # azimuth quadrature on (0, pi), clustered at 0, factor 2 for symmetry
    u = (np.arange(nphi) + 0.5) / nphi
    phi = math.pi * u ** pphi
    wphi = 2.0 * math.pi * pphi * u ** (pphi - 1.0) / nphi
    cph, sph = np.cos(phi), np.sin(phi)
    F = np.zeros((n, n))
    # sample points on every element: (n, ng)
    R = el.ra[:, None] + (el.rb - el.ra)[:, None] * g[None, :]
    Z = el.za[:, None] + (el.zb - el.za)[:, None] * g[None, :]
    W = el.len[:, None] * wg[None, :]                 # dl weights
    for i in range(n):
        acc = np.zeros(n)
        for a in range(ng):
            ri, zi = R[i, a], Z[i, a]
            nir, niz = el.nr[i], el.nz[i]
            # all targets: (n, ng, nphi)
            qx = R[:, :, None] * cph[None, None, :]
            qy = R[:, :, None] * sph[None, None, :]
            qz = np.broadcast_to(Z[:, :, None], qx.shape)
            dx = qx - ri
            dy = qy
            dz = qz - zi
            s2 = dx * dx + dy * dy + dz * dz
            ci = nir * dx + niz * dz
            cj = -(el.nr[:, None, None] * (cph[None, None, :] * dx + sph[None, None, :] * dy) + el.nz[:, None, None] * dz)
            with np.errstate(divide='ignore', invalid='ignore'):
                K = np.where((ci > 0) & (cj > 0) & (s2 > 0), ci * cj / (math.pi * s2 * s2), 0.0)
            wt = W[:, :, None] * R[:, :, None] * wphi[None, None, :]
            contrib = K * wt
            idx = np.nonzero(contrib > 0)
            if len(idx[0]):
                m = len(idx[0])
                P = np.empty((m, 3))
                P[:, 0], P[:, 1], P[:, 2] = ri, 0.0, zi
                Q = np.column_stack([qx[idx], qy[idx], qz[idx]])
                hit = np.zeros(m, bool)
                for s in range(0, m, chunk):
                    hit[s:s + chunk] = _blocked(P[s:s + chunk], Q[s:s + chunk], B)
                contrib[idx[0][hit], idx[1][hit], idx[2][hit]] = 0.0
            # weight of this emitter point: 2 pi r dl / A_i
            acc += contrib.sum(axis=(1, 2)) * (2.0 * math.pi * ri * W[i, a] / el.area[i])
        F[i, :] = acc
        if verbose and i % 50 == 0:
            print('  view factors: row %d / %d' % (i, n), flush=True)
    return F


def enforce(F, area, iters=200):
    """Symmetrise A_i F_ij and scale so that every row sums to 1 (closed enclosure)."""
    S = area[:, None] * F
    S = 0.5 * (S + S.T)
    d = np.ones(len(area))
    for _ in range(iters):
        rs = (S * d[None, :]).sum(axis=1) * d
        f = np.sqrt(area / np.maximum(rs, 1e-300))
        d *= f
        if np.max(np.abs(f - 1.0)) < 1e-13:
            break
    S = S * d[:, None] * d[None, :]
    return S / area[:, None]


def radiosity(F, area, eps, T, adiabatic=None):
    """Solve the grey-diffuse enclosure.

    T          : element temperatures (K) (ignored where adiabatic)
    adiabatic  : bool mask of re-radiating elements (net flux zero, temperature solved)
    Returns dict(q_abs (W/m2, +ve into wall), J, G, T (with adiabatic temperatures filled)).
    """
    n = len(area)
    adiabatic = np.zeros(n, bool) if adiabatic is None else np.asarray(adiabatic, bool)
    Eb = SIGMA * np.asarray(T, float) ** 4
    A = np.eye(n) - (1.0 - eps)[:, None] * F
    b = eps * Eb
    A[adiabatic, :] = (np.eye(n) - F)[adiabatic, :]
    b[adiabatic] = 0.0
    J = np.linalg.solve(A, b)
    G = F @ J
    q = G - J
    Tout = np.array(T, float)
    # adiabatic: J = G = Eb
    Tout[adiabatic] = (np.maximum(J[adiabatic], 0.0) / SIGMA) ** 0.25
    q[adiabatic] = 0.0
    return dict(q_abs=q, J=J, G=G, T=Tout)


# ----------------------------------------------------------------------------
# coupling to the CFD mesh
# ----------------------------------------------------------------------------
EPS_KEY = {
    'pan_floor': 'eps_pan', 'pan_wall': 'eps_pan', 'pan_rim': 'eps_pan',
    'glass': 'eps_glass', 'glass_edge': 'eps_glass', 'hole_edge': 'eps_glass', 'seal': 'eps_glass',
    'basket_ann': 'eps_ss', 'flange_top': 'eps_ss', 'flange_tip': 'eps_ss', 'flange_bottom': 'eps_ss',
    'basket_out': 'eps_ss', 'band': 'eps_ss', 'cart_rim': 'eps_ss', 'tray_top': 'eps_ss',
    'tray_bottom': 'eps_ss', 'outlet': 'eps_cart',
    # final geometry
    'rim_seal': 'eps_sil', 'nut': 'eps_pps', 'hub': 'eps_pps', 'cap': 'eps_pps', 'tray': 'eps_ss',
    'cart_wall': 'eps_cart',
}
OPENINGS = ('rim_inlet', 'airwash_inlet', 'makeup_inlet')


class RadModel(object):
    """Radiation elements built from the geometry outline and mapped to CFD boundary faces."""

    def __init__(self, p, topo, ds=3.0e-3, cache_dir=None, verbose=True, all_blockers=False):
        import phgeom
        self.p = p
        segs = phgeom.outline_segments(p)
        ra, za, rb, zb, patch, eps = [], [], [], [], [], []
        face_el = -np.ones(topo.n_lat, int)
        fa = topo.rz[topo.f_edge[:, 0]]
        fb = topo.rz[topo.f_edge[:, 1]]
        fm = 0.5 * (fa + fb)
        face_patch = np.empty(topo.n_lat, object)
        for nm in topo.patch_order:
            if nm in ('front', 'back'):
                continue
            face_patch[topo.patch_slice(nm)] = nm
        bra, bza, brb, bzb = [], [], [], []
        for (r1, z1, r2, z2, name) in segs:
            if name == 'axis':
                continue
            r1, z1, r2, z2 = [x * 1e-3 for x in (r1, z1, r2, z2)]
            L = math.hypot(r2 - r1, z2 - z1)
            # The dome arc is the convex outer skin of the enclosure and can never lie between two
            # other surface points, so it is left out of the shadowing test (halves the cost).
            on_arc = (name == 'glass') and (min(r1, r2) >= p['r_flat'] * 1e-3 - 1e-9) and abs(z2 - z1) > 1e-9 \
                and p.get('geom', 'provisional') != 'final'     # final geometry: every surface shadows
            if all_blockers or not on_arc:
                bra.append(r1), bza.append(z1), brb.append(r2), bzb.append(z2)
            # CFD faces on this segment
            tx, tz = (r2 - r1) / L, (z2 - z1) / L
            t = (fm[:, 0] - r1) * tx + (fm[:, 1] - z1) * tz
            dist = np.abs(-(fm[:, 0] - r1) * tz + (fm[:, 1] - z1) * tx)
            sel = np.nonzero((face_patch == name) & (dist < 1e-7) & (t > -1e-9) & (t < L + 1e-9))[0]
            if len(sel) == 0:
                raise RuntimeError('no CFD faces on segment %s (%g,%g)-(%g,%g)' % (name, r1, z1, r2, z2))
            nel = max(1, int(math.ceil(L / ds)))
            nel = min(nel, len(sel))
            k = np.minimum((t[sel] / L * nel).astype(int), nel - 1)
            for e in range(nel):
                ff = sel[k == e]
                if len(ff) == 0:
                    raise RuntimeError('empty radiation element on %s' % name)
                ta = np.min(np.minimum((fa[ff, 0] - r1) * tx + (fa[ff, 1] - z1) * tz, (fb[ff, 0] - r1) * tx + (fb[ff, 1] - z1) * tz))
                tb = np.max(np.maximum((fa[ff, 0] - r1) * tx + (fa[ff, 1] - z1) * tz, (fb[ff, 0] - r1) * tx + (fb[ff, 1] - z1) * tz))
                face_el[ff] = len(ra)
                ra.append(r1 + ta * tx), za.append(z1 + ta * tz), rb.append(r1 + tb * tx), zb.append(z1 + tb * tz)
                patch.append(name)
                eps.append(1.0 if name in OPENINGS else p[EPS_KEY[name]])
        self.el = Rings(ra, za, rb, zb)
        self.blk = Rings(bra, bza, brb, bzb)
        self.patch = np.array(patch)
        self.eps = np.array(eps)
        self.face_el = face_el
        self.topo = topo
        lat_bnd = np.arange(topo.n_int, topo.n_lat)
        if (face_el[lat_bnd] < 0).any():
            bad = lat_bnd[face_el[lat_bnd] < 0]
            raise RuntimeError('%d boundary faces not mapped to a radiation element, e.g. %s %s'
                               % (len(bad), face_patch[bad[0]], fm[bad[0]]))
        # view factors (cached on geometry)
        ng, nphi = int(p.get('vf_ng', 4)), int(p.get('vf_nphi', 192))
        key = hashlib.sha1(np.concatenate([self.el.ra, self.el.za, self.el.rb, self.el.zb,
                                           self.blk.ra, self.blk.za, self.blk.rb, self.blk.zb]).round(9).tobytes()).hexdigest()[:16]
        if (ng, nphi) != (4, 192):
            key += '_q%d_%d' % (ng, nphi)
        self.key = key
        cf = os.path.join(cache_dir, 'viewfactors_%s.npz' % key) if cache_dir else None
        if cf and os.path.exists(cf):
            z = np.load(cf)
            self.F_raw, self.F = z['F_raw'], z['F']
        else:
            if verbose:
                print('computing view factors for %d ring elements (%d blockers) ...' % (self.el.n, self.blk.n), flush=True)
            self.F_raw = view_factors(self.el, self.blk, ng=ng, nphi=nphi, verbose=verbose)
            self.F = enforce(self.F_raw, self.el.area)
            if cf:
                os.makedirs(cache_dir, exist_ok=True)
                np.savez_compressed(cf, F_raw=self.F_raw, F=self.F)
        rs = self.F_raw.sum(axis=1)
        S = self.el.area[:, None] * self.F_raw
        self.quality = dict(n=self.el.n, rowsum_min=float(rs.min()), rowsum_max=float(rs.max()),
                            rowsum_area_mean_err=float(np.sum(self.el.area * np.abs(rs - 1)) / self.el.area.sum()),
                            recip_err=float(np.abs(S - S.T).sum() / S.sum()))

    def element_T(self, T_face):
        """T_face: array over all lateral faces (only boundary entries used). Returns element T (K)."""
        t = self.topo
        Tel = np.zeros(self.el.n)
        A = np.zeros(self.el.n)
        idx = np.arange(t.n_int, t.n_lat)
        np.add.at(Tel, self.face_el[idx], t.f_area[idx] * T_face[idx] ** 4)
        np.add.at(A, self.face_el[idx], t.f_area[idx])
        return (Tel / A) ** 0.25

    def solve(self, T_face):
        p = self.p
        Tel = self.element_T(T_face)
        Tamb = p['T_amb'] + 273.15
        for nm in OPENINGS:
            Tel[self.patch == nm] = Tamb
        # The cartridge inlet face is a real surface (filter medium, eps_cart) held at the local
        # gas temperature by the flow through it; what it absorbs is reported as an extra heat
        # input to the exhaust stream (Q_patch['outlet']).
        res = radiosity(self.F, self.el.area, self.eps, Tel, None)
        res['T_el'] = res['T']
        res['q_face'] = np.zeros(self.topo.n_lat)
        idx = np.arange(self.topo.n_int, self.topo.n_lat)
        res['q_face'][idx] = res['q_abs'][self.face_el[idx]]
        # bookkeeping per patch (W, positive = absorbed by the wall)
        byp = {}
        for nm in np.unique(self.patch):
            m = self.patch == nm
            byp[str(nm)] = float(np.sum(res['q_abs'][m] * self.el.area[m]))
        res['Q_patch'] = byp
        res['balance'] = float(np.sum(res['q_abs'] * self.el.area))
        return res


# ----------------------------------------------------------------------------
# analytic checks
# ----------------------------------------------------------------------------
def F_disc_disc(r1, r2, h):
    R1, R2 = r1 / h, r2 / h
    S = 1.0 + (1.0 + R2 * R2) / (R1 * R1)
    return 0.5 * (S - math.sqrt(S * S - 4.0 * (r2 / r1) ** 2))


def F_outer_to_inner_cyl(r1, r2, L):
    """Finite concentric cylinders of equal length: outer (r2) inner surface -> inner cylinder (r1)."""
    R, Ls = r2 / r1, L / r1
    A = Ls * Ls + R * R - 1.0
    B = Ls * Ls - R * R + 1.0
    return 1.0 / R - 1.0 / (math.pi * R) * (
        math.acos(B / A) - 1.0 / (2.0 * Ls) * (math.sqrt((A + 2.0) ** 2 - (2.0 * R) ** 2) * math.acos(B / (R * A))
                                               + B * math.asin(1.0 / R) - math.pi * A / 2.0))


def F_outer_to_itself(r1, r2, L):
    R, Ls = r2 / r1, L / r1
    return (1.0 - 1.0 / R + 2.0 / (math.pi * R) * math.atan(2.0 * math.sqrt(R * R - 1.0) / Ls)
            - Ls / (2.0 * math.pi * R) * (
                math.sqrt(4.0 * R * R + Ls * Ls) / Ls * math.asin((4.0 * (R * R - 1.0) + (Ls * Ls / (R * R)) * (R * R - 2.0)) / (Ls * Ls + 4.0 * (R * R - 1.0)))
                - math.asin((R * R - 2.0) / (R * R)) + math.pi / 2.0 * (math.sqrt(4.0 * R * R + Ls * Ls) / Ls - 1.0)))


def _poly_rings(pts, ds):
    """Closed CCW polygon (fluid on the left) -> Rings with elements of size <= ds, plus group id per element."""
    ra, za, rb, zb, grp = [], [], [], [], []
    m = len(pts)
    for i in range(m):
        (r1, z1), (r2, z2) = pts[i], pts[(i + 1) % m]
        if r1 < 1e-12 and r2 < 1e-12:
            continue
        L = math.hypot(r2 - r1, z2 - z1)
        n = max(1, int(math.ceil(L / ds)))
        for k in range(n):
            ra.append(r1 + (r2 - r1) * k / n), za.append(z1 + (z2 - z1) * k / n)
            rb.append(r1 + (r2 - r1) * (k + 1) / n), zb.append(z1 + (z2 - z1) * (k + 1) / n)
            grp.append(i)
    return Rings(ra, za, rb, zb), np.array(grp)


def self_test(ds=2.5e-3, verbose=True):
    """Compare against exact view factors. Returns list of (name, numeric, exact)."""
    out = []
    # (1) closed cylinder R = 0.12, H = 0.065 : base -> top, base -> side
    R, H = 0.12, 0.065
    el, grp = _poly_rings([(0, 0), (R, 0), (R, H), (0, H)], ds)
    F = view_factors(el)
    A = el.area

    def FG(i, j, F=F, A=A, grp=grp):
        mi, mj = grp == i, grp == j
        return float((A[mi, None] * F[np.ix_(mi, mj)]).sum() / A[mi].sum())
    out.append(('cylinder base->top', FG(0, 2), F_disc_disc(R, R, H)))
    out.append(('cylinder base->side', FG(0, 1), 1.0 - F_disc_disc(R, R, H)))
    out.append(('cylinder side->side', FG(1, 1), 1.0 - 2.0 * (math.pi * R * R) * (1.0 - F_disc_disc(R, R, H)) / (2 * math.pi * R * H)))
    out.append(('cylinder raw row-sum max err', float(np.abs(F.sum(1) - 1).max()), 0.0))
    # (2) annulus between concentric cylinders r1 = 0.045, r2 = 0.12, L = 0.065 (inner cylinder shadows)
    r1, r2, L = 0.045, 0.12, 0.065
    el, grp = _poly_rings([(r1, 0), (r2, 0), (r2, L), (r1, L)], ds)
    F = view_factors(el)
    A = el.area

    def FG2(i, j):
        mi, mj = grp == i, grp == j
        return float((A[mi, None] * F[np.ix_(mi, mj)]).sum() / A[mi].sum())
    out.append(('annulus outer->inner', FG2(1, 3), F_outer_to_inner_cyl(r1, r2, L)))
    out.append(('annulus outer->outer (shadowed)', FG2(1, 1), F_outer_to_itself(r1, r2, L)))
    out.append(('annulus raw row-sum max err', float(np.abs(F.sum(1) - 1).max()), 0.0))
    # (3) disc r=0.045 at height 0.065 above disc r=0.12 (tray seen from pan floor), open surroundings closed by a cylinder
    el, grp = _poly_rings([(0, 0), (0.12, 0), (0.12, 0.065), (0.045, 0.065), (0, 0.065)], ds)
    F = view_factors(el)
    A = el.area
    mi, mj = grp == 0, grp == 3
    out.append(('floor->tray disc', float((A[mi, None] * F[np.ix_(mi, mj)]).sum() / A[mi].sum()), F_disc_disc(0.12, 0.045, 0.065)))
    if verbose:
        for nm, a, b in out:
            print('%-34s numeric %.5f   exact %.5f   diff %+.5f' % (nm, a, b, a - b))
    return out


if __name__ == '__main__':
    self_test()
