# R9: Lower-lid parts and JLC capabilities, checked on the web

Date: 28 November 2026. Researcher step R9, for the check of `proto/docs/P1_r2_lid_group.md` (the lower-lid definition; its section 12.3 lists what nobody had checked). Nothing here was ordered, quoted or measured, and nobody was contacted.

Files of this step: this report; `R9_parts.csv` (one row per bought part and listing option); `R9_search_log.txt` (all 81 queries and what each gave, numbered Q1 to Q81); `R9_WORKLOG.md`.

**How the facts were got, plainly.** I ran 81 web searches. Opening pages was refused: `jlccnc.com` and `cnc.jlcpcb.com` do not resolve from this machine, and the tool then stops all page fetches. **So every fact below was seen only as search-result text** (a snippet, or the search tool's summary of snippets), never on an opened page. Listings and prices change; a snippet can be cut short or mixed up with a nearby row. Open each link before you pay.

| Tag | Meaning |
|---|---|
| [web: page title or address, Qn] | Seen in search-result text; Qn is the query number in `R9_search_log.txt` |
| [R1], [R2], [R4], [P04], [lid], [gas] | From `R1_jlc_processes.md`, `R2_bought_parts.md`, `R4_dome_sources.md`, earlier report P04, `P1_r2_lid_group.md`, `P1_gas_thermal.md` |
| [memory, check] | Engineering knowledge, not confirmed in this step |
| (calc) | Arithmetic done here and shown in the text |

---

## 0. In plain words: the twelve things to know

1. **JLCCNC does not list PEEK.** Two of JLCCNC's own pages list its machining materials: aluminium 6061 and 7075, stainless SUS304, brass H59, copper T2, steel 45#; plastics ABS, FR4, nylon PA6, polycarbonate, PMMA, POM and Bakelite [web: jlccnc.com home page and jlccnc.com/cnc-machining, Q4, Q23]. Its own blog says it "does not currently offer PTFE CNC machining" [web: jlccnc.com/blog/ptfe-cnc-machining-guide, Q21]. So at JLCCNC the nozzle ring will be **acetal (POM)**. The gas study says acetal fails on a medium gas flame [gas, table row M-C02]. A PEEK ring has to come from another shop (Xometry, Protolabs, Hubs, Fictiv and RapidDirect all list natural PEEK [web: Q1, Q22, Q72]) or JLCCNC must say yes by message.
2. **JLCCNC anodises aluminium, including hardcoat, and bead-blasts by default.** Its help page says: when anodising is chosen without bead blasting, "the parts will still be bead blasted (mesh 120) by default"; to avoid it, write so in the CNC remarks [web: JLCCNC surface-treatment help page, Q5]. Its appearance guide warns that blasting can deform thin walls (it suggests walls over 1.5 mm when blasting) and that blast media can lodge in threads smaller than M5 [web: jlccnc.com appearance-standard-guidelines, Q5]. **The seat ring (1.0 mm web, 1.2 mm wall, twelve M3 threads) and the basket (1.0 mm walls) are exactly those features.** Order them "clear anodise, NO bead blasting" in the remarks, not "bead blast and clear anodise" as the lid document says.
3. **Anodising thickness.** JLC gives about 0.008 mm for clear and about 0.015 mm for coloured anodising [web: jlc3dp.com help answer 227, Q2]; a JLCCNC blog gives 5 to 25 µm for Type II and 25 to 75 µm for hardcoat [web: jlccnc.com blog, Q17, Q20]. The lid document's +0.10 mm allowance on the M87.6 thread's pitch diameter covers Type II with room to spare. It covers hardcoat only at its thinnest (calc, section 3.1). **Write "Type II, 8 to 15 µm" on the hub and nut drawings, not hardcoat.**
4. **How a drawing goes to JLCCNC.** You tick the threads option, upload a 2D drawing that states each thread exactly, and model a tapped hole at its tap-drill size; a custom thread needs "a clear note or contact support"; anything not toleranced is made to ISO 2768-m [web: jlccnc.com ordering guidelines and capabilities page, Q6, Q8, Q14, Q17]. JLCCNC writes that thread milling makes "custom or non-standard thread forms" [web: jlccnc.com/blog/thread-milling, Q14]. Nothing states a largest thread or a largest turning diameter.
5. **Sheet metal at JLCCNC:** aluminium 5052, stainless 304 and 201, 0.5 to 6.0 mm, cut to ±0.1 mm, bends ±0.3 mm, holes at least 1 mm and at least half the thickness, parts up to 800 mm long [web: jlccnc.com sheet-metal capabilities and help article, Q12]. **Countersinks on laser-cut sheet were not confirmed** (only a customer's unanswered question was seen [web: jlcpcb.com help answer 902, Q16]). Keep the top ring machined.
6. **The flush rim screws are not flush as drawn.** An ISO 10642 M3 head is 6.72 mm across at its theoretical sharp edge [web: engineersedge / ISO 10642 table, Q56]. In a 90° countersink of 6.4 mm (lid document 4.2) the head stands **0.16 mm proud**; flush needs about 6.9 mm, a cone 1.75 mm deep in the 2.0 mm ring, leaving 0.25 mm of plain hole (calc). Change the drawing or accept 0.16 mm.
7. **Bought parts now have listings** (details in section 4 and `R9_parts.csv`): the 4 × 6 mm tube (Zoro ZUSA-HT-3667, 70 Shore A, 216 C, FDA, NSF 51, $16.65 for 10 ft); the 0.8 mm sheet (Zoro red 60A at 260 C, $11.25; McMaster 86465K21 at ±0.18 mm); the 1.6 mm sheet (Zoro BULK-RS-S60CLRFDA-9, 232 C); the 2 mm cord (Zoro ZUSA-RC-330, red, 232 C); the 2 × 4 mm m6 dowel pin (McMaster 91585A186); Loctite 648 at 180 C and Loctite 620 at 230 C; K&J D21SH magnets (1/8 × 1/16 in, N42SH, 150 C); samarium-cobalt of the same size (First4Magnets, 300 C); RTV108 and RTV106; a PTFE food-grade grease; polarising film, pin gauges and feeler gauges.
8. **Five parts were not found as specified:** a food-grade 2 × 3 mm silicone tube from a named maker (only a no-name uxcell tube with no food statement); a 2 × 3 mm m6 dowel pin (2 × 4 is the stocked size); an UH or EH neodymium disc of 1/8 × 1/16 in; a 260 C food-grade sheet of 1.5 to 2 mm at 350 mm or wider; stainless brass-tipped M3 or M4 set screws.
9. **Three corrections to earlier files:** `bought_parts.csv` BP-11 names K&J D41SH, which is 1/4 in (6.35 mm), not the 1/8 in magnet the lid uses (D21SH); the lid document's "a drop of silicone grease" on the thread (risk R-8) is wrong next to silicone gaskets (silicone grease is contraindicated on silicone rubber [web: Polymax, Molykote 55, Q60]): use a silicone-free PTFE grease; the blue 2 mm silicone cords at Zoro are rated only 177 C [web: Q40]: buy the red grade.
10. **Silicone sheet tolerances are wider than the lid document assumes:** 0.8 mm sheet ±0.18 mm (McMaster) or 0 to +0.41 mm (Zoro), against ±0.08 assumed; 1.6 mm sheet ±0.28 mm, against ±0.15 assumed [web: Q33, Q34]. With the Zoro 0.8 mm sheet the worst case of the nozzle ring's float stack becomes about 1.10 mm against 0.85 mm of travel (calc). Measure every sheet with calipers before cutting and buy the tight-tolerance one for G2.
11. **Glass:** the biggest lid factory in R4 states on its profile that it makes lid glass in **3, 4 and 5 mm** [web: shixingcn.en.alibaba.com profile, Q71], and a wholesale listing offers 3.2, 3.4 and 3.6 mm and asks the buyer to state "the edge of the glass" [web: china.org.ru listing 1601035834029, Q71]. A Meanco listing makes the stainless rim optional [web: meancoglass made-in-china, Q64]. So "ask for 3.0 or 3.2 mm and bare glass first" is supported. No lid maker states a hole-size or dome-depth limit; the one-third rule is an architectural flat-glass rule [web: Tecnoglass, Q68].
12. **Lid makers rate their tempered lids lower than R4's "about 250 C":** Rösle 180 C, a Riess T-type lid 220 C in the oven, an AMT lid 240 C [web: Q66, Q70]. The outer glass on a medium gas flame (154 C [lid 8]) is inside all of them; a high flame (215 C) is not inside the 180 C class. Keep RFQ item 6 (maximum service temperature in writing).

---

## 1. JLCCNC machining: what could be confirmed

| Question (lid 12.3 item 2 and the task) | What the web shows | Source | Status |
|---|---|---|---|
| Plastics offered | ABS, FR4, nylon PA6, PC, PMMA, POM, Bakelite (home page); PC, PMMA, POM, Bakelite (cnc-machining page) | [web: jlccnc.com, jlccnc.com/cnc-machining, Q4, Q23] | Confirmed list |
| **PEEK stocked?** | Not in either list. A JLCCNC blog compares PEEK with POM in a table; a JLCCNC FAQ text calls PEEK a high-heat material; neither offers it | [web: Q4, Q21, Q22] | **Not offered as far as JLCCNC's own lists show** (R1 had it as [memory, check]) |
| PTFE | "JLCCNC does not currently offer PTFE CNC machining" | [web: jlccnc.com/blog/ptfe-cnc-machining-guide, Q21] | Confirmed: no |
| Acetal: copolymer or homopolymer, bar or plate sizes | "commonly used acetal grades"; no grade, no stock sizes | [web: jlccnc.com/blog/acetal-pom-plastic-guide, Q3] | **Not found.** Ask, and write "POM-C (acetal copolymer)" on the drawing |
| Aluminium 6061, stainless 304 | 6061 and 7075; SUS304 (no 316 in the list) | [web: Q4, Q23] | Confirmed |
| PEEK elsewhere in the same group | JLC3DP prints PEEK and PEKK (Intamsys, FDM) | [web: jlc3dp.com news, Q22] | Printing, not machining; an FDM ring will not hold ±0.05 mm [memory, check] |
| Anodising kinds | Anodising (Type II) and hardcoat anodising; "Bead blasting + Hardcoat anodizing" is an option; no electroplating | [web: jlccnc.com/cnc-machining, jlccnc.com/blog/surface-treatment-technologies, Q2, Q20] | Confirmed |
| Colours | Black most common; blue, red, gold, bronze; colour varies batch to batch | [web: jlccnc.com/blog/how-to-anodize-aluminum, anodized-aluminum-colors, Q2] | Confirmed |
| Coating thickness | About 0.008 mm clear, about 0.015 mm coloured (JLC3DP answer, Jan 2024); Type II 5 to 25 µm and hardcoat 25 to 75 µm (JLCCNC blogs); coating grows about half outward, half inward | [web: jlc3dp.com help 227, jlccnc.com/blog/black-anodizing-aluminum, Q2, Q17, Q20] | Confirmed as JLC's statements (blog ranges, not an order spec) |
| **Bead blasting** | Offered; **applied by default (mesh 120) when anodising is chosen**, unless the remarks say otherwise | [web: JLCCNC surface-treatment help page, Q5] | Confirmed |
| Blasting and thin walls, threads | Blasting can deform thin walls (walls over 1.5 mm suggested when blasting); media may lodge in threads smaller than M5 | [web: jlccnc.com appearance-standard-guidelines, Q5] | Confirmed |
| Threads and fits masked from anodising? | No JLCCNC statement found | - | **Not found.** Trade practice: mask threads for hardcoat [web: Q5]; ask JLCCNC |
| Tolerance classes | ISO 2768-m by default when no class is given; ±0.1 and ±0.02 mm possible by geometry | [web: jlccnc.com capabilities, help article, Q8] | Confirmed (as R1) |
| What a drawing must carry | Tick the threads option; 2D drawing with the exact thread (pitch, depth, type); model tapped holes at tap-drill size (example Ø6.8 for M8 × 1.25); custom threads: a clear note or contact support | [web: jlccnc.com ordering guidelines, Q6, Q14, Q17] | Confirmed. How the PDF is attached (which button) was not seen |
| Minimum wall | Metal about 0.8 mm, plastic about 1.5 mm, "a design-review starting point, not a hard cutoff", depending on wall height and support | [web: jlccnc.com/blog/cnc-machining-design-limitations, Q8, Q15] | Confirmed as guidance |
| Largest milled part | 950 × 560 × 120 mm "for selected 3-axis set-ups" (capabilities page) and 1,100 × 600 × 500 mm (ordering guidelines and a Feb 2025 help article) | [web: Q8] | The two pages still disagree (as R1). The seat-ring plate 340 × 340 × 12 fits either |
| Largest turned diameter | Not stated | [web: Q7] | **Not found.** Matters for the Ø155 cap and the Ø152 nozzle rings: they can also be milled on the 3-axis machine |
| Undercuts, T-slot, keyseat | Blogs describe T-slot and keyseat cutters for hidden undercuts; deep slots reduce tool access | [web: jlccnc.com/blog/t-slot-milling, undercut-machining, Q9] | Known to JLCCNC; acceptance of the nut's 1.6 mm slot only by quote |
| Non-standard thread M87.6 × 1.5 | Thread milling makes "custom or non-standard thread forms"; custom threads need a note or support | [web: Q14] | Possible in principle; **no stated diameter or pitch limit**. Ask in the quote |
| 4-axis (radial holes in a tube) | "3-, 4- & full 5-axis CNC milling" on the home page; 4-axis indexes round a cylinder | [web: jlccnc.com, jlccnc.com/blog/4-axis-cnc-machining, Q10] | Offered; radial Ø2 H7 holes specifically: by quote |
| Inspection reports | Blog: "customers may request a full dimensional report or a report covering specific key characteristics" | [web: jlccnc.com/blog/cmm-inspection, Q11] | **Not confirmed as an order option** or price |
| How thin floors or walls are reviewed | Blogs on thin walls and aluminium deformation (residual stress and clamping; first piece, CMM, correct the program); no page on the engineers' review of an upload | [web: Q15] | Not found |

## 2. JLCCNC sheet metal

| Question | What the web shows | Source | Status |
|---|---|---|---|
| Materials and thicknesses | Aluminium 5052, stainless 304, stainless 201; 0.5 to 6.0 mm | [web: jlccnc.com/capabilities/sheet-metal-fabrication, Q12] | Confirmed (as R1). The exact steps between 0.5 and 6.0 were not listed |
| Laser tolerance | Cut ±0.1 mm (by material and thickness); punched holes ±0.1; bends ±0.3 | [web: Q12] | Confirmed (R1 had ±0.1 to 0.2 from memory) |
| Smallest hole | 1 mm and at least half the thickness | [web: Q12] | Confirmed |
| Longest part | 800 mm | [web: jlccnc.com help article, Q12] | Confirmed |
| Countersinks | No JLCCNC statement; a user asked whether countersinks in a STEP are made and priced (no answer seen) | [web: jlcpcb.com help answer 902, Q13, Q16] | **Not confirmed.** Another shop (PCBWay, not JLC) limits a countersink to about 60 to 70 % of the thickness [web: Q16] |
| Finishes on sheet | One JLCCNC page: anodising, hardcoat, conductive anodising, powder coat, brushing, silkscreen; the 5052 product page: powder coat, silkscreen, laser marking | [web: jlccnc.com news and sheet-metal page, Q18] | **The pages disagree.** Check the quote tool before relying on anodised sheet parts |

## 3. What the JLC findings mean for each made part of the lower lid

| Part [lid 2.1] | What the lid document asks | What the web says | What to put on the order or drawing |
|---|---|---|---|
| M-D02 seat ring, 6061, Ø329 from 340 × 340 × 12 plate | "Bead blast and clear anodise"; web 1.0, wall 1.2 × 8.5, 12 × M3 tapped 8 deep | Default blasting on anodised parts; blasting can deform walls under about 1.5 mm; media can lodge in threads under M5 [web: Q5]. Size fits the milling envelope [web: Q8]. Metal 0.8 mm is a starting point, not a rule [web: Q15] | **"Clear anodise (Type II), NO bead blasting"** in the CNC remarks. A note: "M3 threads: chase after anodising" (or ask JLCCNC to mask them). In the quote message ask whether they accept the 1.0 web over Ø329 and how they will hold it flat (lid R-3) |
| M-D05 top ring, 6061, 2.0 thick, 12 countersinks to Ø6.4 | Heads flush | ISO 10642 M3 dk theoretical 6.72, actual 5.54 to 5.81, k max 1.86 [web: Q56]. Countersinks on laser-cut sheet not confirmed [web: Q13, Q16] | Machined, not sheet. Countersink **Ø6.9 × 90°** for flush heads (cone 1.75 deep, 0.25 mm of Ø3.4 left: calc), or keep Ø6.4 and accept heads 0.16 mm proud. No bead blasting |
| M-H01 hub and M-H02 nut, 6061, black anodise, M87.6 × 1.5 with ±0.10 mm on the pitch diameter | Cut thread, anodised | Custom threads by thread milling, with a note or a message [web: Q14]; black is the usual colour; Type II 5 to 25 µm [web: Q17] | Thread called out in full on both drawings ("M87.6 × 1.5 - 6g, pitch dia reduced 0.10 for anodising" and the 6H equivalent) with a note "custom thread: please confirm". **"Black anodise Type II (not hardcoat), no bead blasting."** The 0.10 allowance is enough for Type II (section 4.1) |
| M-H02 nut, L-slots with a Ø6 × 1.6 keyseat cutter | The one undercut | T-slot and keyseat cutters are in JLCCNC's own guides [web: Q9] | Ask in the quote; the lid document's fall-back (windows through the ring) stands |
| M-C01 cap with chimney, from bar Ø155 × 40, 3 radial Ø2 H7 holes | Turned and milled, 4th axis | 4-axis offered [web: Q10]; largest turning diameter not found [web: Q7] | "3 radial holes Ø2 H7" on the drawing. If turning Ø155 is refused, it is a 3-axis milled part from plate |
| M-C02 / M-C02b nozzle rings, Ø152 | PEEK natural, POM-C second | **No PEEK at JLCCNC** (two material lists) [web: Q4, Q23]; POM listed; acetal grade and stock size not stated [web: Q3] | Order POM at JLCCNC and write "POM-C (acetal copolymer), black or natural". For gas tests, the same drawing to a PEEK shop (Xometry, Protolabs, Hubs, Fictiv, RapidDirect list natural PEEK [web: Q1, Q72]); price and lead time UNCONFIRMED |
| M-C04 frame and M-K01 basket, 6061, 1.0 mm walls and 0.8 mm webs | Clear anodise | Default blasting; thin walls deform under blasting [web: Q5] | **"Clear anodise, NO bead blasting"** on both |
| M-K02 mesh retainer, 304 0.5 mm laser cut | Split ring 3.0 wide | 304 at 0.5 mm offered; holes ≥ 1 mm and ≥ ½ t [web: Q12] | As drawn |
| M-X01, M-X03 (5052 1.5), M-X06 (304 2.0), M-X07 (5052 2.0) | Laser cut | All inside 0.5 to 6.0 mm, ±0.1 mm, 800 mm [web: Q12] | As drawn; the dome gauge's ±0.1 is fine against the dome's ±2.0 |

### 3.1 Is the 0.10 mm thread allowance enough after anodising? (calc)

Rule used [memory, check]: about half the oxide grows outward; on a 60° thread the pitch diameter changes by about four times the outward growth.

| Coating | Outward growth | Change of pitch diameter per part | Against the 0.10 mm allowed |
|---|---|---|---|
| 8 µm (JLC clear) | 4 µm | 0.016 mm | ample |
| 15 µm (JLC coloured, black) | 7.5 µm | 0.030 mm | ample |
| 25 µm (top of Type II) | 12.5 µm | 0.050 mm | enough |
| 50 µm (hardcoat) | 25 µm | 0.100 mm | used up |
| 75 µm (thick hardcoat) | 37.5 µm | 0.150 mm | binds |

So the lid document's choice is sound for Type II and wrong only if someone picks hardcoat. The trade source [web: Arbiser Machine blog, Q17] puts the coating build-up on threads at about 0.0006 to 0.0008 in (15 to 20 µm); the snippet does not say whether that is per flank or on the diameter. Either way it is inside the 0.10 mm allowance (60 to 80 µm on the pitch diameter if it is per flank).

---

## 4. Bought parts of the lower lid

Every row is in `R9_parts.csv` with its link, the price seen and what is not confirmed. "Rating" is as the seller states it.

### 4.1 First choices

| No. | Part | Listing (seller, part number) | Exact size | Rating as stated | Price seen | Confirmed / not |
|---|---|---|---|---|---|---|
| **BP-43** | Rim edge tube S3 | **Zoro Select "FDA and 3A Silicone Tubing, Clear", ZUSA-HT-3667** (Zoro G600436688) | 4 mm ID × 6 mm OD, 10 ft (3.05 m) | -80 to 420 F (216 C); Shore A 70; FDA, NSF 51, 3-A 18-03 | $16.65 | Size, hardness, rating, standards [web: Q73]. Stock not seen. 70A meets the lid's 60 to 70A |
| BP-43 alt | same | McMaster high-temperature silicone tubing, white, part seen as "3184K29" (number may be cut short) | 4 × 6, 1 mm wall | FDA; 50A; -90 to 390 F on one page, -60 to 350 F on another | not seen | Part number and rating UNCONFIRMED [web: Q27, Q29]. Softer (50A) and rated under 200 C: second choice only |
| BP-43 alt | same (UK) | Polymax black silicone tubing 4 × 1 × 6 (datasheet 3044047) | 4 × 6 | -40 to 200 C; Shore A 60; platinum; FDA, WRAS, NSF | not seen | [web: Q30] |
| **BP-44** | Nozzle-ring pads S4 | **uxcell silicone tube 2 mm ID × 3 mm OD** (Walmart, 16 ft; Amazon-mirror desertcart 280960591) | 2 × 3, 0.5 mm wall | -60 to 220 C (mirror listing); **no food statement** | $6.99 (16 ft, Walmart) | Size exists [web: Q28]. Food grade, hardness and tolerance NOT confirmed. No named maker sells a food-grade 2 × 3 (Zoro and McMaster stop at 2 × 4; Polymax's platinum range starts at 3 mm ID [web: Q29, Q31, Q32, Q74]). Acceptable for P1 because the pads sit on the fresh-air side and P1's food is not eaten (ruling 8.12); measure OD 3.0 ±0.15 |
| BP-44 | REJECT | "Antrella silicone tube food grade 2mm ID × 3mm OD" (Amazon mirror) | 2 × 3 | "200 C" | - | Its own page gives the material as PVC/silicone; reviews dispute it [web: Q26] |
| **BP-45** | G2, G6, G7, G8 (0.8 mm) | **McMaster 86465K21** Extreme-Temperature Silicone Rubber, translucent | 1/32 in × 12 × 12 in, **±0.007 in (±0.18 mm)**, 50A | -80 to 400 F (204 C); FDA 21 CFR 177.2600 | not seen | [web: Q33]. Best tolerance found: use for G2 (it enters the float stack) |
| BP-45 alt (260 C) | same | **Zoro Select red silicone sheet 60A, BULK-RS-S60-50** (G9724723) | 1/32 × 12 × 12 in | **max 500 F (260 C)**; "Food Grade"; family cites FDA 177.2600, ASTM D2000 GE 607 | $11.25 | [web: Q80, Q33]. Tolerance not seen. The only 260 C food-grade sheet found |
| BP-45 alt | same | Zoro Select semi-clear FDA 60A, BULK-RS-S60CLRFDA-8 (G7808961) | 1/32 × 12 × 12 in, **0 to +0.016 in (0 to +0.41 mm)** | -80 to 450 F (232 C); FDA | not seen | [web: Q33]. Its tolerance is five times the ±0.08 the lid document assumes |
| **BP-08** | S2 and G1 (1.6 mm) | **Zoro Select semi-clear FDA 60A, BULK-RS-S60CLRFDA-9** (Zoro G7806539; Motion 11462820) | 1/16 × 12 × 12 in, **±0.011 in (±0.28 mm)** (Motion) | -80 to 450 F (232 C); FDA (P04) | $11.65 (P04); Motion list $39.37 | Confirms P04 [web: Q34]. Tolerance ±0.28, not ±0.15 as lid 7.4 |
| **BP-07** | Pan ring S1 (2 mm) | **RS PRO White Silicone Rubber Sheet 1 m × 1.2 m × 2 mm, RS 205-543** | 2 mm, 1,000 × 1,200 | -60 to +230 C; "FDA and EC compliance for food and pharmaceutical use" (summary) | not seen | [web: Q35]. Regulation number not on this listing; other RS PRO sheets cite FDA 177.2600 and EC 1935/2004. US availability UNCONFIRMED (as R2) |
| BP-07 (US, 1.6 mm) | S1 if 1.6 mm is accepted | Zoro semi-clear FDA 60A 1/16 × 36 × 24 in, BULK-RS-S60CLRFDA-58 (G7806624) | 1.6 × 914 × 610 | 232 C class | not seen | [web: Q34]. Thinner than the ruled 2.0 mm |
| BP-07 (260 C) | S1 at 260 C | **Not found** in 1.5 to 2 mm at 350 mm or more. McMaster's red FDA 500 F sheets were seen only in 1/32 and 1/2 in | - | - | - | [web: Q36, Q37] |
| **BP-46** | Basket cord S5 (2.0 mm) | **Zoro Select silicone round cord 2 mm × 100 ft, 70A, red, ZUSA-RC-330** (G502584425) | 2.0 mm | -80 to 450 F (232 C); FDA 177.2600 | not seen | [web: Q40, Q76]. **Avoid the blue 2 mm cords (ZUSA-RC-1612, -1675): -55 to 350 F (177 C)** |
| BP-46 short | same | USA Industrials FDA silicone cord stock 2 mm × 25 ft, ZUSA-RC-1457 | 2.0 mm, 70A | FDA; temperature not shown | $21.25 | [web: Q38, Q76] |
| BP-46 (4 mm) | Plug in the tube joint | Zoro Select silicone round cord 4 mm × 36 in, 70A, ZUSA-RC-1701 (G502585361) | 4.0 mm | FDA 177.2600; temperature not shown | $13.89 | [web: Q39]. Second: Polymax FDA solid silicone cord 4 mm, 60 ShA, per metre, GBP 3.59 to 4.31 |
| **BP-47** | Ear pins | **McMaster 91585A186**, 18-8 dowel pin, ISO 2338-m6, pack of 100 | **2 × 4 mm** (Ø +0.002 to +0.008) | - | not seen | [web: Q42]. **2 × 3 mm m6 NOT found** [web: Q43]. Second: Westfield Fasteners A1 2 × 4 m6; Olander .2R4DOWS M6 [web: Q41] |
| BP-47 alt | Slotted spring pin | Zoro Select A2 stainless, ISO 8752, 2 × 6 mm, pk 25 (M514280200006, G3416467) | 2 × 6 | - | not seen | [web: Q44]. 2 × 4 only in plain steel |
| BP-47 alt | Grooved pin | Accu HPGP-2-8-A2 (DIN 1473, A2) | 2 × 8 | - | not seen | [web: Q79]. 2 × 4 only in steel (Aspen) |
| BP-47 alt | M2 low-head screw | Aspen M2 × 4 ISO 7380-1 A2 button head (head 3.8 mm); Accu NBK-SSTS-M2-4 ultra-low Torx (head 4 × 1.2) | M2 × 4 | - | not seen | [web: Q78]. An M2 thread in the 1.5 mm chimney wall has about 3.7 turns (pitch 0.4, calc), but it adds a tapped hole and a head that must clear the bayonet slot: the pin is simpler |
| **BP-49** | Pins and magnets in aluminium | **LOCTITE 648**: operating -55 to 180 C | bottle | 180 C (Henkel pages) | not seen | **Confirmed** [web: Q45]. No food-contact statement found |
| BP-49 for gas | same | **LOCTITE 620** High Temperature Retaining Compound: -55 to 230 C (US and JP pages; one region says 200 C); fills 0.15 to 0.25 mm gaps | bottle | 230 C | not seen | [web: Q46]. Better choice: P1_gas_thermal puts the pins and magnets at 160 to 166 C on a medium flame, 14 to 20 K under 648's limit |
| BP-49 epoxy | Amazon-class two-part epoxy | **J-B Weld Original** (SKU 8265S) | twin tubes | 550 F / 288 C (maker FAQ); **"not rated food-safe"** (maker FAQ) | not seen | [web: Q47]. Wikipedia gives 500 F constant. Higher-grade: Master Bond EP45 (-80 to +500 F), Aremco-Bond 805 (to 300 C) [web: Q48] |
| **BP-11** | Cartridge magnets | **K&J Magnetics D21SH**, N42SH, 1/8 × 1/16 in, pack of 10 | 3.18 × 1.59 mm | max 150 C (302 F) | $1.68 each for 1 to 24 (cached page) | [web: Q49]. **`bought_parts.csv` names D41SH (1/4 × 1/16 in): wrong size** |
| BP-11 hot | same, 300 C | **First4Magnets samarium-cobalt disc 1/8 in × 1/16 in, F332SC** (0.42 lb pull) | title 1/8 × 1/16 in, but the page's metric option reads 3 × 2 mm | up to 300 C | $23.40 (pack size not clear) | [web: Q50]. Thickness and pack size UNCONFIRMED. **No UH or EH neodymium disc of this size was found** [web: Q51, Q52] |
| **BP-17** | Rim screws | **RS PRO hex socket countersunk M3 × 10, ISO 10642, A2, RS 232-8366** (bags or boxes of 50) | M3 × 10; dk theoretical 6.72, actual 5.54 to 5.81, k max 1.86, 2 mm hex | - | not seen | [web: Q53, Q56]. Second: bolts.co.uk SKMCA203010 (DIN 7991 A2, pack of 100). Amazon-class: uxcell M3 × 10 flat head socket cap 304, 100 pack (Walmart). No Amazon page was returned |
| Set screws | M3 and M4 flat point | Aspen ME263-305X4 (M3 × 4 DIN 913 / ISO 4026 A2); Accu SSF-M3-3/5/6-A2, SSF-M4-4-A2 | M3 × 4; M4 × 4 | - | not seen | [web: Q55]. **Brass-tipped stainless M3/M4: not found** (only alloy-steel brass-tip M3 × 8, Zoro G606334209 [web: Q54]) |
| **BP-21** | Food-grade silicone adhesive | **Momentive RTV108** | tube / cartridge | -60 to 204 C continuous, 260 C intermittent; FDA 21 CFR 177.2600; NSF/ANSI 51 | $10 to 15 (P04, not re-seen) | **Confirmed** [web: Q57] |
| BP-21b | S1 bond on gas | **Momentive RTV106** (red) | 2.8 oz tube RTV106-2-80Z | to 260 C (500 F); FDA 177.2600, NSF 51; 3 days to full cure | not seen | [web: Q77]. Whether 260 C is continuous: not stated |
| Grease | Thread of the hub and nut | **Super Lube 21030** Multi-Purpose Synthetic Grease with Syncolon (PTFE), 3 oz (Zoro G5124366) | tube | -45 to +450 F (232 C); NSF H1; "no silicone" (maker TDS) | not seen | [web: Q58]. Second: LOCTITE LB 8014 food-grade anti-seize, NSF H1 No. 123004, -30 to 400 C (Zoro G4214917) [web: Q59] |
| Polariser | Temper check of each dome | **Edmund Optics XP40HT-40 high-temperature linear polarizing film, 150 × 150 mm (#53030)**; 100 × 100 (#45854) | sheet | - | not seen | [web: Q61]. Cheaper: Flinn Scientific AP8913, 5-5/8 × 6 in laminated. Two pieces needed |
| Pin gauges | Slot and nozzle checks | **Vermont Gage Class ZZ minus pin set 1.31 to 4.99 mm, 102400200** (Zoro G0017357) | set | - | not seen | [web: Q62]. Singles seen only for 1.45 mm minus (112401450) and 2.00 mm plus (112102000). The 0.8 mm gauge of step 8 is not in this set |
| Feeler gauges | Rim and post checks | **Draper 51720** 32-blade combination set, 0.03 to 1.0 mm | set | - | not seen | [web: Q63]. Second: Vogel 411011 (0.03 to 1.00 mm, 32 blades) |

### 4.2 What the listings change in the lid document

- **The float stack of the nozzle ring (lid 7.2) used G2 at ±0.08 mm (0.10 with squeeze).** With McMaster's ±0.18 the worst case becomes about 0.89 mm, with Zoro's 0/+0.41 about 1.10 mm, against ±0.85 mm of pad travel (calc: 0.79 − 0.10 + 0.20 = 0.89; 0.79 − 0.10 + 0.41 = 1.10). The root-sum-square stays well inside. Because the sheet is one piece, measuring it on arrival turns its tolerance into a known offset: add "G2 sheet measured, 0.75 to 0.90 mm" to the arrival checks, or cut G2 from the McMaster sheet.
- **The seat plane (lid 7.4) used S2 at ±0.15 mm.** The Zoro sheet is ±0.28 mm. The founder measures S2 anyway when choosing it per dome (lid 11.1); the formula should use the measured sheet thickness, not 1.6.
- **The S4 pad tube's tolerance (lid 7.2: Ø3.0 ±0.10) has no source:** the only 2 × 3 tube found is a no-name listing. Measure it; the kitchen-scale check of step 9 stays the real test.
- **Hardness of S3:** the first-choice tube is 70A, the top of the lid's 60 to 70A. A stiffer tube gives more clamp force (lid R-4 already accepts ±50 %).
- **S5 cord rating:** buy the red 450 F grade; the blue metal-detectable 2 mm cord is rated 177 C, only 11 to 17 K over the 160 to 166 C the gas study gives for the cartridge [gas].
- **BP-47 length:** 2 × 4 mm is the stocked m6 size; 2 × 3 m6 was not found (Fabory's ISO 2338 m6 A1 family starts at 2 × 5 in the snippet; Vital Parts makes A1 pins from 1 mm dia, lengths not confirmed [web: Q81]). In lid 4.5 the pin stands 1.1 mm proud of the chimney wall (r 33.75 to 35.25), so a 3 mm pin already ends 0.40 mm inside the bore, in the 0.8 mm carbon wrap G8. **A 4 mm pin ends at r 32.35: 1.40 mm inside the bore, through the wrap and about 0.6 mm into the cored carbon plug (r 33.0)** (calc). It would crush the brittle honeycomb as the carbon is pushed in. Choices for the designer: a blind or stepped hole that stops the pin; pins cut to 3 mm (ask a pin maker such as Fabory or Vital Parts for 2 × 3 m6 A1); or a 0.6 mm flat on the carbon plug. Not resolved here.
- **Thread grease (lid R-8):** replace "silicone grease" with a silicone-free PTFE food-grade grease (Super Lube 21030 class). Silicone grease is contraindicated on silicone rubber [web: Polymax, DuPont Molykote 55, Wikipedia, Q60], and the thread runs against G1, G2 and the centring band G6.

---

## 5. Tempered glass lids: what adds to R4

| Question | What the web shows | Source | What it means |
|---|---|---|---|
| Do lid makers sell bare glass (no band, no knob hole)? | Meanco: lids "available for round, square, rectangular and oval", float glass, **stainless rim optional** (SUS201, 202, 301, 304); "Steam Vent: Can Be Required" | [web: meancoglass.en.made-in-china.com product abfENgHVvSGT, Q64] | Rim and vent are options, so bare glass with no knob hole is a normal request. No maker was seen selling bare lid glass as a standard item |
| | Silicone-rim lid makers fit their own rim on bare-edged glass (Master Xiao: special shapes and silicone-rim lids) | [web: masterxiao.en.alibaba.com profile, Q67] | A silicone-rim maker already makes unbanded glass: a good third RFQ address (as the RFQ says) |
| | A wholesale listing asks the buyer for "the type, color, thickness, quantity, **edge of the glass** and if you need deep processing" | [web: china.org.ru product 1601035834029, Q71] | The edge is a spec item the factory expects you to state: keep RFQ item 4 and its request for a section sketch |
| Tempering a large centre hole | No maker states a hole range or limit. Architectural guidance: hole diameter at most one third of the narrowest dimension; hole edge at least 2t from the glass edge (EN 12150-1); holed glass at least 8 in (203 mm) wide | [web: Tecnoglass "Holes and notches", glassonweb near-edge-holes paper, Viracon, Q68] | 92/281 = 0.327 meets the flat-pane rule (calc). These rules are for flat architectural panes; no rule for domed lids was found. The RFQ's question a ("largest hole you can temper") stays essential |
| Thicknesses offered | **Shixing profile: "glass thicknesses can be 3mm, 4mm and 5mm"**; a wholesale listing: 3.2, 3.4, 3.6, 4 mm; 28 cm lids mostly 4 mm (Jieyang, Misen); Meanco high domes 5 mm (R4) | [web: shixingcn.en.alibaba.com, china.org.ru listing, Q71]; [R4] | 3.0 mm exists at the factory R4 ranks first: ask it first (lead ruling 1) |
| Usual height of 28 cm "high dome" lids | Le Creuset 28 cm glass lid: total height 83 mm, 820 g; Rösle 28 cm (Art. 96064): 100 mm, functional diameter 278 mm; AMT 28 cm: 280 × 280 × 80 mm; Ballarini universal domed 28 cm: 290 × 290 × 115 mm; Riess "high" 28 cm: 84 mm (R4) | [web: lecreuset.com.hk, roesle.com, tafelberg.co.za, ggmgastro.com, Q66]; [R4] | All are overall heights with the knob; the glass rise is not stated anywhere. Our 72.8 mm full-cap height sits inside this family. Le Creuset's 820 g for a 28 cm lid with knob and band suggests glass of about 4 mm (est.) |
| Stated temperature of tempered lids | Rösle: tempered **soda-lime, rated to 180 C**; Riess T-type lid: oven-safe to 220 C; AMT: 240 C | [web: roesle.com, riess.at, tafelberg.co.za, Q66, Q70] | Lower than the "about 250 C" in R4 and lid 8. Medium gas (outer glass 154 C) is inside all; a high flame (215 C) is not inside the 180 C class. Get the factory's figure in writing (RFQ item 6) |
| Limit on dome depth | Not found | - | Ask with the RFQ (question c already asks for their high-dome section) |
| How the edge is ground before the band | Process listed as "cutting, grinding, cleaning, high-temperature heating treatment, edge wrapping" (C-type lid); edges ground and polished BEFORE tempering; edging after tempering weakens or breaks the glass | [web: en.yiwugo.com 925063358, insights.made-in-china.com, Scientific American, Q67, Q69] | Confirms that the edge is ground on the flat blank before bending and tempering, as the lid document assumes (edge square to the glass). **No source names the profile (flat, C, pencil) used under a band.** Keep the RFQ request for the edge section |
| How a lid is formed and tempered | Patent EP0173418B1 "Method of making a tempered glass lid" (and JPS6158827A): a cut sheet is heated until soft, formed with a recessed centre, then cooled in two stages with atomised water and cool air for an even quench of the curved lid; the metal ring and knob are fitted after; lids pass a water-shower temperature-difference test | [web: patents.google.com, Q69] | Bending and tempering happen in one heat; the hole must be cut before (as R4). Old patent: today's lines may differ |
| Band types (T, C, G, L) | Only "T-type = high rim" (Riess) seen; no definition of C, G, L | [web: riess.at, Q70] | Not needed: the RFQ asks for no band |

Nobody was contacted.

---

## 6. Confirmed, contradicted, not found

### 6.1 Confirmed (new or now web-backed)

1. JLCCNC machines 6061, 7075 and SUS304, and POM among plastics [web: jlccnc.com, jlccnc.com/cnc-machining, Q4, Q23].
2. JLCCNC anodises aluminium (Type II in black, red, gold, blue, bronze; hardcoat; bead blasting plus hardcoat) and offers no electroplating [web: Q2, Q20].
3. Anodising selected means bead blasting (mesh 120) unless the remarks say no [web: JLCCNC surface-treatment help page, Q5].
4. JLC's coating thickness: about 8 µm clear, 15 µm coloured [web: jlc3dp.com help 227, Q2]; JLCCNC blogs: Type II 5 to 25 µm, hardcoat 25 to 75 µm [web: Q17, Q20].
5. Untoleranced dimensions are made to ISO 2768-m; threads are specified on the 2D drawing; custom threads need a note or a message [web: Q6, Q8, Q14].
6. 4-axis and 5-axis milling are offered [web: jlccnc.com home page, Q10].
7. Sheet metal 5052, 304, 201 at 0.5 to 6.0 mm, cut ±0.1 mm, bends ±0.3 mm, holes ≥ 1 mm and ≥ ½ t, 800 mm long [web: Q12].
8. Loctite 648 operates -55 to 180 C [web: henkel-adhesives.com, Q45]; Loctite 620 -55 to 230 C [web: Q46].
9. RTV108: 204 C continuous, 260 C intermittent, FDA 21 CFR 177.2600, NSF/ANSI 51 [web: Knowde TDS, Techsil, Momentive sheet, Q57].
10. K&J D21SH is a 1/8 × 1/16 in N42SH disc rated 150 C, sold in 10s [web: kjmagnetics.com, Q49].
11. Food-grade (FDA, NSF 51, 3-A) 4 × 6 mm silicone tube, 70A, 216 C, exists as a stocked listing (Zoro ZUSA-HT-3667) [web: Q73].
12. 0.8 mm and 1.6 mm FDA silicone sheets in 12 × 12 in exist at Zoro and McMaster, at 204 to 260 C [web: Q33, Q34, Q80].
13. 2.0 mm and 4.0 mm FDA silicone cords exist (Zoro ZUSA-RC-330 red 2 mm at 232 C; ZUSA-RC-1701 4 mm) [web: Q39, Q76].
14. 2 × 4 mm 18-8 ISO 2338-m6 dowel pins exist (McMaster 91585A186) [web: Q42].
15. Shixing states 3, 4 and 5 mm lid glass [web: Q71]; Meanco makes the rim optional [web: Q64].
16. Silicone grease is contraindicated on silicone rubber; PTFE grease is the usual substitute [web: Polymax, Molykote 55, Q60].

### 6.2 Contradicted (the web says otherwise)

1. **Lid 2.1 and 12.2 item 4 ("PEEK if JLCCNC stocks it"), R1 2.1 ([memory, check]):** PEEK is not in JLCCNC's material lists [web: Q4, Q23]. In practice the JLCCNC nozzle ring is POM; ruling 4's condition is not met.
2. **Lid 2.1 M-D02 finish "bead blast and clear anodise"** (and the default for M-K01, M-C04): JLCCNC's own guide warns against blasting walls under about 1.5 mm and threads under M5 [web: Q5]; the seat ring has a 1.0 mm web, a 1.2 mm wall and M3 threads.
3. **Lid 4.2 "countersunk 90 degrees to Ø6.4 (heads flush)":** ISO 10642 M3 heads are 6.72 mm at the theoretical edge [web: Q56]; the heads stand 0.16 mm proud (calc).
4. **`bought_parts.csv` BP-11 "D41SH, 1/4 x 1/16 in":** the lid uses Ø3.18 × 1.59 mm in a 3.25 mm pocket; the K&J part of that size is D21SH [web: Q49].
5. **Lid 2.3 BP-47 "Ø2 m6 × 3":** not found as a stocked size; 2 × 4 is [web: Q42, Q43, Q81].
6. **Lid 7.2 and 7.4 sheet tolerances (G2 0.8 ±0.08, S2 1.6 ±0.15):** listings state ±0.18 or 0/+0.41 mm for 0.8 mm, and ±0.28 mm for 1.6 mm [web: Q33, Q34].
7. **Lid 12.1 R-8 "a drop of silicone grease":** silicone grease should not be used on silicone rubber [web: Q60].
8. **R4 2.1 and lid 8 "tempered soda-lime about 250 C":** makers state 180 C (Rösle), 220 C (Riess, oven) and 240 C (AMT) for their tempered lids [web: Q66, Q70]. Not a design error (the medium-flame glass is 154 C), but the high-flame row of lid 8 ("215 C, still inside") is not inside a 180 C rating.
9. **R1 section 5, rows 2, 11 and 12 ("laser profile ±0.1 to 0.2 [memory]"):** JLCCNC states ±0.1 mm [web: Q12] (tighter: a confirmation, listed here because R1 was wider).
10. **R1 2.1 "Anodising, bead blasting: not seen":** both are now seen, plus hardcoat (an addition rather than a contradiction).
11. **R2 section 4 / BP-09 cord "1/8 in, 70A, FDA" is fine, but the lid's 2 mm cord at Zoro in BLUE is rated only 177 C** [web: Q40], under the "200 C or more" the lid table assumes for S5.

### 6.3 Not found

1. A JLCCNC statement on PEEK (yes or no in words), on acetal copolymer versus homopolymer, and on bar or plate stock sizes.
2. JLCCNC's largest turning diameter; whether the 950 × 560 × 120 or the 1,100 × 600 × 500 mm envelope applies.
3. JLCCNC's rule on masking threads or fits from anodising; whether threads are chased after anodising.
4. JLCCNC inspection reports as an orderable option, and their price.
5. Countersinks on JLCCNC laser-cut sheet.
6. How JLCCNC reviews thin floors and walls on an upload (only blogs).
7. The button or field where the PDF drawing is attached (the guideline only says "upload a 2D drawing").
8. A food-grade 2 × 3 mm silicone tube from a named maker; its hardness.
9. A 2 × 3 mm m6 stainless dowel pin; a 2 × 4 mm A2 slotted spring pin; a 2 × 4 mm stainless grooved parallel pin.
10. An UH or EH neodymium disc of 1/8 × 1/16 in (or 3 × 1.5 mm); the true thickness and pack size of the First4Magnets SmCo disc.
11. A 260 C food-grade silicone sheet of 1.5 to 2 mm at 350 mm or more.
12. Stainless brass-tipped M3 or M4 set screws.
13. Any Amazon product page (the search returned none for any part; only Amazon-mirror pages on desertcart).
14. Any lid maker's limit on hole size or dome depth; the edge profile used under a band.
15. Prices for most industrial listings (McMaster, RS, Edmund) and current stock everywhere.

---

## 7. What to write on the JLCCNC order (for the founder, to paste)

**In the CNC remarks of every anodised part (M-D02, M-D05, M-H01, M-H02, M-C01, M-C04, M-K01):**
> Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: [clear / black]. Coating 8 to 15 µm.

**On the hub and nut drawings (M-H01, M-H02):**
> Custom thread M87.6 × 1.5, external 6g / internal 6H, pitch diameter reduced (external) / enlarged (internal) by 0.10 mm before anodising. Please confirm you can thread-mill this diameter and pitch. Type II anodise, not hardcoat.

**On the seat ring drawing (M-D02):**
> 12 × M3 tapped holes, 8 mm full thread: please mask or chase after anodising. Web 1.0 ±0.1 mm over Ø329: please confirm before machining.

**On the nozzle rings (M-C02, M-C02b):**
> Material POM-C (acetal copolymer). Rib height above the lip crest 2.00 ±0.05: please include this dimension in an inspection report if you offer one.

**Questions to send with the quote** (answers in writing): (1) Do you machine PEEK, natural, for a Ø152 × 7 mm ring? (2) Acetal: copolymer or homopolymer, and the stock you would cut a Ø152 ring and a Ø155 × 40 part from. (3) Largest diameter you turn. (4) Will you accept the nut's L-slots cut with a Ø6 × 1.6 keyseat cutter? (5) Three radial Ø2 H7 holes in a Ø70.5 tube: 4-axis? (6) Do you supply a dimensional inspection report, and at what price? (7) Do you mask threads during anodising?

---

## 8. Issues for the lead

Each is tied to a provisional ruling where one applies.

1. **Ruling 4 (PEEK if JLCCNC stocks it): the condition fails on the evidence.** JLCCNC's two material lists have no PEEK [web: Q4, Q23]; its group prints PEEK by FDM (JLC3DP), which cannot hold the ±0.05 nozzle [memory, check]. The gas study says acetal fails on a medium flame [gas]. Proposal: order both rings in POM at JLCCNC (induction tests); if gas runs are wanted, send the same drawing to one outside shop that lists natural PEEK (Xometry, Protolabs, Hubs, Fictiv or RapidDirect [web: Q1, Q72]), or ask JLCCNC question (1) of section 7 first. Price and lead time of an outside PEEK ring are UNCONFIRMED (est. $60 to $200 a ring and 1 to 2 weeks, est.).
2. **Ruling 5 (machined seat ring; web thickness to be confirmed):** the size fits JLCCNC's envelope [web: Q8]; 0.8 mm is JLCCNC's "starting point, not a hard cutoff" for metal [web: Q15], so the 1.0 mm web is not refused by any stated rule. **But the finish must change**: "bead blast and clear anodise" contradicts JLCCNC's own guide for thin walls and M3 threads [web: Q5]. Order "clear anodise, no bead blasting" (section 7). Same for the basket and the frame.
3. **Ruling 3 (float, springs, bayonet sound?): two bought-part facts weaken the float's worst case.** (a) G2's sheet tolerance is ±0.18 mm (McMaster) or 0/+0.41 mm (Zoro), not ±0.08: the worst-case float need grows from 0.79 to about 0.89 or 1.10 mm against ±0.85 of travel (calc); root-sum-square stays inside. Remedy: buy McMaster 86465K21 for G2 and measure it before cutting. (b) The 2 × 3 mm pad tube exists only as a no-name listing with no stated hardness or tolerance: the kitchen-scale check of step 9 is the only proof of the preload. (c) The 2 × 3 mm m6 ear pin is not a stocked size; the stocked 2 × 4 mm pin reaches 0.6 mm into the carbon plug unless the hole stops it (section 4.2). The ruling's "accepted IF sound" should wait for the designer's answer to (c).
4. **Ruling 1 (ask for 3.0 or 3.2 mm glass first): supported.** Shixing states 3, 4 and 5 mm lid glass [web: Q71]; a wholesale listing offers 3.2 mm. Nothing found contradicts it.
5. **Ruling 2 (68.3 ±2.0; S2 chosen per dome):** no web source gives a factory height tolerance (R4's ±1.5 to 2 is K09, LOW). The S2 choice formula should use the measured sheet thickness: S2 sheet is ±0.28 mm, not ±0.15 [web: Q34].
6. **Ruling 6 (no holes in the glass other than the centre): supported.** Vents and rims are listed as options [web: Q64]; no source suggests a holeless-but-for-centre lid is unusual.
7. **Ruling 7 (drum side with the upper lid):** `P1_architecture_r2.md` already puts the Hall element at r 32.75, z 11.7 (the lid's request) and makes the drum hooks of printed PA12 at z 1.95 to 2.95 (not bare aluminium) [`P1_architecture_r2.md`, interface tables: bayonet hooks and Hall switch rows]. The intake probe is an M-E04 board under the deck at about z 6.1 to 6.6 (the lid asked about z 7, 2 mm off the hub). Not checked further here.
8. **New: magnet temperature on gas.** In this size only SH (150 C) neodymium and samarium-cobalt (300 C, First4Magnets) were found; no UH or EH. If the gas runs keep the cartridge at 160 to 166 C [gas], buy the SmCo discs as well, after confirming their thickness (1.59 or 2.0 mm) because the pocket is 1.7 deep. SmCo gives less field (about 80 % of N42SH per the gas study, UNCONFIRMED); the Hall margin of lid 7.6 (2.2 to 4.3 times with the r 32.75, z 11.7 placement) can absorb that.
9. **New: retaining compound.** Loctite 648 is 180 C; Loctite 620 is 230 C in the same family [web: Q45, Q46]. On gas, use 620.
10. **New: rim screw heads.** With a Ø6.4 countersink the ISO 10642 heads stand 0.16 mm proud (calc from [web: Q56]). Either Ø6.9 countersinks (1.75 mm deep in 2.0 mm) or accept it. The top ring is above the glass edge, out of reach of pans, so this is about looks only.
11. **New: thread grease.** Replace silicone grease (lid R-8) with a silicone-free PTFE food-grade grease (Super Lube 21030, NSF H1, 232 C) [web: Q58, Q60].
12. **New: S1 at 260 C.** No 260 C food-grade sheet at 2 mm and ≥ 350 mm was found; the 230 C RS PRO sheet stays, as a consumable on gas (the gas study already says so). RTV106 (260 C, FDA, NSF 51) for the S1 bond on gas [web: Q77].
13. **New: glass ratings.** Makers state 180 to 240 C for their tempered lids [web: Q66, Q70]. Lid 8's "high flame 215 C: still inside" holds only if the factory states 220 C or more.

## 9. What I could not check

- **No page was opened** (two fetches refused; the tool stops after that). Every fact is search-result text. A snippet can be cut short (for example the McMaster tube part number "3184K29") or mix rows of one table.
- **No price at McMaster, RS or Edmund**, and no stock anywhere. JLCCNC prices: none.
- **No Amazon product page** was returned for any part: the Amazon route the founder prefers is unconfirmed for every part. desertcart pages are mirrors of Amazon listings, not Amazon.
- **The interface with the upper lid** was only read, not checked: drum hooks against the hub lugs, the 45 N bayonet load, the shadow gap and the intake probe's position belong to the lid checkers and the upper-lid engineer.
- **The silicone elements' forces** (tube 370 N, pads 10 N, cord pull-off 35 N) still rest on estimates: the listings give hardness at best, never a load curve.
- **Food contact of the retaining compounds and of the PTFE grease on a food surface:** no statement found for Loctite 648 or 620; J-B Weld says not food-safe; Super Lube is H1 (incidental contact only).

## 10. Files

| File | What |
|---|---|
| `proto/research/R9_lid_parts_and_jlc.md` | This report |
| `proto/research/R9_parts.csv` | 35 rows: each bought part's listings with size, rating, seller, part number, link, price seen, date and what is and is not confirmed |
| `proto/research/R9_search_log.txt` | All 81 queries (Q1 to Q81) with what each gave and which pages were refused |
| `proto/research/R9_WORKLOG.md` | Work log |
