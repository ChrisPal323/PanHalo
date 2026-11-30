"""hp_light_variants.py: other window gradings (1.0 = about what the slot gives at the r 37.8 face: 0.68 to 1.32 square to the chamfer) tried in my Monte Carlo (uses the model of hp_light_mc.py unchanged).
Run: python3 proto/docs/r4/review/head_physics/hp_light_variants.py   -> hp_light_variants.txt"""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "hp_light_mc.py")).read()
exec(src[:src.index("LOG, RES = [], {}")])
LOG = []
def thick_v(t_led, t_gap, half):
    def f(xmm, graded=True, **kw):
        d = np.degrees(xmm / R_LED); t = np.full_like(xmm, t_led)
        for c in (-18.0, 18.0):
            u = np.abs(d - c); m = u < half
            t[m] = t_led - (t_led - t_gap) * 0.5 * (1 + np.cos(np.pi * u[m] / half))
        return t
    return f
for t_led, t_gap, half in ((1.2, 0.45, 10.0), (1.6, 0.45, 12.0), (1.6, 0.30, 12.0), (2.0, 0.30, 12.0), (1.0, 0.45, 10.0), (1.0, 0.30, 12.0)):
    globals()["thick"] = thick_v(t_led, t_gap, half)
    for led_top, wm in ((52.7, False), (53.0, False), (52.7, True)):
        if wm and t_led not in (1.0,): continue
        profs, out = [], 0.0
        for a in WHITE:
            X, WT, n, lost = run(a, n=300000, led_top=led_top, white_mask=wm)
            profs.append(profile(X, WT, n)); out += WT[:, 0].sum() / n / 4
        ev = evenness(sum(profs))
        s = "window %.1f in front of whites, %.2f at the dips, ramp +-%.0f deg, LED top %.1f%s: out %.1f %%, brightest/darkest %.2f" % (t_led, t_gap, half, led_top, ", white mask" if wm else "", 100 * out, ev[0])
        print(s); LOG.append(s)
open(os.path.join(HERE, "hp_light_variants.txt"), "w").write("\n".join(LOG) + "\n")
