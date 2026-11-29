#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: restart-safe job queue (at most 2 solvers of this study at once, and none started
while 4 or more solvers of any study run on this 4-CPU machine).

The plan (gas_int_plan.json) is an ordered list of jobs:
    {"name": ..., "kind": "int" | "ext", "deps": [names], "make": {...}, "cond": {...}, "sched": [...]}
  kind int: interior case (gas_int.py; registry gas_int_cases.json).  "make" = {"ext": EXT, "flame": F, "fan": Q,
            "label": L, "init_from": SRC, "extra": {...}} registers the case from its exterior once deps are done.
  kind ext: coupled exterior case (gas_int_ext.py; registry gas_int_ext_cases.json).  "make" = {"like": SRC_CASE,
            "over": {...}} or {"couple": INT_CASE, "like": SRC_CASE, "init_from": START, "label": L, "fan": Q}.
  cond:     {"coupling": [INT, EXT]}: run only if the exterior run with the interior's outputs moved the make-up air
            by more than 2 K or the glass reference temperature by more than 5 K (otherwise marked "skip").
A job is done when cases/NAME/metrics.json exists (interior: with the "gas" block); a case folder without it is
removed and the job restarted from its start state.  Re-run the same command after a restart.

    nice python3 gas_int_queue.py run            # works through gas_int_plan.json
    python3 gas_int_queue.py status
"""
import json
import os
import shutil
import subprocess
import sys
import time

GAS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GAS)
CASES = os.path.join(GAS, 'cases')
PLAN = os.path.join(GAS, 'gas_int_plan.json')
SKIP_DIR = os.path.join(CASES, '_gas_int_skipped')
MINE_MAX, MACHINE_MAX = 2, 4


def plan():
    return json.load(open(PLAN))


def done(nm, kind):
    f = os.path.join(CASES, nm, 'metrics.json')
    if not os.path.exists(f):
        return False
    try:
        m = json.load(open(f))
    except Exception:      # noqa: BLE001
        return False
    if kind == 'open':
        return 'open_pan' in m
    return ('gas' in m) if kind == 'int' else ('T_makeup_C' in m)


def skipped(nm):
    return os.path.exists(os.path.join(SKIP_DIR, nm))


def finished(job):
    return done(job['name'], job['kind']) or skipped(job['name'])


def n_solvers():
    r = subprocess.run(['pgrep', '-c', '-f', 'buoyantSimpleFoam'], stdout=subprocess.PIPE, text=True)
    try:
        return int(r.stdout.strip() or 0)
    except ValueError:
        return 0


def running(nm):
    r = subprocess.run(['pgrep', '-f', '(gas_int.py|gas_int_ext.py run|gas_int_open.py run) %s( |$)' % nm], stdout=subprocess.PIPE, text=True)
    return bool(r.stdout.strip())


def coupling_needed(int_name, ext_name):
    import numpy as np
    mi = json.load(open(os.path.join(CASES, int_name, 'metrics.json')))
    me = json.load(open(os.path.join(CASES, ext_name, 'metrics.json')))
    d_mu = me['T_makeup_C'] - mi['gas_params']['T_makeup']
    # glass: the interior's outside reference T_ref (from the exterior it breathed) against the coupled exterior's
    gg = json.load(open(os.path.join(CASES, int_name, 'gasglass.json')))
    import gas_int as GI
    re_, To_, q_ = GI.ext_profile(ext_name)
    rc, hb = GI.h_bands(gg['gas_h'])
    Tref_new = np.interp(np.array(gg['r_o']), re_, To_ + q_ / np.interp(re_, rc, hb))
    d_ref = float(np.mean(Tref_new - np.array(gg['T_ref'])))
    return (abs(d_mu) > 2.0 or abs(d_ref) > 5.0), dict(d_makeup_K=d_mu, d_Tref_mean_K=d_ref)


def make(job):
    mk = job.get('make') or {}
    if job['kind'] == 'int':
        import gas_int_cases as GC
        reg = GC.registry()
        if job['name'] not in reg or mk.get('refresh', True):
            GC.register(job['name'], mk['ext'], mk['flame'], mk['fan'], mk.get('label', job['name']),
                        init_from=mk.get('init_from'), extra=mk.get('extra'), note=mk.get('note', ''))
            reg = GC.registry()
            if job.get('sched'):
                reg[job['name']]['sched'] = job['sched']
                json.dump(reg, open(GC.REG, 'w'), indent=1, sort_keys=True)
        return GC.command(job['name'])
    import gas_int_ext as GX
    if job['kind'] == 'open':
        GX.add(job['name'], mk['like'], mk.get('over', {}))
        return ['nice', '-n', '10', sys.executable, os.path.join(GAS, 'gas_int_open.py'), 'run', job['name']]
    if 'couple' in mk:
        sp = GX.couple_spec(mk['couple'], mk['like'], mk['init_from'], mk.get('label', job['name']), mk.get('fan'))
        sp.update(mk.get('over', {}))
        GX.add(job['name'], mk['like'], sp)
    elif mk:
        GX.add(job['name'], mk['like'], mk.get('over', {}))
    return ['nice', '-n', '10', sys.executable, os.path.join(GAS, 'gas_int_ext.py'), 'run', job['name']]


def run_queue(poll=30):
    procs = {}
    while True:
        jobs = plan()
        for nm, pr in list(procs.items()):
            if pr.poll() is not None:
                print(time.strftime('%H:%M:%S'), 'finished', nm, 'rc', pr.returncode, flush=True)
                del procs[nm]
        names = {j['name']: j for j in jobs}
        pend = [j for j in jobs if not finished(j) and j['name'] not in procs and not running(j['name'])]
        if not pend and not procs:
            print(time.strftime('%H:%M:%S'), 'all jobs of the plan finished', flush=True)
            return
        n_mine = sum(1 for j in jobs if j['name'] in procs or running(j['name']))
        for j in pend:
            if n_mine >= MINE_MAX or n_solvers() >= MACHINE_MAX:
                break
            if any(not finished(names[d]) if d in names else not (done(d, 'int') or done(d, 'ext') or done(d, 'open')) for d in j.get('deps', [])):
                continue
            if running(j['name']):
                continue
            if 'cond' in j and 'coupling' in j['cond']:
                need, info = coupling_needed(*j['cond']['coupling'])
                if not need:
                    os.makedirs(SKIP_DIR, exist_ok=True)
                    json.dump(dict(reason='coupling agreed', **info), open(os.path.join(SKIP_DIR, j['name']), 'w'))
                    print(time.strftime('%H:%M:%S'), 'skip', j['name'], info, flush=True)
                    continue
                print(time.strftime('%H:%M:%S'), 'coupling not yet within limits', j['name'], info, flush=True)
            cpl = (j.get('make') or {}).get('couple')
            if cpl and skipped(cpl):
                os.makedirs(SKIP_DIR, exist_ok=True)
                json.dump(dict(reason='the interior pass it would check was not needed (%s skipped)' % cpl),
                          open(os.path.join(SKIP_DIR, j['name']), 'w'))
                print(time.strftime('%H:%M:%S'), 'skip', j['name'], 'its interior', cpl, 'was skipped', flush=True)
                continue
            case = os.path.join(CASES, j['name'])
            if os.path.isdir(case):
                shutil.rmtree(case)
            try:
                cmd = make(j)
            except Exception as err:      # noqa: BLE001
                print(time.strftime('%H:%M:%S'), 'cannot make', j['name'], repr(err), flush=True)
                continue
            log = open(os.path.join(CASES, j['name'] + '.run.log'), 'w')
            log.write('# ' + ' '.join(cmd) + '\n')
            log.flush()
            procs[j['name']] = subprocess.Popen(cmd, cwd=GAS, stdout=log, stderr=subprocess.STDOUT)
            print(time.strftime('%H:%M:%S'), 'started', j['name'], flush=True)
            n_mine += 1
            time.sleep(20)
        time.sleep(poll)


def status():
    for j in plan():
        st = 'done' if done(j['name'], j['kind']) else ('skip' if skipped(j['name']) else ('RUN' if running(j['name']) else '-'))
        extra = ''
        f = os.path.join(CASES, j['name'], 'metrics.json')
        if st == 'done':
            m = json.load(open(f))
            if j['kind'] == 'open':
                extra = 'food layer %.1f C' % m['zones']['food_layer_0_20mm_r115']['T_mean_C']
            elif j['kind'] == 'int':
                extra = 'exh %.1f C, dome %.1f C, dew %.1f C, glass %.1f/%.1f C' % (
                    m['T_exhaust_massavg_C'], m['T_dome_volavg_C'], m['dewpoint_dome_mean_C'], m['T_glass_areaavg_C'], m['T_glass_max_C'])
            else:
                extra = 'make-up %.1f C, back %.2f %%' % (m['T_makeup_C'], m['recirc_pct_of_exhaust'])
        print('%-18s %-4s %-5s %s' % (j['name'], j['kind'], st, extra))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'status'
    if cmd == 'run':
        run_queue()
    else:
        status()
