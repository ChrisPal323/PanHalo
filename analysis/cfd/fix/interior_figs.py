#!/usr/bin/env python3
"""
PanHalo V2 - INTERIOR fix study: pathlines and figures.

    python3 interior_figs.py WINNER [--case NAME ...]

* interior_before_after.png : speed with make-up (white) and fume (amber) pathlines, the failed final geometry
  (cases/final_Q4, pathlines from final/streamlines_medium.json, same method) next to the winner.
* fix/figs/<case>_velocity.png / _temperature.png / _fume.png : field figures of any fix_int case.
* fix/streamlines_<case>.json : pathlines of a fix_int case.

Pathlines: RK4 through the iteration-averaged mean velocity (final_report.Field2D: linear interpolation on the
mesh, no-slip walls), 0.4 mm steps; make-up seeds at equal mass shares across the hub annulus (z +3.4), fume seeds
1.5 mm above the pan floor (r 5-120 mm).  Same method as final/streamlines_medium.json.
"""
import argparse
import json
import math
import os
import sys

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)

import phgeom  # noqa: E402
import phpost  # noqa: E402

FINAL_SOLIDS = phgeom.final_solids          # keep the originals before interior_run.install() patches them
FINAL_DERIVED = phgeom.final_derived

import final_report  # noqa: E402
import interior_geom as ig  # noqa: E402
import interior_run  # noqa: E402

CASES = os.path.join(FIX, 'cases')
FIGS = os.path.join(FIX, 'figs')
INK, MUT, SOLID = '#1d1d1b', '#6b6a66', '#d9d8d2'


def trace(F, is_out, r0, z0, ds=0.4, max_len=4000.0, max_time=12.0, max_loops=2):
    """final_report.trace with a geometry-specific outlet test."""
    pts, spd = [(r0, z0)], []
    x = np.array([r0, z0], float)
    tt, L = 0.0, 0.0
    u = F(*x)
    if u is None:
        return None
    spd.append(float(np.hypot(*u)))
    ang0, turns, reason = None, 0.0, 'max_time'
    while L < max_len and tt < max_time:
        k1 = F(*x)
        if k1 is None or np.hypot(*k1) < 1e-4:
            reason = 'stagnation' if k1 is not None else 'boundary'
            break
        dx = None
        for frac in (1.0, 0.5, 0.25, 0.125, 0.0625):
            h = frac * ds / np.hypot(*k1) * 1e-3
            k2 = F(*(x + 0.5 * h * k1 * 1e3))
            k3 = F(*(x + 0.5 * h * k2 * 1e3)) if k2 is not None else None
            k4 = F(*(x + h * k3 * 1e3)) if k3 is not None else None
            if k4 is not None and F(*(x + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0 * 1e3)) is not None:
                dx = h * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0 * 1e3
                break
        if dx is None:
            reason = 'boundary'
            break
        x = x + dx
        tt += h
        L += float(np.hypot(*dx))
        u = F(*x)
        if u is None:
            reason = 'boundary'
            break
        pts.append((float(x[0]), float(x[1])))
        spd.append(float(np.hypot(*u)))
        a = math.atan2(dx[1], dx[0])
        if ang0 is not None:
            turns += ((a - ang0 + math.pi) % (2 * math.pi) - math.pi) / (2 * math.pi)
        ang0 = a
        if abs(turns) > max_loops + 0.25:
            reason = 'recirculating'
            break
        if is_out(x):
            reason = 'outlet'
            break
    return dict(points=np.array(pts), speed=np.array(spd), time=tt, length=L, end=reason, turns=turns)


def streamlines(name, n_makeup=15, n_fume=15, write=True, out_dir=None):
    interior_run.install()
    case = name if os.path.isabs(name) else os.path.join(CASES, name)
    name = os.path.basename(case)
    p = interior_run.load_params(case)
    F = final_report.Field2D(case, p)
    t = F.t
    d = ig.derived(p)
    out = []

    def is_out(x):          # reached the pack (captured: it can only go on through the cartridge)
        return x[0] < p['pack_r'] - 0.5 and p['pack_bot_z'] + 0.5 < x[1] < p['pack_top_z']
    phi = F.c.lat('phi')
    sl_ = t.patch_slice('makeup_inlet')
    rr = t.f_rc[sl_] * 1e3
    o = np.argsort(rr)
    cum = np.concatenate([[0], np.cumsum(-phi[sl_][o])])
    edges = np.concatenate([[p['ann_ri']], 0.5 * (rr[o][1:] + rr[o][:-1]), [p['ann_ro']]])
    for k in range(n_makeup):
        q = (k + 0.5) / n_makeup * cum[-1]
        r0 = float(np.interp(q, cum, edges))
        res = trace(F, is_out, r0, p['ann_top'] - 0.3, max_time=10.0)
        if res is None:
            continue
        P, S = final_report.resample(res)
        out.append(dict(kind='makeup', seed_mass_fraction=round((k + 0.5) / n_makeup, 4), end=res['end'],
                        travel_time_s=round(res['time'], 3), points=[[round(a, 2), round(b, 2)] for a, b in P],
                        speed_m_s=[round(float(v), 4) for v in S]))
    for k in range(n_fume):
        r0 = 5.0 + (p['R_floor'] - 10.0) * k / (n_fume - 1)
        res = trace(F, is_out, r0, d['z_floor'] + 1.5, max_time=12.0, max_loops=2)
        if res is None:
            continue
        P, S = final_report.resample(res)
        out.append(dict(kind='fume', seed_r_mm=round(r0, 2), end=res['end'], travel_time_s=round(res['time'], 3),
                        points=[[round(a, 2), round(b, 2)] for a, b in P], speed_m_s=[round(float(v), 4) for v in S]))
    meta = dict(case=name, frame='r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up',
                field='iteration-averaged mean velocity (meridional components; no swirl in this axisymmetric model)',
                method='RK4 along the mean velocity (linear interpolation on the mesh, no-slip walls), 0.4 mm steps, resampled by arc length to <= 120 points',
                seeds='make-up: hub annulus inlet (z +3.4), equal shares of its mass flow; fume: 1.5 mm above the pan floor, r 5..120 mm',
                end_codes=dict(outlet='reached the pleat pack (captured)', recirculating='circled more than twice in a closed mean-flow cell (the mean flow alone does not carry it out; turbulent mixing does)',
                               max_time='travel time limit reached', boundary='left the interpolation domain at a wall', stagnation='mean velocity below 0.1 mm/s'),
                count=dict(makeup=sum(1 for s in out if s['kind'] == 'makeup'), fume=sum(1 for s in out if s['kind'] == 'fume')))
    if write:
        with open(os.path.join(out_dir or FIX, 'streamlines_%s.json' % name), 'w') as fh:
            json.dump(dict(meta=meta, streamlines=out), fh, separators=(',', ':'))
    return out


def _panel(ax, case, p, solids, lines, norm, title, porous_keys=('pack', 'honeycomb', 'layer'), xl=(0.0, 172.0), yl=None):
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Polygon
    import phplot
    c = phpost.Case(case, p, mean=True)
    t = c.t
    polys = phplot._polys(t)
    U = np.linalg.norm(c.cell('U'), axis=1)
    pc = PolyCollection(polys, array=U, cmap='viridis', norm=norm, edgecolors='face', linewidths=0.15)
    ax.add_collection(pc)
    for k, v in solids.items():
        if k == 'ring':
            continue
        for pg in (v if isinstance(v[0][0], (list, tuple)) else [v]):
            if k in porous_keys:
                ax.add_patch(Polygon(np.array(pg, float), closed=True, facecolor='none', edgecolor=INK, linewidth=0.7,
                                     linestyle=(0, (2, 1.5)), zorder=6))
            else:
                ax.add_patch(Polygon(np.array(pg, float), closed=True, facecolor=SOLID, edgecolor=INK, linewidth=0.8, zorder=6))
    for sl in lines:
        P = np.array(sl['points'])
        if len(P) < 2:
            continue
        col = 'white' if sl['kind'] == 'makeup' else '#ffb000'
        ax.plot(P[:, 0], P[:, 1], color=col, lw=0.8, alpha=0.95, zorder=5)
        if len(P) > 12:
            for i in (len(P) // 4, len(P) // 2):
                ax.annotate('', xy=P[i + 1], xytext=P[i], arrowprops=dict(arrowstyle='-|>', color=col, lw=0.8, mutation_scale=8), zorder=5)
    ax.set_xlim(*xl)
    ax.set_ylim(*yl)
    ax.set_aspect('equal')
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
    ax.set_xlabel('r (mm)', color=MUT)
    ax.set_ylabel('z (mm)', color=MUT)
    ax.tick_params(colors=MUT, labelsize=8)
    ax.set_title(title, loc='left', fontsize=10, color=INK)
    return pc


def before_after(win, out=None, vmax=None):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import Normalize
    fcase = os.path.join(CFD, 'cases', 'final_Q4')
    pf = phgeom.params(**json.load(open(os.path.join(fcase, 'params.json'))))
    sol_f = FINAL_SOLIDS(pf)
    lines_f = json.load(open(os.path.join(CFD, 'final', 'streamlines_medium.json')))['streamlines']
    mf = json.load(open(os.path.join(fcase, 'metrics.json')))
    interior_run.install()
    wcase = os.path.join(CASES, win)
    pw = interior_run.load_params(wcase)
    sol_w = ig.solids(pw)
    sf = os.path.join(FIX, 'streamlines_%s.json' % win)
    lines_w = json.load(open(sf))['streamlines'] if os.path.exists(sf) else streamlines(win)
    mw = json.load(open(os.path.join(wcase, 'metrics.json')))
    if vmax is None:
        vmax = 4.0
    norm = Normalize(0, vmax)
    zf = min(FINAL_DERIVED(pf)['z_floor'], ig.derived(pw)['z_floor']) - 6.0
    yl = (zf, 12.0)
    fig = plt.figure(figsize=(16.0, 7.8), dpi=150)
    ax1 = fig.add_axes([0.045, 0.115, 0.43, 0.71])
    ax2 = fig.add_axes([0.515, 0.115, 0.43, 0.71])
    _panel(ax1, fcase, pf, sol_f, lines_f, norm,
           'Before: failed final geometry (final_Q4), Medium 4 L/s\nshort-circuit %.0f %% of the fresh air; dome flushed by %.2f L/s (air change %.0f s);\n'
           'smoke at the glass %.1f x the exhaust level; glass %.0f / %.0f C'
           % (mf['short_circuit_pct'], mf['Q_effective_dome_Ls'], mf['air_change_time_effective_s'], mf['s_glass_areaavg'],
              mf['T_glass_areaavg_C'], mf['T_glass_max_C']), porous_keys=('pack',), yl=yl)
    lab = {'fix_int_step50w': 'inboard step at r 50, wide cone', 'fix_int_step50': 'inboard step at r 50', 'fix_int_base': '10.2 baseline'}.get(win, win)
    pc = _panel(ax2, wcase, pw, sol_w, lines_w, norm,
                'After: %s (%s), Medium 4 L/s\nshort-circuit %.1f %%; dome flushed by %.2f L/s (air change %.1f s);\n'
                'smoke at the glass %.2f x the exhaust level; glass %.0f / %.0f C'
                % (lab, win, mw['short_circuit_pct'], mw['Q_effective_dome_Ls'], mw['air_change_time_effective_s'], mw['s_glass_areaavg'],
                   mw['T_glass_areaavg_C'], mw['T_glass_max_C']), yl=yl)
    kw = dict(fontsize=8.5, color='white', zorder=8, ha='left')
    ax1.annotate('fresh air turns straight\ninto the basket band', xy=(73.5, -24.0), xytext=(60, -60), arrowprops=dict(arrowstyle='-|>', color='white', lw=0.8), **kw)
    ax2.annotate('2 mm nozzle at r 76:\njet stays on the glass to the rim', xy=(100, -29.5), xytext=(66, -50), arrowprops=dict(arrowstyle='-|>', color='white', lw=0.8), **kw)
    d_ = ig.derived(pw)
    ob = d_['layer'][1]
    ax2.annotate('perforated cone\n(dirty-air entry)', xy=(ob[0] + 3.0, ob[1] + 3.5), xytext=(10, -62), arrowprops=dict(arrowstyle='-|>', color='white', lw=0.8), **kw)
    cax = fig.add_axes([0.958, 0.25, 0.010, 0.5])
    cb = fig.colorbar(pc, cax=cax, extend='max')
    cb.set_label('mean speed (m/s)', color=INK, fontsize=9)
    cb.outline.set_visible(False)
    cb.ax.tick_params(colors=MUT, labelsize=8)
    fig.text(0.045, 0.955, 'PanHalo V2 dome interior, half section (axisymmetric RANS, iteration-averaged)', fontsize=12, color=INK)
    fig.text(0.045, 0.925, 'White: make-up (fresh) air pathlines from the hub annulus, 15 equal mass shares.  Amber: fume pathlines from 1.5 mm above the pan floor.  '
             'Grey: solid parts; dashed: porous parts (pleat pack, honeycomb, perforated cone).', fontsize=8.5, color=MUT)
    fig.text(0.045, 0.012, 'Frame: r, z in mm, z = 0 at the glass top at the hole edge (r 46).  Pan floor 230 C, wall 180 C, seated rim (0.1 L/s seepage), room 25 C.  '
             'Pathlines follow the mean flow; turbulent mixing across them is not shown.', fontsize=8, color=MUT)
    out = out or os.path.join(FIX, 'interior_before_after.png')
    fig.savefig(out, dpi=150, facecolor='white')
    plt.close(fig)
    return out


def field_figs(name, lines=None, figdir=None):
    """Speed (with pathlines), temperature and fume of one fix_int case into fix/figs/."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.colors import LogNorm, Normalize
    from matplotlib.patches import Polygon
    import phplot
    interior_run.install()
    os.makedirs(FIGS, exist_ok=True)
    case = name if os.path.isabs(name) else os.path.join(CASES, name)
    name = os.path.basename(case)
    p = interior_run.load_params(case)
    c = phpost.Case(case, p, mean=True)
    t = c.t
    polys = phplot._polys(t)
    sol = ig.solids(p)
    d = ig.derived(p)
    if lines is None:
        sf = os.path.join(FIX, 'streamlines_%s.json' % name)
        lines = json.load(open(sf))['streamlines'] if os.path.exists(sf) else []
    xl, yl = (0.0, 172.0), (d['z_floor'] - 8.0, 12.0)
    U = np.linalg.norm(c.cell('U'), axis=1)
    T = c.cell('T') - 273.15
    s = c.cell('s')

    def base(values, cmap, norm, label, fname, ticks=None, fmt=None, draw=False):
        fig = plt.figure(figsize=(12.0, 12.0 * (yl[1] - yl[0]) / (xl[1] - xl[0]) * 0.86 + 0.7), dpi=130)
        ax = fig.add_axes([0.055, 0.08, 0.80, 0.86])
        pc = PolyCollection(polys, array=values, cmap=cmap, norm=norm, edgecolors='face', linewidths=0.15)
        ax.add_collection(pc)
        for k, v in sol.items():
            if k == 'ring':
                continue
            if k in ('pack', 'honeycomb', 'layer'):
                ax.add_patch(Polygon(np.array(v, float), closed=True, facecolor='none', edgecolor=INK, linewidth=0.7, linestyle=(0, (2, 1.5)), zorder=6))
            else:
                ax.add_patch(Polygon(np.array(v, float), closed=True, facecolor=SOLID, edgecolor=INK, linewidth=0.9, zorder=6))
        if draw:
            for sl in lines:
                P = np.array(sl['points'])
                if len(P) < 2:
                    continue
                col = 'white' if sl['kind'] == 'makeup' else '#ffb000'
                ax.plot(P[:, 0], P[:, 1], color=col, lw=0.8, alpha=0.9, zorder=5)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect('equal')
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
        ax.set_xlabel('r (mm)', color=MUT)
        ax.set_ylabel('z (mm)', color=MUT)
        ax.set_title('%s (%s): %s' % (name, p.get('variant', ''), label), loc='left', fontsize=10)
        cax = fig.add_axes([0.875, 0.25, 0.018, 0.55])
        cb = fig.colorbar(pc, cax=cax, ticks=ticks)
        cb.outline.set_visible(False)
        if fmt:
            cb.ax.set_yticklabels([fmt(x) for x in ticks])
        fig.savefig(os.path.join(figdir or FIGS, fname), dpi=130, facecolor='white')
        plt.close(fig)
    vmax = float(np.ceil(np.percentile(U, 99.8) * 2) / 2)
    base(U, 'viridis', Normalize(0, vmax), 'mean speed (m/s); white: make-up paths, amber: fume paths', '%s_velocity.png' % name,
         ticks=list(np.arange(0, vmax + 1e-9, 0.5)), draw=True)
    tmax = max(120.0, float(np.ceil(np.percentile(T, 99.9) / 10) * 10))
    base(T, 'inferno', Normalize(25, tmax), 'gas temperature (C)', '%s_temperature.png' % name,
         ticks=[x for x in (25, 50, 75, 100, 125, 150, 175, 200, 225) if x <= tmax])
    base(np.clip(s, 1e-3, None), 'magma', LogNorm(1e-2, 100), 'fume (1 = fully mixed exhaust)', '%s_fume.png' % name,
         ticks=[0.01, 0.1, 1, 10, 100], fmt=lambda x: '%g' % x)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('winner', nargs='?')
    ap.add_argument('--case', nargs='*', default=[])
    ap.add_argument('--vmax', type=float, default=None)
    a = ap.parse_args()
    for nm in a.case:
        ls = streamlines(nm)
        field_figs(nm, ls)
        print('figures for', nm)
    if a.winner:
        if not os.path.exists(os.path.join(FIX, 'streamlines_%s.json' % a.winner)):
            streamlines(a.winner)
        print(before_after(a.winner, vmax=a.vmax))
