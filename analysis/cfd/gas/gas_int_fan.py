#!/usr/bin/env python3
"""
PanHalo V2 gas study, INTERIOR part: what the fan does with hot gas (1-D system model, analysis/model/v2_final.py,
unchanged; estimates).

The CFD cases prescribe the MASS flow (3 / 4 / 6 L/s of 25 C room air, as every earlier study and the exterior gas
study).  The fan is a speed-controlled machine (firmware speed loop, rpm set-points from the induction design point):
at a fixed speed it moves roughly a fixed VOLUME at its own inlet, and its pressure falls with the gas density, while
the filter media's resistance (laminar) rises with the gas viscosity.  So on gas, at the induction rpm, it moves less
mass.  This module puts the CFD's make-up and exhaust temperatures into the reviewed 1-D model (the system model with
the gas state of the CFD: make-up path at the make-up temperature, cartridge, honeycomb, fan and seam at the exhaust
temperature) and returns, per operating point:
  * the flow at the induction rpm of each speed (Low 3,982 / Medium 4,741 / High 6,267 rpm);
  * the rpm, electrical power, battery current and noise needed to HOLD the nominal mass flow;
  * the largest flow the fan can give within its speed limit and the 8 W power limit.
"""
import os
import sys

GAS = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(os.path.dirname(os.path.dirname(GAS)), 'model')
if MODEL not in sys.path:
    sys.path.insert(0, MODEL)

import v2_final as v     # noqa: E402

P = v.load_v2()
FAN = v.fan('custom_bc80_v2')
RPM_IND = {}
P_LIMIT_W = 8.0


class GasSys(v.SystemV2Final):
    """The reviewed system model, with the gas state fixed to the CFD: make-up air at T_in, exhaust at T_exh."""

    def __init__(self, T_in, T_exh, **kw):
        super().__init__(P, T_in_C=T_in, **kw)
        self.T_exh = T_exh

    def state(self, Q_ref):
        st = v.gas_state(Q_ref, self.p, self.fit, 'fixed', self.evap_gps, self.T_floor_C, self.sealed_heat, False,
                         T_fixed_C=self.T_exh, T_in_C=self.T_in_C)
        st['split'] = v.inlet_split(Q_ref, self.p, self.C, self.G_rim, T_mk=st['T_in_C'])
        return st


def induction_rpm():
    if not RPM_IND:
        s = v.SystemV2Final(P)
        for k, Q in (('Q3', 3.0), ('Q4', 4.0), ('Q6', 6.0)):
            RPM_IND[k] = v.duty_point(FAN, s, Q, P)['rpm']
    return RPM_IND


def rec(r):
    keys = ('Q_Lps', 'Q_hot_Lps', 'dp_Pa', 'rpm', 'P_fan_W', 'P_cell_W', 'I_cell_A', 'noise_dBA', 'noise_low_dBA',
            'noise_high_dBA', 'dome_dp_Pa', 'runtime_h', 'T_gas_C', 'T_makeup_C')
    return {k: (float(r[k]) if isinstance(r.get(k), (int, float)) else r.get(k)) for k in keys if k in r}


def at_rpm(T_in, T_exh, rpm):
    return rec(v.speed_point(FAN, GasSys(T_in, T_exh), rpm, P))


def hold(T_in, T_exh, Q):
    r = v.duty_point(FAN, GasSys(T_in, T_exh), Q, P)
    out = rec(r)
    out.update(reached=bool(r['reached']), rpm_needed=float(r['rpm_needed']), within_8W=bool(r['P_fan_W'] <= P_LIMIT_W + 1e-9))
    if r['reached']:
        out['P_needed_W'] = float(r['P_fan_W'])
    return out


def max_flow(T_in, T_exh):
    """Largest flow within the speed limit and the 8 W limit (bisection on rpm)."""
    s = GasSys(T_in, T_exh)
    lo, hi = 1500.0, FAN.max_s * FAN.N_rated
    r_hi = v.speed_point(FAN, s, hi, P)
    if r_hi['P_fan_W'] <= P_LIMIT_W:
        out = rec(r_hi)
        out['limit'] = 'fan speed limit %.0f rpm' % hi
        return out
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if v.speed_point(FAN, s, mid, P)['P_fan_W'] > P_LIMIT_W:
            hi = mid
        else:
            lo = mid
    out = rec(v.speed_point(FAN, s, lo, P))
    out['limit'] = '8 W power limit'
    return out


def table(points):
    """points: dict label -> (T_in, T_exh, Q_nominal).  Returns dict label -> results."""
    rpm = induction_rpm()
    out = {}
    for lab, (T_in, T_exh, Qn) in points.items():
        d = dict(T_in_C=T_in, T_exh_C=T_exh, Q_nominal_Lps=Qn)
        d['at_induction_rpm'] = {k: at_rpm(T_in, T_exh, x) for k, x in rpm.items()}
        d['hold_nominal'] = hold(T_in, T_exh, Qn)
        d['max_flow'] = max_flow(T_in, T_exh)
        out[lab] = d
    return out


if __name__ == '__main__':
    import json
    print(induction_rpm())
    print(json.dumps(table({'ind Q4': (36.7, 68.3, 4.0), 'gas M Q4 (guess)': (130.5, 160.0, 4.0)}), indent=1))
