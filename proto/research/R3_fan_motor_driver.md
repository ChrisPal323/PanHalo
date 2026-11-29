# R3. Motor and driver for Module W (the printed 80 mm fan wheel)

Date: 27 November 2026. Research round R3 of the P1 brief (`proto/PROTO_BRIEF.md`, sections 7 to 9). Status: complete. Nothing here has been bought, measured or spun.

Files:
- this report;
- `proto/research/R3_motor_candidates.csv`: every motor looked at, one row each, with what is known, what is not, and where each fact came from;
- `proto/research/R3_motor_sizing.py`: the numbers of sections 1, 2.6 and 5.3 (run it with `python3`; it imports `proto/docs/P1_airpath_check.py`, so the fan and system model is exactly the architecture's).

## In plain words

1. **Recommended: the Scorpion SII-2205-1490KV (V2) motor, driven by a TI MCF8316A chip placed on the power board.**
   - The motor is a small model-aircraft motor, 27.9 mm across and 23 mm long, 35 g.
   - Its maker, Scorpion, states for its motors that the magnets are made to withstand up to 200 C and the winding wire is rated 180 C (seen on other Scorpion models' pages; ask for this model in writing). It is the only motor found whose maker states a heat rating that clears the gas case.
   - It costs about $20 (the maker's sale price; $39.99 list) and the maker's shop shows it in stock.
   - The chip is the right kind of driver for a quiet fan. It drives the motor with smooth sine-shaped currents ("field-oriented control"), not the six hard steps of a hobby speed controller that whine. It finds the motor's own electrical values by itself, holds a set speed, gives a speed signal, and is set up by the ESP32 over the I²C wires the boards already carry. No vendor tool is needed.
   - JLC can fit the chip: LCSC part C3681167, about 1,000 in stock at JLCPCB, about $3 each, on the day searched.
2. **It does what the fan asks, on induction and on gas.**
   - At 12 V it can reach about 12,000 rpm. The design needs 4,300 to 6,700 rpm on induction, up to about 9,200 rpm on gas with a loaded filter, and about 10,600 rpm with the 30 % headroom on gas.
   - The chip's own speed limit is 1.5 kHz electrical, which is about 12,850 rpm for this motor.
   - The torque needed is small: 2.5 to 10 mN·m (thousandths of a newton-metre). That is a sixth or less of what this motor is built for (about 64 mN·m at its 10 A rating, est.), so it runs cool and lasts.
3. **Gas changes the motor choice.** The motor sits in the fan's inlet, in the filtered gas: 85 to 125 C on gas, plus about 5 to 30 K of its own heat (est.). The usual drone motors use "N52H" magnets, rated to 120 C. At 130 to 155 C those magnets lose some strength for good. That is why the recommendation is a motor with a stated 200 C magnet rating, not the cheaper and more common drone motors.
4. **No separate driver board is needed.** The chip and about 15 small parts go on the power board, beside the 12 V boost converter. The motor's three wires come up through the aluminium plate into a 3-way plug-in screw terminal. This drops the separate driver board and the 7-way cable planned for order 2.
   - A motor with its driver built in would also need no driver chip. None found is usable: their electronics would sit in the 85 to 125 C gas, they are rated on a 50 C basis or not at all, and the ones with data are far too slow at 12 V.
5. **Supply: keep the 12 V boost.** Every suitable driver chip needs at least 4.5 to 8 V, so none runs from one lithium cell directly. The boost also keeps the top speed the same as the cell runs down.
6. **The one drawback is height.** Every motor that can be bought is taller than the flat custom motor that V2 assumed. With this motor the Module W drum is about **14.5 mm taller than V2** if the motor's shaft is shortened once (a guide for the cut is part of the JLC order), and about **21 mm taller** if the shaft is left as delivered. Module B's drum is about 17 to 18 mm taller (ruling 8), so with the shortened shaft Module W is no taller than Module B.
7. **Second choice:** Scorpion SII-2208-1280KV (V2), with the same chip. It is the same family with a longer stator: more torque and more mass to soak up heat, about 3 mm taller, and a little less efficient at these light loads.
   - For bench work on induction only, a common 2207-size drone motor (about 1,700 KV, M5 prop shaft) is the simplest to mount: the wheel goes on like a propeller. Its magnets are not reliably rated for gas (most makers state N52H, 120 C).
8. **How the wheel is fixed.** A small machined aluminium hub adapter (JLCCNC) clamps onto the motor shaft with one screw. The printed wheel is centred on the adapter's spigot and held by three M2 screws with spring washers. Wheel and adapter are balanced together on a cheap magnetic propeller balancer. Small pieces of polyimide tape go on a printed balance lip, where the spin presses them outward against the lip instead of tearing them off.
9. **Cost of the fan parts for Module W** (est.): 3 motors about $60 plus shipping, the chip and its parts about $5 per power board, 4 hub adapters and the cutting guide about $30 to $60 at JLCCNC, a balancer about $20. Total about $120 to $150.
10. **What you must check before ordering** is in section 4.4: the motor's dimension drawing, its shaft length and mounting holes, and a written answer from Scorpion on the magnet grade. Above all, **buy the motors first and measure them**, before the aluminium plate and the wheel are released to JLC.

## Decisions for the lead (details in section 6)

1. The driver chip goes **on the power board**, not on a separate board in order 2 (this changes ruling 8, answer 18). It matters now that gas moves Module W into the first order.
2. **The 8 W fan power cap on gas.** On gas, High needs about 10 to 14 W (est.). At 8 W, High gives about 5.0 to 5.5 L/s of room air instead of 6.0 L/s. "Remove the heat" may need a higher cap. That decision belongs with the gas study and the battery budget.
3. **The shaft cut:** accept one guided cut of the motor shaft (drum +14.5 mm), or leave the shaft whole (drum +21 mm).
4. **The printed nylon wheel at 125 C** is past PA12's long-term limit of about 100 to 110 C (R1). It is for R5 and the CAD job, but it decides whether the gas case can run at the speeds above.

## How facts are tagged

| Tag | Meaning |
|---|---|
| [WEB-R3] | Seen in a web search result in this round (the source is named in section 8) |
| [R1], [R2], [P01], [P03], [K04], [K08] | From the earlier reports in `proto/research/` and `research/` |
| [V4] | CAD V4 parameters (`cad/PARAMS_v4.md`) |
| [arch] | `proto/docs/P1_architecture.md` |
| [model] | The 1-D air-path model (`analysis/model/results/v2_fix.md`) through `P1_airpath_check.py` and this round's `R3_motor_sizing.py` |
| (est.) | My calculation or estimate; the method is given |
| (recalled) | From engineering memory, not checked in this round |
| UNCONFIRMED | Not confirmed by a search result or an earlier report: on the founder's check list (section 7) |

No page could be opened from this machine. Every [WEB-R3] fact comes from the text of a search result, which is often a summary of the page. The founder should open each link before ordering.

---

## 1. What the fan asks of the motor

### 1.1 Basis and assumptions

- **System and fan.** Taken unchanged from `P1_airpath_check.py` [arch, model]: the P1 system with the 3.0 mm pleat pitch (ruling 8.6), Module W's printed wheel at 0.85 of the V2 target curve, and room air of 3.0 / 4.0 / 6.0 L/s at Low / Medium / High. "Filter due" doubles the media's resistance.
- **Induction:** the gas at the fan is 79.7 / 71.9 / 62.5 C at Low / Medium / High [model].
- **Gas (new):** the same room-air mass flow, but the gas through the fan is at 85, 105 or 125 C (the lead's range; the gas study will replace it). Three effects follow:
  - the volume flow grows with absolute temperature;
  - the laminar losses (pleat media, pleat channels, carbon honeycomb) grow with viscosity times volume flow;
  - every other loss grows with absolute temperature at a fixed mass flow;
  - the fan's pressure at a given speed falls with density (est., `R3_motor_sizing.py`).
- **Shaft power** = air power (static pressure × hot volume flow) / fan static efficiency. I assumed **0.35** as the central value and **0.28** for a rough printed wheel (sizing case).
  - K04 puts 38 to 40 % at the optimistic end for an 80 mm wheel.
  - The model's 24 % wire-to-air implies about 0.35 to 0.37 if the motor and drive together reach 65 to 70 % [K04, model].
- **Torque** = shaft power / angular speed.

### 1.2 Speed, power and torque at each point (estimates)

| Case | Setting | Gas at the fan | Fan speed | Air power | Shaft power, central / rough wheel | Torque, central / rough wheel |
|---|---|---|---|---|---|---|
| Induction | Low, clean / filter due | 80 C | 4,276 / 5,021 rpm | 0.39 / 0.57 W | 1.10 / 1.38 W ; 1.64 / 2.05 W | 2.5 / 3.1 ; 3.1 / 3.9 mN·m |
| Induction | Medium, clean / filter due | 72 C | 5,092 / 5,866 rpm | 0.68 / 0.98 W | 1.96 / 2.45 ; 2.80 / 3.51 W | 3.7 / 4.6 ; 4.6 / 5.7 mN·m |
| Induction | High, clean / filter due | 63 C | 6,720 / 7,525 rpm | 1.65 / 2.23 W | 4.71 / 5.89 ; 6.37 / 7.97 W | 6.7 / 8.4 ; 8.1 / 10.1 mN·m |
| Gas | Low, clean / filter due | 125 C | 4,932 / 5,829 rpm | 0.52 / 0.78 W | 1.49 / 1.86 ; 2.23 / 2.79 W | 2.9 / 3.6 ; 3.7 / 4.6 mN·m |
| Gas | Medium, clean / filter due | 125 C | 6,013 / 6,974 rpm | 0.97 / 1.41 W | 2.77 / 3.46 ; 4.02 / 5.02 W | 4.4 / 5.5 ; 5.5 / 6.9 mN·m |
| Gas | High, clean / filter due | 125 C | 8,147 / 9,206 rpm | 2.47 / 3.40 W | 7.05 / 8.81 ; 9.70 / 12.13 W | 8.3 / 10.3 ; 10.1 / 12.6 mN·m |
| Gas | High, clean / filter due | 85 C | 7,230 / 8,124 rpm | 1.92 / 2.62 W | 5.49 / 6.87 ; 7.48 / 9.35 W | 7.3 / 9.1 ; 8.8 / 11.0 mN·m |
| Gas | High, clean / filter due | 105 C | 7,687 / 8,662 rpm | 2.19 / 2.99 W | 6.24 / 7.80 ; 8.55 / 10.68 W | 7.8 / 9.7 ; 9.4 / 11.8 mN·m |

**Speed headroom (ruling 7.1: 1.3 × the design speed, because the printed wheel's real curve is unknown):**

| Case | High clean × 1.3 | High filter due × 1.3 |
|---|---|---|
| Induction | 8,737 rpm (the architecture's 8,700) | 9,782 rpm |
| Gas 85 C | 9,399 rpm | 10,561 rpm |
| Gas 105 C | 9,993 rpm | 11,261 rpm |
| Gas 125 C | 10,592 rpm | 11,968 rpm |

The headroom is mainly a speed requirement, not a torque requirement. A wheel that is weaker than expected needs more speed for the same air, and at a given speed it also takes less torque. At full headroom speed on the same system curve, the torque would be up to about 14 to 17 mN·m (est.). The 8 W cap stops the fan well before that (section 6, issue 2).

### 1.3 The requirements that follow (used to judge every motor and driver)

| # | Requirement | Value | Why |
|---|---|---|---|
| Q1 | Top speed at 12 V, loaded | **12,000 rpm or more** | Covers the gas High point with a loaded filter (9,200 rpm), the 1.3 × headroom on gas (10,600 rpm), and the headroom on the gas filter-due point (about 12,000 rpm) |
| Q2 | Continuous torque | **15 mN·m or more** without overheating | The largest point in 1.2 with margin; trivial for any 22 mm motor (est.) |
| Q3 | Shaft power | 1 to 10 W in use, 15 W peak | 1.2 |
| Q4 | Temperature | Running in 125 C gas plus its own rise; 120 C soak with the fan off. Magnets SH grade (150 C) or better, winding 180 C class, no plastic in the rotor | Lead's gas range; the motor sits in the wheel's eye |
| Q5 | Noise | No whine: three-phase sinusoidal or field-oriented drive, PWM above 25 kHz; 12 or more stator teeth | K04, P01 |
| Q6 | Speed signal | A pulse output or a readable speed for the firmware's closed loop | Firmware profile `FAN_W_FOC` [arch 5.11] |
| Q7 | Electrical frequency | Within the driver's limit at 12,000 rpm (7 pole pairs: 1,400 Hz) | MCF8316A limit 1,500 Hz [WEB-R3] |
| Q8 | Size | Bell 30 mm or less across (the wheel's hub cup is about 32 mm); as short as possible | V2 drum [arch 3.5] |
| Q9 | Hub | A shaft or bell face that a machined adapter can clamp concentrically | Balance |
| Q10 | Wiring | Pre-fitted leads that go into a plug-in screw terminal without soldering | Ruling 7.5 |

---

## 2. Motors compared

Every row below is in `R3_motor_candidates.csv`, with more columns: dimensions, bearings, leads, price, link, sources and what is unknown.

### 2.1 The families, in one table

| Family | Examples looked at | Speed at 12 V | Heat (gas 125 C) | Size and mount | Verdict |
|---|---|---|---|---|---|
| **22xx outrunner, model aircraft, thin stator (22 × 5 to 8 mm)** | **Scorpion SII-2205-1490 / -1585 (V2)**, SII-2208-1280 / -1100 (V2) | 15,000-18,000 rpm free (est.) | Maker's claim: magnets to 200 C, wire 180 C, stator epoxy coated [WEB-R3] | 27.9 × 23 mm, 35 g; 3 mm shaft, 42 mm long, press-fitted [WEB-R3] | **Chosen** (2205 first, 2208 second) |
| 22xx outrunner, model aircraft, 12 mm stator | Scorpion SII-2212 (885 / 960 / 1400 KV), SunnySky X2212 V3 1400 KV, HobbyKing D2822 1100 / 1450 KV | 10,600-17,400 rpm free | Scorpion: as above; others: not stated | About 7 to 10 mm taller than a 2205 (est.); 885 KV too slow under load | Rejected: height and iron loss |
| 22xx outrunner, FPV drone (22 × 7 mm, 1,650-2,700 KV) | iFlight XING2 2207 1750, ID2207; Brotherhobby Speed Shield 2207.5; AxisFlying AF227; MAD BSC2207.5; EMAX ECO II 2207 | 20,000-32,000 rpm free | **N52H** stated by iFlight, Brotherhobby, AxisFlying (120 C class); EMAX says N52SH on one listing and N52 on another [WEB-R3] | Bell about 27.9 mm; M5 prop shaft; 16 × 16 M3 (EMAX) or D16 M3 × 4 (MAD) [WEB-R3]; 30-35 g | **Bench and induction fallback only** (simplest mount; magnets not rated for gas; high iron loss, section 2.6) |
| 23xx FPV, KDE | KDE2304XF-2350, 1806XF-2350 | about 27,000 rpm free | Not stated | 1806XF: Ø23 × 16.7 mm, 18 g [WEB-R3] | Not chosen: no heat rating found, high KV |
| 28xx outrunner | 2806.5 FPV class, Turnigy 2836-1000 (80 g), Fingertech F2822-1100 | 12,000-15,000 rpm free | Not stated | Bell about 33 to 35 mm (recalled): wider than the 32 mm hub cup | Rejected: too wide, heavier, more iron loss, nothing gained at a few watts |
| Gimbal motors | DFRobot FIT1034 (2804), FIT1035 (2208) | **2,600 / 1,800 rpm free** [P01] | - | Flat, hollow shaft | Rejected: far too slow |
| Industrial BLDC with built-in driver | Nidec 24H055M020 (inner rotor); MinebeaMitsumi (NMB) BKL5, BLIM5C01CH3, BCL3, DNQ12M | 24H: about 3,020 rpm at 12 V [P01]; NMB: not published in the excerpts | Electronics inside the motor, in the hot gas; NMB BLIM5's life is rated at 50 C (2,000 h) [WEB-R3] | Outlines not found | Rejected (section 3.6) |
| Industrial flat BLDC, no driver | Faulhaber 2214S012BXT R; maxon EC 32 / EC 45 flat | Faulhaber 12 V: 2,590 rpm listed, 9 W, 10.2 mN·m [WEB-R3] | About 100 C ambient class (recalled) | Ø22 × 26.2 mm [WEB-R3]; Hall sensors | Rejected: too slow at 12 V, not rated for gas, costly |
| Radial fan motor-and-wheel units | ebm-papst RER 101 N, REF 100-11/12; Mechatronics MSI1225; Sanyo C150 | 5,000-6,000 rpm | Rated about 60 to 70 C (recalled) | 100-150 mm wheels for 15-50 L/s [P01] | Rejected: they would stall at our 4-7 L/s; loud (63-74 dB) [P01] |

### 2.2 The recommended motor: Scorpion SII-2205-1490KV (V2)

What is known, for the CAD and the boards. The 1490 and the 1585 KV motors are the same body with different windings. Where only the 1585's figure was seen, it is marked "(1585)".

| Item | Value | Source |
|---|---|---|
| Stator | 22.0 mm × 5.0 mm, 12 teeth, 14 magnet poles (7 pole pairs) | [WEB-R3] (1585) |
| KV | 1,490 rpm/V | [WEB-R3] (maker's page title) |
| Outside diameter (bell) | 27.9 mm | [WEB-R3] (1585) |
| Body length | 23.0 mm | [WEB-R3] (1585) |
| Shaft | 2.98 mm diameter, 42 mm overall | [WEB-R3] (1585) |
| Shaft fixing | A slight press fit into the aluminium front housing (the bell), with setscrew keyways and a retaining collar at the rear. Moving or replacing it needs an arbor press or a drill press | [WEB-R3] (Scorpion shaft kits and shaft-change guide) |
| Front shaft beyond the bell | About 16 mm (est.: 42 − 23 − about 3 at the rear) | UNCONFIRMED: read it from the maker's dimension drawing |
| Mount | Back face tapped for M3. Ships with a 22 mm cross mount, 4 × M3 screws and a 3 mm threaded prop adapter | [WEB-R3] (1585). Hole pattern, thread depth and rear collar size UNCONFIRMED |
| Mass | 35.4 g | [WEB-R3] (1585) |
| Winding resistance Rm | 0.182 Ω (1585). About 0.21 Ω for the 1490 (est., scaled with KV²) | [WEB-R3] (1585) |
| No-load current | 0.47 A at 10 V (1585). The 1490 is about 0.43 A (est.) | [WEB-R3] (1585) |
| Maximum continuous current | 10 A (1585); P1 needs 2 A at most | [WEB-R3] |
| Rated supply | 3S lithium (about 11.1 V) | [WEB-R3] (1585) |
| Magnets | "Custom manufactured to withstand temperatures of up to 200 degrees C" (the maker's general statement) | [WEB-R3]. The grade for this motor is UNCONFIRMED: ask in writing |
| Winding | Wire rated 180 C; stators epoxy coated | [WEB-R3] (the maker's general statement) |
| Bearings | Ball bearings (excluded from the 2-year warranty) | [WEB-R3]. Sizes and grease temperature UNCONFIRMED |
| Leads | Three phase leads | Length, gauge and connector UNCONFIRMED |
| Price, stock | $20.00 sale, $39.99 list, "in stock" on the maker's site (currency not stated); digitec.ch also lists it ("3 mm shaft") | [WEB-R3], 27 November 2026 |

Why this motor:
- **Heat:** the only motor found with a maker's heat statement that clears 125 C gas plus self-heating (section 2.7).
- **Electrical fit:** KV 1,490 at 12 V gives about 17,000 rpm free (est.), enough for Q1 with room for the voltage the driver loses. Its winding is the most comfortable for the driver chip among the fast-enough motors: the lower the KV, the higher the inductance, and the smaller the current ripple at a given PWM frequency (est.).
- **Efficiency:** its thin 5 mm stator wastes less in the iron at our speeds than the 7 mm FPV motors (section 2.6).
- **Size:** 27.9 mm fits inside a hub cup of about 33 mm.
- **Price:** about $20.

What is against it:
- **The long, press-fitted shaft** (section 5.3).
- **Its data come partly from its 1585 KV sibling.**
- **It ships from Hong Kong** (UNCONFIRMED: shipping time to the US).

### 2.3 Second choice: Scorpion SII-2208-1280KV (V2)

- **What is known:** 22.0 × 8.0 mm stator, 12N14P, KV 1,280, Rm 0.150 Ω, no-load current 0.47 A at 10 V [WEB-R3]. The family statement on magnets (200 C) and wire (180 C) applies.
- **Against the 2205:**
  - about 3 mm taller (est.);
  - more torque and more thermal mass;
  - more iron loss at a given speed: its no-load loss is the same 4.7 W but at 12,800 rpm instead of 15,850, so the motor is 3 to 7 points less efficient at our loads (section 2.6);
  - less spare speed: 12,000 rpm needs about 9.3 V of the 12 V.
- **Choose it** if the SII-2205 is not available, or if the first bench test shows the 2205 running too hot in the gas case.

### 2.4 The common drone motors (2207 size) and why they are only a fallback

- **Mounting:** they mount most simply. A 5 mm titanium shaft with an M5 thread takes the wheel like a propeller, under the motor's own nut. They come in thread directions to suit the rotation (iFlight lists a "CW screw-thread version" of the ID2207) [WEB-R3].
- **Heat:** iFlight, Brotherhobby and AxisFlying state **N52H** magnets, a 120 C class [WEB-R3]. EMAX states N52SH (150 C class) on its ECO II 2207 2400 KV listing, but plain N52 on the 1700 KV listing [WEB-R3]. Neither claim can be relied on without a written answer from the seller.
- **Efficiency:** their thicker stators and bigger magnets waste 2 to 5 W in the iron at our speeds (est. from recalled no-load currents, section 2.6). That means more heat in the gas and less runtime.
- **Use:** buy two as bench spares, run them on induction, or on gas only if the gas study shows the fan's gas below about 105 C.

### 2.5 Why the other families fail

- **Gimbal motors:** wound for slow, precise motion. 2,600 rpm free at 12 V [P01], a fifth of Q1.
- **Built-in driver motors** (Nidec 24H; NMB BKL5, BLIM5, BCL3): they would remove the driver chip, but:
  - their electronics would sit in the gas;
  - NMB rates the BLIM5's life at 50 C [WEB-R3];
  - the 24H gives about 3,020 rpm at 12 V [P01];
  - no outline or speed was found for the NMB parts.
- **Faulhaber and maxon flat motors:** well documented, but the 12 V windings are slow (2,590 rpm listed for the Faulhaber [WEB-R3]). They need Hall sensors, which add a hot sensor board and a 5- or 8-wire cable, and they are rated about 100 C ambient (recalled).
- **Radial fan units:** wheels two to three times our size for flows four to ten times ours. They would run in stall at our duty [P01].
- **28xx and 22 × 12 mm motors:** wider or taller, heavier, more iron loss. A few watts gains nothing from them.

### 2.6 Losses and efficiency at our duty (estimates, `R3_motor_sizing.py`)

Method:
- **Iron, bearing and windage loss:** the maker's no-load loss (no-load current × 10 V at its free speed), scaled with speed to the power 1.5 (est.; the exponent is somewhere between 1.3 and 1.8).
- **Copper loss:** current² × Rm, with the current set by the torque and the motor's torque constant (9.549 / KV in N·m per amp).
- **Driver loss:** MCF8316A conduction at 0.14 Ω (95 mΩ at 25 C, hot), 2 % switching and 0.15 W standing loss (est.).

| Motor | Medium clean, induction: electrical / motor efficiency / wire-to-air | High clean, induction | Gas 125 C, High clean | Gas 125 C, High filter due |
|---|---|---|---|---|
| Scorpion SII-2205-1490 | 3.30 W / 66 % / 21 % | 7.03 W / 74 % / 23 % | 10.2 W / 76 % / 24 % | 13.7 W / 77 % / 25 % |
| Scorpion SII-2205-1585 | 3.32 W / 66 % / 21 % | 7.08 W / 74 % / 23 % | 10.3 W | 13.8 W |
| Scorpion SII-2208-1280 | 3.57 W / 61 % / 19 % | 7.34 W / 70 % / 22 % | 10.6 W | 14.1 W |
| FPV 2207 about 1,750 KV (no-load current recalled, about 1.4 A at 10 V) | 4.94 W / 46 % / 14 % | 9.55 W / 57 % / 17 % | 13.5 W | 17.7 W |

Reading:
- **The thin-stator Scorpion meets the model's assumed 24 % wire-to-air at High.** At Medium it reaches about 21 %: about 3.3 W instead of the model's 2.95 W, so about 2.0 h of continuous Medium instead of 2.2 h (est.).
- **The FPV 2207 wastes 1.5 to 4 W more** for the same air. On a battery lid that settles it.
- **Every gas High point needs more than the 8 W cap** (section 6, issue 2).

### 2.7 Heat: what limits a motor at 125 C, and the margins

The motor hangs in the wheel's eye (section 5.1), so it sits in the filtered gas.

**Self-heating:**
- Its losses (iron plus copper) are about 1.0 W at Medium and 1.7 to 2.8 W at High (2.6).
- The spinning bell in the inflow sheds about 0.10 to 0.15 W/K (est.: about 50 to 60 W/m²K over about 2.4e-3 m²).
- So the motor runs about **6 to 28 K above the gas**: **about 130 to 155 C on gas at 125 C** (about 140 to 145 C at the 8 W cap) and about 70 to 95 C on induction (est.).

| Part of the motor | What it tolerates | Margin on gas (130-155 C) |
|---|---|---|
| Magnets | N52H about 120 C; N52SH about 150 C; UH about 180 C; Scorpion's claim 200 C (recalled grade limits, [WEB-R3] for the claim). In an outrunner the magnets sit in a nearly closed iron circuit and our currents are tiny (2 A against a 10 A rating), so the real limit is somewhat above the grade's rated figure (est.) | N52H: no (some permanent loss of strength is likely, est.). N52SH: marginal. Scorpion: yes |
| Magnet glue | The spin presses an outrunner's magnets outward against the steel bell, so the glue is not pulled off by speed. Softening is tolerated (est.) | Yes |
| Winding enamel | 180 C class [WEB-R3 for Scorpion] | Yes |
| Bearings and grease | Common lithium greases are good to about 120 to 130 C (recalled). Grease life roughly halves for each 10 to 15 K above about 70 C [R2 1.7] | Shortened life: hundreds of hours at 140 C (est.), which is enough for a prototype. Log fan hours and keep spare motors |
| Lead insulation | Silicone, 150 to 200 C (recalled) | Yes |

**The 120 C fan-off soak:** no current, no self-heating, so 120 C is the motor's temperature. That is within every rating except plain N52 magnets.

**A health check the driver gives for free.** The MCF8316A's motor parameter extraction measures the back-EMF constant [WEB-R3]. If the magnets lose strength, the measured constant falls (and the KV rises). The firmware can log it at each power-up and warn at a 5 % drop (est. threshold).

---

## 3. Drivers

### 3.1 (a) Bought speed controllers

| Controller | Firmware and drive | Lowest supply | Speed signal | Noise | Size, connectors | Verdict |
|---|---|---|---|---|---|---|
| Small drone ESC running **AM32** | Open-source firmware for STM32 ESCs. Servo PWM and DShot 300 / 600 input; **bidirectional DShot returns the motor rpm on the signal wire**; KISS telemetry; variable PWM frequency; a **sinusoidal start-up mode** [WEB-R3]. Running drive is six-step (trapezoidal) (recalled) | 2S class; the release notes mention "startup boost for 1-2s ESCs" [WEB-R3]; the exact minimum is UNCONFIRMED | Yes: eRPM over bidirectional DShot (the ESP32-C3 would generate DShot with its RMT peripheral), or a telemetry wire | Six-step drive whines at the commutation rate [P01, K04] | About 20-30 mm square, 3-6 g; mostly solder pads (recalled) | **Bench only** (aerodynamic tests); fails Q5 and Q10 |
| BLHeli_S / Bluejay ESC | Six-step; Bluejay adds bidirectional DShot (recalled) | 2S class (recalled) | eRPM (Bluejay) | Whines | Solder pads | Bench only |
| **VESC** FOC controller (Flipsky Mini FSESC6.7 Pro 70A) | FOC (sinusoidal), BLDC and DC modes; PPM, ADC, NRF and UART inputs; 150,000 eRPM [WEB-R3]; set up with the VESC Tool program (recalled) | **14 V (4S)** for the Mini; the full-size FSESC 6.7 Pro is listed from 8 V [WEB-R3] | rpm over UART | Quiet | 67 × 39 × 18.7 mm with heatsink, 130 g [WEB-R3] | Rejected: will not run on 12 V (Mini), far too big, needs a vendor tool; one buyer reports UART trouble [WEB-R3, anecdotal] |
| SimpleFOC Mini or similar | Needs your own code and a position sensor [P01] | 8 V class (recalled) | From the sensor | Quiet | Small, solder pads | Rejected: code and sensor work, no robust sensorless mode |
| TI DRV10987EVM | Evaluation board of the DRV10987 [P01] | 6.2 V | FG | Quiet | Large board | Bench reference only, about $115 [P01] |

### 3.2 (b) A driver chip on our board (fitted by JLC)

| Chip | Drive | Supply | Current | Configuration and memory | Speed signal and command | Motor range | Temperature | LCSC |
|---|---|---|---|---|---|---|---|---|
| **TI MCF8316A** (MCF8316A1VRGFR) | **Sensorless FOC, "code-free"** (the algorithm is in the chip) [WEB-R3] | **4.5 to 35 V** (40 V absolute) [WEB-R3] | **8 A peak**; integrated switches, 95 mΩ high side plus low side [WEB-R3] | Registers over I²C, with **EEPROM** [WEB-R3]. **Motor Parameter Extraction (MPET)** measures winding resistance, inductance, back-EMF constant, load inertia and friction [WEB-R3]. Configurable with no vendor tool; TI's GUI is optional | Speed input by PWM, analog, frequency or I²C (listed for the MCF8316D-Q1 [WEB-R3]; the same set for the A, recalled). Speed pulse output FG (recalled) | **PWM up to 75 kHz "for low inductance motor support"**, continuous space-vector modulation advised for low-inductance motors [WEB-R3]. **Electrical speed limit 1.5 kHz** (TI on E2E) [WEB-R3] | -40 to 125 C ambient (recalled for the A; DigiKey lists -40 to 125 C for the MCF8316D [WEB-R3]) | **C3681167**: JLCPCB about 1,021 in stock at about $3.03 (1+); LCSC about 406 at about $3.05 (1+), $2.15 (1,000+) [WEB-R3]. 40-VQFN 7 × 5 mm [WEB-R3] |
| TI MCF8316D (successor) | As the A plus **flux weakening and lead-angle adjustment** [WEB-R3] | 12-24 V class, 8 A peak [WEB-R3] | 8 A peak | As the A; integrated buck regulator and LDO [WEB-R3] | As the A | As the A | -40 to 125 C (DigiKey) [WEB-R3] | Not seen (DigiKey MCF8316DVRGFR) |
| TI MCT8316A | Sensorless **trapezoidal** (six-step) (recalled) | 4.5-35 V (recalled) | 8 A peak (recalled) | I²C, EEPROM (recalled) | FG (recalled) | - | - | Not checked |
| **TI DRV10987** | Sensorless **sinusoidal 180°**, initial position detection (no back-spin at start) [WEB-R3] | **6.2 to 28 V**; drive stops above 28 V [WEB-R3] | **2 A continuous**, 3 A peak (3.5 A on TI's ordering page) [WEB-R3] | I²C registers with EEPROM (TI has an EEPROM programming reference design for the family) [WEB-R3]. The motor's resistance and back-EMF constant are entered in registers [WEB-R3]; no automatic identification (recalled) | **FG pin 12**, SPEED pin 13, DIR pin 14 [WEB-R3]; analog, PWM and I²C speed modes [WEB-R3] | Ranges of resistance, constant and electrical speed UNCONFIRMED | UNCONFIRMED | **C701770** (DRV10987SPWPR, 24-HTSSOP) [WEB-R3] |
| TI DRV10983 | Sensorless sinusoidal (recalled) | 8-28 V (recalled) | 2 A class (recalled) | I²C, EEPROM (recalled) | FG (recalled) | UNCONFIRMED | UNCONFIRMED | Not checked |
| **Allegro A89331** | Sensorless **sinusoidal**, made for server fans; closed-loop speed built in [WEB-R3] | **8 to 15 V** [WEB-R3] | **3 A** [WEB-R3]; total switch resistance 210 mΩ typical at 25 C, 300 mΩ at 125 C [WEB-R3] | **EEPROM** speed curve, **I²C** [WEB-R3] | **FG or RD** output, brake [WEB-R3] | UNCONFIRMED | **-40 to +105 C** operating [WEB-R3] | Not checked (DigiKey A89331GETSR, QFN-28 5 × 5; also TSSOP-20) [WEB-R3] |
| **Toshiba TC78B011FTG** | Sensorless **sine-wave** pre-driver: it **needs six external N-MOSFETs** [WEB-R3] | **5.5 to 27 V** (Toshiba's sheet; its reference design RD239 uses 11 to 27 V) [WEB-R3] | Set by the external MOSFETs | Speed profile in **NVM**, set over **I²C** [WEB-R3] | Closed-loop speed control with no microcontroller [WEB-R3] | Any, with suitable MOSFETs | UNCONFIRMED | Not checked |

### 3.3 Which driver suits which motor, and why

- **MCF8316A with the Scorpion SII-2205 or SII-2208 (recommended), and with any FPV 22xx.**
  - These motors have low resistance (0.05 to 0.21 Ω) and low inductance (recalled: tens of µH or less).
  - The MCF8316A is built for that: it measures the motor itself (MPET), runs PWM up to 75 kHz to keep the current ripple down, and closes the speed loop inside the chip.
  - Its 1.5 kHz electrical limit gives 12,850 rpm on a 14-pole motor: Q1 and Q7 are met with 7 % to spare.
  - Its 8 A peak is four times what P1 draws.
  - Its supply range takes the 12 V rail with ample margin over boost overshoot.
- **DRV10987: the fallback chip, for the same motors only after a bench check.**
  - It is quiet (sinusoidal) and simple, but it must be told the motor's resistance and back-EMF constant, and its supported ranges and top electrical speed were not confirmed here.
  - Its 2 A continuous is enough at the 8 W cap (about 1.5 A, section 2.6). It is not enough if the cap is raised for gas.
  - It is also a fallback if JLC has no MCF8316A on the day: LCSC C701770.
- **A89331: induction only.** Its 105 C operating limit and 15 V maximum leave no margin in the gas case or over a boost overshoot.
- **TC78B011FTG: a fallback if no TI part is in stock.** Six MOSFETs and their gate parts make it a bigger, more complex board.
- **MCT8316A, AM32, BLHeli_S or Bluejay:** six-step drive whines, so none suits the product fan. A bought AM32 ESC may be used for a first bench spin.

### 3.4 The MCF8316A on the power board: what the board and firmware jobs need

This replaces the separate driver board M-FW04 and the 7-way cable BP-37 (section 6, issue 1).

**Power and safety:**
- VM comes from **+12V_FAN**, after the fire thermostat and after the INA219 shunt [arch 5.1]. The fire cut-out, the 8 W cap and the stall logic then cover Module W as they cover Module B.
- With FAN_EN low the boost is off, so the chip is unpowered: hazard 8 of [arch 5.10] holds unchanged.

**Decoupling:**
- ceramic capacitors at the VM pins plus bulk capacitance near the chip; the values come from its datasheet (UNCONFIRMED here);
- the boost output already has 3 × 22 µF [arch 5.4].

**Its own regulator:**
- The chip contains a buck regulator and an LDO [WEB-R3, for the D; recalled for the A].
- Its external parts (inductor or resistor mode) come from the datasheet (UNCONFIRMED).

**Motor terminal:**
- A **3-way plug-in screw terminal E2-J7 "U V W"** at the board edge, next to the 4-way blower terminal E2-J2. It takes 18-22 AWG stranded wire with ferrules (est. for the motor's leads; the gauge is UNCONFIRMED).
- The phase order does not matter: a reversed rotation is fixed by the direction setting in the firmware, or by swapping two wires.

**Speed command and speed signal:**
- **I²C** on the cable-side I²C bus that the 12-way cable already carries (pins 10 and 11) [arch 5.3].
- The address must not clash with the LED driver (0x58), the INA219 (0x40) or the LM75 (0x48) [arch 5.6]. The MCF8316A's default address is believed to be 0x01 (recalled, UNCONFIRMED).
- Hold the chip's SPEED pin low with a pull-down so that it cannot start the motor by itself. Fit a 0 Ω option to FAN_PWM as the alternative speed command.
- **FG output wired-OR onto FAN_TACH** with the blower's tach. Both are open-drain into the existing 10 kΩ pull-up, and only one fan module is ever connected (est.; the FG output type is to be confirmed in the datasheet).

**Heat:**
- About 0.3 W at Low and 0.8 W at the 8 W cap (est., 2.6), or 1.2 W if the cap is lifted for gas.
- The chip sits over the plate on the gap pad like the boost converter, with its exposed pad stitched by thermal vias. At about 30 to 40 K/W (est.) that is +10 to +35 K over the board.
- The board's LM75 derating (105 C) and stop (115 C) [arch 5.10] protect it. The chip's 125 C ambient rating (recalled) must be confirmed.

**Firmware sequence** (profile `FAN_W_FOC` [arch 5.11]):
1. FAN_EN high; wait about 20 ms for the 12 V rail.
2. Read the chip's fault and EEPROM status over I²C.
3. Write the register table carried in the firmware: motor values, PWM 40 to 75 kHz, current limits, start-up profile, maximum speed, FG setting. Read it back.
4. Command the speed over I²C.
5. Close the outer loop on FG against the rpm targets, as for Module B.

Maximum speed register:
- TI's rule is register = electrical Hz × 6 [WEB-R3].
- 1.3 × the design speed on induction is 8,737 rpm, which is 1,019 Hz, so the register value is 6,116.
- The chip's 1,500 Hz limit gives a register value of 9,000 at most.

**Bench set-up, once per motor:**
- A firmware command starts MPET with the motor free on the bench and prints the resistance, inductance and back-EMF constant [WEB-R3 for MPET].
- These go into the register table. Burning them into the chip's EEPROM as well lets the chip boot configured.
- TI's tuning guide (SLLU335A) describes the steps [WEB-R3]. TI's GUI may be used once but is not required.

**Parts:** one chip at about $3 [WEB-R3], about 10 to 15 passives and the 3-way terminal. It is an "extended" JLC part, so a feeder fee applies (about $3 per order, recalled).

### 3.5 Supply: the 12 V boost, not the cell

| | 12 V boost (as P1 has) | Straight from one lithium cell (3.0-4.2 V) |
|---|---|---|
| Drivers that work | MCF8316A (from 4.5 V), DRV10987 (6.2 V), A89331 (8 V), TC78B011 (5.5 V) [WEB-R3] | None of these. It would need a 5 V-class fan driver chip and a motor wound for about 3,500 KV |
| Current at 8 W | About 0.7 A at 12 V | About 2.5 to 3 A, through the cable and terminals |
| Top speed | The same from a full to an empty cell | Falls about 30 % as the cell runs down |
| Losses | The boost loses about 11 % [arch 5.5] | No boost, but about three times the copper loss in motor and wiring |
| Module B | Needs 12 V anyway | - |

**Keep the boost.** Single-cell drive is a production cost-down idea [K08, option D] for a custom-wound motor, not for P1.

### 3.6 Does a motor with a built-in driver make the driver board unnecessary?

**In principle yes:** such a motor needs only 12 V, a PWM line and a tach line, like the Module B blower. **For P1, no:** none found survives the gas or reaches the speed (2.5). With the MCF8316A on the power board there is no separate driver board in any case: the driver is one chip and a terminal on a board that already exists.

---

## 4. The recommendation, the second choice, and what to check before ordering

### 4.1 Recommended combination

**Scorpion SII-2205-1490KV (V2) motor + TI MCF8316A1VRGFR (LCSC C3681167) on the power board M-E02, 12 V from the existing boost, speed commanded over I²C, FG to FAN_TACH.**

| Requirement (1.3) | Met? | Basis |
|---|---|---|
| Q1: 12,000 rpm at 12 V | Yes: needs about 8 V of the 12 V (est.); the chip's limit is 12,850 rpm | 2.2, 3.2 |
| Q2: 15 mN·m continuous | Yes: about 2.3 A, about a quarter of the motor's 10 A rating; about 1.1 W of copper loss (est.) | [WEB-R3], 2.6 |
| Q4: heat | Yes on the maker's claim (200 C magnets, 180 C wire); bearings with a shortened life | 2.7 |
| Q5: quiet | Sensorless FOC, PWM 40 to 75 kHz, 12N14P stator | 3.2 |
| Q6: speed signal | FG pulse output and a speed register | 3.4 |
| Q7: electrical frequency | 1,400 Hz at 12,000 rpm, against a 1,500 Hz limit | 3.2 |
| Q8: size | Ø27.9 bell in a Ø32.9 hub cup; drum +14.5 mm (shaft shortened) or +20.8 mm (as delivered) | 5.3 |
| Q9: hub | Machined clamp adapter on the 2.98 mm shaft | 5.2 |
| Q10: wiring | Three leads into a plug-in screw terminal; no solder | 5.1 |

### 4.2 Second choice

**Scorpion SII-2208-1280KV (V2) with the same chip and the same board.** The hub adapter is the same (3 mm shaft, UNCONFIRMED for this model). The wheel's hub cup is about 3 mm deeper. Expect about 0.3 W more at Medium (2.6).

If no Scorpion can be had in time: **an FPV 2207 of about 1,700-1,750 KV** (EMAX ECO II 2207 1700KV if EMAX confirms SH magnets in writing; otherwise iFlight XING2 2207 1750KV) **with the same chip**, on induction and for bench work, or on gas only if the gas study shows the fan's gas below about 105 C. Its hub adapter has a 5 mm bore and is clamped by the motor's prop nut (5.2).

**Driver fallback:** DRV10987 (LCSC C701770) in the same place on the power board, if the MCF8316A is out of stock at JLC on the day. Check the motor's values against its register ranges first (3.3).

### 4.3 What to buy for Module W

| Item | Qty | Price (each) | Note |
|---|---|---|---|
| Scorpion SII-2205-1490KV (V2) | 3 (one to measure and keep as the CAD master, one to run, one spare) | $20.00 sale [WEB-R3] | Order first. If out of stock: SII-2205-1585KV (V2) |
| FPV 2207 about 1,700 KV (optional bench spare) | 2 | about $15-25 (recalled) | Only if a quick induction bench spin is wanted before the Scorpions arrive |
| Magnetic propeller balancer with a 3 mm shaft (any brand) | 1 | about $15-25 (recalled) | For section 5.5 |
| Wire ferrules for 18-22 AWG, with a small crimp tool | 1 kit | about $15-20 (recalled) | For the motor leads into E2-J7 (bare stripped wire also works in a rising-cage terminal) |
| MCF8316A and its parts | on each power board | about $3 [WEB-R3] + about $1 of small parts (est.) | Fitted by JLC |
| Hub adapters M-FW03 (two bore sizes if the FPV spare is bought) and the shaft-cutting guide M-X06 | 4 + 1 | about $30-60 for the lot at JLCCNC (est.) | Section 5 |

### 4.4 What the founder must confirm on the sellers' pages before ordering

**Scorpion SII-2205-1490KV (V2)**: scorpionsystem.com/catalog/aeroplane/motors_1/s-22_v2/SII-2205-1490KV
1. Stock, price and currency. Shipping to the US and its time.
2. Open the **"Full Dimension" drawing** linked on the product page [WEB-R3] and write down:
   - bell diameter and body length;
   - **front shaft length beyond the bell**;
   - rear shaft or collar protrusion behind the mounting face, and the collar's diameter;
   - **mounting hole pattern, thread size and usable thread depth**;
   - where the leads leave the motor, and their length and gauge;
   - the connector on the leads.
3. Open the **data chart**: the 1490's own Rm, no-load current, maximum current and weight (only the 1585's are known: 0.182 Ω, 0.47 A, 10 A, 35.4 g [WEB-R3]).
4. **Email Scorpion and keep the answer:**
   - the magnet grade and its maximum temperature for this motor;
   - the bearing sizes and their grease temperature;
   - whether a shorter front shaft (about 6 mm beyond the bell) can be fitted at the factory.
5. When the motors arrive: measure each with calipers and send photos (gate W1, 5.6). The aluminium plate M-T02, the hub adapter M-FW03, the wheel M-FW02 and the lower drum M-FW01 are released to JLC only after this.

**MCF8316A1VRGFR** (jlcpcb.com/partdetail/TexasInstruments-MCF8316A1VRGFR/C3681167)
6. Stock on the day of the board order (it was about 1,021 [WEB-R3]).
7. In its datasheet (SLLSFI0C or later):
   - the ambient temperature range;
   - the maximum electrical speed (1.5 kHz per TI on E2E [WEB-R3]);
   - the I²C address and packet format;
   - the FG output type;
   - the buck regulator's parts;
   - the recommended VM capacitance.

   If JLC also stocks the newer MCF8316D, ask the board job to compare the pin-out.

**If the FPV fallback is bought** (EMAX ECO II 2207 1700KV or iFlight XING2 2207 1750KV):
8. The magnet grade for that KV, in writing.
9. The shaft's thread direction. Choose the one whose nut tightens against the wheel's drag; the CAD gives the wheel's direction of rotation.
10. The mounting pattern (16 × 16 M3 is listed for the EMAX [WEB-R3]) and its thread depth.
11. Bell diameter, body length and shaft length.

---

## 5. Fixing the wheel to the motor, the shaft length, the wheel's hub, and balance

### 5.1 How the motor is mounted: hanging from the aluminium plate

The motor hangs **upside down from the underside of the aluminium plate M-T02**: mounting face up, bell and shaft down. The wheel is fixed at the bell's lower face, and its hub cup rises round the bell to the back plate under the plate. This is how V2 placed its flat motor [V4: hub cup r 16, motor r 14].

It replaces the architecture's "base down on a three-arm spider in the bellmouth" [arch 3.5] for four reasons:
- **No struts in the inlet.** Three spider arms just upstream of 11 blades make a rotor-stator tone (K04's interaction rule).
- **The motor's three leads go straight up** through a hole in the plate to the power board above. No wires cross the inflow.
- **The motor's base sits on the aluminium plate**, which conducts some of its heat away.
- **The lower drum M-FW01 needs no spider**, so it is simpler to print.

The height is the same either way (5.3).

**Screws:**
- 4 × M3 A2 socket or countersunk screws from above, through Ø3.4 holes in the plate, into the motor's tapped holes, with spring washers.
- **Screw length = plate thickness + the motor's usable thread depth − 0.5 mm.** For example, a 3.0 mm plate and 3.5 mm of thread take M3 × 6.
- **A screw that is too long reaches the windings and ruins the motor** (a classic hobby-motor failure). The assembly guide names the exact screw once the thread depth is measured (gate W1).
- Optional: a medium threadlocker rated 150 C or more (recalled class).

**Other plate features for Module W:**
- **Centre relief:** a through hole of the rear collar's diameter + 2 mm, so the rotating rear collar of the shaft clears the plate. If the collar stands out further than the plate is thick, the power board needs a matching keep-out hole (Ø12, no copper; est.).
- **Lead hole:** Ø6 to Ø8 at the motor's lead exit, with a silicone grommet cut from BP-08 so the exhaust does not leak into the neck.
- **Thermal paste** (BP-26) between the motor's mounting face and the plate (optional).

**Order of release:** these holes depend on the motor as delivered, so the plate drawing waits for gate W1 (5.6). If the plate must go to JLC before the motors arrive, add a separate 1.5 mm laser-cut 5052 motor disc with the motor's holes, screwed under the plate. It costs 1.5 mm of height.

### 5.2 The hub adapter M-FW03 (JLCCNC, 6061-T6)

**Variant W3a, for the Scorpion's 2.98 mm shaft:**

| Feature | Size | Why |
|---|---|---|
| Bore | Ø3.00 +0.012 / 0 (H7, reamed), through | 0.02-0.03 mm on the 2.98 shaft [WEB-R3] |
| Clamp | Split collar, Ø10 outside, 6.0 long, a 0.5 mm slit from the bore out through one side, one M2 × 6 A2 clamp screw across it (tapped on one side) | A split clamp centres the hub. Set screws push it off centre by the bore clearance: 0.02-0.03 mm × about 18 g is 0.4-0.6 g·mm, more than the balance target (est.) |
| Flange | Ø20 × 2.0; its top face seats on the bell's face | The axial datum: push it home, then clamp. The adapter touches only rotating parts |
| Spigot | Ø10.00 0 / −0.015 (h7) × 3.0 below the flange | Centres the wheel |
| Wheel screws | 3 × M2 tapped holes, 4 deep, on a Ø14 circle at 120°; hole 0 marked with a dot | Fix and drive the wheel |
| Run-out callout | Spigot to bore 0.02 mm | Balance |
| Mass | about 2.5 g (est.) | |

**Variant W3b, for an FPV motor's 5 mm shaft with M5 thread:**
- bore Ø5.00 H7 over the plain part of the shaft, no slit;
- clamped between the bell top and the motor's prop nut (an all-metal M5 lock nut, or the motor's own nut with a threadlocker rated 150 C; the nut's thread direction chosen to tighten against the wheel's drag);
- the same flange, spigot and M2 pattern, so the wheel interface is the same.

### 5.3 The shaft length and the drum height (estimates, `R3_motor_sizing.py`)

**Reference:** in V4 the plate's underside (z 25.5) is 15.5 mm above the top of the guard (z 10.0). The guard is 0.5 mm thick, and the carbon plug's top is 3.25 mm below it in P1 [arch 3.5].

**Rules used:**
- the lowest rotating solid part must clear the top of the guard by 2.0 mm;
- a shaft end that passes through a hole in the guard must stop 1.0 mm above the carbon.

| Motor and shaft | Lowest point below the plate | Drum growth against V2/V4 |
|---|---|---|
| Scorpion SII-2205, shaft as delivered (front shaft about 16 mm, UNCONFIRMED), guard left whole | shaft tip at 39 mm | +25.5 mm |
| **Scorpion SII-2205, shaft as delivered, passing through a Ø6 hole in the guard** | shaft tip at 39 mm | **+20.8 mm** |
| **Scorpion SII-2205, shaft shortened once to end 1 mm below the wheel's nose** | wheel nose at 28 mm | **+14.5 mm** (+15.5 with no hole in the guard) |
| FPV 2207, M5 prop shaft (recalled body 19.5 mm, shaft 12.5 mm), through a Ø10 hole in the guard | nut at 27 mm, shaft tip at 32 mm | +13.8 mm (+18.5 with no hole) |
| FPV 2205 (recalled body 17 mm, shaft 11.5 mm), through a hole in the guard | | +11.0 mm |
| Module B for comparison (ruling 8) | | +17 to +18 mm |

The architecture's own estimate was +11 mm with a short shaft and +19 mm with a prop shaft [arch 3.5]. The table agrees with it.

**Three ways to handle the Scorpion's long front shaft** (it is press-fitted and cannot be slid without a press [WEB-R3]):

- **B. Shorten it once (recommended, if the lead accepts the cut).**
  - The JLC order carries a **shaft-cutting guide M-X06**: an aluminium sleeve with a Ø3.05 bore and a length equal to the shaft to be kept. It slides over the shaft until it touches the bell's face.
  - The shaft is cut flush with the sleeve's end using a reinforced cut-off disc in a rotary tool. Tape over the bell's opening and the bearing first. Stop between passes so that the shaft stays cool enough to touch.
  - File the end square, then clean off the steel dust with a magnet and alcohol.
  - About 10 minutes per motor, and a rotary tool is needed (not in the kit; about $40, recalled).
  - Drum +14.5 mm.
  - First ask Scorpion whether it can fit a shorter shaft at the factory (4.4 item 4).
- **A. Leave it whole.** The shaft passes through a Ø6 hole at the guard's centre and stops above the carbon. No cutting, no special tools. The drum grows +20.8 mm, about 3 mm more than Module B.
- **C. Leave it whole and let its end sit in a centre hole in the carbon plug** (an option for the CAD job).
  - A hole saw on an arbor drills a pilot hole through the centre of anything it cores, so the cored plug (BP-23, jig M-X04) may already have a Ø6.4 hole (recalled: common pilot size).
  - The shaft can then end inside it, and the drum grows only +14.5 mm with nothing cut.
  - The price: a through pilot hole lets about 2 to 3 % of the gas bypass the carbon (est.: a 6.4 mm hole at the honeycomb's 14.6 Pa), unless its lower part is plugged.
  - It also ties every future carbon plug to this motor's shaft length.

### 5.4 What the printed wheel M-FW02 must look like at the hub

The blades, shroud and back plate stay as the architecture gives them [arch 3.5: tip Ø80, leading edge Ø54, 11 blades, 25° / 40°, exit width 8.5, 1.2 mm walls]. The hub changes as follows (sizes for the Scorpion SII-2205; the CAD job sets the cup length from the measured motor).

| Feature | Size | Note |
|---|---|---|
| Nose disc | 3.0 mm thick | Carries the wheel on the adapter |
| Centre bore | Ø10.4 with three crush ribs 1.0 wide reaching Ø9.7 | Class P, 0.3 mm interference on the Ø10.0 spigot [arch 2.2] |
| Screw holes | 3 × Ø2.4 on a Ø14 circle, counterbored Ø4.4 × 1.8 on the eye side | M2 × 6 A2 socket screws with DIN 127 spring washers. The spring washers keep the clamp when the nylon creeps at 125 C (est.) |
| Cooling holes | 6 × Ø3.0 on a Ø23 circle, between the screws | Let gas reach the bell (the cup otherwise encloses it) |
| Eye-side face | Domed, R5, blending into the cup | Guides the inflow into the eye |
| Hub cup | Inside Ø29.9 (bell 27.9 + 1.0 per side), wall 1.5, outside Ø32.9 | V2's cup was Ø32 [V4]. The eye's net area becomes 12.7 cm² against 13.19 (+0.1 Pa, est.) |
| Cup length | From the nose to the back plate; the cup's top must stay at least 1.0 mm from the motor's static mounting ring | Set from the measured motor |
| Back plate | 1.2 thick; its top face at least 1.0 mm below the plate | V4 had 1.2 mm |
| **Balance lip** | A ring on the back plate's top face, r 33.0 to 34.0 (1.0 thick) × 2.0 high, with tick marks every 30° and an index mark at screw hole 0 | Trim pieces stick to its **inner** face; the spin presses them outward onto the lip |
| Direction arrow | Embossed on the back plate | The CAD job sets the direction for the backward-curved blades; the firmware sets the motor's direction to match |
| Print | MJF PA12 black, back plate down, every copy in the same orientation | R5 may change the material for gas (section 6, issue 4) |

**Rotor mass:** wheel about 16 g (14 g [arch] plus the cup and lip, est.) plus adapter 2.5 g: **about 18.5 g**.

### 5.5 Balancing

**Why it matters:**
- An unbalance of 1 g·mm, a likely as-printed figure (est.: the centre of mass 0.05 mm off the bore on 18.5 g), makes a rotating force of 1e-6 kg·m × (942 rad/s)² = **0.9 N at 9,000 rpm**. That is a hum at the rotation rate and wear on the small bearings.
- **Target:** 0.2 g·mm or less, about 6 mg at r 33. That is a balance quality of about 10 mm/s at 9,000 rpm, between grades G6.3 and G16 (est.).
- **The architecture's figure of 0.05 g at r 35** (1.75 g·mm) [arch 3.5] **is too coarse.** It would leave about 1.6 N at 9,000 rpm.

**Steps:**
1. Screw the wheel to its adapter: 3 × M2 at about 0.15 N·m (est.), index dot to index mark.
2. Put the adapter's bore on the 3 mm shaft of a magnetic propeller balancer (4.3). Let the wheel turn and settle. The heavy point comes to the bottom; mark it.
3. Stick small squares of polyimide tape (BP-26) on the **inner face of the balance lip, opposite the heavy point**. A 5 × 5 mm square of 0.06 mm tape weighs about 2 mg (est.), worth about 0.07 g·mm at r 33. Add squares until the wheel stays where it is put in any position. The tape's silicone adhesive is rated well above 125 C (recalled), and the spin presses it on.
4. Do not move the wheel on its adapter after this; the index marks keep it.
5. Clamp the adapter on the motor shaft (flange against the bell face), then run the first spin (5.6).
6. If a hum at the rotation rate remains, trim in place: a phone vibration app on the drum top and the four-run method (one run plain, then a trial square at 0°, 120° and 240°; the three readings give the correction). This step is optional.
7. Re-check the balance and the M2 screws after the first hot run.

### 5.6 Assembly of Module W (the guide job turns this into pictures)

0. **Gate W1:** the motors are in hand, measured and photographed; the CAD has the plate holes, the cup length and Δ_W from them; the founder has the lead's decision on the shaft (5.3).
1. (Option B only) Shorten the shaft with guide M-X06.
2. Balance the wheel on its adapter (5.5).
3. Motor to plate: thermal paste, 4 × M3 of the named length with spring washers. Pass the leads through the grommet.
4. Slide the wheel assembly onto the shaft until the flange touches the bell. Tighten the clamp screw (M2 at about 0.2 N·m, est.). Turn the wheel by hand: it must run free, clear the plate, and not rub anywhere.
5. Cut the leads to length (the guide gives it), strip 6 mm, crimp ferrules, and screw them into E2-J7 "U V W" in any order. Plug the terminal in.
6. Fit the plate and motor into the drum top; fit Module W's lower drum. Turn the wheel through the shadow gap with a finger stick: no touch at the bellmouth (1.0 mm or more [arch 2.3]) or the guard.
7. **First spin on the bench**, cartridge fitted, with the rig-only bypass jumper if needed [arch 5.3]:
   - the firmware's MPET command;
   - then 2,000 rpm;
   - check the direction with a tissue strip at the seam (a wrong direction gives about half the flow, recalled); fix it in the firmware's direction setting;
   - then step up to Low, Medium and High, logging rpm, fan power and temperatures.

---

## 6. Issues for the lead

1. **Put the MCF8316A on the power board M-E02 now.** This changes ruling 8, answer 18, and removes M-FW04 and BP-37.
   - Gas moves Module W into the first order (brief 9.1).
   - One chip, about 15 small parts and a 3-way terminal on a board that already exists is simpler to assemble than a third board with its own cable.
   - The motor's leads go straight up through the plate into it.
   - The same power board still drives Module B through E2-J2. The chip is unpowered with Module B fitted, apart from the shared 12 V. FG and TACH share FAN_TACH, open-drain (3.4).
   - The E2-J6 7-way port of [arch 5.3] is no longer needed.
2. **The 8 W fan power cap and gas.** On gas at 125 C, High needs about 10.2 W (clean) and 13.7 W (filter due) at the wire (est., 2.6).
   - At 8 W the fan reaches about 92 % and 84 % of that speed: **about 5.5 and 5.0 L/s of room air instead of 6.0** (est., fan laws).
   - Even on induction with a loaded filter, High needs about 9.3 W (5.7 L/s at the cap).
   - If "remove the heat" on gas needs the full 6 L/s, the cap must rise to about 11-14 W. That is about 4 to 5 A from the cell at 3.3 V: beyond the head board's 5 A fuse and the architecture's series-path budget [arch 5.4, 5.5].
   - The gas study and the battery budget should settle it together. The motor and chip chosen here carry 14 W easily; the DRV10987 fallback would not (2 A).
3. **The shaft cut:** accept option B (drum +14.5 mm, one guided cut per motor) or keep A (drum +20.8 mm, no cut). Option C (shaft end in the carbon's pilot hole, +14.5 mm, about 2 to 3 % carbon bypass) is open to the CAD job (5.3).
4. **The printed wheel at 125 C.**
   - MJF PA12's long-term limit is about 100 to 110 C, and its heat-deflection temperature at 1.82 MPa is about 95 C [R1].
   - On gas the wheel turns in 125 C gas at up to 9,200 rpm: tip speed 39 m/s, rim hoop stress about ρv² = 1.5 MPa (est.), and 2.5 MPa at 12,000 rpm.
   - Creep would grow the tip and loosen the hub.
   - This is R5's and the CAD job's question. It may set a lower speed limit on gas or call for another material (HP's glass-bead PA12 holds about 114 C at 1.82 MPa [R1, recalled there]).
   - The spring washers under the M2 hub screws (5.4) are there for the same reason.
5. **The gas study should report the gas temperature at the wheel's eye** for each speed, and the motor's soak temperature with the fan off. The motor runs about 6 to 28 K above that gas (est., 2.7).
   - With N52H magnets (every common drone motor), above about 105 C of gas is not safe.
   - With the Scorpion's stated 200 C magnets, 125 C is.
6. **The power board's temperature on gas.** The MCF8316A adds about 0.3 to 0.8 W at the cap (est.). Its 125 C ambient rating (recalled) and the LM75 stop at 115 C [arch 5.10] need the gas study's neck-foot temperature.
7. **Medium uses a little more power than the model assumed:** about 3.3 W at the wire instead of 2.95 W, because of the motor's iron loss (est., 2.6). That gives about 2.0 h of continuous Medium instead of 2.2 h with Module W.
8. **The architecture's balance figure** (0.05 g at r 35) is too coarse: use 0.2 g·mm or less (5.5).
9. **Release order:** the motors are bought first (gate W1). The plate M-T02, which both modules share, takes its motor holes and centre relief from the measured motor (5.1). If the plate must be ordered earlier, use the separate motor disc (+1.5 mm).

## 7. Not confirmed (the founder's check list for Module W)

**Motor (Scorpion SII-2205-1490KV V2):**
1. Stock, price, currency and shipping to the US (the maker's site showed $20.00 sale and "in stock" [WEB-R3]).
2. From the maker's dimension drawing:
   - front shaft length beyond the bell (est. about 16 mm);
   - rear shaft and collar protrusion, and the collar's diameter;
   - mounting hole pattern, thread size and usable depth;
   - lead exit, length, gauge and connector.
3. The 1490's own Rm, no-load current and weight. The 1585 sibling's figures are used here: 0.182 Ω, 0.47 A at 10 V, 35.4 g, 27.9 × 23.0 mm, shaft 2.98 × 42 mm.
4. The magnet grade and maximum temperature for this motor (the maker's general claim is 200 C; wire 180 C).
5. Bearing sizes and grease temperature.
6. Whether a shorter shaft can be fitted at the factory.

**Second choice (Scorpion SII-2208-1280KV V2):**

7. All dimensions, mass, leads, price (only the stator, KV, Rm and no-load current were seen).

**FPV fallback:**

8. The magnet grade in writing (EMAX listings disagree: N52SH and N52).
9. Thread direction, mounting pattern and thread depth.
10. Bell, body and shaft dimensions (recalled here as about 27.9, 19.5 and 12.5 mm).
11. The no-load current (recalled about 1.2-1.6 A at 10 V).

**Driver (MCF8316A1VRGFR):**

12. JLC stock on the day (about 1,021 seen).
13. The ambient temperature range (-40 to 125 C recalled).
14. The I²C address (0x01 recalled) and packet format.
15. The FG output type and its divider options.
16. The buck regulator's external parts.
17. The recommended VM capacitance.
18. The 1.5 kHz electrical limit in the current datasheet.
19. Whether the MCF8316D is pin-compatible.

**Fallback driver (DRV10987):**

20. Supported ranges of motor resistance and back-EMF constant, and the top electrical speed.

**Others:**

21. A89331: LCSC availability. TC78B011FTG: availability and the external MOSFET choice.
22. Gas temperatures at the eye and the motor's soak (gas study).
23. All speeds, powers, torques, losses, temperature rises and drum growths in this report: they are estimates from the 1-D model, the printed wheel taken at 0.85 of its target, a fan efficiency of 0.35 (0.28 sizing), and the makers' no-load figures scaled with speed^1.5.
24. Masses and prices of the made parts M-FW02, M-FW03 and M-X06; the price of a magnetic balancer and of a ferrule kit (recalled).
25. The hole saw's pilot hole in the carbon plug (option C).

## 8. Sources (search results used in this round; 25 searches)

- TI MCF8316A product page and datasheet SLLSFI0C: https://www.ti.com/product/MCF8316A ; https://www.ti.com/document-viewer/MCF8316A/datasheet ; tuning guide SLLU335A: https://ti.com/document-viewer/lit/html/SLLU335A/GUID-5AE90F94-3E9F-4A24-8BA1-164D7B0AD450 ; application note SLLA575 (DRV10987, MCF8316A, MCT8316A): https://www.ti.com/document-viewer/lit/html/SLLA575/GUID-71CD75D3-0114-4115-BB2C-C87F2C9A4C2C
- TI E2E, MCF8316A maximum speed: https://e2e.ti.com/support/motor-drivers-group/motor-drivers/f/motor-drivers-forum/1288695/mcf8316a-maximum-rpm-and-electrical-speed-limit ; https://e2e.ti.com/support/motor-drivers-group/motor-drivers/f/motor-drivers-forum/1179539/mcf8316a-datasheet-is-unclear-about-max_speed
- TI MCF8316D and -Q1: https://www.ti.com/product/MCF8316D ; https://www.ti.com/product/MCF8316D-Q1 ; DigiKey MCF8316DVRGFR: https://azcus.digikey.com/en/products/detail/texas-instruments/MCF8316DVRGFR/25881389
- LCSC / JLCPCB MCF8316A1VRGFR (C3681167): https://www.lcsc.com/product-image/C3681167.html ; https://jlcpcb.com/partdetail/TexasInstruments-MCF8316A1VRGFR/C3681167
- TI DRV10987: https://ti.com/product/drv10987 ; https://www.ti.com/document-viewer/DRV10987/datasheet ; LCSC C701770: https://www.lcsc.com/product-detail/C701770.html
- Allegro A89331: https://allegromicro.com/products/motor-drivers/bldc-drivers/a89331 ; https://www.allegromicro.com/-/media/files/datasheets/a89331-datasheet.pdf ; DigiKey A89331GETSR: https://www.digikey.co.uk/en/products/detail/allegro-microsystems/A89331GETSR/22463667
- Toshiba TC78B011FTG: https://toshiba.semicon-storage.com/us/semiconductor/product/motor-driver-ics/brushless-dc-motor-driver-ics/detail.TC78B011FTG.html ; FAB sheet: https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v2/emea/en_gb/semiconductor/knowledge/fab-sheets/Toshiba_FAB_TC78B011FTG_009FTG_Web.pdf ; RD239: https://toshiba.semicon-storage.com/ap-en/semiconductor/design-development/referencedesign/detail.RD239.html
- AM32: https://github.com/am32-firmware/AM32 ; https://github.com/mealied/AM32 ; ArduPilot ESC telemetry: https://ardupilot.org/copter/docs/common-esc-telemetry.html ; PX4 DShot: https://docs.px4.io/v1.18/en/peripherals/dshot
- Flipsky Mini FSESC6.7 Pro: https://flipsky.net/products/mini-fsesc6-7-pro-70a ; https://www.flipsky.net/collections/v6-series
- Scorpion: https://www.scorpionsystem.com/catalog/aeroplane/motors_1/s-22_v2/SII-2205-1490KV ; https://www.scorpionsystem.com/catalog/aeroplane/motors_1/s-22_v2/SII-2205-1585KV ; https://www.gravesrc.com/scorpion-2205-1585-v2-brushless-outrunner-motor.html ; https://www.scorpionsystem.com/catalog/aeroplane/motors_1/s-22_v2/SII-2208-1280KV/ ; https://hobbyking.com/en_us/scorpion-sii-2212-1850kv-brushless-outrunner-motor.html ; https://hobbyking.com/en_us/scorpion-m-2205-2350kv-brushless-outrunner-motor-cw-ccw.html ; https://www.digitec.ch/en/s1/product/scorpion-electric-motor-sii-2205-1490kv-3mm-shaft-rc-motors-10082652 ; shaft kits and shaft change: https://scorpionsystem.com/catalog/aeroplane/accessories_3/sii_motorshafts/S_2212_Shaft ; https://www.scorpionsystem.com/support/building_technic/change_shaft/
- FPV motors: https://racer.lt/item/iflight-ion-drive-id2207-2207-2500kv-1660kv-3-4s-brushless-motor-for-rc-drone-fpv-racing-13689.html ; https://www.getfpv.com/brotherhobby-speed-shield-2207-5-1750kv-motor.html ; https://www.progressiverc.com/products/iflight-xing-e-2207-1700kv-brushless-motor ; https://www.readymaderc.com/products/details/86751-iflight-xing2-2207-fpv-motor-unibell-1750kv ; https://shop.iflight.com/XING2-2207-4S-6S-FPV-Motor-Unibell-Black-for-Nazgul-Evoque-F5-pro1610 ; https://www.readymaderc.com/products/details/EMAX-ECO-II-2207-Brushless-Motor-1700KV ; https://www.amainhobbies.com/emax-eco-ii-brushless-2207-motor-2400kv-emx-eco222072400/p1340327 ; https://www.fpvfaster.com.au/collections/all/products/axisflying-af227-fpv-motor-4-6s-racing-1960kv-2710kv ; https://rcdrone.top/products/src-mad-664-bsc-2207-5-fpv-drone-motor ; https://rcdrone.top/products/src-mad-915-konker-2207-5-fpv-motor-1960kv ; https://www.getfpv.com/discontinued/xnova-lightning-2207-1650kv-motor.html
- KDE Direct: https://cdn.shopify.com/s/files/1/0496/8205/files/KDE_Direct_2304XF-2350Kv_-_PRS.pdf ; https://cdn.shopify.com/s/files/1/0496/8205/files/KDE_Direct_2306XF-2550Kv_-_PRS.pdf ; https://www.getfpv.com/kde-1806xf-2350-brushless-motor.html
- Other outrunners: https://www.readymaderc.com/products/details/sunny-sky-x2212-v3-brushless-motor-1400kv ; https://hobbyking.com/d2822-17-brushless-outrunner-1100kv.html ; https://hobbyking.com/en_us/turnigy2836-brushless-outrunner-1000kv.html ; https://uk.robotshop.com/products/fingertech-f2822-1100kv-brushless-outrunner-4mm-shaft
- MinebeaMitsumi (NMB): https://nmbtc.com/wp-content/uploads/2020/12/bkl5_datasheet_high_speed.pdf ; https://www.mouser.com/catalog/specsheets/NMB_BLIM5_rev1_1.pdf ; https://nmbtc.com/wp-content/uploads/2020/12/bcl3-datasheet.pdf ; https://product.minebeamitsumi.com/en/product/category/rotary/brushless/powerbrushless/parts/DNQ12MNdMgforhomeappliancesNoPlateNoCover.pdf
- Faulhaber 2214S012BXT R: https://uk.rs-online.com/web/p/servo-motors/1846933 ; https://docs.rs-online.com/a2a2/0900766b816d30d9.pdf ; https://www.im-tek.com/docs/faulhaber-2214s012bxtr-brushless-dc-flat-motor-133160.pdf
- Earlier reports: `research/P01_fans_web.md` (Nidec 24H, DFRobot gimbal motors, DRV10987EVM, ebm-papst units, 2212 + ESC whine), `research/K04_fans_acoustics.md`, `research/P03_power_electronics_web.md`, `research/K08_battery_electronics.md`, `proto/research/R1_jlc_processes.md`, `proto/research/R2_bought_parts.md`, `proto/docs/P1_architecture.md`.
