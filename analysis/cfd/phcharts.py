"""
PanHalo V2 - summary charts over the case matrix (PNG, read from the metrics dictionaries).

Chart rules used here: one y-axis per chart, thin marks, hairline solid grid, a legend whenever
there are two or more series plus sparse direct labels, text always in ink colours, categorical
colours in a fixed order (blue = scheme T / first series, orange = scheme R / second series,
aqua, yellow).  The categorical set was checked with the dataviz palette validator (light mode):
all gates pass; aqua and yellow are below 3:1 contrast on the surface, so every aqua / yellow
mark carries a direct value label and all numbers are also in results.md.
"""
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

import phplot
from phplot import CAT, INK, INK2, MUTED, GRID, AXIS, SURFACE

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, 'figs')
BLUE, ORANGE, AQUA, YELLOW = CAT[0], CAT[1], CAT[2], CAT[3]


def _title(fig, title, sub=None, y=0.975):
    fig.suptitle(title, x=0.012, y=y, ha='left', fontsize=13, fontweight='bold', color=INK)
    if sub:
        fig.text(0.012, y - 0.062, sub, ha='left', fontsize=9.5, color=INK2)


def _line(ax, x, y, color, label, end_label=None, fmt='%.1f', dy=0.0):
    ax.plot(x, y, color=color, lw=2.0, solid_capstyle='round', solid_joinstyle='round', label=label, zorder=3)
    ax.plot(x, y, 'o', ms=8, mfc=color, mec=SURFACE, mew=2.0, zorder=4)
    if end_label is not None:
        ax.annotate(end_label if isinstance(end_label, str) else fmt % y[-1], (x[-1], y[-1]), xytext=(9, dy),
                    textcoords='offset points', va='center', fontsize=9, color=INK)


def _clean(ax, grid='y'):
    ax.grid(True, axis=grid, zorder=0)
    ax.tick_params(length=0)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color(AXIS)


def _pick(res, names):
    return [res[n] for n in names if n in res]


def chart_T_vs_Q(res):
    names = [n for n in ('T_Q3', 'T_Q5', 'T_Q7p5') if n in res]
    if len(names) < 2:
        return
    Q = [res[n]['params']['Q_Ls'] for n in names]
    fig, ax = plt.subplots(figsize=(7.6, 4.9))
    Tc = [res[n]['T_cart_massavg_C'] for n in names]
    Tg = [res[n]['T_glass_areaavg_C'] for n in names]
    Tm = [res[n]['T_glass_max_C'] for n in names]
    Tw = [res[n].get('T_cart_from_wall_heat_C', float('nan')) for n in names]
    # only draw the energy-balance bracket when the balance is actually open (> 0.5 K anywhere);
    # after the review fix of the h discretisation it closes to < 0.1 %, and a band would mislead
    if not any(math.isnan(v) for v in Tw) and max(abs(a - b) for a, b in zip(Tw, Tc)) > 0.5:
        ax.fill_between(Q, Tw, Tc, color=BLUE, alpha=0.13, lw=0, zorder=1,
                        label='cartridge face: band down to the value implied by wall heat input\n(width = open energy balance, see README)')
    _line(ax, Q, Tc, BLUE, 'gas at cartridge face (mass-flow average)', end_label=True)
    _line(ax, Q, Tg, ORANGE, 'glass inner surface (area average)', end_label=True)
    _line(ax, Q, Tm, AQUA, 'glass inner surface (maximum)', end_label=True)
    for q, a, b, c in zip(Q[:-1], Tc[:-1], Tg[:-1], Tm[:-1]):
        for v in (a, b, c):
            ax.annotate('%.1f' % v, (q, v), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=8.5, color=INK2)
    ax.axhline(70.0, color=INK2, lw=0.9, zorder=2)
    ax.text(Q[-1] + 1.25, 70.0, '70 °C filter / fan target ', va='bottom', ha='right', fontsize=8.5, color=INK2)
    ax.set_xlabel('exhaust flow through the cartridge  (L/s at 25 °C)')
    ax.set_ylabel('temperature  (°C)')
    ax.set_xticks(Q)
    ax.set_xlim(Q[0] - 0.5, Q[-1] + 1.3)
    lo = min(min(Tc), min(Tg), 70) - 10
    ax.set_ylim(max(0, lo), max(max(Tm), 70) + 12)
    _clean(ax)
    ax.legend(loc='upper right', ncol=1)
    _title(fig, 'Exhaust and glass temperature versus exhaust flow', 'Scheme T, pan floor 230 °C, wall 180 °C, rim gap 0.75 mm, slot 4 mm')
    fig.subplots_adjust(left=0.1, right=0.97, top=0.84, bottom=0.12)
    fig.savefig(os.path.join(FIGS, 'summary_temperature_vs_Q.png'), dpi=170)
    plt.close(fig)


def chart_p_vs_Q(res):
    names = [n for n in ('T_Q3', 'T_Q5', 'T_Q7p5') if n in res]
    if len(names) < 2:
        return
    Q = np.array([res[n]['params']['Q_Ls'] for n in names])
    pd = np.array([-res[n]['p_dome_volavg_Pa'] for n in names])
    pc = np.array([res[n]['dp_amb_to_cart_total_Pa'] for n in names])
    fig, axs = plt.subplots(1, 2, figsize=(12.4, 4.9))
    ax = axs[0]
    kd = float(np.sum(pd * Q ** 2) / np.sum(Q ** 4))
    kc = float(np.sum(pc * Q ** 2) / np.sum(Q ** 4))
    qq = np.linspace(0, Q[-1] * 1.08, 80)
    ax.plot(qq, kc * qq ** 2, color=ORANGE, lw=0.9, alpha=0.7, zorder=2)
    ax.plot(qq, kd * qq ** 2, color=BLUE, lw=0.9, alpha=0.7, zorder=2)
    _line(ax, Q, pc, ORANGE, 'ambient to cartridge face (total pressure loss)', end_label=True, dy=5)
    _line(ax, Q, pd, BLUE, 'dome under-pressure (volume average)', end_label=True, dy=-7)
    for q, a, b in zip(Q[:-1], pd[:-1], pc[:-1]):
        ax.annotate('%.1f' % b, (q, b), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=8.5, color=INK2)
        ax.annotate('%.1f' % a, (q, a), xytext=(0, -15), textcoords='offset points', ha='center', fontsize=8.5, color=INK2)
    ax.set_xlabel('exhaust flow  (L/s at 25 °C)')
    ax.set_ylabel('pressure below ambient  (Pa)')
    ax.set_xlim(0, Q[-1] * 1.22)
    ax.set_ylim(0, max(pc) * 1.22)
    _clean(ax)
    ax.legend(loc='upper left')
    ax.set_title('Dome and inlet part of the fan system curve')
    ax.text(0.03, 0.70, 'thin curves: least-squares fits  dp = k Q²\nk = %.3f (cartridge face), %.3f (dome)  Pa/(L/s)²' % (kc, kd),
            transform=ax.transAxes, fontsize=8.5, color=INK2, va='top')
    ax = axs[1]
    qa = [res[n]['Q_aw_Ls'] for n in names]
    qr = [res[n]['Q_rim_Ls'] for n in names]
    _line(ax, Q, qa, BLUE, 'through the air-wash slot', end_label='%.2f  (%.0f %%)' % (qa[-1], res[names[-1]]['split_aw_pct']))
    _line(ax, Q, qr, ORANGE, 'through the rim leak gap', end_label='%.2f  (%.0f %%)' % (qr[-1], res[names[-1]]['split_rim_pct']))
    for q, a, b, n in zip(Q[:-1], qa[:-1], qr[:-1], names[:-1]):
        ax.annotate('%.2f  (%.0f %%)' % (a, res[n]['split_aw_pct']), (q, a), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=8.5, color=INK2)
        ax.annotate('%.2f  (%.0f %%)' % (b, res[n]['split_rim_pct']), (q, b), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=8.5, color=INK2)
    ax.set_xlabel('exhaust flow  (L/s at 25 °C)')
    ax.set_ylabel('make-up air  (L/s)')
    ax.set_xlim(Q[0] - 0.8, Q[-1] + 2.2)
    ax.set_ylim(0, max(qa) * 1.25)
    ax.set_xticks(Q)
    _clean(ax)
    ax.legend(loc='upper left')
    ax.set_title('Where the make-up air enters')
    _title(fig, 'Dome pressure and make-up air split versus exhaust flow', 'Scheme T, rim leak gap 0.75 mm (6.6 cm²), air-wash slot 4 mm')
    fig.subplots_adjust(left=0.065, right=0.975, top=0.80, bottom=0.12, wspace=0.2)
    fig.savefig(os.path.join(FIGS, 'summary_pressure_and_split_vs_Q.png'), dpi=170)
    plt.close(fig)
    return dict(k_cart_Pa_per_Ls2=kc, k_dome_Pa_per_Ls2=kd)


def _hbars(ax, labels, values, colors, fmt, xlim=None, unit=''):
    y = np.arange(len(labels))[::-1]
    vmax = max(abs(v) for v in values) if values else 1.0
    for yi, v, c in zip(y, values, colors):
        ax.plot([0, v], [yi, yi], color=c, lw=11, solid_capstyle='butt', zorder=3)
        ax.plot([v], [yi], 'o', ms=10.2, mfc=c, mec=c, mew=0, zorder=3)
        ax.annotate((fmt % v) + unit, (v, yi), xytext=(10 if v >= 0 else -10, 0), textcoords='offset points',
                    va='center', ha='left' if v >= 0 else 'right', fontsize=9, color=INK)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_ylim(-0.7, len(labels) - 0.3)
    lo, hi = min(0.0, min(values)), max(0.0, max(values))
    span = (hi - lo) or 1.0
    ax.set_xlim(lo - (0.28 * span if lo < 0 else 0), hi + 0.30 * span)
    ax.axvline(0, color=AXIS, lw=0.9, zorder=2)
    ax.tick_params(length=0)
    ax.grid(True, axis='x', zorder=0)
    for s in ('left', 'bottom'):
        ax.spines[s].set_visible(False)


def chart_T_vs_R(res):
    if not ('T_Q5' in res and 'R_Q5' in res):
        return
    T, R = res['T_Q5'], res['R_Q5']
    items = [
        ('Fume on glass, area average\n(1 = fully mixed exhaust)', 's_glass_areaavg', '%.3f', ''),
        ('Fume on glass, worst point', 's_glass_max', '%.2f', ''),
        ('Glass inner surface, average', 'T_glass_areaavg_C', '%.0f', ' °C'),
        ('Glass inner surface, maximum', 'T_glass_max_C', '%.0f', ' °C'),
        ('Gas at cartridge face', 'T_cart_massavg_C', '%.0f', ' °C'),
        ('Dome under-pressure', None, '%.1f', ' Pa'),
        ('Margin to fogging on the glass\n(glass temperature - local dew point)', 'fog_margin_min_K', '%.0f', ' K'),
        ('Glass outer surface, maximum (touch)', 'T_glass_outer_max_C', '%.0f', ' °C'),
    ]
    fig, axs = plt.subplots(2, 4, figsize=(15.5, 5.6))
    for ax, (lab, key, fmt, unit) in zip(axs.ravel(), items):
        if key is None:
            v = [-T['p_dome_volavg_Pa'], -R['p_dome_volavg_Pa']]
        else:
            v = [T[key], R[key]]
        _hbars(ax, ['T', 'R'], v, [BLUE, ORANGE], fmt, unit=unit)
        ax.set_title(lab, fontsize=9.5, fontweight='normal', color=INK2)
        ax.set_xticklabels([])
    from matplotlib.lines import Line2D
    fig.legend(handles=[Line2D([0], [0], color=BLUE, lw=8, label='scheme T: air-wash slot at the ceiling + 0.75 mm rim leak'),
                        Line2D([0], [0], color=ORANGE, lw=8, label='scheme R: no air-wash, all make-up air through a 16 cm² rim gap')],
               loc='upper right', bbox_to_anchor=(0.99, 0.985), ncol=1)
    _title(fig, 'Air-wash (T) versus rim make-up (R) at 5 L/s', 'Pan floor 230 °C. Lower fume on the glass is better.')
    fig.subplots_adjust(left=0.035, right=0.985, top=0.80, bottom=0.04, wspace=0.28, hspace=0.62)
    fig.savefig(os.path.join(FIGS, 'summary_scheme_T_vs_R.png'), dpi=170)
    plt.close(fig)


def chart_sensitivity(res):
    groups = [
        ('Exhaust flow (L/s)', [('T_Q3', 3.0), ('T_Q5', 5.0), ('T_Q7p5', 7.5)]),
        ('Air-wash slot height (mm)', [('T_Q5_slot3', 3.0), ('T_Q5', 4.0), ('T_Q5_slot6', 6.0)]),
        ('Pan floor temperature (°C)', [('T_Q5_pan180', 180.0), ('T_Q5', 230.0), ('T_Q5_pan260', 260.0)]),
        ('Rim leak gap (mm)', [('T_Q5_gap0p25', 0.25), ('T_Q5', 0.75), ('T_Q5_gap2', 2.0)]),
    ]
    rows = [
        ('Gas at cartridge face (°C)', lambda m: m['T_cart_massavg_C'], '%.0f'),
        ('Glass inner surface, avg (°C)', lambda m: m['T_glass_areaavg_C'], '%.0f'),
        ('Fume on glass, avg (-)', lambda m: m['s_glass_areaavg'], '%.3f'),
        ('Dome under-pressure (Pa)', lambda m: -m['p_dome_volavg_Pa'], '%.1f'),
        ('Air-wash share of make-up (%)', lambda m: m['split_aw_pct'], '%.0f'),
    ]
    groups = [(g, [(n, x) for n, x in pts if n in res]) for g, pts in groups]
    groups = [g for g in groups if len(g[1]) >= 2]
    if not groups:
        return
    fig, axs = plt.subplots(len(rows), len(groups), figsize=(3.6 * len(groups) + 0.8, 2.05 * len(rows) + 1.0), squeeze=False)
    for i, (rl, fn, fmt) in enumerate(rows):
        vals = [fn(res[n]) for g in groups for n, x in g[1]]
        lo, hi = min(vals), max(vals)
        pad = 0.22 * (hi - lo) if hi > lo else 1.0
        for j, (gl, pts) in enumerate(groups):
            ax = axs[i][j]
            x = [q for n, q in pts]
            y = [fn(res[n]) for n, q in pts]
            ax.plot(x, y, color=BLUE, lw=2.0, zorder=3)
            ax.plot(x, y, 'o', ms=7.5, mfc=BLUE, mec=SURFACE, mew=1.8, zorder=4)
            for xx, yy, (n, q) in zip(x, y, pts):
                ax.annotate(fmt % yy, (xx, yy), xytext=(0, 8), textcoords='offset points', ha='center', fontsize=8.5,
                            color=INK if n == 'T_Q5' else INK2, fontweight='bold' if n == 'T_Q5' else 'normal')
            ax.set_ylim(lo - pad, hi + 1.9 * pad)
            ax.set_xticks(x)
            ax.set_xticklabels(['%g' % v for v in x])
            dx = (max(x) - min(x)) * 0.14
            ax.set_xlim(min(x) - dx, max(x) + dx)
            _clean(ax)
            if j == 0:
                ax.set_ylabel(rl, fontsize=8.8)
            else:
                ax.set_yticklabels([])
            if i == len(rows) - 1:
                ax.set_xlabel(gl)
            if i == 0:
                ax.set_title(gl, fontsize=10)
    _title(fig, 'Sensitivity of the baseline (scheme T, 5 L/s, 230 °C pan, 4 mm slot, 0.75 mm rim gap)',
           'One parameter changed per column; the baseline value is printed bold. Each row shares one vertical scale.', y=0.985)
    fig.subplots_adjust(left=0.085, right=0.985, top=0.905, bottom=0.06, wspace=0.08, hspace=0.34)
    fig.savefig(os.path.join(FIGS, 'summary_sensitivity.png'), dpi=160)
    plt.close(fig)


def chart_heat_budget(res, order):
    names = [n for n in order if 'Q_conv_pan_floor_W' in res[n] and 'lift40' not in n]
    if not names:
        return
    comps = [('pan floor (convection)', 'Q_conv_pan_floor_W', BLUE), ('pan wall (convection)', 'Q_conv_pan_wall_W', ORANGE),
             ('glass (re-delivers absorbed radiation)', 'Q_conv_glass_W', AQUA), ('basket, tray, flange', 'Q_conv_basket_W', YELLOW)]
    fig, ax = plt.subplots(figsize=(11.6, 0.5 * len(names) + 2.2))
    y = np.arange(len(names))[::-1]
    gap = None
    for yi, n in zip(y, names):
        left_pos, left_neg = 0.0, 0.0
        tot = sum(res[n][k] for _, k, _ in comps)
        gap = 0.004 * max(abs(tot), 1.0) if gap is None else gap
        for lab, k, c in comps:
            v = res[n][k]
            if v >= 0:
                ax.barh(yi, max(v - gap, 0), left=left_pos, height=0.42, color=c, zorder=3, linewidth=0)
                if v > 0.06 * abs(tot):
                    ax.text(left_pos + 0.5 * v, yi, '%.0f' % v, ha='center', va='center', fontsize=8.5,
                            color='#0b0b0b' if c == YELLOW else '#ffffff', zorder=4)
                left_pos += v
            else:
                ax.barh(yi, min(v + gap, 0), left=left_neg, height=0.42, color=c, zorder=3, linewidth=0)
                if abs(v) > 0.06 * abs(tot):
                    ax.text(left_neg + 0.5 * v, yi, '%.0f' % v, ha='center', va='center', fontsize=8.5,
                            color='#0b0b0b' if c == YELLOW else '#ffffff', zorder=4)
                left_neg += v
        ax.text(left_pos + 0.012 * abs(tot), yi, 'net %.0f W  ->  %.0f °C at cartridge' % (res[n]['H_net_out_W'], res[n]['T_cart_massavg_C']),
                va='center', fontsize=8.8, color=INK)
    ax.set_yticks(y)
    ax.set_yticklabels(names)
    ax.axvline(0, color=AXIS, lw=0.9, zorder=2)
    ax.set_xlabel('heat transferred to the air inside the dome  (W, full 360°)')
    xmax = max(sum(max(res[n][k], 0) for _, k, _ in comps) for n in names)
    xmin = min(sum(min(res[n][k], 0) for _, k, _ in comps) for n in names)
    ax.set_xlim(xmin - 0.03 * xmax, xmax * 1.42)
    ax.tick_params(length=0)
    ax.grid(True, axis='x', zorder=0)
    ax.spines['left'].set_visible(False)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=c, label=l) for l, k, c in comps], loc='upper center', bbox_to_anchor=(0.5, 1.0 + 0.9 / (0.5 * len(names) + 2.2)), ncol=4)
    _title(fig, 'Where the exhaust heat comes from', None, y=0.985)
    fig.subplots_adjust(left=0.13, right=0.985, top=1 - 1.1 / (0.5 * len(names) + 2.2), bottom=0.55 / (0.5 * len(names) + 2.2))
    fig.savefig(os.path.join(FIGS, 'summary_heat_budget.png'), dpi=170)
    plt.close(fig)


def chart_glass_profiles(res):
    import json
    import phpost
    names = [n for n in ('T_Q5', 'R_Q5') if n in res]
    if not names:
        return
    fig, axs = plt.subplots(1, 3, figsize=(15.6, 4.8))
    cols = {'T_Q5': BLUE, 'R_Q5': ORANGE}
    labs = {'T_Q5': 'scheme T (air-wash)', 'R_Q5': 'scheme R (rim make-up)'}
    for n in names:
        p = json.load(open(os.path.join(HERE, 'cases', n, 'params.json')))
        c = phpost.Case(os.path.join(HERE, 'cases', n), p)
        g = phplot.glass_profile(c)
        qa = phpost.applied_qabs(c)[c.t.patch_slice('glass')]
        order = np.argsort(c.t.f_rc[c.t.patch_slice('glass')])
        axs[0].plot(g['r'], g['T'] - 273.15, color=cols[n], lw=2.0, label=labs[n])
        axs[1].semilogy(g['r'], np.maximum(g['s'], 1e-4), color=cols[n], lw=2.0, label=labs[n])
        axs[2].plot(g['r'], qa[order], color=cols[n], lw=2.0, label=labs[n])
        axs[0].annotate(n.split('_')[0], (g['r'][-1], g['T'][-1] - 273.15), xytext=(6, 0), textcoords='offset points', va='center', fontsize=9, color=INK)
        axs[1].annotate(n.split('_')[0], (g['r'][-1], max(g['s'][-1], 1e-4)), xytext=(6, 0), textcoords='offset points', va='center', fontsize=9, color=INK)
        axs[2].annotate(n.split('_')[0], (g['r'][-1], qa[order][-1]), xytext=(6, 0), textcoords='offset points', va='center', fontsize=9, color=INK)
    axs[0].set_title('Glass inner-surface temperature (°C)')
    axs[1].set_title('Fume scalar at the glass (1 = mixed exhaust)')
    axs[2].set_title('Net radiation absorbed by the glass (W/m²)')
    for ax in axs:
        ax.set_xlabel('radius along the glass, hole edge to rim  (mm)')
        _clean(ax)
        ax.set_xlim(40, 152)
    axs[0].legend(loc='best')
    _title(fig, 'Conditions along the glass at 5 L/s', 'Left end of each curve: ceiling next to the central module; right end: rim.')
    fig.subplots_adjust(left=0.05, right=0.975, top=0.80, bottom=0.12, wspace=0.2)
    fig.savefig(os.path.join(FIGS, 'summary_glass_profiles.png'), dpi=170)
    plt.close(fig)


def chart_mesh_and_models(res):
    names = [('T_Q5', 'baseline mesh'), ('T_Q5_fine', 'refined mesh (sizes / 1.5)'), ('T_Q5_laminar', 'no turbulence model'),
             ('T_Q5_norad', 'no surface radiation')]
    names = [(n, l) for n, l in names if n in res]
    if len(names) < 2:
        return
    items = [('Gas at cartridge face (°C)', lambda m: m['T_cart_massavg_C'], '%.1f'),
             ('Glass inner avg (°C)', lambda m: m['T_glass_areaavg_C'], '%.1f'),
             ('Dome under-pressure (Pa)', lambda m: -m['p_dome_volavg_Pa'], '%.2f'),
             ('Air-wash share (%)', lambda m: m['split_aw_pct'], '%.1f'),
             ('Fume on glass, avg (-)', lambda m: m['s_glass_areaavg'], '%.3f'),
             ('Heat into air (W)', lambda m: m['H_net_out_W'], '%.0f')]
    fig, axs = plt.subplots(1, len(items), figsize=(16.5, 0.45 * len(names) + 2.2))
    for ax, (lab, fn, fmt) in zip(axs, items):
        _hbars(ax, [l for n, l in names], [fn(res[n]) for n, l in names], [BLUE] * len(names), fmt)
        ax.set_title(lab, fontsize=9.5, fontweight='normal', color=INK2)
        ax.set_xticklabels([])
        if ax is not axs[0]:
            ax.set_yticklabels([])
    _title(fig, 'Numerical and model sensitivity of the baseline (scheme T, 5 L/s)', None, y=0.97)
    fig.subplots_adjust(left=0.115, right=0.99, top=0.72, bottom=0.06, wspace=0.12)
    fig.savefig(os.path.join(FIGS, 'summary_mesh_and_model_sensitivity.png'), dpi=170)
    plt.close(fig)


def chart_lift(res):
    names = [n for n in ('T_Q7p5_lift40', 'T_Q10_lift40') if n in res]
    if not names:
        return
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 3.4))
    labs = ['%g L/s' % res[n]['params']['Q_Ls'] for n in names]
    _hbars(axs[0], labs, [res[n]['capture_pct'] for n in names], [BLUE] * len(names), '%.0f', unit=' %')
    axs[0].set_title('Fume captured by the cartridge', fontsize=9.5, fontweight='normal', color=INK2)
    _hbars(axs[1], labs, [res[n]['escape_conv_pct'] + res[n]['escape_diff_pct'] for n in names], [BLUE] * len(names), '%.0f', unit=' %')
    axs[1].set_title('Fume escaping through the open gap', fontsize=9.5, fontweight='normal', color=INK2)
    _hbars(axs[2], labs, [res[n]['Q_rim_backflow_Ls'] for n in names], [BLUE] * len(names), '%.2f', unit=' L/s')
    axs[2].set_title('Hot gas spilling out under the lid edge', fontsize=9.5, fontweight='normal', color=INK2)
    for ax in axs:
        ax.set_xticklabels([])
    _title(fig, 'Lid lifted 40 mm above the pan rim', 'Scheme T, pan floor 230 °C. Share of the emitted fume scalar.', y=0.965)
    fig.subplots_adjust(left=0.07, right=0.985, top=0.66, bottom=0.06, wspace=0.3)
    fig.savefig(os.path.join(FIGS, 'summary_lid_lifted.png'), dpi=170)
    plt.close(fig)


def all_charts(res, order):
    os.makedirs(FIGS, exist_ok=True)
    out = {}
    for fn in (chart_T_vs_Q, chart_p_vs_Q, chart_T_vs_R, chart_sensitivity, chart_glass_profiles, chart_mesh_and_models, chart_lift):
        try:
            r = fn(res)
            if isinstance(r, dict):
                out.update(r)
        except Exception:
            import traceback
            traceback.print_exc()
    try:
        chart_heat_budget(res, order)
    except Exception:
        import traceback
        traceback.print_exc()
    return out
