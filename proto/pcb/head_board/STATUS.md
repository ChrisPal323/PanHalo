# Head board M-E01 revision 2: job status

Kept current while the job runs (this machine restarts without warning). Newest entry last.

- 28 Nov 2026: started. Inputs read: brief s10 (10.7, 10.8), design definition r2 s3.6, 3.8, 5, 8.1, 9, 10;
  TOOLING.md; R8_parts.csv. cad/p1/INTERFACES.md does not exist yet (CAD job only started). Folder created.
- Espressif's KiCad library cloned from GitHub (commit d5b68fd, 2026-11-16) into the scratchpad: MINI-1 symbol,
  footprint (land-pattern keep-out = antenna area only) and STEP model. Espressif's hardware design guideline
  (GitHub espressif/esp-hardware-design-guidelines) keep-out drawing: antenna at the board edge, 15 mm clearance
  each side and outward: cannot be met in a dia 74.6 board (design definition already accepts radio as optional).
- Web/GitHub facts gathered (8 of 12 web searches used): WAGO 2060-452/998-404 land = 2 x (6.0 x 2.0) at the
  WIRE-ENTRY end + 2 x (3.5 x 2.0) at the rear, centres 9.25 apart, pitch 4.0 (3 independent GitHub footprints
  agree; WAGO/CADENAS STEP from GitHub nplan/HomeButtons shows the long tab at the wire-entry end). Buzzer: no
  85 C 5x5 SMD buzzer at LCSC (70 C max seen); 5020-class land (3 pads, L) common to MLT-5020 C94598 and CUI
  CMT-5023S. Passive transducer -> needs a tone: gated RC oscillator SN74LVC1G132DBVR C403723 from AW P1_4.
  2N7002W JSCJ C190607 (SOT-323), DMG1013UW-7 C211434 (SOT-323 P-FET), NTC 0402 10k B3950 RESI
  TCTR0402F10K0F3950T C525371, 0.1 % 10k 0603 RESI PTFR0603B10K0P9 C328421. EasyEDA blocked (no easyeda2kicad).
- FRONT D-ZONE DECISION (FIT-32): PicoBlade 6 side-entry cannot fit beside the module and J1 (needs 13.45 of
  depth along y: only |x| <= 10.2 has it). New: U1 x -9.8..6.8 (antenna at -x end), J5 = VERTICAL PicoBlade
  53398-0671 (plug from below, cable drops straight into the front kidney slot) at x ~7.2..12.1, J1 shifted to
  x ~12.6..20.6 (mouth -y as defined).
- schematic generated (make_schematic.py): 299 symbols, ERC run
- ERC 0; check_netlist: 0 mismatches, independent pin-function table 180/180 (reports/netlist_check.txt). Next: layout
- 28 Nov: layout decisions (reasons in DESIGN.md): BZ1 (5020 transducer, courtyard 6.0 x 6.7) does not fit the
  back strip beside the USB-C (strip < 5.4 deep); it goes to the front-left D-zone (x -20.3..-14.3) beyond the
  antenna's keep-out (antenna end x -9.8, keep-out extension 4.5 mm). L1 of the 3.3 V converter: low-profile
  Murata DFE252010F-2R2M=P2 (C488330, 1.0 mm) on the TOP next to U3, so the back strips take D20 (SMA TVS),
  U5 (ESD) and U7 (oscillator). J2/J3 moved 0.6 mm outward (entries at x -6.1 / +6.1) so their courtyards clear
  the USB-C's. Battery bands: BAT_P on F.Cu, BAT_N on B.Cu (pack zone underside is free copper).
- Nets renamed for the class rules: BAT_P -> VBAT, BAT_N -> VBATN, BAT_P1/2 -> VBAT1/2 (Power class 0.3 mm min:
  a HighCurrent 0.8 mm track cannot enter the charger's 0.25 mm BAT pins). The battery bands are zones drawn by
  script. J1 and J5 use project copies with 0.25 mm courtyards (lib/e1r2, make_lib_tight.py) so module, J5 and J1
  fit side by side. ERC 0, netlist checks 0 / 0 after the rename.
- Placement done and clean (check_layout.py: 0 findings; reports/layout_check.png): front D-zone U1 x -10.9..5.7
  (antenna end -10.9), J5 vertical PicoBlade x 5.9..11.3 (courtyard), J1 x 11.3..20.0 (centre 15.64, 1.1 mm
  further right than the definition), BZ1 x -20.3..-14.3; keep-out extension 3.4 mm (x -14.3..-10.9). D14 (amber,
  front) moved from 252 to 250 degrees to keep its pads off the antenna. Floating small parts packed by
  build_board.py (spiral search; reports/placement_floats.txt). Next: routing.py.
- routing.py written (scripted power copper + Freerouting + fills); first routing run started 09:08
- DESIGN.md written (sections 1-8; 9-10 after routing/release)
- routing run 1 (09:08-09:35): Freerouting finished; 58 unconnected after fill. Investigating with DRC.
- 09:35 routing run 2 started (In1 as LT_POWER plane, endpoint-joined scripted copper, U1 fan-out, U3 without plated vias, C5 removed)
- 09:57 new routing scheme: GND/+3V3 fanned out to In1/In2 planes by script (139 vias), Freerouting gets a 2-layer job for signals only; precheck DRC clean except silk/dangling. Run 3 starting.
- 10:02 run 3 failed (DSN edit unbalanced: multi-line inner-layer keepouts); fixed; run 4 started
- 10:32 run 4: 2-layer job left 48 unrouted (front-centre congestion). Run 5: F/In2/B for signals and +3V3 (fanned-out vias kept), GND single-pin with In1 plane, Power class routed at 0.3 mm
- 10:55 run 5 (F/In2/B): Freerouting 36 unrouted, 29 unconnected after fill; grid router stage next
- 11:16 run 5 + grid router stuck at 14 unconnected round the LED driver; U4 moved to (7, -7), satellites re-anchored; run 6 started
- Project setting: DRC check lib_footprint_mismatch set to ignore (KiCad 9.0.8 flags J4, KiCad's own USB4105 footprint
  placed unchanged on the underside; a test board shows the same footprint loaded and flipped compares equal, and the
  pads and holes of the routed J4 are checked equal to the library in reports/footprint_review.md). Not a manufacturing check.
- 11:30 machine restarted during run 6 (uptime 0 at 11:29); run 6 relaunched 11:30
- 11:35 run 6 Freerouting OOM-killed (memory cgroup full: another job's processes); relaunched 11:35 (retry up to 3 times)
- 11:40 while run 6 routes: fab/plots/connectors_labelled.png (plot_labelled.py), reports/orientation.md (orientation.py),
  reports/connector_pins.csv (connector_pins.py: J1/J2/J3/J5 nets as definition 5.5), README sections 2-4 drafted,
  board_interfaces.md updated (CAD INTERFACES.md exists since 08:49; B1 = definition 5.2; dia 8 ring round holes on top
  met, 4.35 min; J5 cable path to the kidney slot described). Web search 9 of 12: CUI CMT-5023S-SMT-TR is also
  -30..+70 C (DigiKey/datasheet copies; JLCPCB lists it as C5346326): the buzzer waiver stands.
- 11:45 brief 10.10 (new, 'wins over everything') read: nothing changes this board (B-0 is the fan board's, and it put its sockets on its top face; item 4 bench supply at the pack terminal = J2, as README step 3)
- 11:42 run 6 stopped (10 min in): U6 was at r 13.3, definition 5.2 says r 15 to 30 -> moved to (-16.5, -3.0), r 16.77; check_layout now tests it (PASS); re-placed, layout 0 findings, definition check ok. Run 7 started
- 12:03 run 7: Freerouting 26 unrouted (run 5: 36); fills done; maze stage next (maze now locks a net's route once it has been ripped up twice)
- 12:20 grid router fixed: (1) Freerouting's vias came in as BLIND F-B vias (KiCad SES import): converted to through vias (routing.through_vias); (2) maze routes ending in the middle of a soft track (a T) were cut loose when the old track's dead half was trimmed: maze.split_tees splits the track at the junction; (3) maze's own dangling cleanup off, KiCad's dangling test used. Result 7d: unconnected 8 (was 19): AW_RST_N, LED_A_R, LED_R_R, SDA at U4 have NO PATH (U4 boxed in) + GND fill islands
- 12:45 fixup stage (routing.fixups, build_board.py fixup) on the Freerouting result: R46 turned 180, AW_RST_N/SDA escapes from U4's top row, +3V3 redrawn round R46/C24/C23, U3 pad 9 tied to the exposed pad; grid router got a phase 2 (maze locks released, leftover nets first); run 7e running
- 13:36 grid router: search capped at 1.5 M cells; an endless loop on dead islands of locked copper fixed (maze.route_leftovers); run 7g from route/after_fixup_run7.kicad_pcb
- 14:00 LED_A_R -> U4 P0_7 (pin 13), LED_R_R -> P1_6 (pin 16): free ports facing the right LEDs (P0_4, P1_1 spare now); schematic regenerated, ERC 0, netlist checks 0/0. fixups now run before Freerouting; grid router: plane-net copper hard and never re-queued, search cap 5 M. Run 8 (full) started
- 14:15 run 8: Freerouting 39 unrouted -> fill 18 -> grid router: every signal net in one piece, 2 unconnected left (saved route/after_maze_run8.kicad_pcb)
- 14:35 final stage (routing.final_stage: U2 exposed-pad ground vias, U1 pad 14 link, grid router re-join, dangling signal copper removed): 0 unconnected, 0 copper findings; GND one piece. Saved route/after_final_run8.kicad_pcb. Next: finish (silk), DRC with parity, release
- 14:45 finish: labels placed (part bodies now kept clear of labels; board name and date on both faces); DRC 0 / unconnected 0 / parity 0. Saved route/finished_run8.kicad_pcb. Next: release
- 15:00 release run 1: 44 PASS, 3 WARN, 0 FAIL. Then: top-face GND pour removed from the antenna keep-out extension (rule area ANTENNA_KEEPOUT_EXT_TOP_POUR; in rule_areas for later runs); DRC 0/0/0; release run 2
- 15:10 RELEASED: release script 44 PASS / 3 WARN (LCSC not verified, 3 origin offsets, 50 orientations: all for the
  founder at the order) / 0 FAIL; fab/ written; for_cad/ STEP + outline note; connectors_labelled.png,
  orientation.md, connector_pins.csv regenerated; DESIGN sections 9-10 and the TOOLING checklist answered; README
  complete; board_interfaces.md HB2-7. Job complete except the open items listed in DESIGN/README.
