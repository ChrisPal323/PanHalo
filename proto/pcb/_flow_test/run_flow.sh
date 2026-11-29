#!/bin/bash
# run_flow.sh: the whole flow test, from nothing to a checked JLCPCB package, in one command.
# Run on the host after tools/install_toolchain.sh:
#     bash /home/user/panhalo/proto/pcb/_flow_test/run_flow.sh
# Steps: project set-up -> project library -> schematic -> ERC -> netlist -> board (place,
# Freerouting, ground pours) -> release package and its checks (jlc_fab.py) -> negative tests.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
TOOLS="$HERE/../tools"
cd "$HERE"
echo "== project set-up (JLC rules, net classes, library tables)"
python3 "$TOOLS/jlc/make_project.py" "$HERE" flow_test --layers 2
echo "== project library (footprint copies with 3D models) and envelope models"
python3 "$TOOLS/models3d/make_models.py"
python3 "$TOOLS/make_lib.py"
echo "== schematic"
kpython make_schematic.py
echo "== ERC"
kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json flow_test.kicad_sch
echo "== netlist"
kicad-cli sch export netlist --format kicadsexpr -o flow_test.net flow_test.kicad_sch
echo "== board: place, autoroute, pour"
kpython make_board.py
echo "== release package and checks"
python3 "$TOOLS/jlc/jlc_fab.py" flow_test.kicad_pro
echo "== negative tests (every check must catch its seeded fault)"
kpython negative_tests.py
echo "== flow test complete"
