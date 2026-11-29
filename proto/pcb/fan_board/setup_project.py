#!/usr/bin/env python3
"""Fan board M-E02 project set-up:   python3 setup_project.py
1. tools/jlc/make_project.py (JLC rules, minimums, net classes; 4 layers);
2. the board's own library (lib/fb.pretty, lib/fb.kicad_sym) added to the project's library tables;
3. project-only net-class patterns (power paths: Power class, 0.3 mm floor; their real widths are drawn by
   make_board.py and checked in DESIGN.md section 8). The master rule files are not touched."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.abspath(os.path.join(HERE, ".."))
NAME = "P1_M-E02_fan-board"
subprocess.run([sys.executable, os.path.join(PCB, "tools", "jlc", "make_project.py"), HERE, NAME, "--layers", "4"], check=True)
for table, ext in (("fp-lib-table", "fb.pretty"), ("sym-lib-table", "fb.kicad_sym")):
    path = os.path.join(HERE, table)
    text = open(path).read().rstrip()
    if '(name "fb")' not in text:
        text = text[:-1] + (f'  (lib (name "fb")(type "KiCad")(uri "${{KIPRJMOD}}/lib/{ext}")(options "")'
                            f'(descr "PanHalo fan board parts"))\n)')
    open(path, "w").write(text + "\n")
pro_path = os.path.join(HERE, NAME + ".kicad_pro")
pro = json.load(open(pro_path))
pats = pro["net_settings"]["netclass_patterns"]
# power nets of this board: Power class (0.3 mm floor). The 0.25 mm pins of the step-up and driver cannot take the
# HighCurrent floor (0.8 mm); the wide copper is drawn by script and locked.
pats[:] = [x for x in pats if not (x["netclass"] == "HighCurrent" and x["pattern"].lstrip("/") in ("VBAT_SW", "SW_*"))]
pats[:] = [x for x in pats if not (x["netclass"] == "Power" and x["pattern"].lstrip("/") in ("+3V3*",))]
for p in ("VBAT_SW", "SW_STEPUP", "+9V", "9V_FUSED", "TSTAT_OUT", "VM", "MOT_U", "MOT_V", "MOT_W"):
    for pat in (p, "/" + p):
        if {"netclass": "Power", "pattern": pat} not in pats:
            pats.append({"netclass": "Power", "pattern": pat})
# signals 0.15 / 0.15 (the JLC 4-layer floor used is 0.127): the 0.5 mm-pitch pins of the driver, the step-up and the
# ADCs and the 0.65 mm-pitch INA219 (0.15 mm between its pads) need it. Power class gap 0.15 too (U1's ground stubs).
for c in pro["net_settings"]["classes"]:
    if c["name"] == "Default":
        c["track_width"], c["clearance"] = 0.15, 0.15
    if c["name"] == "Power":
        c["clearance"] = 0.15
pro.setdefault("text_variables", {})["BOARD"] = NAME
json.dump(pro, open(pro_path, "w"), indent=2)
print("project ready:", pro_path)
