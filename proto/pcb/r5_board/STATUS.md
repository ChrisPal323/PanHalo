# Board 20 (R5), revision 4: status

*Designer's notes. Files named here that are not in your folder are in the repository; they are not needed to order or build the board.*

2 January 2027. **An independent review of revision 3 and three cost studies are worked in as nine changes, H1 to H9 (section 2). The board was routed anew only where these changes touch it, checked, and all order files were made new. Three independent checks of revision 4 (circuit, factory files, notes) followed; their corrections are worked in. They changed the notes, two note fields in the schematic and the maker's number of D2, and no copper. Not built, not tested. Firmware not written.** To order: `README.md`. How it works: `DESIGN.md`. "UNCONFIRMED" = only a built board or the board house can answer it. **Files of revisions 2 and 3 must not be used.**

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
| `kept_routes.json`, `keep_routes.py` | new: the autorouter's tracks of revision 3, and the script that wrote them down. The rebuild needs the first file (section 2, "Tools") |
| `reports/rev3_to_rev4.txt` | new: every difference between the board files of revision 3 and revision 4 |

Board data: 87.6 x 87.3, 4 layers, **1.0 thick**, parts on top only, 152 parts, 35 part numbers (18 basic at JLC, 17 extended; one of the 17, D2, is "preferred extended").

**Rebuild** (change nothing by hand in KiCad): `./run_checks.sh`; compile `gridroute.cpp` with g++ to `<WORK>/gridroute` (`WORK` is set in `routing.py`); `kpython build_board.py route`; `kpython build_board.py finish`; `kpython check_layout.py`; `python3 ../tools/jlc/jlc_fab.py P1_R5_board20.kicad_pro --layers 4`; `python3 make_order_files.py`; `python3 check_jlc_library.py`. Since revision 4 the same input gives the same tracks, vias, parts and silk each time (section 3).

## 2. Faults and decisions

**Schematic (revision 2)**

| # | Fault | Decision | Reason and change |
|---|---|---|---|
| 1 | Middle wire by-passes the protector | **accepted** | Q2/Q3 cut only the minus wire; a cell could still be charged or emptied through the middle wire. Q7 and Q8 (same part as Q2) now cut it too, each on its own protector output. A high-side protector was refused: new chip, more parts |
| 2 | Sleeping protector never woken | **accepted** | The old rule waited for "pack reads 0 V", which may never appear. New firmware rule (`DESIGN.md` section 3) and two pads, `WAKE` and `GND`, as a fallback by hand. A self-waking version of the chip exists, but no stock was found |
| 3 | Motor driver does not sleep by itself | **accepted, firmware** | It would stand by at 8 to 15 mA. Firmware must set the sleep mode and read it back before `SPEED` goes low (`DESIGN.md` section 6, rules 21 and 28) |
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
| `+` hole over the edge of the cell | **accepted** | all hole edges at y 35.35 or more; cells end at 34.4 (R5) and 34.9 (ABS). No extra sheet; wire ends on top cut to 1 or less, and tape |
| Temperature sensors in air, 2 K missing | **accepted** | soft pad in README section 4; +2 K in firmware rule 31 |
| Motor pads near two LEDs | **accepted** | pads 1.4 wide, pitch 2.0: 1.04 to the LED bodies |
| Uneven LEDs at the back | **not changed** | The 36 holes of the printed top plate A14 are cut for today's angles, and the two visible gaps would stay anyway: 23 degrees over the socket (its width) and about 12 at the motor wires. Possible later together with A14: see section 4 |
| USB lip and seal, tool slot wall, pegs on the ledge, old board in the model | **accepted, not mine** | CAD work, section 4 |

**Revision 4 (2 January 2027)**

Revision 3 was read by five reviewers, one per block, and their findings were checked by two more. Three cost studies ran beside them. The numbers in the last column are the findings' own (C = cells, CHG = charger, M = motor, C- = controller, L- = layout).

| # | Change | Why | Answers |
|---|---|---|---|
| H1 | R7 5.1 k (C25905), R8 10 k (C25744); were 100 k and 200 k. The 200 k number is gone | With USB out, D2 leaks from the cells into the USB rail when hot (about 34 uA at 85 degrees, typical). Into 300 k that read as "USB present". Into 15.1 k it is 0.5 V on the rail and 0.34 V at the pin. Almost the same ratio (0.662, was 0.667): 3.31 V at 5.0 V. Costs 0.33 mA, only with USB in | C1, CHG-1, C-1 (serious, confirmed) |
| H2 | U2 pin 5 is off the USB rail and left open, with a no-connect flag. No track and no pour touch its land; the nearest USB-rail copper is 0.25 away | The controller's own USB pull-up on D+ (2.2 k by Espressif's reference manual, register USB_SERIAL_JTAG_CONF0; its datasheet gives no figure) fed the USB rail through U2's diode to pin 5. "USB present" then stood in the undefined band whenever the controller was awake. ST's data sheet (DS4260 Rev 7, functional diagram) shows the clamp inside the part between pin 5 and pin 2 (GND), and each data pin with one diode to the pin 5 rail and one from GND. So the data lines keep their clamp with pin 5 open. ST does not forbid an open pin 5; it also does not say in words that it is allowed. The USB rail itself is now guarded by D1 alone | the verifier's new finding (serious) |
| H3 | The three cell pads carry a pad clearance of 0.50 in `PackHoles_3`. Pours, planes, tracks and vias of every other net now stay 0.50 or more away on all four layers. Three tracks moved: LED_A36 (top), USB_DN and LED_A01 (bottom) | These pads are soldered by hand and carry the cells before the fuse and the protector. Other copper was 0.22 to 0.26 away | C2 (minor; the reviewer asked for 0.8, the ruling was 0.50) |
| H4 | The 16 signal lands of J1 moved 0.10 toward the mouth, to the maker's place: 4.70 to 5.70 behind the front pegs. Notch, outline, socket body, the two slots and the placement centre did not move | The leads lay on 0.30 of land, the maker draws 0.40. The lands are now 0.20 from the routed end of the notch. That is JLC's stated least distance of copper to a routed edge (read again on JLC's capabilities page on 2 January 2027: "Copper clearance from routed board edges: 0.2 mm or more"; its routing tolerance is +-0.2, or +-0.1 as "high precision"). One DRC rule in the project allows 0.20 for these 16 lands only; all other copper keeps 0.30 | CHG-2, L-02 (minor, confirmed) |
| H5 | L3 is FNR4020S220MT, C167838: 22 uH, 4.0 x 4.0 x 2.0, saturation 1.05 A (1.10 typical), 0.455 ohm at most. Land `Inductor_SMD:L_Changjiang_FNR4020S`: two lands 1.1 x 3.7 with 1.9 between, as in the maker's drawing. L3 moved 1.14 to (-6.1, 22.05), C18 moved 0.8 to (-7.6, 18.5) | The old coil (0.52 A saturation) was below the 600 mA limit the driver chip is delivered with. The new one is above the typical limit, so the board no longer depends on a register write at every wake. The limit's upper end is 910 mA; the maker's 1.05 A is above that too. TI lists 22 uH only with the 150 mA setting; the margin to 0.91 A is 15 % at 20 degrees and not stated hot, so firmware rule 21 (burn BUCK_CL = 1b once) stays | M1 (minor, confirmed) |
| H6 | R28 2.2 k (C25879); was 10 k. R26 and R27 stay 10 k | GPIO20 has its pull-up on (45 k typical) while the boot code runs. With 10 k the gate of Q6 stood at 0.60 V; the transistor may open from 0.65 V. With 2.2 k it is 0.15 V | C-2 (minor, confirmed) |
| H7 | New R30, 1 k (C11702), between the button node and the controller. SW1, C16 and R19 stay on net BTN; R30 joins BTN to the new net BTN_PIN at U5 pad 18 (GPIO4). R30 is at (-17.5, -1.5), 4.0 from that pad, with its BTN land on the old button track | The switch has a brass plunger and a steel cover. A spark to it charged C16 and the rest flowed straight into the pin's own clamp. R30 is meant to limit that current | C-3 (minor, confirmed) |
| H8 | R17, R18 5.1 k (C25905); were 4.7 k. The 4.7 k number is gone | One part number less. 5.1 k is on the board already (R5, R6, R12, and now R7). Rise time of the bus about 8 % longer | ruling after the cost studies |
| H9 | D2 BAT54C (C37704): field `JLC_Tier` now says "preferred extended". The maker's number in the parts lists now reads "BAT54C,215", as LCSC and JLC list this part (it read "BAT54C"). No change to the board | JLC lists it so (read in JLC's parts search on 2 January 2027). JLC's pages say such parts carry no loading fee on Economic assembly and pay like all others on Standard | cost study "equals" |

Part numbers: 37 before, 35 now (200 k and 4.7 k left; 2.2 k, 5.1 k, 10 k and 1 k were there already; the coil changed its number).

**Not changed, by ruling:** U3, U4, U5, U6 and every other part; no I2C isolator; ENIG, 1.0 thick, 4 layers; the 47 nF capacitors; D1; U2's part number.

**What else moved because of H1 to H9** (all of it is listed in `reports/rev3_to_rev4.txt`)
- Nets: 4 pins changed, all named above (U2.5, U5.18, R30.1, R30.2). One new net, BTN_PIN.
- Parts: only L3 and C18 moved. R30 is new. The 42 fixed parts (J1, SW1, J2, BT1, RT1, RT2, 36 LEDs) did not move or turn. The silk label "L3" moved with its part.
- Outline: the same, point for point. Drilled holes of parts: the same 21.
- Tracks: 867 of 900 pieces are as in revision 3; 33 went and 38 came, on 9 nets: BTN, BTN_PIN, DRV_BUCK, GND, LED_A01, LED_A36, USB_DN, USB_DP, VBUS. USB_DN runs a new way from the socket down to (-12.2, 17.4) and is the old track from there on; it no longer runs beside USB_DP on that stretch.
- Vias: 519 of 528 as before; 9 went and 8 came (two for USB_DN, one for BTN_PIN, ground vias at C18, beside L3 and at the socket's ground lands).
- Pours: one outline changed, the USB-rail area under U2, cut back from pin 5.

**Tools, revision 4** (my own changes, needed for the above)
- `routing.py` puts the autorouter's paths of revision 3 back before the autorouter runs (`kept_routes.json`, 397 track pieces and 85 vias). A path is left out when it now comes nearer than 0.19 to other copper. 88 of 92 paths stayed; 4 were routed anew. Without this step the autorouter ran over the whole board again and 274 of 900 track pieces came out different.
- `routing.py` now hands the copper to the autorouter in a fixed order. Before, two runs on the same input gave two different boards.
- `setup_project.py` adds the one DRC rule of H4 to the project's rule file. The release script names it as a project-only rule and passes.
- `fixed_geometry.py` allows 0.20 to the edge for the 16 lands of J1 and 0.30 for all else.
- `check_layout.py` has ten new lines: H1 to H9 and the title block. It writes its reports only when it checks the project's own board file.
- `check_jlc_library.py` compares the pad pitch of every two-land part with JLC's library drawing, and reads lands, footprint name and fields from the board file itself. Before, the old coil's land under the new coil passed.
- `check_parts.py` counts "preferred extended" with the extended parts and names it.
- `reports/parts_lookup.txt` was read again from the pages saved on 2 January 2027, because the first reading cut every text at its first comma. Only D2's maker number was wrong by that. All 35 maker numbers in the parts list now equal LCSC's, letter for letter.

## 3. Checks run on the final files

All run on 2 January 2027. After the three checks of revision 4 the whole rebuild of section 1 was run once more, and every line below was run again on that last build, with four exceptions. The two lines on seeded faults and the line on the silicone model were run on the build before it, which has the same nets, parts, tracks and vias; the STEP of the last build has the same 504 solids, box for box and volume for volume. The parts were not looked up a second time: the pages saved that day were read again.

| Check | Result |
|---|---|
| ERC, all severities | 0 |
| Netlist against the generator (445 pins) and against the hand-typed `intent.txt` (474 pins) | 0 differences |
| DRC, all severities, with schematic comparison | 0 errors, 0 warnings, 0 open connections, 0 differences |
| `check_layout.py`: the 15 points of the earlier reviews, H1 to H9 and the title block, measured on the board file | 25 pass, 0 fail |
| of these, H3: least distance of other nets' copper to a cell pad | 0.500 on each of the four layers at each of the three pads |
| of these, H4: lands of J1 to the edge; all other copper to the edge | 0.200; 0.349 |
| `check_jlc_library.py`: all 152 parts against JLC's library drawings | 0 faults. L3: turn +0, centre 0.00 off, pad pitch 3.00 on the board and 3.00 in the library |
| Release script | 44 pass, 0 fail, 3 for a person to look at (README section 3), the same three as in revision 3 |
| Gerbers read back: outline, 548 holes, sizes, edge | pass |
| Revision 3 against revision 4: nets, parts, lands, outline, holes, tracks, vias, pours | only what section 2 lists; `reports/rev3_to_rev4.txt` |
| `reports/fixed_positions.csv` and `reports/outline.csv` against revision 3's | the same, byte for byte |
| Socket, switch, motor pads, 36 LEDs against the CAD model's places | equal, 39 of 39 |
| Heights | tallest U5 2.40, J1 2.36, L3 2.00; limit 2.7 |
| STEP against `placement.json` | 504 solids, all inside their part's box |
| PCBWay files against the board | same parts, places and turns |
| Released gerbers, drill files and drill maps against a fresh export of the board file | same, 16 of 16 files (date lines left out); the zip holds the same 13 files as `fab/gerbers`, byte for byte |
| The whole rebuild run three times | the same tracks, vias, parts, pour outlines and silk each time. The filled copper differs a little from run to run, in one place only: where the three motor areas beside U6 meet on the top, their borders lie up to 0.05 apart between two runs (0.04 mm2 in all). The gap between the areas keeps the rule. The order files are all from the last run |
| All 35 part numbers looked up again on lcsc.com and in JLC's parts search | all found, all in JLC stock; maker's number and tier as in the parts list (`reports/parts_lookup.txt`) |
| Three new faults seeded in scratch copies: U2 pin 5 back on the USB rail (once in the board, once in the schematic); a track 0.30 from a cell pad; the old coil's land under the new coil | all caught. Pin 5: `check_layout.py` H2, DRC's schematic comparison, and `intent.txt` for the schematic. Track: H3 and DRC (pad clearance 0.5, actual 0.3). Land: H5, DRC (footprint differs from the symbol's) and `check_jlc_library.py` (pitch 2.30 against 3.00) |
| The nine faults of revision 3 seeded again: cut track, moved LED, short, copper under the aerial, wrong value, via at a pad, switching track below, middle wire past `-`, wrong socket centre | all caught. The unchanged copy gave 0 findings in every check |
| Board STEP in the ABS lid: board and its 503 part solids against every piece of `cad/r5_abs/out/assembly` near them (A12, A14, A15, motor wires) | 0 overlap, 930 pairs of solids looked at. Over L3 the top plate A14 is 1.20 above the coil's top |
| Board in the silicone model `cad/r5` (built in a scratch folder, `check.py` run on it) | 0 overlap of the board's parts with upper body, top cap, glow seal, heat pad and wires; the cells are 2.0 away. `check.py` prints the same seven lines as with revision 3's files (screws in their threads, motor parts, socket legs in the plate). Over L3 the glow seal is 1.00 above the coil's top, the top cap 1.80. The model needs two small changes first: section 4 |

Results: `reports/`. Not done: simulation, an upload to either board house, JLC's quote. Not repeated: the free room under each cell hole (the holes did not move). The library fit assumes that JLC places by its library's zero angle and origin. The release script's own edge test is a box test and reads 0.403; the exact figures are the two of `check_layout.py` above.

## 4. For the CAD model

Seen from above, y to the back. KiCad: x = 100 + x, y = 100 - y.

**Changed in revision 4**

| Item | Revision 3 | Revision 4 |
|---|---|---|
| L3, coil of the driver's own supply | 3.0 x 3.0 x 1.5 at (-7.1, 22.6) | **4.0 x 4.0 x 2.0 at (-6.1, 22.05)**; footprint name `L_Changjiang_FNR4020S` |
| C18 | (-7.6, 19.3) | (-7.6, 18.5) |
| R30 | not there | 0402, 1.0 x 0.5 x 0.35, at (-17.5, -1.5) |
| Fitted parts; solids in the STEP | 151; 503 | 152; 504 |

**Not changed:** outline, notch, socket body and mouth, switch, 36 LEDs, motor pads, cell holes, temperature sensors and their copper, board thickness, tallest part (U5, 2.40). The socket's 16 lands moved 0.10 on the board; the socket itself did not.

**ABS version (`cad/r5_abs`):** no change needed for the board. `out/assembly` still holds the board pieces of revision 3; run `integrate.py build` again to take the new STEP in.

**Silicone version (`cad/r5`):** `model.py` stops with the revision 4 files until two lines are changed. I did not change them (not my folder); I made both changes in memory for the check in section 3.
1. `board20.py`, table `OWN`: add a drawing for the new footprint, for example `"L_Changjiang_FNR4020S": lambda: B.chip2(4.0, 4.0, 2.0, B.IND_GREY, 0.8)`. Without it: `KeyError 'L_Changjiang_FNR4020S'`.
2. `model.py`, `board()`: `n == 151` must read `n == 152`.

The list of CAD work in revision 3's notes (USB cover and seal, tool slot wall, peg relief, real board in the model) is not repeated here. The commit "R5 model: real circuit board, USB cover on the real socket, room for the cell wires" says it was done; I did not check it. The note on more even LED angles stands as it was: not tried, needs `fixed_geometry.py` and A14 together.

## 5. Before ordering

README section 3. Stock on 2 January 2027 (LCSC / JLC, from `reports/parts_lookup.txt`): MCF8316A1 1,109 / 1,116; BQ25887 2,956 / 2,992; ESP32-C3-MINI-1-H4X 1,767 / 2,795; TPS62162 4,707 / 4,642; the new coil C167838 11,620 / 11,622; 47 nF C307339 22,550 / 25,075. All 35 numbers were read on lcsc.com and in JLC's own parts search (tier and stock) on that day.

New for the order, from the review:
- The lands of J1 are 0.20 from the routed end of the notch. JLC's file check may remark on it. The notch must not be made deeper or wider: the order remark in README section 2 asks for the depth as drawn, "+0 / -0.10". The review's own wording, "+0.10 / -0", fits the fit of the socket but would leave only 0.10 at the lands. JLC may decline the tolerance; at its normal +-0.2 a notch cut too deep reaches the copper (first-board item 13).
- The review found that JLC's Economic assembly does not take this board (1.0 thick with ENIG); Standard does (L-01). See README.
- In JLC's placement preview look at L3 too: it is a new library part (no polarity; centre and turn fitted at 0.00 and +0).

## 6. First board

Expected values are calculated, not measured.

1. Off current, with the driver asleep: 60 to 75 uA expected (`DESIGN.md` section 5; the datasheets' typical figures add up to 51). Measure the middle wire as well as the total (CHG-3). When hot, D2's leakage adds 4 to 30 uA.
2. "USB present" (H1, H2): with USB out and the controller awake, USB rail and pin 19 should read near 0 V. With the board at 60 to 70 degrees the pin should stay below 0.4 V. With USB in: 3.31 V at 5.0 V, 3.48 V at 5.25 V, 3.64 V at 5.5 V. The pin's limit is the 3.3 V rail plus 0.3 V, so 3.5 to 3.7 V: at 5.5 V the pin is 0.04 V over at a nominal rail. Measure the pin with the highest-voltage charger at hand.
3. USB data with U2's pin 5 open: the computer must still see the controller. The clamp action itself cannot be tested without an ESD gun.
4. Protector, with a lab supply and two equal resistors in place of the cells (C8): raise one half above 4.28 V; PROT_OC should go to board GND and Q3 and Q7 should stay open. Then: state of U1 after soldering `-`, `MID`, `+`; does the charger wake it (CHG-7)? If not, `WAKE` to `GND`. Current in the middle wire with Q2 held off, and with Q3 off: 0 expected.
5. Charger: address 0x6A expected; if it does not answer, try 0x6B once and note it. Overshoot at its switching pin with a short ground spring at 0.5 A (CHG-8; the pin is rated 13 V).
6. Driver's own supply with the new L3: ripple on C18, and that it starts with the chip as delivered. Which value BUCK_PS_DIS is delivered with (`DESIGN.md` rule 21).
7. I2C with the driver asleep or without cells (motor finding U1, C-8): levels on SDA and SCL with the 5.1 k pull-ups, and the current through them into the sleeping chip.
8. Reading the charger over I2C while the motor turns: does the motor stop (motor finding U2)?
9. Motor at Low to High: smooth running with this low-inductance motor (motor finding U3). Fit of U6 on its pads. Heat of U6 and of the cells at High for 20 minutes; the review expects 0.5 to 0.8 W in the driver, not 0.3 to 0.5.
10. Real cell temperature against RT2: is it 2 K?
11. Light group 3 during start-up (H6): dark; gate of Q6 about 0.15 V. Brightness through the silicone at the 40 % cap (C-7).
12. Button through R30 (H7): a press should read below 0.1 V at the pin; wake from deep sleep works.
13. Socket J1 after assembly: lies flat, not nose-down (the verifier's finding on tipping); leads wetted on their lands; rear pegs filled (L-07); copper of the lands not cut by the router (H4).
14. The turn of the 13 turned parts and the centres of J1 and U5 in JLC's placement preview (L-04).

UNCONFIRMED until then: all of the above, and the radio range.
