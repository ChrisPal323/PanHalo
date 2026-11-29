#!/usr/bin/env python3
"""
PanHalo V2 - COUPLED FINAL runs of the airflow fix: figures and pathlines for the design-review page.

    python3 fix_final_figs.py [CASE] [--out DIR]

Writes into analysis/cfd/fix/ (or DIR):
  medium_velocity.png, medium_temperature.png, medium_fume.png   same style as analysis/cfd/final (final_report.figures:
                                                                  1800 px wide, viridis speed with the pathlines,
                                                                  inferno temperature, magma log fume, solid parts grey,
                                                                  porous parts dashed, the drum above the glass dashed)
  streamlines_medium.json        same format as final/streamlines_medium.json (meta + streamlines; kind makeup / fume,
                                 points [r, z] in mm in the document (CAD) frame, speed_m_s, end, travel_time_s)
  failed_streamlines_medium.json byte copy of final/streamlines_medium.json (failed final geometry), for the
                                 page's before / after toggle
Default CASE: fix_cpl_Q4 (coupled Medium case of the winner).
"""
import argparse
import json
import os
import shutil
import sys

import numpy as np

FIX = os.path.dirname(os.path.abspath(__file__))
CFD = os.path.dirname(FIX)
sys.path.insert(0, CFD)
sys.path.insert(0, FIX)

import interior_figs  # noqa: E402  (keeps the unpatched phgeom functions, then imports interior_run)
import interior_geom as ig  # noqa: E402
import interior_run  # noqa: E402
import phpost  # noqa: E402

CASES = os.path.join(FIX, 'cases')
INK, MUT, SOLID = '#1d1d1b', '#6b6a66', '#d9d8d2'

# drum, neck and grip head above the glass (exterior_geometry.json; context only, not part of the interior domain)
# (open polylines: drum face below the seam; drum face above the seam, R4 top edge, neck, grip head)
DRUM = [[(61.5, 0.0), (61.5, 19.0)],
        [(61.5, 23.0)] + [(57.5 + 4.0 * np.cos(a), 23.0 + 4.0 * np.sin(a)) for a in np.linspace(0.0, np.pi / 2, 7)] +
        [(25.0, 27.0), (25.0, 37.0), (37.0, 37.0), (37.0, 58.0), (35.0, 60.0), (0.0, 60.0)]]


def streamlines(case, out_dir):
    lines = interior_figs.streamlines(case, write=False)
    interior_run.install()
    p = interior_run.load_params(os.path.join(CASES, case))
    meta = dict(case=case,
                description='PanHalo V2 airflow fix, coupled final run (winner fix_int_step50w: inboard perforated cone (50,-36)-(41,-43), '
                            '2.0 mm air-wash nozzle at r 76), Medium 4 L/s, pan floor 230 C, wall 180 C, seated rim, make-up air %.1f C '
                            'from the coupled exterior model' % (p.get('T_makeup') or p['T_amb']),
                frame='r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up',
                field='iteration-averaged mean velocity (meridional components; no swirl in this axisymmetric model)',
                method='RK4 along the mean velocity (linear interpolation on the mesh, no-slip walls), 0.4 mm steps, resampled by arc length to <= 120 points',
                seeds='make-up: hub annulus inlet (z +3.4), equal shares of its mass flow; fume: 1.5 mm above the pan floor, r 5..120 mm',
                end_codes=dict(outlet='reached the pleat pack (captured)',
                               recirculating='circled more than twice in a closed mean-flow cell (the mean flow alone does not carry it out; turbulent mixing does)',
                               max_time='travel time limit reached', boundary='left the interpolation domain at a wall',
                               stagnation='mean velocity below 0.1 mm/s'),
                count=dict(makeup=sum(1 for s in lines if s['kind'] == 'makeup'), fume=sum(1 for s in lines if s['kind'] == 'fume')))
    with open(os.path.join(out_dir, 'streamlines_medium.json'), 'w') as fh:
        json.dump(dict(meta=meta, streamlines=lines), fh, separators=(',', ':'))
    shutil.copyfile(os.path.join(CFD, 'final', 'streamlines_medium.json'), os.path.join(out_dir, 'failed_streamlines_medium.json'))
    return lines


def figures(case, lines, out_dir, prefix='medium'):
    """final_report.figures for the fix geometry."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.colors import LogNorm, Normalize
    from matplotlib.patches import Polygon
    import phplot
    interior_run.install()
    cdir = os.path.join(CASES, case)
    p = interior_run.load_params(cdir)
    c = phpost.Case(cdir, p, mean=True)
    t = c.t
    polys = phplot._polys(t)
    U = np.linalg.norm(c.cell('U'), axis=1)
    T = c.cell('T') - 273.15
    s = c.cell('s')
    sol = ig.solids(p)
    d = ig.derived(p)
    # same frame as final/medium_*.png (final_report.figures: z from the final geometry's pan floor - 8 mm to +10 mm),
    # so the before / after pictures overlay pixel for pixel
    pf = interior_figs.phgeom.params(**json.load(open(os.path.join(CFD, 'cases', 'final_Q4', 'params.json'))))
    xl, yl = (0.0, 172.0), (interior_figs.FINAL_DERIVED(pf)['z_floor'] - 8.0, 10.0)

    def base(values, cmap, norm, label, fname, ticks=None, fmt=None, extra=None):
        fig = plt.figure(figsize=(12.0, 12.0 * (yl[1] - yl[0]) / (xl[1] - xl[0]) * 0.86 + 0.7), dpi=150)
        ax = fig.add_axes([0.055, 0.08, 0.80, 0.90])
        pc = PolyCollection(polys, array=values, cmap=cmap, norm=norm, edgecolors='face', linewidths=0.15)
        ax.add_collection(pc)
        for k, v in sol.items():
            if k == 'ring':
                continue
            if k in ('pack', 'honeycomb', 'layer'):      # porous: fluid in the model, drawn as an outline
                ax.add_patch(Polygon(np.array(v, float), closed=True, facecolor='none', edgecolor=INK, linewidth=0.7,
                                     linestyle=(0, (2, 1.5)), zorder=6))
            else:
                ax.add_patch(Polygon(np.array(v, float), closed=True, facecolor=SOLID, edgecolor=INK, linewidth=0.9, zorder=6))
        # drum, neck and grip head above the glass (context, not part of this domain)
        for pl in DRUM:
            P = np.array(pl)
            ax.plot(P[:, 0], P[:, 1], color=MUT, linewidth=0.8, linestyle=(0, (3, 2)), zorder=6)
        if extra:
            extra(ax)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect('equal')
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
        ax.set_xlabel('r (mm)', color=MUT)
        ax.set_ylabel('z (mm)', color=MUT)
        ax.tick_params(colors=MUT, labelsize=9)
        cax = fig.add_axes([0.875, 0.25, 0.018, 0.55])
        cb = fig.colorbar(pc, cax=cax, ticks=ticks)
        cb.set_label(label, color=INK)
        cb.outline.set_visible(False)
        cb.ax.tick_params(colors=MUT, labelsize=9)
        if fmt:
            cb.ax.set_yticklabels([fmt(x) for x in ticks])
        fig.savefig(os.path.join(out_dir, fname), dpi=150, facecolor='white')
        plt.close(fig)

    def draw_lines(ax):
        for sl in lines or []:
            P = np.array(sl['points'])
            if len(P) < 2:
                continue
            col = 'white' if sl['kind'] == 'makeup' else '#ffb000'
            ax.plot(P[:, 0], P[:, 1], color=col, lw=0.8, alpha=0.9, zorder=5)
            if len(P) > 12:
                i = len(P) // 3
                ax.annotate('', xy=P[i + 1], xytext=P[i], arrowprops=dict(arrowstyle='-|>', color=col, lw=0.8, mutation_scale=9), zorder=5)
    vmax = float(np.ceil(np.percentile(U, 99.8) * 2) / 2)
    base(U, 'viridis', Normalize(0, vmax), 'speed (m/s); white: make-up air paths, amber: fume paths', '%s_velocity.png' % prefix,
         ticks=list(np.arange(0, vmax + 1e-9, 0.5)), extra=draw_lines)
    tmax = float(np.ceil(np.percentile(T, 99.9) / 10) * 10)
    base(T, 'inferno', Normalize(25, max(tmax, 120)), 'gas temperature (°C)', '%s_temperature.png' % prefix,
         ticks=[25, 50, 75, 100, 125, 150, 175, 200, 225][:int((max(tmax, 120) - 25) // 25) + 1])
    base(np.clip(s, 1e-3, None), 'magma', LogNorm(1e-2, 100), 'fume concentration (1 = fully mixed exhaust)', '%s_fume.png' % prefix,
         ticks=[0.01, 0.1, 1, 10, 100], fmt=lambda x: ('%g' % x))
    return [os.path.join(out_dir, '%s_%s.png' % (prefix, k)) for k in ('velocity', 'temperature', 'fume')]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('case', nargs='?', default='fix_cpl_Q4')
    ap.add_argument('--out', default=FIX)
    ap.add_argument('--prefix', default='medium')
    a = ap.parse_args()
    ls = streamlines(a.case, a.out) if a.prefix == 'medium' else interior_figs.streamlines(a.case, write=False)
    print('\n'.join(figures(a.case, ls, a.out, a.prefix)))
