#!/bin/bash
# Rebuild and re-check P1_M-E04_probe-board from nothing (about two minutes). Run from anywhere on the host.
set -e
cd "$(dirname "$0")"
python3 ../lib_sensor/make_lib.py
python3 setup_project.py
python3 calcs.py > /dev/null
kpython make_schematic.py
kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_M-E04_probe-board.kicad_sch
kicad-cli sch export netlist --format kicadsexpr -o P1_M-E04_probe-board.net P1_M-E04_probe-board.kicad_sch
python3 check_netlist.py > /dev/null
kpython make_board.py
python3 ../tools/jlc/jlc_fab.py P1_M-E04_probe-board.kicad_pro --layers 2 | tail -1
kpython ../lib_sensor/make_panel.py probe_board 2>&1 | grep wrote
python3 ../lib_sensor/panel_fab.py probe_board | tail -1
