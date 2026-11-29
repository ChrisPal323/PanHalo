# Independent check of the P1 architecture, revision 2: power, heat, air and control

Date: 28 November 2026. Checked document: `proto/docs/P1_architecture_r2.md` (with its script `P1_r2_checks.py`). Scope: the fan and its air path, the power tree, the controller's pins and bus, the heat in the head and on the fan board, part temperatures against their limits, and the firmware plan. The mechanical fit of the drum, neck and head belongs to the other checkers.

- **My script:** `python3 proto/docs/review/P1_r2_check_power.py` (standard library only; it does not import the author's script or the models that script imports). It prints every number below and writes `P1_r2_check_power.out`.
- **Method:** each model was rebuilt from its source (the 1-D air-path results in `analysis/model/results/v2_fix.md`, the target fan curve in `analysis/model/data/fans.json`, the motor data of R6, the pack data of R7, the driver facts of R10, the head-board and power-board design notes, the air round the head and the surface coefficients of `docs/electronics.md` B7, and the gas studies). The head is a new four-part model (cell, head board, shell, hat), not the author's two-part one. Where my model, given the document's own assumptions, reproduces the document's number, I then changed the assumption that the document's build instructions actually describe, and report the difference.
- **Every number here is an estimate** (models, not measurements). Facts nobody has checked are marked UNCONFIRMED. Temperatures in C, power in W, current in A, sizes in mm.

---

## In plain words

1. **The air and fan arithmetic is right.** I rebuilt the pressure the fan must overcome, the wheel speeds, the motor currents and the power at the 9 V supply from the sources, and every figure in the document's sections 4.1 to 4.4 and 5.7 comes out the same (58 comparisons, table at the end).
2. **Two things would not work as written, and both must be fixed before the boards are ordered:**
   - **The gas tests cannot run the fan.** The plan powers the head from USB with a dummy pack and no battery. But the fan's supply switch takes its power from the battery wire, and with no battery and charging held off, that wire has nothing on it. The fan would not start.
   - **The charger's temperature cut-off is wired to a sensor that is also wired to the controller.** Sharing one sensor that way moves the charger's window to roughly 23 to 95 C. Below about 23 C (a cool kitchen) the battery would not charge at all, and the hardware hot cut-off would be gone. The sensor also sits beside the charger chip, so it reads the charger, not the battery.
3. **The battery will run about 1 to 1.5 C warmer than the document says**, because its heat model assumes shiny foil under the whole head, while the build steps put foil only inside the neck. With the head as the steps describe it, my model gives 55 C at Medium (53 to 58), not 54. That is enough for the 3,000 mAh pack (rated 55 C) to reach its stop after about an hour, instead of never. The fix costs nothing: foil the whole underside of the head.
4. **On a gas flame the minutes are about half what the document says.** The newer gas study found that the hot air round the head heats it about four times harder than the old coefficients the document uses. With the study's coefficients the dummy pack reaches 60 C after about 5 minutes at 130 C of air round the head, not 9.
5. **The 2 A battery limit rests on a rough sum, with nothing in hardware behind it.** The firmware works the battery current out from the fan's power instead of measuring it, and that sum reads 5 to 15 % low. The electronic fuse on the 9 V side would still let 3.2 to 5 A through on a low battery. The plug is rated 2 A.
6. **The motor driver chip should not be talked to while the motor turns.** The driver research (R10) found that this chip version can lose its I2C link when it is addressed while spinning. The document's plan sets the speed over I2C and reads the speed back over I2C every second. The safe way is the speed wire and the speed-pulse wire, which the cable already has.
7. **Smaller things to put right:**
   - the balancing routine samples the shaking at a rate where the blade-passing tone folds onto the once-per-turn signal it is trying to measure;
   - the fallback hobby speed controller skips the cartridge interlock;
   - the fan board's 105 C connectors are already 10 K over their rating at the firmware's 115 C stop;
   - a few setting values and wire ratings are wrong or not yet confirmed (findings 11 to 26).

---

## Findings

Severity: **blocker** = would not fit, assemble or work; **major** = likely trouble or a rule of the brief broken; **minor**.

| No. | Severity | Where | In short |
|---|---|---|---|
| 1 | blocker | 5.11 item 10, 6.7, 5.9 gas table, 5.2 fan supply switch | USB bench mode with a dummy pack has no source for the fan |
| 2 | blocker | 5.2 (charger row, sensors row), 5.10 "USB while hot" | The charger's TS input shares RT1 with a 10 kΩ pull-up to the controller: window about 23-95 C, and on the wrong part |
| 3 | major | 5.6, 5.11 items 2, 3, 8; brief 10.7 | MCF8316A (A variant) addressed over I2C while running, against R10's evidence |
| 4 | major | 5.9, 3.5, 6.4 C1, 2.4 BP-31; D-3 | The heat model assumes foil on the whole head underside; the build puts it only over the bore: cell +1.0 to 1.4 K |
| 5 | major | 4.3, 5.10 "battery over 2.0 A", 5.11 item 4, 8.3 | The battery current is estimated (5-15 % low), never measured; the hardware lets 3.2-5.0 A through |
| 6 | major | 5.11 item 5 (`jauch` 2.0 A), 2.4 BP-52, 5.9 | 2.0 A on the 1,920 mAh Jauch pack (likely 1 C, with a PTC) is unconfirmed and probably over its rating |
| 7 | major | 1 item 8, 5.9 gas table, 6.7 | Gas minutes use the old surface coefficients; the gas study's own coefficients halve them |
| 8 | major | 5.8, 5.10 "hat too hot", 5.11 item 6, 2.3 M-E02 | The 115 C hat stop is over the 105 C rating of the fan board's terminals and sockets, and the board soaks far higher after a stop on gas |
| 9 | major | 5.3 pads P1-P6, D-22, brief 10.7 | The fallback speed controller bypasses the cartridge interlock |
| 10 | major | 5.11 item 11, 5.6 | Balancing at 4,800 rpm with 400 samples/s: the 11-blade tone folds onto exactly 1x |
| 11 | major | 8.1 ("circuits carry over"), 5.3 U1 | The MCF8316A's built-in regulator needs 22 Ω or 47 µH, not the earlier 22 µH; its loss (up to 0.25 W) is not in the budget |
| 12 | major | 5.11 item 6, 5.10, D-24 | No rule acts on the head board's own sensor; with a dummy pack on gas nothing limits the head-board temperature |
| 13 | minor | 5.8 | The hat model treats the wheel's back plate as if it were at the gas temperature; worst case 95.6 C at High (limit 95) |
| 14 | minor | 5.9 bore table | Wire lengths taken as 150 mm (real 100-110 mm) and the kidney slots treated as insulated |
| 15 | minor | 5.3 "Underside on the hat", 2.4 BP-30 | The thermal pad has no designed squeeze |
| 16 | minor | 5.3 RT1 position, 5.11 item 6 | The "hat" sensor sits between the driver and the inductor |
| 17 | minor | 5.11 item 2, 4.3 | No acceleration limit; a 2 s run-up to High reaches the electronic fuse's low limit |
| 18 | minor | 5.11 item 2 | No deceleration limit or anti-surge setting; 9 V rail has only about 30 µF and the boost cannot absorb energy |
| 19 | minor | 4.3, 5.3 U2 | 9.0 V is 9.0 V only at nominal reference; at -2 % the headroom corner is 27 % |
| 20 | minor | 5.11 item 6, brief 10.5 item 8 | On gas the hat rule always fires first; the exhaust and intake rules then act on a stopped fan, and "go to High" would heat the hat |
| 21 | minor | 5.3 test pads, 5.5 | nFAULT is not brought to the controller |
| 22 | minor | 5.10 "pack flat" | Run-on stop at 3.00 V on the board is about 3.06 V at the cell, next to the 3,000 mAh pack's 3.0 V cut-out |
| 23 | minor | 2.4 BP-54 | Insulation rating of the ready-made cables UNCONFIRMED (often 80 C); their slack lies round the hat at 80-96 C |
| 24 | minor | 5.2 charger row | Charge currents quoted as 1.0 / 0.5 A; the head-board design has 0.89 A and about 0.41 A |
| 25 | minor | 5.6, 5.11 items 1, 9, 12 | Small control points: address 0x01, SDA strapping, no pulse counter on the C3, DRVOFF of an unpowered driver |
| 26 | minor | 5.2 pack input, 5.10 | Two pack connectors in parallel: two packs plugged at once (one reversed) short each other outside every protection |

### 1. Blocker: USB bench mode cannot power the fan with a dummy pack

- **Where:** 5.11 item 10 ("power from USB-C, the dummy pack in the pocket ... charging is held off; the input is 1.29 A at most, so the firmware holds the fan under about 5 W"); 6.7 ("Dummy pack, power through USB-C"); 5.9 gas table ("dummy pack, power through USB-C ... head heat 0.70 W because the charger chip drops 0.35 W more"); 5.2 ("Fan supply switch: P-MOSFET CSD25402Q3A from the battery rail to J3").
- **What is wrong:** the fan's supply switch is fed from the battery rail. The 4.3 path table confirms it: the path is cell, protection board, leads, plug, head board, supply wires, with no charger in it. The BQ24075 charger feeds USB power only to its system output (VSYS). It feeds the battery pin only by charging, and it does not charge when charging is held off. With a dummy pack there is no cell, so the battery rail is at 0 V and the fan cannot start. Even with charging allowed, a charger with no battery runs its battery-detection cycle and gives at most its 0.89 A charge current, which is not a fan supply. (The head-board design note B2, sections 3.4 and 6, has the same wiring: "Battery missing, USB plugged: the charger powers the system from USB alone".) The block diagram in 5.1 draws VSYS and the pack on one node, and that is where the error comes from.
- **Evidence:** 5.2 and 4.3 of the document; head-board design note 3.2, 3.4 and 6; the BQ24075's power path (IN to OUT; OUT to BAT only as charge current) [HB, DS-recalled there].
- **Fix:** either (a) run the gas tests the way 6.6 already runs the induction test: the bench supply at 3.8 V on E1-J2, two thin wires out through the USB-C notch, no lithium cell in the head. Ask the lead to confirm that this meets "power from a supply on the counter" in 10.7. Or (b) add a bench-only path from VSYS to the fan switch's input (an ideal-diode P-MOSFET enabled by the JP1 shunt) and size it for 1.3 A. Option (a) needs no board change. Either way, the 0.70 W bench-mode head heat goes away. Fed at E1-J2 the head makes about 0.15 W (controller, LEDs and the board's path; no cell, no protection board, no pack leads).

### 2. Blocker: the charger's temperature window shares RT1 with the controller's divider

- **Where:** 5.2 "USB-C, protection, charger ... BQ24075RGTR with its temperature window on RT1"; "Sensors: RT1 and RT2, each with 10 kΩ 0.1 % to 3.3 V and 100 nF, to GPIO0 and GPIO1"; RT1 "Board sensor ... top, beside the charger"; 5.10 "the charger's own temperature window (RT1) holds charging off above about 47 C".
- **What is wrong:** the BQ24075's TS pin drives its own current (75 µA) into a thermistor and compares the voltage with a 0.30 to 2.10 V window [HB 3.2, DS-recalled]. Add a 10 kΩ pull-up to 3.3 V on the same thermistor and the pin voltage at 25 C rises from 0.75 V to 2.02 V. The window then moves:

  | Thermistor | TS alone (head-board design B2) | TS shared with the 10 kΩ pull-up (as written) |
  |---|---|---|
  | B 3380 | charges 0.2 to 51.2 C | charges **23.1 to 110.5 C** |
  | B 3950 | charges 3.5 to 47.2 C | charges **23.3 to 95.2 C** |

  So the battery would not charge in a room below about 23 C, and the hardware hot cut-off would be gone. Separately, RT1 is on the top face beside the charger chip, which drops 0.6 to 1.25 W while charging [HB 3.2]. The window then follows the charger chip, not the cell. B2 had a separate thermistor TH1 under the pack on a gap pad for this reason.
- **Fix:** keep B2's arrangement: a third thermistor (10 kΩ, B 3950, 0402, about 1 mm²) on the board's underside next to RT2, pressed against the pack by the same pad stack, wired to TS only. RT1 and RT2 stay on the controller's analogue inputs. Correct 5.10 ("the charger's window reads the cell") and add the part to the 5.2 list.

### 3. Major: the motor driver is addressed over I2C while it runs

- **Where:** 5.11 item 2 ("Speed command over I2C"), item 3 ("Closed loop on the speed feedback"), item 8 (the log reads "rpm from the driver" every second); 5.5 and D-6 ("Speed and faults are still commanded and read over I2C"); brief 10.7 ("Speed and faults are read from the driver over I2C").
- **What is wrong:** R10, the research report written for this driver, found these facts [R10 sections "Talking to the chip" and 4.3]:
  - the MCF8316A A variant cannot stretch the clock, and TI asks for a 100 µs pause between bytes;
  - several users report that I2C traffic while the motor is turning can stop the A variant (fixed in the C variant);
  - the safe use is to configure while stopped, command the speed by PWM on SPEED/WAKE, read the speed from FG, and read faults over I2C only after a stop.

  The architecture does not cite R10 (its source tags stop at R8) and plans the opposite.
- **Evidence:** R10, plain-words items 1 and 2 under "Talking to the chip", and table 4.3. The architecture's file list and tags [R1] to [R8].
- **Fix:** the board already has the right wires (cable pin 5 SPEED, pin 6 FG; D-6). Change 5.11:
  - speed command = PWM duty on SPEED/WAKE (about 5 kHz, R10 4.6);
  - speed feedback = FG;
  - every MCF8316A transfer only with the motor stopped, bit-banged at about 50 kHz with 100 µs after each byte, CRC on, read-back, and 5 retries (R10 4.3);
  - the other chips on the bus (INA219, both ADS1115) are read by the hardware I2C as planned;
  - bench step E6 checks once whether plain hardware I2C is reliable.

  Ask the lead to amend 10.7's sentence. The brief's intent (speed and faults known to the firmware) is still met, by FG and by the fault registers read after a stop.

### 4. Major: the head heat model assumes a bright underside that the build does not have

- **Where:** 5.9 (pocket table, "How heat reaches the pocket", "What follows"); 3.5 heat-shield row and 6.4 C1 ("foil tape on the underside of the head shell's floor, over the whole bore"); 2.4 BP-31 ("bright underside of the head floor"); D-3.
- **What is wrong:** the author's head model (`P1_r2_checks.head_deriv`, `g_ur`) gives the whole outer underside of the head (r 28 to 40, 2,564 mm², facing the warm drum top across the 10 mm finger room) the emissivity of bright foil (0.05). The build steps put foil only inside the neck, over the bore. A black nylon underside takes 12.1 mW/K of radiation from the drum top, against 0.73 mW/K with foil (my script, section E). Two smaller items point the same way: the wires are 110 and 100 mm long, not 150 mm (4.2 instead of 3.0 mW/K; finding 14), and the hat cooling is slightly optimistic (finding 13).
- **Evidence:** my four-part model reproduces the document when given the document's assumptions (57.8 / 53.9 / 54.1 C against 57.7 / 53.9 / 54.3). As the steps build it:

  | Steady cell, still air, induction | Low | Medium | High |
  |---|---|---|---|
  | Document (5.9) | 57.7 | 53.9 (52 to 57) | 54.3 |
  | My model, document's assumptions | 57.8 | 53.9 | 54.1 |
  | **My model, as built** (black underside, real wire lengths, back plate in series) | **59.4** (58.0 to 60.9) | **55.3** (53.2 to 57.8) | **55.3** (51.9 to 59.6) |
  | As built, plus foil on the whole underside | 58.1 | 54.3 | 54.9 |
  | Jauch pack, as built | 59.5 (61.0) | 55.6 (58.2) | 56.4 (60.9) |

  Consequences:
  - the 55 C pack (USE), started at Low with its step-up at 50 C, reaches its 55 C stop at about **60 minutes** in the central case and 39 in the pessimistic one. The document says it never stops in the central case and stops at 48 minutes in the pessimistic one;
  - the 60 C pack (Jauch) keeps 4.4 K at Medium in the central case and 1.8 K in the pessimistic one (document: "3 to 6 K");
  - at High the pessimistic Jauch case reaches 60.9 C unless the firmware's 1.6 A rule above 50 C acts. It does act, but the document does not show that it is needed.
- **Fix:** put bright aluminium foil tape on the whole underside of the head floor (r 0 to 40), as the model assumes: BP-31, step C1, 3.5. That takes 1.0 K off (54.3 C at Medium) and the USE pack then does not reach its stop in the central case (peak 54.3 C). It is out of sight in the finger room. Re-state 5.9's margins with the as-built numbers.

### 5. Major: the 2 A battery limit is an estimate with no hardware behind it near 2 A

- **Where:** 4.3 ("Hardware behind it: electronic fuse at about 0.92 A on the 9 V side (about 8.3 W)"); 5.10 ("Fuse chip at 0.92 A on the 9 V side (about 2.6 A at the battery, 3.7 V)"); 5.11 item 4 ("Battery current = W at 9 V / (0.92 × cell voltage) + 0.03 A"); 8.3 acceptance ("never exceeds the pack setting's limit by more than 5 %").
- **What is wrong:**
  1. Nothing measures the battery current. The formula leaves out the drop in the path (0.202 Ω), the 9 V-side loss before the INA219 and the lower converter efficiency at a low cell. At the document's own High point it reads **12 to 15 % low** if "cell voltage" is the open-circuit value, and **5 to 7 % low** with the loaded voltage at the board (script section I). The true current when the firmware believes 2.0 A is 2.1 to 2.35 A. A host-harness test that uses the same formula cannot catch this.
  2. The electronic fuse does not back up the 2 A plug. At 0.92 A × 9 V (8.3 W) the battery current is **3.1 A at 3.7 V**, not 2.6 A (the document leaves out the path drop), and 3.7 A at 3.3 V. With the fuse chip's ±10.5 % spread [PB 3.3] the hardware lets **3.2 to 5.0 A** through from a 3.1 to 3.3 V cell. That is over the plug (2 A), inside or over the USE pack's protection trip (2 to 5 A, [R7]) and at the head's 5 A fuse.
- **Fix:**
  - compute the current from the loaded BATSENSE reading less I × 0.054 Ω (board path and wires), with a converter-efficiency table against input voltage and power (from the bench at T1). Calibrate it once against the bench supply's ammeter at step E3, and hold the estimate at 1.85 A for a 2.0 A pack setting;
  - for a hardware backstop, set the TPS61088's switch-current limit to about 3 A peak (about 2.6 A average at 3.3 V; R_ILIM from TI's formula, UNCONFIRMED) instead of 4.3 A, so that a firmware fault cannot draw 4 to 5 A through a 2 A plug;
  - correct "about 2.6 A" in 5.10 to about 3.1 A.

### 6. Major: 2.0 A on the Jauch pack is not confirmed and probably too much

- **Where:** 5.11 item 5 (`jauch` ... 2.0 A); 2.4 BP-52; 5.9 and 6.6 (the Jauch pack is the one for the first heat and cooking tests).
- **What is wrong:**
  - R7 gives the Jauch LP103450JH+PCM+PTC only its capacity (1,920 mAh), its 60 C discharge rating and its parts (protection board plus PTC fuse, 70 mm bare wires). Its maximum continuous discharge is not stated. The one Jauch polymer sheet that was read (LP675365JU) gives 1.0 C [R7 search log S5], which here is 1.92 A;
  - a PTC chosen for a 2 A pack typically holds well under 2 A at 55 to 60 C (PTC hold current falls with temperature; recalled, UNCONFIRMED). High at 2.0 A in a 55 C pocket may trip it;
  - the pack's own resistance (cell about 90 mΩ, protection and PTC about 60 mΩ, est.) is higher than the 87 mΩ used for the USE pack, so the head heat with this pack is about 10 % higher at the same current;
  - the document's heat tables are worked for the USE pack only. In my model the Jauch pocket runs 0.1 to 1.1 K warmer than the USE one (central) and 0.1 to 1.3 K (pessimistic), the most at High.
- **Fix:** make the `jauch` setting 1.5 A (like `use`) until gate G2 has read the Jauch sheet's maximum continuous discharge and PTC data. Add the sheet's discharge current and the PTC's hold current at 60 C to G2's list (6.2, 9.2 U-2).

### 7. Major: the gas minutes are worked with coefficients the gas study has since replaced

- **Where:** "In plain words" item 8 ("a dummy pack ... would reach 55 C in about 7 minutes and 60 C in about 9"); 5.9 gas table; 6.7.
- **What is wrong:** the minutes use B7's surface coefficients (6 W/m²K on the head's top and side, 3 under it). The document itself cites `P1_gas_thermal.md`, whose new simulations of this head give about 4 times that with the fan running (31 to 35 W/m²K on top, 13 to 16 on the side and underside) and about 1.7 times with the fan stopped. The document applies the factor only to induction, where it matters little, and not to gas, where it decides the minutes.
- **Evidence** (my four-part model, dummy aluminium pack, fan at Medium until the hat rule stops it, then the drum soaking):

  | Air round the head | Exhaust (est.) | Document: to 55 / 60 C | My model, document basis | **x4 fan on, x1.7 fan off, fed at E1-J2 (0.15 W)** | Fan stopped by the hat rule |
  |---|---|---|---|---|---|
  | 80 C | 90 C | 15 / 20 min | 15.1 / 19.1 | **8.8 / 11.0 min** | never (hat settles about 98 C) |
  | 100 C | 114 C | 10 / 13 | 10.7 / 12.9 | **6.2 / 7.4** | after about 16 min |
  | 130 C | 150 C | 7 / 9 | 7.7 / 9.1 | **4.6 / 5.2** | after about 7 min |

  A live cell would be about half a minute faster again (it is not allowed on gas).
- **Fix:** quote the gas minutes with the gas study's coefficients (about 5 minutes to 60 C at 130 C of air round the head). Tell the founder in "In plain words" item 8. Set the gas test's stopping point by the clock as well as by the rules: lift the lid within 4 minutes of red.

### 8. Major: the 115 C hat stop is over the 105 C rating of the fan board's terminals and sockets, and the board soaks higher after the stop

- **Where:** 5.8 ("the terminals and sockets are 105 C parts at about 85 to 90 C"; "On gas ... the hat would settle at about 154 C. The firmware stops long before"); 5.10 "Hat too hot ... stop at 115 C"; 5.11 item 6; 5.3 parts (U2 TPS61088RHLR, C87357); brief 10.7 (terminals and sockets 105 C; stop at 115 C on the hat sensor).
- **What is wrong:**
  - at the 115 C stop the fan board, its WAGO 2060 terminals and its PicoBlade sockets are about 10 K over their 105 C rating;
  - the commercial TPS61088RHLR that 5.3 names has a 125 C junction limit [PB 3.2]. At the stop its junction reaches about 124 C at High (est.);
  - the eFuse, the INA219 and both ADS1115 are 125 C parts that sit at about 115 to 120 C;
  - "the firmware stops long before" is not true for the board. Once the fan stops on gas, the wheel no longer cools the hat, and the hat goes on heating toward the drum's soak temperature (about 130 C after an hour in my model at 130 C of air; `P1_gas_thermal.md` gives 180 to 186 C if the fan kept running). No firmware rule can stop that; only lifting the lid can;
  - the two rulings of 10.7 (105 C parts, 115 C stop) conflict by design.
- **Fix (for the lead):** either set the hat stop at 100 to 105 C on RT1 (on a medium flame the fan then stops at about 85 to 90 C of exhaust), or accept minutes over rating for the prototype and say so in 5.8. In both cases, order the automotive TPS61088QRHLRQ1 (C1850341, junction 150 C; the earlier power-board design chose it for exactly this), with the commercial part as second choice. Re-word 5.8: "after a stop on gas the fan board soaks above every rating on it until the lid is lifted".

### 9. Major: the fallback speed controller is outside the cartridge interlock

- **Where:** 5.3 pads P1 to P6 ("9 V after the thermostat; ground; the speed signal"); 4.5; D-22; brief 10.7 ("the cartridge's Hall switch holds the motor driver off directly, without the firmware").
- **What is wrong:** the Hall switch acts only on the MCF8316A's DRVOFF pin. A hobby speed controller on the pads takes 9 V and drives the motor itself, so with the fallback fitted the wheel can run with the cartridge out, under firmware control only.
- **Fix:** make the Hall output also hold the electronic fuse off. Take the Hall output through a small N-MOSFET inverter to the TPS259621's EN/UVLO pin, so that a missing cartridge removes the 9 V from both the driver and the pads. Two independent paths, no programmable part. Bench step E4 then checks both the 9 V test pad and DRVOFF.

### 10. Major: the balancing routine's sampling folds the blade tone onto the signal it measures

- **Where:** 5.11 item 11 ("Four runs at 4,800 rpm ... accelerometer samples at 400 a second"); 5.6 ("read at 400 samples a second").
- **What is wrong:** at 4,800 rpm the rotation is 80 Hz. The 11-blade passing tone is 880 Hz, which at 400 samples/s folds to |880 - 2 × 400| = **80 Hz, exactly the once-per-turn frequency**. At R6's suggested 6,000 rpm, both the 7x electrical tone (700 Hz) and the 11x blade tone (1,100 Hz) fold onto 100 Hz = 1x (script section I). The accelerometer's output rate comes from its own oscillator (tolerance roughly ±10 %, recalled), so the folded tone lands at or near 1x with a phase that drifts between runs. The four-run method assumes that only the trial weight changes between runs, so it would give a wrong correction without any warning.
- **Fix:** choose the balance speed and sampling rate together so that no order from 2x to 11x folds within 15 % of 1x. 4,500 rpm at 400 samples/s is clean (7x folds to 125 Hz, 11x to 25 Hz). Alternatively sample at 1,344 Hz using the accelerometer's 32-sample buffer in bursts. The routine should compute the folding for the speed it uses and refuse an unsafe pair.

### 11. Major: the driver chip's built-in regulator parts and loss

- **Where:** 8.1 ("the power board's step-up, fuse chip, monitor and driver circuits carry over"); 5.3 U1; 5.7 driver column (0.15 W standing loss from R6).
- **What is wrong:** the power-board design that is to "carry over" used a 22 µH inductor on the MCF8316A's buck [PB 3.7]. R10 found that the factory buck setting (5.0 V, 0.6 A limit) suits a 22 Ω resistor (TI's evaluation-board default) or a 47 µH inductor, not 22 µH, which TI allows only with the 0.15 A limit, set by a register after power-up. The standing loss then depends on the choice: about 0.10 W with 47 µH, about 0.25 W with 22 Ω at 9 V (R10 table 3.3, scaled; est.). The second figure is 0.1 W more fan-board heat than 5.7 counts (finding 13 adds to it).
- **Fix:** write the buck parts into 5.3: 22 Ω, 1206 (TI's default) or 47 µH, 4 × 4 mm or smaller, under 4 mm tall. Count 0.25 W standing loss in 5.7 if the resistor is used. Add R10's other two circuit points to the board job's list (10 kΩ to AVDD on DIR, 10 kΩ to ground on BRAKE).

### 12. Major: nothing acts on the head board's own temperature

- **Where:** 5.11 item 6 (rules on exhaust, intake, hat, cell, deck only); 5.10; D-24.
- **What is wrong:** several head-board parts are 85 C parts: the charger, the LED driver, the accelerometer, the 3.3 V converter, the JST PH socket and possibly the switches [R8 issue 9]. With a live cell the 60 C cell stop keeps the head near 60 C. In the gas tests, which use a dummy pack, the cell rule does not protect anything: once the fan stops, the head goes on heating toward 90 to 112 C (document 5.9: "pocket would settle at 112 C" at 130 C of air round the head). The board sensor RT1 exists but no rule uses it.
- **Fix:** add a rule on RT1: 75 C amber flashing ("lift the lid off the flame"), 80 C red, plus a log line. Write in 6.7 that the lid comes off the flame at red. D-24 already raises a buzzer; this finding supports it.

### 13. Minor: the hat model treats the wheel's back plate as if it were at the gas temperature

- **Where:** 5.8 table and "4 to 7 K in hand".
- **What is wrong:** the hat is cooled across the 1.0 mm gap to the spinning back plate (h 41 W/m²K [B7]). But the 1.0 mm nylon back plate and the film on its underside are in series with that gap (about 0.0033 and 0.01 m²K/W, est.), so the effective coefficient is about 27 W/m²K, not 41. With no heat taken upward (the document's method), the pessimistic hat rises from 88 to **95.6 C** at High: the 95 C ruling limit, with no margin. With the head taking some heat (the real case) the hat is 80 to 86 C.
- **Fix:** state the margin as "0 to 7 K" and keep the hat sensor's log as the check in test T3.

### 14. Minor: wire lengths and kidney slots in the bore conduction

- **Where:** 5.9 bore table ("the wires and the cable: 3.0").
- **What is wrong:** the supply wires are 110 mm and the head cable 100 mm, not 150 mm: 4.2 mW/K instead of 3.0. The two kidney slots (164 mm² together) have sponge plugs instead of floor and aerogel. Each item alone moves the cell by about 0.1 to 0.2 K. They are included in the "as built" row of finding 4.
- **Fix:** use the real lengths in the check script.

### 15. Minor: the fan board's thermal pad is not squeezed by design

- **Where:** 5.3 ("lies on the 0.5 thermal pad on the boss"); 3.4 (post tops at z 31.0, boss top at z 30.5).
- **What is wrong:** a 0.5 mm pad in a 0.5 mm gap (±0.05 machining, ±10 % pad) may not touch at all, or may be squeezed by only 0.1 mm. Gap pads need about 20 to 30 % compression. The heat still reaches the hat through the posts and a thin air film (about +1 to 3 K, est.), but the 0.26 K/W in 5.7 is not assured.
- **Fix:** machine the boss top 0.10 to 0.15 mm above (post tops - 0.5), or use a 0.6 to 0.65 mm pad of the same grade.

### 16. Minor: the "hat" sensor reads the hottest strip of the board

- **Where:** 5.3 "Hat sensor RT1 ... in the corridor at (0, 8)"; 5.11 item 6.
- **What is wrong:** (0, 8) lies between zone Z1 (driver, x -11.5 to -3) and the inductor (x 3 to 10). It will read about 2 to 6 K above the hat at High (est.). That is on the safe side for the stop, but it is not the hat.
- **Fix:** call it the "fan board" sensor in the firmware and the log, and set the rule from the bench comparison in T2 and T3 (thermocouple on the hat flange beside it).

### 17. Minor: run-up to speed against the electronic fuse

- **Where:** 5.11 item 2 (no acceleration setting); 4.3.
- **What is wrong:** the rotor (wheel, cup, bell) stores about 2.2 J at High and 6.8 J at 12,000 rpm (inertia about 86 g·cm², est.). A 2 s straight run-up to High needs up to 2.2 W on top of the 6.2 W running power at a full cell. That is 8.4 W, over the electronic fuse's low limit (0.82 A × 9 V = 7.4 W), and the battery current briefly goes over 2 A.
- **Fix:** set the driver's closed-loop acceleration so that 0 to High takes at least 5 s (about 0.9 W of extra power). Hold the battery-current rule during speed changes.

### 18. Minor: slowing down: anti-surge and deceleration settings missing

- **Where:** 5.11 item 2.
- **What is wrong:** the step-up converter cannot take energy back, and the 9 V rail behind the fuse chip has only about 30 µF. A commanded slow-down faster than the wheel's own coast-down pumps the wheel's energy (about 1.3 J from High to Low) back into VM. The earlier power-board note relied on the driver's anti-voltage-surge setting and a limited deceleration [PB 9]. The r2 register list does not mention either.
- **Fix:** add anti-voltage-surge on, a deceleration rate slower than coast-down, and coast as the stop mode to the register table. Add a step to E6: High to Low, then to off, while watching VM at its test pad.

### 19. Minor: tolerance of the 9.0 V supply

- **Where:** 4.3 ("9.0 V gives 29.9 % instead of 30 % in that one corner").
- **What is wrong:** 200 kΩ / 30.9 kΩ on the 1.204 V reference gives 8.997 V. With the reference at -2 % (UNCONFIRMED tolerance) it is 8.82 V, and the cautious corner then has 27 % headroom.
- **Fix:** accept it and say so, or use 200 kΩ / 30.1 kΩ (9.20 V nominal, 9.0 V at -2 %). The driver and the 25 V capacitors take either.

### 20. Minor: on gas the heat rules fire in an order that leaves some of them doing nothing

- **Where:** 5.11 items 6 and 7; brief 10.5 item 8.
- **What is wrong:** my hat model has the 115 C hat rule firing at about **98 C of gas at the fan** at Medium (document: about 100 C). So while the fan runs:
  - the "exhaust 110 C for 60 s: go to High" rule cannot fire;
  - nor can "exhaust 130 C or intake 120 C: stop", which can then only act on a fan that is already stopped;
  - if the hat stop were raised, "go to High" would make the hat 9 K hotter and add 0.57 W in the head.

  Nothing unsafe follows, but three of the five rules are dead while the fan runs.
- **Fix:** for the lead, together with D-24: on gas let the exhaust rule step down rather than up, or drop it while the fan board sits on the hat. Keep the intake 120 C and exhaust 130 C rules as conditions that block a restart.

### 21. Minor: nFAULT not brought to the controller

- **Where:** 5.3 (nFAULT only on a test pad); 5.5.
- **What is wrong:** once I2C is avoided while the motor turns (finding 3), the firmware sees a driver fault only as missing FG pulses. R10 asks for nFAULT to be wired.
- **Fix:** join nFAULT to FG (both are open drain, so they can share one wire), so that a reported fault holds FG low, while a lock leaves FG high (R10 4.7): the two cases can be told apart. Or wire nFAULT to an ADS1115 input.

### 22. Minor: low-voltage stops against the 3,000 mAh pack's cut-out

- **Where:** 5.10 "Pack flat: speeds stop at 3.10 V, the run-on at 3.00 V".
- **What is wrong:** measured on the board under load, 3.00 V at 0.7 A is about 3.06 V at the cell, next to the USE pack's 3.0 V over-discharge cut-out [R7 3.1]. After a trip such packs usually need a charger to wake up [R7 3.3]. The 3.10 V stop at High is 3.28 V at the cell (fine).
- **Fix:** run-on stop at 3.15 V on BATSENSE with the `use` setting, or compensate for I × 0.088 Ω.

### 23. Minor: rating of the ready-made cables

- **Where:** 2.4 BP-54 (Molex 15134, part numbers UNCONFIRMED).
- **What is wrong:** the sockets are 105 C parts, but the insulation rating of the cable assemblies' 28 AWG wire is not stated (80 C PVC is common, recalled). Their slack lies in the neck round the hat at 80 to 96 C on induction.
- **Fix:** add the wire's temperature rating to gate G4. If it is 80 C, order 105 C cable assemblies or keep the slack away from the hat (in the head's D-spaces).

### 24. Minor: charge currents quoted from the old design

- **Where:** 5.2 ("1.0 A, 0.5 A above 38 C").
- **What is wrong:** the head-board design B2 removed the switched ISET resistor: 0.89 A on a wall charger, about 0.41 A on the USB500 limit [HB 3.2].
- **Fix:** quote 0.89 / 0.41 A, or put the ISET switch back.

### 25. Minor: small control points (each a one-line fix in the firmware or board notes)

- The MCF8316A's address 0x01 is in the reserved block 0x00 to 0x07, which most scanners skip. `i2c scan` and the start-up self-test must probe it explicitly.
- GPIO8 (SDA) is a strapping pin. A slave held mid-read through a reset holds it low, which blocks download mode (normal boot is not affected). Clock nine pulses on SCL at start, and say in 5.11 item 17 to unplug the pack if download mode will not start.
- The ESP32-C3 has no pulse-counter unit. Measure FG (up to 1,400 Hz) with a GPIO interrupt or the RMT receiver.
- GPIO21 is the boot ROM's serial output and toggles the SPEED wire at reset. This is harmless, because the driver is unpowered then and 10 kΩ limits the current to 0.3 mA.
- With the fan off but +3V3_SW on, a high Hall output feeds 3.3 V through 1 kΩ into DRVOFF of an unpowered driver. Whether that pin clamps to AVDD (which would partly power the driver's bus isolator) is UNCONFIRMED: board job, datasheet.
- With the cartridge out, the firmware should also drop FAN_EN, so that the converter and the driver do not idle at 0.2 to 0.4 W with no air (5.10, first row).

### 26. Minor: two pack connectors in parallel

- **Where:** 5.2 ("J1 and J2 in parallel ... only one pack connector is ever used at a time").
- **What is wrong:** if both are used (one reversed), the two packs short each other through the connector copper, before the fuse and the reverse-polarity transistor. Only the packs' own protection boards act.
- **Fix:** put the 5 A fuse and the reverse-polarity transistor in each branch, or make the guide's meter step check that the other connector is empty. A silkscreen line on the board too.

---

## Numbers recomputed and found right

Each was recomputed in my script from the source named, not taken from the author's script.

| What | Document | Mine | Source of the inputs |
|---|---|---|---|
| System pressure, clean, Low / Medium / High | 97 / 136 / 232 Pa | 97.0 / 136.0 / 232.2 | v2_fix.md budget + pack, nozzle, slots, carbon |
| System pressure, filter due | 144 / 194 / 313 Pa | 143.6 / 194.1 / 312.7 | same |
| Pleat media loss at Medium against the 46 Pa @ 5.3 cm/s rule | (58.2 Pa in the model) | 58.6 Pa from the flat-sheet rule and the viscosity at 72 C | R5 rule |
| Gas rows: 125 C and 150 C at the fan | 116-401 Pa, 126-438 Pa | same to 1 Pa | R3 method re-derived |
| Wheel speed, clean / due | 4,295 / 5,116 / 6,756 rpm; 5,037 / 5,887 / 7,557 | identical | fans.json custom_bc80_v2 × 0.85 |
| Motor current, motor loss, driver loss, W at 9 V (all twelve rows of 4.2) | e.g. Medium 0.81 A rms, 0.99 W, 0.35 W, 3.32 W | identical | R6 motor data; torque and back-EMF formulas re-derived |
| Second source at Low / Medium / High | 0.77 / 1.05 / 1.73 A rms | 0.77 / 1.05 / 1.73 | R6 |
| Supply for the 30 % headroom | 9.02 V cautious, 7.9 realistic | 9.02 / 7.93; second source 7.03 / 6.24 | R6 method |
| Headroom speed, electrical frequency, MAX_SPEED | 12,016 rpm, 1,402 Hz (< 1,500), 8,404 | 12,016, 1,402, 8,404 = 1,400.7 Hz | R6, R10 4.6 |
| Feedback divider | 9.0 V | 8.997 V | TPS61088 VREF 1.204 V [PB] |
| Path resistance | 202 mΩ (192 in the head) | 202 / 192; pack leads 2 × 153 mm × 26 AWG = 41 mΩ; supply wires 11.6 mΩ + contacts | R7, wire tables |
| Battery current, fan-board heat, head heat at Low / Medium / High (3.7 V) | 0.67 / 1.08 / 2.00 A; 0.49 / 0.69 / 1.23 W; 0.17 / 0.32 / 0.89 W | identical; Medium at 3.9 and 3.3 V also | |
| High at the 2.0 A limit | 5.7 / 5.6 / 5.3 L/s clean, 5.2 / 5.0 / 4.8 due | 5.70 / 5.56 / 5.27; 5.16 / 5.03 / 4.77 | |
| 0.6 W in the head at High | 1.58 A, 5.1 L/s | 1.58 A, 5.14 L/s | |
| Gas 150 C at the fan | Medium held to about 3.4 V; High 4.6 / 4.5 / 4.3 L/s | Medium full to 3.4 V (99 %); High 4.63 / 4.46 / 4.28 | |
| Runtime, USE / Jauch | 3.1 / 1.9 / 1.0 h, 6.8 cooks; 2.0 / 1.2 / 0.7 h, 4.4 | identical | |
| Hat on induction (document method: no heat taken upward) | 88 / 83 / 82 C (91 / 88 / 88) | 88.2 / 83.5 / 81.7 (91.3 / 87.7 / 88.4) | B7 gap coefficient; R6 motor paths |
| Hottest fan-board parts at High | driver about 102, step-up about 103, inductor about 100 C | 102 / 104 / 102 (est.) | |
| Neck-bore conductance | 15.6 mW/K | 15.5 + 0.9 (kidney slots) mW/K; Rayleigh number about 150, far below 1,708: conduction only | still-air and aerogel layers |
| Cell steady, document's assumptions | 57.7 / 53.9 / 54.3 C | 57.8 / 53.9 / 54.1 (four-part model) | B7 air and coefficients |
| Cell with outside convection × 3 and × 5 (induction) | Medium moves under 1 K | Medium 55.3 at × 1, × 3 and × 5 (as built) | |
| Gas pocket, document basis | 15 / 10 / 7 min to 55 C; 20 / 13 / 9 to 60 C | 15.1 / 10.7 / 7.7; 19.1 / 12.9 / 9.1 | gas_interior.md exhaust 149.7 C at 130.5 C in |
| Hat rule on gas | fires at about 100 C of exhaust | about 98 C of gas at the fan | |
| Balance force and weight | 0.89 N for 1 g·mm at 9,000 rpm; 8.3 mg at r 24 | 0.89 N; 8.3 mg | |
| I2C addresses | 0x58, 0x19, 0x40, 0x48, 0x49, 0x01: no clash | no clash | |
| I2C rise time | about 460 ns at 100 kHz | 526 ns with four isolator transistors on the cable side (limit 1,000 ns) | |
| Pin map | 15 pins | 15 of the module's 15, none twice; analogue inputs on ADC1 (GPIO0, 1, 3); USB on GPIO18/19; strapping pins GPIO2 and GPIO8 held high by the I2C pull-ups, GPIO9 by the BOOT pull-up | ESP32-C3 [recalled] |
| Bus isolators | unpowered fan board or driver cannot hold the bus | correct with the orientation of B2 (gate on the switched side's supply, source on that side) [HB 3.7] | |
| Interlock levels | Hall low: DRVOFF low | 0.30 V with the cartridge in; 3.3 V out; open cable: high (off) | |
| Thermostat | 130 C on the hat | 29 K or more above the hottest induction hat (pessimistic 96 C) to its earliest opening (125 C) | |
| Magnets (N52SH, 150 C) | | 89 C pessimistic on induction; 112 C when the hat rule fires on gas; 144 C at 130 C of gas if that rule were missing | R6 |
| Wheel under centrifugal load | | hoop stress 0.8 MPa at High, 1.4 at 9,000 rpm, 2.6 at 12,000 (PA12 about 10 MPa at 130 C, est.); lip grows 0.05-0.15 mm against 1.09 mm worst clearance | |
| The 8 W point the task asked about | (not used: the limit is 2.0 A) | 8 W at 9 V would draw 2.5 A from a full cell, 2.9 A at 3.7 V and 4.0 A at 3.1 V, with 1.3 to 3.2 W in the head: far over the head's limits. The 2.0 A limit (5.0 to 6.2 W at 9 V) is the right choice | |

The document is also right, and honest, in stating that High at 2.0 A puts 0.89 W in the head, over the 0.6 W ruling (D-4), and that High falls 5 to 20 % short of 6 L/s (D-5).

## What this check could not settle (UNCONFIRMED; for the bench or the datasheets)

- Every motor figure (resistance, iron loss, inductance) is an estimate until gate G1. The fan curve is a target derated by 15 %, and the 30 % headroom covers that.
- The wheel's back-plate film coefficient (60 to 200 W/m²K), the cell-to-shell coupling (0.12 to 0.25 W/K) and the board-to-shell coupling (0.10 to 0.25 W/K for the posts) are my estimates. They set the spread in finding 4. The dummy-pack test T3 measures the real values.
- BQ24075 TS details (75 µA, 0.30 to 2.10 V) are as recalled in the head-board note. Finding 2 holds for any TS front end, because an extra pull-up always moves the window.
- The MCF8316A's I2C behaviour while running is reported by users, not by TI. The fix in finding 3 removes the dependence either way.
- Jauch pack discharge and PTC data, USE pack maximum discharge (R7), cable insulation rating, LIS2DH12 rate tolerance.

## Files

| File | What |
|---|---|
| `proto/docs/review/P1_r2_check_power.py` | My check script (standard library only) |
| `proto/docs/review/P1_r2_check_power.out` | Its output, every number above |
| `proto/docs/review/P1_r2_check_power.md` | This report |
| `proto/docs/review/P1_r2_check_power_WORKLOG.md` | Work log (restart notes) |
