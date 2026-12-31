#!/usr/bin/env python3
"""Compare KiCad's exported netlist with (1) what make_schematic.py meant and (2) intent.txt, typed by hand.
Every pin of every part must be covered by intent.txt, and no part may exist that it does not name."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.sexp import load, find, find_all  # noqa: E402

n = load(os.path.join(HERE, "P1_R5_board20.net"))
got, val = {}, {}
for net in find_all(find(n, "nets"), "net"):
    for x in find_all(net, "node"):
        got[(str(find(x, "ref")[1]), str(find(x, "pin")[1]))] = str(find(net, "name")[1]).lstrip("/")
for x in find_all(find(n, "components"), "comp"):
    val[str(find(x, "ref")[1])] = str(find(x, "value")[1])
bad, seen = [], set()

want = {}
for l in open(os.path.join(HERE, "reports", "schematic_nets.txt")):
    p = l.split()
    for node in p[1:]:
        want[tuple(node.rsplit(".", 1))] = p[0]
b1 = [f"{k}: script {v}, netlist {got.get(k)}" for k, v in want.items() if got.get(k) != v]


def pin(ref, p, net, what):
    seen.add((ref, p))
    g = got.get((ref, p))
    if net == "-":
        if g is not None and not g.startswith("unconnected-"):
            bad.append(f"{ref}.{p} ({what}) must be open, netlist {g}")
    elif g != net:
        bad.append(f"{ref}.{p} ({what}) must be {net}, netlist {g}")


def two(ref, value, a, b):
    seen.update({(ref, "1"), (ref, "2")})
    if val.get(ref, "").replace(" ", "_") != value:
        bad.append(f"{ref} value must be {value}, netlist {val.get(ref)}")
    if {got.get((ref, "1")), got.get((ref, "2"))} != {a, b}:
        bad.append(f"{ref} must join {a} and {b}, netlist {got.get((ref, '1'))} and {got.get((ref, '2'))}")


for l in open(os.path.join(HERE, "intent.txt")):
    p = l.split("#")[0].split()
    if not p:
        continue
    if p[1] == "=":
        two(p[0], p[2], p[3], p[4])
    else:
        for q in p[1].split(","):
            pin(p[0], q, p[3], p[2])
for k in range(1, 37):
    a = got.get((f"D{10 + k}", "2"))
    pin(f"D{10 + k}", "1", f"LED_K{(k - 1) // 12 + 1}", "cathode")
    seen.add((f"D{10 + k}", "2"))
    two(f"R{30 + k}", "2.2k", "VBAT", a)
    if sorted(x for x, y in got.items() if y == a) != sorted([(f"D{10 + k}", "2"), (f"R{30 + k}", "1" if got[(f"R{30 + k}", "1")] == a else "2")]):
        bad.append(f"LED {k}: anode net {a} is shared")
missing = [k for k in got if k not in seen]
extra = [r for r in val if r not in {a for a, b in seen}]
out = [f"parts in the netlist: {len(val)}; pins: {len(got)}",
       f"1. against the generator's own list: {len(want)} pins, {len(b1)} mismatches"] + b1 + \
      [f"2. against intent.txt (typed by hand): {len(seen)} pins, {len(bad)} wrong"] + bad + \
      [f"3. pins not covered by intent.txt: {len(missing)} {missing[:10]}; parts not named in it: {len(extra)} {extra[:10]}"]
print("\n".join(out))
open(os.path.join(HERE, "reports", "netlist_check.txt"), "w").write("\n".join(out) + "\n")
sys.exit(1 if b1 or bad or missing or extra else 0)
