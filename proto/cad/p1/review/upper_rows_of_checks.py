"""The upper-lid rows of checks.py, run on the upper lid with the boards and the wiring (the lower lid's modules are not built).

    python3 review/upper_rows_of_checks.py          -> out/checks_upper_lid_rows.txt
    python3 review/upper_rows_of_checks.py --p56    only the brief 10.14 rows of puck_checks (P5, P6) -> printed

Runs checks.py's own functions, unchanged, on the parts of puck_drum, puck_top, puck_fan, puck_head, harness and boards:
1 interference (every pair), 2 sweeps (those whose parts are all upper-lid parts; the others show as PENDING), 4 clearances,
5 process rules, 7 heights (head top from the model; the lower lid's share from its numbers file), and puck_checks.py (P1-P6).
The whole-lid rows that need the lower lid's solids (flow areas through the lid, joint, whole mass) need python3 checks.py.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)

import assembly  # noqa: E402
import checks  # noqa: E402
import params  # noqa: E402
import puck_checks  # noqa: E402

MODS = ["puck_drum", "puck_top", "puck_fan", "puck_head", "harness", "boards"]


def main(p56=False):
    t0 = time.time()
    parts, derived, _ = assembly.build(only=MODS)
    rep = checks.Report()
    if p56:
        puck_checks.head_rows(parts, rep)
        puck_checks.collar_rows(parts, rep)
        print(rep.text())
        return rep
    rep.add("0 sources", "params agree with the lid numbers file and the architecture's check script", params.check_sources(), "values", "all agree")
    checks.interference(parts, rep)
    lower = ("with:hub", "with:nut", "M-D01", "with:cartridge", "with:carbon", "with:frame", "with:ring", "with:basket")
    keep = [sw for sw in checks.SWEEPS if not any(f in lower for f in sw[3])]
    for sw in checks.SWEEPS:
        if sw not in keep:
            rep.add("2 sweeps", "step %s: %s" % (sw[1], sw[0]), "-", "", "needs the lower lid's parts: python3 checks.py", pending=True)
    saved, checks.SWEEPS = checks.SWEEPS, keep
    try:
        checks.sweeps(parts, rep)
    finally:
        checks.SWEEPS = saved
    checks.clearances(parts, rep)
    checks.process_rules(parts, rep)
    checks.heights(parts, rep)
    puck_checks.run(parts, derived, rep)
    rep.add("run", "time", time.time() - t0, "s", "info")
    txt = rep.text()
    open(os.path.join(P1, "out", "checks_upper_lid_rows.txt"), "w").write(txt + "\n")
    print(txt)
    return rep


if __name__ == "__main__":
    main("--p56" in sys.argv)
