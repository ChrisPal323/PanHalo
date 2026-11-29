# P03 - Power electronics: web sourcing scout (battery, charging, drive, control)

Date: 23 Nov 2026. Sibling knowledge report: `K08_battery_electronics.md` (Sections 12 and 13 read).
Searches used: 37 of 40 (2 in "extended" mode). Provenance tags: [WEB] = seen in a search result this session (site + exact product named); [KNOWLEDGE] = recalled, not confirmed today; [UNVERIFIED] = guess or conflicting.
Prices are single-quantity USD list prices from the named listing unless stated. Search snapshots are undated, so confirm on the page at checkout.

Bottom line:
1. **Build the prototype around a 5 V fan.** The parts that drive a 5 V fan at 8 W are confirmed: a Pololu U3V70F5 boost (7 A input continuous) behind an Adafruit bq24074 charger. A 12 V fan works too, with a Pololu U3V70F12 at $22.95, but it costs more and runs less efficiently.
2. **Do not drive 8 W through a TP4056 + DW01A + single-8205A module.** Its over-current trip is about 3.0-3.6 A [WEB], which is the cell current at 8 W and 3.0 V. Use a protected cell (its PCB trips at 10 A) and take the load from the cell, not from the module's OUT- pin.
3. **Cell choice for a hot lid: Samsung 30Q** (discharge rated to 75 C) or Molicel P28A (charge rated to 60 C). The Samsung 35E and LG MJ1 are rated to only 60 C on discharge and 45 C on charge.
4. **MT3608 boards are a 3-3.5 W part at 12 V**, not 4-5 W. Use one only for normal-mode bench tests.

---

## 1. SHORTLIST - order now for the prototype

| # | Item | Exact product / part | Seller + URL | Price | Key specs | Avail. / lead | Confidence | Why this one |
|---|---|---|---|---|---|---|---|---|
| 1 | Cell (main) | Samsung 35E 18650 3500 mAh 8 A, Protected Button Top | 18650BatteryStore, https://18650batterystore.com/products/samsung-35e-protected | $11.99 ea | 3.5 Ah; protection PCB trips at 10 A, dual MOSFET; 4-6 mm longer than a flat-top | In stock (snapshot) | [WEB] | Genuine-cell specialist, protected, button top. The 10 A trip is well above the 3.4 A boost draw. Same cell at IMR Batteries: https://imrbatteries.com/products/samsung-35e-18650-3500mah-8a-battery-protected-button-top |
| 1b | Cell (hot-lid tests) | Samsung 30Q 18650 3000 mAh 15 A (unprotected; protected version if listed) | 18650BatteryStore, https://www.18650batterystore.com/products/samsung-30q | price not captured (typ. $5-8 unprotected) | Datasheet: charge 0-50 C, discharge -20 to 75 C | Listed | spec [WEB], price [UNVERIFIED] | Best discharge temperature rating of the candidates. Use with an external protector or a protected holder. |
| 1c | Cell (easy, low-current work) | Adafruit "Lithium Ion Cylindrical Battery - 3.7v 2200mAh" PID 1781 | https://adafruit.com/products/1781 | $9.95 (1); $7.96 (100+) | Built-in protection (OV/UV/OC), pre-wired JST | Listed | [WEB] | Good for wiring up the charger and MCU. Protection current not given, so do not use it for 8 W boost runs. |
| 2 | Holder | Keystone **1043** (PC pin) 18650 holder; 1042 is the SMT version | DigiKey 36-1043-ND, https://www.digikey.com/en/products/detail/keystone-electronics/1043/2745669 | $2.90 (1); $1.92 (1k) | 1 cell, open, PC pin | ~22k in stock; 26 wk factory | [WEB] | Through-hole is easier for a student to solder. **Check that a protected 35E (~69-70 mm) fits before relying on it** (see NOT CONFIRMED). |
| 3 | Charger + power path | Adafruit Universal USB / DC / Solar Lithium Ion/Polymer charger - bq24074, PID 4755 | https://www.adafruit.com/products/4755 ; DigiKey 4755 | $14.95 (1); $11.96 (100+) | bq24074 linear charger with dynamic power path; USB-C input; TS pin (fixed 10 k on board) | DigiKey 331 in stock | price [WEB]; USB-C and TS details [KNOWLEDGE] | Same family as the production BQ24075/79. A real power path means the fan can run while the cell charges. Swap the TS resistor for the cell NTC. |
| 3b | Charger (alternate) | Adafruit bq25185 USB / DC / Solar Lithium Ion/Polymer charger, PID 6091 | https://www.adafruit.com/product/6091 | US price not captured (UK GBP 8.60 for the 5 V-boost version) | 250 / 500 / 1000 mA charge; LOAD output 3.0-4.5 V; up to 3 A spikes from the battery; LiPo/LiFePO4 jumper; **fixed, unmodifiable 6 h safety timer** | Listed (Adafruit, Jameco, PiShop) | [WEB] | Cheaper and smaller. The 6 h timer can stop a 3.5 Ah charge if the fan runs while it charges. |
| 4 | 5 V fan rail (up to 8 W) | Pololu 5V Step-Up Voltage Regulator **U3V70F5** (#2891) | https://www.pololu.com/product/2891 | price not captured (typ. ~$20-23) | VIN 2.9 V to VOUT; input 7 A prolonged, 8 A for seconds, 10 A instantaneous; EN (100 k pull-up) below 0.4 V = low-power off | Listed | spec [WEB], price [KNOWLEDGE] | Comfortably covers 8 W / 1.6 A at 5 V from a 3.0 V cell (about 3 A in). The EN pin gives a true off. |
| 4b | 5 V fan rail (up to ~5 W) | Pololu U3V40F5 (#4012) | https://www.pololu.com/product/4012 | not captured | VIN 1.3-5 V, start-up 2.7 V; 4 A prolonged / 4.5 A for seconds / 9.5 A instantaneous input; EN with 30 k pull-up | Listed | [WEB] | Smaller and cheaper. Marginal at 8 W from a 3.0 V cell. |
| 4c | 5 V rail, normal mode only | Adafruit MiniBoost 5V @ 1A - TPS61023, PID 4654 | DigiKey 4654 | ~$4-6 (DigiKey CA $6.28 CAD; eBay $5.95) | 5 V, 1 A out = 5 W | 754 in stock (DigiKey CA) | [WEB] | Only for 2-5 W tests. Will not do boost mode. |
| 5 | 12 V fan rail (only if a 12 V blower is chosen) | Pololu 12V Step-Up Voltage Regulator **U3V70F12** (#2895) | https://www.pololu.com/product/2895 | $22.95 (1); $17.87 (100) | Input 6 A prolonged, 7 A for seconds, 10 A instantaneous (switch-limited) | Pololu; RobotShop had 3 in stock | [WEB] | Only off-the-shelf 12 V board confirmed to deliver 8 W from one cell. Smaller siblings: U3V40F12 (#4016), U3V50F12 (#2568), U3V9F12 (#5585). |
| 5b | 12 V bench / normal mode | MT3608 adjustable boost module (generic) | Amazon / eBay multipacks | ~$1 ea in packs [KNOWLEDGE] | Real continuous limit at 12 V from 3.7 V is about 0.3 A / 3.6 W | - | limit [WEB] (done.land) | For 2-3 W bench runs only. |
| 6 | Charger for tests on the bench only | TP4056 Type-C module with DW01A + FS8205A | eBay 10-pack $7.80; eurilca 15-pack $9.99; Walmart 6-pack $6.24 | $0.67-1.04 ea | 1 A linear; no power path; DW01A trips at ~3-3.6 A | Plentiful | [WEB] | Useful only for charging spare cells. **Not suitable as the product's charger** (no power path, nuisance trips, many boards lack CC resistors). |
| 7 | MCU | Seeed Studio XIAO RP2040 | Seeed / DigiKey / Pi Hut | ~$5.40 launch price (Seeed); resellers $5-13 | RP2040; 25 kHz PWM easy; MicroPython | Widely stocked | price [WEB], PWM [KNOWLEDGE] | Matches K08 Appendix A firmware. The **XIAO RP2040 Plus** (~$4.90, SGM40567 charger) charges at only ~200 mA, so use it as an MCU only. |
| 7b | MCU (production-like) | ATtiny3217 / 1616 breakout (Adafruit seesaw ATtiny817/1616 boards) | Adafruit | not searched | megaTinyCore, UPDI | - | [KNOWLEDGE] | Only to rehearse the production firmware. Not needed for the first build. |
| 8 | Halo, quick option | Adafruit NeoPixel Ring 16 x 5050 RGBW (PID 2855 family) or 24-pixel ring | https://www.adafruit.com/categories/184 | 12 RGB $9.50; 16 RGB $9.95; 16 RGBW $11.95; 24 RGB $16.95; 24 RGBW $19.95 | Outer diameter: 12 px = 36.8-37 mm; 16 px = 44.5 mm; 24 px = 65.5 mm (52.2 mm inner) | Adafruit | [WEB] | None of these is large enough for a ~100-115 mm halo on a 120 mm puck. Use one under a light guide, or see 8b. |
| 8b | Halo, thin edge ring (recommended) | SK6812 4020 side-emitting addressable strip, 5 V, 144/m (4 mm) or 60/m | SuperLightingLED, https://www.superlightingled.com/5-volts-4mm-super-slim-sk6812-144-rgb-side-fire-led-strip-p-6943.html | not captured (typ. $15-30/m) [UNVERIFIED] | Side-fire 4020 LEDs with built-in SK6812 (WS2812-compatible) | Listed | [WEB] | Bend into a ~100 mm circle: 314 mm of strip is about 45 LEDs at 144/m or 19 at 60/m. Lights the edge of a clear ring light guide from the side. Firmware must cap brightness (up to 60 mA per pixel at full white). |
| 9 | Button | Adafruit Rugged Metal Pushbutton with LED ring, 16 mm momentary (PID 559 red, 481 blue, 3350 RGB 6 V) | https://www.adafruit.com/product/559 , /3350 | not captured (typ. ~$5-7) | 16 mm hole; rubber gasket; 3350 is 1 NO, red/white versions are 1 NO + 1 NC | Listed | spec [WEB], price [KNOWLEDGE] | No 12 mm Adafruit version exists. One Core Electronics listing (ADA481) says IP40/IP67, which needs confirming. Generic IP67 16 mm switches are on Newegg. |
| 10 | Exhaust NTC | Adafruit 10K Precision Epoxy Thermistor (3950 NTC), 1% | Adafruit (Pi Hut / Little Bird listings seen) | ~$4 at Adafruit [KNOWLEDGE]; reseller $8.20 | 10 k at 25 C +/-1 %; B25/50 = 3950 +/-1 %; -55 to 125 C; epoxy tip, **PVC leads** | Listed | [WEB] | PVC leads must stay out of the hot, greasy air path; K08 bans PVC near the lid. For the duct use a glass bead (DigiKey Analog Technologies ATH10K1R25, -40 to 270 C, 1 %, B3950) with PTFE-sleeved leads, or a stainless crimped probe (Newegg). |
| 11 | Thermal cut-off (pack) | Bourns Mini-Breaker **SC72AAA** (72 C) / **SC77AAA** (77 C) SMD, or axial **HC77AY-1** (77 C) | DigiKey, https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083 | not captured | 28 VDC, 25 A, resets at ~40 C; axial versions are welded to nickel tab | Listed | [WEB] | This is the battery-pack-grade part. Use a KSD9700 65 C N.C. 5 A bimetal (eBay/Newegg, ~$1-2) only as a cheap bench cut-off on a metal surface; sellers say it senses by contact only, not air. |
| 12 | Magnetic dock connector (optional) | Adafruit DIY Magnetic Connector, Straight 6 Contact Pins, 2.2 mm pitch (PID 5467); right-angle 3-pin (PID 5360) | https://www.adafruit.com/products/5467 | not captured | Magnets repel when reversed; solder tails | Some resellers sold out | [WEB] | No 2-pin version found. Use 2 of the 6 pins. |
| 13 | Wiring / fusing | JST-PH or JST-XH pigtails, silicone wire, ATM in-line fuse holder with a 4 A fuse, PTC (polyfuse) | Amazon / Adafruit | - | - | - | [KNOWLEDGE] | Commodity parts, not searched. K08 12.1 is still the list to follow. |

**Recommended prototype stack (5 V fan, 8 W boost):** protected Samsung 35E (or 30Q with an external protector) -> Keystone 1043 -> Adafruit bq24074 (USB-C, power path, NTC on the cell) -> Pololu U3V70F5 (EN from the MCU) -> 5 V 4-wire fan; XIAO RP2040 for 25 kHz PWM, tach, two NTCs, button and halo; Bourns 72 C TCO in series with the cell.

---

## 2. PRODUCTION SOURCING (price at 1k)

| Part class | Candidates | Price at 1k | MOQ / pack | Notes |
|---|---|---|---|---|
| 1S charger with power path | TI **BQ24075RGTR** | $0.47-0.56 (LCSC C15464 $0.558; Findchips $0.51-0.62) [WEB]; Mouser-channel $1.26 [WEB] | Reel 3k | Cheapest TI power-path part. 4.2 V regulation; terminate at 4.1 V in firmware if wanted. |
| | TI **BQ24079RGTR** (4.1 V) | $1.34-2.00 (Mouser $2.00; Octopart/Findchips $1.34) [WEB] | | Costs 2.5-4x the BQ24075. |
| | TI **BQ25185DLHR** | ~$0.87-1.03 (LCSC C19725033) [WEB] | | 1 A, chemistry select. **Fixed 6 h safety timer** [WEB, Adafruit guide]. |
| | TI **BQ25180YBGR** (I2C, WCSP) | $1.19-1.35 (LCSC C3682423) [WEB] | | WCSP is hard to hand-solder; production only. |
| | Injoinic **IP2312** (IP2312U_VSET) | ~$0.16 at 2.5k, $0.22 at 500 (LCSC C605432) [WEB] | | Switching 1S charger, no power path. Cost-down option. |
| Power-bank SoC (charge + 5 V boost in one) | Injoinic **IP5306** | ~$0.3-0.5 [KNOWLEDGE] | | **Turns itself off if the load stays under 45 mA for 32 s** [WEB, datasheet excerpts]. 2.1 A out. NTC pin not confirmed. Firmware must keep the load up or toggle KEY. |
| 5 V boost, 8 W | TI **TPS61022RWUR** | ~$0.86 (LCSC C915088, 9k stock) [WEB]; $1.84 at ichome [WEB] | Reel 3k | Sold as "8 A switch". One secondary source gives a **6.5 A minimum valley current limit** over temperature [WEB, Utmel]: size from that figure. |
| 12 V boost, 8 W | TI **TPS61088** (2.7-12 V in, 4.5-12.6 V out) | ~$1.0-1.5 [KNOWLEDGE]; LCSC C87357 listed | | Cheap modules ($10 Walmart, $38 Newegg) often start at 5 V and reach 12 V only by fast-charge negotiation [WEB]. Avoid them for the bench. |
| | MT3608 | $0.05-0.08 [KNOWLEDGE] | | Practical limit about 3.6 W / 0.3 A at 12 V from 3.7 V [WEB, done.land]; a 12 V MT3608 board is rated 5 W max and "gets warm" [WEB, Tindie]. Not for 8 W. |
| Cell protection | DW01A + FS8205A | ~$0.05 + $0.05 [KNOWLEDGE] | | Trip = 150 mV (120-180 mV spread; DW01A+G 200 mV) / (2 x 21-25 mOhm) = **~3.0-3.6 A** [WEB]. Too low for 8 W at end of discharge. Use two 8205A in parallel or the higher-threshold variant. |
| | XySemi **XB8089D / XB8089D0** (single chip, integrated FET ~20 mOhm, SOP-8 EP) | ~$0.10-0.15 [KNOWLEDGE]; LCSC C79928 / C2760005 | | 6 uA operating, 3 uA power-down [WEB]. **Trip current not confirmed**, so check the datasheet for a >= 6 A version. |
| | TI BQ2970x / BQ2980x | ~$0.3-0.5 [KNOWLEDGE] | | Not searched. |
| Pack thermal cut-off | Bourns SC72AAA / SC77AAA, HC77AY-1 | ~$0.3-0.6 [KNOWLEDGE] | | 72 / 77 C, 28 V, 25 A, resettable [WEB]. |
| MCU | **WCH CH32V003** (F4U6 / A4M6 / J4M6 / F4P6) | $0.10-0.15 at 2.5-5k (LCSC) [WEB] | | Cheapest option. Pin count is tight (K08). |
| | **Puya PY32F002A** | < $0.08 at 5k (2023 article) [WEB] | | Price is from 2023. |
| | **Microchip ATtiny3217** | $0.97-1.02 (LCSC ATTINY3217-MFR; Octopart -MN) [WEB] | | K08's pick for the pilot is confirmed at about $1. ATtiny1616 price not found. |
| Sensorless BLDC fan driver (bare impeller motor) | TI **DRV11873** (5-16 V, PWMIN 7-100 kHz, FG/RD open drain); **DRV10963** (5 V, PWM, FG); **DRV10964** (2.1-5.5 V, sinusoidal, PWM 15-100 kHz); **DRV10974/DRV10975** (12 V); Allegro **A4941** | ~$0.5-1.2 [KNOWLEDGE] | | DRV10964 can run straight from the cell or a 5 V rail [WEB for specs]. It only matters if the team builds its own motor and impeller. |
| 18650 cell (bare, tier-1) | Samsung 30Q / 35E, LG MJ1, Molicel P28A, EVE 35V | ~$2.5-4.0 at 1k [KNOWLEDGE] | Carton | Get an RFQ from a pack house (K08 VERIFY #9). |
| Holder (if user-replaceable) | Keystone 1043 | $1.92 at 1k; $1.61 at 2.5k [WEB] | | A welded pack plus connector is cheaper in production. |
| Addressable LED | SK6812 / WS2812B 4020 side-view, sold loose | 500-pc reels listed at SuperLightingLED [WEB]; ~$0.03-0.06 ea [KNOWLEDGE] | 500 | For a halo light guide on the PCB edge. |

---

## 3. Findings by topic

### 3.1 Cells: temperature ratings (K08 VERIFY #1)

| Cell | Charge | Discharge | Source |
|---|---|---|---|
| Samsung INR18650-**30Q** (v1.0, 2015) | 0 to 50 C (re-charge release < 45 C recommended) | **-20 to 75 C** (re-discharge release < 60 C) | [WEB] Samsung spec copies (TI E2E file, 18650BatteryStore 30Q page, datasheet4u) |
| Samsung INR18650-**35E** | 0 to 45 C | -10 to 60 C | [WEB] Rapidonline copy of the tentative spec, 18650BatteryStore, oomipood |
| LG INR18650 **MJ1** | 0 to 45 C | -20 to 60 C | [WEB] Farnell datasheet 2634739, Lygte-info, Tenergy |
| Molicel INR-18650-**P28A** | **0 to 60 C** | -40 to 60 C | [WEB] IMR Batteries PDF, BatterySpace, 18650BatteryStore, BLF review |

Design rule: **charge only between 5 and 43 C cell-surface temperature** in firmware (this covers all four cells). Cut off discharge at 58 C cell-surface, or at 70 C if the production cell is a 30Q. The 30Q is the only candidate rated above 60 C on discharge, which supports K08's choice of a "power-type, 75 C" cell. Molicel P28A is the only cell rated to charge above 45 C. Both are 2.8-3.0 Ah, about 15 % less runtime than the 35E.

### 3.2 Genuine-cell sellers
18650BatteryStore lists the protected 35E at $11.99, warns that protected button-tops are 4-6 mm longer, and says the protection PCB trips at 10 A [WEB]. IMR Batteries and 18650battery.com list the same protected 35E [WEB]. Abra ($22.77) and OnlyBatteries ($18.69) are more expensive [WEB]. Counterfeit Amazon "9900 mAh" cells and the Illumn seller were not searched. Rule [KNOWLEDGE]: buy cells only from a named specialist, never Amazon marketplace cells with inflated capacity ratings.

### 3.3 Charging
- Adafruit bq24074 board, PID 4755: $14.95 / $13.46 (10) / $11.96 (100) at Adafruit; DigiKey $14.95 with 331 in stock [WEB]. USB-C connector, 10 k TS resistor and jumper-set current are [KNOWLEDGE]. Confirm the TS pad layout on the Adafruit guide before cutting traces.
- Adafruit bq25185 family [WEB, Adafruit Learn]: about 1 A USB-C input; charge current jumper-selectable at 250 / 500 / 1000 mA; LOAD output 3.0-4.5 V; power path takes the load from input first and sends the surplus to the battery; up to 3 A load spikes from the battery; chemistry jumper (4.2 V Li-ion or 3.65 V LiFePO4). **The 6-hour safety timeout cannot be changed.** Variants have a 3.3 V buck (1 A) or a 5 V boost (1 A, PID 6106) built in. The 5 V 1 A boost cannot run boost mode.
- PowerBoost 1000C (PID 2465): $19.95 at Adafruit (Newegg $16.49), TPS61090 boost, charges at up to 1 A [WEB]. Its output is micro-USB-era 5 V at 1 A = 5 W, so it is not enough for boost. It is superseded by bq24074 + Pololu.
- TP4056 Type-C modules: $0.67-1.04 each in packs [WEB]. Their DW01A trip (~3-3.6 A) [WEB] will cut power at 8 W. [KNOWLEDGE] They have no power path, and many have no 5.1 k CC resistors, so they will not charge from a C-to-C cable.
- XIAO RP2040 Plus / SAMD21 Plus (Sep 2026): onboard SGM40567 charger, about 200 mA [WEB]. A 3.5 Ah cell would take about 18 h, so do not use it as the main charger.
- USB-C sink (K08 item 15) [KNOWLEDGE]: a 5 V-only sink needs 5.1 k Rd from each CC pin to GND, or C-to-C chargers will not supply VBUS. Advertised current is read from the CC voltage: vRd about 0.25-0.61 V = default, 0.70-1.16 V = 1.5 A, >= 1.31 V = 3.0 A. The thresholds were not re-checked today.

### 3.4 Boost converters
- Pololu U3V70F12: input 10 A instantaneous (switch-limited), 7 A for several seconds, 6 A prolonged; $22.95 / $17.87 at 100 [WEB]. U3V70F5: 10 / 8 / 7 A; VIN >= 2.9 V; EN below 0.4 V = off; 100 k pull-up [WEB]. U3V40F5: 9.5 / 4.5 / 4 A; 1.3-5 V in, starts at 2.7 V; 30 k EN pull-up [WEB].
- Input current at 8 W, 3.0 V and 88 % efficiency = 3.0 A (calculated). U3V70F5 or U3V70F12 handle this with margin. U3V40F5 is near its 4 A continuous limit.
- MT3608: continuous ~3.6 W / 0.3 A at 12 V from 3.7 V (done.land, which compares it with the TPS61088 at 18 W / 1.5 A); a 12 V MT3608 board on Tindie is rated 5 W max and warm; vendors say > 1.5 A needs a heatsink [WEB].
- TPS61088 modules: Walmart "WINDLAND" board $10.15 (claims 30 W, 5/9/12 V); Newegg $37.99 (defaults to 5 V, reaches 12 V by fast-charge negotiation) [WEB]. Not recommended for the bench.

### 3.5 2S option
IP2326 boards: 5 V USB-C in, 15 W boost charging to 8.4 V, built-in 2S balancing, 0.5-1.5 A settings on the LaskaKit PD-IP2326 [WEB]. One reference warns of inductor overheating on a 5 V 3 A source during long charges [WEB]. Verdict: **stay with 1S.** At 8 W, 1S plus a synchronous 5 V boost costs less and leaves out the balancer. 2S only pays off with a 12 V fan above about 10 W.

### 3.6 Controller, UI, sensors
- XIAO RP2040 launched at $5.40 at Seeed; XIAO SAMD21 ~$5 ($5.90 for the Plus); ESP32-C3 price not confirmed [WEB]. 25 kHz PWM [KNOWLEDGE]: RP2040 (125 MHz, wrap 4999 = 5000 steps), SAMD21 TCC, ESP32-C3 LEDC (~11-bit at 25 kHz) and ATtiny TCA (20 MHz, 800 steps) can all do it. Tach input by pin interrupt or PIO.
- NeoPixel rings: diameters and prices in the shortlist [WEB]. [KNOWLEDGE] Each pixel draws up to ~60 mA at full white, so a 24-pixel ring can draw 1.4 A. Cap brightness at about 10 % in firmware and power the ring from the 5 V rail or VSYS with a data-level shifter if needed.
- Halo: side-emitting SK6812 4020 strip (5 V, 60 or 144 per metre) is the common "halo/edge" part [WEB]. A Tindie "outwards facing 24 LED ring" (Blinkinlabs) also exists [WEB]. Loose 4020 side-view WS2812B LEDs sell in 500-pc reels [WEB], which suits a production ring PCB.
- Button: Adafruit 16 mm rugged metal pushbutton with LED ring, gasketed [WEB]. A 12 mm hole needs a generic part (not searched).
- NTC: Adafruit 10 k 3950 1 % epoxy probe, -55 to 125 C, PVC leads [WEB]; ATH10K1R25 glass bead at DigiKey, -40 to 270 C [WEB]; generic eBay waterproof 1 % probes, 10 for $9.83 [WEB].
- Thermal cut-offs: KSD9700 65 C N.C. 250 V 5 A (Surplus Tek, Newegg), contact sensing only [WEB]. Bourns SC72AAA / SC77AAA 72 / 77 C 28 V 25 A, reset 40 C; HC77AY-1 axial for battery packs [WEB].

### 3.7 Certification and marketplaces
- Amazon US (Seller Central help 200383420) [WEB]: **every seller must upload a UN 38.3 test summary at ASIN setup** for lithium-battery products. Third-party guides and seller forums list the expected safety standards as UL 2054, UL/CSA 62133 or IEC 62133-2 for device batteries (UL 2056 for power banks), with test reports from an ISO 17025 lab [WEB, not an Amazon primary page].
- [KNOWLEDGE] Kickstarter has no fixed certification list, but its hardware rules expect a working prototype. US retailers expect FCC Part 15B (unintentional radiator; Part 15C if wireless), plus a NRTL listing of the end product, typically UL 507 (electric fans) or UL 1026 (cooking appliances) style evaluation through ETL/UL. **The mapping to UL 507 vs UL 1026 was not verified.**

---

## 4. CORRECTIONS to K08

1. **MT3608 at 12 V:** K08 says "fine to 4-5 W at 12 V" (Sections 5, 8.2 P6, 12.1). Web evidence puts it at **about 3.6 W / 0.3 A continuous** (done.land), with a 5 W rating that runs warm (Tindie). Change the guidance to **<= 3-3.5 W**. Use it only for normal-mode bench tests.
2. **TPS61022 current limit:** K08 says "8 A valley current limit". The "8 A" is the switch rating. One secondary source gives **6.5 A minimum valley limit over temperature**. Size from 6.5 A (8 W still fits: about 3.4 A average from a 3.0 V cell plus ripple). The 1k price of about **$0.86 at LCSC** fits within K08's $0.65-1.10.
3. **BQ24075/79 price:** K08 gives $1.0-1.7 for both. Web shows **BQ24075 about $0.47-0.56** and **BQ24079 about $1.34-2.00** at 1k. The BQ24075 plus 4.1 V firmware termination (K08's own alternative) saves about $0.8-1.4.
4. **BQ25185 as a "$0.80 saving":** At 1k it is **about $0.87-1.03**, more than the BQ24075. It also has a **fixed 6 h safety timer** that K08 does not mention. If the fan runs while charging a 3.5 Ah cell at 1 A, the timer may stop the charge.
5. **Pololu prices:** K08 estimates "$8-18". The **U3V70F12 is $22.95** (1) and $17.87 (100). Expect $20-23 for the U3V70F5.
6. **Keystone holder:** **1042 is the SMT version ($5.82); 1043 is PC pin ($2.90; $1.92 at 1k)**. Order 1043 for hand soldering.
7. **DW01A protection:** K08 is right to require a >= 5-6 A trip. Web confirms a standard DW01A + single 8205A trips at only **~3.0-3.6 A**, so off-the-shelf TP4056 modules **will nuisance-trip at 8 W**.
8. **35E vs 30Q:** K08 lists the 35E as a prototype cell. Its datasheet discharge limit is **60 C, and charge only to 45 C**. For hot-lid runs use the 30Q (75 C discharge) or the P28A (60 C charge).
9. **ATtiny3217 price:** K08's $0.80-1.15 is confirmed at **$0.97-1.02** at 1k.
10. **CH32V003:** K08's $0.10-0.20 is confirmed (**$0.10-0.15** at 2.5-5k on LCSC).
11. **IP5306** (K08 VERIFY #6): **45 mA / 32 s light-load shutdown** and 2.1 A output confirmed. **NTC input not confirmed** for the IP5306 (the NTC and key features found belong to the IP5328). Architecture B with the IP5306 needs an external charge-temperature inhibit.
12. **Halo with a stock ring:** K08 suggests "NeoPixel ring behind a printed diffuser". The largest stock Adafruit ring is **65.5 mm OD**, too small for a ~100 mm halo on a 120 mm puck. Use a side-emitting 4020 strip or a custom ring PCB.

---

## 5. NOT CONFIRMED - still to check (exact queries)

| Item | Why | Query to use |
|---|---|---|
| Pololu U3V70F5 and U3V40F5 prices | Prototype budget | `pololu U3V70F5 2891 price` |
| Protected 35E length vs Keystone 1043 maximum cell length | Prototype fit (K08 #25) | `Keystone 1043 18650 holder maximum battery length protected cell` |
| Adafruit 4755 thermistor pads, default charge and input current, USB-C | Charger wiring (K08 #7) | `learn.adafruit.com bq24074 universal charger thermistor TS pad charge current jumper` |
| Adafruit bq25185 US price (PID 6091 / 6106) | Shopping list | `adafruit 6091 bq25185 price` |
| XB8089D over-current trip; BQ2970x 1k price | Protector >= 6 A | `XB8089D datasheet overcurrent protection current 6A`, `BQ29700 price 1000` |
| TPS61022 valley limit from the TI datasheet itself | Boost sizing | `TPS61022 datasheet valley current limit minimum 6.5 A` |
| BQ24075 TS thresholds, ISET/ILIM constants, SYSOFF (K08 #2) | Charger design | `bq24075 datasheet KISET KILIM TS thresholds SYSOFF` |
| Samsung 30Q protected-cell availability (US) | Hot-lid cell | `Samsung 30Q protected button top 18650batterystore` |
| Amazon counterfeit cells / Illumn | Seller guidance | `Illumn Samsung 30Q genuine`, `fake 18650 Amazon capacity test` |
| Side-emitting SK6812 4020 strip price per metre | Halo cost | `SK6812 4020 side emitting 144 led/m 5v price` |
| Sealed 12 mm momentary button (IP67) | Smaller knob | `12mm IP67 momentary metal push button ring LED 3V` |
| PY32F002A current LCSC price; STM32C011 1k price | Cost-down MCU | `PY32F002AF15P6TU LCSC price`, `STM32C011F4P6 price 1000` |
| UL 507 vs UL 1026 for a battery lid fan; US retailer NRTL expectations | Certification plan | `UL 507 battery operated fan cooking appliance UL 1026 scope` |
| USB-C vRd thresholds (K08 #15) | CC sensing | `USB Type-C sink vRd-USB vRd-1.5 vRd-3.0 thresholds` |
| DRV10964 / DRV11873 1k prices | Bare-motor option | `DRV10964 price 1000`, `DRV11873PWPR price` |
| IATA 2026 lithium rules (K08 #11) | Shipping | `IATA lithium battery guidance 2026 PI 967` |

---

## Sources (seen this session)
- Adafruit 4755: https://www.adafruit.com/products/4755 ; DigiKey https://www.digikey.com/en/products/detail/adafruit-industries-llc/4755/13231325
- Adafruit bq25185 guides: https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-lithium-ion-polymer-charger ; https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board ; product https://www.adafruit.com/product/6091
- Adafruit MiniBoost 4654: https://digikey.ca/en/products/detail/adafruit-industries-llc/4654/12697636
- Adafruit PowerBoost 1000C: https://adafruit.com/products/2465
- Adafruit 1781 cell: https://adafruit.com/products/1781
- Pololu: https://www.pololu.com/product/2895 ; https://www.pololu.com/product/2891 ; https://www.pololu.com/product/4012
- 18650BatteryStore 35E protected: https://18650batterystore.com/products/samsung-35e-protected ; 30Q: https://www.18650batterystore.com/products/samsung-30q ; P28A: https://18650batterystore.com/products/molicel-p28a
- IMR Batteries 35E protected: https://imrbatteries.com/products/samsung-35e-18650-3500mah-8a-battery-protected-button-top ; P28A PDF https://www.imrbatteries.com/content/molicel_p28a.pdf
- 30Q spec copy: https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/samsung_5F00_30q_5F00_data_5F00_sheet.pdf
- 35E spec copy: https://static.rapidonline.com/pdf/10-5181_v1.pdf
- LG MJ1: https://www.farnell.com/datasheets/2634739.pdf
- Keystone 1043: https://www.digikey.com/en/products/detail/keystone-electronics/1043/2745669 ; 1042: https://www.digikey.com/en/products/detail/keystone-electronics/1042/2745668
- MT3608 limits: https://done.land/components/power/powersupplies/dc-dc-converters/boost/tps61088/ ; https://www.tindie.com/products/m12labs/5w1a-max-boost-converter-5v-or-12v-output
- TP4056 Type-C packs: https://www.ebay.com/itm/166806910084 ; https://www.walmart.com/ip/1608593234
- DW01A / FS8205A: https://components101.com/ics/dw01a-battery-protection-ic ; electrodragon battery-protector-1s page
- BQ24079 / BQ24075 prices: https://www.mouser.com/ProductDetail/Texas-Instruments/BQ24079RGTR ; https://www.lcsc.com/product-detail/C15464.html ; https://www.findchips.com/search/BQ24075
- BQ25185 / BQ25180 / IP2312: https://www.lcsc.com/product-detail/C19725033.html ; https://www.lcsc.com/product-detail/C3682423.html ; https://www.lcsc.com/product-detail/DC-DC-Converters_INJOINIC-IP2312_C605432.html
- TPS61022: https://www.lcsc.com/product-image/C915088.html ; https://www.utmel.com/components/tps61022rwur-boost-converter-0-5-v-7-vqfn-and-switching-voltage-regulators?id=1610
- TPS61088 modules: https://www.walmart.com/ip/19253770787 ; https://www.newegg.com/p/2S7-07JP-2N865
- CH32V003: https://www.lcsc.com/product-detail/Microcontroller-Units-MCUs-MPUs-SOCs_WCH-Jiangsu-Qin-Heng-CH32V003F4U6_C5299908.html ; PY32: https://www.cnx-software.com/2023/02/09/8-cents-for-an-arm-cortex-m0-microcontroller-meet-puya-py32-series-mcus/
- ATtiny3217: https://octopart.com/part/microchip/ATTINY3217-MN
- IP5306 excerpt: https://electrokit.com/upload/quick/12/91/662c_IP5306.pdf
- IP2326: https://done.land/components/power/powersupplies/battery/chargers/charge/powermanagementics/ip2326/ ; https://laskakit.cz/en/la123029
- XB8089D: https://www.lcsc.com/product-detail/C79928.html
- BLDC drivers: https://www.ti.com/product/drv11873 ; https://ti.com/lit/gpn/DRV10963 ; https://ti.com/lit/gpn/DRV10964 ; https://www.ti.com/product/DRV10975 ; https://www.allegromicro.com/en/products/motor-drivers/brushless-dc-drivers/bldc-drivers/a4941
- XIAO: https://tomshardware.com/uk/news/seeed-xiao-rp2040-releases ; https://www.cnx-software.com/2026/09/07/xiao-samd21-plus-and-rp2040-plus-usb-c-boards-get-additional-gpio-pins-integrated-li-ion-battery-management/
- NeoPixel rings: https://www.adafruit.com/categories/184 ; side-emitting strip: https://www.superlightingled.com/5-volts-4mm-super-slim-sk6812-144-rgb-side-fire-led-strip-p-6943.html ; https://www.tindie.com/products/blinkinlabs/outwards-facing-24-led-ring
- Buttons: https://www.adafruit.com/product/559 ; https://www.adafruit.com/product/3350
- NTC: https://thepihut.com/products/10k-precision-epoxy-thermistor ; https://www.digikey.de/en/products/detail/analog-technologies/Thermistor-ATH10K1R25/18666326
- KSD9700: https://surplustek.ca/en/ksd9700-bimetal-temperature-switch-thermostat-control-65°c-n-c-250v-5a ; Bourns: https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083 ; https://uk.rs-online.com/p/thermal-fuses/2586363
- Magnetic connectors: https://www.adafruit.com/products/5467
- Amazon battery requirements: https://sellercentral.amazon.com/gp/help/external/200383420 ; https://www.compliancegate.com/?p=4744
