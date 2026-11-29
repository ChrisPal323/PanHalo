# P1 purchase list: every ready-made part for one prototype, with spares

28 November 2026. For the founder. Sources, in this order: the upper-lid definition `docs/P1_architecture_r2.md` (revision 2.1, sections 2.4, 2.5, 6), the lower-lid definition `docs/P1_r2_lid_group.md` (revision 3, sections 2, 11), `pcb/board_interfaces.md` (fan board "B-0 resolved", head board revision 2), `cad/p1/bought/`, research R2, R5 to R9, and brief section 10 (10.10 wins). The same rows are in `purchase_list.csv` (one row per part, with links). The CSV and the tables of section 3 come from `make_purchase_list.py` (it writes `purchase_list.csv` and `_tables.md`): change the data there, run it, and paste the new tables into section 3.

**How to read the "Listing" column.** *Seen today* = found by a web search on 28 November 2026 (search result text, the page itself not always opened). *From earlier research* = the listing the research files give, not re-checked today. *NOT FOUND* = no listing found: the cell says exactly what to search for. **Every price marked "est" is an estimate.** Open every link before you pay: stock and prices change.

**Not on this list (they are made or quoted elsewhere):** the glass dome M-D01 (its own request for quotes), every JLC part (boards with their soldered parts, printed, machined and sheet parts), and the things you already have in the kitchen (pan, oven, hob, three tins, kitchen scale, a flat stone worktop or a piece of float glass, a board 340 mm or larger and a 2-5 kg weight, a roll of packing tape as the drum-top stand).

## 1. Part numbers changed by this list (brief 10.10 item 9)

The two definitions both used BP-42, BP-50, BP-51 and BP-52. The upper lid keeps its numbers. The lower lid's four get new ones. **BP-60 to BP-64 are already taken by the upper lid (threadlocker, thermal paste, milligram scale, splice, feeler set), so the first free numbers are BP-65 to BP-68.** New tool rows that neither definition numbered are BP-69 to BP-72. The definitions keep their own text.

| New | Old (lower lid) | What |
|---|---|---|
| BP-65 | BP-42 | Large closed-cell silicone sponge sheet for the alternative pan ring S1x |
| BP-66 | BP-50 | M3 x 6 dog-point set screw (the nut's lock) |
| BP-67 | BP-51 | Silicone-free PTFE thread grease (Super Lube 21030) |
| BP-68 | BP-52 | Lower-lid checks: polarising film, paint pen, luggage scale (its pin gauges, feelers and keys are merged into BP-64b, BP-64a, BP-22b) |

## 2. When to buy, and what it costs

| Group | When | Rows | Cost (USD, about) |
|---|---|---|---|
| (a) | **Now.** Measure on arrival: the hat, hub cup and screw lengths wait for the motors (gate G1); the head waits for the packs (gate G2); **the boards' socket pin order waits for the cables (gate G4)**; the hat's seat waits for the thermostat's real size | 11 | **220** |
| (b) | With the JLC orders (needed at assembly). **Request the filter-media samples (BP-05) now**: they come from a maker and take longest | 39 | **747** |
| (c) | Tools and consumables, any time before assembly | 17 | **507** |
| | **Total** | **67** | **about 1,474** (mostly estimates, before shipping and tax) |
| Optional | PEEK nozzle rings M-C02p from an outside shop (2 rings) and RTV106 for gas | 2 | about 280 (est.) |

**The nozzle ring (brief 10.10 item 2).** P1 is built from the JLC orders alone: the **acetal ring from JLCCNC** (bore sized for 15 C) is the ring the first build uses on induction; its bypass of about 7 to 12 % (est.) is accepted and measured in the air test. **The PEEK rings from an outside machining shop are an optional order: recommended, and required before any gas test.** The 1.5 mm nozzle ring stays acetal. (Where `P1_r2_lid_group.md` calls the PEEK ring "the baseline", brief 10.10 wins.)

**Why the cables are in group (a).** The fan board, Hall board and head board assume a cable wired pin 1 to pin 1; DigiKey describes the 6-way cable as "Reversed". Beep every cable before the board order is released (gate G4). DigiKey also shows a 20-week factory lead time for these cables when stock runs out: buy them first.

## 3. The list

### (a) Buy now and measure: made parts and boards wait for these

| No. (old) | Part | Spec that matters for fit | Need / buy | Maker part no. and shop | Price (USD) | Listing | Check on arrival | Alternate |
|---|---|---|---|---|---|---|---|---|
| BP-50 | Fan motor, first choice: FlyFishRC Flash 2004 1800KV | 26.0 mm across, 16.5 mm long incl. 1.5 mm shaft stub; 4 x M2 base; 22 AWG leads 150 mm; N52SH stated | 1 / 3 | Flash 2004 1800KV, Pyrodrone [link](https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-1800kv) | 21.99 per 1; line **65.97** (seen (search snippet, page date not shown)) | seen today (28 Nov 2026) | The 16 measurements of R6 section 10 on all three (gate G1); photos beside a ruler | WREKD $20.49 (earlier research); RaceDayQuads $16.89 pre-order; Amazon.com: none found |
| BP-51 | Fan motor, second source: FlyFishRC Flash 1804 2450KV | 23.8 mm across, 16.5 mm long; same hat and hub cup | 0 / 2 | Flash 1804 2450KV, RaceDayQuads [link](https://www.racedayquads.com/products/flyfishrc-flash-1804-2450kv-micro-motor) | 15.89 per 1; line **31.78** (seen (search snippet)) | seen today (28 Nov 2026) | R6 section 10 measurements (gate G1) | Amazon.com B0DR8PRZ44 (bundle listing, single-motor option; earlier research); Pyrodrone $20.99 |
| BP-52 | Battery pack for heat tests: Jauch LP103450JH+PCM+PTC+2 WIRES 70MM | 1,920 mAh, discharge to 60 C; listed 54.0 x 34.5 x 10.5 mm; USED ONLY IF 10.34 mm THICK OR LESS (brief 10.10 item 6); 2 bare wires 70 mm | 1 / 2 | LP103450JH+PCM+PTC+2 WIRES 70MM (DigiKey 3027-LP103450JH+PCM+PTC+2WIRES70MM-ND), DigiKey (marketplace, shipped by Jauch, about 14 days) [link](https://www.digikey.com/en/products/detail/jauch-quartz/LP103450JH-PCM-PTC-2-WIRES-70MM/13540136) | 17.00 per 1; line **34.00** (seen EUR 14.57 on digikey.es; USD est; marketplace shipping fee not seen) | seen today (28 Nov 2026) | Meter: which wire is plus, 3.6-3.9 V; thickness 10.34 or less (else not used); wire gauge (24-18 AWG into E1-J2, 26/28 needs the splice BP-63); data-sheet limits (gate G2) | Farnell/element14 (Jauch sheet seen there in R7) |
| BP-53 | Battery pack for runtime (induction only): US Electronics USE-104060-3K-PCBJST | 3,000 mAh (2,950 min), discharge to 55 C; 62.0 x 40.5 x 10.0 mm max; JST PH 2-pin plug, 26 AWG 153 mm | 1 / 1 | USE-104060-3K-PCBJST (Zoro G322842637), Zoro [link](https://www.zoro.com/us-electronics-3000-mah-li-po-battery-use-104060-3k-pcbjst/i/G322842637/) | 26.85 per 1; line **26.85** (seen (search snippet); hazmat shipping may add) | seen today (28 Nov 2026) | Meter on the plug: which contact is plus (no standard); L x W x T; read max continuous discharge on the data sheet (gate G2) | NOT DigiKey ($350 flat marketplace shipping, R7) |
| BP-12 | Fire thermostat KSD9700, normally closed, automatic reset, METAL CAN, 130 C | Can 20 x 7.4 x 3.6 mm (return if over 20.5 x 7.6 x 3.8: the hat's seat is 21 x 8 x 0.6); leads 24-18 AWG | 1 / 5 | KSD9700 130 C NC metal (MECCANIXITY 5 pcs, ASIN B0FF9MWQ49), Amazon [link](https://www.amazon.com/MECCANIXITY-Thermostat-Temperature-Controller-Electrical/dp/B0FF9MWQ49) | 10.00 per 5; line **10.00** (est (price not shown in search)) | seen today (28 Nov 2026) (size not stated on the listing) | Body size with calipers; hot-plate test beside a probe thermometer: opens 125-135 C, closes again above 80 C; meter case to each lead (if joined: polyimide tape under it) | uxcell 130 C metal, 2 pcs, ASIN B07PFVFZRF (seen today); Fruugo $15.95 (seen) |
| BP-12b | Fire thermostat KSD9700 NC metal can, 125 C (spare temperature) | as BP-12 | 0 / 2 | KSD9700 125 C NC metal, Amazon | 8.00 per 2; line **8.00** (est) | NOT FOUND today: search Amazon 'KSD9700 125C normally closed metal' | as BP-12 | uxcell KSD9700 range (45-130 C kit B09921DRKM seen; 125 C single not confirmed) |
| BP-12c | Fire thermostat KSD9700 NC metal can, 135 C (spare temperature) | as BP-12 | 0 / 2 | KSD9700 135 C NC metal, Amazon / ampul.eu [link](https://ampul.eu/en/thermostats/6441-thermostat-ksd9700-250v-30a-nc) | 8.00 per 2; line **8.00** (est) | NOT FOUND today on Amazon: search 'KSD9700 135C normally closed metal'; ampul.eu lists 135 C but its body is 20 x 10 x 4 (too big: check) | as BP-12 | - |
| BP-54a | Ready-made cable, Molex PicoBlade, 6 circuits, 100 mm, both ends plugged (head board E1-J5 to fan board E2-J4) | 1.25 mm pitch; 28 AWG UL1061 wire; DigiKey calls it 'Reversed' (see check) | 1 / 2 | Molex 0151340601 (15134-0601), DigiKey [link](https://www.digikey.com/en/products/detail/molex/0151340601/6198155) | 6.41 per 1; line **12.82** (seen (10-pc price on a cached page)) | seen today (28 Nov 2026) | Beep every wire end to end and write which pin meets which (gate G4: the boards' pin order is set from this BEFORE the board order); read the wire's printed temperature | RS 125-0740 (same part) |
| BP-54b | Ready-made cable, PicoBlade, 5 circuits, 100 mm (drum cable, Hall board M-E03 to fan board E2-J5; one more on the bench for balancing, 6.5) | as BP-54a | 2 / 3 | Molex 0151340501 (15134-0501), DigiKey [link](https://www.digikey.com/en/products/detail/molex/0151340501/6198151) | 4.43 per 1; line **13.29** (seen) | seen today (28 Nov 2026) | as BP-54a (gate G4; the Hall board assumes pin 1 to pin 1) | Mouser (not checked) |
| BP-54c | Ready-made cable, PicoBlade, 2 circuits, 150 mm (exhaust probe M-E04 to E2-J6; was 100 mm, changed by the fan board) | as BP-54a; route about 99 mm | 1 / 2 | Molex 0151340202 (15134-0202), DigiKey WM15250-ND, DigiKey [link](https://www.digikey.com/en/products/detail/molex/0151340202/6198140) | 2.47 per 1; line **4.94** (seen) | seen today (28 Nov 2026) | as BP-54a | - |
| BP-54d | Ready-made cable, PicoBlade, 2 circuits, 50 mm (intake probe M-E04 to Hall board J2) | as BP-54a | 1 / 2 | Molex 0151340200 (15134-0200), DigiKey [link](https://www.digikey.com/en/products/detail/molex/0151340200/) | 2.35 per 1; line **4.70** (est (50 mm exists per DigiKey; this number follows the series pattern, not seen)) | NOT FOUND today as a page: search DigiKey 'PicoBlade 2 circuit 50mm 15134' | as BP-54a | - |

**Group A total: about $220** (mostly estimates; before shipping and tax).

### (b) With the JLC orders

| No. (old) | Part | Spec that matters for fit | Need / buy | Maker part no. and shop | Price (USD) | Listing | Check on arrival | Alternate |
|---|---|---|---|---|---|---|---|---|
| BP-55 | Silicone-insulated stranded wire 22 AWG, red and black | OD about 1.7 mm; 200 C; two 140 mm supply wires, two 60 mm tails | 0.6 / 1 | BNTECHGO 22 AWG silicone, 10 ft red + 10 ft black (ASIN B01MFEV8SG), Amazon [link](https://www.amazon.com/BNTECHGO-Silicone-Flexible-Strands-Stranded/dp/B01MFEV8SG) | 9.00 per 2 x 3 m; line **9.00** (est) | seen today (28 Nov 2026) | OD 1.6-1.8 mm; strips cleanly 8 mm | EvZ 22 AWG pair B07D3MVRMR (seen) |
| BP-30 | Thermal gap pad, electrically insulating, 0.5 mm, rated 150 C or more | Disc dia 30 on the hat boss; 6 x 6 pieces on RT2 and TH1 | 1 / 1 | AIYUNNI thermal pad 100 x 100 x 0.5 mm, 6 W/mK, -40 to 200 C (ASIN B08JQN7PBD), Amazon [link](https://www.amazon.com/AIYUNNI-Thermal-pad/dp/B08JQN7PBD) | 9.00 per 1 sheet; line **9.00** (est) | seen today (28 Nov 2026) | Thickness 0.45-0.55 uncompressed; listing says insulating | OwlTree 4-pack 0.5/1/1.5/2 mm B096ZNHY8F (seen) |
| BP-30b | Thermal gap pad 0.6 mm (the definition's second thickness) | as BP-30 | 0 / 1 | -, Amazon | 9.00 per 1 sheet; line **9.00** (est) | NOT FOUND today: search Amazon 'thermal pad 0.6mm 100x100 insulating 200C' | as BP-30 | - |
| BP-56 | Aerogel insulation sheet 1.0 mm | Disc dia 53 in the head floor recess; about 0.02 W/mK; rated 200 C or more | 1 / 1 | 1.0 mm aerogel sheet 30 x 30 cm, 450 C stated, adhesive backed (ASIN B0FR78Q8NZ), Amazon [link](https://www.amazon.com/Insulation-Temperature-Resistant-Waterproof-Mechanical/dp/B0FR78Q8NZ) | 15.00 per 1; line **15.00** (est) | seen today (28 Nov 2026) | Thickness 0.9-1.1; the adhesive backing's own rating is not stated: peel it or face it down onto the floor (lead to accept) | 1.0 mm sheet without adhesive B0FLY4HTV6 (seen); NOT roVa Flex MAX (120 C only); second choice per definition: 1.0 mm closed-cell silicone foam |
| BP-57 | Solid silicone rubber sheet 0.5 mm, 60A | Ring on the head floor, ring under the guard, washers under the floor screws (two layers) | 1 / 1 | -, McMaster-Carr / Amazon | 12.00 per 150 x 150 or larger; line **12.00** (est) | NOT FOUND today: search McMaster 'silicone rubber sheet 0.5 mm' or 1/64 in (0.4 mm); 1/32 in (0.8, BP-45) is too thick | Thickness 0.4-0.6 | - |
| BP-42 | Closed-cell silicone sponge sheet 3.2 mm (1/8 in) | Pilaster pads (4); kidney and deck-hole plugs; fresh-air seal ring r 35.5-37.0 if the measured gap is 1.92-2.56 | 1 / 1 | MRP silicone sponge rubber 1/8 x 12 x 12 in, closed cell, -100 to 500 F (ASIN B074YZNC3H), Amazon [link](https://www.amazon.com/SILICONE-SPONGE-RUBBER-12/dp/B074YZNC3H) | 15.00 per 1; line **15.00** (est) | seen today (28 Nov 2026) | Thickness 3.0-3.4 unsqueezed | McMaster closed-cell silicone foam |
| BP-42b | Closed-cell silicone sponge sheet 2.4 mm (3/32 in) | Seal ring if the gap is 1.44-1.92 | 0 / 1 | -, Amazon / McMaster | 15.00 per 1; line **15.00** (est) | NOT FOUND today: search 'silicone sponge closed cell 3/32 inch sheet' | Thickness 2.2-2.6 | - |
| BP-42c | Closed-cell silicone sponge sheet 4.0 mm | Seal ring if the gap is 2.56-3.2 | 0 / 1 | -, Amazon / McMaster | 15.00 per 1; line **15.00** (est) | NOT FOUND today at 4.0; nearest seen: USA Sealing 3/16 in (4.8) ZUSASSR-27 (adhesive backed, B07Y51KV8C): lead to accept 4.8 or search '4mm silicone sponge sheet' | Thickness | - |
| BP-65 (BP-42 (lower lid)) | Closed-cell silicone sponge sheet 3.0-3.2 mm, large: alternative pan ring S1x (induction only) | Ring dia 249 / 326: needs 350 mm square for one piece; a 305 mm wide sheet needs three butted arcs | 0 / 1 | MRP silicone sponge 1/8 x 12 x 36 in (ASIN B074Z2XQD1), Amazon [link](https://www.amazon.com/SILICONE-SPONGE-RUBBER-12-36/dp/B074Z2XQD1) | 35.00 per 1; line **35.00** (est) | seen today (28 Nov 2026) (305 mm wide: arcs only) | Thickness; used only if the measured rim leak spoils the air-wash (brief 10.9) | McMaster silicone foam (earlier research, 350 mm not confirmed) |
| BP-31 | Aluminium foil tape 50 mm, adhesive rated 150 C or more | Whole underside of the head floor; cable groove; holds the thermostat; balance weights | 1 / 1 | 3M 4380, 2 in x 55 yd, acrylic, -30 to 300 F (149 C) (ASIN B007ZTAQBC), Amazon [link](https://www.amazon.com/3M-Aluminum-Adhesive-Performance-Temperature/dp/B007ZTAQBC) | 25.00 per 1 roll; line **25.00** (est) | seen today (28 Nov 2026) (rated 149 C: 1 K under the definition's 150 C) | Bright face; adhesive rating on the box | 3M 363 glass-cloth/aluminium, silicone adhesive (recalled to about 316 C; not seen today) |
| BP-26 | Polyimide (Kapton) tape | Spreader plate; holding probes; under a thermostat whose case is joined to a lead | 1 / 1 | -, Amazon | 10.00 per 1 roll; line **10.00** (est) | from earlier research (R2: any); not searched today: search Amazon 'polyimide tape 10 mm 260C' | - | - |
| BP-58a | Round spacer for M3, unthreaded, stainless, OD 5 x 9.0 mm (drum column sleeves) | OD 5.0 into the stubs' 5.3 holes (the sleeves locate the drum halves and carry the clamp, brief 10.10 item 7); bore 3.2 | 4 / 8 | -, McMaster-Carr (made to order) / Lyn-Tron / RAF [link](https://www.mcmaster.com/products/spacers/) | 2.50 per 1; line **20.00** (est) | NOT FOUND today at OD 5: stock M3 stainless spacers are OD 6 (RAF M053x) or OD 4.5 (RAF M050x). Ask McMaster's made-to-order spacers or Lyn-Tron for OD 5.0 x 9.0 x ID 3.2, 18-8 | OD 4.95-5.05, length 8.95-9.05 | Lead decision: OD 4.5 stock spacer (0.4 per side loose in 5.3) or a printed-hole change |
| BP-58b | Round spacer for M3, unthreaded, stainless, OD 5 x 2.5 mm (head floor) | Under each floor boss with shims | 4 / 8 | -, McMaster-Carr / Lyn-Tron / RAF [link](https://www.mcmaster.com/products/spacers/) | 1.50 per 1; line **12.00** (est) | NOT FOUND today: as BP-58a, OD 5.0 x 2.5 x ID 3.2 | Length 2.45-2.55 | OD 4.5 stock (RAF M050x series) if the lead accepts |
| BP-58c | M3 stainless shim washers DIN 988, 3 x 6 mm, 0.1 / 0.2 / 0.3 mm | Stack under the head-floor spacers to the measured boss heights | 1 / 1 | A2 DIN 988 shim set M3 x 6 x 0.1/0.2/0.3/0.5 (eBay item 296613287777), eBay (specialist sellers) [link](https://www.ebay.de/itm/296613287777) | 12.00 per 100 each; line **12.00** (est) | seen today (28 Nov 2026) | Thickness of each kind with calipers | Accu HSHN-3-6-(t)-A2 (0.4 and 1.0 seen; 0.1-0.3 not confirmed) |
| BP-59a | M2 A2 countersunk hex-socket screws x 4 and x 8, with M2 hex nuts | Head 3.8-4.0 dia x 1.2 (check: sold to 'DIN 7991' though it starts at M3); 1.3 mm key | 7 / 1 | Elantek 360 pcs M2 304 countersunk kit, M2 x 4 to x 20, 20 each + 180 nuts (ASIN B0BC94ZQVR), Amazon [link](https://www.amazon.com/Elantek-Metric-304-Stainless-Socket-Assortment/dp/B0BC94ZQVR) | 15.00 per kit; line **15.00** (est) | seen today (28 Nov 2026) | Head dia and height with calipers; key size 1.3 | Hilitchi 210 pcs B06Y3P4YGN (x 6 to x 16 only: no x 4) |
| BP-59b | M2 A2 countersunk hex-socket screws x 3 and x 5 (motor base and bell face: length chosen at gate G1) | as BP-59a | 6 / 40 | -, Accu / Aspen / Amazon [link](https://accu-components.com/us/) | 0.30 per 20 each; line **12.00** (est) | NOT FOUND today: search accu-components.com 'M2 x 3mm countersunk socket A2' and 'M2 x 5mm' | as BP-59a | - |
| BP-59c | M2 shim washers 0.1 / 0.2 / 0.3 mm | Under the motor if the back-plate gap is short (A5, B4) | 1 / 1 | -, eBay / Accu | 8.00 per set; line **8.00** (est) | NOT FOUND today: search 'DIN 988 shim washer M2 2x4.5 stainless' | Thickness | - |
| BP-16 | M3 A2 button head ISO 7380: M3 x 5 (3) and M3 x 12 (4); M3 socket cap ISO 4762 M3 x 8 (4) | 2.0 mm key (button), 2.5 mm key (cap) | 11 / 40 | any A2 ISO 7380 / ISO 4762 kit, Amazon | 0.25 per bags of 10-50; line **15.00** (est) | from earlier research (R2: any A2); not searched today: search Amazon 'M3 button head 304 stainless assortment ISO 7380' | Head sizes; A2 marking | McMaster-Carr |
| BP-18 | M3 A2 hex nuts ISO 4032 (5.5 AF) and washers ISO 7089 (3.2 x 7 x 0.5) | Nuts into class-N pockets 5.8 AF | 15 / 40 | any A2, Amazon | 0.10 per bags; line **8.00** (est) | from earlier research (R2); not searched today | 5.5 AF, 2.4 thick | McMaster-Carr |
| BP-17 | M3 x 10 countersunk hex socket ISO 10642, A2 (rim: seat ring to top ring) | Head dk 5.54-5.81 actual; 2.0 mm key; sits 0.1 proud to 0.5 under in the 6.5 countersinks | 12 / 30 | RS PRO 232-8366, RS (or any A2 ISO 10642) [link](https://uk.rs-online.com/web/p/socket-screws/2328366) | 0.25 per 50; line **12.00** (est) | from earlier research (R9) | Head dia; runs through every seat-ring boss by hand | Amazon M3 countersunk 304 kits (seen today in the M2 search: B0F9VSYWXY covers M2-M5) |
| BP-66 (BP-50 (lower lid)) | Set screw M3 x 6, dog point, ISO 4028 / DIN 915, A2 (the nut's lock) | Dog dia 1.75-2.0, length 1.5-1.75 (must be over 1.2, the notch depth); 1.5 mm key | 1 / 10 | Accu SSD-M3-6-A2, Accu [link](https://accu-components.com/us/dog-point-set-screws/5161-SSD-M3-6-A2) | 0.40 per 1; line **4.00** (est (price not seen)) | seen today (28 Nov 2026) | Dog length over 1.2 with calipers | - |
| BP-11 | Disc magnets N42SH 1/8 x 1/16 in (3.18 x 1.59 mm), nickel, 150 C | Pockets dia 3.25 x 1.7 deep in the cap (3); one spare for the bench interlock test E4 | 4 / 10 | K&J Magnetics D21SH, K&J Magnetics [link](https://www.kjmagnetics.com/d21sh-neodymium-high-temp-disc-magnet) | 0.50 per 10; line **5.00** (est (R9 saw 1.68, unit or pack unclear)) | from earlier research (R9) | Dia 3.15-3.22, thickness 1.55-1.62; all the same face up | First4Magnets SmCo F332SC (300 C; thickness to check) |
| BP-63 | Lever splice, 2 conductors (WAGO 221-412) | Fall-back joining thin Jauch leads to 22 AWG tails | 0 / 2 | WAGO 221-412, Amazon / RS / Farnell [link](https://uk.rs-online.com/web/p/splice-connectors/8837544) | 1.00 per 1; line **2.00** (est) | seen today (28 Nov 2026): its range is 24-12 AWG (0.2-4 mm2): it does NOT take 26 or 28 AWG | Wire gauge of the Jauch leads first | No splice found that states 26/28 AWG stranded: open item |
| BP-60 | Medium threadlocker, rated 150 C or more (Loctite 243 class) | Bell-face, motor-base, clamp-ring and hat-post screws | 1 / 1 | Loctite 243, 6 ml, Amazon | 9.00 per 1; line **9.00** (est) | from earlier research; not searched today: search Amazon 'Loctite 243 6ml' (Henkel states about 180 C, recalled) | - | - |
| BP-61 | Silicone thermal paste rated 200 C, non-conductive | Motor base to hat; thermostat to its seat; probe in the dummy pack | 1 / 1 | GENNEL G104 silicone heat sink compound, -50 to 300 C stated (ASIN B01M0TE8WJ), Amazon [link](https://www.amazon.com/GENNEL-100gram-Silicone-Compound-Heatsink/dp/B01M0TE8WJ) | 10.00 per 100 g; line **10.00** (est) | seen today (28 Nov 2026) | - | Thermal Grizzly Aeronaut (-150 to 200 C, seen) |
| BP-20 | DOWSIL 748 neutral-cure silicone sealant | Hat flange; inlet sleeve; M-E03 edge; lead slot; skin and neck cable holes; filter-pack potting; plug dabs | 1 / 2 | DOWSIL 748, 90 ml tube (Applied 101915578), Applied Industrial [link](https://www.applied.com/c-brands/c-dow/c-dowsil-lentus/748-90ml-tube/DOWSIL-748-Non-Corrosive-Sealant/p/101915578) | 22.00 per 90 ml; line **44.00** (est) | from earlier research (R5) | Within its date | Motion SKU 00786532; McMaster-Carr |
| BP-21 | Momentive RTV108 translucent (food-side bonds: S1, pads, band G6, mesh, tube and cord joints, magnets) | 72 h cure before heat; acetoxy: keep off filter media and boards | 1 / 2 | Momentive RTV108 3TG, 2.8 oz (Zoro G7189940), Zoro [link](https://www.zoro.com/momentive-sealant-silicone-28-oz-clear-28-oz-translucent-temp-range-75-to-400-degrees-f-rtv108-3tg/i/G7189940/) | 15.19 per 2.8 oz; line **30.38** (seen) | seen today (28 Nov 2026) | Within its date | TestEquity $9.53 (seen); McMaster-Carr |
| BP-67 (BP-51 (lower lid)) | Thread grease, silicone-free, food grade, PTFE: Super Lube 21030 | M87.6 hub thread (a film) | 1 / 1 | Super Lube 21030, 3 oz (Zoro G5124366), Zoro [link](https://www.zoro.com/super-lube-3-oz-multipurpose-grease-tube-translucent-white-21030/i/G5124366) | 10.99 per 3 oz; line **10.99** (seen) | seen today (28 Nov 2026) | Label says 21030 (not 92003/93003: those are silicone grease) | Walmart $8.39 (seen); Amazon (May 2024 deal only) |
| BP-05 | Pleat media, glass fibre F7-F8, uncharged, 46 Pa or less, both hobs | 0.45-0.55 mm thick; 138 mm disc, 46 pleats at 3.0, 10 deep; 130 C or more | 1 / 1 | RT Air Filtech RT-HGF07 / RT-HGF08 glass-fibre paper (sample request), Made-in-China (maker sample) [link](https://rtfiltech.en.made-in-china.com/product/ysLEGXpdSCkj/China-Rt-Hot-Sales-Glass-Fiber-Filter-Paper.html) | 80.00 per 1-2 m2 per grade; line **80.00** (est (sample plus courier)) | from earlier research (R5); REQUEST SAMPLES NOW (long lead) | Thickness; resistance per R5 6.2 | Ahlstrom glass F8 (filtration@ahlstrom.com, R5) |
| BP-06 | Honeycomb activated-carbon block 100 x 100 x 20 mm | Cored to dia 66 (70 mm hole saw) and trimmed to 19.5 | 1 / 4 | Honeycomb activated carbon block (KLC International), KLC International (B2B) [link](https://www.klcintl.com/air-purification-materials-honeycomb-activated-carbon-particles) | 10.00 per 1; line **40.00** (est (MOQ not seen)) | from earlier research (R2, R5) | Mineral- or carbon-bonded (survives 125 C, R5) | NOT FOUND today retail today: search Amazon 'honeycomb activated carbon filter 100x100x20' |
| BP-07 | Solid silicone sheet 2.0 mm, 350 mm square or larger (pan ring S1) | Ring dia 249 / 326; 230 C; food grade | 1 / 1 | RS PRO white silicone sheet 1 m x 1.2 m x 2 mm, RS 205-543, RS [link](https://nz.rs-online.com/web/p/rubber-sheets/0205543) | 90.00 per 1 sheet; line **90.00** (est) | from earlier research (R9) | Thickness 1.7-2.3 | Zoro 1/16 in x 36 x 24 BULK-RS-S60CLRFDA-58 if 1.6 mm is accepted |
| BP-07b | Solid silicone sheet 3.0 mm (S1 for a low dome: buy only if the dome's arrival check says so) | as BP-07 | 0 / 0 | RS PRO 205-545 (3 mm), RS | 110.00 per 1 sheet; line **0.00** (est; conditional, not in the total) | from earlier research (R2) | as BP-07 | - |
| BP-08 | Silicone sheet 1/16 in (1.6 mm), 305 x 305, 60A (S2 seat gasket, G1 hub gasket) | Tolerance +/-0.28; S2 1.4-1.9 accepted | 1 / 2 | Zoro BULK-RS-S60CLRFDA-9 (G7806539), Zoro [link](https://www.zoro.com/zoro-select-semi-clear-fda-silicone-rubber-sheet-60a-116-t-x-12-w-x-12-l-bulk-rs-s60clrfda-9/i/G7806539/) | 11.65 per 1; line **23.30** (earlier price (P04)) | from earlier research (R9) | Thickness at 6 places | Motion 11462820 |
| BP-45a | Silicone sheet 1/32 in (0.8 mm), tight tolerance, for the nut gasket G2 | G2 must measure 0.70-0.90 | 1 / 1 | McMaster-Carr 86465K21 (+/-0.18), McMaster-Carr [link](https://www.mcmaster.com/product/86465K21/) | 15.00 per 12 x 12 in; line **15.00** (est) | from earlier research (R9) | 0.70-0.90 | Zoro BULK-RS-S60CLRFDA-8 |
| BP-45b | Silicone sheet 1/32 in (0.8 mm), red 260 C, for bands G6, G7, G8 and the 0.8 shim ring | - | 1 / 1 | Zoro BULK-RS-S60-50 (G9724723), Zoro [link](https://www.zoro.com/zoro-select-rubber-silicone-132thick-12x12-60a-bulk-rs-s60-50/i/G9724723/) | 11.25 per 12 x 12 in; line **11.25** (earlier price) | from earlier research (R9) | Thickness | - |
| BP-43 | Silicone tube 4 mm bore x 6 mm, 70A, 216 C, FDA (edge tube S3, 890 mm) | OD 6.0 +/-0.3 | 1 / 1 | Zoro Select ZUSA-HT-3667, 10 ft (G600436688), Zoro [link](https://www.zoro.com/zoro-select-fda-and-3a-silicone-tubing-clear-zusa-ht-3667/i/G600436688) | 16.65 per 3.05 m; line **16.65** (earlier price) | from earlier research (R9) | OD 5.7-6.3; post-cure 4 h at 200 C if it smells | Polymax 4 x 6 black (UK) |
| BP-44 | Silicone tube 2 mm bore x 3 mm (spring ring S7 302 mm; nozzle-ring spring; joint sleeve 10 mm) | OD 3.0 +/-0.15; about 1.5 m needed | 1 / 1 | uxcell silicone tube 2 x 3 mm, 16.4 ft, Walmart / Amazon (uxcell) [link](https://www.desertcart.lk/products/280960591-uxcell-silicone-tube-2mm-id-x-3mm-od-16-4) | 6.99 per 5 m; line **6.99** (earlier price (Walmart)) | from earlier research (R9); no food statement | OD 2.85-3.15 | Zoro ZUSA-HT-3656 2 x 4 mm (needs a design change) |
| BP-46 | Silicone O-ring cord 2.0 mm, RED 232 C grade (basket cord S5, 456 mm) | 2.0 +/-0.1; NOT the blue 177 C grade | 1 / 1 | Zoro Select ZUSA-RC-330, 100 ft (G502584425), Zoro [link](https://www.zoro.com/zoro-select-silicone-round-cord-2mm-d-100-l-70a-red-zusa-rc-330/i/G502584425/) | 25.00 per 30 m; line **25.00** (est) | from earlier research (R9) | Dia 1.9-2.1; colour red | USA Industrials ZUSA-RC-1457 25 ft $21.25 (temperature not shown) |
| BP-28 | 304 stainless wire cloth 40 x 40 mesh, wire 0.010 in (two layers for the basket) | Template E must fit a 305 mm sheet (UNCONFIRMED) | 2 / 2 | McMaster-Carr 304 wire cloth 40 x 40, 12 x 12 in, McMaster-Carr [link](https://www.mcmaster.com/products/wire-cloth/) | 20.00 per 12 x 12 in; line **40.00** (est) | from earlier research (R9, page not opened) | Lay template E on it before cutting | Wovenwire 40X40-0-0095-T-304-PW |

**Group B total: about $747** (mostly estimates; before shipping and tax).

### (c) Tools and consumables

| No. (old) | Part | Spec that matters for fit | Need / buy | Maker part no. and shop | Price (USD) | Listing | Check on arrival | Alternate |
|---|---|---|---|---|---|---|---|---|
| BP-39 | Small bench power supply 0-30 V, 0-5 A, current limit, 1 mA display | Feeds the pack terminal E1-J2 for every test without a cell (brief 10.10 item 4): 3.8 V, limit 0.3 A then 2.5 A | 1 / 1 | ENGINDOT 30 V 5 A, 4-digit (10 mV, 1 mA) (ASIN B09KMS74PT), Amazon [link](https://www.amazon.com/Variable-ENGINDOT-Adjustable-Adjustment-Alligator/dp/B09KMS74PT) | 55.00 per 1; line **55.00** (est) | seen today (28 Nov 2026) | Set 3.80 V open circuit with the meter; current limit works into a 3.3 ohm resistor | NICE-POWER 30 V 5 A B0C69NHPKD (seen) |
| BP-24 | Multimeter with continuity beeper | Cables, pack polarity, first power-on | 1 / 1 | any autoranging DMM, Amazon | 30.00 per 1; line **30.00** (est) | from earlier research (R2) | - | - |
| BP-25 | USB-C charger 5 V 3 A and a USB-C data cable 2 m | Flashing, logs, charging | 1 / 1 | any, Amazon | 25.00 per 1 each; line **25.00** (est) | from earlier research (R2) | Cable carries data | - |
| BP-22a | Hex key 1.3 mm, ball end (all M2 screws) | - | 1 / 2 | Wiha 01391 (RS 280-5745), RS / Amazon [link](https://uk.rs-online.com/web/p/hex-keys/2805745) | 5.00 per 1; line **10.00** (est) | seen today (28 Nov 2026) | Fits an M2 countersunk head without play | Wiha 26413 1.3 mm ball-end screwdriver |
| BP-22b | Hex keys 1.5, 2.0 and 2.5 mm, ball end | 1.5: dog-point screw; 2.0: M3 button and countersunk; 2.5: M3 socket cap | 1 / 1 | any metric ball-end set, Amazon | 15.00 per set; line **15.00** (est) | from earlier research; search Amazon 'metric ball end hex key set 1.5 2 2.5' | - | - |
| BP-22c | Wire stripper 24-18 AWG, flush cutters, small flat screwdriver 2 mm (WAGO push buttons) | - | 1 / 1 | any, Amazon | 30.00 per 3 tools; line **30.00** (est) | from earlier research | - | - |
| BP-64a | Feeler gauge set 0.05-1.0 mm (with a 0.05 blade) | - | 1 / 1 | Draper 51720 (32 blades, 0.03-1.0), Draper / Amazon [link](https://drapertools.com/product/51720/32-blade-combination-feeler-gauge-set) | 12.00 per 1; line **12.00** (est) | from earlier research (R9) | 0.05 blade present | Vogel 411011 |
| BP-64b | Gauge pins: drill bits as pins 1.4, 1.6, 1.8, 2.0, 2.2, 2.8, 4.3, 4.7 mm | Seam (4.3 go / 4.7 no-go); nozzle (1.8 go / 2.2 no-go); basket slots (1.4 / 1.6); ring float (2.8) | 1 / 1 | HSS metric drill set 1.0-6.0 by 0.1 (shank used), Amazon | 25.00 per set; line **25.00** (est) | from earlier research; search Amazon 'HSS drill bit set 1-6mm 0.1mm increments' | Measure each shank with calipers; write the size on it | Vermont Gage ZZ minus set 1.31-4.99 mm 102400200 (Zoro G0017357; price not seen, est $250-350) |
| BP-64c | JST pin tool and a 3.3 ohm 5 W resistor | Re-pinning a PH plug; pack load test | 1 / 1 | any, Amazon | 10.00 per 2; line **10.00** (est) | from earlier research (R7) | - | - |
| BP-62 | Milligram scale 0.001 g | Balance weights (about 30 mg) | 1 / 1 | any 0.001 g pocket scale, Amazon | 20.00 per 1; line **20.00** (est (definition)) | from earlier research | Check with its calibration weight | - |
| BP-69 | Digital calipers 150 mm, 0.01 mm, with depth rod | Every arrival check | 1 / 1 | any (e.g. Mitutoyo 500-196-30, recalled), Amazon | 30.00 per 1; line **30.00** (est) | NOT FOUND today today (not searched): search Amazon 'digital caliper 150mm stainless depth rod' | Zero; check on a drill shank | - |
| BP-70 | Probe thermometer to 300 C (thermostat test on the hot plate; the founder's test 2-3 cm above the knob of a plain lid) and an oven thermometer to 150 C or more (R5 soak test) | - | 2 / 2 | any digital probe thermometer; any oven thermometer, Amazon | 15.00 per 1 each; line **25.00** (est) | NOT FOUND today today (not searched): search Amazon 'digital probe thermometer 300C' and 'oven thermometer' | Reads 100 C in boiling water (+/-2) | - |
| BP-68 (BP-52 (lower lid)) | Lower-lid checks: polarising film (two pieces), paint pen, luggage scale | Temper check of each dome; paint mark across hub and glass; 4 N m on the spanner (3.1 kg at r 130); 45 N pull tests | 1 / 1 | Edmund Optics XP40HT-40 100 x 100 mm (#45854) x 2; any paint pen; any luggage scale, Edmund Optics / Amazon [link](https://www.edmundoptics.com/p/150-x-150mm-high-temperature-linear-polarizing-film-xp40ht-40/53030/) | 40.00 per 3 items; line **70.00** (est) | from earlier research (R9) | - | Polarised sunglasses and a phone screen (definition) |
| BP-27 | Safety: lithium charging bag, metal tray, safety glasses | Every step with a pack; every run of the bare wheel | 1 / 1 | any, Amazon | 35.00 per set; line **35.00** (est) | from earlier research (R2) | - | - |
| BP-23 | Bi-metal hole saw 70 mm (2-3/4 in) with arbor (cores the carbon plug to dia 66) | Check the kerf gives dia 66 +/-0.5 | 1 / 1 | any, Hardware store / Amazon | 15.00 per 1; line **15.00** (est) | from earlier research (R2) | Core diameter | - |
| BP-71 | Stand bowl 20-26 cm across (with a towel) to hold the lid upside down | - | 1 / 1 | any kitchen bowl, kitchen / Amazon | 10.00 per 1; line **10.00** (est) | no listing needed | - | - |
| BP-72 | Bench sundries: cutting mat A2, craft knife, steel rule, scissors, tweezers, fine flat file, 240-grit paper, tin snips, syringe for sealant, nitrile and cotton gloves, isopropyl alcohol (never on the top ring), lint-free wipes, incense sticks, torch | - | 1 / 1 | any, Amazon / hardware store | 90.00 per set; line **90.00** (est) | from earlier research | - | - |

**Group C total: about $507** (mostly estimates; before shipping and tax).

### Optional orders (not in the totals)

| No. (old) | Part | Spec that matters for fit | Need / buy | Maker part no. and shop | Price (USD) | Listing | Check on arrival | Alternate |
|---|---|---|---|---|---|---|---|---|
| M-C02p | PEEK nozzle ring 2.0 mm, natural unfilled PEEK, from an outside machining shop (OPTIONAL: recommended, and REQUIRED before any gas test; brief 10.10 item 2) | Bore 137.80 +0.05/0; rib height 2.00 +/-0.05 on all 12 ribs in the inspection report | 0 / 2 | drawing of M-C02p (lid 4.6), Xometry (first); Protolabs, Hubs, Fictiv, RapidDirect [link](https://www.xometry.com/) | 130.00 per 1; line **260.00** (est $60-200 a ring, 1-2 weeks (R9, UNCONFIRMED)) | from earlier research (R9) | Bore and rib height (lid 11.1) | - |
| BP-21b | Momentive RTV106 red, 260 C (S1 bond for gas tests only) | - | 0 / 1 | RTV106, McMaster-Carr / Boeing Distribution [link](https://www.mcmaster.com/glue/manufacturer-model-number~rtv106) | 20.00 per 2.8 oz; line **20.00** (est) | from earlier research (R9) | - | - |

## 4. Cross-check against the assembly steps of both definitions

Every screw, nut, cable, gasket, adhesive and tool named in upper-lid 2.5 and 6.1 to 6.7 and lower-lid 11 (tools line, 11.1, 11.2), with the row that covers it.

**Screws and nuts**

| Joint (step) | Size | Count used | Row (bought) | OK |
|---|---|---|---|---|
| Lower drum to drum top (D4) | M3 x 12 button head, through steel sleeve OD 5 x 9 | 4 + 4 sleeves | BP-16 (40 M3 screws in all), BP-58a (8) | yes; sleeve listing not found |
| Fan board and hat (B8) | M3 x 5 button head + washer, threadlocker | 3 + 3 | BP-16, BP-18, BP-60 | yes |
| Head shell to collar (C1) | M3 x 8 socket cap + washer + silicone washer (2 x 0.5) + spacer OD 5 x 2.5 + shims | 4 each | BP-16, BP-18, BP-57, BP-58b, BP-58c | yes; spacer listing not found |
| Captive M3 nuts (B1) | M3 ISO 4032 | 8 | BP-18 (40) | yes |
| Top ring and head board (C4) | M2 x 8 countersunk into M2 nuts | 4 + 4 | BP-59a | yes |
| Motor to hat (A3) | M2 countersunk, length from G1 (3, 4 or 5) | 4 | BP-59a (x 4), BP-59b (x 3, x 5) | yes; x 3 / x 5 listing not found |
| Hub cup to bell face (A1) | M2 countersunk, length from G1 | 2 | BP-59a, BP-59b | yes |
| Clamp ring (A2) | M2 x 4 countersunk, threadlocker | 3 | BP-59a, BP-60 | yes |
| Shims under the motor (A5, B4) | M2 shim washers | as needed | BP-59c | listing not found |
| Rim (lower lid step 7) | M3 x 10 countersunk ISO 10642 | 12 | BP-17 (30) | yes |
| Nut lock (step 11) | M3 x 6 dog point ISO 4028, RTV108 dab | 1 | BP-66 (10) | yes |

**Cables and wires**

| Use (step) | Part | Used | Row | OK |
|---|---|---|---|---|
| Head board E1-J5 to fan board E2-J4 (B7, C3) | PicoBlade 6-way 100 mm | 1 | BP-54a (2) | yes |
| Drum cable M-E03 J1 to E2-J5 (B6, D4); bench Hall board for balancing (6.5) | PicoBlade 5-way 100 mm | 1 + 1 | BP-54b (3) | yes |
| Exhaust probe to E2-J6 (B3, B6) | PicoBlade 2-way **150 mm** (board change) | 1 | BP-54c (2) | yes |
| Intake probe to Hall board J2 (D3) | PicoBlade 2-way 50 mm | 1 | BP-54d (2) | yes; page not seen |
| Test probe / dummy-pack probe (6.6) | PicoBlade 2-way 300 mm | 0 | none | **socket E2-J7 deleted by the fan board: see open item 2** |
| Supply wires E2-J2 to E1-J3 (B9, C3) | 22 AWG silicone, red and black, 140 mm | 2 | BP-55 | yes |
| Tails for a thin-lead Jauch pack | 22 AWG 60 mm + splice | 2 + 2 | BP-55, BP-63 | **splice does not take 26/28 AWG: open item 3** |
| Bench supply into E1-J2 (6.3, 6.6, 6.7) | two thin wires | 2 | BP-55 offcuts | yes |
| Motor leads, thermostat leads (B7) | the parts' own leads | - | BP-50, BP-12 | yes |

**Gaskets, sheets, foam**

| Part (step) | Cut from | Row | OK |
|---|---|---|---|
| S1 pan ring 2.0 (step 2); 3.0 for a low dome | solid sheet 2.0; 3.0 | BP-07; BP-07b (only if 11.1 says so) | yes |
| S1x alternative pan ring (induction) | sponge 3.0-3.2, large | BP-65 | yes (305 mm wide: three arcs) |
| S2 seat gasket, G1 hub gasket (steps 4, 8) | 1.6 sheet | BP-08 | yes |
| S2b 0.8 ring on S2 (thin, narrow, low glass) | 0.8 sheet | BP-45b | yes |
| G2 nut gasket (step 9) | 0.8 tight tolerance | BP-45a | yes |
| G6, G7, G8 bands (steps 9, 12, 14) | 0.8 sheet | BP-45b | yes |
| S3 edge tube 890 mm (steps 3, 6) | tube 4 x 6 | BP-43 | yes |
| S7 hub spring ring 302 mm; nozzle-ring spring (full ring, brief 10.9) or six S4 pads; 10 mm joint sleeve (steps 3, 8, 12) | tube 2 x 3 | BP-44 | yes |
| S5 basket cord 456 mm (step 16) | cord 2.0 red | BP-46 | yes |
| Basket mesh, two layers (step 15) | 304 cloth 40 mesh | BP-28 | yes; template E fit unconfirmed |
| Fresh-air seal ring r 35.5-37.0 (D1) | sponge 2.4 / 3.2 / 4.0 chosen at assembly | BP-42b / BP-42 / BP-42c | yes; 2.4 and 4.0 listings not found |
| Pilaster pads, kidney and deck-hole plugs (B2, C2, D3) | sponge 3.2 | BP-42 | yes |
| Ring under the guard (D1); ring on the head floor (C2); silicone washers (C1) | solid 0.5 | BP-57 | listing not found |
| Aerogel disc dia 53 (C2) | aerogel 1.0 | BP-56 | yes |
| Thermal pad disc dia 30 (B5); 6 x 6 on RT2, TH1 (C4) | gap pad 0.5 (and 0.6) | BP-30, BP-30b | 0.6 listing not found |
| Filter pack (step 14) | glass-fibre media | BP-05 | samples |
| Carbon plug dia 66 x 19.5 (step 12) | honeycomb block | BP-06 + hole saw BP-23 | yes |
| Magnets (step 12; bench test E4) | N42SH 1/8 x 1/16 | BP-11 | yes (3 used + 1 bench) |

**Adhesives, greases, tapes**

| Named in | Row |
|---|---|
| RTV108 (S1, pads, G6, mesh, tube and cord joints, magnets, dog-point dab) | BP-21 (2 tubes) |
| DOWSIL 748 (hat flange, sleeve, M-E03 edge, lead slot, cable holes, sponge ring, pack potting, plug dabs) | BP-20 (2 tubes) |
| Threadlocker 150 C (A1, A2, A3, B8) | BP-60 |
| Thermal paste 200 C (A3, A4, dummy pack 6.6) | BP-61 |
| Silicone-free PTFE grease (step 8) | BP-67 |
| Aluminium foil tape (A4, C1, D5, balance weights P3) | BP-31 |
| Polyimide tape (B4, C2, probes, thermostat insulation) | BP-26 |
| Paint pen (step 11) | BP-68 |
| Isopropyl alcohol, lint-free wipes (step 2; never on the top ring) | BP-72 |

**Tools**

| Named in | Row |
|---|---|
| Hex keys 1.3, 1.5, 2.0, 2.5 | BP-22a, BP-22b |
| Calipers 0.01 with depth rod; steel rule | BP-69, BP-72 |
| Feeler gauges 0.05-1.0 | BP-64a |
| Pins 4.3 / 4.7 (seam); 1.4, 1.6, 1.8, 2.0, 2.2, 2.8 (lower lid) | BP-64b |
| Multimeter; bench supply with current limit; USB-C charger and data cable | BP-24, BP-39, BP-25 |
| Wire stripper, flush cutters, 2 mm screwdriver; JST pin tool; 3.3 ohm 5 W resistor | BP-22c, BP-64c |
| Tweezers, scissors, craft knife, cutting mat A2, fine flat file, 240-grit paper, tin snips, syringe, gloves, torch, incense | BP-72 |
| Milligram scale; luggage scale; kitchen scale | BP-62; BP-68; kitchen |
| Hot plate or oven with a probe thermometer; oven thermometer | kitchen + BP-70 |
| Stand bowl 20-26 cm with a towel; three tins; ring 85-115 mm (packing tape) | BP-71; kitchen |
| Polarising film | BP-68 |
| Lithium bag, metal tray, safety glasses | BP-27 |
| Hub spanner M-X06a, nut key M-X06b, templates M-X03 and M-X10, dome gauge M-X07, balance guard M-X08, dummy pack M-X09 | made at JLC (not bought) |

## 5. Open items (for the lead or the founder)

1. **Steel sleeves and floor spacers OD 5.0 (BP-58a, BP-58b): no stock listing found.** Stock M3 stainless spacers are OD 6 or OD 4.5. Ask a made-to-order quote (McMaster-Carr custom spacers, Lyn-Tron) for 18-8, OD 5.0 x ID 3.2 x 9.0 and x 2.5 mm, or the lead accepts OD 4.5 (0.4 mm per side loose in the 5.3 holes) or changes the hole.
2. **The test-probe and dummy-pack probe have no socket**: the fan board deleted E2-J7 (board_interfaces, fan board C17), but upper-lid 6.6 plugs the dummy-pack M-E04 into it. No 300 mm cable is on the list. The lead decides (solder a probe to TP18, or another socket).
3. **Splice for thin Jauch leads (BP-63):** WAGO 221-412 takes 24-12 AWG only. If the Jauch leads are 26 or 28 AWG there is no listed splice; measure the leads first (gate G2).
4. **PicoBlade wire is UL1061 (80 C class, recalled), below the 105 C asked.** As the definition says (G4): keep the slack out of the hat's ring space. The cable's pin order ("Reversed" on DigiKey) must be beeped before the boards are ordered.
5. **Foil tape:** 3M 4380 is rated 149 C, 1 K under the definition's 150 C. Lead to accept, or buy 3M 363 (not seen today).
6. **Thermostat 125 C and 135 C and the size of every KSD9700 listing:** no listing states the 20 x 7.4 x 3.6 can. Buy, measure, return what does not fit.
7. **Listings not found today (search phrases in the rows):** BP-12b, BP-12c, BP-30b, BP-42b, BP-42c, BP-54d (page), BP-57, BP-58a, BP-58b, BP-59b, BP-59c, BP-69, BP-70.
8. **The CAD's lower-lid part list counts 36 magnets** (`cad/p1/PARTS_LID.md`); the lid definition has three pockets of 1.7 mm, one magnet each. This list buys 10 (3 used). The CAD job should check its count.
9. **Lower-lid definition text not yet matching brief 10.9/10.10:** it still calls the PEEK ring the baseline and uses six S4 pads instead of one full tube ring. The parts bought cover both; the guide must follow the brief.
10. Prices: most are estimates; DigiKey's Jauch listing is a marketplace item (shipping fee not seen); the USE pack ships as hazardous material from Zoro.
