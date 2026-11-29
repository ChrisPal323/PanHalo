#!/usr/bin/env python3
"""Independent review (2026-11-23): short-circuit of the make-up air recomputed from the fields by particle
tracing, not from stream-function contours (the method of interior_post.makeup_paths).

Mean velocity UMean (iteration average) -> node velocities (area-weighted average of the adjacent cells; zero on
wall nodes) -> linear interpolation on the mesh's own triangulation (no interpolation across solids).
200 seeds just below the make-up inlet face at the midpoints of 200 equal slices of the inlet mass flux (phiMean).
Each path is integrated along its arc length (RK4, step 0.1 mm) until it enters the basket (cone layer or module
region of interior_geom.regions), leaves through the outlet, stalls, or reaches 20 m of path.  Recorded: largest r
and lowest z before the basket.  A path that never gets beyond r 90 mm is a short-circuit (definition of
final_results.md).  Also: share that passes r 120 or goes below the dish (z < -43) before entering the basket."""
import json, math, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.tri as mtri
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import phmesh, phfoam
import interior_geom as ig

case = sys.argv[1] if len(sys.argv) > 1 else 'fix_cpl_Q4'
N = int(sys.argv[2]) if len(sys.argv) > 2 else 200
cdir = os.path.join(FIX, 'cases', case)
t = phmesh.Topo(os.path.join(cdir, 'mesh2d.npz'))
P = json.load(open(os.path.join(cdir, 'params.json')))
p = ig.params()
p.update(P)
td = phfoam.latest_time(cdir)
fU = 'UMean' if os.path.exists(os.path.join(cdir, td, 'UMean')) else 'U'
U = np.asarray(phfoam.Field(os.path.join(cdir, td, fU)).internal_array(t.ncell), float)
fphi = 'phiMean' if os.path.exists(os.path.join(cdir, td, 'phiMean')) else 'phi'
PHI = phfoam.Field(os.path.join(cdir, td, fphi))
ur, uz = U[:, 0], U[:, 2]
nn = len(t.rz)
# node velocities: area-weighted cell average
acc = np.zeros((nn, 3))
for i, c in enumerate(t.cells):
    c = c[c >= 0]
    w = t.c_area[i] if hasattr(t, 'c_area') else 1.0
    acc[c, 0] += w * ur[i]; acc[c, 1] += w * uz[i]; acc[c, 2] += w
vn = acc[:, :2] / np.maximum(acc[:, 2:3], 1e-30)
# zero on wall nodes (no slip); openings keep the cell average
for nm in t.patch_order:
    ty, st, n = t.patches[nm]
    if ty == 'wall':
        e = t.f_edge[st:st + n]
        vn[e.ravel()] = 0.0
tris = []
for c in t.cells:
    c = c[c >= 0]
    for k in range(1, len(c) - 1):
        tris.append((c[0], c[k], c[k + 1]))
X, Z = t.rz[:, 0] * 1e3, t.rz[:, 1] * 1e3
tri = mtri.Triangulation(X, Z, np.array(tris))
fr = mtri.LinearTriInterpolator(tri, vn[:, 0])
fz = mtri.LinearTriInterpolator(tri, vn[:, 1])

def vel(x, z):
    a = np.asarray(fr(x, z).filled(np.nan)); b = np.asarray(fz(x, z).filled(np.nan))
    return a, b

# seeds: equal slices of the inlet mass flux
ty, st, n = t.patches['makeup_inlet']
ph = np.asarray(PHI.patch('makeup_inlet', n=n), float)
rc = t.f_rc[st:st + n] * 1e3
o = np.argsort(rc); rc = rc[o]; q = -ph[o]
e = t.f_edge[st:st + n][o]
r_lo = np.minimum(t.rz[e[:, 0], 0], t.rz[e[:, 1], 0]) * 1e3
r_hi = np.maximum(t.rz[e[:, 0], 0], t.rz[e[:, 1], 0]) * 1e3
cum = np.concatenate([[0.0], np.cumsum(q)])
edges_r = np.concatenate([[r_lo[0]], r_hi])
targets = (np.arange(N) + 0.5) / N * cum[-1]
# linear within each face
seed_r = np.interp(targets, cum, edges_r)
z_in = p['ann_top'] - 0.05
x = seed_r.copy(); z = np.full(N, z_in)
rmax = x.copy(); zmin = z.copy()
state = np.zeros(N, int)   # 0 running, 1 basket, 2 outlet, 3 stalled/out, 4 max length
entry = np.full((N, 2), np.nan)
ds = 0.1
L = np.zeros(N)
d = ig.derived(p)

def in_basket(xx, zz):
    rg = ig.regions(p, xx, zz)
    return rg['module'] | rg['layer']

def step_dir(xx, zz):
    a, b = vel(xx, zz)
    s = np.hypot(a, b)
    return a / np.maximum(s, 1e-12), b / np.maximum(s, 1e-12), s

for it in range(200000):
    act = state == 0
    if not act.any():
        break
    xa, za = x[act], z[act]
    k1r, k1z, s1 = step_dir(xa, za)
    k2r, k2z, _ = step_dir(xa + 0.5 * ds * k1r, za + 0.5 * ds * k1z)
    k3r, k3z, _ = step_dir(xa + 0.5 * ds * k2r, za + 0.5 * ds * k2z)
    k4r, k4z, _ = step_dir(xa + ds * k3r, za + ds * k3z)
    nx = xa + ds / 6 * (k1r + 2 * k2r + 2 * k3r + k4r)
    nz = za + ds / 6 * (k1z + 2 * k2z + 2 * k3z + k4z)
    bad = ~np.isfinite(nx) | ~np.isfinite(nz) | (s1 < 1e-6)
    idx = np.nonzero(act)[0]
    x[idx] = np.where(bad, xa, nx); z[idx] = np.where(bad, za, nz)
    L[idx] += ds
    st_ = state[idx]
    st_[bad] = 3
    ib = in_basket(x[idx], z[idx]) & ~bad
    st_[ib] = 1
    entry[idx[ib]] = np.column_stack([x[idx[ib]], z[idx[ib]]])
    outl = (x[idx] < p['chim_ri']) & (z[idx] > d['hc_bot'])
    st_[outl & ~ib] = 2
    st_[(L[idx] > 20000) & (st_ == 0)] = 4
    state[idx] = st_
    run = idx[st_ == 0]
    rmax[idx[~ib]] = np.maximum(rmax[idx[~ib]], x[idx[~ib]])
    zmin[idx[~ib]] = np.minimum(zmin[idx[~ib]], z[idx[~ib]])

w = np.full(N, 1.0 / N)
res = dict(case=case, method='RK4 particle tracing in arc length through UMean (node-interpolated on the mesh triangulation, no-slip wall nodes), %d equal-mass seeds below the hub-annulus inlet' % N,
           n=N, end_state_counts={k: int((state == v).sum()) for k, v in (('basket', 1), ('outlet', 2), ('stalled', 3), ('max_length', 4), ('running', 0))},
           short_circuit_rmax_below_90_pct=float(100 * np.sum(w * (rmax < 90))),
           rmax_below_80_pct=float(100 * np.sum(w * (rmax < 80))), rmax_below_100_pct=float(100 * np.sum(w * (rmax < 100))),
           rmax_below_110_pct=float(100 * np.sum(w * (rmax < 110))),
           beyond_r120_pct=float(100 * np.sum(w * (rmax >= 120))),
           below_dish_pct=float(100 * np.sum(w * (zmin < p['dish_z']))),
           r120_or_below_dish_pct=float(100 * np.sum(w * ((rmax >= 120) | (zmin < p['dish_z'])))),
           lowest_z_mm=float(np.nanmin(zmin)), pan_floor_z_mm=float(d['z_floor']),
           lowest_above_pan_floor_mm=float(np.nanmin(zmin) - d['z_floor']),
           median_path_length_mm=float(np.median(L)),
           seeds_short=[[float(a), float(b), float(c), int(s_)] for a, b, c, s_ in zip(seed_r, rmax, zmin, state) if b < 90 or s_ != 1])
print(json.dumps(res, indent=1))
json.dump(dict(res, rmax=rmax.tolist(), zmin=zmin.tolist(), seed_r=seed_r.tolist(), state=state.tolist(), entry=entry.tolist()),
          open(os.path.join(FIX, 'review', 'shortcircuit_%s.json' % case), 'w'), indent=1)
