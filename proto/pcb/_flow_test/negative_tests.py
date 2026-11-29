"""Negative tests: prove that the checks catch faults, not only that a good board passes.

Each test copies the flow-test project into proto/pcb/_neg_work/ (deleted afterwards), puts in
ONE deliberate fault, runs the check, and passes only if the check reports the expected
violation. Run inside the KiCad chroot after the good flow has run:

    kpython negative_tests.py            -> reports/negative_tests.json, exit 1 if any test fails
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PCB_ROOT = os.path.abspath(os.path.join(HERE, ".."))
WORK = os.path.join(PCB_ROOT, "_neg_work")
sys.path.insert(0, os.path.join(PCB_ROOT, "tools"))
import pcbnew  # noqa: E402

RESULTS = []


def fresh():
    if os.path.isdir(WORK):
        shutil.rmtree(WORK)
    os.makedirs(os.path.join(WORK, "reports"))
    for f in ("flow_test.kicad_pro", "flow_test.kicad_dru", "flow_test.kicad_sch", "flow_test.kicad_pcb",
              "fp-lib-table", "sym-lib-table"):
        shutil.copy(os.path.join(HERE, f), WORK)
    return WORK


def run(cmd):
    r = subprocess.run(cmd, cwd=WORK, capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout + r.stderr


def erc_types():
    code, txt = run(["kicad-cli", "sch", "erc", "--format", "json", "--severity-all", "--exit-code-violations",
                     "-o", "reports/erc.json", "flow_test.kicad_sch"])
    d = json.load(open(os.path.join(WORK, "reports", "erc.json")))
    return code, sorted({v["type"] for s in d["sheets"] for v in s["violations"]})


def drc_types():
    code, txt = run(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-all", "--schematic-parity",
                     "--exit-code-violations", "-o", "reports/drc.json", "flow_test.kicad_pcb"])
    d = json.load(open(os.path.join(WORK, "reports", "drc.json")))
    types = {v["type"] for v in d["violations"]}
    if d["unconnected_items"]:
        types.add("unconnected_items")
    types |= {"parity:" + v["type"] for v in d["schematic_parity"]}
    return code, sorted(types), txt


def record(name, fault, expect, got, code):
    ok = expect in got and code != 0
    RESULTS.append({"test": name, "fault": fault, "expected": expect, "reported": got, "exit_code": code,
                    "status": "PASS" if ok else "FAIL"})
    print(f"{'PASS' if ok else 'FAIL'}  {name}: expected {expect}, got {got} (exit {code})")


def edit_board(fn):
    path = os.path.join(WORK, "flow_test.kicad_pcb")
    b = pcbnew.LoadBoard(path)
    fn(b)
    pcbnew.SaveBoard(path, b)


def tracks(b, net=None, cls=None):
    out = []
    for t in b.GetTracks():
        if t.GetClass() != "PCB_TRACK":
            continue
        if net and t.GetNetname() != net:
            continue
        if cls and t.GetNetClassName() != cls:
            continue
        out.append(t)
    return out


def longest(ts):
    return max(ts, key=lambda t: t.GetLength())


# ---------------------------------------------------------------- ERC
def t_open_pin():
    fresh()
    env = dict(os.environ, FLOW_FAULT="open_pin", FLOW_OUT=os.path.join(WORK, "flow_test.kicad_sch"))
    subprocess.run([sys.executable, os.path.join(HERE, "make_schematic.py")], env=env, check=True,
                   capture_output=True)
    code, got = erc_types()
    record("ERC: pin left open", "J1 pin A8 (SBU1) neither wired nor marked no-connect", "pin_not_connected", got, code)


def t_no_pwr_flag():
    fresh()
    env = dict(os.environ, FLOW_FAULT="no_pwr_flag", FLOW_OUT=os.path.join(WORK, "flow_test.kicad_sch"))
    subprocess.run([sys.executable, os.path.join(HERE, "make_schematic.py")], env=env, check=True,
                   capture_output=True)
    code, got = erc_types()
    record("ERC: supply net with no source", "VBUS has no PWR_FLAG (nothing marked as driving it)",
           "power_pin_not_driven", got, code)


# ---------------------------------------------------------------- DRC
def t_thin_track():
    fresh()
    edit_board(lambda b: longest(tracks(b, cls="Default")).SetWidth(pcbnew.FromMM(0.12)))
    code, got, _ = drc_types()
    record("DRC: track below JLC minimum", "one signal track set to 0.12 mm (rule 0.15 mm)", "track_width", got, code)


def t_thin_power():
    fresh()
    edit_board(lambda b: longest(tracks(b, net="VBUS")).SetWidth(pcbnew.FromMM(0.25)))
    code, got, _ = drc_types()
    record("DRC: power track below its class minimum", "one VBUS track set to 0.25 mm (Power class rule 0.3 mm; "
           "above the global 0.15 mm, so only the class rule can catch it)", "track_width", got, code)


def t_clearance():
    fresh()

    def f(b):
        t = longest(tracks(b, net="/LED_K"))
        v = pcbnew.PCB_VIA(b)
        mid = (t.GetStart() + t.GetEnd()) / 2
        v.SetPosition(pcbnew.VECTOR2I(int(mid.x), int(mid.y + pcbnew.FromMM(0.5))))
        v.SetWidth(pcbnew.FromMM(0.6)); v.SetDrill(pcbnew.FromMM(0.3))
        v.SetNet(b.FindNet("+3V3"))
        b.Add(v)
    edit_board(f)
    code, got, _ = drc_types()
    record("DRC: copper too close", "a +3V3 via 0.5 mm from an LED_K track centre (gap about 0.1 mm)",
           "clearance", got, code)


def t_unrouted():
    fresh()

    def f(b):
        b.Remove(longest(tracks(b, net="/LED_A")))
    edit_board(f)
    code, got, _ = drc_types()
    record("DRC: connection left unrouted", "the LED_A track removed", "unconnected_items", got, code)


def t_edge():
    fresh()

    def f(b):
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(120), pcbnew.FromMM(129.8)))
        t.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(125), pcbnew.FromMM(129.8)))
        t.SetWidth(pcbnew.FromMM(0.2)); t.SetLayer(pcbnew.B_Cu); t.SetNet(b.FindNet("GND"))
        b.Add(t)
    edit_board(f)
    code, got, _ = drc_types()
    record("DRC: copper too close to the board edge", "a track 0.1 mm from the bottom edge (rule 0.3 mm)",
           "copper_edge_clearance", got, code)


def t_small_via():
    fresh()

    def f(b):
        v = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"][0]
        v.SetDrill(pcbnew.FromMM(0.2))
    edit_board(f)
    code, got, _ = drc_types()
    record("DRC: via drill below JLC minimum", "one via drill set to 0.2 mm (rule 0.3 mm)", "drill_out_of_range",
           got, code)


def t_parity():
    fresh()

    def f(b):
        b.Remove([fp for fp in b.GetFootprints() if fp.GetReference() == "R3"][0])
    edit_board(f)
    code, got, _ = drc_types()
    record("DRC: board differs from schematic", "footprint R3 deleted from the board", "parity:missing_footprint",
           got, code)


def _rules_fault(kind):
    """A 0.25 mm VBUS track (only the Power-class rule catches it) plus a broken or missing rules
    file. kicad-cli alone misses it (found while proving the flow); rules_guard must catch it."""
    sys.path.insert(0, os.path.join(PCB_ROOT, "tools", "jlc"))
    import rules_guard
    fresh()
    edit_board(lambda b: longest(tracks(b, net="VBUS")).SetWidth(pcbnew.FromMM(0.25)))
    p = os.path.join(WORK, "flow_test.kicad_dru")
    if kind == "broken":
        with open(p, "a") as f:
            f.write('\n(rule "broken" (constraint track_width (min 0.15mm))\n')     # one bracket short
    else:
        os.remove(p)
    code, got, _ = drc_types()
    guard = rules_guard.check(os.path.join(WORK, "flow_test.kicad_pro"), 2)
    caught = any(g["status"] == "FAIL" for g in guard)
    RESULTS.append({"test": f"rules file {kind}: kicad-cli DRC alone vs the flow's guard",
                    "fault": f"rules file {kind} AND a 0.25 mm VBUS track that only the Power-class rule catches",
                    "kicad_cli_reported": got, "kicad_cli_exit": code,
                    "kicad_cli_caught_it": "track_width" in got,
                    "guard": [g for g in guard if g["status"] == "FAIL"],
                    "status": "PASS" if caught else "FAIL",
                    "note": "kicad-cli 9.0.8 drops the custom rules without a message; jlc_fab.py runs "
                            "rules_guard and a live rules canary so this cannot pass unseen"})
    print(f"{'PASS' if caught else 'FAIL'}  rules file {kind}: kicad-cli got {got} (exit {code}); "
          f"guard {'caught it' if caught else 'MISSED it'}")


def t_broken_rules():
    _rules_fault("broken")


def t_missing_rules():
    _rules_fault("missing")


# ---------------------------------------------------------------- release script (jlc_fab.py)
def _fab(check_name, fault):
    """Run jlc_fab.py (without the STEP step, so it runs inside the chroot) on the faulty copy;
    the named check must FAIL and the script must exit non-zero."""
    code, _ = run([sys.executable, os.path.join(PCB_ROOT, "tools", "jlc", "jlc_fab.py"),
                   os.path.join(WORK, "flow_test.kicad_pro"), "--no-step"])
    rep = json.load(open(os.path.join(WORK, "reports", "fab_report.json")))
    got = sorted({c["check"] for c in rep["checks"] if c["status"] == "FAIL"})
    record(f"release script: {fault}", fault, check_name, got, code)


def t_fab_no_lcsc():
    fresh()
    p = os.path.join(WORK, "flow_test.kicad_sch")
    s = open(p).read()
    assert s.count('"LCSC" "C21190"') == 1
    open(p, "w").write(s.replace('"LCSC" "C21190"', '"LCSC" ""'))
    _fab("every assembled part has an LCSC number", "R3 has no LCSC number")


def t_fab_bottom():
    fresh()

    def f(b):
        fp = [x for x in b.GetFootprints() if x.GetReference() == "R3"][0]
        fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)
    edit_board(f)
    _fab("all parts on one side", "R3 moved to the bottom side")


if __name__ == "__main__":
    tests = [t_open_pin, t_no_pwr_flag, t_thin_track, t_thin_power, t_clearance, t_unrouted, t_edge,
             t_small_via, t_parity, t_broken_rules, t_missing_rules, t_fab_no_lcsc, t_fab_bottom]
    only = sys.argv[1:]
    for t in tests:
        if only and t.__name__ not in only:
            continue
        try:
            t()
        except Exception as e:  # a crash is a failed test, not a silent pass
            RESULTS.append({"test": t.__name__, "status": "FAIL", "error": repr(e)})
            print("FAIL ", t.__name__, repr(e))
    if os.path.isdir(WORK):
        shutil.rmtree(WORK)
    out = os.path.join(HERE, "reports", "negative_tests.json" if not only else "negative_tests_partial.json")
    json.dump(RESULTS, open(out, "w"), indent=1)
    bad = [r for r in RESULTS if r["status"] != "PASS"]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} negative tests caught their fault -> {out}")
    sys.exit(1 if bad else 0)
