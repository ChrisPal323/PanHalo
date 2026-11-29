# PanHalo V2: Design Specification, Revision D3

Document V2-SPEC-D3. Date: 23 November 2026. Author role: chief engineer, V2 programme. Status: **V2 specification for the prototype phase** (Gate 0, Rev A, Rev B, glass samples).

It replaces revision D2 of the same day (this file, edited in place). Draft D1 stays unchanged for the record in `docs/V2_design_spec_draft.md`. D3 applies all of the lead engineer's binding decisions (`docs/V2_lead_decisions.md`), including section 8 (the founder's second round: geometry) and section 9 (the rulings of 23 November: the flat mini-pleat cartridge, temperatures, cell limits, electronics, prototype route and tracked open items). Where any document differs from sections 8 and 9, sections 8 and 9 win. **Nothing in this document has been measured yet.** Every performance figure is an estimate until the tests in section 9 measure it.

**Lead section 10 came after this revision (binding).** Later on 23 November the lead added section 10 to the decision record, in answer to the final-geometry CFD. It overrides sections 8 and 9 where they differ:
- one seat plane for all four pans, so the lid sits about 133 mm above every pan rim;
- a stepped basket: a solid Ø148 drum, a solid flange from r 64 to 74, a perforated cone below it and a solid dish floor; food headroom 30 mm under the dish and 37 mm under the flange on every pan;
- a wider cartridge (frame Ø146, pleat field Ø138, about 0.108 m²) that seals on a ledge in the basket, with no down-gap;
- an air-wash nozzle: the cap ends in a lip at r 76 with a 2.0 mm exit set by 12 ribs (about 9 Pa more fan pressure at Medium);
- a one-drum puck with one 4 mm outlet seam well above the inlet;
- a mass target of 1,100 g and a hard limit of 1,120 g once the 10 in seal fin is extended.

Spec D4 and CAD V4 will carry section 10. Until they are released, the sizes, budgets and masses below stay at D3. The RFQs (0.1) and the tests (9.3, 9.4) already follow section 10 where it changes what you do this week. Issue 28 lists what is affected.

**Confidential.** Do not publish any V2 specific (this document, renders, dimensions, the design-review page) until a US provisional patent application is filed. A patent attorney must read the claims of US 12,185,869 B2 first (lead decisions §6; K11 §1 item 11).

**Basis.**
- The lead engineer's decisions, sections 1 to 9. Section 9 overrides sections 4 and 5 and both earlier spec revisions where they differ (lead 9.1).
- Draft D1 and what it rests on: the five shoot-out concepts (`docs/concepts/C1` to `C5`), the three judges' verdicts, the lead's notes 1 to 8.
- Research: R01, R02, K03, K04, K06, K08, K09, K10, K11, K12, K14, and the web-checked parts reports P01 to P04.
- The axisymmetric CFD (`analysis/cfd/README.md`, `results.md`): 11 reviewed cases on an older, provisional geometry (section 9.1), and the final-geometry runs that lead 8.8 asks for (`analysis/cfd/final/final_results.md`: Low, Medium, High, a leaky seat, a 260 °C pan, two fix variants and the room air above the lid, with an independent review). The final-geometry runs model the section-8 radial pack in the Ø145 basket; their dome-side flow applies to D3 (lead 9.2). They found that the air-wash short-circuits into the basket band (Issues 1 and 2).
- The reviewed 1-D model (`analysis/model/README.md`). Its data file already carries the lead 9.2 cartridge.
- CAD v3 (`cad/out_v3`, regenerated at 08:23 UTC on 23 November with the D3 cartridge and basket): masses and fit checks. The CAD is being rebuilt in parallel; values marked [CAD v3] are from that run.
- The D3 sizing script `analysis/spec_v2/v3_spec_sizing.py` (its results are in `v3_spec_results.json` next to it). Appendix B lists the method.
- Cost: `docs/BOM_and_cost.md` is the cost authority (lead 9.1). This document quotes it and does not carry its own roll-up.

**Tags.**
- *(est.)*: a calculation on representative or recalled inputs.
- [CFD]: from the reviewed CFD runs, which used the older provisional geometry (9.1).
- [CAD v3]: from the CAD run of 23 November, 08:23 UTC.
- [WEB Pxx] or [WEB Rxx]: a part or price seen on the web in that report (web-confirmed).
- [recalled]: from memory in a K-report, not checked on the web.
- [unverified]: a guess, or a price nobody has seen.
- **SAFETY**: a step with a lithium-cell, hot-surface, glass or fire risk.

The changes from D2 are in Appendix C. Errors, contradictions and open consequences found while writing D3 are in the last section, "Issues found in the spec".

---

## 0. Summary

### 0.1 What to do now, in order

1. **Keep V2 private.** Nothing about V2 goes public: no renders, no dimensions, not this document. Book the attorney's read of US 12,185,869 B2 and plan the provisional filing. K11: the US grace period for whatever the V1 landing page showed ends about 12 March 2027.
2. **Fix the air-wash short-circuit before the basket and cartridge cap are frozen** (Issue 1). The final-geometry CFD shows all of the fresh air leaving the slot and going straight down into the basket band, so the dome is not swept: its air is replaced every 28 s instead of once a second, it fills with steam and the glass runs at about 103 °C. A 10 mm cap lip and a lower band did not fix it. Lead section 10 sets the fix to be proved: a stepped basket that takes the fumes in from below a solid flange, and a 2 mm nozzle at the cap lip (lead 10.2). The CFD fix study and your timed fog test of the dome sweep (A2; lead 10.7) decide whether it works. The same CFD found about 91 % of the exhaust drawn back into the fresh-air gap (Issue 2); lead 10.3 moves the outlet up and away from the inlet.
3. **Start the prototype firmware with Medium at 3.65 L/s and measure noise early** (lead 9.3). At the full 4.0 L/s the estimate is **46.1 dBA at 1 m, about ±4 dB, with no installation credit**: 1.1 dB over the 45 dBA target. At 3.65 L/s it is 44.9 dBA. Test A5 on Rev A sets the final Medium between 3.6 and 4.0 L/s.
4. **Send four RFQs this week** (9.4, week 0):
   - two lid-glass factories: Ø280 × 3.0 mm, spherical R 172 (66 mm rise) or a stock high-dome form with 62 to 68 mm rise, Ø92 hole, written confirmation of the hole; fallback Ø300 / Ø100;
   - a filter OEM: a **flat round mini-pleat disc** (10 mm deep, 2.5 mm pitch, F9/E10-low glass media), potted to an ember-orange PP-GF30 cap with a chimney, plus the carbon honeycomb. Give the lead 10.2 sizes, not D3's Ø132 field in a Ø140 frame: frame Ø146, pleat field Ø138, the frame sealing on a ledge in the basket, and the cap ending in a nozzle lip at r 76 with 12 small ribs. Say the drawing will follow from CAD V4. Ask whether the frame must be flame-retardant or metal (lead 9.8);
   - a fan OEM: the acceptance points in 5.1. Say they will be re-issued with spec D4: the section-10 nozzle adds about 9 Pa at Medium;
   - a stamping house: the stainless rim trim band now. **Hold the basket RFQ** until CAD V4 draws the stepped basket of lead 10.2, then send it with the finish order bead-blast, weld, electropolish, passivate (lead 9.8).
5. **Order the Gate 0 and Rev A lists** in `docs/BOM_and_cost.md` section 3. The Delta BFB1012VH bench blower is now a required purchase (lead 9.7): your V1 blower cannot reach the High-speed pressure.
6. **Build the filter rig and run it** (Gate 0, tests F0 and F1). Cut the test cartridges from an off-the-shelf mini-pleat panel filter with 10 to 12 mm pleats and pot them into a printed ring (lead 9.2). This confirms the particulate media (lead D3).
7. **Build Rev A**: a metal basting-cover dome with a Same Sky CBM-7530BF-150 blower in a printed puck. Run the week-3 tests (9.4), starting with the timed fog test of the dome sweep (A2; lead 10.7). It runs on the clear PC dome so you can see the fog. Drill the lead 10.4 fallback ring of holes in that dome first and tape it shut, so the V1-style alternative can be tried the same day.
8. **Ask CAD for three cheap details** (6.1): round the bottom edge of the filter frame, flare the foot of the chimney, and keep the 4.65 mm dirty plenum that CAD v3 already has. Together they save about 6 Pa at Medium, which would let Medium run at about 3.8 L/s for 45 dBA.

### 0.2 How it works, in plain words (lead §8.7)

- **Fresh-air inlet: the lower gap** all the way round the foot of the puck. It replaces V1's ring of 16 holes: one inlet all the way round instead of 16 holes in the lid.
- **Clean-air outlet: the upper gap**, the thin dark seam round the side of the puck.
- **The path.** Fresh room air goes down through the hub and is blown outward along the inside of the glass. It runs down the glass towards the rim, turns back over the pan, and is pulled in through the side band of the steel basket. Inside the basket it goes down a narrow gap round the filter, turns in under the filter, rises up through the filter, collects under the orange cap, and goes up the chimney through the carbon block to the fan. It leaves through the outlet. That is the design intent for D3. (Lead section 10 changes the entry: the fumes go in through a perforated step under a solid flange, below the basket, and there is no gap round the filter.) **The final-geometry CFD shows it is not yet what happens:** the fresh air leaves the slot and turns straight down into the basket band, a short circuit, so it never sweeps the dome (Issue 1). In the CFD of the older geometry, where the band sat 30 mm lower, the wash did run down the glass and turned 31 to 37 mm above the pan floor, and fumes from the food joined it by mixing (9.1). Fixing the short circuit is the first engineering job; test A2 checks it on V2.
- **Why nothing leaks out.** The fan removes more air than can leak in, so the dome stays under slight suction (about 13 Pa at Medium; 11 Pa in the final-geometry CFD) and every gap leaks inward. This holds even with the short circuit.
- **Why food should sear instead of steaming (design intent).** The air under the dome (about 5 litres with a 12.5 in pan, 3.5 litres with a 10 in pan) is meant to be replaced about once a second at Medium. Then, with 0.3 g/s of steam from the food, the dome air would have a dew point of about 47 °C and a relative humidity of about 30 % *(est., model psychrometrics; 6.3)*, and the glass would stay at least 12 K above the dew point (older-geometry CFD), so it stays clear. A plain closed lid reaches a dew point of 86 to 97 °C (1-D model), so its steam condenses and drips back. **With the short circuit of the final-geometry CFD, the dome air is replaced only every 28 s and reaches a dew point of about 90 °C: as steamy as a plain lid** (Issue 1). That dew point is qualitative: the model carries the steam as a tracer and does not model condensation.
- **What the filter does.** A washable stainless basket stops grease and flame. The sharp turn under the filter throws out droplets. A pleated glass-fibre filter removes about 65 to 85 % of the smoke mass per pass, and a carbon block removes about half of the odour per pass *(est.)*. Grease collects on the underside of the filter and drips onto the tray.

### 0.3 What is decided

**Baseline (lead §1, changed by lead 9.2).**
- C2 lid platform: PPS hub and clamp nut on the glass, the make-up annulus in the hub, the basket fitted from below.
- C1-type puck: Ø80 scroll-less backward-curved wheel, 360° exhaust reveal.
- One consumable: a **flat round mini-pleat disc with up-flow**, potted to a cap whose chimney holds a carbon honeycomb plug, loaded from below. It replaces the radial pleated cylinder of D1 and D2, which does not close under the R 172 dome (lead 9.2).
- One protected 30Q-class 18650 cell in the grip head.

**Founder round 2 and the rulings (lead §8, §9).** Food headroom ≥ 30 mm above the pan rim on every pan; pans from 10 to 12.5 in; Ø280 glass at R 172; the flat cartridge in a Ø148 basket; a wider rim with a brushed-stainless trim band; the module about 60 mm above the glass; hard mass limit 1,100 g; no check-skirt in the baseline.

**Four engineering moves carry the design.** The air-wash itself still has to be made to work (Issue 1).
1. **The consumable loads from below, inside the basket, so the glass hole does not limit filter area.**
   - The particulate stage is a flat mini-pleat disc of oil-proof mechanical glass media: pleat field Ø132 in a Ø140 frame, pleats 10 mm deep at 2.5 mm pitch, **0.110 m² gross, 0.099 m² net**.
   - The short pleats waste little pressure in their channels: about 4 Pa at Medium, against 20 Pa for D2's radial pack. The turn into the space under the pack separates droplets, and grease drips from the underside of the pack onto the tray.
   - The hole carries only the make-up annulus and the clean chimney, so the glass stays at **Ø280 mm with a Ø92 hole**, inside the one-third tempering rule.
2. **Carbon is a laminar-channel honeycomb plug (Ø66 × 22 mm, 200 cpsi) in a chimney on the same cartridge.**
   - There is one consumable. The whole boundary between dirty and clean air is the cap, the chimney and the factory potting of the pack to the cap skirt.
   - The granular carbon ring around the wheel that the judges proposed would cost about 63 Pa at Medium (Ergun). It is rejected (section 10).
3. **Three speeds: Low 3.0 / Medium 4.0 / High 6.0 L/s** (lead D5, 9.3).
   - At 4.0 L/s Medium needs **113 Pa clean, hot** *(est.)*, and the dome sits at −12.9 Pa. The Ø80 wheel at 4,580 rpm gives **46.1 dBA at 1 m, ±4 dB, with no installation credit**.
   - Medium is a firmware set-point, tunable between 3.6 and 4.0 L/s (lead 9.3). **The prototype starts at 3.65 L/s**: 101 Pa, 4,320 rpm, **44.9 dBA**. The estimate has no margin; measure early.
4. **One button, a three-segment light ring, and automatic protection** (lead §3, 9.4, 9.6).
   - No user-visible Auto mode and no tilt-boost. The accelerometer is optional and not in the baseline.
   - The fan steps up one speed by itself when the exhaust passes 85 °C, runs on to cool a hot lid, and stops on the fire trip (provisional 150 °C, rate-of-rise trip armed only above 120 °C). The ring always shows the speed actually running.
   - A 170 °C hardware thermostat and a load switch in the fan supply stop the fan with the MCU erased.
   - The check-skirt is removed from the baseline (lead 9.2). The run-on handles the fan-off heat soak; the skirt stays only as an optional experiment.

The closed decisions are tabulated in section 11.

### 0.4 Headline estimates

| | |
|---|---|
| Height | About 60 mm above the glass at the hole; about 126 mm above the rim of a 10 in pan (D3). With lead 10.2's single seat plane, about 133 mm above every pan rim |
| Size | Lid about Ø330 mm (rim; CAD v3 332 mm); glass Ø280; fits 10, 11, 12 and 12.5 in pans |
| Food headroom | Basket tray underside 30.0 / 37.0 / 37.4 / 37.9 mm above the rim of a 10 / 11 / 12 / 12.5 in pan [CAD v3]. Lead 10.2: 30 mm under the dish and 37 mm under the flange, on every pan |
| Form | Two floating discs: a Ø123 puck on the fresh-air gap, and a Ø74 × about 23 mm grip head on a recessed black Ø50 neck |
| Controls | One flush floating cap button; a three-segment light ring shows Low / Medium / High; colours show filter due, low battery and faults |
| Mass | **1,098 g** with 3.0 mm glass and the steel trim band [CAD v3]; 1,053 g all-silicone. Hard limit 1,100 g: **2 g of margin** (Issue 4). Lead 10.6: target 1,100 g, hard limit 1,120 g once the 10 in seal fin is extended |
| Speeds | Low 3.0, Medium 4.0, High 6.0 L/s (6.4 / 8.5 / 12.7 CFM). Medium firmware set-point to start: 3.65 L/s (7.7 CFM) |
| Noise at 1 m *(est., bare fan, no installation credit, ±4 dB)* | Low 42.2; Medium **46.1** at 4.0 L/s, **44.9** at 3.65 L/s; High 52.2 dBA (targets: Medium ≤ 45; goals Low ≤ 41, High ≤ 52) |
| Smoke filtration *(est.)* | About 65 to 85 % of smoke mass per pass; mechanical media that oil does not degrade |
| Odour *(est.)* | About half per pass (48 % initial at 4.0 L/s, 51 % at 3.65 L/s, for a well-adsorbed probe) |
| Cartridge life *(est.)* | About 30 cooks (range 19 to 37) |
| Cooks per charge *(est.)* | 9.7 typical cooks with Medium at 3.65 L/s (7.4 at end of cell life); 8.9 (6.7) at 4.0 L/s |
| Exhaust at Medium *(est., 230 °C pan, electric or induction, air-wash working)* | 73 °C at 4.0 L/s; 75 °C at 3.65 L/s (limit 75 °C) |
| Air-wash [final-geometry CFD, section-8 basket] | **100 % of the fresh air short-circuits into the basket band**; dome air replaced every 28 s (design intent: about once a second); dome dew point about 90 °C (qualitative); inner glass 103 °C mean. About 91 % of the exhaust is drawn back into the fresh-air gap (90.6 %; first reported as 73 % before the CFD review). Axisymmetric, steady, still-air model with the older radial cartridge in the basket. Lead section 10 sets the fix; not proved yet (Issues 1, 2) |
| Ex-works cost (`docs/BOM_and_cost.md`) | About **$49.3 / $37.9 / $33.6 at 1k / 5k / 10k units** on the D3 parts (the lead's figure for the section-8 parts was $48.5 / $37.3 / $33.0); tooling about $94k. Estimates, not quotes. The section-10 basket and cartridge are not yet costed (Issue 28) |
| Price (lead D8) | Retail $99; launch $89; limited early-bird $79. Cartridge $9.99, three for $24.99 |

**Read this plainly.**
- **The air-wash does not work yet.** In the final-geometry CFD the fresh air goes straight from the slot into the basket band, so the dome fills with steam and the glass runs hot. Until a CFD run and the Rev A fog test show the fresh air reaching the rim, every dome-side number in this document (air change, dew point, clear glass, exhaust temperature) is the design intent, not a prediction (Issue 1).
- A $79 price does not carry the landed cost at 1k to 5k units. At 1k units even $89 and $99 barely cover each unit's own cost: landed cost is about $70 at 1k and $52 at 5k units at the 25 % tariff floor (`docs/BOM_and_cost.md` section 2). The price plan depends on volume and the cost-down (4.3).
- The flat cartridge did not lower the Medium pressure. Its short pleats save about 15 Pa, but the turn under the pack and the turn into the chimney cost about the same. Medium meets 45 dBA on the estimate only at the lower set-point or with the detail fixes of 6.1.
- The lid is at its mass limit: 1,098 g against 1,100 g. The thicker glass gaskets that lead 9.8 asks for add 3 to 7 g and would take it over (Issue 4).

---

## 1. Product definition and requirements

### 1.1 Definition

PanHalo V2 is a universal, see-through, sealed lid for 10, 11, 12 and 12.5 in (25.4 to 31.8 cm) frying pans and sauté pans. A battery fan module draws fumes from under the dome through three stages:
- a washable stainless grease and flame stage;
- a pleated mechanical particulate filter;
- an activated-carbon stage.

It returns filtered air to the room. Clean room air enters through the fresh-air gap above the glass and is blown as a wall jet under the glass ("air-wash"). The suction keeps every rim gap flowing inward; the wash is meant to keep the glass fog-free and the dome air dry, which the final-geometry CFD does not yet show (Issue 1).

The product is not an air purifier or a range-hood replacement, and it is not "smokeless". Never say it "eliminates" smoke or odour (lead §6). It is intended for electric, induction and gas hobs. On gas, the flame must stay within the pan base. The gas rating is not settled until the gas-stove test (A3) has set the fire-trip thresholds (lead 9.4).

Four user-separable parts:

| # | Part | User action | Cleaning |
|---|---|---|---|
| 1 | **Dome assembly** (glass, rim with trim band, hub, nut, gaskets), permanent | none | Dishwasher (about Ø330 mm: check the rack, Issue 15) |
| 2 | **Basket** (Ø148 stainless cup with a welded flame-trap sleeve and a flat tray; it hooks onto the cartridge cap) | comes off from below with the cartridge, then unhooks | Dishwasher |
| 3 | **Cartridge** (flat mini-pleat disc in a frame, potted to the orange cap that forms the air-wash slot floor; carbon honeycomb in the chimney) | replace about every 30 cooks | Never washed |
| 4 | **Power puck** (puck, neck, grip head: fan, cell, electronics, light ring) | push-and-twist off | Wipe only (IPX4) |

### 1.2 Speeds

All flows are referred to room air at 25 °C (a mass flow in disguise). "Hot" flow is the actual volume at the fan over a 230 °C pan with 0.3 g/s of steam.

| Speed | Ring | Flow L/s (CFM) | Hot flow at fan L/s | Used for |
|---|---|---|---|---|
| Low | 1 segment | 3.0 (6.4) | 4.02 | Gentle cooking. Also the run-on and guardian speed |
| **Medium** | 2 segments | **4.0 (8.5)**; firmware set-point **3.65 (7.7)** to start | 5.12; 4.73 | First press; everyday cooking; reference duty for noise |
| High | 3 segments | 6.0 (12.7) | 7.29 | Searing and steam. Also the top step of the automatic protection |

- First press: on at Medium. Each further short press: Medium → High → Low → Medium. Hold for 1 s: off (lead §3).
- **Medium is a firmware set-point** (lead 9.3). It is tunable between 3.6 and 4.0 L/s on the prototype so that Medium meets 45 dBA at 1 m. The estimate reaches 45.0 dBA at 3.69 L/s; the prototype starts at 3.65 L/s, and test A5 sets the final value.
- Protection can run the fan above the user's choice (5.3.4). The ring always shows the speed actually running.

### 1.3 Requirements

The design column is the estimate for this specification (D3 geometry, clean cartridge, 230 °C empty pan, 0.3 g/s of steam, electric or induction) unless stated otherwise. **Bold "No"** marks an estimate that misses its target; each is in the Issues list. "Verify" refers to the test IDs in section 9.

| ID | Requirement | Target (must / goal) | Design estimate | Verify |
|---|---|---|---|---|
| R1 | Through-flow, delivered within ±10 % until "filter due" | Low / Medium / High 3.0 / 4.0 (set-point 3.6 to 4.0) / 6.0 L/s | Constant-flow control (5.3.4). Medium at 3.65 L/s is held to media ×1.56 at its 4,690 rpm cap and delivers 3.29 L/s (−10 %) at "filter due" | A1 |
| R2 | System pressure at Medium, clean, hot | ≤ 99 Pa at 4.0 L/s (the pressure at which the noise estimate reaches 45 dBA) | 113 Pa at 4.0 L/s: **No**. 101 Pa at the 3.65 L/s set-point, which meets 45 dBA at that flow (Issue 3) | A1 |
| R3 | Dome under-pressure | ≥ 5 Pa at Low; 8 to 15 Pa at Medium | 7.5 Pa at Low; 12.9 Pa at 4.0 L/s, 10.8 Pa at 3.65 L/s. Calibration band 5.8 to 9.9 Pa at Low and 9.9 to 16.9 Pa at 4.0 L/s. Final-geometry CFD (section-8 slot): 6.5 Pa at Low, 11.2 Pa at Medium, 24.7 Pa at High. Lead 10.2's nozzle raises Medium to about 20 Pa (not yet budgeted) | A1, A2 |
| R4 | Containment, lid seated | No visible smoke escape at Low to High on 10, 11, 12 and 12.5 in pans; inflow at every rim gap | Inflow at every opening and no escape: older-geometry CFD at 3, 5 and 7.5 L/s, and final-geometry CFD at Low, Medium and High (escape below 0.001 %). Axisymmetric, no draught [CFD] | A2, CFD-1 |
| R5 | Noise at 1 m (free-field equivalent), clean | **Medium ≤ 45 dBA** (lead §5, 9.3; to be measured). Goals: Low ≤ 41, High ≤ 52 dBA. No tone more than 6 dB above the adjacent third-octaves | Low 42.2; Medium 46.1 at 4.0 L/s (**No**), 44.9 at 3.65 L/s; High 52.2 dBA. Bare-fan basis, **no installation credit**, about ±4 dB. Low and High miss their goals by 1.2 and 0.2 dB (Issues 1, 12) | A5 |
| R6 | Noise at Medium as the filter loads | ≤ 48 dBA | 46.8 dBA at the 4,690 rpm speed cap (3.65 L/s set-point); 48.0 dBA at a 4,930 rpm cap if Medium runs at 4.0 L/s | A5 + F3 |
| R7 | Particulate, single pass, after oil/IPA discharge | PM2.5 by mass ≥ 65 % (goal 75 %); PM1 ≥ 55 % | 65 to 85 % by smoke mass; MPPS 50 to 75 % | F1 |
| R8 | Odour stage, initial single-pass for a well-adsorbed probe (toluene) at Medium | ≥ 45 % | 48 % at 4.0 L/s, 51 % at 3.65 L/s (58 % at Low) | F2 |
| R9 | Cartridge life to "filter due" | ≥ 25 typical cooks (goal 35) | 19 to 37 (grease-limited); carbon 18 to 36 | F3 |
| R10 | Consumable | Cost of goods ≤ $2.5 at 1k, ≤ $1.8 at 10k; retail ≤ $10 each, ≤ $0.35 per cook | `docs/BOM_and_cost.md` builds the flat disc up to $2.83 / $2.00 at the 1k / 10k tiers [unverified]: **No** on both cost targets until a filter-OEM quote (Issue 11). $0.28 to $0.33 per cook at 30 cooks | 4.3 |
| R11 | Exhaust temperature at Medium, 230 °C pan, electric/induction | ≤ 75 °C | With the air-wash working: 73 °C at 4.0 L/s (band 70 to 75.5); **74.6 °C at 3.65 L/s, at the limit**; 81 °C with a 260 °C pan (Issue 3). The short-circuited final-geometry CFD gives 32 °C, because the fresh air bypasses the hot dome (Issue 1) | A3 |
| R12 | Hot side (fan, wheel, deck, hub, nut, cartridge cap and potting, seals) | Rated 120 °C continuous (lead 9.4); potting compound rated 140 °C or more (lead 9.2); 150 °C survival with the fan off. Control: step up one speed when the exhaust passes 85 °C | 66 to 78 °C on electric/induction over a 230 °C pan. Gas estimate about 103 °C at Medium and 95.5 °C at High (LOW confidence): the step-up runs High on gas, below the 120 °C rating | A3, S2 |
| R13 | Cell temperature | Charging only at 5 to 43 °C; firmware discharge cut-off 65 °C; hardware resettable cut-off 72 to 77 °C (lead 9.5). ≤ 45 °C in normal use; ≤ 60 °C in a 60-min fan-off boil (goal); never above 75 °C (the 30Q discharge rating) | K08/K09 grip-head estimates 30 to 46 °C normal, about 59 °C in gas abuse | S1, S2 |
| R14 | Touch temperatures | Grip head ≤ 50 °C; puck top ≤ 60 °C in use. The glass and the rim trim band are not touch surfaces | Head in room air, neck thermal break (K09: 30 to 37 °C) | S1, U1 |
| R15 | Fan-off behaviour | Fan stops within 3 s of a flare; the lid smothers a pan fire; after "off" on a hot lid the run-on keeps the fan at Low until the lid cools | 5.3.4, 7.4. With no check-skirt, part of any fan-off stack flow can leave by the make-up path; S2 measures it | S2, S3 |
| R16 | Runtime | ≥ 8 typical cooks per charge when new; ≥ 6 at end of cell life; ≥ 3 h continuous Medium; protected reserve ≥ 45 min Low | At 3.65 L/s: 9.7 / 7.4 cooks, 3.1 h. At 4.0 L/s: 8.9 / 6.7 cooks, 2.6 h (**No** for continuous). Reserve 56 min | E2 |
| R17 | Charging | USB-C 5 V, any C-to-C or A-to-C source; ≤ 3.5 h; no fan while VBUS is present (hardware) | 1.0 A linear, about 3.3 h | E1 |
| R18 | Mass, complete lid (lead §8.6) | Hard limit 1,100 g with 3.0 mm glass (lead expects 1,050 to 1,090 g) | 1,098 g [CAD v3]; 1,053 g all-silicone; 1,134 g with 3.2 mm glass and trim: **No**. The 1.5 to 2 mm glass gaskets of lead 9.8 add 3 to 7 g: **No** (Issue 4). Lead 10.6 sets a 1,120 g hard limit once the 10 in seal fin is extended; the section-10 parts are not yet weighed | 4.2, CAD |
| R19 | Size and proportion (lead §8.5) | About 60 mm above the glass at the hole; puck ≤ Ø125; lid about Ø330; total height above the pan rim ≤ 0.38 × lid diameter, reading as a lid with a low knob | 60 mm; tray underside 36 mm below the hole edge; Ø123; Ø332 [CAD v3]; 126 mm = 0.380 × 332 (0.382 × 330) on the 10 in seat; 0.401 to 0.403 on the larger pans (Issue 9). With lead 10.2's single seat plane every pan sits about 133 mm below the top: 133 / 332 = 0.40, over the rule (Issue 28) | CAD, renders |
| R20 | Food headroom (lead §8.1, 9.2) | Basket tray underside ≥ 30 mm above the pan-rim plane on every pan (worst case the 10 in seat); glass ≥ 38 mm above that plane between the basket and r 100 | 30.0 / 37.0 / 37.4 / 37.9 mm on the 10 / 11 / 12 / 12.5 in seats [CAD v3]. Glass underside 52.2 mm above the 10 in plane at the basket edge (r 74), 36.5 mm at r 100 (top surface 40.2 mm) (Issue 8). Lead 10.2: 30 mm under the dish and 37 mm under the flange, on every pan | CAD, U1 |
| R21 | Cleaning | Dome assembly and basket dishwasher-safe for 300 cycles; no tools; puck off in 1 motion, basket + cartridge in 1 motion | 8; the Ø330 dome assembly must fit a standard rack (Issue 15) | S4, U1 |
| R22 | Lift and lock | Bayonet locked by the lid's own weight (push-and-twist); 200 N axial and 3 N·m bending without damage; hub-to-glass slip torque ≥ 3 N·m with a locking tab on the nut (lead 9.8); 10,000 oily lift cycles | 7.1, 7.2 (lid weight 10.8 N) | S4 |
| R23 | Safety architecture | The hardware protection chain (5.3.2), including the load switch in the fan supply (lead 9.6), works with the MCU erased (K11). The firmware protection in 5.3.4 is an extra layer on top | 5.3.2 | S2, S3, E1 |
| R24 | Materials | Food-contact zone only glass, 304, platinum silicone (LSR for seals, lead 9.8), food-grade PPS, PP-GF (cartridge); cartridge potting polyurethane or silicone rated 140 °C or more; no BPA polymers; no PFAS in any specified part outside the cell | 4.1 | Declarations |
| R25 | Cost | Ex-works ≤ $47 at 1k, ≤ $32 at 10k, ≤ $28.5 at 10k after cost-down; tooling ≤ $85k | `docs/BOM_and_cost.md` (D3 parts): $49.26 / $33.58 / $30.42 ex-works; tooling about $94k: **No** on all four (4.3) | RFQs |
| R26 | Price (lead D8) | Retail $99; launch $89; limited early-bird $79; cartridge $9.99, three for $24.99 | 4.3 | Commercial |
| R27 | Controls (lead §3, 9.6) | One button; first press Medium; short press steps Medium → High → Low; hold 1 s off; three-segment ring shows the running speed; ring colours show filter due, low battery and faults (no icons); no user-visible Auto | 5.3.4 | U1, E1 |
| R28 | Pan range (lead §8.4) | Seals 10, 11, 12 and 12.5 in pans | Rim seats at r about 128 / 139 / 149 / 158 | A2, U1 |
| R29 | Air-wash sweeps the dome (lead 8.7, 8.8) | Make-up air short-circuiting into the basket band within one pass ≤ 20 %; dome air replaced about once a second at Medium; glass fog margin ≥ 5 K | Final-geometry CFD (section-8 basket): **100 % short-circuit** at Low, Medium and High; dome air replaced every 28 s (31 s at Low); dome dew point about 90 °C (qualitative); glass condensation margin −18 K: **No** (Issue 1). Lead 10.5 adds: dome dew point ≤ 65 °C, flushing ≥ 2 L/s | CFD-2, A2 |
| R30 | Outlet-to-inlet recirculation (lead 8.8, 10.3) | ≤ 10 % of the exhaust drawn back into the fresh-air gap in still air | Final-geometry CFD, room air above the lid: **90.6 %** (first reported as 72.7 %; the CFD review corrected the outflow boundary condition); make-up air 35.6 °C with the cool exhaust of the short-circuited case: **No** (Issue 2). Axisymmetric, still air | CFD-3, A3 |

### 1.4 V1 and V2 compared

| | V1 (the founder's prototype) | V2 (this specification) |
|---|---|---|
| Module | 141 × 112 mm plus a 90 mm handle arm (figures from the programme brief). Measured from `reference/v1_Main_Studio.step` in review: housing Ø130 mm and 80 mm tall above its base flange (112 mm overall including the under-lid filter holder), with a 50 mm-wide handle arm reaching 95 mm past the housing edge | Ø123 puck + Ø74 grip head; about 60 mm above the glass; no arm |
| Fan | Catalog blower. Advertised: 12 V, 0.25 A (3 W), 3,300 rpm, 18.5 CFM (8.7 L/s) free air, 12.35 mmH2O (121 Pa) shut-off, 48 dBA. P01 infers a 97 × 33 mm-class part; no exact listing was found | Custom Ø80 backward-curved wheel: 4,320 rpm and about 2.1 W at Medium 3.65 L/s (4,580 rpm, 2.5 W at 4.0 L/s) *(est.)* |
| Filter | 95 mm disc stack, 12.5 mm tall: 20-mesh screen, gap, 40 PPI foam, "100 micron" pad, 2 mm carbon sheet, support grid. About 57 cm² effective face (K04) | 993 cm² net of pleated glass media (about 17 × V1's face) + 26 g carbon honeycomb + washable flame-trap basket |
| Fresh air in | A ring of 16 small (about 5 mm) holes in the panel, or rim gaps | One 360° gap under the puck → annulus → air-wash slot under the glass |
| Installed flow | About 1.7 L/s (range 0.9 to 2.3) by K04; 2.3 to 3.3 L/s by the 1-D model. Not measured | 3 / 3.65 to 4 / 6 L/s held by constant-flow control *(est.)* |
| Noise | 48 dBA catalog rating, bare fan; the prototype was "somewhat loud" | 44.9 dBA at Medium 3.65 L/s, 46.1 dBA at 4.0 L/s *(est., bare fan, ±4 dB)*; target 45 |
| Power | 12 V blower; one or two 18650 cells were considered | One protected 18650 (10.8 Wh), USB-C charging |

---

## 2. Architecture

### 2.1 What was taken from where

| Element | Source | Change made here |
|---|---|---|
| Sealed clear dome, single centre hole, sealing stepped rim, make-up from above, coaxial annulus, radial air-wash | Lead concept, C1, C2 | Hole Ø92 in Ø280 glass (one-third rule); slot floor is the cartridge cap cone, exit at r 74 (lead 9.2) |
| PPS-GF40 hub + threaded PPS nut clamping the glass between two gaskets; annulus moulded into the hub | C2 | The nut carries 6 posts that land on the cap at r 58 and set the slot height; a locking tab on the nut (lead 9.8) |
| Basket fitted from below, so it can be wider than the hole | C2 (judges) | Ø148 (lead 9.2). The **cartridge** carries the bayonet; the basket hooks onto the cartridge cap skirt |
| Solid tray: radiation shield and drip catch | Lead, all | Flat tray with a 2 mm raised lip, underside at z −36 for 30 mm food headroom (lead 9.2) |
| Two layers of fine stainless mesh as a flame trap | C3, K06, K11 | 2 × 40-mesh (0.455 mm aperture) welded inside the perforated band |
| Carbon out of the pleats; mechanical glass particulate media | C3, C4, K06 audit | Flat mini-pleat disc with up-flow, 0.099 m² net (lead 9.2). It replaces the radial cylinder of D1 (0.118 m²) and D2 (0.103 m²) |
| Bypass seal on the consumable | C1 | Taken further: the whole boundary between dirty and clean air is inside the factory-potted cartridge |
| Ø80 scroll-less backward-curved wheel, sensorless sine/FOC drive, filtered air only, 360° exhaust | C1, C3, K04 | Vaneless gap 0.15 D, felt-lined radial collector, 8 leaning struts |
| One flat lid/puck interface; catalog blower day-one | C2 | The same interface accepts the 7530 mule deck (Rev A) and the taller 7530 swap-in cap (Rev B fallback, lead 9.7) |
| Constant-flow control as a free filter gauge | C3 | Filter due at media resistance ×2 |
| Two floating discs, one reveal, cap-as-button, three-segment halo | C4, lead designer, lead §4, §8.5 | The cap is a **flush floating** button inside the grip head (never the grip itself) |
| Cell kept out of the hot path by placement | C5, lead note 6 | One protected 30Q-class 18650 lying across the grip head, at least 1 mm of insulation gap to the PCB (lead 9.5) |
| One button, three speeds, silent automatic protection | Lead §3, 9.4 | Replaces D1's "Auto plus Max" scheme and tilt-boost. Accelerometer optional, not in the baseline |
| Hot-gas density correction; hot-lid run-on; A-series test table | C2 | Run-on and guardian at Low. The run-on replaces the check-skirt for fan-off heat soak (lead 9.2) |
| Hard fan stop on flare; hardware-only safety chain; removable connectorised pack | Judges, K11, lead 9.6 | 170 °C NC thermostat + load switch in the fan supply + firmware trips; pack connector rated 3 A or more |
| Stepped universal rim | Lead concept, lead §8.4 | Seats for 10 / 11 / 12 / 12.5 in; brushed-stainless trim band held by a rolled edge (baseline); all-silicone fallback |

The silicone check-skirt from C4 is no longer in the baseline (lead 9.2). It stays an optional experiment for test S2 only.

### 2.2 Half-section

Right half, axis at left. The view is schematic, roughly 1 mm per character radially, and not to scale vertically. z = 0 is the glass top surface at the hole edge (r = 46). The rim (r 126 to 165) is off the right edge of the sketch. Arrows show the air: `<==` fresh air in, `==>` clean air out, `>>` and `^` the fumes below the glass.

```
 z mm   r=0                             r37        r46       r58  r61.5          r70   r74  (r ->)
+60.0  |_________________________________.                                GRIP HEAD: Ø74 x ~23 disc, PBT V-0, warm graphite
       | flush floating cap Ø44 = button |\ <- HALO: 45° opal chamfer ring r 33-37, 3 segments
       | [=== 18650 30Q, across the head ===]   PCB Ø66 in two halves beside the cell [CAD v3]
+37.0  |_________      __________________|/     NECK Ø50 x 10 mm, recessed, black; 12 mm undercut
+27.0  |________|_____|_________________________________________________  PUCK: Ø123, near-vertical side, top ~R6
       | motor in the hub of the Ø80 BC wheel  >>> vaneless gap >>> felt |
       |                                                                 |  ==> CLEAN-AIR OUTLET (upper gap): 5 mm reveal,
+15.5  |  eye Ø52 + bellmouth                                           /       r 61.5, 360°, 15° up; struts recessed
+11.0  | ::guard:: |___ deck r 37-61.5 ________________________________/   <== FRESH-AIR INLET (lower gap): shadow gap
+9.5   |           |    make-up channel 5.8 mm   <======================        at the puck foot, all the way round
+3.7   |-honeycomb-|WELL|annulus|====HUB flange + puck lugs====|
 0.0 __|  Ø66x22   |    |   v   |sleeve|G1|  GLASS Ø280 x 3.0, R 172, Ø92 hole  _______________________
-7.0   |  200 cpsi |    |   v___|______|G2|  clamp nut, 6 posts land on the cap at r 58  \_____  glass
       | (carbon)  |    |  AIR-WASH SLOT: 6.5 mm at r 42 -> 6.1 at the posts -> 3.7 exit at r 74 ==> wall jet
-13.5  |___________|____|___ CAP (ember orange) = slot floor: cone z -13.5 at r 42 -> -17.5 at r 74 ___|
-15.5  |  chimney foot ^ 5.5 mm     clean plenum (wedge 6.5 -> 3.5 mm)  <<<<<<<<<<<<<<<<<<<<<<<<  skirt|  plain 3 mm
-21.0  |==== MINI-PLEAT PACK: field Ø132 in a Ø140 frame, pleats 10 mm deep at 2.5 mm pitch ====|fr| v  |b  band
       |  ^    ^    ^    ^    ^   up through the media (0.099 m2 net)   ^    ^    ^    ^    ^    |am| v  |a  <== FUMES IN
-31.0  |______________________________________________________________________________________|e_| v  |n  band z -22.5..-34
       |  <<<<<<<<<<<<<<<<<<<<<<<<  DIRTY PLENUM z -31 to -35 (4 mm)  <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<|d  40 % open + 2 x 40-mesh
-36.0  |=================== FLAT TRAY, 304, 2 mm raised lip (underside z -36) =========================|   BASKET Ø148, 0.35 mm
```

The gap between the frame (r 70) and the basket wall (r 73.65) is 3.6 mm; the flame-trap sleeve inside the band leaves about 2.9 mm clear (2.85 mm in CAD v3).

### 2.3 Air paths

**Fresh air in (the make-up air: clean and cool).** Room air takes this route:
1. It enters the **fresh-air inlet**, the 360° shadow gap at the puck foot (r 61.5).
2. It runs inward under the deck through a 5.8 mm channel.
3. It turns down into the radiused annulus between the hub's outer sleeve and the well (r 36.5 to 42, 13.2 cm²).
4. It turns outward under the sleeve end (R4) into the air-wash slot. The slot roof is the clamp nut and then the glass; the slot floor is the cone of the cartridge cap. The slot is 6.5 mm high at r 42 and 6.1 mm at the six posts (r 58), and narrows to 3.7 mm at the exit (r 74).
5. It leaves at r 74 as a wall jet on the glass underside: 2.25 m/s at 4.0 L/s, 2.06 m/s at 3.65 L/s, against 2.2 m/s in the CFD baseline at 5 L/s.

**What the jet does in the dome.** Two CFD studies disagree, because their baskets differ (9.1).
- *Older geometry* [CFD, band about 30 mm below the slot]: the jet stays attached to the glass all the way to the rim (every air-wash streamline reaches r 129 to 133 mm), meets the rim inflow and turns inward 31 to 37 mm above the pan floor. It does not sweep the food: the lowest 30 mm or so over the pan is a separate, hot, recirculating cell, and fumes reach the through-flow by mixing across its top. No air-wash air short-circuits.
- *Final geometry* [CFD, section-8 Ø145 basket, band starting 0.7 mm below the slot-exit floor; its dome-side flow applies to D3, lead 9.2]: **100 % of the make-up air turns straight down into the basket band** at Low, Medium and High; the jet stays on the glass only to r 74; none of it gets beyond r 120. The dome is renewed only by mixing at the edge of that stream (about 0.18 L/s at Medium: its air is replaced every 28 s). A 10 mm cap lip, alone or with the band lowered to z −26 to −33, still short-circuits 100 %.
- *D3:* the perforations start 5 mm below the slot-exit floor, behind the cap skirt (down to z −21) and a plain 3 mm band at the top of the basket. This has not been modelled, but it lies between cases that failed, so D3 must be expected to short-circuit too. The CFD report's remedies: a deflector flange or shroud between the slot exit and the band so that dome air enters the band from below, a dirty-air entry through the lower basket or its underside, or a much faster jet. CFD-2 and the Rev A fog test (A2) are the gate (Issue 1).
- The rim seals, so laminar seepage (about 0.1 L/s; 0.05 to 0.25 L/s, lead note 3f) flows inward.

**Fume path (dirty and hot).** Dome gas takes this route (lead 9.2):
1. **Band.** It enters the basket sideways through the perforated band (z −22.5 to −34, 40 % open): 2.4 m/s through the holes at 4.0 L/s.
2. **Flame trap.** It crosses the 2-layer 40-mesh sleeve welded inside the band. Droplets impact here and drain to the tray.
3. **Down-gap.** It turns down into the annular gap between the basket wall and the filter frame (3.6 mm; about 2.9 mm clear of the sleeve): 2.9 m/s at the bottom of the gap at 4.0 L/s.
4. **U-turn into the dirty plenum.** It turns inward under the bottom edge of the frame into the dirty plenum, the 4 mm space between the pack and the tray (z −31 to −35). This sharp turn is the droplet separator: heavy droplets cannot follow it and land on the tray.
5. **Up through the media.** It rises through the mini-pleat pack at 5.2 cm/s (4.0 L/s). The dirty face is the underside. Grease collects there and drips onto the tray.
6. **Clean plenum.** It collects in the wedge-shaped space between the top of the pack and the cone of the cap (6.5 mm high at the chimney, 3.5 mm at the edge of the pleat field) and flows inward under the chimney foot (5.5 mm, 3.3 m/s at 4.0 L/s).
7. **Chimney and honeycomb.** It turns up into the chimney and passes the carbon honeycomb (Ø66 × 22 mm).
8. **Fan.** It passes the inlet guard, enters the bellmouth eye (Ø52), goes through the wheel, crosses the 12 mm vaneless gap and the felt-lined collector.
9. **Out.** It leaves through the **clean-air outlet**, the 5 mm, 360° reveal, at 2.9 m/s, aimed 15° upward and about 10 mm above the fresh-air inlet.

The fan and wheel see only filtered air and are never washed.

**Fan off (chimney).** There is no check-skirt in the baseline (lead 9.2).
- After the user switches off on a hot lid, the run-on keeps the fan at Low until the exhaust is below 45 °C (5.3.4). This handles the heat soak.
- When the fan cannot run (fire stop, flat cell, cable in, no cartridge), the stack flow (about 0.2 L/s) and displaced vapour can leave through the filters and, unfiltered, up the make-up path. Steam can then reach the deck channel. Test S2 measures how much leaves by each path. The skirt is tested only as an optional experiment.

**Fire mode.** The fan stops (5.3.4). The dome is then closed except for the flame-trapped, filtered path, the make-up path and rim seepage. Test S3 checks that the lid still smothers a flare.

### 2.4 External form: floating discs (lead §4, §8.4, §8.5)

**The idea.** Two crisp coaxial discs. The puck floats above the glass on the fresh-air shadow gap. The grip head floats above the puck on a recessed black neck. It is not a bulbous pebble, and it must read as a lid with a low knob, not a tower (lead §8.5).

| Element | Form |
|---|---|
| Bands in side elevation above the glass | Three at most: (1) the puck with the shadow gap at its foot, (2) the recessed black neck, (3) the grip head |
| Height | About 60 mm above the glass at the hole: puck top +27, neck 10 mm, grip head about 23 mm (as low as the 18650 and its walls allow). Total about 126 mm above the rim of a 10 in pan, at most 0.38 × the lid diameter. If a render looks tall, lower the head and neck first, then reduce the food headroom to 27 mm; do not make the puck wider (lead §8.5) |
| Puck | Ø123 disc. Near-vertical sides, a tight soft top edge (about R6), a 1 mm crown, no visible fasteners |
| Clean-air outlet | One 5 mm reveal (lead §4), treated as a fine dark seam. The 8 struts are recessed and matte black. CAD v3 draws 4 mm (Issue 5) |
| Fresh-air inlet (float line) | The 360° shadow gap at the puck foot (6.5 mm effective) reads as a dark shadow, so the puck appears to hover over the glass |
| Neck | Ø50, 10 mm tall, recessed, black. Hook grip under the head: 12 mm radial undercut; 10.2 to 10.4 mm finger clearance [CAD v3] (K14 recommends 12 to 14 mm, Issue 16) |
| Grip head | Ø74 × about 23 mm disc |
| Halo | The 45° opal chamfer ring on the head's top edge (r 33 to 37), split into three segments. Visible at 30 to 63° viewing angles, the cook's typical view (K14 §4.1). No light spill onto the neck |
| Button | A flush floating cap Ø44 in the centre of the head: press anywhere on it. There are no dead-front icons (lead 9.6): the ring's colours show the battery and filter states |
| Glass | Ø280, R 172. Graphite ceramic frit on the outer glass: a 12 mm band round the hole that hides the hub and gaskets, an 8 mm band at the edge, and a lock-alignment dot |
| Basket | Ø148, bead-blasted 304, detailed like a tea strainer: a plain band at the top, a hex-pitch perforated band, inner welds. It reads as the puck's companion below the glass |
| Rim (lead §8.4) | Stepped platinum-silicone seal with a slim brushed-stainless trim band (0.3 mm, about 18 to 20 mm wide) on its top face: the baseline. The band is held by a rolled edge over a moulded bead, with no adhesive (lead 9.8). All-silicone (warm grey) is the fallback, and what the first prototype uses (rim from a donor universal lid). The founder likes both |

**CMF (K14 palette A).**
- Warm graphite PBT, VDI 24 to 27 texture (not deep black), on the puck and the grip head.
- Black for the neck, the struts, and the PPS parts in the shadows.
- Opal white halo at 3,500 to 4,000 K.
- Warm-grey platinum-silicone rim with a brushed #4 stainless trim band.
- The cartridge cap is the only coloured part (ember orange), so seeing the colour means seeing the filter.

---

## 3. Dimensions

### 3.1 Coordinates and glass geometry

z = 0 is the glass top surface at the hole edge (r 46); z is positive upward. The glass is a sphere of R 172 (lead §8.2), so the glass edge is at z −66. A lid factory's stock high-dome form with a 62 to 68 mm rise is acceptable if the food headroom (R20) still holds.

| r (mm) | 46 | 50 | 56 | 62 | 66 | 74 | 80 | 100 | 120 | 128 | 140 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Glass top z | 0.00 | −1.16 | −3.11 | −5.30 | −6.90 | −10.47 | −13.47 | −25.79 | −42.51 | −50.84 | −65.81 |
| Glass underside z | −3.12 | −4.30 | −6.28 | −8.52 | −10.16 | −13.80 | −16.87 | −29.50 | −46.73 | −55.39 | −71.07 |
| Slope (°) | 15.5 | 16.9 | 19.0 | 21.1 | 22.6 | 25.5 | 27.7 | 35.5 | 44.2 | 48.1 | 54.5 |

The underside is the concentric inner sphere (R 169, 3.0 mm normal thickness).

**Glass data.**
- Net area 0.0711 m². Mass 533 g at 3.0 mm (537 g in CAD v3, 541 g with the frit), 569 g at 3.2 mm.
- Hole Ø92 / Ø280 = 0.329, under the 1/3 limit of 93.3 mm.
- Hole-to-edge ligament 94 mm, more than 31 t.
- The glass slope at the clamp (r 46 to 56) is 15.5 to 19.0°. Gaskets G1 and G2 follow it (7.1).

### 3.2 Stack-up and dimension table

Rows marked "CAD" are set by the lead's values but still need confirming in CAD. [CAD v3] marks a value taken from the CAD run of 08:23 UTC.

| # | Element | Radial extent (mm) | z range (mm) | Material | Notes |
|---|---|---|---|---|---|
| 1 | Grip head | r 0 to 37 | +37.0 to +60.0 | PBT V-0, non-PFAS, warm graphite | Disc, about 23 tall, crisp edges; 1.2 to 1.5 mm walls. The cell and PCB fit with 1.76 mm minimum wall [CAD v3] |
| 2 | Halo chamfer ring | r 33 to 37 | about +56.5 to +60.0 | Opal light guide (material and flammability class open, lead 9.8) | 45° face about 3.5 mm; 0.6 mm shadow gaps; three segments with opaque dividers |
| 3 | Floating cap / button | r 0 to 22 | about +58.5 to +60.0 | PBT | Flush; 0.3 mm travel, snap dome 250 to 350 gf; 0.40 mm above the cell [CAD v3]. No icons around it (lead 9.6) |
| 4 | Cell pack | along x, 67 long, Ø19.3 | about +38.5 to +57.8 | 18650 30Q-class | Lies across the head. Access: CAD v3 uses a service top cap because a side drawer does not fit (Issue 12) |
| 5 | PCB | Ø66, in two halves beside the cell [CAD v3] | beside and above the cell | 4-layer 1.0 mm FR-4 | LEDs at the rim, switch at the centre. Insulation gap to the cell 1.15 mm [CAD v3] (≥ 1 mm, lead 9.5) |
| 6 | Neck | r 0 to 25 | +27.0 to +37.0 | PBT V-0, black | 10 mm; recessed; thermal break; FPC duct; foil both ends |
| 7 | Upper shell (top skin + motor boss + struts) | r 0 to 61.5 | +19.0 to +27.0 | PBT-GF20 V-0 | 1.5 mm skin; near-vertical side, top edge about R6, 1 mm crown; 8 struts r 55.5 to 57.5, matte black (Issue 13) |
| 8 | Clean-air outlet (exhaust reveal) | face at r 61.5, struts recessed | +19.0 to +24.0 | (opening) | 5 mm (lead §4), 360°, 15° up; 17.4 cm² net; reads as a fine dark seam. CAD v3 draws 4.0 mm at +15 to +19 (Issue 5) |
| 9 | Collector | r 40 to 58 | +11 to about +25.5 | PET felt 3 mm on both faces from r 44 to 58 | Vaneless r 40 to 52 (12 mm = 0.15 D) |
| 10 | Wheel | r 0 to 40 | +14.5 to +25.0 | PA66-GF30 or PPS-GF30 (prototype: high-temp SLA / MJF PA12-GF) | D2 80, D1 54, b1 10, b2 8.5, 11 blades (7 proto), 40° exit angle |
| 11 | Motor (outer rotor) | r 0 to 14 (hub cone r 16) | +14.5 to +25.0 | NdFeB SH, class F | Nested in the wheel hub; stator on the shell boss |
| 12 | Bellmouth | throat r 26 | +11.0 to +15.5 | (in deck) | Lip R6; running gap to the wheel ≥ 1 mm allowing for grommet sag (lead 9.8); 1.09 mm nominal [CAD v3] |
| 13 | Inlet guard | r 0 to 37 | +9.5 to +10.0 | 304 0.5 mm, Ø4 holes, 63 % open | ≥ 4.5 mm below the blade leading edges (D2 value); CAD v3 has 3.8 mm. CAD |
| 14 | Deck + skirt | r 37 to 61.5 | +9.5 to +11.0; skirt lip at +9.0 | PBT-GF30 V-0 (PPS-GF40 option); hooks in black PPS [CAD v3] | 3 bayonet hooks to the hub lugs |
| 15 | Deck seal lip G3 | r 36.5 to 37.5 | +3.7 to +9.5 | LSR | Sits on the well rim: make-up / clean (benign) |
| 16 | Fresh-air inlet (shadow gap) | r 61.5 | skirt lip at +9.0 over the glass | (opening) | Effective height 6.5 mm, 25.1 cm²; the "float line" (CAD v3 shortest gap 10.3 mm) |
| 17 | Make-up channel | r 37.5 to 61.5 | +3.7 to +9.5 | (gap) | 5.8 mm; 15.3 cm² at r 42 (losses are set by the annulus, not the channel) |
| 18 | Hub flange + puck lugs | r 44.75 to 56 | +1.2 to +3.7 | PPS-GF40 (food-contact) | Lugs at r 52 to 56, 115/120/125° spacing |
| 19 | Top gasket G1 | r 44.75 to 56 | above the glass (conical) | LSR, platinum-cure, 50A | 1.5 to 2 mm to take glass waviness (lead 9.8; CAD v3 still 1.2 mm). Inner lip centres the glass; cone follows the 15.5 to 19° slope |
| 20 | Glass | r 46 to 140 | 0 to −65.8 (top) | Tempered soda-lime 3.0, R 172 | Polished hole, arrised 0.5 to 1 mm |
| 21 | Hub outer sleeve | r 42.0 to 44.75 | +3.7 to −7.0 | PPS-GF40 | 4-start thread from −3.6 to −7.0; R4 inner bottom edge |
| 22 | Make-up annulus | r 36.5 to 42.0 | +3.7 to −7.0 | (duct) | 13.2 cm² net of 6 ribs (1.2 mm, rounded) |
| 23 | Well | r 35.2 to 36.5 (37.0 at the bottom 6 mm) | +3.7 to −12.0 | PPS-GF40 | Bore Ø70.4; 3 bayonet L-slots from −12 to −8 |
| 24 | Bottom gasket G2 | r 44.75 to 56 | under the glass | LSR, platinum-cure, 50A | As G1 |
| 25 | Clamp nut + posts | r 44.75 to 65.7 | underside −7.0 at r 44.75 to −9.0 at r 56; lip meets the glass at r 65.7 [CAD v3] | PPS-GF40 | 6 posts Ø3 land on the cap at r 58 and set the slot height; a locking tab against the hub (lead 9.8). CAD |
| 26 | Air-wash slot | r 42 to 74 | roof: sleeve end, nut, then glass; floor: cap cone | (gap) | Vertical gap 6.5 (r 42) → 6.1 (posts, r 58) → 3.7 mm (exit, r 74). Lead 9.2 says "about 4 mm" at the exit (Issue 7) |
| 27 | Cartridge cap | r 35 to 74 | top surface cone from z −13.5 at r 42 to −17.5 at r 74; 1.0 mm wall; outer skirt to about −21 | PP-GF30, HDT ≥ 140 °C at 0.45 MPa, rated 120 °C continuous (lead 9.4), ember orange | Slot floor. The basket hooks onto the skirt; G5 bead on the skirt |
| 28 | Chimney + honeycomb | r 33.5 to 35.0 wall; honeycomb Ø66 | −15.5 to +6.5 | PP-GF30; activated-carbon honeycomb | Chimney foot 5.5 mm above the pack; lip seal G4 at z ≈ +1.5; 3 bayonet ears at −11.5; magnet in the top rim |
| 29 | Pack frame | Ø140 (wall at r about 69 to 70) | −21 to −31 | PP-GF30 (flame-retardant or metal: open, lead 9.8) | Moulded combs hold the pleat spacing (no hot-melt beads). Lowest point (comb ribs) 3.65 mm above the tray top [CAD v3] |
| 30 | Mini-pleat pack | field Ø132 | −21 to −31 (10 mm deep) | F9/E10-low glass + 2 PET scrims (0.55 mm) | Straight parallel pleats, pitch 2.5 mm (about 53 across the field), mouths 1.4 mm; 0.110 m² gross, 0.099 m² net (990 cm² in CAD v3) |
| 31 | Perimeter potting | pack edge to the cap skirt | −21 to −31 | Polyurethane or silicone, rated ≥ 140 °C (lead 9.2) | The factory dirty / clean seal |
| 32 | Down-gap | r 70 to 73.65 | −22.5 to −31 | (gap) | 3.6 mm to the basket wall; about 2.9 mm clear of the sleeve (2.85 mm [CAD v3]) |
| 33 | Dirty plenum | r 0 to 70 | −31 to −35 | (gap) | 4 mm (lead 9.2); 4.65 mm to the tray top in CAD v3 |
| 34 | Basket cup | wall at r 74 (Ø148) | top about −19.5 to −36.0 (tray underside) | 304, 0.35 mm | Plain 3 mm band at the top; perforated band −22.5 to −34 (Ø3.0 holes, about 40 % open; CAD v3 draws Ø2.2 at 40 %); hooks onto the cap skirt. Finish order: bead-blast, weld, electropolish, passivate (lead 9.8) |
| 35 | Flame-trap sleeve | r about 73.3 | −22.5 to −34 | 2 × 40-mesh 304, 0.18 mm wire | Laser-welded inside the band |
| 36 | Tray | r 0 to 74 | about −35.65 to −36.0 | 304 (part of the cup) | Flat, with a 2 mm raised lip (lead 9.2); drip catch and radiation shield; capacity to be set in CAD |
| 37 | Rim | r 126 to 165 | set so the 10 in pan-rim plane is at about −66 | Platinum silicone, heat-stabilised, warm grey; brushed 304 trim band 0.3 mm × 18 to 20 mm on the top face, held by a rolled edge over a moulded bead (lead 9.8) | Seats 10 / 11 / 12 / 12.5 in pans at r about 128 / 139 / 149 / 158; lid OD about 330 (332 [CAD v3]) |

**Fit checks.**

Puck and grip head:
- The puck covers the hub and gaskets to r 61.5.
- The fingers under the head (r 25 to 37) land on the puck top, not on the glass.

Hole and well:
- The radial clearance from the hole to the hub sleeve is 1.25 mm; there is no glass-to-plastic radial contact.
- The chimney OD (70.0) clears the well bore (70.4); the lip seal interferes by 0.4 mm.

Cartridge and basket:
- The cartridge hangs on its cap: the basket hooks onto the cap skirt with 0.25 mm radial clearance, and the frame sits 3.6 mm inside the basket wall [CAD v3].
- The lowest point of the cartridge (the comb ribs) is 3.65 mm above the tray top [CAD v3].
- Cartridge and basket come out together with a 20° turn and a straight pull; without the turn the ears hold [CAD v3].

Wheel and puck:
- The guard is 3 mm above the honeycomb [CAD v3]. It is specified at least 4.5 mm below the blade leading edges; CAD v3 has 3.8 mm, which still meets ISO 13857 (holes of 4 mm or less need 2 mm, K11). CAD to restore 4.5 mm or the lead to accept 3.8 mm.
- The wheel tip (r 40) to the struts (r 55.5) is 0.19 D. Leaning the struts along the swirl keeps them out of the 0.2 D zone at the rim plane.
- The wheel runs 1.09 mm from the deck [CAD v3], at the lead's 1 mm minimum; check it with the grommets sagging (lead 9.8).
- There is no line of sight from outside to the wheel for views more than about 15° above horizontal [CAD v3]; below that the interior is matte black.

Food headroom and pan fit (lead §8.1, 9.2):
- Tray underside above the pan-rim plane: **30.0 mm** on the 10 in seat (z −66), 37.0 mm on the 11 in, 37.4 mm on the 12 in and 37.9 mm on the 12.5 in seat [CAD v3].
- Glass underside above the 10 in plane: 52.2 mm at the basket edge (r 74), 49.1 mm at r 80, 43.3 mm at r 90, 37.9 mm at r 98, **36.5 mm at r 100** (top surface 40.2 mm). The 38 mm rule holds on the underside to about r 98 (Issue 8).
- Resting rim-down on a counter, the basket is at least 30 mm clear.

### 3.3 Flow areas and air velocities

Velocities are in m/s, except the media velocity, which is in cm/s. Hot-side velocities are at the local gas state (230 °C empty pan, 0.3 g/s water). Make-up velocities are at room air. *(est.)*

| Section | Area (cm²) | Low 3.0 | Medium 3.65 | Medium 4.0 | High 6.0 |
|---|---|---|---|---|---|
| Fresh-air inlet (shadow gap), r 61.5 | 25.1 | 1.16 | 1.41 | 1.54 | 2.28 |
| Under-deck channel at r 42 (5.8 mm) | 15.3 | 1.91 | 2.31 | 2.53 | 3.74 |
| Annulus, net | 13.2 | 2.22 | 2.69 | 2.94 | 4.35 |
| Slot inlet r 42 (6.5 mm) | 17.2 | 1.70 | 2.06 | 2.26 | 3.34 |
| Slot at the posts, r 58 (6.1 mm, net) | 21.3 | 1.37 | 1.66 | 1.82 | 2.69 |
| Slot exit r 74 (3.7 mm) = wall jet | 17.2 | 1.70 | 2.06 | 2.25 | 3.33 |
| Basket band, approach (gross, 11.5 mm) | 53.5 | 0.75 | 0.89 | 0.96 | 1.36 |
| Basket band, through holes (40 %) | 21.4 | 1.88 | 2.21 | 2.39 | 3.41 |
| Flame-trap mesh face | 53.0 | 0.76 | 0.89 | 0.97 | 1.38 |
| Down-gap, clear of the sleeve (2.9 mm), at its bottom | 13.2 | 2.26 | 2.66 | 2.87 | 4.10 |
| Dirty plenum entry, r 70 (4 mm) | 17.6 | 2.28 | 2.69 | 2.91 | 4.15 |
| Pleat mouths (Ø132 field 136.9 cm², 56 % open) | 76.6 | 0.52 | 0.62 | 0.67 | 0.95 |
| **Media (0.099 m² net), cm/s** | 993 | **4.04** | **4.77** | **5.15** | **7.35** |
| Under the chimney foot, r 33.5 (5.5 mm) | 11.6 | 2.57 | 3.03 | 3.28 | 4.68 |
| Honeycomb face Ø66 | 34.2 | 1.17 | 1.38 | 1.50 | 2.13 |
| Honeycomb channels (open area 69 %) | 23.7 | 1.69 | 1.99 | 2.16 | 3.07 |
| Inlet guard Ø74 (approach) | 43.0 | 0.93 | 1.10 | 1.19 | 1.70 |
| Fan eye Ø52 | 21.2 | 1.89 | 2.23 | 2.41 | 3.43 |
| Wheel exit, radial (π D2 b2) | 21.4 | 1.88 | 2.22 | 2.40 | 3.41 |
| Clean-air outlet (5 mm reveal, net of struts) | 17.4 | 2.31 | 2.72 | 2.94 | 4.20 |

K04's slot rule (3 m/s at Medium, ≤ 5 m/s at High) is met at the outlet with the 5 mm reveal. The 4.0 mm reveal drawn in CAD v3 (13.1 cm² net) would give 3.9 m/s at Medium 4.0 L/s (Issue 5).

---

## 4. Parts, mass, cost

### 4.1 Production part list

Masses are from CAD v3 (the run of 08:23 UTC, which carries the D3 cartridge and basket) *(est. until weighed)*. Prices are not repeated here: `docs/BOM_and_cost.md` section 4 is the costed BOM (lead 9.1). Price status there: recalled or unverified for every production line; none is quoted.

| # | Part | Material / grade | Process | Finish | Mass (g) |
|---|---|---|---|---|---|
| 1 | Dome glass, Ø280 × 3.0 mm, R 172, Ø92 hole | Soda-lime float, fully tempered (ASTM C1048 ≥ 69 MPa) | Cut, edge-grind, drill + polish hole, frit print, bend on a stock high-dome form, temper | Graphite ceramic frit bands | 541 |
| 2 | Stepped rim, 4 seats (r 126 to 165) | Platinum-cure silicone, heat-stabilised (≥ 250 °C intermittent), 55A | Compression mould, post-cure | Warm grey, matte | 94 |
| 2a | Rim trim band (baseline; omitted in the all-silicone fallback) | 304, 0.3 mm, 18 to 20 mm wide, about Ø300 | Roll, weld, brush #4; held by a rolled edge over a moulded bead, no adhesive (lead 9.8) | Brushed | 45 |
| 3 | Hub | PPS-GF40, food-contact grade | Injection, slides for the external thread | Black, as moulded | 34 |
| 4 | Clamp nut + 6 posts + locking tab | PPS-GF40 | Injection, unscrewing core | Black | 23 |
| 5 | Glass gaskets G1, G2 | LSR, platinum-cure, 50A, 1.5 to 2 mm (lead 9.8) | LSR moulding | | 11 (at 1.2 mm; +3 to 7 at 1.5 to 2 mm) |
| 6 | Basket cup, Ø148 | 304, 0.35 mm | Deep draw, pierce band, trim; then bead-blast, weld, electropolish, passivate (lead 9.8) | Bead-blasted, tea-strainer detailing | 55 |
| 7 | Flame-trap sleeve | 304 woven 40-mesh × 0.18 mm, 2 layers | Cut, roll, laser-weld inside the band | | 9 |
| 8 | **Cartridge** (fitted; consumable) | Cap + chimney PP-GF30; frame with combs PP-GF30 (flame-retardant or metal: open); F9/E10-low glass media + PET scrims; polyurethane or silicone potting ≥ 140 °C; 200 cpsi carbon honeycomb; LSR seals G4, G5; N42SH magnet | Filter OEM: pleat, comb, cut round, pot into the frame and to the cap skirt, insert honeycomb, 2K seals | Ember-orange cap | 83 |
| 9 | Puck deck + skirt + bellmouth + hooks | PBT-GF30 V-0 non-PFAS (PPS-GF40 if A3/S2 require); hooks black PPS | Injection | Hidden | 26 |
| 10 | Upper shell (skin, motor boss, struts, drop lip, reveal liners) | PBT-GF20 V-0 non-PFAS | Injection | Warm graphite VDI 24 to 27; struts matte black (Issue 13) | 41 |
| 11 | Head shell, neck, service top cap | PBT V-0 non-PFAS | Injection | Head warm graphite; neck black (Issue 13) | 19 |
| 12 | Halo light guide (three segments, opaque dividers) + floating cap | Opal light guide (material and flammability class open, lead 9.8); black dividers; PBT cap | Injection, polished tool | | 4 |
| 13 | Inlet guard + felt liners | 304 0.5 mm perforated; PET acoustic felt 3 mm | Pierce; die-cut | | 10 |
| 14 | Fan: Ø80 wheel + outer-rotor BLDC | Wheel PA66-GF30/PPS-GF30; SH magnets; 2 ball bearings, 150 °C non-PFAS grease | Fan OEM; balanced G2.5; 3 silicone grommets | | 32 |
| 15 | Cell pack | 18650 3.0 Ah, 75 °C discharge class (Samsung 30Q class); protection rated ≥ 5 A, 2.8 V UV, 4.25 V OV; resettable 72 to 77 °C TCO; NTC; 5 A fuse; keyed latching connector rated ≥ 3 A per contact, not JST-PH (lead 9.5, 9.6) | Pack house, UN 38.3 + IEC 62133-2 | Wrapped | 50 |
| 16 | PCBA | Ø66 4-layer in two halves [CAD v3]; MCU with 24 to 32 pins; load switch in the fan supply; 12 white + 6 amber + 3 red LEDs (lead 9.6). **Accelerometer not fitted** | SMT, conformal coat, flash, test | | 9 |
| 17 | Harness / FPC, glass-bead exhaust NTC, 170 °C NC thermostat, Hall, grommets, screws, inserts, USB-C receptacle, G3 | | Purchased | | 11 |
| 18 | Packaging: kraft box, pulp cradle (glass rim-supported), manual, 0.5 m USB-C cable | | | | (not in lid) |
| | **Total** | | | | **1,098** |

There is no check-skirt in the baseline (lead 9.2), so the D2 line for it is gone.

### 4.2 Mass budget

| Group | Mass (g) | Notes |
|---|---|---|
| Glass 3.0 mm, R 172, with frit | 541 | +36 g at 3.2 mm |
| Rim: silicone, 4 seats | 94 | [CAD v3] |
| Rim trim band, 304, 0.3 × 19 mm | 45 | [CAD v3]. Omitted in the all-silicone fallback |
| Hub 34 + nut 23 + gaskets 11 | 68 | Gaskets at 1.2 mm; the 1.5 to 2 mm of lead 9.8 add 3 to 7 g |
| **Dome assembly** | **748** | 703 g all-silicone. Dishwasher; with the basket, the dishwasher load is 812 g |
| Basket + sleeve, Ø148 | 64 | 0.35 mm 304 |
| Cartridge | 83 | Cap 19, chimney 8, honeycomb 26, frame + combs 9, mini-pleat pack 16, potting 5, seals under 1 [CAD v3]. This document's own estimate is 85 g (Appendix B) |
| Puck (shell 41, deck 26, wheel 14, motor 18, guard 8, felt 2, seal 2, harness and small parts not modelled 8) | 119 | |
| Grip head and neck (cell pack 50, PCB 9, shells and top cap 19, light guide + cap 4, USB-C 1) | 84 | |
| **Power puck (twists off)** | **202** | |
| **Complete lid** | **1,098** | Hard limit 1,100 g: **2 g of margin**. Lead §8.6 expected 1,050 to 1,090 g. Weight 10.8 N |
| All-silicone rim | 1,053 | |
| 3.2 mm glass with trim band | 1,134 | **Over the 1,100 g limit** |
| 3.2 mm glass, all-silicone | 1,089 | |

Glass and rim are 62 % of the lid. The thicker glass gaskets of lead 9.8 would take the baseline to 1,101 to 1,105 g, over the limit. The levers, in order of cost: the upper shell (41 g in CAD v3, against 24 g allocated in D2), the basket gauge and the cartridge cap wall (Issue 4).

**The light version (lead §8.6).** A moulded PPSU dome gives about 760 g complete. It is the route to a light version and stays a later option (lead D1). Show both to the founder.

### 4.3 Cost and price: summary of `docs/BOM_and_cost.md`

`docs/BOM_and_cost.md` is the cost authority (lead 9.1). This section only summarises it; read the numbers there, with their status words, before using them. All are estimates, not quotes. That document now prices the D3 parts with their CAD v3 masses: the flat mini-pleat cartridge with its frame and potting, the Ø148 basket, no check-skirt, the red LEDs, the load switch, the ≥ 3 A pack connector and a 24- to 32-pin MCU. It raises the lead's section-8 figure (about $48.5 / $37.3 / $33.0) by about $0.75 at 1k. The section-10 basket, cartridge, nozzle and puck are not yet costed (Issue 28).

| Quantity (`docs/BOM_and_cost.md`, D3 parts) | 1k units | 5k units | 10k units | 10k after cost-down |
|---|---|---|---|---|
| Ex-works per lid | $49.26 | $37.90 | $33.58 | $30.42 |
| Landed, 25 % tariff (the floor for a China-made first run; tariff unverified) | $69.60 | $52.08 | $45.97 | $42.02 |
| Landed, 10 % tariff (policy-change case only) | $60.73 | $44.93 | $39.47 | $36.00 |
| Delivered (landed + fulfilment + 4 % reserve), 25 % | $88.62 | $70.40 | $64.05 | $59.94 |

- **Tooling:** about $94,000 (±30 %). All one-time costs to first production, contract-manufacturer route: about $202k.
- **Contribution per backer** at 5k units and the 25 % tariff: $3.07 at $79, $11.02 at $89, $18.97 at $99. At 1k units: −$15.16 at $79, −$7.21 at $89, $0.74 at $99.
- **Campaign size:** about 9,575 backers at $89 or 7,225 at $99 to fund delivery, with organic-led marketing. The best campaign in the category reached 3,153 backers (AirHood; R01, R02).
- **Cartridge:** the flat disc builds up to a factory price of $2.83 / $2.00 at the 1k / 10k tiers, landed $3.67 / $2.63 [unverified]. That misses R10. The filter-OEM quote replaces it.

**Price (lead D8, closed).**

| Item | Price |
|---|---|
| Retail (MSRP) | **$99** |
| Launch price (Kickstarter) | **$89** |
| Limited early-bird | **$79**, about 300 units, treated as a marketing cost |
| $49 and $69 tiers | Dropped |
| Cartridge | **$9.99** each; **$24.99** for three |

**Read this plainly: $79 does not carry the landed cost at 1k to 5k units.**
- At 1k units even $89 and $99 barely cover each unit's own cost. At 5k units they leave about $11 and $19 per backer.
- Every $79 early-bird unit loses money at 1k units; it is a marketing cost, capped at about 300 units.
- The price plan closes only with volume, the cost-down and a tariff check by a customs broker. K12 recommended a higher MSRP ($129 for a leaner design, $149 for the base architecture); the lead chose $99.
- Cartridges at $9.99, or $24.99 for three, cost the user $0.28 to $0.33 per cook at about 30 cooks. That fits R02's $25 to $50 a year up to about three cooks a week; at four a week it is about $58 a year (`docs/BOM_and_cost.md` section 8).

### 4.4 Prototype parts (founder-buildable)

**Path (lead §7, 9.7):** Gate 0 (filter rig with the Delta bench blower and your V1 blower) → Rev A (works-like mule, metal basting-cover dome) → Rev B (looks-like, works-like: clear polycarbonate dome, printed puck) → tempered-glass samples from the lid factories.

**Budget.** Plan cash on the line-by-line lists in `docs/BOM_and_cost.md` section 3: **$660 for Gate 0, $1,014 for Rev A and $2,949 for Rev B, $4,623 in all** (required items, including about $738 of import duty and handling and $635 of reusable instruments, tools and safety gear), plus $597 of optional extras. The Delta bench blower (about $35 [unverified]) is in the Gate 0 total (lead 9.7). Borrow instruments from the makerspace where you can.

Price tags: [WEB Pxx] seen on the web in that report; [recalled]; [unverified].

**Prototype fans (lead D6, 9.7).** Reach on the D3 stack at full speed *(est., fan curves of P01 and K04)*:

| Order | Fan | Where it goes | What it can do on the D3 stack | Price |
|---|---|---|---|---|
| (a) | **Your V1 blower** | Gate 0 bench: filter rig and cold system curve | Advertised 12 V, 3 W, 3,300 rpm, 18.5 CFM, 121 Pa shut-off, 48 dBA. P01 infers a 97 × 33 mm-class blower [EST]: measure its frame and wheel and read its label. About 3.9 L/s through the full cold stack, 2.55 L/s hot: the Low and Medium cold-equivalent points, **not High** | $0 (owned) |
| (b) | **Delta BFB1012VH-AF00** bench blower: **required** (lead 9.7) | Gate 0 filter rig | 97 × 33 mm, 486 Pa shut-off, 18 W, 60 dBA [WEB P01]. About 9.2 L/s cold and 7.55 L/s hot: reaches High | Price not seen; about $35 [unverified] |
| (c) | **Same Sky CBM-7530BF-150-493-22** (PWM + tach). If not stocked: -150-493-20 or -140-454-20 | Rev A puck, on a printed adapter deck on the production interface | 12 V, 5,000 rpm, 17.82 CFM, 256 Pa shut-off, 53.5 dBA rated, −10 to 70 °C [WEB P01]. About 5.25 L/s cold and 3.9 L/s hot: Low and the 3.65 L/s Medium, **not High**. Rated 70 °C, below the 73 to 78 °C exhaust over a 230 °C pan: treat it as a consumable mule fan, keep hot runs short, electric/induction only (Issue 18) | -150-493-20: SGD 29.74 (about $23) for 1, SGD 18.55 (about $14) at 200 [WEB P01]. -140-454-20: $13.39 [WEB P01] |
| (d) | **Rev B: printed Ø80 backward-curved wheel on a small outrunner motor with a sensorless ESC** (the planned route, lead 9.7) | Rev B puck | The production-like wheel; should reach High (not measured). Drive: a hobby 2212-class 920 KV outrunner with a 30 A sensorless ESC, $66.86 for four sets on eBay [WEB P01 §3.6] (BOM RB-20). It is larger than the production motor, and its six-step drive whines, so use it for flow, pressure and heat, not for the noise sign-off. **Fallback:** a taller swap-in cap (+14 mm) that takes the 7530, so Rev B never waits on the wheel | Wheel print (high-temp SLA, or MJF PA12-GF at JLC3DP) $10 to 40 [recalled, P04]. The Nidec 24H motor ($13.49 to 18.81, surplus [WEB P01]) stays a bench option for spinning the wheel |

The hot-wire anemometer is optional (lead 9.7).

**What D3 changes in the shopping lists.**
- **Basket:** SendCutSend 0.76 mm 304 Ø148 tray disc and an 11.5 mm perforated band under a plain 3 mm band (0.76 mm is the thinnest 304 they stock) [WEB P04]; 40 × 40 mesh 304 cloth, Alcobra $13.62 to 37.48 or McMaster [WEB P04]. The web-confirmed cloth has 0.010 in wire and a 0.38 mm opening (P04), a little finer than the production 0.455 mm; that is fine for the prototype. Join the band with RTV108 [WEB P04, price recalled]; let it cure, then bake 2 h at 120 to 150 °C before cooking under it (K09).
- **Cartridges (×4 or more):** cut Ø132 discs from an off-the-shelf mini-pleat panel filter with 10 to 12 mm pleats (lead 9.2; no listing has been web-checked [unverified]). Pot each disc into a printed Ø140 ring and to a printed cap and chimney with a **neutral-cure** (alkoxy or oxime) high-temperature RTV silicone; check the cure type and the temperature rating on the datasheet (RTV108 is believed to be acetoxy-cure, which K06 rules out for potting filter media). Cure 24 to 48 h, then bake 2 h at 60 to 70 °C (K06). A cut panel's media may be a charged synthetic, not glass: use these discs for fit, flow and pressure tests, and the glass sheet samples of F1 for efficiency. Honeycomb samples 200 and 300 cpsi (Alibaba 100 × 100 × 50, about $3 to 10 [unverified]) core-drilled to Ø66. No hand-pleated radial star is needed. Buy panels with a face of at least 146 × 146 mm, so the same panels also give the section-10 disc (Ø138 field in a Ø146 frame).
- **Dome mule (Rev A):** 12 in stainless basting cover ($9.50 to 25.97 [WEB P04]) or 13 in aluminium wok cover; **3-5/8 in (92 mm) bi-metal hole saw**; a universal silicone-rim glass lid as the donor rim for trials [WEB P04]. The donor lids seen fit 10 to 12 in pans; test the 12.5 in seat with a cast or printed silicone rim ring (lead 9.7).
- **Printed parts:** hub, nut, deck, puck, grip head, cap, chimney and frame ring in PA-CF / PPS-CF (own print, annealed) or MJF PA12-GF [WEB P04]. Plain PA12 (HDT about 95 °C at 1.82 MPa) only above the glass; the nut, the cap and anything in the hot dome air in PPS-CF or PA12-GF40 (P04).
- **Electronics (P03 stack; Rev B runs tethered from the Rev A electronics box until the in-head board arrives, lead 9.7):**
  - Cell: a flat-top Samsung 30Q with a separate 1S protection board rated 5 A or more, because a protected 30Q was not found for sale (P03; lead 9.5). A protected Samsung 35E ($11.99 [WEB P03]) is for **cold bench work only**: it is rated to 60 °C on discharge and 45 °C on charge.
  - Keystone 1043 holder ($2.90 [WEB P03]). Check that the cell and its protection fit.
  - Adafruit bq24074 charger #4755 ($14.95 [WEB P03]); Pololu U3V70F12 ($22.95 [WEB P03]) for the 12 V 7530; U3V70F5 for 5 V (about $20 to 23 [recalled, P03]); Seeed XIAO RP2040 (about $5.40 [WEB P03]).
  - If the Pololu boost passes the cell voltage through when disabled, add a high-side P-MOSFET switch in its supply so "off" is a true off (lead 9.6; `docs/electronics.md` A9).
  - Glass-bead NTC ATH10K1R25 [WEB P03] for the exhaust, plus 2 × 10 k NTC; Bourns SC72AAA resettable TCO [WEB P03; price recalled]; a 5 A fast blade fuse in an inline holder within 50 mm of the cell's positive terminal (lead 9.5; the 7530 draws up to about 3.4 A near full speed, too close to a 4 A fuse, `docs/electronics.md` A7); Hall sensor + N42SH magnets.
  - Pack-side connectors rated 3 A or more per contact (not JST-PH; lead 9.6).
  - Light ring: Adafruit NeoPixel 24-pixel ring, 65.5 mm OD, $16.95 (RGB) or $19.95 (RGBW) [WEB P03]: 8 pixels per segment (lead 9.6). Print the dividers black. Cap the brightness at about 10 % in firmware: a 24-ring at full white can pull about 1.4 A (P03).
  - 16 mm momentary button [WEB P03].
  - **No TP4056/DW01 or MT3608 boards** (5.3.3).

**SAFETY: lithium cell, on the bench and in the mule (K08 §8.7, lead 9.5).**
- Run every new thermal situation (gas, fan-off) with the dummy aluminium cell first. Never use a dead or discharged Li-ion cell as a dummy.
- **Abort any live-cell test at 55 °C** (lead 9.5).
- Never connect a bare, unprotected cell straight to the boost. Use the protection board rated 5 A or more.
- Fit the 5 A fuse (within 50 mm of the cell's positive terminal) and the 72 °C TCO in series from the very first power-up. If the fuse opens without a fault, never fit a bigger one: find out why.
- Do not solder to the cell. Use the holder. Keep the cell's wrap intact: no sharp printed ribs or screws that can reach it.
- Check polarity before inserting the cell.
- Use silicone-insulated wire near the lid. PVC softens at 80 to 105 °C.
- Charge on a tile or metal tray, away from the stove, never unattended, never on or in a warm lid.
- Never charge a cell that is below 2.5 V, above 43 °C, dented, or has a damaged wrap. Take it to a battery drop-off point.
- Keep the cell out of the hot path: on the bench, the electronics sit beside the dome, not on it.
- If a cell gets hot, swells, hisses or smokes: unplug the charger. If it is safe to do so, lift it with tongs (never bare hands) into a metal pot with a lid and take it outdoors. Do not breathe the fumes; ventilate the room. For a burning lithium-ion cell, plenty of water is acceptable to cool it (K08). Keep a fire blanket and an extinguisher at hand. Never use water on burning oil.

**SAFETY: cutting.** Support the basting cover on a wooden backing block shaped to its crown and clamp both; thin stainless chatters and grabs if it is unsupported (K10). Run the hole saw slowly with cutting oil, wear eye protection and gloves, and deburr the edge: cut stainless is sharp. Never drill, cut or grind tempered glass. Cutting glass-fibre media and carbon honeycomb makes dust: cut outdoors or under extraction, with a dust mask and gloves.

**Rev B looks-like, works-like (weeks 4 to 8).**
- 12 in clear PC dome (LightBulbSurplus 12013-CL, $96.61 [WEB P04]) with a 92 mm hole. Cut the hole with a hole saw at low speed, the dome supported on a backing buck. **Never laser-cut PC**: it chars and gives off toxic fumes, and most makerspaces ban it in their lasers (K10). With the fan on over a 230 °C pan, the older-geometry CFD, where the air-wash works, puts the hottest point of a dome at about 85 to 93 °C [CFD]. The final-geometry CFD, where it short-circuits, puts the glass at 103 °C mean and 118 °C maximum inside. So the first hot run on the PC dome uses a 180 °C pan with thermocouples on the dome near the hub, at mid-radius and at the edge; go to 230 °C only if the PC stays below 100 °C, and stop if it passes 110 °C anywhere (`docs/build_and_test_plan.md` section 1).
- Rim from a donor universal lid, all-silicone (lead §8.4); a cast or printed ring for the 12.5 in seat.
- Dyed MJF puck and grip head in the floating-disc form at the section-8 heights, black printed neck; the printed wheel on an outrunner (or the 7530 under the taller cap); electronics tethered from the Rev A box until the JLC-assembled in-head board (×5) arrives; SendCutSend Ø148 basket.
- Custom cartridge samples from a filter OEM. P02 shows OEM filter and carbon cartridges at an MOQ of about 100 [WEB P02]; the flat mini-pleat disc needs its own quote.

**SAFETY: the clear PC dome (K10).** Fan-on use only. Induction or electric hobs only, never gas. Pan at 230 °C or below. Never unattended. With the fan off it reaches 120 to 140 °C and will sag. If the fan stops for any reason, turn off the heat and lift the lid off with oven gloves; after a fire stop or a flame, turn off the heat and leave the lid on. The fan-off test S2 is never run on it: use the metal mule dome (9.4). The fire test S3 is a lab test, never at home (9.3). Clean with water and mild soap only: alcohol and some degreasers craze PC. PC hazes with repeated steam, so expect it to wear out. For hero video of a real sear, use a glass sample.

**Then: tempered-glass samples** (ordered in week 0, tested after Rev B).
- 5 to 10 samples, Ø280 × 3.0 mm (3.2 mm only for comparison: with the trim band it breaks the mass limit), R 172 or a stock 62 to 68 mm-rise form, with a Ø92 hole, from two lid factories: about $10 to 30 each + $100 to 300 set-up + courier (K10 [recalled]; P04).
- **SAFETY: glass.** Wear cut-resistant gloves and eye protection when handling samples. Inspect the edge and the hole for chips before any heating. Run the thermal-shock and fragmentation tests (S4) behind a shield.

---

## 5. Fan, filter and electronics

### 5.1 Fan

**Production choice (lead D6): custom scroll-less backward-curved motorised impeller (K04 rank 1), Ø80 mm, in filtered air only, from a fan OEM.**
- **Wheel geometry.** D2 80 mm, D1 54 mm, eye Ø52 with a stationary bellmouth (R6 lip, 2.5 mm overlap). Running gap to the bellmouth and deck ≥ 1 mm, allowing for grommet sag (lead 9.8). b1 10 → b2 8.5 mm. 40° backward exit angle, single circular-arc blades 1.0 mm thick, closed shroud.
- **Blade count.** 11 blades with ±4° modulated spacing in production; 7 on the printed prototype. With 8 struts the spinning modes are |m| = 3 (11 blades) or 1, cut off below 1.1 kHz (7 blades) (K04 §11.4).
- **Motor.** Outer-rotor 3-phase BLDC nested in the hub, wound for the 5 V rail, sensorless sinusoidal/FOC drive with PWM above 25 kHz. Ball bearings with high-temperature non-PFAS grease, SH magnets.
- **Rating.** 120 °C continuous for the motor and wheel (lead 9.4), 150 °C survival.
- **Mounting.** 3 silicone grommets, 30A, mount natural frequency ≤ 20 Hz, soft in shear. Balance G2.5 (0.12 g·mm).
- **Fan RFQ acceptance** at the D3 duty, with the same margins as D2 (about +6 % rpm and +13 % power on the duty point; D2 values in brackets):
  - ≥ 113 Pa at 5.1 L/s and 0.98 kg/m³ (Medium 4.0 L/s, clean, hot), at ≤ 4,850 rpm and ≤ 2.8 W electrical (D2: 110 Pa at 5.2 L/s).
  - ≥ 232 Pa at 7.3 L/s at ≤ 6,900 rpm (High, media ×1.6) (D2: 230 Pa at 7.4 L/s, 6,850 rpm).
  - ≥ 257 Pa at 7.9 L/s and 0.93 kg/m³ at ≤ 7,300 rpm (High on gas, media ×1.6); maximum speed 7,400 rpm (D2: 262 Pa at 8.1 L/s).
  - Bare noise at 1 m: **≤ 45 dBA at 101 Pa and 4.7 L/s** (the 3.65 L/s set-point): must. ≤ 45 dBA at the first point: goal.

**Operating points.** The curve is K04's 82 mm design target scaled to 80 mm; it is a target, not data. D3 geometry, clean cartridge, 230 °C pan unless stated. *(est.)*

| Case | Hot flow L/s | Δp (Pa) | rpm | Tip m/s | ψ = Δp/ρu² | Air W | Fan electrical W (24 % wire-to-air) | Cell A | Blade-pass Hz (11 / 7 blades) |
|---|---|---|---|---|---|---|---|---|---|
| Low 3.0 | 4.02 | 81 | 3,830 | 16.0 | 0.33 | 0.33 | 1.45 | 0.49 | 701 / 446 |
| **Medium, set-point 3.65** | **4.73** | **101** | **4,320** | 18.1 | 0.32 | 0.48 | **2.10** | 0.68 | 791 / 504 |
| **Medium 4.0** | **5.12** | **113** | **4,580** | 19.2 | 0.31 | 0.58 | **2.50** | 0.81 | 839 / 534 |
| High 6.0 | 7.29 | 189 | 6,050 | 25.3 | 0.29 | 1.38 | 5.85 | 1.84 | 1,109 / 706 |
| Medium 3.65, loaded (media ×1.6) | 4.73 | 129 | 4,720 | 19.8 | 0.34 | 0.61 | 2.65 | 0.85 | |
| Medium 4.0, loaded (media ×1.6) | 5.12 | 143 | 4,980 | 20.9 | 0.34 | 0.73 | 3.15 | 1.01 | |
| High, loaded (media ×1.6) | 7.29 | 232 | 6,480 | 27.1 | 0.31 | 1.69 | 7.14 | 2.24 | |
| Low, filter due (media ×2), flow held | 4.02 | 121 | 4,470 | 18.7 | 0.36 | 0.49 | 2.12 | 0.69 | |
| Medium 3.65, filter due, flow held | 4.73 | 148 | 4,970 | 20.8 | 0.35 | 0.70 | 3.02 | 0.97 | |
| Medium 3.65 at its 4,690 rpm speed cap, filter due: 3.29 L/s | 4.33 | 133 | 4,690 | 19.6 | 0.36 | 0.57 | 2.49 | 0.81 | |
| Medium 4.0, filter due, flow held | 5.12 | 163 | 5,240 | 21.9 | 0.35 | 0.83 | 3.58 | 1.14 | |
| Medium 4.0 at a 4,930 rpm speed cap, filter due: 3.6 L/s | 4.68 | 146 | 4,930 | 20.7 | 0.35 | 0.68 | 2.94 | 0.95 | |
| High, filter due, flow held | 7.29 | 260 | 6,750 | 28.3 | 0.32 | 1.90 | 8.00 (at the 8 W derating limit) | 2.51 | |
| Medium 4.0, gas (45 °C make-up assumed) | 5.56 | 126 | 5,010 | 21.0 | 0.32 | 0.70 | 3.01 | 0.96 | |
| High, gas, loaded | 7.92 | 257 | 7,090 | 29.7 | 0.31 | 2.04 | 8.59 | 3.3 at 3.0 V, unconstrained; the 8 W derating limit caps it (5.3.4) | |

**Prototype route (lead D6, 9.7).** (a) V1 blower and the Delta BFB1012VH on the bench; (b) CBM-7530BF-150 in the Rev A puck; (c) Rev B: the printed Ø80 wheel on a small outrunner with a sensorless ESC, with a taller cap for the 7530 as the fallback. Details and limits in 4.4. Only the Delta and the printed wheel can reach High.

**Fallback.** If the custom-fan RFQ fails: a 97 × 33 catalog blower (Delta BFB1012L/M class [WEB P01]) in a Ø135 puck, at about +95 g, +12 mm diameter and long distributor lead times. At 1,098 g this would break the 1,100 g limit.

### 5.2 Filter cartridge

**Stage 1: grease and flame (washable, basket).**
- Side-entry perforated band, 11.5 mm tall (z −22.5 to −34), about 40 % open, 2.4 m/s through the holes at 4.0 L/s. A plain 3 mm band above it and the cap skirt keep it away from the slot exit.
- Behind it, 2 × 40-mesh 304 (0.455 mm aperture, below the about 0.9 mm MESG of hexane-type vapours, K06 §A4). This is a flame barrier for a clean, cool mesh and a brief flare only; it is never claimed as such in customer copy (K11).
- **The U-turn.** The gas goes down the 3.6 mm gap round the frame and turns sharply inward under it into the dirty plenum (lead 9.2). Heavy droplets cannot follow the turn and land on the tray. No efficiency is credited to it.
- The flat tray with its 2 mm lip is the radiation shield (K09: a solid tray cuts the radiant load on the filter 4 to 13 times) and the drip catch.

**Stage 2: particulate (consumable).** One flat round mini-pleat pack, flow upward through it (lead D3: F9/E10-low glass, confirmed at gate F1; lead 9.2 geometry).

| Property | Value |
|---|---|
| Pleat pack | Flat, round, straight parallel pleats. Pleat field Ø132 in a Ø140 frame; pleat depth 10 mm (z −21 to −31); pitch 2.5 mm, about 53 pleats across the field; pleat mouths 1.4 mm. Area 0.110 m² gross, **0.099 m² net** (90 % usable after the comb bars, the folds and the potted ends; assumed). CAD v3 models 990 cm² |
| Pleat spacing | Moulded combs in the frame; no hot-melt beads (lead 9.2) |
| Seal | The pack perimeter is potted to the cap skirt with polyurethane or silicone rated 140 °C or more: the factory dirty/clean seal (lead 9.2) |
| Media | Wet-laid glass microfibre, **F9/E10-low grade**: flat-sheet Δp 40 to 50 Pa at 5.3 cm/s, MPPS ≥ 70 % mechanical. Laminated between two PET spunbond scrims (fibre containment, K09; total 0.55 mm). The lower scrim faces the dirty air and is sacrificial for grease |
| Flow and grease | Up-flow: the dirty face is the underside. Grease collects on the underside of the media and drips onto the tray (lead 9.2) |
| Why mechanical | Oil and heat cannot discharge it; it is rated to 120 °C or more (binder-limited) |
| Pressure at Medium 4.0 *(est.)* | Media 50 Pa + pleat channels 4 Pa (channel factor 1.08 clean, 1.04 at media ×2). The short pleats are the gain over D2's radial pack (49 + 20 Pa) |
| Efficiency *(est.)* | MPPS 70 % at 5.2 cm/s (model, glass quality factor 0.026 Pa⁻¹). Honest band with the K06-audit quality factor 0.015 to 0.03 Pa⁻¹: **50 to 75 % at MPPS, 65 to 85 % by smoke mass per pass**, and it does not decay with oil |
| Room level *(est.)* | Room sees about (1 − capture × η), about 20 to 35 % of an open pan's smoke while the lid is down (before deposition credit). Lid-lifts are extra |
| Prototype | Discs cut from an off-the-shelf mini-pleat panel (10 to 12 mm pleats) and potted into a printed ring (lead 9.2; 4.4) |

**Stage 3: carbon (consumable, same part; lead D4).** Extruded activated-carbon honeycomb, coconut-shell base, 200 cpsi, Ø66 × 22 mm, in the chimney.

| Property | Value |
|---|---|
| Mass | 26 g block (0.35 g/cm³ grade; carbon fraction to be certified) |
| Δp | 14.7 Pa at 4.0 L/s, 13.4 Pa at 3.65 L/s (laminar channels) |
| Channel residence / empty-bed contact time | 10.2 / 14.7 ms at 4.0 L/s; 11.0 / 15.9 ms at 3.65 L/s (Low: 13.0 / 18.7 ms), against 3 to 6 ms in the category |
| Initial single-pass, well-adsorbed probe *(est.)* | NTU 0.66 → **48 % at 4.0 L/s**, 51 % at 3.65 L/s, 58 % at Low, 36 % at High. Sh 3.5 laminar estimate: an upper-bound style figure that ignores competitive and humidity effects. Customer-facing: "about half per pass" (lead §6) |
| Relative humidity at the carbon | About 30 % at Medium (6.3; no water loading) |
| Option for weak species | A 6 mm acid-impregnated (amines) or KMnO₄-alumina (aldehydes) honeycomb slice; add a downstream scrim if KMnO₄ is used (dust). Decide on the F2 odour panel |

**Life *(est.)*.**
- **Particulate.** K06 holding capacity 15 to 30 g/m² to Δp doubling (LOW) × 0.099 m² = 1.5 to 3.0 g. Area-scaled from K06's 15 to 30 cooks at 0.08 m², that is **19 to 37 cooks**. Up-flow lets grease drain off the dirty face, which may help; it is not credited. F3 measures it.
- **Carbon.** Wheeler-Jonas at 5 to 10 % working capacity on about 21 g of carbon: **18 to 36 cooks**.
- **Rating.** "About 30 cooks, or when the ring pulses amber." The signal is resistance-based (5.3.4) with a weighted fan-hour backup.

**Cartridge construction (bypass-free by design).**
- The cap (slot floor), the chimney and the perimeter potting of the pack to the cap skirt form the whole boundary between dirty and clean air. There is no field seal on that boundary.
- The two field seals are both benign if they leak:
  - **G4**, the chimney lip in the well bore, separates make-up from clean air.
  - **G5**, the LSR bead on the cap skirt where the basket hooks on, separates dome air from the down-gap. A leak there only bypasses the band and flame trap, not the filters.
- 3 bayonet ears on the chimney base engage L-slots in the well bore, with a 1.5 mm ramp pulling the cap up onto the nut's six posts at r 58.
- The cartridge hangs on its cap; the basket hooks onto the cap skirt.
- An N42SH magnet in the chimney rim drives the Hall interlock in the puck.
- Whether the frame must be flame-retardant or metal is open (lead 9.8; Issue 13).

### 5.3 Power and electronics

#### 5.3.1 Production architecture

One Ø66 4-layer board in the grip head (in two halves beside the cell in CAD v3); an FPC through the neck to the puck (3 motor phases, Hall, exhaust NTC, thermostat loop).

| Block | Choice | Why |
|---|---|---|
| Cell | 1 × 18650, 3.0 Ah, 10.8 Wh, discharge rated to 75 °C (30Q class; lead D7, 9.5) | Steel can, CID, vent (lead note 6). The 35E is only 60 °C (P03). Stays in the coolest place, the grip head (K09: never above 46 °C on electric) |
| Pack protection | Protection circuit with OC trip ≥ 5 A, UV 2.8 V, OV 4.25 V (a flat-top cell plus a separate 1S protection board if no protected 30Q can be bought, lead 9.5); **resettable 72 to 77 °C TCO** (Bourns SC72/SC77 class) taped to the cell; 5 A fuse inside the wrap; NTC; keyed, latching connector rated **≥ 3 A per contact, not JST-PH** (lead 9.6) | The DW01 + single-8205A combination trips at 3.0 to 3.6 A (P03); the derated worst-case draw is about 2.6 A. A one-shot fuse would die in one fan-off steam event (K11). JST-PH is a 2 A-per-contact family (K08) |
| Charger | TI BQ24075 (power path, hardware NTC window, safety timer), 1.0 A; firmware allows charging only at 5 to 43 °C and stops at 4.10 V (lead 9.5) | $0.5; hardware temperature window (K08, K11) |
| USB-C | 5 V sink, 2 × 5.1 kΩ on CC, TVS ≥ 20 V standoff, sealed receptacle (at the back of the neck in CAD v3) | No PD, no adapter in the box |
| Fan rail | TI TPS61022 synchronous boost to 5 V (6.5 A minimum valley limit, P03), then a **load switch** driven by the hardware interlock chain: MCU enable **and** charger PGOOD (no fan on USB) **and** the Hall cartridge interlock (lead 9.6) | Regulated rail = constant fan performance across state of charge. The load switch makes "off" a true off, because a boost in shutdown may pass the cell voltage and the driver runs from about 2 V (`docs/electronics.md` B2.4) |
| Motor drive | Sensorless sinusoidal/FOC 3-phase driver for 5 V (TI DRV10964 / MCF8315 class), speed loop on the FG signal | Quiet commutation (K04 §11.8) |
| MCU | A 24- to 32-pin part (lead 9.6), Arduino-programmable for the founder, with EEPROM for the counters. The ATtiny3217 (24 pins) is at the bottom of that range and its I/O is already full (`docs/electronics.md` issue 10); choose at schematic capture | About 22 to 24 signals with red LEDs, the board NTC and fan current sense |
| Sensors | Glass-bead exhaust NTC (−40 to 270 °C) in the clean plenum under the guard; cell NTC; board NTC; Hall on the deck | **No accelerometer in the baseline** (lead §3). A LIS2DH12-class footprint may stay on the board as a do-not-fit option |
| Fire cut | **NC bimetal thermostat, 170 °C (provisional)**, on the guard ring, in series with the 5 V motor supply | Works with the MCU erased. K11: at least 25 K above the measured gas maximum; set after test A3 |
| UI | Floating cap → snap dome; three-segment halo with **12 white + 6 amber + 3 red LEDs** (4 + 2 + 1 per segment; lead 9.6); optional mutable piezo. No dead-front icons: the ring's colours carry the battery and filter states | Lead §3; K14 states: colour plus count or motion, ≤ 2 Hz |
| Not fitted | Radio, ionizer, UV, coin cell, PFAS coatings, accelerometer, dead-front icons | K11 "keep it dumb"; lead §3, 9.6 |

The PCB is conformally coated (acrylic or silicone, not fluorinated). Spacing is ≥ 1 mm between battery-positive and ground copper, and at least 1 mm of insulation gap between the cell and the PCB (lead 9.5; 1.15 mm in CAD v3). Sleep current is ≤ 15 µA, and the unit has a ship mode.

#### 5.3.2 Protection chain (hardware first)

Each layer works with the MCU erased:
1. Cell CID and vent.
2. Protection circuit (≥ 5 A).
3. 5 A fuse.
4. Charger NTC window and timer.
5. Resettable 72 to 77 °C TCO.
6. 170 °C motor-supply thermostat.
7. Load switch in the fan supply, opened by VBUS/PGOOD (no fan on USB) (lead 9.6).
8. Hall cartridge interlock on the same load switch and the driver enable.
9. Fixed perforated guard: the finger test passes with the puck removed, with no switch needed (K11 §12.4).

The MCU adds the firmware layer in 5.3.4: the exhaust step-up, run-on, guardian, fire-stop latch, sensor-fault rule, cell cut-offs, derating and warnings.

#### 5.3.3 Prototype electronics

Use the P03 stack in 4.4. Bench first on a 12 V adapter, then on the cell.

- **No TP4056/DW01 modules.** They trip at 3.0 to 3.6 A. The prototype's 7530 on its 12 V boost draws up to about 3.4 A from the cell near full speed (`docs/electronics.md` A6); the production fan at loaded High draws about 2.2 to 2.5 A.
- **No MT3608.** It is limited to about 3.6 W at 12 V.
- **True off.** If the Pololu boost passes the cell voltage when its EN is low, add a high-side P-MOSFET switch in its supply, driven by the interlock node (lead 9.6). The leak check in `docs/electronics.md` (A9, stage 5) must pass before any cooking test.
- **Cell.** A flat-top 30Q with a 1S protection board rated 5 A or more (lead 9.5). Dummy-cell thermal tests first; live-cell tests abort at 55 °C.
- **Rev B** runs tethered from the Rev A electronics box until the in-head board arrives (lead 9.7).
- About 25 solder joints, all through-hole or wire-to-pad.
- Follow the lithium SAFETY list in 4.4 from the first power-up.

#### 5.3.4 Controls and firmware behaviour (lead §3, 9.4 to 9.6)

**What the user does.** One push button: the flush floating cap on top of the grip head. Nothing rotates. There is no user-visible Auto mode.

| Fan state | Short press (released within 1 s) | Hold 1 s |
|---|---|---|
| Off (asleep) | On at **Medium** | Nothing |
| Running at Low, Medium or High | Next speed: Medium → High → Low → Medium, stepping from the speed the ring shows | **Off**. Run-on starts if the lid is hot |
| Run-on or guardian (fan cooling a hot lid) | On at Medium | Nothing: run-on finishes by itself |
| Exhaust-sensor fault (fan at High, red blink) | Nothing: the fan stays at High | **Off** (lead 9.4) |
| Fire stop (latched) | Nothing until the exhaust is below 60 °C; then on at Medium | Nothing |
| Charging (cable in) | Nothing: the fan is off in hardware while VBUS is present | Nothing |
| No cartridge | Nothing: the fan is locked out in hardware | Nothing |

- The button is debounced (about 30 ms). A short press acts on release. "Off" acts as soon as the hold reaches 1 s; the release that follows is ignored. A press held longer than 1 s from "off" does nothing, so a cap held down (for example by an inverted lid resting on its head) never starts the fan.
- **Safe default on power-up or reset:** the fan starts off and the unit goes to Asleep, unless the fire-stop flag is set (below).
- **New-cartridge reset (K14 §5).** After the puck is refitted on a cartridge, the ring makes one white sweep and then one amber segment glows for 10 s. Hold the cap for 5 s inside that window to reset the cartridge counter *(pattern proposed; confirm in U1)*. Outside the window a 5 s hold does nothing, so a resting lid cannot reset it.
- With the user-visible charge used up, a press shows the red low-battery blink and the fan does not start. The protected reserve is kept for run-on and guardian.

**Protective behaviour: automatic and silent.** The user does not switch it and gets no extra signal. Protection sets a minimum speed (a floor); the fan runs at the higher of the user's choice and the floor. The ring always shows the speed actually running. All thresholds are provisional until test A3.

| Protection | Trigger | Action | Ends |
|---|---|---|---|
| Hot-exhaust step-up (lead 9.4) | Exhaust NTC above **85 °C** for 60 s | One step above the user's choice (Low → Medium, Medium → High); High at most; one step only | Exhaust below 82 °C (3 K hysteresis), after at least 30 s stepped up: back to the user's choice. A rate-of-rise trigger is not used: without an arming temperature it would fire at every warm-up. A3 logs dT/dt to decide whether one is worth adding (Issue 29) |
| Run-on | Hold-to-off while the exhaust is at or above 45 °C | Fan at Low (or the floor, if higher); slow-breathing ring | Exhaust below 45 °C, or after 10 min (15 min if it was above 60 °C at "off"). Kept short: a long run-on desorbs odour from used carbon (K06). The run-on is how the lid handles fan-off heat soak now that the check-skirt is gone (lead 9.2) |
| Guardian | Asleep, cartridge present; exhaust NTC (sampled every 8 s) above 50 °C or rising fast (prototype placeholder: 0.5 K/s for 20 s above 40 °C; the rate is still to be set, Issue 19) | Fan at Low; slow-breathing ring. May draw on the **protected 15 % reserve** (1.6 Wh, about 56 min of Low) | As run-on |
| Fire stop (lead 9.4) | Exhaust above **150 °C** (provisional level), or rising faster than 5 K/s (over 2 s) with the **rate-of-rise trip armed only above 120 °C**. Both are set from the gas-stove test (A3). The prototype firmware also treats an exhaust sensor that goes open or short while it last read above 120 °C as a fire (burnt leads; Issue 29) | Fan stops and latches; all three segments blink red at 2 Hz; optional piezo | Exhaust below 60 °C and a button press, and nothing else. Hardware backstop: the 170 °C thermostat opens the motor supply |
| Exhaust-sensor fault (lead 9.4) | Exhaust NTC open or short (below 120 °C) | Fan goes to **High**, or to the highest speed the battery derating allows; the ring blinks red; the user can still switch off. From asleep, a press starts the fan at High with the red blink; the guardian cannot work without the sensor. With the sensor faulty, the 170 °C thermostat is the only fire protection: stop cooking and fix the sensor | Sensor reads valid again and a button press |
| Cell hot | See "Cell rules" below | | |

**Prototype rule (lead 9.4): no gas cooking with the fire stop enabled until the gas-stove test (A3) has set the thresholds.** In plain words: do not cook on gas with the prototype until A3 is done. The A3 gas run itself is the only exception. In it the firmware fire stop only logs (build switch plus the `gasA3` command, until the next reset), the 170 °C thermostat stays in the fan supply as the fire cut, the cell is the dummy, a second person stands at the hob with the fire kit, and it never runs on the PC dome (`docs/electronics.md` A11 rule 19).

**The fire-stop latch must survive everything except its own release.** Keep it as a flag in EEPROM. A USB cable plugged in and out, the puck or cartridge taken off and refitted, a brown-out or an MCU reset all return the unit to Fire stop, not to Asleep. While the flag is set the guardian and run-on never start the fan. Without this rule, unplugging a charger or refitting the puck after a fire would clear the latch, and the guardian would restart the fan on a hot, smoking pan.

**Precedence, highest first:** hardware cut-offs (thermostat, TCO, protection circuit, the load switch with its VBUS and Hall interlocks); fire stop; cell discharge cut-off at 65 °C; the user's hold-to-off; the derating limit; the exhaust-sensor fault (High); the protection floor (step-up, run-on, guardian, cell hold at > 60 °C); the user's speed choice. The derating limit sits above the sensor-fault High so that a weak cell is never asked for more current than the fuse and the protection allow (firmware 0.3; Issue 29).

Why a fixed limit and not a thermostat loop: the exhaust temperature falls only about 3.5 K per extra L/s (CFD fit, K03 §1.9), so a set-point loop would sit at High through every sear. Speed changes ramp at ≤ 300 rpm/s.

**State machine (summary).** "Running" means the fan runs at the higher of the user's choice and the protection floor.

| From | Event | To |
|---|---|---|
| Asleep | Short press | Running, Medium |
| Asleep | Exhaust above 50 °C or rising fast, cartridge present | Guardian (Low, breathing) |
| Running | Short press | Running, next speed (Medium → High → Low → Medium) |
| Running | Hold 1 s, exhaust at or above 45 °C | Run-on (Low, breathing) |
| Running | Hold 1 s, exhaust below 45 °C | Asleep |
| Run-on or guardian | Short press | Running, Medium |
| Run-on or guardian | Exhaust below 45 °C, or 10 min (15 min if above 60 °C at the start) | Asleep |
| Running, run-on or guardian | Exhaust sensor open or short | Sensor fault (High, red blink); hold 1 s → Asleep |
| Any | Exhaust above 150 °C, or rising faster than 5 K/s above 120 °C, or the sensor lost while it last read above 120 °C | Fire stop (latched; fan off; red 2 Hz) |
| Fire stop | Short press with the exhaust below 60 °C | Running, Medium |
| Any | USB cable in | Charging (fan off in hardware; moving segment) |
| Charging | Cable out | Asleep, or Fire stop if the fire-stop flag is set |
| Any | Cartridge (or puck) removed | Fan off in hardware; one amber segment blinks; when refitted: Asleep, or Fire stop if the flag is set |
| Power-up, brown-out or MCU reset | | Asleep with the fan off, or Fire stop if the flag is set |

**Constant flow and "filter due".**
- The speed set-point for each speed comes from the end-of-line clean curve (rpm and power at the reference orifice). The controller infers resistance from rpm and electrical power at constant flow (C3).
- Flow is held at the set-point as the filter loads, up to a Medium speed cap. The cap is set so that Medium still delivers 90 % of its set-point at media ×2. For the 3.65 L/s set-point the cap is **4,690 rpm**; it is reached at about media ×1.56. (If A5 allows Medium at 4.0 L/s, the cap becomes 4,930 rpm.)
- Beyond the cap, flow sags. At media ×2, Medium delivers 3.29 L/s (−10 %): **filter due** is declared (the ring pulses amber at switch-on). Noise at the cap is about 46.8 dBA, inside the 48 dBA limit of R6.
- A weighted fan-hour counter is the backup. Weights are 0.6 / 1.0 / 1.5 per hour for Low / Medium / High, counted at the speed actually running; the placeholder limit is about 30 cook-equivalents.

**Cell rules (lead 9.5).**

| Cell temperature | Action |
|---|---|
| Outside 5 to 43 °C | No charging (firmware; the charger's NTC window backs it up in hardware) |
| 55 °C | Warning |
| > 60 °C (30Q) | Fan held at ≥ Low; the fan is the cell's cooling (K11 auditor) |
| 65 °C | Discharge cut-off: fan stops (lead 9.5) |
| 72 to 77 °C | Hardware TCO opens |

**Derating on loaded cell voltage.**

| Loaded cell voltage | Maximum fan power |
|---|---|
| > 3.5 V | 8 W |
| 3.3 to 3.5 V | 5 W |
| 3.1 to 3.3 V | 3.5 W |
| < 3.1 V | Protective running only (run-on, guardian) |

If derating caps the power below what the running speed needs, the controller drops to the highest speed it can hold, and the ring shows that speed. High needs 5.85 W clean, 7.14 W loaded and 8.0 W at "filter due", so below 3.5 V (5 W cap) High drops to Medium.

**Light ring (lead §3, 9.6; K14 §4.3).** State is carried by segment count and motion first, colour second. There are no icons: the ring carries every state. Blinks are at 2 Hz or slower; transitions fade over 300 to 600 ms. Patterns marked *proposed* are to be confirmed in U1.

| State | Ring (three segments) |
|---|---|
| Off / asleep | Dark |
| Low / Medium / High | 1 / 2 / 3 segments, steady white |
| Protective step-up | Shows the speed actually running (for example 3 segments when stepped up to High); no other signal |
| Run-on, guardian | The running speed's segments (normally one, Low), slow breathing (about 4 s period) |
| Filter due | Three amber pulses of the ring at switch-on, then the speed in white |
| Low battery (from about 15 % charge, K14; threshold set in firmware) | The lit segments blink red briefly every few seconds; the count still shows the speed *(proposed)* |
| Exhaust-sensor fault | Three segments (High) with a red blink at 1 Hz; the fan runs *(proposed)* |
| Fire stop or other fault | All three segments blink red at 2 Hz; fan stopped |
| Charging (cable in) | One white segment moving round the ring; dark when the charge is complete *(proposed)* |
| Cartridge detected after the puck is refitted | One white sweep, then one amber segment for the 10 s reset window *(proposed)* |
| No cartridge | One amber segment blinks *(proposed)* |

D1's "Auto plus Max" scheme, tilt-boost, the auto-start on "placed" and the inverted-lid button lock-out all needed the accelerometer. They are deleted. Nothing in the baseline behaviour depends on an accelerometer.

---

## 6. Budgets

All budgets come from `analysis/spec_v2/v3_spec_sizing.py` (Appendix B). D3 geometry, cooking state: 230 °C empty pan, 0.3 g/s water, hot-gas density and viscosity applied element by element, heat picked up by the air from the reviewed CFD. All values *(est.)*.

### 6.1 Pressure and flow

| Element (Pa) | Low 3.0 | Medium 3.65 | **Medium 4.0** | High 6.0 |
|---|---|---|---|---|
| Make-up path (= dome under-pressure; K-sum × 1.315, calibrated to the reviewed CFD) | 7.5 | 10.8 | **12.9** | 27.5 |
| Basket band (perforated, 40 %) | 2.3 | 3.2 | 3.8 | 7.9 |
| Flame-trap mesh, 2 × 40-mesh | 1.8 | 2.3 | 2.6 | 4.7 |
| Down-gap + U-turn into the dirty plenum | 7.5 | 10.4 | **12.2** | 24.7 |
| Particulate media | 39.9 | 46.7 | **50.3** | 70.7 |
| Pleat channels (10 mm mini-pleat) | 3.3 | 3.9 | 4.2 | 6.0 |
| Clean plenum + turn into the chimney | 3.3 | 4.6 | 5.4 | 11.2 |
| Carbon honeycomb | 11.2 | 13.4 | **14.7** | 22.2 |
| Inlet guard (63 % open) | 0.7 | 1.0 | 1.2 | 2.6 |
| Bellmouth eye | 0.3 | 0.4 | 0.4 | 0.9 |
| Collector + clean-air outlet (K 1.2, 5 mm reveal) | 3.1 | 4.3 | 5.1 | 10.7 |
| **Total, clean** | **81.0** | **101.2** | **112.8** | **189.0** |
| D2 total, clean (radial pack, pre-review heat; for comparison) | 81.7 | | 109.2 | 171.7 |
| Total, loaded (media ×1.6) | 105 | 129 | 143 | 232 |
| Total, "filter due" (media ×2) at full flow | 121 | 148 | 163 | 260 |
| Cold bench (25 °C, no heat) | 57 | 74 | 84 | 151 |

The make-up path at Medium 4.0 L/s is: fresh-air inlet 0.9, under-deck channel 0.4, annulus 3.7, turn into the slot 2.8, slot friction 0.5, posts 0.8, slot exit 3.9 Pa (all × 1.315 included). The calibration band (factor 1.0 to 1.76, 1-D model) gives 9.9 to 16.9 Pa at Medium.

The two new elements at Medium 4.0 L/s, in detail:
- **Down-gap + U-turn (12.2 Pa).** Merging flow into the gap (K 1.0) and the sharp turn under the frame (K 1.2), both on the 2.9 m/s at the bottom of the gap; the plenum distribution (K 0.5) on the 2.9 m/s at the plenum entry; laminar friction in the gap and the plenum. The coefficients are handbook values (Idelchik class), the same as the 1-D model's; no CFD of this cartridge exists yet (CFD-7).
- **Clean plenum + turn into the chimney (5.4 Pa).** The turn up into the chimney (K 1.0) on the 3.3 m/s under the chimney foot, carrying the 74 % of the flow that leaves the pack outside the chimney's footprint, plus laminar friction in the wedge.

**Where D2's 109 Pa went.** The short pleats cut the pleat-channel loss from 19.6 to 4.2 Pa (−15.4). The U-turn (+12.2 Pa) and the turn into the chimney (5.4 Pa, against 0.9 Pa for D2's core turn: +4.5) take that back and more. The shorter band (11.5 mm against 15 mm) adds 2.0 Pa through the band and mesh; the slightly smaller media area adds 1.1 Pa, net of the cooler gas of the reviewed heat pickup. The make-up path is 0.6 Pa lower without the check-skirt. Net: +3.6 Pa at Medium 4.0 L/s.

**Margin and levers.** R2 (≤ 99 Pa at 4.0 L/s, where the noise estimate reaches 45 dBA) is missed by 14 Pa, about 1.1 dB. Lead 9.3 already gives the main lever: the Medium set-point. Cheap geometric levers, not in the baseline numbers:

| Change at Medium 4.0 L/s (one at a time) | Δp (Pa) | Change | Noise (dBA) | Set-point for 45 dBA (L/s) |
|---|---|---|---|---|
| D3 baseline | 112.8 | | 46.1 | 3.69 |
| Dirty plenum 4.65 mm, as CAD v3 draws it (lead: 4 mm) | 111.9 | −0.9 | 46.1 | 3.71 |
| Bottom edge of the frame rounded R2 (turn K 1.2 → 0.6) | 110.4 | −2.4 | 45.9 | 3.74 |
| Chimney foot flared (turn K 1.0 → 0.5) | 110.2 | −2.6 | 45.9 | 3.74 |
| **All three** | **106.8** | **−6.0** | **45.7** | **3.81** |
| Slot exit 4.0 mm (cone end at z −17.8) instead of 3.7 mm | 112.2 | −0.6 | 46.1 | 3.70 |
| Exhaust reveal 4.0 mm, as CAD v3 draws it (decision record: 5 mm) | 115.7 | +2.9 | 46.4 | 3.64 |
| 16 mm honeycomb instead of 22 mm (carbon single pass falls to 38 %, below R8) | 109.4 | −3.4 | 45.9 | 3.76 |

**Cross-check with the 1-D model.** The model's data for lead 9.2 (`analysis/model/data/v2_final.json`) gives 107 Pa at Medium 4.0 L/s. It counts the down-gap at the full 3.6 mm, takes 6.5 mm at the chimney foot and leaves out the distributed friction; with those readings this script gives 107.1 Pa, so the two methods agree. CAD v3 confirms 2.85 mm clear of the sleeve and 5.5 mm at the chimney entry, so D3 keeps its own, more conservative, reading (Issue 6).

**Corners.**
- High on gas with a loaded filter needs 257 Pa and 8.6 W, above the 8 W derating limit, so it runs a little below 6 L/s.
- High at "filter due" with the flow held needs 260 Pa and 8.0 W, at the derating limit.
- The 7.5 L/s design-basis point is retired (C2, lead note 4).

### 6.2 Noise

These are bare-fan estimates at 1 m, free field, with **no installation credit**:
- the K04 duty law LpA = 1 + 10 lg Q + 20 lg Δp, minus 3 dB for a backward-curved wheel;
- the fan law from the K04 target rating as a cross-check.

**Uncertainty: about ±4 dB** (lead 9.3; the 1-D model's spread of methods for the target wheel is about the same). The estimate sits at the target with no margin. Measure early (A5).

| Case | Duty law, BC | Fan law | Requirement | D2 duty law |
|---|---|---|---|---|
| Low 3.0 | 42.2 | 42.2 | ≤ 41 (goal) | 42.3 |
| **Medium, set-point 3.65** | **44.9** | **44.8** | **≤ 45** (lead §5, 9.3; to be measured) | |
| Medium 4.0 | 46.1 | 46.1 | ≤ 45 | 45.9 |
| High 6.0 | 52.2 | 52.2 | ≤ 52 (goal) | 51.4 |
| Medium 3.65, loaded (media ×1.6) | 47.0 | 46.8 | ≤ 48 | |
| Medium 3.65 at its 4,690 rpm cap, "filter due" | 46.8 | 46.6 | ≤ 48 | |
| Medium 4.0 at a 4,930 rpm cap, "filter due" | 48.0 | 47.7 | ≤ 48 | 48.9 (5,150 rpm cap) |
| High, "filter due", flow held | 54.9 | 54.5 | (info) | |
| Medium 4.0, 260 °C pan | 46.5 | 46.7 | (info) | 46.4 |
| Medium 4.0, gas (45 °C make-up assumed) | 47.4 | 48.1 | (info) | |

The Medium set-point that reaches 45.0 dBA on this estimate is 3.69 L/s; the prototype starts at 3.65 L/s (1.2, 5.3.4). Low and High miss their goals by 1.2 and 0.2 dB, well inside the uncertainty (Issue 14). Possible upside, not counted:
- the inlet side is enclosed by the dome and filters;
- the discharge is felt-lined, 18 mm long, with no line of sight;
- isolation is by grommets.

K04 puts these at 3 to 6 dB. A hard-surfaced kitchen reads 2 to 4 dB higher at 1 m (K04 §10.4). Every published claim must state the condition. Test A5 decides.

**Tonal and structural measures.**
- Uneven 11-blade wheel; 8 leaning, unevenly spaced struts.
- Vaneless gap 0.15 D; sine/FOC drive above 25 kHz.
- Grommet-isolated motor; silicone puck/hub and rim interfaces to keep the glass from acting as a soundboard.
- Firmware set-points parked away from the dome resonances measured in the tap test (K04 §12).

### 6.3 Thermal and moisture

Exhaust temperature comes from a closed energy balance: room air at 25 °C plus the heat P picked up from the pan, plus 0.3 g/s of steam entering at 100 °C.
- **Heat pickup: the reviewed CFD.** A power-law fit P = 89.0 Q^0.634 W to the three reviewed runs (178 / 248 / 318 W at 3 / 5 / 7.5 L/s, energy balance closed to < 0.1 %) [CFD]: 214 W at 4 L/s. Every budget in sections 5 and 6 uses this basis (D2's budgets used the pre-review fit, which is retired).
- The steam's own heat adds about 3 K over the dry CFD basis. The band below runs from the dry CFD basis to the CFD's near-sealed-rim heat (+6 %, the closest analogue of the sealed V2 rim).
- Pan temperature scales the heat by the CFD ratios at 5 L/s: ×0.68 for a 180 °C pan, ×1.21 for 260 °C.
- The R 172 dome (66 mm rise) is close to the CFD's 65 mm rise, so the fit applies within that margin.

| | Low 3.0 | Medium 3.65 | Medium 4.0 | High 6.0 |
|---|---|---|---|---|
| Exhaust = cartridge and fan inlet, 230 °C pan (°C) | 78 | 75 | **73** | 66 |
| Band: dry CFD basis to near-sealed-rim heat (°C) | 75 to 81 | | 70 to 75.5 | 64 to 68.5 |
| 260 °C pan (°C) | | | 81 | |
| Dew point of the dome air at 0.3 g/s (°C) | 52 | 49 | **47** | 41 |
| Relative humidity of the dome air, = at the carbon (%) | 31 | 31 | **30** | 30 |
| Dome air changes per second: 5 L (12.5 in pan) / 3.5 L (10 in pan) | 0.80 / 1.15 | 0.95 / 1.36 | 1.02 / 1.47 | 1.46 / 2.10 |

The dome air is treated as well mixed; near the food the air is hotter and more humid (the CFD shows a separate lower cell). A plain closed lid reaches a dew point of 86 to 97 °C (1-D model): its steam condenses on the lid and drips back, so food steams instead of searing.

**This table is the design intent: it assumes the air-wash sweeps the dome.** The final-geometry CFD, with its short circuit (Issue 1), gives a very different dome at Medium over a 230 °C pan [CFD, section-8 basket]:

| Final-geometry CFD, Medium 4 L/s (Low 3 L/s) | Value |
|---|---|
| Dome air replaced every | 28 s (31 s), against about 1 s intended |
| Dome air, mean | 156 °C (159 °C) |
| Dome dew point, mean | 90 °C (91 °C); 0.6 % of the dome volume above saturation |
| Glass, inner mean / maximum; outer maximum | 103 / 118 °C (107 / 122 °C at Low); 115 °C |
| Lowest condensation margin: glass / basket | −18 K / −18 K: water condenses next to the hub and on the basket |
| Gas entering the cartridge and the fan | 32 °C (34 °C), about 224 % RH at Medium: the pack would get wet |
| Water that must condense inside the lid | About 0.20 of the 0.3 g/s (66 %): the cool exhaust cannot carry it |
| Heat carried away by the air | 35 W (the rest leaves through the glass and rim) |
| Tray mean / silicone rim maximum | 177 / 154 °C |
| Make-up air at the puck foot (room air model) | 35.6 °C: 90.6 % of the exhaust is drawn back in (Issue 2). With the exhaust imposed at 70 °C, as with a working air-wash, the share stays about 93 % and the make-up air is 70 °C |

The humidity numbers of that run are qualitative (the vapour is a passive scalar, with no condensation; the CFD review corrected the first dew point of 96 °C to 90 °C), but the conclusion is plain: with the short circuit the dome fills with steam. All of these come from an axisymmetric, steady model in still air, with the section-8 radial cartridge inside the basket. The exhaust budget of this section (73 °C) and the hot-gas pressure budget of 6.1 stay on the design-intent basis, as instructed; for pressure, noise and fan rating that basis is the conservative one.

The reviewed CFD itself puts the mean cartridge-face temperature at 70 °C at about 4.0 L/s over a 230 °C pan, with local peaks about 8 to 9 K higher (CFD README §1).

**Glass and fogging** [CFD, older geometry].
- Glass inner mean / maximum: 71.5 / 93 °C at 3 L/s, 62 / 84.5 °C at 5 L/s, 57 / 78 °C at 7.5 L/s.
- Glass outer mean: 69 / 61 / 55 °C at 3 / 5 / 7.5 L/s.
- Over a 260 °C pan at 5 L/s: inner maximum 102 °C, outer surface up to 99 °C.
- Fog margin ≥ 12 K in every case of the older geometry, so with a working air-wash the glass stays clear and food sears rather than steams. The D3 design-intent dew points are within 2 K of that CFD's (45 °C at 5 L/s). The short-circuited final-geometry CFD gives a margin of −18 K on the glass (table above).

**SAFETY: hot glass and rim.** The glass can reach about 100 °C over a searing pan with the air-wash working, and about 115 °C on its outer surface in the short-circuited final-geometry CFD. The rim and its stainless trim band sit on the pan rim and can approach the 230 °C rim limit on a hot pan or on gas. Lift the lid by the grip head only, and say so in the manual. The tray under the glass reaches about 75 to 105 °C in use in the older-geometry CFD, 177 °C in the short-circuited final-geometry CFD, and 150 to 215 °C in fan-off abuse (K09).

**Gas (to be measured first, test A3; lead 9.4).** The make-up air at the puck foot sits in the burner plume: 45 to 145 °C depending on burner (K03, LOW). With an assumed 45 °C make-up air and heat ×1.3:
- the exhaust is about 103 °C at Medium 4.0 L/s and 95.5 °C at High;
- the hot-exhaust step-up (85 °C) therefore runs High on gas;
- this is below the 120 °C continuous rating of the hot-side parts (lead 9.4), and below the 120 °C at which the rate-of-rise fire trip arms, so normal gas cooking does not arm it. The 150 °C level trip and the 120 °C arming point are provisional and are set from A3;
- prototype rule: no gas cooking with the fire stop enabled until A3 has set the thresholds;
- the rating requires the flame within the pan base.

**Heat soak, fan off (K09 model, isolated mount; D1 geometry).**
- Lid left on a 260 °C cast-iron pan with the burner off: deck about 61 °C, cartridge about 85 °C, cell about 37 °C.
- Burner on for 60 min, fan off: cartridge 120 to 130 °C (cap and potting rated 120 °C continuous, 150 °C survival; potting compound ≥ 140 °C), deck about 83 °C, cell 43 to 46 °C on electric and about 59 °C in gas-like surroundings.

After "off" on a hot lid the run-on keeps the fan at Low, which handles the soak (lead 9.2). The worst case is condensing steam with no fan at all (flat cell, fire stop), which test S2 covers. The basket tray reaches 150 to 215 °C in abuse, which is fine for stainless steel.

### 6.4 Energy and runtime

All values *(est.)*. The spec's window: 85 % of the cell usable, of which 15 % is a protected reserve.

| Item | Value |
|---|---|
| Cell | 10.8 Wh nominal; 85 % usable = 9.2 Wh; 15 % protected reserve = 1.6 Wh; **user-visible 7.6 Wh** |
| Typical cook (10 min Medium + 2 min High + 5 min run-on at Low) | With Medium at 3.65 L/s: 0.78 Wh from the cell → **9.7 cooks per charge** (7.4 with an end-of-life cell at 80 %). With Medium at 4.0 L/s: 0.85 Wh → 8.9 cooks (6.7) |
| Hard cook (filter loaded to media ×1.6; 8 min Medium + 4 min High + 5 min Low) | 1.09 Wh → 6.9 cooks (1.17 Wh → 6.5 at 4.0 L/s) |
| Continuous | Medium 3.1 h at 3.65 L/s (2.6 h at 4.0 L/s; R16 asks 3 h); Low 4.3 h; High 1.1 h |
| Reserve | About 56 min of Low for guardian and run-on |
| Charge | About 3.3 h at 1.0 A to 4.10 V; linear-charger heat about 1.3 W in the grip head (K08: about 34 °C steady) |
| Cell current | 0.68 A at Medium 3.65 (0.81 A at 4.0); High 1.84 A; loaded High 2.24 A; the 8 W derating limit caps the worst case at about 2.6 A (8 W at 3.5 V). Unconstrained, loaded High on gas would need 3.3 A at 3.0 V |

The 1-D model quotes runtimes on an 80 % window and 15-minute cooks; this document keeps the 70 % user-visible convention, on which the two agree within a few per cent.

---

## 7. Interfaces

### 7.1 Glass hole and hub/nut clamp

- **Glass hole.** Ø92 ± 0.5 mm, ground and polished, arrised 0.5 to 1 mm both sides, cut before tempering. Polariscope and fragmentation acceptance include a 50 × 50 mm square at the hole. Two factories confirm the hole in writing (lead D2).
- **Axial clamp only.**
  - The hub flange (above) and the clamp nut (below) compress gaskets G1 and G2: LSR, platinum-cure, 50A, **1.5 to 2 mm thick to take the glass waviness** (lead 9.8), conical to the 15.5 to 19° glass slope of the R 172 dome, compressed about 25 %.
  - The nut runs a 4-start thread, 90° to a hard stop with a snap detent.
  - **Slip torque.** The hub must not turn on the glass under 3 N·m or more; a locking tab on the nut stops it backing off (lead 9.8). Tested in S4.
  - The radial clearance from the hole to the sleeve is 1.25 mm, centred by the gaskets' inner lips. There is no metal and no rigid plastic on the glass edge (K10 §B3).
- **Thermal break.** PPS-GF40 (about 0.3 W/m·K, about 50 times lower than stainless steel), so the puck sees a thermal-break mount. K09 §16 shows 14 K less on the fan deck in a soak with an isolated mount.
- **Permanent assembly.** The dome assembly is assembled in the factory and is dishwasher-washed as one unit.

### 7.2 Puck to hub: bayonet and seal

- **Locking.** Three hooks on the deck engage three lugs on the hub flange (r 52 to 56) with a push-and-twist action: push 2 mm, turn 30°.
  - When the lid hangs from the grip head, its weight (10.8 N) pulls the lugs into notches, so the bayonet **cannot rotate under load** (K14, K11).
  - Detent clicks at both ends. Release torque 0.5 to 1.0 N·m.
  - Alignment: a frit dot on the glass at the hole matches a dot on the puck skirt.
- **Design load.** 200 N axial and 3 N·m bending (K14). Shear capacity of three PPS lugs is more than 2,000 N (K11). Lug spacing is uneven (115/120/125°) for a single orientation.
- **Seal.** LSR lip G3 on the deck skirt (r 36.5 to 37.5) sits on the well rim (z +3.7). It separates make-up air from clean air; a leak only reduces dome flow.
- **The interface is flat and single.** The same hub accepts the 7530 mule deck (Rev A), the taller 7530 swap-in cap (Rev B fallback), the production puck and a later "simmer cap" plug (an optional accessory that turns the dome into a plain lid, K09 §16.4 item 9).

### 7.3 Cartridge, basket, seals

- **Cartridge bayonet.** Three ears on the chimney base engage L-slots in the well bore (z −12 to −8, 20° leg, 1.5 mm ramp, detent). The ramp pulls the cap's top face onto the nut's six posts at r 58, so the slot height is set by the posts, not by the cartridge.
- **Basket.** The basket's top band hooks onto the cap skirt (0.25 mm radial clearance [CAD v3]), so the cartridge and basket move as one part and twisting the basket turns the cartridge. The G5 bead on the skirt seals the joint.
- **Order of assembly.** Hook the basket onto the cartridge cap. Push the pair up under the dome until the chimney enters the well, then turn about 20° until it clicks.
- **Hall interlock.** The magnet in the chimney rim is 2 to 4 mm from the Hall on the deck. No cartridge means no fan, enforced in hardware.

### 7.4 Gasket and seal schedule

All seals are LSR, not TPE (lead 9.8).

| ID | Location | Separates | If it leaks | Material | Renewed |
|---|---|---|---|---|---|
| G1 / G2 | Glass ↔ hub / nut | Room ↔ dome | Small inward leak (benign) | LSR 50A, 1.5 to 2 mm | Never (spare part) |
| G3 | Deck lip ↔ well rim | Make-up ↔ clean | Lower dome flow | LSR | With the puck |
| G4 | Chimney lip ↔ well bore | Make-up ↔ clean | Lower dome flow | LSR (2K on the cartridge) | Every cartridge |
| G5 | Cap skirt bead ↔ basket top band | Dome ↔ down-gap | Bypasses the band and flame trap (not the filters) | LSR (2K on the cartridge) | Every cartridge |
| G7 | Motor grommets (3) | Vibration | Noise | Silicone 30A | |
| G8 | Neck, head, service top cap, USB-C | Electronics bay | IPX4 loss | Silicone / O-rings | |
| G9 | Perimeter potting of the pack to the cap skirt | **Dirty ↔ clean** | Bypass | Polyurethane or silicone, rated ≥ 140 °C | Factory, every cartridge |

There is no G6: the check-skirt is not in the baseline (lead 9.2). If it is tried as an experiment, it is an LSR flap at the slot exit.

### 7.5 Drip and condensate path

- **Glass.** Condensate and grease run outward along the glass (the hole edge is the high point) to the rim and back into the pan. The glass is above the dew point in steady state (fog margin ≥ 12 K), so this happens mainly in the first minute of a cold start.
- **Annulus.** Drips in the annulus (on gas, in a humid start) fall onto the cap top, the dry make-up side, and run down its cone to the cap edge at r 74. From there they run down the outside of the basket's plain top band into the perforated band and drain inside the basket to the tray.
- **Basket.** Droplets caught by the band and mesh, and those thrown out at the U-turn, drain down the basket wall to the tray. Grease that the media catches collects on the underside of the pack and drips onto the tray (lead 9.2). The tray's 2 mm lip holds it; its capacity is to be set in CAD.
- **Fan-off condensate.** Condensate in the honeycomb and chimney runs down onto the clean (top) face of the pack, passes through the media and drips to the tray. Test S2 checks that a pack wetted this way recovers its pressure drop once dry.
- **Never into the pan.** Nothing drains from the puck: it sees only filtered air.

### 7.6 Battery and PCB packaging

- **Grip-head contents.** The 18650 pack lies across the head (x-axis, left to right as seen by the cook). CAD v3 places the Ø66 PCB in two halves beside the cell, with a 1.15 mm insulation gap to it (lead 9.5 asks for at least 1 mm), the button 0.40 mm above the pack and at least 1.76 mm of wall round the pack. The FPC runs from the neck past the cell.
- **Battery access (EU 2023/1542 Art. 11, 18 February 2027).** The pack must come out with a common tool. D2's side drawer does not fit: its opening below the halo is 17.4 mm for a 19.3 mm pack [CAD v3]. CAD v3 instead uses a **service top cap**: the top land, with the halo and the button, unscrews and the pack lifts out. That route is to be confirmed (Issue 12). The pack is connectorised: keyed, latching, rated ≥ 3 A per contact, not JST-PH (lead 9.6).
- **USB-C.** At the back of the neck [CAD v3]: sealed receptacle, invisible from the cook's position.
- **Thermal measures.**
  - Low-emissivity foil under the head and on the puck top inside the neck.
  - Neck conductance about 0.025 W/K (K09, for D1's 12 mm neck; the 10 mm neck conducts a little more).
  - 26 AWG wires to the puck.
  - The cell never touches the neck.
- **Marking.** The rating label is inside the battery access; the pack carries its own label (K11 §12.6).

### 7.7 Halo light ring (three segments)

- **Light guide.** Opal ring with a 45° chamfer face on the head's top edge (r 33 to 37), 0.6 mm black shadow gaps on both sides. It is split into **three equal segments** by narrow opaque dividers. Each segment is its own light chamber, so one segment can be lit without bleeding into the next. Divider width is set on the light-guide mock-up. The light-guide material and its flammability class are open (lead 9.8; Issue 13).
- **What it shows.** One, two or three white segments = Low, Medium, High (lead §3). Amber and red carry filter due, low battery and faults; there are no icons (lead 9.6). The full state table is in 5.3.4.
- **LEDs (lead 9.6).** 12 white (3,500 to 4,000 K), 6 amber and 3 red side-view LEDs on the PCB rim, about 14 mm pitch (about 2 × the light-guide depth, K14 audit): **4 white + 2 amber + 1 red per segment**. Red-orange at 610 to 620 nm reads well (K14 §4.3). Uniformity ≥ 70 % within each segment from a 50° view.
- **No light spill onto the neck.** The head floats on a recessed black neck (lead §4), and spill light would blur the segment count.
- **Power.** ≤ 30 mW typical. Two brightness levels; optional ambient-light sensor.
- **Prototype.** NeoPixel 24-pixel ring, 8 pixels per segment, under a printed light guide with black dividers (lead 9.6; 4.4).

---

## 8. Cleaning and user flow

**Cooking.**
1. Put the lid on the pan. Press the cap once: the fan starts at Medium (two white segments).
2. Press again to change speed: Medium → High → Low → Medium. Use High for searing and steam, Low for gentle cooking.
3. If the exhaust gets too hot, the fan steps up by itself and the ring shows the new speed. It steps back down when the exhaust cools. You do nothing.
4. To stir or flip, lift by the grip head and tilt the far edge up, away from you. If the pan is smoking hard, press up to High first. (The benefit is not yet measured: CFD-4, A2.)
5. When done, hold the cap for 1 second. If the lid is hot, the fan keeps running at Low with one slowly breathing segment until the lid cools (10 to 15 min at most).
6. Lift the lid off and set it rim-down on the counter (the basket is at least 30 mm clear).

**SAFETY:** the glass can reach about 100 to 115 °C over a searing pan [CFD], and the rim and its steel trim band sit on the hot pan rim. Lift by the grip head only.

**After cooking (once the ring is dark).** The run-on stops after 15 minutes at most, so after a long sear the basket, tray and cartridge can still be hot when the ring goes dark. Touch them only when they are cool.
1. Push the grip head down slightly, turn the puck 30° and lift it off. The puck stands on its three hooks. Wipe only; charge it here if needed.
2. Turn the dome over like a bowl. Push the basket and turn it about 20° to lift out the basket together with the cartridge.
3. Unhook the basket from the orange cap and lift the cartridge out by its chimney (it is clean and dry outside). Stand it on its cap.
4. Put the dome assembly (about 330 mm across, bottom rack) and the basket (top rack) in the dishwasher. These are the only washable parts; they come off the centre module without tools.
5. Reassemble: hook the basket onto the cartridge cap, push the pair up into the dome and turn until it clicks, then fit the puck dot-to-dot with push-and-twist. A white sweep across the three segments means "cartridge detected".

**Filter change.** When the ring pulses amber at switch-on, fit a new cartridge using steps 1 to 3 and 5. Then, while one amber segment glows (10 s after refitting the puck), hold the cap for 5 s to reset the counter. Cartridges come sealed in foil pouches (carbon adsorbs odours from cardboard). Change the cartridge when the ring is dark: it can be at 60 to 85 °C straight after cooking (K14 §5).

**Charging.** Any 5 V USB-C source, about 3.3 h. The fan cannot run while a cable is connected, so never charge while the lid is on a pan or still warm: take the puck off first, or wait until the lid is cool (K08 §8.7). One white segment moves round the ring while the cable is in. Charging waits if the cell is outside 5 to 43 °C.

**Do not.**
- Deep-fry, flambé, or use the lid in an oven, broiler or microwave.
- Let a gas flame extend beyond the pan base.
- Immerse the puck.
- Deglaze with the lid down: steam bursts of 5 to 10 g/s exceed any feasible fan flow (K03), so expect a puff at the rim.
- In a pan fire: turn off the heat and leave the lid on. The fan stops by itself and the ring blinks red. **Never use water on an oil fire.**

---

## 9. Validation: CFD, tests, prototype plan

### 9.1 What the existing CFD supports, and what it does not

**What was run** (`analysis/cfd/README.md`, `results.md`). Eleven steady, axisymmetric RANS cases (k-ω SST, buoyancy, surface-to-surface radiation, a passive fume scalar) on 25 to 43 k cells. An independent CFD review on 23 November found that the energy and fume-scalar equations of the original runs had not converged, fixed the scheme and re-converged all 11 cases. The numbers below are the reviewed ones:
- three flows (3, 5, 7.5 L/s) on the baseline;
- a mesh-refinement repeat at 5 L/s;
- a no-air-wash comparison (scheme R);
- six one-change sensitivities at 5 L/s: slot 3 / 6 mm, pan 180 / 260 °C, rim gap 0.25 / 2 mm.

**They used the older, provisional geometry, not V2.**

| | CFD geometry (older, provisional) | V2 (this specification, D3) |
|---|---|---|
| Glass | Flat to r 66, then elliptical, 65 mm rise, 4 mm thick | Sphere R 172, 66 mm from the hole edge to the glass edge, 3.0 mm (close to the CFD rise) |
| Centre | Hole r 52 (Ø104); collar; air-wash annulus 7 mm wide, 10 mm long | Ø92 hole; PPS hub with a 5.5 mm annulus (13.2 cm²) |
| Air-wash slot | Uniform 4 mm under a deflector flange (r 45 to 64) | 6.5 → 6.1 → 3.7 mm, exit at r 74 |
| Basket | Ø90; 15 mm band modelled as three open slots, no porous loss, about 30 mm below the slot | Ø148 cup; 11.5 mm perforated band + 2 × 40-mesh, starting 5 mm below the slot-exit floor behind the cap skirt |
| Cartridge | Uniform outflow face r < 42 over a 16 mm plenum (filters and fan outside the domain) | Flat mini-pleat disc with up-flow, fed through a down-gap and a 4 mm dirty plenum |
| Rim | 0.75 mm leak gap: 27 to 32 % of the inflow in the baseline | Sealed silicone rim, about 0.1 L/s seepage (0.05 to 0.25 L/s) |
| Pan | Floor r ≤ 120 at 230 °C, wall 180 °C, rim land r 140 to 144 at wall temperature | 10, 11, 12 and 12.5 in pans |
| Flows | 3, 5, 7.5 L/s | 3, 3.65 to 4, 6 L/s |

**The final-geometry CFD (lead 8.8; `analysis/cfd/final/final_results.md`, 23 November).** Steady axisymmetric RANS on the section-8 geometry: R 172 glass, the section-8 slot (exit r 72, 4.5 mm), the radial pack as a porous zone inside the Ø145 basket with its band starting 0.7 mm below the slot-exit floor, a seated rim (0.1 L/s seepage), a 30 cm pan at 230 °C, 27 k cells, energy and fume balances closed to 0.1 %. Lead 9.2 says the dome-side flow is the same for D3, so its dome results are quoted for D3; say so wherever they are quoted. The CFD's own authors caution that the D3 band layout needs its own run for the short-circuit question. Also run: High, a leaky seat and a 260 °C pan (all short-circuit 100 %). Not run: the band from z −20.5, the D3 interior and the section-10 interior. The numbers below are the reviewed ones (`final_results.md`, independent review of 23 November).

| Final-geometry CFD | Low 3 L/s | Medium 4 L/s | High 6 L/s | Medium, cap lip +10 mm | Medium, lip +10 mm and band z −26 to −33 |
|---|---|---|---|---|---|
| Dome gauge pressure, mean (Pa) | −6.5 | −11.2 | −24.7 | −11.4 | −11.4 |
| Make-up air short-circuiting into the band (%) | 100 | 100 | 100 | 100 | 100 |
| Jet attached to the glass to r (mm) | 74 | 74 | 74 | 84 | 84 |
| Dome air replaced every (s) | 31 | 28 | 22 | 9.7 | 9.4 |
| Dome air mean (°C) | 159 | 156 | 150 | 136 | 136 |
| Gas leaving the pack, mean (°C) | 33.5 | 32.3 | 31.0 | 40.6 | 40.9 |
| Glass inner mean / max (°C) | 107 / 122 | 103 / 118 | 99 / 113 | 100 / 126 | 100 / 127 |
| Dome dew point (°C, qualitative) | 91 | 90 | 88 | 79 | 78 |
| Fume escape through the openings | none | none (< 0.001 %) | none | none | none |

Room air above the lid (exterior case, Medium): 90.6 % of the exhaust is drawn back into the inlet gap; make-up air 35.6 °C (10.6 K above the room, with the 32 °C exhaust of the short-circuited case). The first report gave 72.7 % and 41 °C; the review corrected the outflow boundary condition at the inlet gap. With the exhaust imposed at 70 °C the share hardly changes (make-up air 70 °C); closing the loop gives make-up air of roughly 97 °C in still air, an order of magnitude only.

**Limits of the final-geometry CFD.** Steady, axisymmetric RANS in still air (no draughts, no hood, a full-circle outlet); the steam is a passive tracer (no condensation, so the humidity figures are qualitative); no mesh study or transient run on this geometry; the cartridge inside the basket is the older section-8 radial pack, not the D3 flat disc or the section-10 stepped basket.

**No CFD has modelled the D3 cartridge interior** (down-gap, U-turn, plenums): those losses are handbook estimates (6.1) until CFD-7 or the F0 rig checks them.

**What it supports** [CFD, older geometry]:

| Result | 3 L/s | 5 L/s | 7.5 L/s | Used in |
|---|---|---|---|---|
| Dome gauge pressure (Pa) | −4.4 | −11.0 | −23.1 | Make-up calibration; containment margin |
| Highest gauge pressure on the glass (Pa) | −3.6 | −9.0 | −18.7 | Inflow everywhere (R4) |
| Minimum inward velocity at the rim gap (m/s) | 0.85 | 1.81 | 3.11 | R4 |
| Backflow or fume escape at any opening | none | none | none | R4 |
| Air-wash share of the make-up air | 73 % | 70 % | 67 % | |
| Slot-exit bulk velocity (m/s) | 1.37 | 2.17 | 3.15 | Wall jet 2.25 m/s at Medium 4.0 (2.3) |
| Cartridge-face gas temperature, mass-flow mean (°C) | 74.6 | 66.5 | 60.5 | 6.3 |
| Heat into the air (W) | 178 | 248 | 318 | 6.3 (heat-pickup fit) |
| Glass inner mean / max (°C) | 71.5 / 93.4 | 62.4 / 84.5 | 56.8 / 78.0 | 6.3 |
| Glass outer mean (°C) | 69 | 61 | 55 | 6.3 SAFETY |
| Tray (°C) | 103 | 87 | 77 | 6.3 |
| Fog margin, minimum (K) | 13 | 13 | 12 | 6.3 |
| Exhaust dew point (°C) | 53 | 45 | 39 | 6.3 |

**Sensitivities at 5 L/s** (one change each):
- **Pan temperature dominates.** Face 53.0 / 66.5 / 75.3 °C and glass maximum 61 / 84.5 / 102 °C for a 180 / 230 / 260 °C floor. The flow field barely changes.
- **Slot height.** 3 / 4 / 6 mm gives dome −14.1 / −11.0 / −7.9 Pa. The 3 mm slot is the worst for the glass (fume on the glass 0.062 against 0.044, +42 %); the 6 mm slot is slightly better (0.035, within the mesh uncertainty of this number) and 1.1 K warmer. 4 to 6 mm are both acceptable; D3's 3.7 mm exit is just under that range (Issue 7).
- **Rim gap 0.25 mm** (near-sealed, 97 % through the air-wash): dome −21.8 Pa, 32.2 Pa from ambient to the cartridge face, through-flow down to 15 mm above the pan floor. A local 168 °C spot appears where the glass edge sits 0.25 mm above the 180 °C rim land (outer surface up to 162 °C); 0.9 % of the glass exceeds 100 °C.
- **Rim gap 2 mm**: dome −3.4 Pa, still inflow everywhere, but the rim jet crosses straight to the basket band. It converges acceptably, though less tightly than the others (face 0.72 K peak-to-peak).
- **Scheme R** (no air-wash): glass mean 86 °C and about 10 times more fume on the glass. The air-wash is justified.

**What this means for V2.**
1. **Containment margins are large** against a stack head of 0.1 to 0.2 Pa (1-D model) and the 0.6 Pa dynamic pressure of a 1 m/s draught. But the CFD is axisymmetric and steady, with no draught, tilt, real food or puffs.
2. **"Capture" in the CFD means "nothing escapes through the openings".** After the review the fume-scalar balance closes to 0.25 %, and no fume leaves through either opening at any flow, so the modelled capture is 100 % within the balance error. That holds only for a seated lid in still air, axisymmetric and steady, with no food, draughts, tilt or lid lifts. It is not a product capture figure: this document states it as "no escape through any opening" and never as "100 % capture".
3. **The jet did not sweep the food.** It turned 31 to 37 mm above the pan floor (2.3 and 0.2 say so).
4. **The short circuit is the main V2 risk.** No air-wash air short-circuited in the older CFD, where the band sat about 30 mm below the slot. In the final-geometry CFD, with the band beside the slot exit, all of it does, and neither a 10 mm cap lip nor a lower band cures it. D3's band starts 5 mm below the slot-exit floor behind the cap skirt: between the cases that failed. CFD-2 on a separated entry is the gate (Issue 1).
5. **Make-up path.** The budget multiplies its K-sum by 1.315, the factor the 1-D model derives from the three reviewed runs (band 1.0 to 1.76). The final-geometry CFD on the section-8 slot gives −6.5 Pa at Low and −11.2 Pa at Medium, against 7.5 and 12.9 Pa in the D3 budget (8.6 and 13.5 Pa in D2's): the make-up budget is confirmed to within about 15 %, and the dome suction does not depend on whether the wash sweeps the dome.
6. **Exhaust temperatures** in 6.3 use the reviewed heat pickup plus the steam's heat: the state with a working air-wash. The final-geometry CFD's 32 °C exhaust (35 W into the air) is a symptom of the short circuit, not a benefit.
7. **Glass touch hazard** over a 260 °C pan: outer surface up to 99 °C (6.3 SAFETY).
8. **Rim contact.** The 0.25 mm case shows that glass close to a hot pan rim gets very hot locally. V2 seats on the silicone rim, not on the glass edge; test A3 records the rim, trim band and glass-edge temperatures.

**Numerical quality** (after the review).
- Mesh refinement (all sizes / 1.5) changes the dome pressure by 2 % and the face temperature by 0.3 K: mesh-converged to engineering accuracy, though not tested inside the thin gaps. The glass fume number moves 12 %, so use it only to compare cases.
- The energy balance closes to within 0.1 % and the fume-scalar balance to within 0.25 % in every case. A from-scratch re-run of the baseline reproduces it to 0.05 K.
- Steady RANS of an unsteady plume: fields are averaged over the last 600 iterations; the face temperature varies 0.02 to 0.27 K over them (0.72 K in the 2 mm-gap case). The k-ω convection scheme moves the face by +0.4 K. No transient run was made.
- Not run: the lifted-lid cases, a no-radiation case, a laminar case.

**Agreement with the 1-D model** (`analysis/model/README.md`, reviewed 23 Nov). The model's heat pickup and make-up calibration now come from the reviewed CFD, as do this document's, so the two agree by construction on those. On the D3 cartridge the model gives 107 Pa at Medium 4.0 L/s against this document's 113 Pa; the 6 Pa difference is two geometric readings and the distributed friction (6.1). The model over-predicts the mean glass temperature (its air-wash film parameters are placeholders), so this document takes glass temperatures from the CFD.

**Not modelled at all:** the D3 basket and slot exit (5 mm separation behind the cap skirt); a separated band entry; High on the final geometry; the D3 cartridge interior; the filters and fan (outside the domain); the 3-D exterior of the puck; draughts; tilt or a lifted lid; gas; fan-off; food and steam bursts; condensation.

### 9.2 CFD to run

Lead §8.8 sets what the final-geometry CFD must report: dome under-pressure at each speed with a sealed rim; the short-circuit fraction into the band; dome-air temperature and humidity at 0.3 g/s; recirculation from the outlet back into the inlet.

| ID | Case | Pass / fail |
|---|---|---|
| CFD-1 | Final geometry (R 172 glass, r 74 slot exit, Ø148 basket), axisymmetric, Low / Medium / High, sealed rim (laminar seepage 0.1 to 0.2 mm), 230 and 260 °C pan; exterior domain round the puck so the 360° outlet and inlet are both in the model; report dome-air temperature and humidity at 0.3 g/s; record the rim, trim-band and glass-edge temperatures. Run on the section-8 geometry with the radial pack (Low, Medium, High, a leaky seat, a 260 °C pan and two fixes): its dome-side results are quoted for D3 (lead 9.2). **Status: dome pressure, inflow and no escape pass; fog margin (−18 K) and recirculation (90.6 %) fail.** Repeat on the section-10 geometry (lead 10.5 criteria) | Dome ≤ −5 Pa at Low and within −8 to −18 Pa at Medium; inflow at every rim gap; no escape through any opening; cartridge face ≤ 80 °C at Medium / 230 °C; fog margin ≥ 5 K; outlet-to-inlet recirculation ≤ 10 % in still air |
| CFD-2 | Air-wash short-circuit: make-up air reaching the band within one pass. **Status: 100 % on the section-8 basket, also with a 10 mm cap lip and with the band lowered to z −26 to −33.** Next runs: the CFD fix study on the lead 10.2 geometry (stepped basket, 2 mm nozzle at r 76), then the pre-authorised fallbacks of lead 10.4 in their order | Lead 10.5: ≤ 20 % short-circuit, half or more of the make-up air past r 120 or below the dish first; flushing ≥ 2 L/s; dome dew point ≤ 65 °C; no condensation on the glass (≥ 5 K margin); dome suction ≥ 5 Pa at Low; the same result from a hot start and from the short-circuit solution. **The gate for the cap and basket design** (Issue 1) |
| CFD-3 | 3-D puck exterior with outlet and inlet, still air and a 0.3 m/s cross-draft, with the exhaust at its working-air-wash temperature. **Status: the axisymmetric exterior case already gives 90.6 % re-ingestion in still air (72.7 % before the review).** Next: the lead 10.3 one-drum puck with its 4 mm outlet seam | Re-ingestion ≤ 10 % (still air, lead 10.3), ≤ 20 % (draft); air at the head underside ≤ 45 °C at Medium (Issue 2) |
| CFD-4 | Lid tilted 20 / 30° on its far rim at Medium and High, open-pan plume 8 to 12 L/s | Report the capture fraction. Informative only (tilt-boost is deleted); it feeds the user guidance in section 8 |
| CFD-5 | Fan off, no check-skirt, 100 °C vapour source | Where the flow leaves; plume temperature at the head |
| CFD-6 | Gas: annular burner plume 1.2 / 2.6 / 3.5 kW around a 28 cm pan | Make-up temperature at the puck foot; ≤ 60 °C at medium flame |
| CFD-7 | **D3 cartridge interior**: band, down-gap, U-turn, dirty plenum, pack as a porous zone, wedge and chimney foot, axisymmetric, at Medium and High | Down-gap + U-turn + plenum within ±30 % of 6.1 (12.2 Pa at Medium 4.0); flow through the pack uniform to ±15 % across the field; droplet path at the U-turn |

Transitional slot jet (Re 350 to 950): check with fog and a laser sheet, not with RANS alone (K03).

### 9.3 Prototype tests and gates

| ID | Test | Method | Pass / fail |
|---|---|---|---|
| **F0 (Gate 0, first milestone)** | Filter rig | Printed Ø100 duct, **Delta BFB1012VH bench blower** (required, lead 9.7) and your V1 blower, orifice; media flat sheets at 5.3 cm/s, then cartridge discs (cut from a mini-pleat panel) in a printed basket at cold-equivalent Low, Medium and High flows; PMS5003/SPS30 up/down, incense and heated-oil smoke | Rig repeatability ± 5 % in Δp and ± 5 points in efficiency |
| F1 (gate for D3) | Particulate grade and pack | F9/E10-low glass vs E10 glass vs charged H12-H13 composite: fresh, after IPA discharge (ISO 16890-4 style) and after 24 h at 85 °C. Then the Ø132 × 10 mm pack, and the basket + cartridge path (band to the top of the honeycomb) | Selected media: flat-sheet Δp ≤ 50 Pa at 5.3 cm/s; pack Δp (media + channels) ≤ 42 Pa at 4.0 L/s cold (design 38 Pa); basket + cartridge path ≤ 72 Pa at 4.0 L/s cold (design 66 Pa); **PM2.5 by mass ≥ 65 %, PM1 ≥ 55 % discharged** |
| F2 | Carbon | Honeycomb 200/300 cpsi and 16/22 mm vs a granular ring mock-up; toluene or ethanol probe with a PID or SGP41 pair; bacon and fish odour panel (n ≥ 6, blind) | ≥ 45 % initial single-pass at Medium; panel: lid-on at least 2 points better than an open pan on a 6-point scale at 1.5 m |
| F3 | Loading | 25 standard cooks (K03 bacon + steak protocol); weigh the cartridge to 0.01 g; Δp and rpm/power at fixed flow after each; inspect the pack underside and the tray for grease drainage | Media Δp ≤ ×2 after 20 cooks; rpm/power estimator flags ×2 within ±15 %; grease drains to the tray, not into the down-gap |
| A1 | System curve | Full stack on the Rev A mule, cold and hot; dome pressure taps | Medium ≤ 99 Pa hot at 4.0 L/s (≤ 74 Pa cold at 4 L/s, its cold equivalent on this stack: cold/hot = 84/113) is the requirement; the D3 design is 113 Pa hot / 84 Pa cold (Issue 3); every element within ±25 % of 6.1 |
| A2 | Containment and the dome sweep | Smoke pencil and fog at the rim, spouts and slot; 10, 11, 12 and 12.5 in pans (the 12.5 in seat with a cast or printed rim ring, lead 9.7); spouted skillet; fog injected into the fresh-air gap to see where the make-up air goes. **Lead 10.7: a timed fog test of the dome sweep on Rev A** (visible fog fed at the pan floor, timed clearance) before the basket and cap tools are frozen, on the clear PC dome drilled with the lead 10.4 fallback hole ring (taped shut; opened for one run the same day); D3 as drawn, then the section-10 basket and nozzle cap (`docs/build_and_test_plan.md` T5) | Inflow everywhere at Low; no visible escape at Low to High (lid seated); **the fogged make-up air reaches the rim before it enters the basket**, and the dome clears in the time the build plan derives from lead 10.5 (Issue 1) |
| A3 | Heat, and the gas-stove test | Induction, radiant electric, gas 1.2 / 2.6 / 3.5 kW; 230/260 °C cast iron, steak and bacon; thermocouples on exhaust, glass (inside and outside), glass edge, rim and trim band, tray, cartridge face, cap and potting, deck, head, cell. On gas the fire stop only logs, the cell is the dummy, and a second person stays at the hob with the fire kit (lead 9.4: no gas cooking with the fire stop enabled until this test has set the thresholds) | Exhaust ≤ 75 °C at Medium (electric, 230 °C); ≤ 85 °C continuous on electric/induction with the step-up working; hot-side parts ≤ 120 °C; gas maximum recorded to set the fire level (provisional 150 °C), the rate-trip arming point (provisional 120 °C), the 170 °C thermostat and the gas rating; rim ≤ 230 °C |
| A4 | Fog and rain-back | Cold lid on a steaming pan; 8 min sear; weigh the tray | Glass clear within 2 min at Medium; no drip-back onto food |
| A5 | Noise, and the Medium set-point | 1 m, background ≤ 30 dBA, over a table and free-field equivalent; third-octaves; 7530 vs printed wheel; hard-mounted vs grommets; dome tap test. Set Medium between 3.6 and 4.0 L/s (lead 9.3) | **Medium ≤ 45 dBA** at the chosen set-point; goals Low ≤ 41, High ≤ 52 dBA; no tone more than 6 dB above adjacent bands |
| S1 | Cell in use | Dummy aluminium 18650 with thermocouple, then a live cell; 3 normal cooks back to back; live test aborted at 55 °C (lead 9.5) | Cell ≤ 45 °C; grip head ≤ 50 °C |
| S2 | Fan-off abuse | 60 min boil and 30 min dry 250 °C pan, fan off and flat battery, induction and gas, without the check-skirt (the skirt only as an optional extra run); measure the outflow through the fresh-air inlet; dry the wetted pack and re-measure its Δp. **SAFETY:** dummy cell first; live cell only in a fire-safe area, aborted at 55 °C | Dummy cell ≤ 60 °C (goal) / ≤ 75 °C (must); TCO opens ≤ 77 °C; cap, potting and frame ≤ 150 °C with no deformation; outflow through the inlet measured; pack Δp back within 10 % once dry |
| S3 | Fire | Small measured quantity of oil ignited under the lid, on the metal mule dome (never the PC dome). **SAFETY: this is a deliberate oil fire. Never at home, never in any kitchen, and never run by the founder alone.** Only at a test lab (a fire-rated bay or outdoor fire-training area with a trained operator, for example a university fire-protection lab or the safety lab at a preliminary design review), after week 8; class K and CO₂ extinguishers and a metal cover at hand; never water on oil (`docs/build_and_test_plan.md` 4.20). At home the trips are checked with controlled heat and no flame (build plan T16) | Fan stops ≤ 3 s after flame reaches the basket; no flame past the mesh; flame out ≤ 60 s with the lid on |
| S4 | Mechanical / life | 10,000 oily lift cycles; 200 N / 3 N·m bayonet; hub-to-glass slip torque ≥ 3 N·m; 3 × 0.9 m puck drops; glass thermal shock from 180 °C into a cold rinse × 5, fragmentation (**SAFETY:** behind a shield, eye protection); 300 dishwasher cycles (dome with rim and trim band, basket); dome fit in a standard dishwasher rack | No release, crack, slip or cell exposure; trim band stays on its rolled edge and does not corrode |
| E1 | Electrical | High at a 3.0 V cell (no protection trip); C-to-C charging; VBUS and Hall interlocks with the MCU erased: the load switch gives a true off (fan rail at 0 V); button and ring logic of 5.3.4, including a cap held down for 60 s; open and short the exhaust NTC while running (High, red blink, hold-to-off still works); force a fire stop, then plug and unplug the cable, remove and refit the puck, and reset the MCU with the exhaust probe held above 60 °C | All pass; the fan stays off and the ring stays in fire stop until the exhaust is below 60 °C and the cap is pressed |
| E2 | Runtime | Scripted typical cook to cut-off | ≥ 8 cooks new |
| U1 | Users | 8 to 10 users (≥ 3 small hands), oily fingers and an oven mitt: first use of the one button without instructions (start, change speed, off, read the speed from the ring, read the amber and red states), lift by the 10 mm neck, tilt to 90°, set down, filter change and reset, knuckle temperature; tall food (food headroom) | ≥ 8/10 succeed unaided; knuckle air ≤ 45 °C |
| G1 | Glass RFQ | Two lid factories: Ø280 × 3.0 mm, Ø92 hole, R 172 (66 mm rise) or a stock 62 to 68 mm-rise form | Written confirmation of the hole; ΔT ≥ 180 K thermal shock; sample price ≤ $30, production ≤ $3.5 at 1k |

### 9.4 Schedule

Week 0 starts Monday 23 November 2026. The calendar dates assume no break; the holiday period and the university calendar push them back one-for-one.

| Week (starting) | Phase | Work |
|---|---|---|
| 0 (23 Nov) | Set-up | The CFD fix study on the lead 10.2 geometry starts (Issue 1). RFQs: glass × 2 (written hole confirmation, D2), filter OEM (flat mini-pleat disc at the section-10 sizes + honeycomb; frame material), fan OEM (5.1; points re-issued with D4), stamping house (trim band now; the stepped basket held for CAD V4). Order the Gate 0 and Rev A lists, with the Delta bench blower. Book the patent attorney's read |
| 1 to 2 (30 Nov, 7 Dec) | **Gate 0** | F0 rig and F1 flat sheets and cut mini-pleat discs with the Delta blower and the V1 blower; A1 cold system curve at Low, Medium and High; the passive-plus-blower gas survey (K03) |
| 3 (14 Dec) | **Rev A** | Works-like mule (metal basting-cover dome, CBM-7530BF-150 puck) on electric/induction: A2 first (the timed fog test of the dome sweep, lead 10.7, on the PC dome with its taped hole ring: D3 as drawn, the hole ring open, then the section-10 basket and nozzle cap as soon as CAD V4 releases them), A3 (electric), A4; A5 with the 7530 to set the first Medium value |
| 4 (21 Dec) | **Gate** | Basket and cap for Rev B chosen from the CFD fix study and the fog test: the section-10 baseline or one of the lead 10.4 fallbacks (lead's ruling); media confirmed (D3, F1); first carbon read (F2); first Medium noise read and set-point (A5); fan RFQ replies; CAD details of 6.1 decided |
| 4 to 8 (21 Dec to 18 Jan) | **Rev B** | Looks-like, works-like unit (clear PC dome, fan-on only; printed floating-disc puck and grip head; printed wheel on a small outrunner with a sensorless ESC, or the 7530 under the taller cap; electronics tethered from the Rev A box until the in-head board arrives; donor all-silicone rim plus a cast or printed 12.5 in ring; three-segment ring). On the PC dome, fan-on and electric/induction only: S1, F2, F3, E1, E2, U1. **S2 (fan-off abuse, gas) never on the PC dome:** run it with the Rev B puck on the Rev A metal dome (same interface), dummy cell first. **S3 (fire) is a lab test after week 8**, never at home (9.3). A3 on gas follows the lead 9.4 rule (5.3.4) |
| After Rev B | **Glass samples** | Repeat A2 to A4 and S2 to S4 on the tempered samples from the lid factories |
| 8 (18 Jan 2027) | Freeze | Freeze for tooling quotes, if the gates have passed, the air-wash fix meets the lead 10.5 criteria in the CFD fix study and in the fog test, CFD-3 shows 10 % or less recirculation on the frozen puck, and CFD-7 or the rig has checked the cartridge losses |

---

## 10. Rejected alternatives

| Alternative | Why rejected |
|---|---|
| C1/C2/C3 holes of 110 to 112 mm; the CAD's 112 mm in 270 mm glass | Break the one-third tempering rule (lead note 3a); C1's would need ≥ 336 mm glass |
| C1 spin-curled stainless collar on tempered glass | Unproven process at the weakest zone of the glass |
| C1 separator shelf through a 100 mm bore | Geometrically impossible (judges); replaced by the cartridge cap below the glass |
| Radial pleated cylinder (D1, D2) | Does not close under the R 172 dome: the sloping slot floor cuts into the pack, potting takes 20 to 30 % of an 18 mm pack, and Medium missed its pressure and noise budget (lead 9.2). Replaced by the flat mini-pleat disc |
| Hot-melt bead pleat spacers; PA hot-melt potting | Moulded combs hold the pleat spacing; the pack is potted with polyurethane or silicone rated 140 °C or more (lead 9.2) |
| Silicone check-skirt on the air-wash slot in the baseline (C4) | A thin flap in a greasy zone, unproven. The run-on handles the fan-off heat soak. Kept only as an optional experiment (lead 9.2) |
| Hand-pleated radial star for prototype cartridges | Not needed: discs are cut from an off-the-shelf mini-pleat panel (lead 9.2) |
| Catalog 7530 blower in production (C2) | Duty law gives 47 to 51 dBA at Medium; 70 °C rating; no High (P01, judges). Rev A mule and Rev B fallback only |
| 97 × 33 blower in production | Needs a Ø135 puck and +95 g; long lead times. Fallback only (D6); at 1,098 g it breaks the mass limit |
| Combi media, carbon in the pleats (C1, C2, C5) | Thick laminate chokes the pleat channels and halves the media area (model §3; judges) |
| Judges' granular carbon ring around the wheel (10 mm 6×12 at r 47 to 57) | About 75 cm² of face at 0.63 m/s; Ergun with sphericity 0.7 gives **about 63 Pa at Medium**. A useful ring needs ≥ 100 cm² of face and about +10 mm of puck height (D4) |
| Packed granular bed across the face | About 600 Pa (K06) |
| Top-loaded deep disc through the hole (C3; design judge's 78 mm × 40 mm pack) | Area capped by the hole (about 0.10 m² at a Ø92 hole), adds about 12 mm of puck height for the inlet plenum, and leaves no low-Δp place for carbon. The D3 disc loads from below, inside the Ø148 basket |
| HEPA/H13 glass | About 290 Pa at 5.3 cm/s (P02) |
| Charged PP electret as the primary particulate stage | Low Δp (P02: 16 to 33 Pa) but oil and > 70 °C discharge it to about 25 to 45 % MPPS. Kept as an F1 candidate only |
| ePTFE membrane | About 100 Pa at 5.3 cm/s and blinds with grease (P02) |
| Two consumables (C3) | User cost and complexity; single cartridge chosen |
| C3 148 × 70 mm module; pouch cell over the fan | Bigger than V1; pouch cell in the fan-off plume |
| C4 PSU dome; power-ring cells; 178 mm lens; cap as grip | BPA-based polymer on the food side; hottest cell location; hides food; no hook grip |
| C5 side "Sidecar" handle | 1.2 kg on a 436 mm lever (1.9 N·m); handle root in flue gas; tilt-capture gain unproven |
| Rear-only louvre exhaust (C2) | Directional, user must orient it; breaks the wheel's axisymmetric back-pressure (K04 §11.3) |
| Thermostat-loop Auto | Exhaust temperature barely responds to flow (about 3.5 K per L/s), so the loop would sit at High every sear |
| User-visible Auto; D1's "Auto plus Max" scheme; the 2.5 L/s Simmer floor | Lead §3: one button, three speeds; protection runs silently instead. Simmer existed only inside Auto |
| Tilt/lift boost and the accelerometer in the baseline | Lead §3: deleted from the user interface; accelerometer optional, not in the baseline |
| Dead-front battery and filter icons | Lead 9.6: the ring's colours carry those states |
| Bulbous pebble puck with a G2 R10 shoulder; light spill onto the neck | Lead §4: floating discs with near-vertical sides and a recessed black neck |
| D1's taller module (65 mm), shallow R 210 glass and deep basket | Lead §8: food headroom, wider pan range and a lower silhouette |
| Fixed 7.5 L/s Boost | 257 Pa, 7,140 rpm, 9.7 W and 55.7 dBA on the D3 stack: noise and power cost with no proven use (C2 §15) |
| $49 and $69 price tiers | Lead D8. After fees and fulfilment they carry at most $6 to $17 ($49) and $19 to $30 ($69) of landed cost (K12 §10.1); no first-campaign volume lands that low |
| TP4056/DW01 modules, MT3608, XL6009 in the build | Nuisance trips at 3.0 to 3.6 A; MT3608 is about 3.6 W at 12 V (P03) |
| JST-PH pack connector | A 2 A-per-contact family (K08); the pack connector must be rated 3 A or more (lead 9.6) |
| TPE seals | Seals in LSR (lead 9.8) |
| Adhesive-bonded rim trim band | Held by a rolled edge over a moulded bead (lead 9.8) |
| 3.2 mm glass with the trim band | 1,134 g, over the 1,100 g limit (lead 9.8) |
| One-shot 77 °C thermal fuse (C2) | Destroyed by one fan-off steam event; above the 35E rating (K11) |
| Firmware-only safety, or dock-switch finger protection | K11: safety must hold with the MCU erased; fixed guard and the load switch used instead |
| Ø300 glass with Ø100 hole | Not needed once the cartridge loads from below; kept as the G1 fallback (D2) |

---

## 11. Closed decisions

Closed by the lead engineer on 23 November 2026 (`docs/V2_lead_decisions.md`).

| # | Decision | What it means now | Still to confirm |
|---|---|---|---|
| **D1** | Dome: tempered glass for launch. The first prototype dome is a purchased clear polycarbonate dome (fan-on use only). A moulded PPSU "Light" dome stays a later option (about 760 g complete, lead §8.6) | Rev A uses a metal basting cover; Rev B the clear PC dome; then glass samples (lead §7) | Glass samples (G1) |
| **D2** | Glass Ø280 with a Ø92 hole; two lid factories confirm in writing. Fallback Ø300 with a Ø100 hole. R 172 or a stock 62 to 68 mm-rise form (lead §8.2) | Glass RFQs in week 0 | Written confirmation (G1) |
| **D3** | Particulate media: mechanical F9/E10-low glass | Flat sheets and cut mini-pleat discs for F1 | Gate F1: discharged efficiency per pascal |
| **D4** | Carbon: honeycomb plug in the single cartridge | 200 and 300 cpsi samples for F2 | F2 ≥ 45 % at Medium and the odour panel; if missed, back to the lead |
| **D5, 9.3** | Speeds: Low 3.0, Medium 4.0, High 6.0 L/s. Medium is a firmware set-point, tunable between 3.6 and 4.0 L/s to meet 45 dBA | Prototype firmware starts Medium at 3.65 L/s (5.3.4) | A5: Medium ≤ 45 dBA measured |
| **D6, 9.7** | Production fan: custom 80 mm backward-curved wheel and motor from a fan OEM. Prototype fans: V1 blower and the Delta BFB1012VH (required) on the bench; Same Sky CBM-7530BF-150 in the Rev A puck; Rev B: printed 80 mm wheel on a small outrunner with a sensorless ESC, with a taller cap for the 7530 as fallback | Fan RFQ in week 0 at the D3 duty; prototype fans in 4.4 | RFQ replies by week 4 |
| **D7, 9.5** | Cell: one protected 30Q-class 18650 in the grip head; protection rated 5 A or more (flat-top cell plus a separate 1S protection board if no protected 30Q can be bought) | Pack-house RFQ before Rev B | S1, S2 |
| **D8** | Retail $99, launch $89, limited $79 early-bird; no $49 or $69 tiers; cartridges $9.99 each, $24.99 for three | $79 does not carry the landed cost at 1k to 5k units (4.3) | Volume and the cost-down |
| **Controls** (lead §3, 9.6) | One button (the floating cap); first press Medium; short press steps Medium → High → Low → Medium; hold 1 s off; three-segment ring; no user-visible Auto; no tilt-boost; protection automatic and silent; accelerometer optional, not in the baseline; no dead-front icons | 5.3.4, 7.7 | U1, E1 |
| **Styling** (lead §4, §8.5) | Floating discs: Ø123 puck on the shadow gap; Ø74 grip head (about 23 mm) on a recessed black Ø50 neck (10 mm); three-segment halo; frit band; tea-strainer basket; at most three bands; reads as a lid with a low knob | 2.4; CAD update list (Appendix B) | Renders against the 0.38 proportion rule |
| **Geometry** (lead §8.1 to §8.4) | Food headroom ≥ 30 mm on every pan; pans 10 to 12.5 in; Ø280 R 172 glass; rim r 126 to 165 with a brushed-stainless trim band, all-silicone fallback | Sections 3, 4, 6 | CAD fit; Issues 7 to 9 |
| **Cartridge** (lead 9.2) | Flat mini-pleat disc with up-flow: field Ø132 in a Ø140 frame, 10 mm pleats at 2.5 mm pitch, about 0.10 m²; Ø148 basket; cap cone as the slot floor; check-skirt removed from the baseline; prototype discs cut from a mini-pleat panel | 2.2, 2.3, 3.2, 5.2, 6.1 | F1, F3, CFD-7 |
| **Mass** (lead §8.6, 9.8, 10.6) | Hard limit 1,100 g with 3.0 mm glass; the 950 g target is withdrawn for the glass version; 3.0 mm glass is the baseline. Lead 10.6: target 1,100 g, hard limit 1,120 g once the 10 in seal fin is extended | 4.2: 1,098 g [CAD v3] | CAD weigh-in; Issue 4 |
| **Temperatures** (lead 9.4) | Hot-side parts rated 120 °C continuous; step up one speed above 85 °C exhaust; fire trip provisional 150 °C, rate-of-rise trip armed only above 120 °C, both set from the gas-stove test; no gas cooking with the fire stop enabled until then; exhaust-sensor fault → High, red blink, the user can still switch off | 1.3 R12, 5.3.4, 6.3 | A3, E1 |
| **Electronics** (lead 9.6) | 12 white, 6 amber, 3 red halo LEDs; pack connector ≥ 3 A (not JST-PH); load switch in the fan supply driven by the hardware interlock chain; MCU with 24 to 32 pins; no dead-front icons; prototype ring 24 pixels | 5.3.1, 5.3.2, 7.7 | E1 |
| **Cost authority** (lead 9.1) | `docs/BOM_and_cost.md` is the cost authority (the lead's section-8 figure: ex-works about $48.5 / $37.3 / $33.0 at 1k / 5k / 10k, tooling about $95k); the spec cites it. On the D3 parts it now gives $49.26 / $37.90 / $33.58 and $94k | 4.3 | Issues 11, 28 |
| **Airflow fix** (lead 10, binding, after D3) | One seat plane; stepped basket; wider cartridge sealed on a ledge; 2 mm nozzle at r 76; one-drum puck with a 4 mm outlet seam; pre-authorised fallbacks; success criteria 10.5; fog test and hole ring on Rev A (10.7) | Header; 0.1; 9.2 to 9.4. Sizes and budgets follow in D4 | CFD fix study; A2 (build plan T5); Issue 28 |
| **Explain-it rule** (lead §8.7) | Plain labels first for everything the founder reads | 0.2, 2.3 | |

**Targets that stay (lead §5 as amended by §8 and §9):** about 60 mm above the glass; complete lid ≤ 1,100 g with 3.0 mm glass; Medium ≤ 45 dBA at 1 m (to be measured); temperatures per lead 9.4 (lead §5 says "9.3", Issue 20).

**Rules for every document (lead §6, as amended by 9.2):** performance figures are estimates until measured; smoke filtration is quoted as about 65 to 85 % of smoke mass per pass and odour as about half per pass, never "eliminates"; the check-skirt is no longer in the baseline and is tested only as an optional experiment; every part or price is marked web-confirmed, recalled or unverified; no V2 specifics in public before the provisional filing.

**Still open.**
- **Air-wash short circuit** into the basket band: lead section 10 sets the fix (stepped basket, nozzle); it must meet lead 10.5 before the cap and basket are frozen (CFD-2, A2; Issue 1).
- **Exhaust drawn back into the fresh-air gap** (about 91 % in the reviewed CFD): lead 10.3 separates outlet and inlet; target 10 % or less (CFD-3; Issue 2).
- **Medium set-point** between 3.6 and 4.0 L/s (A5; Issue 3).
- **Mass margin**: 2 g, and the thicker gaskets would use it up (Issue 4).
- **Exhaust reveal** 5 mm (decision record) or 4 mm (CAD v3) (Issue 5).
- **Battery access**: side drawer or service top cap (Issue 12).
- **Rim** finish: trim band baseline, all-silicone fallback; the founder likes both.
- **Patent:** the attorney's read of US 12,185,869 B2 and the provisional filing.
- **Firmware:** the guardian's "rising fast" number and the run-on / guardian alternation (Issue 19).
- The tracked items of lead 9.8 (11.1) and the other items in "Issues found in the spec".

### 11.1 Tracked open items (lead 9.8)

To be resolved in CAD and with suppliers, not hidden.

| Item | Requirement | Status in D3 |
|---|---|---|
| Glass gaskets | 1.5 to 2 mm thick to take glass waviness | Specified (7.1, 4.1). CAD v3 still draws 1.2 mm; the thicker gaskets add 3 to 7 g (Issue 4) |
| Hub-to-glass slip torque | ≥ 3 N·m, with a locking tab on the nut | Requirement in 7.1, R22 and S4; the tab is to be drawn in CAD |
| Wheel-to-bellmouth running gap | ≥ 1 mm allowing for grommet sag | 1.09 mm nominal in CAD v3; the sag allowance is still to be checked |
| Basket finish | Order: bead-blast, weld, electropolish, passivate | In 4.1 and the stamping RFQ |
| Seals | Liquid silicone rubber, not TPE | 4.1, 7.4 |
| Rim trim band | Held by a rolled edge over a moulded bead, no adhesive | 2.4, 3.2, 4.1; S4 |
| Light guide | Material and flammability class | Open (Issue 13) |
| Cartridge frame | Must it be flame-retardant, or metal? | Open: ask the filter OEM and the test lab (Issue 13) |
| Glass thickness | 3.0 mm is the baseline (3.2 mm with the trim band would exceed the mass limit) | 3.0 mm; 3.2 mm with the trim band is 1,134 g |

---

## Appendix A. Numeric corrections carried into this specification

| Source | Error found (judges, audits, this work) | Treatment here |
|---|---|---|
| C1 | 112 mm hole in 276 mm glass (40.6 %); shelf cannot pass a 100 mm bore; media velocity quoted cold (8.3 instead of 9.5 cm/s); combi channels about 0.85 mm (+25 Pa); "70 to 85 % at 0.3 µm" is a charged figure; 0.060 m² gives 11 to 22 cooks; 10.6 W Boost trips TP4056; 6.7 (not 7 to 8) cooks with reserve; 43 dBA needs ≥ 3 dB unverified credit; pill handle cannot hold 18650 + PCB; rim 1.4 cm² is about 144 g, not 75 g; BOM omits contract-manufacturer overhead | Hole 92/280; cartridge from below; all flows carried as hot volume (5.12 L/s at Medium 4.0); pleat-channel loss modelled; discharged efficiency only; worst cell current carried with ≥ 5 A protection; reserve counted; noise with no credit; Ø74 grip head; rim mass from CAD; overhead in the cost model (`docs/BOM_and_cost.md`) |
| C2 | 7530 noise basis 2 to 6 dB low; blower $3.30 too low; 70 °C blower in 68 to 100 °C exhaust; 110 mm hole; floor ports 13.5 cm² gross (about 10 cm² net); 4 L/s exhaust 68 to 78 °C, not 65 to 70 °C; mass 1,106 g; basket $1.00 too low; TP4056 trips at Max; one-shot 77 °C cut-off | Custom fan; catalog blower as mule only; hot-side parts rated 120 °C (lead 9.4); hole 92/280; net areas net of ribs and posts; reviewed-CFD temperatures (73 °C at 4 L/s); mass from CAD; protected cell; resettable TCO |
| C3 | 30 % rim leak (real 1 to 5 %); 42 dBA needs −4.8 dB credit; pouch at 1C asked for 3.3 A; Auto to Boost at 72 °C conflicts with fire safety; exhaust about 2 mm above the intake; micro-perforated moulded grille not mouldable | Rim seepage about 0.1 L/s; no credit; 18650 with ≥ 5 A protection; separate fire-stop logic; outlet about 10 mm above the inlet; no grille (reveal + struts) |
| C4 | BOM sums to $36.9; Ergun with sphericity 0.7 gives about 80 Pa, not 49; 6 mm wheel-to-ring gap (0.075 D); PSU is BPA-based; cell estimates ignore radiation; hand-pleating E11 at 2.5 mm not realistic | Sphericity included in all Ergun checks; vaneless 0.15 D; PPSU only; cell kept out of the module; prototype discs cut from a mini-pleat panel, OEM samples for Rev B |
| C5 | Pleat channels about 0.6 mm (not 1.4); combi over-pleated (0.055 to 0.06 m², not 0.086); 43 dBA needs a −7 dB credit; charged efficiency quoted | Channel model; no combi media; no credit; discharged efficiency |
| Judges | Radial cylinder "OD 110 × ID 60 × 30 ≈ 0.13 m²": about 0.09 to 0.10 m² at 2.5 mm ID pitch | Re-sized: D1 OD 124 / ID 62 / 26 mm = 0.118 m²; D2 OD 140 / ID 62 / 18 mm = 0.103 m² net; D3 replaces the cylinder with a flat disc, 0.099 m² net |
| Judges | Carbon ring at r 47 to 57 "around the wheel" | About 63 Pa at Medium (Ergun); rejected (section 10, D4) |
| K06 | H13 electret "90 to 150 Pa": charged meltblown is 16 to 33 Pa (P02) | Charged media kept as an F1 candidate, rated on discharged efficiency |
| K08 | MT3608 "4 to 5 W at 12 V" is really about 3.6 W; TPS61022 limit is 6.5 A valley | Not used / sized from 6.5 A |
| P01 | BFB0712HH shut-off 248 Pa should be 243 Pa | 243 Pa used |
| P04 | SendCutSend's thinnest 304 is 0.76 mm | Prototype basket at 0.76 mm; production 0.35 mm stamped |
| CFD | Rim lift 0.75 mm gives 27 to 32 % rim inflow (realistic is 2 to 6 %) | Rim seepage about 0.1 L/s; CFD-1 with a sealed rim |
| CFD (D2) | D1 quoted "100 % capture" as a product-level CFD result and a jet that "turns across the food" | "No escape through any opening" with its conditions; the jet turns 31 to 37 mm above the pan floor (2.3, 9.1) |
| CFD review (23 Nov) | The original CFD runs had an unconverged energy equation: face temperatures 2 to 5 K high, heat into the air 7 to 9 % high, the "6 mm slot doubles glass fume" finding wrong | 9.1 uses the reviewed numbers; every D3 budget uses the reviewed heat pickup |
| D2 budgets (1-D model reconciliation) | Pre-review heat fit; the steam counted inside the flow in the humidity call (dew point 1 to 1.4 K high) and its heat left out; the clean pleat-channel factor kept at media ×2 (39 against 23 Pa at Medium); a fixed ×1.25 make-up factor | D3 script: reviewed heat with the steam in the energy balance; exact dry-air / vapour bookkeeping; channel factor recomputed for the loaded media; CFD-derived factor 1.315 |
| Lead 9.2 | "About 0.10 m² of media" | 0.110 m² gross by the disc formula, 0.099 m² net at 90 % usable (assumed) |
| Lead 9.2 | "Exit gap under the glass about 4 mm at r 74" with the cone ending at z −17.5 | 3.7 mm measured vertically to the glass underside; used as drawn (Issue 7) |
| Lead 9.2 | "3.6 mm annular gap between basket wall and filter frame" | 3.6 mm to the basket wall; about 2.9 mm clear of the flame-trap sleeve, which the budget uses (2.85 mm [CAD v3]; Issue 6) |
| Lead basis | "≤ $25 to 28 landed" at $79 to 89 | Not reachable at 1 to 5k units; re-stated as a 10k post-cost-down ex-works target ≤ $28.5 (`docs/BOM_and_cost.md` gets $29.60) |

## Appendix B. Inputs used, method notes, CAD update list

**Inputs read for D3.**
- `docs/V2_lead_decisions.md` (binding, sections 1 to 9), D2 (this file before the edit) and D1 (`docs/V2_design_spec_draft.md`).
- `docs/BOM_and_cost.md`, `bom_prototype.csv`, `cost_model.json`; `docs/electronics.md`; `docs/build_and_test_plan.md`; `docs/materials_cleaning_assembly.md`; `firmware/panhalo_proto/panhalo_proto.ino`.
- R01, R02; K03, K04, K06, K08, K09, K10, K11, K12, K14 (sections cited); P01 to P04.
- `analysis/cfd/README.md` (sections 1 to 14), `results.json` (the 11 reviewed cases) and `final/final_results.md` (the final-geometry runs, read after the first D3 draft).
- `analysis/model/README.md`, `v2_final.py` and `data/v2_final.json` (which already carries the lead 9.2 cartridge).
- `cad/out_v3/mass_table.json` and `checks.txt` of 08:23 UTC (D3 parts; read only).

**Still not available.** Research reports K05, K07, K13, R04, R06 and R07.

**Sizing script: `analysis/spec_v2/v3_spec_sizing.py`.** A copy of `v2_spec_sizing.py` set to the D3 geometry; it writes every number of sections 1.2, 3.3, 5.1, 6.1 to 6.4 and the mass of 4.2 to `v3_spec_results.json`.
- It uses the model's element functions: Idelchik perforated-plate and screen losses, the pleat-channel lubrication solver (symmetric V channels of the flat disc, recomputed for the loaded media), radial-slot friction integrated over the actual slot height, Sutherland viscosity and psychrometrics.
- Air-wash slot: the vertical gap between the roof (hub sleeve end, nut underside, glass underside) and the cap cone, 6.5 / 6.1 / 3.7 mm at r 42 / 58 / 74. No check-skirt.
- Make-up path: K-sum × 1.315, the CFD-derived factor of the 1-D model (mean of the three reviewed runs; band 1.0 to 1.76). Rim seepage laminar, 0.10 L/s at 10 Pa.
- Cartridge: down-gap 2.9 mm clear (3.65 mm to the basket wall less a 0.72 mm two-layer sleeve), 74 % of the flow entering above the pack bottom; dirty plenum 4.0 mm; pack 0.099 m² net; chimney foot 5.5 mm at r 33.5. Loss coefficients as in the model's data file (K 1.0 merging into the gap, 1.2 for the sharp turn, 0.5 plenum distribution, 1.0 turn into the chimney), plus laminar friction in the gap and both plenums, flow-weighted.
- Heat pickup: power-law fit to the reviewed CFD (P = 89.0 Q^0.634 W), the state with a working air-wash. The final-geometry CFD's 35 W at Medium is the short-circuited state and is not used; 0.3 g/s of steam entering at 100 °C; 180 / 260 °C pans ×0.68 / ×1.21; near-sealed rim ×1.06; gas: 45 °C make-up air and heat ×1.3 (LOW confidence).
- Fan: K04's 82 mm design-target curve scaled to 80 mm by the fan laws, with 24 % wire-to-air efficiency (K04 range 18 to 28 %) + 0.1 W; electronics 0.12 W; boost 90 %.
- Noise: K04 duty law minus 3 dB for the backward-curved wheel, fan law as a cross-check, about ±4 dB, no installation credit.
- Media: the model's "MERV 15 (~F9) mechanical" grade, 46 Pa at 5.3 cm/s, MPPS 70 %, quality factor 0.026 Pa⁻¹.
- Honeycomb: laminar square channels, Δp = 28.45 μLu/D_h² + one velocity head; NTU = 4·Sh·D·L/(D_h²·u), Sh = 3.5.
- Speed cap: the speed at which Medium delivers 90 % of its set-point flow with media ×2.
- Energy: the spec's window (85 % usable, 15 % protected reserve).
- Mass: CAD v3 groups when the table carries the D3 parts (it does since 08:23 UTC); the script's own estimate of the D3 cartridge (85 g) is a cross-check on CAD's 83 g.
- **Cross-check:** with the model data's readings (3.6 mm down-gap, 6.5 mm chimney foot, no distributed friction) the script gives 107.1 Pa at Medium 4.0 L/s, against the model's 107.0 Pa.
- **Note for the 1-D model:** now that `analysis/cfd/final/final_results.json` exists, `v2_final.heat_fit()` rescales its heat pickup to the final-geometry runs (about 35 W at 4 L/s, the short-circuited state). The D3 budgets deliberately keep the reviewed heat pickup of a working air-wash; any model result taken on the new basis describes the short circuit, not the design intent.

**CAD update list (D3).** Parameters in `cad/panhalo_v3.py`; the CAD is being rebuilt in parallel and already carries most of D3.

| Parameter or part | D3 value | CAD v3 (08:23 UTC) |
|---|---|---|
| Cap top cone | (r 42, z −13.5) to (r 74, z −17.5); for a 4.0 mm exit end it at z −17.8 (Issue 7) | Drawn as the lead's cone; exit 3.70 mm |
| Nut posts | 6 × Ø3, landing on the cap at r 58; locking tab against the hub | Posts at r 58; tab to add |
| Glass gaskets G1/G2 | 1.5 to 2 mm, LSR | 1.2 mm |
| Basket | Ø148, 0.35 mm; plain 3 mm band at the top; perforated band z −22.5 to −34, Ø3.0 holes about 40 % open; tray underside z −36 with a 2 mm lip | Ø148; Ø2.2 holes at 40 % |
| Frame and pack | Ø140 frame, Ø132 field, z −21 to −31, combs; **round the bottom edge of the frame R2** (6.1) | Drawn; edge not rounded |
| Chimney foot | Honeycomb face at z −15.5; **flare the foot** (6.1) | 5.5 mm, not flared |
| Dirty plenum | 4 mm (lead) or 4.65 mm to the tray top | 4.65 mm |
| Clean-air outlet | 5 mm reveal (lead §4) | 4.0 mm at +15 to +19 (Issue 5) |
| Check-skirt | Removed | Removed |
| Battery access | Common-tool removal (EU 2023/1542 Art. 11) | Service top cap (Issue 12) |
| Cell to PCB | ≥ 1 mm insulation gap | 1.15 mm |
| Wheel running gap | ≥ 1 mm allowing for grommet sag | 1.09 mm |
| Inlet guard to the blade leading edges | ≥ 4.5 mm | 3.8 mm |
| Halo | Chamfer ring r 33 to 37, three segments with opaque dividers; 12 white + 6 amber + 3 red LEDs behind it | Three segments, dividers drawn |
| Rim | r 126 to 165, seats at r about 128 / 139 / 149 / 158; trim band on a rolled edge over a moulded bead | Lid OD 332 mm |

## Appendix C. Changes from D2 to D3

**Key numbers, D1 → D2 → D3** (all estimates):

| Quantity | D1 | D2 | D3 |
|---|---|---|---|
| Height above the glass | 65 mm | about 60 mm | about 60 mm |
| Glass | R 210, 48 mm rise, 479 g | R 172, 66 mm rise, 533 g | R 172, 66 mm rise, 541 g with frit [CAD v3] |
| Lid diameter | 312 mm | about 330 mm | about 330 mm (332 [CAD v3]) |
| Pans | 26 / 28 / 30 cm | 10 / 11 / 12 / 12.5 in | 10 / 11 / 12 / 12.5 in |
| Basket / pack | Ø128.8; radial OD 124 × 26 mm, 0.118 m² | Ø145; radial OD 140 × 18 mm, 0.103 m² net | Ø148; **flat mini-pleat** Ø132 × 10 mm, up-flow, 0.099 m² net |
| Food headroom on the smallest pan | Basket 0.2 mm below the rim plane | Tray 30 mm above it | Tray 30.0 mm above it (37.0 to 37.9 mm on the larger pans) |
| Check-skirt | Experimental | Experimental | Removed from the baseline |
| Complete lid | 944 g | 1,078 g (allocation) | 1,098 g [CAD v3] |
| Medium system pressure / dome | 94 / −14.0 Pa | 109 / −13.5 Pa | 113 / −12.9 Pa at 4.0 L/s; 101 / −10.8 Pa at 3.65 L/s |
| Low / Medium / High rpm | 3,650 / 4,330 / 5,670 | 3,850 / 4,550 / 5,900 | 3,830 / 4,580 (4,320 at 3.65) / 6,050 |
| Low / Medium / High fan power | 1.28 / 2.13 / 4.70 W | 1.48 / 2.45 / 5.37 W | 1.45 / 2.50 (2.10) / 5.85 W |
| Low / Medium / High noise | 41.0 / 44.6 / 50.2 dBA | 42.3 / 45.9 / 51.4 dBA | 42.2 / 46.1 (44.9) / 52.2 dBA, ±4 dB |
| Medium speed cap; noise at "filter due" | 4,800 rpm; 47.3 dBA | 5,150 rpm; 48.9 dBA | 4,690 rpm for 3.65 L/s; 46.8 dBA |
| Exhaust at Medium, 230 °C pan | 74 °C | 70 °C (reviewed) / 74 °C (budget basis) | 73 °C at 4.0 L/s; 75 °C at 3.65 L/s |
| Cooks per charge (new / end of life) | 10.4 / 7.9 | 9.1 / 6.9 | 9.7 / 7.4 at 3.65 L/s; 8.9 / 6.7 at 4.0 L/s |
| Continuous Medium | 3.0 h | 2.6 h | 3.1 h at 3.65 L/s; 2.6 h at 4.0 L/s |
| Particulate life | 20 to 40 cooks | 19 to 39 cooks | 19 to 37 cooks |
| Fire stop | 140 °C; rate trip above 100 °C | 140 °C; rate trip above 100 °C | 150 °C; rate trip armed above 120 °C (provisional) |
| Cell discharge stop | 70 °C | 70 °C | 65 °C |
| Ex-works at 1k / 10k | $46 / $32 (D1 BOM) | $46 / $32 (D1 BOM) | $49.3 / $33.6 (`docs/BOM_and_cost.md`, D3 parts) |
| Air-wash short circuit into the band (CFD) | none (older CFD) | not run | 100 % in the final-geometry CFD (section-8 basket); D3 entry not run |
| Exhaust drawn back into the fresh-air gap (CFD) | not run | not run | 90.6 % (72.7 % before the CFD review) |

**Where the text changed.**

| Where | Change | Driven by |
|---|---|---|
| Header, 0 | Revision D3; basis (CAD v3, cost authority, final-geometry CFD); what to do now (air-wash short circuit first, Medium set-point, filter-OEM RFQ for the flat disc, the Delta blower, the three CAD details); plain-words fume path for the flat disc; headline table re-run; cost from `docs/BOM_and_cost.md` | Lead §8, §9 |
| 1.1 to 1.4 | Parts table (basket hooks onto the cap; no skirt); Medium set-point; every requirement re-estimated; R2 re-based on the 45 dBA pressure; R29 (short circuit) and R30 (recirculation) added from the final-geometry CFD; R12, R13, R22 to R24, R27 from lead 9.4 to 9.8; R25 from `docs/BOM_and_cost.md` | Lead 9.1 to 9.8 |
| 2.1 to 2.4 | Half-section and fume path rewritten for the flat mini-pleat disc (band, down-gap, dirty plenum, up through the media, wedge clean plenum, chimney and honeycomb); fan-off without the skirt; Ø148 basket; no icons; rolled-edge trim band | Lead 9.2, 9.6, 9.8 |
| 3 | Glass table at r 74; stack-up rows for the cap, frame, pack, potting, down-gap, plenum, basket and tray; gaskets 1.5 to 2 mm; running gap ≥ 1 mm; headroom per pan from CAD v3; velocity table re-run | Lead 9.2, 9.8; CAD v3 |
| 4.1, 4.2 | Masses from CAD v3; price columns removed (cost authority); LSR seals; basket finish order; cell, connector, LED and MCU lines | Lead 9.1, 9.5, 9.6, 9.8 |
| 4.3 | The spec's own roll-up replaced by a summary of `docs/BOM_and_cost.md` | Lead 9.1 |
| 4.4 | Fans per lead 9.7 (Delta required; Rev B outrunner wheel, taller 7530 cap as fallback); cartridges cut from a mini-pleat panel; Ø148 basket; tethered Rev B electronics; 12.5 in rim ring; flat-top 30Q with a protection board; 55 °C abort; 24-pixel ring; budget from `docs/BOM_and_cost.md` | Lead 9.2, 9.5 to 9.7 |
| 5.1 | Operating points re-run; RFQ points at the D3 duty; noise point at the set-point; running gap | Lead 9.3, 9.8 |
| 5.2 | Stage 2 rewritten for the flat disc; U-turn; potting seal; life re-scaled; G5 on the cap skirt | Lead 9.2 |
| 5.3 | Load switch; ≥ 3 A connector; 24- to 32-pin MCU; red LEDs; no icons; cell limits; fire-trip levels; sensor-fault rule; speed cap 4,690 rpm | Lead 9.4 to 9.6 |
| 6.1 to 6.4 | Budgets re-run with the D3 script on the reviewed heat pickup; the final-geometry CFD's dome state added beside the design intent; sensitivity table of cheap levers; model cross-check; gas paragraph against the 120 °C rating and the fire-trip arming | Lead 9.2 to 9.4 |
| 7 | Gaskets, slip torque, seal schedule in LSR without G6, cartridge-basket hook, drip path for up-flow, battery access, halo LEDs | Lead 9.2, 9.5, 9.6, 9.8 |
| 8 | User flow for the basket hook and the ring-only states | Lead 9.2, 9.6 |
| 9 | CFD table for D3; the final-geometry results (short circuit, recirculation, dome state) and lead 9.2; CFD-7 added; tests updated (F0 with the Delta, F1 pack and path limits, A3 gas rule, A5 set-point, S2 without the skirt, S4 slip torque, E1 sensor fault and true off); schedule | Lead 9.2 to 9.7 |
| 10, 11 | Rows added for the radial cylinder, skirt, icons, connector, seals, trim adhesive, 3.2 mm glass; closed-decisions table extended to section 9; tracked open items (11.1) | Lead §9 |
| Issues | Rewritten for D3 | This work |

---

## Issues found in the spec

Errors, contradictions and open consequences found while writing D3. Where D3 had to choose a reading or a number, the choice is stated here so the lead can overrule it. Ordered by importance. D2's issues that lead section 9 closed are not repeated (Revision notes).

| # | Where | Issue | What D3 does | Needs |
|---|---|---|---|---|
| 1 | Lead 8.8, 9.2; final-geometry CFD | **The air-wash short-circuits.** In the final-geometry CFD (section-8 Ø145 basket, band starting 0.7 mm below the slot-exit floor) 100 % of the make-up air turns straight down into the basket band at Low and at Medium; the jet stays on the glass only to r 74. The dome is flushed by about 0.18 L/s, so its air is replaced every 28 s (31 s at Low), not once a second. The dome air averages 156 °C with a dew point of about 90 °C (qualitative; 96 °C before the CFD review); water would condense on the glass next to the hub and on the basket; the inner glass averages 103 °C (118 °C maximum, outer surface up to 115 °C); the gas reaching the cartridge is cool (32 °C) and supersaturated, so the pack would get wet. A 10 mm cap lip, with or without the band lowered to z −26 to −33, still short-circuits 100 %. Lead 9.2 states that the dome-side flow is the same for D3. The D3 band starts 5 mm below the slot-exit floor behind the cap skirt: not modelled, but between the cases that failed | Every dome-side claim in this document (air change, dew point, fog margin, exhaust temperature, sear-not-steam) is labelled as the design intent, not yet achieved; the budgets keep the reviewed heat pickup of a working air-wash (6.3) | **Gate before the basket and cap are frozen.** The lead has ruled (section 10): the stepped basket with its fume entry below a solid flange and a 2 mm nozzle at the cap lip (10.2), with pre-authorised fallbacks (10.4). The CFD fix study and the timed fog test on Rev A (A2; lead 10.7) must meet lead 10.5 |
| 2 | Lead 8.8; final-geometry CFD (exterior) | **The exhaust comes back in.** 90.6 % of the exhaust leaving the 15° reveal is drawn back into the fresh-air gap 10 mm below it (the first report said 72.7 %; the CFD review corrected the outflow boundary condition). The make-up air is 35.6 °C, 10.6 K above the room (6.8 K of it from the recirculated exhaust, the rest from air warmed along the hot glass). That run used the cool 32 °C exhaust of the short-circuited case. With the exhaust imposed at 70 °C, as with a working air-wash, the share stays about 93 % and the make-up air is 70 °C; closing the loop gives roughly 97 °C make-up air in still air (an order of magnitude, from an axisymmetric draught-free model). The recirculated air is filtered, so no fumes escape by this route, but it returns heat and water to the dome and heats the hub, puck and cell side | Budgets assume 25 °C make-up air; R30 and CFD-3 record the miss | The lead has ruled (10.3): one drum, one 4 mm outlet seam at z +19 to +23 aimed 10 to 20° up with a sharp lower lip, inlet in the shadow gap at the glass; target 10 % or less. CFD-3 in 3-D with a draught; A3 records the make-up air temperature (TC1) |
| 3 | Lead 9.3; R2, R5, R11, R16 | Medium at 4.0 L/s needs 113 Pa and is estimated at 46.1 dBA (±4 dB, no installation credit), 1.1 dB over the target. 45.0 dBA is reached at 3.69 L/s. The lower set-point costs something: at 3.65 L/s the exhaust is 74.6 °C against the 75 °C limit of R11, and the dome air changes 0.95 times a second instead of 1.02; continuous Medium rises to 3.1 h | Prototype firmware starts Medium at 3.65 L/s (44.9 dBA); the budgets show 3.65 and 4.0 L/s side by side; three cheap CAD details (−6 Pa) listed in 6.1 | A5 early on Rev A to set Medium; CAD to adopt the rounded frame edge, the flared chimney foot and the 4.65 mm plenum (Medium then about 3.8 L/s) |
| 4 | Lead §8.6, 9.8; R18 | CAD v3 weighs the D3 lid at 1,098 g: 2 g under the hard limit, not the 1,050 to 1,090 g the lead expected. The 1.5 to 2 mm glass gaskets of lead 9.8 add 3 to 7 g and take it over. The puck (119 g) is heavier than D2's allocation (99 g), mainly its upper shell (41 g against 24 g) | Stated in 4.2 and R18 | A mass-down of about 10 to 20 g decided at the CAD weigh-in; candidates: the upper shell at a 1.2 mm skin (about −8 g), the basket at 0.3 mm (about −8 g), the cap wall. The all-silicone rim (1,053 g) remains the fallback |
| 5 | Lead §4 vs CAD v3 | The decision record specifies one 5 mm exhaust reveal. CAD v3 draws 4.0 mm (z +15 to +19), citing a "lead review" that is not in the decision record. 4 mm adds 2.9 Pa and 0.3 dB at Medium and puts the outlet at 3.9 m/s, over K04's 3 m/s rule | 5 mm kept in every budget; CAD value noted in 2.4, 3.2, 3.3 and 6.1 | Lead to confirm 5 mm or record the change in the decision file; if 4 mm stays, re-run the budgets |
| 6 | Lead 9.2; model data | Two readings of the cartridge differ from the 1-D model's data. (a) Lead 9.2 gives 3.6 mm between the basket wall and the frame, but the two-layer flame-trap sleeve inside the band leaves about 2.9 mm clear (2.85 mm in CAD v3). (b) The section under the chimney foot is 5.5 mm (honeycomb face z −15.5 to pack top z −21; 5.5 mm in CAD v3); the model takes 6.5 mm. With the model's readings Medium is 107 Pa, not 113 Pa | D3 uses the CAD-confirmed 2.9 and 5.5 mm | Model data to align. For a 3.6 mm clear gap: frame OD about 138.5 mm (pleat field about 130.5 mm, −2 % media) or basket Ø149.5 |
| 7 | Lead 9.2 | The cap cone ends at z −17.5 at r 74, where the glass underside is at z −13.80: the exit is 3.7 mm measured vertically (about 3.35 mm normal to the glass), not "about 4 mm". The reviewed CFD found 4 to 6 mm slots acceptable and a 3 mm slot worst for fume on the glass | 3.7 mm used as drawn | CAD to end the cone at z −17.8 for 4.0 mm (−0.6 Pa), or the lead to accept 3.7 mm; CFD-1 / A2 to check the glass |
| 8 | Lead §8.1 | "Glass ≥ 38 mm above the pan-rim plane between the basket and r 100": the glass underside is 36.5 mm above the 10 in plane at r 100 (38 mm at about r 98); the top surface is 40.2 mm. CAD v3 checks it against the top surface | Stated in 3.2 and R20 | Lead to say which surface is meant, or lower the 10 in seat by about 1.5 mm |
| 9 | Lead §8.5 | 126 mm above the 10 in pan rim is 0.380 of the 332 mm lid that CAD v3 draws (0.382 of 330 mm). The larger pans seat lower, so the lid stands 133.0 to 133.9 mm above their rims: 0.401 to 0.403 | Stated in R19 | Lead to confirm that the rule applies to the 10 in seat only (as CAD v3 assumes) |
| 10 | Lead 9.2 vs CAD v3 | The dirty plenum is "z −31 to −35" (4 mm) in lead 9.2; CAD v3 leaves 4.65 mm to the tray top, which saves 0.9 Pa | Budget uses 4 mm | Lead to accept 4.65 mm |
| 11 | Lead 9.1; `docs/BOM_and_cost.md` | Mostly closed: the cost authority now prices the D3 parts (flat disc with frame and potting, Ø148 basket, no skirt, red LEDs, load switch, ≥ 3 A connector, a 24- to 32-pin MCU in the cost-down) and has the Delta blower in the Gate 0 total. Still open: its flat-disc cartridge ($2.83 at 1k, $2.00 at 10k) misses R10 (≤ $2.5 / $1.8), and it is still a build-up, not a quote, inside K06's $2.5 to $5 plus $1 to $3 for a honeycomb | 4.3, R10, R25 quote the D3 figures | A filter-OEM quote for the flat disc; the section-10 re-cost (Issue 28) |
| 12 | 7.6; EU 2023/1542 Art. 11 | D2's side battery drawer does not fit (17.4 mm opening for a 19.3 mm pack, CAD v3). CAD v3 uses a service top cap that unscrews with the halo and button. That route must still allow removal with a common tool, keep IPX4, and survive the ring and button wiring being opened | Both described in 7.6 | Lead and CAD to choose; K11 to check the battery-regulation wording |
| 13 | Lead 9.8; lead §4 vs the tooling list | Open materials: the light-guide material and its flammability class; whether the cartridge frame must be flame-retardant or metal. Also from D2: the struts are to be matte black but are moulded in the graphite upper shell, and the black neck shares a family tool with the graphite head shells; the light guide needs its own polished tool | Flagged in 3.2, 4.1, 5.2, 7.7 | Test lab and filter OEM for the frame; tool-maker for the colour split |
| 14 | R5 | Low (42.2 dBA) and High (52.2 dBA) miss their goals of 41 and 52 dBA. The lead's binding noise target is Medium only | Kept as goals | Lead to confirm them as goals; A5 measures |
| 15 | Lead §8.4 | The dome assembly is about 330 mm across. Many dishwasher bottom racks take plates of about 30 to 33 cm [recalled] | Flagged in 1.1, R21, S4 | Check in S4 and U1 |
| 16 | Lead §8.5 heights | The 10 mm neck gives 10.2 to 10.4 mm of finger clearance under the head [CAD v3], below K14's 12 to 14 mm | Heights applied | U1 for the grip |
| 17 | Lead 9.4, 9.6 | The sensor-fault rule ("fan to High, ring blinks red, the user can still switch off") does not say what happens from asleep; D3 lets a press start the fan at High with the red blink, and the guardian cannot work without the sensor. The ring patterns for the sensor fault, low battery, charging, cartridge detected and no cartridge are proposals, now that the icons are gone | Stated in 5.3.4 | Lead to confirm; E1 and U1 |
| 18 | Lead D6, 4.4 | The CBM-7530BF-150 is rated to 70 °C, but over a 230 °C pan the exhaust it breathes is 73 to 78 °C at Low and Medium, so it runs above its rating even on electric. Bearing-grease life roughly halves per +10 to 15 °C (P01 §3.7) | Treated as a consumable mule fan | Accept, or run long Rev A tests on a cooler pan (about 53 °C at the face with a 180 °C pan at 5 L/s [CFD]) |
| 19 | 5.3.4 (from D1) | Run-on stops after 10 to 15 min even if the exhaust is still hot, but the guardian restarts the fan whenever the exhaust is above 50 °C; on a pan that stays hot the two can alternate without end. The guardian's "rising fast" has no number | Rules kept | Lead to set a guardian lock-out after a full run-on and a rate; test in E1 |
| 20 | Lead §5 | "Temperatures per section 9.3": the temperatures are in section 9.4; 9.3 is speeds and noise | 9.4 applied | Lead to correct the reference |
| 21 | Lead 9.2 (new with up-flow) | With the fan off, condensate from the honeycomb and chimney drips onto the clean face of the pack and must pass through the media | Drip path in 7.5; S2 re-measures the dried pack | S2 |
| 22 | Lead 9.2; 4.4 | No off-the-shelf mini-pleat panel has been web-checked, and its media may be a charged synthetic rather than glass | Cut discs used for fit, flow and pressure; glass sheets for F1 efficiency | Founder to buy and identify a panel |
| 23 | R13 | The upper grip-head cell estimate (46 °C) is above the 45 °C requirement | Unchanged | S1 decides |
| 24 | Lead D6; 4.4 | "Web scouting identifies [the V1 blower] as a 97x33 mm class part": P01 infers this from its ratings [EST]; no listing was found | Worded as an inference | Founder to measure the V1 blower |
| 25 | Lead §8.7 vs CFD | The plain explanation says the wash "sweeps down over the food"; the CFD (older geometry) shows it turns 31 to 37 mm above the pan floor and fumes join it by mixing | Plain words kept with the CFD caveat (0.2, 2.3) | CFD-1 and A2 on V2 |
| 26 | Lead §3, §4 vs K14 §4.3 | K14 recessed the cap 0.8 mm and used the accelerometer so an inverted lid resting on its head does not press the button. The lead specifies a flush cap and drops the accelerometer | Press-on-release and the 10 s reset window (5.3.4) so a held cap never starts the fan or resets the counter | Confirm in E1 and U1 |
| 27 | 1.4, brief | The brief's V1 module size, "141 × 112 mm plus a 90 mm handle arm", does not match the V1 STEP file measured in review: housing Ø130 mm, 80 mm tall above its base flange, 112 mm overall including the under-lid filter holder, arm 50 mm wide reaching 95 mm past the housing | Both given in 1.4 | Founder to confirm on the physical V1 |
| 28 | Lead section 10 (binding, after D3) | **Section 10 supersedes sections 8 and 9 for the basket, cartridge, air-wash nozzle, puck, seat plane and mass limit, but D3's sizes, budgets and masses are section-9 values.** Affected here: 2.2, 2.3, 3.2 rows 26 to 37, 3.3, 4.1 and 4.2 (basket, cartridge, rim, puck shell), 5.2 (frame Ø146, field Ø138, about 0.108 m², no down-gap), 6.1 (nozzle about +9 Pa at Medium; dome suction about 20 Pa; no down-gap loss), 6.2 to 6.4 (noise and energy follow the pressure), 7.3 and 7.5. Two consequences need the lead: with one seat plane every pan sits about 133 mm below the top, 133 / 332 = 0.40, over the 0.38 rule of lead 8.5; and the mass hard limit becomes 1,120 g. The BOM (`docs/BOM_and_cost.md` RA-30, RB-12, RB-13 and the basket tooling) and `docs/design_facts.json` still carry section-9 parts | A notice at the top; RFQs, tests and schedule follow section 10 now; sizes and budgets stay at D3 | Spec D4 with CAD V4 and the CFD fix study; BOM re-cost of the stepped basket, the wider cartridge and the nozzle ribs; the lead to rule on the 0.40 ratio |
| 29 | 5.3.4 vs firmware 0.3 (`docs/electronics.md` Issues 17 to 19) | D3 had a 1.5 K/s rate trigger on the step-up and multi-step floors, put the sensor-fault High above the battery derating, and did not say what a sensor lost while hot does. Lead 9.4 says only "step up one speed when the exhaust passes 85 °C". Firmware 0.3 steps up once (85 °C for 60 s, back below 82 °C after 30 s), lets the derating cap the sensor-fault High, and treats a sensor lost above 120 °C as a fire | 5.3.4 now matches lead 9.4 and the firmware | Lead to confirm the three firmware choices; A3 logs dT/dt to decide on a rate trigger; E1 tests them |

---

## Revision notes

**23 November 2026, D2 (and its independent review, same day).** D2 applied lead sections 1 to 8 to D1: the section-8 geometry, controls, floating-disc styling and prototype path. Its review adopted the re-converged CFD, rewrote the lithium safety notes to K08 §8.7, moved tests S2 and S3 off the PC dome, made the fire-stop latch persistent, corrected the cost labels and compared the prototype budget with `docs/BOM_and_cost.md`. Those changes are carried into D3 where they still hold.

**23 November 2026, revision D3.** Applies lead sections 8 and 9 throughout. What changed:
- **Cartridge (lead 9.2).** The radial pleated cylinder is replaced by a flat round mini-pleat disc with up-flow (field Ø132 in a Ø140 frame, 10 mm pleats at 2.5 mm pitch, 0.099 m² net), potted to the cap skirt, in a Ø148 basket with an 11.5 mm perforated band; the cap cone is the slot floor, exit at r 74. Half-section, air paths, plain-words explanation, dimension table, flow areas, part list, filter section, interfaces, seal schedule, drip path, user flow and tests rewritten for it.
- **Check-skirt removed** from the baseline everywhere (G6 deleted; the run-on handles fan-off heat soak; optional experiment only).
- **Budgets re-run** with the new script `analysis/spec_v2/v3_spec_sizing.py` on the reviewed CFD heat pickup: Medium 4.0 L/s 113 Pa, 4,580 rpm, 2.50 W, 46.1 dBA ±4 dB (no installation credit); the Medium set-point that meets 45 dBA is 3.69 L/s, and the prototype starts at 3.65 L/s (101 Pa, 44.9 dBA). Low 81 Pa / 42.2 dBA; High 189 Pa / 52.2 dBA. Exhaust 73 °C at Medium; dome air dew point 47 °C, 30 % RH. 9.7 cooks per charge at 3.65 L/s.
- **Mass** from CAD v3 (D3 parts): 1,098 g, 2 g under the limit (Issue 4).
- **Cost:** the spec's own roll-up removed; 4.3 now summarises `docs/BOM_and_cost.md` (lead 9.1); price columns removed from the part list.
- **Temperatures, cell and electronics (lead 9.4 to 9.6):** parts rated 120 °C continuous; step-up at 85 °C; fire trip 150 °C provisional with the rate trip armed above 120 °C; no gas cooking with the fire stop enabled until A3; sensor fault → High; charging 5 to 43 °C, discharge cut-off 65 °C, protection ≥ 5 A, 55 °C abort for live-cell tests, ≥ 1 mm cell-to-PCB gap; 12 white + 6 amber + 3 red LEDs; ≥ 3 A pack connector; load switch in the fan supply; 24- to 32-pin MCU; no dead-front icons; 24-pixel prototype ring.
- **Prototype route (lead 9.7):** Delta bench blower required; Rev B printed wheel on a small outrunner with a sensorless ESC, taller 7530 cap as the fallback; Rev B tethered electronics; 12.5 in seat on a cast or printed rim ring; cartridges cut from a mini-pleat panel.
- **Tracked open items (lead 9.8)** listed in 11.1; gaskets 1.5 to 2 mm, slip torque ≥ 3 N·m, running gap ≥ 1 mm, basket finish order, LSR seals, rolled-edge trim band, 3.0 mm glass applied where they bite.
- **D2 issues.** Closed by lead section 9 or by CAD v3: 2 (precedence, lead 9.1), 3 (gas design point, lead 9.4), 8 (costing, lead 9.1), 12 (head stack, fitted in CAD v3), 14 (Rev A metal, Rev B PC, lead §7), 15 (red LEDs, lead 9.6), 19 (bench blower, lead 9.7), 26 (sizing script, replaced by the D3 script), 31 (12.5 in seat, lead 9.7). Carried forward in a new form (D2 → D3): 1 → 3, 4 → 8, 5 and 32 → 9, 6 → 4, 9 → 25, 10 → 1, 11 → 13, 13 → 15, 16 → 26, 17 and 30 → 19 and 17, 18 → 17, 20 → 18, 25 → 23, 27 → 24, 33 → 11, 34 → 27. Superseded by the D3 geometry, by `docs/BOM_and_cost.md` or by the corrections in Appendix A: 7, 21, 22, 23, 24, 28, 29.
- **Final-geometry CFD (results of 08:46 to 08:56 UTC, read after the first D3 draft).** Its findings are carried into 0.1, 0.2, 0.4, R3, R29, R30, 2.3, 6.3, 9.1 to 9.4, 11 and new Issues 1 and 2: 100 % of the make-up air short-circuits into the basket band at Low and Medium, the dome is flushed only every 28 to 31 s, and 73 % of the exhaust is drawn back into the inlet gap. The budgets keep the reviewed heat pickup (the design intent, air-wash working), as instructed.
- `docs/design_facts.json` rewritten to the D3 numbers, including the final-geometry CFD results.

**23 November 2026, cross-document consistency and safety audit (D3 kept; no new design).** What changed:
- **Lead section 10** (added to the decision record after D3): a notice at the top, the RFQs of 0.1 and 9.4 (cartridge RFQ at the section-10 sizes, basket RFQ held for CAD V4, fan points to be re-issued), the timed fog test with the taped hole ring (0.1, A2, 9.4), the freeze criteria of lead 10.5, the 1,120 g limit of lead 10.6 and the single seat plane noted in 0.4, R18 to R20 and 11; new Issue 28. Sizes and budgets stay at D3 until D4.
- **Reviewed CFD numbers** (`final_results.md` review; lead 10.1): recirculation 72.7 % → 90.6 %, make-up air 41 → 35.6 °C, dome dew point 96 → 90 °C (qualitative), glass condensation margin −24 → −18 K, cartridge-inlet RH 240 → 224 %, volume above saturation 1.2 → 0.6 %, dew points of the fix runs 86 / 85 → 79 / 78 °C. High, the leaky seat and the 260 °C pan were run (D3 said not); High added to 9.1. The limits of the CFD (axisymmetric, steady, still air, passive steam, older radial cartridge inside the basket) stated in 0.4, 6.3 and 9.1.
- **Cost** (`docs/BOM_and_cost.md` now prices the D3 parts): ex-works $49.26 / $37.90 / $33.58 (was $48.51 / $37.32 / $33.04), cost-down $30.42, landed $69.60 / $52.08 / $45.97 at 25 %, delivered $88.62 / $70.40 / $64.05, tooling $94k, one-time about $202k, contribution and campaign size, cartridge $2.83 / $2.00 (R10 now **No**); prototype budget $660 / $1,014 / $2,949 = $4,623 (was $4,218). Issue 11 mostly closed.
- **Safety.** Prototype fuse 4 A → 5 A, as lead 9.5 and `docs/electronics.md` A7 (the 7530 draws up to about 3.4 A); the prototype cell current in 5.3.3; PC dome: 180 °C first run, 110 °C stop, and what to do if the fan stops; the gas rule written out in plain words; S3 (deliberate oil fire) is a lab test only, never at home or by the founder alone, and moved out of the Rev B weeks.
- **Firmware alignment (5.3.4):** step-up one step at 85 °C for 60 s with no rate trigger; derating above the sensor-fault High in the precedence; a sensor lost above 120 °C is a fire; guardian rate placeholder stated. New Issue 29 for the lead to confirm.
- **Rev B drive:** the 2212-class outrunner and ESC are in P01 (web-confirmed), not "none in P01".
