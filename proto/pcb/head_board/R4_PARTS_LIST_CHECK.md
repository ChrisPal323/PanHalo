# Head board M-E01: independent check of the r4 parts list (round r4, 30 November 2026)

What this page is: a second engineer's check of the head board's r4 parts list
`fab/P1_M-E01_head-board_bom_jlc_r4.csv` (all 18 LEDs white, brief 10.35 item 2), its change note
`R4_PARTS_LIST_CHANGE.md`, the order sheets and the board model. The list was checked as if the boards were being paid
for: every line against the board's own files, by script where a script can do it.

**Verdict: the r4 parts list is right. Upload it.** Its 121 references are the 121 of the placement file, each once.
Only the 12 intended references moved (D2, D5, D8, D11, D14, D17 to the white LED C2290; R102, R105, R108, R111, R114,
R117 to 33 ohm C23140). Every other line is byte for byte the released line. No released file was changed. Two things
were wrong around it and are corrected (section 3): the founder's order guide still said black mask and the released
list, and one headroom figure in the change note was rounded the wrong way.

## 1. The checks

Script: `tools/check_r4_parts_list.py` (reads only the board's files and git; writes nothing).
Its output: `reports/r4_parts_list_check.txt` (18 rows, 0 FAILED). The rows P1 to P18 below are that output.

| # | Check | Result | Evidence (how it was checked) |
|---|---|---|---|
| 1a | Same header, 4 fields on every line, Windows line ends | PASS (P1) | script; released 41 lines, r4 38 lines (without the header) |
| 1b | No reference appears twice | PASS (P2) | script; 121 references in each list, no duplicate |
| 1c | Every released reference is in the r4 list exactly once | PASS (P3) | script; none missing, none new; the change note drops none |
| 1d | r4 references = placement-file references | PASS (P4) | script; 121 = 121, same set |
| 1e | Quantities | PASS (P5) | The JLC lists have no quantity column (JLCPCB counts the references on each line). Full list: Qty = number of references on all 57 lines. r4: C2290 x 18, C23140 x 18, 121 in all |
| 1f | Only the six LEDs and their six ballasts moved; SW1 not | PASS (P6) | script compares (comment, footprint, LCSC) of every reference: exactly the 12 moved; SW1 stays USER BUTTON C318884 |
| 1g | Every other line byte for byte the released one, same order | PASS (P7) | 36 lines equal; 2 lines widened (WHITE, 33); 3 lines removed (C72038, C2286, C27592) |
| 1h | No new part number | PASS (P8) | both target lines are released lines: C2290 = KT-0603W KENTO, C23140 = 0603WAF330JT5E UNI-ROYAL (full list) |
| 1i | Counts as written: lines 41 to 38, part numbers 40 to 37, extended 16 to 16 | PASS (P16) | script; C2765055 sits on two lines (J2, J3), so 41 lines are 40 part numbers. The three removed numbers are "basic" in the full list (tier itself UNCONFIRMED, never opened on jlcpcb.com) |
| 2a | Footprint of each moved reference = footprint of the line it moved to | PASS (P9) | board file `P1_M-E01_head-board.kicad_pcb`, full list and released line all give `LED_0603_1608Metric` (6 LEDs) and `R_0603_1608Metric` (6 resistors), equal to the r4 lines. The placement file has no footprint column, so the board file stands in for it |
| 2b | Pads identical to an unchanged part of the same line | PASS (P10) | board file: all 6 LEDs have D1's pads (2 x 0.875 x 0.95 mm at x -0.7875 / +0.7875); all 6 resistors R101's (2 x 0.80 x 0.95 at x -0.825 / +0.825) |
| 2c | Wiring | PASS (P11 + netlist) | board file pads and `P1_M-E01_head-board.net` agree: every LED's pad 2 on +3V3, pad 1 only to its own ballast, ballast to one U4 port (D2 pin 13, D5 pin 16, D8 pin 11, D11 pin 3, D14 pin 8, D17 pin 1; the white ports pins 5, 6, 7 carry 4 LEDs each) |
| 2d | Placement rows of the moved parts = their place and turn in the board file | PASS (P12) | script, with the board's auxiliary origin (12.7, 87.3) and y flipped; e.g. D14 (24.363, 3.598, 159 deg), turned 180 on purpose (DESIGN.md C-9) |
| 2e | No rotation correction on any LED or ballast line | PASS (P13) | full list column JLC_Rotation empty for C2290, C72038, C2286, C23140, C27592: the six new white positions are placed by the same rule as the twelve white ones already were |
| 2f | No released file changed | PASS (P17, P18) | `git log 15ff3c4..HEAD` on the 14 released paths (both JLC lists, full list, placement file, gerber zip and folder, board STEP, KiCad board, schematic, project, netlist, and the order-folder copies): no commit; nothing uncommitted. Gerber zip SHA-256 1d2fc440... = the value in SIMPLIFIED_BUILD.md section 7. The 5 files in `order/JLCPCB/head_board/` are byte-identical to `fab/` |
| 3 | LED current and headroom recomputed | PASS, one figure corrected | section 2 below |
| 4 | The six are the amber and red positions | PASS (P14) | `reports/led_table.csv` colour A: D2, D8, D14; R: D5, D11, D17; their ballast column R102, R108, R114, R105, R111, R117 = the released AMBER and RED lines and the 68 ohm line. The board file still says AMBER / RED / 68 for them (released, on purpose) |
| 5a | Order sheet names the r4 list, white mask, black print | PASS | `pcb/SIMPLIFIED_BUILD.md` section 6 step 1 and its copy `order/JLCPCB/SIMPLIFIED_BUILD.md` (identical, `diff`): BOM `..._bom_jlc_r4.csv`, "white solder mask, black silkscreen", "upload one list, never both"; before-you-pay lines for white mask and LED headroom |
| 5b | Order sheet still says which parts are not placed | PASS (P15) | section 2b names 18 head-board parts; the script finds the same 18 with JLC_Assemble = no in the full list (BZ1, C17, C25-C28, D21, F1, J1, Q9, R29, R47-R50, RT1, U6, U7), none in the r4 list or the placement file. Section 6 step 3: "no part on the pads of the parts left out" |
| 5c | The founder's order guide | **FAIL, corrected** | `order/ORDER_GUIDE.md` section 1 row M-E01 and section 2 still said "black mask" and `..._bom_jlc.csv` (the released list). Corrected: section 3 |
| 6a | Head board model white, all 18 LEDs white | PASS | built `boards.head_board()` in `proto/cad/p1` (8 s): board body colour (0.93, 0.91, 0.86) = MASK_WHITE with 74 gold pad inlays; all 18 LEDs from the r4 list (value WHITE, C2290), each body LED_BODY, two tin ends, lens LENS_WHITE (0.98, 0.96, 0.80); no amber or red lens anywhere; all part pieces valid. `r4_checks_boards.py --quick`: 209 rows 0 FAILED, BRD-30-E1 white, BRD-32-E1 0 wrong / 18 white, BRD-30-E2 fan green |
| 6b | Coloured STEP reads back valid | PASS | `proto/pcb/for_cad/P1_M-E01_head-board_r4.step` read with the XCAF reader: 530 solids, 0 invalid, 122 named parts ("E1 board white mask ENIG" + 121); board solid (0.93, 0.91, 0.86); "E1-D1 WHITE" to "E1-D18 WHITE" each with lens (0.98, 0.96, 0.80); no solid in black-mask, amber or red colour |
| 6c | Picture | PASS | `proto/cad/p1/review/r4_png/boards_r4_head_top_white.png` looked at: white board, 18 pale LEDs, gold pads |

## 2. LED current and headroom, recomputed

Figures from `DESIGN.md` section H and `head_calcs.out` item 7: 2.5 mA per LED steady (all 18, amber and red too),
33 ohm ballast for white, white forward voltage 2.75 V (est.); rail 3.30 +-0.07 V (`README.md` check 5);
KT-0603W 2.6 to 3.1 V (research R8 3.6; the current at which this range is given is UNCONFIRMED). Brief 10.31 item 8:
5 mA per LED for 5 s after a press.

| Case | Calculation | Result | Change note |
|---|---|---|---|
| Drop across 33 ohm | 33 x 2.5 mA; 33 x 5 mA | 0.083 V; 0.165 V | 0.08; 0.17 (same) |
| Headroom, nominal, 2.5 mA | 3.30 - 2.75 - 0.083 | 0.47 V (est.) | 0.47 V (same) |
| Headroom, nominal, 5 mA (forward voltage held at 2.75) | 3.30 - 2.75 - 0.165 | 0.39 V (est.; less in fact, the forward voltage rises with current) | not given |
| Worst, 2.5 mA | 3.23 - 3.10 - 0.083 | 0.05 V | 0.05 V (same) |
| Worst, 5 mA | 3.23 - 3.10 - 0.165 | **-0.04 V**: below zero, that LED cannot reach 5 mA (dimmer, no damage) | said "about 0 V": **corrected** |
| All 18 on | 18 x 2.5 mA; 18 x 5 mA | 45 mA; 90 mA | 45; 90 (same) |
| One segment | 6 x 2.5; 6 x 5 | 15 mA; 30 mA | same |
| Four-LED port at 5 mA | 4 x 5 mA | 20 mA, over the 18.5 mA full scale of range "1/2" (datasheet recalled) | same; note says use range "3/4" (27.75 mA, UNCONFIRMED) |
| Ballast heat at 5 mA | 33 x 0.005^2 | 0.8 mW | - |

What changes for the six positions: before, an amber or red LED (about 2 V, est.) with 68 ohm had about 1.1 V of
headroom (est.); now they are electrically the same as the twelve white branches the design already accepted. No new
kind of condition; the worst case above already applied to the twelve.

One more fact for the evenness tuning (est., not in the change note): the four LEDs on one white port share its current
through their 33 ohm ballasts. A 30 mV forward-voltage difference between two LEDs of one reel (est.) moves about
30 mV / (33 + about 30 ohm of the LED itself, est.) = 0.5 mA between them at 2.5 mA, so up to about +-10 % in
brightness inside a group of four. The single-LED ports hold their current exactly. This is small next to the 1.5 to 2
to 1 of the chamber; the note's advice (trim the single-LED ports by a few dimming steps on the first board) covers it.

## 3. What I corrected

1. **`order/ORDER_GUIDE.md`** (the founder's order guide; it copies the board checklist and contradicted the order
   sheet):
   - "What is in the tree", row `JLCPCB/head_board/`: names the r4 list to upload and the released one as the
     alternative; 4 files -> 5 files.
   - Section 1, row M-E01: colour "black mask" -> "white mask, black print"; files "bom_jlc" -> "bom_jlc_r4".
   - Section 2, before you pay, item 2: "both `*_bom_jlc.csv`" (which does not match the r4 file's name) -> the two
     lists that are uploaded, by name. Added under item 3 the LED headroom check, and a new item 4: white mask chosen
     and the r4 list uploaded.
   - Head board form, step 2: "solder mask black" -> "solder mask white, silkscreen black" with the fallback for
     mask strips. Step 4: the BOM is `..._bom_jlc_r4.csv` (38 lines, 121 parts), released list as the alternative,
     "upload one list, never both", and what the parts page must show.
   - Fan board form: "the same, with ..." could be read as "white mask too": added "solder mask green (JLC's
     default; the white mask is for the head board only)" (brief 10.20 item 1; the model's fan board is green).
2. **`R4_PARTS_LIST_CHANGE.md`**:
   - Section 3: "3.23 - 3.10 - 0.17 = about 0 V at 5 mA" -> "3.23 - 3.10 - 0.165 = -0.04 V at 5 mA (below zero:
     that LED cannot reach 5 mA)"; 0.05 V at 2.5 mA kept.
   - Section 4: added that R8's search log (line 73) names three sibling switches with LCSC numbers (C528026
     TS-1187A-B-B-B, C480267 TS-1187A-C-A-B, C528025 TS-1187A-C-HB), with no force, height or stock recorded. SW1 is
     not changed.
   - Section 8: a pointer to this check.
3. **Not changed:** the r4 parts list (correct as it is), its copy in `order/JLCPCB/head_board/`, the order sheet
   `SIMPLIFIED_BUILD.md` (both copies correct), and every released file.

## 4. For the lead

1. **SW1, 2.5 N grade (brief 10.35 item 5).** The change note's "no part number found" missed R8's search log, which
   names TS-1187A-B-B-B (LCSC C528026) beside the fitted TS-1187A-B-A-B. Whether it is a stiffer grade on the same
   5.1 x 5.1 x 1.5 mm body and footprint is UNCONFIRMED (no force or height in the repository; no web search allowed).
   To rule: keep the 1.6 N switch (as now), or have the founder open C528026 on jlcpcb.com before paying and, if it
   shows 250 to 260 gf, 1.5 mm high, the TS-1187A footprint and stock, change the SW1 line to it (one line; probably an
   extended part, about USD 3 of loading fee, est.). The r4 list keeps C318884 until then.
2. **Left for others (not my files, not changed):** `proto/cad/p1/out/r4_checks_boards.txt` and `.json` in git are
   from 18:39 and still show BRD-30-E1 black and BRD-32-E1 "12 white, 3 amber, 3 red": a full re-run at integration
   rewrites them (my quick run was not kept). `part_style.py` still maps M-E01 to PCB_BLACK; the assembly STEP is not
   affected (it takes each board's sub-shape colours), but picture scripts that colour by part number would show a
   black head board. The head board README's cost table says "22 extended part numbers" where the order sheet counts
   16 (older than r4). The items the list's author named stay open: PARTS_PUCK.md / INTERFACES.md "black mask",
   guide/ASSEMBLY.md light states, REVIEW.md port and mask lines.

## 5. Check on JLCPCB's order page before paying (head board)

1. **PCB colour: White.** Silkscreen shows Black. The price shown changes with the colour; note it (extra cost
   UNCONFIRMED).
2. **The BOM file name** shown on the assembly page is `P1_M-E01_head-board_bom_jlc_r4.csv`, not `..._bom_jlc.csv`.
   The CPL is `P1_M-E01_head-board_cpl_jlc.csv`.
3. **Matched parts:** 37 part numbers, 121 parts per board, nothing "unmatched". C2290 (KENTO KT-0603W, white 0603 LED)
   at 18 per board; C23140 (UNI-ROYAL 0603WAF330JT5E, 33 ohm 0603) at 18 per board. **No C72038, C2286 or C27592.**
   SW1 is C318884 (TS-1187A-B-A-B).
4. **Stock:** C2290 and C23140 each at least 36 for two boards plus the assembler's spares (stock UNCONFIRMED).
5. **Placement preview:** every LED's cathode mark on pad 1, the pad whose track runs to its resistor. D14 and D16
   sit turned 180 degrees against their neighbours on purpose (DESIGN.md C-9). No part on the pads of the 18 parts
   left out (SIMPLIFIED_BUILD.md 2b).
6. The datasheet check of the LED headroom (`R4_PARTS_LIST_CHANGE.md` section 7 item 4) is done.

## 6. How to repeat this check

    python3 proto/pcb/head_board/tools/check_r4_parts_list.py --out proto/pcb/head_board/reports/r4_parts_list_check.txt

It needs only python3 and git. If the release script is ever run again, the r4 list must be made again and this
script run on it; row P17 then fails on purpose until the new release commit is written into the script.
