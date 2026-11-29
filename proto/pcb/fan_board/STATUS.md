# Fan board M-E02: status (kept current; read this first after a restart)

Started 2026-11-28. Folder proto/pcb/fan_board/. Starts from _r1_power_board (pin-outs of TPS61088,
TPS259621, INA219) and R10 (MCF8316A). Design definition: docs/P1_architecture_r2.md 5.3.

## Steps
- [ ] 0 read inputs (brief 10, arch 5/8, TOOLING, R10, R8, r1 power board, CAD INTERFACES B-0)
- [ ] 1 DESIGN.md
- [ ] 2 schematic by script, ERC, netlist check
- [ ] 3 footprints (MCF8316A new from R10, others checked)
- [ ] 4 layout, heights, DRC
- [ ] 5 release, checklist, for_cad
- [ ] 6 README.md

## Notes
- CAD INTERFACES.md (08:49, after the definition 08:17) raises B-0: the underside PicoBlade sockets
  cannot mate "along the rim" as 5.3 places them. Must be resolved here; write into board_interfaces.md.

## 28 Nov, after reading (step 0 done)
- Web: 6 of 20 searches used (TPS61088 ILIM x2, TPS2596x OVCSEL, PicoBlade plug x2 (no answer)). ti.com and
  easyeda.com are blocked; GitHub clones work (MCF8316A datasheet SLLSFI0C copy fetched, SHA eed08c89..., pin
  figure 5-1, table 5-1 and RGF0040E land/stencil pages read directly: they agree with R10).
- Facts found: TPS61088 (commercial): I_LIM = 1.19e6/R (PFM, MODE open) or that - 1.6 A (FPWM, MODE to GND),
  min up to 1.3 A lower. TPS61088-Q1: I_LIM = 549e3/R (PFM) / - 1.6 A (FPWM): 49.9k -> 11.0 / 9.4 A; min up to
  1.5 A lower. DIFFERENT constants: R_ILIM depends on the variant fitted. TPS2596x OVCSEL: GND = 3.8 V clamp,
  400k to GND = 5.7 V, OPEN = 13.7/13.8 V -> must be open on a 9 V rail.
- B-0 (CAD) confirmed: PicoBlade 5/6-ct cannot be on the underside. Resolution (layout_study.py, geom.py):
  TOP FACE: J1 motor (3-pole WAGO) back-right, entries -y at y 3.8; J2 supply (2-pole WAGO) back-middle, entries +y
  under the back kidney slot; J3 thermostat (2-pole WAGO) middle, entries +x at x 7.5 (leads along the slot's
  lower edge); J4 head 6-ct front, mouth -y at (3.8,-16.2), wires up into the front kidney slot; J5 drum 5-ct
  front-right, mouth -y at (15.3,-9.7), wires down through edge notch N3; J6 exhaust 2-ct left edge, mouth -x at
  (-18.6,-1.0), wires down through edge notch N4; J7 test 2-ct UNDERSIDE near N2 (tests only, plug height risk).
  Driver block front-left (x -15..-3, y -16..-5), step-up block back-left (x -14..-4, y 3.5..17), small chips under.
- DRVOFF pull-up to +3V3_SW instead of AVDD (no back-feed of the unpowered driver's AVDD from the Hall line).
- JP1 solder jumper (ESC fall-back): grounds the driver's SPEED/WAKE pin so it never drives with an ESC fitted.
- 28 Nov: lib/ written (make_lib.py, make_models.py). MCF8316A footprint TI_RGF0040E_MCF8316A checked: 40/40 lands equal
  TI's drawing and the Ultra Librarian RGF0040E-MFG footprint (0.000 mm, same numbering). WAGO 2060-453 land equal to 4
  GitHub footprints (fgervais, SamacSys, 0x007E, EasyEDA/LCSC C2765056): 6x2 + 3.5x2 pads, 9.25 apart, pitch 4.
  Searches used: 9 of 20. LCSC: 53261-0671 C17393620, -0571 C392176, -0271 C177225 [WEB]; 22R HP 1206 C844025 [WEB].
- calcs.py done (reports/calcs.txt). NEXT: make_schematic.py.
- 28 Nov: schematic done (make_schematic.py): ERC 0 violations; check_netlist.py: 51 nets equal to the intended
  connections, 130 chip/connector pins equal to an independent pin table, 0 differences. NEXT: DESIGN.md, then layout.
- 28 Nov: DESIGN.md sections 0-10 written; 11 (layout), 12 (checks), 13 (bought parts) to fill after layout.
- 28 Nov: layout in progress (build_board.py place, placement.py with regions, plot_placement.py). Decisions made in
  placement: U1 centre (0.3,-2.4) rot 180 (outputs to J1); U2 (-13.6,10.3) rot 180; L1 (-7.6,9.4) rot 90; U3 eFuse TOP
  right of the slot (21,-1.6); J7 underside at 151 deg rot 151; isolator Q1/Q2 underside; C18 and L2 and D1 dropped
  (no room; see DESIGN C15/C16/C10); 0402 for low-power parts. Notches N3 (front-right) and N4 (left) added.
- 28 Nov: placement complete (all parts placed; reports/placement.png). C21 (2nd buck cap) and C17 (2nd VM cap) on the
  underside. NEXT: fb_route.py (scripted power copper + Freerouting + pours + B.Mask opening), DRC.
- 28 Nov: placement + scripted power copper DRC-clean apart from silk (precheck stage). J7 test socket DROPPED (no
  workable place; T_TEST on test pad TP18). U3 eFuse top-left of J3 at (-18.7,-8.5). Outline drawn with arcs.
  NEXT: route (kpython build_board.py route), then silk/finish, DRC, release.
- 10:56 routing run (Freerouting, 40 passes) in progress since 10:45 (reports/route_run.log). Meanwhile: DESIGN.md
  stale D1/L2/C18 references fixed, sections 13 + 13a (bought parts, LCSC check list) written, placeholder
  `<!-- S11S12 -->` for sections 11/12; README ordering / preview / power-on written (COST_PLACEHOLDER to fill from
  the release BOM); fb_route.py gained u1_ground_stubs() (U1 ground lands to its thermal pad; used in the next run,
  or added after routing if this run is kept); plot_labelled.py written (needs the routed board's dump).
- 11:05 run 1 result: Freerouting 66 unrouted (2-layer job), 81 unconnected after fill, VM vias through In2 phase
  tracks (In2 had been removed from the DSN), signals on the bare B.Cu ring. Fixed for run 2 (started 11:00):
  In2 kept in the DSN for signals (head board's newer dsn_two_layer), ground fan-out before routing (62 vias),
  U1 ground stubs 0.3 mm, B.Cu track keep-out ring r 3.9-14.6, edge margin 0.2, grid router fb_maze.py for leftovers,
  bare-pad mask avoids tracks. Copies: route/routed_run1.kicad_pcb, reports/drc_run1.json.
  Also: README cost filled, labelled plot done (reports/fan_board_labelled.png), for_cad.py computes entries/mouths
  from pads (J6 mouth -18.70), check_layout.py has a thermostat-lead lane line, DESIGN 11 written (ROUTE_STATS and
  <!-- S12 --> placeholders to fill).
- 11:29 machine restarted during run 2's grid-router stage. Run 2's Freerouting result kept as
  route/after_fr_run2.kicad_pcb (88 unrouted; Freerouting could not enter the 0.5 mm-pitch pins at 0.2 mm clearance,
  and the Power class at 0.5 mm could not reach the small pads). NEW PLAN (run 3): Default class 0.15/0.15 (JLC 4-layer
  floor 0.127); every power net (VBAT_SW, SW_STEPUP, +9V, 9V_FUSED, TSTAT_OUT, VM, MOT_*) and the driver's and
  step-up's own short links drawn by script (fb_local.py); Freerouting then routes signals only; grid router at 0.15.
  zoom.py: close-up plots (kpython zoom.py <pcb> x0 y0 x1 y1 out F|B, then python3 zoom.py <same>).
- 12:xx run 3 preparation (all in scripts): Default class 0.15/0.15 (setup_project.py); U1 moved to (-0.9,-2.4) and its
  capacitors re-placed after TI's layout example (DS fig. 10-1): C15/C22/C19/C24 now 0402 (C307331, C307339, C88945 x2,
  numbers seen in web searches, 14 of 20 used), C16/C20/C23/R13 fixed; C3/C6 0402 above U2, C12 above the +9V bar.
  fb_local.py draws U1's right/left lanes, the VM feed (J3 pole 2 -> In2 -> over U1 -> right side), the phases (moved),
  U2's VIN/SS/BOOT. precheck_fast.py = scripted copper on a placed board for a quick DRC. fanout_planes respects In2.
  KEEPOUT_F boxes keep floating parts off the scripted copper. ERC 0, netlist check 0/0 after the part changes.
- 12:27 run 3 routing started (build_board.py route, 30 passes; log reports/route_run3.log). Scripted copper precheck: DRC 0 copper findings (route/pre3.kicad_pcb).
- 12:51 run 3 done: Freerouting 45 unrouted (it puts no via inside the B.Cu ring keep-out r 3.9-14.6: a cause), grid router -> 30 unconnected after fill (U1 left pins AVDD/SDA/SCL, U2 COMP/EN/FSW/COMP_RC). Copy route/routed_run3.kicad_pcb.
- 13:09 run 4 started: step-up C4/R6/R1/C5 fixed below U2 with scripted VCC/EN/FSW/SW/BOOT/VBAT lanes; float keep-outs in front of U1's left pins and U2's left pins. Precheck DRC clean.
- 13:49 run 4: Freerouting 38 unrouted, grid 30 unconnected (ping-pong rip-ups round U1's left). maze2 stage added (locks each joined route), running on route/routed_run4 -> main board. fb_fixups.py (vias to through, close GND vias) written.
- 14:21 run 5 started: test pads moved next to their nets, DDA-8 footprint clearance 0.2 removed (make_lib.py), maze locks joined routes, fb_fixups in the route stage.
- 14:51 run 5: Freerouting 39, grid -> 25 unconnected (11 nets). Saved route/routed_run5.kicad_pcb. Next: hand patches (fb_patches.py, build_board.py patch).
- 14:57 maze2 on run 5: 25 -> 17 unconnected (route/routed_run5m.kicad_pcb); running maze2 again.
- 15:06 run 6 prep: R2/C7/C8 now 0402 (ERC 0, netlist 0/0); step-up FB/COMP/ILIM parts fixed on the UNDERSIDE below U2's left pins with scripted vias/lanes (fb_local.stepup_left); U5 + satellites moved to the TOP back (behind J1); isolator Q1/Q2/R21/R22 anchored front-left underside.
- 15:11 run 6 started (underside fixed from run 5 via placement_b.py; analog step-up parts underside; U5 top back; TP15 top below U3; TP3 underside by the shunt). Precheck DRC clean.
- 15:34 run 6: Freerouting 33, grid -> 22 unconnected. Saved route/routed_run6.kicad_pcb; maze2 passes next, then hand patches.
- 15:44 run 6 + 2 maze2 passes: 16 unconnected (route/routed_run6n.kicad_pcb). maze2 now may use In1 at 4x cost outside IN1_SOLID rule areas (centre r 15.5, step-up, eFuse); running.
- 15:55 hand patches for U1's left pins applied (fb_patches.py; C24 moved; AVDD/GND vias), notch pour keep-outs; maze2 (In1 allowed outside centre r 9 / step-up core / eFuse) running on route/patched6.kicad_pcb.
- 16:20 maze2 with rip-up timed out unsaved (board = patched6, 17 unconnected: 4 GND islands R29/R31, C17, R19, R17 + 11 signal nets). Grid router now has no-rip-up mode, time limit and save after each join; running FB_RIPUP=0 (reports/maze2e_run6.log).
- 16:25 FOUND: kpython (k9root) clears every environment variable except FLOW_*/PANHALO_*: FB_BUDGET/FB_PASSES never reached the scripts (defaults used). Renamed to PANHALO_FB_*.
- 16:45 FOUND: the grid router barred vias from every 'no tracks' rule area (bare ring on B, In1 solid areas) although KiCad and the design allow tented vias there: fixed (fb_maze.masks). No-rip-up pass on route/maze6e (14 unconnected) -> maze2f running. fb_vias.py: via spot finder for islands.
- 16:55 maze2f: 7 unconnected left (DRV_SCL, HALL, SDA + GND islands). Saved route/maze6f.kicad_pcb.
- 17:25 PATCHES2 (U1 left fan-out redrawn: R19/R17 turned, R16/R17 lower, SCL/SDA vias, FG lane) on route/maze6f -> route/patched6b; In1 now open left of x -3.65 inside r 9; maze2h (no rip-up) running.
- 17:50 maze2h: 5 unconnected; gnd stage joined R17/R19; PATCHES3 via for R29/R31 ground -> route/patched6c. maze2i (SDA, HALL, 4M expansions) running.
- 18:10 PATCHES4 (HALL via by R15, AVDD via moved, U4 SDA strip + via) -> route/patched6d (4 unconnected, no copper DRC errors). maze2j (SDA, HALL, no rip-up, island rotation) running.
- 18:35 PATCHES5/6 (H1-H3 solid, U4 pin 3 track/no pour, U5 SDA escape) -> route/patched6e; fb_vias island finder fixed (pour seams); maze2k (SDA, +3V3_SW) + gnd stage running.
- 18:50 ROUTED: route/final6k.kicad_pcb = main board: 0 unconnected, no copper DRC findings (silk warnings only, finish next).
- 16:54 (finishing job) B-0 resolved section written at the top of pcb/board_interfaces.md. Next: silk re-run from route/final6k2 (labels capped in distance), ERC, netlist check, DRC with parity, release, for_cad, docs.
- 16:59 silk re-run (fb_silk MAX_D 4 mm, short J labels, board name on grid): DRC with parity 0 errors (4 lib_footprint_mismatch warnings = silk moved to Fab), 0 unconnected, parity 0; ERC 0; netlist check 0/0. Next: release jlc_fab.py.
- 17:00 release: origin moved to the outline's real left (x -24.843, N4 cuts the circle), lib_footprint_mismatch set to ignore as on the head board (only silk moved to Fab); jlc_fab 43 PASS / 3 WARN / 0 FAIL. Next: for_cad, DESIGN 12, README.
- 17:01 for_cad: board dump refreshed, layout check PASS (test-pad copper, not courtyard, tested against the pilasters), STEP + outline note (with B-0 lines, origin -24.843) in pcb/for_cad. Next: DESIGN 12/STATS, README.
- 17:02 DESIGN.md 11 stats/silk/test pads and 12 (checks) written. Next: README, final STATUS.
- 17:05 RELEASED (finishing job): fab/ holds gerbers zip, JLC BOM, JLC CPL, full BOM, STEP, plots; jlc_fab 43 PASS / 3 WARN (LCSC unverified,
  J4-J6 origin 0.6 mm off pad centre, 16 orientations: all for the founder in JLC's preview) / 0 FAIL. ERC 0, netlist 0/0,
  DRC+parity 0. pcb/for_cad: STEP + outline note (B-0 lines). board_interfaces.md: "B-0 resolved" at the top.
  DESIGN.md 11/12 and README.md updated (labelled picture regenerated). JOB DONE; open items in DESIGN 12 and README.
