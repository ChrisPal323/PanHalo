"""light_mc_tune.py: tuning of the window's dips for the closing design (uses light_mc_closing.run_c unchanged).
Run: python3 proto/docs/r4/head/light_mc_tune.py  -> light_mc_tune.txt   (about 5 minutes)
Opaque baffles (tray baffles with aluminium foil tape on their window side, to z 53.4) or black cap shutters change the
balance: with 0.30 mm dips the GAPS become the brightest places (case S2 and K of light_mc_closing.txt). This finds the
dip thickness at which the band is most even in the model."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "light_mc_closing.py")).read()
exec(src[:src.index("LOG, RES = [], {}")])
rng = np.random.default_rng(23)
LOG = []
def say(s): print(s, flush=True); LOG.append(s)
cases = [("T1 foil-backed baffles to 53.4, dips 0.45 +-12", dict(mode="slot", z_wall=53.4, t_gap=0.45)),
         ("T2 foil-backed baffles to 53.4, dips 0.60 +-12", dict(mode="slot", z_wall=53.4, t_gap=0.60)),
         ("T3 foil-backed baffles to 53.4, dips 0.80 +-12", dict(mode="slot", z_wall=53.4, t_gap=0.80)),
         ("T4 foil-backed baffles to 53.4, dips 0.60 +-12, LEDs 1.1 tall", dict(mode="slot", z_wall=53.4, t_gap=0.60, led_top=53.0)),
         ("T5 foil-backed baffles to 53.4, dips 0.60 +-12, roof 0.2 lower", dict(mode="slot", z_wall=53.4, t_gap=0.60, roof_z=53.3)),
         ("T6 foil-backed baffles to 53.4, dips 0.60 +-12, dull white", dict(mode="slot", z_wall=53.4, t_gap=0.60, refl=dict(white=0.75, board=0.70, foil=0.75))),
         ("T7 plain white baffles (T 0.29) to 53.4, dips 0.60 +-12", dict(mode="slot", z_wall=53.4, t_gap=0.60, baffle_T=0.289))]
per = {}
for name, kw in cases:
    profs, out = [], 0.0
    for a in WHITE:
        X, WT, n, lost = run_c(a, n=120000, **kw)
        profs.append(profile(X, WT, n)); out += WT[:, 0].sum() / n / 4
    ev, xmx, xmn = evenness(sum(profs)); per[name] = profs
    say("%-64s out %.1f %%; brightest/darkest %.2f (brightest at %+.1f mm, darkest at %+.1f mm)" % (name, 100 * out, ev, xmx, xmn))
base = per[cases[1][0]]
for I_mean, R_br in ((2.5e-3, 68.0), (5.0e-3, 136.0)):
    evs = []
    for _ in range(1000):
        vf = rng.uniform(-0.05, 0.05, 4)
        I = I_mean + (vf.mean() - vf) / R_br; I = np.clip(I, 0, None); I = I / I.sum() * 4 * I_mean
        evs.append(evenness(sum(Ii / I_mean * pr for Ii, pr in zip(I, base)))[0])
    evs = np.array(evs)
    say("T2 with the four whites sharing one port, %.1f mA per LED: median %.2f, 90th percentile %.2f" % (I_mean * 1e3, np.median(evs), np.percentile(evs, 90)))
flux = 4 * math.pi * 0.180 * sum(WT[:, 0].sum() for WT in []) if False else None
np.save(os.path.join(HERE, "light_mc_tune_profiles.npy"), np.array([sum(per[c[0]]) for c in cases]))
open(os.path.join(HERE, "light_mc_tune.txt"), "w").write("\n".join(LOG) + "\n")
