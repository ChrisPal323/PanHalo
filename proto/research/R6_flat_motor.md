# R6. The flat fan motor that sits inside the wheel's hub cup

Date: 28 November 2026. Research round R6 of the P1 brief (`proto/PROTO_BRIEF.md`, section 10, low profile). Status: complete as far as search results and the earlier reports can take it. Nothing has been bought, measured or spun.

Files:
- this report;
- `proto/research/R6_flat_motor_candidates.csv`: 19 rows, R3's columns plus the five asked for (height from mounting face to bell face, shaft stub, bell-face screws, base screws and thread depth, lead exit);
- `proto/research/R6_motor_calc.py`: every number in sections 2, 5, 6, 8 and 9 (run it with `python3`; it imports `R3_motor_sizing.py`, which imports `proto/docs/P1_airpath_check.py`, so the duty is exactly R3's);
- `proto/research/R6_search_log.txt`: the 30 searches and what each result said.

## In plain words

1. **The motor: FlyFishRC Flash 2004, 1800 KV** (the maker's "6S" winding). It is a small drone motor: 26.0 mm across, 16.5 mm long including its short 1.5 mm shaft, about 16.5 g with its 150 mm leads.
   - **The maker's page says N52SH magnets**, the 150 C grade the brief asks for.
   - It costs about $15 to $22. WREKD (US) showed it in stock at $20.49. It is not on Amazon.com; Amazon.co.uk has it only from a reseller.
2. **It fits inside the hub cup, and the drum does not grow.** It hangs from the hat with its mounting face at z 29.0. Then:
   - the bell face is at z 15.2;
   - the hub's nose is at z 14.0 (the limit is 13.5);
   - the shaft tip is at z 12.2 (the limit is 11.0).

   These come from the sellers' figures. The split of the 16.5 mm between body and shaft is taken from its smaller sibling, so it must be measured.
3. **The second source: FlyFishRC Flash 1804, 2450 KV.**
   - It is 23.8 mm across, with the same 16.5 mm length, the same 12 × 12 mm base screws, the same 1.5 mm shaft and the same 22 AWG, 150 mm leads.
   - Resellers say N52SH magnets.
   - **The same hat, hub cup, shims and board take it.**
   - Amazon.com sells it singly, through a reseller's bundle listing.
   - It comes from the same maker as the first choice, so for a second maker see item 4.
4. **Another maker that fits: T-Motor F2004, 1700 KV.**
   - Its heights are cross-checked: 13.8 mm body plus a 3.5 mm shaft gives the listed 17.25 mm.
   - It is the most efficient motor found. But no seller states its magnet grade, so it is for induction and the bench until T-Motor confirms SH magnets in writing.
   - **EMAX ECO II 2004** has SH magnets stated by EMAX, and Amazon.com sells it. At 19.2 mm long, though, it is very probably 0.5 to 1.5 mm too tall.
5. **Supply: 9.0 V to the motor driver.** This gives the 30 % speed headroom to both motors:
   - the first choice needs about 8.3 V (9.0 V on cautious assumptions);
   - the second source needs 6.5 to 7.0 V.
   - Both are inside the 6 to 9 V the brief expected.
6. **Top speed is within the driver chip's limit.** The motors have 14 magnet poles, so the headroom speed (11,968 rpm) is 1,396 Hz electrical. The chip's limit is 1,500 Hz.
7. **Heat the motor leaves in the drum (estimates):**
   - on induction: about 0.7 W at Low, 1.0 W at Medium and 1.7 W at High;
   - on gas at High with a loaded filter: 3.5 W.
8. **The honest heat verdict:**
   - Motors with 150 C magnets that fit do exist, on the makers' and sellers' word. Nothing hotter-rated fits.
   - On gas at High, the motor runs about 18 to 35 K hotter than the gas (estimate). So the magnets reach 150 C when the gas at the fan is about 110 to 127 C.
   - The firmware's stop at 130 C exhaust is therefore a little late for High on gas. I recommend three things:
     - leave High above about 110 C exhaust;
     - put a temperature probe on the hat;
     - vent the hub cup.
9. **Heat in the head is over budget on these estimates.** The motor driver plus the step-up converter alone come to about 0.44 W at Low and 0.63 W at Medium. That is the head's whole budget (0.45 and 0.60 W). The board job must check the chip's standing loss.
10. **The hub:**
    - One machined aluminium hub cup. Its 1.2 mm floor is centred on the 1.5 mm shaft and held to the bell face by two flush M2 screws in the bell's holes.
    - The printed wheel bolts to the cup's top flange with three M2 screws into aluminium threads.
    - The wheel is balanced in place on the motor. The head board's accelerometer reads the shaking, and a four-run method needs no position sensor.
    - The trial weights are small pieces of aluminium foil tape on a ring on the underside of the wheel's back plate.
11. **Before the hat, hub cup and wheel are ordered:** buy three Flash 2004 and two Flash 1804, and measure the 16 items in section 10 with calipers.

## Decisions and issues for the lead (details in the sections named)

1. **Adopt the Flash 2004 1800 KV as the fan motor, with the Flash 1804 2450 KV as the second source.**
   - Buy them first (gate W1, as in R3). The hat, hub cup and wheel drawings take their motor dimensions from the measured motor (sections 4, 7, 10).
2. **Motor-driver supply VM = 9.0 V** (section 6.4).
   - If the board can make it adjustable (about 6 to 10 V, set by the firmware), the second source and most running points can use less. That cuts the heat in the head.
3. **Gas, High speed and the magnets** (section 9). The SH magnets reach their 150 C rating at High on gas above about 110 to 127 C gas at the fan (estimate). I propose:
   - a hat temperature probe (NTC);
   - a firmware step-down from High above about 110 C exhaust, or above about 135 C at the hat;
   - vents in the hub cup.

   The bench test with hot air in section 9.4 replaces these estimates.
4. **Head heat budget** (section 6.5).
   - The fan drive alone is estimated at 0.44 W at Low and 0.63 W at Medium, against 0.45 and 0.60 W for everything in the head.
   - The largest single item is the driver chip's standing loss: 0.15 W, R3's estimate. The board job must check it in the datasheet.
5. **Battery current** (section 6.5). This is not mine to decide, but it limits the fan.
   - High on induction takes about 7 W of fan power, which is 2.2 to 2.4 A from the cell. That is more than the 2 A plug rating of brief 10.2.
   - The gas High and headroom points take far more.
   - The fan power cap must be set together with R7's pack.
6. **R3's balance lip on the back plate's top face does not fit.** There is only 1.2 mm to the plate [V4]. The balance ring moves to the eye side at r 24 (section 8).
7. **The fire thermostat on the hat** will read the motor's base temperature. On gas at High that is about 15 to 35 K over the exhaust (estimate).
   - This makes it a useful guard for the magnets.
   - It also means it may open at an exhaust of about 115 to 135 C rather than at a fire (section 9.3).
8. **The driver's continuous current.**
   - The second source (higher KV) needs about 4.4 A rms at the worst headroom point, and the first choice about 3.3 A.
   - The chip's continuous rating is not confirmed: R3 has "8 A peak". This is one more reason for the lower-KV first choice.

## How facts are tagged

| Tag | Meaning |
|---|---|
| [web Sn] | Seen in the text of web search n this round (`R6_search_log.txt` lists the sites). Pages could not be opened; a search result is often a summary of the page |
| [R3], [R5], [V4], [brief] | `R3_fan_motor_driver.md` and `R3_motor_sizing.py`; `R5_hot_filter_and_fan.md`; `cad/PARAMS_v4.md`; `proto/PROTO_BRIEF.md` |
| (est.) | My calculation or estimate; the method is given |
| [recalled] | From engineering memory, not confirmed this round |
| UNCONFIRMED | Not confirmed by a search result or an earlier report: on the founder's check list (sections 10 and 11) |

---

## 1. The space and the rules

Frame [V4]: z = 0 is the dome's top surface at the hole edge. The drum spans z 0.3 to 27.0 and does not change [brief 10.1].

| Item | z (mm) | Source |
|---|---|---|
| Hat top: at most 3.5 above the drum top | 30.5 | [brief 10.2] |
| Hat ceiling (aluminium) | 29.0 to 30.5 (1.5 thick) | this report |
| **Motor mounting face** (against the ceiling's underside) | **29.0** at most | [brief 10.2]; task |
| Plate underside, the hat's flange | 25.5 | [V4] `plate_z` |
| Wheel back plate | 23.5 to 24.3 | [V4] `imp_back_z` |
| **Bell face, design value** | **15.2** | this report (section 5) |
| **Hub nose** (underside of the cup floor, 1.2 thick) | **14.0**: V4 had 14.5; the limit is 13.5 | [V4] `imp_hub_z0`; task |
| **Shaft tip** | **at least 11.0** | task |
| Inlet guard | 9.5 to 10.0 | [V4] `guard_z` |

| Radial item | r (mm) | Source |
|---|---|---|
| Hub cup outside | 16.0 in V4 (may grow to 17.5) | [V4] `imp_hub_r`; task |
| Hat | within 17 | [brief 10.2] |
| Motor, wanted / most | 13.0 / 14.0 (diameter 26 / 28) | task |

**How the stack is worked** (`R6_motor_calc.py`, `stack()`):
- bell face = 29.0 − shim − H, where H is the height from the mounting face to the bell face;
- nose = bell face − 1.2;
- tip = bell face − stub.

Shims (0.1 to 1.0 mm) between the motor's base and the hat ceiling can only lower a motor. So the hat is drawn for the tallest body that fits without a shim (13.8 mm, T-Motor F2004). That puts the bell face at z 15.2 for every motor.

---

## 2. The duty (from `R3_motor_sizing.py`, run unchanged; `R6_motor_calc.py` section 1)

| Point | Gas at the fan | Speed (rpm) | Shaft torque (mN·m) | Shaft power (W) |
|---|---|---|---|---|
| Induction Low, clean / filter due | 80 C | 4,276 / 5,021 | 2.47 / 3.12 | 1.10 / 1.64 |
| Induction Medium, clean / filter due | 72 C | 5,092 / 5,866 | 3.67 / 4.56 | 1.96 / 2.80 |
| Induction High, clean / filter due | 63 C | 6,720 / 7,525 | 6.70 / 8.09 | 4.71 / 6.37 |
| **Highest design speed: gas, High, filter due** | 125 C | **9,206** | 10.06 | 9.70 |
| **30 % headroom (a), weak wheel** (sizes the supply) | 125 C | **11,968** | 9.68 | 12.13 |
| 30 % headroom (b), the expected wheel run 1.3 × faster (upper bound) | 125 C | 11,968 | 17.01 | 21.32 |
| Induction headroom (a): High filter due × 1.3 / High clean × 1.3 (ruling 7.1's 8,737) | 63 C | 9,782 / 8,737 | 7.78 / 6.44 | 7.97 / 5.89 |

Notes:
- These are R3's numbers [R3]: the printed wheel at 0.85 of its target curve, a fan efficiency of 0.35 (0.28 for a rough wheel), and the 3.0 mm pleat pitch.
- **Headroom (a)** is the reading that matters: the real wheel turns out weaker and needs 1.3 × the speed for the same air. Air power stays the same. With the rough-wheel efficiency, the shaft power is the design point's 12.13 W, so the torque at 1.3 × the speed is 9.68 mN·m.
- **Headroom (b)** keeps the expected wheel and runs it 1.3 × faster, which means more air and 2.2 × the power. No power cap allows it; it is shown as an upper bound.
- **Brief 10.5** stops the fan at 130 C exhaust, so 125 C gas at the fan is about the top case. R5's glass F9 option would raise the headroom speed to 12,590 rpm, which is 1,469 Hz electrical (section 6.4).

---

## 3. What was looked at, and what the listed heights include

Every motor below is a row in the CSV with its sources.

| Class | Models looked at | Magnets stated | Fits the stack? | Verdict |
|---|---|---|---|---|
| **2004, 1.5 mm T-mount** | **FlyFishRC Flash 2004 1800 / 2900 KV** | **N52SH, maker page** [web S26] | Yes on listed figures (H 13.5 est.) | **First choice (1800 KV)** |
| 1804, 1.5 mm T-mount | **FlyFishRC Flash 1804 2450 KV** | **N52SH, resellers** [web S9, S20] | Yes (H 13.5 [web S10]) | **Second source** |
| 2004, 1.5 mm T-mount | T-Motor F2004 1700 / 3000 KV | Not stated [web S19] | Yes (H 13.8 [web S24]) | Different maker; induction and bench |
| 2004, 1.5 mm | BETAFPV 2004 1700 / 3000 KV | Not stated [web S1] | Yes, if 17.2 includes the stub | Fallback (Amazon.de) |
| 2004, 1.5 mm T-mount | EMAX ECO II 2004 1600 / 2000 / 2400 / 3000 KV | **N52SH, EMAX USA shop** [web S14] | Probably not: 19.2 overall | Conditional: measure one |
| 2004, 1.5 mm | VCI SPARK 2004 3000 KV | N52SH, seller [web S26] | Dimensions not found | Not chosen |
| 2005, 1.5 mm | iFlight XING 2005 | N52H [web S7] | No (H about 15.0; OD 26.8) | Rejected |
| 2004, M5 | BrotherHobby Avenger SE / LR 2004 | N52H [web S5] | No (body 15.9; nut) | Rejected |
| 2004 | Axisflying C204 / AF204; NewBeeDrone FLOW 2004 | N52H [web S18, S19] | - | Rejected |
| 2004 | Diatone Mamba Toka, Flywoo, GEPRC GR2004 | Nothing found | - | Not evaluated |
| 1806, 1.5 mm | iFlight XING2 1806 | Not in results | Probably too tall (6 mm stator) | Not chosen |
| 1404 | FlyFishRC Flash 1404 4500 KV; Foxeer Datura; iFlight XING2 1404 | N52SH (Flash); N52H (others) [web S9] | Would fit | Rejected: KV 3,000 to 4,600 gives 2.1 to 3.2 mN·m per A, too much current |
| 1504 / 1505 / 1604 / 1507.5 | Hypershot 1507.5 seen | No SH grade found [web S9, S26] | - | Rejected (KV and current, grade) |
| 2104 / 2203.5 | - | Not found with SH | Bells about 26.5 to 28 (recalled) | Not found |
| Flatter | Gimbal motors; CD-ROM spindles; maxon EC 20 / EC 32 flat | - | - | Rejected: gimbal motors 2,600 rpm free at 12 V [R3]. CD-ROM motors have no data or rating [recalled]. maxon EC 20 flat has too little torque and EC 32 flat is 32 mm across; winding limit about 125 C [recalled] |
| 2205 | Scorpion SII-2205 [R3] | 200 C, maker | No: 23 mm | Withdrawn [brief 10.2] |

**What the listed heights include.**
- **T-Motor F2004:** the listed Ø24.3 × 17.25 mm [web S2] includes the shaft stub. Body 13.8 mm [web S24] plus shaft 3.5 mm [web S12] = 17.3 mm. This is the only cross-check found.
- **FlyFishRC Flash 1804:** "16.5 × 23.8" [web S10, S15, S25] is length × diameter in FlyFishRC's format. One listing gives the body as 13.5 mm and the shaft as Ø1.5 mm [web S10]. So the 16.5 mm includes a stub of about 3.0 mm.
- **FlyFishRC Flash 2004:** "16.5 × 26" [web S27], read the same way (a 20 mm stator cannot sit in a 16.5 mm bell). No split between body and stub was found. I take the 1804's split (13.5 + 3.0) because the overall length and the shaft are the same (est., UNCONFIRMED).
- **BETAFPV 2004:** 24.6 × 24.6 × 17.2 mm with a 3.8 mm shaft [web S1]. Whether the 17.2 includes the shaft is not stated. Read like T-Motor's, the body is 13.4 mm (est.).
- **EMAX ECO II 2004:** 24.7 × 19.2 mm [web S3, S11]. EMAX's other listings (2306, 2207) give an overall length that includes the shaft [web S24]. The EMAX user manual has a drawing with the split, but it is an image that could not be read [web S22]. To fit, it would need H of 14.3 mm or less and H + stub of 18.0 mm or less. With 19.2 overall, that is unlikely (section 5).
- No maker's dimension drawing could be read for any of these motors. Every height here must be measured (section 10).

---

## 4. First choice and second source: what the CAD needs

### 4.1 FlyFishRC Flash 2004 1800 KV (first choice)

| Item | Value for the CAD | Source and spread |
|---|---|---|
| Bell outside diameter | **26.0** | [web S27], one figure. The cup is drawn to take up to 26.6 |
| Overall length, mounting face to shaft tip | **16.5** | [web S27], all listings agree |
| Mounting face to bell face (H) | **13.5** | (est.) from the Flash 1804 split; UNCONFIRMED. The hat takes 12.8 to 13.8 with shims (14.3 with the wheel 0.5 lower) |
| Shaft stub beyond the bell face | **3.0**, Ø1.50 | 3.0 (est.); Ø1.5 "T-Mount" [web S28: drone-fpv-racer; Banggood title] |
| Bell-face screws | **2 × M2 on 5.0 mm centres across the shaft** (the "T-mount") | T-mount reading [web S1, S6, S30]. The FlyFishRC drawing was not seen; UNCONFIRMED for this motor |
| Base screws | **4 × M2 on a Ø12.0 bolt circle** ("12 × 12") | 12 × 12 [web S27]. "Mounting axis Ø12 mm" on the Flash 1804 listing [web S15]. I read "12 × 12" as holes 12 mm apart across the centre [recalled convention]; if it meant a 12 mm square, the circle would be Ø16.97. MEASURE |
| Base thread depth | UNCONFIRMED; expect 2.0 to 3.0 (est.) | EMAX's kit screws (M2 × 6, 7.5, 8.5 for 3 to 6 mm arms) suggest about 2 to 2.5 usable [web S3] |
| Bearing shaft | about 3 mm (est., as the EMAX 2004 and T-Motor F2004 [web S2, S3]) | UNCONFIRMED |
| Stator, poles | 20 × 4 mm, 12N14P (7 pole pairs) | [web S27] |
| KV | 1,800 rpm/V | [web S27] |
| Magnets | N52SH (150 C grade) | [web S26], maker page flyfish-rc.com. Ask the maker in writing for this KV |
| Winding wire | "220 deg" wire on the Flash 1804 listing | [web S20]; for this model UNCONFIRMED |
| Bearings | NMB on the Flash family (1804, 1404) | [web S9, S20]; size and grease UNCONFIRMED |
| Leads | 22 AWG, 150 mm; ends bare and tinned, no plug (usual for these motors) | Gauge and length [web S27]; ends [recalled], UNCONFIRMED |
| Lead exit | Radially from the side of the base, at the mounting face (the usual layout) | [recalled]; MEASURE the angle against the screw holes |
| Mass | 16 to 16.6 g with 150 mm leads | [web S27] (V4 counted 18.0 g) |
| Winding resistance, no-load current | Not published. Estimates: 0.18 Ω (0.15 to 0.22) and 0.51 A at 10 V (0.38 to 0.62) | (est.) from EMAX ECO II 2004 (0.200 Ω and 0.5 A at 1,600 KV [web S4]) and T-Motor F2004 (0.221 Ω, 0.38 A at 1,700 KV [web S2]) |
| Price | €17.90 (drone-fpv-racer); $20.49 in stock (WREKD); $21.99 (Pyrodrone, 2900 KV page); about $14 to $15.50 (Banggood); £15.10 to £15.50 (yourfpv.co.uk) | [web S28], 28 November 2026 |
| Shops | No Amazon.com listing found [web S29]; amazon.co.uk B0FVF9LS6C (reseller "ZYJOZMD") [web S27]. **In stock in the results: WREKD (US) only.** Listed with a price, stock not shown: Pyrodrone (US), RaceDayQuads (US), Banggood, drone-fpv-racer (EU), yourfpv.co.uk. A second shop with stock is UNCONFIRMED | [web S27, S28] |
| Link | https://www.flyfish-rc.com/products/flash-2004-1800kv-2900kv-fpv-motor | maker |

### 4.2 FlyFishRC Flash 1804 2450 KV (second source)

| Item | Value for the CAD | Source and spread |
|---|---|---|
| Bell outside diameter | **23.8** | [web S10, S15, S25] |
| Overall length | **16.5** | [web S10, S15, S25] |
| H, mounting face to bell face | **13.5** | [web S10], one listing (brushlessmotorsparade) |
| Shaft stub | **3.0** (16.5 − 13.5), Ø1.5, "T-Mount" | [web S10, S15] |
| Bell-face screws | T-mount. FlyFishRC ships it with HQ T4x2x3 props: hub Ø9.8, holes "2/1.5/2" [web S30]. Read as 2 × M2 on 5.0 mm | [web S15, S30]; MEASURE |
| Base screws | 4 × M2, 12 × 12, "mounting axis Ø12 mm" | [web S15] |
| Stator, poles, KV | 18 × 4 mm, 12N14P, 2,450 rpm/V | [web S10] |
| Magnets | "N52SH heat resistant magnets" (one reseller writes "N52HS") | [web S9, S20]; the maker's page was not seen: ask in writing |
| Winding wire | "220 deg high temperature resistant copper wire" | [web S20] |
| Bearings | NMB | [web S9, S20] |
| Leads | 22 AWG, 150 mm | [web S10] |
| Mass | 14 g with short leads | [web S10, S15] |
| Winding resistance, no-load current | Not published. Estimates: 0.12 Ω (0.09 to 0.16) and 0.65 A at 10 V | (est.) |
| Price | $15.89 in stock and $19.49 (RaceDayQuads); $20.99 (Pyrodrone) | [web S25], 28 November 2026 |
| Shops | **Amazon.com B0DR8PRZ44**, a reseller listing ("4 LR Deadcat Frame with Flash 1804 ... (1PC 1804 2450 Motor)") with a single-motor option [web S29]. Also RaceDayQuads, Pyrodrone, MyFPV, rotorama, rotorvillage.ca, unmannedtechshop, Banggood | [web S10, S15, S20, S25, S29] |
| Link | https://www.flyfishrc.com/en/product/Flash-1804-2450KV-3500KV-Freestyle-Motor | maker |

### 4.3 For comparison: T-Motor F2004 1700 KV (different maker)

| Item | Value | Source |
|---|---|---|
| Bell outside diameter | 24.3 | [web S2, S24] |
| Overall / body / shaft | 17.25 / 13.8 / 3.5 (Ø1.5 T-mount stub) | [web S2, S24, S12] |
| Base | 12 × 12 | [web S8] (one retailer) |
| Winding resistance, no-load current | 0.221 Ω; 0.38 A at 10 V | [web S2] |
| Leads | 24 AWG, 130 mm | [web S8] |
| Mass | 16.4 g without leads | [web S2, S8] |
| Magnets | Not stated | [web S19] |
| Link | https://shop.tmotor.com/products/cinewhoops-drones-fpv-brushless-motor-f2004 | maker shop |

---

## 5. The stack for each motor (`R6_motor_calc.py` section 3)

The hat ceiling's underside is at z 29.0. The hat is drawn for H = 13.8, so the bell face is at z 15.2 with shims. The cup floor is 1.2 thick.

| Motor | OD | H | Stub | Shim | Bell face z | Nose z (≥ 13.5) | Tip z (≥ 11.0) | Result |
|---|---|---|---|---|---|---|---|---|
| **Flash 2004 (first choice)** | 26.0 | 13.5 (est.) | 3.0 (est.) | 0.3 | 15.2 | 14.0 | **12.2** | **Fits** |
| **Flash 1804 (second source)** | 23.8 | 13.5 | 3.0 | 0.3 | 15.2 | 14.0 | 12.2 | **Fits** |
| T-Motor F2004 | 24.3 | 13.8 | 3.5 | 0 | 15.2 | 14.0 | 11.7 | Fits |
| BETAFPV 2004 | 24.6 | 13.4 (est.) | 3.8 | 0.4 | 15.2 | 14.0 | 11.4 | Fits (if 17.2 includes the stub) |
| EMAX ECO II 2004, if 14.7 + 4.5 | 24.7 | 14.7 | 4.5 | 0 | 14.3 | 13.1 | 9.8 | **Does not fit**: nose 0.4 and tip 1.2 too low; the wheel sits 0.9 lower |
| EMAX ECO II 2004, if 15.7 + 3.5 | 24.7 | 15.7 | 3.5 | 0 | 13.3 | 12.1 | 9.8 | Does not fit |
| iFlight XING 2005 | 26.8 | 15.0 | 4.0 | 0 | 14.0 | 12.8 | 10.0 | Does not fit; tip on the guard |
| BrotherHobby Avenger LR 2004 | 24.6 | 15.9 | about 8 (M5) | 0 | 13.1 | 11.9 | 5.1 | Does not fit |
| Scorpion SII-2205 [R3] | 27.9 | 23.0 | about 16 | 0 | 6.0 | 4.8 | −10 | Does not fit (withdrawn) |

**What the one hat absorbs:**
- H from 12.8 to 13.8 at the design bell face, with shims of 1.0 down to 0;
- H up to 14.3 if the whole wheel may sit up to 0.5 mm lower (the nose then reaches its 13.5 limit);
- a stub of up to 4.2 at the design bell face.

**What clears, for the first choice:**
- The shaft tip clears the guard top (z 10.0) by 2.2 and the 11.0 rule by 1.2.
- The nose is 4.0 above the guard.
- The back plate keeps V4's 1.2 mm running gap to the plate.
- Radially, the 26.0 bell has 1.0 mm to the cup's inside (Ø28.0) and 0.8 mm to the hat pocket (Ø27.6).

---

## 6. Electrical: current, losses, supply voltage, frequency, heat (`R6_motor_calc.py` section 2)

### 6.1 Method (estimates)

- **Drive.** Field-oriented control with no field-weakening current (the MCF8316A [R3]).
- **Converting the hobby KV.** Hobby KV is measured with a six-step speed controller at no load. That puts the peak line-to-line back-EMF at 1.047 × rpm / KV. With sine currents the torque is 0.907 × (9.549 / KV) × peak phase current, and the copper loss is 1.5 × I_pk² × (Rm / 2) (est.; textbook relations [recalled]).
- **Torque constant.** "Hobby" value: 9.549 / KV in N·m per A. It is 5.31 mN·m/A for the first choice and 3.90 for the second.
- **Iron, bearing and air drag loss.** Scaled from the maker's no-load current: P = Io × 10 V at KV × 10 V, times (rpm / no-load rpm)^1.5. R3 used the same rule.
  - Exponent 1.3 gives more loss at our speeds, 1.8 less. The tables show the spread in brackets. It is wide, because our speeds are a quarter to a half of the no-load speed where the makers measure.
  - Neither FlyFishRC motor has a published no-load current. I used 2.1e-6 W/rpm^1.5 for the 2004, between EMAX's 2.47e-6 and T-Motor's 1.70e-6, and 0.81 of that for the 1804 (smaller iron) (est.).
- **Hot motor.**
  - The magnets are taken at the gas temperature + 15 K on induction and + 20 K on gas.
  - Torque per amp falls 0.12 % per K [recalled NdFeB coefficient]; copper resistance rises 0.393 % per K.
  - The current is drawn by the shaft torque plus the drag torque.
- **Driver.** 0.07 Ω per switch hot (R3's 0.14 Ω for high plus low side), 2 % switching and 0.15 W standing loss [R3 est.].
- **Supply needed.** Phase voltage = back-EMF + current × (R/2 + switch), plus the inductive drop at right angles.
  - The inductance is not published. I used 30 µH line-to-line at 2,000 KV for a 20 × 4 stator, scaled with (2,000 / KV)² (est.). Halving or doubling it changes the answer by 0.1 to 0.3 V.
  - The driver is taken to use 95 % of VM as line-to-line peak (est.; the chip's real limit is UNCONFIRMED).
  - 0.08 Ω is allowed for the supply path (thermostat, fuse, shunt) (est.).

### 6.2 First choice: Flash 2004 1800 KV

| Point | rpm | Peak / rms phase current (A) | Copper loss (W) | Iron + friction (W) [range] | Heat left in the drum (W) | Motor efficiency [range] | Driver (W, in the head) | VM needed (V) | Electrical frequency (Hz) |
|---|---|---|---|---|---|---|---|---|---|
| Induction Low clean | 4,276 | 0.86 / 0.61 | 0.13 | 0.59 [0.38-0.78] | **0.71** | 61 % [54-70] | 0.26 | 3.1 | 499 |
| Induction Low due | 5,021 | 1.03 / 0.73 | 0.18 | 0.75 [0.51-0.96] | 0.93 | 64 % [58-71] | 0.31 | 3.6 | 586 |
| Induction Medium clean | 5,092 | 1.15 / 0.81 | 0.22 | 0.76 [0.52-0.98] | **0.98** | 67 % [61-74] | 0.35 | 3.7 | 594 |
| Induction Medium due | 5,866 | 1.37 / 0.97 | 0.31 | 0.94 [0.67-1.18] | 1.26 | 69 % [65-75] | 0.43 | 4.3 | 684 |
| Induction High clean | 6,720 | 1.85 / 1.31 | 0.56 | 1.16 [0.86-1.41] | **1.71** | 73 % [70-78] | 0.64 | 5.1 | 784 |
| Induction High due | 7,525 | 2.18 / 1.54 | 0.77 | 1.37 [1.06-1.63] | 2.14 | 75 % [72-78] | 0.82 | 5.7 | 878 |
| Highest design: gas High due | 9,206 | 2.91 / 2.06 | 1.68 | 1.86 [1.52-2.12] | **3.54** | 73 % [71-76] | 1.30 | 7.2 | 1,074 |
| Headroom (a), gas | 11,968 | 2.88 / 2.04 | 1.65 | 2.75 [2.43-2.98] | 4.40 | 73 % [72-75] | 1.35 | 9.0 (cold) | **1,396** |
| Headroom (b), gas (upper bound) | 11,968 | 4.66 / 3.30 | 4.32 | 2.75 | 7.07 | 75 % | 3.00 | 9.8 (cold) | 1,396 |
| Induction headroom (a), 9,782 rpm | 9,782 | 2.16 / 1.53 | 0.76 | 2.03 | 2.79 | 74 % | 0.86 | 7.2 | 1,141 |

### 6.3 Second source: Flash 1804 2450 KV (Kt 3.90 mN·m/A)

| Point | rpm | Peak / rms current (A) | Copper (W) | Iron + friction (W) [range] | Heat in drum (W) | Motor efficiency | Driver (W) | VM needed (V) |
|---|---|---|---|---|---|---|---|---|
| Induction Low clean | 4,276 | 1.09 / 0.77 | 0.14 | 0.48 [0.28-0.67] | 0.61 | 64 % [57-74] | 0.31 | 2.4 |
| Induction Medium clean | 5,092 | 1.48 / 1.04 | 0.24 | 0.62 [0.39-0.85] | 0.86 | 69 % [63-77] | 0.43 | 2.9 |
| Induction High clean | 6,720 | 2.42 / 1.71 | 0.64 | 0.94 [0.64-1.21] | 1.58 | 75 % [71-80] | 0.89 | 4.0 |
| Induction High due | 7,525 | 2.87 / 2.03 | 0.89 | 1.11 | 2.00 | 76 % | 1.18 | 4.5 |
| Highest design: gas High due | 9,206 | 3.84 / 2.72 | 1.95 | 1.50 | 3.46 | 74 % | 1.96 | 5.7 |
| Headroom (a), gas | 11,968 | 3.79 / 2.68 | 1.90 | 2.23 | 4.12 | 75 % | 1.98 | 7.0 (cold) |
| Headroom (b), gas | 11,968 | 6.21 / 4.39 | 5.10 | 2.23 | 7.33 | 74 % | 4.77 | 7.9 (cold) |

### 6.4 The lowest supply voltage, and the others compared

The VM needed for the 30 % headroom (a), in volts:
- "Cautious" assumes cold magnets, a KV 5 % low, hot copper and 95 % of VM used.
- "Realistic" assumes hot magnets on gas, the same KV and copper, and the larger of the gas and induction headroom.
- A 5 % margin is added to the realistic figure.

| Motor | Cautious | Realistic | Headroom (b), realistic | Recommended VM |
|---|---|---|---|---|
| **Flash 2004 1800 KV** | 9.0 | 7.9 (gas) / 6.8 (induction) | 8.7 | **8.3 to 9.0 → 9.0 V** |
| **Flash 1804 2450 KV** | 7.0 | 6.2 / 5.3 | 7.1 | 6.5 to 7.0 (runs on 9.0) |
| T-Motor F2004 1700 KV | 9.5 | 8.3 / 7.1 | 9.2 | 8.7 to 9.5 |
| EMAX ECO II 2004 2000 KV | 8.2 | 7.2 / 6.2 | 8.0 | 7.6 to 8.2 |
| EMAX ECO II 2004 1600 KV | 9.9 | 8.7 / 7.5 | 9.5 | 9.1 to 9.9 |
| Flash 2004 2900 KV | 6.1 | 5.4 / 4.6 | 6.3 | 5.7 to 6.1 |

- **A fixed VM of 9.0 V takes both chosen motors.**
- At 9.0 V the first choice also nearly covers headroom (b) on gas (8.7 V realistic).
- An adjustable VM (6 to 10 V, set by the firmware from the back-EMF that the driver measures) would let every lower point run at less voltage. That cuts the step-up converter's loss.
- **Electrical frequency.** Every candidate is 12N14P (7 pole pairs). At 11,968 rpm that is 1,396 Hz, 93 % of the MCF8316A's 1,500 Hz [R3]; the limit is reached at 12,857 rpm. R5's glass F9 case (12,590 rpm) is 1,469 Hz, 98 % of the limit. That is too close; it is one more reason to keep R5's 46 Pa rule.

**Why the 1800 KV is chosen over the 2450 KV and the 2900 KV.**
- The head-board heat is set by current (section 6.5). The 1800 KV draws the least current of the SH motors, and so the least driver loss: 0.35 W at Medium against 0.43 W and 0.57 W.
- At the worst point it also stays nearer the chip's current rating: 3.3 A rms at headroom (b), against 4.4 and 5.3 A.
- The higher VM it needs costs about 0.01 to 0.05 W more in the step-up converter (est.).

### 6.5 Heat in the head from the fan drive (for the board job)

| Motor | Low: driver + step-up = total | Medium: driver + step-up = total |
|---|---|---|
| **Flash 2004 1800 KV** | 0.26 + 0.18 = **0.44 W** | 0.35 + 0.29 = **0.63 W** |
| Flash 1804 2450 KV | 0.31 + 0.18 = 0.49 W | 0.43 + 0.28 = 0.72 W |
| T-Motor F2004 1700 KV | 0.24 + 0.17 = 0.41 W | 0.32 + 0.27 = 0.59 W |

- The step-up converter is taken at 92 % (est.; the board job's number).
- The brief's budget is 0.45 W at Low and 0.60 W at Medium **for everything in the head**. On these estimates the fan drive alone uses it all.
- The driver's standing loss (0.15 W, R3's estimate) is the biggest single item. It must come from the MCF8316A datasheet's supply current.
- **Battery current.** High on induction needs about 7.1 W of fan electrical power (motor plus driver). With the step-up converter and the rest of the board, that is about 2.2 A at 3.7 V and 2.4 A at 3.3 V from the cell. That is above the 2 A plug rating in brief 10.2 (est.). Gas High (about 14.5 W) and the headroom points are far beyond it. The fan power cap belongs to the lead together with R7's pack.

### 6.6 Heat the motor leaves in the drum

This is the motor's own loss (iron + friction + copper), first choice:
- induction: 0.71 W at Low, 0.98 W at Medium, 1.71 W at High (2.14 W with a loaded filter);
- gas: 3.54 W at High with a loaded filter.

The air through the wheel carries most of it away. Part goes through the hat into the drum top and the neck (estimate: a third to a half, section 9.2). V4 assumed a flat custom motor; the thermal model should take these figures.

---

## 7. One hat and one hub cup for both motors

### 7.1 What is common and what differs

| Interface | Flash 2004 | Flash 1804 | One design? |
|---|---|---|---|
| Base screws | 4 × M2, 12 × 12 | 4 × M2, 12 × 12 | **Yes**, if both measure the same (expected) |
| Mounting face to bell face | 13.5 (est.) | 13.5 | **Yes**: the same 0.3 mm shim. Any difference up to 1.0 mm is taken by the shim set |
| Bell-face screws | T-mount (read as 2 × M2 on 5.0) | T-mount | **Yes**, if both measure the same. If one has 4 holes, the cup floor gets all four |
| Shaft stub | Ø1.5 × 3.0 | Ø1.5 × 3.0 | **Yes**: the same Ø1.50 H7 centre bore |
| Bell outside diameter | 26.0 | 23.8 | **Yes**: the cup (Ø28.0 inside) and the hat pocket (Ø27.6) are sized for 26.0. The 1804 just has more clearance. The hub cup does not locate on the bell's outside, so its diameter does not matter |
| Leads | 22 AWG, 150 mm | 22 AWG, 150 mm | **Yes** |
| Lead exit angle | UNCONFIRMED | UNCONFIRMED | **Slot in the hat ceiling: drawn once both are measured.** If they differ, cut the slot wide enough for both angles (about 30° of arc), or make two hats (an aluminium part of a few dollars) |
| Supply | 8.3 to 9.0 V | 6.5 to 7.0 V | **Yes**: 9.0 V |

The T-Motor F2004 (Ø24.3, H 13.8, stub 3.5, 24 AWG) also fits the same hat with no shim, and the same cup. The push-in terminals on the head board must then take 24 AWG as well as 22 AWG.

### 7.2 The hat (machined aluminium, replaces V4's flat plate)

| Feature | Value | Why |
|---|---|---|
| Material | 6061-T6, black anodised (as the plate) | Conducts motor heat; JLCCNC [R1] |
| Flange (the old plate) | Ø40 × 1.5, z 25.5 to 27.0 | [V4] `plate_r`, `plate_z` |
| Pocket | Ø27.6 inside, from z 25.5 up to the ceiling's underside at **z 29.0** | 0.8 mm radial clearance to the 26.0 bell, which rotates up into the pocket |
| Boss and ceiling | Boss Ø30.0 outside (r 15.0, inside the brief's r 17), wall 1.2; ceiling 1.5 thick, top at **z 30.5** | 3.5 above the drum top [brief 10.2] |
| Motor screws | 4 × Ø2.2 with a 90° countersink Ø4.0, on a Ø12.0 circle; ISO 10642 M2 countersunk A2, length chosen at the gate | **Length = 1.5 (ceiling) + shim + engagement; engagement = the measured usable depth − 0.3** (M2 × 4 gives 2.2 with a 0.3 shim). A screw that is too long ruins the winding [R3 5.1] |
| Centre relief | Ø7.0 through the ceiling | Clears the rotating shaft end and its clip or screw (EMAX retains its shaft with a screw and washer [web S23]). Cover it on top with aluminium tape if open |
| Lead slot | 4.6 wide (three 22 AWG leads, about 1.4 each [recalled]), radial from r 8.5 out to the pocket wall, at the measured lead angle | The leads leave the base sideways and turn up through the slot. Seal with the grommet (R3) or high-temperature silicone |
| Shim set | Laser-cut stainless rings, OD 16, ID 8, 4 × Ø2.2 on Ø12: 0.1, 0.2, 0.3, 0.5 mm | Brings the bell face to z 15.2 for any H from 12.8 to 13.8 |
| Thermal | Thermal paste between the base, the shim and the ceiling; an NTC bead on the boss's top | Section 9 |

### 7.3 The hub cup (machined aluminium), and how it centres and fastens

R3's adapter clamped a 3 mm shaft. These motors have a 1.5 mm stub and threaded holes in the bell face, so the fixing changes. I recommend that the aluminium part becomes the whole hub cup, not a small disc.

| Feature | Value | Why |
|---|---|---|
| Material | 6061-T6, clear anodised | Threads in metal, not nylon, at 125 C; conducts the motor's heat to the inflow |
| Floor | 1.2 thick, **z 14.0 to 15.2**; its underside is the hub's nose | Task: "floor about 1.2 mm under the bell face" |
| **Centring** | **Bore Ø1.50 H7 (+0.010 / 0) through the floor, on the shaft stub** | The same datum the motor's own propellers use. A 0.010 mm clearance on a 21 g rotor is at most 0.21 g·mm, and it is balanced out in place (section 8) |
| **Fastening to the bell** | **2 × M2 countersunk A2 from below**, in Ø2.2 holes with 90° countersinks Ø4.0 on 5.0 mm centres. Heads flush with the nose. Screw reach into the bell = length − 1.2, at most the measured depth − 0.3 | The T-mount holes. Medium threadlocker rated 150 C or more [recalled class] |
| Not used for centring | The bell's outside diameter | Its runout to the bearings is not known. Locating on it as well as on the shaft would over-constrain the part |
| Bell-face boss | A recess Ø9 × 0.3 in the floor's top face, if the bell face has a raised centre | To be confirmed at the gate |
| Wall | Ø28.0 inside (1.0 radial clearance to the 26.0 bell), 1.0 thick, so **r 15.0 outside** (V4's cup was r 16.0) | Fits inside the 16.0 / 17.5 allowance |
| Top flange | z 21.2 to 22.7 (1.5 thick), r 15.0 to 19.0, with 3 × M2 tapped through on Ø34 at 120°; index mark at hole 1 | Carries the printed wheel |
| Printed wheel at the hub | The back plate is thickened to a hub ring z 22.7 to 24.3 (1.6) between r 15.2 and 19.5. 3 × M2 × 3 countersunk from above, heads flush at z 24.3 | Keeps V4's 1.2 mm gap to the plate. The wheel and cup are screwed together first, then fitted to the motor from below |
| Vents (option) | Openings in the floor that match any windows in the bell face (measure), and 8 × Ø1.5 in the wall just under the flange | Spinning pumps air through the motor: about 28 Pa at Medium and 90 Pa at gas High between r 6 and r 15.5 (est., `R6_motor_calc.py`). This lowers the motor's temperature rise (section 9) |
| Mass | about 5 g (est.) | |

**Assembly order:**
1. Screw the wheel to the cup (index marks aligned).
2. Screw the motor to the hat with its shims.
3. Push the cup over the shaft stub until the floor sits on the bell face, and fit the two M2 screws from below (the lower drum is off).
4. Turn by hand: nothing may rub.
5. Balance (section 8).
6. Fit the lower drum.

The alternative, R3's small disc adapter under a printed cup, would put the wheel's screws into nylon at 125 C. It is not recommended.

---

## 8. Balancing an 80 mm printed wheel to 0.2 g·mm at up to 9,000 rpm

**The numbers (`R6_motor_calc.py` section 4):**
- 0.2 g·mm at 9,000 rpm is a rotating force of 0.18 N; 1 g·mm is 0.89 N.
- On a wheel plus cup of about 21 g, 0.2 g·mm means the centre of mass is 9.5 µm off the axis. That is balance grade G9 at 9,000 rpm, between G6.3 and G16.
- An as-printed wheel is likely 0.3 to 2 g·mm out (est.). The cup's 1.5 mm bore alone allows up to 0.21 g·mm.
- So **the balance is done on the assembled rotor, on the motor, in place**, and never undone. The wheel is a thin disc (axial length less than half its diameter), so one correction plane is enough [recalled ISO practice].

**Where the trial and correction weights go:**
- R3's lip on the back plate's top face does not fit: the back plate's top is only 1.2 mm under the plate [V4].
- The ring goes on the **eye side (underside) of the back plate at r 23 to 24**, just inside the blade roots (leading edges at r 27). It is a printed lip 1.0 thick × 1.5 high, with 24 tick marks (every 15°) and a zero mark at hub screw 1.
- Weights stick to the lip's **inner face**, so the spin (2,170 g at r 24 and 9,000 rpm) presses them onto it.
- The ring can be reached from below through the eye when the lower drum is off.
- At r 24, 0.2 g·mm is 8.3 mg and 1 g·mm is 42 mg.
- **Weights:** pieces of aluminium foil tape with an adhesive rated 150 C or more [recalled class; check the tape's rating]. A 10 × 15 mm piece of 0.05 mm foil weighs about 26 mg (0.63 g·mm at r 24) (est.). Cut smaller pieces for the fine trim. For the trial weight, weigh a 10 × 150 mm strip and divide by ten.

**How the unbalance is read: the head board's accelerometer and the four-run method.**
- The driver gives no once-per-turn mark: its speed pulses are per electrical cycle, seven per turn. So the firmware measures only the **size** of the once-per-turn shaking, and the four-run method finds the angle.

**The four runs, at one balance speed:**
1. Run as found (amplitude A0).
2. Run with a trial weight at the 0° mark (A1).
3. Move it to 120° (A2).
4. Move it to 240° (A3).

**The firmware then computes:**
- the trial weight's effect T = √((A1² + A2² + A3²) / 3 − A0²);
- the angle of the unbalance from the three equations Ak² = A0² + T² + 2·A0·T·cos(φ − θk), in a least-squares fit;
- **the correction: mass = trial mass × A0 / T, at φ + 180°.**

`four_run()` in `R6_motor_calc.py` does this. Its self-test recovers 39.4 mg at 255.0° exactly.

**Balance speed and sensitivity:**
- Use about 6,000 rpm (100 Hz) with the lid on a soft foam pad.
- There, 0.2 g·mm shakes a free 1.3 kg lid by about 6 mg (3.5 mg at 4,500 rpm, 14 mg at 9,000 rpm) (est.). The head may see more through the neck.
- This is well within a ±2 g accelerometer's reach with narrow-band averaging (est.).
- Run with the lower drum off and a guard ring round the wheel, or with the drum fitted if the eye can be reached through the guard.

**What the firmware should report** (command `BAL <rpm>`, and logged at each fan speed in normal use):
1. The speed held (from the driver) and its spread during the measurement.
2. The once-per-turn amplitude in mg on each axis (x, y in the wheel's plane, z along the axis) and combined in the plane. Find it by fitting a sine at the measured rotation frequency (Goertzel or least squares) over about 4,096 samples at 1.6 kHz, in 4 blocks. Report the mean and the spread between blocks.
3. The amplitudes at 2× (misalignment, looseness), 7× (electrical), 11× (blade passing) and the broadband RMS, for diagnosis.
4. After the four runs: the correction in mg and degrees from mark 0, in the direction of rotation. Also the influence coefficient (mg of shaking per g·mm), so that later runs can be read in g·mm.
5. A health log: the once-per-turn level at each speed, every run. A rise means the wheel is creeping or loosening at heat, or a bearing is going.

**Before the wheel goes on:** run each bare motor at 6,000 rpm and note its once-per-turn level. A motor much worse than its siblings is sent back.

---

## 9. Heat, magnets and the honest verdict

### 9.1 What the motor sees

- **Air through the wheel:** 63 to 80 C on induction [R3].
- **Gas:** up to the 130 C exhaust stop, with High above 110 C exhaust [brief 10.5].
- **Soak:** with the fan stopped, the motor sits in the hot drum with no heat of its own.

### 9.2 How much hotter than the gas the motor runs (est.)

The motor is now closed inside the hub cup, not open to the eye as in R3. Its heat paths:

| Path | Conductance (est.) | Notes |
|---|---|---|
| Stator → base → hat → the plate's underside (the gas above the back plate) and the neck air | about 0.04 to 0.08 W/K | The hat sits in nylon and still air |
| Stator → air gap → bell → aluminium cup floor (bolted) → the inflow at the nose and on the cup's outside | about 0.05 to 0.10 W/K | Better with the vents |
| **Total** | **0.10 to 0.20 W/K** | R3 had 0.10 to 0.15 for an open bell |

The motor's temperature rise above the gas is then:
- 5 to 10 K at Medium on induction (1.0 W);
- 9 to 17 K at High on induction (1.7 W);
- **18 to 35 K at High on gas with a loaded filter (3.5 W).**

### 9.3 What each magnet grade allows

The limit is the grade's working temperature [recalled: N52 80 C, N52H 120 C, N52SH 150 C, UH 180 C], with a 5 K margin. In an outrunner the magnets sit in a nearly closed iron path and the currents here are small, so the real limit is somewhat above the grade figure [recalled; R3 2.7].

| Grade | Gas at the fan, running High on gas | Soak, fan stopped |
|---|---|---|
| N52H (120 C) | 80 to 97 C | 115 C |
| **N52SH (150 C)** | **110 to 127 C** | **145 C** |
| UH (180 C) | 140 to 157 C | 175 C |

### 9.4 Verdict

1. **Yes, there are motors that meet the envelope with 150 C (SH) magnets, on the makers' and sellers' word:**
   - FlyFishRC Flash 2004: the maker's page says N52SH;
   - FlyFishRC Flash 1804: resellers say N52SH;
   - EMAX ECO II 2004: EMAX states SH, but it is probably too tall.

   None has a published magnet temperature or a maker's dimension drawing that could be read, so both the grade and the fit rest on listings until measured and confirmed in writing.
2. **No motor with UH (180 C) or better magnets fits.** The only higher-rated motor found, the Scorpion (200 C claim) [R3], is 23 mm long.
3. **The limit that SH puts on gas use** (estimates, until the bench test below):
   - At Low and Medium on gas, the motor loses 0.9 to 1.8 W, 5 to 18 K over the gas. The gas at the fan may then reach about 127 to 140 C; Medium with a loaded filter is the tightest case. The firmware's 130 C stop is about right there.
   - At High on gas with a loaded filter, the magnets reach 150 C at about 110 to 127 C of gas at the fan.
4. **What I recommend:**
   - The firmware steps High down to Medium above about 110 C exhaust. Brief 10.5 asks for the opposite (go to High at 110 C), so the lead must weigh extraction against the magnets.
   - Or the firmware limits on a hat temperature of about 135 C, read by an NTC on the hat.
   - Vents in the hub cup (section 7.3).
5. **The fire thermostat on the hat (150 C) becomes a magnet guard.** It reads close to the motor's base temperature. It will open near the magnets' limit, which is earlier than a fire would make it.
6. **If the magnets turn out to be N52H** (for example on the T-Motor or BETAFPV motors), the gas at the fan must stay under about 80 to 97 C at High and 115 C at soak. That means induction only, in practice.
7. **A magnet that has been overheated shows itself.** The MCF8316A's motor-parameter measurement gives the back-EMF constant at each power-up [R3]. A permanent drop of more than about 5 % at room temperature means the magnets have been overheated (est. threshold). The firmware logs it.

**The bench test that replaces these estimates:**
- Before any gas test, run the drum's fan module in a box fed by a heat gun at 120 C air, at High.
- Log a thermocouple taped to the hat, the hat NTC, and the drive's back-EMF reading.
- The motor's rise above the air gives the real conductance.

---

## 10. What the founder measures when the motors arrive (before the hat, hub cup and wheel are ordered)

Use calipers (0.01 mm), a depth gauge or the calipers' depth rod, and a kitchen scale. Measure all five motors; the CAD takes the mean, and the spread must fit the "absorbs" column.

| # | Measure | Expected (Flash 2004 / Flash 1804) | What the design absorbs | If outside |
|---|---|---|---|---|
| 1 | Bell outside diameter | 26.0 / 23.8 | Up to 26.6 | Enlarge the cup bore and hat pocket before ordering |
| 2 | Overall length, mounting face to shaft tip | 16.5 / 16.5 | Information; check 3 + 4 | - |
| 3 | **H, mounting face to bell face** (lay the motor on its base on a flat plate) | 13.5 / 13.5 | 12.8 to 13.8 with shims; up to 14.3 with the wheel up to 0.5 lower | Over 14.3: does not fit; tell the lead |
| 4 | **Shaft stub beyond the bell face** | 3.0 / 3.0 | Up to 4.2 | Longer: the tip reaches the 11.0 limit; tell the lead |
| 5 | Stub diameter (micrometer if possible) | 1.50 | 1.48 to 1.50 | Bore drawn to the measured value + H7 |
| 6 | **Bell-face holes**: count, thread (try an M2 screw), centre distance (measure over the hole edges and subtract one diameter) | 2 × M2 on 5.0 | 5.0 ± 0.1 | Redraw the cup floor to the measured pattern |
| 7 | Bell-face hole depth (a wire or the calipers' depth rod) | about 2 (est.) | Screw chosen to reach depth − 0.3 | - |
| 8 | Bell face: flat, or a raised centre (height and diameter) | Flat or small boss | Recess Ø9 × 0.3 | Deepen the recess |
| 9 | **Base holes**: count, thread, distance between opposite holes (bolt circle) | 4 × M2, 12.0 across | ± 0.15 | Redraw the hat holes |
| 10 | Base hole usable depth (stop at the first resistance; never force a screw) | 2.0 to 3.0 (est.) | Hat screw reach = depth − 0.3 | Choose the screw length |
| 11 | Rotating parts below the mounting face (shaft end, clip, screw head): protrusion and diameter | 0 to 1.0, Ø ≤ 6 | Ø7 through-relief; up to 1.4 into the ceiling | Deeper: enlarge or redraw |
| 12 | Base outside diameter, and the gap from the mounting face to the bell's open edge | Base ≤ bell OD; gap 1.5 to 3 (est.) | Pocket Ø27.6 | - |
| 13 | **Lead exit**: angle from the nearest base hole, height above the mounting face, width of the bundle | UNCONFIRMED | Slot drawn from this | - |
| 14 | Lead length and gauge; ends bare, tinned or with plugs | 150 mm, 22 AWG | 100 mm or more [brief 10.3] | - |
| 15 | Mass with leads | 16 to 16.6 / 14 g | - | - |
| 16 | Shaft turns freely; radial play by hand; any rubbing noise | - | - | Return the motor |

Photograph each motor from the side and both ends next to a ruler, and keep one Flash 2004 unused as the CAD master [R3 4.3].

---

## 11. Not confirmed (the founder's check list)

**Flash 2004 1800 KV (first choice):**
1. The split of the 16.5 mm into body and stub (taken from the Flash 1804).
2. The bell-face screw pattern and depth.
3. The base pattern reading (Ø12 circle or 12 mm square), thread and depth.
4. The rotating parts under the base; the lead exit; the lead ends.
5. Rm and the no-load current (estimated).
6. The bearing size and grease.
7. **The magnet grade, confirmed in writing by FlyFishRC for this KV**, with its maximum working temperature.
8. Stock and price on the day. There is no Amazon.com listing; amazon.co.uk has a reseller only.

**Flash 1804 2450 KV (second source):**

9. As above.
10. The magnet grade from the maker (only resellers state it).
11. The Amazon.com bundle listing's single-motor option.

**T-Motor F2004 and EMAX ECO II 2004:**

12. T-Motor's magnet grade (not stated anywhere seen) and its price.
13. EMAX's split of the 19.2 mm (read the drawing in EMAX's user manual, rotorama.com PDF [web S22]) and its four bell holes.

**General:**

14. The T-mount reading: 2 × M2 on 5.0 mm. One vendor blog said 8 to 9 mm; it was not used, because two M2 heads at that spacing cannot fit a 9.8 mm prop hub [web S30].
15. The "12 × 12" convention.
16. All losses, currents, voltages and temperatures in sections 6 and 9 are estimates (method in 6.1). The inductances are assumed. The MCF8316A's usable modulation (95 % assumed), its continuous current rating and its standing loss come from its datasheet.
17. The motor's thermal conductance (0.10 to 0.20 W/K): the bench test in 9.4.
18. The adhesive temperature of the balance tape.
19. The balance sensitivity at the head (it depends on the neck and the rig).

---

## 12. Sources (search results used this round; 30 searches; details per search in `R6_search_log.txt`)

- **FlyFishRC Flash 2004:**
  - https://www.flyfish-rc.com/products/flash-2004-1800kv-2900kv-fpv-motor
  - https://www.flyfishrc.com/en/product/motor/Flash-Series1/Flash-2004-1800KV-2900KV-FPV-Motor
  - https://wrekd.com/products/flyfishrc-flash-2004-1800kv-motor
  - https://www.racedayquads.com/products/flyfishrc-flash-2004-1800kv-micro-motor
  - https://www.drone-fpv-racer.com/en/flash-2004-1800kv-motor-by-flyfishrc-11627.html
  - https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-2900kv
  - https://usa.banggood.com/FlyFishRC-Flash-2004-1800KV-6S-or-2900KV-4S-Brushless-Motor-1_5mm-Shaft-for-3_5-Inch-4-Inch-Long-Range-5-Inch-Lightweight-FPV-Racing-Drone-p-1993177.html
  - https://yourfpv.co.uk/product/flyfishrc-flash-2004-fpv-motor/
  - https://www.amazon.co.uk/ZYJOZMD-FlyfishRC-1800KV-2900KV-Brushless-1PC-2004/dp/B0FVF9LS6C
- **FlyFishRC Flash 1804:**
  - https://www.flyfishrc.com/en/product/Flash-1804-2450KV-3500KV-Freestyle-Motor
  - https://www.racedayquads.com/products/flyfishrc-flash-1804-2450kv-micro-motor
  - https://pyrodrone.com/products/flyfishrc-flash-1804-brushless-fpv-freestyle-motor-2450kv
  - https://brushlessmotorsparade.com/brushless-motor/flyfishrc-flash-1804-2450kv
  - https://www.unmannedtechshop.co.uk/products/flyfishrc-flash-1804-freestyle-motor
  - https://www.anyuno.com/en/products/flash-1804-fpv-motor
  - https://www.banggood.com/FlyFishRc-Flash-1804-2450KV-6S-or-3500KV-4S-Freestyle-Burshless-Motor-1_5mm-Shaft-for-3_5-Inch-RC-Drone-FPV-Racing-p-1993176.html
  - https://www.amazon.com/Deadcat-Frame-Brushless-T4x2x3-Bundle/dp/B0DR8PRZ44
  - https://www.flyfish-rc.com/products/atlas-4-flash-1804-bundle-kit
- **T-Motor F2004:**
  - https://shop.tmotor.com/products/cinewhoops-drones-fpv-brushless-motor-f2004
  - https://wrekd.com/products/t-motor-f2004-1700kv-micro-motor-1-5mm-shaft
  - https://www.racedayquads.com/products/t-motor-f2004-3000kv-micro-motor-1-5mm-shaft
  - https://www.fpv24.com/en/t-motor/t-motor-f2004-3000kv-fpv-motor-black-blue
  - https://brushlessmotorsparade.com/brushless-motor/t-motor-f2004-1700kv
  - https://www.lacameraembarquee.fr/en/engines/14117-6047-engine-t-motor-f2004-1700kv-or-3000kv.html
- **BETAFPV 2004:**
  - https://betafpv.com/products/2004-brushless-motors
  - https://www.getfpv.com/betafpv-2004-1700kv-3000kv-brushless-motor-1pc.html
  - https://www.amazon.de/BETAFPV-Brushless-4-5inch-Toothpick-Quadcopter/dp/B08GXL1V5Y
- **EMAX ECO II 2004:**
  - https://shop.emax-usa.com/products/eco-ii-2004-brushless-motor-choose-kv
  - https://emaxmodel.com/product-guide.html
  - https://www.bhphotovideo.com/c/product/1818737-REG/emax_eco220043000_eco_ii_2004_brushless.html
  - https://www.readymaderc.com/products/details/emax-eco-ii-2004-brushless-motor-1600kv
  - https://pyrodrone.com/products/emax-eco-ii-2004-brushless-motor-1600kv
  - https://www.unmannedtechshop.co.uk/products/emax-eco-ii-2004-cinewhoop-motor-1600kv-2000kv-2400kv-3000kv
  - https://www.amazon.com/2000KV-3000KV-Brushless-3-5inch-Quadcopter/dp/B0DQBZ5PN4
  - https://www.amazon.com/EMAX-2004-Brushless-1600KV-2000KV/dp/B0H4PW9J5P
  - user manual with drawing: https://www.rotorama.com/assets/docs/8d174e681997ba83d9a4f01c556df0d1/46711-1/emax-eco-ii-2004-3000kv-manual-en.pdf
- **Others:**
  - iFlight XING 2005: https://shop.iflight.com/xing-2005-4-6s-fpv-motor-unibell-pro1381
  - iFlight XING2 1806: https://shop.iflight.com/xing2-1806-fpv-motor-1-5mm-shaft-pro1466
  - BrotherHobby Avenger 2004: https://www.getfpv.com/brotherhobby-avenger-se-2004-motor-1700kv.html ; https://www.brotherhobbystore.com/products/avenger-lr-2004-motor-cw
  - Axisflying C204: https://pyrodrone.com/collections/axisflying-motors/products/axisflying-c204-2004-6s-3inch-cinewhoop-and-cinematic-fpv-drone-motor-2910kv
  - NewBeeDrone FLOW 2004: https://www.racedayquads.com/products/newbeedrone-flow-2004-motor-t-mount-2000kv
  - VCI SPARK 2004: https://rcdrone.top/products/vci-spark-2004-brushless-motor
  - FlyFishRC Flash 1404: https://www.flyfish-rc.com/products/flash-1404-4500kv-fpv-motor
  - Scorpion info page: https://www.scorpionsystem.com/info/brushless_outrunner_motors/
- **T-mount and props:**
  - https://oscarliang.com/propellers/
  - https://www.rotorama.com/t-motory
  - https://www.hqprop.com/hq-durable-prop-t4x2x3-grey-2cw2ccw-poly-carbonate-p0243.html
  - https://www.getfpv.com/hqprop-t2x2x3-3-blade-propeller-set-of-4.html
- **Magnet grades (vendor blog, indicative only):** https://blog.uavmodel.com/5930-2/
- **Earlier reports:**
  - `proto/research/R3_fan_motor_driver.md`, `R3_motor_sizing.py`, `R3_motor_candidates.csv` (duty, driver, MCF8316A limits);
  - `R5_hot_filter_and_fan.md` (gas, glass F9 headroom);
  - `R1_jlc_processes.md`;
  - `cad/PARAMS_v4.md`;
  - `proto/PROTO_BRIEF.md` section 10.
