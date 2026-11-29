# Hall board M-E03: status (kept current; read this first after a restart)

- 28 Nov 2026, revision C (part of the power board job; see ../power_board/STATUS.md for the history).
- Schematic: make_schematic.py -> hall_board.kicad_sch, ERC 0. TMAG5231C1DQDMRR (X2SON, 0.4 mm), C1 100 nF 0402,
  J1 JST S3B-PH-SM4-TB (SMD side entry, cable exits at the tab's outer end), peg hole H1 (NPTH 3.2, lib_power).
- Layout: make_board.py -> 24 x 12 x 0.8 mm tab, 2 layers, SMD only; tracks scripted, GND poured both sides.
  DRC 0 / 0 unconnected / 0 parity (28 Nov). Tab widened 10 -> 12 mm (the SMD connector's fixing pads need it).
- NEXT: release (jlc_fab.py), DESIGN.md, README.md, board_interfaces section.
- 28 Nov: RELEASED with jlc_fab.py: 40 PASS, 2 WARN (LCSC unverified; J1/U1 rotation to confirm), 0 FAIL.
  Two release-check fixes in tools/jlc (STEP board-body pick, rule areas in the pour count) logged in TOOLING.md.
- 28 Nov: DESIGN.md written. NEXT: README.md (after the power board's README pattern), board_interfaces section.
- 28 Nov: README.md and reports/hall_board_labelled.png (tools/readme/label_picture.py). Board job for M-E03 done
  except the board_interfaces section (written with the power board's).
