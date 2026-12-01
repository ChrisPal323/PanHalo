# Circuit boards (proto/pcb)

The boards ordered for P1 are the head board M-E01 (`head_board/`) and the fan board M-E02 (`fan_board/`);
`SIMPLIFIED_BUILD.md` says what is placed and how they are wired, and each board's own `README.md` describes it.

**Ordering from PCBWay (option, 1 December 2026, brief 10.50 item 4).** Besides the released JLCPCB packages
(`*/fab/*_bom_jlc*.csv`, `*_cpl_jlc.csv`, and `proto/order/JLCPCB/`, the alternative checked in round r3), each board
has a PCBWay order option: a parts list with the makers' part numbers (`head_board/fab/P1_M-E01_head-board_bom_pcbway_r4.csv`,
all 18 LEDs white; `fan_board/fab/P1_M-E02_fan-board_bom_pcbway.csv`) and a placement file with the design's own
rotations (`*/fab/*_pos_pcbway.csv`), with the same released Gerber archives. They were converted by
`tools/pcbway/make_pcbway_files.py` and compared row by row with the released lists by the same script (0 failed rows,
`tools/pcbway/pcbway_convert_report.md`); no second engineer has checked them and no board has been ordered. The form
settings, the files to upload (copies in `proto/order/PCBWay_PCB/`), the polarity answers and what is unconfirmed are
in `PCBWAY_ORDER.md`. The board designs did not change.
