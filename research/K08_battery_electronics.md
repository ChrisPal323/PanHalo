# K08 — Battery, charging and fan-drive electronics for PanHalo V2

Prototype wiring and production architecture for a 2–8 W battery fan that lives on a hot pan lid.

Written 23 November 2026. **No web access was available for this report.** Everything below comes from engineering knowledge and from calculations done for this report. Nothing was looked up, so catalog facts are recalled, not verified. The cross-checks in Sections 2.1, 7.2, 8.10 and 11.1 quote the parallel topic reports (K03 airflow, K04 fans, K09 thermal, K11 regulatory, K12 cost), which were written under the same conditions.

## 0. How to read the confidence tags

| Tag | Meaning |
|---|---|
| **[HIGH]** | Standard, well-established value (physics, a published standard, a ubiquitous part). I am sure of it. |
| **[MED]** | Recalled from datasheets or catalogs. Plausible, but confirm before committing money or a PCB to it. |
| **[LOW]** | Uncertain memory or a rough engineering estimate. Must be verified or measured. |
| **[CALC]** | Calculated in this report from the stated inputs. The arithmetic is checked; the result is only as good as the inputs, whose own tags are given. |

Prices are US dollars. "Qty 1" means one-off retail in the US; "1k" means 1,000-unit pricing. All prices are [MED] at best and most are [LOW]; treat them as ranges for budgeting.

Section 13, VERIFY-NEXT, lists the exact items to confirm when web access returns.

**Contents:** 1 Executive summary · 2 Requirements and load · 3 Thermal environment of the cell · 4 Cell trade study · 5 Topologies and building blocks · 6 Production design (schematic, net list, PCB, firmware) · 7 BOM cost at 1k · 8 Hand-built prototype · 9 Runtime and cooks per charge · 10 Regulatory and shipping · 11 Challenges to the provisional architecture · 12 Recommendations · 13 VERIFY-NEXT · Appendix A bench firmware · Appendix B calculation inputs

**Abbreviations:** NTC, a thermistor whose resistance falls as it warms. PCM, the protection circuit module on a cell or pack. CID, the current-interrupt device inside a cylindrical cell. MCU, microcontroller. PD, USB Power Delivery. 1S, one cell in series. "Power-bank SoC", a single chip that combines charger and 5 V boost. "Tach" or FG, the fan's speed-pulse output. State of charge is always written out.

---

## 1. Executive summary

**The provisional electrical architecture (one Li-ion cell in the knob, USB-C, boost, small MCU, NTC-based control) is sound. Five things in it need to change or be pinned down.**

| # | Decision | Recommendation | Why |
|---|---|---|---|
| 1 | Cell | One 18650 Li-ion (NMC/NCA), 3.0–3.5 Ah, bought as a connectorised 1S pack with a protection board and a 10 kΩ NTC, built on a tier-1 cell. Charge to 4.10 V at 0.8–1.0 A. | 8.9–10.4 Wh usable gives 2.3–2.7 h at 3.5 W, about 6–7 standard cooks per charge, or 5–6 visible to the user if a 15% protective reserve is held back [CALC]. Steel can, CID and vent make it the most abuse-tolerant Li-ion format at about $0.25/Wh [MED]. |
| 2 | Fan rail | **5 V**, from a synchronous boost with true load disconnect. Fan is a 5 V 4-wire type (PWM in, tach out). A 12 V fan is acceptable only on the hand-built prototype. | At 3.5 W the 5 V synchronous boost loses about 0.26 W; a 12 V asynchronous boost loses about 0.67 W. At 8 W the gap is 0.6–0.9 W against 1.5–2.3 W [CALC]. That heat is released inside a sealed knob next to the cell. |
| 3 | Charging | USB-C at 5 V only (two 5.1 kΩ resistors, no Power Delivery). Linear power-path charger with its own NTC input (TI BQ2407x family). | A 12 Wh cell needs about 5 W of charge power. PD adds cost and no benefit. A hardware NTC window keeps charging safe even if the firmware hangs. |
| 4 | Controller | Microchip ATtiny3217 for the pilot and first production. Move to a $0.15–0.25 32-pin Cortex-M0+/RISC-V part only at volume. | 20 signals plus the programming pin fill its 22 pins. The ATtiny runs straight from the 3.0–5.5 V system rail, sleeps below 1 µA, has real EEPROM for the filter counter, and is Arduino-programmable by the founder. |
| 5 | Protection | Pack protection board with an over-current trip of at least 5–6 A, a fuse at the cell, firmware power derating below 3.5 V, and a 72–77 °C thermal cut-off welded into the pack. | The common DW01A + single FS8205A protection board trips at only 2.5–3.75 A [CALC]. Boost mode at 8 W draws 2.4–3.0 A from the cell [CALC]. |

**Three findings that the rest of the team needs to act on.**

1. **The cell's worst thermal case is not the cook and not the heat soak after it. It is the fan being off while the lid sits on a steaming or gas-heated pan.** A lumped model (Section 3) shows the cell follows the air temperature around the knob within about 5 K, because the knob couples to that air at 4–7 K/W and to the hot module at about 40 K/W [LOW]. With the fan running, the exhaust jet entrains room air past the knob and the predicted cell peak is 37–46 °C. With the fan off and a 55–85 °C plume around the knob, the cell reaches 55–79 °C in 40 minutes [LOW]. The design answer is: the firmware wakes itself on heat and runs the fan, a protected energy reserve keeps that possible when the user thinks the battery is empty, and a hardware cut-off isolates the cell if all else fails. **This must be measured with a dummy cell before a live cell goes on a stove.**
2. **The Ø76 × 20 mm knob in the current silhouette study cannot hold an 18650.** With a PCB above the cell, the knob needs about Ø78 × 26–27 mm [CALC]. A 10.5 mm prismatic cell (2.0 Ah, 7.4 Wh) fits a 19 mm knob but gives about 4.7 standard cooks against 7.9 for a 3.5 Ah 18650, both at a full 4.2 V charge [CALC]. The concept panel has to choose.
3. **The 8 W boost budget is tight on two sides.** Electrically it means 3 A from a nearly empty cell. Aerodynamically, 7.5 L/s at about 290 Pa is 2.2 W of air power, so 8 W electrical needs a fan with at least 27% total efficiency, or a system pressure drop no higher than about 215 Pa at 20% efficiency [CALC]. If the aero team cannot meet that, boost becomes 10–11 W and a single cell stops being comfortable.

**Budget numbers.**

| Item | Value | Conf. |
|---|---|---|
| Electronics BOM at 1k, excluding cell and fan ("quality" architecture A) | about $7.2 (range $4.9–10.6) | [LOW]–[MED] |
| Same topology with cost-optimised parts (A-lite) | about $5.5 | [LOW] |
| Power-bank-SoC cost-down (architecture B, 5k+ units) | about $3.2 (range $1.9–5.1) | [LOW] |
| 1S 18650 pack with PCM, NTC, leads | $2.9 (Chinese tier-1 cell) to $4.2 (Korean/Japanese cell) | [LOW] |
| Hand-built prototype electronics kit | about $60 minimal, about $270 fully instrumented | [MED] |
| Sleep current target | ≤ 15 µA (budget about 12 µA), giving about 5 years of shelf life from 30% state of charge | [CALC] |
| | [corrected by auditor] The 5-year figure assumes 2% per year self-discharge, which is optimistic; at a more typical 0.5–1% per month it is about 2–3 years from 30% (to empty). Also, the Section 6 schematic as drawn draws far more than 15 µA in sleep (current-sense amplifier on the always-on rail, 100 kΩ gate pull-down on Q4); see Section 5.11 and the audit notes. | [CALC on LOW input] |
| PCB | one round 2-layer board, about Ø60–62 mm | [CALC] |

---

## 2. Requirements and the electrical load

### 2.1 Fan power from the air-side operating point

Electrical fan power is air power divided by total fan efficiency:

`P_el = Q × Δp / η`

Small centrifugal fans with their motors typically reach 15–30% total efficiency at their best point [MED]. The system pressure drops below are my working assumption for a grease mesh plus pleated cartridge plus ducting: 140 Pa at 5 L/s, scaling as Q^1.7 [LOW]. The filter topic owns the real numbers.

| Mode | Flow | Assumed Δp [LOW] | Air power [CALC] | P_el at η = 30% | P_el at η = 20% | P_el at η = 15% | Electrical budget used here |
|---|---|---|---|---|---|---|---|
| Low | 3.0 L/s | 60 Pa | 0.18 W | 0.6 W | 0.9 W | 1.2 W | 2 W |
| Normal | 5.0 L/s | 140 Pa | 0.70 W | 2.3 W | 3.5 W | 4.7 W | 3.5 W (design for 5 W) |
| Boost | 7.5 L/s | 290 Pa ([corrected by auditor]: 140 × 1.5^1.7 = 279 Pa; 290 Pa is a slightly conservative round-up) | 2.18 W | 7.3 W | 10.9 W | 14.5 W | 8 W |

Reading: the 2–5 W "normal" figure in the provisional architecture is consistent with a 20% efficient fan. **The 8 W boost figure only holds at η ≥ 27%, or if the system drop at 7.5 L/s is held to about 215 Pa** (8 W × 0.20 / 0.0075 m³/s = 213 Pa) [CALC]. This is a hard constraint to hand to the fan and filter work.

Cross-check with the parallel reports: the fan report (K04) works from 80 / 150 / 256 Pa at the same flows, which is 0.24 / 0.75 / 1.9 W of air power and 1.2 / 2.9 / 6.9 W electrical for a backward-curved wheel at 26%, rising to about 9 W at Boost with a loaded filter. The airflow report (K03) derives a flatter curve at higher actual flow (3.9 / 6.0 / 8.7 L/s at 49–79 / 92–137 / 162–227 Pa) and 0.6–1.6 / 1.8–4.2 / 4.7–9.9 W electrical at 20–30%. All three sets fit a 2 / 3.5 / 5 / 8 W design budget, with Boost capped at 8 W in firmware. An off-the-shelf forward-curved blower at 10–14% does not fit: K04 puts it at 5.4–7.5 W for Normal and 14–19 W for Boost.

Other loads: MCU about 10 mW, halo LEDs 25–100 mW (Section 5.15), sensor dividers about 1 mW. I use **P_aux = 0.10 W** throughout [CALC].

### 2.2 Derived electrical requirements

| ID | Requirement | Value | Source |
|---|---|---|---|
| R1 | Fan rail | 5.0 V ± 5%, 1.6 A continuous (8 W), true off | Section 5.1 |
| R2 | Cell current | up to 3.0 A at 3.0 V; wiring, connector, protection and fuse rated ≥ 5 A | Section 5.2 |
| R3 | Usable energy | ≥ 9 Wh, for ≥ 6 standard cooks | Section 9 |
| R4 | Sleep current | ≤ 15 µA total from the cell | Section 5.11 |
| R5 | Temperature | electronics rated ≥ 85 °C (inductors, capacitors 105–125 °C); cell limits per Section 3 | Section 3 |
| R6 | Charging | USB-C 5 V, ≤ 1.3 A input, 0.8–1.0 A into the cell, full in ≤ 4.5 h | Section 5.3 |
| R7 | Protection | over-voltage, under-voltage, over-current, short-circuit and over-temperature protection that does not depend on firmware | Section 5.12 |
| R8 | Environment | electronics bay sealed (target IPX7), board conformally coated | Section 5.14 |

---

## 3. Thermal environment of the cell

This section comes before the cell choice because temperature drives it.

### 3.1 Typical cell limits

| Limit | Typical datasheet value for Li-ion (NMC/NCA) | Conf. |
|---|---|---|
| Charge | 0 to 45 °C (some power cells 50–60 °C) | [HIGH] for 0–45 as the norm |
| Discharge | −20 to 60 °C (Samsung/LG power cells 75 °C) | [HIGH] for 60; [MED] for 75 |
| Storage | 1 year at ≤ 25 °C, 3 months at ≤ 45 °C, 1 month at ≤ 60 °C | [MED] |
| UN 38.3 test T2 | cycles between −40 °C and 72 °C, at least 6 h each, 10 cycles, no leak or vent | [HIGH] |
| UL 1642 heating test | oven to 130 °C, hold 10 min, no fire or explosion | [HIGH] |
| IEC 62133-2 thermal abuse | 130 °C for 30 min | [MED] |
| Self-heating onset at full charge | roughly 90–130 °C (SEI breakdown) | [MED] |
| Separator shutdown, venting | roughly 130–160 °C | [MED] |
| Thermal runaway | roughly 150–210 °C for NCA/NMC; above about 220 °C and far milder for LiFePO4 | [MED] |
| Ageing | capacity fade roughly doubles for every 10 K | [MED] rule of thumb |

**What this means.** A certified cell at 60–80 °C is nowhere near a fire. The realistic consequences of a hot knob are (a) faster ageing, (b) gas generation at high state of charge that can eventually open the cell's internal current-interrupt device and kill the pack safely, and (c) charging outside the 0–45 °C window, which is the one thing that genuinely creates a hazard over time (lithium plating when cold, accelerated side reactions when hot). The firmware and the charger hardware must both prevent (c).

### 3.2 Lumped model of the knob

Two thermal masses: the knob shell with the PCB (60 J/K: about 45 g of plastic at 1.4 J/g·K plus the board) and the cell (45 J/K: 47 g at about 0.95 J/g·K) [MED].

| Path | Value | How estimated | Conf. |
|---|---|---|---|
| Shell to surrounding air, fan off | 6.9 K/W | 0.0134 m² of surface (Ø78 × 26 mm knob) × 11 W/m²K (natural convection plus radiation) | [LOW] |
| Shell to surrounding air, fan on | 4.2 K/W | same area × 18 W/m²K (air drawn past the knob by the exhaust jet) | [LOW] |
| Hot module to shell | 40 K/W (plausible range 20–80) | neck wall: 10 mm long, 345 mm² of PA66-GF at 0.35 W/m·K = 83 K/W; in parallel with the knob floor and its inside air film, also about 83 K/W. Radiation from the module top to the knob underside could halve the total. | [LOW] |
| Cell to shell | 15 K/W | 1.5 mm air gap over the cell surface (3.7 × 10⁻³ m²) | [LOW] |

Heat generated inside the knob [CALC]:

| Operating point | Converter + aux loss on the PCB | Cell and protection-board I²R (95 mΩ) | Total |
|---|---|---|---|
| 3.5 W, 5 V synchronous boost | 0.36 W | 0.11 W | 0.47 W |
| 3.5 W, 12 V asynchronous boost | 0.77 W | 0.13 W | 0.90 W |
| 8 W, 5 V synchronous boost, cell at 3.4 V | 0.89 W | 0.65 W | 1.54 W |
| 8 W, 12 V asynchronous boost, cell at 3.4 V | 2.36 W | 0.88 W | 3.24 W |

At 4–7 K/W, every watt dissipated in the knob raises it 4–7 K. **This is the thermal reason to prefer a 5 V rail.**

### 3.3 Predicted cell temperatures

The dominant unknown is the air temperature around the knob. The values in the second column are assumptions [LOW], not measurements.

| Scenario | Assumed air at knob / module body | Predicted cell peak [CALC on LOW inputs] |
|---|---|---|
| S1. Electric or induction, 25 min at 3.5 W, then lid left on the pan 40 min with fan off | 28 °C / 60 °C running; 42 °C / 80 °C decaying after | 37 °C, about 19 min after the fan stops |
| S2. Gas, same cook | 38 °C / 70 °C running; 47 °C / 85 °C decaying after | 43 °C (44 °C with a 12 V asynchronous boost) |
| S3. Gas, 10 min boost at 8 W then 15 min normal | 40 °C / 75 °C | 44.5 °C (46 °C with a 12 V asynchronous boost) |
| S2 sensitivity: hot-module path 20–80 K/W, cell-to-shell 8–15 K/W | as S2 | 42–48 °C |
| **S4. Fan off, lid used passively for 40 min** | 55 °C / 90 °C | **55 °C** |
| | 70 °C / 95 °C | **67 °C** |
| | 85 °C / 100 °C (steam or flue gas washing the knob) | **79 °C** (add 2–3 K to all three S4 cases if the module path is 20 K/W) |
| Charging at 1.0 A linear in a 25 °C room | 1.3 W in the charger | 34 °C steady |
| Charging at 1.5 A with a switching charger | 0.5 W | 29 °C steady |

Readings:

1. **In normal use the cell stays inside its 60 °C discharge limit with margin, as long as the fan is running.** The running fan protects the cell twice: its exhaust jet pulls room air inward past the knob, and it keeps the module body at exhaust temperature rather than dome temperature.
2. **After a gas cook the cell sits at 40–46 °C.** That is at or above the 45 °C charge limit. The product must expect "plugged in while still warm" and handle it gracefully: show a waiting state, start charging automatically once the cell is below about 43 °C.
3. **Fan-off passive use is the case that breaks the 60 °C limit.** When the fan is off, the only way out of the dome for steam and hot air is up through the filter and fan and out of the exhaust slot directly under the knob. Condensing steam is an efficient heater.
4. Time constants are about 11–12 min for both the shell-to-air and the cell-to-shell paths [CALC]. A short cook never reaches steady state; a 40-minute simmer does.
5. [corrected by auditor] The S4 numbers use 11 W/m²K for natural convection. If steam actually condenses on the knob (reading 3 above; K09 reports the puck interior reaching about 95 °C within a minute under steam), the film coefficient is one to two orders of magnitude higher and the knob tends towards about 100 °C, not 85 °C. The 79 °C figure is therefore not an upper bound. Treat "steam reaches the knob" as the case that decides between Li-ion and LiFePO4, and confirm it in the dummy-cell test.

### 3.4 Design responses

| Response | What it does | Cost |
|---|---|---|
| **Auto-wake on heat.** In sleep the MCU wakes every 8 s, powers the exhaust NTC for 1 ms and reads it. If the puck is docked and the exhaust NTC is above about 42 °C, or rising faster than about 1.5 K per sample twice running, the fan starts. | Makes "fan off on a hot pan" impossible unless the battery is truly empty or there is a fault. Also delivers the "it just works" behaviour: put the lid on a hot pan and it starts itself. | Firmware only. About 1.2 µA average. |
| **Protected reserve.** The user-visible "empty" is at about 15% state of charge (3.45 V resting). Below that only the minimum-speed protective mode is allowed. | 15% of 11.7 Wh is 1.75 Wh, about 1.5 h at 1 W fan power [CALC]. | Firmware only; costs the user about 1 cook of advertised capacity. |
| **Run-on cool-down.** After the user stops the fan it continues at low speed until the exhaust is below 40 °C, with a 5-minute cap (10 minutes if still above 55 °C). | Removes the stored heat and moisture from the filter and fan, and cools the knob before the soak. | 0.17 Wh per cook [CALC]. |
| **Hardware thermal cut-off in the pack**, 72–77 °C, resettable bimetal type welded in series with the cell [LOW on part families]. | Electrically isolates the cell independent of firmware. | $0.30–0.50 [LOW]. |
| **Charge to 4.10 V, not 4.20 V.** | About 89% of full capacity, roughly double the cycle life, and less gas generation when hot [MED]. | 11% of runtime. |
| **Exhaust geometry.** Bias the exhaust slot to the rear and add a lip under the knob so the buoyant plume does not wash the knob underside. Low-emissivity foil on the knob floor. | Lowers the "air at knob" temperature, the dominant term. | Mechanical. |
| **Fallback chemistry: LiFePO4.** Design the electronics so the charge voltage and thresholds are build options (Section 5.3). | If measured fan-off temperatures exceed about 75 °C, switch to LiFePO4 without a board respin. | About half the runtime in an 18650 can. |

**Hardware first, firmware second.** The regulatory report (K11) points out that if a safety function lives only in firmware, the test lab must evaluate the software, which is slow and costly. So the safety case should rest on hardware alone: the cell's own interrupt device and vent, the pack protection board, the pack thermal cut-off, the charger's NTC window and timer, and the fuse. Auto-wake, the reserve, run-on and the temperature thresholds are then performance features that make the hardware layers unnecessary in normal life. This is why the pack thermal cut-off is recommended rather than optional: without it, over-temperature protection on discharge would be firmware-only.

**Acceptance criteria to test against** (my proposal): cell ≤ 55 °C in every normal-use scenario; ≤ 75 °C in foreseeable misuse (fan off on gas for 40 min at full charge); the pack cut-off opens before 80 °C; no charging above 45 °C under any condition.

A cell that is nearly empty is in its most benign state. A flat battery on a hot pan is a battery-life concern, not a safety concern [MED].

---

## 4. Cell trade study

### 4.1 Options

Nominal energy is capacity × nominal voltage. "Std cooks" uses the standard cook defined in Section 9 (1.48 Wh at the cell) and a full 4.2 V charge [CALC].

| Option | Size and mass | Nominal energy | Charge / discharge limits | Behaviour when hot or abused | Qty 1 | 1k | Std cooks | Verdict |
|---|---|---|---|---|---|---|---|---|
| **18650 Li-ion, energy type**, 3.4–3.5 Ah (Samsung 35E, LG MJ1, Panasonic NCR18650GA, EVE 35V) | Ø18.4 × 65.2 mm, 46–50 g [HIGH] | 12.2–12.6 Wh [HIGH] | 0–45 °C / −20–60 °C [HIGH typical] | Steel can, current-interrupt device, vent, usually a PTC. Survives 130 °C oven test. Ages and gasses at high charge above 60 °C. | $5–7 bare, $8–12 protected [MED] | $2.8–3.6 Korean/Japanese; $1.6–2.3 Chinese tier-1 [LOW] | 7.9 | **Baseline** |
| **18650 Li-ion, power type**, 3.0 Ah (Samsung 30Q, LG HG2, Molicel P28A, Murata VTC6) | same, 45–48 g [HIGH] | 10.1–10.8 Wh [HIGH] | 0–50 °C / −20–75 °C for Samsung and LG; Molicel 0–60 / −40–60 [MED] | As above. Internal resistance 13–25 mΩ against 30–40 mΩ, so less self-heating at 3 A [MED]. | $4.5–6.5 [MED] | $2.5–3.4 [LOW] | 6.9 | **Preferred if the 75 °C discharge rating is confirmed.** Trades 12% capacity for 15 K of datasheet margin. |
| 18500 Li-ion, 1.6–2.0 Ah | Ø18.3 × 50 mm, 33–35 g [MED] | 5.8–7.2 Wh | as 18650 | as 18650 | $5–8 [LOW] | $2.5–3.5 [LOW] | 4.5 | Saves knob diameter only, not height. Few tier-1 sources. No. |
| 21700 Li-ion, 4.0–5.0 Ah (Samsung 50E/40T, LG M50, Molicel P42A) | Ø21.2 × 70.2 mm, 66–70 g [HIGH] | 14.4–18 Wh [HIGH] | as 18650 | as 18650 | $5–8 [MED] | $2.8–4.5 [LOW] | 11.3 | Adds 3–4 mm of knob height and 20 g for runtime nobody asked for. No. |
| LiFePO4 18650, 1.5–1.8 Ah | Ø18.3 × 65 mm, 39–42 g [MED] | 4.8–5.8 Wh at 3.2 V [MED] | 0–45 °C (some 55–60) / −20–60 °C [MED] | Best of all lithium options: no oxygen release from the cathode, onset above about 200 °C, usually vents without flame. 2,000+ cycles. [MED] | $3–5 [LOW] | $1.2–1.8 [LOW] | 3.3 | **Designated fallback** if measured knob temperatures are too high. |
| LiFePO4 26650, 3.2–3.6 Ah | Ø26.2 × 65.6 mm, 84–90 g [MED] | 10.2–11.5 Wh | as above | as above | $5–8 [LOW] | $2.2–3.0 [LOW] | 7.0 | Needs a 34 mm knob and nearly doubles the cell mass. No. |
| Li-polymer pouch, 103450 class, 1.8–2.0 Ah | 10 × 34 × 50 mm, 35–40 g with PCM [MED] | 6.7–7.4 Wh | 0–45 °C / −20–60 °C; storage below 45 °C preferred [MED] | No can, no interrupt device, no engineered vent. Swells when stored hot at high charge. Puncture-sensitive. | $8–15 (Adafruit 2.0 Ah about $12.50) [MED] | $1.5–2.5 [LOW] | 4.7 | **Not in this location.** Swelling under heat is the classic field failure. |
| Prismatic aluminium-can, 103450 (Panasonic UF103450P class), 1.9–2.0 Ah | 10.5 × 34 × 50 mm, 38–40 g [MED] | 7.0–7.4 Wh | as pouch [MED] | Rigid can and a rupture vent. Better than a pouch, weaker than a steel cylinder. | $6–10 [LOW] | $3.0–4.5 [LOW] | 4.7 | **The only credible "slim knob" option** (19 mm knob instead of 26–27 mm). Costs about $0.53/Wh against $0.24/Wh. |
| NiMH, 4 × AA low-self-discharge, 1.9–2.0 Ah | 4 × Ø14.5 × 50.5 mm, 108–120 g [HIGH] | 9.1–9.6 Wh at 4.8 V [HIGH] | 0–40/45 °C / −20–50 °C standard; high-temperature grades exist to about 70 °C [MED]/[LOW] | Aqueous. No lithium-type runaway. Vents hydrogen and electrolyte when over-charged. Heat causes fast self-discharge and capacity loss. | $10–14 per 4 [MED] | $3.2–6.0 per 4 [LOW] | 5.9 | 2.4× the mass and volume, in-product series charging is awkward, hot charging terminates unreliably. Only if lithium shipping or regulation ever became a blocker. |
| Corded USB-C only | no cell | unlimited | n/a | n/a | n/a | saves about $4–6 | n/a | A cable across a hob, attached to a lid that is lifted every minute, is a hazard and breaks the product. No. Keep "runs from USB" only as a bench and dead-battery feature. |

Cost per watt-hour at 1k [CALC on LOW prices]: 18650 tier-1 about $0.24–0.26; 18650 Chinese tier-1 about $0.16; 21700 about $0.19; LiFePO4 about $0.24–0.29; pouch about $0.27; tier-1 prismatic about $0.53; NiMH about $0.46.

### 4.2 Certifications, and why the cell must come with protection from a reputable source

| Document | What it covers | Who should hold it | Conf. |
|---|---|---|---|
| UN 38.3 test summary | Transport tests T1–T8 (altitude, thermal, vibration, shock, external short at 57 °C, impact/crush, overcharge, forced discharge). Mandatory to ship by any mode; the summary must be available on request since 1 January 2020. | Cell maker, and the pack maker for the finished pack | [HIGH] |
| UL 1642 | Cell-level safety (component recognition) | Cell maker | [HIGH] |
| IEC 62133-2:2017 (UL 62133-2 in the US) | Safety of portable lithium cells and packs. The usual basis for a CB report. | Cell maker and pack maker | [HIGH] |
| UL 2054 | Household and commercial battery packs. Often asked for by US retailers. | Pack maker | [HIGH] that the standard exists; [MED] that a retailer will ask |
| Safety data sheet | Hazmat paperwork for carriers and marketplaces | Cell or pack maker | [HIGH] |

Reasons to buy only from a reputable source, with a protection circuit:

1. **Counterfeits and re-wraps are common in loose 18650s.** Marketplace cells labelled with impossible capacities are recycled or reject cells. They can lack a working current-interrupt device and have no traceable UN 38.3 summary, which makes them illegal to ship in a product. [HIGH]
2. **The protection circuit is the last line of defence and it does not depend on firmware.** It opens on over-charge (about 4.25–4.30 V), over-discharge (2.4–2.8 V), over-current and short circuit. A charger IC that fails short puts 5 V on the cell; only the protection circuit stops that. [HIGH]
3. **Safety standards for the end product assume a specified, certified cell kept inside its operating region under single-fault conditions** (IEC 60335-1 Annex B and the equivalent UL requirements for battery-operated appliances) [MED]. A random cell voids that argument.
4. **For the prototype:** buy from a battery specialist (for example 18650BatteryStore, IMR Batteries, Illumn, Liion Wholesale) or from Adafruit or SparkFun [MED on vendor names]. Do not buy unbranded cells from a marketplace.
5. **For production:** have a pack house weld tabs, add the protection board, NTC and thermal cut-off, wrap and label the pack, and supply the IEC 62133-2 and UN 38.3 reports for that pack. Expect a one-time test cost of roughly $2.5–6.5k if a suitable pre-certified standard pack is not available [LOW].

### 4.3 Decision

1. **Baseline: one 18650, steel-can Li-ion, as a connectorised pack.** Prefer a 3.0 Ah power-type cell with a 75 °C discharge rating; accept a 3.4–3.5 Ah energy-type cell if runtime is prioritised. Charge to 4.10 V.
2. **Keep the electronics chemistry-agnostic** so that LiFePO4 can be substituted after thermal testing.
3. **Do not use a soft pouch cell in the knob.** If industrial design insists on a 19–20 mm knob, use a tier-1 aluminium-can prismatic cell and accept about 4.7 cooks per charge.
4. Reject 21700, 26650, NiMH and corded-only for this product.

### 4.4 Geometry consequence for the knob

| Cell | Envelope with protection board | Knob stack (cap 2.0 + button 1.8 + PCB 1.0 + gap 0.4 + cell + pad 0.8 + floor 2.0) | Minimum knob |
|---|---|---|---|
| 18650 pack | Ø18.6 × 68–70 mm | 26.6 mm | about Ø78 × 26–27 mm [CALC] |
| 21700 pack | Ø21.5 × 73–75 mm | 29.5 mm | about Ø82 × 30 mm [CALC] |
| 103450 prismatic | 10.5 × 34 × 53 mm | 18.5 mm | about Ø68 × 19 mm [CALC] |

The knob diameter for an 18650 follows from the diagonal of a 70 × 18.6 mm rectangle (72.4 mm) plus 0.6 mm clearance and a 2 mm wall each side. The stack assumes the PCB sits above the cell with tall parts placed in the two D-shaped areas either side of it (Section 6.4).

### 4.5 How the cell is mounted

- The pack sits in a moulded cradle in the knob base, on a 0.8–1 mm silicone-foam pad, held down by the PCB carrier. No adhesive, so the pack stays replaceable.
- Three-wire lead (B+, NTC, B−) to a keyed, latching wire-to-board connector rated at least 3 A per contact (JST XH class, 3 A [HIGH]; JST PH is 2 A per contact [HIGH] and is acceptable only with doubled power pins).
- Leave 1–2 mm of free space at the positive (vent) end and point it away from the user's hand. No sharp ribs against the cell wrap. Add a fish-paper ring at the positive end.
- Access for replacement: the knob cap comes off with three cross-head screws from the underside. That satisfies the EU "commercially available tools" test (Section 10).
- The electronics bay is sealed with an O-ring. Fit a small ePTFE vent membrane: a sealed volume cycling between 20 and 60 °C sees about 14 kPa of pressure swing (101 kPa × 40/293) [CALC], which otherwise pumps moist air through any imperfect seal.

---

## 5. Topologies and building blocks

### 5.1 Rail voltage and fan-drive topology

| Option | Description | For | Against | Verdict |
|---|---|---|---|---|
| **A. 5 V rail, 4-wire fan** | 1S cell → synchronous boost → 5.0 V. Fan has its own driver, a 25 kHz PWM input and a tach output. | 92–95% conversion. Constant maximum speed across the discharge. Catalog-compatible interface. No audible PWM. | 5 V 4-wire blowers are less common off the shelf than 12 V ones (trivial as a custom order). | **Production choice** |
| B. 12 V rail, 4-wire fan | 1S cell → boost → 12 V. | Widest choice of off-the-shelf blowers. | 78–86% with a cheap asynchronous boost; 3.4 A from the cell at 8 W and 3.0 V; MT3608-class parts cannot do 8 W. | Prototype only, capped at about 5 W |
| C. Variable rail, 2- or 3-wire fan | Boost output voltage set by the MCU (feedback injection), for example 4.4–12 V on a 12 V fan. | Quietest way to slow a plain 2-wire fan. Boosting to 6–9 V is more efficient than to 12 V. A boost cannot go below the cell voltage, and 4.4–12 V happens to be the useful range of a 12 V fan (about 2.7:1 in speed against the 2.5:1 flow range needed). | No tach on 2-wire fans. Speed depends on fan and temperature. | **Best prototype method** for exploring operating points with an ordinary blower |
| D. Battery-direct brushless drive | Motor wound for 3.0–4.2 V, driven straight from the cell by a fan driver IC; firmware closes the speed loop on the tach. | No boost stage: about 97% and the fewest parts. This is how neck fans and handheld fans are built, so the Shenzhen supply chain exists [MED]. | Needs a custom-wound fan (minimum order typically 1–3k [LOW]). Maximum speed falls as the cell empties unless the winding has headroom. | Cost-down path once volume justifies a custom fan |
| E. 2S pack (7.2 V) | Two cells in series. | Lower currents. | Twice the cell mass, balancing, and USB-C charging of 2S needs a boost charger. | No |
| F. Chop the fan supply with a MOSFET | Low-side PWM on the supply wire of a 2- or 3-wire fan. | One transistor. | See Section 5.7: noise, false tach, risk to the MCU pin. | No |

### 5.2 Efficiency and cell current: 1S → 5 V against 1S → 12 V

`I_cell = P_out / (η × V_cell)`, where V_cell is the voltage at the converter input.

Efficiency assumptions (typical datasheet curves as I recall them): 5 V synchronous 95 / 93 / 92 / 90% at 4.1 / 3.6 / 3.3 / 3.0 V in [MED]; 12 V asynchronous (MT3608 class) 86 / 84 / 82 / 78% [MED]–[LOW]; 12 V synchronous (TPS61088 class) 92 / 90 / 89 / 87% [MED]; battery-direct driver 97% [MED].

**Cell current (A) and converter loss (W)** [CALC]

| Fan power | Topology | 4.1 V | 3.6 V | 3.3 V | 3.0 V |
|---|---|---|---|---|---|
| 3 W (0.60 A at 5 V, 0.25 A at 12 V) | 5 V synchronous | 0.77 A / 0.16 W | 0.90 A / 0.23 W | 0.99 A / 0.26 W | 1.11 A / 0.33 W |
| | 12 V asynchronous | 0.85 A / 0.49 W | 0.99 A / 0.57 W | 1.11 A / 0.66 W | 1.28 A / 0.85 W |
| | 12 V synchronous | 0.80 A / 0.26 W | 0.93 A / 0.33 W | 1.02 A / 0.37 W | 1.15 A / 0.45 W |
| | Battery-direct | 0.75 A / 0.09 W | 0.86 A / 0.09 W | 0.94 A / 0.09 W | 1.03 A / 0.09 W |
| 5 W (1.00 A at 5 V, 0.42 A at 12 V) | 5 V synchronous | 1.28 A / 0.26 W | 1.49 A / 0.38 W | 1.65 A / 0.43 W | 1.85 A / 0.56 W |
| | 12 V asynchronous | 1.42 A / 0.81 W | 1.65 A / 0.95 W | 1.85 A / 1.10 W | 2.14 A / 1.41 W |
| | 12 V synchronous | 1.33 A / 0.43 W | 1.54 A / 0.56 W | 1.70 A / 0.62 W | 1.92 A / 0.75 W |
| | Battery-direct | 1.26 A / 0.15 W | 1.43 A / 0.15 W | 1.56 A / 0.15 W | 1.72 A / 0.15 W |
| 8 W (1.60 A at 5 V, 0.67 A at 12 V) | 5 V synchronous | 2.05 A / 0.42 W | 2.39 A / 0.60 W | 2.64 A / 0.70 W | 2.96 A / 0.89 W |
| | 12 V asynchronous | 2.27 A / 1.30 W | 2.65 A / 1.52 W | 2.96 A / 1.76 W | 3.42 A / 2.26 W |
| | 12 V synchronous | 2.12 A / 0.70 W | 2.47 A / 0.89 W | 2.72 A / 0.99 W | 3.07 A / 1.20 W |
| | Battery-direct | 2.01 A / 0.25 W | 2.29 A / 0.25 W | 2.50 A / 0.25 W | 2.75 A / 0.25 W |

**Worked loss check, asynchronous boost, 3.6 V → 12 V, 5 W.** Output current 0.417 A. Inductor current about 0.417 × 12 / (3.6 × 0.84) = 1.65 A. Diode: 0.45 V × 0.417 A = 0.19 W. Switch conduction: 1.65² × 0.08 Ω × 0.72 duty = 0.16 W. Inductor resistance (60 mΩ): 0.16 W. Switching at 1.2 MHz: ½ × 12.5 V × 1.65 A × 20 ns × 1.2 MHz = 0.25 W. Core, capacitor and control losses about 0.08 W. Total about 0.84 W, so η = 5 / 5.84 = 86%, consistent with the table [CALC on MED inputs].

**Why an MT3608-class part cannot deliver 8 W at 12 V from one cell.** At 3.0 V in, the inductor current is 0.667 × 12 / (3.0 × 0.78) = 3.4 A average, against a switch current limit of about 4 A [MED]. Conduction loss alone is 3.4² × (0.08 × 0.75 + 0.06) = 1.4 W, most of it in a SOT-23-6 package with a thermal resistance above 200 K/W. It will current-limit or go into thermal shutdown. Practical ceiling: about 4–5 W at 12 V [CALC].

**Voltage sag.** Cell internal resistance (30–40 mΩ energy type, 13–25 mΩ power type) plus protection board (40–60 mΩ) plus connector, fuse and wiring (20–40 mΩ) gives 0.08–0.16 Ω in total [MED]. At 3 A that is 0.24–0.48 V of sag and 0.7–1.4 W of heat [CALC]. Boost mode on a nearly empty cell is therefore a positive-feedback situation: lower voltage means more current, which means more sag. The firmware must derate (Section 6.6).

### 5.3 Charger and all-in-one options

| Part | What it is | Key facts | Battery NTC input | Power path | About, at 1k | Verdict |
|---|---|---|---|---|---|---|
| Injoinic IP5306 | Power-bank SoC: switching charger (to 2.1 A) plus 5 V / 2.4 A synchronous boost, one inductor, ESOP-8 | LED fuel-gauge pins and a KEY pin. Shuts down by itself when the load stays below about 50 mA for about 32 s. Standby below about 50 µA. An I²C variant exists. [MED] | **None** on the standard 8-pin part [MED] | Output stays available while charging [MED] | $0.15–0.30 [MED] | Cheapest route. Needs an external charge inhibit for a hot product. Use for cost-down and quick prototypes. |
| Injoinic IP5310 | Same class with USB-C logic, about 3 A [LOW] | Not recalled in detail | [LOW] | [LOW] | $0.3–0.5 [LOW] | Verify |
| Injoinic IP5328P | Fast-charge power-bank SoC with PD and QC, to about 18 W, QFN-40 [MED] | Bidirectional fast charge; I²C | Yes [MED] | Yes | $0.8–1.2 [LOW] | Overkill |
| Injoinic IP5407 | Recalled only as an 8-pin sibling of IP5306 [LOW] | Not recalled | [LOW] | [LOW] | [LOW] | Verify |
| Southchip | I can vouch from memory only for BQ2589x-class chargers such as SC89890H [MED]. I do not confidently recall a Southchip single-chip 5 V power-bank part number. | | | | | Verify |
| ETA9741 | Single-inductor bidirectional charger/boost, roughly 2–3 A class, ESOP-8 [LOW] | Not recalled in detail | [LOW] | n/a | $0.2–0.35 [LOW] | Verify |
| TP4056 | 1 A linear charger, SOP-8 with pad | 1.2 kΩ programming resistor = 1 A. 4.2 V ± 1.5%. No safety timer. About 8 V absolute maximum input. [MED] | TEMP pin exists but is grounded on almost every module [MED] | No | $0.05–0.10 [MED] | Prototype modules only |
| MCP73831 | 500 mA linear, SOT-23-5, 4.2 V ± 0.75% [HIGH] | 2 kΩ = 500 mA | No | No | $0.45–0.60 [MED] | Too slow (about 7 h) and no NTC |
| BQ21040 | 0.8 A linear, SOT-23-6, 30 V-tolerant input [MED] | Simple, robust | Yes | No | $0.25–0.40 [LOW] | Good low-cost linear charger; add a discrete power path |
| BQ25170 | 0.8 A linear; regulation voltage set by a resistor, including Li-ion 4.05–4.2 V and LiFePO4 3.5–3.7 V [MED] | Would make the board chemistry-agnostic | Yes | No | $0.35–0.50 [LOW] | Candidate. Verify the voltage options. |
| BQ25185 | 1 A standalone linear with power path, Li-ion and LiFePO4 [LOW] | Not recalled in detail | Yes [LOW] | Yes [LOW] | $0.45–0.70 [LOW] | Potentially the ideal part. Verify first. |
| **BQ24075 / BQ24079** | 1.5 A linear with dynamic power-path management, QFN-16 3 × 3 mm | 28 V-tolerant input with 6.6 V over-voltage cut-off. Input-current limit by resistor or 100 / 500 mA select. SYSOFF pin disconnects the battery. BQ24079 regulates at 4.1 V. [MED]–[HIGH] | Yes (about 0–50 °C with a 10 kΩ NTC) [MED] | Yes, with automatic battery supplement | $1.0–1.7 [MED] | **Recommended for pilot and first production** |
| MCP73871 | 1 A linear, load-sharing power path, QFN-20 [MED] | Used on the Adafruit PowerBoost 1000C | Yes | Yes | $1.3–1.6 [LOW] | Alternate to BQ24075 |
| BQ25601 | I²C 3 A switching charger with power path and 1.2 A reverse boost, 3.9–13.5 V input [MED] | Programmable charge voltage and input limit. Registers reset to defaults if the I²C watchdog expires. | Yes | Yes | $0.9–1.2 [LOW] | Only if ≥ 1.5 A charging is wanted. Makes charging firmware-dependent. |
| BQ25895 | I²C 5 A switching charger, 3.1 A boost, 3.9–14 V input [MED] | High-voltage adapter handshake | Yes | Yes | $2.0–2.8 [LOW] | Overkill |

**Why 0.8–1.0 A and a linear charger.** For a 3.4 Ah cell [CALC]:

| Charge current | Rate | Full charge | 30-minute top-up | Linear loss at 3.7 V / 3.0 V cell | Switching loss (91%) |
|---|---|---|---|---|---|
| 0.5 A | 0.15C | about 6.5 h | 0.9 Wh | 0.65 W / 1.0 W | 0.19 W |
| 0.8 A | 0.24C | about 4.4 h | 1.5 Wh (one standard cook) | 1.04 W / 1.6 W | 0.31 W |
| 1.0 A | 0.29C | about 3.7 h | 1.9 Wh | 1.3 W / 2.0 W | 0.39 W |
| 1.5 A | 0.44C | about 2.8 h | 2.8 Wh | 1.95 W / 3.0 W | 0.58 W |
| 2.0 A | 0.59C | about 2.3 h | 3.7 Wh | 2.6 W / 4.0 W | 0.77 W |

The product is used for about 25 minutes a day and gets 6–7 cooks per charge, so it is charged about once a week. A 4-hour charge is fine, and "30 minutes of charging gives one cook" is a clean user promise. At 1.0 A the linear charger warms the knob by about 9 K in a 25 °C room (Section 3.3), which is harmless. Above 1 A a linear charger gets too hot for a sealed knob; a switching charger would be needed.

**Charge voltage.** Use 4.10 V. Either fit BQ24079 (4.1 V version) [MED], or fit BQ24075 and have the MCU stop the charge through the charge-enable pin when the cell reaches 4.10 V under charge (this ends at roughly 80–85% state of charge rather than 89%) [CALC]/[MED].

**Chemistry-agnostic option.** If BQ25185 or BQ25170 is confirmed to offer resistor-selected 3.6 V and 4.1 V regulation, it is the better production part: one resistor value changes the board from Li-ion to LiFePO4.

### 5.4 Cell protection

| Part | Function | Key facts | About, at 1k | Note |
|---|---|---|---|---|
| DW01A (and equivalents) | 1-cell protector, SOT-23-6 | Over-charge 4.30 V (release 4.10 V), over-discharge 2.40 V (release 3.0 V), over-current sense 150 mV, about 3 µA supply [MED] | $0.03–0.05 | Ubiquitous |
| FS8205A / 8205A | Dual N-MOSFET, common drain, 20 V | About 20–35 mΩ per FET at 3–4.5 V gate drive [MED] | $0.03–0.05 | Pairs with DW01A |
| TI BQ2970 family, ABLIC (Seiko) S-8261 / S-82xx | Higher-accuracy protectors with a choice of thresholds [MED] | ± 20–25 mV | $0.15–0.30 [LOW] | Use when a tighter or higher under-voltage threshold is wanted |
| Single-chip protectors with integrated switch (XySemi XB-series class) | Protector plus FET in one package [LOW on part numbers] | Trip currents from about 3 A to 10 A depending on type | $0.05–0.12 [LOW] | Common in low-cost packs; check the trip current |

**The over-current trap** [CALC]: the DW01A trips when the voltage across both FETs reaches 150 mV.

| FET resistance, each | One FS8205A (two FETs in series) | Two FS8205A in parallel |
|---|---|---|
| 20 mΩ | 3.75 A | 7.5 A |
| 25 mΩ | 3.0 A | 6.0 A |
| 30 mΩ | 2.5 A | 5.0 A |
| 35 mΩ | 2.1 A | 4.3 A |

Boost mode draws up to 3.0 A. **Specify the pack protection for an over-current trip of at least 5–6 A and an over-discharge threshold of 2.75–2.8 V.** Most TP4056 charger modules with protection use a single FS8205A and will trip in boost mode on a low cell.

### 5.5 Boost converters

| Part | Type | Key facts | About, at 1k | Use |
|---|---|---|---|---|
| MT3608 | Asynchronous, 1.2 MHz, SOT-23-6 | 2–24 V in, up to 28 V out, about 4 A switch limit, 0.6 V feedback, about 80 mΩ switch. The diode path means the output cannot be turned off. [MED] | $0.05–0.08 | Prototype modules. ≤ 4–5 W at 12 V. |
| SX1308 | Functional equivalent of MT3608 [MED] | | $0.04 | Same |
| TPS61023 | Synchronous, 1 MHz, SOT-563 | 0.5–5.5 V in, 2.2–5.5 V out, 3.7 A valley current limit, true disconnect, feedback about 0.595 V [MED] | $0.40–0.55 [LOW] | 5 V rail up to about 5 W. On the Adafruit MiniBoost. |
| **TPS61022** | Synchronous, 1 MHz, 2 × 2 mm QFN | 0.5–5.5 V in, 2.2–5.5 V out, 8 A valley current limit, about 12 / 18 mΩ FETs, true disconnect [MED] ([corrected by auditor]: "true disconnect" is doubtful [LOW] for both TPS61022 and TPS61023; many TI synchronous boosts leave a body-diode path from VIN to VOUT in shutdown. Verify, and keep a footprint for a load switch on +5V_FAN; also check behaviour when VIN ≥ VOUT on USB power) | $0.65–1.10 [LOW] | **5 V rail at 8 W. Recommended.** |
| MP3423 | Synchronous, 600 kHz, 2 × 2 mm QFN, output disconnect, 5.5 V out maximum [MED]–[LOW] | Several-amp switch | $0.5–0.9 [LOW] | Alternate |
| TPS61088 | Synchronous, 4.5 × 3.5 mm QFN | 2.7–12 V in, 4.5–12.6 V out, 10 A switch, no output disconnect [MED] | $1.5–2.0 [LOW] | Only if a 12 V fan must be run at 8 W |
| XL6009 modules | Asynchronous, 400 kHz | **Minimum input 5 V** [MED] | | Not usable from one cell. A common mistake. |

Why TPS61022 rather than TPS61023 at 8 W: with 3.0 V in and 8 W out the inductor carries about 3.0 A average with about 1.3 A of ripple (1 µH, 1 MHz) [CALC]. That is inside the TPS61023 limit electrically, but its 47 / 68 mΩ FETs dissipate about 0.5 W in a SOT-563, a junction rise of roughly 70 K on top of a 60 °C knob interior [LOW]. The TPS61022's FETs dissipate about 0.13 W in a package with a thermal pad.

### 5.6 USB-C input

- **Sink configuration:** one 5.1 kΩ resistor from CC1 to ground and a second from CC2 to ground. Never one shared resistor: that fails with electronically marked cables. [HIGH]
- **What the source tells you:** it pulls the active CC line up through 56 kΩ, 22 kΩ or 10 kΩ to 5 V to advertise default USB current, 1.5 A or 3.0 A. Across 5.1 kΩ that reads 0.42 V, 0.94 V or 1.69 V. The sink thresholds are 0.2 V (attached), 0.66 V and 1.23 V. [HIGH]
- **Use it:** feed both CC lines through 100 kΩ each into one MCU ADC pin (the pin then reads half the active CC voltage). Below 0.33 V at the pin: default source, limit input to 0.5 A. Above 0.33 V: 1.5 A or 3 A source, allow 1.3 A. [CALC]
- **Power Delivery is not needed.** A 12 Wh cell charged at 1 A needs about 5 W. If 9–12 V were ever wanted, the simple standalone sink controllers are WCH CH224K (requests 5 / 9 / 12 / 15 / 20 V by a resistor or pin levels, about $0.4–0.5) [MED], Hynetek HUSB238 [MED], Injoinic IP2721 [MED], ST STUSB4500 or Infineon CYPD3177 (about $1.5–2) [MED]. **Do not design around 12 V from PD: the standard fixed PD voltages are 5, 9, 15 and 20 V, and 12 V is optional** [HIGH]. Many chargers do not offer it.
- **Connector:** a 16-pin USB 2.0-type receptacle; D+ and D− unconnected. Prefer a waterproof (IPX7) receptacle with an O-ring, about $0.45–1.10 against $0.10–0.30 for a standard one [LOW]. Add a silicone plug if the port faces the cooking zone.
- **Port placement options.** (a) On the side of the knob facing away from the exhaust, sealed receptacle: allows running from USB. (b) On a face that is covered when the puck is docked on the lid: charging on a hot pan becomes physically impossible and grease never reaches the port, at the price of no corded running. Option (b) is the safer and cleaner design if the industrial design can accommodate it; the power path is then unnecessary and a cheaper charger can be used.

### 5.7 Fan drive options

| Method | How | Acoustic and electrical behaviour | Tach | Verdict |
|---|---|---|---|---|
| **4-wire PWM fan** | Constant supply. MCU pulls the fan's PWM wire low through an open-drain transistor at 25 kHz (21–28 kHz allowed). The fan pulls that wire up internally to 3.3 or 5 V (5.25 V maximum). [HIGH] | Inaudible. The fan's own driver shapes the motor current. If the PWM wire breaks, the fan runs at full speed, which is the safe direction here. | Valid at all times. Open-collector, normally 2 pulses per revolution; pull up with 10 kΩ to the MCU supply. [HIGH] | **Use this** |
| Variable supply voltage | MCU moves the boost output by injecting current into its feedback node (Section 8.6 gives values). | The quietest way to slow a plain fan: no chopping at all. Speed roughly proportional to voltage; a 12 V blower typically starts at 4–5 V [MED]. | Valid on 3-wire fans | **Use on the prototype** with 2- or 3-wire blowers |
| Low-side MOSFET chopping the supply | Switch the fan's ground wire. | At 30–200 Hz: audible growl and ticking; the fan's commutation chip browns out every cycle. At 1–10 kHz: coil whine in the ear's most sensitive band. At 20 kHz and above: inaudible, but every cycle slams the fan's input capacitor, and speed against duty becomes non-linear. Needs an inductor, diode and capacitor to behave, at which point it is a buck converter. | **Invalid during the off-time**, because the tach transistor is referenced to the fan's ground, which floats up to the supply. On a 12 V fan this can put 12 V on a 3.3 V MCU pin. | **Do not use** |
| Direct 3-phase drive | Driver IC or MCU drives a bare motor. | As good as the driver. | From the driver | Only inside a custom fan |

Practical notes: many 4-wire fans do not stop at 0% duty; they idle at 20–30% [MED]. A real "off" needs the rail switched off, which is why the boost must have true load disconnect. Start with a 1–2 s kick at ≥ 40% duty before settling to a low speed.

### 5.8 Tach feedback: stall and clogged-filter detection

**Stall.** No tach pulses for 2–4 s while the commanded duty is above 30% means a locked rotor. Turn the rail off, wait 5 s, retry three times, then latch a fault.

**Clogged filter.** In a centrifugal fan at fixed duty, throttling the flow reduces the load, so speed rises and current falls. Model the motor as `1 − x = a·x²`, where x is speed as a fraction of no-load speed and the load coefficient `a` is proportional to air density and to the fan's power coefficient at the operating point. For a fan that runs at 80% of no-load speed in free air (a = 0.31) [CALC on LOW inputs]:

| Change | Effect on `a` | Speed |
|---|---|---|
| Free air → fully blocked (forward-curved wheel: shaft power roughly halves) | 0.31 → 0.16 | 80% → 88% of no-load (+10%) |
| Clean filter → flow down 30% | roughly −15 to −25% | about +2 to +4% |
| Air at 70 °C instead of 25 °C (density −13%) | −13% | about +2% |

So the clogging signal (2–4% in speed) is the same size as the hot-air effect, and has the same sign. Two robust ways around that:

1. **Check cold.** In the first 10 s of every session, before the exhaust has warmed, run a fixed test duty and compare the speed with the value stored when the cartridge was last reset.
2. **Measure fan current.** A 20 mΩ shunt in the fan return and a gain-of-50 amplifier into an ADC pin costs about $0.15. For a 30% loss of flow the current falls by roughly 15–20% [LOW], a much larger signal than the speed shift, and it still works with fans that regulate their own speed internally (where the tach will not move at all).

Recommendation: fan-hours as the primary filter reminder, the cold-start speed and current check as the "blocked now" detector, both to be validated on the prototype by masking 0 / 25 / 50 / 75% of the filter face.

### 5.9 MCU options

Signals needed (Section 6.5): 20 plus the programming pin. That rules out 8-, 16- and 20-pin parts unless the halo is reduced to a single channel.

| MCU | Core and memory | Useful features | Sleep | Tools | About, at 1k | Verdict |
|---|---|---|---|---|---|---|
| WCH CH32V003 | RISC-V, 48 MHz, 16 KB flash, 2 KB RAM, to 18 I/O [HIGH]–[MED] | 10-bit ADC, one op-amp, 2.7–5.5 V | about 10 µA standby [LOW] | One-wire debug probe about $5; open-source SDK | $0.10–0.20 [MED] | Too few pins for the full design. Fine for a single-channel halo. |
| WCH CH32V006 (32-pin) | RISC-V, about 62 KB flash, 8 KB RAM [MED] | 12-bit ADC, 2–5 V | [LOW] | Same | $0.15–0.30 [LOW] | **Cost-down choice** |
| Puya PY32F030 / F002A | Cortex-M0+, 16–64 KB flash [MED] | 12-bit ADC, 1.7–5.5 V, 32-pin options | a few µA in stop [LOW] | Standard SWD | $0.08–0.20 [MED] | Cost-down alternate |
| **Microchip ATtiny3217 / 1617** | AVR, 20 MHz, 32 / 16 KB flash, 2 KB RAM, 256 B EEPROM, 22 I/O in QFN-24 [MED]–[HIGH] | 10-bit ADC, 8-bit DAC, real EEPROM, 1.8–5.5 V | about 0.1 µA power-down, under 1 µA with the periodic wake timer [MED] | One-wire UPDI; Arduino core (megaTinyCore) | $0.80–1.15 [MED] | **Pilot and first production** |
| Microchip ATtiny1616 | Same family, 18 I/O in QFN-20 | as above | as above | as above | $0.65–0.95 [MED] | If the halo is single-channel |
| ST STM32C011 (20-pin) / C031 (32-pin) | Cortex-M0+, 48 MHz, 16–32 KB flash [MED] | 12-bit ADC, 2.0–3.6 V | higher stop current than the low-power STM32 lines [LOW] | Best-in-class tools, $11 Nucleo board | $0.25–0.60 [MED] | Good middle option; check sleep current |
| Padauk PFS154 / PFS173 | 8-bit, 2–3 KB program memory [MED] | Minimal; 8-bit ADC on some | low | Proprietary or community tools, no real debugging | $0.03–0.07 [MED] | Saves about 10 cents over a CH32. Not worth the firmware risk for a first product. |

Reason for the ATtiny on the pilot: the founder can write and change the firmware himself in the Arduino environment, the filter counter gets true EEPROM, the part runs directly from the 3.0–5.5 V system rail with no regulator, and sub-microamp sleep makes the shelf-life target easy. The premium over a CH32 or PY32 is about $0.70 per unit, which is $700 across the first thousand units.

### 5.10 NTC placement and limits

| Sensor | Where | Type | Read by | Purpose |
|---|---|---|---|---|
| NTC_CELL | Taped to the cell can at mid-length, inside the pack wrap | 10 kΩ, B ≈ 3435 (the standard battery-pack type) | MCU ADC (10 kΩ pull-up, switched on only while reading) | Charge window, discharge cut-off, logging |
| NTC_CHG | On the PCB directly under the cell, thermally padded to it | 10 kΩ, B ≈ 3435, 0402 | The charger's own TS pin | Hardware-only charge window (about 0–50 °C) that works with dead firmware |
| NTC_EXH | In the exhaust air just downstream of the fan, not touching plastic, shaded from the hot basket | 10 kΩ B ≈ 3950 bead on leads, or 100 kΩ glass bead for more headroom | MCU ADC (3.3 kΩ pull-up) | Auto speed, auto-wake, run-on, over-temperature |
| NTC_PCB (optional) | Near the boost converter, or the MCU's internal sensor | — | MCU | Board over-temperature |

Do not put a sensor upstream of the filter. It would sit in grease.

**Thresholds** (all with 3–5 K of hysteresis):

| Quantity | Threshold | Action |
|---|---|---|
| Cell, charging | below 0 °C or above 45 °C | Charging inhibited; resumes inside 5–43 °C |
| Cell, discharging | 55 °C | Warning; boost not allowed |
| | 60 °C | With a cell rated to 60 °C discharge: stop discharging. With a cell rated to 75 °C: drop to the protective minimum speed only, because stopping the fan makes the knob hotter. |
| | 70 °C | Stop discharging in every case (fault shown). The pack cut-off follows at 72–77 °C. |
| Exhaust | 42 °C while asleep and docked | Auto-wake |
| | 45 °C / 60 °C | Low → normal → high in auto mode |
| | 70 °C | Force maximum flow. More flow, never less: the fan is what cools the module. |
| | 80 °C for 60 s at maximum flow | Alarm: "too hot, lower the heat". Keep running. |
| Board | 85 °C | Stop boost converter |

**Resistance and ADC values** (B-parameter equation, 10-bit ADC, ratiometric) [CALC]:

| °C | 10 kΩ B3435 | Ratio with 10 kΩ pull-up (counts) | Voltage at a 75 µA charger TS pin | 10 kΩ B3950 | Ratio with 3.3 kΩ pull-up (counts) |
|---|---|---|---|---|---|
| 0 | 28.70 kΩ | 0.742 (759) | 2.15 V | 33.62 kΩ | 0.911 (932) |
| 10 | 18.41 kΩ | 0.648 (663) | 1.38 V | 20.18 kΩ | 0.859 (879) |
| 25 | 10.00 kΩ | 0.500 (512) | 0.75 V | 10.00 kΩ | 0.752 (769) |
| 40 | 5.76 kΩ | 0.365 (374) | 0.43 V | 5.30 kΩ | 0.616 (631) |
| 45 | 4.85 kΩ | 0.327 (334) | 0.36 V | 4.35 kΩ | 0.569 (582) |
| 50 | 4.10 kΩ | 0.291 (298) | 0.31 V | 3.59 kΩ | 0.521 (533) |
| 55 | 3.49 kΩ | 0.259 (265) | 0.26 V | 2.98 kΩ | 0.474 (485) |
| 60 | 2.98 kΩ | 0.230 (235) | 0.22 V | 2.49 kΩ | 0.430 (440) |
| 70 | 2.21 kΩ | 0.181 (185) | 0.17 V | 1.76 kΩ | 0.348 (356) |
| 80 | 1.66 kΩ | 0.143 (146) | 0.12 V | 1.27 kΩ | 0.278 (284) |
| 90 | 1.27 kΩ | 0.113 (115) | 0.10 V | 0.93 kΩ | 0.221 (226) |
| 100 | 0.99 kΩ | 0.090 (92) | 0.07 V | 0.70 kΩ | 0.175 (179) |

With a 3.3 kΩ pull-up the exhaust channel resolves 6–10 counts per kelvin between 45 and 80 °C; with a 10 kΩ pull-up only 3–8 [CALC]. A 1% NTC and 1% pull-up give about ± 0.5 K at 25 °C and ± 1.5–2 K at 60–80 °C [MED]. An open sensor reads full scale (very cold) and a shorted one reads zero (very hot): both must be treated as faults.

The BQ2407x TS pin sources about 75 µA and trips at about 2.1 V (cold) and 0.3 V (hot) [MED]. With a B3435 NTC those are about 0 °C and 50 °C, matching the table. The firmware enforces the tighter 45 °C limit through the charge-enable pin; the chip's own 50 °C limit is the backstop.

### 5.11 Power path, quiescent current and shelf life

**Power path.** With a BQ2407x, the system rail is fed from USB when it is present (limited to the programmed input current) and from the cell otherwise; if the fan asks for more than the USB source can give, the cell supplements automatically. So the fan runs from USB with a flat or absent battery, the charger's termination is not confused by the fan load, and factory test needs no charged cell. With a non-power-path charger the same effect needs a P-MOSFET and a Schottky diode (about $0.06) and gives no input-current limiting.

**Sleep-current budget** (architecture A) [MED] unless tagged:

| Consumer | Typical |
|---|---|
| Pack protection IC | 3 µA |
| Charger, battery pin with no input | about 5 µA [LOW] |
| MCU supply regulator | none: the MCU runs directly from the system rail |
| Boost converter in shutdown | 0.5 µA [LOW] |
| MCU asleep, waking every 8 s to read the exhaust NTC | 1.2 µA [CALC] |
| Hall sensor for dock detection | 1.5 µA |
| Leakage (FETs, TVS, capacitors) | 0.5 µA |
| **Total** | **about 12 µA (allow 20 µA worst case)** |

[corrected by auditor] This budget omits three consumers that the Section 6.2 schematic actually connects to the always-on supply: (1) U5, the current-sense amplifier, is supplied from VDD; an INA180-class part draws roughly 200–260 µA quiescent [MED, recalled], and an op-amp alternative tens to ~100 µA. Supply U5 from +5V_FAN (or a GPIO) so it is only powered with the fan. (2) Q4's 100 kΩ gate pull-down sits across SYS_ON, which the MCU must hold high whenever the battery feeds the system, so it draws VDD/100 kΩ ≈ 37–42 µA continuously. Use ≥ 4.7 MΩ (see also the reset issue in Section 6.2). (3) The 1 MΩ SYSOFF pull-up to BAT conducts ≈ 4 µA whenever Q4 is on; the BQ2407x is recalled to have an internal pull-up of a few MΩ, so the external part can probably be omitted or raised to ≥ 10 MΩ [LOW]. Also check that the 10 kΩ tach pull-up to VDD does not back-feed an unpowered fan, and that the boost FB divider (832 kΩ) is not left across the battery if U2 lacks true disconnect. As drawn, sleep current is roughly 300 µA, which per the table below is about 4 months from 30% state of charge.

[corrected by auditor] The table below uses 2% per year self-discharge. Typical Li-ion self-discharge at room temperature is nearer 0.5–2% per month (lower at 30–50% state of charge) [MED]. At 1% per month (408 mAh per year) the 15 µA row becomes about 1.9 years from 30% and 3.2 years from 50%; the 5 µA row 2.3 / 3.8 years. Self-discharge, not sleep current, then dominates shelf life below about 30 µA. These figures are time to empty; time to the 3.0 V ship-mode threshold is shorter.

**Shelf life from a 3.4 Ah cell with 2% per year self-discharge** [CALC]:

| Sleep current | Drain per year | From 30% state of charge | From 50% |
|---|---|---|---|
| 5 µA | 44 mAh | 9.1 years | 15 years |
| 15 µA | 131 mAh | 5.1 years | 8.5 years |
| 50 µA | 438 mAh | 2.0 years | 3.4 years |
| 100 µA | 876 mAh | 1.1 years | 1.8 years |
| 300 µA | 2,628 mAh | 4.6 months | 7.6 months |
| 1 mA | 8,760 mAh | 6 weeks | 10 weeks |

Products die in warehouses at 100 µA and above. Things that silently put a design there: a power-bank SoC's standby current (about 50 µA [MED]), addressable LEDs left powered (0.3–1 mA each [MED]), an always-on resistor divider, a regulator with tens of microamps of quiescent current.

**Ship mode.** With BQ24075/79, the SYSOFF pin disconnects the cell from the system rail. Leave it pulled high by default and let the MCU pull it low once powered. The unit then ships with only the protection IC and charger leakage on the cell (about 4 µA, roughly 9 years from 30%) and wakes the first time USB is plugged in, because the system rail is fed from USB regardless of SYSOFF [MED]–[LOW]. The same mechanism lets the firmware put a deeply discharged unit to sleep (resting voltage below 3.0 V) so it survives a year in a drawer instead of weeks.

### 5.12 Reverse-polarity, over-current and fusing

| Threat | Protection | Note |
|---|---|---|
| Cell short circuit, internal fault downstream | Pack protection (5–6 A trip) plus a **fuse at the cell**: 1206 fast-acting 5 A chip fuse on the PCB in production, a 4 A blade fuse on the prototype | A chip fuse derates only 10–15% at 60–85 °C. A polymer resettable fuse loses 35–45% of its hold current at 60 °C [MED], so a 3 A part would nuisance-trip in a warm knob. |
| Reversed cell | A keyed connector on a welded pack makes it impossible. If a loose cell in a holder were ever used: a low-resistance P-MOSFET (≤ 35 mΩ at 2.5 V gate drive) in the positive lead. | Another reason for a connectorised pack rather than a user-loaded cell |
| Over-charge from a failed charger | Pack protection at 4.25–4.30 V | Independent of the charger |
| Fan lead short or pinched wire | Boost converter current limit and short-circuit protection; optionally a current-limited load switch on the fan connector | |
| Over-voltage on USB (a faulty source or cable can present 20 V) | Charger input tolerant to 28 V with a 6.6 V cut-off (BQ2407x). **Do not put a 5 V TVS on VBUS**: it would burn at 20 V. Use a 22–24 V stand-off, low-clamp device. | TP4056 (8 V maximum) needs a separate over-voltage switch |
| Over-temperature | Charger NTC window (hardware), pack thermal cut-off (hardware), firmware limits | Section 3.4 |
| Deep discharge in storage | Firmware ship mode at 3.0 V resting; pack protection at 2.75–2.8 V | |

**Trace widths** (IPC-2221, outer layer, 1 oz copper) [CALC]: 1.4 mm for 3 A at a 10 K rise, 0.9 mm at a 20 K rise. Use ≥ 2 mm or copper pours for the cell-to-boost path.

### 5.13 ESD and EMC

- USB shell and the knob's seams are the discharge points. Keep the PCB edge ≥ 3 mm from seams or add a grounded guard ring. Input capacitor of ≥ 1 µF, 50 V at the charger input: an 8 kV contact discharge delivers about 1.2 µC, which moves a 1 µF capacitor by 1.2 V [CALC].
- TVS: one 22–24 V stand-off low-clamp device on VBUS; one low-capacitance 5 V diode on each CC line; one on the button line if its actuator is exposed. About $0.10 in total [LOW].
- Ferrite bead (120–220 Ω at 100 MHz, ≥ 2 A) in VBUS and a 100 nF capacitor at the fan connector. The charging cable and the fan leads are the antennas.
- Keep the boost converter's hot loop (output capacitor, synchronous FET, ground return) within a few millimetres. A 4-layer board with a solid ground plane costs about $0.30 more at this size and removes most of the risk [LOW].
- No radio in the first product. That keeps the US requirement to an unintentional-radiator declaration.

### 5.14 Conformal coating and sealing for a greasy, humid environment

Failure mechanism: condensed steam plus grease film plus a permanently live 4 V battery net gives electrochemical migration and dendrites between closely spaced pads.

| Coating | Strengths | Weaknesses | Thickness (IPC range) | Use here |
|---|---|---|---|---|
| Acrylic | Easy to apply and rework | Softens above about 100–125 °C; attacked by solvents and cleaning sprays | 30–130 µm [MED] | Prototype and pilot (spray can, about $20) |
| Silicone | −55 to 200 °C, flexible, good in humidity | Thicker; can swell slightly in oils | 50–210 µm [MED] | Good production choice |
| Urethane | Best resistance to oils and solvents | Hard to rework | 30–130 µm [MED] | Good production choice |
| UV-cure hybrids with tracer | Fast, inspectable under UV | Shadowed areas need a secondary cure | 30–130 µm | Volume production |
| Parylene or plasma nano-coating | Best coverage | Batch process, cost | 10–50 µm | Not needed |

Rules: wash the board before coating; mask the USB-C receptacle, button, connectors, test pads and LED faces; ENIG finish; tented or plugged vias; no electrolytic capacitors; X7R ceramics rated 10–16 V on the 5 V rail (a 22 µF, 6.3 V part keeps only 30–40% of its value at 5 V [MED]); inductors rated 125 °C. Cost about $0.20–0.60 per board at 1k [LOW].

The first defence is still the enclosure: an O-ring-sealed bay, a grommet or potting where the fan harness passes down the neck, an ePTFE vent membrane ($0.15–0.40 [LOW]), and a sealed USB-C receptacle. Design so that one accidental dishwasher cycle (65–75 °C for 1–2 h) leaves the unit safe even if not functional. UN 38.3 test T2 holds the cell type at 72 °C for at least 6 hours, ten times over, which brackets a dishwasher cycle.

### 5.15 Light-pipe halo ring

**Power needed** [CALC]: a ring Ø62 mm × 3 mm visible width is 5.8 × 10⁻⁴ m². For a luminance of 300 cd/m² (clearly visible in a bright kitchen) it must emit π × 300 × 5.8 × 10⁻⁴ = 0.55 lm. At 10–20% optical efficiency the LEDs must produce 2.8–5.5 lm, which is 25–50 mW of white LED power. Even at twice the luminance the halo costs 50–100 mW, 1–3% of fan power.

**Uniformity rule:** LED pitch should be no more than 1–1.5 times the mixing distance between the LED and the visible surface [MED]. Around a Ø62 mm ring, 12 LEDs are 16 mm apart, so 11–16 mm of mixing distance is needed. Three ways to get it:

1. **Tall light pipe (recommended).** Top-firing LEDs on the PCB under an annular polycarbonate pipe that runs 15–20 mm up the knob wall and ends as a 1.5–2 mm glowing line at the knob's top edge. 12 LEDs at Ø74 mm are 19 mm apart against a 20 mm pipe: ratio 1.0. Lightly texture the exit face.
2. **Indirect cavity.** Side-firing LEDs aimed into a white cavity behind an opal ring. Very even, 10–20% efficient, which is still only 50 mW.
3. **Tangential launch.** 2–4 LEDs fire along the ring with graded extraction features. Fewest LEDs, hardest to tune.

**Material:** polycarbonate (heat deflection about 125–135 °C) rather than acrylic (about 90–100 °C) [MED]. Opal or diffusion grade, or clear with a textured exit.

**Position.** In the silhouette study the halo is a Ø62 mm ring under a Ø76 mm knob, 8 mm below the knob's underside. From above, the knob hides it once the viewing angle exceeds atan(8/7) = 49° above horizontal [CALC]. A standing cook looks down at 45–60°. Move the halo to the knob's top edge (option 1 above) or to the shoulder of the module body.

**Electrical.** Four white segments of two or three LEDs each (so the ring doubles as a four-step battery and filter gauge) plus one amber group. Each LED has its own resistor: 330 Ω gives 2.7 mA at 3.7 V and 4.2 mA at 4.2 V [CALC]; the firmware trims brightness against the measured rail voltage. LED anodes go to the system rail and cathodes to PWM-capable MCU pins. Because the MCU runs from the same rail, a pin driven high leaves no voltage across its LED, so there is no ghost glow when the rail rises to 5 V on USB and no high-side switch is needed.

Addressable LEDs (WS2812 or SK6812) are fine for the prototype but not for production: 0.3–1 mA each when dark, data-level problems when their supply is above the MCU's, and an 85 °C rating [MED].

---

## 6. Production design (architecture A)

### 6.1 Block diagram

```
                      5.1k   5.1k
 USB-C J1 ── CC1 ─────┴── CC2 ─┴──(100k + 100k)── CC_SENSE ─────────────────────────┐
    │                                                                               │
   VBUS ─ FB1 ─┬─ U1  BQ24075 / BQ24079 ── VSYS ─┬─ U2 TPS61022 ── +5V_FAN ─ J2 ─ FAN (5 V, 4-wire)
             TVS      power-path charger         │   5 V sync boost, EN        │ PWM ◄─ Q1 ◄──┐
           22-24 V    TS ◄ NTC_CHG (on PCB)      │                             │ FG ──────────┤
                      │BAT                       ├─ 10R/4.7uF ─ VDD ─ U3 MCU ──┘ I_FAN ◄ U5 ◄ 20 mOhm
                     F1 5 A chip fuse            │              ATtiny3217 ◄────────────────────┘
                      │                          └─ halo LEDs (4 white segments + amber)
        J3 ─ PACK: 18650 + protection (>= 5 A) + 10k NTC (+ 72-77 C cut-off)
             NTC ──────────────────────────────────────────► MCU      NTC_EXH (J4) ─► MCU
                                                    button, dock Hall switch ─► MCU
```

### 6.2 Blocks, parts and values

| Ref | Part | Connections and values | Conf. |
|---|---|---|---|
| J1 | USB-C receptacle, 16-pin USB 2.0 type, sealed if possible | VBUS → FB1. CC1 → 5.1 kΩ → GND. CC2 → 5.1 kΩ → GND. CC1 and CC2 each → 100 kΩ → CC_SENSE (10 nF) → MCU ADC. D+, D−, SBU open. Shell → GND through 1 MΩ ∥ 10 nF. | [HIGH] for the CC scheme |
| FB1, D1–D3 | Ferrite bead 120–220 Ω, ≥ 2 A. TVS with 22–24 V stand-off on VBUS. 5 V low-capacitance ESD diode on each CC line. | | [MED] |
| U1 | TI BQ24075 (4.2 V) or BQ24079 (4.1 V), QFN-16 | **IN** ← filtered VBUS, 1 µF 50 V. **OUT** → VSYS, 10 µF + 22 µF. **BAT** → F1 → pack, 4.7 µF. **ISET** 1.13 kΩ (≈ 0.8 A) or 887 Ω (≈ 1.0 A), from I = 890 / R. **ILIM** 3.09 kΩ to GND (≈ 0.5 A, from I = 1550 / R) with 1.91 kΩ switched in parallel by an MCU open-drain pin (≈ 1.3 A). **EN2** high, **EN1** low (resistor-programmed input limit). **CE** ← MCU, 100 kΩ pull-down, so a hung MCU cannot hold the charger off or on by a floating pin. **TS** ← 10 kΩ NTC on the PCB under the cell. **TMR** 56 kΩ (about 7.5 h). **CHG** (open drain) → MCU, 100 kΩ pull-up. **SYSOFF** 1 MΩ pull-up to BAT, pulled low by Q4. | Pin functions [MED]; constants 890 and 1550 [MED]; timer value [LOW] |
| Q4 | 2N7002 | Drain → SYSOFF. Gate ← MCU SYS_ON with 100 kΩ pull-down. With the MCU unpowered the battery stays disconnected (ship mode). A direct MCU pin would not work here: its protection diode would clamp SYSOFF low. **[corrected by auditor]** Two problems: the 100 kΩ pull-down draws about 40 µA for as long as SYS_ON is high (that is, always on battery); and any MCU reset (watchdog, brown-out) tri-states SYS_ON, Q4 turns off within microseconds, SYSOFF goes high, the battery is disconnected and the unit latches dead until USB is plugged in, possibly with the fan stopping on a hot pan. Hold the gate through a reset: e.g. 4.7 MΩ pull-down plus 0.47–1 µF gate capacitor (τ of a few seconds), driven from SYS_ON through a small series resistor. Verify on the first boards. | [MED] |
| F1 | 5 A fast chip fuse, 1206 | Between pack + and U1 BAT | [HIGH] |
| J3 | 3-pin pack connector, ≥ 3 A per contact, keyed, latching | Pack +, pack NTC, pack − | |
| U2 | TI TPS61022 (alternate MPS MP3423) | **VIN** ← VSYS, 22 µF. **L1** 1 µH, saturation ≥ 6–9 A, ≤ 15 mΩ, about 5 × 5 × 3 mm. **VOUT** → +5V_FAN, 3 × 22 µF 10 V X7R. **FB** 732 kΩ / 100 kΩ (5.0 V at a 0.6 V reference). **EN** ← MCU, 100 kΩ pull-down. **MODE** strapped for automatic light-load mode. | Reference value [MED]; MODE polarity [LOW] |
| U3 | Microchip ATtiny3217, QFN-24 | VDD ← VSYS through 10 Ω, with 4.7 µF + 100 nF. No separate regulator: the part runs from 1.8 to 5.5 V and its pins then swing to the LED supply. Run at 8–10 MHz (allowed down to 2.7 V). Brown-out detector at 2.6 V. Watchdog on. VDD is measured against the internal reference, with a one-point calibration at factory test. | [MED] |
| Q1 | 2N7002 | Gate ← MCU (100 Ω series, 100 kΩ pull-down). Drain → fan PWM wire. Open-drain, 25 kHz. If the MCU is in reset the fan sees a released PWM wire, which means full speed whenever the rail is on. | [HIGH] |
| J2 | Fan connector, 4-pin, ≥ 2 A per contact | 1: +5V_FAN. 2: fan return → 20 mΩ shunt → GND. 3: tach, 10 kΩ pull-up to VDD, then 1 kΩ series and 1 nF to the MCU. 4: PWM. 100 nF + 10 µF across pins 1–2. | [HIGH] |
| U5 | Current-sense amplifier, gain 50 (TI INA180A2 class, or an op-amp with 51 kΩ / 1 kΩ) | Across the shunt. Output → MCU ADC. 1.6 A reads 1.6 V. **[corrected by auditor]** Supply U5 from +5V_FAN, not VDD: its quiescent current (roughly 200–260 µA for INA180 class [MED]) would otherwise dominate sleep current. | [MED] |
| J4 | Exhaust NTC, 2-pin | 3.3 kΩ 1% from NTC_PWR, 100 nF, → MCU ADC | [HIGH] |
| Pack NTC | via J3 | 10 kΩ 1% from NTC_PWR, 100 nF, → MCU ADC | [HIGH] |
| NTC_PWR | MCU pin | Powers both dividers only while sampling | |
| U6 | Micropower omnipolar Hall switch, 1.65–5.5 V | Output → MCU (wake on change). Magnet in the lid collar. | [MED] |
| Halo | 8–12 white LEDs in four segments, 330 Ω each; 4 amber LEDs, 470 Ω each | Anodes to VSYS. Cathodes to five PWM-capable MCU pins (amber through a 2N7002 if more than 15 mA). | [CALC] |
| SW1 | Sealed tact switch | → MCU, internal pull-up, 100 nF, ESD diode | |
| Test pads | | UPDI, serial TX, VDD, GND, VSYS, +5V_FAN, BAT | |
| Optional | Piezo sounder on the spare pin | Audible "too hot" and "filter" alerts | |

### 6.3 Net list

| Net | Nodes |
|---|---|
| VBUS | J1 VBUS pins; FB1 |
| VBUS_F | FB1; D1 (TVS); 1 µF 50 V; U1 IN |
| CC1, CC2 | J1 CC pins; 5.1 kΩ to GND each; ESD diode each; 100 kΩ each to CC_SENSE |
| CC_SENSE | the two 100 kΩ resistors; 10 nF; U3 ADC |
| VSYS | U1 OUT; 10 µF + 22 µF; U2 VIN; L1; LED anodes (through their resistors); 10 Ω to VDD |
| VDD | 10 Ω; 4.7 µF + 100 nF; U3 VDD; U6 supply; all logic pull-ups ([corrected by auditor]: U5 supply moved to +5V_FAN) |
| BAT | U1 BAT; 4.7 µF; F1; 1 MΩ to SYSOFF |
| PACK+ | F1; J3 pin 1 |
| PACK_NTC | J3 pin 2; 10 kΩ to NTC_PWR; 100 nF; U3 ADC |
| GND | J3 pin 3; all returns; single star point at U2 |
| SW | U2 SW; L1 |
| +5V_FAN | U2 VOUT; 3 × 22 µF; feedback divider top; J2 pin 1 |
| FB | 732 kΩ / 100 kΩ junction; U2 FB |
| FAN_RTN | J2 pin 2; 20 mΩ shunt to GND; U5 input |
| I_FAN | U5 output; 1 kΩ + 100 nF; U3 ADC |
| FAN_PWM | J2 pin 4; Q1 drain |
| FAN_PWM_N | U3 timer pin; 100 Ω; Q1 gate; 100 kΩ to GND |
| FAN_FG | J2 pin 3; 10 kΩ to VDD; 1 kΩ; 1 nF; U3 capture input |
| BOOST_EN | U3; U2 EN; 100 kΩ to GND |
| CHG_CE | U3; U1 CE; 100 kΩ to GND |
| CHG_STAT | U1 CHG; 100 kΩ to VDD; U3 |
| ILIM | U1 ILIM; 3.09 kΩ to GND; 1.91 kΩ to ILIM_HI |
| ILIM_HI | U3 pin, driven low or left floating |
| ISET | U1 ISET; 1.13 kΩ to GND |
| TS | U1 TS; on-board 10 kΩ NTC to GND |
| SYSOFF | U1 SYSOFF; 1 MΩ to BAT; Q4 drain |
| SYS_ON | U3; Q4 gate; 100 kΩ to GND |
| NTC_PWR | U3; top of the 10 kΩ and 3.3 kΩ divider resistors |
| EXH_NTC | J4 pin 1; 3.3 kΩ to NTC_PWR; 100 nF; U3 ADC. J4 pin 2 to GND |
| DOCK | U6 output; U3 |
| BTN | SW1; 100 nF; ESD diode; U3 |
| SEG1–SEG4, AMBER | LED cathodes through their resistors; U3 PWM pins |
| UPDI, TX | test pads |

### 6.4 PCB size and layout

Footprint estimate including courtyards [CALC]: USB-C 72 mm², charger and passives 60, boost with inductor and capacitors 90, MCU 40, fuse 10, three small FETs 30, shunt and amplifier 25, pack connector 60, fan connector 50, NTC connector 30, tact switch 25, sixteen LEDs 96, Hall switch 9, test pads 40, about 55 passives 165, protection diodes 20. **Total about 820 mm² (8.2 cm²).** At 45–50% utilisation that needs about 17–18 cm².

**Recommendation: one round board, about Ø60–62 mm (28–30 cm²), 2 layers, 1.0 mm, ENIG, parts on one side except the button and LEDs.** A 4-layer build is optional. Indicative price $0.35–0.70 at 1k [LOW].

Layout concept that keeps the knob short:

- The PCB sits at the top of the knob, directly under the cap. The tact switch is in the centre of the top side, so the whole cap can act as the button. The LEDs are on the top side at the rim, under the light pipe.
- The cell lies directly under the PCB across its centre. No bottom-side parts are placed in that 20 × 70 mm strip.
- All tall parts (USB-C receptacle, connectors, inductor) hang from the bottom side in the two D-shaped areas either side of the cell. On a Ø62 mm board each is about 21 mm deep and 59 mm long, about 9 cm² [CALC], with 18 mm of height available. The bottom-side parts need about 7 cm² of the 18 cm² on offer.
- The boost converter goes at the edge farthest from the cell, with copper to spread its heat towards the cap.
- The fan harness (5 V, return, PWM, tach, two NTC wires, six conductors) goes down the neck through a sealed grommet. Because the fan and electronics are one twist-off unit, this harness is permanent. There are no power contacts to get greasy. Keep the wires thin, 24–26 AWG for the two power conductors and 28–30 AWG for signals: the thermal report (K09) notes that two 22 AWG copper wires conduct as much heat up the neck as its plastic wall.
- The electronics alone would fit a 30 × 45 mm double-sided board, which is what the cost report (K12) assumes. The round board is chosen so the halo LEDs, the button and the USB-C receptacle share one board with no flex or daughter board. The cost difference is about $0.15–0.25 [LOW].

### 6.5 MCU pin budget (ATtiny3217, 22 pins including UPDI)

| # | Signal | Type | Note |
|---|---|---|---|
| 1 | UPDI | programming | dedicated |
| 2 | BTN | input, wake on low | |
| 3 | DOCK | input, wake on change | Hall switch |
| 4 | CHG_STAT | input, wake on low | charging in progress |
| 5 | CHG_CE | output | high = inhibit charge |
| 6 | ILIM_HI | open-drain output | low = 1.3 A input limit |
| 7 | SYS_ON | output | high = battery connected to the system rail |
| 8 | BOOST_EN | output | fan rail |
| 9 | FAN_PWM_N | timer output, 25 kHz | inverted by Q1 |
| 10 | FAN_FG | timer capture | 2 pulses per revolution |
| 11 | NTC_CELL | ADC | |
| 12 | NTC_EXH | ADC | |
| 13 | I_FAN | ADC | |
| 14 | CC_SENSE | ADC | source capability |
| 15 | NTC_PWR | output | divider power |
| 16–19 | SEG1–SEG4 | PWM outputs | white halo segments |
| 20 | AMBER | PWM output | |
| 21 | TX | serial out | factory test and logging |
| 22 | spare | | sounder, or the charger's power-good output |

USB presence is detected without a pin: VDD reads about 4.9–5.5 V on USB and no more than 4.2 V on battery. The 8-second wake catches a plug-in even when the charger does not start (cell full or too warm).

The fit is exact, and the pin-to-peripheral assignment has to be fixed at layout (timer outputs, ADC inputs and wake-capable pins are not interchangeable). If the design grows, move to a 28- or 32-pin part rather than multiplexing.

### 6.6 Firmware state machine

**States**

| State | Fan | Halo | Entered when | Left when |
|---|---|---|---|---|
| SHIP | off; battery disconnected from the system rail | dark | factory; or resting cell voltage below 3.0 V | USB is plugged in |
| SLEEP | off | dark | default idle | button; dock change; USB; exhaust NTC above 42 °C or rising fast while docked (auto-wake) |
| AUTO | Normal for the first 60 s, then Low / Normal / High from the exhaust NTC | steady white, brightness by level | button press, or auto-wake | button (→ BOOST); long press (→ RUN_ON); exhaust below 35 °C for 3 min (→ RUN_ON) |
| BOOST | maximum allowed (see derating) | white with slow pulse, or amber-white | button from AUTO | button, or 10 min timeout (→ AUTO) |
| RUN_ON | Low | slow breathing | end of AUTO or BOOST | exhaust below 40 °C after at least 60 s; or 5 min (10 min if still above 55 °C) |
| PROTECT | minimum speed | dim amber | auto-wake when the user-visible battery is "empty" | exhaust below 45 °C; or loaded cell voltage below 3.0 V |
| CHARGING | off unless the user presses the button (then AUTO, powered through the power path) | segments fill; breathing | USB present and cell 5–43 °C | full (segments steady, then dark after 1 min); USB removed |
| CHARGE_WAIT | off | amber slow pulse | USB present, cell outside 5–43 °C | cell back in range (→ CHARGING) |
| FAULT | per fault | red or amber code | see table | cause cleared and button pressed, or automatically for temperature faults |

**Faults**

| Fault | Detection | Response |
|---|---|---|
| Fan stall | no tach for 3 s above 30% duty | rail off, three retries at 5 s intervals, then latch; halo code |
| Cell hot | cell NTC ≥ 60 °C (stage 1) and ≥ 70 °C (stage 2) | stage 1: minimum speed only if the cell is rated to 75 °C, otherwise stop; stage 2: stop; halo code; clears below 50 °C |
| Exhaust hot | exhaust NTC ≥ 80 °C for 60 s at maximum flow | keep running at maximum; alarm |
| Sensor | NTC reads open or shorted | fan allowed at Normal only; no charging; halo code |
| Low battery | loaded voltage below 3.1 V for 5 s | RUN_ON skipped; SLEEP; "empty" shown |
| Charger | charging longer than the safety timer, or status inconsistent | inhibit charge; halo code |
| Blocked filter | cold-start speed or current outside the stored window | amber reminder; fan continues |

**Control rules**

- **Auto speed:** below 45 °C exhaust → Low; 45–60 °C → Normal; above 60 °C → High; 3 K hysteresis, 30 s minimum dwell, speed changes limited to about 5% per second so they are not heard as steps. Regulate on tach speed, not duty, so flow does not drift with battery voltage.
- **Derating against loaded cell voltage:** above 3.5 V → up to 8 W; 3.3–3.5 V → 5 W; 3.1–3.3 V → 3.5 W; below 3.1 V → protective minimum only.
- **Battery gauge:** from the resting voltage after 30 s with the fan off. Four segments at about 3.95 / 3.75 / 3.60 V; user-visible "empty" at 3.45 V; the remainder is the protective reserve.
- **Filter counter:** weighted fan-hours (Low 0.6, Normal 1.0, High and Boost 1.5 per hour), stored in EEPROM every 6 minutes of running with wear levelling across 16 slots. Reminder at about 12 weighted hours, a placeholder until filter-loading tests set the real figure. Reset by a 5-second press with the puck undocked.
- **Charge policy:** charge only between 5 and 43 °C cell temperature; stop at 4.10 V; input limit 0.5 A or 1.3 A from CC_SENSE.
- **Housekeeping:** watchdog reset returns to SLEEP with the rail off ([corrected by auditor]: only if Q4's gate is held through the reset, see Section 6.2; with the drawn 100 kΩ pull-down a reset disconnects the battery and the unit stays dead until USB is plugged in). Factory test mode on the serial pad runs an LED sweep, a fan ramp with speed check, NTC plausibility, the VDD calibration and a charger check, and prints a pass/fail line.

### 6.7 Single-fault review

| Fault | What stops it becoming a hazard |
|---|---|
| Charger pass element fails short (5 V onto the cell) | Pack protection opens at 4.25–4.30 V |
| MCU hangs with the fan on | Watchdog. If that fails too, the fan runs until the pack's under-voltage cut-off: a flat pack, not a hazard |
| MCU hangs while charging | Charger's own NTC window, safety timer and termination still operate |
| MCU never starts (unprogrammed or failed) | SYSOFF stays high: the battery stays disconnected and is not charged. A dead unit, not a hazard. |
| Cell NTC wire open | Reads cold: charging inhibited by firmware; the charger's separate on-board NTC still guards the hot side |
| Boost FET or inductor short | Pack short-circuit protection, then F1 |
| Fan lead pinched | Boost current limit and short-circuit protection |
| 20 V on VBUS from a faulty source | Charger input rated 28 V with a 6.6 V cut-off; TVS chosen not to conduct at 20 V |
| Water or grease bridging pads | Sealed bay, vent membrane, conformal coat; pack protection as last resort |
| Fan off on a hot pan (flat battery, fault, or user choice) | Auto-wake and reserve; pack thermal cut-off; certified cell tolerates far more than the predicted 55–79 °C |
| Deep discharge on the shelf | Sleep ≤ 15 µA; ship mode; pack under-voltage cut-off |
| Dishwasher cycle by mistake | Sealed bay; no charging path; cell type-tested at 72 °C for 6 h, ten cycles, in UN 38.3 T2 |

---

## 7. Electronics BOM cost at 1,000 units

All prices [LOW] to [MED]. They are budgeting ranges, not quotes.

### 7.1 Architecture A (recommended for pilot and first production)

| Item | Low | Typical | High |
|---|---|---|---|
| PCB, 2-layer, about Ø62 mm, ENIG | 0.35 | 0.50 | 0.70 |
| U1 power-path linear charger (BQ24075/79 class) | 1.00 | 1.30 | 1.70 |
| U2 5 V synchronous boost with load disconnect (TPS61022 class) | 0.65 | 0.85 | 1.10 |
| L1 1 µH shielded, ≥ 6 A | 0.10 | 0.16 | 0.25 |
| U3 MCU, ATtiny3217 | 0.80 | 0.95 | 1.15 |
| J1 USB-C receptacle, standard | 0.10 | 0.18 | 0.30 |
| TVS, ESD diodes, ferrite bead | 0.06 | 0.12 | 0.20 |
| F1 chip fuse | 0.03 | 0.06 | 0.10 |
| Small FETs (3 × 2N7002) | 0.03 | 0.06 | 0.10 |
| Fan current sense (shunt + amplifier) | 0.06 | 0.15 | 0.30 |
| LEDs, 12 white + 4 amber | 0.12 | 0.22 | 0.40 |
| Ceramic capacitors and resistors, about 55 | 0.15 | 0.25 | 0.40 |
| Sealed tact switch | 0.08 | 0.15 | 0.30 |
| On-board NTC | 0.02 | 0.03 | 0.05 |
| Exhaust NTC probe on leads | 0.12 | 0.25 | 0.40 |
| Hall switch | 0.06 | 0.12 | 0.25 |
| Connectors (pack, fan, NTC) | 0.10 | 0.18 | 0.30 |
| Assembly, inspection, programming, functional test | 0.90 | 1.30 | 2.00 |
| Conformal coating and inspection | 0.20 | 0.35 | 0.60 |
| **Electronics, excluding pack and fan** | **4.93** | **7.18** | **10.60** |
| 1S 18650 pack with protection, NTC, leads, certified: Korean/Japanese cell | 3.20 | 4.20 | 5.50 |
| Same, Chinese tier-1 cell | 2.20 | 2.90 | 3.60 |
| **Electronics + pack (Korean/Japanese cell)** | **8.13** | **11.38** | **16.10** |
| **Electronics + pack (Chinese tier-1 cell)** | **7.13** | **10.08** | **14.20** |

Adders: waterproof USB-C receptacle about +$0.50; pack thermal cut-off about +$0.30–0.50 (recommended, see Section 3.4); sounder about +$0.12; 1 m USB-C cable in the box about $0.45–0.90 (packaging budget). The moulded light pipe ($0.15–0.30) belongs to the mechanical BOM.

### 7.2 Cost-down paths

| Variant | Change | Typical electronics cost | With Chinese tier-1 pack |
|---|---|---|---|
| A-lite | Same topology. Lower-cost linear charger with a discrete power path (−$0.80), a 32-pin $0.20–0.50 MCU (−$0.60), a lower-cost synchronous boost (−$0.25). | about $5.5 | about $8.4 |
| B | Power-bank SoC (IP5306 class) replaces charger and boost; $0.15–0.30 MCU; input P-MOSFET so the MCU can inhibit charging; built by a contract manufacturer at 5k+. | about $3.2 (range $1.9–5.1) | about $6.1 |

Architecture B, line by line (typical): PCB 0.38; SoC 0.22; inductor 0.10; MCU 0.20; USB-C 0.12; input P-MOSFET and protection diodes 0.10; fuse 0.05; small FETs 0.04; current sense using the MCU's own op-amp 0.04; LEDs 0.16; passives 0.18; tact switch 0.08; NTCs 0.20; Hall switch 0.06; connectors 0.12; assembly and test 0.85; coating 0.25.

**Recommendation.** Build the pilot (25–300 units) on architecture A: the premium of about $1.70 per unit over A-lite, or about $4 over B, comes to a few hundred dollars across the pilot and buys documented parts, charging that runs under the charger's own hardware control, and firmware the founder can maintain. Move to A-lite for the first 1k–3k production run. Consider B only with a contract manufacturer who has shipped that SoC in volume, and only after the charge-inhibit and sleep-current behaviour has been proven on samples.

Cross-check: the cost report (K12) carries $3.60 (range $2.60–5.50) for the assembled, coated and tested board at 1k with Chinese-sourced parts, and $2.70 (range $1.70–4.30) for the cell with contacts and thermal cut-off. That sits between architecture B and A-lite here. K12 also notes that Western-brand power and MCU parts through distributors roughly double the component cost, which is the gap to architecture A.

For context: at an $79–89 retail price a landed cost of goods of roughly $20–29 is the usual range. Electronics plus pack at $8–11 is therefore the largest single block in the product, before the fan. It deserves the cost-down plan above.

---

## 8. Hand-built prototype

### 8.1 Build it in three stages

| Stage | What | Why |
|---|---|---|
| **A. Tethered power pod** | All electronics and the cell sit in a small box on the counter, joined to the fan and sensors on the lid by a 300–500 mm silicone-wire umbilical. A **dummy cell** (a dead 18650 or an 18 × 65 mm aluminium slug with an NTC taped on) sits where the real cell will go. | Lets the airflow, filter, noise and thermal work proceed with no live lithium on the stove. Produces the temperature map that decides the cell and the knob design. |
| **B. Instrumented integrated build** | Cell and electronics move into the printed knob. Cell temperature logged on every cook. | Confirms stage A's thermal predictions with real self-heating. |
| **C. Appearance prototype** | Same electronics tidied onto one small board; halo and button in their final positions. | For photographs, user trials and the pilot PCB specification. |

Do not skip stage A. The live-cell limits are: abort a cook if the cell NTC reads 55 °C; never run a live cell in the fan-off abuse test until the dummy-cell result is below 75 °C.

### 8.2 Shopping list

Prices are typical US one-off prices [MED] unless tagged. Product numbers are recalled, not checked [MED]/[LOW].

| ID | Item | What to look for | Qty | About |
|---|---|---|---|---|
| P1 | **Cells** | Protected, button-top 18650 built on a Samsung 35E, Samsung 30Q or LG MJ1, from a battery specialist retailer. Not marketplace no-name cells. | 2 | $8–12 each |
| P1-alt | Pre-wired cell | Adafruit 2,200 mAh cylindrical cell with protection and a JST-PH lead (product 1781). No holder, no soldering near a cell. Keep it under 2 A. | 1 | about $10 |
| P2 | **Holder** | Single 18650 holder with solder tags or heavy leads that takes 68–70 mm protected cells. Note that the Keystone 1042/1043 holders fit 65 mm unprotected cells only [MED]. | 2 | $1–4 each |
| P3 | **Fuse** | In-line ATM mini-blade fuse holder on a 16 AWG pigtail, with 3 A, 4 A and 5 A fuses (violet, pink, tan) | 2 holders + assortment | about $14 |
| P4 | **Charger and power path** | Adafruit "Universal USB / DC / Solar Lithium Ion/Polymer Charger – bq24074" with USB-C (product 4755). Same chip family as the production design. | 1 | about $15 |
| P4-alt | Cheap charger | TP4056 USB-C module **with protection** (six pads: B+, B−, OUT+, OUT−, and input). No power path, no NTC, 1 A fixed, protection trips near 3 A. Some cheap USB-C modules omit the two CC resistors and then charge only from an A-to-C cable [MED]. | pack of 5–10 | $6–9 |
| P4-alt2 | All-in-one | IP5306-class "5 V 2 A power-bank module" with USB-C input and a KEY pad. Charger, 5 V boost and four gauge LEDs on one board. No NTC; turns itself off below about 50 mA load. | pack of 5 | $9–12 |
| P5 | **5 V rail** | Adafruit MiniBoost 5 V @ 1 A – TPS61023 (product 4654), has an enable pin with true disconnect: good to about 5 W. For 8 W use a Pololu 5 V step-up regulator rated for ≥ 3.5 A input (U3V40F5 or U3V70F5 class) [LOW on exact names]. | 1 | $4–5; Pololu $8–18 |
| P6 | **12 V or variable rail** | MT3608 adjustable boost modules (blue board, multi-turn trimmer): fine to 4–5 W at 12 V. For more, a Pololu adjustable 4–12 V step-up (U3V50ALV class) or fixed 12 V (U3V40F12 / U3V70F12 class) [LOW on exact names]. **Do not buy XL6009 modules: they need at least 5 V in.** | 10-pack; or 1 | $7–9; Pololu $8–18 |
| P7 | **Controller** | Raspberry Pi Pico H for the bench; Seeed XIAO RP2040 for the in-knob build | 2 + 1 | $5 each; about $5.40 |
| P7-alt | No-code speed control | For a 4-wire fan: a stand-alone PWM fan controller with a knob (Noctua NA-FC1 class) [MED]. For a 2-wire fan: the boost module's own trimmer, or a 100 kΩ panel potentiometer wired in its place. Do not use generic "DC motor PWM speed controller" boards on a brushless fan: they chop the supply (Section 5.7). | 1 | about $20–22 |
| P8 | **Fan power meter** | INA219 breakout, 0.1 Ω shunt, I²C (Adafruit 904 or generic) | 1–2 | about $10 |
| P9 | **Temperature sensors** | 10 kΩ B3950 epoxy-bead NTC probes on leads; 100 kΩ B3950 glass-bead NTCs (3D-printer type) for anything that may exceed 105 °C | 10 + 5 | about $16 |
| P10 | **Transistors** | 2N7002 or BSS138 on SOT-23 adapter boards, or 2N3904 with a 4.7 kΩ base resistor (PWM wire); a logic-level N-MOSFET such as IRLB8721 or IRLZ44N (to switch a 2-wire fan's return); an AO3401-class P-MOSFET on an adapter (high-side rail switch). Avoid the common "IRF520 MOSFET module": it is not a logic-level part and does not switch properly from 3.3 V [HIGH]. | assortment | about $12 |
| P11 | **Halo mock-up** | NeoPixel ring, 12 LEDs (Adafruit 1643, 37 mm outside diameter) or 16 LEDs (1463, 44.5 mm), behind a printed white PETG or frosted acrylic ring | 1 | $7.50–10 |
| P12 | **Buttons and switch** | 12 or 16 mm stainless push-button with LED ring, **3–6 V LED version**, IP65: one momentary (read by the controller), one latching (as a master switch if wanted); a mini rocker switch rated ≥ 3 A | 2 + 1 | about $16 |
| P13 | **Wire** | Silicone-insulated stranded wire (rated 200 °C): 20 or 22 AWG for power, 26 AWG for signals. Not PVC. | 2 kits | about $26 |
| P14 | **Connectors** | Pre-crimped JST-XH pigtails (2-, 3-, 4-pin), XT30 pairs for the battery line, Dupont jumpers | sets | about $22 |
| P15 | **Sundries** | Perfboard, heat-shrink, Kapton tape, fish paper, 1N5817 Schottky diodes, 1% resistor kit, ceramic capacitor kit, 470 µF capacitors, acrylic conformal spray | | $35–55 |
| P16 | **Differential pressure sensor** | Sensirion SDP810-500Pa (I²C). The single most useful instrument for the filter and fan work. | 1 | $30–40 |
| P17 | **Safety and instruments, if not owned** | Lithium charging bag; USB-C in-line power meter; K-type thermocouple logger; multimeter; bench supply 0–30 V, 5 A with current limit; temperature-controlled soldering iron | | bag $8–10; USB meter $12–20; thermocouple logger $25–90; bench supply $50–60; iron $26–110 |

Totals [CALC]: about **$60** for the minimal set (one cell, holder, charger, one boost module, fuse, switch, wire); about **$270** for P1–P16 complete.

**Minimal one-evening build (no controller, no code).** Protected cell in a holder → 4 A fuse → charger board → latching ring-LED switch (carrying the load current, 3 A at most) → boost module → fan. With a 2-wire 12 V blower, the boost trimmer is the speed control: 5 V is slow, 12 V is full speed. With a 5 V 4-wire blower, use the 5 V boost and the stand-alone PWM controller. This is enough to answer "does it capture smoke at this flow, and how loud is it" before any firmware exists. Add the controller and instruments when numbers are needed.

**Connector polarity warning.** Adafruit boards and cells share one JST-PH polarity. Many marketplace lithium packs with the same connector are wired the other way round. Check with a multimeter before plugging anything in. [HIGH]

### 8.3 Wiring diagram (stage A or B, Raspberry Pi Pico)

```
 18650 (protected) ─(+)─ F1 4 A blade ─────────► BAT+ ┐
 in holder         ─(−)──────────────────────► BAT− ┤  P4 charger / power path ◄── USB-C
                                                    │  (NTC pads ◄ 10k NTC taped to cell)
                                          LOAD+ ◄───┘
                                            │
                                   SW1 rocker (master)
                                            │ VSYS
                    ┌───────────────────────┼────────────────────────────┐
                    │                       │                            │
              D1 1N5817                boost VIN                         │
                    │                 P5 (5 V) or P6 (12 V / variable)   │
             Pico VSYS (pin 39)        EN ◄── GP13                       │
                                       VOUT ─► INA219 VIN+ … VIN− ─► FAN +
 Pico GP15 ─100R─► 2N7002 gate ; drain ─────────────────────────────► FAN PWM
 Pico GP14 ◄─4.7k─┬──────────────────────────────────────────────── FAN TACH
        3V3 ─10k──┘
 Pico GP26 / GP27 / GP28 ◄─ NTC exhaust / cell / knob air (each: 10k to 3V3, NTC to GND, 100 nF)
 Pico GP4 (SDA), GP5 (SCL), 3V3, GND ─► INA219, SDP810
 Pico GP12 ◄─ button to GND          Pico GP16 ─330R─► NeoPixel DIN (ring fed from 3V3)
 All grounds to one star point at the boost input.
```

### 8.4 Wiring list, net by net

| Net | From → to | Wire | Connector | Notes |
|---|---|---|---|---|
| BAT+ | Cell holder + → F1 (within 50 mm of the cell) → charger BAT+ | 20 AWG red, ≤ 100 mm in total | XT30 or JST-XH 2-pin; solder to the charger's battery pads | The charger's on-board JST-PH is a 2 A connector. Use it only below 2 A. |
| BAT− | Cell holder − → charger BAT− | 20 AWG black | same connector | With a protected cell the protection is inside the cell wrap |
| VSYS | Charger LOAD+ → SW1 → boost VIN. Branch: → D1 anode; D1 cathode → Pico VSYS (pin 39) | 20–22 AWG to the boost; 26 AWG to the Pico | solder or screw terminal | D1 stops the laptop's USB 5 V back-feeding the charger when the Pico is plugged in for logging |
| GND | Charger LOAD− → boost GND (star point) → Pico GND, INA219, NTC returns, button, 2N7002 source | 20–22 AWG power, 26 AWG signal | | One star point |
| RAIL | Boost VOUT → INA219 VIN+; INA219 VIN− → fan + | 22 AWG | the fan's own connector or JST-XH 4-pin | 470 µF across the rail at the fan if the leads exceed 150 mm |
| FAN_RTN | Fan − → GND star point. For a **2-wire fan only**, through a logic-level N-MOSFET (gate from GP13 through 100 Ω, 100 kΩ gate to GND). | 22 AWG | | Never switch the ground of a 3- or 4-wire fan |
| FAN_PWM | GP15 → 100 Ω → 2N7002 gate (100 kΩ gate to GND); drain → fan PWM wire; source → GND | 26 AWG | | The transistor inverts; the firmware flag `PWM_INVERTED` handles it. RP2040 pins are not 5 V tolerant [HIGH], so do not connect the fan's PWM wire to the Pico directly. |
| FAN_TACH | Fan tach wire → node T. 10 kΩ from 3V3 to node T. 4.7 kΩ from node T to GP14. 1 nF from GP14 to GND. Optional Schottky from GP14 to 3V3. | 26 AWG | | Pull-up on the fan side of the series resistor |
| RAIL_EN | GP13 → boost EN (boards with true disconnect), 100 kΩ to GND | 26 AWG | | MT3608 modules have no enable pad. Use the 2-wire-fan MOSFET above, or a high-side P-MOSFET at the boost input (gate pulled up to VSYS by 100 kΩ and pulled down by a 2N7002 driven from GP13). |
| NTC_EXH, NTC_CELL, NTC_KNOB | Each NTC between its ADC pin (GP26, GP27, GP28) and AGND (pin 33). 10 kΩ 1% from 3V3 (pin 36) to each ADC pin. 100 nF from each ADC pin to GND. | 26 AWG twisted pair | JST-XH 2-pin | Cell NTC under Kapton at mid-length of the can. Exhaust NTC in free air in the outlet. |
| Charger NTC | A second 10 kΩ NTC taped to the cell → the charger board's thermistor pads, replacing the fixed resistor fitted there [MED: check the board] | 26 AWG | | Gives real hardware temperature qualification of charging |
| I²C | GP4 (SDA), GP5 (SCL), 3V3, GND → INA219 and SDP810 | 26 AWG, ≤ 300 mm | 4-pin | Pull-ups are on the INA219 breakout. Power the SDP810 from 3.3 V. |
| BTN | GP12 → button's normally-open contact → GND | 26 AWG | | Internal pull-up. Button's ring LED: from 3V3 through its own resistor. |
| HALO | GP16 → 330 Ω → ring DIN. Ring supply from 3V3 (pin 36), 100 µF across it. | 26 AWG | 3-pin | At 3.3 V supply and 3.3 V data the logic levels are always valid. Keep brightness low (≤ 100 mA). |
| VBAT sense | none on a Pico: GP29 reads VSYS/3 internally [HIGH] | | | On a XIAO, add 200 kΩ / 100 kΩ from VSYS to A3 so the same ×3 scaling applies |

XIAO RP2040 mapping for the in-knob build [MED]: A0 (GP26) exhaust NTC, A1 (GP27) cell NTC, A2 (GP28) knob NTC, A3 (GP29) battery divider, D4 / D5 (GP6 / GP7, I²C bus 1) sensors, D6 (GP0) fan PWM, D7 (GP1) tach, D8 (GP2) rail enable, D9 (GP4) button, D10 (GP3) halo. All eleven pads are used.

### 8.5 Build and soldering steps

1. **Bench-check every module alone** from a current-limited supply (3.7 V, 0.5 A limit) before any cell is connected. Set the charger's charge-current jumper to about 1 A and note its input-current setting [LOW on the board's defaults: read the product page].
2. **Set the boost output before the fan is connected.** Trimmer modules arrive at arbitrary voltages and often need ten or more turns before the output moves [HIGH]. Set 5.0 V or 12.0 V with a multimeter on the output.
3. **Build the small interface board on perfboard:** D1, the 2N7002 with its two resistors, the tach network, three NTC dividers with their capacitors, and headers for the Pico. This is the only real soldering: about 40 through-hole joints. Iron at about 330–350 °C for leaded solder, 3 seconds per joint, flux-cored 0.8 mm wire.
4. **Make the battery lead:** holder + → fuse holder → connector, and holder − → connector. Heat-shrink every joint. **Check polarity at the connector with a multimeter using a cell in the holder before it ever meets the charger.**
5. **Wire the power chain** (charger → switch → boost → INA219 → fan) and run it from the bench supply in place of the cell. Confirm the rail voltage, fan direction and current.
6. **Add the Pico**, load the test firmware (Appendix A), and confirm the CSV stream: temperatures near room temperature, tach reading, rail voltage and current.
7. **Insert the cell.** Plug in USB-C and watch the first charge: charge indicator on, cell no more than warm, indicator off within about 4–5 h. Do this on a tile or metal tray.
8. **Strain-relieve and insulate:** Kapton over the perfboard underside, a tie or adhesive anchor on every lead within 20 mm of its joint, nothing able to rub the cell wrap.
9. **Conformal-spray** the interface board (mask the headers) before the first steamy test.

Pilot and production units need no user soldering at all: the PCB arrives assembled, and assembly is three plug-in connectors (pack, fan, exhaust NTC).

### 8.6 Variable-voltage speed control by feedback injection

For a boost with feedback voltage V_fb, top resistor R1 (output to FB), bottom resistor R2 (FB to ground) and an injection resistor R3 from a control voltage V_c:

`V_out = V_fb + R1 × [ V_fb / R2 + (V_fb − V_c) / R3 ]`

Raising V_c lowers the output. The slope is −R1 / R3.

**Clean design for an MT3608 (V_fb = 0.6 V [MED])** [CALC]: R1 = 100 kΩ, R2 = 6.04 kΩ, R3 = 44.2 kΩ, split as 22.1 kΩ + 22.1 kΩ with 1 µF from the midpoint to ground (14 Hz corner). Result: 11.9 V at V_c = 0 V, 10.0 V at 0.83 V, 8.2 V at 1.65 V, 6.3 V at 2.48 V, 4.4 V at 3.3 V. If the control pin floats (controller in reset) the output is 10.5 V: the fan runs fast, which is the safe direction.

**No-rework method on a stock module:** solder one wire to the FB node (the junction of the trimmer and the fixed bottom resistor, commonly 2.2 kΩ [MED]). Connect two 8.2 kΩ resistors in series from a PWM pin to that wire, with 10 µF from their junction to ground. Hold the PWM pin at 0 V and turn the trimmer until the output is 12.0 V. Then sweep the PWM duty from 0 to 100% and record output voltage and fan speed at each step: with a 2.2 kΩ bottom resistor the range is about 12.0 V down to 4.6 V [CALC]. Use a PWM frequency of 20 kHz or more.

A boost converter cannot regulate below its input voltage. Below about 4.4 V the output simply follows the cell minus a diode drop.

### 8.7 Safety rules for the build

1. **Never solder to a bare cell.** Heat damages the seal and separator, and the positive cap sits a fraction of a millimetre from the negative can. Use a holder, a pre-wired cell, or cells with factory-welded tabs.
2. **Fuse within 50 mm of the cell's positive terminal**, before anything else. 4 A fast blade fuse for work up to 8 W; 3 A if testing stays at or below 5 W.
3. **Do not charge unattended.** Charge on a tile or metal tray, in a lithium charging bag if available, away from the stove, never on the lid while it is warm.
4. **Never charge a cell that is below 2.5 V, above 45 °C, dented, or has a damaged wrap.** Recycle it at a battery drop-off point.
5. **Abort a test if the cell reaches 55 °C; stop discharging at 60 °C.** The test firmware does the second automatically.
6. **Dummy cell first** in every new thermal situation, especially gas and fan-off tests.
7. **Silicone wire only** near the lid. PVC softens at 80–105 °C.
8. **Keep the cell wrap intact.** No sharp printed ribs, no screws that can reach the cell, Kapton or fish paper where anything touches it.
9. **Have a plan for a venting cell:** a metal pot with a lid is on hand in a kitchen. Move the item into it with tongs and outdoors if safe. Do not breathe the fumes; ventilate the room. Water in quantity is acceptable for lithium-ion.
10. **Protect the controller pin** from the fan's tach wire as shown, and never switch the ground of a fan that has a tach wire.

### 8.8 Bring-up and test firmware

Appendix A is a complete MicroPython program for the Pico (181 lines). Its logic was exercised on a desktop interpreter with the hardware modules stubbed out; it has not been run on a board. It:

- drives the fan PWM at 25 kHz and counts tach pulses by interrupt;
- reads three NTCs, the system voltage, fan rail voltage and current (INA219) and filter pressure drop (SDP810, if present);
- runs OFF → AUTO → BOOST → RUN_ON from one button, with exhaust-temperature bands, hysteresis and a 5%/s slew limit;
- enforces the safety cut-outs (cell 60 °C, low battery, stall, sensor fault) and forces full speed above 70 °C exhaust;
- runs a duty sweep (20 to 100% in 10% steps, 20 s each) if the button is held while the board starts, for mapping the fan;
- prints one CSV line per second for logging on a laptop.

Bring-up order: (1) fan disconnected, confirm the CSV stream; (2) fan connected, start with the button held to run the duty sweep and build the table of duty against speed, power and pressure drop; (3) set the three duty levels in `DUTY` to give 3, 5 and 7.5 L/s on the flow rig; (4) cook.

### 8.9 Electrical test matrix

| Test | Method | Pass or output |
|---|---|---|
| E1 Converter efficiency | Second INA219 on the boost input; sweep fan power 1–8 W at 4.1, 3.6 and 3.2 V (bench supply) | ≥ 90% for 5 V synchronous; record the 12 V figures |
| E2 Fan map | Duty against speed, power, pressure drop and flow | Operating table for the firmware |
| E3 Runtime | Full charge, constant 2 / 3.5 / 5 / 8 W to cut-off | Compare with Section 9 |
| E4 Thermal survey, dummy cell | Electric and gas; normal cook; boost cook; 40 min soak; **fan off for 40 min on boiling water and on a high gas flame** | Cell location ≤ 55 °C normal, ≤ 75 °C fan-off |
| E5 Thermal, live cell | Repeat the normal cases with the cell NTC logged | Matches E4 within about 5 K |
| E6 Charge profile | Log voltage, current and cell temperature for a full charge; try a charge start at 46 °C | Terminates; inhibits when warm; cell rise ≤ 10 K |
| E7 Sleep current | Micro-ammeter in the battery line, everything "off" | Prototype: record. Pilot board: ≤ 15 µA. |
| E8 Blocked-filter detection | Mask 0 / 25 / 50 / 75% of the filter face, cold and hot | Speed and current shift large enough to threshold |
| E9 Low-battery behaviour | Boost mode from 3.5 V down | No protection trip, clean derating |
| E10 Fault injection | Unplug each NTC in turn; at Low speed, stop the wheel with a soft plastic rod through the guard. Do not short-circuit anything on purpose: check fuse and protection ratings by inspection instead. | Each fault detected and handled |

### 8.10 Fit with the prototype fans in the fan report (K04)

| K04 prototype fan | Electrical | How to power and drive it |
|---|---|---|
| 97 × 33 mm high-static 12 V PWM blower, used outside the lid as a bench suction source | up to about 16 W | A 12 V, 3 A wall adapter or bench supply. Not from the cell. PWM and tach go to the Pico through the same 2N7002 and tach network; join the grounds. |
| 75 × 75 × 30 mm "HH" 12 V blower in the puck | 6–7 W at full speed | From the cell this needs a 12 V boost that accepts about 3 A in (Pololu class). An MT3608 module covers it only to about 4–5 W. Use the bench supply for first tests. |
| Printed backward-curved wheel on the hub motor of a 12 V 4-wire axial fan | about 6 W | Same as the 75 mm blower. Keeps PWM and tach. |
| Printed wheel on a small outrunner motor with a hobby speed controller | 2S–3S pack or a 12 V bench supply | Bench only. The throttle is a 50 Hz servo pulse of 1.0–2.0 ms from a Pico pin at 3.3 V: `PWM(Pin(n))`, `freq(50)`, then `duty_ns(1000000)` to `duty_ns(2000000)`. Hold 1.0 ms for 2 s to arm. Leave the speed controller's red (5 V) servo wire disconnected. Measure speed with an optical sensor. |
| Target production fan: 5 V, 4-wire, about 2.9 W at Normal and 6.9 W at Boost | ≤ 8 W | The 5 V rail of Section 6. |

The battery prototype cannot reach Boost flow with an off-the-shelf forward-curved blower (14–19 W by K04's figures). Do Boost-flow experiments on the bench supply and keep the cell for the Low and Normal work until a backward-curved wheel exists.

---

## 9. Runtime and cooks per charge

### 9.1 Assumptions

| Quantity | Value | Conf. |
|---|---|---|
| Usable energy to a 3.0 V loaded cut-off, cell current ≤ 1.5 A | 93% of nominal watt-hours (capacity × 3.6 V) | [MED] |
| Same at 2.5–3 A (8 W) | 88% of nominal | [MED] |
| Charging to 4.10 V instead of 4.20 V | 89% of the above | [MED] |
| Converter efficiency at 2 / 3.5 / 5 / 8 W, 5 V synchronous | 92 / 93 / 93 / 91% | [MED] |
| Converter efficiency, 12 V asynchronous | 84 / 84 / 82 / 78% | [MED]–[LOW] |
| Auxiliary load | 0.10 W | [CALC] |

`t = E_usable / (P_fan / η + P_aux)`

### 9.2 Runtime in hours, one 18650 [CALC]

| Cell and charge voltage | Usable energy (at 8 W) | Converter | 2 W | 3.5 W | 5 W | 8 W |
|---|---|---|---|---|---|---|
| 3,000 mAh, 4.20 V | 10.0 Wh (9.5) | 5 V synchronous | 4.4 | 2.6 | 1.8 | 1.07 |
| | | 12 V asynchronous | 4.1 | 2.35 | 1.6 | 0.92 |
| 3,000 mAh, 4.10 V | 8.9 Wh (8.5) | 5 V synchronous | 3.9 | 2.3 | 1.6 | 0.95 |
| | | 12 V asynchronous | 3.6 | 2.1 | 1.4 | 0.82 |
| 3,500 mAh, 4.20 V | 11.7 Wh (11.1) | 5 V synchronous | 5.2 | 3.0 | 2.1 | 1.25 |
| | | 12 V asynchronous | 4.7 | 2.75 | 1.9 | 1.07 |
| 3,500 mAh, 4.10 V | 10.4 Wh (9.9) | 5 V synchronous | 4.6 | 2.7 | 1.9 | 1.11 |
| | | 12 V asynchronous | 4.2 | 2.4 | 1.7 | 0.95 |
| | | Battery-direct drive (97%) | 4.8 | 2.8 | 2.0 | 1.18 |

The 12 V asynchronous route costs 10–15% of runtime. A battery-direct fan would add 4–6% over the 5 V route.

### 9.3 Cooks per charge, 5 V synchronous boost [CALC]

| Cook profile | Energy from the cell | 3.0 Ah at 4.20 V | 3.0 Ah at 4.10 V | 3.5 Ah at 4.20 V | 3.5 Ah at 4.10 V | 3.5 Ah at 4.10 V, aged to 80% |
|---|---|---|---|---|---|---|
| Weeknight sauté: 15 min Normal (3.5 W) + 3 min run-on (2 W) | 1.08 Wh | 9.3 | 8.3 | 10.9 | 9.7 | 7.7 |
| **Standard cook: 20 min Normal + 5 min run-on** | **1.48 Wh** | **6.8** | **6.1** | **7.9** | **7.1** | **5.7** |
| Heavy sear: 8 min Boost (8 W) + 12 min Normal + 5 min run-on | 2.12 Wh | 4.7 | 4.2 | 5.5 | 4.9 | 3.9 |
| Long simmer: 45 min Low (2 W) | 1.69 Wh | 6.0 | 5.3 | 6.9 | 6.2 | 4.9 |

With a 12 V asynchronous boost the energy per cook rises to 1.22 / 1.67 / 2.40 / 1.90 Wh, about 12% fewer cooks.

If the 15% protective reserve of Section 3.4 is held back from the user, multiply by 0.85: the recommended configuration (3.0–3.5 Ah, charged to 4.10 V) then gives **about 5–6 standard cooks the user can see**, with the reserve behind them.

**Claims to plan for:** "about 6 cooks per charge", "over 2 hours on Normal", "30 minutes of charging for one cook". All three must be re-stated from measured data.

**Cycle life.** One cook a day at about 6 cooks per charge is about 60 full cycles a year. A cell rated 300–500 cycles to 80% capacity [MED] is not cycle-limited here. Calendar ageing in a warm knob is the limiter, which is the argument for the 4.10 V charge limit and for a replaceable pack.

For comparison, the other cell options at 3.5 W [CALC]: 21700 (5.0 Ah) 4.3 h; LiFePO4 26650 2.7 h; 18500 1.7 h; 103450 prismatic or pouch 1.8 h; LiFePO4 18650 1.3 h; 4 × AA NiMH 2.2 h.

---

## 10. Regulatory and shipping aspects of the battery choice

This is a brief for the regulatory topic, not a compliance opinion.

### 10.1 Transport

| Point | Detail | Conf. |
|---|---|---|
| UN 38.3 | Every cell type and every battery (pack) type must have passed tests T1–T8, and the test summary must be available on request. Ask the pack supplier for the summary for the finished pack, not only for the bare cell. | [HIGH] |
| Single cell with a protection board | Under the UN definitions a single-cell battery is tested as a cell. Whether the added protection board triggers the overcharge test T7 for the pack should be confirmed with the pack house. | [MED] |
| Classification | UN3481 "lithium ion batteries contained in equipment" when the pack is installed in the puck; UN3481 "packed with equipment" if it ships in the box uninstalled; UN3480 when a pack ships alone. | [HIGH] |
| Size class | Cell ≤ 20 Wh and battery ≤ 100 Wh qualify for the reduced "small battery" provisions by air (Section II of the packing instructions) and by US ground (49 CFR 173.185(c)). One 18650 is 10.8–12.6 Wh. | [HIGH] |
| Marking by air | For batteries contained in equipment, the lithium battery mark is not required on packages holding no more than 4 cells or 2 batteries when there are no more than 2 such packages in the consignment. | [MED] |
| State of charge | 30% limit is mandatory for cells and batteries shipped alone, and from 1 January 2026 for those packed with equipment above 2.7 Wh; recommended for those contained in equipment. Ship at ≤ 30% in every case. | [MED] |
| Postal | US domestic mail accepts lithium-ion installed in equipment within count and watt-hour limits; packs shipped alone are surface-only. | [MED] |
| Spare packs and a spare "power knob" | A battery module shipped alone is a battery (UN3480) even if it contains electronics. Carriers treat power banks this way. Selling spares by ground in the US is manageable; international air is restrictive. | [HIGH] for power banks; [MED] for how a knob would be classed |

### 10.2 EU Battery Regulation (EU) 2023/1542

| Point | Detail | Conf. |
|---|---|---|
| Removability | From 18 February 2027, portable batteries built into products must be readily removable and replaceable by the end user at any time in the product's life. | [HIGH] on the rule; [MED] on the exact date |
| What "readily removable" means | Removable with commercially available tools; no specialised or proprietary tools unless supplied free with the product; no heat; no solvents. | [MED]–[HIGH] |
| Derogation | Appliances designed to operate primarily in an environment regularly subject to splashing, water streams or immersion, and intended to be washable or rinseable, may instead have batteries replaceable by independent professionals. A wipe-clean fan module is a weak fit. Do not rely on it. | [MED] |
| Spares and software | Replacement batteries must be available for at least 5 years after the last unit is placed on the market. Software must not block a compatible replacement. | [MED] |
| Marking | CE marking and a declaration of conformity for the battery (from 18 August 2024); separate-collection symbol (18 August 2025); capacity and other label data (18 August 2026); QR code (18 February 2027). | [MED] |
| Take-back | The producer placing batteries on a member-state market registers and funds collection there. | [MED] |

**Design answer:** a connectorised pack behind three cross-head screws, no glue, with the pack sold as a spare part and replacement instructions in the manual. This costs nothing extra if designed in now.

### 10.3 Is a user-removable cell or a removable "power knob" worthwhile?

| Option | For | Against | Verdict |
|---|---|---|---|
| Loose 18650 in a spring holder behind a door | Cheapest; user can buy any cell | Users will fit unprotected, counterfeit or reversed cells; needs reverse-polarity protection and a protection circuit on the board; spring contacts add 50–100 mΩ and can arc under vibration; a hot spring contact next to a cell is itself a hazard; cell safety is no longer under the maker's control | No |
| **Connectorised proprietary pack behind screws** | Controlled cell, protection and NTC; keyed connector; meets the EU rule; pack can be swapped by the user in two minutes | A spare-part SKU to stock | **Yes** |
| Twist-off "power knob" (cell + charger + USB-C as a self-contained unit, with contacts to the fan module) | Charges away from the stove; a second knob gives continuous use; arguably the battery itself, so replaceable by design; fan module could become fully washable later | Power contacts carrying up to 3 A in a greasy place; second PCB, seals and tolerances, about +$1.0–1.5 [LOW] and extra height; shipped alone it is a UN3480 battery and needs full battery labelling | Not for V2. Revisit as a later variant. |

The provisional architecture already makes the whole fan-and-electronics puck twist off as one unit. That gives most of the benefit of a power knob (charge it on the counter, wash everything else) with none of the contacts.

### 10.4 Items to pass to the regulatory topic

- Product safety standards for battery-operated household appliances require charge and discharge to stay inside the cell's specified region under single-fault conditions (IEC 60335-1 with its battery annex and the US equivalents) [MED]. Section 6.7 is written with that in mind.
- The US federal efficiency standard for battery chargers covers chargers embedded in USB-charged products; a product shipped without an adapter is tested from a 5 V source [MED]. The regulatory report (K11) estimates about 1.06 kWh per year for a linear charger with 50 mW of maintenance draw, a margin of about four against the limit. Whether any California listing still applies is unconfirmed [LOW].
- FCC Part 15 Subpart B applies as an unintentional radiator [HIGH]. No radio keeps it simple.
- Marketplaces commonly ask for the UN 38.3 summary, a safety data sheet, and often IEC/UL 62133-2 or UL 2054 evidence for the pack [MED].

---

## 11. Challenges to the provisional architecture

| # | Provisional statement | Finding | Proposed change |
|---|---|---|---|
| 1 | "One Li-ion cell (18650-class, ~10 Wh) in the knob" | **Supported.** 8.9–10.4 Wh usable gives 6–7 standard cooks. But the Ø76 × 20 mm knob in the silhouette study cannot contain an 18650. | Knob about Ø78 × 26–27 mm, or a 10.5 mm prismatic cell at 4.7 cooks. Decide in the concept panel. |
| 2 | "Boost converter" (voltage unspecified); "prototype may use an off-the-shelf blower" (typically 12 V) | A 12 V rail from one cell wastes 0.67 W at 3.5 W and 1.5–2.3 W at 8 W inside the knob, costs 10–15% of runtime, and needs a far larger converter at 8 W. | Production fan must be 5 V (or battery-direct). 12 V on the prototype only, capped near 5 W unless a Pololu-class boost is used. |
| 3 | "Up to ~8 W boost" | 2.4–3.0 A from the cell; common protection boards trip at 2.5–3.75 A; sag of 0.24–0.48 V near empty. Also needs fan efficiency ≥ 27% at 7.5 L/s and about 290 Pa. | Protection trip ≥ 5–6 A; firmware derating below 3.5 V; ask the aero team to hold the system drop at 7.5 L/s to about 215 Pa or accept that boost is 6 W on a low battery. |
| 4 | "Knob/handle (coolest place)" | True while the fan runs. With the fan off on a steaming or gas-heated pan it is in the plume, and the only vent for the dome exhausts directly beneath it: 55–79 °C predicted. | Auto-wake on heat; protected reserve; pack thermal cut-off; exhaust biased away from the knob underside; dummy-cell thermal survey before any live-cell stove test; LiFePO4 as the fallback. |
| 5 | "NTC-based auto speed (hotter exhaust → more flow)" | Reasonable, but exhaust temperature is a lagging and indirect proxy for smoke. | Start every session at Normal for 60 s, then follow temperature; keep the manual boost; regulate on tach speed; limit speed slew so changes are not heard. |
| 6 | "Filter-life counter" | Fan-hours alone cannot see a filter blocked early by one very greasy cook. The speed-shift signal is only 2–4% and is masked by hot air. | Weighted fan-hours plus a cold-start speed and current check; add a 20 mΩ shunt and amplifier ($0.15). |
| 7 | "Single button, halo LED ring" at the neck | A halo 8 mm under a knob that overhangs it by 7 mm is hidden above 49° viewing elevation. | Put the light line at the knob's top edge through a 15–20 mm light pipe, or on the body shoulder. Make it four segments so it is also the battery gauge. |
| 8 | "360-degree (or rear) exhaust slot" | Electrically, rear is better: it keeps warm, humid air off the knob underside, the user's hand and the USB-C port. | Prefer a rear-biased exhaust (about 240°), port and button on the cool side. |
| 9 | "Puck … wipe-clean only", "USB-C charging" | Users will rinse it or dishwash it at least once. A USB-C port in a greasy, steamy place needs sealing. | Sealed bay with vent membrane, waterproof receptacle, coated board. Consider a port that is covered when docked, which also makes charging on a hot pan impossible. |
| 10 | Battery fixed in the knob | EU removability rule from February 2027. | Connectorised pack behind three screws. No glue. |
| 11 | "Run-on cool-down, over-temperature cut-outs" | Supported, with one correction: on a hot exhaust the right response is more flow, not a cut-out. Only a hot cell stops the fan: at 60 °C for a cell rated to 60 °C, at 70 °C for one rated to 75 °C. | As in Section 5.10. |
| 12 | "≤ 350 g module" | Electronics and pack contribute about 47 g (cell) + 5 g (pack parts) + 12 g (PCB) + 8 g (harness) = about 72 g [LOW]. | No issue. A 21700 would add 20 g for no benefit. |

### 11.1 Cross-checks against the parallel reports

These reports were written at the same time and read at the end.

| Report | Their figure | This report | Reconciliation |
|---|---|---|---|
| K03 airflow | Low 3.9 L/s at 49–79 Pa; Normal 6.0 L/s at 92–137 Pa; Boost 8.7 L/s at 162–227 Pa; 0.6–1.6 / 1.8–4.2 / 4.7–9.9 W electrical at 20–30% | Assumed 60 / 140 / 290 Pa at 3 / 5 / 7.5 L/s | Same electrical budget. Boost with a loaded filter and a 20% fan reaches about 10 W, so the firmware caps fan power at 8 W. |
| K04 fan | 1.2 / 2.9 / 6.9 W for a backward-curved wheel at 26%; about 9 W peak with a loaded filter; forward-curved scroll blowers 5.4–7.5 W at Normal and 14–19 W at Boost. Its fan specification already calls for the 5 V rail and asks for a 3.0–4.2 V direct-drive quote. | 5 V rail, ≤ 1.6 A, 4-wire | Agreed. |
| K09 thermal | Cell 30–37 °C in use; 37–38 °C in a normal soak; 43–46 °C after 60 min with the fan off and an electric burner on; about 59 °C with gas-hot surroundings; steam through the puck takes its interior to about 95 °C within a minute (cell not given). Neck conductance 0.025 W/K. | 37–46 °C in use (includes self-heating and warmer air on gas); 37–44 °C in the soak; 55 / 67 / 79 °C with the fan off for 55 / 70 / 85 °C air at the knob. Module path 40 K/W. | Same mechanism and the same neck value (0.025 W/K is 40 K/W). K09's gas case matches the 55 °C-air case here. The two hotter cases here assume steam or flue gas actually washing the knob; the dummy-cell test decides which is real. Both reports call for wake-on-heat, a thermal cut-off and a hardware charge inhibit. |
| K09 limits | Warn at 60 °C, stop at 70 °C; the fan is the last load to shed | Two-stage rule in Section 5.10 | Adopted, tied to the cell's rated discharge limit. |
| K11 regulatory | Safety must not depend on firmware; EU Article 11 from 18 February 2027; federal battery-charger standard applies | Hardware chain in Sections 3.4 and 6.7; connectorised pack | Agreed. The pack thermal cut-off is now recommended, not optional. |
| K12 cost | Board $3.60 (2.60–5.50) at 1k with Chinese-sourced parts; cell with contacts and cut-off $2.70; board 30 × 45 mm | A $7.2, A-lite $5.5, B $3.2; pack $2.9–4.2; board Ø60–62 mm | K12's figure sits between B and A-lite. See Sections 6.4 and 7.2. |

---

## 12. Recommendations

### 12.1 Prototype: what to buy and build now

| Function | Buy | Note |
|---|---|---|
| Cell | 2 × protected button-top 18650 (Samsung 35E, 30Q or LG MJ1 inside) from a battery specialist, plus one dead or dummy cell | Or the Adafruit pre-wired 2,200 mAh cell for work below 2 A |
| Holder and fuse | Heavy-lead holder for 68–70 mm cells; ATM in-line holder with a 4 A fuse | Fuse within 50 mm of the cell |
| Charger | Adafruit bq24074 USB-C charger board, with a 10 kΩ NTC taped to the cell in place of its fixed resistor | Same chip family as production |
| Rail, if the fan is 5 V | Adafruit MiniBoost (to 5 W) or a Pololu 5 V step-up with ≥ 3.5 A input rating (to 8 W) | Enable pin gives a true off ([corrected by auditor]: doubtful; as recalled, Pololu step-ups pass VIN minus a diode drop to VOUT when disabled, and MiniBoost disconnect is unconfirmed. Measure VOUT with EN low; if it is not near 0 V, add the high-side P-MOSFET switch of Section 8.4) |
| Rail, if the fan is 12 V or 2-wire | MT3608 module with feedback injection (to 4–5 W), or a Pololu adjustable 4–12 V step-up | Variable voltage is the quiet way to set speed |
| Controller | Raspberry Pi Pico on the bench, Seeed XIAO RP2040 in the knob, MicroPython | Appendix A firmware |
| Instruments | INA219, three or more NTCs, SDP810-500Pa, K-type thermocouple logger | Log every cook to CSV |
| Halo and button | NeoPixel ring behind a printed diffuser; 12 mm momentary ring-LED button (3–6 V LED) | For look-and-feel only |
| Wiring | Silicone wire, 20–22 AWG power and 26 AWG signal; JST-XH and XT30 | No PVC near the lid |

Build order: stage A tethered pod with a dummy cell → thermal survey → stage B integrated.

### 12.2 Production architecture

1. **Pack:** 1S1P 18650, 3.0 Ah power-type (75 °C discharge rating) or 3.4–3.5 Ah energy-type, tier-1 cell; protection with ≥ 5–6 A trip and 2.75–2.8 V cut-off; 10 kΩ NTC; 72–77 °C resettable thermal cut-off; three-wire lead, keyed latching connector; IEC 62133-2 and UN 38.3 reports for the pack. Replaceable behind three screws.
2. **Input:** sealed USB-C, 5 V only, two 5.1 kΩ resistors, CC voltage read by the MCU to choose a 0.5 A or 1.3 A input limit. 28 V-tolerant front end.
3. **Charger:** linear power-path charger with its own NTC input, 0.8–1.0 A, 4.10 V (BQ24079, or BQ24075 with firmware termination). Ship mode through SYSOFF. Verify BQ25185 / BQ25170 as chemistry-agnostic alternatives.
4. **Fan rail:** 5.0 V synchronous boost with true disconnect, sized for 8 W (TPS61022 class). 5 V 4-wire fan: 25 kHz PWM in, tach out, 20 mΩ current-sense shunt in the return.
5. **Controller:** ATtiny3217 running directly from the system rail. Sensors: pack NTC, exhaust NTC, on-board NTC to the charger, Hall dock switch. One button. Four-segment white halo plus amber.
6. **Behaviour:** auto-wake on heat, auto speed from exhaust temperature, manual boost, run-on, protected 15% reserve, power derating at low voltage, fan-hour and cold-start filter checks, charge only between 5 and 43 °C.
7. **Construction:** one round 2-layer PCB about Ø60–62 mm at the top of the knob, cell beneath it, sealed bay with vent membrane, conformal coat, permanent six-wire harness to the fan.
8. **Targets:** sleep ≤ 15 µA; ≥ 2.3 h at 3.5 W; about 6 standard cooks per charge; full charge ≤ 4.5 h; electronics about $7.2 at 1k on the pilot parts, about $5.5 after the first cost-down, plus a $2.9–4.2 pack.

### 12.3 Next actions, in order

1. Run the VERIFY-NEXT list (Section 13) when web access returns; items 1–8 decide parts.
2. Order the prototype kit (Section 8.2) and build stage A.
3. Dummy-cell thermal survey on electric and gas, including the 40-minute fan-off cases. This decides Li-ion against LiFePO4 and the knob insulation.
4. Give the concept panel the two knob envelopes (Ø78 × 26–27 mm with an 18650; Ø68 × 19 mm with a 2 Ah prismatic cell).
5. Give the fan topic the electrical interface: 5 V, ≤ 1.6 A, 4-wire, open-loop speed against duty preferred, tach 2 pulses per revolution, IP-protected windings, 70 °C or better.
6. After stage B data: draw the pilot schematic from Section 6, lay out the Ø62 mm board, order 10 assembled boards, measure sleep current and charge behaviour.
7. Request quotes for the 1S pack from two pack houses with the specification in 12.2 item 1.

---

## 13. VERIFY-NEXT

Prioritised. Items 1–8 change part choices; 9–16 change numbers in this report; 17–26 are confirmations.

| # | What to confirm | Search or document | Why it matters |
|---|---|---|---|
| 1 | Temperature limits of the candidate cells: charge, discharge, storage | "Samsung INR18650-30Q datasheet operating temperature discharge 75", "Samsung INR18650-35E specification storage temperature", "LG INR18650 MJ1 datasheet", "Molicel INR-18650-P28A datasheet charge temperature 60" | Chooses power-type against energy-type cell; sets firmware limits |
| 2 | BQ24075 / BQ24079 details | TI datasheet "bq2407x 1.5-A USB-friendly Li-ion battery charger and power-path management IC": ISET and ILIM constants (890 and 1550 AΩ), EN1/EN2 truth table, TS current and thresholds, SYSOFF behaviour and internal pull-up, TMR formula, battery-FET resistance and discharge current limit, battery leakage with no input; BQ24079 stock and price | Whole charger design, ship mode, sleep budget |
| 3 | BQ25185, BQ25170, BQ25180 | "BQ25185 datasheet VSET LiFePO4 power path", "BQ25170 VSET options 4.1 V 3.6 V", "BQ25180 I2C linear charger ship mode" | Chemistry-agnostic charger and a $0.80 saving |
| 4 | TPS61022 and TPS61023 | TI datasheets: valley current limit, reference voltage, MODE pin, thermal resistance, shutdown current, efficiency at 3.0 V in / 5 V / 1.6 A; 1k price. Also "MP3423 datasheet" | Boost choice at 8 W |
| 5 | Protection trip currents | "DW01A datasheet overcurrent detection voltage", "FS8205A RDS(on)", and candidate single-chip protectors with ≥ 6 A trip and 2.8 V cut-off; ask pack houses what they fit | Avoids nuisance trips in boost |
| 6 | Power-bank SoCs | "IP5306 datasheet light load shutdown KEY NTC", "IP5306 I2C register charge enable", "IP5407 datasheet", "IP5310 datasheet", "IP5328P datasheet NTC", "ETA9741 datasheet", "Southchip power bank SoC single cell 5 V" | Cost-down architecture B |
| 7 | Prototype modules | Adafruit product pages 4755 (default charge and input current, thermistor pads, LOAD voltage), 4654 (enable pin, current), 1781 (protection current); Pololu "5V step-up U3V40F5 / U3V70F5", "12V step-up U3V40F12 / U3V70F12", "adjustable 4-12V step-up U3V50ALV": input current rating, enable behaviour, price | The shopping list |
| 8 | MCU prices and sleep currents | "ATtiny3217 price 1000", "CH32V003 datasheet standby current", "CH32V006K8U6 price", "PY32F030K28 price", "STM32C031K6 stop mode current" | MCU choice and cost-down |
| 9 | 18650 pack pricing | RFQ: "1S1P 18650 3000–3500 mAh pack, PCM ≥ 6 A, 10k NTC, thermal cut-off, 3-pin connector, IEC 62133-2 + UN 38.3, 1k and 5k units" | BOM |
| 10 | Thermal cut-off parts | "Bourns mini-breaker thermal cutoff device battery 72C 77C datasheet" | Pack specification |
| 11 | Air transport rules for 2026–27 | "IATA lithium battery guidance document 2026 state of charge 30% PI 966 PI 967", "lithium battery mark exemption 4 cells 2 batteries two packages" | Shipping plan |
| 12 | EU Battery Regulation Article 11 | Text of Regulation (EU) 2023/1542 Article 11; "Commission guidelines removability replaceability portable batteries 2025"; label and QR-code dates | Pack access design, labelling |
| 13 | UN 38.3 for a single-cell pack | "UN Manual of Tests and Criteria 38.3 single cell battery T7 overcharge protection" | Who must test what |
| 14 | Battery-charger energy rules | "DOE battery charger energy conservation standard product class 2 unit energy consumption", "California Title 20 small battery charger system USB" | Compliance test plan |
| 15 | USB-C sink thresholds | "USB Type-C specification sink vRd thresholds 0.66 V 1.23 V" | CC_SENSE thresholds |
| 16 | 4-wire fan specification | "4-Wire PWM Controlled Fans Specification" (Intel): 25 kHz, 5.25 V maximum, tach pulses | Fan interface |
| 17 | SDP810 | "Sensirion SDP8xx datasheet command 0x3615 scale factor 500 Pa" | Appendix A |
| 18 | TVS choice | "TVS2200 datasheet", low-clamp 24 V devices for USB-C VBUS | Input protection |
| 19 | Waterproof USB-C receptacles | "IPX7 USB Type-C receptacle 16 pin SMT price" | Sealing and cost |
| 20 | Prismatic slim option | "Panasonic UF103450P datasheet", "103450 aluminium can lithium-ion cell 2000 mAh IEC 62133" | Slim-knob decision |
| 21 | LiFePO4 fallback cells | "IFR18650 1800 mAh datasheet charge temperature", "LiFePO4 21700 3000 mAh" | Fallback plan |
| 22 | Cell prices | Samsung 30Q / 35E, LG MJ1, EVE 35V at 1k from two distributors | BOM |
| 23 | ATtiny details | megaTinyCore documentation: pins that wake from power-down, timer split-mode PWM at 25 kHz, speed against VDD | Pin plan |
| 24 | Marketplace battery requirements | "Amazon lithium battery requirements UN 38.3 UL 2054 62133" | Launch checklist |
| 25 | Protected-cell lengths and holder fit | Product pages for the chosen protected cell and holder | Prototype fit |
| 26 | IEC 62133-2 thermal abuse duration | "IEC 62133-2:2017 thermal abuse 130 °C 30 minutes" | Section 3.1 |
| 27 | [added by auditor] Load disconnect of TPS61022 / TPS61023 / MP3423 and of the Pololu and Adafruit prototype boosts | Datasheet shutdown section; bench: VOUT with EN low and a 5 V fan connected; fan standby current at VBAT − diode | True "off", sleep current, R1 |
| 28 | [added by auditor] Li-ion self-discharge at 25 °C and 30–50% state of charge for the chosen cell | Cell datasheet storage / capacity-retention spec; or a 3-month bench measurement | Shelf-life claim (2% per year assumed) |
| 29 | [added by auditor] INA180 (or chosen amplifier) quiescent current; BQ2407x SYSOFF internal pull-up value and response time; BAT-to-OUT FET resistance and discharge current limit at 3 A | TI datasheets | Sleep budget, ship-mode latch on MCU reset, voltage sag at 8 W |
| 30 | [added by auditor] Thermal cut-off opening-temperature tolerance (typically about ±5 K) against the 72–77 °C spec and the 75 °C misuse acceptance limit | Bourns / Otter / Uchiya TCO datasheets | Whether the cut-off opens inside the acceptance scenario |
| 31 | [added by auditor] Whether the sealed bay needs a designed pressure-relief path for a venting 18650 | Pack-house and test-lab advice; IEC 62368-1 / IEC 60335-2 enclosure requirements | Knob mechanical safety |
| 32 | [added by auditor] Noctua NA-FC1 operation on a 5 V fan supply; Pololu U3V40/U3V70 enable behaviour | Product pages | Prototype shopping list |
| 33 | [added by auditor] K04 fan figures (1.2 / 2.9 / 6.9 W at 26%) do not follow from 80 / 150 / 256 Pa at 3 / 5 / 7.5 L/s (that gives 0.9 / 2.9 / 7.4 W) | K04 report | Section 2.1 cross-check |

---

## Appendix A. Bench test firmware (MicroPython, Raspberry Pi Pico)

Exercised with stubbed hardware modules on a desktop interpreter; not yet run on a board. The halo ring is not driven by this program.

```python
# PanHalo V2 bench firmware - MicroPython on a Raspberry Pi Pico (RP2040)
# 1 Hz CSV on USB serial: t_s,mode,duty,rpm,T_exh,T_cell,T_knob,V_sys,V_fan,I_fan,P_fan,dP,fault
# Hold the button while the board starts to run a duty sweep (20..100 % in 10 % steps, 20 s each).
from machine import Pin, PWM, ADC, I2C
import time, math

# ---- pin map (Pico GPIO numbers) ----
P_FAN_PWM, P_TACH, P_RAIL_EN, P_BTN = 15, 14, 13, 12
A_EXH, A_CELL, A_KNOB, A_VSYS = 26, 27, 28, 29   # GP29 reads VSYS/3 on a plain Pico
PWM_INVERTED = True      # True when the fan PWM wire is pulled low through an N-FET / NPN
TACH_PPR = 2             # tach pulses per revolution (check the fan datasheet)
R_PULLUP = 10000.0       # NTC divider: R_PULLUP from 3V3 to the ADC pin, NTC from ADC pin to GND
R25, BETA = 10000.0, 3950.0

# ---- limits ----
T_CELL_STOP = 60.0                  # stop discharging the cell at or above this (deg C)
T_EXH_FULL, T_EXH_ALARM = 70.0, 80.0
V_LOW_STOP = 3.10                   # loaded cut-off at VSYS (V)
DUTY = {"LOW": 35, "NORMAL": 60, "BOOST": 100}        # percent; tune on the bench
BANDS = ((45.0, "LOW"), (60.0, "NORMAL"), (999.0, "BOOST"))   # exhaust temperature bands
ORDER = ("LOW", "NORMAL", "BOOST")
HYST, SLEW = 3.0, 5                 # K ; percent duty per second
RUNON_S, RUNON_T = 300, 40.0        # run-on: 300 s maximum, or until exhaust < 40 C
SWEEP_STEP_S = 20                   # seconds per step in the duty sweep

fan = PWM(Pin(P_FAN_PWM))
fan.freq(25000)
rail = Pin(P_RAIL_EN, Pin.OUT, value=0)
btn = Pin(P_BTN, Pin.IN, Pin.PULL_UP)
adc = {"exh": ADC(A_EXH), "cell": ADC(A_CELL), "knob": ADC(A_KNOB)}
adc_vsys = ADC(A_VSYS)
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)

pulses = 0
def _tach_irq(pin):
    global pulses
    pulses += 1
Pin(P_TACH, Pin.IN, Pin.PULL_UP).irq(trigger=Pin.IRQ_FALLING, handler=_tach_irq)

def set_duty(pct):
    pct = max(0, min(100, pct))
    d = 100 - pct if PWM_INVERTED else pct
    fan.duty_u16(d * 65535 // 100)

def read_ntc(name, n=16):
    x = sum(adc[name].read_u16() for _ in range(n)) / n / 65535.0
    if x < 0.01 or x > 0.99:
        return None                               # shorted or open sensor
    r = R_PULLUP * x / (1.0 - x)
    return 1.0 / (1.0 / 298.15 + math.log(r / R25) / BETA) - 273.15

def read_vsys():
    return adc_vsys.read_u16() * 3.3 / 65535.0 * 3.0

def read_ina219(addr=0x40, r_shunt=0.1):          # power-on defaults: 32 V range, +/-320 mV shunt
    try:
        b = i2c.readfrom_mem(addr, 0x02, 2)
        volts = (((b[0] << 8) | b[1]) >> 3) * 0.004
        s = i2c.readfrom_mem(addr, 0x01, 2)
        raw = (s[0] << 8) | s[1]
        if raw & 0x8000:
            raw -= 65536
        return volts, raw * 10e-6 / r_shunt
    except OSError:
        return 0.0, 0.0

def sdp_start(addr=0x25):                         # Sensirion SDP8xx: continuous dP, averaging
    try:
        i2c.writeto(addr, b"\x36\x15")
        return True
    except OSError:
        return False

def sdp_read(addr=0x25):
    try:
        b = i2c.readfrom(addr, 9)
        dp = (b[0] << 8) | b[1]
        if dp & 0x8000:
            dp -= 65536
        scale = (b[6] << 8) | b[7]
        return dp / scale if scale else None
    except OSError:
        return None

def auto_level(t_exh, current):
    target = "BOOST"
    for limit, name in BANDS:
        if t_exh < limit:
            target = name
            break
    if ORDER.index(target) < ORDER.index(current):          # stepping down needs HYST margin
        if t_exh > BANDS[ORDER.index(target)][0] - HYST:
            return current
    return target

def fmt(x, nd=1):
    return "" if x is None else str(round(x, nd))

def main():
    global pulses
    have_sdp = sdp_start()
    mode, level, duty, fault = "OFF", "NORMAL", 0, ""
    if btn.value() == 0:                                    # button held at start-up
        mode = "SWEEP"
    stall_s = low_s = runon_left = 0
    last_btn = btn.value()
    t0 = time.ticks_ms()
    print("t_s,mode,duty,rpm,T_exh,T_cell,T_knob,V_sys,V_fan,I_fan,P_fan,dP,fault")
    while True:
        time.sleep(1)
        t_s = time.ticks_diff(time.ticks_ms(), t0) // 1000
        n, pulses = pulses, 0
        rpm = n * 60 // TACH_PPR
        t_exh, t_cell, t_knob = read_ntc("exh"), read_ntc("cell"), read_ntc("knob")
        v_sys = read_vsys()
        v_fan, i_fan = read_ina219()
        dp = sdp_read() if have_sdp else None

        # button (sampled at 1 Hz, hold for a second): OFF -> AUTO -> BOOST -> RUNON -> OFF
        b = btn.value()
        if last_btn == 1 and b == 0:
            if mode == "OFF":
                mode, level, fault = "AUTO", "NORMAL", ""
            elif mode == "AUTO":
                mode = "BOOST"
            elif mode == "BOOST":
                mode, runon_left = "RUNON", RUNON_S
            else:
                mode = "OFF"
        last_btn = b

        # safety checks have priority over everything else
        if t_exh is None or t_cell is None:
            mode, fault = "OFF", "NTC"
        elif t_cell >= T_CELL_STOP:
            mode, fault = "OFF", "CELL_HOT"
        low_s = low_s + 1 if (mode != "OFF" and v_sys < V_LOW_STOP) else 0
        if low_s >= 5:
            mode, fault = "OFF", "LOW_BATT"
        stall_s = stall_s + 1 if (duty >= 30 and rpm < 300) else 0
        if stall_s >= 4:
            mode, fault = "OFF", "STALL"

        # target duty for the current mode
        target = 0
        if mode == "AUTO":
            level = auto_level(t_exh, level)
            target = DUTY[level]
        elif mode == "BOOST":
            target = DUTY["BOOST"]
        elif mode == "SWEEP":
            target = 20 + 10 * ((t_s // SWEEP_STEP_S) % 9)
        elif mode == "RUNON":
            target = DUTY["LOW"]
            runon_left -= 1
            if runon_left <= 0 or t_exh < RUNON_T:
                mode, target = "OFF", 0
        if mode != "OFF" and t_exh >= T_EXH_FULL:
            target = 100                                    # hot exhaust: more flow, never less
            if t_exh >= T_EXH_ALARM:
                fault = "EXH_HOT"

        # slew-limited output
        if mode == "OFF":
            duty = 0
            rail.value(0)
        else:
            rail.value(1)
            if duty == 0:
                duty = max(target, 40)                      # start kick
            elif target > duty:
                duty = min(target, duty + SLEW)
            else:
                duty = max(target, duty - SLEW)
        set_duty(duty)

        print(",".join((str(t_s), mode, str(duty), str(rpm), fmt(t_exh), fmt(t_cell), fmt(t_knob),
                        fmt(v_sys, 2), fmt(v_fan, 2), fmt(i_fan, 3), fmt(v_fan * i_fan, 2),
                        fmt(dp, 1), fault)))

main()
```

Notes: the SDP810 command bytes and scale factor are [MED]. The INA219 is read at its power-on default configuration. [corrected by auditor] When the Pico is plugged into a laptop for CSV logging, VSYS is fed from USB through the Pico's own diode, so GP29 reads about 4.7–5 V and the LOW_BATT cut-off can never trip; on battery alone, V_sys sits one Schottky drop (D1, about 0.2–0.3 V) below the cell, so the 3.10 V threshold is really about 3.3–3.4 V at the cell. For logged runs, read the cell voltage from a second INA219 (address 0x41) on the boost input, as test E1 already needs, and rely on the protected cell's own cut-off as the backstop. On a Pico W, GP29 is shared with the radio; use a plain Pico or an external divider. For a XIAO RP2040 change the pin numbers per Section 8.4 and use `I2C(1, sda=Pin(6), scl=Pin(7))`.

## Appendix B. Inputs behind the calculations

| Calculation | Inputs |
|---|---|
| Fan electrical power | Q = 3 / 5 / 7.5 L/s; Δp = 60 / 140 / 290 Pa (140 Pa at 5 L/s, exponent 1.7) [LOW]; η = 15–30% [MED] |
| Converter currents and losses | Efficiencies in Section 5.2; V_cell at the converter input |
| Runtime | Section 9.1 |
| Standard cook | 20 min at 3.5 W + 5 min at 2 W, at 93% conversion, plus 0.10 W auxiliary = 1.48 Wh |
| Thermal model | Shell 60 J/K; cell 45 J/K; shell-to-air 6.9 K/W (fan off) and 4.2 K/W (fan on); module-to-shell 40 K/W; cell-to-shell 15 K/W; cell plus protection resistance 95 mΩ; air and body temperatures as listed in Section 3.3. Explicit time-stepping, 1 s step. |
| NTC tables | R(T) = R25 × exp[B × (1/T − 1/298.15 K)] |
| Shelf life | 3.4 Ah cell; 2% per year self-discharge; start at 30% or 50% |
| Protection trip | 150 mV / (2 × FET resistance) |
| Trace width | IPC-2221 external-layer formula, k = 0.048, 1 oz copper |
| Halo | Lambertian ring Ø62 × 3 mm; 110 lm/W white LEDs; 10–20% optical efficiency |
| Feedback injection | V_out = V_fb + R1 × [V_fb/R2 + (V_fb − V_c)/R3], V_fb = 0.6 V |

## Independent audit notes

Audit of 23 November 2026, done without web access. Every calculation below was re-derived by hand. Recalled catalog facts were compared with the auditor's own memory, which is also unverified. No earlier audit edits were found in the file. This is the only audit section.

| # | Claim | Verdict | Reasoning |
|---|---|---|---|
| 1 | Fan power table (Q × Δp / η), 8 W boost needs η ≥ 27% or Δp ≤ 213 Pa | Agree (minor) | 0.18 / 0.70 / 2.18 W air power and the P_el columns check. 8 × 0.2 / 0.0075 = 213 Pa. Q^1.7 scaling gives 279 Pa at 7.5 L/s, not 290 (noted in the body; conservative). |
| 2 | Converter current and loss table; 0.26 W against 0.67 W at 3.5 W | Agree | Spot checks (3 W at 4.1 V, 8 W at 3.0 V for every topology) reproduce. Worked MT3608 loss of 0.84 W (86%) reproduces. |
| 3 | DW01A + single FS8205A trips at 2.5–3.75 A; 8 W draws 2.4–3.0 A | Agree | 150 mV / (2 × 20–30 mΩ). The 150 mV threshold and 20–35 mΩ per FET match recollection [MED]. |
| 4 | Usable energy 8.9–10.4 Wh, 6–7 standard cooks, 1.48 Wh per cook | Agree | 3.0–3.5 Ah × 3.6 V × 0.93 × 0.89; (3.5 × 20 / 60 + 2 × 5 / 60) / 0.93 + 0.04 = 1.48 Wh. Runtime and cooks tables reproduce within 1–2%. |
| 5 | Thermal model inputs (6.9 / 4.2 / 40 / 15 K/W) and S4 fan-off peaks 55–79 °C | Agree with the arithmetic; doubtful as an upper bound | R values reproduce (1/(0.0134 × 11); 0.01 / (0.35 × 345e-6); 0.0015 / (0.027 × 3.7e-3)). Steady-state shell for 85 / 100 °C is about 87 °C, so 79 °C at 40 min is consistent. Condensing steam is not modelled and could push the knob towards 100 °C (note 5 added in Section 3.3). |
| 6 | Sleep budget about 12 µA, giving about 5 years from 30% | **Corrected** | Section 6.2 as drawn puts U5 (about 200–260 µA) and Q4's 100 kΩ gate pull-down (about 40 µA) on the always-on rail, plus about 4 µA in the SYSOFF pull-up: about 300 µA in total, or about 4 months. Separately, 2% per year self-discharge is optimistic; at 0.5–1% per month the 15 µA case is about 2–3 years. The shelf-life arithmetic itself checks (1020 mAh / (131 + 68) mAh per year = 5.1 years). |
| 7 | Ship mode through SYSOFF with Q4 and a 100 kΩ gate pull-down; "watchdog reset returns to SLEEP" | **Corrected** | A reset tri-states SYS_ON, which disconnects the battery and latches the unit off until USB is plugged in. That is safe but stops the fan, which is the report's own worst thermal case. Hold the gate with an RC. |
| 8 | TPS61022 / TPS61023 have true load disconnect; Pololu / MiniBoost enable "gives a true off" | Doubtful | Not part of the auditor's recollection for these TI parts. Pololu step-ups are recalled as passing VIN minus a diode drop when disabled. Without disconnect a 5 V fan sits at VBAT − 0.4 V when "off" and its driver draws standby current: this undermines R1 and the sleep budget. Added to VERIFY-NEXT 27. |
| 9 | BQ24075 constants: ISET 890 AΩ, ILIM 1550 AΩ, TMR 56 kΩ ≈ 7.5 h, TS 75 µA with 2.1 V / 0.3 V thresholds ≈ 0–50 °C | Agree [MED] | Match recollection. 890 / 1.13 kΩ = 0.79 A; 1550 / (3.09 ∥ 1.91 kΩ) = 1.31 A; 48 s/kΩ × 56 × 10 ≈ 7.5 h; 28.7 kΩ × 75 µA = 2.15 V; 4.10 kΩ × 75 µA = 0.31 V. |
| 10 | NTC tables (B3435, B3950) and ADC counts | Agree | Spot checks at 0, 50, 60 and 80 °C reproduce to 3 significant figures. |
| 11 | USB-C CC voltages 0.42 / 0.94 / 1.69 V, thresholds 0.2 / 0.66 / 1.23 V, half-voltage sense at 0.33 V | Agree | 5 × 5.1 / (5.1 + 56 / 22 / 10). Thresholds match recollection of the Type-C spec. |
| 12 | Knob geometry Ø78 × 26.6 mm for an 18650 pack; Ø68 × 18.5 mm for 103450 | Agree | Diagonal √(70² + 18.6²) = 72.4 mm + 4.6 mm; stack sum 26.6 mm. 21700 gives about 82.6 mm (stated "about 82"). |
| 13 | IPC-2221 trace widths 1.4 mm at 10 K and 0.9 mm at 20 K for 3 A | Agree | 74 and 49 mil² at 1.378 mil thickness. |
| 14 | BOM totals ($4.93 / 7.18 / 10.60; B ≈ $3.15; A-lite ≈ $5.5) | Agree (arithmetic only) | Columns sum exactly. Prices remain [LOW]. The recommended thermal cut-off ($0.30–0.50) is an adder, not in the total. |
| 15 | Feedback injection: 11.9 V at 0 V down to 4.4 V at 3.3 V; 10.5 V when floating; 12.0–4.6 V no-rework method | Agree | Reproduces from the stated formula. |
| 16 | Bench firmware low-battery cut-off at VSYS 3.10 V | **Corrected** | With the Pico on laptop USB, GP29 reads USB-derived VSYS, so the cut-off is blind; on battery it is offset by D1. Note added after Appendix A. |
| 17 | Halo flux 0.55 lm, 25–50 mW; hidden above 49° | Agree | π × 300 × 5.84e-4; atan(8/7) = 48.8°. |
| 18 | Hardware-only protection chain satisfies "cell inside its specified region under single fault" | Doubtful | Charger TS window is 0–50 °C against a 0–45 °C charge spec, and the 72–77 °C pack cut-off is above the 60 °C discharge rating of an energy-type cell. With firmware treated as failed, an energy cell can be discharged at 60–77 °C and charged at 45–50 °C. This favours the 75 °C-rated power cell, or a lower-temperature cut-off, or TS biasing. |
| 19 | Regulatory facts (UN 38.3 T2 72 °C / −40 °C, 6 h, 10 cycles; UN3480 / 3481; Section II ≤ 20 / 100 Wh; EU 2023/1542 Article 11 from 18 Feb 2027) | Agree [MED] | Match recollection. The 1 January 2026 state-of-charge rule for "packed with equipment" is also recalled, but its exact scope (the 2.7 Wh exception) remains VERIFY-NEXT 11. |
| 20 | K04 cross-check figures 1.2 / 2.9 / 6.9 W at 26% | Doubtful (cannot assess K04) | 80 / 150 / 256 Pa at 3 / 5 / 7.5 L/s and 26% give 0.9 / 2.9 / 7.4 W. Either K04 uses other flows or the quote is off. Added as VERIFY-NEXT 33. |
| 21 | Prototype kit about $60 minimal and $270 complete [MED] | Doubtful (minor) | Summing the shopping-list midpoints including alternates gives about $300–330. These are calculations on recalled prices, so [CALC on LOW] is the right tag. |

**Other points the report missed or under-weighted**

- A sealed, O-ring bay around an 18650 needs a designed vent path for a cell vent event (litres of gas). An ePTFE breather cannot relieve that; without a relief path the knob can burst. VERIFY-NEXT 31.
- The BQ2407x battery-to-system FET (recalled as tens of mΩ) is in the 8 W current path but is missing from the 0.08–0.16 Ω sag budget and the knob heat budget. Its discharge current limit must be checked at 3 A. VERIFY-NEXT 29.
- The protection-board resistance in the thermal and sag models (40–60 mΩ) belongs to the single-FET board the report rejects; the recommended ≥ 5–6 A board (two FET pairs) is about 20–30 mΩ. The model is conservative here.
- Thermal cut-off tolerance (typically about ±5 K) means a 72 °C part may open inside the 75 °C misuse acceptance case. That stops the fan just when it is needed. VERIFY-NEXT 30.
- With power-path charging from a 0.5 A default USB source (2.5 W), Normal and Boost still draw on the battery while "plugged in". The battery gauge and CHARGING state logic must allow for that.
- The clogged-filter current signal (15–20% for 30% less flow) assumes a forward-curved-like power curve. A backward-curved wheel, which K04 recommends, has a flatter power curve near its best point, so the signal may be smaller. Measure it in test E8.

**Verdict.** The calculations are careful and almost all reproduce. The design-changing defects are in the production schematic's always-on loads and ship-mode latch (Sections 5.11, 6.2 and 6.6), the unverified load-disconnect assumption, and an optimistic shelf-life input. All are fixed or flagged in place and added to VERIFY-NEXT.
