# Hall board M-E03 (revision 2 design): status (kept current; read this first after a restart)

Started 2026-11-28. Folder proto/pcb/hall_board/ (the sister board M-E04 is in proto/pcb/probe_board/).
Design definition: docs/P1_architecture_r2.md 3.3 and 5.4 (outline 26.0 x 12.0 x 0.8, PicoBlade J1 5-way, J2 2-way).
First revision kept in proto/pcb/_r1_hall_board/ (TMAG5231 circuit reused; outline and connector changed).

## Steps
- [x] 0 read inputs
- [x] 1 DESIGN.md
- [x] 2 schematic, ERC, netlist check
- [x] 3 footprints checked (TMAG5231 X2SON-4, PicoBlade 53261, NTC 0402)
- [x] 4 layout, heights, DRC
- [x] 5 release, checklist, for_cad
- [x] 6 README.md

## Log
- 28 Nov: inputs read. Facts found: TMAG5231 datasheet SLYS042D (copy from a public GitHub repo, SHA-256
  10b58e0f...81069): X2SON pins 1 GND, 2 NC, 3 OUT, 4 VCC, pad NC (float or GND); C1D BOP 2/3/4 mT, BRP 1.2/2.2/3.2 mT
  (25 C; curves flat to 125 C); element 0.25 +-0.05 above the package bottom (definition took 0.2); TA -40..125.
  DMR0004A land: 0.22 x 0.4 at pitch 0.5, rows 1.4 apart, EP 0.8 x 0.6 = KiCad's Texas X2SON-4 (lands 0.25 x 0.55,
  same inner edge). RoFI's Ultra Librarian DMR footprint numbers the pins differently (1,2 at one end): NOT used.
  LCSC: C5220594 TMAG5231C1DQDMRR (150 in stock) [WEB]; C5220595 C1G second; NCU15XH103F6SRC = C333993 (-55..150 C) [WEB];
  PicoBlade -0571 C392176, -0271 C177225 (fan-board job [WEB]). Pico 0571/0271 land: KiCad = EasyEDA (LCSC) = olive
  (SnapEDA) = Janelia: signal-to-nail rows 2.9 apart, MP 2.1x3 at +-5.05 (0571) / +-3.175 (0271).
- JLC economic PCBA: board min 10 x 10 mm, 0.8-1.6 mm thick, edge rails needed [WEB search 28 Nov]: M-E04 (22 x 8) must
  be ordered as a panel; both boards get a KiKit panel with 5 mm rails (plan). jlcpcb.com and molex.com are blocked here.
- Web searches used: 4 of 8.
- Decisions: U1 rot 180 (GND/VCC at -y, C1 below it), pad 5 to GND; long runs on the bottom (+3V3 at y -3.4,
  HALL at y 3.4); vias under J1's body at y 2.45; local library proto/pcb/lib_sensor/ (shared with M-E04).
- 28 Nov: DESIGN.md written (layout and check sections to fill); calcs.py -> reports/calcs.txt;
  setup_project.py; make_schematic.py: ERC 0; check_netlist.py: 0 differences. Library: ../lib_sensor/make_lib.py.
  NEXT: make_board.py (outline, placement, scripted tracks, pours), DRC, release, panel.py, for_cad, README.
- 28 Nov: make_board.py (all tracks scripted, GND poured both faces): DRC 0 / 0 unconnected / 0 parity. First release
  run: 39 PASS, 3 WARN (LCSC unverified; J1/J2 origin not pad centre; orientation list), 0 FAIL.
  lib_sensor/plot_board.py: close-up picture for checking by eye. NEXT: footprint_review.md, for_cad, panel, README.
- 28 Nov: tab keep-outs added (TABS in make_board.py). Panel: lib_sensor/make_panel.py (KiKit API; frame 5 mm, 3 boards,
  mouse bites 0.5 @ 1.0, 0.25 inside the edge) + lib_sensor/panel_fab.py (panel DRC, Gerbers, BOM, CPL vs the single
  board's): 20 PASS, 1 WARN, 0 FAIL. Single board re-released: 39 PASS, 3 WARN, 0 FAIL.
  footprint review: reports/footprint_review.md (lib_sensor/footprint_review.py). NEXT: for_cad, README, interfaces.
- 28 Nov: run_all.sh (whole flow from nothing) run: release 39 PASS / 3 WARN / 0 FAIL; panel 20 PASS / 1 WARN / 0 FAIL.
  for_cad/ STEP + outline written (lib_sensor/for_cad.py, reports/height_check.txt). README.md written with the
  labelled plot (reports/*_labelled.png). NEXT: DESIGN.md layout/check sections + TOOLING checklist, board_interfaces.md.
- 28 Nov: DONE. DESIGN.md complete (layout, checks, TOOLING checklist answered, changes against the definition);
  board_interfaces.md sections written ("Hall board M-E03, revision 2", "Probe board M-E04, revision 1").
  Files to order: panel/fab/ (Gerbers zip, BOM, CPL). Open for the founder: LCSC numbers on the day, JLC preview,
  the 5-way cable's pin order (G4).
