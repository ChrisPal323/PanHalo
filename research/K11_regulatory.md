# K11 — Regulatory, certification and platform rules for PanHalo V2

**Project:** PanHalo V2 redesign
**Workstream:** K11 — compliance path (US first, then Canada / EU / UK), platform rules, claims, IP housekeeping
**Date:** 23 November 2026
**Status:** complete as an expert-knowledge report; nothing in it was looked up today (see 0.1). Independently audited on 23 November 2026, also without web access: changes are marked "[corrected by auditor]" or "[added by auditor]" in the body, summarised in section 0.4 and listed check by check in "Independent audit notes" at the end of the report.

---

## 0. Read this first

### 0.1 Method and limits

- **No web access was available.** Everything below is written from working knowledge of the standards, regulations and test-lab practice, current to roughly mid-2026. I did not have the standards texts open. Clause numbers, table values, fees and dates are recalled, and are tagged accordingly.
- This field moves every quarter (state PFAS laws, battery take-back laws, tariffs, marketplace policies, EU "omnibus" postponements). Section 17 (VERIFY-NEXT) lists the exact checks to run when web access returns. Do not spend money against a [LOW] item before it has been checked.
- **Not legal advice.** This is compliance-engineering triage for a founder: what applies, what it costs, what to build into the design now, and which questions go to a test lab or an attorney.
- All arithmetic was run in a script (`K11_calc.py`, saved next to this report); inputs and formulas are also shown inline so the numbers can be re-derived by hand.

### 0.2 Confidence tags

| Tag | Meaning |
|---|---|
| [HIGH] | Standard, long-established value or rule that I am sure of |
| [MED] | Recalled from standards, regulations, datasheets or lab quotes; plausible, verify before relying on it |
| [LOW] | Uncertain; must be verified before any decision or spend |
| [my estimate] | Computed here; inputs and formula shown |

### 0.3 Bottom line

1. **No US law requires a certification mark on this product.** There is no federal requirement that a 3.6 V battery appliance be listed by a Nationally Recognized Testing Laboratory (NRTL: UL, Intertek/ETL, TÜV, CSA and others) [HIGH]. Listing is demanded by marketplaces, retailers and insurers, and possibly by California's air-cleaner rule (item 6). What **is** mandatory at any volume: lithium transport rules, the duty to report hazards to the CPSC, truthful and substantiated advertising, the federal battery-charger efficiency standard [MED], and California's cookware chemical disclosure [MED].
2. **A lithium cell above a stove is what every lab, insurer and marketplace will look at first.** The design must keep the cell inside its datasheet window (charge 0 to 45 °C, discharge typically up to 60 °C, some cells 75 to 80 °C [MED]) in normal use, and must stay safe with the fan off on a boiling pan. The second case is the hard one: with the fan off, steam leaves backwards through the air-wash gap at 0.3 to 1.7 L/s carrying 450 to 2,260 W of latent heat [my estimate, section 13.2]. That test will be run by any competent lab. Design for it now.
3. **Safety must not depend on firmware.** If an over-temperature or charge cut-off exists only in the microcontroller, the lab has to evaluate the software to IEC 60335-1 Annex R / UL 60730-1 Annex H (class B) [MED], which is slow and expensive. Put the safety layers in hardware (cell protection IC, charger IC with its own thermistor input and timer, a thermal cut-off, a fuse). The MCU then only does comfort functions.
4. **The EU requires an end-user-replaceable battery from 18 February 2027** (Battery Regulation (EU) 2023/1542, Article 11) [HIGH]. The exemption for washable appliances does not fit a wipe-clean puck [MED]. A Kickstarter that ships to Europe would deliver after that date. Design the cell as a small connectorised pack behind a screw-fastened door from the start; it costs almost nothing now and a re-tool later.
5. **Keep the product mechanical and "dumb".** Each of these would add a whole regulatory regime: a radio (FCC certification, EU radio and cybersecurity rules), an ionizer or UV lamp (ozone testing, full CARB certification), antimicrobial claims (EPA pesticide-device rules), health claims (FDA medical-device and FTC health-claim standards), a coin cell (Reese's Law), a bundled wall adapter (adapter efficiency and mains-safety certification), any fluoropolymer (state PFAS bans on cookware). V2 needs none of them.
6. **California air-cleaner rule (CARB): applicability is genuinely unclear** [LOW]. The definition of "indoor air cleaning device" is broad enough to argue either way for a fume-filtering lid. If it applies, a mechanical-filter-only device needs an NRTL certification to UL 507 plus a CARB application, but no ozone test [MED]. Action: describe the product as a filtered pan lid, never as an "air purifier", and get a written applicability answer from CARB before shipping to California.
7. **Regulatory identity to give test labs:** "battery-operated household cooking-fume extractor, lid type; Class III (safety extra-low voltage); single Li-ion cell 10.8 Wh; USB-C 5 V charging, no power supply included; brushless fan 8 W max; no heating element; no radio". US route: UL 507 with battery requirements [MED]. International route: IEC 60335-1 (Annex B, battery appliances) with IEC 60335-2-31 (range hoods and other cooking fume extractors) [MED]. EU: CE under the Machinery Directive (because the product is below the Low Voltage Directive's 75 V DC floor) [MED], EMC, RoHS, plus the Battery Regulation, the General Product Safety Regulation and food-contact law.
8. **Food contact:** treat every surface inside the dome's airspace as a food-contact surface, because condensate drips back into the pan. Glass, 304 stainless, platinum-cured post-baked silicone and food-grade PPS are all straightforward. Do not use polycarbonate or polysulfone on the food side (EU bisphenol-A ban, Regulation (EU) 2024/3190 [MED]). There is no FDA pre-market approval; compliance is by material and by supplier declarations plus a few cheap lab tests.
9. **Claims:** every performance number must be measured before it is published, be typical rather than best-case, and state the method. Never "HEPA" (99.97% at 0.3 µm for the sealed assembly [HIGH]), "smokeless", "odorless", "air purifier", "replaces your range hood", or anything about health.
10. **Kickstarter:** a working prototype must be shown, photorealistic renderings are prohibited, and risks must be stated honestly [HIGH]. The AI-edited "black rim" image in the project archive cannot be used there as a product depiction.
11. **IP timing:** file a US provisional before any public V2 detail appears (landing page, renders, pilot hand-outs without NDA). The V1 landing page has been public since about 12 March 2026, so the US one-year grace period for whatever it showed ends about 12 March 2027 [HIGH for the rule]. Read the claims of US 12,185,869 B2 before the design is frozen (a 30-minute job). Run a trademark search on "HALO" in cooking appliances before spending on brand assets.
12. **Budget (rough, wide ranges, section 11):** pilot of 25 to 50 units about $1.3k to $9k; 300 units direct-to-consumer about $7k to $41k (typical $12k to $20k); Kickstarter scale for US and Canada about $37k to $99k including NRTL listing, patents and insurance; EU/UK add-on about $12k to $34k [LOW]. At 3,000 units that is roughly $12 to $33 per unit of fixed cost that is **not** in the bill of materials. The campaign goal has to carry it.
13. **Verdict on the V2 provisional architecture:** supported, with six corrections that are cheap now and expensive later: (a) removable connectorised battery pack; (b) hardware safety layers independent of the MCU; (c) a defined passive behaviour for fan-off steaming; (d) a twist-off puck that cannot release while carrying the lid's weight; (e) no fan operation while the USB cable is attached; (f) a metal flame-barrier mesh ahead of the cartridge plus a hardware thermal cut that stops the fan in a fat fire. Details in section 13.
14. **Cross-team conflicts to settle (section 13.4):** the battery report specifies an ePTFE vent (a PFAS) and lets firmware set the 45 °C charge limit; the cost report proposes a bare cell behind a tool-free door and carries $7k to $38k for compliance, IP and insurance against $37k to $99k here if an NRTL listing, third-party claim tests and a non-provisional patent are all in the plan.

### 0.4 Auditor's amendments to the bottom line [added by auditor]

An independent audit ("Independent audit notes" at the end of the report) re-derived every calculation and found the arithmetic correct. It changed eight engineering conclusions. Read these together with 0.3:

1. **Fan-off cell temperature target.** The original targets (cell at or under 80 °C after a 60-minute fan-off boil, never above 100 °C) were above the limits of the cells this report recommends (60 °C, or 75 °C for power cells) and above the targets in the battery report (75 °C) and the materials report (70 °C). The 130 °C abuse test is not a margin. New target: the cell stays at or under its datasheet maximum in the fan-off case as well, which means 60 °C or below (70 °C only as a fallback with a cell rated to 75 °C and the test lab's agreement). 80 °C is the ceiling at which the hardware cut-off must already have opened.
2. **The 5 to 13 minute estimate is not an upper bound.** It assumed dry convection. Condensing steam heats the knob shell to plume temperature in about a minute; after that the cell follows with its own time constant (about 4 to 11 minutes) and ends within a few kelvin of the shell. Over a 60-minute test the result is set by where the steam goes, not by insulation or thermal mass. The answer has to be a flow-path feature (check ring plus a defined vent, or a cell outside the plume).
3. **Control logic.** "Hot cell means warn, then stop and latch" is wrong for a cell heated from outside: the fan is the cell's cooling. Corrected logic in section 13.1. The safety case must still pass with the firmware erased.
4. **"Zero fluoropolymers anywhere" cannot be met literally.** Practically every Li-ion cell contains a fluoropolymer binder (PVDF), and many UL 94 V-0 grades of PBT, PC and PC/ABS contain PTFE as an anti-drip additive. The rule is rewritten in section 2.7: no fluoropolymer in any part PanHalo specifies outside the sealed cell, V-0 grades ordered as non-PFAS grades, and no "PFAS-free" claim for the whole product.
5. **Fuse.** A fuse carries its rating indefinitely and well above it for minutes, so a 4 A fuse does not limit a fault to 14.8 W. The circuit is in the 15 to 100 W class downstream of the fuse; the cell itself can deliver more than 100 W upstream of it. The conclusion (V-0 materials, fuse and protection inside the pack wrap) stands. Use 5 A, not 4 A, for a 3.0 A continuous load in a warm puck.
6. **Fat-fire thermostat at 130 to 150 °C** overlaps the exhaust temperatures that the airflow report (K03) predicts for normal use on a gas hob: 85 to 106 °C on a medium flame and 117 to 153 °C on a high flame [LOW]. A nuisance trip stops the fan and creates the fan-off case. Fix the trip point only after gas-hob measurements. No standard requires this device; it stays a proposal.
7. **Thermal cut-off class.** 72 to 85 °C was too wide: the cut-off must open at or below the cell's rated maximum. Use a resettable 72 to 77 °C breaker with a 75 °C-rated cell. A one-shot thermal fuse would be destroyed by one fan-off steaming event.
8. **Three hazards added to the risk list** (section 1.2): steam leaving at the base of the knob when the fan is off (scald to the reaching hand); a shattered dome dropping the puck and its cell into hot oil; and self-heating of an oil-loaded filter cartridge. The second and third were already in the materials report (K09) but not in this report's list.

On the legal findings (sections 2 to 9) the auditor's own recollection matches the report on every rule, date, threshold and fee that was checked. Two small corrections were made there (ship at about 30% state of charge, not 30 to 50%; the claim "PFAS-free" replaced by a narrower one), and four recalled items are downgraded to doubtful and added to section 17: Vermont's cookware date, the FDA citation for moulded PPS, the exact DOE energy formula, and the reach of state PFAS laws to a battery inside a cooking product. Neither the author nor the auditor had web access, so agreement between two recollections is not verification: section 17 still has to be run.

---

## 1. What PanHalo is, in regulatory terms

### 1.1 Attribute map

| Attribute of V2 | Value | Regulatory consequence |
|---|---|---|
| Energy source | One Li-ion cell, 3.6 V nominal, 4.2 V max, about 3.0 Ah = 10.8 Wh [my estimate: 3.0 Ah x 3.6 V] | "Portable battery" (EU); UN3481 "contained in equipment" for transport; cell under the 20 Wh threshold by a factor of 1.85 [HIGH for the threshold] |
| Charging | USB-C, 5 V DC, up to 1 A, no power supply in the box | No mains-voltage parts anywhere. Safety extra-low voltage / Class III (IEC) [HIGH]. In UL terms a low-voltage circuit (at or under 30 V rms / 42.4 V peak / 60 V DC) [MED]. No electric-shock hazard to evaluate; fire, heat, mechanical and chemical hazards remain |
| Load | Brushless centrifugal fan, 2 to 5 W normal, up to 8 W | Moving part: finger-access rules; "machinery" in the EU sense (section 5.2) |
| Heater | None | Not a "cooking appliance" (UL 1026, IEC 60335-2-9/-2-13 do not fit) |
| Function | Extracts and filters cooking fumes at the vessel and returns the air to the room | Closest standard families: range hoods and cooking fume extractors (IEC 60335-2-31; UL 507), fans (UL 507; IEC 60335-2-80), air cleaners (UL 507 / UL 867; IEC 60335-2-65) |
| Location in use | On a pan, on a gas / electric / induction hob | Extreme ambient for electronics: radiant heat, 100 °C steam, grease aerosol, open flame nearby. No existing Part 2 standard was written for an appliance sitting on the cookware; the lab will build a test programme by engineering judgement |
| Food proximity | Dome underside, silicone rim, collar, basket and tray are inside the pan headspace | Food-contact articles: repeated use, high temperature, fatty + aqueous + acidic foods (sections 2.6 and 5.4) |
| Electronics | Microcontroller, boost converter, charger IC, LED ring | Unintentional radiator (EMC). No radio in V2 |
| Use pattern | Cooking is attended, but a simmering pan is routinely left for minutes | Treat as an **unattended** appliance for flammability purposes (stricter glow-wire levels) [MED] |
| User | Household consumers | Consumer-product law everywhere; no workplace rules |

### 1.2 Hazard list (starter for the risk assessment that the EU requires on file)

The EU General Product Safety Regulation and the Machinery rules both require a documented risk assessment [HIGH]. Insurers and NRTLs ask for the same thing in practice. Starter table; severity S1 (minor) to S4 (fire / serious injury).

| # | Hazard | Scenario | S | Design control (build in now) | Verification |
|---|---|---|---|---|---|
| 1 | Cell over-temperature, venting, fire | Normal use on a hot pan; fan-off steaming; puck left on a hot pan with a flat battery; lid put in an oven | S4 | Thermal isolation of the cell pocket; make-up air routed past the cell; cell rated for at least 75 °C discharge or LFP chemistry; hardware thermal cut-off; charge inhibit above 45 °C; V-0 pocket with a vent path away from the hand | Thermocouple on the cell in every test of section 13.3 |
| 2 | Charging fault | Charging next to or on the stove; faulty USB source (9 / 12 / 20 V); charging a hot or frozen cell | S4 | Charger IC with thermistor input, safety timer and input over-voltage tolerance of at least 20 V; fan disabled while USB is attached; USB port placed where it cannot be used on the pan | Fault-injection tests (section 13.3) |
| 3 | Fat fire fed by the fan | Oil overheated to auto-ignition (about 360 to 400 °C [MED]) under the dome; fan pulls flame into an oil-loaded filter | S4 | Metal mesh flame barrier ahead of the cartridge; hardware thermostat or thermal fuse in the fume inlet that cuts fan power; all fume-path parts metal or UL 94 V-0; no fan = dome smothers the fire like an ordinary lid | Controlled flare test at a lab or outdoors with extinguisher and metal cover at hand |
| 4 | Hot lid falls | Twist-off puck releases while the user lifts the lid by it; lid drops into hot oil or onto a foot | S3-S4 | Lock that tightens under lifting load; two-action release; positive detent and visible lock mark; or a fixed lifting collar so the puck never carries the lid | 100 N hot pull test; 10,000 lock cycles with grease contamination |
| 5 | Glass breakage | Thermal shock (hot dome into cold water), impact, edge chip at the centre hole, spontaneous breakage of tempered glass | S2-S3 | Fully tempered soda-lime with ground edges and a compliant gasket at the collar; heat-soak testing of production lots; no decoration on the food side | Fragmentation count, thermal-shock and impact tests on sample lids |
| 6 | Burns from surfaces and steam | Grip too hot; exhaust on the hand; steam release when lifting | S2 | Grip at or under 55 to 60 °C; exhaust directed away from the grip; "lift away from you" instruction | Thermocouples; section 2.3 limits |
| 7 | Fingers in the fan | Child or adult probes the exhaust slot or the open puck | S2 | Slots at or under 6 mm with no straight line to the impeller; fan cannot run with the puck off the collar (interlock or geometry) | 12 mm jointed test finger [HIGH]; 4 mm rod as a stricter in-house check |
| 8 | Liquid ingress, corrosion, short circuit | Boil-over, condensate, grease film, puck put in the dishwasher or rinsed under the tap | S2-S3 | Fuse at the battery; conformal coating; drain paths; sealed or downward-facing USB port; "do not immerse" marking; survive a dishwasher cycle without a battery hazard even if function is lost | Spill and dunk tests; inspect after 50 cooks |
| 9 | Food contamination | Carbon dust or fibres fall into food; rancid grease drips back from the tray; plasticiser or monomer migration | S1-S2 | Solid tray under the cartridge; scrim on both faces of the carbon; food-grade materials only in the dome airspace; cleaning instructions and a filter-life reminder | Material declarations; migration tests; shake test over white paper |
| 10 | Silicone rim in gas flames | Flame licks up the pan wall | S2 | Rim geometry that keeps silicone inside the pan's shadow; instruction "flame must not extend beyond the base of the pan" (standard cookware wording [HIGH]) | Gas-hob test at maximum burner with an undersized pan |
| 11 | False sense of safety with gas | User believes the lid removes combustion gases | S2 | Instruction and listing copy: "does not remove carbon monoxide or other combustion gases; keep your normal ventilation" | Copy review |
| 12 | USB cable on a hot hob | Cable insulation melts on a burner | S2-S3 | No operation while charging; charge off the stove | Design review |
| 13 | Dome held down by suction | Under-pressure makes the lid hard to lift | S1 | None needed: 15 Pa x 0.0707 m² = 1.1 N [my estimate] | n/a |
| 14 [added by auditor] | Steam scald at the knob with the fan off | Flat battery or fan switched off on a boiling pan: 0.3 to 1.7 L/s of 100 °C steam leaves through the air-wash path at the base of the puck (section 13.2), exactly where the hand reaches for the knob | S2-S3 | Reverse flow must leave at a defined vent away from the grip (check ring or baffle); grip stands clear of the steam path; "lift away from you" is not enough here | Fan-off boil test with a thermocouple in the air 10 mm from the grip; the exit must not be at the grip |
| 15 [added by auditor] | Dome shatters and the puck falls into the pan | Tempered glass fails completely when it fails. A 280 to 340 g module with a lithium cell drops toward oil at 180 to 250 °C (raised in the materials report K09, section 3.4, but missing from this list) | S4 | The basket and tray must act as legs that hold the puck and the cell above the pan floor and above the oil level; cell at the top of the knob; heat-soaked glass, polished hole edge, cushioned collar | Break a sacrificial dome over a cold pan (centre punch) and record where the puck comes to rest and the height of the cell above the pan floor |
| 16 [added by auditor] | Oil-loaded filter self-heating | A cartridge soaked with unsaturated cooking oil, held warm (on gas the airflow report predicts 90 to 140 °C at the cartridge) or thrown hot into a bin; the same mechanism as oily-rag and tumble-dryer fires (materials report K09, section 14.1, but missing from this list) | S3 | Washable mesh takes most of the grease; thin cartridge in contact with metal (heat escapes easily); metal or V-0 frame; run-on cooling after cooking; instruction to let the cartridge cool before discarding; likelihood is low for a thin slab [LOW] | K09's oven test: a cartridge loaded with 10 to 20 g of used oil held at 140 °C with a thermocouple in the centre; the core must not rise above oven temperature |

---

## 2. United States

### 2.1 Is third-party (NRTL) listing legally required?

**Short answer: no, not by federal law, for a battery/USB consumer appliance** [HIGH]. Who actually asks for it:

| Driver | What it requires | Applies to PanHalo? | Conf. |
|---|---|---|---|
| OSHA (29 CFR 1910 Subpart S) | Electrical equipment used **in workplaces** must be NRTL-approved | No (household product) | HIGH |
| National Electrical Code as adopted by states | Installed equipment must be acceptable to the local authority | No practical reach to a battery consumer product | HIGH |
| A handful of state and city laws on the **sale** of unlisted electrical products (the ones usually cited are the City of Los Angeles and the states of North Carolina, Oregon and Washington) | Listing by an accredited lab | Aimed at line-voltage products; reach to a 5 V USB device is doubtful and enforcement against such products is rare. Check the low-voltage exemptions | LOW |
| California Air Resources Board | NRTL certification to UL 507 as a precondition of CARB certification, **if** the product is an "indoor air cleaning device" | Unclear (section 2.5.1) | LOW |
| Amazon | Category-specific document requests: a test report from an ISO/IEC 17025 lab to the standard Amazon names for the category (often a report is enough; a listing mark is not always demanded) | Yes when selling there (section 7.1) | MED |
| Brick-and-mortar and specialty retailers | Listing mark is a routine vendor requirement | Later | HIGH |
| Product-liability insurers | Ask for certification reports on lithium products; some exclude lithium products without them | Yes, from the first policy | MED |
| Product-liability litigation | Absence of third-party testing is used by plaintiffs; compliance with voluntary standards is evidence of reasonable care, not immunity | Always | HIGH |
| CPSC | No pre-market approval. Failure to meet a relevant voluntary standard is treated as evidence of a defect when CPSC assesses a hazard | Always | MED |

All NRTLs test to the same standards, so an "ETL Listed" or "TÜV" mark is legally equivalent to "UL Listed" [HIGH]; choose on price, speed and how well the engineer understands an unusual product.

**Decision:** listing is not needed for the pilot or the first 300 direct sales. It is the right call before shipping thousands of lithium products to strangers and it is needed for Amazon and retail. A middle option exists: a one-off **test report** to the standard from an accredited lab without the listing mark and without factory surveillance (roughly half the cost, section 10).

### 2.2 Which standards plausibly apply

| Standard | Scope (as recalled) | Verdict for PanHalo | Conf. |
|---|---|---|---|
| **UL 507**, Electric Fans | Household and commercial fans and blowers; the US standard under which household range hoods are listed; also the electrical-safety standard CARB names for mechanical-filter air cleaners | **Primary US candidate.** Labs evaluate battery/USB fans to UL 507 with added battery requirements | MED |
| **UL 2595**, General Requirements for Battery-Powered Appliances | Overlay standard for the battery system (cells, charging, protection) of cordless appliances, used together with an end-product standard | Likely companion to UL 507; ask the lab | MED |
| **UL 60335-1** (US edition of IEC 60335-1) with Annex B and a Part 2 | General household-appliance safety; Annex B covers battery-operated appliances, with lithium-ion requirements in the 6th IEC edition | The international route (CB report for EU/UK/others). Whether a UL-adopted Part 2 exists for hoods (-2-31) or air cleaners (-2-65) I do not remember | MED for IEC; LOW for the UL Part 2 |
| **IEC 60335-2-31**, range hoods and other cooking fume extractors | Hoods installed above, beside, behind or under hobs, rated up to 250 V | Closest by function. Written for mains-powered, fixed hoods (it assumes at least 65 cm above a gas hob [MED]); usable in part, with a risk assessment covering the rest | MED |
| IEC 60335-2-65, air-cleaning appliances | Household air cleaners | Alternative Part 2 if a lab prefers; fits the filter function, ignores the cooking environment | MED |
| IEC 60335-2-80, fans | Household fans | Fallback Part 2 | MED |
| UL 1026, Household Electric Cooking and Food Serving Appliances | Mains-powered heated appliances | **Not applicable** (no heater, no mains). Borrow its touch-temperature thinking only | MED |
| UL 867 (electrostatic air cleaners), UL 2998 (zero ozone validation) | Ionizing / electrostatic devices | Not applicable while V2 stays mechanical filter plus carbon | HIGH |
| **UL 1642** | Lithium cells (component recognition held by the cell maker) | Required of the cell supplier | HIGH |
| **IEC 62133-2:2017 / UL 62133-2** | Safety of portable sealed lithium cells and batteries | Required of the cell and of any pack. This is the report Amazon, the EU file and the NRTL all accept | HIGH |
| UL 2054 | Household and commercial battery packs | Older, harsher, costlier pack standard; accept it if a pack supplier already has it, do not commission it | MED |
| UL 62368-1 | Audio/video and IT equipment | Not the end-product standard. Relevant three ways: the USB source the user plugs in should be a 62368-1 "limited power source"; its power-source classes (PS1 at or under 15 W, PS2 at or under 100 W) are a useful design language (section 12.2); its battery annex (Annex M) is sometimes borrowed by labs | MED |
| UL 1310 | Class 2 power units | Only if a wall adapter is ever bundled. Do not bundle one | HIGH |
| **UL 94 / UL 746C** | Flammability classes of plastics / polymeric materials in electrical equipment | Applies to every plastic part near the cell and electronics (section 12.3) | HIGH |
| UL 4200A / 16 CFR 1263 (Reese's Law) | Products with button or coin cells | Avoid by design: no coin cell anywhere (no clock backup, no remote) | HIGH |
| UL 900 | Flammability of air-filter units | Voluntary reference for the cartridge media | MED |
| ASTM E3087 | Capture efficiency of domestic range hoods (tracer-gas method) | Reference for the claims protocol; not directly applicable to a lid | MED |
| AHAM AC-1 (clean air delivery rate) | Room air cleaners | Not applicable; do not quote a "CADR" | HIGH |
| IEC 60704-1 and -2-13 | Noise test code for household appliances / range hoods (declared as sound power) | Use for the noise claim (section 8.4) | MED |

### 2.3 What a lab will actually test, and the limits that drive the design

| Test | What is done | Limit or pass criterion | Design consequence | Conf. |
|---|---|---|---|---|
| Normal temperature test | Product run in each mode on the worst-case pan and hob to thermal steady state; thermocouples on cell, PCB, motor, wiring, plastics and grips | Cell inside its datasheet window: charge 0 to 45 °C, discharge typically -20 to 60 °C (some power cells 75 to 80 °C). Plastics at or under their relative thermal index. Wire at or under its rating | Target **cell at or under 55 °C** at 25 °C room temperature in the worst normal mode (5 K margin to a 60 °C cell) | MED |
| Grip temperatures | Same test | IEC 60335-1 Table 3, temperature **rise**: knob held briefly 35 K metal / 45 K glass-ceramic / 60 K moulded plastic; held continuously 30 / 40 / 50 K. UL-style absolute values for handles that are lifted: about 55 °C metal, 75 °C non-metal | The standards would allow an 85 °C plastic knob. Do not use that allowance: ISO 13732-1 puts the 1-minute burn threshold for plastics at about 60 °C [MED], and the cell limit is 60 °C. Target **grip at or under 55 to 60 °C** | MED |
| Abnormal operation | Fan rotor locked; filter fully blocked; each component shorted or opened in turn; charging with one fault present | No fire, no molten material, no cell venting or rupture; cell stays inside its safe operating region under a single fault (IEC 60335-1 Annex B approach); enclosure intact | Hardware protection chain (section 12.1); fan with locked-rotor protection | MED |
| Product-specific abnormal tests (the lab will invent them; pre-empt them) | Fan off on a boiling pan for an hour; flat battery on a searing pan; fat flare-up | No hazard. [corrected by auditor; the original read "cell at or under 80 °C, never above 100 °C"] The cell stays at or under its datasheet maximum in these cases as well: at or under 60 °C (aim for 55 °C), or up to 70 °C only with a cell rated to 75 °C and the lab's agreement (section 13.2). Reason: nothing stops the product being used as a plain lid with a flat battery, so a lab can treat fan-off use as normal use, where the cell maker's limits apply, and not as a fault. 80 °C is the ceiling by which the hardware cut-off has opened, not a pass mark. No liquid on live parts | Sections 13.2 and 13.3 | my proposal, corrected |
| Cell thermal-abuse reference | Done on the cell by its maker | Cell survives 130 °C for 10 to 30 minutes (depending on standard and edition) without fire or explosion | [corrected by auditor; the original read "gives about 50 K of margin over the 80 °C abnormal target"] Not a design margin. It is a short pass/fail test on a fresh cell, which may vent and is scrapped afterwards. Self-heating reactions in a fully charged cell are generally reported from roughly 80 to 130 °C (the battery report K08 quotes 90 to 130 °C), lower in aged cells [MED], and hours at 80 °C and full charge cost capacity and can trip the cell's internal interrupt device [MED]. The usable ceiling is the datasheet limit | MED |
| Moving parts | Jointed test finger, 12 mm diameter, 80 mm long (IEC 61032 probe B) applied to every opening | Must not touch the impeller | Exhaust and inlet slots at or under 6 mm with a labyrinth; no fan run with the puck removed | HIGH |
| Mechanical strength | Spring-hammer impacts of 0.5 J (IEC) on the enclosure; drop of a hand-held appliance, three times from about 0.9 m onto hardwood (UL practice) | No access to hazardous parts; cell not exposed or damaged | Cell in a ribbed pocket; glass-filled PPS is brittle, so check the knob in a drop test early | HIGH for 0.5 J; MED for the drop |
| Moisture | 48 h at about 93% relative humidity (IEC), spill tests | No hazard afterwards | Coating, drain paths, sealed connector | MED |
| Material flammability | UL 94 class per UL 746C; IEC glow-wire 550 °C on all non-metallic parts, 750 to 850 °C for parts supporting current-carrying connections in unattended appliances | Pass at the actual wall thickness | UL 94 V-0 at the moulded thickness for every plastic within reach of the cell, PCB or fume path; FR-4 V-0 board | MED |
| Marking durability | Rub 15 s with water, 15 s with petroleum spirit | Marking stays legible | Laser-etched or moulded-in rating marks, not paper labels | MED |
| Instructions | Review against the standard's list | Required warnings present | Section 12.6 | HIGH |
| Software | Only if a safety function is implemented in firmware | Class B software evaluation (IEC 60335-1 Annex R; UL 60730-1 Annex H) | Avoid: keep safety functions in hardware | MED |

Samples and paperwork a lab will ask for [MED]: 3 to 6 complete units, 2 to 3 opened units with thermocouple access, spare cells or packs, schematics, PCB layout, bill of materials with a critical-components list (cell, protection IC, charger IC, fuse, thermal cut-off, fan, connector, wire, every plastic with its UL file number), the user manual and the rating-label artwork.

### 2.4 FCC Part 15 Subpart B (unintentional radiators)

- A product with a microcontroller clock above 9 kHz is a "digital device" [HIGH]. Residential products are Class B [HIGH].
- **Appliance exemption.** 47 CFR 15.103(d) exempts "a digital device utilized exclusively in an appliance" (the rule's examples are a microwave oven, dishwasher, clothes dryer and air conditioner) [HIGH that the exemption exists; MED that a battery fume-extraction lid is accepted as an "appliance"]. Exempt devices need no test and no paperwork, but must still not cause harmful interference [HIGH].
- **Recommendation: test to Class B anyway and issue a Supplier's Declaration of Conformity (SDoC).** Reasons: Amazon and retailers ask for it regardless of the exemption; the same measurement feeds Canada and the EU; a noisy boost converter next to an induction hob is a real-world nuisance. SDoC needs a test report (any competent lab; accreditation not required for SDoC [MED]), a US-based responsible party, and a compliance statement in the manual [HIGH]. No FCC ID, no filing [HIGH].
- Test the charging mode through a typical USB adapter (conducted emissions on the mains side) and the running mode on battery (radiated) [MED]. Disabling the fan while charging halves the number of modes.
- Cost and time: pre-scan $500 to $1,500 for half a day; full Class B test and report $1,500 to $3,500, 1 to 2 weeks [MED].
- **Triggers to avoid:** any radio (Bluetooth, Wi-Fi) turns the product into an intentional radiator needing certification or a pre-certified module with its own labelling; wireless (Qi) charging brings Part 15C/Part 18. V2 has neither. Keep it that way.

### 2.5 California, and the federal energy rule that sits behind it

#### 2.5.1 CARB air-cleaner regulation (17 CCR 94800 to 94810)

- **Rule.** Every "indoor air cleaning device" sold in or shipped to California must be CARB-certified; ozone emission limit 0.050 ppm [HIGH]. Devices using **mechanical filtration only** (fibrous filters, adsorbents such as carbon, a fan) are exempt from the ozone test but still need an electrical-safety certification by an NRTL to UL 507 and a CARB application; electronic devices are tested to UL 867 [MED]. CARB charges no application fee as far as I recall [LOW].
- **Definition (recalled closely, verify the wording).** An indoor air cleaning device is "an energy-using product whose stated function is to reduce the concentration of airborne pollutants, including ... particles, smoke, fumes, gases or vapors, and odorous chemicals, from the air inside an enclosed space", including portable devices "intended for cleaning the air nearest a person" [MED].
- **Does a fume-filtering pan lid fall inside?** Arguments against: it treats a source stream leaving a cooking vessel, not room air; it is a cooking accessory; recirculating range hoods have, to my knowledge, not been treated as air cleaners by CARB [LOW]. Arguments for: it is energy-using and its stated function is to reduce smoke, fumes and odorous chemicals that would otherwise enter the room; the definition has no minimum airflow and no "room air" qualifier. I do not know how CARB treats desktop "portable range hoods" such as AirHood [LOW].
- **What to do.**
  1. Email CARB's air-cleaner programme with a neutral one-page description and ask for a written applicability determination. Cost: zero. Do it during the pilot.
  2. Until answered, keep "air purifier", "air cleaner", "purifies the air in your kitchen" and "CADR" out of all copy. Say "filtered lid", "captures smoke and grease at the pan".
  3. If CARB says it is covered: the path is the cheap one (mechanical only), but it requires the NRTL certification to UL 507. That would pull the listing forward to before the first California sale, or California is excluded from shipping until then.
  4. Never add an ionizer, plasma, photocatalytic or UV stage. That would force ozone testing (several thousand dollars [LOW]) and remove the "mechanical only" route.
- Amazon blocks California delivery of products in its air-purifier categories without a CARB executive-order number [MED]. Another reason to list as cookware/kitchen accessory, not as an air purifier.

#### 2.5.2 Proposition 65

- Businesses with **fewer than 10 employees are exempt** from the warning requirement [HIGH]. Retailers and Amazon may still demand compliance contractually, and a larger retailer can itself be liable.
- Design so that no warning is ever needed. Typical settlement-driven limits to put in supplier specifications: lead at or under 90 to 100 ppm in accessible parts and coatings, DEHP and the other listed phthalates under 0.1% in cables and soft plastics, cadmium under about 75 ppm in pigments, no bisphenol A [MED].
- Product-specific watch points: lead or cadmium in ceramic frit ("enamel") printed on glass lids; phthalates in a PVC USB cable; nickel release is not a Prop 65 issue for stainless steel; glass-wool fibres are a listed substance when inhalable, which is one reason to prefer synthetic filter media [MED].
- Short-form warnings changed (must name at least one chemical); transition runs to 1 January 2028 [MED]. Irrelevant if the product is designed clean.

#### 2.5.3 California AB 1200 (cookware chemical disclosure)

- Cookware sold in California must disclose, online since 1 January 2023 and on the label since 1 January 2024, any intentionally added chemical on the state's designated lists that is present in the food-contact surface or the handle; and may not claim to be "free of" a chemical if a member of that chemical's family is intentionally present [MED].
- "Cookware" is defined broadly (durable houseware used to prepare, dispense or store food) [MED]. A pan lid should be assumed to be inside. Stainless steel contains nickel and chromium, and established cookware brands publish disclosures naming them [MED].
- Action: a short "materials and chemical disclosure" page on the website and a link or statement on the box. Cost: none.

#### 2.5.4 Battery-charger efficiency (federal DOE standard; California's older rule)

- The federal standard for consumer battery chargers (10 CFR 430.32(z), test procedure Appendix Y to Subpart B) has applied since 13 June 2018 and covers chargers **embedded in the product**, including USB-charged products; a product shipped without an adapter is tested from a 5 V DC source [MED]. The manufacturer or importer must certify compliance to DOE through its online system (CCMS) before distribution [MED]. Self-testing is allowed; no accredited lab is required [MED].
- Product class for one Li-ion cell: battery energy at or under 100 Wh and nominal voltage under 4 V ("low-energy, low-voltage", class 2). Limit: unit energy consumption **UEC at or under 0.1440 x E_batt + 2.95 kWh per year** [MED].
- Worked numbers for V2 [my estimate]:

| Quantity | Value | Basis |
|---|---|---|
| Limit for E_batt = 10.8 Wh | 0.1440 x 10.8 + 2.95 = **4.51 kWh/yr** | formula above [MED] |
| Energy into the USB port per full charge, linear charger | 3.0 Ah / 0.99 x 5.0 V = 15.2 Wh; loss 4.4 Wh per charge | coulombic efficiency 99% |
| Same, switching charger at 90% | 13.0 Wh; loss 2.2 Wh per charge | mean cell voltage 3.85 V |
| DOE usage profile for class 2 | 0.54 charges per day; 7.82 h/day charging-or-maintenance; 5.29 h/day standby | [MED] |
| Estimated UEC, linear charger, 50 mW maintenance and standby draw | 0.86 + 0.11 + 0.10 = **1.06 kWh/yr** (margin x4.2) | simplified sum, not the exact DOE formula |
| Same with a 150 mW "charged" LED left on | 1.28 kWh/yr (margin x3.5) | |
| Switching charger, 50 mW | 0.63 kWh/yr (margin x7.1) | |

  Conclusion: V2 passes with a wide margin even with a simple linear charger, provided the idle draw at the USB port stays in the tens of milliwatts. Design rule: **under 100 mW at the USB input when full or idle; charge-complete LED times out.**

  [added by auditor] Cross-check with the test procedure's own structure, as I recall it [MED]: the measured quantity is the energy over a 24-hour charge-and-maintenance test (E24) minus the measured battery energy, scaled by the usage profile, plus standby power x 5.29 h. With E24 = charge energy + maintenance power x 20.5 h, the linear-charger case gives E24 = 16.2 Wh at 50 mW and 18.2 Wh at 150 mW. Under the two readings of the scaling that I cannot choose between from memory (0.54 charges per day, or 7.82 h / 24 h), UEC comes to 0.7 to 1.2 kWh/yr at 50 mW and 1.0 to 1.8 kWh/yr at 150 mW. The margin to 4.51 kWh/yr is therefore x2.6 to x6, not x3.5 to x7, and the conclusion and the design rule are unchanged. With a 4.10 V float the measured battery energy falls to about 9.5 Wh and the limit to 4.32 kWh/yr.
- California's own battery-charger rules (Title 20) were pre-empted by the federal standard for federally covered consumer chargers; whether any California database listing or "BC" mark still applies I do not remember [LOW]. [added by auditor] My recollection, also LOW: the mark went away for federally covered chargers, but California still expects the model to be listed in its appliance database before it is sold in the state, using the federal test data. If so it is a free filing, not a test. Section 17 B2 settles it.
- **Do not bundle a wall adapter.** A bundled adapter brings the federal external-power-supply efficiency standard, mains safety certification of the adapter, and its losses into the charger test.
- The federal efficiency standard for room air cleaners (in force from 31 December 2023) does not reach this product: it is not a room air cleaner, and the definition excludes products that run only from USB [MED].

#### 2.5.5 Battery take-back laws

- California SB 1215 added "covered battery-embedded products" (battery not easily removable by the user with common household tools) to the electronic-waste fee programme from 1 January 2026; the seller collects a small point-of-sale fee and the manufacturer has notification duties [LOW]. A product whose battery **is** easily removable falls instead under California's battery stewardship law (AB 2440), with producer obligations phasing in around 2027 [LOW].
- Several other states have passed battery producer-responsibility laws taking effect 2027 to 2028 (Washington, Illinois, Vermont, Colorado and others) [LOW]. Budget for joining one stewardship organisation once volumes are real.

### 2.6 FDA food-contact framework

- **No pre-market approval, registration or certificate exists for housewares** [HIGH]. Food-contact substances are regulated as indirect food additives (21 CFR 174 to 178, plus food-contact notifications); the practical duty is that each food-zone material complies with the relevant section and that the article does not adulterate food. FDA has historically not enforced the food-additive provisions against ordinary housewares, but retailers, Amazon and litigants all expect the material to comply [MED].
- **Scope for PanHalo:** everything inside the dome airspace (dome underside, silicone rim, collar, basket, tray, grease mesh, any adhesive or sealant exposed there). The cartridge sits above a solid tray and is not in the drip path, but declare its materials anyway.

| Candidate material | US basis (21 CFR) | EU basis (section 5.4) | Verdict / note | Conf. |
|---|---|---|---|---|
| Tempered soda-lime or borosilicate glass | No specific regulation; accepted as safe; lead and cadmium matter only for decoration | Framework Regulation 1935/2004; no harmonised measure for glass; lead/cadmium release tests | Use. No print on the food side; lead- and cadmium-free ink or frit elsewhere | HIGH |
| Stainless steel 304 / 316 (430 for magnetic parts) | No specific regulation; long-accepted practice (NSF/ANSI 51 asks for at least 16% chromium) | Council of Europe resolution on metals and alloys: release limits such as nickel 0.14, chromium 0.25, iron 40 mg/kg food | Use. Passivate after welding or forming | MED |
| Silicone rubber, platinum-cured and post-baked | 177.2600 (rubber articles for repeated use): extractives at or under 20 mg/in² in the first 7 h and 1 mg/in² in the next 2 h in water; 175 and 4 mg/in² in n-hexane | German BfR Recommendation XV (volatile organic matter at or under 0.5%); French order of 25 November 1992; LFGB sections 30/31 | Use. Specify platinum cure and a 4 h / 200 °C post-bake; get both the FDA and the LFGB report per colour | MED |
| PPS (glass-filled), food-contact grade | 177.2490 [doubtful, flagged by auditor: as I recall it, this section covers PPS used as a coating; moulded PPS parts rely on the resin maker's own food-contact notification, so compliance is specific to the maker and grade. Verify, section 17 A19] | Plastics Regulation 10/2011 | Use for collar and hot structural parts; needs a specifically food-compliant grade and compliant black colourant. Ask the resin maker for the notification number and its conditions of use (temperature, food types, repeat use) | MED |
| PPSU | Food-contact notifications / polymer listing | 10/2011 | Acceptable, bisphenol-A-free, steam- and dishwasher-proof; amber tint | MED |
| PA66 glass-filled | 177.1500 | 10/2011; primary aromatic amine issue in black nylon kitchenware | Avoid in the food zone and in steam or dishwasher service (hydrolysis) | MED |
| PBT glass-filled | 177.1660 | 10/2011 | Acceptable away from sustained steam | MED |
| Phenolic | 177.2410 | Not harmonised; formaldehyde migration limit 15 mg/kg | Fine for a knob outside the food zone | MED |
| Polycarbonate | 177.1580 | **Bisphenol-A ban, Regulation (EU) 2024/3190** | Do not use on the food side (EU market); also weak against hot fat and dishwasher detergent | MED |
| Polysulfone (PSU) | 177.1655 | Made from bisphenol A; ban applies with narrow derogations | Avoid | MED |
| Filter media (PP or PET), scrims | 177.1520 / 177.1630 | 10/2011 | Declare; keep out of the drip path | MED |
| Pigments and masterbatch | 178.3297 (colourants for polymers) | 10/2011; PAH limits for carbon black | Ask the moulder for a food-contact masterbatch declaration | MED |
| Sealant bonding collar to glass | 175.105 (adhesives) or 177.2600 once cured | BfR XV | Food-grade neutral-cure silicone only | MED |
| Any coating on metal | 175.300 | n/a | None planned. No non-stick or "easy-clean" fluoropolymer coating (section 2.7) | HIGH |

**Documents to collect from every supplier of a food-zone part** (keep in a compliance folder; this is what Amazon, a retailer or an EU authority will ask for):

1. A signed declaration naming the exact resin or compound grade, colourant and the regulation it meets (the specific 21 CFR section; for the EU a declaration of compliance under Regulation 10/2011 Annex IV or the national rule), with the conditions of use it was assessed for (temperature, fatty food, repeated use).
2. A third-party test report for the finished part or a plaque of the same compound and colour (FDA extraction; LFGB / EU migration).
3. Statements for: no intentionally added PFAS; no bisphenol A; RoHS; REACH substances of very high concern under 0.1%; Prop 65 limits; no recycled plastic in food-zone parts. [added by auditor] For cables, wiring and flame-retardant plastics also: no PIP (3:1) and no decaBDE, which a federal rule bans in articles sold in the US (recalled [MED]; section 17 B16).
4. Lot traceability (compound lot to part lot).

Typical test costs per material and colour [LOW]: FDA silicone extraction $150 to $300; LFGB silicone set $300 to $600; EU overall migration in three simulants with three repeats $300 to $700; metal release from stainless $200 to $400; lead/cadmium on glass decoration $100 to $200. Turnaround 7 to 10 working days.

### 2.7 State PFAS laws (why V2 must contain no fluoropolymer outside the battery cell) [title corrected by auditor]

| Jurisdiction | Rule for cookware with intentionally added PFAS | Conf. |
|---|---|---|
| Minnesota | Sale banned from 1 January 2025; reporting duty for all products; full ban on non-essential uses from 2032 | HIGH for the 2025 ban |
| Maine | Banned from 1 January 2026 | MED |
| Colorado | Disclosure since 2024; banned from 1 January 2026 | MED |
| Vermont | Banned from 1 January 2026 [doubtful, flagged by auditor: I recall a 2025 amendment that moved Vermont's cookware date back, possibly to 2028. Verify, section 17 A10. The design rule does not depend on it] | LOW |
| Connecticut (the founder's home state) | Labelling from 1 July 2026; ban from 1 January 2028 | MED |
| Rhode Island | Banned from 1 January 2027 | MED |
| New Mexico | Phased ban from 2027; fluoropolymers may be carved out | LOW |
| California | Disclosure under AB 1200; a cookware ban bill was vetoed in 2025 | MED |
| EU | Universal PFAS restriction under REACH still in process | MED |

- These laws define PFAS as any substance with at least one fully fluorinated carbon atom and define cookware broadly [MED]. PTFE, ePTFE, FEP, PFA, ETFE, PVDF, FKM rubber and PFPE greases are all PFAS under that definition.
- **Design rule [corrected by auditor; the original read "zero fluoropolymers anywhere in the product"]: no fluoropolymer or other PFAS in any part or material that PanHalo specifies, with one unavoidable exception, the inside of the sealed Li-ion cell.** Practically every commercial Li-ion cell, LFP included, uses a fluoropolymer (PVDF) as the cathode binder, and PVDF is on this report's own PFAS list above [HIGH for the cell chemistry; ask the cell maker to confirm for the chosen cell]. "Zero anywhere" therefore cannot be met by any product with a lithium-ion battery, and the whole product can never be described as "PFAS-free". What follows from that:
  1. Keep the rule for everything else, including the places fluoropolymers hide (table below).
  2. The legal position rests on two unsettled questions [LOW]: whether the detachable power puck is part of the "cookware" at all (the dome, rim, collar and basket clearly are), and whether a sealed internal component counts. Put both to an attorney before selling into Minnesota, Maine or Colorado. The product split already helps: the battery sits in a separate, non-food-contact module.
  3. Minnesota also has a reporting duty for products of every kind that contain intentionally added PFAS, not only cookware (the Minnesota row above). As I recall, the first reports were due on 1 July 2026 and a fee applies [LOW]. A battery product sold there may need a report, or may be covered by the cell maker's report. Verify (section 17 A16).
  4. Claim wording: "no PFAS in any food-contact or fume-path part", never "PFAS-free" (section 8.5).
- The places they hide:

| Hiding place | Fluorinated default | Use instead |
|---|---|---|
| Fine filter membrane | ePTFE membrane media | Synthetic melt-blown (PP) or PET media |
| Hydrophobic vent or "breather" patch | ePTFE vent | Labyrinth drain, or a polyolefin membrane |
| High-temperature hook-up wire | PTFE / FEP insulated wire | Silicone-insulated (200 °C) or cross-linked polyolefin wire |
| O-rings and seals | FKM (Viton) | Silicone or EPDM |
| Fan bearing grease | PFPE grease (common in high-temperature fans) | Ask the fan maker for a PFAS declaration; specify a non-fluorinated grease |
| Mesh or tray "easy-clean" finish | PTFE or fluorinated nano-coating | Electropolished stainless |
| Thread tape, heat-shrink | PTFE tape, FEP shrink | Polyolefin shrink |
| PCB coating | Fluoro-acrylic coating | Acrylic or silicone conformal coating |
| Flame-retardant plastics [added by auditor] | Most UL 94 V-0 grades of polycarbonate and PC/ABS, and many V-0 grades of PBT and nylon, contain a few tenths of a percent of PTFE as an anti-drip additive [HIGH for PC and PC/ABS; MED for PBT]. This collides with the V-0 rule in section 12.3 | Order V-0 grades sold as non-PFAS or "PTFE-free" and get the resin maker's written statement. PPS is V-0 with no additive. The flame-retardant polycarbonate printing filament in section 15.1 probably contains PTFE or a fluorinated sulfonate salt [MED]: acceptable for prototypes that are never sold |
| Filter media finish [added by auditor] | Oil- and water-repellent ("oleophobic") finishes on filter media are normally fluorochemical | Untreated synthetic media; say "no fluorochemical finish" in the cartridge specification |
| Fan bushings and sliding parts [added by auditor] | PTFE-filled acetal or PTFE-impregnated sleeve bearings | Ball-bearing fan; ask for the PFAS statement with the grease statement |
| Li-ion cell [added by auditor] | PVDF electrode binder; fluorinated electrolyte additives | No alternative exists. Sealed inside the cell can; handle through the legal view and the claim wording above |

- Whether internal electrical components count toward a cookware ban is interpreted differently by state [LOW]. [corrected by auditor; the original read "the cheap answer is to have none"] The cheap answer is to have none outside the cell, and to get a legal view on the cell itself.

### 2.8 CPSC duties

| Duty | Content | Applies? | Conf. |
|---|---|---|---|
| Section 15(b) reporting | Manufacturers, importers, distributors and retailers must report to CPSC within 24 hours of obtaining information that reasonably supports the conclusion that a product has a defect that could create a substantial hazard, or creates an unreasonable risk of serious injury | **Yes, from the first unit distributed, including pilot units.** Penalties run to six figures per violation | HIGH |
| General Certificate of Conformity | Required only for products subject to a CPSC rule, ban or standard | No rule covers a non-children's kitchen appliance with a cylindrical Li-ion cell, so no certificate is required. That changes if a coin cell is added (Reese's Law) | MED |
| Import e-filing of certificates (effective mid-2026) | Applies to regulated products only | Not applicable for the same reason | MED |
| Children's-product rules (lead, phthalates, third-party testing) | Products designed primarily for children 12 and under | No | HIGH |
| Loose 18650 cells | CPSC has publicly warned consumers against loose, unprotected 18650 cells | Supports using a wrapped pack with a keyed connector, not a bare cell in a spring holder, in the consumer product | MED |
| Magnets | The magnet rule targets loose-magnet novelty products | Not applicable; if magnets are ever used for the puck, capture them mechanically | MED |
| Flammability rules | CPSC's flammability regulations cover textiles, mattresses and similar goods, not appliance housings | None applies. Plastics flammability is handled through UL 94 ratings inside the safety standard (section 12.3) | MED |
| Recalls of tempered-glass lids and of cookware with detaching handles | A recurring recall pattern | Design controls 4 and 5 in section 1.2 | MED |

What to set up now: an incident log (date, unit serial, what happened, photos), a named person who decides on reporting, serial or lot numbers on every unit and every battery lot, and the ability to contact every buyer.

### 2.9 Other US rules worth one line each

| Topic | Rule | Action | Conf. |
|---|---|---|---|
| Country-of-origin marking | Imported articles must be legibly marked with their country of origin | "Made in China" (or wherever) on product or pack | HIGH |
| "Made in USA" | Unqualified claim requires all or virtually all US content | Use "Designed in New Haven, Connecticut. Made in ..." | HIGH |
| Written warranty (Magnuson-Moss) | Must be titled "limited" or "full", terms available before sale; warranty cannot be conditioned on using branded consumables | Do not write "warranty void with third-party filters". Protect the cartridge by geometry and a design patent instead | HIGH |
| Pre-orders (FTC Mail, Internet or Telephone Order Rule) | Ship within the stated time or 30 days, or notify and offer a refund | Applies to a pre-order store and late pledges on your own site; state realistic dates; refund on request | MED |
| Reviews and testimonials (FTC rule in force October 2024) | No fake or undisclosed-incentive reviews | Pilot users who got a free unit must disclose it in any testimonial | HIGH |
| EPA pesticide-device rules | Any claim to kill or control germs, mould or viruses makes the product a regulated pesticide device | Make no antimicrobial claim; do not buy "antibacterial" filter media | HIGH |
| FDA medical-device definitions | Disease or allergy mitigation claims can make an air-cleaning product a medical device | No health claims | MED |
| California right-to-repair (SB 244) | Parts, tools and documentation for 3 years for electronics and appliances with a wholesale price of $50 to $99.99 | A replaceable battery pack and published cartridge spec already satisfy the intent | MED |
| Tariffs and classification | Likely heading 8414.60 (ventilating or recycling hoods incorporating a fan, with or without filters); China-origin goods carry additional duties that changed repeatedly in 2025 and 2026; the $800 de minimis exemption was ended in 2025 | Cost team: get a classification ruling and current duty rate before quoting landed cost | LOW |
| Sales tax | Kickstarter does not collect it; Connecticut rate 6.35%; other states by economic-nexus thresholds | Accountant, before the campaign | MED |

---

## 3. Lithium battery transport

### 3.1 Rules

| Item | Rule | PanHalo | Conf. |
|---|---|---|---|
| Classification | UN3481, "Lithium ion batteries contained in equipment", Class 9 | Every finished unit | HIGH |
| Small-battery provisions | Cell at or under 20 Wh, battery at or under 100 Wh: IATA Packing Instruction 967 Section II (air), 49 CFR 173.185(c) (US), IMDG special provision 188 (sea), ADR SP 188 (EU road) | 10.8 Wh cell: inside by x1.85. A 21700 at 18 Wh would still be inside (x1.11) [my estimate] | HIGH |
| UN 38.3 tests | T1 altitude, T2 thermal cycling, T3 vibration, T4 shock, T5 external short circuit, T6 impact/crush, T7 overcharge, T8 forced discharge. Cells and packs must have passed; the manufacturer must make a **test summary** available (required since 1 January 2020) | Obtain the test summary PDF for the exact cell or pack part number before buying in quantity | HIGH |
| Single-cell pack | A cell with its own protection board is a "single-cell battery" and is tested as a cell, plus the overcharge test if it has overcharge protection | A custom wrapped pack is a new item to test; an off-the-shelf certified pack is not | MED |
| Watt-hour marking | Wh rating marked on the battery case | "3.6 V 3000 mAh 10.8 Wh" on the pack label | HIGH |
| Packaging | Equipment secured against movement and **against accidental activation**; strong rigid outer packaging; cell protected from short circuit | Ship mode in the electronics; snug carton | HIGH |
| Lithium battery mark | Required on each package, **except** a package with no more than 4 cells or 2 batteries installed in equipment where the consignment has no more than 2 such packages | A single direct-to-consumer parcel needs no mark; a carton of units to a warehouse or to Amazon does | HIGH (US rule); MED (other modes) |
| Mark format | Red hatched border, battery pictogram, "UN3481"; at least 100 x 100 mm, or 100 x 70 mm where the package is too small | Print it on every retail box from day one | MED |
| Quantity limit per package (air, Section II) | 5 kg net of cells/batteries | Not a constraint | MED |
| State of charge | No mandatory limit for batteries contained in equipment; IATA introduced a 30% recommendation for 2026 | [corrected by auditor; the original read "ship at 30 to 50%", which contradicts the recommendation in the same row] Ship at about 30%, not above. Shelf life is not a reason to go higher: at roughly 1% of capacity a month of self-discharge plus a few microamps for the protection circuit, a 3.0 Ah cell shipped at 30% still holds charge after more than a year [auditor's estimate] | LOW |
| Damaged, defective or recalled batteries | Forbidden by air; special packaging by ground | Returns policy: never mail back a unit with a swollen, leaking or overheated battery | HIGH |
| Spare packs shipped alone | UN3480: forbidden as cargo on passenger aircraft, 30% state-of-charge cap by air, cargo-aircraft label | Sell spare packs ground-only, or not at all at first | HIGH |
| Instruction of shippers | Section II shippers need "adequate instruction", not full dangerous-goods certification | One-page internal procedure | MED |
| Carrier variations | UPS, FedEx, DHL and USPS each add their own conditions (account approval for air; USPS limits on international mail) | Check the chosen carrier's lithium page before the first shipment | MED |
| Amazon FBA | Battery data fields plus safety data sheet (or exemption sheet) and UN 38.3 test summary at listing | Have the PDFs ready | MED |
| Activated-carbon refills | Carbon can be UN1362 (Class 4.2, spontaneously combustible) unless it passes the UN self-heating test; steam-activated coconut carbon normally passes and is then not regulated | Get the supplier's self-heating test statement so that cartridge refills ship as ordinary goods | MED |

### 3.2 Three ways to source the cell, and what each costs in testing

| Option | What it is | Test burden on PanHalo | When |
|---|---|---|---|
| **A. Off-the-shelf certified single-cell pack** | 18650 with protection board, shrink wrap, leads and a keyed connector, sold with UN 38.3 and IEC 62133-2 reports | None: collect the supplier's reports | Prototype, pilot, 300 units |
| B. Bare tier-1 cell in a holder, protection on the main board | Cell maker's UL 1642 / IEC 62133-2 / UN 38.3 cover the cell | None for transport. But a bare, reversible, user-swappable cell is the weakest consumer-safety arrangement and the one CPSC warns about | Bench prototype only |
| C. Custom pack made for the knob | Pack house builds to drawing | UN 38.3 about $0.8k to $8k and IEC 62133-2 about $1k to $8k (Asia-lab to US-lab range, section 10), 4 to 8 weeks, roughly 16 to 24 packs plus 20 to 40 cells consumed [LOW] | Kickstarter scale, only if no stock pack fits |

---

## 4. Canada

| Topic | Rule | Action | Conf. |
|---|---|---|---|
| Electrical safety | Provincial law (Canadian Electrical Code) requires a mark from a certification body accredited by the Standards Council of Canada on equipment connected to the supply. A USB-powered extra-low-voltage product fed from a certified source is generally outside mandatory certification | Not legally needed for a product sold without a charger. An NRTL listing with the Canadian prefix (cETLus, cULus) covers both countries for little extra (Canadian standard CSA C22.2 No. 113, fans and ventilators) | MED |
| Canada Consumer Product Safety Act | General prohibition on products that are a danger to health or safety. **Mandatory incident report to Health Canada within 2 days** of becoming aware, written report within 10 days. Keep supplier and customer records | Same incident log as for CPSC | HIGH |
| ICES-003 (radio noise from digital apparatus) | Class B limits; self-declaration; statement "CAN ICES-003(B) / NMB-003(B)" on the product or in the manual. Earlier issues exempted digital apparatus used exclusively in an appliance; current scope to be checked | Use the FCC Class B test report; add the bilingual statement | MED (LOW for the exemption) |
| Bilingual labelling | Federal: product identity and net quantity in English and French, dealer name and address. Quebec: every inscription on the product, packaging, manual and warranty in French with at least equal prominence (tightened from 1 June 2025) | **Use symbols, not words, on the product itself** (power symbol, lock/unlock arrows, filter icon). Bilingual box and manual | MED |
| Battery-charger efficiency | Canada regulates battery chargers in line with the US standard and may require a third-party energy-efficiency verification mark and import reporting. [added by auditor] As I recall it this is a requirement, not a possibility: unlike the US self-certification, Canada asks for a verification mark from an accredited certification body on regulated energy-using products, battery chargers included [MED]. Treat the "charger verification" line in the stage (iii) budget as likely, not optional | Check before shipping commercial quantities | LOW |
| Glass and ceramics | Regulations limit lead and cadmium release from glazed or decorated food-contact glassware | No decoration on the food side | MED |
| Transport | Transportation of Dangerous Goods Regulations mirror the UN rules | Ground shipping from the US as UN3481 | MED |

---

## 5. European Union

### 5.1 Which acts apply

| Act | Applies? | What it demands | Conf. |
|---|---|---|---|
| General Product Safety Regulation (EU) 2023/988, applicable since 13 December 2024 | Yes | Documented risk analysis and technical file kept 10 years; EU-established responsible person named on product or packaging; product and safety information in every online offer; accident reporting through the Safety Business Gateway | HIGH |
| Low Voltage Directive 2014/35/EU | **No** | Scope starts at 50 V AC / 75 V DC | HIGH |
| Machinery Directive 2006/42/EC, replaced by Machinery Regulation (EU) 2023/1230 from 20 January 2027 | **Probably yes** | Household appliances are excluded from machinery law only "insofar as they are covered by" the Low Voltage Directive. A battery appliance with a motor-driven part is below that directive's floor, so it falls back into machinery law (the same quirk that puts cordless vacuum cleaners there). CE marking by self-declaration; technical file; EU declaration of conformity naming an EU person authorised to compile the file; instructions in each national language | MED |
| EMC Directive 2014/30/EU | Yes | Emissions and immunity for household appliances: EN IEC 55014-1 and -2. Self-declaration | HIGH |
| RoHS Directive 2011/65/EU (as amended by 2015/863) | Yes | 0.1% by weight in each homogeneous material for lead, mercury, hexavalent chromium, PBB, PBDE and four phthalates (DEHP, BBP, DBP, DIBP); 0.01% for cadmium. Technical documentation to EN IEC 63000 | HIGH |
| Radio Equipment Directive | No | No radio. Stays that way only if no Bluetooth is added; a radio would also bring the EU radio-cybersecurity requirements | HIGH |
| **Battery Regulation (EU) 2023/1542** | Yes | Section 5.3 | HIGH |
| WEEE Directive 2012/19/EU | Yes | Crossed-out wheeled-bin mark; producer registration and reporting in every member state sold into | HIGH |
| Packaging: Regulation (EU) 2025/40 and national producer-responsibility schemes | Yes | Registration per country (Germany's packaging register is mandatory from the first parcel) | MED |
| REACH (EC) 1907/2006 | Yes (as articles) | Tell customers about any substance of very high concern above 0.1% by weight in any article; database notification for such articles; Annex XVII restrictions | HIGH |
| Persistent Organic Pollutants Regulation (EU) 2019/1021 | Yes | Bans PFOA, PFOS, short-chain chlorinated paraffins (a classic failure in cheap PVC cables) | HIGH |
| Food-contact law | Yes | Section 5.4 | HIGH |
| Ecodesign and energy label for domestic range hoods, Regulations (EU) 66/2014 and 65/2014 | **Unclear** | Section 5.6 | LOW |
| Standby and off-mode Regulation (EU) 2023/826 | Probably, for the charging standby | At or under 0.5 W standby; 0.3 W off-mode from 2027. Trivial against a 0.1 W design rule | LOW for applicability; MED for the numbers |
| Common-charger rules (Directive (EU) 2022/2380) | Not a listed product category | USB-C is the right choice anyway | MED |

### 5.2 The CE route in practice

1. **Standards to apply for the presumption of conformity:** EN 60335-1 with its battery-appliance annex, plus EN 60335-2-31 (or -2-65) to the extent it fits, plus a written risk assessment for everything those standards never imagined (an appliance sitting on a frying pan) [MED]. EN 62233 for electromagnetic fields is a formality at this power [MED].
2. **No notified body is needed** for this product class; the manufacturer signs the declaration of conformity [HIGH]. A CB test report from the same lab that does the NRTL work is the efficient way to populate the technical file (section 10).
3. **Instruction wording the hood standard already demands, to be adapted** [MED]: "accessible parts may become hot when used with cooking appliances"; "there is a fire risk if cleaning is not carried out in accordance with the instructions"; "do not flambé under the range hood"; cleaning method and frequency; the standard children-and-reduced-capability sentence; battery removal and disposal instructions.
4. **An EU address is unavoidable**: the responsible person under the General Product Safety Regulation and the technical-file contact under machinery law can be the same paid service, typically a few hundred euros a year [LOW].
5. From **20 January 2027** the Machinery Regulation replaces the directive [HIGH for January 2027; MED for the day]. Digital instructions become acceptable in general, but consumer products still need the safety information on paper [MED].

### 5.3 Battery Regulation (EU) 2023/1542: dates and design impact

| Date | Requirement | Conf. |
|---|---|---|
| 18 February 2024 | Regulation applies in general | HIGH |
| 18 August 2024 | Restrictions on mercury, cadmium and lead in batteries; CE marking and EU declaration of conformity for batteries | MED |
| 18 August 2025 | Waste-management and producer-responsibility chapter applies; old Battery Directive repealed; separate-collection symbol on batteries | MED |
| 18 August 2026 | General information label on the battery: manufacturer, category, batch or serial, date and place of manufacture, weight, capacity, chemistry, hazardous substances, extinguishing agent, critical raw materials | MED |
| **18 February 2027** | **Article 11: portable batteries in products must be readily removable and replaceable by the end-user.** QR code on batteries | HIGH for Article 11; MED for the QR code |

- "Readily removable" means removable with **commercially available tools**, without specialised tools (unless supplied free with the product), proprietary tools, heat or solvents [HIGH]. "Replaceable" means a compatible battery can be fitted without loss of function or safety, so soldered tabs and glued-in cells fail [MED]. Removal and replacement instructions must be supplied; spare batteries must be obtainable for at least 5 years after the last unit is placed on the market; software must not block a compatible replacement [MED].
- The derogation covers appliances "specifically designed to operate primarily in an environment that is regularly subject to splashing water, water streams or water immersion, and that are intended to be washable or rinseable" (toothbrushes, shavers), and only where safety requires it [MED]. PanHalo's power puck is explicitly wipe-clean and never rinsed, so it does not qualify.
- If the pack carries the PanHalo name, PanHalo is the battery "manufacturer" and owns the battery's declaration of conformity and label. If it is a stock pack under the pack maker's name, PanHalo is an importer or distributor with lighter duties (check the label, add importer details) [MED].
- Producer registration and take-back financing are per member state, through an authorised representative for a non-EU distance seller [HIGH].

**Design consequence:** a wrapped single-cell pack with a keyed 2-pin (or 3-pin with thermistor) connector, in a pocket closed by a door with one or two ordinary cross-head or Torx screws. Label on the pack. One page in the manual. This also satisfies the US loose-cell concern and California's "easily removable" test.

### 5.4 Food-contact law in the EU

| Layer | Requirement | Conf. |
|---|---|---|
| Framework Regulation (EC) 1935/2004 | Article 3: no transfer that endangers health or changes the food's composition, taste or smell unacceptably. Article 15: "for food contact" or the glass-and-fork symbol unless the article is obviously for food; name and address; identification for traceability. Article 17: traceability one step up and one step down | HIGH |
| Good manufacturing practice, Regulation (EC) 2023/2006 | Documented quality system at the makers of food-contact parts | HIGH |
| Plastics, Regulation (EU) 10/2011 | Positive list of monomers and additives; overall migration limit 10 mg/dm²; specific migration limits; **repeated-use articles are tested three times and the third result must comply**; high-temperature fatty contact tested for 2 h at 175 °C in vegetable oil; written declaration of compliance passed down the supply chain | HIGH (limit and principle); MED (test condition) |
| Bisphenol A, Regulation (EU) 2024/3190 | Bans BPA and other hazardous bisphenols in food-contact materials; in force 20 January 2025; transition periods of 18 to 36 months | MED |
| Recycled plastic, Regulation (EU) 2022/1616 | Only from authorised processes | MED |
| Silicone (not a "plastic" in EU law) | National rules: German BfR Recommendation XV (volatile organic matter at or under 0.5% after 4 h at 200 °C) and the LFGB sensory test; French order of 25 November 1992 | MED |
| Metals | Council of Europe resolution and technical guide on metals and alloys (release limits) | MED |
| Glass | No harmonised measure; lead/cadmium release methods (EN 1388-2) | MED |

"LFGB tested" means tested against the German Food and Feed Code package, which EU retailers treat as the de facto benchmark; it is stricter than the US test on silicone volatiles and on taste/odour transfer [MED]. A silicone rim that passes LFGB will pass everywhere. [flagged by auditor: "everywhere" overstates it. France applies its own silicone order (table above) with its own test set, and the materials report K09 calls it stricter. If France is a target market, order the French tests with the German ones; the cost is in the same range.]

A point for the materials team: the **test temperature must be the real worst case**. A silicone rim resting on the edge of a cast-iron pan at searing heat can exceed the 200 to 230 °C continuous rating usually quoted for food-grade silicone [MED]. Either keep silicone off the hottest metal (a stainless bead as the contact land) or state a maximum pan temperature and test at it.

### 5.5 Chemicals: the practical short list

- RoHS: lead-free solder; RoHS-declared components; XRF screen of solder joints, cable and black plastics on the first production lot [HIGH].
- REACH: siloxanes D4, D5 and D6 are substances of very high concern [HIGH]; un-baked silicone parts can exceed 0.1% and trigger a customer-information duty. The post-bake that food-contact law needs also solves this [MED].
- REACH Annex XVII: polycyclic aromatic hydrocarbons at or under 1 mg/kg in rubber or plastic parts that touch skin (black grips and rims coloured with carbon black) [MED].
- POPs: ask cable suppliers for a short-chain chlorinated paraffin statement [MED].

### 5.6 Could the EU range-hood energy rules apply? [LOW]

Regulations (EU) 65/2014 (energy label) and 66/2014 (ecodesign) define a domestic range hood as a motor-operated appliance "intended to collect contaminated air from above a hob" [MED for the wording]. Read literally that could catch PanHalo. I believe the rules and their measurement standard (EN 61591) presuppose a mains-powered hood mounted above a hob, and I know of no portable hood sold with an energy label, but I cannot confirm either point [LOW].

If it did apply, the numbers would not be a problem [my estimate; formulas as recalled, LOW]:

| Quantity | Formula | V2 value (18 m³/h, 120 Pa, 3 W, 0.2 W light) |
|---|---|---|
| Fluid-dynamic efficiency | FDE = Q x P / (3600 x W) x 100 | 18 x 120 / (3600 x 3) x 100 = 20% (the minimum I recall is 8) |
| Annual energy | AEC = (W x 60 x f + W_L x 120) / 60,000 x 365, with f = 2 - 3.6 x FDE / 100 = 1.28 | 1.55 kWh/yr |
| Reference | SAEC = 0.55 x (W + W_L) + 15.3 | 17.1 |
| Energy-efficiency index | EEI = AEC / SAEC x 100 | 9.1 (best class starts below 30) |

The burden would be the label, the product fiche and the EU product-database registration, not the design. Ask the EU representative for a written view before the first EU sale.

### 5.7 Producer-responsibility registrations: the real cost of selling into the EU

- Three separate schemes (electrical equipment, batteries, packaging) in **each** country sold into, registered before the first sale, each needing a local authorised representative for a non-EU seller [HIGH]. Marketplaces must verify the registration numbers in Germany and France [HIGH].
- Germany: one register for equipment and batteries and a separate packaging register. France: a unique identifier from an approved scheme, plus the Triman logo and sorting information on the product or pack [MED].
- Cost [LOW]: Germany roughly EUR 700 to 2,000 in the first year including the representative; France roughly EUR 300 to 1,000; similar elsewhere.
- **Recommendation:** do not open "ships to all of Europe" on Kickstarter. Either pick two or three countries (Germany, France, Netherlands) and register properly, or sell to the EU through a fulfilment partner that acts as importer and carries the registrations, or defer the EU to a second wave.

### 5.8 Markings needed for the EU version

CE mark (at least 5 mm high); manufacturer name, postal and electronic address; EU responsible person name and addresses; model and batch or serial; rating (5 V DC, 1 A; Li-ion 3.6 V, 3000 mAh, 10.8 Wh); Class III symbol; crossed-out wheeled bin with bar (product and battery); food-contact symbol on the dome or its packaging; Triman for France; safety instructions in each destination language.

---

## 6. United Kingdom

| Topic | Rule | Conf. |
|---|---|---|
| Marking | Great Britain recognises CE marking indefinitely for the product regulations concerned here (EMC, machinery, RoHS); UKCA is optional. Northern Ireland follows EU rules including the General Product Safety Regulation | MED |
| General safety | General Product Safety Regulations 2005 in Great Britain; the Product Regulation and Metrology Act 2025 gives ministers power to update product law, including duties for online marketplaces | MED |
| Food contact | EU framework and plastics rules retained in Great Britain law | MED |
| Electrical-waste registration | Small producers (under 5 tonnes a year) register directly with the environmental regulator for a small annual fee (about GBP 30) | MED |
| Batteries registration | Small producers (under 1 tonne a year of portable batteries) register for a small annual fee | MED |
| Packaging | Producer-responsibility thresholds (about GBP 1 million turnover and 25 tonnes of packaging) exempt a start-up | MED |
| Removable battery | No UK equivalent of the EU 2027 rule that I know of | LOW |
| VAT | For consignments up to GBP 135 the overseas seller registers for and charges UK VAT at the point of sale | HIGH |

The UK is the cheapest non-North-American market to add: the EU technical file and CE mark carry over, and the registrations cost tens of pounds.

---

## 7. Platform rules

### 7.1 Amazon

| Requirement | Detail | Conf. |
|---|---|---|
| Liability insurance | Commercial general liability of at least $1 million per occurrence, naming Amazon as additional insured, once sales exceed $10,000 in any month | HIGH |
| Lithium products | Battery data at listing; UN 38.3 test summary; safety data sheet or exemption sheet. Amazon's lithium policy names UL 2054, UL/IEC 62133 and UL 1642 as acceptable battery standards | MED |
| Category document requests | For a product classified as a fan, hood or kitchen electric, Amazon can demand at any time a test report from an ISO/IEC 17025-accredited lab to the standard it names for the category (UL 507 for fans and hoods; the UL 1026 family for heated kitchen appliances), plus product images showing the rating marks | LOW |
| California air cleaners | Items in the air-purifier categories are blocked from California without a CARB executive-order number | MED |
| FCC | A Supplier's Declaration or an exemption attestation may be requested for anything electronic | MED |
| Food contact | Declarations or test reports for kitchenware can be requested | MED |
| Brand Registry | Needs a registered or pending trademark | HIGH |
| Listing claims | "HEPA", "FDA approved", "UL listed", antimicrobial and health claims are routinely policed | MED |

Practical reading: Amazon is where the NRTL test report becomes unavoidable. Plan the Amazon listing after the listing or test report exists, not before.

### 7.2 Kickstarter

| Rule | Detail | Conf. |
|---|---|---|
| Working prototype | Hardware projects must show a prototype that reflects the product's current state; functionality that does not exist yet may not be simulated | HIGH |
| No photorealistic renderings | Technical drawings, CAD views and sketches are allowed when clearly identified; photorealistic renders of the product are not | HIGH |
| Honest presentation, risks section | "Risks and challenges" is mandatory; projects may not mislead or misrepresent facts | HIGH |
| No health claims | Items claiming to cure, treat or prevent an illness or condition are prohibited | HIGH |
| AI disclosure | Use of AI-generated images or text in the project must be disclosed | MED |
| Fees | 5% platform fee plus payment processing of about 3% + $0.20 per pledge | HIGH |
| Creator obligation | Fulfil rewards; if that becomes impossible, explain, show how funds were used and offer what remedy is possible. The FTC and state attorneys general have taken action against creators who took the money and did not deliver | HIGH |
| Sales tax, VAT | Not collected by Kickstarter; the creator's responsibility (EU import one-stop-shop for consignments up to EUR 150; UK VAT as in section 6) | MED |

Consequences for this project:

1. The V2 hand-built prototype is the campaign's hero asset. Film it with instruments in frame.
2. The archive image "PanHalo_Black_Rim_Concept.png" is an AI-edited photograph of a product state that was never built. It cannot be used on Kickstarter as a product image, and on the landing page it should be captioned as a concept image.
3. Line drawings, exploded views and plainly non-photorealistic CAD views of V2 can appear if clearly labelled as design drawings, and only after the provisional patent application is filed (section 9). Photorealistic renders of V2 cannot appear at all.
4. Certification wording for the campaign page: "Designed to UL 507 and IEC 60335; third-party testing scheduled for [month]". Never "UL listed", "CE certified" or "FDA approved" in advance. "FDA approved" is never correct for housewares.
5. The $1 reservation funnel takes money before a product exists. State in plain words that it is a refundable deposit, refund on request, with no delivery date promised.
6. Email list: commercial emails need a postal address and an unsubscribe link; EU or UK sign-ups need consent and a privacy notice [HIGH].

---

## 8. Advertising claims and substantiation

### 8.1 The legal standard

- Under Section 5 of the FTC Act an advertiser must have a **reasonable basis before a claim is made**; objective performance claims need competent and reliable evidence, and a claim that cites a level of proof ("lab tested", "tests show") needs at least that level [HIGH].
- "Up to X%" is read by consumers as what they will typically get; the FTC expects the advertiser to be able to show that an appreciable number of users achieve the maximum under normal conditions [MED]. Publish the typical result.
- Health-related claims need a much higher standard (in practice, clinical evidence) [MED]. Make none.
- Besides the FTC: state consumer-protection laws and class actions (California especially), competitor challenges through the advertising self-regulation body, and platform takedowns [HIGH].

### 8.2 "Captures X% of smoke": what the number has to mean

The room-level result is the product of two efficiencies:

room reduction = capture fraction (how much of the fume leaves through the filter rather than around the lid) x single-pass filter efficiency (for the particle sizes that cooking produces, mostly 0.02 to 0.5 µm [MED]) and it changes as the filter loads with oil.

A defensible claim therefore needs a system test, not a media datasheet:

| Element | Minimum for a defensible claim |
|---|---|
| Source | A fixed recipe: same pan, same burner setting, same food mass and oil, same duration (for example two 250 g beef patties, 12-inch cast iron, 8 minutes) |
| Room | Closed room or chamber of stated volume, ventilation off, mixing fan on, air-change rate measured by decay |
| Metric | Time-integrated PM2.5 above background (µg·min/m³) over the cook plus a fixed decay window, with and without PanHalo; optionally total VOC by a photo-ionisation detector for an odour proxy |
| Baselines | (a) open pan, (b) same pan with an ordinary glass lid lifted at the same moments. Name the baseline in the claim |
| Replication | At least 5 paired runs; report the mean and the range |
| Filter state | Repeat at the end of the claimed filter life; claim the lower figure or say "with a new filter" |
| Instruments | Named model; a reference-grade photometer if possible, or two cross-checked low-cost sensors with the limitation stated |
| Independence | One replicate set by a third-party lab before the headline number goes on a campaign page |

Example of acceptable wording once measured: "In our tests PanHalo cut the smoke particles (PM2.5) reaching the room by an average of NN% compared with cooking the same burgers in an open pan (5 runs each, 30 m³ closed room; full method published on the product website)."

### 8.3 "HEPA" and filter-grade language

- In the US "HEPA" has no statutory consumer definition but is universally understood as at least 99.97% removal at 0.3 µm (the Department of Energy standard); in Europe EN 1822 class H13 means at least 99.95% at the most penetrating particle size [HIGH].
- The claim attaches to the **installed, sealed assembly at its real airflow**, not to a roll of media. A small pleated cartridge with any bypass at the seal, loaded with oil that discharges electret fibres, will not hold it [MED].
- Air-purifier brands have been pushed off "HEPA" and "True HEPA" wording by competitor challenges and class actions [MED].
- **Rule: never use "HEPA", "HEPA-type", "H13" or "99.97%".** Say "fine-particle filter" and give the measured system result.
- Also avoid, for the regulatory reasons in section 2: "air purifier", "air cleaner", "CADR" (CARB, DOE), "antibacterial", "kills germs" (EPA), "protects your lungs", "asthma", "carcinogens" (FDA, FTC).

### 8.4 Noise claims

- State distance, weighting and mode: "NN dBA at 1 m, Normal mode".
- EU declarations and hood datasheets use **sound power**, which is a different number: for a source on a reflecting surface, L_W = L_p(1 m) + 10 x log10(2 x pi x 1²) = L_p + 8.0 dB [HIGH]. So 45 dBA at 1 m corresponds to about 53 dB(A) sound power. Any comparison with a competitor must use the same quantity.
- Measurement for substantiation: background at least 10 dB below the reading, a Class 2 meter or better, the product on a pan on a hob, microphone 1 m from the puck at ear height; or a lab test to IEC 60704-1 [MED].

### 8.5 Claim ladder

| Claim | Evidence needed before publishing | Rough cost |
|---|---|---|
| "Fits 10 to 12 inch pans" | Fit check on a stated list of pans | $0 |
| "NN dBA at 1 m on Normal" | Section 8.4 | $0 to $150 (meter) |
| "Runs NN minutes per charge on Normal" | Measured at 25 °C, new cell, and at 80% capacity | $0 |
| "Dome, collar, basket and mesh are dishwasher-safe" | 100 or more real dishwasher cycles with inspection, or EN 12875-1 at a lab | $0 to $1,500 |
| "Cuts smoke reaching the room by NN%" | Section 8.2 | $300 to $800 in-house; $3k to $8k third party [LOW] |
| "Reduces cooking odour" (qualitative) | VOC proxy data or a blind sniff panel, documented | $0 to $2k |
| "Filter lasts NN cooks" | Define a "cook"; show performance and pressure drop at NN | in-house |
| "Works on gas, electric and induction" | Thermal and flame tests on each (section 13.3) | in-house |
| "Food-contact safe materials", "BPA-free", "no PFAS in any food-contact or fume-path part" [corrected by auditor; the original listed "PFAS-free", which is false for any product containing a Li-ion cell, see section 2.7] | Supplier declarations plus lab reports; California forbids "free of" claims when a chemical of the same family is present | $500 to $2k |
| "Tested to UL 507 / IEC 60335" | The lab's report | section 10 |
| "ETL listed" / "UL listed" / CE | Only once issued | section 10 |

---

## 9. Patent and IP housekeeping (brief; an attorney should confirm)

### 9.1 Utility patent position and timing

| Fact | Consequence | Conf. |
|---|---|---|
| US 6,997,975 B2 (Stefanoni; filed 2003, expired) discloses a tempered-glass universal lid with a central opening, a carbon filter in the knob and a battery fan in the knob | The basic architecture is free to use and cannot be patented by anyone. Protection is available only for specific, new features (make-up-air path and wall jet, cartridge and seal format, the battery thermal layout, the fail-safe behaviours, the lock) | HIGH for the principle |
| US 12,185,869 B2 (lid with internal fan for cooling food; in force; claims unread) | Read the independent claims and chart each element against V2. Any claim broad enough to cover a filtered-lid fan generally would read on Stefanoni's 2002 disclosure and be invalid, so the granted claims are probably narrower, but that is an inference, not an opinion. If every element of an independent claim is present in V2, pay for a short freedom-to-operate letter (about $2k to $5k [LOW]) | MED |
| The V1 landing page has been public since about 12 March 2026 (the date in an archived screenshot's file name; check the actual first-publish date, the deadline moves with it) | US: one-year grace period for the inventor's own disclosure, so anything that page disclosed must be on file by about 12 March 2027 or it is lost. Most other countries (EU, China) have no general grace period, so V1 features are already unprotectable there. Features that exist only in V2 are clean everywhere as long as they stay confidential. [added by auditor] The date matters for V2 as well: once the year has passed, the founder's own V1 page becomes prior art against V2 claims in the US and can be combined with the expired Stefanoni patent in an obviousness rejection, so the V2 application should be on file before it. The screenshot gives only the latest possible first-publication date: check for earlier public showings too (course or competition presentations, social posts, adverts, the prototype photo, anything sent to suppliers without an NDA) | HIGH for the rule |
| On-sale bar | A commercial offer for sale more than a year before filing also bars a US patent. A $1 reservation is unlikely to count, but it is one more reason not to let the calendar run | MED |
| Provisional application | Holds a filing date for 12 months; must actually describe and enable what will be claimed later (drawings, alternatives, ranges, test data). USPTO fee $65 for a micro entity ($130 small, $325 large) | HIGH for the 12 months; MED for fees |
| Non-provisional | Due within 12 months of the provisional. USPTO filing, search and examination about $400 micro / $800 small; attorney preparation typically $8k to $15k | MED |

**Sequence:** (1) freeze the V2 inventive features; (2) file a US provisional **before** any render, photo, pilot hand-out without NDA, or supplier disclosure without NDA; (3) only then update the landing page; (4) decide on the non-provisional and foreign filings at month 10, with campaign data in hand.

### 9.2 Design protection

- US design patent: protects appearance; term 15 years from grant; no maintenance fees [HIGH]. USPTO fees about $260 micro / $520 small for filing, search and examination, plus an issue fee of similar size [MED]; drawings $400 to $800; attorney $1.5k to $3k [LOW].
- File separate designs for (a) the assembled lid, (b) the puck alone, (c) **the filter cartridge**. The cartridge design is what deters look-alike refills, since a warranty cannot (section 2.9).
- US grace period is one year for designs too [HIGH]. The EU gives a 12-month grace period and automatic three-year unregistered protection from first disclosure in the EU; a registered EU design costs about EUR 350 [MED]. China has no grace period: file there within 6 months of the US design filing if manufacturing or selling there matters [HIGH for the 6-month priority].

### 9.3 Trademark

- File a US intent-to-use application for PANHALO now: base fee $350 per class [MED]. Likely classes: 21 (household and kitchen utensils; lids for pots and pans) and 11 (ventilating and air-filtering apparatus; extractor hoods) [MED].
- **Clearance risk:** "HALO" is a crowded term, including at least one outdoor-cooking appliance brand using HALO [LOW]. Do a knockout search (USPTO database, both classes, PANHALO / PAN HALO / HALO) before buying packaging or tooling with the name on it; a one-hour attorney opinion is cheap insurance.
- A pending or registered mark is also the key to Amazon Brand Registry [HIGH].
- If manufacturing in China, register the mark in China before sending drawings to factories (first-to-file system; squatting is common) [HIGH]. About $500 to $800 through an agent [LOW].

### 9.4 Housekeeping items that are easy to miss

| Item | Why | Conf. |
|---|---|---|
| Yale's claim on the invention | University patent policies claim inventions made with significant use of university facilities or funds. Coursework and extracurricular student projects are normally student-owned, but if university workshop time, staff help or grant money went into PanHalo, get a written statement from the university's technology-transfer office that it claims no interest | LOW for Yale's specifics |
| Inventorship where AI tools helped with the design | Only natural persons can be inventors; the named inventor must have conceived the claimed features. Keep dated notes of the founder's own design decisions and tell the patent attorney that AI design assistance was used. USPTO guidance on AI-assisted inventions was revised in late 2025 | MED |
| Other contributors | Anyone who contributed to a claimed feature is a co-inventor and co-owner unless they assign their rights. Get assignments from friends or contractors who helped | HIGH |
| NDAs | Use them with glass, moulding and pack suppliers until the provisional is filed; for Chinese factories use a China-enforceable non-use / non-disclosure / non-circumvention agreement | MED |
| Low-cost legal help | The USPTO Patent Pro Bono Program and law-school IP clinics take income-qualified inventors | MED |
| Marking | "Patent pending" only after a filing exists; never "patented" before grant | HIGH |
| Entity | Form a limited-liability company before the first unit leaves the founder's hands; assign the IP to it | recommendation |

---

## 10. Test-lab costs and timelines for a start-up

All figures are recalled quote ranges for a simple battery appliance, not quotations. Asian branches of the same international labs are typically 20 to 60% cheaper.

| Work item | What you get | US / EU lab | Asia lab | Lead time | Conf. |
|---|---|---|---|---|---|
| EMC pre-scan | Plots and a fix list | $500 to $1,500 | $200 to $600 | 1 day | MED |
| FCC Part 15B Class B + ICES-003 | Report supporting the Supplier's Declaration | $1,500 to $3,500 | $600 to $1,500 | 1 to 2 weeks | MED |
| EU EMC (EN 55014-1 and -2) | Report for the CE file | $2,500 to $6,000 | $800 to $2,000 | 2 to 3 weeks | MED |
| NRTL preliminary design review | Written findings on drawings and a prototype before tooling | $1,500 to $4,000 | n/a | 1 to 3 weeks | LOW |
| One-off safety test report (UL 507 or IEC 60335), no listing | Report from an accredited lab; no mark, no factory audits | $5,000 to $10,000 | $2,500 to $6,000 | 4 to 8 weeks | LOW |
| NRTL listing, US + Canada mark | Listing and the right to apply the mark | $12,000 to $25,000 | somewhat lower through the same labs' Asian sites | 8 to 14 weeks | LOW |
| Listing upkeep | Initial factory inspection, then about four inspections a year plus file fees | $1,000 to $2,000 once; $2,000 to $4,000 per year | same | ongoing | LOW |
| CB report IEC 60335-1 + Part 2, bundled with the NRTL project | Basis of the EU/UK technical file and of other national marks | add $4,000 to $10,000 | add $2,000 to $5,000 | same project | LOW |
| UN 38.3 on a custom pack | Test summary | $4,000 to $8,000 | $800 to $3,000 | 4 to 8 weeks | LOW |
| IEC 62133-2 on a custom pack | CB certificate | $4,000 to $8,000 | $1,000 to $3,500 | 4 to 6 weeks | LOW |
| Food-contact tests | Report per material, colour and regime | $150 to $700 each | 30 to 50% lower | 7 to 10 working days | LOW |
| RoHS screening | XRF report on risk materials | $300 to $1,500 per bill of materials | $10 to $30 per material | 1 week | LOW |
| REACH substances-of-very-high-concern screen | Report | $200 to $500 per composite sample | lower | 1 to 2 weeks | LOW |
| DOE battery-charger test | Data for the federal certification | $0 self-tested; $800 to $2,500 at a lab | lower | 1 week | LOW |
| Noise to IEC 60704 | Declared sound power | $1,500 to $4,000 | lower | 1 to 2 weeks | LOW |
| Performance test (particles, VOC) in a chamber | Third-party report for claims | $3,000 to $10,000 | n/a | 2 to 4 weeks | LOW |
| Transit test (ISTA 3A) | Packaging report | $800 to $2,000 | lower | 1 week | LOW |
| Product-liability insurance, $1M per occurrence / $2M aggregate | Policy | $2,000 to $6,000 a year at low revenue | n/a | 1 to 3 weeks to bind | LOW |

Working with labs:

- Use one lab for safety and EMC; ask for the preliminary design review **before** tooling; send the regulatory identity sentence from section 0.3 item 7 with the request for quotation so that three labs quote the same scope.
- Expect one failure on the first pass; plan 4 to 6 extra weeks.
- Start the listing project at least 4 months before the first production shipment. The EU producer registrations take 6 to 10 weeks; a trademark takes 8 to 12 months to register; a design patent takes well over a year unless expedited [MED].
- Labs within a drive of New Haven include Intertek (Massachusetts, upstate New York), UL Solutions (Long Island), TÜV Rheinland and TÜV SÜD (Connecticut / Massachusetts) and Bureau Veritas (Massachusetts) [LOW for current site list].
- Insurance: use a broker; mainstream small-business insurers sometimes decline pre-revenue lithium hardware; read the policy for a lithium-battery exclusion; ask the contract manufacturer for its own product-liability certificate naming the brand as additional insured [MED].

### 10.1 Product-liability insurance in a little more detail

| Question | Answer | Conf. |
|---|---|---|
| What to buy | Commercial general liability that includes products and completed operations; $1M per occurrence / $2M aggregate is the level Amazon and most retailers write into their terms | HIGH for the Amazon level |
| When | Before the first unit leaves the founder's hands (a small policy for the pilot), raised to $1M before the first sale and to $2M before thousands of units ship | recommendation |
| What it costs | Minimum premiums dominate at low revenue: roughly $600 to $2,500 a year for a small pre-revenue policy, $2,000 to $6,000 for $1M / $2M, $3,000 to $10,000 at Kickstarter scale. Above that, premiums run at a fraction of a percent to a few percent of revenue for consumer electronics | LOW |
| What underwriters ask | Product description, where it is made, certifications and test reports (they look for UL or IEC battery reports and an NRTL mark), quality-control and recall procedures, warnings and instructions, claims history | MED |
| Clauses to read | Lithium-battery exclusions; territory (US-only policies do not cover a backer in Germany); whether crowdfunding rewards count as sales; whether recall costs are covered (usually not without a separate product-recall extension) | MED |
| Other parties | Get a certificate from the contract manufacturer and the pack maker naming the brand as additional insured; Amazon and retailers will ask to be named on yours | MED |

---

## 11. Minimum viable compliance set by stage

### 11.1 Matrix

MUST = a legal duty as I understand it. DO = not strictly required, but skipping it would be imprudent. A dash = not needed at that stage.

| Item | (i) Pilot, 25 to 50 units, friends and family, US | (ii) 300 units, own website, US | (iii) Kickstarter scale |
|---|---|---|---|
| Company formed, IP assigned to it | DO | DO | DO |
| US provisional on file **before units leave the founder's hands** (unprotected hand-outs are public disclosure) | DO | done | Non-provisional decision at month 10 to 12 |
| Trademark application | DO | DO | Pending or registered |
| Cell or pack from a traceable source with UN 38.3 summary, IEC 62133-2 report and safety data sheet on file | MUST if any unit is shipped by carrier; DO otherwise | MUST | MUST |
| Hardware protection chain (section 12.1) and the in-house test plan (section 13.3) | DO, on every design revision | DO | Verified by the lab |
| Written pilot agreement (prototype status, known risks, use limits, return of unit, confidentiality) | DO | n/a | n/a |
| Incident log, serial numbers, CPSC and Health Canada reporting readiness | MUST (15(b) applies to anything distributed) | MUST | MUST |
| Liability insurance | DO (small policy) | DO ($1M) | In practice required ($2M); MUST for Amazon above $10k a month |
| Food-zone material declarations | DO | DO, plus the cheap lab tests | Full test set on production parts |
| No PFAS; California AB 1200 disclosure page | DO | MUST for California sales | MUST |
| CARB applicability answer | Ask now | Resolve before the first California shipment | Resolved |
| FCC | Not needed (prototype; likely exempt) | DO: Class B test and Supplier's Declaration | DO; retest after changes |
| DOE battery-charger compliance and certification | Not needed for loaned prototypes [LOW] | MUST [MED] | MUST |
| NRTL | n/a | DO: preliminary design review | DO: listing (or at least a test report); MUST for Amazon and retail |
| Published performance numbers substantiated | No public claims from pilot data without the protocol of section 8.2 | MUST for every number on the site | MUST, with one third-party replicate |
| Lithium shipping (packaging, mark, carrier rules) | MUST if shipped | MUST | MUST, including freight from the factory |
| Manual, warnings, markings | DO: two-page safety sheet | DO: full manual and rating marks | Full; bilingual for Canada; translated for the EU |
| Terms of sale, warranty wording, privacy notice | n/a | MUST | MUST |
| Design patent applications | n/a | DO before the V2 look is revealed | DO |
| EU / UK set (section 5, 6) | n/a | n/a | Only for the countries actually opened |

Notes on the pilot. Friends and family do not reduce liability; a loaned prototype that burns a kitchen is the founder's problem whatever the paperwork says. Keep the pilot small, local, on induction or electric hobs until the gas tests are done, with a rule that the unit is never charged or left running unattended, and collect the units back at the end.

### 11.2 Budgets (first-year cash, wide ranges) [LOW]

**(i) Pilot**

| Item | Low | High |
|---|---|---|
| Company formation and basics | $150 | $400 |
| US provisional (self-filed micro-entity fee, up to attorney-reviewed) | $65 | $4,000 |
| Trademark intent-to-use, 1 to 2 classes | $350 | $700 |
| Small general / product liability policy | $600 | $2,500 |
| Test kit: thermocouple logger, USB power meter, IR thermometer, sound meter | $150 | $400 |
| Pilot agreement template review | $0 | $600 |
| Lithium-compliant cartons and labels | $20 | $100 |
| **Total** | **$1,335** | **$8,700** |

**(ii) 300 units direct to US consumers**

| Item | Low | High |
|---|---|---|
| EMC pre-scan, FCC 15B / ICES-003 test and report | $1,500 | $3,500 |
| NRTL preliminary design review | $1,500 | $4,000 |
| Pack-level UN 38.3 + IEC 62133-2 (zero with a stock certified pack) | $0 | $8,000 |
| DOE battery-charger test and certification (zero if self-tested) | $0 | $2,500 |
| Food-contact lab tests, US set | $500 | $2,000 |
| Chemical screens (lead, cadmium, phthalates, RoHS on risk parts) | $300 | $1,200 |
| Claim substantiation (in-house instruments, up to one third-party run) | $300 | $8,000 |
| Product-liability insurance, first year | $2,000 | $6,000 |
| Terms, warranty, privacy, manual review | $500 | $2,500 |
| US design patent(s) with drawings | $700 | $3,000 |
| **Total** | **$7,300** | **$40,700** |

A lean but responsible version of (ii) is about $12k to $20k: stock certified pack, self-tested charger, in-house performance data, one design patent.

**(iii) Kickstarter scale, US + Canada**

| Item | Low | High |
|---|---|---|
| NRTL listing, US + Canada | $12,000 | $25,000 |
| Factory inspection and first-year upkeep | $3,000 | $6,000 |
| EMC retest after design changes | $1,500 | $3,500 |
| Pack-level UN 38.3 + IEC 62133-2 (zero with a stock certified pack) | $0 | $12,000 |
| Food-contact tests on production parts | $800 | $2,000 |
| Third-party performance and noise tests | $5,000 | $15,000 |
| Transit test | $800 | $2,000 |
| Product-liability insurance $2M, first year | $3,000 | $10,000 |
| Non-provisional utility patent and a freedom-to-operate letter | $10,000 | $20,000 |
| Canada: bilingual pack and manual, charger verification if required | $500 | $3,000 |
| **Total** | **$36,600** | **$98,500** |

**EU / UK add-on**

| Item | Low | High |
|---|---|---|
| CB report bundled with the NRTL project | $4,000 | $10,000 |
| EU EMC, bundled | $1,500 | $4,000 |
| EU / LFGB food-contact tests | $1,000 | $3,000 |
| RoHS / REACH / POPs tests and file | $1,000 | $3,000 |
| EU responsible person / representative, first year | $400 | $1,500 |
| Producer registrations, 2 to 4 countries, first year | $2,000 | $6,000 |
| Translations, 4 to 6 languages | $800 | $2,500 |
| EU and UK design and trademark filings | $1,500 | $4,000 |
| **Total** | **$12,200** | **$34,000** |

**What it means per unit** [my estimate]: stage (iii) alone is $36,600 to $98,500, which is $18 to $49 per unit at 2,000 units, $12 to $33 at 3,000 and $7 to $20 at 5,000. The whole US/Canada path from pilot to fulfilment sums to about $45k to $148k; with the EU and UK, $57k to $182k. Against a $79 price this is too large to hide in the margin of the first batch. It belongs in the campaign funding goal as a named line ("safety certification, testing and insurance"), which backers of a lithium kitchen product will read as a reason to trust the project.

Cheapest responsible path to a US-only Kickstarter: stock certified pack; one lab for a combined listing and EMC project quoted through an Asian site of an international lab while the product is being tooled; in-house performance data with one third-party replicate; provisional self-drafted and attorney-reviewed; EU deferred. That lands near the low end, roughly $40k to $50k.

---

## 12. Design-for-compliance list: build these into V2 now

### 12.1 Battery and the protection chain

Principle: every safety function has a hardware implementation that works with the microcontroller erased.

| Layer | Function | Hardware | Note | Conf. |
|---|---|---|---|---|
| 1. Cell | Intrinsic safety devices (vent, current-interrupt device); wide temperature rating | Tier-1 18650 bought through an authorised distributor, with UL 1642, IEC 62133-2 and UN 38.3 documents. Prefer a power cell rated to 75 °C or more on discharge (Samsung 25R / 30Q class) over an energy cell rated to 60 °C | Counterfeit cells are common on marketplaces; "9,900 mAh" 18650s do not exist | MED |
| 1b. Chemistry alternative | Much higher abuse tolerance at the cost of energy | Lithium iron phosphate: 18650 about 1.6 Ah x 3.2 V = 5.1 Wh; 26650 about 3.3 Ah x 3.2 V = 10.6 Wh [my estimate]. Needs a charger with a 3.6 V float | Hold as plan B if the fan-off test (section 13.2) cannot be met with a 75 °C cell. [added by auditor] LFP lowers the severity of a failure but is itself normally rated to about 60 °C, so it does not rescue a design whose cell runs hot (section 13.2, option 4) | MED |
| 2. Cell protection | Over-voltage (about 4.25 to 4.30 V), under-voltage (2.5 to 2.8 V), over-current, short circuit | Protection IC plus back-to-back MOSFETs **inside the pack** | Independent of everything on the main board | HIGH |
| 3. Fault-energy limit | Limits what any downstream short can draw | One-time fuse of 5 A [corrected by auditor; the original read "4 to 5 A"] at the pack or within 10 mm of the battery connector | Section 12.2. 3.0 A continuous is 75% of a 4 A fuse before any derating for a warm puck, which invites nuisance opening; 5 A is also the largest fuse the IEC 62368-1 limited-power-source table allows at this voltage [MED]. The pack's own over-current trip must sit above the boost current too: the battery report (K08) asks for 5 to 6 A because common protection boards trip at 2.5 to 3.75 A | MED |
| 4. Charger | Constant current / constant voltage, at or under 1 A (about one-third C), **thermistor input that blocks charging below 0 °C and above 45 °C**, safety timer, input tolerant of at least 20 V | A charger IC with those functions built in (not a charger whose temperature limit lives in firmware) | Consider a 4.10 V float instead of 4.20 V: about 10% less capacity, roughly double the cycle life and more margin for a cell that lives warm | MED |
| 5. Cell over-temperature | Opens the cell circuit when the cell is too hot | Resettable bimetal cut-off ("mini-breaker") in the 72 to 77 °C class, taped to the cell, in series [corrected by auditor; the original read "or one-shot thermal fuse in the 72 to 85 °C class"] | Stops discharge outside the cell's rating. It does not cool the cell: isolation does that. The trip class must not be above the cell's rated discharge maximum, so 72 to 77 °C pairs with a 75 °C cell and an 82 to 85 °C part protects nothing. Not a one-shot fuse: one fan-off steaming event would kill the pack, and thermal fuses age when held near their rating. Check two things on the datasheet: the trip temperature falls as current rises (at 3 A it can be several kelvin lower, so confirm it holds at the 55 °C normal-use target), and the reset temperature | MED |
| 6. Fat-fire cut | Stops the fan feeding a fire | Normally-closed thermostat or thermal fuse of about 130 to 150 °C in the fume inlet, in series with the fan supply | Choose the trip point with the thermal team: above the hottest normal inlet air, below sustained flame. [added by auditor] The 130 to 150 °C figure is not safe to adopt yet: the airflow report (K03, section 3.4) predicts exhaust temperatures in normal use of 85 to 106 °C on a medium gas flame and 117 to 153 °C on a high flame [LOW]. A thermostat inside that band would trip during ordinary cooking, and a tripped fan is the fan-off case of section 13.2. Measure the gas-hob maximum first and set the trip at least 25 K above it; flame gases are several hundred degrees, so a 170 to 190 °C part still acts within seconds. No appliance standard I know of requires this device (range hoods rely on metal grease filters and material flammability), so it is a hazard control to justify in the risk assessment, not a certification item | my proposal |
| 7. Fan | Survives a stalled rotor | Fan with built-in locked-rotor protection and auto-restart, with component recognition from a safety agency; rated to at least 70 °C, preferably 85 °C | The exhaust target of 70 °C is at the limit of ordinary fan ratings | MED |
| 8. Charge/run interlock | No fan while a cable is attached | Charger "power good" output gates the boost converter's enable pin; or the USB port is physically covered when the puck is mounted | Removes the cable-on-hob hazard and halves the EMC test modes | my proposal |
| 9. Microcontroller | Comfort only: temperature-based speed, run-on, LED, filter counter, early warnings (for example blink at 55 °C cell temperature) | Any small MCU | Because layers 2 to 8 exist, no software safety evaluation is needed. [added by auditor] That holds only while nothing in the safety case leans on firmware. Two features in the battery report (K08) would break it if they were counted as protection: the wake-on-heat "guardian" that starts the fan on a hot pan, and dock detection by a Hall switch read by the microcontroller. Keep both, but pass the fan-off tests and the finger test without them (sections 13.2 and 12.4) | MED |
| 10. Mechanics | Keep the cell cool in the first place | Cell pocket thermally separated from the hot collar (air gap, low-conductivity standoffs, reflective shield), with the cool make-up air routed past it; vent path from the pocket away from the hand | 3 to 7.5 L/s of room air carries 3.6 to 9.0 W per kelvin [my estimate: 1.2 kg/m³ x 1005 J/kg·K x flow]. [added by auditor] Two cautions. First, any make-up channel that passes the cell pocket is also the path the steam takes in reverse when the fan is off (section 13.2), so it puts 100 °C steam on the cell pocket unless a non-return feature closes it; routing the air past the cell and fitting the check ring are one decision, not two. Second, on a gas hob the make-up air is not room air: the airflow report (K03, section 3.4) estimates 60 to 145 °C at the module on medium to high flames [LOW], in which case it heats the cell instead of cooling it | my estimate |

Battery format: a wrapped single-cell pack with protection board, thermal cut-off, fuse and a keyed connector, in a pocket behind a door held by one or two standard screws (section 5.3). Not a bare cell in a spring holder.

No coin cell anywhere. Ship mode: the product must not be able to switch on in its box; wake on first USB connection.

### 12.2 Fault power and PCB spacings

- Cell current at the 8 W boost point [my estimate]: I = P / (efficiency x V) = 8 / (0.88 x 3.0) = 3.0 A at end of discharge, 2.5 A at 3.6 V.
- A 4 A fuse therefore passes 4 A x 3.7 V = 14.8 W continuously into a fault, 16.8 W at 4.2 V. That straddles the 15 W line that IEC 62368-1 uses for its lowest power-source class and is far under its 100 W line [MED]. Design as a "PS2-class" circuit: board and every plastic around the electronics UL 94 V-1 or better. Use V-0 throughout and the question never arises.
- [corrected by auditor] The line above understates the fault power, although its conclusion holds. A fuse does not open at its rating: it carries 100% indefinitely and, depending on the fuse standard and series, roughly 135 to 150% for minutes up to an hour and 200% for seconds up to two minutes [MED]. Sustained fault power downstream of the fuse is therefore about 20 to 25 W for a 4 A fuse and 25 to 32 W for a 5 A fuse (1.35 to 1.5 x rating x 3.7 to 4.2 V), with short excursions to 30 to 42 W at 200% [my estimate]. That is firmly in the 15 to 100 W class and can never be argued down to the under-15 W class. Upstream of the fuse the cell itself is a much larger source: a power cell with 18 to 30 mΩ of internal resistance can put 4.2² / (4 x R) = 150 to 245 W into a matched fault, above the 100 W line, and even through 45 mΩ of cell plus protection board the figure is about 100 W [my estimate]. So the cell pocket and the short run from cell to fuse are where the enclosure matters most: fuse and protection inside the pack wrap, no bare battery-positive conductor outside it, V-0 pocket.
- There is no shock-related creepage requirement at 5 to 12 V. For tracking and fault avoidance, IEC 60664-1 gives about 0.42 mm (pollution degree 2) and 1.05 mm (pollution degree 3, condensation) for working voltages up to 12.5 V [MED]. Design rule: **at least 0.5 mm everywhere, at least 1.0 mm (preferably 1.5 mm) between battery-positive and ground copper in any area that could see condensate, battery connector pads at least 2 mm apart, and conformal-coat the board** (acrylic or silicone, not a fluorinated coating). [added by auditor] "Everywhere" cannot be taken literally: the pad gaps inside a charger IC footprint or a USB-C receptacle are 0.2 to 0.35 mm and cannot be widened. Apply the 0.5 mm rule to routed copper between different power nets; inside fine-pitch footprints rely on the coating, on the short-circuit fault tests (section 13.3, test 8) and on the waiver in the next bullet. The failure to design against is metal migration under a standing DC bias in a wet film, so the nets that matter most are the ones that stay live when the product is off: battery-positive and anything upstream of the load switch.
- IEC 60335-1 waives functional-insulation spacings if the appliance stays safe with that insulation short-circuited [MED]. The fuse and the pack protection are what make that true.
- ESD: plan for 4 kV contact and 8 kV air discharge at the USB port, button and LED apertures [MED]; fit a TVS diode at the port. Use a mechanical or silicone-dome button rather than capacitive touch: wet, greasy fingers and immunity tests both defeat touch sensing.
- EMC hygiene: shielded inductor, tight switching loop, ferrite and capacitor on the fan leads, MCU on its internal oscillator at modest frequency, LED dimming frequency chosen away from the fan's commutation frequency.

### 12.3 Materials and flammability

| Part | Environment | Material | Flammability and thermal target | Other compliance | Conf. |
|---|---|---|---|---|---|
| Dome | 100 to 200 °C, thermal shock | Fully tempered soda-lime glass, ground edges at rim and hole | Non-combustible | Food contact; no food-side print; fragmentation of at least 40 particles in a 50 x 50 mm square for 4 mm glass (EN 12150-1 practice) | MED |
| Rim | Pan-edge temperature, possibly flame | Platinum-cured, post-baked silicone | UL 94 HB typical; V-0 grades exist | FDA 177.2600 and LFGB reports per colour | MED |
| Collar, basket, tray, grease mesh | Hot fat, flame | 304 stainless | Non-combustible. Two layers of about 30-mesh or finer act as a flame barrier (the miner's-lamp gauze principle; apertures well under 1 mm). [flagged by auditor: true for a clean, cool mesh and a brief flare; 30 mesh with 0.25 to 0.30 mm wire has 0.55 to 0.60 mm apertures. A mesh wet with grease is fuel, and a mesh heated by a sustained flame lets it through. Treat as LOW until test 15 of section 13.3 is run, and never call it a flame barrier in customer copy] | Food contact | MED |
| Hot structural plastic (bayonet, lower shell) | Up to about 150 °C, steam | Glass-filled PPS | Inherently UL 94 V-0 at thin walls; relative thermal index about 200 °C or more | Food-grade grade if inside the dome airspace; PPS is brittle, check drop and creep at the lock | MED |
| Upper shell, knob, battery door | Under 80 °C | PPS, or flame-retardant glass-filled PBT (V-0 at about 0.8 to 1.5 mm; thermal index about 130 to 140 °C) | V-0 at the moulded thickness | Not PA66 where steam or dishwasher reach it; not ABS (HB) | MED |
| Board | Under 85 °C | FR-4, UL 94 V-0, glass transition 150 °C or higher | Board maker's UL file number in the bill of materials | RoHS | MED |
| Wiring | Up to 150 °C near the collar | Silicone-insulated or cross-linked polyolefin, with a UL appliance-wiring style and VW-1 flame rating | Rated at least 30 K above the measured temperature | No PTFE / FEP | MED |
| Fan | Exhaust air | Glass-filled PBT housing and impeller, V-0 | Component recognition | PFAS-free bearing grease declaration | MED |
| Cartridge frame and media | Warm, oily air | Frame in a flame-retardant grade or thin stainless; synthetic media; carbon between scrims | Ask the media supplier for a UL 900-type flammability statement | No glass microfibre, no PTFE membrane, no antimicrobial treatment; carbon with a self-heating test statement | MED |

For certification every plastic is identified by manufacturer, grade and colour with its UL "yellow card" file number. A rating applies only at or above the tested thickness.

[added by auditor] V-0 and the no-PFAS rule collide in the PBT rows above. Many V-0 grades of PBT, and most V-0 grades of polycarbonate and PC/ABS, reach V-0 with a PTFE anti-drip additive (section 2.7). Write "UL 94 V-0 at the moulded thickness, non-PFAS grade, no PTFE anti-drip, with the resin maker's written statement" into the purchase specification for the upper shell, knob, battery door, fan housing and impeller. PPS needs no additive. This also applies to the fan: ask the fan maker which resin the housing and impeller are moulded in.

Prototype note: flame-retardant printing filaments exist (polycarbonate-FR and "V0" PETG grades claim UL 94 V-0 at about 1.5 mm [MED]). Use them for anything near the cell and the fume path so that prototype fire behaviour is representative; a printed part's rating does not carry over to certification.

### 12.4 Fan, guards and mechanics

- All openings at or under 6 mm with no straight path to the impeller; verify with a 12 mm rod (standard finger) and a 4 mm rod (in-house).
- The fan must not be able to run with the puck off the collar (a magnet-and-reed or mechanical presence switch in the fan supply, hardware not firmware). [added by auditor] This is one way to pass the finger test, not the only one, and not the cheapest. The standard requires that the test finger cannot reach the impeller with detachable parts removed and that guards are not detachable. A fixed grille on the puck's own inlet face (slots at or under 6 mm, impeller set back) meets that with no switch, no magnet and no extra wiring. It also removes a conflict with the battery report (K08), which detects docking with a Hall switch read by the microcontroller: if finger protection relied on that signal it would be a firmware safety function (section 2.3, software row). With a fixed grille the dock signal stays a comfort function. For the EU machinery route the guard distances of ISO 13857 are the reference: as I recall them, a slot of 4 to 6 mm needs the hazard at least 10 mm behind it for adults and 20 mm where children of 3 and over are expected; a slot at or under 4 mm needs 2 mm [MED, verify].
- The puck-to-collar lock carries the lid's weight when the user lifts by the knob. Three lugs of 8 x 3 mm give 72 mm² of shear area; at a hot PPS shear strength of about 30 MPa that is about 2,160 N, more than 20 times a 100 N pull test [my estimate]. Strength is not the issue. **Unintended release is**: the lock must tighten under load, need two deliberate actions to release (push and twist, or a latch), have a detent that can be felt and a mark that can be seen, and survive 10,000 cycles with oil on it.
- Alternative that removes the hazard instead of managing it: give the dome a fixed lifting feature (for example an insulated grip ring or bail fixed to the collar) so that the removable puck never carries the lid.
- Drop: the puck must keep the cell enclosed and undamaged after three drops from 0.9 m onto wood.
- Induction hobs radiate strong 20 to 100 kHz fields; filter the thermistor and button lines and test on an induction hob early.

### 12.5 Charging port

- USB-C receptacle with 5.1 kΩ pull-downs on both CC pins so that C-to-C chargers supply 5 V [HIGH].
- Input protection: a charger IC whose input tolerates 20 V or more, plus a TVS diode with a stand-off voltage above 20 V (a 5 V part would be destroyed by a 20 V source). Faulty or mis-negotiated USB-PD sources do appear.
- Position: either on the mating face of the puck, where it is physically inaccessible while the puck is on the lid, or on the side under a silicone plug with the hardware interlock of section 12.1 layer 8. The first is the cleaner product and needs no trust in electronics; the second keeps the port out of the warm exhaust path. Either satisfies a lab. [added by auditor] One failure mode to design out if the port goes on the mating face: that face looks into the warm, humid, slightly oily air inside the module, and a receptacle that collects condensate or grease film will corrode or short across its 0.5 mm contact pitch the next time 5 V is applied. Put the port outside the sealing ring of the air path (in a dry pocket of the mating face), use a sealed receptacle with an O-ring as the battery report (K08, section 5.6) already proposes, and keep the port facing downward so that it drains.
- No wall adapter in the box. A short USB-C cable only, with supplier RoHS, phthalate and chlorinated-paraffin statements.
- Idle draw at the port under 100 mW (section 2.5.4).

### 12.6 Markings and instructions

**Rating marks on the puck** (laser-etched or moulded, on the underside or inside the battery door, symbols rather than words):

- brand, model, serial or lot and date code;
- "5 V DC, 1 A" with the direct-current symbol; "Li-ion 3.6 V, 3000 mAh, 10.8 Wh, pack type PH-B1";
- Class III symbol; do-not-immerse and read-the-manual symbols; hot-surface symbol near the collar;
- manufacturer name and address (plus EU responsible person and importer details on EU/UK versions); country of origin;
- marks as earned and where sold: NRTL mark, CE, crossed-out wheeled bin, French sorting logo; the FCC and Canadian statements can go in the manual.

**Pack label:** chemistry, voltage, capacity in mAh and Wh, model, maker, date code, polarity, do-not-burn / do-not-crush / do-not-bin pictograms, crossed-out bin, and the CE mark for the EU.

**Dome:** etched maximum temperature and "not for oven, broiler or microwave" pictograms; no ink on the food side.

**Retail box:** UN3481 lithium mark; food-contact symbol; contents and compatible pan sizes; bilingual for Canada; California chemical-disclosure link; no claim that is not in the substantiation file.

**Instructions must contain** (drawn from the hood, battery-appliance and cookware conventions):

1. Intended use and limits: pan sizes, hob types validated, attended use, not for deep-frying, flambé, oven, broiler, grill or microwave.
2. Pan fire: turn off the heat, leave the lid on, do not use water; the fan stops by itself.
3. Hot surfaces and steam: lift by the grip, tilt the lid away from you; when frying in oil do not let condensate run off the lid into the hot oil.
4. Gas hobs: flame must not extend beyond the base of the pan; the product does not remove carbon monoxide or other combustion gases; keep normal ventilation.
5. Battery: charge only off the hob, between 0 and 45 °C, from a certified 5 V USB supply; replace only with pack type PH-B1 and how to do it; do not use a swollen or damaged pack; disposal and recycling.
6. Cleaning: which parts go in the dishwasher; the power puck is never immersed or rinsed; filter replacement interval; "there is a fire risk if cleaning is not carried out in accordance with the instructions".
7. Glass care: do not use if chipped or cracked; no thermal shock; do not put a hot dome on a cold wet surface.
8. Children and persons needing supervision (standard appliance sentence); not a toy.
9. Regulatory statements (FCC, Canada), warranty, manufacturer and EU contact details, disposal symbols explained.

### 12.7 The compliance folder (start it now; it becomes the EU technical file)

1. Product description, drawings, schematics, board layout, firmware version list.
2. Bill of materials with a critical-components list: part, maker, part number, rating, safety-agency file number.
3. Risk assessment (section 1.2, kept current).
4. Cell and pack: datasheet, UN 38.3 test summary, IEC 62133-2 certificate, UL 1642 file, safety data sheet.
5. Material declarations per part: UL 94 card, food-contact declarations and reports, RoHS, REACH, PFAS-free, Prop 65.
6. Test records: every run of the section 13.3 plan with date, unit serial, photos and logged data.
7. EMC, safety and battery-charger reports; declarations of conformity.
8. Claims substantiation file: protocol, raw data, analysis for every published number.
9. Label and manual artwork with revision history.
10. Production records: lot numbers of cells, incoming inspection, end-of-line test results per serial.
11. Incident and complaint log; reporting decisions.

### 12.8 Do not add

| Feature | What it would trigger |
|---|---|
| Bluetooth / Wi-Fi / app | FCC certification or modular approval; EU radio and cybersecurity rules; UK connectable-product security law; privacy obligations |
| Ionizer, plasma, UV, photocatalyst | Ozone testing, full CARB certification, loss of the "mechanical only" route |
| Antimicrobial filter or coating with a claim | EPA pesticide-device rules |
| Coin cell (clock, remote) | Reese's Law: locked compartment, warnings, certificate |
| Bundled wall adapter | Adapter efficiency and mains-safety certification in every market |
| Wireless charging | Additional FCC rules; more heat next to the cell |
| PTFE / ePTFE / FKM / PFPE anywhere | State PFAS cookware bans |
| Polycarbonate or polysulfone on the food side | EU bisphenol-A ban |
| Glass-fibre filter media | Fibre-shedding questions above food; Prop 65 conversation |
| Lead- or cadmium-bearing glass print | Prop 65, EU and Canadian limits |
| Recycled plastic in food-zone parts | EU authorisation requirement |
| Magnets retained only by glue | Ingestion hazard if they come loose |

---

## 13. Verdict on the V2 provisional architecture

### 13.1 Element by element

| Architecture element | Verdict | Reason and required change |
|---|---|---|
| Sealed clear dome, one central hole, silicone stepped rim | **Support** | Matches public-domain prior art (free to use). Glass, silicone and steel are the easiest food-contact set. Tempered soda-lime rather than borosilicate for break behaviour; heat-soak and fragmentation checks; no food-side print |
| Low through-flow (3 / 5 / 7.5 L/s) | **Support** | Keeps the product far from room-air-cleaner definitions and energy rules; low power keeps everything in the smallest regulatory classes |
| Air-wash make-up path through an annulus in the glass hole | **Support with a correction** | In normal operation it is also the best battery coolant available: route it past the cell pocket. With the fan off it becomes the steam exit (section 13.2); that reverse-flow case needs a defined, tested behaviour. [added by auditor] These two sentences pull against each other: a make-up channel past the cell is a steam channel past the cell when the fan stops, and on gas the make-up air may be hot (two cautions in section 12.1, layer 10). Decide the routing only together with the non-return feature and after the gas-hob survey |
| Stainless basket with solid tray, grease mesh, pleated cartridge, fan on the clean side | **Support with a correction** | Solid tray is also the food-safety barrier under the cartridge. Make the washable mesh a deliberate flame barrier (two fine layers). Cartridge media: synthetic, no glass fibre, no PTFE, no antimicrobial; frame flame-retardant or metal |
| 75 to 85 mm centrifugal fan, 2 to 8 W | **Support** | Choose a fan with safety-agency recognition, locked-rotor protection and an 85 °C rating; slots at or under 6 mm |
| One Li-ion cell in the knob, USB-C, boost | **Correct** | (a) Removable connectorised pack behind a screwed door (EU 2027; US loose-cell concern). (b) Cell rated to 75 °C or LFP. (c) The knob is the coolest place only while the fan runs; with the fan off it sits on the axis of the rising plume. (d) No fan while charging |
| MCU with NTC auto-speed, run-on, over-temperature cut-outs, filter counter | **Correct** | Keep all of it, but as comfort and early warning. The cut-outs that the safety case relies on must be hardware (section 12.1). Define the logic explicitly: hot exhaust means more flow; [corrected by auditor; the original read "hot cell means warn, then stop and latch"] a warm cell on a hot pan means keep the fan running or start it, and tell the user to take the lid off the heat, because in this product the fan is the cell's cooling and stopping it creates the fan-off case of section 13.2 (the thermal report K09 makes the same point: "a simple over-temperature cut-out is backwards"). Discharge stops only at the cell's rated maximum, and that stop is the hardware cut-off, not firmware. Latch off only if the cell keeps warming with the fan running and a cool inlet, which points to a fault inside the pack. Fire-level inlet temperature means a hardware fan stop. The wake-on-heat "guardian" in K08 and K09 fits this logic but is firmware: the fan-off tests of section 13.3 must pass with it disabled, otherwise it becomes a safety function that needs the software evaluation |
| Puck twists off; dome parts dishwasher-safe; puck wipe-clean | **Support with a correction** | The split is right for hygiene and for the EU battery rule's logic. The twist-off joint is also the lifting handle: design out unintended release, or give the dome its own grip. The puck must fail safe if someone does put it in a dishwasher |
| 360-degree exhaust slot | **Neutral** | Check that warm exhaust does not wash the knob at Low speed (slot velocity about 2.2 m/s at 3 L/s through a 110 mm x 4 mm slot [my estimate]) and does not blow at the hand that reaches for the knob. A rear-biased exhaust is easier on both counts |
| Targets: 45 dBA at 1 m, cartridge $8 to $10 for 30 to 40 cooks | **Support** | Both are claims: substantiate with the protocols of section 8 before publishing |

### 13.2 The fan-off case that the architecture must answer [my estimate]

Situation: pan boiling or steaming hard, fan not running (flat battery, fault, or switched off). The dome has no vent other than the air-wash annulus, so the steam leaves backwards through it, at the base of the puck.

[added by auditor] Two qualifications, neither of which changes the conclusion. (a) There is a second path in parallel, up through the cartridge, the stationary fan and the exhaust slot, which is the path the battery and thermal reports (K08, K09) assumed. Because the air-wash path needs only about 0.1 to 2.4 Pa for the whole steam flow and the cartridge path needs several to tens of pascals at the same flow, nearly all the steam (roughly nine-tenths or more) takes the air-wash path, as the airflow report (K03, section 3.3) also concludes; the small share that does go through the cartridge wets the carbon and the fan. (b) The 990 mm² used below is smaller than the air-wash sections in K03 (about 13 cm² at the slot entry, 21 cm² in the annulus as drawn, 31 cm² optimised). With those areas the exit velocity is 0.1 to 1.3 m/s and the pressure needed is under 1.4 Pa, so the statement that the air-wash path always opens before the lid lifts holds with more margin.

| Quantity | Formula | Value |
|---|---|---|
| Steam generated | from burner power reaching the water | 0.2 to 1.0 g/s (0.45 to 2.3 kW of evaporation) |
| Volume flow at 100 °C | m / 0.598 kg/m³ | 0.33 to 1.67 L/s |
| Annulus area | pi x 105 mm x 3 mm gap | 990 mm² |
| Exit velocity | Q / A | 0.34 to 1.69 m/s |
| Pressure needed | 0.5 x rho x (v / 0.6)² | 0.1 to 2.4 Pa |
| Pressure that would lift a 1.0 kg lid of 300 mm diameter instead | m x g / A | 139 Pa, so the annulus always wins |
| Latent heat carried | m x 2257 J/g | 450 to 2,260 W |
| Puck base (about 300 J/K) from 25 to 90 °C | C x 65 K / condensing power | 195 s at 100 W; 65 s at 300 W; 39 s at 500 W |
| Knob and cell thermal mass | 47 g x 0.95 + 40 g x 1.5 J/g·K | about 105 J/K |
| Conduction into the knob through a PPS neck (40 mm diameter, 2 mm wall, 20 mm long, 0.35 W/m·K) | R = L / (k x A) = 227 K/W | 0.4 W at 90 K: harmless |
| Convection if a 90 °C plume engulfs the knob (123 cm², 20 to 50 W/m²·K) | h x A x (90 - T_cell) | 16 to 40 W at the start (cell at 25 °C), falling as the cell warms |
| Time constant of the knob in that plume | C / (h x A) | 171 to 427 s |
| Time for the cell to go from 25 to 80 °C | time constant x ln(65 / 10) | **about 5 to 13 minutes** (plume fully engulfing an unshielded knob; the cell's own internal lag is ignored) [corrected by auditor: the original called this an upper bound; it is not, see the next rows] |
| [added by auditor] Same case with steam condensing on the knob instead of dry convection | Condensation transfers heat 10 to 100 times faster than the 20 to 50 W/m²·K assumed above, so the shell reaches plume temperature in about a minute (the same result as the puck-base row). The cell then lags the shell: time constant = cell 45 J/K x cell-to-shell resistance 5 to 15 K/W (0.5 to 1.5 mm air gap round the can; K08 uses 15 K/W) | time constant 4 to 11 minutes; cell reaches 60 °C in 2.5 to 9 minutes, 75 °C in 4 to 17 minutes and 80 °C in 5 to 21 minutes for a shell at 90 to 100 °C [auditor's estimate] |
| [added by auditor] Cell temperature after 60 minutes | 60 minutes is 5 to 16 time constants | Within a few kelvin of the air or steam around the knob: 90 to 100 °C in a steam plume. Insulation and thermal mass change the minutes, not the end point |

Reading: conduction is not the threat. Steam and the hot plume washing over the knob are. Unshielded, a full cell could pass 80 °C within roughly 5 to 13 minutes of fan-off steaming. This is the test a lab will run with the rotor locked, and the design does not yet have an answer for it.

[added by auditor] The two estimates agree on the order of magnitude (5 to 20 minutes to reach 80 °C), but the second one shows what kind of problem this is. A 60-minute test is a steady-state test: the cell ends at the temperature of whatever gas surrounds the knob. The only fixes that work are the ones that change where the steam goes (options 3 and 5 below, and the deflecting part of option 1). Reflective liners, air gaps and extra thermal mass (the rest of option 1) buy minutes and should not be counted as the answer. It is also a scald hazard for the hand before it is a battery hazard (section 1.2, hazard 14).

Options, in the order I would try them:

1. **Shield and deflect.** Shape the base gap so that reverse flow leaves radially and low, add an overhanging skirt, and put an air gap plus a reflective liner around the cell pocket. Cheapest; may not be enough on its own.
2. **Make "fan off while hot" a fault rather than a state.** Firmware keeps a minimum speed whenever the inlet thermistor reads hot, so the only fan-off cases are a flat battery (low state of charge, far less hazardous) or a failure. This reduces exposure; it does not replace passing the abnormal test.
3. **A passive check ring** in the make-up path that closes on reverse flow, with a small defined steam vent placed away from the knob and the user. The dome then behaves like an ordinary vented lid when unpowered.
4. **Chemistry.** LFP cell if the temperature cannot be held under 80 °C. [corrected by auditor] LFP is a severity control, not a compliance fix: its failure is far less energetic, but LFP cells are normally rated to about 60 °C as well (the thermal report K09 lists "similar operating window"), so a cell that sits above its rating still fails the normal-use reading whatever its chemistry. Choose LFP in addition to fixing the steam path, not instead of it, and check the candidate's datasheet limit first.
5. **Relocate the cell** out of the plume axis (thermal and industrial-design teams to weigh).

[added by auditor] Note on option 3. If the check ring closes the air-wash path, the dome needs another exit for 0.3 to 1.7 L/s of steam, or the lid lifts and rattles at about 140 Pa like any unvented lid. That is harmless, but the position of the vent then decides where the steam goes: a small outlet near the rim on the side away from the user, never under the knob. The check ring is also a part that has to keep working with grease on it, and the airflow report (K03, section 3.3) advises against fitting one in the first prototype for that reason. Build the first prototype so that it can be tested both with and without it.

Proposed acceptance criteria [corrected by auditor; the original read "at or under 80 °C after 60 minutes of fan-off rolling boil and after 20 minutes of fan-off searing; never above 100 °C"]:

- cell at or under 55 °C in every normal mode, at 25 °C room temperature. Aim for 50 °C so that a 35 °C summer kitchen still leaves margin, since cell temperature rises with room temperature almost one for one;
- with the fan off (60 minutes of rolling boil; 20 minutes of searing), firmware "guardian" disabled: **cell at or under 60 °C**, the limit common to every candidate cell; aim for 55 °C to leave 5 K for measurement error. Fallback, only with a power cell rated to 75 °C and only if the lab or the cell maker agrees that the discharge rating governs an idle cell: 70 °C. The fallback matches the materials report (K09: 70 °C) and is 5 K tighter than the battery report (K08: 75 °C);
- the hardware cut-off opens before the cell reaches 80 °C;
- 100 °C is not a criterion of any kind. Run every fan-off test with a dummy cell first (K08's rule) and move to a live cell only once the dummy stays under the limit;
- air temperature 10 mm from the grip recorded in the fan-off case: steam must not leave at the grip. Grip surface at or under 60 °C; a warning label is not an acceptable substitute if the lid cannot be lifted safely.

Why the limit is the datasheet figure and not a higher one: whether a lab treats "fan off on a boiling pan" as normal use or as an abnormal condition is its judgement [LOW]. Under the abnormal reading, 80 °C with no venting would pass. Under the normal-use reading, the cell maker's limits apply, and those are 60 °C (storage and discharge) for most cells and 75 °C (discharge only; the storage line of the same datasheets is still about 60 °C [MED]) for the power cells suggested in section 12.1. A lid that is used with a flat battery every week is hard to argue as abnormal, so plan for the stricter reading and ask the lab at the preliminary design review.

### 13.3 Pre-compliance test plan the founder can run on the prototype

Equipment: 4- to 8-channel thermocouple logger with fine-gauge type K wires, USB power meter, USB-PD trigger board (9 / 12 / 20 V), sound meter, 12 mm and 4 mm rods, luggage scale or weights for 100 N, a hand-held spectrum analyser with near-field probes (optional).

| # | Test | Method | Proposed pass criterion |
|---|---|---|---|
| 1 | Normal thermal map | 12-inch cast iron at about 260 °C, sear 10 min, hold 20 min; gas, electric and induction; Low / Normal / Boost; thermocouples on cell, board, fan motor, inlet air, exhaust air, grip, collar, glass near collar | Cell at or under 55 °C; grip at or under 55 to 60 °C; exhaust at or under 70 °C; board at or under 85 °C; every plastic at least 20 K under its continuous rating |
| 2 | Long simmer | 2 L water at a rolling boil, 60 min, Low | Same |
| 3 | Fan-off steaming | As test 2 with the fan disabled and the firmware wake-on-heat disabled. Dummy cell first: an 18 x 65 mm aluminium slug with a thermocouple has almost the same heat capacity as the cell (about 40 J/K against 45 J/K [auditor's estimate]); never a discharged or dead Li-ion cell. Full live cell only after the dummy passes [corrected by auditor] | Cell position at or under 60 °C at 60 min (fallback 70 °C, section 13.2) [corrected by auditor; the original read 80 °C]; no water on the board; steam does not leave at the grip; record grip and near-grip air temperature |
| 4 | Fan-off sear | As test 1 with the fan disabled, 20 min; repeat on a gas hob at high flame, where the surroundings of the knob are hottest; dummy cell first | Cell position at or under 60 °C (fallback 70 °C) [corrected by auditor; the original read 80 °C]; no deformation |
| 5 | Blocked filter | 90% of the cartridge face taped, Boost, 30 min | No part over rating |
| 6 | Locked rotor | Impeller blocked for 1 h | Current limits; no part over rating |
| 7 | Charging faults | 9, 12 and 20 V applied to the port; charge attempted with the cell at 50 °C and at -5 °C | Survives 20 V; no charge outside 0 to 45 °C |
| 8 | Output shorts | Fan terminals, boost output and LED rail shorted in turn | Fuse or pack protection acts; no smoke |
| 9 | Spill | 200 mL of water poured over the running puck; starchy boil-over | No hazard; ideally still works |
| 10 | Dishwasher misuse | One cycle with a sacrificial puck at about 30% charge; then 24 h of observation outdoors in a metal container. [added by auditor] 30% protects the tester but is not the worst case: users will do this with a full cell. Once the 30% run is clean, repeat once at full charge, or leave that run to the lab | No heating, no venting; loss of function acceptable |
| 11 | Drop | Puck alone, three drops from 0.9 m onto wood | Cell enclosed and undented; door closed |
| 12 | Lock | 100 N pull for 60 s with the collar at about 150 °C; 10,000 cycles with cooking oil on the lugs; try to unlock while lifting | No release; detent still positive |
| 13 | Finger access | 12 mm and 4 mm rods into every opening while running; puck off the collar | No contact, with the puck on the collar and off it. [corrected by auditor; the original also required "fan does not run off the collar", which is one design option and not the criterion, section 12.4] |
| 14 | Gas flame | Maximum burner under a pan smaller than the flame spread, 10 min | Rim does not ignite or drip; record rim temperature |
| 15 | Flare-up | Only at a lab, or outdoors with an extinguisher and a metal cover at hand: a small measured quantity of oil ignited in the pan under the dome, fan on Boost | Hardware cut stops the fan; flame does not pass the mesh; nothing keeps burning once the pan is covered |
| 16 | Glass | Sacrificial dome: 180 °C into 20 °C water; centre-punch and count fragments in 50 x 50 mm | Survives the shock; at least 40 fragments for 4 mm glass [MED] |
| 17 | EMC pre-scan | Near-field probe around the boost stage, fan leads and USB cable, charging and running | No dominant peaks; confirm at a lab pre-scan |
| 18 | Charger power | USB power meter: energy for a full charge; idle draw when full | Idle under 100 mW |
| 19 | Noise | Section 8.4 | At or under 45 dBA at 1 m, Normal |

Log every run in the compliance folder. These records are also what an NRTL engineer and an insurer want to see first.

### 13.4 Cross-checks against the other workstream reports (as read on 23 November 2026)

The battery (K08), materials (K09) and cost (K12) reports were written in parallel. They agree with this report on the main points (tier-1 18650, 4.10 V float, hardware charger window, thermal cut-off at the cell, glass + 304 + platinum silicone, no fluoropolymers on food-side parts, US-only first launch). Seven points need reconciling and one is confirmed. Rows 9 to 12 were added by the auditor after reading K03, K08 and K09 as they stood later the same day:

| # | Where | What it says | Compliance view | Action |
|---|---|---|---|---|
| 1 | K08 sections 4.5 and 5.14 | Fit an ePTFE vent membrane on the sealed electronics bay | ePTFE is a PFAS under the state cookware laws (section 2.7); whether an internal vent counts is unsettled [LOW] | Use a non-fluorinated vent (sintered-polyethylene plug or polyolefin membrane [LOW that a suitable catalogue part exists]) or a drained labyrinth; otherwise get a legal view before specifying ePTFE |
| 2 | K08 section 5.10 | Charger chip's hardware window is about 0 to 50 °C; firmware tightens it to 45 °C through the charge-enable pin | The 45 °C limit would then rest on firmware, which is what section 12.1 is trying to avoid | Trim the thermistor network so the hardware hot threshold itself sits at or under 45 °C, or choose a cell whose datasheet allows charging to 50 °C. [added by auditor] A plain resistor trim does not work on this charger family. Its thermistor pin uses a fixed current and fixed trip voltages (75 µA, 0.3 V hot, 2.1 V cold as quoted in K08 [MED]), which means trips at 4.0 kΩ and 28 kΩ. Pulling the hot trip down to 45 °C with a parallel resistor (about 23 kΩ on a 10 kΩ B3435 part) caps the combined resistance below 28 kΩ and removes the cold trip altogether. Two clean routes: (a) keep the charger and fit a 10 kΩ thermistor with a higher B value: B of about 4250 K gives roughly 5 °C and 45.5 °C, B 3950 K gives 3.5 °C and 47 °C [auditor's estimate from the beta equation]; (b) use a charger whose thermistor input is a ratio of a bias voltage, where two resistors set both thresholds exactly. The power cells in section 12.1 are rated for charging to 50 °C as far as I recall [MED], which would make the existing 0 to 50 °C window compliant as it stands; check the chosen cell's datasheet |
| 3 | K08 section 3.2 | Thermal model assumes a PA66-GF neck | PA66 hydrolyses in steam and is a known food-contact problem material in black kitchenware (section 2.6) | PPS for the neck; re-run the model with the PPS conductivity (similar) |
| 4 | K08 section 3.3 | Fan-off prediction: cell 55 to 79 °C after 40 minutes, with steam leaving through the filter, fan and exhaust slot | Section 13.2 here reaches the same conclusion by a different route (steam reversing through the air-wash annulus; 80 °C in 5 to 13 minutes as an upper bound for an unshielded knob in a 90 °C plume). The two estimates bracket the answer. [corrected by auditor] The "upper bound" label is withdrawn (section 13.2). The two reports differ less than they appear to: K08's own steam case (85 °C air at the knob) gives 79 °C at 40 minutes, and both models put the cell within a few kelvin of the air around the knob once 30 to 60 minutes have passed. The open question is that air temperature, which only the dummy-cell test answers | Both reports say the same thing: measure with a dummy cell and thermocouples before a live cell goes on a stove. Use the stricter figure for design |
| 5 | K12 section 3.8.2 and section 11, item 10 | Install a bare certified cell behind a tool-free door with protection on the main board, to avoid a pack-level UN 38.3 test | A loose, reversible, user-swappable bare 18650 is the arrangement CPSC warns consumers about, and it invites unprotected or counterfeit replacement cells. The saving is small: pack-level UN 38.3 plus IEC 62133-2 is roughly $2k to $6k once at an Asian lab [LOW], under $2 per unit at 3,000 units, and zero with a stock certified pack | Keep the keyed, protected pack behind a screw-fastened door (sections 3.2, 5.3, 12.1) |
| 6 | K12 section 7.2 | FCC Part 15B testing is "legally required" for any product with a microcontroller | The appliance exemption in 47 CFR 15.103(d) probably applies (section 2.4) | No change to the budget: test and declare anyway, for Amazon, Canada and the EU |
| 7 | K12 section 7.1 | Compliance testing, IP and insurance total $7,000 / $16,500 / $38,000 (lean / nominal / high) | This report's stage (iii) is $36,600 to $98,500. The gap is three choices: an NRTL listing with upkeep instead of a one-off report, third-party performance and noise tests, and a non-provisional patent with a freedom-to-operate letter | If the campaign plans on those three, add roughly $20k to $50k to the K12 one-time budget (about $7 to $17 per unit at 3,000 units) [my estimate on LOW inputs] |
| 8 | K09 section 3 (dome) | Fired, lead-free ceramic logo on the outer surface of the tempered glass | Consistent with this report. Ceramic frit is the classic source of lead and cadmium findings on glassware (sections 2.5.2, 4), so the purchase specification should say both | Specify lead- and cadmium-free frit, outside face only, away from the rim; ask the glass factory for a test report |
| 9 [added by auditor] | K08 section 3.4; K09 section 17.4 (test T6); this report section 13.2 | Three different fan-off limits for the cell: 75 °C (K08), 70 °C (K09) and, before the audit, 80 °C here | One number is needed for the design review | 60 °C design target; 70 °C fallback with a 75 °C-rated cell and the lab's agreement; cut-off open before 80 °C (section 13.2 as corrected) |
| 10 [added by auditor] | K08 sections 6.2 and 6.6 (dock detection) | A Hall switch read by the microcontroller detects that the puck is docked | If "no fan off the collar" is the finger-protection measure, this makes it a firmware safety function | Fixed inlet grille on the puck (section 12.4); the dock signal stays a comfort function |
| 11 [added by auditor] | K03 section 3.4 | On gas the air at the module is estimated at 60 to 145 °C and the exhaust at 85 to 153 °C in normal use [LOW] | If right, three items in this report fail on gas: the cell target of 55 °C in normal use, the make-up air as "battery coolant" (section 12.1, layer 10), and a 130 to 150 °C fat-fire thermostat (layer 6). K09 is more optimistic (cell 40 to 45 °C on gas with the fan on) | The first gas-hob thermocouple survey (K03's "first experiment") decides whether V2 is sold for gas at all. "Electric and induction only" is the fallback and has a precedent in a cordless hood that forbids gas (report R02). Do not print "works on gas" before that test |
| 12 [added by auditor] | K09 sections 4.2 and 9.1; K12 materials list | Flame-retardant PBT (UL 94 V-0) for shells, knob and fan parts | Many V-0 PBT grades contain PTFE anti-drip, a PFAS (section 2.7) | Specify non-PFAS V-0 grades in writing |

---

## 14. Prioritised compliance checklist with rough costs

| Priority | When | Action | Rough cost |
|---|---|---|---|
| P0 | This month, with the V2 design | Adopt section 12 as design requirements: removable certified pack, hardware protection chain, V-0 plastics, no-PFAS / no-PC rule, symbols-only markings, charge/run interlock, flame-barrier mesh, fat-fire cut, lock that cannot release under load | $0 (design time) |
| P0 | This month | Answer the fan-off steaming case (section 13.2) on paper and in the first prototype | $0 |
| P0 [added by auditor] | Before any live cell goes on a stove | Gas-hob thermocouple survey of the module inlet, knob surroundings and exhaust (section 17, D1), and the fan-off boil with a dummy cell (D2). These two measurements decide the gas rating, the cell location, the thermostat trip point and the cell temperature limit that goes to the lab | about $40 to $250 of thermocouples and a logger, one evening each |
| P0 | This month | Read the independent claims of US 12,185,869 B2 and chart them against V2 | $0 |
| P0 | This month | Trademark knockout search for PANHALO / HALO in classes 11 and 21 | $0 |
| P1 | Before any V2 image or unit is seen outside NDA; no later than early March 2027 | File the US provisional (V2 features, plus anything from V1 worth keeping) | $65 to $4,000 |
| P1 | Same time | File the trademark; form the company; assign IP; check the university's position in writing | $500 to $1,100 |
| P1 | Prototype build | Buy only documented cells or packs; start the compliance folder; run test plan 13.3 on each revision | $150 to $400 for instruments |
| P1 | During the pilot | Email CARB for an applicability determination; ask two or three NRTLs for a quotation and a preliminary design review | $0, then $1.5k to $4k |
| P2 | Before the pilot hand-out | Pilot agreement, safety sheet, serials, incident log, small liability policy | $600 to $3,100 |
| P2 | Before the first sale | Food-contact declarations and tests; AB 1200 page; DOE charger test and certification; FCC Class B test and declaration; manual and markings; terms, warranty, privacy; $1M insurance; UN3481 mark on the box | $5k to $17k |
| P2 | Before the V2 look is public | Design patent applications (lid, puck, cartridge) | $700 to $3,000 |
| P3 | Four months before volume shipment | NRTL listing project (US + Canada) with first-year upkeep; EMC retest; pack-level battery tests if the pack is custom; transit test. Order the CB report in the same project if the EU or UK is planned (cost under P4) | $17k to $49k |
| P3 | Before the campaign page goes live | Third-party performance and noise data; claims file complete; campaign copy checked against section 8 and Kickstarter rules | $5k to $15k |
| P3 | Month 10 to 12 after the provisional | Non-provisional and foreign filing decisions; freedom-to-operate letter if the claim chart calls for one | $10k to $20k |
| P4 | Before opening any EU country | Responsible person; CE file (machinery, EMC, RoHS); Battery Regulation labels and declaration; food-contact reports to EU and German practice; producer registrations for that country; translations | $12k to $34k |
| P4 | Before Amazon | Listing or test report in hand; trademark for Brand Registry; insurance certificate naming Amazon; lithium documents uploaded | included above |

---

## 15. What to buy and build now, and what changes for production

### 15.1 Prototype (hand-built, Amazon / DigiKey / McMaster)

Part numbers are quoted from memory; confirm each on the vendor page before ordering.

| Item | Role | Spec (from memory) | Rough price | Conf. |
|---|---|---|---|---|
| Protected single-cell 18650 pack with JST connector (hobby-electronics suppliers sell 2,200 to 2,600 mAh versions, for example Adafruit product 1781) | Prototype battery with its own protection board and keyed plug. [added by auditor] Good for runs up to about 5 W only: its small JST connector is rated 2 A per contact and protection boards of this kind trip at about 2.5 to 3.75 A (K08), while the 8 W boost point draws 2.5 to 3.0 A. For boost testing use the bare-cell route in the next row with a 3 A or larger connector | 3.7 V, 2,200 mAh, about 8 Wh | about $10 | MED |
| Samsung INR18650-30Q or -25R from a specialist US cell distributor, with a Keystone 1042-type holder | Bench alternative with a known datasheet and a higher temperature rating | 3.0 Ah / 2.5 Ah, discharge rated to about 75 °C | $5 to $8 plus $3 to $5 | MED |
| Charger with thermistor input and power-path (Texas Instruments BQ24074 / BQ24075 class; breakout boards exist) | Hardware charge control, 0 to 45 °C window, safety timer, high-voltage-tolerant input | 1.5 A max, 28 V input rating | $2 to $3 for the IC; $10 to $15 on a breakout | MED |
| Resettable thermal cut-off for Li-ion cells (Bourns AC-series "mini-breaker" class) [corrected by auditor: resettable only, 72 to 77 °C class, see section 12.1 layer 5] | Cell over-temperature layer | 72 to 77 °C trip class; check that it holds 3 A at 60 °C | $1 to $2 | LOW |
| Normally-closed bimetal thermostat (KSD9700 type), 130 to 150 °C [flagged by auditor: buy a spread of trip points up to 190 °C and choose after the gas-hob survey, section 12.1 layer 6] | Fat-fire fan cut | 5 A, 250 V class, far above need | $1 to $2 | LOW |
| Fast fuse 5 A, 32 V [corrected by auditor; the original read 4 A] (Littelfuse 0467 series class, or an in-line blade fuse on the prototype) | Fault-energy limit | UL recognised; check that the interrupting rating covers the cell's short-circuit current (about 40 A through 0.11 Ω of pack, wiring and fuse; over 100 A for a bare power cell) | under $1 | LOW |
| USB-C power-only receptacle (GCT USB4125 class) with 5.1 kΩ CC resistors | Charge port | 6 contacts | about $1 | LOW |
| Silicone-insulated hook-up wire, 22 to 26 AWG | Internal wiring without PTFE | 200 °C | about $10 per assortment | MED |
| Silicone or acrylic conformal coating (MG Chemicals 422 / 419 class) | Board protection against condensate | Recognised coating grades exist | $15 to $25 | MED |
| Flame-retardant printing filament (polycarbonate-FR, or a V0-rated PETG) | Puck shells near the cell and fume path | UL 94 V-0 claimed at about 1.5 mm | $40 to $55 per kg | MED |
| 304 stainless woven mesh, about 30 to 40 mesh, and 0.5 to 0.8 mm 304 sheet | Flame-barrier grease mesh, tray, basket | Food-contact stainless | $15 to $40 | MED |
| Food-grade platinum-cured silicone sheet or cord (McMaster "FDA compliant" grades) | Rim and gaskets for the prototype | 200 °C or more continuous | $15 to $40 | MED |
| 4-channel type K thermocouple data logger and fine-gauge thermocouples | Test plan 13.3 | 1 s logging | $60 to $250 | LOW |
| USB power meter and a USB-PD trigger board | Charger energy, idle draw, over-voltage test | 5 to 20 V | $15 to $30 | MED |
| Sound level meter (Class 2) | Noise claim | A-weighting, slow | $30 to $150 | LOW |
| Hand-held spectrum analyser with near-field probes (tinySA Ultra class) | EMC pre-scan | to several GHz | $130 to $170 | MED |
| Two particle monitors of the same model | Claims protocol 8.2 | PM2.5 | $100 to $300 | LOW |
| UN3481 "contained in equipment" mark labels | Shipping | 100 x 100 mm class | $15 to $30 per roll | MED |

### 15.2 Production

| Decision | Recommendation |
|---|---|
| Battery | Stock certified single-cell pack if one fits; otherwise a custom pack from a pack house that delivers UN 38.3, IEC 62133-2 and (for the EU) the Battery Regulation label and declaration. Tier-1 cell inside, protection board, thermal cut-off and fuse inside the wrap, keyed connector |
| Safety standard route | Quote "UL 507 with battery requirements, cETLus or equivalent, plus CB report to IEC 60335-1 with -2-31" from three labs; let the chosen lab confirm the standard at the preliminary design review |
| Plastics | Food-grade glass-filled PPS for hot and food-zone parts; V-0 PBT or PPS for the upper shell; every grade with a UL card |
| Glass | Fully tempered soda-lime, ground edges, heat-soaked lots, no food-side print |
| Silicone | Platinum-cured, post-baked, FDA + LFGB reports per colour |
| Cartridge | Synthetic pleated media with scrimmed coconut carbon, flame-retardant or metal frame, supplier flammability and self-heating statements; shape protected by a design patent |
| Electronics | Charger and protection in hardware; MCU comfort-only; coated board; no radio |
| Charging accessory | Cable only |
| Markets | US and Canada first; UK as the cheap third; EU country by country |
| Claims | Publish only what is in the substantiation file, with the method |

---

## 16. Calendar of dates that matter (as recalled; verify)

| Date | Event | Conf. |
|---|---|---|
| 13 December 2024 | EU General Product Safety Regulation applies | HIGH |
| 1 January 2025 | Minnesota cookware PFAS ban | HIGH |
| 1 January 2026 | Maine, Colorado, Vermont cookware PFAS bans [Vermont's date flagged doubtful by auditor, see section 2.7] | MED |
| About 12 March 2026 | V1 landing page public (per project archive screenshot name) | project record |
| 1 July 2026 | Connecticut PFAS labelling for cookware | MED |
| 12 August 2026 | EU Packaging Regulation applies in general | MED |
| 18 August 2026 | EU battery information label | MED |
| 20 January 2027 | EU Machinery Regulation replaces the directive | MED |
| **18 February 2027** | **EU end-user-replaceable battery rule** | HIGH |
| **About 12 March 2027** | **End of the US grace period for anything the V1 page disclosed** | HIGH (rule) |
| 1 January 2028 | Connecticut cookware PFAS ban; end of Prop 65 short-form transition | MED |

---

## 17. VERIFY-NEXT (prioritised; run these when web access returns)

**A. Design-critical: confirm before the V2 design is frozen**

| # | What to confirm | Exact query or document |
|---|---|---|
| A1 | Article 11 wording, the "washable or rinseable" derogation, and that the 18 February 2027 date has not been postponed | "Regulation (EU) 2023/1542 Article 11 removability replaceability portable batteries"; "Commission guidelines removability replaceability portable batteries C/2025/214"; "battery regulation omnibus postponement 2026 Article 11" |
| A2 | CARB definition, treatment of range hoods and portable hoods, mechanical-only requirements and labelling | "17 CCR 94801 indoor air cleaning device definition"; "CARB air cleaner regulation FAQ range hood"; "CARB certified air cleaning devices list AirHood"; "CARB mechanical filtration only UL 507 application label requirement" |
| A3 | UL 507 scope for battery / USB fans and recirculating hoods; UL 2595 scope | "UL 507 scope battery operated USB rechargeable fan"; "UL 507 ductless range hood filter requirements"; "UL 2595 general requirements battery-powered appliances scope" |
| A4 | IEC 60335-2-31 current edition: scope wording, heating and abnormal tests, flame / grease-filter requirements, required instructions | "IEC 60335-2-31 scope cooking fume extractors edition"; "EN 60335-2-31 instructions flambé 65 cm gas hob" |
| A5 | IEC 60335-1 Annex B lithium-ion requirements and the status of the 6th edition in Europe | "IEC 60335-1:2020 Annex B battery-operated appliances lithium-ion"; "EN IEC 60335-1:2023 date of withdrawal" |
| A6 | That battery household appliances fall under machinery law in the EU | "Guide to application of the Machinery Directive 2006/42/EC household appliances low voltage directive exclusion battery"; "Regulation (EU) 2023/1230 date of application 20 January 2027 corrigendum" |
| A7 | Cell temperature ratings and documents | Datasheets: "Samsung INR18650-30Q specification", "Samsung INR18650-25R specification", "Molicel INR-18650-P28A datasheet", "Murata US18650VTC6 datasheet"; LFP: "LiFePO4 18650 1500mAh datasheet", "LiFePO4 26650 3300mAh datasheet"; pack: "Adafruit 1781 datasheet UN38.3" |
| A8 | Touch-temperature limits | "IEC 60335-1 Table 3 temperature rise handles knobs"; "UL 507 maximum surface temperature handles"; "ISO 13732-1 burn threshold plastics 1 min" |
| A9 | Cell thermal-abuse test durations | "IEC 62133-2:2017 7.3.4 thermal abuse 130 °C 30 min"; "UL 1642 heating test 130 °C 10 min" |
| A10 | State PFAS cookware laws, current dates, and whether internal components count | "Minnesota PFAS cookware internal components MPCA guidance"; "Connecticut Public Act 24-59 cookware PFAS label 2026"; "Colorado SB24-081 cookware 2026"; "Maine PFAS cookware 2026"; "New Mexico HB 212 fluoropolymer exemption"; [added by auditor] "Vermont cookware PFAS prohibition effective date 2025 amendment H.238" |
| A11 | EU bisphenol ban dates and polysulfone derogation | "Regulation (EU) 2024/3190 transitional provisions repeat-use articles" |
| A12 | Cookware lid and knob test requirements | "EN 12983-1 lid knob pull test handle fatigue"; "EN 12150-1 fragmentation count 4 mm"; "tempered glass lid thermal shock test cookware" |
| A13 | FCC appliance exemption applied to battery appliances | "47 CFR 15.103(d) digital device utilized exclusively in an appliance KDB interpretation" |
| A14 | Creepage values | "IEC 60664-1 Table F.4 creepage 12.5 V pollution degree 3" |
| A15 [added by auditor] | Which cell-temperature limit a lab applies when the lid is used with the fan off (normal use or abnormal condition), and whether the discharge rating or the storage rating governs an idle cell | "IEC 60335-1:2020 Annex B specified operating region cell temperature normal operation abnormal operation"; "UL 2595 cell temperature specified operating region"; the storage-temperature lines of the datasheets in A7; then put the question to the lab at the preliminary design review |
| A16 [added by auditor] | Whether a Li-ion cell (PVDF binder) inside a detachable module brings a cooking product under the state cookware PFAS bans, and whether Minnesota's all-product PFAS reporting duty applies | "PVDF lithium-ion battery PFAS definition fully fluorinated carbon"; "Minnesota 116.943 cookware definition electric appliance internal components battery"; "Minnesota PFAS in products reporting rule deadline fee supplier report on behalf"; "Maine PFAS cookware internal components battery"; then an attorney's view |
| A17 [added by auditor] | Availability of UL 94 V-0 PBT (and PC for prototypes) without PTFE anti-drip | "non-PFAS flame retardant PBT GF30 V-0 grade"; "PTFE-free anti-drip UL94 V-0 polycarbonate"; written statements from two resin makers and from the fan maker |
| A18 [added by auditor] | Fuse behaviour above rating and the IEC 62368-1 treatment of a fused battery circuit | "UL 248-14 135% 60 minutes 200% 2 minutes"; time-current and temperature-derating curves of the chosen 5 A fuse; "IEC 62368-1 6.2.2 power source classification battery overcurrent protective device"; "IEC 62368-1 Annex Q limited power source fuse 5 A 20 V" |
| A19 [added by auditor] | US food-contact basis for moulded PPS | "21 CFR 177.2490 polyphenylene sulfide coatings"; "food contact notification polyphenylene sulfide repeat use articles" plus the candidate resin maker's notification number |
| A20 [added by auditor] | Finger-guard distances for the EU machinery route | "ISO 13857 Table 4 slot opening 6 mm safety distance"; "ISO 13857 persons of 3 years and above slot 4 mm 6 mm"; "IEC 61032 test probe B tip dimensions" |
| A21 [added by auditor] | Thermal cut-off behaviour under load | Datasheet of the chosen mini-breaker: trip temperature against current, hold current at 60 °C, reset temperature, contact resistance |
| A22 [added by auditor] | Charger thermistor thresholds and a thermistor that gives a hardware 45 °C limit | "BQ24074 TS pin V_HOT V_COLD ITS"; "NTC 10k B4250 R-T table 45 °C 0 °C"; charge-temperature line of the chosen cell's datasheet |

**B. Before selling**

| # | What to confirm | Exact query or document |
|---|---|---|
| B1 | DOE battery-charger standard, class 2 formula, USB test input, certification duty, any amended standard | "10 CFR 430.32(z) battery charger product class 2 0.1440"; "Appendix Y to Subpart B of Part 430 USB 5 V"; "10 CFR 429.39 battery chargers certification"; "DOE battery charger amended standards final rule" |
| B2 | California battery-charger listing or mark after federal pre-emption | "CEC Title 20 battery charger federally regulated June 2018 MAEDbS BC mark" |
| B3 | Lithium transport details for the current year | "IATA lithium battery guidance document PI 967 Section II"; "49 CFR 173.185(c)(3) lithium battery mark exception"; "IATA state of charge 30% 2026 PI 967"; "USPS Publication 52 349 lithium-ion contained in equipment" |
| B4 | Amazon policies | "Amazon Seller Central lithium-ion batteries compliance UL 2054 62133"; "Amazon Seller Central portable fans UL 507"; "Amazon air purifier CARB requirement"; "Amazon commercial liability insurance requirement $10,000" |
| B5 | Kickstarter rules as currently worded | "Kickstarter rules prototype photorealistic renderings"; "Kickstarter AI policy disclosure" |
| B6 | Prop 65 small-business exemption and short-form rule; AB 1200 text and designated list | "Proposition 65 fewer than 10 employees exemption"; "Prop 65 short-form warning amendment 2025 transition"; "AB 1200 cookware disclosure designated list handle food contact surface" |
| B7 | California battery laws | "SB 1215 covered battery-embedded product fee 2026"; "AB 2440 Responsible Battery Recycling Act producer obligations date" |
| B8 | EU range-hood energy rules scope and revision status | "Regulation (EU) 66/2014 definition range hood"; "ecodesign cooking appliances review range hoods new regulation" |
| B9 | EU standby regulation scope for battery products | "Regulation (EU) 2023/826 scope battery-operated low voltage external power supply" |
| B10 | Canada | "ICES-003 Issue 7 scope exemptions appliance"; "NRCan energy efficiency regulations battery chargers verification mark"; "Quebec Bill 96 product inscriptions June 2025" |
| B11 | UK | "UK CE marking recognition indefinite 2024 regulations list"; "UK WEEE small producer registration fee"; "UK batteries small producer registration" |
| B12 | CPSC | "CPSC section 15(b) civil penalty maximum current"; "CPSC eFiling certificate effective date"; "CPSC warning loose 18650" |
| B13 | Food-contact specifics | "21 CFR 177.2600 extractives limits"; "21 CFR 177.2490 polyphenylene sulfide"; "BfR Recommendation XV silicone volatile organic 0.5%"; "CoE metals and alloys technical guide nickel 0.14 mg/kg" |
| B14 | Activated-carbon transport exemption | "UN1362 activated carbon special provision steam activated exemption N.4 test" |
| B15 [added by auditor] | Exact DOE unit-energy-consumption formula for product class 2 (which scaling applies to the 24-hour energy) | "Appendix Y to Subpart B of Part 430 section 3.3.13 unit energy consumption threshold charge time Table 3.3.3" |
| B16 [added by auditor] | Federal ban on articles containing the flame retardant and plasticiser PIP (3:1), which turns up in cable insulation and flame-retardant plastics; not covered in this report, recalled [MED] | "EPA TSCA section 6(h) PIP (3:1) articles compliance date"; add "no PIP (3:1), no decaBDE" to the supplier declaration list in section 2.6 |
| B17 [added by auditor] | Date on which the US lithium-battery test-summary duty began (I recall 1 January 2022 for the US rule against 1 January 2020 internationally; no design impact) | "49 CFR 173.185(a)(3) test summary January 1 2022" |

**C. IP, money and vendors**

| # | What to confirm | Exact query or document |
|---|---|---|
| C1 | Claims of the in-force lid patent | patents.google.com/patent/US12185869 (independent claims), and the prosecution history in USPTO Patent Center |
| C2 | Trademark conflicts | USPTO trademark search: PANHALO, PAN HALO, HALO in classes 11 and 21; "Halo" cooking appliance brands |
| C3 | Current USPTO fees and micro-entity income limit [flagged by auditor: confirm the micro-entity design total, $260 here against about $220 recalled by the auditor] | "USPTO fee schedule current provisional design micro entity"; "micro entity gross income limit" |
| C4 | University policy | "Yale University patent policy students use of university resources" |
| C5 | AI-assisted invention guidance | "USPTO revised inventorship guidance AI-assisted inventions" |
| C6 | Lab quotations | Request quotes from three NRTLs using the identity sentence in section 0.3 item 7; ask each which US standard it would apply |
| C7 | Insurance | Two broker quotes for $1M / $2M product liability on a lithium kitchen appliance; ask about lithium exclusions |
| C8 | Tariff classification and duty | "HTS 8414.60 hoods maximum horizontal side 120 cm duty"; current additional duties on China-origin goods; de minimis status |
| C9 | Part numbers quoted from memory | "Bourns mini-breaker AC series 72C"; "TI BQ24074 datasheet"; "GCT USB4125"; "Keystone 1042"; "Littelfuse 0467 series"; "KSD9700 thermostat 130C normally closed" |
| C10 | EU producer-registration costs | Quotes from two EU compliance-service providers for Germany and France (equipment, batteries, packaging) |
| C11 [added by auditor] | Earliest public disclosure of V1, which sets the US grace-period deadline | Carrd publish history for the landing page; dates of any course or competition presentation, social post, advert or supplier email without an NDA that showed the lid |

**D. Measurements, not look-ups** [added by auditor]. Four doubtful items in this report cannot be settled by reading anything. They need the first prototype and a thermocouple logger.

| # | What to measure | Decides |
|---|---|---|
| D1 | Air temperature at the module inlet, around the knob and at the exhaust on a gas hob at low, medium and high flame, fan running (K03's "first experiment") | Whether V2 can be sold for gas at all; the fat-fire thermostat trip point; whether make-up air cools or heats the cell |
| D2 | Dummy-cell temperature and near-grip air temperature in the fan-off boil for 60 minutes, with and without a check ring | Whether the steam path is fixed; the 60 °C target of section 13.2 |
| D3 | Where the steam actually leaves with the fan off (air-wash path against cartridge path), by smoke or a cold mirror | Confirms the parallel-path estimate in section 13.2 |
| D4 | Oil-loaded cartridge held at 140 °C with a core thermocouple | Hazard 16 in section 1.2 |

---

## Independent audit notes

**Scope and method.** This audit was carried out on 23 November 2026 by a second reviewer who did not write the report. No web access was available, so nothing was looked up. Every calculation was re-derived from its formula, and every recalled rule, date, fee and catalogue value that could change the design or the budget was compared with the auditor's own recollection. Where two recollections agree the item is more likely to be right, but it is still unverified. The auditor's arithmetic is in `K11_audit_calc.py`, saved next to this report. The other workstream reports (K03, K08, K09, K12) were read for cross-checks as they stood at about 04:40 the same day.

**Verdict.** The arithmetic is correct throughout: every number printed by `K11_calc.py` was reproduced. The recalled law is in good shape: on every rule, date, threshold and fee compared (several dozen) the auditor's recollection matches the report's, and no legal statement was found that the auditor believes to be wrong; four could not be confirmed. The weak part was the engineering advice built on top of the law: the fan-off cell temperature targets, the control logic for a hot cell, the "zero fluoropolymer" rule, the fuse reasoning and two component ranges. Those are corrected in the body and summarised in section 0.4. Overall reliability: **medium**. It is limited mainly by the fact that neither author nor auditor could look anything up, and that every cost figure is a recalled range.

Verdict words used below: **agree** (my derivation or recollection matches), **corrected** (changed in the body), **doubtful** (my recollection differs or the claim looks implausible; added to section 17), **cannot assess** (no independent basis).

### Checks

| # | Claim checked | Verdict | Reasoning |
|---|---|---|---|
| 1 | No US federal law requires third-party listing of a battery/USB consumer appliance; listing costs $12k to $25k plus $3k to $6k a year | Agree on the rule; cannot assess the costs | The workplace rule, the installation codes and the marketplace and insurer drivers are as I know them. The cost range is plausible for a simple battery appliance but is a recalled quote range from both of us |
| 2 | Lithium transport: UN3481 contained in equipment; 20 Wh cell limit; 10.8 Wh gives a margin of x1.85; test summary; mark exception for a single parcel | Agree; one correction | 3.0 Ah x 3.6 V = 10.8 Wh and 20 / 10.8 = 1.85 re-derived. The mark exception (no more than 4 cells or 2 batteries in equipment, no more than 2 packages per consignment) and the 100 x 100 mm mark match my recollection. Corrected the shipping state of charge to about 30%: the same row quoted a 30% recommendation and then advised 30 to 50%. As I recall, the US test-summary duty started on 1 January 2022, two years after the international date; no design impact (section 17 B17) |
| 3 | EU Battery Regulation Article 11: user-removable battery from 18 February 2027; the washable-appliance derogation does not fit | Agree | Date, the "commercially available tools" wording, the five-year spare-battery duty and the derogation text all match my recollection. The design answer (connectorised pack behind a screwed door) is right and costs almost nothing. Prefer cross-head screws over Torx: California's test is "commonly used household tools" |
| 4 | EU route: below the Low Voltage Directive's 75 V DC floor, so machinery law applies; self-declared; EU responsible person needed | Agree at the report's MED tag | The exclusion of household appliances from machinery law applies only "insofar as" they are covered by the Low Voltage Directive, so a battery appliance with a motor falls back into it. 20 January 2027 for the new regulation matches my recollection (the date was moved by a corrigendum) |
| 5 | FCC: the appliance exemption probably applies; test to Class B and self-declare anyway | Agree | The exemption text and the self-declaration mechanics match. The cost report's "legally required" is the weaker statement; this report is right that the test is a commercial need, not a legal one |
| 6 | California air-cleaner rule: applicability unclear; 0.050 ppm ozone; mechanical-only route needs certification to UL 507 | Cannot assess applicability; agree with the action | The definition as quoted matches my recollection and is broad enough to argue either way. One more argument against: counter-top "smokeless" grills with a built-in fan and filter are, as far as I know, sold in California without this certification [LOW]. Asking the agency in writing and keeping "air purifier" out of the copy is the right, free action |
| 7 | Proposition 65: businesses with fewer than 10 employees are exempt; design to settlement limits | Agree | Matches the statute as I recall it. Retailers pass the duty down by contract, as the report says |
| 8 | DOE battery-charger rule: class 2 limit 0.1440 x 10.8 + 2.95 = 4.51 kWh/yr; estimate 0.6 to 1.3 kWh/yr | Agree on the limit and the conclusion; estimate re-derived | The class 2 formula and the usage profile (0.54 charges a day, 7.82 h, 5.29 h) match my recollection; 7.82 / 0.54 = 14.48 h is the "threshold charge time" I remember, which supports both numbers. The report's sum is a simplification. Using the structure of the test procedure gives 0.7 to 1.8 kWh/yr for the linear charger (margin x2.6 to x6) and 0.5 to 1.3 kWh/yr for a switching charger (note added in section 2.5.4). I could not recall which scaling applies, so the exact formula goes to section 17 B15 |
| 9 | Cell temperature window and the proposed targets (55 °C normal, 80 °C fan-off, never above 100 °C) | Window: agree. Targets: corrected | Charge 0 to 45 °C and discharge to 60 °C (75 °C for the named power cells) match the datasheets as I recall them. The 80 °C and 100 °C targets exceeded those limits and the targets of K08 (75 °C) and K09 (70 °C). The 130 °C abuse test is a survival test on a fresh cell, not a margin. Corrected to 60 °C, with 70 °C as a fallback (sections 2.3, 13.2, 13.3) |
| 10 | Fan-off steaming: 0.2 to 1.0 g/s is 0.33 to 1.67 L/s; 0.1 to 2.4 Pa through 990 mm²; 139 Pa to lift the lid; 450 to 2,260 W; cell to 80 °C in 5 to 13 minutes | Arithmetic: agree. "Upper bound": corrected | All figures re-derived (steam density 0.598 kg/m³, latent heat 2,257 J/g). Three points. (a) The estimate used dry convection at 20 to 50 W/m²·K; condensing steam is 10 to 100 times faster, so the shell reaches plume temperature in about a minute and the cell follows with a 4 to 11 minute time constant. The time to 80 °C is similar (5 to 21 minutes) but it is not a bound, and after 60 minutes the cell sits at plume temperature whatever the insulation. (b) There is a parallel path through the cartridge; about nine-tenths of the steam still takes the air-wash path. (c) The 990 mm² is smaller than K03's sections (13 to 31 cm²); with those the pressure is lower still, so the conclusion holds |
| 11 | Touch temperatures: 60 K rise allowed on a briefly held plastic knob; one-minute burn threshold for plastics about 60 °C; target 55 to 60 °C | Agree | The 35 / 45 / 60 K and 30 / 40 / 50 K rows, the 55 / 75 °C values for lifted handles and the burn threshold all match my recollection. The target is sensible; K09 uses the same sources |
| 12 | A safety function that lives only in firmware triggers a software evaluation; avoid it with a hardware chain | Agree on the rule; three corrections to the chain | The Annex R and class B references match. Corrections: thermal cut-off narrowed to a resettable 72 to 77 °C part (an 85 °C part cannot protect a 75 °C cell; a one-shot fuse dies in the first fan-off event); the "hot cell means stop and latch" logic reversed, because the fan is the cooling; the 130 to 150 °C fat-fire thermostat flagged, because K03 predicts 85 to 153 °C exhaust in normal use on gas. Also noted that K08's wake-on-heat and Hall dock detection are firmware and must not carry the safety case |
| 13 | 8 W boost draws 3.0 A at 3.0 V; a 4 A fuse passes 14.8 to 16.8 W; far below 100 W; use V-0 | Arithmetic: agree. Physics: corrected. Conclusion: agree | 8 / (0.88 x 3.0) = 3.03 A re-derived. A fuse carries its rating indefinitely and 135 to 150% for minutes to an hour, so sustained fault power is 20 to 32 W, not 14.8 W; and the cell upstream of the fuse can deliver 100 to 245 W into a matched fault. V-0 throughout remains the right answer. Fuse changed to 5 A: 3.0 A continuous is 75% of 4 A before any derating for temperature |
| 14 | Creepage at 12.5 V: 0.42 mm (pollution degree 2), 1.05 mm (degree 3) | Agree; rule qualified | Both table values match my recollection. "At least 0.5 mm everywhere" cannot be met inside fine-pitch footprints; qualified in section 12.2 |
| 15 | 12 mm x 80 mm jointed test finger; slots at or under 6 mm; fan must not run off the collar; 0.5 J impacts | Agree on the probe and impact; the interlock is optional | Probe and impact energy match. The standard asks for non-detachable guards, not for an interlock: a fixed grille on the puck inlet does the job with no parts (section 12.4). Guard distances from ISO 13857 added as recalled (section 17 A20) |
| 16 | State PFAS bans on cookware; rule "zero fluoropolymers anywhere" | Dates: agree, except Vermont (doubtful). Rule: corrected | Minnesota, Maine, Colorado, Connecticut, Rhode Island and New Mexico match my recollection. I recall Vermont's cookware date being pushed back in 2025. The rule cannot be met literally: practically every Li-ion cell contains PVDF, and many V-0 plastics contain PTFE anti-drip. Rewritten in section 2.7; "PFAS-free" removed from the claim ladder |
| 17 | Food contact: no FDA pre-market approval; silicone extractive limits; EU 10 mg/dm² with the third repeat counting; bisphenol A ban | Agree; one citation doubtful | The silicone limits (20 and 1 mg/in² in water; 175 and 4 in hexane), the EU limit, the repeat-use rule and the 2 h at 175 °C oil condition match. As I recall, the section cited for PPS covers PPS coatings; moulded PPS relies on resin-maker notifications (section 17 A19). "Passes LFGB, passes everywhere" overstates it for France |
| 18 | CPSC: 24-hour reporting duty from the first unit distributed; no certificate needed without a coin cell | Agree | Matches. Pilot hand-outs are distribution |
| 19 | "HEPA" means 99.97% at 0.3 µm (US) or 99.95% at the most penetrating size (H13): never claim it; substantiate "X% less smoke" with paired room tests | Agree | Definitions match. The test protocol is the author's own proposal and is sound |
| 20 | 45 dBA at 1 m over a reflecting plane is 53 dB(A) sound power | Agree | 10 x log10(2 x pi) = 7.98 dB re-derived. One addition: the conversion assumes a free field. In a real kitchen, reflections from the wall, hob and cabinets typically add 2 to 5 dB at 1 m [auditor's estimate], so a claim measured in a kitchen and one measured in a test room are different numbers; state which |
| 21 | Kickstarter: working prototype, no photorealistic renders, risks section, 5% + about 3% + $0.20 | Agree | Matches the rules and fee schedule as I recall them |
| 22 | US one-year grace period from the V1 page; no grace period in the EU or China; provisional lasts 12 months at $65 for a micro entity; design term 15 years | Agree; two additions | Fees match the schedule in force since January 2025 as I recall it ($65 provisional; $260 design; $400 utility, micro entity). Added: after the grace date the V1 page is also prior art against V2 claims; and the screenshot date is only the latest possible publication date (section 17 C11) |
| 23 | Stage budgets: $1.3k to $8.7k; $7.3k to $40.7k; $36.6k to $98.5k ($12 to $33 a unit at 3,000); EU add-on $12.2k to $34k | Arithmetic: agree. Inputs: cannot assess | All four sums and the per-unit figures re-derived. Every input is a recalled range tagged LOW, correctly. The gap to the cost report (K12) is explained in section 13.4 row 7 and is a real decision, not an error |
| 24 | Amazon: $1M liability cover above $10,000 of sales in a month; lithium documents; test report on request | Agree on insurance; cannot assess category requests | The insurance threshold matches. Which standard Amazon names for this category is tagged LOW by the author and I cannot improve on that |
| 25 | Lab lead times | Cannot assess | Plausible; they are recalled ranges. The advice to start four months before shipment is prudent |
| 26 | EU range-hood energy rules: formulas and V2 numbers (efficiency 20%, index 9.1) | Agree on formulas and arithmetic; applicability stays LOW | Air power 5 L/s x 120 Pa = 0.6 W against 3 W gives 20%; the rest re-derived. One tension the report does not state: describing the product to a lab as a "cooking-fume extractor" selects the right safety tests but is also the term these energy rules define, while "air cleaner" is the term the California and federal air-cleaner rules define. Use a neutral description ("battery-operated filtered lid for cookware, with fan") in public copy and declarations |
| 27 | Supporting arithmetic: lug shear 2,160 N; slot velocity 2.2 m/s; suction 1.1 N; make-up air 3.6 to 9.0 W/K; knob 105 J/K; neck 227 K/W | Agree | All re-derived |

### Internal contradictions found

1. **Cell limit.** An 80 °C fan-off target sat beside a recommendation for cells rated to 60 or 75 °C, and beside 75 °C in K08 and 70 °C in K09. Fixed (sections 2.3, 13.2, 13.3; 13.4 row 9).
2. **Hot-cell logic.** Section 13.1 said "stop and latch"; option 2 of section 13.2 and K09 said keep the fan running. Fixed in 13.1.
3. **Fluoropolymers.** "Zero anywhere" (2.7, 12.8) against a Li-ion cell (12.1), V-0 PBT (12.3) and flame-retardant printing filament (15.1). Fixed in 2.7, 8.5 and 12.3.
4. **Thermal cut-off.** A 72 to 85 °C class against a 75 °C cell; a one-shot fuse against a test in which the cell was allowed to reach 80 °C. Fixed in 12.1 and 15.1.
5. **State of charge.** "Ship at 30 to 50%" against the 30% recommendation in the same row. Fixed in 3.1.
6. **Make-up air as coolant.** Section 12.1 routes make-up air past the cell; section 13.2 shows the same path carries steam in reverse when the fan is off; K03 says the make-up air is hot on gas. Linked in 12.1 layer 10.
7. **"Upper bound."** The 5 to 13 minute estimate was called an upper bound although the table's own puck-base row uses condensing powers that heat three times the mass in 39 to 195 seconds. Fixed in 13.2.
8. **Annulus area.** 990 mm² here against 13 to 31 cm² in K03. Not fixed, because the larger areas strengthen the conclusion; noted in 13.2.

### Over-confident tags

- Vermont's 2026 date: MED lowered to LOW.
- The PPS citation: MED kept but flagged doubtful.
- "Because layers 2 to 8 exist, no software safety evaluation is needed" [MED]: true only if the fan-off and finger tests pass without firmware; qualified in 12.1 layer 9.
- The two-layer mesh as a "flame barrier" [MED]: the gauze principle holds for a clean, cool mesh and a brief flare (30 mesh with 0.25 to 0.30 mm wire has 0.55 to 0.60 mm apertures, below the quenching distance of hydrocarbon flames). A mesh wet with grease is fuel, and a mesh heated by a sustained flame passes it. Treat as LOW until test 15 has been run; do not describe it as a flame barrier in any copy.
- The cell thermal-abuse row read as a 50 K margin: corrected.

### Failure modes that were missing

Added to the body: steam scald at the knob with the fan off (hazard 14); a shattered dome dropping the puck and cell into hot oil (hazard 15); self-heating of an oil-loaded cartridge (hazard 16); a USB port on the mating face fouled by condensate and grease (12.5); a fat-fire thermostat that trips in normal use on gas and so creates the fan-off case (12.1); a stock protected pack and its 2 A connector that cannot carry the boost current (15.1); dock detection in firmware used as finger protection (12.4); a thermal cut-off that trips early under load (12.1).

Not added, for the design team to weigh: sharp edges on stamped mesh and basket parts handled during washing (labs check this by touch and with a sharp-edge tester); and the cable snagging and pulling a hot lid if running from USB is ever allowed, which is one more reason for the charge/run interlock.

### Recommendations that did not follow from the evidence

- **LFP "if the temperature cannot be held under 80 °C".** LFP lowers the severity of a failure; it does not raise the rated temperature. Qualified in 13.2.
- **"Fan must not run off the collar" as a requirement.** The standard requires a guard, not an interlock. Qualified in 12.4.
- **Fat-fire thermostat listed among six corrections that are "cheap now and expensive later".** No standard I know of requires it, its trip point cannot be chosen yet, and a wrong choice makes the product less safe. It stays as a proposal pending the gas survey.
- **"A silicone rim that passes LFGB will pass everywhere."** Flagged in 5.4.
- **Insulate the cell pocket as the first fan-off option.** Insulation changes minutes, not the 60-minute result. Re-ordered by the note in 13.2: fix the steam path first.
- **"No fan operation while the USB cable is attached" listed as a correction.** No standard requires it. It is a sound hazard control (a cable across a hob, charging on a hot pan) with a real product cost: a user whose battery runs flat in the middle of a cook cannot finish on a cable or a power bank. Left as written, but the founder should make this choice knowingly; the port-on-the-mating-face layout makes it automatically.

### What was changed in the body

Status line; new section 0.4; hazards 14 to 16 in section 1.2; two rows of section 2.3; an estimate cross-check and a note on California's appliance database in 2.5.4; the PPS row and item 3 of the document list in 2.6; the title, the Vermont row, the design rule, four new table rows and the last bullet of 2.7; the state-of-charge row in 3.1; the battery-charger row in section 4; a flag in 5.4; one row of the claim ladder in 8.5; the landing-page row in 9.1; layers 1b, 3, 5, 6, 9 and 10 of section 12.1; the fuse and spacing bullets in 12.2; the mesh row and a note under the table in 12.3; the interlock bullet in 12.4; the port bullet in 12.5; the air-wash and microcontroller rows in 13.1; the opening, the estimate table (one row corrected, two added), the reading, option 4, a note on option 3 and the acceptance criteria in 13.2; tests 3, 4, 10 and 13 in 13.3; rows 2 and 4 and new rows 9 to 12 in 13.4; one new P0 row in section 14; four rows of 15.1; the Vermont entry in section 16; and, in section 17, an extra query in A10 and new items A15 to A22, B15 to B17, C11 and D1 to D4. Every change carries "[corrected by auditor]", "[added by auditor]" or "[flagged by auditor]", and where a figure was replaced the original is quoted beside it.

### Cost of the corrections

None of the corrections adds a certification step or a fee. In parts they roughly cancel: the fixed inlet grille removes a switch and a magnet; the check ring and vent add one small moulded or stamped part; the thermostat may be dropped; a non-PFAS V-0 grade may carry a small resin premium and a longer lead time [LOW]. The one correction with a real cost is the cell temperature target: if the steam path cannot be fixed cheaply, the cell has to move out of the knob, and that changes the industrial design. That is why measurements D1 and D2 come before the design is frozen.

### Doubtful items and where they are in VERIFY-NEXT

| Doubtful item | Section 17 item |
|---|---|
| Which cell-temperature limit a lab applies to fan-off use, and storage against discharge rating for an idle cell | A15, A7 |
| Whether a battery (PVDF) brings the product under state cookware PFAS bans; Minnesota reporting | A16, A10 |
| Vermont cookware date | A10 |
| Non-PFAS V-0 grades of PBT exist at acceptable cost | A17 |
| Fuse behaviour above rating; treatment of a fused battery circuit | A18 |
| FDA basis for moulded PPS | A19 |
| ISO 13857 guard distances | A20 |
| Thermal cut-off trip temperature under 3 A | A21, C9 |
| Charger thermistor thresholds and a 45 °C hardware limit | A22 |
| Exact DOE energy formula | B15, B1 |
| PIP (3:1) and decaBDE ban in articles | B16 |
| US test-summary start date | B17 |
| Earliest public disclosure of V1 | C11 |
| Gas-hob temperatures at the module; fan-off steam path; cartridge self-heating | D1 to D4 |
| California air-cleaner applicability (already LOW in the report) | A2 |
| All cost and lead-time figures (already LOW in the report) | C6, C7, C10 |
| USPTO design fee for a micro entity ($260 in section 6; a second recollection gives about $220 under the January 2025 schedule) | C3 |

### Second audit pass (23 November 2026)

A second reviewer re-checked this section after an interrupted earlier pass, again without web access. The section above was found complete and consistent with the body: every "[corrected by auditor]" edit listed under "What was changed in the body" is present, and every doubtful item maps to an existing section 17 entry. Re-derived independently: 10.8 Wh and the x1.85 margin; steam 0.33 to 1.67 L/s and 450 to 2,260 W; 0.1 to 2.4 Pa through 990 mm²; 4.51 kWh/yr DOE limit; fuse fault power 20 to 32 W and matched-fault cell power 98 to 245 W; 7.98 dB for 2π steradians; dummy slug about 40 J/K against about 45 J/K for an 18650. All agree. Recalled items re-confirmed from the second reviewer's own memory (still unverified): LVD 75 V DC floor; Machinery Regulation 20 January 2027; Battery Regulation Article 11 on 18 February 2027 and the 18 August 2026 label (already in force today, so any pack placed on the EU market now needs it); the IEC 62368-1 5 A limited-power-source fuse limit below 20 V; the PI 967 mark exception; the IEC 60335-1 Table 3 handle rises; the IEC 60664-1 creepage values at 12.5 V.

One item downgraded: the micro-entity design-patent fee (section 6, $260) differs from this reviewer's recollection (about $220 for filing, search and examination together); the budget effect is under $100, added to the doubtful list under C3.

One point missed by both earlier passes: the shipping state-of-charge estimate in section 3.1 counts only cell self-discharge and the protection IC. If the pack is connected to the main board in the box, the board's sleep current (MCU, boost converter, charger IC) also drains the cell; at 50 to 500 µA that is 36 to 360 mAh a month, which empties a 900 mAh (30%) cell in 3 to 25 months and can take it below the protection cut-off, leaving a unit that will not charge or a cell that has been over-discharged. Design rule [added by auditor]: give the product a hardware ship mode (charger-IC ship-mode FET or a pack connector left unplugged until first use) so that shelf drain is the cell's own only, and measure total off-state current on the first pilot board.
