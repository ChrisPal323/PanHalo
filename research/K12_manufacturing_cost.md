# K12 — Manufacturing routes and bottom-up cost model inputs

**Project:** PanHalo V2 redesign
**Workstream:** K12 — manufacturing routes, tooling, unit cost, landed cost, pricing
**Date:** 23 November 2026
**Status:** complete as an expert estimate. No web access was available, so nothing in this report is a verified quote. Read section 0 before using any number.

---

## 0. Read this first

### 0.1 Method and limits

- **No web access in this session.** Every price, rate and part family below is recalled from 2024 to mid-2026 catalogs, factory quotes and trade practice. These are inputs for a model, not quotes. The model is only as good as the first three real quotes per commodity. Section 13 (VERIFY-NEXT) lists what to check first, with exact queries.
- **Confidence tags** on every specific number:

| Tag | Meaning |
|---|---|
| [HIGH] | Standard, well-established value or arithmetic on stated geometry |
| [MED] | Recalled from datasheets, catalogs or typical factory pricing. Plausible; verify before committing money |
| [LOW] | Uncertain. Must be verified. Treat as a placeholder with the right order of magnitude |

  In tables, the tag is in the "Conf." column and applies to the whole row.

- **Three cost totals are used throughout:**

| Name | Definition | Use it for |
|---|---|---|
| **Target** | Sum of the most-likely ("nominal") value of each line | What competent sourcing should achieve; the number to negotiate toward |
| **Plan** | Risk-adjusted median (P50) from a Monte Carlo run of the same lines | Budgets, pricing, go/no-go decisions |
| **Stress** | 90th percentile (P90) of the same run | "Can we survive this?" checks |

  Monte Carlo set-up: each line is a triangular distribution (low, nominal, high), lines independent, plus one common-mode multiplier (triangular 0.88 / 1.00 / 1.20) on all material lines because every estimate here comes from the same memory. 60,000 draws. Plan comes out about 11% above Target because the ranges are skewed to the high side, which is how first hardware builds actually go.

- **Tariff scenarios** (duty as a percentage of the factory invoice value, China origin): **Low 10%, Mid 35%, High 55%**. Section 4.4 explains where these come from and why late-2026 status is highly uncertain.
- **Volumes** 50 / 300 / 1,000 / 5,000 are single order quantities, not annual rates.
- **Currency** is USD. For 1,000 and 5,000 units, prices are ex-works / FOB China. For 50 and 300 units, prices are delivered to the founder in the US, before tariffs.
- **Model scripts** (numpy only, re-runnable): `/home/user/panhalo/analysis/cost/k12_costmodel.py` (line items, Monte Carlo, landed cost, campaign P&L, break-even) and `/home/user/panhalo/analysis/cost/k12_pricing_tables.py` (price floors, per-backer cost, lever savings). Change a line in `ITEMS` and every table in sections 6 to 9 can be regenerated.

### 0.2 Terms used

| Term | Meaning |
|---|---|
| NRE | Non-recurring engineering: one-time costs (tooling, certification, samples) |
| CM | Contract manufacturer (assembles, tests, packs) |
| Ex-works / FOB | Price at the factory door / loaded on the ship in China. Freight and duty not included |
| Landed cost | Cost of one finished, packed unit sitting in a US warehouse: ex-works + freight + duty + customs fees |
| MJF / SLS | Powder-bed nylon 3D printing (HP Multi Jet Fusion / selective laser sintering) |
| MUD tool | Injection mold made as inserts for a shared "master unit die" base the molder owns |
| HTS | US Harmonized Tariff Schedule code that sets the duty rate |
| 3PL | Third-party logistics (warehouse that picks, packs and ships orders) |
| CAC | Customer-acquisition cost (marketing spend per order) |
| TACoS | Total advertising cost of sales on Amazon (ad spend / total revenue) |
| EVT / DVT / PVT | Engineering / design / production validation builds |

---

## 1. Bottom line

1. **Unit cost of V2 exactly as briefed, before freight and duty (Plan basis; Target in brackets):**
   about **$205 at 50 units** hand-built in the US ($176; about $95 to $105 on a lean in-house route), **$125 at 300** with 3D-printed plastics and fabricated metal ($112), **$53 at 1,000** ($48) and **$39 at 5,000** ($35) from a Chinese contract manufacturer with production tooling. [MED as a total; individual lines are MED or LOW]
2. **Landed cost in a US warehouse, 5,000 units, sea freight (Plan):** **$46 / $57 / $66** under Low / Mid / High tariffs. At 1,000 units: **$64 / $78 / $90**. [MED for the method, LOW for the tariff level]
3. **Tariffs are the largest swing outside the founder's control: about $20 per unit between Low and High at 5,000 units.** [corrected by auditor: section 6.6 shows order volume (2,000 against 20,000 units, $24) swinging more; tariffs are the largest *uncontrollable* driver. Note also that the Low 10% scenario is not reachable for China-origin goods while Section 301 List 3 (25%) stands; see 4.4.] The realized 2025 to mid-2026 stack for a Chinese-made product of this kind ran from 25% to 55% of invoice value, with a five-week spike near 170% [MED]. Late-2026 status is unknown to me. Classification matters: the product should enter as a "recycling hood incorporating a fan" (HTS 8414.60.00, base rate free [MED]), not as kitchen glassware (12.5% base [MED]).
4. **Rule for the design team:** $1 of factory bill-of-materials becomes $1.15 ex-works, then **$1.27 / $1.56 / $1.79 landed** (Low / Mid / High), then about **$4 to $5 of retail price** at a 3x multiple. [HIGH as arithmetic on the model] [corrected by auditor: these multipliers are on the Target basis. On the Plan basis used for every pricing table and for the section 9 levers, $1 of BOM becomes about $1.28 ex-works and $1.41 / $1.74 / $1.99 landed, i.e. about $4.20 to $6 of retail at 3x.]
5. **One-time costs (NRE):** **$42k lean / $72k nominal / $138k high**. Tooling is about two-thirds of it. Customs duty is also owed on tooling the founder pays for (an "assist"), which most first-time importers miss. [MED]
6. **All-in cost to deliver one unit to one backer** (unit, freight, duty, fulfillment, replacements, plus NRE and fixed campaign costs spread over the run): **$107 to $127 at 2,000 to 3,000 backers** for the base design at Mid tariffs; **$86 to $100** for the Lean configuration (section 9) with lean NRE. A $79 pledge nets about **$74** after platform fees and light marketing, about **$60** if the campaign is ad-driven. [MED]
7. **Verdict on the founder's prices** (detail in section 10):
   - **$49:** below every price floor in every scenario modeled, at every volume up to 20,000 units: it can carry at most $6 to $17 of landed cost (section 10.1), and no configuration lands under $25. Remove it. [corrected by auditor: the original said "below landed cost in every scenario"; that is false, since base V2 at 5,000 units and Low tariff lands at $46 and Lean at 5,000 / Low at $38, both under $49. $49 fails because fees, fulfillment and fixed costs come on top.]
   - **$69:** at or below all-in cost. Not viable except as a deliberately tiny loss-leader, and not recommended.
   - **$79 as MSRP:** not sustainable for this architecture. Landed cost alone would be 58% to 83% of the price at 5,000 units across the tariff scenarios (48% to 69% for Lean). Contribution is negative on Amazon and on paid-traffic direct sales at Mid tariffs.
   - **$79 as a Kickstarter price:** only breaks even if the Lean configuration, Low tariffs and at least about 3,300 organically acquired backers all happen together. I put that conjunction at roughly 10 to 20%.
   - **$89 (the founder's "+$10"):** still short at Mid tariffs.
8. **What the numbers do support:** MSRP **$129** with Kickstarter tiers **$89 (small, limited) / $99 / $109** for the Lean configuration; MSRP **$149** with Kickstarter **$109 to $119** if the base architecture is kept as briefed. $79 MSRP becomes real only for a cost-reduced product at about 20,000 units a year with duties at or under about 10%.
9. **The Lean configuration** is six design changes that remove $5.00 of BOM (**about $7 ex-works, $8 to $11 landed**) without touching filtration, safety or materials: one cartridge in the box, a single bayonet collar instead of collar + clamp ring, four molded parts instead of six, a lighter fin-lip rim, a fan wound for one-cell voltage (no boost converter), and a kraft box. Design to it from the start. [corrected by auditor: two caveats. (a) About $0.6 of the "$7 ex-works" comes from the model also cutting CM margin from 12% to 10% and labor from $2.60 to $2.40 for Lean (Appendix A); that is a sourcing assumption, not a design change. (b) The one-cell fan needs the custom fan, which section 11 item 7 defers until after the first 300 to 1,000 units and which the lean NRE ($0 fan tooling) does not pay for. For a first campaign, either drop that lever (Lean BOM saving $4.50, not $5.00) or add about $3,500 of fan NRE to the lean budget (about $46k). Either way break-even backers rise by roughly 100 to 200; the price verdict does not change.]
10. **Staging:** build 25 to 50 pilots by hand (about $5,000 for 50 on the lean in-house route; $11,000 to $13,000 with bureau-made parts and paid help). **Skip the planned 200 to 300 unit pre-campaign batch unless it is pre-sold**: at $135 to $180 per unit it costs $40k to $54k, as much as the entire lean NRE budget, tooling included. Tool after the campaign and build the first 300 to 500 units from production tools.
11. **Do not cut:** tempered glass, stainless on the hot side, heat-rated resin, real filter media and carbon mass, cell quality and its protections, ball or fluid bearings in the fan, conformal coating, food-contact and battery compliance, drop-tested packaging.
12. **First actions:** send five RFQ packages this month (glass lid factory, injection molder, stamping house, filter OEM, fan OEM) and get the tariff stack confirmed for HTS 8414.60.00. Three real quotes per commodity replace most of the LOW tags in this report.

---

## 2. What is being costed

### 2.1 Part list, materials, processes and mass

Geometry is taken from the team's silhouette study (`/home/user/panhalo/cad/silhouette_study.py`): glass edge radius 150 mm, rise 55 mm at a 52 to 55 mm hole radius, sphere radius about 214 mm. Net glass area after the hole is **0.0739 m²** [HIGH, arithmetic].

| # | Part | Material | Production process | Est. mass | Zone | Cleaning | Conf. |
|---|---|---|---|---|---|---|---|
| 1 | Dome | Tempered soda-lime float glass, 4 mm (3.2 mm option) | Cut, edge-grind, cut and polish hole, bend and temper | **739 g** at 4 mm; **591 g** at 3.2 mm | Hot, food side | Dishwasher | HIGH |
| 2 | Stepped rim | Platinum-cure silicone, 50 to 60 Shore A | Compression molding, post-cure | **218 g** as drawn in the silhouette study; 130 g with a fin-lip profile | Touches pan rim (to about 230 °C) | Dishwasher | MED |
| 3 | Collar | 304 stainless, 0.8 mm | Draw / stamp, brushed or electropolished | 41 g | Hot | Dishwasher | MED |
| 4 | Clamp ring | 304 stainless, 0.8 mm | Stamp | 29 g | Hot | Dishwasher | MED |
| 5 | Basket with solid tray | 304 stainless, 0.6 mm | Deep draw, trim, slot the band | about 100 g | Hottest, greasy | Dishwasher | MED |
| 6 | Grease mesh pad | 304 knitted or woven wire | Knit, compress, bind | 15 to 25 g | Greasy | Dishwasher | LOW |
| 7 | Filter cartridge | PP frame, pleated fine media, about 30 g carbon, PU potting | Filter OEM | 45 to 70 g | Warm (at or under 70 °C) | Replace | LOW |
| 8 | Fan deck | PPS-GF40 or PA66-GF30 | Injection molding | 40 to 55 g | Warm | Wipe | MED |
| 9 | Outer shell | PA66-GF30 (or PBT-GF30), textured | Injection molding | 28 to 40 g | Warm | Wipe | MED |
| 10 | Cap and knob | PA66-GF30 (or phenolic) | Injection molding | 60 to 75 g | Cool | Wipe | MED |
| 11 | Light pipe ("halo") | PC or clear polyamide | Injection molding, polished tool | 6 to 10 g | Cool | Wipe | MED |
| 12 | Button | PA / PC, or silicone | Injection or compression | 1 to 2 g | Cool | Wipe | MED |
| 13 | Battery door | PA66-GF30 | Injection molding | 5 to 8 g | Cool | Wipe | MED |
| 14 | Fan | Brushless outer-rotor motor, PA66-GF or PBT impeller, ball or fluid bearing | Fan OEM | 60 to 90 g | Warm, clean side | None | MED |
| 15 | Cell | 18650 Li-ion, 2.6 to 3.5 Ah (9.4 to 12.6 Wh) | Cell maker | 45 to 48 g | Coolest place | None | HIGH |
| 16 | PCBA | FR-4, 2 layers, about 30 x 45 mm, 60 to 75 placements | Electronics assembler | 10 to 14 g | Cool | None | MED |
| 17 | Gaskets (4 to 5) | Silicone | Compression molding | 15 to 25 g total | Mixed | Mixed | LOW |
| 18 | Hardware | A2 stainless screws, springs, high-temperature magnets, wire, NTC probes | Catalog | 10 to 20 g | Mixed | None | MED |
| 19 | USB-C cable | 1 m | Catalog | 25 to 35 g | None | None | HIGH |
| 20 | Packaging | E-flute box, pulp or corrugated insert, manual | Print and pack vendor | 400 to 450 g | None | None | MED |

### 2.2 Mass budget and why it matters to cost

| Build | Dome | Rim | Stainless + mesh | Cartridge | Puck (parts 8 to 18) | **Product total** |
|---|---|---|---|---|---|---|
| As drawn: 4 mm glass, 218 g rim | 739 | 218 | 190 | 55 | about 300 | **about 1.50 kg** |
| Lighter: 3.2 mm glass, 130 g fin-lip rim | 591 | 130 | 190 | 55 | about 300 | **about 1.27 kg** |

[MED]

- **Glass and rim are two-thirds of the product's mass.** The module is not the weight problem. Oilvent's whole product was 920 g (R01), and "weighs too much" is a founder complaint about V1. The only weight levers that cost nothing are 3.2 mm glass (minus 148 g) and a slimmer rim (minus about 90 g, and it saves about $0.60).
- **Shipping weight** adds the spare cartridge, cable and packaging: **1.75 to 2.05 kg gross** (3.9 to 4.5 lb) in a 33 x 33 x 13 cm box [MED]. The box is light for its size, so carriers bill it by volume (section 4.1).
- **Puck plastics** come out at about 130 to 170 g at 2.2 mm wall on the silhouette-study envelope [MED]. The 350 g module target holds only if the fan is under about 80 g.

### 2.3 What drives cost, in one view (5,000 units, Target basis)

| Group | Lines | $ per unit | Share of materials |
|---|---|---|---|
| Dome assembly | Glass, rim | 4.80 | 17% |
| Hot-side metal | Collar, clamp ring, basket, mesh | 4.30 | 15% |
| Filtration | Two cartridges | 2.80 | 10% |
| Puck mechanical | Six molded parts, gaskets, hardware | 4.90 | 17% |
| Puck electromechanical | Fan, cell, PCBA | 8.60 | 31% |
| Accessories and packaging | Cable, box, insert, manual | 2.75 | 10% |
| **Materials total** | | **28.15** | 100% |

The powered module (fan, cell, PCBA, plastics, most of the assembly labor) is roughly half of the ex-works cost. Section 10.4 uses that split.

---

## 3. Manufacturing routes and cost inputs by commodity

### 3.1 Injection-molded plastics: tooling and piece price in China

#### 3.1.1 Tool classes for parts this size (about 120 mm round shells, mold base about 300 x 300 mm)

| Tool class | Typical spec | Price, one simple part, no side actions | Tool life | Lead time to first shots (T1) | Use for PanHalo | Conf. |
|---|---|---|---|---|---|---|
| Aluminum prototype tool (7075) | Hand-loaded inserts, simple cooling | $1,500–3,500 | 1,000–5,000 shots unfilled; under about 2,000 with 30% glass fiber | 10–15 days | Not recommended: every structural part here is glass-filled | MED |
| MUD / shared-base insert tool in P20 steel | Molder owns the base; you buy cavity and core inserts | $1,200–2,800 | 20,000–100,000 shots | 12–20 days | Best bridge from about 300 to 5,000 units. Get insert ownership in writing | MED |
| Export single-cavity tool, P20 or 718H pre-hardened (30–36 HRC), standard LKM base | Sub-gate or direct gate, water-cooled | $2,500–4,500 | 100,000–300,000 unfilled; 50,000–100,000 with glass fiber before gate and shut-off wear | 25–35 days | Default for shell and cap | MED |
| Same with hardened H13 / S136 inserts (48–52 HRC) | For glass-filled PPS and for polished clear parts | +20–40% | 300,000+ | 30–40 days | Fan deck in PPS; light pipe | MED |
| Each slide or lifter | Any undercut (bayonet lugs, side windows, snap hooks) | +$600–1,500 each | | +3–5 days | Design them out (see 3.1.5) | MED |
| Family mold, two similar parts | Same resin, same color, similar shot weight | 1.4–1.6x one tool (saves 20–30% against two tools) | | | Shell + cap; button + door | MED |
| US quick-turn molder | Aluminum tool, automated quoting | $3,500–10,000 per part | 2,000–10,000+ | 7–15 days | Only if schedule matters more than cash | MED |

Payment is normally 50% at order and 50% on T1 sample approval; the tool stays at the molder [MED]. Put tool ownership and a transfer clause in the purchase order.

#### 3.1.2 Tool plan for the six molded parts

| Tool | Parts | Steel and features | Low | Nominal | High | Conf. |
|---|---|---|---|---|---|---|
| A | Fan deck | Single cavity, hardened inserts if PPS (mold runs at 130–150 °C on oil); 0–2 lifters | $3,500 | $5,000 | $8,500 | MED |
| B | Outer shell + cap/knob | Two-cavity family tool, P20/718H, chemical or spark texture; slides only if side windows are kept | $5,000 | $8,000 | $15,000 | MED |
| C | Light pipe | Single cavity, S136, polished to SPI A2 | $2,000 | $3,000 | $5,500 | MED |
| D | Button + battery door (+ any small bracket) | Small family tool, P20 | $1,800 | $3,000 | $5,500 | MED |
| | T1–T2 corrections, texture, sample shipping | | $1,200 | $3,000 | $5,500 | MED |
| | **Total injection tooling** | | **$13,500** | **$22,000** | **$40,000** | MED |

#### 3.1.3 Resin choice and price

Chinese compounder prices in 2025, black or natural, pallet lots.

| Resin | $ per kg | HDT at 1.8 MPa | Long-term service | UL 94 (base grade) | Mold temperature | Role here | Conf. |
|---|---|---|---|---|---|---|---|
| PP homopolymer | 1.2–1.6 | 55–65 °C (100–110 °C at 0.45 MPa) | about 100 °C | HB | 30–50 °C | Cartridge frame only | MED |
| ABS | 1.6–2.3 | 85–98 °C | 60–80 °C | HB | 50–70 °C | Do not use on this product | MED |
| PC | 2.2–3.3 | 125–135 °C | 115–125 °C | V-2 | 80–100 °C | Light pipe. Hot fats and alkaline dishwasher detergent attack it, so keep it out of the fume path | MED |
| PBT-GF30 | 2.6–3.8 | 200–210 °C | 120–140 °C | HB (V-0 grades common) | 60–90 °C | Alternative for shell/cap. Use a hydrolysis-stabilized grade near steam | MED |
| PA66-GF30, heat-stabilized | 3.0–4.5 | 245–255 °C | 110–150 °C | HB (V-0 grades +$1–2/kg) | 80–90 °C | **Default for shell, cap, door.** Classic cookware-handle resin. Absorbs moisture (0.3–0.6% size change) | MED |
| PPS-GF40 | 6–12 (Chinese compound 6–8; Ryton / Fortron / DIC 9–14) | 260–270 °C | 200–220 °C | V-0 inherent | 130–150 °C (oil) | **Fan deck and any part that can exceed about 120 °C.** Brittle; flashes easily; dark colors only | MED |
| PPSU | 18–30 | about 207 °C | 160–180 °C | V-0 | 140–160 °C | Only if a clear hot part is unavoidable | MED |
| Phenolic (Bakelite) | 1.8–3.0 | Thermoset; 150–180 °C continuous | | V-0 / V-1 | Thermoset molding | Traditional lid-knob material; dishwashers dull it | MED |

#### 3.1.4 Piece-price formula and worked numbers

Per-part cost = resin + machine time + set-up share + inspection and packing, then supplier margin:

`C = [ m x 1.05 x P_resin + (t_cycle / 3600) x R_machine x k_heat + S / Q + c_qc ] x (1 + margin)`

with `m` part mass (kg), 5% runner and scrap, `R_machine` $16–22 per hour for an 80 to 160 tonne press with operator and overhead in Guangdong [MED], `k_heat` 1.2 for oil-heated PPS tools, `S` $150 set-up per run [MED], `Q` run quantity, `c_qc` $0.05, margin 25%.

| Part | Mass | Resin | Cycle | Cost at Q = 1,000 | Cost at Q = 5,000 |
|---|---|---|---|---|---|
| Fan deck, PPS-GF40 at $9/kg | 45 g | $0.43 | 40 s at $22/h x 1.2 = $0.29 | (0.43 + 0.29 + 0.15 + 0.05) x 1.25 = **$1.15** | (0.43 + 0.29 + 0.03 + 0.05) x 1.25 = **$1.00** |
| Outer shell, PA66-GF30 at $4/kg | 30 g | $0.13 | 32 s = $0.20 | **$0.66** | **$0.51** |
| Cap / knob, PA66-GF30 | 65 g | $0.27 | 40 s = $0.24 | **$0.89** | **$0.74** |
| Light pipe, PC at $3.5/kg, 8% cosmetic rejects | 8 g | $0.03 | 30 s at $16/h = $0.13 | **$0.47** | **$0.32** |
| Button | 1.5 g | | | **$0.15** | **$0.10** |
| Battery door | 6 g | | | **$0.25** | **$0.15** |
| **Set of six, should-cost** | | | | **$3.57** | **$2.82** |
| x 1.2 to 1.3 first-time small-customer premium = **model nominal** | | | | **$4.60** | **$3.40** |

[MED]. The model range is $3.10–7.50 at 1,000 and $2.40–5.50 at 5,000.

The same formula for one 40 g shell in each candidate resin, Q = 5,000, 35 s cycle (45 s for PPSU), oil-heated tool for PPS and PPSU:

| Resin | Resin cost in the part | Molded part price | Difference from PA66-GF30 |
|---|---|---|---|
| PP at $1.4/kg | $0.06 | $0.44 | −$0.14 |
| ABS at $2.0/kg | $0.08 | $0.47 | −$0.11 |
| PC at $2.8/kg | $0.12 | $0.51 | −$0.07 |
| PBT-GF30 at $3.2/kg | $0.13 | $0.54 | −$0.04 |
| **PA66-GF30 at $4.0/kg** | $0.17 | **$0.58** | 0 |
| PPS-GF40 at $9/kg | $0.38 | $0.89 | +$0.31 |
| PPSU at $24/kg | $1.01 | $1.77 | +$1.19 |

[MED]. Resin choice is a second-order cost for parts this small: going from the right resin to ABS saves about 11 cents a part. It is never worth it here.

#### 3.1.5 Design choices that move these numbers

- **Form the intake and exhaust "shadow gaps" between two parts at their parting faces**, not as windows in a side wall. Windows need slides (+$600–1,500 each, plus flash risk).
- **Bayonet lugs on the stainless collar, not on plastic**, or mold them as interrupted external features that pull straight.
- **No brass heat-set inserts.** Use thread-forming screws for plastics straight into PA66-GF bosses. Saves $0.10–0.20 and an operation [HIGH as practice].
- **One color (black), textured (VDI 27–33 or a fine chemical texture), no paint.** Paint or soft-touch coating adds $0.30–0.80 per part [MED] and fails near heat and grease. Texture also hides glass-fiber read-through.
- **2.0 to 2.5 mm walls, 1.5° draft plus about 1° per 0.025 mm of texture depth** [HIGH as practice].
- **PPS only where temperature demands it.** If the thermal analysis shows the deck stays under about 110 °C in every fault case, PA66-GF30 saves about $0.30 per unit and $1,000 to $2,000 of tooling.
- **Six parts can be four** (section 9): fold the battery door into a twist cap and make the button a molded flexure in the cap.

### 3.2 Low-volume bridges for 50 to 300 units

#### 3.2.1 Options

Prices are per shell-sized part (35 to 60 cm³).

| Process | Price at 50 pcs | Price at 300 pcs | Lead time | Heat limit | Cosmetics and cleanability | Verdict | Conf. |
|---|---|---|---|---|---|---|---|
| Own FDM print farm in PAHT-CF, PA6-GF or PET-CF | $2–5 of filament ($60–100/kg) plus 2–4 printer-hours | Same | Days | HDT 150–200 °C at 0.45 MPa when dry and annealed; far lower wet or under load | Matte fiber-filled finish hides layer lines. Porous to grease unless sealed with a clear coat | **Best for the next prototypes and for pilot internals** | LOW |
| Own FDM in PPS-CF | $5–10 of filament ($100–160/kg) | Same | Days | HDT about 260 °C | As above. Needs a 310–330 °C hot end, hardened nozzle, warm chamber | Hot-side sleeves and collar prototypes | LOW |
| MJF PA12, Chinese bureau (JLC3DP, PCBWay, WeNext, Unionfab class), dyed black | $4–10 | $3.50–8 | 5–10 days plus shipping | HDT 175 °C at 0.45 MPa, 95 °C at 1.82 MPa; melts at about 187 °C; keep long-term under about 100–110 °C; UL 94 HB | Even matte charcoal, slightly grainy (Ra 6–10 µm). Stains with grease unless vapor-smoothed or coated | **Default pilot route for visible parts** | LOW |
| MJF PA12, US or EU bureau (Xometry, Protolabs, Forecast3D class) | $15–35 | $10–25 | 4–8 days | Same | Same; vapor smoothing easy to add (+$3–8 per part) | When speed or tariff-free supply matters | MED |
| SLS PA12 or PA12-GF | Within about 20% of MJF | | | Similar; flame-retardant (V-0) grades exist | Whiter base, dyes well | Interchangeable with MJF | MED |
| SLA high-temperature resin | $10–30 | Not sensible | 3–7 days | HDT 200–270 °C at 0.45 MPa after post-cure for the high-temperature grades, but brittle | Smooth and paintable; yellows; brittle | Flow-path prototypes, masters for casting | LOW |
| Urethane (vacuum) casting | $10–25 plus a $250–600 silicone tool per about 20 parts | $8–18 plus 15 tools per part | 7–12 days | HDT 70–120 °C by grade | Excellent: texture, color, clear and tinted parts | **Light pipe and 10–20 photo units only** | MED |
| CNC machining in China (POM, PA66-GF, 6061, 304) | $15–40 | $10–25 | 7–12 days | Material-limited | Machined, bead-blasted or anodized | Collar ring; aluminum fan deck for thermal tests | LOW |
| MUD insert tooling (section 3.1.1) | $2–4 per part after $1,200–2,800 per tool | $1–2 | 3–4 weeks | Resin-limited | Production quality | From about 300–500 units | MED |

Notes that affect cost and quality:

- **MJF nylon and grease.** Raw powder-bed nylon is micro-porous. In a kitchen it stains and is hard to wipe clean. Budget vapor smoothing or a ceramic-polymer coating on every customer-touched printed part [MED].
- **MJF tolerance** is about ±0.3 mm or ±0.3% [MED]. A flat 110 mm deck can bow 0.3 to 0.8 mm; rib it and do not rely on it as a sealing face.
- **Printed nylon is fine for the puck** (at or under 70 to 90 °C) **and wrong for anything touching the glass hole or the basket**, where stainless or PPS belongs.
- **Printed parts are not food-zone parts** in this architecture (glass, silicone and stainless are), which keeps the pilot simple.

#### 3.2.2 Break-even against tooling

Break-even quantity = tooling cost / (bridge price per set − molded price per set).

| Tooling spend | MJF set $32 vs molded $4.60 | MJF set $25 vs $4.60 | MJF set $42 vs $6.00 |
|---|---|---|---|
| $12,000 (MUD / family inserts) | 437 sets | 588 sets | 333 sets |
| $22,000 (nominal plan) | 802 sets | 1,078 sets | 611 sets |
| $38,000 (high) | 1,386 sets | 1,862 sets | 1,055 sets |

[HIGH as arithmetic on MED inputs]. Reading: printing wins clearly at 50, is a coin-toss at 300, and loses beyond about 500 to 800 sets. Because the campaign will need tools anyway, money spent printing 300 sets (about $9,600) is mostly thrown away. See section 12.

### 3.3 Stainless parts and mesh

#### 3.3.1 Material and forming facts

- **Grade: 304 (1.4301), 2B finish, 0.5 to 0.8 mm.** Coil in China $2.2–3.0 per kg [MED]; small-lot sheet in the US $5–8 per kg [LOW]. Do not accept 201 (rusts in dishwashers; common in cheap lid rims) or 430 (pits and tea-stains) for parts sold as dishwasher-safe [MED].
- **Basket draw.** For a 92 mm cup, 40 mm deep, with a 130 mm flange, blank diameter `D = sqrt(d_flange² + 4 x d x h) = sqrt(130² + 4 x 92 x 40) = 178 mm` [HIGH]. Draw ratio 178 / 92 = **1.93**, which is at the single-draw limit for annealed 304 (about 2.0 [MED]). Either budget a redraw, or trim the flange to about 120 mm (ratio 1.86).
- **Basket material.** Blank mass at 0.6 mm = 118 g; cut from square strip it consumes 150 g of coil, about $0.33–0.45 [MED].

#### 3.3.2 Price build-up, basket at 5,000 units

| Operation | $ per piece | Conf. |
|---|---|---|
| Coil | 0.40 | MED |
| Blank and draw | 0.25 | LOW |
| Redraw / size | 0.12 | LOW |
| Trim and flange | 0.15 | LOW |
| Slot the band: fiber laser on a rotary axis, 48 slots, about 35 s | 0.45 (or 0.15 with a cam-pierce die) | LOW |
| Degrease and citric passivation | 0.10 | MED |
| Inspect and pack | 0.08 | MED |
| Supplier margin 25% | 0.39 | MED |
| **Total** | **about $1.9** (model: 1.40 / 2.00 / 3.10) | LOW |

Sanity check from mass-market parts: a perforated stainless sink-strainer basket with flange sells for roughly $0.40–1.00 FOB, and a 13-inch stainless splatter screen for $1.50–2.50 FOB [LOW]. Three custom stampings of this size at $1.3 to $2.0 each at 5,000 units is conservative but realistic for a first-time buyer.

#### 3.3.3 Tooling and low-volume routes

| Route | Tooling | Piece price | Volume it suits | Conf. |
|---|---|---|---|---|
| Deep-draw die set for the basket (draw, trim/flange) | $1,800–4,500 | In the build-up above | 1,000+ | MED |
| Cam-pierce die for the band | +$2,000–5,000 | Saves about $0.30 per piece against laser | 5,000+ | LOW |
| Compound dies for collar and clamp ring | $1,000–2,500 each | $0.65–1.40 each at 5,000; $0.90–1.90 at 1,000 | 1,000+ | MED |
| **Total stainless tooling** | **$5,000 / $9,000 / $18,000** (low / nominal / high) | | | MED |
| Metal spinning | Mandrel $150–500 | $3–8 in China, $12–30 in the US | 50–300 | LOW |
| Laser-cut flats plus forming (SendCutSend / OSH Cut class) | None (order minimum about $29) | $3–6 per flat ring; $6–15 for a slotted band at 50 | 1–100 | LOW |
| CNC-turned collar from bar or plate, China | None | $18–35 each at 50 | 5–100 | LOW |
| Modified off-the-shelf stainless cup or bowl (about 100 mm) | None | $1–3 plus your labor | 1–20 | MED |

#### 3.3.4 How to make the "perforated band" (the expensive detail)

| Route | NRE | Band cost at 50 | Band cost at 5,000 | Notes | Conf. |
|---|---|---|---|---|---|
| Strip cut from stock perforated 304 sheet, rolled, tab-locked to a laser-cut tray | $0 | $1–2 | Not applicable | Prototype and pilot | MED |
| Laser slots in the drawn cup | $0–200 fixture | $3–8 (China), $8–15 (US) | $0.40–0.80 | Use slots, not round holes: 40% open area in 2 mm holes is about 660 pierces (about 2,070 mm²); matching that area takes about 86 slots of 2 x 12 mm, or 48 slots of about 2 x 22 mm [corrected by auditor: the original said 48 slots of 2 x 12 mm (1,150 mm²) give the same area; they give about 55% of it] | LOW |
| Photo-etched flat band, 0.3–0.5 mm, rolled and welded | Phototool $100–300 | $5–15 | $1.00–2.50 | Burr-free, any pattern, logo possible; costs more at volume | LOW |
| **Lanced-louver strip from coil, rolled, spot-welded to tray and top ring** | Die $2,000–4,000 | Not applicable | **$0.25–0.50** | No slugs; louvers turn the flow and act as an inertial grease baffle. Cheapest at volume | LOW |
| **Open windows between 3–4 legs, with the washable mesh as the screen** | +$0–1,000 on the trim die | $0.50–1 | **$0.10–0.20** | Fewest operations. The mesh becomes the only barrier, so its retention must be positive | LOW |

Recommendation: do not specify a field of small round holes in a drawn wall. Pick louvers or windows-plus-mesh at the concept stage.

#### 3.3.5 Mesh pad

Knitted 304 wire (0.15–0.25 mm), compressed to a 3–5 mm ring, or 3 to 5 layers of 12 to 20 mesh woven cloth with a bound edge. About 20 g at $8–15 per kg of knitted mesh plus forming: **$0.30–0.90 at 5,000, $0.45–1.20 at 1,000** [LOW]. For prototypes, a stainless scouring pad or woven cloth from McMaster-Carr costs $1.50–5 per unit.

#### 3.3.6 Finish

Hidden parts: 2B finish plus citric passivation to ASTM A967 [HIGH that this is the standard]. Visible collar: brushed or electropolished, +$0.15–0.40 [LOW]. Electropolishing also makes grease release more easily in the dishwasher.

### 3.4 Silicone: rim and gaskets

| Item | Process | Tooling | Piece price | Conf. |
|---|---|---|---|---|
| Stepped rim, about 324 mm outside diameter, 218 g as drawn | High-consistency rubber, compression molded, one cavity; press cycle 4–7 min for a 6–12 mm section; post-cure about 4 h at 200 °C | $1,500–3,500 | **$1.70–3.10 at 5,000; $2.00–3.80 at 1,000; $3–6.50 at 300; $5–14 at 50** | MED |
| Same rim as a fin-lip profile, about 130 g | Same | Same | About $0.60 less at volume | LOW |
| Gaskets (glass-to-collar x2, puck seal, cartridge seat, port plug) | Compression, multi-cavity plates | $300–1,200 per part number; **set $1,000–4,500** | $0.05–0.35 each; **set $0.45–1.30 at 5,000, $0.60–1.80 at 1,000** | MED |
| Liquid silicone (LSR) injection | Automated, 40–90 s cycle | $8,000–20,000 per tool | Lower labor, same material; pays back only above about 20,000–50,000 a year | MED |

Inputs behind the prices: food-grade platinum-cure compound $5–9 per kg, peroxide-cure $3–5 per kg [MED]; finished simple parts in China track weight at roughly $6–10 per kg plus post-cure and deflash [LOW]. That is why rim mass is a direct cost lever.

Compliance and limits:

- US food contact: FDA 21 CFR 177.2600 (rubber articles for repeated use) [HIGH]. Germany / EU retail buyers ask for LFGB, which limits volatiles to 0.5% and effectively requires platinum cure and a full post-cure [MED]. Specify LFGB grade from the start; it costs about 5 to 10% more and removes the "new silicone smell".
- Service temperature 200 to 230 °C continuous, about 250 °C for short periods [MED]. A cast-iron rim during a hard sear can reach that. Every universal lid on the market lives with this; expect slow darkening, and choose a dark color.

**Cheaper route for dome plus rim:** glass-lid factories that sell silicone-rim "universal lids" already mold rims and fit them. Buying the dome and rim as one assembled part from one such factory removes the rim tool from our budget and one assembly step. Expect about $4–6.50 for the pair at 1,000 units [LOW], in line with the separate estimates here.

### 3.5 Glass dome

#### 3.5.1 How tempered lids are made, and what that fixes

Float glass is cut to a circle, the edge is ground, holes are cut and their edges ground, the blank is washed, heated to about 650–700 °C, sagged or pressed onto a ring or full mold to form the dome, and air-quenched to temper it [HIGH as a process description]. Consequences:

- **All cutting happens before tempering.** No hole can be added or enlarged afterwards. (The founder's supplier already said this.)
- **A new dome curvature is cheap**: a bending ring or mold is roughly $300–1,500 [LOW]. Glass is the one custom part with almost no tooling cost.
- **Large center holes are made commercially.** Halogen-oven lids are tempered discs with a large center opening [MED]. [auditor: doubtful. Halogen ovens usually have a glass bowl and a plastic heater head; the "lid with a big hole" precedent is better looked for in extender rings, steamer and pot lids with large vent openings. Downgrade to LOW; VERIFY-NEXT 25.]
- **Hole-size guideline.** Flat-glass tempering practice (ASTM C1048 and fabricator guides) limits a hole to about one-third of the narrow dimension of the glass, with the hole at least two thicknesses from an edge [MED]. For a 300 mm dome, one-third is **100 mm**. The briefed 104 to 110 mm hole is 35% to 37% of the diameter. That is not forbidden, but it is past the common guideline: expect a supplier to push back, add cost for breakage, or ask for 4 mm glass.
- **Expected tolerances** on a bent, tempered lid: diameter ±1.0–1.5 mm, hole ±0.5–1.0 mm, hole position ±1 mm, dome height ±1.5–2 mm, local waviness around a large hole up to 0.5–1 mm [LOW]. The collar must seal on compliant gaskets with at least about 1.5 mm of compression range and never bear metal on glass.
- **Safety options.** Fragmentation test to EN 12150-1, thermal-shock test at a 150 to 200 K step, and a heat-soak test (EN 14179) to weed out nickel-sulfide inclusions that cause spontaneous breakage [MED]. Heat-soaking adds roughly 5 to 10% to the glass price and is cheap insurance for a product-liability file.

#### 3.5.2 Options compared

| Option | Tooling / NRE | Piece price, 1,000 / 5,000 | Minimum order | Mass | Heat | Verdict | Conf. |
|---|---|---|---|---|---|---|---|
| **Tempered soda-lime, bent dome, 4 mm, polished 100 mm hole** | Bending ring $300–1,500; samples | **$2.60–5.00 / $1.90–3.70** | 1,000–3,000 per size; sample lots of 20–50 at $6–15 each plus a $150–400 fee | 739 g | About 250–300 °C continuous; 200–250 K shock | **Default.** Safe fragmentation, cheapest, dishwasher-proof | MED |
| Same in 3.2 mm | Same | +0–10% | Same | 591 g | Same | Take it if the factory will certify fragmentation on bent 3.2 mm | LOW |
| Flat tempered disc with a tall rim or spacer | None | $1.50–3.00 | 500–1,000 | 628 g at 4 mm | Same | Prototype route. US custom shops sell one-offs at roughly $50–120 | LOW |
| Pressed borosilicate dome | Press mold $3,000–10,000 | $2.50–5.00 | 3,000–10,000 | 659 g at 4 mm | 400 °C+ | Not tempered: breaks into shards. No advantage here | LOW |
| Polycarbonate, thermoformed 3 mm | Form tool $300–1,500 | $6–15 | 50 | 266 g | 115–120 °C continuous | Prototype and smoke-visualization only. Hot fat crazes it | LOW |
| PPSU, molded 2.5 mm | Tool $15,000–30,000 | $6–9 | 1,000 | 238 g | 180 °C; V-0 | Amber tint. Costs more than glass | LOW |
| PMP (TPX), molded 2.5 mm | Tool $15,000–30,000 | $3.50–6 | 1,000 | 154 g | About 150 °C short-term; soft; burns (HB) | **Not a cost-down** (+$1–3 a unit, +$15k–25k tooling). Saves 0.4–0.6 kg. Flame and scratch risk | LOW |

#### 3.5.3 Glass at pilot volumes

- **50 units:** a sample-lot order from a lid factory is the best route because it yields production-intent glass early. Budget $6–15 per piece, a $150–400 sample fee and $350–500 of express freight for about 50 kg: **$13–30 delivered, before tariffs** [LOW].
- **300 units:** $3.50–7 per piece plus air or consolidated sea freight: **$5.50–14 delivered** [LOW].
- Lead time 25 to 45 days either way [MED]. Order glass first.

### 3.6 Replaceable filter cartridge

#### 3.6.1 What is assumed

A round cartridge of roughly 86 mm diameter and 25 mm height: a pleated fine-particle pack (0.05 to 0.07 m² of media) and about 30 g of granular coconut carbon held between scrims, in a molded polypropylene frame with a potted seal and a face gasket. The filter workstream owns the media choice; this section only prices the construction.

#### 3.6.2 Factory cost build-up at 5,000 to 10,000 pieces

| Element | $ per cartridge | Conf. |
|---|---|---|
| Pleated media, melt-blown / PET composite in the E11 to H13 class, 0.05–0.07 m² at $1.50–3.00 per m² | 0.08–0.20 | MED |
| Pleat separators (hot-melt bead) | 0.02–0.05 | LOW |
| Activated carbon, coconut shell, 30 g at $2–4 per kg | 0.06–0.12 | MED |
| Carbon retention scrims or mesh | 0.03–0.08 | LOW |
| Frame / end caps, PP, 8–12 g | 0.10–0.25 | MED |
| Potting: two-part polyurethane (ordinary EVA hot-melt softens at 60–80 °C and must not be used here) | 0.06–0.15 | LOW |
| Face gasket | 0.03–0.10 | LOW |
| Labor and line overhead (pleat, cut, pot, fill, close, sample test) | 0.25–0.60 | LOW |
| Bag and label | 0.04–0.10 | MED |
| Supplier margin 20–30% | 0.15–0.40 | MED |
| **Total** | **$0.82–2.05; nominal $1.40** | LOW |

By volume (each): **$4–10 at 50** (hand-built from cut media, printed frames and bulk carbon), **$2.20–6 at 300**, **$1.20–2.80 at 1,000 units of product (2,000+ cartridges)**, **$0.90–2.20 at 5,000** [LOW]. Benchmarks that bracket this: aftermarket pleated robot-vacuum filters at roughly $0.25–0.60 FOB, automotive cabin filters with carbon at $1.00–2.50 FOB [LOW]; retail anchors from R02 are $2 to $7 per filter change.

#### 3.6.3 Ordering facts

- Minimum order for a custom size is typically 500 to 1,000 pieces; tooling $1,000–6,000 (frame mold or die, gasket set-up); 20 to 30 days [LOW].
- For the 300-unit run, order 1,000 cartridges anyway: the unit price roughly halves and the surplus becomes the first spare-filter stock.
- Specify **PFAS-free media** (no PTFE membrane, no fluorinated oil-repellent finish). Several US states now restrict intentionally added PFAS in cookware and related products [MED]; a fluorinated filter in a pan lid is an avoidable problem.

#### 3.6.4 Consumable economics (3-pack, cartridge at $1.40 factory, Mid tariffs)

Landed cost of a 3-pack is about $6.70 including its small box.

| 3-pack retail price | Direct sale contribution (3PL $3.00, postage $5.00, card fees) | Amazon contribution (15% referral, small-item fulfillment about $3.90, 10% ads) |
|---|---|---|
| $19.99 | +$4.40 | +$4.40 |
| $24.99 | +$9.30 | +$8.20 |
| $29.99 | +$14.10 | +$11.90 |

[MED as arithmetic on LOW inputs]. At five cartridges a year per active user, the filter business contributes roughly **$7 to $16 per active user per year**. It pays for customer service; it does not rescue a hardware price that is too low. Price the 3-pack at $24.99, not $19.99.

### 3.7 Fan

| Source | Qty 1 | Qty 100 | Qty 1,000 | Notes | Conf. |
|---|---|---|---|---|---|
| Distributor catalog, 75 x 75 x 30 mm 12 V DC blower with tach / PWM (Delta BFB07-series, Sunon MF75-series, NMB BG07-series: **verify exact part numbers and curves**) | $12–22 | $9–16 | $7–13 | Full curves, safety recognition, 4–12 week factory lead times | LOW |
| Premium (ebm-papst RL-series, Sanyo Denki San Ace B-series) | $30–60 | $25–45 | $20–35 | Best bearings and data. Too expensive for a $99–129 product | LOW |
| Amazon generic "7530" 12 V dual-ball blower (GDSTIME / WINSINN class) | $8–13 | | | Right for the next prototypes. Loose tolerances, noisy | MED |
| Chinese fan factory, their catalog 7530 dual-ball with PWM and tach | Samples $5–10 | $3–5 | $2.20–3.50 | Minimum order 100–500 | LOW |
| Chinese fan factory, **custom impeller on a standard outer-rotor motor**, our fan deck as the housing | Tool $2,000–5,000 plus $300–1,000 of samples | | **$2.80–5.50 at 1,000; $2.20–4.50 at 5,000** | 4–6 weeks to samples. Specify dual ball or fluid-dynamic bearings rated for at least 70 °C ambient, a balance grade, and a tach output | LOW |

Model lines: $8 / 11 / 20 at 50; $4.50 / 8 / 15 at 300; $2.80 / 4.00 / 6.00 at 1,000; $2.20 / 3.30 / 5.00 at 5,000.

Cost-relevant points:

- **Operating point sanity check.** 5 L/s through 150 Pa is `0.005 x 150 = 0.75 W` of air power [HIGH]. At 20 to 30% total efficiency that is 2.5 to 3.8 W electrical, so a 3 to 7 W catalog 75 mm blower run on PWM covers the prototype. [auditor: the power arithmetic is right, but whether a 75 x 30 mm blower actually delivers 5 L/s at 150 Pa is doubtful: from recollection, high-speed 75 mm blowers give roughly 3 to 5 L/s at 150 Pa, i.e. near the top of their curves at full speed, not on part-load PWM. Check against a published curve before fixing the fan bay size; VERIFY-NEXT 26.]
- **A custom wheel costs about the same per piece as a catalog blower.** What it adds is a tool, a minimum order and schedule risk. Design the fan bay so that a catalog 75 x 30 blower drops in for the first 300 to 1,000 units and the custom wheel replaces it later without retooling the deck.
- **A motor wound for one-cell voltage (3.0 to 4.2 V)** removes the 12 V boost converter: about $0.50 of parts and 10 to 15% of the energy [MED]. Handheld fans are built this way. It only makes sense with a custom fan.
- **Never accept a sleeve bearing** in a fan that sits above a 230 °C pan. The price gap to dual ball is $0.40–0.90 [LOW].

### 3.8 PCBA and cell

#### 3.8.1 PCBA build-up at 1,000 pieces (Chinese-sourced components)

| Block | $ per board | Conf. |
|---|---|---|
| Bare PCB, 2-layer FR-4 (Tg 150), 30 x 45 mm, panelized | 0.12–0.25 | MED |
| USB-C receptacle (16-pin) and ESD protection | 0.10–0.25 | MED |
| Charger IC (linear 1 A class $0.05–0.10; switching 2 A class $0.25–0.60) | 0.05–0.60 | MED |
| Cell protection (single-chip protector, or protector IC plus dual MOSFET) | 0.05–0.10 | MED |
| Boost stage to fan voltage: controller, 5–6 A inductor, rectifier, capacitors | 0.35–0.75 | MED |
| Microcontroller (Chinese Cortex-M0+ or RISC-V class, 20 pins) and 3.3 V regulator | 0.12–0.30 | MED |
| Halo LEDs (8–12 side emitters, or 6–8 addressable) | 0.10–0.50 | MED |
| Two NTCs (one on board, one leaded high-temperature probe) | 0.15–0.40 | MED |
| Tact switch, fan / NTC / battery connectors | 0.15–0.40 | MED |
| Passives and bulk capacitors | 0.20–0.40 | MED |
| SMT assembly (60–75 placements) and hand-soldered items | 0.50–0.90 | MED |
| Programming and functional test | 0.15–0.30 | MED |
| Conformal coating | 0.12–0.30 | MED |
| **Total** | **$2.16–5.45; model 2.60 / 3.60 / 5.50** | MED |

By volume: **$6–14 at 50** (prototype-assembly service including set-up, special-part fees and shipping), **$3.50–8 at 300**, **$2.60–5.50 at 1,000**, **$2.10–4.60 at 5,000** [MED]. A separate ring-shaped LED board for the halo would add $0.30–0.80 [LOW]; light the ring from the main board through the light pipe instead. Western-brand power and MCU parts bought through US distributors roughly double the component cost [MED].

#### 3.8.2 Cell

| Class | Examples (verify part numbers and availability) | Capacity | US retail, qty 1–10 | Qty 1,000+ | Notes | Conf. |
|---|---|---|---|---|---|---|
| Tier-1 energy cell | Samsung INR18650-35E, LG INR18650-MJ1, Molicel INR18650-M35A, Panasonic / Sanyo NCR18650GA | 3.35–3.5 Ah | $4.50–7.50 | $2.80–4.50 | Best data and consistency | MED |
| Tier-1 power cell | Samsung INR18650-30Q, Molicel INR18650-P28A | 2.8–3.0 Ah | $4–7 | $2.80–4.50 | More current than this product needs | MED |
| Tier-2 Chinese maker with full certificates | EVE, BAK, Lishen, DMEGC, Great Power, 2.6–3.35 Ah | 2.6–3.35 Ah | $2.50–4 | **$1.10–2.40** | Production default. Require the UN 38.3 test summary, IEC 62133-2 certificate and safety data sheet | MED |
| LiFePO4 18650 | Various | 1.5–1.8 Ah (4.8–5.8 Wh) | $2.50–5 | $1.30–2.50 | Tolerates heat and abuse better; half the energy; needs a different charger and boost design | LOW |
| Unbranded cells with inflated capacity claims | | | | | Never | HIGH |

Model line (cell plus contacts or tabs plus a bimetal thermal cut-off): $3.50 / 5.50 / 9 at 50; $3 / 4.20 / 6.50 at 300; $1.70 / 2.70 / 4.30 at 1,000; $1.40 / 2.30 / 3.90 at 5,000.

Cost-relevant battery facts:

- One 18650 is 9.4 to 12.6 Wh, under the 20 Wh cell threshold that keeps shipping simple [HIGH].
- **Keep the protection circuit on the main board and install a bare cell.** The product then ships as "cells contained in equipment" on the cell maker's own UN 38.3 report. A custom pack (cell plus protection board plus wrap) is a new battery and needs its own UN 38.3 test, roughly $800–2,000 [MED].
- **A user-replaceable cell behind a door** costs about $0.30–0.50 more (door, spring contacts) [LOW]. It future-proofs for the EU rule that portable batteries be removable by the end user from February 2027 [MED], and it turns a dead battery into a $5 repair instead of a warranty return.
- Typical limits are charge to 45 °C and discharge to 60 °C [MED]. The NTC on the cell and the thermal cut-off (about $0.20–0.40 together) are not optional.

### 3.9 Assembly, test, yield and quality control

#### 3.9.1 Operations and time per unit

| Step | Founder / helper (after the first 10 units) | Chinese CM line |
|---|---|---|
| Puck sub-assembly: fan to deck, PCBA, harness, light pipe, button, contacts, shell screws, cap, gasket | 6.0 min | 5.0 min |
| Program and functional test: firmware, run-up, speed steps, tach, LEDs, both NTCs, charge current, flow / pressure check on a jig | 3.5 min | 2.5 min |
| Dome sub-assembly: rim onto glass; collar, gaskets, clamp | 4.5 min | 3.0 min |
| Basket, mesh, cartridge, twist puck on | 1.0 min | 0.8 min |
| Final clean, inspect, label | 1.5 min | 1.2 min |
| Pack: bags, insert, manual, cable, spare cartridge, box, seal | 2.5 min | 2.0 min |
| **Touch time** | **19 min** | **14.5 min** |
| With handling, breaks and rework (divide by 0.75 / 0.85) | **about 25 min** | **about 17 min** |

[MED]

- **Self-build.** First 10 units take 45 to 60 min each. Average over 50 units is about 35 min: **about 29 hours** in total. At a $20 per hour helper rate that is $12 per unit (model nominal; $0 if the founder's time is not paid). With jigs, 300 units average about 25 min: **about 125 hours, $8 per unit**.
- **Chinese CM.** 17 min at a billed rate of $5–7.50 per hour [MED] is $1.40–2.10 of direct labor. Small orders carry line set-up, engineering support and test time, so quotes land at **$2.50–5.50 per unit at 1,000 and $1.80–4.00 at 5,000**. On top, the CM adds overhead and profit on everything it buys: **10–22% at 1,000, 8–18% at 5,000** [MED].

#### 3.9.2 Yield and scrap

| Loss | Self-build, 50–300 | CM, 1,000–5,000 | Conf. |
|---|---|---|---|
| Glass rejected on arrival (scratches, bubbles, chips, warp) | 3–6% | 2–4% (supplier credits part of it) | LOW |
| Cosmetic rejects on printed or molded parts | 5–10% printed | 2–5% (molder absorbs most) | MED |
| PCBA first-pass yield | 92–98% | 97–99.5% | MED |
| Fans dead or noisy on arrival | 1–3% | 0.5–1.5% | LOW |
| Units reworked at final test | 5–10% | 2–5% | MED |
| **Scrap allowance used in the model** | **8% / 5% of materials** | **3.5% / 2.5%** | MED |
| Breakage in transit to the customer | 0.5–2% | 0.5–2% | LOW |

#### 3.9.3 Quality control cost

Third-party pre-shipment inspection costs $250–350 per inspector-day [MED]; one day per shipment is $0.30–0.50 per unit at 1,000 and under $0.10 at 5,000. Use AQL 2.5 major / 4.0 minor as the acceptance standard [HIGH as convention], approve signed "golden samples" of every cosmetic part, and require a 100% functional-test record by serial number. A test jig that checks flow against a calibrated orifice costs $500–1,500 to build [MED] and is the only way to catch a leaking gasket or a weak fan.

### 3.10 Packaging

| Item | 50 | 300 | 1,000 | 5,000 | Conf. |
|---|---|---|---|---|---|
| Color box, E-flute, 33 x 33 x 13 cm, four-color litho-laminated, matte | $4–8 (US digital short run) | $2.50–4.50 | $1.20–2.20 | $0.80–1.50 | MED |
| Insert: die-cut corrugated (pilot) or molded pulp (production; tool $800–4,000) | $0.50–1.50 | $0.50–1.20 | $0.40–0.90 | $0.35–0.80 | MED |
| Manual and quick-start card | $0.50–1.00 | $0.30–0.60 | $0.10–0.30 | $0.08–0.20 | MED |
| Bags, labels, battery mark, desiccant | $0.20–0.50 | $0.15–0.40 | $0.10–0.25 | $0.08–0.20 | MED |
| Share of a 4-unit master carton | $0.50–1.50 | $0.50–1.20 | $0.40–0.75 | $0.30–0.60 | MED |
| **Model line (low / nominal / high)** | **5 / 8 / 14** | **3 / 4.80 / 8** | **2.00 / 2.90 / 4.50** | **1.50 / 2.20 / 3.50** | MED |

- **Design the retail box to ship in its own container.** A 3PL over-box costs $0.50–1.50 per order and adds volume.
- **Drop-test it** (ISTA 3A or the Amazon ISTA 6 method [HIGH that these are the standards]) before ordering 1,000 boxes. This is a 0.6 to 0.7 kg sheet of glass in the mail.
- **Nest the puck inside the dome** with its knob through the glass hole and the box drops from 13 cm to about 9.5 cm tall: 27% less volume, which cuts sea freight, storage, air freight and UPS / FedEx billing weight (section 4.1).

---

## 4. Freight, duties and tariffs

### 4.1 What carriers will bill

| Quantity | 33 x 33 x 13 cm box | Nested 33 x 33 x 9.5 cm box | Conf. |
|---|---|---|---|
| Volume | 14.2 L = 0.50 cu ft | 10.3 L = 0.365 cu ft | HIGH |
| Actual gross weight | 1.75–2.05 kg (3.9–4.5 lb) | Same | MED |
| Air-freight chargeable weight (volume / 6,000, plus 12% master-carton overhead) | **2.64 kg** | 1.92 kg | HIGH |
| UPS / FedEx domestic billing weight (cubic inches / 139) | 6.2 lb, billed as **7 lb**; **8 lb** if the carrier rounds each dimension up to the next whole inch (13 x 13 x 6 in) [auditor: doubtful, check current rounding rule] | 4.5 lb, billed as 5 lb (5 lb either way) | MED |
| USPS Ground Advantage | Volume surcharge starts above 1 cu ft, so billed on actual 4–5 lb or the 0.5 cu ft cubic tier | Lower cubic tier | MED |
| Units per 40-ft high-cube container (about 68 m³ usable) | about 4,280 | about 5,900 | MED |

### 4.2 Freight per unit, China to a US warehouse

| Mode | Rate basis | 300 units | 1,000 units | 5,000 units | Door-to-door time | Conf. |
|---|---|---|---|---|---|---|
| Sea, less-than-container | $180–350 per m³ all-in at 5–16 m³, plus $400–700 fixed (customs entry, security filing, bond, delivery) | $5–8 | **$2.70–6.00** (model 4.00 + 0.55 fixed) | | 30–40 days West Coast, 40–55 East Coast | LOW |
| Sea, full 40-ft high-cube | $4,500–8,000 per container door to door | | | **$1.10–2.60** (model 1.60 + 0.18 fixed) [auditor: 5,000 un-nested units need about 1.17 containers (4.1), so this is one container plus about 11 m³ of LCL, roughly $1.30–2.40; nested boxes fit in one container] | Same | LOW |
| Air freight through a forwarder | $4.50–7.50 per chargeable kg | $12–20 | $10–19 | $9–17 | 5–10 days | LOW |
| Express courier | $7–11 per kg | $18–29 | | | 3–6 days | LOW |

Air costs about **$10 per unit more than sea** at every volume. Use air for pilot parts only. Ocean rates swung by a factor of three during 2024 and 2025 [MED]; check a current index before budgeting.

### 4.3 US tariff classification candidates

Base ("general") rates and Section 301 list assignments are from memory of the 2024–2025 schedule. **Verify every row at hts.usitc.gov before relying on it.**

| HTS | Description | Base rate | Section 301 on Chinese origin | Fit | Conf. |
|---|---|---|---|---|---|
| **8414.60.00** | Ventilating or recycling hoods incorporating a fan, whether or not fitted with filters, largest horizontal side not over 120 cm | **Free** | List 3: +25% | **Best fit for the complete product.** The heading names exactly this: a recycling hood with a fan and filters | MED |
| 8414.51.90 | Table, floor, wall, window, ceiling or roof fans, motor not over 125 W, other | 4.7% | List 4A: +7.5% | Weak fit; it is not that kind of fan | LOW |
| 8414.59.65 | Other fans | 2.3% | +25% | Fits the bare blower as a component | LOW |
| 8421.39.01 | Filtering or purifying machinery for gases | Free | List 1: +25% | Air-purifier heading. The hood heading is more specific | MED |
| 8421.99.01 | Parts of filtering machinery | Free | +25% | Replacement cartridges | LOW |
| 7013.49.10 | Kitchen glassware, pressed and toughened (tempered) | 12.5% | +7.5% or +25% | A bare glass lid. **Avoid having the product treated as a glass lid with accessories** | LOW |
| 7323.93.00 | Kitchen or household articles of stainless steel | 2.0% | +7.5% or +25%; possible Section 232 exposure on steel content | Bare basket or mesh sold as spares | LOW |
| 8507.60.00 | Lithium-ion batteries | 3.4% | +25% (raised from 7.5% on 1 January 2026 for non-vehicle batteries) | Cells imported separately for US assembly | MED |
| 8537 / 8538 / 8543 | Assembled circuit boards (by function) | 0–2.7% | +25% | PCBAs imported separately | LOW |
| 4016.93 / 3926.90 | Gaskets / other articles of silicone | 2.5% / 5.3% | +25% | Silicone parts imported separately | LOW |

**Action:** request a binding classification ruling from US Customs for the complete product under 8414.60.00. It is free and typically takes about a month [MED]. Describe the product in every commercial document as a "recirculating cooking-fume hood with fan and filter", never as a "lid".

### 4.4 Additional tariffs on Chinese goods: history, uncertainty, scenarios

What I recall, for a product with a free base rate on Section 301 List 3:

| Period | Stack | Total | Conf. |
|---|---|---|---|
| 2019 to January 2025 | Section 301 at 25% | 25% | MED |
| 4 February to 3 March 2025 | + emergency-powers ("fentanyl") tariff 10% | 35% | MED |
| 4 March to 8 April 2025 | fentanyl tariff raised to 20% | 45% | MED |
| 9 April to 13 May 2025 | + "reciprocal" tariff escalated to 125% | about 170% | MED |
| 14 May to 9 November 2025 | reciprocal cut to 10% (truce) | 55% | MED |
| 10 November 2025 to February 2026 | fentanyl tariff cut to 10% | 45% | MED |
| Late February 2026 onward | As I recall it: the Supreme Court held on 20 February 2026 that the emergency-powers statute does not authorize tariffs; a temporary 10% global surcharge under Section 122 of the Trade Act followed, limited by statute to 150 days (to about late July 2026) | about 35% | LOW |
| **November 2026 (today)** | **Unknown to me.** Possible: Section 301 alone (25%); Section 301 plus a successor surcharge or new Section 301 / 232 actions (35–55%+) | **?** | **LOW** |

Other moving parts [all LOW unless noted]:

- The $800 duty-free "de minimis" threshold was suspended for China from 2 May 2025 and for all origins from 29 August 2025 [MED]. **Every prototype parcel from China now pays duty**, usually collected by the courier with a $10–30 handling fee.
- Section 232 steel and aluminum tariffs went to 50% in June 2025 and the list of "derivative" products was widened twice in 2025 [MED]. Whether 8414.60 or 7323.93 is on that list today needs checking. If the product were caught, the 50% would apply to the declared value of its steel content (a few dollars), not the whole product.
- Section 301 on lithium-ion non-vehicle batteries rose to 25% on 1 January 2026 [MED]. It matters only if cells are imported on their own.

**Scenarios used in the model** (duty as a percentage of factory invoice value):

| Scenario | Rate | What it represents |
|---|---|---|
| **Low** | **10%** | Best case: a non-Chinese final origin with a baseline surcharge, or a Section 301 List 4A classification. [corrected by auditor: not reachable for a China-made first run. Under 8414.60.00 the List 3 rate alone is 25%; a List 4A classification (8414.51, 4.7% base + 7.5%) is about 12% before any surcharge and is a weak fit; non-Chinese origin needs 5,000 to 10,000 unit minimums (4.6). For a first campaign built in China, treat 25% as the floor and the Low rows as a policy-change scenario only.] |
| (reference) | 25% | Section 301 List 3 alone, nothing else. Interpolate: Low + 60% of the Low-to-Mid gap |
| **Mid** | **35%** | Most likely as of my knowledge: Section 301 at 25% plus about 10% of general surcharge. [auditor: a Section 122 surcharge is limited to 150 days and, on the author's own timeline, lapsed around late July 2026 unless extended or replaced; its rate may also have been raised above 10%. The 10% component is an assumed successor, not a known rate. Doubtful; VERIFY-NEXT 1] |
| **High** | **55%** | The May to November 2025 level |
| Stress (not modeled) | 100%+ | April 2025. At that level importing stops; the response is to wait or to move final assembly |

### 4.5 Customs mechanics that cost real money

| Item | Rule | Cost effect | Conf. |
|---|---|---|---|
| Customs value | US duty is charged on the price paid to the foreign seller (FOB basis). International freight and insurance are not dutiable | Model uses ex-works x 1.01 | HIGH |
| **Tooling is an "assist"** | Molds, dies and tools the buyer pays for and the factory uses must be added to customs value, apportioned over the units. US-performed design and engineering is exempt | $40,000 of tools over 10,000 units adds $4.00 to each unit's value: **+$0.42 / +$1.42 / +$2.22 duty per unit** at Low / Mid / High. Included in the model | HIGH |
| Merchandise processing fee | 0.3464% of value, about $33 minimum and about $650 maximum per entry | About $0.12–0.18 per unit | MED |
| Harbor maintenance fee | 0.125% of value on ocean shipments | About $0.05 | HIGH |
| Customs bond | Single-entry bond, or a continuous bond sized at 10% of annual duties (minimum $50,000 bond, about $450–700 a year) | In the fixed costs | MED |
| Broker entry and security filing | $125–250 per entry, $35–75 per filing | In the fixed costs | MED |
| First-sale valuation | If buying through a trading company, duty can be based on the factory's price, with paperwork | Saves duty on the middleman's margin | MED |
| Origin marking | Product and box must say "Made in China" | No cost if designed into the tools and artwork | HIGH |

### 4.6 Alternative origins and US final assembly

| Option | Duty picture (as of my knowledge) | Practical at our volume? | Net effect at Mid tariffs | Conf. |
|---|---|---|---|---|
| China CM, finished goods | 35% on the full factory invoice | Yes. Every supplier is within a few hours of the CM | Baseline | |
| Chinese parts, **final assembly, test and pack in the US** | Duty on parts only (about 60–65% of the finished-goods value), each at its own rate; US labor and packaging are not dutiable | Yes, up to about 1,000 units. The founder controls quality. Can be labeled "Assembled in USA from imported parts" | Saves about $4–5 of duty, adds about $4–7 of labor: neutral at Mid, favorable at High | LOW |
| Vietnam, Thailand or Malaysia CM | 2025 "reciprocal" rates were 19–20%, with 40% for goods judged transshipped; no Section 301 | Minimum orders of 5,000–10,000; most components still come from China; origin needs real transformation there | Minus $6–9 per unit if the origin claim holds | LOW |
| Mexico | Free if the product qualifies under USMCA rules; 25–30% in 2025 if not | Not below about 20,000 units | | LOW |

For the first production run, stay in China and keep the US-assembly option open by designing the puck as a tested sub-assembly that can ship separately from the glass.

### 4.7 Lithium-battery logistics

- The product ships as UN 3481, lithium-ion cells contained in equipment, under the small-cell provisions for air (packing instruction 967, Section II) and sea [MED]. The carton needs the lithium-battery mark above small consignment sizes, and the shipper needs the cell's UN 38.3 test summary.
- Air rules on state of charge tightened for 2026 (30% or less; confirm whether mandatory for cells contained in equipment) [LOW]. Ship at about 30% either way.
- 3PLs and Amazon ask for the safety data sheet and test summary before accepting stock; some add a handling surcharge of $0.25–1.00 per order [LOW].

---

## 5. Fulfillment, platform fees, returns and marketing benchmarks

### 5.1 Cost to get one order to a US customer

| Element | Low | Nominal | High | Conf. |
|---|---|---|---|---|
| 3PL pick, pack and label (single item in its own shipping box) | $2.50 | $3.25 | $4.50 | MED |
| Postage, 4–5 lb, 0.5 cu ft, average US zone (USPS Ground Advantage commercial or cubic rate; UPS Ground Saver class) | $8.50 | $10.25 | $14.00 | LOW |
| **Per order** | **$11.00** | **$13.50** | **$18.50** | LOW |
| Storage, 0.5 cu ft for 2–3 months at $0.45–0.75 per cu ft per month | $0.45 | $0.90 | $1.90 [auditor: the stated rates give at most $1.13; $1.90 implies about 5 months] | LOW |
| Receiving, per unit | $0.15 | $0.30 | $0.60 | LOW |
| Founder self-ships the pilot (postage bought through a discount-label service) | $9 | $11 | $15 | MED |

Many 3PLs have monthly minimums of $250–500 [LOW]; ask before signing.

### 5.2 Amazon (Fulfilled by Amazon)

Referral fee 15% in Kitchen [MED]. Fulfillment fee about **$8–9** for a large-standard unit billed at 6–7 lb [LOW]. Storage $0.78 per cu ft per month January to September and $2.40 October to December [LOW], so $0.39 or $1.20 per unit per month. Inbound placement $0.30–0.70 per unit [LOW]. Advertising runs 30–50% of sales during launch and 10–20% of total sales once ranked [LOW]. Returns in small kitchen appliances run 5–10% [LOW].

### 5.3 Kickstarter

- Platform fee 5% of funds collected, plus payment processing of 3% + $0.20 per pledge [HIGH]. The fees also apply to shipping charges collected.
- Dropped pledges (failed cards) 1–2% [MED]. Pledge-manager software about 2% of funds plus about 5% of add-on sales [LOW].
- Funds arrive about two weeks after the campaign ends [MED].
- Model: 9.5% (5% + 3% + 1.5% dropped pledges) + $0.20 on pledge plus shipping, plus 1% of pledge for the pledge manager.

### 5.4 Returns and warranty

| Channel | Assumption | Basis | Conf. |
|---|---|---|---|
| Kickstarter | 4% of units replaced (breakage in transit, early failures); each costs a landed unit plus $13.50 | Glass in the mail; first production lot | LOW |
| Direct and Amazon | 6% of revenue reserved (5% returns, mostly unsellable because it is a used cooking product, plus 1–2% warranty) | Category norms | LOW |
| Warranty failure modes to design against | Fan bearing, battery fade from heat, cracked glass, lost small parts | | |

### 5.5 Marketing benchmarks

| Metric | Benchmark | Conf. |
|---|---|---|
| Pre-launch email lead from paid social | $1.50–4 each | LOW |
| Leads who place a $1 reservation | 5–15%, so $15–40 per reservation | LOW |
| Reservation-holders who pledge | 25–40%; ordinary leads 1–3% | LOW |
| Live-campaign ad return (agency-reported) | 2–4x; agencies take 10–20% of attributed funds plus a retainer | LOW |
| Blended marketing cost, ad-driven campaign | **20–35% of funds raised** (model: 27%) | LOW |
| Organic, press and creator-led campaign | **5–12% of funds raised** (model: 10%) | LOW |
| Steady-state paid social for an $80–130 kitchen gadget | `CAC = CPM / (1000 x CTR x CVR)`. $18 / (1000 x 1.2% x 2.2%) = **$68**; $15 / (1000 x 1.5% x 3.0%) = **$33** | LOW |
| Creator / affiliate marketplaces | 10–20% commission plus a 6–8% platform fee | LOW |

Reading: a product priced under $100 cannot pay a $40 acquisition cost unless its landed cost is under about $15 to $20. Kitchen gadgets at this price live on organic video, Amazon search and retail shelves, not on paid social. A smoke-capture demo is unusually good organic content, which is the one structural marketing advantage PanHalo has.

---

## 6. The cost model

Confidence for sections 6 to 10: every figure is a model output, that is, exact arithmetic [HIGH] on inputs that are [MED] or [LOW]. Treat unit-cost totals as [MED] at 1,000 and 5,000 units and [LOW] at 50 and 300 units; treat anything that depends on the tariff scenario, on postage or on marketing spend as [LOW] until verified.

### 6.1 Build route assumed at each volume

| Volume | Route | Plastics | Metal | Assembly | What the line prices include |
|---|---|---|---|---|---|
| 50 | Founder-built pilot in the US | MJF from a bureau for visible parts, own FDM for internals | Laser-cut, spun or modified stock parts | Founder plus one helper | Delivered to the founder, small-parcel freight in, tariffs separate |
| 300 | US-built bridge run, no production tooling | MJF, dyed and smoothed | Spun and laser-cut | Founder plus two helpers | Same |
| 1,000 | Chinese CM, production tooling | Molded | Stamped and drawn | CM | Ex-works; tooling paid separately (section 7) |
| 5,000 | Same | Same | Same | CM | Same |

### 6.2 Line items: low / **nominal** / high, USD per unit

| # | Line item | 50 units | 300 units | 1,000 units | 5,000 units | Conf. |
|---|---|---|---|---|---|---|
| 1 | Glass dome, 300 mm, 4 mm tempered, polished center hole | 13.00 / **19.00** / 30.00 | 5.50 / **9.00** / 14.00 | 2.60 / **3.50** / 5.00 | 1.90 / **2.60** / 3.70 | MED at volume, LOW at 50–300 |
| 2 | Silicone stepped rim (about 200 g, food grade) | 5.00 / **8.00** / 14.00 | 3.00 / **4.20** / 6.50 | 2.00 / **2.70** / 3.80 | 1.70 / **2.20** / 3.10 | MED |
| 3 | Stainless collar + clamp ring (2 pieces, 304) | 9.00 / **18.00** / 40.00 | 6.00 / **10.00** / 18.00 | 1.80 / **2.60** / 3.80 | 1.30 / **1.80** / 2.70 | LOW |
| 4 | Stainless basket, solid tray + slotted band | 8.00 / **15.00** / 30.00 | 5.00 / **8.00** / 14.00 | 2.00 / **2.90** / 4.30 | 1.40 / **2.00** / 3.10 | LOW |
| 5 | Grease mesh pad | 1.50 / **2.50** / 5.00 | 0.80 / **1.40** / 2.50 | 0.45 / **0.70** / 1.20 | 0.30 / **0.50** / 0.90 | LOW |
| 6 | Filter cartridge x 2 (installed + spare) | 8.00 / **12.00** / 20.00 | 4.40 / **7.00** / 12.00 | 2.40 / **3.60** / 5.60 | 1.80 / **2.80** / 4.40 | LOW |
| 7 | Plastic parts set (6 pieces) | 12.00 / **35.00** / 75.00 | 20.00 / **32.00** / 50.00 | 3.10 / **4.60** / 7.50 | 2.40 / **3.40** / 5.50 | MED at volume, LOW at 50–300 |
| 8 | Centrifugal fan, 75–85 mm brushless, PWM + tach | 8.00 / **11.00** / 20.00 | 4.50 / **8.00** / 15.00 | 2.80 / **4.00** / 6.00 | 2.20 / **3.30** / 5.00 | LOW |
| 9 | 18650 cell + contacts + thermal cut-off | 3.50 / **5.50** / 9.00 | 3.00 / **4.20** / 6.50 | 1.70 / **2.70** / 4.30 | 1.40 / **2.30** / 3.90 | MED |
| 10 | PCBA, coated, programmed, tested | 6.00 / **9.00** / 14.00 | 3.50 / **5.20** / 8.00 | 2.60 / **3.60** / 5.50 | 2.10 / **3.00** / 4.60 | MED |
| 11 | Silicone gasket set (4–5 pieces) | 2.00 / **4.00** / 8.00 | 1.20 / **2.20** / 4.00 | 0.60 / **1.00** / 1.80 | 0.45 / **0.75** / 1.30 | LOW |
| 12 | Hardware, wiring, NTC leads, labels | 2.00 / **3.50** / 6.00 | 1.20 / **2.00** / 3.50 | 0.60 / **0.95** / 1.60 | 0.45 / **0.75** / 1.30 | MED |
| 13 | USB-C cable, 1 m | 1.00 / **1.50** / 3.00 | 0.70 / **1.10** / 2.00 | 0.40 / **0.65** / 1.10 | 0.35 / **0.55** / 0.95 | MED |
| 14 | Packaging set | 5.00 / **8.00** / 14.00 | 3.00 / **4.80** / 8.00 | 2.00 / **2.90** / 4.50 | 1.50 / **2.20** / 3.50 | MED |
| | **Materials and packaging, sum of nominals** | **152.0** | **99.1** | **36.4** | **28.15** | |

The 50-unit "low" column is the lean route: all plastics printed in-house, metal parts made from laser-cut flats and stock cups, cartridges hand-built. It sums to **$84**.

### 6.3 From materials to unit cost (before freight and duty)

| Row | 50 | 300 | 1,000 | 5,000 |
|---|---|---|---|---|
| Materials and packaging, nominal | 152.0 | 99.1 | 36.4 | 28.15 |
| Scrap and yield allowance (8% / 5% / 3.5% / 2.5%) | 12.16 | 4.96 | 1.27 | 0.70 |
| Assembly, test and pack labor | 12.00 | 8.00 | 3.60 | 2.60 |
| CM overhead and profit (15% at 1,000; 12% at 5,000) | 0 | 0 | 6.19 | 3.77 |
| Third-party inspection and export handling | 0 | 0 | 0.50 | 0.18 |
| **Target unit cost** (sum of nominals) | **176.2** | **112.1** | **48.0** | **35.4** |
| Monte Carlo P10 | 177.3 | 111.3 | 48.1 | 35.7 |
| **Plan unit cost** (Monte Carlo P50) | **204.8** | **125.2** | **53.1** | **39.4** |
| **Stress unit cost** (Monte Carlo P90) | 236.6 | 141.3 | 58.8 | 43.7 |
| For reference: sum of all lows / all highs | 87 / 348 | 68 / 191 | 31 / 80 | 23 / 59 |

Formula: `unit cost = (materials x (1 + scrap) + labor) x (1 + CM margin) + inspection`.

Why Plan sits above Target: each line's high side is longer than its low side, and a first-time buyer's estimates tend to err in one direction together. A tough, experienced buyer at 5,000 units could beat Target by 10 to 15% (about $30 to $32); a 20,000-unit program would be in the mid $20s.

### 6.4 Landed cost in a US warehouse

For 1,000 and 5,000 units: `landed = ex-works + sea freight + broker and fixed fees + (ex-works x 1.01 + tooling assist $4.00) x (tariff + 0.47% fees)`.
For 50 and 300 units (built in the US): `landed = unit cost + tariff x materials imported directly from China` (48% of materials at 50 units, 90% at 300).

| Volume | Tariff scenario | Target | **Plan (P50)** | Stress (P90) |
|---|---|---|---|---|
| 50 | Low 10% | 183.5 | **213** | 246 |
| 50 | Mid 35% | 201.7 | **235** | 271 |
| 50 | High 55% | 216.3 | **252** | 291 |
| 300 | Low | 121.0 | **135** | 153 |
| 300 | Mid | 143.3 | **160** | 181 |
| 300 | High | 161.1 | **180** | 203 |
| 1,000 | Low | 58.0 | **64.0** | 70.3 |
| 1,000 | Mid | 71.1 | **78.4** | 86.2 |
| 1,000 | High | 81.6 | **90.0** | 98.8 |
| 5,000 | Low | 41.4 | **46.0** | 50.7 |
| 5,000 | Mid | 51.3 | **57.0** | 62.7 |
| 5,000 | High | 59.2 | **65.7** | 72.4 |

Air freight instead of sea adds about $10 per unit to every 1,000 and 5,000 row.

### 6.5 Cost against volume (Plan basis, base V2 configuration, sea freight)

Fitted through the 1,000 and 5,000 points: cost falls to 88% with each doubling of quantity.

| Units | Ex-works | Freight + fixed fees | Landed, Low | Landed, Mid | Landed, High |
|---|---|---|---|---|---|
| 1,000 | 53.1 | 4.55 | 63.7 | 78.1 | 89.7 |
| 2,000 | 46.7 | 3.04 | 55.1 | 67.9 | 78.2 |
| 3,000 | 43.4 | 2.40 | 50.8 | 62.7 | 72.3 |
| 5,000 | 39.4 | 1.78 | 45.8 | 56.8 | 65.5 |
| 10,000 | 34.7 | 1.19 | 40.0 | 49.7 | 57.5 |
| 20,000 | 30.5 | 0.79 | 35.0 | 43.7 | 50.6 |

The 10,000 and 20,000 rows are extrapolations [LOW]. This table is computed from the Plan ex-works cost with nominal freight, so its 1,000 and 5,000 rows differ from section 6.4 by about $0.20 to $0.30.

### 6.6 What moves landed cost most (base: 5,000 units, Mid tariff, Plan = $56.8)

| Driver | Low case | High case | Swing |
|---|---|---|---|
| Order volume, 20,000 vs 2,000 units | 43.7 | 67.9 | **24.3** |
| Tariff, 10% vs 55% | 45.8 | 65.5 | **19.7** |
| Estimate error, P10 vs P90 of ex-works | 51.7 | 62.6 | 10.8 |
| Sea vs air freight | 56.8 | 67.2 | 10.4 |
| Lean configuration vs base (section 9) | 47.0 | 56.8 | 9.8 |
| CM margin, 8% vs 18% | 55.0 | 59.5 | 4.5 |

Only two of these are under the design team's control: the configuration and, through part count and minimum-order quantities, the volume the founder can afford to commit to.

### 6.7 The pilot runs in cash

| Run | Per unit | Total | Notes |
|---|---|---|---|
| 50 units, lean route (in-house printing, hand-made metal and cartridges, unpaid labor), Low to Mid tariff | **$95–105** | **about $5,000** | Plus about $1,500–3,000 of soft tools and set-up fees (rim mold, spinning mandrels, glass sample fee, PCB stencil, jigs) |
| 50 units, bureau-printed plastics, shop-made metal, paid helper (Plan) | **$213 / $235 / $252** (Low / Mid / High) | **$10,700–12,600** | Stress case $271 per unit at Mid |
| 25 units | 15–25% more per unit than the 50 line | $3,000–7,000 | Enough for testing, creators and a campaign video |
| 300 units, no tooling, US-built (Plan) | **$135 / $160 / $180** | **$40,600 / $48,000 / $54,000** | Plastics alone are about $9,600 of this |
| 300 units, CM-built from production tools | Ex-works about $70; landed by sea **$84 / $103 / $118** | $25,000–35,000 plus the tooling (which is needed anyway) | About $57 per unit cheaper than the no-tooling route at Mid |

The last two rows are the reason for recommendation 10 in section 1: a no-tooling 300-unit batch costs about $17,000 more than building the same 300 from production tools, and its total ($41,000 to $54,000) is as much as the whole lean NRE budget.

---

## 7. NRE, tooling, compliance, cash and schedule

### 7.1 One-time budget

| Item | Lean | Nominal | High | Conf. |
|---|---|---|---|---|
| Injection molds: 4 tools for 6 parts, with corrections (section 3.1.2) | $13,500 | $22,000 | $40,000 | MED |
| Stainless tooling: collar, clamp ring, basket draw / trim, band pierce | $5,000 | $9,000 | $18,000 | LOW |
| Silicone compression tools: rim plus 4–5 gaskets | $2,500 | $4,500 | $8,000 | MED |
| Glass: bending ring, hole set-up, sample lots | $300 | $1,000 | $3,000 | LOW |
| Cartridge: frame mold or die, set-up | $1,000 | $3,000 | $6,000 | LOW |
| Fan: custom impeller tool, samples, validation (zero if a catalog blower is used) | $0 [auditor: inconsistent with the Lean configuration's one-cell custom fan; add about $3,500 if that lever is kept] | $3,500 | $8,000 | LOW |
| Packaging: pulp tool, cutting dies, print plates | $800 | $2,500 | $5,000 | MED |
| Test fixtures: programming and functional-test jig, flow check | $500 | $1,500 | $4,000 | MED |
| **Tooling subtotal** | **$23,600** | **$47,000** | **$92,000** | |
| Compliance testing (section 7.2) | $4,000 | $9,000 | $20,000 | LOW |
| Pre-production samples, golden samples, couriers, one factory visit | $1,500 | $3,500 | $8,000 | MED |
| IP and legal: provisional patent, trademark, company, terms | $1,500 | $4,500 | $12,000 | MED |
| Product-liability insurance, first year | $1,500 | $3,000 | $6,000 | LOW |
| Contingency (30% lean, 7.5% nominal, none on high) | $9,600 | $5,000 | $0 | |
| **Total NRE** | **about $42,000** | **about $72,000** | **about $138,000** | MED |

Not included: prototypes before the pilot ($1,500–3,000), the pilot itself (section 6.7), campaign video and photography (the model carries $12,000 as fixed campaign cost), advertising (modeled as a percentage of revenue), and the founder's time.

The lean column assumes shared-base insert tooling, a catalog fan, die-cut corrugated inserts, a Chinese test lab and a self-filed provisional. It is achievable, with less margin for mistakes.

### 7.2 Compliance and certification

| Item | Why | Cost | Conf. |
|---|---|---|---|
| FCC Part 15 Subpart B test and Supplier's Declaration of Conformity | Legally required in the US for any product with a microcontroller or switching converter | $1,000–2,500 at a Chinese lab; $2,500–5,000 at a US lab | MED |
| Battery-charger efficiency: federal DOE battery-charger standard (test and certification filing), and the California Energy Commission battery-charger listing where it still applies | A legal requirement for consumer products with a built-in charger; commonly missed | $800–2,000 | LOW |
| Cell documents: UN 38.3 test summary, IEC 62133-2 certificate, safety data sheet | Shipping, Amazon, 3PL intake | $0 from the cell maker ($800–2,000 if a custom pack needs its own UN 38.3) | MED |
| Food-contact tests: silicone to FDA 21 CFR 177.2600 (and LFGB if Europe is planned), metal release from stainless, glass | Retailer and marketplace files; liability | $800–2,500 for the set | MED |
| California Proposition 65 screen (lead, cadmium, phthalates, including the cable) | Decides whether a warning label is needed | $300–800 | MED |
| PFAS-free declarations; check of California's cookware chemical-disclosure law | State chemical rules for cookware | $0–300 | LOW |
| Safety evaluation against IEC / UL 60335-1 with part 2-31 (range hoods), or UL 507 (fans), by a recognized test lab | Not legally required for a low-voltage battery product; larger retailers and insurers ask for it. Recommended before 5,000 units | $5,000–12,000 for a report; $8,000–15,000+ for a listing mark, plus factory inspections | LOW |
| Packaging transit test | Glass in the mail; Amazon packaging program | $300–800 at a lab; do a home-made drop test first | MED |
| Europe, later: CE (EMC, RoHS), general product-safety "responsible person", Battery Regulation, food-contact framework, waste registrations | EU / UK sales | $5,000–12,000 plus annual fees | LOW |

Launch in the US only. Each added region adds a compliance stack, tax registration and a returns problem.

### 7.3 Schedule and when the cash leaves

| Milestone | Weeks after design freeze | Cash out |
|---|---|---|
| Tooling orders (50% deposits), glass order, fan samples | 0 | About half of tooling |
| First shots (T1), corrections; cartridge and packaging samples | 5–8 | Tooling balances |
| Compliance testing on corrected parts; validation build of 100–300 units | 9–12 | Test fees; validation units |
| Production order (30% deposit) | 12 | 30% of the unit cost |
| Production, inspection, balance (70%) before shipment | 13–17 | 70% of the unit cost |
| Sea freight and customs entry (duty paid on arrival) | 17–23 | Freight and duty |
| 3PL intake and shipping to customers | 24–26 | Fulfillment |

[MED]. Roughly **six months from design freeze to customers**, with **85 to 90% of the cash spent before the first customer receives anything**. A Kickstarter delivery promise shorter than about nine months after the campaign ends is not credible.

### 7.4 Cash needed to deliver a campaign (Plan basis, Mid tariff, nominal NRE)

| Units | Production | Freight + duty | Fulfillment | NRE | **Total** | Per unit delivered |
|---|---|---|---|---|---|---|
| 1,000 | $53k | $25k | $14k | $72k | **$164k** | $164 |
| 2,000 | $93k | $42k | $27k | $72k | **$235k** | $117 |
| 3,000 | $130k | $58k | $40k | $72k | **$301k** | $100 |
| 5,000 | $197k | $87k | $68k | $72k | **$423k** | $85 |

Add about $12,000 of fixed campaign costs and 4% for replacements to reach the per-backer figures in section 8.5.

---

## 8. Pricing

All prices, floors, surpluses and break-even counts in this section are model outputs on the Plan cost basis (see the confidence note at the head of section 6). They move one-for-one with landed cost: every $1 of landed cost moves a Kickstarter floor by about $1.30 and an Amazon or direct MSRP floor by $1.40 to $2.00.

### 8.1 Rules of thumb

| Rule | Value | Conf. |
|---|---|---|
| Direct-to-consumer brand buying its traffic | Landed cost 25–33% of MSRP (a 3x to 4x multiple) | MED |
| Founder-run direct sales, mostly organic traffic | Landed cost up to 40% of MSRP (2.5x) | MED |
| Wholesale: the retailer keeps 40–50% of MSRP, a distributor a further 10–25% | Landed cost 20–25% of MSRP (4x to 5x) | MED |
| Amazon: 15% referral, about $8.50 fulfillment, 10–20% ads, 5% returns | Landed cost 25–30% of MSRP | MED |
| Large small-appliance brands selling mainly wholesale report gross margins in the high 40s percent | Their factory + freight + duty cost is about 25–30% of shelf price. That is the arithmetic behind "Ninja-like" pricing | MED |
| Kickstarter reward price against later MSRP | 20–35% below | MED |
| Kickstarter price against landed cost **at the campaign's own volume** | At least 2.0x if marketing is organic-led, 2.5x if ad-driven | MED |

Applied to the founder's target: a $79 MSRP supports a landed cost of **$20 to $26** at 3x to 4x, or $32 at an aggressive 2.5x. The V2 design lands at $46 to $66 at 5,000 units.

### 8.2 Contribution formulas used

- **Kickstarter:** `(P + 12) − [9.5% x (P + 12) + 0.20] − 1% x P − 4% x (L + 13.5) − m x P − 13.5 − L`, with `P` the pledge price, $12 shipping charged, $13.50 fulfillment cost, `L` landed cost and `m` marketing share (10% organic-led, 27% ad-driven).
- **Direct, free shipping:** `P − (2.9% x P + 0.30) − 6% x P − CAC − 13.5 − L`.
- **Amazon:** `P x (1 − 15% − 15% − 5%) − 8.30 − 2.00 − L`.
- **Wholesale:** `0.47 x P − 1.50 − L` (50% off MSRP, 3% allowances, freight to the retailer).

### 8.3 Contribution per unit at five landed-cost scenarios (USD, Plan basis)

**A. Lean configuration, 5,000 units, Low tariff: landed $38**

| Price | Kickstarter, organic-led | Kickstarter, ad-driven | Direct, CAC $15 | Direct, CAC $40 | Amazon | Wholesale |
|---|---|---|---|---|---|---|
| $49 | −4 | −12 | −22 | −47 | −16 | −16 |
| $69 | +12 | 0 | −4 | −29 | −3 | −7 |
| $79 | +20 | +6 | +5 | −20 | +3 | −2 |
| $89 | +28 | +13 | +14 | −11 | +10 | +2 |
| $99 | +36 | +19 | +23 | −2 | +16 | +7 |
| $109 | +44 | +25 | +32 | +7 | +23 | +12 |
| $129 | +60 | +38 | +51 | +26 | +36 | +21 |
| $149 | +76 | +50 | +69 | +44 | +49 | +31 |

**C. Lean configuration, 3,000 units, Mid tariff: landed $52** (a realistic first campaign)

| Price | Kickstarter, organic-led | Kickstarter, ad-driven | Direct, CAC $15 | Direct, CAC $40 | Amazon | Wholesale |
|---|---|---|---|---|---|---|
| $49 | −19 | −27 | −36 | −61 | −30 | −30 |
| $69 | −3 | −14 | −18 | −43 | −17 | −21 |
| $79 | +5 | −8 | −9 | −34 | −11 | −16 |
| $89 | +13 | −2 | 0 | −25 | −4 | −12 |
| $99 | +21 | +4 | +9 | −16 | +2 | −7 |
| $109 | +29 | +11 | +18 | −7 | +9 | −2 |
| $129 | +45 | +23 | +37 | +12 | +22 | +7 |
| $149 | +61 | +36 | +55 | +30 | +35 | +17 |

**D. Base V2 as briefed, 5,000 units, Mid tariff: landed $57**

| Price | Kickstarter, organic-led | Kickstarter, ad-driven | Direct, CAC $15 | Direct, CAC $40 | Amazon | Wholesale |
|---|---|---|---|---|---|---|
| $49 | −24 | −32 | −41 | −66 | −35 | −35 |
| $69 | −8 | −20 | −23 | −48 | −22 | −26 |
| $79 | 0 | −13 | −14 | −39 | −16 | −21 |
| $89 | +8 | −7 | −5 | −30 | −9 | −17 |
| $99 | +16 | −1 | +4 | −21 | −3 | −12 |
| $109 | +24 | +5 | +13 | −12 | +4 | −7 |
| $129 | +40 | +18 | +32 | +7 | +17 | +2 |
| $149 | +56 | +30 | +50 | +25 | +30 | +12 |

Scenarios B (base, 5,000 units, Low tariff, landed $46) and E (base, 3,000 units, Mid tariff, landed $63) sit about $11 better than D and $6 worse than D respectively in every cell.

### 8.4 Price floors: what each landed-cost scenario supports

"Kickstarter floor" is the price that leaves $20 per backer to repay fixed costs. "MSRP floor" is the price at which the channel keeps the stated contribution margin after its own costs.

| Scenario | Landed (Plan) | Kickstarter floor, organic-led | Kickstarter floor, ad-driven | MSRP floor, direct, CAC $15, 20% margin | MSRP floor, direct, CAC $40, 15% | MSRP floor, Amazon, 15% | MSRP floor, wholesale, 10% |
|---|---|---|---|---|---|---|---|
| Base V2, 5,000, Low | $46 | $89 | $114 | $105 | $131 | $112 | $128 |
| Base V2, 5,000, Mid | $57 | $104 | $132 | $120 | $145 | $134 | $158 |
| Base V2, 5,000, High | $66 | $115 | $146 | $133 | $157 | $152 | $181 |
| Base V2, 3,000, Mid | $63 | $111 | $142 | $129 | $153 | $146 | $174 |
| Base V2, 2,000, Mid | $68 | $118 | $150 | $136 | $160 | $156 | $188 |
| **Lean, 5,000, Low** | $38 | **$79** | $100 | $94 | $120 | $96 | $106 |
| **Lean, 5,000, Mid** | $47 | **$91** | $116 | $107 | $132 | $115 | $131 |
| Lean, 5,000, High | $54 | $100 | $128 | $117 | $142 | $129 | $151 |
| Lean, 3,000, Low | $42 | $84 | $107 | $100 | $126 | $105 | $118 |
| **Lean, 3,000, Mid** | $52 | **$97** | $124 | $114 | $139 | $124 | $144 |
| Lean, 2,000, Mid | $56 | $103 | $131 | $120 | $145 | $133 | $156 |
| Lite (corded), 5,000, Low | $33 | $73 | $92 | $87 | $114 | $87 | $93 |
| Lite (corded), 5,000, Mid | $41 | $83 | $106 | $98 | $125 | $103 | $115 |
| Lean, 20,000 a year, Low | $29 | $67 | $85 | $81 | $109 | **$78** | $82 |
| Lean, 20,000 a year, Mid | $36 | $77 | $97 | $91 | $118 | $93 | $102 |
| Lite, 20,000 a year, Low | $25 | $62 | $79 | $76 | $104 | $71 | $72 |

Reading:

- A **$79 Kickstarter price** clears the floor in one first-campaign row for a cordless product: Lean, 5,000 units, Low tariff. (The corded Lite also clears it at 5,000 units and Low tariffs.)
- A **$79 MSRP** clears a channel floor only at about 20,000 units a year with Low tariffs.
- **$99 on Kickstarter and $129 MSRP** clear the Lean rows at Mid tariffs for organic-led marketing, direct sales and Amazon. Wholesale needs about $131 to $144, so retail distribution waits for volume.

### 8.5 Campaign profit and loss

Surplus or deficit after all unit costs, fulfillment, replacements, NRE and $12,000 of fixed campaign costs. Each cell shows **organic-led / ad-driven**. Plan-basis costs at the campaign's own volume.

| Backers | Price | Base V2, Mid tariff, NRE $72k | Lean, Mid tariff, NRE $42k | Lean, Low tariff, NRE $42k | Base V2, Low tariff, NRE $72k |
|---|---|---|---|---|---|
| 2,000 | $79 | −106k / −133k | −52k / −79k | −30k / −57k | −80k / −107k |
| 2,000 | $89 | −90k / −121k | −36k / −67k | −14k / −44k | −64k / −94k |
| 2,000 | $99 | −75k / −108k | −20k / −54k | +2k / −32k | −48k / −82k |
| 2,000 | $109 | −59k / −96k | −5k / −42k | +18k / −19k | −32k / −69k |
| 2,000 | $129 | −27k / −71k | +27k / −17k | +49k / +6k | 0k / −44k |
| 3,000 | $79 | −101k / −141k | −38k / −78k | −7k / −47k | −64k / −104k |
| 3,000 | $89 | −77k / −123k | −14k / −59k | +17k / −28k | −40k / −85k |
| 3,000 | $99 | −53k / −104k | **+10k** / −40k | +41k / −9k | −16k / −67k |
| 3,000 | $109 | −30k / −85k | **+34k** / −22k | +65k / +9k | +8k / −48k |
| 3,000 | $129 | +18k / −48k | +82k / +16k | +113k / +47k | +55k / −10k |
| 5,000 | $79 | −82k / −149k | −1k / −68k | +47k / −21k | −25k / −92k |
| 5,000 | $89 | −42k / −118k | +39k / −37k | +86k / +11k | +15k / −61k |
| 5,000 | $99 | −2k / −86k | +79k / −6k | +126k / +42k | +55k / −30k |
| 5,000 | $109 | +37k / −55k | +118k / +26k | +166k / +73k | +94k / +2k |
| 5,000 | $129 | +117k / +7k | +198k / +88k | +245k / +136k | +174k / +64k |

All-in cost to deliver one unit to one backer, for comparison with what a pledge nets:

| Backers | Base V2, Mid, NRE $72k | Base V2, Low, NRE $72k | Lean, Mid, NRE $42k | Lean, Low, NRE $42k |
|---|---|---|---|---|
| 1,000 | $179 | $164 | $136 | $123 |
| 2,000 | $127 | $113 | $100 | $89 |
| 3,000 | $107 | $95 | $86 | $76 |
| 5,000 | $90 | $78 | $74 | $64 |

| Pledge price (plus $12 shipping) | Net after platform fees | Net, organic-led marketing | Net, ad-driven marketing |
|---|---|---|---|
| $49 | $54.5 | $49.6 | $41.3 |
| $69 | $72.4 | $65.5 | $53.8 |
| $79 | $81.4 | $73.5 | $60.0 |
| $89 | $90.3 | $81.4 | $66.3 |
| $99 | $99.3 | $89.4 | $72.5 |
| $109 | $108.2 | $97.3 | $78.8 |
| $129 | $126.1 | $113.2 | $91.3 |

The comparable campaigns drew 2,054 backers (Oilvent) and 3,153 (AirHood) at average pledges of $100 and $124 (R01, R02). At that scale, a $79 PanHalo loses between $7,000 (Lean, Low tariffs, 3,000 organic backers) and $141,000 (base design, Mid tariffs, 3,000 ad-driven backers); the Lean design at Mid tariffs loses $38,000 to $79,000. A possible reading of Oilvent's missing fulfillment is exactly this arithmetic: about $206,000 raised at $69 to $75 entry prices against a delivery bill that plausibly ran $100 or more per backer [LOW, inference].

### 8.6 Break-even backers

Number of backers at which contribution repays NRE plus $12,000 of fixed campaign costs. Unit cost falls with volume inside the calculation.

| Configuration / tariff / fixed costs | Marketing | $79 | $89 | $99 | $109 | $129 |
|---|---|---|---|---|---|---|
| Base V2 / Low / $84k | Organic-led | 6,150 | 4,500 | 3,500 | 2,825 | 2,025 |
| Base V2 / Mid / $84k | Organic-led | 10,400 | 7,000 | 5,100 | 3,950 | 2,625 |
| Base V2 / High / $84k | Organic-led | 16,750 | 10,475 | 7,200 | 5,300 | 3,325 |
| Base V2 / Mid / $84k | Ad-driven | 27,150 | 16,400 | 10,975 | 7,900 | 4,775 |
| **Lean / Low / $54k** | Organic-led | 3,275 | 2,475 | **1,975** | **1,625** | 1,175 |
| **Lean / Mid / $54k** | Organic-led | 5,075 | 3,575 | **2,700** | **2,125** | 1,475 |
| Lean / High / $54k | Organic-led | 7,525 | 4,975 | 3,575 | 2,725 | 1,800 |
| Lean / Low / $54k | Ad-driven | 6,375 | 4,500 | 3,400 | 2,700 | 1,875 |
| Lean / Mid / $54k | Ad-driven | 11,825 | 7,575 | 5,300 | 3,975 | 2,550 |

Break-even inside the range the category has actually reached (2,000 to 3,200 backers) requires the Lean configuration, lean NRE, organic-led marketing and a price of **$99 to $109**. Nothing at $79 qualifies.

### 8.7 Recommended price architecture

| Element | Recommendation | Why |
|---|---|---|
| MSRP | **$129** (Lean configuration). $149 if the base architecture is kept | Clears the direct and Amazon floors at Mid tariffs; sits below Oilvent's $138 list price and at 60–65% of an AirHood |
| Kickstarter tiers | **$89** super early bird (first 300 units or 48 hours), **$99** early bird, **$109** Kickstarter price; 2-pack $189 | The $89 tier buys launch-day momentum at a known, capped cost of about $10 per unit against $99 |
| Shipping | Charged separately, $12 to the lower 48 states | Fulfillment costs $13.50; hiding it in the price breaks every row above |
| Filters | One cartridge installed; 3-pack add-on $19 in the campaign, **$24.99** at retail | Lifts the average pledge toward the $100 to $124 the comparables reached; keeps the box cost down |
| Regions | US only for the first campaign | One compliance stack, one tax regime |
| Never publish | $39 / $49 / $59 / $69 tiers | Below cost |
| Before announcing any price | Three real quotes per commodity and a confirmed tariff rate | Every table here is conditional on them |

---

## 9. Cost-down levers, ranked, and what not to cut

### 9.1 Levers

Savings at 5,000 units, Plan basis. "Landed" is the saving at Low / Mid / High tariffs.

| Rank | Lever | BOM saving | Ex-works saving | Landed saving | Tooling effect | Risk | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Sea freight, never air, for production | | | $10 | | Schedule | Always |
| 2 | Classify as a recirculating hood; get a binding ruling; keep a US-assembly option | | | About $4–5 against a glass-lid (7013.49, 12.5% base) classification; US assembly about neutral at Mid [corrected by auditor: the original "Up to $11 (Mid to Low)" credited classification with the tariff-scenario swing, but every scenario already assumes 8414.60.00; classification protects against a worse rate, it does not move Mid to Low] | | Outside your control | Start now |
| 3 | Commit to 5,000 rather than 2,000 units | | $7 | $9–13 | | Inventory and cash | Only with demand in hand |
| 4 | **One cartridge in the box; sell spares as a 3-pack** | $1.40 | $1.79 | $1.98 / 2.43 / 2.79 | | Low | **Do it** |
| 5 | **One bayonet collar with a silicone grommet in the glass hole; the basket hangs from the collar** (no separate clamp ring, no screws through the glass joint) | $1.20 | $1.53 | $1.70 / 2.08 / 2.39 | −$1,000–2,500 | Low to medium: seal and retention must be proven hot | **Do it** |
| 6 | **Four molded parts instead of six** (battery door becomes the twist cap; button is a molded flexure) | $0.70 | $0.89 | $0.99 / 1.21 / 1.40 | −$3,000–6,000 | Low | **Do it** |
| 7 | Hard-nosed electronics BOM (single-sided board, Chinese ICs, LEDs on the main board) | $0.65 | $0.83 | $0.92 / 1.13 / 1.30 | | Low | Do it (not counted in Lean) |
| 8 | **Fin-lip rim, about 200 g to 130 g** | $0.60 | $0.77 | $0.85 / 1.04 / 1.20 | | Low to medium: fit range and tear strength | **Do it**; also saves about 90 g |
| 9 | **Kraft E-flute box, one color plus a printed sleeve** | $0.60 | $0.77 | $0.85 / 1.04 / 1.20 | | Low: brand feel | **Do it** for the campaign; revisit for retail |
| 10 | Louvered strip or windows-plus-mesh instead of a perforated drawn wall | $0.55 | $0.70 | $0.78 / 0.95 / 1.10 | −$2,000–5,000 | Low | Do it (not counted in Lean) |
| 11 | **Fan motor wound for one-cell voltage; delete the 12 V boost stage** | $0.50 | $0.64 | $0.71 / 0.87 / 1.00 | | Medium: needs the custom fan; speed sags at low battery | **Do it** with the custom fan |
| 12 | Nest the puck inside the dome for shipping (box 9.5 cm tall) | $0 | $0 | $0.45 by sea; $3–4 by air; $1–3 per order on volume-billed carriers; 27% less storage | | Low | Do it |
| 13 | Corded-only "Lite" (no cell, charger, door) | $3.30 | $4.22 | $4.66 / 5.73 / 6.58 | −$1,500; no battery compliance | **High:** a cable beside a burner; loses "it just works" | Not for launch |
| 14 | US final assembly from imported parts | | | About −$4–5 duty, +$4–7 labor at Mid | | Medium: operations | Hold as the answer to High tariffs |
| 15 | Certified tier-2 cell instead of tier-1 | $1.00 | $1.28 | $1.41 / 1.74 / 1.99 | | Medium | Already assumed. Do not go lower |
| 16 | 3.2 mm glass | $0 | $0 | $0.10 | | Medium: tempering quality | A weight lever, not a cost lever |
| 17 | Plastic dome (PMP or PPSU) | **+$1–4** | | | **+$15,000–25,000** | High | Not a cost-down |

The six levers in bold are the **Lean configuration**: $5.00 of BOM.

### 9.2 Configurations compared (Plan basis)

| Configuration | Ex-works, 5,000 | Landed Low / Mid / High | Supported MSRP (direct + Amazon, Mid) | Supported Kickstarter price (organic-led, Mid) |
|---|---|---|---|---|
| Base V2 as briefed | $39.4 | $45.8 / $56.8 / $65.5 | $120–134 | $104 |
| **V2-Lean** | **$32.2** (Target about $29) | **$37.8 / $47.0 / $54.3** | **$107–115** | **$91** |
| V2-Lite, corded | $27.8 | $33.0 / $41.0 / $47.4 | $98–103 | $83 |
| V2-Lean at 20,000 a year | $24.9 | $28.8 / $36.1 / $41.9 | $91–93 | $77 |
| V2-Lite at 20,000 a year | $21.5 | $25.0 / $31.5 / $36.6 | $84–85 | $71 |

Ex-works budget to give the design team: **$32 Plan, $29 Target, at 5,000 units.**

### 9.3 What not to cut

| Item | "Saving" | Why it stays |
|---|---|---|
| Conformal coating on the PCBA | $0.20 | Grease vapor and condensate reach the board. Field failures cost $60 each |
| Ball or fluid bearings in the fan | $0.40–0.90 | Sleeve bearings dry out in hot air. A dead fan turns the product into a smoke trap |
| PPS / PA66-GF housings (against ABS or PC) | $0.50–0.80 | Melted and deformed housings are this category's signature failure (R02) |
| Carbon mass and real particulate media | $0.30–0.60 | It is the product. Thin carbon is why competitors get "does nothing" reviews |
| Tempered glass with fragmentation, thermal-shock and heat-soak tests | $0.15–0.30 | Safety and liability |
| 304 stainless (against 201 or 430) | $0.30–0.50 | Rust spots after a month of dishwashing |
| Cell quality, protection IC, NTC, thermal cut-off | $0.20–1.00 | A lithium cell above a stove |
| Compliance testing | $4,000–9,000 | One marketplace delisting costs more |
| Protective packaging and a drop test | $0.30–0.50 | 5% breakage costs $3 per unit shipped |
| Final functional test of every unit | $0.25 | A leaking gasket or weak fan is invisible without it |

---

## 10. Verdict on $79, and on the $49 and $69 tiers

### 10.1 How much landed cost each price can carry

Maximum landed cost at which the channel still meets its minimum (derived from the formulas in 8.2):

| Price | Kickstarter, organic-led, $20 per backer | Kickstarter, ad-driven, $20 per backer | Direct, CAC $15, 20% margin | Amazon, 15% margin | Wholesale, 10% margin |
|---|---|---|---|---|---|
| $49 | $15 | $7 | $6 | $14 | $17 |
| $69 | $30 | $19 | $20 | $24 | $24 |
| **$79** | **$38** | **$25** | **$27** | **$29** | **$28** |
| $89 | $46 | $31 | $34 | $34 | $31 |
| $99 | $53 | $37 | $42 | $39 | $35 |
| $109 | $61 | $43 | $49 | $44 | $39 |
| $129 | $76 | $55 | $63 | $54 | $46 |
| $149 | $91 | $67 | $77 | $64 | $54 |

Against that, PanHalo V2 lands at:

| Configuration | 3,000 units | 5,000 units | 20,000 a year |
|---|---|---|---|
| Base V2, Low / Mid / High tariff | $51 / $63 / $72 | $46 / $57 / $66 | $35 / $44 / $51 |
| Lean, Low / Mid / High | $42 / $52 / $60 | $38 / $47 / $54 | $29 / $36 / $42 |

### 10.2 Price by price

| Price | Verdict | Reason |
|---|---|---|
| **$49** | **Delete.** | Carries at most $6 to $17 of landed cost. No version of this product, at any volume modeled, lands under $25 |
| **$69** | **Delete.** | Carries $19 to $30. At or below delivered cost at any first-campaign volume. As a loss-leader each unit gives up $30 of price against the $99 tier |
| **$79 as MSRP** | **Not sustainable for V2.** | Carries $25 to $29 through direct, Amazon or wholesale. V2 lands at $38 to $66 at 5,000 units: landed cost would be 48% to 83% of the price. It works only for Lean or Lite at about 20,000 units a year with tariffs at or under about 10% |
| **$79 as the Kickstarter price** | **Do not plan on it.** | Carries $38 organic-led, $25 ad-driven. Only Lean at 5,000 units with Low tariffs reaches $38, and then break-even needs about 3,300 organic backers. With Mid tariffs the campaign loses $38,000 to $79,000 at 2,000 to 3,000 backers (Lean) or $101,000 to $141,000 (base design) |
| **$89** (the founder's "+$10") | **Limited early-bird tier only.** | Carries $46. Lean at 5,000 units and Mid tariffs lands at $47. Break-even 3,575 backers (Lean, Mid), 2,475 (Lean, Low) |
| **$99** | **Core Kickstarter price for the Lean design.** | Carries $53. Covers Lean at 3,000 units and Mid tariffs. Break-even 2,700 backers (Mid), 1,975 (Low) |
| **$109** | **Kickstarter regular price; fallback core price if tariffs are High.** | Carries $61. Break-even 2,125 backers (Lean, Mid) |
| **$129** | **Recommended MSRP for the Lean design.** | Carries $54 to $63 on Amazon and direct. Wholesale needs volume first |
| **$149** | MSRP if the base architecture is kept as briefed | Carries $64 to $77 |

### 10.3 The founder's rule, applied

"I'd rather do quality engineering and raise the price $10 than the opposite." The cost model agrees with the direction and disagrees with the size. Holding the quality items in section 9.3, the required increase over $79 is **$20 to $30 at the Kickstarter price and about $50 at MSRP**. The market evidence says that is acceptable: about 2,000 people paid an average of $100 for Oilvent's promise and about 3,000 paid $124 for AirHood (R01, R02); a passive German filter lid sells at 69.90 EUR; AirHood retails at $160 to $200.

### 10.4 What $69 to $79 does buy: an observation for the concept panel

The cost splits cleanly at the glass. Using the same model at 5,000 units (Plan basis):

| Piece of the product | Ex-works | Landed, Low / Mid | Price it supports (Amazon and direct floors) |
|---|---|---|---|
| Passive filter lid: dome, rim, collar, basket, mesh, two cartridges, a plain vented cap, box | about $21 | $25 / $31 | $71–84 |
| Passive lid, Lean choices (one cartridge, single collar, light rim, kraft box) | about $15 | $19 / $23 | **$59–73** |
| Power module added to it: shells, fan, cell, PCBA, assembly | about $17 | $20 / $25 | Adds $55–70 of retail price |

[LOW; derived by removing module lines from the model, not separately quoted.]

So the founder's original $69 to $79 instinct is the right price for a **passive** sealed filter lid, the same product class as the 69.90 EUR Fritaclean, and the powered product is a **$129** product. A two-step line ("lid" and "lid with power module", sharing every tool on the glass side) is one way to keep a sub-$80 entry price honest. It is not a recommendation: whether a sealed passive lid cooks acceptably without forced airflow is unproven and is the physics team's question.

---

## 11. Challenges to the provisional architecture (manufacturing and cost view)

| # | Issue | Evidence | Proposed change |
|---|---|---|---|
| 1 | **As briefed, the architecture cannot meet a $79 price.** | Landed $46–66 at 5,000 units; $79 carries $25–38 (section 10) | Adopt the Lean configuration as the baseline, set an ex-works budget of $32 Plan / $29 Target at 5,000 units, and re-price at $99 Kickstarter / $129 MSRP |
| 2 | **Glass hole of 104–110 mm in a 300 mm dome is past the usual one-third guideline for tempered glass.** | One-third of 300 mm is 100 mm (section 3.5.1) [MED] | Design for a 100 mm hole (or a 310–320 mm dome), or get written sign-off from the glass factory before the CAD is frozen around a larger hole. Specify a polished hole edge, fragmentation and thermal-shock tests, and heat-soak |
| 3 | **Collar + clamp ring + screws through a glass joint is three parts and a tolerance problem.** | Bent tempered glass varies by ±0.5–1 mm at the hole and can be wavy by up to 1 mm [LOW] | One stainless bayonet collar seated in a molded silicone grommet that lines the hole; the basket twist-locks to the collar from below and becomes the clamp. Saves about $1.20 of BOM and a tool |
| 4 | **A perforated band in a deep-drawn wall is the most expensive way to let fumes in.** | Side-wall piercing needs a laser pass or a cam die (section 3.3.4) | Lanced-louver strip (which also baffles grease) or open windows with the mesh as the screen. Decide at concept stage |
| 5 | **Basket draw ratio is at the limit.** | 178 mm blank to a 92 mm cup is 1.93 (section 3.3.1) [HIGH arithmetic, MED limit] | Trim the flange to about 120 mm, or reduce depth, or accept a redraw |
| 6 | **Six molded parts, with intake and exhaust slots that could need side actions.** | Each slide adds $600–1,500 and flash risk | Four parts; form both "shadow gaps" between parts at their parting faces; bayonet features on the metal collar |
| 7 | **A custom backward-curved wheel on day one adds a tool, a minimum order and schedule risk for no piece-price saving.** | Section 3.7 | Design the fan bay for a catalog 75 x 30 mm blower first; qualify the custom wheel (and the one-cell winding) as a running change after the first 300–1,000 units |
| 8 | **The weight problem is the glass and the rim, not the module.** | 739 g + 218 g of a 1.50 kg product (section 2.2) | 3.2 mm glass if the factory will certify it, and a fin-lip rim: about 1.27 kg total. Do not chase grams in the puck at the expense of bearings or resin |
| 9 | **Two cartridges in the box, at an $8–10 retail price each.** | A spare costs $2.40 landed at Mid tariffs; the 3-pack only earns $4.40 at $19.99 (section 3.6.4) | Ship one installed; sell a 3-pack at $24.99; give campaign backers a spare only as a bonus if margin allows |
| 10 | **Battery choice has compliance cost built in.** | Custom pack needs its own UN 38.3; EU removability rule from 2027; charger-efficiency certification | Bare certified cell behind a tool-free door, protection on the main board, budget the charger-efficiency test |
| 11 | **Dishwasher-safe dome assembly needs sealed joints.** | Crevices between rim and glass and between collar and glass trap water and grease | Bond or fully seal the rim; make the collar removable without tools so both it and the glass edge can be washed; 304 only |
| 12 | **The box is billed by volume.** | 0.50 cu ft, 7 lb billing weight on UPS / FedEx against 4.3 lb actual | Nest the puck in the dome for shipping (9.5 cm box) |
| 13 | **The planned 200–300 unit pre-campaign batch is poor value.** | $135–180 per unit without tooling; about $17,000 more than building the same 300 from production tools (section 6.7) | 25–50 hand-built pilots, then the campaign, then tooling, then 300–500 validation units from the real tools |
| 14 | **Tariff exposure is larger than any design decision.** | $20 per unit between Low and High at 5,000 units | Classify as a hood (8414.60.00), request a binding ruling, design the puck as a separately shippable tested sub-assembly so final assembly can move to the US if tariffs are High |

What the architecture gets right for manufacturing: a single hole in the glass (cheap tooling, one sealing joint), stainless and glass on the hot and wet side (commodity processes, dishwasher-proof), all electronics in one wipe-clean puck (one test station, one sub-assembly that can be built anywhere), and the fan on the clean side (no washable impeller, cheaper bearings survive).

---

## 12. Recommendations

### 12.1 Now: the next prototypes (what to buy and build)

Per-prototype parts cost is about **$150 to $300** [LOW].

| Part | Route now | Where | Cost each | Conf. |
|---|---|---|---|---|
| Dome for hot tests | (a) Flat tempered disc, 300 mm x 4–5 mm, polished 100 mm center hole, on a 45–50 mm stainless or silicone riser ring; or (b) a stainless or aluminum lid or wok cover with a hole-sawn center (opaque, for thermal and filter tests) | (a) US custom-cut tempered-glass shops; (b) Amazon or restaurant supply | (a) $50–120; (b) $15–25 | LOW |
| Dome for smoke visualization | Thermoform 3 mm polycarbonate over a turned MDF or printed buck; keep it under about 110 °C | Plastics supplier; school shop vacuum former | $10–20 of sheet | MED |
| Production-intent dome | Order 20–50 sample lids from two or three lid factories: 300 mm, 4 mm tempered, polished 100 mm hole, no vent or knob hole, their standard high dome if it gives at least 50 mm rise. **Order this first: 25–45 days** | RFQ on a sourcing marketplace | $6–15 each + $150–400 fee + $350–500 freight | LOW |
| Rim | Harvest from a 12 to 12.5 inch silicone-rim universal lid (buy the donor lids first and match the sample-glass diameter to them), or cast platinum silicone in a printed mold | Amazon; casting-silicone supplier | $13–20 per donor lid | MED |
| Collar | Laser-cut 304 rings with a printed PPS-CF or PAHT-CF sleeve; or CNC-turned 304 | Online laser-cutting service; own printer | $8–20 | LOW |
| Basket | A 100 mm stainless prep cup or sauce cup with windows cut in the wall; or a laser-cut tray with a strip of stock perforated 304, tab-locked | Amazon or restaurant supply; McMaster-Carr | $3–15 | MED |
| Mesh | Stainless scouring pad or woven 304 cloth | Amazon; McMaster-Carr | $1–5 | MED |
| Cartridge | Printed frame, cut-to-size pleated media, bulk coconut carbon pellets | Amazon; filter-media suppliers | $4–10 | LOW |
| Puck shells | Own FDM in PAHT-CF or PET-CF; MJF for look-alike units | Own printer; print bureau | $10–20 of filament per set; $30–60 per MJF set | LOW |
| Fan | A generic 75 x 30 mm 12 V dual-ball blower, plus one distributor blower with a published curve as the measuring reference | Amazon; DigiKey or Mouser | $8–13; $12–22 | MED |
| Electronics | Off-the-shelf USB-C charger and boost modules with an MCU development board first; then a prototype-assembled board | Amazon and distributors; prototype PCB assembler | $10–20; then $6–14 per board at 50 | MED |
| Cell | Tier-1 18650 from a specialist battery retailer, in a proper holder | Specialist battery retailers | $4.50–7.50 | MED |
| Gaskets | Food-grade silicone sheet (1.5 mm) cut by hand or laser; silicone O-rings | McMaster-Carr | $2–8 | MED |

### 12.2 This month: five RFQ packages

Three quotes each. Ask every supplier for prices at 1,000 / 3,000 / 5,000, tooling cost and ownership, minimum order, sample cost and lead time.

| # | To | Send | Ask specifically | Target at 3,000 |
|---|---|---|---|---|
| 1 | Tempered glass lid factories | Drawing: 300 ±1.5 mm, 4 mm (3.2 mm as an option), polished 100 mm hole, dome rise at least 50 mm, no other holes | Largest hole they will temper; fragmentation, thermal-shock and heat-soak testing; whether they can mold and fit a silicone rim | $2.50–3.50 glass; $4.50–6.00 with rim |
| 2 | Injection molders / rapid-tooling shops | STEP files of the 4–6 parts, resin and texture call-outs | Shared-base inserts against dedicated tools; hardened inserts for PPS; T1 date | $13,500–22,000 tooling; $3.50–4.50 per set |
| 3 | Stainless stamping houses | Drawings of collar and basket in 304 | Louvered strip against laser slots; passivation; brushed or electropolished collar | $3.50–5.00 for the metal set |
| 4 | Filter manufacturers | Cartridge envelope, target media class, 30 g carbon, 80 °C continuous with 100 °C excursions, PFAS-free, polyurethane potting | Media options with pressure-drop data at 5 L/s; minimum order | $1.20–1.80 each |
| 5 | Fan manufacturers | Operating point from the airflow workstream, envelope, bearing and noise requirements, 12 V and one-cell variants | Catalog blower samples now; custom-impeller tooling and price later | $2.50–4.00 |

Also request: a freight-forwarder quote (sea and air, door to door), a customs-broker opinion on classification, and one 3PL price sheet.

### 12.3 Pilot: 25 to 50 units

- Lean route, about $95 to $105 per unit plus $1,500 to $3,000 of soft tooling and fees: in-house printed internals, MJF for the two visible shells, factory sample glass, donor or soft-tooled rims, shop-made stainless, hand-built cartridges, prototype-assembled boards.
- Build a go / no-go test jig (flow against a calibrated orifice, current draw, both NTCs) before unit 1. It pays for itself in rework avoided.
- Log time per operation. Those numbers replace section 3.9.1 and are what a contract manufacturer will be judged against.
- Use the pilot units for performance testing, three to five creators, the campaign video and the FCC pre-scan.

### 12.4 Before the campaign

- Do not publish a price until quotes are in. Then re-run the model.
- Gate: landed Plan cost at 3,000 units at or under about $52; fixed costs at or under about $54,000 (or bridge funding identified); price set so break-even is at or under about 2,700 backers.
- Keep marketing organic-led. At 27% of revenue in ads and Mid tariffs, no price below $129 breaks even inside the category's proven backer range.
- File the provisional patent and the classification-ruling request before showing V2 publicly.

### 12.5 Production

- **Tooling:** four P20 / 718H tools (two of them family tools), shared-base inserts where the molder offers them, hardened inserts only for a PPS deck and the light pipe. Glass, stainless, silicone, cartridge and fan tools from their own specialist suppliers, not marked up through the CM.
- **Contract manufacturer:** a small-appliance assembler in Guangdong that will accept 1,000 to 3,000 units, buys the commodity parts, and assembles from your nominated suppliers for the custom ones. Expect 10 to 15% margin on what it buys.
- **Validation build:** 300 to 500 units from production tools, air-freight 100 to 200 of them for certification, early backers and reviewers, sea-freight the rest.
- **Quality:** signed golden samples, AQL 2.5 / 4.0, 100% functional test logged by serial number, third-party pre-shipment inspection, drop-tested packaging.
- **Logistics:** sea freight on FOB terms with your own forwarder; customs entry under 8414.60.00 with the tooling assist declared; a 3PL that accepts lithium-battery products.

---

## 13. VERIFY-NEXT

Prioritized. Items 1 to 6 can change the verdict; 7 to 12 change the budget; the rest tighten compliance and benchmarks.

| # | What to confirm | Exact search or source | Why it matters |
|---|---|---|---|
| 1 | Current total US duty on a Chinese-origin product under HTS 8414.60.00 | hts.usitc.gov, search "8414.60.00" (general rate and Chapter 99 footnotes: 9903.88.03 = Section 301 List 3; 9903.88.15 = List 4A). Then: "tariffs on Chinese imports current rate November 2026", "Learning Resources v. Trump IEEPA tariffs Supreme Court ruling replacement", "Section 122 tariff expiration 2026", "Section 301 China new action 2026" | Largest single cost swing: $20 per unit at 5,000 units |
| 2 | Whether 8414.60, 8414.51 or 7323.93 is on the Section 232 steel / aluminum derivative list | "Section 232 steel derivative products list HTS 2026" | Possible 50% on metal content |
| 3 | Classification precedent | rulings.cbp.gov, search "portable range hood", "recirculating hood battery", "lid with fan" | Confirms the free base rate and the hood heading |
| 4 | Glass-lid factory price, minimum order and largest temperable hole | Sourcing marketplaces: "tempered glass lid 30cm silicone rim OEM center hole", "C type high dome glass lid 30 cm". Standard: "ASTM C1048 hole diameter one third narrow dimension" | Dome cost, hole size, rim-included supply |
| 5 | Injection-tooling quotes on the real CAD | Upload STEP to three online molders; "MUD insert mold cost China 2026" | Replaces the largest NRE estimate |
| 6 | Custom-cartridge price and minimum order | "custom pleated HEPA activated carbon filter cartridge OEM round MOQ" | Consumable pricing and box cost |
| 7 | Fan prices | DigiKey / Mouser: DC blowers, 75 x 75 x 30 mm, 12 V, quantities 1 / 100 / 1,000; verify "Delta BFB0712", "Sunon MF75" family part numbers. Factory: "7530 blower dual ball PWM FG factory price" | Catalog against custom decision |
| 8 | MJF pricing on actual part files, and vapor smoothing | Instant-quote pages of two Chinese and two US bureaus | Pilot budget |
| 9 | PCBA price for the real BOM and how duty is charged on delivered-duty-paid parcels | Prototype-assembler quote page; "PCB assembly shipping to USA tariff 2026" | Pilot budget |
| 10 | Cell prices and temperature limits | "Samsung INR18650-35E price 1000", "EVE INR18650-33V price", "Molicel M35A datasheet charge temperature" | Cell line; thermal design limits |
| 11 | Freight rates | "Freightos Baltic Index China US West Coast 40 ft" (current); less-than-container quote Shenzhen to US door; air rate per kg Hong Kong to US | Freight lines |
| 12 | Fulfillment and postage | USPS Ground Advantage commercial and cubic price charts (0.5 cu ft, 4–5 lb, zones 1–8); Amazon FBA fee table (large standard-size, 6–7 lb billing weight) and Kitchen referral fee; price pages of three 3PLs | The $13.50 per-order assumption |
| 13 | Kickstarter fees and pledge-manager fees | Kickstarter fees page; pledge-manager pricing pages | Confirms the 9.5% + $0.20 + 1% model |
| 14 | Federal charger-efficiency standard and whether California's battery-charger listing still applies on top of it | "DOE battery charger energy conservation standard certification CCMS", "CEC Title 20 battery charger system federal preemption" | A commonly missed legal requirement |
| 15 | Air-transport rule on state of charge for cells contained in equipment | "IATA lithium battery guidance 2026 PI 967 state of charge 30%"; "USPS Publication 52 lithium-ion contained in equipment" | Shipping set-up |
| 16 | EU battery removability date and scope | "Regulation (EU) 2023/1542 Article 11 removability 18 February 2027" | Battery-door decision |
| 17 | Safety-standard expectations | "UL 60335-2-31 range hood battery operated", "UL 507 battery operated fan", Amazon compliance requirements for range hoods and lithium-battery products | Whether a safety report is needed at launch |
| 18 | Food-contact and chemical rules | "21 CFR 177.2600", "LFGB silicone volatile 0.5%", "California AB 1200 cookware disclosure", "Minnesota PFAS cookware ban scope" | Material specifications and labels |
| 19 | Section 301 status for cells (8507.60), glass lids (7013.49) and stainless kitchenware (7323.93) | hts.usitc.gov | US-assembly scenario |
| 20 | Stainless and silicone part quotes | Laser-cutting service instant quotes for the collar and tray in 304; "silicone compression molding quote ring 320 mm food grade" | Pilot and tooling lines |
| 21 | Material limits | HP PA12 datasheet (HDT); filament datasheets for PAHT-CF, PET-CF, PPS-CF; current PPS-GF40 and PA66-GF30 prices | Bridge-process heat limits |
| 22 | Marketing benchmarks | "crowdfunding reservation funnel benchmark cost per lead 2026", "Meta CPM home and kitchen 2026" | The 10% and 27% marketing cases |
| 23 | Large-brand margin benchmark | Latest annual report of a listed small-appliance company (gross margin) | The 25–30% landed-cost rule |
| 24 | Oilvent campaign updates and comments | The Kickstarter updates and comments tabs listed in R01 section 14 | Tests the under-pricing hypothesis in section 8.5 |
| 25 | Weight of a 12.5 inch silicone-rim universal lid; whether any mass-market tempered lid or ring has a center hole of 100 mm or more (the halogen-oven precedent is doubtful) | Retail listings | Validates the mass budget and the large-hole precedent |
| 26 | Whether a catalog 75 x 30 mm blower delivers 5 L/s at 150 Pa, and at what power | Published P-Q curves for Delta BFB0712-class, Sunon and NMB 75 mm blowers; airflow workstream operating point | Fan bay size, catalog-vs-custom decision, battery runtime [added by auditor] |
| 27 | Whether the Section 122 surcharge lapsed (about late July 2026), was extended, re-rated (10% or 15%) or replaced | "Section 122 tariff expiration extension 2026", Federal Register | The basis of the Mid 35% scenario [added by auditor] |
| 28 | UPS / FedEx dimension-rounding rule for dimensional weight (round to nearest or round up) | Carrier rate guides, current year | 7 lb against 8 lb billing for the un-nested box [added by auditor] |
| 29 | US general rate of 8414.60.00 (Free) and its Section 301 list | hts.usitc.gov | Recalled, not verified; the whole duty stack rests on it [added by auditor] |
| 30 | Puck and cell-bay temperature over a pan in worst-case cooking, against the cell's 45 °C charge and 60 °C discharge limits | Thermal workstream test with a thermocouple on the cell | Cell choice (NMC against LiFePO4), insulation cost, warranty rate [added by auditor] |
| 31 | Cost and availability of UL 94 V-0 grades of PA66-GF30 / PBT-GF30 for the housings around the cell | Compounder quotes | Fire safety of a lithium cell above a stove at about $0.10–0.30 a unit [added by auditor] |

### What I am most and least sure of

| Most sure | Least sure |
|---|---|
| The cost structure: glass side about half, powered module about half; freight and duty multiply every BOM dollar by 1.3 to 1.8 | The tariff level on the day of import |
| Arithmetic: masses, draw ratio, billing weights, fee formulas | Piece prices for the custom fan, cartridge and stainless parts |
| Tooling orders of magnitude and the print-against-mold break-even | Small-lot glass pricing and the largest hole a factory will temper |
| Kickstarter fee structure and customs mechanics (FOB valuation, assists) | Postage, 3PL and marketing benchmarks |
| The direction of the verdict: $79 is too low for this architecture | Whether the right numbers are $99 / $129 or $109 / $149. Quotes decide that |

---

## Appendix A. Model definition

- **Line items:** 14 material lines per volume as (low, nominal, high); section 6.2.
- **Unit cost:** `(sum of materials x (1 + scrap) + labor) x (1 + CM margin) + inspection`. Scrap 8 / 5 / 3.5 / 2.5% nominal at 50 / 300 / 1,000 / 5,000. Labor $12 / $8 / $3.60 / $2.60. CM margin 0 / 0 / 15% / 12%. Inspection $0 / $0 / $0.50 / $0.18.
- **Monte Carlo:** triangular distribution on every line, on scrap, labor, margin, inspection, freight and broker fees; one common multiplier triangular(0.88, 1.00, 1.20) on materials; 60,000 draws; P10 / P50 / P90 reported.
- **Landed cost (1,000 and 5,000):** `ex-works + freight + fixed fees + (ex-works x 1.01 + assist) x (tariff + 0.3464% + 0.125%)`, assist = $40,000 / 10,000 units. Freight $4.00 / $1.60 and fixed fees $0.55 / $0.18 nominal.
- **Landed cost (50 and 300):** unit cost plus tariff on the share of materials imported directly from China (48% / 90%).
- **Volume curve:** power law through the 1,000 and 5,000 Plan points (exponent −0.185; cost x 0.88 per doubling).
- **Lean configuration:** base materials minus $5.00, labor $2.40, CM margin 10%. **Lite:** a further $3.30 off materials, labor $2.20.
- **Channels:** formulas in section 8.2. Fulfillment $13.50 per order; Kickstarter shipping charged $12; replacements 4% of units; marketing 10% (organic-led) or 27% (ad-driven) of pledge price.
- **Fixed costs:** NRE $42,000 / $72,000 / $138,000 plus $12,000 campaign fixed.
- **Scripts:** `/home/user/panhalo/analysis/cost/k12_costmodel.py`, `/home/user/panhalo/analysis/cost/k12_pricing_tables.py`.

## Appendix B. RFQ checklist (attach to every request)

1. Drawing or STEP with critical dimensions and tolerances marked; cosmetic surfaces identified.
2. Material and grade (for example "PA66-GF30 heat-stabilized, black, UL 94 HB or better"; "304 stainless, 2B, 0.6 mm"; "platinum-cure silicone, 55 Shore A, LFGB grade, post-cured").
3. Finish (texture code, brushed or electropolished, polish grade for clear parts).
4. Quantities to quote: 1,000 / 3,000 / 5,000, plus sample quantity.
5. Tooling: type, steel, number of cavities, expected life, ownership, lead time to first samples.
6. Tests and documents required (food contact, fragmentation, thermal shock, UN 38.3, RoHS, PFAS-free declaration).
7. Terms: FOB port, payment schedule, packing method, lead time after approval.
8. A stated target price. Suppliers quote closer to it than to nothing.


---

## Independent audit notes

Auditor: independent review, 23 Nov 2026. No web access was used. Every check below was re-derived by hand or from the auditor's own recollection. Nothing recalled is verified. I also re-ran `/home/user/panhalo/analysis/cost/k12_costmodel.py`, and it reproduces the tables in sections 6 and 9 exactly. Before this pass the file had no earlier auditor edits or audit section.

### A. Checks

| # | Claim | Verdict | Reasoning |
|---|---|---|---|
| 1 | Net glass area 0.0739 m², dome 739 g at 4 mm, 591 g at 3.2 mm | Agree | Spherical zone with R = 214 mm: cap heights 61.4 mm (a = 150) and 6.7 mm (a = 53), a 54.7 mm rise, area 2πR x 54.7 = 0.0736 m². At 2,500 kg/m³ that is 0.739 / 0.591 kg. The alternative-dome masses (628, 659, 266, 238, 154 g) also check |
| 2 | Mass budget 1.50 / 1.27 kg; glass and rim are about two-thirds | Agree | 739 + 218 + 190 + 55 + 300 = 1,502 g; (739 + 218) / 1,502 = 64% |
| 3 | Molding piece-price formula and the six-part set ($3.57 / $2.82 should-cost; $4.60 / $3.40 nominal) | Agree | Every row re-computed within $0.02 (for example, the fan deck at 1,000 is (0.425 + 0.293 + 0.15 + 0.05) x 1.25 = $1.15). The resin-comparison table also checks |
| 4 | Print-against-tool break-even (437 to 1,862 sets) | Agree, nit | The arithmetic is exact. The "high" column uses $38k while 3.1.2 says $40k, which makes little difference |
| 5 | Basket blank 178 mm, draw ratio 1.93, blank 118 g, strip 150 g | Agree | sqrt(130² + 4 x 92 x 40) = 177.8 mm. An LDR of about 2.0 for 304 matches my recollection (MED) |
| 6 | "48 slots of 2 x 12 mm give the same area" as 660 holes of 2 mm | **Corrected** | 660 x π x 1² = 2,073 mm², while 48 x 24 = 1,152 mm² (56%). Matching the area takes about 86 slots, or 48 slots of 2 x 22 mm. The pierce-count argument still holds |
| 7 | Line-item sums (152.0 / 99.1 / 36.4 / 28.15), the 6.3 build-up to Target 176.2 / 112.1 / 48.0 / 35.4, and the $84 lean-50 sum | Agree | Summed by hand and confirmed by the script. The group shares in 2.3 also check |
| 8 | Plan is about 11% above Target; P10 is about equal to Target | Agree, but note it | A hand estimate (mean of the skewed triangles plus a common-mode mean of 1.027) gives a 5,000-unit Plan of about $39, which matches. The result follows from the author's choice of ranges: "Target" is in effect a P10, so it should not be presented as the expected outcome of competent sourcing |
| 9 | Landed-cost formula and 6.4 table (for example, 5,000 / Mid Target = 35.4 + 1.78 + 39.75 x 0.3547 = $51.3) | Agree | The pilot rows (48% / 90% of materials tariffed) also check |
| 10 | Volume curve 0.88 per doubling (exponent −0.185), and the 6.5 table | Agree | (39.4 / 53.1)^(1 / log2 5) = 0.879 |
| 11 | "$1 of BOM becomes $1.15 ex-works ... $1.27 / $1.56 / $1.79 landed" | **Corrected (basis)** | This is right on the Target basis (1.025 x 1.12 = 1.148). But section 9 and every pricing table use the Plan basis, where the factor is 1.28 ex-works and 1.41 / 1.74 / 1.99 landed. Both bases are now stated in section 1 |
| 12 | "$49 is below landed cost in every scenario modeled" | **Corrected** | It is false: the base design at 5,000 / Low lands at $46, and Lean at $38. The verdict to delete $49 still stands, because $49 carries at most $6 to $17 of landed cost once fees and fulfillment are paid (10.1, which I re-derived) |
| 13 | "Tariffs are the largest single swing" | **Corrected (wording)** | 6.6 shows volume swinging $24.3 against $19.7 for tariffs. Tariffs are the largest uncontrollable driver |
| 14 | Tariff scenario Low = 10% for China origin | **Doubtful; corrected in 4.4** | 8414.60 is on List 3 at 25% (recalled). The List 4A alternative is about 12% before any surcharge and is a weak fit. Non-China origin needs 5k to 10k minimums. So Low is a policy-change scenario, not something a first China-made run can reach. Every "Low" row in 8.3 to 8.6, and the "10 to 20%" odds that a $79 campaign works, are therefore optimistic |
| 15 | Mid = 35% (301 plus a 10% surcharge); 2025 to 2026 tariff history | Agree on 2025; doubtful on 2026 | The 2025 steps (Feb 10%, Mar 20%, Apr 125% reciprocal giving about 170%, May truce giving 55%, Nov fentanyl cut to 10% giving 45%) match my recollection. On the Feb 2026 IEEPA ruling and the Section 122 surcharge, my recollection is weak and the rate may have been 15%. By statute it lapses after 150 days, so by November 2026 the 10% component is an assumption. The LOW tag is right; added as VERIFY-NEXT 27 |
| 16 | HTS 8414.60.00 general rate "Free"; 7013.49.10 at 12.5% | Cannot assess precisely | The 7013.49.10 rate matches my recollection. I cannot confirm 8414.60.00 = Free from memory. The MED tag is a little generous; added as VERIFY-NEXT 29 |
| 17 | Tooling assist: $40k over 10k units, +$0.42 / 1.42 / 2.22 duty | Agree, with a caveat | The rule is correct (molds are dutiable assists; US design work is exempt) and the arithmetic includes the 0.47% MPF and HMF. Caveat: apportioning over 10,000 units assumes that much anticipated production. Nominal dutiable tooling is about $45k, not $40k |
| 18 | Billing weights (14.2 L, 2.64 kg air chargeable, 6.2 lb, billed at 7 lb) and 4,280 units per 40-ft HC | Agree; one doubt | The arithmetic is exact. If the carrier rounds each dimension up to a whole inch, the box bills at 8 lb (VERIFY-NEXT 28). 5,000 un-nested units do not fit in one container, which is noted in 4.2 |
| 19 | Fan: 5 L/s x 150 Pa = 0.75 W air power; a 75 x 30 blower covers it | Arithmetic agrees; capability doubtful | From recollection, 75 mm blowers give roughly 3 to 5 L/s at 150 Pa at full speed. This is marginal, not a comfortable part-load point (VERIFY-NEXT 26) |
| 20 | Cell 9.4 to 12.6 Wh, under 20 Wh; PI 967 Section II; EU removability from 18 Feb 2027; Section 301 on non-EV Li-ion at 25% from 1 Jan 2026 | Agree (recalled) | 2.6 to 3.5 Ah x 3.6 V. The regulatory dates match my recollection but are not verified |
| 21 | Kickstarter math: fees 9.5% + $0.20 + 1%; the 8.3 contribution cells, 8.4 floors, 10.1 carrying capacity, 8.5 P&L, 8.6 break-even and 7.4 cash | Agree | I re-derived the closed form contribution = 0.795P − 3.38 − 1.04L (organic) and 0.625P − 3.38 − 1.04L (ad-driven). Floors at L = 46 / 57 / 38 give $89.6 / $104 / $79.1. Break-even for base / Mid / $79 is about 10,400 backers; per-backer costs of $107 / $127 / $86 / $100 check. The "Kickstarter fee [HIGH]" tag is over-confident for a recalled fee schedule; MED is better |
| 22 | Lean configuration = six design changes, $5.00 BOM, "about $7 ex-works" | **Corrected (two inconsistencies)** | (a) The script also cuts CM margin from 12% to 10% and labor by $0.20 for Lean. That is worth about $0.6 ex-works and is not a design change. (b) The one-cell fan lever needs the custom fan, which section 11 item 7 defers and the lean NRE does not fund. Fixed in section 1 and 7.1. The effect is small: about $0.7 to $1.0 landed, or $3.5k of NRE, and the verdict does not change |
| 23 | Lever 2 "classification: up to $11 (Mid to Low)" | **Corrected** | Every scenario already assumes 8414.60.00. The binding ruling protects against the 7013.49 glass-lid rate (about 12.5% of value, $4 to $5); it does not deliver the Low scenario |
| 24 | Glass hole limited to one-third of the diameter (ASTM C1048 and fabricator guides) | Doubtful on the source, agree on the action | The one-third rule is a common fabricator guideline for flat glass. I am not confident it is in C1048 itself, and it says little about a centered hole in a bent dome. The recommendation (get the glass factory's written sign-off) is the right one either way. The halogen-oven precedent is doubtful (see 3.5.1) |
| 25 | Silicone rim $1.70 to $3.10 at 5,000; LFGB volatiles at 0.5%; FDA 21 CFR 177.2600 | Agree | 218 g at $6 to $10 per kg is $1.3 to $2.2 plus post-cure, which is consistent. The regulatory references match my recollection |
| 26 | Cartridge build-up $0.82 to $2.05, nominal $1.40; 3-pack contribution table | Agree | Sums check, and the 3-pack rows check within $0.10 (for example, 19.99 − 6.70 − 8.00 − 0.90 = $4.39) |
| 27 | NRE $42k / $72k / $138k; tooling subtotal $23.6k / $47k / $92k | Agree | Sums check, including the contingency. The lean column carries the fan inconsistency in check 22 |
| 28 | 300-unit no-tooling batch costs about $17k more than tooled; $40.6k to $54k total | Agree | 300 x ($160 − $103) = $17.1k. Caveat: a CM building 300 units would still hit the glass, cartridge and fan minimum orders, so the tooled route's ~$70 ex-works is optimistic. The direction holds |

### B. Internal contradictions found

- Section 1 item 7 ($49 below landed cost) contradicted 10.1 and 10.2. Fixed.
- Section 1 item 3 (tariffs the largest swing) contradicted 6.6. Fixed.
- The Lean configuration used for pricing includes a one-cell custom fan that the report itself says to defer and that the lean NRE does not fund. Fixed with a caveat.
- The $1 to $1.15 rule (Target basis) and the section 9 levers (Plan basis, x1.28) were not labeled. Fixed.
- The Low tariff scenario was described as reachable through classification or List 4A, but neither gets a China-made product to 10%. Fixed in 4.4 and in lever 2.
- Minor: the break-even "high" tooling was $38k against $40k in 3.1.2. The storage high case of $1.90 is not reachable at the stated rates. Both are noted in place.

### C. Missing failure modes and points the author missed

- **Cell temperature.** Section 3.2.1 puts the puck at 70 to 90 °C. The cell is limited to about 45 °C when charging and 60 °C when discharging, and NMC cells age quickly above 45 °C. If the puck interior really reaches 70 °C, the cell bay needs insulation or active cooling from the clean-air stream, or LiFePO4. That is a cost and warranty driver the model does not carry (VERIFY-NEXT 30).
- **Flame rating.** The RFQ calls for "UL 94 HB or better". For housings around a lithium cell above a burner, specify V-0 grades. They cost +$1 to $2 per kg, only about $0.10 to $0.30 per unit (VERIFY-NEXT 31).
- **Steam and condensate.** These reach the PA66 housings and the PCBA. Hydrolysis-stabilized grades are mentioned only for PBT; PA66 also swells (0.3 to 0.6%), which affects the twist-lock fit. Seal the puck interface and test after a dishwasher and steam soak.
- **The Lite configuration** assumes the customer supplies a USB-C power adapter. If one is boxed, add about $1.5 to $2.5 and external-power-supply efficiency compliance.
- **Sales tax on rewards.** Pledge managers increasingly collect US sales tax, which is mostly a pass-through but needs registration and admin.
- **Plan versus Target.** Because the triangular ranges are skewed by the author's own choice, the 11% Plan premium encodes the author's pessimism and is not independent evidence. The first three quotes per commodity should replace the ranges, not just the nominals.

### D. Overall

The arithmetic is unusually clean: every table I re-computed matched, and the script reproduces them. The main weaknesses are interpretive:
- The Low tariff scenario is not reachable for a China-made first run.
- The Lean configuration borrows a deferred custom-fan saving and a margin cut.
- The Mid tariff rests on a 2026 surcharge whose status is unknown.

None of these overturns the headline verdict ($79 is too low; about $99 to $109 Kickstarter and $129 MSRP for Lean). They make the favorable "Low" rows less likely than presented. All doubtful items are now in VERIFY-NEXT, including the new items 26 to 31.
