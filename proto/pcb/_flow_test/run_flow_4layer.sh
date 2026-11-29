#!/bin/bash
# run_flow_4layer.sh: the flow test on a 4-layer copy of the test board, to prove the 4-layer rules,
# inner-layer Gerbers and the release checks. Builds proto/pcb/_flow_test_4layer/ (a sibling folder,
# because project folders must sit directly in proto/pcb/) from the 2-layer test's schematic.
# Run on the host after run_flow.sh:   bash /home/user/panhalo/proto/pcb/_flow_test/run_flow_4layer.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
TOOLS="$HERE/../tools"
OUT="$HERE/../_flow_test_4layer"
rm -rf "$OUT"
mkdir -p "$OUT/reports"
cp "$HERE/flow_test.kicad_sch" "$OUT/"
cd "$OUT"
echo "== project set-up, 4 layers"
python3 "$TOOLS/jlc/make_project.py" "$OUT" flow_test --layers 4
echo "== ERC and netlist"
kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json flow_test.kicad_sch
kicad-cli sch export netlist --format kicadsexpr -o flow_test.net flow_test.kicad_sch
echo "== board: same placement, 4 layers, ground on both inner layers"
FLOW_LAYERS=4 FLOW_DIR="$OUT" kpython "$HERE/make_board.py"
echo "== release package and checks"
python3 "$TOOLS/jlc/jlc_fab.py" flow_test.kicad_pro --layers 4
echo "== 4-layer flow test complete"
