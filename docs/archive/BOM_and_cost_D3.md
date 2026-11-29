# PanHalo V2: BOM, cost model and price verdict

Document E2_bom_cost, revised for spec D3. 23 November 2026. For the founder, and for the lead engineer's review. This document is the cost authority (lead 9.1).

**Status: estimates for planning, not quotes.** Nothing here has been quoted by a supplier or measured on a prototype. Performance figures (flow, noise, capture, cartridge life) are design estimates until the tests in spec section 9 are run.

**Files.**
- This document.
- `docs/bom_prototype.csv`: the three shopping lists, row for row as in section 3.
- `analysis/cost/cost_model.py`: the model. Standard Python, no extra packages.
- `docs/cost_model.json`: everything the model computes.

`python3 analysis/cost/cost_model.py --md` prints every table and every number quoted below. The name under each table (for example `waterfall_ref`) is its heading in that output. Change one input in the script, re-run, and everything moves together. `python3 analysis/cost/cost_model.py --check` confirms that every table in this document still matches the script.

**Status words used for every part and price.**

| Word | Meaning |
|---|---|
| web-confirmed | Seen in a web-scouting report this month (P01 to P04, R01, R02). The report is named. |
| recalled | Taken from a knowledge report (K-reports) or the spec draft. Not checked on the web. |
| unverified | An estimate or inference made for this model. Treat it as a placeholder. |

*(table `status_words`)*

**Inputs.**
- `docs/V2_lead_decisions.md` (binding), sections 1 to 9. Section 8 is the founder's second round (food headroom, pans 10 to 12.5 in, deeper glass, a larger rim with a stainless trim band). Section 9 holds the rulings of 23 November: the flat mini-pleat cartridge in a Ø148 basket, no check-skirt, temperatures, cell limits, electronics changes and the prototype route.
- Spec D3 (`docs/V2_design_spec.md`): the D3 parts and their CAD v3 masses (spec 4.1, 4.2). D3 carries no cost roll-up of its own; it quotes this document (lead 9.1).
- Spec draft D1 section 4: the base component prices, the tooling list and the cost formula. Every D3 line starts from the D1 price of the part it replaces; the lead's changes are priced on top (section 4).
- K12 (cost method, freight, fees), K11 (certification), K04, K06, K08, K10, P01 to P04, R01, R02.

---

## 1. What to do, in order

1. **This week, place the long-lead orders and requests.** They gate everything else.
   - Glass samples: send the RFQ to two lid factories (RB-14, RB-15). Ø280 × 3.0 mm, R 172 (66 mm rise) or a stock high-dome form with 62 to 68 mm rise, Ø92 polished hole (lead 8.2). Ask each for written confirmation that they will temper a 92 mm hole in 280 mm glass, and for a quote on the Ø300 / Ø100 fallback (lead D2). Lead time 2 to 5 weeks.
   - Order 3.0 mm glass. With 3.2 mm glass and the steel trim band the lid is 1,134 g, over the 1,100 g limit (spec 4.2; lead 9.8). Ask for 3.2 mm only as a comparison.
   - Carbon honeycomb samples, 200 and 300 cpsi (G0-10, G0-11). 2 to 3 weeks by air.
   - Glass-fibre media samples, F9/E10-low and E10 (G0-07, G0-08). Ask the media makers; sample requests take weeks.
   - Donor mini-pleat panels for the test cartridges (G0-22): pleats 10 to 12 mm deep. No web report has found one yet; section 3.1 says what to look for.
   - Filter-OEM RFQ for cartridge samples (RB-13): a **flat round mini-pleat disc**, 10 mm pleats at 2.5 mm pitch, potted to an ember-orange cap with a chimney and the Ø66 × 22 mm honeycomb (lead 9.2). Give the lead section-10 sizes, not D3's Ø132 field in a Ø140 frame: frame Ø146, pleat field Ø138, the frame sealing on a ledge in the basket, and the cap ending in a nozzle lip at r 76 with 12 small ribs (lead 10.2). Ask whether the frame must be flame-retardant or metal (lead 9.8).
   - The other week-0 RFQs in spec 9.4: fan OEM (its pressure points will be re-issued with spec D4), stamping house (the rim trim band now; **hold the basket** until CAD V4 draws the stepped basket of lead 10.2, then send it with the finish order bead-blast, weld, electropolish, passivate), injection moulder. Ask every supplier for prices at 1,000 / 3,000 / 5,000, tooling cost and ownership, MOQ, sample cost and lead time.
2. **Buy the Gate 0 list ($660) and build the filter rig** around the Delta bench blower (G0-20, now required: lead 9.7) and your own V1 blower (lead D6a).
3. **Order the Rev A list ($1,014) in week 0 as well** (spec 9.4), so the parts are in hand for the week-3 build. Start the hot Rev A tests only once the rig repeats within ±5 % (spec F0).
4. **Order the Rev B parts** as soon as the Rev A geometry holds: MJF shells with the taller 7530 cap, SLA light guides, JLC boards. Order the printed fan wheels, outrunners and ESCs early (lead 9.7). Rev B totals $2,949, including about $710 of import duty on the China parcels.
5. **Before you show any V2 detail in public, file the provisional patent** (lead section 6). That includes photos of Rev B, renders and units handed to anyone without an NDA.
6. **Fix the landing page now.**
   - Remove the $49 VIP and $69 early-bird tiers.
   - Keep $79 only as a limited early-bird tier, capped at about 300 units.
   - Launch price $89, retail $99 (lead D8).
   - Do not take paid reservations until the price and terms are final.
7. **Have the tariff rate checked before you set any price** (section 5.4 says what to check). It is the largest cost input you do not control.
8. **Size the campaign honestly** (section 7). With the spec's tooling and the certification, legal and insurance costs, a campaign at $89 must reach about 9,600 backers (about $852k pledged) to pay for delivery. That is about 3.0 times the best campaign in this category (AirHood, 3,153 backers). Agree with the lead which levers in section 7.4 to use before you set a funding goal.
   - That 9,600 assumes an organic-led campaign (marketing 10 % of pledges). Your 17-step plan runs paid Meta ads before and during the campaign. At K12's ad-driven level (27 % of pledges) the same campaign needs about 72,500 backers at $89, or 19,125 at $99 (`levers`, `breakeven`). Keep paid ads to a small, measured test unless the price rises.
9. **Re-run this model when the first three quotes per commodity arrive** (K12). They replace most of the unverified numbers below.

---

## 2. Headline numbers

| Number | Value | Note |
|---|---|---|
| Prototype spend, all three stages (required items) | $4,623 | 14 % reusable instruments, tools, safety gear; 16 % import duty |
| Materials per lid at 1k / 10k (D3 parts: spec D1 prices + lead changes) | $38.07 / $27.50 | recalled base (spec D1 4.1, K12); lead changes unverified |
| Ex-works at 1k / 5k / 10k | $49.26 / $37.90 / $33.58 | spec basis (sum of nominals) |
| Landed at 1k / 5k / 10k, 25 % tariff | $69.60 / $52.08 / $45.97 | tariff unverified |
| Landed at 10k after cost-down, 10 % / 25 % | $36.00 / $42.02 | spec D1 4.3 cost-down path |
| Pilot unit cost, 50 / 300 units, landed at 25 % | $322 / $157 | no hard tooling |
| Hard tooling (spec list less the check-skirt, plus four added items) | $94,000 | +/-30 % |
| Lid mass, D3 parts (CAD v3; D1 was 944 g) | 1,098 g | 2 g under the 1,100 g limit; all-silicone rim 1,053 g; 3.2 mm glass with the trim band 1,134 g, over it |
| All one-time costs, CM route | $202,204 | prototypes to first production |
| Contribution per backer at $89, 5k units, 25 % | $11.02 | after fees, fulfilment, reserve, 10 % marketing |
| Contribution per backer at $79, 5k units, 25 % | $3.07 | $79 retail loses money at 1-5k in every retail channel |
| Backers needed to fund delivery at $89 / $99 / lead mix, 25 % | 9,575 / 7,225 / 9,650 | AirHood reached 3,153, Oilvent 2,054 (R01, R02) |
| Cartridge: landed each at 1k / 10k tier; 3-pack ($24.99) contribution on own site | $3.67 / $2.63; $3.90 to $7.03 | 30 cooks per cartridge is an estimate |

*(table `headline`; 25 % tariff is the reference case; see section 5.4)*

The short version:
- At 1,000 to 5,000 units the lid lands in a US warehouse at about **$52 to $70**. A $79 retail price cannot carry that once delivery, fees and returns are paid (lead D8).
- **At 1,000 units, $89 and $99 barely cover each unit's own cost.** At 5,000 they leave $11 to $19 per backer.
- **The one-time costs set the scale.** They are about **$162k after the campaign** (tooling, certification, legal, insurance, contingency) and about **$40k before it**. The campaign size needed to pay for them is the real constraint (section 7).
- **Plainly: at $89 to $99 the campaign does not pay for the tooling unless it reaches about 7,000 backers** (7,225 at $99, 9,575 at $89, 25 % tariff). The category's best reached 3,153. Without that, it takes a higher price, outside money, or a pilot run first (sections 7 and 9).
- **What the lead's section 9 changed in cost:** the flat mini-pleat cartridge costs $0.43 more than D1's radial pack at 1k ($2.83 against $2.40); the red LEDs, the load switch and the 3 A pack connector add $0.47; the Ø148 basket and the deleted check-skirt save $0.23; the heavier nut with its locking tab adds $0.09. With the CAD v3 masses, ex-works rises by $0.75 at 1k (to $49.26) and $0.54 at 10k (to $33.58). The lead's "about $48.5 / $37.3 / $33.0" (lead 9.1) becomes about **$49.3 / $37.9 / $33.6**.

---

## 3. Prototype shopping lists

**How to read the lists.**
- Prices are single-unit US prices from the named report. Check the cart before paying; listing prices move.
- A URL is shown only where a P-report gives one.
- "ORDER FIRST" marks long-lead items: glass samples, honeycomb, media samples, donor mini-pleat panels, OEM cartridge samples, custom prints (fan wheels included) and boards.
- "optional" items are left out of the totals.
- Import duty is now charged on every China parcel, because the duty-free threshold is suspended (K12 4.4). The model carries 30 % of value plus $20 handling per parcel. That rate is unverified.

**What lead sections 8 and 9 change in the prototypes.**
- Order glass samples at R 172 or on a 62 to 68 mm-rise form (lead 8.2).
- Build the basket at Ø148 with a flat tray and a 2 mm lip (lead 9.2).
- **Test cartridges are discs cut from an off-the-shelf mini-pleat panel** with 10 to 12 mm pleats, potted into a printed Ø140 ring (lead 9.2). No hand-pleated radial star, no pleating comb, no hot-melt beads: the polyamide hot melt and its glue gun are gone from the lists.
- The check-skirt is out of the baseline (lead 9.2). Cast one only if you run it as the optional experiment.
- The Delta bench blower (G0-20) is required; the anemometer (RA-45) stays optional (lead 9.7).
- The light ring is the 24-pixel ring (RA-21, RB-22; lead 9.6). The pack connector is rated 3 A or more (XT30, never JST-PH), and a high-side switch makes "off" a true off (RA-46; lead 9.6).
- **Rev B fan (lead 9.7):** the planned route is a printed 80 mm wheel on a small outrunner with a sensorless ESC (RB-19, RB-20). The fallback is a taller swap-in cap (+14 mm) that takes the Same Sky 7530 (RB-21, RB-05), so Rev B never waits on the wheel. Rev B runs tethered from the Rev A electronics box until the in-head board arrives.
- The first prototype keeps an all-silicone donor rim; the stainless trim band is the production baseline (lead 8.4). The donor rims fit 10 to 12 in pans, so the 12.5 in seat gets a cast ring (RB-24; lead 9.7).

**What lead section 10 changes (binding, added after this revision; not yet costed).** The basket becomes a stepped one (solid Ø148 drum, solid flange, perforated cone, dish floor), the cartridge widens to a Ø146 frame with a Ø138 pleat field and seals on a ledge, the cap ends in a nozzle lip with 12 ribs, and the puck becomes one drum with a 4 mm outlet seam (lead 10.2, 10.3). The rows that will change are RA-30 and RB-12 (basket blanks), RB-13 (OEM samples), RB-21 (taller cap) and the basket tooling in 6.1. Until CAD V4 gives the flat patterns: build the D3 basket first (the fog test needs it as the "as drawn" case), and buy donor mini-pleat panels with a face of at least 146 × 146 mm so the same panels serve both sizes. The fallback hole ring in the PC dome (lead 10.4, 10.7) needs only the hole saw and aluminium tape you already have.

### 3.1 Gate 0: filter test rig with the Delta bench blower and your V1 blower

**Purpose:** spec tests F0 and F1.
- Measure the pressure drop and the particle efficiency of flat media sheets at 5.3 cm/s.
- Then test discs cut from a mini-pleat panel (G0-22), potted into printed Ø140 rings, at cold-equivalent Low, Medium and High flows. High needs the Delta (G0-20); your V1 blower reaches only Low and Medium (spec 4.4).
- Pass mark: the rig repeats within ±5 % in pressure drop and ±5 points in efficiency.

**What to look for in a donor panel (G0-22).** P02 found no panel with the right pleat depth, so this item is unverified. Look for:
- a flat "mini-pleat" panel (pleats held by thin glue beads or threads, not by metal separators);
- pleats 10 to 12 mm deep, so the panel is about 10 to 15 mm thick;
- a pleat pitch of about 2 to 3 mm (count the pleats over 50 mm: 17 to 25);
- a face of at least 140 × 140 mm for each Ø132 disc;
- glass-fibre (HEPA or EPA-type) media if you can tell. Many panel filters use a charged synthetic: that is fine for fit, flow and pressure, but take efficiency from the glass sheets (G0-07, G0-08), as spec 4.4 says.

Replacement filters for small panel-type air purifiers are the place to start. Measure one with calipers before you buy more.

| ID | Item | Exact part | Vendor | URL (from P-report) | Unit | Qty | Subtotal | Status (source) | Flag |
|---|---|---|---|---|---|---|---|---|---|
| G0-01 | Bench suction source | Founder's V1 blower (97x33 class per P01; 12 V, 0.25 A rated) | owned | - | $0.00 | 1 | $0.00 | owned; lead D6(a); P01 s3.3 |  |
| G0-02 | Bench power supply | 0-30 V, 5 A, adjustable current limit (any brand) | electronics retailer | - | $55.00 | 1 | $55.00 | recalled; K08 s8.2 P17 ($50-60) |  |
| G0-03 | Differential pressure sensor | Sensirion SDP810-500Pa (I2C) | DigiKey / Mouser | - | $35.00 | 2 | $70.00 | recalled; K08 P16 ($30-40); K10 C7 |  |
| G0-04 | Logger microcontroller | Seeed Studio XIAO RP2040 | Seeed / DigiKey | - | $5.40 | 1 | $5.40 | web-confirmed; P03 #7 (launch price; resellers $5-13) |  |
| G0-05 | PM sensor, upstream and downstream | Plantower PMS5003 (or Sensirion SPS30) | Adafruit / Amazon | - | $20.00 | 2 | $40.00 | recalled; K10 C7 ($15-55) |  |
| G0-06 | Printed rig parts | Filament (PETG or ASA) for the 100 mm duct, flat-sheet holder, ISO orifice plate, Ø140 rings and test caps for the cut discs, a printed Ø148 basket for the path test | makerspace / own printer | - | $25.00 | 1 | $25.00 | recalled; K06 A7; spec F0, F1 |  |
| G0-07 | Particulate media, D3 candidate 1 | F9/E10-low wet-laid glass-microfibre media, about 1 m2 sample | Ask Hollingsworth & Vose, Lydall/Alkegen or Ahlstrom for samples; else a 'glass fibre filter media' sheet (Amazon/eBay) | - | $40.00 | 1 | $40.00 | part unverified, price recalled; K06 A7/A8 ($15-40/m2, LOW); no P02 source | ORDER FIRST |
| G0-08 | Particulate media, D3 candidate 2 | E10 wet-laid glass-microfibre media, about 1 m2 sample | same as G0-07 | - | $40.00 | 1 | $40.00 | part unverified, price recalled; K06 A7 ($15-40/m2, LOW) | ORDER FIRST |
| G0-09 | Particulate media, D3 candidate 3 (charged H12-H13 composite) | Levoit Core Mini-RF compatible 3-in-1 H13 filter, 2-pack (third party); cut for media | Walmart Business | https://business.walmart.com/ip/2-Pack-Core-Mini-Replacement-Filter-Compatible-with-Levoit-Core-Mini-Air-Purifier-3-in-1-H13-True-HEPA-Filter/19886202195 | $19.99 | 1 | $19.99 | web-confirmed; P02 #1 |  |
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
| G0-22 | Donor mini-pleat panels for the test cartridges (lead 9.2) | Flat mini-pleat panel filter: pleat depth 10-12 mm, pitch about 2-3 mm, face at least 146 x 146 mm (one disc per square: a Ø132 field for D3, a Ø138 field in a Ø146 frame for lead section 10), glass-fibre (HEPA/EPA-type) media preferred | not scouted: P02 found no panel with these numbers; look among replacement filters for small panel-type air purifiers | - | $25.00 | 3 | $75.00 | unverified; lead 9.2; spec 4.4, Issue 22; P02 has no suitable panel | ORDER FIRST |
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

**Purpose:** spec tests A1 to A5 on electric and induction hobs, with the CBM-7530BF-150 in a printed adapter deck (lead D6b). A5 sets the first Medium value, starting at 3.65 L/s (lead 9.3). The printed 80 mm wheel is now the Rev B fan and is in the Rev B list (lead 9.7). The electronics box built here (charger, boosts, XIAO, 24-pixel ring, fan-supply switch) also drives Rev B until its own board arrives.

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
| RA-30 | Basket and guard blanks | Laser-cut 0.76 mm 304: Ø148 tray disc with a 2 mm lip (lead 9.2), 11.5 mm perforated band under a plain 3 mm band (3 mm holes, 4.5 mm hex), inlet-guard disc | SendCutSend | - | $45.00 | 1 | $45.00 | part web-confirmed, price unverified; P04 s2 (0.76 mm thinnest 304; $39 minimum order) |  |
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
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $0.00 | unverified (K12 4.4) |  |
|  | **Rev A total (required)** |  |  |  |  |  | **$1,014.17** | optional extra $145.00 |  |

*(table `proto_Rev_A`)*

**Safety, Rev A.**
- **Lithium cells.**
  - Run the electronics as a tethered pod on the counter first, with the dummy cell (RA-12) in the head. This is K08 stage A.
  - The dummy cell is an aluminium slug. Never use a dead or discharged Li-ion cell as a dummy (K11 13.3, auditor's correction).
  - A live cell goes on the lid only after the dummy-cell temperatures pass: 45 °C in normal cooks (test S1) and, in the fan-off abuse test, 60 °C goal / 75 °C must (test S2; spec R13).
  - With a live cell, abort the test if the cell NTC reads 55 °C (lead 9.5; K08 8.1).
  - The protected 35E (RA-09) is rated for only 60 °C. Use it on the bench, never over a pan.
  - Use the 30Q only behind a protection board of 5 A or more, the 72 °C cut-off and a 5 A fuse, all fitted from the very first power-up (lead 9.5).
  - Never solder to a cell (K08 8.7 rule 1). The bare 30Q goes in the Keystone holder (RA-13); wire the protection board to the holder's pins.
  - Keep bare cells in a plastic case, never loose in a pocket or a bag with metal.
  - Do not use TP4056/DW01 boards or MT3608 boosts (P03). Do not use JST-PH on the pack: it is rated about 2 A per contact; use XT30 (lead 9.6).
  - Check connector polarity with a meter before you plug in (K08).
  - Charge in the lithium bag on a non-flammable surface, never unattended and never inside a hot lid.
  - If a cell gets hot, swells, hisses or smokes: unplug the charger and, if it is safe, lift it with tongs into a metal pot with a lid and take it outdoors. Keep a fire blanket and an extinguisher at hand (spec 4.4).
- **Hot surfaces.**
  - The stainless cover, the tray and the basket can reach 150 to 215 °C in abuse tests (spec 6.3).
  - Use gloves.
  - Read stainless temperatures only on a dot of high-temperature paint.
- **Glass.**
  - The Walfos donor lid (RA-04) is tempered glass. Take the silicone rim off.
  - Never cut, drill or grind the glass: it shatters.
- **Food contact.**
  - PPS-CF and PAHT-CF prints are not food-contact materials (P04).
  - Do not eat food cooked under a lid that has printed parts below the glass.
- **Gas hobs.**
  - No gas cooking with the fire stop enabled until the gas-stove test (A3) has set the thresholds (lead 9.4). In plain words: no gas cooking with the prototype until A3 is done. On that one test the fire stop only logs, the 170 °C thermostat stays in the fan supply as the fire cut, the cell is the dummy, a second person stays at the hob with the fire kit, and it never runs on the PC dome (spec 5.3.4, 9.3).
  - Keep the flame within the pan base.
  - Ventilate the room.
- **Fan-supply switch.** Check the 12 V boost's output with EN low before anything else (RA-06). If it is not near 0 V, fit the high-side switch (RA-46) so "off" is a true off (lead 9.6).
- **Hole saw.**
  - Clamp the cover, use cutting oil, wear eye protection and deburr the edge.

### 3.3 Rev B: looks-like, works-like unit, then tempered-glass samples

**Purpose:**
- Two units with the printed puck and head, the 24-pixel light ring and, later, the custom board. The list buys one clear polycarbonate dome (RB-01).
  - Unit 1 on the PC dome: the fan-on tests S1, F2, F3, E1, E2 and U1, on induction or electric only.
  - Unit 2 on the stainless Rev A mule, then on a factory glass sample: the fan-off abuse test S2, with the dummy cell first.
  - The fire test S3 is a deliberate oil fire: it is a lab test after week 8 (`docs/build_and_test_plan.md` 4.20), not part of this list.
- **Never run S2 on the PC dome.** With the fan off it reaches 120 to 140 °C and sags, it is not for gas, and it must not be used for thermal sign-off (K10). Spec 9.4 runs S2 on the Rev A metal dome, as this list does.
- **Fan (lead 9.7).** The planned route is the printed 80 mm wheel (RB-19) on a hobby outrunner with a sensorless ESC (RB-20). P01 found these sold as 2212-class 920 KV motor and 30 A ESC sets, $66.86 for four. A 2212 is larger than the production motor: check it fits the puck hub. The ESC's six-step drive whines (P01, K04), so use this drive for flow, pressure and heat, not for the noise sign-off. **Fallback:** the taller swap-in cap (RB-21, +14 mm) takes the Same Sky 7530 (RB-05), so Rev B never waits on the wheel. Only the printed wheel can reach High.
- **Electronics (lead 9.7).** Rev B runs tethered from the Rev A electronics box until the in-head board (RB-04) arrives. Unit 1 uses the Rev A ring (RA-21); unit 2 gets its own (RB-22).
- **12.5 in seat.** The donor rims fit 10 to 12 in pans. Cast a silicone ring for the 12.5 in seat in a printed mould (RB-24), using the RA-34 silicone (lead 9.7).
- Then the factory glass samples (lead section 7).

| ID | Item | Exact part | Vendor | URL (from P-report) | Unit | Qty | Subtotal | Status (source) | Flag |
|---|---|---|---|---|---|---|---|---|---|
| RB-01 | Clear dome (fan-on only) | LightBulbSurplus 12013-CL clear polycarbonate dome, 12.13 in with 13.13 in flange | LightBulbSurplus | lightbulbsurplus.com/17-x-12-clear-polycarbonate-dome-lens-cover-12013-cl-flanged | $96.61 | 1 | $96.61 | web-confirmed; P04 #4 |  |
| RB-02 | Printed puck and head, 2 sets | MJF PA12 dyed black: upper shell, head shell, neck, service top cap (or battery door; spec Issue 12), floating cap | JLC3DP | - | $90.00 | 2 | $180.00 | recalled; K10 C1 ($10-30 per part) | ORDER FIRST |
| RB-03 | Light guide | Clear SLA halo light guide, three segments, sanded to opal; dividers printed or painted black | JLC3DP / Xometry | - | $20.00 | 2 | $40.00 | recalled; K10 D2 ($60-150 for 5) | ORDER FIRST |
| RB-04 | Custom board, 5 assembled | Ø66 4-layer board in two halves (CAD v3), JLC-assembled: BQ24075-class charger, 24-32-pin MCU, load switch in the fan supply, 12 white + 6 amber + 3 red LEDs, pack connector rated 3 A or more, 12 V boost for the ESC or the 7530 | JLCPCB | - | $300.00 | 1 | $300.00 | recalled; spec 4.4; K10 D2 ($150-400 for 5) | ORDER FIRST |
| RB-05 | Fallback fans for the taller cap, 2 units (lead 9.7) | Same Sky CBM-7530BF-150-493-22 | DigiKey | https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22 | $23.00 | 2 | $46.00 | part web-confirmed, price web-confirmed (sibling); P01 #1 |  |
| RB-06 | Cells for 2 units | Samsung 30Q 18650 (bare) | 18650BatteryStore | https://www.18650batterystore.com/products/samsung-30q | $7.00 | 2 | $14.00 | part web-confirmed, price unverified; P03 #1b |  |
| RB-07 | Pack protection for 2 units | 1S protection board, 5-6 A trip or more, UV 2.8 V | not scouted | - | $4.00 | 2 | $8.00 | unverified; spec 5.3.1 |  |
| RB-08 | Pack thermal cut-off for 2 units | Bourns SC72AAA | DigiKey | https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083 | $1.50 | 2 | $3.00 | part web-confirmed, price unverified; P03 #11 |  |
| RB-09 | Exhaust NTC for 2 units | Analog Technologies ATH10K1R25 | DigiKey | https://www.digikey.de/en/products/detail/analog-technologies/Thermistor-ATH10K1R25/18666326 | $5.00 | 2 | $10.00 | part web-confirmed, price unverified; P03 #10 |  |
| RB-10 | Fire cut in the motor supply | Normally-closed bimetal thermostat, 170 C (provisional rating), 2 A DC or more | not scouted | - | $4.00 | 2 | $8.00 | unverified; spec 5.3.1 (P03 found only 65 C KSD9700 parts) |  |
| RB-11 | Hall switch for 2 units | Micropower omnipolar Hall switch, 1.65-5.5 V, open-drain | not scouted | - | $3.00 | 2 | $6.00 | unverified; spec 5.3.1; electronics.md A3 |  |
| RB-12 | Basket, second iteration, 2 sets | Laser-cut 0.76 mm 304 Ø148 tray with a 2 mm lip + perforated band | SendCutSend | - | $30.00 | 2 | $60.00 | part web-confirmed, price unverified; P04 s2 |  |
| RB-13 | OEM cartridge samples | Flat round mini-pleat disc: Ø132 pleat field in a Ø140 comb frame, 10 mm pleats at 2.5 mm pitch, F9/E10-low glass media, potted (PU or silicone, 140 C or more) to an ember-orange PP-GF30 cap with chimney, Ø66 x 22 mm 200 cpsi honeycomb: sample fee, about 20 pieces, air freight | Round H13 + carbon disc OEMs on Alibaba / Made-in-China (P02 shows a 100 x 20 mm disc) | - | $400.00 | 1 | $400.00 | unverified; P02 s2 (listing band $2.98-4.50 at MOQ 100); spec 4.4, 5.2 | ORDER FIRST |
| RB-14 | Tempered glass samples, factory A | Ø280 x 3.0 mm (3.2 mm for comparison only), Ø92 polished hole, R 172 (66 mm rise) or a stock high-dome form with 62-68 mm rise (lead 8.2); 5 pcs + set-up + courier | Lid factory, e.g. Chaozhou Shixing (named in P04) | - | $420.00 | 1 | $420.00 | unverified; spec 4.4; K10 B4; P04 s2 ($10-30 each + $100-300 set-up + courier) | ORDER FIRST |
| RB-15 | Tempered glass samples, factory B | Same drawing; second factory | Lid factory, e.g. Fujian Master Xiao (named in P04) | - | $420.00 | 1 | $420.00 | unverified; spec 4.4; K10 B4; P04 s2 | ORDER FIRST |
| RB-16 | Grease-resistant finish (optional) | Vapour smoothing or coating of the MJF shells | JLC3DP / US bureau | - | $50.00 | 1 | $50.00 | recalled; K12 3.2.1 (+$3-8 per part) | (optional) |
| RB-17 | Basket finish (optional) | Electropolish / bead-blast lot fee | local plater | - | $150.00 | 1 | $150.00 | recalled; K10 D2 ($100-200) | (optional) |
| RB-18 | Packaging mock-up (optional) | Retail-look box mock-up | local print shop | - | $100.00 | 1 | $100.00 | recalled; K10 D2 ($50-150) | (optional) |
| RB-19 | Rev B fan wheel (lead 9.7, planned route) | Printed 80 mm backward-curved wheel, 7 blades, high-temp SLA or MJF PA12-GF, hub to suit the RB-20 motor | JLC3DP | - | $25.00 | 3 | $75.00 | recalled; spec 5.1; K10 C1 ($10-30); spec 4.4 ($10-40) | ORDER FIRST |
| RB-20 | Rev B fan drive (lead 9.7, planned route) | Hobby 2212-class 920 KV outrunner + 30 A sensorless ESC, lot of 4 sets | eBay | - | $66.86 | 1 | $66.86 | web-confirmed; P01 s3.6 ($66.86 for 4 sets) |  |
| RB-21 | Taller swap-in cap for the 7530 fallback (lead 9.7) | MJF PA12 dyed black upper shell, 14 mm taller, takes the CBM-7530 (RB-05) | JLC3DP | - | $25.00 | 2 | $50.00 | recalled; K10 C1 ($10-30 per part) | ORDER FIRST |
| RB-22 | Light ring for unit 2 (lead 9.6: 24 pixels) | Adafruit NeoPixel ring, 24 x 5050 RGBW (65.5 mm OD) | Adafruit | https://www.adafruit.com/categories/184 | $19.95 | 1 | $19.95 | web-confirmed; P03 #8 |  |
| RB-23 | Bench motor for the printed wheel (optional) | Nidec 24H brushless motor with built-in driver (e.g. 24H055M020) | eBay | https://ebay.com/itm/385896755465 | $16.00 | 2 | $32.00 | web-confirmed; P01 #4 ($13.49-18.81) | (optional) |
| RB-24 | 12.5 in seat rim ring (lead 9.7) | Printed PETG mould for a cast silicone rim ring (cast with RA-34) | own printer / makerspace | - | $20.00 | 1 | $20.00 | unverified; lead 9.7; spec 4.4 |  |
| RB-25 | Wheel speed (optional) | Handheld optical tachometer (reflective-tape type) | Amazon | - | $20.00 | 1 | $20.00 | unverified; estimate | (optional) |
|  | Import duty + handling, China parcels (30 % + $20/parcel) |  |  | - |  |  | $705.50 | unverified (K12 4.4) |  |
|  | **Rev B total (required)** |  |  |  |  |  | **$2,948.92** | optional extra $352.00 |  |

*(table `proto_Rev_B`)*

**Safety, Rev B.**
- **Polycarbonate dome** (K10, spec 4.4).
  - Use it only with the fan running, on induction or electric (never gas), with the pan at or below 230 °C, and never unattended.
  - With the fan off it reaches 120 to 140 °C and sags. So never use it for S2 (fan-off) or S3 (fire), and never for thermal sign-off.
  - If the air-wash short-circuits, as the final-geometry CFD shows (an axisymmetric still-air model, not a measurement), the dome can run near 118 °C inside. The first hot run on it uses a 180 °C pan with thermocouples on the dome; stop if the PC passes 110 °C anywhere (`docs/build_and_test_plan.md` section 1).
  - Clean it with mild soap only; alcohol crazes it.
- **Glass samples.**
  - Tempered glass can break without warning (nickel-sulfide inclusions, edge damage, thermal shock).
  - Inspect the edge and the hole for chips before any heating.
  - Wear cut-resistant gloves and eye protection when handling samples, and run the thermal-shock and fragmentation tests (S4) behind a shield.
- **Fire test S3.**
  - It is a deliberate oil fire. Never at home, never in any kitchen, and never run by you alone.
  - It runs only at a test lab, by a trained operator in a fire-rated bay or outdoor fire-training area (a university fire-protection lab, or the safety lab at a preliminary design review), on the stainless mule or a glass sample, after week 8 (`docs/build_and_test_plan.md` 4.20). Its cost is in the post-week-8 lab budget, not in this list.
  - At home you check the fire trips with controlled heat and no flame (build plan T16).
- **Lithium.** Run S1 and S2 with the dummy cell first, as in Rev A. A live cell in S2 only in a fire-safe area, aborted at 55 °C (spec 9.3; lead 9.5).
- **Hobby ESC and outrunner.** An RC-style ESC can spin the motor as soon as it sees a throttle signal. Keep the guard on the wheel, hold the signal at zero while you power up, and keep fingers clear (general practice).
- **Showing the units.** Units handed to anyone else need the provisional patent filed first. Follow K11's pilot rules:
  - a written agreement;
  - electric or induction only until the gas tests are done;
  - never left running unattended;
  - units collected back at the end.

### 3.4 Totals and what to order first

| Stage | Parts | Instruments, tools, safety (reusable) | Duty + handling | Total (required) | Optional extras |
|---|---|---|---|---|---|
| Gate 0 | $348 | $280 | $32 | **$660** | $100 |
| Rev A | $659 | $355 | $0 | **$1,014** | $145 |
| Rev B | $2,243 | $0 | $706 | **$2,949** | $352 |
| Overall | $3,251 | $635 | $738 | **$4,623** | $597 |

*(table `proto_totals`)*

**Order first: in week 0** (requests and samples with weeks of lead time):
- G0-07 and G0-08: glass media samples.
- G0-10 and G0-11: honeycomb samples.
- G0-22: donor mini-pleat panels (check one first).
- RB-13: OEM cartridge samples (RFQ for the flat mini-pleat disc).
- RB-14 and RB-15: glass samples from two factories.

**Order first: the day the design files are ready** (they cannot be ordered before; 1 to 3 weeks each):
- RB-19: the printed fan wheels, as soon as the wheel and hub are drawn (lead 9.7).
- RB-02, RB-21 and RB-03: MJF prints with the taller 7530 cap, and SLA light guides, once the Rev A geometry holds.
- RB-04: JLC boards, once the schematic and layout are done.

**Against the spec's budget.** Spec D1 4.4 budgets about $550 of parts plus $250 of instruments for Gate 0 and Rev A, and $1,300 to $1,600 for Rev B. Spec D3 4.4 quotes this list. The list comes to $4,623, $405 more than the section-8 version ($4,218): the Delta blower is required, the donor panels and potting silicone replace the hand-pleating materials, the ring is the 24-pixel one, and Rev B now carries its fan (wheels, outrunner and ESC sets, taller caps: $192 before duty). Against D1's budget, the difference is in:
- import duty on China parcels (about $740), which the spec leaves out;
- a full instrument and safety kit ($640 of reusable items, the Delta blower included; borrow what the makerspace has);
- two glass-sample lots (lead D2);
- two printed Rev B sets and the Rev B fan route (lead 9.7);
- two cell types (lead D7).

---

## 4. Production BOM by sub-assembly

Source: the D3 part list (spec 4.1). Each line starts from the spec D1 4.1 price of the part it replaces; the lead's binding changes are priced on top (table `bom_changes` below). Costs are ex-works component prices in USD, before scrap, labour and the contract manufacturer's overhead (those are added in section 5).
- All spec D1 line prices are **recalled** (spec D1 4.1 on the K12 method). Every change on top of them is **unverified**. None is quoted.
- The 5k column is interpolated (power law between 1k and 10k).
- Masses are CAD v3 (the run of 08:23 UTC, which carries the D3 cartridge and basket; spec 4.1, 4.2). They are estimates until weighed.
- Line numbers follow spec 4.1 (2a is the rim trim band).

| Sub-assembly | # | Part (D3) | Material / process | Mass g (CAD v3) | Spec D1 price @1k | $ @1k | $ @5k (interp.) | $ @10k | K12 line @1k |
|---|---|---|---|---|---|---|---|---|---|
| Dome | 1 | Dome glass Ø280 x 3.0 mm, R 172 (66 mm rise), Ø92 polished hole, graphite frit bands | Tempered soda-lime float; cut, edge, drill, frit, bend on a stock high-dome form, temper | 541 | $3.20 | $3.35 | $2.75 | $2.52 | 3.50 (300 mm x 4 mm) |
| Dome | 2 | Stepped rim, 4 seats for 10-12.5 in pans (r 126-165), platinum silicone 55A, heat-stabilised, warm grey | Compression moulded, post-cured; moulded bead for the trim band | 94 | $1.90 | $2.35 | $1.90 | $1.73 | 2.70 (200 g rim) |
| Dome | 2a | Rim trim band, brushed 304, 0.3 mm x about 19 mm, about Ø300 (baseline; not fitted in the all-silicone fallback) | Roll-form, weld, brush; held by a rolled edge over the rim's moulded bead, no adhesive (lead 9.8) | 45 | $0.00 | $1.20 | $0.90 | $0.80 | none |
| Hub and nut | 3 | Hub, PPS-GF40 food-contact grade | Injection, slides for the external thread | 34 | $1.10 | $1.13 | $0.86 | $0.77 | 2.60 for collar + clamp ring (304) |
| Hub and nut | 4 | Clamp nut + 6 posts (landing on the cartridge cap at r 58) + locking tab, PPS-GF40 | Injection, unscrewing core | 23 | $0.70 | $0.79 | $0.59 | $0.52 | (in line 3) |
| Hub and nut | 5 | Glass gaskets G1, G2, LSR 50A, 1.5-2 mm thick (lead 9.8); no check-skirt (lead 9.2) | LSR moulding | 11 | $0.45 | $0.37 | $0.28 | $0.25 | 1.00 (gasket set) |
| Basket | 6 | Basket cup Ø148, 304, 0.35 mm: plain 3 mm band, perforated band about 40 % open, flat tray with a 2 mm lip, hooks onto the cap skirt | Shallow draw, pierce, trim, form hooks; bead-blast, weld, electropolish, passivate (lead 9.8) | 55 | $2.40 | $2.35 | $1.85 | $1.67 | 2.90 (basket) |
| Basket | 7 | Flame-trap sleeve, 2 x 40-mesh 304 (0.18 mm wire), 11.5 mm tall | Cut, roll, laser-weld inside the band | 9 | $0.70 | $0.60 | $0.44 | $0.39 | 0.70 (mesh pad) |
| Cartridge | 8 | Cartridge, fitted: flat mini-pleat disc (Ø132 field in a Ø140 comb frame, 10 mm pleats) potted to an ember-orange cap with chimney; honeycomb; LSR seals G4, G5; magnet; pouch | Filter OEM: pleat, load into the comb frame, cut round, pot to the cap skirt (PU or silicone, 140 C or more), insert honeycomb, 2K seals | 83 | $2.40 | $2.83 | $2.22 | $2.00 | 1.80 each (two-cartridge line 3.60) |
| Puck | 9 | Puck deck + skirt + bellmouth + hooks, PBT-GF30 V-0 (PPS-GF40 if tests A3/S2 require it) | Injection | 26 | $0.90 | $0.84 | $0.63 | $0.56 | (6-part plastics set 4.60) |
| Puck | 10 | Upper shell (skin, motor boss, struts, drop lip, reveal liners), PBT-GF20 V-0 | Injection, VDI 24-27 texture | 41 | $0.90 | $1.12 | $0.85 | $0.76 | (in plastics set) |
| Puck | 13 | Inlet guard (304, 0.5 mm perforated) + PET felt liners | Pierce; die-cut | 10 | $0.45 | $0.45 | $0.34 | $0.30 | none |
| Fan | 14 | Fan: Ø80 backward-curved wheel + outer-rotor 5 V BLDC, balanced G2.5, rated 120 C continuous (lead 9.4) | Fan OEM, custom wheel tool | 32 | $4.50 | $4.50 | $3.55 | $3.20 | 4.00 (75-85 mm BLDC) |
| Grip head | 11 | Head shell, neck, service top cap, PBT V-0 (battery access still open, spec Issue 12) | Injection, family tool | 19 | $1.20 | $1.12 | $0.84 | $0.74 | (in plastics set) |
| Grip head | 12 | Halo light guide, three segments with black dividers (material and flammability class open, lead 9.8) + floating cap (PBT) | Injection, polished tool | 4 | $0.50 | $0.50 | $0.39 | $0.35 | 0.47 (light pipe) |
| Electronics | 16 | PCBA Ø66 4-layer in two halves, about 80 placements: 24-32-pin MCU, load switch in the fan supply, 12 white + 6 amber + 3 red LEDs, no accelerometer; coated, programmed, tested | SMT, conformal coat, flash, test | 9 | $6.80 | $6.65 | $5.37 | $4.90 | 3.60 (2-layer, Chinese parts) |
| Electronics | 17 | Harness/FPC, glass-bead exhaust NTC, 170 C NC thermostat, Hall, grommets, screws, inserts, USB-C receptacle, G3 seal | Purchased | 11 | $1.00 | $1.00 | $0.78 | $0.70 | 0.95 (hardware, wiring, NTC leads) |
| Cell pack | 15 | Cell pack: 18650 3.0 Ah 30Q class (75 C discharge), protection 5 A or more, 72-77 C resettable TCO, NTC, 5 A fuse, keyed latching connector rated 3 A or more (not JST-PH) | Pack house, UN 38.3 + IEC 62133-2 | 50 | $3.80 | $3.92 | $3.32 | $3.09 | 2.70 (cell + TCO, no pack) |
| Packaging | 18 | Kraft box for a Ø332 lid about 126 mm tall, pulp cradle (glass rim-supported), manual, 0.5 m USB-C cable | Print and pack vendor | - | $2.80 | $3.00 | $2.45 | $2.25 | 2.90 + cable 0.65 |
| **Total** |  | **Materials, D3 (spec D1 4.1 prices + lead sections 3, 8 and 9)** |  | **1,098** (+465 packaging) | **$35.70** | **$38.07** | **$30.32** | **$27.50** | 36.40 (K12 base V2) |

*(table `bom_lines`)*

**What the lead's decisions changed, line by line.** Every row below is a change to a spec D1 price. Rows from lead sections 3 and 8 were in the earlier model; section 9 rows are new. Masses are in the lines above, not here.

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
| Lead section 8 (geometry) | 10 | Lead 8.5: upper shell 41 g against 25 g (CAD v3 skin; spec Issue 4 may thin it) | unverified; plastics by weight | $0.22 | $0.16 |
| Lead section 8 (geometry) | 11 | Lead 8.5: head shell, neck and top cap 19 g against 25 g | unverified; plastics by weight | -$0.08 | -$0.06 |
| Lead section 8 (geometry) | 18 | Lead 8.4-8.5: box for a Ø332 lid about 126 mm tall (+18 % volume) | unverified | $0.20 | $0.15 |
|  |  | **Subtotal, lead section 8 (geometry)** |  | **$2.11** | **$1.48** |
| Lead section 9 (rulings) | 4 | Lead 9.2, 9.8: nut posts land on the cap at r 58; locking tab; 23 g against 16 g | unverified; plastics by weight | $0.09 | $0.07 |
| Lead section 9 (rulings) | 5 | Lead 9.2: check-skirt G6 deleted (about -$0.12); lead 9.8: G1, G2 1.5-2 mm thick (about +$0.04) | unverified; K12 3.4 gaskets $0.05-0.35 each | -$0.08 | -$0.05 |
| Lead section 9 (rulings) | 6 | Lead 9.2: Ø148 shallow cup with a flat tray (about 15 % less sheet than D1's deep cup, one forming stage fewer); lead 9.8 adds passivation | unverified; area-scaled | -$0.05 | -$0.03 |
| Lead section 9 (rulings) | 7 | Lead 9.2: flame-trap band 11.5 mm tall, sleeve 9 g against 13 g (about 30 % less mesh) | unverified; mesh is about half of the line cost | -$0.10 | -$0.06 |
| Lead section 9 (rulings) | 8 | Lead 9.2: flat mini-pleat disc, re-costed element by element (table cartridge_elements) | unverified build-up on spec D1 prices; see cartridge_elements | $0.43 | $0.30 |
| Lead section 9 (rulings) | 15 | Lead 9.6: keyed latching pack connector rated 3 A or more instead of JST-PH | unverified (pair about $0.15-0.25 against $0.05-0.08, recalled) | $0.12 | $0.09 |
| Lead section 9 (rulings) | 16 | Lead 9.6: three red LEDs with resistors and a driver channel | unverified allowance | $0.10 | $0.07 |
| Lead section 9 (rulings) | 16 | Lead 9.6: load switch in the fan supply, driven by the hardware interlock chain (load-switch IC, or P-MOSFET and gate parts) | unverified (about $0.15-0.35 at 1k, recalled) | $0.25 | $0.18 |
|  |  | **Subtotal, lead section 9 (rulings)** |  | **$0.76** | **$0.57** |
| **D3 materials** |  |  |  | **$38.07** | **$27.50** |

*(table `bom_changes`; statuses as in the script)*

- **Lead section 3 (controls)** takes the accelerometer out of the baseline: -$0.50 at 1k.
- **Lead section 8 (geometry)** adds **$2.11 at 1k and $1.48 at 10k**. The trim band is the biggest item ($1.20). The rim is priced by weight at its CAD v3 mass (94 g). Moulded plastic parts whose CAD v3 mass differs from D1's are re-priced at about $0.013 per gram at 1k (resin plus cycle time, the rate the earlier section-8 estimate used; unverified). The upper shell is the largest of these: CAD v3 draws it at 41 g, and spec Issue 4 may thin it.
- **Lead section 9 (rulings)** adds **$0.76 at 1k and $0.57 at 10k**:
  - the flat mini-pleat cartridge, +$0.43 (table `cartridge_elements`, section 8);
  - the load switch in the fan supply, +$0.25; three red LEDs, +$0.10; the pack connector rated 3 A or more, +$0.12 (lead 9.6);
  - the nut with posts at r 58 and a locking tab, +$0.09 (lead 9.2, 9.8);
  - the Ø148 basket with a flat tray and its 11.5 mm flame-trap band, -$0.15; the deleted check-skirt less the thicker glass gaskets, -$0.08 (lead 9.2, 9.8).
- **MCU (lead 9.6: 24 to 32 pins).** The ATtiny3217 in the spec's board is a 24-pin part [recalled], so the baseline price does not change. If the signal count (about 22 to 24, `docs/electronics.md` B2.6) forces a 28- or 32-pin part of the same class, expect about the same price [unverified]. The cost-down step changes instead (section 4, `cost_down`).
- **Temperatures (lead 9.4).** Hot-side parts rated 120 °C continuous are already the spec's materials (PPS hub and nut, PBT deck, PP-GF30 cap, potting rated 140 °C or more). If tests A3 or S2 force the deck to PPS-GF40, that is a later cost change.

**Mass.** The lid comes to **1,098 g** with the CAD v3 parts: 2 g under the 1,100 g hard limit (lead 8.6). The all-silicone rim gives 1,053 g. With 3.2 mm glass and the trim band it is 1,134 g, over the limit (spec 4.2; lead 9.8). The 1.5 to 2 mm glass gaskets of lead 9.8 add 3 to 7 g that CAD v3 does not yet carry (it draws 1.2 mm), so the baseline lid is at or just over the limit (spec Issue 4). The gasket price above already allows for the thicker gaskets.

**Where a web price anchors a line** (all from the P-reports; none is a quote for our part):
- Glass: stock 30 cm lids sell at $1.10 to 1.30, and silicone-rim lids at $1.60 to 3.00 FOB (P04). A custom hole has not been quoted.
- Fan: catalog 7530 blowers are $9.75 to 10.21 at 200 to 600 pieces (P01). That is about twice the custom-fan line, which is why the spec picks a custom fan.
- Honeycomb: $1 to 2 per 100 × 100 × 50 mm block at volume (P02). Our Ø66 × 22 mm plug is about 15 % of a block.
- Cartridge: round H13 + carbon discs (100 × 20 mm) are catalogue items at a $2.98 to 4.50 listing band at MOQ 100 (P02). The D3 disc ($2.83 at 1k) sits just below that band at ten times the quantity.
- PCBA chips: BQ24075 $0.47 to 0.56, TPS61022 $0.86, ATtiny3217 $0.97 to 1.02 at 1k (P03).
- Magnets: N42SH $0.35 at 25k (P04).

| Sub-assembly | Mass g | $ @1k | $ @10k | Share of cost @1k | $ @50 (pilot route) | $ @300 (pilot route) |
|---|---|---|---|---|---|---|
| Dome | 681 | $6.90 | $5.05 | 18 % | $38.90 | $19.70 |
| Hub and nut | 68 | $2.29 | $1.54 | 6 % | $60.70 | $9.30 |
| Basket | 64 | $2.95 | $2.06 | 8 % | $18.00 | $11.00 |
| Cartridge | 83 | $2.83 | $2.00 | 7 % | $9.50 | $5.30 |
| Puck | 77 | $2.41 | $1.62 | 6 % | $28.00 | $21.00 |
| Fan | 32 | $4.50 | $3.20 | 12 % | $17.00 | $14.00 |
| Grip head | 24 | $1.62 | $1.09 | 4 % | $21.60 | $16.50 |
| Electronics | 20 | $7.65 | $5.60 | 20 % | $26.00 | $13.40 |
| Cell pack | 50 | $3.92 | $3.09 | 10 % | $15.50 | $6.70 |
| Packaging | (465, not in lid) | $3.00 | $2.25 | 8 % | $8.50 | $5.10 |
| **Total** | **1,098** | **$38.07** | **$27.50** | 100 % | **$243.70** | **$122.00** |

*(table `bom_subassemblies`; the pilot columns are explained in section 5.2)*

**Reading.**
- Electronics, dome, fan and cell are 60 % of the material cost.
- The dome (glass, rim, trim band) is 62 % of the mass.
- K12's rule of thumb: $1 of BOM becomes about $1.28 ex-works and $1.41 to $1.99 landed on its Plan basis. Each $1 of landed cost moves a Kickstarter price floor by about $1.30 and a retail price floor by $1.40 to $2.00 (K12 8). So $1 of BOM saved lowers the retail price floor by about $2 to $4.

**Cost-down path at 10k (spec D1 4.3).** No change to filtration, safety or materials. One step changes: the spec named a CH32V003-class MCU, which comes in 20 pins or fewer [recalled], outside the 24 to 32 pins of lead 9.6 (spec Issue 11). This model takes a low-cost 24- to 32-pin part instead and saves $0.60 rather than $0.85 [unverified; no part chosen]:

| Cost-down step at 10k (spec D1 4.3; MCU step changed for lead 9.6; no change to filtration, safety or materials) | Effect |
|---|---|
| Motor wound for one cell + 2-5.5 V sine driver; delete the 5 V boost | -$0.90 |
| Low-cost 24-32-pin MCU instead of the ATtiny3217 class (lead 9.6; unverified saving) | -$0.60 |
| PCBA consolidation | -$0.60 |
| Glass second source | -$0.30 |
| Honeycomb second source | -$0.20 |
| Labour $2.20 -> $2.00 (assumed in the spec script, not in the spec table) | -$0.20 |
| **Ex-works at 10k: before -> after** | **$33.58 -> $30.42** |
| Landed after cost-down at 10 % / 25 % / 35 % | $36.00 / $42.02 / $46.03 |

*(table `cost_down`. The spec's $28.2 becomes $30.42 here: the lead's BOM changes add $1.70 at 10k, and the MCU step saves $0.25 less.)*

---

## 5. Cost model at 50 / 300 / 1k / 5k / 10k units

### 5.1 How each volume is built

- **50 units, pilot, no hard tooling.**
  - Hub and nut machined from PPS stock, because they sit in the food zone.
  - Puck deck printed in PPS-CF; shells in MJF.
  - Basket laser-cut and welded; flat-disc cartridges from an OEM sample run.
  - Catalog Same Sky 7530 blower in the taller cap of lead 9.7 (+14 mm), so pilot units stand about 14 mm taller than the design, cannot reach the 6 L/s High speed (P01) and run louder than the target. It is rated 70 °C and breathes 73 to 78 °C exhaust over a 230 °C pan (spec Issue 18), so expect early fan failures: keep spares and tell pilot users. The Rev B printed wheel on a hobby ESC is not a pilot option: its six-step drive whines (P01).
  - Cell: an off-the-shelf certified single-cell pack with its UN 38.3 and IEC 62133-2 reports on file (K11 3.2, option A). A pack you assemble yourself is a new battery that needs its own UN 38.3 tests before any unit goes by carrier (K11 3.1). Without a certified pack, hand-deliver the units.
  - Built and shipped by you, with a paid helper at $20 an hour.
  - Glass from a factory sample lot.
  - Soft tools: a rim mould and test jigs.
- **300 units, pilot with soft tools only where they pay** (section 6.3).
  - Soft tools for the hub and nut, gaskets, the cartridge cap, chimney and comb frame, and basket fixtures.
  - Plastics stay printed: four mould tools would cost $12k and save only about $7k at 300.
  - Same catalog blower in the taller cap.
- **1k, 5k, 10k: contract manufacturer in China with the spec's hard tooling.**
  - Ex-works = (materials × (1 + scrap) + labour) × (1 + overhead) + inspection. This is the spec and K12 formula.
  - Scrap, labour, overhead and inspection: 3.5 % / $3.00 / 15 % / $0.50 at 1k; 2.5 % / $2.60 / 12 % / $0.18 at 5k; 2.5 % / $2.20 / 10 % / $0.15 at 10k.
  - Sea freight to a US warehouse.

### 5.2 Pilot line items

| # | Part | $ @50 | Route at 50 (all unverified) | $ @300 | Route at 300 (all unverified) |
|---|---|---|---|---|---|
| 1 | Dome glass | $19.00 | Factory sample lot: about $11 a piece on the deeper form + about $8 courier share; no frit [CN] | $9.50 | Short run: about $6.50 a piece + $3 freight; frit from a soft screen [CN] |
| 2 | Stepped rim | $9.90 | HCR compression moulding from a soft aluminium tool [CN] | $5.20 | Same soft tool [CN] |
| 2a | Rim trim band | $10.00 | Laser-cut 0.3 mm 304 shim strip, rolled, spot-welded, hand-brushed | $5.00 | Same, on a rolling fixture |
| 3 | Hub | $35.00 | CNC-machined from PPS stock (food-contact grade to be confirmed) [CN] | $4.00 | Soft tool with hand-loaded thread inserts [CN] |
| 4 | Clamp nut + posts | $23.00 | CNC-machined from PPS stock [CN] | $3.30 | Soft tool with hand-loaded thread insert [CN] |
| 5 | Glass gaskets G1/G2 | $2.70 | Cast in printed moulds (food-safe platinum casting silicone) | $2.00 | Compression plates (soft tool) [CN] |
| 6 | Basket cup Ø148 | $14.50 | Laser-cut 0.76 mm 304 tray + perforated band, rolled and welded | $9.80 | Sheet-metal shop, same route on fixtures |
| 7 | Flame-trap sleeve | $3.50 | Cut from woven cloth, rolled, crimped | $1.20 | Same, on a fixture |
| 8 | Cartridge (flat disc, fitted) | $9.50 | OEM sample run (MOQ about 100) [CN] | $5.30 | OEM short run with soft-tooled cap, chimney and comb frame [CN] |
| 9 | Puck deck + skirt + bellmouth | $8.00 | Own print in PPS-CF, annealed | $6.00 | Own print / print farm |
| 10 | Upper shell | $16.00 | MJF PA12 dyed, coated (priced by volume) [CN] | $13.00 | MJF PA12 dyed, coated [CN] |
| 11 | Head shell, neck, top cap | $11.60 | MJF PA12 dyed, coated (priced by volume) [CN] | $8.50 | MJF PA12 dyed, coated [CN] |
| 12 | Halo light guide + cap | $10.00 | Clear SLA light guide + MJF cap | $8.00 | Same |
| 13 | Inlet guard + felt | $4.00 | Laser-cut sheet + hand-cut felt | $2.00 | Same |
| 14 | Fan (wheel + motor) | $17.00 | Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200) | $14.00 | Same catalog blower at the 200-piece price (P01) |
| 15 | Cell pack | $15.50 | Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced | $6.70 | Pack house small run [CN] |
| 16 | PCBA | $14.00 | JLC-assembled, Western ICs, hand-coated (12 V boost for the 7530) [CN] | $7.40 | Same board, 300-off [CN] |
| 17 | Harness, sensors, thermostat, fixings | $12.00 | Catalog parts, hand-made harness | $6.00 | Same, kitted |
| 18 | Packaging + cable | $8.50 | Short-run kraft box, die-cut corrugated insert | $5.10 | Digital short-run box |
|  | **Materials** | **$243.70** | China-bought share 57 % | **$122.00** | China-bought share 53 % |

*(table `pilot_lines`. [CN] means you buy it from China and pay import duty on it. Every pilot price is unverified.)*

A pilot unit costs about $322 at 50 and $157 at 300, landed at 25 %. That is 4.6 and 2.2 times the 1k cost. The largest items at 50 are the machined PPS hub and nut ($58), the printed shells and the sample-lot glass. The printed shells are priced by volume at their CAD v3 masses, so the 41 g upper shell costs more than D1's 25 g one.

K12 shows a "lean" 50-unit route at about $95 to $105 per unit: everything printed in-house, unpaid labour. That route is fine for units you keep. It is not right for units others cook with, because printed parts would sit in the food zone.

### 5.3 Unit cost waterfall (reference tariff 25 %)

| Per unit, USD | 50 (pilot) | 300 (pilot, soft tools) | 1k | 5k | 10k | 10k after cost-down |
|---|---|---|---|---|---|---|
| Materials | $243.70 | $122.00 | $38.07 | $30.32 | $27.50 | $24.90 |
| Scrap / yield | $19.50 | $6.10 | $1.33 | $0.76 | $0.69 | $0.62 |
| Labour (assembly, test, pack) | $16.67 | $10.00 | $3.00 | $2.60 | $2.20 | $2.00 |
| CM overhead and profit (CM route only) | $0.00 | $0.00 | $6.36 | $4.04 | $3.04 | $2.75 |
| Inspection, export handling | $0.00 | $0.00 | $0.50 | $0.18 | $0.15 | $0.15 |
| **Ex-works / bench cost** | $279.86 | $138.10 | $49.26 | $37.90 | $33.58 | $30.42 |
| Freight (sea; pilots: inbound courier) | $7.14 | $2.22 | $5.27 | $2.07 | $1.38 | $1.38 |
| Duty at 25 % (incl. tooling assist) | $34.50 | $16.23 | $14.79 | $11.92 | $10.83 | $10.03 |
| Customs fees (MPF, HMF) | $0.00 | $0.00 | $0.28 | $0.19 | $0.18 | $0.18 |
| **Landed, 25 % (S2)** | $321.50 | $156.54 | $69.60 | $52.08 | $45.97 | $42.02 |
| Fulfilment (3PL + postage; pilots self-ship) | $11.75 | $11.75 | $15.61 | $15.61 | $15.61 | $15.61 |
| Replacement / warranty reserve (4 %) | $13.33 | $6.73 | $3.41 | $2.71 | $2.46 | $2.31 |
| **Delivered cost per unit, 25 %** | $346.58 | $175.02 | $88.62 | $70.40 | $64.05 | $59.94 |

*(table `waterfall_ref`. For the pilots, "freight" is inbound courier on China parts and duty applies to China-bought parts only. Freight and fulfilment include the larger box that lead section 8 implies; see `assumptions`.)*

**About the duty line.** The duty includes the "tooling assist": moulds and dies you pay for and the factory uses count as part of the goods' value for duty (K12 4.5). The model spreads $94,000 over 10,000 units, which adds $9.40 per unit to the customs value. If customs required it all to be charged on a first 1,000-unit shipment, duty would rise by about $21 per unit at 25 %. Agree the spreading method with your customs broker before the first entry.

### 5.4 Tariff scenarios (all unverified)

| Scenario | Duty on customs value | What it represents (all unverified) |
|---|---|---|
| S1 | 10 % | Policy-change low: only if Section 301 no longer applies (exclusion, or non-China origin with a 10 % baseline) |
| S2 | 25 % | Section 301 List 3 alone (recalled floor for China origin); reference case in this document |
| S3 | 35 % | Section 301 + an assumed 10 % general surcharge (K12 'Mid'; 2026 status unknown) |
| S4 | 55 % | May-Nov 2025 level (K12 'High') |

*(table `tariffs`)*

| Landed per unit | 50 (pilot) | 300 (pilot, soft tools) | 1k | 5k | 10k | 10k after cost-down |
|---|---|---|---|---|---|---|
| S1 (10 %) | $300.80 | $146.81 | $60.73 | $44.93 | $39.47 | $36.00 |
| S2 (25 %) | $321.50 | $156.54 | $69.60 | $52.08 | $45.97 | $42.02 |
| S3 (35 %) | $335.30 | $163.03 | $75.52 | $56.85 | $50.30 | $46.03 |
| S4 (55 %) | $362.90 | $176.01 | $87.35 | $66.38 | $58.96 | $54.06 |
| S2 + K12 Plan premium (+11 % ex-works) | - | - | $76.41 | $57.30 | $50.60 | $46.22 |

*(table `landed_by_tariff`. The last row adds K12's "Plan" premium: K12 found that a risk-weighted median sits about 11 % above the sum of nominal prices.)*

**What to check, in this order** (from K12 13; ask a licensed customs broker):
1. On hts.usitc.gov, the general duty rate of **HTS 8414.60.00** (recalled as free) and its Chapter 99 footnotes. 9903.88.03 is Section 301 List 3 at 25 % (recalled).
2. Whether any 2026 general surcharge applies now. The Section 122 surcharge K12 recalls was limited to 150 days and may have lapsed, been extended or been replaced.
3. Whether the product, or its steel content, falls under the Section 232 steel "derivative" list. The trim band adds steel.
4. Request a **binding classification ruling** from US Customs for the complete lid as a "recirculating cooking-fume hood with fan and filter" under 8414.60.00. Never describe it as a "lid" on import papers. If it were classed as kitchen glassware (7013.49, 12.5 % base, recalled), duty rises by about $4 to $5 per unit.
5. The rate for replacement cartridges (8421.99 is recalled as free + 25 %).
6. How the broker will spread the tooling assist.

Scenario S1 (10 %) is **not available** to a China-made first run while Section 301 stands (K12 audit). It is shown only as a policy-change case. Spec D1 used 10 % as its low case; see section 11.

### 5.5 How this model matches the spec

Spec D3 has no cost roll-up of its own (lead 9.1), so the comparison is with spec D1 4.3, the last spec roll-up.

| Quantity | Spec D1 4.3 | This model (D3) | Why different |
|---|---|---|---|
| Ex-works 1k | $46.4 | $49.26 | BOM: lead s3 -$0.50, lead s8 $2.11, lead s9 $0.76 |
| Ex-works 10k | $31.7 | $33.58 | BOM: lead s3 -$0.35, lead s8 $1.48, lead s9 $0.57 |
| Landed 1k, 10 % | $56 | $60.73 | BOM as above; bigger box (freight $5.27 vs $4.55); assist $9.40/unit vs spec $4.00 |
| Landed 1k, 35 % | $69 | $75.52 | same |
| Landed 10k, 10 % | $36 | $39.47 | BOM as above; freight $1.38 vs $1.19; assist $9.40/unit vs spec $0.80 |
| Landed 10k, 35 % | $45 | $50.30 | same |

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
| Tooling 'assist' added to customs value | $94,000 over 10,000 units = $9.40 per unit | K12 4.5 [HIGH for the rule] |
| Customs fees | MPF 0.3464 % (min $33, max $650 per entry); HMF 0.125 % | K12 4.5 [MED] |
| Contract-manufacturer minimum run | 1,000 units | glass, cartridge and custom-fan MOQs (K04, K10, K12) |
| Contingency on post-campaign one-time costs | 10 % | K12 7.1 used 7.5 % nominal |
| Unit cost in campaign sizing | held at the 1k value below 1k and at the 10k value above 10k | no extrapolation beyond quotes |

*(table `assumptions`)*

| Volume (25 % tariff) | $79: before marketing | $79: after 10 % marketing | $89: before marketing | $89: after 10 % marketing | $99: before marketing | $99: after 10 % marketing |
|---|---|---|---|---|---|---|
| 50 (pilot) | -$265.22 | -$273.12 | -$256.27 | -$265.17 | -$247.32 | -$257.22 |
| 300 (pilot, soft tools) | -$93.66 | -$101.56 | -$84.71 | -$93.61 | -$75.76 | -$85.66 |
| 1k | -$7.26 | -$15.16 | $1.69 | -$7.21 | $10.64 | $0.74 |
| 5k | $10.97 | $3.07 | $19.92 | $11.02 | $28.87 | $18.97 |
| 10k | $17.32 | $9.42 | $26.27 | $17.37 | $35.22 | $25.32 |
| 10k after cost-down | $21.43 | $13.53 | $30.38 | $21.48 | $39.33 | $29.43 |

*(table `contrib_crowdfund`; 25 % tariff)*

| $89 pledge, 25 % | Pledge + $12 shipping | Platform + payment (9.5 % + $0.20) | Pledge manager (1 %) | Landed | Fulfilment | Replacement reserve | Before marketing | Marketing (10 %) | Contribution |
|---|---|---|---|---|---|---|---|---|---|
| 1k | $101.00 | -$9.79 | -$0.89 | -$69.60 | -$15.61 | -$3.41 | $1.69 | -$8.90 | **-$7.21** |
| 5k | $101.00 | -$9.79 | -$0.89 | -$52.08 | -$15.61 | -$2.71 | $19.92 | -$8.90 | **$11.02** |
| 10k | $101.00 | -$9.79 | -$0.89 | -$45.97 | -$15.61 | -$2.46 | $26.27 | -$8.90 | **$17.37** |

*(table `contrib_detail_89`: where an $89 pledge goes)*

| Tariff | $89 @1k | $89 @5k | $89 @10k | $89 @10k CD | $79 @1k | $79 @5k | $79 @10k | $79 @10k CD |
|---|---|---|---|---|---|---|---|---|
| S1 (10 %) | $2.02 | $18.46 | $24.13 | $27.74 | -$5.93 | $10.51 | $16.18 | $19.79 |
| S2 (25 %) | -$7.21 | $11.02 | $17.37 | $21.48 | -$15.16 | $3.07 | $9.42 | $13.53 |
| S3 (35 %) | -$13.36 | $6.06 | $12.86 | $17.30 | -$21.31 | -$1.89 | $4.91 | $9.35 |
| S4 (55 %) | -$25.66 | -$3.86 | $3.86 | $8.96 | -$33.61 | -$11.81 | -$4.09 | $1.01 |

*(table `contrib_tariff_89`: contribution after 10 % marketing, by tariff)*

**Retail channels** (shipping included in the price; K12 formulas):

| Volume (25 %) | Own site, CAC $15, $79 | Own site, CAC $15, $89 | Own site, CAC $15, $99 | Own site, CAC $40, $79 | Own site, CAC $40, $89 | Own site, CAC $40, $99 | Amazon, $79 | Amazon, $89 | Amazon, $99 |
|---|---|---|---|---|---|---|---|---|---|
| 1k | -$28.54 | -$19.43 | -$10.32 | -$53.54 | -$44.43 | -$35.32 | -$28.55 | -$22.05 | -$15.55 |
| 5k | -$11.02 | -$1.91 | $7.20 | -$36.02 | -$26.91 | -$17.80 | -$11.03 | -$4.53 | $1.97 |
| 10k | -$4.91 | $4.20 | $13.31 | -$29.91 | -$20.80 | -$11.69 | -$4.92 | $1.58 | $8.08 |
| 10k after cost-down | -$0.96 | $8.15 | $17.26 | -$25.96 | -$16.85 | -$7.74 | -$0.97 | $5.53 | $12.03 |

*(table `contrib_retail`; 25 % tariff, contribution after acquisition cost or ads)*

**Reading.**
- At 1k units, an $89 pledge leaves $1.69 before marketing and -$7.21 after it.
- At 5k it leaves about $11 per backer toward the one-time costs.
- On your own site with paid traffic ($40 per order), every price loses money at every volume.
- On Amazon, $99 earns 2.0 % of price at 5k and 12.2 % at 10k after the cost-down. Both are below the 15 % a healthy Amazon line needs.

### 5.7 Break-even volume including tooling and NRE

The model counts the backers needed so that total contribution repays the one-time costs. Unit cost falls with volume inside the calculation. It is held at the 1k value below 1,000 units (minimum orders) and at the 10k value above 10,000. Three bases are shown:
- tooling + NRE after the campaign ($162k);
- all one-time costs, including the prototypes, the 50-unit pilot, IP and the campaign video ($202k);
- the same with cheaper "bridge" tooling for the first run (section 6.1).

| Tariff | One-time costs counted | Amount | Units @ $79 | Units @ $89 | Units @ $99 | Units, lead mix (300 @ $79, rest @ $89) | Units @ $99, ad-driven (27 %) |
|---|---|---|---|---|---|---|---|
| S1 (10 %) | tooling+NRE | $162k | 10,050 | 7,450 | 5,850 | 7,525 | 10,650 |
| S1 (10 %) | all one-time incl. pre-campaign | $201k | 12,450 | 8,725 | 6,900 | 8,800 | 13,200 |
| S1 (10 %) | bridge tooling, all one-time | $174k | 10,775 | 7,850 | 6,175 | 7,925 | 11,425 |
| S2 (25 %) | tooling+NRE | $162k | 17,250 | 9,575 | 7,225 | 9,650 | 19,125 |
| S2 (25 %) | all one-time incl. pre-campaign | $202k | 21,475 | 11,650 | 8,475 | 11,800 | 23,825 |
| S2 (25 %) | bridge tooling, all one-time | $175k | 18,600 | 10,100 | 7,625 | 10,225 | 20,625 |
| S3 (35 %) | tooling+NRE | $162k | 33,050 | 12,625 | 8,450 | 12,825 | 40,750 |
| S3 (35 %) | all one-time incl. pre-campaign | $203k | 41,300 | 15,775 | 9,825 | 15,975 | 50,925 |
| S3 (35 %) | bridge tooling, all one-time | $176k | 35,775 | 13,675 | 8,900 | 13,850 | 44,125 |
| S4 (55 %) | tooling+NRE | $162k | > 100,000 | 42,100 | 13,750 | 42,725 | > 100,000 |
| S4 (55 %) | all one-time incl. pre-campaign | $204k | > 100,000 | 53,000 | 17,325 | 53,625 | > 100,000 |
| S4 (55 %) | bridge tooling, all one-time | $177k | > 100,000 | 45,950 | 15,025 | 46,575 | > 100,000 |

*(table `breakeven`)*

The bridge-tooling rows assume those tools last the run. Bridge tools for glass-filled parts may need replacing beyond about 3k to 5k shots (K12 3.1.1), so above about 5k units these rows are optimistic.

---

## 6. Tooling and NRE

### 6.1 Hard tooling, by item

| Tool | Production tool (spec D1 4.3) | Bridge option for the first 1-3k (estimate) | Basis |
|---|---|---|---|
| Hub + nut (family) | $11,000 | $7,000 | spec |
| Glass gaskets G1, G2 (LSR); check-skirt cavity deleted (lead 9.2) | $3,000 | $1,000 | spec less $1k for the skirt (unverified) |
| Rim (compression) | $3,500 | $1,500 | spec |
| Glass jig + frit screen (stock bending form) | $2,000 | $800 | spec |
| Basket Ø148 draw / pierce / trim / hook form | $9,000 | $9,000 | spec |
| Flame-trap sleeve fixture | $1,000 | $1,000 | spec |
| Cartridge cap + chimney + comb frame (family) | $7,000 | $7,000 | spec (comb frame replaces D1's second end cap) |
| 2K seal over-mould | $3,000 | $3,000 | spec |
| Honeycomb round die | $2,000 | $2,000 | spec |
| Round-cut, comb-loading and potting fixtures | $2,000 | $2,000 | spec |
| Deck | $8,000 | $3,500 | spec |
| Upper shell | $8,000 | $3,500 | spec |
| Head / neck / top cap / floating cap family (PBT) | $11,000 | $5,000 | spec, light guide moved out |
| Guard die | $1,500 | $1,500 | spec |
| Fan wheel | $5,000 | $5,000 | spec |
| Motor NRE | $3,000 | $3,000 | spec |
| End-of-line test fixtures (flow, rpm, leak) | $3,000 | $3,000 | spec |
| Light guide, own polished tool (opal PC cannot share a PBT family tool) | $3,000 | $2,500 | added: K12 3.1.2 tool C |
| Rim trim band: blank / roll-form die, weld and brushing fixtures (lead 8.4) | $2,500 | $2,500 | added: K12 3.3.3 ($1-2.5k), unverified |
| Packaging: pulp cradle tool, cutting dies, plates | $2,500 | $2,500 | added: K12 7.1 nominal |
| T1-T2 corrections, texture, sample shipping | $3,000 | $3,000 | added: K12 3.1.2 nominal |
| **Total** | **$94,000** | **$69,300** | spec items $83,000 (D1 list $84,000 less the skirt); range +/-30 %: $65,800 to $122,200 |

*(table `tooling`)*

**What changed against the spec's $84k list (spec D1 4.3).**
- **Less $1k (lead 9.2):** the check-skirt is deleted, so the LSR tool makes only the glass gaskets G1 and G2 [unverified].
- **Renamed, same price (lead 9.2):** the cartridge family tool now makes the cap with its chimney and the comb frame (the frame takes the place of D1's second end cap), and the pleat fixtures become round-cut, comb-loading and potting fixtures. The basket dies form the Ø148 cup with its flat tray and hooks. These are unverified until the filter OEM and the stamping house quote.
- **Four items added:**
  - **A separate light-guide tool.** The spec puts the opal PC light guide in a family tool with the PBT head parts. A family tool needs one resin and one colour (K12 3.1.1).
  - **Packaging tools:** pulp cradle, dies, plates.
  - **T1 and T2 corrections, texture and sample shipping.**
  - **Tooling for the rim trim band** (lead 8.4).

The first three added items are K12 nominal values; the trim-band tooling is unverified. With them the total is $94.0k, about 11 % over the spec's requirement R25 (tooling ≤ $85k) but inside its ±30 % band. The lead's "about $95k" (lead 9.1) still stands.

**Bridge option.** For the first 1k to 3k units, cheaper bridge tools would cost about $25k less (K12 3.1.1): shared-base (MUD) inserts for the injection parts, simpler tools for the rim and the LSR gaskets, and a simpler glass jig. The basket dies, the cartridge tools, the fan, the trim band and the fixtures stay as in the spec. This is a manufacturing route, not a design change. Ask the moulders to quote both.

**Payment terms:** usually 50 % at order and 50 % at first-shot approval (K12 3.1.1). Put tool ownership and a transfer clause in the purchase order.

### 6.2 Staged plan: what to print or machine, what to soft-tool, what to hard-tool

| Part | Up to 50 units: print, machine or buy | 300 units: soft tools where they pay | 1k and up: hard tools (spec D1 4.3) |
|---|---|---|---|
| Dome glass | Factory sample lot: about $11 a piece on the deeper form + about $8 courier share; no frit | Short run: about $6.50 a piece + $3 freight; frit from a soft screen | Lid factory, existing high-dome mould; glass jig + frit screen ($2k) |
| Stepped rim | HCR compression moulding from a soft aluminium tool | Same soft tool | Compression tool ($3.5k); ask whether the pilot aluminium tool can run the first 1k |
| Rim trim band | Laser-cut 0.3 mm 304 shim strip, rolled, spot-welded, hand-brushed | Same, on a rolling fixture | Blank / roll-form die, weld and brushing fixtures ($2.5k, added) |
| Hub | CNC-machined from PPS stock (food-contact grade to be confirmed) | Soft tool with hand-loaded thread inserts | Hub + nut family steel tool with slides ($11k) |
| Clamp nut + posts | CNC-machined from PPS stock | Soft tool with hand-loaded thread insert | In the hub + nut family tool (unscrewing core) |
| Glass gaskets G1/G2 | Cast in printed moulds (food-safe platinum casting silicone) | Compression plates (soft tool) | LSR tool for G1 and G2 ($3k; no skirt cavity) |
| Basket cup Ø148 | Laser-cut 0.76 mm 304 tray + perforated band, rolled and welded | Sheet-metal shop, same route on fixtures | Draw / pierce / trim / hook-form dies ($9k) |
| Flame-trap sleeve | Cut from woven cloth, rolled, crimped | Same, on a fixture | Weld fixture ($1k) |
| Cartridge (flat disc, fitted) | OEM sample run (MOQ about 100) | OEM short run with soft-tooled cap, chimney and comb frame | Cap + chimney + comb-frame family ($7k) + 2K seal over-mould ($3k) + honeycomb die ($2k) + round-cut, comb-loading and potting fixtures ($2k) |
| Puck deck + skirt + bellmouth | Own print in PPS-CF, annealed | Own print / print farm | Deck tool ($8k) |
| Upper shell | MJF PA12 dyed, coated (priced by volume) | MJF PA12 dyed, coated | Upper-shell tool ($8k) |
| Head shell, neck, top cap | MJF PA12 dyed, coated (priced by volume) | MJF PA12 dyed, coated | Head / neck / top-cap family ($11k) |
| Halo light guide + cap | Clear SLA light guide + MJF cap | Same | Own polished light-guide tool ($3k, added to the spec list) |
| Inlet guard + felt | Laser-cut sheet + hand-cut felt | Same | Guard die ($1.5k) |
| Fan (wheel + motor) | Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200) | Same catalog blower at the 200-piece price (P01) | Custom wheel tool ($5k) + motor NRE ($3k) at the fan OEM |
| Cell pack | Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced | Pack house small run | Pack house; pack certification (section 6.4) |
| PCBA | JLC-assembled, Western ICs, hand-coated (12 V boost for the 7530) | Same board, 300-off | No tool; end-of-line fixtures ($3k) |
| Harness, sensors, thermostat, fixings | Catalog parts, hand-made harness | Same, kitted | No tool |
| Packaging + cable | Short-run kraft box, die-cut corrugated insert | Digital short-run box | Pulp cradle tool, dies, plates ($2.5k, added) |

*(table `staged_plan`)*

### 6.3 Soft tooling at 50 and 300 units, and whether it pays

The rule: a soft tool pays when (bridge price − soft-tooled price) × quantity exceeds the tool cost (K12 3.2.2).

| Run | Soft tool | Cost | Saving at that run (pays?) | Basis | Status |
|---|---|---|---|---|---|
| 50 | Rim compression mould, aluminium, single cavity | $1,500 | - | K12 3.4 / K10 B7 ($1.5-3.5k) | recalled |
| 50 | Glass sample set-up fee (one factory) | $250 | - | K10 B4 / K12 3.5.3 ($150-400) | unverified |
| 50 | OEM cartridge sample set-up fee | $300 | - | estimate | unverified |
| 50 | Printed fixtures: basket weld jig, nut torque jig, cartridge fit gauge | $150 | - | estimate | unverified |
| 50 | End-of-line jig: flow against an orifice, current, both NTCs | $500 | - | K12 3.9.3 / 12.3 ($500-1,500) | recalled |
| 300 | Hub + nut soft tools (aluminium / MUD inserts, hand-loaded thread inserts) | $6,000 | $15,210 (yes) | machined $35 + $23 vs soft-tooled $4.00 + $3.30 | unverified |
| 300 | Gasket compression plates (G1, G2) | $1,000 | $1,210 (yes) | cast $2.70 + 10 min labour vs $2.00 | recalled (K12 3.4 $300-1,200 per part) |
| 300 | Cartridge cap, chimney and comb-frame soft tools + cut/pot fixtures at the filter OEM | $3,500 | $4,200 (yes) | OEM sample-style $9.50 vs $5.30; order about 1,000 cartridges (K12 3.6.3) | unverified (K12 3.6.3 $1-6k) |
| 300 | Basket forming and weld fixtures | $500 | $1,410 (yes) | hand-built $14.50 vs fixtured $9.80 | unverified |
| 300 | Glass frit screen + hole jig (looks-like requirement) | $800 | n/a | cosmetic: hides hub and gaskets; not a cost saving | unverified |
| 300 | Packaging digital-print set-up | $300 | n/a | n/a | unverified |
| 300, not bought | Light guide, aluminium injection tool | $2,000 | $2,100 (marginal: $100 net, inside the tool-price range) | SLA $8 vs moulded about $1 | recalled (K12 3.1.1 $1.5-3.5k) |
| 300, not bought | Puck and head plastics, 4 MUD tools | $12,000 | $7,080 (no) | printed set $27.50 vs moulded set about $3.90 with small-run premium | recalled (K12 3.2.2) |
|  | **Soft tooling, 50-unit run** | **$2,700** |  |  |  |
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

**Two notes.**
- The pack-level UN 38.3 and IEC 62133-2 line falls to zero if the pack house supplies an already certified pack (spec 4.1 line 15 asks for exactly that: confirm it in the RFQ).
- Do not publish any performance number before the third-party tests (lead section 6, K11 section 8).

### 6.5 All one-time costs

| When | Item | 300-unit soft-tool route | CM route, spec tooling | CM route, bridge tooling | CM route, spec tooling + retail listing |
|---|---|---|---|---|---|
| Before the campaign (founder-funded) | Prototypes: Gate 0 + Rev A + Rev B | $4,623 | $4,623 | $4,623 | $4,623 |
|  | 50-unit pilot incl. soft tools (25 %) | $18,775 | $18,775 | $18,775 | $18,775 |
|  | Company, provisional patent, trademark, pilot insurance | $4,500 | $4,500 | $4,500 | $4,500 |
|  | Campaign video, photos, page, press kit | $12,000 | $12,000 | $12,000 | $12,000 |
| After the campaign | Tooling | $12,100 | $94,000 | $69,300 | $94,000 |
|  | Certification and test lab | $13,500 | $26,550 | $26,550 | $43,550 |
|  | IP, insurance, samples, legal | $6,500 | $27,000 | $27,000 | $27,000 |
|  | Contingency 10 % | $3,210 | $14,755 | $12,285 | $16,455 |
| **Total one-time** |  | **$75,209** | **$202,204** | **$175,034** | **$220,904** |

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

| Units | 300 | 1,000 | 3,000 |
|---|---|---|---|
| Route | Pilot route, soft tools | Contract manufacturer, hard tools | Contract manufacturer, hard tools |
| Before the campaign (prototypes, pilot, IP, creative) | $40k | $40k | $40k |
| Tooling | $12k | $94k | $94k |
| Certification + other NRE + 10 % contingency | $23k | $68k | $68k |
| Production (ex-works / bench cost x units) | $41k | $49k | $123k |
| Freight, duty, customs fees | $6k | $20k | $47k |
| **Cash out before the first delivery** | **$122k** | **$272k** | **$373k** |
| Fulfilment + replacements (paid as units ship) | $6k | $19k | $56k |
| **Cash to deliver every unit** | **$128k** | **$291k** | **$428k** |
| Per unit delivered | $426 | $291 | $143 |
| Campaign net at $79 (after fees, 10 % marketing) | $22k | $73k | $220k |
| Campaign net at $89 (after fees, 10 % marketing) | $24k | $81k | $244k |
| Campaign net at $99 (after fees, 10 % marketing) | $27k | $89k | $268k |
| Campaign net, lead mix (300 @ $79, rest @ $89) | $22k | $79k | $242k |
| Gap at $89 (net minus cash to deliver all) | -$103k | -$209k | -$184k |
| Gap at $99 | -$101k | -$201k | -$160k |

*(table `funding_0.25`; 25 % tariff)*

| Units | 300 | 1,000 | 3,000 |
|---|---|---|---|
| Route | Pilot route, soft tools | Contract manufacturer, hard tools | Contract manufacturer, hard tools |
| Before the campaign (prototypes, pilot, IP, creative) | $41k | $41k | $41k |
| Tooling | $12k | $94k | $94k |
| Certification + other NRE + 10 % contingency | $23k | $68k | $68k |
| Production (ex-works / bench cost x units) | $41k | $49k | $123k |
| Freight, duty, customs fees | $7k | $26k | $63k |
| **Cash out before the first delivery** | **$125k** | **$278k** | **$389k** |
| Fulfilment + replacements (paid as units ship) | $6k | $19k | $56k |
| **Cash to deliver every unit** | **$130k** | **$298k** | **$445k** |
| Per unit delivered | $435 | $298 | $148 |
| Campaign net at $79 (after fees, 10 % marketing) | $22k | $73k | $220k |
| Campaign net at $89 (after fees, 10 % marketing) | $24k | $81k | $244k |
| Campaign net at $99 (after fees, 10 % marketing) | $27k | $89k | $268k |
| Campaign net, lead mix (300 @ $79, rest @ $89) | $22k | $79k | $242k |
| Gap at $89 (net minus cash to deliver all) | -$106k | -$216k | -$201k |
| Gap at $99 | -$104k | -$208k | -$177k |

*(table `funding_0.35`; 35 % tariff)*

**Reading.**
- A 300-unit campaign costs about $426 per delivered unit. It cannot be funded at any of these prices. A 300-unit pilot run is still the cheapest way to start (about $75k of one-time costs in all, `one_time_summary`), but it needs about $100k of outside money or your own, not pledges.
- At 1,000 backers, net pledges minus the cost of the units and their delivery come to -$7k at $89 and $1k at $99: roughly nothing.
- At 3,000 backers they come to $18k to $42k.
- Neither comes close to the tooling, certification and legal costs. The gap is $160k to $209k.

### 7.2 Minimum viable crowdfunding campaign at each price

Two tests:
- **"Fund delivery"**: net pledges (after fees and 10 % marketing) pay for every post-campaign cost and every unit delivered. You absorb the $40k you spent before the campaign.
- **"Repay everything"**: the same, plus the pre-campaign spend.

The minimum run is 1,000 units because of supplier MOQs.

| Tariff | Pledge price | Backers to fund delivery | Pledged (excl. shipping) | Backers to repay everything | Pledged (excl. shipping) |
|---|---|---|---|---|---|
| 25 % | $79 | 17,250 | $1,363k | 21,475 | $1,697k |
| 25 % | $89 | 9,575 | $852k | 11,650 | $1,037k |
| 25 % | $99 | 7,225 | $715k | 8,475 | $839k |
| 25 % | 300 @ $79, rest @ $89 | 9,650 | $856k | 11,800 | $1,047k |
| 35 % | $79 | 33,050 | $2,611k | 41,300 | $3,263k |
| 35 % | $89 | 12,625 | $1,124k | 15,775 | $1,404k |
| 35 % | $99 | 8,450 | $837k | 9,825 | $973k |
| 35 % | 300 @ $79, rest @ $89 | 12,825 | $1,138k | 15,975 | $1,419k |

*(table `min_viable`)*

### 7.3 Against Oilvent and AirHood

| Campaign | Raised | Backers | Average pledge | Entry price | Outcome |
|---|---|---|---|---|---|
| Oilvent (Kickstarter 2024) | $205,906 | 2,054 | $100.25 | $69 / $75 early bird; $138 claimed MSRP | Fulfilment unverified (R01) |
| AirHood (Kickstarter 2022) | $391,642 | 3,153 | $124.21 | From $99 (wired, with filters) | Shipped (R02) |
| PanHalo, $89, 25 %, fund delivery | $852k | 9,575 | $89 | lead D8 launch price | Model |
| PanHalo, lead mix, 25 %, fund delivery | $856k | 9,650 | $88.69 | 300 @ $79, rest @ $89 | Model |

*(table `comparables`; Oilvent and AirHood figures are web-confirmed in R01 and R02. P04 saw an earlier Oilvent snapshot of $181,951.)*

| Campaign size | Price | Pledged (excl. shipping) | Contribution after unit, delivery, fees, 10 % marketing | Left after tooling + NRE (fund delivery) | Left after all one-time costs |
|---|---|---|---|---|---|
| Oilvent-size (2,054 backers) | $79 | $162k | -$12k | -$175k | -$215k |
| Oilvent-size (2,054 backers) | $89 | $183k | $4k | -$158k | -$198k |
| Oilvent-size (2,054 backers) | 300 @ $79, rest @ $89 | $180k | $2k | -$161k | -$201k |
| Oilvent-size (2,054 backers) | $99 | $203k | $20k | -$142k | -$182k |
| AirHood-size (3,153 backers) | $79 | $249k | -$4k | -$167k | -$207k |
| AirHood-size (3,153 backers) | $89 | $281k | $21k | -$142k | -$182k |
| AirHood-size (3,153 backers) | 300 @ $79, rest @ $89 | $278k | $18k | -$144k | -$184k |
| AirHood-size (3,153 backers) | $99 | $312k | $46k | -$117k | -$157k |

*(table `category_size`: what a campaign of the comparables' size would do for PanHalo, at 25 %)*

**Reading.**
- Both comparables pulled 2,000 to 3,200 backers at an average of $100 to $124 (R01 11.3). At that size, PanHalo at the lead's prices is about $117k to $161k short of paying for delivery.
- Oilvent raised $206k at $69 to $75 entry prices. R01 (2.3) found no sign of delivery 28 months later. K12 8.5 reads that as the same arithmetic. It is an inference, not a fact.

### 7.4 What would shrink the campaign the product needs

| Case (one change at a time unless stated) | Post-campaign one-time costs | Backers @ $89 | Backers, lead mix | Backers @ $99 |
|---|---|---|---|---|
| Base: spec tooling, 25 % tariff, $12 shipping charged, 10 % marketing | $162k | 9,575 | 9,650 | 7,225 |
| + 30 % of backers add a cartridge 3-pack ($24.99) | $162k | 8,550 | 8,625 | 6,600 |
| + bridge tooling for the first run (about -$25k) | $135k | 8,475 | 8,575 | 6,350 |
| + non-provisional patent deferred (-$15k; a legal decision, not advice) | $146k | 8,925 | 9,000 | 6,700 |
| Tariff 10 % (policy change) instead of 25 % | $162k | 7,450 | 7,525 | 5,850 |
| All three cost levers together (add-on, bridge tooling, patent deferred) | $119k | 6,925 | 7,025 | 5,275 |
| All three + 10 % tariff | $119k | 5,325 | 5,400 | 4,200 |
| Stress: K12 Plan premium (+11 % ex-works) | $162k | 12,950 | 13,125 | 8,550 |
| Stress: free shipping (no $12 charged) | $162k | 24,950 | 25,325 | 11,250 |
| Stress: ad-driven campaign (27 % marketing) | $162k | 72,525 | 73,350 | 19,125 |
| Stress: 35 % tariff | $162k | 12,625 | 12,825 | 8,450 |

*(table `levers`: backers needed to fund delivery, one change at a time unless stated)*

**Reading.**
- No single lever brings the minimum down to the 2,000 to 3,200 backers the category has reached.
- All three cost levers together, plus a 10 % tariff, bring $99 down to about 4,200 backers ($89: 5,325). That is still above AirHood.
- The levers that make it worse are larger than the ones that help:
  - paying for traffic (27 % marketing) multiplies the backers needed at $89 by about 7.6;
  - absorbing shipping (free shipping) multiplies them by about 2.6.

**Said plainly: $89 to $99 does not pay for the tooling unless the campaign reaches about 7,000 backers** (7,225 at $99 and 9,575 at $89 with organic marketing and a 25 % tariff, `min_viable`). The category's best campaign reached 3,153. Short of that, one of these has to change:
- **a higher price** (next bullet);
- **outside money** for part of the one-time costs;
- **a pilot run first**: the 300-unit soft-tool route costs about $75k in one-time costs instead of about $202k, but at $89 to $99 it still leaves about $100k to find (`funding_0.25`). It buys time and proof, not profit.

**What this leaves for the lead and you to decide.**
- **Pricing.** The levers left are price and average pledge. K12 10.2 recommended about $99 to $109 on Kickstarter and $129 retail for its leaner design, and $149 retail if the base architecture is kept. V2's materials ($38.07 at 1k) sit above K12's base level ($36.40), not at its lean one. The lead has decided $89 / $99. This document does not change that.
- **Outside money.** Bridge funding (angel money, grants, a university venture fund) could carry part of the one-time costs.
- **Scope.** The one-time scope itself could be cut. That is a design and legal decision.

### 7.5 When the cash leaves (K12 7.3)

- **Before the campaign:** prototypes, the pilot, the provisional patent and the video. That is about $40k of your own money or a grant.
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

**Prices.** $9.99 each, $24.99 for three (lead D8).

**What the cartridge is now (lead 9.2).** One flat round mini-pleat disc: pleat field Ø132 in a Ø140 comb frame, 10 mm pleats at 2.5 mm pitch, 0.110 m² gross and 0.099 m² net of F9/E10-low glass media. The pack is potted to an ember-orange cap whose chimney holds the Ø66 × 22 mm carbon honeycomb. Air flows up through it; grease collects on the underside and drips onto the basket tray (spec 5.2).

**Cost basis (table `cartridge_elements`).** No filter OEM has quoted the disc, so the model rebuilds the spec D1 cost elements for it:
- Media: the spec's own media rate per m² times the media pleated. A round disc is cut from a square pleat block, so about 21 % of the pleated media (the corners) is waste: 0.14 m² pleated for 0.110 m² in the disc.
- A new comb frame (9 g PP-GF30) holds the pleat spacing instead of hot-melt beads (lead 9.2). Priced from K12's frame band.
- One larger cap with its chimney replaces D1's two end caps, at the same estimate.
- Potting moves from PA hot melt to a PU or silicone compound rated 140 °C or more, and assembly gains comb loading and a potting cure.
- Honeycomb, seals, magnet and pouch are unchanged.
- The OEM's mark-up and the 1k-to-10k ratio are the spec's.

The result is $2.69 of elements and **$2.83 at 1k, $2.00 at 10k** from the OEM: $0.43 more than D1's radial cartridge at 1k. It is a target to quote against, not a quote. The first quote for the flat disc (RB-13 RFQ) replaces it.

**Life.** Spec estimate "about 30 cooks, or when the ring pulses amber" (spec 5.2). D3 gives 19 to 37 cooks for the particulate stage and 18 to 36 for the carbon.
- It is limited by grease, not by carbon (spec 5.2; P02 found users changing air-fryer odour filters about twice as often as rated because grease clogs them).
- The flat disc has 0.099 m² net media, against D1's 0.118 m². Up-flow lets grease drain off the dirty face, which may help; the spec does not credit it. The tables below use 19 / 30 / 37 cooks.
- Life is an estimate until test F3 has run 25 standard cooks.

| Cost element at 1k | Spec D1 4.3 (radial pack) | D3 flat disc | Basis | Status |
|---|---|---|---|---|
| Media: F9/E10-low glass + 2 PET scrims, about 0.14 m2 pleated (0.110 m2 in the Ø132 field plus the corners cut off a square pleat block) | $0.30 | $0.36 | spec D1 rate ($2.54/m2: $0.30 for 0.118 m2) x area | rate recalled; area from spec 5.2 |
| Honeycomb Ø66 x 22, 200 cpsi | $0.65 | $0.65 | spec D1; P02: 100 x 100 x 50 blocks $1-2 at volume, a plug is about 15 % of a block | recalled (web anchor P02) |
| Cap (cone and skirt) + chimney, PP-GF30, ember orange, 27 g | $0.50 | $0.50 | one larger cap replaces D1's two end caps; same estimate | unverified |
| Comb frame Ø140, PP-GF30, 9 g (new part; holds the pleat spacing) | - | $0.20 | K12 3.6.2: PP frame 8-12 g $0.10-0.25 at 5-10k; upper half at 1k | unverified (recalled band) |
| Perimeter potting to the cap skirt, PU or silicone rated 140 C or more, about 5 g | $0.15 | $0.20 | K12 3.6.2: PU potting $0.06-0.15; high-temperature grade and dispensing added | unverified |
| Seals G4 (chimney lip), G5 (cap-skirt bead), 2K LSR | $0.20 | $0.20 | spec D1 | recalled |
| Magnet N42SH | $0.05 | $0.05 | spec D1 | recalled |
| Assembly + test: load the pleats into the combs, cut round, pot and cure, fit the honeycomb, pressure-drop check | $0.35 | $0.45 | spec D1 $0.35 + $0.10 for comb loading and the potting cure | unverified |
| Foil pouch | $0.08 | $0.08 | spec D1 | recalled |
| **Elements, total** | **$2.28** | **$2.69** |  |  |
| **OEM selling price at 1k / 10k (BOM line 8)** | $2.40 / $1.70 | **$2.83 / $2.00** | spec D1 mark-up (x1.053) and 1k-to-10k ratio (x0.708) kept | unverified |

*(table `cartridge_elements`: cost at 1k. The spec D1 column is recalled; every D3 change is unverified. The per-sale table below uses the D3 OEM prices.)*

| Cartridge volume tier (25 %) | Factory price (D3 flat disc, line 8) | Landed each | 3-pack $24.99, own site | Single $9.99 shipped alone | Single $9.99 added to an order | 3-pack on Amazon (10 % ads) | 3-pack add-on in the campaign |
|---|---|---|---|---|---|---|---|
| 1k tier | $2.83 | $3.67 | $3.90 | -$2.17 | $4.93 | $3.53 | $10.05 |
| 10k tier | $2.00 | $2.63 | $7.03 | -$1.13 | $5.97 | $6.65 | $13.18 |

*(table `consumables`: contribution per sale, 25 % tariff. Own site: $3.00 pick and pack, $5.00 postage for a 3-pack, $4.50 for a single. Amazon: 15 % referral, $3.90 small-item fulfilment, 10 % ads. K12 3.6.4, recalled.)*

| Cooks per cartridge | Cost per cook, single $9.99 | Cost per cook, 3-pack $24.99 |
|---|---|---|
| 19 | $0.53 | $0.44 |
| 30 | $0.33 | $0.28 |
| 37 | $0.27 | $0.23 |

*(table `per_cook`)*

| Use | 19 cooks per cartridge: cartridges / $ a year (3-packs) | 30 cooks | 37 cooks |
|---|---|---|---|
| 2 cooks a week (104/yr) | 5.5 / $46 | 3.5 / $29 | 2.8 / $23 |
| 3 cooks a week (156/yr) | 8.2 / $68 | 5.2 / $43 | 4.2 / $35 |
| 4 cooks a week (208/yr) | 10.9 / $91 | 6.9 / $58 | 5.6 / $47 |

*(table `per_year`: cartridges a year and the cost in 3-packs)*

**Reading.**
- **Spec target.** The $0.35-per-cook target (R10) holds at 30 cooks per cartridge. It fails if the cartridge lasts only 19.
- **Yearly cost.** R01/R02 put the acceptable yearly spend at $25 to $50. That holds up to about three high-heat cooks a week ($43 a year at 30 cooks). At four a week it is $58 a year, and $91 if cartridges last only 19 cooks. Say on the product page what "a cook" is, and price the 3-pack as the normal way to buy.
- **Single cartridges.** A single shipped on its own loses up to about $2.17. Sell singles only as an add-on to another order, or behind a free-shipping threshold.
- **Contribution.** The consumable earns about $4 to $7 per 3-pack and $10 to $13 as a campaign add-on. The flat disc costs $0.33 more than the section-8 radial cartridge was estimated at ($2.50), which takes about $1.25 off each 3-pack at 1k. K12's conclusion holds: it pays for customer service; it does not rescue a hardware price.
- **Cost risk.** The D3 cartridge ($2.69 of elements, $2.83 from the OEM at 1k) still sits at the low end of the reports. K06 A8 puts a pleat-plus-carbon cartridge at $2.5 to $5 at 1k, plus $1 to $3 for a honeycomb. Every extra $1 of cartridge cost removes about $3.76 from each 3-pack's contribution. It also adds about $1.49 to the landed cost of every lid, because one cartridge ships in the box.

**The washable-part story** (spec 1.1, 7.4, 8):
- **Washable.**
  - The dome assembly is glass, rim with trim band, hub, nut and the two glass gaskets. It costs $9.19 at 1k and is permanent.
  - The basket is a Ø148 stainless cup with a welded flame-trap sleeve and a flat solid tray with a 2 mm lip. It costs $2.95.
  - Both go in the dishwasher. The target is 300 cycles (R21; to be shown in test S4).
- **What the basket does.**
  - The stainless band and mesh stop grease and flame. Inside, the sharp turn under the filter throws droplets out onto the tray, and grease from the underside of the filter drips onto it too (lead 9.2).
  - The tray shields the cartridge from radiant heat. K09 estimates 4 to 13 times less radiant load.
  - This is what lets the cartridge last about 30 cooks instead of a few. Copy should say that plainly, without efficiency claims for the basket or the turn (K11 section 8).
- **Seals.**
  - The two field seals that matter, G4 and G5, are moulded onto the cartridge, so they renew with every cartridge.
  - Gaskets G1 and G2 are spare parts. There is no check-skirt in the baseline (lead 9.2).
  - Spare-part prices are not set yet. Their factory cost at 1k is in `bom_lines` (lines 5 to 7).
- **Never washed:** the cartridge and the puck. The puck is wiped only (IPX4).

---

## 9. Price verdict

| Price | Crowdfund @1k | Crowdfund @5k | Crowdfund @10k | Crowdfund @10k CD | Own site CAC $15 @5k | Own site CAC $15 @10k CD | Amazon @5k | Amazon @10k CD |
|---|---|---|---|---|---|---|---|---|
| $49 | -$39.01 | -$20.78 | -$14.43 | -$10.32 | -$38.35 | -$28.29 | -$30.53 | -$20.47 |
| $69 | -$23.11 | -$4.88 | $1.47 | $5.58 | -$20.13 | -$10.07 | -$17.53 | -$7.47 |
| $79 | -$15.16 | $3.07 | $9.42 | $13.53 | -$11.02 | -$0.96 | -$11.03 | -$0.97 |
| $89 | -$7.21 | $11.02 | $17.37 | $21.48 | -$1.91 | $8.15 | -$4.53 | $5.53 |
| $99 | $0.74 | $18.97 | $25.32 | $29.43 | $7.20 | $17.26 | $1.97 | $12.03 |

*(table `all_tiers`: contribution per unit after fees, fulfilment, reserve and marketing or acquisition cost, 25 % tariff)*

| Tariff | Volume | Crowdfunding price leaving $20/backer (10 % mkt) | Own-site price for 20 % margin (CAC $15) | Amazon price for 15 % margin |
|---|---|---|---|---|
| S1 (10 %) | 1k | $112 | $129 | $142 |
| S1 (10 %) | 5k | $91 | $107 | $110 |
| S1 (10 %) | 10k | $84 | $99 | $100 |
| S1 (10 %) | 10k after cost-down | $79 | $94 | $93 |
| S2 (25 %) | 1k | $123 | $141 | $160 |
| S2 (25 %) | 5k | $100 | $117 | $125 |
| S2 (25 %) | 10k | $92 | $108 | $113 |
| S2 (25 %) | 10k after cost-down | $87 | $103 | $105 |
| S3 (35 %) | 1k | $131 | $150 | $172 |
| S3 (35 %) | 5k | $107 | $123 | $134 |
| S3 (35 %) | 10k | $98 | $114 | $121 |
| S3 (35 %) | 10k after cost-down | $92 | $108 | $113 |
| S4 (55 %) | 1k | $146 | $166 | $195 |
| S4 (55 %) | 5k | $119 | $137 | $153 |
| S4 (55 %) | 10k | $109 | $126 | $139 |
| S4 (55 %) | 10k after cost-down | $103 | $120 | $129 |

*(table `price_floors`: the lowest price that meets each channel's minimum. Thresholds: $20 per backer toward fixed costs; 20 % margin on your own site; 15 % on Amazon. They follow K12 8.4.)*

**Verdict, tier by tier.**

| Tier | Verdict | Why |
|---|---|---|
| **$49 VIP** (landing page) | **Remove now.** | It loses $21 per unit at 5k and $14 at 10k even in crowdfunding, the cheapest channel. It never covers its own delivered cost (`all_tiers`). |
| **$69 early bird** (landing page) | **Remove now.** | It earns -$4.88 per unit at 5k, a loss, and pays nothing toward tooling. Even at 10k after the cost-down it earns only $6 a unit. |
| **$79 retail** (landing page) | **Not viable at 1k to 5k units, in any channel.** | On your own site it loses $29 per unit at 1k and $11 at 5k; on Amazon $29 and $11. Even at 10k after the cost-down it still loses about $1 a unit (-1 %) on your own site and on Amazon. 79 USD retail does not carry the landed cost at 1 to 5k units (lead D8). |
| **$79 limited early bird** (lead D8) | **Acceptable as a capped marketing cost.** | Each $79 pledge earns about $8 less than an $89 pledge, and loses about $15 per unit at 1k. 300 of them cost about $2.4k against selling them at $89. Say "limited" and stop at the cap. |
| **$89 launch** (lead D8) | **About break-even per unit at 1k; it does not fund the program at the category's campaign sizes.** | It earns -$7 per backer at 1k and $11 at 5k. Funding delivery needs about 9,600 backers at 25 % (12,625 at 35 %). The crowdfunding floor at 5k is $100. |
| **$99 retail** (lead D8) | **Close to viable as a crowdfunding or pre-order price at about 5k backers. Below the retail-channel minimums at 25 % duty, even at 10k after the cost-down.** | At 5k it leaves $19 a backer, just under the $20 floor ($100). The 20 %-margin price on your own site is $117 at 5k and $103 at 10k after the cost-down (35 % duty: $108). On Amazon it is $125 and $105. $99 retail clears these minimums only at about 10k units after the cost-down with a 10 % tariff (S1 rows). |

*(table `verdict`)*

**What would have to be true for $79 to work.**

| Price | Crowdfund, break even per unit (10 % mkt) | Crowdfund, $20/backer (10 % mkt) | Crowdfund, $20/backer (27 % ads) | Own site, CAC $15, 20 % margin | Amazon, 15 % margin |
|---|---|---|---|---|---|
| $79 | $55.03 | $35.80 | $22.88 | $25.26 | $29.20 |
| $99 | $70.32 | $51.09 | $34.90 | $39.48 | $39.20 |

*(table `max_landed`: the largest landed cost each channel can carry)*

| Tariff | Max ex-works: crowdfunding $20/backer | Max ex-works: own site 20 % margin | Max ex-works: Amazon 15 % |
|---|---|---|---|
| S1 (10 %) | $30.23 | $20.70 | $24.27 |
| S2 (25 %) | $25.47 | $17.08 | $20.22 |
| S3 (35 %) | $22.88 | $15.12 | $18.03 |
| S4 (55 %) | $18.71 | $11.96 | $14.49 |

*(table `required_exw_79`: the ex-works cost that landed limit implies at 10k units, by tariff)*

**$79 as a retail price.** All of these at once:
1. **Lower ex-works cost.** The model's best is $30.42, after the 10k cost-down. At 10 % duty it must fall to $21 to $24 (own site / Amazon), another $6 to $10 per unit. At 25 % it must fall to $17 to $20, another $10 to $13. Both are beyond everything in spec D1 4.3.
2. **A tariff at or below 10 %.** That needs a non-China final origin or a Section 301 exclusion; neither is available to a first China-made run.
3. **Volume.** At least 10k units a year; K12 says about 20k for its lean design.
4. **Cheap customers.** Organic acquisition at $15 or less per order.
5. **Shipping.** Shipping charged to the customer, or postage well below $10.

**$79 as a crowdfunding price.** It can carry a landed cost of $35.80 and still leave $20 per backer. With the D3 parts the lid does not get there even at 10k units after the cost-down with a 10 % tariff: it lands at $36.00, 20 cents over. At 25 % it lands at $42.02.

Spec D1 4.3 said $79 becomes viable for this architecture only after the cost-down, at 10k to 20k units, with tariffs at or below 10 %. With the D3 parts it is just short even then: it needs a further cost cut beyond spec D1 4.3 as well.

**Overall.**
- The lead's ladder ($99 retail, $89 launch, a capped $79) is right to drop $49 and $69, and right that $79 cannot be the retail price.
- Three things need saying plainly.
  - With the lead section 8 and 9 changes and a 25 % tariff, **$99 is itself below what a retail channel needs** until volume, cost-down and tariffs all improve. Spec D1 and D2 4.3 said $99 carries the cost in every channel at 10k after the cost-down, on a 10 % tariff. This model agrees at 10 % (S1 rows) but not at 25 %, which is the realistic floor for a China-made product (K12 audit).
  - K12 itself put the MSRP for an architecture at this cost level at $149 ($129 for its leaner design). $99 retail is a bet on reaching about 10k units, the cost-down and a lower tariff, all three.
  - **$89 to $99 does not fund the tooling without about 7,000 backers** (7,225 at $99, 9,575 at $89), **a higher price, outside money, or a pilot run first.** The bigger problem is not the price of one unit. It is the size of the campaign needed to pay $162k of one-time costs from per-backer contributions of -$7 to $19 at 1k to 5k units (section 7).

---

## 10. What to check next (to replace unverified numbers)

1. **Tariff and classification.** Section 5.4 says what to check.
2. **Quotes**, three per commodity, at 1k / 3k / 5k with tooling (K12 App. B checklist):
   - glass lid factories (R 172, or a stock 62 to 68 mm-rise form);
   - filter OEM: the flat mini-pleat disc (Ø132 field in a Ø140 comb frame, 10 mm pleats at 2.5 mm pitch, potted to the cap with PU or silicone rated 140 °C or more, honeycomb in the chimney). It replaces the $2.83 build-up in section 8. Ask whether the frame must be flame-retardant or metal (lead 9.8);
   - fan OEM (custom 80 mm wheel and motor, rated 120 °C continuous; the acceptance points in spec 5.1);
   - stamping house (the Ø148 basket with a flat tray, finished bead-blast, weld, electropolish, passivate; the 0.3 mm brushed trim band with a rolled edge);
   - silicone moulder (rim r 126 to 165 with the bead for the trim band; LSR glass gaskets 1.5 to 2 mm);
   - injection moulder (PPS hub and nut with the locking tab; PBT shells; production and bridge tools);
   - pack house (30Q-class pack with a protection circuit of 5 A or more, a 72 to 77 °C cut-off and a keyed connector rated 3 A or more; already certified or not);
   - a JLC quote for the real board BOM (24- to 32-pin MCU, load switch, 12 white + 6 amber + 3 red LEDs).
3. **Prototype prices and parts not captured by P01 to P04:**
   - the Delta BFB1012VH-AF00 (listing seen, price not);
   - a donor mini-pleat panel with 10 to 12 mm pleats (none found; section 3.1 says what to look for);
   - a neutral-cure high-temperature potting silicone;
   - a smaller outrunner than the 2212 that P01 found, if the 2212 does not fit the puck;
   - Samsung 30Q, and whether a protected 30Q is sold;
   - Pololu U3V70F5;
   - ATH10K1R25;
   - Bourns SC72AAA;
   - a USD listing of CBM-7530BF-150-493-22;
   - a 1S protection board with a 5 to 6 A trip;
   - a 170 °C normally-closed thermostat;
   - 40-mesh cloth with 0.18 mm wire;
   - F9/E10 glass media samples;
   - food-contact-grade PPS rod for the machined pilot hub and nut.
4. **Fulfilment.**
   - Two 3PL price sheets for the real box (about 34 × 34 × 14.5 cm by this estimate) with lithium handling.
   - USPS Ground Advantage rates.
   - The UPS/FedEx dimension-rounding rule (K12 13).
5. **Crowdfunding and pledge-manager fees**, on their current fee pages.
6. **Certification.**
   - Quotes from two labs, at their Asian sites, for FCC plus a UL 507 / IEC 60335-2-31 safety report.
   - An NRTL preliminary design review before tooling.
7. **Insurance.** A broker quote. Read it for lithium exclusions.
8. **Measured performance.**
   - Cartridge life (F3).
   - Noise with the 7530, and the Medium set-point between 3.6 and 4.0 L/s (A5; lead 9.3). The printed wheel on the hobby ESC whines (P01), so its noise reading is not the wheel's.
   - Typical cooks per week from pilot users: it sets the yearly cartridge cost.
9. **Weigh-in.** The CAD weigh-in sets whether the lid stays under 1,100 g with the thicker gaskets (spec Issue 4). If the upper shell is thinned, re-price line 10.

---

## 11. Issues found in the spec

These are listed, not silently changed. Where the model departs from the spec, it says so above. Spec D3 has no cost roll-up of its own (lead 9.1), so items about spec 4.3 refer to D1 and D2; D3 4.3 quotes this document. Items closed by lead section 9 or by D3 are marked so.

**Open, and new with this revision**
0. **Lead section 10 is not yet costed** (binding, added after this revision). The stepped basket (solid drum, flange, perforated cone, dish), the wider cartridge (Ø146 frame, Ø138 field, ledge seal, nozzle lip with 12 ribs) and the one-drum puck change RA-30, RB-12, RB-13, RB-21, BOM lines 6 to 8 and 9 to 10, and the basket draw-die and cap tooling in 6.1. Re-cost them when spec D4 and CAD V4 are released. Until then every cost figure here is for the D3 parts.
1. **Spec D3 quoted the section-8 cost, not the D3 cost** (D3 0.4, 4.3, 4.4, Appendix C; D3 Issue 11). **Closed by the consistency audit of 23 November:** spec D3 and `docs/design_facts.json` now quote the figures below. This revision prices the D3 parts:
   - ex-works **$49.26 / $37.90 / $33.58** at 1k / 5k / 10k (was $48.51 / $37.32 / $33.04); $30.42 at 10k after the cost-down (was $29.60);
   - landed at 25 % **$69.60 / $52.08 / $45.97**; at 10 % $60.73 / $44.93 / $39.47; after the cost-down $42.02 (25 %) and $36.00 (10 %);
   - delivered at 25 % $88.62 / $70.40 / $64.05; tooling **$94,000**; all one-time costs about $202k;
   - contribution per backer at 5k: $3.07 at $79, $11.02 at $89, $18.97 at $99; at 1k: -$15.16, -$7.21, $0.74;
   - backers to fund delivery: **9,575 at $89, 7,225 at $99**;
   - cartridge $2.83 / $2.00 at the 1k / 10k tiers, landed $3.67 / $2.63;
   - prototypes **$4,623** ($660 / $1,014 / $2,949), with the Delta blower in the Gate 0 total.
   The lead's "about $48.5 / $37.3 / $33.0, tooling about $95k" (lead 9.1) becomes about $49.3 / $37.9 / $33.6 and $94k.
2. **The Rev B drive is in P01, though the spec said it is not** (closed by the audit: spec 4.4 now cites P01 §3.6). Spec 4.4 (fan row d) said no motor or ESC for the printed wheel is in P01 or P03. P01 3.6 lists a hobby 2212-class 920 KV outrunner with a 30 A ESC at $66.86 for four sets (eBay, web-confirmed), and warns that its six-step drive whines. This list uses it (RB-20). A smaller outrunner would suit the puck better; none is web-confirmed.
3. **The MCU cost-down conflicts with lead 9.6** (D3 Issue 11). Spec D1 4.3 saves $0.85 with a CH32V003-class MCU, which comes in 20 pins or fewer [recalled]. This model uses a 24- to 32-pin part and saves $0.60 [unverified]. The cost-down ends at $30.42, not the spec's $28.2.
4. **Pilot units with the 7530 need the taller cap.** Lead 9.7 makes the +14 mm cap the Rev B fallback; the 50- and 300-unit pilots carry the 7530 too, so they stand about 14 mm taller than the 60 mm target (lead 8.5). The spec does not say so.
5. **No donor mini-pleat panel has been found** (D3 Issue 22). Lead 9.2 calls for test cartridges cut from a 10 to 12 mm panel; P02 has none. G0-22 is unverified until the founder measures one.
6. **The upper shell costs as well as weighs.** CAD v3 draws it at 41 g against D1's 25 g. Priced by weight it adds $0.22 at 1k, and as an MJF print it is the dearest pilot plastic ($16). Thinning it (D3 Issue 4) helps both.

**Still open from the earlier revisions**
7. **"Plan basis" is mislabelled (D1, D2).** Spec section 0 and 4.3 called the $46 (1k) and $32 (10k) ex-works figures "Plan basis". The formula in `v2_mass_cost.py` is K12's Target formula applied to nominal prices. K12 puts Plan about 11 % above Target: about $52 and $35. This document's figures are on the same Target basis; budgets should use the Plan figures (last row of `landed_by_tariff`).
8. **The spec's low tariff case cannot happen for a China-made first run.** Spec D1 4.3 showed "Landed, sea, HTS 8414.60, 10 % tariff: $56 / $36". The K12 audit says 10 % is not reachable while Section 301 List 3 (25 %, recalled) applies. The "about $32 landed" target after the cost-down holds only in that 10 % case; this model gets $42.02 at 25 %.
9. **The tooling assist does not match the spec's own tooling.** `v2_mass_cost.py` adds $4.00 per unit at 1k and $0.80 at 10k. The spec's own $84k of tooling, spread over 10k units as K12 does, is $8.40 ($9.40 with this model's tooling list). Effect in this model: +$0.54 to +$4.73 per unit landed across the tariff scenarios.
10. **The tooling list is incomplete.** Spec D1 4.3 puts the opal PC light guide in a family tool with the PBT head, neck and door. A family tool needs one resin and colour (K12 3.1.1), so the light guide needs its own polished tool (about $3k). The list also omits packaging tools (about $2.5k), T1-T2 corrections and texture (about $3k), and the lead 8.4 trim band (about $2.5k). With them, and $1k less for the deleted check-skirt, the total is about $94.0k, over R25 (≤ $85k).
11. **The cost-down hides a labour cut (D1; D2 issue 21).** Spec 4.3 reaches $28.2 at 10k only with labour cut from $2.20 to $2.00 in the script. D1's table does not show that step.
12. **The cartridge cost is still at the optimistic end.** The D3 build-up gives $2.69 of elements and $2.83 from the OEM at 1k (section 8). K06 A8 gives $2.5 to $5 at 1k for a pleat-plus-carbon cartridge, plus $1 to $3 for honeycomb; K12 gives $1.20 to $2.80 for a simpler one. Treat $2.83 as a target to quote against, not an estimate.
13. **The flame-trap cloth found does not match the spec.** Spec 3.2 specifies 40-mesh 304 with 0.18 mm wire (0.455 mm aperture). The only web-confirmed cloth (Alcobra, P04) is 0.010 in wire, about 0.38 mm aperture. D3 4.4 accepts it for the prototype; prototype pressure drop will differ.
14. **Pilot units cannot meet the performance targets.** The 50- and 300-unit pilots carry the catalog 7530 blower. It cannot reach the 6 L/s High speed, and it is about 48 to 50 dBA at Medium (P01). It is rated 70 °C but breathes 73 to 78 °C over a 230 °C pan (D3 Issue 18), so pilot fans will wear out early. Pilot units will not meet R1 and R5, so no published number should come from them.
15. **A minor text mismatch.** `v2_mass_cost.py` names a "150 C thermostat" in BOM line 17; spec 4.1 and 5.3.1 say 170 °C (provisional).

**Closed by lead section 9 or by spec D3**
16. Gate 0 blower: lead 9.7 makes the Delta BFB1012VH a required purchase. It is now in the Gate 0 total (G0-20).
17. Potting sealant: D3 4.4 pots the cut discs with a neutral-cure silicone and keeps RTV108 for the basket band, as this list does (G0-13, G0-23).
18. Prototype cell: lead 9.5 settles it: a flat-top 30Q with a separate 1S protection board rated 5 A or more if no protected 30Q can be bought.
19. Fan-off and fire tests on the PC dome: D3 9.4 runs S2 on the Rev A metal dome; S3 is a lab test after week 8 (audit of 23 November).
20. Control-decision BOM changes (accelerometer out, red LEDs): applied in D3 4.1 and priced here (lead 3, 9.6).
21. Section-8 parts not costed in the spec: lead 9.1 makes this document the cost authority; the D3 parts are priced in section 4.
22. Consumable usage and K12's $149: D3 4.3 now states the three-cooks-a-week limit and cites K12's $149 for the base architecture. The campaign-size test (D1 never ran one) is in D3 4.3 at the section-8 numbers; item 1 updates them.

---

## Appendix: model formulas

**Contract-manufacturer route (1k, 5k, 10k).**
- Ex-works = (M × (1 + s) + L) × (1 + o) + i.
  - M is materials: for each D3 line, the spec D1 4.1 price plus the lead section 3, 8 and 9 changes (`bom_changes`); 5k is interpolated per line (power law between 1k and 10k).
  - s, L, o, i are scrap, labour, overhead and inspection (section 5.1).
- Customs value = 1.01 × ex-works + assist ($9.40).
- Duty = rate × customs value.
- MPF = 0.3464 % of value per entry, clamped to $33 to $650, with one entry per 5,000 units.
- HMF = 0.125 %.
- Landed = ex-works + sea freight (`assumptions`) + duty + MPF + HMF.

**Pilot route (50, 300).**
- M is the sum of the D3 lines' 50- or 300-unit route prices (`pilot_lines`).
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

**Cartridge (D3 flat disc).**
- Media = spec D1 rate ($0.30 / 0.118 m²) × pleated area; pleated area = 0.110 m² ÷ (π / 4), because the round disc is cut from a square pleat block.
- OEM price at 1k = sum of elements × (2.40 / 2.28), the spec D1 mark-up; at 10k = price at 1k × (1.70 / 2.40).

**Mass-driven changes.**
- Silicone rim: D1 price × (CAD v3 mass / D1 mass − 1).
- Moulded plastic parts: (CAD v3 mass − D1 mass) × $0.0133 per gram at 1k, $0.010 at 10k [unverified].

---

## Review notes

Record of the independent review of the section-8 version, 23 November 2026, before lead section 9. Its "now" statements describe that version. Where lead section 9 has since changed them, the note in brackets says so, and the revision notes below give the D3 changes.

Every file was read in full; the script was re-run and reproduces the JSON and CSV byte for byte; every URL traces to a P-report; the cost arithmetic (BOM sums, ex-works, duty, fees, contribution, floors, break-even, funding) was re-derived by hand at the reference points and agrees. What changed:

**Safety**
- RA-12 offered "a dead 18650" as the dummy cell. K11 13.3 (auditor) says never a dead or discharged Li-ion cell. Now an aluminium slug only.
- Rev A lithium notes: added "never solder to a cell" (K08 8.7), the holder wiring for the protection board, cell storage, the 55 °C stop (K08 8.1), what to do if a cell swells or vents, and the correct test limits (S1 45 °C; S2 60 °C goal / 75 °C must).
- Rev B planned S2 (fan-off, gas) and S3 (oil flare) on the PC dome, which sags fan-off and is not for gas (K10). Now unit 1 runs the fan-on tests on the PC dome and unit 2 runs S2 and S3 on the stainless mule or a glass sample. Also fixes the mismatch of two units and one dome. Logged as spec issue 18. [D3 9.4 now does the same.]
- 50-unit pilot: a self-assembled cell pack cannot go by carrier without its own UN 38.3 tests (K11 3.1, 3.2). The pilot route now names a certified stock pack or hand delivery.
- Gate 0: added dust protection for glass-fibre media and carbon, and the 210 to 240 °C hot-melt burn risk. [The hot melt is gone in D3: lead 9.2.] Glass samples: chip inspection and a shield.

**Errors against the inputs**
- RB-13 still specified the D1 cartridge (OD 124 / 26 mm). Now the lead 8.3 size (OD 140 / ID 62 / 18 mm). [Since replaced by the flat mini-pleat disc, lead 9.2.]
- The document said D2 does not apply lead section 8. D2 applies it to geometry and masses. The model now uses D2's masses: lid 1,078 g (was 1,071 g). [D3 uses CAD v3 masses: 1,098 g.] Costs unchanged; the effect of D2's heavier rim and basket (about $0.3 per lid) is stated, not applied. Spec issue 6 rewritten.
- Media: the 8 % reduction compared the lead's gross area with D1's net area. Like for like it is 13 % (D2 issue 7); life range now cites D2's 19 to 39 cooks. [D3: 19 to 37.]
- "$1 of BOM is worth $4 to $6 of retail price" contradicted K12 8 ($1.40 to $2.00 of price floor per $1 landed). Now $2 to $4.
- K12 recommended $149 MSRP for an architecture at V2's cost, not only $129. Added to 7.4 and section 9, and as spec issue 19.
- The break-even table priced the pre-campaign pilot at 25 % in every tariff scenario, while the minimum-viable table used the scenario tariff, so the same 35 % "repay everything" quantity read 14,925 in one table and 14,975 in the other. Now consistent; only the S1, S3 and S4 "all one-time" and "bridge" rows moved, by 25 to 425 backers.
- The light-guide soft tool was labelled "(no)" although its $2,100 saving exceeds its $2,000 cost under the document's own rule. Now "marginal".
- Spec cross-references corrected (D2 issue 21 for the labour cut; D2 issues 19 and 20 for the 7530). D2's prototype budget added to issue 10. The bridge-tooling paragraph now matches its table (rim, gasket and glass-jig tools are cut too).

**Missing or blocking for the founder**
- Rev A was to be bought only after Gate 0 passed, which contradicts spec 9.4 (order in week 0) and delays the week-3 build. Now ordered in week 0.
- "Order first (start of week 0)" included the JLC boards and prints, which cannot be ordered before the design files exist. Split into week-0 items and design-ready items.
- The PA hot-melt sticks need a 210 to 240 °C gun; added G0-21 as optional (like the hardened nozzle), so the required total is unchanged at $4,218. [G0-14 and G0-21 removed in D3: no hand pleating, lead 9.2.]
- Glass RFQ now asks for the Ø300 / Ø100 fallback quote and warns that 3.2 mm glass with the trim band breaks the 1,100 g limit.
- The founder's 17-step plan is ad-driven; section 1 now states the backer counts at the ad-driven marketing level.
- RA-05 used the deleted "Boost" name; now "High". Hall switch type aligned with electronics.md (omnipolar).
- Script: added `--check`, which confirms every table in this document matches the script.

**Not changed, for the lead**
- `docs/electronics.md` (BT0) still lists "dead 18650" as a dummy cell, and `docs/build_and_test_plan.md` still says the BOM carries D1 sizes in some rows (now fixed here). Both are outside this brief.
- The build plan treats the Delta bench blower (G0-20) and the anemometer (RA-45) as needed; this list kept them optional, as lead D6(a) and D2 issue 19 did. [Lead 9.7 has since made the Delta required; the anemometer stays optional.]
- The 300-unit route does not carry the cash for the extra 700 cartridges K12 3.6.3 advises ordering (about $3k), and pilot parts bought from China pay the scenario tariff without their own base rates. Both are small against the gaps shown.

---

## Revision notes

**23 November 2026, revision for spec D3 (lead sections 8 and 9).** The script was revised and re-run; every table above comes from it (`--check` passes), and `docs/cost_model.json` and `docs/bom_prototype.csv` were regenerated. What changed:
- **BOM rebuilt on the D3 parts.** Each line is now a D3 part with its CAD v3 mass (lid 1,098 g, was 1,078 g on D2 allocations). Line numbers follow spec 4.1; the trim band is its own line (2a). Each line starts from its spec D1 price; a new table, `bom_changes`, lists every lead change by section (3, 8, 9) with its status. The rim and the moulded plastics are re-priced by weight at their CAD v3 masses.
- **Cartridge re-costed as the flat mini-pleat disc (lead 9.2):** new table `cartridge_elements` with the basis of each element (media area including the corners cut off a square pleat block, a new comb frame, one larger cap with chimney, PU or silicone potting rated 140 °C or more, comb loading and cure). $2.83 at 1k and $2.00 at 10k, against D1's $2.40 / $1.70 and the section-8 estimate of $2.50 / $1.77. Consumable tables, cost risk and life (19 / 30 / 37 cooks) updated.
- **Basket Ø148 with a flat tray**, an 11.5 mm flame-trap band and the lead 9.8 finish order: -$0.15 at 1k. **Check-skirt deleted** (-$0.12) with thicker glass gaskets (+$0.04); the LSR tool loses its skirt cavity (-$1k). Nut with posts at r 58 and a locking tab: +$0.09.
- **Electronics (lead 9.6):** three red LEDs (+$0.10), a load switch in the fan supply (+$0.25), a pack connector rated 3 A or more (+$0.12). MCU 24 to 32 pins: no baseline change; the cost-down MCU step changed from CH32V003 (-$0.85) to a 24- to 32-pin part (-$0.60).
- **Result:** materials $38.07 / $27.50 at 1k / 10k (were $37.44 / $27.02); ex-works $49.26 / $37.90 / $33.58 (were $48.51 / $37.32 / $33.04); landed at 25 % $69.60 / $52.08 / $45.97 (were $68.68 / $51.38 / $45.32); tooling $94,000 (was $95,000); backers to fund delivery 9,575 at $89 and 7,225 at $99 (were 9,350 and 7,100). The plain statement that $89 to $99 does not fund the tooling without about 7,000 backers, a higher price, outside money or a pilot run is now in sections 2, 7.4 and 9. The $79 crowdfunding case no longer closes even at 10k after the cost-down with a 10 % tariff ($36.00 against $35.80).
- **Prototype lists (lead 9.2, 9.6, 9.7):** Delta bench blower required (G0-20); donor mini-pleat panels (G0-22, what to look for, unverified: P02 has none) and a neutral-cure potting silicone (G0-23) replace the PA hot melt (G0-14) and its glue gun (G0-21), which are removed; G0-06 prints rings, not a pleating comb; Ø148 basket blanks; 24-pixel RGBW ring (RA-21, and RB-22 for unit 2); XT30 pack connectors, never JST-PH; high-side fan-supply switch (RA-46); the printed wheel and the Nidec bench motor move from Rev A (RA-43, RA-44) to Rev B (RB-19, optional RB-23); hobby outrunner + ESC sets from P01 (RB-20); taller 7530 cap (RB-21); 12.5 in rim-ring mould (RB-24); optional tachometer (RB-25); OEM samples now for the flat disc (RB-13); anemometer stays optional. Totals $660 / $1,014 / $2,949, **$4,623** in all (was $4,218).
- **Safety notes:** gas rule of lead 9.4 (no gas cooking with the fire stop enabled until A3 sets the thresholds), 55 °C abort for live cells (lead 9.5), the fan-supply check (lead 9.6), potting-silicone and bench-blower notes, hobby-ESC start-up.
- **Pilot routes:** flat-disc cartridges, the 7530 in the taller cap (pilot units stand about 14 mm taller), MJF shells priced by volume at CAD v3 masses, a 3 A pack connector, the load switch. 50 / 300-unit landed $322 / $157 (were $315 / $152).
- **Section 11** rewritten for D3: six new items (D3 quotes the old cost; the Rev B drive is in P01; the MCU cost-down; pilot height; no donor panel found; the upper shell), nine still open, seven closed by lead section 9 or D3.

**23 November 2026, consistency and safety audit.** No cost figure changed; `--check` passes after the script was re-run.
- **RA-46** (fan-supply high-side switch): the P-MOSFET rating is raised from 3 A to at least 8 A continuous (R_DS(on) 30 mΩ or less at V_GS −2.5 V), because it carries up to about 3.4 A with the 7530 (`docs/electronics.md` A3, Q5). Price unchanged; script, JSON and CSV regenerated.
- **G0-22** donor panels: face at least 146 × 146 mm (was 140 × 140), so one panel gives a D3 disc or a section-10 disc, as `docs/build_and_test_plan.md` 3.1 says. Price unchanged.
- **Gas rule** written out in plain words in the Rev A safety notes (no gas cooking with the prototype until A3; the 170 °C thermostat stays in during A3).
- **Fire test S3** is now a lab test only (a trained operator, after week 8), never at home or by the founder alone; it is no longer listed as a Rev B unit-2 test (3.3), matching `docs/build_and_test_plan.md` 4.20. The PC dome note adds the 180 °C first run and the 110 °C stop.
- **Lead section 10:** the week-0 RFQs now ask for the section-10 cartridge sizes and hold the basket RFQ (section 1); a note in section 3 lists the rows it will change; new item 0 in section 11. Items 1 and 2 of section 11 closed (spec D3 now quotes this document and P01's outrunner).
