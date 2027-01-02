#!/usr/bin/env python3
"""Project files for JLCPCB (4 layers) plus this board's own library, net classes and one design rule of its own. Plain Python 3."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "P1_R5_board20"
subprocess.check_call([sys.executable, os.path.join(HERE, "..", "tools", "jlc", "make_project.py"), HERE, NAME, "--layers", "4"])
for f, uri in (("fp-lib-table", "p20.pretty"), ("sym-lib-table", "p20.kicad_sym")):
    kind = "fp_lib_table" if f.startswith("fp") else "sym_lib_table"
    open(os.path.join(HERE, f), "w").write(
        f'({kind}\n  (version 7)\n  (lib (name "p20")(type "KiCad")(uri "${{KIPRJMOD}}/lib/{uri}")(options "")(descr "R5 board 20"))\n)\n')
p = os.path.join(HERE, NAME + ".kicad_pro")
pro = json.load(open(p))
pat = pro["net_settings"]["netclass_patterns"]
# the driver's own converter (DRV_BSW, DRV_BUCK, at most 0.15 A) stays in the Default class: 0.25 wide at its 0.5 pitch pins
# wide nets of this board: class Power (0.5 wide; pours where the current is above 0.5 A, see STATUS.md)
for n in ("MOT_*", "CHG_SW", "CHG_PMID", "CHG_SNS", "PROT_DD", "VIN_3V3", "BUCK_SW", "MID_COM", "MID_SAFE"):
    for m in (n, "/" + n):              # KiCad writes nets named by a label with a leading "/"
        if not any(q["pattern"] == m for q in pat):
            pat.append({"netclass": "Power", "pattern": m})
json.dump(pro, open(p, "w"), indent=2)
# Revision 4, one rule of this board only, added behind the copy of tools/jlc/jlcpcb_4layer.kicad_dru (in KiCad the last rule
# that fits wins): the 16 signal lands of the USB socket J1 stand 0.20 from the routed end of the notch, which is JLC's own
# limit and 0.10 more than the socket's maker draws. Every other piece of copper keeps the 0.30 of "JLC copper to board edge".
RULE = """
# ---- board 20 only (setup_project.py) ----
(rule "USB socket lands to the routed notch: 0.2 (JLC's limit), these 16 lands only"
	(condition "A.Type == 'Pad' && A.Pad_Type == 'SMD' && A.memberOfFootprint('J1')")
	(constraint edge_clearance (min 0.2mm)))
"""
with open(os.path.join(HERE, NAME + ".kicad_dru"), "a") as f:
    f.write(RULE)
print("net class patterns:", ", ".join(f"{q['pattern']}={q['netclass']}" for q in pat))
