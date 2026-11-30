"""light_mc_six_white.py: the light's evenness with ALL EIGHTEEN LEDs WHITE (brief 10.35 item 2).
Run:  python3 proto/docs/r4/head/light_mc_six_white.py      (about 3 minutes; numpy only)
Writes light_mc_six_white.txt and light_mc_six_white.json next to this file.

A copy of light_mc_closing.py and light_mc_tune.py (unchanged, read and executed from their own files; nothing in them is
edited) with what brief 10.35 changes:
- six white LEDs per group, at the board's places: -30, -18, -6, 6, 18, 30 deg from the group's centre (12 deg = 7.6 mm at
  r 36.1). The front group's second LED D14 sits at 249 deg (-21 from 270), not 252: case W6 checks that group;
- white solder mask (floor z 51.9, reflectance 0.80, est.), walls and baffles to z 53.4, as revision B;
- a baffle before EVERY LED (six per group). Its length along the ring is the variable: 6.0 (revision B), 5.0, 4.0 mm;
- no dips at +-18 deg (there is no amber or red LED any more). The window is either even (the slot's real thickness,
  0.68 to 1.81 square to the chamfer) or gently graded with the LEDs' 12 deg period: a cosine cap t_gap .. t_led, thick in
  front of each LED and thin between;
- the evenness is taken as in both earlier models: brightest / darkest between the outer LEDs (+-30 deg) after a 1 mm
  running mean. Everything is an estimate (a ratio study), as in the originals.
"""
import os, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "light_mc_closing.py")).read()
src = src[:src.rindex("LOG, RES = [], {}")]
src = src.replace("leds = [deg2x(a) for a in (-30, -18, -6, 6, 18, 30)]", "leds = [deg2x(a) for a in LEDS]")
src = src.replace("baf = [(np.array([deg2x(a) - 3.0, Y_BAF[0], z_fl]), np.array([deg2x(a) + 3.0, Y_BAF[1], z_wall])) for a in WHITE]",
                  "baf = [(np.array([deg2x(a) - BHL, Y_BAF[0], z_fl]), np.array([deg2x(a) + BHL, Y_BAF[1], z_wall])) for a in WHITE]")
assert "LEDS]" in src and "BHL" in src, "light_mc_closing.py changed: patch points not found"
LEDS = (-30.0, -18.0, -6.0, 6.0, 18.0, 30.0)
BHL = 3.0
GRADE = None
exec(src)
rng = np.random.default_rng(35)
PITCH = 12.0


def prof_dips(xmm, t_gap, half):            # replaces the closing script's dips: even (99 = no cap) or graded with the LED period
    if GRADE is None:
        return np.full_like(xmm, 99.0)
    t_led, t_low = GRADE
    d = np.degrees(xmm / R_LED)
    ph = np.cos(np.radians(d - LEDS[0]) * 360.0 / PITCH) if LEDS == (-30.0, -18.0, -6.0, 6.0, 18.0, 30.0) else np.max(
        [np.cos(np.clip(np.radians(d - a) * 360.0 / PITCH, -math.pi, math.pi)) for a in LEDS], axis=0)
    return t_low + (t_led - t_low) * 0.5 * (1 + ph)


LOG, RES = [], {}
def say(s): print(s, flush=True); LOG.append(s)
say("Light along one lit segment with SIX WHITE LEDs (brief 10.35; the physics review's model as in light_mc_closing.py; white mask; est.)")
N = 100000
cases = [
    ("W0 baffles 6.0 long (rev B), T 0.29, walls 53.4, window even (slot)", dict(bhl=3.0, grade=None, kw=dict(baffle_T=0.289))),
    ("W1 baffles 5.0 long, T 0.29, window even", dict(bhl=2.5, grade=None, kw=dict(baffle_T=0.289))),
    ("W2 baffles 4.0 long, T 0.29, window even", dict(bhl=2.0, grade=None, kw=dict(baffle_T=0.289))),
    ("W3 baffles 5.0 long, foil-backed (opaque), window even", dict(bhl=2.5, grade=None, kw=dict())),
    ("W4 baffles 5.0 long, T 0.29, window graded 1.2 / 0.8 (12 deg)", dict(bhl=2.5, grade=(1.2, 0.8), kw=dict(baffle_T=0.289))),
    ("W5 baffles 5.0 long, T 0.29, window graded 1.0 / 0.6 (12 deg)", dict(bhl=2.5, grade=(1.0, 0.6), kw=dict(baffle_T=0.289))),
    ("W6 as W1, front group (D14 at -21 deg)", dict(bhl=2.5, grade=None, kw=dict(baffle_T=0.289), leds=(-30.0, -21.0, -6.0, 6.0, 18.0, 30.0))),
    ("W7 as W1, LEDs 1.1 tall", dict(bhl=2.5, grade=None, kw=dict(baffle_T=0.289, led_top=53.0))),
    ("W8 as W1, dull white (walls 0.75, mask 0.70, foil 0.75)", dict(bhl=2.5, grade=None, kw=dict(baffle_T=0.289, refl=dict(white=0.75, board=0.70, foil=0.75)))),
    ("W9 no baffles, window even", dict(bhl=0.0, grade=None, kw=dict(), nobaf=True)),
]
per = {}
for name, c in cases:
    LEDS = c.get("leds", (-30.0, -18.0, -6.0, 6.0, 18.0, 30.0))
    WHITE = [] if c.get("nobaf") else list(LEDS)
    BHL, GRADE = c["bhl"], c["grade"]
    profs, out = [], 0.0
    lostsum = dict(gap=0.0, absorbed=0.0, edge=0.0)
    for a in LEDS:
        X, WT, n, lost = run_c(a, mode="slot", n=N, z_wall=53.4, **c["kw"])
        profs.append(profile(X, WT, n)); out += WT[:, 0].sum() / n / len(LEDS)
        for k_ in lostsum: lostsum[k_] += lost[k_] / n / len(LEDS)
    ev, xmx, xmn = evenness(sum(profs))
    per[name] = profs
    say("%-70s out %.1f %%; brightest/darkest %.2f (brightest at %+.1f mm, darkest at %+.1f mm); lost in gaps %.0f %%, past the board's edge %.0f %%"
        % (name, 100 * out, ev, xmx, xmn, 100 * lostsum["gap"], 100 * lostsum["edge"]))
    RES[name] = dict(out=out, evenness=ev, x_max=float(xmx), x_min=float(xmn))
best = min((k for k in RES if not k.startswith("W9") and not k.startswith("W6") and not k.startswith("W7") and not k.startswith("W8")), key=lambda k: RES[k]["evenness"])
say("\nMost even of W0 to W5 in this model: %s (%.2f to 1)" % (best, RES[best]["evenness"]))
say("Six white LEDs on one port (Vf +-0.05 V within one reel, est.; the closing script's method): evenness of %s, 2000 draws" % best[:2])
base = per[best]
LEDS = (-30.0, -18.0, -6.0, 6.0, 18.0, 30.0)
for I_mean, R_br in ((2.5e-3, 68.0), (5.0e-3, 136.0)):
    evs = []
    for _ in range(2000):
        vf = rng.uniform(-0.05, 0.05, 6)
        I = I_mean + (vf.mean() - vf) / R_br; I = np.clip(I, 0, None); I = I / I.sum() * 6 * I_mean
        evs.append(evenness(sum(Ii / I_mean * pr for Ii, pr in zip(I, base)))[0])
    evs = np.array(evs)
    say("  %.1f mA per LED: median %.2f, 90th percentile %.2f, worst %.2f" % (I_mean * 1e3, np.median(evs), np.percentile(evs, 90), evs.max()))
    RES["share_%.1fmA" % (I_mean * 1e3)] = dict(median=float(np.median(evs)), p90=float(np.percentile(evs, 90)), worst=float(evs.max()))
for nm in (best,):
    flux = 4 * math.pi * 0.180 * RES[nm]["out"] * 6 / 4
    area = 2.0 * 2 * deg2x(35.0) * (40.0 / 36.1) * 1e-6
    say("Band luminance (%s, six LEDs): %.0f cd/m2 at 2.5 mA per LED (KT-0603W 360 mcd at 5 mA, R8; Lambertian; est.)" % (nm[:2], flux / area / math.pi))
np.save(os.path.join(HERE, "light_mc_six_white_profiles.npy"), np.array([sum(per[c[0]]) for c in cases]))
open(os.path.join(HERE, "light_mc_six_white.txt"), "w").write("\n".join(LOG) + "\n")
json.dump(RES, open(os.path.join(HERE, "light_mc_six_white.json"), "w"), indent=1)
