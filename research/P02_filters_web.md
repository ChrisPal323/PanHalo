# P02 Filters: particulate + activated carbon, web scouting

Date: 23 Nov 2026. Method: WebSearch only (40 of 40 searches used, 4 of them "extended"; search #20 was refused by the tool and re-phrased). No page fetches, so all [WEB] facts are from search-result snippets and summaries. Listing prices move often; re-check on the day you order.

Provenance tags:
- [WEB]: seen in a search result this session. The site and the product name are given.
- [KNOWLEDGE]: recalled, not confirmed today.
- [UNVERIFIED]: inferred or doubtful.

Sibling report checked: `/home/user/panhalo/research/K06_filters_carbon.md` (VERIFY-NEXT, §C1–C5, audit table).

---

## 0. Bottom line (decisive)

1. **The biggest correction: charged PP-meltblown "H13" media is low-ΔP.**
   - Supplier listings and a 2017 Aerosol Sci. Technol. comparison put charged meltblown E11/E12/H13 at about **16 / 21 / 33 Pa**, and a 30 g/m² composite "H13" at **≤ 25 Pa** [WEB].
   - Glass-fibre H13 is about 290 Pa [WEB], which matches K06.
   - So K06's "H13 electret ≈ 90–150 Pa flat (≈170 Pa at 5 L/s)" is about **3–5× too high**. The auditor's doubt (A3, VERIFY 19) is confirmed.
   - **Consequence:** a charged H11–H13-labelled PP/PET composite pack costs about the same ΔP as K06's E10 assumption (≈ 25–45 Pa at 5 L/s in the 0.08 m² pack).
   - The *durable* (discharged, oiled, hot) efficiency is still set by the fibre structure. "HEPA" must still not be claimed, but the grade to buy is the highest charged grade, not E10.
2. **ePTFE is not the answer at this ΔP budget.**
   - Nitto TEMISH NTF9310-H13 is about 100 Pa at 5.3 cm/s [WEB]: better than glass, about 3× worse than charged electret.
   - Its only advantage is that it does not discharge.
   - Park it unless a radial cylinder doubles the media area.
3. **Electret heat limit is real.**
   - A PP-meltblown electret study shows little efficiency change below 70 °C, a significant drop at 90–110 °C, and faster charge loss at high humidity [WEB].
   - Keep the media face ≤ 70 °C, or design on discharged efficiency.
4. **Carbon: use a pleated combi web or a honeycomb.** Both are confirmed as industrial products.
   - Combi web: 200–500 g/m² carbon (Ahlstrom HVAC grades), up to about 1000 g/m²; Alkegen LydAir GP0480C1 at 480 g/m² carbon [WEB].
   - Honeycomb: 100–400 cpsi, bulk density 0.35–0.6 g/cm³, samples about $3–10 per piece on Alibaba [WEB].
5. **Consumer precedent for life and replacement.**
   - Instant Vortex OdorErase: change every 45 cycles of 20 min at 204 °C, with an on-screen "Change Filter" prompt; users report grease clogs them about 2× faster [WEB].
   - Recirculating hood charcoal: 120–200 h [WEB].
   - This supports K06's ≈ 25-cook life and a firmware cook counter.
6. **Donors for the prototype.**
   - No off-the-shelf 85–90 mm round HEPA + carbon puck was found.
   - Best donors:
     - Breetee 4.7 in (≈119 mm) round charcoal discs, for the carbon layer.
     - Hakko A1001 130×130×10 mm carbon pads, for the carbon layer.
     - Levoit Core Mini-RF style H13 + carbon cylinders, about 159 mm OD × 135 mm, cut down for media.
     - A VXB MERV 13 roll, for a MERV 13 pack.
     - Alibaba honeycomb samples.

---

## 1. SHORTLIST: what to order now for the prototype

| # | Item | Exact product / part | Seller + URL | Price seen | Key specs | Availability / lead | Confidence | Why this one |
|---|---|---|---|---|---|---|---|---|
| 1 | Pleated H13 + carbon donor (media source, radial reference) | Levoit **Core Mini-RF** replacement filter, OEM or 3rd-party "H13 3-in-1" 2-pack | Walmart (3rd-party 2-pack): https://business.walmart.com/ip/2-Pack-Core-Mini-Replacement-Filter-Compatible-with-Levoit-Core-Mini-Air-Purifier-3-in-1-H13-True-HEPA-Filter/19886202195 ; OEM: https://www.target.com/p/levoit-core-mini-air-purifier-replacement-filter/-/A-91110444 | **$19.99 / 2-pack** (3rd party, Walmart) [WEB] | Nylon pre-filter + "H13" pleated + carbon layer [WEB]; size ≈ **5.31 in H × 6.26 in W (≈135 × 159 mm)** per Staples spec [WEB]; listings conflict | In stock, big-box | partly_confirmed | Cheapest source of genuine purifier-grade charged pleated media to cut or re-pleat into the Ø90 pack (K06 pack B). Also a physical radial-flow reference. |
| 2 | Flat MERV 13 media | **High-Efficiency MERV 13 Filter Material, 23 sq ft roll** | VXB: https://vxb.com/products/high-efficiency-filter-material-for-custom-cut-air | **$100 / 23 ft²** (≈ $4.35/ft²) [WEB] | MERV 13 synthetic, custom-cut | Online | partly_confirmed (pleatability not stated) | K06 pack A. Alternative: cut pleated media out of a Filterbuy 10×25×1 MERV 13 6-pack (Walmart listing seen, price not seen). |
| 3 | Thin carbon disc, close to puck size | **Breetee BT-PRH-F6** 4.7 in round charcoal filters (6- or 12-pack) | Best Buy: https://www.bestbuy.com/product/carbon-filters-set-12-pack-replacement-filters-for-breetee-portable-range-hoods-47-circle-charcoal-filters-black/J3Q5QLFCZL/sku/12495638 ; Newegg: https://www.newegg.com/breetee-bt-prh-f6/p/0NW-020C-00005 | US price not seen; €5.95 / 6-pack at Fruugo IE [WEB] | Ø ≈ 119 mm round carbon pad for a portable range hood [WEB]; thickness and g carbon not seen | Marketplace | partly_confirmed | Already a round, kitchen-use carbon pad. Trim to Ø90 and stack 2–4 to probe ΔP vs odour. Expect low carbon mass per disc. |
| 4 | Carbon pad, thick | **Hakko A1001** activated-carbon filter for FA-400 / 493 (5-pack) | iFixit: https://www.ifixit.com/products/filter-5-pack-hakko-a1001-fits-fa-400-smoke-absorber ; Zoro: https://www.zoro.com/hakko-replacement-filter-for-fa-400-pk5-a1001/i/G8816771 | **$24.99 / 5** (iFixit sale); $35.15 / 5 (Zoro) [WEB] | **130 × 130 × 10 mm** (one source 12 mm) [WEB]; made for a low-ΔP fan | Stock at iFixit/Zoro; Parts Direct quotes 4 wk | web_confirmed | Gives a Ø90 × 10 mm disc per pad. A known low-ΔP fan-duty carbon layer, and a good benchmark for "carbon foam/fibre" vs pleated combi. |
| 5 | Carbon sheet (combi-like, cheap) | 16 × 48 in cut-to-fit activated carbon sheet, **0.2 in thick** | Walmart: https://www.walmart.com/ip/18299674116 (and CFS-131 2-pack https://www.walmart.com/ip/725299190) ; Newegg 16×48: https://www.newegg.com/p/102-00EE-00011 | **$13.99** (0.2 in); $21.62 (CFS-131 2-pk); $29.79 (Newegg) [WEB] | 0.125–0.25 in thick variants [WEB] | Stock | partly_confirmed | Stacking and pleating trials; very cheap. K06 A13 warns a single layer holds < 1 cook of carbon, so use it only for ΔP and shape trials. |
| 6 | Carbon sheet, 3 mm | 118 × 15.7 in activated carbon filter sheet, 3 mm, DIY | Walmart (search result "air filter sheet"): https://www.walmart.com/c/kp/air-filter-sheet | **$13.88** [WEB] | 3 mm; fibre vs PU-foam not stated | Stock | partly_confirmed | Pleatable carbon trial layer. Confirm whether it is a carbon-impregnated foam before relying on it. |
| 7 | Honeycomb carbon core | "Factory Customized Formaldehyde and Odor Removal Honeycomb Activated Carbon Filter Cartridge" | Alibaba: https://www.alibaba.com/product-introduction/Factory-Customized-Formaldehyde-and-Odor-Removal_1601298711166.html ; size options 100×100×50 mm, 50–300 cpsi: https://china.org.ru/product/1600920872265 | **≈ $3/pc at 2–499 pcs**, $2 at 500+, $1 at 5k+ [WEB]; samples "$10/piece" elsewhere [WEB] | 100–400 cpsi offered; bulk density 350–550 kg/m³; iodine 500–950 mg/g (claims) [WEB] | Sample about 2–3 wk air [KNOWLEDGE] | partly_confirmed | Only route to K06's C-2. Order 100×100×50 mm at 200 and 300 cpsi and core-drill or wire-saw a Ø90 × 25 mm disc. Ask for the CTC/iodine certificate. |
| 8 | Respirator pancake (media benchmark only) | **3M 2097** P100 with nuisance-OV carbon layer, 2-pack | WebstaurantStore: https://www.webstaurantstore.com/3m-2097-magenta-p100-particulate-filter-with-nuisance-level-organic-vapor-relief-pack/3992097.html | **$11.99 / 2** (Webstaurant); $13.99 Quill; $8.99 eBay [WEB] | Electret P100 + thin carbon layer [WEB]; size conflicting (4.3 × 4.3 in at EIS) [WEB]; ΔP not found | Stock | partly_confirmed | Cut-open reference for a P100 electret + carbon laminate. Not usable as the cartridge: about 7× too little flow capacity (K06 A21). |
| 9 | Radial pleated cylinder about 90 mm (geometry donor) | Dyson **V11 970013-02**-compatible post-motor filter (3rd-party), 2-pack | eBay: https://www.ebay.com/itm/156680862151 | **≈ $22 / 2-pack** [WEB] | Listing gives **90 × 130 × 68 mm, 98 g** [WEB]; shape and HEPA claims unverified | Stock | unverified | The only consumer pleated filter found near a Ø90 footprint. Buy one to measure pleat count, height and ΔP on the bench as a radial-cartridge reference. |
| 10 | Granular carbon for the "packed-bed is infeasible" check tray | **FoodCycler Eco 5 Carbon Refill** | Vitamix US: https://www.vitamix.com/us/en_us/shop/foodcycler-eco-5-carbon-refill | **$13.95** (sale, was $24.95) [WEB] | Pour-in pellets; mass not seen | Stock | web_confirmed | K06 C4 step 2 asks for one granular tray only to confirm the ΔP verdict. This is the cheapest US-stock pellet carbon. |

Bench consumables (pressure sensor, PM sensors) are covered in other P-reports; not scouted here.

---

## 2. PRODUCTION SOURCING

| Part class | Candidate parts / suppliers | Price at 1k | MOQ | Notes |
|---|---|---|---|---|
| Finished round HEPA + carbon cartridge (China) | Alibaba "Customized OEM Air Purifier Hepa Filter Replacement With Activated Carbon Cylindrical Hepa Filter Hepa13 Round Filter" [WEB]; Alibaba "Pleated Glassfiber Round HEPA H12/H13 … 90mm" [WEB]; Made-in-China "H13 HEPA Disc Round Activated Carbon Filter" 100×20 mm (Shanghai) https://hefilter.en.made-in-china.com/product/yNOmVEuAZWkc/China-H13-HEPA-Disc-Round-Activated-Carbon-Filter.html [WEB] | **$2.98–4.50** listing band (OEM cylindrical H13 + carbon, MOQ 100); $1–10 (90 mm round glass H12/H13, MOQ 10) [WEB]. At 1k expect about $1.5–3.5 for a Ø90 × 28 mm disc with about 20 g carbon [UNVERIFIED estimate] | 10–100 pcs listed | A 100 × 20 mm H13 + carbon disc already exists as a catalogue item, close to our 90 × 28 mm target. Ask for charged PP/PET media (not glass), a polyamide or PU bond (not EVA), and the media ΔP at 5.33 cm/s. |
| Charged particulate media (roll) | PP meltblown + PET composite "S MR9997" H13, 30 ± 2 g/m², 0.33 mm, ≤ 25 Pa (Made-in-China) [WEB]; Tianjin Teda TDYH-99C (Alibaba) [WEB]; Lydall/Alkegen LydAir MB [WEB]; Hollingsworth & Vose Technostat [KNOWLEDGE] | Not seen; Chinese composite rolls typically $0.3–1.0/m² [KNOWLEDGE] | Roll (about 100–500 m²) [KNOWLEDGE] | Use the H11–H13 charged grade, not E10. Specify ΔP and efficiency at 5.33 cm/s **plus IPA-discharged efficiency** on the PO. |
| Carbon combi web (pleatable) | Ahlstrom molecular HVAC/cabin (200–500 g/m² carbon, up to ≈ 1000) [WEB]; Alkegen LydAir GP (GP0480C1, 480 g/m² carbon) [WEB]; Gessner activated-carbon media [WEB]; Jacobi Addsorb TIS [WEB]; Freudenberg micronAir Gas Shield [WEB]; Mann+Hummel Carbon Pleat (215 gsm carbon layer, 20×50 carbon, MERV 7) [WEB] | Not seen | Roll | Ask for carbon g/m² **separately from total g/m²**, thickness, ΔP at 5–10 cm/s and minimum pleat pitch. |
| Carbon honeycomb | Chinese extruded honeycomb (100×100×50/100 mm, 100–400 cpsi) [WEB] | **$2/pc at 500+, $1 at 5k+** (listing) [WEB]; bulk $350–1000/m³ [WEB] | 1–2 pcs sample; 1000 for custom packing [WEB] | Bulk density 0.35–0.6 g/cm³ means a Ø90 × 25 mm core weighs about 56–95 g. Get the carbon (CTC/iodine) and ceramic-binder content; "water-resistant" grades exist [WEB]. |
| US converters (pleated cartridges, short run) | American Meltblown & Filtration (own PVC end-cap moulds, custom sizes) [WEB]; Porvair Filtration Group ("low tooling costs and short run capability") [WEB]; Micronics; Graver (custom pleating); Menardi; Thomasnet list [WEB] | Not seen | Not seen | Mostly industrial and liquid. Use them for a 200–300-unit pilot if China lead time is a problem. Expect $8–20/unit at 200–300 pcs [UNVERIFIED]. |
| Activated carbon cloth / ACF | Chemviron **Flexzorb** (the former Calgon **Zorflex**; FM30K/FM50K double-jersey knits) [WEB]; Kynol (no result); Chinese ACF cloth 20–100 g/m², MOQ 500 m² [WEB] | Not found; consumer Zorflex wound dressing $206/10 pcs is irrelevant [WEB] | 500 m² (China) | Price class unconfirmed. Cloth carries < 150 g/m² carbon, so it is a polishing layer, not the main adsorber. |
| Pleat / end-cap adhesive | Polyamide hot melt (Bostik; Henkel Technomelt PA 2035) [WEB]; reactive PUR for end caps [WEB] | Not seen | – | PA applied at 210–240 °C [WEB]. EVA (pleat grades applied about 130 °C) is the low-heat option [WEB], so exclude EVA (agrees with K06). Service-temperature ratings not found. |

---

## 3. Findings by topic

### 3.1 Donor parts (P1)

- **Mini/desktop purifier cylinders.**
  - Levoit Core Mini-RF: three-stage with a carbon layer [WEB, Staples].
  - Dimension listings conflict: Staples gives 5.31 in H × 6.26 in W [WEB]; a Staples comparison gives 5 × 6 × 6 in (HEACAFLVNUS0108Y) [WEB].
  - That is about Ø159 × 135 mm, far larger than our 90 mm, so it is a media donor only.
  - VEVOR EPI235 cylinders are Φ7.76 × 7.83 in (Lowe's) [WEB]: too big.
  - Vremi / HOKEKI VK-6067B and Blueair Mini 2-packs exist, but no dimensions were found [WEB].
  - **No 80–90 mm OD × 40–60 mm radial purifier cartridge was found** in three searches. Treat a small radial cartridge as a custom part.
- **Car purifiers.**
  - Philips GoPure GSF80X80X1 is 80 × 80 × 17 mm square, HESA/HEPA [WEB]: a square donor of the right footprint (price not seen).
  - Philips HESA60C1 HESAMax is a gas cartridge, dimensions not shown [WEB].
- **Compost-bin carbon.**
  - FoodCycler Eco 5 Carbon Refill: $13.95 sale (Vitamix US) [WEB]; it is pour-in pellets for refillable filters [WEB, Best Buy CA].
  - FoodCycler FC-50 replacement filters: 2-pack $24.95 (Sur La Table) [WEB].
  - Pellet carbon is useful only for the packed-bed check tray.
- **Respirator pancake (3M 2097).**
  - Electret P100 with carbon layers for nuisance-OV relief [WEB, 3M].
  - The 2297 is the lower-resistance successor [WEB].
  - **No ΔP or airflow-resistance number was found**, and the diameter is unclear (4.3 × 4.3 in at EIS, probably the package) [WEB].
  - Price $8.99–25.09 per 2-pack [WEB].
- **Cabin-filter carbon media.** Granular carbon sits in the middle layer of a laminate (Ahlstrom SafeCabin; Wix) [WEB]. Jacobi notes that carbon on a nonwoven has better kinetics but lower capacity per volume [WEB]. No g-per-filter figure was found.
- **Cut-to-fit carbon sheets.** 16 × 48 in at $13.99–29.79, 0.125–0.25 in thick [WEB]. A "carbon fiber" 16 × 48 × 1/16 in roll is $28.69 [WEB]. A 3 mm 118 × 15.7 in sheet is $13.88 [WEB]. A 15 × 15 in reusable carbon cloth is $22.99 (Walmart) [WEB].
- **Range-hood round charcoal filters.**

  | Filter | Diameter | Thickness / height | Mass | Life | Source |
  |---|---|---|---|---|---|
  | vhbw for Respekta | 17.5 cm | 2 cm | 144 g each (another listing: 180 g) | 3–6 months | ManoMano [WEB] |
  | Whirlpool-style | 7-5/8 in (≈194 mm) | 7/8 in | not given | – | [WEB] |
  | Smeg KITFC62 (2-piece) | – | 40 mm | 435 g for two | – | [WEB] |

  These are too big and are granular trays, so they serve only as a granular-carbon source.
- **Fume-extractor carbon.** Hakko A1001: 130 × 130 × 10 mm (or 12 mm), 5-pack $24.99–35.15 [WEB]. See the shortlist.
- **Cordless-vacuum filters.**
  - Dyson V11 970013-02-compatible: 90 × 130 × 68 mm, 98 g, ≈ $22 / 2-pack (eBay) [WEB].
  - Dyson V10 969082-01: $11.85–15.98 / 2-pack [WEB].
  - Some are foam, not pleated, so the type is unverified.

### 3.2 Comparable cooking products (P1)

- **Instant Vortex (ClearCook / OdorErase).**
  - Change filters every **45 cooking cycles** of 20 min at 204 °C; the display shows "Change Filter" [WEB, Instant NZ via Chef's Complements].
  - Instant NL says 3–6 months [WEB].
  - Price: a 2-pack (4 filters) is NZ$12.99; OEM 2 pcs about $7.99 per a reviewer; 30 third-party pcs $13.99 [WEB].
  - A reviewer changed filters about **2× as often because grease clogs them** [WEB]. That is direct evidence that grease, not carbon, limits life (K06 challenge 2).
- **AirHood.**
  - Bundle includes 2 dishwasher-safe oil filters.
  - Charcoal is sold as a 5-sheet pack, and seller copy claims "up to 500 hours … up to two years", ">70 % activated carbon" [WEB, Cook's Warehouse / desertcart].
  - Consumer Reports tested it with a smoke machine, but the result is paywalled [WEB].
  - Gear Patrol and RV Inspiration (sponsored) reviews exist [WEB].
- **Breetee portable hood.** It has a "Quad-Core" 4-layer mesh main filter at $14.99 (Best Buy) [WEB] plus 4.7 in round carbon discs [WEB]. This is the closest consumer analogue to our puck: a round carbon disc of about 119 mm downstream of a multi-layer mesh.
- **Sharper Image.** "Filters for portable range hood, pack of 10" exists [WEB]; specs not seen.
- **Ciarra-type portable hood.** An affiliate review claims about 85 % visible-fume capture on ribeye searing [WEB]; low trust.
- **Smokeless indoor grills (PowerXL, Hamilton Beach, Ninja).** **No replaceable smoke filter or part number was found.** PowerXL relies on an extraction fan [WEB]. This is a market gap our product addresses.
- **Deep-fryer lid carbon filters.**
  - Tefal **SS994594** carbon filter for Versalio FR4900 (Tefal AU) [WEB].
  - **SS-990851** for FR4016 is no longer available [WEB].
  - **SS-991268** for FZ750/GH800 [WEB].
  - No T-fal FR8000 filter part was found. Dimensions and prices are not seen.
- **Oilvent lid filters.** No results in this session.
- **Commercial ventless fryer (precedent for the filter train).** Perfect Fry 2FK001 HEPA + carbon cartridge set: $212.99 sale at Partscounter. The 83543 kit is $142.89–164.98 at GoFoodservice. A grease baffle sits upstream [WEB].
- **Recirculating hood carbon life.**
  - 120 h or about 3–4 months at 1 h/day (installation sheet); also Zephyr [WEB].
  - 130 h / 6 months (ZLINE); 200 h (another Zephyr) [WEB].
  - Miele counter selectable at 120 or 180 h [WEB].

### 3.3 Engineering data (P2)

- **Particulate media ΔP (the key correction).**

  | Source | Media | ΔP (Pa) | Efficiency | Notes |
  |---|---|---|---|---|
  | Aerosol Sci. Technol. 2017, "Comparison of the relative performance efficiencies of melt-blown and glass fiber filter media" (tandfonline 10.1080/02786826.2017.1423274) [WEB] | Meltblown E11 / E12 / H13 | **15.8 / 21.4 / 32.7** | – | Snippet labels the values "Pa⁻¹". They are almost certainly ΔP in Pa, because the glass values (H13 = 290) match known glass-HEPA ΔP [UNVERIFIED interpretation]. Face velocity not shown; EN 1822 uses 5.33 cm/s [KNOWLEDGE]. |
  | Same paper [WEB] | Glass E11 / E12 / H13 | 163 / 256 / 290 | – | – |
  | Made-in-China composite "S MR9997" [WEB] | H13, 30 ± 2 g/m², 0.33 mm | **≤ 25** | ≥ 99.97 % | Velocity not stated. |
  | Same listing [WEB] | H14 | ≤ 30 | – | – |
  | Donlow nonwoven [WEB] | Nonwoven | 26–41 at 5.3 cm/s | 94–98 % at 0.3 µm | – |
  | Polymers 2020 thermally-charged PP meltblown (PMC7602006) [WEB] | PP meltblown | 120 | 99.65 % | A heavier mask-type web. |

  Using K06's pack multiplier (1.38 at 5 L/s), a charged H13 composite gives roughly **35–45 Pa** of particulate pack at 5 L/s. That is the same as K06's E10 figure (48 Pa), so the charged grade can go up at no ΔP cost [calc].
- **ePTFE.**
  - Nitto TEMISH NTF9310-H13: 0.32 mm, about **100 Pa at 5.3 cm/s**, > 99.5 % at 0.1–0.2 µm [WEB].
  - AAF / Nippon Muki / Daikin abstract: up to 50 % lower ΔP than glass [WEB].
  - A patent puts ePTFE H13 at 100–150 Pa [WEB].
  - Verdict: better than glass, worse than charged electret on fresh ΔP. It wins only on discharge-proof efficiency.
  - Oil-wetting and blinding of a surface membrane by cooking oil is a likely risk [KNOWLEDGE].
- **Nanofibre.** No 5.3 cm/s data. DuPont 2007: a MERV 16 nanofibre V-bank at < 0.5 in wg, velocity not stated [WEB]. A vendor (NANOAIR) claims MERV 13–18 with "no electret dependence" [WEB, low trust]. Still worth one prototype pack only if a sample can be got; not confirmed.
- **Electret discharge.**
  - Liquid IPA lowers PP electret efficiency with negligible ΔP change, by charge loss (EPA HERO record) [WEB].
  - ISO 16890 IPA-vapour fumigation gives an efficiency close to fully uncharged (Springer chapter 10.1007/978-981-13-9520-8_81) [WEB].
  - Small pores resist liquid-IPA discharge (Atmosphere 2021, Kaiserslautern) [WEB].
  - Oil-aerosol loading reduces electret efficiency (Tennal et al. 1991): citation only [WEB].
  - The percent drop for MERV 13–16 was not found.
- **Electret temperature.**
  - Corona-charged PP meltblown: efficiency barely changes when treated below 70 °C, drops significantly at 90 and 110 °C, and humidity speeds the charge release (PMC7662889) [WEB].
  - A 120 °C / 48 h ageing test was used by Lee and Kim 2020 (PMC7183080) [WEB].
  - Telomer additives improve thermal stability (US 6573205 / 6893990) [WEB].
- **Media temperature limits.**
  - Glass-microfibre HEPA up to 260 °C, depending on binder and adhesive (Mann+Hummel Microbarrier HT) [WEB].
  - Polyester filter bodies up to about 120 °C, with hydrolysis under humid heat [WEB].
  - PP meltblown is "especially sensitive to thermal degradation" (patent) [WEB].
- **Oil loading.**
  - Contal: ΔP rises stepwise, linear at first, then a plateau at saturation [WEB].
  - Frising saturation model; Kampa film-and-channel model is the reference; Kolb et al. used oil loading rates of 15–125 mg/(s·m²) [WEB].
  - **No g/m²-to-ΔP-doubling figure was found.**
- **Carbon combi media.**
  - Ahlstrom HVAC: 200–500 g/m² carbon content, listed separately from basis weight, with permeability at 200 Pa (values not legible). Molecular media up to about 1000 g/m² [WEB].
  - Alkegen GP0480C1: 480 g/m² carbon, "exceptional pleatability" [WEB].
  - Pleated carbon panels typically about 200–220 g/m² of 60×50-mesh carbon [WEB].
  - A patent shows that ≥ 600 g/m² composites can still pleat without shedding [WEB].
- **Carbon honeycomb.**
  - Formats 100×100×50/100 mm; 50–400 cpsi [WEB].
  - Bulk density 0.35–0.6 g/cm³ (350–550 kg/m³) [WEB].
  - Iodine claims 500–950 mg/g; one listing "CTC 75 %, Iodine 800" (tradekorea) [WEB].
- **Thin carbon layers.** A SmartAir article claims thin "3-in-1" carbon layers lose effectiveness within minutes [WEB, headline only]. This supports K06 A13 (a sheet holds < 1 cook).
- **Adhesives.**
  - PA pleat adhesive applied at 210–240 °C; PA "high-temperature resistance" stops pleat collapse (Bostik) [WEB].
  - Reactive PUR has the highest heat resistance [WEB].
  - EVA pleat grades applied at about 130 °C [WEB].

---

## 4. CORRECTIONS to K06 (and items it got right)

| K06 statement | Web finding | Verdict |
|---|---|---|
| "HEPA does not fit a 50–110 Pa budget"; H13 electret ≈ 90–150 Pa at 5.33 cm/s (≈ 170 Pa at 5 L/s) | Charged meltblown H13 ≈ 25–33 Pa; E11 ≈ 16 Pa; E12 ≈ 21 Pa [WEB] | **Wrong for charged electret media** (3–5× too high). **Right for glass** (290 Pa confirmed) and for *durable* performance, since discharged efficiency is what is left after oil and heat. Upgrade the spec from E10 to the H11–H13 charged composite at about the same ΔP, and still make no HEPA claim. |
| "E10–E11 electret pleated media is the fit" | Charged E11 is only about 16 Pa [WEB] | Partly superseded. E10–E11 fits easily, and H12–H13 also fits. Choose by measured IPA-discharged efficiency per Pa. |
| "Cooking oil discharges electret media" | Supported by mechanism (liquid IPA and oil-aerosol literature) [WEB]. Heat: little loss below 70 °C, significant at 90–110 °C [WEB] | **Confirmed in direction.** No percent figure found. Add the temperature limit: the media face must stay ≤ 70 °C. |
| "Nanofibre or ePTFE may give better efficiency per pascal" | ePTFE H13 ≈ 100 Pa at 5.3 cm/s [WEB], better than glass but about 3× charged electret. Nanofibre: no data | **Overstated for ePTFE** at this budget. Nanofibre is unconfirmed. |
| Carbon as a pleatable combi web or honeycomb, not a packed bed | Combi webs of 200–500 (up to 1000) g/m² carbon exist and pleat [WEB]; honeycomb is widely sold [WEB] | **Confirmed.** The auditor feared 400 g/m² meant total weight; Ahlstrom and Alkegen list carbon g/m² separately and 400–480 g/m² *carbon* is offered. |
| Honeycomb Ø90 × 25 = 35–50 g (0.22–0.3 g/cm³) | Bulk density 0.35–0.6 g/cm³ [WEB] → 56–95 g block | **Mass underestimated.** Expect +20–45 g on the puck. Carbon fraction is still unknown (one listing claims CTC 75 %). |
| Hood carbon interval | 120–200 h [WEB] | Confirmed (VERIFY 8). |
| AirHood carbon disc (VERIFY 9) | Sold as a 5-sheet pack with a "500 h / >70 % carbon" claim [WEB] | Mass not found. |
| EVA excluded, PA/PUR preferred | Supported [WEB] | Confirmed qualitatively; service temperatures not found. |
| 3M 2097 ΔP at 85 L/min (VERIFY 16) | Not found | Open. |
| Off-the-shelf Levoit Core Mini as a donor | About 135 × 159 mm [WEB] | Usable as a media donor only, not a drop-in. |

---

## 5. NOT CONFIRMED: what to check next and the exact query to use

1. Face velocity of the 2017 meltblown vs glass ΔP table, and whether its values are Pa. Query: `"Comparison of the relative performance efficiencies of melt-blown and glass fiber filter media" pressure drop face velocity 5.33`
2. IPA-discharged efficiency of charged H11–H13 composite media. Query: `meltblown composite H13 IPA discharged efficiency percent ISO 16890-4 ePM1 discharged`
3. Cooking-oil holding capacity (g/m²) to ΔP doubling. Query: `oil aerosol loading synthetic electret filter g/m2 pressure drop doubling cooking fume`
4. 3M 2097/2297 resistance and diameter. Query: `3M 2097 inhalation resistance mm H2O 85 L/min technical data sheet`
5. Breetee BT-PRH-F6 thickness, carbon mass and US price. Query: `Breetee BT-PRH-F6 carbon filter thickness grams`
6. Small radial HEPA + carbon cartridge, 80–90 mm OD × 40–60 mm. Query (Alibaba / Made-in-China): `cylindrical HEPA filter 85mm outer diameter 50mm height activated carbon custom`
7. Honeycomb carbon fraction (extruded all-carbon vs ceramic-bonded). Query: `extruded honeycomb activated carbon carbon content percent ceramic binder CTC butane`
8. Combi media ΔP and thickness (Ahlstrom / Alkegen tables). Query: `Alkegen LydAir GP0480C1 thickness pressure drop`
9. Nanofibre media ΔP at 5.3 cm/s. Query: `nanofiber composite air filter media E11 pressure drop 5.33 cm/s datasheet`
10. Zorflex / Flexzorb and Kynol ACF price per m². Query: `Flexzorb FM30K price per square metre` and `Kynol ACC-5092 price`
11. T-fal / DeLonghi / Breville fryer lid filter dimensions and prices. Query: `SS994594 carbon filter dimensions price`
12. Oilvent replacement filter. Query: `Oilvent replacement filter` (no hits this session)
13. Dyson V11 filter: pleated or foam, and its ΔP. Query: `Dyson 970013-02 filter teardown pleated HEPA`
14. Hot-melt service temperature. Query: `Technomelt PA 2035 heat resistance service temperature`
15. US converter MOQs and quotes. Contact American Meltblown & Filtration and Porvair directly.

## Sources (main)
- Levoit Core Mini filter: target.com/p/levoit-core-mini-air-purifier-replacement-filter/-/A-91110444; staples.com product_24763413
- 2017 meltblown vs glass: tandfonline.com/doi/pdf/10.1080/02786826.2017.1423274
- H13 composite ≤25 Pa: made-in-china.com (cnnonwoven / bestsuppliers listings in search #18)
- Nitto TEMISH NTF9310-H13: nitto.com/us/en/products/temish_search/007/
- Electret temperature: pmc.ncbi.nlm.nih.gov/articles/PMC7662889 ; PMC7183080
- Combi media: ahlstrom.com molecular HVAC/cabin sell sheets; alkegen.com LydAir GP brochure; jacobi.net Addsorb PDF
- Honeycomb: alibaba.com product-introduction 1601298711166; china.org.ru/product/1600920872265; tradekorea P794413
- Hakko A1001: ifixit.com, zoro.com
- Instant OdorErase: chefscomplements.co.nz; instantpot.nl
- AirHood: cookswarehouse.com AirHood Wired Daily Trio; consumerreports.org AirHood review
- Breetee: bestbuy.com (J3Q5QLFCZL, J3Q5QLFCKH); newegg.com 0NW-020C-00005
- Hood carbon life: cdn.shopify.com Charcoal_Filter_Change_Instructions_3.pdf; manualslib Zephyr/Miele
- Perfect Fry: partscounter.com; gofoodservice.com
- 3M 2097: webstaurantstore.com 3992097; eis-inc.com
- Converters: environmental-expert.com (AMBF, Porvair)
- Adhesives: bostik.com filtration; henkel-adhesives.com Technomelt PA 2035
