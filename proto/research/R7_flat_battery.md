# R7: The flat battery pack for the low grip head

Date: 28 November 2026. Status: complete (30 of 30 web searches used; pages could not be opened, only search-result text was read).

What this answers: `proto/PROTO_BRIEF.md` section 10.2 item 3 and the head stack of 10.3. The 18650 pack of R2 (19.5 mm thick, 71 mm long) is replaced by a flat pack lying on the head's floor under the main board, inside a round head of 80 mm outside / 77 mm inside diameter.

Files:
- this report;
- `R7_battery_candidates.csv`: every pack looked at, with sizes, ratings, verdict and sources;
- `R7_battery_fit.py`: the fit, space, current and runtime arithmetic (it writes the CSV); output in `R7_battery_fit.out`;
- `R7_search_log.txt`: what each of the 30 searches returned.

How facts are tagged: **[web: site]** seen in a search result on 28 November; **[report: file]** from an earlier project report; **[recalled]** general knowledge, not confirmed here, so it is on the founder's check list; **[est]** worked out here (the script shows how).

---

## In plain words

1. **Buy: US Electronics USE-104060-3K-PCBJST, from Zoro (about $27).** It is a 3,000 mAh flat lithium-polymer pack with its own protection board and a JST PH 2-pin plug. Its maker's data sheet gives at most **62.0 x 40.5 x 10.0 mm** and about 55 g. It is the only pack of the right size I found with a full maker's data sheet on a US distributor's site.
2. **Do not buy it at DigiKey.** It costs $14.95 there, but it is a "marketplace" item with a **$350 flat shipping fee**.
3. **It fits the head.** Its corners sit 1.5 mm inside the 77 mm wall. The head stack in the brief does not change: 12.0 mm from the floor to the board's underside holds a 0.5 mm pad, the 10.0 mm pack and 1.5 mm for swelling. Jauch says a charged polymer cell can take up to 15 % more space, and 1.5 mm is 15 % of 10.0 mm.
4. **It has two weak points on paper.**
   - Its sheet rates it for discharge only up to **55 C, not 60 C**. The firmware must stop at 55 C. If the cell really reaches 58 C in a long induction cook, the lid will stop. Keeping the cell cooler (pad, foil, nothing hot under it) now matters more.
   - Its **maximum continuous current** could not be read from the search text. One reading was 0.5 C, which is 1.5 A; High needs about 2 A. Its protection board also trips "between 2 A and 5 A". Until you have read that line on the sheet, High should be held to 1.5 A from the battery, which is about 5 W instead of 6.5 W.
5. **Buy one pack now and measure it before the head CAD is frozen.** The pack ships in days, while the JLC parts take weeks. The one size that matters is the length with the protection board: it must be **63.1 mm or less**, or the corners come within 1 mm of the wall.
6. **Runtime with this pack:** about **2.1 h at Medium**, 3.5 h at Low and 1.2 h at High. That is about **8.5 cooks of 15 minutes at Medium** on 70 % of the rated capacity.
7. **Two alternates fit the same pocket**, but I saw no data sheet for either:
   - an 8 mm thick, 2,500 mAh "804060" pack (40 x 62 mm). It would let the head be about 2 mm lower, at 17 % less capacity.
   - a shorter 2,500 mAh "104050" pack (40 x 50 mm plus its board). It frees about 10 mm at one end for parts.
8. **No flat pack rated above 60 C can be bought in small numbers.** Chinese makers (Motoma, Plus Power) advertise 85 C polymer cells as custom orders only. Grepow showed only low-temperature lines.
9. **Safer builds cost capacity.** A rigid aluminium-can cell of this size (Panasonic NCA103450) holds 2,270 to 2,350 mAh and comes without protection or plug. Flat lithium iron phosphate cells hold 1,300 to 2,000 mAh in the wrong shapes, and the head board's charger cannot charge them. Neither is for P1.
10. **The plug's polarity has no standard.** Adafruit, SparkFun and Particle use one wiring; many Amazon packs use the reverse. Check every pack with a meter before it goes near the board. If it is reversed, the two contacts can be swapped in the plug without soldering. The board should keep its reverse-polarity protection.
11. **Shipping:** a loose lithium battery travels by ground only in the US (USPS surface mail, UPS or FedEx Ground). By air it must be at 30 % charge or less and on cargo aircraft only.

---

## 1. The duty (what the pack must do)

| Requirement | Value | From |
|---|---|---|
| Thickness | 10.5 mm or less including its allowed new-cell swelling | [report: brief 10.2, 10.3; task] |
| Footprint | inside the 77 mm circle with 1 mm spare, including the protection board and the lead exit; "about 40 x 62" | [report: brief 10.3; task] |
| Cell | one cell, 3.6 to 3.85 V nominal, 2,500 mAh or more, 3,000 mAh wanted | [task] |
| Protection and plug | own protection (over-charge, over-discharge, over-current, short), factory leads with a plug | [report: brief 10.2] |
| Current | 2.0 A continuous (about 6.5 W at 3.3 V), brief peaks 2.5 A; firmware holds the battery current at or under the plug's rating | [report: brief 10.2; task] |
| Temperature | head 45 to 58 C in long induction cooks; firmware stop 60 C; charge only 5 to 43 C | [report: brief 10.2, 10.5; task] |
| Charge | from the head board's TI BQ24075 at 4.2 V: 0.89 A on a wall charger, about 0.41 A from a computer port | [report: `proto/pcb/head_board/DESIGN.md` section on charger settings] |

**What the duty means in amps** [est, `R7_battery_fit.py`]:

| Setting | Power | at 3.7 V | at 3.3 V | at 3.0 V (empty) |
|---|---|---|---|---|
| Low | 2.2 W | 0.59 A | 0.67 A | 0.73 A |
| Medium | 3.6 W | 0.97 A | 1.09 A | 1.20 A |
| High | 6.5 W | 1.76 A | 1.97 A | 2.17 A |

Two amps is 0.67 C for a 3,000 mAh pack and 0.80 C for a 2,500 mAh pack. A pack rated 1 C continuous carries it. A pack rated 0.5 C does not.

---

## 2. The market in this size, and why a 40 mm wide pack

### 2.1 What fits a 77 mm circle

The corners of a rectangle L x W are at radius ½·√(L² + W²). With 1 mm spare, that radius must be 37.5 mm or less.
- At 40.5 mm wide, the pack may be at most **63.1 mm long including its board**.
- At 50 mm wide it may be at most 56 mm long.
- A 50 x 60 mm pack has its corners at r 39.05. It needs a head of at least 80.1 mm inside, so it cannot fit the 80 mm head.

**The width also sets the room for the board's tall parts.** Brief 10.3 hangs the ESP32 module, inductors, connectors and USB-C socket from the board's underside in the two D-shaped spaces beside the pack. The depth of each D (wall to pocket rib, with 0.5 mm clearance each side) is [est]:

| Pack width | Pocket width | Depth of each D-space | Length of its straight side |
|---|---|---|---|
| 40.5 | 41.5 | **17.8 mm** | 64.9 mm |
| 50.5 | 51.5 | 12.8 mm | 57.2 mm |

A 50 mm wide pack takes 5 mm out of each D. That is why a 40 mm wide pack is preferred even where a square one would fit the circle.

### 2.2 Packs looked at

Sizes are the largest the source gives. "Fits" means the corners are 1 mm or more from the 77 mm wall and the lead zone is 0.5 mm or more from it. Full data is in `R7_battery_candidates.csv`.

| Id | Pack | Capacity | L x W x T (mm) | Fits 77 mm? | Data sheet | Verdict |
|---|---|---|---|---|---|---|
| B7-1 | **US Electronics USE-104060-3K-PCBJST** | 3,000 typ / 2,950 min | 62.0 x 40.5 x 10.0 max | yes, 1.47 mm spare | yes (maker's, on DigiKey) | **First choice**, with two conditions (section 3.3) |
| B7-2 | YDL 804060 with PCM, PH2.0 | 2,500 | 62 x 40 x 8, including PCM | yes, 1.61 | not seen | Alternate 1 |
| B7-3 | 104050 with PCM, PH2.0 (OpenELAB, UNIT Electronics) | 2,500 | cell 50 x 40 x 10; about 54 with PCM [est] | yes, 4.75 | not seen | Alternate 2 |
| B7-4 | 105050 with PCM (DTP and others) | 3,000 | 52 x 50.5 x 10.2 max | yes, 2.26 | maker pages only | Possible, not recommended (narrow D-spaces; marketplace only) |
| B7-R1 | Adafruit 328 | 2,500 | 60 x 50 x 7.3 (Adafruit); 61 x 47 x 6.7 (Verical); 65 x 51 x 8 (Abra) | **no** (needs 80 to 85 inside) | Verical copy | Rejected: footprint |
| B7-R2 | PiShop.us 755060 | 3,000 | 60 x 50 x 7.5 cell | **no** | not seen | Rejected: footprint |
| - | Jauch LP675365JU | 3,000 typ / 2,800 min | 65 x 53 x 6.7 cell | **no** | yes (Jauch) | Rejected: footprint |
| - | EEMB LP104567 | 3,500 | 69 x 45.5 x 10.5 | **no** (corners at r 41.3) | listing | Rejected: footprint |
| - | Kiwi Electronics 2,500 mAh | 2,500 | 62.5 x 50.5 x 8.1 | **no** | listing | Rejected: footprint |
| - | Tenergy 6050100 (UL) | 3,000 | 100 x 50 x 6 | **no** | yes (Tenergy) | Rejected: length |
| B7-R3 | Jauch LP103450JH+PCM+PTC+2 WIRES 70MM | 1,920 | 103450 class, about 54 x 34.5 x 10.5 | yes | yes (Jauch, DigiKey) | Rejected: capacity, bare wires; the documented fall-back (8.3) |
| B7-R4 | Panasonic NCA103450 (aluminium can) | 2,350 typ / 2,270 min | 48.75 x 33.8 x 10.5 bare cell | yes | Panasonic page | Rejected: capacity, no protection or plug (8.1) |

Sources: B7-1 [web: DigiKey listing and DigiKey-hosted sheet, Zoro, Octopart]; B7-2 [web: ydlbattery.com]; B7-3 [web: openelab.com, uelectronics.com]; B7-4 [web: dtpbattery on made-in-china, ufinebattery, ecocell.com.au]; Adafruit 328 [web: adafruit.com, Verical, Abra, Mouser, Jameco]; PiShop [web: pishop.us]; Jauch [web: Jauch and Farnell sheets, DigiKey]; EEMB [web: amazon.se listing]; Kiwi [web: kiwi-electronics.com]; Tenergy [web: tenergy.com]; Panasonic [web: energy.panasonic.com].

**Plainly:** about 40 x 60 x 10 mm and 3,000 mAh is a common size (the "104060" cell). But only one pack of it, B7-1, comes with a full maker's data sheet from a US electronics distributor. Jauch, Renata, Cellevia, Ultralife and EEMB showed nothing of this size with a plug in my searches. Every other 104060, 804060, 104050 or 105050 pack seen is a maker-shop or marketplace item. Their stated ratings vary widely: maximum continuous discharge from 0.4 C to 3 C, cut-off 2.75 or 3.0 V, plug 2-pin or 3-pin [web: S3, S8, S16, S24 in the search log].

---

## 3. First choice: USE-104060-3K-PCBJST

### 3.1 Data (for the CAD and the board)

| Item | Value | Source |
|---|---|---|
| Maker / seller | US Electronics Inc. The data sheet may come from its cell maker, Shenzhen Hysincere: one search summary said so, another did not | [web: DigiKey-hosted sheet]; maker link UNCONFIRMED |
| Data sheet | https://media.digikey.com/pdf/Data%20Sheets/US%20Electronics%20PDFs/USE-104060-3KPCBJST.pdf (also on mm.digikey.com) | [web] |
| Chemistry, cell | lithium-ion polymer, one cell, 104060 size | [web] |
| Capacity | 3,000 mAh typical, 2,950 mAh minimum (0.2 C) | [web: sheet] |
| Voltage | 3.7 V nominal; charge to 4.20 ± 0.03 V. **Not a 4.35 V type**: right for the BQ24075 | [web: sheet] |
| **Length x width x thickness** | **62.0 x 40.5 x 10.0 mm**, given as maxima on the sheet; DigiKey's listing gives the same (2.44 x 1.59 x 0.39 in) | [web: sheet, DigiKey]. Zoro's "100x40x60 package" is a misprint [web: Zoro] |
| What the 62.0 includes | **UNCONFIRMED** whether it includes the folded protection board. Other makers give the same class as 10.2 x 40.5 x 62 max or 10 x 40 x 61; YDL's 804060 is 62 mm including its board | [web: S3, S15, S24] |
| Tolerance | Only maxima seen. For the CAD: L 62.0 (+0 / -1.0), W 40.5 (+0 / -1.0), T 10.0 (+0 / -0.5) as delivered | [est] from the spread between sources |
| Swelling | Growth over life not seen on the sheet. Jauch: a fully charged polymer cell can take up to 15 % more space, so design 10.0 growing to 11.5 mm | [web: jauch.com blog] |
| Mass | about 55 g (the 18650 pack was about 52 g) | [web: sheet]; [report: R2] |
| Protection board | "G3J + 8205 x 2" (a protection chip and two dual MOSFETs). Protects against over-charge, over-discharge, over-current and short circuit | [web: sheet] |
| Trip values (typical, 25 C) | over-charge 4.28 V (release 4.08 V); over-discharge 3.0 V (release 3.0 V); **over-current detect 0.08 V, trip 2 A to 5 A**, delay 9 ms; short-circuit delay 320 µs | [web: sheet] |
| Over-temperature | Zoro's text claims "over temperature" protection. The sheet's board has no thermistor listed, and the pack has two wires. Treat it as **no** over-temperature protection; the head board's probes do that job | [web: Zoro, sheet]; [report: DESIGN.md TH1 and cell probe] |
| Where the board sits, where the leads leave | Not seen. These packs usually have the board folded on the tab end (one 40.5 mm edge), with the leads leaving that end | [recalled] UNCONFIRMED |
| Leads | red and black, **26 AWG, about 153 mm** | [web: sheet] |
| Plug | **JST PH 2-pin** (JST-PH-2P; housing PHR-2, about 5.9 x 4.5 x 6.0 mm) | [web: sheet] for the type; [recalled] for the housing name and size |
| **Polarity** | The sheet gives red and black leads; red is + by the usual colour code. **Which PH pin carries red is not stated** in what was seen. Measure it (section 11) | [web: sheet]; pin position UNCONFIRMED |
| Charge rating | standard 0.2 C = 600 mA, constant current to 4.20 V, then constant voltage to 0.02 C; fast charge 0.5 C = 1,500 mA | [web: sheet] |
| Discharge rating | standard 0.2 C = 600 mA to 3.0 V. **Maximum continuous: the line is on the sheet but its value was not legible** (one reading: "0.5 C", about 1.5 A). DigiKey's "discharge rate 600 mA" is only the standard rate | [web: sheet, DigiKey]; maximum UNCONFIRMED |
| Charge temperature | 0 to 45 C | [web: sheet] |
| **Discharge temperature** | **-10 to 55 C** | [web: sheet] |
| Price | **$26.85 at Zoro** (item G322842637). DigiKey (3544-USE-104060-3K-PCBJST-ND): $14.95 for 1, $13.65 at 100, but a **marketplace item, shipped by US Electronics in about 3 days, with a $350.00 flat shipping fee** and a limit of one order per 30 days. Shijiaic $14.20; Dasenic $29.90 | [web: snapshots, dates not shown] |
| Stock | DigiKey about 1,315 and Dasenic 2,410 in the result text; another distributor 466 | [web]; **stock on the day UNCONFIRMED** |
| Links | https://www.zoro.com/us-electronics-3000-mah-li-po-battery-use-104060-3k-pcbjst/i/G322842637/ ; https://www.digikey.com/en/products/detail/us-electronics-inc/USE-104060-3K-PCBJST/15781481 | [web] |

### 3.2 How it fits [est, `R7_battery_fit.py`]

- **Corners:** centred in the head, the 62.0 x 40.5 corners are at r 37.03, which is **1.47 mm** inside the 77 mm wall.
- **Lead zone:** 5 mm beyond the board end, within ±8 mm of the centre line, it reaches r 36.88, which is 1.62 mm from the wall.
- **Worst case:** if the delivered pack is 65 mm long (62 plus a board not included in the 62), its corners come to 0.21 mm from the wall. It would not fit with 1 mm spare. **The longest pack that fits at 40.5 mm wide is 63.1 mm.** This is why one pack should be bought and measured before the head CAD is frozen.
- **Height:** the brief's stack is floor 1.5 + pad 0.5 + cell 10.5 + swelling 1.0 + board 1.0. It becomes 1.5 + **0.5 pad + 10.0 pack + 1.5 room to grow** + 1.0. That is the same 13.5 mm from the head's underside to the board's underside (board underside at z 50.5), so **no height change**. The half millimetre the brief allowed beyond 10.0 mm becomes growth room: 1.5 mm is 15 % of 10.0 mm, Jauch's figure.
- **Leads:** two 153 mm leads of 26 AWG have about 41 mΩ (82 mV and 0.16 W at 2.0 A). That is negligible, but about 100 mm of slack must be folded in a D-space [est; 26 AWG 133.9 mΩ/m, recalled].

### 3.3 Where it falls short, and what follows

1. **Discharge rated to 55 C, not 60 C** [web: sheet].
   - P1's firmware limits follow the bought cell [report: brief 3.4]. So the **stop becomes 55 C**, and the "step Low up to Medium" point drops from 55 C to about 50 C.
   - The brief expects the head at 45 to 58 C in long induction cooks [task]. If the cell itself reaches 55 C, the lid stops.
   - This makes the 0.5 mm insulating pad, the bright foil on the floor and the dummy-cell heat test (rule S1) decisive [report: brief 10.2, 10.3].
   - The packs that claim 60 C give only 2 C more margin, with weaker documentation (section 7).
2. **Maximum continuous discharge not confirmed.**
   - If the sheet says 0.5 C (1.5 A), High cannot draw 2.0 A. It is then limited to about 5.6 W at 3.7 V and 4.9 W at 3.3 V [est].
   - If it says 1 C (3.0 A), the duty is met.
   - **Until the founder reads that line, the firmware should cap the battery current at 1.5 A.**
3. **Over-current trip "2 A to 5 A".** A pack at the low end of that spread would cut out at High.
   - Two 8205-type MOSFETs in parallel and a 0.08 V threshold suggest a trip of about 3 to 4 A at room temperature [est from typical 8205 on-resistance, recalled].
   - The trip falls as the MOSFETs warm, because their resistance rises [recalled].
   - The bench test in section 11 (step 9) checks for cut-outs at High.
4. **Plug rating.** JST rates the PH contact at **2 A with 24 AWG wire**, -25 to +85 C including its own heating [web: JST PH sheet copies at SparkFun and RS]. This pack uses 26 AWG [web], for which no rating was found. Brief peaks of 2.5 A exceed the plug's rating. Keep **2.0 A as the absolute top**, with soft-start so the motor's start does not spike the battery current.
5. **Charging is fine.**
   - 0.89 A is 0.30 C, inside the sheet's 0.5 C fast charge [web], and takes about 3.9 h [est].
   - 0.41 A is 0.14 C and takes about 8.4 h [est]. That is inside the board's 9.1 h safety timer [report: DESIGN.md].
   - The board's hardware window of 3.5 to 47 C, narrowed by the firmware to 5 to 43 C [report: DESIGN.md], sits inside the pack's 0 to 45 C [web].
6. **Low-voltage cut.** The pack's board cuts off at 3.0 V [web]. The firmware should stop the fan at about 3.3 V under load, so that the pack's protection never trips in normal use. After an over-discharge trip, these protection boards usually need a charger connected to reset [recalled].

### 3.4 What each seller states about polarity (JST PH 2-pin)

| Seller or source | What it states | Source |
|---|---|---|
| US Electronics (B7-1) | red and black leads; pin position not stated in what was seen | [web: sheet] |
| Adafruit, SparkFun, Particle | all three use the same polarity on JST PH | [web: DigiKey and Particle forums] |
| Soldered | red +, black -, and warns that its wiring is the opposite of some other packs with the same plug | [web: docs.soldered.com] |
| EEMB (Amazon listings) | red = +, black = -; "make sure the polarity of the device matches the battery before you buy" | [web: amazon.se, amazon.ca] |
| Many Amazon and RC packs | reversed against the Adafruit / SparkFun layout (red on the other side) | [web: Blues forum, Amazon reviews] |
| RobotShop | found packs where red was NOT + | [web: RobotShop guide] |
| YDL 804060, 104050 sellers | not stated | - |

**Rule:** trust neither the colour nor the pin position; meter every pack at the plug (section 11, check 8).

---

## 4. Alternates that fit the same pocket

### 4.1 Alternate 1: YDL 804060, 2,500 mAh, 8 mm thick (B7-2)

| Item | Value | Source |
|---|---|---|
| Size | **8 x 40 x 62 mm including the protection board** (no tolerance given) | [web: ydlbattery.com] |
| Capacity, voltage | 2,500 mAh, 3.7 V | [web] |
| Protection, plug, leads | PCM fitted; **PH2.0 plug; leads only 50 mm** (gauge not seen) | [web] |
| Charge | 0.2 C standard, 0.5 C maximum: 0.89 A is 0.36 C, fine | [web] |
| Discharge, protection trip, temperatures, mass, price, stock | **not seen** (typical polymer sheets: 1 C, -20 to 60 C) | UNCONFIRMED |
| Polarity | not stated: meter it | - |
| Link | https://ydlbattery.com/products/804060-2500mah-lithium-polymer-battery | [web] |

**Why it is interesting:**
- It is 2 mm thinner. At 0.5 + 8.0 + 15 % growth, it would allow the head to be **about 2.3 mm lower** [est]; the founder asked for lower.
- 2.0 A is 0.8 C for it, which a 1 C cell carries.

**Why it is not first:**
- No data sheet was seen.
- It has 17 % less capacity: Medium 1.8 h, 7.2 cooks.
- Its **50 mm leads may not reach** a connector in a D-space; the CAD must check this.

**In the shared pocket:** put a 2.0 mm closed-cell foam sheet under it (on top of the 0.5 mm pad). Its top then sits where B7-1's does, the 1.5 mm growth room stays, and the floor side, which is the hot side, gets more insulation.

### 4.2 Alternate 2: 104050, 2,500 mAh (B7-3)

| Item | Value | Source |
|---|---|---|
| Size | cell 10 x 40 x 50 mm; with its protection board about 54 mm long, 10.2 thick at most | [web: UNIT Electronics "104050 B1"]; board allowance and maxima [est] UNCONFIRMED |
| Capacity, plug | 2,500 mAh, 3.7 V; JST PH2.0-compatible; cuts out at 3.0 V | [web: uelectronics.com, openelab.com] |
| Leads, discharge, temperatures, trip, price, stock, polarity | not seen | UNCONFIRMED |
| Links | https://openelab.com/products/openelab-104050-2500mah-polymer-lithium-battery ; https://uelectronics.com/producto/bateria-lipo-3-7v-2500mah/ | [web] |

**Why it is interesting:**
- It is about 8 mm shorter, which frees an end strip of the head for parts.
- Its corners are 4.75 mm from the wall.

**Why it is not first:** no data sheet was seen, US stock is unknown, and it has 2,500 mAh.

**In the shared pocket:**
- Fill the far end with a 9 mm foam block, about 9 x 38 x 8 mm, cut to the measured length.
- At 10.2 mm thick it leaves 1.3 mm (13 %) of growth room above it; the soft pad under it makes up the rest.
- Beware: some sellers sell a 104050 with the smaller JST 1.25 mm plug [web: eBay listing]. **Order the PH 2.0 version.**

### 4.3 Possible but not recommended: 105050, 3,000 mAh (B7-4)

- It fits the circle: 52 x 50.5 mm, corners 2.26 mm from the wall [web: DTP105050 max size; est].
- But it narrows both D-spaces to 12.8 mm.
- It is sold only by marketplace and Australian shops, with discharge ratings from 0.4 C to 1 C [web].
- Use it only if the board's underside parts are re-placed to suit.

### 4.4 A second source for the first choice's size

Generic 104060 3,000 mAh packs with PCM and a PH2.0 plug are made by Ufine, FP Battery, Cestpower and others [web]. Their sheets usually give 1 C maximum continuous and discharge -20 to 60 C [web: PKCELL and FP Battery sheets for other sizes]. One gives 10.2 x 40.5 x 62 mm max [web]. Ufine states UL/TÜV certification [web]. US retail stock and sample terms were not seen, so they are UNCONFIRMED. They become the route if B7-1's sheet turns out to say 0.5 C: ask for the full sheet first.

---

## 5. The pocket (numbers for the CAD job)

**One pocket takes B7-1, B7-2 and B7-3:**

| Item | Value |
|---|---|
| Plan, between locating ribs | **63.0 x 41.5 mm** (B7-1's maxima + 0.5 mm per side), centred on the head axis, long axis along x as the 18650 was, protection-board end toward +x as before [report: DESIGN.md "leads leave at the +x end"] |
| Pack as modelled | 62.0 x 40.5 x 10.0 (max), at x -31.0 to +31.0, y -20.25 to +20.25; growth envelope 62.0 x 40.5 x 11.5 |
| Height | **12.0 mm from the floor's top face to the board's underside**: pad 0.5, pack 10.0, room to grow 1.5. Nothing (board, posts, parts, wires) enters the space above the pack |
| Lead zone | x +31.0 to +36.0, y -8 to +8, full height: the leads leave the board end and turn up. 1.62 mm from the wall at its outer corners |
| Corner relief | The pocket's own corners (r 37.72) need not be walls: put the ribs on the sides, not at the corners, so the 77 mm shell stays whole |
| Ribs | at least 3 mm tall, 0.5 mm clear of the pack, top edges rounded R 0.5 or more, no burrs (MJF nylon is rough) [est] |
| D-spaces | each 17.8 mm deep from the 77 mm wall to the rib line, straight side 64.9 mm [est]. The ESP32 module, inductors, USB-C, the battery header and any slack lie here |
| Foam for smaller packs | B7-2: 2.0 mm closed-cell foam sheet under it. B7-3: 9 mm end block at the -x end (opposite the leads) |
| Board-side header | a JST PH 2-pin header on the board's underside in a D-space near +x, e.g. B2B-PH-K-S (vertical, through-hole) or S2B-PH-SM4-TB (side entry, surface-mount) [recalled part names; the board already uses PH for the Hall cable, report: board_interfaces.md] |
| Charger thermistor TH1 | keep it on the board's underside over the pack's centre, as now, reading the air over the pack; the cell probe goes under Kapton tape on the pack's top face at mid-length, as R2 [report: DESIGN.md, R2] |

**Mass:** about 55 g with B7-1, against about 52 g for the 18650 pack [web, report: R2], so the 1,300 g target is not affected.

---

## 6. Runtime

These use 70 % of the **minimum** rated capacity at 3.7 V nominal and the brief's prototype estimates of 2.2 / 3.6 / 6.5 W from the battery [est, `R7_battery_fit.py`]:

| Pack | Usable energy | Low (2.2 W) | Medium (3.6 W) | High (6.5 W) | 15-min cooks at Medium |
|---|---|---|---|---|---|
| **B7-1 USE-104060 (2,950 mAh min)** | 7.64 Wh | **3.5 h** | **2.1 h** | **1.2 h** | **8.5** |
| B7-1 at its typical 3,000 mAh | 7.77 Wh | 3.5 h | 2.2 h | 1.2 h | 8.6 |
| B7-2 / B7-3 (2,500 mAh) | 6.47 Wh | 2.9 h | 1.8 h | 1.0 h | 7.2 |
| Jauch LP103450JH (1,920 mAh) | 4.97 Wh | 2.3 h | 1.4 h | 0.8 h | 5.5 |
| Panasonic NCA103450 (2,270 mAh at 3.6 V) | 5.72 Wh | 2.6 h | 1.6 h | 0.9 h | 6.4 |

- If B7-1 is held to 1.5 A, High runs at about 5 W, and the High runtime becomes about 1.5 h at that lower power.
- The R2 18650 pack gave 1.4 h at a Medium of 6.2 W with the bought blower [report: R2 1.8]. The new figures are better because the flat motor and single board draw less, not because the cell is larger.
- In a warm head the capacity changes little. At 50 to 55 C, ageing is faster: keep the pack at moderate charge when stored [recalled].

---

## 7. Temperatures, and the search for a pack rated above 60 C

| Pack | Charge | Discharge | Source |
|---|---|---|---|
| B7-1 USE-104060 | 0 to 45 C | **-10 to 55 C** | [web: sheet] |
| Typical polymer cell sheets (PKCELL via Adafruit, FP Battery, Jauch LP103450JH) | 0 to 45 C | -20 to 60 C | [web] |
| Grepow standard cell sheet | 10 to 45 C | -20 to 60 C | [web: TI forum copy of a Grepow sheet; Grepow pages] |
| Jauch LP675365JU | bands 0-15 / 15-45 / 45-50 C (reduced current at the ends) | not seen | [web: Jauch sheet] |
| DNK Power, PKNergy 2,000 mAh pouch cells | - | -20 to 65 C | [web] |
| ept-battery "high temperature lamp" pouch cell | - | -10 to 55 C | [web] |

**Flat cells rated above 60 C:**
- **Motoma** advertises a rectangular lithium-polymer cell with a "work temperature range -20 to 85 C" and a high-temperature electrolyte (stored at 85 C for 4 h without damage) [web: motoma.com, directindustry].
- **Plus Power** lists a 3.7 V 2,000 mAh "high temperature" polymer cell. Its own page gives both 10 to 75 C and -45 to +85 C [web: pluspowerco.com]; it is inconsistent.
- **Xuanli** sells a "high temperature" 103450 2,000 mAh pack [web]; no rating was seen.
- **Grepow**: only low-temperature lines were found (-40 to 60 C, -50 C). No high-temperature polymer line appeared in two searches [web: grepow.com].
- **Cylindrical cells only:** Ultraxel and CM Batteries sell 85 C lithium-ion as 18650s and packs [web].

**Can one be bought in small numbers?** Not from a US distributor, as far as these searches show. These makers work by enquiry: custom builds, samples on request, minimum orders not stated. None shown was 2,500 mAh or more in this footprint. Getting one for P1 means an enquiry to Motoma or Plus Power, a custom pack with PCM and plug, and weeks of lead time; all of that is UNCONFIRMED.

**Plain consequence:** P1 runs a standard polymer pack, rated 55 C (B7-1) or 60 C (generic). The brief's rules (stop at the rated maximum, charge only 5 to 43 C, the dummy-cell test before a live cell goes near a hot pan) carry the safety [report: brief 10.2]. The gas-head reserve of a taller head with a heat-storing layer [report: brief 10.6] stays the way to more margin.

---

## 8. Safer chemistries and constructions (shorter)

### 8.1 Rigid aluminium-can prismatic cells (103450 class)

- **Panasonic NCA103450:** 10.5 x 33.8 x 48.75 mm maximum (without tube, with bottom lead plate), 2,270 mAh minimum / 2,350 typical, aluminium-alloy can [web: energy.panasonic.com]. Panasonic also lists UF103450PN and CGA103450A [web]. Maxell ICP103450AHR is another Japanese cell of this size [web: endless-sphere test].
- **Why safer:** a rigid can with a rupture vent; it bulges far less than a pouch [report: K08 table, "better than a pouch, weaker than a steel cylinder"].
- **Against it for P1:**
  - It holds 2,270 mAh minimum: 9 % under the 2,500 mAh floor and 23 % under the first choice, 6.4 cooks.
  - It is sold as a bare cell. A protected pack with leads needs a pack builder, for example a custom pack from BatterySpace (it builds to order, as in R2) or KeepPower (custom prismatic packs) [web]. Their price and lead time are UNCONFIRMED.
  - Most "103450 with PCB and wires" listings are pouch cells, not cans [web].
- **PowerStream** (US) lists prismatic lithium-ion cells [web: powerstream.com/liprism.htm]; whether it supplies one with protection and a plug is UNCONFIRMED.

### 8.2 Flat lithium iron phosphate (LiFePO4)

- EEMB lists LiFePO4 pouch cells: 103560 at 1,300 mAh and 903395 at 2,000 mAh (9 x 33 x 95 mm, too long), with custom sizes on request [web: eemb.com].
- No flat LiFePO4 pack of 2,500 mAh or more in a 40 x 62 x 10 mm envelope was found. At 3.2 V a cell of this size holds about 1,300 to 1,500 mAh [est from the EEMB figures].
- LiFePO4 needs a 3.6 V charge; **the BQ24075 charges to 4.2 V only** [recalled; the board's charger part is in report DESIGN.md]. A LiFePO4 cell would need a different charger, such as the BQ25185 family with a chemistry jumper [report: P03].
- It is the safest lithium chemistry: runaway onset above about 200 C and usually no flame [report: K08], but not for P1.

### 8.3 The documented 60 C fall-back: Jauch LP103450JH+PCM+PTC+2 WIRES 70MM

- 1,920 mAh typical, about 35 g, discharge -20 to 60 C, storage -20 to 25 C [web: Jauch sheet].
- A protection board plus a PTC fuse, and two bare wires of 70 mm. Sold by DigiKey (13540136 / 21725044) [web].
- It has a real maker's sheet and a 60 C rating, but 36 % less capacity than the first choice and no plug. Its bare wires would need a push-in terminal on the board, which brief 10.2 allows for wire ends.
- Keep it as the emergency route if B7-1 disappoints and no generic sheet can be trusted.

---

## 9. How the pack must be held (makers' rules)

1. **Room to grow:** "a fully charged lithium polymer cell can take up to 15 % more space"; "this swelling should definitely be taken into account" in the compartment [web: jauch.com blog]. The pocket gives 1.5 mm over 10.0 mm.
   - **Abuse swelling** goes far beyond that. Its causes are storing or keeping the cell charged at high temperature, and deep discharge [web: Jauch].
   - A pack that has puffed beyond the pocket is retired, not pressed back.
2. **No pressure on the faces:**
   - Too much compression can cause internal fractures and shorts [web: Saint-Gobain]. Nothing (board, posts, parts, top cap, wires) may rest on the pack [report: brief 10.3].
   - The board's 10 N button-press deflection must not reach the pack [report: brief 10.3].
3. **Fixing:**
   - Locate by side ribs, 0.5 mm clear.
   - Lay it on a soft pad. Hold it down with something that spans the pack without pressing, for example a strap or a strip of tape from rib to rib across the two short ends.
   - **Do not glue or double-sided-tape the pouch face to the floor:** taped pouch cells can be torn when removed [web: US patent text]. If tape is used for the prototype, use one small removable foam pad on the floor side only [est].
4. **No sharp edges, no puncture:**
   - Ribs and slots near the pack must be rounded and deburred, and no screw tips may point at it [recalled; makers' usual precautions, UNCONFIRMED in wording].
   - Do not bend the folded protection board or the sealed tab edge.
   - Do not hang the pack by its leads: clip or tie the leads near the board end [recalled].
5. **Distance from heat:**
   - The cell must not be heated by the electronics [report: brief 3.2]. The heat-making parts sit at the board's edge, on the top face, away from the cell [report: brief 10.2].
   - The charger IC is on the top side near the board edge [report: DESIGN.md].
   - The floor carries bright foil and the pad [report: brief 10.3].
6. **Storage:** half charged (about 3.8 V), cool, plug pulled [recalled].

---

## 10. Shipping limits for one pack bought in the US

- **Ground, not air.** USPS takes lithium-ion batteries that are not in equipment, in limited quantities, by surface transport only [web: USPS Publication 52, packaging instruction 9D, pe.usps.com].
  - Batteries installed in or packed with equipment may go by air or surface [web: USPS].
  - A Postal Bulletin revision effective 27 November 2025 changed the small-quantity rules [web: about.usps.com].
- **By air** (UN3480, packing instruction 965), a battery shipped by itself must be:
  - at **30 % state of charge or less** [web: FAA Lithium Battery Shipping Guide 2026, PHMSA];
  - carried on **cargo aircraft only**: forbidden as cargo on passenger aircraft since 2019 [web: PHMSA, Federal Register];
  - labelled with a Class 9 label and the lithium-battery mark [web: FAA].
  - So most sellers ship these packs by ground. Next-day air is unlikely or costly.
- **Size class:** B7-1 holds 3.0 Ah x 3.7 V = 11.1 Wh. That is far under the 20 Wh per cell and 100 Wh per battery thresholds of the small-battery rules [recalled; the 49 CFR 173.185 text was not seen].
- **Alaska, Hawaii, Puerto Rico:** ground service may not exist, so sellers may refuse [recalled].
- **If the founder sends a pack back or on to someone:** ground only, in its original or equivalent packaging, plug insulated, with the lithium-battery mark if the carrier asks [recalled].
- Expect the pack to arrive part-charged [recalled].

---

## 11. What the founder checks when the pack arrives

Tools: a digital multimeter, digital calipers, a kitchen scale, a flat plate (a glass sheet or a steel rule), a 3.3 Ω 5 W resistor or a known load. Charge only in the lithium charging bag [report: R2 tool list]. Record every value.

| # | Check | How | Pass |
|---|---|---|---|
| 1 | Label | read the model number and date code; photograph it | USE-104060-3K-PCBJST (or as ordered) |
| 2 | Look | no puffing, dents, cuts in the pouch, bare copper at the board, or loose leads | none |
| 3 | **Thickness** | lay the pack on the flat plate; caliper jaws flat, light touch, never squeezed; measure the face centre, near the protection board and at the thickest point | **10.0 mm or less** (B7-2: 8.0) |
| 4 | **Width** | across the pouch, including the side seals | **40.5 mm or less** |
| 5 | **Length** | from the far edge to the outermost point of the protection board, tape included | **62.0 mm expected; 63.1 mm is the most that fits**. Between 62.0 and 63.1: tell the CAD job (the pocket ribs move). Over 63.1: do not use; tell the lead |
| 6 | Lead exit | where the leads leave: distance from the nearer long edge to the lead centre, and how far they stick out before bending | within ±8 mm of the centre line, within 5 mm of the end |
| 7 | Lead and plug | lead length (expect about 153 mm), gauge marking on the insulation (expect 26 AWG), plug type (JST PH: 2.0 mm pitch; the JST 1.25 mm is much smaller) | PH 2.0 |
| 8 | **Polarity** | meter on DC volts, red probe into the plug's hole under the red wire, black into the other; then note which side of the plug, looking into it with its latch up, carries + ; compare with the board's header markings | the meter reads **+3.6 to +4.0 V** with red on red. A negative reading means the colours are swapped inside the plug. If the + side does not match the board's header, swap the two contacts: lift each housing latch with a pin and pull the wire out [web: RobotShop and DigiKey Maker.io guides]. No soldering |
| 9 | Load test (bench, before any cook) | after a full charge on the board, run High for 10 min on the bench and watch for a cut-out (the board resets, or the pack reads 0 V until the charger is plugged in); repeat at about 3.5 V | no cut-out. If it cuts out: the protection trips at the low end of its 2 to 5 A spread; tell the lead (the High current limit comes down) |
| 10 | Resistance (optional) | pack voltage open, then with the 3.3 Ω resistor across it for 5 s (about 1.1 A): R = (V open - V load) / I | about 0.25 Ω or less including the cell, protection board, leads and plug [est: cell under 0.12 Ω per a 104060 maker, plus about 0.04 Ω of leads and 0.03 to 0.05 Ω of protection] |
| 11 | Mass | scale | about 55 g |
| 12 | Growth | after the first full charge to 4.2 V, measure thickness again as in 3 | no more than 11.5 mm (10.0 + 15 %); more is a defect |
| 13 | Data sheet | open the DigiKey PDF (link in 3.1) and read: maximum continuous discharge current, maximum discharge temperature, whether 62.0 includes the board, thickness growth over life | write the numbers into the firmware limits (3.3) |

---

## 12. Issues for the lead

1. **Firmware temperature limits for the first choice.**
   - B7-1 is rated to 55 C in discharge, not 60 C. The stop goes to 55 C and the Low-to-Medium step-up to about 50 C.
   - If the head really holds 45 to 58 C at the cell in long induction cooks, the lid will stop. Either the cell must be kept cooler than the head air (pad, foil, floor slots away from it), or a 60 C pack with weaker documentation (4.4) is accepted.
   - The dummy-cell test (rule S1) decides.
2. **Battery current limit.** Hold the battery current at 1.5 A until the sheet's maximum continuous discharge has been read; this costs High about 1.5 W. Keep 2.0 A as the absolute top even if the sheet says 1 C, because:
   - the plug's 2 A rating is for 24 AWG, and this pack has 26 AWG;
   - the protection trip spreads from 2 A to 5 A.
   - Motor start-up needs soft-start so it causes no 2.5 A spikes.
3. **Buy one pack before the head CAD and the board are frozen.** It ships in days.
   - Length with the protection board: 63.1 mm or less fits; 65 mm does not.
   - The pin polarity of the plug fixes the board's header assignment.
4. **Reverse-polarity protection stays on the battery input** of the head board: P-MOSFET style, which still lets charge current flow [recalled practice]. There is no polarity standard for JST PH packs [web], and the founder will one day plug in a replacement pack.
5. **The DigiKey listing is a marketplace item with $350 shipping.** The order list should name Zoro.
6. **Lower head option.** The 8 mm thick 804060 (B7-2) would allow the head about 2.3 mm lower, at 17 % less capacity, with no data sheet seen. The lead decides whether "lower" is worth it. If it is, B7-2's 50 mm leads must reach the header.
7. **Low-voltage cut:** stop the fan at about 3.3 V under load, so that the pack's 3.0 V protection never trips in use.
8. **Pouch cell over gas.** K08 advised against a soft pouch in the knob [report: K08]; brief 10.2 now accepts it as the price of the low head. No rigid-can cell of 2,500 mAh or more exists in this envelope (8.1). The guide's warning ("not on a high gas flame") and the 55 C stop carry this risk.
9. **Lead slack:** 153 mm of 26 AWG per lead is long. The CAD must show where about 100 mm of slack lies in a D-space, clear of the pack's top face.

---

## 13. Not confirmed (the founder's check list)

1. B7-1: **maximum continuous discharge current** (sheet value not legible).
2. B7-1: whether the 62.0 mm includes the protection board; the delivered length, width and thickness (section 11).
3. B7-1: where the protection board sits and where the leads leave.
4. B7-1: which PH pin carries + (polarity).
5. B7-1: growth over life, cycle life and storage temperature (not seen).
6. B7-1: price and stock on the day at Zoro; Zoro's shipping cost and service (ground).
7. B7-1: whether the data sheet is Shenzhen Hysincere's (one search said so, another did not).
8. B7-1: whether there is any over-temperature protection (Zoro claims it; the sheet's board lists none).
9. B7-2 (YDL 804060): every rating except size, capacity, charge rate, plug and lead length; price, stock, US shipping.
10. B7-3 (104050): length with its board, leads, ratings, price and US availability.
11. JST PH current rating with 26 AWG wire.
12. The PH housing size (about 5.9 x 4.5 x 6.0 mm, recalled) and the board-side header part (B2B-PH-K-S or S2B-PH-SM4-TB, recalled).
13. The BQ24075's fixed 4.2 V charge voltage (recalled; the board design uses it as such).
14. US shipping: the Wh thresholds of the small-battery rules and the current Publication 52 text after the November 2025 revision.
15. High-temperature cells: whether Motoma or Plus Power would make a protected, plugged 2,500 mAh or larger pack in this size in single numbers, at what price and lead time.
16. Panasonic NCA103450: temperature ratings (not seen); who would build it into a protected pack with a plug.

---

## 14. Sources

The full search log, with what each result said, is in `R7_search_log.txt`. The key pages:

- US Electronics USE-104060-3K-PCBJST:
  - [DigiKey data sheet](https://media.digikey.com/pdf/Data%20Sheets/US%20Electronics%20PDFs/USE-104060-3KPCBJST.pdf)
  - [DigiKey listing](https://www.digikey.com/en/products/detail/us-electronics-inc/USE-104060-3K-PCBJST/15781481)
  - [Zoro listing](https://www.zoro.com/us-electronics-3000-mah-li-po-battery-use-104060-3k-pcbjst/i/G322842637/)
  - [Octopart](https://octopart.com/use-104060-3k-pcbjst-us+electronics-123141498)
- [YDL 804060](https://ydlbattery.com/products/804060-2500mah-lithium-polymer-battery); [OpenELAB 104050](https://openelab.com/products/openelab-104050-2500mah-polymer-lithium-battery); [UNIT Electronics 104050](https://uelectronics.com/producto/bateria-lipo-3-7v-2500mah/); [Ufine 105050](https://www.ufinebattery.com/products/3-7-v-3000mah-lithium-ion-battery-105050/); [Ufine 104060](https://www.ufinebattery.com/products/3-7-v-3000mah-lithium-ion-battery-104060/)
- [Adafruit 328](https://www.adafruit.com/product/328); [PiShop 755060](https://www.pishop.us/product/lithium-ion-polymer-battery-3-7v-3000mah/); [Adafruit-hosted PKCELL sheet](https://cdn-shop.adafruit.com/datasheets/LiIon2000mAh37V.pdf)
- Jauch:
  - [LP103450JH sheet](https://www.jauch.com/downloadfile/66cedf5839843f10180fc6f4cdf848212/matd_246520_lp103450jhpcm2ic2_wires_70mm.pdf)
  - [LP103450JH at DigiKey](https://www.digikey.co.uk/en/products/detail/jauch-quartz/LP103450JH-PCM-PTC-2-WIRES-70MM/21725044)
  - [Jauch Battery Solutions sheet (Farnell)](https://www.farnell.com/datasheets/4128420.pdf)
  - [Jauch design-in article](https://www.jauch.com/blog/en/what-special-features-are-there-to-consider-when-designing-in-a-lithium-polymer-cell/)
- [Panasonic NCA103450](https://energy.panasonic.com/eu/business/products/lithium-ion/models/NCA103450); [EEMB LiFePO4 pouch](https://www.eemb.com/products-50); [PowerStream prismatic](https://www.powerstream.com/liprism.htm)
- High temperature: [Motoma](https://motoma.com/lip-applications/high-temperature-lithium-battery-solutions-and-applications.html); [Plus Power](https://www.pluspowerco.com/products/lithium-ion-battery/high-temperature-lithium-ion-battery/); [Grepow low-temperature line](https://grepow.com/low-temperature-battery/lt-lipo-battery-40.html)
- Polarity: [DigiKey forum](https://forum.digikey.com/t/polarity-standard-for-jst-ph-connectors-on-lipo-batteries/64548); [Particle forum](https://community.particle.io/t/why-isnt-battery-polarity-always-the-same-in-jst-pins/44474); [RobotShop guide](https://community.robotshop.com/tutorials/show/reversing-the-polarity-on-lipo-battery-jst-connectors); [SparkFun LiPo care](https://learn.sparkfun.com/tutorials/single-cell-lipo-battery-care/jst-ph-connectors)
- [JST PH sheet (SparkFun copy)](https://cdn.sparkfun.com/assets/0/e/f/7/2/ePH.pdf)
- Shipping:
  - [USPS Publication 52 Appendix C](https://pe.usps.com/text/pub52/pub52apxc_032.htm)
  - [Postal Bulletin 2025 update](https://about.usps.com/postal-bulletin/2025/pb22690/html/updt_007.htm)
  - [FAA Lithium Battery Shipping Guide 2026](https://www.faa.gov/sites/faa.gov/files/Lithium-Battery-Shipping-Guide_508_2026.pdf)
  - [PHMSA FAQ](https://www.phmsa.dot.gov/hazmat/rulemakings/frequently-asked-questions-enhanced-safety-provisions-lithium-batteries-aircraft)
  - [49 CFR 173.185](https://www.ecfr.gov/current/title-49/subtitle-B/chapter-I/subchapter-C/part-173/subpart-E/section-173.185)
- Earlier project reports: `proto/PROTO_BRIEF.md` (sections 3, 10), `proto/research/R2_bought_parts.md` (18650 pack, tools), `proto/pcb/head_board/DESIGN.md` (charger settings, TH1), `proto/pcb/board_interfaces.md`, `research/K08_battery_electronics.md` (chemistries, pouch warning), `research/P03_power_electronics_web.md` (BQ25185).
