#!/usr/bin/env python3
"""
Figures of the gas exterior study, in the style of the fix study (fix/ext_figs.py): side-by-side panels of the
half section (r, z in mm, document frame), smooth shading of the field, mean-flow streamlines (stream function),
lid parts, pan and burner in grey.

    python3 gas_figs.py temperature CASE [CASE ...] --out gas_temperature.png --titles "..." "..."
    python3 gas_figs.py flamegas    CASE [CASE ...] --out gas_flamegas.png
"""
import argparse
import json
import os
import sys

import numpy as np

GAS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GAS)
import gas_ext as GE      # noqa: E402
import phgeom             # noqa: E402
import phplot             # noqa: E402
import phpost             # noqa: E402

INK, INK2, MUT = '#0b0b0b', '#52514e', '#8a8984'
SURF = '#fcfcfb'
SOLID, SOLID_EDGE = '#d9d8d2', '#52514e'
BURNER = '#ecebe6'
# single-hue sequential ramps, light -> dark (blue as the fix study's tracer figure; orange for temperature)
RAMP_BLUE = ['#f4f8fd', '#cde2fb', '#9ec5f4', '#6da7ec', '#3987e5', '#256abf', '#184f95', '#0d366b']
RAMP_ORANGE = ['#fdf6f0', '#fde0c8', '#fbc29b', '#f89f68', '#f47230', '#d4561a', '#a33f10', '#6e2a0a']


def node_values(t, v):
    nn = len(t.rz)
    acc = np.zeros(nn)
    wt = np.zeros(nn)
    for i, cc in enumerate(t.cells):
        cc = cc[cc >= 0]
        acc[cc] += v[i] * t.c_area[i]
        wt[cc] += t.c_area[i]
    return acc / np.maximum(wt, 1e-300)


def solid_polys(p, e):
    G = phgeom.FinalGlass(p)
    L = GE.outline_gas(p, e)[0]
    pts = [(r, z) for (r, z, nm) in L]
    i0 = next(i for i, (r, z, nm) in enumerate(L) if nm == 'head' and r < 1e-9)
    i1 = next(i for i, (r, z, nm) in enumerate(L) if nm == 'glass_top')
    lid = pts[i0:i1 + 1]
    r_end = lid[-1][0]
    lid += [(r, G.top(r)) for r in np.linspace(r_end, p['g_hole'], 12)] + [(0.0, 0.0)]
    S = phgeom.final_solids(p)
    out = dict(lid=lid, glass=S['glass'], rim=S['rim'], pan=S['pan'])
    # deflector ring (options): the outline points of the 'deflector' segments, closed
    dpts = [(r, z) for i, (r, z, nm) in enumerate(L) if nm == 'deflector']
    if dpts:
        j = max(i for i, (r, z, nm) in enumerate(L) if nm == 'deflector')
        dpts.append((L[j + 1][0], L[j + 1][1]))
        out['deflector'] = dpts
    for j, Lh in enumerate(GE.outline_gas(p, e)[1:]):
        out['visor%d' % j] = [(r, z) for (r, z, nm) in Lh]
    d = phgeom.final_derived(p)
    if e['hob'] == 'gas':
        zpb = d['z_floor'] - 3.0
        zh = zpb - e['hob_drop']
        out['burner'] = [(0.0, zh), (e['r_box'], zh), (e['r_box'], zpb), (0.0, zpb)]
    return out


def load(name):
    case = os.path.join(GE.CASES, name)
    m = json.load(open(os.path.join(case, 'metrics.json')))
    e = GE.case_params(name)
    p = GE.base_p()
    c = phpost.Case(case, p, mean=True)
    return dict(name=name, m=m, p=p, c=c, e=e)


def panels(kind, names, out, titles=None, xl=(0.0, 235.0), yl=(-165.0, 150.0), note=None, ncol=None):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.patches import Polygon
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
    cases = [load(n) for n in names]
    n = len(cases)
    ncol = min(n, ncol or n)
    nrow = (n + ncol - 1) // ncol
    aspect = (yl[1] - yl[0]) / (xl[1] - xl[0])
    pw_in = 6.4
    ph_in = pw_in * aspect
    top_in, row_gap_in, foot_in = 0.6, 1.45, 1.75
    w = pw_in * ncol + 0.8 * (ncol - 1) + 2.2
    h = top_in + nrow * (ph_in + row_gap_in) + foot_in
    fig = plt.figure(figsize=(w, h), dpi=150, facecolor=SURF)
    axes = []
    for k in range(n):
        rr, cc = divmod(k, ncol)
        x0 = (0.7 + cc * (pw_in + 0.8)) / w
        y0 = (h - top_in - row_gap_in - rr * (ph_in + row_gap_in) - ph_in) / h
        axes.append(fig.add_axes([x0, y0, pw_in / w, ph_in / h]))
    left = 0.7 / w
    if kind == 'temperature':
        cmap = LinearSegmentedColormap.from_list('seqorange', RAMP_ORANGE)
        vmin, vmax = 25.0, 225.0
        cmap.set_over(RAMP_ORANGE[-1])
    else:
        cmap = LinearSegmentedColormap.from_list('seqblue', RAMP_BLUE)
        cmap.set_under(RAMP_BLUE[0])
        vmin, vmax = -3.0, 0.0
    pc = None
    for k, (ax, C) in enumerate(zip(axes, cases)):
        t, c = C['c'].t, C['c']
        tri = phplot._triangulation(t)
        if kind == 'temperature':
            v = c.cell('T') - 273.15
            pc = ax.tripcolor(tri, node_values(t, v), shading='gouraud', cmap=cmap, vmin=vmin, vmax=vmax, rasterized=True)
        else:
            # flame gas including the share that has passed through the lid (exact superposition, see gas_ext.metrics)
            v = np.log10(np.clip(c.cell('sf') + C['m'].get('sf_in_exhaust', 0.0) * c.cell('s'), 1e-4, None))
            pc = ax.tripcolor(tri, node_values(t, v), shading='gouraud', cmap=cmap, vmin=vmin, vmax=vmax, rasterized=True)
        psi, _ = c.stream_function()
        md = C['m']['mdot_reveal_gs'] * 1e-3
        lev = np.arange(-40, 41) * 0.5 * md
        try:
            ax.tricontour(tri, psi, levels=lev, colors=INK2, linewidths=0.4, alpha=0.7)
        except Exception:     # noqa: BLE001
            pass
        for nm, pg in solid_polys(C['p'], C['e']).items():
            fc = BURNER if nm == 'burner' else SOLID
            ax.add_patch(Polygon(np.array(pg, float), closed=True, facecolor=fc, edgecolor=SOLID_EDGE, linewidth=0.8, zorder=6))
        e, m = C['e'], C['m']
        if e['hob'] == 'gas':
            ax.text(4, -150, 'burner and flames\n(not modelled: the flue gas\nenters at the pan edge)', color=INK2, fontsize=7.5, zorder=8)
        r0 = e['puck_r']
        G = phgeom.FinalGlass(C['p'])
        if e['intake'] == 'top':
            xy = (e['head_r'] + 0.5, 0.5 * sum(e['top_slot']))
        elif e['intake'] == 'visor':
            vv = e['visor']
            xy = ((0.5 * (vv['r_in'] + vv.get('r_in2', vv['r1'])), vv['z1'] + 0.5) if vv.get('face') == 'top'
                  else (vv['r1'] + 0.5, 0.5 * (vv['z0'] + vv['z1'])))
        else:
            xy = (r0 + 0.8, 0.5 * (G.top(r0) + e['foot_z']))
        ax.annotate('fresh-air inlet', xy=xy, xytext=(xy[0] + 40, xy[1] + 45 if e['intake'] == 'top' else xy[1] + 60),
                    color=INK, fontsize=8.5, arrowprops=dict(arrowstyle='-', color=INK, lw=0.7), zorder=9)
        ttl = titles[k] if titles else m['label']
        ax.set_title(ttl, loc='left', color=INK, fontsize=11, pad=44)
        line = 'air into the lid %.0f °C, %.0f %% flame gas; exhaust drawn back %.0f %%' % (
            m['T_makeup_C'], m.get('sf_makeup_pct', 0.0), m['recirc_pct_of_exhaust'])
        line2 = 'outer glass up to %.0f °C; silicone brim up to %.0f °C; air round the head %.0f °C' % (
            m['glass']['T_outer_max_C'], m['rim']['rim_brim']['T_max_C'], m['exposure']['shell_5mm_around_head']['T_mean_C'])
        ax.annotate(line, xy=(0, 1), xycoords='axes fraction', xytext=(0, 24), textcoords='offset points', color=INK2, fontsize=8.8)
        ax.annotate(line2, xy=(0, 1), xycoords='axes fraction', xytext=(0, 8), textcoords='offset points', color=INK2, fontsize=8.8)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect('equal')
        ax.set_facecolor(SURF)
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
        for sp in ('left', 'bottom'):
            ax.spines[sp].set_color(MUT)
        ax.tick_params(colors=INK2, labelsize=8)
        ax.set_xlabel('r, distance from the lid axis (mm)', color=INK2)
        if k == 0:
            ax.set_ylabel('z, height above the glass at the hole edge (mm)', color=INK2)
    cax = fig.add_axes([(w - 1.15) / w, 0.3, 0.16 / w, 0.4])
    if kind == 'temperature':
        cb = fig.colorbar(pc, cax=cax, extend='max')
        cb.set_label('air temperature (°C)', color=INK)
    else:
        cb = fig.colorbar(pc, cax=cax, ticks=[-3, -2, -1, 0], extend='min')
        cb.ax.set_yticklabels(['0.1 %', '1 %', '10 %', '100 %'])
        cb.set_label('share of flame gas in the air', color=INK)
    cb.outline.set_visible(False)
    cb.ax.tick_params(colors=INK2, labelsize=8)
    foot = [('Axisymmetric RANS, still room air at 25 °C, Medium fan 4.0 L/s unless stated. Grey lines: mean-flow streamlines '
             '(equal steps of half the lid\'s exhaust flow). Lid parts, pan and burner in grey.'),
            ('Gas: flue gas leaves the gap under the pan at its bottom edge (medium flame 1.8 kW: 1.9 g/s, about 500 °C; '
             'high flame 3.5 kW: 3.1 g/s, about 640 °C; estimates). Started from the trap state. Model estimate, not a measurement.')]
    if note:
        foot.append(note)
    for i, s in enumerate(foot):
        fig.text(left, (foot_in - 0.95 - 0.22 * i) / h, s, color=INK2, fontsize=8.2)
    fig.savefig(out, dpi=150, facecolor=SURF)
    plt.close(fig)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('kind', choices=['temperature', 'flamegas'])
    ap.add_argument('names', nargs='+')
    ap.add_argument('--out', required=True)
    ap.add_argument('--titles', nargs='*')
    ap.add_argument('--note')
    ap.add_argument('--ncol', type=int)
    a = ap.parse_args()
    panels(a.kind, a.names, a.out, a.titles, note=a.note, ncol=a.ncol)
