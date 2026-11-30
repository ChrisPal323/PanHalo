# R11 link check: independent check of the purchase list (30 November 2026)

Job: open every main and every alternate link of `proto/order/PURCHASE_LIST.md` (r4 rewrite, commit 189ac76) and compare the page with the line. Lines 5, 6, 7, 7b, 8, 18, 19 and 30 ("set by the r4 design, to be completed") are not checked here.

## How it was checked

- **Pages opened: none could be.** The page reader was tried first on pyrodrone.com, www.amazon.com and www.digikey.com (twice). Each failed with "host does not resolve": these shops are outside this session's allowed network. The reader's own instruction is to stop trying further sites after that, so no other shop page was tried. To turn the column "opened" into "yes", the session's network settings must allow at least: www.amazon.com, pyrodrone.com, usa.banggood.com, www.digikey.com, www.digikey.co.uk, www.mouser.com, www.zoro.com, www.mcmaster.com, www.twpinc.com, www.onlinemetals.com, cshyde.com, www.ellsworth.com, www.applied.com, shop.boeing.com, www.staples.com.
- **Instead: a web search for each line's own identifier** (ASIN, DigiKey number, Zoro item number, maker part number). A line counts as "matches" when the search engine's copy of that exact page shows the same product, pack and size as the line. Prices from search copies can be days old.
- Column "opened" says **no (search: ...)** with what the search showed. "Matches": yes = the search copy of that exact page shows the stated product, size and pack; partly = the product is right but something differs; unconfirmed = no search copy of that exact page was found (the identifier may still be right).
- The shared web-search budget ran out after about 30 searches, before the Amazon alternates and three Zoro alternates were searched: those are marked "not checked".

## Results


| Line | Link | Opened | Matches | What differs / what the search showed | What I changed |
|---|---|---|---|---|---|
| 1 main | Pyrodrone FlyFishRC Flash 2004 1800KV | no (host not reachable) | **yes** | Search copy: "FlyFishRC Flash 2004 ... 1800KV", 6S, "16.5*26MM" (length x dia, = R6 4.1: 26.0 dia, 16.5 long), 12 x 12 mm mount, 12N14P, 22 AWG 150 mm, 16.6 g, USD 21.99 (one older copy 16.90). Shaft 1.5 mm stated by other sellers, not in this copy. Stock not seen today | none |
| 1 alt | Banggood USA 1993177 | no | **unconfirmed** | Two searches found no copy of this Banggood page. Other live pages for the same motor: RaceDayQuads "FlyFishRC Flash 2004 1800Kv Motor" (racedayquads.com/products/flyfishrc-flash-2004-1800kv-micro-motor), price not seen | none (a RaceDayQuads alternate is possible; lead's choice) |
| 1 four-pack | Amazon B0D266RKY6 ("2004 Plus") | no | n/a (not ours) | Confirmed again that "2004 Plus" is LANNRC's motor (rcdrone.top LANNRC 2004 Plus page: 1800/2500/3000KV, 4-pack option, 16.5 g). It is not the FlyFishRC Flash 2004. No Flash 2004 four-pack found on amazon.com. The list's warning stands | none |
| 2 main | DigiKey 9560994 | no | **yes** | Title "LP103450JH+PCM+PTC+2 WIRES 70MM Jauch Quartz", 3.7 V 1.9 Ah, 52.0 x 34.5 x 10.8 mm. One DigiKey copy: 536 in stock at USD 17.10; another copy: 28 weeks lead time. **Stock UNCONFIRMED: if it shows 28 weeks, use the UK page** | none |
| 2 alt | DigiKey UK 21725044 | no | yes | Same part, GBP 12.41, "air shipments unavailable" | none |
| 3 main | DigiKey WM15265-ND | no | **yes** | "6 Position Cable Assembly Rectangular Socket to Socket, **Reversed** 0.328' (100.00mm)". US price USD 5.32 (line said 5.06). Austria site 569 in stock. Reversed = the line's meter check is needed (already in the line) | price 5.06 -> 5.32, line 10 -> 11 |
| 3 alt | Mouser 538-15134-0601 | no | unconfirmed | No Mouser copy for this number; Mouser carries the 15134 series under 538-. RS UK 125-0740 is the same Molex 15134-0601 (100 mm, GBP 4.69) | none |
| 3b main | DigiKey WM15261-ND | no | **yes** | "5 Position ... Socket to Socket 0.328' (100.00mm)", not reversed; about USD 3.76 at 10 pcs, 20 weeks factory lead time | none |
| 3b alt | Mouser 538-15134-0501 | no | not checked | - | none |
| 4 main | Amazon BNTECHGO B01MFEV8SG | no | unconfirmed | Product exists (BNTECHGO 22 AWG red + black 10 ft each, 60 x 0.08 mm, 200 C, 600 V, part SW22A60008F10C2) but one copy of that product carries **ASIN B01C5DBKW6**, not B01MFEV8SG. Check the ASIN on the page | none (flag) |
| 4 alt | Amazon BNTECHGO B07HGT44XY | no | unconfirmed | 25 ft red + 25 ft black product exists (Newegg copy); ASIN not seen | none |
| 9 main | Zoro G902585077 | no | **yes** | BULK-RS-S50FDA-364: 12 x 12 in x 0.5 mm, 50A, FDA, max 450 F, **red**, non-adhesive; USD 12.35 to 16.55 | none |
| 9 alt | Amazon B0B56G4QFT | no | not checked | - | none |
| 10 main | McMaster 86465K21 | no | **yes** | "Extreme-Temperature Silicone Rubber", translucent, plain back, 1/32 in, 12 x 12 in, FDA 21 CFR 177.2600. Price and temperature not seen | none |
| 10 alt | Zoro G902583981 | no | not checked | - | none |
| 11 main | Zoro G7806539 | no | **partly** | Right product (semi-clear 60A 1/16 x 12 x 12 in, max 450 F) but **USD 11.65**, not 8.79 (+33 %). FDA statement not in this item's copy (its 1/8 in twin cites FDA 177.2600) | price 8.79 -> 11.65, line 9 -> 12 |
| 11 alt | Zoro G6260064 | no | not checked | - | none |
| 12 main | Amazon B0F3WNLBFZ | no | **unconfirmed** | No copy of this ASIN found; similar 500 x 500 mm transparent sheets exist (one eBay listing ended). Food grade and 200 C not confirmed. **Weakest line of the list: the founder must check size 500 x 500 x 2 mm, food grade and 200 C on the page** | none (flag) |
| 12 alt | Amazon B0812YRSVZ | no | not checked | - | none |
| 13 main | Zoro G2444628 | no | **partly** | 12 x 12 x 1/8 in closed cell, black, but **USD 26.39** (line said 37.39, -29 %); material not stated in the copy (red twin ZUSASSR-102 is silicone) | price -> 26.39, line -> 26; "check material says silicone" added |
| 13 alt | Zoro G2442607 | no | not checked | - | none |
| 14 main | Zoro G600436688 | no | **yes** | ZUSA-HT-3667, 4 mm ID x 6 mm OD, 1 mm wall, 10 ft, FDA + 3A, USD 16.65 | none |
| 14 alt | Zoro G300436407 | no | yes | ZUSA-HT-3668, same tube 5 ft (seen in results) | none |
| 15 main | Amazon uxcell B01MRIQY7E | no | unconfirmed | ASIN not found; uxcell 2 x 3 mm tube exists in 1 m and 5 m listings; a 2 m one not seen | none (flag) |
| 15 alt | Amazon uxcell B01MXJHJ6E | no | not checked | - | none |
| 16 main | Zoro G502584425 | no | **yes** | ZUSA-RC-330, 2 mm, 100 ft, 70A, red, FDA 177.2600, USD 31.69 | none |
| 16 alt | (none before) | - | - | Found Zoro ZUSA-RC-1457 (G302584434): 2 mm, 25 ft, 70A, USD 20.25, colour not in the title | **added as alternate** |
| 17 main | TWP 40 mesh T304 .010 | no | **yes** | Page exists: 40 x 40 per inch, 0.010 in (0.254 mm) wire, T304, ASTM E2016. Price not seen | none |
| 17 alt | Online Metals mp-00002030 | no | **unconfirmed** | This product number was not found; neighbouring numbers (2012, 2031) are other meshes. Alcobra Metals sells 40 x .010 T304 (USD 13.62 to 37.48) | none (flag: alternate may be wrong) |
| 20 main | Zoro G7189940 | no | **yes** | Momentive RTV108-3TG, 2.8 oz, translucent (title says clear), -75 to 400 F, USD 15.55 | none |
| 20 alt | Boeing RTV108-2-80Z=02 | no | yes | "Momentive RTV108 Sealant, Translucent, 2.8 oz tube" | none |
| 21 main | Ellsworth DOWSIL 748 90 mL | no | **yes** | In stock, USD 18.17 (1 to 11), Dow SKU 2455846 | none |
| 21 alt | Applied 101915578 | no | yes | Page exists ("DOWSIL 748 90 ml tube") | none |
| 22 main | Zoro G5124366 | no | **yes** | Super Lube 21030, 3 oz, NSF H1, NLGI 2, USD 8.00 or 10.99 (two copies) | none |
| 22 alt | Applied 106507104 | no | not checked | - | none |
| 23 main | Amazon 3M 425 B007Y7DOWI | no | unconfirmed | 3M 425 2 in x 5 yd is a real product (4.6 mil, acrylic, -65 to 300 F) but the ASIN was not found | none |
| 23 alt | Amazon B000SUIOB4 (60 yd) | no | not checked | 60 yd is far more than needed | **replaced** by Zoro 3M 425 2 in x 5 yd (G4036164), USD 18.59 |
| 24 main | C&S Hyde 72-CG-.032M-12x12 | no | **yes** (series page) | Catalog row: commercial grade, 1/32 in, 12 x 12 in, USD 18.82; -A is the adhesive one. Temperature not stated | none |
| 24 alt | Zoro G2444777 | no | not checked | - | none |
| 25 main | Amazon AIYUNNI B08JQN7PBD | no | **unconfirmed** | No copy with this ASIN. A 100 x 100 x 0.5 mm 6.0 W/mK pad appears under ASIN B086W1M474 (reseller copy); AIYUNNI also sells 12 W/mK pads. Check thickness 0.5 mm and "insulated" on the page | none (flag) |
| 25 alt | Amazon B0B14B1HL8 | no | not checked | - | none |
| 26 main | Amazon GENNEL G104 B019MRN4JA | no | partly | G104 20 g white, non-conductive, -50 to 300 C, spatula: product confirmed; ASIN not seen | none |
| 26 alt | Amazon B019MSVEBY | no | not checked | - | none |
| 27 main | Amazon Loctite 243 B004L439FE | no | partly | Loctite 1330799 = 243, 6 ml tube: confirmed; ASIN not seen; other shops USD 8.49 to 12.54 | none |
| 28 main | Zoro G907455481 | no | **partly** | uni PAINT PX-20 white UBC63613, USD 3.79 each, **sold in multiples of 3 (USD 11.37)** | buy 1 -> 3, USD 8 -> 11 |
| 28 alt | Staples Sharpie 35558 | no | not checked | - | none |
| 29 main | Amazon eSUN TPU B07PM2R9ZM | no | **yes** | A reseller lists SKU B07PM2R9ZM = eSUN eTPU-95A black 1.75 mm 1 kg (eTPU-95A175B1KG) | none |
| 29 alt | Amazon B0BGMP1MZ7 | no | not checked | - | none |
| 31 main | Amazon Preciva B0DX76CVSX | no | **partly** | Reseller with this ASIN as SKU: 60 W iron, 6 tips M2 to M8, 2 rods, tweezers, 350 inserts, in stock, CAD 73.35 (about USD 52); the r4 estimate of USD 30 is too low | estimate 30 -> 50 |
| 31 alt | Amazon B0H5HNYNSX | no | not checked | - | none |

Lines 5, 6, 7, 7b, 8, 18, 19 and 30 are "set by the r4 design, to be completed": not checked, not touched.

## Totals after the corrections

Lines 1 to 28: USD 497 (was 501); with 29 and 30: 542 (was 546); with 31: 592 (was 576). Same numbers in `purchase_list.csv`.

## What the founder (or a later pass with shop access) must still do

1. Open every Amazon page. Not one Amazon ASIN of this list could be tied to its page by a search copy except B07PM2R9ZM (via a reseller) and B0DX76CVSX (via a reseller). Worst: line 12 (pan ring sheet), line 25 (thermal pad), line 15 (2 x 3 tube), line 4 (wire: ASIN may be B01C5DBKW6).
2. Line 2: check DigiKey US stock before ordering (one copy says 536 in stock, another 28 weeks).
3. Line 17 alternate (Online Metals mp-00002030) was not found: treat as unconfirmed.
4. Ask the lead to allow the shop hosts listed above in the session's network so a later pass can open the pages.
