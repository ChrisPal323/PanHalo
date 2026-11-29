#!/bin/bash
# drc_copy.sh board.kicad_pcb out.json : DRC of any copy of the board under the project's rules (copies the project
# and rules files next to it with the matching name, in route/drc/).
H=$(cd "$(dirname "$0")" && pwd); N=P1_M-E02_fan-board; D=$H/route/drc
cp "$1" $D/$N.kicad_pcb; cp $H/$N.kicad_pro $H/$N.kicad_dru $D/; cp $H/fp-lib-table $H/sym-lib-table $D/ 2>/dev/null
kicad-cli pcb drc --format json --severity-all --schematic-parity -o "$2" $D/$N.kicad_pcb > /dev/null 2>&1
