"""Module B without the plenum: system pressure and blower speed, on the architecture's own 1-D model.

Run: python3 moduleB_pressure.py      (numpy; imports proto/docs/P1_airpath_check.py read-only)

Changes against the architecture's Module B (P1_airpath_check.system(..., 'B', 3.0)), all estimates:
  - plenum over the blower removed (its K 2 adder set to 0)
  - seam fed from one side: 120-degree arc, far ends at 71 % of the centre speed -> seam loss 11.0 Pa
    instead of V4's 8.87 (studies/seam_study.py)
  - cone through-area 11.53 cm2 instead of 12.67 for a flow crossing the 1.0 mm wall along its normal:
    the architecture's cone term 8.04 * ((12.67 / A)^2 - 1)
  - approach to the blower's inlet through the guard: 16.1 cm2 against V4's guard + eye; +1 Pa (est.)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "docs"))
import P1_airpath_check as ap  # noqa: E402

SEAM = 11.0 - 8.87
CONE = 8.04 * ((12.67 / 11.53) ** 2 - 1)
INLET = 1.0


def p1b(sp, due=False):
    p, add = ap.system(sp, "B", 3.0, due=due, plenum_K=0.0)
    s = ap.scale(sp, 2.0)
    return p + (SEAM + CONE + INLET) * s


if __name__ == "__main__":
    print("adders at Medium: seam %+.1f, cone %+.1f, inlet %+.1f Pa; plenum %+.1f Pa removed" % (SEAM, CONE, INLET, -ap.adders("Medium", "B", 3.0)["plenum over the blower (K 2.0)"]))
    for sp in ap.SPEEDS:
        for due in (False, True):
            arch, _ = ap.system(sp, "B", 3.0, due=due)
            new = p1b(sp, due)
            n, pel, dB = ap.b_speed(ap.Q_HOT[sp], new, ap.T_GAS[sp])
            na, _, _ = ap.b_speed(ap.Q_HOT[sp], arch, ap.T_GAS[sp])
            print("%-6s %-10s architecture %6.1f Pa (%5.1f %%)  ->  no plenum %6.1f Pa (%5.1f %% speed, %4.1f W, %2.0f dBA rated-scaled)" % (
                sp, "filter due" if due else "clean", arch, na * 100, new, n * 100, pel, dB))
