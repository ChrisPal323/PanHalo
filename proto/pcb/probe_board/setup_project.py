#!/usr/bin/env python3
"""Project set-up:   python3 setup_project.py
1. tools/jlc/make_project.py (JLC 2-layer rules, minimums, net classes); the master rule files are not touched;
2. the sensor boards' shared library (../lib_sensor/sensor.pretty, sensor.kicad_sym) added to the library tables."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.abspath(os.path.join(HERE, ".."))
NAME = "P1_M-E04_probe-board"
subprocess.run([sys.executable, os.path.join(PCB, "tools", "jlc", "make_project.py"), HERE, NAME, "--layers", "2"], check=True)
for table, ext in (("fp-lib-table", "sensor.pretty"), ("sym-lib-table", "sensor.kicad_sym")):
    path = os.path.join(HERE, table)
    text = open(path).read().rstrip()
    if '(name "sensor")' not in text:
        text = text[:-1] + (f'  (lib (name "sensor")(type "KiCad")(uri "${{KIPRJMOD}}/../lib_sensor/{ext}")(options "")'
                            f'(descr "PanHalo sensor-board parts"))\n)')
    open(path, "w").write(text + "\n")
pro_path = os.path.join(HERE, NAME + ".kicad_pro")
pro = json.load(open(pro_path))
pro.setdefault("text_variables", {})["BOARD"] = NAME
json.dump(pro, open(pro_path, "w"), indent=2)
print("project ready:", pro_path)
