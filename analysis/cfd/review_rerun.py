#!/usr/bin/env python3
"""
PanHalo V2 - independent review: re-converge every finished case with the corrected energy / fume
scalar discretisation (phcase.py: linearUpwind for h and s, no under-relaxation of h and s), see the
"Review log" section of README.md.

Each case continues from its own final fields (identical mesh and parameters, read from the case's
params.json) with 600 second-order iterations, 2 radiation updates of 300 iterations each and a new
600-iteration averaging stage.  The previous metrics.json is kept as metrics_prereview.json.
One extra case, _review_T_Q5_fresh, recomputes the baseline from scratch with the corrected
schemes (no warm start) to show that the result does not depend on the iteration history.

    python3 review_rerun.py                # all cases, at most 3 solver processes
    python3 review_rerun.py T_Q5 R_Q5      # only these
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import phgeom  # noqa: E402
from run_all import MATRIX  # noqa: E402

CASES = os.path.join(HERE, 'cases')
CONT = ['--it-main', '600', '--n-rad', '2', '--it-rad', '300', '--it-final', '600']
FRESH = ['--fresh', '--it-start', '300', '--it-main', '700', '--n-rad', '3', '--it-rad', '300', '--it-final', '600', '--no-figs']


def overrides(case):
    p = json.load(open(os.path.join(CASES, case, 'params.json')))
    return ['%s=%s' % (k, json.dumps(v) if isinstance(v, dict) else v)
            for k, v in sorted(p.items()) if phgeom.DEFAULTS.get(k) != v]


def jobs(only):
    out = []
    names = [m[0] for m in MATRIX if os.path.exists(os.path.join(CASES, m[0], 'metrics.json'))]
    # longest (refined mesh) first
    names.sort(key=lambda n: (n != 'T_Q5_fine', n != 'T_Q5'))
    for n in names:
        if only and n not in only:
            continue
        out.append((n, overrides(n) + CONT))
    if not only or '_review_T_Q5_fresh' in only:
        out.insert(2, ('_review_T_Q5_fresh', FRESH))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('only', nargs='*')
    ap.add_argument('--jobs', type=int, default=3)
    a = ap.parse_args()
    pre = os.path.join(HERE, 'results_prereview.json')
    if not os.path.exists(pre) and os.path.exists(os.path.join(HERE, 'results.json')):
        shutil.copy(os.path.join(HERE, 'results.json'), pre)
    todo = jobs(a.only)
    running = {}
    while todo or running:
        for n, (pr, fh, t0) in list(running.items()):
            if pr.poll() is not None:
                fh.close()
                print('finished %s rc=%d (%.0f s)' % (n, pr.returncode, time.time() - t0), flush=True)
                del running[n]
        while todo and len(running) < a.jobs:
            n, opts = todo.pop(0)
            mf = os.path.join(CASES, n, 'metrics.json')
            if os.path.exists(mf) and not os.path.exists(os.path.join(CASES, n, 'metrics_prereview.json')):
                shutil.copy(mf, os.path.join(CASES, n, 'metrics_prereview.json'))
            fresh = '--fresh' in opts
            fh = open(os.path.join(CASES, n + '.run.log'), 'w' if fresh else 'a')
            fh.write('\n=== review re-run %s with corrected h/s discretisation: %s\n' % (time.strftime('%Y-%m-%d %H:%M'), ' '.join(opts)))
            fh.flush()
            cmd = [sys.executable, os.path.join(HERE, 'run_case.py'), n] + opts
            running[n] = (subprocess.Popen(cmd, stdout=fh, stderr=subprocess.STDOUT, cwd=HERE), fh, time.time())
            print('started %s %s' % (n, ' '.join(opts)), flush=True)
        time.sleep(10)
    import phsummary
    phsummary.collect()


if __name__ == '__main__':
    main()
