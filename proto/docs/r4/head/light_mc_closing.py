"""light_mc_closing.py: the light's evenness for the closing revision (R4_head_light_port.md revision B, section A4).
Run:  python3 proto/docs/r4/head/light_mc_closing.py        (about 3 minutes; numpy only)
Writes light_mc_closing.txt and light_mc_closing.json next to this file.

Why a new script: the physics review (review/head_physics/hp_light_mc.py) found 3.2 to 3.5 to 1 where the definition's
own light_mc.py found 2.5 to 1, and showed that the window's real thickness at its inner face is 0.68 to 1.32 mm, not
the 1.2 that both models used. The closing revision takes the MORE PESSIMISTIC of the two models (the review's, used
unchanged: its chamber, its reflectances, its Kubelka-Munk window S 4 /mm, K 0.02 /mm, its blur and its evenness
measure) and adds only what the closing revision changes:
- white solder mask on the head board (brief 10.31 item 7): floor = board top z 51.9, reflectance 0.80 (est.); light
  that reaches z 51.9 outside the board's edge (r 37.3) falls into the head and is lost;
- the window's thickness is what the slot really gives: t = (92.26 - r - z) / sqrt 2 at the point where light enters
  (outer face r + z = 92.26, 0.1 under the chamfer), and never more than the grading asks for;
- light passing THROUGH the 0.6 mm white PETG baffles (both earlier models took them as opaque): T 0.29 by the same
  Kubelka-Munk constants, re-emitted diffusely from the baffle's other face;
- walls and baffles to z 53.4 (0.1 under the foil) instead of 53.2; dips at the amber and red LEDs with a +-12 deg ramp;
- variants tried: thick window blocks in front of the whites (mode "blocks") and black shutters of the cap in front of
  them (mode "shutter"); both are worse or over-correct. light_mc_tune.py tunes the dips with foil-backed baffles.
Revision B's design is case S1 / T7 (plain baffles to 53.4, real slot, dips 0.45 to 0.60), tuned on the real board.
The four white LEDs of a group share one 10 mA port (board DESIGN.md H): their currents are spread as in the review
(Vf +-0.05 V within one reel, est., 68 ohm per branch at 2.5 mA, 136 ohm-equivalent spread halving at 5 mA).
Everything here is an estimate: a ratio study, not a photometric prediction."""
import os, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "review", "head_physics", "hp_light_mc.py")
src = open(SRC).read()
exec(src[:src.index("LOG, RES = [], {}")])          # the review's helpers: deg2x, km, diffuse, box_hit, profile, evenness, WHITE, ...
rng = np.random.default_rng(11)

C_OUT = 92.26                                      # window's outer face: r + z (0.1 under the chamfer r + z = 92.4)
def t_geom(y, z): return np.maximum((C_OUT - y - z) / math.sqrt(2.0), 0.05)

def prof_dips(xmm, t_gap, half):
    """grading cap along the ring: unlimited (99) except the cosine dips to t_gap at +-18 deg (amber, red)."""
    d = np.degrees(xmm / R_LED); t = np.full_like(xmm, 99.0)
    for c in (-18.0, 18.0):
        u = np.abs(d - c); m = u < half
        t[m] = np.minimum(t[m], t_gap + (3.0 - t_gap) * 0.5 * (1 - np.cos(np.pi * u[m] / half)))
    return t

def prof_ruled(xmm, t_led=1.2, t_gap=0.45, half=10.0):
    d = np.degrees(xmm / R_LED); t = np.full_like(xmm, t_led)
    for c in (-18.0, 18.0):
        u = np.abs(d - c); m = u < half
        t[m] = t_led - (t_led - t_gap) * 0.5 * (1 + np.cos(np.pi * u[m] / half))
    return t

def run_c(src_deg, mode, n=150000, led_top=52.7, roof_z=Z_RF, t_gap=0.30, half=12.0, block_y=36.9, refl=None,
          z_wall=Z_WALL, baffle_T=0.0, shutter=(3.0, 52.6), z_win_min=51.9):
    """mode: 'ruled' (10.31.8: tray baffles, 1D window 1.2/0.45), 'slot' (tray baffles, real slot thickness, dips),
    'blocks' (no tray baffles; thick window blocks in front of the whites), 'shutter' (no tray baffles; BLACK shutters
    of the cap's nylon close the window's inner face in front of each white LED above z shutter[1], +-shutter[0] mm).
    z_wall: top of the tray's walls and baffles (the roof is 53.5). baffle_T: share of light that passes THROUGH a
    0.6 mm white PETG baffle (0 = opaque, as both earlier models assumed; 0.29 = KM S 4 /mm)."""
    rf = dict(white=0.85, foil=0.85, spec=0.6, board=0.80, led=0.45, black=0.05)
    if refl: rf.update(refl)
    z_fl = 51.9
    z_win0 = 52.6 if mode == "ruled" else z_win_min
    leds = [deg2x(a) for a in (-30, -18, -6, 6, 18, 30)]
    led_lo = np.array([[x - 0.835, 35.62, 51.9] for x in leds]); led_hi = np.array([[x + 0.835, 36.58, led_top] for x in leds])
    baf, blk = [], []
    if mode in ("ruled", "slot"):
        baf = [(np.array([deg2x(a) - 3.0, Y_BAF[0], z_fl]), np.array([deg2x(a) + 3.0, Y_BAF[1], z_wall])) for a in WHITE]
    elif mode == "blocks":
        blk = [(np.array([deg2x(a) - 3.0, block_y, 52.2]), np.array([deg2x(a) + 3.0, Y_OUT, roof_z])) for a in WHITE]
    shu = []
    if mode == "shutter":
        shu = [(np.array([deg2x(a) - shutter[0], 37.0, shutter[1]]), np.array([deg2x(a) + shutter[0], Y_OUT + 0.01, roof_z])) for a in WHITE]
    xs = deg2x(src_deg)
    p = np.column_stack([xs + (rng.random(n) - 0.5) * 1.2, 36.1 + (rng.random(n) - 0.5) * 0.6, np.full(n, led_top + 1e-6)])
    d = diffuse(n, 2, +1)
    w = np.ones(n); alive = np.ones(n, bool)
    out_x, out_w = [], []; lost = dict(gap=0.0, absorbed=0.0, edge=0.0)

    def window_pass(ii, X, Y, Z, idx, newd, refl_p, keep, normal_axis, sign):
        t_ = t_geom(Y, Z)
        if mode == "ruled": t_ = prof_ruled(X)
        else: t_ = np.minimum(t_, prof_dips(X, t_gap, half))
        Tw, Rw = km(t_)
        u = rng.random(len(ii)); tr = u < Tw
        out_x.append(X[tr]); out_w.append(np.column_stack([w[idx[ii[tr]]], t_[tr]])); w[idx[ii[tr]]] = 0
        rb = ii[~tr]
        newd[rb] = diffuse(len(rb), normal_axis, sign) if len(rb) else newd[rb]
        refl_p[rb] = (Rw / (1 - Tw))[~tr]; keep[rb] = True
        keep[ii[tr]] = False

    for bounce in range(80):
        idx = np.where(alive)[0]
        if len(idx) == 0: break
        P, Dd = p[idx], d[idx]
        INF = np.full(len(idx), np.inf)
        with np.errstate(divide="ignore", invalid="ignore"):
            tx = np.where(Dd[:, 0] > 0, (XW - P[:, 0]) / Dd[:, 0], np.where(Dd[:, 0] < 0, (-XW - P[:, 0]) / Dd[:, 0], INF))
            tyi = np.where(Dd[:, 1] < 0, (Y_IN - P[:, 1]) / Dd[:, 1], INF)
            tyo = np.where(Dd[:, 1] > 0, (Y_OUT - P[:, 1]) / Dd[:, 1], INF)
            tzf = np.where(Dd[:, 2] < 0, (z_fl - P[:, 2]) / Dd[:, 2], INF)
            tzr = np.where(Dd[:, 2] > 0, (roof_z - P[:, 2]) / Dd[:, 2], INF)
        cands = [tx, tyi, tyo, tzf, tzr]; boxes = []
        for k in range(len(leds)):
            t, ax, sg = box_hit(P, Dd, led_lo[k], led_hi[k]); cands.append(t); boxes.append(("led", ax, sg))
        for lo, hi in baf:
            t, ax, sg = box_hit(P, Dd, lo, hi); cands.append(t); boxes.append(("baf", ax, sg))
        for lo, hi in blk:
            t, ax, sg = box_hit(P, Dd, lo, hi); cands.append(t); boxes.append(("blk", ax, sg))
        for lo, hi in shu:
            t, ax, sg = box_hit(P, Dd, lo, hi); cands.append(t); boxes.append(("shu", ax, sg))
        T = np.column_stack(cands); which = T.argmin(1); tmin = T[np.arange(len(idx)), which]
        Q = P + Dd * tmin[:, None]
        newd = np.zeros_like(Dd); keep = np.zeros(len(idx), bool); refl_p = np.zeros(len(idx))
        m = which == 0                                   # end walls (white inside r 37.5 and below the wall top)
        gap = m & ((Q[:, 1] > 37.5) | (Q[:, 2] > z_wall)); lost["gap"] += w[idx[gap]].sum(); w[idx[gap]] = 0
        mm = m & ~gap
        if mm.any():
            sg = -np.sign(Dd[mm, 0]); nd = np.empty((mm.sum(), 3))
            for s in (-1, 1):
                q = sg == s
                if q.any(): nd[q] = diffuse(q.sum(), 0, s)
            newd[mm] = nd; refl_p[mm] = rf["white"]; keep[mm] = True
        m = which == 1                                   # tray's inner wall; the 0.3 gap over it is lost
        gap = m & (Q[:, 2] > z_wall); lost["gap"] += w[idx[gap]].sum(); w[idx[gap]] = 0
        mm = m & ~gap
        if mm.any(): newd[mm] = diffuse(mm.sum(), 1, +1); refl_p[mm] = rf["white"]; keep[mm] = True
        m = which == 2                                   # window plane r 37.8
        blkm = m & (Q[:, 2] < z_win0)
        if blkm.any(): newd[blkm] = diffuse(blkm.sum(), 1, -1); refl_p[blkm] = rf["black"]; keep[blkm] = True
        mw = m & ~blkm
        if mw.any():
            ii = np.where(mw)[0]
            window_pass(ii, Q[ii, 0], Q[ii, 1], Q[ii, 2], idx, newd, refl_p, keep, 1, -1)
        m = which == 3                                   # floor = the board's white mask; beyond r 37.3 nothing: lost
        if m.any():
            ii = np.where(m)[0]; edge = Q[ii, 1] > 37.3
            lost["edge"] += w[idx[ii[edge]]].sum(); w[idx[ii[edge]]] = 0
            ok = ii[~edge]
            newd[ok] = diffuse(len(ok), 2, +1); refl_p[ok] = rf["board"]; keep[ok] = True
        m = which == 4                                   # foil roof
        if m.any():
            Qm = Q[m]; foil = Qm[:, 1] <= 37.6
            spec = foil & (rng.random(m.sum()) < rf["spec"])
            nd = diffuse(m.sum(), 2, -1); dm = Dd[m].copy(); dm[:, 2] *= -1
            nd[spec] = dm[spec]
            newd[m] = nd; refl_p[m] = np.where(foil, rf["foil"], rf["black"]); keep[m] = True
        for k, (kind, ax, sg) in enumerate(boxes):
            m = which == 5 + k
            if not m.any(): continue
            ii = np.where(m)[0]
            if kind == "blk":                            # thick window block: transmission by the thickness from this point
                axm = ax[m]; sgm = sg[m]
                # reflected part leaves the face it entered, back into the chamber
                window_pass(ii, Q[ii, 0], Q[ii, 1], Q[ii, 2], idx, newd, refl_p, keep, 1, -1)
                rb = ii[keep[ii]]
                if len(rb):
                    a_ = ax[rb]; s_ = sg[rb]; nd = np.empty((len(rb), 3))
                    for aa in (0, 1, 2):
                        for ss in (-1, 1):
                            q = (a_ == aa) & (s_ == ss)
                            if q.any(): nd[q] = diffuse(q.sum(), aa, ss)
                    newd[rb] = nd
                continue
            nd = np.empty((m.sum(), 3)); axm = ax[m]; sgm = sg[m]
            for a_ in (0, 1, 2):
                for s in (-1, 1):
                    q = (axm == a_) & (sgm == s)
                    if q.any(): nd[q] = diffuse(q.sum(), a_, s)
            newd[m] = nd
            refl_p[m] = rf["led"] if kind == "led" else (rf["black"] if kind == "shu" else rf["white"]); keep[m] = True
            if kind == "baf" and baffle_T > 0:          # through the 0.6 PETG: re-emitted from the opposite radial face
                ii = np.where(m)[0]; yface = (axm == 1)
                thr = yface & (rng.random(len(ii)) < baffle_T)
                jj = ii[thr]
                if len(jj):
                    s_in = sgm[thr]                        # -1: entered the inner face (y 36.9), +1: the outer face (y 37.5)
                    Q[jj, 1] = np.where(s_in < 0, Y_BAF[1], Y_BAF[0])
                    for s_ in (-1, 1):
                        q = s_in == s_
                        if q.any(): newd[jj[q]] = diffuse(q.sum(), 1, -s_)
                    refl_p[jj] = 1.0
                # what is not transmitted is reflected with R / (1 - T) of a 0.6 mm KM slab (about 0.70 / 0.71)
                rr = ii[yface & ~thr]; refl_p[rr] = 0.985
        surv = keep & (rng.random(len(idx)) < refl_p)
        lost["absorbed"] += w[idx[keep & ~surv]].sum(); w[idx[keep & ~surv]] = 0
        p[idx] = Q + newd * 1e-6; d[idx] = newd
        alive[idx] = surv
    X = np.concatenate(out_x) if out_x else np.zeros(0)
    WT = np.concatenate(out_w) if out_w else np.zeros((0, 2))
    return X, WT, n, lost

LOG, RES = [], {}
def say(s): print(s, flush=True); LOG.append(s)
T06 = float(km(0.6)[0])
say("Light along one lit segment, closing revision (the physics review's model; white solder mask in every case; est.)")
cases = [
    ("R  ruled 10.31.8: tray baffles (opaque), window 1.2/0.45 1D, walls to 53.2", dict(mode="ruled")),
    ("R1 the same, baffles 0.6 white PETG pass light (T %.2f)" % 0.289, dict(mode="ruled", baffle_T=0.289)),
    ("S  tray baffles (T 0.29), REAL slot thickness, dips 0.30 +-12 deg, walls 53.2", dict(mode="slot", baffle_T=0.289)),
    ("S1 the same, walls and baffles to 53.4 (0.1 under the foil)", dict(mode="slot", baffle_T=0.289, z_wall=53.4)),
    ("S2 the same, baffles foil-backed (opaque), to 53.4", dict(mode="slot", z_wall=53.4)),
    ("B  thick window blocks to r 36.9 instead of baffles, walls 53.4", dict(mode="blocks", z_wall=53.4)),
    ("K  CLOSING: black cap shutters +-3.0 mm above z 52.6, real slot, dips 0.30, walls 53.4", dict(mode="shutter", z_wall=53.4)),
    ("K2 closing, second random seed (noise)", dict(mode="shutter", z_wall=53.4)),
    ("K3 closing, shutters +-2.2 mm", dict(mode="shutter", z_wall=53.4, shutter=(2.2, 52.6))),
    ("K4 closing, shutters down to z 52.3", dict(mode="shutter", z_wall=53.4, shutter=(3.0, 52.3))),
    ("K5 closing, LEDs 1.1 tall", dict(mode="shutter", z_wall=53.4, led_top=53.0)),
    ("K6 closing, roof 0.2 lower", dict(mode="shutter", z_wall=53.4, roof_z=53.3)),
    ("K7 closing, dull white (walls 0.75, mask 0.70, foil 0.75)", dict(mode="shutter", z_wall=53.4, refl=dict(white=0.75, board=0.70, foil=0.75))),
]
per_led = {}
for name, kw in cases:
    profs, out, lostsum = [], 0.0, dict(gap=0.0, absorbed=0.0, edge=0.0)
    for a in WHITE:
        X, WT, n, lost = run_c(a, **kw)
        profs.append(profile(X, WT, n)); out += WT[:, 0].sum() / n / 4
        for k_ in lostsum: lostsum[k_] += lost[k_] / n / 4
    ev, xmx, xmn = evenness(sum(profs))
    per_led[name] = profs
    say("%-80s out %.1f %%; brightest/darkest %.2f (brightest at %+.1f mm, darkest at %+.1f mm); lost in gaps %.0f %%, past the board's edge %.0f %%"
        % (name, 100 * out, ev, xmx, xmn, 100 * lostsum["gap"], 100 * lostsum["edge"]))
    RES[name] = dict(out=out, evenness=ev, x_max=float(xmx), x_min=float(xmn))

say("\nThe four white LEDs on one port (Vf +-0.05 V within one reel, est.): evenness of the CLOSING design (case K), 2000 draws")
KEY = cases[6][0]
base = per_led[KEY]
for I_mean, R_br in ((2.5e-3, 68.0), (5.0e-3, 136.0)):
    evs = []
    for _ in range(2000):
        vf = rng.uniform(-0.05, 0.05, 4)
        I = I_mean + (vf.mean() - vf) / R_br; I = np.clip(I, 0, None); I = I / I.sum() * 4 * I_mean
        evs.append(evenness(sum(Ii / I_mean * pr for Ii, pr in zip(I, base)))[0])
    evs = np.array(evs)
    say("  %.1f mA per LED: median %.2f, 90th percentile %.2f, worst %.2f" % (I_mean * 1e3, np.median(evs), np.percentile(evs, 90), evs.max()))
    RES["share_%.1fmA" % (I_mean * 1e3)] = dict(median=float(np.median(evs)), p90=float(np.percentile(evs, 90)), worst=float(evs.max()))

X, WT, n, lost = run_c(-18.0, mode="shutter", z_wall=53.4)
pr = profile(X, WT, n); pk = pr.max(); half_ = XC[pr >= pk / 2]
say("\nAmber at -18 deg alone (closing): %.1f %% of its light leaves; dash %.1f mm long at half brightness; its peak per mm is %.1f times the white band's mean per LED"
    % (100 * WT[:, 0].sum() / n, half_.max() - half_.min(), pk / (np.mean(sum(base)[np.abs(XC) < 18.9]) / 4)))
RES["amber"] = dict(out=float(WT[:, 0].sum() / n), fwhm=float(half_.max() - half_.min()))
for nm in (cases[0][0], KEY):
    flux = 4 * math.pi * 0.180 * RES[nm]["out"]
    area = 2.0 * 2 * deg2x(35.0) * (40.0 / 36.1) * 1e-6
    say("Band luminance (%s): %.0f cd/m2 at 2.5 mA per LED, %.0f at 5 mA (KT-0603W 360 mcd at 5 mA, R8; Lambertian)" % (nm[:2], flux / area / math.pi, 2 * flux / area / math.pi))
    RES[nm]["cd_m2_2p5mA"] = flux / area / math.pi
np.save(os.path.join(HERE, "light_mc_closing_profiles.npy"), np.array([sum(per_led[c[0]]) for c in cases]))
open(os.path.join(HERE, "light_mc_closing.txt"), "w").write("\n".join(LOG) + "\n")
json.dump(RES, open(os.path.join(HERE, "light_mc_closing.json"), "w"), indent=1)
