"""
PanHalo V2 - figures (matplotlib, PNG).

Style follows one small system: light chart surface, recessive hairline grid, text in ink
tokens (never in a series colour), one-hue sequential ramps for magnitudes (blue = speed,
violet = fume), a heat ramp for temperature (always with a colour bar), blue/grey/red for
signed quantities, and a fixed categorical order (blue, orange, aqua, yellow) for series.
"""
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.tri as mtri
import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap, LogNorm, Normalize, PowerNorm
from matplotlib.patches import Polygon

import phgeom
import phpost

SURFACE = '#fcfcfb'
INK, INK2, MUTED = '#0b0b0b', '#52514e', '#898781'
GRID, AXIS = '#e1e0d9', '#c3c2b7'
SOLID_FILL, SOLID_EDGE = '#d5d4cd', '#52514e'
CAT = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#008300', '#6250d6', '#e34948']

CM_SPEED = LinearSegmentedColormap.from_list('ph_speed', ['#f3f7fd', '#cde2fb', '#9ec5f4', '#6da7ec', '#3987e5', '#256abf', '#184f95', '#0d366b'])
CM_HEAT = LinearSegmentedColormap.from_list('ph_heat', ['#fcf6dc', '#f9de96', '#f6b550', '#ee8431', '#dd5026', '#b22a20', '#701018'])
CM_FUME = LinearSegmentedColormap.from_list('ph_fume', ['#f5f3fd', '#d9d3f6', '#b5aaec', '#8f81e2', '#6250d6', '#4534ad', '#2a1f78'])
CM_DIV = LinearSegmentedColormap.from_list('ph_div', ['#104281', '#256abf', '#6da7ec', '#b7d3f6', '#f0efec', '#f2b8b0', '#e27a6d', '#d03b3b', '#8f1d1d'])

plt.rcParams.update({
    'figure.facecolor': SURFACE, 'axes.facecolor': SURFACE, 'savefig.facecolor': SURFACE,
    'font.family': 'DejaVu Sans', 'font.size': 9.5,
    'axes.edgecolor': AXIS, 'axes.linewidth': 0.8, 'axes.labelcolor': INK2, 'axes.titlecolor': INK,
    'axes.titlesize': 10.5, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
    'xtick.color': MUTED, 'ytick.color': MUTED, 'xtick.labelcolor': INK2, 'ytick.labelcolor': INK2,
    'xtick.labelsize': 8.5, 'ytick.labelsize': 8.5,
    'grid.color': GRID, 'grid.linewidth': 0.7, 'grid.linestyle': '-',
    'axes.spines.top': False, 'axes.spines.right': False,
    'legend.frameon': False, 'legend.fontsize': 8.5, 'lines.linewidth': 2.0, 'lines.markersize': 7,
})


def _polys(t):
    return [t.rz[c[c >= 0]] * 1e3 for c in t.cells]


def _triangulation(t):
    tris = []
    for c in t.cells:
        c = c[c >= 0]
        for k in range(1, len(c) - 1):
            tris.append((c[0], c[k], c[k + 1]))
    return mtri.Triangulation(t.rz[:, 0] * 1e3, t.rz[:, 1] * 1e3, np.array(tris))


def draw_solids(ax, p, lw=0.7, zorder=5):
    S = phgeom.solids_for_plot(p)
    for key, poly in S.items():
        items = poly if isinstance(poly[0], list) else [poly]
        for q in items:
            ax.add_patch(Polygon(q, closed=True, facecolor=SOLID_FILL, edgecolor=SOLID_EDGE, linewidth=lw, zorder=zorder))


def _frame(ax, p, xlim=None, ylim=None, xlabel=True, ylabel=True):
    d = phgeom.derived(p)
    ax.set_aspect('equal')
    ax.set_xlim(*(xlim or (-2, d['R_out'] + 6)))
    ax.set_ylim(*(ylim or (-6, d['z_top'] + 4)))
    if xlabel:
        ax.set_xlabel('r  (mm)')
    if ylabel:
        ax.set_ylabel('z  (mm)')
    ax.tick_params(length=3)


def _cbar(fig, ax, mappable, label, ticks=None, extend='neither', fmt=None):
    cb = fig.colorbar(mappable, ax=ax, orientation='horizontal', fraction=0.045, pad=0.13, aspect=38, extend=extend)
    cb.set_label(label, color=INK2, fontsize=9)
    cb.outline.set_edgecolor(AXIS)
    cb.outline.set_linewidth(0.6)
    cb.ax.tick_params(labelsize=8.5, length=2.5, color=MUTED, labelcolor=INK2)
    if ticks is not None:
        cb.set_ticks(ticks)
        if fmt:
            cb.set_ticklabels([fmt % v for v in ticks])
        cb.ax.minorticks_off()
    return cb


def field_panel(fig, ax, c, p, values, cmap, norm, label, ticks=None, extend='neither', fmt=None,
                xlim=None, ylim=None, edge=False):
    pc = PolyCollection(_polys(c.t), array=np.asarray(values), cmap=cmap, norm=norm,
                        edgecolors='face' if not edge else '#ffffff', linewidths=0.15 if not edge else 0.1, zorder=1)
    ax.add_collection(pc)
    draw_solids(ax, p)
    _frame(ax, p, xlim, ylim)
    _cbar(fig, ax, pc, label, ticks, extend, fmt)
    return pc


def streamlines(ax, c, n=26, color=INK, alpha=0.62, lw=0.55, arrows=True, xlim=None, ylim=None):
    """Contours of the Stokes stream function (equal mass flow between neighbouring lines)."""
    t = c.t
    psi, err = c.stream_function()
    tri = _triangulation(t)
    lo, hi = np.nanmin(psi), np.nanmax(psi)
    lev = np.linspace(lo, hi, n + 2)[1:-1]
    cs = ax.tricontour(tri, psi, levels=lev, colors=color, linewidths=lw, alpha=alpha, zorder=3)
    if arrows:
        U = c.cell('U')
        from scipy.spatial import cKDTree
        kd = cKDTree(np.column_stack([t.c_r, t.c_z]) * 1e3)
        for segs in cs.allsegs:
            for s in segs:
                if len(s) < 12:
                    continue
                L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(s[:, 0]), np.diff(s[:, 1])))])
                if L[-1] < 35:
                    continue
                for frac in ((0.5,) if L[-1] < 160 else (0.3, 0.7)):
                    k = int(np.searchsorted(L, frac * L[-1]))
                    k = min(max(k, 1), len(s) - 2)
                    x, y = s[k]
                    if xlim and not (xlim[0] < x < xlim[1]):
                        continue
                    if ylim and not (ylim[0] < y < ylim[1]):
                        continue
                    i = kd.query([x, y])[1]
                    u = np.array([U[i, 0], U[i, 2]])
                    nu = np.linalg.norm(u)
                    if nu < 1e-4:
                        continue
                    tng = s[k + 1] - s[k - 1]
                    tng = tng / (np.linalg.norm(tng) + 1e-30)
                    if np.dot(tng, u) < 0:
                        tng = -tng
                    ax.annotate('', xy=(x + 1.6 * tng[0], y + 1.6 * tng[1]), xytext=(x - 1.6 * tng[0], y - 1.6 * tng[1]),
                                arrowprops=dict(arrowstyle='-|>', color=color, lw=0.0, alpha=min(1.0, alpha + 0.25),
                                                mutation_scale=7, shrinkA=0, shrinkB=0), zorder=4)
    return psi, (hi - lo)


def section_figure(case_dir, p, title, out, mean=False, subtitle=None):
    """Half-section: speed + streamlines | temperature | fume scalar."""
    c = phpost.Case(case_dir, p, mean=mean)
    U = c.cell('U')
    spd = np.hypot(U[:, 0], U[:, 2])
    Tc = c.cell('T') - 273.15
    s = np.maximum(c.cell('s'), 1e-6)
    fig, axs = plt.subplots(1, 3, figsize=(16.2, 6.6))
    vmax = max(1.0, math.ceil(np.percentile(spd, 99.9) * 2) / 2)
    field_panel(fig, axs[0], c, p, spd, CM_SPEED, PowerNorm(0.5, 0, vmax), 'speed |U|  (m/s)  - square-root colour scale',
                ticks=[0, 0.05 * vmax, 0.2 * vmax, 0.5 * vmax, vmax], fmt='%.2g')
    psi, rng = streamlines(axs[0], c)
    md = phpost.phcase.mdot_out(p)
    axs[0].set_title('Speed and streamlines')
    axs[0].text(0.0, -0.36, 'Lines: Stokes stream function, %.2f g/s between neighbours (exhaust %.2f g/s)'
                % (rng / 27.0 * 1e3, md * 1e3), transform=axs[0].transAxes, fontsize=8, color=MUTED)
    tmax = p['T_floor']
    field_panel(fig, axs[1], c, p, Tc, CM_HEAT, Normalize(p['T_amb'], tmax), 'gas temperature  (°C)',
                ticks=list(np.linspace(p['T_amb'], tmax, 6).round(0)), fmt='%.0f')
    axs[1].set_title('Temperature')
    try:
        tri = _triangulation(c.t)
        # node values by simple averaging for one reference isotherm
        nn = len(c.t.rz)
        acc, cnt = np.zeros(nn), np.zeros(nn)
        for i, cc in enumerate(c.t.cells):
            cc = cc[cc >= 0]
            acc[cc] += Tc[i]
            cnt[cc] += 1
        Tn = acc / np.maximum(cnt, 1)
        cs = axs[1].tricontour(tri, Tn, levels=[70.0], colors=INK, linewidths=0.9, zorder=3)
        axs[1].text(0.0, -0.36, 'Black line: 70 °C isotherm', transform=axs[1].transAxes, fontsize=8, color=MUTED)
    except Exception:
        pass
    field_panel(fig, axs[2], c, p, s, CM_FUME, LogNorm(0.01, 30), 'fume scalar  s  (1 = fully mixed exhaust)  - log scale',
                ticks=[0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30], fmt='%g', extend='both')
    axs[2].set_title('Fume concentration')
    fig.suptitle(title, x=0.012, y=0.985, ha='left', fontsize=13, fontweight='bold', color=INK)
    if subtitle:
        fig.text(0.012, 0.935, subtitle, ha='left', fontsize=9.5, color=INK2)
    fig.subplots_adjust(left=0.045, right=0.99, top=0.88, bottom=0.03, wspace=0.14)
    fig.savefig(out, dpi=170, bbox_inches='tight', pad_inches=0.15)
    plt.close(fig)


def zoom_figure(case_dir, p, title, out, mean=False, subtitle=None):
    """Close-ups of the air-wash slot / ceiling jet and of the rim gap, speed + velocity vectors."""
    c = phpost.Case(case_dir, p, mean=mean)
    d = phgeom.derived(p)
    t = c.t
    U = c.cell('U')
    spd = np.hypot(U[:, 0], U[:, 2])
    s = np.maximum(c.cell('s'), 1e-6)
    fig, axs = plt.subplots(1, 3, figsize=(16.2, 5.6), gridspec_kw=dict(width_ratios=[1.55, 1.0, 1.0]))
    T = p['scheme'].upper() == 'T'
    v1 = [(38, 122), (d['z_ceil'] - 34, d['z_top'] + 3)]
    lift = p['lift']
    v2 = [(p['R_rim'] - 16, d['R_out'] + 3), (p['H_pan'] - 9, d['z_lid'] + 10)]
    v3 = [(d['R_bi'] - 14, p['R_basket_o'] + 12), (d['z_tray'] - 6, d['z_out'] + 5)]
    vmax = max(1.0, math.ceil(np.percentile(spd, 99.9) * 2) / 2)
    names = ['Air-wash slot and ceiling jet' if T else 'Ceiling region (no air-wash)', 'Rim gap', 'Basket band and cartridge plenum']
    for ax, (xl, yl), nm in zip(axs, (v1, v2, v3), names):
        field_panel(fig, ax, c, p, spd, CM_SPEED, PowerNorm(0.5, 0, vmax), 'speed |U|  (m/s)',
                    ticks=[0, 0.05 * vmax, 0.2 * vmax, 0.5 * vmax, vmax], fmt='%.2g', xlim=xl, ylim=yl)
        # vectors on a regular lattice (nearest cell), fixed length, direction only
        from scipy.spatial import cKDTree
        kd = cKDTree(np.column_stack([t.c_r, t.c_z]) * 1e3)
        nx = 30 if ax is axs[0] else 20
        step = (xl[1] - xl[0]) / nx
        gx, gy = np.meshgrid(np.arange(xl[0] + step / 2, xl[1], step), np.arange(yl[0] + step / 2, yl[1], step))
        dist, idx = kd.query(np.column_stack([gx.ravel(), gy.ravel()]))
        ok = dist < 0.75 * step
        u, w = U[idx, 0], U[idx, 2]
        mag = np.hypot(u, w)
        ok &= mag > 0.01
        ax.quiver(gx.ravel()[ok], gy.ravel()[ok], (u / np.maximum(mag, 1e-9))[ok], (w / np.maximum(mag, 1e-9))[ok],
                  color=INK, alpha=0.7, scale=1.0 / (0.72 * step), scale_units='xy', angles='xy', width=0.0032,
                  headwidth=3.6, headlength=4.2, zorder=4)
        ax.set_title(nm)
    fig.suptitle(title, x=0.012, y=0.985, ha='left', fontsize=13, fontweight='bold', color=INK)
    fig.text(0.012, 0.925, (subtitle + '   ' if subtitle else '') + 'Arrows show direction only (equal length).',
             ha='left', fontsize=9.5, color=INK2)
    fig.subplots_adjust(left=0.045, right=0.99, top=0.86, bottom=0.03, wspace=0.16)
    fig.savefig(out, dpi=170, bbox_inches='tight', pad_inches=0.15)
    plt.close(fig)


def glass_profile(c):
    """Quantities along the glass inner surface, ordered from the hole edge to the rim (arc length mm)."""
    t = c.t
    g = t.patch_slice('glass')
    fa = t.rz[t.f_edge[g, 0]]
    order = np.argsort(-(t.f_rc[g] * 0 + np.arange(g.stop - g.start)) * 0 + t.f_rc[g])     # by radius
    rc, zc = t.f_rc[g][order], t.f_zc[g][order]
    ln = t.f_len[g][order]
    sarc = (np.cumsum(ln) - 0.5 * ln) * 1e3
    out = dict(s_arc=sarc, r=rc * 1e3, z=zc * 1e3, area=t.f_area[g][order])
    for nm in ('T', 's', 'wallHeatFlux', 'qrExt', 'p'):
        if c.has(nm) or nm in ('T', 's', 'p'):
            try:
                out[nm] = c.lat(nm)[g][order]
            except Exception:
                pass
    return out


def convergence_figure(case_dir, title, out, log_names=('log.solver',)):
    arr = None
    for ln in log_names:
        pth = os.path.join(case_dir, ln)
        if os.path.exists(pth):
            arr = phpost.parse_log(pth)
    fig, axs = plt.subplots(1, 3, figsize=(16.2, 4.6))
    ax = axs[0]
    if arr is not None:
        it = np.arange(len(arr['time']))
        for k, (nm, lab) in enumerate((('Ux', 'U radial'), ('Uz', 'U axial'), ('h', 'enthalpy'), ('p_rgh', 'pressure'))):
            if nm in arr:
                ax.semilogy(arr['time'], arr[nm], color=CAT[k], lw=1.0, label=lab)
        ax.legend(ncol=2, loc='upper right')
    ax.set_title('Initial residuals')
    ax.set_xlabel('iteration')
    ax.grid(True, axis='y')
    cols, a = phpost.read_monitor(case_dir, 'mon_outlet')
    ax = axs[1]
    if a is not None:
        ax.plot(a[:, 0], a[:, 1] - 273.15, color=CAT[0], lw=1.6, label='cartridge face (mass-avg)')
    cols, g = phpost.read_monitor(case_dir, 'mon_glass')
    if g is not None:
        ax.plot(g[:, 0], g[:, 1] - 273.15, color=CAT[1], lw=1.6, label='glass inner (area-avg)')
    ax.set_title('Monitored temperatures (°C)')
    ax.set_xlabel('iteration')
    ax.grid(True, axis='y')
    ax.legend(loc='lower right')
    ax = axs[2]
    cols, r = phpost.read_monitor(case_dir, 'mon_rim_phi')
    cols, w = phpost.read_monitor(case_dir, 'mon_aw_phi')
    if r is not None and w is not None:
        n = min(len(r), len(w))
        tot = r[:n, 1] + w[:n, 1]
        ax.plot(r[:n, 0], 100 * w[:n, 1] / tot, color=CAT[0], lw=1.6)
        ax.set_title('Air-wash share of make-up flow (%)')
    elif r is not None:
        ax.plot(r[:, 0], r[:, 1], color=CAT[0], lw=1.6)
        ax.set_title('Rim inflow (kg/s per wedge)')
    ax.set_xlabel('iteration')
    ax.grid(True, axis='y')
    fig.suptitle(title, x=0.012, y=0.985, ha='left', fontsize=13, fontweight='bold', color=INK)
    fig.subplots_adjust(left=0.05, right=0.99, top=0.84, bottom=0.12, wspace=0.2)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def mesh_figure(case_dir, p, title, out):
    import phmesh
    t = phmesh.Topo(os.path.join(case_dir, 'mesh2d.npz'))
    d = phgeom.derived(p)
    polys = [t.rz[c[c >= 0]] * 1e3 for c in t.cells]
    fig, axs = plt.subplots(1, 4, figsize=(16.2, 5.2), gridspec_kw=dict(width_ratios=[1.25, 1.2, 0.8, 0.75]))
    views = [((-2, d['R_out'] + 6), (-6, d['z_top'] + 4), 'Whole half-section'),
             ((40, 84), (d['z_ceil'] - 14, d['z_top'] + 2), 'Air-wash annulus and slot'),
             ((p['R_rim'] - 5, d['R_out'] + 1.5), (p['H_pan'] - 4, d['z_lid'] + 5), 'Rim gap'),
             ((d['R_bi'] - 5, p['R_basket_o'] + 5), (d['z_tray'] - 3, d['z_out'] + 3), 'Band slots')]
    for ax, (xl, yl, nm) in zip(axs, views):
        ax.add_collection(PolyCollection(polys, facecolors='none', edgecolors='#256abf', linewidths=0.22))
        draw_solids(ax, p, lw=0.5, zorder=0)
        _frame(ax, p, xl, yl)
        ax.set_title(nm)
    fig.suptitle(title, x=0.012, y=0.985, ha='left', fontsize=13, fontweight='bold', color=INK)
    fig.subplots_adjust(left=0.045, right=0.99, top=0.88, bottom=0.08, wspace=0.22)
    fig.savefig(out, dpi=170, bbox_inches='tight', pad_inches=0.15)
    plt.close(fig)
