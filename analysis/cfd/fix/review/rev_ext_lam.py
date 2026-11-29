#!/usr/bin/env python3
"""Independent review (2026-11-23): an exterior case of ext_fix.py (definition in cases_extra.json) run LAMINAR,
i.e. without the k-omega SST model: lower bracket for the seam jet (Re about 700 on the passage width).  Everything
else is ext_fix.run unchanged.  Usage: rev_ext_lam.py NAME"""
import os, sys
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import ext_fix as X
_bp = X.base_p


def base_p():
    p = _bp()
    p['laminar'] = True
    return p


X.base_p = base_p
X.run(sys.argv[1])
