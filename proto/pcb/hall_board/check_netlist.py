#!/usr/bin/env python3
"""Net-by-net check of the exported netlist against the intended connections, written here independently of the
schematic generator (from DESIGN.md sections 3 and 5 and TI SLYS042D table 6-1).

    python3 check_netlist.py [netlist]        (plain Python 3; default P1_M-E03_hall-board.net)

Prints every net with its pins, every difference, and the part fields; writes reports/netlist_check.txt.
Exit code 1 on any difference."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.sexp import find, find_all, load  # noqa: E402

NET = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "P1_M-E03_hall-board.net")

# pin -> (net, what the pin is, per its own source)
INTENDED = {
    ("U1", "1"): ("GND", "TMAG5231 GND [DS table 6-1]"),
    ("U1", "2"): (None, "TMAG5231 NC: left open [DS table 6-1]"),
    ("U1", "3"): ("HALL", "TMAG5231 OUT, push-pull, low = magnet [DS]"),
    ("U1", "4"): ("+3V3_SW", "TMAG5231 VCC 1.65-5.5 V [DS]"),
    ("U1", "5"): ("GND", "TMAG5231 thermal pad, float or GND [DS]: GND"),
    ("C1", "1"): ("+3V3_SW", "decoupling at VCC [DS 9.3]"),
    ("C1", "2"): ("GND", ""),
    ("RT1", "1"): ("T_DECK", "deck NTC, pulled up on the fan board"),
    ("RT1", "2"): ("GND", ""),
    ("J1", "1"): ("+3V3_SW", "drum cable pin 1 [DEF 5.5] = fan board J5 pin 1 +3V3_SW"),
    ("J1", "2"): ("GND", "drum cable pin 2 = fan board J5 pin 2 GND"),
    ("J1", "3"): ("HALL", "drum cable pin 3 = fan board J5 pin 3 HALL"),
    ("J1", "4"): ("T_INTAKE", "drum cable pin 4 = fan board J5 pin 4 T_INTAKE"),
    ("J1", "5"): ("T_DECK", "drum cable pin 5 = fan board J5 pin 5 T_DECK"),
    ("J2", "1"): ("T_INTAKE", "intake probe pin 1 = sensor [DEF 5.5]"),
    ("J2", "2"): ("GND", "intake probe pin 2 = return"),
    ("TP1", "1"): ("+3V3_SW", "test pad"),
    ("TP2", "1"): ("GND", "test pad"),
    ("TP3", "1"): ("HALL", "test pad"),
    ("TP4", "1"): ("T_DECK", "test pad"),
    ("TP5", "1"): ("T_INTAKE", "test pad"),
}
FOOTPRINT = {"U1": "sensor:TMAG5231_X2SON-4_DMR0004A", "C1": "Capacitor_SMD:C_0402_1005Metric",
             "RT1": "sensor:NTC_0402_NCU15", "J1": "sensor:PicoBlade_53261-0571_EdgeMouth",
             "J2": "sensor:PicoBlade_53261-0271_EdgeMouth"}
LCSC = {"U1": "C5220594", "C1": "C1525", "RT1": "C333993", "J1": "C392176", "J2": "C177225"}


def main():
    n = load(NET)
    lines, bad = [], 0
    got = {}
    for net in find_all(find(n, "nets"), "net"):
        name = str(find(net, "name")[1]).lstrip("/")
        nodes = [(str(find(x, "ref")[1]), str(find(x, "pin")[1])) for x in find_all(net, "node")]
        for nd in nodes:
            got[nd] = None if name.startswith("unconnected-") else name
        if not name.startswith("unconnected-"):
            lines.append(f"NET {name:9s} " + " ".join(f"{r}.{p}" for r, p in sorted(nodes)))
    for key, (want, why) in sorted(INTENDED.items()):
        have = got.get(key, "MISSING")
        ok = have == want
        bad += not ok
        lines.append(f"{'ok  ' if ok else 'DIFF'} {key[0]}.{key[1]:2s} want {str(want):9s} have {str(have):9s} {why}")
    for key in sorted(set(got) - set(INTENDED)):
        bad += 1
        lines.append(f"DIFF {key[0]}.{key[1]} is in the netlist but not intended ({got[key]})")
    comps = {str(find(c, "ref")[1]): c for c in find_all(find(n, "components"), "comp")}
    for ref, fp in FOOTPRINT.items():
        c = comps.get(ref)
        f = str(find(c, "footprint")[1]) if c else "MISSING"
        fields = {}
        if c and find(c, "fields"):
            for fl in find_all(find(c, "fields"), "field"):
                fields[str(find(fl, "name")[1])] = str(fl[-1])
        ok = f == fp and fields.get("LCSC") == LCSC[ref]
        bad += not ok
        lines.append(f"{'ok  ' if ok else 'DIFF'} {ref:4s} footprint {f}  LCSC {fields.get('LCSC')}  {fields.get('MPN')}")
    lines.append(f"RESULT: {len(INTENDED)} pins and {len(FOOTPRINT)} parts checked, {bad} differences")
    text = "\n".join(lines)
    print(text)
    os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
    open(os.path.join(HERE, "reports", "netlist_check.txt"), "w").write(text + "\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
