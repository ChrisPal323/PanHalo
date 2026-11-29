#!/usr/bin/env python3
"""
PanHalo V2 - case matrix on the FINAL geometry (cases/final_*), at most 2 solver processes at a time
(the machine is shared with a render job).

    python3 run_final.py                       # run what is not finished, in priority order
    python3 run_final.py --only final_Q3 final_Q6
"""
import argparse
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

FRESH = ['--fresh', '--it-start', '300', '--it-main', '1300', '--n-rad', '5', '--it-rad', '400', '--it-final', '600']
WARM = ['--init-from', 'final_Q4', '--it-main', '400', '--n-rad', '3', '--it-rad', '300', '--it-final', '600']
WARM_LONG = ['--init-from', 'final_Q4', '--it-main', '700', '--n-rad', '3', '--it-rad', '300', '--it-final', '600']

# priority order (task list): Medium, Low, High, Medium leaky seat, Medium 260 C pan, exterior; then fix studies
MATRIX = [
    ('final_Q4', dict(), FRESH, 'Medium 4 L/s, seated rim (0.1 L/s seepage), pan 230 / 180 C'),
    ('final_Q3', dict(Q_Ls=3.0), WARM, 'Low 3 L/s'),
    ('final_Q6', dict(Q_Ls=6.0), WARM, 'High 6 L/s'),
    ('final_Q4_leaky', dict(seep_mode='gap'), WARM_LONG, 'Medium, leaky seat: 0.75 mm gap all round, open to the room'),
    ('final_Q4_pan260', dict(T_floor=260.0, T_wall=210.0), WARM, 'Medium, pan floor 260 C (wall 210 C)'),
    ('final_ext', None, ['--from', 'final_Q4', '--it', '3000', '--fresh'], 'exterior: room air above the lid, Medium'),
]
FIXES = {
    'final_Q4_lip': (dict(cap_lip=10.0), FRESH, 'fix study: cap lip (slot floor) extended 10 mm beyond r 72 parallel to the glass, overhanging the band'),
    'final_Q4_band205': (dict(band_top=-20.5, gap_top=-20.5), FRESH, 'fix study: band top lowered to z -20.5 (as CAD v3)'),
    'final_Q4_lipband': (dict(cap_lip=10.0, band_top=-26.0, gap_top=-26.0, band_rows=2, vf_ng=3, vf_nphi=96),
                         ['--fresh', '--it-start', '300', '--it-main', '1000', '--n-rad', '4', '--it-rad', '400', '--it-final', '600'],
                         'fix study: 10 mm cap lip + band only from z -26 to -33 (2 rows, 40 % open); view factors 3 x 96 quadrature '
                         '(gap behind the band also closed above z -26: pack loss not representative)'),
}


def done(name):
    f = os.path.join(HERE, 'cases', name, 'metrics.json')
    return os.path.exists(f)


def busy_names():
    r = subprocess.run(['pgrep', '-af', '(run_case|ext_case)\\.py'], capture_output=True, text=True)
    out = set()
    for l in r.stdout.splitlines():
        t = l.split()
        for i, x in enumerate(t):
            if x.endswith('run_case.py') or x.endswith('ext_case.py'):
                if i + 1 < len(t):
                    out.add(t[i + 1])
    return out


def cmd_for(name, over, opts):
    if name == 'final_ext':
        return [PY, os.path.join(HERE, 'ext_case.py'), name] + opts
    kv = ['geom=final'] + ['%s=%s' % (k, v) for k, v in over.items()]
    return [PY, os.path.join(HERE, 'run_case.py'), name] + kv + opts + ['--no-figs']


def main(only, jobs, fixes):
    mat = list(MATRIX) + [(k, v[0], v[1], v[2]) for k, v in FIXES.items() if k in fixes]
    if only:
        mat = [m for m in mat if m[0] in only]
    procs = {}
    skipped = set()
    while True:
        for n, (pr, lg) in list(procs.items()):
            if pr.poll() is not None and not lg.closed:
                lg.close()
                print('%s finished rc=%d' % (n, pr.returncode), flush=True)
        busy = busy_names()
        todo = []
        for name, over, opts, desc in mat:
            if done(name) or name in busy or name in procs:
                continue
            if os.path.isdir(os.path.join(HERE, 'cases', name)):
                # a directory without metrics.json and without a running process: never delete it
                # automatically (fields may be fine and only the post-processing failed); report and skip
                if name not in skipped:
                    print('%s: directory exists without metrics.json and no process; skipped (use run_case.py --post-only)' % name, flush=True)
                    skipped.add(name)
                continue
            need = 'final_Q4' if ('--init-from' in opts or name == 'final_ext') else None
            if need and (not done(need) or need in busy):
                continue
            todo.append((name, over, opts))
        if not todo and not busy and not any(pr.poll() is None for pr, lg in procs.values()):
            break
        if todo and len(busy) < jobs:
            name, over, opts = todo[0]
            lg = open(os.path.join(HERE, 'cases', name + '.run.log'), 'w')
            procs[name] = (subprocess.Popen(cmd_for(name, over, opts), stdout=lg, stderr=subprocess.STDOUT, cwd=HERE), lg)
            print('started %s' % name, flush=True)
            time.sleep(5)
            continue
        time.sleep(15)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', nargs='*')
    ap.add_argument('--jobs', type=int, default=2)
    ap.add_argument('--fixes', nargs='*', default=[])
    a = ap.parse_args()
    main(a.only, a.jobs, a.fixes)
