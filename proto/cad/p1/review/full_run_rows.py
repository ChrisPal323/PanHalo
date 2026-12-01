"""The rows of the first complete checks.py run on release r4 (1 Dec 2026, 06:01, 110 minutes: 1,044 rows, 11 FAILED) that were
corrected afterwards, run again on ONE build of the model, without the 110-minute run (docs/r4/FULL_CHECKS_r4.md).

    python3 review/full_run_rows.py                  every group below -> out/checks_p1_full_run_rows.txt / .json
    python3 review/full_run_rows.py sweeps keys      only these groups (the model is built once, about 2 minutes)

Groups (each calls the check module's own function on the assembly's parts, so a row here is the row of the full run):
  sweeps        checks.py section 2, steps C1 and D5 with their new controls (rows 1, 2)
  keys          checks.py section 3, BP-59:motor-screws and BP-16:column-screws with its new control (rows 3, 4)
  land          lid_checks.py L7 (the rim as one band) with the outer wall's land and the clamp on it (row 5)
  usb           puck_checks.py P5, the plug opening's three rows (rows 6 to 8)
  boards        r4_checks_boards.py BRD-50 / 52 / 51 for both boards against the parts of puck_head, puck_fan, puck_top, harness
                (rows 9 to 11)
  interference  checks.py section 1, every pair (about 150 s): harness.py changed (the J3 wire ends, the J5 plug)
  cables        puck_checks.py P3, the cable lengths (harness.py's LENGTHS)
One heavy python job at a time on this machine: check "pgrep -af python3" first.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)
os.chdir(P1)

import assembly  # noqa: E402
import checks  # noqa: E402

GROUPS = ["sweeps", "keys", "land", "usb", "boards", "interference", "cables"]


def run_groups(parts, derived, groups, rep=None):
    rep = rep or checks.Report()
    t = {}
    for g in groups:
        t0 = time.time()
        if g == "sweeps":
            checks.sweeps(parts, rep, only={"C1", "D5"})
        elif g == "keys":
            checks.key_access(parts, rep, only={"BP-59:motor-screws", "BP-16:column-screws"})
        elif g == "land":
            import lid_checks
            lid_checks.rim_rows(parts, derived, rep, {p.pn: p for p in parts})
        elif g == "usb":
            import puck_checks
            puck_checks.usb_rows(puck_checks._one(parts, "M-G02"), rep, "P5 head (brief 10.14 items 1-2): USB-C port (rows 6 to 8 of the full run)")
        elif g == "boards":
            import boards
            import r4_checks_boards as RB
            nb = [p for p in parts if any("[module %s]" % m in (p.notes or "") for m in RB.NEIGHBOUR_MODULES)]
            R = RB.Rows("boards")
            RB.neighbour_rows(R, {"E1": boards.head_board(), "E2": boards.fan_board()}, nb)
            c = "11 r4 package boards (r4_checks_boards.py, rows BRD-50 / 52 / 51)"
            for r in R.rows:
                rep.add(c, "%s %s%s" % (r["id"], r["what"], (" [" + r["note"] + "]") if r.get("note") else ""), r["value"], "", str(r["limit"]), ok=r["ok"])
        elif g == "interference":
            checks.interference(parts, rep)
        elif g == "cables":
            import puck_checks
            puck_checks.cable_rows(parts, rep)
        else:
            raise SystemExit("unknown group %s (groups: %s)" % (g, ", ".join(GROUPS)))
        t[g] = time.time() - t0
        rep.add("run", "group %s" % g, t[g], "s", "info")
    return rep, t


def main(groups):
    t0 = time.time()
    parts, derived, _ = assembly.build()
    rep, _ = run_groups(parts, derived, groups)
    rep.add("run", "time with the build", time.time() - t0, "s", "info")
    txt = rep.text().replace("CHECKS  PanHalo P1 release r4", "CHECKS (rows of the full run, re-run: %s)  PanHalo P1 release r4" % " ".join(groups), 1)
    print(txt)
    out = os.path.join(P1, "out", "checks_p1_full_run_rows")
    open(out + ".txt", "w").write(txt + "\n")
    json.dump(dict(groups=groups, checks=rep.rows), open(out + ".json", "w"), indent=1)
    return 1 if rep.failed() else 0


if __name__ == "__main__":
    sys.exit(main([a for a in sys.argv[1:] if not a.startswith("-")] or GROUPS))
