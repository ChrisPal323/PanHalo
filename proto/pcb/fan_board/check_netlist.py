#!/usr/bin/env python3
"""Net-by-net check: the netlist KiCad exports from the schematic against the connections the generator intended
(reports/schematic_nets.txt, written by make_schematic.py), and against an independent pin-function table for the
chips (TABLE below, typed from the datasheet tables / R10, not from the generator). Writes reports/netlist_check.txt."""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "P1_M-E02_fan-board"
net = os.path.join(HERE, NAME + ".net")
subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadsexpr", "-o", net, os.path.join(HERE, NAME + ".kicad_sch")],
               check=True, capture_output=True)
t = open(net).read()
exported = {}
for m in re.finditer(r'\(net \(code "?\d+"?\) \(name "([^"]*)"\)(.*?)\)\s*(?=\(net |\)\s*\)\s*$)', t, re.S):
    name = m.group(1).lstrip("/")
    nodes = set(re.findall(r'\(node \(ref "([^"]+)"\) \(pin "([^"]+)"\)', m.group(2)))
    exported[name] = nodes
intended = {}
for line in open(os.path.join(HERE, "reports", "schematic_nets.txt")):
    n, *nodes = line.split()
    intended[n] = set(tuple(x.split(".", 1)) for x in nodes)
out = []
P = lambda s: (out.append(s), print(s))
bad = 0
for n, nodes in sorted(intended.items()):
    e = exported.get(n)
    if e is None:
        cand = [k for k, v in exported.items() if nodes & v]
        P(f"MISSING net {n}: its pins are on {cand}"); bad += 1
    elif e != nodes:
        P(f"DIFF {n}: extra {sorted(e - nodes)} missing {sorted(nodes - e)}"); bad += 1
for n in exported:
    if n not in intended and not n.startswith("unconnected-") and not n.startswith("Net-("):
        P(f"EXTRA net in export: {n} {sorted(exported[n])}"); bad += 1
P(f"intended nets {len(intended)}, exported named nets {len([n for n in exported if not n.startswith('unconnected-')])}, differences {bad}")
# independent pin-function table (datasheets / R10), typed separately from the generator
TABLE = {
 "U1": {"1": "DRV_DVDD", "2": "GND", "3": "DRV_BUCK", "4": "GND", "5": "DRV_BUCK_SW", "6": "DRV_CPL", "7": "DRV_CPH", "8": "DRV_CP",
        "9": "VM", "10": "VM", "11": "VM", "12": "GND", "13": "MOT_U", "14": "MOT_U", "15": "GND", "16": "MOT_V", "17": "MOT_V",
        "18": "GND", "19": "MOT_W", "20": "MOT_W", "21": "DRVOFF", "26": "GND", "27": "DRV_AVDD", "28": "DRV_SPEED",
        "29": "FG_NFAULT", "30": "DRV_SDA", "31": "DRV_SCL", "32": "GND", "33": "GND", "34": "DRV_DIR", "35": "DRV_BRAKE",
        "38": "DRV_SOX", "40": "FG_NFAULT", "41": "GND"},
 "U2": {"1": "STEPUP_VCC", "2": "STEPUP_EN", "3": "STEPUP_FSW", "4": "SW_STEPUP", "5": "SW_STEPUP", "6": "SW_STEPUP", "7": "SW_STEPUP",
        "8": "STEPUP_BOOT", "9": "VBAT_SW", "10": "STEPUP_SS", "13": "GND", "14": "+9V", "15": "+9V", "16": "+9V", "17": "STEPUP_FB",
        "18": "STEPUP_COMP", "19": "STEPUP_ILIM", "20": "GND", "21": "GND"},
 "U3": {"1": "GND", "3": "EFUSE_EN", "4": "+9V", "5": "9V_FUSED", "6": "EFUSE_FLT", "7": "EFUSE_ILM", "9": "GND"},
 "U4": {"1": "SHUNT_P", "2": "SHUNT_N", "3": "GND", "4": "+3V3_SW", "5": "SCL", "6": "SDA", "7": "GND", "8": "GND"},
 "U5": {"1": "GND", "3": "GND", "4": "T_EXH", "5": "T_INTAKE", "6": "T_DECK", "7": "T_TEST", "8": "+3V3_SW", "9": "SDA", "10": "SCL"},
 "U6": {"1": "+3V3_SW", "3": "GND", "4": "T_BOARD", "5": "HALL", "6": "VM_SENSE", "7": "REF_SENSE", "8": "+3V3_SW", "9": "SDA", "10": "SCL"},
 "J4": {"1": "+3V3_SW", "2": "GND", "3": "SDA", "4": "SCL", "5": "SPEED", "6": "FG_NFAULT"},
 "J5": {"1": "+3V3_SW", "2": "GND", "3": "HALL", "4": "T_INTAKE", "5": "T_DECK"},
 "J1": {"1": "MOT_U", "2": "MOT_V", "3": "MOT_W"}, "J2": {"1": "VBAT_SW", "2": "GND"}, "J3": {"1": "TSTAT_OUT", "2": "VM"},
 "J6": {"1": "T_EXH", "2": "GND"},
 "Q1": {"1": "DRV_AVDD", "2": "DRV_SDA", "3": "SDA"}, "Q2": {"1": "DRV_AVDD", "2": "DRV_SCL", "3": "SCL"}, "Q3": {"1": "HALL", "2": "GND", "3": "EFUSE_EN"},
}
pin_net = {}
for n, nodes in exported.items():
    for r, p in nodes:
        pin_net[(r, p)] = n.lstrip("/")
nt = 0; nbad = 0
for ref, pins in TABLE.items():
    for p, want in pins.items():
        nt += 1
        got = pin_net.get((ref, p))
        if got != want:
            nbad += 1; P(f"PIN {ref}.{p}: table {want}, schematic {got}")
for ref, pins in (("U1", ("22", "23", "24", "25", "36", "37", "39")), ("U2", ("11", "12")), ("U3", ("2", "8")), ("U5", ("2",)), ("U6", ("2",))):
    for p in pins:
        nt += 1
        got = pin_net.get((ref, p), "")
        if got and not got.startswith("unconnected-"):
            nbad += 1; P(f"PIN {ref}.{p} must be OPEN, is on {got}")
P(f"independent pin table: {nt} pins checked, {nbad} differ")
open(os.path.join(HERE, "reports", "netlist_check.txt"), "w").write("\n".join(out) + "\n")
sys.exit(1 if bad or nbad else 0)
