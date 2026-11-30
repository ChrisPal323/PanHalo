# R13 Fasteners and heat-set inserts (redesign round r4, brief 10.18)

Status: complete for this round (30 Nov 2026). Part numbers marked UNCONFIRMED must be opened on mcmaster.com before ordering.
Written 30 Nov 2026. Search record: `R13_search_log.txt`. Machine-readable table: `R13_fasteners.csv`.

## 0. How this was checked, and what that means for you

- **No McMaster page was opened.** From this machine, `www.mcmaster.com`, `zoro.com` and the University of Wisconsin drawing server do not resolve (network policy). Every McMaster value here comes from **web-search result text**: snippets of McMaster's own catalog tables as the search engine indexed them, reseller listings that carry McMaster numbers (Zoro "BSC Preferred" = McMaster's own brand, IBS Electronics, SKDIN, Above Board Electronics, OneMonroe), and one copy of a McMaster drawing (Univ. of Wisconsin ME Design Lab).
- The tag in the "How confirmed" column says which:
  - **McMaster table (search snippet)**: a row of McMaster's own table, read in a search result. Column labels are sometimes missing in the snippet; where I had to guess which number is which, it says "(column read, est.)".
  - **Reseller listing**: another shop listing the McMaster number with its size.
  - **ISO/DIN table (McMaster page not opened)**: the dimension is the standard's value for that size, not read from McMaster.
  - **UNCONFIRMED**: nobody has confirmed this part number or value. Do not order by it before you open the McMaster page.
- **Before you order: open each `https://www.mcmaster.com/<part number>/` page yourself** (it opens fine in a normal browser), check the description and the pack size, and download the CAD (McMaster gives a STEP for every part). The model should be updated from that STEP if any number differs from this file.

## 1. Brass heat-set inserts for plastics, metric (M2, M2.5, M3)

McMaster sells three families that matter here. All are brass (ASTM B16 free-machining brass), plain finish, sold in packs of 100 or 50.

- **94180A: tapered inserts.** The outside is tapered (8 degrees included, per McMaster's table) so the insert centres itself in the hole. The hole is drilled or printed straight and **its top half is tapered** (McMaster's wording: "drill a straight hole, then taper the top half"). Easiest to put in straight by hand with an iron.
- **94459A: straight ("standard") inserts.** Straight knurled body for a **straight** hole drilled, printed or moulded. McMaster's wording: "Press inserts into straight holes that have been drilled, printed, or molded into your plastic part. Once installed, heat the insert with a soldering tip to melt the surrounding plastic."
- **97171A: flanged brass inserts** (a flange on top that sits on the face). Only one metric number was found (97171A310, M3). A flange would show a brass ring on a seen face, so this family is not proposed.

### 1.1 Table: every M2, M2.5 and M3 number found

Dimensions in mm unless marked. "Hole" = McMaster's "for hole diameter (max.)". OD = largest outside diameter of the knurl.

| Part number | Thread | Type | Installed length | Largest OD | Hole (top) | Drill | Smallest hole depth / material thickness | Pack | Price (USD) | How confirmed |
|---|---|---|---|---|---|---|---|---|---|---|
| **94180A307** | M2 x 0.4 | tapered | **2.9** | UNCONFIRMED | 3.0 (column read, est.) | 3 mm | UNCONFIRMED (est. 3.6 = length + 0.7) | 100 | 39.19 (Zoro) | McMaster table (search snippet) + reseller listing (Zoro, "BSC Preferred ... M2 x 0.40 mm, 2.900 mm installed length, 100PK") |
| **94180A312** | M2 x 0.4 | tapered | **4.8** | UNCONFIRMED | 2.7 (column read, est.); another McMaster snippet gives an M2 row with hole 0.109 in = 2.77 | 2.7 mm | UNCONFIRMED (est. 5.5) | 100 | 36.35 (Zoro) | McMaster table (search snippet) + reseller listing (Zoro) |
| **94180A321** | M2.5 x 0.45 | tapered | **3.4** | UNCONFIRMED | UNCONFIRMED | No. 24 (0.152 in = 3.86 mm) (column read, est.) | UNCONFIRMED | 100 | not seen | McMaster table (search snippet) |
| **94180A323** | M2.5 x 0.45 | tapered | **5.6** | UNCONFIRMED | 0.141 in = **3.58** | 9/64 in (3.57 mm) | UNCONFIRMED | 100 | not seen | McMaster table (search snippet) |
| **94180A331** | M3 x 0.5 | tapered | **3.8** | **5.56 top, 5.16 bottom** (drawing; labels not in snippet, est.) | 0.199 in = **5.05** | No. 8 (0.199 in) | **4.57** ("minimum material thickness", drawing) | 100 | not seen | McMaster table (search snippet) + McMaster drawing copy (Univ. Wisconsin ME Design Lab "M3 Inserts Drawing": 5.56, 3.80, 5.16, 4.57 mm, 0.199 in, No. 8) |
| **94180A333** | M3 x 0.5 | tapered | **6.4** | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | 100 | not seen | Reseller listing (Zoro, "BSC Preferred Tapered ... M3 x 0.50 mm, 6.400 mm installed length, 100PK") |
| **94459A110** | M2 x 0.4 | straight | **2.5** (column read, est.) | UNCONFIRMED | 3.3 (column read, est.) | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | not seen | McMaster table (search snippet, garbled) |
| **94459A120** | M2 x 0.4 | straight | **4.0** | UNCONFIRMED | **3.3** | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | not seen | McMaster order summary (Scribd) + reseller listing (Above Board Electronics: 4 mm length, 3.3 mm hole) |
| **94459A130** | M3 x 0.5 | straight | **4.3** | UNCONFIRMED | **4.0** (reseller) | UNCONFIRMED | UNCONFIRMED | **50** | **10.91 / 50** (0.22 each) | McMaster product listing (search snippet: "Standard, Brass, M3 x 0.5 mm Thread Size, 4.3 mm Installed Length ... $10.91 per pack of 50") + reseller (4 mm hole) |
| **94459A140** | M3 x 0.5 | straight | **5.7** | UNCONFIRMED | **4.0** | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | not seen | McMaster table (search snippet) + a public CAD project citing 94459A140 with a 4.0 mm maker's hole |
| 94459A769 | M3 x 0.5 | straight | 3.4 or 4 (snippet unclear) | UNCONFIRMED | UNCONFIRMED | | | | | UNCONFIRMED: two snippets disagree whether this or 94459A130 is the short M3 |
| 97171A310 | M3 x 0.5 | flanged | 5.7 | UNCONFIRMED | UNCONFIRMED | | | | | McMaster listing (search snippet): "Flanged Profile, M3 x 0.5mm Size, 5.7mm Installed Length", class 6H. Not proposed (flange shows) |
| 97171A (M2) | | | | | | | | | | **No M2 or M2.5 number found in 97171A.** UNCONFIRMED that any exists |

Pull-out and torque-out values: **not published in any snippet found.** McMaster gives pull-out/torque for some insert families on the product page only. UNCONFIRMED. For design, use the estimate in 1.3.

Conflict to note: one search summary called 94180A331 "5.56 mm installed length". The McMaster table row itself says 3.8 mm, and the drawing shows 3.80 next to 5.56 and 5.16. I read 3.80 as the length and 5.56 / 5.16 as the knurl diameters. **Check the drawing on the McMaster page before the model is final.**

### 1.2 Which insert, and the hole to model

For M3 in 4 to 6 mm PA12 bosses (the twist-lock, the seam columns, the exhaust lip) the choice is between:

| | 94180A331 (tapered, 3.8 long) | 94459A130 (straight, 4.3 long) |
|---|---|---|
| Hole | No. 8 drill (5.05) straight, top half tapered (McMaster's own rule; the taper's bottom size is on the drawing, not read: UNCONFIRMED) | straight **4.0** (reseller value; check the McMaster drawing) |
| Largest OD | 5.56 (drawing, est.) | about 4.7 (est., not found) |
| Boss diameter at 1.5 x OD rule (est.) | about **8.4** | about **7.1** |
| Smallest depth | 4.57 | 4.3 + 0.7 = 5.0 (est.) |
| Pack / price | 100 / not seen | **50 / 10.91** |

**Proposal: 94459A130 (straight, M3 x 4.3) is the M3 insert**, because the bosses in the drum and head are tight (a 5.56 OD tapered insert needs a boss about 8.4 mm across), MJF nylon holes are printed straight anyway, and the pack of 50 covers three lids. Model it as a plain cylinder 4.3 long, OD 4.7 (est., from the McMaster STEP when opened), in a **4.0 hole 5.0 deep**, top of the insert 0.1 below the face. Use 94180A331 only where a boss of 8.5 mm or more is available and a self-centring insert is wanted. **The lead must rule** (and the hole must be re-read from the McMaster drawing on the day of ordering).

For M2 on board posts: **94459A120 (straight, M2 x 4.0, hole 3.3)**. Post outside 5.0 or more (1.5 x OD est. 3.5 = 5.3; 5.0 is acceptable in PA12 for a board screw at 0.1 to 0.15 N m). Shorter alternative 94459A110 (2.5 long, hole 3.3) where the post is short; the tapered M2 94180A307 (2.9 long, hole 3.0) is the third choice.

### 1.3 Design values for the inserts (estimates)

- Pull-out of a brass M3 heat-set insert of 4 to 6 mm in PA12: **about 500 to 1,000 N at room temperature (est.)**, typical published values for knurled brass inserts in nylon; at 110 to 130 C nylon loses about half its strength: **design value 200 N per M3 insert hot (est.)**. M2: **100 N hot (est.)**. These are far above the joint's loads (45 N hanging lid shock, 50 N side push, shared by 3 inserts) but must not be used for a clamp that must stay tight when hot: brief 10.18 item 3 says that insert is loaded against steel or aluminium.
- Screw tightening torque into a brass insert: M3 **0.4 to 0.6 N m**, M2 **0.15 to 0.2 N m** (est.; brass thread, not the screw, is the limit). With a short hex key and finger force this is "snug plus a quarter turn".
- Wall round the hole: keep **1.5 mm or more** of nylon beyond the knurl (est. rule; the material is MJF PA12).

### 1.4 McMaster installation tips for a soldering iron

McMaster sells brass heat-set insert tips with a 1/4 in (6.35 mm) shank, plain or with a "plug" connection:

| Part number | For | Connection | How confirmed |
|---|---|---|---|
| **92160A227** | M3 x 0.5 inserts | 1/4 in shank | McMaster table (search snippet "M3 x 0.5 mm, 1/4\", 92160A227") |
| **92160A311** | 2-56 and M2 inserts | 1/4 in shank, plug | McMaster table (search snippet); a reseller note ties it to 94180A307/312 |
| 92160A341 | 0-80 and M2 | 1/4 in shank, plug | McMaster table (search snippet) |
| 92160A315 | 4-40, M2.5 and M3 | 1/4 in shank, plug | McMaster table (search snippet) |
| 92160A225 | M2.5 | 1/4 in shank | McMaster table (search snippet) |
| 94454A200 | tapered-insert kit (inserts 10 per size, tools) | | McMaster table (search snippet); not needed |

**Which irons they fit (not from McMaster):** sellers of 1/4 in shank insert tips state they fit irons with a 1/4 in tip barrel such as the **Weller SP40NKUS**, and **do not fit the Weller WES51**; Hakko 900M-type irons need McMaster's adapter **8915N111** ("Adapter with 1/4 in Dia. Shank", McMaster snippet). UNCONFIRMED for any particular iron: measure the iron's tip socket (it must take a 6.35 mm shank) before ordering a tip. Simplest path for the founder: a cheap 1/4 in-barrel 40 W iron (Weller SP40NKUS class) + tips 92160A227 and 92160A311.

### 1.5 Alternate source (Amazon): ruthex

- **ruthex RX-M3x5.7**, 100 pieces, brass, M3, 5.7 mm long: Amazon ASIN **B08BCRZZS3** (seen via a price-tracking page; product page not opened: UNCONFIRMED in stock). ruthex states (from its published table, not re-opened today: UNCONFIRMED) hole **4.0 mm**, OD about **4.6 mm**, wall 1.6 mm or more.
- ruthex **RX-M2x3** (M2, 3 mm long): no listing found in today's search: UNCONFIRMED. ruthex's stated hole for M2 inserts is about 3.2 mm (from memory: UNCONFIRMED).
- Use only if McMaster cannot ship. The model is drawn on the McMaster parts.

## 2. Screws, washers, shims

All McMaster metric screws below are coarse thread, fully threaded at these lengths (ISO 4762 thread length b = 18 mm for M3 and 16 mm for M2, longer than every screw here). **Length is measured from under the head, except flat (countersunk) heads, where it is overall length** (McMaster's rule; ISO). Head sizes: from the McMaster table snippet where one was seen; otherwise the ISO maximum for that size, marked "ISO".

Black finish: McMaster's black-oxide alloy steel (class 12.9 SHCS, 10.9 flat heads) is black but only "mildly corrosion resistant in dry environments" (McMaster). Next to a cooking pan with steam it **will rust** (est.). So: **stainless 18-8 wherever a screw is wet or hot; black-oxide only inside dry, hidden places.** McMaster also sells black stainless (black-oxide 18-8) screws in some sizes: not searched today (UNCONFIRMED); worth a look for the few screws that must be black and may see steam.

### 2.1 M3 socket head cap screw, ISO 4762 / DIN 912. Head 5.5 x 3.0 (ISO max), key 2.5

| Length | 18-8 stainless | How confirmed | Black-oxide alloy steel 12.9 | How confirmed |
|---|---|---|---|---|
| 5 | 91292A110 | reseller (IBS Electronics) | UNCONFIRMED | |
| 6 | **91292A111** | reseller (IBS) | **91290A111** | reseller cross-ref (SKDIN) |
| 8 | **91292A112** (USD 5.92 / 100, old price) | McMaster printout (Carnegie Science PDF) + IBS | **91290A113** (100 pk) | McMaster product title (snippet) + Zoro BSC Preferred |
| 10 | **91292A113** | resellers (OneMonroe, Serendipity) | **91290A115** (class 12.9, 2.5 mm drive, DIN 912 / ISO 4762) | McMaster product page (snippet) |
| 12 | 91292A114 | eBay lot only: UNCONFIRMED | 91290A117 | reseller cross-ref (SKDIN) |
| 16 | UNCONFIRMED | | UNCONFIRMED | |

### 2.2 M3 low-profile socket head, DIN 7984, 18-8. Head **5.5 x 2.0**, key **2.0**

| Length | Part | How confirmed |
|---|---|---|
| 6 | **92855A307** | McMaster product title (snippet) + SKDIN ("M3 x 6 mm DIN 7984"), head 5.5 dia x 2.0 high (Olander: 1.86 to 2.00) |
| 8 | **92855A309** | McMaster snippet + SKDIN ("M3 x 8 mm DIN 7984"), head 5.5 x 2.0 |

### 2.3 M3 flat head (countersunk) hex drive, ISO 10642 / DIN 7991, 90 deg. Head **6.0 dia x 1.7** (McMaster table), key **2.0**

| Length (overall) | 18-8 stainless | Pack | How confirmed | Black-oxide alloy steel 10.9 | How confirmed |
|---|---|---|---|---|---|
| 4 | 92125A127 | 50 | McMaster ISO 10642 table (snippet) | | |
| 6 | **92125A126** | 100 | McMaster ISO 10642 table (snippet) + SKDIN | UNCONFIRMED | |
| 8 | **92125A128** | 100 | McMaster ISO 10642 table (snippet) | **91294A128** | reseller cross-ref (SKDIN) |
| 10 | **92125A130** | 100 | reseller | **91294A130** (2 mm hex, class 10.9) | reseller cross-ref (SKDIN) |
| 12 | **92125A132** | 100, about USD 3.10 | McMaster table + Lily Bearing (6 mm head, 1.7 high, 2 mm hex) | UNCONFIRMED | |

Note for the model: fits.py carries the M3 countersunk head as 5.81 (largest real head). McMaster's table says **6.0**: the model should use 6.0 x 1.7 for these parts, and the countersink in the part 6.3 dia (est. +0.3).

### 2.4 M3 button head hex drive, ISO 7380, 18-8. Head **5.7 x 1.65** (McMaster table), key **2.0**

| Length | Part | Pack | How confirmed |
|---|---|---|---|
| 4 | 92095A471 | | reseller cross-ref |
| 5 | **92095A177** | 100 | McMaster ISO 7380 table (snippet: "5, 5.7, 1.65, fully threaded, 70,000 psi, ISO 7380, 100") |
| 6 | **92095A179** | | McMaster title (snippet) + IBS + SKDIN (2 mm hex, head 5.7) |
| 8 | **92095A181** | | reseller (IBS) |
| 10 | **92095A182** | 100 | McMaster ISO 7380 table (snippet) |
| 12 | 92095A183 | | cross-reference listing only: UNCONFIRMED |
| black-oxide M3 x 8 | 91239A113 | | reseller cross-ref (Fastener Superstore): UNCONFIRMED |

### 2.5 M2 screws

| Screw | Part | Head (dia x height), key | How confirmed |
|---|---|---|---|
| M2 x 6 flat head hex drive, 18-8, DIN 7991 / ISO 10642 form, 90 deg | **92125A052** | **4.0 x 1.2, key 1.3** | reseller cross-ref (SKDIN: "equivalent to mcmaster 92125A052") |
| M2 x 3, x 4, x 5, x 8 flat head hex drive, 18-8 | **not found: UNCONFIRMED** (same 92125A family; open the McMaster page "18-8 Stainless Steel Hex Drive Flat Head Screws", filter M2 x 0.4) | 4.0 x 1.2, key 1.3 (as above) | |
| M2 x 6 socket head cap, 18-8, ISO 4762 | **91292A831** | 3.8 x 2.0, key 1.5 (ISO) | reseller cross-ref (SKDIN, Olander) |
| M2 x 8 socket head cap, 18-8 | 91292A832 | | Olander cross-ref only (it says "knurled head": UNCONFIRMED) |
| M2 x 10 socket head cap, 18-8 | 91292A833 | 3.8 dia | SKDIN |
| M2 x 20 socket head cap, 18-8 | 91292A013 | | Zoro BSC Preferred (not needed; shows the family covers M2) |
| M2 x 4, x 5 socket head cap | **not found: UNCONFIRMED** | | |
| M2 button or pan head 4, 5, 6 | **not found** as hex drive. Found: 91200A102 M2 x 6 slotted pan head 18-8; 94017A102 M2 x 5 Phillips cheese head; 90910A920 M2 x 4 Torx button head 18-8 (McMaster titles in snippets) | | not proposed (Torx needs a T6 driver) |

**The M2 x 3 countersunk motor screws (purchase line 6 today) are the weak point.** No McMaster M2 x 3 flat head was found. If McMaster has none, the motor screws stay with Accu (brief 10.18 item 4 wants one supplier: the lead must rule on this one exception) or the motor's own supplied screws are used.

### 2.6 M3 x 6 dog-point (extended tip) set screw, 18-8, ISO 4028 / DIN 915

McMaster calls these "extended-tip set screws (also known as half-dog point)" and lists M3 x 0.5 on its DIN 915 page, but the row with the part number was garbled in the snippet: **part number UNCONFIRMED.** Dimensions as in fits.py (ISO 4028, standard table not re-opened): dog dia 1.75 to 2.0, dog length 1.5 to 1.75 (fits.py), key **1.5**. Alternate: Accu SSD-M3-6-A2 (purchase line 6 today), Bolt Depot "metric set screws, Allen, dog point, 18-8, 3 mm x 0.5 mm".

### 2.7 Washers and shims (18-8)

| Item | Part | Size (ID x OD x t) | How confirmed |
|---|---|---|---|
| M3 flat washer, DIN 125 / ISO 7089 | **93475A210** (100 pk) | 3.2 x 7.0 x 0.4 to 0.6 | McMaster table (snippet); "18-8, DIN 125 / ISO 7089" read from a second table row of the same size (est.) |
| M3 small washer, ISO 7092 | UNCONFIRMED | 3.2 x 6.0 x 0.5 (ISO) | |
| M2 washer, general purpose, 18-8 | **98689A110** | 2.2 x 4.5 (ISO 7092 size) | McMaster snippet |
| M2 washer ISO 7089, 18-8 | UNCONFIRMED number | 2.2 x 5.0 x 0.2 to 0.4 | McMaster table row (snippet) |
| M2 shim washers 0.1 / 0.2 / 0.3 | **not found at McMaster: UNCONFIRMED.** DIN 988 itself starts at 3 mm bore, so "DIN 988 M2" shims are maker's sizes (2 x 4 or 2 x 5). | | Use the M2 washer 98689A110 (about 0.3 thick, est.) as the one shim if the wheel rubs; keep the eBay / Accu shim set as the alternate |

## 3. Detent and spring hardware for the twist-lock

**Ball-nose spring plungers (McMaster):**

| Part | Type | Body | Ball | Force | How confirmed |
|---|---|---|---|---|---|
| **85015A46** | threaded M4 x 0.7, 18-8 stainless, slotted | **9 mm long** | UNCONFIRMED (snippet row "0.8, 2.5, 0.9, 2.3" unlabelled) | **9 lbf = 40 N** compressed nose force (column read, est.) | McMaster M4 plunger table (snippet) |
| 8262A27 | press-fit, ball nose | 6 mm body (column read, est.) | 1.5 mm nose (est.) | UNCONFIRMED | McMaster category snippet, garbled: UNCONFIRMED |
| "Sealing press-fit ball-nose spring plungers" | press-fit, 18-8 nose and body, "for unthreaded holes in soft material such as wood, plastic, and aluminum"; drill slightly under body size | | | | McMaster category text (snippet); numbers not seen |
| M3 threaded, M5 threaded | McMaster lists stainless ball-nose plungers in M3 and M5 | | | | **numbers not found: UNCONFIRMED** |

McMaster's force words: **extended nose force** = force to start pushing the ball in; **compressed nose force** = force to push it flush.

**A plunger 9 mm long does not fit a 6 mm x 6 mm space.** If the twist-lock definition keeps that space, use a short compression spring under a 3 mm or 4 mm stainless ball (est. design, to be bought by specification, part numbers UNCONFIRMED):

- Spec: stainless 302 or music wire, OD 5.0, wire 0.9, 3 active coils (5 total), free length 6.0, solid length 4.5.
- My calculation (G = 79 GPa, mean dia 4.1): rate k = G d^4 / (8 D^3 n) = 79,000 x 0.656 / (8 x 68.9 x 3) = **31 N/mm**. Force = k x compression: **25 N at 0.8 mm, 40 N at 1.3 mm, 47 N at solid (1.5 mm)**. Shear stress at 40 N with the Wahl factor (C = 4.6, Kw = 1.34): 8 F D / (pi d^3) x Kw = **770 MPa** (music wire allows about 990 MPa at that size, est.; stainless 302 about 800: marginal, use music wire or check the maker's table).
- So the range **25 to 40 N needs 0.8 to 1.3 mm of compression** inside 6 mm of length: it fits, with 0.2 mm before solid. A wave spring of 6 mm OD would give a flatter curve but no McMaster number was looked up (UNCONFIRMED).

## 4. Hex keys

| Screw | Key |
|---|---|
| M3 socket head cap (ISO 4762) | **2.5** |
| M3 low-profile socket head (DIN 7984) | **2.0** |
| M3 flat head (ISO 10642) | **2.0** |
| M3 button head (ISO 7380) | **2.0** |
| M3 dog-point set screw (ISO 4028) | **1.5** |
| M2 socket head cap (ISO 4762) | **1.5** |
| M2 flat head (92125A052) | **1.3** |
| M4 spring plunger 85015A46 | slotted (flat screwdriver) |

The founder's assumed set (1.3, 1.5, 2.0, 2.5) **covers every screw above.** 1.3 mm keys are uncommon in cheap sets: the founder should check that the set really has 1.3 (it is the size printed on the key) before ordering M2 countersunk screws.

## 5. Recommended family (fewest different screws)

The aim of brief 10.18 item 5: as few different fasteners as possible, black where one could be glimpsed, stainless where wet or hot.

- **(a) M3 into heat-set inserts in 4 to 6 mm nylon bosses:** insert **94459A130** (M3 x 4.3, straight, 4.0 hole, 50 pk, USD 10.91). Screw: **M3 x 8 socket head 18-8, 91292A112** where hidden and away from view, or **M3 x 8 flat head 92125A128** where the head must sit flush. An 8 mm screw through a 3.5 mm part goes 4.5 mm deep: it fills the 4.3 mm insert and ends 0.2 below it, inside the 5.0 mm hole (0.5 mm left); change the length only where the stack needs it.
- **(b) M3 countersunk from below into blind threads in aluminium, 6 mm engagement** (the twelve rim screws, brief 10.18 item 2): **M3 x 10 flat head 18-8, 92125A130** (head 6.0 x 1.7, key 2.0). 10 mm overall = 1.7 head + seat ring + 6 mm thread: if the seat ring under the head is thicker than 2.3 mm, step to **92125A132 (x 12)**. Stainless, because the rim sees steam and the pan silicone covers the heads.
- **(c) M2 for a 1.0 mm circuit board on nylon posts with inserts:** insert **94459A120** (M2 x 4.0, hole 3.3). A flat head needs a countersink and a 1.0 mm board cannot take one, so the board screw is the **M2 x 6 socket head 91292A831** (head 3.8 x 2.0, key 1.5), or the M2 x 4 socket head if the post is short (number UNCONFIRMED).
- **(d) M2 motor screws, 3 mm, countersunk:** no McMaster number found; keep Accu M2 x 3 DIN 7991 A2 (purchase line 6 today) or the motor's own screws until the lead rules. UNCONFIRMED.
- **(e) Hidden black screws where one could be glimpsed** (drum deck underside, inside the hub, under the head): **M3 x 8 black-oxide socket head 91290A113** and **M3 x 8 black-oxide flat head 91294A128**. Only where it stays dry; anywhere steam reaches, use the 18-8 part and make sure it cannot be seen instead.

That is **6 to 7 different screws** (M3 x 8 SHCS, M3 x 8 FHCS, M3 x 10 FHCS, M2 x 6 SHCS, M2 x 3 FHCS, plus one black-oxide M3 x 8) and **2 inserts**, against 11 kinds today.

## 6. What the lead must rule on

1. M3 insert: straight **94459A130** (proposed) or tapered 94180A331 (needs about 8.4 mm bosses). The hole sizes of both must be read off the McMaster drawing before the model is final.
2. One supplier rule vs. the M2 x 3 countersunk motor screw (not found at McMaster) and the M3 dog-point set screw (number not confirmed).
3. Black-oxide steel rusts near steam: accept it only in dry hidden places, or search McMaster's black stainless.
4. The twist-lock preload: an M4 plunger is 9 mm long; a 6 x 6 mm space needs the spring-and-ball design of section 3.
5. Every UNCONFIRMED number in the csv is opened on mcmaster.com by whoever places the order.
