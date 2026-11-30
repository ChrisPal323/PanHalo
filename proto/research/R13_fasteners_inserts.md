# R13 Fasteners and heat-set inserts (redesign round r4, brief 10.18)

Status: UNFINISHED while this line is here. Sections 1 done; 2 to 5 follow.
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
