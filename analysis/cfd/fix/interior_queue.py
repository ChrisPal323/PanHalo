#!/usr/bin/env python3
"""
PanHalo V2 - INTERIOR fix study: case matrix and a small queue (at most -j solver processes of this study at a
time, each started with nice).  Cases live in fix/cases/fix_int_*.

    python3 interior_queue.py fix_int_base fix_int_noz3 -j 2
    python3 interior_queue.py --list
"""
import argparse
import os
import subprocess
import sys
import time

FIX = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(FIX, 'cases')
PY = sys.executable

FRESH = ['--fresh', '--it-start', '300', '--it-main', '1300', '--n-rad', '5', '--it-rad', '400', '--it-final', '600']


# ladder variants after the baseline: initial fields mapped from the converged baseline (same document frame), second
# order from the start; the baseline itself and the winner's checks start from rest / hot / short-circuited fields
MAPPED = ['--fresh', '--map-from', 'fix_int_base', '--skip-first-order', '--it-main', '1500', '--n-rad', '5', '--it-rad', '400', '--it-final', '600']


def warm(src):
    return ['--init-from', src, '--it-main', '600', '--n-rad', '3', '--it-rad', '300', '--it-final', '600']


# name: (parameter overrides, options, description, prerequisite case or None)
MATRIX = {
    'fix_int_base': (dict(variant='baseline'), FRESH,
                     'Baseline 10.2: 2.0 mm nozzle at r 76, solid drum to z -36, flange r 64-74, perforated cone (64,-36)-(60,-43), dish r < 60', None),
    'fix_int_noz3': (dict(variant='nozzle 3.0 mm', noz_gap=3.0), FRESH, '3.0 mm nozzle (otherwise baseline)', None),
    'fix_int_noz15': (dict(variant='nozzle 1.5 mm', noz_gap=1.5), MAPPED, '1.5 mm nozzle (fallback 10.4.2)', 'fix_int_base'),
    'fix_int_step50': (dict(variant='step at r 50', step_r=50.0), FRESH, 'perforated step moved inboard: cone (50,-36)-(46,-43), flange r 50-74 (fallback 10.4.1)', None),
    'fix_int_step40': (dict(variant='step at r 40', step_r=40.0), MAPPED, 'perforated step at r 40: cone (40,-36)-(36,-43), flange r 40-74 (fallback 10.4.1)', 'fix_int_base'),
    'fix_int_lip8': (dict(variant='lip 8 mm longer', lip_r=84.0, taper_r0=76.0, taper_r1=81.5), MAPPED,
                     'cap lip 8 mm longer: slot held at 4.5 mm normal gap to r 76, taper to the 2.0 mm land r 81.5-84 (fallback 10.4.3)', 'fix_int_base'),
    'fix_int_ring': (dict(variant='hole ring r 118', ring_r=118.0, ring_n=12, ring_d=10.0), MAPPED,
                     'baseline + 12 holes 10 mm through the glass at r 118 (annular opening of the vena-contracta area, Cd 0.65) (fallback 10.4.4)', 'fix_int_base'),
}


LONG = ['--it-start', '300', '--it-main', '2700', '--n-rad', '8', '--it-rad', '400', '--it-final', '600']


def add_checks(w):
    """Winner checks: hysteresis from a still hot dome and from a short-circuited field, finer mesh, Low and High."""
    over, opts, desc, pre = MATRIX[w]
    MATRIX[w + '_hot'] = (dict(over), ['--fresh', '--T-init', '150'] + LONG,
                          desc + '; hysteresis check: started from a still, hot dome (gas 150 C, at rest)', w)
    MATRIX[w + '_sc'] = (dict(over), ['--fresh', '--map-from', os.path.join(os.path.dirname(FIX), 'cases', 'final_Q4'), '--skip-first-order',
                                      '--it-main', '3000', '--n-rad', '8', '--it-rad', '400', '--it-final', '600'],
                         desc + '; hysteresis check: started from the short-circuited field of the failed final geometry (final_Q4, mapped)', w)
    MATRIX[w + '_fine'] = (dict(over, refine=1.5), ['--fresh', '--map-from', w, '--skip-first-order', '--it-main', '2000', '--n-rad', '6',
                                                    '--it-rad', '400', '--it-final', '600'],
                           desc + '; mesh check: every cell size / 1.5 (also the cell counts across the nozzle and seat slit x 1.5)', w)
    MATRIX[w + '_Q3'] = (dict(over, Q_Ls=3.0), ['--init-from', w, '--it-main', '1500', '--n-rad', '4', '--it-rad', '400', '--it-final', '600'],
                         desc + '; Low 3 L/s (warm start)', w)
    MATRIX[w + '_Q6'] = (dict(over, Q_Ls=6.0), ['--init-from', w, '--it-main', '1500', '--n-rad', '4', '--it-rad', '400', '--it-final', '600'],
                         desc + '; High 6 L/s (warm start)', w)


def add_decision_cases():
    """Lead ruling (coordinator message): decide base vs step at r 50 on hysteresis, glass wash, Low and the 10 in pan;
    report the effect of a 2 mm lower flange."""
    add_checks('fix_int_step50')
    b = MATRIX['fix_int_base']
    MATRIX['fix_int_base_Q3'] = (dict(b[0], Q_Ls=3.0), ['--init-from', 'fix_int_base', '--it-main', '1500', '--n-rad', '4', '--it-rad', '400', '--it-final', '600'],
                                 b[2] + '; Low 3 L/s (warm start)', 'fix_int_base')
    for w in ('fix_int_step50', 'fix_int_base'):
        o = MATRIX[w]
        MATRIX[w + '_10in'] = (dict(o[0], pan_rim_r=128.0, R_floor=101.0),
                               ['--fresh', '--map-from', w, '--skip-first-order', '--it-main', '2000', '--n-rad', '6', '--it-rad', '400', '--it-final', '600'],
                               o[2] + '; 10 in pan seated at r 128 (floor r 101, estimate), same seat plane z -73', w)
    o = MATRIX['fix_int_step50']
    MATRIX['fix_int_step50_fl38'] = (dict(o[0], flange_z=-38.0, step_dz=5.0),
                                     ['--fresh', '--map-from', 'fix_int_step50', '--skip-first-order', '--it-main', '2000', '--n-rad', '6', '--it-rad', '400', '--it-final', '600'],
                                     o[2] + '; flange 2 mm lower (z -38/-37, dirty plenum 6 mm), cone (50,-38)-(46,-43)', 'fix_int_step50')


def add_lead_cases():
    """Lead engineer, 23 Nov 13:35 (see 00_LEAD_RULING_READ_ME.md): the inboard step keeps the glass washed
    (fume at the glass about 2 % of the exhaust level against about 90 % for the baseline and the 1.5 mm nozzle),
    but the 4 mm wide cone of fix_int_step50 costs about 11 Pa.  fix_int_step50w keeps the cone's top edge at r 50
    and widens it inward to r 41: cone (50,-36)-(41,-43), about 32.6 cm2 gross, dish r < 41."""
    add_decision_cases()
    o = MATRIX['fix_int_step50']
    MATRIX['fix_int_step50w'] = (dict(o[0], variant='step at r 50, wide cone', step_dr=9.0),
                                 ['--fresh', '--map-from', 'fix_int_step50', '--skip-first-order', '--it-main', '2000', '--n-rad', '6', '--it-rad', '400', '--it-final', '600'],
                                 'perforated step inboard with a wider cone: (50,-36)-(41,-43), flange r 50-74, dish r < 41 (lead ruling 13:35)', 'fix_int_step50')


def done(name):
    return os.path.exists(os.path.join(CASES, name, 'metrics.json'))


def busy_names():
    r = subprocess.run(['pgrep', '-af', 'interior_run\\.py'], capture_output=True, text=True)
    out = set()
    for l in r.stdout.splitlines():
        t = l.split()
        for i, x in enumerate(t):
            if x.endswith('interior_run.py') and i + 1 < len(t):
                out.add(t[i + 1])
    return out


def cmd_for(name):
    over, opts, desc, pre = MATRIX[name]
    kv = ['%s=%s' % (k, v) for k, v in over.items() if k != 'variant'] + ['variant=%s' % over.get('variant', name).replace(' ', '_')]
    return ['nice', '-n', '10', PY, os.path.join(FIX, 'interior_run.py'), name] + kv + opts


def main(names, jobs):
    procs = {}
    while True:
        for n, (pr, lg) in list(procs.items()):
            if pr.poll() is not None and not lg.closed:
                lg.close()
                print('%s finished rc=%d %s' % (n, pr.returncode, time.strftime('%H:%M')), flush=True)
        busy = busy_names()
        todo = []
        for name in names:
            if done(name) or name in busy or name in procs:
                continue
            pre = MATRIX[name][3]
            if pre and (not done(pre)):
                continue
            todo.append(name)
        running = [n for n, (pr, lg) in procs.items() if pr.poll() is None]
        failed = [n for n, (pr, lg) in procs.items() if pr.poll() not in (None, 0)]
        if all(done(n) or n in failed for n in names) and not running:
            break
        if todo and len(busy) < jobs:
            name = todo[0]
            lg = open(os.path.join(CASES, name + '.run.log'), 'w')
            procs[name] = (subprocess.Popen(cmd_for(name), stdout=lg, stderr=subprocess.STDOUT, cwd=FIX), lg)
            print('started %s %s' % (name, time.strftime('%H:%M')), flush=True)
            time.sleep(10)
            continue
        time.sleep(20)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('names', nargs='*')
    ap.add_argument('-j', '--jobs', type=int, default=2)
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--winner', default=None, help='add the winner checks (NAME_hot, NAME_sc, NAME_fine, NAME_Q3, NAME_Q6)')
    a = ap.parse_args()
    print('LEAD ENGINEER RULING: read /home/user/panhalo/analysis/cfd/fix/00_LEAD_RULING_READ_ME.md before starting or interpreting any case', flush=True)
    if a.winner == 'lead':
        add_lead_cases()
    elif a.winner == 'decision':
        add_decision_cases()
    elif a.winner:
        add_checks(a.winner)
    if a.list:
        for k, v in MATRIX.items():
            print('%-18s %s%s' % (k, v[2], '  [done]' if done(k) else ''))
        sys.exit(0)
    main(a.names, a.jobs)
