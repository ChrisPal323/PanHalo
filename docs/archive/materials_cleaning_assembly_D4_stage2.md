# PanHalo V2: Materials, cleaning and assembly

Document E4 (materials and operations), **revision D4**, 23 November 2026. Status: engineering draft for the founder and the lead engineer. It replaces revision D3 of the same day (kept in `docs/archive/materials_cleaning_assembly_D3.md`). **Nothing in it has been measured.** Every temperature, life, mass, cost and cycle time is an estimate or a simulation result until the tests of spec section 9.3 and the build plan have run.

## This document in plain words

**What it is.** The "what is it made of, how do I clean it, how is it put together, and what do I send to the factories" document. Part by part it says which material each piece is, why, whether it may touch food, how hot it gets and how hot it is allowed to get. Then it explains, as the user would do it, how the lid comes apart and is cleaned; then how a factory (and you, by hand, for the prototypes) puts it together; and last, the quotation requests (RFQs) for the glass, the silicone rim and seals, the filter cartridge, the steel basket and trim band, and the two plastic parts of the drum.

**What changed in D4.** The lid was reshaped to fix the airflow problem that the D3 simulation found, and this document now describes that shape as built in CAD V4:
- The **steel basket** under the glass is now a shallow cup whose wall and wide flat ring are solid. Smoke enters only through a narrow sloping ring of small holes near its bottom (the **perforated cone**), behind two layers of fine steel mesh. The solid disc in the middle (the **drip dish**) catches what drips from the filter.
- The **orange filter cap** now ends in a lip with 12 tiny ribs that touch the glass. They hold a 2 mm slit through which the fresh air blows down the inside of the glass (the **air-wash**).
- The **drum** of the power puck has one outlet seam aimed 30 degrees upward with a knife-sharp lower lip. The fan's power electronics moved into the drum on a small **deck board**, joined to the grip head by a flexible circuit (the **flex**) that carries the battery current.
- The rim seats all four pan sizes on one level; the steel **trim band** on the rim is now a slim 5 mm ring.
- The cleaning, assembly and supplier sections are rewritten for these parts. The basket quotation request, held in D3, now goes out and asks for two ways of making the holes.

Some numbers are not final: the temperatures of the glass, the basket and the drum come from simulation runs that breathed cooler air than the real lid will, and the cartridge life is still the D3 estimate. They are marked as pending (see Tags) until the last calculation still running, or the filter test, replaces them. The airflow model's new results (exhaust temperatures, fan pressure and speed) arrived while this was written and are used.

**What you do next.** Keep V2 private and send the five quotation requests in section 6 (list below). Ask the lead to settle the six points at the top of the Issues list, the first two being the mesh sleeve, which may hold grease, and the drip dish, which spills when the lid is tilted. Start the compliance folder. Then write the manual's care pages from section 3.

**Confidential.** This document carries V2 specifics. Do not publish it. Do not send V2 drawings to a supplier without a signed non-disclosure agreement (for Chinese factories, a non-use, non-disclosure, non-circumvention agreement) until the patent attorney has answered section 8.3 (lead §6).

**Basis, in order of authority** (later sources win where they differ; brief of 23 November):
- **Binding:** `docs/V2_lead_decisions.md`, sections 1 to 12. Section 12.3 is the newest ruling and wins over anything older; 12 wins over 10 and 11, 10 over 8 and 9.
- **CAD V4 as built** governs every dimension, area and mass (lead 12.2 item 10): `cad/PARAMS_v4.md` (with its supplier notes for the basket and its open items), `cad/out_v4/checks.txt`, `mass_table.json`, `section_profiles.json`. Pictures: `cad/renders/v4_section.png` and `v4_exploded.png`. Some labels in `mass_table.json` are stale and being corrected (lead 12.3 item 16; spec Issue 36); this document uses the parameters and checks, not the labels.
- **Airflow fix study:** `analysis/cfd/fix/exterior_results.md` and `interior_results.md` (cases `fix_int_step50w`, the chosen basket), ruled on in lead 12.1 to 12.3.
- **1-D system model re-run for D4:** `analysis/model/results/v2_fix.md` (23 November, 16:23): exhaust and cartridge-inlet temperatures, fan pressure and speed, dome suction, pack and cone losses, with the warm make-up air. The coupled final CFD write-up (`analysis/cfd/fix/fix_final.md`) had not landed.
- **Electronics:** `docs/electronics.md` revision 3, Part B (boards, flex, coatings, end-of-line test), and `docs/_d4_notes_electronics.md` (items 34 and 35 apply here).
- **Spec:** `docs/V2_design_spec.md` at D4: sections 0 to 4.2 and 9 are at D4; part numbers follow its section 4.1 (lines 1 to 19, with 2a for the trim band; 19 is the new deck board). Its later sections were being revised while this was written; where they still carry D3 text this document follows the decision record and CAD V4 and says so.
- **Cost:** `docs/BOM_and_cost.md` at D4 is the cost authority (lead 12.3 item 13). Every price here is quoted from it, with its status word; none is re-estimated. Canonical totals: `docs/_d4_pending/cost_canonical.json`.
- **Research:** K03, K04, K06, K09, K10, K11, K12, K14 (written without web access, then audited); P01 to P04 and R01, R02 (web).
- **Sister documents:** `docs/build_and_test_plan.md` (step-by-step prototype builds and tests), `docs/electronics.md` (A9 soldering sequence, B8 end-of-line test).

**Tags.**

How to read this table: each tag says where a number comes from and how much to trust it.

| Tag | Meaning |
|---|---|
| [WEB Pxx], [WEB Rxx] | Seen on the web in that report (web-confirmed) |
| [recalled Kxx] | From memory in that knowledge report; not checked on the web |
| [unverified] | A guess, or nobody has seen it |
| (est.) | A calculation or estimate made for this document, shown where it matters |
| (calc) | Arithmetic on stated inputs |
| [CAD V4] | From the CAD V4 model as built (23 November) |
| [CFD fix] | From the airflow fix study of 23 November: axisymmetric, steady, still room air, steam carried as a passive tracer, the air-wash a low-Reynolds-number jet in a turbulence model. The interior runs breathe 25 °C make-up air (they are **comparison runs**); the real make-up air is about 37 °C at Medium (lead 12.1 item 3), so their temperatures inside the lid are low by roughly 10 to 12 K until the coupled runs land |
| [CFD old] | From the 11 reviewed runs on the older, provisional geometry |
| **[pending D4 model]** | A value kept until the coupled final CFD write-up (`analysis/cfd/fix/fix_final.md`) or a later model output replaces it: the comparison-run temperatures of the glass, basket and drum, the D3 glass value in the safety note, and the D3 cartridge life. The 1-D model re-run (`analysis/model/results/v2_fix.md`) landed while this revision was written; its values are used and carry no marker. Every marker is listed in `docs/_d4_pending/materials_register.md` |
| **SAFETY** | A step with a lithium-cell, hot-surface, glass or fire risk |

Words used throughout (the spec's terms): **fresh-air inlet** (the shadow gap at the foot of the drum), **clean-air outlet** or **seam** (the slit near the top of the drum), **air-wash nozzle** (the 2.0 mm slit at the cap lip), **power puck** (drum, neck and grip head: the part that twists off), **drum** (the puck's Ø123 body; its two mouldings are the **lower drum** and the **cap band**), **basket drum** (the basket's Ø148 wall), **flange**, **perforated cone**, **drip dish**, **ledge ring** and **flame-trap sleeve** (the basket's parts), **cap**, **nozzle lip**, **ribs**, **frame**, **pleat pack**, **chimney** and **carbon honeycomb** (the cartridge's parts), **dirty plenum** (the space under the pleat pack) and **clean plenum** (over it), **deck board** (in the drum) and **head board** (in the grip head), **battery-rail switch** (the fan supply switch at the head end of the flex), **food room** (the clearance over the food).

Hob types: **simulated for induction, ceramic and electric hobs only.** Gas is not validated until the Rev A gas test (spec A10; lead 12.1 item 4).

---

## What to do first, in order

1. **Keep V2 private.** Put the questions in section 8.3 to a patent attorney this week. Question 3 decides whether the RFQs below can go out before a provisional is filed.
2. **Send five RFQs** with the specifications in section 6, every size from CAD V4:
   - **Glass** (6.1): Ø280 × 3.0 mm at R 172 with a Ø92 hole; 3.0 mm is the baseline and 3.2 mm is accepted if it is the factory's stock thickness (lead 12.3 item 7; but read Issue 3 before accepting it). New: the inner face at r 72 to 77 mm is touched by the cap's 12 ribs. One merged glass RFQ with `build_and_test_plan.md` 3.5, not two.
   - **Rim and small seals** (6.2): one seat plane, the 10 in seal fin about 7 mm longer, liquid silicone rubber (lead 9.8) quoted against compression-moulded silicone, the 5 mm trim band fitted.
   - **Cartridge** (6.3): the Ø146 frame and Ø138 pleat field sealing on the basket ledge, the cap with the nozzle lip and 12 ribs, and a spare cap variant with a 1.5 mm nozzle (lead 12.2 item 4).
   - **Stamping house** (6.4): the stepped basket, **quoted by both perforation routes** with the limits of lead 12.3 item 12, the trim band (0.3 × 5 mm ring) and the inlet guard.
   - **Drum moulder** (6.5, new): the lower drum and the cap band, with the questions on the seam angle tolerance, the sharp lower lip and the strut ends (lead 12.1 item 1, 12.3 items 10 and 11).
   - Send them as **sample and budget quotes, not tooling orders.** Tooling waits for the week-4 gate (spec 9.4): the Rev A fog, fume and seam tests (A2, A6, A7, A8) can still move the cap (the 1.5 mm fallback) and the seam.
3. **Ask the lead to settle six points before the basket, cartridge and rim designs freeze** (Issues 1 to 6): the mesh sleeve's cleaning and its wicking lower edge; the drip claim when the lid is tilted; 3.2 mm glass against the 1,120 g limit once the not-yet-drawn items are added; which side of the cone may carry a burr; the nozzle ribs against the nut posts (two stops for one part); the matte seam without a second shot.
4. **Start the compliance folder** (K11 §12.7). Ask every food-zone supplier for the documents in table 1.3, including the cartridge potting compound and the orange cap colourant (the cap's top is now in a drip path, 1.3).
5. **Two free actions:** email CARB for a written applicability answer, and run a trademark knockout search on PANHALO and HALO (section 7 row 5; section 8.3 question 7).
6. **Before pilot unit 1, build the end-of-line fixtures** of 4.5: a reference orifice for the puck, a sealed plate for the complete lid, and the board-set fixture that tests the head and deck boards through the flex (`docs/electronics.md` B8 steps 4 and 5). K12: an orifice jig is the only way to catch a leaking gasket or a weak fan.
7. **Write the cleaning and care pages of the manual** from section 3.
8. **Track the open items** in section 9 until each has its test or quote.

---

## 1. Materials, part by part

Three tables cover the same parts, numbered as spec 4.1 (lines 1 to 19, with 2a; 8a to 8h are the cartridge's own pieces). Table 1.1: what each part is made of, why, its look, and whether it goes in the dishwasher. Table 1.2: the temperature it sees against the rating it must have, with the margin. Table 1.3: its food-contact position and the paperwork it needs. Section 1.4 lists the rules that apply to every part. Masses are [CAD V4] (`mass_table.json`) unless marked; they are estimates until weighed. Section 2 gives the five groups of parts that changed in D4 in detail.

### 1.1 Material, reason, finish, dishwasher

How to read this table: one row per part of spec 4.1; the mass column is CAD V4.

| # | Part | Mass (g) | Material and grade class | Why this material | Colour and finish | Dishwasher |
|---|---|---|---|---|---|---|
| 1 | Dome glass, Ø280 × 3.0 mm, R 172, Ø92 hole, with frit | 542 | Soda-lime float glass, fully tempered. 3.0 mm is the baseline; 3.2 mm is accepted if it is the glass maker's stock thickness (lead 12.3 item 7; +36 g, about 573 g of glass; see Issue 3) | Takes a hot rim, scouring and dishwashers; inert; what every lid factory already makes (K09 §3, K10 B). Polycarbonate fails on heat, crazing, scratching and the EU bisphenol-A ban (K09 §3.3) | Clear. Graphite ceramic frit, lead- and cadmium-free, fired on the **outer** face: 20 mm band at the hole (r 46 to 66), 8 mm band at the edge (r 132 to 140), one alignment dot | Yes, as part of the dome assembly |
| 2 | Stepped rim, 4 seats on one plane (10 / 11 / 12 / 12.5 in at r 128 / 139 / 149 / 158) | 108 | Platinum-cure silicone, heat-stabilised (≥ 250 °C intermittent), 55 Shore A, post-cured. Lead 9.8 asks for seals in **liquid silicone rubber (LSR)**, not TPE; the rim is the lid's largest seal, so D4 specifies an LSR grade and quotes it against compression-moulded silicone (HCR, the costed route; 2.5, 6.2) | The usual food-safe rubber for a hot pan rim (FKM also takes the heat but is a fluoropolymer, so it is excluded). Platinum cure plus post-cure keeps volatiles and smell low (K09 §6). Silicone, not TPE: TPE swells with cooking oil (K14 §3.5) | Warm grey, matte (lead §4). Expect slow darkening where it sits on the pan (K12 §3.4) | Yes |
| | *Rim profile [CAD V4]* | | A U-channel on the glass edge (top lip from r 137 over the edge frit, 1.2 mm round the ground edge, a 0.8 mm grip layer under the glass from r 124); the **10 in seal fin** under the glass (outer face r 131, tapered from 2.4 mm at the root to 1.2 mm at the foot, about 13 mm tall, extended about 7 mm so its foot lies on the common seat plane at z −73); an outer land at z −73 for the 11 to 12.5 in seats with 2.0 mm locating ribs (1.5 mm for the 10 in); a 1.1 mm brim that carries the trim band and ends in an R2 bullnose. Lid Ø332 | | | |
| 2a | Rim trim band (baseline; left off in the all-silicone fallback) | 12 | 304 stainless, 0.3 mm: a **flat ring 0.3 × 5 mm at r 157.4 to 162.4** (lead 12.3 item 6). Made by rolling a strip edgewise, butt-welding, flattening and brushing (`BOM_and_cost.md` line 2a). Held by a **rolled edge over a moulded bead, no adhesive** (lead 9.8); CAD V4 does not yet draw the rolled edge (Issue 7) | Lead §4 look: one bright line at the outer edge. 304, never 201 or 430, on anything washed (K09 §5.1) | Brushed #4; passivated | Yes |
| 3 | Hub (flange r 54, lugs, sleeve, well, ribs) | 31 | PPS-GF40, food-contact grade | Heat-deflection temperature 260 to 270 °C; UL 94 V-0 without an additive (so no PTFE anti-drip); no moisture growth, so the thread and bayonet stay to size; dishwasher-proof; about 0.3 W/m·K, so it is the puck's thermal break (K09 §4) | Black, as moulded; hidden by the frit band and the drum | Yes |
| 4 | Clamp nut + 6 posts + locking tab | 24 | PPS-GF40, food-contact grade | As the hub. The six Ø3 posts land on the cartridge cap at r 58 and set the air-wash slot depth there (6.34 mm), so the material must not creep or swell. The tab stops the nut backing off (lead 9.8); not yet drawn (lead 12.3 item 16) | Black, as moulded | Yes |
| 5 | Glass gaskets G1 (above the glass), G2 (below) | 9 (at 1.2 mm as drawn; +2 to 6 g at 1.5 to 2 mm) | LSR, platinum-cure, 50A, **1.5 to 2 mm thick** (lead 9.8); CAD V4 still draws 1.2 mm (lead 12.3 item 16) | Compliant clamp: no rigid part touches the glass (K10 B3). The thicker gaskets take up glass waviness | Hidden | Yes |
| 6 | **Stepped basket** Ø148: basket drum, flange, perforated cone, drip dish, welded ledge ring | 61 | 304 (or 316, which the CAD supplier notes allow), **0.35 mm**, no stiffening bead (lead 12.2 item 3); drawn and restruck; cone perforated R1.5 T2.0, 717 holes (2.1) | Sees the fumes and the pan's radiant heat in use (1.2) and up to about 215 °C in fan-off abuse; dishwasher; the flange and dish are the radiation shield and the drip catch (K09 §11.5) | Bead-blasted, tea-strainer detailing; finish order bead-blast, weld, electropolish, passivate (lead 9.8) | Yes, top rack, rim down |
| 7 | Flame-trap sleeve on the cone | 5 | 304 woven wire cloth, 40 × 40 mesh, 0.18 mm wire (0.455 mm opening), 2 layers, one formed cone ring inside the perforated cone (mesh face 28.7 cm²); fixing method to be quoted (2.1) | Catches droplets. The opening is below the roughly 0.9 mm maximum experimental safe gap (MESG) of hexane-type vapour (K06 A4). Never called a flame barrier in customer copy (K11) | Natural, electropolished | Yes (welded into the basket) |
| 8 | **Cartridge** (consumable): flat mini-pleat disc with up-flow | 84 | Rows 8a to 8h | | Ember-orange cap: the only coloured part | **Never washed** |
| 8a | Cap: slot-floor cone, skirt, **nozzle lip at r 76 with 12 ribs**, flared chimney mouth; chimney with 3 bayonet ears | cap 21.4, chimney 7.9 | PP-GF30, heat-deflection ≥ 140 °C at 0.45 MPa (≥ 150 °C preferred, Issue 12), heat-stabilised, food-contact grade; rated 120 °C continuous (lead 9.4) | Cheapest resin that holds its shape at about 100 °C, on a part that is thrown away (K09 §9.1). The cone is the air-wash slot floor; the ribs set the 2.0 mm nozzle against the glass (2.2) | Ember orange (about Pantone 1655 C [recalled K14]) | — |
| 8b | Frame Ø146 (r 72.0 to 73.0), 10 mm tall, with a 1 mm bottom flange and two moulded comb ribs under the pack | 6.9 | PP-GF30 as the baseline. **Flame-retardant or metal: open** (lead 9.8; section 9) | Same resin and tool family as the cap; the combs replace hot-melt beads (lead 9.2). Its lower outer edge seals on the basket's ledge ring | Black or natural (not specified) | — |
| 8c | Pleat pack: straight parallel pleats, field Ø138, 10 mm deep at 2.5 mm pitch (about 55 pleats), **about 0.108 m² of media** (CAD 1,082 cm²; the 1-D model takes 0.102 m² net after the potting band and the comb teeth, `v2_fix.md`) | 18.0 | Wet-laid glass microfibre, F9/E10-low, laminated between two PET spunbond scrims (0.55 mm total). The lower scrim faces the dirty air | Mechanical efficiency that oil and heat cannot discharge; binder-limited to about 120 to 150 °C (K06 A4). Grease collects on the underside and drips onto the flange and dish (lead 9.2) | — | — |
| 8d | Perimeter potting: a 0.9 mm ring round the pleat field, full 10 mm depth; seals the cut pleat ends to the frame and the frame to the cap skirt (seal G9, dirty to clean) | 3.9 | Polyurethane or silicone **rated 140 °C or more** (lead 9.2). Silicone is the likely family: filter-grade 2-part PU is recalled at 80 to 110 °C (some 120 °C) [recalled K06 A4]. Neutral- or addition-cure; no EVA, no hot melt | The factory dirty-to-clean seal; nothing in the field replaces it | — | — |
| 8e | Carbon plug Ø66 × 22 mm, 200 cpsi, in the chimney (z −13.75 to +8.25) | 26.0 | Extruded activated-carbon honeycomb, coconut-shell base, about 0.35 g/cm³; perimeter sealed to the chimney with the potting silicone | Low pressure drop for its contact time (laminar channels) | Black | — |
| 8f | Seals G4 (chimney lip in the well bore) and G5 (bead on the cap skirt inside the basket drum) | 0.2 | LSR, not TPE (lead 9.8). Two-shot moulding or separate rings: open (Issue 8) | They renew with every cartridge, so the field seals that matter never age | — | — |
| 8g | Interlock magnet | (in the 8 g allowance of line 17) | N42SH NdFeB (150 °C grade), coated, mechanically captured in the chimney rim | Plain N grade weakens near 80 °C [WEB P04] | — | — |
| 8h | Pouch | — | Barrier foil pouch, heat-sealed | Carbon adsorbs smells from cardboard and air on the shelf (K06) | Lot code | — |
| 9 | **Lower drum**: deck, skirt to the bottom edge, bellmouth, **sharp seam lower lip**; 3 bayonet hooks | 38 | PBT-GF30, UL 94 V-0, non-PFAS grade (PPS-GF40 if tests A3 or S2 require it); hooks black PPS | The standard fan-housing resin; V-0 next to the electronics (K09 §4.2). The lip edge is formed on the parting line (2.3) | Warm graphite moulded in (the skirt is visible in the fresh-air shadow) | No: wipe |
| 10 | **Cap band**: top skin, R4 edge, seam upper wall at 30°, motor boss, 4 recessed struts | 31 | PBT-GF20, V-0, non-PFAS | Resists grease and detergent; V-0. Strut end faces drawn in the mould-pull direction, no lifters (lead 12.3 item 10) | Warm graphite, VDI 24 to 27 texture outside; the seam passage walls and struts in the same graphite **moulded in, with a fine matte texture, no paint** (lead 12.3 item 11) | No: wipe |
| 11 | Head shell, neck, service top cap | 19 | PBT, V-0, non-PFAS | Encloses the cell, so V-0. Hard textured surface; no soft-touch paint, which goes sticky with kitchen oil (K14 §3.5) | Head warm graphite VDI 24 to 27; neck black | No: wipe |
| 12 | Halo light guide (three segments, opaque dividers) + floating cap | 4 | Light guide: **material and flammability class open** (lead 9.8); opal polycarbonate was the D2 choice. Cap PBT | Even diffusion. The head sits in warm air (about 47 °C at Medium, 54 °C at Low in still air [CFD fix]), well below a polycarbonate's limit | Opal white light (3,500 to 4,000 K); cap warm graphite. No icons (lead 9.6) | No: wipe |
| 13 | Inlet guard + felt liners | 10 | 304, 0.5 mm, Ø4 holes on a 4.8 mm hexagonal pitch, 63 % open; PET acoustic felt 2.5 mm | A fixed finger guard, so the fan needs no switch. It carries the 170 °C thermostat. The felt absorbs blade tones | Natural; felt colour not specified | No |
| 14 | Fan: Ø80 wheel (11 blades), outer-rotor brushless motor, 3 grommets | 32 | Wheel PA66-GF30 or PPS-GF30; SH-grade magnets; class F insulation; 2 ball bearings with 150 °C non-PFAS grease; silicone 30A grommets | Rated 120 °C continuous, 150 °C survival (lead 9.4), in filtered air only | Hidden | No |
| 15 | Cell pack | 50 | One 18650, 3.0 Ah, 75 °C discharge class (30Q class); protection rated 5 A or more (lead 9.5); resettable 72 to 77 °C cut-off, 5 A fuse and NTC inside the wrap; keyed latching connector rated 3 A or more per contact, not JST-PH (lead 9.6) | Lead D7, 9.5. Hardware protection that works with the microcontroller erased | Wrapped and labelled | No |
| 16 | **Head board** PCBA | 9 | FR-4, 4 layers, 1.0 mm, ENIG, in two halves beside the cell; charger with the fold-back resistor and FET, 24 to 32-pin MCU, 12 white + 6 amber + 3 red LEDs, the **battery-rail switch** with soft start; acrylic or silicone conformal coat, not fluorinated; at least 1 mm of insulation to the cell (1.15 mm in CAD V4) | Coat against condensate (`electronics.md` B6). K11 §12.3 asks for a glass transition of 150 °C or more; the head board's grade is not stated yet | — | No |
| 17 | **Flex** through the neck (switched battery rail, up to 2.6 A), harness, glass-bead exhaust NTC, 170 °C thermostat, grommets, screws, inserts, sealed USB-C receptacle, G3 | 11 | Adhesiveless polyimide flex with 3.0 mm power traces at 1 oz (or 1.5 mm at 2 oz), stiffeners, **soldered at both ends** (the costed route; 2.4); silicone or cross-linked polyolefin wire (no PTFE or FEP); glass-bead NTC; A2 stainless screws; G3 in LSR | No PFAS hiding in wire or tape (K11 §2.7); no plated steel where it is damp (K09 §9.1); a ZIF connector cannot carry 2.6 A (`electronics.md` B6) | — | No |
| 18 | Packaging | — | Kraft box, moulded-pulp cradle, manual, 0.5 m USB-C cable | No EPS. Cable with RoHS, phthalate and chlorinated-paraffin statements (K11 §12.5) | Kraft | — |
| 19 | **Deck board** PCBA (new): boost converter, inductor, motor driver, current-sense shunt and amplifier, micropower Hall switch, exhaust-NTC pads, on the fan deck in the drum | not in CAD; about 3 to 5 (est.) | High-Tg FR-4 (Tg ≥ 170 °C), 2 layers, ENIG, SAC305 solder; **silicone conformal coat rated 150 °C or more, not acrylic**; every part rated to **run at 125 °C ambient** and survive 120 °C unpowered (lead 12.1 item 5 (c); `electronics.md` B6) | It sits in the exhaust, which cools it while the fan runs; a hot-lid wake can start it with the deck still at 100 to 110 °C | — | No |

There is no check-skirt (G6) in the baseline (lead 9.2) and no hole ring in the production glass (lead 12.2 item 6).

### 1.2 Temperature seen against rating

"Normal use" means Medium (4.0 L/s), a 230 °C pan, electric or induction. Three sources are used:
- **The 1-D model re-run for D4** (`analysis/model/results/v2_fix.md`, 23 November 16:23), which breathes the warm make-up air of the exterior study (about 37 °C at Medium, 41 °C at Low) and takes its heat from the coupled CFD runs: **exhaust, and gas entering the cartridge, 80 / 72 / 63 °C at Low / Medium / High** (Medium band 69 to 75 °C), 74.7 °C at Medium 3.6 L/s, and over a 260 °C pan 80 °C at Medium and 89 °C at Low. Gas: about 91 °C at Medium (LOW confidence; gas is not validated). Estimates, not measurements.
- **Fix-study comparison runs** [CFD fix] on the D4 shape for the glass, the basket and the drum, which the 1-D model does not give. They breathe 25 °C make-up air, so these temperatures will be roughly 10 to 12 K higher with the real make-up air; they stay marked as pending until the coupled CFD write-up (`analysis/cfd/fix/fix_final.md`) replaces them.
- Older estimates for fan-off soaks and gas-like surroundings (K09 model; LOW confidence on gas), unchanged.

The margin column is the rating minus the hottest normal-use value in the row; where that value is pending, the margin is pending with it.

How to read this table: one row per part; read across from what it sees to what it must withstand.

| # | Part | Normal use (°C) | Hard use or gas (°C) | Fan off: soak or abuse (°C) | Rating it must have (°C) | Margin in normal use (K) | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Glass | [CFD fix] inner face 52 mean, 83 maximum at Medium; 55 / 87 at Low; outer face up to 81 at Medium (25 °C make-up air) [pending D4 model] | 260 °C pan: not run on the D4 shape (older geometry: up to 102 at 5 L/s [CFD old]). Gas: 105 to 145 mean, 150 to 250 at the rim [recalled K09, LOW] | 120 to 140; about 180 on gas [K09 model] | About 250 continuous; thermal shock ΔT ≥ 180 K (RFQ 6.1) [recalled K09] | About 165 on the comparison run | Ample on temperature. The real risks are thermal shock (hot glass into cold water) and chips at the edge or the hole |
| 2 | Rim | Where it sits on the pan: [CFD fix] silicone maximum 154, set by the 180 °C pan wall of the model; 120 to 200 [recalled K09, LOW] | 150 to 250 on gas (est.) | As hard use | About 200 continuous, 230 for limited hours [recalled K09]; heat-stabilised grade ≥ 250 intermittent | About 45 (154 against 200) | **Thin on gas.** Test A3 logs the rim (pass ≤ 230 °C). Expect darkening |
| 2a | Trim band | Not modelled. It lies directly over the 12.5 in seat (r 158), so on a 12.5 in pan it runs close to the pan-rim temperature less the drop through 1.1 mm of silicone: roughly 80 to 170 (est.) | Up to about 200 on gas (est.) | — | 304: no limit below about 290, where heat tint starts [recalled K09]. The silicone bead under its rolled edge: as row 2 | Over 100 for the steel | Fine for the metal. It is hot metal: never a grip (spec R14). The silicone under it grows much more than the steel when hot, so the rolled edge's hold is checked after heat ageing (S4; Issue 7) |
| 3 | Hub | Fresh-air side at the make-up air temperature: about 37 at Medium, 41 at Low in a 25 °C room [CFD fix, exterior]. The well bore faces the chimney, which carries the exhaust: 72 at Medium, 80 at Low (1-D model, `v2_fix.md`) | Gas: make-up air 45 to 145 [K03, LOW]; exhaust about 91 at Medium (1-D model, LOW; gas not validated) | Similar to the deck, 61 to 83 (est., K09) | PPS-GF40: heat-deflection 260 to 270; relative thermal index 200 to 240 [recalled K09]. Rated 120 continuous (lead 9.4) | About 40 (80 at Low) | Large margin |
| 4 | Nut + posts | In the air-wash slot at the make-up air temperature, about 37 at Medium [CFD fix, exterior]; the posts stand on the cap | As row 3 | With the fan off, steam can leave up the fresh-air path past the nut: about 100 (spec 2.3) | As the hub | Over 80 | Large margin |
| 5 | G1, G2 | 40 to 60 (est.): fresh air and the glass near the hole | Up to 110 to 145 on gas (est.) | 100 (steam) | Silicone 180 to 200 and more [K06 A4] | Over 120 | Large margin |
| 6 | Basket | [CFD fix] flange underside 60 mean, 62 maximum; dish underside 84 mean, 93 maximum at Medium; 65 / 101 at Low (25 °C make-up air) [pending D4 model]. 100 to 120 once oily [K09] | 125 to 165 on gas [K09] | 150 to 215 [K09, for a solid tray under the filter] | 304: no limit in this range; heat tint above about 290 [recalled K09] | About 190 | Large margin for the steel |
| 7 | Sleeve | The fume entering the cone: the gas entering the cartridge, 72 at Medium, 80 at Low (1-D model, `v2_fix.md`); in the comparison run the local peaks at the pack underside were about 10 K above its mean [CFD fix] | A brief flare: flame temperature | As the basket | 304 | — | Fine for the metal. The flame-trap action is LOW confidence until test S3 (K11) |
| 8 | Cartridge (cap, frame, pack, potting, honeycomb, seals) | Gas entering the pack (the 1-D model's exhaust, which it takes as the cartridge and fan inlet): **72 at Medium 4.0 L/s (band 69 to 75), 80 at Low, 63 at High**; 74.7 at Medium 3.6 L/s; over a 260 °C pan 80 at Medium and 89 at Low (1-D model, `v2_fix.md`). The coupled CFD gives 68.3 at Medium for dry gas (`v2_fix.md`). [CFD fix] comparison run, 25 °C make-up air: pack underside 59 mean, 69 maximum at Medium, 65 / 79 at Low [pending D4 model] | Gas: about 91 at Medium; the 85 °C step-up then runs High, about 83 with the filter due (1-D model, LOW; gas not validated) | 85 in a soak; 120 to 130 with the burner left on [K09 model]. The flange 4.65 to 5.65 mm and the dish 11.6 mm under the dirty face reach 150 to 215 [K09] | Rated 120 continuous, 150 survival (lead 9.4, spec R12). Cap and frame PP-GF30: heat-deflection ≥ 140 at 0.45 MPa. Potting ≥ 140 (lead 9.2). Glass media and PET scrims 120 to 150 [K06 A4]. LSR 180 to 200 and more. N42SH 150 [WEB P04]. Grease-loaded carbon: keep below 120 [K06 A4, LOW] | About 40 at Low (80), 48 at Medium (72); 31 over a 260 °C pan at Low | Fine on electric and induction; Low over a searing pan is the warm case. Gas sits below the 120 °C rating on paper (not validated). **Fan-off abuse sits at the rating, the lower PET scrim faces a hot flange 4.65 mm away (Issue 11), and the 150 °C survival point is above the caps' ≥ 140 °C heat-deflection floor (Issue 12).** Test S2 decides (≤ 150 °C, no deformation; log the pack underside). An oil-loaded cartridge can self-heat (K09 §14.1, K11 hazard 16) |
| 9 | Lower drum | Deck top, bellmouth and seam lip in the exhaust: 72 at Medium, 80 at Low (1-D model, `v2_fix.md`); deck underside in the fresh air, about 37; outer face [CFD fix] 49 mean at Medium, 53 at Low (25 °C make-up air) [pending D4 model] | Gas: 85 to 120 [K09]; exhaust about 91 at Medium (1-D model, LOW) | 61 to 83 with the isolated mount; up to 108 in K09's worst soak (`electronics.md` B4) | PBT-GF30: heat-deflection 205 to 210, thermal index 130 to 140 [recalled K09]. Rated 120 continuous (lead 9.4) | About 40 (80 at Low) | OK. PPS-GF40 is the fallback if A3 or S2 show more |
| 10 | Cap band | Skin in the warm pocket of air round the neck and head: about 47 at Medium, 54 at Low [CFD fix, exterior]; struts and the seam's upper wall in the exhaust: 72 at Medium, 80 at Low (1-D model, `v2_fix.md`) | Exhaust about 91 on gas at Medium (1-D model, LOW) | 59 to 67; 80 gas-like [K09] | PBT-GF20: thermal index about 130 [recalled K09] | About 50 (80 at Low) | OK. Touch target: puck top ≤ 60 °C (spec R14), not yet estimated |
| 11 | Head, neck, service top cap | Air round the head about 47 at Medium, 54 at Low, 40 at High in still air [CFD fix, exterior, with the exhaust assumed at 70 °C at Medium, 75 °C at Low and 63 °C at High; the 1-D model now gives 72, 80 and 63 °C, so the pocket at Low may be warmer than 54 °C]; the head settles at 48 to 49 at Medium, about 55 at Low, 42 to 45 at High (est., `electronics.md` B7) | Gas: not modelled | 43 to 46 on electric; about 59 gas-like [K09] | PBT: thermal index about 130 [recalled K09] | About 75 | Material fine. Touch target grip head ≤ 50 °C (R14): missed on a long Low cook in still air (spec Issue 38) |
| 12 | Halo and cap | As the head | As the head | As the head | Polycarbonate heat-deflection 125 to 135 [recalled K12]; material still open | About 70 | Large margin for polycarbonate |
| 13 | Guard and felt | Filtered exhaust: 63 at High to 80 at Low (1-D model, `v2_fix.md`) | About 91 on gas at Medium (1-D model, LOW) | About 85 | 304: none. PET felt 120 to 150 [recalled K06] | About 40 for the felt (80 at Low) | OK in use. A flare that reaches the guard could scorch the felt before the 170 °C thermostat opens: watch for it in S3 |
| 14 | Fan | Exhaust 63 at High to 80 at Low; over a 260 °C pan 80 at Medium and 89 at Low (1-D model, `v2_fix.md`) | About 91 at Medium on gas; High on gas with the filter due about 83 (1-D model, LOW) | 61 to 83 | 120 continuous, 150 survival (lead 9.4); grease and SH magnets 150 | About 40 (80 at Low); 31 at Low over a 260 °C pan | OK on electric and induction; the gas margin depends on A3 and A10. Grease life roughly halves every 10 to 15 K, but the product needs only 200 to 500 h (K09 §14) |
| 15 | Cell pack | As the head (row 11). The cell's own resistance is now the largest heat source in the head while the fan runs: about 26 mW at Medium, 0.19 W at High (est., `electronics.md` B2.3) | Gas: to list gas at all, the dummy cell stays ≤ 55 (spec A10) | 43 to 46 on electric; about 59 gas-like [K09] | Charging only at 5 to 43 (a lid on the charger outside it waits and starts by itself, lead 12.1 item 6); firmware cell step-up one speed above 52, back below 48 (provisional); firmware discharge cut-off 65; resettable cut-off 72 to 77; 30Q discharge rating 75 (lead 9.5, 12.1 item 5) | About 10 to the 65 °C stop at Low; 16 to 17 at Medium (est.) | **Targets:** dummy cell with a 0.3 W heater ≤ 48 °C after 20 min at Medium and ≤ 55 °C after 60 min at any speed with the step-up applied by hand, still air (S1, lead 12.1); ≤ 60 °C fan-off (R13). At Low it passes only with the step-up, with about 3 K to spare (spec Issue 38). Live-cell tests abort at 55 °C |
| 16 | Head board | As the head; while charging (fan off) the charger adds about 1.2 W at 1.0 A and 0.6 W at 0.5 A (`electronics.md` B2.2). Heat released in the head while the fan runs: at most 0.3 W at Medium, 0.6 W at High (lead 12.1 item 5) | — | — | FR-4 glass transition 130 to 150 [recalled K11]; parts rated 85 to 125 | About 30 for an 85 °C part at Low (55 against 85) | Adequate; no part rated below 85 °C in the head |
| 17 | Flex, sensors, thermostat | Flex deck end in the drum: exhaust 72 at Medium, 80 at Low (1-D model, `v2_fix.md`); thermostat on the guard 70 to 110 (est.) | — | 120 in a soak (the deck's rating) | Adhesiveless polyimide (well above 120); glass-bead NTC to 270 [WEB P03]; thermostat opens at 170 (provisional) | About 40 (80 at Low) | OK. The deck-end solder joint cycles with every cook (2.4) |
| 19 | Deck board | Exhaust 72 at Medium and 80 at Low (1-D model, `v2_fix.md`) (`electronics.md` B6 says up to about 75 running), plus its own heat: about 0.46 W at Medium, 1.1 W at High, 1.5 W at the 8 W limit (est., `electronics.md` B7, on the D3 power budget) | Not validated on gas | Soaks to the 120 °C hot-side rating unpowered; a hot-lid wake starts it at 100 to 110 | **Run at 125 ambient**, survive 120 unpowered (lead 12.1 item 5 (c)); FR-4 Tg ≥ 170; silicone coat ≥ 150 | About 45 running before its own heat; 15 to 25 at a hot-lid wake | **Open:** no boost converter or micropower Hall switch rated for 125 °C ambient is confirmed yet (spec Issue 40) |
| 18 | Packaging | Storage and transport only | | | | | — |

### 1.3 Food-contact position and paperwork

The regulatory basis is unchanged from D3; D4 only moves parts between zones where the new shape changes where liquid can run.

**Zones** (K09 §8.2, K11 §2.6). How to read this table: each zone, what it means, and which D4 parts are in it.

| Zone | What it means | Parts |
|---|---|---|
| 1. Drip-back | Inside the dome airspace; liquid can return to the pan | Glass underside; rim, with the 10 in seal fin under the glass; hub below the glass; clamp nut and posts; G2; the whole basket (drum, flange, perforated cone, drip dish, ledge ring); flame-trap sleeve; **the top of the cartridge cap (slot-floor cone, nozzle lip and ribs)**: with the fan off, clean condensate from the air-wash slot runs down the cap and drips from its lip, outside the basket, into the pan (lead 12.3 item 8; spec Issue 45) |
| 1-adjacent | Drains into the basket, and a tilted lid can pour the basket (3.3) | The cartridge's skirt, frame, perimeter potting and the pack's lower (dirty) face; G5. K11: declare their materials anyway |
| 2. Air path, no return | Not food contact. Still: V-0 near the cell, RoHS and REACH | Cartridge interior (clean plenum, chimney, honeycomb, upper scrim), inlet guard, felt, fan, the inside of the drum (deck, bellmouth, seam, struts) and the deck board on the fan deck |
| 3. Hand contact | REACH, RoHS, California Prop 65 design limits | Cap band skin, the lower drum's skirt outside, head, neck, service top cap, floating cap, halo, G1, trim band, outer face of the rim |
| None | Inside the puck, away from air and hands | Cell pack, head board, flex, wiring |

**Rules and evidence by material.** Costs are recalled lab ranges [recalled K11 §2.6, LOW]; turnaround 7 to 10 working days. How to read this table: one row per material family, with the rule in each market, the papers to collect and what a test costs.

| Material (parts) | United States | European Union | What to collect | Rough cost (USD) |
|---|---|---|---|---|
| Tempered glass (1) | No specific 21 CFR section. Lead and cadmium matter only for decoration; the frit is outside, but specify it lead- and cadmium-free anyway (Prop 65, Canada) | Framework Regulation (EC) 1935/2004 only; no specific measure for glass | Supplier declaration; lead- and cadmium-free frit statement; one lead/cadmium test on the frit | $100 to 200 |
| Platinum silicone (rim 2; LSR seals G1 to G5; silicone potting if chosen, 8d) | 21 CFR 177.2600 (rubber articles for repeated use; extraction in water and n-hexane). A sealant or potting compound: 175.105 (adhesives) or 177.2600 once cured, food-grade neutral- or addition-cure only [recalled K11 §2.6] | 1935/2004. Silicone is not covered by plastics Regulation 10/2011: national rules apply (German BfR Recommendation XV: volatile organic matter ≤ 0.5 %; LFGB taste and odour test; the French order of 25 November 1992). REACH: siloxanes D4, D5, D6 below 0.1 % | FDA and LFGB reports **for each colour** and each compound; platinum cure only; post-cure ≥ 4 h at 200 °C for the rim and gaskets | FDA $150 to 300; LFGB $300 to 600 per colour |
| 304 stainless (2a, 6, 7, 13; 316 if chosen for 6) | No specific section; ≥ 16 % chromium is accepted practice (NSF/ANSI 51) [recalled] | Council of Europe resolution on metals and alloys: release limits such as nickel 0.14 and chromium 0.25 mg/kg of food [recalled] | Mill certificate; passivation record (ASTM A967); one metal-release test on the finished basket | $200 to 400 |
| PPS-GF40 (3, 4) | The section usually cited, 21 CFR 177.2490, may cover PPS coatings only. Moulded PPS may rest on the resin maker's own food-contact notification [doubtful, K11 audit] | Plastics Regulation (EU) 10/2011: written declaration of compliance; overall migration ≤ 10 mg/dm²; for repeated use the third of three tests counts; test at the worst-case hot, fatty condition [recalled] | Resin maker's notification number and its conditions of use (temperature, fatty food, repeated use); a food-contact black masterbatch (colourants: 21 CFR 178.3297); one migration test on the moulded part | $300 to 700 per test regime |
| PP-GF30 cap and frame (8a, 8b) | 21 CFR 177.1520 (olefin polymers) for the resin; confirm the glass fibre, the orange colourant and any flame retardant are covered [unverified] | 10/2011 declaration | Compounder's and moulder's declarations, now also for the cap top as a drip-back surface (zone 1). A flame-retardant frame grade adds its own statements (no PIP (3:1), no decaBDE, no PFAS) | Declarations only |
| Polyurethane potting, if chosen (8d) | Depends on the chemistry [unverified]; 175.105 as an adhesive [recalled K11 §2.6] | No harmonised rule | Declaration naming the grade and its service rating | Declarations only |
| Glass media, PET scrims, carbon (8c, 8e) | PET: 177.1630 [recalled K11]. No clear section for the others | No harmonised rule | Supplier statements: no fluorochemical finish, no antimicrobial treatment, fibre-shedding behaviour, binder and its wet strength, carbon self-heating test (for shipping refills) | Declarations only |
| PBT, light guide, felt (9 to 13) | Not food contact | Not food contact | RoHS, REACH substances of very high concern, PAH ≤ 1 mg/kg on skin-contact parts coloured with carbon black (the graphite drum, head and cap band) [recalled K11], non-PFAS V-0 statements | Screens $300 to 1,500 |
| Electronics (15, 16, 17, 19) | Not food contact | Not food contact | RoHS, REACH; no fluorinated conformal coat; no PTFE or FEP wire | In the screens above |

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
   - fluorinated conformal coats (both boards);
   - oil-repellent filter finishes.

   Write "UL 94 V-0 at the moulded thickness, non-PFAS grade, no PTFE anti-drip, with the resin maker's written statement" into every purchase specification (K11 §12.3). Claim only "no PFAS in any food-contact or fume-path part". Never claim "PFAS-free".
2. **No bisphenol-A plastics (polycarbonate, polysulfone) in zone 1** (EU Regulation 2024/3190). A polycarbonate halo would be zone 3, which is allowed. Keep it out of the steam path.
3. **No adhesives and no printed parts in zone 1** (K09 §6, §7). Every zone 1 part is glass, 304, silicone, food-grade PPS or, for the cartridge cap, food-grade PP-GF30 (spec R24). The trim band is held mechanically (lead 9.8). The cartridge, below the glass, adds PP-GF30, a potting compound rated 140 °C or more, LSR seals, carbon and a magnet; their declarations are in table 1.3. **Prototype exceptions** (4.6): the printed cartridge cap and frame, and any joint in a hand-built basket. Weld or crimp the basket, or use a food-grade neutral-cure silicone, not an acetoxy-cure RTV (K11 §2.6; Issue 22). Food cooked under a prototype with a printed cap is for tests, not for serving to others (`BOM_and_cost.md` 5.2).
4. **UL 94 V-0 at the moulded thickness** for every plastic within reach of the cell, the boards or the fume path. Each grade's UL card goes in the bill of materials (K11 §12.3). The cartridge cap and frame and the light guide are open departures from this rule (lead 9.8; section 9).
5. **Silicone, not TPE, for every seal** (lead 9.8): the rim, G1 to G5, G8 and the grommets. TPE swells with cooking oil (K14 §3.5).
6. **No aluminium, PA66, phenolic or 201 stainless on any washed part** (K09 §1).
7. **Passivate every formed or welded stainless part** (ASTM A967, citric) (K09 §5.3). The basket's order is bead-blast, weld, electropolish, passivate (lead 9.8).
8. **No burr on the food side of any stamped or perforated part** (lead 12.3 item 12): the outside of the basket, which faces the pan. Deburr the inside too where grease drains and the mesh lies (CAD supplier notes; Issue 4).
9. **Fasteners in A2 stainless**, none exposed in zone 1.
10. **Markings that survive:** fired ceramic on the glass, laser marks on steel and PBT; no paper labels where a rub test applies (K11 §2.3).
11. **Parts that carry power in the drum run at 125 °C ambient** and survive 120 °C unpowered (lead 12.1 item 5 (c)); their board is high-Tg FR-4 with a silicone coat (`electronics.md` B6).

---

## 2. The parts that changed in D4

Look at `cad/renders/v4_section.png` (a labelled cut through the middle of the lid) and `v4_exploded.png` while you read this section. Heights z are in mm with z = 0 at the glass top at the hole edge; r is the radius from the lid's axis (CAD V4 frame, spec 3.1).

### 2.1 The stepped basket

**What it is, in plain words.** A shallow stainless-steel cup, 148 mm across, that hangs under the filter. Its wall (the **basket drum**) and the wide flat ring at its bottom (the **flange**) are solid. Inside the flange the bottom steps down through a short sloping ring full of small holes (the **perforated cone**) to a solid disc in the middle (the **drip dish**). Smoke can enter only through the cone, from below and close to the middle, far from the glass: that is what stops the fresh air short-circuiting into the basket (lead 12.2). Two layers of fine steel mesh (the **flame-trap sleeve**) line the cone on the inside. A thin ring welded inside the wall (the **ledge ring**) is what the filter frame sits on.

**Sizes as built** [CAD V4]. How to read this table: one row per feature, with its size and the reason for it.

| Feature | Size as built | Why |
|---|---|---|
| Sheet | 304 (or 316), **0.35 mm**, no stiffening bead (lead 12.2 item 3) | Stiff enough for a flat flange and a flat ledge, and against dents in the dishwasher. Still thinner than K09's 0.4 to 0.5 mm and K12's 0.6 mm, so S4 includes a dent check |
| Basket drum | Ø148 outside (r 74), inside r 73.65; solid from the flange up to a rolled rim (tube r 0.7, top at z −19.4, curled outward to r 75.4); drum-to-flange corner R1.0 | Solid wall: no suction beside the air-wash jet (lead 12.2) |
| Flange | Solid, r 50 to r 74; underside z −36.0 at r 50 falling **1.0 mm outward** to z −37.0 at r 74 (2.4°); **no lip at the top of the cone** | The drain slope carries grease that drips from the outer part of the filter away from the cone, into the corner against the drum wall (lead 12.2 item 1). Food room under it 37.0 to 36.0 mm |
| Perforated cone | From (r 50, z −36) to (r 41, z −43): 38° from horizontal, 11.4 mm along the slope, 32.6 cm² gross | The only place fumes enter; low and close to the axis, far from the glass |
| Holes | Standard pattern **R1.5 T2.0** (1.5 mm round holes on a 2.0 mm, 60° staggered pitch, about 51 % open in the field, 0.5 mm webs), 5 rows, **717 holes, 12.67 cm² open** (39 % of the cone) in an 8.75 mm band along the slope (8.43 mm used). Lowest hole edge 1.10 mm above the dish floor (rule ≥ 1.0), highest 1.06 mm below the bend (rule ≥ 0.9). A sixth row would need 10.16 mm and does not fit | Lead 12.2 item 2. The 13.0 cm² target is waived: 12.67 cm² costs about 0.7 Pa more (est.). In the 1-D model the holes take 8.0 Pa and the mesh behind them 8.8 Pa of the fan's 125 Pa at Medium (`v2_fix.md`). The 1 mm clearance above the dish stops a grease film bridging into the lowest holes |
| Drip dish | Solid, Ø82 (r < 41), underside z −43.0: the lowest point of the lid, **30.0 mm above the rim of every pan** | Catches what drips from the middle of the filter; radiation shield |
| Ledge ring | Flat ring r 72.6 to 73.65, 0.4 mm, welded inside the drum with its sealing face at z −31.05 | The cartridge frame's lower outer edge sits on it, so there is no gap down the side of the filter (lead 10.2 item 3). Its flatness and the weld are to be quoted |
| Dirty plenum (the space between the filter and the basket) | 4.65 mm over the flange at r 50 rising to 5.65 mm at r 74; 11.6 mm over the dish | Feeds the outer part of the filter through the ring over the flange |
| Hooks onto the cartridge cap | **Not drawn in CAD V4** (Issue 9) | They hold the basket up, so that the ledge ring stays pressed against the frame |
| Mass | Basket 61.1 g, sleeve 4.6 g | |

**How it is made** (`BOM_and_cost.md` 4.2; CAD supplier notes). One draw from a blank of about Ø186 (draw ratio about 1.26, about 24 mm deep; "one or two draws" in the supplier notes), a restrike that forms the 38° cone, the 1 mm flange slope and the flat dish, then trim, curl the rim and form the hooks. Bend radii about 0.4 mm. The holes are made by one of the two routes below. Then comes the finish sequence below, during which the ledge ring and the sleeve are welded in.

**The drain slope and the drip dish, in numbers** (est., from the CAD geometry; liquid grease).
- The flange's corner trough against the drum wall holds about **5 cm³** before liquid reaches the top of the cone. It is a closed ring: when the lid tilts, the grease runs round to the low side and stays in the basket, except that on the high side, beyond about 2.4° of tilt, the flange slopes inward and what is there runs toward the cone.
- The drip dish holds about **6 cm³** before liquid reaches the lowest holes when the lid is level, but only about 2 cm³ at 1° of tilt, 0.8 cm³ at 2°, 0.4 cm³ at 3° and almost nothing beyond 5°. Beyond that, liquid grease runs out through the lowest holes on the low side, down the outside of the cone and off the bottom of the dish (3.3; Issue 2).
- The mesh sleeve's lower edge sits 0.37 mm above the dish floor in CAD V4. A pool deeper than that (about 2 cm³ level) touches the mesh, and cooking oil climbs a 40-mesh cloth by capillary action over tens of millimetres (about 30 mm by a simple capillary estimate). The 1 mm clearance of the holes is then bypassed by the mesh (Issue 1).
- How much grease drips per cook is not known; test A4 weighs the dish, flange and cartridge after an 8-minute sear, and F3 after each of 25 cooks. In the simulation the middle of the filter takes the most flow (face flow up to 1.42 times the mean at the centre, lead 12.3 item 9), so it may load, and drip onto the dish, first.

**The two perforation routes and their limits** (lead 12.3 item 12). The quote asks for both; the choice is made on quotes and samples; the costed baseline stays "cut after forming", the dearer one.

How to read this table: each route, what it costs against the costed route (`BOM_and_cost.md` table `basket_routes`, unverified), and what can go wrong.

| Route | How | Perforation step @1k / @10k (USD, before margin) | Basket line against the costed route @1k / @10k (USD) | Extra hard tooling (USD) | What can go wrong |
|---|---|---|---|---|---|
| **A. Holes cut after forming (costed baseline)** | Fibre laser on a rotary or 5-axis head with a scanner, about 0.1 s a hole, about 87 s a basket | $1.20 / $1.06 | +$0.00 / +$0.00 | — | Holes true on the cone. Laser dross and recast on the exit side; a plain 5-axis head without a scanner is about 0.2 s a hole: +$1.25 / +$1.09 a basket |
| **B1. Flat blank perforated before forming**, flat-bed laser (fly-cutting, about 0.04 s a hole), then drawn | | $0.32 / $0.28 | −$1.10 / −$0.98 | — | The holes run to within about 1 mm of two bends and the webs are 0.5 mm: holes near the bends stretch into ovals and webs may crack; open area changes with the forming strain |
| **B2. Flat blank perforated by a 717-pin die**, then drawn | | $0.10 / $0.06 | −$1.37 / −$1.25 | $8,000 | As B1; how cheap strainers are made; cheapest at volume |
| C. Cam (wedge) pierce die after forming | Indexed sectors, punches normal to the cone | $0.30 / $0.20 | −$1.12 / −$1.08 | $15,000 | Holes true; a long, costly die build; pays back above about 15,000 baskets |
| D. Three pieces (drum and flange, a cone rolled from perforated coil, a dish) | Two laser seams | $0.75 / $0.60 | −$0.56 / −$0.58 | $2,000 | Not recommended: two seams and crevices in the grease path of a dishwasher part |

**Limits for either route** (lead 12.3 item 12), checked on every sample and then by lot:
- **open area 12.0 cm² or more after forming** (12.67 cm² as drawn); measure by counting and sizing the holes from a camera image of the finished cone;
- **no hole longer than 2.0 mm** in any direction (a 1.5 mm hole may stretch by a third at most);
- **no burr on the food side.** The food side is the outside of the cone, which faces the pan. The CAD supplier notes and spec 0.4 say "burrs to the outside of the grease path"; read literally that puts the burr on the food side, against the ruling. This document takes the cautious reading: no burr on the outside, and the inside (where the mesh lies and grease drains) deburred smooth as well, by the bead-blast and the electropolish; proposed acceptance: burr height 0.05 mm or less on either face (Issue 4).

**Finish order** (lead 9.8): bead-blast, weld, electropolish, passivate.
1. Glass-bead blast the formed, perforated basket (not steel shot: iron contamination).
2. Weld in the ledge ring (laser-stitched, flat to its sealing face) and the sleeve (below).
3. Electropolish. It smooths the surface so grease releases in the dishwasher (K09 §5.3), and rounds hole edges. It brightens the bead-blasted look: approve the look on a sample.
4. Passivate (ASTM A967, citric).
5. Rinse and dry thoroughly. Electrolyte and acid can hide between the two mesh layers and between the mesh and the cone: rinse with flowing water through the cone and dry warm, or the crevice stains (est.; ask the finisher how they rinse woven-mesh assemblies).

**The flame-trap sleeve and how it is fixed.**
- Two layers of 40 × 40 mesh, 0.18 mm wire, 0.455 mm opening, about 51 % open per layer (calc). Mesh face 28.7 cm² [CAD V4].
- One formed ring: a developed sector of the cone, rolled to the 38° cone and seam-welded. The cone develops into an annular sector of radii about 52.0 and 63.5 mm over about 284° (calc), plus the overlap.
- It lines the inside of the cone and covers the holed band. In CAD V4 it runs from the top bend to 0.37 mm above the dish floor.
- **Fixing: not decided.** Spec 4.1 leaves it to the stamping house's quote; `BOM_and_cost.md` costs tack welds at the solid margins above and below the holes, before electropolishing ($0.54 a sleeve at 1k with the mesh and forming). The margins are about 1 to 1.6 mm wide along the slope.
- **Recommended (Issue 1):** a continuous laser seam along both edges instead of tacks. A closed seam fuses the cut edge, so there is no loose wire end and no open edge through which grease can wick into the mesh or creep between the mesh and the sheet. Quote both.
- Capture or fuse every cut edge: no free wire end anywhere a hand or food can reach (a lab checks edges with a sharp-edge tester, K11 audit).
- Prototype note: the web-confirmed cloth (RA-31) has 0.25 mm wire and a 0.38 mm opening [WEB P04], not 0.455 mm.

**Hooks and the ledge seal.** The cap skirt (r 72.0 to 73.2) sits inside the top of the basket drum (inside r 73.65), and the G5 bead on the skirt (r 73.21 to 73.62) closes that gap. The frame (r 72.0 to 73.0) sits 0.65 mm inside the drum, and its lower outer edge rests on the ledge ring. So the hooks at the top and the ledge at the bottom clamp the frame between them: the hook position fixes the preload on the ledge. CAD V4 does not draw the hooks (Issue 9). Two layouts to quote:
- three small clips moulded under the cap lip that grip the basket's rolled rim, with one key so that turning the basket turns the cartridge; or
- three inward dimples in the drum wall that snap over a moulded lip on the skirt above the G5 bead, with key notches as before.

The snap-on and pull-off forces, and the ledge contact (proposed: a 0.1 mm feeler does not enter between frame and ledge anywhere), are set at the pilot. U1 checks the unhooking with greasy fingers.

**Cost.** Line 6 $3.88 / $3.29 / $3.06 and line 7 (sleeve) $0.54 / $0.42 / $0.38 at 1k / 5k / 10k (`BOM_and_cost.md`, unverified build-up); hard tooling $9,500 (draw, restrike and trim-curl-hook dies, rotary laser fixture, ledge weld fixture) and $1,000 (sleeve fixture). A control build of the D3 basket is not in the baseline plan (lead 12.3 item 15); it remains an option at about $45.

### 2.2 The cartridge

**What it is, in plain words.** The replaceable filter. A flat, round, pleated filter disc (folded glass-fibre paper between two thin plastic scrims) potted into a plastic ring, under an orange cap whose central tube (the **chimney**) holds a block of carbon honeycomb. Air goes up through it. You never wash it; you change it about every 30 cooks [pending D4 model].

How to read this table: one row per piece of the cartridge, with its size as built and the point to watch.

| Piece | Size as built [CAD V4] | Point to watch |
|---|---|---|
| Frame (8b) | Ø146 (r 72.0 to 73.0), z −21 to −31, PP-GF30; a 1.0 mm bottom flange from r 66 carries the pleat ends; two comb ribs (1.4 mm wide, 1.0 mm deep) run across the pleats under the pack at ±30 mm; 6.9 g | The comb ribs are the lowest point of the cartridge, 3.65 mm above the flange top. Combs on the dirty face only (Issue 10). Flame-retardant or metal: open (lead 9.8) |
| Pleat pack (8c) | Straight parallel pleats, field Ø138 (r 69), 10 mm deep (z −21 to −31), 2.5 mm pitch, about 55 pleats, mouths about 1.4 mm; about 0.108 m² of media (CAD 1,082 cm²); the 1-D model takes 0.102 m² net after a 1.5 mm potting band and the comb teeth (range 0.093 to 0.107 m², `v2_fix.md`); 18.0 g | Media velocity at Medium about 3.9 cm/s on the net area (room-air basis), 5.0 cm/s on the hot gas (`v2_fix.md`). Up-flow: the dirty face is the underside. The simulated face flow is 0.71 to 1.42 times the mean, highest at the centre; the 15 % uniformity criterion is withdrawn and test F3 inspects the loading pattern (lead 12.3 item 9) |
| Potting (8d, seal G9) | A 0.9 mm ring between the pleat field and the frame wall, full 10 mm depth; also joins the frame to the cap skirt; 3.9 g | The factory dirty-to-clean seal. Straight pleats cut round meet the circle at every angle: every cut pleat end must be sealed (Issue 14). A 0.9 mm gap is narrow for dispensing: ask the filter maker for its minimum gap and a low-viscosity grade that wets every pleat end (Issue 13) |
| Cap (8a) | One moulding with the chimney. Top: a cone from (r 42, z −13.5) to (r 74, z −17.9), raised to z −12.7 inside r 40, wall 1.2 mm; it is the air-wash slot floor. The nut's six posts land on it at r 58. Skirt r 72.0 to 73.2 down to z −21, G5 bead outside. **Nozzle lip** at r 76: lip crest at z −16.54 (r 75.5), 2.0 mm below the glass. **12 ribs**, 1.0 mm wide, r 72.5 to 76, 2.04 mm tall at the lip, touching the glass; net nozzle 9.25 cm², about 4.3 m/s at Medium. Flared chimney mouth underneath: 15.0 cm² at r 33. Cap 21.4 g | The ribs set the nozzle, so glass tolerance does not change it (lead 10.2 item 4). See "Ribs and glass" below and Issue 5 |
| Chimney | r 33.5 to 35.0 (Ø70.0 against the Ø70.4 well bore), z −13.75 to +8.25; three bayonet ears (r 36, 8° wide) into L-slots in the well (20° turn, 1.5 mm ramp); G4 lip at z +1 to +2 with 0.4 mm interference; magnet in the rim; 7.9 g | Draft and moulding tolerance on two glass-filled parts can use the 0.4 mm clearance (Issue 20) |
| Carbon plug (8e) | Ø66 × 22 mm, 200 cpsi, z −13.75 to +8.25 (raised 1.75 mm to open the clean-plenum entry to 15.0 cm²); face 34.2 cm²; 26.0 g | Only 1.25 mm below the fan guard, against 3 mm asked (lead 12.2 item 9). Water-resistant grade; perimeter sealed to the chimney with the potting silicone; no loose fines |
| Seals G4, G5 (8f) | LSR, not TPE (lead 9.8) | LSR does not bond to PP and LSR moulds run hot: two-shot or separate rings is open (Issue 8) |
| Magnet (8g) | N42SH, mechanically captured in the chimney rim, 2 to 4 mm from the Hall switch on the deck board | No glue-only magnets (K11 §12.8) |

**Ribs and glass over many insertions.** The cartridge comes out at every cook, because the basket goes in the dishwasher. One cartridge is therefore fitted about 30 times [pending D4 model], and the glass sees one fitting per cook for the life of the lid: roughly 470 fittings over three years at three cooks a week (est.). What happens at each fitting:
- The pair is pushed up until the chimney's ears enter the L-slots, then turned 20°. The ramp in each L-slot lifts the cap by 1.5 mm during the turn, onto the nut's posts, so the ribs reach the glass only near the end of the turn. How far they then slide on the glass depends on where the ramp ends and the detent begins, which is not drawn yet.
- **Where they touch.** The 12 ribs are 30° apart and the three ears are 120° apart, so the ribs land on the same 12 spots of the glass every time. Those spots are at r 72.5 to 76 on the inner face, outside the 20 mm frit band (which ends at r 66): visible from above, beyond the drum.
- **What they do to each other.** PP-GF30 is far softer than glass, so the ribs wear, not the glass, as long as the contact is clean. As the rib tips wear, the glass fibres in them are exposed; glass fibre is about as hard as the soda-lime glass, and grit caught between rib and glass (salt, sugar, burnt food, dust) is harder still. The likely result over hundreds of fittings is 12 short, faint scuff arcs on the inner glass and a light plastic smear that the dishwasher removes (est.; not measured). A scuff in the compressed surface layer of tempered glass is cosmetic; a deep scratch is a possible starting point for a crack under thermal shock.
- **The ribs renew with every cartridge**, so rib wear never adds up beyond about 30 fittings. At that count the loss of rib height is expected to be far smaller than the 2.0 mm gap (est.).
- **What the design should do** (proposed, for the filter maker and CAD):
  - keep the ribs' slide on the glass to the last 3 to 5° of the turn, on the flat part of the ramp: 4 to 7 mm of arc, against 26 mm for the full 20° (calc);
  - round the rib tips (about R0.3 to 0.5) and keep a resin-rich skin there (gate and fibre orientation along the rib);
  - test 500 fittings on a glass sample with a pinch of table salt on the contact ring, and look for marks visible at arm's length (proposed addition to S4).
- **Two stops for one part** (Issue 5). The posts at r 58 set the cap's height; the ribs at r 76 also touch the glass. With glass waviness of 0.5 to 1 mm near a large hole (K12), the ribs will either press on the glass, loading the bayonet, the cap and the glass, or stand off and widen the nozzle. CAD and the filter maker must say which one sets the cap and how the other takes up the glass tolerance; the glass RFQ (6.1) asks for the waviness at r 76.

**The ledge seal.** The frame's lower outer edge (r 73.0, z −31.0) sits on the ledge ring (sealing face z −31.05): PP-GF30 on steel, a line contact with no rubber. It and the G5 bead are two barriers in series on one leak path: dome air that slips past the basket's rolled rim and the G5 bead, and then under the frame's edge, enters the dirty plenum without passing the perforated cone and the mesh. It still passes the filter. So a leak here bypasses the flame trap, not the filtration (spec 2.1). Requirements (proposed): ledge flatness and the frame's bottom-edge flatness ±0.1 mm, no flash on the frame's bottom edge, the hooks holding the frame on the ledge. Checked at ST9 by eye and feeler (4.4). The seal has no ID in the spec's seal schedule yet (Issue 26). If the steel-on-plastic contact leaks on samples, a thin LSR bead on the frame's bottom edge, moulded in the same shot as G4 and G5, is the option.

**Cost.** BOM line 8: $2.95 / $2.32 / $2.09 at 1k / 5k / 10k from the filter maker ($2.80 of elements at 1k, of which assembly and test with the rib-height and frame-edge gauges $0.50; unverified build-up, `BOM_and_cost.md` section 8). Tooling: cap, chimney and frame family with the 12 nozzle ribs $8,000; two-shot seal over-mould $3,000; honeycomb die $2,000; round-cut, comb-loading and potting fixtures $2,000.

### 2.3 The drum of the power puck

**What it is, in plain words.** The Ø123 × 27 mm body of the power puck, which holds the fan. It is two mouldings: the **lower drum** (the floor the fan sits over, the skirt down to the bottom edge, the bellmouth that feeds the fan, and the lower lip of the outlet seam) and the **cap band** (the top skin with its rounded edge, the seam's upper wall, the motor mount and four thin struts that bridge the seam). The fresh air enters under its bottom edge; the clean air leaves through the seam near its top.

**The seam** [CAD V4; lead 12.1 item 1, 12.2 item 9]. On the drum face from z +18.45 to +23.0 (4.55 mm); a passage 6.5 mm long, inclined **30° upward**, 3.72 mm wide measured square to the flow; **13.48 cm² net** of four struts (allowed 13.0 to 14.0 cm²). The struts are 1.2 mm wide at 23 / 107 / 197 / 289° (unevenly spaced, against tonal noise), recessed 2 mm from the face and leaning 30° with the swirl.

**The seam angle and its tolerance: 30°, −3° / +3°.** In the exterior simulation the outside air can settle into an "escaped" pattern (the warm jet rises away) or a "captured" pattern (it curls down and the inlet swallows about 82 % of it). At 30° the captured pattern did not survive in any case run; 25° fell back once at switch-on, 15° stayed captured. So the low side of the tolerance is the one that matters. What sets the angle in production:
- the mould geometry, which is exact;
- warp of the lower drum's free top edge: the lip is the rim of a Ø123 glass-filled cup, whose fibres lie round the rim; glass-filled resins shrink less along the flow than across it (0.2 to 0.3 % against 0.5 to 0.8 % for glass-filled PPS, K09 §4; glass-filled PBT is similar in kind [recalled]), so the lip shelf can tilt;
- how the cap band seats on the lower drum, which sets the passage width (3.72 mm) and with it the net area.

What to specify (proposed): a hard axial stop between the two mouldings, so that the passage width holds ±0.15 mm (about ±4 % of the area), and ribs or the deck ring to keep the lip edge round and flat. Measure the angle and width at eight positions on first articles (profile projector or a CT scan), and the net area against 13.0 to 14.0 cm². The moulder is asked what it can hold (6.5).

**The sharp lower lip** (lead 12.1 item 1). A 1.5 mm wall normal to the passage, **outer edge radius 0.2 mm or less**, no chamfer or round on the drum face below the seam (CAD V4 draws radius 0). The solid material at the edge is a 60° wedge: the passage floor rises outward at 30° and the drum face below it is vertical. A sharp edge makes the jet leave cleanly instead of bending down round a rounded lip.
- **Moulding.** Put the lip edge on the parting line between the two mould halves, where an edge comes out sharp with no machined radius (`BOM_and_cost.md` 4.1); no slide is needed if the drum face carries about 1° of draft for its texture. The risks are flash and fill:
  - flash on the parting line is a burr on the lip: proposed limit 0.05 mm;
  - glass fibre wears the shut-off edge, so the flash grows over the tool's life: make the lip shut-off a hardened, replaceable insert and inspect it at set shot counts;
  - the lip fills last if the gate is far from it: vent it, or it fills rounded or burnt.
- **Handling.** The edge stands proud on the face of the drum, 18 mm above the counter when the puck stands on its hooks. A knock from a pan handle or a utensil, or a drop on its side (S4 drops it three times from 0.9 m), can chip it. Glass-filled PBT is brittle at a sharp edge.
- **What a chip means.** Cosmetically, the graphite colour is moulded in, so a chip shows less than on a painted part (lead 12.3 item 11). For the airflow, a local chip rounds the lip over a few millimetres of the circumference. The axisymmetric simulation cannot show the effect of a local defect; it is probably small (est.). Wear that rounds the whole lip could matter more. Inspect the lip after the S4 drops and repeat A7 on a dropped puck (proposed).
- **Touch.** A sharp plastic edge at the face: ask the test lab's design review whether it passes their sharp-edge check (section 7 row 2). Wipe along the seam, not across it (3.5).

**The strut ends** (lead 12.3 item 10). The end faces of the four struts are drawn in the mould-pull direction (vertical), so the cap band needs no lifters. The blade the air meets is unchanged (1.2 mm). The lifter cost stays in the cost model as an allowance (part of the $9,000 cap-band tool, about $2k for four lifters) until a moulder confirms. With the fine texture of the next paragraph the vertical end faces need about 1° of draft (K14 §3.4 rule); ask the moulder.

**Colour and texture** (lead 12.3 item 11). "Matte black" in lead 12.1 means dark and not glossy. Baseline: the graphite body colour moulded in, with a fine matte texture on the passage walls and the struts; no paint. The masked spray ($0.15 a lid at 1k) and the $500 masking fixtures stay in the cost model as an allowance in case a light body colour is ever chosen. CAD V4 still models 0.1 mm "liners" in the passage (counted in the net area) and spec 4.1 row 10 still says "two-shot, liners as a matte-black second shot": under 12.3 item 11 no second shot is needed (Issue 6). The outer drum face keeps VDI 24 to 27; the passage gets a finer texture (proposed VDI 18 to 21), which changes the wall roughness of the passage negligibly (est.).

**Materials, mass and cost.** Lower drum PBT-GF30 V-0 non-PFAS (PPS-GF40 if A3 or S2 require it), 3 bayonet hooks in black PPS; 38 g; $1.01 at 1k; tool $9,500 (bridge $4,000). Cap band PBT-GF20 V-0 non-PFAS; 31 g; $1.13 at 1k; tool $9,000 (bridge $4,500) plus $500 masking fixtures (allowance). Graphite colour with carbon black: PAH ≤ 1 mg/kg on these skin-contact parts (1.3).

### 2.4 The deck board and the flex

**What they are, in plain words.** The electronics that make heat while the fan runs (the converter that raises the battery voltage to 5 V for the fan, and the motor driver) moved out of the grip head into the drum, onto a small circuit board on the fan deck: the **deck board**. The exhaust air cools it. A flexible printed circuit (the **flex**) runs down the neck from the head board to the deck board and carries the battery current (up to 2.6 A). The **battery-rail switch** at the head end of the flex is the fan's supply switch: with it off, the flex and the deck board carry no supply at all (lead 12.1 item 5 (a), accepted).

**Deck board (part 19)** (`docs/electronics.md` B1, B2.4, B2.5, B6):
- **Carries:** the TPS61022 5 V boost with its 1 µH inductor and capacitors, the motor driver (DRV10964 class), the 20 mΩ shunt and current-sense amplifier, the micropower Hall switch for the cartridge magnet, the exhaust-NTC pads, and tabs to the 170 °C thermostat on the guard ring.
- **Environment:** exhaust air at about 72 °C at Medium and 80 °C at Low while running (1-D model, `v2_fix.md`; B6 assumed up to about 75 °C), plus its own heat: about 0.46 W at Medium, 1.1 W at High, 1.5 W at the 8 W limit (est., B7, on the D3 power budget; the 1-D model now puts the fan at 2.77 W at Medium against 2.50 W in D3). With the fan off it soaks unpowered to the 120 °C hot-side rating. **A hot-lid wake can start it while the deck is still at 100 to 110 °C.**
- **So every part must run at 125 °C ambient and survive 120 °C unpowered** (lead 12.1 item 5 (c)): inductor rated 150 °C (AEC-Q200) or at least 125 °C; X7S or X8R capacitors; a -Q1 current-sense amplifier; a Hall switch rated for 125 °C. **None is confirmed:** the TPS61022 has no known automotive grade, and the prototype's Hall family is an 85 °C part in some variants. If no micropower Hall switch is rated for 125 °C, it is powered from an MCU pin and sampled (`electronics.md` Issue 35; spec Issue 40).
- **Board and coating:** high-Tg FR-4 (Tg 170 °C or more), 2 layers, ENIG finish, SAC305 solder; **silicone conformal coat rated 150 °C or more, not acrylic**, and not fluorinated (1.4 rule 1).
- **Sealing:** the drum is not a sealed enclosure (the exhaust flows through it, with a dew point of about 47 °C at Medium [CFD fix], and with the fan off steam can reach the deck, spec 2.3), so the coat is the board's protection against condensate. The neck ends are sealed where the flex passes (G8: a grommet or potting at both ends, with low-emissivity foil), so damp air from the drum does not reach the head.
- **Layout points that touch assembly:** keep the boost and inductor 5 to 10 mm from the exhaust-NTC bead so their heat does not bias the reading; a compact boost hot loop with thermal vias into a ground plane that the exhaust washes.
- Not in CAD V4 (being added outside the mass total, lead 12.3 item 16); about 3 to 5 g (est.). In BOM line 16 ($7.58 at 1k for both boards, including the deck board +$0.55, the 125 °C grades +$0.33, soft start and fold-back +$0.05).

**Flex (part 17)** (`docs/electronics.md` B6):
- **Conductors:** the switched battery rail (VBAT_SW) and its ground return at **3.0 mm wide in 1 oz copper (or 1.5 mm in 2 oz)** for up to 2.6 A; FAN_EN, Hall supply and output, exhaust NTC, driver PWM, speed (FG) and fan current at 0.2 to 0.3 mm; signal ground 0.5 mm. Loop resistance about 23 mΩ: 0.15 W at 2.6 A, 11 mW at Medium (est.).
- **Material:** adhesiveless polyimide (the deck end sits in exhaust at 72 to 80 °C and soaks at 120 °C), stiffeners at both ends.
- **Static bend only:** the puck, neck and head come off as one unit, so the flex never flexes in use. Bend radius at least 10 × its thickness; the wide power traces stiffen it: check the bend in the neck in CAD.
- **Terminations: soldered.** A ZIF connector is rated well under 1 A and cannot carry the power pair. The flex is soldered at the deck end; at the head end it is soldered too in the costed route (`BOM_and_cost.md` line 17, $1.25 at 1k), or a connector with two 3 A contacts per power net is used (+$0.15). Settle with the head CAD.
- **The solder joints** (proposed, for the electronics assembler): hot-bar (pulse-heat) soldering of the flex onto pads on each board, with the stiffener and a strain relief beside the joint. Because the deck-end joint cycles from room temperature to the exhaust temperature (72 to 80 °C) at every cook and to 120 °C in a soak, ask for a thermal-cycling qualification of the joint (proposed: −20 to 125 °C, 500 cycles) and 100 % inspection.
- **If a conductor breaks, the fan stops safely** (`electronics.md` B4): FAN_EN open, and the deck board's pull-downs hold the boost and driver off; Hall output open, and the interlock reads "no cartridge"; VBAT_SW or ground open, and the boost has no input and the MCU sees a stall. A short of VBAT_SW to ground with the switch on is caught by the pack protection (5 A or more) and the 5 A fuse.

**Battery-rail switch (on the head board, part 16).** A P-MOSFET of 10 mΩ or less at −2.5 V gate drive, 20 V or more, 6 A or more continuous, with soft start: the rail rises over about 1 ms, so the inrush into the deck board's capacitors does not trip the pack protection (`electronics.md` B2.4; tested at the end of line, 4.5).

### 2.5 Rim, trim band, glass and gaskets

**Rim (part 2).**
- **One seat plane.** All four seats (r 128 / 139 / 149 / 158 for 10 / 11 / 12 / 12.5 in pans) lie at z −73, so the lid stands 133 mm above the rim of every pan (lead 10.2 item 1, 11.1). To reach the plane, **the 10 in seal fin is extended about 7 mm**: outer face r 131, about 13 mm tall, tapered from 2.4 mm at the root to 1.2 mm at the foot, so that it is not floppy. Rim mass 108 g.
- **Material: platinum-cure silicone, 55 Shore A, heat-stabilised (≥ 250 °C intermittent), post-cured.** Lead 9.8 asks for seals in liquid silicone rubber, not TPE. The rim is the lid's largest seal, so D4 reads the ruling as covering it and asks for an LSR grade. `BOM_and_cost.md` costs the rim as compression moulding (a high-consistency silicone, HCR) with a $3,500 tool; an LSR injection tool for a ring this size is recalled at $15k to 40k [recalled K10, LOW], which the cost model does not carry. Both are platinum silicone; the ruling's target is TPE. The RFQ quotes both and the lead decides (Issue 15).
- **What the longer fin means.**
  - In a compression mould the fin tip fills last, where trapped air leaves voids: vent it off the contact line.
  - The fin hangs under the glass, closed at the top, so it is a water trap in the dishwasher: the dome must stand on its edge in the rack so that the fin drains (3.2).
  - A 13 mm fin can fold when the lid is pushed onto a 10 in pan off-centre, or set down on a counter; U1 checks it on real 10 in pans.
- **Rim temperature:** the silicone reaches about 154 °C where it sits on the 180 °C pan wall of the model [CFD fix]; 150 to 250 °C is possible on gas (est.). Thin on gas: A3 logs it.

**Trim band (part 2a)** (lead 12.3 item 6).
- **As built:** a flat 304 ring 0.3 × 5 mm at r 157.4 to 162.4, about 12 g, lying on the rim's 1.1 mm brim and ending where the R2 bullnose begins. How it is made: a 5 mm ring is rolled edgewise from strip, butt-welded, flattened and brushed (`BOM_and_cost.md` line 2a, $0.90 at 1k, tools $2,500). Rolling a 5 mm strip edgewise to r 160 strains its edges by about ±1.6 % (calc), easy for 304, but a thin strip rolled on its edge wants to dish, hence the flattening step; ask for its flatness.
- **How it is held** (lead 9.8): a rolled edge over a moulded bead, no adhesive. **CAD V4 draws neither the rolled edge nor the bead.** Proposed: the outer edge curled down over a bead moulded at the bullnose, and the inner edge (a 0.3 mm cutting edge next to the brim) tucked under a thin silicone lip. A 2 to 3 mm curl adds about 5 to 7 g of steel (2.4 g per millimetre of strip at r 160, calc) and widens the band's blank (Issue 7).
- **Hot and cold:** the silicone grows far more than the steel when hot (about 2.5 % more per 100 K, calc from K09 §6), and takes a compression set at 200 °C. Hot, the bead is squeezed in the curl; cold after ageing, it can shrink away and the band works loose or rattles. Specify a cold interference of the bead in the curl (proposed 0.2 to 0.3 mm) and test the hold after heat ageing at 200 °C (S4).
- **Heat:** the band lies right over the 12.5 in seat (r 158), so on a 12.5 in pan it runs close to the pan-rim temperature (1.2). It is hot metal: never a grip.
- **Water:** an open curl traps dishwater and can tea-stain. The bead should fill the curl; check after 300 dishwasher cycles (S4).

**Glass (part 1)** (lead 8.2, 12.3 item 7).
- Ø280, spherical R 172 (edge 66 mm below the hole edge; a stock high-dome form with 62 to 68 mm rise is acceptable if the food room holds), Ø92 hole, tempered soda-lime. Frit: 20 mm band at the hole (r 46 to 66) and 8 mm at the edge, outer face only.
- **3.0 mm is the baseline; 3.2 mm is accepted if it is the glass maker's stock thickness** (lead 12.3 item 7): about 1,115 g, inside the 1,120 g limit and over the 1,100 g target. That figure is CAD V4's 1,079 g plus 36 g of glass. CAD does not yet carry the deck board and the thicker gaskets (about 1,090 g as built, lead 12.3 item 16), nor the trim band's curl. So 3.2 mm glass on the lid as built comes to about 1,126 g (1,090 g plus 36 g), and about 1,131 to 1,133 g with the band's curl (est.): over the 1,120 g limit (Issue 3).
- New contact: the cap's 12 ribs touch the inner face at r 72.5 to 76 (2.2). No coating or print may be there, and the RFQ asks for the waviness at that radius.

**Gaskets G1, G2 (part 5)** (lead 9.8; tracked open item).
- **Specified: LSR, platinum-cure, 50A, 1.5 to 2 mm thick, conical to the 15.5 to 19° glass slope at r 46 to 56, compressed about 25 %, to take the glass waviness.** CAD V4 still draws 1.2 mm (lead 12.3 item 16).
- At about 25 % compression a 1.5 to 2 mm gasket squeezes 0.38 to 0.5 mm; a ±0.2 mm glass tolerance moves that between about 18 % and 32 % (calc). The thicker gaskets add 2 to 6 g (spec 4.2).
- The nut's hard stop sets the squeeze, so the gasket thickness and the stop must be drawn together. The clamp must hold the hub at 3 N·m or more against twisting on the glass (lead 9.8; S4 after heat ageing and greasing).
- Closed by: the glass makers' waviness answer (6.1), gasket samples, and S4 slip and leak tests on clamped, fritted glass samples.

---

## 3. Cleaning and care, from the user's side

These are the care rules for the manual, written as the user would do them. In plain words, the lid comes apart into **three groups**, without tools:
1. **The power puck is wiped.** It holds the fan, the battery and the electronics.
2. **The cartridge is replaced**, never washed.
3. **The lid (the dome assembly) and the steel basket go in the dishwasher.**

### 3.1 What comes apart, and how

The basket hooks onto the cartridge's orange cap, and the cartridge carries the bayonet, so the two come out of the dome together and go back together. How to read this table: one row per piece, with its mass (CAD V4), how it comes off, how it goes back and how it is cleaned.

| Piece | Mass (g) | How it comes off | How it goes back | How it is cleaned |
|---|---|---|---|---|
| **Power puck** (drum, neck and grip head, one unit) | 205 | Push the grip head down about 2 mm, **turn 30°**, lift. One motion | Dot on the drum to dot on the glass; push down and turn 30° to the click | Wipe only (IPX4: splashes only) |
| **Basket with the cartridge on it** | 150 (66 + 84) | Turn the dome over like a bowl. Push the basket in a little, **turn it about 20°** and lift the pair out. One motion | Push the pair into the hub until the chimney enters the well; turn about 20° to the click. The 12 small ribs on the cap touch the glass when it clicks home: that is normal | — |
| **Cartridge** | 84 | Hold it by its orange chimney and pull the basket down off the cap (unhook) | Hook the basket onto the cap (line up the marks; proposed) | Never washed. Replaced |
| **Basket** | 66 | Free once unhooked | — | Dishwasher, top rack, rim down |
| **Dome assembly** (glass, rim, trim band, hub, nut, gaskets) | 725 | Stays together for life. Never unscrew the nut | — | Dishwasher, bottom rack, on its edge |

**Count, per cook.** How to read this table: the hand actions in order, taking apart on the left and putting back on the right.

| Taking it apart | Putting it back |
|---|---|
| 1. Puck off | 1. Hook the basket onto the cartridge cap |
| 2. Basket and cartridge out of the dome | 2. Push the pair into the hub and turn to the click |
| 3. Unhook the basket from the cartridge | 3. Puck on |

Three actions apart and three back, plus turning the dome over and back. Both removals are checked in CAD V4: zero interference along the path, and the bayonets hold without the turn. The unhook must work with greasy fingers and without touching the cartridge's underside, which is its dirty face. The hook force is set at the pilot and checked in U1.

### 3.2 After every cook

About 2 to 3 minutes of handling, plus the dishwasher (est.).

0. **Wait until the ring is dark, then until the parts are cool.** After "off" on a hot lid the fan runs on at Low (one segment breathing slowly) until the exhaust has cooled, for 15 minutes at most (spec 5.3.4). So after a long sear the glass, basket and cartridge can still be hot when the ring goes dark.
   **SAFETY:**
   - The glass can be about 100 °C [pending D4 model] over a searing pan; the fix-study comparison run gives 83 °C at its hottest at Medium with 25 °C make-up air [CFD fix] [pending D4 model].
   - The drip dish reaches about 93 °C at its hottest in the same run [pending D4 model].
   - The rim and its steel trim band sit on the hot pan rim (up to about 230 °C on gas, est.).
   - The outlet jet is up to about 61 °C a few centimetres from the drum at Medium (67 °C at Low) [CFD fix, exterior].
   - Lift the lid by the grip head only, and carry it level: liquid grease in the drip dish runs out through the cone at a tilt of a degree or two (3.3).
   - Set it rim-down on a heat-proof surface (a trivet or heat-proof mat), not on bare wood or laminate.
   - Touch the glass, rim, trim band, basket and cartridge only when they are cool to the touch.
1. **Puck off.** Push, turn 30°, lift. Stand it on its three hooks. Wipe it with a damp cloth and a drop of dish soap, then dry it. If it needs charging, plug it in once it is dry, away from the hob. If the battery is still warm it waits: one white segment breathes slowly, and charging starts by itself when it has cooled (lead 12.1 item 6).
2. **Basket and cartridge out.** Turn the dome over. Push the basket in a little, turn it about 20° and lift the pair out. Keep them level: the drip dish holds liquid grease.
3. **Unhook the basket.** Do this over the sink or a plate: the underside of the filter is where grease collects (lead 9.2). Hold the cartridge by its orange chimney and pull the basket down off the cap. Set the cartridge down the way it sits in the lid, orange cap up, on a plate or a folded paper towel, away from the sink (Issue 23).
4. **Empty the basket.** Wipe the grease out of the drip dish and out of the corner where the flange meets the basket wall with a paper towel, into the bin. Never pour fat down the sink: it blocks the drain.
5. **Dishwasher.**
   - Dome on the bottom rack, standing on its edge like a large plate (so that water drains out of the 10 in seal fin and the trim band's curl), or convex side up. Never bowl-up: it fills with water.
   - Basket rim-down on the top rack. The water then runs out of the open cup, and the spray reaches the mesh from inside.
   - Normal programme and detergent.
   - The dome is 332 mm across [CAD V4]. Check that it fits your rack (spec Issue 15).
6. **Hand-washing instead.** Hot soapy water and a non-scratch sponge; for the cone and its mesh, see 3.4. No steel wool on the basket or the trim band: it leaves iron particles that rust on stainless. No chlorine bleach on the basket: it pits stainless steel [recalled]. The spec does not mention hand-washing yet; confirm this wording.
7. **Let the basket and the hub well dry** before you refit the cartridge. Shake the dome once, rim down, to empty water from the seal fin and from under the trim band's edge (Issue 7). Water on the cartridge raises its resistance and wets the carbon (K06 A4).
8. **Put it back together.**
   - Hook the basket onto the cartridge's orange cap.
   - Push the pair into the hub until the chimney enters the well, then turn about 20° to the click.
   - Puck on, dot to dot. Push and turn 30°.
   - One white sweep across the ring means "cartridge detected".

### 3.3 The drip dish, the flange, and where grease and condensate go

**In plain words.** Grease that the filter catches drips onto the basket's flange and drip dish; you wipe it out and wash the basket after every cook. Clean water that condenses on the glass, or in the fresh-air path, can run back into the pan, as under any glass lid.

- **On the glass.** Condensate runs outward along the inside of the glass to the rim and back into the pan; the hole edge is the high point. On a 10 in pan it runs down the inside of the rim's seal fin. In the simulation the glass stays well above the dew point of the air next to it once warm (19.5 K in the coupled runs with the warm make-up air, `v2_fix.md`), so this happens mainly in the first minute or two of a cold start.
- **On the fresh-air side.** Drips in the hub's fresh-air annulus (a humid start, or gas) fall onto the cap's cone, the dry side, and run out to the nozzle lip at r 76. The lip overhangs the basket's rolled rim (r 75.4), so they fall past the basket into the pan. This is clean condensate and it is accepted (lead 12.3 item 8; spec Issue 45).
- **In the basket.** Droplets caught at the cone and its mesh drain onto the dish. Grease that the filter catches collects on its underside and drips onto the flange (outer part of the filter) and onto the dish (middle part). The flange drains outward into the corner against the basket wall, away from the cone; the dish holds what falls on it.
- **With the fan off.** Condensate in the honeycomb and chimney runs down onto the clean (top) face of the filter, passes through it and drips onto the flange and the dish (spec Issue 21). S2 checks that a filter wetted this way recovers once dry.
- **The puck.** Nothing drains from it: it sees only filtered air.

**The claim, restated** (lead 12.3 item 8): **nothing that has passed through the filter pack or collected in the basket drips into the pan.** With the fan off, clean condensate from the glass and from the air-wash slot can run down and drip into the pan, as with any glass lid.

**When the claim holds** (est., from the CAD geometry; Issue 2). It holds with the lid seated, or lifted and carried level. It does not hold when the lid is tilted over the pan while the basket holds liquid grease. How to read this table: how much liquid grease each catch holds before it spills toward the cone, at each tilt of the lid.

| Tilt of the lid (degrees) | Drip dish: holds before liquid reaches the lowest holes (cm³) | Flange corner trough (cm³) |
|---|---|---|
| 0 (level) | about 6 (about 2 before it touches the mesh's lower edge, Issue 1) | about 5 before it reaches the top of the cone |
| 1 | about 2 | it runs round the ring to the low side and stays in the basket |
| 2 | about 0.8 | as at 1° |
| 3 | about 0.4 | beyond about 2.4°, what sits on the high side runs inward toward the cone |
| 5 | about 0.2 | as at 3° |
| 10 | almost none | as at 3° |

Lifting the lid and tilting its far edge up to stir, as spec 8 says today, therefore pours any liquid grease in the dish out through the low-side holes of the cone, down the outside of the cone and into the pan (Issue 23). How much grease collects per cook is not known yet: A4 weighs the dish, flange and cartridge after an 8-minute sear, and F3 after each of 25 cooks. Until the lead rules, the manual says:
- to stir or flip, lift the lid straight up and set it aside rim-down on a heat-proof surface, instead of tilting it over the pan;
- empty and wash the basket after every cook;
- when frying in oil, never let liquid run off a lifted lid into the hot oil (K11 §12.6).

### 3.4 Cleaning the perforated cone and the mesh sleeve

- **What the dishwasher reaches.** With the basket off the cartridge and rim-down on the top rack, the lower spray arm hits the inside of the cone (the mesh side) and the upper arm the outside of the cone and the dish. Bead-blasted, electropolished 304 releases grease well (K09 §5.3).
- **What it may not clear.** Grease that has crept between the two mesh layers or between the mesh and the perforated sheet, and oil that has baked to a varnish over many cooks. It shows as dark, filled patches when you hold the basket up to a light and look through the cone.
- **By hand, when you see dark patches** (or every few weeks):
  1. soak the basket for 30 minutes in hot water with dishwasher detergent;
  2. brush the mesh from the inside, along the cone, with a soft nylon brush;
  3. rinse hard from the outside, through the holes;
  4. then the dishwasher.

  Never a wire brush or steel wool: they tear the 0.18 mm wire and leave iron. No chlorine bleach.
- **Honest statement.** A fixed two-layer mesh behind a perforated sheet is a crevice. Whether it stays open over 300 dishwasher cycles and many greasy cooks is not known; **it is the part of the lid most likely to stay dirty.** The clean mesh already takes about 9 Pa of the fan's 125 Pa at Medium (1-D model, `v2_fix.md`); grease that closes part of it raises that sharply and starves the air flow. A dish that holds more than about 2 cm³ of liquid grease also wets the mesh's lower edge, and oil climbs the mesh (2.1). Not measured yet: F3 (25 bacon cooks) and S4 (300 dishwasher cycles) should weigh the basket and measure the cone's pressure drop before and after washing (proposed). Issue 1 proposes the changes.

### 3.5 Weekly (or every 5 to 7 cooks)

About 5 minutes.

- **Puck outside.** Wipe the fresh-air gap at the foot of the drum, the outlet seam and its struts with a soft brush and a damp cloth. **Wipe along the seam, not across it:** its lower lip is a knife edge that a cloth can catch and a hard tool can chip (2.3). Never poke anything into the seam.
- **Light ring and button.** Damp cloth only. No alcohol or degreaser sprays: a polycarbonate light guide can craze (the light-guide material is still open).
- **Rim.** Look along the glass edge, under the trim band's edge and inside the 10 in seal fin for trapped water or grease (K09 §6). Dry them with a cloth. The band must sit flat with its edge closed all round; a loose or lifted band goes back to support.
- **Glass.** Look at the hole edge and the outer edge for chips or cracks. **SAFETY:** any chip or crack means stop using the lid (K11 §12.6 item 7). Faint marks in a ring just outside the dark band round the hole, on the inside of the glass, are where the cap's ribs touch (2.2): expected. A scratch you can catch with a fingernail there goes to support (proposed).
- **Basket.** Hold it to the light: the mesh evenly open, not torn or pushed in; the ledge ring inside the wall flat and attached; the hooks not bent; no rust spots.
- **Cartridge underside.** If it is wet with grease and dripping, change it early (proposed; F3 will show what a used one looks like).
- **USB-C port.** Dry and clean.

### 3.6 What is replaced, and when

How to read this table: one row per wear or service part, with when it is changed, how you know, and who does it.

| Part | When | How you know | Who | Notes |
|---|---|---|---|---|
| Cartridge | About every 30 cooks [pending D4 model] (estimate 19 to 37 cooks for the filter, 18 to 36 for the carbon [pending D4 model]) | The ring pulses amber three times at switch-on, then shows the speed in white | User, 3.7 | $9.99 each, $24.99 for three (lead D8; unchanged by lead 12.3 item 14). Life is an estimate until test F3 |
| Seals G4 and G5 | With every cartridge | — | Automatic: they come on the cartridge | LSR (lead 9.8) |
| Gaskets G1 and G2 | Not routine; only if cracked or leaking | Visual | Service only: needs the clamp nut removed | Spare part |
| Rim with trim band | Not routine; if it cracks, hardens, no longer seals, or the band works loose | Visual; fit on the pan | Service only (the dome assembly is permanent) | A wear part on gas (K09, K10); Issue 25 |
| Basket | Not routine; if the mesh is torn or stays clogged after cleaning, the ledge ring is loose, a hook is bent or the basket is dented | Visual; the light test (3.4) | Spare part | |
| Cell pack | When the runtime per charge becomes too short (cell ageing) | The red low-battery blink comes early | User, through the service top cap (one screw under the button [CAD V4]; the access route is still open, spec Issue 12) | EU: spare packs for at least 5 years after the last sale (K11 §5.3). **SAFETY:** fit only the PanHalo pack. Never fit a dented, swollen or wet pack. Take the old pack to a battery drop-off point, never household waste |
| Puck, fan, electronics | Not user-serviceable | Red 2 Hz blink with the fan stopped | Warranty | |

### 3.7 Changing the cartridge, and what the ring tells you

**The signal.** The ring pulses amber three times when you switch on, then shows the speed in white. There are no icons (lead 9.6). The trigger is the filter's resistance: twice the clean media resistance, inferred from fan speed and power at constant flow, with a weighted fan-hour counter as a backup, set at about 30 cook-equivalents [pending D4 model] (spec 5.3.4). By then Medium is at its speed cap and its flow has fallen by about 10 % (spec R1). In the 1-D model the cap is reached at about 1.5 times the clean media resistance: with Medium at 4.0 L/s the cap is 5,053 rpm and Medium delivers 3.60 L/s at "filter due"; with Medium at 3.6 L/s, 4,773 rpm and 3.24 L/s (`v2_fix.md`). Where Medium is set between 3.6 and 4.0 L/s is still the lead's decision (lead 9.3, 11.5).

**The change: 8 steps, 9 hand actions.** The steps are an ordinary clean plus the swap and the reset. How to read this table: one row per step, with the number of hand actions it takes.

| # | Step | Hand actions |
|---|---|---|
| 1 | **Wait until the ring is dark and the cartridge is cool to the touch.** It can be 60 to 85 °C straight after cooking [recalled K14 §5], and the run-on stops after 15 minutes at most. **SAFETY** | 0 |
| 2 | **Puck off:** push, turn 30°, lift | 1 |
| 3 | **Basket and cartridge out:** dome over, push, turn about 20°, lift out | 1 |
| 4 | **Unhook the basket** from the old cartridge, over the sink; wipe out the drip dish | 1 |
| 5 | **Old cartridge into a bag:** the new cartridge's foil pouch or any bag, then household waste. Do not cut it open: it holds glass fibres between scrims. **SAFETY:** never throw it hot into the bin. Oil-soaked filters can self-heat (K11 hazard 16) | 1 |
| 6 | **New cartridge out of its pouch** just before fitting: carbon picks up smells from the air. Wash the basket now if you like | 1 |
| 7 | **Hook the basket onto the new cap; push the pair into the hub and turn to the click** | 2 |
| 8 | **Puck on and reset the counter.** Puck on, dot to dot, push and turn. The ring makes one white sweep (cartridge detected), then one amber segment glows for 10 s. Hold the cap for 5 s inside that window to reset the counter (pattern proposed, spec 5.3.4). Missed the window? Take the puck off and refit it to reopen it | 2 |

**No cartridge fitted:** one amber segment blinks and the fan is locked out in hardware (the Hall switch on the deck board and the magnet in the chimney). The basket cannot be fitted without a cartridge.

### 3.8 Never do this

- **Never immerse the puck, rinse it under the tap or put it in the dishwasher.** It holds a lithium cell and electronics; IPX4 means splashes only. **SAFETY:**
  - If it gets soaked, do not charge it. Leave it on a non-flammable surface, away from anything that burns, let it dry and contact support.
  - If it gets hot, swells, hisses, smokes or smells: do not charge it and do not pick it up with bare hands. If it is safe to do so, move it with tongs or an oven mitt onto a non-flammable surface (a metal tray, the sink or outdoors), away from anything that burns. If it smokes or catches fire, leave the room, close the door and call the fire service.
- **Never run the fan without a cartridge.** Never defeat the interlock with a loose magnet.
- **Never cook with the basket and cartridge removed, even with the fan off.** Hot fumes and grease then go straight up the well into the puck.
- **Never wash, vacuum or bake a cartridge to "refresh" it.**
  - Water ruins the glass-fibre media and wets the carbon.
  - Heat drives the stored odours back out.
- **Never tilt the lid over the pan while the basket holds liquid grease** (3.3).
- **Never put a hot dome into cold water or onto a cold, wet surface.** **SAFETY: glass**, thermal shock.
- **Never use a chipped or cracked dome.**
- **Never unscrew the clamp nut.** The dome assembly is permanent.
- **Never lift the lid by the rim or the steel trim band, and never pry at the band's edge.** It is hot in use, and its rolled edge is what holds it on.
- **Never use the lid in an oven, broiler or microwave.** Do not deep-fry or flambé under it.
- **Hobs:** the lid is simulated for induction, ceramic and electric hobs only. Gas is not validated until the gas test (spec A10) has run; until then, do not use it on gas (lead 12.1 item 4).
- **In a pan fire:** turn off the heat and leave the lid on. The fan stops by itself and the ring blinks red. **Never use water on an oil fire.**
- **Never charge on or next to the hob, and never while the lid is on a pan.** Charge only when the puck is dry. If you plug in a puck that is still warm, it waits: one white segment breathes slowly until the battery has cooled, then charging starts by itself. A charge takes about 3.5 h from a cool lid in a 25 °C room, and up to about 6 h straight after cooking or in a warm kitchen (lead 12.1 item 5 (d)).

---

## 4. Assembly

### 4.1 Who makes what

The contract manufacturer (CM) buys finished sub-assemblies from specialist suppliers. K12 §12.5 advises buying glass, stainless, silicone, cartridge and fan tools directly, not marked up through the CM. How to read this table: one row per supplier, with what it delivers, its main operations and the checks it makes before shipping.

| Supplier | Delivers | Main operations | Key checks at the supplier |
|---|---|---|---|
| Lid-glass factory | Dome glass; possibly with the rim already fitted (K10 B1, K12 §3.4) | Cut, edge-grind, cut and polish the hole, print the frit, bend on a stock high-dome form, temper | Hole and OD gauges, chips, polariscope, batch fragmentation and thermal-shock samples (6.1) |
| Silicone moulder | Rim **with the trim band fitted**; G1, G2, G3 in LSR; G4, G5 if they become separate rings (Issue 8) | LSR injection or compression moulding of the rim (6.2); LSR injection of the small seals; post-cure ≥ 4 h at 200 °C; fit the trim band and close its rolled edge over the moulded bead | Hardness, seat plane and seat dimensions, the 10 in fin free of voids, flash off seal faces, post-cure record; band seated, edge closed all round, pull-off on a sample |
| Stamping house | Basket with the ledge ring and sleeve welded in; trim band; inlet guard | Basket: 4.3. Band: roll edgewise, butt-weld, flatten, brush, form the rolled edge, passivate. Guard: pierce or cut from perforated sheet | 4.3 for the basket; band flatness and weld; guard hole pattern |
| Injection moulders | Hub and nut (PPS); lower drum, cap band and head family (PBT); light guide | Moulding (5.2, 6.5) | First-article report; thread and post-height gauges; seam angle, passage width and lip edge on the drum parts |
| Fan maker | Wheel and motor on grommets, balanced | Mould (and weld) the wheel; wind the motor; balance; 100 % run test | Balance record (G2.5), current and speed at the test points (spec 5.1), running gap ≥ 1 mm in its fixture |
| Pack house | Cell pack | Cell, protection (≥ 5 A), 72 to 77 °C cut-off, fuse, NTC, wrap, keyed connector (≥ 3 A, not JST-PH), label | Open-circuit voltage, internal resistance, NTC value, cut-off continuity; UN 38.3 and IEC 62133-2 documents |
| Electronics assembler | **Board set: head board, flex and deck board, soldered together, coated, programmed and tested** | SMT on both boards; flex soldered at both ends (2.4); conformal coat (head: acrylic or silicone; deck: silicone); flash; test | `electronics.md` B8 steps 1 to 7, with steps 4 and 5 run on the two boards joined by the flex |
| Filter maker | Cartridges in foil pouches | 4.2 | 4.2 |

### 4.2 Cartridge sub-assembly at the filter maker

The cap, chimney and frame come from one family tool (`BOM_and_cost.md` 6.1). Stations are proposals for the filter maker to confirm. How to read this table: one row per station, in order, with how parts are joined and what is checked.

| Station | Operation | Joining | Check |
|---|---|---|---|
| C1 Media in | Laminate the glass media between two PET scrims, or buy laminated roll | Lamination | Media Δp and efficiency per lot, charged and after IPA discharge (K06 A8); flat-sheet Δp 40 to 50 Pa at 5.3 cm/s |
| C2 Pleat | Mini-pleat (rotary or knife pleater) to 10 mm depth at 2.5 mm pitch | None: no hot-melt beads (lead 9.2) | Pleat depth and pitch; no cracked folds (glass media is brittle at the fold) |
| C3 Load the combs | Cut a pleat block to length; load it into the frame, each pleat tip in its comb slot (both faces if combs are added on the clean face, Issue 10) | Mechanical | Every pleat in its slot; no pinched, doubled or skipped pleats (light table) |
| C4 Cut round | Trim the block to the Ø138 field. About a fifth of the pleated media is lost in the corners (about 0.15 m² pleated for 0.12 m² in the field, `BOM_and_cost.md` section 8) | Knife or die | Diameter; clean cut edge; no torn media at the cut |
| C5 Pot | Dispense the potting compound (rated ≥ 140 °C) into the 0.9 mm ring between the pleat field and the frame, over the full 10 mm depth, and join the frame to the cap skirt. Proposed: one pour with the cap upside down. Cure as the compound maker says | Potting = seal G9, dirty to clean | No dry pleat ends, no voids (light table); fillet visible all round; cure check on a witness cup per batch (hardness); a cure test on our media before the first lot (some binders can stop an addition-cure silicone from curing [recalled, general practice]) |
| C6 Honeycomb | Insert the Ø66 × 22 mm plug into the chimney (z −13.75 to +8.25); seal its skin to the chimney wall with the same silicone (Issue 20) | Press fit + perimeter seal | Plug seated at its height (it sits 1.25 mm under the fan guard); no gap round its skin |
| C7 Magnet | Magnet into the chimney rim | Mechanically captured (no glue-only magnets, K11 §12.8) | 100 % field check with a Hall probe |
| C8 Seals G4, G5 | LSR (lead 9.8): two-shot moulded on the cap at the moulder (before C5), or separate LSR rings fitted into grooves here (Issue 8) | Two-shot or stretch fit | Lip and bead dimensions on a sample; rings seated all round |
| C9 Gauge | The rib height at the lip (2.04 mm as drawn; proposed ±0.1 mm), the lip profile, the frame's bottom-edge flatness (proposed ±0.1 mm) and the chimney OD at the G4 land | — | 100 % on a go / no-go gauge (`BOM_and_cost.md` costs the rib-height and frame-edge gauges) |
| C10 Test | — | — | 100 % Δp at a reference cold flow (catches torn media and blocked or pinched packs); bypass per lot by particle counts up- and downstream (catches leaks at the cut pleat ends and the frame joint); mass (carbon ±5 %, K06); odour at 60 °C for 1 h on a sample (K06) |
| C11 Pack | Barrier foil pouch, heat-sealed; lot code; 3-pack box | — | Pouch seal on a sample |

Cycle time: a few minutes of labour per cartridge (est.). `BOM_and_cost.md` carries $0.50 for the disc's assembly and test at 1k, gauges included [unverified]. The potting cure sets the work in progress (racks or an oven), not the labour. A spare cap with a 1.5 mm nozzle (the ribs 0.5 mm lower) is wanted for the Rev A fallback test (lead 12.2 item 4): ask whether the rib height can be set by an exchangeable tool insert.

### 4.3 Basket sub-assembly at the stamping house

Stations are proposals for the stamping house to confirm (CAD supplier notes; `BOM_and_cost.md` 4.2). How to read this table: one row per station, in order, with what is checked there.

| Station | Operation | Check |
|---|---|---|
| B1 Blank and draw | Blank about Ø186 from 0.35 mm 304 2B coil; one draw (or two) to the Ø148 drum, about 24 mm deep | Draw depth; no splits at the corners |
| B2 Restrike | Form the 38° cone, the 1 mm flange slope and the flat dish | Cone angle; flange slope 1.0 mm; dish flat |
| B3 Trim, curl, hooks | Trim the top; curl the rim (tube r 0.7); form the hook features | Rim height (top at z −19.4); curl closed and even |
| B4 Perforate | Route A: laser after forming, 717 holes R1.5 T2.0 in 5 rows. (Route B perforates the flat blank before B1.) | Hole count by camera; open area ≥ 12.0 cm²; no hole longer than 2.0 mm; burr side (lead 12.3 item 12) |
| B5 Bead-blast | Glass bead, not steel shot | Even matte finish; no embedded iron |
| B6 Weld the ledge ring | Flat ring r 72.6 to 73.65, 0.4 mm, laser-stitched inside the drum with its face at z −31.05 | Ledge flat (proposed ±0.1 mm) and level to the rim |
| B7 Fit and weld the sleeve | Formed two-layer cone ring inside the cone; continuous seam (recommended) or tacks along the solid margins (Issue 1) | Every hole covered; no loose wire end; lower edge clear of the dish floor as drawn |
| B8 Electropolish | — | Look approved on a sample (it brightens the blast) |
| B9 Passivate, rinse, dry | ASTM A967, citric; flowing rinse through the cone; warm dry | No staining in the mesh crevice after a humidity spot check |
| B10 Golden-cartridge check (sample per lot) | Hook the basket onto a golden cartridge | Snap-on and pull-off force in the pilot window; frame on the ledge all round (0.1 mm feeler does not enter); G5 bead in contact |
| B11 Pack | Nested in trays | Edges free of burrs (sharp-edge check on a sample, K11 audit) |

### 4.4 Final assembly at the contract manufacturer

Station names are ST0 to ST12, so they do not clash with the spec's test IDs (S1 to S5). Joining methods marked "proposed" are not set by the spec; they need confirming in CAD (Issue 27). Touch times are estimates scaled from K12 §3.9.1 (CM line: 14.5 min touch time for a simpler module). How to read this table: one row per station, in order, with the joining method, touch time and in-line check.

| Station | Work | Joining | Touch time (min, est.) | In-line check |
|---|---|---|---|---|
| ST0 Incoming QC | Sample every lot | — | Sampled, not per unit | AQL 2.5 major / 4.0 minor (K12). Glass: go/no-go gauges at 91.5 and 92.5 mm, chips over 0.5 mm rejected, polariscope on a sample. PPS: thread gauge and post-length gauge (the posts set the slot depth at r 58). Rim: band seated, edge closed. Basket: camera hole count and open area record, ledge flatness, golden-cartridge fit (4.3). Cartridge: Δp, bypass and rib-height records per lot. Drum parts: seam angle, passage width and lip edge on a sample. Pack: 100 % voltage, resistance, NTC, cut-off continuity. Fan: run sample. Board set: test record (B8 steps 1 to 7) |
| ST1 Rim onto glass (skip if the glass factory fits it) | Press the glass edge into the rim's U-channel; the trim band arrives fitted | Stretch or press fit; no adhesive in zone 1 | 1.0 | Rim seated all round (feeler at four points); seal fin straight, not folded; no metal touching the glass |
| ST2 Hub and nut | Hub and G1 from above, in a fixture that indexes a hub lug to the frit alignment dot. G2 and nut from below. Turn the nut 90° to its hard stop; the locking tab engages | 4-start thread to a hard stop with a detent and a locking tab. The stop sets the gasket squeeze, not torque (K10 audit) | 1.7 (0.2 for the slip check) | Tab engaged; gasket lips visible all round; no glass-to-plastic contact; dot aligned. **Slip-torque proof:** 3 N·m on the hub for 2 s with the glass held; the dot must not move (lead 9.8; proposed 100 %) |
| ST3 Grip head | Head board halves into the head shell, the flex and deck board hanging from it; sealed USB-C receptacle at the back of the neck; build the service top cap (top land, halo segments and dividers, floating cap). Leave the top cap off: the pack goes in at ST7 | Snaps plus hidden thread-forming screws (proposed); seals G8 | 3.0 | Cap travel and click; light-leak check with all LEDs on in a dark booth; at least 1 mm between the cell's place and the board |
| ST4 Neck and flex | Feed the deck board and the flex down through the neck and the flex opening in the cap band's top skin (proposed: it requires a deck board narrow enough to pass the neck's Ø47 bore, Issue 27); seal both neck ends (grommet or potting, G8); fit the low-emissivity foil at both ends | Grommet or potting at the neck ends (the spec allows either) | 1.0 | Flex not twisted or kinked; bend radius as drawn; continuity through the flex on the fixture |
| ST5 Cap band | Fan onto the cap band's motor boss on its 3 grommets; upper felt | Grommets pressed into pockets: no screw clamps through a grommet (K04 §11.7). Felt located by pins or a heat-rated adhesive (proposed) | 1.5 | Wheel spins free by hand; no rub |
| ST6 Lower drum and closing the drum | Inlet guard with the 170 °C thermostat clipped to it; exhaust NTC bead in the clean plenum under the guard (its place is not drawn yet, spec Issue 37); deck board onto the deck; motor leads to the deck board (solder or a small connector, proposed); thermostat to its tabs; lower felt; G3 lip; then the cap band onto the lower drum against its hard axial stop | Snaps or hidden screws (proposed); the guard captured by the deck | 2.0 | Running-gap gauge between bellmouth and wheel ≥ 1 mm (1.09 mm nominal [CAD V4]; lead 9.8); seam width 3.72 mm ± 0.15 at four places (proposed, 2.3); thermostat loop continuity |
| ST7 Cell pack | Plug the keyed connector; lay the pack across the head; apply the serial and rating label inside the battery access; fit the service top cap with its screw and seal | Keyed latching connector (≥ 3 A); one screw; seal | 0.5 | Seal seated; at least 1 mm of insulation between cell and board (lead 9.5; 1.15 mm in CAD V4). **SAFETY:** packs stored in a metal cabinet; damaged or dented packs quarantined, never fitted |
| ST8 Puck test and calibration | 4.5 | — | 2.5 | 4.5 |
| ST9 Lid end-of-line | Hook a basket onto the golden test cartridge; push the pair into the dome and turn; puck on; lid on the sealed fixture plate | Bayonets | 1.5 | 4.5; G5 seated and the frame on the ledge, by eye and feeler (the leak test cannot see them) |
| ST10 Charge and ship mode | USB-C 5 V for 15 s, then ship mode at ≤ 30 % charge | — | 0.5 | 4.5 |
| ST11 Clean, inspect | Wipe; cosmetic check against signed golden samples; serial (applied at ST7) matches the test record | — | 1.2 | Seam lip unchipped all round; gaps concentric within 0.1 to 0.15 mm (K14 §3.3); no scratches on the glass or the brushed band; band edge closed all round; frit dot visible |
| ST12 Pack-out | 4.7 | — | 2.0 | Weigh every sealed box: it catches a missing basket (66 g) or cartridge (84 g plus pouch). Glass thickness tolerance alone moves the box by about ±35 g (est.), which hides a cable or manual: check those with a pocket-fill check |

**Line totals (est.).**
- Touch time is about **18.4 minutes** a unit, or about **22 minutes** with handling and rework (÷ 0.85, K12). ST6 grew by 0.5 min for the deck board, the motor leads and the closing check.
- That is above K12's 14.5 minutes because V2 has a separate head, neck and drum, and two boards.
- At $5 to 7.50 an hour (CM rates [recalled K12]) that is $1.80 to 2.70 of direct labour. `BOM_and_cost.md` carries $3.00 / $2.60 / $2.20 at 1k / 5k / 10k (set-up and engineering included).
- With 8 to 10 operators the takt is 2.2 to 2.7 minutes: about 180 to 220 units per 8-hour shift.
- ST3 (3.0 min) is longer than that takt and ST8 (2.5 min) is at it. Split ST3 between two operators and run two ST8 test fixtures (est.).

**SAFETY on the line.**
- Cut-resistant gloves and eye protection when handling glass, the 0.3 mm trim band and the perforated basket.
- ESD control at ST3 to ST7.
- Lithium packs in a fire cabinet, with a written procedure for a hot or swollen pack.
- Never mail back a unit with a damaged battery (K11 §3.1).

### 4.5 End-of-line test

The board tests run at the electronics assembler on the joined board set (`electronics.md` B8 steps 1 to 7). The tests below run on the assembled puck and lid at the CM. How to read this table: one row per test, with its set-up, what is measured and the pass rule.

| Test | Where (B8 step) | Set-up | Measure | Pass |
|---|---|---|---|---|
| Rails, programming, sleep, charger, NTCs, LEDs, button | Assembler (B8 1, 2, 3, 6, 7) | Head board on a bed of nails | Rails, programming, sleep current, charge current at both ISET settings and with the MCU in reset, NTC channels, every LED channel including the three red | Per B8: ≤ 15 µA asleep; about 1.0 A and 0.5 A charge; no charge at the cold and hot NTC values; NTCs within ±1 K |
| Deck board power and soft start | Assembler (B8 4) | Board set, VBAT_SW and FAN_EN through the flex | Boost into a 1.6 A load; switch-on from a pack with the deck capacitors discharged | 5.0 V ± 5 %; the switch-on does not trip the pack protection |
| Interlocks through the flex | Assembler (B8 5) | Board set; MCU held in reset, then commanding on | VBAT_SW, +5V_FAN, +5V_MOTOR with VBUS present, no magnet, HALL_OUT opened, FAN_EN opened at the deck end, thermostat open | All off, measured at VBAT_SW and +5V_FAN (lead 9.6): the battery-rail switch gives a true off |
| Flow, speed, power | CM, ST8 (B8 8) | Puck alone on the reference orifice fixture, at Low, Medium (the A5 value) and High | Fan speed and electrical power at each set-point. **Write them to EEPROM as the unit's clean curve:** the constant-flow control and the "filter due" estimate depend on it (spec 5.3.4) | Inside the window set from pilot golden units |
| Cartridge interlock | CM, ST8 (B8 9) | Magnet fixture in and out | Fan state | Fan runs only with the magnet |
| Noise and tones | CM, ST8 (B8 10) | Quiet box, Medium | A-weighted level and tones (third-octaves) | No tone above the pilot limit |
| Leak and system | CM, ST9 | Complete lid with the golden cartridge on a sealed fixture plate (rim sealed), Medium | Dome under-pressure, plus fan speed and power | Inside the golden-unit window. A weak dome suction means a leak at G1 to G4 or a slot that is too deep; a strong one means a nozzle or slot that is too narrow or a blocked path. The design value is about 24 Pa below the room at Medium (1-D model with the warm make-up air, `v2_fix.md`; 22.8 Pa in the comparison CFD); the cold fixture value is set at the pilot. A leak at G5 and under the frame's edge bypasses only the cone and flame trap and does not show here: it is checked by eye and feeler at ST9 |
| User interface | CM, ST8 | Button sequence | Ring: 2 segments, then 3, 1, 2; hold 1 s for off; the white sweep and the 10 s amber reset window after the puck is refitted | Correct sequence |
| Charge | CM, ST10 | USB-C 5 V | Charge current about 1.0 A within 10 to 20 s from a cool unit; fan inhibited while the cable is in | Pass |
| Pack, incoming | CM, ST0 (B8 11) | Pack | Open-circuit voltage, internal resistance, NTC value, cut-off continuity; protection trip on a sample (≥ 5 A) | Per the pack specification |
| Ship mode | CM, ST10 (B8 12) | Set the charge to 30 % or less; enter ship mode | Unit wakes on USB | Pass |
| Record | — | — | Every value against the serial number | 100 % |

After ST9 the golden cartridge goes back to the fixture. The customer's cartridge ships sealed in its pouch (4.7). This keeps the shipped carbon fresh and teaches the swap on day one (K14 §11).

Fixtures: `BOM_and_cost.md` budgets $3,500 for the end-of-line fixtures (flow, rpm, leak, and the deck-board power and interlock test through the flex); K12 puts an orifice jig at $500 to 1,500.

### 4.6 The hand-built prototype (Rev A and Rev B)

The step-by-step builds are in `docs/build_and_test_plan.md` 3.1 to 3.4, and the electronics build with its meter checks in `docs/electronics.md` A9 and A10. This section lists what the D4 parts change for the hand build, and the material rules that keep a prototype safe to cook under. Prices are the prototype shopping-list rows of `BOM_and_cost.md` section 3.

**Material rules for prototypes.**
- Hot printed parts (hub, nut, cartridge cap and frame, the Rev A deck) in PPS-CF or PAHT-CF, annealed; never PETG or PLA. The cap sees the hot side's temperatures (1.2).
- Nothing printed below the glass except the cartridge cap and frame. The cap's top is in the drip path (1.3): a prototype exception, so food cooked under it is for tests (1.4 rule 3).
- Sealants in the dome: neutral-cure silicone only (G0-23, RA-35), not the acetoxy RTV108 of the rig (G0-13; Issue 22). Casting silicones (SORTA-Clear 37, RA-34; Smooth-Sil 940) post-cured as their maker says before any food contact. SLA resins, latex gloves and sulphur clay can stop platinum silicone curing (K10): seal or test the mould first.

**The stepped basket from flats** (RA-53: 2 sets of laser-cut 304 flats at $45, then RB-30 after the Rev A fog test).
- SendCutSend's thinnest 304 is 0.76 mm (P04), twice production: the prototype cone loses more pressure, and its holes are deeper than they are wide. Use a printed cone for cold fog runs if the steel one is late (`BOM_and_cost.md` 3).
- **Pieces:**
  - the drum strip, rolled to Ø148 outside and joined;
  - the flange annulus r 50 to 74, pressed into its 1 mm outward fall;
  - the cone sector (radii about 52.0 and 63.5 mm over about 284°, calc, with the 717 holes), rolled to the 38° cone and joined;
  - the Ø82 dish;
  - the ledge ring r 72.6 to 73.65.
- **Joints:** welded (TIG or laser at a local fabricator) where you can; otherwise stainless tabs and rivets. Either way, no acetoxy RTV in any joint. Every joint is a crevice: wash and inspect after each cook.
- **Sleeve:** two layers of RA-31 cloth (0.38 mm opening), cut as the cone sector, held by folded tabs or a few spot welds. Keep its lower edge at least 1 mm clear of the dish floor (Issue 1).
- **Finish:** passivate in citric acid, rinse, dry. RB-17 (optional, $150) buys an electropolish and bead-blast lot.
- **Build check:** with the basket hooked on a cartridge, measure from the cap's top face at r 58 down to the dish underside: 27.3 mm (z −15.70 to −43.0, CAD V4; proposed ±0.5 mm). This is what keeps the 30 mm of food room.
- **Hooks for the prototype:** tabs at the top of the drum that clip over the G5 bead or the rolled rim under the cap lip, and one tab into a notch in the cap skirt so that turning the basket turns the cartridge.

**Cartridges.**
- Ø138 discs cut from donor mini-pleat panels (G0-22: 3 panels at $25, face at least 146 × 146 mm), potted with neutral-cure silicone (G0-23) into printed Ø146 frames (lead 9.2).
- The cap printed in PPS-CF and annealed, with the nozzle lip and the 12 ribs; a spare cap with the ribs 0.5 mm lower gives the 1.5 mm nozzle (RA-52, $10; lead 12.2 item 4).
- The ribs set the gap against whatever dome is fitted. On the PC dome and the metal basting-cover dome, whose curves differ from the R 172 glass, check the 2.0 mm gap at the lip with a feeler gauge at four places.

**Dome, rim, gaskets.**
- The clear PC dome (RB-01) is drilled with the fallback ring of 12 to 16 holes at about r 118 and the holes are taped shut (RB-26; spec A11): a prototype experiment only, never in the production glass (lead 12.2 item 6).
- A donor all-silicone universal rim (10 to 12 in) and a cast 12.5 in seat ring (RB-24 mould, RA-34 silicone; lead 9.7). No trim band on the prototypes.
- Gaskets cast 1.5 to 2 mm in the casting silicone, or cut from 1.6 mm FDA silicone sheet (RA-32).

**Puck.**
- Rev A: the 7530 mule deck and a printed drum with an exchangeable seam insert (15° and 30°, RA-51).
- Rev B: the printed drum cap band (RB-02, MJF PA12). A printed lip cannot hold an edge radius of 0.2 mm (layer lines and powder fusion round it): sand or file the drum face below the seam flat up to the lip, check the edge under a magnifier, and note the edge state in the A7 record.

**Electronics.**
- Rev A runs tethered from a pod on the counter, with the high-side switch (RA-46) so that every interlock gives a true off.
- Rev B moves to the in-head board (RB-04) with a deck board and a power flex (RB-27: 5 of each, $150; 3 mm power traces, soldered at the deck end), brought up on the bench supply first (A9 stages 1 to 5).
- **Rule S1 before any live cell goes in the head:** the dummy cell with the 82 Ω 2 W heater (RA-47) must stay under 48 °C after a 20-minute cook at Medium and under 55 °C after 60 minutes at any speed, with the step-up applied by hand at 52 °C (lead 12.1 item 5).
- A prototype charger board whose enable pin is not wired cannot hold charging off: on that build only, unplug when one segment blinks red (lead 12.1 item 6).
- Firmware 0.4 has so far run only on the host test harness: compile and load it on the XIAO board early (spec Issue 41).

**Order (Rev B):**
1. Dome: G1 on the hub flange, hub through the hole, G2, nut to its stop; rim, or the 12.5 in ring.
2. Cartridge with the basket hooked on: push in, turn 20°.
3. Puck: guard and thermostat, exhaust NTC, deck board, fan on its grommets, running gap ≥ 1 mm, felt, cap band.
4. Head: ring, light guide, button, dummy cell.
5. Puck onto the hub, dot to dot. Check the interlocks and the button sequence (`build_and_test_plan.md` 3.4 K).

### 4.7 Packaging

- **Box:** kraft box that ships in its own container (K12 §3.10). The lid is 332 mm across and 135.3 mm tall overall, from the rim underside to the head top [CAD V4]; with pulp on every side the box is about 350 to 360 mm square and 155 to 165 mm tall (est.). `BOM_and_cost.md` keeps the D3 box (about 34 × 34 × 14.5 cm), which leaves about 4 mm of pulp each side (Issue 31).
- **Cradle:** moulded pulp, no EPS.
  - The dome with the puck fitted ships convex side up, supported on the rim and around the hole. The hole edge bears on nothing (K10 B5). The seal fin, the trim band's edge and the seam's sharp lip bear on nothing hard.
  - A pulp collar holds the puck so it cannot lever the glass.
  - **The basket ships loose in its own pulp pocket.** It cannot be fitted without a cartridge. The quick-start card shows the first assembly: cartridge out of its pouch, basket hooked onto it, the pair into the dome.
- **Separate pulp pocket:** the first cartridge in its sealed foil pouch; the 0.5 m USB-C cable; the manual and a quick-start card with pictograms. No wall adapter (K11 §2.5.4).
- **Lithium mark:** the UN3481 mark is printed on every retail box from day one (K11 §3.1). The master carton (4 units) also carries it.
- **Other markings:** country of origin; the food-contact symbol for the EU version; the California disclosure link (K11 §12.6).
- **Transit test:** qualify the box to ISTA 3A, or the Amazon method if that channel opens (K10 B5, K12 §3.10). Budget 0.5 to 1 % breakage until the drop test proves better (K10).
- **Cost option, not a decision:** K12 §3.10 suggests nesting the puck inside the dome, which cuts box volume by about 27 %. That changes the pack-out and the cradle; the lead decides.

---

## 5. Design-for-manufacture notes

The basket, the cartridge, the drum, the deck board and flex, and the rim, trim band, glass and gaskets are treated in section 2. This section holds the general moulding rules and the remaining notes per part.

### 5.1 Rules for all moulded parts

How to read this table: one row per topic, with the rule and its source.

| Topic | Rule | Source |
|---|---|---|
| Draft | Polished faces 0.5°. Light texture (VDI 21 to 24) 1 to 1.5°. VDI 27 to 30: 2 to 3°. Rule of thumb: 1° plus 1° per 0.025 mm of texture depth. Design the draft into the form: a "near-vertical" side at 2° still reads as vertical | K14 §3.4, K12 §3.1.5 |
| Walls and ribs | 2.0 to 2.5 mm where the spec allows; ribs 50 to 60 % of the wall; avoid sudden steps (sink marks, warp) | K12, K14 §6 |
| Gates | On hidden faces only: inside the drum, under the head, inside the chimney. Never on a sealing land, an optical face, the seam's lip or the cap's ribs | K14 §6 |
| Parting lines | Hide them in a functional gap (the outlet seam, the fresh-air gap) or under an overhang (the head's underside). The seam's sharp lower lip is put on a parting line on purpose (2.3). Where two materials meet, use a 0.6 to 1.0 mm shadow gap at least twice as deep as it is wide | K14 §3.3; `BOM_and_cost.md` 4.1 |
| Undercuts | Each slide or lifter adds $600 to 1,500 and some flash risk. Design them out where a pass-through core works | K12 §3.1.1 |
| Colour | One master colour plaque and one texture plaque before tooling; the same tool shop textures all body parts. Graphite moulded in, no paint (lead 12.3 item 11) | K14 §6, §12 |
| Glass-filled PPS | Mould at 135 to 150 °C on oil; hardened inserts (glass fibre wears P20). Brittle: 1.5 to 2 % elongation, so no snap fits, ≥ 1 mm radii at lugs, weld lines away from lugs. Shrink 0.2 to 0.3 % along flow and 0.5 to 0.8 % across, so flat rings warp unless ribbed | K09 §4, K12 §3.1 |
| Glass-filled PBT on show faces | Fibre can bloom on cosmetic surfaces above about 15 % glass. Texture hides flow lines | K14 §3.5 |
| Screws | Thread-forming screws into bosses; no brass heat-set inserts in production (saves $0.10 to 0.20 and an operation) | K12 §3.1.5 |

### 5.2 Each moulded part

How to read this table: one row per moulded part, with its draft, parting line, gate, walls, texture and the points to watch.

| Part | Draft | Parting line | Gate (hidden face) | Walls | Texture | Watch-outs |
|---|---|---|---|---|---|---|
| Hub (PPS-GF40) | 0.5 to 1° on hidden faces; **≤ 0.25° on the G4 seal land in the well bore** | Through the external thread (slides); the witness is hidden under the glass and the nut | Sub-gates on the tops of the annulus ribs, under the drum. Not on the G1 land, not on the well-rim land where G3 seals | Sleeve 2.75, well 1.3, ribs 1.2 mm, a 1.6 mm clamping skirt outboard of the step at r 50: blend the transitions | As moulded | (1) Well bore Ø70.4 against chimney Ø70.0: a 0.5° draft changes the bore by about 0.28 mm in diameter over 16 mm (est.), most of the 0.4 mm clearance. Dimension the bore and the chimney at the G4 land and at the ear zone, with the draft direction stated (Issue 20). (2) The 3 L-slots (horizontal leg z −9.6 to −8.0) can be pass-through windows with shut-offs and no side action; check in CAD. (3) The 3 lugs (r 47.5 to 55.5, z +3.0 to +4.2) need pass-through cores (not through the G1 land) or side actions. (4) The R3 rounds at the hub step and at the turn into the annulus are airflow features (lead 12.1 item 2): no parting line or gate vestige on them. (5) Keep weld lines off the lugs, the L-slots and the notch for the nut's locking tab. (6) Choose the thread hand so the larger twist (puck release, 0.5 to 1.0 N·m) tightens the hub-to-nut thread; the locking tab then holds against the lock twist (lead 9.8) |
| Clamp nut + 6 posts + locking tab (PPS-GF40) | 0.5 to 1° | On the outer face | Edge or sub-gate on the lower face between two posts. Vestige ≤ 0.1 mm: it sits in the air-wash slot | Ring with a sloped underside (z −7.0 at r 44.75 to −9.0 at r 56); posts Ø3 | As moulded | (1) Internal thread on an unscrewing core. (2) The posts land on the cartridge cap at r 58 and set the slot depth there (6.34 mm): hold their length tight (proposed ±0.1 mm) and gauge it at ST0. (3) The lip meets the glass at r 65.7, 0.3 mm clear of it outside the gasket. (4) The locking tab is on brittle PPS (1.5 to 2 % elongation): make it a short, stiff key that drops into a hub notch at the end of the 90° turn, or a separate stainless spring clip; not a thin snap arm (Issue 21). Not yet drawn (lead 12.3 item 16). (5) The tab and the detent must hold the hub at 3 N·m on the glass after heat ageing (lead 9.8) |
| Lower drum (PBT-GF30 V-0) | Outer face: 1.5 to 2.5° for VDI 24 to 27 (K14), or about 1° with a finer texture (`BOM_and_cost.md` 4.1 assumes 1°). Over the 18 mm skirt, 1° moves the bottom edge in by about 0.3 mm and 2.5° by about 0.8 mm (calc): check the inlet path stays ≥ 17 cm² | At the seam's lower lip edge, on purpose (2.3) | Ring of sub-gates under the deck, away from the lip. Not a diaphragm gate at the bellmouth throat: its trimmed vestige would sit on the lip that sets the running gap | Skirt 1.5 mm with an inner chamfer at the bottom edge; deck plate 1.3 mm | Warm graphite moulded in, VDI 24 to 27 outside; fine matte texture on the passage floor (lead 12.3 item 11) | (1) The 3 bayonet hooks (black PPS) are undercuts: lifters, or separate hooks fixed to the deck; windows through the deck would leak clean air into the fresh-air channel. (2) The bellmouth lip (R5) sets the running gap to a wheel mounted on a different part (the cap band's boss): ≥ 1 mm allowing for grommet sag (lead 9.8; section 9). (3) The lip is the free top edge of the cup: keep it round and flat (2.3). (4) Mounts for the deck board, the thermostat and the NTC bead, not yet drawn |
| Cap band (PBT-GF20 V-0) | 1.5 to 2.5° on the near-vertical side at VDI 24 to 27; strut end faces in the pull direction with about 1° for the fine texture | Inside the seam (the dark seam hides it, K14 §3.3) | Centre pin gate inside the motor boss: radial flow, no weld line on the top skin | 1.5 mm skin | Warm graphite VDI 24 to 27 outside; the passage roof and struts in fine matte texture, no paint, no second shot (lead 12.3 item 11; Issue 6) | (1) GF20 is above K14's ≤ 15 % guidance for show faces: fibre-bloom risk; check T1 shots. (2) Radial fibre orientation can dish the 0.5 mm crown; tune with ribs. (3) Struts: four, 1.2 mm, recessed 2 mm, leaning 30° with the swirl; end faces vertical so no lifters (lead 12.3 item 10); the lifter cost stays as an allowance until the moulder confirms. (4) The hard axial stop to the lower drum that sets the passage width (2.3) |
| Head shell, neck, service top cap (PBT V-0 family) | 1.5 to 2.5° at VDI 24 to 27; draft the side so the 23 mm disc does not read as two cones | Head: at the halo shadow gaps and the underside edge. Neck: at the end hidden by the head | Inside, under the board or the cap opening | 1.2 to 1.5 mm | Head warm graphite; neck black | (1) A family tool runs one colour per shot: the black neck needs its own cavity run or tool (spec Issue 13). (2) The light guide cannot share a PBT family tool (`BOM_and_cost.md` 6.1). (3) Battery access: CAD V4 uses a service top cap with one screw under the button; it must open with a common tool and keep IPX4 (spec Issue 12). Cross-head screw, not Torx (K11 audit: "common household tools"). (4) The neck's Ø47 bore must pass the deck board, or the order of assembly changes (Issue 27) |
| Halo light guide (material open) | 0.5° on polished faces | At the inner edge, under the head | On the inner, non-optical wall. With three gates, the three weld lines fall under the three opaque dividers | 3 to 4 mm wide, 6 to 8 mm deep from LED to face (K14 §4.2) | Polished tool (SPI A2); light texture on the top face; inner surface textured | (1) The dividers need two-shot moulding or separate black inserts. (2) Uniformity ≥ 70 % per segment from a 50° view. (3) **Material and flammability class open** (lead 9.8): most flame-retardant polycarbonate grades carry a PTFE anti-drip additive (K11 §2.7), so ask for a non-PFAS grade or the lab's acceptance (section 9) |
| Floating cap (PBT) | 1° | Underside edge | Underside (snap-dome side) | 1.2 to 1.5 mm | As the head | Gap round the cap must be even: concentric datums, 0.1 to 0.15 mm (K14) |
| **Cartridge cap: cone, lip and ribs, skirt, chimney** (PP-GF30, ember orange) | 0.5 to 1°; **near zero on the chimney OD at the G4 land** | Under the nozzle lip and the skirt | Diaphragm gate inside the chimney base (hidden, symmetric fill; radial flow lays the fibres along the radial ribs) | 1.2 mm cone, 1.5 mm chimney | As moulded | (1) **The cone is the air-wash slot floor and the ribs set the nozzle.** Hold the rib height (2.04 mm at the lip; proposed ±0.1 mm) and the lip crest; vent the rib tips, which fill last; round the tips about R0.3 to 0.5 with a resin-rich skin (2.2). (2) The posts land at r 58 and the ribs touch the glass at r 76: two stops (Issue 5). (3) The flared chimney mouth underneath sets the 15.0 cm² clean-plenum entry. (4) The skirt carries the G5 bead and the basket's hook features (not drawn, Issue 9); a potting trough joins the frame. (5) Bayonet ears hold the ramp preload at the cap's working temperature (1.2): check that the cap still pulls up onto the posts after S2. (6) Magnet pocket in the chimney rim with a mechanical lip or heat-stake. (7) Consistent orange is harder with glass fibre; set a colour plaque. (8) LSR does not bond to PP, and a hot LSR mould may distort PP (Issue 8). (9) A rib insert that can be changed for the 1.5 mm-nozzle variant (4.2) |
| **Frame** (PP-GF30; flame-retardant or metal open) | 0.5 to 1° | At the frame's mid-height | Two or three sub-gates on the outer wall, away from the bottom edge | Ring 1.0 mm (r 72.0 to 73.0), 10 mm tall; bottom flange 1.0 mm from r 66; comb ribs 1.4 × 1.0 mm [CAD V4] | As moulded | (1) **The bottom outer edge is the sealing edge on the basket's ledge ring:** square, flat (proposed ±0.1 mm), no flash, no gate vestige, no radius. (2) The comb slots hold pleat tips at 2.5 mm pitch: teeth about 1 mm wide in glass-filled resin are a fine EDM detail with fill and tooth-breakage risk; check T1 shots. (3) Combs on the dirty (bottom) face only; up-flow pushes the pleats toward the clean face (Issue 10). (4) The 0.9 mm potting ring (Issue 13). (5) Same family tool as the cap (`BOM_and_cost.md` 6.1) |
| Fan wheel (PA66-GF30 or PPS-GF30; fan maker's tool) | 0.5 to 1° | Between back-plate and shroud if two-piece (5.4) | Centre diaphragm gate in the hub: symmetric fill and weld lines, so the wheel starts near balance | Blades 1.0 mm | As moulded | Closed shroud: two-piece and ultrasonically welded, or a complex tool (K04 §7.1). Balance and material notes in 5.4 |
| **Rim** (platinum silicone; LSR injection or compression, 2.5) | 1 to 3° | Off the four seat faces (the seal fin's foot and the three seats on the outer land), off the U-channel lips and off the trim band's bead | LSR: cold-runner gates on the underside of the brim; compression: no gate; vents and flash lines away from seal faces | 0.8 to 1.2 mm in the lips and brim; the fin 2.4 mm at the root to 1.2 mm at the foot; a corner block under the glass edge, cored from inside [CAD V4] | Matte | (1) The 13 mm seal fin fills last: vent its tip off the contact line, or trapped air leaves voids. (2) The cored corner block must not leave blind pockets open to the dome: they hold grease and dishwater (K09 §6). (3) The 1.1 mm brim takes its stiffness from the steel band, so the all-silicone fallback needs a stiffer brim, by a tool insert or its own profile (Issue 16). (4) The bead under the trim band's rolled edge must fill the curl (Issue 7). (5) Thick sections need a long cure; post-cure 4 h at 200 °C. (6) LSR or HCR: Issue 15 |
| G1, G2 (LSR) and G3 (LSR lip, r 36.0 to 37.4) | — | Flash off the sealing lips | LSR injection | G1, G2 **1.5 to 2 mm** (lead 9.8); CAD V4 draws 1.2 mm | — | Cones matching the 15.5 to 19° glass slope; squeeze and tolerance in 2.5. The thicker gaskets add 2 to 6 g (spec 4.2) |

### 5.3 Stamped parts not covered in section 2

**Basket rolled rim.** The top of the basket drum is curled outward into a small tube (r 0.7). A closed curl holds dishwater and grease, and the electropolish and passivation may not reach inside it. Ask the stamping house for either an open curl that drains, or a curl closed tight enough that nothing enters; check after the 300 dishwasher cycles (S4).

**Inlet guard (part 13).**
- Blank it from 0.5 mm perforated 304: Ø4 holes on a 4.8 mm hexagonal pitch, 63 % open, about 0.8 mm webs (est.); r 36.95, at z +9.5 to +10.0.
- It is 3.80 mm below the wheel, which meets ISO 13857 for holes of 4 mm or less (K11), and **1.25 mm above the carbon plug**, against the 3 mm the spec asked (lead 12.2 item 9; tracked). The exhaust NTC bead has to sit in that gap or beside it; its place is not drawn (spec Issue 37).
- The ring carries the 170 °C thermostat. Give the thermostat a flat land and a clip so it couples to the guard.

### 5.4 Fan wheel and balance

- **Construction.** The wheel is Ø80 with a closed shroud and 11 blades 1.0 mm thick. A closed shroud needs either two parts (blades on the back-plate, then a separate shroud ultrasonically welded) or a complex tool (K04 §7.1). Balance after welding.
- **Gate.** A centre diaphragm gate keeps the weld lines symmetric.
- **Blade spacing.** The blades are unevenly spaced (±4°) to spread the tones. Choose a modulation pattern whose mass centre lies on the axis. Then the moulded wheel starts close to balance and needs little correction (est.).
- **Balance grade.**
  - G2.5 per ISO 21940-11: residual unbalance 0.12 g·mm for a 30 g rotor balanced at 6,000 rpm (spec 5.1, K04 §7.2).
  - The highest speed in the 1-D model is about 7,370 rpm (High on gas with the filter due, LOW confidence; `v2_fix.md`). G2.5 there is about 0.10 g·mm (calc). **State the balance speed in the fan RFQ** when it is re-issued with the D4 points.
  - 0.12 g·mm on a 40 mm radius is about 3 mg. Correct it by removing material at dedicated balance lands on the back-plate and shroud rims. No balance putty: it must survive 120 °C.
  - A wheel this narrow (about 10.5 mm against 80 mm) is usually balanced in one plane [recalled]. Let the fan maker decide.
  - Balance every wheel and record the result by lot.
- **Isolation.** Size the grommets for G6.3 or worse, not G2.5 (K04 audit). Films of grease or condensate weigh tens of milligrams, far more than the balance tolerance. This wheel sees only filtered air, which helps.
- **Running gap.** At least 1 mm to the bellmouth, allowing for grommet sag (lead 9.8). A mount tuned to 20 Hz sags about 0.62 mm under 1 g (calc): at a 90° tilt that is most of the 1.09 mm nominal gap [CAD V4]. The wheel hangs from the cap band's boss and the bellmouth is on the lower drum, so the gap also depends on how the two drum mouldings stack (2.3). Section 9 tracks it.
- **Material** (the spec allows PA66-GF30 or PPS-GF30).
  - PA66-GF30 grows 0.3 to 0.6 % with moisture (K12 audit). At the shroud eye (r about 26) that is about 0.08 to 0.16 mm of radial growth, 8 to 16 % of a 1 mm gap; at the tip (r 40) it is 0.12 to 0.24 mm (calc). Axial growth also changes the overlap with the bellmouth, and uneven growth shifts the balance.
  - The exhaust carries steam (dew point about 47 °C at Medium [CFD fix]), and K11 advises against PA66 in steam service (hydrolysis).
  - If PA66 is chosen, condition the wheels before balancing and check the gap at saturation. PPS-GF30 does not grow.

---

## 6. Supplier specifications (RFQs)

Every size below is CAD V4 as built. Send each with a one-page 2-D drawing of the part made from CAD V4, under a signed agreement (section 8.3 question 3). Tolerances marked "proposed" must be checked against the mating parts in CAD. Prices quoted are `BOM_and_cost.md` at D4 (every one unverified until a supplier quotes). For context, the lid's price is the founder's decision: the D8 ladder is $99 retail, $89 launch, $79 early bird; the cost model's ladder is $109, $99 and a capped $89 (**recommended, not yet confirmed by the founder**, lead 12.3 item 14). Cartridges stay $9.99, three for $24.99.

### 6.1 RFQ specification: tempered glass dome

Candidate factories, to get two good answers: Chaozhou Shixing, Fujian Master Xiao, Yongkang Proshui, Meanco [all WEB P04]. One merged glass RFQ with `build_and_test_plan.md` 3.5. How to read this table: one row per requirement to send.

| Item | Specification |
|---|---|
| Part | Tempered soda-lime glass dome for a cookware lid. **One centre hole only: no knob, vent or other holes** (there is no hole ring in the production design, lead 12.2 item 6) |
| Size and form | Ø280 mm. Spherical cap R 172 mm: the edge sits 66 mm below the hole edge (lead 8.2). Your stock high-dome form with a 62 to 68 mm rise is acceptable: tell us its R and rise (we check the food room with it) |
| Outside diameter tolerance | Please state it. Proposed: ±1.0 mm (±1.5 mm acceptable if the rim fit passes) [recalled K12: ±1.0 to 1.5 mm typical] |
| Thickness | **3.0 mm nominal: our baseline.** If 3.2 mm is your stock thickness, quote it as well: we can accept it (lead 12.3 item 7; Issue 3). State the tolerance (float glass is typically ±0.2 mm [recalled]) |
| Rise tolerance | Please state it. K12 expects ±1.5 to 2 mm [recalled] |
| Hole | One centre hole Ø92 ± 0.5 mm, concentric with the OD within ±1.0 mm. Cut before tempering. Fine-ground and polished bore, arrised 0.5 to 1 mm on both faces. **No chip over 0.5 mm** |
| Clamp zone, r 46 to 56 | Our gaskets are 1.5 to 2 mm thick and squeeze about 0.4 to 0.5 mm (est.). **State the waviness you hold in this ring zone** (K12 expects 0.5 to 1 mm near a large hole). The clamp must hold the hub against 3 N·m of twist, so no coating or print on the inner face in this zone |
| **Rib contact ring, r 72 to 77, inner face (new)** | Twelve small plastic ribs on our filter cap touch the inner face here and set a 2.0 mm air gap. **State the height tolerance and waviness of the inner face at r 76 relative to the clamp zone.** No coating or print on the inner face here. We will run 500 fittings of the cap on samples and inspect for marks (2.2) |
| Edge | Ground and arrised (pencil or C-edge). No chip over 0.5 mm |
| Temper | Fully tempered. Surface compression ≥ 69 MPa (the ASTM C1048 fully-tempered level; ASTM C1464 covers bent glass), or your EN 12150-1 or GB 15763.2 equivalent. Send polariscope or stress data, including the zone round the hole |
| Fragmentation | Your standard (EN 12150-1 or GB 15763.2). State the count you reach at 3.0 mm in a 50 × 50 mm square, **including one square at the hole**. EN 12150-1 is recalled as asking 15 particles for 3 mm against 40 for 4 to 12 mm [recalled K10 audit, VERIFY-NEXT 27]; state yours |
| Thermal shock | ΔT ≥ 180 K: heat, then quench in 15 to 20 °C water, no fracture. State your method. We repeat it 5 times on our samples (spec S4, whose "from 180 °C into a cold rinse" is only about 160 K: Issue 19) |
| Impact | State your ball-drop test (ball mass, height) [recalled K10 as 227 g or 500 g from 0.5 to 1.0 m, LOW] |
| Heat-soak (EN 14179-1) | Quote as an option. Advice differs: K11 and K12 favour heat-soaked lots; the K10 audit says nickel-sulphide breakage is rare at this mass and edge quality matters more |
| Frit | Lead- and cadmium-free graphite ceramic frit, **outer (convex) face only**: a 20 mm band round the hole (r 46 to 66), an 8 mm band at the edge (r 132 to 140), one alignment dot at the hole. Fired during tempering. Send a lead/cadmium test report on the frit. Run fragmentation and thermal shock on fritted samples: frit can lower the surface strength of the printed area [recalled K14: 30 to 50 %, LOW], and gasket G1 clamps on this band |
| Optical | No stones, bubbles or scratches visible at arm's length under diffuse light in the clear area (proposed; agree a limit sample) |
| Marking | None on the food (inner) side. Any fired mark (brand, maximum temperature, "not for oven" pictogram, K11 §12.6) on the outer face only, on the lead's decision |
| Rim (option) | Quote fitting our stepped rim with its steel trim band (6.2), or your own heat-stabilised platinum-silicone universal rim for 10, 11, 12 and 12.5 in pans for samples |
| Food contact | Declarations for the glass and the frit (US and EU 1935/2004) |
| In writing, please | The largest centre hole you have tempered in a 280 mm and a 300 mm dome. Do you accept Ø92 in Ø280 × 3.0 mm? If not, quote Ø300 × 3.0 mm with a Ø100 hole (lead D2 fallback) |
| Quantities | 5 to 10 samples, mostly 3.0 mm (and 3.2 mm if it is your stock); prices at 1k and 5k; MOQ; sample and production lead times; tooling if a new bending mould is needed. Targets: samples ≤ $30, production ≤ $3.5 at 1k (spec G1). `BOM_and_cost.md` carries $3.35 / $2.75 / $2.52 at 1k / 5k / 10k (recalled base, unverified change); the prototype sample lots RB-14 and RB-15 are budgeted at $420 each (5 pieces, set-up and courier) |
| Packing | Each piece in a rigid carton, edge protected |

Web anchors: stock 30 cm lids at about $1.10 to 1.30 with a steel rim; silicone-rim lids at $1.60 to 3.00 FOB at MOQ 1k to 2k, some of them smaller 20 to 24 cm lids [WEB P04]. No listing advertised a custom 100 to 110 mm centre hole, the sizes searched [WEB P04].

### 6.2 RFQ specification: silicone rim (and the small seals)

How to read this table: one row per requirement to send.

| Item | Specification |
|---|---|
| Part | Stepped universal rim for a Ø280 glass dome, permanently fitted. Seats for 10, 11, 12 and 12.5 in pans at r 128 / 139 / 149 / 158 mm, **all four on one seat plane** (the lid sits at the same height on every pan). Rim r about 124 to 166 mm (lid OD 332 mm). Send our rim section drawing |
| Profile (from our CAD) | A U-channel on the glass edge: a top lip from r 137 over the glass (1.2 mm thick at the glass edge, feathered to 0.3 mm), 1.2 mm round the ground edge, a 0.8 mm grip layer under the glass from r 124 to the edge. A **seal fin** under the glass for the 10 in pan: outer face r 131, about 13 mm tall, 2.4 mm thick at the root tapering to 1.2 mm at the foot, 1.4 mm foot. An outer land on the seat plane for the 11, 12 and 12.5 in seats, with a locating rib inside each seat (2.0 mm tall, 1.0 mm tip, 30° lead-in; 1.5 mm on the 10 in seat). A 1.1 mm brim that carries the steel trim band, ending in an R2 bullnose at r 166. A land plate 1.2 mm under the glass edge, with the corner block cored from inside |
| Material | Platinum-cure silicone, heat-stabilised: state continuous and intermittent ratings; we need ≥ 250 °C intermittent. 55 ± 5 Shore A. **No peroxide cure.** We ask for **liquid silicone rubber (LSR)** for the seals of this product, the rim included (lead 9.8; Issue 15) |
| Process | **Quote both:** (a) LSR injection, one cavity; (b) compression moulding of a platinum-cure high-consistency silicone (HCR), one cavity. Flash and vents off the four seat faces, the U-channel lips and the band's bead; vent the fin tip. `BOM_and_cost.md` carries a $3,500 compression tool ($1,500 bridge); an LSR tool for a ring this size is recalled at $15k to 40k [recalled K10, LOW]; K12: LSR pays back only above about 20,000 to 50,000 a year |
| Colour and finish | Warm grey, matte. Colour plaque to approve. Expect slow darkening at the pan seat (K12) |
| Post-cure | ≥ 4 h at 200 °C. Send the record per lot |
| Glass fit | Stretch or press fit, **no adhesive, no overmoulding onto the glass** (K10). Quote your groove interference. Advice differs: K10 suggests a groove 1 to 2 % smaller than the glass OD; K09 asks 4 to 5 % pre-stretch and at least 8 mm of glass engaged. Proposed: hot pull-off test after heat ageing (K09 §6) |
| Trim band (baseline) | Our 304 band: a flat ring 0.3 × 5 mm at r 157.4 to 162.4, brushed #4, held by **a rolled edge over a bead moulded on the rim, no adhesive** (lead 9.8, 12.3 item 6). Quote: (a) fitting our band and closing its edge over your bead on a fixture; (b) the bead's size for a cold interference of 0.2 to 0.3 mm in the curl (proposed); (c) a thin silicone lip over the band's inner edge (proposed; Issue 7). Also quote the all-silicone variant: its brim needs more stiffness without the band (Issue 16) |
| Tests | Hardness; the seat plane and every seat (proposed ±0.5 mm); the fin free of voids (section a sample); compression set at 200 °C (proposed: ASTM D395 method B); band hold (pull-off) after heat ageing at 200 °C (proposed); 300 dishwasher cycles on a sample with the trim band (spec S4: the band stays on its rolled edge, no corrosion, no trapped water) |
| Food contact | FDA 21 CFR 177.2600 extraction and LFGB (BfR XV volatiles ≤ 0.5 %, taste and odour) reports **for this colour**. Test at the worst-case temperature: a rim on a searing pan can pass 200 to 230 °C (K11 §5.4). REACH: D4, D5, D6 below 0.1 %. PAH ≤ 1 mg/kg if carbon black is used. No PFAS |
| Small seals, same RFQ | G1 and G2: **LSR**, platinum-cure 50A, **1.5 to 2 mm**, conical to the 15.5 to 19° glass slope at r 46 to 56 (lead 9.8). G3: LSR lip ring, r 36.0 to 37.4, for the deck (it sits on the hub's well rim). If the cartridge seals become separate rings (Issue 8): G4 chimney lip ring (0.4 mm interference in a Ø70.4 bore) and G5 skirt bead ring in LSR, sized to our cap drawing. No check-skirt. Same food-contact reports |
| Quantities | Samples; 1k, 3k, 5k; MOQ; lead time; tool ownership in writing. `BOM_and_cost.md` carries $2.69 for the rim and $0.37 for G1 and G2 at 1k [unverified]; trim-band fitting is in the rim line |

**Prototype.** The first prototype uses a donor all-silicone universal rim (lead §8.4); the donor lids seen fit 10 to 12 in pans [WEB P04]. Cast the 12.5 in seat ring in a printed mould (lead 9.7; RB-24) with a casting silicone on its maker's food-safe list, such as Smooth-On SORTA-Clear 37 (RA-34) or Smooth-Sil 940 (21 CFR 177.2600(e) when properly post-cured) [WEB P04]. Post-cure as the maker says before any food contact.

### 6.3 RFQ specification: filter cartridge

How to read this table: one row per requirement to send; section 2.2 explains each piece.

| Item | Specification |
|---|---|
| Part | Single replaceable cartridge: a **flat round mini-pleat disc with up-flow**, potted into a comb frame and to an ember-orange cap. The cap's top is the floor of our air-wash slot and ends in a **nozzle lip with 12 ribs that touch our glass**; its chimney carries a carbon honeycomb plug, three bayonet ears and a lip seal. The frame's lower outer edge **seals on a steel ledge** in our basket, so there is no gap round the filter. The whole dirty-to-clean boundary is inside the part: the cap, the chimney and the perimeter potting. Send our cartridge drawing and half-section |
| Pleat pack | Straight parallel pleats. **Pleat field Ø138 mm in a Ø146 frame.** Pleat depth 10 mm (z −21 to −31). Pitch 2.5 mm, about 55 pleats, mouths about 1.4 mm. Media in the field **about 0.108 m²** (our CAD); our airflow model assumes 0.102 m² net after a 1.5 mm potting band and the comb teeth: **tell us your net usable area**. Flow from below, up through the pack; the dirty face is the underside. Media velocity at our Medium flow about 3.9 cm/s on the net area at room temperature, 5.0 cm/s on the hot gas |
| Pleat spacing | Moulded combs in the frame; **no hot-melt beads** (lead 9.2). Our CAD has two comb ribs (1.4 × 1.0 mm) on the dirty face. Tell us where your combs go; we prefer support on both faces. Show that the pack holds its pleat spacing at 570 Pa, twice our highest working pressure (the fan's static pressure at High with the filter due, 283 Pa, `v2_fix.md`) (proposed) |
| Media | Wet-laid glass microfibre, F9/E10-low grade, laminated between two PET spunbond scrims (0.55 mm total). Flat-sheet Δp 40 to 50 Pa at 5.3 cm/s. Report efficiency at 0.3 µm and 5.3 cm/s **both charged and after IPA discharge** (ISO 16890-4 or EN 1822-5 style); MPPS ≥ 70 % mechanical. Binder type, its temperature rating (≥ 120 °C) and its wet strength. **No fluorochemical finish, no antimicrobial treatment.** State fibre-shedding behaviour |
| Pack pressure | Media + pleat channels about 37 Pa at 4.0 L/s on a cold bench in our model (`v2_fix.md`); proposed acceptance ≤ 41 Pa (the same 10 % margin as before; spec F1 sets the final limit); measured on our fixture |
| Potting | Polyurethane or silicone **rated 140 °C or more in service** (lead 9.2). Our CAD leaves a **0.9 mm ring** between the pleat field and the frame wall, over the full 10 mm depth: tell us your minimum gap (Issue 13). Name the grade and show the rating: filter-grade 2-part PU is recalled at 80 to 110 °C (some 120 °C) [recalled K06 A4]; reactive PUR end-cap adhesives exist but no service rating was found [WEB P02]. Silicone: neutral- or addition-cure only, never acetoxy (K06). It must seal every cut pleat end and join the frame to the cap skirt. PP is hard to bond: say how you key or treat it. State the embed depth, the cure schedule, any cure inhibition by the media, and the potting mass |
| Frame | Ø146 ring (r 72.0 to 73.0), 10 mm tall, 1.0 mm bottom flange from r 66, two comb ribs; PP-GF30 as our baseline, same tool family as the cap. **Also quote a flame-retardant grade (non-halogen, non-PFAS) and a stainless frame** (lead 9.8): the test lab decides which we need. **The bottom outer edge is a sealing edge** on our 0.4 mm steel ledge: square, flat to ±0.1 mm (proposed), no flash, no gate vestige |
| Carbon | Extruded activated-carbon honeycomb, coconut-shell base, 200 cpsi, **Ø66 × 22 mm**, about 26 g at 0.35 g/cm³. Certify the carbon fraction and CTC ≥ 60 % or iodine number ≥ 1,000 mg/g (K06 A8). Water-resistant grade. Seal its skin to the chimney wall with the potting silicone. No loose fines. Send a UN self-heating (N.4) test statement so that refills ship as ordinary goods (K11 §3.1) |
| Cap and chimney | PP-GF30, heat-deflection ≥ 140 °C at 0.45 MPa (we prefer ≥ 150 °C, Issue 12), heat-stabilised, food-contact grade (the cap's top is a drip-back surface, 1.3); rated 120 °C continuous (lead 9.4). One moulding: **cone** from (r 42, z −13.5) to (r 74, z −17.9), raised to z −12.7 inside r 40, wall 1.2 mm; **nozzle lip** at r 76 with its crest 2.0 mm below our glass; **12 ribs**, 1.0 mm wide, r 72.5 to 76, 2.04 mm tall at the lip (proposed ±0.1 mm), tips rounded about R0.3 to 0.5 with no exposed fibre (2.2); skirt r 72.0 to 73.2 down to z −21 with the G5 bead outside; **flared chimney mouth** underneath giving 15.0 cm² at r 33; chimney r 33.5 to 35.0, z −13.75 to +8.25; 3 bayonet ears (r 36, 8° wide) for L-slots with a 20° turn and a 1.5 mm ramp; 6 landing pads for our nut posts at r 58; hook features and a key for the basket on the skirt (to be drawn, Issue 9). Ember-orange colour plaque. State the UL 94 class |
| Ribs and the bayonet (please answer) | (1) The posts at r 58 set the cap's height and the ribs at r 76 touch the glass (Issue 5): propose how the cap takes up a glass waviness of 0.5 to 1 mm at r 76 without lifting off the posts or opening the nozzle. (2) Can the ribs reach the glass only in the last 3 to 5° of the bayonet turn? (3) Can the rib height be set by an exchangeable insert, for **a spare cap variant with a 1.5 mm nozzle** (ribs 0.5 mm lower; lead 12.2 item 4)? Quote 20 of those caps |
| Seals | G4 chimney lip (0.4 mm interference in a Ø70.4 bore) and G5 bead on the skirt (r 73.21 to 73.62 against our basket at r 73.65). **LSR, not TPE** (lead 9.8). LSR does not bond to PP, and LSR moulds run hot [recalled, general practice]: quote (a) separate LSR rings in moulded grooves and (b) two-shot moulding with a mechanical lock, and tell us how you keep the cap from distorting. State the grade, its oil resistance and temperature rating (we need 150 °C survival). Option: a thin LSR bead on the frame's bottom edge in the same shot (2.2) |
| Magnet | N42SH (150 °C), mechanically captured in the chimney rim; coated. Size per our drawing |
| Temperature | Electric and induction, gas entering the dirty face: about **63 to 80 °C continuous** (High to Low; 72 °C at Medium), 80 °C at Medium and 89 °C at Low over a 260 °C searing pan (our airflow model with the warm intake air, `v2_fix.md`). Gas: to be measured (model estimate about 91 °C at Medium, LOW confidence). Fan-off soak 85 °C; abuse 120 to 130 °C with a hot steel flange 4.65 mm under the dirty face. **Survival: 150 °C with no deformation** (spec R12, S2); proposed test: 30 minutes, no odour afterwards. Tell us how the media and potting behave wet |
| Tests, each lot | 100 % Δp at our reference cold flow on our fixture. Proposed acceptance ±10 % of nominal: the "filter due" estimate is ±15 % (F3), so cartridge-to-cartridge scatter must be well below it. Plus: 100 % rib-height and frame-edge gauge; a bypass test by particle counts per lot (the cut pleat ends and the frame joint); dimensions (cone profile, lip crest, chimney OD); mass; odour (60 °C, 1 h); magnet field. Proposed type test: K09's oven test on a cartridge loaded with 10 to 20 g of used oil at 140 °C, core not above oven temperature (K11 hazard 16) |
| Packing | Individual barrier foil pouch, heat-sealed, lot code; 3-pack box. State the shelf life |
| Documents | Food-contact declarations for the cap (including the orange colourant), frame, seals and potting (K11); RoHS, REACH, no-PFAS statements; media flammability statement (UL 900 or equivalent, K06) |
| Quantities and price | Samples (P02 saw OEM round H13 + carbon cartridges at MOQ about 100, listing band $2.98 to 4.50 [WEB P02]; our sample budget RB-13 is $400 for about 20 pieces with freight); 1k, 3k, 5k, 10k. `BOM_and_cost.md` builds the disc up to **$2.95 / $2.32 / $2.09 at 1k / 5k / 10k** [unverified], above the spec's R10 target of ≤ $2.5 and ≤ $1.8 (Issue 18). K06 A8 expects $2.5 to 5 at 1k plus $1 to 3 for the honeycomb [recalled]. Tooling in `BOM_and_cost.md` 6.1 [unverified]: cap, chimney and frame family $8,000; two-shot seal over-mould $3,000; honeycomb die $2,000; round-cut, comb-loading and potting fixtures $2,000 |

**Prototype cartridges** (lead 9.2): 4.6. Use the cut discs for fit, flow and pressure; their media may be a charged synthetic, so efficiency comes from glass sheets (spec F1).

### 6.4 RFQ specification: stepped basket, trim band and inlet guard (stamping house)

How to read this table: one row per requirement to send; section 2.1 explains the basket and 2.5 the trim band.

| Item | Specification |
|---|---|
| Basket: material | 0.35 mm 304 (or 316) 2B, no stiffening bead. Mill certificate per lot |
| Basket: form | One drawn part (one or two draws, about 24 mm deep on Ø148; bend radii about 0.4 mm). **Drum** Ø148 outside, solid, from the flange up to a **rolled rim** (tube r 0.7, top at z −19.4; tell us whether the curl drains, 5.3). **Flange** r 50 to r 74, solid, falling **1.0 mm outward** (2.4°), no lip at r 50; quote its flatness. **Perforated cone** from (r 50, z −36) to (r 41, z −43): 38° from horizontal, 11.4 mm along the slope. **Drip dish** Ø82, flat and solid; underside at z −43 (the lowest point). Drum-to-flange corner R1.0. Hook features to clip onto our cartridge cap (drawing to follow, Issue 9) |
| Basket: perforation | **R1.5 T2.0** (1.5 mm holes on a 2.0 mm, 60° staggered pitch), **5 rows, 717 holes, 12.67 cm² open**, on the cone only; lowest hole edge 1.0 mm or more above the dish floor, highest 0.9 mm or more below the bend. **Quote both routes** (lead 12.3 item 12): **(A) holes cut after forming** (laser on a rotary or 5-axis head; our costed baseline), and **(B) a flat blank perforated before forming** (flat-bed laser or a perforating die), with your price, tooling and a measured sample for each. **Limits for either route:** open area 12.0 cm² or more after forming; no hole longer than 2.0 mm in any direction; **no burr on the food side** (the outside of the cone, which faces the pan), and the inside deburred smooth as well (proposed: burr 0.05 mm or less on either face; Issue 4). Tell us how you measure the open area and the hole length on the formed part |
| Basket: ledge ring | Flat ring r 72.6 to 73.65, 0.4 mm 304, laser-stitched inside the drum with its sealing face at z −31.05. Our cartridge frame sits on it: quote its flatness (we propose ±0.1 mm) and how you keep the weld from distorting it |
| Basket: flame-trap sleeve | Two layers of 40 × 40 mesh 304 cloth, 0.18 mm wire (0.455 mm opening), formed as one cone ring that lines the inside of the cone and covers every hole (mesh face 28.7 cm²). **Quote two fixings:** (a) a continuous laser seam along both edges, fusing the cut edges (our preference, Issue 1); (b) tack welds on the solid margins. No loose wire end. Keep the lower edge as close to our drawing as you can and no lower |
| Basket: finish | Glass-bead blast, weld (ledge ring and sleeve), electropolish, passivate (ASTM A967, citric), in that order (lead 9.8). Rinse the mesh crevice with flowing water and dry warm. Send the passivation record per lot |
| Basket: tests | Hole count and open area by camera, hole length and burr on every sample and per lot; flange and ledge flatness; hook snap-on and pull-off force on our golden cartridge (values from the pilot); frame-on-ledge contact (a 0.1 mm feeler does not enter); weld pull on a sample; salt or humidity spot check; one metal-release test on the finished basket (table 1.3); 300 dishwasher cycles (S4); dent check (a drop onto a counter) |
| Trim band | 304, 0.3 mm, pre-brushed #4: **a flat ring 0.3 × 5 mm at r 157.4 to 162.4** (lead 12.3 item 6), made by rolling a strip edgewise, butt-welding, flattening and brushing (our costed route); quote also blanking or spinning if you prefer. The outer edge is to be **rolled over a bead moulded on our silicone rim** (lead 9.8; the curl's size follows from the rim quote, Issue 7). State the flatness you hold. Passivate after forming |
| Inlet guard | 0.5 mm perforated 304, Ø4 holes on a 4.8 mm hexagonal pitch, 63 % open; disc r 36.95; a flat land and a clip for our 170 °C thermostat |
| Quantities and price | Samples of the basket by both routes; 1k, 3k, 5k; tooling and ownership. `BOM_and_cost.md` carries the basket at $3.88 / $3.29 / $3.06 at 1k / 5k / 10k (route A), the sleeve at $0.54 / $0.42 / $0.38, the trim band at $0.90 / $0.68 / $0.60, and the guard with its felt at $0.45 at 1k; tooling: basket dies and fixtures $9,500, sleeve fixture $1,000, trim-band tools $2,500, guard die $1,500 [all unverified]. Route B could save about $1.10 (flat-bed laser) to $1.37 (a perforating die, +$8,000 of tooling) a basket at 1k (`BOM_and_cost.md` 4.2) |

### 6.5 RFQ specification: the drum mouldings (lower drum and cap band)

How to read this table: one row per requirement to send; section 2.3 explains each point.

| Item | Specification |
|---|---|
| Parts | Two injection mouldings that together make a Ø123 × 27 mm drum, with one outlet seam round it. **Lower drum:** a cup from its bottom edge (z +0.3) up to the seam's lower lip (z +18.45): skirt 1.5 mm with an inner chamfer at the bottom edge, a deck plate (underside z +9.5 inside r 38.5 and +10.2 outside; top z +11.5), a bellmouth (throat r 26, R5 lip, tip z +16.0), mounts for a small circuit board, a thermostat and a sensor, and 3 bayonet hooks (black PPS). **Cap band:** the top skin (1.5 mm, R4 top edge, 0.5 mm crown) down to the seam's upper wall at z +23.0, a motor boss, and 4 struts across the seam. Send our drawings and half-section |
| The seam | A passage **30° above horizontal (−3° / +3°)**, 6.5 mm long, 3.72 mm wide square to the flow, opening on the drum face from z +18.45 to +23.0; **13.0 to 14.0 cm² net** of the struts (ours: 13.48 cm²). Struts: 4, 1.2 mm wide, at 23 / 107 / 197 / 289°, recessed 2 mm from the face, leaning 30° with the swirl |
| Questions on the seam angle | What angle tolerance can you hold on the passage, given the lower drum's lip is the free rim of a glass-filled cup? How will you measure it (we propose eight positions per first article)? Propose the joint between the two parts: we want a hard axial stop that holds the passage width to ±0.15 mm (proposed) |
| **Sharp lower lip** | A 1.5 mm wall normal to the passage; **outer edge radius 0.2 mm or less; no chamfer or round on the drum face below the seam** (lead 12.1 item 1). We expect the edge on the parting line. Please answer: flash you can guarantee there (we propose 0.05 mm or less); steel and hardness of the shut-off (a hardened, replaceable insert?); shots before the edge needs service; venting so the lip fills sharp; how the edge stands up to a 0.9 m drop of the finished drum (sample test) |
| **Strut ends** | The end faces of the four struts are drawn in the mould-pull direction (vertical), so we expect the cap band to need **no lifters** (lead 12.3 item 10). Confirm, and quote the tool with and without lifters. State the draft the struts' end faces need with the fine texture below |
| Colour and texture | **Graphite body colour moulded in; no paint** (lead 12.3 item 11). Outer drum faces VDI 24 to 27. **Passage walls and struts: a fine matte texture** (we propose VDI 18 to 21) so the seam reads dark and not glossy. Also quote, as an option only, a masked matte-black spray of the passage for a light body colour |
| Draft on the drum face | 1.5 to 2.5° for VDI 24 to 27 (K14), or about 1° with a finer texture: tell us which, and the resulting radius of the lower drum's bottom edge |
| Material | Lower drum: PBT-GF30, UL 94 V-0 at the moulded thickness, non-PFAS grade, no PTFE anti-drip, with the resin maker's written statement; also quote PPS-GF40. Cap band: PBT-GF20, the same V-0 and non-PFAS conditions. Rated for 120 °C continuous service (lead 9.4). UL cards with the quote |
| Tests | First-article report with the seam angle and width at eight positions, the net open area, the lip edge radius (section or optical) and the running-gap stack with our fan; colour and texture plaques; a drop test of an assembled drum (3 × 0.9 m) with the lip inspected afterwards |
| Quantities and price | 1k, 3k, 5k, 10k; tooling and ownership. `BOM_and_cost.md` carries the lower drum at $1.01 and the cap band at $1.13 at 1k; tools $9,500 and $9,000 (the cap band's includes about $2k for four lifters, kept as an allowance until you confirm), bridge tools $4,000 and $4,500, plus $500 of masking fixtures for the spray option [all unverified] |

The hub and nut (PPS-GF40) and the head family follow 5.2; their requests can use the same format.

---

## 7. Compliance checklist: US launch first, EU later

**Everything in this section comes from K11, a knowledge report written without web access, and its audit. Every row is to be verified with a test lab or counsel before spending.** Costs are recalled quote ranges [K11 §10, LOW]. How to read this table: one row per compliance item, with what it is, why it applies, what it costs, what to do now, and the check.

| # | Item | What it is | Why it applies to PanHalo | Rough cost and time | Action now | Check |
|---|---|---|---|---|---|---|
| 1 | **Lithium cell and pack** | Cell: UL 1642, IEC 62133-2 and a UN 38.3 test summary from the cell maker. Pack: UN 38.3 and IEC 62133-2 on the finished pack | One 10.8 Wh Li-ion cell in a product that sits over a stove. This is the first thing every lab, insurer and marketplace looks at (K11 §0.3) | Stock certified pack: $0. Custom pack: UN 38.3 $0.8k to 8k and IEC 62133-2 $1k to 8k (Asia to US lab), 4 to 8 weeks, 16 to 24 packs plus 20 to 40 cells consumed | Pack-house RFQ requiring both reports, a label with Wh, protection rated 5 A or more (lead 9.5), a keyed connector rated 3 A or more (lead 9.6) and shipment at ≤ 30 % charge. Keep the keyed pack behind a service cover that opens with a common tool (EU Art. 11 from 18 Feb 2027; the US loose-cell concern) | Verify with a test lab or counsel before spending |
| 2 | **Appliance safety** | US: UL 507 (fans and hoods) with UL 2595 battery requirements, through a Nationally Recognised Testing Laboratory (NRTL). International: IEC 60335-1 Annex B with IEC 60335-2-31 (cooking fume extractors) | No US law requires a listing for a 5 V battery appliance, but Amazon, retailers and insurers do (K11 §2.1). A lab will run normal heating, abnormal (locked rotor, blocked filter, fan off on a boiling pan), finger probe, 0.9 m drops, spill and marking tests (K11 §2.3) | Preliminary design review $1.5k to 4k, 1 to 3 weeks. One-off test report $5k to 10k ($2.5k to 6k in Asia), 4 to 8 weeks. US + Canada listing $12k to 25k, 8 to 14 weeks, plus $2k to 4k a year upkeep. Expect one failure: plan 4 to 6 more weeks | Ask three labs to quote with K11's identity sentence ("battery-operated household cooking-fume extractor, lid type; Class III..."). Book the design review before tooling, and ask it three questions: the cartridge frame (flame-retardant or metal) and the light guide's flammability class (lead 9.8), and whether the drum seam's sharp lower lip (edge radius 0.2 mm or less) passes their sharp-edge check (2.3). Run K11 §13.3 pre-compliance tests on every revision | Verify with a test lab or counsel before spending |
| 3 | **EMC** | US: FCC Part 15 Subpart B, Class B, Supplier's Declaration of Conformity. Canada: ICES-003 statement. EU: EN IEC 55014-1 and -2 | A microcontroller, a boost converter and a motor driver are a "digital device". The appliance exemption (47 CFR 15.103(d)) probably applies, but Amazon and the EU need the test anyway (K11 §2.4) | Pre-scan $0.5k to 1.5k, 1 day. FCC Class B test and report $1.5k to 3.5k, 1 to 2 weeks. EU EMC $2.5k to 6k ($0.8k to 2k in Asia), 2 to 3 weeks | No radio, ever. Test charging (through a USB adapter) and running. The boost and driver now sit on the deck board with the battery current running up the flex: pre-scan the first in-head board early. A US responsible party; the FCC statement in the manual | Verify with a test lab or counsel before spending |
| 4 | **Battery-charger energy (US)** | DOE standard for consumer battery chargers (10 CFR 430.32(z)); certification in DOE's online system before distribution | The charger is built into a USB-charged product (K11 §2.5.4). Estimated use with the linear charger is well under the limit (about 0.7 to 1.8 kWh a year against 4.5) | Self-test $0; lab $0.8k to 2.5k, 1 week. Canada: a third-party verification mark is likely | Design rule: under 100 mW idle at the USB port. Measure in the pilot | Verify with a test lab or counsel before spending |
| 5 | **California air-cleaner rule (CARB)** | Certification of "indoor air cleaning devices"; mechanical-only devices need UL 507 certification plus a CARB application | Applicability to a filtering lid is unclear (K11 §2.5.1, LOW) | Inquiry free. If it applies: the NRTL certification moves before the first California sale | Email CARB for a written answer during the pilot. Never say "air purifier", "air cleaner" or "CADR" | Verify with a test lab or counsel before spending |
| 6 | **Food contact** | US: FDA 21 CFR sections by material; no pre-market approval. EU: Regulation 1935/2004, plastics Regulation 10/2011, national silicone rules, Council of Europe metals guide, bisphenol-A ban 2024/3190 | Everything inside the dome can drip back into the pan; the cartridge cap's top drips clean condensate into the pan with the fan off (lead 12.3 item 8); the rest of the cartridge drains into the basket (table 1.3) | Each test $150 to 700, 7 to 10 working days. US set $0.5k to 2k; EU set $1k to 3k | Collect declarations now (table 1.3), including the cartridge potting compound, the orange cap colourant and the LSR seals. Order the cheap tests on production-material parts before the first sale | Verify with a test lab or counsel before spending |
| 7 | **Chemical disclosure and restrictions** | California Prop 65; California AB 1200 cookware disclosure; state PFAS cookware laws (Minnesota since 2025; Maine and Colorado 2026; Connecticut labelling 1 July 2026 and ban 2028; Rhode Island 2027; Vermont date doubtful; New Mexico phased) and Minnesota's PFAS reporting; US TSCA bans on PIP (3:1) and decaBDE in articles; EU RoHS, REACH, POPs | A cookware item with a stainless and silicone food zone, a cable and V-0 plastics. The Li-ion cell contains PVDF, so the product can never be called "PFAS-free" (K11 §2.7) | AB 1200 page $0. Chemical screens $0.3k to 1.2k (US). RoHS XRF $0.3k to 1.5k per bill of materials; REACH screen $0.2k to 0.5k per sample. An attorney's view on the cell and the state PFAS laws (cost unknown) | Put Prop 65 limits (lead ≤ 90 to 100 ppm, listed phthalates < 0.1 %, no bisphenol A) and the no-PFAS rule into every supplier specification. Publish the disclosure page before California sales | Verify with a test lab or counsel before spending |
| 8 | **Labelling and instructions** | Puck: brand, model, serial and date code; "5 V DC, 1 A"; "Li-ion 3.6 V, 3000 mAh, 10.8 Wh"; Class III, do-not-immerse and read-the-manual symbols; maker and country of origin (inside the battery access). Pack label with Wh. Box: UN3481 mark, contents, pan sizes, disclosure link. Manual: K11 §12.6's nine-point list | Federal origin marking, FCC statement, lithium shipping and lab requirements; Canada bilingual; EU: CE, crossed-out bin (product and battery), Triman (France), EU responsible person, food-contact symbol, translations | Design time; laser marking in the unit cost. Canada bilingual pack $0.5k to 3k. EU translations $0.8k to 2.5k | Symbols, not words, on the product (one design for every market). Laser-etched or moulded marks to pass the rub test. The manual carries the hob wording of row 9 | Verify with a test lab or counsel before spending |
| 9 | **Crowdfunding platform and advertising rules** | Kickstarter: a working prototype, no photorealistic renders, an honest risks section, no health claims, disclosure of AI-generated images; fees 5 % plus about 3 % + $0.20 per pledge. FTC: substantiate claims before you make them | A hardware campaign with performance claims. The AI-edited "black rim" image may not be shown as the product (K11 §7.2) | Claims evidence $0.3k in-house up to $8k for one third-party run; third-party performance and noise tests $5k to 15k | No V2 images or specifics before the provisional (lead §6). Use only measured, typical numbers with the method: smoke "about 65 to 85 % of smoke mass per pass", odour "about half per pass" (lead §6). Hobs: "simulated for induction, ceramic and electric hobs only" until the gas test (lead 12.1 item 4). The air-wash keeping the glass clean, and the dome being cleared, are simulation results until Rev A measures them (A2, A6): no "clean glass" or "no steaming" promise before then. Never "HEPA", "smokeless", "eliminates", "UL listed" before it is, or "FDA approved". Word the $1 reservation as a refundable deposit with no delivery date | Verify with a test lab or counsel before spending |
| 10 | **Shipping lithium products** | UN3481 "lithium-ion batteries contained in equipment"; IATA PI 967 Section II (air); 49 CFR 173.185(c) (US ground); a UN 38.3 test summary for the exact pack; the lithium mark on packages (single parcels with ≤ 2 batteries are excepted); ≤ 30 % charge recommended by air from 2026 | Every unit ships with a 10.8 Wh cell, under the 20 Wh cell limit by a factor of 1.85 | Labels $15 to 30 a roll; cartons $20 to 100 at pilot scale. Transit test (ISTA 3A) $0.8k to 2k, 1 week | Hardware ship mode (wake on USB); pack at ≤ 30 % charge. UN3481 mark on every box. Check the carrier's lithium page before the first shipment. Spare packs ground-only (UN3480). Damaged batteries never by air. Carbon refills: get the self-heating statement | Verify with a test lab or counsel before spending |
| 11 | **CPSC reporting, incident log, insurance** | CPSC §15(b): report within 24 hours of information that a product could create a substantial hazard; Health Canada within 2 days. Product-liability insurance | Applies from the first unit handed out, pilot units included (K11 §2.8) | Log $0. Insurance about $0.6k to 2.5k a year (small pilot policy), $2k to 6k for $1M/$2M, $3k to 10k at Kickstarter scale. Read for lithium exclusions | Serial numbers on every unit and pack lot; an incident log; a named person who decides on reports; insurance before the first unit leaves your hands | Verify with a test lab or counsel before spending |
| 12 | **EU later** | General Product Safety Regulation (EU responsible person, risk file); Machinery Directive, replaced by the Machinery Regulation from 20 Jan 2027 (a battery appliance with a motor is below the Low Voltage Directive); Battery Regulation 2023/1542 (label since 18 Aug 2026; user-replaceable battery from 18 Feb 2027; spares 5 years); WEEE, battery and packaging registrations in each country | Any EU sale | EU/UK add-on $12.2k to 34k: CB report $4k to 10k, EU EMC $1.5k to 4k (less than row 3 because it is bundled with the NRTL project), food-contact $1k to 3k, RoHS/REACH file $1k to 3k, representative $0.4k to 1.5k a year, registrations in 2 to 4 countries $2k to 6k, translations $0.8k to 2.5k, EU and UK design and trademark filings $1.5k to 4k | Do not open "ships to all of Europe" on Kickstarter. Pick 2 or 3 countries, or use an importer that carries the registrations (K11 §5.7). The UK is the cheap third market | Verify with a test lab or counsel before spending |

**Spend by stage** (K11 §11.2, recalled, LOW). Verify with a test lab or counsel before spending. How to read this table: the compliance spend at each stage of the launch.

| Stage | Range (USD) | Lean but responsible (USD) |
|---|---|---|
| Pilot, 25 to 50 units, friends and family | $1.3k to 8.7k | |
| 300 units direct, US | $7.3k to 40.7k | $12k to 20k |
| Kickstarter scale, US + Canada | $36.6k to 98.5k (about $12 to 33 a unit at 3,000) | $40k to 50k |
| EU / UK add-on | $12.2k to 34k | |

---

## 8. IP note

This is an engineer's summary for a patent attorney. **It is not legal advice.** Verify every fact, date and fee below with the attorney before filing or spending.

### 8.1 What the research found

How to read this table: one row per document or fact, with its source.

| Item | Facts | Source |
|---|---|---|
| **US 6,997,975 B2**, "Universal pan lid absorbing and filtering steam and smell" | Italian priority 30 Aug 2002; US filed 20 Aug 2003; granted 14 Feb 2006. **Expired:** R02 gives fee-related expiry with an adjusted date of 28 Jan 2024; R01 says the 20-year term ended Aug 2023. Either way, expired. Discloses: a universal lid with a tempered-glass flat and a central opening; a filter in a chamber in the knob; a battery suction fan in the knob; coconut activated charcoal; a filter that changes colour at saturation; concentric steps for several pan sizes; a two-shell knob for filter access | [WEB R01, R02; patent record from search extracts] |
| **US 12,185,869 B2**, "Cooking vessel lid and fan system" | Filed 16 Nov 2020; granted 7 Jan 2025; presumed in force. The specification describes a lid with an internal fan near the centre, below the handle, drawing air away from the vessel interior, a vent system, an internal power source and a switch, for cooling food. **Claims not retrieved** | [WEB R01] |
| Other documents to check | US 2024/0268600 A1 (passive lid directing smoke to a hood, pending); US 12,446,729 B2 and US 12,042,092 B2 (adjacent titles, contents not retrieved); any filings by Oilvent's maker (none found) | [WEB R01 §8] |
| The V1 landing page | Public since about 12 March 2026. The date comes from a screenshot file name, so first publication may be earlier. The US one-year grace period for what it showed ends about **12 March 2027**. Most other countries have no grace period, so V1 features are probably already unprotectable there. After that date the V1 page also becomes prior art against V2 claims in the US (K11 audit) | `reference/chat_summary_*`, K11 §9.1, R01 §8.4 |
| The lead's rule | Do not publish V2 specifics before a provisional is filed. An attorney must read the claims of US 12,185,869 B2 | Lead §6 |

### 8.2 What it means (engineer's reading)

- The basic idea is free to use and cannot be patented by anyone: a glass lid with a central opening, a filter and a battery fan in the knob, carbon, a saturation indicator, a stepped universal rim.
- Possibly protectable, if novel in detail (R01 §8.4, K11 §9.1):
  - the fresh-air path through the hub annulus and the radial air-wash slot under the glass, whose floor is the cartridge cap, ending in a nozzle lip whose ribs touch the glass and set the gap;
  - the stepped basket whose only fume entry is a perforated cone low and close to the axis, under a solid flange that drains away from it, with the filter frame sealing on a ledge inside the basket;
  - the cartridge that carries the whole dirty-to-clean boundary and the bayonet, loaded from below with the basket hooked onto it: a flat up-flow mini-pleat disc whose grease drains onto the flange and dish;
  - the single outlet seam aimed 30° upward with a sharp lower lip, above an open shadow-gap inlet;
  - the cell-in-the-grip-head thermal layout, with the fan's power stage on a deck board in the drum and the battery-rail switch at the head end;
  - the hardware fail-safe chain (thermostat, battery-rail switch, cartridge interlock);
  - the weight-locked bayonet;
  - the look (design patents on the lid, the puck and the cartridge).
- The RFQs in section 6 describe several of these features to suppliers.

### 8.3 Questions for the patent attorney

1. Do the independent claims of US 12,185,869 B2 read on V2 as specified: a central fan module drawing from under a lid, an internal battery, a switch, vents? Is a freedom-to-operate letter warranted (K11: about $2k to 5k [LOW])?
2. What exactly did the V1 page disclose, and when was it first public (Carrd history, social posts, class or competition presentations, supplier emails without an NDA)? Does that set a 12 March 2027, or earlier, US deadline? Which V1 features are still claimable?
3. Can this week's RFQs (glass, rim and seals, cartridge, basket and trim band, drum mouldings, fan) go out before a provisional is filed? Under which agreement (an NNN for Chinese factories)? With how little drawing?
4. Which V2 features in 8.2 are worth claiming over Stefanoni and the other art? How should the provisional be drafted so it supports later claims: drawings, alternatives (radial and flat cartridges; basket entries as a band, an outboard cone and an inboard cone; seam angles; a hole ring in the glass), ranges, simulation and test data?
5. Design applications for the lid, the puck and the cartridge (the cartridge design deters copy refills, since a warranty cannot): file now or at first showing? A China design within 6 months of the US filing?
6. Inventorship and ownership:
   - AI tools assisted the design. Keep dated notes of the founder's own decisions, and say so to the attorney (K11 §9.4).
   - Does Yale claim any interest? Get it in writing.
   - Anyone who contributed a claimed feature must assign their rights.
   - Form an LLC and assign the IP to it before the first unit leaves your hands.
7. Trademark: is PANHALO clear in classes 11 and 21 ("HALO" is crowded)? Are the feature names (Halo, AirWash) usable? When should the mark be filed in China (first-to-file) relative to sending drawings to factories?
8. Is the $1 VIP reservation an "offer for sale" that starts the on-sale clock?
9. Micro-entity eligibility and current USPTO fees: K11 recalls a $65 provisional for a micro entity; the design fee is uncertain ($220 to 260).

### 8.4 Rough costs (K11 §9, recalled, LOW; verify with the attorney)

How to read this table: one row per filing or opinion, with its rough cost.

| Item | Cost (USD) |
|---|---|
| Provisional | USPTO $65 micro / $130 small; up to about $4k attorney-reviewed |
| Non-provisional (due 12 months after the provisional) | About $400 micro / $800 small in fees; attorney $8k to 15k |
| Freedom-to-operate letter, if the claim chart calls for one | $2k to 5k |
| US design patent, with drawings | $0.7k to 3k |
| Trademark, intent to use | $350 per class |
| China trademark through an agent | $500 to 800 |

Mark "patent pending" only after a filing exists. Never "patented" before grant.

---

## 9. Tracked open items

The lead asks for these to be resolved in CAD and with suppliers, not hidden (lead 9.8, 12.1 item 5 (c), 12.2 item 9, 12.3 items 10, 12 and 16). One table, with who closes each item and the test or quote that closes it. Test IDs are the spec's (9.3); weeks are the spec's schedule (9.4: RFQs in week 0, gate in week 4 on 21 December, freeze in week 8 on 18 January 2027). How to read this table: one row per open item, where it stands, who owns it and what closes it.

| # | Item | Where it stands | Owner | Closed by (test or quote) | When |
|---|---|---|---|---|---|
| 1 | Glass gaskets 1.5 to 2 mm thick to take glass waviness (lead 9.8) | Specified in LSR (2.5, 6.2). CAD V4 still draws 1.2 mm (lead 12.3 item 16); the thicker gaskets add 2 to 6 g | Lead engineer and CAD; silicone moulder; glass factories | Glass RFQ answer on clamp-zone waviness (6.1); gasket samples; S4 slip and leak on clamped, fritted glass samples; the CAD weigh-in | Glass answers week 2; S4 after Rev B |
| 2 | Hub-to-glass slip torque ≥ 3 N·m, with a locking tab on the nut (lead 9.8) | Requirement in spec R22 and S4; the tab is not drawn (lead 12.3 item 16); brittle PPS needs a stiff key, not a snap (5.2) | Lead engineer and CAD; PPS moulder | S4 slip-torque test after heat ageing and greasing; the ST2 proof check on every unit (proposed) | Tab drawn before the freeze; S4 on glass samples |
| 3 | Wheel-to-bellmouth running gap ≥ 1 mm, allowing for grommet sag (lead 9.8) | 1.09 mm nominal [CAD V4]; a 20 Hz mount sags about 0.62 mm at 90° tilt (calc); the gap depends on both drum mouldings (5.4) | CAD; fan OEM; drum moulder | Tolerance stack in CAD; rub check at 90° tilt and in 0.9 m drops on the Rev B wheel (S4, U1); the fan RFQ states the gap | Fan RFQ replies week 4; Rev B |
| 4 | Basket finish order: bead-blast, weld, electropolish, passivate (lead 9.8) | In 2.1, 4.3 and the stamping RFQ (6.4), with the rinse of the mesh crevice | Stamping house | Quote with this route; a finished sample: look, metal-release test (table 1.3), salt or humidity check, 300 dishwasher cycles (S4) | Quote week 2 to 4; sample before the freeze |
| 5 | Seals in liquid silicone rubber, not TPE (lead 9.8) | Applied to G1 to G5 and G3, G8. Open: how LSR goes onto the PP cap (Issue 8); whether the rim must be LSR (Issue 15) | Filter OEM; silicone moulder; lead engineer | Cartridge and rim RFQ answers; S2 at 150 °C; a hot-oil soak of the seals | Week 4 gate |
| 6 | Trim band held by a rolled edge over a moulded bead, no adhesive (lead 9.8); 0.3 × 5 mm ring (lead 12.3 item 6) | Shape settled; the rolled edge and the bead are not drawn in CAD V4; hold when hot and after ageing (Issue 7) | Lead engineer and CAD; silicone moulder; stamping house | Rim and stamping quotes; band pull-off after heat ageing at 200 °C; 300 dishwasher cycles with no loosening, trapped water or staining (S4) | Detail drawn before the RFQs freeze; S4 on rim samples |
| 7 | Light-guide material and its flammability class (lead 9.8) | Open (1.1 row 12, 5.2) | Lead engineer; test lab; moulder | The lab's preliminary design review (section 7 row 2); a resin choice with its UL card and a non-PFAS statement | Design review before tooling |
| 8 | Must the cartridge frame be flame-retardant, or metal? (lead 9.8) | Open. PP-GF30 is the baseline; a stainless frame adds a few grams (est.) and must keep a flat sealing edge on the ledge | Test lab; filter OEM | The lab's preliminary design review; the filter OEM's quote for PP, flame-retardant and stainless frames (6.3); fire test S3 with the chosen frame, at the lab | Design review before tooling; S3 at a test lab after week 8, on the metal mule (never at home: it is a deliberate oil fire) |
| 9 | Glass thickness: 3.0 mm baseline; 3.2 mm accepted if it is the maker's stock (lead 12.3 item 7) | Decided; but with the items CAD does not yet carry, 3.2 mm glass puts the lid at or over the 1,120 g limit (Issue 3) | Lead engineer; glass factories | Glass RFQ answers (stock thickness); the weigh-in of the first complete lid | Glass answers week 2 |
| 10 | Deck-board parts must run at 125 °C ambient (lead 12.1 item 5 (c)) | No boost converter or micropower Hall switch rated for it is confirmed (spec Issue 40; `electronics.md` Issue 35) | Electronics; distributors; fan OEM | Datasheets; a hot-soak and hot-wake test of the first deck board | Before the in-head board is ordered |
| 11 | Fan guard to carbon plug 1.25 mm against 3 mm (lead 12.2 item 9) | Accepted for now; the exhaust NTC bead's place in or beside that gap is not drawn (spec Issue 37) | CAD; electronics | The bead placed 5 to 10 mm from the boost's heat (`electronics.md` B6); the lead accepts 1.25 mm or asks for a shorter plug | Before the freeze |
| 12 | Perforated-cone open area: 12.67 cm² as drawn (13.0 waived, lead 12.2 item 2); 12.0 cm² or more after forming by either route (lead 12.3 item 12) | Both routes in the stamping RFQ (6.4) | Stamping house; lead engineer | Measured samples of both routes; the route chosen on quotes and samples | Samples before the freeze |
| 13 | Exhaust seam as built: 4.55 mm on the face, 13.48 cm² net at 30° (lead 12.2 item 9); the angle tolerance on real parts (2.3) | Inside lead 12.1 item 1 in CAD; on parts unknown | Drum moulder; CAD | First-article angle, width and area at eight positions (6.5); A7 and A8 on the Rev A inserts | T1 shots |
| 14 | Strut ends drawn in the pull direction, no lifters (lead 12.3 item 10) | Ruled; the lifter cost stays as an allowance until a moulder confirms | Drum moulder | The moulder's answer (6.5) | With the drum quote |
| 15 | Basket hooks onto the cartridge cap | Not drawn in CAD V4; they also set the frame's preload on the ledge (Issue 9) | CAD; stamping house; filter OEM | Hooks drawn; golden-cartridge fit and ledge contact on samples (4.3 B10) | Before the basket and cap tools are frozen |
| 16 | Flame-trap sleeve fixing and its cleanability | Not decided; continuous seam recommended (Issue 1) | Stamping house; lead engineer | Quotes for both fixings; the cleaning test after F3 and S4 (3.4) | Before the basket tool is frozen |

---

## Issues found in the spec and its sister documents

Listed, not fixed. Ordered by importance for the RFQs and the manual. "Spec" means `V2_design_spec.md` at D4 unless D3 is named. How the D3 issues of this document were carried or closed is in Appendix A. How to read this table: one row per issue, where it comes from, what is wrong, and a suggested way forward for the lead.

| # | Where | Issue | Suggested way forward (lead decides) |
|---|---|---|---|
| 1 | Spec 4.1 line 7 ("fixing method to be quoted"); `BOM_and_cost.md` 4.2 (tack welds); CAD V4 sleeve | **The fixed mesh sleeve may hold grease, and its lower edge wicks.** Two layers of 40-mesh fixed behind a perforated sheet form a crevice that a dishwasher may not clear; baked oil there clogs the cone and raises its pressure loss (3.4). In CAD V4 the sleeve's lower edge sits 0.37 mm above the dish floor: a dish holding more than about 2 cm³ of liquid grease (level) touches it, and oil climbs 40-mesh cloth over tens of millimetres (est.), which bypasses the 1 mm drain clearance of the holes (2.1) | (a) Fix the sleeve with a **continuous laser seam along both edges**, fusing the cut edges, instead of tacks: no open edge for grease to enter or wick from. (b) Ask for a two-layer **sintered (diffusion-bonded) laminate**, which has no gap between the layers. (c) Keep the sleeve's lower edge sealed by that seam or at least 1 mm above the dish floor. (d) A cleaning test: weigh the basket and measure the cone's pressure drop after F3's 25 cooks and after S4's dishwasher cycles. A user-removable sleeve is **not** recommended: the Hall interlock cannot tell whether the flame trap is in |
| 2 | Lead 12.3 item 8 (restated drip claim); spec 8 step 4 ("tilt the far edge up") | **The drip dish spills when the lid is tilted.** It holds about 6 cm³ before liquid grease reaches the lowest holes when level, about 0.8 cm³ at 2° and almost nothing beyond 5° (est., 3.3). Tilting the lid over the pan to stir pours liquid grease out through the low-side holes into the pan. The claim "nothing collected in the basket drips into the pan" holds only with the lid level | State the condition with the claim ("with the lid seated or carried level"), and change spec 8 to "lift the lid straight up and set it aside" (Issue 23). Add a tilt-spill check with a measured oil charge to U1. Design changes all cost something: raising the lowest row of holes drops the open area below the 12.0 cm² limit (one row is about 2.5 cm², calc); a deeper dish costs food room below the 30 mm rule. A4 and F3 show how much grease actually collects |
| 3 | Lead 12.3 item 7 (3.2 mm glass "about 1,115 g, inside the 1,120 g limit"); lead 12.3 item 16 (about 1,090 g as built) | **3.2 mm glass breaks the limit once the items CAD does not carry are added.** 1,115 g is CAD V4's 1,079 g plus 36 g. As built (deck board and thicker gaskets, about 1,090 g by 12.3 item 16) it is about 1,126 g, and about 1,131 to 1,133 g with the trim band's rolled edge (est., Issue 7) | Accept 3.2 mm only together with a mass lever (the rim brim, the cap band, the basket gauge) or not at all; until the lead rules, the glass RFQ asks for 3.0 mm and lets a factory quote 3.2 mm if it is its stock |
| 4 | CAD supplier notes and spec 0.4 ("burrs to the outside of the grease path") against lead 12.3 item 12 ("no burr on the food side") | **Which side of the cone may carry a burr.** The outside of the cone faces the pan; "burrs to the outside" puts them on the food side | This document asks for no burr on the outside and the inside deburred too (proposed ≤ 0.05 mm either face). Correct the supplier notes and spec 0.4 |
| 5 | Lead 10.2 item 4, 12.2 item 4 (ribs set the nozzle) and spec 2.3 item 5 (the posts set the slot) | **Two stops for one part.** The nut's posts at r 58 set the cap's height; the 12 ribs at r 76 also touch the glass. With glass waviness of 0.5 to 1 mm near the hole (K12) the ribs either press on the glass (loading the bayonet, the cap and the glass, and marking the glass at every fitting) or stand off and widen the nozzle | CAD and the filter OEM to say which part sets the cap and how the other takes up the tolerance (for example, ribs a little proud on a cone that flexes, with the posts as a back-stop); the ribs to reach the glass only in the last few degrees of the turn; the glass RFQ asks for the waviness at r 76 (6.1); a 500-fitting test on glass (2.2) |
| 6 | Spec 4.1 line 10 ("Injection, two-shot ... liners as a matte-black second shot"); CAD V4 `reveal_liners` ("TPE / PBT two-shot") against lead 12.3 item 11 | **The matte seam needs no second shot.** 12.3 item 11 makes the baseline the graphite body colour moulded in with a fine matte texture, no paint | Correct spec 4.1 line 10 and the CAD label; keep the 0.1 mm "liner" only as the texture allowance in the net area. The drum RFQ (6.5) follows 12.3 |
| 7 | Lead 9.8, 12.3 item 6; CAD V4 trim band | **The trim band's hold is not drawn, and it adds mass.** CAD V4 has a flat 5 mm ring with no rolled edge and no bead. A 2 to 3 mm curl adds about 5 to 7 g (est.). Its inner edge is a 0.3 mm cutting edge. Silicone grows about 2.5 % more than the steel per 100 K (calc) and takes a compression set at 200 °C, so the hold changes hot and cold; an open curl traps dishwater | Draw the curl, the bead and a silicone lip over the inner edge; specify a cold interference of 0.2 to 0.3 mm (proposed); add a pull-off test after heat ageing at 200 °C to S4, and check for trapped water and staining after the dishwasher cycles |
| 8 | Lead 9.8 (seals in LSR) against spec 4.1 line 8 (2K seals on a PP-GF30 cap) | **LSR does not bond to PP, and LSR moulds run hot** (about 150 to 200 °C [recalled, general practice]), at or above the cap's ≥ 140 °C heat-deflection floor. A two-shot LSR overmould may distort the cone and the ribs that set the nozzle | Quote G4 and G5 as separate LSR rings in moulded grooves and as two-shot with a mechanical lock (6.3). A cap in a resin LSR bonds to is a costlier third option |
| 9 | Spec 2.1 and 3.2 row 34 ("hooks onto the cap skirt"); CAD V4 | **The basket's hooks are not drawn,** and in D4 they also fix the frame's preload on the ledge ring: the hooks at the top and the ledge at the bottom clamp the frame | CAD to draw them (two layouts in 2.1); the stamping house and the filter OEM to agree the stack; set the forces and check the ledge contact at the pilot |
| 10 | Lead 9.2 (moulded combs) against CAD V4 | **Comb support is on the dirty face only.** Flow is upward, so the pressure pushes the pleats toward the clean face, where nothing holds their spacing. Mini-pleat packs normally carry spacers on both faces [recalled K06] | Ask the filter OEM for combs on both faces, or a test showing the spacing holds at twice the highest working pressure (6.3) |
| 11 | Lead 9.2 (up-flow); lead 12.2 item 1 | **The pack's dirty face looks at a hot steel flange.** The lower PET scrim (rated 120 to 150 °C, K06 A4) is 4.65 mm above the flange at r 50, which reaches 150 to 215 °C in fan-off abuse [K09] | S2 to log the pack underside and the flange, not only the cap and potting; consider a higher-rated lower scrim if S2 shows scorching |
| 12 | Spec 3.2 row 28, 4.1 line 8 against R12 and S2 | The cartridge cap and frame are specified at heat-deflection ≥ 140 °C (0.45 MPa), but the cartridge must survive 150 °C with no deformation. The cone is the air-wash slot floor and the ribs set the nozzle, so a small sag changes the jet | Ask for ≥ 150 °C at 0.45 MPa in the cartridge RFQ (6.3); S2 decides |
| 13 | Lead 9.2 (PU or silicone ≥ 140 °C); CAD V4 potting ring 0.9 mm | **A polyurethane potting rated 140 °C may not exist in filter grades** (K06 recalls 80 to 110 °C, some 120 °C; P02 found no rating). Silicone reaches 180 to 200 °C (K06). Both bond poorly to PP without a key or treatment. CAD V4 leaves only a 0.9 mm ring for it, narrow for dispensing round pleat ends cut at every angle | Plan on a neutral- or addition-cure silicone; the filter OEM names the grade, its rating, how it keys to the PP, its minimum gap, and checks cure on our media (6.3) |
| 14 | Lead 9.2 (straight pleats cut round) | **Every cut pleat end round the perimeter is a possible bypass.** The pleats meet the circle at every angle; the potting must seal each cut end over the full 10 mm depth | Per-lot bypass test by particle counts (6.3); a light-table check of the potting at C5 |
| 15 | Lead 9.8 ("seals in LSR") against spec 4.1 line 2 and `BOM_and_cost.md` line 2 (compression-moulded rim, $3,500 tool) | **Does the rim have to be LSR?** The task for this revision reads 9.8 as covering the rim. The cost model prices a compression-moulded rim; an LSR tool for a ring this size is recalled at $15k to 40k [recalled K10, LOW], which the cost model does not carry | The rim RFQ quotes both (6.2); the lead confirms whether a platinum-cure HCR rim satisfies 9.8 (its target is TPE), or the cost agent adds the LSR tool |
| 16 | Lead §8.4 (all-silicone fallback) against CAD V4 | **The all-silicone fallback is not just "band off".** The brim is 1.1 mm thick and the steel band carries its stiffness | Give the fallback its own brim profile, by a tool insert or a separate tool; quote it in the rim RFQ |
| 17 | Spec 4.2 (1,079 g; about 1,090 g with the deck board and gaskets) | **Items not yet in CAD** add about 10 to 18 g (est.): the deck board 3 to 5 g, the thicker gaskets 2 to 6 g, the trim band's curl 5 to 7 g, plus the basket hooks and any growth of the potting gap. That is about 1,089 to 1,097 g: under the 1,100 g target by a few grams at worst, and under the 1,120 g limit | Weigh the first stamped basket, a potted cartridge sample and a fitted rim; keep the levers ready (Issue 3) |
| 18 | Spec R10 against `BOM_and_cost.md` section 8 | **The cartridge misses the consumable cost target on paper:** $2.95 at 1k and $2.09 at 10k [unverified] against R10's ≤ $2.5 and ≤ $1.8 | The filter OEM's quote decides (RB-13 request; 6.3) |
| 19 | Spec 9.3 S4 against G1 | G1 asks the glass makers for ΔT ≥ 180 K, but S4 quenches "from 180 °C into a cold rinse", which is only about 160 to 165 K with 15 to 20 °C water | Make S4 match G1 (heat to about 200 °C before the quench), or lower G1 |
| 20 | Spec 3.2 rows 23, 29 | The chimney (Ø70.0, PP-GF30) runs in the well bore (Ø70.4, PPS-GF40) with 0.4 mm diametral clearance. Draft, ovality and moulding tolerance on two glass-filled parts can use all of it | Near-zero draft on short seal lands (5.2); a tolerance study; the honeycomb's skin sealed with the potting silicone (4.2 C6) |
| 21 | Spec 7.1 against K09 §4, K12 §3.1 | The clamp nut's snap detent and locking tab are on PPS-GF40, which has 1.5 to 2 % elongation and is unsuited to snap features. The tab is not drawn (lead 12.3 item 16) | A short, stiff key into a hub notch, or a separate stainless spring clip; test the hold after heat ageing (section 9 item 2) |
| 22 | `BOM_and_cost.md` G0-13 against K11 §2.6 | G0-13 (RTV108, believed acetoxy-cure) is still listed for "rig joints, basket band". K11 asks for food-grade neutral-cure silicone only for any sealant inside the dome | Keep RTV108 for the rig; weld, crimp or rivet the prototype basket, or use a food-grade neutral-cure silicone (4.6) |
| 23 | Spec 8 (D3 text at the time of writing): step 3 "lift the cartridge out by its chimney (it is clean and dry outside). Stand it on its cap", and step 4 "tilt the far edge up" | With up-flow the underside is the dirty face, and standing it on its cap means resting it on the chimney. Tilting the lid pours dish grease into the pan (Issue 2) | Manual wording as in 3.2 and 3.3: unhook over the sink, set the cartridge down cap up on a plate; lift the lid straight up to stir |
| 24 | Spec 4.1 line 8, R24 against K11 §12.3, §12.8, §13.1 | K11 asks for synthetic media (no glass fibre: fibre shedding above food, and Prop 65 lists inhalable glass-wool fibres). The spec uses glass media between scrims (lead D3) | Not a change to D4. Get a fibre-shedding statement and a media flammability statement; a Prop 65 view from counsel |
| 25 | Spec 1.1 (dome assembly permanent) against K09 §6 and K10 B7, B8 | K09 and K10 treat the rim as a replaceable wear part on gas and warn that stretch-on rims trap dishwater and grease. The rim is permanent, with a steel band whose curl and a 13 mm seal fin add places for water to sit | Decide whether the rim is user-removable; if not, make it a service part (3.6) and give it drain paths; S4 checks for trapped water |
| 26 | Spec 7.4 (seal schedule, D3 text at the time of writing) | **The frame-to-ledge seal has no ID**, and the G5 row still says "dome ↔ down-gap". In D4, G5 and the frame on the ledge are two barriers in series; if both leak, dome air bypasses the cone and the flame trap (not the filter), and the end-of-line leak test cannot see it | Give the frame-to-ledge seal an ID in 7.4; check G5 and the ledge contact by eye and feeler at ST9 (4.4) |
| 27 | Spec 4.1 lines 9 to 11, 16, 17, 19; `electronics.md` B6 | **The joining of the drum parts, the neck and the head is not specified,** and with the flex soldered at both ends the board set must be threaded through the neck's Ø47 bore. That works only if the deck board fits through it, or if one end is soldered at the CM. Line 17 lists "inserts", but K12 recommends thread-forming screws (no inserts) | Size the deck board to pass the neck bore (under about 40 mm across, proposed), or make the head end a 3 A connector (`electronics.md` B6, +$0.15); the joining methods proposed in 4.4 to be confirmed in CAD with the tool maker |
| 28 | Lead 12.1 item 1 (sharp lower lip) | **A knife edge on the outside of the product.** A 60° wedge with an edge radius of 0.2 mm or less on the drum face, in brittle glass-filled PBT: it can chip, and a lab's sharp-edge check may flag it | Ask the lab's design review (section 7 row 2); inspect the lip after the S4 drops and repeat A7 on a dropped puck |
| 29 | Spec 4.1 line 16; `electronics.md` B6 | The head board's FR-4 grade is not stated (K11 asks for a glass transition of 150 °C or more); the deck board's is (Tg ≥ 170 °C) | Add the grade to the head-board specification |
| 30 | `BOM_and_cost.md` 6.1 (end-of-line fixtures "flow, rpm, leak") | The leak test is budgeted but not defined in the spec | Proposed definition in 4.5 (complete lid on a sealed plate, dome suction against a golden-unit window; G5 and the ledge checked by eye) |
| 31 | `BOM_and_cost.md` 4.1 ("the D3 box, about 34 × 34 × 14.5 cm, still fits") | For a 332 × 135 mm lid that leaves about 4 mm of pulp on each side and 5 mm top and bottom. This document estimates a box of about 350 to 360 mm square and 155 to 165 mm tall (4.7), so freight and storage may be understated | The cost agent to confirm the box with the pulp-cradle maker |
| 32 | Spec 4.1 lines 8 and 17 | The interlock magnet is named in both the cartridge (line 8) and the harness line (17, whose 8 g CAD allowance includes it) | Keep it in line 8 (it renews with each cartridge) and remove it from line 17 |

---

## Appendix A. Changes from D3 to D4

**Why.** The D3 shape failed in simulation: all of the fresh air short-circuited into the basket band 0.7 mm below the air-wash slot, and about 91 % of the exhaust was drawn back into the fresh-air gap. The lead ruled the fix (decision record sections 10 to 12), CAD V4 was built to it, and the fix study found it works in simulation. This revision moves the document to those parts.

**What changed, section by section.**
- **Opening.** A one-screen plain-words summary replaces the D3 notices ("lead section 10 came after this revision") and the [§10] tags. Basis re-ordered by authority (decision record 1 to 12, CAD V4, fix study, electronics rev 3, spec D4, BOM D4). Tags: [CAD V4], [CFD fix], [CFD old] and the pending marker replace [CAD v3], [CFD] and [CFD final]. "What to do first" now sends five RFQs, the basket one included.
- **1.1.** Parts 1 to 19 of spec 4.1 at D4 with CAD V4 masses; part 19 (deck board) new; rows 2, 2a, 6, 7, 8a to 8f, 9, 10, 16 and 17 rewritten.
- **1.2.** Temperatures re-based: the exhaust and the gas entering the cartridge from the D4 1-D model (`v2_fix.md`: 80 / 72 / 63 °C at Low / Medium / High, against D3's 78 / 73 / 66 °C); the glass, basket and drum from the fix-study comparison runs, marked as pending; a margin column; the deck board added; the cell row follows `_d4_notes_electronics.md` item 34.
- **1.3.** The cap's top moves to zone 1 (it drips clean condensate into the pan with the fan off); the deck board joins zone 2; same regulatory basis.
- **1.4.** New rules 8 (no burr on the food side) and 11 (125 °C parts in the drum); rule 3 updated for the cap.
- **2 (new).** The five groups of changed parts in detail: stepped basket, cartridge, drum, deck board and flex, rim with trim band, glass and gaskets.
- **3.** Cleaning re-written for the D4 parts: the three groups; the drip dish and flange; the restated drip claim (lead 12.3 item 8) with its tilt limit; the cone and mesh cleaning; charging that waits (item 35); gas wording.
- **4.** Assembly: the board set (head board, flex, deck board) from the electronics assembler; new basket stations B1 to B11; CM stations updated (neck threading, deck board, drum closing with the seam check); end-of-line test mapped to `electronics.md` B8; new hand-built prototype section; packaging re-sized.
- **5.** DFM: new rows for the lower drum and cap band; the frame's bottom edge is now a sealing edge (no R2); the basket's rolled rim and the inlet guard.
- **6.** RFQs at D4 sizes: glass (3.2 mm accepted if stock; the rib contact ring), rim (one seat plane; LSR quoted against HCR; 5 mm band), cartridge (Ø146 / Ø138, nozzle lip and ribs, spare 1.5 mm cap), stamping house (both perforation routes with the 12.3 item 12 limits; two sleeve fixings), drum mouldings (new).
- **7, 8.** Compliance and IP kept, with the D4 features, the hob wording and the sharp-lip question.
- **9.** Tracked open items extended from the nine of lead 9.8 to sixteen.

**Part numbers.** Every D3 number still names the same part (spec 4.1 at D4); 19 (deck board) is new; none is withdrawn or reused. Parts 6, 7, 8, 9, 10, 16 and 17 changed their content.

**Key numbers, D3 → D4.** How to read this table: one row per number that moved, with both values and the reason.

| Quantity | D3 | D4 | Reason |
|---|---|---|---|
| Seat planes | Two (10 in at z −66, others at about −73) | One, z −73; 10 in fin extended about 7 mm | Lead 10.2 item 1 |
| Trim band | 0.3 × about 18 to 20 mm (CAD v3 flat ring r 142.4 to 162.4), 45 g, shape open | 0.3 × 5 mm flat ring r 157.4 to 162.4, 12 g, edgewise-rolled | Lead 10.6, 12.3 item 6 |
| Basket | Ø148 cup, flat tray with a 2 mm lip, 11.5 mm perforated band, 55 g | Stepped: drum, flange r 50 to 74 falling 1 mm, cone r 50 to 41 with 717 holes, dish Ø82, ledge ring; 61 g | Lead 10.2, 12.2 |
| Basket capacity before spilling (level) | Tray about 28 mL | Dish about 6 cm³, flange corner about 5 cm³ (est.) | New shape |
| Cartridge | Ø132 field in a Ø140 frame, 0.099 m² net, cap to r 74, 83 g | Ø138 field in a Ø146 frame on a ledge, 0.108 m² net, nozzle lip at r 76 with 12 ribs, 84 g | Lead 10.2 items 3 to 5, 12.2 item 4 |
| Puck | Deck + upper shell with a 4 to 5 mm reveal and 8 struts | One drum: lower drum + cap band, seam 30° up, 4 struts, sharp lip | Lead 10.3, 12.1 item 1 |
| Electronics | One head board with the boost and a load switch; signal flex on ZIF connectors | Head board with the battery-rail switch; deck board in the drum; 2.6 A flex soldered at both ends | Lead 12.1 item 5 |
| Lid mass | 1,098 g (CAD v3), limit 1,100 g | 1,079 g (CAD V4); target 1,100 g, limit 1,120 g | Lead 10.6, 12.2 item 8 |
| 3.2 mm glass | Rejected: 1,134 g | Accepted if stock: about 1,115 g (CAD), but see Issue 3 | Lead 12.3 item 7 |
| Prices at 1k (`BOM_and_cost.md`) | Basket $2.35, sleeve $0.60, cartridge $2.83, rim $2.35, band $1.20, PCBA $6.65, flex line $1.00 | $3.88, $0.54, $2.95, $2.69, $0.90, $7.58, $1.25 | D4 re-cost |
| Hard tooling | About $94k | About $99k | D4 re-cost |
| Touch time at the CM | About 17.9 min | About 18.4 min (est.) | Deck board, motor leads, drum closing check |

**This document's D3 issues.** How to read this table: each D3 issue number and where it went.

| D3 issue | Now |
|---|---|
| 1 Trim band shape | Closed: lead 12.3 item 6 and the BOM route (edgewise-rolled flat ring). Its hold: Issue 7 |
| 2 Band hold with temperature | Issue 7 |
| 3 LSR on a PP cap | Issue 8 |
| 4 All-silicone fallback brim | Issue 16 |
| 5 Comb support | Issue 10 |
| 6 Basket top band with four jobs | Superseded by the stepped basket; the hooks: Issue 9 |
| 7 Flat tray holds grease only level | Superseded by the dish and flange; restated as Issue 2 |
| 8 Dirty face looks at a hot tray | Issue 11 (now the flange) |
| 9 Mass items | Issue 17 (and Issue 3) |
| 10 PU potting at 140 °C | Issue 13 |
| 11 Cut pleat ends | Issue 14 |
| 12 Cartridge cost | Issue 18 |
| 13 Cap heat-deflection | Issue 12 |
| 14 Spec 8 step 3 wording | Issue 23 |
| 15 S4 against G1 | Issue 19 |
| 16 Synthetic media | Issue 24 |
| 17 Permanent rim | Issue 25 |
| 18 Joining of puck parts | Issue 27 |
| 19 Chimney and well clearance | Issue 20 |
| 20 PPS locking tab | Issue 21 |
| 21 Prototype RTV108 | Issue 22 |
| 22 FR-4 grade and Hall grade | Partly closed by `electronics.md` rev 3 (deck board Tg ≥ 170 °C, 125 °C Hall switch); the head board: Issue 29 |
| 23 Leak test undefined | Issue 30 |
| 24 Lead section 10 not yet applied | Closed by this revision |

**Kept out of the body on purpose** (history): the D3 band 0.7 mm below the slot and its 100 % short-circuit; the 91 % recirculation; the [CFD final] temperatures (glass 103 / 118 °C, tray 177 °C, the supersaturated cartridge inlet); the D3 tray capacities; the held basket RFQ and the "as drawn" D3 basket for the fog test (now not in the baseline plan, lead 12.3 item 15).

---

## Revision notes

**23 November 2026, revision D4** (decision record sections 10 to 12, with 12.3; CAD V4; airflow fix study; `electronics.md` revision 3). What changed: Appendix A. Notes on method:
- Masses are `cad/out_v4/mass_table.json` summed per spec 4.1 line (total 1,079.3 g); prices are `BOM_and_cost.md` at D4. `analysis/model/results/v2_fix.md` landed at 16:23 while this revision was written and is used in 1.2, 2.1, 2.2, 3.3, 3.4, 3.7, 4.5, 5.4 and 6.3 (exhaust and cartridge-inlet temperatures, fan pressure and top speed, dome suction, cone and mesh losses, net media area). `analysis/cfd/fix/fix_final.md` had not landed: the glass, basket and drum temperatures and the cartridge life stay marked as pending (register: `docs/_d4_pending/materials_register.md`).
- Applied from `docs/_d4_notes_electronics.md`: item 34 (cell row of 1.2: S1 targets, waiting to charge, cell step-up) and item 35 (charging waits, 3.2 and 3.8), the superseded-wordings list (none appears), the lead's rulings after the second pass (battery-rail switch accepted at the head end; the 125 °C deck-board parts tracked; charge time with its conditions), and the B-list notes on the warm air round the head (1.1 row 12, 1.2 rows 11 and 15).
- New estimates made here, each marked (est.) or (calc): the dish, flange and tilt capacities, the mesh's capillary rise, the rib-contact geometry, the trim band's edge strain and curl mass, the cone development, the touch time.
- Kept from D3 without change: the compliance rows and IP facts (with their "verify" flags), the regulatory basis of table 1.3, and the moulding rules of 5.1.

**23 November 2026, revision for spec D3, and its cross-document consistency and safety audit.** Applied lead sections 8 and 9 (flat mini-pleat cartridge with up-flow, check-skirt deleted, LSR seals, rolled-edge trim band, basket finish order, tracked open items) and the audit's corrections (reviewed CFD numbers, fire test S3 at a lab only, the [CFD final] tag's limits). The independent review of the D2-based version and its change table are in `docs/archive/materials_cleaning_assembly_D3.md`.

*End of document E4.*
