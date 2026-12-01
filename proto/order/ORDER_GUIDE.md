# P1 order guide (release r4, 1 December 2026)

This page tells you what to order where, in which order, and what to check before you pay. Everything you upload is in
`proto/order/`, one folder per supplier; every made part has its order sheet beside its files (`*_order-sheet.md`) with the
same text as its row below. The bought parts are in `PURCHASE_LIST.md`. The checks before paying are in `../VERIFICATION.md`.
**[unconfirmed]** = a field or option on JLC's forms that the research (R1, R9) could not confirm: look for it on the form; if it
is not there, write it in the remarks or ask by message. (est.) = estimate. UNCONFIRMED = nobody has confirmed it.

**Nothing of r4 has been built.** Every number here comes from the model and its checks (`../docs/r4/RELEASE_r4.md`), not
from parts in hand. That is why the gates below exist: each one tests the cheapest thing first, before the expensive order.

## What is in the tree

<!-- BEGIN tree (written by cad/p1/review/sync_order_tree.py) -->
<!-- END tree -->

## What changed since r3, in plain words

- **No screw head shows anywhere.** The twelve rim screws now come from below (McMaster-Carr 92125A128) into blind threads in
  the top ring, under the red pan silicone. The head has no screws on top: its cap twists on and is held by a small sliding
  bolt that you push back with the 1.3 mm hex key through a pinhole in the cap's left side. The four drum screws sit under
  four small black caps (M-F05, new part).
- **No nuts in printed parts.** Every thread in nylon is a brass heat-set insert, pressed in with a soldering iron (see
  "Heat-set inserts" below). The screw kits and nuts are gone from the purchase list; every screw is one McMaster-Carr part
  number, with two stated exceptions (purchase lines 6a to 6c).
- **A stiffer twist-lock.** The hub (M-H01) has three solid blocks with 3 mm lugs; the drum (M-FW01) has three closed claws;
  three ball spring plungers (McMaster-Carr 85015A46) give the click; a new turned aluminium pilot sleeve (M-F02) centres the
  drum. The printed inlet sleeve is gone.
- **Glass-free filter in a replaceable cartridge.** The aluminium filter frame M-C04 is gone. A printed frame M-C10 with a
  top grid M-C11 holds the pleated media (cut from a Filtrete MPR 1900 furnace filter: polypropylene, no glass fibre) and a
  honeycomb carbon disc. You make three cartridges (`../guide/FILTER_CARTRIDGE.md`). The basket M-K01 has a hook band for
  your fingernail; the cap M-C01 has a lead-in on its chimney.
- **The light is a lit chamfer.** The old light arcs are gone. A white light tray M-G06 and three white window segments M-G08
  (home prints in white PETG) form the lit edge; all eighteen LEDs on the head board are white (new parts list, no new board).
  **The head board is ordered with white solder mask.**
- **The button** M-G03 is a soft black TPU insert (home print, or JLC3DP if a flexible material is offered). **The USB-C
  cover** M-G07 is reshaped. The head base M-G01 and cap M-G02 are new designs; two head bases are ordered (one spare).
- **New small parts:** plunger plugs M-F04, screw caps M-F05, latch bolt M-G09, practice block M-X10 (for practising the
  inserts), lip template M-X08 and potting stand M-X09 (home prints for the cartridge). The disc guide M-X01 is now a home
  print. The carbon coring jig M-X04a/b is gone (the honeycomb comes cut).
- **What hiding the twelve rim heads costs on P1** (brief 10.30 item 5): about USD 70 to 100 (est.) more on the two rim rings
  (threads in bosses, countersinks from below, the tighter pair of screw circles).
- **Re-order only r4 parts.** Column "Rev" says which files changed: r4 files end in `_r4`. If you ordered anything of r3, it
  is not usable for the r4 parts.

## Order of actions and the gates

1. **Day 1 (no gate):**
   - Send the glass dome quote request (`glass_dome/P1_glass_dome_RFQ.md`), if not already sent.
   - Buy purchase lines **1** (two Flash 2004 motors; or line **1b**, the four-pack, only if you accept its checks), **2**
     (battery), **3** and **3b** (cables).
   - Send the two sample requests: **18b** (product-grade filter media) and **19b** (honeycomb carbon discs dia 64.0 x 15.5).
   - Open every McMaster-Carr page of the purchase list (lines 5a to 5k, 8) and compare it with the line (VERIFICATION.md,
     list A); then order them in one McMaster-Carr order, with the Accu / Aspen lines 6a to 6c. Buy the rest of the purchase
     list (silicone, filter, carbon pad, sealants, filament, the hex key set and the iron if you need them).
2. **Gate C, the cable (when lines 3 and 3b arrive):** beep the six-wire cable with the meter (VERIFICATION.md, list C). Then do
   the board checks of section 5 and order the two boards. The head board: **white solder mask**, black print, the **r4 parts
   list** `JLCPCB/head_board/P1_M-E01_head-board_bom_jlc_r4.csv`.
3. **Gate L, the light (a day after the PETG arrives):** print the light tray M-G06 and the three window segments M-G08 at home
   and do the phone-torch bench test of `../docs/r4/R4_head_light_port.md` section A6 (a foil-covered phone torch with a 1.5 mm
   hole stands in for one LED; look for points of light, glow lines and leaks). The head cap M-G02 is ordered only after this
   test, because its window slots and shadow lines are what the test judges (brief 10.31 item 8). Step 4 of that test puts a
   cap over the tray: before the real cap exists, use a home print of `JLC3DP/P1_M-G02_head-cap_r4.step` in black filament
   (UNCONFIRMED that the definition means this; the lead is asked).
4. **Gate P, the plunger page:** open the McMaster page of the ball plunger 85015A46 and read its force, travel, body length
   and which end has the slot (VERIFICATION.md, list A). Only then pay for the printed parts: the drum's plunger holes are drawn
   for it.
5. **Printed parts (JLC3DP), after gates L and P:** every part in `JLC3DP/` except the wheel M-FW02 (gate M). Section 2.
6. **Machined and sheet parts without a gate, now:** basket M-K01, clamp ring M-FW05, column sleeves M-S01, floor spacers M-S02,
   pilot sleeve M-F02, and every sheet part. Sections 3 and 4.
7. **Gate M, the motor (when the motors arrive):** ruler checks (VERIFICATION.md, list B). Flash 2004: two **opposite** base
   holes 12 mm apart centre to centre (a square pattern of 12 mm sides: stop and tell the lead); the two bell-face holes about
   5 mm apart. Four-pack (line 1b): all three checks of brief 10.25. Then order the hat M-T02, the hub cup M-FW03 and the wheel
   M-FW02.
8. **Gate G, the glass (when a glass factory confirms the dome's section in writing):** seat ring M-D02, top ring M-D05, hub
   M-H01, clamp nut M-H02, cap M-C01, nozzle ring M-C02. These are the expensive parts that the dome's shape decides.

Spares are in the quantities (2 of most parts; see each row). Nothing is ordered twice by mistake if you upload only the files
named in the rows.

## Heat-set inserts and the soldering iron

Threads in the printed nylon parts are small brass inserts (McMaster-Carr 94459A130 for M3, 94459A120 for M2) that you press
into a printed hole with a hot soldering iron: the brass melts the nylon round its knurl and locks in when it cools. This is the
one tool added in r4 (brief 10.18 item 3). You need a plain 40 W iron whose tip socket takes a 1/4 in (6.35 mm) shank and the
two McMaster-Carr insert tips **92160A227 (M3)** and **92160A311 (M2)** (purchase lines 5j, 5k). If you have no iron: line 31
(an iron), or its alternate (an iron kit with its own insert tips; then you do not buy 5j and 5k). Practise first on the two
practice blocks M-X10 (ordered with the printed parts; four extra inserts of each size are counted in the packs). The guide's
steps I0 to I3 say how (`../guide/ASSEMBLY.md`). No soldering of wires anywhere.

## Home printing (your FDM printer)

| Part | Material | Purchase line | Notes |
|---|---|---|---|
| Light tray M-G06 (1 + 1 spare) | plain white PETG, opaque | 30 | not PLA (the head reaches about 64 C); floor sheet on the bed, no supports; its order sheet has the settings |
| Window segments M-G08 (3 + 3 spare) | plain white PETG | 30 | lying on the long flat inner face; ten-minute prints: the evenness is tuned with them (brief 10.35 item 3) |
| Button M-G03 (3: one of each pad length) | black TPU 95A | 29 | home print is the first way; JLC3DP only if it offers a flexible material with an even matt face (brief 10.31 item 3) |
| USB-C cover M-G07 (3) | black TPU 95A | 29 | or order it from JLC3DP in FDM TPU 95A (its row) |
| Disc guide M-X01, lip template M-X08, potting stand M-X09 | any filament (PLA or PETG) | 29 or 30 | the cartridge's tools (`../guide/FILTER_CARTRIDGE.md`) |
| **Not at home:** cartridge frame M-C10 and top grid M-C11 | MJF PA12 natural grey, from JLC3DP | - | PLA and PETG soften below 80 C, ABS and ASA at about 95 to 100 C; the cartridge sees about 104 C (R4_cartridge 7) |

The STEP files of the home prints are in `home_print/`, each with its order sheet (settings, orientation, fit).

## Questions to send with the quotes (answers in writing)

Each is a wall or a tolerance under the process rule or at its edge that a ruling accepted on condition that the shop confirms
it (brief 10.45 item 5 lists them). The same text is in the part's remarks.

**JLCCNC (machining):**
1. **Cap M-C01: the roof over the cartridge is 0.60 mm** (a turned ledge 0.65 wide, r 68.55 to 69.2): can you turn it? (brief 10.41)
2. Seat ring M-D02: web 1.2 over dia 329; two walls 1.2 x 8.48 high with twelve pockets 5.3 wide: can you hold them?
3. Top ring M-D05: least wall 0.80 round each blind M3 thread; thread milled or bottoming tap (no taper or plug taps).
4. Seat ring and top ring: both screw circles dia 296.30 +-0.05 (a pair; if not held, measure both and send the values).
5. Hub M-H01: lugs 3.00 +-0.05; register dia 72.50 0/-0.05; can you thread-mill M87.6 x 1.5 (also the nut M-H02)?
6. Pilot sleeve M-F02: walls 0.80; fit on the hub's register 0.05 to 0.10 mm radial: what do you hold (brief 10.32 item 2)?
7. Do you tap M2 (hub cup M-FW03)? If not, do not order M-FW03 and tell the lead.
8. Do you mask threads and fits during anodising? Do you supply a dimensional report, at what price?

**JLC3DP (printing):**
1. **Head cap M-G02: skins of 0.80 mm outside the four pockets and the bolt's slot, and two lips of 0.55 mm above and below the lit
   band** (brief 10.31 item 1, 10.45 item 4): can you print them in MJF PA12?
2. Head base M-G01: a 0.75 mm band over the USB-C socket and 0.82 mm of nylon beside the M2 insert holes (brief 10.31 items 6, 9).
3. Lower drum M-FW01: one place of the bellmouth 0.95 mm (MJF rule 1.0; brief 10.45 item 4); keep the crush ribs in the holes.
4. Is natural (undyed) grey PA12 offered (cartridge frame M-C10, grid M-C11)? Is a flexible material offered for the button M-G03?

## 1. Every made part

<!-- BEGIN parts table (written by cad/p1/review/sync_order_tree.py) -->
<!-- END parts table -->

## 2. Printed parts (JLC3DP)

1. jlc3dp.com, 3D printing quote; upload the STEP files from `JLC3DP/`.
2. Every part except M-G07: technology **MJF**; material **PA12-HP** (or PA12S-HP, offered in black [R1 1.2, web]); colour
   **black** (dyed) [unconfirmed]; finish standard, as printed; quantity from the table. **Exception: the cartridge frame M-C10
   and its grid M-C11 in natural (undyed) grey**, not dyed: they sit in the air path over the food (brief 10.29 item 10).
3. **M-G07 USB-C cover:** technology **FDM**, **TPU 95A** black, quantity 3 (or print it at home). The button M-G03 is a home
   print (folder `home_print/`) unless JLC3DP offers a flexible material.
4. Paste each part's remarks into the remarks field [unconfirmed that the field exists; if not, send them by message after
   ordering]. Small parts (plugs M-F04, caps M-F05, bolt M-G09): one file holds one piece; set the quantity.
5. The wheel M-FW02 waits for gate M. The head cap M-G02 waits for gate L. Everything waits for gate P.

## 3. Machined parts (JLCCNC)

1. jlccnc.com, CNC machining quote; upload each part's STEP from `JLCCNC/` and its drawing PDF as the 2D drawing [R9: a 2D
   drawing is required for threads and tolerances; **the upload button was not seen: unconfirmed**]. The drawings carry the
   r4 title block (release r4, drawing issue C for the changed parts).
2. Material: aluminium 6061 (all metal parts except M-S01, M-S02), stainless SUS304 (M-S01, M-S02), POM (M-C02) [R9 1]. Write
   "POM-C (acetal copolymer)" in the remarks.
3. Threads: tick the threads option for every part whose drawing lists a thread: M-D05 (12 blind M3), M-H01 and M-H02 (M87.6 x
   1.5), M-H02 (3 x M3), M-T02 (3 x M3), M-FW03 (M2). **M-D02 has no threads in r4.**
4. Finish: anodising Type II, colour from the table. **Anodising adds bead blasting by default (mesh 120): the remarks say NO
   bead blasting** [R9 0.2]. M-S01, M-S02, M-C02: no finish.
5. Tolerance: untoleranced = ISO 2768-m; the tight ones are on the drawings and in the remarks.
6. Paste the remarks, and send the questions above.

## 4. Sheet parts (JLCCNC sheet metal)

1. jlccnc.com, sheet metal quote; upload the DXF from `sheet_metal/` (the STEP is there if the form asks for 3D).
2. Material and thickness from the table: aluminium 5052 0.5 mm (M-G05), 1.5 mm (templates M-X03A to E); stainless 304 0.5 mm
   (M-F01), 2.0 mm (M-X06a, M-X06b). That 1.5 and 2.0 are offered steps is **unconfirmed** [R1 8 item 14].
3. Laser cut, +-0.1; deburring [unconfirmed option: write it in the remarks]. M-X06b nut key has one 50 deg bend: ask JLCCNC to
   bend it (you have no vice).
4. Paste the remarks.

## 5. Boards (JLCPCB): the checklist of `SIMPLIFIED_BUILD.md` section 6

**Before you pay (each one stops the order if it fails):**
1. Beep the six-wire cable Molex 0151340601 with the meter, cavity 1 to cavity 1 ... 6 to 6. If 1 beeps to 6 it is the reversed kind: re-pin plug B with a needle (`SIMPLIFIED_BUILD.md` section 5). The boards stay as they are.
2. Open every LCSC number of the two parts lists you upload (head board `P1_M-E01_head-board_bom_jlc_r4.csv`, fan board `P1_M-E02_fan-board_bom_jlc.csv`) on jlcpcb.com/parts. The part shown must match the MPN in `*_bom_full.csv` and be **in stock today**. None is confirmed from here.
3. Datasheet checks (open the maker's PDF, read one table each):
   - F3/D3: fan C24 (Murata GRM155R70J105KA12D) gives at least 0.7 uF at 3.3 V. If not: change its LCSC number in `pcb/fan_board/make_schematic.py` to a 1 uF 0402 X7R 10 V part and re-run the release (only the parts list changes).
   - **F4/D4: e-fuse TPS259621 with pin 8 (OVCSEL) open must not clamp below 9.5 V. If it does, stop.**
   - D1, D1b, D1c: driver pins, settings, exact variant MCF8316A1VRGFR. D2: driver logic pins when unpowered. D6: step-up converter. D7: charger tables.
   - **D8: transistor pinouts. If this fails, stop.**
   - D12: ESP32-C3-MINI-1-H4X (the 105 C version). D13: LED driver ports at power-up.
   - F5, D9, D10, D11 no longer apply.
   - Head board LEDs (round r4): the forward-voltage headroom check of `pcb/head_board/R4_PARTS_LIST_CHANGE.md` section 7 item 4 (UNCONFIRMED; if it fails, the firmware runs the 5 s boost lower: no part change).
4. Head board (round r4): **white solder mask** (black print) chosen on the order form, and the **r4 parts list** uploaded (form step 4 below).

**On the form, head board M-E01** (`JLCPCB/head_board/`):
1. Upload `P1_M-E01_head-board_gerbers.zip`.
2. Layers 4; thickness 1.0 mm; material FR-4 TG155 [unconfirmed option]; surface ENIG; **solder mask white, silkscreen black** (round r4, brief 10.31 item 7; if JLC's review cannot hold the thin white mask strips between fine-pitch pads, accept its default openings); vias tented; default stack-up; outer copper 1 oz; Remove mark; Confirm production file: Yes; PCB quantity 5.
3. PCB Assembly on: **Standard** (Economic places one side only; these boards have parts on both sides [R1 4, web]); **both sides**; assembly quantity 2 (JLC's minimum [R1 4, web]); tooling holes added by JLC; Confirm parts placement: Yes.
4. BOM: **`P1_M-E01_head-board_bom_jlc_r4.csv`** (round r4: all 18 LEDs white, 121 parts, 38 lines; record and checks in `pcb/head_board/R4_PARTS_LIST_CHANGE.md` and `R4_PARTS_LIST_CHECK.md`). CPL: `P1_M-E01_head-board_cpl_jlc.csv` (121 rows), the same for both lists. The released `P1_M-E01_head-board_bom_jlc.csv` (41 lines, 12 white, 3 amber, 3 red LEDs) is the alternative: upload one list, never both. After matching, the parts page must show 18 x C2290 and 18 x C23140, and no C72038, C2286 or C27592.

**On the form, fan board M-E02** (`JLCPCB/fan_board/`): the same, with `P1_M-E02_fan-board_*`, thickness 1.0 mm, **FR-4 TG170** or the highest offered [unconfirmed option], ENIG, solder mask green (JLC's default; the white mask is for the head board only), vias tented, PCB quantity 5, Standard, both sides, quantity 2. BOM 59 parts, 33 lines (SIMPLIFIED_BUILD.md says 32); CPL 59 rows.

**Placement preview (do not skip):** look above all at fan U1 MCF8316A (pin-1 dot at the lower right), head U1 (module outline and antenna end as drawn), every LED's cathode, the gate pin of Q1 to Q13, the mouths of J4 and J5 on both boards. **No part may sit on the pads of parts left out** (head U6, U7, BZ1, D21, Q9, J1; fan U5, U6). A turned part: set its `JLC_Rotation` field and re-run the release; never edit the CSV.

Fees seen in R1 (re-check): Standard two-sided set-up about USD 51; about USD 3 per extended part (16 + 16 extended parts, so about USD 96) [web, may have changed]. Keep the uploaded files, `pcb/*/reports/fab_report.md` and `SIMPLIFIED_BUILD.md` with the order confirmation.

**On arrival:** count 2 assembled + 3 bare of each; by eye, no part on the bare pads listed above; LEDs and U1 as in the preview; nothing cracked. Do not power the boards before the firmware exists (see `VERIFICATION.md`).

## 6. When the parts arrive (eye, ruler, and trying parts together by hand)

General: count the pieces; anodised parts satin, **not grey and blasted**; nothing bent or cracked; threads clean. Then per part:

<!-- BEGIN arrival (written by cad/p1/review/sync_order_tree.py) -->
<!-- END arrival -->

**Glass dome:** follow the on-arrival list in `glass_dome/P1_glass_dome_RFQ.md`.
**Bought parts:** the last column of `PURCHASE_LIST.md`.
