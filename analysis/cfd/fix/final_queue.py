#!/usr/bin/env python3
"""
PanHalo V2 - COUPLED FINAL runs: a small job queue (at most -j OpenFOAM cases at a time on the whole machine,
counting every interior or exterior driver of the CFD studies; each solver runs under nice).

Jobs (one quoted string each, run in the order given as soon as their inputs exist):
  "int NAME key=value ... [interior_run options]"   interior case via final_int.py; a value '@CASE' or '@CASE:key'
                                                      is read from fix/cases/CASE/metrics.json when the job starts
                                                      (default key T_makeup_C); waits for every referenced case and
                                                      for --init-from / --map-from
  "reg NAME --src CASE [final_couple register-ext options]"   register an exterior case fed by interior CASE
  "ext NAME"                                         exterior case via final_ext.py (waits for its registration)
  any job may carry "--after-file PATH" (relative to fix/): it waits until that file exists (the option is removed
  before the command runs)

    nohup python3 final_queue.py -j 2 "int fix_cpl_Q6 ..." "reg fix_cpl_ext_Q4 --src fix_cpl_Q4" "ext fix_cpl_ext_Q4" &
"""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import time

FIX = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(FIX, 'cases')
REG = os.path.join(FIX, 'final_ext_cases.json')
PY = sys.executable
PAT = r'(final_int\.py|final_ext\.py run|interior_run\.py|ext_fix\.py run)'


def n_running():
    r = subprocess.run(['pgrep', '-f', PAT], capture_output=True, text=True)
    me = str(os.getpid())
    return len([x for x in r.stdout.split() if x.strip() and x != me])


def done(name):
    return os.path.exists(os.path.join(CASES, name, 'metrics.json'))


def registered(name):
    return os.path.exists(REG) and name in json.load(open(REG))


def refs(tokens):
    out = []
    for t in tokens:
        m = re.match(r'^[A-Za-z_]+=@([A-Za-z0-9_]+)(:[A-Za-z0-9_]+)?$', t)
        if m:
            out.append(m.group(1))
    for k in ('--init-from', '--map-from', '--src'):
        if k in tokens:
            out.append(tokens[tokens.index(k) + 1])
    return out


def resolve(tokens):
    res = []
    for t in tokens:
        m = re.match(r'^([A-Za-z_]+)=@([A-Za-z0-9_]+)(?::([A-Za-z0-9_]+))?$', t)
        if m:
            key = m.group(3) or 'T_makeup_C'
            v = json.load(open(os.path.join(CASES, m.group(2), 'metrics.json')))[key]
            t = '%s=%.4f' % (m.group(1), v)
        res.append(t)
    return res


def after_files(tokens):
    return [tokens[i + 1] for i, t in enumerate(tokens) if t == '--after-file']


def strip_after(tokens):
    out, skip = [], False
    for t in tokens:
        if skip:
            skip = False
            continue
        if t == '--after-file':
            skip = True
            continue
        out.append(t)
    return out


def ready(job):
    kind, tok = job[0], job[1:]
    if not all(os.path.exists(os.path.join(FIX, x)) for x in after_files(tok)):
        return False
    tok = strip_after(tok)
    if kind == 'ext':
        return registered(tok[0])
    return all(done(r) for r in refs(tok))


def main(jobs, nj):
    pend = [shlex.split(j) for j in jobs]
    procs = []
    while pend or procs:
        for x in list(procs):
            if x[1].poll() is not None:
                x[2].close()
                print('%s finished rc=%d %s' % (x[0], x[1].returncode, time.strftime('%H:%M')), flush=True)
                procs.remove(x)
        for job in list(pend):
            if not ready(job):
                continue
            kind, tok = job[0], strip_after(job[1:])
            if kind == 'reg':
                args = resolve(tok)
                r = subprocess.run([PY, os.path.join(FIX, 'final_couple.py'), 'register-ext'] + args, capture_output=True, text=True, cwd=FIX)
                print('registered %s rc=%d %s' % (tok[0], r.returncode, r.stderr[-400:]), flush=True)
                pend.remove(job)
                continue
            if n_running() >= nj:
                break
            if kind == 'int':
                cmd = ['nice', '-n', '10', PY, os.path.join(FIX, 'final_int.py')] + resolve(tok)
            else:
                cmd = ['nice', '-n', '10', PY, os.path.join(FIX, 'final_ext.py'), 'run', tok[0]]
            lg = open(os.path.join(CASES, tok[0] + '.run.log'), 'a' if '--extend' in tok else 'w')
            lg.write('# %s\n' % ' '.join(cmd))
            lg.flush()
            procs.append((tok[0], subprocess.Popen(cmd, stdout=lg, stderr=subprocess.STDOUT, cwd=FIX), lg))
            print('started %s %s: %s' % (tok[0], time.strftime('%H:%M'), ' '.join(cmd[3:])), flush=True)
            pend.remove(job)
            time.sleep(15)
            break
        time.sleep(20)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('jobs', nargs='+')
    ap.add_argument('-j', type=int, default=2)
    a = ap.parse_args()
    main(a.jobs, min(a.j, 2))
