# P01 Fans and Blowers: Web Scouting Report (extended pass)

Date: 23 Nov 2026. Two passes: a first pass of 11 searches (standard mode), then this continuation of **40 more searches (36 standard, 4 extended)**. The cap is now used up. Content from the first pass that was verified is kept below. Where this pass changed something, the change is marked **[UPDATED]**.
Provenance tags: [WEB] = seen in a search result this session (site and exact part named); [KNOWLEDGE] = recalled, not checked today; [UNVERIFIED] = inferred or uncertain; [EST] = my own fan-law estimate (script in section 3.0).

**Duty used in this pass (new, per the lead engineer):** Normal mode is about **3.5-4 L/s at 80-90 Pa** (7.4-8.5 CFM at 0.32-0.36 inH2O), using the largest, slowest wheel that fits. The old points are still shown for reference: Low 3 L/s at 70 Pa; old Normal 5 L/s at 150 Pa; Boost 7.5 L/s at 250-300 Pa.

**Summary in five lines**
1. **Same Sky CBM-7530BF is a full graded 7530 family with PWM and tach. All five 12 V grades are now web-confirmed.** At 3.75 L/s and 85 Pa, every grade lands at about **47-49 dBA rated** after slowing it to the duty [EST]. A 75 mm blower cannot get below about 47 dBA at this duty.
2. **The larger, slower blowers come out about 3-4 dB quieter at the same duty.** Delta BFB1012L/M (97x94x33) is about **44-45 dBA** [EST], and Delta BFB1212L/M (120x120x32) is about **44-45 dBA** [EST]. The 97 mm body needs a puck of about 130 mm, though, and the 120 mm body does not fit at all.
3. **No 5 V versions and no 85 C ratings** were found in any catalog blower. Every one found is rated **-10 to +70 C** (12 V or 24 V).
4. **Catalog backward-curved motorized impellers (ebm-papst RER/REF, Mechatronics MSI1225, Sanyo C150) are 100-150 mm wheels built for 15-50 L/s.** At 3.75 L/s they would run at less than 20% of free-air flow, which is in stall. They are no stand-in for the narrow printed wheel. The quickest drive for that wheel is a surplus **Nidec 24H** motor with a built-in driver and PWM input, about $13-19 [WEB].
5. **The V1 blower is almost certainly a 97x33-class low-speed clone**, not a 7530. Its ratings match the Delta BFB1012L class. On paper it reaches the new Normal point at full speed, at about 48 dBA rated [EST].

---

## 1. SHORTLIST: what to order now for the prototype  [UPDATED]

| # | Item | Exact part | Seller + URL | Price | Key specs | Availability / lead | Confidence | Why this one |
|---|---|---|---|---|---|---|---|---|
| 1 | In-puck 7530, Normal plus some Boost headroom, PWM | **Same Sky CBM-7530BF-150-493-22** (12 V, PWM + tach) | DigiKey (search the MPN); maker page https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22 | The -20 (tach-only) sibling is **SGD 29.74 for 1 (about $23) and SGD 18.55 at 200 (about $14)** on DigiKey SG [WEB]. No USD listing was seen for -22 | 5,000 rpm, **17.82 CFM (8.4 L/s), 1.03 inH2O (256 Pa) shut-off, 0.68 A typ / 0.82 A max, 53.5 dBA**, ball bearing, -10 to 70 C [WEB: Same Sky page, Farnell 4783034.pdf] | -20 variant: 173 in stock on DigiKey SG [WEB]. -22 stock not seen | partly_confirmed | Meets 3.75 L/s at 85 Pa at about 78% speed (about 3,900 rpm, about 48 dBA rated) [EST], with headroom to 256 Pa. Best balance in the 7530 family |
| 1-alt | Cheapest 7530 that just meets the new Normal | **CBM-7530BF-140-454** (2-wire), **-140-454-20** (tach), or 24 V **CBM-7530BF-240-454-22** (PWM) | DigiKey https://www.digikey.com/en/products/detail/same-sky/CBM-7530BF-140-454/22217041 ; -20: https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-140-454-20/22216994 ; 24 V PWM: https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-240-454-22/19524721 | **$13.08** (1), 116 in stock; -20 **$13.39** (1), 194 in stock; 24 V -22 **$16.61 (1) to $10.21 (200)**, 149 in stock [WEB] | 12 V: 4,000 rpm, **13.61 CFM (6.4 L/s), 0.64 inH2O (159 Pa), 0.37 A typ / 0.56 A max (4.4 W typ), 48.1 dBA** [WEB: Farnell datasheet row]. No 12 V -22 (PWM) listing found at DigiKey | In stock [WEB] | web_confirmed (specs, price) | Hits 3.75 L/s at 85 Pa at **100% speed** [EST], so there is no margin. A 2-wire part can still be speed-controlled by varying the supply voltage (10.8-13.2 V rated; below that, check start-up). Cheap and in stock |
| 2 | Quieter large blower for the same duty (needs a puck of about 130 mm) | **Delta BFB1012L** (plain L: 45 dBA) or **BFB1012M** | CWC Group https://store.cwc-group.com/bfb1012l.html ; onlinecomponents (BFB1012M, BFB1012L-A); DigiKey BFB1012L-A https://www.digikey.com/en/products/detail/delta-electronics/BFB1012L-A/5013510 | BFB1012L **$15.00 (1), $12.00 (100+)** at CWC, "in stock" [WEB]. BFB1012M **$21.52 (min 5), $16.23 at 1,008**, 8 in stock [WEB]. DigiKey BFB1012L-A $26.13, 0 stock, 40 weeks [WEB] | **L:** 12 V (4.0-13.8 V), 0.32 A, 3.84 W, 2,700 rpm, 19.07 CFM (9.0 L/s), 12.7 mmH2O (125 Pa), 45.0 dBA. **M:** 0.57 A, 6.84 W, 3,200 rpm, 22.6 CFM (10.7 L/s), 19.0 mmH2O (186 Pa), 49.0 dBA [WEB: Delta table via OCR mirrors; column alignment flagged as uncertain] | Poor at the big distributors; small resellers have stock [WEB] | partly_confirmed | About 44-45 dBA rated at the duty [EST]: L at full 12 V, M at about 81% speed. This is **3-4 dB quieter than any 7530**. The 4.0-13.8 V range allows plain voltage speed control. Make sure it is the plain L, not L-A (see section 3.8) |
| 3 | Bench suction source (buy first) | **Delta BFB1012VH-AF00** (97x33) | DigiKey https://www.digikey.hk/en/products/detail/delta-electronics/BFB1012VH-AF00/2560696 | Not seen | 12 V, 1.5 A (18 W), 4,500 rpm, 38 CFM, 1.952 inH2O (486 Pa), 60 dBA; DigiKey lists PWM control and tach [WEB] | Listing exists [WEB] | partly_confirmed | Plenty of margin to pull 3-8 L/s through the real dome and filters on a hose. At 50% speed it also meets the new Normal at about 45 dBA rated [EST] |
| 3-alt | Cheaper bench source | **Sanyo Denki San Ace B97 9BMB12P2K01** | https://pcserverandparts.com/sanyo-denki-9bmb12p2k01-san-ace-b97-12v-3-4a-centrifugal-blower-fan/ | **$19.99** each [WEB] | 12 V, 3.4 A, 40.8 W, 6,850 rpm, 56.8 CFM, 1,280 Pa, 66 dBA, PWM + tach [WEB] | Not confirmed | web_confirmed (specs) | Large overkill. Needs a 12 V 4 A supply. Bench use only |
| 4 | Mule motor for the printed 90-100 mm backward-curved wheel | **Nidec 24H series brushless motor with built-in driver** (e.g. 24H055M020) | eBay US listings, e.g. https://ebay.com/itm/385896755465 | **$13.49-18.81** each (surplus/used; some sold out) [WEB] | 12-24 V, built-in three-phase driver, PWM speed input, direction (CW/CCW) line, brake, 100-line encoder (usable as a tach); about 3,020 rpm at 12 V and 6,100 rpm at 24 V (garbled table [UNVERIFIED]); "base 3,900 rpm" in one listing; 6 mm shaft [WEB: eBay, manuals.plus mirrors] | eBay surplus, several sellers [WEB] | partly_confirmed | One part gives a driver, PWM and speed feedback, at the right speed range for a 90-100 mm wheel (2,000-4,000 rpm). Run it from 24 V for headroom. Inner rotor with an exposed shaft, so the hub bolts on. Pinout must be confirmed from the seller's photo (see NOT CONFIRMED) |
| 4-alt | Mule motor, as K04 option B | **Delta AFB0612EH** (60x25 axial, cut away the blades) | DigiKey https://www.digikey.com/en/products/detail/delta-electronics/AFB0612EH-ABF00/1014366 | Not seen | 12 V, 0.38 A, 4.56 W, 6,800 rpm, ball bearing, -10 to 70 C, **3-wire (tach, no PWM pin)** [WEB] | DigiKey listing [WEB] | partly_confirmed | Speed control by supply voltage. For a PWM pin use the 4-wire **AFB0612DH-TP11** [WEB, existence] |
| 5 | Backward-curved scroll-less reference (optional) | **Mechatronics MSI1225H12B1-BBR** (12 V) or **MSI1225H24B-BBR** (24 V) | DigiKey https://www.digikey.ca/en/products/detail/mechatronics-fan-group/MSI1225H12B1-BBR/7606052 ; 24 V: https://www.digikey.com.br/en/products/detail/mechatronics-fan-group/MSI1225H24B-BBR/7606130 | 24 V version **$36.54**, 83 in stock (DigiKey AT) [WEB] | 120 x 25 mm motorized impeller, backward-curved, ball bearing, 3,300 rpm, 58 CFM (27 L/s), 0.57 inH2O (142 Pa), 51 dBA (maker) / 54 dBA (DigiKey); 12 V: 0.88 A, 10.56 W [WEB] | In stock (24 V); 20-week factory lead [WEB] | web_confirmed (specs) | The only backward-curved motorized impeller under 130 mm found in stock in single quantity. **At our duty it runs at less than 20% of free-air flow (stall)** [EST], so use it only to test the plenum and slot, not acoustics. Optional |
| -- | V1 blower | Keep it as the baseline | -- | $0 | See section 3.3 | -- | -- | If its ratings are honest, it meets the new Normal (3.75 L/s at 85 Pa) at full speed [EST] |

**Recommended order (one cart, about $95-135 including the bench source):** #3 (bench source) + #1 (CBM-7530BF-150-493-22; if the -22 is not stocked, buy -140-454-20 and -150-493-20) + #2 (BFB1012L from CWC, plus a BFB1012M if available) + #4 (two Nidec 24H motors from different sellers). Skip #5 unless the plenum test needs a ready-made backward-curved wheel.

**Do not order:** ebm-papst RER 101 N / REF 100-11/12. They are too loud (63-74 dB), too fast (5,000-6,000 rpm) and too big for this duty (section 3.5). DRV10987EVM: about $115, and the Nidec 24H does the same job for $15. Hobby 2212 outrunner + ESC: cheap (about $17 per set), but sensorless six-step drive whines (K04).

---

## 2. PRODUCTION SOURCING  [UPDATED]

| Part class | Candidates / suppliers | Price at 1k | MOQ | Notes |
|---|---|---|---|---|
| Catalog 7530 FC blower, 12 V, PWM | Same Sky CBM-7530BF-140/-150/-160 (-22 = PWM + tach); Delta BFB0712HH-AF00; NMB 07530GS (exists on DigiKey CN [WEB]) | Same Sky: **$10.21 at 200** (240-454-22, DigiKey) [WEB]; **$9.75 at 600** (130-404-22, SnapMagic) [WEB]. Delta BFB0712HH-AF00: **$20.33 (1) to $12.64 (324)** at DigiKey; Mouser $13.12 at 540 [WEB] | Distributor 1; factory reels 100-600 | Rated -10 to 70 C, 70,000 h L10 at 40 C, dual ball bearing [WEB]. No 5 V winding: a 1S cell needs a boost to 12 V. About 47-49 dBA rated at the new duty [EST]. Delta BFB0712HH-AF00 is out of stock, restock 08 Mar 2027 [WEB] |
| Catalog 97x33 FC blower | Delta BFB1012L / M (4.0-13.8 V); Sunon PMB1297PYB1 / PYB3; Same Sky CBM-979433S/B; Pelonis RDM9733B | Delta BFB1012L-A **$14.33 at 504** (onlinecomponents), about $16.5 (Mouser, Octopart), $22.54 at 250 with 504 MOQ (Newark) [WEB]; BFB1012M **$16.23 at 1,008** [WEB]; generic $6.44-12.62 (SeekIC, aggregator) [WEB, not trusted] | Newark/RS: 56-504 MOQ; lead time 32-40 weeks [WEB] | **The quietest catalog route at the new duty (about 44-45 dBA rated [EST]), but the 97 x 94 body needs a puck of about 130 mm.** Delta L/M grades are "not for new designs" or long-lead at DigiKey [WEB]. Use them for the prototype only; for volume, a Chinese 9733 clone at about $3-6 [KNOWLEDGE] |
| Catalog 120x32 FC blower | Delta BFB1212L / M / H; Sunon PMB1212 (35.9 CFM, RS) | Not seen | -- | About 44-45 dBA at the duty at about 1,900 rpm [EST], **but 120 mm square does not fit a 120 mm puck**. Reference only |
| Catalog backward-curved motorized impeller | Mechatronics MSI1225 (120 x 25, 12/24/48 V); ebm-papst RER 101 N, REF 100; Sinwan PFD100OPT (100 x 25, via Endrich); Electronics Associates ED10025 | MSI1225H24B $36.54 (1) [WEB]; volume not seen | -- | All are built for 15-50 L/s. Too wide and too costly for a $79-89 product. Reference only |
| Custom BLDC backward-curved impeller + motor (K04 Rank 1 route) | Chinese fan OEMs via Alibaba (sunxfan and others) | Listing bands only: a 121 x 37 mm 12 V backward-curved fan at £0.80-12.02, **MOQ 20**, sample £29.54 [WEB]; Alibaba seller blog says MOQs in some DC-fan categories fell from 5,000 to 200 [WEB] | 20-200 for catalog items; custom tooling MOQ not seen | K04's figures ($2.5-6k tooling, $4-7 each at 1-3k) remain [KNOWLEDGE]. Send the K04 section 7.2 RFQ and ask for an **85 C** grade and a **7-8 V or 12 V** winding |
| Mule / pilot motor with built-in driver | Nidec 24H (surplus); DFRobot 2804 / 2208 gimbal motors with AS5600 encoder (SimpleFOC); TI DRV10987 driver IC + any small outrunner | Nidec 24H $13-19 (1) [WEB]; DFRobot 2804 **$18.90 (1), $17.50 (10+)**, 2208 **$16.90** [WEB]; DRV10987EVM about £91 (about $115) [WEB] | -- | The DFRobot 2804 is only **2,600 rpm no-load at 12 V** (2208: 1,800 rpm) [WEB], too slow for a 90-100 mm wheel at 85 Pa (needs about 3,000-3,500 rpm [EST]) unless it is run at more than 12 V |

---

## 3. Findings by topic

### 3.0 How the duty estimates were made [EST]
Each catalog curve was built from its datasheet free-air flow and shut-off pressure, using the K04 normalised forward-curved shape (psi = 1, 0.9, 0.8, 0.68, 0.52, 0.34, 0.14, 0 at phi = 0 ... 1). For each fan I solved for the speed ratio n at which the scaled curve passes through the duty point. Then power is approximately P_rated x n^3, and noise is approximately dBA_rated + 50 log10(n). Two limits: rated dBA is free-air, 1 m, inlet side; power is the free-air input scaled by n^3, so it is an upper bound at partial flow (a forward-curved blower draws about 55-80% of free-air power at these flow fractions). "Stall" flags phi < 0.35 for forward-curved and phi < 0.2 for backward-curved.

| Fan (rated rpm) | 3.75 L/s at 85 Pa: speed | rpm | phi | P (upper bound) | dBA rated, scaled | 5 L/s at 150 Pa (old Normal) |
|---|---|---|---|---|---|---|
| CBM-7530BF-140 (4,000) | 100% | 3,990 | 0.58 | 4.4 W | **48.1** | not reachable (needs 133%) |
| CBM-7530BF-150 (5,000) | 78% | 3,890 | 0.57 | 3.8 W | **48.0** | needs 103% |
| CBM-7530BF-160 (6,000) | 65% | 3,890 | 0.61 | 3.2 W | **48.6** | 86% speed, 54.8 dBA |
| Delta BFB0712HH (4,400) | 84% | 3,690 | 0.62 | 4.9 W | **47.2** | not reachable |
| V1 blower (3,300) | 100% | 3,310 | 0.43 | 3.0 W | **48.1** | not reachable |
| Delta BFB1012L (2,700) | 99% | 2,660 | 0.42 | 3.7 W | **44.7** | not reachable |
| Delta BFB1012L-A (2,700) | 89% | 2,410 | 0.38 | 3.2 W | 47.0 | not reachable |
| Delta BFB1012M (3,200) | 81% | 2,600 | 0.43 | 3.7 W | **44.5** | needs 108% |
| Pelonis RDM9733B (2,800) | 97% | 2,720 | 0.45 | 5.5 W | 44.3 | not reachable |
| Same Sky CBM-979433S-130 (3,000) | 109% | -- | 0.40 | -- | 45.4 | not reachable |
| Sunon PMB1297PYB1 (3,600) | 71% | 2,540 | 0.37 | 3.0 W | 48.2 | 94%, 54.4 dBA |
| Delta BFB1012VH (4,500) | 50% | 2,240 | 0.42 | 2.2 W | **44.9** | 66%, 51.1 dBA |
| Delta BFB1212L (2,100) | 91% | 1,900 | 0.36 | 3.6 W | 44.8 | not reachable |
| Delta BFB1212M (2,300) | 81% | 1,870 | 0.36 | 3.7 W | **44.0** | needs 108% |
| Mechatronics MSI1225H12 (backward-curved, 3,300) | 80% | 2,630 | **0.17 (stall)** | 5.4 W | 46.1 | stall |

Reading: at the new duty, **wheel size, not grade, sets the noise**. The 7530s converge on about 3,900 rpm and 47-49 dBA. The 97x33 and 120x32 parts converge on about 1,900-2,700 rpm and 44-45 dBA. That is still about at the 45 dBA target before the dome, filter and slot are added, so the custom narrow backward-curved wheel stays the route to real margin.

### 3.1 Delta BFB0712 (7530)
- BFB0712HH-A / -AF00: 4,400 rpm +/-10%, 0.434 m3/min = 15.33 CFM, 0.977 inH2O (24.8 mmH2O = **243 Pa**; the first pass printed 248 Pa, which was a conversion slip), 51.0 dBA, 5.5-13.8 V. [WEB: mouser.com/datasheet/2/632/BFB0712HH_AWPH-2199709.pdf; scribd; zenode]
- Price/stock [UPDATED]: DigiKey BFB0712HH-AF00 **$20.33 (1) to $12.64 (324), 0 in stock, 108 expected 08 Mar 2027**. Mouser 108-BFB0712HH-AF00: $20.33 (1), $17.80 (10), $13.12 (540), 0 in stock. Mouser BFB0712HH-A: 253 in stock at about $17.25. Avnet MOQ 648; RS factory lead time 224 days. [WEB: digikey.com/en/products/detail/delta-electronics/BFB0712HH-AF00/2560497; findchips; trustedparts; mouser BFB0712HH-A]
- BFB0712H: no figures seen today. K04's 12.36 CFM / 0.611 inH2O / 43.5 dBA remain [KNOWLEDGE].
- New duty: about 84% speed, about 47 dBA rated [EST]. It cannot reach Boost.

### 3.2 Same Sky CBM-7530BF family [UPDATED: all 12 V grades confirmed]
Datasheet: Farnell 4783034.pdf (CBM-75BF series, dated 09/12/2024) and the Same Sky product pages [WEB]. Common data: 75.7 x 75.7 x 30 mm; 12 V parts rated 10.8-13.2 V; **dual ball bearing; -10 to +70 C operating, -40 to +75 C storage; life 70,000 h at 40 C, 65% RH, 90% confidence**; P-Q at 25 C, 65% RH; noise at 1 m in an anechoic chamber [WEB].
Suffix: none = 2-wire; **-20 = tach**; **-22 = tach + PWM**; first digit 1 = 12 V, 2 = 24 V. CF parts are "omniCOOL" (a different bearing system) with the same airflow [WEB].

| 12 V grade | rpm | Free air | Shut-off | Current typ / max | Noise | Source |
|---|---|---|---|---|---|---|
| CBM-7530BF-120-282(-22) | 2,000 | 6.59 CFM (3.1 L/s) | 0.14 inH2O (35 Pa) | 110 mA (rating) | 28.2 dBA | [WEB] Same Sky page + Farnell |
| CBM-7530BF-130-404(-22) | 3,000 | 10.1 CFM (4.8 L/s) | 0.33 inH2O (82 Pa) | -- / 300 mA | 40.4 dBA | [WEB] first pass |
| CBM-7530BF-140-454(-22) | 4,000 | 13.61 CFM (6.4 L/s) | 0.64 inH2O (159 Pa) | 0.37 / 0.56 A (4.44 / 6.72 W) | **48.1 dBA** | [WEB] Farnell table row |
| CBM-7530BF-150-493(-22) | 5,000 | 17.82 CFM (8.4 L/s) | 1.03 inH2O (256 Pa) | 0.68 / 0.82 A | **53.5 dBA** | [WEB] Same Sky page + Farnell |
| CBM-7530BF-160-540(-22) | 6,000 | 20.13 CFM (9.5 L/s) | **1.60 inH2O (398 Pa)** | 0.97 / 1.16 A | **58.0 dBA** | [WEB] Same Sky page + Farnell (confirmed this pass) |

- The grades follow the fan laws closely (for example, 140 to 150: speed x1.25, pressure x1.61 against 1.56 predicted). That makes the family a good fan-law reference for the model [EST].
- **The last number in the part code is NOT the dBA** (140-454 = 48.1 dBA; 160-540 = 58.0 dBA). The first pass's guess was wrong.
- **No 5 V version exists**; only 12 V and 24 V [WEB, absence across Same Sky listings].
- Prices: -140-454 **$13.08** (1, 116 in stock); -140-454-20 **$13.39** (1, 194 in stock); 24 V -240-454-22 **$16.61 (1) to $10.21 (200)**, 149 in stock; -150-493-20 **SGD 29.74 (1) / SGD 18.55 (200)**, 173 in stock (DigiKey SG). No DigiKey listing was seen for 12 V **-140-454-22** or -160-540-22 at the time of search [WEB]. Earlier: SnapMagic 600 x $9.75 (130-404-22); DigiKey 11-week standard lead [WEB].

### 3.3 V1 blower identity (12 V, 0.25 A, 3,300 rpm, "18.5 CFM", 12.35 mmH2O, 48 dBA) [UPDATED]
- Still no exact listing (searched for generic Amazon/Newegg 97x33 and 7530 listings, and for the exact figures).
- **Verdict: a 97x94x33-class low-speed blower (wheel about 70-76 mm)** [EST, strong]. Reasons: (a) its 18.5 CFM and 12.35 mmH2O almost match **Delta BFB1012L (2,700 rpm, 19.07 CFM, 12.7 mmH2O, 45 dBA, 0.32 A)** and **Pelonis RDM9733B (2,800 rpm, 18.4 CFM, 13.5 mmAq, 45 dBA, 0.5 A)** [WEB]; (b) a 7530 at 3,000-3,300 rpm gives only about 10-11 CFM (Same Sky -130: 10.1 CFM at 3,000 rpm; GDSTIME 7530: 13 CFM at 3,200 rpm, 0.26 A, 38.15 dBA on Newegg) [WEB], so 18.5 CFM is not credible for a 7530. The fans.json note that the founder saw an inlet of about 60 mm fits a 9733 as well.
- The higher rpm (3,300 against 2,700) at the same pressure suggests a less efficient clone wheel, or optimistic ratings. The 0.25 A (3 W) is low for that duty; expect the real input to be 3.5-4.5 W [EST].
- **New finding:** if its ratings are honest, it meets 3.75 L/s at 85 Pa **at full speed** (phi 0.43) at about 48 dBA rated [EST]. It is a usable baseline for Normal mode on the bench right now. Founder: measure the frame (97 x 94 x 33?) and wheel diameter, and read the label.

### 3.4 Large slow blowers (97x33, 120x32) [UPDATED]
**Delta BFB1012 (97.2 x 94.4 x 33 mm)** [WEB: Delta table via datasheets.com / archive.org OCR mirrors, manualmachine; column alignment flagged as uncertain by the summariser]:

| Grade (suffix -R00/-F00) | V range | Current / power | rpm | Free air | Shut-off | Noise |
|---|---|---|---|---|---|---|
| BFB1012L | 4.0-13.8 | 0.32 A / 3.84 W | 2,700 | 0.540 m3/min = 19.07 CFM (9.0 L/s) | 12.70 mmH2O = 0.500 in (125 Pa) | **45.0 dBA** |
| BFB1012L **-A** (R00/F00) | 4.0-13.2 | 0.37 A / 4.44 W | 2,700 | 0.656 m3/min = 23.17 CFM (10.9 L/s) | 14.85 mmH2O = 0.585 in (146 Pa) | 49.5 dBA |
| BFB1012M | 4.0-13.8 | 0.57 A / 6.84 W | 3,200 | 0.640 m3/min = 22.60 CFM (10.7 L/s) | 19.00 mmH2O = 0.748 in (186 Pa) | 49.0 dBA |
| BFB1012M **-A** | 4.0-13.2 | 0.55 A / 6.60 W | 3,200 | 0.777 m3/min = 27.44 CFM | 22.68 mmH2O = 0.893 in (222 Pa) | 52.5 dBA |
| BFB1012H (-F00) | 4.0-13.8 | 0.80 A / 9.60 W | 3,600 | 25.4 CFM (one listing) | not seen; fan law from L gives about 0.89 in (221 Pa) [EST] | not seen |
| BFB1012VH-AF00 | 7.0-13.2 | 1.50 A / 18 W | 4,500 | 37.97 CFM | 1.952 in (486 Pa) | 60 dBA |

- **The -A variants use a different, higher-flow and louder wheel/winding.** Specify the plain L or M for low noise. The -A is 2-wire and -AF00 is 3-wire (tach + lock sensor) [WEB]. BFB1012L-AF00 is "Not For New Designs" at DigiKey; BFB1012H-F00 is obsolete [WEB].
- **The wide 4.0-13.8 V range is useful.** These fans can be speed-controlled by supply voltage, and a 2S pack (6-8.4 V) would run an M grade at roughly 50-70% speed with no boost converter [EST].
- A datasheet title lists "BFB1012VH, BFB1012SH, BFB1012EH" together [WEB: manualmachine]. This suggests **SH and EH are higher speed grades**, not PWM variants. That corrects the first pass's "EH = 4-pin PWM" remark [UNVERIFIED].
- **Delta BFB1212 (120 x 120 x 32)**: L 2,100 rpm, 24.7 CFM (11.7 L/s), 0.551 in (137 Pa), 0.40 A, 47 dBA; M 2,300 rpm, 26.85 CFM, 0.689 in (172 Pa), 0.58 A, 48.5 dBA; H 2,500 rpm, 29.0 CFM, 0.827 in (206 Pa), 0.82 A, 51 dBA; 4.0-13.8 V [WEB: elcodis, manualmachine, manualsonline mirrors]. The VH grade (BFB1212VH-TA50) is on DigiKey [WEB, existence only].
- **Sunon PMB1297PYB1-AY(2).GN**: 3,600 rpm, 30.5 CFM, **0.92 inH2O (229 Pa)**, 720 mA (8.6 W), **55.8 dBA**, dual ball bearing [WEB: RS, DigiKey, Altronics]. A lower grade, **PMB1297PYB3-AY**, is 2,700 rpm and 22.4 CFM [WEB]. Sunon 120x32 PMB: 35.9 CFM on RS [WEB, existence only]. Sunon runs louder than Delta at the same duty (55.8 dBA at 3,600 rpm).
- **Same Sky CBM-979433S-130-507-20**: 3,000 rpm, 18.12 CFM, 0.4 inH2O (100 Pa), 43.5 dBA, 470 mA max, **sleeve bearing**; the 24 V version is rated -10 to 70 C [WEB]. Its shut-off is too low for 85 Pa at rated speed. The CBM-979433B (ball bearing) and CBM-9330B-130-439-20 (92.5 x 92.3, 18.6 CFM, 0.34 A, ball) also exist [WEB].
- **Delta BUB0812HN-00** (79.6 x 79.6 mm blower, 4-wire, **sleeve bearing**): 4,300 rpm, 6.0 W average / 9.6 W max, 18.7 CFM [WEB: DigiKey, Delta sheet]. Shut-off and dBA not seen. It is an 80 mm square body (113 mm diagonal) that fits the 120 mm puck, so it is worth one datasheet look (NOT CONFIRMED).
- Sanyo Denki B97: only 9BMB12P2K01 (6,850 rpm) and 9BMC12P2G001 (8,200 rpm, 1,950 Pa) were confirmed. Sanyo TR states the B97 comes in four speeds and 12/24 V, but the low-speed rows were not found [WEB].

### 3.5 Backward-curved motorized impellers 100-133 mm [UPDATED]
- **ebm-papst RER 101 N** (101 mm wheel, 51.7 mm overall height, backward-curved, ball bearing): RER 101-36/12 NHH 190 m3/h, 112 Pa, 20.5 W, 6,000 rpm (RS: 5,900 rpm, 74 dB); RER 101-36/12 NH 162 m3/h, 95 Pa, 13 W, 5,000 rpm; 24 V NHH: sound power 7.2 B, 22.5 W [WEB: DigiKey RER101N.pdf (headers missing), RS 0251148]. **Far too loud and powerful. Rejected.**
- **ebm-papst REF 100-11/12** (104 x 104 x 24.9 mm flat housing): 86 m3/h, 63 dB, 5,200-5,400 rpm, 8-15 V; the /2 variant is 50.6 CFM, 7.5 W, 66 dB [WEB: RS 0251126, Octopart, Bürklin]. Rejected.
- ebm-papst RER 100-25/12: discontinued (first pass). RER 125-19/12: no results; that part number may not exist [WEB, absence].
- **Mechatronics MSI1225** (120 x 25 mm backward-curved motorized impeller, 12/24/48 V, tach option): MSI1225H12 3,300 rpm, 58 CFM, 0.57 inH2O (142 Pa), 51 dBA, 0.88 A / 10.56 W; MSI1225H24B-BBR **$36.54 (1), 83 in stock**, 20-week factory lead [WEB: mechatronics.com, DigiKey]. M and L grades are implied by the part code, but no figures were seen. Mechatronics' DC backward-curved line runs 120-315 mm [WEB].
- **Sinwan PFD100OPT** (100 x 25 mm motorized impeller, backward-curved, "65 CFM", glass-fibre PBT, FG optional) via Endrich [WEB: endrich.com PFD100OPT.pdf; speed, pressure and noise columns did not extract].
- **Sanyo Denki San Ace C150** (9TN24P1H01): 150 x 150 x 35 mm, 24 V, 135 CFM, 3,800 rpm, 59 dBA; "San Ace C175, 100 x 100 x 25 mm, 62.5 CFM" listed on a distributor page [WEB]. No small 12 V Sanyo centrifugal found.
- Generic Chinese: a 120 x 120 x 32 mm 24 V backward-curved blower, 80 CFM, 0.35 inH2O, on Newegg [WEB]; a 121 x 37 mm 12 V backward-curved fan on Alibaba UK at MOQ 20 [WEB]; nothing found at 85-108 mm.
- **Conclusion:** every catalog backward-curved impeller found is a 25-36 mm wide wheel built for 15-50 L/s. At 3.75 L/s it would sit at phi < 0.2, in rotating stall, with noise and power far above its curve [EST]. The printed narrow wheel (about 90-100 mm diameter, 8-12 mm exit width) on a mule motor stays the only representative test.

### 3.6 Motors with built-in drivers for the printed wheel [NEW]
- **Nidec 24H** (e.g. 24H055M020): inner-rotor BLDC, built-in driver, 12-24 V, PWM speed (one listing gives a minimum of about 150 rpm with 1 kHz PWM), CW/CCW line (green wire on the 24H055M020), brake line, 100-line AB encoder, NSK bearings, 6 mm shaft with flat. One listing gives "base 3,900 rpm"; a garbled table shows about 3,020 rpm at 12 V and about 6,100 rpm at 24 V. eBay US **$13.49-18.81** (some out of stock); also EUR 8.35 on eBay DE [WEB: ebay.com items 358413636330 / 385896755465 / 395808730650; manuals.plus mirrors; nidec.com 24H page]. Many sources say the PWM is active-low; confirm on the bench [KNOWLEDGE].
- **DFRobot FIT1034 (2804) / FIT1035 (2208)** gimbal BLDC with AS5600 encoder: 12 V, 2,600 rpm / 1,800 rpm no-load, 300 g.cm; $18.90 / $16.90 [WEB: dfrobot.com, core-electronics]. Too slow at 12 V for a 90-100 mm wheel at 85 Pa (needs about 3,000-3,500 rpm [EST]). Pair with SimpleFOC Mini (DRI0058, price not seen) if a silent sine-drive test at low speed is wanted.
- **TI DRV10987EVM**: 6.2-28 V sensorless sinusoidal BLDC EVM, I2C register access, in stock at TI; DigiKey UK £91.16 (about $115), NZ$226 [WEB]. Good reference for the production driver choice (sinusoidal drive, quiet), but too expensive for a mule.
- **2212 920KV outrunner + 30 A ESC**: about $66.86 for 4 sets (eBay), single combo $34.70 (sold out) [WEB]. Bolts on easily, but six-step ESC whine makes it useless for acoustics.

### 3.7 Temperature and bearings [NEW]
- Every small blower found is rated **-10 to +70 C**: Same Sky CBM-75BF and CBM-97B (dual ball, 70,000 h at 40 C), Delta BUB series, Delta AFB0612EH; ebm-papst RL48 -20 to +70 C; ebm-papst RG125 +75 C max [WEB].
- **+85 C** was found only in Sanyo Denki's "San Ace T" wide-temperature range (9GT, -40 to +85 C), which is axial; no blower was confirmed [WEB: sanyodenki TR39E, products.sanyodenki.com hp0230]. Delta's "rugged automotive grade fans" page exists on DigiKey [WEB, existence only].
- Implication: at a fan-air design point of 85 C, **no catalog blower is in rating**. Use exhaust-side dilution or a cooler air path for the motor, or require an 85 C grade (grease and electronics) in the custom-fan RFQ. The 50-70 C typical case sits at the top edge of the 70 C rating, where bearing grease life falls roughly by half per +10-15 C [KNOWLEDGE].

### 3.8 Axial and other alternatives [NEW]
- High-static 92 mm axial: **Arctic P9 Max 6.17 mmH2O (60 Pa) shut-off at 4,300 rpm**; P9 PWM PST 3.12 mmH2O; Noctua NF-A9 PWM about 2.28 mmH2O at 2,000 rpm [WEB: tech4gamers, graphicscardhub]. **All are below 85 Pa: rejected.**
- Reviews show rated dBA often understates measured noise (for example, a fan rated 21 dBA measured 30.6 dBA) [WEB: bit-tech]. Treat all dBA figures here as relative rankings, not absolute.
- CPAP and vacuum micro-blowers were not searched (out of budget; previously judged too loud by K04).

### 3.9 Production pricing (summary) [UPDATED]
- 7530 Same Sky: $10.21 at 200, $9.75 at 600. Delta BFB0712HH-AF00: $12.64 at 324, $13.12 at 540. Delta BFB1012L-A: $14.33 at 504. BFB1012M: $16.23 at 1,008 [WEB]. Expect these to fall 20-40% at a direct factory price for 1k-5k [KNOWLEDGE].
- None of these is compatible with a $4-7 fan budget. Even the cheapest catalog blower at volume is about 2x the K04 budget line. That supports the custom-OEM route.

---

## 4. CORRECTIONS (to K04_fans_acoustics.md, to fans.json and to the first pass of this report)

1. **BFB0712HH** (K04: about 1.0 inH2O, 15.63 CFM, 4,300 rpm, 49.5 dBA): datasheet is **0.977 inH2O (243 Pa), 15.33 CFM, 4,400 rpm, 51.0 dBA**. First pass printed 248 Pa; **243 Pa is correct** (fans.json already uses 243.4).
2. **BFB1012 grades** (K04 table 4.1 rows L/M/H): K04's L (2,400 rpm, 21 CFM, 85 Pa, 42 dBA) and M (3,000 rpm, 26.6 CFM, 132 Pa, 47 dBA) are wrong. Use **L = 2,700 rpm, 19.07 CFM, 125 Pa, 0.32 A, 45.0 dBA; M = 3,200 rpm, 22.60 CFM, 186 Pa, 0.57 A, 49.0 dBA**. K04's H (31.9 CFM, 0.76 inH2O) does not match the H-F00 listing (0.80 A, 3,600 rpm, 25.4 CFM). It may be an -A grade figure; treat it as unconfirmed. fans.json's `delta_bfb1012h` curve should be replaced with an L or M entry.
3. **BFB1012VH**: 38 CFM, 486 Pa, 1.5 A, 60 dBA (first pass, stands). **"EH = PWM variant" (first pass) is probably wrong.** A Delta datasheet title groups VH, SH and EH as grades, so K04's EH-as-faster-grade may be right after all [UNVERIFIED].
4. **120x32 class** (fans.json `class_12032_h`: 2,900 rpm, 260 Pa, 14 W, 52 dBA): replace with **Delta BFB1212L/M/H at 2,100/2,300/2,500 rpm, 137/172/206 Pa, 4.8/7.0/9.8 W, 47/48.5/51 dBA**.
5. **Same Sky CBM-7530BF** (first pass): the -160's 1.6 inH2O and 58 dBA are now confirmed. **"Last number of the code = dBA x10" was wrong.** The -150 is **53.5 dBA, 1.03 inH2O**, not "about 49 dBA, 300+ Pa".
6. **K04 section 4 backward-curved estimate** (ebm-papst 100 x 25 class: about 5 W, about 3,000 rpm, 150-190 Pa, $50-90): the real small ebm-papst radials are 5,000-6,000 rpm, 7.5-20 W and 63-74 dB. The quiet 3,000 rpm, 5 W 100 mm off-the-shelf backward-curved wheel in fans.json `bc_100x25_cots` has no catalog part behind it; the closest real one is the Mechatronics MSI1225 at 120 mm (3,300 rpm, 10.6 W, 142 Pa, 51 dBA).
7. **V1 envelope**: K04 calls it a generic 75 x 75 x 30 mm blower with a 60 mm wheel. The ratings point to a **97x33 class (wheel about 70-76 mm)**.
8. **Operating temperature**: K04's "about 70 C bearing rating typical" is confirmed for every blower found. No 85 C blower was found.
9. **5 V windings**: none found for Same Sky; the first pass's hope for "-05x grades" is withdrawn.
10. **RER 100-25/12** discontinued (first pass, stands). **"RER 125-19/12"** (K04) returned nothing.

---

## 5. NOT CONFIRMED (with the query to use)

| Item | Why it matters | Query |
|---|---|---|
| A US listing of **CBM-7530BF-150-493-22** and **-140-454-22** (12 V PWM) in USD and in stock | Shortlist #1 | `"CBM-7530BF-150-493-22" mouser` ; DigiKey part search |
| **BFB1012L / M datasheet P-Q curve** (OCR column alignment uncertain) and the H/SH/EH rows | The quietest catalog route; model input | `Delta BFB1012 series specification pdf 97x94x33 BFB1012M-F00` |
| Real outline of BFB1012 (scroll shape, ears): does it fit a 125-130 mm puck? | Packaging | DigiKey drawing for BFB1012L-A; measure the V1 |
| **Nidec 24H** pinout, PWM polarity and frequency, rpm at 12 and 24 V, current | Mule motor | `Nidec 24H055M020 wiring diagram PWM brake FG` ; read the seller photos |
| Delta BUB0812HN-00 shut-off pressure and dBA | 80 mm square blower that fits the puck | `BUB0812HN-00 static pressure mmH2O dBA` |
| Sunon PMB1297PYB3 (2,700 rpm) pressure and dBA; Sanyo B97 low-speed rows | More large-slow candidates | `PMB1297PYB3-AY specification static pressure` |
| Mechatronics MSI1225 M / L grades | Slower backward-curved reference | `Mechatronics MSI1225M12 CFM static pressure` |
| Sinwan PFD100OPT speed, pressure, noise | 100 mm backward-curved reference | Open the Endrich PDF directly |
| Sunon MagLev 7530 (MF75), NMB BG07 / 07530GS, Orion OD75 blower data | Original brief items, now lower priority because 7530s are about 3 dB too loud | `NMB 07530GS-12 blower specification` |
| 85 C-rated blower or motor | Design temperature 85 C | Ask OEMs in the RFQ; `San Ace T wide temperature range blower` |
| Measured (not rated) noise of BFB1012L and CBM-7530BF-150 at reduced speed | The real acoustic margin | Bench test with the K04 section 14 method |
| Custom OEM quotes (tooling, MOQ, unit price, 85 C grade) | Production BOM | Send the K04 section 7.2 RFQ |

## Sources
First pass:
- https://www.mouser.com/datasheet/2/632/BFB0712HH_AWPH-2199709.pdf
- https://www.scribd.com/document/405671411/BFB75x75x25mm-pdf
- https://www.cytechsystems.com/product/bfb0712hh-af00
- https://www.digikey.hk/en/products/detail/delta-electronics/BFB1012VH-AF00/2560696
- https://auto.manualsonline.com/manuals/mfg/delta_electronics/bfb1012h.html?p=3
- https://uk.rs-online.com/web/p/centrifugal-fans/1919310
- https://www.digikey.in/en/products/detail/sanyo-denki-america-inc/9BMB12P2K01/6192094
- https://pcserverandparts.com/sanyo-denki-9bmb12p2k01-san-ace-b97-12v-3-4a-centrifugal-blower-fan/
- https://sanyodenki.com/archive/document/corporatedata/technicalreport/2009/TR27e_d_en.pdf
- https://www.lubielectronics.com/products/109bm12hc2-1
- https://catalog.pelonistechnologies.com/item/blowers/rd9733-series-dc-blower/rdm9733b
- https://www.newegg.com/p/3C6-05XF-001Z7
- https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-130-404-22/22217003
- https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-160-540-22
- https://www.farnell.com/datasheets/4783034.pdf
- https://snapeda.com/parts/CBM-7530BF-130-404-22/Same Sky/view-part
- https://www.digikey.my/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-160-540-22/22216988
- https://www.ebay.com/itm/136861439202
- https://uk.rs-online.com/web/p/centrifugal-fans/8257841
- https://digikey.cn/en/products/detail/ebm-papst-inc/RER100-25-12/441980
- https://octopart.com/part/ebm-papst/RER100-25%2F12
- https://www.xonelec.com/mpn/ebmpapst/rer1002512
- https://uk.rs-online.com/web/p/centrifugal-fans/0126420
- https://www.directindustry.com/prod/electronics-associates/product-4617202-2846254.html
- https://alibaba.co.uk/product-detail/121x37mm-Backward-Curve-Sirocco-High-Temp_10000019292726.html
- https://sunxfan.en.alibaba.com
- https://seller.alibaba.com/blogs/2026/southeast-asia/electronics-components/moq-leadtime-dc-fan-guide-alibaba-b2b

This pass:
- https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22
- https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-140-454-22
- https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-120-282-22
- https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-160-540
- https://www.sameskydevices.com/product/resource/cbm-75bf.pdf
- https://datasheets.globalspec.com/ds/cui-devices/cbm-7530bf-140-454/7acf06b6-e4bb-43d4-9f0c-cb20ee3d0a0c
- https://www.digikey.com/en/products/detail/same-sky/CBM-7530BF-140-454/22217041
- https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-140-454-20/22216994
- https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-240-454-22/19524721
- https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/CBM-7530BF-150-493-20/22217023
- https://www.findchips.com/search/BF24
- https://www.datasheets.com/delta-design/bfb1012l
- https://archive.org/download/manualsonline-id-da03e666-88f4-4db2-b31c-61984d6c5427/da03e666-88f4-4db2-b31c-61984d6c5427.pdf
- https://manualmachine.com/datasheet/bfb1012sh/23052320-datasheet-delta-electronics
- https://www.datasheets.com/delta-product-groups/bfb1012h
- https://www.digikey.com/en/products/detail/delta-electronics/BFB1012L-A/5013510
- https://www.digikey.com/en/products/detail/delta-electronics/BFB1012L-AF00/9351768
- https://www.digikey.com.mx/en/products/detail/delta-electronics/BFB1012M-AF00/5013507
- https://onlinecomponents.com/en/productdetail/delta-fans/bfb1012m-11251842.html
- https://onlinecomponents.com/en/delta-fans/bfb1012la-11251841.html
- https://www.futureelectronics.com/p/electromechanical--thermal-management--fans--dc-fan/bfb1012l-af00-delta-7064551
- https://octopart.com/bfb1012l-a-delta-8248346
- https://www.newark.com/delta-electronics/bfb1012l-a/blower-rounded-rect-97-8-mm-l/dp/10AN3225
- https://store.cwc-group.com/bfb1012l.html
- http://www.seekic.com/icdata/BFB1012L.html
- https://elcodis.com/parts/451017/BFB1212L-F00.html
- https://manualmachine.com/deltaelectronics/bfb1212l/1075780-user-manual
- https://www.digikey.com/en/products/detail/delta-electronics/BFB1212VH-TA50/2560602
- https://www.digikey.hk/en/products/detail/sunon-fans/PMB1297PYB1-AY-2-GN/1021216
- https://www.altronics.com.au/p/f1260-sunon-12-v-dc-fan-blower/
- https://uk.rs-online.com/web/p/centrifugal-fans/0126436
- https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-979433s-130-507-20
- https://www.digikey.ca/en/products/detail/same-sky-formerly-cui-devices/CBM-979433S-130-507/14558013
- https://www.digikey.ca/en/products/detail/same-sky-formerly-cui-devices/CBM-9330B-130-439-20/22217051
- https://www.sanyodenki.com/archive/document/corporatedata/technicalreport/2005/TR19e_c_en.pdf
- https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7466/RER101N.pdf
- https://uk.rs-online.com/web/p/centrifugal-fans/0251148
- https://uk.rs-online.com/web/p/centrifugal-fans/0251126
- https://octopart.com/part/ebm-papst/REF100-11%2F12
- https://endrich.com/Datenbl%C3%A4tter/Elektromechanik/PFD100OPT.pdf
- https://www.digikey.at/en/product-highlight/m/mechatronics/dc-backward-curved-motorized-impellers
- https://www.digikey.ca/en/products/detail/mechatronics-fan-group/MSI1225H24B-BBR/7606130
- https://www.digikey.ca/en/products/detail/mechatronics-fan-group/MSI1225H12B1-BBR/7606052
- https://mechatronics.com/products/dc-motorized-impellers/MSI1225
- https://uk.rs-online.com/web/p/centrifugal-fans/1919433
- https://www.ato.com/dc-backward-curved-centrifugal-fan
- https://www.nidec.com/en/product/search/category/B101/M102/S100/NCJ-spokes_24H
- https://ebay.com/itm/385896755465
- https://www.ebay.com/itm/24H-DC-12V-PWM-Brushless-Servo-Motor-CW-CCW-Built-in-Drive-Encoder-Nidec-/395808730650
- https://manuals.plus/ae/1005005576031092
- https://www.ti.com/tool/DRV10987EVM
- https://www.digikey.co.uk/en/products/detail/texas-instruments/DRV10987EVM/8105865
- https://www.dfrobot.com/product-3005.html
- https://www.dfrobot.com/product-3007.html
- https://simplefoc.com/simplefoc_mini_product_v1
- https://www.ebay.com/itm/356687495364
- https://rcdrone.top/products/new-2212-920kv-cw-ccw-brushles
- https://www.digikey.com/en/products/detail/delta-electronics/AFB0612EH-ABF00/1014366
- https://cn.elcodis.com/parts/2127066/AFB0612EH-A.html
- https://www.digikey.com/en/products/detail/delta-electronics/BFB0712HH-AF00/2560497
- https://www.findchips.com/search/bfb0712hh-af00
- https://www.mouser.com/en/ProductDetail/Delta-Electronics/BFB0712HH-A?qs=%2FW4LtXOBxKuBoYDgen8PIw%3D%3D
- https://digikey.cn/en/products/detail/delta-electronics/BUB0812HN-00/21556245
- https://pdf.bomkeyelectronics.com/pdf/23/BUB0812HN-00.pdf
- https://www.digikey.cn/en/products/detail/nmb-technologies-corporation/07530GS-24N-ATD-0/23315596
- https://products.sanyodenki.com/en/contents/hp0230/list.php?CNo=230
- https://sanyodenki.com/archive/document/corporatedata/technicalreport/2015/TR39E_p10_SanAceT_9GT_2nd.pdf
- https://www.arrow.com/en/products/rl48-1912/ebm-papst
- https://www.mouser.in/new/delta-electronics/delta-bub-blower-fans/
- https://catalog.pelonistechnologies.com/da/compare/blowers/rd9733-series-dc-blower
- https://tech4gamers.com/?p=310283
- https://graphicscardhub.com/best-92mm-fan/
- https://bit-tech.net/reviews/tech/cooling/whats-the-best-80mm-and-92mm-fan/2/
