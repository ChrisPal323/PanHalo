# PanHalo V2: BOM, cost model and price verdict

Document E2_bom_cost, revision D4. 23 November 2026. For the founder, and for the lead engineer's review. This document is the cost authority (lead 9.1, 11 item 4).

**Status: estimates for planning, not quotes.** Nothing here has been quoted by a supplier or measured on a prototype. Performance figures (flow, noise, capture, cartridge life) are design estimates until the tests in spec section 9 are run; the ones that the D4 system model (still running) will update are marked as pending it.

## Start here

**What this document is.** It answers four questions in dollars: what one lid costs to make, ship and deliver; what the tools, tests and legal work cost before the first lid reaches a backer; what the three prototype stages cost to buy; and whether the prices pay for all of that. Four words come up everywhere:
- **ex-works**: what the factory charges for one finished, boxed lid, before shipping;
- **landed**: the cost of one lid in a US warehouse, after sea freight and import duty (a 25 % duty is the reference case);
- **delivered**: landed, plus the warehouse, the postage to the backer and a 4 % reserve for replacements;
- **contribution**: what is left of one backer's pledge after the delivered lid, the platform fees and the marketing. It is the money that pays for the tools and the tests.

**What changed in D4, and why.** The airflow fix of decision-record sections 10 to 12 changed several parts, and CAD V4 now draws them as built. D3 did not cost those parts; D4 does. The lid costs more to make:
- **The steel basket** is now a stepped part with 717 small holes in a sloped cone. Cutting those holes with a laser after the basket is formed is the largest new cost: the basket goes from $2.35 to $3.88 at 1,000 lids.
- **The electronics** are now two boards: the head board, and a small deck board in the drum whose parts must work at 125 °C. A flex through the neck that carries 2.6 A joins them. Together +$1.18 per lid at 1,000.
- **Smaller moves:** the wider cartridge (+$0.12); the rim with its longer 10 in seal fin, offset by a narrower steel trim band (together +$0.04); the larger lower drum and the matte-black outlet seam (+$0.18); the hub and nut (-$0.03).
- The materials for one lid go up by $2.96 at 1,000 units ($2.45 at 10,000). The factory price goes up by 7 % to 8 %.

How to read this table: the D3 column is the cost structure you accepted; the D4 column adds the parts of sections 10 to 12.

| Number | D3 | D4 |
|---|---|---|
| Factory price per lid (ex-works) at 1,000 / 5,000 / 10,000 lids | $49.26 / $37.90 / $33.58 | $52.79 / $40.88 / $36.34 |
| Cost per lid in a US warehouse, 25 % duty (landed) | $69.60 / $52.08 / $45.97 | $74.16 / $55.94 / $49.56 |
| Tools (hard tooling) | $94,000 | $99,000 |
| Prototypes, all three stages | $4,623 | $5,168 |
| Left per backer at 5,000 lids (contribution): $79 / $89 / $99 | $3.07 / $11.02 / $18.97 | -$0.95 / $7.00 / $14.95 |
| Backers needed to pay for delivery at $89 / $99 | 9,575 / 7,225 | 12,325 / 8,400 |

**The price verdict, plainly.** At the lead's prices the program does not pay for itself:
- **$79** loses money on every lid up to 5,000.
- **$89** leaves $7.00 per backer at 5,000 lids. Paying for delivery would take about 12,300 backers, 3.9 times the best campaign in this category (AirHood, 3,153 backers).
- **$99** leaves $14.95 per backer and needs about 8,400 backers. As a shop price it misses what a retail channel needs.
- You have said that a price about $10 higher is acceptable if quality needs it. **It is needed.** Moving the whole ladder up $10 (shop price $109, launch price $99, a capped early bird at $89) brings the campaign needed down from about 12,500 to about 8,500 backers. That is still 2.7 times AirHood, so the price step alone does not close the gap: a pilot run first, outside money, or the cost levers of section 7.4 are still needed. The lead decides the prices (decision record D8); this is the model's recommendation.

**What you do next.**
1. Send the requests for quotes in section 1, with the as-built sizes. Ask the stamping house to price the basket holes three ways (laser after forming; holes in the flat blank before forming; a pierce die). The answer moves the factory price of a lid by about $1.63 down or $1.49 up at 1,000 lids.
2. Order the Gate 0 list ($660) and the Rev A list ($1,269) now. Rev A now carries the S1 heater, the sensor test plugs, a second temperature logger, a fog machine, the seam inserts, a spare cap with a 1.5 mm nozzle, stepped basket blanks and a gas-test kit.
3. Agree the price ladder with the lead before the landing page shows any price.
4. Do not set a campaign goal until the first three quotes per part are in (section 10).

**Status words used for every part and price.**

How to read this table: every price in the lists and the BOM carries one of these words.

| Word | Meaning |
|---|---|
| web-confirmed | Seen in a web-scouting report this month (P01 to P04, R01, R02). The report is named. |
| recalled | Taken from a knowledge report (K-reports) or the spec draft. Not checked on the web. |
| unverified | An estimate or inference made for this model. Treat it as a placeholder. |

*(table `status_words`)*

**Files.**
- This document.
- `docs/bom_prototype.csv`: the three shopping lists, row for row as in section 3.
- `analysis/cost/cost_model.py`: the model. Standard Python, no extra packages.
- `docs/cost_model.json`: everything the model computes.
- `docs/archive/BOM_and_cost_D3.md`, `bom_prototype_D3.csv`, `cost_model_D3.py`, `cost_model_D3.json`: the D3 revision.

`python3 analysis/cost/cost_model.py --md` prints every table and every number quoted below. The name under each table (for example `waterfall_ref`) is its heading in that output. Change one input in the script, re-run, and everything moves together. `python3 analysis/cost/cost_model.py --check` confirms that every table in this document still matches the script.

**Inputs.**
- `docs/V2_lead_decisions.md` (binding), sections 1 to 12. Sections 10 to 12 are the airflow fix: one seat plane for all pans, the stepped basket with its perforated cone, the wider cartridge with the air-wash nozzle, the one-drum puck with its outlet seam aimed 30 degrees up, and the battery rules (the power stage moves to a deck board in the drum, rule S1, the charge fold-back).
- CAD V4 as built (lead 12.2 item 10): `cad/PARAMS_v4.md` with its supplier notes for the basket, `cad/out_v4/checks.txt`, `mass_table.json`, `parts.json`. Every dimension and mass here comes from it.
- `docs/electronics.md` revision 3, Part B (head board, deck board, flex, parts and their status), and `docs/_d4_notes_electronics.md` (items 36, 36a and 36b applied).
- Spec draft D1 section 4: the base component prices, the tooling list and the cost formula. Every line starts from the D1 price of the part it replaces; the lead's changes are priced on top (section 4).
- K12 (cost method, stainless process steps, freight, fees), K11 (certification), K04, K06, K08, K10, P01 to P04, R01, R02.

---

## 1. What to do, in order

1. **This week, place the long-lead orders and requests.** They gate everything else.
   - **Glass samples** from two lid factories (RB-14, RB-15): Ø280 × 3.0 mm, R 172 (66 mm rise) or a stock high-dome form with 62 to 68 mm rise, a Ø92 polished hole, a graphite frit band 20 mm wide round the hole (r 46 to 66) and 8 mm at the edge. No other holes: the production glass has no hole ring (lead 8.2, 12.2 item 6). Ask each for written confirmation that they will temper a 92 mm hole in 280 mm glass, and for a quote on the Ø300 / Ø100 fallback (lead D2). Lead time 2 to 5 weeks.
   - **Order 3.0 mm glass.** With 3.2 mm glass and the trim band the lid would weigh about 1,115 g (est.): over the 1,100 g target and only 5 g under the 1,120 g limit (lead 10.6). Ask for 3.2 mm only as a comparison.
   - **The clear polycarbonate dome** (RB-01): order it now. The dome-sweep fog test in Rev A week 3 needs it (lead 10.7).
   - Carbon honeycomb samples, 200 and 300 cpsi (G0-10, G0-11). 2 to 3 weeks by air.
   - Glass-fibre media samples, F9/E10-low and E10 (G0-07, G0-08). Ask the media makers; sample requests take weeks.
   - Donor mini-pleat panels for the test cartridges (G0-22): pleats 10 to 12 mm deep, a face of at least 146 × 146 mm. No web report has found one yet; section 3.1 says what to look for.
   - **Filter-OEM request for cartridge samples (RB-13), as built in CAD V4.** A flat round mini-pleat disc: pleat field Ø138 in a Ø146 comb frame, 10 mm pleats at 2.5 mm pitch (about 0.108 m² of media), F9/E10-low glass media with PET scrims, the edge potted with polyurethane or silicone rated 140 °C or more. The frame's lower outer edge seals on a ledge in the basket: there is no gap round it. An ember-orange PP-GF30 cap whose top is the slot floor (a cone from r 42 to r 74) and ends in a lip at r 76 with 12 ribs, 1 mm wide, that touch the glass and set a 2.0 mm nozzle; a flared chimney mouth (15 cm² or more); the chimney with its bayonet ears and lip seal G4; the Ø66 × 22 mm 200 cpsi honeycomb plug; the cap-skirt bead G5; an N42SH magnet. Ask for the rib-height tolerance and how they check it, a price for a spare cap with a 1.5 mm nozzle (the first fallback, lead 12.2 item 4), and whether the frame must be flame-retardant or metal (lead 9.8).
   - **Stamping-house request for the basket, as built.** Send the supplier notes at the end of `cad/PARAMS_v4.md` with the STEP file. 0.35 mm 304 (or 316); a solid drum Ø148 with a rolled rim and hooks; a solid flange from r 50 to r 74 that falls 1.0 mm outward; a perforated cone from r 50 to r 41 at 38 degrees (11.4 mm along the slope); a solid dish Ø82. Holes R1.5 T2.0 (1.5 mm holes on a 2.0 mm staggered pitch): 5 rows, 717 holes, 12.67 cm² open, on the cone only; the lowest hole edge 1.0 mm or more above the dish floor, the highest 0.9 mm or more below the bend; burrs to the outside of the grease path. A welded ledge ring (r 72.6 to 73.65, 0.4 mm, at z −31.05) is the cartridge's sealing face. A 2 × 40-mesh 304 sleeve, formed as a cone ring, is fixed inside the cone. Finish in this order: bead-blast, weld, electropolish, passivate (lead 9.8). **Ask for three prices for the holes:** (a) laser after forming, the route this document costs; (b) holes in the flat blank before forming, with measured holes next to both bends; (c) a pierce die after forming. Ask also for the flange flatness, the ledge weld, and whether a rolled-in bead could replace the ledge ring.
   - **Trim band** (the same stamping house): brushed 304, a flat ring 0.3 × 5 mm at r 157.4 to 162.4, welded, held by a rolled edge over the rim's moulded bead, no adhesive (lead 9.8).
   - **Silicone moulder:** the rim (r 126 to 166) with four seats on one plane, the 10 in seal fin about 7 mm longer and tapered from 2.4 to 1.2 mm, and the bead for the trim band; LSR glass gaskets 1.5 to 2 mm thick.
   - **Injection moulder:** the PPS hub (flange r 54, R3 rounds) and the nut with its posts and locking tab; the PBT-GF30 lower drum (deck, skirt to the bottom edge, bellmouth and the sharp seam lower lip, its edge on the parting line, radius 0.2 mm or less, lead 12.1 item 1); the PBT-GF20 drum cap band with the 30-degree seam wall and four struts 1.2 mm wide that lean 30 degrees (quote it with lifters, and with straight struts); the matte-black seam passage (quote two-shot moulding and a masked spray); the head, neck, top cap and button. Production and bridge tools.
   - **Fan OEM:** price, tooling and samples now. The pressure points follow when the D4 system model lands; it is still running.
   - **Board house:** the head board and the deck board of `docs/electronics.md` Part B, every deck-board part rated for 125 °C ambient (section 4.3), and the flex with 3 mm power traces, soldered at the deck end.
   - Ask every supplier for prices at 1,000 / 3,000 / 5,000, tooling cost and ownership, MOQ, sample cost and lead time.
2. **Buy the Gate 0 list ($660) and build the filter rig** around the Delta bench blower (G0-20, required: lead 9.7) and your own V1 blower (lead D6a).
3. **Order the Rev A list ($1,269) in week 0 as well** (spec 9.4), so the parts are in hand for the week-3 build. Start the hot Rev A tests only once the rig repeats within ±5 % (spec F0).
4. **Order the Rev B parts** as soon as the Rev A geometry holds: MJF shells with the taller 7530 cap, SLA light guides, the JLC head and deck boards. Order the printed fan wheels, outrunners and ESCs early (lead 9.7). Rev B totals $3,239, including about $750 of import duty on the China parcels.
5. **Before you show any V2 detail in public, file the provisional patent** (lead section 6). That includes photos of Rev B, renders and units handed to anyone without an NDA.
6. **Fix the landing page now.**
   - Remove the $49 VIP and $69 early-bird tiers.
   - Show no price until the lead has decided the ladder (section 9 recommends shop price $109, launch $99, a capped early bird at $89).
   - Do not take paid reservations until the price and terms are final.
   - Any listing says the lid is simulated for induction, ceramic and electric hobs only, until the Rev A gas test has run (lead 12.1 item 4).
7. **Have the tariff rate checked before you set any price** (section 5.4 says what to check). It is the largest cost input you do not control.
8. **Size the campaign honestly** (section 7). With the tools, the certification, legal and insurance costs, a campaign at $89 must reach about 12,300 backers (about $1,097k pledged) to pay for delivery: 3.9 times the best campaign in this category (AirHood, 3,153 backers). At $99 it is about 8,400. Agree with the lead which levers in section 7.4 to use before you set a funding goal.
   - Those numbers assume an organic-led campaign (marketing 10 % of pledges). Your 17-step plan runs paid Meta ads before and during the campaign. At K12's ad-driven level (27 % of pledges) the campaign needs more than 100,000 backers at $89, or 35,300 at $99 (`levers`). Keep paid ads to a small, measured test.
9. **Re-run this model when the first three quotes per commodity arrive** (K12). They replace most of the unverified numbers below.

---

## 2. Headline numbers

How to read this table: one number per row at the reference case (25 % duty, organic-led campaign); the note says what it rests on.

| Number | Value | Note |
|---|---|---|
| Prototype spend, all three stages (required items) | $5,168 | 17 % reusable instruments, tools, safety gear; 15 % import duty |
| Materials per lid at 1k / 10k (D4 parts: spec D1 prices + lead changes) | $41.03 / $29.95 | recalled base (spec D1 4.1, K12); lead changes unverified |
| Ex-works at 1k / 5k / 10k | $52.79 / $40.88 / $36.34 | spec basis (sum of nominals) |
| Landed at 1k / 5k / 10k, 25 % tariff | $74.16 / $55.94 / $49.56 | tariff unverified |
| Landed at 10k after cost-down, 10 % / 25 % | $39.10 / $45.61 | spec D1 4.3 cost-down path |
| Pilot unit cost, 50 / 300 units, landed at 25 % | $331 / $160 | no hard tooling |
| Hard tooling (spec list less the check-skirt, plus five added items; D4 changes) | $99,000 | +/-30 % |
| Lid mass, D4 parts (CAD V4; CAD v3 was 1,098 g, D1 944 g) | 1,079 g | 21 g under the 1,100 g target, 41 g under the 1,120 g limit; all-silicone rim 1,069 g; 3.2 mm glass with the trim band about 1,115 g (est.) |
| All one-time costs, CM route | $209,143 | prototypes to first production |
| Contribution per backer at $89, 5k units, 25 % | $7.00 | after fees, fulfilment, reserve, 10 % marketing |
| Contribution per backer at $99, 5k units, 25 % | $14.95 | after fees, fulfilment, reserve, 10 % marketing |
| Contribution per backer at $79, 5k units, 25 % | -$0.95 | $79 retail loses money at 1-5k in every retail channel |
| Backers needed to fund delivery at $89 / $99 / lead mix, 25 % | 12,325 / 8,400 / 12,500 | AirHood reached 3,153, Oilvent 2,054 (R01, R02) |
| Cartridge: landed each at 1k / 10k tier; 3-pack ($24.99) contribution on own site | $3.82 / $2.74; $3.45 to $6.69 | factory price $2.95 / $2.09 |

*(table `headline`; 25 % tariff is the reference case; see section 5.4)*

How to read this table: D3 is the cost structure the founder accepted; D4 adds the parts of lead sections 10 to 12 as CAD V4 builds them. "Change" is D4 minus D3.

| Number | D3 | D4 | Change | Main reason |
|---|---|---|---|---|
| Materials per lid, 1k / 10k | $38.07 / $27.50 | $41.03 / $29.95 | +$2.96 / +$2.45 | stepped basket with 717 laser-cut holes, deck board with 125 C parts, 2.6 A flex, cartridge, rim |
| Ex-works (factory price per lid), 1k / 5k / 10k | $49.26 / $37.90 / $33.58 | $52.79 / $40.88 / $36.34 | +$3.53 / +$2.98 / +$2.76 | the materials above plus scrap and the factory's overhead on them |
| Ex-works at 10k after the cost-down | $30.42 | $33.19 | +$2.77 | same cost-down steps (spec D1 4.3) |
| Landed in a US warehouse, 25 % tariff, 1k / 5k / 10k | $69.60 / $52.08 / $45.97 | $74.16 / $55.94 / $49.56 | +$4.56 / +$3.86 / +$3.59 | ex-works plus duty on it and on $9.90 of tooling per unit (was $9.40) |
| Landed, 10 % tariff, 1k / 5k / 10k | $60.73 / $44.93 / $39.47 | $64.68 / $48.26 / $42.57 | +$3.95 / +$3.33 / +$3.10 | policy-change case only |
| Delivered to a backer, 25 %, 1k / 5k / 10k | $88.62 / $70.40 / $64.05 | $93.36 / $74.41 / $67.78 | +$4.74 / +$4.01 / +$3.73 | landed plus fulfilment and the 4 % replacement reserve |
| Hard tooling | $94,000 | $99,000 | +$5,000 | basket restrike and laser fixture, larger cartridge cap, deeper lower drum, strut lifters, seam masking, deck-board test |
| All one-time costs (contract-manufacturer route) | $202,204 | $209,143 | +$6,939 | tooling and its 10 % contingency, prototypes, the 50-unit pilot |
| Prototype spend: Gate 0 / Rev A / Rev B / total | $660 / $1,014 / $2,949 / $4,623 | $660 / $1,269 / $3,239 / $5,168 | +$545 | S1 heater, NTC test plugs, second logger, fog source, seam inserts, 1.5 mm cap, stepped basket blanks, gas-test kit, deck boards |
| Contribution per backer at 5k, 25 %: $79 / $89 / $99 | $3.07 / $11.02 / $18.97 | -$0.95 / $7.00 / $14.95 | -$4.02 / -$4.02 / -$4.02 | a higher landed cost and a slightly higher reserve |
| Backers to fund delivery, 25 %: $89 / $99 | 9,575 / 7,225 | 12,325 / 8,400 | +2,750 / +1,175 | less left per backer and more tooling to pay for |
| Cartridge factory price, 1k / 10k; landed each at the 1k tier | $2.83 / $2.00; $3.67 | $2.95 / $2.09; $3.82 | +$0.12 / +$0.09 | Ø138 field (more media), larger cap with the 12 nozzle ribs, nozzle gauge |
| Lid mass | 1,098 g (CAD v3) | 1,079 g (CAD V4) | -18 g | 5 mm trim band; heavier rim and lower drum |

*(table `d4_vs_d3`)*

The short version:
- At 1,000 to 5,000 units the lid lands in a US warehouse at about **$56 to $74**. A $79 retail price cannot carry that once delivery, fees and returns are paid (lead D8).
- **At 1,000 units, $89 and $99 do not cover each unit's own cost** (-$11.95 and -$4.00 per backer). At 5,000 they leave $7.00 and $14.95.
- **The one-time costs set the scale.** They are about **$168k after the campaign** (tooling, certification, legal, insurance, contingency) and about **$41k before it**. The campaign size needed to pay for them is the real constraint (section 7).
- **Plainly: at $89 to $99 the campaign pays for the tooling only if it reaches about 8,400 to 12,300 backers** (8,400 at $99, 12,325 at $89, 25 % tariff). The category's best reached 3,153. Moving the ladder up $10 (early bird $89, launch $99) needs about 8,475 backers instead of 12,500 (section 9); a pilot run first, outside money or the levers of section 7.4 must cover the rest.
- **What D4 changed in cost:** $2.96 of materials per lid at 1,000 units ($2.45 at 10,000), +$5,000 of tooling and +$545 of prototypes. The basket (+$1.47) and the electronics (+$1.18) are most of it.

---

## 3. Prototype shopping lists

**How to read the lists.**
- Prices are single-unit US prices from the named report. Check the cart before paying; listing prices move.
- A URL is shown only where a P-report gives one.
- "ORDER FIRST" marks long-lead items: glass samples, the PC dome, honeycomb, media samples, donor mini-pleat panels, OEM cartridge samples, custom prints (fan wheels included) and boards.
- "optional" items are left out of the totals.
- Import duty is charged on every China parcel, because the duty-free threshold is suspended (K12 4.4). The model carries 30 % of value plus $20 handling per parcel. That rate is unverified.

**What the lists build.**
- Glass samples at R 172 or on a 62 to 68 mm-rise form (lead 8.2), with no hole ring (lead 12.2 item 6).
- **The stepped basket** (RA-53, RB-30) from laser-cut 304 flats: the drum strip, the flange annulus, the cone sector with the R1.5 T2.0 holes (5 rows, 717), the dish and the ledge ring, rolled and joined. SendCutSend's thinnest 304 is 0.76 mm (P04), so the prototype cone is twice as thick as production and loses more pressure; a printed cone serves the cold fog runs.
- **Test cartridges** are Ø138 discs cut from an off-the-shelf mini-pleat panel with 10 to 12 mm pleats, potted into printed Ø146 frames (lead 9.2, 10.2). A spare cap with a 1.5 mm nozzle (RA-52) is the first fallback if fume reaches the glass (lead 12.2 item 4).
- **Rule S1** (lead 12.1 item 5): the dummy cell (RA-12) sits in the head with an 82 Ω 2 W heater resistor beside it (RA-47, 0.30 W at 4.95 V) standing in for the head electronics. In still air it must stay under 48 °C after a 20-minute cook at Medium and under 55 °C after 60 minutes at any speed, with the step-up applied by hand at 52 °C. Only then does a live cell go in the head.
- **The sensor test plugs** (RA-48): 15 one-percent resistors on pigtails, including 3.16 kΩ and 4.12 kΩ for the cell step-up and 5.23 kΩ and 5.9 kΩ for the charge fold-back (`docs/electronics.md` A3, A9).
- **Eight thermocouple channels** (RA-36 with RA-49): the 20-minute sear, S1 and the gas test log the make-up air in the inlet gap, the exhaust and the head at the same time as the dummy cell, the room and the pan (lead 12.1 items 4 and 7).
- **A fog machine** (RA-50) for the timed dome-sweep test and smoke at the seam (lead 10.7, 12.1 item 7); **15- and 30-degree seam inserts** (RA-51); **the PC dome drilled with the fallback hole ring** and taped shut (RB-01, RB-26; lead 10.7).
- **The gas test** (lead 12.1 item 4): a gas hob if you have none (RA-54) and a CO alarm (RA-55). It runs a medium flame with the 12 in and the 10 in pan, logging the inlet gap, the exhaust and the head.
- The Delta bench blower (G0-20) is required; the anemometer (RA-45) stays optional (lead 9.7).
- The light ring is the 24-pixel ring (RA-21, RB-22; lead 9.6). The pack connector is rated 3 A or more (XT30, never JST-PH), and a high-side switch makes "off" a true off (RA-46; lead 9.6).
- **Rev B fan (lead 9.7):** the planned route is a printed 80 mm wheel on a small outrunner with a sensorless ESC (RB-19, RB-20). The fallback is a taller swap-in drum cap (+14 mm) that takes the Same Sky 7530 (RB-21, RB-05), so Rev B never waits on the wheel. Rev B runs tethered from the Rev A electronics box until the in-head board (RB-04) and its deck board and flex (RB-27) arrive.
- The first prototype keeps an all-silicone donor rim; the stainless trim band is the production baseline (lead 8.4). The donor rims fit 10 to 12 in pans, so the 12.5 in seat gets a cast ring (RB-24; lead 9.7).

### 3.1 Gate 0: filter test rig with the Delta bench blower and your V1 blower

**Purpose:** spec tests F0 and F1.
- Measure the pressure drop and the particle efficiency of flat media sheets at 5.3 cm/s.
- Then test Ø138 discs cut from a mini-pleat panel (G0-22), potted into printed Ø146 frames, at cold-equivalent Low, Medium and High flows. High needs the Delta (G0-20); your V1 blower reaches only Low and Medium on the D3 stack [pending D4 model].
- Pass mark: the rig repeats within ±5 % in pressure drop and ±5 points in efficiency.

**What to look for in a donor panel (G0-22).** P02 found no panel with the right pleat depth, so this item is unverified. Look for:
- a flat "mini-pleat" panel (pleats held by thin glue beads or threads, not by metal separators);
- pleats 10 to 12 mm deep, so the panel is about 10 to 15 mm thick;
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
| G0-13 | Sealing silicone (rig joints, basket band; not for potting media) | Momentive RTV108, clear, 1 tube | McMaster-Carr | - | $13.00 | 1 | $13.00 | part web-confirmed, price recalled; P04 #13 (part); price $10-15 recalled |  |
| G0-15 | Smoke sources | Incense sticks, smoke pellets, smoke pen | hardware store | - | $15.00 | 1 | $15.00 | recalled; K06 C4; K10 C7 |  |
| G0-16 | Gravimetric scale | 0.01 g pocket scale | Amazon | - | $20.00 | 1 | $20.00 | recalled; K10 C7 ($15-30) |  |
| G0-17 | Rig wiring | Breadboard, jumpers, 4 mm silicone tubing, USB cable | Amazon | - | $20.00 | 1 | $20.00 | recalled; K08 s8.2 |  |
| G0-18 | Fire safety (heated-oil smoke tests start here) | Kitchen fire extinguisher rated for cooking oil (Class K, or B) + fire blanket | hardware store | - | $60.00 | 1 | $60.00 | recalled; K11 s13.3; spec S3 |  |
| G0-19 | Reference media (optional) | VXB high-efficiency MERV 13 filter material, 23 ft2 roll | VXB | https://vxb.com/products/high-efficiency-filter-material-for-custom-cut-air | $100.00 | 1 | $100.00 | web-confirmed; P02 #2 | (optional) |
| G0-20 | Bench blower for the High-speed points (required, lead 9.7) | Delta BFB1012VH-AF00 (97x33, 486 Pa, 18 W, PWM + tach) | DigiKey | https://www.digikey.hk/en/products/detail/delta-electronics/BFB1012VH-AF00/2560696 | $35.00 | 1 | $35.00 | part web-confirmed, price unverified; P01 #3 (price not seen) |  |
| G0-22 | Donor mini-pleat panels for the test cartridges (lead 9.2) | Flat mini-pleat panel filter: pleat depth 10-12 mm, pitch about 2-3 mm, face at least 146 x 146 mm (one Ø138 disc per square, for a Ø146 frame), glass-fibre (HEPA/EPA-type) media preferred | not scouted: P02 found no panel with these numbers; look among replacement filters for small panel-type air purifiers | - | $25.00 | 3 | $75.00 | unverified; lead 9.2; spec 4.4, Issue 22; P02 has no suitable panel | ORDER FIRST |
| G0-23 | Potting silicone for the cut discs | Neutral-cure (alkoxy or oxime) high-temperature RTV silicone, 1 tube | hardware store / McMaster-Carr | - | $15.00 | 1 | $15.00 | unverified; spec 4.4; K06 (neutral cure for filter media); not in P04 |  |
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $32.00 | unverified (K12 4.4) |  |
|  | **Gate 0 total (required)** |  |  |  |  |  | **$660.39** | optional extra $100.00 |  |

*(table `proto_Gate_0`)*

**Safety, Gate 0.**
- **Fire.** The heated-oil smoke source is a fire risk.
  - Heat small amounts of oil only, on a hot plate, never left alone.
  - Keep the extinguisher (G0-18) and a lid within reach.
  - Never use water on an oil fire.
  - Work in a ventilated area.
- **Dust.** Cutting glass-microfibre media and mini-pleat panels and coring the carbon honeycomb make irritating dust (general practice, not from a report).
  - Wear nitrile gloves, safety glasses and an N95 / FFP2 mask.
  - Cut the discs and core the honeycomb outdoors or under extraction.
  - Clean up with a damp cloth, not compressed air.
- **Potting silicone.** Let it cure in a ventilated place. Use the neutral-cure silicone (G0-23) on filter media, not RTV108: RTV108 is acetoxy cure (K06 audit).
- **Delta blower.** It is an 18 W fan with an exposed inlet on the bench: keep fingers and loose sleeves clear, and run it from the bench supply with the current limit set (general practice).
- **Lithium.** There is none at this stage. The blowers run from the bench supply.

### 3.2 Rev A: works-like mule on a metal basting-cover dome

**Purpose:** spec tests A1 to A5 on electric and induction hobs, with the CBM-7530BF-150 in a printed adapter deck (lead D6b); the dome-sweep fog test on the PC dome and the seam smoke test (lead 10.7, 12.1 item 7); rule S1 (lead 12.1 item 5); the 20-minute sear log; and the gas test (lead 12.1 item 4). A5 sets the first Medium value, starting at 3.65 L/s [pending D4 model] (lead 9.3). The printed 80 mm wheel is the Rev B fan and is in the Rev B list (lead 9.7). The electronics box built here (charger, boosts, XIAO, 24-pixel ring, fan-supply switch) also drives Rev B until its own board arrives.

How to read this table: as Gate 0. RA-47 to RA-55 are the items the D4 rules add.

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
| RA-24 | Wiring and sundries | Silicone wire 20/22/26 AWG, XT30 pack connectors, JST-XH signal pigtails, heat-shrink, Kapton, perfboard, passives | Amazon / Adafruit | - | $60.00 | 1 | $60.00 | recalled; K08 s8.2 P13-P15 |  |
| RA-25 | Hot-side print material | Bambu Lab PPS-CF filament, 0.75 kg (hub, nut, 7530 adapter deck; anneal) | Bambu Lab / MatterHackers | - | $70.00 | 1 | $70.00 | part web-confirmed, price recalled; P04 #18 (specs); price $40-90 recalled |  |
| RA-26 | Shell print material | Bambu Lab PAHT-CF filament (puck shell, head, neck) | Bambu Lab / MatterHackers | - | $60.00 | 1 | $60.00 | part web-confirmed, price recalled; P04 #18 (specs); price $40-90 recalled |  |
| RA-27 | Hardened nozzle (optional) | Hardened-steel nozzle for CF filaments | printer maker | - | $25.00 | 1 | $25.00 | recalled; K10 s0 item 7 | (optional) |
| RA-28 | Threaded inserts | CNC Kitchen brass heat-set inserts, M3 standard, 100 pcs | Prusa | prusa3d.com/product/heat-set-inserts-m3-standard-100-pcs | $10.99 | 1 | $10.99 | web-confirmed; P04 #14 |  |
| RA-29 | Bayonet detent | McMaster 18-8 stainless ball-nose spring plunger, M3 | McMaster-Carr | mcmaster.com/plungers/thread-size~m3 | $5.00 | 3 | $15.00 | part web-confirmed, price recalled; P04 #15 ($3-8 recalled) |  |
| RA-31 | Flame-trap mesh | Alcobra 304 woven wire cloth, 40 x 40 mesh, 0.010 in wire, 12 x 12 in | Alcobra Metals | alcobrametals.com/stainless/wire-cloth-mesh | $20.00 | 1 | $20.00 | web-confirmed; P04 #7 ($13.62-37.48 by size) |  |
| RA-32 | Gasket sheet | Zoro Select FDA silicone sheet, 60A, 1/16 in x 12 x 12 in (BULK-RS-S60CLRFDA-9, Zoro item G7806539) | Zoro | - | $11.65 | 2 | $23.30 | web-confirmed; P04 #8 (part BULK-RS-S60CLRFDA-9) |  |
| RA-33 | O-ring cord | Zoro Select silicone round cord, 1/8 in x 5 ft, 70A | Zoro | zoro.com/zoro-select-silicone-round-cord-18-d-5-l-70a-zusa-rc-1041/i/G702586199 | $4.85 | 1 | $4.85 | web-confirmed; P04 #10 |  |
| RA-34 | Casting silicone (G1/G2 gaskets, 12.5 in rim ring) | Smooth-On SORTA-Clear 37, 2 lb trial unit | Smooth-On | shop.smooth-on.com/sorta-clear-37 | $41.29 | 1 | $41.29 | web-confirmed; P04 #11 |  |
| RA-35 | Cartridge build consumables | One more tube of neutral-cure potting silicone and PET scrim offcuts for four or more cut-disc cartridges | various | - | $20.00 | 1 | $20.00 | unverified; spec 4.4 (cartridges x4 or more); lead 9.2 |  |
| RA-36 | Temperature logger | 4-channel K-type thermocouple SD logger | Amazon | - | $60.00 | 1 | $60.00 | recalled; K08 ($25-90); K10 C7 |  |
| RA-37 | Thermocouples | Glass-braid K-type thermocouples, 30-36 AWG | Amazon / Omega | - | $3.00 | 10 | $30.00 | recalled; K10 C7 ($2-6 each) |  |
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
| RA-51 | Seam inserts for the Rev A drum (lead 12.1 item 7) | One 15-degree and one 30-degree seam insert, printed in PAHT-CF (RA-26), plus three 25-30 degree tape shims for the taped-seam experiment | own printer / makerspace | - | $10.00 | 1 | $10.00 | unverified; lead 12.1 items 5 and 7; CAD V4 seam (4.55 mm face, 6.5 mm passage) |  |
| RA-52 | Spare cartridge cap with a 1.5 mm nozzle (lead 12.2 item 4) | Cap printed in PPS-CF (RA-25) and annealed: as the 2.0 mm cap, with the 12 ribs 0.5 mm lower | own printer / makerspace | - | $10.00 | 1 | $10.00 | unverified; lead 10.4 item 2, 12.2 item 4 |  |
| RA-53 | Stepped basket and guard blanks, 2 sets (lead 12.2 item 1) | Laser-cut 0.76 mm 304 flats: drum strip Ø148 x about 18 mm, flange annulus r 50-74, cone sector developed from the 38-degree cone r 50-41 with the R1.5 T2.0 holes (5 rows, 717), dish Ø82, ledge ring r 72.6-73.65, inlet-guard disc | SendCutSend | - | $45.00 | 2 | $90.00 | part web-confirmed, price unverified; P04 s2 (0.76 mm thinnest 304; $39 minimum order); CAD V4 PARAMS supplier notes |  |
| RA-54 | Gas hob for the gas test (lead 12.1 item 4) | Your kitchen gas hob if you have one; otherwise a single-burner propane stove on a hose to a separate cylinder, with its regulator | hardware / camping store | - | $45.00 | 1 | $45.00 | unverified; lead 9.4, 12.1 item 4; spec A3 |  |
| RA-55 | Carbon monoxide alarm for the gas tests | Plug-in or battery CO alarm (UL 2034 class) | hardware store | - | $25.00 | 1 | $25.00 | recalled; general practice; lead 12.1 item 4 (gas flame gases reach the inlet) |  |
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $0.00 | unverified (K12 4.4) |  |
|  | **Rev A total (required)** |  |  |  |  |  | **$1,269.17** | optional extra $145.00 |  |

*(table `proto_Rev_A`)*

**Safety, Rev A.**
- **Lithium cells.**
  - Run the electronics as a tethered pod on the counter first, with the dummy cell (RA-12) in the head. This is K08 stage A.
  - The dummy cell is an aluminium slug. Never use a dead or discharged Li-ion cell as a dummy (K11 13.3, auditor's correction).
  - **A live cell goes in the head only after rule S1 has passed** (lead 12.1 item 5): the dummy cell with the 0.3 W heater (RA-47) beside it, in still air, stays under 48 °C after a 20-minute cook at Medium and under 55 °C after 60 minutes at any speed, with the step-up applied by hand when the dummy reads 52 °C. The fan-off abuse test S2 keeps its limits: 60 °C goal, never above 75 °C (spec R13). If S1 fails or is marginal, tape three sectors of the seam shut and repeat (lead 12.1 item 5; the tape shims are in RA-51).
  - With a live cell, abort the test if the cell NTC reads 55 °C (lead 9.5; K08 8.1).
  - The protected 35E (RA-09) is rated for only 60 °C. Use it on the bench, never over a pan.
  - Use the 30Q only behind a protection board of 5 A or more, the 72 °C cut-off and a 5 A fuse, all fitted from the very first power-up (lead 9.5).
  - Never solder to a cell (K08 8.7 rule 1). The bare 30Q goes in the Keystone holder (RA-13); wire the protection board to the holder's pins.
  - Keep bare cells in a plastic case, never loose in a pocket or a bag with metal.
  - Do not use TP4056/DW01 boards or MT3608 boosts (P03). Do not use JST-PH on the pack: it is rated about 2 A per contact; use XT30 (lead 9.6).
  - Check connector polarity with a meter before you plug in (K08).
  - Charge in the lithium bag on a non-flammable surface, never unattended and never inside a hot lid.
  - If a cell gets hot, swells, hisses or smokes: unplug the charger and, if it is safe, lift it with tongs into a metal pot with a lid and take it outdoors. Keep a fire blanket and an extinguisher at hand (spec 4.4).
- **S1 heater.** The 82 Ω resistor runs at 0.3 W from the bench supply at 4.95 V; it gets warm, not hot. Keep it 1 to 2 mm from the dummy cell, not touching it.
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
  - No gas cooking with the fire stop enabled until the gas-stove test (A3) has set the thresholds (lead 9.4). In plain words: no gas cooking with the prototype until A3 is done. On that one test the fire stop only logs, the 170 °C thermostat stays in the fan supply as the fire cut, the cell is the dummy, a second person stays at the hob with the fire kit, and it never runs on the PC dome (spec 5.3.4, 9.3).
  - If you have no gas hob, use a single-burner propane stove on a hose to a separate cylinder (RA-54). Never a cassette butane stove: a 12 in pan overhangs it and heats the canister.
  - Keep the flame within the pan base. Run the CO alarm (RA-55) and ventilate between runs: S1 and the gas test run in still air.
- **Fan-supply switch.** Check the 12 V boost's output with EN low before anything else (RA-06). If it is not near 0 V, fit the high-side switch (RA-46) so "off" is a true off (lead 9.6).
- **Hole saw.**
  - Clamp the cover, use cutting oil, wear eye protection and deburr the edge.

### 3.3 Rev B: looks-like, works-like unit, then tempered-glass samples

**Purpose:**
- Two units with the printed puck and head, the 24-pixel light ring and, later, the custom head and deck boards. The list buys one clear polycarbonate dome (RB-01); it is ordered in week 0 because the Rev A fog test uses it first.
  - Unit 1 on the PC dome: the fan-on tests S1, F2, F3, E1, E2 and U1, on induction or electric only.
  - Unit 2 on the stainless Rev A mule, then on a factory glass sample: the fan-off abuse test S2, with the dummy cell first.
  - The fire test S3 is a deliberate oil fire: it is a lab test after week 8 (`docs/build_and_test_plan.md`), not part of this list.
- **The PC dome carries the fallback hole ring** (12 to 16 holes Ø10 to 12 at r 118, drilled with RB-26 and taped shut), so the alternative can be tried the same day (lead 10.7). It is a prototype experiment only.
- **Never run S2 on the PC dome.** With the fan off it reaches 120 to 140 °C and sags, it is not for gas, and it must not be used for thermal sign-off (K10). Spec 9.4 runs S2 on the Rev A metal dome, as this list does.
- **Fan (lead 9.7).** The planned route is the printed 80 mm wheel (RB-19) on a hobby outrunner with a sensorless ESC (RB-20). P01 found these sold as 2212-class 920 KV motor and 30 A ESC sets, $66.86 for four. A 2212 is larger than the production motor: check it fits the puck hub. The ESC's six-step drive whines (P01, K04), so use this drive for flow, pressure and heat, not for the noise sign-off. **Fallback:** the taller swap-in drum cap (RB-21, +14 mm) takes the Same Sky 7530 (RB-05), so Rev B never waits on the wheel. Only the printed wheel can reach High.
- **Electronics (lead 9.7, 12.1 item 5).** Rev B runs tethered from the Rev A electronics box until the in-head board (RB-04) arrives. That board follows the production split: the head board with the battery-rail switch, and a deck board in the drum with the boost and the driver (RB-27), joined by a flex sized for 2.6 A. What it drives (12 V for the ESC or the 7530, or 5 V) is still open (`docs/electronics.md` Issue 24). Unit 1 uses the Rev A ring (RA-21); unit 2 gets its own (RB-22). Each looks-like head carries a dummy cell (RB-29) for S1.
- **12.5 in seat.** The donor rims fit 10 to 12 in pans. Cast a silicone ring for the 12.5 in seat in a printed mould (RB-24), using the RA-34 silicone (lead 9.7).
- Then the factory glass samples (lead section 7).

How to read this table: as Gate 0. RB-26 to RB-30 are the items the D4 rules add.

| ID | Item | Exact part | Vendor | URL (from P-report) | Unit | Qty | Subtotal | Status (source) | Flag |
|---|---|---|---|---|---|---|---|---|---|
| RB-01 | Clear dome (fan-on only) | LightBulbSurplus 12013-CL clear polycarbonate dome, 12.13 in with 13.13 in flange | LightBulbSurplus | lightbulbsurplus.com/17-x-12-clear-polycarbonate-dome-lens-cover-12013-cl-flanged | $96.61 | 1 | $96.61 | web-confirmed; P04 #4 | ORDER FIRST |
| RB-02 | Printed puck and head, 2 sets | MJF PA12 dyed black: drum cap band (seam upper wall at 30 degrees, 4 recessed struts), head shell, neck, service top cap (or battery door; spec Issue 12), floating cap | JLC3DP | - | $90.00 | 2 | $180.00 | recalled; K10 C1 ($10-30 per part); CAD V4 | ORDER FIRST |
| RB-03 | Light guide | Clear SLA halo light guide, three segments, sanded to opal; dividers printed or painted black | JLC3DP / Xometry | - | $20.00 | 2 | $40.00 | recalled; K10 D2 ($60-150 for 5) | ORDER FIRST |
| RB-04 | Custom head board, 5 assembled | Ø66 4-layer head board in two halves (CAD V4), JLC-assembled: BQ24075-class charger with the fold-back ISET resistor and FET, 24-32-pin MCU, battery-rail switch with soft start, 12 white + 6 amber + 3 red LEDs, pack connector rated 3 A or more; with a separate deck board for the boost (12 V for the Rev B fan, or 5 V) and driver in the drum (RB-27; lead 12.1 item 5) | JLCPCB | - | $300.00 | 1 | $300.00 | recalled; spec 4.4; K10 D2 ($150-400 for 5); electronics.md B1 | ORDER FIRST |
| RB-05 | Fallback fans for the taller cap, 2 units (lead 9.7) | Same Sky CBM-7530BF-150-493-22 | DigiKey | https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22 | $23.00 | 2 | $46.00 | part web-confirmed, price web-confirmed (sibling); P01 #1 |  |
| RB-06 | Cells for 2 units | Samsung 30Q 18650 (bare) | 18650BatteryStore | https://www.18650batterystore.com/products/samsung-30q | $7.00 | 2 | $14.00 | part web-confirmed, price unverified; P03 #1b |  |
| RB-07 | Pack protection for 2 units | 1S protection board, 5-6 A trip or more, UV 2.8 V | not scouted | - | $4.00 | 2 | $8.00 | unverified; spec 5.3.1 |  |
| RB-08 | Pack thermal cut-off for 2 units | Bourns SC72AAA | DigiKey | https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083 | $1.50 | 2 | $3.00 | part web-confirmed, price unverified; P03 #11 |  |
| RB-09 | Exhaust NTC for 2 units | Analog Technologies ATH10K1R25 | DigiKey | https://www.digikey.de/en/products/detail/analog-technologies/Thermistor-ATH10K1R25/18666326 | $5.00 | 2 | $10.00 | part web-confirmed, price unverified; P03 #10 |  |
| RB-10 | Fire cut in the motor supply | Normally-closed bimetal thermostat, 170 C (provisional rating), 2 A DC or more | not scouted | - | $4.00 | 2 | $8.00 | unverified; spec 5.3.1 (P03 found only 65 C KSD9700 parts) |  |
| RB-11 | Hall switch for 2 units | Micropower omnipolar Hall switch, 1.65-5.5 V, open-drain | not scouted | - | $3.00 | 2 | $6.00 | unverified; spec 5.3.1; electronics.md A3 |  |
| RB-13 | OEM cartridge samples | Flat round mini-pleat disc: Ø138 pleat field in a Ø146 comb frame whose lower outer edge seals on the basket ledge, 10 mm pleats at 2.5 mm pitch (about 0.108 m2), F9/E10-low glass media, potted (PU or silicone, 140 C or more) to an ember-orange PP-GF30 cap ending in a nozzle lip at r 76 with 12 ribs that set a 2.0 mm gap, flared chimney mouth, Ø66 x 22 mm 200 cpsi honeycomb: sample fee, about 20 pieces, air freight | Round H13 + carbon disc OEMs on Alibaba / Made-in-China (P02 shows a 100 x 20 mm disc) | - | $400.00 | 1 | $400.00 | unverified; P02 s2 (listing band $2.98-4.50 at MOQ 100); spec 4.4, 5.2; CAD V4 | ORDER FIRST |
| RB-14 | Tempered glass samples, factory A | Ø280 x 3.0 mm (3.2 mm for comparison only), Ø92 polished hole, R 172 (66 mm rise) or a stock high-dome form with 62-68 mm rise (lead 8.2); 5 pcs + set-up + courier | Lid factory, e.g. Chaozhou Shixing (named in P04) | - | $420.00 | 1 | $420.00 | unverified; spec 4.4; K10 B4; P04 s2 ($10-30 each + $100-300 set-up + courier) | ORDER FIRST |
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
| RB-27 | Deck boards and power flexes for the in-head board, 5 of each | Small 2-layer deck board (high-Tg FR-4, ENIG) JLC-assembled with the boost for the Rev B fan, the driver, the shunt and the Hall switch; flex for the neck with 3 mm power traces (1 oz) and stiffeners, soldered at the deck end | JLCPCB | - | $150.00 | 1 | $150.00 | part recalled, price unverified; electronics.md B1, B6; K10 D2 ($150-400 for 5 boards, scaled to a small 2-layer board plus flex) | ORDER FIRST |
| RB-28 | Second set of thermocouples | Glass-braid K-type thermocouples, 30-36 AWG, 10 pieces | Amazon / Omega | - | $3.00 | 10 | $30.00 | recalled; K10 C7 ($2-6 each); build plan 'order the Rev B long-lead items' |  |
| RB-29 | Dummy cells for the two Rev B heads | Aluminium 18 x 65 mm slug with a thermocouple taped on (never a dead or discharged Li-ion cell) | own / makerspace scrap | - | $5.00 | 2 | $10.00 | recalled; K11 13.3; lead 12.1 item 5 (S1) |  |
| RB-30 | Stepped basket, second iteration, 2 sets | As RA-53, with the changes from the Rev A fog test | SendCutSend | - | $45.00 | 2 | $90.00 | part web-confirmed, price unverified; P04 s2; CAD V4 |  |
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $750.50 | unverified (K12 4.4) |  |
|  | **Rev B total (required)** |  |  |  |  |  | **$3,238.92** | optional extra $352.00 |  |

*(table `proto_Rev_B`)*

**Safety, Rev B.**
- **Polycarbonate dome** (K10, spec 4.4).
  - Use it only with the fan running, on induction or electric (never gas), with the pan at or below 230 °C, and never unattended.
  - With the fan off it reaches 120 to 140 °C and sags. So never use it for S2 (fan-off) or S3 (fire), and never for thermal sign-off.
  - The dome temperatures of the fixed geometry come from simulation and the coupled final CFD is still running. Until a measurement exists, the first hot run on the PC dome uses a 180 °C pan with thermocouples on the dome; stop if the PC passes 110 °C anywhere (`docs/build_and_test_plan.md` section 1).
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
| Gate 0 | $348 | $280 | $32 | **$660** | $100 |
| Rev A | $734 | $535 | $0 | **$1,269** | $145 |
| Rev B | $2,433 | $55 | $750 | **$3,239** | $352 |
| Overall | $3,516 | $870 | $782 | **$5,168** | $597 |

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
- RB-04 and RB-27: the JLC head boards, deck boards and flexes, once the schematic and layout are done.

**Against the spec's budget.** Spec D1 4.4 budgets about $550 of parts plus $250 of instruments for Gate 0 and Rev A, and $1,300 to $1,600 for Rev B. The list comes to $5,168. Against D1's budget, the difference is in:
- import duty on China parcels (about $780), which the spec leaves out;
- a full instrument and safety kit (about $870 of reusable items: the Delta blower, two loggers, the fog machine, the gas-test kit);
- two glass-sample lots (lead D2);
- two printed Rev B sets, the Rev B fan route (lead 9.7: wheels, outrunner and ESC sets, taller caps: $192 before duty) and the deck boards;
- two cell types (lead D7).

---

## 4. Production BOM by sub-assembly

Source: the D4 parts, as CAD V4 builds them (lead 12.2 item 10). Each line starts from the spec D1 4.1 price of the part it replaces; the lead's binding changes are priced on top (table `bom_changes` below). Costs are ex-works component prices in USD, before scrap, labour and the contract manufacturer's overhead (those are added in section 5).
- All spec D1 line prices are **recalled** (spec D1 4.1 on the K12 method). Every change on top of them is **unverified**. None is quoted.
- The 5k column is interpolated (power law between 1k and 10k).
- Masses are CAD V4 (`cad/out_v4/mass_table.json`). They are estimates until weighed. The deck board of `docs/electronics.md` B6 is not in CAD V4 (section 11).
- Line numbers follow spec 4.1 (2a is the rim trim band).

How to read this table: one row per part. "D3 $ @1k" is the D3 price of the line; the D4 columns carry sections 10 to 12.

| Sub-assembly | # | Part (D4, CAD V4) | Material / process | Mass g (CAD V4) | Spec D1 price @1k | D3 $ @1k | D4 $ @1k | D4 $ @5k (interp.) | D4 $ @10k | K12 line @1k |
|---|---|---|---|---|---|---|---|---|---|---|
| Dome | 1 | Dome glass Ø280 x 3.0 mm, R 172 (66 mm rise), Ø92 polished hole, graphite frit bands (20 mm at the hole, 8 mm at the edge); no hole ring (lead 12.2 item 6) | Tempered soda-lime float; cut, edge, drill, frit, bend on a stock high-dome form, temper | 542 | $3.20 | $3.35 | $3.35 | $2.75 | $2.52 | 3.50 (300 mm x 4 mm) |
| Dome | 2 | Stepped rim, 4 seats for 10-12.5 in pans on one seat plane (r 126-166; the 10 in seal fin about 7 mm longer), platinum silicone 55A, heat-stabilised, warm grey | Compression moulded, post-cured; moulded bead for the trim band | 108 | $1.90 | $2.35 | $2.69 | $2.17 | $1.98 | 2.70 (200 g rim) |
| Dome | 2a | Rim trim band, brushed 304, 0.3 mm x 5 mm flat ring r 157.4-162.4 (baseline; not fitted in the all-silicone fallback) | Edgewise-roll the strip, butt-weld, flatten, brush; held by a rolled edge over the rim's moulded bead, no adhesive (lead 9.8) | 12 | $0.00 | $1.20 | $0.90 | $0.68 | $0.60 | none |
| Hub and nut | 3 | Hub (flange r 54, R3 rounds at the step and the turn into the annulus), PPS-GF40 food-contact grade | Injection, slides for the external thread | 31 | $1.10 | $1.13 | $1.08 | $0.82 | $0.73 | 2.60 for collar + clamp ring (304) |
| Hub and nut | 4 | Clamp nut + 6 posts (landing on the cartridge cap at r 58) + locking tab, PPS-GF40 | Injection, unscrewing core | 24 | $0.70 | $0.79 | $0.81 | $0.60 | $0.53 | (in line 3) |
| Hub and nut | 5 | Glass gaskets G1, G2, LSR 50A, 1.5-2 mm thick (lead 9.8; CAD V4 draws 1.2 mm); no check-skirt (lead 9.2) | LSR moulding | 9 | $0.45 | $0.37 | $0.37 | $0.28 | $0.25 | 1.00 (gasket set) |
| Basket | 6 | Stepped basket, 304, 0.35 mm: solid drum Ø148 with a rolled rim and hooks, solid flange r 50-74 falling 1 mm outward, perforated cone r 50-41 at 38 degrees (R1.5 T2.0, 717 holes, 12.67 cm2 open), solid dish Ø82, welded ledge ring for the cartridge seal | Draw, restrike, trim, curl, form hooks; laser-perforate the cone after forming; weld the ledge; bead-blast, electropolish, passivate (lead 9.8; table basket_elements) | 61 | $2.40 | $2.35 | $3.88 | $3.29 | $3.06 | 2.90 (basket) |
| Basket | 7 | Flame-trap sleeve, 2 x 40-mesh 304 (0.18 mm wire), a cone ring fixed inside the perforated cone (mesh face 28.7 cm2) | Cut the sector, roll to a cone, seam-weld, tack inside the cone | 5 | $0.70 | $0.60 | $0.54 | $0.42 | $0.38 | 0.70 (mesh pad) |
| Cartridge | 8 | Cartridge, fitted: flat mini-pleat disc (Ø138 field in a Ø146 comb frame sealing on the basket ledge, 10 mm pleats, about 0.108 m2) potted to an ember-orange cap with a nozzle lip at r 76 and 12 ribs, flared chimney mouth; honeycomb Ø66 x 22; LSR seals G4, G5; magnet; pouch | Filter OEM: pleat, load into the comb frame, cut round, pot to the cap skirt (PU or silicone, 140 C or more), insert honeycomb, 2K seals, check the rib height | 84 | $2.40 | $2.83 | $2.95 | $2.32 | $2.09 | 1.80 each (two-cartridge line 3.60) |
| Puck | 9 | Lower drum: deck, skirt to the bottom edge, bellmouth, sharp seam lower lip; hooks; PBT-GF30 V-0 (PPS-GF40 if tests A3/S2 require it), hooks black PPS | Injection; the lip edge on the parting line | 38 | $0.90 | $0.84 | $1.01 | $0.77 | $0.69 | (6-part plastics set 4.60) |
| Puck | 10 | Drum cap band (R4 edge, seam upper wall at 30 degrees, 4 recessed struts, motor boss), PBT-GF20 V-0; matte-black seam passage and struts | Injection, VDI 24-27 texture, lifters for the leaning struts; masked matte-black spray in the seam | 31 | $0.90 | $1.12 | $1.13 | $0.86 | $0.76 | (in plastics set) |
| Puck | 13 | Inlet guard (304, 0.5 mm perforated) + PET felt liners | Pierce; die-cut | 10 | $0.45 | $0.45 | $0.45 | $0.34 | $0.30 | none |
| Fan | 14 | Fan: Ø80 backward-curved wheel + outer-rotor 5 V BLDC, balanced G2.5, rated 120 C continuous (lead 9.4); acceptance points to come from the D4 system model | Fan OEM, custom wheel tool | 32 | $4.50 | $4.50 | $4.50 | $3.55 | $3.20 | 4.00 (75-85 mm BLDC) |
| Grip head | 11 | Head shell, neck, service top cap, PBT V-0 (battery access still open, spec Issue 12) | Injection, family tool | 19 | $1.20 | $1.12 | $1.12 | $0.84 | $0.74 | (in plastics set) |
| Grip head | 12 | Halo light guide, three segments with black dividers (material and flammability class open, lead 9.8) + floating cap (PBT) | Injection, polished tool | 4 | $0.50 | $0.50 | $0.50 | $0.39 | $0.35 | 0.47 (light pipe) |
| Electronics | 16 | PCBA: head board Ø66 4-layer in two halves (charger with the fold-back ISET resistor and FET, 24-32-pin MCU, battery-rail switch with soft start, 12 white + 6 amber + 3 red LEDs, no accelerometer) and a deck board in the drum (boost, driver, shunt and amplifier, Hall switch; every part rated 125 C ambient); coated, programmed, tested | SMT on two boards; acrylic or silicone coat (head), silicone coat (deck); flash, test | 9 | $6.80 | $6.65 | $7.58 | $6.10 | $5.55 | 3.60 (2-layer, Chinese parts) |
| Electronics | 17 | Flex through the neck for the 2.6 A battery rail (3 mm traces at 1 oz or 1.5 mm at 2 oz, adhesiveless polyimide, soldered at the deck end), glass-bead exhaust NTC, 170 C NC thermostat, grommets, screws, inserts, USB-C receptacle, G3 seal | Purchased | 11 | $1.00 | $1.00 | $1.25 | $0.98 | $0.88 | 0.95 (hardware, wiring, NTC leads) |
| Cell pack | 15 | Cell pack: 18650 3.0 Ah 30Q class (75 C discharge), protection 5 A or more, 72-77 C resettable TCO, NTC (the cell sensor for the 52 / 48 C step-up), 5 A fuse, keyed latching connector rated 3 A or more (not JST-PH) | Pack house, UN 38.3 + IEC 62133-2 | 50 | $3.80 | $3.92 | $3.92 | $3.32 | $3.09 | 2.70 (cell + TCO, no pack) |
| Packaging | 18 | Kraft box for a Ø332 lid 135 mm tall overall (CAD V4), pulp cradle (glass rim-supported), manual, 0.5 m USB-C cable | Print and pack vendor | - | $2.80 | $3.00 | $3.00 | $2.45 | $2.25 | 2.90 + cable 0.65 |
| **Total** |  | **Materials, D4 (spec D1 4.1 prices + lead sections 3, 8, 9 and 10 to 12)** |  | **1,079** (+465 packaging) | **$35.70** | **$38.07** | **$41.03** | **$32.92** | **$29.95** | 36.40 (K12 base V2) |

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
| Lead sections 10 to 12, CAD V4 (D4) | 2 | Lead 10.2 item 1: one seat plane for all four pans, the 10 in seal fin about 7 mm longer; silicone 108 g in CAD V4 against 94 g | unverified; priced by weight (K12 3.4) | $0.34 | $0.25 |
| Lead sections 10 to 12, CAD V4 (D4) | 2a | CAD V4 (lead 10.6): trim band 5 mm wide instead of about 19 mm (12 g against 45 g of steel); the roll, weld, flatten and brush steps stay | unverified; about a quarter of the steel and of the brushed area | -$0.30 | -$0.20 |
| Lead sections 10 to 12, CAD V4 (D4) | 3 | CAD V4: hub flange r 54 (was 56) with R3 rounds; 31 g against 34 g | unverified; plastics by weight | -$0.05 | -$0.04 |
| Lead sections 10 to 12, CAD V4 (D4) | 4 | CAD V4: nut 24 g against 23 g | unverified; plastics by weight | $0.02 | $0.01 |
| Lead sections 10 to 12, CAD V4 (D4) | 6 | Lead 12.2 items 1-3: stepped basket (solid drum, sloped flange, perforated 38-degree cone, dish) in 0.35 mm 304, R1.5 T2.0 holes perforated after forming, welded ledge ring; re-costed by process step (table basket_elements) | unverified build-up on K12 3.3 rates; see basket_elements and basket_routes | $1.53 | $1.39 |
| Lead sections 10 to 12, CAD V4 (D4) | 7 | Lead 12.2 item 2: the 2 x 40-mesh sleeve becomes a cone ring inside the cone (5 g against 9 g of mesh) | unverified; see basket_elements | -$0.06 | -$0.01 |
| Lead sections 10 to 12, CAD V4 (D4) | 8 | Lead 10.2 items 3-5, 12.2 item 4: Ø146 frame sealing on a ledge, Ø138 field, nozzle lip with 12 ribs, flared chimney mouth (table cartridge_elements, D4 column) | unverified build-up; see cartridge_elements | $0.12 | $0.09 |
| Lead sections 10 to 12, CAD V4 (D4) | 9 | Lead 10.3, 12.1 item 1: the lower drum carries the skirt to the bottom edge and the sharp seam lower lip; 38 g against 26 g | unverified; plastics by weight | $0.17 | $0.13 |
| Lead sections 10 to 12, CAD V4 (D4) | 10 | Lead 10.3, 12.1 item 1: drum cap band with the 30-degree seam's upper wall and 4 struts; 31 g against 41 g | unverified; plastics by weight | -$0.14 | -$0.10 |
| Lead sections 10 to 12, CAD V4 (D4) | 10 | Lead 12.1 item 1: matte-black seam passage walls and struts, by masked spray on both drum parts (D3 left the colour split open, spec Issue 13) | unverified; two-shot moulding would add about $6-8k of tooling instead (est.) | $0.15 | $0.10 |
| Lead sections 10 to 12, CAD V4 (D4) | 16 | Lead 12.1 item 5: deck board in the drum, a second small 2-layer board (high-Tg FR-4, ENIG) with its own SMT set-up, silicone coat and test; the boost, inductor, driver, shunt and amplifier move to it (no new chips) | unverified (K08 7.1: 2-layer board $0.35-0.70 for 30 cm2, coat $0.20-0.60, assembly and test $0.90-2.00 a board; scaled) | $0.55 | $0.37 |
| Lead sections 10 to 12, CAD V4 (D4) | 16 | Lead 12.1 item 5 (c), electronics.md Issue 35: 125 C ambient grades on the deck board: AEC-Q200 inductor, X7S/X8R capacitors, -Q1 current-sense amplifier, 125 C micropower Hall switch (none confirmed) | unverified; boost and driver kept as TPS61022 / DRV10964 class (risk in cost_risks) | $0.33 | $0.24 |
| Lead sections 10 to 12, CAD V4 (D4) | 16 | Lead 12.1 item 5: soft start on the battery-rail switch (RC, gate FET, pull-downs); second ISET resistor and N-MOSFET for the charge fold-back | recalled (electronics.md B3: fold-back parts $0.01-0.02) | $0.05 | $0.04 |
| Lead sections 10 to 12, CAD V4 (D4) | 17 | Lead 12.1 item 5: flex for the 2.6 A battery rail, 3 mm power traces at 1 oz (or 1.5 mm at 2 oz), adhesiveless polyimide, stiffeners, soldered at both ends instead of ZIF connectors | unverified; a head-end connector with 3 A power contacts adds about $0.15 | $0.25 | $0.18 |
|  |  | **Subtotal, lead sections 10 to 12, CAD V4 (D4)** |  | **$2.96** | **$2.45** |
| **D4 materials** |  |  |  | **$41.03** | **$29.95** |

*(table `bom_changes`; statuses as in the script)*

- **Lead section 3 (controls)** takes the accelerometer out of the baseline: -$0.50 at 1k.
- **Lead section 8 (geometry)** adds **$2.11 at 1k and $1.48 at 10k**. Moulded plastic parts whose mass differs from D1's are re-priced at about $0.013 per gram at 1k (resin plus cycle time; unverified).
- **Lead section 9 (rulings)** adds **$0.76 at 1k and $0.57 at 10k** (the flat mini-pleat cartridge, the fan-supply switch, red LEDs, the 3 A pack connector, the nut with posts and a locking tab, the flat-tray basket, the deleted check-skirt).
- **Lead sections 10 to 12 and CAD V4** add **$2.96 at 1k and $2.45 at 10k**. Section 4.1 takes them part by part.
- **MCU (lead 9.6: 24 to 32 pins).** The ATtiny3217 in the spec's board is a 24-pin part [recalled], so the baseline price does not change. If the signal count (about 19 signals before the LEDs, `docs/electronics.md` B2.6) forces a 28- or 32-pin part of the same class, expect about the same price [unverified].
- **Temperatures (lead 9.4).** Hot-side parts rated 120 °C continuous are already the spec's materials (PPS hub and nut, PBT lower drum, PP-GF30 cap, potting rated 140 °C or more). If tests A3 or S2 force the lower drum to PPS-GF40, that is a later cost change.

### 4.1 What sections 10 to 12 changed, part by part

How to read this table: for every part the decision record or CAD V4 changed, what the D3 model assumed, what CAD V4 builds, the D3 and D4 prices and the tooling step. Status words as in the start section.

| Line | Part | What the D3 model assumed | As built (CAD V4; lead 10 to 12) | D3 $ @1k | D4 $ @1k / @5k / @10k | Tooling | Status |
|---|---|---|---|---|---|---|---|
| 1 | Dome glass | Glass with a 12 mm frit band at the hole | Frit band 20 mm at the hole (r 46-66), 8 mm at the edge; no hole ring in production glass (lead 12.2 item 6) | $3.35 | $3.35 / $2.75 / $2.52 | $2k, unchanged | no change (same print pass) |
| 2 | Stepped rim | Rim on stepped seat planes, 94 g | One seat plane at z -73 for all four pans; the 10 in seal fin about 7 mm longer (tapered 2.4 to 1.2 mm); 108 g | $2.35 | $2.69 / $2.17 / $1.98 | $3.5k, unchanged | unverified (by weight) |
| 2a | Rim trim band | Trim band 0.3 x about 19 mm, about Ø300, 45 g | Flat ring 0.3 x 5 mm, r 157.4-162.4, 12 g | $1.20 | $0.90 / $0.68 / $0.60 | $2.5k, unchanged (edgewise roller instead of a roll-form die) | unverified |
| 3 | Hub | Hub 34 g | Hub flange r 54 (was 56), R3 rounds at the step and the turn into the annulus; 31 g | $1.13 | $1.08 / $0.82 / $0.73 | $11k hub + nut tool, unchanged | unverified (by weight) |
| 4 | Clamp nut + posts | Nut 23 g | Same nut; 24 g | $0.79 | $0.81 / $0.60 / $0.53 | in the hub + nut tool | unverified (by weight) |
| 6 | Stepped basket Ø148 | Ø148 cup, flat tray with a 2 mm lip, 11.5 mm perforated band, 55 g | Solid drum Ø148, flange r 50-74 falling 1 mm, cone r 50-41 at 38 degrees with 717 holes R1.5 T2.0 (12.67 cm2 open), dish Ø82, welded ledge ring; 0.35 mm 304, 61 g | $2.35 | $3.88 / $3.29 / $3.06 | $9k to $9.5k (restrike die, laser and ledge fixtures) | unverified (process build-up, basket_elements) |
| 7 | Flame-trap sleeve (cone) | Cylindrical 2 x 40-mesh band, 11.5 mm, 9 g | 2 x 40-mesh cone ring inside the cone (mesh face 28.7 cm2), 5 g | $0.60 | $0.54 / $0.42 / $0.38 | $1k, unchanged (cone fixture) | unverified |
| 8 | Cartridge (flat disc, fitted) | Ø132 field in a Ø140 frame, cap to r 74, 83 g | Ø138 field (0.108 m2 net) in a Ø146 frame sealing on the basket ledge; cap lip at r 76 with 12 ribs (2.0 mm nozzle); flared chimney mouth; 84 g | $2.83 | $2.95 / $2.32 / $2.09 | $7k to $8k (cartridge family tool) | unverified (element build-up) |
| 9 | Lower drum (deck, skirt, seam lip) | Deck + skirt + bellmouth, 26 g | Lower drum: deck, skirt to the bottom edge, bellmouth, sharp seam lower lip (1.5 mm wall, edge radius 0.2 mm or less); 38 g | $0.84 | $1.01 / $0.77 / $0.69 | $8k to $9.5k (lip edge on the parting line, no slide) | unverified (by weight) |
| 10 | Drum cap band (seam, struts) | Upper shell with the reveal and 8 struts, 41 g | Drum cap band: R4 edge, seam upper wall at 30 degrees, 4 recessed struts 1.2 mm wide leaning 30 degrees, matte-black seam passage; 31 g | $1.12 | $1.13 / $0.86 / $0.76 | $8k to $9k (4 lifters for the leaning struts), plus $0.5k masking fixtures | unverified |
| 16 | PCBA (head + deck boards) | One Ø66 board: charger, MCU, LEDs, boost, driver, load switch in the fan supply | Head board (charger with fold-back, MCU, LEDs, battery-rail switch with soft start) and a deck board in the drum (boost, driver, current sense, Hall; 125 C ambient parts) | $6.65 | $7.58 / $6.10 / $5.55 | EOL fixtures $3k to $3.5k | unverified (125 C parts not confirmed) |
| 17 | Flex, sensors, thermostat, fixings | Harness with a signal flex on ZIF connectors | Flex carrying the switched battery rail (2.6 A): 3 mm traces at 1 oz, adhesiveless polyimide, soldered at both ends | $1.00 | $1.25 / $0.98 / $0.88 | none | unverified |
| 14 | Fan (wheel + motor) | Fan at the D3 duty points | Same wheel and motor; the D4 system model sets the new pressure points | $4.50 | $4.50 / $3.55 / $3.20 | $5k + $3k, unchanged | no change until the D4 model lands |
| 18 | Packaging + cable | Box for a lid 138.6 mm overall (CAD v3) | Lid 135.3 mm overall and 1,079 g (CAD V4) | $3.00 | $3.00 / $2.45 / $2.25 | $2.5k, unchanged | no change (the D3 box still fits; billing weight unchanged) |

*(table `d4_parts`)*

**Reasoning, part by part.**
- **Stepped basket (line 6), the largest change.** It is re-costed step by step from K12's own process rates (section 4.2). The 717 holes in a sloped cone cannot be punched by an ordinary flat die after forming. The CAD V4 supplier notes ask for the holes to be cut **after** forming (laser or rotary / 5-axis), or in the flat blank only if the supplier shows that holes near the bends stay within tolerance. **This document costs the first route:** about 87 s of rotary-laser time a basket ($1.20 at 1k before the supplier's margin). K12 warned against exactly this kind of feature ("do not specify a field of small round holes in a drawn wall"); the lead chose it for the airflow, and quality comes first. The basket line becomes $3.88 / $3.29 / $3.06 at 1k / 5k / 10k (D3 $2.35 at 1k). How cheap strainers are made, by perforating the flat blank first, would save about $1.37 a basket; section 4.2 lists the routes and section 5.8 what each does to the totals.
- **Flame-trap sleeve (line 7).** The two layers of 40-mesh become a cone ring inside the cone: less mesh (5 g against 9 g), but a conical seam and tack welds on margins only 1 mm wide. Nearly unchanged: $0.54 at 1k (D3 $0.60).
- **Cartridge (line 8).** The Ø138 field needs about 9 % more media, the cap grows to the r 76 lip with 12 ribs and a flared mouth (2.2 g more), and the OEM gauges the rib height that sets the nozzle. $2.95 / $2.09 at 1k / 10k (+$0.12 at 1k). The tooling for the larger cap and the precise ribs is about $1k more (unverified). Section 8 has the element table.
- **Lower drum (line 9).** It now carries the skirt down to the bottom edge, the bellmouth and the sharp seam lower lip: 38 g against 26 g, priced by weight (+$0.17 at 1k). **What it means for the mould:** the drum's outer face and the seam's floor meet at the lip's edge, so that edge can sit on the parting line, where an edge comes out sharp with no machining radius (the ruling asks for 0.2 mm or less, no chamfer). No slide is needed if the drum face has about 1 degree of draft for its VDI 24-27 texture. The tool is deeper and larger: about $1.5k more (unverified).
- **Drum cap band (line 10).** It carries the seam's upper wall at 30 degrees and the four struts. Lighter than D3's upper shell (31 g against 41 g, +$0.01 with the spray below), but **the struts lean 30 degrees along the swirl, so in a straight pull they are undercuts** (they leaned in CAD v3 too; D3 did not cost it): four lifters, about $2k (est.), on a smaller tool, net about $1k more. Straight struts would save the lifters; that is the lead's call (section 11). Two parts make the seam, so the 30-degree passage itself needs no slide. **Matte-black seam:** both seam walls and the struts are matte black in a warm-graphite drum (lead 12.1 item 1; spec Issue 13). The cost carries a masked spray ($0.15 at 1k, est.) and $0.5k of masking fixtures; two-shot moulding would cost about $6-8k of tooling instead (est.).
- **Electronics (lines 16 and 17).** Section 4.3. The fan's boost, driver and current sense leave the head for a deck board in the drum (lead 12.1 item 5): no new chips, but a second board with its own set-up, silicone coat and test (+$0.93 for line 16 with the 125 °C grades and the small parts), and a flex that carries 2.6 A (+$0.25 for line 17).
- **Rim and trim (lines 2 and 2a).** One seat plane makes the 10 in seal fin about 7 mm longer: the rim is 108 g against 94 g, priced by weight (+$0.34). The trim band is now a 5 mm flat ring of 12 g instead of a 19 mm band of 45 g (-$0.30): a quarter of the steel and of the brushed area, the same roll, weld and brush steps.
- **Hub and nut (lines 3 and 4).** CAD V4's hub flange is smaller (r 54) with R3 rounds; by weight, a few cents less.
- **Glass (line 1).** The frit band round the hole is now 20 mm wide (r 46 to 66) for the same print pass, and there is no hole ring: no change.
- **Mass and freight.** CAD V4's lid is 1,079 g (D3 1,098 g), 135 mm tall overall (D3 138.6 mm). Sea freight is charged by volume, and the D3 box (about 34 × 34 × 14.5 cm) still fits. The parcel is billed by the box's size or, for USPS Ground Advantage, rounded up to the next pound of actual weight; the 18 g lighter lid stays in the same pound (carrier rules recalled, K12 4.1). So freight and postage do not change (estimates as in `assumptions`).
- **Fan (line 14).** Same wheel and motor at the same price. The D4 system model will set its new pressure points; if they call for a stronger motor, the fan price moves then.

### 4.2 The stepped basket, step by step

How to read this table: each forming, cutting and finishing step for one basket at 1k and 10k, then the supplier's margin and the line price. K12 3.3.2 gives the reference rates at 5k.

| Line | Step | $ @1k | $ @10k | Basis | Status |
|---|---|---|---|---|---|
| 6 | Coil: 0.35 mm 304 2B, about 100 g gross (a 190 mm square) for the 61 g part | $0.40 | $0.33 | K12 3.3.1: China coil $2.2-3.0/kg at 0.5-0.8 mm; $3.3-4.0/kg assumed for 0.35 mm | unverified |
| 6 | Blank and draw: one draw (blank about Ø186 on the Ø148 drum, ratio about 1.26, 24 mm deep) | $0.32 | $0.22 | K12 3.3.2: blank and draw $0.25 at 5k | unverified (recalled rate) |
| 6 | Restrike: the 38-degree cone, the 1 mm flange slope, a flat dish | $0.16 | $0.11 | K12 3.3.2: redraw / size $0.12 at 5k | unverified (recalled rate) |
| 6 | Trim, curl the rim (tube r 0.7), form the hooks | $0.25 | $0.18 | K12 3.3.2: trim and flange $0.15 at 5k, plus the curl | unverified |
| 6 | Perforate the cone after forming: 717 holes Ø1.5 (R1.5 T2.0, 5 rows) on a rotary / 5-axis fiber laser, about 87 s a part (0.1 s a hole plus loading); burrs outside, inside cleaned by the bead-blast | $1.20 | $1.06 | K12 3.3.2: rotary laser $0.45 for 35 s; route per the CAD V4 supplier notes (alternatives in basket_routes) | unverified |
| 6 | Ledge ring r 72.6-73.65, 0.4 mm: butt-welded flat ring, laser-stitched inside the drum at z -31.05 (the cartridge sealing face) | $0.25 | $0.17 | estimate; a rolled-in bead could replace the ring (ask the stamping house) | unverified |
| 6 | Finish in the lead 9.8 order: bead-blast, weld, electropolish, passivate | $0.40 | $0.30 | K12 3.3.6: passivation $0.10; electropolish +$0.15-0.40 | unverified (recalled band) |
| 6 | Inspect (hole count by camera, flange flatness, ledge) and pack | $0.12 | $0.08 | K12 3.3.2: $0.08 at 5k | unverified (recalled rate) |
| 6 | Supplier margin 25 % | $0.78 | $0.61 | K12 3.3.2 | recalled rate |
| 6 | **Line 6, D4 (stepped basket)** | **$3.88** | **$3.06** | D3 line 6: $2.35 / $1.67 | unverified |
| 7 | Mesh: two layers of 40-mesh 304 cloth (0.18 mm wire), a developed cone sector of about 31 cm2 each plus nesting waste | $0.10 | $0.07 | about $11/m2 for China cloth assumed (P04's retail sheet is about 15 times that) | unverified |
| 7 | Cut the sector, roll it into a cone, seam-weld | $0.15 | $0.10 | estimate | unverified |
| 7 | Fit inside the cone; tack-weld at the solid margins above and below the holes, before electropolishing | $0.18 | $0.13 | estimate | unverified |
| 7 | Supplier margin 25 % | $0.11 | $0.08 | K12 3.3.2 | recalled rate |
| 7 | **Line 7, D4 (cone sleeve)** | **$0.54** | **$0.38** | D3 line 7: $0.60 / $0.39 | unverified |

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

- **Costed: route A.** It follows the supplier notes and gives true holes on the cone with the burr on the outside. Its price rests on the laser time per hole: with a scanner head about 0.1 s a hole, with a plain 5-axis head about 0.2 s ($1.25 more a basket).
- **Most likely to be cheaper: route B.** Cheap tea and sink strainers are made from sheet that is perforated before it is formed. Here the holes run to within 1 mm of two bends and the webs are 0.5 mm, so the holes near the bends may distort and the webs may crack. The supplier must show measured holes before this route is accepted (supplier notes). It saves about $1.10 (flat-bed laser) to $1.37 (a perforating die) a basket.
- **Route C** (a cam die after forming) gives true holes and a low piece price, but its tooling does not pay back within the first campaign.
- **Route D** (a three-piece basket) is listed only to be ruled out: it puts two seams and their crevices into the grease path of a dishwasher part.

### 4.3 Electronics: the head and deck boards

How to read this table: the parts that lead 12.1 item 5 moved or added, with the price class and status that `docs/electronics.md` revision 3 Part B gives them, and where each is in this cost.

| Part (electronics.md revision 3, Part B) | Board | Price class at 1k (B3) | Status | In this cost as |
|---|---|---|---|---|
| 5 V boost TPS61022 (moves to the deck board) | deck | about $0.86 (LCSC) | web (P03); 125 C ambient not confirmed (Issue 35) | existing part, moved; grade risk in cost_risks |
| 1 uH inductor, 6-9 A saturation, 150 C (AEC-Q200) or at least 125 C | deck | K08: $0.10-0.25 | recalled | grade uplift in the 125 C row |
| Output 3 x 22 uF and input 2 x 22 uF, X7S or X8R | deck | not in B3 | recalled | grade uplift in the 125 C row |
| Motor driver, DRV10964 class (ambient to about 125 C) | deck | about $0.5-1.2 | specs web, price recalled | existing part, moved; a -Q1 grade is in the high case |
| Current sense: 20 mOhm shunt + INA180-Q1-class amplifier | deck | K08: $0.06-0.30 | recalled | existing; -Q1 uplift in the 125 C row |
| Hall switch, micropower omnipolar, 125 C ambient | deck | about $0.06-0.25 (a 125 C part may cost more) | recalled; part not chosen | uplift in the 125 C row; if none exists, power it from an MCU pin (no BOM cost) |
| Deck board itself: small 2-layer, high-Tg FR-4 (Tg 170 C or more), ENIG, silicone coat | deck | not costed in B3 | unverified | new row: deck board |
| Battery-rail switch: P-MOSFET 10 mOhm or less at -2.5 V, 20 V, 6 A, soft start (lead 12.1 a: accepted) | head | about $0.10-0.35 | recalled; part not chosen | D3 switch allowance ($0.25) kept; soft start in its own row |
| Charge fold-back: second ISET resistor (1.78 k) + small N-MOSFET | head | about $0.01-0.02 | recalled | row with the soft start |
| Cell temperature sensing: pack NTC (MCU) and the charger's TS NTC under the cell (B about 4,250 K) | head / pack | already in lines 15 and 16 | recalled | no change: firmware 0.4 uses the existing pack NTC |
| Flex through the neck: VBAT_SW and GND for 2.6 A, signals; soldered at the deck end | neck | not costed in B3 | unverified | new row: flex |

*(table `electronics_d4`)*

- **The split.** The head board keeps the cell and its protection, the charger, the MCU, the halo LEDs and the button, plus the battery-rail switch with soft start (the "true off" switch of lead 9.6, placed at the head end by lead 12.1 item 5 (a)) and the second ISET resistor and FET for the charge fold-back (0.5 A above 38 °C). The deck board in the drum carries the 5 V boost, its inductor and capacitors, the motor driver, the shunt and amplifier, and the Hall switch. The PCBA line becomes $7.58 at 1k (D3 $6.65).
- **125 °C parts.** A hot-lid wake can start the fan while the deck is still at 100 to 110 °C, so every deck-board part must run at 125 °C ambient (lead 12.1 item 5 (c), electronics Issue 35). **None is confirmed yet.** The cost carries the grade uplift of the inductor, the capacitors, the amplifier and the Hall switch ($0.33 at 1k, unverified). If the TPS61022 boost and the DRV10964-class driver cannot be shown to work at 125 °C, an automotive-class boost and a -Q1 driver add about $1.00 at 1k ($0.75 at 10k); section 5.8 shows the effect. The cost-down step that deletes the boost (a motor wound for one cell) would also remove the least certain of these parts.
- **The flex.** It carries the switched battery rail and its return, up to 2.6 A: 3 mm traces at 1 oz (or 1.5 mm at 2 oz), adhesiveless polyimide, stiffeners, soldered at the deck end; a ZIF connector cannot carry the power pair. Soldering it at the head end too is the costed route; a head-end connector with 3 A power contacts would add about $0.15.
- **Cell temperature sensing** needs no new part: firmware 0.4's step-up reads the pack's own NTC, and the charger's TS thermistor was already on the board (its B value of about 4,250 K is a specification, not a price).
- **Not costed: the board design itself** (schematic capture and layout of two boards and a flex). It is engineering work, as it was in D3.

**Mass.** The lid comes to **1,079 g** with the CAD V4 parts: 21 g under the 1,100 g target and 41 g under the 1,120 g hard limit (lead 10.6, 12.2 item 8). The all-silicone rim gives 1,069 g. The 1.5 to 2 mm glass gaskets of lead 9.8 add about 2 to 6 g that CAD V4 does not yet carry (it draws 1.2 mm), and the deck board (not in CAD) a few grams more. With 3.2 mm glass and the trim band it would be about 1,115 g (est.).

**Where a web price anchors a line** (all from the P-reports; none is a quote for our part):
- Glass: stock 30 cm lids sell at $1.10 to 1.30, and silicone-rim lids at $1.60 to 3.00 FOB (P04). A custom hole has not been quoted.
- Fan: catalog 7530 blowers are $9.75 to 10.21 at 200 to 600 pieces (P01). That is about twice the custom-fan line, which is why the spec picks a custom fan.
- Honeycomb: $1 to 2 per 100 × 100 × 50 mm block at volume (P02). Our Ø66 × 22 mm plug is about 15 % of a block.
- Cartridge: round H13 + carbon discs (100 × 20 mm) are catalogue items at a $2.98 to 4.50 listing band at MOQ 100 (P02). The D4 disc ($2.95 at 1k) sits at the low end of that band at ten times the quantity.
- PCBA chips: BQ24075 $0.47 to 0.56, TPS61022 $0.86, ATtiny3217 $0.97 to 1.02 at 1k (P03).
- Magnets: N42SH $0.35 at 25k (P04).

How to read this table: the BOM summed by sub-assembly at 1k and 10k, with the pilot routes of section 5.2.

| Sub-assembly | Mass g | $ @1k | $ @10k | Share of cost @1k | $ @50 (pilot route) | $ @300 (pilot route) |
|---|---|---|---|---|---|---|
| Dome | 662 | $6.94 | $5.10 | 17 % | $37.60 | $19.10 |
| Hub and nut | 63 | $2.26 | $1.51 | 6 % | $60.70 | $9.30 |
| Basket | 66 | $4.42 | $3.44 | 11 % | $21.50 | $12.20 |
| Cartridge | 84 | $2.95 | $2.09 | 7 % | $9.90 | $5.50 |
| Puck | 79 | $2.59 | $1.75 | 6 % | $25.50 | $19.00 |
| Fan | 32 | $4.50 | $3.20 | 11 % | $17.00 | $14.00 |
| Grip head | 24 | $1.62 | $1.09 | 4 % | $21.60 | $16.50 |
| Electronics | 20 | $8.83 | $6.43 | 22 % | $30.00 | $15.40 |
| Cell pack | 50 | $3.92 | $3.09 | 10 % | $15.50 | $6.70 |
| Packaging | (465, not in lid) | $3.00 | $2.25 | 7 % | $8.50 | $5.10 |
| **Total** | **1,079** | **$41.03** | **$29.95** | 100 % | **$247.80** | **$122.80** |

*(table `bom_subassemblies`; the pilot columns are explained in section 5.2)*

**Reading.**
- Electronics, dome, fan and cell are 59 % of the material cost.
- The dome (glass, rim, trim band) is 61 % of the mass.
- K12's rule of thumb: $1 of BOM becomes about $1.28 ex-works and $1.41 to $1.99 landed on its Plan basis. Each $1 of landed cost moves a Kickstarter price floor by about $1.30 and a retail price floor by $1.40 to $2.00 (K12 8). So $1 of BOM saved lowers the retail price floor by about $2 to $4.

**Cost-down path at 10k (spec D1 4.3).** No change to filtration, safety or materials. One step changes: the spec named a CH32V003-class MCU, which comes in 20 pins or fewer [recalled], outside the 24 to 32 pins of lead 9.6 (spec Issue 11). This model takes a low-cost 24- to 32-pin part instead and saves $0.60 rather than $0.85 [unverified; no part chosen]. The PCBA consolidation step now has to come from part count: the two boards stay (lead 12.1).

How to read this table: each step's saving per lid at 10k, then the ex-works and landed cost after all of them.

| Cost-down step at 10k (spec D1 4.3; MCU step changed for lead 9.6; no change to filtration, safety or materials) | Effect |
|---|---|
| Motor wound for one cell + 2-5.5 V sine driver; delete the 5 V boost (and with it the deck board's least certain 125 C part) | -$0.90 |
| Low-cost 24-32-pin MCU instead of the ATtiny3217 class (lead 9.6; unverified saving) | -$0.60 |
| PCBA consolidation: fewer parts on the head and deck boards (the two boards stay, lead 12.1) | -$0.60 |
| Glass second source | -$0.30 |
| Honeycomb second source | -$0.20 |
| Labour $2.20 -> $2.00 (assumed in the spec script, not in the spec table) | -$0.20 |
| **Ex-works at 10k: before -> after** | **$36.34 -> $33.19** |
| Landed after cost-down at 10 % / 25 % / 35 % | $39.10 / $45.61 / $49.95 |

*(table `cost_down`. The spec's $28.2 becomes $33.19 here: the lead's BOM changes add $4.15 at 10k, and the MCU step saves $0.25 less.)*

---

## 5. Cost model at 50 / 300 / 1k / 5k / 10k units

### 5.1 How each volume is built

- **50 units, pilot, no hard tooling.**
  - Hub and nut machined from PPS stock, because they sit in the food zone.
  - Lower drum printed in PPS-CF; cap band and head shells in MJF.
  - The stepped basket spun on a mandrel in a China sheet-metal shop, its cone laser-perforated on a rotary fixture; flat-disc cartridges from an OEM sample run.
  - Head and deck boards JLC-assembled, joined by a JLC flex.
  - Catalog Same Sky 7530 blower in the taller cap of lead 9.7 (+14 mm), so pilot units stand about 14 mm taller than the design, cannot reach the High speed (6 L/s, lead D5) and run louder than the target. It is rated 70 °C and breathes 73 to 78 °C [pending D4 model] exhaust over a 230 °C pan (spec Issue 18), so expect early fan failures: keep spares and tell pilot users. The Rev B printed wheel on a hobby ESC is not a pilot option: its six-step drive whines (P01).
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
| 10 | Drum cap band (seam, struts) | $12.00 | MJF PA12 dyed, coated (priced by volume) [CN] | $9.80 | MJF PA12 dyed, coated [CN] |
| 11 | Head shell, neck, top cap | $11.60 | MJF PA12 dyed, coated (priced by volume) [CN] | $8.50 | MJF PA12 dyed, coated [CN] |
| 12 | Halo light guide + cap | $10.00 | Clear SLA light guide + MJF cap | $8.00 | Same |
| 13 | Inlet guard + felt | $4.00 | Laser-cut sheet + hand-cut felt | $2.00 | Same |
| 14 | Fan (wheel + motor) | $17.00 | Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200) | $14.00 | Same catalog blower at the 200-piece price (P01) |
| 15 | Cell pack | $15.50 | Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced | $6.70 | Pack house small run [CN] |
| 16 | PCBA (head + deck boards) | $16.50 | JLC-assembled head and deck boards, Western ICs, hand-coated (12 V boost on the deck board for the 7530) [CN] | $8.60 | Same boards, 300-off [CN] |
| 17 | Flex, sensors, thermostat, fixings | $13.50 | Catalog parts, JLC flex, hand-made harness | $6.80 | Same, kitted |
| 18 | Packaging + cable | $8.50 | Short-run kraft box, die-cut corrugated insert | $5.10 | Digital short-run box |
|  | **Materials** | **$247.80** | China-bought share 63 % | **$122.80** | China-bought share 61 % |

*(table `pilot_lines`. [CN] means you buy it from China and pay import duty on it. Every pilot price is unverified.)*

A pilot unit costs about $331 at 50 and $160 at 300, landed at 25 %. That is 4.5 and 2.2 times the 1k cost. The largest items at 50 are the machined PPS hub and nut ($58), the printed shells, the spun and laser-cut basket and the sample-lot glass.

K12 shows a "lean" 50-unit route at about $95 to $105 per unit: everything printed in-house, unpaid labour. That route is fine for units you keep. It is not right for units others cook with, because printed parts would sit in the food zone.

### 5.3 Unit cost waterfall (reference tariff 25 %)

How to read this table: one column per volume; each row adds one cost to the lid on its way from the factory to the backer.

| Per unit, USD | 50 (pilot) | 300 (pilot, soft tools) | 1k | 5k | 10k | 10k after cost-down |
|---|---|---|---|---|---|---|
| Materials | $247.80 | $122.80 | $41.03 | $32.92 | $29.95 | $27.35 |
| Scrap / yield | $19.82 | $6.14 | $1.44 | $0.82 | $0.75 | $0.68 |
| Labour (assembly, test, pack) | $16.67 | $10.00 | $3.00 | $2.60 | $2.20 | $2.00 |
| CM overhead and profit (CM route only) | $0.00 | $0.00 | $6.82 | $4.36 | $3.29 | $3.00 |
| Inspection, export handling | $0.00 | $0.00 | $0.50 | $0.18 | $0.15 | $0.15 |
| **Ex-works / bench cost** | $284.29 | $138.94 | $52.79 | $40.88 | $36.34 | $33.19 |
| Freight (sea; pilots: inbound courier) | $8.20 | $2.60 | $5.27 | $2.07 | $1.38 | $1.38 |
| Duty at 25 % (incl. tooling assist) | $38.90 | $18.62 | $15.80 | $12.80 | $11.65 | $10.85 |
| Customs fees (MPF, HMF) | $0.00 | $0.00 | $0.30 | $0.19 | $0.19 | $0.18 |
| **Landed, 25 % (S2)** | $331.39 | $160.16 | $74.16 | $55.94 | $49.56 | $45.61 |
| Fulfilment (3PL + postage; pilots self-ship) | $11.75 | $11.75 | $15.61 | $15.61 | $15.61 | $15.61 |
| Replacement / warranty reserve (4 %) | $13.73 | $6.88 | $3.59 | $2.86 | $2.61 | $2.45 |
| **Delivered cost per unit, 25 %** | $356.86 | $178.79 | $93.36 | $74.41 | $67.78 | $63.67 |

*(table `waterfall_ref`. For the pilots, "freight" is inbound courier on China parts and duty applies to China-bought parts only. Freight and fulfilment include the larger box that lead section 8 implies; see `assumptions`.)*

**About the duty line.** The duty includes the "tooling assist": moulds and dies you pay for and the factory uses count as part of the goods' value for duty (K12 4.5). The model spreads $99,000 over 10,000 units, which adds $9.90 per unit to the customs value (D3 $9.40). If customs required it all to be charged on a first 1,000-unit shipment, duty would rise by about $22 per unit at 25 %. Agree the spreading method with your customs broker before the first entry.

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
| S1 (10 %) | $308.05 | $148.99 | $64.68 | $48.26 | $42.57 | $39.10 |
| S2 (25 %) | $331.39 | $160.16 | $74.16 | $55.94 | $49.56 | $45.61 |
| S3 (35 %) | $346.95 | $167.61 | $80.48 | $61.06 | $54.22 | $49.95 |
| S4 (55 %) | $378.07 | $182.51 | $93.12 | $71.30 | $63.54 | $58.63 |
| S2 + K12 Plan premium (+11 % ex-works) | - | - | $81.46 | $61.58 | $54.57 | $50.19 |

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

| Quantity | Spec D1 4.3 | This model (D4) | Why different |
|---|---|---|---|
| Ex-works 1k | $46.4 | $52.79 | BOM: lead s3 -$0.50, s8 $2.11, s9 $0.76, s10-12 $2.96 |
| Ex-works 10k | $31.7 | $36.34 | BOM: lead s3 -$0.35, s8 $1.48, s9 $0.57, s10-12 $2.45 |
| Landed 1k, 10 % | $56 | $64.68 | BOM as above; bigger box (freight $5.27 vs $4.55); assist $9.90/unit vs spec $4.00 |
| Landed 1k, 35 % | $69 | $80.48 | same |
| Landed 10k, 10 % | $36 | $42.57 | BOM as above; freight $1.38 vs $1.19; assist $9.90/unit vs spec $0.80 |
| Landed 10k, 35 % | $45 | $54.22 | same |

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
| Fulfilment per order (3PL pick/pack, postage, receiving, storage) | $15.61 | K12 5.1 nominal 3.25 + 10.25 + 0.30 + 0.90 [LOW]; + $0.75 postage and +18 % storage for the larger lead-s8 box [unverified] |
| Sea freight per unit at 1k / 5k / 10k | $5.27 / $2.07 / $1.38 | K12 4.2 volume part x 1.18 for the larger box + fixed fees [LOW] |
| Pilot units shipped by the founder | $11.75 | K12 5.1 [MED] |
| Crowdfunding platform + payment + dropped pledges | 9.5 % of pledge and shipping + $0.20 | K12 5.3 (5 % + 3 % + $0.20 + 1.5 %) |
| Pledge manager | 1 % of pledge | K12 5.3 [LOW] |
| Replacement and warranty reserve, crowdfunding | 4 % of units at landed + fulfilment | K12 5.4 [LOW] |
| Marketing, crowdfunding | 10 % organic-led; 27 % ad-driven | K12 5.5 [LOW] |
| Own site: payment fees; returns and warranty reserve; acquisition cost | 2.9 % + $0.30; 6 % of price; $15 or $40 | K12 5.4, 5.5, 8.2 [LOW] |
| Amazon: referral; returns; fulfilment + other; ads | 15 %; 5 %; $8.30 + $2.00; 15 % of price | K12 5.2, 8.2 [LOW] |
| Tooling 'assist' added to customs value | $99,000 over 10,000 units = $9.90 per unit | K12 4.5 [HIGH for the rule] |
| Customs fees | MPF 0.3464 % (min $33, max $650 per entry); HMF 0.125 % | K12 4.5 [MED] |
| Contract-manufacturer minimum run | 1,000 units | glass, cartridge and custom-fan MOQs (K04, K10, K12) |
| Contingency on post-campaign one-time costs | 10 % | K12 7.1 used 7.5 % nominal |
| Unit cost in campaign sizing | held at the 1k value below 1k and at the 10k value above 10k | no extrapolation beyond quotes |

*(table `assumptions`)*

How to read this table: what one backer leaves at each price and volume, before and after marketing.

| Volume (25 % tariff) | $79: before marketing | $79: after 10 % marketing | $89: before marketing | $89: after 10 % marketing | $99: before marketing | $99: after 10 % marketing |
|---|---|---|---|---|---|---|
| 50 (pilot) | -$275.50 | -$283.40 | -$266.55 | -$275.45 | -$257.60 | -$267.50 |
| 300 (pilot, soft tools) | -$97.43 | -$105.33 | -$88.48 | -$97.38 | -$79.53 | -$89.43 |
| 1k | -$12.00 | -$19.90 | -$3.05 | -$11.95 | $5.90 | -$4.00 |
| 5k | $6.95 | -$0.95 | $15.90 | $7.00 | $24.85 | $14.95 |
| 10k | $13.59 | $5.69 | $22.54 | $13.64 | $31.49 | $21.59 |
| 10k after cost-down | $17.70 | $9.80 | $26.65 | $17.75 | $35.60 | $25.70 |

*(table `contrib_crowdfund`; 25 % tariff)*

How to read this table: where one $89 pledge goes, column by column.

| $89 pledge, 25 % | Pledge + $12 shipping | Platform + payment (9.5 % + $0.20) | Pledge manager (1 %) | Landed | Fulfilment | Replacement reserve | Before marketing | Marketing (10 %) | Contribution |
|---|---|---|---|---|---|---|---|---|---|
| 1k | $101.00 | -$9.79 | -$0.89 | -$74.16 | -$15.61 | -$3.59 | -$3.05 | -$8.90 | **-$11.95** |
| 5k | $101.00 | -$9.79 | -$0.89 | -$55.94 | -$15.61 | -$2.86 | $15.90 | -$8.90 | **$7.00** |
| 10k | $101.00 | -$9.79 | -$0.89 | -$49.56 | -$15.61 | -$2.61 | $22.54 | -$8.90 | **$13.64** |

*(table `contrib_detail_89`: where an $89 pledge goes)*

How to read this table: contribution per backer after 10 % marketing, at each duty rate.

| Tariff | $89 @1k | $89 @5k | $89 @10k | $89 @10k CD | $79 @1k | $79 @5k | $79 @10k | $79 @10k CD |
|---|---|---|---|---|---|---|---|---|
| S1 (10 %) | -$2.08 | $14.99 | $20.91 | $24.52 | -$10.03 | $7.04 | $12.96 | $16.57 |
| S2 (25 %) | -$11.95 | $7.00 | $13.64 | $17.75 | -$19.90 | -$0.95 | $5.69 | $9.80 |
| S3 (35 %) | -$18.52 | $1.68 | $8.79 | $13.23 | -$26.47 | -$6.27 | $0.84 | $5.28 |
| S4 (55 %) | -$31.67 | -$8.97 | -$0.90 | $4.20 | -$39.62 | -$16.92 | -$8.85 | -$3.75 |

*(table `contrib_tariff_89`: contribution after 10 % marketing, by tariff)*

**Retail channels** (shipping included in the price; K12 formulas). How to read this table: what each sale leaves on your own site (at two customer-acquisition costs) and on Amazon.

| Volume (25 %) | Own site, CAC $15, $79 | Own site, CAC $15, $89 | Own site, CAC $15, $99 | Own site, CAC $40, $79 | Own site, CAC $40, $89 | Own site, CAC $40, $99 | Amazon, $79 | Amazon, $89 | Amazon, $99 |
|---|---|---|---|---|---|---|---|---|---|
| 1k | -$33.10 | -$23.99 | -$14.88 | -$58.10 | -$48.99 | -$39.88 | -$33.11 | -$26.61 | -$20.11 |
| 5k | -$14.88 | -$5.77 | $3.34 | -$39.88 | -$30.77 | -$21.66 | -$14.89 | -$8.39 | -$1.89 |
| 10k | -$8.50 | $0.61 | $9.72 | -$33.50 | -$24.39 | -$15.28 | -$8.51 | -$2.01 | $4.49 |
| 10k after cost-down | -$4.55 | $4.56 | $13.67 | -$29.55 | -$20.44 | -$11.33 | -$4.56 | $1.94 | $8.44 |

*(table `contrib_retail`; 25 % tariff, contribution after acquisition cost or ads)*

**Reading.**
- At 1k units, an $89 pledge leaves -$3.05 before marketing and -$11.95 after it.
- At 5k it leaves about $7 per backer toward the one-time costs ($15 at $99).
- On your own site with paid traffic ($40 per order), every price loses money at every volume.
- On Amazon, $99 earns -1.9 % of price at 5k and 8.5 % at 10k after the cost-down. Both are below the 15 % a healthy Amazon line needs.

### 5.7 Break-even volume including tooling and NRE

The model counts the backers needed so that total contribution repays the one-time costs. Unit cost falls with volume inside the calculation. It is held at the 1k value below 1,000 units (minimum orders) and at the 10k value above 10,000. Three bases are shown:
- tooling + NRE after the campaign ($168k);
- all one-time costs, including the prototypes, the 50-unit pilot, IP and the campaign video ($209k);
- the same with cheaper "bridge" tooling for the first run (section 6.1).

How to read this table: backers needed at each price and duty rate; "> 100,000" means the price never pays back within 100,000 backers.

| Tariff | One-time costs counted | Amount | Units @ $79 | Units @ $89 | Units @ $99 | Units, lead mix (300 @ $79, rest @ $89) | Units @ $99, ad-driven (27 %) |
|---|---|---|---|---|---|---|---|
| S1 (10 %) | tooling+NRE | $168k | 12,975 | 8,550 | 6,600 | 8,650 | 13,975 |
| S1 (10 %) | all one-time incl. pre-campaign | $208k | 16,075 | 9,975 | 7,775 | 10,075 | 17,300 |
| S1 (10 %) | bridge tooling, all one-time | $180k | 13,875 | 8,975 | 6,950 | 9,075 | 14,950 |
| S2 (25 %) | tooling+NRE | $168k | 29,525 | 12,325 | 8,400 | 12,500 | 35,300 |
| S2 (25 %) | all one-time incl. pre-campaign | $209k | 36,800 | 15,350 | 9,800 | 15,525 | 43,975 |
| S2 (25 %) | bridge tooling, all one-time | $181k | 31,825 | 13,275 | 8,850 | 13,450 | 38,050 |
| S3 (35 %) | tooling+NRE | $168k | > 100,000 | 19,100 | 10,025 | 19,375 | > 100,000 |
| S3 (35 %) | all one-time incl. pre-campaign | $210k | > 100,000 | 23,900 | 12,550 | 24,175 | > 100,000 |
| S3 (35 %) | bridge tooling, all one-time | $182k | > 100,000 | 20,675 | 10,875 | 20,950 | > 100,000 |
| S4 (55 %) | tooling+NRE | $168k | > 100,000 | > 100,000 | 23,825 | > 100,000 | > 100,000 |
| S4 (55 %) | all one-time incl. pre-campaign | $211k | > 100,000 | > 100,000 | 30,025 | > 100,000 | > 100,000 |
| S4 (55 %) | bridge tooling, all one-time | $183k | > 100,000 | > 100,000 | 26,025 | > 100,000 | > 100,000 |

*(table `breakeven`)*

The bridge-tooling rows assume those tools last the run. Bridge tools for glass-filled parts may need replacing beyond about 3k to 5k shots (K12 3.1.1), so above about 5k units these rows are optimistic.

### 5.8 Cost risks and sensitivities

The D3 sensitivities stay: the four tariff scenarios (5.4), K12's Plan premium (`landed_by_tariff`, `levers`), bridge tooling (6.1), and the campaign levers and stresses (7.4). D4 adds two cost risks that come with sections 10 to 12:
1. **How the basket cone is perforated** (section 4.2). Nobody has quoted 717 holes in a 38-degree cone; the route moves the basket by more than a dollar either way.
2. **125 °C parts on the deck board** (section 4.3). None is confirmed yet; if the boost and the driver must be automotive-grade parts, the board costs about $1.00 more at 1k.

How to read this table: each case changes one thing against the costed baseline and shows the factory price, the landed cost and the contribution at 5k, and the backers needed to pay for delivery.

| Case | Line change @1k / @10k | Extra tooling | Ex-works 1k / 5k / 10k | Landed 5k, 25 % | $89 @5k per backer | $99 @5k per backer | Backers to fund delivery @ $89 | Backers @ $99 |
|---|---|---|---|---|---|---|---|---|
| Baseline as costed (route A, nominal 125 C grades) | - | - | $52.79 / $40.88 / $36.34 | $55.94 | $7.00 | $14.95 | 12,325 | 8,400 |
| Cone perforation B2: perforating die on the flat blank (+$8k tooling) | line 6 -$1.37 / -$1.25 | $8,000 | $51.16 / $39.40 / $34.93 | $54.29 | $8.72 | $16.67 | 11,575 | 8,225 |
| Cone perforation B1: flat-bed laser on the flat blank | line 6 -$1.10 / -$0.98 | - | $51.48 / $39.71 / $35.23 | $54.48 | $8.52 | $16.47 | 11,150 | 8,000 |
| Cone perforation C: cam-pierce die after forming (+$15k tooling) | line 6 -$1.12 / -$1.08 | $15,000 | $51.45 / $39.62 / $35.12 | $54.74 | $8.25 | $16.20 | 12,450 | 8,600 |
| Cone perforation A, slow: plain 5-axis head, 0.2 s a hole | line 6 +$1.25 / +$1.09 | - | $54.27 / $42.19 / $37.57 | $57.58 | $5.30 | $13.25 | 13,950 | 8,900 |
| 125 C deck board, high: a boost with a 125 C ambient rating instead of the TPS61022 (about +$0.70) and a -Q1 driver (about +$0.30) | line 16 +$1.00 / +$0.75 | - | $53.98 / $41.82 / $37.18 | $57.12 | $5.78 | $13.73 | 13,400 | 8,725 |
| Both high (slow laser and the 125 C high case) | line 6 +$1.25 / +$1.09; line 16 +$1.00 / +$0.75 | - | $55.46 / $43.12 / $38.41 | $58.75 | $4.07 | $12.02 | 15,375 | 9,250 |

*(table `cost_risks`; 25 % tariff, organic-led campaign)*

**Reading.**
- If the flat-blank route is accepted, ex-works at 5k falls by about $1.48 and the campaign needed at $89 falls to about 11,150 to 11,575 backers. The stamping-house quote settles it.
- The 125 °C high case adds $0.94 of ex-works at 5k.
- With both risks at their high end, ex-works at 5k rises by $2.24 and the campaign needs 15,375 backers at $89 or 9,250 at $99.
- Neither risk changes the verdict of section 9; both are smaller than the tariff (going from 25 % to 35 % duty adds $5.12 a lid landed at 5k).

---

## 6. Tooling and NRE

### 6.1 Hard tooling, by item

How to read this table: one row per tool, with its D3 value, its D4 value and a cheaper bridge option for the first 1k to 3k lids.

| Tool | D3 production tool | D4 production tool | D4 bridge option for the first 1-3k (estimate) | Basis |
|---|---|---|---|---|
| Hub + nut (family) | $11,000 | $11,000 | $7,000 | spec |
| Glass gaskets G1, G2 (LSR); check-skirt cavity deleted (lead 9.2) | $3,000 | $3,000 | $1,000 | spec less $1k for the skirt (unverified) |
| Rim (compression; one seat plane, the 10 in fin 7 mm longer) | $3,500 | $3,500 | $1,500 | spec |
| Glass jig + frit screen (stock bending form) | $2,000 | $2,000 | $800 | spec |
| Stepped basket: draw, restrike and trim-curl-hook dies; rotary laser fixture for the cone; ledge weld fixture | $9,000 | $9,500 | $9,500 | spec $9k (no pierce die: the cone is laser-perforated); D4 +$0.5k for the restrike die and the laser and ledge fixtures (unverified) |
| Flame-trap sleeve: cone-forming and seam fixture | $1,000 | $1,000 | $1,000 | spec |
| Cartridge cap (nozzle lip, 12 ribs, flared mouth) + chimney + comb frame (family) | $7,000 | $8,000 | $8,000 | spec (comb frame replaces D1's second end cap); D4 +$1k for the larger cap and the precision rib heights (unverified) |
| 2K seal over-mould | $3,000 | $3,000 | $3,000 | spec |
| Honeycomb round die | $2,000 | $2,000 | $2,000 | spec |
| Round-cut, comb-loading and potting fixtures | $2,000 | $2,000 | $2,000 | spec |
| Lower drum (deck, skirt, bellmouth, sharp seam lip on the parting line) | $8,000 | $9,500 | $4,000 | spec $8k (deck); D4 +$1.5k: a deeper Ø123 part with a textured drum face (unverified) |
| Drum cap band (seam upper wall, 4 leaning struts on lifters) | $8,000 | $9,000 | $4,500 | spec $8k (upper shell); D4 +$1k: a smaller part, but 4 lifters for the leaning struts (about +$2k, unverified) |
| Masking fixtures for the matte-black seam passage (spray) | $0 | $500 | $500 | added in D4 (unverified) |
| Head / neck / top cap / floating cap family (PBT) | $11,000 | $11,000 | $5,000 | spec, light guide moved out |
| Guard die | $1,500 | $1,500 | $1,500 | spec |
| Fan wheel | $5,000 | $5,000 | $5,000 | spec |
| Motor NRE | $3,000 | $3,000 | $3,000 | spec |
| End-of-line test fixtures (flow, rpm, leak; deck-board power and interlock test through the flex) | $3,000 | $3,500 | $3,500 | spec; D4 +$0.5k (electronics.md B8 steps 4 and 5; unverified) |
| Light guide, own polished tool (opal PC cannot share a PBT family tool) | $3,000 | $3,000 | $2,500 | added: K12 3.1.2 tool C |
| Rim trim band (5 mm): edgewise roller, weld, flattening and brushing fixtures (lead 8.4) | $2,500 | $2,500 | $2,500 | added: K12 3.3.3 ($1-2.5k), unverified |
| Packaging: pulp cradle tool, cutting dies, plates | $2,500 | $2,500 | $2,500 | added: K12 7.1 nominal |
| T1-T2 corrections, texture, sample shipping | $3,000 | $3,000 | $3,000 | added: K12 3.1.2 nominal |
| **Total** | **$94,000** | **$99,000** | **$73,300** | spec items $83,000 at D3 (D1 list $84,000 less the skirt); D4 range +/-30 %: $69,300 to $128,700 |

*(table `tooling`)*

**What changed against D3 (+$5,000).**
- **Stepped basket (+$500):** a restrike die for the cone and the sloped flange, a rotary laser fixture and a ledge weld fixture; no pierce die, because the cone is laser-perforated (unverified).
- **Cartridge family tool (+$1,000):** the larger cap with its lip, the 12 ribs that set the nozzle (their height is the critical dimension) and the flared mouth (unverified).
- **Lower drum (+$1,500):** a deeper Ø123 part with a textured face and the sharp seam lip on the parting line (unverified).
- **Drum cap band (+$1,000):** a smaller part, but four lifters for the leaning struts (unverified; straight struts would save about $2k).
- **Seam masking fixtures (+$500, new)** for the matte-black spray.
- **End-of-line fixtures (+$500):** the deck-board power and soft-start test and the interlock test through the flex (`docs/electronics.md` B8 steps 4 and 5).

**Against the spec's $84k list (spec D1 4.3).** Less $1k for the deleted check-skirt (lead 9.2); five items added: a separate light-guide tool (a family tool needs one resin and one colour, K12 3.1.1), packaging tools, T1 and T2 corrections with texture and sample shipping, the rim trim-band tooling (lead 8.4), and the D4 masking fixtures. With the D4 changes the total is $99.0k, about 16 % over the spec's requirement R25 (tooling ≤ $85k) but inside its ±30 % band.

**Bridge option.** For the first 1k to 3k units, cheaper bridge tools would cost about $26k less (K12 3.1.1): shared-base (MUD) inserts for the injection parts, simpler tools for the rim and the LSR gaskets, and a simpler glass jig. The basket dies, the cartridge tools, the fan, the trim band and the fixtures stay as in the spec. This is a manufacturing route, not a design change. Ask the moulders to quote both.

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
| Cartridge (flat disc, fitted) | OEM sample run (MOQ about 100) | OEM short run with soft-tooled cap, chimney and comb frame | Cap + chimney + comb-frame family with the 12 nozzle ribs ($8k) + 2K seal over-mould ($3k) + honeycomb die ($2k) + round-cut, comb-loading and potting fixtures ($2k) |
| Lower drum (deck, skirt, seam lip) | Own print in PPS-CF, annealed | Own print / print farm | Lower-drum tool, sharp seam lip on the parting line ($9.5k) |
| Drum cap band (seam, struts) | MJF PA12 dyed, coated (priced by volume) | MJF PA12 dyed, coated | Cap-band tool with 4 lifters for the leaning struts ($9k) + masking fixtures for the matte-black seam ($0.5k) |
| Head shell, neck, top cap | MJF PA12 dyed, coated (priced by volume) | MJF PA12 dyed, coated | Head / neck / top-cap family ($11k) |
| Halo light guide + cap | Clear SLA light guide + MJF cap | Same | Own polished light-guide tool ($3k, added to the spec list) |
| Inlet guard + felt | Laser-cut sheet + hand-cut felt | Same | Guard die ($1.5k) |
| Fan (wheel + motor) | Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200) | Same catalog blower at the 200-piece price (P01) | Custom wheel tool ($5k) + motor NRE ($3k) at the fan OEM |
| Cell pack | Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced | Pack house small run | Pack house; pack certification (section 6.4) |
| PCBA (head + deck boards) | JLC-assembled head and deck boards, Western ICs, hand-coated (12 V boost on the deck board for the 7530) | Same boards, 300-off | No tool; end-of-line fixtures incl. the deck-board power test ($3.5k) |
| Flex, sensors, thermostat, fixings | Catalog parts, JLC flex, hand-made harness | Same, kitted | No tool |
| Packaging + cable | Short-run kraft box, die-cut corrugated insert | Digital short-run box | Pulp cradle tool, dies, plates ($2.5k, added) |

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
| Before the campaign (founder-funded) | Prototypes: Gate 0 + Rev A + Rev B | $5,168 | $5,168 | $5,168 | $5,168 |
|  | 50-unit pilot incl. soft tools (25 %) | $19,669 | $19,669 | $19,669 | $19,669 |
|  | Company, provisional patent, trademark, pilot insurance | $4,500 | $4,500 | $4,500 | $4,500 |
|  | Campaign video, photos, page, press kit | $12,000 | $12,000 | $12,000 | $12,000 |
| After the campaign | Tooling | $12,100 | $99,000 | $73,300 | $99,000 |
|  | Certification and test lab | $13,500 | $26,550 | $26,550 | $43,550 |
|  | IP, insurance, samples, legal | $6,500 | $27,000 | $27,000 | $27,000 |
|  | Contingency 10 % | $3,210 | $15,255 | $12,685 | $16,955 |
| **Total one-time** |  | **$76,648** | **$209,143** | **$180,873** | **$227,843** |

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
| Before the campaign (prototypes, pilot, IP, creative) | $41k | $41k | $41k |
| Tooling | $12k | $99k | $99k |
| Certification + other NRE + 10 % contingency | $23k | $69k | $69k |
| Production (ex-works / bench cost x units) | $42k | $53k | $133k |
| Freight, duty, customs fees | $6k | $21k | $50k |
| **Cash out before the first delivery** | **$125k** | **$283k** | **$392k** |
| Fulfilment + replacements (paid as units ship) | $6k | $19k | $56k |
| **Cash to deliver every unit** | **$130k** | **$303k** | **$448k** |
| Per unit delivered | $434 | $303 | $149 |
| Campaign net at $79 (after fees, 10 % marketing) | $22k | $73k | $220k |
| Campaign net at $89 (after fees, 10 % marketing) | $24k | $81k | $244k |
| Campaign net at $99 (after fees, 10 % marketing) | $27k | $89k | $268k |
| Campaign net, lead mix (300 @ $79, rest @ $89) | $22k | $79k | $242k |
| Gap at $89 (net minus cash to deliver all) | -$106k | -$221k | -$204k |
| Gap at $99 | -$103k | -$213k | -$180k |

*(table `funding_0.25`; 25 % tariff)*

How to read this table: the same at a 35 % duty.

| Units | 300 | 1,000 | 3,000 |
|---|---|---|---|
| Route | Pilot route, soft tools | Contract manufacturer, hard tools | Contract manufacturer, hard tools |
| Before the campaign (prototypes, pilot, IP, creative) | $42k | $42k | $42k |
| Tooling | $12k | $99k | $99k |
| Certification + other NRE + 10 % contingency | $23k | $69k | $69k |
| Production (ex-works / bench cost x units) | $42k | $53k | $133k |
| Freight, duty, customs fees | $9k | $28k | $66k |
| **Cash out before the first delivery** | **$128k** | **$290k** | **$409k** |
| Fulfilment + replacements (paid as units ship) | $6k | $19k | $57k |
| **Cash to deliver every unit** | **$133k** | **$310k** | **$466k** |
| Per unit delivered | $445 | $310 | $155 |
| Campaign net at $79 (after fees, 10 % marketing) | $22k | $73k | $220k |
| Campaign net at $89 (after fees, 10 % marketing) | $24k | $81k | $244k |
| Campaign net at $99 (after fees, 10 % marketing) | $27k | $89k | $268k |
| Campaign net, lead mix (300 @ $79, rest @ $89) | $22k | $79k | $242k |
| Gap at $89 (net minus cash to deliver all) | -$109k | -$228k | -$222k |
| Gap at $99 | -$107k | -$220k | -$198k |

*(table `funding_0.35`; 35 % tariff)*

**Reading.**
- A 300-unit campaign costs about $434 per delivered unit. It cannot be funded at any of these prices. A 300-unit pilot run is still the cheapest way to start (about $76,648 of one-time costs in all, `one_time_summary`), but it needs about $103k of outside money or your own, not pledges.
- At 1,000 backers, net pledges minus the cost of the units and their delivery come to -$12k at $89 and -$4k at $99: roughly nothing.
- At 3,000 backers they come to $5k to $29k.
- Neither comes close to the tooling, certification and legal costs. The gap is $180k to $221k.

### 7.2 Minimum viable crowdfunding campaign at each price

Two tests:
- **"Fund delivery"**: net pledges (after fees and 10 % marketing) pay for every post-campaign cost and every unit delivered. You absorb the money you spent before the campaign.
- **"Repay everything"**: the same, plus the pre-campaign spend.

The minimum run is 1,000 units because of supplier MOQs.

How to read this table: the smallest campaign that passes each test, at each price and duty rate.

| Tariff | Pledge price | Backers to fund delivery | Pledged (excl. shipping) | Backers to repay everything | Pledged (excl. shipping) |
|---|---|---|---|---|---|
| 25 % | $79 | 29,525 | $2,332k | 36,800 | $2,907k |
| 25 % | $89 | 12,325 | $1,097k | 15,350 | $1,366k |
| 25 % | $99 | 8,400 | $832k | 9,800 | $970k |
| 25 % | 300 @ $79, rest @ $89 | 12,500 | $1,110k | 15,525 | $1,379k |
| 35 % | $79 | none below 100,000 | - | none below 100,000 | - |
| 35 % | $89 | 19,100 | $1,700k | 23,900 | $2,127k |
| 35 % | $99 | 10,025 | $992k | 12,550 | $1,242k |
| 35 % | 300 @ $79, rest @ $89 | 19,375 | $1,721k | 24,175 | $2,149k |

*(table `min_viable`)*

### 7.3 Against Oilvent and AirHood

How to read this table: the two comparable campaigns (web-confirmed) and the PanHalo campaign the model needs.

| Campaign | Raised | Backers | Average pledge | Entry price | Outcome |
|---|---|---|---|---|---|
| Oilvent (Kickstarter 2024) | $205,906 | 2,054 | $100.25 | $69 / $75 early bird; $138 claimed MSRP | Fulfilment unverified (R01) |
| AirHood (Kickstarter 2022) | $391,642 | 3,153 | $124.21 | From $99 (wired, with filters) | Shipped (R02) |
| PanHalo, $89, 25 %, fund delivery | $1,097k | 12,325 | $89 | lead D8 launch price | Model |
| PanHalo, lead mix, 25 %, fund delivery | $1,110k | 12,500 | $88.76 | 300 @ $79, rest @ $89 | Model |

*(table `comparables`; Oilvent and AirHood figures are web-confirmed in R01 and R02. P04 saw an earlier Oilvent snapshot of $181,951.)*

How to read this table: what a campaign of the comparables' size would leave for PanHalo, at 25 %.

| Campaign size | Price | Pledged (excl. shipping) | Contribution after unit, delivery, fees, 10 % marketing | Left after tooling + NRE (fund delivery) | Left after all one-time costs |
|---|---|---|---|---|---|
| Oilvent-size (2,054 backers) | $79 | $162k | -$21k | -$189k | -$231k |
| Oilvent-size (2,054 backers) | $89 | $183k | -$5k | -$173k | -$214k |
| Oilvent-size (2,054 backers) | 300 @ $79, rest @ $89 | $180k | -$8k | -$175k | -$217k |
| Oilvent-size (2,054 backers) | $99 | $203k | $11k | -$157k | -$198k |
| AirHood-size (3,153 backers) | $79 | $249k | -$18k | -$186k | -$227k |
| AirHood-size (3,153 backers) | $89 | $281k | $7k | -$161k | -$202k |
| AirHood-size (3,153 backers) | 300 @ $79, rest @ $89 | $278k | $5k | -$163k | -$204k |
| AirHood-size (3,153 backers) | $99 | $312k | $32k | -$135k | -$177k |

*(table `category_size`: what a campaign of the comparables' size would do for PanHalo, at 25 %)*

**Reading.**
- Both comparables pulled 2,000 to 3,200 backers at an average of $100 to $124 (R01 11.3). At that size, PanHalo at the lead's prices is about $135k to $175k short of paying for delivery.
- Oilvent raised $206k at $69 to $75 entry prices. R01 (2.3) found no sign of delivery 28 months later. K12 8.5 reads that as the same arithmetic. It is an inference, not a fact.

### 7.4 What would shrink the campaign the product needs

How to read this table: backers needed to fund delivery when one thing changes at a time (unless stated).

| Case (one change at a time unless stated) | Post-campaign one-time costs | Backers @ $89 | Backers, lead mix | Backers @ $99 |
|---|---|---|---|---|
| Base: spec tooling, 25 % tariff, $12 shipping charged, 10 % marketing | $168k | 12,325 | 12,500 | 8,400 |
| + 30 % of backers add a cartridge 3-pack ($24.99) | $168k | 10,175 | 10,325 | 7,625 |
| + bridge tooling for the first run (about -$26k) | $140k | 10,250 | 10,425 | 7,425 |
| + non-provisional patent deferred (-$15k; a legal decision, not advice) | $151k | 11,100 | 11,275 | 7,825 |
| Tariff 10 % (policy change) instead of 25 % | $168k | 8,550 | 8,650 | 6,600 |
| All three cost levers together (add-on, bridge tooling, patent deferred) | $123k | 8,300 | 8,400 | 6,175 |
| All three + 10 % tariff | $123k | 6,125 | 6,225 | 4,775 |
| Stress: K12 Plan premium (+11 % ex-works) | $168k | 19,925 | 20,225 | 10,250 |
| Stress: free shipping (no $12 charged) | $168k | 60,450 | 61,325 | 15,650 |
| Stress: ad-driven campaign (27 % marketing) | $168k | > 100,000 | > 100,000 | 35,300 |
| Stress: 35 % tariff | $168k | 19,100 | 19,375 | 10,025 |

*(table `levers`: backers needed to fund delivery, one change at a time unless stated)*

**Reading.**
- No single lever brings the minimum down to the 2,000 to 3,200 backers the category has reached.
- All three cost levers together, plus a 10 % tariff, bring $99 down to about 4,775 backers ($89: 6,125). That is still above AirHood.
- The levers that make it worse are larger than the ones that help:
  - paying for traffic (27 % marketing) puts $89 out of reach (more than 100,000 backers) and needs 35,300 at $99;
  - absorbing shipping (free shipping) multiplies the backers needed at $89 by about 4.9.
- The $10 price step of section 9 is the largest single lever the model has: at the stepped ladder the base case needs about 8,475 backers.

**Said plainly: $89 to $99 pays for the tooling only if the campaign reaches about 8,400 to 12,300 backers** (8,400 at $99 and 12,325 at $89 with organic marketing and a 25 % tariff, `min_viable`). The category's best campaign reached 3,153. Short of that, one of these has to change:
- **a higher price** (section 9: about 8,475 backers with the ladder moved up $10);
- **outside money** for part of the one-time costs;
- **a pilot run first**: the 300-unit soft-tool route costs about $76,648 in one-time costs instead of about $209,143, but at $89 to $99 it still leaves about $103k to find (`funding_0.25`). It buys time and proof, not profit.

**What this leaves for the lead and you to decide.**
- **Pricing.** K12 10.2 recommended about $99 to $109 on Kickstarter and $129 retail for its leaner design, and $149 retail if the base architecture is kept. V2's materials ($41.03 at 1k) sit above K12's base level ($36.40), not at its lean one. The lead decides the prices (D8); section 9 recommends the ladder moved up $10.
- **Outside money.** Bridge funding (angel money, grants, a university venture fund) could carry part of the one-time costs.
- **Scope.** The one-time scope itself could be cut. That is a design and legal decision.

### 7.5 When the cash leaves (K12 7.3)

- **Before the campaign:** prototypes, the pilot, the provisional patent and the video. That is about $41k of your own money or a grant.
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

**Prices.** $9.99 each, $24.99 for three (lead D8). **They still hold:** the D4 cartridge costs $2.95 from the OEM at 1k (+$0.12 against D3) and lands at $3.82, so a 3-pack still leaves $3.45 on your own site at the 1k tier (D3 $3.90). A single sold on its own still loses money (below).

**What the cartridge is (CAD V4).** One flat round mini-pleat disc: pleat field Ø138 in a Ø146 comb frame, 10 mm pleats at 2.5 mm pitch, about 0.108 m² of F9/E10-low glass media. The frame's lower outer edge seals on a ledge in the basket, so there is no gap round it. The pack is potted to an ember-orange cap whose lip at r 76, with 12 small ribs that touch the glass, sets the 2.0 mm air-wash nozzle; the cap's chimney has a flared mouth and holds the Ø66 × 22 mm carbon honeycomb. Air flows up through the disc; grease collects on its underside and drips onto the basket's flange and dish.

**Cost basis (table `cartridge_elements`).** No filter OEM has quoted the disc, so the model rebuilds the spec D1 cost elements for it:
- Media: the spec's own media rate per m² times the media pleated. A round disc is cut from a square pleat block, so the corners are waste: about 0.15 m² pleated for the Ø138 field.
- The comb frame holds the pleat spacing (lead 9.2). Priced from K12's frame band.
- One cap with its chimney, now with the nozzle lip, 12 ribs and the flared mouth, at the D3 estimate plus 2.2 g of PP-GF30.
- Potting in a PU or silicone compound rated 140 °C or more; assembly with comb loading, the potting cure and a gauge for the rib height.
- Honeycomb, seals, magnet and pouch are unchanged.
- The OEM's mark-up and the 1k-to-10k ratio are the spec's.

The result is $2.80 of elements and **$2.95 at 1k, $2.09 at 10k** from the OEM. It is a target to quote against, not a quote. The first quote for the disc (RB-13 request) replaces it.

**Life.** Spec estimate "about 30 cooks [pending D4 model], or when the ring pulses amber" (spec 5.2). D3 gives 19 to 37 cooks [pending D4 model] for the particulate stage.
- It is limited by grease, not by carbon (spec 5.2; P02 found users changing air-fryer odour filters about twice as often as rated because grease clogs them).
- Up-flow lets grease drain off the dirty face, which may help; the spec does not credit it.
- Life is an estimate until test F3 has run 25 standard cooks. The cost per cook and per year below follow the life estimate and move with it.

How to read this table: the cost of each cartridge element at 1k for the spec D1 radial pack, the D3 disc and the D4 disc.

| Cost element at 1k | Spec D1 4.3 (radial pack) | D3 flat disc (Ø132 field) | D4 flat disc (Ø138 field, CAD V4) | Basis (D4) | Status |
|---|---|---|---|---|---|
| Media: F9/E10-low glass + 2 PET scrims, about 0.15 m2 pleated (0.120 m2 gross in the Ø138 field, 0.108 m2 net in CAD V4, plus the corners cut off a square pleat block) | $0.30 | $0.36 | $0.39 | spec D1 rate ($2.54/m2: $0.30 for 0.118 m2) x pleated area (D3: 0.14 m2 for the Ø132 field) | rate recalled; area from CAD V4 |
| Honeycomb Ø66 x 22, 200 cpsi (raised 1.75 mm in the chimney; same plug) | $0.65 | $0.65 | $0.65 | spec D1; P02: 100 x 100 x 50 blocks $1-2 at volume, a plug is about 15 % of a block | recalled (web anchor P02) |
| Cap (cone, skirt, nozzle lip at r 76 with 12 ribs, flared chimney mouth) + chimney with bayonet ears, PP-GF30, ember orange, 29 g | $0.50 | $0.50 | $0.53 | D3 estimate + 2.2 g at the plastics rate; the rib heights set the 2.0 mm nozzle: a tool cost, not a piece cost | unverified |
| Comb frame Ø146, PP-GF30, 7 g; its lower outer edge seals on the basket ledge | - | $0.20 | $0.20 | K12 3.6.2: PP frame 8-12 g $0.10-0.25 at 5-10k; upper half at 1k (CAD V4 frame 6.9 g against 8.9 g) | unverified (recalled band) |
| Perimeter potting to the cap skirt, PU or silicone rated 140 C or more, about 4 g | $0.15 | $0.20 | $0.20 | K12 3.6.2: PU potting $0.06-0.15; high-temperature grade and dispensing added | unverified |
| Seals G4 (chimney lip), G5 (cap-skirt bead), 2K LSR | $0.20 | $0.20 | $0.20 | spec D1 | recalled |
| Magnet N42SH | $0.05 | $0.05 | $0.05 | spec D1 | recalled |
| Assembly + test: load the pleats into the combs, cut round, pot and cure, fit the honeycomb, pressure-drop check, rib-height (nozzle) and frame-edge gauge | $0.35 | $0.45 | $0.50 | spec D1 $0.35 + $0.10 for comb loading and the potting cure (D3) + $0.05 for the nozzle and seal-edge gauge (D4) | unverified |
| Foil pouch (for the Ø152 cap lip) | $0.08 | $0.08 | $0.08 | spec D1 | recalled |
| **Elements, total** | **$2.28** | **$2.69** | **$2.80** |  |  |
| **OEM selling price at 1k / 10k (BOM line 8)** | $2.40 / $1.70 | $2.83 / $2.00 | **$2.95 / $2.09** | spec D1 mark-up (x1.053) and 1k-to-10k ratio (x0.708) kept | unverified |

*(table `cartridge_elements`: cost at 1k. The spec D1 column is recalled; every D3 and D4 change is unverified. The per-sale table below uses the D4 OEM prices.)*

How to read this table: what each way of selling cartridges leaves per sale, at the 1k and 10k cartridge price.

| Cartridge volume tier (25 %) | Factory price (D4 flat disc, line 8) | Landed each | 3-pack $24.99, own site | Single $9.99 shipped alone | Single $9.99 added to an order | 3-pack on Amazon (10 % ads) | 3-pack add-on in the campaign |
|---|---|---|---|---|---|---|---|
| 1k tier | $2.95 | $3.82 | $3.45 | -$2.32 | $4.78 | $3.08 | $9.60 |
| 10k tier | $2.09 | $2.74 | $6.69 | -$1.24 | $5.86 | $6.32 | $12.84 |

*(table `consumables`: contribution per sale, 25 % tariff. Own site: $3.00 pick and pack, $5.00 postage for a 3-pack, $4.50 for a single. Amazon: 15 % referral, $3.90 small-item fulfilment, 10 % ads. K12 3.6.4, recalled.)*

How to read this table: what a cook costs the user at three cartridge lives (the D3 estimate: 19 / 30 / 37 cooks [pending D4 model]).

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
- **Single cartridges.** A single shipped on its own loses up to about $2.32. Sell singles only as an add-on to another order, or behind a free-shipping threshold.
- **Contribution.** The consumable earns about $3 to $7 per 3-pack and $10 to $13 as a campaign add-on. K12's conclusion holds: it pays for customer service; it does not rescue a hardware price.
- **Cost risk.** The cartridge ($2.80 of elements, $2.95 from the OEM at 1k) still sits at the low end of the reports. K06 A8 puts a pleat-plus-carbon cartridge at $2.5 to $5 at 1k, plus $1 to $3 for a honeycomb. Every extra $1 of cartridge cost removes about $3.76 from each 3-pack's contribution. It also adds about $1.49 to the landed cost of every lid, because one cartridge ships in the box.

**The washable-part story** (spec 1.1, 7.4, 8):
- **Washable.**
  - The dome assembly is glass, rim with trim band, hub, nut and the two glass gaskets. It costs $9.20 at 1k and is permanent.
  - The basket is a stainless stepped part: a solid drum, a solid flange that drains outward, a perforated cone lined with the flame-trap mesh, and a solid drip dish. With its sleeve it costs $4.42.
  - Both go in the dishwasher. The target is 300 cycles (R21; to be shown in test S4).
- **What the basket does.**
  - Fumes enter only through the perforated cone, below and inboard of the flange. The stainless and the mesh stop grease and flame. Grease from the underside of the filter drips onto the flange and the dish.
  - The flange and the dish shield the cartridge from radiant heat from the pan.
  - This is what lets the cartridge last about as long as the life estimate above, instead of a few cooks. Copy should say that plainly, without efficiency claims for the basket (K11 section 8).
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
| $49 | -$43.75 | -$24.80 | -$18.16 | -$14.05 | -$42.21 | -$31.88 | -$34.39 | -$24.06 |
| $69 | -$27.85 | -$8.90 | -$2.26 | $1.85 | -$23.99 | -$13.66 | -$21.39 | -$11.06 |
| $79 | -$19.90 | -$0.95 | $5.69 | $9.80 | -$14.88 | -$4.55 | -$14.89 | -$4.56 |
| $89 | -$11.95 | $7.00 | $13.64 | $17.75 | -$5.77 | $4.56 | -$8.39 | $1.94 |
| $99 | -$4.00 | $14.95 | $21.59 | $25.70 | $3.34 | $13.67 | -$1.89 | $8.44 |
| $109 | $3.95 | $22.90 | $29.54 | $33.65 | $12.45 | $22.78 | $4.61 | $14.94 |

*(table `all_tiers`: contribution per unit after fees, fulfilment, reserve and marketing or acquisition cost, 25 % tariff)*

How to read this table: the lowest price that meets each channel's minimum, by duty rate and volume.

| Tariff | Volume | Crowdfunding price leaving $20/backer (10 % mkt) | Own-site price for 20 % margin (CAC $15) | Amazon price for 15 % margin |
|---|---|---|---|---|
| S1 (10 %) | 1k | $117 | $134 | $150 |
| S1 (10 %) | 5k | $95 | $111 | $117 |
| S1 (10 %) | 10k | $88 | $103 | $106 |
| S1 (10 %) | 10k after cost-down | $83 | $98 | $99 |
| S2 (25 %) | 1k | $129 | $148 | $169 |
| S2 (25 %) | 5k | $105 | $122 | $132 |
| S2 (25 %) | 10k | $97 | $113 | $120 |
| S2 (25 %) | 10k after cost-down | $92 | $108 | $112 |
| S3 (35 %) | 1k | $137 | $157 | $182 |
| S3 (35 %) | 5k | $112 | $129 | $143 |
| S3 (35 %) | 10k | $103 | $120 | $129 |
| S3 (35 %) | 10k after cost-down | $98 | $114 | $121 |
| S4 (55 %) | 1k | $154 | $174 | $207 |
| S4 (55 %) | 5k | $125 | $144 | $163 |
| S4 (55 %) | 10k | $115 | $133 | $148 |
| S4 (55 %) | 10k after cost-down | $109 | $126 | $138 |

*(table `price_floors`: the lowest price that meets each channel's minimum. Thresholds: $20 per backer toward fixed costs; 20 % margin on your own site; 15 % on Amazon. They follow K12 8.4.)*

**Verdict, tier by tier.** How to read this table: one row per price on the table today, plus the +$10 option.

| Tier | Verdict | Why |
|---|---|---|
| **$49 VIP** (landing page) | **Remove now.** | It loses $25 per unit at 5k and $18 at 10k even in crowdfunding, the cheapest channel. It never covers its own delivered cost (`all_tiers`). |
| **$69 early bird** (landing page) | **Remove now.** | It earns -$8.90 per unit at 5k, a loss, and pays nothing toward tooling. Even at 10k after the cost-down it earns only $2 a unit. |
| **$79 retail** (landing page) | **Not viable, in any channel, at any volume modelled.** | On your own site it loses $33 per unit at 1k and $15 at 5k; on Amazon $33 and $15. Even at 10k after the cost-down it still loses about $5 a unit (-6 %) on your own site and on Amazon. 79 USD retail does not carry the landed cost at 1 to 5k units (lead D8). |
| **$79 limited early bird** (lead D8) | **Now a loss at 1k and 5k; keep only as a small capped cost, or drop it.** | Each $79 pledge earns about $8 less than an $89 pledge and loses $20 per unit at 1k and $1 at 5k. 300 of them cost about $2.4k against selling them at $89. |
| **$89 launch** (lead D8) | **No longer workable as the launch price.** | It loses $12 per backer at 1k and leaves $7 at 5k. Funding delivery needs about 12,300 backers at 25 % (19,100 at 35 %), 3.9 times the category's best campaign. The crowdfunding floor at 5k is $105. It can stay as a capped early bird if the ladder moves up $10. |
| **$99 retail** (lead D8) | **Works only as a crowdfunding or pre-order price, and only with a large campaign. Not a retail price at 25 % duty.** | At 5k it leaves $15 a backer, under the $20 floor ($105 at 5k). Funding delivery needs about 8,400 backers at 25 % (10,025 at 35 %), 2.7 times AirHood. As a retail price it is below every channel's minimum: 20 % margin on your own site needs $122 at 5k and $108 at 10k after the cost-down (35 % duty: $114); Amazon needs $132 and $112. |
| **$109 retail** (+$10, within the founder's allowance) | **Recommended for the lead's decision: retail $109, launch $99, early bird $89 (capped).** | At 5k it leaves $23 a backer as a pledge price. As retail it clears the own-site 20 % margin only at 10k after the cost-down ($108 needed) and still misses Amazon's 15 % ($112 needed). With $99 as the launch price and $89 as a capped early bird, funding delivery needs about 8,500 backers (the lead's ladder: 12,500). |

*(table `verdict`)*

**The +$10 price step.** The founder has said a price about $10 higher is acceptable if quality needs it. How to read this table: contribution per backer at each price and volume, the campaign each price needs, and what the price leaves in the retail channels at 10k after the cost-down.

| Price | Crowdfund @1k | Crowdfund @5k | Crowdfund @10k | Crowdfund @10k CD | Backers to fund delivery, 25 % | Backers to fund delivery, 35 % | Backers to repay everything, 25 % | Own site CAC $15 @10k CD | Amazon @10k CD |
|---|---|---|---|---|---|---|---|---|---|
| $79 | -$19.90 | -$0.95 | $5.69 | $9.80 | 29,525 | > 100,000 | 36,800 | -$4.55 | -$4.56 |
| $89 | -$11.95 | $7.00 | $13.64 | $17.75 | 12,325 | 19,100 | 15,350 | $4.56 | $1.94 |
| $99 | -$4.00 | $14.95 | $21.59 | $25.70 | 8,400 | 10,025 | 9,800 | $13.67 | $8.44 |
| $109 | $3.95 | $22.90 | $29.54 | $33.65 | 6,550 | 7,625 | 7,700 | $22.78 | $14.94 |
| 300 @ $89, rest @ $99 | - | - | - | - | 8,475 | 10,175 | 9,875 | - | - |

*(table `price_step`; 25 % tariff unless stated, organic-led campaign)*

- At $109 a backer leaves $22.90 at 5k, against $14.95 at $99 and $7.00 at $89.
- The ladder moved up $10 (300 early birds at $89, the rest at $99, retail $109) needs about **8,475** backers to fund delivery (35 %: 10,175), against 12,500 for the lead's ladder.
- It is still about 2.7 times AirHood. The step is necessary, not sufficient.

**What would have to be true for $79 to work.**

How to read this table: the largest landed cost each channel can carry at $79 and at $99.

| Price | Crowdfund, break even per unit (10 % mkt) | Crowdfund, $20/backer (10 % mkt) | Crowdfund, $20/backer (27 % ads) | Own site, CAC $15, 20 % margin | Amazon, 15 % margin |
|---|---|---|---|---|---|
| $79 | $55.03 | $35.80 | $22.88 | $25.26 | $29.20 |
| $99 | $70.32 | $51.09 | $34.90 | $39.48 | $39.20 |

*(table `max_landed`: the largest landed cost each channel can carry)*

How to read this table: the ex-works cost that landed limit implies at 10k units, by duty rate.

| Tariff | Max ex-works: crowdfunding $20/backer | Max ex-works: own site 20 % margin | Max ex-works: Amazon 15 % |
|---|---|---|---|
| S1 (10 %) | $30.18 | $20.65 | $24.22 |
| S2 (25 %) | $25.37 | $16.98 | $20.12 |
| S3 (35 %) | $22.75 | $14.99 | $17.89 |
| S4 (55 %) | $18.54 | $11.78 | $14.31 |

*(table `required_exw_79`: the ex-works cost that landed limit implies at 10k units, by tariff)*

**$79 as a retail price.** All of these at once:
1. **Lower ex-works cost.** The model's best is $33.19, after the 10k cost-down. At 10 % duty it must fall to $21 to $24 (own site / Amazon), another $9 to $13 per unit. At 25 % it must fall to $17 to $20, another $13 to $16. Both are beyond everything in spec D1 4.3.
2. **A tariff at or below 10 %.** That needs a non-China final origin or a Section 301 exclusion; neither is available to a first China-made run.
3. **Volume.** At least 10k units a year; K12 says about 20k for its lean design.
4. **Cheap customers.** Organic acquisition at $15 or less per order.
5. **Shipping.** Shipping charged to the customer, or postage well below $10.

**$79 as a crowdfunding price.** It can carry a landed cost of $35.80 and still leave $20 per backer. With the D4 parts the lid does not get there even at 10k units after the cost-down with a 10 % tariff: it lands at $39.10. At 25 % it lands at $45.61.

**Overall.**
- The lead's ladder ($99 retail, $89 launch, a capped $79) was right to drop $49 and $69, and right that $79 cannot be the retail price.
- With the parts of sections 10 to 12 costed, the ladder no longer works as it stands:
  - **$89 does not work as the launch price.** It leaves $7.00 a backer at 5k and needs about 12,300 backers.
  - **$99 is below what every retail channel needs** at 25 % duty, even at 10k after the cost-down (own site $108, Amazon $112). At 10 % duty the own-site floor at 10k after the cost-down is $98.
  - K12 put the MSRP for an architecture at this cost level at $149 ($129 for its leaner design).
- **Recommendation for the lead (decision record D8):** use the founder's +$10 allowance: retail **$109**, launch **$99**, a capped early bird at **$89** (about 300). It is the most effective lever in this model, and the quality the lead chose for the airflow is what it pays for. It does not fund the tooling alone: the campaign still needs about 8,475 backers, so the pilot-first route, outside money or the levers of section 7.4 remain part of the plan.

---

## 10. What to check next (to replace unverified numbers)

1. **Tariff and classification.** Section 5.4 says what to check.
2. **Quotes**, three per commodity, at 1k / 3k / 5k with tooling (K12 App. B checklist), with the as-built sizes of section 1:
   - glass lid factories (R 172, or a stock 62 to 68 mm-rise form; frit band 20 mm at the hole; no hole ring);
   - filter OEM: the flat disc (Ø138 field in a Ø146 frame sealing on a ledge; the cap with the r 76 nozzle lip, 12 ribs and flared mouth). It replaces the $2.95 build-up in section 8;
   - fan OEM (custom 80 mm wheel and motor, rated 120 °C continuous; the acceptance points follow from the D4 system model);
   - stamping house: the stepped basket with **three prices for the cone holes** (section 4.2), the ledge weld and the cone sleeve, finished bead-blast, weld, electropolish, passivate; the 0.3 × 5 mm trim ring;
   - silicone moulder (rim r 126 to 166 on one seat plane with the bead for the trim band; LSR glass gaskets 1.5 to 2 mm);
   - injection moulder (PPS hub and nut; PBT-GF30 lower drum with the sharp seam lip; PBT-GF20 cap band with the leaning struts, quoted with lifters and with straight struts; matte-black seam by two-shot or spray; production and bridge tools);
   - pack house (30Q-class pack with a protection circuit of 5 A or more, a 72 to 77 °C cut-off and a keyed connector rated 3 A or more; already certified or not);
   - a board-house quote for the real head board, deck board and flex (24- to 32-pin MCU, battery-rail switch with soft start, fold-back FET, 12 white + 6 amber + 3 red LEDs; deck-board parts rated 125 °C).
3. **Datasheets for the 125 °C deck board** (`docs/electronics.md` Issue 35): the TPS61022's thermal resistance on the deck copper, a micropower Hall switch rated 125 °C, X7S/X8R capacitors, the driver's ambient rating. They decide the cost risk of section 5.8.
4. **Prototype prices and parts not captured by P01 to P04:**
   - the Delta BFB1012VH-AF00 (listing seen, price not);
   - a donor mini-pleat panel with 10 to 12 mm pleats (none found; section 3.1 says what to look for);
   - a neutral-cure high-temperature potting silicone;
   - a smaller outrunner than the 2212 that P01 found, if the 2212 does not fit the puck;
   - Samsung 30Q, and whether a protected 30Q is sold;
   - Pololu U3V70F5; ATH10K1R25; Bourns SC72AAA;
   - a USD listing of CBM-7530BF-150-493-22;
   - a 1S protection board with a 5 to 6 A trip;
   - a 170 °C normally-closed thermostat;
   - 40-mesh cloth with 0.18 mm wire;
   - F9/E10 glass media samples;
   - food-contact-grade PPS rod for the machined pilot hub and nut;
   - SendCutSend's price for the 717-hole cone sector (RA-53).
5. **Fulfilment.**
   - Two 3PL price sheets for the real box (about 34 × 34 × 14.5 cm by this estimate) with lithium handling.
   - USPS Ground Advantage rates.
   - The UPS/FedEx dimension-rounding rule (K12 13).
6. **Crowdfunding and pledge-manager fees**, on their current fee pages.
7. **Certification.**
   - Quotes from two labs, at their Asian sites, for FCC plus a UL 507 / IEC 60335-2-31 safety report.
   - An NRTL preliminary design review before tooling.
8. **Insurance.** A broker quote. Read it for lithium exclusions.
9. **Measured performance.**
   - Cartridge life (F3).
   - Noise with the 7530, and the Medium set-point between 3.6 and 4.0 L/s (A5; lead 9.3). The printed wheel on the hobby ESC whines (P01), so its noise reading is not the wheel's.
   - Typical cooks per week from pilot users: it sets the yearly cartridge cost.
10. **Weigh-in.** The CAD weigh-in sets the real mass with the thicker gaskets and the deck board.

---

## 11. Issues found in the spec

These are listed, not silently changed. Where the model departs from the spec, it says so above. The spec has no cost roll-up of its own (lead 9.1); items about spec 4.3 refer to D1 and D2.

**Open, new with D4**
1. **The deck board is not in CAD V4.** `docs/electronics.md` B6 puts a small board in the drum, but the CAD mass table has no deck board (only the 9 g head PCB and an 8 g allowance for harness and small parts). It adds a few grams and needs room on the deck.
2. **The struts lean 30 degrees along the swirl.** In a straight mould pull they are undercuts: four lifters, about $2k of tooling (est.). If straight struts do the same job, they are cheaper. A question for the lead and the exterior CFD; section 1 asks the moulder to quote both.
3. **Three CAD labels are stale.** In `cad/out_v4/mass_table.json` the strut part is labelled "6 thin recessed struts" (PARAMS_v4 and checks.txt say 4), the honeycomb "66 x 20.25" (PARAMS_v4: 66 × 22) and the hole frit band "12 mm" (PARAMS_v4: 20 mm, r 46 to 66). No cost effect.
4. **The basket's holes are the most expensive feature in the lid.** K12 advised against a field of small round holes in a formed wall; the lead chose it for the airflow. The stamping-house quotes for the three routes of section 4.2 settle the price.
5. **The prototype basket cone is 0.76 mm, not 0.35 mm** (SendCutSend's thinnest 304, P04). Its holes are about twice as long as production's, so Rev A measures a higher cone loss than production will have.
6. **Pilot units with the 7530 need the taller cap.** Lead 9.7 makes the +14 mm cap the Rev B fallback; the 50- and 300-unit pilots carry the 7530 too, so they stand about 14 mm taller than the 60 mm target. The spec does not say so.
7. **No donor mini-pleat panel has been found** (spec Issue 22). G0-22 is unverified until the founder measures one.

**Still open from the earlier revisions**
8. **The MCU cost-down conflicts with lead 9.6** (spec Issue 11). Spec D1 4.3 saves $0.85 with a CH32V003-class MCU, which comes in 20 pins or fewer [recalled]. This model uses a 24- to 32-pin part and saves $0.60 [unverified].
9. **"Plan basis" is mislabelled (D1, D2).** Spec section 0 and 4.3 called the $46 (1k) and $32 (10k) ex-works figures "Plan basis". The formula in `v2_mass_cost.py` is K12's Target formula applied to nominal prices. K12 puts Plan about 11 % above Target: about $52 and $35. This document's figures are on the same Target basis; budgets should use the Plan figures (last row of `landed_by_tariff`).
10. **The spec's low tariff case cannot happen for a China-made first run.** Spec D1 4.3 showed "Landed, sea, HTS 8414.60, 10 % tariff: $56 / $36". The K12 audit says 10 % is not reachable while Section 301 List 3 (25 %, recalled) applies. This model gets $45.61 after the cost-down at 25 %.
11. **The tooling assist does not match the spec's own tooling.** `v2_mass_cost.py` adds $4.00 per unit at 1k and $0.80 at 10k. This model's tooling spread over 10k units is $9.90. Effect: $0.59 to $5.00 per unit landed across the tariff scenarios.
12. **The tooling list is incomplete in the spec.** The spec D1 list omits a separate light-guide tool, packaging tools, T1-T2 corrections and texture, the trim-band tooling and (D4) the seam masking fixtures. With them the total is $99.0k, over R25 (≤ $85k).
13. **The cost-down hides a labour cut (D1; D2 issue 21).** Spec 4.3 reaches $28.2 at 10k only with labour cut from $2.20 to $2.00 in the script. D1's table does not show that step.
14. **The cartridge cost is still at the optimistic end.** The D4 build-up gives $2.80 of elements and $2.95 from the OEM at 1k (section 8). K06 A8 gives $2.5 to $5 at 1k for a pleat-plus-carbon cartridge, plus $1 to $3 for honeycomb. Treat it as a target to quote against.
15. **The flame-trap cloth found does not match the spec.** Spec 3.2 specifies 40-mesh 304 with 0.18 mm wire (0.455 mm aperture). The only web-confirmed cloth (Alcobra, P04) is 0.010 in wire, about 0.38 mm aperture. The spec accepts it for the prototype; prototype pressure drop will differ.
16. **Pilot units cannot meet the performance targets.** The 50- and 300-unit pilots carry the catalog 7530 blower. It cannot reach the 6 L/s High speed, and it is about 48 to 50 dBA at Medium (P01). It is rated 70 °C but breathes 73 to 78 °C [pending D4 model] over a 230 °C pan (spec Issue 18), so pilot fans will wear out early. No published number should come from pilot units.
17. **A minor text mismatch.** `v2_mass_cost.py` names a "150 C thermostat" in BOM line 17; spec 4.1 and 5.3.1 say 170 °C (provisional).

**Closed in D4**
18. Lead sections 10 to 12 are costed (they were item 0 of D3's list): the basket, sleeve, cartridge, drum parts, electronics, flex, rim and trim, with CAD V4 masses.
19. The upper-shell mass (D3 item 6): CAD V4's cap band is 31 g, not 41 g.
20. The load-switch wording (`docs/_d4_notes_electronics.md` items 36a, 36b): BOM line 16 and RB-04 now name the battery-rail switch in the head, the fold-back resistor and FET, the deck board and the flex.

---

## Appendix: model formulas

**Contract-manufacturer route (1k, 5k, 10k).**
- Ex-works = (M × (1 + s) + L) × (1 + o) + i.
  - M is materials: for each D4 line, the spec D1 4.1 price plus the lead section 3, 8, 9 and 10-to-12 changes (`bom_changes`); 5k is interpolated per line (power law between 1k and 10k).
  - s, L, o, i are scrap, labour, overhead and inspection (section 5.1).
- Customs value = 1.01 × ex-works + assist ($9.90).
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
- P × (1 − 15 % − 5 %) − 8.30 − 2.00 − L − 15 % × P.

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

**Mass-driven changes.**
- Silicone rim: D1 price × (CAD mass / D1 mass − 1).
- Moulded plastic parts: (CAD mass − D1 mass) × $0.0133 per gram at 1k, $0.010 at 10k [unverified]. The s8 and s9 rows use the CAD v3 masses; the s10 rows add the step from CAD v3 to CAD V4.

**Cost risks.** Each case adds its line changes (and any extra tooling) to the baseline, then re-runs the unit cost and the minimum campaign.

---

## Appendix: Changes from D3 to D4

What D4 changed in this document and the model (the running text above states the current design only).
- **Costed lead sections 10 to 12 and CAD V4.** New change rows (s10) in `bom_changes`; the stepped basket built up step by step (`basket_elements`) with its perforation routes (`basket_routes`); a D4 column in `cartridge_elements`; the head and deck boards, the 125 °C grades, soft start and fold-back, and the 2.6 A flex (`electronics_d4`); the lower drum and the cap band by CAD V4 mass, with the matte-black seam; the rim by weight and the 5 mm trim band. Part by part in `d4_parts`.
- **Totals.** Materials $41.03 / $29.95 at 1k / 10k (D3 $38.07 / $27.50); ex-works $52.79 / $40.88 / $36.34 (D3 $49.26 / $37.90 / $33.58); landed at 25 % $74.16 / $55.94 / $49.56 (D3 $69.60 / $52.08 / $45.97); tooling $99,000 (D3 $94,000); all one-time costs $209,143 (D3 $202,204); backers to fund delivery 12,325 at $89 and 8,400 at $99 (D3 9,575 and 7,225).
- **Masses** from CAD V4: lid 1,079 g (D3 1,098 g); all-silicone rim 1,069 g; target 1,100 g and limit 1,120 g (lead 10.6).
- **Tooling** gets D3 and D4 columns: basket +$500, cartridge cap +$1,000, lower drum +$1,500, cap band +$1,000, seam masking +$500, end-of-line fixtures +$500.
- **Prototype lists.** Removed: RA-30 and RB-12 (the D3 basket with a flat tray and a band no longer exists). Added: RA-47 S1 heater, RA-48 NTC test plugs, RA-49 second logger, RA-50 fog machine, RA-51 seam inserts, RA-52 spare cap with a 1.5 mm nozzle, RA-53 stepped basket blanks, RA-54 gas hob, RA-55 CO alarm, RB-26 hole-ring drill and tape, RB-27 deck boards and flexes, RB-28 second thermocouple set, RB-29 dummy cells for the Rev B heads, RB-30 stepped basket second iteration. Changed text: G0-06, G0-22 (Ø138 discs, Ø146 frames), RA-12 (rule S1), RA-36, RB-01 (order in week 0; hole ring), RB-02 and RB-21 (drum cap band with the seam), RB-04 (head board with the battery-rail switch; deck board), RB-13 (as-built cartridge). Total $5,168 (D3 $4,623).
- **New tables:** `d4_vs_d3`, `d4_parts`, `basket_elements`, `basket_routes`, `electronics_d4`, `cost_risks`, `price_step`; `all_tiers` and `verdict` gain $109.
- **Price verdict** rewritten: $89 no longer works as the launch price; the model recommends the ladder moved up $10.
- **Pending values** from the D4 system model (Medium set-point, exhaust temperature, the V1 and 7530 reach on the stack, cartridge life) keep their D3 values with a pending mark and are listed in `docs/_d4_pending/cost_register.md`.
- **Electronics notes applied** (`docs/_d4_notes_electronics.md`): item 36 (the four new test-plug resistors and the S1 heater, RA-47 and RA-48), 36a (line 16 and its changes name the battery-rail switch in the head, the fold-back resistor and FET, the deck board and the flex), 36b (RB-04). The superseded S1 wording is gone from the Rev A safety notes and the review notes.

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
- The document said D2 does not apply lead section 8. D2 applies it to geometry and masses. [D4 uses CAD V4 masses: 1,079 g.]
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

**23 November 2026, revision D4 (lead sections 10 to 12, CAD V4).** The script was revised and re-run; every table above comes from it (`--check` passes), and `docs/cost_model.json` and `docs/bom_prototype.csv` were regenerated. The changes are listed in the appendix "Changes from D3 to D4". In short: materials +$2.96 at 1k, ex-works +$3.53 / +$2.98 / +$2.76 at 1k / 5k / 10k, landed at 25 % +$4.56 / +$3.86 / +$3.59, tooling +$5,000, prototypes +$545; the price verdict recommends the ladder moved up $10.

**23 November 2026, revision for spec D3 (lead sections 8 and 9).** BOM rebuilt on the D3 parts with CAD v3 masses; the flat mini-pleat cartridge re-costed element by element; the Ø148 basket with a flat tray; the check-skirt deleted; red LEDs, the fan-supply switch and a 3 A pack connector added; prototype lists per lead 9.2, 9.6 and 9.7. Ex-works $49.26 / $37.90 / $33.58, tooling $94,000, prototypes $4,623.

**23 November 2026, consistency and safety audit (D3).** RA-46 rated 8 A; G0-22 donor panels at least 146 × 146 mm; the gas rule in plain words; S3 a lab test only; the section-10 notices (now removed: D4 costs those parts).
