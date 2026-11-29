#!/usr/bin/env python3
"""
Figures for the exterior fix study: exhaust tracer, failed geometry vs recommended drum, side by side.

    python3 ext_figs.py BEFORE_CASE AFTER_CASE [--out exterior_before_after.png]
"""
import argparse
import json
import math
import os
import sys

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, FIX)
sys.path.insert(0, os.path.dirname(FIX))

import ext_fix   # noqa: E402
import phgeom    # noqa: E402
import phplot    # noqa: E402
import phpost    # noqa: E402

INK, INK2, MUT = '#0b0b0b', '#52514e', '#8a8984'
SURF = '#fcfcfb'
SOLID, SOLID_EDGE = '#d9d8d2', '#52514e'
# single-hue sequential ramp (blue, light -> dark), near-surface start for "no exhaust"
RAMP = ['#f4f8fd', '#cde2fb', '#9ec5f4', '#6da7ec', '#3987e5', '#256abf', '#184f95', '#0d366b']


def solid_polys(p, e):
    """Lid parts above the glass (puck/drum, neck, head) as one polygon from the domain outline, plus glass, rim, pan."""
    G = phgeom.FinalGlass(p)
    L = ext_fix.outline(p, e)[0]
    pts = [(r, z) for (r, z, nm) in L]
    # from the head top on the axis to the point where the outline reaches the glass top
    i0 = next(i for i, (r, z, nm) in enumerate(L) if nm == 'head' and r < 1e-9)
    i1 = next(i for i, (r, z, nm) in enumerate(L) if nm == 'glass_top')
    poly = pts[i0:i1 + 1]
    r_end = poly[-1][0]
    poly += [(r, G.top(r)) for r in np.linspace(r_end, p['g_hole'], 12)] + [(0.0, 0.0)]
    S = phgeom.final_solids(p)
    out = dict(lid=poly, glass=S['glass'], rim=S['rim'], pan=S['pan'])
    return out


def node_values(t, v):
    nn = len(t.rz)
    acc = np.zeros(nn)
    wt = np.zeros(nn)
    for i, cc in enumerate(t.cells):
        cc = cc[cc >= 0]
        acc[cc] += v[i] * t.c_area[i]
        wt[cc] += t.c_area[i]
    return acc / np.maximum(wt, 1e-300)


def load(name):
    case = os.path.join(ext_fix.CASES, name)
    st = json.load(open(os.path.join(case, 'ext_setup.json')))
    m = json.load(open(os.path.join(case, 'metrics.json')))
    p = ext_fix.base_p()
    c = phpost.Case(case, p, mean=True)
    return dict(name=name, st=st, m=m, p=p, c=c, e=st['e'])


def before_after(before, after, out, titles=None, xl=(0.0, 175.0), yl=(-40.0, 110.0)):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.colors import LinearSegmentedColormap, LogNorm
    from matplotlib.patches import Polygon
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
    cmap = LinearSegmentedColormap.from_list('seqblue', RAMP)
    cmap.set_under(RAMP[0])
    norm = LogNorm(1e-3, 1.0)
    cases = [load(before), load(after)]
    w = 15.0
    h = w / 2 * (yl[1] - yl[0]) / (xl[1] - xl[0]) * 0.92 + 2.2
    fig = plt.figure(figsize=(w, h), dpi=150, facecolor=SURF)
    axes = [fig.add_axes([0.045, 0.16, 0.425, 0.70]), fig.add_axes([0.505, 0.16, 0.425, 0.70])]
    for k, (ax, C) in enumerate(zip(axes, cases)):
        t, c = C['c'].t, C['c']
        s = np.clip(c.cell('s'), 1e-4, None)
        tri = phplot._triangulation(t)
        # smooth shading: log10 of the tracer interpolated to the mesh nodes (area-weighted mean of the adjacent cells)
        pc = ax.tripcolor(tri, node_values(t, np.log10(s)), shading='gouraud', cmap=cmap, vmin=-3.0, vmax=0.0, rasterized=True)
        # mean-flow streamlines: contours of the Stokes stream function
        psi, _ = c.stream_function()
        md = C['m']['mdot_reveal_gs'] * 1e-3
        lev = np.arange(-12, 13) * 0.25 * md
        try:
            ax.tricontour(tri, psi, levels=lev, colors=INK2, linewidths=0.45, alpha=0.75)
        except Exception:     # noqa: BLE001
            pass
        for nm, pg in solid_polys(C['p'], C['e']).items():
            ax.add_patch(Polygon(np.array(pg, float), closed=True, facecolor=SOLID, edgecolor=SOLID_EDGE, linewidth=0.8, zorder=6))
        e = C['e']
        # mark the outlet (seam / reveal) and the fresh-air inlet
        r0 = e['puck_r']
        zr = 0.5 * (e['rev_bot'] + e['rev_top'])
        ax.annotate('clean-air outlet', xy=(r0 + 0.5, zr), xytext=(r0 + 24, zr + 26), color=INK, fontsize=9,
                    arrowprops=dict(arrowstyle='-', color=INK, lw=0.7), zorder=8)
        if e['geometry'] == 'failed':
            zi = 0.5 * (e['gap_bot'] + e['gap_top'])
            xy = (r0 + 0.5, zi)
        else:
            G = phgeom.FinalGlass(C['p'])
            xy = (r0 + 0.8, 0.5 * (G.top(r0) + e['foot_z']))
        ax.annotate('fresh-air inlet', xy=xy, xytext=(r0 + 30, xy[1] - 24), color=INK, fontsize=9,
                    arrowprops=dict(arrowstyle='-', color=INK, lw=0.7), zorder=8)
        m = C['m']
        if e['geometry'] == 'drum' and m.get('exposure'):
            sh = m['exposure']['shell_5mm_around_head']
            ax.text(4, 104, 'warm bubble round the head:\nabout %.0f %% exhaust, about %.0f °C' % (100 * sh['s_max'], sh['T_mean_C']),
                    color='white', fontsize=8.5, va='top', zorder=8)
        ttl = titles[k] if titles else C['st']['label']
        ax.set_title(ttl, loc='left', color=INK, fontsize=11.5, pad=26)
        ax.text(0.0, 1.015, '%.0f %% of the exhaust is drawn back into the inlet; make-up air %.0f °C (exhaust %.0f °C)'
                % (m['recirc_pct_of_exhaust'], m['T_makeup_C'], m['T_exh_C']), transform=ax.transAxes, color=INK2, fontsize=9.5)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect('equal')
        ax.set_facecolor(SURF)
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
        for sp in ('left', 'bottom'):
            ax.spines[sp].set_color(MUT)
        ax.tick_params(colors=INK2, labelsize=8.5)
        ax.set_xlabel('r, distance from the lid axis (mm)', color=INK2)
        if k == 0:
            ax.set_ylabel('z, height above the glass at the hole edge (mm)', color=INK2)
    cax = fig.add_axes([0.945, 0.26, 0.012, 0.50])
    cb = fig.colorbar(pc, cax=cax, ticks=[-3, -2, -1, 0], extend='min')
    cb.ax.set_yticklabels(['0.1 %', '1 %', '10 %', '100 %'])
    cb.set_label('share of exhaust in the air', color=INK)
    cb.outline.set_visible(False)
    cb.ax.tick_params(colors=INK2, labelsize=8.5)
    fig.text(0.045, 0.058, 'Axisymmetric RANS, still room air, Medium (4.0 L/s out, 3.9 L/s in), 70 °C exhaust, swept-dome glass. Grey lines: '
             'mean-flow streamlines (equal steps of 25 % of the exhaust flow).', color=INK2, fontsize=8.5)
    fig.text(0.045, 0.035, 'Lid parts in grey; the white pocket inside the drum is the make-up path down to the hub.', color=INK2, fontsize=8.5)
    fig.text(0.045, 0.012, 'Before: the captured pattern (the failed geometry can also settle in the escaped one). After: started from the '
             'captured pattern of the 10° drum; it let go. Model estimate, not a measurement.', color=INK2, fontsize=8.5)
    fig.savefig(out, dpi=150, facecolor=SURF)
    plt.close(fig)


def field_panels(names, out, field='s', xl=(0.0, 175.0), yl=(-40.0, 110.0), ncol=3):
    """Working figure: tracer (or T) of several cases (not a deliverable)."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.colors import LinearSegmentedColormap, LogNorm, Normalize
    from matplotlib.patches import Polygon
    n = len(names)
    nr = int(math.ceil(n / ncol))
    fig, axs = plt.subplots(nr, ncol, figsize=(6 * ncol, 5.2 * nr), dpi=90, squeeze=False)
    for ax in axs.flat[n:]:
        ax.axis('off')
    for ax, nm in zip(axs.flat, names):
        C = load(nm)
        t, c = C['c'].t, C['c']
        if field == 's':
            v = np.clip(c.cell('s'), 1e-4, None)
            cmap, norm = LinearSegmentedColormap.from_list('b', RAMP), LogNorm(1e-3, 1)
        elif field == 'T':
            v = c.cell('T') - 273.15
            cmap, norm = 'inferno', Normalize(25, 75)
        else:
            U = c.cell('U')
            v = np.hypot(U[:, 0], U[:, 2])
            cmap, norm = 'viridis', Normalize(0, 3)
        pc = PolyCollection(phplot._polys(t), array=v, cmap=cmap, norm=norm, edgecolors='face', linewidths=0.1)
        ax.add_collection(pc)
        psi, _ = c.stream_function()
        md = C['m']['mdot_reveal_gs'] * 1e-3
        ax.tricontour(phplot._triangulation(t), psi, levels=np.arange(-12, 13) * 0.25 * md, colors='k', linewidths=0.4)
        for k, pg in solid_polys(C['p'], C['e']).items():
            ax.add_patch(Polygon(np.array(pg, float), closed=True, facecolor='#ccc', edgecolor='k', linewidth=0.6, zorder=6))
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect('equal')
        ax.set_title('%s: %.1f %% back, makeup %.1f C' % (nm, C['m']['recirc_pct_of_exhaust'], C['m']['T_makeup_C']), fontsize=9)
        fig.colorbar(pc, ax=ax, shrink=0.7)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('before')
    ap.add_argument('after')
    ap.add_argument('--out', default=os.path.join(FIX, 'exterior_before_after.png'))
    a = ap.parse_args()
    before_after(a.before, a.after, a.out)
