# R2. Bought parts for prototype P1

Date: 23 November 2026. Research step R2 of the P1 brief (`proto/PROTO_BRIEF.md`). Everything here is either confirmed by a web search result in this pass, taken from an earlier research report (P01 to P04, K04, K06, K08), recalled, or estimated. Each fact carries its tag (see "How facts are tagged"). The founder must open every link and confirm stock and price before ordering. The parts table is `proto/research/bought_parts.csv`. The fan numbers come from `proto/research/R2_fan_check.py` (run it with `python3`).

## In plain words

1. **The fan: no blower you can buy does everything the V2 design asks for.** The design needs a lot of pressure at High (216 Pa at 7.2 L/s of warm air). No 75 mm blower gets there. Even the strongest one needs 116 % of its full speed and about 13.5 W, and the limit is 8 W. Only a 97 mm blower gets there. The 97 mm Delta model that fits best cannot be bought: there is no stock anywhere, and one distributor quotes a 280-week factory lead time.
2. **Recommended fan for P1: Same Sky CBM-7530BF-160-540-22.** It is 75.7 x 75.7 x 30 mm, 12 V, with a speed-control (PWM) wire and a speed-signal (tach) wire. It gives Low and Medium with a clean filter and still holds Medium when the filter is due, at about 96 % speed. **High is weaker than the design:** at full speed you get about 4.9 L/s of room air instead of 6.0 (about 4.8 L/s at the 8 W limit). It is also louder than the V2 estimate: about 55 dBA at Medium against 47 dBA (estimates). The drum stays about the same diameter and grows about 14 mm in height.
3. **If P1 must show the full 6 L/s High,** the only route found is a much bigger blower, the San Ace B97 9BMB12P2K01 (97 x 97 x 33 mm), run at 35 to 60 % speed. That makes the drum about 150 mm across instead of 123 mm. Its low-speed behaviour has not been checked, and at full speed it would try to draw about 40 W. This is the lead's decision (Issue 1).
4. **The fan is not rated for the hot exhaust.** Every blower found is rated to 70 C. The exhaust that passes through it is about 63 to 80 C over a 230 C pan (estimates). The bearings wear faster above 70 C, but the fan does not fail suddenly. Buy two spare fans.
5. **Battery: buy a ready-made pack from a battery specialist, not from Amazon.** LG says it does not sell 18650 cells to consumers at all. The US safety regulator (CPSC) warns that loose cells sold online are often rewrapped. Recommended: the BatterySpace custom 1-cell pack, 3.6 V 3,000 mAh (LG 18650HG2 cell), with a 15 A protection board and 6 in (152 mm) of 16 AWG wire. The second route is a protected Samsung 30Q cell from 18650 Battery Store, which needs a holder. The pack has bare wires, so the head board needs a plug with screw clamps; you screw the wires in, no soldering.
6. **The 10 mm pleated filter panel does not exist as a product.** Two passes of searching found no panel with 10 mm pleats, consumer or industrial. Industrial mini-pleat packs are 50 to 110 mm deep. The pleated disc must come from one of two routes:
   - **(a)** a custom mini-pleat sample from a Chinese mini-pleat maker, ordered to our numbers;
   - **(b)** thin filter media folded on a pleating press that JLC prints.
   Either way, the media must be a low-resistance kind (charged synthetic, or E10 to E11 class), never glass-fibre H13. Glass H13 has about 6 times the resistance and would choke the fan.
7. **Carbon:** an activated-carbon honeycomb block (100 x 100 x 20 mm is listed by one maker), cored to a 66 mm plug with a 70 mm hole saw. The quick fallback is two stacked 10 mm Hakko A1001 carbon pads, which hold much less carbon. Pellets in a cup are rejected: they would cost several hundred pascals.
8. **Rim gasket:** RS PRO silicone sheet, 1 m x 1.2 m x 3 mm, rated -60 to +230 C, food-contact (FDA) claimed on the translucent version. One sheet makes six rings. For small seals: 1/8 in silicone cord and 1/16 in silicone sheet from Zoro.
9. **Temperature probes:** 3D-printer hotend thermistors (100K NTC, B 3950, glass bead, PTFE leads, 1 m, 2-pin 2.54 mm plug), sold in 5-packs and rated 200 to 260 C. One part type serves both the exhaust and the cell, and each probe plugs straight into the board.
10. **Other parts:**
    - **Reed switch:** Littelfuse 59140, pre-wired with 300 mm leads, -20 to 105 C.
    - **Magnets:** N42SH discs, rated to 150 C.
    - **Fire thermostat:** KSD9700, opens at 150 C, 20 x 7 x 3.5 mm.
    - **Screws:** one family only, M3 A2 stainless, with captive M3 nuts.
    - **On the boards (fitted by JLC):** the push button and the USB-C socket.
11. **What P1 can do, on these parts (estimates):**
    - Medium draws about 1.7 to 1.9 A from the cell and High about 2.5 to 2.8 A.
    - Continuous Medium about 1.4 h (V2: 2.7 h).
    - About 5 typical cooks per charge (V2: 9).

## Decisions for the lead (details in section 8)

1. Fan: accept P1 High at about 4.8 L/s with the 75 mm blower (recommended), or choose the 97 mm San Ace and a 150 mm drum.
2. Filter pack: custom mini-pleat sample, or a pleating press plus thin media. Ruling 12.5 item 12 (10 mm pleats only) cannot be met with a bought panel.
3. Battery: the firmware limits must follow the cell actually delivered. The LG HG2 data sheets disagree (discharge to 75 C or to 60 C), so stop at 60 C unless the cell is confirmed as a 30Q or as the HG2 revision rated to 75 C.
4. Parts that only have bare leads (fan, thermostat, battery, reed switch) need pluggable screw terminals on the boards. With those, nothing is soldered.

## How facts are tagged

| Tag | Meaning |
|---|---|
| **[WEB-R2]** | Seen in a search result in this pass (source named at the end) |
| **[P01] [P02] [P03] [P04]** | From the earlier web-checked reports in `research/` |
| **[K04] [K06] [K08]** | From the earlier knowledge reports (recalled there, not web-checked) |
| **[recalled]** | From engineering memory, not checked in this pass |
| **[est.]** | My own calculation or estimate (script or arithmetic shown) |
| **UNCONFIRMED** | Not confirmed by any search or report: on the founder's check list (section 7) |

---

## 1. The blower (decides the drum)

### 1.1 What the air path needs

From `analysis/model/results/v2_fix.md` (1-D model, CAD V4 geometry, 230 C pan; estimates). The fan works on warm gas, which is lighter than the air the catalogues test with. So the fan's catalogue curve must give more pressure than the system uses, by the ratio of absolute temperatures. Catalogue air is taken at 20 C.

| Speed | Room air in | Warm gas at the fan | Gas temperature | System pressure, clean / filter due (media x2) | Same point on the catalogue curve, clean / filter due |
|---|---|---|---|---|---|
| Low | 3.0 L/s | 4.03 L/s | 79.7 C | 89 / 128 Pa | 107 / 154 Pa |
| Medium | 4.0 L/s | 5.10 L/s | 71.9 C | 125 / 174 Pa | 147 / 205 Pa |
| High | 6.0 L/s | 7.21 L/s | 62.5 C | 216 / 283 Pa | 247 / 324 Pa |

The air power at High is 216 Pa x 7.21 L/s = 1.56 W. Small forward-curved scroll blowers turn only about 7 to 11 % of their electrical input into air power [K04, audited]. That is why High needs about 14 to 22 W from any 75 mm blower, against the 8 W limit (`v2_fix.md`, lead 12.4 item 5). The custom backward-curved wheel was expected to do it at 6.6 W.

### 1.2 Candidates compared

Method: each blower is described by its rated free-air flow, shut-off pressure, speed, power and noise. The K04 normalised curve shape and the fan laws give the rest (`R2_fan_check.py`; same method as P01 section 3.0). The curve shape carries about 15 to 25 % error in mid-range. "dBA" is the catalogue rating scaled by 50 log of the speed ratio: bare fan, free field, 1 m, no credit for the enclosure. Compare the figures with each other, not with a measurement.

| Blower | Outline (mm) | Rated (12 V) | Low clean | Medium clean / filter due | High clean | Best High it gives | Can it be bought? |
|---|---|---|---|---|---|---|---|
| **Same Sky CBM-7530BF-160-540-22** | 75.7 x 75.7 x 30 [WEB-R2] | 6,000 rpm, 9.5 L/s free air, 398 Pa shut-off, 0.97 A typ / 1.16 A max, 58 dBA [P01, WEB-R2] | 71 %, 2.9 W, 51 dBA | 86 %, 5.3 W, 55 dBA / 96 %, 7.0 W | not reached (needs 116 %, 13.5 W) | **4.9 L/s room air at 100 % (8.4 W); 4.8 L/s at 8 W** | Part page exists at DigiKey [P01]; no stock count seen; its sibling -130-404-22 is "not stocked, 11 weeks" at DigiKey [WEB-R2]. UNCONFIRMED |
| Same Sky CBM-7530BF-150-493-22 | 75.7 x 75.7 x 30 | 5,000 rpm, 8.4 L/s, 256 Pa, 0.68 / 0.82 A, 53.5 dBA [P01] | 86 % | not reached (3.8 L/s at 100 %) | no | 3.8 L/s | -20 version in stock at DigiKey SG [P01] |
| Delta BFB0712HH-AF00 | 75 x 75 x 30 | 4,400 rpm, 7.2 L/s, 243 Pa, 51 dBA [P01] | 92 % | not reached (3.4 L/s) | no | 3.4 L/s | DigiKey 0 stock, restock March 2027 [P01] |
| Delta BFB1012VH-AF00 | 97.2 x 94.4 x 33 [WEB-R2] | 4,500 rpm, 17.9 L/s, 486 Pa, 1.5 A (18 W), 60 dBA [P01]; **3 wires: tach, no PWM** [WEB-R2] | 56 % | 66 %, 3.3 W, 51 dBA / 76 % | 87 %, 7.9 W, 57 dBA | 6.0 L/s at 8 W | **No.** 0 stock at every distributor; Avnet factory lead time 280 weeks; DigiKey back-order [WEB-R2] |
| Delta BFB1012HH-TP48 (the 97 mm PWM version) | 97 x 94 x 33 | about 28 CFM, PWM + tach [WEB-R2] | - | - | - | - | **Obsolete** [WEB-R2] |
| Same Sky CBM-979433B-130-507-22 / -136 (97 mm) | 97.2 x 94.4 x 33 | -130: 3,000 rpm, 0.4 inH2O; -136: 3,600 rpm, 0.92 inH2O (229 Pa), 30.5 CFM, no PWM on 12 V [WEB-R2] | - | too weak | no | about 4.4 L/s | Listed |
| Sunon PMB1297PYB1-AY | 94.4 x 97.2 x 33 [WEB-R2] | 3,600 rpm, 14.4 L/s, 229 Pa, 0.72 A, 55.8 dBA, 2 wires [P01, WEB-R2] | 79 % | 93 % / not reached | no | 4.4 L/s | In stock at RS [WEB-R2] |
| San Ace B97 9BMB12P2K01 | 97 x 97 x 33 (another listing: 95 x 97 x 33) [WEB-R2] | 6,850 rpm, 26.8 L/s, 1,280 Pa, 3.4 A (40.8 W), 66 dBA, PWM + tach, -10 to +70 C [P01, WEB-R2] | 35 %, 1.1 W, 43 dBA | 41 %, 1.9 W, 47 dBA / 47 % | 55 %, 4.6 W, 53 dBA | 7.5 L/s at 8 W | Listed at RS, element14, DigiKey; $19.99 at a surplus reseller [P01, WEB-R2]; stock UNCONFIRMED |
| One size down: 60 mm and 50 mm scroll blowers | 60 x 60 x 25, 50 x 50 x 15 | about 4 L/s free air, 170 to 190 Pa [fans.json, K04] | no: Low needs more than their free-air flow | no | no | under 3 L/s | - |

**About the San Ace power figures.** They follow the fan laws from a 41 W rated point. At 5 to 15 % of rated power, the motor's fixed losses do not shrink with speed. Expect about 3 to 4 W at Medium and 5 to 7 W at High [est.], not 1.9 and 4.6 W. Its noise at low speed is not known.

### 1.3 Recommendation

**P1 baseline: Same Sky CBM-7530BF-160-540-22** (12 V, 6,000 rpm, PWM and tach; "-22" = tach + PWM [WEB-R2, Farnell datasheet 4783034]).

Why:
- **Strength:** it is the only 75 mm blower that makes Medium with a loaded filter.
- **Wiring:** the PWM wire allows a fixed 12 V rail.
- **Safe at full speed:** on the lid it draws about 8.4 W (est.), about 3 A from the cell. Even its rated maximum of 1.16 A at 12 V (14 W) is about 4.9 A from a cell at 3.2 V, which stays just under the 5 A fuse.
- **Size:** it keeps the drum close to the V4 size.
- **Known data:** its published curve and family data are confirmed [P01].

**What P1 gives up:**
- High is about 4.8 to 4.9 L/s of room air instead of 6.0.
- Noise at Medium is about 55 dBA instead of the 47 dBA V2 estimate.
- Runtime is about half of V2 (section 1.8).

**Second source.**
- There is no other maker's blower with this outline and this strength. The same part can be ordered through a second distributor: Mouser, Farnell / Newark, Arrow (minimum 200 for the 2-wire version [WEB-R2]), or Same Sky directly.
- **Emergency fallback with the same outline:** CBM-7530BF-150-493-22, the -20 version in stock [P01]. It only reaches about 3.8 L/s at full speed: Low works; Medium and High do not.
- **Order first:** the -160-540-22 is probably a factory order (about 11 weeks, judged by its sibling; UNCONFIRMED). Ask DigiKey and Mouser the day you order.

### 1.4 What each setting needs (CBM-7530BF-160-540-22, estimates)

The firmware should hold a target speed in rpm, read from the tach, rather than a fixed PWM percentage. The duty-to-speed curve of this fan is UNCONFIRMED. The PWM percentages below assume speed rises in proportion to duty.

| Setting | Target rpm, clean / filter due | PWM duty (about), clean / filter due | Fan power | From the cell (88 % boost) | Noise (rated, scaled) | Room air delivered |
|---|---|---|---|---|---|---|
| Low | 4,290 / 4,830 | 71 % / 80 % | 2.9 / 4.0 W | 0.9-1.0 A / 1.3-1.4 A | 51 / 53 dBA | 3.0 L/s |
| Medium | 5,190 / 5,740 | 86 % / 96 % | 5.3 / 7.0 W | 1.7-1.9 A / 2.2-2.5 A | 55 / 57 dBA | 4.0 L/s |
| High | 6,000 (100 %) | 100 %, held to 8 W | 8.0 W | 2.5 A at 3.6 V / 2.8 A at 3.2 V | 58 dBA | 4.8 L/s clean, 4.3 L/s filter due |

Current ranges are at 3.6 V and 3.2 V. With the whole curve 15 % weaker than assumed, Medium with a due filter needs 101 %: it would then hold about 3.9 L/s instead of 4.0. With it 15 % stronger, every setting needs 3 to 5 points less.

### 1.5 What the CAD needs (and what is not confirmed)

| Item | Value | Status |
|---|---|---|
| Body outline | 75.7 x 75.7 x 30 mm | [WEB-R2] (Same Sky / CUI listing). Tolerance about ±0.5 mm [est.] |
| Inlet | round, about 45 to 50 mm, on one flat face; wheel about 60 mm | [est.] (fans.json, K04: "60 mm wheel, 47 mm inlet") UNCONFIRMED |
| Outlet | rectangular, about 30 x 25 mm inside, on one side | [est.] UNCONFIRMED |
| Mounting | holes at the corners, about 4.3 mm | [recalled] UNCONFIRMED (pattern and count) |
| Wheel axis relative to the body centre | not known | UNCONFIRMED. It sets the drum diameter. If the axis is within about 3 mm of the centre, the farthest corner is about 54 to 58 mm from it and the body fits inside the V4 drum bore (r 60). If the axis is offset by about 6 mm, the drum grows to about 130 mm across (+7 mm) [est.] |
| Height growth of the drum | about +12 to +16 mm (the Rev A plan used +14 mm, lead 12.5 item 6) | [est.] |
| Mass | about 80 to 100 g | [K04] class figure |
| Leads | 4 wires, UL1007 class, probably 26 AWG, about 300 mm, bare ends | UNCONFIRMED. UL1007 26 AWG is from an older CBM-75B sheet; the BF lead is not confirmed [WEB-R2] |
| 3D model | Same Sky publishes one for this exact part: sameskydevices.com/product/resource/3dmodel/cbm-7530bf-160-540-22 | [WEB-R2]. This workspace cannot download it (403). **The founder should download the STEP file and send it before the drum is frozen** |

**For the CAD (lead's call):** locate the blower on its round inlet with a printed spigot or gasket ring, and on its body sides with at least 1.5 mm of clearance and soft pads. Do not rely on exact hole positions. That way an outline error of up to a millimetre does not stop assembly.

**Air-path note:** a scroll blower blows out of one side, while the V2 seam is a 360-degree ring. The drum needs a plenum that spreads the jet before it reaches the seam. A one-sided outlet also makes a tone [K04 11.3]. That plenum costs some pressure (about 5 to 15 Pa [est.]), and the margins above do not include it.

### 1.6 Connection and pin-out (all four blowers named)

- **Wires:** +12 V, ground, tach (open collector, usually 2 pulses per revolution [recalled]), PWM input (25 kHz typical, open-collector drive; the fan runs at full speed if the PWM wire is left open [recalled, the common 4-wire fan convention]).
- **Wire colours:** UNCONFIRMED. Read them from the data-sheet drawing (Farnell datasheet 4783034, the CBM-75BF series), and check before connecting.
- **Supply range:** 10.8 to 13.2 V [WEB-R2].
- **Board connection, no soldering:** a 4-way pluggable screw terminal on the power board, labelled +12V / GND / TACH / PWM. The board should hold PWM low at power-up and fit the tach pull-up to 3.3 V on the board.

### 1.7 Temperature

Every blower found is rated -10 to +70 C [P01; WEB-R2 for CBM-75BF and San Ace B97]. The gas through the fan over a 230 C pan is about 80 C at Low, 72 C at Medium and 63 C at High (`v2_fix.md`), and about 89 C at Low over a 260 C pan [est.]. Above 70 C the grease life of the bearings roughly halves for each 10 to 15 K [P01 3.7, recalled].

Proposal for the lead:
- the P1 firmware steps Low up to Medium when the exhaust reads above 70 to 75 C;
- every hot test is logged;
- two spare blowers are bought.

### 1.8 Battery and runtime with this fan (estimates)

| Use | Power from the cell (fan / 0.88 + 0.2 W electronics) | Runtime on 80 % of a 3.0 Ah, 3.6 V cell (8.6 Wh) |
|---|---|---|
| Low, continuous | 3.5 W | 2.5 h |
| Medium, continuous | 6.2 W | 1.4 h |
| High, continuous | 9.3 W | 0.9 h |
| Typical cook (10 min Medium, 2 min High, 5 min Low) | 1.63 Wh per cook | about 5 cooks per charge |

The V2 figures with the custom wheel were 2.7 h at Medium and 9.1 cooks. The cell must give 2.8 A at 3.2 V, which is a little above the brief's 2.6 A. Both recommended cells are rated far above that.

---

## 2. Battery

### 2.1 What the brief asks, and what can be bought

The brief asks for one 18650 pack with built-in protection and a plug, 3,000 mAh class, able to give 2.6 A. With the fan above it must give about 2.8 A continuous at low charge (section 1.8). Specify 3.5 A continuous or more, with a protection trip of 5 A or more (lead 9.5).

**Plainly:** the well-known cell makers do not sell such packs on Amazon, or to consumers at all.
- LG Energy Solution states that it "does not sell lithium-ion battery cells (i.e. 18650 ...) to individual consumers" and asks buyers not to purchase its cells on e-commerce sites [WEB-R2, lgensol.com].
- The US CPSC warns that loose 18650 cells are industrial parts that are often separated, rewrapped and sold online as new [WEB-R2].
- Amazon "Samsung" or "LG" cells are a mix of genuine and fake [WEB-R2, forum, anecdotal].
- No statement from Samsung SDI itself was found [WEB-R2].

**The safe route:**
- Buy from a battery specialist that builds packs from traceable genuine cells and fits the protection board: BatterySpace, 18650 Battery Store, IMR Batteries or Battery Junction [WEB-R2, P03].
- Keep the invoice.
- Never buy a cell rated over 3,600 mAh in this size.

### 2.2 Recommended pack

**BatterySpace "Custom Li-ion 18650 battery: 3.6 V 3000 mAh (10.8 Wh, 20 A rate)", built on an LG 18650HG2, with a 15 A protection board and 6 in of 16 AWG wire** [WEB-R2]. The listing says it is built to order in 5 to 7 business days, with no returns or exchanges [WEB-R2].

| Item | Value | Status |
|---|---|---|
| Cell | LG INR18650HG2, 3,000 mAh, 20 A rate | [WEB-R2] |
| Cell diameter | 18.3 mm +0.2 / -0.3 | [WEB-R2] (LG technical sheet) |
| Cell height | about 65.0 mm | [recalled], UNCONFIRMED |
| Cell mass | 47.0 g max | [WEB-R2] |
| Temperatures | Charge 0 to 50 C, discharge -20 to 75 C (2017 sheet revision). Another copy says charge 0 to 45 C, discharge -20 to 60 C | [WEB-R2]. **The P1 firmware should stop discharge at 60 C and charge only at 5 to 43 C** unless BatterySpace confirms the 75 C revision. Then the V2 stop of 65 C may stay |
| Pack outline (shrink, protection board, nickel) | about 19.0 to 19.5 mm diameter x 68 to 71 mm, with the wires leaving the protection-board end | [est.] UNCONFIRMED. Design the head cradle for up to 20 mm x 71 mm, plus a 12 mm bend zone for the 16 AWG leads, with foam pads to take up slack |
| Protection | 15 A board (protects against over-charge, over-discharge and short circuit [recalled]) | [WEB-R2] for the 15 A figure |
| Wires | 6 in (152 mm), 16 AWG; red +, black - [recalled colours] | [WEB-R2] for length and gauge |
| Connector | none (bare wires) | [WEB-R2]. Ask BatterySpace to tin the ends. **The head board needs a 2-way pluggable screw terminal (5.0 or 5.08 mm pitch, 10 A or more) and reverse-polarity protection.** The founder screws the wires into the plug: no soldering |
| Cell temperature probe | not included | Fit the 100K probe of section 5.1 under Kapton tape at the pack's mid-length |
| Price | not seen | UNCONFIRMED (estimate $15 to $30) |

**Second source: 18650 Battery Store "Samsung 30Q PCB (blue)".** This is a protected button-top Samsung 30Q with a 4-MOSFET Seiko protection circuit, listed to 15 A [WEB-R2].
- **Temperatures:** the 30Q is rated charge 0 to 50 C and discharge -20 to 75 C [P03], so the V2 limits hold.
- **Length:** it is a cell, not a wired pack. A protected button-top is 4 to 6 mm longer than a bare cell, about 69 to 71 mm [P03, est.].
- **Holder:** it needs a holder made for protected cells. Whether a Keystone 1043 accepts it is UNCONFIRMED [P03].
- **Other sellers of protected 30Qs:** IMR Batteries and Battery Junction [WEB-R2].

---

## 3. Filter cartridge: pleated disc and carbon plug

### 3.1 The pleated disc (CAD V4: 138 mm field, 10 mm pleats, 2.5 mm pitch, 0.108 m2 of media)

**Finding: a bought panel with 10 mm pleats does not exist.**
- Searches for consumer replacement filters and for industrial mini-pleat packs found none with 10 mm pleats [WEB-R2; P02 found none either].
- Industrial mini-pleat panels are 50 to 110 mm deep (for example 610 x 610 x 69 mm) [WEB-R2].
- Purifier panels are about 30 to 40 mm deep. One example is the Fellowes HEPA filter, 13.13 x 11 x 1.19 in [WEB-R2].
- A deeper pack cannot be cut down: cutting the pleat tips opens the pack.

The target pack, whichever route is used:

| Item | Value |
|---|---|
| Face | 150 x 150 mm or more (one 138 mm disc per square; 146 mm frame) |
| Pleat depth | 10.0 mm (9.5 to 10.5, lead 12.5 item 12) |
| Pitch | 2.5 mm (±0.2 [est.]), held by hot-melt beads or by the frame's comb ribs |
| Media thickness | 0.45 mm or less, or the pleat channels close up [est.; CAD draws 0.40] |
| Media resistance, flat | **46 Pa or less at 5.3 cm/s** (the model's value for F9 / E10-low glass media). Charged synthetic "H13" media is about 25 to 33 Pa [P02]. **Glass-fibre H13 is about 290 Pa [P02]: never use it; it would add about 250 Pa at Medium and choke the fan** |
| Media length per disc | about 1.15 m x 140 mm (55 pleats x 2 x 10.3 mm) [est.] |

**Route (a), first choice: a custom mini-pleat sample.**
- Send the table above as a request to two mini-pleat makers. Guangzhou RT Air Filtech lists mini-pleat media packs and a hot-melt high-temperature pack on Made-in-China, and sells its standard H13 panel from 1 piece at $20 [WEB-R2].
- Ask for a 10 mm pleat height, charged PP/PET composite media at about 25 to 33 Pa at 5.33 cm/s, and no frame. Whether their machines fold as shallow as 10 mm is UNCONFIRMED.
- Expect 2 to 4 weeks with air freight [est.].
- The founder then cuts the 138 mm disc with a JLC-printed cutting guide and a sharp knife, and seals the edge into the frame with neutral-cure silicone (section 6).

**Route (b), available now: fold flat media on a pleating press.** The press would be two interlocking combs at 2.5 mm pitch and 10 mm depth, printed by JLC (the lead or CAD to add it to the JLC order). The media comes from one of:
- the media cut out of a flat purifier panel, opened up (Fellowes 9370001 HEPA filter, 4-pack, 13.13 x 11 x 1.19 in, at Quill [WEB-R2]); the media type and resistance are UNCONFIRMED;
- a MERV 13 roll: VXB, 23 ft2, $100 [P02]; or Amazon ASIN B08K2NT5BF, 16 ft2, fibreglass-free, seen through a mirror site [WEB-R2]. These rolls are usually too thick to fold at 2.5 mm pitch (UNCONFIRMED; measure). Use them for fit and flow trials only.

Do not use the Levoit Core Mini cylinder of P02 as the media source. Its media strip is only about 115 mm wide between the end caps (135 mm tall cylinder [P02], est.), and the disc needs 140 mm.

**Pressure loss of the pack** (media plus pleat channels; warm-gas flow at the fan; estimates scaled from `v2_fix.md`):

| Media | Low 4.0 L/s | Medium 5.1 L/s | High 7.2 L/s |
|---|---|---|---|
| F9 / E10-low glass (model) | 42 Pa | 53 Pa | 73 Pa |
| Charged synthetic "H13", 33 Pa at 5.33 cm/s | 31 Pa | 39 Pa | 55 Pa |
| Glass H13, 290 Pa at 5.33 cm/s | about 250 Pa | about 310 Pa | about 430 Pa (fan stalls) |

With the recommended blower the system still makes Medium at full speed until the pack's resistance is about 2.5 times the model's value [est., `R2_fan_check.py`: 199 Pa available against 125 Pa needed at 5.1 L/s]. A pack of charged synthetic media does not choke the fan; a glass H13 pack does.

### 3.2 The carbon plug (CAD V4: 66 mm diameter x 22 mm, 200 cpsi honeycomb)

| Choice | Product | Size and cells | Pressure loss, warm gas, Low / Medium / High | Notes |
|---|---|---|---|---|
| **First** | Activated-carbon honeycomb block from KLC International | 100 x 100 x 20 mm, cells 1.53 to 1.58 mm on a 2.0 mm pitch (about 160 cpsi) [WEB-R2] | about 11 / 15 / 22 Pa [est.] (within about 2 % of the 200 cpsi, 22 mm plug) | Core-drill a 66 mm plug with a 70 mm (2-3/4 in) bi-metal hole saw (BOM RA-03); check the kerf. **The plug is 20 mm, not 22**: the CAD takes 20 mm, or adds a 2 mm spacer ring. B2B seller; price and minimum order UNCONFIRMED |
| Second | Honeycomb blocks from Alibaba (P02 #7) | 100 x 100 x 50 mm, 200 or 300 cpsi, about $3 to $10 each as samples [P02] | 200 cpsi 22 mm: 11 / 15 / 22 Pa (`v2_fix.md`, scaled) | Core-drill, then saw 22 mm slices with a fine saw (the block is brittle). Ask for the CTC or iodine certificate |
| Quick fallback | Hakko A1001 activated-carbon pads, 5-pack | 130 x 130 x 10 mm [P02]; stack two 66 mm discs = 20 mm | low (not measured) [est.] | iFixit $24.99 per 5, Zoro $35.15 per 5 [P02]. Much less carbon: odour removal will be weak |
| Rejected | Pellets in a mesh cup | 22 mm bed at about 1.5 m/s face speed | several hundred Pa [est., K06] | Would choke the fan |

---

## 4. Silicone: rim gasket and small seals

| Use | Product | Size | Rating | Status |
|---|---|---|---|---|
| **Rim gasket ring** (one flat ring per lid, OD about 334 to 340 mm [est.; V4 rim is 332 mm]) | **RS PRO translucent silicone rubber sheet, 1 m x 1.2 m x 3 mm** (RS stock no. 205-537) | 1,000 x 1,200 x 3 mm: six 340 mm squares | 230 C maximum; FDA and WRAS approval stated on this listing [WEB-R2] | [WEB-R2]. Price UNCONFIRMED. US buyers order through RS Americas (UNCONFIRMED that it stocks this number) |
| Rim gasket, alternative | RS PRO white silicone sheet, 1 m x 1.2 m x 3 mm (205-545) or x 2 mm (205-543) | as above | -60 to +230 C, "suitable for food processing gaskets" [WEB-R2] | FDA on the white version UNCONFIRMED |
| Rim gasket, second source | McMaster-Carr silicone rubber sheet (FDA-compliant grades in 24 x 24 in) | 610 x 610 mm | grade dependent | [WEB-R2] catalogue page only; pick the FDA grade and its rating on the page. Zoro's 12 x 24 in sheets are too narrow (under 340 mm) |
| Small flat seals and gaskets (1.2 to 2 mm) | Zoro Select semi-clear FDA silicone sheet, 60A, 1/16 in x 12 x 12 in (BULK-RS-S60CLRFDA-9) | 305 x 305 x 1.6 mm | 21 CFR 177.2600, -80 to +450 F (232 C) [P04] | $11.65 [P04] |
| O-ring cord (joined into rings) | Zoro Select silicone round cord, 1/8 in x 5 ft, 70A (ZUSA-RC-1041) | 3.18 mm cord | FDA 177.2600 [P04] | $4.85 [P04]. Second source: Motion 3 mm red 70A cord [P04] |
| Joining cord ends; food-side bonds | Momentive RTV108 (acetoxy cure) | tube | -75 to +400 F, 21 CFR 177.2600, NSF 51 [P04] | Acetoxy cure gives off acetic acid: keep it away from the filter media and the electronics |

The sheet is rated for 230 C continuous. The rim of a pan sits below its 230 C floor temperature, but a gas flame that licks the rim can exceed it (gas is not validated, lead 12.1 item 4). The ring is cut with a JLC-printed cutting guide (the lead or CAD to add it to the JLC order) and clamped by screws.

---

## 5. Sensors, switches, connectors, cable, magnets, screws

### 5.1 Temperature probes (exhaust and cell)

**Recommended for both: 100K NTC, B 3950, glass bead, PTFE leads, 1 m, white 2-pin 2.54 mm plug (XH2.54 type), 5-pack (3D-printer hotend thermistor).**
- **Listing:** Newegg, ±1 %, PTFE insulation, -40 to +200 C [WEB-R2].
- **Second sources:** Fruugo 5-pack with 1 m cable, -40 to 260 C; eBay 5-pack with an XH2.54 terminal [WEB-R2].
- **Why one part type for both probes:** it is rated well past the 150 C fire level, it plugs in, and it keeps one firmware table.
- **Firmware:** 100 kΩ at 25 C; about 12.7 kΩ at 80 C and 2.0 kΩ at 150 C (B 3950) [est.]. Use a 10 to 47 kΩ pull-up (PCB lead's choice).

| Item | Value | Status |
|---|---|---|
| Bead | glass, about 1.5 to 2.0 mm across, about 3 to 5 mm long | [est.] UNCONFIRMED |
| Leads | two PTFE-insulated, about 0.6 to 0.8 mm each, 1.0 m | length [WEB-R2], diameter [est.] |
| Plug | 2-pin, 2.54 mm pitch, white housing "XH2.54" type; no polarity | [WEB-R2]. **Check that it really is a JST-XH-style housing** (not a Dupont-style one) before the board header is fixed. |
| Excess lead | 1 m is long for a lid | Coil the excess in the cap cavity, out of the air path, with a heat-stabilised tie (CAD to give a pocket) |

- **Cell-probe alternative:** a 10K 3950 ±1 % probe with an XH2.54 plug and PVC leads, -50 to +150 C (Newegg) [WEB-R2]. It is fine in the head, but not for the exhaust.
- **Charger temperature input:** the head board's charger needs its own 10 kΩ NTC. That is a JLC-assembled surface-mount part under the cell (PCB lead).
- **The earlier bench parts** (ATH10K1R25 glass bead and the Adafruit epoxy probe [P03]) have bare leads and would need soldering.

### 5.2 Cartridge-presence switch and magnets

| Item | Product | Data | Status |
|---|---|---|---|
| Reed sensor | **Littelfuse 59140-1-S-02-F** (59140 series miniature flange-mount reed sensor, normally open, 300 mm leads) | 300 ± 10 mm tinned leads (the -05 version has 1,000 mm); body about 14 mm wide; occupies 3.22 cm2; sensing distance 7.5 to 11.5 mm with Littelfuse's own actuator magnet; -20 to +105 C (59140-020 listing) [WEB-R2] | Length and height of the body UNCONFIRMED (estimate about 25 x 6 mm). **105 C max:** fine in use if it sits in cool air, marginal in a hot soak (lid left on a hot pan, fan off). The fallback is a Hall switch on the power board (PCB lead) |
| Magnet | **K&J Magnetics D41SH**, N42SH disc, 1/4 x 1/16 in (6.35 x 1.59 mm), $0.32 each; two stacked for more field | max 150 C (an N grade loses strength at 80 C) [P04] | With a small disc the switching distance is shorter than the 7.5 to 11.5 mm figure: about 4 to 7 mm [est.]. Test it on the bench. Second source: D32SH, 3/16 x 1/16 in, $0.43 [P04] |

### 5.3 Fire thermostat (in series with the fan supply, clamped to the aluminium plate)

**KSD9700, normally closed, opens at 150 C (±5 C), resets at about 105 C (±15 C), 5 A at 250 V AC, plastic body 20 x 7 x 3.5 mm** [WEB-R2].
- **Size:** it fits the 20 x 7.3 x 3.8 mm envelope the CAD draws (lead 12.7 item 5).
- **Metal-can version:** about 20 x 10 x 4 mm with about 70 mm leads [WEB-R2]. The metal can conducts and needs an insulating sleeve [WEB-R2].
- **Marketplace labelling is unreliable** [WEB-R2]. Buy where the temperature is printed on the part, and check each one on a hot plate with a thermocouple before fitting.
- **DC rating:** the 5 A rating is for AC; switching 12 V DC at about 1 A is expected to be fine [recalled], but that is UNCONFIRMED.
- **Quantity:** buy five at 150 C, and two each at 140 C and 160 C (BOM RB-10).
- **Connection:** its leads go into a 2-way pluggable screw terminal on the power board.

### 5.4 Push button and USB-C socket (JLC fits both on the head board)

| Item | Suggested part | Status |
|---|---|---|
| Push button under the top cap (also reset and boot) | SMD tactile switch, 5.1 x 5.1 x 1.5 mm, XKB TS-1187A-B-A-B, LCSC C318884 (a JLC basic part) | [recalled]: **check in JLC's parts library**. A taller 6 x 6 mm switch is the alternative if the cap's plunger needs it (CAD and PCB leads) |
| USB-C socket (charging and flashing through the ESP32-C3's native USB) | 16-pin USB 2.0 receptacle with through-hole shell pegs, HRO TYPE-C-31-M-12, LCSC C165948 | [recalled]: check in JLC's library. It must carry D+ and D- for flashing (a 6-pin power-only socket cannot flash). CC1 and CC2 each need 5.1 kΩ to ground (K08) |

### 5.5 Cable between the two boards

**One straight-through 10-way JST-XH cable (2.5 mm pitch, 3 A per contact [K08]), about 100 to 150 mm long.**
- **Pin use:** battery supply on 2 pins plus ground on 2 pins (up to 2.8 A, section 1.8), plus fan enable, PWM, tach, exhaust probe (2) and cartridge switch.
- **How to buy it:** a ready-made double-ended cable, or pre-crimped XH wires with two 10-way housings (JST XHP-10). With the wires, the founder pushes wire n into hole n at both ends; no tool is needed [recalled].
- **Watch out:** many ready-made cables are "reverse direction". **Check pin 1 to pin 1 with a meter** before plugging in.
- **Temperature:** JST XH is rated to 85 C including self-heating [recalled]. The power-board end may run warmer in a hot soak (lead to note).

### 5.6 Screws and nuts: one family, M3, A2 stainless

| Part | Standard | Dimensions | Lengths to stock |
|---|---|---|---|
| Socket head cap screw | ISO 4762 (DIN 912), A2-70 | head 5.5 mm across x 3.0 mm; 2.5 mm hex key | 6, 8, 10, 12, 16, 20 mm |
| Countersunk screw (flush faces, rim ring) | ISO 10642 (DIN 7991), A2 | head about 6.7 mm across x 1.9 mm, 90 degrees; 2.0 mm hex key | 8, 10, 12 mm |
| Hex nut (captive in pockets) | ISO 4032 (DIN 934), A2 | 5.5 mm across flats x 2.4 mm | - |
| Nylon-insert lock nut (metal-to-metal joints) | ISO 10511 (DIN 985), A2 | 5.5 mm across flats x 4.0 mm | - |
| Flat washer | ISO 7089, A2 | 3.2 x 7.0 x 0.5 mm | - |
| PCB mounting | same M3 screws; holes 3.2 mm | - | - |

The dimensions are standard values [recalled; standard tables]. A boxed M3 A2 assortment (cap and countersunk screws, nuts, washers) from Amazon or McMaster-Carr covers P1. Buy twice the count the CAD lists. The captive-nut pocket size for MJF nylon (about 5.6 to 5.7 mm across flats) comes from the JLC process research (R1), not from here.

---

## 6. Tools and consumables for the founder

| Item | Why |
|---|---|
| Ball-end hex keys 2.0 and 2.5 mm; small Phillips and flat screwdrivers | M3 screws; terminal screws |
| Wire stripper (16 to 28 AWG) and flush cutters | stripping wire ends for the screw terminals |
| Sharp craft knife with spare blades, steel rule, cutting mat | silicone ring and filter disc (with the JLC-printed guides) |
| 70 mm (2-3/4 in) bi-metal hole saw and a drill; fine-tooth saw | carbon plug (BOM RA-03) |
| Digital multimeter | pin 1 to pin 1 cable check, battery polarity, first-power-on checks |
| USB-C charger, 5 V 2 A or more, and a **data** USB-C cable | charging and flashing |
| Computer with the ESP32-C3 tools (firmware step) | flashing |
| Neutral-cure high-temperature silicone (alkoxy or oxime): for example DOWSIL 3145 or Momentive RTV162 [recalled] | sealing the cut filter disc into its frame; neutral cure does not attack the media or the electronics (K06) |
| Momentive RTV108 [P04] | food-side bonds only |
| Kapton tape; double-sided foam tape (1 to 2 mm); heat-stabilised cable ties | cell probe, cell cradle, excess leads |
| Thermal paste (non-silicone-oil type is fine) | thermostat on the plate |
| Isopropyl alcohol 99 % and lint-free wipes | cleaning before bonding |
| Lithium charging bag, metal tray, fire extinguisher | battery safety (electronics.md A11) |
| Safety glasses, nitrile gloves, P2 / N95 masks | cutting filter media and carbon (dust) |

---

## 7. The founder's check list (open each link; confirm before ordering)

1. **Blower:**
   - stock and lead time of CBM-7530BF-160-540-22 at DigiKey and Mouser;
   - download its STEP model and its data sheet (wire colours, lead length, mounting holes, inlet, outlet, PWM frequency, duty-to-speed curve);
   - send both to the CAD.
2. **BatterySpace pack:**
   - the pack's outside dimensions;
   - the cell's temperature ratings (which HG2 sheet revision);
   - whether the wire ends are tinned;
   - lead time and price;
   - whether a 10 kΩ NTC can be added (optional).
3. **18650 Battery Store Samsung 30Q PCB (if the second route is used):** the cell's total length.
4. **Mini-pleat maker:** whether it can fold 10 mm pleats at 2.5 mm pitch; the media's resistance at 5.33 cm/s; price and lead time.
5. **Filter media from a donor or roll:**
   - thickness (0.45 mm or less to fold at 2.5 mm pitch);
   - flat resistance (46 Pa or less at 5.3 cm/s, measured on the Gate 0 rig).
6. **Honeycomb:** the KLC block's price and minimum order, and whether a 22 mm thickness is offered.
7. **RS PRO silicone sheet:** US availability (RS Americas), price, and the FDA certificate for the translucent 3 mm sheet.
8. **100K probe 5-pack:** that the plug is a JST-XH-style housing; the temperature rating printed on the listing.
9. **Littelfuse 59140-1-S-02-F:** body length and height, and the temperature rating for this exact part number.
10. **KSD9700 150 C:** the temperature printed on the part; its DC rating.
11. **JLC library:** that LCSC C318884 (tactile switch) and C165948 (USB-C socket) are still stocked and in JLC's assembly library.

## 8. Issues for the lead

1. **Brief direction 3.1 cannot be met as written.**
   - No 75 to 76 x 30 mm blower reaches High (216 Pa at 7.2 L/s of warm air) inside 8 W. The strongest needs 116 % speed and 13.5 W (est.).
   - Options:
     - **(A)** P1 with CBM-7530BF-160-540-22: High at about 4.8 L/s of room air; drum about the same diameter and about 14 mm taller. Recommended.
     - **(B)** P1 with San Ace B97 9BMB12P2K01: the full 6 L/s High at about 55 % speed. But the drum is about 150 mm across, the low-speed data are unproven, and a full-speed fault demands about 28 to 41 W. Option B needs a hardware current limit on the 12 V boost (about 1.2 A out) and a firmware duty cap of about 65 %.
   - The Delta BFB1012VH-AF00, the 97 mm part that matches the duty best, cannot be bought (280-week factory lead time). It has no PWM wire either.
2. **Stock of CBM-7530BF-160-540-22 is not confirmed.** Its sibling is a non-stocked 11-week DigiKey item. Treat it as the longest-lead part and order it first. The same-outline fallback (-150-493-22) only reaches about 3.8 L/s.
3. **The fan's temperature rating:**
   - Rated to 70 C, against 63 to 80 C of gas (89 C at Low over a 260 C pan).
   - Proposed P1 firmware rule: step Low up to Medium above an exhaust of about 70 to 75 C.
   - Buy two spare fans.
4. **Noise and runtime of P1 differ from the V2 estimates:**
   - Medium about 55 dBA, against 47 dBA.
   - Continuous Medium about 1.4 h, against 2.7 h.
   - About 5 cooks per charge, against 9.
   - These are estimates: P1 does not test the custom wheel's acoustics.
5. **Scroll outlet into a 360-degree seam:** the drum needs a distributing plenum. It costs about 5 to 15 Pa (est.), which is not in the margins above, and may make a tone.
6. **Ruling 12.5 item 12 (10 mm pleats only):** no bought panel exists.
   - The routes are (a) a custom mini-pleat sample (feasibility unconfirmed) and (b) folding thin media on a JLC-printed pleating press. For (b), the CAD lead should add the press and the disc and ring cutting guides to the JLC order.
   - Media rule: flat resistance 46 Pa or less at 5.3 cm/s; never glass H13.
7. **Carbon plug:** the confirmed 100 x 100 x 20 mm block makes a 20 mm plug, not 22 mm. Adopt 20 mm in the P1 CAD or add a spacer. Its coarser cells (2.0 mm pitch) make up for the shorter length: about the same pressure loss, 15.0 Pa against 14.7 Pa at Medium (est., laminar channel plus entry loss).
8. **Battery firmware limits:**
   - With the HG2 pack, stop discharge at 60 C unless the 75 C sheet revision is confirmed.
   - The pack has bare 16 AWG wires. The head board needs a pluggable screw terminal and reverse-polarity protection.
   - Size the head cradle for up to 20 x 71 mm plus the lead bend zone (V4 drew 19.3 x 67).
9. **Parts with bare leads** (fan, battery, thermostat, reed sensor): use pluggable screw terminals on the boards, so the founder solders nothing. The probes come with plugs.
10. **Reed sensor rating:** 105 C. If the CAD cannot keep it in cool air, use a Hall switch on the power board instead.
11. **Connectors and the hot soak:** JST XH and PH are rated to 85 C. The power-board end of the cable may run warmer in a hot soak.
12. **Web search budget:** this pass used 22 searches against the 20 allowed. I miscounted while working; no more were run after the count was noticed.

---

## Sources

Earlier reports in this project: `research/P01_fans_web.md`, `research/P02_filters_web.md`, `research/P03_power_electronics_web.md`, `research/P04_dome_mech_fab_web.md`, `research/K04_fans_acoustics.md`, `research/K06_filters_carbon.md`, `research/K08_battery_electronics.md`. Model data: `analysis/model/results/v2_fix.md`, `analysis/model/data/fans.json`, `cad/out_v4/checks.txt`, `cad/PARAMS_v4.md`, `docs/electronics.md`, `docs/bom_prototype.csv`.

Search results seen in this pass:

Blowers
- [Same Sky CBM-7530BF-160-540-22 product page](https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-160-540-22), [3D model page](https://sameskydevices.com/product/resource/3dmodel/cbm-7530bf-160-540-22), [CBM-75BF data sheet (Farnell)](https://www.farnell.com/datasheets/4783034.pdf), [CBM-7530BF-160-540 page](https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-160-540), [Arrow CBM-7530BF-160-540](https://www.arrow.com/en/products/cbm-7530bf-160-540/cui-devices), [DigiKey CBM-7530BF-130-404-22](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-130-404-22/22217003), [radiomag CBM-7530BF-160-540-20](https://www.radiomag.com.de/product/cbm-7530bf-160-540-20.html), [CUI CBM-7530BF-240-454 (dimensions, -10 to 70 C)](https://www.cuidevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-240-454)
- [DigiKey BFB1012VH-AF00](https://www.digikey.com.br/en/products/detail/delta-electronics/BFB1012VH-AF00/2560696), [DigiKey HK BFB1012VH-AF00](https://www.digikey.hk/en/products/detail/delta-electronics/BFB1012VH-AF00/2560696), [Avnet BFB1012VH-AF00](https://www.avnet.com/americas/product/delta-group/bfb1012vh-af00/evolve-2280637/), [ichome BFB1012VH-AF00](https://ichome.com/product-detail/delta-product-groups/bfb1012vh-af00), [Delta BFB1012VH/SH/EH data sheet (manualmachine)](https://manualmachine.com/datasheet/bfb1012sh/23052320-datasheet-delta-electronics), [DigiKey BFB1012EH-AF00](https://www.digikey.com.br/en/products/detail/delta-electronics/BFB1012EH-AF00/2560500)
- [zenode BFB1012HH-TP48](https://zenode.ai/parts/heg039qlyi), [findchips BFB1012HH-TP48](https://findchips.com/detail/BFB1012HH-TP48/Delta-Electronics-Inc)
- [Same Sky CBM-979433B-136](https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-979433b-136), [CBM-97B data sheet (Farnell)](https://www.farnell.com/datasheets/4783038.pdf), [CUI CBM-979433B-130-507-22](https://www.cuidevices.com/product/thermal-management/dc-fans/centrifugal-blowers/CBM-979433B-130-507-22), [Same Sky CBM-979433S-125-467-22](https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/CBM-979433S-125-467-22), [RS Sunon PMB series 0126420](https://uk.rs-online.com/web/p/centrifugal-fans/0126420)
- [RS San Ace B97 1919310](https://uk.rs-online.com/web/p/centrifugal-fans/1919310), [element14 9BMB12P2K01](https://sg.element14.com/sanyo-denki/9bmb12p2k01/blower-97x33mm-12vdc/dp/2292897), [Sanyo Denki TR27](https://sanyodenki.com/archive/document/corporatedata/technicalreport/2009/TR27e_d_en.pdf)

Battery
- [BatterySpace custom 18650 3.6 V 3000 mAh pack (LG HG2)](https://www.batteryspace.com/custom-li-ion-18650-battery-3-6v-3000mah-10-8wh-20a-rate-lg-18650hg2.aspx), [18650 Battery Store Samsung 30Q](https://www.18650batterystore.com/products/samsung-30q), [18650 Battery Store Samsung 30Q PCB (blue)](https://www.18650batterystore.com/products/samsung-30q-pcb-blue), [IMR Batteries Samsung 30Q protected](https://www.imrbatteries.com/samsung-30q-18650-3000mah-battery-protected-button-top/), [Battery Junction Samsung 30Q PCB option](https://www.batteryjunction.com/products/samsung-30q-18650-3000-button-opt), [Illumn KeepPower 1S1P pack](https://illumn.com/batteries-chargers-and-powerpax-carriers/18650-keeppower-1s1p-battery-pack-ncr18650ga-3500mah-3-6v.html)
- [LG Energy Solution customer page (no sale to consumers)](https://lgensol.com/en/cs), [CPSC warning on loose lithium-ion cells](https://www.cpsc.gov/content/cpsc-issues-consumer-safety-warning-serious-injury-or-death-can-occur-if-lithium-ion-battery), [FBI IC3 counterfeit battery notice](https://www.ic3.gov/PSA/2022/PSA220930), [Budget Light Forum thread](https://budgetlightforum.com/t/need-to-find-authentic-18650-cells-specifically-on-amazon/50255)
- [LG HG2 sheet (Battery Junction copy)](https://files.batteryjunction.com/frontend/files/lg-hg2-18650.pdf), [LG HG2 product specification (radiolocman)](https://www.radiolocman.com/datasheet/data.html?di=636437), [Lygte-info HG2 review](https://lygte-info.dk/review/batteries2012/LG%2018650%20HG2%203000mAh%20(Brown)%20UK.html)

Filter and carbon
- [RT Air Filtech mini-pleat media pack (hot melt, high temperature)](https://rtfiltech.en.made-in-china.com/product/TjNxwyfPSBhO/China-Hot-Melt-Glue-Mini-Pleat-Filter-Media-Pack-Mini-Pleat-High-Temperature.html), [RT Air Filtech mini-pleat HEPA media pack for FFU](https://rtfiltech.en.made-in-china.com/product/IjLQmHpAHCWw/China-High-Efficiency-Air-Cleaner-Mini-Pleat-HEPA-Filter-Media-Pack-for-FFU.html), [Mayair mini-pleated HEPA filter](https://www.directindustry.com/prod/mayair/product-236232-2386027.html)
- [Fellowes HEPA filter 9370001 at Quill](https://www.quill.com/fellowes-hepa-air-purifier-filter-1313-x-11-x-119-4-pack-9370001/cbs/55449553.html), [VXB MERV 13 filter material](https://vxb.com/products/high-efficiency-filter-material-for-custom-cut-air), [MERV 13 roll (Amazon B08K2NT5BF mirror)](https://www.desertcart.vn/products/235531823-merv-13-filter-material-air-filters-for-stops-dust-pet)
- [KLC International honeycomb carbon](https://www.klcintl.com/air-purification-materials-honeycomb-activated-carbon-particles), [Huamei honeycomb carbon](https://www.environmental-expert.com/products/honeycomb-activated-carbon-802473)

Silicone
- [RS PRO translucent silicone sheet 1 m x 1.2 m x 3 mm (205-537)](https://sg.rs-online.com/web/p/rubber-sheets/0205537), [RS PRO white silicone sheet 3 mm (205-545)](https://nz.rs-online.com/web/p/rubber-sheets/0205545), [RS PRO white silicone sheet 2 mm (205-543)](https://nz.rs-online.com/web/p/rubber-sheets/0205543), [McMaster-Carr silicone rubber sheet stock](https://mcmaster.com/products/silicone-rubber-sheet-stock), [Polymax](https://www.polymax.co.uk/polymax), [Zoro silicone sheet 24 x 12 in](https://www.zoro.com/zoro-select-rubbersheet-silicone-24inl-12inw-bulk-rs-s50fda-431/i/G302585608/)

Sensors and switches
- [Newegg 100K NTC 3950 5-pack, PTFE, 1 m](https://www.newegg.com/p/14S-00VA-00146), [Fruugo 100K NTC 5-pack, 1 m](https://www.fruugo.ca/5pcs-ntc-3950-100k-temperature-sensor-with-1m-cable-for-3d-printer/p-414426966), [eBay 5 pcs 100K NTC with XH2.54](https://www.ebay.de/itm/232882689097), [Newegg 10K 3950 probe with XH2.54 option](https://www.newegg.com/p/0HZ-01ZU-00029)
- [Littelfuse 59140 series](https://littelfuse.com/products/magnetic-sensors-and-reed-switches/reed-sensors/59140.aspx), [Littelfuse 59135-59150 data sheet (TTI)](https://www.ttieurope.com/content/dam/tti-europe/manufacturers/littelfuse/doc/littelfuse-59135-59140-59141-59145-59150-series-flange-mount-reed-sensors-datasheet-specifications.pdf), [59140-1-S-02-F listing](https://www.datasheets.com/littelfuse/59140-1-s-02-f), [59140-020 listing](https://www.datasheets.com/littelfuse/59140-020)
- [Sharvi KSD9700 150 C 5 A NC](https://sharvielectronics.com/product/ksd9700-250v-5a-150c-plastic-thermostatic-temperature-switch-nc/), [Ampul KSD9700 5 A NC plastic](https://ampul.eu/en/thermostats/6268-thermostat-ksd9700-250v-5a-nc-plastic), [Ampul KSD9700 metal 30 A](https://ampul.eu/en/thermostats/6441-thermostat-ksd9700-250v-30a-nc), [Lowe's KSD9700 2-pack listing](https://www.lowes.com/pd/Unique-Bargains-KSD9700-Thermostat-140-Normally-Close-Temperature-Switch-Thermal-Switch-N-C-10A-Metal-Temperature-Controller-2pcs/7842435)
