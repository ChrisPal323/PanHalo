# Head board (M-E01) job status

Kept current while the job runs, so a restart loses nothing. Newest entry last.

- 24 Nov 2026: inputs read (brief, architecture section 5 and 8.2, TOOLING, R1 4, R2, electronics.md B). No
  INTERFACES.md from the CAD job exists yet, so the architecture's outline (Ø82 disc, 4 holes Ø3.2 at r 37,
  pack strip |y| < 10 under the board) is followed.
- Early decisions (reasons go into DESIGN.md):
  - ESP32-C3-WROOM-02-N4 module (complete in KiCad's library) instead of the MINI-1 (not in the library;
    a hand-drawn LGA footprint is a first-order risk). It is 3.2 mm tall, which does not fit under the
    top cap, so it goes on the BOTTOM side beside the pack, antenna at the board edge.
  - LED driver AW9523B (KiCad symbol and footprint exist). Hardware made safe for any power-up default
    of its ports (inputs, outputs low or outputs high), because the defaults are not confirmed here.
  - FAN_PWM moved to GPIO21 (U0TXD toggles at boot; harmless on PWM because the fan has no power then);
    CHG_CE moved to GPIO6.
  - 3.3 V buck-boost TPS63001 (fixed 3.3 V; symbol and footprint in KiCad).
- Web facts found (5 searches, now stopped): LCSC C28060 = TPS63001DRCR; C148077 = AW9523BTQR;
  C2866708 = CSD17581Q3AT (JLC extended); C111356 = CSD25402Q3A (search-result title only); JLC
  capabilities page lists double-sided placement for SMT and through-hole (bottom-side THT not stated).
- Further decisions: module = ESP32-C3-WROOM-02-N4 on the BOTTOM, antenna pointing inward over the pack
  strip (its keep-out then lands where nothing is placed anyway); footprint copy with 0.3 mm thermal vias
  (library has 0.2 mm). Q1 = CSD25402Q3A wired S S S G / drain on pad (KiCad's own symbol shows D and S
  swapped; physics and every other SON-8 P-FET say drain = pad; flagged). Q2 = CSD17581Q3AT low side.
  Mounting holes at 60/120/240/300 deg, r 37 (clear of the pack's lead-bend zone at +x and of the USB-C).
  Light ring: 18 LEDs, 4 white + 1 amber + 1 red per segment, offsets -52 W, -41 A, -16 W, +16 W, +41 R, +52 W.
- Schematic done: make_schematic.py -> P1_M-E01_head-board.kicad_sch; ERC 0 findings; check_netlist.py: all 396
  intended pin connections match the exported netlist; net-by-net review done (reports/schematic_nets.txt).
- Layout decisions in progress: pure Ø82 circle; USB-C front at y = +41.0 (corners overhang 0.24 mm);
  module U1 centre (0, -27), antenna toward +y; J1 changed to the VERTICAL 3.81 mm header (plug hangs down,
  leads loop up into it from below) because a right-angle plug has no room for the 16 AWG U-turn.
- Placement iteration 4: check_layout.py (true courtyard overlaps, keep-outs, through-hole pads of the other
  side) clean. Outer white LEDs moved to +-49 deg (USB-C shell pads). Charger U2 on the top at (29.5, 6.0).
- Routing stage written (routing.py): hole keep-outs, ground-return corridor, power areas reserved then
  poured, scripted locked copper (Q1/Q2 gates, BAT_P/VBAT_SW stubs, inductor, LED anode arcs), ground
  fan-out vias, Freerouting with GND and power nets removed from the .dsn, pours, stitching vias.
  Test pads reduced to 13 (header pins on the top side serve as the other test points). R1 (Q2 gate)
  now fed from BAT_P; R2, R5, C4, R6, Q8 moved to the top side.
- 27 Nov 2026, resumed (job restarted). Found: routing run of 24 Nov left 36 connections unrouted and 40
  same-side courtyard clashes; CAD's INTERFACES.md now exists (B5 board z 84.0-85.6, B6 J2 body inside
  y +14..+22 / x -17..+17, B7 USB-C mouth at y +41.1 with the flat at y +40.6); brief section 9 (gas hobs)
  added. Decisions for revision B of the layout:
  - 4 copper layers (In1 solid GND, In2 +3V3 plane with battery-path islands): the 2-layer two-sided round
    board with the 22 mm pack strip did not route; 4 layers also give the module, the buck-boost and the
    3 A ground return a solid reference. Cost difference small against assembly (est.).
  - Module U1 on the bottom with its antenna at the -y board edge (radio usable for an optional BLE log on
    gas tests), not over the cell.
  - J2 centred at x 0 inside the B6 box; USB-C mouth at y +41.1; outline flat at y +40.6.
  - Battery plug: J1 is plugged before the board is lowered (no access to the board's underside after);
    assembly steps 36/38 change (board_interfaces.md).
  - New JP1 "BENCH ONLY" jumper (USB fan veto off) for ruling 8.15's debug build; else the hardware VBUS
    veto blocks the fan whenever USB is in.
- 27 Nov: library rev B (module keep-out x +-9.5, courtyard = body + 0.25); project set to 4 layers
  (make_project.py --layers 4). Schematic rev B: C0 placeholders replaced from web results (J1 C8387,
  F1 C57525, D20 C353464, L1 C279948 on the Sunlord SWPA4030 footprint, J2 C158027, TH1 C47118797, U1
  C2934560 seen); Q12/Q13 now 2N7002 (C8545, basic); R16 68k (9.1 h timer); JP1 bench jumper (C124375);
  inner white LEDs at +-17 deg; test pads TP1-TP20. ERC 0, check_netlist 0 mismatches.
  Layout rev B decisions: J2 pins at y +24.5 (body y +21.1..+26.85: its pin tails, 1.8 mm above the top
  face, must stay out from under the pressable Ø44 button cap; B6 box was y +14..+22) -> board_interfaces.md;
  J1 right-angle with its plug toward -x along the pack strip's +y edge (pins x 31.0, y 13.4/17.2): the
  leads loop from the pack end under the plug and enter its wire face from -x.
- 27 Nov: rev B placement done and clean (check_layout.py rev B: 0 findings): make_board.py rewritten
  (4 layers, outline with the flat, direction checks for J1/J2/J4/U1 pass), placement.py rewritten,
  plot_board.py and check_layout.py updated for INTERFACES' zones. Next: routing.py rev B (pours for the
  battery path, BAT_P/gate vias, GND/+3V3 fan-out to In1/In2, LED anode vias, Freerouting on F/B, pours).
- 27 Nov 21:56, resumed after a restart (the routing run of 21:52 had written route/board.dsn and the fan-out,
  then stopped; no session file). New note from the lead (27 Nov): fan = Scorpion SII-2205 on a TI MCF8316A on
  the POWER board, first order; blower header kept as a bench spare; head interior up to about 70 C, power
  board plate up to about 125 C. For this board: no new function; check FAN_PWM / FAN_TACH / FAN_EN / I2C
  against the MCF8316A, parts against 70 C, cell probe and charger TS when the head is warm. Plan: (1) route
  rev B (make_board.py full, in the background, log reports/make_board.log); (2) while it runs, the MCF8316A
  and 70 C checks into head_calcs.py and DESIGN.md (rev B rewrite of DESIGN.md: it still says rev A);
  (3) DRC, release, README.
- 27 Nov 22:20: head_calcs.py sections 14-16 (MCF8316A wires, 70 C, warm-head charging) added and run; DESIGN.md rewritten as rev B2 (sections 1-8; 9-10 to fill after routing/release). No schematic change needed for the MCF8316A note.
- 27 Nov 22:40: rev B routing run 1 (Freerouting 40 passes): 11 connections unrouted (5 of them VBUS, which
  must go round J2's pin row) and the script crashed on SetLocalThermalGapOverride (fixed: SetThermalGap).
  Changes: VBUS now scripted (routing.py, 0.4-0.5 mm, round J2's left end, along y 11.9 on the bottom, via at
  (28.9, 11.6) to C6/U2.13); U3 pins 6-7 tied; TP3 (BAT_P) moved to (26.5, 23.5) with a 0.8 mm scripted link
  (BAT_P is HighCurrent class); fan-out now gives GND/+3V3 test pads a via; new maze.py = grid router with
  rip-up for what Freerouting leaves (runs after the power zones exist, before the fill). Testing maze.py on
  the run-1 board before the full re-run.
- 27 Nov 23:15: run 2 (scripted VBUS, Freerouting 60 passes + maze rip-up) left 10 nets in pieces: the LED
  driver U4 and the charger U2 had pins boxed in (R46/C24 in front of U4's pins; C6 in front of U2's TMR/ISET
  pins; locked fan-out vias). Rev B2 changes: ISET switch removed (R12 = 1.0 k fixed, R13/Q9/R14/TP17 gone;
  half rate now from the USB500 input limit); R16/R12 right of U2's pins 14/16 with scripted links; C6 below
  the new VBUS via at (26.95, 12.0); C7 to (24.85, 9.9); R17 to (21.0, 16.0); U4: C24/C23/R46 above the chip,
  VDD/SDA/SCL escapes scripted; fan-out keeps 1.4 mm escape bands round U2/U3/U4; U3 VSYS link scripted;
  J1 pads 2.1 x 3.6 -> 2.1 x 2.6 (1 mm copper gap to R12's GND pad). ERC 0, netlist 0 mismatches,
  check_layout 0. Next: fan-out stage + DRC check of the scripted copper, then the full run.
- 27 Nov 23:35: fan-out-stage DRC clean of crossings/clearance (only TEMP keep-outs, silk and 5 lib-mismatch
  warnings left). U2 thermal vias now board vias (footprint PTH pads were inside J1's courtyard); far-side
  thermal-via pads tented; corner GND pins U2.8/U4.18/U4.24 get scripted vias; VBUS long run at y 10.85 (in the
  strip); fan-out checks its stub; maze.anchor_plane_pads joins via-less GND/+3V3 pads to the plane.
  Starting full run 3.
- 27 Nov 23:20: run 3 failed round U2 (all its pins). Rev B2 breakouts: every signal pin of U2 and U4 now has a
  scripted escape (vias for U2 pins 5-7 and TS, CE to R17, VSYS into C7, CHG_N/ILIM down C7's sides; U4 left
  pins to 6 vias at x -31.5, bottom pins to 5 vias at y -8.6, ILIM_HI to a via, RSTN to R46 above);
  C7 rot 270 at (24.75, 9.35), R15 (26.5, 6.9), R18 (24.4, 6.1), C23/C24/R46 rearranged above U4.
  Fan-out-stage DRC: no crossings/clearance. maze.cleanup_dangling removes unused escapes. Starting run 4.
- 27 Nov 23:44: run 4 got Freerouting + maze down to 3 nets in pieces, but the new dangling-cleanup then
  removed 989 pieces: maze routes ended in raster cells just outside their target copper (PIL fills the outline),
  so KiCad (anchor rule) saw grazing, unconnected joints and the cleanup cascaded. Fixed: start/target masks
  shrunk 0.04 mm; maze.islands and the cleanup now use KiCad's anchor rule. silk.py rev B2 (footprint silk that
  hits pads/edge/other silk moved to Fab; labels placed with a free-spot search) tested: 0 silk findings.
  Starting run 5.
- 28 Nov 00:10: FOUND: Freerouting routed signals on In1/In2 (the plane layers had no plane shapes in its job),
  cutting the ground and 3.3 V planes, and the grid router (outer layers only) saw those nets as broken: the
  cause of the rip-up thrash in runs 2-5. Fixed: wire keep-outs on In1/In2 in the DSN. Starting run 6.
- 28 Nov 00:20: run 6 (planes kept free of wires): Freerouting on the two outer layers alone left 61
  connections (36 nets) unrouted; the grid router was far too slow for that many; run stopped. Decision
  (rev B2 stack-up): In1 = solid ground plane (no wires); In2 = third signal layer with a +3V3 filler pour;
  +3V3 is routed as a net (Power class 0.3 mm). Test pads cut to 11 (rails + charger signals). maze.py made
  layer-aware (F, In2, B).
- 28 Nov 00:40: Freerouting tests (scratch): a wire keep-out over all of In1 also stops it placing any via (0 vias,
  71 unrouted); a GND plane shape on In1 gives 88-107 unrouted; with both inner layers open: 17 unrouted, 98 vias.
  Decision: wires allowed on In1 except over three regions where the ground plane must stay whole (IN1_SOLID:
  the 3.3 V converter, the charger, the 3 A ground return from J2 to Q2); In2 a signal layer with a +3V3 filler;
  the grid router works on all four layers. Starting run 8.
- 28 Nov 00:55: run 8: Freerouting 17 (mostly the scripted breakouts it does not count), grid router 7 joins, but
  DRC found inner wires through through-hole pins (KiCad's DSN gives THT padstacks only F/B shapes), stitching
  vias on inner wires, necked +3V3 tracks and close vias. Fixes: padstacks get In1/In2 shapes; stitching checks
  inner wires; DRC-driven repair loop (rip up unlocked copper in DRC errors, reroute, up to 5 rounds); C1's
  ground pad gets a scripted via. Starting run 9.
- 28 Nov 01:00: run 9: repair loop converged to one open net (Q2_GATE: its pin boxed by Q2's ground vias and the
  BAT_P area) and some one-cell dangling stubs. Fixes: Q2 gate scripted to R2 at y 18.4; maze drops one-cell
  stubs; repair also rips dangling unlocked tracks of nets without zones. Starting run 10.
- 28 Nov 01:12: run 10 complete: every net in one piece, 0 unconnected after the pours. Next: silk.py, full DRC.
- 28 Nov 01:25: polish (DRC-based, now in routing.py) fixed the last two tracks (in the module's antenna keep-out:
  maze now reads footprint keep-outs) and two dangling vias; J3 ground pin solid to the planes (starved thermal);
  R24 in_bom=no in the schematic (parity). silk.py rev B2: all labels placed. FULL DRC (all severities, schematic
  parity): 0 violations, 0 unconnected, 0 differences. Next: plots, layout check, release.
- 2026-11-28 release run 1: 42 PASS, 4 WARN, 1 FAIL. The FAIL was a tool bug: check_step.py looked for a
  STEP model of R24, a do-not-fit part that the STEP export (--no-dnp) rightly leaves out. Fixed
  tools/jlc/check_step.py to skip do-not-fit parts (2 lines); release run 2 started.
