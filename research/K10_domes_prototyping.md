# K10 - Dome sourcing (prototype and production) and fast prototype fabrication plan

PanHalo V2 ("coaxial air-wash puck"). Report date 23 Nov 2026. Written without web access.

**Confidence tags.** [HIGH] = standard, well-established value or plain arithmetic. [MED] = recalled from datasheets or catalogs; plausible, verify before committing money. [LOW] = uncertain; must be verified. Every catalog price, part number and lead time in this report is recalled, not checked. Where one tag sits in a table's "Conf." column it applies to the whole row.

**Consistency with sibling reports.** Glass geometry, mass and production price follow K12 section 3.5 and K09 section 3. Temperatures follow K09 section 2. Instrument and test lists overlap K03 and K09. This report adds the prototype sourcing routes, hole-making methods, fabrication services and the build plan, and it does not repeat those reports' derivations.

---

## 0. Executive summary

1. **Glass is the long pole, and it is cheap. Order factory samples in week 0.** A Chinese lid factory can drill a custom centre hole into one of its *existing* 30 or 32 cm high-dome lids before tempering. If we accept the factory's existing curvature, no new tooling is needed. Expect roughly $10-30 per piece plus a $100-300 set-up fee and $60-150 courier, in 2-5 weeks [LOW]. That sample is the alpha dome and the cosmetic dome. Nothing bought on Amazon is a tempered dome with a 105 mm hole, and tempered glass cannot be cut afterwards.
2. **Fastest functional mule (this weekend): a 12 in (305 mm) stainless "basting cover" or cheese-melting dome**, with the centre cut out using a 4-1/8 in (105 mm) bi-metal hole saw. These cost $12-30 [MED] and take any hob, gas included, and every abuse test. They are opaque, so use them for thermal, flow, pressure, noise and sear tests. An aluminium wok lid (13-14 in, $12-25 [MED]) is the alternative if a basting cover will not fit the pan.
3. **Best-looking clear prototype within 2 weeks: a free-blown or vacuum-formed 3 mm polycarbonate cap** at the exact CAD geometry (300 mm, 61 mm full-cap rise, sphere radius about 214 mm), with the hole cut by router or hole saw. Do not laser-cut PC. It films beautifully but is **usable hot only on induction or electric with the fan running** (dome at 78-88 °C in that condition per K09; PC HDT is about 130-140 °C [MED]). Free-blown *acrylic* is optically even better, but only for cold photo props: acrylic softens at 90-105 °C [HIGH].
4. **A clear, hot-capable flat alternative in 1-3 weeks:** a waterjet-cut or core-drilled 3.3 mm Borofloat (borosilicate 3.3) disc, 300 mm with a 105 mm hole, about 460 g, $80-200 [LOW], on a 40-60 mm stainless or silicone skirt. Annealed borosilicate takes about a 150 K gradient (computed below) but breaks into shards. Prototype only.
5. **Hole rule.** The common fabricator guideline is hole diameter ≤ 1/3 of the glass's narrow dimension [MED]. That gives **100 mm** for a 300 mm dome; 105 mm is 35% and 110 mm is 37%. The 97.5 mm ligament (24 t at 4 mm) is far beyond the edge-distance rules (≥ 2 t [MED]). Because the 1/3 rule was written for rectangular lites, the real risk is tempering quality at the hole bore. **Specify 100-105 mm, polished and arrised, in 4 mm glass, and design the collar to clamp the glass axially** so the gasket does not depend on the ±0.5-1 mm hole tolerance.
6. **Production dome:** tempered soda-lime, 4 mm (3.2 mm as an option), bent and tempered after cutting and edging, 739 g / 591 g [HIGH, arithmetic]. Prices: $2.60-5.00 at 1k and $1.90-3.70 at 5k [MED, per K12], about $4-8 at 500 [LOW], plus a bending mould of $300-1,500 [LOW] only if we insist on our own curvature. Buy the glass and the silicone rim from the same lid factory as one assembly.
7. **Module fabrication:** MJF PA12 dyed black is the right default for puck shells (JLC3DP about $10-30 per part plus shipping, about 7-12 days door to door [LOW]; Xometry, Protolabs or Craftcloud in the US at $60-200 per part, 3-7 days [LOW]). Print the fan deck and hot ring yourself in PPS-CF or PA-CF on an enclosed hardened-nozzle printer (Bambu X1C/X1E/H2D class or Qidi with a heated chamber), then anneal. Stainless collar, tray and basket come from OSH Cut or SendCutSend (304, 0.6-1.0 mm, 3-7 days), or from COTS stand-ins: 100 mm mousse or tart rings, perforated tart rings, basket tea infusers, sink strainers.
8. **Budget.** Weekend flow mule about $120-200 in parts plus about $60 of tools. Alpha prototype $800-2,000 over 3-5 weeks [corrected by auditor: line-item sum]. Three to five cosmetic units $1,500-3,500 over 4-7 weeks. A validation instrument kit is about $400-1,100 (section C7) [corrected by auditor].

---

## 1. Reference geometry and the numbers every dome option is judged against

| Quantity | Value | Basis | Conf. |
|---|---|---|---|
| Dome outer diameter | 300 mm (rim silicone OD about 324 mm) | CAD / K12 | HIGH |
| Centre hole | 104-110 mm briefed; **100-105 mm recommended** (section B3) | | HIGH |
| Sphere radius | about 214 mm | silhouette study | HIGH |
| Rise from glass edge to hole edge | 55 mm | z(52.5) − z(150) = 207.5 − 152.6 = 54.9 mm | HIGH |
| Rise of the equivalent closed cap | 61 mm | R − z(150) = 214 − 152.6 | HIGH |
| Net glass area (zone of sphere) | 2πR·h = 2π·214·54.9 = **0.0738 m²** | | HIGH |
| Flat blank needed before bending | [corrected by auditor] The net dome (0.0738 m²) has about 19% more area than a flat 300 mm annulus with a 105 mm hole (0.0620 m²); the earlier "4%" compared the net dome with a full disc that still had no hole. The meridian arc length gives a blank of about 332 mm. The factory sets the real blank size (somewhere between 300 and 332 mm) and the thinning. Ask for both | | MED |
| Air volume under the closed cap | πh(3a² + h²)/6 = π·61·(67,500 + 3,721)/6 = **2.27 L** | | HIGH |

**Mass of a 0.0738 m² dome by material and thickness** (m = A·t·ρ):

| Material | ρ (kg/m³) | t | Mass | Conf. |
|---|---|---|---|---|
| Tempered soda-lime | 2,500 | 4.0 mm | **738 g** | HIGH |
| Tempered soda-lime | 2,500 | 3.2 mm | **590 g** | HIGH |
| Borosilicate 3.3 | 2,230 | 3.3 mm | 543 g (flat disc with hole: 457 g) | HIGH |
| Polycarbonate (formed from 3 mm; average about 2.6 mm after stretching) | 1,200 | 2.6 mm | **230 g** | HIGH |
| 304 stainless (basting cover, 0.6 mm, about 0.08 m² with flange) | 7,900 | 0.6 mm | about 380 g | MED |
| PMP (TPX) moulded | 833 | 3.0 mm | 184 g | HIGH |
| PPSU moulded | 1,290 | 3.0 mm | 286 g | HIGH |

**Thermal-shock capacity, first-order.** Constrained thermal stress is σ = E·α·ΔT/(1 − ν).

- Soda-lime (E 70 GPa, α 9.0×10⁻⁶ /K, ν 0.22): **0.81 MPa per K** [HIGH].
  - Annealed, with a practical edge strength of 30-50 MPa: the glass tolerates about **40-60 K** of gradient [MED].
  - Fully tempered, which adds about 90-120 MPa of surface compression on cookware lids [MED] (ASTM C1048 minimum is 69 MPa [HIGH]): about **150-220 K** [MED].
- Borosilicate 3.3 (E 64 GPa, α 3.3×10⁻⁶ /K, ν 0.20): **0.26 MPa per K** [HIGH]. Annealed, it tolerates about **120-180 K** [MED].

K09 puts the glass at 88-103 °C in normal use and up to 160-180 °C with the fan off on gas, against a cold-tap rinse at about 15 °C. That is a 75-165 K step. **Annealed soda-lime fails that duty. Tempered soda-lime and annealed borosilicate pass it.** [corrected by auditor] The fan-off step of 145-165 K sits near the bottom of the tempered range (150-220 K) and near the top of the annealed-borosilicate range (120-180 K; Schott gives a long-term gradient resistance near 110 K and a short-term thermal-shock figure near 175 K for thin Borofloat, recalled). Both are **marginal at the fan-off abuse case, not clear passes**. A fan-off cold-rinse cycle on gas must be part of glass qualification. This single calculation rules out lamp shades, cake domes and US "pyrex"-brand bowls as hot prototypes (see A1).

---

## Part A - Prototype domes the founder can get in days to 2 weeks

### A1. Survey of options

Price and size values are recalled typical Amazon, restaurant-supply or vendor values [LOW-MED]. "Hole OK" means a 100-110 mm centre hole can be made by the founder.

| # | Option | Typical size / rise / mass | Price | Hole OK? | Heat capability | Looks | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | **Universal silicone-rim tempered glass lid** (stepped silicone or stainless rings, fits 8-12 in) | 28-32 cm, rise 20-40 mm, 0.7-1.1 kg [MED] | $12-30 [MED] | **No.** Tempered: drilling or sawing shatters it | Excellent | Good | Use only as a *rim donor* or a fit gauge. One variant is useful: lids that are a silicone body with a small tempered glass window (15-20 cm) can lose the window, leaving a silicone ring with a big hole. Bridge it with a printed or aluminium adapter [LOW on availability] |
| 2 | High-dome glass lid (wok / "C-type high dome") | 30-34 cm, rise 60-100 mm | $15-35 [LOW] | No (tempered) | Excellent | Very good | Shape and size reference for the factory RFQ only |
| 3 | **Stainless restaurant basting cover / cheese-melting dome** | 9, 10, 12 in; rise about 60-90 mm; 0.5-0.8 mm 18/8 or 430 stainless; 300-450 g | $12-30 [MED] | **Yes.** Bi-metal hole saw 4-1/8 in (105 mm) or 4 in (102 mm), or nibbler | Any hob, any abuse | Opaque, "kitchen-equipment" look | **Fastest functional mule (A2)** |
| 4 | Aluminium wok lid (spun, wooden knob screwed through centre) | 13-14 in (33-36 cm), rise 80-110 mm, about 300-450 g | $12-25 [MED] | Yes. The easiest to cut of all; 1 mm aluminium | Any hob (aluminium is fine for a mule) | Opaque, tall | Mule if the basting cover is too small for the pan. Its deeper rise changes dome volume (+60-180% for 33-36 cm at 80-110 mm rise) [corrected by auditor] |
| 5 | Stainless wok lid / domed cloche | 30-36 cm | $20-40 [LOW] | Yes, but thicker sheet is harder to cut | Any | Opaque | Same as 3-4 |
| 6 | Vented **borosilicate glass microwave plate cover** with silicone knob in a centre hole (the brief's "Cuchina Safe"-style) | Usually 25-28 cm (10-11 in), rise 50-70 mm, about 0.5-0.7 kg [LOW] | $15-35 [LOW] | Possible: annealed borosilicate takes a **diamond core bit (105 mm tile bit) with water at slow speed**, drilled from both sides. It already has a centre hole for a pilot. Risk of chipping | Annealed boro: about 120-180 K gradient (section 1). Hot-capable | Excellent, clear | **Good clear hot dome for 10 in pans only.** Too small for 12 in. Confirm that the product is borosilicate and *not tempered* before drilling |
| 7 | Borosilicate bowls / lab glass (crystallising dishes, bell jars, watch glasses) | Lab crystallising dishes usually top out near 190-230 mm; bell jars are tall [LOW] | $40-200 [LOW] | Core-drillable (annealed) | Good | Lab look | Wrong sizes. **Note: US "pyrex"-brand bowls are tempered soda-lime and cannot be drilled; European PYREX is borosilicate** [MED] |
| 8 | **Glass pendant-lamp dome shades** with fitter hole (1-5/8 in, 2-1/4 in or 3-1/4 in fitters) | 10-14 in, shallow "schoolhouse" or dome shapes | $25-70 [LOW] | Enlargeable with a diamond core bit | **Annealed soda-lime: thermal-shock hazard.** A 50-60 K gradient (hot centre, cool rim, or a splash) gives 40-50 MPa and can crack it, and it breaks into knife-edged shards. Rare borosilicate lantern globes exist | Beautiful | **Cold photo props only. Never on a hot pan** |
| 9 | Clear **polycarbonate domes**: bird-feeder "weather guard" baffles (14-18 in), PC dome suppliers, light-diffuser domes | Baffles about 35-45 cm, rise 50-100 mm, 1.5-3 mm PC [LOW]; security-camera domes are mostly ≤ 150-200 mm, too small | $20-50 [LOW] | Yes: hole saw at low speed, or router with template | Usable to about 115-125 °C continuous [MED]. Induction/electric with fan on only (K09) | Decent; often scratched, tinted or seamed | Back-up clear mule. Check that the material is PC, not acrylic or styrene (an acrylic baffle will sag) |
| 10 | Clear **acrylic (PMMA) domes** / hemispheres from dome suppliers | Hemispheres are too tall (150 mm rise at 300 mm); shallow caps exist from free-blowing houses | $40-120 [LOW] | Yes; laser or router is fine for acrylic | **Vicat / HDT about 90-105 °C [HIGH]: unsuitable hot.** Crazes with oil and alcohol cleaners | Best optics | Cold photo props only |
| 11 | Collapsible silicone microwave covers | 25-29 cm, silicone wall plus a PP centre plate with vents | $8-15 [MED] | The PP plate can be cut | PP centre about 100-120 °C: **no** | Cheap-looking | Not useful, except to cut the food-grade silicone wall as a flexible skirt or rim test piece |
| 12 | **Custom flat tempered disc with centre hole** from a US custom-glass shop or online cut-to-size vendor, plus a printed or silicone skirt | 300 mm, 4-6 mm. Mass of flat disc with 105 mm hole: 621 g at 4 mm, 931 g at 6 mm [HIGH] | $60-150 including hole [LOW] | Hole cut *before* tempering by the shop. Rules: hole Ø ≥ t, hole edge ≥ 2 t from glass edge [MED] | Excellent | Flat, "lab" look | Valid hot clear option. Snags: many US tempering lines only take ≥ 3/16-1/4 in (5-6 mm) glass [MED], which is heavy, and lead time is 1-3 weeks. The skirt must be stainless or silicone, not printed plastic, near a gas flame |
| 13 | **Waterjet-cut or core-drilled annealed borosilicate (Borofloat 33) disc** | 300 mm, 3.3 mm (or 5 mm), about 457 g at 3.3 mm | $80-200 from technical-glass / optics vendors or local waterjet shops [LOW] | Yes, cut before delivery | Good (annealed boro) | Clear, flat | **Best clear, hot-capable prototype for the alpha if factory samples are late.** Shards on breakage. Prototype only |
| 14 | **DIY or outsourced vacuum-formed 3 mm PC** over a buck | Exact CAD geometry; about 230 g | Sheet $30-60 (24 × 24 in, 3 mm, clear) [MED]; outsourced forming $50-200 plus buck [LOW] | Yes: router or hole saw | As 9 | Good. Buck texture prints through on the inside unless polished | **Recommended clear dome for video (A3)** |
| 15 | **Free-blown 3 mm PC (or acrylic) cap** | Natural spherical-cap shape, the same as our dome | DIY $50-100; outsourced $100-300 [LOW] | Yes | PC as 9; acrylic cold only | **Best optics.** No tool contact, so no tool marks | **Best-looking clear dome** (A3) |

**Why the basting cover beats the wok lid as the mule.** Its 60-90 mm rise is closest to our 61 mm cap. The extra volume for a 75 mm cover is π·75·(67,500 + 5,625)/6 = 2.87 L versus 2.27 L (+26%) [HIGH arithmetic; LOW input: the 75 mm rise is recalled, and basting covers are often steeper-walled than a spherical cap, so measure the real volume by water fill] [corrected by auditor]. Restaurant covers come in exact 12 in sizes. Stainless survives gas, the fan-off abuse test and a cold rinse.

### A2. Recommendation 1 - Fastest functional mule: stainless basting cover with a 105 mm hole

**Buy (Amazon Prime or restaurant supply; 1-3 days):**
- 12 in stainless basting cover / melting dome, preferably one with a welded or riveted centre handle. The handle comes out with the hole. $12-30 [MED]. If the founder's pan is a 10 in, also buy the 10 in size.
- Bi-metal hole saw, **4-1/8 in (105 mm)**, plus a large arbor with pilot bit. Brand-name (Milwaukee, Lenox, Diablo, Starrett) about $20-40 plus a $15-25 arbor [MED]. The 4 in (102 mm) and 4-1/4 in (108 mm) sizes are also standard [MED]. The hole must be at least the collar OD plus 2 × gasket thickness: 101.6 mm tube + 2 × 1.6 mm = 104.8 mm, so 105 mm suits a 4 in tube collar.
- Cutting oil, deburring tool, half-round file, Kapton tape, clamps.
- Optional fallback: hand nibbler ($15-25, rated for about 18 ga mild steel / about 0.8 mm stainless [MED]) or a drill-driven nibbler ($25-45).

**Steps:**
1. Remove the handle. Grind off the rivets or spot welds with an angle grinder or Dremel cut-off wheel. Many covers have the handle centred, so the hole will remove the witness marks.
2. Make a backing buck: stack two layers of 3/4 in MDF, cut a 200 mm circle, and sand a gentle crown so it fills the dome's top. Thin stainless chatters and grabs if it is unsupported. Clamp the dome, crown down, onto the buck, and clamp the buck to the drill-press table.
3. Drill the pilot through the exact centre. Find the centre with a centre-finder or by marking three chords.
4. Cut with the hole saw at **about 40-60 RPM** (surface speed about 13-20 m/min; HSS-edged bi-metal saws are normally run at about 10-20 m/min in 304; at 100-150 RPM the speed would be 33-50 m/min, which is too fast) [corrected by auditor; MED]. Most bench drill presses do not go below about 200-300 RPM, so use a low-gear hand drill or a variable-speed press with firm feed and plenty of cutting oil. Let the saw cut; do not let it rub, because rubbing work-hardens 304. A hand drill works if the dome is clamped on the buck and you use the side handle.
5. Deburr, file and wrap the edge with a split silicone U-channel edge trim (McMaster or Amazon, 1/32-1/16 in panel range) so the edge is not a blade.
6. Add instrumentation holes: two 1/8 in holes at 1/3 and 2/3 radius for pressure taps (brass or stainless barbed fittings, or a silicone grommet with tubing), plus thermocouple pass-throughs. A step bit to 3/8 in (10 mm) is fine.
7. Rim: run a strip of 3-5 mm high-temp silicone sheet, or a split silicone tube, around the cover lip so it seals on the pan. Kapton tape holds it for the first tests.
8. Collar: a 2 in (50 mm) length of 4 in OD × 0.065 in wall 304 tube (McMaster; band-saw or hacksaw cut) [MED on availability], or a 100 mm stainless mousse ring. Clamp it with two silicone washers cut from 1/16 in sheet and a printed or aluminium clamp ring. Section C3 lists stand-ins for the basket.

Time: one afternoon once the parts arrive. Gas, abuse and soak tests are all allowed with this dome.

### A3. Recommendation 2 - Best-looking clear dome for photos and video

**Primary: the factory sample (real tempered glass)**, ordered in week 0 (section B6). If it arrives within 2-5 weeks, use it for every hero shot. Nothing else looks like the product.

**Bridge (inside 2 weeks): free-blown or vacuum-formed 3 mm clear PC at the CAD geometry.**

**Material.** 3 mm (0.118 in) clear PC sheet (Lexan / Makrolon / Palsun class), 24 × 24 in, with masking on both sides; $30-60 [MED]. Use uncoated sheet. The hard-coated (abrasion-resistant) grades crack when formed.

**Pre-drying (mandatory).** PC absorbs about 0.15-0.35% water. Formed undried, it blisters with steam bubbles [HIGH]. Dry at **120-125 °C for about 4-8 h for 3 mm** [MED], in the household oven with the masking removed. The sheet must be formed within about 30-60 min of leaving the oven, or it re-absorbs water [MED]. Check the oven with a thermocouple: hot spots above 135-140 °C start to warp the sheet.

**Route A - free-blowing (best optics, no buck):**
1. Make a clamp frame: two 12 mm plywood or aluminium plates, 400 × 400 mm, with a **300 mm circular opening**, bolted around the sheet with 12-16 bolts. Fit a 1/4 in air fitting in the bottom plate (or a plywood box below it) and a regulator able to set 0-0.3 bar (0-30 kPa), with a gauge.
2. Heat the clamped sheet in the oven to a **sheet temperature of about 175-200 °C** [MED]. The visual cue is a slight overall sag; check with an IR thermometer (PC ε about 0.9 [MED]).
3. Pull it out and blow immediately with about 5-20 kPa [LOW; tune on scrap]. Stop when the apex reaches **61 mm** against a height stop: a wire pointer on a bridge. The shape is naturally a near-spherical cap, which is our geometry.
4. Hold the pressure until the PC is below about 120-130 °C (60-120 s), then cool.
5. Trim the flange with a router and template, or a fine-tooth jig saw with the sheet supported. Cut the centre hole with a **hole saw at low speed with the dome supported on a buck**, or with a router and printed template using a single-flute O-flute bit. Then flame-free edge polish: scrape and sand 400 → 1000 → plastic polish. **Do not laser-cut PC.** It chars, yellows and emits toxic fumes [HIGH]. Most makerspaces ban PC in lasers for this reason.
6. Thinning: the cap area is 2πRh = 2π·214·61 = 82,000 mm² versus 70,700 mm² flat, a ratio of 1.16, so the average is about 2.6 mm. Free-blowing thins the apex most (to perhaps 2.0-2.3 mm [LOW]), and we cut the apex out anyway.

**Route B - vacuum-forming over a buck (repeatable, a little lower optics):**
1. Buck: a male cap, 300 mm diameter and 61 mm high. In order of preference: (a) an existing stainless or aluminium bowl or cover whose curvature is close (the stainless basting cover itself if its shape is close); (b) MDF turned on a lathe or CNC-routed, sealed, and sanded to 400 grit; (c) cast plaster or Hydrocal. A printed PLA buck softens at about 60 °C and will mark the inner surface. PETG and ASA are marginal. A high-temp resin or plaster-skinned print works.
2. Vent holes: 1 mm holes at the base and in low spots of the buck.
3. Machine: the forming area needs to be at least 350 × 350 mm. Desktop Mayku-class formers are too small [MED]. A Formech-class 450 × 450 mm machine at a makerspace or school shop works. Or build a DIY platen: a 450 × 450 mm pegboard box on a shop-vac, with the oven-heated sheet in a frame lowered by hand.
4. Webbing: a round dome on a square sheet webs only if the frame-to-buck gap is large. Keep the clamp frame within about 25-40 mm of the buck, or use a round clamp ring [MED]. With a 61 mm rise on 300 mm (height-to-diameter ratio 0.2), webbing should not occur.
5. Trim and cut the hole as in Route A.

**Outsourcing.** Local sign and display thermoformers and packaging thermoformers will free-blow or drape-form a few domes for $100-300 plus the buck in 1-2 weeks [LOW]. It is worth one phone call; ask for "free-blown polycarbonate dome, 12 in diameter, 2.4 in rise".

**Rules for using the PC dome.** Induction or electric only, fan running, pan at 230 °C or below, never unattended (K09: dome at 78-88 °C in that condition, against an HDT of about 130-140 °C). With the fan off it reaches 120-140 °C and will sag. The air-wash film helps. Clean with water and mild soap only; alcohol and some degreasers craze PC [HIGH]. **For hero video of an actual sear, use the real glass sample.**

### A4. Summary choice

| Need | Dome | Lead time | Cost |
|---|---|---|---|
| Thermal, flow, pressure, noise, sear, gas abuse | Stainless 12 in basting cover with 105 mm hole | 1-3 days | $12-30 + tools |
| Smoke visualisation with a laser sheet (cold or induction) | Free-blown or formed PC cap | 1-2 weeks | $50-200 |
| Clear and hot-capable, any hob | Borofloat 3.3 mm flat disc with 105 mm hole + stainless skirt | 1-3 weeks | $80-200 |
| Hero photos, video, alpha, pilot | **Factory tempered sample with custom hole** | 2-5 weeks | $150-500 per lot (B4 basis) or $260-1,050 for 10-20 pcs (section 0 basis) [corrected by auditor: reconcile with the quotes] |
| Cold photo props | Free-blown acrylic or lamp shade | 1-2 weeks | $30-150 |

---

## Part B - Production dome

### B1. How tempered-glass cookware lids are made

The process below is [HIGH as a process description]; the numbers within it are tagged.

1. **Cut.** Float glass (soda-lime; cookware lids usually 3-5 mm, most commonly 4 mm [MED]) is CNC-scored into a circle on a cutting table and broken out.
2. **Edge.** The edge is ground (pencil or C-edge, sometimes polished) on automatic round-edging machines. Every chip or vent left at an edge becomes a fracture origin after tempering.
3. **Holes, before tempering.** Knob and vent holes (usually 5-10 mm) are diamond core-drilled from both sides on twin-head drilling machines. Large openings are cut by CNC glass machining centre or waterjet, then the hole edge is ground and arrised. **No cutting is possible after tempering.**
4. **Wash, optional print.** Logos are printed in lead-free ceramic enamel frit, which fuses during tempering.
5. **Heat, bend and temper.** In a continuous bending-tempering furnace the blank is heated to about 620-680 °C [MED]. It is press-formed between upper and lower moulds, or sagged onto a ring, then air-quenched from both sides. Cookware lids are usually press-bent; the moulds are cheap steel or ceramic-fibre-faced tools ($300-1,500 [LOW], K12).
6. **Assembly.** Rim (stainless band or silicone) and knob (screw through the hole) are fitted.
7. **QC.** Visual inspection (stones, bubbles, chips), dimensions, polariscope stress check, batch fragmentation and thermal-shock samples, optional heat-soak.

**Lid construction families** (factory naming varies; verify with suppliers [LOW]):
- **G-type:** glass with a crimped stainless band that has a flat outward flange, the commonest "standard" lid.
- **C-type:** stainless band with a C-section crimp, often paired with a high dome.
- **Silicone-rim:** glass edge pressed into a moulded silicone rim, either a narrow single-size bead or a **stepped "universal" rim** fitting several pan sizes.
- **Rimless:** edge-polished glass only. Cheapest, chip-prone.

**PanHalo uses the silicone-rim universal construction**, which these factories already make.

### B2. Thickness, mass, rise

- **4 mm: 738 g. 3.2 mm: 590 g** [HIGH]. Factories routinely temper 4 mm lids. 3 to 3.2 mm lids exist at smaller diameters [MED]. For a 300 mm domed part with a large hole, ask for fragmentation data before choosing 3.2 mm.
  - Air tempering gets harder below about 3 mm, because the achievable centre-to-surface temperature difference falls with thickness.
  - A thinner temper means lower surface compression and coarser fragments.
- **Rise.** Standard 28-30 cm lids rise 30-45 mm. High-dome lids rise 60-100 mm [MED]. **Our 55 mm (61 mm full cap) is within normal press-bending capability.** Lower is easier, so if the CAD can live with 45-50 mm, glass quality and price improve slightly [LOW].

### B3. Hole design rules for tempered glass, applied to our 105 mm hole

Common fabricator rules [MED] (ASTM C1048 is the tempering and heat-strengthening spec; the hole rules come from fabricator and GANA-type guidance):

| Rule | Typical value | Our dome (4 mm) | Status |
|---|---|---|---|
| Minimum hole diameter | ≥ t (often ≥ 6 mm) | 100-110 mm | OK |
| Hole edge to glass edge | ≥ 2 t (some shops 3 t or 6-10 mm) | 97.5 mm = 24 t | OK by a wide margin |
| Hole to hole | ≥ 2 t | One hole | OK |
| **Maximum hole diameter** | **≤ 1/3 of the narrow dimension** | 1/3 × 300 = **100 mm**; 105 mm = 35%; 110 mm = 37% | **Marginal** |
| Hole edge finish | Ground, arrised; no chips > about 0.5-1 mm | Specify fine-ground, polished, 0.5-1 mm arris both sides | Specify |
| Fragmentation (EN 12150-1 style) | ≥ 40 particles in any 50 × 50 mm square for 4-12 mm glass [MED] | Test by batch | Specify |
| Surface compression | ≥ 69 MPa (10,000 psi) fully tempered, ASTM C1048 [HIGH] | Ask for polariscope data | Specify |

**Interpretation.** The 1/3 rule protects narrow ligaments in rectangular lites. Our ligament is 24 t wide, so the geometric stress concentration is not the issue. The issue is **quenching the bore**. Quench air reaches the inside of a 100 mm hole less evenly, so hole-edge compression can come out lower and the hole becomes the weakest spot. This is the main reason a factory will push back, and it is solvable.

**Precedents** (large openings in tempered glass are routine):
- Tempered gas-hob tops with 60-100 mm burner cut-outs in 6-8 mm glass.
- Round tempered tables with 50 mm umbrella holes.
- Island range-hood glass canopies with large chimney cut-outs.

These are [MED] as categories. K12 also cites halogen-oven lids [MED]. I am not certain those are a tempered glass disc with a large hole; verify.

**Recommendation.**
- Specify **100-105 mm**, with 105 mm allowed if the factory accepts it, in **4 mm**.
- Ask for the polariscope check and a fragmentation test that includes the zone at the hole.
- Do *not* ask for 110 mm.
- Design the collar to **clamp the glass axially**: flange above, nut or bayonet ring below, silicone washers 1.5-2 mm thick on both faces. The radial gap is then a loose fit (2-4 mm per side) and does not seal. [auditor note: with a 100-105 mm hole this caps the collar OD at about 92-101 mm, so the 4 in (101.6 mm) tube used on the mule does not fit the production glass; resize the collar and air-wash annulus] This tolerates the hole tolerance of ±0.5-1.0 mm and dome waviness near the hole of 0.5-1 mm [LOW, K12], and it never puts metal on glass. A radially compressed grommet would need an impractical compression range.

### B4. Suppliers, MOQ, price, lead time

- **Where.** Glass lids for cookware are made in large volume in **Zhejiang (Yongkang / Wuyi / Jinhua cookware cluster)**, **Guangdong (Jiangmen / Chaozhou-Jieyang stainless kitchenware)**, and Jiangsu / Shandong / Hebei glass processors [LOW on the specific cities]. Lid factories frequently supply the silicone rim as well (K12).
- **Price** [K12, MED unless tagged]:
  - Samples: 20-50 pieces at $6-15 each plus a $150-400 fee.
  - 500 pcs: about $4-8 [LOW].
  - 1,000 pcs: $2.60-5.00.
  - 5,000 pcs: $1.90-3.70.
  - Glass with a fitted silicone rim at 1,000 pcs: about $4.50-6.50 [LOW].
  - MOQ: 1,000-3,000 per size is typical. Many factories accept 300-500 for a pilot at a premium [LOW].
- **Tooling.** None if we accept an existing curvature. A bending mould is $300-1,500 [LOW] if we need our own. A hole-drilling jig is negligible.
- **Lead time.** Samples 2-4 weeks (existing mould, custom hole) or 3-5 weeks (new mould). Production 25-40 days after sample approval [LOW]. Sea freight adds 4-6 weeks; air freight is costly for 1 kg of glass per unit.
- **RFQ wording.**
  - "30 cm (300 ±1.5 mm) tempered glass lid, 4 mm, high dome 50-60 mm. NO knob hole. ONE centre hole 100-105 mm ±0.5 mm, fine-ground and polished, arrised 0.5-1 mm both sides. Fitted stepped silicone rim for 26/28/30 cm pans, platinum-cured, heat-stabilised. Supply fragmentation, thermal-shock (ΔT ≥ 180 K) and heat-soak options. Food-contact declarations (FDA 21 CFR 177.2600 for silicone, LFGB/EU 1935/2004 for EU)."
  - Ask each factory: what is the largest centre hole they have tempered in 300 mm × 4 mm, and can they quote samples using an existing high-dome mould.

### B5. Safety standards and tests

[MED unless tagged; regulatory detail is in K11]

| Test | Reference | Typical acceptance | Note |
|---|---|---|---|
| Cookware general requirements | EN 12983-1 | Includes handle and knob strength and lid-related checks [LOW on whether its lid thermal-shock clause applies to our part] | Verify the clause list |
| Thermal shock | EN 1183 test method; industry lid specs | ΔT 160-220 K: oven-heat, then plunge into 15-20 °C water, no fracture [LOW on the exact ΔT] | Ask for ≥ 180 K. K09 T9: five cycles from a 290 °C pan to a cold tap |
| Fragmentation | EN 12150-1; GB 15763.2 in China | ≥ 40 particles in 50 × 50 mm (4 mm), no long splines | Include a square at the hole |
| Heat-soak (NiS inclusions) | EN 14179-1 | 290 ±10 °C for 2 h [MED] | Adds about 5-10% to cost [LOW]. [corrected by auditor] **Optional, not a fix for lid breakage.** NiS inclusions run at roughly one per several tonnes of glass, so they are rare in 0.74 kg lids. Reported lid "explosions" are mostly attributed to edge or rim damage, impact and poor temper, which heat-soak does not address [LOW]. Spend effort first on edge quality, rim protection and fragmentation and thermal-shock QC |
| Impact | Factory steel-ball drop, e.g. 227 g or 500 g ball from 0.5-1.0 m [LOW]; lid drop onto pan edge | No fracture | Define in our own spec |
| Lead / cadmium | ASTM C738 / FDA guidance if the glass is printed | Lead-free frit | Prefer no print on the glass. Brand on the puck |
| Silicone | FDA 21 CFR 177.2600; LFGB / EU | Post-cured | Platinum cure |

**Packaging against breakage.**
- Ship with the silicone rim fitted; it protects the edge, which is the fragile zone.
- Nest the dome convex-up in a moulded-pulp or EPS cradle that supports the glass on the rim and around the hole, with the hole edge bearing on nothing.
- Pack the puck and cartridges in a separate pulp insert so they cannot strike the glass.
- Qualify to **ISTA 3A** (parcel, under 70 kg) for direct-to-consumer and Kickstarter shipping [MED].
- Budget 0.5-1% breakage until the drop test proves it [LOW].

### B6. Alternatives to tempered soda-lime

| Option | Tooling | Piece price | Pros | Cons | Verdict |
|---|---|---|---|---|---|
| Pressed borosilicate | Press mould $3k-10k [LOW] | $2.50-5.00 [LOW] | 0.26 MPa/K: great thermal shock; 543-659 g | Usually annealed: breaks into shards; fewer lid suppliers | No |
| Injection-moulded PMP (TPX) | $25k-60k for a 300 mm part [LOW] | $3-6 [LOW] | 184 g, clear, light | HDT about 100-120 °C at 0.45 MPa [MED]; scratches; burns; sags fan-off | No |
| Injection-moulded PPSU | $25k-45k (K09) [LOW] | 3× glass | 286 g; survives about 180 °C; dishwasher-proof | Amber tint; scratches; not at a gas rim; price | Reserve for an "induction light" SKU |
| Stainless dome (drawn 0.5 mm) + glass window ring | Draw die $5k-15k [LOW] | $4-8 [LOW] | Indestructible, light (about 300 g) | Loses "see the food" over most of the area; looks like restaurant gear; windows add seals | No |
| Flat tempered disc + stainless skirt | Skirt die | Glass $2-3 | No bending | Heavier, less elegant | Fallback only |

**Conclusion.** Tempered soda-lime, 4 mm, existing high-dome curvature, 100-105 mm hole, from a lid factory with a fitted silicone rim.

### B7. Silicone stepped rim

**Process.**
- **HCR compression moulding** is the right route for a pilot and early volume: tool $1.5k-3.5k, piece $1.70-3.80 (K12) [MED].
- **LSR injection** suits 20k-plus units. The tool for a 324 mm ring is probably $15k-40k [LOW], with better consistency and flash-free parts.

**Fit to the glass.** Use a stretch or press-fit groove, the industry norm. Make the groove ID about 1-2% smaller than the glass OD, with a groove depth of 4-6 mm over the edge, plus an optional bead of FDA-compliant RTV silicone (an FDA-listed one-part RTV [MED]) if pull-off is an issue. **Do not overmould silicone onto the glass.** The glass OD tolerance (±1-1.5 mm) defeats the mould shut-off, clamping risks cracking, and the dishwasher-removable, replaceable rim is a feature in itself. K09 puts the rim at 150-250 °C on gas, so it is a wear part.

**Mass.** 130-218 g. The fin-lip profile saves about 90 g and $0.60 (K12).

**Steps.** The rim needs seats at pan lip diameters of about 255-265 mm (10 in), about 280 mm (11 in) and 300-310 mm (12 in), with the outer lip at about 324 mm [MED on pan dimensions; measure 5-10 real pans, because nominal size is usually the top outer diameter].

### B8. Rim strategy for gas stoves

The issue: when the burner is wider than the pan base, flames and flue gas roll up the pan wall to the lip. Silicone that overhangs the lip sits in 150-250 °C gas (K09). A dome at −5 to −15 Pa also draws flue gas inward through any rim leak:

Q = C_d · A · √(2Δp/ρ) = 0.6 × (0.2 mm × 950 mm) × √(2 × 10 / 0.78) ≈ 0.6 × 1.9×10⁻⁴ × 5.1 ≈ **0.6 L/s**, about 10% of normal flow, at 450 K gas density (ρ ≈ 0.78 kg/m³) [corrected by auditor]. This orifice formula is an **upper bound**. At Re of about 60 the flow through a 0.2 mm gap is laminar, and a seal land 1-5 mm long gives about 0.05-0.25 L/s (Poiseuille, μ ≈ 2.5×10⁻⁵ Pa·s). A local gap or a lifted rim can still approach the orifice value [MED].

Measures:
1. Minimise silicone overhang beyond the pan's outer lip: 8-10 mm or less.
2. Use a heat-stabilised platinum silicone rated 250 °C or more continuous (iron-oxide or comparable stabiliser) [MED].
3. Seal on the *inside* face of the pan wall where possible (the stepped seats), so the seal line is shielded from the flame by the pan wall.
4. Instructions and pictograms: "flame no wider than the pan base".
5. A later "Pro/gas" variant could use a stainless G-type band with a small hidden silicone seal.
6. Validate with K09 test T1: thermocouples at the rim underside on gas at three flame settings.

---

## Part C - Fast fabrication of the module

### C1. Online 3D-printing services

Parts: shell about 120 mm diameter × 35 mm, cap, knob, fan deck, cartridge frame. Shell volume at 2-2.5 mm walls is about 30-60 cm³.

| Service | Process / material | Typical price per shell-size part | Lead time (door to door, US) | Notes | Conf. |
|---|---|---|---|---|---|
| **JLC3DP** | MJF PA12 grey → dyed black; SLS PA12; SLA resins; some FDM | $10-30 | 7-12 days (3-5 production + 4-7 DHL) | Cheapest. Check that the dye is not just surface-deep on sanded edges. Duties/tariffs may apply | LOW |
| PCBWay | MJF / SLS PA12, SLA, CNC | $15-40 | 8-14 days | Similar to JLC | LOW |
| Craftcloud (aggregator) | MJF / SLS from many vendors | $30-80 | 5-10 days | Good price discovery | LOW |
| Xometry | MJF, SLS, SLA (incl. high-temp), vapour smoothing | $60-150 (+$15-40 smoothing) | 3-8 days | US; ITAR/quality paperwork available | LOW |
| Protolabs | MJF PA12 black, SLA, vapour smoothing | $100-200 | 2-5 days | Fastest; priciest | LOW |
| University makerspace (e.g. a CEID-type centre) | FDM, SLA (Formlabs), laser, sometimes waterjet / thermoformer | Material cost | Same day | First stop for FDM, SLA and laser parts | MED |

**Process choice.**
- **MJF PA12, dyed black, optionally vapour-smoothed** (AMT PostPro / DyeMansion VaporFuse class) for the puck shell, cap and knob. Smoothing gives a semi-gloss, sealed, wipe-clean surface close to a moulded part. PA12 HDT is about 175 °C at 0.45 MPa and 95 °C at 1.8 MPa [MED]. That is fine for the cool side (K09: shells 60-80 °C in abuse).
- **SLS PA12** is similar; white, dyed black.
- **High-temp SLA** (Formlabs High Temp: HDT about 238 °C at 0.45 MPa after post-cure; Somos PerFORM class about 260 °C [MED]) is good for a *hot-side test piece* such as the fan deck or hot ring. It is brittle, so avoid snap fits and threads in it. Standard SLA resins have HDT of about 50-70 °C [MED] and fail near the collar.
- **Clear SLA** (Formlabs Clear and similar) for the halo light-guide.

**Desktop printers for high-temp filaments** [MED]:

| Filament | Needs | HDT after anneal (0.45 MPa) |
|---|---|---|
| ASA | Enclosure | about 95-100 °C |
| PC | Enclosure, 260-300 °C nozzle | about 110-130 °C |
| PA6-CF / PA12-CF | Hardened nozzle, dry box, anneal | about 150-190 °C (PA12-CF lower) |
| PPA-CF | Hardened nozzle, about 300-320 °C nozzle | about 220 °C |
| PPS-CF | Hardened nozzle, about 310-340 °C nozzle, heated chamber helps, anneal | about 250-260 °C |

- Machines that handle these: Bambu Lab X1C / X1E / H2D (X1E and H2D have chamber heating) and Qidi Plus 4 / X-Max 3 class (heated chamber about 60-65 °C, nozzle up to about 350-370 °C) [MED].
- An open-frame printer is not suitable for PC, PA-CF or PPS-CF.
- **PPS-CF is the best printable stand-in for the production PPS-GF40 fan deck.**

### C2. Stainless parts

- **OSH Cut and SendCutSend** (US, instant online quote):
  - 304 stainless in about 0.025-0.060 in (0.6-1.5 mm); laser cutting plus press-brake bending, hardware insertion, sometimes tapping and deburring [MED].
  - Small flat parts (100 mm tray, ring blank) about $5-15 each in small quantity. Minimum order about $29 at SendCutSend [MED]. Lead 3-7 business days [MED].
  - **They cannot deep-draw cups.** So:
    - Tray: a flat disc with 3-4 bent-up tabs, or a cut disc pressed in a wooden die.
    - Perforated band: laser-slotted flat strip rolled around a pipe and spot-welded or tabbed. Use slots rather than many small round holes (K12).
    - Collar: a 4 in OD × 0.065 in 304 tube section (McMaster) [MED], turned or faced on a lathe, with a laser-cut flange ring welded or clamped to it.
- **Xometry sheet metal**: more processes (welding, finishing), 1-2 weeks.
- **Woven and perforated stock (McMaster)** [MED]:
  - 304 perforated sheet, 0.020-0.036 in, 1/16-1/8 in holes, 23-40% open area; 12 × 12 in $20-50.
  - 304 woven mesh 20×20, 40×40, 60×60 and 80×80; 12 × 12 in $15-35.
  - A grease mesh can also be cut from a $10 splatter screen.

### C3. Off-the-shelf stand-ins [LOW-MED on sizes; buy two or three sizes and measure]

| Part | Stand-in | Typical size |
|---|---|---|
| Collar (through the glass) | Stainless mousse / ring mould or cake ring; English-muffin rings; 4 in OD 304 tube | 80, 90, **100 mm** dia, 35-60 mm tall; tube 101.6 mm OD |
| Perforated band | **Perforated stainless tart rings** | 80-100 mm dia, 20-35 mm tall |
| Basket with flange | **Basket-style tea infusers** (fine mesh basket with rim); kitchen-sink strainer baskets | Infuser top flange about 85-100 mm, basket about 60-75 mm dia × 50-60 mm deep; sink strainer basket about 75-80 mm dia |
| Solid tray | Stainless condiment / sauce cup or its lid; small stainless ramekin; stainless coaster; laser-cut disc | Sauce cups about 60-80 mm top dia (2-4 oz); ramekins 75-100 mm |
| Grease mesh | Splatter screen, cut | |
| Pleated cartridge | Cut pleated HEPA-grade media plus carbon sheet from replacement room-purifier filters; cooker-hood carbon mat | |

### C4. Silicone gaskets

- **Sheet.** McMaster high-temperature silicone rubber sheet (rated to about 260 °C / 500 °F [MED]), 1/32-1/8 in, 40-60A; FDA-grade versions exist. Cut with a sharp knife, leather punches, or a laser. Laser-cutting silicone sheet gives silica dust but is common [MED]; check makerspace policy.
- **O-ring cord stock.** Splice by vulcanising kit or with cyanoacrylate plus polyolefin primer. Plain CA bonds silicone poorly [MED]. Better to buy standard AS568 O-rings in silicone sized to the groove.
- **Casting (rims, washers, U-grommets).** Platinum silicones such as Smooth-On Mold Star 15/30 (service to about 230 °C [MED]) or **Smooth-Sil 940** (food-contact rated [MED]), in moulds printed in PLA or PETG.
  - Some SLA resins inhibit platinum cure; seal them with clear coat or test first. Sulphur clays and latex gloves also inhibit [HIGH].
  - Degas, then post-cure about 4 h at 150-200 °C if the grade allows.
  - A full 324 mm rim needs a large mould. Print it in 3-4 keyed segments, or CNC it from HDPE or MDF.

### C5. Fasteners and inserts in hot plastics

- **Heat-set brass inserts** (tapered, M3/M4; McMaster or CNC Kitchen-style) work in PA12 (MJF/SLS), ASA, PC, PA-CF and PPS-CF. Set the iron about 20-40 °C above the polymer's melt or softening point. Dishwasher is irrelevant because the puck is wipe-clean.
- **Thread-forming screws for plastics** (Delta-PT / Plastite / Remform type) go straight into printed bosses. Rule of thumb: boss OD about 2-2.5 × screw diameter, pilot about 0.8 × d [MED].
- Use A2/A4 stainless screws.
- Avoid relying on printed-thread preload at 60-110 °C, because PA12 and PA-CF creep. **Make silicone the spring and plastic the stop.**

### C6. Bayonet-lock design for printed parts (puck to collar)

- Use 3 lugs at unequal angles (for example 115° / 120° / 125°), so the parts assemble one way only and the light ring indexes.
- Rotation 20-30°. Each lug runs up a **3-5° helix ramp** that axially compresses an O-ring or flat silicone gasket by 15-25%. The gasket supplies the preload.
- End each slot in a **0.3-0.5 mm detent bump** for the click, with a hard stop.
- Lugs 2.5-3 mm thick or more, root fillets R 0.5 mm or more, walls 2 mm or more.
- Radial clearance about 0.2-0.3 mm per side for MJF/SLS and 0.3-0.4 mm for FDM [MED].
- **Put the lugs on the stainless collar and the slots in the plastic puck.** The hot metal then carries the load at the slot faces, and the printed lug never becomes the hot, creeping part.
- FDM: orient the print so the lug load runs along the layers, not across them.
- Add a moulded-in orientation dot and a tactile ridge for blind twist-off.

### C7. Validation instruments (budget versions)

| Measurement | Budget choice | Price | Limits and tips | Conf. |
|---|---|---|---|---|
| Flow (absolute) | **Bag-inflation method**: a 50-100 L bag of known volume on the exhaust, timed; or a small nozzle flow bench (ISO 5801 / AMCA 210-style chamber + nozzle + differential sensor) | $10-60 | Bag method about ±10%. The bench gives the fan and cartridge P-Q curve (K04) | MED |
| Air velocity | Hot-wire anemometer, Testo 405i class (phone-linked) | $100-140 | Probe usually rated to about 50-60 °C; exhaust at 57-63 °C is borderline. Measure cool runs or use the bag method. Slot velocity about 2-3 m/s at 5 L/s through about 2,000 mm² | MED |
| Dome pressure (−5 to −15 Pa) | **Sensirion SDP810-125Pa** (±125 Pa, about 0.1 Pa resolution) + Arduino; inclined manometer. [corrected by auditor] Testo 510i: 1 Pa resolution but, as recalled, about ±5 Pa accuracy near zero, so it is **unsuitable** for −5 to −15 Pa (fan P-Q only) | $25-45 / $100-140 / $60-150 | Needs ≤ 0.5 Pa resolution; Magnehelic 0-0.5 in w.c. is coarse | MED |
| Fan P-Q to 500 Pa | Same SDP810-500Pa variant or Testo 510i | $30-140 | | MED |
| Room PM2.5 | 2-3 × Sensirion SPS30 or Plantower PMS5003 (or a PurpleAir / AirGradient unit) | $15-55 each | **Optical counters do not see below about 0.3 µm** [HIGH]. Most cooking particles by *number* are 20-100 nm [MED], so they are invisible; *mass* is mostly seen. Oil droplets and high RH bias readings. Use for relative A/B (lid on/off) only. Ultrafine particles need a CPC (TSI P-Trak class, rental or university lab) | MED |
| Odour / VOC | MOX TVOC meters (Sensirion SGP40/41 "VOC index") | $20-80 | Non-specific; humidity- and ethanol-sensitive; output is an index, not ppm; saturates. Qualitative only. For numbers rent a PID (ppb class), or run a blinded smell triangle test | MED |
| Temperatures | 4-channel K-type SD logger + 10 or more 30-36 AWG glass-braid thermocouples; or MAX31856 boards on a microcontroller | $40-200 + $2-6 each | Fix with Kapton tape or high-temp cement; shield from radiation | MED |
| Surface temperature | IR thermometer (budget $20-40; Fluke 62 MAX class about $100) | | Glass ε about 0.92 is fine. **Stainless ε 0.1-0.3 is unreadable; put a dot of high-temp black paint or Kapton on it** | HIGH |
| Noise (≤ 45 dBA at 1 m) | **miniDSP UMIK-1** USB mic with calibration file + REW (free) for A-weighting and spectra; or NIOSH SLM app (iOS) | $80-110 | Check against a class-2 94 dB/1 kHz acoustic calibrator if you can borrow one. Background ≥ 10 dB below the reading. Report at 1 m, four directions | MED |
| Mass, grease capture | Kitchen scale 0.1 g / 3-5 kg; 0.01 g pocket scale for filter-loading gravimetrics | $15-30 | | HIGH |
| Flow visualisation | Glycerin fog machine (400 W class) or vape (PG/VG); incense; smoke pen; 532 nm line laser 50-100 mW for a light sheet | $20-60 | Laser-safety glasses for the 532 nm source. Canola heated past its smoke point is the realistic test aerosol | MED |
| Containment | CO₂ tracer + SCD30/SCD4x (K03) | $30-60 | See K03 test 4 | MED |

Kit total: about **$400-1,100** if every line is bought (sum of the table) [corrected by auditor]. About $350-600 is reachable only by borrowing the anemometer, IR thermometer and sound meter.

---

## D. Recommended build plan

### D1. Track overview

| Week | Track 1: mule / function | Track 2: glass and looks |
|---|---|---|
| 0 | Order the basting cover, hole saw, tube collar, strainer, mesh, silicone sheet, instruments | **Send the RFQ to 3-5 glass-lid factories for custom-hole samples on an existing high-dome mould** (B4). Order the Borofloat disc as insurance |
| 1 | Build and run the weekend mule (thermal, flow, pressure, noise) on induction and gas | Dry and form or blow PC domes |
| 2-3 | Alpha puck: MJF shells ordered day 1; PPS-CF fan deck printed; OSH Cut stainless; cast gaskets; K08 electronics on dev boards | Factory glass samples in transit |
| 3-5 | Alpha on PC dome / Borofloat disc, then on the glass sample: full K03/K09 test list | Glass samples arrive; fit-check rim and collar |
| 4-7 | Cosmetic units | Vapour-smoothed shells, brushed or electropolished stainless, factory glass + rim |

### D2. Cost and lead-time tables [LOW-MED on all prices]

**(i) Weekend flow mule.** 1-3 days to parts in hand, 1-2 days to build.

| Item | Source | Cost |
|---|---|---|
| 12 in stainless basting cover | Amazon / restaurant supply | $15-30 |
| 4-1/8 in bi-metal hole saw + arbor (tool) | Hardware store | $35-60 |
| 4 in OD 304 tube, 2 in long; or 100 mm mousse ring | McMaster / Amazon | $10-40 |
| Perforated tart ring or tea-infuser basket + sauce-cup tray | Amazon | $10-25 |
| High-temp silicone sheet 1/16 in + edge trim | McMaster / Amazon | $25-40 |
| Splatter screen (grease mesh), carbon mat, HEPA media | Amazon | $20-35 |
| Fan: existing V1 blower or a 75 × 75 × 30 mm 12 V blower; USB-C PD 12 V trigger; PWM controller | Amazon / DigiKey | $20-40 |
| Puck and clamp ring printed in PETG or ASA (cold side, mule only) | Own printer or makerspace | $5-15 |
| Thermocouples + 4-channel logger + SDP810 pressure sensor (first part of the kit) | Amazon / DigiKey | $100-200 |
| **Total** | | **about $120-200 parts + $35-60 tools + $100-200 instruments** |

**(ii) Alpha prototype.** 3-5 weeks, gated by the glass sample. Work proceeds on the PC dome or Borofloat disc in the meantime.

| Item | Source | Cost | Lead time |
|---|---|---|---|
| Glass samples, custom hole, existing mould, 10-20 pcs, with rims if offered | Alibaba / lid factory | $150-500 incl. fee + courier | 2-5 wk |
| Borofloat 3.3 disc, 300 mm with 105 mm hole (insurance) | Technical-glass vendor / waterjet shop | $80-200 | 1-3 wk |
| PC sheet + drying + forming frame (2-3 domes) | McMaster / TAP / local | $60-150 | 1 wk |
| MJF PA12 black shell, cap, knob (2 sets) | JLC3DP (or Xometry if rushed) | $60-200 (US: $250-600) | 7-12 d (3-6 d) |
| PPS-CF or PA-CF filament, hardened nozzle (fan deck, hot ring) | Bambu / Polymaker etc. | $60-120 | days |
| High-temp SLA fan deck (backup) | Xometry / Protolabs | $80-200 | 3-7 d |
| Stainless collar flange, tray, perforated band, basket parts | OSH Cut / SendCutSend + McMaster tube | $80-200 | 3-7 d |
| Silicone casting (Smooth-Sil 940 / Mold Star) + moulds | Smooth-On distributors | $50-100 | days |
| Fan / motor / impeller (per K04) | DigiKey / Amazon / print | $30-100 | days |
| Electronics dev boards, cell, charger, NTCs, LEDs (per K08) | DigiKey | $80-150 | days |
| Inserts, screws, O-rings | McMaster | $30-60 | 1-2 d |
| Filter media (per K03/K09) | Various | $30-60 | days |
| **Total** | | **about $800-2,000** (2 units; the line items sum to $790-2,040) [corrected by auditor] | **3-5 weeks** |

**(iii) Three to five cosmetic units.** 4-7 weeks.

| Item | Cost (for 5) | Note |
|---|---|---|
| Factory glass + fitted silicone rim samples | $150-400 + $100-200 freight | The only path to a real look; same order as alpha if planned |
| MJF PA12 shells, vapour-smoothed black (5 sets × 3 parts) | $300-900 (China) / $800-2,000 (US) | Or SLA, sanded and painted, for gloss |
| Clear SLA halo light guides | $60-150 | |
| Stainless parts, brushed or electropolished | $150-400 | Electropolishing at a local plater; batch lot fee $100-200 [LOW] |
| Electronics PCBs (JLCPCB / PCBWay assembled) | $150-400 | Per K08 |
| Fans, cells, fasteners, gaskets, cartridges | $200-400 | |
| Retail-look packaging mock-up | $50-150 | |
| **Total** | **about $1,500-3,500** | |

---

## E. Challenges to the provisional architecture

1. **Hole 104-110 mm → 100-105 mm.** 110 mm exceeds the 1/3 guideline by 10%. Put the extra annulus area into the collar geometry rather than into the glass.
2. **Seal by axial clamp, not radial squeeze.** The glass-hole tolerance (±0.5-1 mm) and local waviness make a radial grommet unreliable. Use flange + silicone washers + bayonet nut, with a 2-4 mm radial clearance. As a bonus, the radial clearance can *be* the air-wash annulus inlet if designed so.
3. **The glass decides the product mass.** Dome 590-738 g + rim 130-218 g. The module target (≤ 350 g) is fine, but the product will weigh about 1.27-1.5 kg (K12). [auditor note: dome + rim + 350 g module adds up to only 1.07-1.31 kg; reconcile with K12's mass budget], heavier than Oilvent's 920 g. Push the factory for 3.2 mm with fragmentation proof; do not trade away tempered glass.
4. **Prototype in two tracks.** An opaque stainless mule for function now, and factory glass samples ordered now. A PC or acrylic "clear dome" must not be used for thermal sign-off. It runs cooler than glass with the fan on, sags with the fan off, and will mislead the heat-soak and gas tests.
5. **Gas rim.** The silicone rim at a gas flame is the weakest material point of the product. Minimise overhang, use a heat-stabilised grade, make the rim replaceable, and consider a stainless-band variant.
6. **Do not print a buck in PLA** for thermoforming. Do not laser PC. Do not use annealed soda-lime anywhere hot.
7. **Accept an existing factory curvature** (any 30 cm high dome of 50-60 mm rise) for the pilot. Adapt the CAD rise to it. That removes the bending mould and saves weeks.

---

## F. VERIFY-NEXT (prioritised, for the web pass)

1. **Glass-lid factories: custom-hole samples on an existing mould.** Searches: "tempered glass lid 30cm silicone rim OEM", "high dome glass lid 30cm C type", "glass lid custom center hole 100mm". Ask about the largest hole tempered in 300 × 4 mm, sample price and fee, MOQ, and 500/1k/5k price.
2. **Hole-size rule source.** Search "ASTM C1048 hole diameter one third", and fabricator design guides (GANA Glass Informational Bulletin on holes and notches; fabricator "tempered glass fabrication guidelines" PDFs). Confirm minimum hole Ø = t and edge distance 2 t.
3. **EN 12983-1 lid clauses and EN 1183 thermal-shock method.** Search "EN 12983-1 glass lid thermal shock"; check typical industry ΔT for lids (180 °C?). Also EN 12150-1 fragmentation counts for 3-4 mm and EN 14179-1 heat-soak parameters.
4. **12 in stainless basting cover dimensions** (diameter, rise, gauge, handle attachment). Search "12 inch stainless steel basting cover" (Winco, Update International, Thunder Group).
5. **Bi-metal hole saw sizes and speeds:** "4-1/8 inch bi-metal hole saw stainless RPM" (Milwaukee / Lenox speed charts).
6. **Borofloat 33 disc 300 mm with centre hole:** price and lead time from technical-glass / optics suppliers. Search "Borofloat 33 disc 300 mm custom hole", "borosilicate glass waterjet custom". Also check McMaster borosilicate disc sizes.
7. **Polycarbonate sheet forming data:** SABIC Lexan or Covestro Makrolon sheet thermoforming guide (drying time per mm at 120-125 °C, forming temperature range, free-blowing pressures).
8. **Bird-feeder baffle dome material** (Droll Yankees / Aspects weather domes: PC or acrylic? diameter and rise).
9. **Borosilicate microwave plate covers**: does any 10-11 in borosilicate (not tempered) vented cover exist, with its size? Search "borosilicate glass microwave cover silicone knob".
10. **MJF/SLS pricing and lead times**: JLC3DP MJF PA12 black price for a 120 × 35 mm, 40 cm³ part; Xometry/Protolabs vapour smoothing price; Formlabs High Temp resin and Somos PerFORM HDT datasheets.
11. **High-temp filament data**: Bambu PPS-CF, PPA-CF and PAHT-CF TDS (HDT, nozzle and chamber needs); Qidi Plus 4 specifications.
12. **OSH Cut / SendCutSend**: 304 gauges offered, bending limits, minimum part size, minimum order, current lead times.
13. **McMaster**: high-temp silicone sheet rating (°F), FDA silicone sheet, 4 in OD 304 tube wall options, perforated 304 sheet open-area options.
14. **Smooth-On Smooth-Sil 940** food-contact compliance and service temperature; Mold Star 30 maximum service temperature.
15. **Instruments**: Sensirion SDP810-125Pa datasheet (accuracy and zero offset); Testo 405i and 510i ranges and probe temperature limits; SPS30 / PMS5003 lower size cut-off; miniDSP UMIK-1 price.
16. **Precedents for large holes in tempered glass**: halogen-oven lid construction (glass vs plastic), island range-hood round glass canopies with chimney holes, gas-hob glass cut-out rules.
17. **Silicone rim**: LSR tool cost for a 324 mm ring (RFQ to 2-3 moulders); heat-stabilised platinum silicone grades rated 250-300 °C continuous.
18. **ISTA 3A** procedure summary and typical glass-lid pack designs (pulp vs EPS).
19. [auditor] Testo 510i accuracy near 0 Pa (recalled as ±0.05 hPa); SDP810 price.
20. [auditor] Bi-metal hole-saw speed chart for 4-1/8 in in stainless (auditor expects about 40-60 RPM).
21. [auditor] Real 12 in basting-cover rise and profile; measure volume by water fill.
22. [auditor] Factory sample pricing: reconcile $10-30 each + $100-300 fee (section 0) with $6-15 each + $150-400 fee (B4), and 2-5 vs 2-4 weeks.
23. [auditor] Factory blank diameter and thinning for a 61 mm-rise, 300 mm press-bent dome.
24. [auditor] Borofloat 33 temperature-gradient resistance (long-term, about 110 K?) versus thermal-shock resistance for 3.3 mm.
25. [auditor] Whether heat-soak is offered for bent cookware lids; root causes cited in glass-lid recalls (edge damage vs NiS).
26. [auditor] Production price per glass dome ($2.60-5.00 at 1k), compared with plain 30 cm tempered lids on Alibaba; this is the largest BOM line in this report.
27. [auditor] ASTM C1464 (bent glass) versus C1048 (flat) for the compression spec; EN 12150-1 fragmentation for 3 mm (recalled: 15 particles, not 40) if 3.2 mm is chosen.

---

## Independent audit notes

Auditor: independent review, 23 Nov 2026, no web access. Every check below is either re-derived arithmetic or the auditor's own recollection. Nothing recalled here has been verified against a source.

| # | Claim | Verdict | Reasoning |
|---|---|---|---|
| 1 | Net glass area 0.0738 m² | Agree | z(52.5) = 207.46 and z(150) = 152.63, so h = 54.83 mm and 2πRh = 0.0737 m². With a 100 mm hole it is 0.0746 m². |
| 2 | Masses 738 / 590 / 543 (457 flat) / 230 g | Agree | Re-computed. The flat annulus is 0.0620 m². PC: 3 mm ÷ 1.167 = 2.57 mm average. |
| 2b | Blank 0.0707 m², "stretch 4%" | Corrected | The ratio compared the net dome with a full disc. Net dome over flat annulus is +19%, and the meridian blank is about 332 mm. |
| 3 | 0.81 / 0.26 MPa/K | Agree | Eα/(1−ν): 70 GPa × 9e-6 / 0.78 = 0.808; 64 GPa × 3.3e-6 / 0.80 = 0.264. |
| 4 | Shock tolerance 40-60 / 150-220 / 120-180 K | Agree on arithmetic; verdict corrected | The ranges follow from strength ÷ (MPa/K). The 145-165 K fan-off step is marginal for both tempered soda-lime and annealed boro, so "passes" was over-confident. |
| 5 | 1/3 hole rule gives 100 mm | Agree (arithmetic); rule itself doubtful as applied | This is a recalled fabricator rule for flat rectangular lites. For a bent dome only the factory's tempering experience counts. Kept in VERIFY-NEXT 2. |
| 6 | 97.5 mm = 24 t | Agree | (300 − 105)/2 = 97.5; ÷ 4 = 24.4. |
| 7 | C1048 FT ≥ 69 MPa | Agree, with a caveat | Matches recollection (10,000 psi surface or 9,700 psi edge). C1048 covers flat glass, and bent glass falls under C1464. The [HIGH] tag is fair for the number only. |
| 8 | Production price $2.60-5.00 at 1k, mould $300-1,500 | Doubtful | All recalled. The price is plausible but is the biggest cost driver here. Section 0 tags it MED, which overstates the evidence for a recalled catalog price. |
| 9 | Samples $10-30 + fee + courier, 2-5 wk | Doubtful / inconsistent | It contradicts B4 ($6-15, $150-400 fee, 2-4 wk) and the $150-500 lot figure in A4 and D2 (10-20 pcs on the section 0 basis is $260-1,050). Flagged in A4 and added to VERIFY-NEXT. |
| 10 | 25-40 d production + 4-6 wk sea | Cannot assess | Plausible recalled value; already LOW. |
| 11 | Hole saw at 100-150 RPM | Corrected | 100-150 RPM × π × 0.105 m = 33-50 m/min, about 2-3× too fast for HSS teeth in 304. It would work-harden and burn the saw, the very thing the text warns about. Use 40-60 RPM. |
| 12 | 2.87 vs 2.27 L (+26%) | Agree on arithmetic; input doubtful | The 75 mm rise and cap shape are assumptions. The wok-lid "+40-80%" was corrected to +60-180%. |
| 13 | PC drying, forming, HDT, 2.6 mm | Agree (MED) | Matches recollection: dry at about 120 °C for several hours at 3 mm, form at 175-205 °C, HDT about 130-140 °C. A 400 × 400 mm frame may not fit a domestic oven, so check the cavity. |
| 14 | Acrylic softens 90-105 °C | Agree | HDT about 95-100 °C. Vicat is slightly higher (about 105-115 °C). |
| 15 | Rim leak 0.5 L/s | Corrected | It used ρ = 1.0 while claiming 450 K (ρ ≈ 0.78), giving 0.58 L/s. The flow is laminar (Re ≈ 60), so the orifice result is an upper bound. With a 1-5 mm land, about 0.05-0.25 L/s. |
| 16 | HCR $1.5-3.5k, LSR $15-40k | Cannot assess | Recalled. Plausible orders of magnitude. |
| 17 | MJF pricing and lead times | Cannot assess | Plausible; already LOW. Section 0 says Xometry/Protolabs take 3-7 days and the table says 2-8 days, a minor inconsistency. |
| 18 | HDT values for printable materials | Agree, with a caveat | Formlabs High Temp at 238 °C (0.45 MPa) matches recollection. HDT at 0.45 MPa is not a service temperature. At 1.8 MPa High Temp resin is about 101 °C, and PA12 about 95 °C. Use the 1.8 MPa value for loaded bayonet or collar parts. |
| 19 | Optical PM blind below 0.3 µm | Agree | It is in fact worse: low-cost sensors have poor counting efficiency below about 0.5 µm. A/B use only. |
| 20 | Testo 510i "marginal" | Corrected | Accuracy near zero is recalled as about ±5 Pa, which cannot resolve −5 to −15 Pa. Use the SDP810, zeroed before each run. |
| 21 | Budgets | Corrected | The alpha table sums to $790-2,040, not $700-1,400. The instrument table sums to about $400-1,100, not $350-600. The mule figure of $105-225 is close enough. The cosmetic figure is consistent. |
| 22 | Heat-soak 290 °C/2 h, "recommended" | Agree on the parameters; recommendation corrected | The EN 14179-1 parameters match recollection. Heat-soak does not address the edge-damage and impact failures that dominate lid breakage, and NiS is rare at 0.74 kg per part. Made optional. |
| 23 | Product mass 1.27-1.5 kg | Inconsistent | The stated components sum to 1.07-1.31 kg. Noted in E3. |
| 24 | 4 in tube collar vs 2-4 mm radial clearance | Inconsistent | A 101.6 mm collar does not fit a 100-105 mm glass hole with clearance. Noted in B3. |

**Missing failure modes (auditor):**
- **Metal-to-glass contact through collar misalignment or a fallen dome.** Axial clamping with silicone is right, but the collar must also be centred: a drop or knock can push the bore against the collar. Specify a compliant centring feature.
- **Clamp preload on tempered glass.** Over-tightening a bayonet against a wavy (0.5-1 mm) dome near the bore causes point loads. Limit preload by the gasket's hard stop (C6), not by torque.
- **Pressure-tap errors in a hot dome.** A stack effect of about 0.2 Pa across the 60 mm rise, plus a thermal zero drift in the sensor, matters at −5 Pa. Zero the sensor hot, with the fan off.
- **PC dome and steam.** With hot hydrolysis, PC hazes or crazes after repeated steam exposure at 80-100 °C. Expect the clear PC dome to degrade over many cook sessions.
