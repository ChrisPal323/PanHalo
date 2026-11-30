"""hp_light_mc.py: my own Monte Carlo of one lit segment of the head's light chamber (review of R4_head_light_port.md A4).
Run:  python3 proto/docs/r4/review/head_physics/hp_light_mc.py      (about 1 minute; numpy only)
Writes hp_light_mc.txt and hp_light_mc.json next to this file.

Written independently of the definition's light_mc.py (not read before writing). Model, all lengths in mm:
- One LED group unrolled along the ring: x = arc length at r 36.1 (x = 0 is the group's centre), y = radius, z = height.
- Chamber (definition A2.2, A2.3): white tray floor top z 52.3 (r 35.3 to 37.8), inner wall face y 35.3 up to z 53.2,
  foil roof z 53.5 (r 35.3 to 37.6; r 37.6 to 37.8 black plate), window's inner face y 37.8 from z 52.6 to 53.5;
  below z 52.6 at y 37.8 black nylon (the slot's lower lip). End walls at +-35.8 deg (x +-22.56), white inside r 37.5,
  open above z 53.2 and outside r 37.5 (light lost into the black bridge). The 0.3 gap over the inner wall (z 53.2 to
  53.5) loses light into the head's black middle.
- Floor openings 2.3 x 1.6 round each LED (r 35.3 to 36.9): black board, reflectance 0.10.
- LED bodies 1.67 x 0.96 boxes, r 35.62 to 36.58, top z 52.7 (0.8 tall) or 53.0 (1.1 tall), reflectance 0.45.
  Each white LED emits Lambertian from its top face.
- Baffles: boxes r 36.9 to 37.5, z 52.3 to 53.2, +-3.0 mm along the ring round each white LED. White.
- Reflectances (est., same class of values as the definition, chosen before seeing its results): white PETG 0.85 where
  thick (walls, baffles), 0.78 for the 0.4 floor on the black board; foil 0.85 of which 60 % mirror-like.
- Window: Kubelka-Munk slab, scattering S = 4 /mm, absorption K = 0.02 /mm (white PETG, est.). Diffuse transmittance
  T(t) and reflectance R(t) by the KM formulas; t = the wall thickness square to the chamfer: 1.2 in front of the white
  LEDs, dipping to 0.45 at +-18 deg with a cosine ramp of +-10 deg (definition C2). Exit light is blurred along the
  ring with a gaussian of sigma = t (diffusion in the slab) and a 1 mm running mean; evenness is brightest / darkest
  between the outer white LEDs (+-30 deg = +-18.9 mm), as the definition does.
- LED-to-LED current share (my addition): the four white LEDs of a group hang on ONE 10 mA constant-current port with
  33 ohm ballasts each (pcb/head_board/DESIGN.md H). Vf scatter within a reel +-0.05 V (est.) and a dynamic resistance
  of about 35 ohm at 2.5 mA (est.) give each LED its current; brightness is taken as proportional to current.
"""
import numpy as np, json, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)
R_LED = 36.1
def deg2x(d): return math.radians(d) * R_LED
XW = deg2x(35.8)
Y_IN, Y_OUT, Y_BAF = 35.3, 37.8, (36.9, 37.5)
Z_FL, Z_RF, Z_WALL, Z_WIN0 = 52.3, 53.5, 53.2, 52.6
WHITE = [-30.0, -6.0, 6.0, 30.0]

def km(t, S=4.0, K=0.02):
    a = 1 + K / S; b = math.sqrt(a * a - 1)
    den = a * np.sinh(b * S * t) + b * np.cosh(b * S * t)
    return b / den, np.sinh(b * S * t) / den          # T, R

def thick(xmm, graded=True, t_led=1.2, t_gap=0.45, uniform=1.0):
    if not graded: return np.full_like(xmm, uniform)
    d = np.degrees(xmm / R_LED); t = np.full_like(xmm, t_led)
    for c in (-18.0, 18.0):
        u = np.abs(d - c); m = u < 10
        t[m] = t_led - (t_led - t_gap) * 0.5 * (1 + np.cos(np.pi * u[m] / 10))
    return t

def diffuse(n, normal_axis, sign):
    """cosine-weighted directions about the axis normal_axis (0 x, 1 y, 2 z) with sign +-1."""
    u1, u2 = rng.random(n), rng.random(n)
    r = np.sqrt(u1); ph = 2 * np.pi * u2
    a, b, c = r * np.cos(ph), r * np.sin(ph), np.sqrt(1 - u1)
    d = np.empty((n, 3))
    if normal_axis == 0: d[:, 0], d[:, 1], d[:, 2] = sign * c, a, b
    elif normal_axis == 1: d[:, 0], d[:, 1], d[:, 2] = a, sign * c, b
    else: d[:, 0], d[:, 1], d[:, 2] = a, b, sign * c
    return d

def box_hit(p, d, lo, hi):
    """entry distance into an axis-aligned box from outside (inf if missed), and the face axis/sign hit."""
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = (lo - p) / d; t2 = (hi - p) / d
    tmin = np.minimum(t1, t2); tmax = np.maximum(t1, t2)
    tmin = np.where(np.isnan(tmin), -np.inf, tmin); tmax = np.where(np.isnan(tmax), np.inf, tmax)
    tn = tmin.max(1); tf = tmax.min(1); ax = tmin.argmax(1)
    hit = (tn <= tf) & (tn > 1e-7)
    t = np.where(hit, tn, np.inf)
    sign = -np.sign(d[np.arange(len(d)), ax])          # outward normal of the face entered
    return t, ax, sign

def run(src_deg, n=120000, led_top=52.7, baffles=True, graded=True, uniform=1.0, white_mask=False, refl=None, roof_z=Z_RF):
    rf = dict(white=0.85, floor=0.78, foil=0.85, spec=0.6, board=0.10, led=0.45, black=0.05)
    if refl: rf.update(refl)
    z_fl = 51.9 if white_mask else Z_FL
    if white_mask: rf["floor"] = 0.80; rf["board"] = 0.80     # white solder mask, tray without floor
    leds = [deg2x(a) for a in (-30, -18, -6, 6, 18, 30)]
    led_lo = np.array([[x - 0.835, 35.62, 51.9] for x in leds]); led_hi = np.array([[x + 0.835, 36.58, led_top] for x in leds])
    baf = [(np.array([deg2x(a) - 3.0, Y_BAF[0], z_fl]), np.array([deg2x(a) + 3.0, Y_BAF[1], Z_WALL])) for a in WHITE] if baffles else []
    xs = deg2x(src_deg)
    p = np.column_stack([xs + (rng.random(n) - 0.5) * 1.2, 36.1 + (rng.random(n) - 0.5) * 0.6, np.full(n, led_top + 1e-6)])
    d = diffuse(n, 2, +1)
    w = np.ones(n); alive = np.ones(n, bool)
    out_x, out_w = [], []; lost = dict(gap=0.0, absorbed=0.0, window=0.0)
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
        cands = [tx, tyi, tyo, tzf, tzr]
        boxes = []
        for k in range(len(leds)):
            t, ax, sg = box_hit(P, Dd, led_lo[k], led_hi[k]); cands.append(t); boxes.append(("led", ax, sg))
        for lo, hi in baf:
            t, ax, sg = box_hit(P, Dd, lo, hi); cands.append(t); boxes.append(("baf", ax, sg))
        T = np.column_stack(cands); which = T.argmin(1); tmin = T[np.arange(len(idx)), which]
        Q = P + Dd * tmin[:, None]
        newd = np.zeros_like(Dd); keep = np.zeros(len(idx), bool); refl_p = np.zeros(len(idx))
        # x end walls
        m = which == 0
        gap = m & ((Q[:, 1] > 37.5) | (Q[:, 2] > Z_WALL)); lost["gap"] += w[idx[gap]].sum(); w[idx[gap]] = 0
        mm = m & ~gap
        if mm.any():
            sg = -np.sign(Dd[mm, 0]); nd = np.empty((mm.sum(), 3))
            for s in (-1, 1):
                q = sg == s
                if q.any(): nd[q] = diffuse(q.sum(), 0, s)
            newd[mm] = nd; refl_p[mm] = rf["white"]; keep[mm] = True
        # inner wall
        m = which == 1
        gap = m & (Q[:, 2] > Z_WALL); lost["gap"] += w[idx[gap]].sum(); w[idx[gap]] = 0
        mm = m & ~gap
        if mm.any(): newd[mm] = diffuse(mm.sum(), 1, +1); refl_p[mm] = rf["white"]; keep[mm] = True
        # window plane
        m = which == 2
        blk = m & (Q[:, 2] < Z_WIN0)
        if blk.any(): newd[blk] = diffuse(blk.sum(), 1, -1); refl_p[blk] = rf["black"]; keep[blk] = True
        mw = m & ~blk
        if mw.any():
            t_ = thick(Q[mw, 0], graded, uniform=uniform); Tw, Rw = km(t_)
            u = rng.random(mw.sum()); ii = np.where(mw)[0]
            tr = u < Tw
            out_x.append(Q[ii[tr], 0]); out_w.append(w[idx[ii[tr]]] * 1.0)
            out_t = t_[tr]
            out_w[-1] = np.column_stack([out_w[-1], out_t])
            w[idx[ii[tr]]] = 0
            rb = ii[~tr]
            # reflected share given that it was not transmitted: R / (1 - T)
            newd[rb] = diffuse(len(rb), 1, -1); refl_p[rb] = (Rw / (1 - Tw))[~tr]; keep[rb] = True
        # floor
        m = which == 3
        if m.any():
            inop = np.zeros(m.sum(), bool); Qm = Q[m]
            for x in leds:
                inop |= (np.abs(Qm[:, 0] - x) < 1.15) & (Qm[:, 1] < 36.9)
            rp = np.where(inop, rf["board"], rf["floor"])
            newd[m] = diffuse(m.sum(), 2, +1); refl_p[m] = rp; keep[m] = True
        # roof
        m = which == 4
        if m.any():
            Qm = Q[m]; foil = Qm[:, 1] <= 37.6
            spec = foil & (rng.random(m.sum()) < rf["spec"])
            nd = diffuse(m.sum(), 2, -1); dm = Dd[m].copy(); dm[:, 2] *= -1
            nd[spec] = dm[spec]
            newd[m] = nd; refl_p[m] = np.where(foil, rf["foil"], rf["black"]); keep[m] = True
        # boxes
        for k, (kind, ax, sg) in enumerate(boxes):
            m = which == 5 + k
            if not m.any(): continue
            nd = np.empty((m.sum(), 3)); axm = ax[m]; sgm = sg[m]
            for a_ in (0, 1, 2):
                for s in (-1, 1):
                    q = (axm == a_) & (sgm == s)
                    if q.any(): nd[q] = diffuse(q.sum(), a_, s)
            newd[m] = nd; refl_p[m] = rf["led"] if kind == "led" else rf["white"]; keep[m] = True
        # Russian roulette on reflectance (analog absorption)
        surv = keep & (rng.random(len(idx)) < refl_p)
        lost["absorbed"] += w[idx[keep & ~surv]].sum(); w[idx[keep & ~surv]] = 0
        p[idx] = Q + newd * 1e-6; d[idx] = newd
        alive[idx] = surv
    if out_x:
        X = np.concatenate(out_x); WT = np.concatenate(out_w)
    else:
        X = np.zeros(0); WT = np.zeros((0, 2))
    return X, WT, n, lost

BINS = np.arange(-23.0, 23.0001, 0.1)
XC = (BINS[:-1] + BINS[1:]) / 2
def profile(X, WT, n):
    """light per mm of ring, blurred by sigma = local wall thickness, then a 1 mm running mean; per emitted unit."""
    h = np.zeros(len(XC))
    if len(X):
        sig = np.maximum(WT[:, 1], 0.2)
        # blur each exit point: sample once per ray (cheap and unbiased)
        xb = X + rng.normal(0, 1, len(X)) * sig
        h, _ = np.histogram(xb, BINS, weights=WT[:, 0])
    h = h / n / 0.1
    k = np.ones(10) / 10
    return np.convolve(h, k, mode="same")

def evenness(prof, lim=deg2x(30.0)):
    m = np.abs(XC) <= lim
    return prof[m].max() / prof[m].min(), XC[m][prof[m].argmax()], XC[m][prof[m].argmin()]

LOG, RES = [], {}
def say(s): print(s); LOG.append(s)
cases = [("A chosen: baffles + window 1.2/0.45, LED 0.8 tall", dict(n=500000)),
         ("A2 the same, second random seed (noise check)", dict(n=500000)),
         ("B the same, LED 1.1 tall", dict(led_top=53.0, n=400000)),
         ("C plain: no baffles, uniform 1.0 window", dict(baffles=False, graded=False)),
         ("D baffles only, uniform 1.0 window", dict(graded=False)),
         ("E chosen + white solder mask, no tray floor", dict(white_mask=True, n=400000)),
         ("F chosen, roof 0.2 lower (foil 0.3 thick or plate sag)", dict(roof_z=53.3)),
         ("G chosen, dull white (walls 0.75, floor 0.65, foil 0.75)", dict(refl=dict(white=0.75, floor=0.65, foil=0.75)))]
per_led = {}
for name, kw in cases:
    profs = []; out = 0.0; lostsum = dict(gap=0.0, absorbed=0.0)
    for a in WHITE:
        X, WT, n, lost = run(a, **kw)
        pr = profile(X, WT, n); profs.append(pr); out += WT[:, 0].sum() / n / 4
        for k_ in lostsum: lostsum[k_] += lost[k_] / n / 4
    tot = sum(profs)
    ev, xmx, xmn = evenness(tot)
    per_led[name] = profs
    say("%-58s out %.1f %% of the LEDs' light; brightest/darkest %.2f (brightest at %+.1f mm, darkest at %+.1f mm); lost in gaps %.0f %%"
        % (name, 100 * out, ev, xmx, xmn, 100 * lostsum["gap"]))
    RES[name] = dict(out=out, evenness=ev, x_max=xmx, x_min=xmn, gap=lostsum["gap"])
# current share among the four whites of a group (one 10 mA port, 33 ohm ballasts)
say("\nCurrent share, four white LEDs on one 10 mA port with 33 ohm ballasts each (Vf scatter within a reel, est.):")
for dv in (0.03, 0.05, 0.10):
    evs = []
    for trial in range(2000):
        vf = rng.uniform(-dv, dv, 4)
        # I_i = (V - vf_i) / (33 + rd) with sum = 10 mA -> I_i = 2.5 mA + (mean(vf) - vf_i) / 68 ohm
        I = 2.5e-3 + (vf.mean() - vf) / 68.0
        I = np.clip(I, 0, None); I = I / I.sum() * 10e-3
        tot = sum(Ii / 2.5e-3 * pr for Ii, pr in zip(I, per_led[cases[0][0]]))
        evs.append(evenness(tot)[0])
    evs = np.array(evs)
    say("  Vf +-%.2f V: LED currents %.1f to %.1f mA possible; evenness median %.2f, 90th percentile %.2f, worst %.2f"
        % (dv, 2.5 - 2 * dv / 68 * 1e3 * 0.75, 2.5 + 2 * dv / 68 * 1e3 * 0.75, np.median(evs), np.percentile(evs, 90), evs.max()))
    RES["share_%.2f" % dv] = dict(median=float(np.median(evs)), p90=float(np.percentile(evs, 90)), worst=float(evs.max()))
# amber (single LED at -18 deg, no baffle in front, window 0.45 there)
X, WT, n, lost = run(-18.0)
pr = profile(X, WT, n); pk = pr.max(); half = XC[pr >= pk / 2]
say("\nAmber at -18 deg alone: %.1f %% of its light leaves; lit length at half brightness %.1f mm; peak per mm %.4f vs the white band's mean per LED %.4f"
    % (100 * WT[:, 0].sum() / n, half.max() - half.min(), pk, np.mean(sum(per_led[cases[0][0]])[np.abs(XC) < 18.9]) / 4))
RES["amber"] = dict(out=float(WT[:, 0].sum() / n), fwhm=float(half.max() - half.min()))
# luminance of the band at 2.5 mA (KT-0603W 360 mcd at 5 mA, 120 deg, R8): flux = pi * I for a Lambertian
for name in (cases[0][0], cases[1][0]):
    flux = 4 * math.pi * 0.180 * RES[name]["out"]
    area = 2.0 * 2 * deg2x(35.0) * (40.0 / 36.1) * 1e-6          # band 2.0 wide x the slot's outer length (r about 39)
    say("Luminance, %s: %.3f lm through %.0f mm2: %.0f cd/m2 at 2.5 mA; %.0f at 5 mA" % (name[:30], flux, area * 1e6, flux / area / math.pi, 2 * flux / area / math.pi))
    RES[name]["cd_m2_2p5mA"] = flux / area / math.pi
open(os.path.join(HERE, "hp_light_mc.txt"), "w").write("\n".join(LOG) + "\n")
json.dump(RES, open(os.path.join(HERE, "hp_light_mc.json"), "w"), indent=1)
