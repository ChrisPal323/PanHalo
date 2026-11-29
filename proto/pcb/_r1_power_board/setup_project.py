#!/usr/bin/env python3
"""Project set-up for the power board (and, with an argument, the Hall board):

    python3 setup_project.py [<project_dir> <name>]

1. runs tools/jlc/make_project.py (JLC rules, board-setup minimums, net classes from jlc_rules.json);
2. adds the boards' own library (proto/pcb/lib_power) to the project's fp-lib-table and sym-lib-table;
3. adds project-only net-class patterns so the 12 V fan path and the motor phases carry the
   Power-class minimum width (0.3 mm) in DRC. The master rule files are not touched.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.abspath(os.path.join(HERE, ".."))
prj = os.path.abspath(sys.argv[1]) if len(sys.argv) > 2 else HERE
name = sys.argv[2] if len(sys.argv) > 2 else "power_board"
layers = sys.argv[3] if len(sys.argv) > 3 else ("4" if name == "power_board" else "2")   # rev C: power board 4 layers

subprocess.run([sys.executable, os.path.join(PCB, "tools", "jlc", "make_project.py"), prj, name, "--layers", layers],
               check=True)
for table, kind, ext in (("fp-lib-table", "fp_lib_table", "pwr.pretty"), ("sym-lib-table", "sym_lib_table", "pwr.kicad_sym")):
    path = os.path.join(prj, table)
    text = open(path).read().rstrip()
    assert text.endswith(")")
    entry = (f'  (lib (name "lib_power")(type "KiCad")(uri "${{KIPRJMOD}}/../lib_power/{ext}")(options "")'
             f'(descr "PanHalo power board and Hall board parts"))\n')
    if "lib_power" not in text:
        text = text[:-1] + entry + ")"
    open(path, "w").write(text + "\n")

pro_path = os.path.join(prj, name + ".kicad_pro")
pro = json.load(open(pro_path))
pats = pro["net_settings"]["netclass_patterns"]
extra = [("Power", "+12V_BOOST"), ("Power", "TSTAT_A"),
         ("Power", "MOT_U"), ("Power", "MOT_V"), ("Power", "MOT_W"),
         ("Power", "TSTAT_B"), ("Power", "+12V_FAN")]
# rev C: the 12 V chain's main current path is drawn 1.0 mm wide by make_board.py (locked); the router adds only the
# branches (dividers, test pads, capacitors) at the Power-class width. The INA219's sense lines are separate nets
# (SENSE_P/SENSE_N) joined at the shunt's pads by net ties, so no branch can carry fan current through them, and
# TSTAT_B and +12V_FAN can be Power class.
# Rev C (after the first routing): +3V3_SW and HALL_VCC (about 5 mA), MOT_FB_BK and MOT_SW_BK (the MCF8316A's
# buck, 20-50 mA) are signal class (0.2 mm, DESIGN.md section 8): their pins are 0.25-0.3 mm wide on a 0.5 mm
# pitch, where a 0.3 mm floor cannot be met by the router's neck-down into the pin.
DROP = {"+3V3*", "HALL_VCC", "MOT_FB_BK", "MOT_SW_BK"}
pats[:] = [x for x in pats if not (x["netclass"] == "Power" and x["pattern"].lstrip("/") in DROP)]
# The TPS61088's pins are 0.24 mm wide on a 0.5 mm pitch, so its VIN and SW pins cannot take the master
# HighCurrent minimum (0.8 mm). In this project VBAT_SW and SW_BOOST are Power class (0.3 mm floor) instead;
# their current paths are drawn wide by make_board.py and locked (widths in DESIGN.md section 8).
pats[:] = [x for x in pats if not (x["netclass"] == "HighCurrent" and x["pattern"].lstrip("/") in ("VBAT_SW", "SW_*"))]
extra += [("Power", "VBAT_SW"), ("Power", "SW_BOOST")]
for nc, p in extra:
    for pat in (p, "/" + p):
        if {"netclass": nc, "pattern": pat} not in pats:
            pats.append({"netclass": nc, "pattern": pat})
pro.setdefault("text_variables", {})["BOARD"] = name
# Project-only DRC rule (rules_guard reports it as such; the master rules are unchanged): a through-hole connector's
# ground pin may resolve to the pour with one thermal spoke on a layer. These pins (J1 3-4, J2, J4, J5) sit
# among tracks on the outer layers; each still has four layers of ground (In1 solid) and at least one spoke on
# every layer, which DRC still checks.
if name == "power_board":
    dru = os.path.join(prj, name + ".kicad_dru")
    text = open(dru).read()
    # (the form "(constraint min_resolved_spokes (min 1))" is NOT valid for kicad-cli 9.0.8: it silently drops the
    # whole rules file, which rules_guard.py does not detect; the bare count is the valid form)
    if "PB connector ground spokes" in text:
        text = text[:text.index("# ---- project-only rule (power board rev C")].rstrip() + "\n"
    if True:
        text = text.rstrip() + """

# ---- project-only rule (power board rev C, setup_project.py)
(rule "PB connector ground spokes"
	(condition "A.Type == 'Pad' && A.Pad_Type == 'Through-hole' && A.NetName == 'GND'")
	(constraint min_resolved_spokes 1))
"""
        open(dru, "w").write(text)
json.dump(pro, open(pro_path, "w"), indent=2)
print("project ready:", pro_path)
