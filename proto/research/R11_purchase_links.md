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
