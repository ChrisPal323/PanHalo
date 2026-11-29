#!/usr/bin/env python3
"""Checker A, lower lid P1 r2: a small finite-element model of a silicone section squeezed between rigid parts.

Why it exists: the document under check sizes the edge tube, the nozzle pads and the basket cord with a thin-ring
formula and a guessed factor, and treats the rim's gland as a closed triangle.  This module computes the squeezed
cross-section itself: where the rubber goes, where it bears, and the forces per millimetre of length, in the real
straight-sided gland (glass face, glass edge, seat gasket, wall, top ring) with its two open gaps.

Method (standard; written for this check, nothing copied from the author's script):
- plane strain (the section is the same all round the ring; the ring's own curvature, r 141 against a 6 mm section,
  is ignored);
- large displacements; neo-Hookean rubber of shear modulus mu.  Every force scales with mu, so the model runs with
  mu = 1 MPa and the main script scales to the hardness range; nearly incompressible (bulk modulus 50 mu);
- four-node elements; the volume term is integrated at the element centre only, so the mesh does not lock;
- rigid convex bodies; contact by a penalty on every surface node that enters a body;
- friction: Coulomb, coefficient "fric".  In each closing step a touching node is held by a tangential spring whose
  force is limited to fric x (its normal force at the end of the step before); 0 = perfectly slippery;
- equilibrium by minimising the energy of each step (scipy L-BFGS-B).  The sum of all reactions is returned as the
  check of equilibrium (it must be near zero).

Units: mm, N, MPa.  Forces are per mm of length along the ring.
Run:  python3 P1_r2_lid_check_A_fe.py   (self-test: tube between two flat plates against thick-ring theory)
"""
import numpy as np
from scipy.optimize import minimize

_G = 1.0 / np.sqrt(3.0)
_GAUSS = [(-_G, -_G), (_G, -_G), (_G, _G), (-_G, _G)]


def polar_mesh(ri, ro, nr, nt):
    """Ring (ri > 0) with nr layers and nt elements round.  Returns nodes, quads, outer node ids, inner node ids."""
    th = np.arange(nt) * 2.0 * np.pi / nt
    rr = np.linspace(ri, ro, nr + 1)
    X = np.array([[rr[k] * np.cos(t), rr[k] * np.sin(t)] for t in th for k in range(nr + 1)])
    quads = []
    for it in range(nt):
        jt = (it + 1) % nt
        for k in range(nr):
            quads.append((it * (nr + 1) + k, it * (nr + 1) + k + 1, jt * (nr + 1) + k + 1, jt * (nr + 1) + k))
    outer = np.array([it * (nr + 1) + nr for it in range(nt)])
    inner = np.array([it * (nr + 1) for it in range(nt)])
    return X, np.array(quads), outer, inner


class Body:
    """Rigid convex polygon, movable by self.d = (dx, dy)."""

    def __init__(self, name, verts):
        self.name = name
        v = np.array(verts, float)
        area = 0.5 * np.sum(v[:, 0] * np.roll(v[:, 1], -1) - np.roll(v[:, 0], -1) * v[:, 1])
        if area < 0:
            v = v[::-1]
        self.v = v
        e = np.roll(v, -1, axis=0) - v
        self.t = e / np.hypot(e[:, 0], e[:, 1])[:, None]                 # unit tangent of each edge
        self.n = np.stack([self.t[:, 1], -self.t[:, 0]], axis=1)         # outward normal of each edge
        self.d = np.zeros(2)

    def signed(self, x):
        """For points x (n, 2): distance to every edge line (positive = outside), and the coordinate along the edge."""
        rel = x[:, None, :] - (self.v + self.d)[None, :, :]
        return np.einsum('nki,ki->nk', rel, self.n), np.einsum('nki,ki->nk', rel, self.t)


class Section:
    def __init__(self, X, quads, mu=1.0, kappa=50.0):
        self.X = np.array(X, float)
        self.q = np.array(quads, int)
        self.mu, self.kappa = mu, kappa
        self.nn = len(self.X)
        Xe = self.X[self.q]
        self.B, self.w = [], []
        for (xi, eta) in _GAUSS + [(0.0, 0.0)]:
            dN = 0.25 * np.array([[-(1 - eta), -(1 - xi)], [(1 - eta), -(1 + xi)], [(1 + eta), (1 + xi)], [-(1 + eta), (1 - xi)]])
            J0 = np.einsum('eai,aj->eij', Xe, dN)
            det = J0[:, 0, 0] * J0[:, 1, 1] - J0[:, 0, 1] * J0[:, 1, 0]
            inv = np.empty_like(J0)
            inv[:, 0, 0], inv[:, 0, 1] = J0[:, 1, 1] / det, -J0[:, 0, 1] / det
            inv[:, 1, 0], inv[:, 1, 1] = -J0[:, 1, 0] / det, J0[:, 0, 0] / det
            self.B.append(np.einsum('aj,eji->eai', dN, inv))
            self.w.append(det * (4.0 if (xi, eta) == (0.0, 0.0) else 1.0))
        assert all((w > 0).all() for w in self.w), "inverted reference element"
        self.bodies = []
        self.cnodes = np.arange(self.nn)
        self.kc = 40.0            # contact penalty, N/mm per mm of entry, per node
        self.kt = 40.0            # tangential (friction) spring
        self.fric = 0.0
        self.state = {}           # body index -> {local node: [edge, anchor coordinate, normal force of the last step]}

    @staticmethod
    def _slog(J, Jc=0.05):
        """log(J), continued smoothly below Jc so that a bad trial step stays finite."""
        lo = J < Jc
        Js = np.where(lo, Jc, J)
        d = J - Jc
        g = np.where(lo, np.log(Jc) + d / Jc - d * d / (2 * Jc * Jc), np.log(Js))
        dg = np.where(lo, 1.0 / Jc - d / (Jc * Jc), 1.0 / Js)
        return g, dg

    def _elastic(self, x):
        xe = x[self.q]
        E = 0.0
        fe = np.zeros_like(xe)
        for g in range(5):
            F = np.einsum('eai,eaj->eij', xe, self.B[g])
            J = F[:, 0, 0] * F[:, 1, 1] - F[:, 0, 1] * F[:, 1, 0]
            cof = np.empty_like(F)
            cof[:, 0, 0], cof[:, 0, 1], cof[:, 1, 0], cof[:, 1, 1] = F[:, 1, 1], -F[:, 1, 0], -F[:, 0, 1], F[:, 0, 0]
            if g < 4:
                lg, dlg = self._slog(J)
                W = 0.5 * self.mu * (np.einsum('eij,eij->e', F, F) - 2.0 - 2.0 * lg)
                P = self.mu * (F - dlg[:, None, None] * cof)
            else:
                W = 0.5 * self.kappa * (J - 1.0) ** 2
                P = (self.kappa * (J - 1.0))[:, None, None] * cof
            E += np.sum(self.w[g] * W)
            fe += self.w[g][:, None, None] * np.einsum('eij,eaj->eai', P, self.B[g])
        grad = np.zeros_like(x)
        np.add.at(grad, self.q, fe)
        return E, grad

    def _contact(self, x, want=False):
        E = 0.0
        grad = np.zeros_like(x)
        reac = {}
        xc = x[self.cnodes]
        ar = np.arange(len(xc))
        for ib, b in enumerate(self.bodies):
            d, s = b.signed(xc)
            k = np.argmax(d, axis=1)
            dmax = d[ar, k]
            pen = np.where(dmax < 0.0, -dmax, 0.0)
            E += 0.5 * self.kc * np.sum(pen * pen)
            fn = self.kc * pen[:, None] * b.n[k]
            grad[self.cnodes] -= fn
            ft_tot = np.zeros(2)
            st = self.state.get(ib)
            if self.fric > 0.0 and st:
                loc = np.fromiter(st.keys(), int)
                edge = np.array([st[i][0] for i in loc])
                s0 = np.array([st[i][1] for i in loc])
                lim = self.fric * np.array([st[i][2] for i in loc])
                ds = s[loc, edge] - s0
                slim = lim / self.kt
                stuck = np.abs(ds) <= slim
                E += np.sum(np.where(stuck, 0.5 * self.kt * ds * ds, lim * (np.abs(ds) - 0.5 * slim)))
                ftm = -np.clip(self.kt * ds, -lim, lim)
                ft = ftm[:, None] * b.t[edge]
                np.add.at(grad, self.cnodes[loc], -ft)
                ft_tot = ft.sum(axis=0)
            if want:
                idx = np.nonzero(pen > 0)[0]
                reac[b.name] = dict(force_on_rubber=fn.sum(axis=0) + ft_tot, nodes=self.cnodes[idx], friction=ft_tot)
        return E, grad, reac

    def _fun(self, u):
        x = u.reshape(-1, 2)
        E1, g1 = self._elastic(x)
        E2, g2, _ = self._contact(x)
        return E1 + E2, (g1 + g2).ravel()

    def solve(self, x0, maxiter=40000, gtol=1e-5):
        res = minimize(self._fun, x0.ravel(), jac=True, method='L-BFGS-B',
                       options=dict(maxiter=maxiter, maxfun=maxiter * 2, gtol=gtol, ftol=1e-15, maxcor=30))
        x = res.x.reshape(-1, 2)
        if self.fric > 0.0:                 # update the friction state: new contacts, slipped anchors, lost contacts
            xc = x[self.cnodes]
            ar = np.arange(len(xc))
            for ib, b in enumerate(self.bodies):
                d, s = b.signed(xc)
                k = np.argmax(d, axis=1)
                dmax = d[ar, k]
                old = self.state.get(ib, {})
                new = {}
                for loc in np.nonzero(dmax < 0.0)[0]:
                    loc = int(loc)
                    N = self.kc * (-dmax[loc])
                    e = int(k[loc])
                    if loc in old and old[loc][0] == e:
                        s0, lim = old[loc][1], self.fric * old[loc][2]
                        ds = s[loc, e] - s0
                        if abs(ds) > lim / self.kt:
                            s0 = s[loc, e] - np.sign(ds) * lim / self.kt
                        new[loc] = [e, float(s0), float(N)]
                    else:
                        new[loc] = [e, float(s[loc, e]), float(N)]
                self.state[ib] = new
        return x, res

    def reactions(self, x):
        return self._contact(x, want=True)[2]

    def gradnorm(self, x):
        return float(np.abs(self._fun(x.ravel())[1]).max())


def tube_between_plates(od, bore, squeezes, nr=3, nt=72, fric=0.0, pocket=None, step=0.1):
    """A tube laid between two flat plates and squeezed across its diameter.
    pocket = (width, depth): the lower plate has a slot of that width and depth in which the tube lies.
    Returns a list of dicts: squeeze, force per mm at mu = 1, width of the squeezed tube, balance of the reactions."""
    X, Q, outer, inner = polar_mesh(bore / 2, od / 2, nr, nt)
    s = Section(X, Q)
    s.cnodes = outer
    s.fric = fric
    big = 20.0
    low = Body('lower', [(-big, -od / 2 - big), (big, -od / 2 - big), (big, -od / 2), (-big, -od / 2)])
    top = Body('upper', [(-big, od / 2), (big, od / 2), (big, od / 2 + big), (-big, od / 2 + big)])
    s.bodies = [low, top]
    if pocket:
        w, dep = pocket
        s.bodies += [Body('pocket_l', [(-big, -od / 2), (-w / 2, -od / 2), (-w / 2, -od / 2 + dep), (-big, -od / 2 + dep)]),
                     Body('pocket_r', [(w / 2, -od / 2), (big, -od / 2), (big, -od / 2 + dep), (w / 2, -od / 2 + dep)])]
    x = s.X.copy()
    out, done = [], 0.0
    for sq in squeezes:
        n = max(1, int(np.ceil((sq - done) / step)))
        for i in range(n):
            top.d = np.array([0.0, -(done + (sq - done) * (i + 1) / n)])
            x, res = s.solve(x)
        done = sq
        r = s.reactions(x)
        f_up = -r['upper']['force_on_rubber'][1]
        tot = sum(v['force_on_rubber'] for v in r.values())
        xi = x[inner]
        bore_h = float(xi[:, 1].max() - xi[:, 1].min())
        out.append(dict(squeeze=sq, force=float(f_up), balance=float(np.abs(tot).max()), width=float(x[:, 0].max() - x[:, 0].min()),
                        bore_height=bore_h, gradmax=s.gradnorm(x)))
    return out


def cord_between_plates(d, squeezes, nr=7, nt=72, fric=0.0):
    """A solid round cord squeezed between two flat plates (the mesh keeps a 6 % centre hole; its effect is about 1 %)."""
    X, Q, outer, inner = polar_mesh(0.06 * d / 2, d / 2, nr, nt)
    s = Section(X, Q)
    s.cnodes = outer
    s.fric = fric
    big = 10.0
    low = Body('lower', [(-big, -d / 2 - big), (big, -d / 2 - big), (big, -d / 2), (-big, -d / 2)])
    top = Body('upper', [(-big, d / 2), (big, d / 2), (big, d / 2 + big), (-big, d / 2 + big)])
    s.bodies = [low, top]
    x = s.X.copy()
    out, done = [], 0.0
    for sq in squeezes:
        n = max(1, int(np.ceil((sq - done) / 0.05)))
        for i in range(n):
            top.d = np.array([0.0, -(done + (sq - done) * (i + 1) / n)])
            x, res = s.solve(x)
        done = sq
        r = s.reactions(x)
        out.append(dict(squeeze=sq, force=float(-r['upper']['force_on_rubber'][1]), width=float(x[:, 0].max() - x[:, 0].min())))
    return out


def gland_case(co, theta_deg, t_glass, wall_r, roof_z, roof_ri, od=6.0, bore=4.0, arris=0.7, fric=0.0, nr=3, nt=72,
               step=0.15, s2_outer_r=142.6, land_drop=1.55, ring_t=2.0, edge_r=0.3, curve=False, lift_end=0.0):
    """The edge tube in the rim's gland, closed by lowering the top ring until it sits on the wall.

    co        (r, z) of the glass's outer corner (the theoretical sharp corner), glass resting on the seat gasket
    theta_deg slope of the glass at its edge (from horizontal); the edge face is square to it
    t_glass   glass thickness;  arris: length of the chamfer on the outer corner
    wall_r    inner radius of the gland wall;  roof_z: underside of the top ring when closed;  roof_ri: its inner radius
    lift_end  stop this far before the ring is closed (0 = closed)
    Returns: forces per mm (mu = 1 MPa) on the top ring (up), on the glass (normal, inward, down), on the wall and on the
    seat gasket; where the tube bears; how far it bulges into the two open gaps; the closing curve; the outlines."""
    th = np.radians(theta_deg)
    u = np.array([-np.cos(th), np.sin(th)])            # up the glass surface (inward and upward)
    v = np.array([-np.sin(th), -np.cos(th)])           # down the edge face (outer corner to inner corner)
    n_out = np.array([np.sin(th), np.cos(th)])         # outward normal of the glass's outer surface
    co = np.array(co, float)
    ci = co + t_glass * v
    L = 14.0
    glass = Body('glass', [co + L * u, co + arris * u, co + arris * v, ci, ci + L * u])
    wall = Body('wall', [(wall_r, ci[1] - 6.0), (wall_r + 6.0, ci[1] - 6.0), (wall_r + 6.0, roof_z + 12.0), (wall_r, roof_z + 12.0)])
    gasket = Body('gasket', [(co[0] - 12.0, ci[1] - 5.0), (s2_outer_r, ci[1] - 5.0), (s2_outer_r, ci[1]), (co[0] - 12.0, ci[1])])
    land = Body('land', [(s2_outer_r - 1.0, ci[1] - land_drop - 4.0), (wall_r + 6.0, ci[1] - land_drop - 4.0), (wall_r + 6.0, ci[1] - land_drop),
                         (s2_outer_r - 1.0, ci[1] - land_drop)])
    far = wall_r + 8.0
    roof = Body('top ring', [(roof_ri + edge_r, roof_z), (far, roof_z), (far, roof_z + ring_t), (roof_ri + 0.6, roof_z + ring_t),
                             (roof_ri, roof_z + ring_t - 0.6), (roof_ri, roof_z + edge_r)])
    lam = (co[0] - wall_r) / np.cos(th)                # free tube lying in the V between the glass and the wall
    apex = co + lam * u
    phi = np.pi / 2 - th
    bis = np.array([0.0, 1.0]) + u
    bis /= np.hypot(*bis)
    rho = od / 2
    c0 = apex + rho / np.sin(phi / 2) * bis
    X, Q, outer, inner = polar_mesh(bore / 2, od / 2, nr, nt)
    s = Section(X, Q)
    s.cnodes = outer
    s.fric = fric
    s.bodies = [glass, wall, gasket, land, roof]
    x = s.X + c0
    lift0 = (c0[1] + rho) - roof_z                     # how high the top ring stands on the round tube
    roof.d = np.array([0.0, lift0 + 0.02])
    if fric > 0.0:                                     # let the tube settle and register its first contacts
        x, res = s.solve(x - np.array([0.0, 0.01]))
    nstep = max(2, int(np.ceil((lift0 - lift_end) / step)))
    curve_pts = []
    for i in range(1, nstep + 1):
        lift = lift0 + (lift_end - lift0) * i / nstep
        roof.d = np.array([0.0, lift])
        x, res = s.solve(x)
        if curve or i == nstep:
            r = s.reactions(x)
            curve_pts.append((float(lift), float(-r['top ring']['force_on_rubber'][1]) * -1.0))
    r = s.reactions(x)
    f_roof = -r['top ring']['force_on_rubber']          # force of the rubber on the ring
    f_glass = -r['glass']['force_on_rubber']
    f_wall = -r['wall']['force_on_rubber']
    f_gask = -r['gasket']['force_on_rubber']
    f_land = -r['land']['force_on_rubber']
    tot = f_roof + f_glass + f_wall + f_gask + f_land
    xo = x[outer]
    gl_nodes = r['glass']['nodes']
    if len(gl_nodes):
        dn = (x[gl_nodes] - co) @ n_out
        sg = (x[gl_nodes] - co) @ u
        on_face = dn > -0.05
        face_span = (float(sg[on_face].min()), float(sg[on_face].max())) if on_face.any() else (float('nan'), float('nan'))
        edge_face = bool((~on_face).any())
    else:
        face_span, edge_face = (float('nan'), float('nan')), False
    rf, wl = r['top ring']['nodes'], r['wall']['nodes']
    inner_zone = xo[:, 0] < roof_ri + edge_r
    up_bulge = float((xo[inner_zone, 1] - (roof_z + lift_end)).max()) if inner_zone.any() else float('nan')
    area = 0.5 * abs(np.sum(xo[:, 0] * np.roll(xo[:, 1], -1) - np.roll(xo[:, 0], -1) * xo[:, 1]))
    xi = x[inner]
    area_b = 0.5 * abs(np.sum(xi[:, 0] * np.roll(xi[:, 1], -1) - np.roll(xi[:, 0], -1) * xi[:, 1]))
    return dict(lift0=float(lift0), f_roof_up=float(f_roof[1]),
                f_glass_normal=float(-(f_glass @ n_out)), f_glass_inward=float(-f_glass[0]), f_glass_down=float(-f_glass[1]),
                f_wall_out=float(f_wall[0]), f_wall_down=float(-f_wall[1]), f_gasket_down=float(-f_gask[1]), f_land_down=float(-f_land[1]),
                balance=float(np.abs(tot).max()),
                glass_face_contact_from_corner=face_span, glass_edge_face_touched=edge_face,
                roof_contact_r=(float(x[rf][:, 0].min()), float(x[rf][:, 0].max())) if len(rf) else (float('nan'), float('nan')),
                wall_contact_z=(float(x[wl][:, 1].min()), float(x[wl][:, 1].max())) if len(wl) else (float('nan'), float('nan')),
                gap_up_normal=float((np.array([roof_ri, roof_z]) - co) @ n_out), gap_low=float(wall_r - co[0]),
                up_bulge_above_roof=up_bulge, lowest_point_above_gasket=float(xo[:, 1].min() - ci[1]),
                tube_top_z=float(xo[:, 1].max()), outer_corner_z=float(co[1]),
                rubber_area=float(area - area_b), envelope_area=float(area), bore_area=float(area_b),
                gradmax=s.gradnorm(x), curve=curve_pts, outline=xo.tolist(), bore=xi.tolist(),
                bodies={b.name: (b.v + b.d).tolist() for b in s.bodies})



def gland_cone_case(co, theta_deg, t_glass, wall_r, h_final, bore_ri, od=6.0, bore=4.0, arris=0.7, fric=0.0, nr=3, nt=72,
                    step=0.15, s2_outer_r=142.6, land_drop=1.55, lip=0.0, lip_len=1.0, ledge=None, co_nom=None, th_nom=None,
                    ring_dr=0.0):
    """A cure that was tried for the open gland: the top ring's underside is a CONE PARALLEL TO THE GLASS instead of a flat roof.

    The cone face runs from the gland wall (wall_r) up and inward to the ring's bore (bore_ri), h_final from the NOMINAL glass
    surface (through co_nom at slope th_nom) when the ring is closed.  The ring comes down vertically, so the face nears the
    glass by cos(theta) per mm.  lip: an optional nose at the bore edge that stands this far out of the cone face towards the
    glass (a positive stop for the tube).  ledge: (inner radius, top z) of an optional step of the wall under the tube.
    ring_dr: the ring (cone, nose) grown outward by heat; wall_r is given as it then is (wall_r - ring_dr is its drawn radius).
    Returns forces per mm at mu = 1 MPa and where the tube ends."""
    th = np.radians(theta_deg)
    u = np.array([-np.cos(th), np.sin(th)])
    v = np.array([-np.sin(th), -np.cos(th)])
    n_out = np.array([np.sin(th), np.cos(th)])
    co = np.array(co, float)
    ci = co + t_glass * v
    co_n = np.array(co if co_nom is None else co_nom, float)
    thn = th if th_nom is None else np.radians(th_nom)
    un = np.array([-np.cos(thn), np.sin(thn)])
    nn = np.array([np.sin(thn), np.cos(thn)])
    L = 16.0
    glass = Body('glass', [co + L * u, co + arris * u, co + arris * v, ci, ci + L * u])
    wall = Body('wall', [(wall_r, ci[1] - 6.0), (wall_r + 6.0, ci[1] - 6.0), (wall_r + 6.0, co[1] + 20.0), (wall_r, co[1] + 20.0)])
    gasket = Body('gasket', [(co[0] - 12.0, ci[1] - 5.0), (s2_outer_r, ci[1] - 5.0), (s2_outer_r, ci[1]), (co[0] - 12.0, ci[1])])
    land = Body('land', [(s2_outer_r - 1.0, ci[1] - land_drop - 4.0), (wall_r + 6.0, ci[1] - land_drop - 4.0), (wall_r + 6.0, ci[1] - land_drop),
                         (s2_outer_r - 1.0, ci[1] - land_drop)])
    # the cone face of the closed ring: the line parallel to the nominal glass at h_final, between r = wall_r - 0.05 and r = bore_ri
    p0 = co_n + h_final * nn                                  # a point of the face
    def on_face(r):
        return p0 + (p0[0] - r) / np.cos(thn) * un
    sh = np.array([ring_dr, 0.0])
    A = on_face(wall_r - ring_dr - 0.05) + sh
    B = on_face(bore_ri) + sh
    top = B[1] + 2.2
    cone = Body('top ring', [A, (wall_r + 8.0, A[1]), (wall_r + 8.0, top), (B[0], top), B])
    bodies = [glass, wall, gasket, land, cone]
    movers = [cone]
    if lip > 0.0:                                             # nose at the bore edge, lip proud of the face, lip_len along it
        B2 = B - lip_len * un
        nose = Body('nose', [B, B2, B2 - lip * nn + 0.3 * lip * un, B - lip * nn, (B[0], top)])
        bodies.append(nose)
        movers.append(nose)
    if ledge is not None:
        bodies.append(Body('ledge', [(ledge[0], ci[1] - 6.0), (wall_r + 1.0, ci[1] - 6.0), (wall_r + 1.0, ledge[1]), (ledge[0], ledge[1])]))
    lam = (co[0] - wall_r) / np.cos(th)                       # free tube in the V between the glass and the wall
    apex = co + lam * u
    phi = np.pi / 2 - th
    bis = np.array([0.0, 1.0]) + u
    bis /= np.hypot(*bis)
    rho = od / 2
    c0 = apex + rho / np.sin(phi / 2) * bis
    X, Q, outer, inner = polar_mesh(bore / 2, od / 2, nr, nt)
    s = Section(X, Q)
    s.cnodes = outer
    s.fric = fric
    s.bodies = bodies
    x = s.X + c0
    # lift at which the cone face (and the nose) just clear the round tube
    xo = x[outer]
    lift0 = 0.0
    while True:                                               # step the ring up until nothing of it touches the tube
        ok = True
        for b in movers:
            b.d = np.array([0.0, lift0])
            d, _ = b.signed(xo)
            if (d.max(axis=1) < 0.02).any():
                ok = False
        if ok:
            break
        lift0 += 0.05
    for b in movers:
        b.d = np.array([0.0, lift0])
    if fric > 0.0:
        x, res = s.solve(x - np.array([0.0, 0.01]))
    nstep = max(2, int(np.ceil(lift0 / step)))
    for i in range(1, nstep + 1):
        lift = lift0 * (1.0 - i / nstep)
        for b in movers:
            b.d = np.array([0.0, lift])
        x, res = s.solve(x)
    r = s.reactions(x)
    f_ring = -r['top ring']['force_on_rubber'] + (-r['nose']['force_on_rubber'] if lip > 0.0 else 0.0)
    f_glass = -r['glass']['force_on_rubber']
    f_wall = -r['wall']['force_on_rubber']
    f_gask = -r['gasket']['force_on_rubber']
    f_land = -r['land']['force_on_rubber']
    f_ledge = -r['ledge']['force_on_rubber'] if ledge is not None else np.zeros(2)
    tot = f_ring + f_glass + f_wall + f_gask + f_land + f_ledge
    xo = x[outer]
    xi = x[inner]
    gl_nodes = r['glass']['nodes']
    if len(gl_nodes):
        dn = (x[gl_nodes] - co) @ n_out
        sg = (x[gl_nodes] - co) @ u
        on_f = dn > -0.05
        face_span = (float(sg[on_f].min()), float(sg[on_f].max())) if on_f.any() else (float('nan'), float('nan'))
        edge_face = bool((~on_f).any())
    else:
        face_span, edge_face = (float('nan'), float('nan')), False
    area = 0.5 * abs(np.sum(xo[:, 0] * np.roll(xo[:, 1], -1) - np.roll(xo[:, 0], -1) * xo[:, 1]))
    area_b = 0.5 * abs(np.sum(xi[:, 0] * np.roll(xi[:, 1], -1) - np.roll(xi[:, 0], -1) * xi[:, 1]))
    return dict(lift0=float(lift0), h_actual=float((B - co) @ n_out),
                f_ring_up=float(f_ring[1]), f_ring_out=float(f_ring[0]),
                f_glass_normal=float(-(f_glass @ n_out)), f_glass_inward=float(-f_glass[0]), f_glass_down=float(-f_glass[1]),
                f_wall_out=float(f_wall[0]), f_gasket_down=float(-f_gask[1]), f_ledge_down=float(-f_ledge[1]),
                balance=float(np.abs(tot).max()),
                glass_face_contact_from_corner=face_span, glass_edge_face_touched=edge_face,
                past_bore_edge=float(((xo - B) @ u).max()),          # + = the tube reaches up the glass beyond the ring's inner edge
                above_ring_edge_z=float(xo[:, 1].max() - B[1]),
                lowest_point_above_corner=float(xo[:, 1].min() - co[1]),
                lowest_point_above_gasket=float(xo[:, 1].min() - ci[1]),
                rubber_area=float(area - area_b), bore_area=float(area_b),
                gradmax=s.gradnorm(x), outline=xo.tolist(), bore=xi.tolist(),
                bodies={b.name: (b.v + b.d).tolist() for b in s.bodies})


if __name__ == "__main__":
    # Self-test.  Thin-ring theory for a ring squeezed across a diameter: P = delta E' t^3 / (1.788 Rm^3), E' = 4 mu in
    # plane strain.  A thick ring (t / Rm = 0.4) is softer: Roark's correction with shear gives about 0.77 of that.
    print("Self-test: tube squeezed between two flat plates, mu = 1 MPa (forces in N per mm of tube)")
    for (od, bore, sqs) in ((6.0, 4.0, (0.1, 0.6, 1.8)), (3.0, 2.0, (0.05, 1.0))):
        t, rm = (od - bore) / 2, (od + bore) / 4
        k_thin = 4.0 * t ** 3 / (1.788 * rm ** 3)
        al = t * t / (12 * rm * rm)
        k1, k2 = 1 - al + 1.2 * 3.0 * al, 1 - al
        thick = (np.pi / 4 - 2 / np.pi) / (np.pi * k1 / 4 - 2 * k2 * k2 / np.pi)
        for r in tube_between_plates(od, bore, sqs):
            print("  tube %.0f x %.0f  squeeze %.2f mm (%4.1f %%): force %.4f;  thin ring %.4f, thick ring (Roark) %.4f;  model / thick ring %.2f;  balance %.0e" % (
                od, bore, r['squeeze'], 100 * r['squeeze'] / od, r['force'], k_thin * r['squeeze'], thick * k_thin * r['squeeze'],
                r['force'] / (thick * k_thin * r['squeeze']), r['balance']))
