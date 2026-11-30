# R11: exact purchase links, evidence (30 November 2026)

Job: make every line of `proto/order/PURCHASE_LIST.md` an exact product page (brief 10.21). Fasteners and inserts (lines 5, 6, 7, 7b, 8) belong to job R13; filter media and carbon (18, 19) to job R12; the light-ring material (30) to the head design. They stay in the list marked "set by the r4 design, to be completed".

## How the pages were checked, and what could not be done

- **No shop page could be opened from this workspace.** The page reader could not reach www.amazon.com, camelcamelcamel.com or the motor maker's site (www.flyfish-rc.com): the host does not resolve inside this session's network. An earlier engineer on this job found the same for pyrodrone.com. The reader's own message says to stop trying further sites, so I did.
- So every line below is confirmed from **web-search results only**: the search engine's copy of the page's title, URL (with the Amazon ASIN or distributor number in it), and where the summary shows them, price, pack and stock words. These are snapshots and can be days old. The list says this on every line: "search result only; page not opened from here".
- **For the founder before paying:** open each main link, check the title, the pack size and the variant selected (Amazon pages with a "Size" or "Color" selector often open on a different variant), and the price. If a main link is dead, use the alternate.
- **For the lead:** if the session's network settings can allow www.amazon.com, www.digikey.com, www.mcmaster.com, www.zoro.com and pyrodrone.com, a later pass can open every page and turn "search result only" into "page opened".

Search queries and their results, in order: `R11_search_log.txt`.

---

## Line 1: fan motor, FlyFishRC Flash 2004 1800KV

**What the design needs (R6 section 4.1):** FlyFishRC Flash 2004, 1800KV (the 6S winding). 26.0 mm across, 16.5 mm long including the short shaft stub, 4 x M2 base screws on a 12 x 12 pattern, 1.5 mm shaft, 12N14P, three 22 AWG leads of 150 mm, about 16.6 g. The hat and the hub cup are drawn round this motor's base pattern and height.

### The founder's "4-pack for 38"

**The four-pack that comes up first on the Amazon search is almost certainly NOT the FlyFishRC Flash 2004.** No FlyFishRC Flash 2004 four-pack, and no FlyFishRC Flash 2004 at all, was found on amazon.com in nine searches (two engineers, `R11_search_log.txt` items 1, 4, 5, 7, 10, 11). The genuine motor costs USD 15.29 to 21.99 each at the shops that do sell it, so four for USD 38 (USD 9.50 each) is a clone-level price.

What the amazon.com search returns for these words, as indexed (titles copied from the results):

| ASIN | Title as shown | What it is |
|---|---|---|
| B0D266RKY6 | "2004 Plus 1800kv 2500kv 3000kv 3-6S Lipo Brushless Motor 2.5mm Shaft 12N14P Suitable for FPV 3.5-5 Inch Traversing Drone (1pc 2004 1800kv)" | SparkHobby / LANNRC "2004 Plus". A "4pcs 1800kv" option exists on this listing (search summary). **Most likely the founder's four-pack (UNCONFIRMED: the Amazon page could not be opened, so its price and first-result position are not seen).** |
| (no ASIN in the result) | "2004 1800kv Brushless Motor 4-6s For Fpv 3.5" Cinewhoop 5" Long Range Drone (2004 1800KV 4pcs)" | Unbranded 2004 1800KV four-pack, seen only as a line on an Amazon search page. Maker unknown. |
| B09LT6X65X | "ZHIPAIJI 2004 2900KV 4S 1800KV 6S Brushless Motor for DIY Parts RC FPV Racing Freestyle 5inch Mini Long Range LR5 FPV Drone Engine (Color : 1PC 1800KV)" | Reseller listing; the KV pair (1800 6S / 2900 4S) matches the Flash 2004 family, but the brand is not stated in the title. UNCONFIRMED what motor it is. |
| B0CG6HZLGH | "HGLRC Specter 2004 1800KV Brushless Motor 4-6S ... (1PCS)" | Another maker's 2004, single. |
| B0H4PW9J5P | "4pcs EMAX ECOII Series ECO II 2004 ... 1600KV/2000KV/2400KV/3000KV" | EMAX, no 1800KV, 19.2 mm long: R6 says it does not fit. |
| B0C4GZVMKD | "FLASH HOBBY K2004 ... (3150KV)" | "Flash Hobby" is a different maker; 3 mm shaft. Not ours. |

**Every difference found between the "2004 Plus 1800KV" (LANNRC / SparkHobby, the likely four-pack) and R6's Flash 2004** (sources: druav.com and shop.rcskylite.com LANNRC pages, AliExpress 3256804038721172, the Amazon titles; all as search results):

| Item | Flash 2004 1800KV (design) | "2004 Plus" 1800KV (four-pack) | Effect on the design |
|---|---|---|---|
| Maker | FlyFishRC | LANNRC / SparkHobby | different motor |
| Size, dia x length | 26.0 x 16.5 mm | **25.7 x 15.5 mm** | 1.0 mm shorter overall; the split body / shaft stub is not published. The hat is drawn for a bell face at z 15.2 with shims only able to lower a motor (R6): a shorter body puts the wheel up to about 1 mm lower (est.), outside the 12.8 to 13.8 mm H range the hat absorbs if the stub is the same. NOT acceptable without a check. |
| Shaft | 1.5 mm | "2.5 mm (inner) / 1.5 mm (outer)" in listings; Amazon title says "2.5mm Shaft" | The wheel hub bore is for 1.5 mm. Listings disagree. UNCONFIRMED |
| Stator | 20 x 4 mm | 20 x 4 mm | same |
| Poles | 12N14P | 12N14P | same |
| Base pattern | 12 x 12, 4 x M2 | 12 x 12 ("12x12mm" in the AliExpress title); screw size not stated | probably the same; M2 UNCONFIRMED |
| Leads | 22 AWG, 150 mm | 22 AWG, 150 mm | same |
| Plug | none (bare leads) | none stated | same |
| Mass | 16.6 g with leads | 16.5 to 17 g | same |
| Winding resistance | not published (R6 est. 0.18 ohm) | 208 milliohm (LANNRC sheet for 1800KV; the SparkHobby copy shows the 3000KV figures, 88 milliohm) | close to R6's estimate |
| Cells | 6S | 4 to 6S | same class |

**Ruling asked of the lead:** the design keeps the genuine FlyFishRC Flash 2004 1800KV. The list buys two genuine motors (one to fit, one spare) from a US shop. The four-pack is listed only as "do not buy for P1" with the reason. If the lead wants the four-pack as a cheap bench spare, one of its motors must be measured against the hat first.

### The genuine motor: where it can be bought

- **Main: Pyrodrone (USA, Hayward CA), FlyFishRC Flash 2004 Brushless FPV Drone Motor - 1800KV, SKU E1-12149.** https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-1800kv . Search results today: title "flyfishrc flash 2004 brushless fpv drone motor 1800kv", "in stock" on the product and collection pages, USD 21.99 (one cached copy shows USD 16.90), "16.5*26MM", "12*12mm" mount. Single motors only. Page not opened from here (host not reachable).
- **Alternate: Banggood USA, product 1993177**, "FlyFishRC Flash 2004 1800KV 6S / 2900KV 4S Brushless Motor 1.5mm Shaft ...", about USD 15.29 (search result). https://usa.banggood.com/FlyFishRC-Flash-2004-1800KV-6S-or-2900KV-4S-Brushless-Motor-1_5mm-Shaft-for-3_5-Inch-4-Inch-Long-Range-5-Inch-Lightweight-FPV-Racing-Drone-p-1993177.html . **The page sells both KVs: choose 1800KV.** Ships from China or a US warehouse depending on the option chosen; page not opened.
- Maker's list price USD 16.90 (flyfishrc.com, search result). Other shops seen: yycdrones.ca, race-drones.com, flycamdrones.com, amazon.co.uk (ZYJOZMD B0FVF9LS6C, UK only, 1PC or 4PCS).
- Specifications agreed by every seller page seen (search results): 1800KV for 6S / 2900KV for 4S, 16.5 x 26 mm, 12 x 12 mm mount, 12N14P, 22 AWG 150 mm leads, 16 to 16.6 g with leads, N52SH magnets, NMB bearings, 1.5 mm shaft.

## Line 2: battery pack, Jauch LP103450JH+PCM+PTC+2 WIRES 70MM (order code 247504)

- **Main: DigiKey US, product 9560994**, DigiKey part number 1908-LP103450JH+PCM+PTC+2WIRES70MM-ND. https://www.digikey.com/en/products/detail/jauch-quartz/LP103450JH-PCM-PTC-2-WIRES-70MM/9560994 . Title as indexed: "LP103450JH+PCM+PTC+2 WIRES 70MM Jauch Quartz". Search summary: 3.7 V Li-ion polymer, 1.9 Ah, 52.0 x 34.5 x 10.8 mm, wire leads, USD 17.10 for one. **"Air shipments of this product are unavailable"**: ground shipping only (allow a few more days). Stock number not shown for the US page in the result; the UK page showed "In-Stock: 50". Page not opened from here.
- Dimensions match R7 (52 x 34.5 x 10.8 mm).
- **Alternate: DigiKey UK, product 21725044** (5386-...-ND), https://www.digikey.co.uk/en/products/detail/jauch-quartz/LP103450JH-PCM-PTC-2-WIRES-70MM/21725044 , "In-Stock: 50" in the search result. Also listed: digikey.de product 13540136. Mouser: not found in a search. An eBay reseller (406225369857) sells it far above DigiKey's price: avoid.

## Line 3: six-wire cable, Molex 0151340601

- **Main: DigiKey WM15265-ND, product 6198155.** https://www.digikey.com/en/products/detail/molex/0151340601/WM15265-ND/6198155 . Search summary: "PICOBLADE 6 CIRCUIT 100MM", 6 positions, socket to socket, 100 mm, Active, USD 5.06 each, stock 1,440 to 3,944 in different cached copies, lead time 14 or 20 weeks for new stock. **The summary calls it a "reversed" assembly**: that is the case the r3 list already plans for (re-pin one plug with a needle, or use it as it is if the board's pin order allows). The meter check on arrival stays. Page not opened.
- **Alternate: Mouser 538-15134-0601**, https://www.mouser.com/ProductDetail/Molex/15134-0601 (URL pattern from the Mouser number; the 0501 sibling was seen in a search result, the 0601 page itself was not). TTI also lists 2,201 in stock.

## Line 3b: five-wire link plug, Molex 0151340501

- **Main: DigiKey WM15261-ND, product 6198151.** https://www.digikey.com/en/products/detail/molex/0151340501/6198151 . Search summary: 5 positions, rectangular socket to socket, 100 mm, 1.25 mm pitch, friction lock, about 1,232 in stock, about USD 5.04. Colour shown "black" on DigiKey and "natural" on the datasheet: does not matter. Page not opened.
- **Alternate: Mouser 538-15134-0501**, https://www.mouser.com/ProductDetail/Molex/15134-0501 , seen in an aggregator: 197 in stock plus 7,300 on order, USD 5.04 each.

## Line 4: 22 AWG silicone wire, red and black

- **Main: Amazon BNTECHGO 22 Gauge Silicone Wire, red and black, 10 ft (3 m) each, ASIN B01MFEV8SG.** https://www.amazon.com/dp/B01MFEV8SG . Title as indexed: "BNTECHGO 22 Gauge Silicone Wire red and Black Each 10ft Flexible 22 AWG Stranded Tinned Copper Wire". Listing text (search summaries): 60 strands of 0.08 mm tinned copper, 200 C, 600 V, about 1.7 mm outside. Price not shown in the results (r3 estimate USD 9). Page not opened.
- **Alternate: the same maker's 25 ft red + black, ASIN B07HGT44XY**, https://www.amazon.com/dp/B07HGT44XY (title "BNTECHGO 22 AWG Silicone Wire Red Black 25ft Stranded Tinned Copper Wire"). Longer than needed; only if B01MFEV8SG is out of stock.

## Lines 5, 6, 7, 7b, 8: fasteners, inserts, shims

Set by the r4 design and job R13 (McMaster-Carr part numbers, pack sizes, number of packs; brief 10.18 item 4). Not searched here.

## Line 9: silicone sheet 0.5 mm (head-floor ring, guard ring, washers)

- **Main: Zoro Select silicone sheet 12 x 12 in x 0.5 mm, 50A, food grade, max 450 F (232 C), Zoro G902585077, maker no. BULK-RS-S50FDA-364.** https://www.zoro.com/zoro-select-rubbersheet-silicone-12inl-12inw-bulk-rs-s50fda-364/i/G902585077/ . Search summary: "12 x 12 inch, 0.5 mm, 50A durometer ... maximum temperature of 450F, and a food-grade listing ... +/-0.100 mm". Price not shown in the result. **Differs from the r3 spec: 50A, not 60A** (softer; for a floor ring and washers this does not matter, est.). Page not opened.
- Alternate: Amazon "0.5mm x 12" x 12" Silicone Rubber Sheet Self Adhesive High Temp Plate", ASIN B0B56G4QFT, https://www.amazon.com/dp/B0B56G4QFT (-60 to 260 C). It has an adhesive back: peel the backing and dust the glue face with talc, or use it only where the glue does no harm. RS PRO 0205472 (r3 alternate) is rated only 80 C in its own title: dropped.

## Line 10: silicone sheet 1/32 in (0.8 mm), translucent

- **Main: McMaster-Carr 86465K21**, "Extreme-Temperature Silicone Rubber", translucent, plain back, 1/32 in thick, 12 x 12 in, FDA 21 CFR 177.2600, ASTM D2000 Type G Class E. https://www.mcmaster.com/86465K21/ . Search result only (McMaster page not opened from here); temperature and price not shown in the result. 1 sheet per package.
- Alternate: Zoro Select silicone sheet 20A, 12 x 12 x 1/32 in, red, BULK-RS-S20-66, Zoro G902583981, USD 41.89 (search result). https://www.zoro.com/zoro-select-silicone-sheet-20a-12x12x132-red-bulk-rs-s20-66/i/G902583981/ . Red and much softer (20A): the nut gasket then shows red through the glass. Use only if 86465K21 cannot be had.

## Line 11: silicone sheet 1/16 in (1.6 mm), FDA

- **Main: Zoro Select semi-clear FDA silicone rubber sheet, 60A, 1/16 x 12 x 12 in, BULK-RS-S60CLRFDA-9, Zoro G7806539, USD 8.79** (search result). https://www.zoro.com/zoro-select-semi-clear-fda-silicone-rubber-sheet-60a-116-t-x-12-w-x-12-l-bulk-rs-s60clrfda-9/i/G7806539 . Same item at Motion (sku 11462820, USA Industrials, list USD 39.37, quote). Page not opened.
- Alternate: Zoro Select silicone 1/16 x 12 x 12 in, 60A, BULK-RS-S60-51, Zoro G6260064, https://www.zoro.com/zoro-select-rubber-silicone-116thick-12x12-60a-bulk-rs-s60-51/i/G6260064/ (not FDA-marked in the title; price not seen).

## Line 12: silicone sheet 2 mm, 350 x 350 mm or larger (pan ring S1, 326 mm across)

- r3's Zoro BULK-RS-S50FDA-436 (36 x 36 in) now shows **USD 246.99** in the search result (r3 estimate was USD 80): too dear for one 326 mm ring. Dropped as main.
- **Main: Amazon "1pc Transparent Silicone Rubber Sheet Food Grade Rubber Sheet Mat 500 * 500mm ... (500 * 500 * 2mm)", ASIN B0F3WNLBFZ.** https://www.amazon.com/dp/B0F3WNLBFZ . Food grade per the title; temperature rating and price not shown in the result (UNCONFIRMED; the founder checks 200 C or more on the page). Page not opened. **The listing has size/thickness options: select 500 x 500 x 2 mm.**
- Alternate: Amazon "SOFIALXC Silicone Rubber Sheet 500x500mm Red - Thickness: 2mm", ASIN B0812YRSVZ, https://www.amazon.com/dp/B0812YRSVZ , -60 to 250 C, "hand cut, tolerance +/- 1 in" (still 500 mm, far above 350). Not stated food grade.

## Line 13: silicone sponge 1/8 in (3.2 mm), closed cell, plain back

- **Main: Zoro Select foam sheet, closed cell silicone, 12 x 12 x 1/8 in, black, plain back, ZUSASSR-B-102, Zoro G2444628, USD 37.39** (search result). https://www.zoro.com/zoro-select-foam-sheet-closed-cell-12-in-w-12-in-l-18-in-thick-black-zusassr-b-102/i/G2444628/ . Black is chosen over r3's red because parts of it (pilaster pads, inlet seal ring) may be glimpsed. Temperature not shown in the result (the series is silicone sponge, r3 found -100 to 500 F for the red sibling ZUSASSR-F-202). Page not opened.
- Alternate: Zoro ZUSASSR-F-202 red, -100 to 500 F, Zoro G2442607 (r3 line), https://www.zoro.com/i/G2442607/ (URL short form; full slug not seen).

## Line 14: silicone tube 4 x 6 mm

- **Main: Zoro Select FDA and 3A silicone tubing, clear, 4 mm ID x 6 mm OD x 1 mm wall, 10 ft, ZUSA-HT-3667, Zoro G600436688, USD 16.65** (search result). https://www.zoro.com/zoro-select-fda-and-3a-silicone-tubing-clear-zusa-ht-3667/i/G600436688 . Page not opened.
- Alternate: Zoro ZUSA-HT-3668, same tube 5 ft (1.52 m, enough for 0.89 m), Zoro G300436407, https://zoro.com/zoro-select-fda-and-3a-silicone-tubing-clear-5-ft-zusa-ht-3668/i/G300436407 . Price not seen.

## Line 15: silicone tube 2 x 3 mm, clear

- **Main: Amazon uxcell Silicone Tube 2 mm ID x 3 mm OD, 2 m, transparent, ASIN B01MRIQY7E, about USD 6.39** (search result snapshot; 4.3 stars, 283 reviews). https://www.amazon.com/dp/B01MRIQY7E . 2 m covers the 1.5 m needed with 0.5 m spare: best value. Page not opened.
- Alternate: uxcell same tube 5 m (16.4 ft), ASIN B01MXJHJ6E, -76 to +428 F, 0.5 mm wall. https://www.amazon.com/dp/B01MXJHJ6E (price not seen; r3 line).

## Line 16: silicone cord 2 mm, red, 70A

- **Main: Zoro Select silicone round cord, 2 mm, 100 ft, 70A, red, ZUSA-RC-330, Zoro G502584425, now USD 31.69** (r3: 23.39). FDA 21 CFR 177.2600, -80 to 450 F. https://www.zoro.com/zoro-select-silicone-round-cord-2mm-d-100-l-70a-red-zusa-rc-330/i/G502584425/ . 100 ft for 0.5 m is wasteful, but no shorter 2 mm red 70A cord at an exact page was found today. Page not opened.
- Alternate: Zoro ZUSA-RC-329, 2.5 mm cord 100 ft 70A, G402584488 (thicker: only if 2 mm is gone; the groove is for 2 mm, so NOT a drop-in). Better alternate for the founder: RobotShop 2 mm red silicone cord 10 ft (r3; exact page not re-found today).

## Line 17: stainless wire cloth 40 x 40, 0.010 in wire, 304

- McMaster-Carr sells it (its 40 x 40 304 row with 0.010 in wire is on https://www.mcmaster.com/products/stainless-steel-wire-cloth/ ) but the exact part number for the 12 x 12 in piece was not visible in any search result. UNCONFIRMED part number.
- **Main: TWP Inc "40 mesh T304 stainless .010 wire dia"**, https://www.twpinc.com/40-mesh-t304-stainless-010-wire-dia (US maker-distributor; sells cut pieces). Price not seen. Page not opened.
- Alternate: Online Metals "40x40 Mesh 0.010" Wire Diameter Stainless Wire Mesh 304 Plain Weave", https://www.onlinemetals.com/en/buy/stainless-steel/40x40-mesh-0-010-wire-diameter-stainless-steel-woven-wire-mesh-304/pid/mp-00002030 (cut to size). Motion sku 11743697 lists a 12 x 12 sheet at USD 22.43 (quote request).

## Lines 18, 19: filter media and carbon

Set by the r4 design: glass-free media and enclosed carbon are being chosen by job R12 (brief 10.16). The r3 entries (MERV 13 furnace filter, glass-fibre paper samples) are withdrawn: MERV 13 furnace media are often glass or mixed fibre, and glass fibre is ruled out near food. Not searched here.

## Line 20: food-side silicone, Momentive RTV108 translucent 2.8 oz

- **Main: Zoro, Momentive RTV108-3TG, 2.8 oz (82.8 ml) tube, translucent, -75 to 400 F, FDA 21 CFR 177.2600 and NSF 51, USD 15.55, Zoro G7189940.** https://www.zoro.com/momentive-sealant-silicone-28-oz-clear-28-oz-translucent-temp-range-75-to-400-degrees-f-rtv108-3tg/i/G7189940/ . The title says "Clear" and the specification "Translucent": same product (RTV108 is the translucent grade). Full cure 3 days. Page not opened.
- Alternate: Boeing Distribution RTV108-2-80Z, translucent 2.8 oz, https://shop.boeing.com/cpd/bdi_rtv108-2-80z=02 (price not seen).

## Line 21: neutral-cure silicone, DOWSIL 748, 90 ml

- **Main: Ellsworth Adhesives, "Dow DOWSIL 748 Non-Corrosive Sealant Silicone White 90 mL Tube", USD 18.17 for 1 to 11, shown in stock.** https://www.ellsworth.com/products/by-market/consumer-products/sealants/silicone/dow-748-non-corrosive-sealant-silicone-white-90-ml-tube . Page not opened.
- Alternate: Applied Industrial 101915578 (r3 line), https://www.applied.com/c-dowsil-lentus-748-90ml-tube/p/101915578 (price not seen). Do not buy the Motion listing: it is a 12-pack.

## Line 22: hub thread grease, Super Lube 21030, 3 oz

- **Main: Zoro, Super Lube 21030, multi-purpose synthetic grease, 3 oz tube, NSF H1 food grade, NLGI 2, Zoro G5124366, USD 8.00 to 10.99** (two cached copies). https://www.zoro.com/super-lube-3-oz-multipurpose-grease-tube-translucent-white-21030/i/G5124366/ . Page not opened.
- Alternate: Applied Industrial 106507104, https://www.applied.com/c-brands/c-super-lube/21030/Multi-Purpose-Synthetic-Grease-with-Syncolon-/p/106507104 . (No Amazon page for 21030 came up in the search.)

## Line 23: aluminium foil tape, 50 mm

- r3's "3M 4380, ASIN B007ZTAQBC" could not be found in any search result today. Replaced.
- **Main: Amazon "3M 425 Shiny Silver Aluminum Foil Tape, 2" Width x 5yd Length (1 roll)", ASIN B007Y7DOWI**, model 2-5-425, 4.6 mil, acrylic adhesive, rated to 300 F (149 C). https://www.amazon.com/dp/B007Y7DOWI . A 5 yd roll covers the 0.5 m needed; much cheaper than a 55 yd roll. Sold by a 3M converter (TapeCase) per the listing. Price not seen. Page not opened.
- Alternate: Amazon 3M 425 2 in x 60 yd, ASIN B000SUIOB4, https://www.amazon.com/dp/B000SUIOB4 (larger roll).

## Line 24: closed-cell silicone sponge 1/32 in (about 0.8 mm), replaces the aerogel sheet

- Brief 10.16 item 1 strikes the aerogel sheet (fibre/dust). The design's second choice (r3 line 24 alternate) becomes the line: closed-cell silicone sponge about 1.0 mm. The nearest stock thickness is **1/32 in = 0.79 mm**; no 1.0 mm sheet at an exact page was found. The head definition must confirm 0.8 mm insulates enough under the battery (UNCONFIRMED).
- **Main: C&S Hyde, commercial grade closed-cell silicone sponge, 1/32 x 12 x 12 in, plain back, part 72-CG-.032M-12x12, USD 18.82** (search result). https://cshyde.com/viewitems/silicone-rubber-products/silicone-sponge-commercial . The listing page for the series; select 72-CG-.032M-12x12 (not the -A, adhesive-backed, USD 27.09). Temperature rating not stated in the result: silicone sponge of this kind is commonly -100 to 500 F (other makers' sheets, search results), so 200 C is expected but UNCONFIRMED for this item. Page not opened.
- Alternate: none exact found at 1/32 in in Zoro's or McMaster's silicone sponge (Zoro's closed-cell series starts at 1/16 in with adhesive, ZUSASSR-B-109, USD 40.35, G2444777; McMaster's 1/32 in silicone foam that came up, 1400N11, is a thermally conductive grade, which is wrong for an insulator). If C&S Hyde cannot ship: Zoro ZUSASSR-B-109 1/16 in (1.6 mm) and the head design checks the extra 0.8 mm.

## Line 25: thermal pad 0.5 mm

- **Main: Amazon "AIYUNNI Thermal Pad, 100x100x0.5mm ... 6.0 W/mK, Insulated Heat Resistant Silicone Pad", ASIN B08JQN7PBD** (r3 line; seen again today). https://www.amazon.com/dp/B08JQN7PBD . Temperature range from r3: -40 to 200 C (not re-seen today). Price not seen. Page not opened.
- Alternate: Amazon "Hilitand 5 Pcs Silicone Thermal Conductivity Pad 100x100x0.5mm", ASIN B0B14B1HL8, https://www.amazon.com/dp/B0B14B1HL8 (1.5 W/mK; enough for a 30 mm disc under a fan board).

## Line 26: thermal paste, silicone, non-conductive, 200 C

- r3's ASIN B01M0TE8WJ was not found in today's results. Replaced by the same paste's indexed page.
- **Main: Amazon "GENNEL G104 20g White Thermal Paste, CPU Heat Sink Paste, Thermal Grease", ASIN B019MRN4JA.** https://www.amazon.com/dp/B019MRN4JA . Listing: over 1.63 W/m K, -50 to 300 C, non-conductive, spatula included. 20 g is the smallest size: best value for a smear. Page not opened.
- Alternate: GENNEL G104 100 g tube, ASIN B019MSVEBY, https://www.amazon.com/dp/B019MSVEBY .

## Line 27: threadlocker, Loctite 243, 6 ml

- **Main: Amazon "Loctite 1330799 243 Blue Oil Resistant Threadlocker Tube - 6 ml", ASIN B004L439FE, USD 9.40** (search snapshot). https://www.amazon.com/dp/B004L439FE . Page not opened.
- Alternate: Loctite 243 10 ml, part 1329837 (Amazon listing seen as a search snippet, ASIN not shown). Use Permatex 24200 blue only if neither: it is a different product (medium strength) not the exact 243.

## Line 28: white oil-based paint marker, uni PAINT PX-20 (63613)

- **Main: Zoro, "uni-ball uniPAINT PX-20 Oil-Based Medium Point Marker, White", UBC63613, Zoro G907455481.** https://www.zoro.com/uni-ball-unipaint-px20-oilbased-medium-point-marker-white-ubc63613/i/G907455481 . Price not seen. Page not opened. (Staples sells 63613 at USD 7.89 but titles it a "fabric marker": the same pen; the oil-based PX-20 is what matters.)
- Alternate: Staples "Sharpie Paint Oil-Based Marker, Medium Point, White (35558)", https://www.staples.com/sharpie-paint-oil-based-marker-medium-point-white-35558/product_1667998 .

## Line 29: OPTIONAL TPU 95A filament, black, 1.75 mm

- **Main: Amazon "eSUN TPU 95A Filament 1.75mm ... 1KG Spool ... Black", ASIN B07PM2R9ZM.** https://www.amazon.com/dp/B07PM2R9ZM . +/-0.05 mm, 20 to 50 mm/s. Price not seen. Page not opened.
- Alternate: Amazon "OVERTURE TPU 95A Flexible 3D Printer Filament 1.75mm, 1kg Black", ASIN B0BGMP1MZ7, https://www.amazon.com/dp/B0BGMP1MZ7 .

## Line 30: OPTIONAL light-ring material

Set by the r4 design: the translucent chamfer ring's material is being chosen by the head definition (brief 10.19 item 3). The r3 PETG for three light arcs is withdrawn. Not searched here.

## New line 31: soldering iron with heat-set insert tips (only if you do not own a soldering iron)

- Brief 10.18 item 3: heat-set inserts are pressed in with a soldering iron; that is the one tool added.
- **Main: Amazon "Preciva Heat-Set Insert Tip Set - Soldering Iron with 350Pcs Thread Inserts, 6Pcs Heat-Set Insert Tips (M2 M3 M4 M5 M6 M8), 2Pcs Soldering Tip Connecting Rods and 1Pc Tweezers", ASIN B0DX76CVSX.** https://www.amazon.com/dp/B0DX76CVSX . One box: an adjustable iron (60 W per the search summary; UNCONFIRMED) and the M2 and M3 insert tips. Its 350 inserts are NOT used (the lid uses the McMaster inserts of the fastener lines). Price not seen. Page not opened. The founder checks on the page that an iron is in the box and it is 110/120 V US plug.
- Alternate (two items): Amazon "SREMTCH 60W Soldering Irons Kit with Adjustable Temperature knob (392-842F) ... 5 Soldering Iron Tips ...", ASIN B0C4XZYRGS, https://www.amazon.com/dp/B0C4XZYRGS , plus a tip set that fits its tip system. UNCONFIRMED which tip system the SREMTCH iron takes; tip sets seen: HANGLIFE (Hakko 900M/T18 and Weller SP40, M2 to M8) B0CS662NVK, KADRICK (900M/T18) B0DB1SSKVN. Or: Amazon "FEITA Heat-Set Insert Tip Set" with a 90 W digital iron, ASIN B0H5HNYNSX, https://www.amazon.com/dp/B0H5HNYNSX (one box, dearer est.).
