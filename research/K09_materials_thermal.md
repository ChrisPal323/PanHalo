# K09 - Materials, thermal environment and searing under a ventilated dome

PanHalo V2 redesign team, expert report K09. Written 23 November 2026.

Topic: materials (heat, grease, dishwasher, food contact), the thermal environment a lid-mounted fan/filter module lives in, and whether food still sears properly under a swept dome.

---

## 0. How to read this report

**No web access was available.** Everything here is written from engineering knowledge plus calculations done for this report. Nothing was looked up. Treat it accordingly.

**Confidence tags** accompany specific numbers, part names and prices. Where a whole table or paragraph shares one level, the tag is given once in its heading or lead-in and applies to every untagged entry in it:

| Tag | Meaning |
|---|---|
| [HIGH] | Standard, well-established value (physical constants, textbook properties, headline datasheet values that every supplier repeats) |
| [MED] | Recalled from datasheets, catalogs or standards. Plausible, verify before it drives a purchase or a claim |
| [LOW] | Uncertain recollection or a rough estimate. Must be verified |

Numbers marked **(model)** or **(calculated)** come from six small scripts written for this report and saved at `/home/user/panhalo/analysis/k09_thermal/` (energy balance of the dome, radiation view factors, heat-soak transient, psychrometrics, leak and conductance hand calculations). Appendix A gives the equations. They are sizing estimates: expect about +/-15 to 20 K on temperatures and +/-30 % on heat flows. They rank options and set targets. They do not replace a thermocouple. Section 17.4 lists the measurements that replace them.

**Reference geometry used throughout** (matches the CAD silhouette study and the CFD geometry file): 12 inch skillet with a 240 mm floor, 280 mm rim and 50 mm wall; glass dome 300 mm outside diameter rising 55 mm to a central hole of 104 to 110 mm; basket tray 92 mm diameter hanging about 65 mm above the pan floor; room at 25 °C and 50 % relative humidity. "Flow" always means volumetric flow at the fan (exhaust conditions): 3 / 5 / 7.5 L/s for low / normal / boost.

**Structure.** Section 1 is the summary. Section 2 is the temperature map that every material choice hangs on. Part A (sections 3 to 9) is materials. Part B (10 to 17) is the thermal analysis. Part C (18 to 22) is the cooking question. Section 23 lists where the provisional architecture should change. Section 24 is what to buy and build. Section 25 is VERIFY-NEXT.

---

## 1. Executive summary

**Dome material.** Use tempered soda-lime glass, as every cookware lid does. It is the only candidate that tolerates a gas flame at the rim, cannot be scratched by scouring, survives a lifetime of dishwashing, needs no food-contact paperwork beyond a supplier declaration, and is also the cheapest (about $2 to $4 per dome [LOW]). The price is mass: 0.59 kg at 3.2 mm or 0.73 kg at 4.0 mm (calculated from 0.0732 m2 of glass [HIGH]). Polycarbonate fails on four independent counts (softens at the dome temperatures in section 2, crazes in dishwashers, scratches, and bisphenol A is now banned from food-contact materials in the EU [MED]). Tritan and PCTG are too soft when hot. PMP (TPX) is the lightest clear option (183 g) but burns, scratches and sags. PPSU is the only plastic that survives the whole temperature map, at about three times the part cost of glass plus a $25k to $45k mould [LOW], with an amber tint. Keep PPSU in reserve for a later induction-only "light" version.

**Mass.** With a glass dome the complete product will weigh about 1.15 to 1.3 kg at 3.2 mm glass and 1.3 to 1.47 kg at 4 mm (budget in section 9.2). The earlier 900 g target is not reachable with glass at 300 mm. An ordinary 12 inch glass lid already weighs roughly 0.9 to 1.1 kg [MED], so PanHalo will feel like "a glass lid with a heavy knob". The three levers are 3.2 mm glass (saves 146 g), a two-step hollow rim (saves about 60 g) and a 280 g puck.

**Temperatures (model).** With the fan at 5 L/s on induction or electric and a seasoned cast-iron pan at 230 to 260 °C: glass 88 to 103 °C, exhaust 57 to 63 °C, basket tray 85 to 100 °C (up to 120 °C once it is brown with baked-on oil), knob and cell below 40 °C. With the fan off and the burner on, the same lid reaches 120 to 160 °C on the glass and 150 to 215 °C on the tray.

**Exhaust temperature against flow.** The provisional "70 °C or below" holds only on induction and electric and only at about 4 to 6 L/s. At 3 L/s a hard sear gives 74 to 97 °C. On gas, any warm make-up air or flue gas drawn in at the rim puts the exhaust at 80 to 100 °C at 5 L/s, and raising the flow does not fix it because the inlet itself is hot. Specify the fan, motor and cartridge for 85 °C continuous and 100 °C excursions, and consider bleeding a little room air over the motor (section 17.1).

**Air-wash.** It lowers the glass temperature by only about 10 to 15 K compared with drawing the same make-up air in at the rim. Its real jobs are keeping a dry film on the glass during start-up and gentle cooking, and keeping every leak flowing inward. Both are worth having. Do not sell it internally as a glass-cooling feature.

**Dome under-pressure.** About 3 to 6 Pa is enough. Buoyancy inside the dome is only 0.1 to 0.5 Pa. At 15 Pa a 0.3 mm rim gap passes 1.1 L/s of flue gas on a gas hob and adds about 36 K to the exhaust, against 13 K at 2 Pa (model).

**Radiation.** Anything facing a 230 to 260 °C cast-iron pan from 50 to 110 mm receives 1.7 to 3.4 kW/m2 of long-wave infrared, and 4.3 kW/m2 at 290 °C. An unshielded plastic surface facing the pan would sit near 130 °C with the fan running and near 200 °C once it stops, which is above the melting point of polypropylene. The solid stainless tray under the basket is mandatory. It cuts the radiant load on the filter about 13 times when its upper face is clean, but only about 4 to 5 times once both faces carry baked oil [corrected by auditor; section 11.5], and it must be designed assuming it gets dirty (absorptivity 0.85, not 0.2).

**Heat soak.** Lid left on a 260 °C cast-iron pan, burner off, fan stopped: with a thermal-break mount (0.07 W/K or less between collar and puck) the fan deck peaks near 61 °C, the cartridge near 85 °C and the cell near 37 °C. With a plain clamped mount (0.3 W/K) the fan deck reaches 75 to 78 °C. Fan off with the burner left on for an hour is the real abuse case: cartridge about 125 °C, fan deck 83 to 108 °C, cell 43 to 46 °C on electric and about 60 °C in a gas-like surrounding. The knob is the right place for the cell. The module needs a "guardian" that wakes on heat and starts the fan by itself.

**Module materials.** PPS-GF40 for the hot ring and fan deck. Flame-retardant PBT (GF15 to GF30, UL 94 V-0) for shells and knob. Talc-filled PP for the disposable cartridge frame. Type 304 stainless for collar, basket, tray and mesh. Platinum-cured, heat-stabilised silicone for the rim and gaskets. No aluminium, no PA66, no phenolic and no type 201 stainless on any part that goes in the dishwasher.

**Food contact.** The underside of the dome, the rim seal, collar, basket, tray and mesh are food-contact articles in EU law because condensate and splatter can return to the pan. Glass, 304 and post-cured platinum silicone make compliance routine. Avoid BPA-based plastics, fluoropolymers (PFAS laws in several US states [MED]) and 3D-printed parts anywhere liquid can run back into the pan.

**Searing.** The dome is not a closed lid. Its air is replaced 40 to 100 times a minute. At 5 L/s and 0.1 to 0.3 g/s of evaporation the dew point inside is 31 to 47 °C, against about 14 °C in the room and 95 to 100 °C under an ordinary lid. Evaporation from hot wet surfaces keeps 80 to 97 % of its open-pan driving force. Once the glass passes about 50 to 55 °C (1.5 to 3 minutes after a cold start, immediately if the lid was on during preheat) nothing condenses and nothing drips back. An ordinary lid returns about 15 to 18 g of water in an 8 minute cook. Verdict: 5 L/s and above preserves a proper sear. 3 L/s is for gentle, dry cooking only. Heavy boiling (0.5 g/s and more) saturates the exhaust whatever the flow and will wet the filter.

**A side effect to tell users about.** Under the dome the top of the pan loses about 260 W instead of about 400 W at 260 °C (model), so the pan runs hotter at the same burner setting. Good for the sear, bad for smoke if the cook does not turn the heat down a notch.

---

## 2. Design temperature map

All values in °C, room at 25 °C, seasoned cast iron unless noted. Model outputs, +/-15 to 20 K. Sources: sections 12, 13 and 16.

| Zone or part | Normal use: fan 5 L/s, induction or electric, pan 230 to 260 | Hard use: pan 290, or 3 L/s, or gas | Abuse: fan off, burner on, 60 min | Soak: fan off, burner off (peak) |
|---|---|---|---|---|
| Pan floor | 200 to 260 | 290 to 320 | 180 to 230 | 260 falling to 100 in 20 min |
| Pan rim (touches the seal) | 120 to 200 [LOW] | 200 to 250 on gas [LOW] | as hard use | falling |
| Dome gas, mixed (= exhaust) | 57 to 63 | 70 to 97 (electric); 80 to 120 (gas) | 150 to 200 | n/a |
| Glass dome, average | 88 to 103 | 120 (pan 290); 105 to 145 (gas) | 120 to 140; 160 at pan 290; 180 gas | 115 at 2 min |
| Glass and seal at the rim on gas | n/a | 150 to 250+ [LOW] | same | n/a |
| Basket tray | 84 to 99 clean; 100 to 120 dirty | 115 to 140; 125 to 165 gas | 150 to 215 | 120 to 130 |
| Cartridge inlet face | 57 to 63 | 70 to 100; gas up to 120 | 120 to 130 | 83 to 86 at 14 min |
| Fan deck and fan | 55 to 65 | 70 to 100; gas 85 to 120 | 83 (isolated mount) to 108 (clamped) | 61 (isolated) to 78 (clamped) |
| Upper shell | 40 to 45 | 50 to 60 | 59 to 67; 80 gas | 48 to 52 |
| Knob and cell | 30 to 37 | 40 to 45 | 43 to 46; about 59 gas | 37 to 38 |

The shell and knob figures in the two fan-on columns are estimates used as starting conditions for the soak model, not model outputs [LOW].

Material consequences, in one line each:

- **Dome:** must take 160 to 180 °C average and 250 °C locally at a gas-heated rim, plus a cold-water rinse while hot. Tempered glass does. Among clear plastics only PPSU, PES and PEI survive the averages, and none survives the gas rim.
- **Rim seal:** sits at 150 to 250 °C on gas. Standard food silicone is rated 230 °C [MED]. Use a heat-stabilised grade and make the rim a replaceable part.
- **Tray, basket, collar, mesh:** 100 to 215 °C with oil. Stainless only.
- **Cartridge:** 60 to 100 °C in service, 85 °C in a normal soak, 125 °C in abuse. This rules out EVA hot-melt and makes charged polypropylene melt-blown marginal (section 14).
- **Fan deck and anything touching the collar:** 110 °C in abuse, so a heat-deflection temperature of at least 150 °C and UL 94 V-0. PPS, or FR PBT-GF.
- **Shells and knob:** 60 to 80 °C in abuse. FR PBT comfortably; PC/ABS is marginal on gas.

---

# PART A - MATERIALS

## 3. The transparent dome

### 3.1 Property table

HDT = heat-deflection temperature at 0.45 MPa / 1.8 MPa. Mass is for our dome (0.0732 m2).

| Material | Density g/cm3 | HDT 0.45 / 1.8 MPa, °C | Realistic continuous limit in this duty, °C | Thermal shock | Mass for our dome |
|---|---|---|---|---|---|
| **Tempered soda-lime glass** | 2.50 [HIGH] | n/a (strain point about 510 [MED]) | 250 [MED]; temper relaxes slowly above about 300 [MED] | about 200 K [MED]; annealed glass only about 40 K [MED] | 586 g at 3.2 mm; 732 g at 4.0 mm [HIGH, calculated] |
| Borosilicate 3.3 (pressed, not tempered) | 2.23 [HIGH] | n/a | 450 [MED] | 120 to 160 K depending on thickness [MED] | 653 g at 4 mm; 816 g at 5 mm |
| Transparent glass-ceramic (LAS) | 2.5 to 2.6 [MED] | n/a | about 700 [MED] | about 700 K [MED] | about 750 g at 4 mm |
| Polycarbonate (PC) | 1.20 [HIGH] | 137 to 142 / 125 to 132 [MED] | 115 to 125 in dry air [MED]; only 60 to 70 in hot water, steam or detergent [MED] | not an issue | 264 g at 3 mm |
| Tritan copolyester | 1.18 [HIGH] | 99 to 109 / 85 to 92 [MED] | about 90 [MED] | not an issue | 259 g at 3 mm |
| PCTG / PETG | 1.23 / 1.27 [MED] | 74 to 76 / 64 to 65 (PCTG); about 70 / 63 (PETG) [MED] | 60 to 65 [MED] | not an issue | 270 g at 3 mm |
| PMP (Mitsui TPX, e.g. RT18) | 0.833 [HIGH] | 80 to 110 / about 49 [LOW]; melts 232 to 240 [HIGH]; Vicat 165 to 173 [MED] | 110 to 130 unloaded [LOW]; short spells to 150 to 170 [LOW] | not an issue | **183 g at 3 mm** |
| PSU (Udel P-1700 class) | 1.24 [HIGH] | 181 / 174 [MED] | 150 to 160 [MED] | not an issue | 272 g at 3 mm |
| PES (Veradel, Ultrason E) | 1.37 [HIGH] | 210 to 214 / 203 to 204 [MED] | 180 [MED] | not an issue | 301 g at 3 mm |
| **PPSU (Radel R class)** | 1.29 [HIGH] | 214 / 207 [MED] | 180 [MED] | not an issue | 283 g at 3 mm; 236 g at 2.5 mm |
| PEI (Ultem 1000) | 1.27 [HIGH] | 210 / 201 [MED] | 170 [MED] | not an issue | 279 g at 3 mm |
| Clear silicone (LSR) | 1.03 to 1.15 [MED] | n/a (rubber) | 200 [MED] | not an issue | about 320 g at 4 mm, not self-supporting |

### 3.2 Durability, compliance, cost and tooling

Cost index: 1.0 = custom tempered soda-lime dome, about $2 to $4 each at 1,000+ [LOW]. Untagged ratings (excellent, good, fair, poor) are engineering judgement [MED].

| Material | Scratch resistance | Dishwasher (500 to 1,000 cycles) | Hot grease | Food-contact status | Cost index, part only | Tooling and process |
|---|---|---|---|---|---|---|
| **Tempered soda-lime** | Excellent. Mohs 5.5 to 6 [HIGH]; steel wool and nylon scourers do nothing | Excellent. Slow surface clouding after hundreds of cycles is cosmetic [MED] | Inert. Baked-on oil scrubs off | Inert. No FDA section needed (glass is generally recognised as safe) [MED]; EU framework Reg. (EC) 1935/2004 only [HIGH] | 1.0 | Cut, drill, edge-grind, print, press-bend, quench. Bending tool about $0.5k to $3k [LOW]. **Cannot be cut or drilled after tempering** [HIGH] |
| Borosilicate 3.3 | Excellent | Excellent, better chemical durability than soda-lime [HIGH] | Inert | Inert | 2 to 3 [LOW] | Pressed or blown; mould about $3k to $10k [LOW]. Can be diamond-drilled afterwards [HIGH]. Breaks into large sharp shards [HIGH] |
| Glass-ceramic | Excellent | Excellent | Inert | Inert | 10 to 20 [LOW] | Specialist; amber tint. Overkill |
| PC | Poor; pencil hardness about 2B to HB uncoated [MED] | Poor. Alkaline detergent and rinse aid cause crazing and haze within roughly 50 to 300 cycles [LOW] | Stress-cracks with hot fats under load [MED] | US: 21 CFR 177.1580 [HIGH]. EU: BPA banned in food-contact materials by Reg. (EU) 2024/3190 [MED]. California Prop 65 lists BPA [HIGH] | about 1, plus mould $20k to $40k [LOW] | Injection moulding or thermoforming; hard coat needed |
| Tritan | Fair | Excellent; this is what the resin is sold for [HIGH] | Good | BPA-free; FDA via food-contact notifications [MED]; EU 10/2011 grades [MED] | about 1 | Injection moulding |
| PCTG / PETG | Poor to fair | Marginal (top rack) | Fair | 21 CFR 177.1315 / 177.1630 [MED] | under 1 | Injection moulding, thermoforming |
| PMP | Poor; softer than PC [MED] | Chemically excellent (a polyolefin, no hydrolysis) [HIGH]; some warp risk [LOW] | Swells slightly in hot oil [LOW]; low surface energy releases residue well [MED] | 21 CFR 177.1520 olefin polymers [MED]; EU 10/2011 [MED] | 1 to 1.5 [LOW] | Injection moulding only; essentially single-sourced (Mitsui) [MED]; UL 94 HB, burns and drips [HIGH] |
| PSU | Fair | Good; some rinse aids stress-crack it [LOW] | Good | 21 CFR 177.1655 [HIGH]. Made from BPA, so the EU ban applies except for a membrane derogation [LOW] | 1.5 to 2 [LOW] | Injection; sheet can be thermoformed after drying |
| PES | Fair | Good | Good | 21 CFR 177.2440 [HIGH]. Made from bisphenol S; EU status under 2024/3190 needs checking [LOW] | 2 to 3 [LOW] | Injection; amber |
| **PPSU** | Fair; scratches with scourers | Excellent. More than 1,000 steam-sterilisation cycles in medical use [MED]; the baby-bottle material | Good | Biphenol-based, no BPA or BPS [HIGH]. FDA clearance by food-contact notification rather than a 177 section [LOW]. EU 10/2011 grades [MED] | 2.5 to 3.5 ($6 to $9 a dome) [LOW] | Injection; mould $25k to $45k [LOW]; UL 94 V-0 [MED]; honey-amber tint [HIGH] |
| PEI | Fair | Good | Good | 21 CFR 177.1595 [HIGH] | 2.5 to 3.5 [LOW] | Injection; dark amber |
| Clear silicone | Soft, tacky, holds dust and grease | Good | Absorbs oils and odours, stains [MED] | 21 CFR 177.2600 [HIGH]; BfR XV [HIGH] | 2 to 4 [LOW] | LSR moulding; not rigid |

Resin prices behind the index, per kg [LOW]: PC $2.5 to $3.5; Tritan $4.5 to $6.5; PMP $9 to $15; PSU $9 to $14; PES $13 to $20; PPSU $18 to $28; PEI $17 to $25.

### 3.3 Why each plastic loses

**Polycarbonate (what V1 used).** Four separate failures, any one of which is enough:

1. Temperature. The dome averages 88 to 103 °C in normal use and 120 to 160 °C with the fan off (section 2). PC softens from 125 to 140 °C. It also touches a pan rim at 150 to 250 °C through the seal.
2. Hydrolysis and stress cracking. PC loses molecular weight in hot water and steam and crazes in alkaline dishwasher detergent, faster under moulded-in stress. Hot fats add environmental stress cracking.
3. Scratching. Baked-on oil has to be scrubbed off. PC hazes.
4. Regulation and perception. Commission Regulation (EU) 2024/3190 bans bisphenol A in food-contact materials; it entered into force on 20 January 2025 with transition periods of 18 to 36 months [MED]. A new PC lid cannot be launched in the EU, and "BPA" is a word no cookware brand wants on the box.

PC keeps one role: a clear dome for filming smoke-flow tests on induction with the fan running (section 3.6).

**Tritan, PCTG, PETG.** Excellent in a dishwasher, but they soften between 65 and 110 °C. The dome runs hotter than that in normal use.

**PMP (TPX).** Attractive on paper: one third the mass of glass, 93 to 94 % light transmission [MED], inert, cheap enough. Three problems. It is a polyolefin with a glass transition near room temperature, so it is soft and scratches easily. It burns like polypropylene (UL 94 HB), which is not acceptable over a gas flame. And its stiffness above 100 °C is low. The membrane stress in our dome from a 350 g module is tiny (about 0.013 MPa, from N = W / (2 pi r sin phi) with r = 55 mm, sin phi = 0.26, t = 3 mm), so it would not collapse, but it would warp as moulded-in stress relaxes at 120 to 160 °C.

**PSU, PES, PEI.** They work thermally. PSU is BPA-based. PES is darker and more notch-sensitive than PPSU. PEI is dark amber. PPSU beats all three for this job.

**PPSU.** The honest alternative. It survives 180 °C continuously, laughs at dishwashers and is the accepted "safe" baby-bottle plastic. Against it: about $6 to $9 per dome versus $2 to $4 for glass [LOW], a $25k to $45k optical-polish mould [LOW], an amber tint, scratching, and no tolerance for flame licking the rim. At a $79 retail price the extra $4 to $6 of cost of goods roughly equals $12 to $20 at retail. Recommendation: not for the first product. Revisit for an induction-only light version (total mass about 0.75 to 0.85 kg) once volume justifies a mould.

**Clear silicone.** Not a dome material (floppy, tacky, stains). It is the right material for the rim, the gaskets and the halo light ring.

### 3.4 Glass details that matter for this design

- **Thickness.** Lid makers generally use 4 mm for lids of 24 cm and above and about 3.2 mm for small lids [MED]. Ask for both. 3.2 mm saves 146 g.
- **The hole.** It must be cut and its edge ground and polished before tempering [HIGH]. Flat-glass rules of thumb say hole diameter at least the glass thickness, hole edge at least two thicknesses from the glass edge, and hole diameter not more than about one third of the pane width [MED]. A 105 mm hole in a 300 mm lid is 0.35 of the diameter, just past that guideline, so get the supplier's agreement in writing. There is strong precedent for much larger holes: halogen "turbo" ovens carry their heater-and-fan head in a tempered glass lid ring [MED] with a central opening of roughly half the lid diameter [LOW]; the Mealthy CrispLid did the same on pressure cookers [MED]; and the Stefanoni patent describes the same construction.
- **Dome depth.** Standard 28 to 30 cm lids rise 30 to 45 mm; "high dome" wok lids go much deeper [MED]. A 55 to 60 mm rise at 300 mm is a high-dome part. Confirm that the supplier can temper it evenly.
- **Tolerances to design for** [LOW]: outside diameter +/-1 mm, hole diameter +/-0.5 to 1 mm, hole position +/-1 mm, dome height +/-1.5 to 2 mm. The collar must locate on its own gasket, never on the glass, and all bayonet features must reference the collar.
- **Never clamp metal on the hole edge.** A 304 collar grows only 0.11 mm more than the hole between 20 and 150 °C (calculated from 17.3 vs 9.0 x 10^-6 /K [HIGH]), so expansion is not the issue. Point contact on a ground edge is. Use a silicone L-section gasket on both faces and at least 1 mm of radial clearance.
- **Thermal stress.** A fully restrained temperature difference produces about 0.83 MPa per kelvin in soda-lime glass and 0.26 MPa/K in borosilicate (E alpha / (1 - nu), calculated). A 100 K gradient is therefore about 80 MPa in soda-lime: inside the surface pre-compression of tempered glass (about 90 to 100 MPa typical, 69 MPa minimum in ASTM C1048 [MED]) and far beyond what annealed soda-lime survives. **Do not prototype with an annealed soda-lime cake dome or bowl.** It will crack over a hot pan.
- **Fracture mode.** Tempered glass fails rarely but completely, into small dice. If the dome shatters, a 300 g module carrying a lithium cell drops toward a pan of 250 °C oil. Mitigations: keep the cell at the top of the knob; let the stainless tray act as landing gear (it stands 30 to 50 mm tall, so the cell ends 80 mm or more above the pan floor); polish the hole edge; cushion the collar; and ask the lid supplier what impact and thermal-shock tests they run. This scenario belongs in the safety review.
- **Infrared.** At 230 to 290 °C a pan radiates with its peak at 5.2 to 5.8 micrometres. Only 0.6 to 1.4 % of that energy is below 2.7 micrometres, where glass is transparent, and 11 to 17 % is below 4.5 micrometres (Planck fractions, calculated). Glass therefore absorbs nearly all of it (emissivity about 0.84 to 0.92 [MED]). The dome is a radiation absorber, not a window. The same is true of every clear plastic.
- **Decoration.** A fired, lead-free ceramic logo on the outer surface is permanent in a dishwasher. Pad printing is not.

### 3.5 Recommendation for production

Tempered soda-lime float glass, clear, C-type high dome, 300 mm outside diameter, 55 to 60 mm rise, one central hole of 105 mm with ground and polished edges, 4.0 mm as the baseline and 3.2 mm quoted as the target, fired ceramic logo. Buy it from a tempered-glass-lid factory that already makes silicone-rim universal lids, and ask them to modify an existing 30 to 32 cm tool. Expected price $2 to $4 [LOW].

### 3.6 Prototype routes for the dome

| Stage | What | Why | Cost and lead time |
|---|---|---|---|
| P0 "mule" | A 12 inch stainless-steel griddle basting cover or melting dome, or an inverted stainless mixing bowl, with the centre opened to about 102 mm (step drill, then a nibbler or rotary cut-off wheel; file and deburr) | Works on any hob including gas, survives every abuse test, costs almost nothing. Opaque, so use it for thermal, airflow, noise and sear tests | $12 to $25 [MED]; days |
| P0-clear (optional) | A 3 mm clear polycarbonate dome (thermoformed, or a bought 12 inch PC dome) on a silicone rim | Lets you film smoke and the air-wash film. **Induction or electric only, fan running, pan at 230 °C or below, never unattended.** Model dome temperature in that condition is 78 to 88 °C, at least 35 K below softening. With the fan off it reaches about 120 °C (about 140 °C over a 260 °C pan) and will sag | $30 to $60 [LOW]; 1 week |
| P1 flat | A flat tempered glass disc, 300 mm, 4 to 5 mm, with a 105 mm polished centre hole, from any local glass shop that tempers. Sit it on a 40 to 60 mm stainless riser ring (a 12 inch cake ring) if food height matters | Real glass, real hole, one week. Flat, so not the final shape | $40 to $90 [LOW]; about 1 week |
| P1 dome | Sample run of the real part from a lid factory: "your 30 or 32 cm high-dome universal lid, silicone rim, but with a 105 mm centre hole instead of the knob hole" | This is the production part | Samples $100 to $300 plus freight [LOW]; 3 to 5 weeks |
| Fallback | Borosilicate lid or bowl, diamond-core-drilled under water | Only if a domed glass is needed in days. Annealed borosilicate tolerates about 120 to 160 K, which is marginal for a cold splash on a hot lid | $20 to $50 [LOW] |

---

## 4. Module plastics for 100 to 180 °C

### 4.1 Property table

HDT at 1.8 MPa. RTI = UL relative thermal index (long-term rating). Moisture = equilibrium uptake at 23 °C and 50 % RH unless stated. Prices are volume resin prices [LOW] unless tagged. Other untagged cells are [MED].

| Resin | Density | HDT 1.8 MPa, °C | UL 94 (typical 1.5 mm) | RTI, °C | Moisture | $/kg | Matte black appearance | Dishwasher | Moulding notes |
|---|---|---|---|---|---|---|---|---|---|
| **PPS-GF40** | 1.65 [HIGH] | 260 to 270 [HIGH] | V-0 inherent, down to 0.4 to 0.8 mm [HIGH] | 200 to 240 [MED] | 0.02 to 0.05 % [HIGH] | 6 to 10 | Naturally brown, black is standard. Slightly fibrous matte; takes texture. Chalks in sunlight, fine in black | Excellent; no hydrolysis [HIGH] | Hot mould 135 to 150 °C [MED]; flashes easily; brittle (about 1.5 to 2 % elongation [MED]); shrink 0.2 to 0.3 % along flow, 0.5 to 0.8 % across [MED], so flat rings warp unless ribbed |
| PA66-GF30, heat-stabilised | 1.36 [HIGH] | 250 [HIGH] | HB; V-0 only in FR grades [HIGH] | 105 to 140 [MED] | 1.5 to 2 % (5 to 6 % saturated) [MED] | 3 to 4.5 | Good, deep black, textures well | Fair. Hydrolysis whitens the surface and exposes fibres over time [MED] | Easy. Shrink about 0.3 to 0.5 % along flow, 0.9 to 1.1 % across [MED]. Dimensions and stiffness move with humidity |
| PA46-GF30 | 1.41 [MED] | 290 [MED] | HB or V-0 FR | 140 to 160 [LOW] | about 2.5 % [LOW] | 8 to 12 | Good | Fair | Fast cycling; more moisture growth than PA66 |
| PPA-GF33 | 1.46 [MED] | 285 to 300 [MED] | HB or V-0 FR | 130 to 185 [LOW] | about one third to one half of PA66 [MED] | 7 to 11 | Good | Good | Hot mould 135 to 165 °C [MED] |
| **PBT-GF30** | 1.53 [HIGH] | 205 to 210 [HIGH] | HB; V-0 FR grades are everyday stock [HIGH] | 130 to 140 [MED] | 0.06 to 0.1 % [HIGH] | 3 to 4.5 (FR 4 to 6) | Good gloss or texture; some fibre show. Excellent grease and detergent resistance | Fair to good. Slow hydrolysis above 60 to 80 °C wet; use a hydrolysis-resistant grade if washed [MED] | Easy, cool mould. Shrink about 0.3 to 0.5 % along flow, 0.9 to 1.2 % across [MED]. **The standard fan-housing and impeller plastic** [HIGH] |
| PET-GF30 | 1.56 [MED] | 220 to 226 [MED] | HB; V-0 FR | 140 to 155 [MED] | 0.1 % | 3.5 to 5 | Very good surface | As PBT | Needs 110 to 140 °C mould; the classic oven-handle and toaster-end resin [MED] |
| LCP-GF30 | 1.60 to 1.62 [MED] | 235 to 280 [MED] | V-0 inherent at 0.2 to 0.4 mm [MED] | 220 to 240 [MED] | 0.02 % | 15 to 25 | Fibrous, weld lines show | Excellent | Fills paper-thin walls; weak weld lines. Used for oven-safe plastic cookware [MED] |
| Phenolic (cookware knob grade) | 1.4 to 1.5 wood-flour; 1.7 to 2.0 mineral [MED] | 150 to 190; 200 to 260 for heat-resistant grades [MED] | V-0 or V-1; chars, never drips [HIGH] | 150 [MED] | 0.3 to 0.8 % | 1.8 to 3.5 | Black or brown only; glossy | Poor to fair. Goes dull and grey; makers say hand wash [MED] | Thermoset, flash lines, brittle. Typical knob rating 175 to 190 °C in the oven [MED] |
| PP homopolymer; talc 20 %; GF30 | 0.905; 1.04; 1.12 [HIGH] | 55 to 60; 70 to 80; 145 to 150 [MED] (at 0.45 MPa: 95 to 105; 120 to 130; about 158) | HB; FR V-0 grades exist | 65 to 115 by grade [MED] | under 0.03 % | 1.3 to 2.0 | Dull matte, scratches show white; cheap feel | Excellent chemically; warps above about 100 °C | Easiest of all; living hinges; hard to paint |
| ABS | 1.05 [HIGH] | 80 to 98 [MED] | HB; FR V-0 grades | 60 to 80 [MED] | 0.3 % | 1.8 to 2.6 | Best cosmetics; paint, plate, two-shot | Poor. Warps; cooking oil stress-cracks it [MED] | Easy |
| PC/ABS (FR) | 1.17 to 1.19 [MED] | 80 to 100 [MED] | V-0 at 1.5 mm [MED] | 60 to 95 [LOW] | 0.2 % | 2.8 to 4 | Very good | Poor | Easy. Contains BPA-based PC (outside the food zone that is legal) |
| PC (FR) | 1.20 | 125 to 130 [MED] | V-0 at 1.5 mm [MED] | 120 to 130 [MED] | 0.15 % | 3.5 to 4.5 | Very good | Poor | Fats plus stress cause cracking |
| PPE+PS (Noryl type), FR | 1.06 to 1.10 [MED] | 90 to 130 by grade [MED] | V-0 or V-1, halogen-free [MED] | 95 to 110 [LOW] | 0.07 % | 3.5 to 5 | Good matte | Good; outstanding in hot water [MED] | Easy. Worth a quote as a shell material |

### 4.2 What goes where

The temperature map sorts the parts into three classes.

**Hot interface (touches the stainless collar or sees the tray): 110 °C in abuse, 150 °C at the contact.** Needs HDT above 150 °C, V-0, zero moisture growth (it carries the bayonet and the seal), and dishwasher resistance if it stays on the dome side. This is PPS-GF40. Its brittleness is the trade: bayonet lugs need generous radii (1 mm or more), no snap fits, and weld lines kept away from the lugs. LCP is the upgrade if walls must go under 1 mm.

**Warm structure (fan deck, fan scroll, lower shell): 55 to 100 °C, wipe-clean only.** FR PBT-GF30 is the cost-optimal choice and is what fan makers already mould housings and impellers from. If one resin is wanted for all structural hot-side parts, use PPS-GF40 for the lot and accept about $0.30 to $0.60 more per unit [LOW].

**Cosmetic shell and knob: 40 to 80 °C.** FR PBT with 10 to 15 % glass, fine texture (about VDI 27 to 30), black. It shrugs off grease and detergent, which ABS, PC and PC/ABS do not. PP is cheaper and Ninja-class appliances use plenty of it, but it needs an FR grade here (it encloses a lithium cell), feels cheaper, and sits close to its limit in the gas abuse case.

**Not recommended anywhere on this product:** PA66 on washable parts (moisture and hydrolysis); phenolic for the knob (a hollow battery enclosure with snap features is a poor thermoset part; fine for a solid knob, not this one); ABS or PC/ABS below the exhaust slot; soft-touch paint (turns sticky with kitchen grease).

---

## 5. Metals

### 5.1 Stainless grades

Untagged cells are [MED].

| | 304 (1.4301) | 430 (1.4016) | 201 | 316L |
|---|---|---|---|---|
| Composition | 18 to 20 Cr, 8 to 10.5 Ni [HIGH] | 16 to 18 Cr, no Ni [HIGH] | 16 to 18 Cr, 3.5 to 5.5 Ni, 5.5 to 7.5 Mn [HIGH] | 16 to 18 Cr, 10 to 14 Ni, 2 to 3 Mo [HIGH] |
| Magnetic | No (slightly after forming) | Yes | No | No |
| Conductivity, W/m.K | 16 [HIGH] | 24 to 26 [MED] | about 15 | about 15 |
| Expansion, 10^-6 /K | 17.3 [HIGH] | 10.4 [HIGH] (close to glass at 9.0) | about 16 | 16 |
| Deep drawing | Excellent; work-hardens, strong springback | Good draw, poor stretch; can ridge | Good | Excellent |
| Dishwasher | No issues | Usually fine; rust specks at crevices, cut edges and welds are possible [MED] | Rust complaints are common [MED] | Best |
| Sheet price, $/kg | 2.8 to 3.8 [LOW] | 1.6 to 2.3 [LOW] | 1.8 to 2.4 [LOW] | 4.5 to 6 [LOW] |

**Decision.** 304 for everything that is washed or can drip into food: collar, basket, tray, mesh, any rim band. The whole stainless content is only about 130 to 150 g, so choosing 430 would save about $0.15 a unit [LOW] and risk a rust-spot review. 430 is acceptable for a hidden, crevice-free part. Never 201. 316L only if metal 3D printing is used for prototypes (it is the standard printed alloy).

**Why 304 also helps thermally.** Its low conductivity makes the collar a poorer heat path into the puck than 430 would be.

**Emissivity.** Clean 2B or electropolished 304: about 0.1 to 0.3 [MED]. Coated in brown polymerised oil: 0.6 to 0.85 [MED]. The tray is a radiation shield only while it is clean, so the design must work when it is dirty (section 11).

### 5.2 Forming routes

| Route | Fits | Tooling | Part cost | Notes |
|---|---|---|---|---|
| Laser-cut flat patterns, hand-rolled, tab-and-slot or spot-welded | Prototype and pilot (1 to 300) | None | $5 to $25 a part from an online laser service [MED] | Design the basket as a rolled band plus a tray with twist tabs. No welding needed for the first units |
| Metal spinning | Pilot (25 to 500) | Mandrel $300 to $800 [LOW] | $4 to $12 [LOW] | Good for the collar and a tray with a lip |
| Deep drawing | Production | $4k to $10k per part [LOW] | $0.30 to $0.80 [LOW] | Basket cup 92 mm x 35 mm needs a 146 mm blank, draw ratio 1.59 (D = sqrt(d^2 + 4dh)), a single draw [HIGH for the formula]. Pierce the band in a second operation or laser-cut it |
| Welded fabrication | Any | Fixtures | Middling | Welds need pickling; crevices trap grease. Prefer drawn parts |
| Metal 3D printing (316L) | 1 to 10 prototypes of the collar and bayonet | None | $40 to $120 from low-cost bureaus [LOW] | Bead-blast and passivate |

**A prototype shortcut worth knowing.** Sanitary "tri-clamp" brewery fittings in the 4 inch size are polished 304 with a tube of 101.6 mm outside diameter, about 97.4 mm bore and a 119 mm flange [MED]. A 4 inch weld ferrule dropped through a 104 mm glass hole, flange resting on a silicone gasket, is an instant food-grade collar. Matching silicone gaskets, mesh "screen gaskets", end caps and clamps are stock items at a few dollars each [MED]. The V1 filter stack (95 mm) fits the bore.

### 5.3 Finish and passivation

- Passivate every formed or welded part to remove free iron from tooling and restore the oxide film (ASTM A967 or AMS 2700; citric or nitric) [HIGH]. Without it, dishwasher rust specks appear at draw marks and weld tint.
- Electropolish the tray, basket and mesh. It deburrs laser-cut slots, lowers emissivity and makes baked oil release more easily [MED].
- Home method for prototypes: degrease, soak in 5 to 10 % citric acid at 50 to 60 °C for 20 to 30 minutes, rinse, air-dry [MED].
- Stainless begins to show straw-coloured heat tint from about 290 to 340 °C [MED]. The tray will not reach that in service. Brown film on it is polymerised oil, not oxide.
- **No aluminium on washable parts.** Dishwasher alkali darkens and pits bare aluminium and strips anodising [HIGH].

---

## 6. Elastomers, adhesives and insulation

Untagged cells are [MED].

| Material | Temperature | Food contact | Use here | Notes |
|---|---|---|---|---|
| **Platinum-cured silicone (VMQ), 50 to 70 Shore A** | 200 °C continuous, 230 °C for limited hours, 250 °C intermittent [MED]. Heat-stabilised grades (iron oxide, cerium) hold 250 °C and above for longer [MED] | 21 CFR 177.2600 [HIGH]; Germany BfR Recommendation XV with LFGB sections 30 and 31 [HIGH]; France has its own stricter silicone order [MED]. EU plastics Reg. 10/2011 does not cover silicones [HIGH] | Rim seal, collar gaskets, puck lip seal, halo ring, button membrane, knob grip | Post-cure 4 h at 200 °C to bring volatiles under 0.5 % [MED]. The cyclic siloxanes D4, D5 and D6 are REACH substances of very high concern above 0.1 % [MED]. Conductivity about 0.2 W/m.K [HIGH]. Expansion about 250 to 300 x 10^-6 /K [MED] |
| Peroxide-cured silicone | Same | Same sections, but leaves cure by-products | Avoid for the food zone | Cheaper; common in low-end lids |
| FKM (Viton) | 200 to 230 °C | Compliant grades exist | None | Expensive, and a fluoropolymer. Keep the product PFAS-free |
| EPDM, NBR, TPE/TPV | 100 to 150 °C | Grades exist | Knob grip at most | Poor with hot oil (EPDM) or heat (NBR, TPE) |
| Food-grade RTV silicone adhesive (one-part, acetoxy cure, e.g. DOWSIL 732 class) | About -60 to +180 °C continuous, 200 °C short-term [MED] | Sold as compliant with 21 CFR 177.2600 [MED] | Bonding the collar into the glass on prototypes; sealing | Cure 24 to 72 h, then bake 2 h at 120 to 150 °C before cooking under it. Releases acetic acid while curing |
| Polyimide (Kapton) tape | 260 °C [MED] | No | Fixing thermocouples, masking | Prototype only |
| Aluminium foil tape, silicone adhesive | 150 to 260 °C [LOW] | No | Trial radiation shields inside the puck | Prototype only |
| Mica sheet; aramid (Nomex) paper | 500 °C+; 220 °C [MED] | No | Barrier under the cell and between fan deck and electronics | Thin, cheap, non-combustible |
| G-10 / G-11 glass-epoxy laminate | 130 to 140 °C; 150 to 170 °C [MED] | No | Flat thermal-break rings and standoffs in prototypes | Conductivity about 0.3 W/m.K. Machine or waterjet, do not laser |
| Melamine foam | about 180 °C [LOW] | No | Acoustic lining on the clean, warm side | Friable; keep it behind a scrim |

**Rim seal specifics.**

- A stretch-on silicone ring grows about 7.8 mm more than a 300 mm glass edge for every 100 K (calculated from the expansion difference). It needs at least 2.6 % pre-stretch to stay tight when hot; specify 4 to 5 % and a U-channel that engages at least 8 mm of glass. [corrected by auditor] The 2.6 % applies to a 100 K rise only. The mismatch is about 0.026 % per K, so 4 to 5 % covers a rise of about 150 to 190 K (rim at about 175 to 215 °C). The 150 to 250 °C gas rim in section 2 needs up to about 6 %. Silicone also loses pre-stress through stress relaxation and compression set at 200 °C and above, so the channel's grip, not the pre-stretch alone, must keep the rim on when hot. Verify by a hot pull-off test after a heat-ageing run.
- Stretch-on rims trap dishwater and grease between silicone and glass. Add drain notches and tell users to pull the rim off occasionally. The alternative, moulding the silicone directly onto primed glass, is cleaner but makes the rim non-replaceable. On gas the rim is a wear part (section 13), so keep it removable.
- Use a hollow or finned step profile. A solid three-step rim weighs 150 to 250 g [LOW]; a two-step hollow one about 100 to 120 g.

**Production joining rule.** No adhesives in the food zone. Clamp the collar mechanically: flanged collar and gasket above the glass, gasket and lock ring (stainless bayonet or PPS-GF40 nut) below.

---

## 7. 3D-printing and quick-turn materials for a prototype above a hot pan

Heat-deflection figures are vendor data-sheet values recalled from memory; the "realistic limit" column is engineering judgement [MED] unless tagged.

| Material | HDT 0.45 / 1.8 MPa, °C | Realistic limit here | Use on PanHalo | Notes |
|---|---|---|---|---|
| PLA | 52 to 60 / about 50 [HIGH] | Fails. Softens in steam | Cold fit-check models only | Annealed "HT" PLA is better but shrinks and warps |
| PETG | about 70 / 63 [MED] | Fails | Cold models, jigs | |
| ABS, ASA | 90 to 100 / 80 to 90 [MED] | 80 °C | Knob and upper cap only | HB flammability |
| PC (filament) | 110 to 140 / 100 to 125 depending on blend [MED] | 100 to 110 °C | Upper shell, light-pipe trials | Needs a heated chamber and dry filament |
| PA12 by MJF or SLS (bureau) | 175 / 95 [MED] (HP PA12); melts at 187 [MED] | 110 to 120 °C unloaded | **Shells, knob, fan deck, scroll.** The best-looking option: dyed black it has the matte, slightly grainy finish of a moulded appliance | $10 to $40 a puck-size part from low-cost bureaus, $40 to $120 from US bureaus [LOW]. HB. Porous: seal or vapour-smooth so grease wipes off. FR grades exist for pilot units [MED] |
| PA12 with glass beads (MJF) | about 173 / 114 to 121 [MED] | 120 to 130 °C | Fan deck | Stiffer, flatter |
| PET-CF (filament, annealed) | about 200 / lower [LOW] | 130 to 150 °C | Hot ring and fan deck on a desktop printer | Easier and drier than nylon; hardened nozzle |
| PA6-CF, "PAHT-CF" | 140 to 215 / 100 to 180 by brand, dry and annealed [LOW] | 130 to 160 °C | Hot ring, fan deck | Must be printed bone dry; absorbs moisture afterwards |
| PPS-CF | about 260 after annealing [LOW] | 180 °C+ | **Hot ring and bayonet; anything touching the collar** | Needs a 310 to 340 °C nozzle and annealing. Inherently V-0 base resin |
| PEI (ULTEM 9085) / PEEK, industrial FDM | 153 at 1.8 MPa (9085) [MED] | 150 °C+ | Hot ring if a university machine is available | Expensive at bureaus |
| High-temperature SLA resin | 220 to 240 / about 100 after thermal post-cure [MED] | 150 °C unloaded; brittle | Small precise hot parts, flow guides | About 2 % elongation. Uncured residue is a skin sensitiser. Never in the food zone |
| 316L by laser powder-bed | n/a | n/a | Collar with bayonet ramps | Passivate |
| CNC from PPS, PEEK or G-11 stock | n/a | 150 to 250 °C | Bayonet ring, standoffs | $40 to $150 a part [LOW] |

**Which printed parts can go where.**

- Above the exhaust slot (cap, knob, button surround): ABS/ASA, PC or PA12.
- Fan deck and lower shell: MJF PA12 (or glass-bead PA12), PET-CF or PA-CF.
- Touching the collar or within sight of the tray: PPS-CF, PEI, machined PPS or G-11. Not PA12.
- Below the glass (basket, tray, mesh, collar underside): metal only. No printed polymer.

**Food-safety caveats for printed parts.**

1. A "food-safe filament" certificate covers the resin, not your print. Layer lines and pores hold grease and bacteria and cannot be cleaned.
2. Brass nozzles can contain lead; colourants and additives are undisclosed.
3. Sintered nylon is porous; resin prints carry unreacted monomer.
4. Coatings sold as food-safe are only as good as their cure, and none is rated for a 200 °C environment.

The working rule: nothing printed anywhere that liquid can run back into the pan. With the glass, stainless and silicone recommended here that costs nothing, because every wetted part is a bought or laser-cut item.

---

## 8. What "food safe" legally requires for a lid

This is engineering guidance, not legal advice.

### 8.1 Is the lid a food-contact article at all?

**EU: yes.** Regulation (EC) No 1935/2004 covers materials and articles that are intended to touch food, already touch food, or "can reasonably be expected to be brought into contact with food or to transfer their constituents to food under normal or foreseeable conditions of use" (Article 1(2)) [HIGH]. A lid whose condensate and splatter run back into the pan is squarely inside the third limb.

**US: treat it as one.** A substance that may reasonably be expected to become a component of food through its intended use is a food additive unless exempt (FD&C Act section 201(s)) [HIGH]. Consumer cookware has long been handled under an informal "housewares exemption" from pre-market clearance [MED], but the product must still not make food injurious, and every major retailer will ask for a test report against the relevant 21 CFR section anyway.

### 8.2 Zones

| Zone | Surfaces | Requirement |
|---|---|---|
| 1. Drip-back | Dome underside, rim seal, collar below the glass, basket, tray, mesh, and the downward face of the cartridge (when the lid is tilted, liquid on the tray can pour into the pan) | Full food-contact compliance |
| 2. Air path, no return | Cartridge interior, fan deck, scroll, exhaust slot | Not food contact. Still: UL 94 V-0 near the cell, no halogenated flame retardant in the hot stream, RoHS and REACH |
| 3. Hand contact | Shell, knob, button | REACH, RoHS, California Prop 65 (BPA, phthalates, lead) [MED] |

### 8.3 What each material needs

| Material | United States | European Union | Germany / France extras | Practical evidence to collect |
|---|---|---|---|---|
| Tempered glass | Nothing specific; lead and cadmium limits bite only on decoration [MED] | 1935/2004 general safety; no specific measure for glass [HIGH] | none | Supplier declaration; lead-free frit statement for the logo |
| 304 stainless | No specific FDA regulation; NSF/ANSI 51 asks for at least 16 % chromium in food zones (commercial equipment) [MED] | 1935/2004; Council of Europe resolution on metals and alloys with specific release limits (for example nickel 0.14 mg/kg) [MED] | Italy and France publish grade lists [LOW] | Mill certificate; one metal-release test on the finished basket |
| Silicone | 21 CFR 177.2600 extraction [HIGH] | 1935/2004 only (not a plastic under 10/2011) [HIGH] | BfR XV; LFGB sensory test for odour and taste transfer; volatile organic matter 0.5 % or less [MED] | "FDA + LFGB" report from the moulder. Ask for LFGB; it is the stricter one |
| PPS, PBT, PP parts in zone 1 | PPS 177.2490, PBT 177.1660, PP 177.1520 [MED]; nylon 177.1500 [HIGH]; phenolic 177.2410 [HIGH] | Reg. (EU) No 10/2011: Union list of monomers and additives, overall migration limit 10 mg/dm2 [HIGH], specific limits, a written declaration of compliance, testing at conditions matching use (for repeat-use articles the third of three successive tests counts) [MED] | none | Buy a named food-contact grade and keep the resin maker's declaration; one migration test on the moulded part |
| Colourants | 21 CFR 178.3297 [MED] | No harmonised list; purity criteria | BfR IX [LOW] | Use the compounder's food-contact black masterbatch |

### 8.4 Regulations that shape material choice

- **Bisphenol A.** Reg. (EU) 2024/3190 prohibits BPA and other hazardous bisphenols in food-contact plastics, coatings, adhesives, rubbers and silicones, with staged transition dates in 2026 to 2028 [MED]. Rules out PC and, in practice, PSU for zone 1. In the US, BPA-based PC is still lawful in cookware [MED]. [corrected by auditor] Auditor recollection (not verified): the general transition period is 18 months from entry into force, which means it ended on about 20 July 2026, before today. The 36-month period covers only certain repeat-use articles, mainly in professional food-production equipment. Treat any BPA-based zone-1 part as already non-compliant for EU sale, not as subject to a future deadline. BPS (and therefore PES) does not appear to be covered by the prohibition as adopted, but it is under review.
- **PFAS.** Several US states restrict intentionally added PFAS in cookware; Minnesota's ban began on 1 January 2025 [MED]. No PTFE coatings, FKM seals or fluorinated filter treatments. "PFAS-free" then becomes a claim the product can make.
- **California AB 1200** requires cookware makers to disclose intentionally added chemicals from designated lists on food-contact surfaces and handles, and restricts "free of" claims [MED]. Glass, stainless and silicone keep the disclosure empty.
- **Dishwasher claims.** In Europe "dishwasher safe" is normally backed by EN 12875-1 with a stated number of cycles (125 to 1,000) [MED].
- **Framework duties in the EU**: good manufacturing practice (Reg. (EC) 2023/2006) and traceability [HIGH].

### 8.5 The prototype rule

Until there are test reports, a prototype that cooks food for anyone other than the builder should have only shop-bought cookware glass, 304 stainless and food-grade silicone in zone 1. That is achievable today with the parts in section 24.

---

## 9. Recommended material for each part

### 9.1 Part-by-part

| Part | Temperature it must take (section 2) | Prototype now | Production | Why |
|---|---|---|---|---|
| Dome | 160 to 180 °C average, 250 °C at a gas rim, cold rinse | Stainless basting dome (mule); flat tempered disc; then factory samples | Tempered soda-lime, 3.2 to 4.0 mm, 105 mm polished hole | Section 3 |
| Rim seal | 150 to 250 °C | The rim from a bought 12 to 12.5 inch universal glass lid, or the lid factory's own rim | Heat-stabilised platinum silicone, 60 to 65 Shore A, black, two-step hollow profile, stretch-on with 4 to 5 % pre-stretch, replaceable | Only elastomer that qualifies; black hides staining |
| Collar and lock ring | 100 to 160 °C | 4 inch tri-clamp ferrule bonded with food-grade RTV; or laser-cut and rolled 304; or printed 316L | Deep-drawn or spun 304, 0.6 to 0.8 mm, passivated; lock ring in 304 or PPS-GF40; silicone L-gaskets both sides of the glass | Section 5 |
| Basket and solid tray | 100 to 215 °C, oil | Laser-cut 304, 0.5 to 0.8 mm, tab-and-slot; or a stainless sink-strainer cup with a solid disc fixed underneath | Deep-drawn 304, 0.4 to 0.5 mm, electropolished; tray with a 5 mm lip (holds 32 mL, calculated) | Radiation shield, drip catch, landing gear |
| Grease mesh | 100 to 200 °C | 304 woven wire cloth, 20 to 30 mesh, two or three layers, or a tri-clamp screen gasket | 304 woven or expanded mesh in a spot-welded frame, electropolished, lifts out | Dishwasher-proof; doubles as a flame barrier in front of the filter |
| Cartridge frame | 60 to 100 °C; 125 °C excursion | Printed PET-CF or PA12 | Food-contact PP with 20 % talc or glass; polyamide or polyurethane adhesive, not EVA; scrim on the lower face | Cheapest resin that holds shape at 100 °C unloaded |
| Hot ring / bayonet (touches the collar) | 110 to 150 °C | PPS-CF print, or machined PPS or G-11 | PPS-GF40, black | HDT, V-0, no moisture growth |
| Fan deck and scroll | 55 to 110 °C | MJF PA12 or PA12-GB, PET-CF | PPS-GF40 (one part with the hot ring) or FR PBT-GF30 | Standard fan plastic; V-0 |
| Lower shell | 60 to 100 °C | MJF PA12 dyed black | FR PBT-GF15 to GF30, textured | Grease- and detergent-proof |
| Upper shell / cap | 45 to 80 °C | MJF PA12 or ASA | FR PBT-GF10 to GF15, fine texture | Same resin family, cleaner surface |
| Knob (holds the cell) | 37 to 60 °C; must keep the cell at 60 °C or below | MJF PA12 with a cast silicone band | FR PBT shell (V-0), thin-wall neck, mica or aramid sheet under the cell, silicone grip ring | Low conductance to the puck; battery-enclosure flammability |
| Light pipe (halo) | 45 to 80 °C | Clear SLA resin or a frosted cast-acrylic ring | A translucent platinum-silicone ring that is also the seal between cap and shell; fallback diffusing FR PC | One part does two jobs; silicone is naturally a good diffuser |
| Gaskets | to 160 °C | Cut from food-grade silicone sheet | Moulded platinum silicone, 50 to 60 Shore A; a thin lip seal between puck and collar | Seal, vibration isolator and thermal break in one |
| Fasteners | to 160 °C | A2 stainless | A2 stainless, none exposed in zone 1 | No plated steel anywhere damp |
| Markings | n/a | n/a | Fired ceramic on glass; laser mark on stainless and PBT | Survives the dishwasher |

### 9.2 Mass budget

| Item | Lean (3.2 mm glass) | Baseline (4.0 mm glass) | Basis |
|---|---|---|---|
| Glass dome | 586 g | 732 g | calculated |
| Silicone rim | 110 g | 180 g | hollow two-step vs solid three-step [LOW] |
| Collar, lock ring, gaskets | 60 g | 70 g | 304 at 0.6 to 0.8 mm [LOW] |
| Basket, tray, mesh | 75 g | 90 g | 304 at 0.4 to 0.5 mm [LOW] |
| Cartridge | 40 g | 60 g | [LOW] |
| Puck (fan, cell 47 g, electronics, shells, knob) | 280 g | 340 g | [LOW] |
| **Total** | **about 1.15 kg** | **about 1.47 kg** | |

For comparison: Oilvent claims 920 g with an open mesh; an ordinary 12 inch glass lid is about 0.9 to 1.1 kg [MED]; a cast-iron lid of that size is about 2.5 kg [MED]. A PPSU dome would bring the lean total to about 0.85 kg and a PMP dome to about 0.75 kg.

### 9.3 Rough cost of the recommended material set at 1,000+ units [LOW]

| Part | Estimate |
|---|---|
| Tempered dome with hole and logo | $2.00 to $4.00 |
| Silicone rim (110 to 180 g) | $1.20 to $2.50 |
| Collar, lock ring, basket, tray, mesh (304, drawn) | $1.50 to $3.00 |
| Gaskets and halo ring | $0.40 to $0.80 |
| PPS-GF40 hot ring and fan deck (about 60 g) | $0.90 to $1.40 |
| FR PBT shells and knob (about 90 g) | $0.80 to $1.30 |
| **Materials and passive parts subtotal** | **about $7 to $13** |

Tooling for this set, single-cavity steel in China [LOW]: glass bending tool $0.5k to $3k; silicone compression tools $4k to $8k; four to five injection tools $18k to $35k (PPS needs corrosion-resistant steel and oil heating); stainless draw and pierce tools $10k to $25k. Total roughly $35k to $70k. None of it is needed for the 25 to 50 unit pilot.


---

# PART B - THERMAL ENVIRONMENT

## 10. Pan and air temperatures

### 10.1 Pan surface temperatures

| Situation | Pan surface, °C | Confidence |
|---|---|---|
| Eggs, pancakes | 120 to 190 | [MED] |
| Bacon | 150 to 190 | [MED] |
| Saute and home stir-fry | 180 to 250 | [MED] |
| Recommended steak or burger sear | 200 to 260 | [MED] |
| Cast iron preheated on high for 5 to 10 minutes | 260 to 320; hot spots 40 to 100 K above that over a gas flame ring | [LOW] |
| Directly under cold food, first seconds | 50 to 100 K below the bare surface, recovering in 30 to 90 s | [LOW] |
| Leidenfrost point (water beads and skates) | about 190 to 230 | [MED] |
| Smoke point of common oils | 190 to 270 (unrefined olive oil and butter at the low end; refined avocado, safflower and ghee at the high end) | [MED] |
| Upper limit for PTFE non-stick | 260 | [MED] |
| Auto-ignition of cooking oil | about 360 to 400 [corrected by auditor: doubtful. Auditor recollection puts auto-ignition of common vegetable oils nearer 400 to 450 °C, flash point near 300 to 330 °C and fire point near 340 to 360 °C. Over a gas flame the fire point, not auto-ignition, is what counts. The 350 °C "fire" design value is reasonable either way] | [LOW] |

**Design values used in this report:** normal 230 °C, hard 260 °C, abuse 290 °C, fire above 350 °C.

**Emissivities** [MED unless tagged]: seasoned cast iron, carbon steel and dark non-stick 0.85 to 0.95; bare polished stainless 0.1 to 0.3; any pan carrying an oil film or fond 0.4 to 0.9 [LOW]; wet food 0.93 to 0.97; glass 0.84 to 0.92; clean stainless tray 0.1 to 0.3; the same tray after baked-on oil 0.6 to 0.85. Calculations use 0.9 for cast iron and 0.45 for an oiled stainless pan.

### 10.2 Air temperature above the pan

| Situation | Gas temperature, °C | Source |
|---|---|---|
| Open pan at 250 °C, 50 to 100 mm above, in the plume | about 60 to 120 | [LOW] estimate; room air is entrained very quickly |
| Under an ordinary closed lid, dry pan at 200 / 230 / 260 / 290 °C | 152 / 178 / 203 / 230 | (model) |
| Under a closed lid with wet food | about 100, saturated | [HIGH] |
| Swept dome, mixed, pan 230 to 260 °C, 3 / 5 / 7.5 L/s | 74 to 85 / 57 to 63 / 47 to 51 | (model) |

---

## 11. Radiation from the pan to objects 50 to 110 mm above it

### 11.1 Emissive power

E = sigma T^4 with sigma = 5.67 x 10^-8 W/m2K4 [HIGH]:

| Pan temperature | 200 °C | 230 °C | 260 °C | 290 °C | 320 °C |
|---|---|---|---|---|---|
| Black-body emission, kW/m2 | 2.84 | 3.63 | 4.58 | 5.70 | 7.02 |
| Peak wavelength, micrometres | 6.1 | 5.8 | 5.4 | 5.2 | 4.9 |

A room at 25 °C radiates 0.45 kW/m2 back. A black 240 mm pan floor at 260 °C therefore emits about 4.58 x 0.045 = 207 W upward. That is as much heat as the exhaust stream carries.

### 11.2 View factor

For a small coaxial disc (the basket tray, radius 46 mm) looking down at the pan floor (radius 120 mm) from height h, the standard parallel-disc formula gives [HIGH for the formula]:

F = 0.5 [ S - sqrt( S^2 - 4 (r2/r1)^2 ) ], with R = r/h and S = 1 + (1 + R2^2) / R1^2

| Height above pan floor, mm | 50 | 65 | 80 | 95 | 110 |
|---|---|---|---|---|---|
| View factor, tray to pan floor | 0.84 | 0.75 | 0.67 | 0.59 | 0.52 |

Moving the tray from 50 to 110 mm cuts the incoming radiation by only 37 %. Height is a weak lever. Shielding is the strong one.

### 11.3 Irradiation at the tray, G = F x emissivity x sigma T^4

| | h = 50 mm | h = 65 mm | h = 80 mm | h = 110 mm |
|---|---|---|---|---|
| Cast iron (0.9) at 230 °C | 2.73 kW/m2 | 2.46 | 2.19 | 1.71 |
| Cast iron at 260 °C | 3.44 | 3.10 | 2.76 | 2.16 |
| Cast iron at 290 °C | 4.29 | 3.86 | 3.44 | 2.69 |
| Oiled stainless (0.45) at 260 °C | 1.72 | 1.55 | 1.38 | 1.08 |

For scale, full sunlight is about 1 kW/m2. The underside of the module sees two to four suns of long-wave infrared, all of which plastics and filter media absorb.

### 11.4 What that does to an unshielded surface

Energy balance on a dark surface (absorptivity 0.9) facing a 260 °C cast-iron pan from 65 mm, G = 3.1 kW/m2:

alpha G = h (T - T_gas) + epsilon sigma T^4

- Fan on (h about 20 W/m2K, gas at 60 °C): T is about 130 °C (calculated).
- Fan off (h about 6 W/m2K, gas at 180 °C): T is about 200 °C (calculated).

Polypropylene melts at 160 to 165 °C [HIGH]. A filter or plastic part with line of sight to the pan is destroyed the first time the fan stops over a hot pan. A flow-through filter face is a partial exception while the fan runs (the air passing through it carries the 15 W away with a rise of under 3 K), but not afterwards.

### 11.5 The tray as a radiation shield

Model tray temperature at 5 L/s and 65 mm:

| Tray condition (absorptivity) | Pan 230 °C | Pan 260 °C | Pan 290 °C |
|---|---|---|---|
| Typical (0.5) | 84 °C | 99 °C | 115 °C |
| Dirty, brown oil film (0.85) | 99 °C | 118 °C | 138 °C |
| Fan off, lid closed, steady (0.5) | 188 °C | 216 °C | 243 °C |

With the tray at 118 °C and the cartridge face at 63 °C, the flux reaching the cartridge is about 0.4 x (1.33 - 0.72) = 0.24 kW/m2 (calculated). The shield cuts the load by a factor of about 13 even when dirty.

[corrected by auditor] The factor of 13 assumes an effective tray-top-to-cartridge exchange factor of 0.4, i.e. a fairly clean upper face. The tray is the drip catch, so its upper face will carry oil too. With both faces dirty (0.85) and a dark cartridge face (0.9) the parallel-plate exchange factor is 1 / (1/0.85 + 1/0.9 - 1) = 0.78, giving about 0.78 x 0.61 = 0.48 kW/m2. Comparing like with like (net absorbed flux on an unshielded 63 °C face is about 0.9 x 3.1 - 0.9 x 0.72 = 2.1 kW/m2), the realistic reduction when the tray is dirty on both faces is about 4 to 5 times, not 13. The tray stays essential. Size the cartridge for about 0.5 kW/m2 of residual radiation, or add the second shield (rule 4), whose value rises when the tray is dirty.

Design rules that follow:

1. The tray is solid, covers the whole projected area of the cartridge, and has no line of sight around its edge from pan to filter.
2. Electropolish it and tell users to wash it. But size everything for absorptivity 0.85.
3. Above 200 °C (fan-off abuse) the oil film on the tray smokes and bakes on. That is a cleaning problem, not a fire problem: ignition needs 350 °C or more.
4. A second thin disc 3 mm above the tray (a second shield) lowers the soak temperature of the cartridge by about 10 K (model, section 16). Worth it only if the cartridge cannot take 85 °C.

---

## 12. Energy balance of the dome: glass and exhaust temperature

### 12.1 Model

Three unknowns solved together: glass temperature, mixed dome-gas temperature (which is the exhaust temperature at the basket), and tray temperature. Equations and all coefficients are in Appendix A. The main assumptions:

| Assumption | Value |
|---|---|
| Pan cavity radiates as a grey body to the glass | apparent emissivity 0.93 (cast iron) or 0.54 (oiled stainless); 90 % of it lands on glass, 10 % on the basket |
| Convection, pan floor to dome gas | 10 W/m2K (sensitivity run at 15) |
| Convection, pan wall to dome gas | 7 W/m2K; wall 50 K cooler than floor (20 K on gas) |
| Glass inside, with air-wash | 13 W/m2K to a film at T_gas - 0.6 (T_gas - T_inlet) |
| Glass inside, make-up at the rim instead | 8 W/m2K to T_gas |
| Glass inside, closed lid | 6 W/m2K |
| Glass outside | natural convection 2.6 dT^0.25 W/m2K (7.5 at 70 K) plus radiation, emissivity 0.88 |
| Pan rim to glass edge through the seal | 0.2 W/K |
| Flow | fan volume flow at exhaust temperature; steam volume is subtracted to get make-up air mass |

### 12.2 Results: induction or electric, make-up air at 25 °C

Each cell: glass / exhaust / tray, °C. (model)

**Bare seasoned cast iron (preheating, or the uncovered part of the pan):**

| Pan | Fan off, lid closed | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|---|
| 200 °C | 103 / 152 / 161 | 76 / 65 / 83 | 74 / 50 / 71 | 73 / 43 / 64 |
| 230 °C | 120 / 178 / 188 | 90 / 74 / 99 | 88 / 57 / 84 | 87 / 47 / 75 |
| 260 °C | 139 / 203 / 216 | 106 / 85 / 117 | 103 / 63 / 99 | 102 / 51 / 88 |
| 290 °C | 158 / 230 / 243 | 123 / 97 / 137 | 120 / 70 / 115 | 118 / 56 / 103 |

**Searing: 40 % of the floor covered by food, 0.25 g/s of steam:**

| Pan | Fan off, lid closed | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|---|
| 230 °C | 103 / 133 / 144 | 81 / 72 / 86 | 78 / 55 / 72 | 77 / 46 / 63 |
| 260 °C | 118 / 147 / 163 | 93 / 80 / 99 | 91 / 60 / 82 | 90 / 49 / 72 |
| 290 °C | 134 / 162 / 183 | 108 / 88 / 112 | 105 / 66 / 93 | 103 / 53 / 82 |

**Oiled stainless pan (emissivity 0.45), bare, 260 °C:** closed 124 / 196 / 174; at 3, 5, 7.5 L/s: 89 / 80 / 91, 87 / 60 / 74, 85 / 49 / 65.

### 12.3 With and without the air-wash film

Bare cast iron, glass / exhaust, °C. (model)

| Pan | Closed lid, no fan | Make-up at the rim, 5 L/s | Air-wash, 5 L/s | Effect of air-wash on glass |
|---|---|---|---|---|
| 230 °C | 120 / 178 | 98 / 53 | 88 / 57 | -10 K |
| 260 °C | 139 / 203 | 115 / 58 | 103 / 63 | -12 K |
| 290 °C | 158 / 230 | 133 / 64 | 120 / 70 | -13 K |

Reading:

- Running the fan at all takes 22 to 25 K off the glass and about 140 K off the gas. That is the big step.
- The air-wash film takes a further 10 to 13 K off the glass and puts it into the exhaust (+4 to 6 K).
- With a weak wall jet (film effectiveness 0.3, h = 10) the benefit shrinks to about 5 K.
- So air-wash is not a glass-cooling feature. At 88 to 120 °C the glass is far above any dew point during a sear with or without it. Air-wash earns its place in start-up and gentle cooking (section 20) and in leak direction (section 13).

### 12.4 Flow needed to hold an exhaust limit

Fan flow in L/s required. (model)

| Case | Limit 70 °C: pan 230 / 260 / 290 | Limit 85 °C | Limit 100 °C |
|---|---|---|---|
| Electric, bare cast iron, inlet 25 °C | 3.4 / 4.2 / 5.0 | 2.4 / 3.0 / 3.7 | 1.7 / 2.3 / 2.8 |
| Electric, bare cast iron, inlet 33 °C (see note) | 4.0 / 5.0 / 6.0 | 2.7 / 3.4 / 4.2 | 1.9 / 2.5 / 3.1 |
| Electric, searing with food, inlet 33 °C | 3.7 / 4.4 / 5.3 | 2.4 / 3.0 / 3.6 | 1.7 / 2.1 / 2.6 |
| Gas, tight rim: inlet 40 °C, 3 % of make-up mass is 250 °C flue gas | 7.0 / 8.6 / 10.2 | 4.1 / 5.1 / 6.1 | 2.7 / 3.5 / 4.3 |
| Gas, typical: inlet 45 °C, 8 % flue gas | 19 / 24 / 28 | 6.7 / 8.3 / 10.0 | 3.8 / 4.8 / 5.9 |
| Gas, poor seal: inlet 45 °C, 20 % flue gas | not reachable | not reachable | 10.5 / 13.4 / 16.4 |

Note on inlet temperature: the air-wash inlet is a gap at glass level, so it swallows the warm boundary layer rising off the outside of the dome. The dome sheds about 46 W by convection from its top; if all of it went into 5 L/s of make-up air the inlet would be 8 K above the room (calculated). Hence the 33 °C rows.

Reading:

- On induction and electric, "normal" (5 L/s) holds 57 to 70 °C up to a 290 °C pan. "Low" (3 L/s) gives 74 to 97 °C during a hard sear. Low is a mode for gentle cooking; the temperature sensor must override it when the exhaust climbs.
- If internal mixing is stronger than assumed (pan-floor h of 15), the 5 L/s figures rise by about 8 to 13 K (74 °C at a 260 °C pan).
- On gas the 70 °C target is not realistic at 3 to 7.5 L/s. Plan on 80 to 100 °C.
- These are steady-state values. The glass has a thermal time constant of about 4 to 5 minutes (492 to 615 J/K against roughly 2 W/K of total loss, calculated), so in an 8 minute cook from a cold lid the glass is still approaching the figures in 12.2. The exhaust responds in seconds.
- At 5 L/s and a 260 °C pan the exhaust carries about 200 W. The pan's top-side loss falls from about 400 W in the open (237 W radiation, 163 W convection) to about 262 W under the dome (128 W to the glass, 134 W to the gas). The pan runs hotter under the dome.

### 12.5 The caveat the lumped model cannot see

The basket intake sits on the axis, directly over the hottest part of the pan, where the buoyant plume rises. It may ingest gas hotter than the mixed mean, especially at low flow. The CFD workstream and a thermocouple at the cartridge face will settle this. If the plume core is the problem, a slightly larger tray that forces the intake flow to come in sideways from the cooler periphery is the fix.

---

## 13. Gas, electric and induction

### 13.1 What differs

| | Induction | Radiant or coil electric | Gas |
|---|---|---|---|
| Share of input that heats the pan | 84 to 90 % [MED] | 70 to 77 % [MED] | 32 to 40 % [MED] |
| Heat released around the pan | Almost none | Radiant spill if the pan is smaller than the element | 60 to 68 % of the burner input: 1.6 to 3.5 kW from a 2.6 to 5.3 kW burner on high |
| Gas temperature at the lid rim | 30 to 50 °C [LOW] | 40 to 80 °C [LOW] | 150 to 300 °C on high with a matched pan; flame itself with a small pan on a big burner [LOW] |
| Make-up air at the module | Room + 5 to 10 K (model) | Room + 5 to 15 K [LOW] | Unknown: room + 15 to 60 K [LOW] |
| After switch-off | Pan cools freely | Hob keeps feeding the pan for 5 to 10 minutes | Pan cools freely |
| Special hazard | An empty thin pan can pass 300 °C in 2 to 3 minutes on a 1.8 to 3.7 kW zone [LOW] | none | Seal overheating; flue gas ingestion; combustion gases that no filter removes |
| Exhaust at 5 L/s, pan 260 °C (model; the radiant column is an estimate [LOW]) | 63 to 70 °C | 65 to 75 °C | 85 to 120 °C |
| Glass average at 5 L/s, pan 260 °C (model; radiant column [LOW]) | 103 to 106 °C | about 105 to 110 °C | 122 to 128 °C |

### 13.2 Flue gas and the overhanging rim

Order-of-magnitude reasoning [LOW throughout; measure it]:

- A 3 kW (about 10,000 BTU/h) burner at 40 % efficiency sends 1.8 kW past the pan. Methane needs 17.2 kg of air per kg [HIGH]; at 3 kW the fuel flow is 0.06 g/s (50 MJ/kg). With total air about 2.5 times stoichiometric by the pan edge the flue stream is about 2.6 g/s, and 1.5 kW in 2.6 g/s is a rise of roughly 500 K.
- So the gas turning the corner of a pan that just covers the flame is at several hundred °C. Under a 12 inch pan it travels further, gives up more heat and entrains more air: perhaps 300 to 450 °C at the edge on high and 150 to 300 °C by the time it has climbed the 50 mm wall.
- A universal lid overhangs the pan. The underside of that overhang, which is silicone, stagnates this flow.
- Food-grade silicone rims are sold as heat-resistant to about 230 °C (446 °F), sometimes only 180 to 200 °C, and every such lid carries the same warnings: keep the flame under the pan base, no broiler, no direct flame on the rim [MED]. Owner complaints of browned and stiffened rims on gas are common [MED].
- The glass itself is fine: 250 °C is within its rating and stress relaxation needs hundreds of hours above 300 °C.

Consequences:

1. On gas at high flame the seal operates at or beyond its rating. Use a heat-stabilised grade, make it a cheap replaceable part, and say so.
2. State the gas rating exactly: 10 to 12.5 inch pans on gas; flame must stay under the pan base. An 8 inch pan under a 320 mm lid on a large gas burner puts 60 mm of silicone directly in the flame path. Either exclude that case on gas or offer a smaller dome later.
3. Alternative to test in parallel: a thin 304 band under the outer step of the rim as a flame shield. It adds about 90 g and a part. Decide after the gas test in section 17.4.

### 13.3 Flue gas drawn in through the rim

The dome is held below room pressure so that leaks flow inward. On gas, "inward" at the rim means flue gas. Leak flow through a gap of height g around the 0.88 m rim is Q = Cd A sqrt(2 dp / rho) with Cd about 0.65.

| Dome under-pressure | Leak of room-temperature air: gap 0.1 / 0.3 / 0.75 mm | Two cast-iron pour spouts (120 mm2) | Air-wash slot jet velocity |
|---|---|---|---|
| 2 Pa | 0.11 / 0.32 / 0.79 L/s | 0.14 L/s | 1.5 m/s |
| 5 Pa | 0.17 / 0.50 / 1.25 L/s | 0.23 L/s | 2.3 m/s |
| 10 Pa | 0.24 / 0.71 / 1.76 L/s | 0.32 L/s | 3.3 m/s |
| 15 Pa | 0.29 / 0.86 / 2.16 L/s | 0.39 L/s | 4.0 m/s |

If what is outside the gap is 250 °C flue gas, the effect on a 5 L/s exhaust is (calculated):

| Under-pressure | Gap 0.1 mm | Gap 0.3 mm | Gap 0.75 mm |
|---|---|---|---|
| 2 Pa | +4 K | +13 K | +33 K |
| 5 Pa | +7 K | +21 K | +52 K |
| 10 Pa | +10 K | +29 K | +73 K |
| 15 Pa | +12 K | +36 K | +90 K |

For comparison, buoyancy of the hot gas inside the dome is worth only 0.07 to 0.47 Pa (gas at 60 to 200 °C over 60 to 110 mm, calculated). A couple of pascals is enough to keep every leak inward. More than that buys jet velocity for the air-wash at the price of flue-gas ingestion.

[corrected by auditor] The orifice law (Q proportional to the square root of dp) is an upper bound for gaps this narrow. At 0.1 to 0.3 mm and about 2 m/s the Reynolds number in the gap is under about 100, so flow through a seal land of 3 to 10 mm is largely laminar: Q = g^3 dp L_rim / (12 mu L). For a 0.3 mm gap, a 3 mm land and 15 Pa this gives about 0.55 L/s (orifice law 0.86). For a 0.1 mm gap it gives about 0.02 L/s (orifice law 0.29). Leak flow in this regime is roughly linear in dp, so cutting from 15 to 3 Pa reduces flue ingestion about five-fold, not about two-fold. The direction of the recommendation is unchanged and stronger. The absolute temperature rises in the table above are worst-case values. Measure dome pressure against the shadow-gap temperature on gas (T3).

**Recommendation:** design for 3 to 6 Pa of dome under-pressure in normal mode (slot jet about 1.8 to 2.5 m/s), not 5 to 15 Pa. Make the rim seal a continuous soft lip. Accept the pour-spout leak; it is small.

### 13.4 Where the make-up air comes from on gas

With a lid in place the flue gas rises as a ring around the rim. That ring entrains air from inside as well as outside, so air above the dome tends to flow down the axis and outward along the glass. The module probably sits in descending room air rather than in the plume [LOW]. But the hot dome surface drives its own boundary layer up-slope toward the module, and nobody has measured which wins. The gas rows in section 12.4 show the stakes: 40 °C or 60 °C at the inlet decides whether the fan sees 85 °C or 120 °C.

Measure the air temperature at the shadow gap on a gas hob in the first week of testing. Keep a variant in CAD that draws make-up air from the top of the puck, around the knob neck, down a jacket inside the shell and into the annulus. That route gives cooler air, cools the shell and the cell on the way, and is quieter. Its cost is 4 to 6 mm of puck diameter.

### 13.5 What the product must not claim on gas

Filters do not remove carbon monoxide or carbon dioxide and cannot be relied on for nitrogen dioxide. A 3 kW burner also makes about 0.135 g/s of water vapour by itself (2.25 kg of water per kg of methane [HIGH]). Keep "use normal ventilation with gas" in the instructions.

---

## 14. Component temperature limits

| Component | Limit | Confidence | Consequence for PanHalo |
|---|---|---|---|
| Small brushless DC fan or blower, ball bearing | Operating -10 to +70 °C typical; some series are rated to 85 °C | [HIGH] / [MED] | Fine on induction at 5 L/s and up. Out of rating on gas and at low flow. Specify an 85 °C part or cool the motor (section 17.1) |
| Bearing grease life | Roughly halves for every 10 to 15 K | [MED] | A 50,000 h (at 40 °C) fan has on the order of 1,000 to 6,000 h at 85 to 95 °C (50,000 / 2^(50/10) to 50,000 / 2^(50/15)). The product needs about 200 to 500 h in its life (150 cooks a year x 15 minutes x 5 to 10 years), so life is not the problem. Rating and warranty are |
| Sleeve bearings | Shorter life hot and with a vertical shaft | [MED] | Our shaft is vertical. Ball bearings only |
| Fan housing and impeller (PBT-GF30) | Structurally fine above 120 °C | [MED] | The plastic is not the limit; bearings and electronics are |
| Fan driver ICs, Hall sensors | 85 to 125 °C by part | [MED] | Check the fan maker's rating basis |
| Li-ion cell (NMC or NCA 18650) | Charge 0 to 45 °C; discharge -20 to 60 °C; store below 60 °C | [HIGH] | Cell must stay at 45 °C or below to charge, 60 °C or below in use |
| Li-ion transport qualification | UN 38.3 thermal test cycles cells between 72 °C and -40 °C | [MED] | 70 °C is a defensible "must never exceed" for foreseeable misuse |
| Li-ion abuse test | Cell standards include a 130 °C oven test without fire | [MED] | Margin between misuse (70 °C) and hazard is large for an idle cell. Charging while hot is the dangerous case; block it |
| Li-ion ageing | Capacity fade roughly doubles per 10 K above 30 to 40 °C | [MED] | Every 10 K kept off the cell is service life |
| LiFePO4 cell | Similar operating window; much higher thermal-runaway onset; roughly half the energy of an NMC cell of the same size | [MED] | A safety-margin option for the battery workstream |
| Melt-blown polypropylene media | Melts 160 to 165 °C [HIGH]; shrinks above about 100 to 110 °C [LOW]; electret charge decays with heat above 70 to 80 °C and with oily aerosol [MED] | mixed | Poor fit for hot oily fumes. If used, it must be mechanically efficient without its charge |
| EVA hot-melt (pleat spacers, frame bond) | Softens 60 to 90 °C | [MED] | Do not use |
| Polyamide or polyolefin hot-melt; polyurethane potting | Hold to about 110 to 140 °C | [LOW] | Use these |
| PET and glass-fibre media | 120 to 150 °C (binder-limited) | [LOW] | Preferred for the particulate stage on thermal grounds. Enclose glass fibre between scrims in a food appliance |
| Activated carbon | Undamaged to 150 °C+; adsorption capacity falls as it warms; releases stored odour when heated; clean carbon ignites at about 350 to 450 °C, lower when impregnated or oily | [MED] / [LOW] | Keep the cartridge cool after cooking or it "burps" smell |
| FR-4 circuit board | Glass transition 130 to 140 °C | [MED] | Fine in the cap |
| Platinum silicone | 200 °C continuous, 230 °C limited | [MED] | Rim on gas is the stress case |
| Tempered soda-lime glass | 250 °C; 200 K thermal shock | [MED] | Fine |

### 14.1 Oil-loaded filter media and self-heating

Unsaturated oils oxidise exothermically when spread over a large surface and kept warm. This is the oily-rag mechanism, and it is documented for vegetable oil on laundered kitchen towels [MED]. A filter loaded with cooking-oil aerosol and then held at 85 to 125 °C with no airflow is the same recipe in miniature. The quantities here are small and the cartridge is thin, both of which help, but nobody should assume it away.

Design rules:

1. The washable stainless mesh must take most of the grease mass so the fine stage and carbon hold little oil.
2. Keep the cartridge thin (25 mm or less) and in contact with metal so heat can leave.
3. Keep it below about 85 °C after cooking (shield, isolated mount, run-on).
4. Count cooks and force replacement before heavy loading.
5. Test it: load a cartridge with 10 to 20 g of used canola or soybean oil, hold it in an oven at 140 °C for several hours with a thermocouple in the centre, and look for the core rising above the oven. This is a scaled-down version of the UN N.4 self-heating test [MED].

---

## 15. Touch-temperature limits

| Standard | Situation | Metal | Glass or ceramic | Plastic, rubber | Confidence |
|---|---|---|---|---|---|
| UL 1026 and sibling UL appliance standards (25 °C room) | Handle or knob grasped to lift or hold | 55 °C | | 75 °C | [MED] |
| | Knob touched but not grasped | 60 °C | | 85 °C | [MED] |
| | Surface subject to casual contact | 70 °C | | 95 °C | [MED] |
| IEC / EN 60335-1, Table 3 (temperature rise) | Handles held for short periods | 35 K | 45 K | 60 K | [MED] |
| | Handles held continuously | 30 K | 40 K | 50 K | [MED] |
| EN 12983-1 (cookware) | Handles and knobs after the heating test | 55 °C | | 70 °C (wood 89 °C) | [LOW] |
| ISO 13732-1 | Burn threshold for contact of 1 min / 10 min / 8 h, any material | 51 / 48 / 43 °C | | | [MED] |

Applied to PanHalo:

- **Knob.** It is grasped to lift a 1.2 kg lid, so the strictest row applies: 55 °C if metal, 70 to 75 °C if plastic. Model: 30 to 37 °C in use, 43 to 46 °C after an hour of fan-off abuse, about 59 °C in the gas abuse case. A plastic or silicone grip passes everywhere. A bare stainless knob would fail in gas abuse. No metal on the grip.
- **Shell.** Casual contact: 85 to 95 °C for plastic, 60 to 70 °C for metal. Model: 40 to 60 °C in use, up to 80 °C in gas abuse. Plastic passes. A metal shell would not, which is one more reason against a brushed-metal body.
- **Glass.** 88 to 160 °C. It is a cooking surface, as on any lid, and is treated as such by the standards.
- **Exhaust air.** 57 to 100 °C and humid. Aim it radially outward below knob level so the hand reaching for the knob does not pass through it.

---

## 16. Heat soak, fan-off abuse and protecting the cell

### 16.1 Model

Eight lumped nodes integrated in time: pan, hob (when it has residual heat), glass, basket and collar, cartridge, puck lower (fan deck and fan), puck upper (cap), knob with cell. Dome gas is a quasi-steady node. Full parameter list in Appendix A. The two that matter:

- **Mount conductance** between the stainless collar and the puck. A flat silicone gasket 8 mm wide and 1.5 mm thick around the full ring gives k A / L = 0.2 x (0.33 x 0.008) / 0.0015 = 0.35 W/K. Three PPS lugs (0.005 W/K), a thin silicone lip seal (0.025), a 3 mm air gap (0.03) and radiation (0.008) together give about 0.07 W/K. The model uses 0.30 ("clamped") and 0.06 ("isolated").
- **Neck conductance** between cap and knob: a 2 mm plastic wall (0.010 W/K) plus two 22 AWG copper wires (0.009 W/K) plus air, about 0.025 W/K in total. Note that the wires conduct as much as the plastic.

### 16.2 Results

Peak temperatures, °C, and when they occur. (model)

**Burner off, lid left on, fan stopped at t = 0. Start: 260 °C pan, glass 103, basket 99, cartridge 65, fan deck 55, cap 45, cell 35.**

| Case | Glass | Basket | Cartridge | Fan deck | Cap | Cell |
|---|---|---|---|---|---|---|
| Cast iron 12 inch (1,730 J/K), clamped mount | 115 at 2 min | 104 | 79 at 15 min | **75 at 11 min** | 51 | 37 |
| Cast iron, isolated mount | 115 | 124 | 83 at 14 min | **61 at 12 min** | 48 | 37 |
| Cast iron, isolated, dirty tray | 115 | 131 | 85 | 62 | 48 | 37 |
| Cast iron, isolated, clean tray plus second shield | 115 | 120 | 74 | 60 | 48 | 37 |
| Radiant electric hob still hot, isolated | 123 | 133 | 86 | 63 | 49 | 38 |
| Radiant electric hob still hot, clamped | 123 | 110 | 82 | 78 | 52 | 38 |
| Light tri-ply pan (800 J/K), isolated | 110 | 116 | 76 at 10 min | 58 | 47 | 36 |

In these runs the cast-iron pan falls from 260 °C to about 190 °C in 5 minutes, 147 °C in 10 and 99 °C in 20.

**Burner left on, fan off for 60 minutes (flat battery, or the user never switched on). Values after 60 minutes:**

| Case | Glass | Basket | Cartridge | Fan deck | Cap | Cell |
|---|---|---|---|---|---|---|
| Pan held at 230 °C, clamped mount | 122 | 135 | 122 | **108** | 67 | 45 |
| Pan held at 230 °C, isolated mount | 123 | 151 | 123 | **83** | 59 | 43 |
| Same, short stiff neck (0.06 W/K) | 123 | 150 | 123 | 83 | 58 | 46 |
| Pan held at 180 °C, isolated | 94 | 114 | 95 | 67 | 49 | 38 |
| Pan at 230 °C, isolated, hot surroundings as on gas | 123 | 154 | 131 | 99 | 80 | **59** |

[corrected by auditor] Two cautions on these abuse figures. (1) After 60 minutes the basket should be near steady state, yet the 135 to 154 °C here is 35 to 50 K below the 188 °C steady-state tray of the dome balance for a closed lid over a 230 °C pan (section 11.5). The two models disagree. Until the disagreement is resolved, treat cartridge abuse temperatures as possibly 10 to 25 K higher than shown. (2) The node model has no natural-draft path through the puck. With the fan stopped, dome gas at 150 to 200 °C and 0.1 to 0.5 Pa of stack pressure can push on the order of 0.02 to 0.05 L/s through the cartridge and fan. That carries 3 to 8 W, comparable to the conductive paths into the cartridge (about 5 W). Either add a gravity flap or check valve, or include this flow in the model and in test T6.

**Cold module placed on a 290 °C pan, fan never started, burner off:** glass 100 °C at 6 minutes, cartridge 60 °C, fan deck 45 °C, cell 31 °C.

### 16.3 Reading

1. **A normal heat soak is survivable without any fan run-on, provided the mount is a thermal break.** Fan deck 61 °C, cartridge 83 to 86 °C, cell 37 °C. With a plain clamped mount the fan deck reaches 75 to 78 °C, above the 70 °C that typical small fans are rated for [MED].
2. **The mount is the lever.** Isolating it takes 14 K off the fan deck in a soak and 25 K in sustained abuse.
3. **The knob is the right home for the cell.** It never passed 46 °C in any electric case. Only the combination of fan off, burner on, an hour, and gas-hot surroundings brings it to about 60 °C.
4. **Fan off with the burner on is the case that hurts.** Cartridge at 120 to 130 °C (polypropylene media shrink, hot-melt creeps, carbon releases odour), fan at 83 to 108 °C unpowered. Nothing dangerous, but the filter may be ruined.
5. **There is a wetter version of the same abuse.** Simmering under the lid with the fan off sends 100 °C steam up through the cartridge and fan and out of the exhaust. At 0.2 g/s the steam carries 450 W of latent heat, enough to bring the puck interior to about 95 °C in under a minute (calculated from about 300 J/K of thermal mass). The parts survive; they get soaked.

### 16.4 Protecting the cell and the module

In order of importance:

1. **Guardian wake-up.** The controller sleeps at microamps and samples the exhaust-path thermistor every 10 to 30 s. Above about 50 °C with the fan off, it starts the fan on low by itself. This removes cases 4 and 5 whenever there is charge in the cell. If the cell is flat it is at low state of charge, which is when a lithium cell is most tolerant of heat.
2. **Thermal-break mount**, 0.07 W/K or less: three lugs, a lip seal, an air gap, no metal-to-plastic clamping.
3. **Cell at the top of the knob**, on a thin-walled neck, with thin wires (26 AWG is plenty for 1.5 A over 30 mm) and a mica or aramid sheet beneath it.
4. **Charge inhibit above 45 °C** at the cell thermistor. Charger ICs with a thermistor input and a JEITA profile do this without firmware.
5. **Discharge limit:** warn at 60 °C; stop at 70 °C. Note the conflict: stopping the fan makes the module hotter. So the fan is the last load to be shed, and the stop exists to protect a cell that is already beyond help from airflow.
6. **A resettable thermal cut-off on the cell** (the bimetal "mini-breaker" type made for lithium packs, tripping at 72 to 90 °C [MED]) as hardware backup behind the firmware.
7. **A one-shot thermal fuse on the fan deck**, about 115 to 130 °C, in the battery line. It opens only when the module has been cooked or there is a fire.
8. **Run-on.** After cooking, keep 3 L/s until the exhaust thermistor reads under 45 °C, 10 minutes at most. 1.5 W for 10 minutes is 0.25 Wh, 2.5 % of a 10 Wh cell. In a normal soak this lowers the cartridge peak from about 85 °C to under 70 °C. It is a refinement. The guardian is the necessity.
9. **Twist-off puck as a feature.** For simmering, braising or oven use (within the rim's temperature rating), the user removes the puck and drops a stainless or silicone cap into the collar. Glass, collar and rim are then just a good universal lid. This turns the worst abuse case into a second use.

---

## 17. Thermal design tactics, control logic and test plan

### 17.1 Tactics, ranked by effect per dollar

| # | Tactic | Effect (model unless tagged) | Cost |
|---|---|---|---|
| 1 | Solid stainless tray between pan and cartridge, no line of sight | Cuts radiant load on the filter about 13 times; without it the filter face reaches about 200 °C when the fan stops | Already in the architecture |
| 2 | Thermal-break mount, 0.07 W/K or less | -14 K on the fan deck in a soak, -25 K in abuse | Geometry only |
| 3 | Guardian auto-start and temperature-led speed | Removes the fan-off abuse cases | Firmware and one thermistor |
| 4 | Fan and cartridge rated for 85 °C continuous, 100 °C excursions | Makes gas use legitimate | Part selection; possibly $0.50 to $2 [LOW] |
| 5 | Dome under-pressure 3 to 6 Pa and a continuous lip seal | Halves flue ingestion compared with 15 Pa | Slot sizing |
| 6 | Cell in the knob on a thin neck, thin wires, mica sheet | Cell at 46 °C or below in electric abuse | Cents |
| 7 | Bleed-cooled motor pocket: put the motor above the impeller back-plate in a pocket fed by about 0.15 L/s of room air that then joins the exhaust | 0.15 L/s x 1.18 g/L x 1006 J/kgK x 15 K = 2.7 W of cooling (calculated), enough for 1 to 2 W of motor loss, with the motor never seeing the exhaust temperature | A few holes. This is how halogen-oven and air-fryer heads keep a motor alive above 250 °C air [MED] |
| 8 | Make-up air routed as a fresh-air jacket past the collar, or taken from the top of the puck | Cooler collar and shell; cooler inlet on gas [LOW] | 4 to 6 mm of diameter |
| 9 | Run-on to 45 °C | Cartridge peak under 70 °C; drier filter | 0.25 Wh per cook |
| 10 | Electropolished tray; optional second shield | -10 K on the soaking cartridge | $0.10 to $0.30 [LOW] |
| 11 | Heat-stabilised, replaceable rim; optional stainless flame band | Service life on gas | $0.20 to $1 [LOW] |
| 12 | Preheat with the lid on (user habit, prompted by the light ring) | Glass at 50 to 60 °C before food goes in: no start-up fog, a dry and warm filter path, and the oil smoke from preheating is captured | Free |

### 17.2 Suggested sensing and control thresholds

For the controls engineer to refine and to put through a failure-mode review.

| Signal | Threshold | Action |
|---|---|---|
| Exhaust thermistor (at fan inlet), fan off | above 50 °C | Guardian: start on low |
| Exhaust thermistor, fan on | 55 / 65 / 75 °C | Step to normal / boost / boost with amber light |
| Exhaust thermistor | above 90 °C for 20 s | Red light and beep: "too hot, lower the heat"; stay on boost |
| Exhaust thermistor | above 120 °C, or rising faster than about 5 K/s | Treat as fire or flame ingestion: fan off, alarm. A starved dome smothers a pan fire; a fan feeding it air does the opposite. The stainless mesh ahead of the filter acts as a flame barrier in the meantime |
| Cartridge-zone temperature history | above 100 °C for 5 minutes | Flag "replace filter" |
| Cell thermistor | above 45 °C | No charging |
| Cell thermistor | above 60 °C / 70 °C | Warn / shut down |
| After the user stops | exhaust under 45 °C or 10 minutes | End run-on |
| Light ring during preheat | estimated glass above 50 °C (from time and exhaust temperature) | "Ready to sear" |

[corrected by auditor] These thresholds conflict with this report's own gas predictions. Sections 12.4 and 13.1 put normal gas exhaust at 80 to 120 °C at 5 L/s. On gas, the 90 °C alarm would then sound in ordinary use, and the 120 °C "fire, fan off" rule would trip during normal hard searing. Stopping the fan also creates the fan-off abuse case of section 16, which the guardian (above 50 °C, fan off) would immediately try to reverse, so the two rules can oscillate. Also, a lid placed on a hot pan gives a fast exhaust rise, so the 5 K/s rate trigger needs debouncing. Before firmware is written: (a) set the fire trip from measured gas data (T3), well above the gas operating band, and base it on rate plus level, or on an optical or flame signature, rather than level alone; (b) make the fire state latching, with guardian auto-start inhibited until the user acknowledges it; (c) put this interaction into the failure-mode review.

### 17.3 Instrumentation to buy

- Multi-channel K-type thermocouple logger, 4 to 8 channels. $40 to $130 [MED].
- Fine-gauge (30 to 36 AWG) glass-braid K-type thermocouples, ten or more. $2 to $6 each [MED].
- Polyimide tape and thermal paste for surface junctions.
- Infrared thermometer with adjustable emissivity (0.95 for seasoned iron; put a spot of high-temperature black paint on stainless). $20 to $40 [MED].
- Digital humidity and temperature sensor breakout rated to 100 °C or more (Sensirion SHT3x or SHT4x class [MED]) at the exhaust. $6 to $15 [MED].
- 0.1 g kitchen scale, 5 kg capacity. $15 to $25 [MED].
- A differential-pressure sensor that resolves well under 1 Pa (Sensirion SDP810-125Pa class [MED]) or an inclined water manometer, for the dome under-pressure. $25 to $45 [LOW].

### 17.4 Thermal test matrix and limits

Thermocouple positions: pan floor (infrared), pan rim, silicone rim underside, glass at mid-radius outside, glass at the hole, air at the shadow gap (make-up air), tray underside, cartridge inlet face, fan inlet air, fan motor hub, lower shell inside, cap inside, cell surface, knob surface, room.

| Test | Hob | Pan | Procedure | Pass limits |
|---|---|---|---|---|
| T1 preheat | Induction | 12 inch cast iron | Lid on, 5 L/s, heat to 290 °C, hold 10 min | Exhaust 75 °C or below; glass 130 °C or below; cell 40 °C or below |
| T2 low-flow sear | Induction | Cast iron, 260 °C | 3 L/s forced, two steaks | Confirms the need for auto-speed; record the exhaust |
| T3 gas, matched pan | Gas, largest burner, high | 12 inch cast iron | 5 and 7.5 L/s for 15 min | Exhaust at or below the fan rating; rim seal 230 °C or below; shadow-gap air recorded; cell 45 °C or below |
| T4 gas, small pan | Gas, largest burner | 8 and 10 inch | 5 L/s for 10 min | Rim seal temperature decides the gas rating |
| T5 soak | Induction and radiant | Cast iron, 260 °C | Stop fan, burner off, lid on, log 40 min | Fan deck 70 °C or below; cartridge 90 °C or below; cell 45 °C or below |
| T6 abuse, dry | Gas or radiant | Cast iron held at 230 °C | Fan disabled for 60 min | Cell 70 °C or below; knob surface 70 °C or below; no deformation; record cartridge |
| T7 abuse, wet | Any | 1 litre of water at a boil | Fan disabled for 30 min | No water reaching electronics; fan restarts and runs after drying |
| T8 guardian | Any | Any | Lid on a heating pan with the fan off | Starts by itself before the fan deck reaches 60 °C |
| T9 thermal shock | n/a | n/a | Lid from a 290 °C pan (fan off, 10 min) straight under a cold tap, five times | No fracture (glass only; never with a plastic or annealed prototype dome) |
| T10 oily cartridge | Oven | n/a | Section 14.1 | No self-heating |

---

# PART C - DOES FOOD STILL SEAR UNDER THE DOME?

## 18. What food science says

### 18.1 What browning needs

- Maillard browning is slow below about 120 °C and fast from about 140 °C upward [MED]. A wet surface cannot exceed the boiling point of water [HIGH]. So a surface browns only after it has dried.
- In a pan, the browning face is the one pressed against metal and oil at 200 °C or more. The contact heat flux is of the order of 10 to 40 kW/m2 in the first seconds [LOW]. Water leaves that interface sideways as steam through the oil. The air above the pan has almost no influence on it.
- What the air above the pan does control:
  1. Whether water vapour leaves or comes back as condensate.
  2. Whether the top face of the food stays dry before and after the flip.
  3. Whether liquid pools. Pooling pins the pan at 100 °C, which is "steaming instead of searing". It happens when food releases water faster than the burner can boil it off. That limit is set by burner power (section 19), not by the air, provided the vapour can get away.

### 18.2 What an ordinary lid does

1. The space fills with steam. The dew point under the lid goes to 95 to 100 °C.
2. The lid sits at 90 to 100 °C and loses 70 to 84 W to the room (natural convection plus radiation from 0.073 m2, calculated). That heat comes from condensing steam: 70 to 84 W / 2,257 J/g = 1.9 to 2.2 g per minute, **15 to 18 g in an 8 minute cook**, all of which drips back. Each gram needs 2,257 J to boil off again and spits when it lands on hot oil.
3. Steam condenses on the cold top face of raw food at a rate limited only by heat transfer. With an effective coefficient of about 100 W/m2K [LOW] on a 120 cm2 steak 70 K below the steam: about 84 W, or 2 g of water a minute, deposited on the face that is about to be seared. That is the grey, wet, half-cooked top that lids produce.
4. A crust that has already formed re-wets.

[corrected by auditor] Treat 15 to 18 g as an upper bound for a hard sear. It assumes all of the lid's 70 to 84 W loss is supplied by condensation. Over a 230 to 260 °C pan the glass also receives roughly 100 to 130 W of radiation from the pan (section 12.4), and this report's own closed-lid sear runs (section 12.2) put the glass at 103 to 118 °C, above the 100 °C dew point. At steady state on high heat, most condensate forms during the first minutes while the glass warms, and on cooler areas such as the rim. The full figure applies to moderate heat and to wet loads. The comparison with the swept dome holds qualitatively; measure the real drip mass in arm C of the sear test.

A lid with a 5 mm steam vent changes none of this. At 1 m/s the hole passes 0.02 L/s, or 0.012 g/s of steam, about 5 % of what a searing pan generates (calculated).

### 18.3 Why a swept dome is a different thing

| | Open pan | Swept dome, 5 L/s | Ordinary lid |
|---|---|---|---|
| Air passing over the food | Natural plume, roughly 10 to 14 L/s through the pan mouth (R01 estimate) [LOW] | 5 L/s: the 4.4 L of free volume is replaced 68 times a minute (41 at 3 L/s, 103 at 7.5 L/s) | Almost none |
| Dew point around the food | 14 °C in the room; perhaps 25 to 35 °C inside the plume [LOW] | 31 to 47 °C for 0.1 to 0.3 g/s (section 20) | 95 to 100 °C |
| Evaporation driving force from a 100 °C wet surface, relative to open pan | 1.00 | 0.91 to 0.97 | about 0.17, falling to zero |
| Same, from an 80 °C surface | 1.00 | 0.80 to 0.94 | negative: steam condenses on it |
| Same, from a 60 °C surface | 1.00 | 0.51 to 0.84 | negative |
| Condensate returned to the pan in 8 minutes | none | none once the glass is above the dew point | 15 to 18 g |
| Heat leaving the top of a 260 °C pan | about 400 W | about 262 W | less still |

Driving force is (p_sat(T_surface) - p_vapour,bulk) / (p_sat(T_surface) - p_vapour,room), calculated with the Buck saturation formula. The swept dome keeps 80 to 97 % of the open-pan drying potential on hot wet surfaces (80 to 100 °C). The lid keeps none.

### 18.4 Evidence and analogies

- **Splatter screens.** Test-kitchen reviews judge mesh screens on splatter and visibility and do not report a browning penalty, while the same sources tell cooks not to cover a pan they want to sear in [MED]. A mesh lets the plume through. The dome at 5 L/s passes a third to a half of the natural plume flow.
- **The lid slid aside.** 5 L/s at buoyant velocities of 0.3 to 0.5 m/s is the flow through 100 to 170 cm2 of free opening (calculated). On a 280 mm pan mouth that is a lid pushed 4 to 6 cm off-centre, a trick cooks already use to keep a sear while cutting splatter.
- **Air fryers, convection and combi ovens.** They brown food in a chamber that mostly recirculates, with a small exhaust and a high dew point in the first minutes of a wet load [LOW]. Browning proceeds because the heat source is far above 100 °C and the surface dries. The lesson: browning is governed by heat flux and by whether the surface can dry, not by the humidity of the surrounding air as such, as long as nothing condenses on the food.
- **Fryer lids with windows** steam up (R01), which is what an unswept cover does.
- **A closed gas grill** sears well. Its hood is swept by the burner's own flue flow.

### 18.5 Second-order effects, stated honestly

1. **The top face dries less before the flip.** In an open pan a 45 °C wet surface loses roughly h_m rho dW = 0.01 kg/m2s x (0.065 - 0.010) = 0.55 g/m2s, about 1.2 g from a 120 cm2 steak in three minutes [LOW]. Under a dome whose dew point is also about 45 °C that drying stops. Boiling 1.2 g off at the contact face costs 2.7 kJ, about 15 seconds of extra searing on the second side at 180 W of contact heat. Patting the food dry or running boost removes the difference.
2. **A cold raw face collects a trace of dew at the start.** With the dome dew point at 36 to 47 °C and the face at 5 to 20 °C the flux is 0.25 to 0.66 g/m2s, so 0.2 to 0.5 g in the first minute on a 120 cm2 steak: a film 15 to 40 micrometres thick. The ordinary lid deposits 2 g a minute.
3. **A mild oven effect.** Glass at 90 °C radiates about 0.89 kW/m2 down, against 0.45 from a room. A steak top gains about 5 W. Cooking time shortens a few percent [LOW].
4. **The pan runs hotter** for the same burner setting (35 % less top-side loss).
5. **No smoke build-up on the food.** Gas residence time is 0.6 to 1.5 s.

---

## 19. How much water food gives off

| Load in a 12 inch skillet | Raw mass | Water evaporated | Time | Average rate | Peak | Confidence |
|---|---|---|---|---|---|---|
| Two strip or ribeye steaks, medium-rare | 680 g | 60 to 80 g | 8 to 10 min | 0.10 to 0.17 g/s | 0.3 g/s | [LOW] |
| Bacon, 8 slices (raw bacon is about 40 % water; cooked yield about one third) | 225 g | 75 to 85 g | 8 to 10 min | 0.13 to 0.17 | 0.25 | [MED] |
| Four quarter-pound 80/20 burgers (cooking loss 25 to 29 %, about two thirds of it water) | 454 g | 75 to 85 g | 7 to 9 min | 0.15 to 0.20 | 0.3 | [MED] |
| Four smash burgers | 340 g | 50 to 60 g | 3 to 4 min | 0.23 to 0.30 | 0.4 | [LOW] |
| Four skin-on chicken thighs | 680 g | 90 to 110 g | 20 to 25 min | 0.07 to 0.09 | 0.2 | [LOW] |
| Two salmon fillets | 340 g | 30 to 40 g | 7 to 8 min | 0.07 to 0.09 | 0.15 | [LOW] |
| Stir-fried mixed vegetables | 400 g | 60 to 100 g | 4 to 5 min | 0.25 to 0.35 | 0.5 | [LOW] |
| Sliced mushrooms | 450 g | 200 to 250 g | 8 to 10 min | 0.35 to 0.45 | 0.6 | [LOW] |
| Onions, caramelised | 500 g | 300 to 330 g | 35 to 45 min | 0.12 to 0.15 | 0.3 | [LOW] |
| Hard boil or reduction | n/a | n/a | n/a | 0.4 to 0.9 | burner ceiling | (calculated) |
| Deglazing, 60 to 120 mL onto a 230 °C pan | n/a | 20 to 60 g in the first seconds | 5 to 20 s | 2 to 6 g/s burst | | [LOW] |

**The ceiling is the burner.** All the heat entering the pan, divided by 2,257 J/g (calculated; efficiencies [MED]):

| Burner | Heat into pan | Maximum evaporation | Steam volume at 100 °C |
|---|---|---|---|
| Gas, 9,000 BTU/h (2.6 kW) | 1.0 kW | 0.44 g/s | 0.75 L/s |
| Gas, 15,000 BTU/h (4.4 kW) | 1.5 kW | 0.68 g/s | 1.2 L/s |
| Gas, 18,000 BTU/h (5.3 kW) | 1.9 kW | 0.82 g/s | 1.4 L/s |
| Radiant electric, 2.1 kW | 1.6 kW | 0.69 g/s | 1.2 L/s |
| Portable induction, 1.8 kW | 1.5 kW | 0.68 g/s | 1.2 L/s |
| Induction zone, 3.7 kW | 3.1 kW | 1.39 g/s | 2.4 L/s |

One gram of steam is 1.69 L at 100 °C [HIGH]. Even at the ceiling the steam volume is below the fan flow, so the dome stays under suction. A deglazing burst is the exception: a cast-iron pan stores 1,730 J/K x 130 K = 225 kJ above 100 °C, enough to flash 100 g of water, and 2 to 6 g/s is 3 to 10 L/s of steam. The dome will go positive and puff at the rim for a few seconds. The user has the lid off to pour anyway.

**Design range:** 0.1 to 0.3 g/s for searing, 0.3 to 0.5 g/s for wet saute, up to 0.9 g/s for boiling.

---

## 20. Psychrometrics of the dome

Room: 25 °C, 50 % RH, humidity ratio 9.9 g/kg, dew point 13.9 °C. Method: W = W_room + m_water / m_air; p_v = W p / (0.622 + W); dew point from the saturation curve. m_air is the fan volume flow at 60 °C minus the volume of the steam itself.

### 20.1 Dew point inside the dome

| Evaporation | 3 L/s | 5 L/s | 7.5 L/s | Steam share of fan flow at 3 / 5 / 7.5 L/s |
|---|---|---|---|---|
| 0.05 g/s | 29 °C | 24 °C | 22 °C | 3 / 2 / 1 % |
| 0.10 | 38 | 31 | 27 | 5 / 3 / 2 % |
| 0.15 | 44 | 36 | 31 | 8 / 5 / 3 % |
| 0.20 | 49 | 40 | 35 | 10 / 6 / 4 % |
| 0.30 | 56 | 47 | 40 | 15 / 9 / 6 % |
| 0.50 | 66 | 56 | 49 | 25 / 15 / 10 % |
| 0.75 | 75 | 64 | 56 | 38 / 23 / 15 % |
| 1.00 | 82 | 70 | 62 | 51 / 30 / 20 % |

The right-hand column matters for the airflow design: at 0.5 g/s and 3 L/s a quarter of what the fan moves is steam, so the make-up air (and with it the air-wash jet) is a quarter weaker than the fan flow suggests.

### 20.2 How much evaporation the flow can carry without condensing on a surface

| Coldest wetted surface | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| 25 °C (cold glass) | 0.03 g/s | 0.05 | 0.08 |
| 35 °C | 0.08 | 0.14 | 0.20 |
| 40 °C | 0.12 | 0.19 | 0.29 |
| 45 °C | 0.16 | 0.27 | 0.40 |
| 50 °C | 0.22 | 0.36 | 0.54 |
| 55 °C | 0.28 | 0.47 | 0.71 |
| 60 °C | 0.37 | 0.61 | 0.92 |
| 70 °C | 0.59 | 0.99 | 1.48 |
| 80 °C | 0.92 | 1.53 | 2.29 |

Two readings. On cold glass almost any cooking fogs it. On glass at 60 °C or more, even 3 L/s carries a searing load. The flow requirement for moisture is therefore set by the first minutes and by low-temperature cooking, not by the sear itself.

### 20.3 Moisture and energy together

Cast iron at 240 °C, 40 % of the floor covered, air-wash. (model)

| Evaporation | Flow | Exhaust | Glass | Dew point | Glass margin | RH at the exhaust |
|---|---|---|---|---|---|---|
| 0.1 g/s | 3 / 5 / 7.5 L/s | 69 / 53 / 45 °C | 84 / 82 / 81 °C | 38 / 31 / 27 °C | 46 / 51 / 54 K | 22 / 31 / 37 % |
| 0.2 | 3 / 5 / 7.5 | 73 / 56 / 46 | 84 / 82 / 81 | 49 / 40 / 34 | 35 / 42 / 47 | 34 / 46 / 53 % |
| 0.3 | 3 / 5 / 7.5 | 76 / 58 / 48 | 85 / 83 / 81 | 57 / 47 / 40 | 28 / 36 / 41 | 43 / 58 / 67 % |
| 0.5 | 3 / 5 / 7.5 | 83 / 62 / 51 | 86 / 83 / 82 | 68 / 56 / 48 | 18 / 27 / 34 | 53 / 75 / 88 % |
| 0.8 | 3 / 5 / 7.5 | 93 / 69 / 55 | 87 / 84 / 82 | 79 / 66 / 57 | 8 / 18 / 25 | 58 / 87 / 108 % |

- During a sear the warm glass is 28 to 54 K above the dew point. Nothing condenses on it.
- **Relative humidity at the filter barely improves with flow, and gets worse at high loads.** More flow dilutes the vapour but cools the exhaust by the same proportion. At 0.8 g/s and 7.5 L/s the exhaust is saturated. Raising the fan speed does not dry the filter. For the carbon stage, whose capacity for odour falls once RH passes roughly 50 to 60 % [MED], searing loads are acceptable and boiling loads are not.

### 20.4 Fogging at start-up

Time for the glass to warm from 25 °C after the lid goes on. (model)

| Case | 45 °C | 50 °C | 55 °C | 60 °C |
|---|---|---|---|---|
| Lid on during preheat, bare cast iron at 230 °C, 3 L/s, 4 mm glass | 1.4 min | 1.9 | 2.4 | 3.0 |
| Same, 3.2 mm glass | 1.1 | 1.5 | 1.9 | 2.4 |
| Cold lid onto a 240 °C sear (40 % food, 0.25 g/s), 5 L/s, 4 mm | 1.7 | 2.2 | 2.9 | 3.6 |
| Same, 3.2 mm | 1.4 | 1.8 | 2.3 | 2.9 |
| Oiled stainless pan at 240 °C, same load, 4 mm | 2.5 | 3.5 | 4.6 | 6.3 |
| Gentle cooking: non-stick at 160 °C, 50 % food, 0.15 g/s, 3 L/s | 5.4 | 9.5 | not reached in 30 min | not reached |

Compare with the dew points in 20.1:

- **Searing with a cold lid:** dew point about 40 to 47 °C at 5 L/s; the glass passes that in 1.5 to 2.5 minutes. Expect fog on the outer part of the glass for the first two minutes, then clear. A glass surface holds roughly 30 to 50 g/m2 as fine droplets before it runs [LOW], 2 to 4 g on this dome. What arrives is less: by the mass-transfer analogy the flux is about 0.01 kg/m2s x (0.060 - 0.020) = 0.4 g/m2s onto 25 °C glass, 0.03 g/s over the whole dome at first and falling to zero as it warms, so 1 to 2 g in the fog window [LOW]. It should fog, not drip. That condensation also releases about 65 W into the glass at the start, which shortens the window.
- **Lid on during a 2 to 3 minute preheat:** the glass is already at 50 to 60 °C when the food goes in. No fog. Thinner glass warms 20 % faster.
- **Gentle wet cooking at low flow:** the glass is heated by little radiation and takes over five minutes to reach 45 °C, while the dew point at 3 L/s is 44 °C. This is the regime where fog persists, and where the air-wash film and a 5 L/s minimum earn their keep.
- **Inside the module on a cold, wet start:** the flow path has about 150 J/K of surface thermal mass [LOW]. Warming it 20 K by condensation deposits about 1.3 g of water in the mesh and cartridge. It evaporates again within minutes. Keep the electronics out of the airstream, coat the fan board, and do not specify a paper-based filter medium.

---

## 21. Verdict

**Yes: a swept dome at 5 L/s or more preserves a proper sear.** The browning interface is untouched, the vapour is carried away at 80 to 97 % of open-pan potential, nothing drips back once the glass is warm, and the pan itself runs slightly hotter. Expect differences from an open pan of the order of 10 % in evaporative loss and 10 to 25 seconds on the second side of wet food. Expect a large difference from an ordinary lid.

| Flow | Suitable for | Not suitable for |
|---|---|---|
| 3 L/s | Dry, gentle cooking up to about 0.1 g/s; holding; run-on | Searing in cast iron (exhaust 74 to 97 °C, dew point up to 57 °C at 0.3 g/s); any wet load on cool glass |
| 5 L/s | Searing up to about 0.3 g/s: steaks, burgers, bacon, chops, fish | Loads of 0.5 g/s and more on a cool lid |
| 7.5 L/s | Wet saute at 0.3 to 0.5 g/s; the first minute after food goes in; just before the lid is lifted | Boiling and reduction (the exhaust saturates) |

### 21.1 What could go wrong

| # | Risk | Mitigation |
|---|---|---|
| 1 | Fog and a few drops in the first two minutes on a cold lid | Lid on during preheat; a 60 second boost when the exhaust temperature jumps (food has gone in); 3.2 mm glass |
| 2 | Persistent fog in gentle wet cooking at low flow | A floor of 5 L/s whenever there is moisture. A $1 to $2 humidity sensor in the clean exhaust would let the fan follow dew point directly; worth evaluating |
| 3 | A cold spot (rim seal, collar) that drips a ring of water at the pan edge | Photograph fog patterns in testing; the pan rim normally keeps the seal hot |
| 4 | A wet filter during boiling: pressure drop rises, flow falls, humidity rises further | Do not position the product as a boiling lid. Offer the puck-off cap for simmering |
| 5 | A deglazing burst puffs at the rim | Unavoidable; boost on the lid's return |
| 6 | The hotter pan burns oil or fond and makes more smoke | Tell users to cook one notch lower |
| 7 | Old oil on the tray pours into the pan when the lid is tilted | 5 mm lip on the tray; wash basket and mesh after every greasy cook, as Ninja asks for its splatter shield |
| 8 | Every lift for a flip releases the plume for 10 to 15 s | Short boost before lifting if a lift or tilt sensor is fitted; that is roughly 5 % of an 8 minute cook either way |
| 9 | A crowded pan still steams | Not a lid problem: it is burner-limited (section 19). Do not promise otherwise |
| 10 | Second side browns slightly later on wet food | Pat dry; boost |

---

## 22. A simple sear test protocol

**Arms.** A: open pan. B: mesh splatter screen. C: ordinary glass lid. D3, D5, D7: PanHalo at 3, 5 and 7.5 L/s. E: PanHalo with the fan off. Three repeats each, order randomised, same pan and hob, pan cooled to the same starting temperature every time. An induction hob at a fixed power setting is the most repeatable heat source.

**Standard loads.**

| Load | Detail | Why |
|---|---|---|
| Burgers | Four 113 g patties of 80/20 beef pressed in a 12 cm ring, 4 °C, pan at 230 °C at the start, 3 minutes a side | Most repeatable meat load; smoky; about 0.15 to 0.2 g/s |
| Steak | Two 25 mm strip steaks cut from one loin, patted dry, 3 minutes a side | The product's headline use |
| Browning proxy | White sandwich bread, or 10 mm slabs of extra-firm tofu or par-boiled potato, on 5 mL of oil, 2 minutes | Cheap, uniform, easy to measure for colour |
| Wet load | 300 g sliced button mushrooms, 15 mL oil, 6 minutes | Stress test for moisture removal, about 0.4 g/s |
| Bacon | Eight slices from one pack | Grease and odour load |

**Measurements.**

1. **Mass balance.** Weigh raw food, oil, and the empty pan. Afterwards weigh the cooked food and the pan with its residue within 30 seconds. Evaporative loss = (raw food + oil + pan) - (cooked food + pan with residue). Resolution 0.1 g.
2. **Pan temperature.** Infrared readings at three marked spots before the food goes in, at the flip and at the end (emissivity 0.95 for seasoned iron). Record the recovery after the flip.
3. **Crust colour.** Photograph the seared face in fixed LED light with a grey card, exposure locked. Take the mean L*a*b* of the face in ImageJ. Report L* and the colour difference dE against arm A.
4. **Core temperature** at the end, with a probe.
5. **Glass.** Time-lapse video. Note the time to fully clear and count any drops that fall.
6. **Exhaust humidity and temperature.** Gives the dew point directly, and a second water balance: m_water = m_air (W_exhaust - W_room). If that agrees with the weighed loss within 20 %, the flow figure is confirmed too.
7. **Splatter.** Butcher paper around the hob; weigh it or count spots.
8. **Taste.** Triangle test, open pan against D5, twelve or more tasters. Eight or more correct out of twelve is a significant difference at the 5 % level [MED].

**Targets.**

| Measure | Target for D5 against open pan |
|---|---|
| Evaporative loss | within 10 % |
| Crust lightness L* | within 3 units; dE of 5 or less |
| Time to core temperature | within 10 % |
| Condensate falling into the pan | none |
| Glass clear | within 120 s of a cold start; throughout with a preheated lid |
| Triangle test | no significant difference |
| Measured dew point against section 20 | within 5 K |

If D3 fails where D5 passes, that is the expected result and it sets the minimum searing flow.

---

## 23. Where the provisional architecture should change

| # | Provisional position | Finding | Recommendation |
|---|---|---|---|
| 1 | Exhaust and filter held at or below about 70 °C by choosing the flow | True only on induction or electric and only at 4 to 6 L/s. 74 to 97 °C at 3 L/s. 80 to 120 °C on gas, where extra flow does not help because the inlet is hot | Rate fan, motor and cartridge for 85 °C continuous and 100 °C excursions. Consider the bleed-cooled motor pocket. Measure on gas before fixing the fan |
| 2 | Dome at 5 to 15 Pa below the room | 2 to 3 Pa already beats buoyancy (0.1 to 0.5 Pa). 15 Pa triples flue-gas ingestion at the rim on gas | Design for 3 to 6 Pa in normal mode |
| 3 | Air-wash keeps the glass clear and cool | It cools the glass by only 10 to 13 K. During a sear the glass is 28 K or more above the dew point regardless. Its value is at start-up, in gentle wet cooking and in keeping leaks inward | Keep it, and judge it on film coverage of the outer third of the glass in the first two minutes, not on glass temperature |
| 4 | Make-up air enters through a shadow gap at glass level | That gap swallows the dome's warm boundary layer (+8 K on electric; unknown and possibly large on gas) | Measure it. Keep a top-intake, jacketed variant in CAD |
| 5 | Low = 3 L/s as a general mode | Not a searing flow: hot exhaust and a dew point up to 57 °C | Make low a gentle and run-on mode with automatic override on temperature (and humidity if a sensor is fitted) |
| 6 | Module 350 g or less; total near 900 g | Glass alone is 586 to 732 g. Total 1.15 to 1.47 kg | Accept about 1.15 to 1.25 kg with 3.2 mm glass, or choose a PPSU dome and give up gas rating, scratch resistance and about $5 of cost. This is a founder decision |
| 7 | Stepped silicone rim for 8 to 12.5 inch pans on all hobs | On gas the overhang sits in 150 to 300 °C flue gas; with small pans it sits in flame | Rate gas use for 10 to 12.5 inch pans; heat-stabilised, replaceable rim; test a stainless flame band |
| 8 | Pleated fine media plus carbon | Charged polypropylene media and EVA hot-melt are thermally marginal (85 °C in a soak, 125 °C in abuse) and oil destroys electret charge. Oil-loaded media held warm can self-heat | PET or scrim-enclosed glass media, polyamide or polyurethane adhesive, thin cartridge, washable mesh doing the heavy grease work, and the oven test in 14.1 |
| 9 | Run-on cool-down and over-temperature cut-outs | Run-on is a refinement. The damaging states are fan-off with heat present. A simple over-temperature cut-out is backwards: the fan is what cools the module | Add guardian auto-start. Define two responses: hot means more flow; a fire signature means stop |
| 10 | Hot-side parts in stainless, PPS, PA66-GF or phenolic | PA66 and phenolic do badly in dishwashers and phenolic is a poor battery enclosure. 304 is the right stainless. Aluminium must be excluded | PPS-GF40 at the hot interface, FR PBT elsewhere, 304 throughout |
| 11 | Solid tray as radiation shield and drip catch | Correct and essential (a factor of 13). But it will be dirty (absorptivity 0.85), and what it catches is old oil | Size for a dirty tray; add a 5 mm lip; make basket and mesh a one-motion removal for washing |
| 12 | Twist-off puck for cleaning | It is also the answer to the worst thermal abuse case | Ship a plug cap so the dome works as a plain lid for simmering and oven use |
| 13 | Tempered glass with one hole | Sound and well precedented. Failure mode not yet considered: a shattered dome drops a lithium cell toward hot oil | Add to the safety review; keep the cell high; tray as landing gear; cushioned collar; polished hole edge |
| 14 | Collar seated in the glass | A clamped metal-to-plastic joint conducts 0.3 W/K into the puck | Three lugs, a lip seal and an air gap: 0.07 W/K or less |
| 15 | 360 degree exhaust slot | Warm, humid air (dew point 31 to 57 °C) | Aim it outward below knob level and slightly upward so it neither bathes the hand nor fogs the outside of a cold dome [LOW] |

---

## 24. Recommendations

### 24.1 Buy and build now

| Item | Role | Approximate price | Where | Confidence |
|---|---|---|---|---|
| 12 inch stainless griddle basting cover or melting dome (or a 28 to 30 cm stainless mixing bowl) | P0 test dome for every hob | $12 to $25 | Amazon | [MED] |
| 4 inch tri-clamp weld ferrule in 304, with 4 inch silicone gaskets and one or two mesh screen gaskets | Instant collar; test meshes | $8 to $15 the ferrule, $2 to $4 a gasket | Amazon, brewing suppliers | [MED] |
| 12 to 12.5 inch universal glass lid with silicone rim | Donor rim; weight and temperature baseline; arm C of the sear test | $15 to $25 | Amazon | [MED] |
| Flat tempered glass disc, 300 mm x 4 or 5 mm, 105 mm polished centre hole | First real glass | $40 to $90 | Local glass shop | [LOW] |
| Factory samples: 30 or 32 cm high-dome tempered lid with a 105 mm centre hole and the factory's silicone rim. Quote 3.2 and 4.0 mm | The production dome | $100 to $300 for a few samples plus freight; 3 to 5 weeks | Tempered-glass-lid factories via Alibaba | [LOW] |
| 304 sheet parts, 0.5 to 0.8 mm, laser-cut: tray with lip, basket band, struts, collar rings | Basket and tray | $5 to $25 a part | Online laser-cutting services | [MED] |
| 304 woven wire cloth, 20 and 30 mesh; perforated 304 sheet | Grease mesh trials | $10 to $30 a sheet | McMaster-Carr, Amazon | [MED] |
| MJF PA12 prints, dyed black: shells, knob, fan deck | Looks and works like the product at up to about 110 °C | $10 to $40 a part (low-cost bureaus); $40 to $120 (US bureaus) | Online print bureaus | [LOW] |
| PPS-CF or PET-CF filament, or a machined PPS or G-11 ring | Hot ring and bayonet | $40 to $90 a spool; $40 to $150 machined | Filament vendors; CNC bureaus; McMaster for stock | [LOW] |
| Food-grade silicone sheet, 1.5 and 3 mm, 50 to 60 Shore A | Gaskets, lip seals | $15 to $30 | McMaster-Carr | [MED] |
| Food-grade one-part RTV silicone (DOWSIL 732 class) | Bonding collar to glass on prototypes | $10 to $15 | Amazon, McMaster | [MED] |
| Mica sheet or aramid paper; polyimide tape | Heat barriers, thermocouple fixing | $10 to $20 | Amazon, McMaster | [MED] |
| Thermocouple logger, thermocouples, infrared thermometer, humidity sensor, low-range pressure sensor, scale | Section 17.3 | about $150 to $300 in all | Amazon, DigiKey | [MED] |
| Three 10 k thermistors; a resettable battery thermal cut-off; a 115 to 130 °C thermal fuse | Protection chain | under $5 | DigiKey | [MED] |
| Citric acid | Passivating stainless parts | $10 | Amazon | [HIGH] |

Build order:

1. **Week 1.** Assemble the stainless mule with the ferrule collar, a laser-cut or strainer-cup basket with a solid tray, and whatever fan and filter are on hand. Fit thermocouples. Run tests T1, T3, T5 and T6 from section 17.4 on induction and on gas. This answers the three open thermal questions: make-up air temperature on gas, exhaust temperature against flow, and soak temperatures.
2. **Week 1, in parallel.** Order the flat tempered disc locally and request factory samples of the domed lid.
3. **Weeks 2 to 3.** Run the sear protocol (section 22) with the mule for arms D and E. Opaque is fine for mass, colour and taste.
4. **Weeks 3 to 6.** Move the module onto real glass. Film fog and smoke. Run T9 only on tempered glass.
5. **Do not** cook under polycarbonate with the fan off, use an annealed soda-lime dome, or put any printed part below the glass.

### 24.2 Pilot, 25 to 50 units

- Dome and rim from the lid factory (their minimum order may be 200 to 500; negotiate, or buy the minimum and keep the spares).
- Collar spun; basket and tray laser-cut and spot-welded; everything citric-passivated.
- Puck shells in MJF PA12, in a flame-retardant grade if units leave your hands. Hot ring machined from PPS or moulded in a low-cost single-cavity tool.
- Silicone gaskets from a compression tool ($1k to $2k [LOW]).

### 24.3 Production

| Part | Specification |
|---|---|
| Dome | Tempered soda-lime, 3.2 mm target (4.0 fallback), 300 mm, 55 to 60 mm rise, 105 mm polished hole, fired ceramic logo |
| Rim | Platinum-cured, heat-stabilised silicone, 60 to 65 Shore A, black, two-step hollow profile, stretch-on with drain notches, sold as a spare |
| Collar, lock ring, basket, tray, mesh | 304, drawn, passivated; tray, basket and mesh electropolished |
| Hot ring and fan deck | PPS-GF40 |
| Shells and knob | FR PBT, GF10 to GF30, UL 94 V-0, textured black; silicone grip |
| Halo and seals | Translucent and black platinum silicone |
| Cartridge frame | Food-contact PP with talc or glass; polyamide or polyurethane bond; no EVA |
| Compliance pack | FDA 177.2600 and LFGB reports for silicone; metal-release test on the basket; resin declarations; EN 12875-1 dishwasher cycles for the washable set; UL 94 cards for every plastic |

### 24.4 Three decisions for the founder

1. **Glass at about 1.2 kg, or PPSU at about 0.85 kg?** Glass keeps gas, scratch resistance, lifetime dishwashing and $4 to $6 of margin. This report recommends glass.
2. **How far to go on gas.** A full gas rating for 10 to 12.5 inch pans is achievable but requires the 85 to 100 °C hot path and the rim work in section 13. Excluding gas would shrink the market by more than a third [LOW] and give up the differentiator that R02 identified.
3. **Ship the plug cap and sell "also a great universal lid".** It costs cents, removes the worst abuse case and adds a use.

---

## 25. VERIFY-NEXT

In priority order. Each line is a search to run or a document to open when web access returns.

**Priority 1: facts that change the design**

1. Fan temperature ratings. Datasheets for 70 to 85 mm centrifugal blowers: "San Ace blower operating temperature -20 to +70", "Delta BFB0712 datasheet operating temperature", "ebm-papst RV40 RLF35 datasheet temperature", "blower fan 85C rated ball bearing 12V". Find parts rated 85 °C or more, and the L10 life curve against temperature.
2. Commission Regulation (EU) 2024/3190: exact scope and transition dates for repeat-use articles; whether PSU and PES (bisphenol S) are caught; any derogations. Search "Regulation (EU) 2024/3190 bisphenol A food contact transition repeat use final articles".
3. Tempered-glass-lid supplier capability: "tempered glass lid manufacturer custom center hole 100mm", "C type high dome glass lid 30cm 3.2mm". Ask for minimum order, sample cost, 3.2 versus 4 mm, maximum hole-to-diameter ratio, and which thermal-shock and impact tests they run.
4. Touch-temperature tables: UL 1026 maximum surface temperatures (handles and knobs, metallic and non-metallic); IEC 60335-1 Table 3; EN 12983-1 handle temperature limits and test method.
5. Silicone rim ratings: datasheets for heat-stabilised platinum-cure grades ("Elastosil R plus heat stabilizer 250C", "Silastic HCR food grade 230C continuous"); BfR Recommendation XV text; the French silicone order.
6. Selected cell datasheet (for example Samsung INR18650-35E or 30Q, Molicel P28A or M35A, LG MJ1): charge, discharge and storage temperature limits. Confirm UN 38.3 test T.2 temperatures and the IEC 62133-2 thermal-abuse condition.
7. Gas hob facts: "gas cooktop efficiency DOE test 40 percent induction 84 percent"; any measurement of "flue gas temperature at pan edge domestic gas burner"; typical silicone-rim lid warnings ("universal lid silicone rim 446F gas stove flame warning").
8. Universal-lid weights and dimensions: "12 inch universal lid weight", "12.5 inch universal glass lid silicone rim weight grams".

**Priority 2: material data to confirm**

9. Mitsui TPX datasheets (RT18, DX845): HDT at 0.45 and 1.8 MPa, Vicat, modulus against temperature, FDA and EU status.
10. Solvay Radel R-5000 (PPSU): HDT, UL 94, the FDA food-contact notification number, EU 10/2011 statement. Udel P-1700 and Veradel for comparison. Resin prices.
11. Eastman Tritan TX1001 and TX2001: HDT, dishwasher-cycle data, food-contact notification.
12. PPS-GF40 food-contact grades: "Fortron PPS food contact FDA EU 10/2011", "Ryton R-4 FDA 177.2490". Hot-mould and tool-steel requirements.
13. FR PBT-GF grades with UL 94 V-0 at 0.8 to 1.5 mm and their RTI (Valox, Ultradur, Crastin); hydrolysis-resistant versions.
14. CFR section check: 21 CFR 177.1520 (does it name poly(4-methylpentene)), 177.2490 (PPS scope), 177.1560, 177.2500, 177.1315, 178.3297.
15. Stainless: NSF/ANSI 51 chromium requirement; Council of Europe guide on metals and alloys (release limits); current 304, 430 and 201 sheet prices.
16. ASTM A967 citric passivation treatments (concentration, temperature, time).
17. Glass standards: EN 12150-1 (200 K, 250 °C service), EN 572 (40 K annealed), ASTM C1048 (surface compression), borosilicate 3.3 thermal-shock figures by thickness.
18. 4 inch tri-clamp ferrule dimensions (tube 101.6 mm, flange 119 mm, bore 97.4 mm).
19. Print materials: HP 3D HR PA12 datasheet (HDT 175 / 95 °C); PA12 FR grade; technical data sheets for PPS-CF, PET-CF and PAHT-CF filaments; Formlabs High Temp and Rigid 10K; bureau prices for a 60 cm3 part.
20. DOWSIL 732 technical data sheet: temperature range, 21 CFR 177.2600 and NSF 51 statements.
21. Resettable battery thermal cut-offs ("Bourns mini-breaker trip temperature 72 77 82 85 90"); thermal-fuse values; NTC part numbers.

**Priority 3: evidence for claims and the cooking section**

22. USDA Table of Cooking Yields for Meat and Poultry: 80/20 patties pan-broiled, bacon pan-fried, beef steaks. Raw bacon water content in FoodData Central.
23. Test-kitchen statements on splatter screens and browning, and on lids and searing (America's Test Kitchen splatter-screen review; Serious Eats; Modernist Cuisine on humidity and wet-bulb temperature).
24. Self-heating of vegetable oil on porous media: "spontaneous combustion cooking oil laundered towels", "vegetable oil self-heating activated carbon filter"; UN Manual of Tests and Criteria, test N.4.
25. Electret melt-blown stability against temperature and oil aerosol (NIOSH N versus R and P series); softening points of EVA, polyamide and polyurethane hot-melts.
26. US state PFAS-in-cookware laws (Minnesota 2025 and others) and California AB 1200: whether a lid and its knob fall under "cookware" and "handle".
27. EN 12875-1 cycle counts for a "dishwasher safe" claim; typical dishwasher wash and rinse temperatures; detergent pH.
28. Halogen-oven lid construction (glass ring dimensions, how the head is clamped) and the Mealthy CrispLid, as precedents for a powered head in tempered glass.
29. Triangle-test critical values (n = 12, alpha = 0.05).
30. Activated-carbon odour capacity against relative humidity and temperature.

**Added by auditor (doubtful items from the independent audit)**

31. Reg. (EU) 2024/3190: confirm that the 18-month general transition ended on about 20 July 2026, and whether a consumer lid falls under the 36-month repeat-use derogation. This decides whether any BPA-based zone-1 part is already barred.
32. Cooking-oil auto-ignition, flash point and fire point (soybean, canola, olive): auditor recollection is auto-ignition 400 to 450 °C and fire point 340 to 360 °C.
33. Tray fouling on both faces: measure the emissivity of the upper (drip) face after 10 to 20 greasy cooks, and the cartridge-face temperature with a clean tray and with a dirty one (section 11.5 correction).
34. Rim leak law: measure leak flow against dome pressure with a calibrated gap (laminar or orifice). This sets the real flue-ingestion penalty.
35. Closed-lid drip mass during a hard sear (arm C), against the 15 to 18 g upper bound.
36. Fan-off natural draft through the puck: measure the cartridge temperature in T6 with and without a gravity flap. Also resolve the gap between the steady model (tray 188 °C) and the transient model (basket 135 to 154 °C).
37. Gas-hob exhaust distribution in normal use (T3), so that the 90 °C alarm and the fire-trip thresholds sit above it.
38. Tempered-glass spontaneous breakage from nickel sulphide inclusions: ask the lid supplier about heat-soak testing (EN 14179 practice) and their field breakage rate.
39. Heat-stabilised silicone: stress relaxation and compression set at 200 to 250 °C, and a hot pull-off test of the stretch-on rim.
40. Oilvent "920 g" figure and the 12 inch glass-lid weight of 0.9 to 1.1 kg (both recalled, unverified).

---

## Appendix A. Model equations and parameters

Scripts are in `/home/user/panhalo/analysis/k09_thermal/`:

| File | Content |
|---|---|
| `s1_geom_rad.py` | Dome area and mass by material; Planck fractions; disc-to-disc view factors; irradiation |
| `s2_dome_balance.py` | Steady glass / gas / tray balance; all tables in section 12 |
| `s3_heat_soak.py` | Eight-node transient; section 16 |
| `s4_psychro.py` | Dew point, carrying capacity, coupled moisture and energy, glass warm-up; section 20 |
| `s5_misc.py` | Rim leak, stack pressure, lid condensate, mount conductance, expansion, draw ratio |
| `s6_limits.py` | Flow needed for an exhaust limit; gas scenarios |

**Geometry.** Pan floor 0.0452 m2, wall 0.0440 m2, mouth 0.0616 m2; glass 0.0732 m2 (spherical zone 2 pi R h with R = 212 mm, h = 55 mm); tray 0.0066 m2; free volume about 4.4 L.

**Steady balance (s2).**

- Radiation from pan cavity to glass: Q = (E1 - sigma T_gl^4) / [ (1 - e1)/(e1 A_o) + 1/(A_o F) + (1 - e_gl)/(e_gl A_gl) ], with F = 0.9, e_gl = 0.88. E1 is the emissivity- and area-weighted emissive power of bare floor, food-covered floor and wall. e1 = e_c / (e_c + (1 - e_c) A_o / (A_f + A_w)).
- Glass: Q + 0.2 (T_wall - T_gl) = h_i A_gl (T_gl - T_film) + h_o A_gl (T_gl - T_out) + e_gl sigma A_gl (T_gl^4 - T_room^4).
- Gas: m_air c_p (T_g - T_in) = h_pf A_f (1 - f)(T_p - T_g) + h_pf A_f f (T_food - T_g) + h_w A_w (T_wall - T_g) + h_i A_gl (T_gl - T_film) + (h_b + h_t) A_t (T_t - T_g) + m_w c_pv (373 K - T_g).
- Tray: a A_t (G - sigma T_t^4) = (h_b + h_t) A_t (T_t - T_g), with G = 0.75 e E_floor + 0.25 e_gl sigma T_gl^4.
- m_air = (Q_fan - m_w R_v T_g / p) p / (R_a T_g). T_in = (1 - f_leak) T_airwash + f_leak T_flue.
- Coefficients: h_pf 10, h_w 7, h_i 13 (air-wash; film effectiveness 0.6) / 8 (rim make-up) / 6 (closed), h_o = 2.6 dT^0.25, tray faces 12 and 20 (fan on) or 6 and 3 (closed) W/m2K, tray absorptivity 0.5.

**Transient (s3).** Heat capacities, J/K: cast-iron pan 1,730 (3.6 kg x 480 J/kgK); tri-ply pan 800; glass 492 (3.2 mm); basket and collar 55; cartridge 60; puck lower 190; cap 80; knob with cell 110. Conductances, W/K: collar to glass 0.10; tray to cartridge 0.05 (0.025 with a second shield); cartridge to fan deck 0.03; mount 0.30 or 0.06; lower shell to air 0.09; lower to cap 0.08; cap to air 0.15; neck 0.025; knob to air 0.09. Closed-dome coefficients: floor 8, wall 5, glass 6, basket 5 W/m2K; the basket sees gas 20 % of the way from mixed temperature to pan temperature. Air around the module is at T_room + 0.25 (T_glass - T_room), 0.5 for the gas-like case. Pan external loss: sides 0.05 m2 x (7 + h_rad), base 0.045 m2 x (5 + 0.5 h_rad).

**Known weaknesses.** Single-temperature glass (the rim and the hole differ from the mean by tens of kelvin). Fully mixed gas (the intake may see the plume core). Guessed convection coefficients (+/-30 %). Gas-hob boundary conditions are assumptions, not data. Every one of these is replaced by the measurements in section 17.4.

---

## Independent audit notes

Auditor: independent re-check, 23 November 2026, no web access. Every calculation below was re-derived by hand. Recalled facts were compared with the auditor's own recollection, which is also unverified. Nothing here counts as verified against a source. No earlier audit edits were found in this file. All "[corrected by auditor]" notes come from this pass.

| # | Claim | Verdict | Reasoning |
|---|---|---|---|
| 1 | Glass area 0.0732 m2; masses of 586 g (3.2 mm) and 732 g (4.0 mm); PMP 183 g; PPSU 283 g | Agree | Spherical zone: R = 212 mm gives a 55.6 mm rise between radii 150 and 52.5 mm. 2 pi R h = 0.0733 m2. Masses follow from density x area x thickness. The mass-budget totals (1,151 g and 1,472 g) add up. Minor point: the summary says the two-step rim saves "about 60 g", but the budget shows 70 g |
| 2 | Black-body emission 2.84 to 7.02 kW/m2 and peak wavelengths | Agree | sigma T^4 and Wien (2898 / T) reproduce every entry |
| 3 | Coaxial-disc view factors 0.84 to 0.52; irradiation 1.7 to 4.3 kW/m2 | Agree | Re-computed F = 0.835 at 50 mm and 0.52 at 110 mm. G = F e sigma T^4 matches. The pan wall and the hot glass add some irradiation the table ignores, so these values are slightly low |
| 4 | Unshielded surface: 130 °C with the fan on, 200 °C with it off | Agree (slightly low) | Energy balance gives 131 °C and 204 °C. Back-radiation from the dome is omitted, so the real values are somewhat higher. The conclusion (PP melts) holds |
| 5 | Tray cuts the radiant load on the filter 13 times "even when dirty" | Corrected | The calculation uses an exchange factor of 0.4 (a clean upper face) and compares incident irradiation with net flux. With both faces dirty the reduction is about 4 to 5 times. Corrected in sections 1 and 11.5 |
| 6 | Rim leak flows and the +13 K / +36 K exhaust penalty | Doubtful (an upper bound) | Orifice arithmetic checks (0.86 L/s at 15 Pa and 0.3 mm), and so does the mixing rise (about 33 to 36 K). But gap Reynolds numbers under 100 mean laminar flow, which gives a smaller flow, linear in dp. The recommendation of 3 to 6 Pa is stronger, not weaker. Note added in section 13.3 |
| 7 | Buoyancy in the dome 0.07 to 0.47 Pa | Agree | g h delta-rho at 60 to 200 °C over 60 to 110 mm |
| 8 | Psychrometrics: room 9.9 g/kg and dew point 13.9 °C; dome dew points 31 / 47 / 56 °C | Agree | Re-computed at 0.1 and 0.3 g/s with the steam volume subtracted |
| 9 | Ordinary lid returns 15 to 18 g in 8 minutes | Doubtful (an upper bound) | Loss of 70 to 84 W from glass at 90 to 100 °C checks (about 41 W convection plus 38 W radiation). But the report's own closed-lid sear runs put the glass at 103 to 118 °C, above the dew point, because pan radiation heats it. Note added in section 18.2 |
| 10 | Glass time constant 4 to 5 minutes | Agree | 0.586 kg x 840 J/kgK = 492 J/K. The loss (internal, external and radiative) is about 2.2 W/K |
| 11 | Thermal stress 0.83 MPa/K (soda-lime) and 0.26 MPa/K (borosilicate); ASTM C1048 minimum 69 MPa | Agree | E alpha / (1 - nu) with E = 72 and 64 GPa. "Fully restrained" is conservative. Recalled values match the auditor's |
| 12 | Collar mismatch 0.11 mm; rim mismatch 7.8 mm per 100 K; 4 to 5 % pre-stretch is enough | Corrected (pre-stretch) | Arithmetic agrees. The pre-stretch only covers a rise of about 150 to 190 K, while the gas rim reaches 250 °C. Silicone stress relaxation is ignored. Corrected in section 6 |
| 13 | Bearing life 1,000 to 6,000 h at 85 to 95 °C against 200 to 500 h of need | Agree | 50,000 / 2^(55/10) = 1,100 and 50,000 / 2^(45/15) = 6,250. Need: 150 x 0.25 h x 5 to 10 years = 190 to 375 h |
| 14 | Gas flue: 0.06 g/s fuel, 2.6 g/s flue, about 500 K rise, 0.135 g/s water | Agree | AFR 17.2, LHV 50 MJ/kg, 2.25 kg of water per kg of CH4. Small internal slip: the text says 1.8 kW passes the pan, then uses 1.5 kW |
| 15 | Evaporation ceiling 0.44 to 1.39 g/s; steam 1.69 L/g; deglaze 225 kJ flashes 100 g | Agree | Q / 2257 J/g. A slight overestimate, because sensible heating of the water is ignored |
| 16 | Mount conductance 0.35 W/K; neck wires 0.009 W/K; bleed cooling 2.7 W; run-on 0.25 Wh | Agree | All re-derived |
| 17 | Pan top loss 400 W open against 262 W under the dome (128 W radiation) | Agree | The series radiation network with e1 = 0.93, F = 0.9 and e_gl = 0.88 gives 128 W. Open-pan radiation of 237 W checks |
| 18 | Food-face drying and dew deposition (1.2 g, 15 s; 0.2 to 0.5 g, 15 to 40 micrometres) | Agree | h_m rho = 0.01 kg/m2s is at the high end for natural convection, so these are upper bounds |
| 19 | Exhaust thresholds in section 17.2 | Corrected (logic) | They conflict with the predicted 80 to 120 °C normal gas exhaust. The fire-stop rule and the guardian can oscillate. Note added |
| 20 | Fan-off abuse: cartridge 122 to 131 °C, basket 135 to 154 °C | Doubtful | Inconsistent with the steady closed-lid tray of 188 °C, and the node model omits natural draft through the puck. Note added in section 16.2 |
| 21 | Reg. (EU) 2024/3190: "transition 2026 to 2028" | Doubtful (timing) | As recalled, the general 18-month period ended about 20 July 2026, which is already past. Note added in section 8.4. Unverified |
| 22 | Oil auto-ignition 360 to 400 °C [MED] | Doubtful | Auditor recalls 400 to 450 °C for auto-ignition and a fire point of 340 to 360 °C. Retagged [LOW] |
| 23 | CFR sections (177.1580, 177.1655, 177.2440, 177.1595, 177.2600, 177.1520, 177.2490, 177.1660, 177.1500, 177.2410, 178.3297) | Agree (recalled) | They match the auditor's recollection. Still verify (VERIFY-NEXT item 14) |
| 24 | Polymer HDT values (PPSU 207, PSU 174, PES 204, PEI 201, PPS-GF40 260+, PBT-GF30 205, HP PA12 175/95, ULTEM 9085 153) | Agree (recalled) | They match the auditor's recollection. Not verified |
| 25 | IEC 60335-1 Table 3 rises; ISO 13732-1 thresholds of 51/48/43 °C; UN 38.3 T.2 at 72/-40 °C; IEC 62133 oven at 130 °C | Agree (recalled) | They match. UL 1026 values cannot be assessed from memory with confidence and remain [MED] in VERIFY-NEXT item 4 |
| 26 | Triangle test: 8 of 12 correct is significant at 5 % | Agree | Binomial with p = 1/3: P(X >= 8) is about 0.02 and P(X >= 7) is about 0.07 |

**Over-confident or missing items noted (not edited in the body):**

- The prototype polycarbonate dome (section 3.6) at 78 to 88 °C in steam and condensate exceeds the report's own 60 to 70 °C hot-water limit for PC (section 3.1). That is acceptable for a few filming sessions only. Expect hazing.
- Section 13.1: an empty thin pan on induction can pass 300 °C in about 1 to 1.5 minutes, not 2 to 3 (1 kg x 450 J/kgK x 280 K / 1.5 kW = 84 s). This strengthens the guardian case.
- Missing failure mode: spontaneous breakage of tempered glass from nickel sulphide inclusions, a known consumer complaint about glass lids. It matters here because the shattered-dome scenario drops a lithium cell toward hot oil. Ask about heat-soak testing (VERIFY-NEXT item 38).
- Missing failure mode: natural draft of fan-off dome gas through the puck (section 16.2 note). A gravity flap would also keep steam out of the electronics in abuse case 5.
- The 11.1 statement "a black 240 mm pan emits 207 W" is gross emission. Net upward exchange at e = 0.9 is about 170 W. The comparison with the exhaust still roughly holds.
- Oilvent's 920 g and the ordinary-lid weights are recalled competitor figures and are untagged or [MED]. They are now in VERIFY-NEXT item 40.

**Overall.** The arithmetic is unusually clean: no calculation error was found in about 30 re-derivations. The weaknesses are model idealisations presented with more confidence than they deserve: the shield factor, the orifice leak law, the closed-lid condensate, and the fan-off abuse temperatures. There is also one design-logic conflict, the fire-trip threshold against the gas exhaust temperatures. Every doubtful item is now in VERIFY-NEXT (items 31 to 40).
