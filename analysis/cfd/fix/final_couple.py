#!/usr/bin/env python3
"""
PanHalo V2 - COUPLED FINAL runs: coupling bookkeeping between the interior (final_int.py / interior_run.py) and
the exterior (final_ext.py / ext_fix.py) models.

Coupling variables (docs/V2_lead_decisions.md 12.1 item 3, task of the coupled final runs):
  exterior -> interior : make-up air temperature at the hub annulus (mass average at the exterior sink),
                         exhaust share of the make-up air (its water vapour returns with it),
                         leaky seat only: temperature of the air drawn in at the seat opening;
  interior -> exterior : exhaust temperature (mass average at the interior outlet), outer glass temperature
                         profile, silicone rim temperature (area mean, as the reviewed exterior case), flows.
Convergence: interior make-up temperature and exterior make-up result within 2 K, and exterior exhaust input and
interior exhaust result within 2 K.  The exterior is re-run whenever the interior exhaust moved by more than 5 K
from the value it was run with (task rule), and in any case once with the final interior outputs to show the
agreement.

    python3 final_couple.py register-ext NAME --src INTCASE [--q 4.0] [--p-over k=v ...] [--seat-from INTCASE |
                                         --seat-Ls X] [--T-exh X] [--label TEXT]
    python3 final_couple.py status
"""
import argparse
import json
import os
import sys

FIX = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(FIX, 'cases')
REG = os.path.join(FIX, 'final_ext_cases.json')
BOX = dict(r0=36.0, r1=150.0, z0=-14.0, z1=80.0, h=1.2, th=40.0)        # = ext_fix.BOX
RHO_AMB = None


def rho_amb():
    sys.path.insert(0, os.path.dirname(FIX))
    import phcase
    import phgeom
    return phcase.rho_amb(phgeom.params(geom='final'))


def imetrics(name):
    return json.load(open(os.path.join(CASES, name, 'metrics.json')))


def register_ext(name, src, q=None, p_over=None, seat_Ls=None, T_exh=None, label=None, Q_makeup=None, note=None):
    """Exterior case fed by the interior case `src` (exhaust temperature, outer glass, rim, flows)."""
    m = imetrics(src)
    reg = json.load(open(REG)) if os.path.exists(REG) else {}
    Q_out = q if q is not None else round(m['Q_out_Ls'], 4)
    Qm = Q_makeup if Q_makeup is not None else round(m['Q_makeup_Ls'], 4)
    e = dict(rev_deg=30.0, box=BOX, Q_out=Q_out, Q_makeup=Qm,
             T_exh=float(T_exh if T_exh is not None else m['T_exhaust_massavg_C']),
             glass='int:%s' % src, T_rim=float(m['T_rim_seal_areaavg_C']), init_from='fix_base10')
    spec = dict(e=e, p_over=p_over or {}, src_interior=src,
                label=label or 'Coupled exterior, seam 30 deg, fed by %s' % src,
                inputs_from_interior=dict(T_exhaust_massavg_C=m['T_exhaust_massavg_C'], T_rim_seal_areaavg_C=m['T_rim_seal_areaavg_C'],
                                          Q_out_Ls=m['Q_out_Ls'], Q_makeup_Ls=m['Q_makeup_Ls'], Q_seep_Ls=m['Q_seep_Ls'],
                                          T_makeup_used_C=m.get('T_makeup_C')),
                note=note)
    if seat_Ls is not None:
        spec['seat'] = dict(Q_Ls=seat_Ls, mdot_kgs=seat_Ls * 1e-3 * rho_amb())
    reg[name] = spec
    json.dump(reg, open(REG, 'w'), indent=1)
    return spec


def status():
    reg = json.load(open(REG)) if os.path.exists(REG) else {}
    rows = []
    for nm in sorted(os.listdir(CASES)):
        if not nm.startswith('fix_cpl') or not os.path.isdir(os.path.join(CASES, nm)):
            continue
        mf = os.path.join(CASES, nm, 'metrics.json')
        if not os.path.exists(mf):
            rows.append('%-26s running / not finished' % nm)
            continue
        m = json.load(open(mf))
        if nm in reg:
            rows.append('%-26s EXT  in: T_exh %.2f C, glass %s, T_rim %.1f C, Q %.2f/%.2f L/s -> make-up %.2f C (max %.1f), exhaust share %.2f %%, '
                        'drawn back %.2f %%%s' % (nm, reg[nm]['e']['T_exh'], reg[nm]['e']['glass'], reg[nm]['e']['T_rim'], reg[nm]['e']['Q_out'],
                                                  reg[nm]['e']['Q_makeup'], m['T_makeup_C'], m['T_makeup_max_C'], m['makeup_exhaust_fraction_pct'],
                                                  m['recirc_pct_of_exhaust'],
                                                  ('; seat %.2f C' % m['T_seat_C']) if 'T_seat_C' in m else ''))
        else:
            rows.append('%-26s INT  in: make-up %s C, seat %s C -> exhaust %.2f C, glass %.1f/%.1f C, rim %.1f C, flushing %.2f L/s, '
                        'dew %.1f C, short-circuit %.1f %%, glass fume %.3f, dome %.1f Pa, Q mk/seep %.2f/%.2f'
                        % (nm, m['params'].get('T_makeup'), m['params'].get('T_seat_in'), m['T_exhaust_massavg_C'], m['T_glass_areaavg_C'],
                           m['T_glass_max_C'], m['T_rim_seal_areaavg_C'], m['Q_effective_dome_Ls'], m['dewpoint_dome_mean_C'],
                           m['short_circuit_pct'], m['s_glass_areaavg'], m['p_dome_volavg_Pa'], m['Q_makeup_Ls'], m['Q_seep_Ls']))
    print('\n'.join(rows))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['register-ext', 'status'])
    ap.add_argument('name', nargs='?')
    ap.add_argument('--src')
    ap.add_argument('--q', type=float)
    ap.add_argument('--p-over', nargs='*', default=[])
    ap.add_argument('--seat-from')
    ap.add_argument('--seat-Ls', type=float)
    ap.add_argument('--T-exh', type=float)
    ap.add_argument('--Q-makeup', type=float)
    ap.add_argument('--label')
    ap.add_argument('--note')
    a = ap.parse_args()
    if a.cmd == 'status':
        status()
    else:
        po = {}
        for kv in a.p_over:
            k, v = kv.split('=')
            po[k] = float(v)
        seat = a.seat_Ls
        if a.seat_from:
            seat = imetrics(a.seat_from)['Q_seep_Ls']
        print(json.dumps(register_ext(a.name, a.src, a.q, po, seat, a.T_exh, a.label, a.Q_makeup, a.note), indent=1))
