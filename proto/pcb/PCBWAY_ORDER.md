# The two boards from PCBWay: the order option (1 December 2026)

What this page is: how to order the head board M-E01 and the fan board M-E02, assembled, from **PCBWay** instead of
JLCPCB (founder's instruction of 1 December; brief `proto/PROTO_BRIEF.md` 10.50 item 4). **The boards do not change.**
Same Gerber files (byte for byte), same parts, same places, same r4 list (all 18 LEDs white), white solder mask on the
head board. Only the supplier and the file format change.

**Honest status.** The PCBWay parts lists and placement files below were **converted by a script** from the released
files and **compared row by row with the released JLCPCB lists** by the same script (0 failed rows, section 5). No second
engineer has checked them. No board has been ordered from either supplier. The JLCPCB package
(`proto/order/JLCPCB/`, `SIMPLIFIED_BUILD.md` section 6) is the alternative that was checked in round r3. You choose.
PCBWay's own web pages **could not be opened from this machine** (the site does not resolve here); everything about
PCBWay below was read in search results (pages not opened), except PCBWay's KiCad toolkit, whose source code was opened
and read (section 7, source S12). Open the order form yourself and compare it with section 2 before you pay.
**No price is written here**: none was seen on a page. PCBWay prices boards and turnkey assembly by quote after upload.

## 1. What to upload

Everything is in `proto/order/PCBWay_PCB/` (copies of the files in `proto/pcb/*/fab/`).

| Board | File | What it is |
|---|---|---|
| Head M-E01 | `head_board/P1_M-E01_head-board_gerbers.zip` | Gerbers + drill files, the released archive (SHA-256 1d2fc440...594e, as `SIMPLIFIED_BUILD.md` section 7) |
| Head M-E01 | `head_board/P1_M-E01_head-board_bom_pcbway_r4.csv` | Parts list (BOM): 38 lines, 121 parts placed, 37 different part numbers; then 16 lines (18 parts) marked DNP |
| Head M-E01 | `head_board/P1_M-E01_head-board_pos_pcbway.csv` | Placement (centroid) file: 121 rows, 112 top, 9 bottom |
| Fan M-E02 | `fan_board/P1_M-E02_fan-board_gerbers.zip` | Gerbers + drill files, the released archive (SHA-256 f21b54ba...c503) |
| Fan M-E02 | `fan_board/P1_M-E02_fan-board_bom_pcbway.csv` | Parts list: 33 lines, 59 parts placed, 32 different part numbers; then 9 lines (22 parts) marked DNP |
| Fan M-E02 | `fan_board/P1_M-E02_fan-board_pos_pcbway.csv` | Placement file: 59 rows, 37 top, 22 bottom |

Optional, if the form takes "other files": the assembly drawing `proto/pcb/*/fab/plots/*_board_fab.pdf` (helps their
engineer with polarity).

**Parts list columns:** Item, Designator, Quantity, Manufacturer, MPN (maker's part number), Value / Description,
Package, Footprint, Mount Type, DNP, LCSC / JLCPCB stock no. (cross-reference only), Note. PCBWay accepts CSV, XLS or
XLSX and needs the maker's part number and the designators (S2, S3, search results). The column names follow PCBWay's
own KiCad toolkit (Designator, Quantity, Value, Footprint, Package, MPN, plus extra columns; DNP written as "Yes"; S12,
source opened).
**Not fitted parts:** listed at the end with **DNP = Yes, quantity 0** and the note "DO NOT PLACE"; they are not in the
placement file. Whether PCBWay reads a DNP column by itself is UNCONFIRMED: the remark in section 2 says it in words.

**Placement file columns** (exactly as PCBWay's KiCad toolkit writes them, S12): `pos_x, pos_y, rotation, side,
designator, mpn, pack, footprint, value, mount_type`. Units **mm**. Origin: the board outline's **bottom-left corner**
(the same origin as the Gerbers), **y up**. `side` is `top` or `bottom`. `rotation` in degrees, counter-clockwise, **the
design's own rotation from the board file** (no supplier correction; section 4). All parts are surface-mount (no
through-hole part on either board).

## 2. PCBWay's form, field by field

Field names as remembered from PCBWay's quote pages; those seen in search results are marked (seen), the rest are
UNCONFIRMED words. If a field has another name on the form, pick the value with the same meaning.

**(a) The bare board ("PCB" / standard PCB quote)**

| PCBWay form field | Head board M-E01 | Fan board M-E02 | Where it comes from |
|---|---|---|---|
| Board type | Single pieces | Single pieces | released sheet: no panel (`SIMPLIFIED_BUILD.md` 6) |
| Size | 74.6 x 74.6 mm (round, dia 74.6) | 49.84 x 50.00 mm (round with notches) | `*/reports/fab_report.md`, Gerber outline |
| Quantity | 5 | 5 | released sheet: PCB quantity 5 |
| Layers | 4 | 4 | fab_report: 4 copper layers |
| Material | FR-4 | FR-4 | released sheet |
| FR4-TG (seen: TG 130-140, TG 150-160, TG 170-180, S10) | **TG 150-160** | **TG 170-180** | released sheet: head TG155, fan TG170 "or the highest offered" |
| Thickness | 1.0 mm | 1.0 mm | released sheet |
| Min track/spacing (seen: "6/6mil", "5/5mil", S11) | **5/5mil** (0.127 mm). Not 6/6: the board has 0.127 mm tracks | **5/5mil** | fab_report: thinnest line 0.127 mm; rules file: track and gap 0.127 mm |
| Min hole size | 0.3 mm | 0.3 mm | fab_report: smallest plated hole 0.3 mm; vias 0.3 / 0.6 mm |
| Solder mask (seen: white is a colour with extra charge, S8) | **White** | Green | brief 10.31 item 7; fan as released |
| Silkscreen (seen: white, black, S8) | **Black** | White | brief 10.31 item 7; fan: the released sheet names no colour, white is the usual pairing with green (UNCONFIRMED that it is PCBWay's default) |
| Surface finish (seen: "Immersion gold(ENIG)", S14) | Immersion gold (ENIG) | Immersion gold (ENIG) | released sheet: ENIG |
| Gold thickness (if asked) | the form's default | the form's default | not specified in the released files |
| Via process | Tenting vias | Tenting vias | released sheet: vias tented |
| Finished copper | 1 oz Cu (outer); inner: the form's default | the same | released sheet: 1 oz outer, default stack-up |
| Edge connector / castellated holes | No | No | none on the boards |
| Remove product No. (UNCONFIRMED word) | Yes, or a place on the **bottom** side | the same | released sheet: "Remove mark". The head board's top face is the white floor of the light chamber: no number on top |
| Electrical test | the form's default (flying probe) | the same | - |

**Remark for the board** (paste into the remarks box): "4 layers, order F_Cu (gtl), In1_Cu (g1), In2_Cu (g2), B_Cu
(gbl). Board outline in Edge_Cuts (gm1). Plated slots for the USB-C shell are in the PTH drill file (head board only).
Head board: white solder mask with black silkscreen; if a mask bridge between fine-pitch pads cannot be held in white,
open it (no new files). Please do not print an order number on the top side."

**(b) Assembly ("PCB Assembly" quote)**

| PCBWay form field | Head board M-E01 | Fan board M-E02 | Where it comes from |
|---|---|---|---|
| Service (seen: Turnkey / Kitted or Consigned / Combo, S4) | **Turnkey** (PCBWay buys all parts) | **Turnkey** | brief 10.12: no soldering by the founder |
| Board type | Single pieces | Single pieces | - |
| Assembly Side(s) (seen, S4) | **Both sides** | **Both sides** | head 112 top + 9 bottom; fan 37 top + 22 bottom |
| Quantity | 2 | 2 | released sheet: 2 assembled + 3 bare. Smallest order: a PCBWay help page says 1 piece (2020), its capabilities page says "as low as 5" (S7, S6, search results only). If 2 is refused, take the smallest it accepts |
| Number of unique parts | 37 | 32 | the parts lists (different maker's part numbers, DNP lines not counted) |
| Number of SMD parts | 121 | 59 | the parts lists |
| Number of BGA / QFP parts | 0 BGA | 0 BGA | QFN and modules are SMD |
| Number of through-hole parts | 0 | 0 | board file: every placed part is SMD |
| SMD pads | leave empty if unsure (seen: may be empty, S4) | the same | - |

**Remark for assembly** (paste): "BOM rows with DNP = Yes and quantity 0: do not buy, do not place; leave those pads
bare. Placement file: mm, origin at the board's bottom-left corner, y up; rotation = KiCad footprint rotation; bottom
parts as KiCad stores them (seen from the top). The coordinate of head J4, J5, U1 and fan J4, J5 is the footprint origin,
not the body centre: align the body on its pads. Please send the placement and polarity check for approval before
assembly. All 18 LEDs D1-D18 (head board) are the same white LED KT-0603W: please take them from one reel. For an
alternative part, ask first."

**Equivalents.** In turnkey, PCBWay may offer an equivalent for a part it cannot buy (how often: UNCONFIRMED). Accept an
equivalent for a resistor or capacitor only with the same value, size, tolerance, dielectric (X7R / X5R) and voltage.
Refuse equivalents for every chip (U1 to U5), Q1, Q2, the LEDs, the connectors J1 to J5, the fuse F2, SW1 and the
thermistors RT2 and TH1; ask the lead first.

## 3. What to answer when PCBWay's engineer asks about polarity

From a user's report, PCBWay e-mails before assembly to have the polarity of parts confirmed (S13, a forum post of 2021,
search result only; not PCBWay's own statement). Answer from the table below, checking it against the picture they send.
"Pin 1 at" is **seen from the top of the board**; on a bottom part seen from below, left and right swap.
Source: `proto/pcb/REVIEW.md` section 6 (from `review/pin1_map.txt`), placed parts only.

| Board | Part (rotation in the file) | Pin 1 / cathode must be at (seen from the top) |
|---|---|---|
| Fan | **U1 MCF8316A** (top, 180) | **lower-right** corner (DVDD pad) |
| Fan | U2 TPS61088 (top, 180) | bottom (VCC pad) |
| Fan | U3 TPS259621 (top, 90) | lower-left (GND pad) |
| Fan | U4 INA219 (bottom, 0) | lower-left |
| Fan | Q1 (bottom, 270) | upper-left |
| Fan | Q2, Q3 (bottom, 180) | upper-right |
| Fan | J4, J5 (top, 0) | mouths facing the board's front edge, as on the assembly drawing |
| Fan | J1, J2, J3 WAGO terminals | wire entries as on the assembly drawing |
| Head | **U1 ESP32-C3 module** (bottom, 270) | pin 1 upper-left; antenna end as on the assembly drawing |
| Head | U2 BQ24075, U4 AW9523B (top, 0) | upper-left |
| Head | U3 TPS63001 (top, 90) | lower-left |
| Head | U5 USBLC6 (bottom, 270) | upper-left |
| Head | Q1 (top, 90) | left (source pins); Q2 (top, 270): right |
| Head | Q4, Q10, Q12, Q13 (top, 0) | upper-left (gate); Q5 to Q8 (top, 90): lower-left |
| Head | D20 SMAJ22A (bottom, 0) | cathode bar to the left |
| Head | J2, J3, J4 USB-C, J5 PicoBlade (bottom) | mouths / wire entries as on the assembly drawing |
| Head | **LEDs D1 to D18** | cathode (pin 1): D1 lower-left; D2 to D5 bottom; D6 lower-right; D7 upper-right; D8 to D11 top; D12, D13 upper-left; **D14 right, D15 left, D16 right, D17 left** (turned on purpose); D18 lower-left. Each cathode on the pad wired to its 33 ohm resistor |

If you cannot tell from their picture, say: "Please place every polarised part so that its pin 1 or cathode mark matches
the pin-1 mark on the silkscreen and the assembly drawing; the rotations in the placement file are KiCad's." Do not
approve until the fan board's U1 and every LED are as in the table.

## 4. The placement file: how it was made and why it can be trusted (proof run, not a second engineer)

- **How the released JLC file was made:** `tools/jlc/jlc_fab.py` step 8 runs KiCad's own export (`kicad-cli pcb export
  pos`, mm, both sides, drill/place origin) and adds a field `JLC_Rotation` to the rotation where one is set. **No
  correction was ever set:** the `JLC_Rotation` column of both full parts lists is empty for every line (check P2). The
  script's centre correction for through-hole parts did not apply (no through-hole parts; `JLC_Offset` not used).
- So the JLC file **already carries the design's own rotations**. The PCBWay file is made **directly from the board
  file** (`*.kicad_pcb`: each footprint's `(at x y rot)` and side, minus the drill/place origin, y turned upward), the way
  PCBWay's own KiCad toolkit does it (S12: `GetOrientation()`, aux origin, y times -1, side top/bottom).
- **Proof** (script, all parts, not ten only): board file = PCBWay file = JLC file = KiCad's export, in position (within
  0.001 mm), side and rotation, for all 121 head parts and all 59 fan parts (checks P3 to P7). The ten-part tables in
  `tools/pcbway/pcbway_convert_report.md` show it part by part for 9 bottom parts and D1 of the head board, and for
  4 bottom and 6 top parts of the fan board.
- **What this does not prove:** how PCBWay's machines read a bottom-side rotation. KiCad stores a bottom part's rotation
  as seen from the top; PCBWay's own toolkit writes it the same way, so PCBWay's engineers should expect it, but that is
  UNCONFIRMED. Hence section 3: **ask PCBWay's engineer to confirm every polarised part against the print before
  assembly**, and check their pictures of the bottom sides above all (head 9 parts, fan 22 parts).

## 5. The comparison with the released lists (script result)

Script: `proto/pcb/tools/pcbway/make_pcbway_files.py` (reads the released files, writes only `*_pcbway*` files and the
report; a few seconds). Full output: `proto/pcb/tools/pcbway/pcbway_convert_report.md`. **0 failed rows.**

| Check | Head (r4 list) | Fan |
|---|---|---|
| Every placed designator in exactly one row | PASS, 121 in 38 rows | PASS, 59 in 33 rows |
| Same designators as the released JLC list (head: `_bom_jlc_r4.csv`) | PASS | PASS |
| Row by row: same designators, quantity, value, footprint and JLC stock number | PASS, 38 rows | PASS, 33 rows |
| Maker's part number = the reference's own row in `bom_full` | PASS | PASS |
| Lines without one maker's part number ("maker's number UNCONFIRMED") | none | none |
| The r4 change carried over | D2, D5, D8, D11, D14, D17 -> white KENTO KT-0603W; R102, R105, R108, R111, R114, R117 -> 33 ohm UNI-ROYAL 0603WAF330JT5E | - |
| Placed + DNP = every part of `bom_full` | PASS (121 + 18 = 139) | PASS (59 + 22 = 81) |
| Placement = board file = JLC file (position, side, rotation) | PASS, 121 | PASS, 59 |

## 6. Unconfirmed: read before you pay

1. **Every maker's part number** comes from `bom_full`, whose own status column says the numbers were recalled or read in
   search results and never opened on a page. PCBWay's turnkey quote will show whether each one is found; a part it
   cannot find must come back to the lead, not be replaced by a guess.
2. PCBWay's form words and options in section 2 (only those marked "seen" were in search results); the white mask's
   extra charge and lead time; whether the form takes 2 assembled boards.
3. How PCBWay reads a bottom-side rotation and the DNP column (section 4, section 1).
4. Whether PCBWay e-mails a polarity check by itself (S13 is one user's report): ask for it in the remark.
5. The datasheet checks of `SIMPLIFIED_BUILD.md` section 6 step 0 (F3/D3, F4/D4, D1 to D13) and the LED headroom of
   `head_board/R4_PARTS_LIST_CHANGE.md` section 7 item 4 apply to the PCBWay order exactly as to the JLC one.
6. On arrival: the same checks as `proto/order/ORDER_GUIDE.md` section 5 "On arrival" (2 assembled + 3 bare of each,
   no part on the DNP pads, LEDs and U1 as in section 3).

## 7. Sources (PCBWay pages could not be opened from this machine; "search result only" = read in the search tool's text)

| # | Address | Status | Used for |
|---|---|---|---|
| S1 | https://www.pcbway.com/assembly-file-requirements.html | search result only | BOM as CSV or Excel; Gerber copper, silkscreen and paste layers in RS-274X; BOM and placement designators must agree |
| S2 | https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_file_format_should_BOM_be_.html | search result only | BOM file types .csv, .xls, .xlsx; MFG part number field |
| S3 | https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Common_factors_that_affect_the_efficiency_of_Assembly_service_.html | search result only | assembly follows the part numbers and designators in the BOM; the placement file is "for reference"; missing polarity marks slow the order |
| S4 | https://www.pcbway.com/quotesmt.aspx | search result only | Turnkey / Kitted or Consigned / Combo; Assembly Side(s); unique parts, SMT pads, through holes may be left empty; files uploaded at the cart; price excludes PCB and parts, updated after file review |
| S5 | https://pcbway.com/assembly-faq.html | search result only | consigned parts: 50 + 30 spare for 0603 to 1206, 100 + 50 for 0201/0402; leftovers not returned (only matters if you send parts) |
| S6 | https://www.pcbway.com/assembly-capabilities.html | search result only | single or double-sided; SMT, BGA, through-hole, mixed; minimum "as low as 5" |
| S7 | https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_s_the_min_quantity_of_assembly_.html | search result only | assembly minimum 1 piece (page of 2020) |
| S8 | https://www.pcbway.com/capabilities.html | search result only | mask colours incl. white and black (green, red, yellow, blue without extra charge); silkscreen white, black, yellow; 4 mil smallest track |
| S9 | https://www.pcbway.com/advanced-pcb-capabilities.html | search result only | smallest mechanical hole 0.15 mm; ENIG |
| S10 | https://www.pcbway.com/orderonline.aspx | search result only | FR4-TG choices TG 130-140, TG 150-160, TG 170-180 |
| S11 | https://www.pcbway.com/project/question/trace | search result only | the quote's track/spacing choices include "6/6mil" and "5/5mil" |
| S12 | https://github.com/pcbway/PCBWay-Fabrication-Toolkit-for-KiCad | **page opened, source read** (commit 4c0f2dd, 31 March 2026, `plugins/process.py`) | placement columns, units, origin, y up, rotation = footprint rotation, side top/bottom; BOM columns; DNP "Yes" |
| S13 | https://groups.google.com/g/sci.electronics.design/c/C5nsBWYuQiA | search result only | a user's report (2021) that PCBWay e-mails to confirm polarity before assembly |
| S14 | https://www.pcbway.com/pcb_prototype/4_Layer_pcb/ | search result only | the wording "Immersion gold(ENIG)" on a 4-layer board |
| S15 | https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_files_are_requested_for_assembly_production_.html | search result only | files: Gerber, BOM, silkscreen, centroid; centroid designators the same as the BOM's |
