#!/bin/bash
# Desktop test harness for the prototype firmware (docs/electronics.md A12.6).
# Needs g++ (C++17). Builds the sketch and eight variants against the stand-in
# headers in mock/, in a temporary folder, and runs every scenario. Then runs
# the mutation checks: each rule is broken on purpose in a copy of the sketch,
# and the harness must catch every copy (at least one failing check).
# Usage: firmware/host_test/run.sh            (scenarios, then mutation checks)
#        firmware/host_test/run.sh --quick    (scenarios only)
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
SRC="$HERE/../panhalo_proto/panhalo_proto.ino"
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
cd "$WORK"
FLAGS="-std=gnu++17 -O1 -Wall -Wextra -Wno-unused-parameter -I$HERE/mock"
g++ $FLAGS -DSKETCH="\"$SRC\"" "$HERE/harness.cpp" -o t_main -lm 2> warn_main.txt || { cat warn_main.txt; exit 1; }
# Build switches for the variants (sed expressions)
SED_CLOSED='s/const bool CLOSED_LOOP_RPM   = false;/const bool CLOSED_LOOP_RPM   = true;/'
SED_V1='s/const FanType FAN_TYPE = FAN_7530_4WIRE;/const FanType FAN_TYPE = FAN_V1_2WIRE;/'
SED_30Q='s/const CellType CELL_TYPE = CELL_35E;/const CellType CELL_TYPE = CELL_30Q;/'
SED_CE='s/const bool USE_CE_PIN        = false;/const bool USE_CE_PIN        = true;/'
SED_NIDEC='s/const FanType FAN_TYPE = FAN_7530_4WIRE;/const FanType FAN_TYPE = FAN_NIDEC_24H;/'
SED_ESC='s/const FanType FAN_TYPE = FAN_7530_4WIRE;/const FanType FAN_TYPE = FAN_OUTRUNNER_ESC;/'
SED_GAS='s/const bool ALLOW_GAS_SURVEY_MODE = false;/const bool ALLOW_GAS_SURVEY_MODE = true;/'
SED_RGB16='s/const bool    RING_IS_RGBW   = true;/const bool    RING_IS_RGBW   = false;/; s/const uint8_t NUM_PIXELS     = 24;/const uint8_t NUM_PIXELS     = 16;/'
mk() { # name, sed expression, string that must appear after the edit
  sed "$2" "$SRC" > "v_$1.ino"
  grep -q "$3" "v_$1.ino" || { echo "variant $1: edit did not apply"; exit 1; }
  g++ $FLAGS -DSKETCH="\"$WORK/v_$1.ino\"" "$HERE/harness.cpp" -o "t_$1" -lm 2> "warn_$1.txt" || { cat "warn_$1.txt"; exit 1; }
}
mk closed "$SED_CLOSED" 'CLOSED_LOOP_RPM   = true'
mk v1     "$SED_V1"     'FAN_TYPE = FAN_V1_2WIRE;'
mk 30q    "$SED_30Q"    'CELL_TYPE = CELL_30Q;'
mk ce     "$SED_CE"     'USE_CE_PIN        = true'
mk nidec  "$SED_NIDEC"  'FAN_TYPE = FAN_NIDEC_24H;'
mk esc    "$SED_ESC"    'FAN_TYPE = FAN_OUTRUNNER_ESC;'
mk gas    "$SED_GAS"    'ALLOW_GAS_SURVEY_MODE = true'
mk rgb16  "$SED_RGB16"  'NUM_PIXELS     = 16;'
echo "--- compiler warnings from the sketch (all builds) ---"
cat warn_*.txt | grep -v "harness.cpp" | grep -E "warning|error" | sort -u | head -30 || true
runs=0; failed=0; checks=0; cfail=0
go() { local out rc line; out=$(./$1 $2); rc=$?; echo "$out" | grep -E "FAIL|info" || true
  line=$(echo "$out" | tail -1); echo "[$1] $line"
  runs=$((runs+1)); [ $rc -ne 0 ] && failed=$((failed+1))
  checks=$((checks + $(echo "$line" | sed -E 's/.*: ([0-9]+) checks, ([0-9]+) failed/\1/')))
  cfail=$((cfail + $(echo "$line" | sed -E 's/.*: ([0-9]+) checks, ([0-9]+) failed/\2/'))); }
set +e
# Version 0.3 scenarios (52 runs)
for s in 1 2 3 4 5 6 61 7 62 63 64 8 65 9 10 67 11 12 13 14 15 16 17 18 19 20 50 51 52 53 54 55 56 57 58 59 60 66 68 69 70; do go t_main $s; done
go t_closed 30; go t_v1 31; go t_30q 32; go t_ce 33; go t_nidec 34; go t_esc 35; go t_esc 68; go t_gas 37; go t_rgb16 36; go t_30q 1; go t_30q 7
# Version 0.4 scenarios: cell-temperature step-up and waiting to charge (lead 12.1 items 5, 6)
for s in 71 72 73 74 75 76 77 78 79 80 81 82 84 90; do go t_main $s; done
go t_30q 77; go t_30q 86; go t_30q 71; go t_ce 83; go t_ce 85; go t_ce 87; go t_ce 88; go t_main 89; go t_ce 68; go t_rgb16 71; go t_ce 19
echo "=== $runs scenario runs, $checks checks, $cfail checks failed, $failed runs with failures ==="
[ "$1" = "--quick" ] && { [ $failed -eq 0 ]; exit $?; }

# ---------------- mutation checks
# mut <name> <sed on the sketch> <text that must appear after the edit> <extra build sed or "-"> <scenarios>
# Each mutant must make at least one of its scenarios fail; otherwise the harness missed it.
mcount=0; mcaught=0; mmissed=""
mut() {
  local name=$1 expr=$2 must=$3 extra=$4 scen=$5 hit=0 s
  sed "$expr" "$SRC" > "m_$name.ino"
  [ "$extra" != "-" ] && sed -i "$extra" "m_$name.ino"
  if ! grep -qF -- "$must" "m_$name.ino" || cmp -s "m_$name.ino" "$SRC"; then echo "mutation $name: edit did not apply"; mmissed="$mmissed $name(edit)"; mcount=$((mcount+1)); return; fi
  if ! g++ $FLAGS -DSKETCH="\"$WORK/m_$name.ino\"" "$HERE/harness.cpp" -o "tm_$name" -lm 2> "mwarn_$name.txt"; then
    echo "mutation $name: does not compile"; mmissed="$mmissed $name(compile)"; mcount=$((mcount+1)); return; fi
  for s in $scen; do ./tm_$name $s > /dev/null 2>&1 || hit=1; done
  mcount=$((mcount+1))
  if [ $hit -eq 1 ]; then mcaught=$((mcaught+1)); echo "  caught:  $name"; else echo "  MISSED:  $name"; mmissed="$mmissed $name"; fi
}
echo "--- mutation checks (version 0.4 rules) ---"
mut thr_on_54     's/T_CELL_STEPUP_ON_C   = 52.0f/T_CELL_STEPUP_ON_C   = 54.5f/' 'T_CELL_STEPUP_ON_C   = 54.5f' - "71"
mut no_hyst       's/T_CELL_STEPUP_OFF_C  = 48.0f/T_CELL_STEPUP_OFF_C  = 51.9f/' 'T_CELL_STEPUP_OFF_C  = 51.9f' - "71"
mut not_added     's/if (cellStepUp && s < CELL_STEPUP_MAX_SPEED) s = (int8_t)(s + 1);/(void)0;/' '(void)0;' - "71 73"
mut no_cap        's/if (cellStepUp && s < CELL_STEPUP_MAX_SPEED) s = (int8_t)(s + 1);/if (cellStepUp) s = (int8_t)(s + 1);/' 'if (cellStepUp) s = (int8_t)(s + 1);' - "71 82 90"
mut cap_const_2   's/CELL_STEPUP_MAX_SPEED = 1;/CELL_STEPUP_MAX_SPEED = 2;/' 'CELL_STEPUP_MAX_SPEED = 2;' - "71 82 90"
mut max_not_sum   's/    s = (int8_t)(s + stepUp);/    s = (int8_t)(s + (cellStepUp ? 0 : stepUp));/' 'cellStepUp ? 0 : stepUp' - "73 74"
mut cap_bypass    's/if (s > capSpeed) s = capSpeed;/if (s - cellStepUp > capSpeed) s = (int8_t)(capSpeed + cellStepUp);/' 's - cellStepUp > capSpeed' - "74"
mut high_wraps    's/if (s > 2) s = 2;  /if (s > 2) s = 0;  /' 'if (s > 2) s = 0;' - "75"
mut acts_no_sensor 's/^  if (!tCellValid) {$/  if (false) {/' '  if (false) {' - "76"
mut no_delay      's/CELL_STEPUP_DELAY_MS  = 10000UL/CELL_STEPUP_DELAY_MS  = 0UL/' 'CELL_STEPUP_DELAY_MS  = 0UL' - "71 72"
mut no_dwell      's/CELL_STEPUP_DWELL_MS  = 60000UL/CELL_STEPUP_DWELL_MS  = 0UL/' 'CELL_STEPUP_DWELL_MS  = 0UL' - "72"
mut no_clear_time 's/CELL_STEPUP_CLEAR_MS  = 10000UL/CELL_STEPUP_CLEAR_MS  = 0UL/' 'CELL_STEPUP_CLEAR_MS  = 0UL' - "71 72"
mut not_in_runon  's/if (cellStepUp && s < CELL_STEPUP_MAX_SPEED)/if (cellStepUp \&\& state != ST_RUN_ON \&\& s < CELL_STEPUP_MAX_SPEED)/' 'state != ST_RUN_ON' - "78 90"
mut clear_at_off  's/^    stepUp = 0; stepUpHotSince = 0;$/    stepUp = 0; stepUpHotSince = 0; cellStepUp = 0;/' 'stepUpHotSince = 0; cellStepUp = 0;' - "79"
mut no_on_event   's/addEvent("CELL_STEPUP_ON");/(void)0;/' '(void)0;' - "71 72"
mut csv_wrong     's/Serial.print(cellStepUp);/Serial.print(stepUp);/' 'Serial.print(stepUp);' - "71 73"
mut wait_red_ce   's/} else if (chgTempInhibit && USE_CE_PIN) {/} else if (chgTempInhibit \&\& false) {/' 'chgTempInhibit && false' "$SED_CE" "83"
mut ce_not_held   's/bool inh = chgTempInhibit || chargedLatched || foldOffPhase || chgTimeout;/bool inh = chargedLatched || foldOffPhase || chgTimeout;/' 'bool inh = chargedLatched || foldOffPhase' "$SED_CE" "83"
mut no_autostart  's/chgTempInhibit = !tempOk; /chgTempInhibit = chgTempInhibit || !tempOk; /' 'chgTempInhibit || !tempOk' "$SED_CE" "83"
mut no_chg_hyst   's/T_CHG_HYST_C     = 2.0f;/T_CHG_HYST_C     = 0.0f;/' 'T_CHG_HYST_C     = 0.0f;' "$SED_CE" "83"
mut white_no_ce   's/} else if (chgTempInhibit && USE_CE_PIN) {/} else if (chgTempInhibit) {/' '} else if (chgTempInhibit) {' - "84 67"
mut fold_thr_40   's/T_CHG_FOLD_ON_C  = 38.0f/T_CHG_FOLD_ON_C  = 40.5f/' 'T_CHG_FOLD_ON_C  = 40.5f' "$SED_CE" "87"
mut fold_no_hyst  's/T_CHG_FOLD_OFF_C = 36.0f/T_CHG_FOLD_OFF_C = 38.0f/' 'T_CHG_FOLD_OFF_C = 38.0f' "$SED_CE" "87"
mut fold_no_duty  's/CHG_FOLD_ON_MS   = 30000UL/CHG_FOLD_ON_MS   = 60000UL/' 'CHG_FOLD_ON_MS   = 60000UL' "$SED_CE" "87"
mut fold_held_off 's/CHG_FOLD_ON_MS   = 30000UL/CHG_FOLD_ON_MS   = 0UL/' 'CHG_FOLD_ON_MS   = 0UL' "$SED_CE" "87"
mut no_timeout    's/if (chgOnMs >= CHG_ON_LIMIT_MS) { chgTimeout = true;/if (false) { chgTimeout = true;/' 'if (false) { chgTimeout = true;' "$SED_CE" "88"
mut timeout_counts_wait 's/if (!ceInhibit \&\& !chgTimeout) {/if (!chgTimeout) {/' 'if (!chgTimeout) {' "$SED_CE" "87 88"
mut ce_rules_no_ce 's/  if (USE_CE_PIN) {$/  if (true) {/' '  if (true) {' - "89"
mut no_fold_event 's/addEvent(foldWant ? "CHG_FOLD_ON" : "CHG_FOLD_OFF");/(void)0;/' '(void)0;' "$SED_CE" "87"
mut charged_breathes 's/^      if (!chargedLatched) {$/      if (true) {/' '      if (true) {' "$SED_CE" "85"
mut no_unplug_ev  's/if (chgTempInhibit) addEvent("CHG_WAIT_USB_OUT");/(void)0;/' '(void)0;' - "84"
echo "=== mutation checks: $mcaught of $mcount caught${mmissed:+; not caught:$mmissed} ==="
[ $failed -eq 0 ] && [ $mcaught -eq $mcount ]
