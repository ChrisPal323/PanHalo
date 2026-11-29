#!/bin/bash
# Reviewer: re-run the release checks of all four boards (no design change), log to review/rerun_*.log
export PATH=/home/user/panhalo/proto/pcb/tools/bin:$PATH
P=/home/user/panhalo/proto/pcb
cd $P/head_board && python3 ../tools/jlc/jlc_fab.py P1_M-E01_head-board.kicad_pro --layers 4 --allow-bottom > $P/review/rerun_head.log 2>&1
cd $P/fan_board && python3 ../tools/jlc/jlc_fab.py P1_M-E02_fan-board.kicad_pro --layers 4 --allow-bottom > $P/review/rerun_fan.log 2>&1
cd $P/hall_board && python3 ../tools/jlc/jlc_fab.py P1_M-E03_hall-board.kicad_pro --layers 2 > $P/review/rerun_hall.log 2>&1 && python3 ../lib_sensor/panel_fab.py hall_board >> $P/review/rerun_hall.log 2>&1
cd $P/probe_board && python3 ../tools/jlc/jlc_fab.py P1_M-E04_probe-board.kicad_pro --layers 2 > $P/review/rerun_probe.log 2>&1 && python3 ../lib_sensor/panel_fab.py probe_board >> $P/review/rerun_probe.log 2>&1
echo done > $P/review/rerun_done.txt
