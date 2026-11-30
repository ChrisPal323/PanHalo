# R12. Food-safe filter media, carbon and the replacement cartridge (redesign round r4)

Job: research for brief 10.16 (no glass fibre near food; one replaceable cartridge with the pleat pack and the carbon). Written 30 November 2026.
Products: `R12_products.csv`. Every search and what it gave: `R12_search_log.txt`.

**How the facts were checked.** The page-fetch tool could not open any shop or maker site from this session (www.3m.com, www.filtrete.com,
www.ahlstrom.com, www.zoro.com, the MIT filter-media pages: "host not allowed" by the session's network policy). Every product fact below is
therefore **"seen in search-result text"** (the search tool reads the page and quotes it), not "page opened by me". Where the quote came from the
maker's own data sheet, the source says so. Numbers marked (calc) I worked out; the method is given. (est.) = estimate. UNCONFIRMED = nobody has
confirmed it.

---

## 0. In plain words

- **The good news: a glass-free filter media exists that is better than the glass one it replaces.** Polyester media carrying a thin layer of
  plastic nanofibres filters by its fibres alone, with no electric charge, so cooking oil cannot "switch it off". The best-documented one is
  **Fibertex Pleatex E-Flow 100S35NP0**: polyester with a nanofibre layer, 0.6 mm thick, **11 Pa at 5.33 cm/s, ePM1 55 to 60 % measured on
  fully discharged media** (maker's data sheet); Fibertex states its products contain no glass fibre. The glass-fibre or Trinitex media of R5
  needed 44 to 46 Pa for ePM1 70 %. Ahlstrom Flow2Save (glass-free, PFAS-free, nanofibre) offers ePM1 70 % and 80 % grades at about 21 and
  29 Pa (calc from its permeability). These come as **free samples from the makers**, not from a shop.
- **Nothing glass-free, uncharged and rated to 100 C is sold in a shop with data.** For the first build, in stock today, the best is the media cut
  from a **Filtrete MPR 1900 (MERV 13) furnace filter**: 3M states polypropylene (US listing). It is a charged media: about MERV 13 when new, but
  after the charge is gone (oil, heat) it catches only **about a quarter to a third** of fine smoke (calc, est.). Polypropylene takes 100 C
  without losing its shape (est.); it is the "fits and works" media for P1, not the product media.
- **Carbon:** a **mineral-bonded honeycomb block** (KLC International, 100 x 100 x 20 mm, about 1.5 mm cells), cored to the 66 mm plug, holds about
  **15 to 25 g of carbon** (est.) at about 15 Pa; it is wrapped on both faces in polyester scrim so no dust can fall. Loose pellets would cost
  about **210 Pa** (calc) and are out. Cut-to-fit carbon pads hold only about **3 g** in the same space (calc): a stop-gap only.
  Activated-carbon-fibre felt sheds brittle fibres and is rated to 100 C only: not used.
- **Food safety, honestly:** an air filter above food is not "food-contact". What we can say truthfully: every material in the air path is one
  that US food law already allows in contact with food (polyester, polypropylene, PTFE, silicone), there is no glass or mineral fibre, the
  carbon is closed in on both faces, and the pack is potted with **DOWSIL 748**, whose data sheet says that cured and washed it meets FDA
  21 CFR 177.2600 and which is in Dow's NSF 51 table.
- **Cartridge life: about 20 hours of fan running (est., range 10 to 40 h)**, set by the carbon. Range-hood makers say 120 to 150 hours for a much
  larger hood carbon filter; an air-fryer odour pad about 13 hours. The firmware counts fan hours and shows "change filter" at 20 h; the founder's
  smell test then sets the real figure.
- **Product cartridge:** a moulded polypropylene ring frame with the pleat pack potted in polyurethane or silicone, the carbon honeycomb pressed in
  above it between two scrims, and a moulded-on silicone lip. Factory cost about **USD 2.5 to 4 at 1,000 units and USD 1.2 to 2.0 at 10,000**
  (est., section 5). Comparable replacement filters sell for USD 10 to 25 each, so a 3-pack at USD 25 to 30 is a fair retail price (est.).

---

## 1. Glass-free particle media

### 1.1 What the media must do (from brief 10.16 and the lid definition)

- Pleated disc 138 mm, 46 pleats at 3.0 mm pitch, 10 mm deep, about 0.09 m² of media. Face velocity on the media: Low 4.4, Medium 5.7, High
  8.0 cm/s (calc: 4.0 / 5.1 / 7.2 L/s over 0.09 m²).
- Flat-sheet resistance **46 Pa or less at 5.3 cm/s** (keeps the fan points of R3/R5).
- Air at the filter on induction 87 to 104 C (est., lid definition section 8); design for 100 C continuous with margin.
- Thickness up to about 0.6 mm (pleat mouth then 1.8 mm, est.).
- No glass or mineral fibre (10.16 item 1); the maker states what it is made of.

### 1.2 Survey, class by class

| Class / product | Made of (maker's words) | Charged? What is left uncharged | Flat resistance at 5.3 cm/s | Thickness, stiffness | Temperature limit | Food / kitchen statement | Washable | Where today | "No fiberglass" on listing | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| **Filtrete MPR 1900** (3M), MERV 13 furnace filter | 3M US listing (16x20x4): **polypropylene**; 3M Canada (1 in): **polyester** (conflict, UNCONFIRMED per size) | **Yes** (3M FAQ: "positively and negatively charged fibers"). Uncharged ePM1 about 25 to 35 % (calc, est.: q 0.02 to 0.025 /Pa, typical of meltblown) | 8 to 20 Pa (est.: a MERV 13 1 in filter's media at its rated flow; not published). The MIT filter-media page has measured data but could not be opened | about 0.3 to 0.5 mm (est.); soft, folds easily, holds a crease poorly | **None published by 3M.** Polypropylene: charge drains at 90 to 110 C [R5]; fibres soften towards 150 C and melt at 160 to 165 C (recalled) | none | no | Amazon 4-pack 16x25x1 about USD 48 to 57 (Slickdeals post, undated); Walmart 4-pack USD 79.57 to 83.98; Staples 4-pack 24592649 USD 95.79 | no (no glass named; not stated "no fiberglass") | **First build, cold and induction tests** (section 6) |
| Honeywell F100F2020/U media air cleaner (4 in) | "Polypropylene Fibers" (Baker Distributing spec table) | charged (est.) | not published | deep 4 in pleats, coarse | none published | none | no | Baker Distributing | no | Same class as Filtrete; no advantage |
| Filterbuy MERV 13 "Smoke Allergy Defense" | "MERV 13 synthetic media", "electrostatically charged" | yes | not published | - | none | none | no | Best Buy, Walmart | no; says it lasts "3x longer than fiberglass" | Fibre not named: **rejected** (brief wants the maker's statement) |
| Nordic Pure MERV 13 | "electrostatically charged synthetic media", "synthetic poly blend" (Zoro text) | yes | not published | - | none | none | no | Zoro | no | Fibre not named: rejected |
| Parker DP-green 13 (commercial) | synthetic | charged (est.) | not published | 2 in pleats | **107 C (225 F)** | none | no | Parker (B2B) | - | Coarse frame; only use: a temperature reference |
| Camfil AP Thirteen | synthetic, MERV 13 | charged (est.) | - | - | 70 C | - | no | B2B | - | Too cold |
| **Fibertex Pleatex E-Flow 100S35NP0** | polyester with a nanofibre layer; "Fibertex products do not contain any glass fibre" | **No** (mechanical). **11 Pa, ePM1 55 to 60 %, "measured on fully discharged media"** (data sheet E-Flow 0225/0425) | **11 Pa** (maker); 900 l/m²/s at 200 Pa gives 11.8 Pa (calc: linear) | **0.6 mm**, 100 to 120 g/m², made for pleating | **Not published.** Polyester fibres take 120 to 150 C; the binder and the nanofibre polymer set the real limit (UNCONFIRMED) | none found | not stated | sample: fibertex@fibertex.com | yes (maker's statement) | **Product grade** (section 6) |
| Fibertex Pleatex 80AH13NP6 | nanofibre, non-charged, H13 | no | about half of glass H13 (maker) = about 50 Pa (est.) | 80 g/m² | not published | none | no | sample | yes | Too high a resistance for 46 Pa |
| **Ahlstrom Flow2Save F2S-PM170 / F2S-PM180** | "fully synthetic", gradient structure "enhanced with nanofibers", glass-free, PFAS-free (sell sheet) | Not stated as charged; ISO 16890 rating averages clean and discharged, so the discharged figure is at most the stated one (UNCONFIRMED) | **21 Pa / 29 Pa** (calc from 500 / 370 l/m²/s at 200 Pa), ePM1 70 % / 80 % | 110 g/m²; thickness not seen | not published | none | no | sample: filtration@ahlstrom.com | yes ("glass-free") | **Second product grade**; ask for discharged efficiency |
| Ahlstrom Trinitex HVAC P2S-F7 / F8 (R5's choice) | "mostly synthetic", "100 % polyester fibres on the surface ... minimal glass shedding" | no | 27 / 44 Pa | 0.45 to 0.50 mm | not published | none | no | sample | **no: it contains glass** | **Rejected under 10.16** |
| HIFYBER multilayer nanofibre media | synthetic, glass-free, "absence of fiber shedding", PFAS-free | **No charge**; ePM1 85 % | "half the pressure drop of glass" (no Pa figure) | pleatable | not published | none | no | info@hifyber.com | yes | Third sample to ask for |
| Hollingsworth & Vose "Synthetic IAQ" fully synthetic mechanical composite; NanoWave (polypropylene, mechanical, pocket filters) | synthetic; NanoWave polypropylene | mechanical | not seen | NanoWave too thick (pocket media) | not published | none | no | B2B | - | Not needed if Fibertex / Ahlstrom answer |
| Freudenberg Viledon pluratexx | "100 % thermally bonded polyester" | mostly charged in HVAC grades (est.) | not seen | - | not published | Freudenberg also makes food-and-beverage liquid media (Viledon nutritexx) | - | B2B ("request information") | - | Backup route |
| Sandler polyniq PBT / PPS | meltblown PBT (polyester) or PPS | - | - | - | about 200 C (Sandler) | - | - | B2B | - | Heat-proof meltblown; ask only if the polyester ones fail the oven test |
| **Spunbond polyester dust-collector media** (Donaldson, Camfil Dura-Pleat, Parker BHA Protura SB Nano, Airlanco) | 100 % spunbond polyester; Protura and others add a nanofibre surface | **No** (mechanical) | plain spunbond: not found; the 260 g/m² PTFE-membrane grade 200 m³/m²/h at 200 Pa = **about 190 Pa** (calc: too high). Nanofibre grades MERV 15 | 0.48 to 0.60 mm, **260 to 270 g/m²: stiff**, holds its own pleat (Protura "without backing") | **Donaldson 130 C; Protura 130 C (265 F); Airlanco 135 C (275 F)**; Donaldson food-grade PTFE-polyester 120 C continuous, 140 C peak | Donaldson sells a "Polyester AS PTFE Food" grade (dust-collector, not food contact) | **yes** (washable cartridges) | Camfil APC, Oneida Air, McMaster dust-collector cartridges | yes (100 % polyester) | **Best temperature record of the glass-free media, but too stiff and too tight**: 3 mm pitch by hand is doubtful, resistance likely over 46 Pa (UNCONFIRMED). Keep as the heat-proof fallback |
| **ePTFE membrane on polyester** (washable vacuum HEPA: Sanitaire, Electrolux; TTG TG1085 laminate; Gore) | PTFE membrane on PET spunbond | No | HEPA class: about 100 Pa or more (R5: 130 to 430 Pa for pleatable heat grades) | 0.3 to 0.5 mm | PTFE 250 C; PET backing 120 to 135 C [R5] | Donaldson's food-grade PTFE-polyester (dust collectors) | yes (membrane surface; can be rinsed) | vacuum spares shops | yes | **Rejected: 2 to 9 times over 46 Pa; sticky grease blinds a surface membrane** |
| Meta-aramid felt; PPS felt | aramid; PPS | - | felts are 1.5 to 2 mm thick and hundreds of g/m² (recalled) | cannot fold at 3 mm pitch | aramid about 200 C; **PPS goes soft above its glass transition of about 90 C** and loses its pleats [R5] | none | - | - | - | **Rejected**: too thick; PPS soft at our temperature |
| Cabin-air combination media (particle layer + carbon in one pleated sheet: MAHLE, Ahlstrom SafeCabin Carbon, Freudenberg micronAir) | two non-wovens with an activated-carbon layer "heat-fused, without glues"; 180 to 320 g/m² of carbon (patent US 10,214,079) | particle layer usually charged (est.) | not published at 5.3 cm/s | 1 to 2 mm (est.) | MAHLE: polyester fleece "up to 100 C"; whole filter not rated | none | no | auto parts shops | - | **Rejected for P1**: only about 1 g of carbon in our 0.09 m² (calc: 0.09 x 0.25 x 0.5), and its own pleat depth; the separate honeycomb holds 15 to 25 g |
| Polyester range-hood grease pads / "grease filter paper" | "non-woven recycled polyester", "flame retardant" (listings) | no | coarse (est.) | 2 to 5 mm (est.) | none given ("high temperature" only) | marketed for kitchens | no (throw-away) | Walmart, Fruugo | some say "non-woven" | **Not a fine filter**: a coarse grease pre-filter only; P1's stainless mesh does that job and is washable |
| **All-metal washable: stacked fine stainless mesh or sintered stainless fibre felt** | 304/316 stainless | no | 40-mesh x 2 (P1's grease trap) a few Pa (est.); sintered fibre felts are made for liquids and gases at **0.1 to 5 psi (0.7 to 34 kPa)** at their rated flows (patent data) | 0.3 to 3 mm | 400 C or more | stainless is a food-equipment metal | **yes** (dishwasher) | McMaster, sintered-felt makers | yes | **What it catches, honestly:** woven mesh and knitted demister pads catch spatter and droplets larger than about 5 to 10 µm by impaction (est., demister practice); **cooking smoke (0.05 to 1 µm) passes**. A sintered felt fine enough for 1 µm droplets costs kilopascals: not with this fan. So metal is the washable grease trap (already in P1), not the smoke filter |

### 1.3 What "charged" costs in a kitchen (the honest efficiency)

- Charged (electret) media filters mostly by the electric field; oil mist and heat remove the charge (R5: stable below about 70 C, drains at 90 to
  110 C). Test standards discharge it on purpose with isopropanol vapour (ASHRAE 52.2 Appendix J, ISO 16890); a FILTECH 2019 paper found the
  IPA-discharged efficiency close to the uncharged one, and Kim et al. 2009 found the pressure loss does not change when the charge goes
  (search log 10). So the honest number for a kitchen is the **discharged** one.
- For uncharged fibre media, penetration = exp(-q x Δp) (R5 section 1.3). Values of q (calc): Trinitex / glass 0.027 /Pa; **Fibertex Pleatex
  0.078 /Pa**; Ahlstrom Flow2Save 0.056 /Pa (if its stated ePM1 is the discharged value); meltblown polypropylene after discharge 0.02 to 0.025 /Pa
  (est.). Nanofibre media give about three times more filtering per pascal than glass.
- So: **Filtrete MPR 1900 discharged** at 8 to 20 Pa: ePM1 about 15 to 40 %, central 25 to 30 % (calc, est.). **Pleatex 100S35NP0**: ePM1
  55 to 60 % at 11 Pa, the same new and after a year of oil (maker, measured discharged). **Flow2Save PM180**: ePM1 up to 80 % at about 29 Pa.

### 1.4 Folding at 3 mm pitch x 10 mm on the printed press

- Pleatex and Flow2Save (100 to 120 g/m², 0.6 mm) are made for pleating machines; on the hand press they fold like stiff paper. The comb ribs of
  the frame hold the pitch; polyester springs back a little, so the folds are pressed and **held 10 min in the press in a 100 C oven** (heat-set,
  est.: polyester sets above its glass transition of about 70 to 80 C) before potting. UNCONFIRMED until the founder folds one strip.
- Filtrete media is soft; it holds a crease poorly. It is folded on the press and held by the comb ribs; no heat-set (polypropylene creeps).
- Spunbond dust-collector media (260 g/m²) is likely too stiff to fold by hand at 3 mm pitch (est.).

---

## 2. What comparable products use directly over food

| Product | Filter construction and material | Change interval (maker) |
|---|---|---|
| Recirculating range hoods (Bosch, Sub-Zero/Wolf, Broan, Thermador, Electrolux) | washable metal mesh or baffle grease filter first; then an activated-carbon filter (carbon granules in a non-woven or a carbon-impregnated pad; material not published) | carbon **3 to 4 months** (Bosch, Sub-Zero/Wolf), 3 to 6 months (Broan), 4 to 6 months (Thermador), **"every 3-4 months (or every 120 cooking hours)"** (Electrolux AU); carbon "cannot be washed" (Bosch, Thermador) |
| Downdraft vents (KitchenAid, JennAir) | metal grease filter; charcoal filter | grease filter cleaned **every 20 to 30 h** of cooking (indicator light); charcoal **about 150 h** |
| Ductless hood (one maker, search text) | carbon filter | 1 to 3 months or **about 120 h** |
| Air-fryer grill (Instant "OdorErase" filter, 4-pack) | maker calls it "carbon fiber" filter; one retailer says "glass", one seller "cotton" (R5) | "2 months or more based on 30 minutes of cooking, three times a week" = **about 13 h** of cooking (calc); the appliance shows a reminder |
| Microwave-hood charcoal filters (GE, Haier, LG) | carbon pad in a metal frame | 6 to 12 months (manuals; recalled) |
| Splatter screen with carbon cloth (patent family US 8,192,537) | activated-carbon cloth over a mesh screen | - |
| Smokeless indoor grills, tabletop extractors | not found in this round's searches (no maker statement of filter material) | - |

**What this says for P1:** every one of them puts a **washable metal grease filter first** and a **throw-away carbon element** after it; none of
them names a glass-fibre fine filter, and none states a food-safety rating for the filter itself. The change intervals run 13 to 150 hours of
cooking, from small appliance pads to hood-sized carbon beds.

---

## 3. Carbon that cannot shed onto food

| Form | Binder / carrier | Sheds? | Temperature | Carbon in a 66 x 20 mm plug (calc) | Pressure loss in P1 (Medium) | Where |
|---|---|---|---|---|---|---|
| **Honeycomb block, mineral-bonded** (KLC International: 100x100x100 / x50 / **x20 mm**, cells about 1.5 mm, "pressure drop ≤ 250 Pa" (velocity not given), benzene adsorption 37 %) | clay or other mineral binder (fired about 900 C in inert gas), or all-carbon; polymer-bonded blocks "disintegrate at elevated temperature" (patents) | cut faces give off a little dust; straight cells, no loose grains (est.) | carbon itself to about 300 C; seller lists ≤ 400 C [R5]; binder must be confirmed mineral (UNCONFIRMED) | 68.4 cm³; block 24 to 31 g at 0.35 to 0.45 g/cm³ (est.), **carbon about 15 to 25 g** (est.) | about 15 Pa (R5) | KLC International product page (B2B, samples); Made-in-China honeycomb makers |
| Pellets (4 mm) or granules (4x8, 12x40) in a mesh cup | none (loose) | grains rub and make dust; mesh holds grains, not dust (est.) | to 300 C | 31 to 38 g | **about 210 Pa** (calc: Ergun, 4 mm, voids 0.4, 1.49 m/s through 34.2 cm²) | EnviroSupply 4x8 coconut 1 lb (Walmart 914906797, NSF stated); IPW 3 mm pellets 4 lb USD 39.99 | 
| Carbon-loaded polyester pad, cut to fit (GreenR3, Tommy At Home, Pureburg, 16 x 48 in) | polyester non-woven impregnated with carbon | little if bonded; cut edges shed some grains (est.) | polyester about 100 to 130 C; binder UNCONFIRMED | 300 to 350 g/m² with the carrier (calc from 104 to 110 g per sheet); a 20 mm stack of 3 to 4 mm layers holds about **3 g of carbon** (calc) | low (est.) | Amazon listings seen via desertcart mirrors; Walmart 167156192, 480749784 |
| Carbon-impregnated polyurethane foam pads (the common "10 mm carbon pad") | polyurethane foam | foam crumbles with age and heat; carbon on the cell walls rubs off (est.) | polyurethane foam softens and ages at about 100 to 120 C [R5] (UNCONFIRMED) | about 3 to 6 g (est.) | low | Amazon "cut to fit carbon filter pad 10 mm" | 
| Activated-carbon-fibre (ACF) felt or cloth | none or a low-melt synthetic fibre | **yes: carbon fibres are brittle; "ACF not bonded to other fibres is easily damaged"** (patent); needs a reinforcing layer | one listing "≤ 100 C, ≤ 80 % RH" | about 4 g in a 20 mm stack (est., 150 g/m² layers) | low | Made-in-China ACF felt |
| Cabin-air combination sheet | heat-fused between two non-wovens | low | about 100 C | about 1 g in P1's pleat pack (calc) | in the pleat pack | auto filters |

**Ruling asked of the lead:** honeycomb, mineral-bonded, wrapped both faces in polyester scrim (brief 10.16 item 3). It is the only form with
enough carbon at a low pressure loss that sheds nothing.

**For the first build (in stock today):** the KLC block is a B2B sample. If it cannot be had in time, use the cut-to-fit **polyester** carbon pad
(not the foam one) stacked to 20 mm between two scrims, and accept a carbon life about **one fifth** of the honeycomb's (calc: 3 g against
15 to 25 g).

### 3.1 Carbon life against cooking smells (est.)

Method (est., mass balance): the smell molecules that carbon holds well (C6 to C10 aldehydes and the like: hexanal, nonanal, decadienal) are
given off by frying at roughly 0.2 to 1 mg/min (est., from the order of magnitude in cooking-emission studies; no source opened this round).
The lid catches nearly all of them; a range hood catches perhaps 50 to 70 % (est.). Carbon at 72 to 100 C holds roughly 2 to 4 % of its own mass of
such molecules at ppm levels (est.: 5 to 10 % at room temperature, times 0.3 to 0.5 for the heat, R5 section 4.2). So 15 to 25 g of carbon holds
0.3 to 1.0 g and lasts **about 10 to 40 hours of frying-type cooking; central 20 h** (est.). Cross-check: a hood's carbon (several hundred grams,
est.) is changed after 120 to 150 h; scaled by carbon mass and the lid's higher capture this gives the same order (10 to 30 h). The Instant
air-fryer pad (a few grams) is rated about 13 h.

---

## 4. "Food-safe" for an air filter: what we can honestly say

- **It is not food-contact.** The filter sits above the food, in air flowing away from it. The rules below are written for materials that touch
  food; we use them as a quality bar, not as a legal claim. No standard rates an air filter over a pan as "food-safe". What can be said truthfully:
  1. every material in the air path is one that US food law allows in contact with food;
  2. nothing in the lid contains glass or mineral fibre, and nothing sheds fibres or dust that could fall back (the air flows up and away; the
     carbon is closed in on both faces; the pleat pack is potted all round);
  3. the dirty parts that face the food (basket, grease mesh, glass) can be washed (brief 10.16 item 6).
- **US FDA 21 CFR** (titles of the sections; text not opened this round, recalled):
  - 177.1630 polyethylene phthalate polymers (polyester, PET) - food-contact articles;
  - 177.1520 olefin polymers (polypropylene, polyethylene);
  - 177.1550 perfluorocarbon resins (PTFE);
  - 177.2600 rubber articles intended for repeated use (this is where silicone rubber and silicone sealants are listed).
  A media maker can state "the polymer complies with 21 CFR 177.1630"; ask for that letter with the samples.
- **NSF/ANSI 51** "Food equipment materials": a listing that a material may be used in food equipment (food zone or splash zone). Dow lists DOWSIL
  748 in its NSF 51 table.
- **EU 10/2011**: the EU rule for plastics in contact with food (positive list of monomers and additives, migration limits). Only polymers, not
  silicones (which the EU covers nationally, e.g. German BfR XV, recalled). A European media maker (Fibertex, Ahlstrom) can be asked for a
  10/2011 declaration of compliance for the media polymer.
- **Sealants for potting the pleat pack:**

| Sealant | Cure | Food statement (data sheet) | Temperature | Use in P1 |
|---|---|---|---|---|
| **DOWSIL 748** | one-part, **neutral** (alkoxy), gives off methanol | "when fully cured and washed, meets 21 CFR 177.2600, subject to end-user compliance with total extractives limits" (Dow TDS on Farnell, datasheet 2936567); listed in Dow's NSF 51 column (Dow food and beverage brochure 2022) | **-55 to 177 C, 204 C short** (Dow); UL to 105 C where elongation not essential | **Potting the pack: yes.** One distributor (element14) marks a 300 ml size "no longer manufactured": check stock (Applied 101915578 90 ml tube; Motion 00786482) |
| Momentive RTV108 | one-part **acetoxy** (acetic acid while curing) | no FDA / NSF statement found in the search text this round; R2 recorded one (UNCONFIRMED) | about 204 C (R2) | not near the media or boards while curing; fine for metal-to-silicone bonds once cured |
| DOWSIL 732 | one-part **acetoxy** | no statement found in the search text this round (TDS 95-1059-01 named); R5 recalled 177.2600 and NSF 51 (UNCONFIRMED) | about 177 C (R2) | second choice only |

  Cure: 748 skins in minutes and cures about 3 mm per 24 h (typical of one-part silicones; 732's data sheet states 3 mm/24 h); a 3 to 4 mm fillet
  needs **48 h at room temperature**, then **2 h in a 60 to 70 C oven** to drive off the methanol (R5 section 3), then a first warm run.

---

## 5. How replaceable cartridges of this size are made, and what they cost

**How factories make them (from the products in sections 1 and 2; est. where marked):**
- **Frame:** injection-moulded polypropylene (most air-purifier and cabin filters) or ABS; the hot ones (fryer, hood) use folded aluminium or
  galvanised steel. For P1's 72 to 104 C a **glass-free PP or PA6 frame** is right; PP homopolymer is good to about 100 to 110 C unloaded (est.).
- **Pleating:** blade or rotary pleater from the roll, the pleat spacing held by hot-melt beads across the pleats (EVA or polyamide). EVA softens at
  55 to 70 C (R5): the product needs **polyamide hot-melt (good to 100 to 130 C) or no beads** (comb ribs in the frame, as P1).
- **Sealing the pack into the frame:** (a) potted in two-part **polyurethane** (most HEPA and purifier cartridges; PU grades to 100 to 120 C,
  est.); (b) **silicone** potting where it is hot; (c) **in-mould**: the pack is laid in the mould and the PP frame is shot round its edges (cabin
  and purifier filters; cheapest at volume).
- **Seal to the lid:** a moulded-on TPE or silicone lip or a foam gasket on the frame.
- **Carbon:** a honeycomb disc pressed into a pocket of the frame, closed by a polyester scrim on both faces (heat-staked or ultrasonically
  welded to the PP frame), or a carbon-impregnated non-woven layer.

**What P1's product cartridge looks like (proposal for the cartridge definition, not a design):** one PP ring frame, about 146 mm outside
diameter (est.) and 32 mm tall (est.), with the 138 mm pleat pack potted in its lower part, a central pocket above it that holds the 66 x 20 mm
honeycomb between two welded scrims, a silicone lip moulded on the outer rim, a keying notch so it goes in one way only, and a pull tab.

**Factory cost (est.).** What the estimate rests on: material prices (nanofibre polyester media about USD 1 to 3 per m², est.; honeycomb carbon
about USD 3 to 8 per kg in bulk, est.; PP USD 1.5 per kg); a single-cavity steel mould about USD 8,000 to 15,000 (est.); labour in a Chinese
filter factory; the retail price of comparable replacement filters (USD 10 to 25 each, search log 29 and air-purifier filter listings) usually
being 4 to 8 times the factory cost (est.).

| Item | 1,000 units | 10,000 units |
|---|---|---|
| Media 0.1 m² incl. waste | USD 0.20 to 0.40 | 0.10 to 0.30 |
| Honeycomb carbon 20 to 30 g, cut disc | 0.40 to 0.80 | 0.20 to 0.40 |
| PP frame (about 15 g) incl. mould share | 1.00 to 1.50 (mould over 1,000 = 8 to 15 per part if paid here: shown separately) | 0.20 to 0.30 + mould 0.8 to 1.5 |
| Potting, scrims, lip, assembly, test, bag | 0.80 to 1.30 | 0.40 to 0.60 |
| **Total (est.)** | **USD 2.5 to 4 per cartridge** (+ mould) | **USD 1.2 to 2.0** (mould paid off) |

**Retail of comparable replacements (search text):** air-purifier replacement filters USD 10 to 100 each (Filterbuy guide); Dreo single filter
about USD 22; Winix-compatible 2-pack about USD 26; Instant OdorErase 4-pack (price not in the search text). **A 3-pack of P1 cartridges at
USD 25 to 30 (est.) would be in line.**

---

## 6. Recommendation

### 6.1 First build (P1, three cartridges' worth; in stock today)

- **Particle media: Filtrete MPR 1900, 16x25x1, MERV 13**, polypropylene (3M US listing; the 1 in Canadian listing says polyester:
  UNCONFIRMED for the US 1 in size). Amazon 4-pack about USD 48 to 57 (Slickdeals, undated; the Amazon page itself was not opened), Walmart
  4-pack USD 79.57 (walmart.com/ip/55588972 and others), Staples 4-pack product 24592649 USD 95.79. Each P1 pack needs one strip
  **150 mm x 940 mm** (calc: 46 pleats x 2 faces x 10.1 mm slant = 930 mm, plus 10 mm), about 0.14 m². One 16x25x1 filter carries about
  0.6 m² of media (calc: 406 x 635 mm face, pleats about 19 mm pitch x 20 mm deep, media 2.3 times the face) but in a 406 mm by 1.46 m
  sheet, so it gives **two strips** (calc); **use two filters of the 4-pack for three packs** and keep two for spares. Cut the media off the frame
  along the frame's inner edge, peel off the wire backing if there is one, open the pleats, flatten under a book, cut the strips along the
  sheet's long side (the cartridge guide gives the exact cutting plan).
  - What to expect: MERV 13 when new; after the charge is gone (oil, heat) ePM1 about 25 to 30 % (calc, est.).
  - Heat: polypropylene keeps its shape at 100 to 110 C (est.); its charge does not. Before the first cook, put a 150 mm strip 2 h in the
    oven at 110 C (230 F, dial setting): reject if it shrinks more than 2 mm on the ruler or turns glossy.
  - Glass: 3M does not state "no fiberglass" in the text seen; its MPR media are meltblown or split-fibre polyolefin electrets (recalled).
    UNCONFIRMED: the founder burns a 10 mm snip with a lighter: polypropylene melts and drips, smelling of wax and leaves no residue; glass
    fibre leaves a white, unburnt skeleton.
- **Ask for the product-grade samples the same day** (free, 1 to 3 weeks; the JLC parts take longer): Fibertex Pleatex E-Flow 100S35NP0, Ahlstrom
  Flow2Save F2S-PM170 and F2S-PM180, HIFYBER (any ePM1 70 to 85 % pleatable grade). Ask each for: composition and binder, nanofibre polymer,
  highest continuous temperature, discharged efficiency, a 21 CFR 177.1630 / EU 10/2011 statement for the polymers, 1 m of roll width. When a
  sample passes the oven test below, it replaces the Filtrete media in the P1 cartridges.
- **Carbon:** KLC International honeycomb 100 x 100 x 20 mm (sample request; ask "mineral or carbon binder, no polymer"), cored with a 66 mm
  printed punch or cut with a knife and sanded round. Stop-gap if it is not in hand: polyester carbon pad (not foam), 20 mm stack. Both closed on
  both faces by a disc of polyester scrim (a slice of the Filtrete's own cover scrim, or the pad's own fleece) held by the frame.
- **Sealant:** DOWSIL 748, 90 ml tube (Applied Industrial 101915578).

### 6.2 The grade a product would use

**Fibertex Pleatex E-Flow 100S35NP0** (polyester + nanofibre, no glass, 0.6 mm, 11 Pa, ePM1 55 to 60 % discharged), or, if its discharged
efficiency is confirmed, **Ahlstrom Flow2Save F2S-PM180** (ePM1 80 %, about 29 Pa). Route to samples: fibertex@fibertex.com;
filtration@ahlstrom.com. Both need their maker's written temperature rating of **120 C continuous or more** (UNCONFIRMED today).

### 6.3 Pressure loss of the recommended packs (calc)

Method: R5's pack model, fitted to its own table (pack = 3.4 Pa of pleat-channel loss + 1.247 x the flat media figure, at Medium and 72 C),
then scaled to each flow (media term linear in face velocity, channel term with flow^1.5) and to the air viscosity at 95 C and 104 C
(Sutherland). The R5 rule row (46 Pa) reproduces R5's 60.8 Pa at Medium within 1 Pa. Clean pack, induction:

| Pack | Low 4.0 L/s | Medium 5.1 L/s | High 7.2 L/s | (air at) |
|---|---|---|---|---|
| Filtrete MPR 1900 (15 Pa est., range 8 to 20) | 17.3 (10.3 to 22.2) | 22.4 (13.6 to 28.7) | 32.6 (20.1 to 41.5) | 95 C |
| **Fibertex Pleatex 100S35NP0 (11 Pa)** | **13.3** | **17.4** | **25.4** | 95 C |
| Ahlstrom Flow2Save PM180 (29 Pa calc) | 30.9 | 39.8 | 57.1 | 95 C |
| R3/R5 design basis, media at the rule (46 Pa) | 47.9 | 61.5 | 87.8 | 95 C |

At 104 C each value rises by about 1 % (calc). **Every recommended pack is below the fan's design basis**: the Pleatex pack costs about 44 Pa
less than the R3 basis at Medium, so the fan runs slower and quieter, or the pack can be loaded twice as long before "filter due".
Carbon honeycomb adds about 15 Pa at Medium (R5), unchanged.

### 6.4 Temperature margin

| Material | Air at the filter (est.) | Limit | Margin |
|---|---|---|---|
| Filtrete polypropylene media | 87 to 104 C | shape: softening towards 150 C (est.); charge: 90 to 110 C | shape about 40 K (est.); **charge: none** (accepted, efficiency stated discharged) |
| Pleatex / Flow2Save polyester + nanofibre | 87 to 104 C | polyester fibre 120 to 150 C (recalled); **binder and nanofibre polymer: UNCONFIRMED** | 16 to 46 K if the maker confirms 120 C or more |
| DOWSIL 748 | 87 to 104 C | 177 C | 73 K |
| Honeycomb carbon (mineral binder) | 87 to 104 C | 300 C or more | large; capacity falls with heat (R5) |
| PP frame (product) | 72 to 104 C | about 100 to 110 C unloaded (est.) | **small**: the product frame may need PA6 or a heat-stabilised PP; P1 prints it in PA12 (MJF) |

### 6.5 Risks

1. **Temperature of the polyester media is not published by any maker found.** A polyester web bonded with a polyethylene-sheath fibre softens
   at about 110 to 130 C (est.). Gate: 24 h in an oven at 120 C, then fold it, look at it against a light, compare its flat resistance on the
   Gate 0 rig.
2. **Hydrolysis:** polyester ages faster in hot, wet air (Donaldson warns of it for hot moist gas). At 100 C and the steam of cooking, for about
   20 h per cartridge, this is small (est.), but it is why the product changes the cartridge, not washes it.
3. **The Filtrete media's efficiency after discharge is low** (ePM1 about 25 to 30 %, est.): the first build will not show the product's smoke
   performance; its smoke test must be repeated with the sample media.
4. **Cartridge life of 20 h is an estimate** (range 10 to 40 h): the founder's smell test after 10, 20 and 30 h of fan running sets it.
5. **Product-media samples may be refused** to a small buyer (est.): ask all three makers; Freudenberg and H&V are the backup route.
6. Fetching pages failed this session: every price and stock fact above was read from search-result text on 30 November 2026.

### 6.6 What the lead must rule on

- (a) Filtrete MPR 1900 polypropylene media for P1's first build, with its efficiency stated discharged, and the product grade by sample;
- (b) the cartridge life of **20 h of fan running** for the firmware's "change filter" counter (10.16 item 5);
- (c) honeycomb carbon (mineral-bonded) between two scrims, with the polyester carbon pad as the stop-gap;
- (d) the product cartridge frame material (PP at its limit; PA6 or heat-stabilised PP).
