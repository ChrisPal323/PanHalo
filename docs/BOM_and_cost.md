# PanHalo V2: BOM, cost model and price verdict

Document E2_bom_cost, revision D4 (final reconcile). 23 November 2026. For the founder, and for the lead engineer's review. This document is the cost authority (lead 9.1, 12.3 item 13).

**Status: estimates for planning, not quotes.** Nothing here has been quoted by a supplier or measured on a prototype. Performance figures (flow, noise, capture, cartridge life) are design estimates from the 1-D model and the airflow simulations until the tests in spec section 9 are run. The independent review of the airflow simulation had not reported when this document was closed; if a dated review section is present at the end of `analysis/cfd/fix/fix_final.md`, it wins over the few simulation values quoted here (no cost number depends on them).

## Start here

**What this document is.** It answers four questions in dollars: what one lid costs to make, ship and deliver; what the tools, tests and legal work cost before the first lid reaches a backer; what the three prototype stages cost to buy; and whether the prices pay for all of that. Four words come up everywhere:
- **ex-works**: what the factory charges for one finished, boxed lid, before shipping;
- **landed**: the cost of one lid in a US warehouse, after sea freight and import duty (a 25 % duty is the reference case);
- **delivered**: landed, plus the warehouse, the postage to the backer and a 4 % reserve for replacements;
- **contribution**: what is left of one backer's pledge after the delivered lid, the platform fees and the marketing. It is the money that pays for the tools and the tests.

**Where the numbers stand.** D4 was costed twice today. The first D4 costing (this morning) added the parts of the airflow fix. This final one adds the lead's newest rulings (decision record 12.4 to 12.6, including the final wording of 12.6 item 8 on the fire cut-out and item 9 on the mass), the new place of the fan electronics (electronics revision 4), the lid as CAD has now drawn it (1,095 g), a bigger box, and the corrections the other authors found. How to read this table: D3 is the cost structure you accepted; the middle column is this morning's D4; the right column is where D4 ends.

| Number | D3 | First D4 (this morning) | Final D4 (now) |
|---|---|---|---|
| Factory price per lid (ex-works) at 1,000 / 5,000 / 10,000 lids | $49.26 / $37.90 / $33.58 | $52.79 / $40.88 / $36.34 | **$54.31 / $42.14 / $37.50** |
| Cost per lid in a US warehouse, 25 % duty (landed) | $69.60 / $52.08 / $45.97 | $74.16 / $55.94 / $49.56 | **$77.07 / $57.93 / $51.30** |
| Cost per lid in a backer's hands, 25 % duty (delivered) | $88.62 / $70.40 / $64.05 | $93.36 / $74.41 / $67.78 | **$97.40 / $77.50 / $70.59** |
| Tools (hard tooling) | $94,000 | $99,000 | **$99,800** |
| All one-time costs, prototypes to first production | $202,204 | $209,143 | **$210,506** |
| Prototypes, all three stages | $4,623 | $5,168 | **$5,614** |
| Left per backer at 5,000 lids: $79 / $89 / $99 / $109 | $3.07 / $11.02 / $18.97 / - | -$0.95 / $7.00 / $14.95 / $22.90 | **-$4.03 / $3.92 / $11.87 / $19.82** |
| Backers needed to pay for delivery: lead's ladder / recommended ladder | 9,650 / - | 12,500 / 8,475 | **15,825 / 9,400** |

*(table `start_three`)*

**What moved in this reconcile, and why** (section 2 lists every item, table `reconcile`).
- **The fan electronics moved** to a small board at the foot of the neck, on an aluminium disc moulded into the top of the drum (lead 12.6). The disc costs about $0.28 a lid and the pad under the board $0.06. A reflective film across the neck and a bright finish under the head keep the board's heat out of the battery: $0.14. A thin flex tail to the cartridge sensor, potted into its grooves: $0.12. The disc takes the place of a little plastic (-$0.04). The fire cut-out (a small thermostat) now sits on the fan board against the disc (lead 12.6 item 8, revised at 18:00): no price change.
- **The cartridge** gets three small magnets instead of one, so the sensor finds one in every locking position, and an allowance for the small spring travel that keeps its ribs on the glass: $0.11. The basket now snaps onto the cartridge and is keyed to it (a curled rim and three notches, lead 12.6 item 13): no price change.
- **The steel mesh in the basket** is welded along both edges instead of tacked (lead 12.4 item 7): $0.31. **The trim band** is set into a groove of the rim: $0.05. **The outlet seam is no longer painted**: the graphite colour is moulded in (-$0.15).
- **The box was too small** for the lid with its protection (lead 12.4 item 16). The new box is 355 × 355 × 160 mm: the box itself +$0.40, sea freight +$0.98 a lid at 1,000 (+$0.26 at 10,000), and the warehouse and postage +$0.97 a parcel: $0.75 because carriers bill it as 9 lb by its size, $0.22 because storage is charged by volume.
- Together: **+$1.28 of parts per lid at 1,000 lids, +$1.99 landed at 5,000, +$3.08 delivered at 5,000. So every backer leaves $3.08 less at 5,000.**
- **Tools +$800:** the strut lifters (moving mould parts the leaning struts needed) and the paint masks are gone; small cores, the disc's location in the mould, three magnet pockets, a lip in the cartridge's seal tool and a bigger pulp tool are in.
- **Prototypes +$446:** the test kit the lead asked for (a heater that stands in for the fan board, the neck film, a second power supply, a laser, a sampling pump, a magnet-field meter (gaussmeter), safety gear, a guard box for spin tests, machined seam inserts), the Rev A fire thermostats that were missing from the list, the thermostats for the Rev B plate position, and five more thermocouples.
- **The fan:** the airflow model's new working points (at Medium: 125 Pa of pressure at 4,741 rpm and 2.77 W) still fit the fan as costed; its price does not move.
- **The weight:** the lid is 1,095 g as CAD now draws it (the basket was found 7 to 8 g heavier than reported before). As built it is estimated at 1,100 to 1,108 g: a few grams over the 1,100 g target, under the 1,120 g limit (lead 12.6 item 9). No price moves; section 4.3 lists where mass can come out.

**The price verdict, plainly.** A "ladder" is the set of three prices: a capped early bird, the launch price in the campaign, and the shop price later. Both ladders are shown side by side (section 9, table `ladders`). You decide the prices; the lead recommends (decision record D8, 12.3 item 14).
- **The lead's ladder** ($79 early bird capped at about 300, $89 launch, $99 shop price): at 5,000 lids a $89 backer leaves $3.92 and a $79 backer loses $4.03. Paying for delivery would take about **15,800 backers, 5.0 times** the best campaign in this category (AirHood, 3,153 backers).
- **The recommended ladder, +$10, not yet confirmed by you** ($89 early bird capped at about 300, $99 launch, $109 shop price): a $99 backer leaves $11.87 at 5,000 lids. Paying for delivery takes about **9,400 backers, 3.0 times AirHood** (this morning: 8,475).
- **$109 as a shop price now falls short** of what a retail channel needs, even at 10,000 lids after the cost-down (the planned savings at volume, section 4.3): your own site needs $111 for a 20 % margin and Amazon $117 for 15 %.
- **The +$10 step is still needed, and still not enough on its own.** A pilot run first, outside money, or the cost levers of section 7.4 are still part of the plan. The largest cost lever inside the current design is how the basket holes are made: punching them in the flat sheet before it is formed would save about $1.48 a lid at 5,000 if the samples pass (section 5.8). A fan motor with its driver built in would save more, about $1.98 a lid, but it is recorded only, not adopted.

**What you do next.**
1. Send the requests for quotes in section 1, with the as-built sizes. New in them: 3.0 mm glass only; the fan maker gets the new duty points and is asked about a hollow stator stem and a motor with a built-in driver; the injection moulder gets the aluminium disc to mould into the top of the drum, and straight struts; the print house gets the 355 × 355 × 160 mm box. Ask the stamping house to price the basket holes both ways (cut after forming; perforated before forming).
2. Order the Gate 0 list ($707) and the Rev A list ($1,454) now. Rev A now also carries the fan-board stand-in heater, the neck film, a second power supply, the laser, the sampling pump, the gaussmeter and the guard thermostats.
3. Agree the price ladder with the lead before the landing page shows any price.
4. Do not set a campaign goal until the first three quotes per part are in (section 10).

An independent check after the reconcile re-derived every headline number and found them right; it corrected some wording and two small deltas, and listed what it could not settle (last section, "Independent check").

**Status words used for every part and price.**

How to read this table: every price in the lists and the BOM carries one of these words.

| Word | Meaning |
|---|---|
| web-confirmed | Seen in a web-scouting report this month (P01 to P04, R01, R02). The report is named. |
| recalled | Taken from a knowledge report (K-reports) or the spec draft. Not checked on the web. |
| unverified | An estimate or inference made for this model. Treat it as a placeholder. |
| owned | You already have it (the V1 blower, G0-01): no price. |

*(table `status_words`)*

**Files.**
- This document.
- `docs/bom_prototype.csv`: the three shopping lists, row for row as in section 3.
- `analysis/cost/cost_model.py`: the model. Standard Python, no extra packages.
- `docs/cost_model.json`: everything the model computes.
- `docs/_d4_pending/cost_canonical.json`: every canonical cost number with its meaning and its D3, first-D4 and final value; the other documents take their cost numbers from it.
- `docs/archive/BOM_and_cost_D4_stage1.md`, `bom_prototype_D4_stage1.csv`, `cost_model_D4_stage1.py`, `cost_model_D4_stage1.json`: the first D4 costing of this morning.
- `docs/archive/BOM_and_cost_D3.md`, `bom_prototype_D3.csv`, `cost_model_D3.py`, `cost_model_D3.json`: the D3 revision.

`python3 analysis/cost/cost_model.py --md` prints every table and every number quoted below. The name under each table (for example `waterfall_ref`) is its heading in that output. Change one input in the script, re-run, and everything moves together. `python3 analysis/cost/cost_model.py --check` confirms that every table in this document still matches the script; `--canonical` rewrites the canonical file.

**Inputs.**
- `docs/V2_lead_decisions.md` (binding), sections 1 to 12.6. Sections 10 to 12 are the airflow fix: one seat plane for all pans, the stepped basket with its perforated cone, the wider cartridge with the air-wash nozzle, the one-drum puck with its outlet seam aimed 30 degrees up, and the battery rules (rule S1, the charge fold-back). Sections 12.4 to 12.6 are the newest: Medium at 4.0 L/s, the basket, cartridge, rim, glass and box details, and the fan board at the foot of the neck.
- `docs/_d4_pending/cost_reconcile_inputs.md`: the lead's list for this final reconcile (parts A, B and C, all applied; section 2 and the appendix say how).
- CAD V4 as built (lead 12.2 item 10): `cad/PARAMS_v4.md` with its supplier notes for the basket, `cad/out_v4/checks.txt`, `mass_table.json`, `parts.json`. Every dimension and mass here comes from it. CAD has installed the fan board, its plate, the shield, the flexes, the fire thermostat, the wider ledge ring, the mesh band and the basket's hem, and corrected the basket to 71.1 g: `mass_table.json` read 1,094.7 g when this reconcile last ran (18:02; 1,087.3 g at 17:38), and that is the mass costed here. `docs/_d4_pending/fan_board_for_cad.md` gives the fan-board sizes.
- `docs/electronics.md` revision 4: Part A (the prototype parts, S1 in the production heat configuration) and Part B (head board, fan board at the foot of the neck, main flex, five-trace tail, heat shield, the B9 option), and `docs/_d4_notes_electronics.md` (all blocks, including "Revision 4 changes for the other documents", applied).
- `analysis/model/results/v2_fix.md`: the 1-D model on the final geometry (fan duty points; the reach of the V1 blower and the 7530 on the bench and hot; exhaust temperatures).
- `docs/build_and_test_plan.md` section 3: the prototype hand builds the lists must supply (the basket flats, the cartridges, the guard box, the test instruments).
- Spec draft D1 section 4: the base component prices, the tooling list and the cost formula. Every line starts from the D1 price of the part it replaces; the lead's changes are priced on top (section 4).
- K12 (cost method, stainless process steps, packaging, freight, fees), K11 (certification), K04, K06, K08, K10, P01 to P04, R01, R02.

---

## 1. What to do, in order

1. **This week, place the long-lead orders and requests.** They gate everything else.
   - **Glass samples** from two lid factories (RB-14, RB-15): Ø280 × 3.0 mm, R 172 (66 mm rise) or a stock high-dome form with 62 to 68 mm rise, a Ø92 polished hole, a graphite frit band 20 mm wide round the hole (r 46 to 66) and 8 mm at the edge. No other holes: the production glass has no hole ring (lead 8.2, 12.2 item 6). Ask each for written confirmation that they will temper a 92 mm hole in 280 mm glass, and for a quote on the Ø300 / Ø100 fallback (lead D2). Lead time 2 to 5 weeks.
   - **Ask for 3.0 mm glass only.** 3.2 mm is not pre-approved (lead 12.4 item 14): as built the lid would weigh about 1,136 to 1,144 g with it, over the 1,120 g limit. A quote that offers only 3.2 mm goes to the lead.
   - **The clear polycarbonate dome** (RB-01): order it now and measure it when it arrives. The dome-sweep fog test in Rev A week 3 needs it (lead 10.7). If its inside height at r 100 is more than 5 mm off the glass shape, a vacuum-formed dome (RB-33, optional) follows (lead 12.5 item 14).
   - Carbon honeycomb samples, 200 and 300 cpsi (G0-10, G0-11). 2 to 3 weeks by air.
   - Glass-fibre media samples, F9/E10-low and E10 (G0-07, G0-08). Ask the media makers; sample requests take weeks.
   - Donor mini-pleat panels for the test cartridges (G0-22): pleats 10 mm deep (9.5 to 10.5 mm; a 12 mm pack does not fit, lead 12.5 item 12), a face of at least 146 × 146 mm. No web report has found one yet; section 3.1 says what to look for.
   - **Filter-OEM request for cartridge samples (RB-13), as built in CAD V4.** A flat round mini-pleat disc: pleat field Ø138 in a Ø146 comb frame, 10 mm pleats at 2.5 mm pitch (0.108 m² of media before potting, about 0.10 m² active, lead 12.4 item 6), F9/E10-low glass media with PET scrims, the edge potted with polyurethane or silicone rated 140 °C or more. The frame's lower outer edge seals on a ledge in the basket: there is no gap round it. An ember-orange PP-GF30 cap whose top is the slot floor (a cone from r 42 to r 74) and ends in a lip at r 76 with 12 ribs, 1 mm wide, with rounded tips, that touch the glass and set a 2.0 mm nozzle; a flared chimney mouth (15 cm² or more); the chimney with its bayonet ears and lip seal G4; the Ø66 × 22 mm 200 cpsi honeycomb plug; the cap-skirt bead G5; **three** N42SH magnets 2.0 × 1.0 × 2.0 mm in the chimney rim (lead 12.6 item 7); three ribs on the cap skirt that the basket's notches key onto (lead 12.6 item 13). The 12 ribs are the only hard stop on the glass; the bayonet ramp brings them onto the glass in the last 5 degrees of the turn; 1.5 mm of spring travel keeps them on the glass (lead 12.4 item 10, 12.6 item 13; to be detailed, costed as a small 2K lip at the frame's ledge joint G10). Ask for the rib-height tolerance and how they check it, how they would provide the spring travel, a price for a spare cap with a 1.5 mm nozzle (the first fallback, lead 12.2 item 4), and whether the frame must be flame-retardant or metal (lead 9.8).
   - **Stamping-house request for the basket, as built.** Send the supplier notes at the end of `cad/PARAMS_v4.md` with the STEP file. 0.35 mm 304 (or 316); a solid drum Ø148 whose rim curls inward to snap over the cartridge's G5 bead, with three notches that key it to ribs on the cartridge's cap skirt (lead 12.6 item 13); a solid flange from r 50 to r 74 that falls 1.0 mm outward; a perforated cone from r 50 to r 41 at 38 degrees (11.4 mm along the slope); a solid dish Ø82. Holes R1.5 T2.0 (1.5 mm holes on a 2.0 mm staggered pitch): 5 rows, 717 holes, 12.67 cm² open, on the cone only; the lowest hole edge 1.0 mm or more above the dish floor, the highest 0.9 mm or more below the bend. **Holes cut or pierced from the food side inward:** the food side (the outside of the cone) smooth and free of burr; a raised edge of up to 0.15 mm on the inside is accepted (lead 12.4 item 8). A welded ledge ring (r 71.0 to 73.65, 0.4 mm, at z −31.05) is the cartridge's land, 2.0 mm under the frame (G10). A 2 × 40-mesh 304 sleeve, formed as a cone ring (26.0 cm² of open mesh face), is fixed inside the cone with a **continuous seam weld along both edges**, the lower seam a solid band, so no open mesh lies within 1.0 mm of the dish floor (lead 12.4 item 7). Finish in this order: bead-blast, weld, electropolish, passivate (lead 9.8). **Ask for both hole routes** (lead 12.3 item 12): (a) holes cut after forming, the route this document costs; (b) a flat blank perforated before forming, with measured holes next to both bends. Limits for either: 12.0 cm² or more open after forming, no hole longer than 2.0 mm, no burr on the food side. A pierce die after forming (c) may be quoted as a third option. Ask also for the flange flatness, the ledge weld, and whether a rolled-in bead could replace the ledge ring.
   - **Trim band** (the same stamping house): brushed 304, a flat ring 0.3 × 5 mm at r 157.4 to 162.4, butt-welded; it is inlaid in a groove of the rim with both steel edges covered by silicone lips, snapped in or insert-moulded, no adhesive (lead 12.4 item 13).
   - **Silicone moulder:** the rim in platinum-cured silicone (r 124 to 166, CAD V4) with four seats on one plane, the 10 in seal fin about 7 mm longer and tapered from 2.4 to 1.2 mm, and the groove with two lips for the trim band; quote compression moulding and LSR injection (lead 12.4 item 12). LSR glass gaskets 1.5 to 2 mm thick.
   - **Injection moulder:** the PPS hub (flange r 54, R3 rounds) and the nut with its posts and locking tab; the PBT-GF30 lower drum (deck with the Hall-switch pocket and the tail groove, skirt to the bottom edge, bellmouth and the sharp seam lower lip, its edge on the parting line, radius 0.2 mm or less, lead 12.1 item 1); the PBT-GF20 drum cap band with the 30-degree seam wall and four struts straight in the mould pull, one of them the hollow service strut with a 2.0 × 0.4 mm slot (no lifters, lead 12.3 item 10), the graphite body colour moulded in with a fine matte texture in the seam (no paint, lead 12.3 item 11), and the **anodised aluminium disc Ø40 × 1.5 insert-moulded flush as the centre of its top skin** (lead 12.6 item 1); the head, neck (with a 0.3 mm groove in the bore that the heat shield snaps into; ask whether the core can strip it or a ledge is better), top cap and button. Production and bridge tools.
   - **Fan OEM:** price, tooling and samples now, at the 1-D model's duty points (lead 12.4 item 2; `analysis/model/results/v2_fix.md`): Low 89 Pa at 3,976 rpm and 1.60 W; Medium 125 Pa at 4,741 rpm and 2.77 W (5.10 L/s of hot gas); High 216 Pa at 6,277 rpm and 6.58 W (7.21 L/s); the 8 W limit; rated 120 °C continuous. Ask for the motor leads through a hollow stator stem (`docs/electronics.md` Issue 42), and for a price on a motor with its driver built in and wound for the cell voltage (`docs/electronics.md` B9), for comparison only.
   - **Board house:** the head board and the fan board of `docs/electronics.md` Part B, every fan-board part rated for 125 °C ambient (section 4.3), with a window under the strip fire thermostat so its can sits on the plate, the main flex (12 mm, 2.5 mm power traces, soldered at both ends) and the five-trace tail (about 80 × 1.8 mm, signals only: the Hall switch and the exhaust sensor).
   - **Print and pack vendor:** the 355 × 355 × 160 mm kraft box, a moulded pulp tray that holds the rim with the basket clear of the floor, a die-cut collar round the head, and a 4-box master carton (lead 12.4 item 16; section 4.4). Ask for a drop test (ISTA 3A) before 1,000 boxes are ordered.
   - Ask every supplier for prices at 1,000 / 3,000 / 5,000, tooling cost and ownership, MOQ, sample cost and lead time.
2. **Buy the Gate 0 list ($707) and build the filter rig** around the Delta bench blower (G0-20, required: lead 9.7) and your own V1 blower (lead D6a).
3. **Order the Rev A list ($1,454) in week 0 as well** (spec 9.4), so the parts are in hand for the week-3 build. Start the hot Rev A tests only once the rig repeats within ±5 % (spec F0).
4. **Order the Rev B parts** as soon as the Rev A geometry holds: MJF shells with the taller 7530 cap, SLA light guides, the JLC head and fan boards, the machined seam-lip inserts. Order the printed fan wheels, outrunners and ESCs early (lead 9.7). Rev B totals $3,452, including about $790 of import duty on the China parcels.
5. **Before you show any V2 detail in public, file the provisional patent** (lead section 6). That includes photos of Rev B, renders and units handed to anyone without an NDA.
6. **Fix the landing page now.**
   - Remove the $49 VIP and $69 early-bird tiers.
   - Show no price until you have decided the ladder with the lead (section 9 shows the lead's ladder and the recommended one, shop price $109, launch $99, a capped early bird at $89, side by side).
   - Do not take paid reservations until the price and terms are final.
   - Any listing says the lid is simulated for induction, ceramic and electric hobs only, until the Rev A gas test has run (lead 12.1 item 4).
7. **Have the tariff rate checked before you set any price** (section 5.4 says what to check). It is the largest cost input you do not control.
8. **Size the campaign honestly** (section 7). With the tools, the certification, legal and insurance costs, a campaign on the lead's ladder must reach about 15,800 backers (about $1,405k pledged) to pay for delivery: 5.0 times the best campaign in this category (AirHood, 3,153 backers). On the recommended ladder it is about 9,400 (about $928k pledged), 3.0 times AirHood. Agree with the lead which levers in section 7.4 to use before you set a funding goal.
   - Those numbers assume an organic-led campaign (marketing 10 % of pledges). Your 17-step plan runs paid Meta ads before and during the campaign. At K12's ad-driven level (27 % of pledges) the campaign needs more than 100,000 backers at $89, 86,950 at $99, and 87,900 on the recommended ladder (`levers`). Keep paid ads to a small, measured test.
9. **Re-run this model when the first three quotes per commodity arrive** (K12). They replace most of the unverified numbers below.

---

## 2. Headline numbers

How to read this table: one number per row at the reference case (25 % duty, organic-led campaign); the note says what it rests on.

| Number | Value | Note |
|---|---|---|
| Prototype spend, all three stages (required items) | $5,614 | 20 % reusable instruments, tools, safety gear; 15 % import duty |
| Materials per lid at 1k / 10k (final D4 parts: spec D1 prices + lead changes) | $42.31 / $30.98 | recalled base (spec D1 4.1, K12); lead changes unverified |
| Ex-works at 1k / 5k / 10k | $54.31 / $42.14 / $37.50 | spec basis (sum of nominals) |
| Landed at 1k / 5k / 10k, 25 % tariff | $77.07 / $57.93 / $51.30 | tariff unverified |
| Delivered to a backer at 1k / 5k / 10k, 25 % tariff | $97.40 / $77.50 / $70.59 | landed + fulfilment + 4 % replacement reserve |
| Landed at 10k after cost-down, 10 % / 25 % | $40.65 / $47.35 | spec D1 4.3 cost-down path |
| Pilot unit cost, 50 / 300 units, landed at 25 % | $332 / $161 | no hard tooling |
| Hard tooling (spec list less the check-skirt, plus four added items; D4 changes) | $99,800 | +/-30 % |
| Lid mass (CAD V4 as installed, mass_table.json 1,094.7 g; CAD v3 was 1,098 g) | 1,095 g | 5 g under the 1,100 g target, 25 g under the 1,120 g limit; about 1,100-1,108 g expected as built (lead 12.6 item 9): the target missed by a few grams, the limit holds; all-silicone rim 1,085 g in CAD; 3.2 mm glass about 1,136 to 1,144 g as built (est.), over the limit |
| All one-time costs, CM route | $210,506 | $41,821 before the campaign, $168,685 after it |
| Contribution per backer at 5k units, 25 %: $79 / $89 / $99 / $109 | -$4.03 / $3.92 / $11.87 / $19.82 | after fees, fulfilment, reserve, 10 % marketing; $79 retail loses money at 1-5k in every retail channel |
| Backers needed to fund delivery, 25 %: $89 / $99 / lead's ladder / recommended ladder | 15,600 / 9,325 / 15,825 / 9,400 | AirHood reached 3,153, Oilvent 2,054 (R01, R02); ladders: 300 @ $79 + $89, or 300 @ $89 + $99 |
| Cartridge: landed each at 1k / 10k tier; 3-pack ($24.99) contribution on own site | $3.96 / $2.84; $3.04 to $6.39 | factory price $3.06 / $2.17 |

*(table `headline`; 25 % tariff is the reference case; see section 5.4)*

How to read this table: D3 is the cost structure the founder accepted; "first D4" is this morning's costing of lead sections 10 to 12.3 as CAD V4 builds them; "final D4" adds lead 12.4 to 12.6, electronics revision 4, the bigger box and the authors' corrections. "Moved in this reconcile" is final minus first D4.

| Number | D3 | First D4 (morning of 23 Nov) | Final D4 | Moved in this reconcile | Why it moved in this reconcile |
|---|---|---|---|---|---|
| Materials per lid, 1k / 10k | $38.07 / $27.50 | $41.03 / $29.95 | $42.31 / $30.98 | +$1.28 / +$1.03 | plate insert, shield and bright underside, five-trace tail, gap pad, three magnets, spring-travel allowance, continuous sleeve welds, inlaid trim, bigger box; less the seam spray and the PBT the plate displaces |
| Ex-works (factory price per lid), 1k / 5k / 10k | $49.26 / $37.90 / $33.58 | $52.79 / $40.88 / $36.34 | $54.31 / $42.14 / $37.50 | +$1.52 / +$1.26 / +$1.16 | the materials above plus scrap and the factory's overhead on them |
| Ex-works at 10k after the cost-down | $30.42 | $33.19 | $34.35 | +$1.16 | same cost-down steps (spec D1 4.3) |
| Sea freight per lid, 1k / 5k / 10k | $5.27 / $2.07 / $1.38 | $5.27 / $2.07 / $1.38 | $6.25 / $2.46 / $1.64 | +$0.98 / +$0.39 / +$0.26 | the 355 x 355 x 160 mm box is 20 % bigger than the 34 x 34 x 14.5 cm one |
| Landed in a US warehouse, 25 % tariff, 1k / 5k / 10k | $69.60 / $52.08 / $45.97 | $74.16 / $55.94 / $49.56 | $77.07 / $57.93 / $51.30 | +$2.91 / +$1.99 / +$1.74 | ex-works and freight, plus duty on the ex-works price and on $9.98 of tooling per lid (was $9.90) |
| Landed, 10 % tariff, 1k / 5k / 10k | $60.73 / $44.93 / $39.47 | $64.68 / $48.26 / $42.57 | $67.35 / $50.05 / $44.12 | +$2.67 / +$1.79 / +$1.55 | policy-change case only |
| Fulfilment per order (warehouse, postage, storage) | $15.61 | $15.61 | $16.58 | +$0.97 | 9 lb dimensional weight on UPS/FedEx instead of 8 lb; storage by volume |
| Delivered to a backer, 25 %, 1k / 5k / 10k | $88.62 / $70.40 / $64.05 | $93.36 / $74.41 / $67.78 | $97.40 / $77.50 / $70.59 | +$4.04 / +$3.08 / +$2.82 | landed plus fulfilment and the 4 % replacement reserve |
| Hard tooling | $94,000 | $99,000 | $99,800 | +$800 | no strut lifters or masking fixtures; service-strut core pin, plate insert location, magnet pockets, frame ledge lip, small drum cores, larger pulp tool |
| One-time costs before the campaign (founder-funded) | $39,899 | $41,338 | $41,821 | +$483 | prototype lists and dearer 50-unit pilot lids |
| One-time costs after the campaign | $162,305 | $167,805 | $168,685 | +$880 | tooling and its 10 % contingency |
| All one-time costs (contract-manufacturer route) | $202,204 | $209,143 | $210,506 | +$1,363 | the two lines above |
| Prototype spend: Gate 0 / Rev A / Rev B / total | $660 / $1,014 / $2,949 / $4,623 | $660 / $1,269 / $3,239 / $5,168 | $707 / $1,454 / $3,452 / $5,614 | +$47 / +$185 / +$214 / +$446 | the test items of lead 12.5 item 15 and electronics revision 4 (S1 stand-in, shield, film, second supply, laser, pump, gaussmeter, guard box, machined seam lips, protection kit), the fire thermostats for both stages, five more thermocouples, the closer mesh |
| Left per backer at 5k, 25 %: $79 / $89 / $99 / $109 | $3.07 / $11.02 / $18.97 / - | -$0.95 / $7.00 / $14.95 / $22.90 | -$4.03 / $3.92 / $11.87 / $19.82 | -$3.08 / -$3.08 / -$3.08 / -$3.08 | higher landed cost and fulfilment, a slightly higher reserve |
| Backers to fund delivery, 25 %: $89 / $99 / lead's ladder / recommended ladder | 9,575 / 7,225 / 9,650 / - | 12,325 / 8,400 / 12,500 / 8,475 | 15,600 / 9,325 / 15,825 / 9,400 | +3,275 / +925 / +3,325 / +925 | less left per backer and a little more tooling to pay for |
| Cartridge factory price, 1k / 10k; landed each at the 1k tier | $2.83 / $2.00; $3.67 | $2.95 / $2.09; $3.82 | $3.06 / $2.17; $3.96 | +$0.11 / +$0.08 | three magnets, spring-travel allowance |
| Lid mass | 1,098 g (CAD v3) | 1,079 g (CAD V4) | 1,095 g (CAD V4 as installed) | +16 g | CAD installed the fan board, plate, shield, flexes, thermostat, wider ledge ring, mesh band and basket hem, and corrected the basket to 71 g (mass_table.json 1,094.7 g); about 1,100-1,108 g expected as built (lead 12.6 item 9) |

*(table `d4_vs_d3`)*

**What moved in this reconcile, item by item.** How to read this table: each change of the final reconcile with what it adds per lid at 1,000 and 10,000 lids, or once; the bold rows are the running totals (parts, ex-works, landed, delivered, tooling, all one-time costs).

| What moved | Per lid @1k | Per lid @10k | One-time |
|---|---|---|---|
| Line 2a: Lead 12.4 item 13: trim band inlaid in a groove of the rim with both steel edges under silicone lips, snapped in (or insert-moulded); replaces the rolled edge over a bead | +$0.05 | +$0.04 | - |
| Line 7: Lead 12.4 item 7: the sleeve seam-welded continuously along both edges, the lower seam a solid band, instead of tack welds (about 31 s of rotary laser) | +$0.31 | +$0.31 | - |
| Line 8: Lead 12.6 item 7: three magnets in the chimney rim instead of one; lead 12.4 item 10, 12.6 item 13: allowance for the 1.5 mm spring travel that keeps the ribs on the glass (table cartridge_elements, final column) | +$0.11 | +$0.08 | - |
| Line 10: Lead 12.3 item 11, reconcile inputs A.3: no paint in the seam; the graphite body colour is moulded in with a fine matte texture: the spray allowance is removed | -$0.15 | -$0.10 | - |
| Line 10: Lead 12.6 item 1: aluminium plate Ø40 x 1.5 (6061 or 1050), anodised, knurled edge, Ø2.6 lead hole, insert-moulded flush as the cap band's skin centre (5.1 g; +2.3 g net in CAD) | +$0.28 | +$0.20 | - |
| Line 10: CAD V4 as installed: the plate replaces PBT in the skin (28.1 g of PBT against 30.9 g) | -$0.04 | -$0.03 | - |
| Line 11: Lead 12.6 items 2, 3: neck heat shield (aluminised polyimide film on a PPS ring, 0.4 g) and the bright low-emissivity underside of the head (film or metallised, r 25-35) | +$0.14 | +$0.10 | - |
| Line 16: Lead 12.6 item 1: fan board bonded to the plate on a 0.2 mm insulating gap pad (die-cut pad and pressing); the board itself is the first D4's second board | +$0.06 | +$0.04 | - |
| Line 17: Lead 12.6 items 7, 8: five-trace tail (about 80 x 1.8 mm, signals only, panelised with the main flex) carrying the Hall switch, potted in its grooves and the service-strut slot; exhaust-NTC leads joined to it. The fire thermostat moves onto the fan board against the plate (no loop to the guard): no price change | +$0.12 | +$0.09 | - |
| Line 18: Lead 12.4 item 16: box re-sized to 355 x 355 x 160 mm (12 % more board than the 34 x 34 x 14.5 cm box), a deeper pulp tray, a die-cut collar for the head, a larger master-carton share | +$0.40 | +$0.30 | - |
| **Materials per lid** | **+$1.28** | **+$1.03** |  |
| The same with scrap and the factory's overhead: **ex-works** | **+$1.52** | **+$1.16** |  |
| Sea freight: the 355 x 355 x 160 mm box (lead 12.4 item 16) | +$0.98 | +$0.26 | - |
| Duty and customs fees on the dearer lid and on the tooling assist | +$0.41 | +$0.31 | - |
| **Landed, 25 %** | **+$2.91** | **+$1.74** |  |
| Fulfilment per order: 9 lb billing weight and more storage | +$0.97 | +$0.97 | - |
| **Delivered to a backer, 25 % (with the 4 % reserve)** | **+$4.04** | **+$2.82** |  |
| Tooling: Cartridge cap (nozzle lip, 12 ribs, flared mouth, bayonet ramps) + chimney (three magnet pockets) + comb frame (family) | - | - | +$500 |
| Tooling: 2K seal over-mould (G4, G5; final: a lip at the frame's ledge joint G10 for the spring travel) | - | - | +$1,000 |
| Tooling: Lower drum (deck, skirt, bellmouth, sharp seam lip on the parting line; Hall pocket, tail groove and slot) | - | - | +$300 |
| Tooling: Drum cap band (seam upper wall, 4 straight struts, hollow service strut, plate insert) | - | - | -$1,000 |
| Tooling: Masking fixtures for a seam spray (removed: no paint, lead 12.3 item 11) | - | - | -$500 |
| Tooling: Packaging: pulp tray tool, box and collar dies, plates | - | - | +$500 |
| **Hard tooling** |  |  | **+$800** |
| Prototype lists (section 3) | - | - | +$446 |
| The 50-unit pilot (dearer lids, bigger box) | - | - | +$38 |
| Contingency (10 % of the tooling change) | - | - | +$80 |
| **All one-time costs** |  |  | **+$1,363** |

*(table `reconcile`; every item is unverified until quoted)*

The short version:
- At 1,000 to 5,000 units the lid lands in a US warehouse at about **$58 to $77**. A $79 retail price cannot carry that once delivery, fees and returns are paid (lead D8).
- **At 1,000 units no price up to $109 covers each unit's own cost** (-$15.98 at $89, -$8.03 at $99, -$0.08 at $109 per backer). At 5,000 they leave $3.92, $11.87 and $19.82.
- **The one-time costs set the scale.** They are about **$169k after the campaign** (tooling, certification, legal, insurance, contingency) and about **$42k before it**. The campaign size needed to pay for them is the real constraint (section 7).
- **Plainly: the campaign pays for delivery only if it reaches about 15,800 backers on the lead's ladder, or about 9,400 on the recommended one** (15,825 and 9,400 at 25 % duty; 15,600 at a single $89, 9,325 at $99). The category's best reached 3,153. A pilot run first, outside money or the levers of section 7.4 must cover the rest (section 9).
- **What D4 changed in cost against D3:** $4.24 of materials per lid at 1,000 units ($3.48 at 10,000), +$5,800 of tooling and +$990 of prototypes. The basket with its sleeve (+$1.78) and the electronics (+$1.36) are the largest parts of it. The final reconcile's share is +$1.28 of materials at 1,000 (+$1.03 at 10,000), +$800 of tooling and +$446 of prototypes; with the bigger box's freight and postage it takes $3.08 from every backer at 5,000.

---

## 3. Prototype shopping lists

**How to read the lists.**
- Prices are single-unit US prices from the named report. Check the cart before paying; listing prices move.
- A URL is shown only where a P-report gives one.
- "ORDER FIRST" marks long-lead items: glass samples, the PC dome, honeycomb, media samples, donor mini-pleat panels, OEM cartridge samples, custom prints (fan wheels included) and boards.
- "optional" items are left out of the totals.
- Import duty is charged on every China parcel, because the duty-free threshold is suspended (K12 4.4). The model carries 30 % of value plus $20 handling per parcel. That rate is unverified.

**What the lists build.**
- Glass samples at R 172 or on a 62 to 68 mm-rise form (lead 8.2), 3.0 mm only (lead 12.4 item 14), with no hole ring (lead 12.2 item 6).
- **The stepped basket** (RA-53, RB-30) from laser-cut 304 flats as `docs/build_and_test_plan.md` section 3.3 draws them: the drum strip with dovetails and J-slots, the flange with tabs, the cone sector with 701 open holes in five rows (98 % of production's area, because the lap has none), the Ø84 dish and the ledge ring with tabs, bonded with a food-grade neutral-cure silicone (G0-13). SendCutSend's thinnest 304 is 0.76 mm (P04): a 1.5 mm hole is then about half as long as it is wide (production: about a quarter), and the plan's handbook estimate puts the prototype holes within about 1 Pa of production at Medium. A printed cone serves the cold fog runs.
- **The flame-trap mesh** (RA-31) is the closest standard cloth to production: 40-mesh with 0.0065 in wire, about 1 Pa less loss than production on the cold rig (est.). The web-confirmed 0.010 in cloth is the fallback, about 8 Pa more (lead 12.5 item 13).
- **Test cartridges** are Ø138 discs cut from an off-the-shelf mini-pleat panel with 10 mm pleats (9.5 to 10.5 mm), potted into printed Ø146 frames (lead 9.2, 10.2, 12.5 item 12). A spare cap with a 1.5 mm nozzle (RA-52: the lip crest 0.5 mm higher and the ribs 0.5 mm shorter) is the first fallback if fume reaches the glass (lead 12.2 item 4, 12.5 item 11).
- **Rule S1 in the production heat configuration** (lead 12.1 item 5, 12.6 item 6): the dummy cell (RA-12) sits in the head with an 82 Ω 2 W heater resistor beside it (RA-47, 0.30 W at 4.95 V) standing in for the head electronics, a 22 Ω heater on an aluminium disc at the foot of the neck standing in for the fan board (RA-56, 0.3 / 0.5 / 1.35 W at Low / Medium / High), the neck heat shield (RA-57) and the reflective film under the head (RA-58), the two heaters on two bench supplies (G0-02, RA-59). In still air the dummy must stay under 48 °C after a 20-minute cook at Medium and under 55 °C after 60 minutes at any speed, with the step-up applied by hand at 52 °C (Low to Medium only, lead 12.6 item 5). Only then does a live cell go in the head. The taped-seam experiment (S5) runs in Rev A in any case (lead 12.6 item 6; tape shims in RA-51).
- **The sensor test plugs** (RA-48): 15 one-percent resistors on pigtails, including 3.16 kΩ and 4.12 kΩ for the cell step-up and 5.23 kΩ and 5.9 kΩ for the charge fold-back (`docs/electronics.md` A3, A9).
- **Eight thermocouple channels** (RA-36 with RA-49): the 20-minute sear, S1, S5 and the gas test log the make-up air in the inlet gap, the exhaust, the drum top beside the neck and the air under the head rim (lead 12.6 item 12) at the same time as the dummy cell, the room and the pan; on the flame tests the eighth channel is the inlet guard beside the fire thermostat (TG, RA-37). Rev B gets fourteen thermocouples of its own (RB-28): six on unit 1's dome and air path, TD and TU on both units, one per unit on the plate beside the plate thermostat (TPL), and two spares.
- **The fire thermostats** (lead 12.6 item 8, revised at 18:00): Rev A clips a KSD-class thermostat to its metal inlet guard, one each at 150, 170 and 190 °C (RA-63, as `docs/electronics.md` A3 lists them; the earlier lists missed them). Rev B tries the production position: a strip thermostat at about 150 °C, with 140 and 160 °C samples, clamped to the plate at the foot of the neck (RB-10). Tests A10 and S3 time both.
- **Light and air for the dome tests** (lead 12.5 item 15): a fog machine (RA-50) for the timed dome-sweep test and smoke at the seam (lead 10.7, 12.1 item 7), a 532 nm line laser of 5 mW or less with goggles for the light sheet (RA-60), and a small sampling pump for the fume-on-glass test (RA-61). **15- and 30-degree seam inserts** (RA-51); **the PC dome drilled with the fallback hole ring** and taped shut (RB-01, RB-26; lead 10.7). Rev B compares **machined seam-lip inserts** with 0.2 mm and 0.5 mm edges (RB-32, lead 12.4 item 15).
- **A gaussmeter and a few magnets of the size CAD draws** (2.0 × 1.0 × 2.0 mm, RA-62) to measure the field at the cartridge sensor (`docs/electronics.md` Issue 41).
- **The gas test** (lead 12.1 item 4): a gas hob if you have none (RA-54) and a CO alarm (RA-55). It runs a medium flame with the 12 in and the 10 in pan, logging the inlet gap, the exhaust and the head.
- **Safety kit** (G0-24: glasses, cut-resistant and nitrile gloves, masks) from Gate 0 on, and a **clear guard box** for every first and proof spin of a printed wheel (RB-31).
- The Delta bench blower (G0-20) is required; the anemometer (RA-45) stays optional (lead 9.7).
- The light ring is the 24-pixel ring (RA-21, RB-22; lead 9.6). The pack connector is rated 3 A or more (XT30, never JST-PH), and a high-side switch makes "off" a true off (RA-46; lead 9.6).
- **Rev B fan (lead 9.7):** the planned route is a printed 80 mm wheel on a small outrunner with a sensorless ESC (RB-19, RB-20). The fallback is a taller swap-in drum cap (+14 mm) that takes the Same Sky 7530 (RB-21, RB-05), so Rev B never waits on the wheel. Rev B runs tethered from the Rev A electronics box until the in-head board (RB-04) and its fan boards, plates, flexes and five-trace tails (RB-27) arrive.
- The first prototype keeps an all-silicone donor rim; the stainless trim band is the production baseline (lead 8.4). The donor rims fit 10 to 12 in pans, so the 12.5 in seat gets a cast ring (RB-24; lead 9.7).

### 3.1 Gate 0: filter test rig with the Delta bench blower and your V1 blower

**Purpose:** spec tests F0 and F1.
- Measure the pressure drop and the particle efficiency of flat media sheets at 5.3 cm/s.
- Then test Ø138 discs cut from a mini-pleat panel (G0-22), potted into printed Ø146 frames, at cold-equivalent Low, Medium and High flows. Through the whole V2 air path your V1 blower moves about 3.7 L/s cold on the bench (2.3 L/s with hot gas; `analysis/model/results/v2_fix.md`): enough for Low (3.0 L/s), not for Medium (4.0 L/s) or High (6.0 L/s). Medium and High need the Delta (G0-20).
- Pass mark: the rig repeats within ±5 % in pressure drop and ±5 points in efficiency.

**What to look for in a donor panel (G0-22).** P02 found no panel with the right pleat depth, so this item is unverified. Look for:
- a flat "mini-pleat" panel (pleats held by thin glue beads or threads, not by metal separators);
- pleats 10 mm deep (9.5 to 10.5 mm), so the panel is about 10 to 13 mm thick. A 12 mm pack does not fit: the plenums above and below the pack are only 2.6 and 4 mm (lead 12.5 item 12);
- a pleat pitch of about 2 to 3 mm (count the pleats over 50 mm: 17 to 25);
- a face of at least 146 × 146 mm for each Ø138 disc;
- glass-fibre (HEPA or EPA-type) media if you can tell. Many panel filters use a charged synthetic: that is fine for fit, flow and pressure, but take efficiency from the glass sheets (G0-07, G0-08), as spec 4.4 says.

Replacement filters for small panel-type air purifiers are the place to start. Measure one with calipers before you buy more.

How to read this table: one row per item; "Subtotal" is unit price times quantity; the last two rows add the import duty and the stage total.

| ID | Item | Exact part | Vendor | URL (from P-report) | Unit | Qty | Subtotal | Status (source) | Flag |
|---|---|---|---|---|---|---|---|---|---|
| G0-01 | Bench suction source | Founder's V1 blower (97x33 class per P01; 12 V, 0.25 A rated) | owned | - | $0.00 | 1 | $0.00 | owned; lead D6(a); P01 s3.3 |  |
| G0-02 | Bench power supply | 0-30 V, 5 A, adjustable current limit (any brand) | electronics retailer | - | $55.00 | 1 | $55.00 | recalled; K08 s8.2 P17 ($50-60) |  |
| G0-03 | Differential pressure sensor | Sensirion SDP810-500Pa (I2C) | DigiKey / Mouser | - | $35.00 | 2 | $70.00 | recalled; K08 P16 ($30-40); K10 C7 |  |
| G0-04 | Logger microcontroller | Seeed Studio XIAO RP2040 | Seeed / DigiKey | - | $5.40 | 1 | $5.40 | web-confirmed; P03 #7 (launch price; resellers $5-13) |  |
| G0-05 | PM sensor, upstream and downstream | Plantower PMS5003 (or Sensirion SPS30) | Adafruit / Amazon | - | $20.00 | 2 | $40.00 | recalled; K10 C7 ($15-55) |  |
| G0-06 | Printed rig parts | Filament (PETG or ASA) for the 100 mm duct, flat-sheet holder, ISO orifice plate, Ø146 frames and test caps for the Ø138 cut discs, a printed stepped Ø148 basket (cone r 50 to 41 with the R1.5 T2.0 holes) for the path test | makerspace / own printer | - | $25.00 | 1 | $25.00 | recalled; K06 A7; spec F0, F1; CAD V4 |  |
| G0-07 | Particulate media, candidate 1 (lead decision D3) | F9/E10-low wet-laid glass-microfibre media, about 1 m2 sample | Ask Hollingsworth & Vose, Lydall/Alkegen or Ahlstrom for samples; else a 'glass fibre filter media' sheet (Amazon/eBay) | - | $40.00 | 1 | $40.00 | part unverified, price recalled; K06 A7/A8 ($15-40/m2, LOW); no P02 source | ORDER FIRST |
| G0-08 | Particulate media, candidate 2 (lead decision D3) | E10 wet-laid glass-microfibre media, about 1 m2 sample | same as G0-07 | - | $40.00 | 1 | $40.00 | part unverified, price recalled; K06 A7 ($15-40/m2, LOW) | ORDER FIRST |
| G0-09 | Particulate media, candidate 3 (lead decision D3; charged H12-H13 composite) | Levoit Core Mini-RF compatible 3-in-1 H13 filter, 2-pack (third party); cut for media | Walmart Business | https://business.walmart.com/ip/2-Pack-Core-Mini-Replacement-Filter-Compatible-with-Levoit-Core-Mini-Air-Purifier-3-in-1-H13-True-HEPA-Filter/19886202195 | $19.99 | 1 | $19.99 | web-confirmed; P02 #1 |  |
| G0-10 | Carbon honeycomb sample, 200 cpsi | Activated-carbon honeycomb block 100 x 100 x 50 mm, 200 cpsi | Alibaba | https://www.alibaba.com/product-introduction/Factory-Customized-Formaldehyde-and-Odor-Removal_1601298711166.html | $10.00 | 2 | $20.00 | web-confirmed; P02 #7 ($3/pc at 2-499; samples about $10/piece) | ORDER FIRST |
| G0-11 | Carbon honeycomb sample, 300 cpsi | Activated-carbon honeycomb block 100 x 100 x 50 mm, 300 cpsi | Alibaba | https://china.org.ru/product/1600920872265 | $10.00 | 2 | $20.00 | web-confirmed; P02 #7 (size and cpsi options) | ORDER FIRST |
| G0-12 | Air freight for the honeycomb parcel | Sample courier | seller | - | $40.00 | 1 | $40.00 | unverified; estimate |  |
| G0-13 | Sealing silicone (rig joints and the bonded joints of the prototype basket; reconcile inputs C.7) | Food-grade neutral-cure (alkoxy or oxime) RTV silicone sealant, high-temperature rated, FDA 21 CFR 177.2600 on its data sheet, 1 tube | hardware store / McMaster-Carr (not scouted) | - | $15.00 | 1 | $15.00 | unverified; lead decision via reconcile inputs C.7; K06 (neutral cure near filter media and carbon) |  |
| G0-15 | Smoke sources | Incense sticks, smoke pellets, smoke pen | hardware store | - | $15.00 | 1 | $15.00 | recalled; K06 C4; K10 C7 |  |
| G0-16 | Gravimetric scale | 0.01 g pocket scale | Amazon | - | $20.00 | 1 | $20.00 | recalled; K10 C7 ($15-30) |  |
| G0-17 | Rig wiring | Breadboard, jumpers, 4 mm silicone tubing, USB cable | Amazon | - | $20.00 | 1 | $20.00 | recalled; K08 s8.2 |  |
| G0-18 | Fire safety (heated-oil smoke tests start here) | Kitchen fire extinguisher rated for cooking oil (Class K, or B) + fire blanket | hardware store | - | $60.00 | 1 | $60.00 | recalled; K11 s13.3; spec S3 |  |
| G0-19 | Reference media (optional) | VXB high-efficiency MERV 13 filter material, 23 ft2 roll | VXB | https://vxb.com/products/high-efficiency-filter-material-for-custom-cut-air | $100.00 | 1 | $100.00 | web-confirmed; P02 #2 | (optional) |
| G0-20 | Bench blower for the High-speed points (required, lead 9.7) | Delta BFB1012VH-AF00 (97x33, 486 Pa, 18 W, PWM + tach) | DigiKey | https://www.digikey.hk/en/products/detail/delta-electronics/BFB1012VH-AF00/2560696 | $35.00 | 1 | $35.00 | part web-confirmed, price unverified; P01 #3 (price not seen) |  |
| G0-22 | Donor mini-pleat panels for the test cartridges (lead 9.2, 12.5 item 12) | Flat mini-pleat panel filter: pleat depth 10 mm (9.5 to 10.5 mm only), pitch about 2-3 mm, face at least 146 x 146 mm (one Ø138 disc per square, for a Ø146 frame), glass-fibre (HEPA/EPA-type) media preferred | not scouted: P02 found no panel with these numbers; look among replacement filters for small panel-type air purifiers | - | $25.00 | 3 | $75.00 | unverified; lead 9.2, 12.5 item 12; spec 4.4, Issue 22; P02 has no suitable panel | ORDER FIRST |
| G0-23 | Potting silicone for the cut discs | Neutral-cure (alkoxy or oxime) high-temperature RTV silicone, 1 tube | hardware store / McMaster-Carr | - | $15.00 | 1 | $15.00 | unverified; spec 4.4; K06 (neutral cure for filter media); not in P04 |  |
| G0-24 | Personal protection kit (reconcile inputs C.5; lead 12.5 item 15) | Safety glasses (2), cut-resistant gloves (1 pair), nitrile gloves (1 box), P2 / N95 masks (10) | hardware store / Amazon | - | $45.00 | 1 | $45.00 | unverified; build plan section 1 and week 0; general prices, not scouted |  |
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $32.00 | unverified (K12 4.4) |  |
|  | **Gate 0 total (required)** |  |  |  |  |  | **$707.39** | optional extra $100.00 |  |

*(table `proto_Gate_0`)*

**Safety, Gate 0.**
- **Fire.** The heated-oil smoke source is a fire risk.
  - Heat small amounts of oil only, on a hot plate, never left alone.
  - Keep the extinguisher (G0-18) and a lid within reach.
  - Never use water on an oil fire.
  - Work in a ventilated area.
- **Dust.** Cutting glass-microfibre media and mini-pleat panels and coring the carbon honeycomb make irritating dust (general practice, not from a report).
  - Wear nitrile gloves, safety glasses and an N95 / FFP2 mask (the kit is G0-24).
  - Cut the discs and core the honeycomb outdoors or under extraction.
  - Clean up with a damp cloth, not compressed air.
- **Silicones.** Let them cure in a ventilated place. Use neutral-cure silicones only: G0-23 on filter media, the food-grade G0-13 for rig joints and the basket. RTV108 (acetoxy cure) is no longer in the lists: its acetic acid is soaked up by carbon and attacks metal joints (K06 audit; reconcile inputs C.7).
- **Delta blower.** It is an 18 W fan with an exposed inlet on the bench: keep fingers and loose sleeves clear, and run it from the bench supply with the current limit set (general practice).
- **Lithium.** There is none at this stage. The blowers run from the bench supply.

### 3.2 Rev A: works-like mule on a metal basting-cover dome

**Purpose:** spec tests A1 to A5 on electric and induction hobs, with the CBM-7530BF-150 in a printed adapter deck (lead D6b); the dome-sweep fog test on the PC dome, the fume-on-glass test and the seam smoke test (lead 10.7, 12.1 item 7, 12.5 item 15); rule S1 in the production heat configuration and the taped-seam experiment S5 (lead 12.1 item 5, 12.6 item 6); the 20-minute sear log; and the gas test (lead 12.1 item 4). Medium is 4.0 L/s (lead 12.4 item 1). The 7530 moves about 3.7 L/s hot at full speed (1-D model), so on Rev A Medium and High both run it flat out (`docs/electronics.md` Issue 25); A5 measures its noise, and Medium moves toward 3.6 L/s only on measured data (noise above 45 dBA, and at the lower flow the exhaust at 73 °C or less, S1 with 3 K or more to spare and the fog test passing). The printed 80 mm wheel is the Rev B fan and is in the Rev B list (lead 9.7). The electronics box built here (charger, boosts, XIAO, 24-pixel ring, fan-supply switch) also drives Rev B until its own board arrives.

How to read this table: as Gate 0. RA-47 to RA-55 are the items the first D4 costing added; RA-56 to RA-63 are the items of the final reconcile (S1 in the production heat configuration, the light sheet, the sampling pump, the gaussmeter, the guard thermostats).

| ID | Item | Exact part | Vendor | URL (from P-report) | Unit | Qty | Subtotal | Status (source) | Flag |
|---|---|---|---|---|---|---|---|---|---|
| RA-01 | Dome mule | 12 in round stainless basting / melting cover (e.g. Blackstone 12 in) | Walmart | walmart.com/ip/12968711060 | $18.00 | 1 | $18.00 | web-confirmed; P04 #2 ($9.50-25.97 range) |  |
| RA-02 | Hole saw for the 92 mm hole | 3-5/8 in (92 mm) bi-metal hole saw + arbor with pilot bit | hardware store | - | $45.00 | 1 | $45.00 | recalled; spec 4.4; K10 A2 ($20-40 + $15-25 arbor) |  |
| RA-03 | Hole saw for honeycomb plugs | 2-3/4 in (70 mm) bi-metal hole saw (leaves about a 66 mm plug; check the kerf) | hardware store | - | $20.00 | 1 | $20.00 | recalled; K06 B9 (cut a core with a hole saw) |  |
| RA-04 | Rim donor and weight baseline | Walfos universal lid, tempered glass, silicone rim, fits 10/11/12 in (ASIN B087F5ZXF8) | Amazon | amazon.com/dp/B087F5ZXF8 | $20.00 | 2 | $40.00 | part web-confirmed, price recalled; P04 #1 (price $15-25 recalled) |  |
| RA-05 | In-puck fan (lead D6b) | Same Sky CBM-7530BF-150-493-22 (12 V, PWM + tach) | DigiKey (search the MPN) | https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22 | $23.00 | 2 | $46.00 | part web-confirmed, price web-confirmed (sibling); P01 #1 (-20 sibling SGD 29.74 = about $23; no USD listing for -22) |  |
| RA-06 | 12 V fan rail | Pololu U3V70F12 12 V step-up regulator (#2895) | Pololu | https://www.pololu.com/product/2895 | $22.95 | 1 | $22.95 | web-confirmed; P03 #5 |  |
| RA-07 | 5 V rail | Pololu U3V70F5 5 V step-up regulator (#2891) | Pololu | https://www.pololu.com/product/2891 | $21.50 | 1 | $21.50 | part web-confirmed, price recalled; P03 #4 (price $20-23 recalled) |  |
| RA-08 | Charger + power path | Adafruit bq24074 USB-C charger, PID 4755 | Adafruit | https://www.adafruit.com/products/4755 | $14.95 | 1 | $14.95 | web-confirmed; P03 #3 |  |
| RA-09 | Bench cell (off the stove only) | Samsung 35E 18650, protected button top | 18650BatteryStore | https://18650batterystore.com/products/samsung-35e-protected | $11.99 | 1 | $11.99 | web-confirmed; P03 #1 |  |
| RA-10 | Lead D7 cell | Samsung 30Q 18650 (bare) | 18650BatteryStore | https://www.18650batterystore.com/products/samsung-30q | $7.00 | 2 | $14.00 | part web-confirmed, price unverified; P03 #1b (specs); price typ. $5-8 not captured |  |
| RA-11 | Cell protection for the 30Q | 1S protection board, over-current trip 5-6 A or more, UV 2.8 V (not a DW01 + single-8205A board) | not scouted | - | $4.00 | 2 | $8.00 | unverified; spec 5.3.1; P03 s4 item 7 |  |
| RA-12 | Dummy cell | Aluminium 18 x 65 mm slug with an NTC or thermocouple taped on (never a dead or discharged Li-ion cell) | own / makerspace scrap | - | $5.00 | 1 | $5.00 | recalled; K08 s8.1 stage A; K11 13.3 test 3 (auditor) |  |
| RA-13 | Cell holder | Keystone 1043 18650 holder, PC pin | DigiKey 36-1043-ND | https://www.digikey.com/en/products/detail/keystone-electronics/1043/2745669 | $2.90 | 2 | $5.80 | web-confirmed; P03 #2 |  |
| RA-14 | Puck microcontroller | Seeed Studio XIAO RP2040 | Seeed / DigiKey | - | $5.40 | 1 | $5.40 | web-confirmed; P03 #7 |  |
| RA-15 | Exhaust NTC | Analog Technologies ATH10K1R25 glass-bead NTC (-40 to 270 C) | DigiKey | https://www.digikey.de/en/products/detail/analog-technologies/Thermistor-ATH10K1R25/18666326 | $5.00 | 2 | $10.00 | part web-confirmed, price unverified; P03 #10 (price not captured) |  |
| RA-16 | Cell and board NTC | Adafruit 10 k 3950 1 % epoxy thermistor | Adafruit / Pi Hut | - | $4.00 | 2 | $8.00 | part web-confirmed, price recalled; P03 #10 (about $4) |  |
| RA-17 | Pack thermal cut-off | Bourns SC72AAA resettable 72 C mini-breaker | DigiKey | https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083 | $1.50 | 2 | $3.00 | part web-confirmed, price unverified; P03 #11 (price not captured) |  |
| RA-18 | Fuse | ATM in-line fuse holder with 3, 4 and 5 A fuses | Amazon | - | $14.00 | 1 | $14.00 | recalled; K08 s8.2 P3; K11 audit (use 5 A) |  |
| RA-19 | Cartridge interlock sensor | Micropower omnipolar Hall switch, 1.65-5.5 V, open-drain, on a breakout (type as electronics.md HS1) | not scouted | - | $3.00 | 2 | $6.00 | unverified; spec 5.3.1; electronics.md A3 |  |
| RA-20 | Interlock magnets | K&J Magnetics N42SH disc D41SH (1/4 x 1/16 in) | K&J Magnetics | kjmagnetics.com/d41sh-neodymium-high-temp-disc-magnet | $0.32 | 10 | $3.20 | web-confirmed; P04 #16 |  |
| RA-21 | Light ring (lead 9.6: 24 pixels) | Adafruit NeoPixel ring, 24 x 5050 RGBW (65.5 mm OD) | Adafruit | https://www.adafruit.com/categories/184 | $19.95 | 1 | $19.95 | web-confirmed; P03 #8 |  |
| RA-22 | Button | Adafruit 16 mm rugged metal momentary pushbutton (PID 559) | Adafruit | https://www.adafruit.com/product/559 | $6.00 | 1 | $6.00 | part web-confirmed, price recalled; P03 #9 (price $5-7 recalled) |  |
| RA-23 | Fan power meter | INA219 current/power breakout | Adafruit / generic | - | $10.00 | 1 | $10.00 | recalled; K08 s8.2 P8 |  |
| RA-24 | Wiring and sundries | Silicone wire 20/22/26 AWG, XT30 pack connectors, JST-XH signal pigtails, heat-shrink, Kapton, perfboard, passives, the SW1 master switch (rocker or toggle, 5 A or more at 12 V DC; about $3, electronics.md A3) | Amazon / Adafruit | - | $60.00 | 1 | $60.00 | recalled; K08 s8.2 P13-P15; electronics.md A3 (SW1, wires W7 and W8) |  |
| RA-25 | Hot-side print material | Bambu Lab PPS-CF filament, 0.75 kg (hub, nut, 7530 adapter deck; anneal) | Bambu Lab / MatterHackers | - | $70.00 | 1 | $70.00 | part web-confirmed, price recalled; P04 #18 (specs); price $40-90 recalled |  |
| RA-26 | Shell print material | Bambu Lab PAHT-CF filament (puck shell, head, neck) | Bambu Lab / MatterHackers | - | $60.00 | 1 | $60.00 | part web-confirmed, price recalled; P04 #18 (specs); price $40-90 recalled |  |
| RA-27 | Hardened nozzle (optional) | Hardened-steel nozzle for CF filaments | printer maker | - | $25.00 | 1 | $25.00 | recalled; K10 s0 item 7 | (optional) |
| RA-28 | Threaded inserts | CNC Kitchen brass heat-set inserts, M3 standard, 100 pcs | Prusa | prusa3d.com/product/heat-set-inserts-m3-standard-100-pcs | $10.99 | 1 | $10.99 | web-confirmed; P04 #14 |  |
| RA-29 | Bayonet detent | McMaster 18-8 stainless ball-nose spring plunger, M3 | McMaster-Carr | mcmaster.com/plungers/thread-size~m3 | $5.00 | 3 | $15.00 | part web-confirmed, price recalled; P04 #15 ($3-8 recalled) |  |
| RA-31 | Flame-trap mesh (lead 12.5 item 13: as close to production as the list allows) | 304 woven wire cloth, 40 x 40 mesh, 0.0065 in (0.165 mm) wire (about 0.47 mm opening, about 55 % open), 12 x 12 in; 0.007 in (0.18 mm) wire is the exact production match if a seller lists it | Alcobra Metals (P04 page), McMaster-Carr or TWP: ask for the 0.0065 in grade | alcobrametals.com/stainless/wire-cloth-mesh | $20.00 | 1 | $20.00 | unverified; spec 3.2 (production 0.18 mm wire, 0.455 mm opening, about 51 % open); P04 #7 found only 0.010 in wire ($13.62-37.48 by size) |  |
| RA-32 | Gasket sheet | Zoro Select FDA silicone sheet, 60A, 1/16 in x 12 x 12 in (BULK-RS-S60CLRFDA-9, Zoro item G7806539) | Zoro | - | $11.65 | 2 | $23.30 | web-confirmed; P04 #8 (part BULK-RS-S60CLRFDA-9) |  |
| RA-33 | O-ring cord | Zoro Select silicone round cord, 1/8 in x 5 ft, 70A | Zoro | zoro.com/zoro-select-silicone-round-cord-18-d-5-l-70a-zusa-rc-1041/i/G702586199 | $4.85 | 1 | $4.85 | web-confirmed; P04 #10 |  |
| RA-34 | Casting silicone (G1/G2 gaskets, 12.5 in rim ring) | Smooth-On SORTA-Clear 37, 2 lb trial unit | Smooth-On | shop.smooth-on.com/sorta-clear-37 | $41.29 | 1 | $41.29 | web-confirmed; P04 #11 |  |
| RA-35 | Cartridge build consumables | One more tube of neutral-cure potting silicone and PET scrim offcuts for four or more cut-disc cartridges | various | - | $20.00 | 1 | $20.00 | unverified; spec 4.4 (cartridges x4 or more); lead 9.2 |  |
| RA-36 | Temperature logger | 4-channel K-type thermocouple SD logger | Amazon | - | $60.00 | 1 | $60.00 | recalled; K08 ($25-90); K10 C7 |  |
| RA-37 | Thermocouples | Glass-braid K-type thermocouples, 30-36 AWG, 11 pieces | Amazon / Omega | - | $3.00 | 11 | $33.00 | recalled; K10 C7 ($2-6 each); electronics.md A7 (TG) |  |
| RA-38 | Dome pressure sensor | Sensirion SDP810-125Pa | DigiKey / Mouser | - | $35.00 | 1 | $35.00 | recalled; K10 C7 ($25-45) |  |
| RA-39 | Noise measurement | miniDSP UMIK-1 USB measurement microphone + REW (free) | miniDSP / Amazon | - | $100.00 | 1 | $100.00 | recalled; K10 C7 ($80-110) |  |
| RA-40 | Surface temperature | IR thermometer | hardware store | - | $30.00 | 1 | $30.00 | recalled; K10 C7 |  |
| RA-41 | Lithium safety | Lithium charging bag | Amazon | - | $10.00 | 1 | $10.00 | recalled; K08 s8.2 P17 |  |
| RA-42 | Charging check | USB-C in-line power meter | Amazon | - | $15.00 | 1 | $15.00 | recalled; K08 s8.2 P17 |  |
| RA-45 | Air velocity (optional, lead 9.7) | Hot-wire anemometer, Testo 405i class | Testo / Amazon | - | $120.00 | 1 | $120.00 | recalled; K10 C7 ($100-140) | (optional) |
| RA-46 | Fan-supply switch (lead 9.6) | High-side switch: logic-level P-MOSFET (at least 20 V and 8 A continuous, R_DS(on) 30 mΩ or less at V_GS -2.5 V; it carries up to about 3.4 A), small NPN or N-MOSFET gate driver and resistors, on perfboard | Amazon / DigiKey (commodity; not scouted) | - | $5.00 | 1 | $5.00 | unverified; lead 9.6; electronics.md A9 stage 1 |  |
| RA-47 | S1 heater (lead 12.1 item 5) | 82 ohm 2 W metal-oxide or wirewound resistor (0.30 W at 4.95 V), 2 pieces; mounted on a scrap of FR-4 the size of one head-board half with a 26 AWG silicone pair | DigiKey / Mouser (commodity) | - | $1.00 | 2 | $2.00 | recalled; electronics.md A3 (RH), A10; _d4_notes_electronics item 36 |  |
| RA-48 | NTC test plug set (electronics.md A9 stages 7 and 8) | 1 % metal-film resistors 10 k, 5.9 k, 5.23 k, 4.12 k, 3.9 k, 3.3 k, 3.16 k, 2.7 k, 2.2 k, 1.8 k, 1.0 k, 560, 330, 180 ohm and 33 k, each on its own JST-XH 2-pin pigtail | DigiKey / Mouser (commodity) | - | $8.00 | 1 | $8.00 | part recalled, price unverified; electronics.md A3, A9; _d4_notes_electronics item 36 |  |
| RA-49 | Second temperature logger (8 channels in all) | 4-channel K-type thermocouple SD logger, same model as RA-36 | Amazon | - | $60.00 | 1 | $60.00 | recalled; K08 ($25-90); K10 C7; lead 12.1 items 4 and 7 |  |
| RA-50 | Fog source for the dome-sweep and seam tests (lead 10.7, 12.1 item 7) | Mini fog machine, 400 W class, water-glycol fluid, with a thin metal tube (about 4 mm stainless or copper) to feed fog at the pan floor | Amazon / music store | - | $50.00 | 1 | $50.00 | part recalled, price unverified; K10 flow visualisation ($20-60); build plan, dome-sweep fog test |  |
| RA-51 | Seam inserts for the Rev A drum (lead 12.1 item 7) | One 15-degree and one 30-degree seam insert, printed in PAHT-CF (RA-26), plus three 25-30 degree tape shims for the taped-seam experiment | own printer / makerspace | - | $10.00 | 1 | $10.00 | unverified; lead 12.1 items 5 and 7, 12.6 item 6; CAD V4 seam (4.55 mm face, 6.5 mm passage) |  |
| RA-52 | Spare cartridge cap with a 1.5 mm nozzle (lead 12.2 item 4, 12.5 item 11) | Cap printed in PPS-CF (RA-25) and annealed: as the 2.0 mm cap, with the nozzle lip crest 0.5 mm higher and the 12 ribs 0.5 mm shorter, so the cap stays where it is and only the nozzle closes (CAD nozzle_gap = 1.5) | own printer / makerspace | - | $10.00 | 1 | $10.00 | unverified; lead 10.4 item 2, 12.2 item 4, 12.5 item 11 |  |
| RA-53 | Stepped basket and guard blanks, 2 sets (lead 12.2 item 1; build plan 3.3) | Laser-cut 0.76 mm 304 flats, per set: B1 drum strip 465.1 x 17.6 mm with dovetail ends and three J-slots; B2 flange annulus r 51.0-73.55 with 16 tabs; B3 cone sector (R 52.88 to 64.29, 289.06 degrees, top flap to R 67.8 in 24 tabs, six bottom tabs) with 701 holes Ø1.5 in five rows; B4 dish Ø84; B5 ledge ring r 71.0-73.55 with six tabs; B6 inlet-guard disc Ø73.9 with Ø4 holes | SendCutSend | - | $45.00 | 2 | $90.00 | part web-confirmed, price unverified; P04 s2 (0.76 mm thinnest 304; $39 minimum order); build plan 3.3 (flats and hole rows); CAD V4 |  |
| RA-54 | Gas hob for the gas test (lead 12.1 item 4) | Your kitchen gas hob if you have one; otherwise a single-burner propane stove on a hose to a separate cylinder, with its regulator | hardware / camping store | - | $45.00 | 1 | $45.00 | unverified; lead 9.4, 12.1 item 4; spec A3 |  |
| RA-55 | Carbon monoxide alarm for the gas tests | Plug-in or battery CO alarm (UL 2034 class) | hardware store | - | $25.00 | 1 | $25.00 | recalled; general practice; lead 12.1 item 4 (gas flame gases reach the inlet) |  |
| RA-56 | S1 fan-board stand-in RF (lead 12.6 item 6; electronics.md A3, A10) | 22 ohm 5 W wirewound resistor glued with thermal adhesive to an aluminium disc Ø33 x 1.5 (scrap, or a spare Ø40 plate), 24 AWG silicone pair | DigiKey / Mouser (commodity) + scrap | - | $3.00 | 2 | $6.00 | recalled; electronics.md A3 (RF), A10; _d4_notes_electronics R4-B item 5 |  |
| RA-57 | Neck heat shield SH for S1 (lead 12.6 item 2; electronics.md A3) | Polyimide film 25-50 µm aluminised on both sides, a small sheet (makes several Ø46.5 discs), on printed PPS or PETG rings | Amazon / electronics retailer (not scouted) | - | $12.00 | 1 | $12.00 | unverified; electronics.md A3 (SH), B6; _d4_notes_electronics R4-B item 5 ($10-15) |  |
| RA-58 | Low-emissivity film UF for the head underside (lead 12.6 item 3; electronics.md A3) | Aluminised polyimide tape or aluminium foil tape, adhesive-backed, one roll | hardware store / Amazon | - | $8.00 | 1 | $8.00 | unverified; electronics.md A3 (UF); _d4_notes_electronics R4-B item 5 (about $8) |  |
| RA-59 | Second bench supply for S1 (electronics.md A3, A10) | 0-30 V, 3 A adjustable bench supply with current limit (any brand) | electronics retailer | - | $45.00 | 1 | $45.00 | recalled; K08 s8.2 P17 ($50-60 for a 5 A unit); _d4_notes_electronics R4-B item 5 |  |
| RA-60 | Light sheet for the fog and fume tests (lead 12.5 item 15; build plan A2, A6) | 532 nm line laser module, 5 mW or less, with 532 nm laser-safety goggles (OD 4 or more) | Amazon / optics retailer (not scouted) | - | $45.00 | 1 | $45.00 | unverified; build plan section 1 (laser rules), A2, A6; K10 (flow visualisation) |  |
| RA-61 | Sampling pump for the fume-on-glass test (lead 12.5 item 15; build plan A6) | Small 5 V diaphragm air pump (about 0.5 L/min), silicone tubing, a three-way valve or two pinch clamps | Amazon (not scouted) | - | $15.00 | 1 | $15.00 | unverified; build plan A6 |  |
| RA-62 | Hall field check (electronics.md B6, Issue 41) | Handheld Hall-probe gaussmeter (0.1 mT resolution) and ten N42SH 2.0 x 1.0 x 2.0 mm blocks (the size CAD V4 draws) | Amazon / K&J Magnetics (not scouted) | - | $45.00 | 1 | $45.00 | unverified; electronics.md B6 and Issue 41; build plan (Hall position) |  |
| RA-63 | Fire thermostats TH1 for the Rev A guard (electronics.md A3; lead 12.6 item 8, revised) | Normally-closed bimetal thermostat, KSD9700 / KSD301 class, 2 A DC or more: one each at 150, 170 and 190 C | not scouted | - | $2.00 | 3 | $6.00 | part recalled, price unverified; electronics.md A3 (TH1, $1-2 each); P03 confirmed only a 65 C KSD9700 |  |
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $0.00 | unverified (K12 4.4) |  |
|  | **Rev A total (required)** |  |  |  |  |  | **$1,454.17** | optional extra $145.00 |  |

*(table `proto_Rev_A`)*

**Safety, Rev A.**
- **Lithium cells.**
  - Run the electronics as a tethered pod on the counter first, with the dummy cell (RA-12) in the head. This is K08 stage A.
  - The dummy cell is an aluminium slug. Never use a dead or discharged Li-ion cell as a dummy (K11 13.3, auditor's correction).
  - **A live cell goes in the head only after rule S1 has passed** (lead 12.1 item 5, 12.6 item 6), run in the production heat configuration: the dummy cell with the 0.3 W heater (RA-47) beside it, the fan-board stand-in (RA-56) at the foot of the neck, the neck shield (RA-57) and the film under the head (RA-58), in still air. The dummy stays under 48 °C after a 20-minute cook at Medium and under 55 °C after 60 minutes at any speed, with the step-up applied by hand when the dummy reads 52 °C (Low to Medium only). The fan-off abuse test S2 keeps its limits: 60 °C goal, never above 75 °C (spec R13). The taped-seam experiment S5 (three sectors of the seam shut) runs in Rev A in any case (lead 12.6 item 6; the tape shims are in RA-51).
  - With a live cell, abort the test if the cell NTC reads 55 °C (lead 9.5; K08 8.1).
  - The protected 35E (RA-09) is rated for only 60 °C. Use it on the bench, never over a pan.
  - Use the 30Q only behind a protection board of 5 A or more, the 72 °C cut-off and a 5 A fuse, all fitted from the very first power-up (lead 9.5).
  - Never solder to a cell (K08 8.7 rule 1). The bare 30Q goes in the Keystone holder (RA-13); wire the protection board to the holder's pins.
  - Keep bare cells in a plastic case, never loose in a pocket or a bag with metal.
  - Do not use TP4056/DW01 boards or MT3608 boosts (P03). Do not use JST-PH on the pack: it is rated about 2 A per contact; use XT30 (lead 9.6).
  - Check connector polarity with a meter before you plug in (K08).
  - Charge in the lithium bag on a non-flammable surface, never unattended and never inside a hot lid.
  - If a cell gets hot, swells, hisses or smokes: unplug the charger and, if it is safe, lift it with tongs into a metal pot with a lid and take it outdoors. Keep a fire blanket and an extinguisher at hand (spec 4.4).
- **S1 heaters.** The 82 Ω resistor runs at 0.3 W from one bench supply at 4.95 V; it gets warm, not hot. Keep it 1 to 2 mm from the dummy cell, not touching it. The 22 Ω fan-board stand-in runs from the second supply at up to 5.4 V (1.35 W at High): set the supply's current limit to about 0.3 A, and change its voltage when you change speed (`docs/electronics.md` A10).
- **Laser sheet.** A line laser of 5 mW or less (RA-60), 532 nm goggles on, the beam below eye level, nobody else in the room (`docs/build_and_test_plan.md` section 1).
- **Hot surfaces.**
  - The stainless cover, the basket and the pan can reach 150 to 215 °C in abuse tests (spec 6.3).
  - Use gloves.
  - Read stainless temperatures only on a dot of high-temperature paint.
- **Glass.**
  - The Walfos donor lid (RA-04) is tempered glass. Take the silicone rim off.
  - Never cut, drill or grind the glass: it shatters.
- **Food contact.**
  - PPS-CF and PAHT-CF prints are not food-contact materials (P04).
  - Do not eat food cooked under a lid that has printed parts below the glass.
- **Fog machine.** Water-glycol or glycerin fluid only, never an oil-based haze fluid near the hob. Feed it through the metal tube, keep the machine itself off the stove, and air the room after each run.
- **Gas hobs.**
  - The airflow study did not model gas: flame gases are expected to reach the fresh-air inlet more strongly than on electric hobs. The lid is simulated for induction, ceramic and electric hobs only until the Rev A gas test has run (lead 12.1 item 4).
  - No gas cooking with the fire stop enabled until the gas-stove test (A3) has set the thresholds (lead 9.4). In plain words: no gas cooking with the prototype until A3 is done. On that one test the fire stop only logs, the guard thermostat (RA-63, the 170 °C one to start) stays in the fan supply as the fire cut, the cell is the dummy, a second person stays at the hob with the fire kit, and it never runs on the PC dome (spec 5.3.4, 9.3).
  - If you have no gas hob, use a single-burner propane stove on a hose to a separate cylinder (RA-54). Never a cassette butane stove: a 12 in pan overhangs it and heats the canister.
  - Keep the flame within the pan base. Run the CO alarm (RA-55) and ventilate between runs: S1 and the gas test run in still air.
- **Fan-supply switch.** Check the 12 V boost's output with EN low before anything else (RA-06). If it is not near 0 V, fit the high-side switch (RA-46) so "off" is a true off (lead 9.6).
- **Hole saw.**
  - Clamp the cover, use cutting oil, wear eye protection and deburr the edge.

### 3.3 Rev B: looks-like, works-like unit, then tempered-glass samples

**Purpose:**
- Two units with the printed puck and head, the 24-pixel light ring and, later, the custom head and fan boards. The list buys one clear polycarbonate dome (RB-01); it is ordered in week 0 because the Rev A fog test uses it first. Measure it on arrival: if its inside height at r 100 is more than 5 mm off the glass shape, its air tests are indicative only and the optional vacuum-formed dome on a printed R 172 form (RB-33) is ordered (lead 12.5 item 14).
  - Unit 1 on the PC dome: the fan-on tests S1, F2, F3, E1, E2 and U1, on induction or electric only. Rev B repeats A7, A9 and S1 at the production drum height, because the Rev A drum is about 14 mm taller (lead 12.5 item 6), and compares the machined seam-lip inserts with 0.2 mm and 0.5 mm edges (RB-32, lead 12.4 item 15).
  - Unit 2 on the stainless Rev A mule, then on a factory glass sample: the fan-off abuse test S2, with the dummy cell first.
  - The fire test S3 is a deliberate oil fire: it is a lab test after week 8 (`docs/build_and_test_plan.md`), not part of this list.
- **The PC dome carries the fallback hole ring** (12 to 16 holes Ø10 to 12 at r 118, drilled with RB-26 and taped shut), so the alternative can be tried the same day (lead 10.7). It is a prototype experiment only.
- **Never run S2 on the PC dome.** With the fan off it reaches 120 to 140 °C and sags, it is not for gas, and it must not be used for thermal sign-off (K10). Spec 9.4 runs S2 on the Rev A metal dome, as this list does.
- **Fan (lead 9.7).** The planned route is the printed 80 mm wheel (RB-19) on a hobby outrunner with a sensorless ESC (RB-20). P01 found these sold as 2212-class 920 KV motor and 30 A ESC sets, $66.86 for four. A 2212 is larger than the production motor: check it fits the puck hub. The ESC's six-step drive whines (P01, K04), so use this drive for flow, pressure and heat, not for the noise sign-off. **Fallback:** the taller swap-in drum cap (RB-21, +14 mm) takes the Same Sky 7530 (RB-05), so Rev B never waits on the wheel. Only the printed wheel can reach High. Every first spin and proof spin of a printed wheel happens in the clear guard box (RB-31).
- **Electronics (lead 9.7, 12.1 item 5).** Rev B runs tethered from the Rev A electronics box until the in-head board (RB-04) arrives. That board follows the production split: the head board with the battery-rail switch, and a fan board at the foot of the neck with the boost and the driver, on an aluminium plate, under a heat shield (RB-27; lead 12.6 item 1), joined by a 12 mm flex sized for 2.6 A and soldered at both ends; the Hall switch (RB-11) sits at the end of its tail in the deck flange; the fire thermostat (RB-10) is clamped to the plate, in the production position (lead 12.6 item 8, revised). What it drives (12 V for the ESC or the 7530, or 5 V) is still open (`docs/electronics.md` Issue 24). Unit 1 uses the Rev A ring (RA-21); unit 2 gets its own (RB-22). Each looks-like head carries a dummy cell (RB-29) for S1.
- **12.5 in seat.** The donor rims fit 10 to 12 in pans. Cast a silicone ring for the 12.5 in seat in a printed mould (RB-24), using the RA-34 silicone (lead 9.7).
- Then the factory glass samples (lead section 7).

How to read this table: as Gate 0. RB-26 to RB-30 are the items the first D4 costing added; RB-31 to RB-33 are the items of the final reconcile (RB-33 optional); RB-10 now holds the strip thermostats for the plate position.

| ID | Item | Exact part | Vendor | URL (from P-report) | Unit | Qty | Subtotal | Status (source) | Flag |
|---|---|---|---|---|---|---|---|---|---|
| RB-01 | Clear dome (fan-on only) | LightBulbSurplus 12013-CL clear polycarbonate dome, 12.13 in with 13.13 in flange | LightBulbSurplus | lightbulbsurplus.com/17-x-12-clear-polycarbonate-dome-lens-cover-12013-cl-flanged | $96.61 | 1 | $96.61 | web-confirmed; P04 #4 | ORDER FIRST |
| RB-02 | Printed puck and head, 2 sets | MJF PA12 dyed black: drum cap band (seam upper wall at 30 degrees, 4 recessed struts), head shell, neck, service top cap (or battery door; spec Issue 12), floating cap | JLC3DP | - | $90.00 | 2 | $180.00 | recalled; K10 C1 ($10-30 per part); CAD V4 | ORDER FIRST |
| RB-03 | Light guide | Clear SLA halo light guide, three segments, sanded to opal; dividers printed or painted black | JLC3DP / Xometry | - | $20.00 | 2 | $40.00 | recalled; K10 D2 ($60-150 for 5) | ORDER FIRST |
| RB-04 | Custom head board, 5 assembled | Ø66 4-layer head board in two halves (CAD V4), JLC-assembled: BQ24075-class charger with the fold-back ISET resistor and FET, 24-32-pin MCU, battery-rail switch with soft start, 12 white + 6 amber + 3 red LEDs, pack connector rated 3 A or more; with a separate fan board at the neck foot with the boost (12 V for the Rev B fan, or 5 V) and the driver, on an aluminium plate, under a heat shield (RB-27; lead 12.6 item 1) | JLCPCB | - | $300.00 | 1 | $300.00 | recalled; spec 4.4; K10 D2 ($150-400 for 5); electronics.md B1 | ORDER FIRST |
| RB-05 | Fallback fans for the taller cap, 2 units (lead 9.7) | Same Sky CBM-7530BF-150-493-22 | DigiKey | https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22 | $23.00 | 2 | $46.00 | part web-confirmed, price web-confirmed (sibling); P01 #1 |  |
| RB-06 | Cells for 2 units | Samsung 30Q 18650 (bare) | 18650BatteryStore | https://www.18650batterystore.com/products/samsung-30q | $7.00 | 2 | $14.00 | part web-confirmed, price unverified; P03 #1b |  |
| RB-07 | Pack protection for 2 units | 1S protection board, 5-6 A trip or more, UV 2.8 V | not scouted | - | $4.00 | 2 | $8.00 | unverified; spec 5.3.1 |  |
| RB-08 | Pack thermal cut-off for 2 units | Bourns SC72AAA | DigiKey | https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083 | $1.50 | 2 | $3.00 | part web-confirmed, price unverified; P03 #11 |  |
| RB-09 | Exhaust NTC for 2 units | Analog Technologies ATH10K1R25 | DigiKey | https://www.digikey.de/en/products/detail/analog-technologies/Thermistor-ATH10K1R25/18666326 | $5.00 | 2 | $10.00 | part web-confirmed, price unverified; P03 #10 |  |
| RB-10 | Fire cut in the motor supply, plate position (lead 12.6 item 8, revised) | Strip-type NC bimetal thermal protector in a metal can (15 to 20 x 5 to 7.3 x 2.5 to 3.8 mm, inside the 20 x 7.3 x 3.8 mm envelope CAD draws; lead 12.7 item 5), auto-reset, 2 A DC or more: five at 150 C and two each at 140 C and 160 C | not scouted | - | $1.50 | 9 | $13.50 | unverified; electronics.md A7, B3, B6; notes R4-E item E41 ($0.5-1.5 each) |  |
| RB-11 | Hall switch for 2 units | Micropower omnipolar Hall switch, 1.65-5.5 V, open-drain | not scouted | - | $3.00 | 2 | $6.00 | unverified; spec 5.3.1; electronics.md A3, B2.7 |  |
| RB-13 | OEM cartridge samples | Flat round mini-pleat disc: Ø138 pleat field in a Ø146 comb frame whose lower outer edge seals on the basket ledge, 10 mm pleats at 2.5 mm pitch (0.108 m2 before potting, about 0.10 m2 active), F9/E10-low glass media, potted (PU or silicone, 140 C or more) to an ember-orange PP-GF30 cap ending in a nozzle lip at r 76 with 12 ribs (rounded tips) that set a 2.0 mm gap, flared chimney mouth, three N42SH magnets in the chimney rim, Ø66 x 22 mm 200 cpsi honeycomb: sample fee, about 20 pieces, air freight | Round H13 + carbon disc OEMs on Alibaba / Made-in-China (P02 shows a 100 x 20 mm disc) | - | $400.00 | 1 | $400.00 | unverified; P02 s2 (listing band $2.98-4.50 at MOQ 100); spec 4.4, 5.2; CAD V4; lead 12.4 items 6, 10, 11 | ORDER FIRST |
| RB-14 | Tempered glass samples, factory A | Ø280 x 3.0 mm only, Ø92 polished hole, R 172 (66 mm rise) or a stock high-dome form with 62-68 mm rise (lead 8.2); 5 pcs + set-up + courier | Lid factory, e.g. Chaozhou Shixing (named in P04) | - | $420.00 | 1 | $420.00 | unverified; spec 4.4; K10 B4; P04 s2 ($10-30 each + $100-300 set-up + courier) | ORDER FIRST |
| RB-15 | Tempered glass samples, factory B | Same drawing; second factory | Lid factory, e.g. Fujian Master Xiao (named in P04) | - | $420.00 | 1 | $420.00 | unverified; spec 4.4; K10 B4; P04 s2 | ORDER FIRST |
| RB-16 | Grease-resistant finish (optional) | Vapour smoothing or coating of the MJF shells | JLC3DP / US bureau | - | $50.00 | 1 | $50.00 | recalled; K12 3.2.1 (+$3-8 per part) | (optional) |
| RB-17 | Basket finish (optional) | Electropolish / bead-blast lot fee | local plater | - | $150.00 | 1 | $150.00 | recalled; K10 D2 ($100-200) | (optional) |
| RB-18 | Packaging mock-up (optional) | Retail-look box mock-up | local print shop | - | $100.00 | 1 | $100.00 | recalled; K10 D2 ($50-150) | (optional) |
| RB-19 | Rev B fan wheel (lead 9.7, planned route) | Printed 80 mm backward-curved wheel, 7 blades, high-temp SLA or MJF PA12-GF, hub to suit the RB-20 motor | JLC3DP | - | $25.00 | 3 | $75.00 | recalled; spec 5.1; K10 C1 ($10-30); spec 4.4 ($10-40) | ORDER FIRST |
| RB-20 | Rev B fan drive (lead 9.7, planned route) | Hobby 2212-class 920 KV outrunner + 30 A sensorless ESC, lot of 4 sets | eBay | - | $66.86 | 1 | $66.86 | web-confirmed; P01 s3.6 ($66.86 for 4 sets) |  |
| RB-21 | Taller swap-in cap for the 7530 fallback (lead 9.7) | MJF PA12 dyed black drum cap band, 14 mm taller, with the 30-degree seam's upper wall and 4 struts; takes the CBM-7530 (RB-05) | JLC3DP | - | $25.00 | 2 | $50.00 | recalled; K10 C1 ($10-30 per part); CAD V4 seam | ORDER FIRST |
| RB-22 | Light ring for unit 2 (lead 9.6: 24 pixels) | Adafruit NeoPixel ring, 24 x 5050 RGBW (65.5 mm OD) | Adafruit | https://www.adafruit.com/categories/184 | $19.95 | 1 | $19.95 | web-confirmed; P03 #8 |  |
| RB-23 | Bench motor for the printed wheel (optional) | Nidec 24H brushless motor with built-in driver (e.g. 24H055M020) | eBay | https://ebay.com/itm/385896755465 | $16.00 | 2 | $32.00 | web-confirmed; P01 #4 ($13.49-18.81) | (optional) |
| RB-24 | 12.5 in seat rim ring (lead 9.7) | Printed PETG mould for a cast silicone rim ring (cast with RA-34) | own printer / makerspace | - | $20.00 | 1 | $20.00 | unverified; lead 9.7; spec 4.4 |  |
| RB-25 | Wheel speed (optional) | Handheld optical tachometer (reflective-tape type) | Amazon | - | $20.00 | 1 | $20.00 | unverified; estimate | (optional) |
| RB-26 | Hole ring in the PC dome (lead 10.7, 12.2 item 6) | Step drill 4-12 mm (or a plastics hole saw) for the 12-16 holes Ø10-12 at r 118, plus high-temperature aluminium foil tape to keep them shut | hardware store | - | $25.00 | 1 | $25.00 | part recalled, price unverified; lead 10.4 item 4, 10.7; build plan, PC dome preparation |  |
| RB-27 | Fan boards, plates and flexes for the in-head board, 5 of each (lead 12.6 items 1, 2, 7) | Ø33 2-layer fan board (high-Tg FR-4, ENIG) JLC-assembled with the boost for the Rev B fan, the driver and the shunt; aluminium plates Ø40 x 1.5 (on top of the printed skin for Rev B, CAD variant C1); main flex 12 mm with 2.5 mm power traces, soldered at both ends; five-trace tails (about 80 x 1.8 mm, signals only); heat shields; each fan board with a window for the strip fire thermostat (the thermostats are RB-10) | JLCPCB | - | $150.00 | 1 | $150.00 | part recalled, price unverified; electronics.md B1, B6; _d4_notes_electronics R4-B item 8; K10 D2 ($150-400 for 5 boards, scaled to a small 2-layer board plus flexes) | ORDER FIRST |
| RB-28 | Second set of thermocouples | Glass-braid K-type thermocouples, 30-36 AWG, 14 pieces | Amazon / Omega | - | $3.00 | 14 | $42.00 | recalled; K10 C7 ($2-6 each); build plan 'order the Rev B long-lead items'; lead 12.6 items 8 and 12; electronics.md A7 |  |
| RB-29 | Dummy cells for the two Rev B heads | Aluminium 18 x 65 mm slug with a thermocouple taped on (never a dead or discharged Li-ion cell) | own / makerspace scrap | - | $5.00 | 2 | $10.00 | recalled; K11 13.3; lead 12.1 item 5 (S1) |  |
| RB-30 | Stepped basket, second iteration, 2 sets | As RA-53, with the changes from the Rev A fog test | SendCutSend | - | $45.00 | 2 | $90.00 | part web-confirmed, price unverified; P04 s2; CAD V4 |  |
| RB-31 | Guard box for wheel spins (lead 12.5 item 15; build plan 3.10) | Clear box of 3 mm or thicker polycarbonate sheet with a lid, about 200 x 200 x 150 mm (or plywood with a PC window), screws and corner blocks | plastics supplier / hardware store | - | $40.00 | 1 | $40.00 | unverified; build plan 3.10 and section 1 (rotating parts) |  |
| RB-32 | Machined seam-lip inserts, 0.2 mm and 0.5 mm edges (lead 12.4 item 15) | Two aluminium seam lower-lip rings for the Rev B drum, machined (not printed): one with a 0.2 mm edge radius, one with 0.5 mm; anodised black | JLC CNC (ships with the RB-02 parcel) | - | $60.00 | 2 | $120.00 | unverified; lead 12.4 item 15; CAD V4 seam (1.5 mm wall, lower lip) | ORDER FIRST |
| RB-33 | Vacuum-formed clear dome on an R 172 form (optional; lead 12.5 item 14) | 3 mm clear polycarbonate sheet vacuum-formed over a printed R 172 buck (the glass shape), formed by a local or online former | plastics former (not scouted) | - | $150.00 | 1 | $150.00 | recalled; K10 row 14 (sheet $30-60 MED; outsourced forming $50-200 plus buck LOW); P04 row 12 | (optional) |
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $786.50 | unverified (K12 4.4) |  |
|  | **Rev B total (required)** |  |  |  |  |  | **$3,452.42** | optional extra $502.00 |  |

*(table `proto_Rev_B`)*

**Safety, Rev B.**
- **Polycarbonate dome** (K10, spec 4.4).
  - Use it only with the fan running, on induction or electric (never gas), with the pan at or below 230 °C, and never unattended.
  - With the fan off it reaches 120 to 140 °C and sags. So never use it for S2 (fan-off) or S3 (fire), and never for thermal sign-off.
  - The dome temperatures of the fixed geometry come from simulation only (the report of the coupled final runs, `analysis/cfd/fix/fix_final.md`, is not out yet). Until a measurement exists, the first hot run on the PC dome uses a 180 °C pan with thermocouples on the dome; stop if the PC passes 110 °C anywhere (`docs/build_and_test_plan.md` section 1).
  - Drill the hole ring at low speed with water only, no push at breakthrough, and inspect each hole edge for cracks.
  - Clean it with mild soap only; alcohol crazes it.
- **Glass samples.**
  - Tempered glass can break without warning (nickel-sulfide inclusions, edge damage, thermal shock).
  - Inspect the edge and the hole for chips before any heating.
  - Wear cut-resistant gloves and eye protection when handling samples, and run the thermal-shock and fragmentation tests (S4) behind a shield.
- **Fire test S3.**
  - It is a deliberate oil fire. Never at home, never in any kitchen, and never run by you alone.
  - It runs only at a test lab, by a trained operator in a fire-rated bay or outdoor fire-training area (a university fire-protection lab, or the safety lab at a preliminary design review), on the stainless mule or a glass sample, after week 8 (`docs/build_and_test_plan.md`). Its cost is in the post-week-8 lab budget, not in this list.
  - At home you check the fire trips with controlled heat and no flame (build plan).
- **Lithium.** Run S1 and S2 with the dummy cell first, as in Rev A. A live cell in the head only after the dummy has passed S1 in that head; a live cell in S2 only in a fire-safe area, aborted at 55 °C (spec 9.3; lead 9.5, 12.1 item 5).
- **Hobby ESC and outrunner.** An RC-style ESC can spin the motor as soon as it sees a throttle signal. Keep the guard on the wheel, hold the signal at zero while you power up, and keep fingers clear (general practice).
- **Showing the units.** Units handed to anyone else need the provisional patent filed first. Follow K11's pilot rules:
  - a written agreement;
  - electric or induction only until the gas tests are done;
  - never left running unattended;
  - units collected back at the end.

### 3.4 Totals and what to order first

How to read this table: required items only, split into parts, reusable instruments, tools and safety gear, and import duty.

| Stage | Parts | Instruments, tools, safety (reusable) | Duty + handling | Total (required) | Optional extras |
|---|---|---|---|---|---|
| Gate 0 | $350 | $325 | $32 | **$707** | $100 |
| Rev A | $766 | $688 | $0 | **$1,454** | $145 |
| Rev B | $2,559 | $107 | $786 | **$3,452** | $502 |
| Overall | $3,675 | $1,120 | $818 | **$5,614** | $747 |

*(table `proto_totals`)*

**Order first: in week 0** (requests and samples with weeks of lead time):
- G0-07 and G0-08: glass media samples.
- G0-10 and G0-11: honeycomb samples.
- G0-22: donor mini-pleat panels (check one first).
- RB-01: the clear PC dome (the Rev A fog test needs it in week 3).
- RB-13: OEM cartridge samples (request for the Ø138 / Ø146 disc with the nozzle cap).
- RB-14 and RB-15: glass samples from two factories.

**Order first: the day the design files are ready** (they cannot be ordered before; 1 to 3 weeks each):
- RB-19: the printed fan wheels, as soon as the wheel and hub are drawn (lead 9.7).
- RB-02, RB-21 and RB-03: MJF prints with the taller 7530 cap, and SLA light guides, once the Rev A geometry holds.
- RB-04 and RB-27: the JLC head boards, fan boards, plates, flexes and five-trace tails, once the schematic and layout are done.
- RB-32: the machined seam-lip inserts, with the RB-02 prints.

**Against the spec's budget.** Spec D1 4.4 budgets about $550 of parts plus $250 of instruments for Gate 0 and Rev A, and $1,300 to $1,600 for Rev B. The list comes to $5,614 (first D4: $5,168). Against D1's budget, the difference is in:
- import duty on China parcels (about $820), which the spec leaves out;
- a full instrument and safety kit (about $1,120 of reusable items: the Delta blower, two loggers, two bench supplies, the fog machine, the laser, the sampling pump, the gaussmeter, the gas-test kit, the guard box, the protection kit);
- two glass-sample lots (lead D2);
- two printed Rev B sets, the Rev B fan route (lead 9.7: wheels, outrunner and ESC sets, taller caps: $192 before duty), the machined seam-lip inserts and the fan boards;
- two cell types (lead D7).

**Not in the lists** (the build plan's own estimates, `docs/build_and_test_plan.md` section 5): pans and a portable induction hob if you do not own them, a class 2 sound meter (borrow), and test consumables (food, oil, incense, fog fluid, cleaning).

---

## 4. Production BOM by sub-assembly

Source: the final D4 parts, as CAD V4 builds them (lead 12.2 item 10) with the rulings of lead 12.4 to 12.6 and electronics revision 4. Each line starts from the spec D1 4.1 price of the part it replaces; the lead's binding changes are priced on top (table `bom_changes` below). Costs are ex-works component prices in USD, before scrap, labour and the contract manufacturer's overhead (those are added in section 5).
- All spec D1 line prices are **recalled** (spec D1 4.1 on the K12 method). Every change on top of them is **unverified**. None is quoted.
- The 5k column is interpolated (power law between 1k and 10k).
- Masses are CAD V4 as installed (`cad/out_v4/mass_table.json`, read at 18:02 for this reconcile: 1,094.7 g with the plate, the fan board, the shield, the flexes, the fire thermostat, the wider ledge ring, the mesh band and the basket's hem; lead 12.6 item 9, final, gives the same 1,094.7 g; the reconcile inputs still quote the 1,087.3 g of 17:38, before CAD corrected the basket from 63.4 g to 71.1 g). With the 1.5 to 2 mm glass gaskets of lead 9.8 and the trim detail, about 1,100 to 1,108 g is expected as built (lead 12.6 item 9, final). They are estimates until weighed.
- Line numbers follow spec 4.1 (2a is the rim trim band).

How to read this table: one row per part. "D3 $ @1k" is the D3 price of the line, "First D4 $ @1k" this morning's price, and the final D4 columns carry lead sections 10 to 12.6.

| Sub-assembly | # | Part (final D4: CAD V4 with lead 12.4 to 12.6) | Material / process | Mass g (CAD V4 as installed) | Spec D1 price @1k | D3 $ @1k | First D4 $ @1k | Final D4 $ @1k | Final D4 $ @5k (interp.) | Final D4 $ @10k | K12 line @1k |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dome | 1 | Dome glass Ø280 x 3.0 mm, R 172 (66 mm rise), Ø92 polished hole, graphite frit bands (20 mm at the hole, 8 mm at the edge); no hole ring (lead 12.2 item 6) | Tempered soda-lime float; cut, edge, drill, frit, bend on a stock high-dome form, temper | 542 | $3.20 | $3.35 | $3.35 | $3.35 | $2.75 | $2.52 | 3.50 (300 mm x 4 mm) |
| Dome | 2 | Stepped rim, 4 seats for 10-12.5 in pans on one seat plane (r 124-166 as CAD V4 draws it; the 10 in seal fin about 7 mm longer), platinum-cured silicone 55A, heat-stabilised, warm grey | Compression moulded (the request asks for compression and LSR injection, lead 12.4 item 12), post-cured; a groove with two lips that cover the trim band's edges | 108 | $1.90 | $2.35 | $2.69 | $2.69 | $2.17 | $1.98 | 2.70 (200 g rim) |
| Dome | 2a | Rim trim band, brushed 304, 0.3 mm x 5 mm flat ring r 157.4-162.4 (baseline; not fitted in the all-silicone fallback) | Edgewise-roll the strip, butt-weld, flatten, brush; inlaid in a groove of the rim with both steel edges under silicone lips, snapped in or insert-moulded, no adhesive (lead 12.4 item 13) | 12 | $0.00 | $1.20 | $0.90 | $0.95 | $0.72 | $0.64 | none |
| Hub and nut | 3 | Hub (flange r 54, R3 rounds at the step and the turn into the annulus), PPS-GF40 food-contact grade | Injection, slides for the external thread | 31 | $1.10 | $1.13 | $1.08 | $1.08 | $0.82 | $0.73 | 2.60 for collar + clamp ring (304) |
| Hub and nut | 4 | Clamp nut + 6 posts (landing on the cartridge cap at r 58) + locking tab, PPS-GF40 | Injection, unscrewing core | 24 | $0.70 | $0.79 | $0.81 | $0.81 | $0.60 | $0.53 | (in line 3) |
| Hub and nut | 5 | Glass gaskets G1, G2, LSR 50A, 1.5-2 mm thick (lead 9.8; CAD V4 draws 1.2 mm); no check-skirt (lead 9.2) | LSR moulding | 9 | $0.45 | $0.37 | $0.37 | $0.37 | $0.28 | $0.25 | 1.00 (gasket set) |
| Basket | 6 | Stepped basket, 304, 0.35 mm: solid drum Ø148 whose rim curls inward to snap over the cartridge's G5 bead, with three notches that key it to ribs on the cap skirt (lead 12.6 item 13), solid flange r 50-74 falling 1 mm outward, perforated cone r 50-41 at 38 degrees (R1.5 T2.0, 717 holes, 12.67 cm2 open), solid dish Ø82, welded ledge ring r 71.0-73.65 (the G10 land, 2.0 mm) | Draw, restrike, trim, curl the rim inward, cut three notches; laser-perforate the cone after forming, cut from the food side inward, no burr on the food side (lead 12.4 item 8); weld the ledge; bead-blast, electropolish, passivate (lead 9.8; table basket_elements) | 71 | $2.40 | $2.35 | $3.88 | $3.88 | $3.29 | $3.06 | 2.90 (basket) |
| Basket | 7 | Flame-trap sleeve, 2 x 40-mesh 304 (0.18 mm wire), a cone ring fixed inside the perforated cone (open mesh face 26.0 cm2 above a solid welded lower band) | Cut the sector, roll to a cone, seam-weld; seam-welded inside the cone along both edges, the lower seam a solid band (lead 12.4 item 7) | 5 | $0.70 | $0.60 | $0.54 | $0.85 | $0.73 | $0.69 | 0.70 (mesh pad) |
| Cartridge | 8 | Cartridge, fitted: flat mini-pleat disc (Ø138 field in a Ø146 comb frame sealing on the basket ledge, 10 mm pleats, about 0.10 m2 active, 0.108 m2 before potting) potted to an ember-orange cap with a nozzle lip at r 76 and 12 ribs (the only hard stop on the glass, rounded tips), flared chimney mouth, three ribs on the cap skirt that key the basket (lead 12.6 item 13); honeycomb Ø66 x 22; LSR seals G4, G5; the ledge joint G10 with an allowance for the 1.5 mm spring travel; three magnets 2 x 1 x 2 mm; pouch | Filter OEM: pleat, load into the comb frame, cut round, pot to the cap skirt (PU or silicone, 140 C or more), insert honeycomb, 2K seals, three magnets, check the rib height | 84 | $2.40 | $2.83 | $2.95 | $3.06 | $2.41 | $2.17 | 1.80 each (two-cartridge line 3.60) |
| Puck | 9 | Lower drum: deck with the Hall-switch pocket in its inner flange and the potted tail groove, skirt to the bottom edge, bellmouth, sharp seam lower lip with the tail slot; hooks; PBT-GF30 V-0 (PPS-GF40 if tests A3/S2 require it), hooks black PPS | Injection; the lip edge on the parting line | 38 | $0.90 | $0.84 | $1.01 | $1.01 | $0.77 | $0.69 | (6-part plastics set 4.60) |
| Puck | 10 | Drum cap band (R4 edge, seam upper wall at 30 degrees, 4 recessed struts straight in the mould pull, one of them the hollow service strut, motor boss), PBT-GF20 V-0 in the graphite body colour, matte texture in the seam passage; aluminium plate Ø40 x 1.5, anodised, insert-moulded as the skin centre (the fan board's heat sink) | Insert moulding (the plate), VDI 24-27 texture outside and a fine matte texture in the seam; no paint (lead 12.3 item 11); no lifters (lead 12.3 item 10) | 33 | $0.90 | $1.12 | $1.13 | $1.22 | $0.93 | $0.83 | (in plastics set) |
| Puck | 13 | Inlet guard (304, 0.5 mm perforated) + PET felt liners | Pierce; die-cut | 10 | $0.45 | $0.45 | $0.45 | $0.45 | $0.34 | $0.30 | none |
| Fan | 14 | Fan: Ø80 backward-curved wheel + outer-rotor 5 V BLDC, balanced G2.5, rated 120 C continuous (lead 9.4); duty points of the 1-D model: Low 89 Pa at 3,976 rpm, Medium 125 Pa at 4,741 rpm (5.10 L/s hot), High 216 Pa at 6,277 rpm (7.21 L/s hot); 8 W limit; motor leads up a hollow stator stem | Fan OEM, custom wheel tool | 32 | $4.50 | $4.50 | $4.50 | $4.50 | $3.55 | $3.20 | 4.00 (75-85 mm BLDC) |
| Grip head | 11 | Head shell, neck, service top cap, PBT V-0 (battery access still open, spec Issue 12); neck heat shield (aluminised polyimide on a PPS ring); bright low-emissivity underside of the head (r 25-35) | Injection, family tool; shield ring snapped into a 0.3 mm groove in the neck bore (CAD; a ledge if the moulder prefers); film or metallised finish under the head | 20 | $1.20 | $1.12 | $1.12 | $1.26 | $0.95 | $0.84 | (in plastics set) |
| Grip head | 12 | Halo light guide, three segments with black dividers (material and flammability class open, lead 9.8) + floating cap (PBT) | Injection, polished tool | 4 | $0.50 | $0.50 | $0.50 | $0.50 | $0.39 | $0.35 | 0.47 (light pipe) |
| Electronics | 16 | PCBA: head board Ø66 4-layer in two halves (charger with the fold-back ISET resistor and FET, 24-32-pin MCU, battery-rail switch with soft start, 12 white + 6 amber + 3 red LEDs, no accelerometer) and a fan board Ø33 at the foot of the neck (boost, driver, shunt and amplifier, the fire thermostat's pads; every part rated 125 C ambient) bonded on a 0.2 mm gap pad to the cap band's aluminium plate; the Hall switch (125 C) in the deck flange on the five-trace tail; coated, programmed, tested | SMT on two boards; acrylic or silicone coat (head), silicone coat (fan board); flash, test | 11 | $6.80 | $6.65 | $7.58 | $7.64 | $6.14 | $5.59 | 3.60 (2-layer, Chinese parts) |
| Electronics | 17 | Main flex down the neck for the 2.6 A battery rail (12 mm, two 2.5 mm power traces, about 30 mm with an S-fold, adhesiveless polyimide, soldered at both ends); five-trace tail (about 80 x 1.8 mm, signals only: the Hall switch's 3 traces and the exhaust NTC's 2) carrying the Hall switch in the deck flange, potted in its grooves; glass-bead exhaust NTC on the seam roof; NC strip-type bimetal fire thermostat on the fan board against the plate, trip about 150 C (lead 12.6 item 8, revised); grommets, screws, inserts, USB-C receptacle, G3 seal | Purchased | 11 | $1.00 | $1.00 | $1.25 | $1.37 | $1.08 | $0.97 | 0.95 (hardware, wiring, NTC leads) |
| Cell pack | 15 | Cell pack: 18650 3.0 Ah 30Q class (75 C discharge), protection 5 A or more, 72-77 C resettable TCO, NTC (the cell sensor for the 52 / 48 C step-up), 5 A fuse, keyed latching connector rated 3 A or more (not JST-PH) | Pack house, UN 38.3 + IEC 62133-2 | 50 | $3.80 | $3.92 | $3.92 | $3.92 | $3.32 | $3.09 | 2.70 (cell + TCO, no pack) |
| Packaging | 18 | Kraft box 355 x 355 x 160 mm for the Ø332 lid, 135 mm tall overall (lead 12.4 item 16); moulded pulp tray holding the rim (the dish clear of the floor) and a die-cut corrugated collar round the head; manual, 0.5 m USB-C cable | Print and pack vendor | - | $2.80 | $3.00 | $3.00 | $3.40 | $2.78 | $2.55 | 2.90 + cable 0.65 |
| **Total** |  | **Materials, final D4 (spec D1 4.1 prices + lead sections 3, 8, 9, 10 to 12.3 and 12.4 to 12.6)** |  | **1,095** (+520 packaging) | **$35.70** | **$38.07** | **$41.03** | **$42.31** | **$34.02** | **$30.98** | 36.40 (K12 base V2) |

*(table `bom_lines`)*

**What the lead's decisions changed, line by line.** How to read this table: every row is a change to a spec D1 price, grouped by the section of the decision record that made it. The s8 and s9 rows are priced at the CAD v3 masses (the D3 basis); the sections-10-to-12 rows carry the step to CAD V4.

| Change | Line | What changed | Status | $ @1k | $ @10k |
|---|---|---|---|---|---|
| Spec D1 4.1 BOM (base prices) |  |  | recalled | **$35.70** | **$25.80** |
| Lead section 3 (controls) | 16 | Lead s3: accelerometer (LIS2DH12 class) removed from the baseline | recalled (LIS2DH12 about $0.35-0.60 at 1k + placement) | -$0.50 | -$0.35 |
|  |  | **Subtotal, lead section 3 (controls)** |  | **-$0.50** | **-$0.35** |
| Lead section 8 (geometry) | 1 | Lead 8.2: R 172 glass, 66 mm rise, about 11 % more glass (541 g with frit) | unverified; stock high-dome form, no new tool (K10 B4) | $0.15 | $0.12 |
| Lead section 8 (geometry) | 2 | Lead 8.4: rim r 126-165 with 4 seats; silicone 94 g against D1's 76 g | unverified; priced by weight (K12 3.4) | $0.45 | $0.33 |
| Lead section 8 (geometry) | 2a | Lead 8.4: brushed 304 trim band, 0.3 mm x about 19 mm, the baseline rim finish | unverified; K12 3.3.3 stamped 304 rings $0.90-1.90 at 1k + brushing | $1.20 | $0.80 |
| Lead section 8 (geometry) | 3 | Lead 8: hub 34 g against 32 g | unverified; plastics by weight | $0.03 | $0.02 |
| Lead section 8 (geometry) | 9 | Lead 8.5: deck 26 g against 30 g | unverified; plastics by weight | -$0.06 | -$0.04 |
| Lead section 8 (geometry) | 10 | Lead 8.5: upper shell 41 g against 25 g (CAD v3 skin) | unverified; plastics by weight | $0.22 | $0.16 |
| Lead section 8 (geometry) | 11 | Lead 8.5: head shell, neck and top cap 19 g against 25 g | unverified; plastics by weight | -$0.08 | -$0.06 |
| Lead section 8 (geometry) | 18 | Lead 8.4-8.5: box for a Ø332 lid about 126 mm tall (+18 % volume) | unverified | $0.20 | $0.15 |
|  |  | **Subtotal, lead section 8 (geometry)** |  | **$2.11** | **$1.48** |
| Lead section 9 (rulings) | 4 | Lead 9.2, 9.8: nut posts land on the cap at r 58; locking tab; 23 g against 16 g | unverified; plastics by weight | $0.09 | $0.07 |
| Lead section 9 (rulings) | 5 | Lead 9.2: check-skirt G6 deleted (about -$0.12); lead 9.8: G1, G2 1.5-2 mm thick (about +$0.04) | unverified; K12 3.4 gaskets $0.05-0.35 each | -$0.08 | -$0.05 |
| Lead section 9 (rulings) | 6 | Lead 9.2: Ø148 shallow cup with a flat tray (about 15 % less sheet than D1's deep cup, one forming stage fewer); lead 9.8 adds passivation | unverified; area-scaled | -$0.05 | -$0.03 |
| Lead section 9 (rulings) | 7 | Lead 9.2: flame-trap band 11.5 mm tall, sleeve 9 g against 13 g (about 30 % less mesh) | unverified; mesh is about half of the line cost | -$0.10 | -$0.06 |
| Lead section 9 (rulings) | 8 | Lead 9.2: flat mini-pleat disc, re-costed element by element (table cartridge_elements, D3 column) | unverified build-up on spec D1 prices; see cartridge_elements | $0.43 | $0.30 |
| Lead section 9 (rulings) | 15 | Lead 9.6: keyed latching pack connector rated 3 A or more instead of JST-PH | unverified (pair about $0.15-0.25 against $0.05-0.08, recalled) | $0.12 | $0.09 |
| Lead section 9 (rulings) | 16 | Lead 9.6: three red LEDs with resistors and a driver channel | unverified allowance | $0.10 | $0.07 |
| Lead section 9 (rulings) | 16 | Lead 9.6: fan-supply switch driven by the hardware interlock chain; since lead 12.1 item 5 (a) the battery-rail switch at the head end (P-MOSFET of 10 mOhm or less, or a load switch) | unverified (about $0.10-0.35 at 1k, recalled; electronics.md B3) | $0.25 | $0.18 |
|  |  | **Subtotal, lead section 9 (rulings)** |  | **$0.76** | **$0.57** |
| **D3 materials (for reference)** |  |  |  | **$38.07** | **$27.50** |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 2 | Lead 10.2 item 1: one seat plane for all four pans, the 10 in seal fin about 7 mm longer; silicone 108 g in CAD V4 against 94 g | unverified; priced by weight (K12 3.4) | $0.34 | $0.25 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 2a | CAD V4 (lead 10.6): trim band 5 mm wide instead of about 19 mm (12 g against 45 g of steel); the roll, weld, flatten and brush steps stay | unverified; about a quarter of the steel and of the brushed area | -$0.30 | -$0.20 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 3 | CAD V4: hub flange r 54 (was 56) with R3 rounds; 31 g against 34 g | unverified; plastics by weight | -$0.05 | -$0.04 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 4 | CAD V4: nut 24 g against 23 g | unverified; plastics by weight | $0.02 | $0.01 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 6 | Lead 12.2 items 1-3: stepped basket (solid drum, sloped flange, perforated 38-degree cone, dish) in 0.35 mm 304, R1.5 T2.0 holes perforated after forming, welded ledge ring; re-costed by process step (table basket_elements) | unverified build-up on K12 3.3 rates; see basket_elements and basket_routes | $1.53 | $1.39 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 7 | Lead 12.2 item 2: the 2 x 40-mesh sleeve becomes a cone ring inside the cone (5 g against 9 g of mesh), tack-welded in the first D4 costing | unverified; see basket_elements | -$0.06 | -$0.01 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 8 | Lead 10.2 items 3-5, 12.2 item 4: Ø146 frame sealing on a ledge, Ø138 field, nozzle lip with 12 ribs, flared chimney mouth (table cartridge_elements, first D4 column) | unverified build-up; see cartridge_elements | $0.12 | $0.09 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 9 | Lead 10.3, 12.1 item 1: the lower drum carries the skirt to the bottom edge and the sharp seam lower lip; 38 g against 26 g | unverified; plastics by weight | $0.17 | $0.13 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 10 | Lead 10.3, 12.1 item 1: drum cap band with the 30-degree seam's upper wall and 4 struts; 31 g against 41 g | unverified; plastics by weight | -$0.14 | -$0.10 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 10 | Lead 12.1 item 1, first D4 costing: matte-black seam passage and struts by masked spray (an allowance; removed in the final reconcile below) | unverified | $0.15 | $0.10 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 16 | Lead 12.1 item 5, 12.6 item 1: the fan board, a second small 2-layer board (high-Tg FR-4, ENIG) with its own SMT set-up, silicone coat and test; the boost, inductor, driver, shunt and amplifier move to it (no new chips) | unverified (K08 7.1: 2-layer board $0.35-0.70 for 30 cm2, coat $0.20-0.60, assembly and test $0.90-2.00 a board; scaled) | $0.55 | $0.37 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 16 | Lead 12.1 item 5 (c), 12.6 item 10, electronics.md Issue 35: 125 C ambient grades: AEC-Q200 inductor, X7S/X8R capacitors, -Q1 current-sense amplifier on the fan board, 125 C micropower Hall switch (none confirmed) | unverified; boost and driver kept as TPS61022 / DRV10964 class (risk in cost_risks) | $0.33 | $0.24 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 16 | Lead 12.1 item 5: soft start on the battery-rail switch (RC, gate FET, pull-downs); second ISET resistor and N-MOSFET for the charge fold-back | recalled (electronics.md B3: fold-back parts $0.01-0.02) | $0.05 | $0.04 |
| Lead sections 10 to 12.3, CAD V4 (first D4) | 17 | Lead 12.1 item 5: main flex for the 2.6 A battery rail (power traces in 1 oz copper, adhesiveless polyimide), soldered at both ends instead of ZIF connectors | unverified; a head-end connector with 3 A power contacts adds about $0.15 | $0.25 | $0.18 |
|  |  | **Subtotal, lead sections 10 to 12.3, CAD V4 (first D4)** |  | **$2.96** | **$2.45** |
| **First D4 materials (for reference)** |  |  |  | **$41.03** | **$29.95** |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 2a | Lead 12.4 item 13: trim band inlaid in a groove of the rim with both steel edges under silicone lips, snapped in (or insert-moulded); replaces the rolled edge over a bead | unverified; assembly allowance for the snap-in (the groove and lips are rim-tool geometry) | $0.05 | $0.04 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 7 | Lead 12.4 item 7: the sleeve seam-welded continuously along both edges, the lower seam a solid band, instead of tack welds (about 31 s of rotary laser) | unverified; see basket_elements | $0.31 | $0.31 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 8 | Lead 12.6 item 7: three magnets in the chimney rim instead of one; lead 12.4 item 10, 12.6 item 13: allowance for the 1.5 mm spring travel that keeps the ribs on the glass (table cartridge_elements, final column) | unverified; see cartridge_elements | $0.11 | $0.08 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 10 | Lead 12.3 item 11, reconcile inputs A.3: no paint in the seam; the graphite body colour is moulded in with a fine matte texture: the spray allowance is removed | unverified (reverses the first D4 allowance); a light body colour would bring it back (cost_risks) | -$0.15 | -$0.10 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 10 | Lead 12.6 item 1: aluminium plate Ø40 x 1.5 (6061 or 1050), anodised, knurled edge, Ø2.6 lead hole, insert-moulded flush as the cap band's skin centre (5.1 g; +2.3 g net in CAD) | unverified (electronics.md B3: $0.20-0.40 with insert moulding; blank, anodise and insert loading) | $0.28 | $0.20 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 10 | CAD V4 as installed: the plate replaces PBT in the skin (28.1 g of PBT against 30.9 g) | unverified; plastics by weight | -$0.04 | -$0.03 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 11 | Lead 12.6 items 2, 3: neck heat shield (aluminised polyimide film on a PPS ring, 0.4 g) and the bright low-emissivity underside of the head (film or metallised, r 25-35) | unverified (electronics.md B3: shield $0.05-0.15, underside $0.02-0.05) | $0.14 | $0.10 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 16 | Lead 12.6 item 1: fan board bonded to the plate on a 0.2 mm insulating gap pad (die-cut pad and pressing); the board itself is the first D4's second board | unverified (die-cut gap pad about $0.03-0.05 + placement) | $0.06 | $0.04 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 17 | Lead 12.6 items 7, 8: five-trace tail (about 80 x 1.8 mm, signals only, panelised with the main flex) carrying the Hall switch, potted in its grooves and the service-strut slot; exhaust-NTC leads joined to it. The fire thermostat moves onto the fan board against the plate (no loop to the guard): no price change | unverified (electronics.md B3: tail and main flex together $0.15-0.30; potting and joins added) | $0.12 | $0.09 |
| Lead 12.4 to 12.6, electronics revision 4 (final D4) | 18 | Lead 12.4 item 16: box re-sized to 355 x 355 x 160 mm (12 % more board than the 34 x 34 x 14.5 cm box), a deeper pulp tray, a die-cut collar for the head, a larger master-carton share | unverified (K12 3.10 bands: box $1.20-2.20, insert $0.40-0.90, master carton $0.40-0.75 at 1k, scaled) | $0.40 | $0.30 |
|  |  | **Subtotal, lead 12.4 to 12.6, electronics revision 4 (final D4)** |  | **$1.28** | **$1.03** |
| **Final D4 materials** |  |  |  | **$42.31** | **$30.98** |

*(table `bom_changes`; statuses as in the script)*

- **Lead section 3 (controls)** takes the accelerometer out of the baseline: -$0.50 at 1k.
- **Lead section 8 (geometry)** adds **$2.11 at 1k and $1.48 at 10k**. Moulded plastic parts whose mass differs from D1's are re-priced at about $0.013 per gram at 1k (resin plus cycle time; unverified).
- **Lead section 9 (rulings)** adds **$0.76 at 1k and $0.57 at 10k** (the flat mini-pleat cartridge, the fan-supply switch, red LEDs, the 3 A pack connector, the nut with posts and a locking tab, the flat-tray basket, the deleted check-skirt).
- **Lead sections 10 to 12.3 and CAD V4** (the first D4 costing) add **$2.96 at 1k and $2.45 at 10k**.
- **Lead 12.4 to 12.6 and electronics revision 4** (the final reconcile) add **$1.28 at 1k and $1.03 at 10k**: the aluminium plate in the cap band, the neck shield and the bright head underside, the five-trace tail, the gap pad, the cartridge's three magnets and spring-travel allowance, the continuous seam welds of the sleeve, the inlaid trim band and the bigger box, less the seam spray and the PBT the plate displaces. Section 4.1 takes every change part by part.
- **MCU (lead 9.6: 24 to 32 pins).** The ATtiny3217 in the spec's board is a 24-pin part [recalled], so the baseline price does not change. If the signal count (about 19 signals before the LEDs, `docs/electronics.md` B2.6) forces a 28- or 32-pin part of the same class, expect about the same price [unverified].
- **Temperatures (lead 9.4).** Hot-side parts rated 120 °C continuous are already the spec's materials (PPS hub and nut, PBT lower drum, PP-GF30 cap, potting rated 140 °C or more). If tests A3 or S2 force the lower drum to PPS-GF40, that is a later cost change.

### 4.1 What sections 10 to 12.6 changed, part by part

How to read this table: for every part the decision record or CAD V4 changed, what the D3 model assumed, what is built now, the D3, first-D4 and final prices and the tooling step from D3 to final. Status words as in the start section.

| Line | Part | What the D3 model assumed | As built now (CAD V4; lead 10 to 12.6) | D3 $ @1k | First D4 $ @1k | Final D4 $ @1k / @5k / @10k | Tooling (D3 to final) | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | Dome glass | Glass with a 12 mm frit band at the hole | Ø280 x 3.0 mm only; frit band 20 mm at the hole (r 46-66), 8 mm at the edge; no hole ring in production glass (lead 12.2 item 6, 12.4 item 14) | $3.35 | $3.35 | $3.35 / $2.75 / $2.52 | $2k, unchanged | no change (same print pass) |
| 2 | Stepped rim | Rim on stepped seat planes, 94 g | One seat plane at z -73 for all four pans; the 10 in seal fin about 7 mm longer; a groove with lips for the trim band; 108 g | $2.35 | $2.69 | $2.69 / $2.17 / $1.98 | $3.5k, unchanged | unverified (by weight) |
| 2a | Rim trim band | Trim band 0.3 x about 19 mm, about Ø300, 45 g | Flat ring 0.3 x 5 mm, r 157.4-162.4, 12 g, inlaid in the rim's groove under silicone lips (lead 12.4 item 13) | $1.20 | $0.90 | $0.95 / $0.72 / $0.64 | $2.5k, unchanged (edgewise roller instead of a roll-form die) | unverified |
| 3 | Hub | Hub 34 g | Hub flange r 54 (was 56), R3 rounds at the step and the turn into the annulus; 31 g | $1.13 | $1.08 | $1.08 / $0.82 / $0.73 | $11k hub + nut tool, unchanged | unverified (by weight) |
| 4 | Clamp nut + posts | Nut 23 g | Same nut, its posts 0.4 mm clear of the cap (lead 12.4 item 10); 24 g | $0.79 | $0.81 | $0.81 / $0.60 / $0.53 | in the hub + nut tool | unverified (by weight) |
| 6 | Stepped basket Ø148 | Ø148 cup, flat tray with a 2 mm lip, 11.5 mm perforated band, 55 g | Solid drum Ø148 whose rim curls inward over the cartridge's G5 bead, three key notches, flange r 50-74 falling 1 mm, cone r 50-41 at 38 degrees with 717 holes R1.5 T2.0 (12.67 cm2 open) cut from the food side, dish Ø82, welded ledge ring r 71.0-73.65; 0.35 mm 304, 71 g | $2.35 | $3.88 | $3.88 / $3.29 / $3.06 | $9k to $9.5k (restrike die, laser and ledge fixtures) | unverified (process build-up, basket_elements) |
| 7 | Flame-trap sleeve (cone) | Cylindrical 2 x 40-mesh band, 11.5 mm, 9 g | 2 x 40-mesh cone ring inside the cone (open mesh face 26.0 cm2 above a solid lower band), seam-welded along both edges, 5 g (lead 12.4 item 7) | $0.60 | $0.54 | $0.85 / $0.73 / $0.69 | $1k, unchanged (cone fixture) | unverified |
| 8 | Cartridge (flat disc, fitted) | Ø132 field in a Ø140 frame, cap to r 74, 83 g | Ø138 field (0.108 m2 before potting, about 0.10 m2 active) in a Ø146 frame on the basket ledge (G10, with 1.5 mm spring travel); cap lip at r 76 with 12 ribs (2.0 mm nozzle), the only hard stop on the glass; flared chimney mouth; three key ribs on the cap skirt for the basket; three magnets; 84 g | $2.83 | $2.95 | $3.06 / $2.41 / $2.17 | $7k to $8.5k (cartridge family tool) and $3k to $4k (2K over-mould with the ledge seal) | unverified (element build-up) |
| 9 | Lower drum (deck, skirt, seam lip) | Deck + skirt + bellmouth, 26 g | Lower drum: deck with the Hall pocket and tail groove, skirt to the bottom edge, bellmouth, sharp seam lower lip (1.5 mm wall, edge radius 0.2 mm or less) with the tail slot; 38 g | $0.84 | $1.01 | $1.01 / $0.77 / $0.69 | $8k to $9.8k (lip edge on the parting line, no slide; small cores) | unverified (by weight) |
| 10 | Drum cap band (seam, struts, plate) | Upper shell with the reveal and 8 struts, 41 g | Drum cap band: R4 edge, seam upper wall at 30 degrees, 4 struts straight in the mould pull (one hollow), graphite moulded in with a matte texture, no paint; aluminium plate insert for the fan board; 33 g (28 g PBT + 5 g plate) | $1.12 | $1.13 | $1.22 / $0.93 / $0.83 | $8k, as in D3 (first D4 $9k with lifters; now no lifters, a core pin and the insert location) | unverified |
| 11 | Head shell, neck, top cap, shield | Head shell, neck and top cap, 19 g | The same parts, plus the neck heat shield snapped into a 0.3 mm groove in the bore and the bright low-emissivity underside of the head; 20 g | $1.12 | $1.12 | $1.26 / $0.95 / $0.84 | $11k, unchanged | unverified |
| 16 | PCBA (head + fan boards) | One Ø66 board: charger, MCU, LEDs, boost, driver, load switch in the fan supply | Head board (charger with fold-back, MCU, LEDs, battery-rail switch with soft start) and a fan board Ø33 at the foot of the neck on the aluminium plate (boost, driver, current sense, the fire thermostat's pads; 125 C ambient parts) | $6.65 | $7.58 | $7.64 / $6.14 / $5.59 | EOL fixtures $3k to $3.5k | unverified (125 C parts not confirmed) |
| 17 | Flexes, sensors, thermostat, fixings | Harness with a signal flex on ZIF connectors | Main flex for the switched battery rail (2.6 A), 12 mm, soldered at both ends; five-trace tail with the Hall switch; NTC on the seam roof; strip fire thermostat on the fan board against the plate | $1.00 | $1.25 | $1.37 / $1.08 / $0.97 | none | unverified |
| 14 | Fan (wheel + motor) | Fan at the D3 duty points (Medium 113 Pa, 4,578 rpm, 2.50 W) | Same wheel and motor at the 1-D model's points: Medium 125 Pa, 4,741 rpm, 2.77 W; High 216 Pa, 6,277 rpm, 6.58 W, inside the 8 W limit the motor is sized for | $4.50 | $4.50 | $4.50 / $3.55 / $3.20 | $5k + $3k, unchanged (ask for a hollow stator stem) | no price change (K04 band, recalled) |
| 18 | Packaging + cable | Box 34 x 34 x 14.5 cm for a lid 138.6 mm overall (CAD v3) | Box 355 x 355 x 160 mm for the Ø332 lid, 135 mm tall, with a pulp tray and a head collar (lead 12.4 item 16) | $3.00 | $3.00 | $3.40 / $2.78 / $2.55 | $2.5k to $3k (larger pulp tool, collar die) | unverified |

*(table `d4_parts`)*

**Reasoning, part by part.**
- **Stepped basket (line 6), the largest change against D3.** It is re-costed step by step from K12's own process rates (section 4.2). The 717 holes in a sloped cone cannot be punched by an ordinary flat die after forming. The request asks for both routes (lead 12.3 item 12): holes cut after forming, and a flat blank perforated before forming, with the same limits for either (12.0 cm² or more open after forming, no hole longer than 2.0 mm, no burr on the food side). **This document costs the dearer route, holes cut after forming:** about 87 s of rotary-laser time a basket ($1.20 at 1k before the supplier's margin), cutting from the food side inward so the outside of the cone stays free of burr (lead 12.4 item 8). K12 warned against exactly this kind of feature ("do not specify a field of small round holes in a drawn wall"); the lead chose it for the airflow, and quality comes first. The basket line is $3.88 / $3.29 / $3.06 at 1k / 5k / 10k (D3 $2.35 at 1k). How cheap strainers are made, by perforating the flat blank first, would save about $1.37 a basket; section 4.2 lists the routes and section 5.8 what each does to the totals.
- **Flame-trap sleeve (line 7).** Two layers of 40-mesh form a cone ring inside the cone (5 g of mesh). It stays fixed in the basket and is **seam-welded continuously along both edges**, the lower seam a solid band, so no open mesh lies within 1.0 mm of the dish floor: oil climbs open mesh by capillary action (about 30 mm, est.) and would otherwise bypass the margin of the holes (lead 12.4 item 7). Two laser seams (314 and 258 mm) take about 31 s on the basket's rotary fixture: $0.85 at 1k ($0.69 at 10k), against $0.54 with the tack welds of the first D4 costing (D3 $0.60).
- **Cartridge (line 8).** The Ø138 field needs about 9 % more media than D3 (0.108 m² before potting, about 0.10 m² active after the potting band and the combs, lead 12.4 item 6); the cap grows to the r 76 lip with 12 ribs and a flared mouth (2.2 g more). The 12 ribs are the only hard stop on the glass, with rounded tips, and the bayonet ramp brings them onto the glass in the last 5 degrees of the turn (lead 12.4 item 10): tool details, no piece cost. New in the final reconcile: **three magnets** in the chimney rim instead of one, so one sits under the sensor in each of the three locking positions (lead 12.6 item 7; +$0.06 with placement), and an **allowance for the 1.5 mm spring travel** that keeps the 12 ribs on the glass over its waviness (lead 12.4 item 10, 12.6 item 13), costed as a small 2K lip at the frame's ledge joint G10 (+$0.05 a cartridge, +$1,000 in the 2K tool); a plain plastic-on-steel contact cannot give it, and the lead lists it as detail design for the tooling phase. The basket now hangs on the cartridge by a snap: its rim curls inward over the G5 bead, and three notches in the rim key onto three ribs on the cap skirt so that turning the basket turns the cartridge (lead 12.6 item 13). The ribs are cap-tool geometry and the notches sit in the basket's trim station: no price change assumed. $3.06 / $2.17 at 1k / 10k (first D4 $2.95 / $2.09, D3 $2.83 / $2.00). Section 8 has the element table.
- **Lower drum (line 9).** It carries the skirt down to the bottom edge, the bellmouth and the sharp seam lower lip: 38 g against 26 g in D3, priced by weight (+$0.17 at 1k). **What it means for the mould:** the drum's outer face and the seam's floor meet at the lip's edge, so that edge can sit on the parting line, where an edge comes out sharp with no machining radius (the ruling asks for 0.2 mm or less, no chamfer). No slide is needed if the drum face has about 1 degree of draft for its VDI 24-27 texture. The deck now also has the pocket for the cartridge sensor in its inner flange, a groove for the sensor tail and a slot for it in the lower lip: small cores, about $300 more on the tool (unverified).
- **Drum cap band (line 10).** It carries the seam's upper wall at 30 degrees and the four struts, **straight in the mould pull**: CAD now draws them so (lead 12.3 item 10), so the tool needs no lifters. One of the struts is the hollow **service strut** that carries the sensor tail: its 2.0 × 0.4 mm slot needs one core pin (about $500, unverified); its 0.25 mm side walls are a moulding risk, and a moulder may ask for 0.4 mm walls (a 2.8 mm strut). **No paint:** the graphite body colour is moulded in, with a fine matte texture on the passage walls and the struts (lead 12.3 item 11), so the masked spray (-$0.15 at 1k) and its masking fixtures (-$500) are gone; a light body colour would bring them back (section 5.8). **The aluminium plate** that carries the fan board (Ø40 × 1.5, 6061 or 1050, anodised, knurled edge) is insert-moulded flush as the centre of the top skin (lead 12.6 item 1): about $0.28 at 1k for the blank, the anodising and loading it into the mould (unverified; `docs/electronics.md` B3 says $0.20 to $0.40), and about $500 to locate it in the tool. The plate takes the place of 2.8 g of PBT in the skin (28.1 g of PBT against 30.9 g in the first D4 costing; -$0.04). The tool is $8,000 (first D4 $9,000 with the lifters); the line $1.22 at 1k (first D4 $1.13).
- **Head shell and neck (line 11).** A reflective **heat shield** sits across the neck bore (aluminised polyimide film on a thin PPS ring, 0.4 g), snapped into a 0.3 mm groove in the bore as CAD draws it (a shallow undercut that a core can usually strip; the moulder is asked, a ledge is the fallback; no tool cost assumed), and the ring under the head gets a **bright low-emissivity finish** (film or metallised, r 25 to 35 as CAD draws it, lead 12.7 item 5; accepted for styling by lead 12.6 item 3). Together they keep the drum top's heat out of the battery: +$0.14 at 1k (unverified).
- **Electronics (lines 16 and 17).** Section 4.3. The fan's boost, driver and current sense sit on a fan board at the foot of the neck (lead 12.1 item 5, 12.6 item 1): no new chips, but a second board with its own set-up, silicone coat and test, bonded to the plate on a gap pad (line 16 $7.64 at 1k with the 125 °C grades and the small parts; D3 $6.65); a 12 mm main flex that carries 2.6 A, and a thin tail to the cartridge sensor, potted into its grooves, with the exhaust sensor on the seam roof; the fire thermostat sits on the fan board against the plate (line 17 $1.37 at 1k; D3 $1.00).
- **Rim and trim (lines 2 and 2a).** One seat plane makes the 10 in seal fin about 7 mm longer: the rim is 108 g against 94 g, priced by weight (+$0.34 against D3). It is platinum-cured silicone, costed as compression moulded; the request asks for compression and LSR injection (lead 12.4 item 12). The trim band is a 5 mm flat ring of 12 g instead of a 19 mm band of 45 g (-$0.30 against D3). It is now **inlaid in a groove of the rim with both steel edges under silicone lips**, snapped in or insert-moulded (lead 12.4 item 13): the groove is rim-tool geometry, and snapping it in adds about $0.05 a lid (unverified). The all-silicone rim stays the alternative (10 g lighter).
- **Hub and nut (lines 3 and 4).** CAD V4's hub flange is smaller (r 54) with R3 rounds; by weight, a few cents less. The nut's posts keep 0.4 mm of clearance to the cap (lead 12.4 item 10): no cost.
- **Glass (line 1).** 3.0 mm only (lead 12.4 item 14). The frit band round the hole is 20 mm wide (r 46 to 66) for the same print pass, and there is no hole ring: no change.
- **Box (line 18).** Section 4.4: the box is re-sized to 355 × 355 × 160 mm (lead 12.4 item 16), +$0.40 at 1k, with its freight, storage and postage.
- **Fan (line 14): the cost assumption holds.** The 1-D model has set the duty points on the final geometry (lead 12.4 item 2): Low 89 Pa at 3,976 rpm and 1.60 W, Medium 125 Pa at 4,741 rpm and 2.77 W, High 216 Pa at 6,277 rpm and 6.58 W (D3: Medium 113 Pa, 4,578 rpm, 2.50 W; High 189 Pa, 6,051 rpm, 5.85 W). The fan maker's request now carries them. The motor is sized by the 8 W limit and the wheel's 7,400 rpm maximum speed, and neither moved: clean High rises from 5.85 to 6.58 W, inside the 8 W the motor was always sized for, and High with a filter that is due (8.6 W at 6,904 rpm) is held by the firmware's power limit a little below 6 L/s (lead 12.4 item 5). So the fan line stays $4.50 at 1k ($3.20 at 10k), inside K04's $4 to 7 at 1k to 3k [recalled]. The request also asks for the motor leads up a hollow stator stem (no price change assumed, unverified) and, for comparison only, a motor with its driver built in and wound for the cell voltage (`docs/electronics.md` B9): no boost and no fan board, a cost lever of about $2 a lid (section 5.8), not adopted.

### 4.2 The stepped basket, step by step

How to read this table: each forming, cutting and finishing step for one basket at 1k and 10k, then the supplier's margin and the line price. K12 3.3.2 gives the reference rates at 5k.

| Line | Step | $ @1k | $ @10k | Basis | Status |
|---|---|---|---|---|---|
| 6 | Coil: 0.35 mm 304 2B, about 100 g gross (a 190 mm square) for the 71 g part (drawn part and ledge ring) | $0.40 | $0.33 | K12 3.3.1: China coil $2.2-3.0/kg at 0.5-0.8 mm; $3.3-4.0/kg assumed for 0.35 mm; CAD's corrected 71.1 g (was 63.4 g) still fits the 100 g gross | unverified |
| 6 | Blank and draw: one draw (blank about Ø186 on the Ø148 drum, ratio about 1.26, 24 mm deep) | $0.32 | $0.22 | K12 3.3.2: blank and draw $0.25 at 5k | unverified (recalled rate) |
| 6 | Restrike: the 38-degree cone, the 1 mm flange slope, a flat dish | $0.16 | $0.11 | K12 3.3.2: redraw / size $0.12 at 5k | unverified (recalled rate) |
| 6 | Trim, curl the rim inward (tube r 0.7; it snaps over the cartridge's G5 bead), cut three key notches (lead 12.6 item 13) | $0.25 | $0.18 | K12 3.3.2: trim and flange $0.15 at 5k, plus the curl; notches in the same station as the first D4's hooks | unverified |
| 6 | Perforate the cone after forming: 717 holes Ø1.5 (R1.5 T2.0, 5 rows) on a rotary / 5-axis fiber laser, about 87 s a part (0.1 s a hole plus loading); cut from the food side (outside) inward, so the outside is free of burr; the exit edge inside, up to 0.15 mm, is cleaned by the bead-blast and electropolish (lead 12.4 item 8) | $1.20 | $1.06 | K12 3.3.2: rotary laser $0.45 for 35 s; route per the CAD V4 supplier notes (alternatives in basket_routes) | unverified |
| 6 | Ledge ring r 71.0-73.65, 0.4 mm: butt-welded flat ring, laser-stitched inside the drum at z -31.05 (the G10 land, 2.0 mm under the frame) | $0.25 | $0.17 | estimate; a rolled-in bead could replace the ring (ask the stamping house) | unverified |
| 6 | Finish in the lead 9.8 order: bead-blast, weld, electropolish, passivate | $0.40 | $0.30 | K12 3.3.6: passivation $0.10; electropolish +$0.15-0.40 | unverified (recalled band) |
| 6 | Inspect (hole count by camera, flange flatness, ledge) and pack | $0.12 | $0.08 | K12 3.3.2: $0.08 at 5k | unverified (recalled rate) |
| 6 | Supplier margin 25 % | $0.78 | $0.61 | K12 3.3.2 | recalled rate |
| 6 | **Line 6, final D4 (stepped basket)** | **$3.88** | **$3.06** | D3 line 6: $2.35 / $1.67; first D4: $3.88 / $3.06 | unverified |
| 7 | Mesh: two layers of 40-mesh 304 cloth (0.18 mm wire), a developed cone sector of about 31 cm2 each plus nesting waste | $0.10 | $0.07 | about $11/m2 for China cloth assumed (P04's retail sheet is about 15 times that) | unverified |
| 7 | Cut the sector, roll it into a cone, seam-weld | $0.15 | $0.10 | estimate | unverified |
| 7 | Fit inside the cone and laser seam-weld both edges continuously on the rotary fixture, the lower seam as a solid band about 1.5 mm wide (lead 12.4 item 7: no tacks; no open mesh within 1.0 mm of the dish floor), about 31 s a part, before electropolishing | $0.43 | $0.38 | the rotary-laser rate of the cone holes; seams 314 mm (top, r 50) at about 40 mm/s and 258 mm (bottom, r 41) at about 20 mm/s with a wobble head, plus 10 s loading (est.); the first D4 costed tack welds at $0.18 / $0.13 | unverified |
| 7 | Supplier margin 25 % | $0.17 | $0.14 | K12 3.3.2 | recalled rate |
| 7 | **Line 7, final D4 (cone sleeve)** | **$0.85** | **$0.69** | D3 line 7: $0.60 / $0.39; first D4: $0.54 / $0.38 | unverified |

*(table `basket_elements`; every step is unverified until the stamping house quotes)*

How to read this table: other ways to make the 717 holes. The second column is the perforation step alone; the third is what it does to the basket price against the costed route, margin included; the fourth is the extra hard tooling.

| Route for the cone holes | Perforation step @1k / @10k (before margin) | Basket line 6 against the costed route, @1k / @10k | Extra hard tooling | Note |
|---|---|---|---|---|
| A. Laser after forming, rotary / 5-axis head with a scanner (costed) | $1.20 / $1.06 | +$0.00 / +$0.00 | - | The CAD V4 supplier notes' route: holes true on the cone, burr side controlled |
| A, slow: plain 5-axis head, about 0.2 s a hole | $2.20 / $1.93 | +$1.25 / +$1.09 | - | High case of the costed route if no scanner head is used |
| B1. Perforate the flat blank on a flat-bed laser (fly-cutting, about 0.04 s a hole), then draw | $0.32 / $0.28 | -$1.10 / -$0.98 | - | Holes near the two bends distort and the webs (0.5 mm) may crack; the supplier must show measured holes (supplier notes) |
| B2. Perforating die with 717 pins in the blanking station, then draw | $0.10 / $0.06 | -$1.37 / -$1.25 | $8,000 | As B1; how cheap strainers are made; cheapest at volume |
| C. Cam (wedge) pierce die after forming, indexed sectors, punches normal to the cone | $0.30 / $0.20 | -$1.12 / -$1.08 | $15,000 | Holes true; a long, costly die build; pays back above about 15,000 baskets |
| D. Three pieces: drawn drum and flange, a cone rolled from stock perforated R1.5 T2.0 coil, a dish; two laser seams | $0.75 / $0.60 | -$0.56 / -$0.58 | $2,000 | Not recommended: two seams and crevices in the grease path of a dishwasher part |

*(table `basket_routes`)*

- **Costed: route A.** It follows the supplier notes and gives true holes on the cone, cut from the food side inward: the outside of the cone is free of burr, and a raised edge of up to 0.15 mm on the inside is accepted (it helps to keep an oil film from weeping through a hole; lead 12.4 item 8). Its price rests on the laser time per hole: with a scanner head about 0.1 s a hole, with a plain 5-axis head about 0.2 s ($1.25 more a basket).
- **Most likely to be cheaper: route B.** Cheap tea and sink strainers are made from sheet that is perforated before it is formed. Here the holes run to within 1 mm of two bends and the webs are 0.5 mm, so the holes near the bends may distort and the webs may crack. The supplier must show measured holes before this route is accepted, within the limits of lead 12.3 item 12 (12.0 cm² or more open after forming, no hole longer than 2.0 mm, no burr on the food side). It saves about $1.10 (flat-bed laser) to $1.37 (a perforating die) a basket.
- **Route C** (a cam die after forming) gives true holes and a low piece price, but its tooling does not pay back within the first campaign.
- **Route D** (a three-piece basket) is listed only to be ruled out: it puts two seams and their crevices into the grease path of a dishwasher part.

### 4.3 Electronics: the head board and the fan board

How to read this table: the parts that lead 12.1 item 5 and 12.6 moved or added, with the price class and status that `docs/electronics.md` revision 4 Part B gives them, and where each is in this cost.

| Part (electronics.md revision 4, Part B) | Where | Price class at 1k (B3) | Status | In this cost as |
|---|---|---|---|---|
| 5 V boost TPS61022 (on the fan board) | fan board | about $0.86 (LCSC) | web (P03); 125 C ambient not confirmed (Issue 35) | existing part, moved; grade risk in cost_risks |
| 1 uH inductor, 6-9 A saturation, 150 C (AEC-Q200) or at least 125 C | fan board | K08: $0.10-0.25 | recalled | grade uplift in the 125 C row |
| Output 3 x 22 uF and input 2 x 22 uF, X7S or X8R | fan board | not in B3 | recalled | grade uplift in the 125 C row |
| Motor driver, DRV10964 class (ambient to about 125 C) | fan board | about $0.5-1.2 | specs web, price recalled | existing part, moved; a -Q1 grade is in the high case |
| Current sense: 20 mOhm shunt + INA180-Q1-class amplifier | fan board | K08: $0.06-0.30 | recalled | existing; -Q1 uplift in the 125 C row |
| Fan board itself: Ø33 disc and tongue, 0.8 mm 2-layer, high-Tg FR-4 (Tg 170 C or more), ENIG, silicone coat | fan board | not costed in B3 | unverified | first D4 row: a second board ($0.55 at 1k) |
| Insulating gap pad 0.2 mm between the fan board and the plate | fan board | not in B3 | unverified | final row, line 16 ($0.06) |
| Aluminium plate Ø40 x 1.5 (6061 or 1050), anodised, insert-moulded as the cap band's skin centre | cap band | about $0.20-0.40 with insert moulding | unverified | final row, line 10 ($0.28) |
| Neck heat shield: aluminised polyimide film on a PPS ring, Ø46.5 | neck | about $0.05-0.15 | unverified | final row, line 11 (with the underside: $0.14) |
| Bright low-emissivity underside of the head (film or metallised), r 25-35 | head | about $0.02-0.05 | unverified; styling accepted by lead 12.6 item 3 | final row, line 11 |
| Hall switch, micropower omnipolar, 125 C ambient, at the end of the five-trace tail in the deck flange | deck flange | about $0.06-0.25 (a 125 C part may cost more) | recalled; part not chosen | price stays in line 16; uplift in the 125 C row; if none exists, power it from an MCU pin |
| Main flex: 12 mm, two 2.5 mm power traces, about 30 mm, soldered at both ends | neck | with the five-trace tail about $0.15-0.30 | unverified | first D4 row, line 17 ($0.25) |
| Five-trace tail: about 80 x 1.8 mm, signals only (Hall switch and exhaust-NTC leads), through the service strut, potted in grooves rated 150 C | deck, strut, cap band | with the main flex about $0.15-0.30 | unverified | final row, line 17 ($0.12 with potting and joins) |
| Three N42SH magnets 2.0 x 1.0 x 2.0 mm in the chimney rim (CAD V4) | cartridge | about $0.02-0.04 each | recalled | cartridge element ($0.11 with placement) |
| Exhaust NTC bead on the seam roof (lead 12.6 item 8) | cap band | NTC $0.12-0.40 | recalled | in line 17's base price; lead joins in the five-trace-tail row |
| Fire thermostat: strip-type NC bimetal, 150 +/- 5 C, auto-reset, on the fan board against the plate through a board window (lead 12.6 item 8, revised at 18:00) | fan board | about $0.5-1.5 (electronics.md B3) | recalled class; part not chosen | in line 17's base price (the guard thermostat's $1-2 it replaces); hand-soldered with the fan board |
| Battery-rail switch: P-MOSFET 10 mOhm or less at -2.5 V, 20 V, 6 A, soft start (lead 12.1 a: accepted) | head | about $0.10-0.35 | recalled; part not chosen | D3 switch allowance ($0.25) kept; soft start in its own row |
| Charge fold-back: second ISET resistor (1.78 k) + small N-MOSFET | head | about $0.01-0.02 | recalled | row with the soft start |
| Cell temperature sensing: pack NTC (MCU) and the charger's TS NTC under the cell (B about 4,250 K) | head / pack | already in lines 15 and 16 | recalled | no change: firmware 0.4 uses the existing pack NTC |

*(table `electronics_d4`)*

- **The split.** The head board keeps the cell and its protection, the charger, the MCU, the halo LEDs and the button, plus the battery-rail switch with soft start (the "true off" switch of lead 9.6, placed at the head end by lead 12.1 item 5 (a)) and the second ISET resistor and FET for the charge fold-back (0.5 A above 38 °C). **The fan board** (Ø33, two layers) sits at the foot of the neck, on the aluminium plate moulded into the top of the drum, with a 0.2 mm insulating gap pad between them (lead 12.6 item 1). It carries the 5 V boost, its inductor and capacitors, the motor driver, the shunt and the amplifier, and the fire thermostat with its can on the plate. The plate passes their heat down into the fan chamber; a reflective shield across the neck and a bright finish under the head keep it out of the battery. The PCBA line is $7.64 at 1k (first D4 $7.58, D3 $6.65); the plate is in line 10 and the shield and finish in line 11.
- **Why it moved.** A board on the outer deck, where the first D4 put it, cannot be wired: the wheel's back plate runs under the drum's top skin and the outlet seam goes all the way round (lead 12.6). The board itself costs the same at the neck foot; what is new is the plate, the gap pad, the shield and the bright underside (+$0.48 at 1k together).
- **125 °C parts.** The plate runs at about 79 to 92 °C (est.), up to about 108 °C at the 8 W limit in the pessimistic case, and a hot-lid wake can start the fan with it at 110 to 120 °C, so every fan-board part must run at 125 °C ambient (lead 12.1 item 5 (c), 12.6 item 10; `docs/electronics.md` B6, Issue 35). The cartridge sensor (the Hall switch) now sits in the deck's inner flange at about exhaust temperature and needs a 125 °C rating too. **None is confirmed yet.** The cost carries the grade uplift of the inductor, the capacitors, the amplifier and the Hall switch ($0.33 at 1k, unverified). If the TPS61022 boost and the DRV10964-class driver cannot be shown to work at 125 °C, an automotive-class boost and a -Q1 driver add about $1.00 at 1k ($0.75 at 10k); section 5.8 shows the effect. A motor with its driver built in (`docs/electronics.md` B9) would remove the boost and the fan board altogether (section 5.8; not adopted).
- **The main flex and the five-trace tail.** The main flex runs down the neck: 12 mm wide, two 2.5 mm power traces for the switched battery rail and its return (up to 2.6 A), about 30 mm long with an S-fold, adhesiveless polyimide, soldered at both ends (no connector can carry the power pair at that size). The head board, the flex and the fan board go into the neck as one soldered set. The **five-trace tail** (about 80 × 1.8 mm, signals only) carries the Hall switch in the deck flange on three traces and the exhaust sensor's two leads; it runs in potted grooves and up the hollow service strut. The tail, its potting and the joins add $0.12 at 1k (unverified). The Hall switch itself (125 °C grade) is priced in line 16.
- **The fire thermostat** (lead 12.6 item 8, revised at 18:00). The exhaust sensor sits on the roof of the seam passage. The hardware fire cut-out is a strip-type bimetal thermostat (opens at about 150 °C, auto-reset) on the fan board with its can on the plate, in series with the fan supply where it is made: no power wiring crosses the seam and the tail stays at five signal traces. CAD found that a standard thermostat on the production inlet guard would block part of the fan inlet, and that its power loop would not fit the service strut. The strip part (about $0.5 to 1.5, `docs/electronics.md` B3) costs no more than the guard thermostat it replaces, so line 17 keeps its price. It is a slow backup (about 1.7 to 2.8 minutes to open at a sustained 250 °C exhaust, est.); the firmware's fire stop stays the only fast cut. The fallback, a thermostat on the collector floor with its loop through a second hollow strut, is not costed.
- **Three magnets** in the cartridge's chimney rim, one for each locking position (lead 12.6 item 7), are priced in the cartridge (section 8); the bill counts them once, there.
- **Cell temperature sensing** needs no new part: firmware 0.4's step-up reads the pack's own NTC, and the charger's TS thermistor was already on the board (its B value of about 4,250 K is a specification, not a price).
- **Not costed: the board design itself** (schematic capture and layout of two boards and two flexes). It is engineering work, as it was in D3.

**Mass.** The lid comes to **1,095 g** as CAD V4 now builds it (`cad/out_v4/mass_table.json` read 1,094.7 g when this reconcile last ran at 18:02; reconcile inputs A.10). CAD has installed the fan board, the plate, the shield, the flexes, the strip fire thermostat (1.0 g, est.), the wider ledge ring, the mesh band and the basket's snap-and-key hem, and it corrected the basket to 71.1 g (every earlier basket mass was 7 to 8 g low). That is 5 g under the 1,100 g target and 25 g under the 1,120 g hard limit (lead 10.6). With the 1.5 to 2 mm glass gaskets of lead 9.8 (CAD draws 1.2 mm) and the trim detail, the lid as built is estimated at 1,100 to 1,108 g: **the target is missed by a few grams; the limit holds, and no mass may be added** (lead 12.6 item 9, final). The lead's order for taking mass out in the tooling phase, with what each does to the cost (est., not in the totals): core out the silicone rim (15 g or more; about -$0.37 a lid at 1k and -$0.28 at 10k if priced by weight, the method of line 2), the all-silicone rim (10 g; about -$0.90 at 1k without the trim band, a styling decision), a 1.0 mm plate instead of 1.5 mm (under 2 g; under a cent of aluminium). None of this changes a price in the totals: the basket's coil allowance already covered 71 g. The all-silicone rim gives 1,085 g in CAD. With 3.2 mm glass the lid would be about 1,136 to 1,144 g as built (the as-built range plus 36 g of glass; lead 12.4 item 14), over the limit: 3.0 mm only.

**Where a web price anchors a line** (all from the P-reports; none is a quote for our part):
- Glass: stock 30 cm lids sell at $1.10 to 1.30, and silicone-rim lids at $1.60 to 3.00 FOB (P04). A custom hole has not been quoted.
- Fan: catalog 7530 blowers are $9.75 to 10.21 at 200 to 600 pieces (P01). That is about twice the custom-fan line, which is why the spec picks a custom fan.
- Honeycomb: $1 to 2 per 100 × 100 × 50 mm block at volume (P02). Our Ø66 × 22 mm plug is about 15 % of a block.
- Cartridge: round H13 + carbon discs (100 × 20 mm) are catalogue items at a $2.98 to 4.50 listing band at MOQ 100 (P02). The D4 disc ($3.06 at 1k) sits at the low end of that band at ten times the quantity.
- PCBA chips: BQ24075 $0.47 to 0.56, TPS61022 $0.86, ATtiny3217 $0.97 to 1.02 at 1k (P03).
- Magnets: N42SH $0.35 at 25k (P04).

How to read this table: the BOM summed by sub-assembly at 1k and 10k, with the pilot routes of section 5.2.

| Sub-assembly | Mass g | $ @1k | $ @10k | Share of cost @1k | $ @50 (pilot route) | $ @300 (pilot route) |
|---|---|---|---|---|---|---|
| Dome | 662 | $6.99 | $5.14 | 17 % | $37.60 | $19.10 |
| Hub and nut | 63 | $2.26 | $1.51 | 5 % | $60.70 | $9.30 |
| Basket | 76 | $4.73 | $3.75 | 11 % | $21.50 | $12.20 |
| Cartridge | 84 | $3.06 | $2.17 | 7 % | $9.90 | $5.50 |
| Puck | 81 | $2.68 | $1.82 | 6 % | $25.50 | $19.00 |
| Fan | 32 | $4.50 | $3.20 | 11 % | $17.00 | $14.00 |
| Grip head | 24 | $1.76 | $1.19 | 4 % | $21.60 | $16.50 |
| Electronics | 22 | $9.01 | $6.56 | 21 % | $30.00 | $15.40 |
| Cell pack | 50 | $3.92 | $3.09 | 9 % | $15.50 | $6.70 |
| Packaging | (520, not in lid) | $3.40 | $2.55 | 8 % | $9.20 | $5.60 |
| **Total** | **1,095** | **$42.31** | **$30.98** | 100 % | **$248.50** | **$123.30** |

*(table `bom_subassemblies`; the pilot columns are explained in section 5.2)*

**Reading.**
- Electronics, dome, fan and cell are 58 % of the material cost.
- The dome (glass, rim, trim band) is 61 % of the mass.
- K12's rule of thumb: $1 of BOM becomes about $1.28 ex-works and $1.41 to $1.99 landed on its Plan basis. Each $1 of landed cost moves a Kickstarter price floor by about $1.30 and a retail price floor by $1.40 to $2.00 (K12 8). So $1 of BOM saved lowers the retail price floor by about $2 to $4.

**Cost-down path at 10k (spec D1 4.3).** No change to filtration, safety or materials. One step changes: the spec named a CH32V003-class MCU, which comes in 20 pins or fewer [recalled], outside the 24 to 32 pins of lead 9.6 (spec Issue 11). This model takes a low-cost 24- to 32-pin part instead and saves $0.60 rather than $0.85 [unverified; no part chosen]. The PCBA consolidation step now has to come from part count: the two boards stay (lead 12.1, 12.6). The motor with a built-in driver of `docs/electronics.md` B9 goes further than the first step (no fan board and no plate either); it is a lever in section 5.8, not part of this path.

How to read this table: each step's saving per lid at 10k, then the ex-works and landed cost after all of them.

| Cost-down step at 10k (spec D1 4.3; MCU step changed for lead 9.6; no change to filtration, safety or materials) | Effect |
|---|---|
| Motor wound for one cell + 2-5.5 V sine driver; delete the 5 V boost (and with it the fan board's least certain 125 C part) | -$0.90 |
| Low-cost 24-32-pin MCU instead of the ATtiny3217 class (lead 9.6; unverified saving) | -$0.60 |
| PCBA consolidation: fewer parts on the head and fan boards (the two boards stay, lead 12.1, 12.6) | -$0.60 |
| Glass second source | -$0.30 |
| Honeycomb second source | -$0.20 |
| Labour $2.20 -> $2.00 (assumed in the spec script, not in the spec table) | -$0.20 |
| **Ex-works at 10k: before -> after** | **$37.50 -> $34.35** |
| Landed after cost-down at 10 % / 25 % / 35 % | $40.65 / $47.35 / $51.81 |

*(table `cost_down`. The spec's $28.2 becomes $34.35 here: the lead's BOM changes add $5.18 at 10k, and the MCU step saves $0.25 less.)*

### 4.4 The box, its freight, storage and postage

The box of D3 and the first D4 (34 × 34 × 14.5 cm) is too small for the 332 × 135 mm lid with protection (lead 12.4 item 16). The new box is **355 × 355 × 160 mm** outside: about 11 mm of moulded pulp round the rim, which holds the lid with the basket clear of the box floor, and about 12 mm over the head, where a die-cut corrugated collar locates it. The lid ships assembled: taking the puck off and nesting it inside the dome does not work in V2, because the basket and the cartridge fill the space under the glass. Everything that follows from the box is re-costed below. How to read this table: the old box and the new one side by side, with what each costs per lid and per parcel.

|  | D3 and first D4 box | Final D4 box | Basis |
|---|---|---|---|
| Box outside (mm) | 340 x 340 x 145 | 355 x 355 x 160 | lead 12.4 item 16: the D3 box is too small for the 332 x 135 mm lid with protection |
| Volume (litres; cubic feet) | 16.8; 0.59 | 20.2; 0.71 | K12's 33 x 33 x 13 cm box: 14.2 L |
| Gross weight (lid as built + packaging) | 1.56 kg (3.4 lb) | 1.62 kg (3.6 lb) | lid about 1,100 g as built (CAD 1,094.7 g + the thicker gaskets; lead 12.6 item 9), packaging about 520 g (est.; D3 465 g) |
| Master carton | 4 boxes, stacked | 4 boxes, stacked (about 36 x 36 x 66 cm) | K12 3.10: a 4-unit master carton |
| US pallet (48 x 40 in, 1.8 m loaded) | 48 lids | 48 lids | 6 cartons a layer, 2 layers |
| 40-ft high-cube container, floor-loaded | about 3,600 lids | about 3,000 lids | K12 4.1: 4,280 of its 14.2 L boxes in 68 m3; 5,000 lids now need about 1.7 containers |
| Sea freight per lid at 1k / 5k / 10k | $5.27 / $2.07 / $1.38 | $6.25 / $2.46 / $1.64 | K12 4.2 volume rates x the box volume + fixed fees [LOW] |
| UPS / FedEx billing weight (dimensional, 139 in3 per lb) | 8 lb (9 lb if each side is rounded up) | 9 lb (10 lb if each side is rounded up) | K12 4.1; the rounding rule is to be checked |
| USPS Ground Advantage billing weight | 4 lb actual | 4 lb actual | no dimensional weight up to 1 cu ft (recalled); the 0.5 cu ft cubic tier applies to neither box |
| Postage allowance in the model (above K12's $10.25 for 7 lb) | $0.75 | $1.50 | $0.75 per billing pound on UPS/FedEx Ground: the cautious case; USPS may be cheaper |
| Storage per lid (2-3 months) | $1.06 | $1.28 | K12 5.1: $0.90 for 0.5 cu ft, by volume |
| Fulfilment per order (3PL, postage, receiving, storage) | $15.61 | $16.58 | used for every delivered cost |
| Amazon fulfilment fee | $8.30 | $9.10 | + $0.40 per shipping-weight pound over K12's 7 lb [recalled, LOW] |
| Packaging line (box, tray, collar, manual, cable) at 1k / 10k | $3.00 / $2.25 | $3.40 / $2.55 | 12 % more board, a deeper tray, a collar for the head, a larger master-carton share (est.) |

*(table `box`; all estimates. K12 4.1 to 5.2 give the rates; the carriers' rounding rules and the Amazon fee are recalled, not checked)*

- **Sea freight** is charged by volume: +$0.98 a lid at 1,000, +$0.39 at 5,000 and +$0.26 at 10,000. 5,000 lids now need about 1.7 containers instead of 1.4.
- **Postage** is the larger effect per backer. UPS and FedEx bill this box by its size, as 9 lb (10 lb if they round each side up to the next inch), against 8 lb for the old box. The model takes UPS/FedEx Ground at 9 lb as the cautious case (+$0.75 a parcel). USPS Ground Advantage bills a parcel under 1 cubic foot on its actual weight (about 4 lb), so a 3PL that ships it by USPS may do better: ask for both in the 3PL quote (section 10).
- **Storage** is charged by volume: +$0.22 a lid for two to three months.
- **Amazon's fulfilment fee** follows the shipping weight: about +$0.80 (recalled, LOW).
- **The box itself** costs about $0.40 more at 1,000 ($0.30 at 10,000): 12 % more board, a deeper pulp tray, the collar, and a larger master-carton share. The pulp tool and dies cost about $500 more.

---

## 5. Cost model at 50 / 300 / 1k / 5k / 10k units

### 5.1 How each volume is built

- **50 units, pilot, no hard tooling.**
  - Hub and nut machined from PPS stock, because they sit in the food zone.
  - Lower drum printed in PPS-CF; cap band and head shells in MJF.
  - The stepped basket spun on a mandrel in a China sheet-metal shop, its cone laser-perforated on a rotary fixture; flat-disc cartridges from an OEM sample run.
  - Head and fan boards JLC-assembled, joined by a JLC flex; the fan board's aluminium plate sits on top of the printed skin (CAD variant C1).
  - Catalog Same Sky 7530 blower in the taller cap of lead 9.7 (+14 mm), so pilot units stand about 14 mm taller than the design and run louder than the target. Flat out it moves about 3.7 L/s hot, so it reaches neither Medium (4.0 L/s) nor High (6.0 L/s, lead D5): on a pilot unit both run it at full speed (1-D model, `analysis/model/results/v2_fix.md`). It is rated 70 °C and breathes 72 to 80 °C of exhaust at Medium and Low over a 230 °C pan (about 74 °C at its own flat-out point; spec Issue 18), so expect early fan failures: keep spares and tell pilot users. The Rev B printed wheel on a hobby ESC is not a pilot option: its six-step drive whines (P01).
  - Cell: an off-the-shelf certified single-cell pack with its UN 38.3 and IEC 62133-2 reports on file (K11 3.2, option A). A pack you assemble yourself is a new battery that needs its own UN 38.3 tests before any unit goes by carrier (K11 3.1). Without a certified pack, hand-deliver the units.
  - Built and shipped by you, with a paid helper at $20 an hour.
  - Glass from a factory sample lot.
  - Soft tools: a rim mould, the basket mandrel and laser fixture, and test jigs.
- **300 units, pilot with soft tools only where they pay** (section 6.3).
  - Soft tools for the hub and nut, gaskets, the cartridge cap, chimney and comb frame, and basket fixtures.
  - Plastics stay printed: four mould tools would cost $12k and save only about $6.5k at 300.
  - Same catalog blower in the taller cap.
- **1k, 5k, 10k: contract manufacturer in China with the spec's hard tooling.**
  - Ex-works = (materials × (1 + scrap) + labour) × (1 + overhead) + inspection. This is the spec and K12 formula.
  - Scrap, labour, overhead and inspection: 3.5 % / $3.00 / 15 % / $0.50 at 1k; 2.5 % / $2.60 / 12 % / $0.18 at 5k; 2.5 % / $2.20 / 10 % / $0.15 at 10k.
  - Sea freight to a US warehouse.

### 5.2 Pilot line items

How to read this table: the price of each part when you build 50 or 300 lids without hard tools, and how each is made.

| # | Part | $ @50 | Route at 50 (all unverified) | $ @300 | Route at 300 (all unverified) |
|---|---|---|---|---|---|
| 1 | Dome glass | $19.00 | Factory sample lot: about $11 a piece on the deeper form + about $8 courier share; no frit [CN] | $9.50 | Short run: about $6.50 a piece + $3 freight; frit from a soft screen [CN] |
| 2 | Stepped rim | $10.60 | HCR compression moulding from a soft aluminium tool [CN] | $5.60 | Same soft tool [CN] |
| 2a | Rim trim band | $8.00 | Laser-cut 0.3 mm 304 shim strip, rolled edgewise, spot-welded, hand-brushed | $4.00 | Same, on a rolling fixture |
| 3 | Hub | $35.00 | CNC-machined from PPS stock (food-contact grade to be confirmed) [CN] | $4.00 | Soft tool with hand-loaded thread inserts [CN] |
| 4 | Clamp nut + posts | $23.00 | CNC-machined from PPS stock [CN] | $3.30 | Soft tool with hand-loaded thread insert [CN] |
| 5 | Glass gaskets G1/G2 | $2.70 | Cast in printed moulds (food-safe platinum casting silicone) | $2.00 | Compression plates (soft tool) [CN] |
| 6 | Stepped basket Ø148 | $18.00 | Spun on a mandrel in 0.4-0.5 mm 304, cone laser-perforated on a rotary fixture, ledge ring welded, electropolished [CN] | $11.00 | Same route, on fixtures [CN] |
| 7 | Flame-trap sleeve (cone) | $3.50 | Cut from woven cloth, rolled to a cone, crimped | $1.20 | Same, on a fixture |
| 8 | Cartridge (flat disc, fitted) | $9.90 | OEM sample run (MOQ about 100) [CN] | $5.50 | OEM short run with soft-tooled cap, chimney and comb frame [CN] |
| 9 | Lower drum (deck, skirt, seam lip) | $9.50 | Own print in PPS-CF, annealed | $7.20 | Own print / print farm |
| 10 | Drum cap band (seam, struts, plate) | $12.00 | MJF PA12 dyed, coated (priced by volume) [CN] | $9.80 | MJF PA12 dyed, coated [CN] |
| 11 | Head shell, neck, top cap, shield | $11.60 | MJF PA12 dyed, coated (priced by volume) [CN] | $8.50 | MJF PA12 dyed, coated [CN] |
| 12 | Halo light guide + cap | $10.00 | Clear SLA light guide + MJF cap | $8.00 | Same |
| 13 | Inlet guard + felt | $4.00 | Laser-cut sheet + hand-cut felt | $2.00 | Same |
| 14 | Fan (wheel + motor) | $17.00 | Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200) | $14.00 | Same catalog blower at the 200-piece price (P01) |
| 15 | Cell pack | $15.50 | Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced | $6.70 | Pack house small run [CN] |
| 16 | PCBA (head + fan boards) | $16.50 | JLC-assembled head and fan boards, Western ICs, hand-coated (12 V boost on the fan board for the 7530) [CN] | $8.60 | Same boards, 300-off [CN] |
| 17 | Flexes, sensors, thermostat, fixings | $13.50 | Catalog parts, JLC flexes, hand-made harness | $6.80 | Same, kitted |
| 18 | Packaging + cable | $9.20 | Short-run kraft box, die-cut corrugated insert | $5.60 | Digital short-run box |
|  | **Materials** | **$248.50** | China-bought share 63 % | **$123.30** | China-bought share 60 % |

*(table `pilot_lines`. [CN] means you buy it from China and pay import duty on it. Every pilot price is unverified.)*

A pilot unit costs about $332 at 50 and $161 at 300, landed at 25 %. That is 4.3 and 2.1 times the 1k cost. The largest items at 50 are the machined PPS hub and nut ($58), the printed shells, the spun and laser-cut basket and the sample-lot glass.

K12 shows a "lean" 50-unit route at about $95 to $105 per unit: everything printed in-house, unpaid labour. That route is fine for units you keep. It is not right for units others cook with, because printed parts would sit in the food zone.

### 5.3 Unit cost waterfall (reference tariff 25 %)

How to read this table: one column per volume; each row adds one cost to the lid on its way from the factory to the backer.

| Per unit, USD | 50 (pilot) | 300 (pilot, soft tools) | 1k | 5k | 10k | 10k after cost-down |
|---|---|---|---|---|---|---|
| Materials | $248.50 | $123.30 | $42.31 | $34.02 | $30.98 | $28.38 |
| Scrap / yield | $19.88 | $6.17 | $1.48 | $0.85 | $0.77 | $0.71 |
| Labour (assembly, test, pack) | $16.67 | $10.00 | $3.00 | $2.60 | $2.20 | $2.00 |
| CM overhead and profit (CM route only) | $0.00 | $0.00 | $7.02 | $4.50 | $3.40 | $3.11 |
| Inspection, export handling | $0.00 | $0.00 | $0.50 | $0.18 | $0.15 | $0.15 |
| **Ex-works / bench cost** | $285.05 | $139.47 | $54.31 | $42.14 | $37.50 | $34.35 |
| Freight (sea; pilots: inbound courier) | $8.20 | $2.60 | $6.25 | $2.46 | $1.64 | $1.64 |
| Duty at 25 % (incl. tooling assist) | $38.90 | $18.62 | $16.21 | $13.14 | $11.96 | $11.17 |
| Customs fees (MPF, HMF) | $0.00 | $0.00 | $0.31 | $0.20 | $0.19 | $0.19 |
| **Landed, 25 % (S2)** | $332.14 | $160.69 | $77.07 | $57.93 | $51.30 | $47.35 |
| Fulfilment (3PL + postage; pilots self-ship) | $12.50 | $12.50 | $16.58 | $16.58 | $16.58 | $16.58 |
| Replacement / warranty reserve (4 %) | $13.79 | $6.93 | $3.75 | $2.98 | $2.72 | $2.56 |
| **Delivered cost per unit, 25 %** | $358.43 | $180.12 | $97.40 | $77.50 | $70.59 | $66.49 |

*(table `waterfall_ref`. For the pilots, "freight" is inbound courier on China parts and duty applies to China-bought parts only. Freight and fulfilment are for the 355 × 355 × 160 mm box of section 4.4; see `assumptions`.)*

**About the duty line.** The duty includes the "tooling assist": moulds and dies you pay for and the factory uses count as part of the goods' value for duty (K12 4.5). The model spreads $99,800 over 10,000 units, which adds $9.98 per unit to the customs value (first D4 $9.90, D3 $9.40). If customs required it all to be charged on a first 1,000-unit shipment, duty would rise by about $23 per unit at 25 %. Agree the spreading method with your customs broker before the first entry.

### 5.4 Tariff scenarios (all unverified)

How to read this table: the four duty rates the model runs, and what each stands for.

| Scenario | Duty on customs value | What it represents (all unverified) |
|---|---|---|
| S1 | 10 % | Policy-change low: only if Section 301 no longer applies (exclusion, or non-China origin with a 10 % baseline) |
| S2 | 25 % | Section 301 List 3 alone (recalled floor for China origin); reference case in this document |
| S3 | 35 % | Section 301 + an assumed 10 % general surcharge (K12 'Mid'; 2026 status unknown) |
| S4 | 55 % | May-Nov 2025 level (K12 'High') |

*(table `tariffs`)*

How to read this table: the landed cost per lid under each duty rate.

| Landed per unit | 50 (pilot) | 300 (pilot, soft tools) | 1k | 5k | 10k | 10k after cost-down |
|---|---|---|---|---|---|---|
| S1 (10 %) | $308.80 | $149.51 | $67.35 | $50.05 | $44.12 | $40.65 |
| S2 (25 %) | $332.14 | $160.69 | $77.07 | $57.93 | $51.30 | $47.35 |
| S3 (35 %) | $347.70 | $168.14 | $83.55 | $63.19 | $56.08 | $51.81 |
| S4 (55 %) | $378.82 | $183.04 | $96.52 | $73.70 | $65.65 | $60.75 |
| S2 + K12 Plan premium (+11 % ex-works) | - | - | $84.58 | $63.75 | $56.47 | $52.08 |

*(table `landed_by_tariff`. The last row adds K12's "Plan" premium: K12 found that a risk-weighted median sits about 11 % above the sum of nominal prices.)*

**What to check, in this order** (from K12 13; ask a licensed customs broker):
1. On hts.usitc.gov, the general duty rate of **HTS 8414.60.00** (recalled as free) and its Chapter 99 footnotes. 9903.88.03 is Section 301 List 3 at 25 % (recalled).
2. Whether any 2026 general surcharge applies now. The Section 122 surcharge K12 recalls was limited to 150 days and may have lapsed, been extended or been replaced.
3. Whether the product, or its steel content, falls under the Section 232 steel "derivative" list. The basket and the trim band are steel.
4. Request a **binding classification ruling** from US Customs for the complete lid as a "recirculating cooking-fume hood with fan and filter" under 8414.60.00. Never describe it as a "lid" on import papers. If it were classed as kitchen glassware (7013.49, 12.5 % base, recalled), duty rises by about $4 to $5 per unit.
5. The rate for replacement cartridges (8421.99 is recalled as free + 25 %).
6. How the broker will spread the tooling assist.

Scenario S1 (10 %) is **not available** to a China-made first run while Section 301 stands (K12 audit). It is shown only as a policy-change case. Spec D1 used 10 % as its low case; see section 11.

### 5.5 How this model matches the spec

Spec D3 and D4 have no cost roll-up of their own (lead 9.1), so the comparison is with spec D1 4.3, the last spec roll-up.

How to read this table: the spec D1 number, this model's D4 number, and why they differ.

| Quantity | Spec D1 4.3 | This model (final D4) | Why different |
|---|---|---|---|
| Ex-works 1k | $46.4 | $54.31 | BOM: lead s3 -$0.50, s8 $2.11, s9 $0.76, s10-12.3 $2.96, s12.4-12.6 $1.28 |
| Ex-works 10k | $31.7 | $37.50 | BOM: lead s3 -$0.35, s8 $1.48, s9 $0.57, s10-12.3 $2.45, s12.4-12.6 $1.03 |
| Landed 1k, 10 % | $56 | $67.35 | BOM as above; bigger box (freight $6.25 vs $4.55); assist $9.98/unit vs spec $4.00 |
| Landed 1k, 35 % | $69 | $83.55 | same |
| Landed 10k, 10 % | $36 | $44.12 | BOM as above; freight $1.64 vs $1.19; assist $9.98/unit vs spec $0.80 |
| Landed 10k, 35 % | $45 | $56.08 | same |

*(table `spec_reconciliation`)*

**Important.** The spec calls its $46.4 / $31.7 "Plan basis". In fact they use the K12 formula on nominal prices, which K12 calls "Target". On K12's Plan basis they would be about 11 % higher (last row of `landed_by_tariff`).

### 5.6 Contribution per unit at $79, $89 and $99

**Crowdfunding / pre-order channel.** Each backer pays the pledge plus $12 shipping. From that come:
- platform, payment and dropped-pledge fees;
- the pledge manager;
- the landed unit;
- fulfilment;
- a 4 % replacement reserve;
- then marketing (10 % of the pledge for an organic-led campaign).

How to read this table: the inputs behind every contribution and campaign number, with their sources.

| Assumption | Value | Source |
|---|---|---|
| Shipping charged to each backer | $12.00 | K12 8.2 recommendation; not yet decided |
| Fulfilment per order (3PL pick/pack, postage, receiving, storage) | $16.58 | K12 5.1 nominal 3.25 + 10.25 + 0.30 + 0.90 [LOW]; + 2 x $0.75 postage (9 lb dimensional weight on UPS/FedEx against K12's 7 lb) and storage x 1.42 for the 355 x 355 x 160 mm box (lead 12.4 item 16) [unverified] |
| Sea freight per unit at 1k / 5k / 10k | $6.25 / $2.46 / $1.64 | K12 4.2 volume part x 1.42 for the 355 x 355 x 160 mm box (20.2 L against K12's 14.2 L) + fixed fees [LOW] |
| Pilot units shipped by the founder | $12.50 | K12 5.1 $11.00 [MED] + 2 x $0.75 postage for the 355 x 355 x 160 mm box (9 lb dimensional weight) [unverified] |
| Crowdfunding platform + payment + dropped pledges | 9.5 % of pledge and shipping + $0.20 | K12 5.3 (5 % + 3 % + $0.20 + 1.5 %) |
| Pledge manager | 1 % of pledge | K12 5.3 [LOW] |
| Replacement and warranty reserve, crowdfunding | 4 % of units at landed + fulfilment | K12 5.4 [LOW] |
| Marketing, crowdfunding | 10 % organic-led; 27 % ad-driven | K12 5.5 [LOW] |
| Own site: payment fees; returns and warranty reserve; acquisition cost | 2.9 % + $0.30; 6 % of price; $15 or $40 | K12 5.4, 5.5, 8.2 [LOW] |
| Amazon: referral; returns; fulfilment + other; ads | 15 %; 5 %; $9.10 + $2.00; 15 % of price | K12 5.2, 8.2 [LOW]; fulfilment fee + 2 x $0.40 for the 9 lb shipping weight [recalled, LOW] |
| Tooling 'assist' added to customs value | $99,800 over 10,000 units = $9.98 per unit | K12 4.5 [HIGH for the rule] |
| Customs fees | MPF 0.3464 % (min $33, max $650 per entry); HMF 0.125 % | K12 4.5 [MED] |
| Contract-manufacturer minimum run | 1,000 units | glass, cartridge and custom-fan MOQs (K04, K10, K12) |
| Contingency on post-campaign one-time costs | 10 % | K12 7.1 used 7.5 % nominal |
| Unit cost in campaign sizing | held at the 1k value below 1k and at the 10k value above 10k | no extrapolation beyond quotes |

*(table `assumptions`)*

How to read this table: what one backer leaves at each price and volume, before and after marketing.

| Volume (25 % tariff) | $79: before marketing | $79: after 10 % marketing | $89: before marketing | $89: after 10 % marketing | $99: before marketing | $99: after 10 % marketing |
|---|---|---|---|---|---|---|
| 50 (pilot) | -$277.06 | -$284.96 | -$268.11 | -$277.01 | -$259.16 | -$269.06 |
| 300 (pilot, soft tools) | -$98.75 | -$106.65 | -$89.80 | -$98.70 | -$80.85 | -$90.75 |
| 1k | -$16.03 | -$23.93 | -$7.08 | -$15.98 | $1.87 | -$8.03 |
| 5k | $3.87 | -$4.03 | $12.82 | $3.92 | $21.77 | $11.87 |
| 10k | $10.77 | $2.87 | $19.72 | $10.82 | $28.67 | $18.77 |
| 10k after cost-down | $14.88 | $6.98 | $23.83 | $14.93 | $32.78 | $22.88 |

*(table `contrib_crowdfund`; 25 % tariff)*

How to read this table: where one $89 pledge goes, column by column.

| $89 pledge, 25 % | Pledge + $12 shipping | Platform + payment (9.5 % + $0.20) | Pledge manager (1 %) | Landed | Fulfilment | Replacement reserve | Before marketing | Marketing (10 %) | Contribution |
|---|---|---|---|---|---|---|---|---|---|
| 1k | $101.00 | -$9.79 | -$0.89 | -$77.07 | -$16.58 | -$3.75 | -$7.08 | -$8.90 | **-$15.98** |
| 5k | $101.00 | -$9.79 | -$0.89 | -$57.93 | -$16.58 | -$2.98 | $12.82 | -$8.90 | **$3.92** |
| 10k | $101.00 | -$9.79 | -$0.89 | -$51.30 | -$16.58 | -$2.72 | $19.72 | -$8.90 | **$10.82** |

*(table `contrib_detail_89`: where an $89 pledge goes)*

How to read this table: contribution per backer after 10 % marketing, at each duty rate.

| Tariff | $89 @1k | $89 @5k | $89 @10k | $89 @10k CD | $79 @1k | $79 @5k | $79 @10k | $79 @10k CD |
|---|---|---|---|---|---|---|---|---|
| S1 (10 %) | -$5.87 | $12.11 | $18.29 | $21.90 | -$13.82 | $4.16 | $10.34 | $13.95 |
| S2 (25 %) | -$15.98 | $3.92 | $10.82 | $14.93 | -$23.93 | -$4.03 | $2.87 | $6.98 |
| S3 (35 %) | -$22.73 | -$1.55 | $5.84 | $10.28 | -$30.68 | -$9.50 | -$2.11 | $2.33 |
| S4 (55 %) | -$36.21 | -$12.48 | -$4.11 | $0.99 | -$44.16 | -$20.43 | -$12.06 | -$6.96 |

*(table `contrib_tariff_89`: contribution after 10 % marketing, by tariff)*

**Retail channels** (shipping included in the price; K12 formulas). How to read this table: what each sale leaves on your own site (at two customer-acquisition costs) and on Amazon.

| Volume (25 %) | Own site, CAC $15, $79 | Own site, CAC $15, $89 | Own site, CAC $15, $99 | Own site, CAC $40, $79 | Own site, CAC $40, $89 | Own site, CAC $40, $99 | Amazon, $79 | Amazon, $89 | Amazon, $99 |
|---|---|---|---|---|---|---|---|---|---|
| 1k | -$36.98 | -$27.87 | -$18.76 | -$61.98 | -$52.87 | -$43.76 | -$36.82 | -$30.32 | -$23.82 |
| 5k | -$17.85 | -$8.74 | $0.37 | -$42.85 | -$33.74 | -$24.63 | -$17.68 | -$11.18 | -$4.68 |
| 10k | -$11.21 | -$2.10 | $7.01 | -$36.21 | -$27.10 | -$17.99 | -$11.05 | -$4.55 | $1.95 |
| 10k after cost-down | -$7.26 | $1.85 | $10.96 | -$32.26 | -$23.15 | -$14.04 | -$7.10 | -$0.60 | $5.90 |

*(table `contrib_retail`; 25 % tariff, contribution after acquisition cost or ads)*

**Reading.**
- At 1k units, an $89 pledge leaves -$7.08 before marketing and -$15.98 after it.
- At 5k it leaves about $4 per backer toward the one-time costs ($12 at $99, $20 at $109).
- On your own site with paid traffic ($40 per order), every price loses money at every volume.
- On Amazon, $99 earns -4.7 % of price at 5k and 6.0 % at 10k after the cost-down. Both are below the 15 % a healthy Amazon line needs.

### 5.7 Break-even volume including tooling and NRE

The model counts the backers needed so that total contribution repays the one-time costs. Unit cost falls with volume inside the calculation. It is held at the 1k value below 1,000 units (minimum orders) and at the 10k value above 10,000. Three bases are shown:
- tooling + NRE after the campaign ($169k);
- all one-time costs, including the prototypes, the 50-unit pilot, IP and the campaign video ($211k);
- the same with cheaper "bridge" tooling for the first run (section 6.1).

How to read this table: backers needed at each price and duty rate; "> 100,000" means the price never pays back within 100,000 backers.

| Tariff | One-time costs counted | Amount | Units @ $79 | Units @ $89 | Units @ $99 | Units, lead mix (300 @ $79, rest @ $89) | Units @ $99, ad-driven (27 %) |
|---|---|---|---|---|---|---|---|
| S1 (10 %) | tooling+NRE | $169k | 16,325 | 9,475 | 7,200 | 9,575 | 17,950 |
| S1 (10 %) | all one-time incl. pre-campaign | $209k | 20,275 | 11,450 | 8,450 | 11,600 | 22,275 |
| S1 (10 %) | bridge tooling, all one-time | $182k | 17,575 | 9,950 | 7,600 | 10,075 | 19,300 |
| S2 (25 %) | tooling+NRE | $169k | 58,775 | 15,600 | 9,325 | 15,825 | 86,950 |
| S2 (25 %) | all one-time incl. pre-campaign | $211k | 73,350 | 19,475 | 11,225 | 19,675 | > 100,000 |
| S2 (25 %) | bridge tooling, all one-time | $183k | 63,650 | 16,900 | 9,825 | 17,125 | 94,150 |
| S3 (35 %) | tooling+NRE | $169k | > 100,000 | 28,875 | 12,250 | 29,300 | > 100,000 |
| S3 (35 %) | all one-time incl. pre-campaign | $211k | > 100,000 | 36,175 | 15,325 | 36,575 | > 100,000 |
| S3 (35 %) | bridge tooling, all one-time | $183k | > 100,000 | 31,400 | 13,325 | 31,825 | > 100,000 |
| S4 (55 %) | tooling+NRE | $169k | > 100,000 | > 100,000 | 43,950 | > 100,000 | > 100,000 |
| S4 (55 %) | all one-time incl. pre-campaign | $213k | > 100,000 | > 100,000 | 55,450 | > 100,000 | > 100,000 |
| S4 (55 %) | bridge tooling, all one-time | $185k | > 100,000 | > 100,000 | 48,200 | > 100,000 | > 100,000 |

*(table `breakeven`)*

The bridge-tooling rows assume those tools last the run. Bridge tools for glass-filled parts may need replacing beyond about 3k to 5k shots (K12 3.1.1), so above about 5k units these rows are optimistic.

### 5.8 Cost risks and sensitivities

The D3 sensitivities stay: the four tariff scenarios (5.4), K12's Plan premium (`landed_by_tariff`, `levers`), bridge tooling (6.1), and the campaign levers and stresses (7.4). D4 adds these cost risks and one lever:
1. **How the basket cone is perforated** (section 4.2). Nobody has quoted 717 holes in a 38-degree cone; the route moves the basket by more than a dollar either way.
2. **125 °C parts on the fan board** (section 4.3). None is confirmed yet; if the boost and the driver must be automotive-grade parts, the board costs about $1.00 more at 1k.
3. **A light body colour.** The outlet seam is not painted: the graphite colour is moulded in (lead 12.3 item 11). If a light body colour is ever chosen, the dark seam needs the masked spray and its fixtures again.
4. **Softer rib tips.** If the 500-fitting test shows that the glass-filled ribs mark the glass, the tips get a softer insert (lead 12.4 item 10).
5. **The lever: a motor with its driver built in, wound for the cell voltage** (`docs/electronics.md` B9; lead 12.6 item 11). There would be no boost converter, no fan board and no plate. It is recorded, not adopted: the fan maker's request asks for a price, and the case assumes the built-in driver costs what our driver costs.
Small items not tabled: if Rev A finds more than about 1 cm³ of liquid in the dish per cook, the dish gets concentric beads (a die feature) or a retaining mesh (about $0.15 a basket, est.; lead 12.4 item 9); the pilot fan's exhaust rating (section 5.1).

How to read this table: each case changes one thing against the costed baseline and shows the factory price, the landed cost and the contribution at 5k, and the backers needed to pay for delivery at $89, at $99 and on the recommended ladder.

| Case | Line change @1k / @10k | Extra tooling | Ex-works 1k / 5k / 10k | Landed 5k, 25 % | $89 @5k per backer | $99 @5k per backer | Backers to fund delivery @ $89 | Backers @ $99 | Backers, recommended ladder |
|---|---|---|---|---|---|---|---|---|---|
| Baseline as costed (route A, nominal 125 C grades) | - | - | $54.31 / $42.14 / $37.50 | $57.93 | $3.92 | $11.87 | 15,600 | 9,325 | 9,400 |
| Cone perforation B2: perforating die on the flat blank (+$8k tooling) | line 6 -$1.37 / -$1.25 | $8,000 | $52.68 / $40.66 / $36.09 | $56.28 | $5.64 | $13.59 | 14,275 | 9,100 | 9,175 |
| Cone perforation B1: flat-bed laser on the flat blank | line 6 -$1.10 / -$0.98 | - | $53.00 / $40.98 / $36.40 | $56.47 | $5.44 | $13.39 | 13,775 | 8,850 | 8,925 |
| Cone perforation C: cam-pierce die after forming (+$15k tooling) | line 6 -$1.12 / -$1.08 | $15,000 | $52.98 / $40.88 / $36.28 | $56.73 | $5.17 | $13.12 | 15,425 | 9,500 | 9,600 |
| Cone perforation A, slow: plain 5-axis head, 0.2 s a hole | line 6 +$1.25 / +$1.09 | - | $55.80 / $43.45 / $38.73 | $59.57 | $2.22 | $10.17 | 18,300 | 9,900 | 10,000 |
| 125 C fan board, high: a boost with a 125 C ambient rating instead of the TPS61022 (about +$0.70) and a -Q1 driver (about +$0.30) | line 16 +$1.00 / +$0.75 | - | $55.50 / $43.08 / $38.35 | $59.11 | $2.69 | $10.64 | 17,375 | 9,725 | 9,800 |
| Both high (slow laser and the 125 C high case) | line 6 +$1.25 / +$1.09; line 16 +$1.00 / +$0.75 | - | $56.99 / $44.39 / $39.57 | $60.75 | $0.99 | $8.94 | 20,800 | 10,500 | 10,650 |
| Light body colour: the seam spray and its masking fixtures come back (reconcile inputs A.3) | line 10 +$0.15 / +$0.10 | $500 | $54.49 / $42.27 / $37.61 | $58.11 | $3.74 | $11.69 | 15,900 | 9,400 | 9,475 |
| Softer rib tips, if the glass-filled ribs mark the glass (lead 12.4 item 10) | line 8 +$0.08 / +$0.06 | $1,500 | $54.40 / $42.22 / $37.57 | $58.07 | $3.78 | $11.73 | 15,950 | 9,425 | 9,525 |
| Lever, not adopted: motor with an integrated driver wound for the cell voltage (electronics.md B9): no boost, inductor and its capacitors (-$1.11 / -$0.90), no fan board, gap pad or their 125 C uplift (-$0.76 / -$0.52), no plate (-$0.28 / -$0.20), heavier loop conductors (+$0.05 / +$0.04); the driver moves into the motor at the same price; +$2k of motor NRE | line 16 -$1.87 / -$1.42; line 10 -$0.28 / -$0.20; line 17 +$0.05 / +$0.04 | $2,000 | $51.81 / $40.17 / $35.72 | $55.51 | $6.44 | $14.39 | 13,075 | 8,675 | 8,750 |

*(table `cost_risks`; 25 % tariff, organic-led campaign)*

**Reading.**
- If the flat-blank route is accepted, ex-works at 5k falls by about $1.17 (flat-bed laser) to $1.48 (perforating die) and the campaign needed on the recommended ladder falls to about 8,925 to 9,175 backers ($89: 13,775 to 14,275). The stamping-house quote settles it.
- The 125 °C high case adds $0.94 of ex-works at 5k.
- With both risks at their high end, ex-works at 5k rises by $2.24 and the campaign needs 10,650 backers on the recommended ladder (20,800 at $89, 10,500 at $99).
- A light body colour adds $0.13 at 5k; softer rib tips about $0.08.
- The integrated-driver motor would take about $1.98 off ex-works at 5k and bring the recommended ladder down to about 8,750 backers. It is the largest lever in the table, and it is the fan maker's quote that decides whether it exists. At 10k it overlaps the first cost-down step (a motor wound for one cell with no boost, -$0.90, section 4.3): do not add the two.
- None of these changes the verdict of section 9; all are smaller than the tariff (going from 25 % to 35 % duty adds $5.25 a lid landed at 5k).

---

## 6. Tooling and NRE

### 6.1 Hard tooling, by item

How to read this table: one row per tool, with its D3 value, its D4 value and a cheaper bridge option for the first 1k to 3k lids.

| Tool | D3 production tool | First D4 | Final D4 production tool | Final D4 bridge option for the first 1-3k (estimate) | Basis |
|---|---|---|---|---|---|
| Hub + nut (family) | $11,000 | $11,000 | $11,000 | $7,000 | spec |
| Glass gaskets G1, G2 (LSR); check-skirt cavity deleted (lead 9.2) | $3,000 | $3,000 | $3,000 | $1,000 | spec less $1k for the skirt (unverified) |
| Rim (compression; one seat plane, the 10 in fin 7 mm longer, groove and lips for the trim band) | $3,500 | $3,500 | $3,500 | $1,500 | spec (the groove is cavity shape) |
| Glass jig + frit screen (stock bending form) | $2,000 | $2,000 | $2,000 | $800 | spec |
| Stepped basket: draw, restrike and trim-curl-hook dies; rotary laser fixture for the cone; ledge weld fixture | $9,000 | $9,500 | $9,500 | $9,500 | spec $9k (no pierce die: the cone is laser-perforated); first D4 +$0.5k for the restrike die and the laser and ledge fixtures (unverified) |
| Flame-trap sleeve: cone-forming and seam-weld fixture | $1,000 | $1,000 | $1,000 | $1,000 | spec (the rotary weld fixture is the cone's laser fixture) |
| Cartridge cap (nozzle lip, 12 ribs, flared mouth, bayonet ramps) + chimney (three magnet pockets) + comb frame (family) | $7,000 | $8,000 | $8,500 | $8,500 | spec (comb frame replaces D1's second end cap); first D4 +$1k for the larger cap and the rib heights; final +$0.5k to locate three magnets (unverified) |
| 2K seal over-mould (G4, G5; final: a lip at the frame's ledge joint G10 for the spring travel) | $3,000 | $3,000 | $4,000 | $4,000 | spec; final +$1k for a 2K lip on the frame (allowance for the 1.5 mm spring travel, lead 12.4 item 10, 12.6 item 13; unverified; likely low: a 2K cavity for the Ø146 frame may cost $2-3k, inside the +/-30 % band) |
| Honeycomb round die | $2,000 | $2,000 | $2,000 | $2,000 | spec |
| Round-cut, comb-loading and potting fixtures | $2,000 | $2,000 | $2,000 | $2,000 | spec |
| Lower drum (deck, skirt, bellmouth, sharp seam lip on the parting line; Hall pocket, tail groove and slot) | $8,000 | $9,500 | $9,800 | $4,200 | spec $8k (deck); first D4 +$1.5k: a deeper Ø123 part with a textured drum face; final +$0.3k for the small cores (unverified) |
| Drum cap band (seam upper wall, 4 straight struts, hollow service strut, plate insert) | $8,000 | $9,000 | $8,000 | $4,000 | spec $8k (upper shell); a smaller part -$1k; the first D4's 4 lifters (+$2k) removed: struts straight in the pull (lead 12.3 item 10); +$0.5k core pin for the service-strut slot; +$0.5k to locate the aluminium plate insert (unverified) |
| Masking fixtures for a seam spray (removed: no paint, lead 12.3 item 11) | $0 | $500 | $0 | $0 | first D4 only; back if a light body colour is chosen (cost_risks) |
| Head / neck / top cap / floating cap family (PBT) | $11,000 | $11,000 | $11,000 | $5,000 | spec, light guide moved out; CAD snaps the shield into a 0.3 mm groove in the neck bore (a shallow undercut, usually stripped from the core; ask the moulder; no cost assumed). Not costed: the shield's own PPS ring cannot run in this PBT tool; a cavity in the PPS hub + nut tool or a small tool of its own, and dies for the two films, about $0.5-1.5k (est.), inside the +/-30 % band |
| Guard die | $1,500 | $1,500 | $1,500 | $1,500 | spec |
| Fan wheel | $5,000 | $5,000 | $5,000 | $5,000 | spec |
| Motor NRE (ask for a hollow stator stem and the integrated-driver option) | $3,000 | $3,000 | $3,000 | $3,000 | spec |
| End-of-line test fixtures (flow, rpm, leak; board-set power and interlock test through the flexes and the five-trace tail) | $3,000 | $3,500 | $3,500 | $3,500 | spec; first D4 +$0.5k (electronics.md B8 steps 4 and 5; unverified) |
| Light guide, own polished tool (opal PC cannot share a PBT family tool) | $3,000 | $3,000 | $3,000 | $2,500 | added: K12 3.1.2 tool C |
| Rim trim band (5 mm): edgewise roller, weld, flattening and brushing fixtures (lead 8.4) | $2,500 | $2,500 | $2,500 | $2,500 | added: K12 3.3.3 ($1-2.5k), unverified |
| Packaging: pulp tray tool, box and collar dies, plates | $2,500 | $2,500 | $3,000 | $3,000 | added: K12 7.1 nominal; final +$0.5k for the larger, deeper tray and the collar die (unverified) |
| T1-T2 corrections, texture, sample shipping | $3,000 | $3,000 | $3,000 | $3,000 | added: K12 3.1.2 nominal |
| **Total** | **$94,000** | **$99,000** | **$99,800** | **$74,500** | spec items $83,000 at D3 (D1 list $84,000 less the skirt); final D4 range +/-30 %: $69,860 to $129,740 |

*(table `tooling`)*

**What changed against D3 (+$5,800).** The first D4 costing added $5,000; the final reconcile adds $800 more.
- **Stepped basket (+$500):** a restrike die for the cone and the sloped flange, a rotary laser fixture (it also holds the cone for the sleeve's seam welds) and a ledge weld fixture; no pierce die, because the cone is laser-perforated (unverified).
- **Cartridge family tool (+$1,500):** the larger cap with its lip, the 12 ribs that set the nozzle (their height is the critical dimension), the flared mouth and the bayonet ramps (+$1,000, first D4), and the location of three magnets in the chimney rim, whose 0.25 mm pocket walls are a moulding risk (+$500, final; unverified).
- **2K seal over-mould (+$1,000, final):** a second cavity for a small lip at the frame's ledge joint that gives the 1.5 mm spring travel (allowance until it is detailed; lead 12.4 item 10, 12.6 item 13; unverified).
- **Lower drum (+$1,800):** a deeper Ø123 part with a textured face and the sharp seam lip on the parting line (+$1,500), and small cores for the Hall pocket, the tail groove and the tail slot (+$300, final; unverified).
- **Drum cap band (no change against D3; -$1,000 against the first D4):** a smaller part (-$1,000); the struts straight in the mould pull, so no lifters (lead 12.3 item 10: the first D4's +$2,000 is gone); a core pin for the service strut's slot (+$500) and the location of the aluminium plate insert (+$500) (unverified).
- **Seam masking fixtures:** none. The seam is not painted (lead 12.3 item 11); the first D4's $500 is gone.
- **End-of-line fixtures (+$500):** the board-set power and soft-start test and the interlock test through the flexes and the five-trace tail (`docs/electronics.md` B8 steps 4 and 5).
- **Packaging (+$500, final):** a larger, deeper pulp tray tool and the collar die for the 355 × 355 × 160 mm box (section 4.4).

**Against the spec's $84k list (spec D1 4.3).** Less $1k for the deleted check-skirt (lead 9.2); four items added: a separate light-guide tool (a family tool needs one resin and one colour, K12 3.1.1), packaging tools, T1 and T2 corrections with texture and sample shipping, and the rim trim-band tooling (lead 8.4). With the D4 changes the total is $99.8k, about 17 % over the spec's requirement R25 (tooling ≤ $85k) but inside its ±30 % band.

**Bridge option.** For the first 1k to 3k units, cheaper bridge tools would cost about $25k less (K12 3.1.1): shared-base (MUD) inserts for the injection parts, simpler tools for the rim and the LSR gaskets, and a simpler glass jig. The basket dies, the cartridge tools, the fan, the trim band and the fixtures stay as in the spec. This is a manufacturing route, not a design change. Ask the moulders to quote both.

**Payment terms:** usually 50 % at order and 50 % at first-shot approval (K12 3.1.1). Put tool ownership and a transfer clause in the purchase order.

### 6.2 Staged plan: what to print or machine, what to soft-tool, what to hard-tool

How to read this table: for each part, how it is made at up to 50 units, at 300, and from 1,000 up.

| Part | Up to 50 units: print, machine or buy | 300 units: soft tools where they pay | 1k and up: hard tools (spec D1 4.3) |
|---|---|---|---|
| Dome glass | Factory sample lot: about $11 a piece on the deeper form + about $8 courier share; no frit | Short run: about $6.50 a piece + $3 freight; frit from a soft screen | Lid factory, existing high-dome mould; glass jig + frit screen ($2k) |
| Stepped rim | HCR compression moulding from a soft aluminium tool | Same soft tool | Compression tool ($3.5k); ask whether the pilot aluminium tool can run the first 1k |
| Rim trim band | Laser-cut 0.3 mm 304 shim strip, rolled edgewise, spot-welded, hand-brushed | Same, on a rolling fixture | Edgewise ring roller, weld, flattening and brushing fixtures ($2.5k, added) |
| Hub | CNC-machined from PPS stock (food-contact grade to be confirmed) | Soft tool with hand-loaded thread inserts | Hub + nut family steel tool with slides ($11k) |
| Clamp nut + posts | CNC-machined from PPS stock | Soft tool with hand-loaded thread insert | In the hub + nut family tool (unscrewing core) |
| Glass gaskets G1/G2 | Cast in printed moulds (food-safe platinum casting silicone) | Compression plates (soft tool) | LSR tool for G1 and G2 ($3k; no skirt cavity) |
| Stepped basket Ø148 | Spun on a mandrel in 0.4-0.5 mm 304, cone laser-perforated on a rotary fixture, ledge ring welded, electropolished | Same route, on fixtures | Draw, restrike and trim-curl-hook dies; rotary laser fixture for the cone; ledge weld fixture ($9.5k) |
| Flame-trap sleeve (cone) | Cut from woven cloth, rolled to a cone, crimped | Same, on a fixture | Cone-forming and seam-weld fixture ($1k) |
| Cartridge (flat disc, fitted) | OEM sample run (MOQ about 100) | OEM short run with soft-tooled cap, chimney and comb frame | Cap + chimney + comb-frame family with the 12 nozzle ribs and three magnet pockets ($8.5k) + 2K seal over-mould incl. the spring-travel lip at the frame's ledge ($4k) + honeycomb die ($2k) + round-cut, comb-loading and potting fixtures ($2k) |
| Lower drum (deck, skirt, seam lip) | Own print in PPS-CF, annealed | Own print / print farm | Lower-drum tool, sharp seam lip on the parting line, Hall pocket and tail slot cores ($9.8k) |
| Drum cap band (seam, struts, plate) | MJF PA12 dyed, coated (priced by volume) | MJF PA12 dyed, coated | Cap-band tool, straight struts (no lifters), service-strut slot core pin, plate insert location ($8k) |
| Head shell, neck, top cap, shield | MJF PA12 dyed, coated (priced by volume) | MJF PA12 dyed, coated | Head / neck / top-cap family ($11k) |
| Halo light guide + cap | Clear SLA light guide + MJF cap | Same | Own polished light-guide tool ($3k, added to the spec list) |
| Inlet guard + felt | Laser-cut sheet + hand-cut felt | Same | Guard die ($1.5k) |
| Fan (wheel + motor) | Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200) | Same catalog blower at the 200-piece price (P01) | Custom wheel tool ($5k) + motor NRE ($3k) at the fan OEM |
| Cell pack | Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced | Pack house small run | Pack house; pack certification (section 6.4) |
| PCBA (head + fan boards) | JLC-assembled head and fan boards, Western ICs, hand-coated (12 V boost on the fan board for the 7530) | Same boards, 300-off | No tool; end-of-line fixtures incl. the board-set power and interlock test ($3.5k) |
| Flexes, sensors, thermostat, fixings | Catalog parts, JLC flexes, hand-made harness | Same, kitted | No tool |
| Packaging + cable | Short-run kraft box, die-cut corrugated insert | Digital short-run box | Pulp tray tool, collar and box dies, plates ($3k, added) |

*(table `staged_plan`)*

### 6.3 Soft tooling at 50 and 300 units, and whether it pays

The rule: a soft tool pays when (bridge price − soft-tooled price) × quantity exceeds the tool cost (K12 3.2.2).

How to read this table: each soft tool, its cost, and what it saves at that run.

| Run | Soft tool | Cost | Saving at that run (pays?) | Basis | Status |
|---|---|---|---|---|---|
| 50 | Rim compression mould, aluminium, single cavity | $1,500 | - | K12 3.4 / K10 B7 ($1.5-3.5k) | recalled |
| 50 | Glass sample set-up fee (one factory) | $250 | - | K10 B4 / K12 3.5.3 ($150-400) | unverified |
| 50 | OEM cartridge sample set-up fee | $300 | - | estimate | unverified |
| 50 | Printed fixtures: ledge-ring weld jig, nut torque jig, cartridge fit and nozzle-rib gauges | $150 | - | estimate | unverified |
| 50 | Spinning mandrel and rotary laser fixture for the stepped basket (China sheet-metal shop) | $400 | - | K12 3.3.3: mandrel $150-500; fixture estimated | unverified |
| 50 | End-of-line jig: flow against an orifice, current, both NTCs | $500 | - | K12 3.9.3 / 12.3 ($500-1,500) | recalled |
| 300 | Hub + nut soft tools (aluminium / MUD inserts, hand-loaded thread inserts) | $6,000 | $15,210 (yes) | machined $35 + $23 vs soft-tooled $4.00 + $3.30 | unverified |
| 300 | Gasket compression plates (G1, G2) | $1,000 | $1,210 (yes) | cast $2.70 + 10 min labour vs $2.00 | recalled (K12 3.4 $300-1,200 per part) |
| 300 | Cartridge cap, chimney and comb-frame soft tools + cut/pot fixtures at the filter OEM | $3,500 | $4,400 (yes) | OEM sample-style $9.90 vs $5.50; order about 1,000 cartridges (K12 3.6.3) | unverified (K12 3.6.3 $1-6k) |
| 300 | Basket ledge-weld and sleeve fixtures, second set | $500 | $2,100 (yes) | single-piece $18.00 vs fixtured $11.00 | unverified |
| 300 | Glass frit screen + hole jig (looks-like requirement) | $800 | n/a | cosmetic: hides hub and gaskets; not a cost saving | unverified |
| 300 | Packaging digital-print set-up | $300 | n/a | n/a | unverified |
| 300, not bought | Light guide, aluminium injection tool | $2,000 | $2,100 (marginal: $100 net, inside the tool-price range) | SLA $8 vs moulded about $1 | recalled (K12 3.1.1 $1.5-3.5k) |
| 300, not bought | Puck and head plastics, 4 MUD tools | $12,000 | $6,480 (no) | printed set $25.50 vs moulded set about $3.90 with small-run premium | recalled (K12 3.2.2) |
|  | **Soft tooling, 50-unit run** | **$3,100** |  |  |  |
|  | **Added for the 300-unit run** | **$12,100** |  |  |  |

*(table `soft_tooling`)*

### 6.4 Certification and test-lab costs (K11; all estimates)

**What is legally required.** No US law requires a certification mark on this product (K11 0.3). Legally you need:
- truthful, substantiated claims;
- lithium transport compliance;
- the federal battery-charger standard;
- FCC Part 15B;
- CPSC reporting.

**What is needed in practice.** Marketplaces, insurers and retailers expect a safety evaluation. Amazon and retail expect an NRTL listing.

**Budget lines below:**
- "Crowdfunding minimum (US)" is the responsible set for shipping to backers, with a one-off safety test report rather than a listing.
- "Add for Amazon / retail" swaps the report for a US and Canada listing.

How to read this table: each test or report at a low, nominal and high estimate.

| Stage | Item (K11 s10, s11.2; all estimates) | Low | Nominal | High |
|---|---|---|---|---|
| Crowdfunding minimum (US) | EMC pre-scan + FCC Part 15B / ICES-003 test and report | $600 | $2,500 | $3,500 |
| Crowdfunding minimum (US) | Safety test report to UL 507 or IEC 60335-1/-2-31, no listing (Asian site of an international lab) | $2,500 | $5,000 | $10,000 |
| Crowdfunding minimum (US) | NRTL preliminary design review, before tooling | $1,500 | $2,500 | $4,000 |
| Crowdfunding minimum (US) | Pack-level UN 38.3 + IEC 62133-2 (custom pack; zero if the pack house supplies a certified pack) | $0 | $4,000 | $6,500 |
| Crowdfunding minimum (US) | DOE battery-charger test and certification | $0 | $1,200 | $2,500 |
| Crowdfunding minimum (US) | Food-contact tests on production parts (glass, 304, silicone, PPS) | $800 | $1,400 | $2,000 |
| Crowdfunding minimum (US) | Chemical screens: Prop 65 (cable), RoHS on risk parts | $300 | $750 | $1,200 |
| Crowdfunding minimum (US) | Third-party performance and noise tests (needed before any published claim) | $5,000 | $8,000 | $15,000 |
| Crowdfunding minimum (US) | Transit test ISTA 3A | $800 | $1,200 | $2,000 |
|  | **Subtotal** | **$11,500** | **$26,550** | **$46,700** |
| Add for Amazon / retail | NRTL listing US + Canada (replaces the one-off safety report) | $9,500 | $13,000 | $15,000 |
| Add for Amazon / retail | Initial factory inspection + first-year listing upkeep | $3,000 | $4,000 | $6,000 |
| 300-unit direct sale (instead) | EMC pre-scan + FCC Part 15B test and report | $600 | $2,500 | $3,500 |
| 300-unit direct sale (instead) | NRTL preliminary design review | $1,500 | $2,500 | $4,000 |
| 300-unit direct sale (instead) | Pack-level UN 38.3 + IEC 62133-2 (custom pack) | $0 | $4,000 | $6,500 |
| 300-unit direct sale (instead) | DOE battery-charger self-test and certification | $0 | $500 | $2,500 |
| 300-unit direct sale (instead) | Food-contact lab tests, US set | $500 | $1,250 | $2,000 |
| 300-unit direct sale (instead) | Chemical screens | $300 | $750 | $1,200 |
| 300-unit direct sale (instead) | Claim substantiation (in-house + one third-party run) | $300 | $2,000 | $8,000 |
|  | **Subtotal, 300-unit set** | **$3,200** | **$13,500** | **$27,700** |

*(table `certification`)*

**Three notes.**
- The pack-level UN 38.3 and IEC 62133-2 line falls to zero if the pack house supplies an already certified pack (spec 4.1 line 15 asks for exactly that: confirm it in the request for quotes).
- Do not publish any performance number before the third-party tests (lead section 6, K11 section 8).
- Until the Rev A gas test has run, every listing and claim says the lid is simulated for induction, ceramic and electric hobs only (lead 12.1 item 4).

### 6.5 All one-time costs

How to read this table: every one-time cost, split into before and after the campaign, for four routes.

| When | Item | 300-unit soft-tool route | CM route, spec tooling | CM route, bridge tooling | CM route, spec tooling + retail listing |
|---|---|---|---|---|---|
| Before the campaign (founder-funded) | Prototypes: Gate 0 + Rev A + Rev B | $5,614 | $5,614 | $5,614 | $5,614 |
|  | 50-unit pilot incl. soft tools (25 %) | $19,707 | $19,707 | $19,707 | $19,707 |
|  | Company, provisional patent, trademark, pilot insurance | $4,500 | $4,500 | $4,500 | $4,500 |
|  | Campaign video, photos, page, press kit | $12,000 | $12,000 | $12,000 | $12,000 |
| After the campaign | Tooling | $12,100 | $99,800 | $74,500 | $99,800 |
|  | Certification and test lab | $13,500 | $26,550 | $26,550 | $43,550 |
|  | IP, insurance, samples, legal | $6,500 | $27,000 | $27,000 | $27,000 |
|  | Contingency 10 % | $3,210 | $15,335 | $12,805 | $17,035 |
| **Total one-time** |  | **$77,131** | **$210,506** | **$182,676** | **$229,206** |

*(table `one_time_summary`; 25 % tariff for the pilot units)*

**Other NRE in the totals** (K11 11.2 and K12 7.1, all recalled):
- **Before the campaign:**
  - company formation $300;
  - provisional patent, attorney-reviewed, $2,000;
  - trademark $700;
  - pilot insurance $1,200;
  - pilot agreement review $300;
  - campaign video, photography, page and press kit $12,000.
- **After the campaign:**
  - samples and one factory visit $3,500;
  - design patents $2,000;
  - non-provisional patent and freedom-to-operate letter $15,000;
  - liability insurance $5,000;
  - terms, warranty and manual review $1,500.

---

## 7. Funding

### 7.1 Cash needed before the first delivery

**Routes.**
- **300 units:** the soft-tool pilot route.
- **1k and 3k units:** the contract-manufacturer route with hard tools.

**Two totals.**
- "Cash out before the first delivery" is everything paid before a backer receives a unit.
- "Cash to deliver every unit" adds fulfilment and replacements, which are paid as units ship.

How to read this table: cash out at three campaign sizes, against what the campaign brings in at each price (25 % duty).

| Units | 300 | 1,000 | 3,000 |
|---|---|---|---|
| Route | Pilot route, soft tools | Contract manufacturer, hard tools | Contract manufacturer, hard tools |
| Before the campaign (prototypes, pilot, IP, creative) | $42k | $42k | $42k |
| Tooling | $12k | $100k | $100k |
| Certification + other NRE + 10 % contingency | $23k | $69k | $69k |
| Production (ex-works / bench cost x units) | $42k | $54k | $137k |
| Freight, duty, customs fees | $6k | $23k | $53k |
| **Cash out before the first delivery** | **$125k** | **$288k** | **$400k** |
| Fulfilment + replacements (paid as units ship) | $6k | $20k | $59k |
| **Cash to deliver every unit** | **$131k** | **$308k** | **$459k** |
| Per unit delivered | $437 | $308 | $153 |
| Campaign net at $79 (after fees, 10 % marketing) | $22k | $73k | $220k |
| Campaign net at $89 (after fees, 10 % marketing) | $24k | $81k | $244k |
| Campaign net at $99 (after fees, 10 % marketing) | $27k | $89k | $268k |
| Campaign net, lead's ladder (300 @ $79, rest @ $89) | $22k | $79k | $242k |
| Campaign net, recommended ladder (300 @ $89, rest @ $99) | $24k | $87k | $266k |
| Gap at $89 (net minus cash to deliver all) | -$107k | -$226k | -$215k |
| Gap at $99 | -$104k | -$219k | -$191k |

*(table `funding_0.25`; 25 % tariff)*

How to read this table: the same at a 35 % duty.

| Units | 300 | 1,000 | 3,000 |
|---|---|---|---|
| Route | Pilot route, soft tools | Contract manufacturer, hard tools | Contract manufacturer, hard tools |
| Before the campaign (prototypes, pilot, IP, creative) | $43k | $43k | $43k |
| Tooling | $12k | $100k | $100k |
| Certification + other NRE + 10 % contingency | $23k | $69k | $69k |
| Production (ex-works / bench cost x units) | $42k | $54k | $137k |
| Freight, duty, customs fees | $9k | $29k | $70k |
| **Cash out before the first delivery** | **$128k** | **$295k** | **$418k** |
| Fulfilment + replacements (paid as units ship) | $6k | $21k | $60k |
| **Cash to deliver every unit** | **$134k** | **$315k** | **$478k** |
| Per unit delivered | $448 | $315 | $159 |
| Campaign net at $79 (after fees, 10 % marketing) | $22k | $73k | $220k |
| Campaign net at $89 (after fees, 10 % marketing) | $24k | $81k | $244k |
| Campaign net at $99 (after fees, 10 % marketing) | $27k | $89k | $268k |
| Campaign net, lead's ladder (300 @ $79, rest @ $89) | $22k | $79k | $242k |
| Campaign net, recommended ladder (300 @ $89, rest @ $99) | $24k | $87k | $266k |
| Gap at $89 (net minus cash to deliver all) | -$110k | -$234k | -$233k |
| Gap at $99 | -$107k | -$226k | -$210k |

*(table `funding_0.35`; 35 % tariff)*

**Reading.**
- A 300-unit campaign costs about $437 per delivered unit. It cannot be funded at any of these prices. A 300-unit pilot run is still the cheapest way to start (about $77,131 of one-time costs in all, `one_time_summary`), but it needs about $104k of outside money or your own, not pledges.
- At 1,000 backers, net pledges minus the cost of the units and their delivery come to -$16k at $89 and -$8k at $99: a loss before any tool is paid.
- At 3,000 backers they come to -$5k at $89 and $19k at $99.
- Neither comes close to the tooling, certification and legal costs. The gap is $191k to $226k.

### 7.2 Minimum viable crowdfunding campaign at each price

Two tests:
- **"Fund delivery"**: net pledges (after fees and 10 % marketing) pay for every post-campaign cost and every unit delivered. You absorb the money you spent before the campaign.
- **"Repay everything"**: the same, plus the pre-campaign spend.

The minimum run is 1,000 units because of supplier MOQs.

How to read this table: the smallest campaign that passes each test, at each price and duty rate.

| Tariff | Pledge price | Backers to fund delivery | Pledged (excl. shipping) | Backers to repay everything | Pledged (excl. shipping) |
|---|---|---|---|---|---|
| 25 % | $79 | 58,775 | $4,643k | 73,350 | $5,795k |
| 25 % | $89 | 15,600 | $1,388k | 19,475 | $1,733k |
| 25 % | $99 | 9,325 | $923k | 11,225 | $1,111k |
| 25 % | 300 @ $79, rest @ $89 | 15,825 | $1,405k | 19,675 | $1,748k |
| 25 % | 300 @ $89, rest @ $99 | 9,400 | $928k | 11,350 | $1,121k |
| 35 % | $79 | none below 100,000 | - | none below 100,000 | - |
| 35 % | $89 | 28,875 | $2,570k | 36,175 | $3,220k |
| 35 % | $99 | 12,250 | $1,213k | 15,325 | $1,517k |
| 35 % | 300 @ $79, rest @ $89 | 29,300 | $2,605k | 36,575 | $3,252k |
| 35 % | 300 @ $89, rest @ $99 | 12,425 | $1,227k | 15,500 | $1,532k |

*(table `min_viable`)*

### 7.3 Against Oilvent and AirHood

How to read this table: the two comparable campaigns (web-confirmed) and the PanHalo campaign the model needs.

| Campaign | Raised | Backers | Average pledge | Entry price | Outcome |
|---|---|---|---|---|---|
| Oilvent (Kickstarter 2024) | $205,906 | 2,054 | $100.25 | $69 / $75 early bird; $138 claimed MSRP | Fulfilment unverified (R01) |
| AirHood (Kickstarter 2022) | $391,642 | 3,153 | $124.21 | From $99 (wired, with filters) | Shipped (R02) |
| PanHalo, $89, 25 %, fund delivery | $1,388k | 15,600 | $89 | lead D8 launch price | Model |
| PanHalo, lead's ladder, 25 %, fund delivery | $1,405k | 15,825 | $88.81 | 300 @ $79, rest @ $89 | Model |
| PanHalo, recommended ladder, 25 %, fund delivery | $928k | 9,400 | $98.68 | 300 @ $89, rest @ $99 (not yet confirmed by the founder) | Model |

*(table `comparables`; Oilvent and AirHood figures are web-confirmed in R01 and R02. P04 saw an earlier Oilvent snapshot of $181,951.)*

How to read this table: what a campaign of the comparables' size would leave for PanHalo, at 25 %.

| Campaign size | Price | Pledged (excl. shipping) | Contribution after unit, delivery, fees, 10 % marketing | Left after tooling + NRE (fund delivery) | Left after all one-time costs |
|---|---|---|---|---|---|
| Oilvent-size (2,054 backers) | $79 | $162k | -$29k | -$197k | -$239k |
| Oilvent-size (2,054 backers) | $89 | $183k | -$12k | -$181k | -$223k |
| Oilvent-size (2,054 backers) | 300 @ $79, rest @ $89 | $180k | -$15k | -$183k | -$225k |
| Oilvent-size (2,054 backers) | $99 | $203k | $4k | -$165k | -$207k |
| Oilvent-size (2,054 backers) | 300 @ $89, rest @ $99 | $200k | $2k | -$167k | -$209k |
| AirHood-size (3,153 backers) | $79 | $249k | -$28k | -$197k | -$239k |
| AirHood-size (3,153 backers) | $89 | $281k | -$3k | -$172k | -$214k |
| AirHood-size (3,153 backers) | 300 @ $79, rest @ $89 | $278k | -$6k | -$174k | -$216k |
| AirHood-size (3,153 backers) | $99 | $312k | $22k | -$147k | -$189k |
| AirHood-size (3,153 backers) | 300 @ $89, rest @ $99 | $309k | $20k | -$149k | -$191k |

*(table `category_size`: what a campaign of the comparables' size would do for PanHalo, at 25 %)*

**Reading.**
- Both comparables pulled 2,000 to 3,200 backers at an average of $100 to $124 (R01 11.3). At that size, PanHalo at the lead's prices is about $147k to $183k short of paying for delivery, and about $149k to $167k short on the recommended ladder.
- Oilvent raised $206k at $69 to $75 entry prices. R01 (2.3) found no sign of delivery 28 months later. K12 8.5 reads that as the same arithmetic. It is an inference, not a fact.

### 7.4 What would shrink the campaign the product needs

How to read this table: backers needed to fund delivery when one thing changes at a time (unless stated).

| Case (one change at a time unless stated) | Post-campaign one-time costs | Backers @ $89 | Backers, lead's ladder (300 @ $79, rest @ $89) | Backers @ $99 | Backers, recommended ladder (300 @ $89, rest @ $99) |
|---|---|---|---|---|---|
| Base: spec tooling, 25 % tariff, $12 shipping charged, 10 % marketing | $169k | 15,600 | 15,825 | 9,325 | 9,400 |
| + 30 % of backers add a cartridge 3-pack ($24.99) | $169k | 12,425 | 12,625 | 8,475 | 8,550 |
| + bridge tooling for the first run (about -$25k) | $141k | 13,025 | 13,250 | 8,300 | 8,375 |
| + non-provisional patent deferred (-$15k; a legal decision, not advice) | $152k | 14,075 | 14,300 | 8,725 | 8,800 |
| Tariff 10 % (policy change) instead of 25 % | $169k | 9,475 | 9,575 | 7,200 | 7,275 |
| All three cost levers together (add-on, bridge tooling, patent deferred) | $124k | 9,500 | 9,600 | 6,925 | 7,000 |
| All three + 10 % tariff | $124k | 6,850 | 6,925 | 5,250 | 5,325 |
| Stress: K12 Plan premium (+11 % ex-works) | $169k | 31,000 | 31,450 | 12,600 | 12,775 |
| Stress: free shipping (no $12 charged) | $169k | > 100,000 | > 100,000 | 21,325 | 21,650 |
| Stress: ad-driven campaign (27 % marketing) | $169k | > 100,000 | > 100,000 | 86,950 | 87,900 |
| Stress: 35 % tariff | $169k | 28,875 | 29,300 | 12,250 | 12,425 |

*(table `levers`: backers needed to fund delivery, one change at a time unless stated)*

**Reading.**
- No single lever brings the minimum down to the 2,000 to 3,200 backers the category has reached.
- All three cost levers together, plus a 10 % tariff, bring the recommended ladder down to about 5,325 backers ($99: 5,250; $89: 6,850). That is still above AirHood.
- The levers that make it worse are larger than the ones that help:
  - paying for traffic (27 % marketing) puts $89 and the lead's ladder out of reach (more than 100,000 backers) and needs about 88,000 on the recommended ladder;
  - absorbing shipping (free shipping) puts $89 out of reach and more than doubles the backers needed at $99 (21,325).
- The $10 price step of section 9 is the largest single lever the model has: on the recommended ladder the base case needs about 9,400 backers instead of 15,825.

**Said plainly: the campaign pays for the tooling only if it reaches about 15,800 backers on the lead's ladder, or about 9,400 on the recommended one** (organic marketing and a 25 % tariff, `min_viable`). The category's best campaign reached 3,153. Short of that, one of these has to change:
- **a higher price** (section 9: the recommended ladder, about 9,400 backers, is already counted in that second number);
- **outside money** for part of the one-time costs;
- **a pilot run first**: the 300-unit soft-tool route costs about $77,131 in one-time costs instead of about $210,506, but at $89 to $99 it still leaves about $104k to find (`funding_0.25`). It buys time and proof, not profit.

**What this leaves for the lead and you to decide.**
- **Pricing.** K12 10.2 recommended about $99 to $109 on Kickstarter and $129 retail for its leaner design, and $149 retail if the base architecture is kept. V2's materials ($42.31 at 1k) sit above K12's base level ($36.40), not at its lean one. You decide the prices on the lead's recommendation (D8, 12.3 item 14); section 9 shows the lead's ladder and the recommended one (+$10) side by side.
- **Outside money.** Bridge funding (angel money, grants, a university venture fund) could carry part of the one-time costs.
- **Scope.** The one-time scope itself could be cut. That is a design and legal decision.

### 7.5 When the cash leaves (K12 7.3)

- **Before the campaign:** prototypes, the pilot, the provisional patent and the video. That is about $42k of your own money or a grant.
- **Campaign funds:** they arrive about two weeks after the campaign ends.
- **Week 0 after design freeze:** about 50 % of the tooling, plus the glass order and fan samples.
- **Weeks 5 to 8:** tooling balances at first shots.
- **Weeks 9 to 12:** certification tests on corrected parts.
- **Week 12:** 30 % production deposit.
- **Weeks 13 to 17:** the 70 % balance before shipment.
- **Weeks 17 to 23:** freight and duty on arrival.
- **Weeks 24 to 26:** 3PL intake and shipping to backers.

About six months pass from design freeze to the first backer. 85 to 90 % of the cash is spent before anyone receives a unit (K12 7.3). A delivery promise shorter than about nine months after the campaign is not credible.

---

## 8. Consumable economics and the washable-part story

**Prices.** $9.99 each, $24.99 for three (lead D8, 12.3 item 14). **They still hold:** the D4 cartridge costs $3.06 from the OEM at 1k (+$0.11 against the first D4 costing, +$0.23 against D3) and lands at $3.96, so a 3-pack still leaves $3.04 on your own site at the 1k tier (D3 $3.90). A single sold on its own still loses money (below).

**What the cartridge is (CAD V4).** One flat round mini-pleat disc: pleat field Ø138 in a Ø146 comb frame, 10 mm pleats at 2.5 mm pitch, 0.108 m² of F9/E10-low glass media before potting and about 0.10 m² active after the potting band and the combs (lead 12.4 item 6). The frame's lower outer edge sits on a ledge in the basket (G10), so there is no gap round it; 1.5 mm of spring travel keeps the ribs on the glass over its waviness (lead 12.4 item 10, 12.6 item 13; to be detailed). The basket hangs on the cartridge: its rim snaps over the cap-skirt bead G5, and three notches key it to three ribs on the cap skirt, so turning the basket turns the cartridge (lead 12.6 item 13). The pack is potted to an ember-orange cap whose lip at r 76, with 12 small ribs with rounded tips that touch the glass, sets the 2.0 mm air-wash nozzle; the ribs are the only hard stop on the glass, and the bayonet ramp brings them onto it in the last 5 degrees of the turn. The cap's chimney has a flared mouth, holds the Ø66 × 22 mm carbon honeycomb and carries three small magnets (2.0 × 1.0 × 2.0 mm) in its rim, one for each locking position (lead 12.6 item 7). Air flows up through the disc; grease collects on its underside and drips onto the basket's flange and dish.

**Cost basis (table `cartridge_elements`).** No filter OEM has quoted the disc, so the model rebuilds the spec D1 cost elements for it:
- Media: the spec's own media rate per m² times the media pleated. A round disc is cut from a square pleat block, so the corners are waste: about 0.15 m² pleated for the Ø138 field.
- The comb frame holds the pleat spacing (lead 9.2). Priced from K12's frame band.
- One cap with its chimney, now with the nozzle lip, 12 ribs and the flared mouth, at the D3 estimate plus 2.2 g of PP-GF30.
- Potting in a PU or silicone compound rated 140 °C or more; assembly with comb loading, the potting cure and a gauge for the rib height.
- Seals: G4 and G5 as before, plus an allowance for the 1.5 mm spring travel, costed as a small 2K lip at the frame's ledge joint G10 (+$0.05).
- Magnets: three small N42SH blocks instead of one (+$0.06 with placement).
- Honeycomb and pouch are unchanged.
- The OEM's mark-up and the 1k-to-10k ratio are the spec's.

The result is $2.91 of elements and **$3.06 at 1k, $2.17 at 10k** from the OEM. It is a target to quote against, not a quote. The first quote for the disc (RB-13 request) replaces it.

**Life.** About 30 cooks, range 19 to 37, an estimate, or when the ring pulses amber (spec 5.2; lead 12.5 item 9). It is carried from the D3 loading model: the active media area is within a few per cent of D3's.
- It is limited by grease, not by carbon (spec 5.2; P02 found users changing air-fryer odour filters about twice as often as rated because grease clogs them).
- Up-flow lets grease drain off the dirty face, which may help; the spec does not credit it.
- Life is an estimate until test F3 has run 25 standard cooks. The cost per cook and per year below follow the life estimate and move with it.

How to read this table: the cost of each cartridge element at 1k for the spec D1 radial pack, the D3 disc, the first D4 costing and the final D4 disc.

| Cost element at 1k | Spec D1 4.3 (radial pack) | D3 flat disc (Ø132 field) | First D4 | Final D4 flat disc (Ø138 field, CAD V4) | Basis (final D4) | Status |
|---|---|---|---|---|---|---|
| Media: F9/E10-low glass + 2 PET scrims, about 0.15 m2 pleated (0.120 m2 gross in the Ø138 field, 0.108 m2 before potting in CAD V4, about 0.10 m2 active, plus the corners cut off a square pleat block) | $0.30 | $0.36 | $0.39 | $0.39 | spec D1 rate ($2.54/m2: $0.30 for 0.118 m2) x pleated area (D3: 0.14 m2 for the Ø132 field) | rate recalled; area from CAD V4 |
| Honeycomb Ø66 x 22, 200 cpsi (raised 1.75 mm in the chimney; same plug) | $0.65 | $0.65 | $0.65 | $0.65 | spec D1; P02: 100 x 100 x 50 blocks $1-2 at volume, a plug is about 15 % of a block | recalled (web anchor P02) |
| Cap (cone, skirt, nozzle lip at r 76 with 12 ribs with rounded tips, flared chimney mouth) + chimney with bayonet ears and their ramps, PP-GF30, ember orange, 29 g | $0.50 | $0.50 | $0.53 | $0.53 | D3 estimate + 2.2 g at the plastics rate; the rib heights set the 2.0 mm nozzle and the rounded tips and the ramp are tool details: no piece cost | unverified |
| Comb frame Ø146, PP-GF30, 7 g; its lower outer edge seals on the basket ledge | - | $0.20 | $0.20 | $0.20 | K12 3.6.2: PP frame 8-12 g $0.10-0.25 at 5-10k; upper half at 1k (CAD V4 frame 6.9 g against 8.9 g) | unverified (recalled band) |
| Perimeter potting to the cap skirt, PU or silicone rated 140 C or more, about 4 g | $0.15 | $0.20 | $0.20 | $0.20 | K12 3.6.2: PU potting $0.06-0.15; high-temperature grade and dispensing added | unverified |
| Seals G4 (chimney lip), G5 (cap-skirt bead, which the basket's rim also snaps over), 2K LSR; and an allowance for the 1.5 mm spring travel that keeps the 12 ribs on the glass (lead 12.4 item 10, 12.6 item 13; not yet detailed: costed as a small 2K lip at the frame's ledge joint G10) | $0.20 | $0.20 | $0.20 | $0.25 | spec D1 for G4 and G5; +$0.05 for the spring-travel allowance (est.) | recalled (G4, G5); unverified (allowance) |
| Magnets: three N42SH blocks 2.0 x 1.0 x 2.0 mm in the chimney rim, one per locking position (lead 12.6 item 7; CAD V4) | $0.05 | $0.05 | $0.05 | $0.11 | electronics.md B3: $0.02-0.04 each [recalled] + placement; D3 and the first D4 carried one magnet ($0.05) | unverified |
| Assembly + test: load the pleats into the combs, cut round, pot and cure, fit the honeycomb, pressure-drop check, rib-height (nozzle) and frame-edge gauge | $0.35 | $0.45 | $0.50 | $0.50 | spec D1 $0.35 + $0.10 for comb loading and the potting cure (D3) + $0.05 for the nozzle and seal-edge gauge (D4) | unverified |
| Foil pouch (for the Ø152 cap lip) | $0.08 | $0.08 | $0.08 | $0.08 | spec D1 | recalled |
| **Elements, total** | **$2.28** | **$2.69** | **$2.80** | **$2.91** |  |  |
| **OEM selling price at 1k / 10k (BOM line 8)** | $2.40 / $1.70 | $2.83 / $2.00 | $2.95 / $2.09 | **$3.06 / $2.17** | spec D1 mark-up (x1.053) and 1k-to-10k ratio (x0.708) kept | unverified |

*(table `cartridge_elements`: cost at 1k. The spec D1 column is recalled; every D3 and D4 change is unverified. The per-sale table below uses the D4 OEM prices.)*

How to read this table: what each way of selling cartridges leaves per sale, at the 1k and 10k cartridge price.

| Cartridge volume tier (25 %) | Factory price (D4 flat disc, line 8) | Landed each | 3-pack $24.99, own site | Single $9.99 shipped alone | Single $9.99 added to an order | 3-pack on Amazon (10 % ads) | 3-pack add-on in the campaign |
|---|---|---|---|---|---|---|---|
| 1k tier | $3.06 | $3.96 | $3.04 | -$2.46 | $4.64 | $2.66 | $9.19 |
| 10k tier | $2.17 | $2.84 | $6.39 | -$1.34 | $5.76 | $6.01 | $12.54 |

*(table `consumables`: contribution per sale, 25 % tariff. Own site: $3.00 pick and pack, $5.00 postage for a 3-pack, $4.50 for a single. Amazon: 15 % referral, $3.90 small-item fulfilment, 10 % ads. K12 3.6.4, recalled.)*

How to read this table: what a cook costs the user at three cartridge lives (the estimate: 19 / 30 / 37 cooks).

| Cooks per cartridge | Cost per cook, single $9.99 | Cost per cook, 3-pack $24.99 |
|---|---|---|
| 19 | $0.53 | $0.44 |
| 30 | $0.33 | $0.28 |
| 37 | $0.27 | $0.23 |

*(table `per_cook`)*

How to read this table: cartridges a year and their cost in 3-packs, by how often the user cooks.

| Use | 19 cooks per cartridge: cartridges / $ a year (3-packs) | 30 cooks | 37 cooks |
|---|---|---|---|
| 2 cooks a week (104/yr) | 5.5 / $46 | 3.5 / $29 | 2.8 / $23 |
| 3 cooks a week (156/yr) | 8.2 / $68 | 5.2 / $43 | 4.2 / $35 |
| 4 cooks a week (208/yr) | 10.9 / $91 | 6.9 / $58 | 5.6 / $47 |

*(table `per_year`: cartridges a year and the cost in 3-packs)*

**Reading.**
- **Spec target.** The $0.35-per-cook target (R10) holds at the middle life estimate. It fails at the low one.
- **Yearly cost.** R01/R02 put the acceptable yearly spend at $25 to $50. That holds up to about three high-heat cooks a week ($43 a year at the middle estimate). At four a week it is $58 a year, and $91 at the low estimate. Say on the product page what "a cook" is, and price the 3-pack as the normal way to buy.
- **Single cartridges.** A single shipped on its own loses up to about $2.46. Sell singles only as an add-on to another order, or behind a free-shipping threshold.
- **Contribution.** The consumable earns about $3 to $6 per 3-pack and $9 to $13 as a campaign add-on. K12's conclusion holds: it pays for customer service; it does not rescue a hardware price.
- **Cost risk.** The cartridge ($2.91 of elements, $3.06 from the OEM at 1k) still sits at the low end of the reports. K06 A8 puts a pleat-plus-carbon cartridge at $2.5 to $5 at 1k, plus $1 to $3 for a honeycomb. Every extra $1 of cartridge cost removes about $3.76 from each 3-pack's contribution. It also adds about $1.49 to the landed cost of every lid, because one cartridge ships in the box.

**The washable-part story** (spec 1.1, 7.4, 8):
- **Washable.**
  - The dome assembly is glass, rim with trim band, hub, nut and the two glass gaskets. It costs $9.25 at 1k and is permanent.
  - The basket is a stainless stepped part: a solid drum, a solid flange that drains outward, a perforated cone lined with the flame-trap mesh (welded along both edges), and a solid drip dish. With its sleeve it costs $4.73.
  - Both go in the dishwasher. The target is 300 cycles (R21; to be shown in test S4).
- **What the basket does.**
  - Fumes enter only through the perforated cone, below and inboard of the flange. The stainless and the mesh stop grease and flame. Grease from the underside of the filter drips onto the flange and the dish.
  - The flange and the dish shield the cartridge from radiant heat from the pan.
  - This is what lets the cartridge last about as long as the life estimate above, instead of a few cooks. Copy should say that plainly, without efficiency claims for the basket (K11 section 8).
  - The drip claim is narrow (lead 12.4 item 9): while the lid sits on the pan, nothing that has passed the filter or collected in the basket drips into the pan. When the lid is lifted and tilted, what is in the dish can run out through the holes; the instructions say to lift it level or tip it away from the food.
- **Seals.**
  - The two field seals that matter, G4 and G5, are moulded onto the cartridge, so they renew with every cartridge.
  - Gaskets G1 and G2 are spare parts. There is no check-skirt in the baseline (lead 9.2).
  - Spare-part prices are not set yet. Their factory cost at 1k is in `bom_lines` (lines 5 to 7).
- **Never washed:** the cartridge and the puck. The puck is wiped only (IPX4).

---

## 9. Price verdict

How to read this table: what one unit leaves at each price, in each channel, at 25 % duty, after fees, delivery and marketing or acquisition cost.

| Price | Crowdfund @1k | Crowdfund @5k | Crowdfund @10k | Crowdfund @10k CD | Own site CAC $15 @5k | Own site CAC $15 @10k CD | Amazon @5k | Amazon @10k CD |
|---|---|---|---|---|---|---|---|---|
| $49 | -$47.78 | -$27.88 | -$20.98 | -$16.87 | -$45.18 | -$34.59 | -$37.18 | -$26.60 |
| $69 | -$31.88 | -$11.98 | -$5.08 | -$0.97 | -$26.96 | -$16.37 | -$24.18 | -$13.60 |
| $79 | -$23.93 | -$4.03 | $2.87 | $6.98 | -$17.85 | -$7.26 | -$17.68 | -$7.10 |
| $89 | -$15.98 | $3.92 | $10.82 | $14.93 | -$8.74 | $1.85 | -$11.18 | -$0.60 |
| $99 | -$8.03 | $11.87 | $18.77 | $22.88 | $0.37 | $10.96 | -$4.68 | $5.90 |
| $109 | -$0.08 | $19.82 | $26.72 | $30.83 | $9.48 | $20.07 | $1.82 | $12.40 |

*(table `all_tiers`: contribution per unit after fees, fulfilment, reserve and marketing or acquisition cost, 25 % tariff)*

How to read this table: the lowest price that meets each channel's minimum, by duty rate and volume.

| Tariff | Volume | Crowdfunding price leaving $20/backer (10 % mkt) | Own-site price for 20 % margin (CAC $15) | Amazon price for 15 % margin |
|---|---|---|---|---|
| S1 (10 %) | 1k | $122 | $140 | $157 |
| S1 (10 %) | 5k | $99 | $115 | $122 |
| S1 (10 %) | 10k | $91 | $107 | $110 |
| S1 (10 %) | 10k after cost-down | $87 | $102 | $103 |
| S2 (25 %) | 1k | $134 | $153 | $176 |
| S2 (25 %) | 5k | $109 | $126 | $138 |
| S2 (25 %) | 10k | $101 | $117 | $125 |
| S2 (25 %) | 10k after cost-down | $95 | $111 | $117 |
| S3 (35 %) | 1k | $143 | $162 | $189 |
| S3 (35 %) | 5k | $116 | $134 | $149 |
| S3 (35 %) | 10k | $107 | $124 | $134 |
| S3 (35 %) | 10k after cost-down | $101 | $118 | $126 |
| S4 (55 %) | 1k | $160 | $181 | $215 |
| S4 (55 %) | 5k | $130 | $148 | $170 |
| S4 (55 %) | 10k | $119 | $137 | $154 |
| S4 (55 %) | 10k after cost-down | $113 | $130 | $144 |

*(table `price_floors`: the lowest price that meets each channel's minimum. Thresholds: $20 per backer toward fixed costs; 20 % margin on your own site; 15 % on Amazon. They follow K12 8.4.)*

**The two ladders side by side** (lead 12.3 item 14). The lead's ladder is the decision of record (D8); the recommended ladder moves every step up $10, within the founder's allowance, and is **recommended, not yet confirmed by the founder**. How to read this table: the three prices of each ladder, what one backer leaves at each step, the campaign each ladder needs, and what its retail price leaves later.

|  | Lead's ladder (decision record D8) | Recommended ladder (+$10) |
|---|---|---|
| Early bird, capped at about 300 | $79 | $89 |
| Launch (campaign) price | $89 | $99 |
| Retail price, later | $99 | $109 |
| Left per early-bird backer at 1k / 5k / 10k (25 %) | -$23.93 / -$4.03 / $2.87 | -$15.98 / $3.92 / $10.82 |
| Left per launch backer at 1k / 5k / 10k (25 %) | -$15.98 / $3.92 / $10.82 | -$8.03 / $11.87 / $18.77 |
| Backers to fund delivery, 25 % duty | **15,825** | **9,400** |
| Backers to fund delivery, 35 % duty | 29,300 | 12,425 |
| Backers to repay everything (incl. the money spent before the campaign), 25 % | 19,675 | 11,350 |
| Pledged at that size (excl. shipping), 25 % | $1,405k | $928k |
| Against AirHood's 3,153 backers | 5.0 times | 3.0 times |
| Retail price at 10k after the cost-down: own site (CAC $15) / Amazon, per unit | $10.96 / $5.90 | $20.07 / $12.40 |
| Retail price that a 20 % own-site / 15 % Amazon margin needs at 10k after the cost-down (25 %) | $111 / $117 | $111 / $117 |
| Status | Decision of record (D8); the founder decides the prices (lead 12.3 item 14) | Recommended, not yet confirmed by the founder (lead 12.3 item 14) |

*(table `ladders`; 25 % tariff unless stated, organic-led campaign)*

**Verdict, tier by tier.** How to read this table: one row per price on the table today, plus the +$10 option.

| Tier | Verdict | Why |
|---|---|---|
| **$49 VIP** (landing page) | **Remove now.** | It loses $28 per unit at 5k and $21 at 10k even in crowdfunding, the cheapest channel. It never covers its own delivered cost (`all_tiers`). |
| **$69 early bird** (landing page) | **Remove now.** | It loses $12 per unit at 5k and pays nothing toward tooling. Even at 10k after the cost-down it still loses $1 a unit. |
| **$79 retail** (landing page) | **Not viable, in any channel, at any volume modelled.** | On your own site it loses $37 per unit at 1k and $18 at 5k; on Amazon $37 and $18. Even at 10k after the cost-down it still loses about $7 a unit (-9 %) on your own site and on Amazon. 79 USD retail does not carry the landed cost at 1 to 5k units (lead D8). |
| **$79 limited early bird** (lead's ladder, D8) | **A loss at 1k and 5k; keep only as a small capped cost, or drop it.** | Each $79 pledge earns about $8 less than an $89 pledge and loses $24 per unit at 1k and $4 at 5k. 300 of them cost about $2.4k against selling them at $89. |
| **$89 launch** (lead's ladder, D8) | **Not workable as the launch price.** | It loses $16 per backer at 1k and leaves $4 at 5k. Funding delivery needs about 15,600 backers at 25 % (28,875 at 35 %), 4.9 times the category's best campaign. The crowdfunding floor at 5k is $109. It can stay as a capped early bird on the recommended ladder. |
| **$99 retail** (lead's ladder, D8) | **Works only as a crowdfunding or pre-order price, and only with a large campaign. Not a retail price at 25 % duty.** | At 5k it leaves $12 a backer, under the $20 floor ($109 at 5k). Funding delivery needs about 9,300 backers at 25 % (12,250 at 35 %), 3.0 times AirHood. As a retail price it is below every channel's minimum: 20 % margin on your own site needs $126 at 5k and $111 at 10k after the cost-down (35 % duty: $118); Amazon needs $138 and $117. |
| **$109 retail** (recommended ladder, +$10, within the founder's allowance) | **Recommended, not yet confirmed by the founder: retail $109, launch $99, early bird $89 (capped at about 300).** | At 5k it leaves $20 a backer as a pledge price. As retail it misses the own-site 20 % margin even at 10k after the cost-down ($111 needed) and misses Amazon's 15 % ($117 needed), at 25 % duty. With $99 as the launch price and $89 as a capped early bird, funding delivery needs about 9,400 backers (3.0 times AirHood; the lead's ladder: 15,825). |

*(table `verdict`)*

**The +$10 price step.** The founder has said a price about $10 higher is acceptable if quality needs it. How to read this table: contribution per backer at each price and volume, the campaign each price needs, and what the price leaves in the retail channels at 10k after the cost-down.

| Price | Crowdfund @1k | Crowdfund @5k | Crowdfund @10k | Crowdfund @10k CD | Backers to fund delivery, 25 % | Backers to fund delivery, 35 % | Backers to repay everything, 25 % | Own site CAC $15 @10k CD | Amazon @10k CD |
|---|---|---|---|---|---|---|---|---|---|
| $79 | -$23.93 | -$4.03 | $2.87 | $6.98 | 58,775 | > 100,000 | 73,350 | -$7.26 | -$7.10 |
| $89 | -$15.98 | $3.92 | $10.82 | $14.93 | 15,600 | 28,875 | 19,475 | $1.85 | -$0.60 |
| $99 | -$8.03 | $11.87 | $18.77 | $22.88 | 9,325 | 12,250 | 11,225 | $10.96 | $5.90 |
| $109 | -$0.08 | $19.82 | $26.72 | $30.83 | 7,175 | 8,425 | 8,400 | $20.07 | $12.40 |
| 300 @ $89, rest @ $99 | - | - | - | - | 9,400 | 12,425 | 11,350 | - | - |

*(table `price_step`; 25 % tariff unless stated, organic-led campaign)*

- At $109 a backer leaves $19.82 at 5k, against $11.87 at $99 and $3.92 at $89 (first D4: $22.90, $14.95, $7.00).
- The recommended ladder (300 early birds at $89, the rest at $99, retail $109) needs about **9,400** backers to fund delivery (35 %: 12,425), against 15,825 for the lead's ladder.
- It is still about 3.0 times AirHood. The step is necessary, not sufficient.

**What would have to be true for $79 to work.**

How to read this table: the largest landed cost each channel can carry at $79 and at $99.

| Price | Crowdfund, break even per unit (10 % mkt) | Crowdfund, $20/backer (10 % mkt) | Crowdfund, $20/backer (27 % ads) | Own site, CAC $15, 20 % margin | Amazon, 15 % margin |
|---|---|---|---|---|---|
| $79 | $54.06 | $34.83 | $21.91 | $24.29 | $28.40 |
| $99 | $69.35 | $50.12 | $33.93 | $38.51 | $38.40 |

*(table `max_landed`: the largest landed cost each channel can carry)*

How to read this table: the ex-works cost that landed limit implies at 10k units, by duty rate.

| Tariff | Max ex-works: crowdfunding $20/backer | Max ex-works: own site 20 % margin | Max ex-works: Amazon 15 % |
|---|---|---|---|
| S1 (10 %) | $29.06 | $19.53 | $23.25 |
| S2 (25 %) | $24.37 | $15.99 | $19.26 |
| S3 (35 %) | $21.82 | $14.06 | $17.09 |
| S4 (55 %) | $17.72 | $10.96 | $13.60 |

*(table `required_exw_79`: the ex-works cost that landed limit implies at 10k units, by tariff)*

**$79 as a retail price.** All of these at once:
1. **Lower ex-works cost.** The model's best is $34.35, after the 10k cost-down. At 10 % duty it must fall to $20 to $23 (own site / Amazon), another $11 to $15 per unit. At 25 % it must fall to $16 to $19, another $15 to $18. Both are beyond everything in spec D1 4.3.
2. **A tariff at or below 10 %.** That needs a non-China final origin or a Section 301 exclusion; neither is available to a first China-made run.
3. **Volume.** At least 10k units a year; K12 says about 20k for its lean design.
4. **Cheap customers.** Organic acquisition at $15 or less per order.
5. **Shipping.** Shipping charged to the customer, or postage well below $10.

**$79 as a crowdfunding price.** It can carry a landed cost of $34.83 and still leave $20 per backer. With the D4 parts the lid does not get there even at 10k units after the cost-down with a 10 % tariff: it lands at $40.65. At 25 % it lands at $47.35.

**Overall.**
- The lead's ladder ($99 retail, $89 launch, a capped $79) was right to drop $49 and $69, and right that $79 cannot be the retail price.
- With the parts of sections 10 to 12.6 costed, the ladder no longer works as it stands:
  - **$89 does not work as the launch price.** It leaves $3.92 a backer at 5k and needs about 15,600 backers.
  - **$99 is below what every retail channel needs** at 25 % duty, even at 10k after the cost-down (own site $111, Amazon $117). At 10 % duty the own-site floor at 10k after the cost-down is $102.
  - K12 put the MSRP for an architecture at this cost level at $149 ($129 for its leaner design).
- **Recommended for the lead and the founder (decision record D8, 12.3 item 14), not yet confirmed by the founder:** use the founder's +$10 allowance: retail **$109**, launch **$99**, a capped early bird at **$89** (about 300). It is the most effective lever in this model, and the quality the lead chose for the airflow is what it pays for. It does not fund the tooling alone: the campaign still needs about 9,400 backers, so the pilot-first route, outside money or the levers of section 7.4 remain part of the plan.
- **What the final reconcile changed in the verdict.** Nothing in its direction; it is $3.08 a backer worse at every price. One point is new: **$109 as a later shop price no longer clears the own-site 20 % margin** even at 10k after the cost-down ($111 needed; it did at $108 this morning), and it still misses Amazon's 15 % ($117 needed). A retail price for the shop and Amazon is a decision for later, when quotes and the tariff are known; at today's estimates it would need to be about $112 to $117 (the floors are $111.43 on your own site and $116.89 on Amazon; the tables round them to $111 and $117).

---

## 10. What to check next (to replace unverified numbers)

1. **Tariff and classification.** Section 5.4 says what to check.
2. **Quotes**, three per commodity, at 1k / 3k / 5k with tooling (K12 App. B checklist), with the as-built sizes of section 1:
   - glass lid factories (R 172, or a stock 62 to 68 mm-rise form; 3.0 mm only; frit band 20 mm at the hole; no hole ring);
   - filter OEM: the flat disc (Ø138 field in a Ø146 frame on the basket ledge with 1.5 mm of spring travel; the cap with the r 76 nozzle lip, 12 ribs with rounded tips, flared mouth and three key ribs on its skirt; three magnets). It replaces the $3.06 build-up in section 8;
   - fan OEM (custom 80 mm wheel and motor, rated 120 °C continuous, at the duty points of section 1; leads up a hollow stator stem; the integrated-driver option priced for comparison);
   - stamping house: the stepped basket with **both hole routes** (section 4.2; a pierce die as a third option), holes from the food side inward, the ledge weld and the cone sleeve seam-welded along both edges, finished bead-blast, weld, electropolish, passivate; the 0.3 × 5 mm trim ring;
   - silicone moulder (rim r 124 to 166 on one seat plane with the groove and lips for the trim band, compression and LSR injection; LSR glass gaskets 1.5 to 2 mm);
   - injection moulder (PPS hub and nut; PBT-GF30 lower drum with the sharp seam lip and the Hall pocket; PBT-GF20 cap band with straight struts, the hollow service strut, the graphite colour moulded in with a matte seam texture and the aluminium plate insert-moulded; production and bridge tools);
   - pack house (30Q-class pack with a protection circuit of 5 A or more, a 72 to 77 °C cut-off and a keyed connector rated 3 A or more; already certified or not);
   - a board-house quote for the real head board, fan board, main flex and five-trace tail (24- to 32-pin MCU, battery-rail switch with soft start, fold-back FET, 12 white + 6 amber + 3 red LEDs; fan-board parts rated 125 °C);
   - print and pack vendor (the 355 × 355 × 160 mm box, pulp tray, collar, master carton; drop-tested).
3. **Datasheets for the 125 °C fan board** (`docs/electronics.md` Issue 35): the TPS61022's path to the plate (25 K/W target), a micropower Hall switch rated 125 °C with an operate point of 4 mT or less, X7S/X8R capacitors, the driver's ambient rating. They decide the cost risk of section 5.8.
4. **Prototype prices and parts not captured by P01 to P04:**
   - the Delta BFB1012VH-AF00 (listing seen, price not);
   - a donor mini-pleat panel with 10 mm pleats (9.5 to 10.5 mm; none found; section 3.1 says what to look for);
   - a neutral-cure high-temperature potting silicone, and a food-grade neutral-cure sealant (G0-13);
   - a smaller outrunner than the 2212 that P01 found, if the 2212 does not fit the puck;
   - Samsung 30Q, and whether a protected 30Q is sold;
   - Pololu U3V70F5; ATH10K1R25; Bourns SC72AAA;
   - a USD listing of CBM-7530BF-150-493-22;
   - a 1S protection board with a 5 to 6 A trip;
   - KSD-class normally-closed thermostats at 150, 170 and 190 °C for the Rev A guard (RA-63), and strip-type thermostats at 140, 150 and 160 °C for the Rev B plate (RB-10);
   - 40-mesh cloth with 0.0065 in or 0.18 mm wire (RA-31);
   - F9/E10 glass media samples;
   - food-contact-grade PPS rod for the machined pilot hub and nut;
   - SendCutSend's price for the 701-hole cone sector (RA-53);
   - aluminised polyimide film, the gaussmeter, the line laser and goggles, the sampling pump, the guard box sheet (RA-57 to RA-62, RB-31);
   - a machining bureau's price for the two seam-lip inserts (RB-32).
5. **Fulfilment.**
   - Two 3PL price sheets for the 355 × 355 × 160 mm box (about 1.6 kg) with lithium handling, by USPS Ground Advantage and by UPS/FedEx.
   - USPS Ground Advantage rates for a 4 lb parcel under 1 cubic foot.
   - The UPS/FedEx dimension-rounding rule (K12 13): 9 or 10 lb billing weight.
   - A sea-freight forwarder's quote for 1,000 and 5,000 lids at about 3,000 lids per 40-ft container.
6. **Crowdfunding and pledge-manager fees**, on their current fee pages.
7. **Certification.**
   - Quotes from two labs, at their Asian sites, for FCC plus a UL 507 / IEC 60335-2-31 safety report.
   - An NRTL preliminary design review before tooling.
8. **Insurance.** A broker quote. Read it for lithium exclusions.
9. **Measured performance.**
   - Cartridge life (F3).
   - Noise at Medium (4.0 L/s, lead 12.4 item 1; A5). Medium moves toward 3.6 L/s only on measured data (section 3.2). The printed wheel on the hobby ESC whines (P01), so its noise reading is not the wheel's.
   - What collects in the drip dish per cook (Rev A; lead 12.4 item 9): above about 1 cm³ the dish gets beads or a retaining mesh before the tool is cut.
   - Typical cooks per week from pilot users: it sets the yearly cartridge cost.
10. **Weigh-in.** Weighing the first Rev B unit and the pilot lids sets the real mass: CAD's 1,094.7 g plus the thicker gaskets and the trim detail (about 1,100 to 1,108 g expected, a few grams over the 1,100 g target; lead 12.6 item 9).

---

## 11. Issues found in the spec

These are listed, not silently changed. Where the model departs from the spec, it says so above. The spec has no cost roll-up of its own (lead 9.1); items about spec 4.3 refer to D1 and D2.

**Open, new with D4**
1. **The lid misses its mass target by a few grams.** CAD V4 now reads 1,094.7 g (18:02) with the fan electronics, the thermostat and the basket's hem drawn and the basket corrected to 71.1 g (every earlier basket mass was 7 to 8 g low). With the thicker gaskets and the trim detail the lid as built is estimated at 1,100 to 1,108 g against the 1,100 g target; the 1,120 g limit holds (lead 12.6 item 9, final). No mass may be added. The lead's order for taking mass out in the tooling phase: core out the silicone rim (15 g or more, est.), the all-silicone rim (10 g), a 1.0 mm plate (under 2 g). Section 4.3 gives the cost effect of each; the totals take no credit for them.
2. **The spring travel that keeps the ribs on the glass is not detailed yet.** Lead 12.4 item 10 asks for 1.5 mm of travel for glass waviness; lead 12.6 item 13 lists it, with the bayonet ramp and the end-of-turn detent, as detail design for the tooling phase. The spec's seal schedule (7.4) lists G10 as a contact face (PP-GF30 frame on the 304 ledge) that must take the travel, and spec 7.3 lists the spring travel as a tracked open item; a plain contact face cannot give it. Until it is detailed, the cost carries an allowance for a small 2K lip at the frame's ledge joint (+$0.05 a cartridge, +$1,000 of tooling).
3. **Thin walls at two new features** (CAD hub study): the service strut's slot leaves 0.25 mm side walls in PBT-GF20, and the three magnet pockets in the chimney rim leave 0.25 mm walls in PP-GF30. Moulders may ask for 0.4 mm walls (a 2.8 mm strut) and for insert-moulded magnets or a lug. The tooling carries a core pin and magnet location; a wider strut slightly reduces the seam's open area (CAD: 13.43 cm² with the 2.5 mm strut).
4. **The basket's holes are the most expensive feature in the lid.** K12 advised against a field of small round holes in a formed wall; the lead chose it for the airflow. The stamping-house quotes for the routes of section 4.2 settle the price.
5. **The prototype basket cone is 0.76 mm, not 0.35 mm** (SendCutSend's thinnest 304, P04). Its 1.5 mm holes are about half as long as they are wide, about twice as long as production's; the build plan's handbook estimate puts their loss within about 1 Pa of production at Medium. The mesh is the larger difference (RA-31, item 15).
6. **Pilot units with the 7530 need the taller cap.** Lead 9.7 makes the +14 mm cap the Rev B fallback; the 50- and 300-unit pilots carry the 7530 too, so they stand about 14 mm taller than the 60 mm target, and with Medium at 4.0 L/s they run it flat out at Medium and High (it gives about 3.7 L/s hot). The spec now says so (spec Issue 18: no published number from pilot units).
7. **No donor mini-pleat panel has been found** (spec Issue 22). G0-22 (10 mm pleats, 9.5 to 10.5 mm) is unverified until the founder measures one.
8. **The prototype basket's sealant (closed in this reconcile).** `docs/build_and_test_plan.md` section 3.3 now bonds every basket joint with the food-grade neutral-cure silicone (G0-13), as the reconcile inputs (C.7) asked; no acetoxy silicone is left in the lists or the plan.
9. **$109 as a later shop price misses the own-site margin.** On the final costs a 20 % margin on your own site needs $111 at 10k after the cost-down, and Amazon's 15 % needs $117 (section 9). The recommended ladder (lead 12.3 item 14) is unaffected as a campaign ladder; the retail price is for the lead and the founder to set later.

**Still open from the earlier revisions**
10. **The MCU cost-down conflicts with lead 9.6** (spec D1 4.3; it was spec Issue 11 in D3, and the D4 spec, which has no cost roll-up of its own, names the 24- to 32-pin part in 5.3.1). Spec D1 4.3 saves $0.85 with a CH32V003-class MCU, which comes in 20 pins or fewer [recalled]. This model uses a 24- to 32-pin part and saves $0.60 [unverified].
11. **"Plan basis" is mislabelled (D1, D2).** Spec section 0 and 4.3 called the $46 (1k) and $32 (10k) ex-works figures "Plan basis". The formula in `v2_mass_cost.py` is K12's Target formula applied to nominal prices. K12 puts Plan about 11 % above Target: about $52 and $35. This document's figures are on the same Target basis; budgets should use the Plan figures (last row of `landed_by_tariff`).
12. **The spec's low tariff case cannot happen for a China-made first run.** Spec D1 4.3 showed "Landed, sea, HTS 8414.60, 10 % tariff: $56 / $36". The K12 audit says 10 % is not reachable while Section 301 List 3 (25 %, recalled) applies. This model gets $47.35 after the cost-down at 25 %.
13. **The tooling assist does not match the spec's own tooling.** `v2_mass_cost.py` adds $4.00 per unit at 1k and $0.80 at 10k. This model's tooling spread over 10k units is $9.98. Effect: $0.60 to $5.05 per unit landed across the tariff scenarios.
14. **The tooling list is incomplete in the spec.** The spec D1 list omits a separate light-guide tool, packaging tools, T1-T2 corrections and texture, and the trim-band tooling. With them and the D4 changes the total is $99.8k, over R25 (≤ $85k).
15. **The flame-trap cloth found does not match the spec.** Spec 3.2 specifies 40-mesh 304 with 0.18 mm wire (0.455 mm aperture, about 51 % open). The only web-confirmed cloth (Alcobra, P04) is 0.010 in wire, about 0.38 mm aperture and 36 % open, about 8 Pa more on the cold rig. RA-31 now asks for the 0.0065 in grade (about 1 Pa less than production, est.); state the cloth used wherever the cone's pressure is reported (lead 12.5 item 13).
16. **The cost-down hides a labour cut (D1; D2 issue 21).** Spec 4.3 reaches $28.2 at 10k only with labour cut from $2.20 to $2.00 in the script. D1's table does not show that step.
17. **The cartridge cost is still at the optimistic end.** The D4 build-up gives $2.91 of elements and $3.06 from the OEM at 1k (section 8). K06 A8 gives $2.5 to $5 at 1k for a pleat-plus-carbon cartridge, plus $1 to $3 for honeycomb. Treat it as a target to quote against.
18. **Pilot units cannot meet the performance targets.** The 50- and 300-unit pilots carry the catalog 7530 blower. It reaches neither Medium (4.0 L/s) nor High (6.0 L/s) hot and runs flat out at both (53.5 dBA catalog rating, P01). It is rated 70 °C but breathes 72 to 80 °C of exhaust at Medium and Low over a 230 °C pan (1-D model; spec Issue 18), so pilot fans will wear out early. No published number should come from pilot units.
19. **The thermostat rating and place in the spec (closed at D4).** Spec 4.1 and 5.3.1 now name the production fire thermostat as lead 12.6 item 8 rules it: an NC strip bimetal thermostat, 150 ± 5 °C, auto-reset, on the fan board against the plate, a slow backup that must open within 3 minutes of a sustained 250 °C exhaust (test S3); the firmware's fire stop is the only fast cut. BOM line 17 prices that part. Only the Rev A prototype keeps a 170 °C KSD-class part on its inlet guard (RA-63).

**Closed in D4**
20. Lead sections 10 to 12.3 are costed (they were item 0 of D3's list): the basket, sleeve, cartridge, drum parts, electronics, flex, rim and trim, with CAD V4 masses.
21. The upper-shell mass (D3 item 6): CAD V4's cap band is 28 g of PBT plus the 5 g plate, not 41 g.
22. The load-switch wording (`docs/_d4_notes_electronics.md` items 36a, 36b): BOM line 16 and RB-04 name the battery-rail switch in the head, the fold-back resistor and FET, the fan board and the flexes.
23. Lead 12.4 to 12.6 and electronics revision 4 are costed (the final reconcile): the fan board at the foot of the neck with its plate, shield and bright head underside; the five-trace tail and three magnets; the sleeve welds; the inlaid trim band; the 3.0 mm glass rule; the box.
24. The leaning struts (first D4 item 2): CAD draws them straight in the mould pull (lead 12.3 item 10); the lifters are out of the tooling.
25. The matte-black seam: the body colour is moulded in with a matte texture, no paint (lead 12.3 item 11); the spray and the masking fixtures are out.
26. The three stale CAD labels (first D4 item 3: struts, honeycomb, frit band): `mass_table.json` now reads 4 struts, 66 × 22 and 20 mm (lead 12.3 item 16).
27. The values that waited for the 1-D model (the V1 and 7530 reach, the Medium set-point, the exhaust temperature, the cartridge life): taken from `analysis/model/results/v2_fix.md` and lead 12.4, 12.5 item 9; no pending marks remain.
28. The fan electronics, the fire thermostat and the basket hold in CAD: CAD V4 now carries the fan board, its plate, the shield, the flexes, the strip thermostat on the fan board, the wider ledge ring (r 71.0 to 73.65), the mesh band and the basket's inward hem with three notches on three cap-skirt ribs; `mass_table.json` read 1,094.7 g at 18:02, and that mass is costed. Still tracked by CAD and lead 12.6 item 13: the rib ramp, the end-of-turn detent and the 1.5 mm spring travel (item 2).

---

## Appendix: model formulas

**Contract-manufacturer route (1k, 5k, 10k).**
- Ex-works = (M × (1 + s) + L) × (1 + o) + i.
  - M is materials: for each D4 line, the spec D1 4.1 price plus the lead section 3, 8, 9, 10-to-12.3 and 12.4-to-12.6 changes (`bom_changes`); 5k is interpolated per line (power law between 1k and 10k).
  - s, L, o, i are scrap, labour, overhead and inspection (section 5.1).
- Customs value = 1.01 × ex-works + assist ($9.98).
- Duty = rate × customs value.
- MPF = 0.3464 % of value per entry, clamped to $33 to $650, with one entry per 5,000 units.
- HMF = 0.125 %.
- Landed = ex-works + sea freight (`assumptions`) + duty + MPF + HMF.

**Pilot route (50, 300).**
- M is the sum of the D4 lines' 50- or 300-unit route prices (`pilot_lines`).
- Bench cost = M × (1 + s) + minutes × $20/h.
- Landed = bench cost + inbound courier (6 % / 4 % of China-bought value, glass excluded because its price includes courier) + rate × China-bought value.

**Crowdfunding contribution.**
- (P + 12) − [9.5 % × (P + 12) + 0.20] − 1 % × P − F − 4 % × (L + F) − L − m × P.
- F = fulfilment (`assumptions`).
- m = 10 % or 27 % marketing.

**Own site.**
- P − (2.9 % × P + 0.30) − 6 % × P − F − L − CAC.

**Amazon.**
- P × (1 − 15 % − 5 %) − 9.10 − 2.00 − L − 15 % × P (9.10 is the fulfilment fee for the 9 lb box, section 4.4).

**Break-even.**
- The smallest N (from 1,000, step 25) at which N × contribution(N) ≥ one-time costs.
- Unit cost is interpolated between 1k, 5k and 10k, and held at the 10k value above 10k.
- Where the pre-campaign spend is counted, its 50-unit pilot is costed at the same tariff as the scenario.

**Minimum viable campaign.**
- The smallest N at which net pledges (after fees and marketing) cover N × (landed + fulfilment + replacements) plus the post-campaign one-time costs.
- For "repay everything", the pre-campaign spend is added as well.

**Cartridge (D4 flat disc).**
- Media = spec D1 rate ($0.30 / 0.118 m²) × pleated area; pleated area = gross field area ÷ (π / 4), because the round disc is cut from a square pleat block; the Ø138 field's gross area is D3's 0.110 m² × (138 / 132)².
- OEM price at 1k = sum of elements × (2.40 / 2.28), the spec D1 mark-up; at 10k = price at 1k × (1.70 / 2.40).

**Stepped basket (D4).**
- Line price = (sum of the process steps in `basket_elements`) × 1.25, the supplier margin of K12 3.3.2.
- Laser step = (717 holes × seconds per hole + 15 s loading) × K12's rotary-laser rate ($0.45 per 35 s) × 1.08 at 1k or 0.95 at 10k.
- Sleeve seam welds = (314 mm at 40 mm/s + 258 mm at 20 mm/s + 10 s loading) × the same rate and factors.

**Mass-driven changes.**
- Silicone rim: D1 price × (CAD mass / D1 mass − 1).
- Moulded plastic parts: (CAD mass − D1 mass) × $0.0133 per gram at 1k, $0.010 at 10k [unverified]. The s8 and s9 rows use the CAD v3 masses; the s10 rows add the step from CAD v3 to CAD V4 as the first D4 costing read it (1,079.3 g). The parts of the fan-board layout (plate, fan board, shield, film, flex, gap pad) are not priced by weight: each has its own s12 row. The one s12 weight row is the PBT the plate displaces in the cap band (28.1 g against 30.9 g). The other final CAD mass changes (the wider ledge ring, the mesh band, the neck parts) are under a cent each and are left in the line prices.

**Box, freight and parcels (section 4.4).**
- Sea freight = K12's volume part at 1k / 5k / 10k ($4.00 / $1.60 / $1.07 for its 14.2 L box) × (box volume ÷ 14.2 L) + K12's fixed fees ($0.55 / $0.18 / $0.12).
- Fulfilment per parcel = $13.50 (3PL and postage, K12 nominal) + $0.75 × billing pounds above K12's 7 lb + $0.30 receiving + $0.90 × (box volume ÷ 14.2 L) storage.
- UPS / FedEx billing weight = box volume in cubic inches ÷ 139, rounded up to the next pound; USPS Ground Advantage bills actual weight under 1 cubic foot.
- Units per 40-ft high-cube container = 68 m³ × K12's packing efficiency (0.89) ÷ box volume.
- Amazon fulfilment fee = $8.30 + $0.40 × shipping pounds above 7 lb (recalled, LOW).

**Cost risks.** Each case adds its line changes (and any extra tooling) to the baseline, then re-runs the unit cost and the minimum campaign.

---

## Appendix: Changes from D3 to D4

What D4 changed in this document and the model (the running text above states the current design only). D4 was costed in two stages on 23 November 2026; the first stage is kept in `docs/archive/*_D4_stage1.*`.

**Stage 1: the first D4 costing (lead sections 10 to 12.3, CAD V4).**
- **Costed lead sections 10 to 12.3 and CAD V4.** New change rows (s10) in `bom_changes`; the stepped basket built up step by step (`basket_elements`) with its perforation routes (`basket_routes`); a D4 column in `cartridge_elements`; the head board and a second board for the fan's power stage, then placed on the outer deck in the drum, with the 125 °C grades, soft start and fold-back, and the 2.6 A flex (`electronics_d4`); the lower drum and the cap band by CAD V4 mass, with a matte-black seam by masked spray; the rim by weight and the 5 mm trim band. Part by part in `d4_parts`.
- **Totals.** Materials $41.03 / $29.95 at 1k / 10k (D3 $38.07 / $27.50); ex-works $52.79 / $40.88 / $36.34 (D3 $49.26 / $37.90 / $33.58); landed at 25 % $74.16 / $55.94 / $49.56 (D3 $69.60 / $52.08 / $45.97); tooling $99,000 (D3 $94,000); all one-time costs $209,143 (D3 $202,204); backers to fund delivery 12,325 at $89 and 8,400 at $99 (D3 9,575 and 7,225), 12,500 on the lead's ladder and 8,475 on the ladder moved up $10.
- **Masses** from CAD V4: lid 1,079 g (D3 1,098 g); all-silicone rim 1,069 g; target 1,100 g and limit 1,120 g (lead 10.6).
- **Tooling** got D3 and D4 columns: basket +$500, cartridge cap +$1,000, lower drum +$1,500, cap band +$1,000 (with strut lifters), seam masking +$500, end-of-line fixtures +$500.
- **Prototype lists.** Removed: RA-30 and RB-12 (the D3 basket with a flat tray and a band no longer exists). Added: RA-47 S1 heater, RA-48 NTC test plugs, RA-49 second logger, RA-50 fog machine, RA-51 seam inserts, RA-52 spare cap with a 1.5 mm nozzle, RA-53 stepped basket blanks, RA-54 gas hob, RA-55 CO alarm, RB-26 hole-ring drill and tape, RB-27 boards and flexes for the fan's power stage, RB-28 second thermocouple set, RB-29 dummy cells for the Rev B heads, RB-30 stepped basket second iteration. Total $5,168 (D3 $4,623).
- **Price verdict** rewritten: $89 no longer works as the launch price; the model recommended the ladder moved up $10, since adopted as the recommendation by lead 12.3 item 14.
- **Pending values.** The quantities that waited for the 1-D model (the Medium set-point, the exhaust temperature, the reach of the V1 blower and the 7530, the cartridge life) kept their D3 values with a pending mark in stage 1.
- **Electronics notes applied** (`docs/_d4_notes_electronics.md`, revision 3 blocks): item 36 (the test-plug resistors and the S1 heater, RA-47 and RA-48), 36a (line 16 names the battery-rail switch in the head and the fold-back resistor and FET), 36b (RB-04).

**Stage 2: the final reconcile (lead 12.4 to 12.6, electronics revision 4, `docs/_d4_pending/cost_reconcile_inputs.md`).** Every item of the inputs file, and what was done:
- **A.1 Fan electronics layout (lead 12.6):** the fan board at the foot of the neck on an insert-moulded aluminium plate (+$0.28, line 10; +$500 tool), the gap pad (+$0.06, line 16), the neck shield and the bright head underside (+$0.14, line 11), the five-trace tail with its potting and the exhaust-sensor joins (+$0.12, line 17), the PBT the plate displaces (-$0.04, line 10), three magnets (cartridge, +$0.06). The fire thermostat sits on the fan board against the plate, in series with the fan supply, and the tail keeps five signal traces: decision record 12.6 item 8 as revised at 18:00 and confirmed at 18:15, which the inputs' final correction (18:15) also states; it replaces the earlier reading (a thermostat on the inlet guard with a seven-trace tail); no price change. "Fan board" replaces the old board name everywhere; electronics revision 4 is the source.
- **A.2 Struts:** straight in the mould pull; the lifters are out of the tooling (-$2,000 against the first D4); one core pin for the service strut's slot (+$500).
- **A.3 Seam finish:** no paint; the spray (-$0.15) and its masking fixtures (-$500) are removed; a light body colour is listed as a risk (section 5.8).
- **A.4 Basket perforation:** both routes asked for, with the limits; the costed baseline stays "holes cut after forming", now from the food side inward; the mesh sleeve is seam-welded continuously along both edges, the lower seam a solid band (+$0.31, line 7).
- **A.5 Cartridge:** about 0.10 m² active (0.108 before potting); the ribs as the only hard stop with rounded tips and the bayonet ramp (tool details); life "about 30 cooks, estimate" without a pending mark; and an allowance for the 1.5 mm spring travel the ruling requires (+$0.05 a cartridge, +$1,000 tool; section 11 item 2); the basket's snap-and-key hold (lead 12.6 item 13) at no price change.
- **A.6 Rim and trim:** platinum-cured silicone, compression moulded as costed, both processes asked for; the trim band inlaid in a groove under silicone lips (+$0.05, line 2a).
- **A.7 Glass:** 3.0 mm only; RB-14 and the requests corrected (3.2 mm would be about 1,136 to 1,144 g as built, over the limit; the inputs' 1,126 to 1,133 g came before CAD corrected the basket mass).
- **A.8 Packaging:** the box re-sized to 355 × 355 × 160 mm with a pulp tray and a head collar (+$0.40, line 18; +$500 tool); sea freight, storage, units per carton, pallet and container, parcel billing weight with dimensional weight, fulfilment (+$0.97 a parcel) and the Amazon fee re-costed (section 4.4, table `box`).
- **A.9 Fan:** the request carries the 1-D model's duty points; the fan line's cost holds (section 4.1); the integrated-driver motor of `docs/electronics.md` B9 is a lever in `cost_risks`, not adopted.
- **A.10 Mass:** `mass_table.json` read **1,094.7 g** when this reconcile last ran (18:02; it read 1,087.3 g at 17:38, before CAD drew the thermostat and the basket's hem and corrected the basket from 63.4 to 71.1 g). That mass is costed (lid 1,095 g; all-silicone rim 1,085 g); the lid as built is estimated at 1,100 to 1,108 g with the thicker gaskets and the trim detail, a few grams over the target (lead 12.6 item 9, final; section 11 item 1). The line masses follow CAD; the first D4's change rows keep the masses they were priced on. No price moves: the basket's coil allowance already covered 71 g.
- **A.11 Prices:** both ladders side by side (table `ladders`), the higher one "recommended, not yet confirmed by the founder"; every contribution and backer count recomputed.
- **B (electronics revision 4):** the R4-B items of `docs/_d4_notes_electronics.md` applied (the board names and positions in the text, line 16 and 17 parts, RB-04, RB-27 with the Hall switch on its own line RB-11, three magnets, the S1 additions RF, SH, UF as RA-56 to RA-58 with a second bench supply RA-59, `docs/electronics.md` revision 4 cited); the later additions to electronics revision 4 too: the cell step-up capped at Medium (S1 text), S5 run in Rev A in any case, the drum-top and under-rim thermocouples TD and TU on both Rev B units (logger channel notes; R4-E E40); and the fire thermostat as lead 12.6 item 8 finally placed it (R4-E E41 to E44): production on the fan board against the plate (line 17 text, no price change), Rev A's guard thermostats RA-63 (one each at 150, 170, 190 °C; `docs/electronics.md` A3 lists them, the earlier cost lists had missed them), Rev B's plate thermostats RB-10 (five at 150 °C, two each at 140 and 160 °C), and the guard and plate thermocouples TG and TPL (RA-37 +1; RB-28 from 10 to 14: six positions on unit 1, TD and TU on both units, one TPL per unit and two spares). The R4 blocks were read again before finishing.
- **C.1 RA-53:** the hole statement corrected (half as long as wide; within about 1 Pa of production, the build plan's estimate); the flats now match the plan's hand build (B1 to B6, 701 open holes); no price change.
- **C.2 RA-52:** the lip crest 0.5 mm higher and the ribs 0.5 mm shorter.
- **C.3 G0-22:** 10 mm pleats (9.5 to 10.5 mm) only.
- **C.4 RA-31:** the closest standard cloth to production (40-mesh, 0.0065 in wire; about 1 Pa less loss than production, est.), with the web-confirmed 0.010 in cloth as the fallback (about 8 Pa more).
- **C.5 Rows the tests need:** G0-24 protection kit, RA-60 line laser with goggles, RA-61 sampling pump, RB-31 guard box, RA-56 fan-board stand-in heater, RA-57 shield, RA-58 film, RA-59 second bench supply, RA-62 gaussmeter and small magnets, RA-63 guard thermostats, RB-32 machined seam-lip inserts (lead 12.4 item 15).
- **C.6 Optional:** RB-33, the vacuum-formed clear dome on a printed R 172 form, out of the totals.
- **C.7 G0-13:** now a food-grade neutral-cure silicone for the rig and the basket's bonded joints; RTV108 is out of the lists.
- **C.8 Pending marks:** all resolved from `analysis/model/results/v2_fix.md` (V1 blower 3.7 L/s cold and 2.3 L/s hot; the 7530 5.0 L/s cold and 3.7 L/s hot; exhaust 72 to 80 °C; Medium 4.0 L/s by lead 12.4) and lead 12.5 item 9 (cartridge life); none remains. `docs/_d4_pending/cost_register.md` says so.
- **C.9 Section 11:** the strut and seam questions are closed (items 24, 25).
- **C.10 Magnets:** the bill counts the three magnets once, in the cartridge (line 8); line 17 carries none.
- **Result.** Materials +$1.28 / +$1.03 at 1k / 10k; ex-works +$1.52 / +$1.26 / +$1.16; landed at 25 % +$2.91 / +$1.99 / +$1.74; delivered +$4.04 / +$3.08 / +$2.82; tooling +$800 to $99,800; prototypes +$446 to $5,614; all one-time costs +$1,363 to $210,506; every backer leaves $3.08 less at 5k; backers to fund delivery 15,825 on the lead's ladder (+3,325) and 9,400 on the recommended one (+925).
- **New tables:** `start_three`, `reconcile`, `box`, `ladders`; first-D4 columns in `bom_lines`, `d4_vs_d3`, `d4_parts`, `tooling`, `cartridge_elements`; the recommended ladder in `min_viable`, `comparables`, `levers`, `category_size`, `funding_*`, `cost_risks`. The model gained `--canonical`, which writes `docs/_d4_pending/cost_canonical.json`.

---

## Review notes

Record of the independent review of the section-8 version, 23 November 2026, before lead section 9. Its "now" statements describe that version. Where later sections have changed them, the note in brackets says so.

Every file was read in full; the script was re-run and reproduces the JSON and CSV byte for byte; every URL traces to a P-report; the cost arithmetic (BOM sums, ex-works, duty, fees, contribution, floors, break-even, funding) was re-derived by hand at the reference points and agrees. What changed:

**Safety**
- RA-12 offered "a dead 18650" as the dummy cell. K11 13.3 (auditor) says never a dead or discharged Li-ion cell. Now an aluminium slug only.
- Rev A lithium notes: added "never solder to a cell" (K08 8.7), the holder wiring for the protection board, cell storage, the 55 °C stop (K08 8.1), what to do if a cell swells or vents, and the dummy-cell limits then in force for S1 and S2. [S1 has since been restated by lead 12.1 item 5; section 3.2 carries the current rule.]
- Rev B planned S2 (fan-off, gas) and S3 (oil flare) on the PC dome, which sags fan-off and is not for gas (K10). Now unit 1 runs the fan-on tests on the PC dome and unit 2 runs S2 on the stainless mule or a glass sample. [S3 is now a lab test.]
- 50-unit pilot: a self-assembled cell pack cannot go by carrier without its own UN 38.3 tests (K11 3.1, 3.2). The pilot route now names a certified stock pack or hand delivery.
- Gate 0: added dust protection for glass-fibre media and carbon, and the 210 to 240 °C hot-melt burn risk. [The hot melt is gone since D3: lead 9.2.] Glass samples: chip inspection and a shield.

**Errors against the inputs**
- RB-13 still specified the D1 cartridge (OD 124 / 26 mm). Now the lead 8.3 size. [Since replaced by the flat disc of lead 9.2 and the as-built disc of CAD V4.]
- The document said D2 does not apply lead section 8. D2 applies it to geometry and masses. [D4 uses CAD V4 masses as installed: 1,095 g.]
- Media: the 8 % reduction compared the lead's gross area with D1's net area. Like for like it was 13 % (D2 issue 7).
- "$1 of BOM is worth $4 to $6 of retail price" contradicted K12 8 ($1.40 to $2.00 of price floor per $1 landed). Now $2 to $4.
- K12 recommended $149 MSRP for an architecture at V2's cost, not only $129. Added to 7.4 and section 9.
- The break-even table priced the pre-campaign pilot at 25 % in every tariff scenario, while the minimum-viable table used the scenario tariff. Now consistent.
- The light-guide soft tool was labelled "(no)" although its saving exceeded its cost under the document's own rule. Now "marginal".
- Spec cross-references corrected; the bridge-tooling paragraph now matches its table.

**Missing or blocking for the founder**
- Rev A was to be bought only after Gate 0 passed, which contradicts spec 9.4 (order in week 0). Now ordered in week 0.
- "Order first (start of week 0)" included boards and prints that cannot be ordered before the design files exist. Split into week-0 items and design-ready items.
- Glass request now asks for the Ø300 / Ø100 fallback quote and warns about 3.2 mm glass and the mass limit.
- The founder's 17-step plan is ad-driven; section 1 now states the backer counts at the ad-driven marketing level.
- Script: added `--check`, which confirms every table in this document matches the script.

**Not changed, for the lead (at that review)**
- The 300-unit route does not carry the cash for the extra 700 cartridges K12 3.6.3 advises ordering (about $3k), and pilot parts bought from China pay the scenario tariff without their own base rates. Both are small against the gaps shown.

---

## Revision notes

**23 November 2026, independent check of the final reconcile.** Every headline number re-derived outside the script and found right; wording, two rounding deltas, the price-authority statement, the tail's name and a few list texts corrected. No price, tool, prototype total or backer count changed. See "Independent check" below.

**23 November 2026, revision D4, final reconcile (lead 12.4 to 12.6, electronics revision 4, `docs/_d4_pending/cost_reconcile_inputs.md`).** The first D4 state was archived as `docs/archive/*_D4_stage1.*`. The script was revised and re-run; every table above comes from it (`--check` passes), `docs/cost_model.json` and `docs/bom_prototype.csv` were regenerated, and `docs/_d4_pending/cost_canonical.json` was rewritten from it (`--canonical`). The changes are listed in the appendix "Changes from D3 to D4", stage 2. Lid 1,095 g as CAD installed it (`mass_table.json` 1,094.7 g at 18:02); the fire thermostat on the fan board (lead 12.6 item 8, revised at 18:00). In short: materials +$1.28 at 1k, ex-works +$1.52 / +$1.26 / +$1.16 at 1k / 5k / 10k, landed at 25 % +$2.91 / +$1.99 / +$1.74, fulfilment +$0.97, tooling +$800 to $99,800, prototypes +$446 to $5,614; every backer leaves $3.08 less at 5k; 15,825 backers on the lead's ladder and 9,400 on the recommended one. No pending mark remains.

**23 November 2026, revision D4, first costing (lead sections 10 to 12.3, CAD V4).** The script was revised and re-run; every table above comes from it (`--check` passes), and `docs/cost_model.json` and `docs/bom_prototype.csv` were regenerated. The changes are listed in the appendix "Changes from D3 to D4". In short: materials +$2.96 at 1k, ex-works +$3.53 / +$2.98 / +$2.76 at 1k / 5k / 10k, landed at 25 % +$4.56 / +$3.86 / +$3.59, tooling +$5,000, prototypes +$545; the price verdict recommends the ladder moved up $10.

**23 November 2026, revision for spec D3 (lead sections 8 and 9).** BOM rebuilt on the D3 parts with CAD v3 masses; the flat mini-pleat cartridge re-costed element by element; the Ø148 basket with a flat tray; the check-skirt deleted; red LEDs, the fan-supply switch and a 3 A pack connector added; prototype lists per lead 9.2, 9.6 and 9.7. Ex-works $49.26 / $37.90 / $33.58, tooling $94,000, prototypes $4,623.

**23 November 2026, consistency and safety audit (D3).** RA-46 rated 8 A; G0-22 donor panels at least 146 × 146 mm; the gas rule in plain words; S3 a lab test only; the section-10 notices (now removed: D4 costs those parts).

---

## Independent check (23 November 2026)

An engineer who did not do the reconcile checked the five cost files after it: this document, `analysis/cost/cost_model.py`, `docs/cost_model.json`, `docs/bom_prototype.csv` and `docs/_d4_pending/cost_canonical.json`.

**What was checked.**
- Every item of `docs/_d4_pending/cost_reconcile_inputs.md` (parts A, B and C) in the model, the tables, the lists and the text. All were applied; two electronics notes only in part (R4-E item E42, the tail's name; R4-B item 10, the Hall switch in line 16's text), now completed.
- The arithmetic, re-derived outside the script from this document's own BOM table and stated rules: materials, ex-works, landed at 10, 25, 35 and 55 % duty and delivered cost at 1,000, 5,000 and 10,000 lids; the cost-down; the prototype totals from the CSV rows with the duty rule; the 50-unit pilot; all one-time costs; contribution at $79 to $109; backers to fund delivery and to repay everything at single prices and on both ladders; every lever and stress of section 7.4; three cost-risk cases; the cartridge economics. All agree with the script and with `cost_canonical.json`, to the cent and to the backer.
- Names, counts and masses against `cad/out_v4/parts.json` and `mass_table.json` (every line's mass matches CAD; the lid sums to 1,094.65 g) and against `docs/electronics.md` revision 4.
- What must be gone is gone: no "deck board", no lifters or seam paint in the design (only as history and as a cost risk), no approval of 3.2 mm glass, no pending marks.

**Corrected.** None of these changes a price, a tool, a prototype total or a backer count.
1. The lead's ladder needs 5.0 times AirHood's backers (15,825 ÷ 3,153), not 4.9 times (Start here, section 1). 4.9 is the single-$89 figure.
2. In this reconcile the delivered cost moved +$3.08 at 5,000 lids and +$2.82 at 10,000, not +$3.09 and +$2.81: the script compared with rounded first-D4 values. It now uses the archive's unrounded values, so the moved column equals the $3.08 each backer loses.
3. The appendix said the backers needed to fund delivery rose by 3,375 and 950; they rose by 3,325 (12,500 to 15,825) and 925 (8,475 to 9,400).
4. The appendix still gave 1,126 to 1,133 g for 3.2 mm glass; as built it would be about 1,136 to 1,144 g. The headline row now shows that range.
5. Section 4 said decision record 12.6 item 9 quotes 1,087.3 g; the final item 9 gives 1,094.7 g (the reconcile inputs quote 1,087.3 g). The appendix called the inputs' thermostat correction a superseded 17:30 version; their final 18:15 correction agrees with 12.6 item 8.
6. Who decides the prices: you, on the lead's recommendation (decision record 12.3 item 14), not the lead (Start here, sections 1, 7.4 and 9).
7. The Amazon formula in the appendix still used the $8.30 fee; the model uses $9.10 for the 9 lb box.
8. Start here: the +$0.97 a parcel is $0.75 of postage and $0.22 of storage, not all postage; the basket-hole route is the largest lever inside the current design, and the built-in-driver motor a larger one that is not adopted; "ladder", "cost-down" and "lifters" explained.
9. "Five-trace tail" replaces "Hall tail" everywhere (electronics notes R4-E item E42); line 16 now names the Hall switch it prices.
10. Lists: RA-24 now includes the SW1 master switch that `docs/electronics.md` A3 wires (W7, W8), inside its $60 allowance; the RB-28 note says what its 14 thermocouples are for (six on unit 1, TD and TU on both units, one TPL per unit, two spares); the status words gain "owned".
11. Smaller: the pilot shipping row names its 9 lb postage allowance ($12.50, was $11.75); section 5.8 says the built-in-driver lever overlaps the first cost-down step; the cartridge element cost in the JSON inputs is the D4 $2.91 (it showed D3's $2.69); a "why" text for the pilot in `cost_canonical.json` corrected.

**Not changed: estimates that look low** (each inside the stated uncertainty; for the lead).
- The neck shield's PPS ring has no mould in the tooling list: it cannot run in the PBT head tool. A cavity in the PPS hub and nut tool or a small tool of its own, and dies for the two films, would add about $0.5k to $1.5k (est.) to the $99,800.
- The 2K lip for the spring travel carries +$1,000 of tooling; a 2K cavity for the Ø146 frame may cost $2k to $3k (est.).
- The pilot prices (section 5.2) do not carry the plate, the shield, the films and the gap pad: about $2 to $4 a unit at 50 lids (est.), about $100 to $200 on the 50-unit pilot.
- RA-60 (line laser with goggles) and RA-62 (gaussmeter with ten 2 × 1 × 2 mm N42SH blocks, not a stock size) at $45 each are at the low end. Buy goggles with a stated optical density at 532 nm from a laser-safety seller.

**Plausible as costed.** The aluminium plate and its insert moulding ($0.28 at 1k, $0.20 at 10k, inside `docs/electronics.md` B3's band), the PBT it displaces (2.8 g, -$0.04), the five-trace tail with its potting ($0.12), the gap pad ($0.06), the shield and bright underside as parts ($0.14), the continuous sleeve welds (about 31 s of laser, +$0.31), the box (+12 % board, +$0.40) with its freight and storage by volume and its postage by dimensional weight, and the added prototype items.
