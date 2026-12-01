# R14: PCBWay for the made parts (1 December 2026)

**Why:** the founder's instruction of 1 December: the made parts are ordered from PCBWay instead of JLC, because it is much
cheaper (the founder's claim; no price was seen here). Rulings: `../PROTO_BRIEF.md` section 10.50. Only the supplier changes,
not the design. The circuit boards are a separate job (`../pcb/PCBWAY_ORDER.md`); this file covers the printed, machined and
sheet parts.

**How this was researched, and what that means for you.** PCBWay's pages could **not be opened** from this machine (the
network refuses www.pcbway.com). Every PCBWay fact below was **read in a search result (page not opened)**: the search engine
quoted or summarised the page. Nothing here was checked on PCBWay's order form itself. So every word "on the form" is the
word PCBWay's own pages use, and it is **UNCONFIRMED that the form uses the same word**. `../VERIFICATION.md` ("PCBWay: check
before you pay") says what to look at on the form. Nineteen web searches were made; no product name, person's name or
address went into them. The machine-readable version of the tables is `R14_pcbway.csv`.

Abbreviations: (est.) = estimate. UNCONFIRMED = nobody has confirmed it. "search result" = read in a search result, page not
opened. S1 to S23 = the sources at the end.

## 1. What PCBWay offers (as its pages say)

### 1.1 3D printing

| Item | What PCBWay's pages say | Source | How confirmed |
|---|---|---|---|
| Processes | FDM, SLA, SLS, MJF, DMLS, PolyJet | S1 | search result |
| MJF nylon, material name | **"HP-PA-12"** (page "3D printing in HP-PA-12") | S2 | search result |
| MJF HP-PA-12: largest part | 380 x 380 x 280 mm | S2 | search result |
| MJF HP-PA-12: build time | 2 to 3 business days | S2 | search result |
| MJF HP-PA-12: strength | tensile 48 MPa, elongation at break 20 % (XY) | S2 | search result |
| MJF HP-PA-12: heat | **heat deflection 175 C at 0.45 MPa, 95 C at 1.82 MPa** (XY and Z); powder melting point 187 C | S2 | search result |
| MJF HP-PA-12: colours | **"dark black (spray paint)"** is the colour the result showed. A natural grey choice for HP-PA-12 was **not seen**; a dyed black for MJF was **not seen** | S2 | search result |
| MJF HP-PA12 40% GF (glass-filled) | "only available in natural gray; cannot be dyed easily like standard PA12"; colours "grey (natural)" and "black (spray paint)"; heat to 180 C. **Not for P1: glass fibre near food (brief 10.29)** | S3 | search result |
| MJF colour in general (PCBWay blog) | MJF parts come out light grey; "a uniform black finish can be achieved by subsequent steps" | S6 | search result |
| SLS nylon, material name | **"PA12"** (page "3D printing in PA12", process SLS); colour option **"Dark black (dyeing)"** | S4 | search result |
| SLS rules | smallest wall **1 mm**; accuracy **+-0.25 mm under 100 mm, +-0.3 mm from 100 to 200 mm**; "build stresses, support strategy and geometry can cause deviation in tolerances and flatness" | S5 | search result |
| Other nylons listed | Formlabs PA12 (SLS), glass-fibre nylon PA12+35% GF (SLS), HP PA12 40% GF (MJF) | S8 | search result |
| FDM TPU | page "TPU FDM": a **95A HF** grade, colours **white, black, red**, 2 to 3 business days | S7 | search result |
| MJF smallest wall, hole, gap, engraved or raised detail, tolerance | **not found** on any PCBWay page in the results (only other companies' figures came up; they are not used here) | - | not found |
| Food contact | **nothing found** on any PCBWay page | - | not found |

### 1.2 CNC machining

| Item | What PCBWay's pages say | Source | How confirmed |
|---|---|---|---|
| Processes | CNC milling and CNC turning (two service pages) | S10, S11 | search result |
| Aluminium | **"Aluminum 6061-T6", "Aluminum 6061-T651"**, also 7075, 5052, 2A12 | S9, S11 | search result |
| Stainless | **"Stainless steel 304"**, 316L, 303 | S9, S11 | search result |
| Acetal | **"POM-C"** (service page); "Delrin/Acetal (POM)" (turning page) | S9, S11 | search result |
| Standard tolerance | **ISO 2768-1** (class not stated); "for other tighter tolerances, technical drawing will be required to indicate critical dimensions" | S12 | search result |
| Older figure | "+/-0.2 mm (+/-0.01") in accordance with ISO 2768" (an old quality page) | S14 | search result |
| Best tolerance | "as tight as +-0.01 mm" (one page) | S10 | search result |
| Smallest wall | **metal 0.8 mm, plastic 1.5 mm** | S13 | search result |
| Anodising | **Type II and Type III** (hard); colours **black, clear, or any RAL or Pantone**; film **8 to 12 um clear, 4 to 8 um coloured**; "there will be a certain color difference" from the colour board | S10, S21 | search result |
| Bead blasting | offered as a step **before** anodising (#120 grit); PCBWay has separate finish pages "anodized" and "bead-blast-anodized-color" | S10, S21 | search result |
| Masking | "Part masking: indicate masking requirements in technical drawing" | S10 | search result |
| Black oxide | listed as a finish for metals | S22 | search result |
| Threads | threads go on the drawing (inspection covers "threads and tolerances"); the smallest thread offered was **not found** (no M2 figure) | S14, S23 | search result; M2 not found |
| Files | STEP, IGES, X_T, SLDPRT (not STL); **do not upload a ZIP**; a 2D drawing PDF can be attached | S12, S16 | search result |
| **Which wins** | "your 3D file and part specifications **selected on this screen (eg. surface finish) will take priority over your technical drawing**" | S12 | search result |
| Price | the online figure is preliminary; "the official quotation will be generated after manual review by engineer"; manual review can also be asked by e-mail (3dcnc@pcbway.com) | S12, S15 | search result |
| Material not listed | choose "Custom" and submit it for an engineering review | S12 | search result |
| Several parts | one quote page with several rows of files (24 rows on the newer page; 12 or 6 on older versions) | S12, S16 | search result |

### 1.3 Sheet metal

| Item | What PCBWay's pages say | Source | How confirmed |
|---|---|---|---|
| Processes | laser cutting **0.5 to 10 mm**; bending **0.5 to 6 mm**; also welding, punching, tapping, countersinks | S17, S19, S20 | search result |
| Materials | **"Aluminum 5052", "Stainless steel 304"** (cutting page); materials not listed on request | S18, S19 | search result |
| Cut tolerance | **two figures:** "+-0.1 mm" (cutting page, Spanish site) and "from +-0.2 mm" (sheet metal page) | S18, S17 | search result |
| Bend angle | from +-1.0 deg | S17 | search result |
| Smallest hole | **0.5 x thickness** | S18 | search result |
| Hole to edge | 0.5 mm smallest | S18 | search result |
| Countersinks | tolerance down to +-0.05 mm | S18 (countersink page) | search result |
| Tapping | blind holes can be tapped to a stated depth if room is left at the bottom | S20 | search result |

## 2. What to choose for each part

The rule (brief 10.50 item 1): the process and material as designed; only where PCBWay does not offer it, the nearest, with
what it changes, for the lead to rule. "Form words" = PCBWay's own words from its pages (section 1); whether the order form
shows exactly these words is UNCONFIRMED.

### 2.1 PCBWay 3D printing

| Part | Process | Material (form words) | Colour / finish | What it changes |
|---|---|---|---|---|
| Lower drum M-FW01, wheel M-FW02, drum top M-T01, head base M-G01, head cap M-G02, latch bolt M-G09, plunger plugs M-F04, screw caps M-F05, practice block M-X10, pleating press M-X02a/b/c | **MJF** | **HP-PA-12** | **black by dyeing**, standard finish, as printed, no paint | nothing, **if** PCBWay dyes MJF black. A dyed MJF black was **not seen** on PCBWay's pages (only "dark black (spray paint)"): see L-1 |
| Cartridge frame M-C10, top grid M-C11 | **MJF** | **HP-PA-12** | **natural grey, undyed**, as printed, no paint | nothing, **if** natural grey is offered for HP-PA-12 (seen only on the glass-filled grade's page): see L-2. **Never the glass-filled "HP PA12 40% GF"** (glass fibre near food) |
| USB-C cover M-G07 | **FDM** | **TPU** (page "TPU FDM", grade 95A HF) | **black**, as printed | nothing (TPU 95A as designed); or print it at home |
| Button M-G03 | home print (TPU 95A black) | - | - | unchanged; PCBWay FDM TPU 95A black is the ordered option if the face comes out even and matt (brief 10.31 item 3) |

### 2.2 PCBWay CNC machining

| Part | Process | Material (form words) | Finish and colour (form words) | What it changes |
|---|---|---|---|---|
| Seat ring M-D02, top ring M-D05 | CNC milling | **Aluminum 6061-T651** (plate) | **Anodized** (Type II), **Clear**; NOT "bead blast anodized" | nothing |
| Basket M-K01 | CNC turning + milling | **Aluminum 6061-T6** | **Anodized** (Type II), **Clear**; no bead blast | nothing |
| Hub M-H01, clamp nut M-H02, cap M-C01, hat M-T02, hub cup M-FW03, clamp ring M-FW05, pilot sleeve M-F02 | CNC turning + milling | **Aluminum 6061-T6** | **Anodized** (Type II), **Black**; no bead blast; masking on the drawing | nothing; coloured film is 4 to 8 um at PCBWay, the remarks ask 8 to 15 um: see L-3 |
| Nozzle ring M-C02 | CNC turning + milling | **POM-C** | as machined, black (or natural) | nothing |
| Column sleeve M-S01, floor spacer M-S02 | CNC turning | **Stainless steel 304** | as machined (no finish) | nothing |

### 2.3 PCBWay sheet metal

| Part | Process | Material (form words) and thickness | Finish | What it changes |
|---|---|---|---|---|
| Inlet guard M-F01 | Laser cutting | **Stainless steel 304**, 0.5 mm | deburred, no finish | nothing (0.5 mm is PCBWay's smallest cut thickness) |
| Spreader plate M-G05 | Laser cutting | **Aluminum 5052**, 0.5 mm | deburred, no finish | nothing |
| Templates M-X03A to E | Laser cutting | **Aluminum 5052**, 1.5 mm | deburred | nothing (that 1.5 is a stock thickness: UNCONFIRMED) |
| Hub spanner M-X06a | Laser cutting | **Stainless steel 304**, 2.0 mm | deburred | nothing |
| Nut key M-X06b | Laser cutting + **Bending** (one bend 50 deg, inside radius 2.0) | **Stainless steel 304**, 2.0 mm | deburred | nothing |

The rows of `../cad/p1/order.py` carry these words; the order sheets and `../order/ORDER_GUIDE.md` are written from them.

## 3. PCBWay's rules against the model's rules (`cad/p1/fits.py`, PROCESS)

"Stricter" = PCBWay's figure would refuse or question something the model's rule allows. No geometry and no number of
`fits.PROCESS` was changed.

| Rule | PCBWay's figure (source) | Model's figure (fits.PROCESS) | Stricter? |
|---|---|---|---|
| MJF smallest wall | not stated for MJF; **1 mm for SLS** (S5) | MJF 1.0 | no (same) |
| MJF tolerance | not stated for MJF; SLS **+-0.25 under 100 mm, +-0.3 to 200 mm** (S5) | +-0.3 up to 100 mm, +-0.3 % above | no (SLS figure is a little tighter) |
| MJF smallest hole, smallest gap | not stated (S2, S5) | hole 1.0, gap 0.5 | UNKNOWN: question to PCBWay |
| MJF engraved or raised detail | not stated | (no figure in fits.PROCESS) | UNKNOWN: question Q-P4 |
| MJF largest part | 380 x 380 x 280 mm (S2) | 370 x 276 x 360 | lower in height (280 against 360) but no printed part comes near it (the largest, the lower drum, is about 123 mm across): **touches no part** |
| MJF colour | "dark black (spray paint)" seen; dyed black not seen (S2) | black PA12S-HP or PA12-HP dyed | **different**: L-1 |
| CNC metal smallest wall | **0.8 mm** (S13) | CNC_AL 0.8, CNC_STEEL 0.8 | no (same) |
| CNC plastic smallest wall | **1.5 mm** (S13) | CNC_PLASTIC 1.5 | no (same) |
| CNC standard tolerance | ISO 2768-1, class not stated; an old page says +-0.2 (S12, S14) | ISO 2768-m; +-0.05 on the drawing | not stricter if the drawing is read: PCBWay asks for a drawing for anything tighter (S12), and every tight figure is on the drawings. But the **form's choices win over the drawing** (S12): see L-4 |
| CNC smallest tapped thread | not found (S23) | M2 (hub cup M-FW03) | UNKNOWN: question Q-C7 (as with JLC) |
| Anodise film | **4 to 8 um coloured**, 8 to 12 um clear (S10) | 8 to 15 um (remark of every anodised part) | **different**: L-3 |
| Bead blast | a separate finish choice (S10, S21) | NO bead blasting | no (choose "Anodized", not "bead blast anodized") |
| Sheet cut tolerance | **+-0.1** (S18) or **from +-0.2** (S17) | +-0.1 | **possibly stricter**: L-5 |
| Sheet smallest hole | 0.5 x thickness (S18) | 1.0 and at least half the thickness | no |
| Sheet thickness | 0.5 to 10 cut, 0.5 to 6 bend (S17) | 0.5 to 6.0 | no (0.5 is at PCBWay's lower end: M-F01, M-G05) |
| Bend angle | from +-1.0 deg (S17) | "bends +-0.3" | not comparable (mm against degrees); the one bend (M-X06b, 50 deg) is not a fit |

**Where the model's own thin places stand against PCBWay's rules** (from brief 10.45 item 5, 10.41, 10.48 item 3 and the
packages' check outputs `cad/p1/out/r4_checks_*.txt`; the model was not built for this):

| Place | Size | PCBWay rule | Status |
|---|---|---|---|
| Cap M-C01: roof over the cartridge (CNC, aluminium) | 0.60 mm | metal 0.8 | under, as it was under the model's 0.8: accepted by 10.41 with a question; the question now goes to PCBWay (Q-C1) |
| Hub cup M-FW03: webs between the bore and the dia 2.2 holes (CNC) | 0.65 mm | metal 0.8 | under, as before; intended (remark); question Q-C7 |
| Clamp ring M-FW05: land beside the countersinks (CNC) | 0.3 mm | metal 0.8 | under, as before; intended (remark) |
| Nozzle ring M-C02: lip root (POM) | 1.13 mm, nose thinner | plastic 1.5 | under, as before; intended (remark) |
| Head cap M-G02: pocket skins; band lips; grip ribs (MJF) | 0.80; 0.55; ribs 0.40 proud x 0.80 wide | MJF wall: not stated (SLS 1 mm) | under PCBWay's only stated figure, as under the model's 1.0: question Q-P1 |
| Head base M-G01: band over the USB-C socket; nylon beside the insert holes (MJF) | 0.75; 0.82 | as above | question Q-P2 |
| Lower drum M-FW01: one place of the bellmouth (MJF) | 0.95 | as above | question Q-P3 |
| Screw caps M-F05: crush ribs on a 1.0 disc (MJF) | ribs 0.65 high on a 1.0 mm disc (10.48 item 3) | as above | accepted by 10.48; question Q-P3 |
| Drum top M-T01: engraved LOCK, arrow, triangle (MJF) | 0.4 to 0.45 deep | not stated | question Q-P4 |
| USB cover M-G07: strap 0.6, flange 0.45, lower edge 0.44 (FDM TPU) | 0.44 to 0.6 | not stated for FDM TPU | as before (soft part, 10.48 item 3); can also be printed at home |
| Spreader plate M-G05, inlet guard M-F01 (sheet) | 0.5 mm sheet | cut 0.5 to 10 | at PCBWay's lower end, allowed |

**Spray paint and the fits (why L-1 matters):** a paint coat sits on the faces that the model's fits use: the crush ribs
(M-FW01 holes, M-F04, M-F05), the head's twist-lock faces and crush lands (M-G01, M-G02), the 0.6 mm slit beside the spring
tongue of M-G01, the engraved LOCK of M-T01, the grip ribs. Its thickness was not found (est. 0.03 to 0.1 mm per face) and it
can chip where parts rub. Dye adds no thickness.

## 4. For the lead to rule

**Ruled on 1 December by brief 10.51 (L-1 to L-6); where the ruling differs from the proposals below, the ruling wins:**
L-1 step (3) is not SLS: if PCBWay does not dye MJF, the parts are ordered natural grey (home dye or another supplier for the
black look, the founder's choice); SLS PA12 is not accepted for the head cap and base; no spray paint anywhere. L-2: natural
grey, "no dyeing, no paint: as printed". L-3: "Type II, 8 to 12 um wanted; your standard film for the colour is accepted:
state its thickness in the quote". L-5: +-0.2 accepted; the spreader plate's remark asks "outside diameter 72.4 +0 / -0.2".
Added by the independent check of 1 December (`../docs/r4/PCBWAY_CHECK.md`): a PCBWay blog post says dyeing does not apply
to HP-PA-12 (search result, page not opened), so step (c) of L-1 is the likely outcome.

- **L-1, black colour of the MJF parts.** PCBWay's HP-PA-12 page shows black only as **"dark black (spray paint)"**; a
  dyed MJF black was not seen (search result). Proposal, in this order: (1) if the form offers dyeing for HP-PA-12, take it;
  (2) if not, order **natural grey** HP-PA-12 and write in the remarks "please dye black by immersion, no paint": PCBWay's
  engineer review answers before payment; (3) if PCBWay cannot dye MJF, the nearest is **SLS "PA12", "Dark black
  (dyeing)"** (S4): same material family (PA12), dyed, smallest wall 1 mm and +-0.25 under 100 mm as PCBWay states (S5).
  What SLS changes: a different powder and process (white powder, so a deep scratch shows lighter; surface feel slightly
  different, est.); the heat figure of PCBWay's SLS PA12 was not found (MJF: 175 C at 0.45 MPa); the model's checks were made
  with the MJF rule (the same 1.0 wall). **Not proposed:** spray paint (section 3). The order guide tells the founder to stop
  at step (3) and wait for this ruling.
- **L-2, natural grey for the cartridge frame M-C10 and grid M-C11.** Natural grey was seen only on the glass-filled grade's
  page. If the form offers no natural grey for HP-PA-12: the nearest is SLS "PA12" in its natural colour (white, undyed). Never
  the glass-filled grades (brief 10.29: no glass fibre near food). Never painted.
- **L-3, anodise film.** The remarks of every anodised part ask "coating 8 to 15 um"; PCBWay's page states 4 to 8 um for
  coloured (black) and 8 to 12 um for clear. The threads and fits were drawn for a coat (the hub's thread pitch diameter is
  reduced by 0.10 before anodising), so a thinner coat only loosens them slightly (est.). The remark is kept as it was (no
  number changed); PCBWay will answer it in its review. The lead may rule to accept PCBWay's standard film.
- **L-4, the form wins over the drawing** (S12). The order guide therefore says: choose the finish ("Anodized", colour,
  no bead blast) on the form itself, tick threads on the form, and put "see drawing: tolerances, threads, masking" in the
  remarks. Nothing to change in the model.
- **L-5, sheet cut tolerance.** PCBWay states +-0.1 on one page and "from +-0.2" on another. The parts it touches: the
  spreader plate M-G05 (drops between the head base's pocket ribs; its clearance there is not stated in the check outputs)
  and the inlet guard M-F01 (dia 73.3, under the hub cup with 3.60 mm to the cup's floor). The templates and tools are not
  fits. The remark asks for +-0.1 as before; if PCBWay quotes only +-0.2, the lead rules whether M-G05 needs it.
- **L-6, the drawings' title blocks** (`drawings/*.pdf`) still name "JLCCNC" in their process field: they were made by
  `lid_drawings.py` and `puck_drawings.py`, whose strings are now supplier-neutral, but the PDFs were not made again here
  (that builds the parts; the lead's full check run was going). PCBWay reads the drawing for tolerances, threads and masking;
  the title block's process words do not change what is made. Re-run the two drawing scripts at the next export.

## 5. Questions to PCBWay (also in the order guide)

Machining: Q-C1 the cap M-C01's 0.60 mm roof; Q-C2 the seat ring's 1.2 mm web and walls; Q-C3 the top ring's 0.80 mm wall
round each blind M3 thread (thread milled or bottoming tap); Q-C4 the pair of screw circles dia 296.30 +-0.05; Q-C5 the hub's
lugs 3.00 +-0.05, register dia 72.50 0/-0.05 and the M87.6 x 1.5 thread (also the nut); Q-C6 the pilot sleeve's 0.80 walls
and its bore dia 72.60 +0.05/0; Q-C7 **do you tap M2** (hub cup M-FW03); Q-C8 masking of threads and fits during anodising,
anodise film thickness for black (we ask 8 to 15 um), a dimensional report and its price.
Printing: Q-P1 the head cap M-G02's 0.80 mm skins, 0.55 mm lips and 113 grip ribs 0.40 proud x 0.80 wide; Q-P2 the head base
M-G01's 0.75 band and 0.82 beside the insert holes; Q-P3 the lower drum's 0.95 place and the screw caps' crush ribs; Q-P4 the
drum top's engraving 0.4 to 0.45 deep; Q-P5 **can you dye MJF HP-PA-12 black (immersion dye, no paint)**; Q-P6 is natural
(undyed) grey HP-PA-12 offered; Q-P7 your smallest hole and gap in MJF.

## Sources (all read in search results on 1 December 2026; no page could be opened from this machine)

- S1 https://www.pcbway.com/rapid-prototyping/3d-printing/ (3D printing service: processes)
- S2 https://www.pcbway.com/rapid-prototyping/3d-printing/plastic/nylon/HP-PA-12/ (HP-PA-12: size, heat, colour)
- S3 https://www.pcbway.com/rapid-prototyping/3d-printing/plastic/nylon/HP-PA12-40-GF/ (glass-filled MJF grade)
- S4 https://www.pcbway.com/rapid-prototyping/3d-printing/plastic/nylon/PA12/ (SLS PA12, "Dark black (dyeing)")
- S5 https://www.pcbway.com/rapid-prototyping/3D-Printing/3D-Printing-SLS.html (SLS wall and accuracy)
- S6 https://www.pcbway.com/blog/3D_Printing/Comparison_of_White_Nylon_and_Black_Nylon_in_3D_Printing_b5670bb9.html
- S7 https://www.pcbway.com/rapid-prototyping/3d-printing/plastic/TPU/TPU-FDM/ (TPU 95A HF, colours)
- S8 https://www.pcbway.com/rapid-prototyping/3d-printing/plastic/nylon/ (nylon list)
- S9 https://www.pcbway.com/rapid-prototyping/cnc-machining/ (CNC materials)
- S10 https://www.pcbway.com/rapid-prototyping/cnc-machining/CNC-Milling.html (anodising, bead blasting, masking, tolerance)
- S11 https://www.pcbway.com/rapid-prototyping/CNC-machining/CNC-Turning.html (turning materials)
- S12 https://www.pcbway.com/rapid-prototyping/manufacture/ (CNC quote page: ISO 2768-1, files, form over drawing, review)
- S13 https://www.pcbway.com/helpcenter/cnc_engineering_questions/How_to_Reduce_CNC_Machining_Costs_with_Better_Part_Design.html (walls)
- S14 https://www.pcbway.com/oem/quality-control.html (+-0.2 per ISO 2768; inspection covers threads)
- S15 https://www.pcbway.com/rapid-prototyping/cnc-faq.html (manual review by e-mail)
- S16 https://www.pcbway.com/blog/CNC_Machining/CNC_Ordering_Process_PCBWay_Website_Exploration_07_59da1665.html
- S17 https://www.pcbway.com/rapid-prototyping/sheet-metal/ (cut and bend ranges, tolerances)
- S18 https://www.pcbway.es/rapid-prototyping/Sheet-metal/sheet-cutting.html and https://www.pcbway.jp/rapid-prototyping/Sheet-metal/countersink-counterbore.html
- S19 https://www.pcbway.com/rapid-prototyping/Sheet-metal/bending.html
- S20 https://www.pcbway.com/rapid-prototyping/Sheet-metal/tapping.html
- S21 https://www.pcbway.com/rapid-prototyping/Surface-Finishing/anodized/anodized/ and https://www.pcbway.com/rapid-prototyping/Surface-Finishing/anodized/bead-blast-anodized-color/
- S22 https://www.pcbway.com/rapid-prototyping/ (black oxide)
- S23 https://www.pcbway.com/blog/Tapping/Tapped_Parts_Design_Guidelines_23598863.html (excerpt cut off: no thread sizes read)
