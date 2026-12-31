#!/bin/bash
# Rebuild library, schematic, reports. Run from anywhere.
set -e
cd "$(dirname "$0")"
N=P1_R5_board20
python3 make_lib.py
python3 make_models.py
python3 setup_project.py
kpython make_schematic.py
kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json $N.kicad_sch
kicad-cli sch export netlist --format kicadsexpr -o $N.net $N.kicad_sch
python3 check_netlist.py
python3 check_parts.py
python3 fixed_geometry.py
