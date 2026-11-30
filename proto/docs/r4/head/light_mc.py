"""R4 head: Monte Carlo estimate of the lit chamfer (one LED group, unrolled along the ring).

Frame of this script: s = distance along the ring at r 36.1 (mm, 0 = the group's centre), y = r (mm), z = lid z (mm).
The chamber is a prism: white floor (the tray), the foil roof under the cap's top plate, the tray's white inner wall, and
the window's inner face (a 45 degree plane parallel to the chamfer). LED bodies and baffles are boxes inside it.
Rays leave the top face of each lit LED as a Lambertian emitter. White faces reflect diffusely with reflectance R; the
foil roof reflects partly like a mirror; the floor's openings round the LEDs show the black board; every gap that a
turning cap needs is a loss. The window sends on a share T(thickness), sends back a share, absorbs the rest; what it
sends on is counted in bins along s (with a blur of about half the wall thickness, because the wall scatters).
All reflectances and transmissions are estimates (see R4_head_light_port.md A3): the result is a ratio study, not a
photometric prediction.

Run:  python3 light_mc.py            (prints the table of cases, writes light_mc_results.json and light_mc_profile.png)
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R_LED = 36.1
DEG = R_LED * math.pi / 180.0                       # mm of ring per degree at the LEDs (0.630)

BASE = dict(
    zf=52.3,            # top of the tray's floor (board 51.9 + 0.4)
    zr=53.5,            # foil roof (plate underside 53.6 less 0.1 of tape)
    y_in=35.3,          # face of the tray's inner wall (between the ballast resistors and the LEDs)
    z_wall=53.2,        # top of the tray's walls: 0.3 under the roof (the cap turns over the tray)
    y_floor=38.2,       # outer edge of the tray's floor (0.3 inside the cap's bore r 38.5)
    c_in=92.4 - 1.0 * math.sqrt(2.0),   # window's inner face: r + z = c_in (chamfer plane r + z = 92.4, less the wall thickness)
    s_end=36.5 * DEG,   # end walls of the chamber
    s_win=35.0 * DEG,   # end of the window
    R_white=0.85,       # white tray (floor, walls, baffles)
    spec_floor=0.0,     # share of the floor's reflection that is mirror-like (0 = white plastic; 0.6 = foil tape on the floor)
    R_floor=None,       # floor reflectance if it differs from R_white (foil on the floor)
    R_roof=0.85, spec_roof=0.6,          # aluminium foil tape: reflectance, share reflected like a mirror
    R_well=0.10,        # the floor's openings round the LEDs: black board and solder
    R_led=0.45,         # an LED's body
    R_black=0.05,       # black nylon
    led_h=0.4,          # LED top above the floor's top (0.8 tall LED on the board, floor 0.4)
    led_deg=(-30.0, -18.0, -6.0, 6.0, 18.0, 30.0),
    lit=(0, 2, 3, 5),   # white LEDs
    well=(2.3, 1.6),    # floor opening round each LED: along the ring x radial
    win_ell=0.25,       # window material: T = (1 - A) / (1 + t / ell); ell in mm (small = milky)
    win_mua=0.05,       # absorption per mm of wall (two passes counted)
    t_of_s=None,        # function s -> wall thickness (mm); None = t_const
    t_const=1.0,
    baffles=(),         # boxes (s0, s1, y0, y1, z_top) standing on the floor, white
    roof_black=(),      # patches of the roof left black (no foil): (s0, s1, y0): from y0 outward
    n=120000, seed=1,
)


def lambert(n, rng, normal):
    """Cosine-weighted directions about the unit normals (n,3)."""
    u1, u2 = rng.random(n), rng.random(n)
    r, ph = np.sqrt(u1), 2 * np.pi * u2
    lx, ly, lz = r * np.cos(ph), r * np.sin(ph), np.sqrt(1 - u1)
    a = np.where(np.abs(normal[:, [0]]) > 0.9, np.array([[0.0, 1.0, 0.0]]), np.array([[1.0, 0.0, 0.0]]))
    t1 = np.cross(normal, a)
    t1 /= np.linalg.norm(t1, axis=1, keepdims=True)
    t2 = np.cross(normal, t1)
    return lx[:, None] * t1 + ly[:, None] * t2 + lz[:, None] * normal


def run(cfg):
    c = dict(BASE)
    c.update(cfg)
    rng = np.random.default_rng(c["seed"])
    zf, zr, y_in, c_in = c["zf"], c["zr"], c["y_in"], c["c_in"]
    leds = [d * DEG for d in c["led_deg"]]
    boxes = []                                                    # (s0, s1, y0, y1, z0, z1, R)
    for sl in leds:
        boxes.append((sl - 0.8, sl + 0.8, R_LED - 0.4, R_LED + 0.4, zf - 0.4, zf + c["led_h"], c["R_led"]))
    for (s0, s1, y0, y1, zt) in c["baffles"]:
        boxes.append((s0, s1, y0, y1, zf - 0.4, zt, c["R_white"]))
    B = np.array(boxes)
    tfun = c["t_of_s"] or (lambda s: np.full_like(s, c["t_const"]))
    nb = 160
    edges = np.linspace(-c["s_end"], c["s_end"], nb + 1)
    hist = np.zeros(nb)
    loss = dict(well=0.0, gap_wall=0.0, gap_floor=0.0, roof=0.0, white=0.0, window_abs=0.0, cap=0.0, led=0.0)
    emitted = 0.0
    for li in c["lit"]:
        n = c["n"]
        sl = leds[li]
        p = np.stack([sl + (rng.random(n) - 0.5) * 1.6, R_LED + (rng.random(n) - 0.5) * 0.8, np.full(n, zf + c["led_h"] + 1e-6)], axis=1)
        d = lambert(n, rng, np.tile(np.array([[0.0, 0.0, 1.0]]), (n, 1)))
        w = np.ones(n)
        emitted += n
        for _ in range(200):
            if len(w) == 0:
                break
            n = len(w)
            INF = 1e9
            with np.errstate(divide="ignore", invalid="ignore"):
                t_floor = np.where(d[:, 2] < 0, (zf - p[:, 2]) / d[:, 2], INF)
                t_roof = np.where(d[:, 2] > 0, (zr - p[:, 2]) / d[:, 2], INF)
                t_in = np.where(d[:, 1] < 0, (y_in - p[:, 1]) / d[:, 1], INF)
                den = d[:, 1] + d[:, 2]
                t_win = np.where(den > 0, (c_in - p[:, 1] - p[:, 2]) / den, INF)
                t_e1 = np.where(d[:, 0] > 0, (c["s_end"] - p[:, 0]) / d[:, 0], INF)
                t_e0 = np.where(d[:, 0] < 0, (-c["s_end"] - p[:, 0]) / d[:, 0], INF)
            T = np.stack([t_floor, t_roof, t_in, t_win, t_e1, t_e0], axis=1)
            T[T < 1e-7] = INF
            kind = np.argmin(T, axis=1)
            tmin = T[np.arange(n), kind]
            # boxes (slab method)
            bhit = np.full(n, -1)
            baxis = np.zeros(n, dtype=int)
            bsign = np.zeros(n)
            for bi in range(len(B)):
                lo, hi = B[bi, [0, 2, 4]], B[bi, [1, 3, 5]]
                with np.errstate(divide="ignore", invalid="ignore"):
                    t1 = (lo[None, :] - p) / d
                    t2 = (hi[None, :] - p) / d
                tn, tx = np.minimum(t1, t2), np.maximum(t1, t2)
                tn = np.where(np.isnan(tn), -INF, tn)
                tx = np.where(np.isnan(tx), INF, tx)
                te, tl = tn.max(axis=1), tx.min(axis=1)
                ok = (te < tl) & (te > 1e-7) & (te < tmin)
                if ok.any():
                    ax = tn.argmax(axis=1)
                    tmin = np.where(ok, te, tmin)
                    bhit = np.where(ok, bi, bhit)
                    baxis = np.where(ok, ax, baxis)
                    bsign = np.where(ok, -np.sign(d[np.arange(n), ax]), bsign)
            p = p + d * tmin[:, None]
            nrm = np.zeros((n, 3))
            R = np.zeros(n)
            spec = np.zeros(n, dtype=bool)
            isb = bhit >= 0
            # boxes
            if isb.any():
                idx = np.where(isb)[0]
                nrm[idx, baxis[idx]] = bsign[idx]
                R[idx] = B[bhit[idx], 6]
                loss["led"] += float((w[idx] * (1 - R[idx]))[B[bhit[idx], 6] == c["R_led"]].sum())
                loss["white"] += float((w[idx] * (1 - R[idx]))[B[bhit[idx], 6] != c["R_led"]].sum())
            s, y, z = p[:, 0], p[:, 1], p[:, 2]
            # floor
            m = (~isb) & (kind == 0)
            if m.any():
                inwell = np.zeros(n, dtype=bool)
                for sl2 in leds:
                    inwell |= (np.abs(s - sl2) < c["well"][0] / 2) & (np.abs(y - R_LED) < c["well"][1] / 2)
                gap = y > c["y_floor"]
                Rfl = c["R_floor"] if c["R_floor"] is not None else c["R_white"]
                R[m] = np.where(gap[m], 0.0, np.where(inwell[m], c["R_well"], Rfl))
                nrm[m, 2] = 1.0
                if c["spec_floor"] > 0:
                    spec[m] = (rng.random(int(m.sum())) < c["spec_floor"]) & ~inwell[m] & ~gap[m]
                loss["gap_floor"] += float(w[m & gap].sum())
                loss["well"] += float((w * (1 - c["R_well"]))[m & inwell & ~gap].sum())
                loss["white"] += float((w * (1 - Rfl))[m & ~inwell & ~gap].sum())
            # roof
            m = (~isb) & (kind == 1)
            if m.any():
                Rr = np.full(n, c["R_roof"])
                for (b0, b1, by) in c["roof_black"]:
                    Rr = np.where((s >= b0) & (s <= b1) & (y >= by), c["R_black"], Rr)
                R[m] = Rr[m]
                nrm[m, 2] = -1.0
                spec[m] = rng.random(int(m.sum())) < c["spec_roof"]
                loss["roof"] += float((w * (1 - Rr))[m].sum())
            # inner wall and end walls: white up to z_wall, the turning gap above is a loss
            for k, ax, sg in ((2, 1, 1.0), (4, 0, -1.0), (5, 0, 1.0)):
                m = (~isb) & (kind == k)
                if m.any():
                    g = z > c["z_wall"]
                    R[m] = np.where(g[m], 0.0, c["R_white"])
                    nrm[m, ax] = sg
                    loss["gap_wall"] += float(w[m & g].sum())
                    loss["white"] += float((w * (1 - c["R_white"]))[m & ~g].sum())
            # window plane
            m = (~isb) & (kind == 3)
            if m.any():
                idx = np.where(m)[0]
                inwin = np.abs(s[idx]) <= c["s_win"]
                t = tfun(s[idx])
                keep = np.exp(-2 * c["win_mua"] * t)
                Tr = keep / (1 + t / c["win_ell"])
                Rf = keep - Tr
                Tr = np.where(inwin, Tr, 0.0)
                Rf = np.where(inwin, Rf, c["R_black"])
                out_s = s[idx] + rng.normal(0, 1, len(idx)) * 0.5 * t
                hist += np.histogram(out_s, bins=edges, weights=w[idx] * Tr)[0]
                loss["window_abs"] += float((w[idx] * (1 - Tr - Rf))[inwin].sum())
                loss["cap"] += float((w[idx] * (1 - Rf))[~inwin].sum())
                R[idx] = Rf
                nrm[idx, 1] = -1 / math.sqrt(2)
                nrm[idx, 2] = -1 / math.sqrt(2)
            w = w * R
            newd = lambert(n, rng, nrm)
            if spec.any():
                rd = d - 2 * (d * nrm).sum(axis=1, keepdims=True) * nrm
                newd[spec] = rd[spec]
            d = newd
            p = p + nrm * 1e-6
            alive = w > 2e-3
            p, d, w = p[alive], d[alive], w[alive]
    centres = 0.5 * (edges[:-1] + edges[1:])
    prof = hist / emitted / (edges[1] - edges[0])          # share of one LED's light per mm of window, per lit LED
    return centres, prof, {k: v / emitted for k, v in loss.items()}, hist.sum() / emitted


def smooth(prof, centres, width=1.0):
    """What the eye resolves: a running mean over 'width' mm."""
    k = max(1, int(round(width / (centres[1] - centres[0]))))
    return np.convolve(prof, np.ones(k) / k, mode="same")


def ratio(centres, prof, s_lo, s_hi):
    m = (centres >= s_lo) & (centres <= s_hi)
    sm = smooth(prof, centres)[m]
    cm = centres[m]
    return float(sm.max() / max(sm.min(), 1e-12)), float(cm[sm.argmax()] / DEG), float(cm[sm.argmin()] / DEG), float(sm.max()), float(sm.min())


def graded(t_led=1.2, t_gap=0.45, centres_deg=(-18.0, 18.0), half_deg=10.0):
    """Wall thickness of the window along the ring: t_led everywhere, with a smooth dip to t_gap centred on the
    amber and the red LED (the middle of each 15 mm gap between white LEDs), 'half_deg' wide each side."""
    def f(s):
        dmin = np.min(np.abs(s[:, None] - np.array(centres_deg)[None, :] * DEG), axis=1)
        x = np.clip(dmin / (half_deg * DEG), 0, 1)
        return t_led - (t_led - t_gap) * 0.5 * (1 + np.cos(np.pi * x))
    return f


WHITE = (-30.0, -6.0, 6.0, 30.0)


def baffles(half=3.0, z_top=53.2, y0=36.9, y1=37.5):
    """One white wall between each white LED and the window: 'half' mm each side of the LED along the ring."""
    return tuple((a * DEG - half, a * DEG + half, y0, y1, z_top) for a in WHITE)


def black_patches(half=2.0, y0=36.6):
    """The roof left black (no foil) over each white LED's baffle, 'half' mm each side: it swallows the light that
    would leak over the baffle straight to the window."""
    return tuple((a * DEG - half, a * DEG + half, y0) for a in WHITE)


CHOSEN = dict(baffles=baffles(), t_of_s=graded())
WHITE_MASK = dict(zf=51.9, led_h=0.8, R_well=0.4, well=(2.0, 1.0))      # white solder mask is the floor: chamber 1.6 high

if __name__ == "__main__":
    out = []
    quick = "--quick" in sys.argv
    n = 30000 if quick else 100000
    cases = [
        ("1 plain chamber, 1.0 window, no baffle", dict()),
        ("2 baffles only, 1.0 window", dict(baffles=baffles())),
        ("3 CHOSEN: baffles + window 1.2 / 0.45", dict(CHOSEN)),
        ("3a chosen, tray reflectance 0.78", dict(CHOSEN, R_white=0.78)),
        ("3b chosen, tray reflectance 0.90", dict(CHOSEN, R_white=0.90)),
        ("3c chosen, roof 0.2 lower (z 53.3)", dict(CHOSEN, zr=53.3, z_wall=53.0, baffles=baffles(z_top=53.0))),
        ("3d chosen, roof 0.2 higher (z 53.7)", dict(CHOSEN, zr=53.7, z_wall=53.4, baffles=baffles(z_top=53.4))),
        ("3e chosen, LEDs 1.1 tall", dict(CHOSEN, led_h=0.7)),
        ("3f chosen, window clearer (ell 0.40)", dict(CHOSEN, win_ell=0.40)),
        ("3g chosen, window milkier (ell 0.15)", dict(CHOSEN, win_ell=0.15)),
        ("3h chosen, roof white paint (R 0.75, no mirror)", dict(CHOSEN, R_roof=0.75, spec_roof=0.0)),
        ("3i chosen + roof black over the four baffles", dict(CHOSEN, roof_black=black_patches())),
        ("4 chosen + WHITE solder mask, no tray floor", dict(CHOSEN, **WHITE_MASK)),
        ("4a white mask + roof black over the baffles", dict(CHOSEN, roof_black=black_patches(), **WHITE_MASK)),
        ("5 chosen, amber LED alone", dict(CHOSEN, lit=(1,))),
        ("6 chosen, red LED alone", dict(CHOSEN, lit=(4,))),
    ]
    prof = {}
    print("%-48s %6s %8s %9s %9s  %s" % ("case", "out", "max/min", "max at", "min at", "losses (share of the LEDs' light)"))
    for name, cfg in cases:
        cfg = dict(cfg, n=n)
        cs, pr, loss, eff = run(cfg)
        nlit = len(cfg.get("lit", BASE["lit"]))
        if nlit == 4:
            r = ratio(cs, pr, -30 * DEG, 30 * DEG)
            extra = ""
        else:                                                  # one LED: width of the patch at half its peak
            sm = smooth(pr, cs)
            above = cs[sm >= 0.5 * sm.max()]
            r = (float("nan"), cs[sm.argmax()] / DEG, float("nan"), float(sm.max()), float(sm.min()))
            extra = "  patch %.1f mm long at half peak, peak %.5f per mm" % (above.max() - above.min(), sm.max())
        print("%-48s %6.3f %8.1f %8.0f° %8.0f°  %s%s" % (name, eff, r[0], r[1], r[2], " ".join("%s %.2f" % (k, v) for k, v in loss.items()), extra))
        sys.stdout.flush()
        prof[name] = (cs, smooth(pr, cs) * nlit)
        out.append(dict(case=name, out_share=round(eff, 4), max_over_min=None if r[0] != r[0] else round(r[0], 2),
                        max_at_deg=round(r[1], 1), losses={k: round(v, 3) for k, v in loss.items()}, note=extra.strip()))
    json.dump(out, open(os.path.join(HERE, "light_mc_results.json"), "w"), indent=1)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(2, 1, figsize=(9, 6.5), sharex=True)
        for k, style in (("1 plain chamber, 1.0 window, no baffle", "k:"), ("2 baffles only, 1.0 window", "b--"), ("3 CHOSEN: baffles + window 1.2 / 0.45", "r-"),
                         ("3i chosen + roof black over the four baffles", "m-"), ("4 chosen + WHITE solder mask, no tray floor", "g-"), ("5 chosen, amber LED alone", "y-")):
            cs, sm = prof[k]
            ax[0].plot(cs / DEG, sm * 100, style, label=k)
        ax[0].set_ylabel("light leaving the window\n(% of ONE LED's light per mm of ring)")
        ax[0].set_yscale("log")
        ax[0].legend(fontsize=7)
        ax[0].grid(alpha=0.3)
        for a in BASE["led_deg"]:
            ax[0].axvline(a, color="0.8", lw=0.8)
        sg = np.linspace(-36.5, 36.5, 400)
        ax[1].plot(sg, graded()(sg * DEG), "r-")
        for a in WHITE:
            ax[1].axvspan(a - 3.0 / DEG, a + 3.0 / DEG, color="0.85")
        ax[1].set_ylabel("window wall thickness (mm)\ngrey = a baffle in front of a white LED")
        ax[1].set_xlabel("angle from the group's centre (degrees); LEDs at -30 W, -18 A, -6 W, +6 W, +18 R, +30 W")
        ax[1].grid(alpha=0.3)
        fig.tight_layout()
        fig.savefig(os.path.join(HERE, "light_mc_profile.png"), dpi=110)
    except Exception as ex:  # noqa
        print("no picture:", ex)
