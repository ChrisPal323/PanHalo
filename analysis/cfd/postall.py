#!/usr/bin/env python3
"""
PanHalo V2 - re-post-process finished cases (metrics.json + per-case figures) without running the
solver, then rebuild results.json / results.md / summary charts.

    python3 postall.py                 # every case under cases/ that has a metrics.json
    python3 postall.py T_Q5 R_Q5       # only these
    python3 postall.py --no-figs       # metrics only
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import run_case  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('names', nargs='*')
    ap.add_argument('--no-figs', action='store_true')
    a = ap.parse_args()
    names = a.names or sorted(n for n in os.listdir(run_case.CASES)
                              if not n.startswith('_') and os.path.exists(os.path.join(run_case.CASES, n, 'metrics.json')))
    for n in names:
        ns = argparse.Namespace(post_only=True, avg_only=False, init_from=None, fresh=False, restart_from_zero=False,
                                no_figs=a.no_figs, it_start=0, it_main=0, it_rad=0, n_rad=0, it_final=600, rad_relax=0.7)
        run_case.run(n, {}, ns)
    import phsummary
    phsummary.collect()


if __name__ == '__main__':
    main()
