# Power board and Hall board job: status (kept current; read this first after a restart)

Started 2026-11-24. Folders: proto/pcb/power_board/, proto/pcb/hall_board/.
No proto/cad/p1/INTERFACES.md existed at start: the mechanical interface is defined by this job
in proto/pcb/board_interfaces.md for the CAD job.

## Steps
- [ ] 1 survey of parts and symbols (in progress)
- [ ] 2 DESIGN.md power board
- [ ] 3 schematic power board, ERC
- [ ] 4 layout power board, DRC
- [ ] 5 release power board
- [ ] 6 README power board
- [ ] 7 Hall board: DESIGN, schematic, layout, release, README
- [ ] 8 board_interfaces.md

## Decisions so far (survey done, 19 web searches used; web fetch blocked)
- Boost U1 TPS61088RHLR, LCSC C87357 [WEB jlcpcb partdetail, extended]. Pins [WEB TI pin table]:
  1 VCC, 2 EN, 3 FSW, 4-7 SW, 8 BOOT, 9 VIN, 10 SS, 11-12 NC (by elimination), 13 MODE,
  14-16 VOUT, 17 FB, 18 COMP, 19 ILIM, 20 AGND, 21 PGND (pad). Vref 1.204 V, RFREQ 301k = 500 kHz at
  3.6->12 V, SS 5 uA (47 nF typ), L range 0.47-10 uH (2.2 nom), ILIM FPWM = 1.19e6/R - 1.6 A (E2E FAQ),
  tolerance -1.3/+1.1 A. TJ spec -40..125 C. Footprint Package_DFN_QFN:Texas_VQFN-RHL-20_ThermalVias.
- eFuse U2 TPS259621DDAR, LCSC C2155774 [WEB], -40..125 C, 89 mOhm. DDA pins [WEB SparkFun manual + TI]:
  1 GND, 2 dVdT, 3 EN/UVLO, 4 IN, 5 OUT, 6 FLT, 7 ILM, 8 OVCSEL (open = 13.7 V clamp), pad GND.
  ILM data points [WEB]: 453R 2.01 A, 909R 1.01 A, 7.87k 0.13 A; +-10.4 % over range. 1.2k -> 0.76 A.
  Second choice TPS259620DDAR C2155773 (latch-off) [WEB jlcpcb partdetail].
- INA219AIDCNR C87469 [WEB]; LM75BDP,118 C33099 [WEB] (TSSOP-8), LM75BD,118 C34565 SOIC-8.
- Hall DRV5033AJQDBZR C85151 [WEB], -40..125 C, LCSC stock only 6 (snapshot): stock risk.
- JST B12B-XH-A C158027, B2B-XH-A C158012 [WEB].
- DEGSON DG308-2.54 fixed screw terminal 02P C699496, 03P C691850, 04P C708735 [WEB], -40..105 C, 18-26 AWG.
- DEGSON 15EDGRC-3.5-04P-14-00A(H) C7603438 [WEB] pluggable 3.5 mm right-angle header (blower).
  Phoenix MC 1,5/4-ST-3,5 plug: 14 w x 11.1 h x 16.1 long [WEB Phoenix] -> mated ~12 mm tall (est.).
- Inductor Sunlord MWSA0603S-3R3MT: 3.3 uH, Isat 9.5 A, DCR 22 mOhm max, -55..125 C [WEB DigiKey].
- Connector plan: blower = pluggable 4P 3.5 mm overhanging a flat at the board edge; thermostat and
  Hall cable = fixed DG308 2.54 mm screw terminals (area/height in the 15 mm neck); probe XH 2P vertical;
  Module W port JST PH 7P vertical (was XH 7P); cable XH 12P vertical.
- Scratch scripts in /tmp/claude-0/.../scratchpad/pwr (bbox.py, probe_model.py).
- More LCSC [WEB]: MWSA0603S-3R3MT C408446 (extended); CL31B106KAHNNNE 10uF 25V X7R 1206 C14860
  (Murata GRM31CR71E106KA12L C77093); CL10B225KP8NNNC 2.2uF 10V X7R 0603 C100082; BAT54S (SMC) C171786;
  shunt TA-I RLS12FTCR020 20 mOhm 1206 1 W C163047 (2nd Bourns CRF1206-FZ-R020ELF C1848840).
- Soft-start cap changed to 22 nF (5.3 ms) to reuse a known part; input caps = 3 x C14860; no 1 uF parts.
- Local library proto/pcb/lib_power (make_lib.py) built: symbols TPS61088RHL, TPS259621DDA; footprint copies.
- power_board project created with setup_project.py (adds lib_power, net-class patterns +12V*, TSTAT_*, +3V3*).
- NEXT: make_schematic.py -> ERC; then make_board.py.
- [x] schematic: make_schematic.py -> power_board.kicad_sch, ERC 0 errors 0 warnings (24 Nov).
- NEXT: placement study (board is very full: Ø50 with a flat at y=+12 for the drum wiring).
- Schematic trimmed: J6 = JST SH 4P Qwiic I2C (Module W power/PWM/speed via J2); C3, C14, C16, C20 dropped;
  2 mounting holes (79,96) and (121,96) on the boost's line; 7 test pads; ERC clean; 54 parts.
- Placement study clean (reports/placement.png). Positions are in make_board.py PLACE.
- Layout decisions: VBAT_SW and SW_BOOST in Power class (0.3 mm floor) for this project (TPS61088 0.5 mm
  pitch); power paths scripted wide and locked; GND by pours + vias (removed from the Freerouting DSN).
- NEXT: write routing part of make_board.py.

## Restart, 27 Nov 2026 (revision B of both boards)
- Read: brief (now with section 9: gas is a requirement; Module W may move into the first order),
  architecture 5/8, TOOLING, R1 4, R2, proto/cad/p1/INTERFACES.md (it exists now; it did not at start).
- INTERFACES changes the power board: Ø50 with a wire notch 10 x 7 at 270 deg (-y), three Ø3.2 holes at
  r 21 at 90/210/330 deg, no part within r 5 of a hole, every connector mated from above or from the
  centre side, every plug/wire inside r 25.5 and below 12.0 mm above the top face, J1 body in y +9..+16.
  The old layout (flat edge, 2 holes) is dropped; make_board.py is rewritten.
- Hall tab: Hall switch must be 0.6 mm tall or less (X2SON class); SOT-23 DRV5033 is out.
- Decisions for rev B (reasons go into DESIGN.md):
  - LM75 OS no longer on FAN_EN (a power-up default of 80 C would block the fan in a hot wake: the
    fan must run to remove heat). OS to a test pad; firmware policy.
  - ADS1115 (0x49) added: reads the exhaust probe ratiometrically against +3V3_SW with the local ground
    (removes the 35-51 mV cable-ground error the head job found), plus TSTAT_A and VBAT_SW.
  - Drum wires: right-angle connectors whose wire ends face the notch, inside r 25.5.
- 27 Nov: web facts (searches 20-26): TMAG5231 X2SON pins 1 GND, 2 NC, 3 OUT, 4 VCC, pad NC (float or GND);
  C1D = 3 mT typ (B_OP 2-4 mT), 0.8 mT hyst, omnipolar, active-low push-pull, 20 Hz, -40..125 C;
  TMAG5231C1DQDMRR = LCSC C5220594 (150 in stock in the snapshot; DigiKey about 5,500).
  TPS61088QRHLRQ1 (grade 1, TA 125 C) = LCSC C1850341 (10 in stock, about $4.7-6.4); commercial C87357 is
  the drop-in second. DEGSON 15EDGRC-3.5: 02P C5160225, 03P C5160226, 05P C7603439 (04P C7603438 earlier);
  -40..105 C; no 06P found at LCSC. JLC Economic PCBA: single boards from 10 x 10 mm -> Hall tab made
  10.0 mm wide (interface change). Brief section 9.3: "plug-in connections only" -> no fixed screw terminals.
- Connector set rev B: J2 blower 15EDGRC-3.5-04P + J3 thermostat 15EDGRC-3.5-02P (one row, plugs to the notch);
  J4 Hall JST PH B3B-PH-K vertical; J5 probe JST XH B2B-XH-A vertical; J6 Module W I2C JST SH BM04B vertical
  (Qwiic order); JP1 rig jumper. Tach: 2N7002 buffer replaces the BAT54S clamp. calcs.py rev B done.
- 27 Nov: lib_power rebuilt (2P plug, PH3/SH4 housings, X2SON envelope, TMAG5231 symbol). make_schematic.py
  rev B written; ERC 0 violations (a PWR_FLAG wire had merged SCL into +3V3_SW: flag moved to C16); netlist
  exported. NEXT: make_board.py rev B (outline with notch, 3 holes, placement study).

## Restart, 27-28 Nov 2026: REVISION C (lead's note of 27 Nov: Module W in the first order)
Note: MCF8316A1VRGFR (C3681167) on THIS board, motor (Scorpion SII-2205-1490KV) on a 3-way plug-in
screw terminal, FAN_PWM -> chip speed input, I2C set-up, FG -> FAN_TACH, nFAULT readable, FAN_EN -> its
enable; ESC fall-back 3-pin header; Module W port J6 removed; blower J2 kept only as a bench spare;
plate up to about 125 C, head 70 C. Up to 15 web searches for the MCF8316A only.
Decisions taken while re-reading (reasons go into DESIGN.md rev C):
- rev B placement was already over-full (39 overlaps); rev C frees area: J2 becomes a JST XH 4P (bench spare),
  J6 removed, 0402 small parts, 4 copper layers (head board went 4 layers too).
- tach: rev B's 2N7002 buffer holds FAN_TACH LOW when no blower is fitted (gate pulled up) -> FG could not
  be read. Rev C: series-FET level shifter (gate +3V3_SW, drain TACH_RAW, source FAN_TACH), FG via 1 k
  onto FAN_TACH: both sources open-drain/released when idle, non-inverting.
- MCF8316A I2C behind its own 2-FET isolator gated by the chip's AVDD (head board asks for this if the
  unpowered chip clamps the bus).
- ESC header J8: SIG / NC / GND (servo order with the BEC + pin unconnected: 12 V on a servo plug's middle
  pin would back-feed the ESC's 5 V BEC). ESC power from J2 pins 1-2.
- motor leads need a hole in the board at r ~10-14 (they go straight up through the plate): slot in the
  board between the thermostat and motor plugs; CAD to align the plate hole (board_interfaces.md).
- Web search 1-2 (MCF8316A, 28 Nov): VQFN-40 RGF 7x5x1, 0.5 mm pitch. Pins: 2 DGND, 3 FB_BK, 4 GND_BK, 5 SW_BK
  (to inductor or resistor), 6 CPL, 7 CPH (47 nF, 2x VM between CPH-CPL), 9/10/11 VM (0.1 uF per pin + bulk),
  12/15/18 PGND, 13-14 OUTA, 16-17 OUTB, 19-20 OUTC. Pin 1 not found. DRVOFF high = all FETs off.
  SPEED/WAKE = speed input + wake from sleep. Other pins: FG, nFAULT, SOX (CSA output), SCL, SDA.
  www.ti.com cannot be fetched (DNS blocked).
- Web search 3: 1 DVDD (1.55 V, 1.4-1.65), 26 AGND, 27 AVDD (3.3 V no-load), 29 FG (open drain), 40 nFAULT
  (open drain). AVDD cap: 10 uF in one revision, 1 uF in another (check). Still unknown: 8 (CP?), 21-25, 28, 30-39.
- Web search 4: 30 SDA (I/O), 31 SCL (input). DRVOFF high = all FETs off, coast, no sleep. DIR = direction.
  BRAKE = logic input (brake turns on all low-side FETs). SPEED/WAKE mode by SPEED_MODE (analog/PWM/freq).
  Still unknown: 8, 21-25, 28, 32-39 (SPEED/WAKE, DRVOFF, BRAKE, DIR, SOX, EXT_CLK, EXT_WD, NC...). Fetch of
  download.mikroe.com also blocked: no more fetch attempts.
- Web search 5: 28 SPEED/WAKE, 34 DIR, 35 BRAKE (power-mag.com copy of the datasheet). Unknown: 8, 21-25, 32, 33,
  36-39 (DRVOFF, EXT_CLK, EXT_WD, SOX/DACOUT, NC, CP). Layout guess: 1-8 short side, 9-20 power side, 21-28, 29-40.
- Web search 6: 21 DRVOFF (high = all six FETs Hi-Z), 32 EXT_WD (external watchdog input), 33 EXT_CLK (external
  clock input), 22-25 NC (from MCT8316A table: likely), 36 37 39 NC and 38 SOX (E2E post citing the MCF8316A
  datasheet; the EVM schematic differs there). Pin 8 presumed CP (between CPH 7 and VM 9). Searches used: 6/15.
- Web search 7: CPH-CPL 47 nF X7R rated >= 2x VM; CP-VM 1 uF 16 V X7R; AVDD 1 uF 6.3 V to AGND; DVDD 1 uF 6.3 V
  to DGND (MCF8316C guide: effective 0.7-1.3 uF over temperature). MCF8316C guide: with the buck disabled,
  FB_BK tied to AVDD (+1 uF at FB_BK). Buck L/R values not found yet; Wurth has an "MCF8316AEVM-Buck" ref page.
- Web search 8: buck L/R options (TI E2E FAQ "Integrated buck regulators in the 8316 family"): 47 uH -> 0-200 mA
  (datasheet: 170 mA), 22 uH -> 0-50 mA (datasheet: 20 mA), 22 Ohm -> 0-40 mA; outputs 3.3/4.0/5.0/5.7 V;
  CBK 22 uF with 47 uH "best efficiency ~90 %"; "buck components must be populated whether you use the buck or
  not"; FB_BK powers internal circuits (an external 3.3 V can be applied at FB_BK with BUCK_SEL 3.3 V + power
  sequencing). Wurth lists a 22 uH WE-MAIA 78438335220 for the EVM buck. Datasheet table marks 47 uH at 3.3/4 V
  "not supported" in some column (unclear). Searches used 8/15.
- Web search 9: I2C default target address 0x01 for the RTM (production) version (APL pre-release: 0x60), set in
  DEVICE_CONFIG1.I2C_TARGET_ADDR, then write shadow to EEPROM. Control word 24-bit: CW23 OP_R/W, CW22 CRC_EN,
  CW21-20 DLEN (00 16-bit, 01 32-bit, 10 64-bit), CW19-16 MEM_SEC, CW15-12 MEM_PAGE, CW11-0 MEM_ADDR (TI E2E).
  Searches used 9/15.
- Web search 10: TA -40..125 C, TJ -40..150 C (datasheet ROC + abs max), storage -65..150. Logic inputs (DRVOFF,
  DIR, SPEED, "nBRAKE" in one copy: polarity of BRAKE uncertain!) abs max -0.3..6 V. Open-drain pull-up voltage for
  nFAULT, FG: -0.1..5.5 V. Thermal shutdown and internal pull-downs not found. Searches used 10/15.
- Web search 11: speed by SPEED_MODE (analog/PWM/freq/I2C); I2C duty into DIGITAL_SPEED_CTRL (in ALGO_CTRL1).
  Datasheet: SPEED pin < V_EN_SL longer than SLEEP_ENTRY_TIME -> sleep irrespective of I2C command; SPEED >
  V_EX_SL wakes. Factory default DEV_MODE = standby (forum): a low SPEED pin then does not cause sleep.
  Decision: SPEED/WAKE <- FAN_PWM (10 k series, 100 k pull-down); FAN_EN -> DRVOFF through an inverting 2N7002
  (DRVOFF pulled up to AVDD: FAN_EN low or FET open = bridge off) + FAN_EN switches VM (boost + eFuse).
  Searches used 11/15.
- Web search 12: pin 8 = CP (charge pump output, 1 uF 16 V to VM; internal use only). A0/A1 difference and the
  NC pins 22-25 not found. Searches used 12/15.
- Web search 13 (RGF0040E land pattern): no numbers found. KiCad has no 7x5 VQFN-40 footprint: draw one (pins
  0.25 x 0.75, 8/12/8/12 split, thermal land 5.2 x 3.2 smaller than the largest likely EP, paste windows).
  Searches used 13/15.
- Web search 14: DRV8316C RGF0040E land drawing shows "(3.5)" near the 0.6 mm via pitch: EP about 5.5 x 3.5
  (UNCONFIRMED). Land used 5.3 x 3.3 with 0.4 mm gaps. Searches used 14/15 (one left: BRAKE polarity).
- Web search 15 (last): BRAKE pin 35 is ACTIVE HIGH (high = brake); BRAKE_INPUT register can override the pin
  (10b = ignore pin, no brake). Internal pull-downs not found. ALL 15 SEARCHES USED.
- MCF8316A pin plan: 1 DVDD 1uF; 2 DGND; 3 FB_BK (buck out, 2x10uF); 4 GND_BK; 5 SW_BK -> 22 uH; 6 CPL / 7 CPH
  47nF 50V; 8 CP 1uF 16V to VM; 9-11 VM; 12/15/18 PGND; 13-14 OUTA; 16-17 OUTB; 19-20 OUTC; 21 DRVOFF (10k to
  AVDD + 2N7002 from FAN_EN); 22-25 NC; 26 AGND; 27 AVDD 1uF; 28 SPEED/WAKE (10k from FAN_PWM, 100k down);
  29 FG (470R to FAN_TACH); 30 SDA / 31 SCL (2N7002 isolator gated by AVDD, 4.7k to AVDD); 32 EXT_WD, 33 EXT_CLK,
  34 DIR, 35 BRAKE: 10 k to GND each; 36 37 39 NC; 38 SOX open; 40 nFAULT (10k to AVDD, test pad); EP GND.
- AREA PROBLEM (28 Nov): courtyard sum for rev C (two 3.5 mm plug-in terminals with plugs ~450 mm2, J1 225,
  holes' r5 keep-outs 222, motor-lead slot ~40, electronics ~570, small connectors ~180) is about 90-97 % of the
  usable area of the 50 mm disc: not placeable as INTERFACES stands. Levers being tried in a quick box study
  (scratch study_c.py): 4 layers; J2 -> 2.54 mm 1x4 header (bench spare); test pads under plug overhangs;
  mounting screws from the TOP into tapped plate holes (part keep-out r 3.5 instead of 5.0) if needed.
- 28 Nov: lib_power updated (make_lib.py run OK): MCF8316A_RGF symbol, drawn footprint
  PWR_TI_RGF0040_VQFN-40_7x5mm_P0.5mm_EP5.3x3.3mm_ThermalVias (24 vias, paste 58 %), envelope model, 3P plug
  footprint + envelope. NEXT: calcs.py rev C sections 15-22 (MCF loss/thermal at 125 C plate, start-up vs eFuse,
  VM caps, phase copper, FG/tach levels, I2C isolator, heat budget).
- 28 Nov: calcs.py rev C sections 15-21 done (reports/calcs.txt). make_schematic.py rev C written: U6 MCF8316A block,
  J7 motor 3P plug-in, J8 ESC (SIG/NC/GND), J2 1x4 2.54 header (bench), Q2 level shifter, Q3 DRVOFF, Q4/Q5 I2C
  isolator, J6 removed, LM75 OS unused, TPs 1-15. ERC 0 violations (PWR_FLAG on C30; FB_BK pin made passive).
  Netlist exported. NEXT: placement study rev C (4 layers) in make_board.py.
- 28 Nov DECISION (area): top-only needs about 94 % of the usable top area (courtyard sums, real footprints):
  impossible. Rev C goes TWO-SIDED (JLC Standard, +about $43): small-signal ICs, FETs and resistors on the
  bottom, over POCKETS in the plate; the plate touches the board only on ISLANDS under the hot parts (U6, U1+L1,
  U2) and round the 3 holes. The pockets are needed anyway: the THT connector pins stick out about 1.8-2.0 mm
  below the board, which the rev B interface (0.4 mm gap pad on a flat plate) missed. -> board_interfaces PB-3.
  Mounting stays INTERFACES B3 (screws from below, nut on top, top keep-out r 5). HOLE_PART_R back to 5.0.
- 28 Nov: PLACEMENT STUDY CLEAN (placement_c.py + islands.json; plot_placement.py rev C checks both sides, plate
  islands, THT pad clearance 1 mm on the bottom, plug envelopes, slot, hole keep-outs). Screws from the top
  (HOLE_PART_R 3.75, PB-2), slot at (11.3, -5.5) 3 x 5 mm. Boost set-point parts now 0402 (schematic regenerated,
  ERC 0). NEXT: route_power.py (scripted power copper + zones), Freerouting, DRC.
- 28 Nov ROUTING PLAN: In1 solid GND (LT_POWER); In2 signal layer + GND pour; F/B signals + GND pours.
  Scripted locked copper: VBAT_SW and SW_BOOST (top, + zones reserved by TEMP keep-outs), the 12 V main path
  C13 -> (top x 8.8) -> via -> U2 IN (bottom, moved right) ; U2 OUT -> TSTAT_A bottom track y -6.0 -> J3.1 ;
  J3.2 -> TSTAT_B on In2 -> R14 (bottom, near J3) ; R14 -> +12V_FAN on In2 -> via (-2.5,-0.5) -> C33 -> VM pins;
  C30-C32 joined on the bottom + In2. Phases U6 -> J7 top 0.75 -> 1.0 mm. INA219 Kelvin via NET TIES NT1/NT2
  (schematic: U3 pins 1/2 on SENSE_P/SENSE_N) so the router can never send fan current through the sense lines.
  Freerouting: every net except GND, branches at class width. Then pours, stitching, DRC.
- 28 Nov: placement final candidate (0 findings; net ties excluded by design). Changes: U4 LM75 to TOP left
  edge (-19.0, 10.5); C33 0402 25 V under the VM pins; R5/R6 x 7.6; U2 bottom rot 90 at (-10.4,-10.8); R14
  bottom rot 90 under J3.2; NT1/NT2 at R14's pads; U3 (-0.5,-8.6). NEXT: route_power.py.
- 28 Nov: route_power.py (scripted power copper, fan-out, Freerouting, pours) and silk_power.py written; make_board
  main() calls both. Starting the first full build (background, log reports/make_board.log).
- 28 Nov: DESIGN.md rev C written (sections 1-11, 13, 14; section 12 check results to fill). calcs.py: section 9
  rewritten for rev C, section 16 with plate islands (MCF TJ 137-145 C at a 125 C plate).
- 28 Nov FIRST FULL ROUTE (30 passes): 238 DRC findings + 12 unconnected. Causes and fixes (second build running):
  1. edit_dsn removed GND's vias/stubs from the DSN, so Freerouting routed straight through the ground fan-out
     (93 shorts, crossings, hole-to-hole). Now prepare_dsn() keeps GND in a class of its own (GNDX) that
     Freerouting ignores (--router.autorouter.ignore_net_classes=GNDX): pads, vias and stubs stay obstacles.
  2. Freerouting routed signals on In1 (the ground plane): In1 now has a whole-board wire keep-out in the DSN.
  3. Copper 0.16-0.26 mm from the edge (router keeps 0.2): DSN outline inset 0.12 mm, slot keep-out grown 0.12.
  4. Router neck-downs into 0.24-0.25 mm pins (0.1 mm signal, 0.25 mm Power): fix_thin_tracks() after import;
     +3V3_SW, HALL_VCC, MOT_FB_BK, MOT_SW_BK moved to the signal class (mA currents; DESIGN 8 unchanged);
     scripted joins now pass through each pin's centre (U1 VOUT 14-15-16, SW 4-7, U6 VM 9-10-11, phase pairs),
     so the router no longer adds its own thin links; scripted pin stubs 0.3 mm (were 0.24/0.25).
  5. OUTLINE BUG (also in rev A/B): the notch fillets were drawn on the wrong side, cutting 0.5 mm reliefs into
     the board at (+-5, -17.5); C12's pad touched the edge. Fixed in make_board.outline().
  6. U2's thermal-pad vias were plated holes inside J3's (top) courtyard: new footprint PWR_TPS2596_DDA-8 without
     vias (eFuse loss under 0.07 W); schematic regenerated, ERC 0, netlist re-exported.
  7. Fan-out stubs could pass through other pads' mask openings: the stub path is now checked too.
  Also: islands.json U6 -> [-3.5, 1.1, 5.7, 7.8] (placement study 0 findings), calcs A_ISL_U6 62 mm2 (MCF TJ
  145 C at 1.0 W, 125 C plate, unchanged).
- 28 Nov SECOND/THIRD ROUTE: GND kept in the DSN with In1 as its plane (the whole-layer wire keep-out also kept
  vias out: 160 unrouted). Freerouting then left 45 unconnected; new maze_power.py (the head board's grid router
  extended to F/In2/B) brought it to 17. The rest were placement problems: the boost's FB/COMP pins hemmed in by
  C13 and its via, its EN/FSW/VCC pins by the switch-node copper, the motor chip's top pins by two rows of bottom
  resistors with no room for vias, the ADS1115's inputs facing away from their filters. Fixes: R35-R38 removed
  (pins tied to GND; schematic regenerated, ERC 0), resistor row at y 9.0, C13 (8.95, 5.8), V1 (9.9, 5.6), C3, C7,
  C37, R2, Q4, Q5, R40 moved, U5 rotated 90 at (2.4, -14.7), R7 to y -16.45 (U2's new courtyard); EN/FSW/VCC links
  scripted. Placement study 0 findings. Full build running (make_board.py: Freerouting + grid router).
- 28 Nov late: builds 4-6. Charge-pump and buck pins of the MCF8316A scripted (C36 (-3.4, 2.7), C35 (-5.3, 0.1),
  C38 (-3.7, 7.4), L2 rotated 180 so its switch pad faces the chip; VM feed lowered to y 1.0, C33 (-1.5, -0.1),
  CP via (-2.0, 2.05)); V1 (10.1, 5.4); C7 (14.0, 8.3); SW strip starts at x 14.8. Net-tie bridges are obstacles for
  the fan-out and the grid router. A project-only DRC rule (THT ground pins may resolve with one spoke) - first
  written as "(min_resolved_spokes (min 1))", which kicad-cli 9 silently rejects together with the WHOLE rules file
  (11 false clearance findings appeared); the valid form is "(constraint min_resolved_spokes 1)".
  Test pads re-arranged so that single-digit numbers sit in the top-right crescent (labels fit between pads):
  TP3 moved up there, TP11 under J3's plug. Labels placed by a search using the real text outlines.
  Build entry point renamed build_power_board.py (a make_board.py process was killed from outside once).
  Grid router: removed items are kept referenced (a segfault after rip-up otherwise); ground anchors may rip up;
  last clean-up uses KiCad's TestTrackEndpointDangling.
