# PCBWay change: independent check (1 December 2026)

Job: V-pcbway independent check. I did not take part in the change. I checked the change of supplier to PCBWay (brief 10.50,
rulings 10.51) as the founder will receive it, corrected plain mistakes in words, and list the rest for the lead.
(est.) = estimate. UNCONFIRMED = nobody has confirmed it. "search result" = read in a search result, page not opened.

## 1. What to choose at PCBWay for each part (the table the founder asked for)

Made from `cad/p1/order.py` (its rows and the tools' rows), with the colour, anodise and sheet rulings of brief 10.51 applied.
Every PCBWay word was read in search results only (no PCBWay page opens from this machine): see it on the form first
(`../../VERIFICATION.md` list G). Quantities include spares. Upload: one STEP per part, never a ZIP; machined parts also
the drawing PDF. Remarks to paste: each part's order sheet (`../../order/<folder>/<part>_order-sheet.md`).

| Part | PCBWay service | Process | Material (PCBWay's page words) | Colour | Finish | Qty | Upload (in `proto/order/<folder>/`) |
|---|---|---|---|---|---|---|---|
| M-C10 cartridge-frame | 3D printing | MJF | HP-PA-12 | natural grey, no dyeing, no paint | standard, as printed | 4 | `P1_M-C10_cartridge-frame_r4.step` |
| M-C11 cartridge-top-grid | 3D printing | MJF | HP-PA-12 | natural grey, no dyeing, no paint | standard, as printed | 4 | `P1_M-C11_cartridge-top-grid_r4.step` |
| M-F04 plunger-plugs | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 6 | `P1_M-F04_plunger-plugs_r4.step` |
| M-F05 screw-caps | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 8 | `P1_M-F05_screw-caps_r4.step` |
| M-FW01 lower-drum | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 2 | `P1_M-FW01_lower-drum_r4.step` |
| M-FW02 wheel | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 2 | `P1_M-FW02_wheel_r3.step` |
| M-G01 head-base | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 2 | `P1_M-G01_head-base_r4.step` |
| M-G02 head-cap | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 2 | `P1_M-G02_head-cap_r4.step` |
| M-G07 usb-cover | 3D printing | FDM | TPU (95A HF) | black | as printed | 3 | `P1_M-G07_usb-cover_r4.step` |
| M-G09 latch-bolt | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 2 | `P1_M-G09_latch-bolt_r4.step` |
| M-T01 drum-top | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 2 | `P1_M-T01_drum-top_r4.step` |
| M-X02a press-female | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 1 | `P1_M-X02a_press-female_r2.step` |
| M-X02b press-male | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 1 | `P1_M-X02b_press-male_r2.step` |
| M-X02c press-holding-comb | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 1 | `P1_M-X02c_press-holding-comb_r4.step` |
| M-X10 practice-block | 3D printing | MJF | HP-PA-12 | black dyed; if not offered: natural grey (10.51 L-1) | standard, as printed | 2 | `P1_M-X10_practice-block_r4.step` |
| M-C01 cap | CNC machining | CNC turning and milling, four set-ups | Aluminum 6061-T6 | Black | Anodized, Type II, not bead blast | 2 | `P1_M-C01_cap_r4.step`, `P1_M-C01_cap_r4.pdf` |
| M-C02 nozzle-ring | CNC machining | CNC turning and milling | POM-C | black (or natural) | as machined (no finish) | 2 | `P1_M-C02_nozzle-ring_r3.step`, `P1_M-C02_nozzle-ring_r3.pdf` |
| M-D02 seat-ring | CNC machining | CNC milling, two set-ups | Aluminum 6061-T651 | Clear | Anodized, Type II, not bead blast | 2 | `P1_M-D02_seat-ring_r4.step`, `P1_M-D02_seat-ring_r4.pdf` |
| M-D05 top-ring | CNC machining | CNC milling | Aluminum 6061-T651 | Clear | Anodized, Type II, not bead blast | 2 | `P1_M-D05_top-ring_r4.step`, `P1_M-D05_top-ring_r4.pdf` |
| M-F02 pilot-sleeve | CNC machining | CNC turning and milling | Aluminum 6061-T6 | Black | Anodized, Type II, not bead blast | 2 | `P1_M-F02_pilot-sleeve_r4.step`, `P1_M-F02_pilot-sleeve_r4.pdf` |
| M-FW03 hub-cup | CNC machining | CNC turning and milling | Aluminum 6061-T6 | Black | Anodized, Type II, not bead blast; masking per drawing | 2 | `P1_M-FW03_hub-cup_r3.step`, `P1_M-FW03_hub-cup_r3.pdf` |
| M-FW05 clamp-ring | CNC machining | CNC milling | Aluminum 6061-T6 | Black | Anodized, Type II, not bead blast | 2 | `P1_M-FW05_clamp-ring_r3.step`, `P1_M-FW05_clamp-ring_r3.pdf` |
| M-H01 hub | CNC machining | CNC turning and 3-axis milling | Aluminum 6061-T6 | Black | Anodized, Type II, not bead blast | 2 | `P1_M-H01_hub_r4.step`, `P1_M-H01_hub_r4.pdf` |
| M-H02 clamp-nut | CNC machining | CNC turning, milling from below, keyseat cutter | Aluminum 6061-T6 | Black | Anodized, Type II, not bead blast | 2 | `P1_M-H02_clamp-nut_r3.step`, `P1_M-H02_clamp-nut_r3.pdf` |
| M-K01 basket | CNC machining | CNC turning, slots milled from above | Aluminum 6061-T6 | Clear | Anodized, Type II, not bead blast | 2 | `P1_M-K01_basket_r4.step`, `P1_M-K01_basket_r4.pdf` |
| M-S01 column-sleeve | CNC machining | CNC turning | Stainless steel 304 | none (bare metal) | none (as machined) | 6 | `P1_M-S01_column-sleeve_r4.step`, `P1_M-S01_column-sleeve_r4.pdf` |
| M-S02 floor-spacer | CNC machining | CNC turning | Stainless steel 304 | none (bare metal) | none (as machined) | 6 | `P1_M-S02_floor-spacer_r2.step`, `P1_M-S02_floor-spacer_r2.pdf` |
| M-T02 hat | CNC machining | CNC turning and milling | Aluminum 6061-T6 | Black | Anodized, Type II, not bead blast; masking per drawing | 2 | `P1_M-T02_hat_r3.step`, `P1_M-T02_hat_r3.pdf` |
| M-F01 inlet-guard | Sheet metal | Laser cutting | Stainless steel 304, 0.5 mm | bare | deburr (notes) | 3 | `P1_M-F01_inlet-guard_r2.dxf`, `P1_M-F01_inlet-guard_r2.pdf` |
| M-G05 spreader-plate | Sheet metal | Laser cutting | Aluminum 5052, 0.5 mm | bare | deburr (notes) | 2 | `P1_M-G05_spreader-plate_r4.dxf`, `P1_M-G05_spreader-plate_r4.pdf` |
| M-X03A template-A | Sheet metal | Laser cutting | Aluminum 5052, 1.5 mm | bare | deburr (notes) | 1 | `P1_M-X03A_template-A_r2.dxf`, `P1_M-X03A_template-A_r2.pdf` |
| M-X03B template-B | Sheet metal | Laser cutting | Aluminum 5052, 1.5 mm | bare | deburr (notes) | 1 | `P1_M-X03B_template-B_r2.dxf`, `P1_M-X03B_template-B_r2.pdf` |
| M-X03C template-C | Sheet metal | Laser cutting | Aluminum 5052, 1.5 mm | bare | deburr (notes) | 1 | `P1_M-X03C_template-C_r3.dxf`, `P1_M-X03C_template-C_r3.pdf` |
| M-X03D template-D | Sheet metal | Laser cutting | Aluminum 5052, 1.5 mm | bare | deburr (notes) | 1 | `P1_M-X03D_template-D_r2.dxf`, `P1_M-X03D_template-D_r2.pdf` |
| M-X03E template-E | Sheet metal | Laser cutting | Aluminum 5052, 1.5 mm | bare | deburr (notes) | 1 | `P1_M-X03E_template-E_r2.dxf`, `P1_M-X03E_template-E_r2.pdf` |
| M-X06a hub-spanner | Sheet metal | Laser cutting | Stainless steel 304, 2.0 mm | bare | deburr (notes) | 1 | `P1_M-X06a_hub-spanner_r4.dxf`, `P1_M-X06a_hub-spanner_r4.pdf` |
| M-X06b nut-key | Sheet metal | Laser cutting + Bending (one bend) | Stainless steel 304, 2.0 mm | bare | deburr (notes) | 1 | `P1_M-X06b_nut-key_r2.dxf`, `P1_M-X06b_nut-key_r2.pdf`, `P1_M-X06b_nut-key_r2.step` |

Notes to the table:
- **3D printing, black parts:** choose MJF, HP-PA-12, black **dyed**. If the form offers black only as spray paint: choose
  natural grey and write "please dye black by immersion, no paint". If PCBWay cannot dye MJF: order them **natural grey**
  (brief 10.51 L-1). Never spray paint. Never SLS for the head cap M-G02 and head base M-G01. Never a glass-filled grade.
- **Anodised parts:** replace the pasted words "Coating 8 to 15 um" with "Type II, 8 to 12 um wanted; your standard film
  for the colour is accepted: state its thickness in the quote" (10.51 L-3). Choose finish, colour and threads on the form
  itself: PCBWay says the form wins over the drawing (search result).
- **Sheet:** +-0.2 mm accepted (10.51 L-5). Spreader plate M-G05: add "outside diameter 72.4 +0 / -0.2" to its notes.
- Not from PCBWay: home prints M-G03 button (or PCBWay FDM TPU 95A HF black, the ordered option), M-G06, M-G08, M-X01,
  M-X08, M-X09; the glass dome M-D01 (glass factory); the boards M-E01, M-E02 (JLCPCB package, or the PCBWay option of
  `../../pcb/PCBWAY_ORDER.md`: the founder chooses).

## 2. What was checked, and how

| # | Check | How | Result |
|---|---|---|---|
| 1 | One clear line per made part | table above made from `order.py` rows; compared with ORDER_GUIDE sections 2 to 4 and R14 section 2 | every PCBWay part (37: 15 printed, 13 machined, 9 sheet) has service, process, material, colour, finish, quantity, file. Differences: findings M1 to M4 |
| 2 | PCBWay's own words | six web searches of my own (section 5) | 4 of 6 found in the same words; "POM-C" not found (m1); dyed black for HP-PA-12 not found (M4) |
| 3 | Only the supplier changed | `git diff 2297bdb -- proto/cad/p1/*.py` | outside order.py and the sync script: 12 modules, strings and comments only; no number, no geometry. order.py: no number removed (numbers of removed and added lines compared by script). `py_compile` ok on all 14 changed modules |
| 3b | Outputs after the last change | dates | last module change 05:29 UTC (ec9a167); export.py --no-step 06:03 (parts.json), PART_LIST 06:04: after it, so not run again. Order sheets regenerated into scratch: identical to `cad/p1/order/`. `review/sync_order_tree.py` run: "none missing, none stale" |
| 4 | PCBWay's rules against the model's | R14 section 3 read against `fits.PROCESS` | complete for MJF, SLS (reference), CNC metal and plastic, sheet; gaps: m3. Nothing in R14 is called confirmed that was only a search result |
| 5 | Boards option | `pcb/tools/pcbway/make_pcbway_files.py` run again: 0 failed rows, report unchanged. By hand: head D2, D5, D14, D17, R102, U1, U2, Q1, J4, D20; fan U1, Q1, C24, U4, J5 | all 15 agree in designator, value, package, side, position and rotation across the board file (`(at)` minus place origin, y up), the PCBWay placement file, the JLC CPL and both parts lists. The r4 change is in: one line D1 to D18, 18 x KT-0603W white; R102 etc. 33 ohm; no amber or red stock number. Copies in `order/PCBWay_PCB/` byte-identical to `pcb/*/fab/` |
| 6 | Stale "JLC" | grep of START_HERE, order/ (not JLCPCB, old), guide/, VERIFICATION, cad/p1/order/, PART_LIST | two stale sentences in the purchase list (corrected, C1); one in the glass dome RFQ (m4, not corrected). All other hits are the boards' alternative or a sentence about the change |

## 3. Findings

| No. | Class | Finding | Done |
|---|---|---|---|
| M1 | MAJOR | 10.51 L-3 not in the order sheets: every anodised sheet's remark (`order.py` REMARK_AL) still says "Coating 8 to 15 um" | order guide now tells the founder to replace the words (C2); **order.py not changed (lead)** |
| M2 | MAJOR | 10.51 L-2 not in the sheets: M-C10 colour cell says "black accepted only if dyed ... and no natural is offered"; ruling: natural grey, "no dyeing, no paint: as printed" | guide says the ruling wins (C3); **order.py not changed (lead)** |
| M3 | MAJOR | 10.51 L-5 not in the sheets: REMARK_SHEET asks "+-0.1"; M-G05 lacks "outside diameter 72.4 +0 / -0.2" | guide section 4 now says both (C4); **order.py not changed (lead)** |
| M4 | MAJOR | Dyed black MJF: a PCBWay blog post says dyeing does not apply to HP-PA-12 (search result, page not opened). Step (c) of L-1 (all black parts natural grey) is the likely outcome. 10.51 L-1 asks for a line in the order guide with the home dye and the method: **missing** (no dye named) | guide section 2 rewritten to 10.51 (C3) with the two ways; the dye and method are for the lead to name |
| M5 | MAJOR (stale) | ORDER_GUIDE section 2 step 3 sent the founder to the SLS "PA12" proposal, which 10.51 refuses for the head cap and base; "What changed" still said "waiting for the lead's ruling" | corrected (C3, C5) |
| m1 | MINOR | "POM-C": my search found PCBWay's page named "POM" (Delrin / Acetal), not "POM-C" (search result). The guide already gives "Delrin/Acetal (POM)" as the other word | no change; ask PCBWay for the copolymer grade if the form says only POM |
| m2 | MINOR | HP PA12 40% GF colour: R14 says "black (spray paint)", my search summary says "Black (Dyeing)". Not used in P1; shows that colour words from search summaries are unreliable | none |
| m3 | MINOR | R14 section 3 has no row for: CNC largest part (seat ring dia 329 from 340 x 340 plate; PCBWay's figure not found), sheet largest size, sheet hole-to-edge 0.5 mm and the webs of the inlet guard M-F01 (511 holes dia 2.4 in 0.5 mm; web not measured here) | listed for the lead; no geometry looked at |
| m4 | MINOR | `order/glass_dome/P1_glass_dome_RFQ.md` (and its source `docs/P1_glass_dome_RFQ.md`): "Gate for the JLC order" | not changed: released quote request, brief 10.50 item 6 |
| m5 | MINOR | R14 section 5 Q-C8 still "we ask 8 to 15 um"; R14 section 4 proposals superseded | ruling note added at the top of R14 section 4 (C6) |
| m6 | MINOR | Drawing PDFs' title blocks still name the old machining shop (10.51 L-6, the lead's own step) | open (lead) |

## 4. Corrections I made (words only; no number of the design, no model file, no board file)

- C1 `order/make_purchase_list.py`, `order/PURCHASE_LIST.md`, `order/purchase_list.csv`: "everything JLC makes" and "order
  both from JLC3DP" now name PCBWay (and JLCPCB or PCBWay for the boards). The generator was run again: its output equals
  the hand-edited files.
- C2 `order/ORDER_GUIDE.md` section 3: the notes row tells what to paste for the anodise film (10.51 L-3); question 8 to
  PCBWay rewritten the same way.
- C3 `order/ORDER_GUIDE.md` section 2: "if no dyed black" steps follow 10.51 L-1 (no SLS for head cap and base, no paint,
  grey with two ways to black); the cartridge paragraph follows L-2.
- C4 `order/ORDER_GUIDE.md` section 4: tolerance row follows L-5, with the spreader plate's line.
- C5 `order/ORDER_GUIDE.md` "What changed": rulings named, dye blog result, sheet tolerance.
- C6 `research/R14_pcbway.md` section 4: a paragraph with the rulings of 10.51 and the dye blog result.
- `review/sync_order_tree.py` run after the guide edits: guide text kept, "none missing, none stale".

## 5. Word check on PCBWay's pages (my searches, 1 December 2026; www.pcbway.com does not resolve here, page fetch failed)

| Word in the package | Found in the same words? | Source |
|---|---|---|
| HP-PA-12 | yes (material name); its colour choices not found | search result |
| Dark black (dyeing) | yes, but for SLS "PA12" only; for HP-PA-12 not found; blog: dyeing "not applicable" to HP-PA-12 | search result |
| Aluminum 6061-T651 | yes (PCBWay material page) | search result |
| POM-C | **no**: PCBWay's page says "POM" (Delrin, acetal) | search result |
| Aluminum 5052 (sheet cutting) | yes | search result |
| bead blast anodized / Anodized | yes ("bead-blast-anodized-color" page; "anodized"); "Type II" not seen in this search | search result |

Sources (all search results, pages not opened):
https://www.pcbway.com/rapid-prototyping/3d-printing/plastic/nylon/PA12/ ;
https://www.pcbway.com/rapid-prototyping/3d-printing/plastic/nylon/HP-PA12-40-GF/ ;
https://www.pcbway.com/blog/3D_Printing/What_surface_finish_can_be_chosen_for_3D_printing_fc4ba015.html ;
https://www.pcbway.com/rapid-prototyping/cnc-machining/metal/aluminum/Aluminum-6061-T651/ ;
https://www.pcbway.com/rapid-prototyping/cnc-machining/plastic/pom-delrin-acetal/POM/ ;
https://www.pcbway.com/rapid-prototyping/Sheet-metal/sheet-cutting.html ;
https://www.pcbway.com/rapid-prototyping/Surface-Finishing/anodized/bead-blast-anodized-color/ ;
https://www.pcbway.com/blog/CNC_Machining/Introduction_of_anodized.html

## 6. Unconfirmed

- Every PCBWay word on the form (no page opened); whether PCBWay dyes HP-PA-12 (likely not); natural grey HP-PA-12 offered.
- Whether 1.5 and 2.0 mm sheet are stock; M2 tapping; PCBWay's MJF wall, hole, gap and detail figures.
- PCBWay's reading of bottom-side rotations and the DNP column on the boards (as `pcb/PCBWAY_ORDER.md` says).

## 7. For the lead to rule

1. Bring `order.py` in line with 10.51: REMARK_AL (L-3), M-C10 / M-C11 colour cell (L-2), REMARK_SHEET and M-G05 (L-5);
   then regenerate the sheets and sync; the guide's workaround sentences can then go.
2. Name the home dye for nylon and the method (10.51 L-1), now likely needed (M4).
3. m3: the missing rule rows (CNC and sheet part size; inlet guard webs against hole-to-edge 0.5 mm).
4. m1: accept "POM" if the form has no "POM-C"?
