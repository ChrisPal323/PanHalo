# PanHalo V2: Materials, cleaning and assembly

Document E4 (materials and operations). 23 November 2026, revised for spec D3 the same day. Status: engineering draft for the founder and the lead engineer. **Nothing in it has been measured.** Every temperature, life, mass, cost and cycle time is an estimate until the tests in spec section 9.3 and the build plan have run.

**Confidential.** This document carries V2 specifics. Do not publish it. Do not send V2 drawings to a supplier without a signed non-disclosure agreement (for Chinese factories a non-use, non-disclosure, non-circumvention agreement) until the patent attorney has answered section 6.3 (lead §6).

**Basis.**
- Binding: `docs/V2_lead_decisions.md`, sections 1 to 9. Sections 8 (taller R 172 dome, 30 mm food headroom, 10 to 12.5 in rim with a steel trim band, module about 60 mm tall) and 9 (the rulings: flat mini-pleat cartridge with up-flow in a Ø148 basket, check-skirt deleted, temperatures, cell limits, electronics, prototype route, tracked open items) override everything else.
- Spec: `docs/V2_design_spec.md`, revision D3, which applies sections 8 and 9. Part numbers below follow D3 section 4.1 (lines 1 to 18, plus 2a for the trim band). "Spec" means D3 unless D1 or D2 is named.
- Cost: `docs/BOM_and_cost.md` is the cost authority (lead 9.1). Prices quoted here come from it, with its status words.
- CAD v3 (`cad/out_v3`, the run that carries the D3 cartridge and basket; read only, being rebuilt): masses, the rim profile and the fit checks.
- Research: K03, K04, K06, K09, K10, K11, K12, K14 (written without web access, then audited); P01 to P04 (web); R01, R02 (web).
- Analysis: the reviewed CFD (`analysis/cfd/README.md`, older geometry), the final-geometry CFD (`analysis/cfd/final/final_results.md`), the 1-D model, the D3 budgets (`analysis/spec_v2/v3_spec_sizing.py`).
- Sibling documents, for consistency: `electronics.md` (end-of-line electrical test, B8), `BOM_and_cost.md`, `build_and_test_plan.md`.

**Lead section 10 came after this revision (binding).** It overrides sections 8 and 9 where they differ: one seat plane for all four pans (the 10 in seal fin about 7 mm longer, the lid about 133 mm above every pan rim); a stepped basket (solid Ø148 drum, solid flange r 64 to 74, perforated cone with the mesh, solid dish floor; 30 mm of food headroom under the dish and 37 mm under the flange); a wider cartridge (frame Ø146, pleat field Ø138, about 0.108 m²) that seals on a ledge in the basket, with no down-gap; an air-wash nozzle (cap lip at r 76, 2.0 mm exit set by 12 ribs that touch the glass); a one-drum puck with one 4 mm outlet seam; and a 1,120 g hard mass limit once the fin is extended. Spec D4 and CAD V4 will carry it. **This document still describes the D3 parts.** The RFQ steps below already follow section 10 where it changes what you send this week (cartridge sizes; the basket RFQ held). Parts marked [§10] will change: the cap (nozzle lip and ribs), the frame and pack, the basket and its tray capacity, the rim's 10 in fin, the puck shell, and the masses in section 3 (Issue 24).

**Tags.**

| Tag | Meaning |
|---|---|
| [WEB Pxx], [WEB Rxx] | Seen on the web in that report (web-confirmed) |
| [recalled Kxx] | From memory in that knowledge report; not checked on the web |
| [unverified] | A guess, or nobody has seen it |
| (est.) | My own calculation or estimate, shown where it matters |
| [CFD] | The reviewed CFD runs, which used an older, provisional geometry with a working air-wash |
| [CFD final] | The final-geometry CFD of 23 November, reviewed values: steady, axisymmetric, still air, steam as a passive tracer (no condensation, so humidity figures are qualitative). It modelled the section-8 radial pack in a Ø145 basket, not the D3 flat disc or the section-10 stepped basket. Lead 9.2 says its dome-side flow is the same for D3; its authors add that the D3 band layout needs its own run for the short-circuit question. In it the fresh air short-circuits into the basket band |
| [CAD v3] | The CAD run that carries the D3 cartridge and basket. The CAD is being rebuilt; these values may change |
| **SAFETY** | A step with a lithium-cell, hot-surface, glass or fire risk |

---

## What to do first, in order

1. **Keep V2 private.** Put the questions in section 6.3 to a patent attorney this week. Question 3 decides whether the RFQs below can go out before a provisional is filed.
2. **Send the RFQs** with the specifications in 4.5 (glass), 4.6 (rim and small seals), 4.7 (cartridge) and 4.8 (trim band now; basket later). Glass: Ø280 × 3.0 mm at R 172 with a Ø92 hole. Rim: r 126 to 165 for 10 to 12.5 in pans with a brushed-steel trim band; say the 10 in seal fin will be about 7 mm longer (lead 10.2). Cartridge: the flat mini-pleat disc at the **lead section-10 sizes** (frame Ø146, pleat field Ø138, 10 mm pleats, ledge seal, nozzle lip at r 76 with 12 ribs), not D3's Ø132 field in a Ø140 frame; say the drawing follows from CAD V4. **Hold the basket RFQ** until CAD V4 draws the stepped basket of lead 10.2. The glass RFQ in `build_and_test_plan.md` 3.5 uses the same geometry; 4.5 adds tolerances, the clamp-zone waviness question, impact, heat-soak, optical and marking lines. Send one merged glass RFQ, not two.
3. **Send the cartridge and basket RFQs as sample and budget quotes, not tooling orders.** The air-wash fix of lead section 10 must still pass the CFD fix study and the fog test (lead 10.5, 10.7), and its fallbacks (lead 10.4) can still move the cap and the basket. Tooling waits for the week-4 gate (spec 9.4).
4. **Ask the lead to settle five points before the rim, cartridge and basket designs freeze** (Issues 1, 3, 5, 9 and 10 at the end):
   - the trim band's shape: CAD v3 draws a flat ring, the spec and the BOM a rolled and welded hoop;
   - how the LSR seals go onto a polypropylene cap (two-shot moulding or separate rings);
   - the potting compound family (silicone is the likely way to reach 140 °C);
   - comb support on both faces of the pleat pack;
   - **mass**: the items found here could add about 20 to 35 g (est.) to a lid that has 2 g of margin.
5. **Start the compliance folder** (K11 §12.7). Ask every food-zone supplier for the documents in table 1.3, including the cartridge potting compound.
6. **Two free actions:** email CARB for a written applicability answer, and run a trademark knockout search on PANHALO and HALO (section 5 row 5; section 6.3 question 7).
7. **Before pilot unit 1, build the end-of-line fixtures** in 3.4: a reference orifice for the puck and a sealed plate for the complete lid. K12: an orifice jig is the only way to catch a leaking gasket or a weak fan.
8. **Write the cleaning and care pages of the manual** from section 2.
9. **Track the lead 9.8 items** in section 7 until each has its test or quote.

---

## 1. Materials, part by part

Three tables cover the same parts. Table 1.1: what each part is made of, why, its look, and whether it goes in the dishwasher. Table 1.2: the temperature it sees against its rating. Table 1.3: its food-contact position and the paperwork it needs. Section 1.4 lists the rules that apply to every part. Masses are [CAD v3] unless marked.

### 1.1 Material, reason, finish, dishwasher

| # | Part | Material and grade class | Why this material | Colour and finish | Dishwasher |
|---|---|---|---|---|---|
| 1 | Dome glass, Ø280 × 3.0 mm, R 172, Ø92 hole; 541 g with frit | Soda-lime float glass, fully tempered. 3.0 mm is the baseline (lead 9.8); 3.2 mm with the trim band makes the lid 1,134 g, over the 1,100 g limit | Takes a gas-heated rim, scouring and dishwashers; inert; about $3 a piece; what every lid factory already makes (K09 §3, K10 B). Polycarbonate fails on heat, crazing, scratching and the EU bisphenol-A ban (K09 §3.3) | Clear. Graphite ceramic frit, lead- and cadmium-free, fired on the **outer** face: 12 mm band at the hole, 8 mm band at the edge, one alignment dot | Yes, as part of the dome assembly |
| 2 | Stepped rim, 4 seats (10 / 11 / 12 / 12.5 in at r about 128 / 139 / 149 / 158); 94 g | Platinum-cure silicone (VMQ), heat-stabilised (≥ 250 °C intermittent), 55 Shore A, post-cured; compression-moulded high-consistency rubber (HCR) | The usual food-safe rubber for a hot pan rim (FKM also takes the heat but is a fluoropolymer, so it is excluded). Platinum cure plus post-cure keeps volatiles and smell low (K09 §6). Silicone, not TPE, as lead 9.8 asks for seals | Warm grey, matte (lead §4). Expect slow darkening where it sits on the pan (K12 §3.4) | Yes |
| | *Rim profile [CAD v3]* | A U-channel on the glass edge (top lip over the edge frit from r 137, 0.8 mm grip layer under the glass from r 124); a 1.0 mm **seal fin** hanging under the glass whose foot is the 10 in seat (z −66); an outer land at z −73.0 to −73.9 for the 11 to 12.5 in seats, with locating ribs; a 1.1 mm brim that carries the trim band and ends in an R3 bullnose | | | |
| 2a | Rim trim band (baseline; left off in the all-silicone fallback); 45 g | 304 stainless, 0.3 mm. CAD v3: a flat ring r 142.4 to 162.4 (20 mm wide) on the brim top. Held by a **rolled edge over a moulded bead, no adhesive** (lead 9.8). Shape to confirm (Issue 1) | Lead §8.4 look. 304, never 201 or 430, on anything washed (K09 §5.1) | Brushed #4; passivated | Yes |
| 3 | Hub; 34 g | PPS-GF40, food-contact grade | Heat-deflection temperature 260 to 270 °C; UL 94 V-0 without an additive (so no PTFE anti-drip); no moisture growth, so the thread and bayonet stay to size; dishwasher-proof; about 0.3 W/m·K, so it is the puck's thermal break (K09 §4, spec 7.1) | Black, as moulded; hidden by the frit band and the puck | Yes |
| 4 | Clamp nut + 6 posts + locking tab; 23 g | PPS-GF40, food-contact grade | As the hub. The posts land on the cartridge cap at r 58 and set the air-wash slot height there (6.1 mm), so the material must not creep or swell. The tab stops the nut backing off (lead 9.8) | Black, as moulded | Yes |
| 5 | Glass gaskets G1 (above the glass), G2 (below); 11 g at 1.2 mm | Liquid silicone rubber (LSR), platinum-cure, 50A, **1.5 to 2 mm** (lead 9.8; adds 3 to 7 g) | Compliant clamp: no rigid part touches the glass (K10 B3). The thicker gaskets take up glass waviness | Not specified; hidden | Yes |
| 6 | Basket cup Ø148 with a flat tray (2 mm raised lip, underside z −36); 55 g | 304, 0.35 mm, drawn, pierced, hook features formed | Sees 75 to 105 °C in use with a working air-wash and up to 215 °C in fan-off abuse; dishwasher; the tray is the radiation shield and the drip catch (K09 §11.5) | Plain 3 mm band at the top, hex hole field z −22.5 to −34 (about 40 % open), rolled rim, welds inside: the tea-strainer detail (lead §4, K14 §9). Finish order bead-blast, weld, electropolish, passivate (lead 9.8) | Yes, top rack, rim down |
| 7 | Flame-trap sleeve; 9 g | 304 woven wire cloth, 40 mesh × 0.18 mm wire (0.455 mm opening), 2 layers, 11.5 mm band | Catches droplets. The opening is below the roughly 0.9 mm maximum experimental safe gap (MESG) of hexane-type vapour (K06 A4). Never called a flame barrier in customer copy (K11) | Natural, electropolished | Yes (welded into the basket) |
| 8 | **Cartridge** (consumable): flat mini-pleat disc with up-flow; 83 g | Rows 8a to 8h | | Ember-orange cap: the only coloured part | **Never washed** |
| 8a | Cap: cone (r 42 to 74, z −13.5 to −17.5), outer skirt to z −21, chimney (r 33.5 to 35, z −15.5 to +6.5) with bayonet ears; one moulding; cap 19 g + chimney 8 g | PP-GF30, heat-deflection ≥ 140 °C at 0.45 MPa (≥ 150 °C preferred, Issue 13), heat-stabilised, food-contact grade; rated 120 °C continuous (lead 9.4) | Cheapest resin that holds its shape at 100 °C, on a part that is thrown away (K09 §9.1). The cone is the air-wash slot floor | Ember orange (about Pantone 1655 C [recalled K14]) | — |
| 8b | Comb frame, Ø140 ring (r 68.55 to 70.05 [CAD v3]), 10 mm tall, with moulded comb ribs that hold the pleat spacing; 9 g | PP-GF30 as the baseline. **Flame-retardant or metal: open** (lead 9.8; section 7) | Same resin and tool family as the cap; the combs replace hot-melt beads (lead 9.2) | Black or natural (not specified) | — |
| 8c | Particulate pack: straight parallel pleats, field Ø132, 10 mm deep at 2.5 mm pitch (about 53 pleats), 0.110 m² gross, 0.099 m² net; 16 g | Wet-laid glass microfibre, F9/E10-low, laminated between two PET spunbond scrims (0.55 mm total). The lower scrim faces the dirty air | Mechanical efficiency that oil and heat cannot discharge; binder-limited to about 120 to 150 °C (spec 5.2, K06 A4). The scrims hold the fibres in. Grease collects on the underside and drips onto the tray (lead 9.2) | — | — |
| 8d | Perimeter potting: seals the cut pleat ends to the frame and the frame to the cap skirt (seal G9, dirty to clean); 5 g in CAD v3 (more likely about 12 g, Issue 9) | Polyurethane or silicone **rated 140 °C or more** (lead 9.2). Silicone is the likely family: filter-grade 2-part PU is recalled at 80 to 110 °C (some 120 °C) [recalled K06 A4]. No EVA, no hot melt | This is the factory dirty-to-clean seal; nothing in the field replaces it | — | — |
| 8e | Carbon plug Ø66 × 22 mm, 200 cpsi, in the chimney; 26 g | Extruded activated-carbon honeycomb, coconut-shell base, 0.35 g/cm³; perimeter sealed to the chimney with the potting silicone | Low pressure drop for its contact time (laminar channels, spec 5.2) | Black | — |
| 8f | Seals G4 (chimney lip in the well bore) and G5 (bead on the cap skirt where the basket hooks on) | LSR, not TPE (lead 9.8). Two-shot moulding or separate rings: open (Issue 3) | They renew with every cartridge, so the field seals that matter never age (spec 7.4) | — | — |
| 8g | Interlock magnet | N42SH NdFeB (150 °C grade), coated, mechanically captured in the chimney rim | Plain N grade weakens near 80 °C [WEB P04] | — | — |
| 8h | Pouch | Barrier foil pouch, heat-sealed | Carbon adsorbs smells from cardboard and air on the shelf (K06) | Lot code | — |
| 9 | Puck deck + skirt + bellmouth; 26 g | PBT-GF30, UL 94 V-0, non-PFAS grade (PPS-GF40 if tests A3/S2 require it); bayonet hooks black PPS | The standard fan-housing resin; 55 to 110 °C; V-0 next to the electronics (K09 §4.2) | Hidden; reads as shadow in the fresh-air gap | No: wipe |
| 10 | Upper shell (skin, motor boss, struts, drop lip); 41 g | PBT-GF20, V-0, non-PFAS | Resists grease and detergent; V-0 | Warm graphite, VDI 24 to 27 texture; struts matte black (spec Issue 13) | No: wipe |
| 11 | Head shell, neck, service top cap | PBT, V-0, non-PFAS | Encloses the cell, so V-0. Hard textured surface; no soft-touch paint, which goes sticky with kitchen oil (K14 §3.5) | Head warm graphite VDI 24 to 27; neck black | No: wipe |
| 12 | Halo light guide (three segments, opaque dividers) + floating cap | Light guide: **material and flammability class open** (lead 9.8); opal polycarbonate is the D2 choice. Cap PBT | Even diffusion; the head stays under 50 °C | Opal white light (3,500 to 4,000 K); cap warm graphite. No icons (lead 9.6) | No: wipe |
| 13 | Inlet guard + felt liner | 304, 0.5 mm, Ø4 holes, 63 % open; PET acoustic felt | A fixed finger guard, so the fan needs no switch (spec 5.3.2 layer 9). The felt absorbs blade tones | Natural; felt colour not specified | No |
| 14 | Fan: Ø80 wheel, outer-rotor brushless motor, 3 grommets; 32 g | Wheel PA66-GF30 or PPS-GF30; SH-grade magnets; class F insulation; 2 ball bearings with 150 °C non-PFAS grease; silicone 30A grommets | Rated 120 °C continuous, 150 °C survival (lead 9.4), in filtered air only | Hidden | No |
| 15 | Cell pack; 50 g | One 18650, 3.0 Ah, 75 °C discharge class (30Q class); protection rated 5 A or more (lead 9.5); resettable 72 to 77 °C cut-off, 5 A fuse and NTC inside the wrap; keyed latching connector rated 3 A or more per contact, not JST-PH (lead 9.6) | Lead D7, 9.5. Hardware protection that works with the microcontroller erased (spec 5.3.2) | Wrapped and labelled | No |
| 16 | Circuit board (PCBA) | FR-4, 4 layers, 1.0 mm, in two halves beside the cell [CAD v3]; acrylic or silicone conformal coat, not fluorinated; at least 1 mm of insulation gap to the cell (lead 9.5) | Coat against condensate. K11 §12.3 asks for a glass transition of 150 °C or more, which the spec does not state | — | No |
| 17 | Flex, wiring, exhaust NTC, 170 °C thermostat, Hall sensor, grommets, screws | Polyimide flex; silicone or cross-linked polyolefin wire (no PTFE or FEP); glass-bead NTC; A2 stainless screws | No PFAS hiding in wire or tape (K11 §2.7); no plated steel where it is damp (K09 §9.1) | — | No |
| 18 | Packaging | Kraft box, moulded-pulp cradle, manual, 0.5 m USB-C cable | No EPS. Cable with RoHS, phthalate and chlorinated-paraffin statements (K11 §12.5) | Kraft | — |

There is no check-skirt (G6) in the baseline (lead 9.2). If the optional experiment runs, cast the skirt in a printed mould; it gets no production tool.

### 1.2 Temperature seen against rating

"Normal" means Medium (4.0 L/s; the prototype set-point is 3.65 L/s), a 230 °C pan, electric or induction, **with the air-wash working** (the design intent, spec 6.3). The final-geometry CFD, where the fresh air short-circuits, is shown beside it where it changes the answer. All values are estimates; the K09 model is ±15 to 20 K.

| # | Part | Normal use | Hard use or gas | Fan-off abuse | Rating | Verdict |
|---|---|---|---|---|---|---|
| 1 | Glass | Inner mean 57 to 71 °C, maximum 78 to 93 °C (7.5 to 3 L/s) [CFD]; up to 102 °C over a 260 °C pan [CFD]. Short-circuited: inner mean 103 °C, maximum 118 °C, outer up to 115 °C [CFD final] | Gas: 105 to 145 °C mean, 150 to 250 °C at the rim [recalled K09, LOW]. Near-sealed rim (0.25 mm gap): local 168 °C at the glass edge over the 180 °C rim land [CFD, case T_Q5_gap0p25]. 260 °C pan, short-circuited: inner maximum 142 °C [CFD final] | 120 to 140 °C; about 180 °C on gas [K09 model] | About 250 °C continuous; about 200 K thermal shock [recalled K09]. RFQ asks ΔT ≥ 180 K | Ample on temperature. The real risks are thermal shock (hot glass into cold water) and chips at the edge or the hole |
| 2 | Rim | 120 to 200 °C where it sits on the pan [recalled K09, LOW]. Silicone maximum 154 °C at Medium, 181 °C over a 260 °C pan [CFD final]. The 10 in seal fin also sits in the dome air (156 °C mean in the short-circuited CFD) | 150 to 250 °C on gas | As hard use | About 200 °C continuous, 230 °C for limited hours [recalled K09]; heat-stabilised grade ≥ 250 °C intermittent (spec) | **Thin on gas.** Test A3 logs the rim (pass: ≤ 230 °C). Expect darkening |
| 2a | Trim band | Not modelled; on the brim outside the glass edge, roughly 80 to 170 °C (est.) | Up to about 200 °C on gas (est.) | — | 304: no limit below about 290 °C, where heat tint starts [recalled K09] | Fine for the metal. It is hot metal: never a grip (spec R14). The silicone under it grows about 2.5 % more than the steel per 100 K (calc), so check the rolled edge's hold after heat ageing (S4; Issue 2) |
| 3 | Hub | Well wall in the filtered exhaust, 73 to 78 °C; outer sleeve in room air (est., spec 6.3) | Gas: exhaust about 103 °C at Medium [spec 6.3, LOW]; make-up air 45 to 145 °C [K03, LOW] | Deck 61 to 83 °C in a soak [K09]; hub similar (est.) | PPS-GF40: heat-deflection 260 to 270 °C; relative thermal index 200 to 240 °C [recalled K09]. Rated 120 °C continuous (lead 9.4) | Large margin |
| 4 | Nut + posts | 30 to 60 °C: it sits in the room-air slot (est.). The make-up air was 35.6 °C with about 91 % of the exhaust drawn back in, in the short-circuited CFD with a 32 °C exhaust; with a working air-wash (exhaust about 70 °C) the same loop gives make-up air near 70 °C, and in still air the closed loop could go higher [CFD final, reviewed; axisymmetric, still air]. Lead 10.3 moves the outlet to cut this | 45 to 145 °C make-up air on gas | With no check-skirt, stack flow and steam can leave up the make-up path past the nut: about 100 °C steam (spec 2.3) | As the hub | Large margin |
| 5 | G1, G2 | 40 to 90 °C (est.) | Up to 110 to 145 °C on gas (est.) | 100 °C steam | Silicone 180 to 200 °C and more [K06 A4] | Large margin |
| 6 | Basket and tray | Tray 77 to 103 °C (7.5 to 3 L/s) [CFD]; 100 to 120 °C once oily [K09]. Short-circuited: tray mean 177 °C, 208 °C over a 260 °C pan [CFD final] | 125 to 165 °C on gas [K09] | 150 to 215 °C [K09] | 304: no limit in this range | Large margin for the steel. The tray now sits 4.65 mm under the pack's dirty face [CAD v3]: see row 8 |
| 7 | Sleeve | 60 to 100 °C (est.) | A brief flare: flame temperature | As the basket | 304 | Fine for the metal. The flame-trap action is LOW confidence until test S3 (K11) |
| 8 | Cartridge (cap, frame, pack, potting, honeycomb, seals) | Gas entering the pack = exhaust: 73 °C at Medium 4.0 (band 70 to 75.5), 74.6 °C at 3.65 L/s, 78 °C at Low, 66 °C at High; 81 °C over a 260 °C pan (spec 6.3). The reviewed CFD puts the mean face at 70 °C at about 4 L/s, peaks 8 to 9 K higher. Short-circuited: about 32 °C and supersaturated, over 200 % RH; about two-thirds of the steam condenses inside the lid, on the glass, the basket and the pack [CFD final] | Gas: about 103 °C at Medium; the 85 °C step-up then runs High, about 95.5 °C [spec 6.3, LOW] | 85 °C in a soak; 120 to 130 °C with the burner left on [K09 model]. The tray under the dirty face reaches 150 to 215 °C [K09] | Rated 120 °C continuous, 150 °C survival (lead 9.4, spec R12). Cap and frame PP-GF30: heat-deflection ≥ 140 °C at 0.45 MPa. Potting ≥ 140 °C (lead 9.2). Glass media and PET scrims 120 to 150 °C [K06 A4]. LSR 180 to 200 °C and more [K06 A4]. N42SH 150 °C [WEB P04]. Grease-loaded carbon: keep below 120 °C [K06 A4, LOW] | Fine on electric and induction. Gas sits below the 120 °C rating. **Fan-off abuse sits at the rating, the lower PET scrim faces a 150 to 215 °C tray 4.65 mm away (Issue 8), and the 150 °C survival point is above the caps' ≥ 140 °C heat-deflection floor (Issue 13).** Test S2 decides (≤ 150 °C, no deformation; log the pack underside). If the short circuit stays, the pack runs wet. An oil-loaded cartridge can self-heat (K09 §14.1, K11 hazard 16) |
| 9 | Deck | 55 to 78 °C (the fan inlet sees the exhaust) | 85 to 120 °C on gas [K09]; D3 gas exhaust 95.5 to 103 °C [LOW] | 61 to 83 °C with the isolated mount [K09] | PBT-GF30: heat-deflection 205 to 210 °C, thermal index 130 to 140 °C [recalled K09]. Rated 120 °C continuous (lead 9.4) | OK. PPS-GF40 is the fallback if A3 or S2 show more |
| 10 | Upper shell | Skin 40 to 60 °C; struts in 66 to 78 °C exhaust | 50 to 60 °C | 59 to 67 °C; 80 °C gas-like [K09] | PBT-GF20, thermal index about 130 °C | OK. Touch target: puck top ≤ 60 °C (R14) |
| 11 | Head, neck, service top cap | 30 to 46 °C [K08/K09 estimates] | 40 to 45 °C | 43 to 46 °C electric; about 59 °C gas-like [K09] | PBT, thermal index about 130 °C | Material fine. Touch target ≤ 50 °C (R14) |
| 12 | Halo and cap | As the head | As the head | As the head | Polycarbonate heat-deflection 125 to 135 °C [recalled K12]; material still open | Large margin |
| 13 | Guard and felt | Filtered exhaust 66 to 78 °C | About 103 °C on gas | About 85 °C | 304: none. PET felt 120 to 150 °C [recalled K06] | OK in use. A flare that reaches the guard could scorch the felt before the 170 °C thermostat opens: watch for it in S3 |
| 14 | Fan | Exhaust 66 to 78 °C; 81 °C over a 260 °C pan | 95.5 to 103 °C on gas [LOW] | 61 to 83 °C | 120 °C continuous, 150 °C survival (lead 9.4); grease and SH magnets 150 °C | OK on electric and induction; gas margin depends on A3. Grease life roughly halves every 10 to 15 K, but the product needs only 200 to 500 h (K09 §14) |
| 15 | Cell pack | 30 to 46 °C (est.) | 40 to 45 °C | 43 to 46 °C electric; about 59 °C gas-like (K09) | Charging only at 5 to 43 °C (firmware) behind the charger's NTC window; firmware discharge cut-off 65 °C; resettable cut-off 72 to 77 °C; 30Q discharge rating 75 °C (lead 9.5) | Targets: ≤ 45 °C in use, ≤ 60 °C fan-off (R13). Thin in gas abuse. S1 and S2 decide. Live-cell tests abort at 55 °C |
| 16 | PCBA | As the head; the charger adds about 1.3 W while charging (K08: about 34 °C steady) | | | FR-4 glass transition 130 to 150 °C; parts 85 to 125 °C | Large margin |
| 17 | Flex, sensors | Flex at the puck end about 85 °C; thermostat on the guard 70 to 110 °C (est.) | | | Polyimide flex; glass-bead NTC to 270 °C [WEB P03]; thermostat opens at 170 °C (provisional) | Pick a Hall sensor rated 125 °C or more: the deck can reach 83 to 120 °C |
| 18 | Packaging | Storage and transport only | | | | — |

### 1.3 Food-contact position and paperwork

**Zones** (K09 §8.2, K11 §2.6):

| Zone | What it means | Parts |
|---|---|---|
| 1. Drip-back | Inside the dome airspace; liquid can return to the pan | Glass underside, rim (with the 10 in seal fin under the glass), hub below the glass, clamp nut and posts, G2, basket, tray, sleeve |
| 1-adjacent | Drains into the tray, and a tilted lid can pour the tray | Outside of the cartridge: the cap cone (drips from the annulus run down it), the cap skirt, the frame, the potting at the perimeter and the pack's lower (dirty) face. K11: the cartridge is not in the drip path, but declare its materials anyway |
| 2. Air path, no return | Not food contact. Still: V-0 near the cell, RoHS and REACH | Cartridge interior (clean plenum, chimney, honeycomb, upper scrim), guard, felt, fan, deck, struts |
| 3. Hand contact | REACH, RoHS, California Prop 65 design limits | Upper shell, head, neck, service top cap, floating cap, halo, G1, trim band, outer face of the rim |
| None | | Cell pack, circuit board, wiring |

**Rules and evidence by material.** Costs are recalled lab ranges [recalled K11 §2.6, LOW]; turnaround 7 to 10 working days.

| Material (parts) | United States | European Union | What to collect | Rough cost |
|---|---|---|---|---|
| Tempered glass (1) | No specific 21 CFR section. Lead and cadmium matter only for decoration; the frit is outside, but specify it lead- and cadmium-free anyway (Prop 65, Canada) | Framework Regulation (EC) 1935/2004 only; no specific measure for glass | Supplier declaration; lead- and cadmium-free frit statement; one lead/cadmium test on the frit | $100 to 200 |
| Platinum silicone (rim 2; LSR seals G1 to G5; silicone potting if chosen, 8d) | 21 CFR 177.2600 (rubber articles for repeated use; extraction in water and n-hexane). A sealant or potting compound: 175.105 (adhesives) or 177.2600 once cured, food-grade neutral- or addition-cure only [recalled K11 §2.6] | 1935/2004. Silicone is not covered by plastics Regulation 10/2011: national rules apply (German BfR Recommendation XV: volatile organic matter ≤ 0.5 %; LFGB taste and odour test; the French order of 25 November 1992). REACH: siloxanes D4, D5, D6 below 0.1 % | FDA and LFGB reports **for each colour** and each compound; platinum cure only; post-cure ≥ 4 h at 200 °C for the rim and gaskets | FDA $150 to 300; LFGB $300 to 600 per colour |
| 304 stainless (2a, 6, 7, 13) | No specific section; ≥ 16 % chromium is accepted practice (NSF/ANSI 51) [recalled] | Council of Europe resolution on metals and alloys: release limits such as nickel 0.14 and chromium 0.25 mg/kg of food [recalled] | Mill certificate; passivation record (ASTM A967); one metal-release test on the finished basket | $200 to 400 |
| PPS-GF40 (3, 4) | The section usually cited, 21 CFR 177.2490, may cover PPS coatings only. Moulded PPS may rest on the resin maker's own food-contact notification [doubtful, K11 audit] | Plastics Regulation (EU) 10/2011: written declaration of compliance; overall migration ≤ 10 mg/dm²; for repeated use the third of three tests counts; test at the worst-case hot, fatty condition [recalled] | Resin maker's notification number and its conditions of use (temperature, fatty food, repeated use); a food-contact black masterbatch (colourants: 21 CFR 178.3297); one migration test on the moulded part | $300 to 700 per test regime |
| PP-GF30 cap and frame (8a, 8b) | 21 CFR 177.1520 (olefin polymers) for the resin; confirm the glass fibre, the orange colourant and any flame retardant are covered [unverified] | 10/2011 declaration | Compounder's and moulder's declarations. A flame-retardant frame grade adds its own statements (no PIP (3:1), no decaBDE, no PFAS) | Declarations only |
| Polyurethane potting, if chosen (8d) | Depends on the chemistry [unverified]; 175.105 as an adhesive [recalled K11 §2.6] | No harmonised rule | Declaration naming the grade and its service rating | Declarations only |
| Glass media, PET scrims, carbon (8c, 8e) | PET: 177.1630 [recalled K11]. No clear section for the others | No harmonised rule | Supplier statements: no fluorochemical finish, no antimicrobial treatment, fibre-shedding behaviour, binder and its wet strength, carbon self-heating test (for shipping refills) | Declarations only |
| PBT, light guide, felt (9 to 13) | Not food contact | Not food contact | RoHS, REACH substances of very high concern, PAH ≤ 1 mg/kg on skin-contact parts coloured with carbon black [recalled K11], non-PFAS V-0 statements | Screens $300 to 1,500 |

Other duties that come with food contact:
- **US:** there is no pre-market approval for housewares. Never write "FDA approved" (K11 §7.2).
- **California AB 1200:** publish a materials disclosure page. Stainless steel contains nickel and chromium (K11 §2.5.3).
- **EU:** traceability (Art. 17 of 1935/2004), good manufacturing practice (Regulation 2023/2006), and the glass-and-fork symbol on the pack unless food use is obvious (Art. 15).

### 1.4 Rules for every part

1. **No PFAS in any part PanHalo specifies, except inside the sealed cell** (K11 §2.7). Fluoropolymers hide in:
   - V-0 PBT, polycarbonate and flame-retardant polyolefins (PTFE anti-drip);
   - fan bearing grease (PFPE);
   - wire insulation (PTFE, FEP);
   - FKM O-rings;
   - ePTFE vents;
   - fluorinated conformal coats;
   - oil-repellent filter finishes.

   Write "UL 94 V-0 at the moulded thickness, non-PFAS grade, no PTFE anti-drip, with the resin maker's written statement" into every purchase specification (K11 §12.3). Claim only "no PFAS in any food-contact or fume-path part". Never claim "PFAS-free".
2. **No bisphenol-A plastics (polycarbonate, polysulfone) in zone 1** (EU Regulation 2024/3190). A polycarbonate halo would be zone 3, which is allowed. Keep it out of the steam path.
3. **No adhesives and no printed parts in zone 1** (K09 §6, §7). Every zone 1 part is glass, 304, silicone or food-grade PPS (spec R24). The trim band is held mechanically (lead 9.8). The cartridge, which also sits below the glass (zone 1-adjacent), adds PP-GF30, a potting compound rated 140 °C or more, LSR seals, carbon and a magnet; its declarations are in table 1.3. The prototype basket joint is a prototype-only exception: weld or crimp it, or use a food-grade neutral-cure silicone, not an acetoxy-cure RTV (K11 §2.6; Issue 21).
4. **UL 94 V-0 at the moulded thickness** for every plastic within reach of the cell, the board or the fume path. Each grade's UL card goes in the bill of materials (K11 §12.3). The cartridge cap and frame and the light guide are open departures from this rule (lead 9.8; section 7).
5. **Silicone, not TPE, for every seal** (lead 9.8): the rim, G1 to G5 and the grommets. TPE overmoulds swell with cooking oil (K14 §3.5).
6. **No aluminium, PA66, phenolic or 201 stainless on any washed part** (K09 §1).
7. **Passivate every formed or welded stainless part** (ASTM A967, citric) (K09 §5.3). The basket's order is bead-blast, weld, electropolish, passivate (lead 9.8).
8. **Fasteners in A2 stainless**, none exposed in zone 1.
9. **Markings that survive:** fired ceramic on the glass, laser marks on steel and PBT; no paper labels where a rub test applies (K11 §2.3).

---

## 2. Cleaning and care, from the user's side

These are the care rules for the manual. They follow spec D3 section 8 and the materials in section 1. In plain words: the **dome** (glass with its rim and hub) and the **basket** go in the dishwasher; the **cartridge** is thrown away when it is used up; the **power puck** is wiped.

### 2.1 What comes apart, and how many actions

Four pieces, no tools. The basket hooks onto the cartridge's orange cap, and the cartridge carries the bayonet, so the two come out of the dome together (spec 7.3).

| Piece | How it comes off | How it is cleaned |
|---|---|---|
| **Power puck** (puck, neck and grip head, one unit; 202 g) | Push the grip head down about 2 mm, turn 30°, lift. One motion | Wipe only |
| **Basket with the cartridge on it** | Turn the dome over like a bowl. Push the basket, turn about 20°, pull down. One motion | — |
| **Cartridge** | Hold it by its orange chimney and pull the basket down off the cap skirt (unhook) | Never washed. Replaced |
| **Basket** (64 g) | Free once it is unhooked | Dishwasher, top rack |
| **Dome assembly** (glass, rim, trim band, hub, nut, gaskets; 748 g) | Stays together for life. Never unscrew the nut | Dishwasher, bottom rack |

**Count, per cook.**

| Taking it apart | Putting it back |
|---|---|
| 1. Puck off | 1. Hook the basket onto the cartridge cap |
| 2. Basket and cartridge out of the dome | 2. Push the pair up into the dome and twist to the click |
| 3. Unhook the basket from the cartridge | 3. Puck on |

Three actions apart, three back, plus turning the dome over and back. That is the same count as D2. What is new in D3 is action 3: in D2 the cartridge lifted out of the basket; now the basket unhooks from the cap. The unhook must work with greasy fingers and without touching the cartridge's underside, which is its dirty face. The hook force is set at the pilot and checked in U1 (proposed).

### 2.2 After every cook

About 2 to 3 minutes of handling, plus the dishwasher (est.).

0. **Wait until the ring is dark, then until the parts are cool.** The fan may run on at Low for up to 10 to 15 minutes to cool the lid. The run-on stops after 15 minutes at most, so after a long sear the glass, tray, basket and cartridge can still be hot when the ring goes dark (spec 8).
   **SAFETY:** with the air-wash working the glass can be about 100 °C over a searing pan [CFD]; in the final-geometry CFD, where the air-wash short-circuits, the inner glass averages 103 °C and the tray 177 °C [CFD final]. The rim and its steel trim band sit on the hot pan rim (up to about 230 °C on gas, est.). Lift the lid by the grip head only. Carry it level: liquid grease in the tray runs out at a tilt of a few degrees (2.5). Set it rim-down on a heat-proof surface (a trivet or heat-proof mat), not on bare wood or laminate. Touch the glass, rim, trim band, basket and cartridge only when they are cool to the touch.
1. **Puck off.** Push, turn 30°, lift. Stand it on its three hooks. Wipe it with a damp cloth and a drop of dish soap, then dry it. If it needs charging, charge it once it is dry and cool, away from the hob (2.7).
2. **Basket and cartridge out.** Turn the dome over. Push the basket, turn about 20°, pull them out together. Keep them level: the tray holds the grease.
3. **Unhook the basket.** Hold the cartridge by its orange chimney and pull the basket down off the cap. Do this over the sink or a plate: the underside of the filter is where grease collects (lead 9.2). Set the cartridge down the way it sits in the lid, orange cap up, on a plate or a folded paper towel, away from the sink (Issue 14).
4. **Dishwasher.**
   - Dome on the bottom rack, on its edge like a large plate, or convex side up. Never bowl-up: it fills with water.
   - Basket rim-down on the top rack.
   - Normal programme and detergent.
   - The dome is about 330 mm across (332 mm [CAD v3]). Check it fits your rack (spec Issue 15).
5. **Hand-washing instead.** Hot soapy water and a non-scratch sponge. No steel wool on the basket or the trim band: it leaves iron particles that rust on stainless. The spec does not mention hand-washing; confirm this wording.
6. **Let the basket and the hub well dry** before you refit the cartridge. Shake the dome once, rim down, to empty water from under the trim band's rolled edge (Issue 2). Water on the cartridge raises its resistance and wets the carbon (K06 A4).
7. **Put it back together.**
   - Hook the basket onto the cartridge's orange cap. Any rotation is fine.
   - Push the pair up into the dome until the chimney enters the hub, then twist about 20° to the click.
   - Puck on, dot to dot. Push and twist.
   - One white sweep across the ring means "cartridge detected".

### 2.3 Weekly (or every 5 to 7 cooks)

About 5 minutes.

- **Puck outside.** Wipe the fresh-air gap at the foot of the puck, the outlet seam and the underside of the deck with a soft brush and a damp cloth. Never poke anything into the outlet.
- **Light ring and button.** Damp cloth only. No alcohol or degreaser sprays: a polycarbonate light guide can craze (spec 4.4).
- **Rim.** Look along the glass edge, under the rolled edge of the trim band and inside the 10 in seal fin for trapped water or grease (K09 §6). Dry them with a cloth. The band must sit flat with its edge closed all round; a loose or lifted band goes back to support.
- **Glass.** Look at the hole edge and the outer edge for chips or cracks. **SAFETY:** any chip or crack means stop using the lid (K11 §12.6 item 7).
- **Basket.** Mesh not torn or pushed in; hooks not bent; no rust spots.
- **Cartridge underside** (proposed; F3 will show what a used one looks like). If it is wet with grease and dripping, change it early.
- **USB-C port.** Dry and clean.

### 2.4 What is replaced, and when

| Part | When | How you know | Who | Notes |
|---|---|---|---|---|
| Cartridge | About every 30 cooks (estimate 19 to 37 for the filter, 18 to 36 for the carbon) | The ring pulses amber three times at switch-on, then shows the speed in white | User, section 2.6 | $9.99 each, $24.99 for three (lead D8). Life is an estimate until test F3 |
| Seals G4 and G5 | With every cartridge | — | Automatic: they come on the cartridge | LSR (lead 9.8) |
| Gaskets G1 and G2 | Not routine; only if cracked or leaking | Visual | Service only: needs the clamp nut removed | Spare part (spec 7.4) |
| Rim with trim band | Not routine; if it cracks, hardens, no longer seals, or the band works loose | Visual; fit on the pan | Service only (the dome assembly is permanent) | A wear part on gas (K09, K10); Issue 17 |
| Basket | Not routine; if the mesh is torn, a hook is bent or the cup is dented | Visual | Spare part | |
| Cell pack | When runtime per charge becomes too short (cell ageing) | The red low-battery blink comes early | User, through the service top cap ([CAD v3]: one screw under the button; the access route is still open, spec Issue 12) | EU: spare packs for at least 5 years after the last sale (K11 §5.3). **SAFETY:** fit only the PanHalo pack. Never fit a dented, swollen or wet pack. Take the old pack to a battery drop-off point, never household waste |
| Puck, fan, electronics | Not user-serviceable | Red 2 Hz blink with the fan stopped | Warranty | |

### 2.5 Where grease and condensate go

Plain words first: water and grease run down the glass back into the pan, or end up in the basket tray. The tray is the one place to clean every time.

- **On the glass.** Condensate and grease run outward along the inside of the glass to the rim and back into the pan; the hole edge is the high point. On a 10 in pan they run down the inside of the rim's seal fin. With a working air-wash this happens mainly in the first minute or two of a cold start; after that the glass stays above the dew point (fog margin ≥ 12 K) [CFD].
- **In the hub.** Drips in the fresh-air annulus (a humid start, or gas) fall onto the cartridge cap's cone, the dry fresh-air side, and run down it to r 74. From there they run down the outside of the basket's plain top band into the perforated band and drain inside the basket to the tray (spec 7.5).
- **In the basket.** Droplets hit the band and the mesh, or are thrown out at the sharp turn under the filter, and drain to the tray. Grease that the filter catches collects on its underside and drips onto the tray (lead 9.2).
- **With the fan off.** Condensate in the honeycomb and chimney runs down onto the clean (top) face of the filter, passes through it and drips to the tray (spec Issue 21). S2 checks that a filter wetted this way recovers once dry.
- **The puck.** Nothing drains from it: it sees only filtered air.

**The tray.** It is flat with a 2 mm lip, and its first holes start 1.65 mm above the tray floor. Level, it holds about 28 mL (est.). Tilted, it holds very little: about 8 mL at 1°, 2 mL at 3° and almost nothing at 10° (est., for liquid grease). Lifting and tilting the lid to stir therefore pours liquid grease out of the lowest holes, back into the pan if the lid is over it (Issue 7). Wash the tray after every cook. When frying in oil, do not let condensate run off a lifted lid into the hot oil (K11 §12.6).

**If the air-wash still short-circuits.** In the final-geometry CFD about two-thirds of the steam condenses inside the lid, on the glass, the basket and the filter, and the gas entering the filter is supersaturated [CFD final]. Until that is fixed (spec Issue 1), expect more water in the tray and a wet filter.

### 2.6 Changing the cartridge, and what the ring tells you

**The signal.** The ring pulses amber three times when you switch on, then shows the speed in white. There are no icons (lead 9.6). The trigger is the filter's resistance: media resistance ×2, inferred from fan speed and power at constant flow, with a weighted fan-hour counter as backup, set at about 30 cook-equivalents (spec 5.3.4). At that point Medium (prototype set-point 3.65 L/s) runs at its 4,690 rpm cap and delivers about 3.29 L/s, 10 % below its set-point, at about 46.8 dBA (est.).

**The change: 8 steps, 9 hand actions.** The steps are the same as an ordinary clean, plus the swap and the reset.

| # | Step | Hand actions |
|---|---|---|
| 1 | **Wait until the ring is dark and the cartridge is cool to the touch.** It can be 60 to 85 °C straight after cooking (K14 §5), and the run-on stops after 15 minutes at most. **SAFETY** | 0 |
| 2 | **Puck off:** push, turn 30°, lift | 1 |
| 3 | **Basket and cartridge out:** dome over, push, turn about 20°, pull | 1 |
| 4 | **Unhook the basket** from the old cartridge, over the sink | 1 |
| 5 | **Old cartridge into a bag:** the new cartridge's foil pouch or any bag, then household waste. Do not cut it open: it holds glass fibres between scrims. **SAFETY:** never throw it hot into the bin. Oil-soaked filters can self-heat (K11 hazard 16) | 1 |
| 6 | **New cartridge out of its pouch** just before fitting: carbon picks up smells from the air. Wash the basket now if you like | 1 |
| 7 | **Hook the basket onto the new cap; push the pair up into the dome and twist to the click** | 2 |
| 8 | **Puck on and reset the counter.** Puck on, dot to dot, push and twist. The ring makes one white sweep (cartridge detected), then one amber segment glows for 10 s. Hold the cap for 5 s inside that window to reset the counter (pattern proposed, spec 5.3.4). Missed the window? Take the puck off and refit it to reopen it | 2 |

The earlier version counted 7 grouped steps for the same work; this table counts each hand action. D3 adds no action over D2. The unhook in step 4 is the one to check in U1.

**No cartridge fitted:** one amber segment blinks and the fan is locked out in hardware (Hall sensor and magnet, spec 7.3). The basket cannot be fitted without a cartridge.

### 2.7 Never do this

- **Never immerse the puck, rinse it under the tap or put it in the dishwasher.** It holds a lithium cell and electronics; IPX4 means splashes only. **SAFETY:**
  - If it gets soaked, do not charge it. Leave it on a non-flammable surface, away from anything that burns, let it dry and contact support.
  - If it gets hot, swells, hisses, smokes or smells: do not charge it and do not pick it up with bare hands. If it is safe to do so, move it with tongs or an oven mitt onto a non-flammable surface (a metal tray, the sink or outdoors), away from anything that burns. If it smokes or catches fire, leave the room, close the door and call the fire service.
- **Never run the fan without a cartridge.** Never defeat the interlock with a loose magnet.
- **Never cook with the basket and cartridge removed, even with the fan off.** Hot fumes and grease then go straight up the well into the puck.
- **Never wash, vacuum or bake a cartridge to "refresh" it.**
  - Water ruins the glass-fibre media and wets the carbon.
  - Heat drives the stored odours back out.
- **Never put a hot dome into cold water or onto a cold, wet surface.** **SAFETY: glass**, thermal shock.
- **Never use a chipped or cracked dome.**
- **Never unscrew the clamp nut.** The dome assembly is permanent.
- **Never lift the lid by the rim or the steel trim band, and never pry at the band's edge.** It is hot in use, and its rolled edge is what holds it on.
- **Never use the lid in an oven, broiler or microwave.** Do not deep-fry or flambé under it. On gas, keep the flame within the pan base.
- **In a pan fire:** turn off the heat and leave the lid on. The fan stops by itself and the ring blinks red. **Never use water on an oil fire.**
- **Never charge on or next to the hob.** Charge only when the puck is dry and cool; charging waits if the cell is outside 5 to 43 °C.

---

## 3. Production assembly flow

### 3.1 Who makes what

The contract manufacturer (CM) buys finished sub-assemblies from specialist suppliers. K12 §12.5 advises buying glass, stainless, silicone, cartridge and fan tools directly, not marked up through the CM.

| Supplier | Delivers | Main operations | Key checks at the supplier |
|---|---|---|---|
| Lid-glass factory | Dome glass; possibly with the rim already fitted (K10 B1, K12 §3.4 suggest this) | Cut, edge-grind, cut and polish the hole, print the frit, bend on a stock high-dome form, temper | Hole and OD gauges, chips, polariscope, batch fragmentation and thermal-shock samples (4.5) |
| Silicone moulder | Rim **with the trim band fitted**; G1, G2, G3 in LSR; (G4, G5 if they are separate rings, Issue 3) | Compression moulding of the rim (HCR); LSR injection of the small seals; post-cure ≥ 4 h at 200 °C; fit the trim band and close its rolled edge over the moulded bead | Hardness, seat dimensions, flash off seal faces, post-cure record; band seated, edge closed all round, pull-off on a sample |
| Stamping house | Basket with the welded sleeve; trim band; inlet guard | Basket: draw, pierce, trim, roll the rim, form the hooks, bead-blast, weld the sleeve, electropolish, passivate (lead 9.8). Band: blank, form, curl, passivate (4.3) | Hole pattern, hook fit on a golden cartridge, weld pull on a sample, rust-free after a salt or humidity spot check; band flatness and curl |
| Injection moulders | Hub and nut (PPS); deck, upper shell, head family (PBT); light guide | Moulding (4.2) | First-article report; thread and post-height gauges |
| Fan maker | Wheel and motor on grommets, balanced | Mould (and weld) the wheel; wind the motor; balance; 100 % run test | Balance record (G2.5), current and speed at the test points (spec 5.1), running gap ≥ 1 mm in its fixture |
| Pack house | Cell pack | Cell, protection board (≥ 5 A), 72 to 77 °C cut-off, fuse, NTC, wrap, connector (≥ 3 A, not JST-PH), label | Open-circuit voltage, internal resistance, NTC value, cut-off continuity; UN 38.3 and IEC 62133-2 documents |
| Electronics assembler | Programmed, coated, tested board | SMT, conformal coat, flash, test | `electronics.md` B8 steps 1 to 7 |
| Filter maker | Cartridges in foil pouches | Section 3.2 | Section 3.2 |

### 3.2 Cartridge sub-assembly at the filter maker

The flat mini-pleat disc changes every station from D2: no pleat ring, no hot-melt beads, no side seam, no bottom cap. The cap, chimney and comb frame come from one family tool (`BOM_and_cost.md` 6.1). Stations are proposals for the filter maker to confirm.

| Station | Operation | Joining | Check |
|---|---|---|---|
| C1 Media in | Laminate the glass media between two PET scrims, or buy laminated roll | Lamination | Media Δp and efficiency per lot, charged and after IPA discharge (K06 A8); flat-sheet Δp 40 to 50 Pa at 5.3 cm/s |
| C2 Pleat | Mini-pleat (rotary or knife pleater) to 10 mm depth at 2.5 mm pitch | None: no hot-melt beads (lead 9.2) | Pleat depth and pitch; no cracked folds (glass media is brittle at the fold) |
| C3 Load the combs | Cut a pleat block to length; load it into the comb frame, each pleat tip in its comb slot (both faces if combs are on both, Issue 5) | Mechanical | Every pleat in its slot; no pinched, doubled or skipped pleats (light table) |
| C4 Cut round | Trim the block to the Ø132 field. About a fifth of the pleated media is lost in the corners (`BOM_and_cost.md` section 8) | Knife or die | Diameter; clean cut edge; no torn media at the cut |
| C5 Pot | Dispense the potting compound (rated ≥ 140 °C) into the gap between the pleat field and the frame, over the full 10 mm depth, and join the frame to the cap skirt. Proposed: one pour with the cap upside down. Cure as the compound maker says | Potting = seal G9, dirty to clean | No dry pleat ends, no voids (light table); fillet visible all round; cure check on a witness cup per batch (hardness); a cure test on our media before the first lot (some binders can stop an addition-cure silicone from curing [recalled, general practice]) |
| C6 Honeycomb | Insert the honeycomb plug into the chimney; seal its skin to the chimney wall with the same silicone (Issue 19) | Press fit + perimeter seal | Plug seated; no gap round its skin |
| C7 Magnet | Magnet into the chimney rim | Mechanically captured (no glue-only magnets, K11 §12.8) | 100 % field check with a Hall probe |
| C8 Seals G4, G5 | LSR (lead 9.8): two-shot moulded on the cap at the moulder (before C5), or separate LSR rings fitted into grooves here (Issue 3) | Two-shot or stretch fit | Lip and bead dimensions on a sample; rings seated all round |
| C9 Test | — | — | 100 % Δp at a reference cold flow (catches torn media and blocked or pinched packs); bypass per lot by particle counts up- and downstream (catches leaks at the cut pleat ends and the frame joint); mass (carbon ±5 %, K06); odour at 60 °C for 1 h on a sample (K06) |
| C10 Pack | Barrier foil pouch, heat-sealed; lot code; 3-pack box | — | Pouch seal on a sample |

Cycle time: a few minutes of labour per cartridge (est.). K12 puts labour and line overhead at $0.25 to 0.60 a cartridge; `BOM_and_cost.md` carries $0.45 for the flat disc's assembly and test at 1k [unverified]. The potting cure sets the work in progress (racks or an oven), not the labour.

### 3.3 Final assembly at the contract manufacturer

Station names are ST0 to ST12, so they do not clash with the spec's test IDs (S1 to S4). Joining methods marked "proposed" are not set by the spec. They need confirming in CAD (Issue 18). Touch times are estimates scaled from K12 §3.9.1 (CM line: 14.5 min touch time for a simpler module).

| Station | Work | Joining | Touch time (est.) | In-line check |
|---|---|---|---|---|
| ST0 Incoming QC | Sample every lot | — | Sampled, not per unit | AQL 2.5 major / 4.0 minor (K12). Glass: go/no-go gauges at 91.5 and 92.5 mm, chips over 0.5 mm rejected, polariscope on a sample. PPS: thread gauge and post-length gauge (the posts set the slot height at r 58). Rim: band seated, edge closed. Basket: hook fit on a golden cartridge. Cartridge: Δp and bypass per lot. Pack: 100 % voltage, resistance, NTC, cut-off continuity. Fan: run sample. Board: test record |
| ST1 Rim onto glass (skip if the glass factory fits it) | Press the glass edge into the rim's U-channel; the trim band arrives fitted | Stretch or press fit; no adhesive in zone 1 | 1.0 min | Rim seated all round (feeler at four points); seal fin not folded; no metal touching the glass |
| ST2 Hub and nut | Hub and G1 from above, in a fixture that indexes a hub lug to the frit alignment dot. G2 and nut from below. Turn the nut 90° to its hard stop; the locking tab engages | 4-start thread to a hard stop with a detent and a locking tab. The stop sets the preload, not torque (K10 audit) | 1.7 min (0.2 min for the slip check) | Tab engaged; gasket lips visible all round; no glass-to-plastic contact; dot aligned. **Slip-torque proof:** 3 N·m on the hub for 2 s with the glass held; the dot must not move (lead 9.8; proposed 100 %) |
| ST3 Grip head | Board halves into the head shell; USB-C receptacle with its seal (at the back of the neck [CAD v3]); build the service top cap (top land, halo segments and dividers, floating cap). Leave the top cap off: the flex goes in at ST4 and the pack at ST7 | Snaps plus hidden thread-forming screws (proposed); seals (G8) | 3.0 min | Cap travel and click; light-leak check with all LEDs on in a dark booth |
| ST4 Neck and flex | Flex through the neck to the board connector; seal both neck ends; fit the low-emissivity foil | Connector; grommet or potting at the neck ends (the spec allows either) | 1.0 min | Flex continuity on a fixture |
| ST5 Puck shell | Neck to the upper shell. Fan onto the shell's motor boss on its 3 grommets. Felt liners | Screws from inside the puck (proposed). Grommets pressed into pockets: no screw clamps through a grommet (K04 §11.7). Felt located by pins or a heat-rated adhesive (proposed) | 1.5 min | Wheel spins free by hand; no rub |
| ST6 Deck | Deck board with the Hall sensor; exhaust NTC in the clean plenum; 170 °C thermostat on the guard ring; inlet guard; close the deck; fit lip seal G3 (LSR) | Snaps or hidden screws (proposed); guard captured by the deck | 1.5 min | Running-gap gauge between bellmouth and wheel: ≥ 1 mm (lead 9.8; 1.09 mm nominal [CAD v3]); thermostat loop continuity |
| ST7 Cell pack | Plug the keyed connector; lay the pack across the head; apply the serial and rating label inside the battery access (spec 7.6); fit the service top cap with its screw and seal | Keyed latching connector (≥ 3 A); one screw; seal | 0.5 min | Seal seated; at least 1 mm of insulation between cell and board (lead 9.5). **SAFETY:** packs stored in a metal cabinet; damaged or dented packs quarantined, never fitted |
| ST8 Puck test and calibration | See 3.4 | — | 2.5 min | 3.4 |
| ST9 Lid end-of-line | Hook a basket onto the golden test cartridge; push the pair into the dome and twist; puck on; lid on the sealed fixture plate | Bayonets | 1.5 min | 3.4 |
| ST10 Charge and ship mode | USB-C 5 V for 15 s, then ship mode | — | 0.5 min | 3.4 |
| ST11 Clean, inspect | Wipe; cosmetic check against signed golden samples; serial (applied at ST7) matches the test record | — | 1.2 min | Gaps concentric within 0.1 to 0.15 mm (K14 §3.3); no scratches on the glass or the brushed band; band edge closed all round; frit dot visible |
| ST12 Pack-out | Section 3.5 | — | 2.0 min | Weigh every sealed box: it catches a missing basket (64 g) or cartridge (83 g plus pouch). Glass thickness tolerance alone moves the box by about ±35 g (est.), which hides a cable or manual: check those with a pocket-fill check |

**Line totals (est.).**
- Touch time is about **18 minutes** a unit (17.9: the check-skirt station is gone, the slip-torque proof is added), or about **21 minutes** with handling and rework (÷ 0.85, K12).
- That is above K12's 14.5 minutes because V2 has a separate head, neck and puck.
- At $5 to 7.50 an hour (CM rates [recalled K12]) that is $1.76 to 2.63 of direct labour. `BOM_and_cost.md` carries $3.00 / $2.60 / $2.20 at 1k / 5k / 10k (set-up and engineering included).
- With 8 to 10 operators the takt is 2.1 to 2.6 minutes: about 180 to 230 units per 8-hour shift.
- ST3 (3.0 min) and ST8 (2.5 min) are longer than that takt. Split ST3 between two operators and run two ST8 test fixtures (est.).

**SAFETY on the line.**
- Cut-resistant gloves and eye protection when handling glass and the 0.3 mm trim band.
- ESD control at ST3 to ST7.
- Lithium packs in a fire cabinet, with a written procedure for a hot or swollen pack.
- Never mail back a unit with a damaged battery (K11 §3.1).

### 3.4 End-of-line test

The board-level tests run at the electronics assembler (`electronics.md` B8, steps 1 to 7, including the interlocks measured after the load switch). These run on the assembled product.

| Test | Set-up | Measure | Pass |
|---|---|---|---|
| Flow, speed, power | Puck alone on the reference orifice fixture, at Low, Medium (the A5 value) and High | Fan speed and electrical power at each set-point. **Write them to EEPROM as the unit's clean curve:** the constant-flow control and the "filter due" estimate depend on it (spec 5.3.4) | Inside the window set from pilot golden units |
| Interlocks | Magnet fixture in and out; USB cable in | Fan state | Fan runs only with the magnet in and no cable |
| Noise and tones | Quiet box, Medium | A-weighted level and tones (third-octaves) | No tone above the pilot limit (`electronics.md` B8 step 10) |
| Leak and system | Complete lid with the golden cartridge on a sealed fixture plate (rim sealed), Medium | Dome under-pressure, plus fan speed and power | Inside the golden-unit window. A weak dome under-pressure means a leak at G1 to G4 or a slot that is too tall; a strong one means a slot that is too low or a blocked path. A leak at G5 bypasses only the band and flame trap and does not show here: check G5 seating by eye at ST9. D3's design value is −12.9 Pa hot at 4.0 L/s (−10.8 Pa at 3.65 L/s); the cold fixture value is set at pilot |
| Thermostat loop | Puck | Motor supply present through the 170 °C thermostat | Continuity |
| User interface | Button sequence | Ring: 2 segments, then 3, 1, 2; hold 1 s for off; the white sweep and the 10 s amber reset window after the puck is refitted | Correct sequence |
| Charge | USB-C 5 V | Charge current about 1.0 A within 10 to 20 s; fan inhibited while the cable is in | Pass |
| Ship mode | Pack arrives at ≤ 30 % charge (put that in the pack RFQ); enter ship mode | Unit wakes on USB | Pass |
| Record | — | Every value against the serial number | 100 % |

After ST9 the golden cartridge goes back to the fixture. The customer's cartridge ships sealed in its pouch (3.5). This keeps the shipped carbon fresh and teaches the swap on day one (K14 §11).

Fixtures: `BOM_and_cost.md` budgets $3,000 for end-of-line fixtures (flow, rpm, leak); K12 puts an orifice jig at $500 to 1,500.

### 3.5 Packaging

- **Box:** kraft box that ships in its own container (K12 §3.10). About 350 to 360 mm square and 160 to 170 mm tall (est.). The lid is 332 mm across and 138.6 mm tall overall, rim underside to head top [CAD v3], and the pulp needs room on every side. K12's 33 × 33 × 13 cm box was for an earlier, lower lid.
- **Cradle:** moulded pulp, no EPS.
  - The dome with the puck fitted ships convex side up, supported on the rim and around the hole. The hole edge bears on nothing (K10 B5). The seal fin and the trim band's edge bear on nothing sharp.
  - A pulp collar holds the puck so it cannot lever the glass.
  - **The basket ships loose in its own pulp pocket.** It cannot be fitted without a cartridge: the cartridge carries the bayonet and the basket hooks onto the cartridge cap (spec 7.3). The quick-start card shows the first assembly: cartridge out of its pouch, basket hooked onto it, the pair into the dome.
- **Separate pulp pocket:** the first cartridge in its sealed foil pouch; the 0.5 m USB-C cable; the manual and a quick-start card with pictograms. No wall adapter (K11 §2.5.4).
- **Lithium mark:** the UN3481 mark is printed on every retail box from day one (K11 §3.1). The master carton (4 units) also carries it.
- **Other markings:** country of origin; the food-contact symbol for the EU version; the California disclosure link (K11 §12.6).
- **Transit test:** qualify the box to ISTA 3A, or the Amazon method if that channel opens (K10 B5, K12 §3.10). Budget 0.5 to 1 % breakage until the drop test proves better (K10).
- **Cost option, not a decision:** K12 §3.10 suggests nesting the puck inside the dome, which cuts box volume by about 27 %. That changes the pack-out and the cradle; the lead decides.

---

## 4. DFM notes per custom part

### 4.1 Rules for all moulded parts

| Topic | Rule | Source |
|---|---|---|
| Draft | Polished faces 0.5°. Light texture (VDI 21 to 24) 1 to 1.5°. VDI 27 to 30: 2 to 3°. Rule of thumb: 1° plus 1° per 0.025 mm of texture depth. Design the draft into the form: a "near-vertical" side at 2° still reads as vertical | K14 §3.4, K12 §3.1.5 |
| Walls and ribs | 2.0 to 2.5 mm where the spec allows; ribs 50 to 60 % of the wall; avoid sudden steps (sink marks, warp) | K12, K14 §6 |
| Gates | On hidden faces only: inside the puck, under the head, inside a seam. Never on a sealing land or an optical face | K14 §6 |
| Parting lines | Hide them in a functional gap (the outlet seam, the fresh-air gap) or under an overhang (the head's underside). Where two materials meet, use a 0.6 to 1.0 mm shadow gap at least twice as deep as it is wide | K14 §3.3 |
| Undercuts | Each slide or lifter adds $600 to 1,500 and some flash risk. Design them out where a pass-through core works | K12 §3.1.1 |
| Colour | One master colour plaque and one texture plaque before tooling; the same tool shop textures all body parts | K14 §6, §12 |
| Glass-filled PPS | Mould at 135 to 150 °C on oil; hardened inserts (glass fibre wears P20). Brittle: 1.5 to 2 % elongation, so no snap fits, ≥ 1 mm radii at lugs, weld lines away from lugs. Shrink 0.2 to 0.3 % along flow and 0.5 to 0.8 % across, so flat rings warp unless ribbed | K09 §4, K12 §3.1 |
| Glass-filled PBT on show faces | Fibre can bloom on cosmetic surfaces above about 15 % glass. Texture hides flow lines | K14 §3.5 |
| Screws | Thread-forming screws into bosses; no brass heat-set inserts in production (saves $0.10 to 0.20 and an operation) | K12 §3.1.5 |

### 4.2 Each moulded part

| Part | Draft | Parting line | Gate (hidden face) | Walls | Texture | Watch-outs |
|---|---|---|---|---|---|---|
| Hub (PPS-GF40) | 0.5 to 1° on hidden faces; **≤ 0.25° on the 3 to 5 mm G4 seal land in the well bore** | Through the external thread (slides, as the spec says); the witness is hidden under the glass and the nut | Sub-gates on the tops of the annulus ribs, under the puck. Not on the G1 land, not on the well-rim land where G3 seals | Sleeve 2.75, well 1.3, ribs 1.2, flange 2.5 mm: a 2.3 : 1 spread, so blend the transitions | As moulded | (1) Well bore Ø70.4 against chimney Ø70.0: a 0.5° draft changes the bore by about 0.28 mm in diameter over its 16 mm length (est.), most of the 0.4 mm clearance. Dimension the bore and the chimney at the G4 seal land and at the ear zone, with the draft direction stated (Issue 19). (2) The 3 L-slots in the bore are internal undercuts. They can be moulded as pass-through windows with shut-offs and no side action: below the sleeve end they open only to the fresh-air side, which G4 already separates. Check in CAD. (3) The lug undersides need pass-through cores (not through the G1 land) or side actions. (4) Keep weld lines off the lugs, the L-slots and the notch for the nut's locking tab. (5) Choose the thread hand so the larger twist (puck release, 0.5 to 1.0 N·m) tightens the hub-to-nut thread; the locking tab then holds against the lock twist (lead 9.8) |
| Clamp nut + 6 posts + locking tab (PPS-GF40) | 0.5 to 1° | On the outer face | Edge or sub-gate on the lower face between two posts. Vestige ≤ 0.1 mm: it sits in the air-wash slot | Ring about 5 mm tall; posts Ø3 | As moulded | (1) Internal thread on an unscrewing core (spec). (2) The posts land on the cartridge cap at r 58 and set the 6.1 mm slot height there: hold their length tight (proposed ±0.1 mm) and gauge it at ST0. (3) The skirt groove is gone (no check-skirt), which removes two slides. (4) The locking tab is on brittle PPS (1.5 to 2 % elongation): make it a short, stiff key that drops into a hub notch at the end of the 90° turn, or a separate stainless spring clip; not a thin snap arm (Issue 20). (5) The tab and the detent must hold the hub at 3 N·m on the glass (lead 9.8) after heat ageing |
| Deck + skirt + bellmouth (PBT-GF30 V-0) | 1 to 1.5° (hidden) | At the skirt lip, inside the fresh-air shadow | Ring of sub-gates under the skirt. Not a diaphragm gate at the bellmouth throat: its trimmed vestige would sit on the lip that sets the running gap | 1.5 mm deck | As moulded | (1) The 3 bayonet hooks are undercuts (black PPS hooks in CAD v3). Use lifters; windows through the deck would leak clean air into the make-up channel. (2) The bellmouth lip (R6) sets the running gap to a wheel mounted on a different part (the shell boss): ≥ 1 mm allowing for grommet sag (lead 9.8; section 7) |
| Upper shell (PBT-GF20 V-0) | 1.5 to 2.5° on the near-vertical side at VDI 24 to 27 | Inside the outlet reveal: the dark seam hides it (K14 §3.3) | Centre pin gate inside the motor boss: radial flow, no weld line on the top skin | 1.5 mm skin | Warm graphite VDI 24 to 27 | (1) GF20 is above K14's ≤ 15 % guidance for show faces: fibre-bloom risk; check T1 shots. (2) Radial fibre orientation can dish the 1 mm crown; tune with ribs. (3) Struts are to be matte black but are moulded in the warm-graphite shell (spec Issue 13). (4) At 41 g it is the first mass lever (spec Issue 4) |
| Head shell, neck, service top cap (PBT V-0 family) | 1.5 to 2.5° at VDI 24 to 27; draft the side so the 23 mm disc does not read as two cones | Head: at the halo shadow gaps and the underside edge. Neck: at the end hidden by the head | Inside, under the board or the cap opening | 1.2 to 1.5 mm (spec) | Head warm graphite; neck black | (1) A family tool runs one colour per shot: the black neck needs its own cavity run or tool (spec Issue 13). (2) The light guide cannot share a PBT family tool (`BOM_and_cost.md` issue 10). (3) Battery access: CAD v3 uses a service top cap with one screw under the button; it must open with a common tool and keep IPX4 (spec Issue 12). Cross-head screw, not Torx (K11 audit: "common household tools") |
| Halo light guide (material open) | 0.5° on polished faces | At the inner edge, under the head | On the inner, non-optical wall. With three gates, the three weld lines fall under the three opaque dividers | 3 to 4 mm wide, 6 to 8 mm deep from LED to face (K14 §4.2) | Polished tool (SPI A2); light texture on the top face; inner surface textured | (1) The dividers need two-shot moulding or separate black inserts. (2) Uniformity ≥ 70 % per segment from a 50° view. (3) **Material and flammability class open** (lead 9.8): most flame-retardant polycarbonate grades carry a PTFE anti-drip additive (K11 §2.7), so ask for a non-PFAS grade or the lab's acceptance (section 7) |
| Floating cap (PBT) | 1° | Underside edge | Underside (snap-dome side) | 1.2 to 1.5 mm | As the head | Gap round the cap must be even: concentric datums, 0.1 to 0.15 mm (K14) |
| **Cartridge cap: cone, skirt and chimney** (PP-GF30, ember orange) | 0.5 to 1°; **near zero on the chimney OD at the G4 land** | At the outer edge of the cone, under the skirt | Diaphragm gate inside the chimney base (hidden, symmetric fill) | Cone 1.0 mm (spec; 1.2 mm in CAD v3), chimney 1.5 mm | As moulded | (1) **The cone is the air-wash slot floor.** Between the posts (r 58) and the exit (r 74) it is a 16 mm cantilever that sets the 3.7 mm exit gap. Specify its profile (proposed ±0.2 mm at r 74). Radial fibre orientation from the centre gate can dish it; radial ribs underneath, aligned with the clean-plenum flow, can stiffen it. (2) The skirt carries the G5 seal and the basket's hook features (not yet drawn). (3) A potting trough under the skirt joins the frame. (4) Bayonet ears at z −11.5 on PP-GF30 hold the ramp preload at 70 to 80 °C: check that the cap still pulls up onto the posts after S2. (5) Magnet pocket in the chimney rim with a mechanical lip or heat-stake. (6) Consistent orange is harder with glass fibre; set a colour plaque. (7) LSR does not bond to PP, and a hot LSR mould may distort PP (Issue 3) |
| **Comb frame** (PP-GF30; flame-retardant or metal open) | 0.5 to 1° | At the frame's mid-height or bottom edge | Two or three sub-gates on the outer wall | Ring 1.5 mm (r 68.55 to 70.05 [CAD v3]), 10 mm tall; comb ribs 1.4 × 1.0 mm [CAD v3] | As moulded | (1) The comb slots hold pleat tips at 2.5 mm pitch: teeth about 1 mm wide in glass-filled resin are a fine EDM detail with fill and tooth-breakage risk; check T1 shots. (2) CAD v3 draws two comb ribs on the dirty (bottom) face only. Up-flow pushes the pleats toward the clean face, so ask for support there too or prove the pack by test (Issue 5). (3) Round the frame's bottom outer edge R2: −2.4 Pa at Medium (spec 6.1). (4) The 2.55 mm gap between the pleat field and the frame wall is the potting gap; narrowing it saves potting mass (Issue 9). (5) Same family tool as the cap (`BOM_and_cost.md` 6.1) |
| Fan wheel (PA66-GF30 or PPS-GF30; fan maker's tool) | 0.5 to 1° | Between back-plate and shroud if two-piece (section 4.4) | Centre diaphragm gate in the hub: symmetric fill and weld lines, so the wheel starts near balance | Blades 1.0 mm (spec 5.1) | As moulded | Closed shroud: two-piece and ultrasonically welded, or a complex tool (K04 §7.1). Balance and material notes in 4.4 |
| **Rim** (platinum silicone, compression moulded) | 1 to 3° | Off the four seat faces (the seal fin's foot and the three seats on the outer land), off the U-channel lips and off the trim band's bead | Compression: no gate; vents and flash lines away from seal faces | 0.8 to 1.2 mm in the lips, fin and brim; a thick corner block under the glass edge, cored from inside [CAD v3] | Matte | (1) The 1.0 mm seal fin is about 10.6 mm tall and its foot is the 10 in seal face. In a compression mould the fin tip fills last, where trapped air leaves voids: vent it off the contact line. (2) The cored corner block must not leave blind pockets open to the dome: they hold grease and dishwater (K09 §6). (3) The brim is only 1.1 mm: CAD v3 notes that the steel band carries its stiffness, so the all-silicone fallback needs a stiffer brim, by a tool insert or its own profile (Issue 4). (4) The bead under the trim band's rolled edge must fill the curl (Issue 2). (5) Thick sections need a long cure; post-cure 4 h at 200 °C. (6) HCR compression is the launch route; LSR injection pays back only above about 20,000 to 50,000 a year (K12) and its tool for a ring this size is recalled at $15k to 40k (K10, LOW) |
| G1, G2 (LSR) and G3 (LSR lip) | — | Flash off the sealing lips | LSR injection | G1, G2 **1.5 to 2 mm** (lead 9.8) | — | Cones matching the 15.5 to 19° glass slope. At about 25 % compression a 1.5 to 2 mm gasket squeezes 0.38 to 0.5 mm; a ±0.2 mm glass tolerance moves that between about 18 % and 32 % (calc). CAD v3 still draws 1.2 mm; the thicker gaskets add 3 to 7 g (spec Issue 4) |

### 4.3 Stamped and wire parts

**Basket cup (304, 0.35 mm, Ø148).**
- **Draw.**
  - Cup depth about 17 mm (top at about z −18.9 [CAD v3], tray underside at −36). Blank about 179 mm, draw ratio about 1.21 (est.): one easy draw.
  - Blank mass about 70 g; about 64 g after piercing (est.), before the rolled rim and the hooks. CAD v3 gives 55 g for the cup. With 2 g of mass margin, weigh the first stamped sample (Issue 9).
  - 0.35 mm is thinner than K09's 0.4 to 0.5 mm and K12's 0.6 mm. Add a dent check to S4 (dishwasher handling, a drop onto the counter).
- **Holes.**
  - Spec: Ø3.0 mm about 40 % open over the 11.5 mm band (z −22.5 to −34). On a 4.5 mm hexagonal pitch that is 3 rows of about 103 holes, about 310 holes, 21.8 cm² open (est.). CAD v3 draws Ø2.2 holes on a 3.3 mm pitch in 4 rows (564 holes); both give about 21.4 cm². Fewer, larger holes cost less to pierce.
  - Straight vertical rows (K14 §9).
  - Pierce after drawing, either with a cam-pierce die (+$2k to 5k tooling, K12 [LOW]) or by laser on a rotary axis (about 1 to 2 minutes a part, est.).
- **Top band (3 mm plain, lead 9.2).** It carries the rolled rim, the hooks that clip over the cap skirt, the land for the G5 seal and the top weld land of the sleeve. That is a lot for 3 mm of 0.35 mm sheet (Issue 6). The hooks are not drawn yet (CAD v3). Proposed: three formed inward dimples that snap over a lip at the bottom of the cap skirt, plus three key notches that engage ribs on the skirt, so twisting the basket turns the cartridge (spec 7.3). Set the snap-on and pull-off forces at the pilot.
- **Tray.** Flat, with a 2 mm raised lip; formed in the draw die. The first holes start 1.65 mm above the tray floor, so the tray holds liquid only while level (2.5; Issue 7).
- **Finish order (lead 9.8):**
  1. Glass-bead blast the cup (not steel shot: iron contamination).
  2. Weld in the sleeve.
  3. Electropolish.
  4. Passivate (ASTM A967, citric).
  5. Rinse and dry.

  Electropolishing after the blast and the weld keeps the surface smooth enough for grease to release in the dishwasher (K09 §5.3). Confirm the bead-blasted look on a sample: electropolishing brightens it.
- **Edges.** No burrs or loose wire ends anywhere a hand or food can reach. Labs check this with a sharp-edge tester (K11 audit).

**Flame-trap sleeve.**
- Two layers of 40 × 40 mesh, 0.18 mm wire. Opening 0.455 mm, about 51 % open (calc).
- A strip about 460 mm long plus the overlap, rolled to about Ø146.6 with an overlapped seam (est.).
- CAD v3 draws the sleeve exactly over the hole band (z −22.5 to −34). To laser-weld it, it must overlap plain metal: about 0.5 to 1 mm above the top row, below the skirt's end at z −21, and onto the 1.65 mm plain strip above the tray (proposed; Issue 6).
- Capture or fold the cut edges so no wire end is free.
- Two layers make crevices that hold grease. Electropolish and passivate after welding.
- Prototype note: the web-confirmed cloth has a 0.38 mm opening [WEB P04], not 0.455 mm.

**Rim trim band.**
- **Shape.** CAD v3 draws a flat ring, 0.3 mm thick, from r 142.4 to r 162.4 (20 mm wide), lying on the brim's top face, which slopes 3° down outward. Spec 4.1 and `BOM_and_cost.md` describe a strip rolled into a hoop and welded. A hoop cannot lie flat on the brim; a flat ring cannot be rolled from straight strip. The shape must be settled before the stamping RFQ freezes (Issue 1).
- **Flat-ring route (as CAD v3).**
  - Blank the ring from pre-brushed #4 304 coil with a protective film: outside about Ø337 with the curl allowance, inside Ø285 (est.). Form the 3° cone and curl the outer edge in a compound or transfer die, or spin it. Metal spinning tooling is quoted as 80 to 90 % cheaper than stamping [WEB P04].
  - Material use is poor: a ring blanked from a square uses about 22 % of the sheet (est.). Ask the stamper to nest parts or to credit the scrap.
- **Hoop route (as the spec and the BOM).** Laser- or TIG-butt-weld a strip, planish, then brush #4 after welding so the seam disappears. Only if the rim CAD gives the band a near-vertical face.
- **Edges.** The outer edge is rolled over the moulded bead at the bullnose: that is what holds the band (lead 9.8). The inner edge, next to the glass edge, is a 0.3 mm cutting edge: hem it or tuck it under a silicone lip. Keep at least 1 mm of silicone between the band and the glass (1.2 mm wrap in CAD v3; K10 B3).
- **Fit of the curl on the bead.** The silicone grows about 2.5 % more than the steel per 100 K (calc, from K09 §6's 7.8 mm per 100 K at Ø300), and silicone takes a compression set at 200 °C. Hot, the bead is squeezed in the curl; cold after ageing, it can shrink away and the band works loose. Specify a cold interference (proposed 0.2 to 0.3 mm) and test the hold after heat ageing (Issue 2).
- **Water.** An open curl traps dishwater and can tea-stain. The bead should fill the curl. Check after 300 dishwasher cycles (S4).
- **Mass.** CAD v3's flat 20 mm ring is 45 g. Each extra millimetre of strip at the outer edge adds about 2.4 g, so a 3 to 5 mm curl adds about 7 to 12 g (est.). An 18 mm band with a 2 to 3 mm curl comes to about 46 to 48 g (est.), close to the CAD figure (Issue 9).
- Passivate after forming (K09 §5.3). It is hot metal: never a grip (spec R14).

**Inlet guard.**
- Blank it from 0.5 mm perforated 304 stock: Ø4 holes, 63 % open, about 4.8 mm hexagonal pitch, about 0.8 mm webs (est.).
- The ring carries the 170 °C thermostat. Give the thermostat a flat land and a clip so it couples to the guard.

### 4.4 Fan wheel and balance

- **Construction.** The wheel is Ø80 with a closed shroud and 11 blades 1.0 mm thick. A closed shroud needs either two parts (blades on the back-plate, then a separate shroud ultrasonically welded) or a complex tool (K04 §7.1). Balance after welding.
- **Gate.** A centre diaphragm gate keeps the weld lines symmetric.
- **Blade spacing.** The blades are unevenly spaced (±4°) to spread the tones. Choose a modulation pattern whose mass centre lies on the axis. Then the moulded wheel starts close to balance and needs little correction (est.).
- **Balance grade.**
  - G2.5 per ISO 21940-11: residual unbalance 0.12 g·mm for a 30 g rotor balanced at 6,000 rpm (spec 5.1, K04 §7.2).
  - The spec's maximum speed is 7,400 rpm (High on gas, loaded). G2.5 there is about 0.10 g·mm (calc). **State the balance speed in the fan RFQ.**
  - 0.12 g·mm on a 40 mm radius is about 3 mg. Correct it by removing material at dedicated balance lands on the back-plate and shroud rims. No balance putty: it must survive 120 °C.
  - A wheel this narrow (about 10.5 mm against 80 mm) is usually balanced in one plane [recalled]. Let the fan maker decide.
  - Balance every wheel and record the result by lot.
- **Isolation.** Size the grommets for G6.3 or worse, not G2.5 (K04 audit). Films of grease or condensate weigh tens of milligrams, far more than the balance tolerance. This wheel sees only filtered air, which helps.
- **Running gap.** At least 1 mm to the bellmouth, allowing for grommet sag (lead 9.8). A mount tuned to 20 Hz sags about 0.62 mm under 1 g (calc): at a 90° tilt that is most of the 1.09 mm nominal gap [CAD v3]. Section 7 tracks it.
- **Material** (the spec allows PA66-GF30 or PPS-GF30).
  - PA66-GF30 grows 0.3 to 0.6 % with moisture (K12 audit). At the shroud eye (r about 26) that is about 0.08 to 0.16 mm of radial growth, 8 to 16 % of a 1 mm gap; at the tip (r 40) it is 0.12 to 0.24 mm (calc). Axial growth also changes the 2.5 mm overlap, and uneven growth shifts the balance.
  - The exhaust carries steam (dew point about 47 °C at Medium with the air-wash working, spec 6.3), and K11 advises against PA66 in steam service (hydrolysis).
  - If PA66 is chosen, condition the wheels before balancing and check the gap at saturation. PPS-GF30 does not grow.

### 4.5 RFQ specification: tempered glass dome

Send this with a one-page 2-D drawing of the glass only. Tolerances marked "proposed" must be checked against the hub and rim CAD. Candidate factories, to get two good answers: Chaozhou Shixing, Fujian Master Xiao, Yongkang Proshui, Meanco [all WEB P04].

| Item | Specification |
|---|---|
| Part | Tempered soda-lime glass dome for a cookware lid. **No knob or vent holes** |
| Size and form | Ø280 mm. Spherical cap R 172 mm: the edge sits 66 mm below the hole edge (lead §8.2). Your stock high-dome form with a 62 to 68 mm rise is acceptable: tell us its R and rise (we check food headroom with it) |
| Outside diameter tolerance | Please state it. Proposed: ±1.0 mm (±1.5 mm acceptable if the rim fit passes) [recalled K12: ±1.0 to 1.5 mm typical] |
| Thickness | **3.0 mm nominal; this is our production thickness** (lead 9.8). Quote a few 3.2 mm pieces for comparison only. State the tolerance (float glass is typically ±0.2 mm [recalled]) |
| Rise tolerance | Please state it. K12 expects ±1.5 to 2 mm [recalled] |
| Hole | One centre hole Ø92 ± 0.5 mm, concentric with the OD within ±1.0 mm. Cut before tempering. Fine-ground and polished bore, arrised 0.5 to 1 mm on both faces. **No chip over 0.5 mm** |
| Clamp zone, r 46 to 56 | Our gaskets are 1.5 to 2 mm thick and squeeze about 0.4 to 0.5 mm (est.). **State the waviness you hold in this ring zone** (K12 expects 0.5 to 1 mm near a large hole). The clamp must hold the hub against 3 N·m of twist, so no coating or print on the inner face in this zone |
| Edge | Ground and arrised (pencil or C-edge). No chip over 0.5 mm |
| Temper | Fully tempered. Surface compression ≥ 69 MPa (10,000 psi, the ASTM C1048 fully-tempered level; ASTM C1464 covers bent glass), or your EN 12150-1 or GB 15763.2 equivalent. Send polariscope or stress data, including the zone round the hole |
| Fragmentation | Your standard (EN 12150-1 or GB 15763.2). State the count you reach at 3.0 mm in a 50 × 50 mm square, **including one square at the hole**. EN 12150-1 is recalled as asking 15 particles for 3 mm against 40 for 4 to 12 mm [recalled K10 audit, VERIFY-NEXT 27]; state yours |
| Thermal shock | ΔT ≥ 180 K: heat, then quench in 15 to 20 °C water, no fracture. State your method. We repeat it 5 times on our samples (spec S4, whose "from 180 °C into a cold rinse" is only about 160 K: Issue 15) |
| Impact | State your ball-drop test (ball mass, height) [recalled K10 as 227 g or 500 g from 0.5 to 1.0 m, LOW] |
| Heat-soak (EN 14179-1) | Quote as an option. Advice differs: K11 and K12 favour heat-soaked lots; the K10 audit says nickel-sulphide breakage is rare at this mass and edge quality matters more |
| Frit | Lead- and cadmium-free graphite ceramic frit, **outer (convex) face only**: 12 mm band round the hole, 8 mm band at the edge, one alignment dot at the hole. Fired during tempering. Send a lead/cadmium test report on the frit. Run fragmentation and thermal shock on fritted samples: frit can lower the surface strength of the printed area [recalled K14: 30 to 50 %, LOW], and gasket G1 clamps on this band |
| Optical | No stones, bubbles or scratches visible at arm's length under diffuse light in the clear area (proposed; agree a limit sample) |
| Marking | None on the food (inner) side. Any fired mark (brand, maximum temperature, "not for oven" pictogram, K11 §12.6) on the outer face only, on the lead's decision |
| Rim (option) | Quote fitting our stepped rim with its steel trim band (4.6), or your own heat-stabilised platinum-silicone universal rim for 10, 11, 12 and 12.5 in pans for samples |
| Food contact | Declarations for the glass and the frit (US and EU 1935/2004) |
| In writing, please | The largest centre hole you have tempered in a 280 mm and a 300 mm dome. Do you accept Ø92 in Ø280 × 3.0 mm? If not, quote Ø300 × 3.0 mm with a Ø100 hole (lead D2 fallback) |
| Quantities | 5 to 10 samples, mostly 3.0 mm, two or three at 3.2 mm; prices at 1k and 5k; MOQ; sample and production lead times; tooling if a new bending mould is needed. Targets: samples ≤ $30, production ≤ $3.5 at 1k (spec G1). `BOM_and_cost.md` carries $3.35 at 1k (recalled base, unverified change) |
| Packing | Each piece in a rigid carton, edge protected |

Web anchors: stock 30 cm lids at about $1.10 to 1.30 with a steel rim; silicone-rim lids at $1.6 to 3.0 FOB at MOQ 1k to 2k, some of them smaller 20 to 24 cm lids [WEB P04]. No listing advertised a custom 100 to 110 mm centre hole, the sizes searched [WEB P04].

### 4.6 RFQ specification: silicone rim (and the small seals)

| Item | Specification |
|---|---|
| Part | Stepped universal rim for a Ø280 glass dome, permanently fitted. Seats for 10, 11, 12 and 12.5 in pans at about r 128 / 139 / 149 / 158 mm. Rim r 126 to 165 mm (lid OD about 330 mm; 332 mm in our CAD). Send our rim section drawing |
| Profile (from our CAD) | A U-channel on the glass edge: top lip over the glass from r 137, a 0.8 mm grip layer under the glass from r 124. A 1.0 mm seal fin under the glass whose foot is the 10 in seat, 10.6 mm below the glass underside. An outer land about 7 mm lower for the 11 to 12.5 in seats, with a locating rib inside each seat. A 1.1 mm brim with an R3 bullnose that carries the steel trim band |
| Material | Platinum-cure silicone, heat-stabilised: state continuous and intermittent ratings; we need ≥ 250 °C intermittent. 55 ± 5 Shore A. **No peroxide cure** |
| Process | Compression moulding (HCR), one cavity, as the launch route. Also quote LSR injection for comparison (K12: LSR pays back only above about 20,000 to 50,000 a year). Flash and vents off the four seat faces, the U-channel lips and the band's bead. Tooling about $1.5k to 3.5k [recalled K12; LOW]; P04 suggests $2k to 5k for a 300 mm stepped rim [unverified] |
| Colour and finish | Warm grey, matte. Colour plaque to approve. Expect slow darkening at the pan seat (K12) |
| Post-cure | ≥ 4 h at 200 °C. Send the record per lot |
| Glass fit | Stretch or press fit, **no adhesive, no overmoulding onto the glass** (K10). Quote your groove interference. Advice differs: K10 suggests a groove 1 to 2 % smaller than the glass OD; K09 asks 4 to 5 % pre-stretch and at least 8 mm of glass engaged. Proposed: hot pull-off test after heat ageing (K09 §6) |
| Trim band (baseline) | Our 304 band (0.3 mm, brushed #4), held by **a rolled edge over a bead moulded on the rim, no adhesive** (lead 9.8). Quote: (a) fitting our band and closing its edge over your bead on a fixture; (b) the bead's size for a cold interference of 0.2 to 0.3 mm in the curl (proposed). Also quote the all-silicone variant: its brim needs more stiffness without the band (Issue 4) |
| Tests | Hardness; dimensions of every seat (proposed ±0.5 mm); compression set at 200 °C (proposed: ASTM D395 method B); band hold (pull-off) after heat ageing at 200 °C (proposed); 300 dishwasher cycles on a sample with the trim band (spec S4: the band stays on its rolled edge, no corrosion, no trapped water) |
| Food contact | FDA 21 CFR 177.2600 extraction and LFGB (BfR XV volatiles ≤ 0.5 %, taste and odour) reports **for this colour**. Test at the worst-case temperature: a rim on a searing pan can pass 200 to 230 °C (K11 §5.4). REACH: D4, D5, D6 below 0.1 %. PAH ≤ 1 mg/kg if carbon black is used. No PFAS |
| Small seals, same RFQ | G1 and G2: **LSR**, platinum-cure 50A, **1.5 to 2 mm**, conical to the 15.5 to 19° glass slope (lead 9.8). G3: LSR lip ring for the deck. If the cartridge seals become separate rings (Issue 3): G4 chimney lip ring and G5 skirt bead ring in LSR, sized to our cap drawing. No check-skirt. Same food-contact reports |
| Quantities | Samples; 1k, 3k, 5k; MOQ; lead time; tool ownership in writing. `BOM_and_cost.md` carries $2.35 for the rim and $0.37 for G1 and G2 at 1k [unverified] |

**Prototype.** The first prototype uses a donor all-silicone universal rim (lead §8.4); the donor lids seen fit 10 to 12 in pans [WEB P04]. Cast the 12.5 in seat ring in a printed mould (lead 9.7) with a casting silicone on its maker's food-safe list, such as Smooth-On SORTA-Clear 37 or Smooth-Sil 940 (21 CFR 177.2600(e) when properly post-cured) [WEB P04]. Post-cure as the maker says before any food contact.

### 4.7 RFQ specification: filter cartridge

**[§10] Send the lead section-10 sizes, not the D3 sizes in the table below.** Frame Ø146 with a pleat field Ø138 (pack still z −21 to −31, about 0.108 m²); the frame's lower outer edge seals on a ledge in the basket (no annular down-gap); the cap ends in a lip at r 76 with a 2.0 mm exit set by 12 small ribs that touch the glass, and the slot upstream of the lip stays 4 mm or more (lead 10.2). Say the drawing follows from CAD V4. Everything else in the table (media, combs, potting, carbon, seals, temperatures, tests, documents) stands.

| Item | Specification |
|---|---|
| Part | Single replaceable cartridge: a **flat round mini-pleat disc with up-flow**, potted into a comb frame and to an ember-orange cap. The cap's cone is the floor of our air-wash slot; its chimney carries a carbon honeycomb plug, three bayonet ears and a lip seal. The whole dirty-to-clean boundary is inside the part: the cap, the chimney and the perimeter potting. There is no field seal on it (spec 5.2). Send our cartridge drawing and half-section |
| Pleat pack | Straight parallel pleats. Pleat field Ø132 mm in a Ø140 frame. Pleat depth 10 mm (z −21 to −31). Pitch 2.5 mm, about 53 pleats, mouths about 1.4 mm. Area 0.110 m² gross, 0.099 m² net (90 % usable assumed: tell us yours). Flow from below, up through the pack; the dirty face is the underside |
| Pleat spacing | Moulded combs in the frame; **no hot-melt beads** (lead 9.2). Our CAD has two comb ribs on the dirty face. Tell us where your combs go; we prefer support on both faces. Show that the pack holds its pleat spacing at 520 Pa, twice our highest working pressure (High at "filter due", 260 Pa) (proposed) |
| Media | Wet-laid glass microfibre, F9/E10-low grade, laminated between two PET spunbond scrims (0.55 mm total). Flat-sheet Δp 40 to 50 Pa at 5.3 cm/s. Report efficiency at 0.3 µm and 5.3 cm/s **both charged and after IPA discharge** (ISO 16890-4 or EN 1822-5 style); MPPS ≥ 70 % mechanical. Binder type, its temperature rating (≥ 120 °C) and its wet strength. **No fluorochemical finish, no antimicrobial treatment.** State fibre-shedding behaviour. Our media velocity is 5.15 cm/s at Medium |
| Pack pressure | Media + pleat channels ≤ 42 Pa at 4.0 L/s, 25 °C (our design 38 Pa); measured on our fixture (spec F1) |
| Potting | Polyurethane or silicone **rated 140 °C or more in service** (lead 9.2). Name the grade and show the rating: filter-grade 2-part PU is recalled at 80 to 110 °C (some 120 °C) [recalled K06 A4]; reactive PUR end-cap adhesives exist but no service rating was found [WEB P02]. Silicone: neutral- or addition-cure only, never acetoxy (K06). It must fill the gap between the pleat field and the frame over the full 10 mm depth and seal every cut pleat end, and join the frame to the cap skirt. PP is hard to bond: say how you key or treat it. State the embed depth, the cure schedule, any cure inhibition by the media, and the potting mass |
| Frame | Ø140 ring, 10 mm tall, with comb ribs; PP-GF30 as our baseline, same tool family as the cap. **Also quote a flame-retardant grade (non-halogen, non-PFAS) and a stainless frame** (lead 9.8): the test lab decides which we need. Round the frame's bottom outer edge R2 |
| Carbon | Extruded activated-carbon honeycomb, coconut-shell base, 200 cpsi, Ø66 × 22 mm, about 26 g at 0.35 g/cm³. Certify the carbon fraction and CTC ≥ 60 % or iodine number ≥ 1,000 mg/g (K06 A8). Water-resistant grade. Seal its skin to the chimney wall with the potting silicone. No loose fines. Send a UN self-heating (N.4) test statement so that refills ship as ordinary goods (K11 §3.1) |
| Cap and chimney | PP-GF30, heat-deflection ≥ 140 °C at 0.45 MPa (we prefer ≥ 150 °C, Issue 13), heat-stabilised, food-contact grade; rated 120 °C continuous (lead 9.4). One moulding: cone from (r 42, z −13.5) to (r 74, z −17.5), wall 1.0 mm; outer skirt to z −21; chimney r 33.5 to 35, z −15.5 to +6.5; 3 bayonet ears at z −11.5 for L-slots with a 1.5 mm ramp; 6 landing pads for our nut posts at r 58; hook features and keys for the basket on the skirt. **The cone is our air-wash slot floor: profile ±0.2 mm at r 74 (proposed).** Ember-orange colour plaque. State the UL 94 class |
| Seals | G4 chimney lip (0.4 mm interference in a Ø70.4 bore) and G5 bead on the skirt. **LSR, not TPE** (lead 9.8). LSR does not bond to PP, and LSR moulds run hot [recalled, general practice]: quote (a) separate LSR rings in moulded grooves and (b) two-shot moulding with a mechanical lock, and tell us how you keep the cap from distorting. State the grade, its oil resistance and temperature rating (we need 150 °C survival) |
| Magnet | N42SH (150 °C), mechanically captured in the chimney rim; coated. Size per our drawing |
| Temperature | Electric and induction: about 66 to 78 °C continuous at the dirty face (81 °C over a 260 °C pan). Gas: to be measured (estimate up to about 103 °C). Fan-off soak 85 °C; abuse 120 to 130 °C with the hot tray 4.65 mm under the dirty face. **Survival: 150 °C with no deformation** (spec R12, S2); proposed test: 30 minutes, no odour afterwards. The pack may run wet with condensate (2.5): tell us how the media and potting behave wet |
| Tests, each lot | 100 % Δp at our reference cold flow on our fixture. Proposed acceptance ±10 % of nominal: the "filter due" estimate is ±15 % (F3), so cartridge-to-cartridge scatter must be well below it. Plus a bypass test by particle counts per lot (the cut pleat ends and the frame joint), dimensions (cone profile, chimney OD), mass, odour (60 °C, 1 h), magnet field. Proposed type test: K09's oven test on a cartridge loaded with 10 to 20 g of used oil at 140 °C, core not above oven temperature (K11 hazard 16) |
| Packing | Individual barrier foil pouch, heat-sealed, lot code; 3-pack box. State the shelf life |
| Documents | Food-contact declarations for the cap, frame, seals and potting (zone 1-adjacent, K11); RoHS, REACH, no-PFAS statements; media flammability statement (UL 900 or equivalent, K06) |
| Quantities and price | Samples (P02 saw OEM round H13 + carbon cartridges at MOQ about 100, listing band $2.98 to 4.50 [WEB P02]); 1k, 3k, 5k, 10k. `BOM_and_cost.md` builds the flat disc up to $2.83 at 1k and $2.00 at 10k [unverified], above the spec's R10 target of ≤ $2.5 and ≤ $1.8 (Issue 12). K06 A8 expects $2.5 to 5 at 1k plus $1 to 3 for the honeycomb [recalled]. Tooling in `BOM_and_cost.md` 6.1 [unverified]: cap, chimney and comb-frame family $7k, two-shot seal over-mould $3k, honeycomb die $2k, round-cut, comb-loading and potting fixtures $2k |

**Prototype cartridges** (lead 9.2). Cut Ø132 discs from an off-the-shelf mini-pleat panel filter with 10 to 12 mm pleats and pot them into a printed Ø140 ring and cap with a neutral-cure silicone (`BOM_and_cost.md` G0-22, G0-23). No panel has been web-checked [unverified], and its media may be a charged synthetic: use these discs for fit, flow and pressure, and glass sheets for efficiency (spec 4.4).

### 4.8 RFQ specification: basket and trim band (stamping house)

Short form. **Send the trim-band part now and hold the basket part** until CAD V4 draws the lead 10.2 stepped basket: a solid Ø148 drum down to z −36, a solid flange r 64 to 74 at z −35/−36, a steep perforated cone from (r 64, z −36) to (r 60, z −43) lined with the two-layer mesh (about 31 cm² gross), and a solid dish floor (top z −42, underside z −43) [§10]. The D3 basket row below is the "as drawn" prototype for the fog test, not the part to quote.

| Item | Specification |
|---|---|
| Basket | Ø148 cup, 304, 0.35 mm, about 17 mm deep; flat tray (underside z −36) with a 2 mm raised lip; plain 3 mm band at the top with a rolled rim and hook features that clip onto our cartridge cap; perforated band z −22.5 to −34, Ø3.0 holes about 40 % open in straight vertical rows; 2-layer 40 × 0.18 mm mesh sleeve laser-welded inside on plain lands. Finish: glass-bead blast, weld, electropolish, passivate (ASTM A967, citric), in that order (lead 9.8). Send the mill certificate and passivation record |
| Basket tests | Hook snap-on and pull-off force on our golden cartridge (values from the pilot); weld pull on a sample; salt or humidity spot check; one metal-release test on the finished basket (table 1.3); 300 dishwasher cycles (S4); dent check |
| Trim band | 304, 0.3 mm, pre-brushed #4: quote the flat ring of our CAD (r 142.4 to 162.4, 3° cone, outer edge curled over the rim's bead, inner edge hemmed) by stamping and by spinning; and a rolled-and-welded hoop if our rim changes (Issue 1). Passivate after forming |
| Inlet guard | 0.5 mm perforated 304, Ø4 holes, 63 % open, with a flat land and clip for the thermostat |
| Quantities and price | Samples; 1k, 3k, 5k; tooling and ownership. `BOM_and_cost.md` carries $2.35 (cup) + $0.60 (sleeve) and $1.20 (band) at 1k, basket dies $9k, sleeve fixture $1k, band tools $2.5k [all unverified] |

---

## 5. Compliance checklist: US launch first, EU later

**Everything in this section comes from K11, a knowledge report written without web access, and its audit. Every row is to be verified with a test lab or counsel before spending.** Costs are recalled quote ranges [K11 §10, LOW].

| # | Item | What it is | Why it applies to PanHalo | Rough cost and time | Action now | Check |
|---|---|---|---|---|---|---|
| 1 | **Lithium cell and pack** | Cell: UL 1642, IEC 62133-2 and a UN 38.3 test summary from the cell maker. Pack: UN 38.3 and IEC 62133-2 on the finished pack | One 10.8 Wh Li-ion cell in a product that sits over a stove. This is the first thing every lab, insurer and marketplace looks at (K11 §0.3) | Stock certified pack: $0. Custom pack: UN 38.3 $0.8k to 8k and IEC 62133-2 $1k to 8k (Asia to US lab), 4 to 8 weeks, 16 to 24 packs plus 20 to 40 cells consumed | Pack-house RFQ requiring both reports, a label with Wh, protection rated 5 A or more (lead 9.5), a keyed connector rated 3 A or more (lead 9.6) and shipment at ≤ 30 % charge. Keep the keyed pack behind a service cover that opens with a common tool (EU Art. 11 from 18 Feb 2027; the US loose-cell concern) | Verify with a test lab or counsel before spending |
| 2 | **Appliance safety** | US: UL 507 (fans and hoods) with UL 2595 battery requirements, through a Nationally Recognised Testing Laboratory (NRTL). International: IEC 60335-1 Annex B with IEC 60335-2-31 (cooking fume extractors) | No US law requires a listing for a 5 V battery appliance, but Amazon, retailers and insurers do (K11 §2.1). A lab will run normal heating, abnormal (locked rotor, blocked filter, fan off on a boiling pan), finger probe, 0.9 m drops, spill and marking tests (K11 §2.3) | Preliminary design review $1.5k to 4k, 1 to 3 weeks. One-off test report $5k to 10k ($2.5k to 6k in Asia), 4 to 8 weeks. US + Canada listing $12k to 25k, 8 to 14 weeks, plus $2k to 4k a year upkeep. Expect one failure: plan 4 to 6 more weeks | Ask three labs to quote with K11's identity sentence ("battery-operated household cooking-fume extractor, lid type; Class III..."). Book the design review before tooling, and ask it the two lead 9.8 questions: the cartridge frame (flame-retardant or metal) and the light guide's flammability class. Run K11 §13.3 pre-compliance tests on every revision | Verify with a test lab or counsel before spending |
| 3 | **EMC** | US: FCC Part 15 Subpart B, Class B, Supplier's Declaration of Conformity. Canada: ICES-003 statement. EU: EN IEC 55014-1 and -2 | A microcontroller, a boost converter and a motor driver are a "digital device". The appliance exemption (47 CFR 15.103(d)) probably applies, but Amazon and the EU need the test anyway (K11 §2.4) | Pre-scan $0.5k to 1.5k, 1 day. FCC Class B test and report $1.5k to 3.5k, 1 to 2 weeks. EU EMC $2.5k to 6k ($0.8k to 2k in Asia), 2 to 3 weeks | No radio, ever. Test charging (through a USB adapter) and running. A US responsible party; the FCC statement in the manual | Verify with a test lab or counsel before spending |
| 4 | **Battery-charger energy (US)** | DOE standard for consumer battery chargers (10 CFR 430.32(z)); certification in DOE's online system before distribution | The charger is built into a USB-charged product (K11 §2.5.4). Estimated use with the linear charger is well under the limit (about 0.7 to 1.8 kWh a year against 4.5) | Self-test $0; lab $0.8k to 2.5k, 1 week. Canada: a third-party verification mark is likely | Design rule: under 100 mW idle at the USB port. Measure in the pilot | Verify with a test lab or counsel before spending |
| 5 | **California air-cleaner rule (CARB)** | Certification of "indoor air cleaning devices"; mechanical-only devices need UL 507 certification plus a CARB application | Applicability to a filtering lid is unclear (K11 §2.5.1, LOW) | Inquiry free. If it applies: the NRTL certification moves before the first California sale | Email CARB for a written answer during the pilot. Never say "air purifier", "air cleaner" or "CADR" | Verify with a test lab or counsel before spending |
| 6 | **Food contact** | US: FDA 21 CFR sections by material; no pre-market approval. EU: Regulation 1935/2004, plastics Regulation 10/2011, national silicone rules, Council of Europe metals guide, bisphenol-A ban 2024/3190 | Everything inside the dome can drip back into the pan, and the cartridge drains into the tray (table 1.3) | Each test $150 to 700, 7 to 10 working days. US set $0.5k to 2k; EU set $1k to 3k | Collect declarations now (table 1.3), including the cartridge potting compound and the LSR seals. Order the cheap tests on production-material parts before the first sale | Verify with a test lab or counsel before spending |
| 7 | **Chemical disclosure and restrictions** | California Prop 65; California AB 1200 cookware disclosure; state PFAS cookware laws (Minnesota since 2025; Maine and Colorado 2026; Connecticut labelling 1 July 2026 and ban 2028; Rhode Island 2027; Vermont date doubtful; New Mexico phased) and Minnesota's PFAS reporting; US TSCA bans on PIP (3:1) and decaBDE in articles; EU RoHS, REACH, POPs | A cookware item with a stainless and silicone food zone, a cable and V-0 plastics. The Li-ion cell contains PVDF, so the product can never be called "PFAS-free" (K11 §2.7) | AB 1200 page $0. Chemical screens $0.3k to 1.2k (US). RoHS XRF $0.3k to 1.5k per bill of materials; REACH screen $0.2k to 0.5k per sample. An attorney's view on the cell and the state PFAS laws (cost unknown) | Put Prop 65 limits (lead ≤ 90 to 100 ppm, listed phthalates < 0.1 %, no bisphenol A) and the no-PFAS rule into every supplier specification. Publish the disclosure page before California sales | Verify with a test lab or counsel before spending |
| 8 | **Labelling and instructions** | Puck: brand, model, serial and date code; "5 V DC, 1 A"; "Li-ion 3.6 V, 3000 mAh, 10.8 Wh"; Class III, do-not-immerse and read-the-manual symbols; maker and country of origin (inside the battery access per spec 7.6). Pack label with Wh. Box: UN3481 mark, contents, pan sizes, disclosure link. Manual: K11 §12.6's nine-point list | Federal origin marking, FCC statement, lithium shipping and lab requirements; Canada bilingual; EU: CE, crossed-out bin (product and battery), Triman (France), EU responsible person, food-contact symbol, translations | Design time; laser marking in the unit cost. Canada bilingual pack $0.5k to 3k. EU translations $0.8k to 2.5k | Symbols, not words, on the product (one design for every market). Laser-etched or moulded marks to pass the rub test | Verify with a test lab or counsel before spending |
| 9 | **Crowdfunding platform and advertising rules** | Kickstarter: a working prototype, no photorealistic renders, an honest risks section, no health claims, disclosure of AI-generated images; fees 5 % plus about 3 % + $0.20 per pledge. FTC: substantiate claims before you make them | A hardware campaign with performance claims. The AI-edited "black rim" image may not be shown as the product (K11 §7.2) | Claims evidence $0.3k in-house up to $8k for one third-party run; third-party performance and noise tests $5k to 15k | No V2 images or specifics before the provisional (lead §6). Use only measured, typical numbers with the method: smoke "about 65 to 85 % of smoke mass per pass", odour "about half per pass" (lead §6). Never "HEPA", "smokeless", "eliminates", "UL listed" before it is, or "FDA approved". Word the $1 reservation as a refundable deposit with no delivery date | Verify with a test lab or counsel before spending |
| 10 | **Shipping lithium products** | UN3481 "lithium-ion batteries contained in equipment"; IATA PI 967 Section II (air); 49 CFR 173.185(c) (US ground); a UN 38.3 test summary for the exact pack; the lithium mark on packages (single parcels with ≤ 2 batteries are excepted); ≤ 30 % charge recommended by air from 2026 | Every unit ships with a 10.8 Wh cell, under the 20 Wh cell limit by a factor of 1.85 | Labels $15 to 30 a roll; cartons $20 to 100 at pilot scale. Transit test (ISTA 3A) $0.8k to 2k, 1 week | Hardware ship mode (wake on USB); pack at ≤ 30 % charge. UN3481 mark on every box. Check the carrier's lithium page before the first shipment. Spare packs ground-only (UN3480). Damaged batteries never by air. Carbon refills: get the self-heating statement | Verify with a test lab or counsel before spending |
| 11 | **CPSC reporting, incident log, insurance** | CPSC §15(b): report within 24 hours of information that a product could create a substantial hazard; Health Canada within 2 days. Product-liability insurance | Applies from the first unit handed out, pilot units included (K11 §2.8) | Log $0. Insurance about $0.6k to 2.5k a year (small pilot policy), $2k to 6k for $1M/$2M, $3k to 10k at Kickstarter scale. Read for lithium exclusions | Serial numbers on every unit and pack lot; an incident log; a named person who decides on reports; insurance before the first unit leaves your hands | Verify with a test lab or counsel before spending |
| 12 | **EU later** | General Product Safety Regulation (EU responsible person, risk file); Machinery Directive, replaced by the Machinery Regulation from 20 Jan 2027 (a battery appliance with a motor is below the Low Voltage Directive); Battery Regulation 2023/1542 (label since 18 Aug 2026; user-replaceable battery from 18 Feb 2027; spares 5 years); WEEE, battery and packaging registrations in each country | Any EU sale | EU/UK add-on $12.2k to 34k: CB report $4k to 10k, EU EMC $1.5k to 4k (less than row 3 because it is bundled with the NRTL project), food-contact $1k to 3k, RoHS/REACH file $1k to 3k, representative $0.4k to 1.5k a year, registrations in 2 to 4 countries $2k to 6k, translations $0.8k to 2.5k, EU and UK design and trademark filings $1.5k to 4k | Do not open "ships to all of Europe" on Kickstarter. Pick 2 or 3 countries, or use an importer that carries the registrations (K11 §5.7). The UK is the cheap third market | Verify with a test lab or counsel before spending |

**Spend by stage** (K11 §11.2, recalled, LOW). Verify with a test lab or counsel before spending.

| Stage | Range | Lean but responsible |
|---|---|---|
| Pilot, 25 to 50 units, friends and family | $1.3k to 8.7k | |
| 300 units direct, US | $7.3k to 40.7k | $12k to 20k |
| Kickstarter scale, US + Canada | $36.6k to 98.5k (about $12 to 33 a unit at 3,000) | $40k to 50k |
| EU / UK add-on | $12.2k to 34k | |

---

## 6. IP note

This is an engineer's summary for a patent attorney. **It is not legal advice.** Verify every fact, date and fee below with the attorney before filing or spending.

### 6.1 What the research found

| Item | Facts | Source |
|---|---|---|
| **US 6,997,975 B2**, "Universal pan lid absorbing and filtering steam and smell" | Italian priority 30 Aug 2002; US filed 20 Aug 2003; granted 14 Feb 2006. **Expired:** R02 gives fee-related expiry with an adjusted date of 28 Jan 2024; R01 says the 20-year term ended Aug 2023. Either way, expired. Discloses: a universal lid with a tempered-glass flat and a central opening; a filter in a chamber in the knob; a battery suction fan in the knob; coconut activated charcoal; a filter that changes colour at saturation; concentric steps for several pan sizes; a two-shell knob for filter access | [WEB R01, R02; patent record from search extracts] |
| **US 12,185,869 B2**, "Cooking vessel lid and fan system" | Filed 16 Nov 2020; granted 7 Jan 2025; presumed in force. The specification describes a lid with an internal fan near the centre, below the handle, drawing air away from the vessel interior, a vent system, an internal power source and a switch, for cooling food. **Claims not retrieved** | [WEB R01] |
| Other documents to check | US 2024/0268600 A1 (passive lid directing smoke to a hood, pending); US 12,446,729 B2 and US 12,042,092 B2 (adjacent titles, contents not retrieved); any filings by Oilvent's maker (none found) | [WEB R01 §8] |
| The V1 landing page | Public since about 12 March 2026. The date comes from a screenshot file name, so first publication may be earlier. The US one-year grace period for what it showed ends about **12 March 2027**. Most other countries have no grace period, so V1 features are probably already unprotectable there. After that date the V1 page also becomes prior art against V2 claims in the US (K11 audit) | `reference/chat_summary_*`, K11 §9.1, R01 §8.4 |
| The lead's rule | Do not publish V2 specifics before a provisional is filed. An attorney must read the claims of US 12,185,869 B2 | Lead §6 |

### 6.2 What it means (engineer's reading)

- The basic idea is free to use and cannot be patented by anyone: a glass lid with a central opening, a filter and a battery fan in the knob, carbon, a saturation indicator, a stepped universal rim.
- Possibly protectable, if novel in detail (R01 §8.4, K11 §9.1):
  - the make-up-air path through the hub annulus and the radial air-wash slot under the glass, whose floor is the cartridge cap;
  - the cartridge that carries the whole dirty-to-clean boundary and the bayonet, loaded from below in a basket that hooks onto it: now a flat up-flow mini-pleat disc, with the turn under the pack as the droplet separator and grease draining from its underside to the tray;
  - the 360° exhaust reveal;
  - the cell-in-the-grip-head thermal layout;
  - the hardware fail-safe chain (thermostat, load switch, cartridge interlock);
  - the weight-locked bayonet;
  - the look (design patents on the lid, the puck and the cartridge).
- The RFQs in section 4 describe several of these features to suppliers.

### 6.3 Questions for the patent attorney

1. Do the independent claims of US 12,185,869 B2 read on V2 as specified: a central fan module drawing from under a lid, an internal battery, a switch, vents? Is a freedom-to-operate letter warranted (K11: about $2k to 5k [LOW])?
2. What exactly did the V1 page disclose, and when was it first public (Carrd history, social posts, class or competition presentations, supplier emails without an NDA)? Does that set a 12 March 2027, or earlier, US deadline? Which V1 features are still claimable?
3. Can this week's RFQs (glass, rim and seals, cartridge, basket and trim band, fan) go out before a provisional is filed? Under which agreement (an NNN for Chinese factories)? With how little drawing?
4. Which V2 features in 6.2 are worth claiming over Stefanoni and the other art? How should the provisional be drafted so it supports later claims: drawings, alternatives (radial and flat cartridges, basket entries), ranges, test data?
5. Design applications for the lid, the puck and the cartridge (the cartridge design deters copy refills, since a warranty cannot): file now or at first showing? A China design within 6 months of the US filing?
6. Inventorship and ownership:
   - AI tools assisted the design. Keep dated notes of the founder's own decisions, and say so to the attorney (K11 §9.4).
   - Does Yale claim any interest? Get it in writing.
   - Anyone who contributed a claimed feature must assign their rights.
   - Form an LLC and assign the IP to it before the first unit leaves your hands.
7. Trademark: is PANHALO clear in classes 11 and 21 ("HALO" is crowded)? Are the feature names (Halo, AirWash) usable? When should the mark be filed in China (first-to-file) relative to sending drawings to factories?
8. Is the $1 VIP reservation an "offer for sale" that starts the on-sale clock?
9. Micro-entity eligibility and current USPTO fees: K11 recalls a $65 provisional for a micro entity; the design fee is uncertain ($220 to 260).

### 6.4 Rough costs (K11 §9, recalled, LOW; verify with the attorney)

| Item | Cost |
|---|---|
| Provisional | USPTO $65 micro / $130 small; up to about $4k attorney-reviewed |
| Non-provisional (due 12 months after the provisional) | About $400 micro / $800 small in fees; attorney $8k to 15k |
| Freedom-to-operate letter, if the claim chart calls for one | $2k to 5k |
| US design patent, with drawings | $0.7k to 3k |
| Trademark, intent to use | $350 per class |
| China trademark through an agent | $500 to 800 |

Mark "patent pending" only after a filing exists. Never "patented" before grant.

---

## 7. Tracked open items (lead 9.8)

The lead asks for these to be resolved in CAD and with suppliers, not hidden. One table, with who closes each item and the test or quote that closes it. Test IDs are the spec's (9.3); weeks are the spec's schedule (9.4: RFQs in week 0, gate in week 4 on 21 December, freeze in week 8 on 18 January 2027).

| # | Item (lead 9.8) | Where it stands | Owner | Closed by (test or quote) | When |
|---|---|---|---|---|---|
| 1 | Glass gaskets 1.5 to 2 mm thick to take glass waviness | Specified in LSR (4.2, 4.6). CAD v3 still draws 1.2 mm; the thicker gaskets add 3 to 7 g to a lid with 2 g of margin | Lead engineer and CAD; silicone moulder; glass factories | Glass RFQ answer on clamp-zone waviness (4.5); gasket samples; S4 slip and leak on clamped, fritted glass samples; the CAD weigh-in | Glass answers week 2; S4 after Rev B |
| 2 | Hub-to-glass slip torque ≥ 3 N·m, with a locking tab on the nut | Requirement in spec 7.1, R22 and S4; tab not yet drawn; brittle PPS needs a stiff key, not a snap (4.2) | Lead engineer and CAD; PPS moulder | S4 slip-torque test after heat ageing and greasing; the ST2 proof check on every unit (proposed) | Tab drawn before the freeze; S4 on glass samples |
| 3 | Wheel-to-bellmouth running gap ≥ 1 mm, allowing for grommet sag | 1.09 mm nominal [CAD v3]; a 20 Hz mount sags about 0.62 mm at 90° tilt (calc) | CAD; fan OEM | Tolerance stack in CAD; rub check at 90° tilt and in 0.9 m drops on the Rev B wheel (S4, U1); the fan RFQ states the gap | Fan RFQ replies week 4; Rev B |
| 4 | Basket finish order: bead-blast, weld, electropolish, passivate | In 4.3 and the stamping RFQ (4.8) | Stamping house | Quote with this route; a finished sample: look, metal-release test (table 1.3), salt or humidity check, 300 dishwasher cycles (S4) | Quote week 2 to 4; sample before the freeze |
| 5 | Seals in liquid silicone rubber, not TPE | Applied to G1 to G5 (1.1, 4.6, 4.7). Open: how LSR goes onto the PP cap (Issue 3); whether the compression-moulded silicone rim satisfies the ruling | Filter OEM; silicone moulder; lead engineer (for the rim reading) | Cartridge RFQ answer on separate rings or two-shot with a lock; S2 at 150 °C; a hot-oil soak of the seals | Week 4 gate |
| 6 | Trim band held by a rolled edge over a moulded bead, no adhesive | Specified (4.3, 4.6). Open: the band's shape (Issue 1) and its hold when hot and after ageing (Issue 2) | Lead engineer and CAD; silicone moulder; stamping house | Rim and stamping quotes; band pull-off after heat ageing at 200 °C; 300 dishwasher cycles with no loosening, trapped water or staining (S4) | Shape before the RFQs freeze; S4 on rim samples |
| 7 | Light-guide material and its flammability class | Open (1.1 row 12, 4.2) | Lead engineer; test lab; moulder | The lab's preliminary design review (section 5 row 2); a resin choice with its UL card and a non-PFAS statement | Design review before tooling |
| 8 | Must the cartridge frame be flame-retardant, or metal? | Open. PP-GF30 is the baseline; a stainless frame adds about 4 g (est.) | Test lab; filter OEM | The lab's preliminary design review; the filter OEM's quote for PP, flame-retardant and stainless frames (4.7); fire test S3 with the chosen frame, at the lab | Design review before tooling; S3 at a test lab after week 8, on the metal mule (never at home: it is a deliberate oil fire) |
| 9 | 3.0 mm glass is the baseline (3.2 mm with the trim band would exceed the mass limit) | Closed as a decision: 1,134 g with 3.2 mm and the band, against the 1,100 g limit | Lead engineer (decided); glass factories | 3.0 mm samples pass G1 and S4 (thermal shock, fragmentation, impact); the CAD weigh-in | Samples weeks 4 to 7 |

---

## Issues found in the spec

Listed, not fixed. "Spec" means D3 unless D1 or D2 is named. Ordered by importance for the RFQs. The D2-based issues that lead section 9 closed are listed in the revision notes.

| # | Where | Issue | Suggested way forward (lead decides) |
|---|---|---|---|
| 1 | Spec 4.1 row 2a, `BOM_and_cost.md` 6.1 vs CAD v3 | **The trim band's shape is not settled.** The spec and the BOM describe a strip rolled into a hoop and welded (and price its tools that way). CAD v3 draws a flat ring, r 142.4 to 162.4, lying on the brim's top face. A hoop cannot lie on that face, and a flat ring cannot be rolled from strip: it is stamped or spun | Settle the shape in the rim CAD before the rim and stamping RFQs freeze. The stamping RFQ (4.8) quotes the flat ring both ways and the hoop as an option |
| 2 | Lead 9.8 (rolled edge over a moulded bead) | **The band's hold changes with temperature.** Silicone grows about 2.5 % more than 304 per 100 K (calc), and it takes a compression set at 200 °C. Hot, the bead is squeezed in the curl; cold after ageing, it can shrink away and the band works loose or rattles. An open curl also traps dishwater | Specify a cold interference of the bead in the curl (proposed 0.2 to 0.3 mm). Add a pull-off test after heat ageing at 200 °C to S4, and check for trapped water and staining after the dishwasher cycles |
| 3 | Lead 9.8 (seals in LSR) vs spec 4.1 line 8 (2K seals on a PP-GF30 cap) | **LSR does not bond to PP, and LSR moulds run hot** (about 150 to 200 °C [recalled, general practice]), at or above the cap's ≥ 140 °C heat-deflection floor. A two-shot LSR overmould may distort the cone that sets the slot exit | Quote G4 and G5 as separate LSR rings in moulded grooves (saves the $3k two-shot tool, adds an assembly step) and as two-shot with a mechanical lock. A cap in a resin LSR bonds to is a costlier third option |
| 4 | Lead §8.4 (all-silicone fallback) vs CAD v3 | **The all-silicone fallback is not just "band off".** CAD v3 makes the brim 1.1 mm thick and notes that the steel band carries its stiffness. Without the band the brim is floppy | Give the fallback its own brim profile, by a tool insert or a separate tool; quote it in the rim RFQ |
| 5 | Lead 9.2 (moulded combs) vs CAD v3 | **Comb support is on the dirty face only.** CAD v3 draws two comb ribs on the underside. Flow is upward, so the pressure pushes the pleats toward the clean face, where nothing holds their spacing. Mini-pleat packs normally carry spacers on both faces [recalled K06] | Ask the filter OEM for combs on both faces, or a test showing the spacing holds at twice the highest working pressure (proposed 520 Pa) |
| 6 | Lead 9.2 (plain 3 mm top band) vs CAD v3 | **The basket's 3 mm top band has four jobs:** the rolled rim, the hooks onto the cap skirt, the G5 seal land and the top weld land of the sleeve. CAD v3 does not draw the hooks, and its sleeve covers only the hole band, with no weld land | CAD to draw the hooks and the sleeve lands; the stamping house to confirm the hole-to-edge and weld distances on 0.35 mm sheet |
| 7 | Lead 9.2 (flat tray, 2 mm lip) | **The flat tray holds liquid grease only while level.** The first holes start 1.65 mm above the tray floor: about 28 mL level, about 8 mL at 1° and about 2 mL at 3° of tilt (est.). Lifting the lid to stir pours liquid grease out of the lowest holes. D1 had a 45 mL gutter. The spec sets no capacity and no tilt-spill test | Set a minimum capacity at a stated tilt; add a tilt-spill check with a measured oil charge to U1. Options: a deeper plain strip below the band (costs band area and pressure), or a gutter ring. Weigh it against the air-wash fix, which may move the band anyway |
| 8 | Lead 9.2 (up-flow) | **The pack's dirty face now looks at the hot tray.** The lower PET scrim (rated 120 to 150 °C, K06 A4) is 4.65 mm above the tray [CAD v3], and the tray reaches 150 to 215 °C in fan-off abuse [K09] (177 °C mean in the short-circuited CFD with the fan on [CFD final]). In D2 a solid bottom cap sat there | S2 to log the pack underside, not only the cap and potting; consider a second thin shield or a higher-rated lower scrim if S2 shows scorching |
| 9 | Spec 4.2 mass (1,098 g, 2 g margin) | **Items this document finds could add about 20 to 35 g (est.).** The stamped cup is about 64 g by sheet area against 55 g in CAD v3 (+8 g). Full-depth potting in the CAD v3 gap is about 11 cm³, about 12 g, against 5 g (+7 g). The trim band's curl adds about 7 to 12 g at 20 mm width. The 1.5 to 2 mm gaskets add 3 to 7 g (spec Issue 4). A stainless frame would add about 4 g | Weigh the first stamped basket and a potted cartridge sample. Levers: an 18 mm band with a short curl, a narrower potting gap, then the spec's own mass-down list (upper shell, basket gauge, cap wall) |
| 10 | Lead 9.2 (PU or silicone ≥ 140 °C) | **A polyurethane potting rated 140 °C may not exist in filter grades.** K06 recalls 80 to 110 °C (some 120 °C) for filter-grade 2-part PU; P02 found reactive PUR end-cap adhesives but no service rating. Silicone reaches 180 to 200 °C (K06). Both bond poorly to PP without a key or a surface treatment [recalled, general practice] | Plan on a neutral- or addition-cure silicone; the filter OEM names the grade, its rating, how it keys to the PP, and checks cure on our media (4.7) |
| 11 | Lead 9.2 (straight pleats cut round) | **Every cut pleat end round the perimeter is a possible bypass.** The pleats meet the circle at every angle; the potting must seal each cut end over the full 10 mm depth | Per-lot bypass test by particle counts (4.7); a light-table check of the potting at C5 |
| 12 | Spec R10 vs `BOM_and_cost.md` section 8 | **The flat disc misses the consumable cost target on paper.** `BOM_and_cost.md` builds it up to $2.83 at 1k and $2.00 at 10k [unverified], against R10's ≤ $2.5 and ≤ $1.8. (`design_facts.json` and spec R10 now carry $2.83 / $2.00, aligned by the audit of 23 November) | The filter OEM's quote decides (RB-13 RFQ) |
| 13 | Spec 3.2 row 27, 4.1 line 8 vs R12 and S2 | The cartridge cap and frame are specified at heat-deflection ≥ 140 °C (0.45 MPa), but the cartridge must survive 150 °C with no deformation. The cone is the air-wash slot floor, so a small sag changes the slot exit | Ask for ≥ 150 °C at 0.45 MPa in the cartridge RFQ (4.7); S2 decides |
| 14 | Spec 8 step 3 | "Lift the cartridge out by its chimney (it is clean and dry outside). Stand it on its cap." With up-flow the underside is the dirty face, where grease collects (lead 9.2), and standing it on its cap means resting it on the chimney | Manual wording as in 2.2: unhook over the sink, set the cartridge down cap up on a plate or paper towel |
| 15 | Spec 9.3 S4 vs G1 | G1 asks the glass makers for ΔT ≥ 180 K, but S4 quenches "from 180 °C into a cold rinse", which is only about 160 to 165 K with 15 to 20 °C water | Make S4 match G1 (heat to about 200 °C before the quench), or lower G1 |
| 16 | Spec 4.1 line 8, R24 against K11 §12.3, §12.8, §13.1 | K11 asks for synthetic media (no glass fibre: fibre shedding above food, and Prop 65 lists inhalable glass-wool fibres). The spec uses glass media between scrims (lead D3). The frame question is now a tracked item (section 7) | Not a change to D3. Get a fibre-shedding statement and a media flammability statement; a Prop 65 view from counsel |
| 17 | Spec 1.1 (dome assembly permanent) against K09 §6 and K10 B7, B8 | K09 and K10 treat the rim as a replaceable wear part on gas and warn that stretch-on rims trap dishwater and grease. The spec makes the rim permanent, now with a steel band whose curl and the 10 in seal fin add more places for water to sit | Decide whether the rim is user-removable; if not, make it a service part (2.4) and give it drain paths; S4 checks for trapped water |
| 18 | Spec 4.1 lines 9 to 11, 17 | The joining of deck to shell, neck to shell and the head shells is not specified. Line 17 lists "inserts", but K12 recommends thread-forming screws (no inserts) | Proposed in 3.3; confirm in CAD with the tool maker |
| 19 | Spec 3.2 rows 23, 28 | The chimney (Ø70.0, PP-GF30) runs in the well bore (Ø70.4, PPS-GF40) with 0.4 mm diametral clearance. Draft, ovality and moulding tolerance on two glass-filled parts can use all of it | Near-zero draft on short seal lands (4.2); a tolerance study; the honeycomb's skin sealed with the potting silicone (3.2 C6) |
| 20 | Spec 7.1 vs K09 §4, K12 §3.1 | The clamp nut's "snap detent" and the new locking tab are on PPS-GF40, which has 1.5 to 2 % elongation and is unsuited to snap features | A short, stiff key into a hub notch, or a separate stainless spring clip; test the hold after heat ageing (section 7 item 2) |
| 21 | Spec 4.4 and `BOM_and_cost.md` G0-13 vs K11 §2.6 | The prototype basket band is joined with RTV108, which the spec itself believes to be acetoxy-cure. K11 asks for food-grade neutral-cure silicone only for any sealant inside the dome | Weld or crimp the prototype band, or use a food-grade neutral-cure silicone; keep RTV108 for the rig |
| 22 | Spec 5.3.1, 4.1 line 16 | FR-4 glass transition not specified (K11 asks ≥ 150 °C). The Hall sensor's temperature grade is not specified; the deck can reach 83 to 120 °C | Add both to the board specification |
| 23 | `BOM_and_cost.md` 6.1 (end-of-line fixtures "flow, rpm, leak") | The leak test is budgeted but not defined | Proposed definition in 3.4 (complete lid on a sealed plate, dome pressure against a golden-unit window) |
| 24 | Lead section 10 (binding, after D3) | **This document describes the D3 parts, and section 10 changes several of them.** The cap gains a nozzle lip at r 76 with 12 ribs touching the glass (a new contact on the glass underside, and a new wear and cleaning point); the frame and pack grow to Ø146 / Ø138 and seal on a basket ledge; the basket becomes a stepped part with a dish floor (the tray capacity of Issue 7 and the dirty-face clearance of Issue 8 change); the 10 in seal fin grows about 7 mm (rim mass and dishwasher fit); the puck becomes one drum. Masses (Issue 9) and the 1,120 g limit move with them | Revise rows 1.1 (6 to 8), 1.2, 2.5, 3.2, 4.2, 4.3, 4.7 and 4.8 when spec D4 and CAD V4 are released. Ask the filter OEM whether the ribs can be moulded in PP-GF30 at the ±0.2 mm the 2.0 mm exit needs |

---

## Review notes

Independent review of the D2-based version, 23 November 2026. Every number was checked against the lead decisions, D2 (and D1 where cited), the P and K reports, the CFD README and results, `electronics.md` B8 and `build_and_test_plan.md` 3.5. The arithmetic was redone and held except where changed below. Items marked *(superseded by D3)* no longer apply after the revision recorded in the revision notes.

| # | Where | What was wrong | Change |
|---|---|---|---|
| 1 | What to do first, item 2; old Issue 15 | Said the glass RFQ in `build_and_test_plan.md` 3.5 still uses R 210 and 26/28/30 cm pans. It already uses R 172, Ø280, Ø92 and the 10 to 12.5 in rim | Claim removed; send one merged glass RFQ |
| 2 | Old Issue 1 | The slot floor itself lay inside the radial pack's top, so a thicker cap could not fix it | Issue rewritten. *(Superseded by D3: lead 9.2 replaced the radial pack with the flat disc.)* |
| 3 | 2.2, 2.6 | "Wait until the ring is dark" implied the parts are cool; run-on stops at 15 min, so the glass, tray, basket and cartridge can still be hot (spec 8). Hot rim set on any counter | **SAFETY** wording: wait until cool to the touch; set the lid on a heat-proof surface |
| 4 | 2.7 | A hot, hissing or swelling puck was to be carried outdoors, by implication by hand | **SAFETY**: no bare hands, tongs or a mitt if safe, non-flammable surface, leave and call the fire service if it smokes or burns; a soaked puck kept on a non-flammable surface |
| 5 | 2.2 step 1 | "Charge it now" right after cooking, against 2.7 and spec 8 (charge only when cool) | Charge once dry and cool |
| 6 | 2.4 | User-replaceable cell pack had no handling or disposal rule | **SAFETY**: genuine pack only, never a damaged or wet one, battery drop-off for the old one |
| 7 | 3.5, pack-out | The lid was to ship "fully assembled" with the cartridge in a separate pouch, but the basket cannot be fitted without a cartridge. The box was too low. Box weighing cannot see a missing cable or manual against ±35 g of glass scatter | Basket ships loose in its own pocket; quick-start shows the first assembly; box about 160 to 170 mm tall (est.); pocket-fill check for cable and manual |
| 8 | 3.3 stations | Head closed before the flex was plugged in; the battery label applied after the battery access was closed | Order corrected (now ST3, ST4, ST7, ST11) |
| 9 | 3.3 totals | Labour $2.60 (21 min at $7.50/h is $2.63); takt "2 to 2.6" (2.1 to 2.6); two stations exceed the takt | Corrected; line-balance note added |
| 10 | 3.4 leak test | A G5 leak does not change dome pressure, and the direction of a slot error was not stated | Pass logic restated; G5 checked by eye |
| 11 | 4.4 | PA66 growth compared diametral growth on Ø80 with a radial gap at the eye | Radial growth at the eye used; K11's steam-service caution added. *(Percentages re-based by D3 on the 1 mm gap of lead 9.8.)* |
| 12 | 4.2 | Deck gate option at the bellmouth throat would put a vestige on the running-gap lip; PPS nut detent not flagged against the "no snap fits" rule; bore draft wording | Gate option removed; detent note (now Issue 20); bore dimensioning note |
| 13 | 1.2 | 168 °C CFD spot location; gas cartridge range; PP-GF30 ≥ 140 °C against 150 °C survival not flagged | Corrected; the cap heat-deflection issue added (now Issue 13) |
| 14 | 1.4 rule 3 | "Everything below the glass is glass, 304, silicone or PPS" ignored the cartridge materials | Reworded to zone 1, with the cartridge and the prototype exception |
| 15 | 5 row 12 | EU/UK add-on breakdown did not sum to $12.2k to 34k; EMC figure differed from row 3 without a reason | Completed from K11 §11.2; bundling explained |
| 16 | Small items | "Quenching gap" (K06 says MESG); P04 searched 100 to 110 mm holes; "quarter-turn" for a 20° twist; trademark reference; "the only rubber" for the rim; the opposite directions of lock and release twists | Corrected. *(The radial pack's potting-loss figure is superseded by D3.)* |

**Cross-document note (not changed here).** `BOM_and_cost.md` prices the box for a lid "about 126 mm tall". The lid is 138.6 mm tall overall [CAD v3], and with pulp top and bottom the box is more likely 160 to 170 mm tall (est.), so its freight and storage figures may be low.

**Left as the author wrote it.** All other compliance rows and IP facts, which match their sources. The K11-based compliance items stay unverified ("verify with a test lab or counsel before spending"). Proposed joining methods, tolerances and test values remain proposals for CAD and suppliers, not spec decisions.

---

## Revision notes

**23 November 2026, revision for spec D3 (lead decision sections 8 and 9).** What changed:
- **Basis and tags.** Spec D3 is the reference; `BOM_and_cost.md` is quoted as the cost authority (lead 9.1); [CFD final] and [CAD v3] tags added. Final-geometry CFD results are quoted with the note that they used the section-8 radial pack and that lead 9.2 applies their dome-side flow to D3.
- **Cartridge (lead 9.2).** Table 1.1 rows 8a to 8h rewritten for the flat mini-pleat disc: one cap with cone, skirt and chimney; comb frame (flame-retardant or metal open); F9/E10-low glass media between PET scrims; perimeter potting rated ≥ 140 °C (silicone likely); honeycomb; LSR seals G4, G5; magnet; pouch. The bottom cap, hot-melt beads, pleat ring and side seam are gone. Temperature row 8 re-based on the D3 exhaust (73 °C at Medium) with the hot tray under the dirty face.
- **Basket (lead 9.2, 9.8).** Ø148 cup with a flat tray and 2 mm lip, plain 3 mm top band, 11.5 mm perforated band, hooks onto the cap skirt; finish order bead-blast, weld, electropolish, passivate. Blank, mass, hole count and tray capacity re-calculated (4.3, 2.5).
- **Rim (lead 8.4, 9.8).** Four seats with the CAD v3 profile (10 in seal fin under the glass, outer land for the larger pans); trim band held by a rolled edge over a moulded bead, no adhesive; the D2 options "co-moulded" and "bonded" removed. New DFM notes on the band's shape, curl, thermal mismatch, water and mass.
- **Check-skirt deleted** everywhere (lead 9.2): table rows, the weekly check, the replacement table, the assembly station, the nut's skirt groove and tool insert, the rim RFQ's skirt line, the IP list.
- **Gaskets and seals (lead 9.8).** G1, G2 now LSR 1.5 to 2 mm; every seal silicone, not TPE (new rule 5 in 1.4).
- **Cleaning (section 2).** Disassembly and reassembly re-counted: 3 actions apart, 3 back per cook (unchanged count; the basket now unhooks from the cap). Cartridge change re-counted per hand action: 8 steps, 9 actions. Ring signals without icons (lead 9.6); new reset pattern (white sweep, then one amber segment for 10 s). Set-down advice for the greasy underside. Weekly rim check covers the trim band and seal fin. Battery access via the service top cap [CAD v3].
- **Assembly (section 3).** New filter-maker stations C1 to C10 (pleat, comb loading, cut round, pot, honeycomb, magnet, seals, test, pack). CM stations renamed ST0 to ST12; the check-skirt station removed; slip-torque proof (3 N·m) added at ST2; running-gap check ≥ 1 mm at ST6; pack-out weights updated (basket 64 g, cartridge 83 g). Touch time stays about 18 min.
- **DFM (section 4).** New rows for the cartridge cap and the comb frame; nut row with posts at r 58 and a locking tab; deck and fan with the ≥ 1 mm gap; rim and gasket rows rewritten; light guide's material and flammability class open.
- **RFQs.** Glass RFQ (4.5): 3.0 mm baseline, 3.2 mm for comparison only, 1.5 to 2 mm gasket squeeze, 3 N·m clamp, candidate factories. Rim RFQ (4.6): CAD profile, HCR with an LSR comparison, rolled-edge band, LSR G1 to G3, no skirt, prototype casting silicones [WEB P04]. Cartridge RFQ (4.7) rewritten for the flat disc. New stamping RFQ (4.8) for the basket and trim band.
- **New section 7:** the nine tracked open items of lead 9.8 in one table, with owner and the test or quote that closes each.
- **Issues.** Closed by lead section 9 and removed: old 1 (cap cuts into the radial pack), 2 (no room for potting), 3 (gasket squeeze; now section 7 item 1), 4 (hub turning; section 7 item 2), 5 (mount sag vs gap; section 7 item 3), 6 (no plain metal above the holes), 7 (finish order), 9 (TPE or LSR), 10 (polyamide hot melt), 11 (trim joint), 12 (light guide; section 7 item 7); old 15 was already withdrawn. Kept and renumbered: old 8 → 16, 13 → 17, 14 → 18, 16 → 19, 17 → 7, 18 → 22, 19 → 23, 21 → 15, 22 → 13, 23 → 20; old 20 (quarter-turn) is closed because D3 says "about 20°" throughout. New: 1 to 6, 8 to 12, 14 and 21.
- **Compliance checklist and IP note** kept with their "verify" flags; row 1 updated to lead 9.5 and 9.6, rows 2 and 6 to the new parts; the IP list and attorney questions updated for the flat cartridge and the four RFQs.

**23 November 2026, cross-document consistency and safety audit.** What changed:
- **Lead section 10** (added to the decision record after this revision): a notice under Basis; "What to do first" items 2 and 3 now send the cartridge RFQ at the section-10 sizes, hold the basket RFQ for CAD V4 and tie tooling to the section-10 success criteria; notes at the top of 4.7 and 4.8; new Issue 24 lists what will change. The D3 descriptions stay until spec D4 and CAD V4.
- **Reviewed CFD:** the nut row of 1.2 quoted 41 °C make-up air; the reviewed figure is 35.6 °C with about 91 % of the exhaust drawn back in, and near 70 °C with a working air-wash.
- **Fire test S3** (section 7 item 8): at a test lab after week 8, never at home.
- **[CFD final] tag** now states the model's limits: steady, axisymmetric, still air, passive steam (qualitative humidity), older radial cartridge in the basket.

*End of document E4.*
