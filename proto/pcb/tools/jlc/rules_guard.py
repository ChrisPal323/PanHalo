#!/usr/bin/env python3
"""Guard against a fault found while proving the flow: kicad-cli 9.0.8 DRC SILENTLY ignores a
custom rules file (<project>.kicad_dru) that is missing or has a syntax error. It prints
nothing, finds nothing, and exits 0, so every JLC-specific rule is lost without a sign.

This module checks, without KiCad:
  1. the .kicad_dru exists, its brackets balance, and every entry is (version 1) or a
     (rule "name" ... (constraint ...)) with a known constraint;
  2. it holds the same rules as the master copy in tools/jlc (a difference is reported);
  3. the board-setup minimums in the .kicad_pro are not looser than jlc_rules.json.
The live test (a seeded fault that only the custom rules can catch) is in jlc_fab.py
("rules canary"), because it needs kicad-cli.

    python3 rules_guard.py <project.kicad_pro> [2|4]     (exit 1 on a failure)
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from kicadgen.sexp import loads  # noqa: E402

KNOWN = {"annular_width", "assertion", "clearance", "connection_width", "courtyard_clearance",
         "diff_pair_gap", "diff_pair_uncoupled", "disallow", "edge_clearance", "length",
         "hole_clearance", "hole_size", "hole_to_hole", "min_resolved_spokes", "physical_clearance",
         "physical_hole_clearance", "silk_clearance", "skew", "solder_mask_expansion",
         "solder_paste_abs_margin", "solder_paste_rel_margin", "text_height", "text_thickness",
         "thermal_relief_gap", "thermal_spoke_width", "track_width", "track_angle", "track_segment_length",
         "via_count", "via_diameter", "zone_connection", "bridged_mask", "creepage"}


def strip_comments(text):
    out = []
    for line in text.splitlines():
        # a '#' outside a quoted string starts a comment
        q, cut = False, None
        for i, ch in enumerate(line):
            if ch == '"':
                q = not q
            elif ch == "#" and not q:
                cut = i
                break
        out.append(line if cut is None else line[:cut])
    return "\n".join(out)


def parse_dru(path):
    text = strip_comments(open(path, encoding="utf-8").read())
    tree = loads("(root\n" + text + "\n)")
    rules = {}
    for item in tree[1:]:
        if not isinstance(item, list) or not item:
            raise ValueError(f"stray atom {item!r}")
        if item[0] == "version":
            continue
        if item[0] != "rule" or len(item) < 3:
            raise ValueError(f"entry is not a rule: {str(item)[:80]}")
        name = str(item[1])
        cons = [c for c in item[2:] if isinstance(c, list) and c and c[0] == "constraint"]
        if not cons:
            raise ValueError(f'rule "{name}" has no constraint')
        for c in cons:
            if str(c[1]) not in KNOWN:
                raise ValueError(f'rule "{name}": unknown constraint {c[1]}')
        rules[name] = item
    return rules


def check(pro_path, layers=None):
    res = []
    prj = os.path.dirname(os.path.abspath(pro_path))
    name = os.path.splitext(os.path.basename(pro_path))[0]
    dru = os.path.join(prj, name + ".kicad_dru")
    pro = json.load(open(pro_path))
    if layers is None:
        layers = 4 if "4-layer" in pro.get("text_variables", {}).get("JLC_RULES", "") else 2
    master = os.path.join(HERE, f"jlcpcb_{layers}layer.kicad_dru")

    def add(check_name, ok, detail):
        res.append({"check": check_name, "status": "PASS" if ok else "FAIL", "detail": detail})

    if not os.path.isfile(dru):
        add("rules file present", False, f"{dru} missing: kicad-cli would run DRC without the JLC rules and say nothing")
        return res
    try:
        rules = parse_dru(dru)
        add("rules file parses", True, f"{len(rules)} rules")
    except Exception as e:
        add("rules file parses", False, f"{e}: kicad-cli would ignore the whole file and say nothing")
        return res
    ref = parse_dru(master)
    same = {k for k in ref if k in rules and repr(ref[k]) == repr(rules[k])}
    missing = sorted(set(ref) - set(rules))
    changed = sorted(k for k in ref if k in rules and k not in same)
    add(f"rules file matches tools/jlc/{os.path.basename(master)}", not missing and not changed,
        f"missing: {missing or 'none'}; changed: {changed or 'none'}; project-only rules: "
        f"{sorted(set(rules) - set(ref)) or 'none'}")

    use = json.load(open(os.path.join(HERE, "jlc_rules.json")))["use"][f"{layers}layer"]
    r = pro["board"]["design_settings"]["rules"]
    looser = []
    for k in ("min_clearance", "min_track_width", "min_via_diameter", "min_via_annular_width",
              "min_through_hole_diameter", "min_hole_to_hole", "min_hole_clearance", "min_copper_edge_clearance"):
        if k in use and float(r.get(k, 0)) < use[k] - 1e-9:
            looser.append(f"{k} {r.get(k)} < {use[k]}")
    add("board-setup minimums not looser than jlc_rules.json", not looser, "; ".join(looser) or "all at or above")
    return res


if __name__ == "__main__":
    out = check(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for x in out:
        print(f"  {x['status']}  {x['check']}: {x['detail']}")
    sys.exit(1 if any(x["status"] != "PASS" for x in out) else 0)
