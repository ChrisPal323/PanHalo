#!/usr/bin/env python3
"""Independent review (2026-11-23): the reviewed interior set-up (final_int.py / interior_run.py, unchanged) with a
more turbulent make-up inflow, as the upper bracket of the turbulence question (the laminar run is the lower one).
The reviewed set-up gives the make-up inlet 3 % intensity and a 0.5 mm mixing length; here INTENSITY and MIXLEN
(environment, default 0.10 and 1.0 mm), standing in for the disturbance of the six posts, the 12 nozzle ribs and the
turns of the real make-up path.  Same command line as final_int.py."""
import os, runpy, sys
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import final_int  # noqa: F401  (process-local additions of the coupled runs: T_seat_in, glass_out_hc)
import phcase, phfoam
I_, L_ = float(os.environ.get('INTENSITY', 0.10)), float(os.environ.get('MIXLEN', 0.001))
_wf = phcase.write_fields


def write_fields(p, case, topo, T_init=None, time_dir='0'):
    _wf(p, case, topo, T_init=T_init, time_dir=time_dir)
    phfoam.rewrite_boundary(os.path.join(case, time_dir, 'k'), {'makeup_inlet': 'type            turbulentIntensityKineticEnergyInlet;\nintensity       %g;\nvalue           uniform 1e-4;' % I_})
    phfoam.rewrite_boundary(os.path.join(case, time_dir, 'omega'), {'makeup_inlet': 'type            turbulentMixingLengthFrequencyInlet;\nmixingLength    %g;\nk               k;\nvalue           uniform 50;' % L_})


phcase.write_fields = write_fields
sys.argv[0] = os.path.join(FIX, 'interior_run.py')
runpy.run_path(os.path.join(FIX, 'interior_run.py'), run_name='__main__')
