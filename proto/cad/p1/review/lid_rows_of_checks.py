"""The lower-lid rows of checks.py, run on the lower lid alone (the upper lid's modules are not built).

    python3 review/lid_rows_of_checks.py        -> out/checks_lower_lid_rows.txt

Runs checks.py's own functions, unchanged, on the parts of lid_glass, lid_rim, lid_hub_nut, lid_cartridge, lid_basket:
1 interference (every pair), 2 sweeps (those whose parts are all lower-lid parts; the others show as PENDING), 3 key access,
4 clearances, 5 process rules, 6 flow areas, 9 mass (part by part). The lower lid's own checks (lid_checks.py) are run
separately (out/checks_lid.txt). The whole-lid rows (heights, joint, boards, whole mass) need the upper lid: python3 checks.py.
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


def main():
    t0 = time.time()
    parts, derived, _ = assembly.build(only=["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket"])
    rep = checks.Report()
    rep.add("0 sources", "params agree with the lid numbers file and the architecture's check script", params.check_sources(), "values", "all agree")
    checks.interference(parts, rep)
    checks.sweeps(parts, rep)
    checks.key_access(parts, rep)
    checks.clearances(parts, rep)
    checks.process_rules(parts, rep)
    checks.flow_areas(parts, derived, rep)
    # mass, part by part (the whole-lid rows of checks.mass need the upper lid)
    est = {pn: g for pn, _, g in params.load_lid_numbers()["NUM"]["mass.table"]}
    est["M-D01"] = params.load_lid_numbers()["NUM"]["glass.mass_t3.0"]
    why = {"M-D02": "brief 10.14 item 4: the outer wall that closes the rim's band adds 30 g to the definition's seat ring (limit +40 g, lid_checks L7)"}
    for p in parts:
        if p.bought or p.fixed_mass is not None or p.pn not in est:
            continue
        g, e = p.mass(), est[p.pn]
        ok = abs(g / e - 1) <= 0.15
        rep.add("9 mass", "%s %s: CAD %.1f g against the definition's %.1f g" % (p.pn, p.name, g, e), 100 * (g / e - 1), "%",
                ("explained: " + why[p.pn]) if (not ok and p.pn in why) else "within 15 % [arch 8.2]", ok=ok or p.pn in why)
    lower = sum(p.mass() for p in parts)
    rep.add("9 mass", "lower lid as modelled, 3.0 mm glass (RTV and sealant not drawn)", lower, "g", "info: definition 1,202 g; brief 10.8 load case 1.40 kg with 4.0 mm glass")
    rep.add("run", "time", time.time() - t0, "s", "info")
    txt = rep.text().replace("CHECKS  PanHalo P1 (revision 2 design)", "CHECKS  PanHalo P1: the lower-lid rows of checks.py, lower lid alone")
    print(txt)
    open(os.path.join(P1, "out", "checks_lower_lid_rows.txt"), "w").write(txt + "\n")
    return 1 if rep.failed() else 0


if __name__ == "__main__":
    sys.exit(main())
