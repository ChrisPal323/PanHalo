# Head board M-E01: the r4 parts list and the white board (round r4, 30 November 2026)

What this page is: the one change made to the head board for round r4, line by line, with the reason and how each line
was checked. Rulings behind it: brief `proto/PROTO_BRIEF.md` 10.31 item 7 (white solder mask), 10.35 item 2 (all
eighteen LEDs white), 10.35 item 5 (the switch's grade).

**Nothing of the released board changes.** No copper, no outline, no hole. The released files in `fab/` (gerbers,
placement file `*_cpl_jlc.csv`, parts lists `*_bom_jlc.csv` and `*_bom_full.csv`, the KiCad files) are not edited.
The r4 parts list is a new file beside them:

| File | What it is | Use it? |
|---|---|---|
| `fab/P1_M-E01_head-board_bom_jlc_r4.csv` | **r4 parts list**: 18 white LEDs, 18 resistors of 33 ohm. 38 lines, 121 parts | **Yes: upload this one** |
| `fab/P1_M-E01_head-board_bom_jlc.csv` | released parts list: 12 white, 3 amber, 3 red LEDs. 41 lines, 121 parts | The alternative with amber and red |
| `fab/P1_M-E01_head-board_cpl_jlc.csv` | placement file (where each part goes) | Yes, unchanged, for both lists |
| `fab/P1_M-E01_head-board_gerbers.zip` | the board | Yes, unchanged |

## 1. What changed, line by line

The r4 file is the released file with three lines removed and two lines widened. Every other line is byte for byte the
same (same order, same Windows line ends as the released file).

| # | Released line | r4 line | Why |
|---|---|---|---|
| 1 | `WHITE, D1,D3,D4,D6,D7,D9,D10,D12,D13,D15,D16,D18, LED_0603_1608Metric, C2290` (12 LEDs) | `WHITE, D1 to D18 (all 18), LED_0603_1608Metric, C2290` | The six amber and red positions take the white LED (10.35 item 2) |
| 2 | `AMBER, D2,D8,D14, LED_0603_1608Metric, C72038` | removed | No other part uses C72038 |
| 3 | `RED, D5,D11,D17, LED_0603_1608Metric, C2286` | removed | No other part uses C2286 |
| 4 | `33, R101,R103,R104,R106,R107,R109,R110,R112,R113,R115,R116,R118, R_0603_1608Metric, C23140` (12) | `33, R101 to R118 (all 18), R_0603_1608Metric, C23140` | The six ballast resistors of those LEDs take the white value, 33 ohm |
| 5 | `68, R102,R105,R108,R111,R114,R117, R_0603_1608Metric, C27592` | removed | No other part uses C27592 |

Per part, 12 references move:

| LED | was | now | its ballast | was | now | AW9523B port (pin) |
|---|---|---|---|---|---|---|
| D2 (right) | amber, Everlight 19-217/Y5C, C72038 | white, KENTO KT-0603W, C2290 | R102 | 68 ohm, C27592 | 33 ohm, C23140 | P0_7 (13) |
| D5 (right) | red, KENTO KT-0603R, C2286 | white, C2290 | R105 | 68 ohm | 33 ohm | P1_6 (16) |
| D8 (left) | amber, C72038 | white, C2290 | R108 | 68 ohm | 33 ohm | P0_5 (11) |
| D11 (left) | red, C2286 | white, C2290 | R111 | 68 ohm | 33 ohm | P1_2 (3) |
| D14 (front) | amber, C72038 | white, C2290 | R114 | 68 ohm | 33 ohm | P0_3 (8) |
| D17 (front) | red, C2286 | white, C2290 | R117 | 68 ohm | 33 ohm | P1_0 (1) |

**No new part number.** C2290 and C23140 are already on the released list. The list loses three part numbers
(C72038, C2286, C27592); all three were basic parts, so the assembler's set-up fees do not change (basic parts carry
no loading fee, as remembered: UNCONFIRMED). Parts placed: 121, as before. Extended part numbers: unchanged.

## 2. How it was checked (on the board's own files, 30 November)

1. **Which positions.** `reports/led_table.csv`, column colour: A at D2, D8, D14; R at D5, D11, D17; W at the other
   twelve. Its ballast column: R102, R108, R114, R105, R111, R117. The 12 references that differ between the two lists
   (script comparison of the two files) are exactly these 12, and no other reference differs.
2. **Same footprint.** Released parts list and full list: all 18 LEDs are `LED_SMD:LED_0603_1608Metric`, all 18
   ballasts `Resistor_SMD:R_0603_1608Metric`. In the board file `P1_M-E01_head-board.kicad_pcb` the pads of D2, D5,
   D8, D11, D14, D17 are identical to D1's (two pads 0.875 x 0.95 mm at x -0.7875 / +0.7875), and the pads of R102 to
   R117 identical to R101's (0.8 x 0.95 at x -0.825 / +0.825).
3. **Same wiring.** Netlist `P1_M-E01_head-board.net`: for all 18 LEDs pin 2 (anode) is on +3V3, pin 1 (cathode) goes
   to its own ballast, and the ballast's other end goes to one AW9523B port. The six changed LEDs each have a port of
   their own (table above); the white ports P0_0, P0_1, P0_2 each carry four LEDs.
4. **Placement file still fits.** The r4 list holds the same 121 references as the placement file (script check:
   equal sets). The full list's `JLC_Rotation` column is empty for all three LED parts, so no LED got a rotation
   correction: the six changed positions are now placed by the same rule as their twelve white neighbours. D14 and
   D16 are turned 180 degrees on purpose (DESIGN.md C-9); that does not change.
5. **Nothing else uses the removed numbers.** C72038, C2286 and C27592 appear on no other line of the released list.

## 3. Forward voltage and current: is there headroom? (Partly UNCONFIRMED)

Figures used: DESIGN.md section H and `head_calcs.out` item 7 (AW9523B range "1/2": 18.5 mA full scale per port,
datasheet recalled; white LED forward voltage 2.75 V (est.) at 2.5 mA; 33 ohm; headroom 0.47 V), README check 5
(3.3 V rail 3.30 +-0.07 V), research R8 3.6 (KT-0603W: 2.6 to 3.1 V forward, 360 mcd at 5 mA).

- **Each changed position is now electrically the same as one white branch:** one KT-0603W with 33 ohm into a port.
  At 2.5 mA it has the same headroom as the twelve white positions the design already accepted: 3.30 - 2.75 - 0.08 =
  **0.47 V (est.)** left across the port. The change adds no new electrical condition.
- **Total current does not change:** DESIGN.md runs amber and red at 2.5 mA too, so all 18 on at 2.5 mA is still
  45 mA; with the 5 s boost of 10.31 item 8 (5 mA per LED) it is 90 mA, as already ruled.
- **Not confirmed:** the AW9523B's lowest port voltage at which it still holds its current (not in the design files),
  and the KT-0603W's highest forward voltage at 2.5 and 5 mA. With R8's highest figure (3.1 V) and the rail at its low
  end (3.23 V): 3.23 - 3.10 - 0.165 = **-0.04 V at 5 mA (below zero: that LED cannot reach 5 mA)**, and
  3.23 - 3.10 - 0.083 = about 0.05 V at 2.5 mA. What happens then: that LED gets less current and is dimmer than its
  neighbours; nothing is damaged. This was already true of the twelve white LEDs before r4. **UNCONFIRMED; on the
  "check before you pay" list below.** (Corrected by the independent check, `R4_PARTS_LIST_CHECK.md`: it said "about
  0 V at 5 mA".)
- **For the firmware:** the white port of a segment carries four LEDs, so 5 mA per LED is 20 mA on that port, more
  than the 18.5 mA full scale of the range "1/2" in `head_calcs.out`. Use the range "3/4" (about 27.8 mA full scale,
  datasheet recalled: UNCONFIRMED) and set each port with its 256 dimming steps.

## 4. The switch SW1: not changed

**2.5 N grade: part number UNCONFIRMED, not changed.** SW1 stays XKB TS-1187A-B-A-B, LCSC C318884 (160 gf, about
1.6 N), as released. Where I looked: the board's files (parts lists, DESIGN.md, `make_schematic.py`) name only
C318884. Research R8 section 3.5 gives no other grade of the TS-1187A. (Added by the independent check: R8's search log,
`proto/research/R8_search_log.txt` line 73, names three sibling numbers of the same family, LCSC C528026
TS-1187A-B-B-B, C480267 TS-1187A-C-A-B and C528025 TS-1187A-C-HB, with no force, height or JLC stock recorded. None is
known to be the 2.5 N grade, so SW1 stays; whether TS-1187A-B-B-B is a stiffer grade on the same 5.1 x 5.1 x 1.5 mm
body is UNCONFIRMED and is a question for the lead, `R4_PARTS_LIST_CHECK.md` section 4.) Its stiffer alternate, Alps SKQGADE010 (260 gf,
about 2.55 N), is a different switch on a different footprint (KiCad `SW_SPST_SKQG_WithStem`, 5.2 x 5.2 mm body) with
no LCSC listing (R8: "JLCPCB's parts sourcing"), so it cannot go into this parts list without a layout change. Brief
10.35 item 5 then applies: the 1.6 N grade stays and the button clicks at about 2 N; the fallback on record is the hard
button on a three-arm flexure.

## 5. The colour: white solder mask, black print

Brief 10.31 item 7. The head board is ordered with **white solder mask and black silkscreen**. It is an option on
JLCPCB's order page, not a change of any file: the gerbers are the released ones. Reason: the board's top face becomes
the white floor of the light chamber (the light tray needs no floor; the lit segments come out more even, about 2.0 to
1 instead of 2.5 to 1, est.). Changed: the order sheet (`../SIMPLIFIED_BUILD.md` section 6 and its copy in
`proto/order/JLCPCB/`) and this board's `README.md` section 2B. The strip of the board's underside that shows as two
hairlines beside the USB socket is blackened with a permanent marker at assembly (10.31 item 7).

**If JLCPCB's engineering review reports solder-mask bridges it cannot hold in white** (the thin mask strips between
the fine-pitch pads, for example under U4's 0.5 mm-pitch pins): accept its default openings. Do not ask for new files.
Extra cost or lead time for white on a 4-layer board: UNCONFIRMED (check the price on the order page).

## 6. For the firmware job: ports and first light patterns

**Port map after the change** (DESIGN.md section H port table, net names unchanged in the board files; checked against
the netlist). Each white segment is lit by three ports:

| Segment (LEDs) | Port 1: four LEDs | Port 2: one LED | Port 3: one LED |
|---|---|---|---|
| Front F (D13-D18, 270 deg) | P0_0 (pin 5), net LED_W_F: D13, D15, D16, D18 | P0_3 (pin 8), net LED_A_F: D14 | P1_0 (pin 1), net LED_R_F: D17 |
| Right R (D1-D6, 0 deg) | P0_1 (pin 6), net LED_W_R: D1, D3, D4, D6 | P0_7 (pin 13), net LED_A_R: D2 | P1_6 (pin 16), net LED_R_R: D5 |
| Left L (D7-D12, 180 deg) | P0_2 (pin 7), net LED_W_L: D7, D9, D10, D12 | P0_5 (pin 11), net LED_A_L: D8 | P1_2 (pin 3), net LED_R_L: D11 |

Currents (first values, 10.31 item 8): steady **2.5 mA per LED**: port 1 at 10 mA, ports 2 and 3 at 2.5 mA each (one
segment 15 mA). For 5 s after a button press **5 mA per LED**: 20 mA, 5 mA, 5 mA (one segment 30 mA). Always set the
three ports of a segment together. The single-LED ports hold their current exactly; the four LEDs on port 1 share
theirs by their forward voltages. If the two single LEDs look brighter or dimmer than the four, trim ports 2 and 3 by
a few dimming steps on the first board. The other ports stay as `../SIMPLIFIED_BUILD.md` section 8 says (P0_6 charge
input, P1_3 switched 3.3 V, P1_5 input limit, P1_4 output low; spare P0_4, P1_1, P1_7).

**Light patterns with white only** (brief 10.35 item 2; the timings are first values (est.), to be tuned on the first
board):

| State | Pattern |
|---|---|
| Low / Medium / High | one / two / three segments steady: front, then right, then left |
| Charging (USB in) | the segments fill one after the other: front, front + right, all three, each step 0.7 s, then all off 0.7 s, repeat. Full: all three steady at 2.5 mA |
| Battery low | the front segment blinks twice (0.2 s off, 0.2 s on, twice) every 4 s, over whatever else is lit |
| Change filter | all three pulse slowly (2 s per pulse, dark to 2.5 mA and back) for 10 s after switching on |
| Fault | all three blink fast (4 times a second), nothing else lit |

Other firmware rules on record stay (0.6 s hold to start, 2 s hold to stop, 45 min auto-off, filter hours weighted by
speed).

## 7. Check before you pay (head board)

1. **White solder mask** (and black silkscreen) chosen on the head board's order form (10.31 item 7).
2. **Upload `P1_M-E01_head-board_bom_jlc_r4.csv`**, not the released list. After matching, JLCPCB's parts page shows
   18 x C2290 (KENTO KT-0603W) and 18 x C23140 (33 ohm), and no C72038, C2286 or C27592.
3. Stock of C2290 and C23140 on jlcpcb.com/parts: at least 36 each for two boards, plus the assembler's spares. Both
   numbers are UNCONFIRMED (never opened from here).
4. **LED headroom (UNCONFIRMED):** read in the AW9523B datasheet the lowest port voltage in LED mode, and in the
   KT-0603W datasheet the highest forward voltage at 5 mA. It passes if 3.23 V - (highest forward voltage) - 0.17 V is
   at least that port voltage. If it fails: run the 5 s boost at a lower current (firmware only, no part change).
5. If the assembler's review cannot hold white mask bridges: accept its default openings (section 5).
6. Optional, if the order page lets you add a note: ask for the 18 white LEDs from one reel (evenness; UNCONFIRMED
   that JLCPCB will do it).

## 8. Things to know

- `make_schematic.py`, the schematic and the board file still carry the released values (amber, red, 68 ohm), on
  purpose: the released files are not touched. If the release script is ever run again, it rewrites only the released
  `*_bom_jlc.csv`; the r4 list must then be made again the same way (section 1) and checked (section 2).
- The net names LED_A_* and LED_R_* stay in the board files; they are now white LEDs.
- The released list with amber and red stays in `fab/` and in `proto/order/JLCPCB/head_board/` as the alternative.
- The board model (`proto/cad/p1/board_models.py`) reads the r4 list when it is present: white board, 18 white LEDs.
- Independent check of this list (script, 18 rows, and the order sheets): `R4_PARTS_LIST_CHECK.md`, script
  `tools/check_r4_parts_list.py`.
