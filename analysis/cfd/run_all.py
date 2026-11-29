#!/usr/bin/env python3
"""
PanHalo V2 - run the whole CFD case matrix (at most N cases at a time) and collect results.

    python3 run_all.py                 # run every case that has no metrics.json yet (3 at a time)
    python3 run_all.py --only T_Q5 R_Q5
    python3 run_all.py --collect       # only rebuild results.json / results.md / summary figures
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

GAP_R = 16e-4 / (2 * math.pi * 0.140) * 1e3        # rim gap (mm) giving 16 cm2 for scheme R

# iteration schedules (SIMPLE iterations): fresh = full staged start, warm = continuation from the
# converged baseline on the identical mesh (only the operating-point BCs differ)
# Review: with the corrected h/s discretisation the 300/700/3x300/600 schedule (2500 it) was still drifting
# (face 65.6 C, 0.8 K pk-pk); a from-scratch run continued to 4300 it reproduced the re-converged
# baseline to 0.05 K, so fresh cases now get about 4200 iterations and 5 radiation updates.
FRESH = ['--it-start', '300', '--it-main', '1300', '--n-rad', '5', '--it-rad', '400', '--it-final', '600']
FINE = ['--it-start', '300', '--it-main', '1500', '--n-rad', '5', '--it-rad', '400', '--it-final', '600']
WARM = ['--init-from', 'T_Q5', '--it-main', '400', '--n-rad', '3', '--it-rad', '300', '--it-final', '600']

# listed in run-priority order (the long fine-mesh case is started early so that it overlaps the others)
MATRIX = [
    # name, parameter overrides, extra run_case options, one-line description
    ('T_Q5', {}, FRESH, 'baseline: scheme T, 5 L/s, pan 230 C, slot 4 mm, rim gap 0.75 mm'),
    ('T_Q5_fine', dict(refine=1.5), FINE, 'mesh refinement repeat of the baseline (all cell sizes / 1.5)'),
    ('T_Q7p5', dict(Q_Ls=7.5), WARM, 'scheme T, 7.5 L/s'),
    ('T_Q3', dict(Q_Ls=3.0), WARM, 'scheme T, 3 L/s'),
    ('R_Q5', dict(scheme='R', lift=round(GAP_R, 3)), FRESH, 'scheme R: no air-wash, 16 cm2 rim gap, 5 L/s'),
    ('T_Q5_slot3', dict(slot_h=3.0), FRESH, 'scheme T, air-wash slot 3 mm'),
    ('T_Q5_slot6', dict(slot_h=6.0), FRESH, 'scheme T, air-wash slot 6 mm'),
    ('T_Q5_pan180', dict(T_floor=180.0, T_wall=130.0), WARM, 'scheme T, pan floor 180 C (wall 130 C)'),
    ('T_Q5_pan260', dict(T_floor=260.0, T_wall=210.0), WARM, 'scheme T, pan floor 260 C (wall 210 C)'),
    ('T_Q5_gap0p25', dict(lift=0.25), FRESH, 'scheme T, rim leak gap 0.25 mm'),
    ('T_Q5_gap2', dict(lift=2.0), FRESH, 'scheme T, rim leak gap 2 mm'),
    ('T_Q7p5_lift40', dict(Q_Ls=7.5, lift=40.0), FRESH, 'lid lifted 40 mm, 7.5 L/s'),
    ('T_Q10_lift40', dict(Q_Ls=10.0, lift=40.0), FRESH, 'lid lifted 40 mm, 10 L/s'),
    ('T_Q5_norad', dict(radiation=False), FRESH, 'baseline without surface radiation (model sensitivity)'),
    ('T_Q5_laminar', dict(laminar=True), FRESH, 'baseline without turbulence model (model sensitivity)'),
]


def kv(d):
    return ['%s=%s' % (k, v) for k, v in d.items()]


PAT = '^%s .*run_case\\.py ' % sys.executable


def busy():
    """Names of the cases that have a run_case.py process (from this or any other launcher)."""
    r = subprocess.run(['pgrep', '-af', PAT], capture_output=True, text=True)
    return set(l.split()[3] for l in r.stdout.splitlines() if len(l.split()) > 3)


def n_active():
    return len(busy())


def pending(only, launched):
    out = []
    names = [m[0] for m in MATRIX]
    for name, over, opts, desc in sorted(MATRIX, key=lambda m: (only.index(m[0]) if only and m[0] in only else names.index(m[0]))):
        if only and name not in only:
            continue
        if name in launched or name in busy():
            continue
        done = os.path.join(HERE, 'cases', name, 'metrics.json')
        rl = os.path.join(HERE, 'cases', name + '.run.log')
        if not os.path.exists(done) and os.path.exists(rl) and 'stage end must be a multiple' in open(rl).read():
            opts = ['--avg-only', '--it-final', '600']       # crashed at the start of the averaging stage
        elif os.path.exists(done):
            if json.load(open(done)).get('fields', '').startswith('iteration-averaged'):
                continue
            # finished without the averaging stage: continue it with one averaging stage only
            opts = ['--avg-only', '--it-final', '600']
        if '--init-from' in opts:
            src = opts[opts.index('--init-from') + 1]
            sd = os.path.join(HERE, 'cases', src, 'metrics.json')
            if src in busy() or not os.path.exists(sd) or \
                    not json.load(open(sd)).get('fields', '').startswith('iteration-averaged'):
                continue          # wait for the averaged source case
        out.append((name, over, opts))
    return out


def run_matrix(only, jobs, extra):
    launched = {}
    while True:
        for name, (proc, log, t0) in list(launched.items()):
            if proc.poll() is not None and not log.closed:
                log.close()
                print('finished %s rc=%d (%.0f s)' % (name, proc.returncode, time.time() - t0), flush=True)
        todo = pending(only, set(n for n, (pr, lg, t0) in launched.items() if pr.poll() is None or pr.returncode != 0))
        if not todo and n_active() == 0:
            break
        if todo and n_active() < jobs:
            name, over, opts = todo[0]
            avg_only = '--avg-only' in opts
            log = open(os.path.join(HERE, 'cases', name + '.run.log'), 'a' if avg_only else 'w')
            cmd = [sys.executable, os.path.join(HERE, 'run_case.py'), name] + kv(over) + ([] if avg_only else ['--fresh']) + opts + extra
            launched[name] = (subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT), log, time.time())
            print('started %s %s' % (name, ' '.join(opts)), flush=True)
            time.sleep(3)
            continue
        time.sleep(10)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', nargs='*')
    ap.add_argument('--jobs', type=int, default=2)
    ap.add_argument('--collect', action='store_true')
    ap.add_argument('extra', nargs='*', help='extra options passed to run_case.py (after --)')
    a = ap.parse_args()
    if not a.collect:
        run_matrix(a.only, a.jobs, a.extra)
    import phsummary
    phsummary.collect()
