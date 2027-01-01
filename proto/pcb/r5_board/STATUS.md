# Board 20 (R5), revision 3: status

*Designer's notes. Files named here that are not in your folder are in the repository; they are not needed to order or build the board.*

31 December 2026. **Two independent checks of revision 2 are worked in; board routed again, checked, all order files made new. Not built, not tested, not committed. Firmware not written.** To order: `README.md`. How it works: `DESIGN.md`. "UNCONFIRMED" = only a built board or the board house can answer it. **Files of revision 2 must not be used.**

## 1. Files

| File | Use |
|---|---|
| `README.md` | what to upload, options, what to look at, assembly |
| `fab/P1_R5_board20_gerbers.zip` | gerbers and drill files, for either board house |
| `fab/P1_R5_board20_bom_jlc.csv`, `_cpl_jlc.csv` | JLCPCB parts list and placement (angles and centres of JLC's library) |
| `fab/P1_R5_board20_bom_pcbway.csv`, `_pos_pcbway.csv` | PCBWay parts list and placement (KiCad's angles, body centres) |
| `fab/P1_R5_board20_bom_full.csv` | all fields |
| `fab/P1_R5_board20.step`, `placement.json` | for the CAD model |
| `fab/plots/` | schematic, drawings, pictures of the gerbers |
| `P1_R5_board20.kicad_pro`, `_sch`, `_pcb`, `_dru` | KiCad 9 project |

Board data: 87.6 x 87.3, 4 layers, **1.0 thick**, parts on top only, 151 parts, 37 part numbers (17 extended at JLC).

**Rebuild** (change nothing by hand in KiCad): `./run_checks.sh`; compile `gridroute.cpp` with g++ to `<WORK>/gridroute` (`WORK` is set in `routing.py`); `kpython build_board.py route`; `kpython build_board.py finish`; `kpython check_layout.py`; `python3 ../tools/jlc/jlc_fab.py P1_R5_board20.kicad_pro --layers 4`; `python3 make_order_files.py`; `python3 check_jlc_library.py`.

## 2. Faults and decisions

**Schematic (revision 2)**

| # | Fault | Decision | Reason and change |
|---|---|---|---|
| 1 | Middle wire by-passes the protector | **accepted** | Q2/Q3 cut only the minus wire; a cell could still be charged or emptied through the middle wire. Q7 and Q8 (same part as Q2) now cut it too, each on its own protector output. A high-side protector was refused: new chip, more parts |
| 2 | Sleeping protector never woken | **accepted** | The old rule waited for "pack reads 0 V", which may never appear. New firmware rule (`DESIGN.md` section 3) and two pads, `WAKE` and `GND`, as a fallback by hand. A self-waking version of the chip exists, but no stock was found |
| 3 | Motor driver does not sleep by itself | **accepted, firmware** | It would stand by at 8 to 15 mA. Firmware must set the sleep mode and read it back before `SPEED` goes low (`DESIGN.md` section 6, rule 8) |
| 4 | Off current too high | **accepted** | R20 is 100 k and RT2 a 100 k sensor (C77130); R23 is fed by the driver's own 3.3 V, which is off in sleep. New table of voltages in `DESIGN.md` section 6 |
| 5 | FG/nFAULT line without a sure pull-up | **accepted** | R29, 10 k, to the driver's own 3.3 V |

**Layout and order files (revision 3)**

| Fault | Decision | Change |
|---|---|---|
| JLC file: 13 parts turned wrong | **accepted**; own fit of all 37 library drawings gives the same 13 | `JLC_Rotation` per part: +180 for Q1 to Q8, D2, U1; +270 for U2, U3, U6. New check `check_jlc_library.py` |
| JLC file: J1 and U5 off centre | **accepted** | J1 4.71 behind the mouth, U5 at its pad centre. PCBWay: body centres |
| Charger's switching track beside the middle-cell wire | **accepted** | C6 on the switching copper, R9 at the chip; 1.28 apart, was 0.26 |
| Motor driver: converter tracks, C19, C20 | **accepted** | feedback 0.5 wide, GND strip, capacitors at 1.6 and 1.4 |
| Vias in U5's pads | **accepted** | none left on the whole board |
| Plane in front of the aerial | **accepted** | plane cut away; one 0.3 track feeds the LEDs there |
| Cell pads 0.5 apart | **accepted** | `-` to `+` 2.5 between pads; `MID` on the other side of the socket. No fuse in the cell lead: README asks for cells with their own protection board instead |
| `+` hole over the edge of the cell | **accepted** | all hole edges at y 35.35 or more; cells end at 34.4 (R5) and 34.9 (ABS). No extra sheet; stubs 0.3 and tape |
| Temperature sensors in air, 2 K missing | **accepted** | soft pad in README section 4; +2 K in firmware rule 4 |
| Motor pads near two LEDs | **accepted** | pads 1.4 wide, pitch 2.0: 1.04 to the LED bodies |
| Uneven LEDs at the back | **not changed** | The 36 holes of the printed top plate A14 are cut for today's angles, and the two visible gaps would stay anyway: 23 degrees over the socket (its width) and about 12 at the motor wires. Possible later together with A14: see section 4 |
| USB lip and seal, tool slot wall, pegs on the ledge, old board in the model | **accepted, not mine** | CAD work, section 4 |


## 3. Checks run on the final files

| Check | Result |
|---|---|
| ERC, all severities | 0 |
| Netlist against the generator (444 pins) and against the hand-typed `intent.txt` (472 pins) | 0 differences |
| DRC, all severities, with schematic comparison | 0 errors, 0 warnings, 0 open connections, 0 differences |
| `check_layout.py`: the points of the two reviews, measured on the board file | 15 pass, 0 fail; the revision 2 board fails 12 of the 15 |
| `check_jlc_library.py`: all 151 parts against JLC's library drawings | 0 faults; revision 2: 15 |
| Release script | 44 pass, 0 fail, 3 for a person to look at (README section 3) |
| Gerbers read back: outline, 549 holes, sizes, edge | pass |
| Nine faults seeded in scratch copies: cut track, moved LED, short, copper under the aerial, wrong value, via at a pad, switching track below, middle wire past `-`, wrong socket centre | all caught; the unchanged copy gave 0 findings |
| Socket, switch, motor pads, 36 LEDs against the CAD model's places | equal, 39 of 39 |
| Heights | tallest U5 2.40, J1 2.36; limit 2.7 |
| STEP against `placement.json` | 503 solids, all inside their part's box |
| PCBWay files against the board | same parts, places and turns |
| Released gerbers against a fresh export of the board file | same, 11 of 11 layers |
| Board STEP in the ABS parts A12, A14, A15 and in the R5 upper body, cells and top cap | 0 overlap. Free under each cell hole for a wire 3.0 wide: 7 in ABS; in R5 the same for `-` and `MID`, none for `+` (section 4) |

Results: `reports/`. Not done: simulation, a second look at revision 3, an upload to either board house. The library fit assumes that JLC places by its library's zero angle and origin.

## 4. For the CAD model

Seen from above, y to the back. KiCad: x = 100 + x, y = 100 - y.

| Item | Board 20 |
|---|---|
| **Cell wires (changed)** | holes 1.7 wide: `-` (5.9, 36.4), `MID` (-6.8, 36.4), `+` (11.0, 36.2). Keep 3 free under and over each. Only the three motor wires use the notch at 112 degrees |
| **Motor pads (changed)** | three at 112 degrees, r 38.6, **pitch 2.0** (was 2.2), 1.4 wide |
| USB notch | x +-4.62 from y 39.48, corner reliefs to y 39.13; x +-6.30 from y 43.05 |
| Socket | 0.80 below and 2.36 above the board's top; 8.94 wide, 6.50 long, mouth at y 46.08; peg tips x +-5.72, y 43.4 to 44.6, to 1.0 below the top |
| LEDs (unchanged) | 101.4 and 78.4 degrees; next 105.8 and 118.2 (r 40.6), 73.0; all others r 40.9 |
| Switch | x 0, y 0 |
| Temperature sensors | x +-1.3, y -14.6; copper under them on the bottom, x -5 to 5, y -19.8 to -12: soft pad 1.5 thick, pressed to 1.0 |
| Outline | unchanged |

**ABS version:** no change needed for the board.

**Silicone version, `cad/r5/model.py`, still to do** (numbers from the second check, except where noted)
1. **USB cover and seal:** `USB_Z = Z_BOARD1 - 0.80`; draw this socket; lip centre z 50.18, about 8.0 x 2.2, slot at least 1.0 high; relief in the seal 9.3 wide, 0.3 deep, r 45 to y 46.1.
2. **Tool slot wall at 75 degrees:** inner face to about r 40.9, half width about 3. Today it is 0.09 from a 1.8 wire in the `+` hole (own measurement).
3. **Socket pegs:** relief in the upper body x +-6.6, y 42 to 45.3, down to z 48.0.
4. Load the board's STEP and `placement.json` in place of `board()`; make the plate its full 1.0 thick (the STEP has 0.91); draw the cell wires; run `check.py` again.

**If the LEDs are to be more even later:** 78.6, 69.9, 61.2, 52.4, 43.7 on the right, 127.1 and 136.1 on the left, all others as now. Steps then are 8.7 and 8.9 instead of 5.4, 8.0 and 6.8. Needs new angles in `fixed_geometry.py` **and** in `leds()` of A14, both parts made new. Not tried.

## 5. Before ordering

README section 3. Stock on 31 December: MCF8316A1 1,109, BQ25887 2,959. The LCSC numbers were read on lcsc.com, not on JLC's own parts page.

## 6. First board

1. Off current, with the driver asleep: about 55 uA expected.
2. With Q2 held off, current in the middle wire: 0 expected.
3. Protector: does the charger wake it? If not, `WAKE` to `GND`.
4. Real cell temperature against RT2: is it 2 K?
5. Charger address (0x6A or 0x6B); fit of U6 on its pads; heat of U6 at High; brightness; ripple on C18.

UNCONFIRMED until then: all of the above, and the radio range.
