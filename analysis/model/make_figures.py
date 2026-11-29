"""
PanHalo V2 - design-review charts generated from panhalo_model.py.

    python3 make_figures.py            # writes PNG files (200 dpi) into ./figs

Every number plotted is computed by the model at run time; nothing is typed in.
Two configurations are shown throughout:
  "Brief default"  = data/params_default.json (provisional architecture as briefed)
  "Variant B"      = preset "variant_B" (model-suggested: larger cartridge, low-loss passages)
fig13-fig20 show the V2 fixed geometry (lead decisions 10 and 12, v2_final_report.compute()); the D3 versions are kept in
figs/D3/.
Fan data are recalled ratings / a design target from research/K04 (partly corrected from research/P01) and filter-media data
are representative values (see README section 8) - none of it is measured.

Chart style: one y-axis per panel, thin marks, recessive solid grid, colour-blind
checked palette (categorical order fixed; ordered series use a single-hue ramp).
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import PathPatch  # noqa: E402
from matplotlib.path import Path  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panhalo_model as m  # noqa: E402

FIGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
DPI = 200

# ---- palette (validated with the dataviz palette checker, light surface) ----------
SURFACE, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#898781"
GRID, AXIS = "#e1e0d9", "#c3c2b7"
CAT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
RAMP3 = ["#86b6ef", "#3987e5", "#1c5cab"]                 # ordinal, light -> dark
RAMP4 = ["#86b6ef", "#3987e5", "#1c5cab", "#0d366b"]
NEUTRAL_DARK, NEUTRAL_LIGHT = "#52514e", "#a8a69f"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": AXIS, "axes.linewidth": 0.8, "axes.labelcolor": INK2,
    "axes.spines.top": False, "axes.spines.right": False,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelcolor": INK2, "ytick.labelcolor": INK2,
    "xtick.major.size": 3, "ytick.major.size": 0,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.7,
    "grid.linestyle": "-", "axes.axisbelow": True,
    "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 1.9,
    "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round",
})


def title(ax, text, sub=None):
    nl = sub.count("\n") + 1 if sub else 0
    ax.set_title(text, loc="left", color=INK, fontsize=10.5, fontweight="bold", pad=8 + 11.5 * nl)
    if sub:
        ax.text(0.0, 1.02, sub, transform=ax.transAxes, color=INK2, fontsize=8.3, va="bottom",
                linespacing=1.25)


def note(fig, text):
    fig.text(0.01, 0.005, text, color=MUTED, fontsize=7.3, va="bottom", ha="left", wrap=True)


def dot(ax, x, y, color, hollow=False, size=7.5, z=5):
    """End / operating-point marker with a surface-coloured ring."""
    if hollow:
        ax.plot([x], [y], "o", ms=size, mfc=SURFACE, mec=color, mew=1.6, zorder=z)
    else:
        ax.plot([x], [y], "o", ms=size + 1.5, mfc=color, mec=SURFACE, mew=1.6, zorder=z)


def label(ax, x, y, text, dx=5, dy=0, ha="left", va="center", color=INK2, size=8.2):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va,
                color=color, fontsize=size, zorder=6)


def place_label(ax, x, y, text, curves, size=7.8,
                candidates=((9, -11), (9, -15), (9, -19), (9, -24), (9, -30), (9, -36), (9, 12), (9, 17),
                            (-9, -13), (-9, -19), (-9, 13))):
    """Put a text label near (x, y) at the first candidate offset (points) whose box does
    not touch any of the plotted curves (list of (x_array, y_array) in data units) and
    stays inside the axes.  Axis limits must be final."""
    fig = ax.figure
    tr, inv = ax.transData, ax.transData.inverted()
    px = fig.dpi / 72.0
    w = 0.64 * size * len(text) * px
    h = 1.3 * size * px
    x0p, y0p = tr.transform((x, y))
    (xl, yl), (xr, yr) = tr.transform((ax.get_xlim()[0], ax.get_ylim()[0])), tr.transform(
        (ax.get_xlim()[1], ax.get_ylim()[1]))
    pts = np.vstack([tr.transform(np.column_stack([np.asarray(cx, float), np.asarray(cy, float)]))
                     for cx, cy in curves])
    best = candidates[0]
    for dx, dy in candidates:
        bx0 = x0p + dx * px - (w if dx < 0 else 0.0)
        by0 = y0p + dy * px - 0.5 * h
        if bx0 < xl + 2 or bx0 + w > xr - 2 or by0 < yl + 2 or by0 + h > yr - 2:
            continue
        m_ = 3.5 * px
        inside = ((pts[:, 0] > bx0 - m_) & (pts[:, 0] < bx0 + w + m_) & (pts[:, 1] > by0 - m_)
                  & (pts[:, 1] < by0 + h + m_))
        if not inside.any():
            best = (dx, dy)
            break
    label(ax, x, y, text, dx=best[0], dy=best[1], ha="right" if best[0] < 0 else "left", size=size)


def hline(ax, y, text, x=0.995, va="bottom"):
    """Reference line (limit / target) in neutral ink with a text label."""
    ax.axhline(y, color=MUTED, lw=1.0, zorder=1)
    ax.text(x, y, " " + text + " ", transform=ax.get_yaxis_transform(), ha="right", va=va,
            color=INK2, fontsize=7.8)


def rounded_bar(ax, x, y0, y1, width, color, round_top=True, r_px=4.0):
    """Bar segment with a rounded data end (top) and a square base; the caller leaves a
    2 px surface gap between segments.  Axis limits must be final before calling."""
    inv = ax.transData.inverted()
    (ax0, ay0), (ax1, ay1) = inv.transform((0, 0)), inv.transform((r_px * DPI / 96.0, r_px * DPI / 96.0))
    rx, ry = min(ax1 - ax0, width / 2), min(ay1 - ay0, max(y1 - y0, 0) / 2)
    xl, xr = x - width / 2, x + width / 2
    if not round_top or y1 <= y0:
        verts = [(xl, y0), (xl, y1), (xr, y1), (xr, y0), (xl, y0)]
        codes = [Path.MOVETO, Path.LINETO, Path.LINETO, Path.LINETO, Path.CLOSEPOLY]
    else:
        verts = [(xl, y0), (xl, y1 - ry), (xl, y1), (xl + rx, y1), (xr - rx, y1), (xr, y1),
                 (xr, y1 - ry), (xr, y0), (xl, y0)]
        codes = [Path.MOVETO, Path.LINETO, Path.CURVE3, Path.CURVE3, Path.LINETO, Path.CURVE3,
                 Path.CURVE3, Path.LINETO, Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor=color, edgecolor="none", zorder=3))


def gap_data(ax, px=2.0):
    """Height of a px-wide surface gap in data units."""
    inv = ax.transData.inverted()
    return inv.transform((0, px * DPI / 96.0))[1] - inv.transform((0, 0))[1]


def save(fig, name):
    os.makedirs(FIGS, exist_ok=True)
    path = os.path.join(FIGS, name)
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print("wrote", path)


# ---- configurations ------------------------------------------------------------------
def configs():
    out = {}
    for name, preset in (("Brief default", None), ("Variant B", "variant_B")):
        p = m.load_params(preset=preset)
        s = m.System(p)
        fid, ok = m.select_fan(p, s)
        out[name] = dict(p=p, sys=s, fan=m.Fan(fid), reaches_normal=ok)
    return out


def describe(c):
    p, s = c["p"], c["sys"]
    geo = s.pleats()
    carb = {"combi": "carbon-loaded combi media", "bed": "separate carbon bed", "none": "no carbon"}[p["carbon"]["mode"]]
    return "%s, %.0f mm disc, %.0f x %.1f mm pleats (%.0f cm2), %s" % (
        s.media["label"].split(" (")[0], p["cartridge"]["diameter_m"] * 1e3,
        p["cartridge"]["pleat_depth_m"] * 1e3, p["cartridge"]["pleat_pitch_m"] * 1e3,
        geo["A_media"] * 1e4, carb)


# ---- fig 01: fan curves vs system curves ------------------------------------------------
def fig01(cfg):
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 5.5), sharey=True)
    q = np.linspace(0.3e-3, 10e-3, 60)
    for ax, (name, c) in zip(axes, cfg.items()):
        s, fan, p = c["sys"], c["fan"], c["p"]
        load = p["cartridge"]["loading_double_gm2"]            # media dP x 2
        clean = np.array([s.dp_total(x, fan.inlet_d) for x in q])
        loaded = np.array([s.dp_total(x, fan.inlet_d, load) for x in q])
        ax.plot(q * 1e3, clean, color=NEUTRAL_DARK, zorder=3)
        ax.plot(q * 1e3, loaded, color=NEUTRAL_LIGHT, zorder=2)
        ymax = 520.0
        ax.set_xlim(0, 10)
        ax.set_ylim(0, ymax)
        qd = np.linspace(q[0], q[-1], 400)
        curves = [(qd * 1e3, np.interp(qd, q, clean)), (qd * 1e3, np.interp(qd, q, loaded))]
        todo = []
        seen = []
        for k, (mode, qm) in enumerate(p["modes_Lps"].items()):
            req = m.required_speed(fan, s, qm * 1e-3)
            sr = min(req["speed_ratio"], fan.max_s)
            if any(abs(sr - x) < 1e-6 for x in seen):
                continue
            seen.append(sr)
            # review fix: a mode whose operating point coincides with an earlier one (e.g. normal
            # reached just below the maximum speed) is labelled on that point instead of overprinted
            op = m.operating_point(fan, s, sr * fan.N_rated)
            tag = mode if req["feasible"] else "max"
            near = [i for i, t in enumerate(todo) if abs(t[0] - op["Q_ref"] * 1e3) < 0.15 and abs(t[1] - op["dp"]) < 0.03 * t[1]]
            if near:
                i = near[0]
                x0, y0, t0, s0 = todo[i]
                todo[i] = (x0, y0, t0 + " = " + tag, s0)
                todo.append((None, None, None, "%s %.1f L/s, %.0f rpm, %.1f W" % (tag, op["Q_ref"] * 1e3, sr * fan.N_rated,
                                                                             op["P_elec_W"])))
                continue
            avail = []
            for x in q:
                st = s.breakdown(x, fan.inlet_d)["state"]
                avail.append(fan.dp(st["Q_gas"], sr, st["rho_gas"]))
            avail = np.array(avail)
            keep = avail > 0
            ax.plot(q[keep] * 1e3, avail[keep], color=RAMP3[k], zorder=4)
            opl = m.operating_point(fan, s, sr * fan.N_rated, loading_gm2=load)
            dot(ax, op["Q_ref"] * 1e3, op["dp"], RAMP3[k])
            dot(ax, opl["Q_ref"] * 1e3, opl["dp"], RAMP3[k], hollow=True)
            curves.append((qd[qd <= q[keep][-1]] * 1e3, np.interp(qd[qd <= q[keep][-1]], q[keep], avail[keep])))
            todo.append((op["Q_ref"] * 1e3, op["dp"], tag,
                         "%s %.1f L/s, %.0f rpm, %.1f W" % (tag, op["Q_ref"] * 1e3, sr * fan.N_rated,
                                                            op["P_elec_W"])))
        fig.canvas.draw()
        for x_, y_, t_, _ in todo:
            if x_ is not None:
                place_label(ax, x_, y_, t_, curves, size=8.2)
        ax.set_xlabel("Exhaust flow (L/s at room conditions)")
        ops = [t[3] for t in todo]
        lines = ["  |  ".join(ops[:2])] + ops[2:] + [" "] * (3 - max(len(ops), 2))
        title(ax, name, describe(c) + "\nFan: " + fan.label + "\n" + "\n".join(lines))
    axes[0].set_ylabel("Static pressure (Pa)")
    h = [plt.Line2D([], [], color=NEUTRAL_DARK, label="system curve, clean filter"),
         plt.Line2D([], [], color=NEUTRAL_LIGHT, label="system curve, loaded filter (media dP x 2)"),
         plt.Line2D([], [], color=RAMP3[1], label="fan pressure available at the speed shown"),
         plt.Line2D([], [], ls="none", marker="o", ms=8, mfc=NEUTRAL_DARK, mec=SURFACE, mew=1.6,
                    label="operating point, clean filter"),
         plt.Line2D([], [], ls="none", marker="o", ms=7, mfc=SURFACE, mec=NEUTRAL_DARK, mew=1.6,
                    label="same fan speed, loaded filter")]
    axes[1].legend(handles=h, loc="upper left")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, "Cooking state: pan floor 230 C, 0.3 g/s vapour. Fan data: research/K04 recall, research/P01 datasheets where cited, "
              "design target; none measured. Speeds: those needed for 3 / 5 / 7.5 L/s,\ncapped at the fan's maximum speed. "
              "Available fan pressure is for the hot exhaust gas: it sags at low flow because the gas is hotter and less dense there.")
    save(fig, "fig01_fan_vs_system.png")


# ---- fig 02: pressure-drop breakdown -----------------------------------------------------
def fig02(cfg):
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.8), sharey=True)
    flows = [3.0, 5.0, 7.5]
    for ax, (name, c) in zip(axes, cfg.items()):
        s = c["sys"]
        ax.set_xlim(-0.6, 2.6)
        ax.set_ylim(0, 540)
        gap = gap_data(ax)
        for i, qf in enumerate(flows):
            bd = s.breakdown(qf * 1e-3, c["fan"].inlet_d)
            y = 0.0
            vals = [(g, bd["dp"][g]) for g in m.GROUPS if bd["dp"][g] > 0.05]
            for n, (g, v) in enumerate(vals):
                top = n == len(vals) - 1
                rounded_bar(ax, i, y + (gap if n else 0.0), y + v, 0.34, CAT[m.GROUPS.index(g)], round_top=top)
                if v > 26:
                    col = CAT[m.GROUPS.index(g)]
                    ax.text(i, y + v / 2, "%.0f" % v, ha="center", va="center", fontsize=7.6,
                            color="#0b0b0b" if col == "#eda100" else "#ffffff")
                y += v
            ax.text(i, y + 8, "%.0f Pa" % y, ha="center", va="bottom", color=INK, fontsize=9, fontweight="bold")
        ax.set_xticks(range(3))
        ax.set_xticklabels(["%.1f L/s" % f for f in flows])
        ax.tick_params(axis="x", length=0)
        title(ax, name, describe(c))
    axes[0].set_ylabel("Pressure loss (Pa)")
    handles = [plt.Rectangle((0, 0), 1, 1, color=CAT[i]) for i in range(len(m.GROUPS))]
    axes[1].legend(handles[::-1], m.GROUPS[::-1], loc="upper right", title="stacked bottom to top",
                   title_fontsize=7.8, handlelength=1.0, handleheight=1.0)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    note(fig, "Clean filter, cooking state (pan 230 C, 0.3 g/s vapour). Numbers inside segments are Pa (shown where they fit); "
              "every value is tabulated in README.md.")
    save(fig, "fig02_dp_breakdown.png")


# ---- fig 03: gas and glass temperatures --------------------------------------------------
def fig03(cfg):
    p = cfg["Brief default"]["p"]
    q = np.linspace(2e-3, 9e-3, 29)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.2, 4.6))
    pans = [180.0, 230.0, 260.0]
    for k, Tf in enumerate(pans):
        Tw = p["pan"]["T_wall_C"] * Tf / p["pan"]["T_floor_C"]
        T = [m.thermal_steady(p, x, T_floor_C=Tf, T_wall_C=Tw)["T_gas_C"] for x in q]
        a1.plot(q * 1e3, T, color=RAMP3[k])
        dot(a1, q[-1] * 1e3, T[-1], RAMP3[k])
        label(a1, q[-1] * 1e3, T[-1], "pan %.0f C" % Tf, dx=8, dy=(-3, -2, 3)[k])
    pg = m.load_params(preset="gas_hob")
    Tg = [m.thermal_steady(pg, x)["T_gas_C"] for x in q]
    a1.plot(q * 1e3, Tg, color=CAT[1])
    dot(a1, q[-1] * 1e3, Tg[-1], CAT[1])
    label(a1, q[-1] * 1e3, Tg[-1], "pan 230 C, make-up\nair at 90 C (gas hob)", dx=8)
    hline(a1, 70.0, "PP electret media / hot-melt limit ~70 C", x=0.76, va="bottom")
    hline(a1, 120.0, "glass-fibre media limit ~120 C", x=0.76, va="bottom")
    a1.set_xlim(2, 11.2)
    a1.set_ylim(20, 140)
    a1.set_xticks(range(2, 10))
    a1.set_xlabel("Exhaust flow (L/s at room conditions)")
    a1.set_ylabel("Gas temperature at the filter face (C)")
    title(a1, "Gas temperature at the filter", "Empty pan (worst case), 0.3 g/s vapour, air-wash scheme")
    # glass temperature with / without air-wash
    series = [("T", "air-wash (scheme T)", CAT[0]), ("R", "rim make-up only (scheme R)", CAT[1])]
    for key, lab, col in series:
        Tg = [m.glass_temperature_compare(p, x)[key]["T_glass_in_C"] for x in q]
        a2.plot(q * 1e3, Tg, color=col, label=lab)
        dot(a2, q[-1] * 1e3, Tg[-1], col)
        label(a2, q[-1] * 1e3, Tg[-1], lab.split(" (")[0], dx=8)
    off = m.fan_off_state(p)
    hline(a2, off["T_glass_in_C"], "fan off (chimney flow only): %.0f C" % off["T_glass_in_C"], x=0.80)
    a2.set_xlim(2, 11.2)
    a2.set_ylim(20, 140)
    a2.set_xticks(range(2, 10))
    a2.set_xlabel("Exhaust flow (L/s at room conditions)")
    a2.set_ylabel("Mean inner glass temperature (C)")
    a2.legend(loc="lower left")
    title(a2, "Glass temperature, pan 230 C", "Area-mean of the dome; the air-wash film parameters are placeholders")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, "Lumped steady energy balance (4-surface radiation + convection); pan wall temperature scaled with the floor "
              "(180 C at a 230 C floor), pan emissivity 0.8.\nFood on the pan lowers all curves; "
              "calibrate the film effectiveness (0.5) and wall-jet h (12 W/m2K) against the CFD.")
    save(fig, "fig03_temperatures.png")


# ---- fig 04: moisture ----------------------------------------------------------------------
def fig04(cfg):
    p = cfg["Brief default"]["p"]
    q = np.linspace(2e-3, 9e-3, 29)
    evaps = [0.1, 0.3, 0.6, 1.0]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.2, 4.6))
    for k, ev in enumerate(evaps):
        Td, RH = [], []
        for x in q:
            th = m.thermal_steady(p, x, evap_gps=ev)
            ms = m.moist_state(x, ev * 1e-3, th["T_gas_C"], p["ambient"])
            Td.append(ms["T_dew_C"])
            RH.append(100 * ms["RH"])
        for ax, y in ((a1, Td), (a2, RH)):
            ax.plot(q * 1e3, y, color=RAMP4[k])
            dot(ax, q[-1] * 1e3, y[-1], RAMP4[k])
            label(ax, q[-1] * 1e3, y[-1], "%.1f g/s" % ev, dx=8)
    hline(a1, p["ambient"]["T_C"], "room temperature %.0f C" % p["ambient"]["T_C"], x=0.50, va="top")
    for ax in (a1, a2):
        ax.set_xlim(2, 10.2)
        ax.set_xticks(range(2, 10))
        ax.set_xlabel("Exhaust flow (L/s at room conditions)")
    a1.set_ylim(10, 100)
    a1.set_ylabel("Dew point (C)")
    title(a1, "Dew point of the exhaust", "Lines: water evaporation rate. Any surface colder than the dew point collects condensate")
    a2.set_ylim(0, 100)
    a2.set_ylabel("Relative humidity at the filter (%)")
    hline(a2, 60.0, "carbon capacity falls quickly above ~60 % RH", x=0.86)
    title(a2, "Relative humidity at the filter face", "Room air 25 C / 50 % RH, pan 230 C")
    h = [plt.Line2D([], [], color=RAMP4[k], label="%.1f g/s evaporated" % e) for k, e in enumerate(evaps)]
    a2.legend(handles=h, loc="lower right", bbox_to_anchor=(0.86, 0.0), ncol=2)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    note(fig, "Saturation pressure: Hyland-Wexler (ASHRAE). RH uses the gas temperature of each case (more vapour = hotter gas). "
              "Steady state only: a cold cartridge condenses during warm-up; steam bursts are not covered.")
    save(fig, "fig04_moisture.png")


# ---- fig 05: noise vs flow -------------------------------------------------------------------
def fig05(cfg):
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 6.1), sharey=True)
    fans = ["v1_blower", "delta_bfb0712hh", "samesky_cbm7530bf_160", "delta_bfb1012vh", "class_12032_h", "bc_100x25_cots",
            "custom_bc80_target"]
    for ax, (name, c) in zip(axes, cfg.items()):
        s = c["sys"]
        ends = []
        for k, fid in enumerate(fans):
            fan = m.Fan(fid)
            qmax = m.operating_point(fan, s, fan.max_s * fan.N_rated)["Q_ref"]
            qs = np.linspace(min(1.5e-3, 0.7 * qmax), qmax, 22)
            L, lo, hi = [], [], []
            for x in qs:
                n = m.system_noise(fan, m.required_speed(fan, s, x), s, 1.0)
                L.append(n["total_dBA"]), lo.append(n["total_lo"]), hi.append(n["total_hi"])
            ax.plot(qs * 1e3, L, color=CAT[k], label=fan.label, zorder=4)
            if fid == c["fan"].id:
                ax.fill_between(qs * 1e3, lo, hi, color=CAT[k], alpha=0.10, lw=0, zorder=1)
            dot(ax, qs[-1] * 1e3, L[-1], CAT[k])
            ends.append((qs[-1] * 1e3, L[-1]))
        hline(ax, 45.0, "45 dBA target", x=0.995)
        for mode, qm in c["p"]["modes_Lps"].items():
            ax.axvline(qm, color=GRID, lw=0.7, zorder=0)
            ax.text(qm, 69.3, " " + mode, color=MUTED, fontsize=7.6, va="top", ha="left")
        ax.set_xlim(1, 10)
        ax.set_ylim(25, 70)
        ax.set_xlabel("Exhaust flow (L/s at room conditions)")
        title(ax, name, describe(c) + "\nDot = maximum speed (highest flow). Shaded band = uncertainty of the selected fan")
    axes[0].set_ylabel("Sound pressure level at 1 m (dBA)")
    hs, ls = axes[1].get_legend_handles_labels()
    fig.legend(hs, ls, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.065), fontsize=8.2, columnspacing=2.5)
    fig.tight_layout(rect=(0, 0.24, 1, 1))
    note(fig, "Bare fan, free field: L = catalog dBA + 50 lg(N/N_rated), +5 dB when the fan runs left of its stall knee (the steps); "
              "band = exponent 40-60, +/-3 dB unit tolerance, installation -6 dB (treated) to +5 dB.\nFlow noise of slots "
              "and perforations (VDI 2081-type estimate) is included and negligible. Fan ratings: research/K04 recall and research/P01 datasheets, not measured.")
    save(fig, "fig05_noise_vs_flow.png")


# ---- fig 06: battery runtime -----------------------------------------------------------------
def fig06(cfg):
    c = cfg["Variant B"]
    p, s, fan = c["p"], c["sys"], c["fan"]
    cells = m.load_batteries()["cells"]
    ids = ["liion_18650_3000", "liion_18650_3500", "liion_21700_5000", "lfp_18650_1500", "liion_2s_18650_3000"]
    modes = list(p["modes_Lps"].items())
    res = {mode: m.evaluate_mode(s, fan, qm * 1e-3) for mode, qm in modes}
    fig, ax = plt.subplots(figsize=(9.6, 4.9))
    w = 0.10
    ymax = 0.0
    rows = {}
    for j, cid in enumerate(ids):
        rows[cid] = [m.battery_runtime(cells[cid], res[mode]["P_load_W"], p["electronics"]["boost_eff"],
                                       p["battery"]["usable_frac"], 1.0, p["battery"]["session_min"])["runtime_min"]
                     for mode, _ in modes]
        ymax = max(ymax, max(rows[cid]))
    ax.set_xlim(-0.6, len(modes) - 0.4)
    ax.set_ylim(0, ymax * 1.12)
    for j, cid in enumerate(ids):
        for i, v in enumerate(rows[cid]):
            x = i + (j - (len(ids) - 1) / 2) * (w + 0.035)
            rounded_bar(ax, x, 0.0, v, w, CAT[j])
            if cid == p["battery"]["id"]:
                ax.text(x, v + ymax * 0.012, "%.0f" % v, ha="center", va="bottom", fontsize=8, color=INK)
    ax.set_xticks(range(len(modes)))
    ax.set_xticklabels(["%s\n%.1f L/s%s, %.1f W" % (mode, res[mode]["Q_Lps"],
                                                    "" if res[mode]["reached"] else " (max)",
                                                    res[mode]["P_load_W"]) for mode, _ in modes])
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel("Runtime per charge (min)")
    sec = ax.secondary_yaxis("right", functions=(lambda v: v / p["battery"]["session_min"],
                                                 lambda v: v * p["battery"]["session_min"]))
    sec.set_ylabel("%.0f-minute cooking sessions per charge (same scale)" % p["battery"]["session_min"])
    sec.spines["right"].set_visible(False)
    sec.tick_params(axis="y", length=0)
    h = [plt.Rectangle((0, 0), 1, 1, color=CAT[j]) for j in range(len(ids))]
    ax.legend(h, [cells[c_]["label"] for c_ in ids], loc="upper right", handlelength=1.0, handleheight=1.0)
    title(ax, "Runtime per charge by mode - Variant B, " + fan.label,
          "Fresh cell, %.0f %% usable capacity, %.0f %% converter efficiency, electronics %.2f W. Values shown for the default cell"
          % (100 * p["battery"]["usable_frac"], 100 * p["electronics"]["boost_eff"], p["electronics"]["standby_W"]))
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    note(fig, "Load = fan electrical power at the operating point + electronics. End-of-life cells (80 % capacity) give 80 % of these values. "
              "Fan power: research/K04 design target, not measured.")
    save(fig, "fig06_runtime.png")


# ---- fig 07: thermal plume of the open pan ----------------------------------------------------
def fig07(cfg):
    c = cfg["Variant B"]
    p = c["p"]
    D = 2.0 * p["pan"]["r_rim_m"]
    z = np.linspace(0.0, 0.45, 91)
    fig, ax = plt.subplots(figsize=(9.2, 4.9))
    cases = [(p["cooking"]["phi_conv_open_W"], "electric / induction, %.0f W convective"),
             (400.0, "electric worst case, %.0f W"),
             (p["cooking"]["phi_conv_gas_W"], "gas burner, %.0f W")]
    for k, (phi, lab) in enumerate(cases):
        qv = m.plume_flow_vdi(phi, z, D) * 1e3
        ax.plot(z * 1e3, qv, color=RAMP3[k], label=lab % phi)
        dot(ax, z[-1] * 1e3, qv[-1], RAMP3[k])
        label(ax, z[-1] * 1e3, qv[-1], "%.0f W" % phi, dx=8)
    mtt = m.plume_flow_mtt(cases[0][0], z + 1.26 * D) * 1e3
    ax.plot(z * 1e3, mtt, color=NEUTRAL_LIGHT, lw=1.2, zorder=2,
            label="Morton-Taylor-Turner point source, 250 W (alpha = 0.13)")
    boost = m.evaluate_mode(c["sys"], c["fan"], p["modes_Lps"]["boost"] * 1e-3)
    hline(ax, boost["Q_gas_Lps"], "boost: %.1f L/s reference = %.1f L/s of hot gas at the fan (Variant B, %s)"
          % (boost["Q_Lps"], boost["Q_gas_Lps"], "reached" if boost["reached"] else "fan at maximum speed"), x=0.90)
    hline(ax, p["modes_Lps"]["normal"], "normal: %.1f L/s" % p["modes_Lps"]["normal"], x=0.90, va="top")
    for zz, t in ((p["pan"]["height_m"], "pan rim"), (p["pan"]["height_m"] + p["dome"]["rise_m"], "dome ceiling")):
        ax.axvline(zz * 1e3, color=GRID, lw=0.8, zorder=0)
        ax.text(zz * 1e3, 58.5, " " + t, color=MUTED, fontsize=7.8, va="top")
    ax.set_xlim(0, 500)
    ax.set_ylim(0, 60)
    ax.set_xlabel("Height above the pan floor (mm)")
    ax.set_ylabel("Plume volume flow (L/s)")
    ax.legend(loc="upper left", bbox_to_anchor=(0.36, 0.99))
    title(ax, "Thermal plume above an open 28 cm pan vs what the fan can move",
          "q = 0.005 Phi^(1/3) (z + 1.26 D)^(5/3)  (ASHRAE / VDI 2052 form). An open or tilted lid must swallow the whole plume")
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    note(fig, "Convective source strengths from research/K03 (electric 250-400 W, gas 1.0-2.4 kW). The closed dome needs only the "
              "inlet under-pressure to exceed the 0.1-0.25 Pa stack head.")
    save(fig, "fig07_plume.png")


# ---- fig 08: granular carbon: single-pass efficiency and pressure drop ------------------------
def fig08(cfg):
    c = cfg["Variant B"]
    p, s = c["p"], c["sys"]
    st = s.state(p["modes_Lps"]["normal"] * 1e-3)
    cb = p["carbon"]
    A = cb["bed_face_area_m2"]
    v = st["Q_gas"] / A
    d = np.linspace(0.5e-3, 4.0e-3, 71)
    depths = [4e-3, 8e-3, 12e-3, 16e-3]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.2, 4.7))
    for k, L in enumerate(depths):
        eta = [100 * m.carbon_ntu(v, L, x, cb["bed_void"], st["T_gas_C"], cb["D_ab_25C_m2s"],
                                  sphericity=cb["bed_sphericity"])["eta"] for x in d]
        dp = [m.ergun_dp(v, L, x, cb["bed_void"], st["rho_gas"], st["mu_gas"], cb["bed_sphericity"]) for x in d]
        a1.plot(d * 1e3, eta, color=RAMP4[k])
        a2.plot(d * 1e3, dp, color=RAMP4[k])
        label(a1, d[-1] * 1e3, eta[-1], "%.0f mm" % (L * 1e3), dx=6)
        label(a2, d[-1] * 1e3, dp[-1], "%.0f mm" % (L * 1e3), dx=6)
    r = m.carbon_ntu(v, cb["bed_depth_m"], cb["bed_granule_d_m"], cb["bed_void"], st["T_gas_C"],
                     cb["D_ab_25C_m2s"], sphericity=cb["bed_sphericity"])
    dpB = m.ergun_dp(v, cb["bed_depth_m"], cb["bed_granule_d_m"], cb["bed_void"], st["rho_gas"],
                     st["mu_gas"], cb["bed_sphericity"])
    dot(a1, cb["bed_granule_d_m"] * 1e3, 100 * r["eta"], CAT[1])
    label(a1, cb["bed_granule_d_m"] * 1e3, 100 * r["eta"], "Variant B bed: %.0f %%" % (100 * r["eta"]), dx=-8, dy=-12, ha="right")
    dot(a2, cb["bed_granule_d_m"] * 1e3, dpB, CAT[1])
    a2.annotate("Variant B bed: %.0f Pa" % dpB, (cb["bed_granule_d_m"] * 1e3, dpB), xytext=(2.9, 700.0),
                ha="left", va="center", color=INK2, fontsize=8.2,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8, shrinkB=5))
    for ax in (a1, a2):
        ax.set_xlim(0.5, 4.6)
        ax.set_xticks([0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4])
        ax.set_xlabel("Granule diameter (mm)")
    a1.set_ylim(0, 100)
    a1.set_ylabel("Initial single-pass removal (%)")
    title(a1, "Carbon bed: gas-film-limited removal (upper bound)",
          "eta = 1 - exp(-NTU), Wakao-Funazkri Sherwood number. Lines: bed depth")
    a2.set_yscale("log")
    a2.set_ylim(5, 5000)
    a2.set_ylabel("Pressure drop (Pa, log scale)")
    hline(a2, 50.0, "50 Pa", x=0.14)
    title(a2, "Carbon bed: Ergun pressure drop",
          "%.0f cm2 face, %.1f L/s of gas at %.0f C (superficial %.2f m/s), void %.2f, sphericity %.2f"
          % (A * 1e4, st["Q_gas"] * 1e3, st["T_gas_C"], v, cb["bed_void"], cb["bed_sphericity"]))
    h = [plt.Line2D([], [], color=RAMP4[k], label="%.0f mm bed depth" % (L * 1e3)) for k, L in enumerate(depths)]
    a1.legend(handles=h, loc="lower left")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, "Initial efficiency for a well-adsorbed vapour on fresh carbon: it ignores pore diffusion, capacity, humidity and "
              "bypass, and beds shallower than ~5 granule diameters leak more than shown.\nLight or polar odorants "
              "(formaldehyde, ammonia) need impregnated carbon and are removed far less.")
    save(fig, "fig08_carbon_ntu.png")


# ---- fig 09: V1 vs V2 -------------------------------------------------------------------------
def fig09(cfg):
    fanV1 = m.Fan("v1_blower")
    v1s, v1l = m.SystemV1(sealed_rim=True), m.SystemV1(sealed_rim=False)
    cB = cfg["Variant B"]
    sB = m.System(cB["p"], thermal="cold")
    fanB = cB["fan"]
    q = np.linspace(0.2e-3, 9e-3, 45)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.6, 4.9), gridspec_kw={"width_ratios": [1.25, 1.0]})
    ytop = 260.0
    for sysx, col, lab, frac, right in ((v1s, NEUTRAL_DARK, "V1 system,\nrim sealed", 0.90, False),
                                        (v1l, NEUTRAL_LIGHT, "V1 system, rim\nleaking 6.6 cm2", 0.90, False),
                                        (sB, "#6f6d68", "V2 Variant B system", 0.70, True)):
        y = np.array([sysx.dp_total(x, fanB.inlet_d if sysx is sB else None) for x in q])
        a1.plot(q * 1e3, y, color=col)
        i = min(int(np.searchsorted(y, frac * ytop)), len(q) - 1)
        label(a1, q[i] * 1e3, y[i], lab, dx=9 if right else -7, dy=-7 if right else 6,
              ha="left" if right else "right", va="center", size=7.8)
    a1.plot(fanV1.Q * 1e3, fanV1.dP, color=CAT[1])
    label(a1, fanV1.Q[5] * 1e3, fanV1.dP[5], "V1 blower at 3300 rpm (rated)", dx=-8, dy=-12, ha="right", size=7.8)
    reqB = m.required_speed(fanB, sB, cB["p"]["modes_Lps"]["normal"] * 1e-3)
    qB, pB = fanB.Q * reqB["speed_ratio"] * 1e3, fanB.dP * reqB["speed_ratio"] ** 2
    a1.plot(qB, pB, color=CAT[0])
    label(a1, 0.1, float(pB[0]), "V2 fan at %.0f rpm" % reqB["speed_rpm"], dx=0, dy=7,
          ha="left", va="bottom", size=7.8)
    rows = []

    def tag(x, y, letter):
        a1.annotate(letter, (x, y), xytext=(0, 11), textcoords="offset points", ha="center", va="bottom",
                    color=INK, fontsize=9, fontweight="bold", zorder=7,
                    bbox=dict(boxstyle="round,pad=0.15", fc=SURFACE, ec="none"))

    for sysx, name, letter in ((v1s, "V1, rim sealed", "A"), (v1l, "V1, rim leaking", "B")):
        op = m.operating_point(fanV1, sysx)
        dot(a1, op["Q_ref"] * 1e3, op["dp"], CAT[1])
        tag(op["Q_ref"] * 1e3, op["dp"], letter)
        d = op["breakdown"]["dp"]
        rows.append((letter + "   " + name + "\n%.1f L/s, %.0f Pa, %.0f m/s in the holes" % (
            op["Q_ref"] * 1e3, op["dp"], op["breakdown"]["info"]["V_hole"]),
                     d["Make-up holes + rim"], d["100-micron pad"] + d["Carbon sheet"],
                     d["Screen + foam"] + d["Fan inlet"] + d["Exhaust slots"]))
    dot(a1, reqB["Q_ref"] * 1e3, reqB["dp"], CAT[0])
    tag(reqB["Q_ref"] * 1e3, reqB["dp"], "C")
    dB = reqB["breakdown"]["dp"]
    rows.append(("C   V2 Variant B\n%.1f L/s, %.0f Pa, %.1f m/s in the air-wash slot" % (
        reqB["Q_ref"] * 1e3, reqB["dp"], reqB["breakdown"]["state"]["split"]["V_slot_exit"]),
        dB["Make-up inlet"], dB["Particulate media"] + dB["Pleat channels"] + dB["Carbon"],
        dB["Intake band + turn"] + dB["Grease mesh"] + dB["Fan inlet"] + dB["Exhaust slot"]))
    a1.set_xlim(0, 9)
    a1.set_ylim(0, ytop)
    a1.set_xlabel("Flow (L/s, room-temperature bench condition)")
    a1.set_ylabel("Static pressure (Pa)")
    h = [plt.Line2D([], [], color=NEUTRAL_DARK, label="system curves (gray)"),
         plt.Line2D([], [], color=CAT[1], label="V1 blower"), plt.Line2D([], [], color=CAT[0], label="V2 fan")]
    a1.legend(handles=h, loc="lower right", fontsize=7.8, ncol=3, bbox_to_anchor=(1.0, 1.0), borderaxespad=0.2)
    title(a1, "V1 runs at full speed at the top of its fan curve",
          "Bench (cold) condition. V1 losses are assumptions documented in README (none measured)\n ")
    # right: where the fan pressure goes
    names = ["make-up air path", "filter media + carbon", "screens, fan inlet, exhaust"]
    a2.set_xlim(0, 100)
    a2.set_ylim(-0.6, len(rows) - 0.4)
    a2.grid(False)
    for i, row in enumerate(rows[::-1]):
        tot = sum(row[1:])
        x0 = 0.0
        for k, v in enumerate(row[1:]):
            wv = 100 * v / tot
            a2.barh(i, wv - 0.5, left=x0 + 0.25, height=0.32, color=CAT[k], zorder=3)
            if wv > 9:
                a2.text(x0 + wv / 2, i, "%.0f %%" % wv, ha="center", va="center", color="#ffffff", fontsize=8)
            x0 += wv
        a2.text(0, i + 0.24, row[0], va="bottom", ha="left", color=INK2, fontsize=8.2, linespacing=1.25)
    a2.set_yticks([])
    a2.spines["left"].set_visible(False)
    a2.set_xlabel("Share of the fan pressure (%)")
    h = [plt.Rectangle((0, 0), 1, 1, color=CAT[k]) for k in range(3)]
    a2.legend(h, names, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, fontsize=7.8,
              handlelength=1.0, handleheight=1.0, columnspacing=1.2)
    a2.set_title("Where the fan pressure is spent", loc="left", color=INK, fontsize=10.5, fontweight="bold", pad=30)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    note(fig, "V1 filter stack (20-mesh screen, 40 PPI foam, '100 micron' pad, 2 mm carbon sheet) has almost no fine-particle "
              "efficiency; V2 spends its pressure in an E11 pleat pack and a carbon bed.")
    save(fig, "fig09_v1_vs_v2.png")


# ---- fig 10: design map: pressure at normal flow vs media area ------------------------------
def fig10(cfg):
    base = cfg["Variant B"]["p"]
    qn = base["modes_Lps"]["normal"] * 1e-3
    dias = np.linspace(0.062, 0.132, 15)
    grades = [("MERV15_glass", RAMP4[0]), ("E10_glass", RAMP4[1]), ("E11_glass", RAMP4[2]), ("E12_glass", RAMP4[3]),
              ("E11_electret_PP", CAT[1])]
    media = m.load_media()["media"]
    fig, ax = plt.subplots(figsize=(9.6, 5.2))
    for gname, col in grades:
        A, dp = [], []
        for dd in dias:
            p = m.load_params({"cartridge": {"media": gname, "diameter_m": float(dd)}, "carbon": {"mode": "none"}},
                              preset="variant_B")
            s = m.System(p)
            A.append(s.pleats()["A_media"] * 1e4)
            dp.append(s.dp_total(qn))
        ax.plot(A, dp, color=col, label=media[gname]["label"])
        dot(ax, A[-1], dp[-1], col)
        if gname in ("E12_glass", "E11_glass"):
            label(ax, A[-1], dp[-1], gname.split("_")[0], dx=8, dy=9 if gname == "E12_glass" else 0)
    # what the fans can supply at this flow (hot gas, rated speed)
    sref = m.System(m.load_params({"carbon": {"mode": "none"}}, preset="variant_B"))
    st = sref.state(qn)
    for fid, short in (("v1_blower", "V1 blower"), ("delta_bfb0712hh", "75 x 30 scroll, Delta BFB0712HH"),
                       ("samesky_cbm7530bf_160", "75 x 30 scroll, Same Sky CBM-7530BF-160"),
                       ("delta_bfb1012vh", "97 x 33 scroll, Delta BFB1012VH"),
                       ("custom_bc80_target", "custom 80 mm BC wheel (target)")):
        fan = m.Fan(fid)
        y_lim = fan.dp(st["Q_gas"], fan.max_s, st["rho_gas"])
        if fid == "v1_blower":       # label below its line, clear of the 75 x 30 label just above
            hline(ax, y_lim, "fan limit: " + short, x=0.995, va="top")
        else:
            hline(ax, y_lim, "fan limit: " + short, x=0.995)
    for a_cm2, t in ((m.System(m.load_params()).pleats()["A_media"] * 1e4, "brief default\ncartridge area"),
                     (m.System(base).pleats()["A_media"] * 1e4, "Variant B\ncartridge area")):
        ax.axvline(a_cm2, color=GRID, lw=0.8, zorder=0)
        ax.text(a_cm2, 6, " " + t, color=MUTED, fontsize=7.8, va="bottom", linespacing=1.2)
    ax.set_xlim(400, 3700)
    ax.set_ylim(0, 480)
    ax.set_xlabel("Pleated media area (cm2)")
    ax.set_ylabel("System pressure at %.0f L/s, clean (Pa)" % (qn * 1e3))
    ax.legend(loc="upper right", bbox_to_anchor=(1.0, 0.995))
    title(ax, "Media area and grade set the fan pressure at normal flow",
          "Low-loss passages of Variant B, no carbon stage (the Variant B carbon bed adds about %.0f Pa), 30 x 2.5 mm pleats, "
          "area varied by disc diameter" % m.System(base).breakdown(qn)["dp"]["Carbon"])
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, "Fan limit = static pressure the fan can supply at this flow at its maximum speed (hot gas). "
              "MERV 15 and the electret E11 curve coincide.\nMedia pressure drops are representative values "
              "(quality factor 0.026 1/Pa at 5.3 cm/s) - replace with supplier data. Electret efficiency decays under oily aerosol.")
    save(fig, "fig10_design_map.png")


# ---- fig 11: module / battery transient -----------------------------------------------------
def fig11(cfg):
    p = cfg["Variant B"]["p"]
    runs = [("run_on", "fan runs on at 3 L/s after the cook", CAT[0]),
            ("off", "fan off after the cook", CAT[1]),
            ("burner_on", "fan off, pan stays hot (flat battery)", CAT[2])]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.2, 4.6))
    for key, lab, col in runs:
        tr = m.transient_module(p, Q_cook_Lps=p["modes_Lps"]["normal"], soak=key)
        t = tr["t_s"] / 60.0
        a1.plot(t, tr["T_lower_C"], color=col, label=lab)
        a2.plot(t, tr["T_batt_C"], color=col, label=lab)
        dot(a1, t[-1], tr["T_lower_C"][-1], col)
        dot(a2, t[-1], tr["T_batt_C"][-1], col)
        label(a1, t[-1], tr["T_lower_C"][-1], "%.0f C" % tr["T_lower_C"][-1], dx=8)
        label(a2, t[-1], tr["T_batt_C"][-1], "%.0f C" % tr["T_batt_C"][-1], dx=8)
    for ax in (a1, a2):
        ax.axvline(15.0, color=GRID, lw=0.8, zorder=0)
        ax.set_xlim(0, 39)
        ax.set_xticks([0, 5, 10, 15, 20, 25, 30, 35])
        ax.set_xlabel("Time (min); cook ends at 15 min")
    a1.set_ylim(20, 160)
    a1.set_ylabel("Lower module (tray, basket) temperature (C)")
    a1.legend(loc="upper left")
    title(a1, "Lower module during a cook and the heat-soak", "15 min at normal flow over a 230 C pan, then 20 min soak")
    a2.set_ylim(20, 70)
    a2.set_ylabel("Battery temperature (C)")
    mt = p["module_thermal"]
    hline(a2, mt["T_batt_limit_discharge_C"], "discharge limit %.0f C" % mt["T_batt_limit_discharge_C"], x=0.60)
    hline(a2, mt["T_batt_limit_charge_C"], "charge limit %.0f C" % mt["T_batt_limit_charge_C"], x=0.60)
    title(a2, "Battery temperature", "Three-node lumped model; all capacities and conductances are pre-CAD placeholders")
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    note(fig, "Electric / induction hob (room-temperature make-up air). On gas the surroundings of the module are much hotter "
              "(research/K03, K08): this chart does not cover that case.")
    save(fig, "fig11_transient.png")


# ---- fig 12: pleat pitch optimum -------------------------------------------------------------
def fig12(cfg):
    pitches = np.linspace(1.6e-3, 6.0e-3, 45)
    qn = 5e-3
    fig, ax = plt.subplots(figsize=(8.6, 4.7))
    cases = [("plain E11 media, 0.40 mm thick", {"carbon": {"mode": "none"}}, CAT[0]),
             ("E11 + carbon combi media, 1.03 mm thick", {}, CAT[1])]
    for lab, over, col in cases:
        xs, ys = [], []
        for pt in pitches:
            o = dict(over)
            o["cartridge"] = {"pleat_pitch_m": float(pt)}
            s = m.System(m.load_params(o))
            bd = s.breakdown(qn)
            if not bd["feasible"]:
                continue
            xs.append(pt * 1e3)
            ys.append(bd["dp"]["Particulate media"] + bd["dp"]["Pleat channels"] + bd["dp"]["Carbon"])
        ax.plot(xs, ys, color=col, label=lab)
        i = int(np.argmin(ys))
        dot(ax, xs[i], ys[i], col)
        if over:
            label(ax, xs[i], ys[i], "minimum %.0f Pa at %.1f mm" % (ys[i], xs[i]), dx=6, dy=-14, va="top")
        else:
            label(ax, xs[i], ys[i], "minimum %.0f Pa at %.1f mm" % (ys[i], xs[i]), dx=-2, dy=26, va="bottom")
    ax.axvline(3.0, color=GRID, lw=0.8, zorder=0)
    ax.text(3.0, 590, " brief default pitch", color=MUTED, fontsize=7.8, va="top")
    ax.set_xlim(1.5, 6.0)
    ax.set_ylim(0, 600)
    ax.set_xlabel("Pleat pitch (mm)")
    ax.set_ylabel("Cartridge pressure drop at 5 L/s (Pa)")
    ax.legend(loc="upper right")
    title(ax, "Pleat pitch: fine pitch adds area until the channels choke",
          "92 mm disc, 20 mm deep V-pleats; media + pleat-channel + in-media carbon loss, cooking state")
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    note(fig, "Channel loss from a 1-D lubrication model of the V-shaped pleat channels (validated against the closed-form solution "
              "for parallel channels); curves start where the pleats are geometrically feasible.")
    save(fig, "fig12_pleat_pitch.png")


# =====================================================================================================
# V2 FINAL (lead decisions section 8): figures 13-19, drawn from v2_final_report.compute()
# =====================================================================================================
_V2 = {}


def _v2():
    if "R" not in _V2:
        import v2_final_report as rep
        _V2["R"] = rep.compute()
    return _V2["R"]


V2_NOTE = ("V2 1-D model on the fixed geometry (lead decisions 10 and 12, CAD V4; analysis/model/v2_final.py), calibrated against the "
           "interior fix CFD. Estimates, not measurements. Cooking state = 230 C pan, 0.3 g/s steam, room 25 C, make-up air warmed by "
           "the pan wall (exterior fix CFD). Flow = room air drawn in, referred to 25 C.")


def _xy(rows, i=1):
    a = np.asarray([[r[0], r[i]] for r in rows], dtype=float)
    return a[:, 0], a[:, 1]


# ---- fig 13: custom wheel vs system; maximum flow of every fan -------------------------------
def fig13(cfg):
    import v2_final as v
    R = _v2()
    cust = R["fans"]["custom_bc80_v2"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 5.5), gridspec_kw={"width_ratios": [1.2, 1.0]})
    sys_cols = {"clean": NEUTRAL_DARK, "loaded": NEUTRAL_LIGHT, "cold": "#c9c7bf"}
    x3, y3 = _xy(R["system_curves_d3"]["clean"])
    a1.plot(x3, y3, color=NEUTRAL_LIGHT, lw=1.3, ls=(0, (4, 3)), zorder=2)
    for key in ("cold", "loaded", "clean"):
        x, y = _xy(R["system_curves"][key])
        a1.plot(x, y, color=sys_cols[key], lw=2.0 if key == "clean" else 1.6, zorder=2)
    ramp = {"Low": RAMP3[0], "Medium": RAMP3[1], "High": RAMP3[2]}
    for c in cust["installed_curves"]:
        if c["speed"] in ramp:
            x, y = _xy(c["data"])
            a1.plot(x, y, color=ramp[c["speed"]], lw=1.8, zorder=3)
    a1.set_xlim(0, 9.4)
    a1.set_ylim(0, 330)
    for spd in v.SPEEDS:
        r = cust["points"]["clean"][spd]
        rl = cust["points"]["loaded"][spd]
        dot(a1, r["Q_Lps"], r["dp_Pa"], ramp[spd])
        dot(a1, rl["Q_Lps"], rl["dp_Pa"], ramp[spd], hollow=True)
    a1.set_xlabel("Room air drawn in (L/s)")
    a1.set_ylabel("Pressure (Pa)")
    rpm = lambda x: format(int(round(x, -1)), ",")
    pc, pl_ = cust["points"]["clean"], cust["points"]["loaded"]
    h = [plt.Line2D([], [], color=RAMP3[0], label="wheel at %s rpm (Low)" % rpm(pc["Low"]["rpm"])),
         plt.Line2D([], [], color=RAMP3[1], label="wheel at %s rpm (Medium)" % rpm(pc["Medium"]["rpm"])),
         plt.Line2D([], [], color=RAMP3[2], label="wheel at %s rpm (High)" % rpm(pc["High"]["rpm"])),
         plt.Line2D([], [], color=NEUTRAL_DARK, lw=2.0, label="system, fixed, clean"),
         plt.Line2D([], [], color=NEUTRAL_LIGHT, lw=1.6, label="system, fixed, media x2"),
         plt.Line2D([], [], color="#c9c7bf", lw=1.6, label="system, fixed, cold bench"),
         plt.Line2D([], [], color=NEUTRAL_LIGHT, lw=1.3, ls=(0, (4, 3)), label="system, D3 (record), clean"),
         plt.Line2D([], [], ls="", marker="o", color=NEUTRAL_DARK, label="duty point, clean"),
         plt.Line2D([], [], ls="", marker="o", mfc=SURFACE, color=NEUTRAL_DARK, label="duty point, media x2")]
    a1.legend(handles=h, loc="upper left", bbox_to_anchor=(0.0, -0.12), fontsize=7.4, ncol=3)
    title(a1, "Custom 80 mm wheel on the fixed V2 system",
          "Target fan curve (K04, scaled to 80 mm), hot gas. Media x2 needs %s / %s / %s rpm;\ndashed: the D3 system (record)"
          % (rpm(pl_["Low"]["rpm"]), rpm(pl_["Medium"]["rpm"]), rpm(pl_["High"]["rpm"])))
    fans = list(R["fans"].values())
    order = sorted(fans, key=lambda f: f["max"]["clean"]["Q_Lps"])
    for i, fr in enumerate(order):
        qc, qh = fr["max"]["cold"]["Q_Lps"], fr["max"]["clean"]["Q_Lps"]
        a2.plot([qh, qc], [i, i], color=GRID, lw=2.0, zorder=1, solid_capstyle="butt")
        dot(a2, qh, i, CAT[0])
        dot(a2, qc, i, CAT[0], hollow=True)
        a2.text(-0.15, i, fr["short"], ha="right", va="center", fontsize=8, color=INK2)
    a2.set_yticks([])
    a2.set_ylim(-0.7, len(order) - 0.3)
    a2.set_xlim(0, 10.8)
    a2.spines["left"].set_visible(False)
    a2.grid(False)
    for q, lab, ha in ((3.0, "Low ", "right"), (4.0, " Medium", "left"), (6.0, "High", "center")):
        a2.axvline(q, color=MUTED, lw=0.9, zorder=0)
        a2.text(q, len(order) - 0.45, lab, ha=ha, va="bottom", fontsize=7.8, color=INK2)
    a2.set_xlabel("Maximum flow at the fan's top speed (L/s)")
    h = [plt.Line2D([], [], ls="", marker="o", color=CAT[0], label="cooking state (hot gas)"),
         plt.Line2D([], [], ls="", marker="o", mfc=SURFACE, color=CAT[0], label="cold bench")]
    a2.legend(handles=h, loc="lower right", fontsize=7.8)
    a2.set_title("Top-speed flow, clean cartridge", loc="left", color=INK, fontsize=10.5, fontweight="bold", pad=22)
    fig.tight_layout(rect=(0.02, 0.06, 1, 1))
    fig.subplots_adjust(bottom=0.25)
    note(fig, V2_NOTE + " Catalog fans: web-checked end points (research/P01) on K04's generic curve shape; top speed = rated "
              "speed, custom wheel 7,400 rpm (RFQ ceiling).")
    save(fig, "fig13_v2_fan_vs_system.png")


# ---- fig 14: pressure breakdown -------------------------------------------------------------
FIX_GROUPS = [("Make-up path incl. 2 mm nozzle (= dome suction)", "makeup", "makeup"),
              ("Cone holes, mesh sleeve, dirty plenum (D3: band, mesh, down-gap, U-turn)",
               ["perforated cone (717 holes)", "flame-trap mesh sleeve", "dirty plenum (dish and flange ring)"],
               ["basket band + turn", "flame-trap mesh", "down-gap + U-turn into the dirty plenum"]),
              ("Pleat media", ["pleat media"], ["pleat media"]),
              ("Pleat channels", ["pleat channels"], ["pleat channels"]),
              ("Carbon honeycomb", ["carbon honeycomb"], ["carbon honeycomb"]),
              ("Clean plenum, guard, eye, collector + seam",
               ["clean plenum + chimney mouth", "inlet guard", "fan eye (net of the hub cup)", "collector + 30-degree seam"],
               ["clean core / plenum + turn into the chimney", "inlet guard", "fan eye (bellmouth)", "collector + reveal"])]


def _group_vals(bd, d3=False):
    out = []
    for _, ef, e3 in FIX_GROUPS:
        els = e3 if d3 else ef
        if els == "makeup":
            out.append(bd["info"]["dome_dp_Pa"])
        else:
            out.append(sum(bd["dp"][e] for e in els))
    return out


def fig14(cfg):
    import v2_final as v
    R = _v2()
    b36 = v.SystemV2Final(R["p"]).breakdown(3.6e-3)
    cases = [("Low\n3 L/s", _group_vals(R["breakdown"]["clean"]["Low"])),
             ("Medium\n3.6 L/s", _group_vals(b36)),
             ("Medium\n4 L/s", _group_vals(R["breakdown"]["clean"]["Medium"])),
             ("High\n6 L/s", _group_vals(R["breakdown"]["clean"]["High"])),
             ("Medium 4,\nmedia x2", _group_vals(R["breakdown"]["loaded"]["Medium"])),
             ("Medium 4,\ncold bench", _group_vals(R["breakdown"]["cold"]["Medium"])),
             ("Medium 4,\nD3 (record)", _group_vals(R["breakdown_d3"]["clean"]["Medium"], d3=True))]
    fig, ax = plt.subplots(figsize=(11.2, 5.6))
    ax.set_xlim(-0.6, len(cases) - 0.4)
    ymax = 290.0
    ax.set_ylim(0, ymax)
    g = gap_data(ax)
    for i, (lab, vals) in enumerate(cases):
        y0 = 0.0
        for k, val in enumerate(vals):
            top = k == len(vals) - 1
            rounded_bar(ax, i, y0, y0 + val - (0.0 if top else g), 0.56, CAT[k], round_top=top)
            if val > 10:
                ax.text(i, y0 + val / 2, "%.0f" % val, ha="center", va="center", color="#ffffff", fontsize=7.6, zorder=4)
            y0 += val
        ax.text(i, y0 + 3, "%.0f Pa" % y0, ha="center", va="bottom", color=INK, fontsize=8.4, fontweight="bold")
    ax.set_xticks(range(len(cases)))
    ax.set_xticklabels([c[0] for c in cases])
    ax.set_ylabel("Pressure the fan must supply (Pa)")
    ax.plot([1.6, 2.4], [99.0, 99.0], color=INK, lw=1.6, zorder=4, solid_capstyle="butt")
    hs = [plt.Rectangle((0, 0), 1, 1, color=CAT[k]) for k in range(len(FIX_GROUPS))]
    ax.legend(hs, [gname for gname, _, _ in FIX_GROUPS], loc="upper left", fontsize=7.6, ncol=2, handlelength=1.0)
    ax.axvline(len(cases) - 1.5, color=GRID, lw=0.8, zorder=0)
    title(ax, "Where the fan pressure goes, fixed geometry",
          "Clean cartridge, cooking state unless stated; last bar: the D3 radial-band system; black tick: the D3 R2 target (99 Pa at "
          "4 L/s).\nMake-up losses the CFD resolves x C = %.2f, chimney-mouth K %.2f (both fitted to the interior fix CFD)"
          % (R["cal"]["C"], R["fcal"]["K_clean"]))
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    note(fig, V2_NOTE + " Media x2 = end of life (media resistance doubled). Against D3 the 2 mm nozzle adds about 11 Pa of dome "
              "suction and the 30-degree seam and the eye net of the hub cup about 4.5 Pa; the cartridge path is about 3 Pa lower.")
    save(fig, "fig14_v2_dp_breakdown.png")


# ---- fig 15: noise vs flow, one panel per fan -------------------------------------------------
def fig15(cfg):
    R = _v2()
    fans = list(R["fans"].values())
    fig, axes = plt.subplots(2, 4, figsize=(12.4, 6.4), sharex=True, sharey=True)
    for ax, fr in zip(axes.flat, fans):
        rows = np.asarray([r[:4] for r in fr["noise_vs_flow"]], dtype=float)
        st = np.asarray([bool(r[6]) for r in fr["noise_vs_flow"]])
        if fr["id"] == "custom_bc80_v2":
            d3 = np.asarray(R["d3"]["noise_vs_flow"], dtype=float)
            ax.plot(d3[:, 0], d3[:, 1], color=NEUTRAL_LIGHT, lw=1.3, ls=(0, (4, 3)), zorder=2)
            ax.axvspan(3.6, 4.0, color=GRID, alpha=0.6, lw=0, zorder=0)
        if len(rows):
            ax.fill_between(rows[:, 0], rows[:, 2], rows[:, 3], color=CAT[0], alpha=0.16, lw=0, zorder=1)
            k0 = 0
            for k in range(1, len(rows) + 1):
                if k == len(rows) or st[k] != st[k0]:
                    seg = rows[k0:k]
                    ax.plot(seg[:, 0], seg[:, 1], color=CAT[0], lw=1.9, alpha=0.4 if st[k0] else 1.0, zorder=3,
                            marker="o" if len(seg) == 1 else None, ms=3)
                    k0 = k
            dot(ax, rows[-1, 0], rows[-1, 1], CAT[0], size=5.5)
        for q, lim in ((3.0, 41.0), (4.0, 45.0), (6.0, 52.0)):
            ax.plot([q - 0.32, q + 0.32], [lim, lim], color=INK, lw=1.6, zorder=4, solid_capstyle="butt")
        ax.set_title(fr["short"], loc="left", fontsize=8.8, color=INK, fontweight="bold", pad=4)
        ax.set_xlim(0.8, 9.2)
        ax.set_ylim(30, 66)
        if len(rows):
            ax.text(0.97, 0.05, "top speed gives %.1f L/s" % rows[-1, 0], transform=ax.transAxes, ha="right", va="bottom",
                    fontsize=7.4, color=INK2)
        else:
            ax.text(0.5, 0.5, "does not reach 1 L/s", transform=ax.transAxes, ha="center", fontsize=7.6, color=INK2)
    for ax in axes[1]:
        ax.set_xlabel("Room air drawn in (L/s)")
    for ax in axes[:, 0]:
        ax.set_ylabel("dBA at 1 m, bare fan")
    h = [plt.Line2D([], [], color=CAT[0], label="estimate (fan law), fixed geometry"),
         plt.Line2D([], [], color=CAT[0], alpha=0.4, label="left of the stall knee (+5 dB)"),
         plt.Rectangle((0, 0), 1, 1, color=CAT[0], alpha=0.16, label="band: methods + rating tolerance"),
         plt.Line2D([], [], color=NEUTRAL_LIGHT, ls=(0, (4, 3)), label="custom wheel on the D3 system"),
         plt.Rectangle((0, 0), 1, 1, color=GRID, label="Medium tuning range 3.6-4.0 L/s"),
         plt.Line2D([], [], color=INK, lw=1.6, label="Medium 45 dBA (requirement); Low 41, High 52 (goals)")]
    fig.legend(handles=h, loc="upper center", ncol=3, fontsize=8, bbox_to_anchor=(0.5, 0.965))
    fig.suptitle("Noise along the fixed-geometry system curve, speed set for each flow (clean cartridge, cooking state)",
                 x=0.01, ha="left", fontsize=10.5, fontweight="bold", color=INK, y=0.995)
    fig.tight_layout(rect=(0, 0.05, 1, 0.89))
    note(fig, "Free-field 1 m level of the bare fan (catalog convention), NO installation credit; over a worktop add about 3 dB. "
              "Band = fan law with exponent 40-60 and the K04 duty law, +/-3-5 dB rating tolerance (+/-4 dB for the target wheel). "
              "Each line ends at the fan's top speed.")
    save(fig, "fig15_v2_noise_vs_flow.png")


# ---- fig 16: exhaust and make-up air temperature ------------------------------------------------
def fig16(cfg):
    R = _v2()
    T = R["T_exh"]
    fig, (ax, a2) = plt.subplots(1, 2, figsize=(12.2, 5.8), gridspec_kw={"width_ratios": [1.55, 1.0]})

    def seg(rows, col, lw=1.9, z=3, alpha=1.0, ls="-"):
        a = np.asarray([[r[0], r[1], 1.0 if r[2] else 0.0] for r in rows])
        inside = a[:, 2] < 0.5
        if inside.any():
            ax.plot(a[inside, 0], a[inside, 1], color=col, lw=lw, zorder=z, alpha=alpha, ls=ls)
            for part in (a[a[:, 0] <= a[inside, 0].min() + 1e-9], a[a[:, 0] >= a[inside, 0].max() - 1e-9]):
                ax.plot(part[:, 0], part[:, 1], color=col, lw=lw, alpha=0.4 * alpha, zorder=z, ls=ls)
        else:
            ax.plot(a[:, 0], a[:, 1], color=col, lw=lw, alpha=0.4 * alpha, zorder=z, ls=ls)
        return a
    lo, hi = np.asarray(T["dry"])[:, :2].astype(float), np.asarray(T["high"])[:, :2].astype(float)
    ax.fill_between(lo[:, 0], lo[:, 1], hi[:, 1], color=RAMP3[1], alpha=0.16, lw=0, zorder=1)
    a3 = np.asarray([[r[0], r[1]] for r in T["d3_design"]], dtype=float)
    ax.plot(a3[:, 0], a3[:, 1], color=NEUTRAL_LIGHT, lw=1.3, ls=(0, (4, 3)), zorder=2)
    a25 = np.asarray([[r[0], r[1]] for r in T["cfd25"]], dtype=float)
    ax.plot(a25[:, 0], a25[:, 1], color=NEUTRAL_DARK, lw=1.2, ls=(0, (1.5, 2)), zorder=2)
    a180 = seg(T["pan180"], RAMP3[0])
    a230 = seg(T["central"], RAMP3[1], lw=2.2)
    a260 = seg(T["pan260"], RAMP3[2])
    agas = seg(T["gas"], CAT[1])
    ax.set_xlim(0.2, 8.2)
    ax.set_ylim(40, 115)
    # direct labels in the left margin at each line's start, nudged apart where lines start close together
    starts = [(agas[0, 1], "gas hob, assumed"), (a260[0, 1], "260 C pan"), (a230[0, 1], "230 C pan (design state)"),
              (a3[0, 1], "D3, 230 C (record)"), (a180[0, 1], "180 C pan"), (a25[0, 1], "25 C make-up, dry")]
    starts.sort(key=lambda t: -t[0])
    ys = []
    for yv, _ in starts:
        ys.append(min(yv, ys[-1] - 3.4) if ys else yv)
    for (yv, txt), yl in zip(starts, ys):
        ax.text(1.9, yl, txt, ha="right", va="center", fontsize=7.6, color=INK2)
    ax.set_xticks([2, 3, 4, 5, 6, 7, 8])
    ax.spines["left"].set_visible(False)
    for x in R["fix_points"]:
        cpl = x["case"].startswith("fix_cpl")
        if cpl or x["case"] in ("fix_int_step50w", "fix_int_step50_Q3"):
            ax.plot([x["Q_Lps"]], [x["T_exh_C"]], "^", ms=7.5, mfc=CAT[6] if cpl else SURFACE, mec=CAT[6] if not cpl else SURFACE,
                    mew=1.3, zorder=7)
    for q in (3.0, 4.0, 6.0):
        ax.axvline(q, color=GRID, lw=0.8, zorder=0)
    ax.axvspan(3.6, 4.0, color=GRID, alpha=0.5, lw=0, zorder=0)
    ax.text(3.8, 41, "Medium\nrange", fontsize=7.4, color=MUTED, va="bottom", ha="center")
    for yref, txt in ((75.0, "R11: <= 75 C at Medium"), (85.0, "85 C: step up one speed")):
        ax.plot([2.0, 8.2], [yref, yref], color=MUTED, lw=1.0, zorder=1)
        ax.text(8.15, yref + 0.4, txt, ha="right", va="bottom", fontsize=7.4, color=INK2)
    ax.set_xlabel("Room air drawn in (L/s)")
    ax.set_ylabel("Exhaust temperature = fan inlet (C)")
    h = [plt.Line2D([], [], color=RAMP3[1], lw=2.2, label="model, warm make-up air, 0.3 g/s steam"),
         plt.Rectangle((0, 0), 1, 1, color=RAMP3[1], alpha=0.16, label="band: dry to +10 % heat"),
         plt.Line2D([], [], ls="", marker="^", mfc=CAT[6], mec=SURFACE, label="coupled fix CFD, warm make-up (dry gas)"),
         plt.Line2D([], [], ls="", marker="^", mfc=SURFACE, mec=CAT[6], label="interior fix CFD, 25 C make-up (dry gas)")]
    ax.legend(handles=h, loc="upper right", fontsize=7.6, ncol=1)
    title(ax, "How hot the exhaust gets", "Electric / induction hob; faded line ends = extrapolated (heat data at 3 and 4 L/s); "
                                          "the dry band edge\npasses through the coupled CFD points. Hot side rated 120 C (off the chart)")
    x, y = _xy(R["T_makeup_line"])
    ext = np.asarray([r[2] for r in R["T_makeup_line"]])
    a2.plot(x[~ext], y[~ext], color=CAT[0], lw=2.0, zorder=3)
    a2.plot(x[x <= x[~ext].min() + 1e-9], y[x <= x[~ext].min() + 1e-9], color=CAT[0], lw=2.0, alpha=0.4)
    a2.plot(x[x >= x[~ext].max() - 1e-9], y[x >= x[~ext].max() - 1e-9], color=CAT[0], lw=2.0, alpha=0.4)
    for q, t, _, tmax in R["mkT"]["points"]:
        dot(a2, q, t, CAT[0])
        label(a2, q, t, "%.1f C" % t, dx=6, dy=6, va="bottom", size=7.6)
    a2.axhline(25.0, color=MUTED, lw=1.0)
    a2.text(8.1, 25.0, "room 25 C", ha="right", va="bottom", fontsize=7.4, color=INK2)
    a2.set_xlim(1.8, 8.2)
    a2.set_ylim(20, 55)
    a2.set_xlabel("Room air drawn in (L/s)")
    a2.set_ylabel("Make-up air at the hub (C)")
    title(a2, "Make-up air the lid breathes", "Exterior fix CFD (dots, 30-degree seam, no exhaust drawn back)\n"
                                              "and the fit rise = %.1f Q^%.2f K" % (R["mkT"]["c"], R["mkT"]["d"]))
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    note(fig, V2_NOTE + " Heat: %s. Dotted: the same model at 25 C make-up air and no steam, through the interior CFD points. Gas line: spec assumption of 45 C make-up air and heat x1.3 (LOW confidence; gas not "
              "validated, lead 12.1 item 4)." % R["fit"]["source"])
    save(fig, "fig16_v2_exhaust_temperature.png")


# ---- fig 17: moisture -----------------------------------------------------------------------------
def fig17(cfg):
    R = _v2()
    p = R["p"]
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(12.6, 4.9), gridspec_kw={"width_ratios": [1.25, 1.0, 0.9]})
    evs = sorted(R["humidity"])
    cols = dict(zip(evs, RAMP3))
    pl = R["plain_lid"][0.3]
    a1.axhspan(pl[0.3]["T_dew_C"], pl[0.05]["T_dew_C"], color=NEUTRAL_LIGHT, alpha=0.35, lw=0, zorder=0)
    a1.text(7.95, 0.5 * (pl[0.3]["T_dew_C"] + pl[0.05]["T_dew_C"]), "plain closed lid, 0.3 g/s\n(steam condenses and drips)",
            ha="right", va="center", fontsize=7.6, color=INK2)
    for ev in evs:
        x, y = _xy(R["humidity"][ev], 1)
        a1.plot(x, y, color=cols[ev], zorder=3)
        label(a1, x[-1], y[-1], "%.1f g/s" % ev, dx=-2, dy=5, ha="right", va="bottom", size=7.6)
    a1.axhline(60.0, color=MUTED, lw=1.0)
    a1.text(8.15, 60.6, "60 C limit (12.2)", fontsize=7.4, color=INK2, va="bottom", ha="right")
    for x in R["fix_points"]:
        if x.get("dew_C") is None:
            continue
        cpl = x["case"].startswith("fix_cpl")
        if cpl or x["case"] in ("fix_int_step50w", "fix_int_step50_Q3"):
            a1.plot([x["Q_Lps"]], [x["dew_C"]], "^", ms=7.5, mfc=CAT[6] if cpl else SURFACE, mec=CAT[6] if not cpl else SURFACE,
                    mew=1.3, zorder=7)
    cq4 = next((x for x in R["fix_points"] if x["case"] == "fix_cpl_Q4"), None) or \
        next(x for x in R["fix_points"] if x["case"] == "fix_int_step50w")
    label(a1, cq4["Q_Lps"], cq4["dew_C"], "dome mean, fix CFD:\n%.1f C at 4 L/s" % cq4["dew_C"], dx=8, dy=12, va="bottom", size=7.4)
    a1.set_xlim(1.8, 8.2)
    a1.set_ylim(0, 105)
    a1.set_xlabel("Room air drawn in (L/s)")
    a1.set_ylabel("Dew point (C)")
    title(a1, "Dew point", "Lines: the exhaust (all the steam leaves with it). Triangles: dome mean in the fix\n"
                           "CFD (filled: warm make-up air; hollow: 25 C)")
    for ev, xl, dy in zip(evs, (7.4, 5.6, 3.6), (5, -4, 5)):
        x, y = _xy(R["humidity"][ev], 2)
        a2.plot(x, y, color=cols[ev])
        label(a2, xl, float(np.interp(xl, x, y)), "%.1f g/s" % ev, dx=0, dy=dy, ha="center", va="bottom" if dy > 0 else "top", size=7.6)
    a2.set_xlim(1.8, 8.2)
    a2.set_ylim(0, 70)
    a2.set_xlabel("Room air drawn in (L/s)")
    a2.set_ylabel("Relative humidity of the exhaust (%)")
    title(a2, "Relative humidity", "At the exhaust temperature: nothing condenses\nin the cartridge or the fan")
    x, y = _xy(R["air_changes"], 1)
    a3.plot(x, y, color=CAT[0])
    for q in (3.0, 4.0, 6.0):
        yy = float(np.interp(q, x, y))
        dot(a3, q, yy, CAT[0], size=6)
        label(a3, q, yy, "%.2f /s" % yy, dx=-6, dy=7, ha="right", va="bottom", size=7.6)
    for xpt in R["fix_points"]:
        if xpt.get("Q_flush_Lps") and (xpt["case"].startswith("fix_cpl") or xpt["case"] in ("fix_int_step50w", "fix_int_step50_Q3")):
            ye = xpt["Q_flush_Lps"] / 4.86
            cpl = xpt["case"].startswith("fix_cpl")
            a3.plot([xpt["Q_Lps"]], [ye], "^", ms=7.5, mfc=CAT[6] if cpl else SURFACE, mec=CAT[6] if not cpl else SURFACE, mew=1.3, zorder=7)
    label(a3, cq4["Q_Lps"], cq4["Q_flush_Lps"] / 4.86, "effective, fix CFD:\nonce every %.1f s" % (4.86 / cq4["Q_flush_Lps"]),
          dx=8, dy=-4, va="top", size=7.4)
    a3.set_xlim(1.8, 8.2)
    a3.set_ylim(0, 2.0)
    a3.set_xlabel("Room air drawn in (L/s)")
    a3.set_ylabel("Dome air changes per second")
    title(a3, "Dome air renewal", "Line: hot flow / 5 L (nominal).\nTriangles: CFD flushing / 4.86 L dome")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    note(fig, V2_NOTE + " Plain lid: natural air exchange 0.05-0.3 L/s assumed (estimate). The dome-mean dew point does not depend "
              "on the make-up temperature (no exhaust returns).")
    save(fig, "fig17_v2_moisture.png")


# ---- fig 18: runtime ------------------------------------------------------------------------------
def fig18(cfg):
    import v2_final as v
    R = _v2()
    p = R["p"]
    F = v.fan("custom_bc80_v2")
    pts = R["fans"]["custom_bc80_v2"]["points"]["clean"]
    t36 = R["tuning"][0]
    el = p["electrical"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.6, 4.8))
    labs = ["Low\n3.0 L/s", "Medium\n3.6 L/s", "Medium\n4.0 L/s", "High\n6.0 L/s"]
    Pf = [pts["Low"]["P_fan_W"], t36["P_fan_W"], pts["Medium"]["P_fan_W"], pts["High"]["P_fan_W"]]
    new = [v.battery(P, F, p)["runtime_h"] for P in Pf]
    spec = [x * el["spec_window"] / el["usable_window"] for x in new]
    old = [v.battery(P, F, p, eol=True)["runtime_h"] for P in Pf]
    tc = R["typical_cook"]
    E = 3.6 * 3.0
    cn = [v.battery(P, F, p)["cooks"] for P in Pf] + [tc["cooks"]]
    cs = [x * el["spec_window"] / el["usable_window"] for x in cn]
    co = [v.battery(P, F, p, eol=True)["cooks"] for P in Pf] + [tc["cooks_eol"]]
    for ax, series, ymax in ((a1, (new, spec, old), 6.0), (a2, (cn, cs, co), 24.0)):
        n = len(series[0])
        ax.set_xlim(-0.6, n - 0.4)
        ax.set_ylim(0, ymax)
        for i in range(n):
            for k, (vals, col, off) in enumerate(zip(series, (RAMP3[2], RAMP3[1], RAMP3[0]), (-0.24, 0.0, 0.24))):
                rounded_bar(ax, i + off, 0, vals[i], 0.22, col)
                ax.text(i + off, vals[i] + 0.012 * ymax, "%.1f" % vals[i], ha="center", va="bottom", fontsize=7.2,
                        color=INK if k == 0 else INK2, zorder=5, bbox=dict(boxstyle="square,pad=0.08", fc=SURFACE, ec="none"))
        ax.set_xticks(range(n))
        h = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (RAMP3[2], RAMP3[1], RAMP3[0])]
        ax.legend(h, ["new cell, 80 % window", "new cell, spec 70 % window", "aged cell (80 % capacity), 80 % window"],
                  loc="upper right", fontsize=7.4)
    a1.set_xticklabels(["%s, %.1f W" % (l_, v.battery(P, F, p)["P_cell_W"]) for l_, P in zip(labs, Pf)])
    a1.set_ylabel("Continuous runtime (h)")
    a1.plot([0.6, 2.4], [3.0, 3.0], color=INK, lw=1.4, zorder=2, solid_capstyle="butt")
    a1.text(1.5, 3.08, "R16: 3 h at Medium", ha="center", va="bottom", fontsize=7.4, color=INK2)
    title(a1, "Runtime on one 3.0 Ah 18650 (fixed geometry)", "Custom 80 mm wheel, clean cartridge; W = drawn from the cell")
    a2.set_xticklabels(["%s\n15 min each" % l_ for l_ in labs] + ["typical cook\n17 min\nmixed"])
    a2.set_ylabel("Cooks per charge")
    a2.plot([3.6, 4.4], [8.0, 8.0], color=INK, lw=1.4, zorder=2, solid_capstyle="butt")
    a2.text(3.58, 8.0, "R16: 8 ", ha="right", va="center", fontsize=7.4, color=INK2)
    title(a2, "Cooks per charge", "Typical = 10 min Medium (4.0 L/s) + 2 min High + 5 min Low run-on (spec 6.4)")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    note(fig, "24 % wire-to-air at the fan (incl. a 90 % driver), boost 90 %, electronics 0.12 W, cell I2R loss included. The spec's "
              "user-visible window is 70 % (85 % usable minus a 15 % protected reserve). Black ticks: spec R16 (>= 3 h continuous at "
              "Medium; >= 8 typical cooks on the spec window).")
    save(fig, "fig18_v2_runtime.png")


# ---- fig 19: V1 vs V2 -----------------------------------------------------------------------------
def fig19(cfg):
    import v2_final as v
    R = _v2()
    V1 = R["v1"]
    fan = m.Fan("v1_blower")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.8, 5.0), gridspec_kw={"width_ratios": [1.25, 1.0]})
    curves = {}
    cols = {"central": NEUTRAL_DARK, "dense_pad": NEUTRAL_LIGHT, "leaky_rim": "#b9b7ae"}
    for key in ("central", "dense_pad", "leaky_rim"):
        x, y = _xy(R["v1_curves"][key])
        a1.plot(x, y, color=cols[key], lw=1.8)
        curves[key] = (x, y)
    x, y = _xy(R["system_curves"]["cold"])
    a1.plot(x, y, color=CAT[0], lw=2.0)
    curves["v2"] = (x, y)
    qf = np.linspace(0, fan.Q_free, 40)
    rho = m.rho_ambient({"T_C": 25.0, "p_Pa": 101325.0, "RH": 0.5})
    yf = np.array([fan.dp(q, 1.0, rho) for q in qf])
    a1.plot(qf * 1e3, yf, color=CAT[1], lw=2.0)
    a1.set_xlim(0, 9.5)
    a1.set_ylim(0, 260)
    qk = fan.stall_frac * fan.Q_free
    a1.axvspan(0, qk * 1e3, color=CAT[1], alpha=0.07, lw=0, zorder=0)
    a1.text(0.1, 6, "blower stall region", ha="left", va="bottom", fontsize=7.6, color=INK2)
    for key, txt, side in (("dense_pad", "dense pad", -1), ("central", "V1 path", 1), ("leaky_rim", "rim leaking", 1)):
        xx, yy = curves[key]
        xe = float(np.interp(235.0, yy, xx))
        a1.text(xe + 0.12 * side, 235.0, txt, ha="left" if side > 0 else "right", va="center", fontsize=7.6, color=INK2)
    xx, yy = curves["v2"]
    xe = float(np.interp(190.0, yy, xx))
    a1.text(xe + 0.15, 186.0, "V2 path, fixed geometry\n(cold bench)", ha="left", va="top", fontsize=7.6, color=INK2)
    a1.text(6.4, 52.0, "V1 blower, 3,300 rpm", ha="left", va="bottom", fontsize=7.6, color=INK2)
    pts = []
    for key in ("central", "dense_pad", "leaky_rim"):
        c = next(r for r in V1["cases"] if r["case"] == key)
        dot(a1, c["Q_Lps"], c["dp_Pa"], CAT[1])
        pts.append(c)
    b = V1["on_v2"]["cold bench"]
    dot(a1, b["Q_Lps"], b["dp_Pa"], CAT[0])
    for letter, (xq, yq) in zip("ABCD", [(c["Q_Lps"], c["dp_Pa"]) for c in pts] + [(b["Q_Lps"], b["dp_Pa"])]):
        a1.annotate(letter, (xq, yq), xytext=(0, 10), textcoords="offset points", ha="center", va="bottom",
                    color=INK, fontsize=8.5, fontweight="bold", zorder=7, bbox=dict(boxstyle="round,pad=0.12", fc=SURFACE, ec="none"))
    c0 = V1["cases"][0]
    key_txt = ("A V1 as built (rim sealed) %.1f L/s at %.0f %% of shut-off;  B denser pad %.1f L/s;\n"
               "C leaking rim %.1f L/s;  D same blower on the V2 path %.1f L/s. Cold bench, blower at full speed"
               % (c0["Q_Lps"], c0["pct_shutoff"], V1["cases"][1]["Q_Lps"], V1["cases"][2]["Q_Lps"], b["Q_Lps"]))
    a1.set_xlabel("Flow (L/s, room-temperature bench)")
    a1.set_ylabel("Pressure (Pa)")
    title(a1, "V1: the air path choked the blower", key_txt)
    d1 = c0["dp_parts"]
    d2 = R["breakdown"]["cold"]["Medium"]["dp"]
    rows = [("V1 at %.1f L/s, %.0f Pa" % (c0["Q_Lps"], c0["dp_Pa"]),
             [d1["Make-up holes + rim"], d1["Screen + foam"] + d1["100-micron pad"] + d1["Carbon sheet"], d1["Fan inlet"] + d1["Exhaust slots"]]),
            ("V2 fixed geometry at 4.0 L/s, %.0f Pa (cold bench)" % R["breakdown"]["cold"]["Medium"]["total"],
             [sum(d2[e] for e in v.MAKEUP_ELEMENTS_FIX),
              d2["pleat media"] + d2["pleat channels"] + d2["carbon honeycomb"] + d2["perforated cone (717 holes)"] + d2["flame-trap mesh sleeve"],
              d2["dirty plenum (dish and flange ring)"] + d2["clean plenum + chimney mouth"] + d2["inlet guard"]
              + d2["fan eye (net of the hub cup)"] + d2["collector + 30-degree seam"]])]
    names = ["fresh-air inlet (V2: incl. the 2 mm air-wash nozzle)", "filters (media, pad, carbon, cone, mesh)",
             "ducting: plenums, fan inlet and outlet"]
    a2.set_xlim(0, 100)
    a2.set_ylim(-0.6, len(rows) - 0.4)
    a2.grid(False)
    for i, (lab, vals) in enumerate(rows[::-1]):
        tot = sum(vals)
        x0 = 0.0
        for k, val in enumerate(vals):
            w = 100 * val / tot
            a2.barh(i, w - 0.5, left=x0 + 0.25, height=0.32, color=CAT[k], zorder=3)
            if w > 8:
                a2.text(x0 + w / 2, i, "%.0f %%" % w, ha="center", va="center", color="#ffffff", fontsize=8)
            x0 += w
        a2.text(0, i + 0.24, lab, va="bottom", ha="left", color=INK2, fontsize=8.2)
    a2.set_yticks([])
    a2.spines["left"].set_visible(False)
    a2.set_xlabel("Share of the fan pressure (%)")
    h = [plt.Rectangle((0, 0), 1, 1, color=CAT[k]) for k in range(3)]
    a2.legend(h, names, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=1, fontsize=7.6, handlelength=1.0)
    a2.set_title("Where the fan pressure goes", loc="left", color=INK, fontsize=10.5, fontweight="bold", pad=46)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, "V1 losses are assumptions (16 holes of 6 mm = 4.5 cm2, 57 cm2 stack face, pad 48-186 Pa per m/s; none measured). "
              "3 L/s through the sealed V1 path needs %.0f-%.0f Pa against the blower's 121 Pa."
         % (V1["cases"][0]["need_3Lps_Pa"], V1["cases"][1]["need_3Lps_Pa"]))
    save(fig, "fig19_v1_vs_v2_final.png")


# ---- fig 20: Medium tuning range ------------------------------------------------------------------
def fig20(cfg):
    R = _v2()
    tun = R["tuning"]
    Q = np.array([t["Q_Lps"] for t in tun])
    nc = R["noise_crossing"]
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(12.6, 4.6))
    xl = (3.38, 4.07)
    d3 = np.asarray(R["d3"]["noise_vs_flow"], dtype=float)
    for ax in (a1, a2, a3):
        ax.axvspan(3.6, 4.0, color=GRID, alpha=0.6, lw=0, zorder=0)
        ax.set_xlim(*xl)
        ax.set_xlabel("Medium set-point (L/s)")
    # noise
    nom = np.array([t["noise_dBA"] for t in tun])
    a1.fill_between(Q, [t["noise_low_dBA"] for t in tun], [t["noise_high_dBA"] for t in tun], color=CAT[0], alpha=0.16, lw=0, zorder=1)
    a1.plot(Q, nom, color=CAT[0], lw=2.0, zorder=3)
    sel = (d3[:, 0] >= xl[0]) & (d3[:, 0] <= xl[1])
    a1.plot(d3[sel, 0], d3[sel, 1], color=NEUTRAL_LIGHT, lw=1.3, ls=(0, (4, 3)), zorder=2)
    a1.axhline(45.0, color=INK, lw=1.2, zorder=2)
    a1.text(xl[1] - 0.005, 45.15, "45 dBA (R5)", ha="right", va="bottom", fontsize=7.6, color=INK2)
    if nc["Q_central_Lps"]:
        dot(a1, nc["Q_central_Lps"], 45.0, CAT[0], size=6)
        label(a1, nc["Q_central_Lps"], 45.0, "45.0 dBA at %.2f L/s" % nc["Q_central_Lps"], dx=-2, dy=-24, ha="left", va="top", size=7.4)
    for t in (tun[0], tun[-1]):
        dot(a1, t["Q_Lps"], t["noise_dBA"], CAT[0], size=6)
        label(a1, t["Q_Lps"], t["noise_dBA"], "%.1f" % t["noise_dBA"], dx=-6, dy=6, ha="right", va="bottom", size=7.6)
    a1.set_ylim(40, 52)
    a1.set_ylabel("dBA at 1 m, bare fan")
    h = [plt.Line2D([], [], color=CAT[0], lw=2.0, label="fixed geometry"),
         plt.Rectangle((0, 0), 1, 1, color=CAT[0], alpha=0.16, label="band (about +/-4 dB)"),
         plt.Line2D([], [], color=NEUTRAL_LIGHT, ls=(0, (4, 3)), label="D3 (record)")]
    a1.legend(handles=h, loc="upper left", fontsize=7.4)
    title(a1, "Noise at Medium", "Central estimate above 45 dBA across the tuning range")
    # exhaust
    a2.fill_between(Q, [t["T_exh_low_C"] for t in tun], [t["T_exh_high_C"] for t in tun], color=RAMP3[1], alpha=0.16, lw=0, zorder=1)
    a2.plot(Q, [t["T_exh_C"] for t in tun], color=RAMP3[1], lw=2.0, zorder=3)
    a2.axhline(75.0, color=INK, lw=1.2, zorder=2)
    a2.text(xl[1] - 0.005, 75.2, "75 C (R11)", ha="right", va="bottom", fontsize=7.6, color=INK2)
    a2.axhline(85.0, color=MUTED, lw=1.0, zorder=2)
    a2.text(xl[1] - 0.005, 85.2, "85 C step-up", ha="right", va="bottom", fontsize=7.6, color=INK2)
    for t in (tun[0], tun[-1]):
        dot(a2, t["Q_Lps"], t["T_exh_C"], RAMP3[1], size=6)
        label(a2, t["Q_Lps"], t["T_exh_C"], "%.1f C" % t["T_exh_C"], dx=-6, dy=-7, ha="right", va="top", size=7.6)
    a2.set_ylim(60, 90)
    a2.set_ylabel("Exhaust temperature (C)")
    title(a2, "Exhaust at Medium", "230 C pan, 0.3 g/s steam, warm make-up air;\nband: dry to +10 % heat")
    # runtime
    r80 = [t["runtime_h"] for t in tun]
    r70 = [t["runtime_spec_window_h"] for t in tun]
    a3.plot(Q, r80, color=RAMP3[2], lw=2.0, zorder=3)
    a3.plot(Q, r70, color=RAMP3[0], lw=2.0, zorder=3)
    label(a3, Q[0], r80[0], "80 % window", dx=4, dy=4, va="bottom", size=7.6)
    label(a3, Q[0], r70[0], "spec 70 % window", dx=4, dy=-6, va="top", size=7.6)
    a3.axhline(3.0, color=INK, lw=1.2, zorder=2)
    a3.text(xl[1] - 0.005, 3.03, "3 h (R16)", ha="right", va="bottom", fontsize=7.6, color=INK2)
    a3.set_ylim(2.0, 3.6)
    a3.set_ylabel("Continuous runtime at Medium (h)")
    title(a3, "Runtime at Medium", "One 3.0 Ah 18650, new cell, clean cartridge")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    note(fig, V2_NOTE + " Shaded: the firmware tuning range of lead 9.3 (3.6-4.0 L/s). Lead 11.5: if 45 dBA and the exhaust limit "
              "cannot both be met, the exhaust limit wins.")
    save(fig, "fig20_v2_medium_tuning.png")


if __name__ == "__main__":
    CFG = configs()
    which = sys.argv[1:] or None
    figs = [f for n, f in sorted(globals().items()) if n.startswith("fig") and callable(f)]
    for f in figs:
        if which is None or f.__name__ in which:
            f(CFG)
