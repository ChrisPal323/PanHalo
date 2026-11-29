# R4: Where a heat-proof clear dome for P1 can come from, and what else could stand in for it

Date: 27 November 2026. Research round 2, step R4 (brief: `proto/PROTO_BRIEF.md` section 9). Nothing here has been ordered, quoted or measured. Every price and lead time is either seen in a search result (tagged) or an estimate (tagged), and section 8 lists everything the founder must check.

Inputs read: `PROTO_BRIEF.md` (sections 7 to 9), `docs/P1_architecture.md` (sections 1 to 4, 7 to 9), `research/R1_jlc_processes.md`, `research/R2_bought_parts.md`, `research/bought_parts.csv`, and the earlier project reports `research/P04_dome_mech_fab_web.md`, `K09_materials_thermal.md` (section 3), `K10_domes_prototyping.md`, `K12_manufacturing_cost.md`, `cad/PARAMS_v4.md`.

Files of this step:
- this report;
- `R4_dome_calc.py`: every geometric, mass, stress and stock-cost number below (run it with `python3`);
- `R4_search_log.txt`: the raw notes from all 20 searches, so that every [S#] tag can be traced.

**How facts are tagged**

| Tag | Meaning |
|---|---|
| [S1] to [S20] | Seen in a search result in this step (the log names the site). Listings change: re-check before paying |
| [P04], [K09], [K10], [K12], [R1], [R2] | From an earlier report of this project; that report's own tag (WEB, MED, LOW and so on) is kept where it matters |
| [V4], [P1] | `cad/PARAMS_v4.md`; `docs/P1_architecture.md` |
| (calc) | Calculated in `R4_dome_calc.py` |
| (est.) | An estimate or engineering judgement made here |
| UNCONFIRMED | Not checked by anyone; it is on the check list in section 8 |

---

## 0. In plain words

**The short answer: the dome for gas has to be real glass, and the right glass is a tempered glass pan lid made to our drawing by a Chinese lid factory.** It is also the right dome for induction and electric hobs, so P1 can have **one dome for every hob**.

Why:
- On gas, the dome's edge sits in gas at about 200 C and its surface runs at 100 to 150 C. Polycarbonate (limit about 115 to 125 C in dry air [K09]) cannot take that. Neither can acrylic or nylon.
- **Tempered soda-lime glass** (the glass of every pan lid) takes about 250 C continuously and a temperature jump of about 200 K [K09, recalled]. It is clear, does not scratch, is the material of the product, and costs a few dollars a piece in volume.
- No clear plastic is a good stand-in. The three that survive the dome's surface temperature (PSU, PPSU, PEI) are amber, scratch, are at or past their limit at the 200 C edge, and a dome machined from a block of them would cost about $2,000 to $5,000 (calc and est.), against tens of dollars for glass.

**What can and cannot be bought:**
1. **Lid factories** make 28 to 30 cm tempered lids in 4 to 5 mm glass, in high-dome shapes, and will make samples. Their normal minimum order is 1,000 to 3,000 lids [S1, S2], but samples from an existing mould are often free or cheap, and a custom design carries a sample charge [S2]. No search result gave a price for a custom large centre hole. Named makers: **Chaozhou Shixing** (one of China's largest lid makers, OEM and design service) [S1, S2], **Meanco Glass** (28 cm high-dome and "volcano" lids in 5 mm glass, with a page of drawings of its lid types) [S1, S2, P04], **Fujian Master Xiao** (silicone-rim lids) [P04], **Nantong Hengjia** [S1], a **Jieyang** lid maker selling through Yiwugo [S1]. Expect, per factory for 5 sample domes: **about $60 to $750 with an existing mould, plus $300 to $1,500 if we pay for a mould of our own shape, and 3 to 6 weeks to your door** (est. from [K10], [K12], [S2], [S18]; LOW confidence until quoted).
2. **Tempered glass cannot be drilled or cut after tempering** [P04: One Day Glass; K09]. So no lid on a shop shelf can be used: every pan lid has a knob hole of 8 to 10 mm, the air path needs a hole of 92 to 99 mm (the whole air path passes through it: the 92 mm hole is 66 cm², a 10 mm knob hole is 0.8 cm²), and the knob hole cannot be enlarged.
3. **Annealed (not tempered) glass can be drilled.** A glass shop cuts a 92 to 95 mm hole with a diamond core drill, wet, at low speed [K10; K09]. Shops charge about $20 to $40 a hole for ordinary holes [S13]; a hole this large in a curved part is estimated at $40 to $120 (est.). This opens two ready-made **borosilicate** stand-ins: a **28 cm Küchenprofi "Universal lid COOK"** (borosilicate glass with a silicone rim, rated to 250 C [S19, S20]; its height and whether it is tempered are UNCONFIRMED) and a **DURAN DN 250 desiccator lid** (borosilicate, 274 mm inside its flat ground flange, 320 mm outside, 122 mm tall with its knob [S6]; a DN 300 lid costs about EUR 137 to 155 [S5]). Both are the wrong shape and the desiccator lid is heavy (about 1.3 to 1.5 kg, calc from assumed walls), so they are test stand-ins, not the P1 dome.
4. **Annealed soda-lime glass (lamp shades, cloches, cake and clock domes, art-glass slumped bowls) must never go on a hot pan.** It cracks at a temperature difference of about 40 to 60 K [K10, calc]. Watch glasses do not come at 300 mm [S5].
5. **A borosilicate dome slumped to our exact shape** can be made by a specialist such as Rayotek (US-based, recalled), which slumps borosilicate by gravity and vacuum, with a mould charge for custom sizes [S4]. Price and lead time were not found (UNCONFIRMED; est. $600 to $2,000 and 3 to 6 weeks).
6. **Metal domes with windows and faceted glass domes are possible but bad choices for P1.** A flat pane cannot follow the sphere: an 80 mm window leaves a 4.8 mm gap at its middle, and a one-tier cone of flat panes sits up to 9.6 mm inside the dome's shape (calc). The air curtain that washes the dome would meet pockets and edges, and a faceted dome has dozens of panes and seals. A plain metal dome is fine as an opaque **mule** for gas airflow and abuse tests.

**My recommendation for the first prototype (section 6):**
- **Gas and induction: one tempered glass dome**, 3.2 or 4.0 mm, our sphere (outer radius 172 mm), one polished centre hole, with a stainless band with a flat flange at its edge (the band is what the rim clamps, so no clamp touches the glass). Ask two factories now; it is the long-lead part. **Budget about $120 to $1,500 for 10 domes from two factories using their existing moulds, plus $300 to $1,500 if one of them makes a mould to our exact shape; 3 to 6 weeks to the door** (est.).
- **Hole: 92 mm, unless a factory confirms 99 mm in writing.** The fabricators' rule is a hole of at most one third of the glass width: 92 mm in a 276 mm dome is at the limit, 99 mm is 36 % (calc, [P04]). The P1 polycarbonate dome uses 99 mm because the printed thread needs it. This is a decision for the lead (section 9).
- **The machined polycarbonate dome becomes optional:** order it only if the glass will arrive later than everything else (it then serves the first air tests on induction), and draw it with the glass dome's hole and edge so that the hub, nut and rim stay one set of parts.
- **For gas airflow and burner-abuse tests that need no view inside, while the glass is on its way:** a stainless basting cover or aluminium wok lid with the centre cut out ($12 to $30 [P04, K10]). Do not use it for the "steamed meat" test: a metal dome runs at a different temperature from glass, and that changes how much steam condenses on it.

**What to do this week:** send the request for quotes of section 7.1 to Shixing, Meanco and one more lid maker; ask JLCCNC for the PC and acrylic quotes as already ruled (gate G1), with the interface change of section 6.3; decide (lead) the hole size and the dome's edge.

**Web searches used for this report: 20 of 20.** No pages could be opened; facts come from search-result text and earlier reports.

---

## 1. The part, and what gas does to it

### 1.1 The dome as drawn

| Quantity | Value | Basis |
|---|---|---|
| Shape | Spherical cap, outer radius 172 mm, wall 3.0 mm (V4 glass); P1 polycarbonate version 3.0 mm with a flat flange from r 136.7 to r 150 | [V4], [P1] 3.4 |
| Across | 280 mm at the glass edge (V4, r 140); the P1 PC dome turns into its flange at r 136.7 | [V4], [P1] |
| Rise from the rim to the hole edge (outer surface) | **65.8 mm** | (calc) |
| Full-cap height over 280 mm (as if there were no hole) | **72.1 mm** | (calc): this is the number a lid factory calls the "dome height" |
| Slope of the surface below horizontal | 15.5 degrees at the hole edge (r 46), 35.5 at r 100, 54.5 at the rim | (calc) |
| Centre hole | 92 mm (V4); 99 mm (P1 polycarbonate, ruling 8.5) | [V4], [P1] |
| Glass area (hole to rim, mid-surface) | 0.0716 m² | (calc) |

**Mass of the dome by material** (hole 92 mm, no flange; calc):

| Material | Wall | Mass |
|---|---|---|
| Tempered soda-lime | 3.0 / 3.2 / 4.0 mm | 537 / 573 / 716 g |
| Borosilicate 3.3 | 3.3 / 5.0 mm | 527 / 799 g |
| Polycarbonate | 3.0 mm | 258 g (P1 drawing with its flange: 275 g [P1]) |
| PSU / PPSU / PEI | 3.0 mm | 266 / 277 / 273 g |

So glass adds about 300 g (3.2 mm) to 440 g (4.0 mm) to P1 compared with the polycarbonate dome. That matters against the lead's 1,300 g target (section 9, issue 3).

### 1.2 What the dome sees on gas (from the task; the gas study quantifies it)

| Zone | Induction or electric (V4 simulations) | Gas (task statement) |
|---|---|---|
| Dome surface | Inner face: mean 60 to 70 C, hottest point 87 C at Medium and 104 C over a 260 C pan [R1 from CFD] | 100 to 150 C |
| Dome edge | Seat ring and flange 80 to 115 C (est.) [R1] | In gas at about 200 C |
| Fan off over a hot pan | 120 to 140 C [K09] | Higher (not yet known) |
| Cold rinse of a hot lid | A jump of 75 to 165 K [K10] | Larger |

### 1.3 Which materials can take it

| Material | Continuous limit (dry air) | Temperature-difference it takes | Clear? | Can it have the hole made after forming? | On gas |
|---|---|---|---|---|---|
| **Tempered soda-lime glass** | about 250 C [K09 MED] | about 150 to 220 K [K10 MED] | Yes | **No: the hole must be cut before tempering** [P04, K09] | **Yes** |
| Annealed soda-lime glass | as above | about 40 to 60 K [K10 MED] | Yes | Yes (diamond core drill) | **No**: cracks between a hot rim and a cool centre |
| Annealed borosilicate 3.3 | 450 C long-term, 500 C short-term [S10: SCHOTT Borofloat] | about 120 to 180 K [K10 MED, recalled] | Yes | Yes (diamond core drill) [K09 HIGH] | **Probably yes, with less margin than tempered** (1.4) |
| Glass-ceramic (ROBAX, NeoCeram) | about 700 C; ROBAX panels quoted to 760 C [S9] | about 700 K [K09 MED] | Yes (slight amber tint [K09]) | Cut and drilled by the maker before delivery [S9] | Yes, but only as flat panels in a small lot |
| PPSU | 180 C [K09 MED] | no issue | Amber | Machined | Surface yes; edge in 200 C gas only if shielded |
| PEI (Ultem 1000) | 170 C [K09 MED] | no issue | Dark amber | Machined | As PPSU, a little less |
| PSU | 150 to 160 C [K09 MED] | no issue | Light amber, near water-white grades exist [S14] | Machined | Marginal at the surface's 150 C; no at the edge |
| Polycarbonate | 115 to 125 C [K09 MED] | no issue | Yes | Machined | **No** |
| Cast acrylic | about 95 C [R1, recalled] | no issue | Yes | Machined | **No** |

### 1.4 Thermal stress in the glass, first order

Restrained thermal stress is E·α·ΔT/(1 − ν) [K10]: **0.81 MPa per K in soda-lime glass, 0.26 MPa per K in borosilicate** (calc). A dome with a hot rim and a cool middle puts its rim in compression and the edge of its centre hole in tension; at the hole edge the stress is roughly half of the restrained value (est.).

| Temperature difference rim to centre | Soda-lime, restrained / at the hole edge | Borosilicate, restrained / at the hole edge |
|---|---|---|
| 60 K | 48 / about 24 MPa | 16 / about 8 MPa |
| 100 K | 81 / about 40 MPa | 26 / about 13 MPa |
| 140 K | 113 / about 57 MPa | 37 / about 18 MPa |

Read against the strengths (recalled, [K10]/[K09]; est. for the borosilicate design values):
- **Annealed soda-lime** holds about 30 to 50 MPa at a ground edge: it fails at about 60 K. That rules out every lamp shade, cloche, cake dome, clock dome and art-glass slumped bowl on a hot pan.
- **Tempered soda-lime** carries 90 to 120 MPa of built-in surface compression (69 MPa minimum in ASTM C1048): 140 K is inside it with margin.
- **Annealed borosilicate** is fine at 60 to 100 K and marginal at 140 K for long runs (its long-term design stress is only about 7 to 10 MPa, est.). Whether it is good enough depends on the gas study's rim-to-centre difference. Use it only for supervised test runs unless that number is below about 100 K.

---

## 2. Tempered glass lid makers

### 2.1 Who makes 28 to 30 cm tempered lids, and what the searches showed

None of the results advertised a custom centre hole of 90 to 100 mm on a pan lid [S1, S17], and none gave a sample price for one. Every one of these factories makes holes before tempering for knobs and vents, so a large hole is a request they can answer, not a new process. Reach each one through the "contact supplier" button of its storefront (no personal contacts are listed here).

| Company | Where | What the search results show | Usual minimum order | Samples | Glass | Storefront |
|---|---|---|---|---|---|---|
| **Chaozhou Shixing Tempered Glass Lid Factory** | Chaoan, Chaozhou, Guangdong | Founded 1999; describes itself as one of the largest tempered-lid makers in China; OEM, design service, buyer labelling; annual output in the US$50 to 100 million band [S1, S2]; lids 12 to 45 cm [P04] | Not seen | Not seen | Not seen | shixingcn.en.alibaba.com |
| **Meanco Glass** | China (Made-in-China storefront) | "Volcano shape" domed lid, 28 cm, 5 mm, stainless rim [S1]; high-dome 28 cm, 5 mm [P04]; a product page of drawings of its lid types [S2] | 3,000 for its normal-dome lid [S1] | Not seen | **5 mm** | meancoglass.en.made-in-china.com |
| **Fujian Master Xiao** | Fujian | Silicone-rim universal lids (20 to 24 cm) at $1.58, "can make silicone rim as requested" [P04] | 2,000 [P04] | Not seen | Not seen | masterxiao.en.alibaba.com |
| **Nantong Hengjia** | Nantong, Jiangsu | Round glass-and-stainless lids, 10 to 40 cm; production 15 days [S1, S17] | 3,000 [S1] | Not seen | Not seen | sourcing.hktdc.com (product 1X10BLEV) |
| **Jieyang lid maker (via Yiwugo)** | Jieyang, Guangdong | C-type lid, 4 mm glass, 304 rim: 28 cm CNY 7.4, 30 cm CNY 8.0 each [S1, P04] | 1,200, in lots of 24 [S1] | Not seen | **4 mm** | en.yiwugo.com (product 925063358) |
| **Guangdong Xiangxingfa** | Guangdong | OEM/ODM, samples available [S2] | Not seen | Yes [S2] | Not seen | Alibaba / Made-in-China (storefront address not seen) |
| **Yongkang Proshui** | Yongkang, Zhejiang | Silicone-rim lids at $1.98 to 2.02, minimum 2 (sample pricing) [P04] | 2 [P04] | Yes | Not seen | Alibaba [P04] |

**Sample and mould terms seen in listings** (not tied to a named company in the snippets) [S2]:
- free samples from an existing mould; a special size means paying for a new mould;
- sample time about 5 days for an existing item;
- custom designs carry a small sample charge, refunded once an order reaches a set quantity.

**General sourcing practice** [S18: a buying agent's guide]: the buyer pays the whole of a custom mould, best in stages (50 % at order, 40 % at first-sample approval, 10 % at the signed golden sample); sample fees are often 3 to 5 times the unit price plus express freight; a refund of the sample fee against a later order is negotiable, not standard. No result gave the price of a lid bending mould; an ordinary glass-bottle mould is about $700 [S18], a loose reference only.

**Production lead time** once samples are approved: 15 days (Nantong) [S2]; 7 to 10 days for a 20-foot container after a 30 % deposit (a Chaozhou maker) [S2]. Samples: 2 to 4 weeks with an existing mould, 3 to 5 weeks with a new one [K10 LOW].

**Thickness and heat rating they quote:**
- 4 mm is the common thickness at 28 to 30 cm (Yiwugo C-type [P04]); Meanco's high domes are 5 mm [S1, P04]; 3.2 mm is common on smaller lids [K09 MED].
- Factories call their lids "heat-resistant" without numbers in the snippets; one retail lid lists 220 C [P04]; the usual figure for tempered lids is about 250 C continuous and a thermal-shock difference of 180 to 200 K [K09, K10 MED]. **Ask for the numbers in writing** (section 7.1).

### 2.2 What drawing a lid factory needs

A one-page 2D drawing (PDF, and DWG or DXF), plus the STEP model, with:
1. Outside diameter and tolerance (lid factories hold about ±1 mm [K09 LOW]).
2. Glass thickness (and that it is float glass, clear, soda-lime).
3. The dome's section: "spherical, outer radius 172 mm", plus a table of heights at radii 46, 70, 100, 120 and the edge (the factory makes its bending mould from it). Expect ±1.5 to 2 mm on the dome height [K09 LOW].
4. The centre hole: diameter with a one-sided tolerance (92.0 +0.5/0 mm), centred within 1 mm, edge ground and polished, arrised 0.5 to 1 mm on both faces.
5. No other holes (no knob hole, no vent), unless the lead keeps the hole ring of section 9 issue 6.
6. Outer edge: ground (C-edge or pencil edge).
7. Rim: the stainless band type and its section (section 6.3), or "no rim".
8. Tempering standard (fully tempered; GB 15763.2 in China, EN 12150-1 in Europe [K10]), fragmentation test including a square at the hole, thermal-shock test of 180 K or more.
9. Marking: none on the glass (or a small fired mark at the edge).
10. Packing: each lid in its own carton, convex side up, the hole edge resting on nothing [K10].

Meanco's drawings page [S2] shows the lid "types" in factory language; use it to name the band type in the request.

### 2.3 What a sample run costs and takes (estimates until quoted)

| Item | Low | High | Basis |
|---|---|---|---|
| 5 sample domes from an existing mould, custom hole | $0 | $250 | Free from existing moulds in some listings [S2]; 3 to 5 times a $2 to $5 unit price [S18] plus a hole set-up (est.) |
| Sample or set-up fee | $0 | $300 | [S2]; [K12] $150 to 400 for 20 to 50 pieces (LOW) |
| Our own bending mould (R172), if chosen | $300 | $1,500 | [K10 LOW]; no search confirmed it [S18] |
| Express freight for 5 lids (about 5 to 6 kg packed) | $60 | $200 | [K10] $60 to 150; (est.) |
| US import duty on glass kitchenware from China | rate UNCONFIRMED | | [K12]: HTS 7013.49, 12.5 % plus Section 301; 2026 rates not checked |
| **Per factory, existing mould** | **about $60** | **about $750** | sum of the rows above without the mould, before duty |
| **Per factory, our own mould** | **about $360** | **about $2,250** | sum with the mould, before duty |
| Lead time to your door | 3 weeks | 6 weeks | samples 2 to 5 weeks [K10] plus express |

---

## 3. Small-lot routes to a real glass dome

### 3.1 Scientific glass and slumping specialists (borosilicate)

| Who | What the search showed | Fit for our dome | Price, lead time |
|---|---|---|---|
| **Rayotek** (rayotek.com; US-based, recalled) | Slumps and moulds borosilicate ("glass gravity & vacuum assist slumping"); precision moulding cheaper than grinding; **a mould and tooling charge applies for custom sizes**; also makes fireplace shields [S4] | The closest small-lot route to **our exact shape in real glass**: a Borofloat disc slumped to the R172 cap, annealed, hole core-drilled | Not found. Est. $600 to $2,000 for the mould and 2 to 3 domes, 3 to 6 weeks (est., UNCONFIRMED) |
| **McDanel Ceramics** (mcdanelceramics.com; US-based, recalled) | Custom moulded glass domes [S4] | Ask; their domes may be optical (small) | Not found |
| Optical dome makers (Avantier, the domes listed on findlight.net) | Optical domes to 350 mm and above, borosilicate by machining or moulding [S4] | Optical quality, so far dearer than needed | Not found; expect high |
| University or local **scientific glassblowers** | Not found by search (query [S4] found none) | They core-drill, cut and fire-polish borosilicate, and can drill the hole in a bought borosilicate lid (3.4, 3.5) | Ask locally |

Process facts that matter:
- Borosilicate (Borofloat 33) takes 450 C for long periods and 500 C for short ones; its transformation point is 525 C [S10]. It can be thermally semi-toughened from 3.3 to 15 mm [S10], but that is a SCHOTT process, not a small-lot service (est.).
- Slumped glass comes out **annealed**. It cannot be tempered in a small lot: curved tempering needs a bending-tempering furnace, which is what lid factories have [P04, K10].
- The hole is best cut after slumping, on a support that matches the dome (a hole cut in the flat blank distorts as it slumps) (est.). A JLC3DP MJF nest (a printed cradle with the dome's shape) makes that drilling safe and costs a few dollars to print (est.).

### 3.2 Kiln-slumped glass from art-glass studios

- Studios slump soda-lime float glass or fusing glass over or into a mould at about 640 to 685 C for shallow forms [S15: Bullseye schedules, which are for fusing glass]. The schedule depends on the mould's profile, diameter, depth and the glass weight, and studios test a cheap blank first [S15].
- **The result is annealed soda-lime: it cracks at a 40 to 60 K difference** (1.4). Never on a hot pan, gas or induction. Good only for a cold photo or fit model.
- Borosilicate needs different (higher) temperatures and rates [S15, inference]; art studios rarely work it (est.). For borosilicate go to 3.1.
- No commission-slumping service was found [S15].

### 3.3 Glass cloches, lamp shades, clock domes, cake domes

- All are **annealed soda-lime** in the common case [K10 LOW], so all fail the heat duty (1.4).
- Shapes are wrong: display cloches are tall bells (an example seen: 25 cm across by 40 cm tall [S1]); lamp shades have a neck ("fitter") of 41 to 83 mm and a bell or schoolhouse shape [K10, recalled].
- **Pressed borosilicate lamp covers** exist (industrial and explosion-proof lights): custom size and shape, minimum orders of 50 to 500 [S11: Alibaba listings, Lukas Light, Jinan Honhai Glass, Yaoglass]. They are made in a press mould, so a custom dome means a mould and a batch: that is a later production route, not a P1 route. No 280 to 300 mm dome with a centre hole was listed [S11].

### 3.4 Laboratory watch glasses and desiccator lids

- **Watch glasses of 300 mm:** none found [S5]. Laboratory watch glasses usually stop near 150 to 200 mm [K10 LOW]. Not a route.
- **Desiccator lids are a real option for a fast borosilicate stand-in.** DURAN (DWK) and VWR sell spare lids by nominal size:

| Size | Flange inside / outside | Lid height (with knob) | Price seen | Source |
|---|---|---|---|---|
| DN 250 | 274 / 320 ±2 mm | 122 mm | Not seen | [S6] DWK base and lid tables; Avantor "320 x 344 mm, 122 mm" |
| DN 300 | 332 / 380 ±2 mm | 150 mm | EUR 137 (VWR, with knob); EUR 155 (DURAN, GL 32 outlet); about EUR 148 (DURAN, knob); EUR 293 (DURAN, NS 24/29 stopcock joint) | [S5] Avantor, Fisher Scientific (FI, IE, NL); Fisher US lists DURAN DN 300 lids (09841081) |

What a DN 250 lid would be as our dome (calc, with an assumed knob of 30 to 40 mm, wall of 5 to 6 mm and flange of 10 to 12 mm, all UNCONFIRMED):
- rise about 70 to 82 mm over a 274 mm opening (ours: 72 mm full cap over 280 mm), so close in size, but it is not a true spherical cap and its wall is thick;
- **mass about 1.3 to 1.5 kg after a 95 mm hole is cut**: about twice a 3.2 to 4.0 mm glass dome, and about the whole of P1's 1,300 g target. P1's hub thread and drum hooks were sized for a much lighter dome (risk R-23 of the architecture): with this lid, lift the lid by its rim, never by the grip head;
- a **flat ground flange from r 137 to r 160**, which sits where P1 clamps the polycarbonate flange (r 136.7 to r 150, clamp ring to r 168 [P1 3.4]): the rim stack could clamp it with longer spacers (the flange is thicker than 3 mm; UNCONFIRMED);
- annealed borosilicate: core-drillable through the knob (3.5).

Verdict: a cheap, quick **real-glass stand-in for gas heat tests**, ordered from a lab distributor in days. Not the P1 dome: wrong weight, wall and shape. The DN 300 lid (flange 332 to 380 mm) is too big for P1's rim.

### 3.5 Can an annealed glass dome have a 95 mm hole cut with a diamond core drill? Yes.

- Annealed glass, soda-lime or borosilicate, is diamond core-drilled routinely; **tempered glass shatters if drilled** [P04: One Day Glass; K09 HIGH]. Borosilicate can be diamond-drilled after forming [K09 HIGH].
- Method [K10]: a diamond core bit of the hole size, water cooling, low speed, light feed; drill half-way from each face (or into a sacrificial backing) so the exit does not chip; on a curved part, rest the dome on a matching nest; start from the existing knob hole as the pilot where there is one; then arris (bevel) the hole edges with a diamond pad. Check that the part is **not tempered** before drilling: look at it through two polarising filters (polarised sunglasses and a phone screen); tempered glass shows a pattern of dark and coloured patches, annealed glass shows none (est., common shop check).
- **What it costs to have done:** glass cutters charge about **$20 to $40 per hole** in general [S13: Angi], $20 to $30 on average [S13: howmuchisit], $7 to $55 by diameter and thickness [S13: Airtasker, Australia]; one aquarium shop quoted $40 per 44 mm hole in 10 mm glass [S13: forum]. No price was found for a 92 to 95 mm hole in a curved part: **estimate $40 to $120**, because it needs a large core bit and a fixture (est.). A scientific glassblower charges by the hour (UNCONFIRMED).
- Doing it yourself is possible (a 92 to 95 mm diamond core bit, a drill press at its lowest speed, water) but it is the one step in this report that can end in sharp shards; the founder asked for simple assembly, so have a shop do it.

---

## 4. Ready-made glass lids and domes of close size

### 4.1 The honest answer

**No ready-made glass lid can be used as it is.**
- The air path passes through the dome's centre hole (fresh air down the hub, fumes up through the cartridge). The 92 mm hole is 66.5 cm²; a knob hole of 8 to 10 mm is 0.5 to 0.8 cm² (calc). There is no design in which a knob hole is enough.
- Every common pan lid is tempered, so its knob hole cannot be enlarged [P04, K09].
- **Only annealed glass lids can be adapted, by core-drilling the hole (3.5): in practice, borosilicate lids.**

### 4.2 Is any shape on the market close to 280 mm across with a 66 mm rise?

Partly. Our dome is a "high dome" by lid-factory standards: its full-cap height over 280 mm is 72 mm (calc).

| Lid | Size | Height | Glass | Close to ours? | Source |
|---|---|---|---|---|---|
| Ordinary 28 to 30 cm lids | 28 to 30 cm | Glass rise 30 to 45 mm | Tempered | **No: too flat** (a 45 mm cap over 280 mm is a sphere of about R 240; ours is R 172) | [K09, K10 MED]; (calc) |
| Fissler Adamant 28 cm; AEG 28 cm | 28 cm | 55 / 54 mm overall | Tempered | Too flat once the knob is taken off (knob height est.) | [S3] |
| Riess "glass lid high" 28 cm | 28 cm | 84 mm overall | Tempered (assumed) | **Possibly**: knob height not given, so the glass rise may be about 55 to 70 mm (est.) | [S3] |
| Rösle glass lid 28 cm | 300 mm wide | 100 mm overall | Tempered (assumed) | **Possibly**, as above | [S3] |
| Meanco "volcano" 28 cm | 28 cm, 5 mm | Not given | Tempered | Shape has a raised centre, not a sphere | [S1] |
| Staub domed glass lid 28 cm | 28 cm | Not given ("spacious domed shape") | Tempered (assumed) | Unknown | [S3] |
| **Küchenprofi Universal lid COOK 28 cm** | For pots 24 to 28 cm; graduated (stepped) | Not given | **Borosilicate**, silicone rim, steam outlet, to 250 C | The only ready-made **borosilicate** lid of this size found. Shape and height unknown; stepped near the rim; fits 10 and 11 in pans, not 12 to 12.5 in. Drillable only if not tempered (UNCONFIRMED) | [S19, S20] |
| Küchenprofi "glass lid high" | 24 cm only | Not given | Borosilicate, to 250 C | Too small | [S16, S19] |
| DURAN DN 250 desiccator lid | 274 mm inside the flange | 122 mm with knob | Borosilicate | Close in size, heavy, thick, not spherical (3.4) | [S6] |
| Pyrex "Classic" 28 cm lid | 28 cm | Not given | Not stated (European Pyrex is often borosilicate [K10 MED]) | Unknown | [S20] |

Conclusion: high-dome 28 cm lids are in the right height range, but **no maker publishes its glass profile**, and none could be confirmed as a sphere near R 172. The way to "use a lid close to ours" is to ask the lid factories for the section drawings of their existing high-dome 28 and 30 cm moulds (section 7.1) and let the CAD compare them with R 172.

**Rule for accepting an existing mould** (from lead decision 12.5 item 14 as used in R1, plus one added here): the inside height at r 100 within 5 mm of ours, and the slope at the hole edge within about 3 degrees of 15.5 degrees (est.), because the cap's nozzle aims the air along the glass there. For reference (calc): a sphere of R 150 has a 96 mm full cap over 280 mm and a 17.9 degree slope at the hole; R 200: 57 mm and 13.3 degrees; R 240: 45 mm and 11.1 degrees.

---

## 5. Other clear or part-clear constructions that survive gas

### 5.1 Summary table

| Construction | Who makes it | Rough price for one | Lead time | Heat on gas | What it does to the inside shape the air needs | Verdict |
|---|---|---|---|---|---|---|
| **Tempered glass dome (section 2)** | Lid factories | About $12 to $150 a dome delivered with an existing mould, $72 to $450 with our own mould (2.3, 5 domes per factory) | 3 to 6 weeks | Yes | Exact (with our mould) or close (existing mould) | **Recommended** |
| Dome machined from a **PSU, PPSU or PEI** block | Not JLCCNC as far as known: JLCCNC listed PC, acrylic, POM; PEI and PEEK appeared only in an article [R1]; no JLCCNC result in [S7]. Protolabs machines PSU, PPSU (Radel R 5500) and PEI (Ultem 1000, 2200, 2300); Xometry machines Ultem 1000; RapidDirect PEI (amber or black); Hubs PEI [S7] | **Stock alone: PSU about $1,400** for the 310 × 310 × 80 mm block at retail rates [S8, calc]; PEI and PPSU about $1,700 to $4,400 (calc from [K09] resin-price ratios, very rough). **With machining and polishing: about $2,000 to $5,000** (est.) | 2 to 4 weeks (est.) | Surface yes (PPSU, PEI); PSU marginal at 150 C; the edge in 200 C gas is past all three's continuous limits unless the metal rim shields it [K09] | Exact shape | **No**: one dome costs more than the whole glass sample run, amber, scratches, edge marginal |
| **Thermoformed** PSU or PPSU sheet | No small-lot service found; aerospace thermoformers work PEI and PPSU (est.) | Sheet about $95 for 16 × 16 in × 1/8 in PSU [S8 rates, calc]; forming by a specialist UNCONFIRMED | Unknown | As above | Near-exact on a buck; free-blown is near-spherical | **No for P1**: dry the sheet 12 h at 140 C (PSU) or about 171 to 174 C (PPSU) for 3.2 mm, form at 232 to 260 C sheet temperature [S14]; beyond a sign shop or a home oven |
| **Metal dome, opaque** (spun, machined, or bought) | Spinners: Helander, Century Metal Spinning, Royal Metal Spinning (stainless to 1/4 in), Xometry [S12]; JLCCNC machining from a 6061 block (same program as the PC dome) [R1]; bought: 12 in stainless basting cover, 12-1/4 in aluminium wok lid [P04] | Spun: no price found [S12], est. $150 to $500 with a hardwood mandrel; JLCCNC 6061: est. $250 to $700; bought: $9.50 to $26 [P04] | Spun 1 to 8 weeks [S12]; JLCCNC 1 to 2 weeks after quote (est.); bought: days | Yes, any abuse | Spun or machined: exact. Bought: wrong (a basting cover is about 127 mm deep [P04]) | **Mule only** (6.4): no view, and it runs at a different temperature from glass, which changes condensation |
| **Metal dome with flat glass windows** | Dome as above; windows of glass-ceramic cut by stove-glass shops: a round drilled ROBAX panel EUR 80 (Capska, 4 mm) [S9]; NeoCeram shapes (One Day Glass) [S9]; custom-cut NeoCeram by area (Buyglass, 4 mm, minimum 0.05 m² a panel) [S9]; Pyroceram and ROBAX cut to drawing (Fast Replacement Glass; a 3 in Pyroceram circle $155) [S9] | Dome plus $30 to $160 a window plus frames and gaskets (est.) | 2 to 8 weeks | Yes | **Pockets in the wall**: a flat 60 mm window leaves a 2.7 mm gap at its middle against our sphere, 80 mm leaves 4.8 mm, 100 mm leaves 7.6 mm (calc), plus the sheet and gasket thickness. The 2 mm-thick air curtain would dip into or jump over each pocket and leave its upstream part unwashed (est.) | **No**: poor view, more seals, the curtain disturbed exactly where you look |
| **Faceted dome**: flat panes of borosilicate or glass-ceramic in a frame of bent sheet | Frame: JLCCNC sheet metal [R1]; panes as above. Small tempered panes are not possible: tempering shops have minimum sizes of about 8 to 12 in [P04] | One tier of 12 to 16 panes: est. $500 to $1,300 for panes and frame | 2 to 4 weeks (est.) | Yes | One tier (a cone): the sphere bulges **9.6 mm** above it at mid-span, and the slope is 36 degrees everywhere instead of 17 to 56 (calc), so the nozzle and the curtain change. Two tiers: 2.4 mm bulge but a 19 degree kink between tiers and 24 to 32 panes. Around the circle, 12 facets sit 4.8 mm inside a circle at the rim, 16 facets 2.7 mm; the 16 panes are only 20 mm wide at the hub (calc) | **No**: the shape changes, dozens of parts and seals, against "fewer parts and steps" (brief 9.3) |
| **Flat glass disc with a hole on a metal skirt** | Dulles Glass (flat tempered rounds, 6 mm, centre holes of 1 to 4 in; the hole option $99.99) [S17, P04]; ROBAX round with a hole (Capska) [S9]; local glass shops | About $157 (Dulles 6 mm round $56.99 plus the hole option $99.99 [P04]); EUR 80 for a drilled ROBAX round of unstated size [S9] | 1 to 2 weeks | Yes | **Very different**: a flat ceiling, then a 90 degree corner into the skirt where the curtain separates; more volume under the lid | **No** for air tests; a heat-only material test at most |

### 5.2 Notes on the plastic options

- **The tint matters for the tests**: PEI is dark amber, PPSU amber [K09]; PSU is lighter, and "approaching water white" grades exist [S14]. Smoke can still be filmed through amber, less well.
- **Food contact and heat**: PSU is made from bisphenol A, which the EU has banned in food-contact plastics [K09 MED]; it does not matter for a test lid whose food is not eaten (ruling 8.12), but it rules PSU out of the product.
- **JLC**: JLCCNC's own list of plastics shows PC, acrylic, POM and Bakelite [R1]; PEI, PSU and PPSU were not found [S7]. Ask JLCCNC in the G1 enquiry whether it stocks PEI or PPSU blocks of 310 × 310 × 80 mm, for the record; even if it does, the stock price alone exceeds the glass route.

### 5.3 What the dome's shape does to the air (why "close" matters)

- The cap's twelve ribs touch the inside of the dome next to the hole, so the 2.0 mm nozzle gap follows the glass wherever it is [P1 3.5]. The nozzle's lip aims the jet along the glass there; the jet then runs down the inside of the dome as a thin curtain.
- A smooth sphere of a slightly different radius changes where the curtain thins and reaches the rim, but it stays attached: acceptable for P1 if the rule of 4.2 is met (est.).
- Steps, pockets and kinks are what break a wall jet: a step of the order of the curtain's thickness (2 to 10 mm along the dome, est.) makes it lift off and reattach further down. That is why windows and facets are rejected above.
- The dome's inside surface temperature controls how much steam condenses and drips back. Glass, polycarbonate and metal run at different inside temperatures for the same cook (glass conducts about 5 times better than polycarbonate [R1 memory]; aluminium about 160 times better than glass [general value]). **The "does it steam the meat" tests should be run on the glass dome.**

---

## 6. Recommendation for the first prototype

### 6.1 One dome for every hob: tempered glass from a lid factory

| Item | Specification | Why |
|---|---|---|
| Material | Clear soda-lime float glass, **fully tempered** after cutting, edging and drilling | Only clear material that takes the gas edge (200 C) and surface (100 to 150 C) with margin, and a cold splash (1.3, 1.4) |
| Thickness | Quote **3.2 mm and 4.0 mm**; choose 3.2 if the factory supplies fragmentation data for it at this size, else 4.0 | 4 mm is the usual 28 cm thickness [P04, K09]; 3.2 mm saves about 143 g (calc) |
| Shape | Spherical, **outer radius 172 mm** (rise 65.8 mm from the rim to the hole edge, 72 mm full cap over 280 mm); or the factory's nearest existing high-dome mould if it meets the rule of 4.2 | The air curtain and the nozzle were designed and simulated on this sphere |
| Outside diameter | **Set by the CAD job from the rim stack** (about 274 to 280 mm); ±1 mm | P1's rim stack needs the clamped feature about 7 mm above the seat plane [P1 3.4] |
| Centre hole | **92.0 +0.5/0 mm** (also quote 99.0 mm and ask for the largest they will temper), ground, polished, arrised both faces; no knob or vent hole | One-third rule (section 3 of the calculation); the lead chooses (9, issue 1) |
| Edge | Ground; fitted with a **304 stainless band with a flat outward flange** (the "G-type" or similar band; ask for its section) | The rim clamps the band's flange, as it clamps the PC dome's flange today; nothing hard ever touches the glass (6.3) |
| Quality | Fragmentation test with a square at the hole; thermal shock 180 K or more; maximum service temperature in writing | [K10] |
| Quantity | 5 per factory from two factories (10 domes): 2 for gas tests, 2 for induction tests, the rest spares and break tests | Two sources, because one may refuse the hole; spares, because glass is the part most likely to break in testing |

**Cost and lead time** (est., LOW until quoted): about **$60 to $750 per factory** with an existing mould, so **$120 to $1,500 for 10 domes from two factories**; plus **$300 to $1,500** if one factory makes a mould to our exact shape; plus US import duty (rate UNCONFIRMED). **3 to 6 weeks** to the door (2.3).

### 6.2 The hole: 92 mm or 99 mm

- **92 mm** meets the one-third rule for a dome of 276 mm or more (at 276 mm it is exactly one third; calc). It is the V4 value. With it, P1's printed nut collar (which needs the 99 mm hole) does not fit: the hub and nut go back to a V4-style fine thread, which cannot be printed [R1]. The architecture already names the fix as risk R-09's fall-back: **a machined POM hub and nut with a fine thread from JLCCNC** (est. $40 to $120 for the pair). On gas the nut sits under the dome in warmer air than on induction; the gas study says whether POM (about 100 C long-term [R1]) is enough or the nut should be machined 6061 aluminium.
- **99 mm** is 36 % of a 276 mm dome: past the rule of thumb. Lid factories may accept it on a domed lid (the rule was written for flat panes, and the 92 mm ligament is 23 times a 4 mm thickness [K10, calc]); no result confirmed it [S1, S17]. If a factory confirms 99 mm in writing, P1's printed hub and collar nut stay as drawn.
- **Either way, one hole size for every dome**, so that one hub, one nut and one set of gaskets serve the glass and the polycarbonate dome. The CAD should not freeze the hub until a factory has answered.

### 6.3 The dome's edge: clamp the stainless band, never the glass

- P1 today clamps the polycarbonate dome by a flat flange machined on it, between two silicone gaskets, under the clamp ring M-D05 [P1 3.4]. Glass cannot have such a flange in a small lot.
- **Proposal:** ask the factory to crimp a 304 stainless band on the glass edge, with a flat outward flange 8 to 10 mm wide (their standard band if its flange is wide enough; they supply its section drawing). The band's flange then takes the place of the PC flange in the rim stack: lower gasket, band flange, upper gasket, clamp ring, lock nuts. The CAD sets the glass's outside diameter so that the band flange sits at the PC flange's level (z about -66.4 to -63.4).
- What changes in the stack: only the thickness clamped (a band flange of about 0.4 to 0.6 mm instead of 3.0 mm of PC, UNCONFIRMED until the band drawing arrives), so **only the spacers' length changes** (bought part BP-29). Same seat ring, same clamp ring, same screws.
- **Fall-back if no band is offered:** the bare ground glass edge in a silicone U-channel for 4 mm plate (Polymax platinum silicone, rated -40 to 200 C; McMaster high-temperature U-channel to about 204 C [P04]), squeezed between the seat ring and a clamp ring formed to the glass's 54 degree slope. On gas that channel sits at its rating: the band is better.
- If the PC dome is ordered (6.4), **machine its flange to the same radii and level as the glass's band flange**, so that both domes drop into one rim.

### 6.4 While the glass is on its way

1. **Clear dome for the first air tests on induction: only if it saves time.** Keep the lead's gate G1 (JLCCNC quotes for the PC dome and, by ruling 8.21, the acrylic one). Order it only if the glass samples' confirmed date is more than about two weeks after the rest of P1's parts (est.); otherwise skip it and save $250 to $800 [R1] and a second set of interface parts. If ordered, draw it with the glass dome's hole and flange (6.2, 6.3). Its use rules stay: fan on, never on gas, no dishwasher [P1 3.4].
2. **A cheaper bought clear dome for smoke viewing only:** LightBulbSurplus 12013-CL polycarbonate dome, 12.13 in (308 mm) with a 13.13 in (334 mm) flange, $96.61 [P04]. Its height and profile are UNCONFIRMED: check them against the rule of 4.2 before buying, and cut its hole with a hole saw at low speed on a support [K10].
3. **Opaque mule for gas airflow and burner-abuse tests** (fan, filter, battery and part temperatures on gas, no view needed): a 12 in stainless basting cover or a 12-1/4 in aluminium wok lid, $9.50 to $26 [P04], with the centre cut by a bi-metal hole saw of the hub's hole size ($20 to $40 plus a $15 to $25 arbor [K10]), and a silicone strip round its lip [K10 A2]. Days, not weeks. **Do not use it for the steaming and condensation tests** (5.3).

### 6.5 Insurance if the lid factories fail (no factory takes the hole, or samples pass 6 weeks)

| Route | Cost | Lead time | Good for | Limits |
|---|---|---|---|---|
| **Borosilicate dome slumped to R 172 by a US specialist** (Rayotek class, [S4]) | Est. $600 to $2,000 (UNCONFIRMED) | Est. 3 to 6 weeks | Gas and induction, exact shape, real glass, about 530 g at 3.3 mm (calc) | Annealed: on gas only if the gas study's rim-to-centre difference is under about 100 K (1.4); supervised runs |
| **DURAN DN 250 desiccator lid, core-drilled** | About EUR 100 to 160 for the lid (DN 300 seen at EUR 137 to 155 [S5]; DN 250 price not seen) plus $40 to $120 drilling (est.) | 1 to 2 weeks | Gas heat tests with real glass | About 1.3 to 1.5 kg (calc, assumed walls), deeper and thicker than ours, not spherical; lift by the rim only |
| **Küchenprofi Universal lid COOK 28 cm, core-drilled** | Lid price not seen; drilling $40 to $120 (est.) | 1 to 2 weeks | Gas heat tests on 10 and 11 in pans, with its own silicone rim | Shape and height unknown; must be checked not tempered before drilling (3.5) |

Ask Rayotek for a quote in week 0 at no cost (7.4): if the factories fail, a week is saved.

### 6.6 The whole picture: cost and lead time for P1's domes

| Dome | Used for | Cost (est. unless tagged) | Lead time | Status |
|---|---|---|---|---|
| **Tempered glass, 10 pieces from two factories, existing moulds** | Gas and induction: every test | $120 to $1,500 | 3 to 6 weeks | **Recommended: order first** |
| Own R 172 bending mould at one factory | Same, exact shape | +$300 to $1,500 [K10 LOW] | +0 to 1 week | Lead's choice (9, issue 4) |
| Machined POM hub and nut for a 92 mm hole | Hub at the glass | $40 to $120 | With the JLC order | Only if the hole is 92 mm |
| JLCCNC PC dome (or acrylic) | Early air tests, induction only | $250 to $800 [R1]; acrylic probably less (UNCONFIRMED) | 1 to 2 weeks after the quote | Optional (6.4) |
| Stainless basting cover or wok lid with hole saw | Gas airflow and abuse mule | $12 to $30 plus $35 to $65 of tools [P04, K10] | Days | Recommended, cheap |
| Insurance (6.5) | Gas heat tests if glass fails | About $150 to $2,000 by route (est.) | 1 to 6 weeks | Quote only |

**Order of actions:**
1. **Week 0:** the CAD job draws the glass dome (2.2) once the lead has ruled on issues 1, 2, 4 and 6 of section 9. Send the request of 7.1 to Shixing, Meanco and one silicone-rim maker; ask for their existing high-dome 28 and 30 cm section drawings at the same time. Send the JLCCNC questions of 7.2 with gate G1. Ask Rayotek (7.4). Buy the mule (6.4 item 3).
2. **Week 1 to 2:** compare the factories' answers; pay for samples at the two best; the CAD fixes the hub (92 or 99) and the spacer length from the band drawing.
3. **Week 4 to 6:** the glass arrives. Check each dome against the drawing with a printed profile gauge (a JLC3DP template of the R 172 section, a few dollars; 9, issue 8), measure the hole and the band flange, then build.

### 6.7 Rules for the glass dome in P1

- Silicone on both faces at the hole and on both faces of the band flange; at least 1 mm of radial clearance between the hub and the glass hole; no metal ever touches the glass [K09].
- The nut locates on its gasket, not on the glass: design for the glass's tolerances (outside ±1 mm, hole ±0.5 to 1 mm, hole position ±1 mm, dome height ±1.5 to 2 mm [K09 LOW]).
- No extra holes for sensors: tape thermocouples to the glass with polyimide tape and run the wires under the rim. Any hole must be in the drawing before tempering (9, issue 6).
- Tempered glass rarely breaks, but when it does it breaks completely into small pieces, and the module then drops toward the pan [K09]. Gas tests are never left unattended; a fire blanket and gloves are at hand (as the safety kit BP-27 [R2]).
- Ship and store each dome in its own carton with the hole edge resting on nothing [K10].

---

## 7. What to ask for in each quote

### 7.1 Lid factories (Shixing, Meanco, a silicone-rim maker)

> We are a small hardware company building a cookware-lid prototype. Please quote samples of a tempered glass lid made to the attached drawing (PDF, DWG and STEP).
> 1. Clear soda-lime float glass, fully tempered after cutting, edging and drilling. Thickness: please quote 3.2 mm and 4.0 mm.
> 2. Round, domed: spherical, outer radius 172 mm, outside diameter [from the drawing] ±1 mm. If you have an existing high-dome mould of 28 or 30 cm, please send its section drawing (heights at several radii) and quote it as option B.
> 3. ONE centre hole, 92.0 mm +0.5/-0 mm, centred within 1 mm, ground and polished, arrised 0.5 to 1 mm on both faces. Please also quote a 99.0 mm hole, and tell us the largest centre hole you can temper in this lid. No knob hole, no vent hole.
> 4. Edge ground. Fitted with your 304 stainless band with a flat outward flange 8 to 10 mm wide (please send the band's section drawing). Option: no band.
> 5. Tempering to GB 15763.2 or EN 12150-1; fragmentation test including a 50 × 50 mm square at the centre hole; thermal-shock test of 180 K or more. Please state the maximum service temperature.
> 6. Quantity: 5 samples. Please also give prices at 100, 500 and 1,000 pieces.
> 7. Please state: sample price; any mould, set-up or sample fee, and whether it is credited against a later order; sample lead time; express freight to [city, country]; how each lid is packed.

Notes for the founder: send it through each storefront's "contact supplier" form; ask for written answers to items 3 and 5; pay a mould in stages if possible (50 / 40 / 10 [S18]).

### 7.2 JLCCNC (add to the gate G1 enquiry)

- The PC dome and the cast acrylic dome as already ruled, **drawn with the glass dome's hole and flange position** (6.2, 6.3).
- Whether JLCCNC stocks PEI (Ultem) or PPSU blocks of 310 × 310 × 80 mm, and the price (for the record; not recommended, 5.1).
- A machined POM (and a 6061) hub and nut with a fine thread, if the hole is 92 mm (6.2).

### 7.3 Glass shop or scientific glassblower (only for an annealed borosilicate stand-in)

> Please quote diamond core-drilling one hole of [92 or 99] mm, centred within 0.5 mm, through a curved annealed borosilicate lid [desiccator lid DN 250 / borosilicate pan lid], wall about [4 to 6] mm; wet; half from each face or with a backing; both edges arrised. I will check it is not tempered first. I can supply a printed support that matches the lid's shape.

### 7.4 Borosilicate slumping specialist (Rayotek class)

> Please quote 2 to 3 domes: Borofloat 33 (or equivalent borosilicate), 3.3 mm (or 5.0 mm), slumped to a spherical cap of outer radius 172 mm, about 72 mm high over 280 mm; annealed; edge ground at [diameter from the drawing]; one centre hole of [92] mm core-drilled after slumping, edges arrised. Please state the mould charge, the price per dome, the profile tolerance and the lead time.

### 7.5 Lab distributor (desiccator lid)

> DURAN (DWK) desiccator lid DN 250 with knob (or with GL 32 outlet): price, stock, and the lid's weight and wall thickness.

---

## 8. Not confirmed: the founder's check list

**Lid factories**
1. Whether Shixing, Meanco or any lid maker will temper a 92 mm (and a 99 mm) centre hole in a 276 to 280 mm dome; the largest hole each will accept.
2. Sample price, mould or set-up fee, sample lead time and freight for a custom drawing; whether a mould to R 172 is needed or an existing high-dome mould is close enough (rule of 4.2).
3. The section drawing and flange width of each factory's stainless band; whether a band can be crimped on a dome with a large centre hole.
4. Whether 3.2 mm glass is offered at this size, with fragmentation data; the heat and thermal-shock ratings in writing.
5. US import duty on glass kitchenware from China in 2026 (HTS 7013.49) [K12].
6. Profiles (heights at radii) of the Riess "high" and Rösle 28 cm lids, and of the factories' existing high-dome moulds.

**Glass stand-ins**
7. Küchenprofi Universal lid COOK 28 cm: height, profile, knob fixing, price, US availability, and whether its borosilicate is tempered (the polariscope check of 3.5, and Küchenprofi's customer service).
8. DURAN DN 250 desiccator lid: price, weight, wall and flange thickness, and its profile.
9. Rayotek (or another US slumper): whether they will slump a 280 to 300 mm borosilicate cap to R 172, the mould charge, price and lead time.
10. The cost of core-drilling a 92 to 99 mm hole in a curved borosilicate part at a local shop.
11. Borofloat's allowable rim-to-centre temperature difference (SCHOTT's datasheet values were not in the search results [S10]); the 120 to 180 K of [K10] is recalled.
12. Pyrex "Classic" 28 cm lid: material.

**Other routes**
13. LightBulbSurplus 12013-CL dome: height and profile.
14. JLCCNC: PEI or PPSU stock and price; PC and acrylic dome prices (gate G1).
15. Spun-metal dome price for one piece at R 172 (no price found [S12]).
16. Prices of glass-ceramic windows for a metal dome (only a EUR 80 ROBAX round of unknown size was seen [S9]).

**Numbers in this report that are estimates**
17. All the "(est.)" costs and lead times of sections 2.3, 5 and 6; the desiccator lid's mass (assumed walls); the stress at the hole edge as half the restrained value; the borosilicate design stresses.

---

## 9. Issues for the lead

1. **Hole size for P1's domes: 92 mm or 99 mm.** Glass by the one-third rule wants 92 mm or less at 276 to 280 mm; the P1 PC dome uses 99 mm for the printed collar nut (ruling 8.5). Recommendation: one hole for every dome; quote both; design the hub for 92 mm with the machined POM hub and nut (R-09's fall-back) unless a factory confirms 99 mm in writing before the CAD freezes the hub.
2. **The dome's edge on glass.** The PC dome's machined flange cannot exist on glass. Recommendation: the factory's stainless band with a flat flange becomes the clamped feature (6.3); the PC dome, if made, copies its radii and level; only the spacers change. Fall-back: a silicone U-channel on the bare edge (at its 200 C rating on gas).
3. **Mass.** Glass adds about 300 g (3.2 mm) to 440 g (4.0 mm) over the 275 g PC dome (calc). The 1,300 g target for P1 with Module B (ruling of section 8) assumed the PC dome; it needs re-basing for a glass P1.
4. **Our own mould or an existing one.** Our own R 172 mould costs about $300 to $1,500 and keeps the simulated shape; an existing high-dome mould costs nothing extra if it passes the rule of 4.2 (inside height at r 100 within 5 mm; slope at the hole within about 3 degrees). Recommendation: ask for both and decide on the answers.
5. **Is the PC dome still needed?** With glass serving both hobs, the machined PC dome is a time-saver, not a requirement. Recommendation: keep gate G1's quote; order only under the rule of 6.4 item 1.
6. **The taped-shut ring of 12 holes (ruling 8.9).** On glass it must be in the drawing before tempering: 12 holes of 10 mm at r 118 meet the hole rules (10 mm ≥ thickness; about 15 mm from the edge and 52 mm apart; calc and [P04] rules) but add cost and fracture origins. Decide before the request of 7.1 goes out: in all samples, in half, or none.
7. **Annealed borosilicate on gas** is acceptable only if the gas study shows a rim-to-centre difference below about 100 K (1.4). The gas study should report that number for the dome.
8. **A printed profile gauge** of the R 172 section (JLC3DP, a few dollars) lets the founder check every glass dome on arrival; suggest it to the CAD job as a tool part.
9. **Hot parts at the hole on gas:** glass conducts heat to its hole edge better than PC, so the hole gaskets and the nut see warmer surfaces than in the PC analysis. The gas study should give the glass temperature at r 46 to 66.
10. **Steaming tests belong on glass.** A PC or metal dome runs at a different inside temperature and gives a different amount of condensation (5.3).

---

## 10. Sources

**This step's searches** (full notes in `R4_search_log.txt`):
- [S1] Lid makers and listings: [Yiwugo listing 925063358](https://en.yiwugo.com/product/detail/925063358.html), [Meanco volcano-shape lid](https://meancoglass.en.made-in-china.com/product/oZUtCjzcArfq/China-Volcano-Shape-Tempered-Glass-Lid.html), [Shixing company profile](https://shixingcn.en.alibaba.com/company_profile.html), [Master Xiao company profile](https://masterxiao.en.alibaba.com/company_profile.html), [Nantong Hengjia lid on HKTDC](https://sourcing.hktdc.com/en/Product-Detail/Tempered-Glass-Lid-1X10BLEV), [display cloche D25 x H40 cm](https://glassproducts.en.alibaba.com/product/60642740840-805118769/Glass_Dome_Display_With_Wood_Base_D25_x_H40cm.html)
- [S2] Sample and lead-time terms: [Meanco drawings of lid types](https://meancoglass.en.made-in-china.com/product/UqlmaLZHJCTR/China-Drawings-for-Glass-Lid-Types.html), [Shixing profile](https://shixingcn.en.alibaba.com/company_profile.html), [HKTDC listing](https://sourcing.hktdc.com/en/Product-Detail/Tempered-Glass-Lid-1X10BLEV)
- [S3] 28 cm lid heights: [Rösle glass lid 28 cm](https://www.roesle.com/en/glass-lid-oe-28-cm), [Riess glass lid high 28 cm](https://www.riess.at/en-GB/product/0698108-glass-lid-high-o-28cm), [Fissler Adamant glass lid 28 cm](https://global.fissler.com/en/products/adamant-glass-lid-28cm), [AEG glass lid](https://shop.aeg.co.uk/cooking/cookers-ovens-hobs/accessories/multi-functional-glass-lid-enhances-cooking-ease-and-efficiency/p/9029867083), [Staub domed glass lid 28 cm](https://www.zwilling.com/ca/staub-lid-domed-28-cm-40501-028/40501-028-0.html)
- [S4] Borosilicate domes: [Rayotek borosilicate moulding](https://rayotek.com/borosilicate_molding.htm), [Rayotek glass moulding](https://rayotek.com/glass_molding.htm), [McDanel glass dome moulding](https://mcdanelceramics.com/glass-dome-molding), [findlight glass domes](https://findlight.net/optics/lenses/spherical/glass-dome), [Avantier large optical domes](https://www.globalspec.com/FeaturedProducts/Detail/Avantier/Large_Optical_Domes/347910/1)
- [S5] Desiccator lid prices: [Avantor VWR desiccators](https://www.avantorsciences.com/export/en/product/3619563/vwr-desiccators), [Fisher FI DURAN lid GL 32](https://www.fishersci.fi/shop/products/duran-desiccator-lid-threaded-outlet-type-mobilex-gl-32-suitable-all-types-bases-4/p-7189203), [Fisher IE DURAN lid with knob](https://www.fishersci.ie/shop/products/duran-desiccator-lid-knob-suitable-all-types-bases-5/p-7189505), [Fisher NL DURAN lid NS 24/29](https://www.fishersci.nl/shop/products/duran-desiccator-lid-standard-ground-joint-stopcocks-ns-24-29-type-novus-suitable-all-types-bases-5/p-7189283), [Fisher US DURAN DN 300 lids](https://www.fishersci.com/shop/products/duran-dn-300-dessicator-lids/09841081), [Sigma-Aldrich Z317837](https://sigmaaldrich.com/FI/en/product/aldrich/z317837)
- [S6] Desiccator dimensions: [DWK DURAN desiccator base](https://www.dwk.com/duran-desiccator-base-without-outlet?switch=DE), [DWK DURAN lid with knob](https://www.dwk.com/duran-desiccator-lid-with-knob?switch=BR), [Fisher UK DURAN knobbed lid](https://www.fishersci.co.uk/shop/products/duran-desiccator-flat-flange-no-connection-knobbed-lid/10199080)
- [S7] Machining PEI, PSU, PPSU: [Protolabs CNC plastics](https://protolabs.com/services/cnc-machining/plastics), [Xometry Ultem 1000](https://xometry.com/capabilities/cnc-machining-service/ultem-1000), [RapidDirect PEI](https://www.rapiddirect.com/materials/pei-cnc-machining/), [Hubs PEI](https://hubs.com/cnc-machining/plastic/pei)
- [S8] PSU stock prices: [Zoro polysulfone 12 x 3 x 3 in](https://www.zoro.com/professional-plastics-natural-polysulfone-12-l-3-w-rsulfna3000/i/G800932027/), [Interstate Plastics PSU sheet](https://www.interstateplastics.com/Polysulfone-Natural-Sheet-PSUNE~~SH.php), [McMaster polysulfone](https://www.mcmaster.com/products/polysulfone-sheet-stock), [Curbell PSU](https://www.curbellplastics.com/Materials/PSU)
- [S9] Glass-ceramic panels: [Capska round drilled ROBAX](https://capska.com/en/glass-with-drilling/14414-round-glass-for-fireplace-insert-with-hole.html), [Buyglass 4 mm NeoCeram](https://buyglass.co/glass/4mm-neoceram-ceramic-glass-custom-cut-for-stoves-and-burners), [SCHOTT ROBAX variants](https://www.schott.com/en-gb/products/robax-p1000332/product-variants), [One Day Glass NeoCeram shape](https://www.onedayglass.com/our-products/half-circle-with-notch-3-16-neoceram-thickness-ceramic-glass/), [Fast Replacement Glass custom cut](https://www.fastreplacementglass.com/custom-cut-glass)
- [S10] Borofloat limits: [SCHOTT Borofloat technical details](https://www.schott.com/en-gb/products/borofloat/technical-details)
- [S11] Pressed borosilicate covers: [Lukas Light moulded covers](https://lukaslight.com/products/custom-molded-explosion-proof-lights-cover/), [Jinan Honhai Glass](https://m.made-in-china.com/company-honhai060306/), [explosion-proof borosilicate lampshade listing](https://china.org.ru/product/60822893077)
- [S12] Metal spinning: [Helander metal spinning](https://www.helandermetal.com/services/metal-spinning/), [Xometry metal spinning](https://www.xometry.com/capabilities/cnc-machining-service/metal-spinning/), [Century Metal Spinning on Thomasnet](https://www.thomasnet.com/company/century-metal-spinning-co-437626/catalog/item/8582-1001-1001), [Royal Metal Spinning](https://sites.google.com/royalmetalspinning.com/royalmetalspinning/home)
- [S13] Hole drilling prices: [Angi glass cutting cost](https://angi.com/articles/how-much-glass-cutting-cost.htm), [howmuchisit glass cutting](https://www.howmuchisit.org/?p=23532), [Airtasker glass cutting cost](https://www.airtasker.com/glaziers/glass-cutting/price/glass-cutting-cost), [Reef Central drilling quote](https://forums.reefcentral.com/threads/i-got-a-quote-today-of-120-to-drill-three-1-3-4-holes-in-3-8-glass.1064181)
- [S14] Sulfone thermoforming: [Solvay sulfones processing guide](https://www.solvay.com/sites/g/files/srpend221/files/2018-07/Sulfones-Processing-Guide_EN.pdf), [Radel R-7700 thermoforming](https://www.solvay.com/sites/g/files/srpend221/files/2018-07/radel-ppsu-r-7700-thermoforming-en.pdf), [Udel PSU design guide](https://www.solvay.com/sites/g/files/srpend221/files/2018-08/Udel-PSU-Design-Guide_EN-v5.0_0_0.pdf)
- [S15] Kiln slumping: [Bullseye suggested slumping schedules](https://bullseyeglass.com/methods-ideas/suggested-slumping-schedules.html), [Bullseye mould tips](https://bullseyeglass.com/methods-ideas/tips-for-using-bullseye-slumping-molds.html)
- [S16] Borosilicate lids: [Küchenprofi glass lid high](https://www.culinaris.de/en/Kuechenprofi-Glass-lid-high/2309), [IKOO borosilicate casserole lid](https://ikooglass.en.alibaba.com/product/62468995328-804636614/oven_pot_casserole_glass_with_silicone_knob.html)
- [S17] Large holes: [Dulles Glass round with hole](https://www.dullesglass.com/table-tops/round/customizer/60rd6mmfptemh)
- [S18] Mould and sample fees: [NewBuyingAgent sample and mould fees](https://www.newbuyingagent.com/wiki/sample-mold-fees), [Garbo Glass on new moulds](https://garboglass.com/news/why-there-is-a-cost-to-open-new-mold-for-a-customized-glass-product-and-customers-how-to-clarify-all-details-before-producing.html)
- [S19], [S20] Küchenprofi universal lid: [Universal lid COOK](https://www.culinaris.de/en/Kuechenprofi-Universal-lid-COOK/47301), [Universal lid COOK, second listing](https://www.culinaris.de/en/Kuechenprofi-Universal-lid-COOK/47343), [Pyrex classic 28 cm lid](https://www.kitchenshop.eu/en/glass-lid-28cm-classic-pyrex)

**Earlier reports used:** `research/P04_dome_mech_fab_web.md` (lid makers, hole rules, Dulles Glass, bought domes, silicone U-channel), `research/K09_materials_thermal.md` section 3 (material limits, glass rules), `research/K10_domes_prototyping.md` (stress method, lid-making process, mule, core drilling), `research/K12_manufacturing_cost.md` (sample lots, duty), `proto/research/R1_jlc_processes.md` (JLCCNC materials, PC dome), `proto/research/R2_bought_parts.md`, `proto/docs/P1_architecture.md`.
