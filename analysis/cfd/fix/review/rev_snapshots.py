#!/usr/bin/env python3
"""Independent review (2026-11-23): log the instantaneous state of a running interior case at every time it writes
(jet attachment, glass fume and temperature, dome fume, fresh-air reach), so that a case without a steady fixed point
(the laminar bracket) can be reported as a range.  Usage: rev_snapshots.py CASE  (runs until the case has metrics.json)."""
import json, os, sys, time
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import interior_run; interior_run.install()
import interior_post, phfoam
case = sys.argv[1]
cdir = os.path.join(FIX, 'cases', case)
out = os.path.join(FIX, 'review', 'snapshots_%s.json' % case)
log = json.load(open(out)) if os.path.exists(out) else []
seen = set(x['time'] for x in log)
KEYS = ('walljet_attached_to_r_mm', 's_glass_areaavg', 's_glass_max', 'T_glass_areaavg_C', 'T_glass_max_C', 's_dome_volavg', 'Q_effective_dome_Ls',
        'dewpoint_dome_mean_C', 'makeup_frac_beyond_r120_pct', 'makeup_frac_below_dish_pct', 'makeup_zmin_lowest_mm', 'short_circuit_pct',
        'T_exhaust_massavg_C', 'T_dome_volavg_C', 'p_dome_volavg_Pa', 'energy_imbalance_pct', 'scalar_imbalance_pct')
while True:
    done = os.path.exists(os.path.join(cdir, 'metrics.json'))
    try:
        td = phfoam.latest_time(cdir)
    except Exception:
        td = None
    if td and td not in seen and td != '0' and int(float(td)) % 200 == 0 and os.path.exists(os.path.join(cdir, td, 'U')):
        time.sleep(20)       # let the solver finish writing
        try:
            p = interior_run.load_params(cdir)
            m = interior_post.metrics(cdir, p, td, False)
            log.append(dict(time=td, **{k: m.get(k) for k in KEYS}))
            seen.add(td)
            json.dump(log, open(out, 'w'), indent=1, default=float)
            print(td, {k: round(m[k], 3) for k in KEYS if isinstance(m.get(k), float)}, flush=True)
        except Exception as ex:   # noqa: BLE001
            print('snapshot at', td, 'failed:', ex, flush=True)
            seen.add(td)
    if done:
        break
    time.sleep(15)
