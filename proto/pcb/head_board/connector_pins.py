"""python3 connector_pins.py -> reports/connector_pins.csv: every pin of every connector, test pad and the module
with its net (from the schematic's exported netlist), for the firmware job (definition 8.1 'Also')."""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "P1_M-E01_head-board.net")).read()
rows = []
blocks = re.split(r'\n\s*\(net \(code ', t[t.index("(nets"):])[1:]
for blk in blocks:
    net = re.search(r'\(name "([^"]*)"\)', blk).group(1)
    for n in re.finditer(r'\(node \(ref "([^"]+)"\) \(pin "([^"]+)"\)(?: \(pinfunction "([^"]*)"\))?', blk):
        ref, pin, fn = n.group(1), n.group(2), n.group(3) or ""
        if re.match(r"(J|TP|U1$|SW)", ref):
            rows.append((ref, pin, fn, net.lstrip("/")))
key = lambda r: (re.sub(r"\d", "", r[0]), int(re.sub(r"\D", "", r[0]) or 0), int(r[1]) if r[1].isdigit() else 999, r[1])
rows.sort(key=key)
with open(os.path.join(HERE, "reports", "connector_pins.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ref", "pin", "pin name", "net"])
    w.writerows(rows)
print(len(rows), "rows")
for r in rows:
    if r[0] in ("J1", "J2", "J3", "J5"):
        print(r)
