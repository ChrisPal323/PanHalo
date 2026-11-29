# P04 - Dome, mechanical donor parts and fabrication services (web scouting)

Date: 23 Nov 2026. Method: 36 WebSearch calls (all mode "standard"; 0 extended), no page fetches. Search snippets only, so many listings gave a price but no full spec. Tags: [WEB] = seen in a search result this session (site and product named); [KNOWLEDGE] = recalled, not confirmed today; [UNVERIFIED] = inference or not checked. Prices are single-unit retail unless stated. Check the cart price before you order, because listing prices move.

Sibling reports checked: K09_materials_thermal.md (sections 24 and 25) and K12_manufacturing_cost.md (sections 12 and 13). K10_domes_prototyping.md does not exist yet.

---

## 0. Three findings that change the design

1. **A 110 mm hole in a 300 mm tempered disc breaks the common tempering rule.** Viracon states that "the maximum size of a hole cannot exceed 1/3 the narrowest dimension of the glass" [WEB viracon.com/holes]. For a 300 mm disc that limit is **100 mm**. The 105 mm hole in K09/K12 and the 110 mm hole in the provisional design are both over it. To get 110 mm you need a disc of at least 330 mm. Edge-distance rules (at least 2 x thickness or 6 mm, from Viracon and EN 12150 [WEB]) are easily met. Cookware-lid factories may temper larger ratios on domed lids, but **no search result confirmed this.** Plan on a **100 mm hole** for the first glass and ask every lid factory to state its maximum.
2. **Tempered glass cannot be drilled after tempering.** One Day Glass says drilling tempered glass "will completely shatter" it, so the hole must be cut before tempering [WEB onedayglass.com hole-drilling]. Every glass piece with a hole is therefore made to order. The only DIY options are annealed or borosilicate glass drilled with a diamond core, or the opaque metal mule.
3. **Online US glass shops sell rounds as table tops: 1/4 in (6 mm) or thicker, with a centre-hole option.** Dulles Glass lists a center-hole option at "$99.99" on its round-top customiser [WEB dullesglass.com 48rd10mmfptem] and a 1/4 in tempered round at "$56.99" with no hole [WEB, size not shown in the snippet]. A 300 mm x 6 mm disc weighs about 1.0 kg [KNOWLEDGE, calculated]. That is heavier than the 3.2 to 4 mm production intent. For 4 to 5 mm glass, use a **local tempering glass shop**. For true production geometry, order **factory samples**.

---

## 1. SHORTLIST - what to order now for the prototype

| # | Item | Exact product / part | Seller + URL | Price (qty 1) | Key specs | Availability | Confidence | Why this one |
|---|---|---|---|---|---|---|---|---|
| 1 | Donor universal lid (rim, weight baseline, glass test arm) | Walfos "Universal Lid for Pots, Pans and Skillets - Tempered Glass with Heat Resistant Silicone Rim, Fits 10/11/12 in" (ASIN B087F5ZXF8); alternate ILOVYO B0BFFGX6LL (listing says max 220 C) | amazon.com/dp/B087F5ZXF8 ; amazon.com/dp/B0BFFGX6LL | about $15-25 [KNOWLEDGE, price not in snippet] | Fits 10-12 in pans. Glass diameter and hole size **not published**: measure on arrival. Weight benchmarks: one silicone-rim lid lists 1.41 lb (640 g) [WEB ebay.com/itm/397515789727]; Livwell Diamond Clad 12 in glass lid lists 2 lb [WEB target.com A-93408269] | Amazon Prime, 1-3 days | partly confirmed | Amazon's Choice; the standard stepped rim that the product competes with. Buy two: one to cut apart, one to keep intact |
| 2 | Opaque metal flow and thermal mule | 12 in round stainless basting / melting cover (e.g. Blackstone 12 in Round Basting/Melting/Steaming Cover) | walmart.com/ip/12968711060 ; Ace listing: acehardware.com/.../8030422 | $9.50-25.97 range seen [WEB] | 12 in diameter, about 5 in depth (Ace listing: "Depth: 5 inch, Length: 12 inch", polypropylene handle) [WEB] | In stock, retail | web confirmed | Cheap and drillable with a hole saw. Taller than the glass dome (127 mm against about 55-60 mm), so take that into account in the thermal tests |
| 2b | Alternative mule (aluminium, lower dome) | Thunder Group ALPC002, 13-1/4 in domed aluminium wok cover (also 12-1/4 in: webstaurantstore 407WOKCVR12); Town 34913 13 in aluminium wok cover | restaurantsupply.com/thunder-group-alpc002... ; webstaurantstore.com/12-1-4-aluminum-wok-cover/407WOKCVR12.html | about $8-15 [KNOWLEDGE] | One listing gives 0.25 lb for ALPC002 [WEB, doubtful]. Craft Wok aluminium dome lid 12.6 oz [WEB] | Restaurant supply | partly confirmed | Lower, wider dome, closer to the glass geometry; very easy to cut |
| 3 | First real glass | Flat tempered soda-lime disc, 300-330 mm OD, 4 or 5 mm, polished **100 mm** centre hole (110 mm only if OD >= 330 mm), seamed edge | Local tempering glass shop (first choice); Dulles Glass round customiser, 6 mm minimum (dullesglass.com/table-tops/round) | Dulles: about $57 for the round + $99.99 for the hole [WEB]; local shop $40-90 [KNOWLEDGE, K09] | 1/3 rule and 2t edge rule [WEB Viracon]; Dulles cutting tolerance 1/8 in [WEB] | Local 3-10 days [UNVERIFIED]; One Day Glass says most custom tempered orders ship in 1-2 business days, but has no published price for a holed round [WEB] | partly confirmed | The only way to get one tempered piece with a hole in the US quickly |
| 4 | Clear dome for smoke visualisation (fan-on only; never cook under it with the fan off) | LightBulbSurplus 12013-CL clear polycarbonate dome, 12.13 in with 13.13 in flange, UV-stabilised, US-made | lightbulbsurplus.com/17-x-12-clear-polycarbonate-dome-lens-cover-12013-cl-flanged | $96.61 [WEB] | PC; flange useful for clamping; dome height not seen | Online | web confirmed | Ready-made clear PC with a flange. **Cheaper route:** vacuum-form 2-3 mm PC yourself (row 12). American Metalcraft LFTD12 12-1/8 in PC dome cover $95.90 [WEB katom.com] is the same price class |
| 5 | Basket donor (quickest) | "Stainless Steel Tea Strainer Insert (3.5 inch)" - OD 88 mm, ID 77 mm, height 60 mm | amazon.com/dp/B0GXVM3N1S | about $8-12 [UNVERIFIED] | Dimensions [WEB, from the listing]; trim to about 38 mm | Amazon | partly confirmed | Closest off-the-shelf match to the 92 x 38 mm basket. Cut the height down; the flange rim helps you seat it |
| 5b | Basket donor (rigid) | 3.5 in kitchen-sink basket strainer, e.g. Elkay 3-1/2 in basket (removable basket 2-1/4 in / 57 mm deep) | ferguson.com/product/elkay-3-1/2-in-stainless-steel-basket-strainer-elkdd/7600928 | $10-30 [KNOWLEDGE] | Fits an 89 mm drain; perforated 304-class bowl [WEB] | Hardware stores | partly confirmed | Stiff, perforated, about 80-85 mm basket, with a deep version available |
| 6 | Collar mule / mesh holder | 4 in tri-clamp x short weld ferrule, 304, 5/8 in long (Zoro Select EG2CS40 or Steel & O'Brien 14WMP-4-304) | zoro.com/zoro-select-4-clamp-t304-ss-short-ferrule-eg2cs40/i/G4200472 | $11.99 (Zoro Select), $14.49 (S&O), $13.69 (Wayland) [WEB] | OD 4.000 in (101.6 mm), ID 3.834 in (97.4 mm) [WEB Zoro]; flange about 119 mm [KNOWLEDGE] | Zoro, 2-5 days | web confirmed | Confirms the K09 dimensions. A 4 in tri-clamp silicone gasket and a screen gasket are needed; prices not seen |
| 7 | Grease mesh | 304 woven wire cloth, 40 x 40 mesh x 0.010 in wire (and 30 x 30) | alcobrametals.com/stainless/wire-cloth-mesh ; McMaster 304 precision mesh 40x40, 0.015 in opening, 38 % open [WEB] | Alcobra $13.62-37.48 by size [WEB]; Zoro 30x30 mesh, 48x48 in, $86.19 [WEB] | 40 mesh: 0.38 mm opening | Online | web confirmed | Buy a 12 x 12 in sheet of each of 20, 30 and 40 mesh for the pressure-drop and capture trials |
| 8 | Gasket sheet | Zoro Select semi-clear FDA silicone sheet, 60A, 1/16 in x 12 x 12 in (BULK-RS-S60CLRFDA-9); 1/8 in white 60A, Global Industrial | zoro.com/...-rs-s60clrfda-9/i/G7806539 ; globalindustrial.com/p/white-fda-silicone-rubber-sheet-no-adhesive-60a-18-thick-x-12-wide-x-12-long | $11.65 (1/16 in); $32.95 (1/8 in, ships in 2 days) [WEB] | 21 CFR 177.2600, -80 to 450 F [WEB] | Online, 2-5 days | web confirmed | Rated higher than the 400 F McMaster translucent sheet |
| 9 | Glass edge seal | Platinum-cured FDA silicone U-channel for 4 mm or 5 mm plate, 60 Shore A, -40 to 200 C (Polymax, UK); US alternative: McMaster extreme-temperature or metal-core silicone U-channel, to 400 F, FDA | m2dev.polymax.co.uk/en/fda-silicone-edging-strip-to-suit-4mm-plate-white-60-sha ; mcmaster.com/products/silicone-rubber-u-channels | not seen | as listed [WEB] | Polymax ships from the UK; McMaster next day | partly confirmed | Seals the glass hole edge and the outer edge of a flat disc |
| 10 | O-ring cord | Zoro Select silicone round cord, 1/8 in, 5 ft, 70A (ZUSA-RC-1041); Motion 3 mm red 70A silicone cord | zoro.com/zoro-select-silicone-round-cord-18-d-5-l-70a-zusa-rc-1041/i/G702586199 | $4.85 per 5 ft [WEB]; Motion 3 mm $12.08 (length not seen) [WEB] | FDA 177.2600; -80 to 450 F (Motion) [WEB] | Online | web confirmed | Glue the ends into rings for the bayonet and basket seals |
| 11 | Casting silicone (rim, halo, lip seals) | Smooth-On SORTA-Clear 37 (translucent, 37A); Smooth-Sil 940 (40A) | shop.smooth-on.com/sorta-clear-37 ; sculpturesupply.com/products/smooth-sil-940 | SORTA-Clear 37 trial unit (2 lb) $41.29 [WEB]; Smooth-Sil 940 quart kit $53.95 [WEB] | Both on Smooth-On's food-safe list (21 CFR 177.2600(e) water extractives when properly post-cured) [WEB]; SC37 useful range -65 to 450 F [WEB] | Online, about 3 days | web confirmed | Post-cure as Smooth-On specifies before any food contact. Neither is "FDA approved" (Smooth-On's own wording) |
| 12 | Vacuum-form sheet (clear dome DIY) | 0.093 in (2.4 mm) clear polycarbonate | any plastics supplier | $10-20 per sheet [KNOWLEDGE, K12] | Dry 4 h at 250 F (0.093 in) or 6 h (0.118 in) before forming; form with the sheet at 350-360 F and the mould at 210-260 F [WEB interstateplastics.com PC fabrication guide] | - | web confirmed (process) | A desktop former (Mayku class) needs the sheet pre-dried; Mayku-specific limits not found |
| 13 | Bonding sealant | Momentive RTV108 (clear) or DOWSIL 732 | McMaster (mcmaster.com/sealants-with-material-certification) | $10-15 [KNOWLEDGE] | RTV108: -75 to 400 F, 21 CFR 177.2600, NSF/ANSI 51. DOWSIL 732: -75 to 350 F (400 F intermittent), FDA 177.2600, NSF 51/61, UL 94 HB [WEB] | McMaster next day | web confirmed | **Prefer RTV108:** it has a higher continuous rating for the glass-collar bond |
| 14 | Heat-set inserts | CNC Kitchen brass heat-set inserts, M3 standard, 100 pcs (also M2.5 standard, 100 pcs) | prusa3d.com/product/heat-set-inserts-m3-standard-100-pcs | $10.99 per 100 (M3) [WEB]; M2.5 price not seen | Lead- and cadmium-free brass [WEB] | Prusa: 1-3 days to prepare; Amazon generics also available | web confirmed | Known geometry; works in PAHT-CF and PPS-CF prints |
| 15 | Detent | McMaster 18-8 stainless ball-nose spring plunger, M3 (threaded, slotted) or press-fit version for unthreaded holes | mcmaster.com/plungers/thread-size~m3 ; mcmaster.com/products/ball-plungers/mount-type~press-fit | about $3-8 each [KNOWLEDGE] | M3: 0.4-1.5 mm nose travel range; M4: 0.8-2.5 mm [WEB] | McMaster next day | partly confirmed | 2-3 plungers give the bayonet click. A wave spring was not confirmed in search |
| 16 | High-temperature magnets (optional cap retention / hall switch) | K&J Magnetics N42SH discs: D41SH 1/4 x 1/16 in; D32SH 3/16 x 1/16 in | kjmagnetics.com/d41sh-neodymium-high-temp-disc-magnet | $0.32 each (1-49) D41SH; $0.43 D32SH [WEB] | SH grade max 150 C, against 80 C for N grade [WEB] | Ships the same day if ordered by 1 pm ET [WEB] | web confirmed | The standard N grade would weaken at the 85 C design air temperature |
| 17 | Shell prints, outsourced | JLC3DP MJF PA12 (HP); Protolabs PA12 40 % glass-filled black MJF for hot parts | jlc3dp.com/help/article/PA12-HP-Nylon ; protolabs.com/services/3d-printing/plastic/nylon/pa12-40-glass-filled-black-mjf | JLC "from about $1" [WEB]; a 120 mm shell is realistically $10-40 at JLC, $40-120 in the US [KNOWLEDGE, K09] | PA12 HDT 175 C at 0.45 MPa, about 95-100 C at 1.82 MPa [WEB JLC3DP, Materialise]; PA12-GF40 HDT 175 / 120 C [WEB Protolabs] | JLC about 1-2 weeks including shipping [KNOWLEDGE] | web confirmed (specs) | PA12 is fine for the puck cap; use GF40 or PPS-CF for anything near the 85 C air path |
| 18 | Shell prints, in-house FDM | Bambu Lab PAHT-CF (HDT 194 C at 0.45 MPa, 170 C at 1.8 MPa); Bambu Lab PPS-CF (HDT 264 C at 0.45 MPa), 0.75 kg spools | bambulab.com, shop3duniverse.com, matterhackers.com | about $40-90 per spool [KNOWLEDGE, K09] | as listed [WEB, Bambu TDS] | In stock at US resellers | web confirmed (specs) | PPS-CF for the hot ring and fan deck; PAHT-CF for the shells. **Neither is a food-contact material**: keep them out of the condensate path |

**Do not buy (for this use):** generic microwave splatter covers. No listing gave a temperature rating [WEB]. They are PP or thin borosilicate and the wrong size (a "10 in" cover can have a 9 in inner diameter [WEB bustle.com]). Clear acrylic hemispheres: acrylic softens at about 85-100 C [KNOWLEDGE] and costs $95-111 for 12-13 in [WEB newegg]. Wide-mouth mason-jar cold-brew filters: they fit a 76 mm jar ID and are far too deep [WEB austinhomebrew].

---

## 2. PRODUCTION SOURCING

| Part class | Candidate parts / suppliers | Price at 1k | MOQ | Notes |
|---|---|---|---|---|
| Tempered glass dome, C-type or high dome, 30-32 cm, 4 mm | Yiwugo C-type lid listing (4 mm, automotive-grade float glass with a 304 rim): about CNY 8.0 (30 cm) to CNY 8.7 (32 cm) EXW [WEB en.yiwugo.com/product/detail/925063358.html, Dec 2024 data]; Chaozhou **Shixing** Tempered Glass Lid Factory, 12-45 cm range, OEM [WEB shixingcn.en.alibaba.com]; Meanco (high dome, 28 cm, 5 mm) [WEB made-in-china] | about $1.10-1.30 for a stock lid with a steel rim [WEB, converted]; custom hole and no rim **not quoted** | 1,200 pcs (Yiwugo); container load at some factories [WEB] | No listing advertised a custom 100-110 mm centre hole. RFQ: ask for the maximum hole for a 300 mm high dome, and whether they hold the 1/3 rule |
| Glass lid with silicone rim | Made-in-China silicone-rim glass lid listing $1.62-3.00 FOB, MOQ 1,000 [WEB]; Fujian **Master Xiao** universal 20/22/24 cm silicone-rim lid $1.58, MOQ 2,000, "can make silicone rim as requested" [WEB masterxiao.en.alibaba.com]; Yongkang Proshui $1.98-2.02, MOQ 2 (sample pricing) [WEB] | $1.6-3.0 FOB at 1k-2k [WEB listings] | 1,000-2,000; samples from 2 pcs | K12's $4.50-6.00 (with rim, at 3k) looks **high**. Custom hole plus a custom rim profile will add tooling. Get quotes |
| Stainless basket, tray, collar (304, 0.5-0.8 mm) | SendCutSend: 304 from .030 in (0.76 mm), 2-4 day production, bending +1-2 days, instant quote 0.25 x 0.375 in up to 30 x 44 in, $39 minimum order [WEB]; OSH Cut: 0.02 in and up overall, 304 #2B listed at 0.036 in, 304 shim stock and 301 spring-temper shim stock also listed, no minimum order [WEB]; volume: Chinese stamping houses | Laser-cut prototype $5-25 per part [KNOWLEDGE, K09]; stamped $3.50-5.00 per metal set [KNOWLEDGE, K12] | none (online services) | **0.5 mm 304 is not stocked at SendCutSend** (the thinnest is 0.76 mm). For 0.5-0.6 mm, use OSH Cut shim stock or a stamping vendor |
| Spun stainless rim or collar ring | Helander Metal Spinning (Lombard IL), Metalcraft Spinning, Royal Metal Spinning, Samuel; Xometry offers spinning [WEB] | not found | low | Tooling is "80-90 % less" than stamping [WEB helandermetal.com]; hardwood chucks are OK for prototype runs, stainless may need steel or brass tooling [WEB, sources conflict]. Labor-dominated: get quotes |
| Silicone rim, halo, gaskets (compression moulded) | Chinese rubber moulders (Excel Mould and others on made-in-china.com); Taiwan exporter listing $4,000-20,000 per mould set [WEB tradewheel]; one cost guide: simple single-cavity moulds from $500, detailed ones about $5,000 [WEB richconn.com, injection-type] | part price not found | - | K09's $1-2k compression tool for a gasket is plausible for a simple ring; a 300 mm stepped rim is more likely $2-5k [UNVERIFIED] |
| MJF / printed shells (pilot) | JLC3DP PA12 (HP), PA12-GF (glass-bead); Protolabs PA12-GF40; Xometry PA 12 GF-MJF [WEB] | $10-40 per part at JLC [KNOWLEDGE] | 1 | PA12 HDT about 95 C at 1.82 MPa: OK above the glass, not in the hot path |
| High-temperature SLA | Formlabs High Temp Resin V2: HDT 238 C at 0.45 MPa **only after** a 180 min thermal post-cure at 160 C; 49 C green; Protolabs datasheet shows 120 C at 0.45 MPa without the extra thermal cure [WEB formlabs.com, protolabs.com] | - | - | Brittle [KNOWLEDGE]. Use for hot test fixtures, not snap or bayonet parts |
| Magnets | K&J N42SH: D32SH $0.35 at 25k+ [WEB] | about $0.35-0.40 | 1 | Chinese N42SH roughly half of that [KNOWLEDGE] |
| Sealant | Momentive RTV108, DOWSIL 732 [WEB] | bulk cartridges | - | Production should replace adhesive bonding with a mechanical clamp plus a gasket [KNOWLEDGE] |

---

## 3. Findings by topic

### 3.1 Off-the-shelf lids and domes (P1)
- **Universal silicone-rim lids.** Amazon listings: Walfos B087F5ZXF8 (10/11/12 in, Amazon's Choice), ILOVYO B0BFFGX6LL ("maximum temperature to 220 degrees Celsius"), Anaeat B098KZ87B3 (dishwasher-safe, not microwaveable), Zeeds Living B0GXPW588G, J&C Life B01MQMAY2O (unavailable) [WEB amazon.com]. Home Depot: Numhew 12 in universal tempered glass lid for 10/11/12 in pans (homedepot.com/p/334726555) [WEB]. Sur La Table Smart Lid: 12.4 in diameter x 2.2 in high [WEB surlatable.com]. **Glass diameter, knob-hole size and vent details were not given in any snippet.** Measure the donor. [KNOWLEDGE] Typical figures: knob hole 5-6 mm, glass 3.5-4 mm, glass about 250-270 mm inside a 12 in fit range.
- **Weights seen:** 1.41 lb (640 g) for a silicone-rim glass lid on eBay [WEB ebay.com/itm/397515789727]; 2 lb (910 g) for the Livwell Diamond Clad 12 in glass lid at Target [WEB].
- **Plain tempered lids 30-32 cm:** DIIG 12 in stainless-rim lid, Walmart, $17.98 (also $15.99) [WEB]; Ozeri-type 12 in lid $10.01 [WEB walmart 624612683]; Clatine 30 cm lid with aluminium knob [WEB]; "Glass Lid Steam Vent Hole 12 Inch 30.48 cm Compatible Lodge" (walmart 736491864) [WEB]; IKEA KLOCKREN fits 32 cm pans [WEB ikea.com/ca]. Vent styles seen: twist-adjustable vent, and a pressure-release vent in the silicone rim [WEB].
- **Stainless basting domes:** 12 in round, $9.50-25.97, about 5 in deep (Ace) [WEB].
- **Wok lids:** Thunder Group ALPC002 13-1/4 in domed aluminium (plastic knob); Thunder Group 12-1/4 in; Town 34913 13 in; Mrs. Lin's 13 in aluminium with a screw-in wooden knob (out of stock); Craft Wok aluminium dome 12.6 oz; YOSUKATA 12.8 in stainless with a glass insert [WEB]. Heights not published.
- **Clear domes:** LightBulbSurplus 12013-CL PC 12.13 in / 13.13 in flange $96.61 and 22013-CL acrylic [WEB]; American Metalcraft LFTD12 PC 12-1/8 in $95.90 [WEB katom]; Cal-Mil 22058-12-12 PC dome cover 12 x 9 in [WEB webstaurantstore]; Newegg 13 in acrylic hemisphere with 3/4 in flange $110.99 [WEB]; Project Plastics (eBay) Perspex domes 50-700 mm, $8.47-131.31 [WEB].
- **Microwave covers:** glass ("high borosilicate", walmart.ca 2VK0FDREPMVM), PP and collapsible-silicone types; **no temperature limits published** [WEB].
- **Borosilicate bowls and domes:** not searched (cap). See NOT CONFIRMED.

### 3.2 One glass piece with a hole (P1)
- Hole rules [WEB]:
  - Maximum hole is 1/3 of the narrowest dimension (Viracon).
  - Minimum hole is glass thickness + 1/16 in, and at least 1/4 in (Viracon, Tecnoglass); Mercer says the hole must be at least the glass thickness.
  - Edge-to-hole distance is at least 2t or 6 mm (Viracon, EN 12150); Schott uses 2t or 1.5 x hole diameter, capped at 50 mm.
  - Minimum tempered piece with holes is 8 in wide (Tecnoglass, Viracon); Bendheim gives a 9 in diagonal and 5/32 in (4 mm) minimum thickness; Basco gives a 12 in diagonal minimum.
- Cannot drill after tempering [WEB One Day Glass].
- Dulles Glass: round table tops 6 mm and up, centre-hole option $99.99, 2 in umbrella hole as the standard example, cutting tolerance 1/8 in, phone 1-866-452-7707 [WEB]. A 110 mm hole is not a standard option: phone them.
- One Day Glass: custom tempered from $4.95 (small rectangles), table tops from $35, ships in 1-2 business days; no holed-round price [WEB].
- Fab Glass and Mirror: rounds 12-60 in; a 48 in x 3/16 in tempered top with 2 holes is sold (Houzz) [WEB]. This suggests 3/16 in (4.8 mm) tempered rounds are possible. Ask them for 12-13 in, 3/16 in, with a 100 mm hole.
- Slumped or curved glass: no small-batch US tempered-dome service found. Flickinger Glassworks (NY) does custom bent bowls, and Glasswerks does architectural bent-tempered glass [WEB]. Slumping removes the temper, so a dome must be slumped annealed and then re-tempered [KNOWLEDGE]. **Practical route for a curved dome with a hole: factory samples only.**
- Alibaba lid makers: see the production table. No custom-hole MOQ or tooling cost was seen.

### 3.3 Basket, mesh and silicone (P1)
- Tea strainer insert B0GXVM3N1S: OD 88, ID 77, H 60 mm [WEB]. Fu Store 2-pack tea ball 3.5 in (B09Q82MJ76) is spherical, so not useful. OXO Brew basket diameter not given [WEB].
- Sink strainers (89 mm drain): Elkay basket 57 mm deep; Houzer 3.5 in high; Azuni extra-deep [WEB]. McMaster also has industrial basket strainers [WEB].
- Mesh: Alcobra 40 x 0.010 in T304 $13.62-37.48; McMaster 40x40 precision mesh, 0.015 in opening, 38 % open area; eBay 304 #8 and #10-12 mesh 12 x 12 in at about $28 [WEB].
- Silicone sheet, U-channel, cord and casting silicone: see shortlist rows 8-11.

### 3.4 Fabrication services (P2)
- SendCutSend 304: .030-.500 in, 10 thicknesses, 2-4 days, bend up to .250 in with a 130 degree maximum bend angle, 304 about 46 % cheaper than 316 (vendor claim), $39 minimum order [WEB].
- OSH Cut: 0.02-1.0 in overall, ±0.005 in tolerance, 304 #1/#2B/#4/#8 finishes, 304 shim stock, 301 spring temper [WEB].
- MJF, SLA and FDM data: see shortlist rows 17-18 and the production table. PCBWay, Craftcloud and Xometry PEI/PPS prices were not searched.
- Vacuum forming: drying and forming numbers are in shortlist row 12; no service bureau quotes found.
- Metal spinning and silicone tooling: see the production table. No hard prices found.

### 3.5 Small hardware (P2)
Heat-set inserts, spring plungers, N42SH magnets and RTV are all confirmed: shortlist rows 13-16. Stainless wave springs were not found in search.

### 3.6 Market check (P2, 2 searches)
- **Oilvent:** no 2026 delivery status found. Campaign data: Kickstarter, 11 Jun to 16 Jul 2024, raised $181,951 against a $1,000 goal; early bird $69 against a $138 MSRP; battery and charger set +$19; PP-cotton plus activated-carbon filter, carbon replaced every 2-3 months [WEB backerkit.com, trendhunter.com, hi-tech.mail.ru]. Check the Kickstarter updates tab directly.
- **No 2026 fan-assisted pan-lid entrant found.** Adjacent 2026 products: Arspura F1 countertop hood, preorder $899, CES 2026 [WEB androidheadlines]; Arspura P2 (July 2026); Samsung Infinite Line induction cooktop with a built-in centre hood (Apr 2026) [WEB asiae.co.kr]; AirHood 2 (2025); the "Eliminate Smoke Wok", with a fan in the handle and a carbon filter [WEB trendhunter].

---

## 4. CORRECTIONS to the sibling knowledge reports

1. **K09 24.3 / K12 12.2 RFQ #1: a "105 mm" or "100 mm" hole in 300 mm glass.** 105 mm exceeds the 1/3 rule (100 mm maximum) [WEB Viracon]. Specify **at most 100 mm**, or increase the glass OD to at least 315 mm for 105 mm (330 mm for 110 mm). Ask the factories whether their lid process allows more.
2. **K09 24.1 / K12 12.1: "304 sheet 0.5 to 0.8 mm laser-cut, online services".** SendCutSend's thinnest 304 is 0.030 in (0.76 mm) [WEB]. 0.5-0.6 mm needs OSH Cut shim stock (thickness not confirmed) or a stamping shop.
3. **K12 12.1: "Flat tempered disc 300 mm x 4-5 mm ... US custom-cut tempered-glass shops, $50-120".** Online shops such as Dulles sell rounds from 6 mm. The hole option alone is $99.99, so expect about $150+ and 1.0 kg. A 4-5 mm disc needs a local shop (Fab Glass and Mirror 3/16 in is a lead).
4. **K12 12.2: target "$4.50-6.00 glass with rim" at 3,000.** Listings show silicone-rim lids at $1.6-3.0 FOB at MOQ 1-2k and stock C-type lids at about $1.1-1.3 [WEB]. A custom hole and rim will add cost, but K12's figure is probably conservative.
5. **K09 24.1: "DOWSIL 732 class".** Confirmed NSF 51 and FDA 177.2600, but its continuous rating is only 350 F (177 C) [WEB]. **RTV108 (400 F) is the better choice** at the same price class.
6. **K09 VERIFY-NEXT 18 (4 in tri-clamp).** Tube 101.6 mm and bore 97.4 mm are confirmed [WEB Zoro]; the 119 mm flange was not seen.
7. **K09 VERIFY-NEXT 19 (HP PA12 HDT 175/95 C).** Confirmed [WEB Materialise, JLC3DP]. Formlabs High Temp 238 C is confirmed, but only with the thermal post-cure.
8. **K09/K12 universal-lid weight (VERIFY 8 / 25).** Seen: 640 g and 910 g [WEB]. This brackets the 1.2 kg glass-dome assumption from below, for a flatter and thinner lid.

## 5. NOT CONFIRMED (next queries)

| Gap | Exact query / action |
|---|---|
| Glass diameter, thickness and knob-hole size of the Walfos B087F5ZXF8 / ILOVYO B0BFFGX6LL | Buy one and measure; or "Walfos universal lid glass diameter mm knob hole" |
| Largest centre hole a lid factory will temper on a 300 mm dome | RFQ to Shixing and Master Xiao: "300 mm high dome 4 mm tempered lid, 100/105/110 mm polished centre hole, no knob hole, sample price, MOQ" |
| Dulles / Fab Glass: 12-13 in round, 3/16 in, 100 mm hole, price and lead time | Phone Dulles 1-866-452-7707; Fab Glass via glassandmirror.reamaze.com |
| Borosilicate bowls or domes about 28-30 cm for a clear hot dome | "borosilicate glass bowl 30cm diameter 3.3" |
| Stainless wave spring about 75-100 mm | "McMaster stainless wave spring 3 inch OD" |
| Stainless perforated cup about 90 mm | "stainless steel perforated cup 3.5 inch diameter 1.5 inch deep" |
| Silicone compression-mould quote for a 300 mm rim | RFQ with drawing on made-in-china / Alibaba |
| Metal-spinning quote for the collar | Request quotes from Helander or Metalcraft Spinning with a drawing |
| JLC3DP / PCBWay price for the actual 120 mm shell | Upload the STEP to the instant quote |
| Oilvent shipping status in 2026 | Kickstarter Oilvent "Updates" tab |
| PC dome height of LightBulbSurplus 12013-CL | Product page |

Sources (all seen in search results this session): amazon.com (B087F5ZXF8, B0BFFGX6LL, B098KZ87B3, B0GXVM3N1S), walmart.com, target.com, ebay.com, homedepot.com, acehardware.com, webstaurantstore.com, restaurantsupply.com, lightbulbsurplus.com, katom.com, newegg.com, dullesglass.com, onedayglass.com, viracon.com, tecnoglass.com, schott.com, bendheim.com, en.yiwugo.com, alibaba.com, made-in-china.com, zoro.com, globalindustrial.com, alcobrametals.com, mcmaster.com, polymax.co.uk, smooth-on.com, sculpturesupply.com, interstateplastics.com, sendcutsend.com, oshcut.com, jlc3dp.com, materialise.com, protolabs.com, formlabs.com, bambulab.com, kjmagnetics.com, prusa3d.com, helandermetal.com, richconn.com, backerkit.com, trendhunter.com, androidheadlines.com, asiae.co.kr.
