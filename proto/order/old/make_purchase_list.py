"""Builds purchase_list.csv and the tables of PURCHASE_LIST.md from one data list.
Run: python3 make_purchase_list.py  (writes purchase_list.csv and _tables.md next to this file).
Prices in USD. 'est' in price_basis means an estimate, not a seen price."""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
S = "seen today (28 Nov 2026)"
E = "from earlier research"
N = "NOT FOUND today"

# group, no, old_no, part, fit_spec, needed, buy, maker_pn, shop, link, unit_usd, pack, line_usd, basis, status, check, alternate, source
R = []
def row(*a):
    R.append(a)

# ---------------- Group A: buy now and measure (made parts wait for these) ----------------
row("A", "BP-50", "", "Fan motor, first choice: FlyFishRC Flash 2004 1800KV",
    "26.0 mm across, 16.5 mm long incl. 1.5 mm shaft stub; 4 x M2 base; 22 AWG leads 150 mm; N52SH stated",
    1, 3, "Flash 2004 1800KV", "Pyrodrone", "https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-1800kv",
    21.99, "1", 65.97, "seen (search snippet, page date not shown)", S,
    "The 16 measurements of R6 section 10 on all three (gate G1); photos beside a ruler",
    "WREKD $20.49 (earlier research); RaceDayQuads $16.89 pre-order; Amazon.com: none found", "arch 2.4; R6 4.1; brief 10.7 item 2")
row("A", "BP-51", "", "Fan motor, second source: FlyFishRC Flash 1804 2450KV",
    "23.8 mm across, 16.5 mm long; same hat and hub cup", 0, 2, "Flash 1804 2450KV", "RaceDayQuads",
    "https://www.racedayquads.com/products/flyfishrc-flash-1804-2450kv-micro-motor", 15.89, "1", 31.78,
    "seen (search snippet)", S, "R6 section 10 measurements (gate G1)",
    "Amazon.com B0DR8PRZ44 (bundle listing, single-motor option; earlier research); Pyrodrone $20.99", "arch 2.4; R6 4.2")
row("A", "BP-52", "", "Battery pack for heat tests: Jauch LP103450JH+PCM+PTC+2 WIRES 70MM",
    "1,920 mAh, discharge to 60 C; listed 54.0 x 34.5 x 10.5 mm; USED ONLY IF 10.34 mm THICK OR LESS (brief 10.10 item 6); 2 bare wires 70 mm",
    1, 2, "LP103450JH+PCM+PTC+2 WIRES 70MM (DigiKey 3027-LP103450JH+PCM+PTC+2WIRES70MM-ND)", "DigiKey (marketplace, shipped by Jauch, about 14 days)",
    "https://www.digikey.com/en/products/detail/jauch-quartz/LP103450JH-PCM-PTC-2-WIRES-70MM/13540136", 17.00, "1", 34.00,
    "seen EUR 14.57 on digikey.es; USD est; marketplace shipping fee not seen", S,
    "Meter: which wire is plus, 3.6-3.9 V; thickness 10.34 or less (else not used); wire gauge (24-18 AWG into E1-J2, 26/28 needs the splice BP-63); data-sheet limits (gate G2)",
    "Farnell/element14 (Jauch sheet seen there in R7)", "arch 2.4; R7 8.3; brief 10.10 item 6")
row("A", "BP-53", "", "Battery pack for runtime (induction only): US Electronics USE-104060-3K-PCBJST",
    "3,000 mAh (2,950 min), discharge to 55 C; 62.0 x 40.5 x 10.0 mm max; JST PH 2-pin plug, 26 AWG 153 mm", 1, 1,
    "USE-104060-3K-PCBJST (Zoro G322842637)", "Zoro", "https://www.zoro.com/us-electronics-3000-mah-li-po-battery-use-104060-3k-pcbjst/i/G322842637/",
    26.85, "1", 26.85, "seen (search snippet); hazmat shipping may add", S,
    "Meter on the plug: which contact is plus (no standard); L x W x T; read max continuous discharge on the data sheet (gate G2)",
    "NOT DigiKey ($350 flat marketplace shipping, R7)", "arch 2.4; R7 3")
row("A", "BP-12", "", "Fire thermostat KSD9700, normally closed, automatic reset, METAL CAN, 130 C",
    "Can 20 x 7.4 x 3.6 mm (return if over 20.5 x 7.6 x 3.8: the hat's seat is 21 x 8 x 0.6); leads 24-18 AWG", 1, 5,
    "KSD9700 130 C NC metal (MECCANIXITY 5 pcs, ASIN B0FF9MWQ49)", "Amazon",
    "https://www.amazon.com/MECCANIXITY-Thermostat-Temperature-Controller-Electrical/dp/B0FF9MWQ49", 10.00, "5", 10.00,
    "est (price not shown in search)", S + " (size not stated on the listing)",
    "Body size with calipers; hot-plate test beside a probe thermometer: opens 125-135 C, closes again above 80 C; meter case to each lead (if joined: polyimide tape under it)",
    "uxcell 130 C metal, 2 pcs, ASIN B07PFVFZRF (seen today); Fruugo $15.95 (seen)", "arch 2.4 BP-12, 6.2; R8 F1")
row("A", "BP-12b", "", "Fire thermostat KSD9700 NC metal can, 125 C (spare temperature)", "as BP-12", 0, 2,
    "KSD9700 125 C NC metal", "Amazon", "", 8.00, "2", 8.00, "est", N + ": search Amazon 'KSD9700 125C normally closed metal'",
    "as BP-12", "uxcell KSD9700 range (45-130 C kit B09921DRKM seen; 125 C single not confirmed)", "arch 2.4")
row("A", "BP-12c", "", "Fire thermostat KSD9700 NC metal can, 135 C (spare temperature)", "as BP-12", 0, 2,
    "KSD9700 135 C NC metal", "Amazon / ampul.eu", "https://ampul.eu/en/thermostats/6441-thermostat-ksd9700-250v-30a-nc", 8.00, "2", 8.00, "est",
    N + " on Amazon: search 'KSD9700 135C normally closed metal'; ampul.eu lists 135 C but its body is 20 x 10 x 4 (too big: check)",
    "as BP-12", "-", "arch 2.4")
row("A", "BP-54a", "", "Ready-made cable, Molex PicoBlade, 6 circuits, 100 mm, both ends plugged (head board E1-J5 to fan board E2-J4)",
    "1.25 mm pitch; 28 AWG UL1061 wire; DigiKey calls it 'Reversed' (see check)", 1, 2, "Molex 0151340601 (15134-0601)", "DigiKey",
    "https://www.digikey.com/en/products/detail/molex/0151340601/6198155", 6.41, "1", 12.82, "seen (10-pc price on a cached page)", S,
    "Beep every wire end to end and write which pin meets which (gate G4: the boards' pin order is set from this BEFORE the board order); read the wire's printed temperature",
    "RS 125-0740 (same part)", "arch 2.4 BP-54; board_interfaces B-0 resolved")
row("A", "BP-54b", "", "Ready-made cable, PicoBlade, 5 circuits, 100 mm (drum cable, Hall board M-E03 to fan board E2-J5; one more on the bench for balancing, 6.5)",
    "as BP-54a", 2, 3, "Molex 0151340501 (15134-0501)", "DigiKey", "https://www.digikey.com/en/products/detail/molex/0151340501/6198151",
    4.43, "1", 13.29, "seen", S, "as BP-54a (gate G4; the Hall board assumes pin 1 to pin 1)", "Mouser (not checked)", "arch 2.4, 6.5")
row("A", "BP-54c", "", "Ready-made cable, PicoBlade, 2 circuits, 150 mm (exhaust probe M-E04 to E2-J6; was 100 mm, changed by the fan board)",
    "as BP-54a; route about 99 mm", 1, 2, "Molex 0151340202 (15134-0202), DigiKey WM15250-ND", "DigiKey",
    "https://www.digikey.com/en/products/detail/molex/0151340202/6198140", 2.47, "1", 4.94, "seen", S, "as BP-54a", "-",
    "board_interfaces fan board 'What the CAD should model'")
row("A", "BP-54d", "", "Ready-made cable, PicoBlade, 2 circuits, 50 mm (intake probe M-E04 to Hall board J2)", "as BP-54a", 1, 2,
    "Molex 0151340200 (15134-0200)", "DigiKey", "https://www.digikey.com/en/products/detail/molex/0151340200/", 2.35, "1", 4.70,
    "est (50 mm exists per DigiKey; this number follows the series pattern, not seen)", N + " as a page: search DigiKey 'PicoBlade 2 circuit 50mm 15134'",
    "as BP-54a", "-", "arch 2.4")

# ---------------- Group B: with the JLC orders ----------------
row("B", "BP-55", "", "Silicone-insulated stranded wire 22 AWG, red and black", "OD about 1.7 mm; 200 C; two 140 mm supply wires, two 60 mm tails",
    0.6, 1, "BNTECHGO 22 AWG silicone, 10 ft red + 10 ft black (ASIN B01MFEV8SG)", "Amazon", "https://www.amazon.com/BNTECHGO-Silicone-Flexible-Strands-Stranded/dp/B01MFEV8SG",
    9.00, "2 x 3 m", 9.00, "est", S, "OD 1.6-1.8 mm; strips cleanly 8 mm", "EvZ 22 AWG pair B07D3MVRMR (seen)", "arch 2.4")
row("B", "BP-30", "", "Thermal gap pad, electrically insulating, 0.5 mm, rated 150 C or more", "Disc dia 30 on the hat boss; 6 x 6 pieces on RT2 and TH1",
    1, 1, "AIYUNNI thermal pad 100 x 100 x 0.5 mm, 6 W/mK, -40 to 200 C (ASIN B08JQN7PBD)", "Amazon", "https://www.amazon.com/AIYUNNI-Thermal-pad/dp/B08JQN7PBD",
    9.00, "1 sheet", 9.00, "est", S, "Thickness 0.45-0.55 uncompressed; listing says insulating", "OwlTree 4-pack 0.5/1/1.5/2 mm B096ZNHY8F (seen)", "arch 2.4, 3.4")
row("B", "BP-30b", "", "Thermal gap pad 0.6 mm (the definition's second thickness)", "as BP-30", 0, 1, "-", "Amazon", "", 9.00, "1 sheet", 9.00, "est",
    N + ": search Amazon 'thermal pad 0.6mm 100x100 insulating 200C'", "as BP-30", "-", "arch 2.4")
row("B", "BP-56", "", "Aerogel insulation sheet 1.0 mm", "Disc dia 53 in the head floor recess; about 0.02 W/mK; rated 200 C or more",
    1, 1, "1.0 mm aerogel sheet 30 x 30 cm, 450 C stated, adhesive backed (ASIN B0FR78Q8NZ)", "Amazon",
    "https://www.amazon.com/Insulation-Temperature-Resistant-Waterproof-Mechanical/dp/B0FR78Q8NZ", 15.00, "1", 15.00, "est", S,
    "Thickness 0.9-1.1; the adhesive backing's own rating is not stated: peel it or face it down onto the floor (lead to accept)",
    "1.0 mm sheet without adhesive B0FLY4HTV6 (seen); NOT roVa Flex MAX (120 C only); second choice per definition: 1.0 mm closed-cell silicone foam",
    "arch 2.4")
row("B", "BP-57", "", "Solid silicone rubber sheet 0.5 mm, 60A", "Ring on the head floor, ring under the guard, washers under the floor screws (two layers)",
    1, 1, "-", "McMaster-Carr / Amazon", "", 12.00, "150 x 150 or larger", 12.00, "est",
    N + ": search McMaster 'silicone rubber sheet 0.5 mm' or 1/64 in (0.4 mm); 1/32 in (0.8, BP-45) is too thick", "Thickness 0.4-0.6", "-", "arch 2.4")
row("B", "BP-42", "", "Closed-cell silicone sponge sheet 3.2 mm (1/8 in)", "Pilaster pads (4); kidney and deck-hole plugs; fresh-air seal ring r 35.5-37.0 if the measured gap is 1.92-2.56",
    1, 1, "MRP silicone sponge rubber 1/8 x 12 x 12 in, closed cell, -100 to 500 F (ASIN B074YZNC3H)", "Amazon",
    "https://www.amazon.com/SILICONE-SPONGE-RUBBER-12/dp/B074YZNC3H", 15.00, "1", 15.00, "est", S, "Thickness 3.0-3.4 unsqueezed", "McMaster closed-cell silicone foam", "arch 2.4, 6.4 D1")
row("B", "BP-42b", "", "Closed-cell silicone sponge sheet 2.4 mm (3/32 in)", "Seal ring if the gap is 1.44-1.92", 0, 1, "-", "Amazon / McMaster", "", 15.00, "1", 15.00, "est",
    N + ": search 'silicone sponge closed cell 3/32 inch sheet'", "Thickness 2.2-2.6", "-", "arch 2.4, 6.4 D1")
row("B", "BP-42c", "", "Closed-cell silicone sponge sheet 4.0 mm", "Seal ring if the gap is 2.56-3.2", 0, 1, "-", "Amazon / McMaster", "", 15.00, "1", 15.00, "est",
    N + " at 4.0; nearest seen: USA Sealing 3/16 in (4.8) ZUSASSR-27 (adhesive backed, B07Y51KV8C): lead to accept 4.8 or search '4mm silicone sponge sheet'",
    "Thickness", "-", "arch 2.4, 6.4 D1")
row("B", "BP-65", "BP-42 (lower lid)", "Closed-cell silicone sponge sheet 3.0-3.2 mm, large: alternative pan ring S1x (induction only)",
    "Ring dia 249 / 326: needs 350 mm square for one piece; a 305 mm wide sheet needs three butted arcs", 0, 1,
    "MRP silicone sponge 1/8 x 12 x 36 in (ASIN B074Z2XQD1)", "Amazon", "https://www.amazon.com/SILICONE-SPONGE-RUBBER-12-36/dp/B074Z2XQD1",
    35.00, "1", 35.00, "est", S + " (305 mm wide: arcs only)", "Thickness; used only if the measured rim leak spoils the air-wash (brief 10.9)",
    "McMaster silicone foam (earlier research, 350 mm not confirmed)", "lid 2.2 S1x, 2.3; brief 10.9")
row("B", "BP-31", "", "Aluminium foil tape 50 mm, adhesive rated 150 C or more", "Whole underside of the head floor; cable groove; holds the thermostat; balance weights",
    1, 1, "3M 4380, 2 in x 55 yd, acrylic, -30 to 300 F (149 C) (ASIN B007ZTAQBC)", "Amazon", "https://www.amazon.com/3M-Aluminum-Adhesive-Performance-Temperature/dp/B007ZTAQBC",
    25.00, "1 roll", 25.00, "est", S + " (rated 149 C: 1 K under the definition's 150 C)", "Bright face; adhesive rating on the box",
    "3M 363 glass-cloth/aluminium, silicone adhesive (recalled to about 316 C; not seen today)", "arch 2.4")
row("B", "BP-26", "", "Polyimide (Kapton) tape", "Spreader plate; holding probes; under a thermostat whose case is joined to a lead", 1, 1, "-", "Amazon", "",
    10.00, "1 roll", 10.00, "est", E + " (R2: any); not searched today: search Amazon 'polyimide tape 10 mm 260C'", "-", "-", "arch 2.4")
row("B", "BP-58a", "", "Round spacer for M3, unthreaded, stainless, OD 5 x 9.0 mm (drum column sleeves)",
    "OD 5.0 into the stubs' 5.3 holes (the sleeves locate the drum halves and carry the clamp, brief 10.10 item 7); bore 3.2", 4, 8, "-",
    "McMaster-Carr (made to order) / Lyn-Tron / RAF", "https://www.mcmaster.com/products/spacers/", 2.50, "1", 20.00, "est",
    N + " at OD 5: stock M3 stainless spacers are OD 6 (RAF M053x) or OD 4.5 (RAF M050x). Ask McMaster's made-to-order spacers or Lyn-Tron for OD 5.0 x 9.0 x ID 3.2, 18-8",
    "OD 4.95-5.05, length 8.95-9.05", "Lead decision: OD 4.5 stock spacer (0.4 per side loose in 5.3) or a printed-hole change", "arch 2.4, 2.5")
row("B", "BP-58b", "", "Round spacer for M3, unthreaded, stainless, OD 5 x 2.5 mm (head floor)", "Under each floor boss with shims", 4, 8, "-",
    "McMaster-Carr / Lyn-Tron / RAF", "https://www.mcmaster.com/products/spacers/", 1.50, "1", 12.00, "est", N + ": as BP-58a, OD 5.0 x 2.5 x ID 3.2",
    "Length 2.45-2.55", "OD 4.5 stock (RAF M050x series) if the lead accepts", "arch 2.4, 6.4 C1")
row("B", "BP-58c", "", "M3 stainless shim washers DIN 988, 3 x 6 mm, 0.1 / 0.2 / 0.3 mm", "Stack under the head-floor spacers to the measured boss heights",
    1, 1, "A2 DIN 988 shim set M3 x 6 x 0.1/0.2/0.3/0.5 (eBay item 296613287777)", "eBay (specialist sellers)", "https://www.ebay.de/itm/296613287777",
    12.00, "100 each", 12.00, "est", S, "Thickness of each kind with calipers", "Accu HSHN-3-6-(t)-A2 (0.4 and 1.0 seen; 0.1-0.3 not confirmed)", "arch 2.4")
row("B", "BP-59a", "", "M2 A2 countersunk hex-socket screws x 4 and x 8, with M2 hex nuts", "Head 3.8-4.0 dia x 1.2 (check: sold to 'DIN 7991' though it starts at M3); 1.3 mm key",
    7, 1, "Elantek 360 pcs M2 304 countersunk kit, M2 x 4 to x 20, 20 each + 180 nuts (ASIN B0BC94ZQVR)", "Amazon",
    "https://www.amazon.com/Elantek-Metric-304-Stainless-Socket-Assortment/dp/B0BC94ZQVR", 15.00, "kit", 15.00, "est", S,
    "Head dia and height with calipers; key size 1.3", "Hilitchi 210 pcs B06Y3P4YGN (x 6 to x 16 only: no x 4)", "arch 2.4 BP-59, 2.5")
row("B", "BP-59b", "", "M2 A2 countersunk hex-socket screws x 3 and x 5 (motor base and bell face: length chosen at gate G1)", "as BP-59a",
    6, 40, "-", "Accu / Aspen / Amazon", "https://accu-components.com/us/", 0.30, "20 each", 12.00, "est",
    N + ": search accu-components.com 'M2 x 3mm countersunk socket A2' and 'M2 x 5mm'", "as BP-59a", "-", "arch 2.4, 2.5")
row("B", "BP-59c", "", "M2 shim washers 0.1 / 0.2 / 0.3 mm", "Under the motor if the back-plate gap is short (A5, B4)", 1, 1, "-", "eBay / Accu", "", 8.00, "set", 8.00, "est",
    N + ": search 'DIN 988 shim washer M2 2x4.5 stainless'", "Thickness", "-", "arch 2.4")
row("B", "BP-16", "", "M3 A2 button head ISO 7380: M3 x 5 (3) and M3 x 12 (4); M3 socket cap ISO 4762 M3 x 8 (4)", "2.0 mm key (button), 2.5 mm key (cap)",
    11, 40, "any A2 ISO 7380 / ISO 4762 kit", "Amazon", "", 0.25, "bags of 10-50", 15.00, "est",
    E + " (R2: any A2); not searched today: search Amazon 'M3 button head 304 stainless assortment ISO 7380'", "Head sizes; A2 marking", "McMaster-Carr", "arch 2.5")
row("B", "BP-18", "", "M3 A2 hex nuts ISO 4032 (5.5 AF) and washers ISO 7089 (3.2 x 7 x 0.5)", "Nuts into class-N pockets 5.8 AF", 15, 40, "any A2", "Amazon", "",
    0.10, "bags", 8.00, "est", E + " (R2); not searched today", "5.5 AF, 2.4 thick", "McMaster-Carr", "arch 2.5 (8 nuts, 7 washers)")
row("B", "BP-17", "", "M3 x 10 countersunk hex socket ISO 10642, A2 (rim: seat ring to top ring)", "Head dk 5.54-5.81 actual; 2.0 mm key; sits 0.1 proud to 0.5 under in the 6.5 countersinks",
    12, 30, "RS PRO 232-8366", "RS (or any A2 ISO 10642)", "https://uk.rs-online.com/web/p/socket-screws/2328366", 0.25, "50", 12.00, "est", E + " (R9)",
    "Head dia; runs through every seat-ring boss by hand", "Amazon M3 countersunk 304 kits (seen today in the M2 search: B0F9VSYWXY covers M2-M5)", "lid 2.3, 11.2 step 7")
row("B", "BP-66", "BP-50 (lower lid)", "Set screw M3 x 6, dog point, ISO 4028 / DIN 915, A2 (the nut's lock)", "Dog dia 1.75-2.0, length 1.5-1.75 (must be over 1.2, the notch depth); 1.5 mm key",
    1, 10, "Accu SSD-M3-6-A2", "Accu", "https://accu-components.com/us/dog-point-set-screws/5161-SSD-M3-6-A2", 0.40, "1", 4.00, "est (price not seen)", S,
    "Dog length over 1.2 with calipers", "-", "lid 2.3, 11.2 step 11; brief 10.9")
row("B", "BP-11", "", "Disc magnets N42SH 1/8 x 1/16 in (3.18 x 1.59 mm), nickel, 150 C", "Pockets dia 3.25 x 1.7 deep in the cap (3); one spare for the bench interlock test E4",
    4, 10, "K&J Magnetics D21SH", "K&J Magnetics", "https://www.kjmagnetics.com/d21sh-neodymium-high-temp-disc-magnet", 0.50, "10", 5.00, "est (R9 saw 1.68, unit or pack unclear)",
    E + " (R9)", "Dia 3.15-3.22, thickness 1.55-1.62; all the same face up", "First4Magnets SmCo F332SC (300 C; thickness to check)", "lid 2.3, 4.5")
row("B", "BP-63", "", "Lever splice, 2 conductors (WAGO 221-412)", "Fall-back joining thin Jauch leads to 22 AWG tails", 0, 2, "WAGO 221-412", "Amazon / RS / Farnell",
    "https://uk.rs-online.com/web/p/splice-connectors/8837544", 1.00, "1", 2.00, "est", S + ": its range is 24-12 AWG (0.2-4 mm2): it does NOT take 26 or 28 AWG",
    "Wire gauge of the Jauch leads first", "No splice found that states 26/28 AWG stranded: open item", "arch 2.4 [FIT-27]")
row("B", "BP-60", "", "Medium threadlocker, rated 150 C or more (Loctite 243 class)", "Bell-face, motor-base, clamp-ring and hat-post screws", 1, 1, "Loctite 243, 6 ml", "Amazon", "",
    9.00, "1", 9.00, "est", E + "; not searched today: search Amazon 'Loctite 243 6ml' (Henkel states about 180 C, recalled)", "-", "-", "arch 2.4")
row("B", "BP-61", "", "Silicone thermal paste rated 200 C, non-conductive", "Motor base to hat; thermostat to its seat; probe in the dummy pack", 1, 1,
    "GENNEL G104 silicone heat sink compound, -50 to 300 C stated (ASIN B01M0TE8WJ)", "Amazon", "https://www.amazon.com/GENNEL-100gram-Silicone-Compound-Heatsink/dp/B01M0TE8WJ",
    10.00, "100 g", 10.00, "est", S, "-", "Thermal Grizzly Aeronaut (-150 to 200 C, seen)", "arch 2.4")
row("B", "BP-20", "", "DOWSIL 748 neutral-cure silicone sealant", "Hat flange; inlet sleeve; M-E03 edge; lead slot; skin and neck cable holes; filter-pack potting; plug dabs",
    1, 2, "DOWSIL 748, 90 ml tube (Applied 101915578)", "Applied Industrial", "https://www.applied.com/c-brands/c-dow/c-dowsil-lentus/748-90ml-tube/DOWSIL-748-Non-Corrosive-Sealant/p/101915578",
    22.00, "90 ml", 44.00, "est", E + " (R5)", "Within its date", "Motion SKU 00786532; McMaster-Carr", "arch 2.4; lid 2.3")
row("B", "BP-21", "", "Momentive RTV108 translucent (food-side bonds: S1, pads, band G6, mesh, tube and cord joints, magnets)", "72 h cure before heat; acetoxy: keep off filter media and boards",
    1, 2, "Momentive RTV108 3TG, 2.8 oz (Zoro G7189940)", "Zoro", "https://www.zoro.com/momentive-sealant-silicone-28-oz-clear-28-oz-translucent-temp-range-75-to-400-degrees-f-rtv108-3tg/i/G7189940/",
    15.19, "2.8 oz", 30.38, "seen", S, "Within its date", "TestEquity $9.53 (seen); McMaster-Carr", "lid 2.3, 11")
row("B", "BP-67", "BP-51 (lower lid)", "Thread grease, silicone-free, food grade, PTFE: Super Lube 21030", "M87.6 hub thread (a film)", 1, 1, "Super Lube 21030, 3 oz (Zoro G5124366)", "Zoro",
    "https://www.zoro.com/super-lube-3-oz-multipurpose-grease-tube-translucent-white-21030/i/G5124366", 10.99, "3 oz", 10.99, "seen", S,
    "Label says 21030 (not 92003/93003: those are silicone grease)", "Walmart $8.39 (seen); Amazon (May 2024 deal only)", "lid 2.3; brief 10.9")
row("B", "BP-05", "", "Pleat media, glass fibre F7-F8, uncharged, 46 Pa or less, both hobs", "0.45-0.55 mm thick; 138 mm disc, 46 pleats at 3.0, 10 deep; 130 C or more", 1, 1,
    "RT Air Filtech RT-HGF07 / RT-HGF08 glass-fibre paper (sample request)", "Made-in-China (maker sample)", "https://rtfiltech.en.made-in-china.com/product/ysLEGXpdSCkj/China-Rt-Hot-Sales-Glass-Fiber-Filter-Paper.html",
    80.00, "1-2 m2 per grade", 80.00, "est (sample plus courier)", E + " (R5); REQUEST SAMPLES NOW (long lead)", "Thickness; resistance per R5 6.2",
    "Ahlstrom glass F8 (filtration@ahlstrom.com, R5)", "lid 2.3; R5; brief 10.8")
row("B", "BP-06", "", "Honeycomb activated-carbon block 100 x 100 x 20 mm", "Cored to dia 66 (70 mm hole saw) and trimmed to 19.5", 1, 4, "Honeycomb activated carbon block (KLC International)", "KLC International (B2B)",
    "https://www.klcintl.com/air-purification-materials-honeycomb-activated-carbon-particles", 10.00, "1", 40.00, "est (MOQ not seen)", E + " (R2, R5)",
    "Mineral- or carbon-bonded (survives 125 C, R5)", N + " retail today: search Amazon 'honeycomb activated carbon filter 100x100x20'", "lid 2.3")
row("B", "BP-07", "", "Solid silicone sheet 2.0 mm, 350 mm square or larger (pan ring S1)", "Ring dia 249 / 326; 230 C; food grade", 1, 1,
    "RS PRO white silicone sheet 1 m x 1.2 m x 2 mm, RS 205-543", "RS", "https://nz.rs-online.com/web/p/rubber-sheets/0205543", 90.00, "1 sheet", 90.00, "est",
    E + " (R9)", "Thickness 1.7-2.3", "Zoro 1/16 in x 36 x 24 BULK-RS-S60CLRFDA-58 if 1.6 mm is accepted", "lid 2.2 S1, 2.3")
row("B", "BP-07b", "", "Solid silicone sheet 3.0 mm (S1 for a low dome: buy only if the dome's arrival check says so)", "as BP-07", 0, 0,
    "RS PRO 205-545 (3 mm)", "RS", "", 110.00, "1 sheet", 0.00, "est; conditional, not in the total", E + " (R2)", "as BP-07", "-", "lid 11.1")
row("B", "BP-08", "", "Silicone sheet 1/16 in (1.6 mm), 305 x 305, 60A (S2 seat gasket, G1 hub gasket)", "Tolerance +/-0.28; S2 1.4-1.9 accepted", 1, 2,
    "Zoro BULK-RS-S60CLRFDA-9 (G7806539)", "Zoro", "https://www.zoro.com/zoro-select-semi-clear-fda-silicone-rubber-sheet-60a-116-t-x-12-w-x-12-l-bulk-rs-s60clrfda-9/i/G7806539/",
    11.65, "1", 23.30, "earlier price (P04)", E + " (R9)", "Thickness at 6 places", "Motion 11462820", "lid 2.2, 2.3")
row("B", "BP-45a", "", "Silicone sheet 1/32 in (0.8 mm), tight tolerance, for the nut gasket G2", "G2 must measure 0.70-0.90", 1, 1, "McMaster-Carr 86465K21 (+/-0.18)", "McMaster-Carr",
    "https://www.mcmaster.com/product/86465K21/", 15.00, "12 x 12 in", 15.00, "est", E + " (R9)", "0.70-0.90", "Zoro BULK-RS-S60CLRFDA-8", "lid 2.2, 2.3")
row("B", "BP-45b", "", "Silicone sheet 1/32 in (0.8 mm), red 260 C, for bands G6, G7, G8 and the 0.8 shim ring", "-", 1, 1, "Zoro BULK-RS-S60-50 (G9724723)", "Zoro",
    "https://www.zoro.com/zoro-select-rubber-silicone-132thick-12x12-60a-bulk-rs-s60-50/i/G9724723/", 11.25, "12 x 12 in", 11.25, "earlier price", E + " (R9)", "Thickness", "-", "lid 2.2")
row("B", "BP-43", "", "Silicone tube 4 mm bore x 6 mm, 70A, 216 C, FDA (edge tube S3, 890 mm)", "OD 6.0 +/-0.3", 1, 1, "Zoro Select ZUSA-HT-3667, 10 ft (G600436688)", "Zoro",
    "https://www.zoro.com/zoro-select-fda-and-3a-silicone-tubing-clear-zusa-ht-3667/i/G600436688", 16.65, "3.05 m", 16.65, "earlier price", E + " (R9)", "OD 5.7-6.3; post-cure 4 h at 200 C if it smells",
    "Polymax 4 x 6 black (UK)", "lid 2.2 S3")
row("B", "BP-44", "", "Silicone tube 2 mm bore x 3 mm (spring ring S7 302 mm; nozzle-ring spring; joint sleeve 10 mm)", "OD 3.0 +/-0.15; about 1.5 m needed", 1, 1,
    "uxcell silicone tube 2 x 3 mm, 16.4 ft", "Walmart / Amazon (uxcell)", "https://www.desertcart.lk/products/280960591-uxcell-silicone-tube-2mm-id-x-3mm-od-16-4", 6.99, "5 m", 6.99,
    "earlier price (Walmart)", E + " (R9); no food statement", "OD 2.85-3.15", "Zoro ZUSA-HT-3656 2 x 4 mm (needs a design change)", "lid 2.2 S4, S7; brief 10.9")
row("B", "BP-46", "", "Silicone O-ring cord 2.0 mm, RED 232 C grade (basket cord S5, 456 mm)", "2.0 +/-0.1; NOT the blue 177 C grade", 1, 1, "Zoro Select ZUSA-RC-330, 100 ft (G502584425)", "Zoro",
    "https://www.zoro.com/zoro-select-silicone-round-cord-2mm-d-100-l-70a-red-zusa-rc-330/i/G502584425/", 25.00, "30 m", 25.00, "est", E + " (R9)", "Dia 1.9-2.1; colour red",
    "USA Industrials ZUSA-RC-1457 25 ft $21.25 (temperature not shown)", "lid 2.2 S5")
row("B", "BP-28", "", "304 stainless wire cloth 40 x 40 mesh, wire 0.010 in (two layers for the basket)", "Template E must fit a 305 mm sheet (UNCONFIRMED)", 2, 2,
    "McMaster-Carr 304 wire cloth 40 x 40, 12 x 12 in", "McMaster-Carr", "https://www.mcmaster.com/products/wire-cloth/", 20.00, "12 x 12 in", 40.00, "est", E + " (R9, page not opened)",
    "Lay template E on it before cutting", "Wovenwire 40X40-0-0095-T-304-PW", "lid 2.3, 11.2 step 15")

# ---------------- Group C: tools and consumables ----------------
row("C", "BP-39", "", "Small bench power supply 0-30 V, 0-5 A, current limit, 1 mA display", "Feeds the pack terminal E1-J2 for every test without a cell (brief 10.10 item 4): 3.8 V, limit 0.3 A then 2.5 A",
    1, 1, "ENGINDOT 30 V 5 A, 4-digit (10 mV, 1 mA) (ASIN B09KMS74PT)", "Amazon", "https://www.amazon.com/Variable-ENGINDOT-Adjustable-Adjustment-Alligator/dp/B09KMS74PT",
    55.00, "1", 55.00, "est", S, "Set 3.80 V open circuit with the meter; current limit works into a 3.3 ohm resistor", "NICE-POWER 30 V 5 A B0C69NHPKD (seen)", "arch 2.4, 6.3, 6.6, 6.7; brief 10.10 item 4")
row("C", "BP-24", "", "Multimeter with continuity beeper", "Cables, pack polarity, first power-on", 1, 1, "any autoranging DMM", "Amazon", "", 30.00, "1", 30.00, "est", E + " (R2)", "-", "-", "arch 6.1")
row("C", "BP-25", "", "USB-C charger 5 V 3 A and a USB-C data cable 2 m", "Flashing, logs, charging", 1, 1, "any", "Amazon", "", 25.00, "1 each", 25.00, "est", E + " (R2)", "Cable carries data", "-", "arch 6.1")
row("C", "BP-22a", "", "Hex key 1.3 mm, ball end (all M2 screws)", "-", 1, 2, "Wiha 01391 (RS 280-5745)", "RS / Amazon", "https://uk.rs-online.com/web/p/hex-keys/2805745", 5.00, "1", 10.00, "est", S,
    "Fits an M2 countersunk head without play", "Wiha 26413 1.3 mm ball-end screwdriver", "arch 2.4 BP-22, 6.1")
row("C", "BP-22b", "", "Hex keys 1.5, 2.0 and 2.5 mm, ball end", "1.5: dog-point screw; 2.0: M3 button and countersunk; 2.5: M3 socket cap", 1, 1, "any metric ball-end set", "Amazon", "",
    15.00, "set", 15.00, "est", E + "; search Amazon 'metric ball end hex key set 1.5 2 2.5'", "-", "-", "arch 6.1; lid 11")
row("C", "BP-22c", "", "Wire stripper 24-18 AWG, flush cutters, small flat screwdriver 2 mm (WAGO push buttons)", "-", 1, 1, "any", "Amazon", "", 30.00, "3 tools", 30.00, "est", E, "-", "-", "arch 6.1")
row("C", "BP-64a", "", "Feeler gauge set 0.05-1.0 mm (with a 0.05 blade)", "-", 1, 1, "Draper 51720 (32 blades, 0.03-1.0)", "Draper / Amazon", "https://drapertools.com/product/51720/32-blade-combination-feeler-gauge-set",
    12.00, "1", 12.00, "est", E + " (R9)", "0.05 blade present", "Vogel 411011", "arch 6.1; lid 11")
row("C", "BP-64b", "", "Gauge pins: drill bits as pins 1.4, 1.6, 1.8, 2.0, 2.2, 2.8, 4.3, 4.7 mm", "Seam (4.3 go / 4.7 no-go); nozzle (1.8 go / 2.2 no-go); basket slots (1.4 / 1.6); ring float (2.8)",
    1, 1, "HSS metric drill set 1.0-6.0 by 0.1 (shank used)", "Amazon", "", 25.00, "set", 25.00, "est",
    E + "; search Amazon 'HSS drill bit set 1-6mm 0.1mm increments'", "Measure each shank with calipers; write the size on it",
    "Vermont Gage ZZ minus set 1.31-4.99 mm 102400200 (Zoro G0017357; price not seen, est $250-350)", "arch 6.1; lid 11")
row("C", "BP-64c", "", "JST pin tool and a 3.3 ohm 5 W resistor", "Re-pinning a PH plug; pack load test", 1, 1, "any", "Amazon", "", 10.00, "2", 10.00, "est", E + " (R7)", "-", "-", "arch 2.4 BP-64")
row("C", "BP-62", "", "Milligram scale 0.001 g", "Balance weights (about 30 mg)", 1, 1, "any 0.001 g pocket scale", "Amazon", "", 20.00, "1", 20.00, "est (definition)", E, "Check with its calibration weight", "-", "arch 2.4")
row("C", "BP-69", "", "Digital calipers 150 mm, 0.01 mm, with depth rod", "Every arrival check", 1, 1, "any (e.g. Mitutoyo 500-196-30, recalled)", "Amazon", "", 30.00, "1", 30.00, "est",
    N + " today (not searched): search Amazon 'digital caliper 150mm stainless depth rod'", "Zero; check on a drill shank", "-", "arch 6.1; lid 11")
row("C", "BP-70", "", "Probe thermometer to 300 C (thermostat test on the hot plate; the founder's test 2-3 cm above the knob of a plain lid) and an oven thermometer to 150 C or more (R5 soak test)",
    "-", 2, 2, "any digital probe thermometer; any oven thermometer", "Amazon", "", 15.00, "1 each", 25.00, "est",
    N + " today (not searched): search Amazon 'digital probe thermometer 300C' and 'oven thermometer'", "Reads 100 C in boiling water (+/-2)", "-", "arch 6.1, 6.7; R5")
row("C", "BP-68", "BP-52 (lower lid)", "Lower-lid checks: polarising film (two pieces), paint pen, luggage scale", "Temper check of each dome; paint mark across hub and glass; 4 N m on the spanner (3.1 kg at r 130); 45 N pull tests",
    1, 1, "Edmund Optics XP40HT-40 100 x 100 mm (#45854) x 2; any paint pen; any luggage scale", "Edmund Optics / Amazon",
    "https://www.edmundoptics.com/p/150-x-150mm-high-temperature-linear-polarizing-film-xp40ht-40/53030/", 40.00, "3 items", 70.00, "est", E + " (R9)",
    "-", "Polarised sunglasses and a phone screen (definition)", "lid 2.3, 11")
row("C", "BP-27", "", "Safety: lithium charging bag, metal tray, safety glasses", "Every step with a pack; every run of the bare wheel", 1, 1, "any", "Amazon", "", 35.00, "set", 35.00, "est", E + " (R2)", "-", "-", "arch 6.1")
row("C", "BP-23", "", "Bi-metal hole saw 70 mm (2-3/4 in) with arbor (cores the carbon plug to dia 66)", "Check the kerf gives dia 66 +/-0.5", 1, 1, "any", "Hardware store / Amazon", "",
    15.00, "1", 15.00, "est", E + " (R2)", "Core diameter", "-", "lid 2.3 BP-06")
row("C", "BP-71", "", "Stand bowl 20-26 cm across (with a towel) to hold the lid upside down", "-", 1, 1, "any kitchen bowl", "kitchen / Amazon", "", 10.00, "1", 10.00, "est", "no listing needed", "-", "-", "lid 11; brief 10.9")
row("C", "BP-72", "", "Bench sundries: cutting mat A2, craft knife, steel rule, scissors, tweezers, fine flat file, 240-grit paper, tin snips, syringe for sealant, nitrile and cotton gloves, isopropyl alcohol (never on the top ring), lint-free wipes, incense sticks, torch",
    "-", 1, 1, "any", "Amazon / hardware store", "", 90.00, "set", 90.00, "est", E, "-", "-", "arch 6.1; lid 11")

# optional, outside the totals
OPT = [("OPT", "M-C02p", "", "PEEK nozzle ring 2.0 mm, natural unfilled PEEK, from an outside machining shop (OPTIONAL: recommended, and REQUIRED before any gas test; brief 10.10 item 2)",
        "Bore 137.80 +0.05/0; rib height 2.00 +/-0.05 on all 12 ribs in the inspection report", 0, 2, "drawing of M-C02p (lid 4.6)", "Xometry (first); Protolabs, Hubs, Fictiv, RapidDirect",
        "https://www.xometry.com/", 130.00, "1", 260.00, "est $60-200 a ring, 1-2 weeks (R9, UNCONFIRMED)", E + " (R9)", "Bore and rib height (lid 11.1)", "-", "lid 2.1; brief 10.10 item 2"),
       ("OPT", "BP-21b", "", "Momentive RTV106 red, 260 C (S1 bond for gas tests only)", "-", 0, 1, "RTV106", "McMaster-Carr / Boeing Distribution",
        "https://www.mcmaster.com/glue/manufacturer-model-number~rtv106", 20.00, "2.8 oz", 20.00, "est", E + " (R9)", "-", "-", "lid 2.3")]

HDR = ["group", "number", "old_number", "part", "spec_for_fit", "needed", "to_buy", "maker_part_number", "shop", "link", "unit_price_usd", "pack",
       "line_cost_usd", "price_basis", "listing_status", "check_on_arrival", "alternate", "source"]
with open(os.path.join(HERE, "purchase_list.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(HDR)
    for r in R + OPT: w.writerow(r)

tot = {}
for r in R: tot[r[0]] = tot.get(r[0], 0) + r[12]
nf = [r[1] for r in R + OPT if r[14].startswith("NOT FOUND") or "NOT FOUND" in r[14]]
print("rows", len(R), "optional", len(OPT), {k: round(v, 2) for k, v in tot.items()}, "total", round(sum(tot.values()), 2))
print("not found:", nf)

def esc(s): return str(s).replace("|", "/")
out = []
names = {"A": "(a) Buy now and measure: made parts and boards wait for these",
         "B": "(b) With the JLC orders", "C": "(c) Tools and consumables", "OPT": "Optional orders (not in the totals)"}
for g in ["A", "B", "C", "OPT"]:
    rows = [r for r in R + OPT if r[0] == g]
    out.append(f"\n### {names[g]}\n")
    out.append("| No. (old) | Part | Spec that matters for fit | Need / buy | Maker part no. and shop | Price (USD) | Listing | Check on arrival | Alternate |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        no = r[1] + (f" ({r[2]})" if r[2] else "")
        link = f" [link]({r[9]})" if r[9] else ""
        out.append(f"| {no} | {esc(r[3])} | {esc(r[4])} | {r[5]} / {r[6]} | {esc(r[7])}, {esc(r[8])}{link} | {r[10]:.2f} per {esc(r[11])}; line **{r[12]:.2f}** ({esc(r[13])}) | {esc(r[14])} | {esc(r[15])} | {esc(r[16])} |")
    if g in tot: out.append(f"\n**Group {g} total: about ${tot[g]:.0f}** (mostly estimates; before shipping and tax).")
open(os.path.join(HERE, "_tables.md"), "w").write("\n".join(out) + "\n")
