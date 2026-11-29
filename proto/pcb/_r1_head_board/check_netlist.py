"""Compare the netlist KiCad exports from the schematic with the connections make_schematic.py
intended (reports/schematic_nets.txt). Any pin on a different net, or missing, is listed.
    python3 check_netlist.py      (plain Python 3)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.sexp import load, find, find_all

want = {}
for line in open(os.path.join(HERE, "reports", "schematic_nets.txt")):
    parts = line.split()
    for node in parts[1:]:
        ref, pin = node.rsplit(".", 1)
        want[(ref, pin)] = parts[0]
n = load(os.path.join(HERE, "P1_M-E01_head-board.net"))
got = {}
for net in find_all(find(n, "nets"), "net"):
    name = str(find(net, "name")[1]).lstrip("/")
    for x in find_all(net, "node"):
        got[(str(find(x, "ref")[1]), str(find(x, "pin")[1]))] = name
bad = []
for k, v in sorted(want.items()):
    g = got.get(k)
    if g != v:
        bad.append(f"{k[0]}.{k[1]}: intended {v}, netlist {g}")
extra = sorted(k for k in got if k not in want and not got[k].startswith("unconnected"))
print(f"{len(want)} intended pin connections, {len(got)} pins in the netlist")
print("mismatches:", len(bad))
for b in bad: print("  ", b)
print("pins in the netlist on a named net but not intended:", [f"{r}.{p}={got[(r,p)]}" for r, p in extra])
sys.exit(1 if bad else 0)
