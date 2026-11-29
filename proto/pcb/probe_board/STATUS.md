# Probe board M-E04 (new design): status (kept current; read this first after a restart)

Started 2026-11-28. Folder proto/pcb/probe_board/ (the sister board M-E03 is in proto/pcb/hall_board/).
Design definition: docs/P1_architecture_r2.md 3.3 and 5.4 (body 12 x 8 with a 2 x 10 neck, 0.8 thick, PicoBlade 2-way).

## Steps
- [x] 0 read inputs
- [x] 1 DESIGN.md
- [x] 2 schematic, ERC, netlist check
- [x] 3 footprints checked (PicoBlade 53261-0271, NTC 0402)
- [x] 4 layout, heights, DRC
- [x] 5 release, checklist, for_cad
- [x] 6 README.md

## Log
- 28 Nov: DESIGN.md written (layout and check sections to fill); calcs.py -> reports/calcs.txt;
  setup_project.py; make_schematic.py: ERC 0; check_netlist.py: 0 differences. Library: ../lib_sensor/make_lib.py.
  NEXT: make_board.py (outline, placement, scripted tracks, pours), DRC, release, panel.py, for_cad, README.
- 28 Nov: make_board.py (custom outline with fillets; two 0.15 tracks on the neck, one per face): DRC 0. Release:
  39 PASS, 3 WARN, 0 FAIL after fixing tools/jlc/seed_fault.py (canary on a board with no GND net; TOOLING.md log).
  NEXT: footprint_review.md, for_cad, panel (22 x 8 is under JLC's 10 x 10 minimum), README.
- 28 Nov: panel of 4 (tabs on the body's long edges at x 11-13 and 15-17): panel_fab 20 PASS, 1 WARN, 0 FAIL.
  footprint review written. NEXT: for_cad, README, DESIGN sections 10/11, interfaces.
- 28 Nov: run_all.sh (whole flow from nothing) run: release 39 PASS / 3 WARN / 0 FAIL; panel 20 PASS / 1 WARN / 0 FAIL.
  for_cad/ STEP + outline written (lib_sensor/for_cad.py, reports/height_check.txt). README.md written with the
  labelled plot (reports/*_labelled.png). NEXT: DESIGN.md layout/check sections + TOOLING checklist, board_interfaces.md.
- 28 Nov: DONE. DESIGN.md complete (layout, checks, TOOLING checklist answered, changes against the definition);
  board_interfaces.md sections written ("Hall board M-E03, revision 2", "Probe board M-E04, revision 1").
  Files to order: panel/fab/ (Gerbers zip, BOM, CPL). Open for the founder: LCSC numbers on the day, JLC preview,
  the 5-way cable's pin order (G4).
