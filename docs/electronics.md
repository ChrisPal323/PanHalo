# PanHalo V2: Electronics (E1)

Document E1, revision 4. Date: 23 November 2026. Status: build guide and design description, aligned with spec revision D3 (the spec is now at D4 with the same section numbers; the D4 cross-document audit of 23 November checked this document's cross-references against it) and the lead's rulings in sections 3, 9, 12.1, 12.3 and 12.4. **Nothing in it has been measured yet.** Every current, temperature, runtime and threshold below is an estimate or a starting value until the tests named next to it have been run.

Inputs: `V2_lead_decisions.md` (binding; this revision applies sections 3, 9.3, 9.4, 9.5, 9.6, 9.7, 11 item 2 and 12.1 items 3 to 7), `V2_design_spec.md` (revision D3; sections 4.4, 5.1, 5.3, 6.3, 6.4, 7.6, 7.7, 9.3 and its Issues), `design_facts.json`, `BOM_and_cost.md` (cost authority, lead 9.1), research P01, P03, K08 (with its audit notes), K09, K10, K11, K14, the exterior airflow study `analysis/cfd/fix/exterior_results.md` and its warm-cap cases (`analysis/cfd/fix/cases/fix_a30_*`), the 1-D model re-run on the final geometry `analysis/model/results/v2_fix.md` (lead 12.4), CAD's hub-space study `docs/_d4_pending/hub_space_from_cad.md`, and the sizing script `analysis/spec_v2/v3_spec_sizing.py` (results in `v3_spec_results.json`). New numbers in revisions 3 and 4 (test-plug resistors, head and fan-board heat, the head heat balance, cell temperatures, charge times) come from `firmware/host_test/e1_rev3_calcs.py`; run it with `python3` to reproduce them (the revision 4 parts are its sections R4-1 to R4-8).

Companion file: `firmware/panhalo_proto/panhalo_proto.ino` (the prototype firmware, version 0.4, Part A section A12).

**New in revision 4, in plain words.**
- **Medium is now 4.0 L/s** (lead 12.4), and the prototype firmware starts there. With the Rev A blower (7530) that means Medium and High both run it flat out.
- **The grip head runs warmer than revision 3 said.** The top of the drum sits under the exhaust and warms to about 62-70 °C at Medium. It heats the head from below: through the neck, by radiation onto the head's underside, and by warming the air beside and under the head. The head now comes out about 50-53 °C in still air at Medium, not 48-49 °C (B7).
- **The fan's power board in production moves to the foot of the neck,** on a small aluminium plate moulded into the top of the drum (B6). Above it sits a heat shield: a reflective film across the neck. The underside of the head gets a reflective finish. Without those two, the head would run about 2-4 K hotter.
- **The S1 dummy-cell test changes again (A10).** It now runs with the production heat sources: the 0.3 W head heater, a second heater standing in for the fan board at the foot of the neck, and the heat shield and reflective underside fitted. On these estimates it passes: about 5 K to spare after 20 minutes at Medium, but only about 2.5 K (under 1 K in the pessimistic case) after an hour at Low with the step-up. That counts as marginal, so **the taped-seam experiment (S5) is run on Rev A in any case** (lead 12.6 item 6).
- **The warm-cell speed-up now goes from Low to Medium only** (lead 12.6 item 5). Above 52 °C a lid at Low runs Medium; at Medium and High nothing changes, because going to High does not reliably cool the cell. The 85 °C exhaust speed-up can still go to High.
- **Rev B logs two more temperatures in every thermal test** (lead 12.6 item 12): the top of the drum beside the neck, and the air under the rim of the head (A7).

**New in revision 3, in plain words (lead 12.1).** The clean-air outlet now points 30 degrees up. That keeps exhaust out of the fresh-air gap, but it leaves a pocket of warm air round the grip head where the cell lives: about 47 °C at Medium, 40 °C at High and 54 °C at Low in still air (estimates). What this means for you:
- **The firmware (version 0.4) speeds the fan up one step when the cell passes 52 °C** and goes back below 48 °C. A faster fan makes the exhaust and the pocket cooler. You will see one more ring segment; the cell limits (55 °C test abort, 65 °C stop) are unchanged (A12.2).
- **A lid put on the charger hot now waits to charge** (one white segment breathing slowly) and starts by itself once the cell is between 5 and 43 °C. While the cell is above 38 °C it charges at half rate, so the charger's own heat does not push it back out. Both need the charger's enable wire (W20). **Wire W20 if your charger board brings the CE pad out.** Without it the old red "unplug the charger" warning stays and there is no half rate (A8).
- **Buy four more 1 % resistors for the NTC test plug: 3.16 kΩ, 4.12 kΩ, 5.23 kΩ and 5.9 kΩ** (A3, A9 stages 7 and 8), **and an 82 Ω 2 W resistor** for the dummy-cell heater (A10).
- **The dummy-cell test S1 is new (lead 12.1, revised; set-up extended in revision 4, see above):** the dummy cell sits in the head with a 0.3 W heater resistor beside it standing in for the head electronics. In still air it must stay under 48 °C after a 20-minute cook at Medium, and under 55 °C after 60 minutes at any speed, where, in the Low run, you press the button once to go up to Medium when the dummy reads 52 °C (that is what the firmware does; it never steps above Medium, lead 12.6). Only then does a live cell go in the head (A10, A11 rule 6).
- **For the production board (Part B):** the fan's power electronics move out of the grip head (to the foot of the neck since revision 4), so the head stays cooler; the head may release at most 0.3 W at Medium.
- **Gas hobs are not validated** by the airflow study. Until the Rev A gas test has run, the lid is simulated for induction, ceramic and electric hobs only (A11 rule 19).

**How parts and prices are tagged**

| Tag | Meaning |
|---|---|
| **[web]** | Seen on a live listing in a web-checked report (P01, P03). The report is named. |
| **[recalled]** | From engineering memory or a knowledge report (K08, K11). Check before you buy or lay out a board. |
| **[unverified]** | A guess, an inferred value, or a part nobody has checked. Treat it as a placeholder. |
| **(est.)** | A calculation in this document or in the spec scripts. As good as its inputs. |

Test IDs: F0-F3, A1-A14, S1-S7, E1, E2, U1 and G1 are the spec's tests (spec D4 section 9.3, the home of every test ID and pass number). This document's own sections are also numbered A1 to A12 and B1 to B9, so read an A-number by its context. E3-E10 are the electrical bench tests in K08 section 8.9 (E3 runtime, E6 charge profile, E9 low-battery behaviour, E10 fault injection).

---

## Do this first, in order

1. **Read the safety rules (A11).** Get a lithium charging bag, a metal tray or tile, a metal pot with a lid, a fire extinguisher, and a bench supply with a current limit before any cell arrives.
2. **Order the parts in A3** (and the Rev B fan set in A6). `BOM_and_cost.md` section 3 holds the line-by-line lists and the prices. Order two of every cheap part.
3. **Install the Arduino tools and compile the firmware (A12.1).** It has not been compiled for the XIAO yet (version 0.4 neither: no Arduino tools were available where it was written). Fix whatever the first compile reports before you build anything.
4. **Check each module alone on the bench supply (A9, stage 1).** No cell on the bench. Write down the two measurements the reports could not confirm: the boost output with EN low, and the charger's LOAD voltage on USB. **If the 12 V boost's output with EN low is not near 0 V, fit the high-side switch Q5 (lead 9.6; A4) before any cooking test.**
5. **Build the interface board and check it unpowered, then on 5 V (A9, stages 2 and 3).**
6. **Run the whole power chain on the bench supply and prove the hardware interlocks (A9, stage 4).** Hold the XIAO in reset, then in its bootloader, then take it out with the power off: each time the fan rail must stay off.
7. **Run the fan on the bench supply and set the speed constants on the flow rig (A9, stage 5; test A1).** Medium starts at 4.0 L/s (lead 12.4). Take the duties from the hot run, not the cold one.
8. **Build the battery assembly, connect the cell for the first time, and do the first attended charge (A9, stages 6 and 7).** Anything near the lid uses a flat-top Samsung 30Q with its own 1S protection board (lead 9.5).
9. **Run the fault checks with the NTC test plug (A9, stage 8; test E10).**
10. **Rev A cooking tests with the electronics in a pod on the counter and a dummy cell in the head (A10).** Electric or induction only. Log the dummy-cell (head), make-up air (inlet gap) and exhaust temperatures on every run: they set the 52 °C step-up threshold. Run S1 with the 0.3 W heater as A10 describes (lead 12.1). **No gas cooking with the fire stop enabled until the gas-stove test A3 has set its thresholds (lead 9.4).** The A3 gas run itself uses the log-only mode (A12.4), the dummy cell, a second person and the fire kit.
11. **Rev B runs tethered from the Rev A electronics box until the in-head board arrives (lead 9.7; A10).** Its fan is the printed wheel on a small outrunner with a sensorless ESC, or the 7530 under the taller cap (A6).
12. **Start the in-head board from Part B** once A3 (heat) and S1 (cell in use) have given numbers. The lead has ruled on the LEDs, the pack connector, the load switch, the MCU size and the icons (9.6), so Part B now follows those. It is still a block-by-block description, not a board design: it needs schematic capture and layout before a board house can quote it.

---

# Part A. Prototype electronics (Rev A and Rev B)

## A1. Rules this build follows

- **Power parts are only the modules P03 web-confirmed:** Adafruit bq24074 charger (#4755), Pololu U3V70F12 and U3V70F5 boosts, Seeed XIAO RP2040, Keystone 1043 holder (spec 4.4, 5.3.3).
- **The cell (lead 9.5).** A 30Q-class cell (discharge rated to 75 °C) with protection rated 5 A or more. No protected 30Q was found for sale (P03), so use the lead's fallback: a flat-top Samsung 30Q plus a separate 1S protection board (PB1). The protected Samsung 35E is for cold bench work only: it is rated to 60 °C on discharge and 45 °C on charge.
- **No TP4056/DW01 charger modules and no MT3608 or XL6009 boost boards.** The DW01 + single-8205A protection trips at 3.0 to 3.6 A, the MT3608 manages about 3.6 W at 12 V, and the XL6009 needs at least 5 V in (P03, K08).
- **The fan never runs while USB power is present** (spec R17). A hardware gate does it; the firmware repeats it.
- **"Off" is a true off (lead 9.6).** A pull-down resistor holds the boost enable low with the XIAO missing, unpowered, resetting or erased. That stops the fan only if the boost disconnects its output when disabled, which nobody has confirmed (K08 audit). A9 stage 1 measures it. If the boost passes the cell voltage through, fit the high-side P-MOSFET switch Q5 in its supply (A4). Every interlock then acts on Q5 too.
- **Bench supply first, cell last.** Every module and every interlock is proven on the bench supply before a cell is connected.
- **Dummy cell first; live-cell tests abort at 55 °C (lead 9.5, 12.1).** Every new thermal situation runs first with the aluminium dummy cell, and a live cell goes in the head only after the dummy has passed S1 as restated by lead 12.1 (A11 rule 6). A live-cell test stops when the cell reads 55 °C (the log shows `CELL_55_ABORT_TEST`).
- **Gas (lead 9.4).** The fire-stop thresholds (150 °C level, rate trip armed above 120 °C) are provisional. No gas cooking with the fire stop enabled until test A3 has set them.
- **Silicone-insulated wire only anywhere near the lid.** PVC softens at 80 to 105 °C (K08).

## A2. Block diagram

```
  BATTERY ASSEMBLY (unplugs at J1)
  +-------------------------------------------------------------------------+
  | Flat-top Samsung 30Q in Keystone 1043 (H1), with 1S protection board PB1 |
  |   cell (+) --F1 5 A blade fuse (within 50 mm)--TCO1 72 C--PB1 B+ = P+ ---+--> J1 XT30 (+)
  |   cell (-) --PB1 B-        PB1 P- (switched minus) ---------------------+--> J1 XT30 (-)
  |   (protected 35E for cold bench work: no PB1; cell (-) straight to J1)   |
  |   RT2 cell NTC (to XIAO)   RT3 cell NTC (to charger TS)   TCO1           |
  |   all taped to the can                                                   |
  +-------------------------------------------------------------------------+
                 |
            SW1 master switch (>= 5 A DC)
                 |
            BAT+ bus (3.0-4.2 V) ---------------------------------------------> R8/R9 -> A2 (cell voltage)
                 |                              |
   +-------------+                              Q5 P-MOSFET high-side switch (fit if stage 1 fails):
   |                                            gate R19 100 k to BAT+, pulled low by Q6 from the EN node
   U1 Adafruit bq24074 #4755                    |
   USB-C in                                     U2 Pololu U3V70F12 (fan rail)
   BAT  <- BAT+ bus                             VIN <- BAT+ bus (or Q5 drain)
   TS   <- RT3                                  EN  <- EN node: D7 via R1 1 k, R2 4.7 k to GND,
   CE   <- D4 (optional)                               Q1 (Hall: on = no cartridge) pulls low,
   IN (VBUS) ---+                                      Q2 (VBUS present) pulls low; Q6 gate (if Q5 fitted)
   LOAD --+     |                               VOUT +12 V --> umbilical --> TH1 170 C --> FAN +
          |     +--> R4/R5 --> Q2 gate (hardware "no fan on USB")       FAN tach --> D5
          |     +--> R6/R7 --> A3 (USB present, firmware)               FAN PWM  <-- Q3 <-- D6
          |                                             (2-wire fan: FAN - <-- Q4 <-- D6)
          |                                             (RC ESC: signal <-- R23 <-- D6, on J9)
   U3 Pololu U3V70F5 (logic rail, always on with SW1)
   VIN <- LOAD,  VOUT +5 V --D1 1N5817--> XIAO 5V pad
                           --D2 1N4001--> 24-pixel ring VDD (about 4.3 V, so 3.3 V data is valid)

   U4 XIAO RP2040: A0 exhaust NTC (RT1, 2.2 k pull-up)   A1 cell NTC (RT2, 10 k pull-up)
                   A2 cell voltage   A3 VBUS   D4 charger CE   D5 tach   D6 fan PWM / 2-wire switch / ESC
                   D7 fan rail enable   D8 ring data (330 ohm)   D9 button   D10 Hall (cartridge)
   One ground star point at U2's GND pad. With PB1 fitted, ground is PB1's P- side.
```

Why two boosts: U2 makes the 12 V the prototype fans need (no catalog blower has a 5 V winding, P01, and the hobby ESC runs from a 3S-class supply [recalled]). U3 makes a steady 5 V for the XIAO and the ring, so the XIAO's 3.3 V (and its ADC reference) does not sag with the cell. The production rail is 5 V.

Why the fan boost takes its input from the cell side and not from the charger's LOAD pin: P03 did not confirm how much current the bq24074 can pass from the battery to LOAD (K08 audit, VERIFY-NEXT 29), and the 7530 near full speed draws up to about 3.4 A from the cell (A6). Feeding U2 from the BAT+ bus keeps the fan current out of the charger. The fan is hardware-blocked whenever USB is present, so this does not disturb charging.

## A3. Module and parts list

Prices are single-quantity USD as listed in the reports. Confirm on the page at checkout. `BOM_and_cost.md` section 3 carries the same items with their BOM numbers (RA-, RB-).

**Core modules**

| Ref | Item | Exact product | Qty | Price | Status and notes |
|---|---|---|---|---|---|
| BT1 | Cell for cold bench work | Samsung 35E 3,500 mAh 18650, **protected, button top** (18650BatteryStore; same cell at IMR Batteries) | 1 | $11.99 | [web, P03 #1]. Protection trips at 10 A. **Discharge rated to 60 °C, charge to 45 °C only:** bench and pod, never over a pan, never in the head. |
| BT1-H | Cell for everything near the lid (lead D7, 9.5) | Samsung 30Q 3,000 mAh 18650, **flat top** (bare) | 2 | typ. $5-8 [unverified] | Rating [web, P03 #1b, §3.1]: discharge to 75 °C. **Never without PB1.** A flat top is 65 mm long, which suits the 1043 [recalled]. |
| PB1 | 1S protection board for the 30Q | Over-current trip **5 A or more** (lead 9.5), under-voltage about 2.8 V; not a DW01 + single-8205A board | 2 | about $4 [unverified] | Not scouted (BOM RA-11). Read the trip current on the seller's page or datasheet before buying. |
| BT0 | Dummy cell | 18 × 65 mm aluminium slug (cut from 18 mm round bar) with a thermocouple taped on. **Never a dead or discharged Li-ion cell**: it still holds electrolyte and can vent when heated (K11 13.3) | 1 | - | For every first run in a new thermal situation (K08 8.1, spec S1). |
| H1 | Cell holder | Keystone 1043, through-hole pins (DigiKey 36-1043-ND) | 2 | $2.90 | [web, P03 #2]. K08 recalls it as a 65 mm holder: the flat-top 30Q should fit; a 69-70 mm protected 35E may not. Check on arrival (A9 stage 6). |
| U1 | Charger with power path | Adafruit "Universal USB / DC / Solar Lithium Ion/Polymer charger - bq24074", PID 4755 | 1 | $14.95 | Price and stock [web, P03 #3]. USB-C, the TS resistor, charge-current setting and pad names are [recalled]: read the Adafruit guide before cutting anything. |
| U2 | 12 V fan rail | Pololu 12 V step-up U3V70F12 (#2895) | 1 | $22.95 | [web, P03 #5]: input 6 A continuous, 7 A for seconds, 10 A instantaneous. The EN pin's 100 k pull-up and 0.4 V "off" threshold were confirmed only for the U3V70F5 (P03 #4); assumed the same here [recalled]. Whether EN disconnects the output is not confirmed (A9 stage 1). |
| U3 | 5 V logic rail | Pololu 5 V step-up U3V70F5 (#2891) | 1 | about $20-23 | Specs [web, P03 #4]: VIN 2.9 V to VOUT, EN has a 100 k pull-up, EN below 0.4 V = off. Price [recalled]. |
| U4 | Controller | Seeed Studio XIAO RP2040 | 2 | about $5.40 | [web, P03 #7]. Not the "Plus" version as a charger: its charger is about 200 mA. |
| RT1 | Exhaust NTC | Analog Technologies ATH10K1R25 glass bead, 10 k 1 %, B3950, -40 to 270 °C (DigiKey) | 2 | not captured | [web, P03 #10]. Fit PTFE or glass-fibre sleeving on its leads. |
| RT2, RT3 | Cell NTCs | Adafruit 10K precision epoxy thermistor, 3950, 1 % | 3 | about $4 [recalled]; $8.20 at a reseller [web] | [web, P03 #10]. **PVC leads: cell use only, never in the air path.** |
| TCO1 | Cell thermal cut-off | Bourns Mini-Breaker SC72AAA, 72 °C, resets at about 40 °C, 28 V DC, 25 A | 2 | not captured | [web, P03 #11]. SMD body: wire it on the bench before it goes near a cell. Lead 9.5 asks for a resettable 72-77 °C cut-off. |
| F1 | Fuse | ATM in-line blade fuse holder on 16 AWG leads, 5 A fast fuses (plus 3 A and 4 A spares) | 1 + 5 | about $14 kit | [recalled, K08 P3]. 5 A as in lead 9.5, spec 4.4 and the BOM (RA-18). K08 §8.7 says 4 A for work up to 8 W; this build's 7530 draws up to about 3.4 A, so it uses 5 A (A7; Issue 20). Never fit a bigger fuse. |
| RING1 | Halo (lead 9.6) | Adafruit NeoPixel Ring, **24** × 5050 RGBW, 65.5 mm OD | 1 per unit | $19.95 | [web, P03 #8]. 8 pixels per segment (A12.1, section 6 of the sketch). The RGB version ($16.95 [web]) also works: set `RING_IS_RGBW = false`. |
| SW2 | Button | Adafruit 16 mm rugged metal pushbutton, momentary (PID 559, 481 or 3350) | 1 | about $5-7 [recalled] | Part [web, P03 #9]. Use the normally-open contact. |
| HS1 | Cartridge sensor | Micropower omnipolar Hall switch, 1.65-5.5 V, open-drain output that goes low near a magnet (for example the TI DRV5032 family; check the variant's output type), on a small breakout | 2 | about $1-3 | [unverified]: not in P03. |
| MAG | Magnet | N42SH disc magnet, about 6 × 2 mm | 4 | - | Grade from the spec; size [unverified]. Glue into the cartridge chimney rim mock-up 2-4 mm from HS1. |
| TH1 | Fire thermostat | Normally-closed bimetal thermostat, **170 °C**, ≥ 2 A DC (KSD9700 / KSD301 class); buy a spread (150, 170, 190 °C) per K11 | 3 | $1-2 [recalled] | [unverified]: P03 only confirmed a **65 °C** KSD9700. These sense by contact, not air (P03). |
| SW1 | Master switch | Rocker or toggle, ≥ 5 A at 12 V DC | 1 | about $3 | [recalled] commodity. |

**Interface board and wiring** (commodity parts, [recalled] unless noted)

| Ref | Part | Qty |
|---|---|---|
| Q1, Q2, Q3, Q6 | BSS138 N-MOSFET on SOT-23-to-DIP adapters (2N7002 is the alternate) | 5 (one spare) |
| Q4 | IRLB8721 logic-level N-MOSFET, TO-220 (only for the 2-wire V1 blower) | 1 |
| Q5 | Logic-level power P-MOSFET for the high-side switch: R_DS(on) 30 mΩ or less at V_GS = −2.5 V, V_DS −20 V or more, continuous current 8 A or more, SO-8 on an adapter or TO-220. **Part not chosen [unverified]** (BOM RA-46 asks for at least 20 V and 3 A; take the margin above) | 1 (fit only if stage 1 fails) |
| D1, D3 | 1N5817 Schottky | 3 |
| D2 | 1N4001 silicon diode | 2 |
| R | 1 % metal film: 100 Ω ×2, 330 Ω ×2, 1 k ×2, 2.2 k, 4.7 k ×2, 10 k ×4, 22 k, 33 k, 100 k ×7 | kit |
| C | Ceramic 1 nF, 100 nF ×6; electrolytic 100 µF 10 V and 100 µF 25 V, both rated 105 °C | kit |
| J1 | XT30 connector pairs (battery side gets the female, shrouded half). Rated well above 3 A per contact [recalled]; never JST-PH on the pack (lead 9.6) | 2 pairs |
| J2-J9 | JST-XH headers and pre-crimped pigtails, 2-, 3- and 4-pin | set |
| JP1 | 2-pin header and jumper (cartridge interlock bypass for the flow rig) | 1 |
| - | NTC test plug: 1 % resistors 10 k, 5.9 k, 5.23 k, 4.12 k, 3.9 k, 3.3 k, 3.16 k, 2.7 k, 2.2 k, 1.8 k, 1.0 k, 560 Ω, 330 Ω, 180 Ω, and 33 k for the charger check, each on its own JST-XH 2-pin pigtail. New in revision 3 (E96 values): 4.12 k and 3.16 k for the cell step-up (A9 stage 8), 5.23 k and 5.9 k for the charge fold-back (A9 stage 7) | 1 set |
| RH | S1 head heater: 82 Ω, 2 W metal-oxide or wirewound resistor (0.30 W at 4.95 V), on a scrap of FR-4 the size of one head-board half, with a 26 AWG silicone pair; the bench supply's second channel | 2 |
| RF | S1 fan-board stand-in (revision 4): 22 Ω, 5 W wirewound resistor glued with thermal adhesive to an aluminium disc Ø33 × 1.5 (or the Ø40 plate), with a 24 AWG silicone pair; a second bench supply: 2.6 V for 0.3 W (Low), 3.3 V for 0.5 W (Medium), 5.4 V for 1.35 W (High) | 1 |
| SH | Neck heat shield (revision 4): aluminised polyimide film, aluminised both sides, 25-50 µm, a Ø46.5 disc on a printed PPS or PETG ring, with a 13 × 1.5 mm slot for the flex and a notch for the USB-C tail (B6) | 2 |
| UF | Low-emissivity film for the head underside (revision 4): aluminised polyimide or aluminium tape, adhesive-backed, an annulus r 25-37 mm | 1 roll |
| - | Perfboard, female headers for the XIAO, heat-shrink, Kapton tape, fish paper, braided sleeving, acrylic conformal spray | - |
| - | Silicone-insulated stranded wire, 20, 22 and 26 AWG, in black, red, orange, white, yellow, blue, green, grey, brown, purple | 3 kits |

**Fans** (P01; details in A6): the founder's V1 blower (own); Same Sky CBM-7530BF-150-493-22 (the -20 sibling is SGD 29.74, about $23, on DigiKey SG [web, P01]; no USD listing of the -22 was seen); for Rev B, a printed 80 mm wheel on a hobby outrunner with a sensorless ESC (2212-class 920 KV motor and 30 A ESC, $66.86 for four sets on eBay [web, P01 §3.6]); the Nidec 24H055M020 class motor, $13.49-18.81 on eBay [web, P01], as a bench option. The Delta BFB1012VH-AF00 bench blower for the filter rig is a required purchase (lead 9.7) but never connects to this board (A6).

**Bench power**: 0-30 V, 5 A bench supply with current limit [recalled, K08 P17]; 12 V 2 A adapter for the V1 blower; 24 V adapter or a second bench channel for the Nidec (current not known [unverified]); a 12 V supply of at least 2 A for the Delta (1.5 A rated [web, P01]).

**Budget (est.).**
- One of each core item: about $145-160. Spec 4.4's earlier "about $130" predates the 24-pixel ring and PB1.
- The quantities listed above (spares of the cells, NTCs, cut-offs, thermostats, PB1 and the XIAO): about $185-235. Several prices are [recalled] or [unverified].
- Interface parts, Q5, connectors, three wire kits, perfboard, Kapton, fish paper and conformal spray: about $105-135 (K08 8.2 prices).
- **Plan on about $290-370 for the electronics**, before fans, the bench supply and instruments. `BOM_and_cost.md` section 3 is the authority for what you actually spend.

## A4. The interface board

One small perfboard carries the XIAO (in a socket, so it can be pulled out for the "MCU missing" test) and everything that is not a module.

| Ref | Value | From | To | Job |
|---|---|---|---|---|
| R1 | 1 k | XIAO D7 | EN node (U2 EN) | Fan rail enable. HIGH = on. |
| R2 | 4.7 k | EN node | GND | Holds EN at about 0.19 V (est.) against U2's internal 100 k pull-up: fan rail **off** without the XIAO. |
| Q1 | BSS138 | drain: EN node; source: GND | gate: Hall node | Hardware cartridge interlock: no magnet, Q1 on, rail off. |
| R3 | 10 k | Hall node | XIAO 3V3 | Pull-up for the Hall switch's open-drain output (also read on D10). |
| JP1 | jumper | Hall node | GND | Interlock bypass for rig runs **without** a cartridge. Label it. Remove it before any cooking. |
| Q2 | BSS138 | drain: EN node; source: GND | gate: VBUS divider | Hardware "no fan on USB". |
| R4, R5 | 10 k / 22 k | VBUS | Q2 gate / GND | 3.4 V on the gate at 5 V VBUS; 13.8 V at a faulty 20 V source, still inside the FET's gate rating (est.). |
| R6, R7, C1 | 100 k / 33 k, 100 nF | VBUS | XIAO A3 / GND | USB present for the firmware: 1.24 V at 5 V (est.). A 20 V fault puts about 5 V on the pin through 25 k; the pin clamp takes about 50 µA. |
| R8, R9, C2 | 100 k / 100 k, 100 nF | BAT+ bus | XIAO A2 / GND | Cell voltage ÷ 2. Draws 21 µA: unplug J1 for storage. |
| R10, C3 | 2.2 k 1 %, 100 nF | XIAO 3V3 | XIAO A0 (RT1 to GND) | Exhaust NTC. 2.2 k gives about 7 to 36 ADC counts per kelvin from 25 to 150 °C (est.): still about 7 at the 150 °C fire level. |
| R11, C4 | 10 k 1 %, 100 nF | XIAO 3V3 | XIAO A1 (RT2 to GND) | Cell NTC. |
| R12, R13 | 100 Ω, 100 k | XIAO D6 | Q3 gate / GND | 4-wire PWM driver. |
| Q3 | BSS138 | drain: fan PWM wire (J2-4); source: GND | gate | Open drain, so the fan's own pull-up sets the level and no 5 V reaches the RP2040. It inverts; the firmware allows for that. While the fan is off the firmware holds Q3 on (PWM wire low = 0 %), so a boost that leaks the cell voltage through does not also tell the fan to run flat out. With the XIAO missing or in reset, Q3 is off and the wire floats high (100 %): only the rail interlock holds the fan off then. |
| R14, R15 | 100 Ω, 100 k | XIAO D6 | Q4 gate / GND | 2-wire fan switch. |
| Q4 | IRLB8721 | drain: J3-2 (fan minus); source: GND | gate | Low-side on/off switch for the V1 blower only. |
| D3 | 1N5817 | anode J3-2, cathode J3-1 | - | Catches the lead inductance kick when Q4 opens. |
| R16, R17, C5 | 10 k, 4.7 k, 1 nF | tach node T to 3V3 (R16); T to D5 (R17); D5 to GND (C5) | - | Tach pull-up on the fan side of the series resistor (K08 8.4). |
| R18 | 330 Ω | XIAO D8 | ring DIN | Data line damping. |
| D1 | 1N5817 | +5 V logic | XIAO 5V pad | Stops a laptop on the XIAO's USB from back-feeding U3. The XIAO's 5V pad is wired straight to its USB VBUS [recalled]. |
| D2 | 1N4001 | +5 V logic | ring VDD | Drops the ring supply to about 4.3 V so the XIAO's 3.3 V data meets the LEDs' 0.7 × VDD input threshold [recalled]. |
| C6 | 100 µF 10 V | ring VDD | GND | At the ring. |
| C7 | 100 nF | XIAO D9 | GND | Button filter (optional). |
| **Q5** | P-MOSFET (A3) | source: BAT+ bus; drain: U2 VIN | gate: R19 and R20 | **High-side switch in the fan boost's supply (lead 9.6).** Fit it if stage 1 shows U2 passing the cell voltage with EN low. Off whenever the EN node is low, so the XIAO, the Hall interlock, the USB interlock and the fire stop all switch it. |
| Q6 | BSS138 | drain: R20; source: GND | gate: EN node | Turns Q5 on when the EN node is high (about 2.7 V). |
| R19 | 100 k | Q5 gate | BAT+ bus (Q5 source) | Holds Q5 off. |
| R20 | 1 k | Q6 drain | Q5 gate | Limits the gate current; Q5's gate sits at about −3 V on a 3.0 V cell (est.). |
| R23, J9 | 330 Ω, JST-XH 2-pin | XIAO D6 (through R23) | J9-1 signal, J9-2 GND | Signal to the Rev B ESC (`FAN_OUTRUNNER_ESC`). With the XIAO in reset the 100 k gate pull-downs hold D6 low: no pulses, so the ESC stops [recalled: ESCs stop on signal loss]. |

The EN node with the XIAO driving HIGH sits at about 2.7 V (est., R1 against R2 and U2's 100 k pull-up). Pololu gives the "off" threshold (0.4 V) but P03 did not capture the "on" threshold. Stage 4 checks that the boost really starts. With Q5 fitted, Q5 carries U2's whole input current, up to about 3.4 A (A6): at 30 mΩ that is about 0.35 W (est.). Give it copper or use the TO-220 version.

## A5. Wire-by-wire connection table

Ground is one star point at U2's GND pad. Every joint gets heat-shrink. Label both ends of every wire that leaves the board.

| # | From | To | Net | Gauge | Colour | Connector / joint | Note |
|---|---|---|---|---|---|---|---|
| **Battery assembly** | | | | | | | |
| W1 | H1 + pin | F1 lead A | BAT+ | 20 AWG | red | solder to the holder pin, heat-shrink | Fuse within 50 mm of the cell's + terminal |
| W2 | F1 lead B | TCO1 pin 1 | BAT+ | 20 | red | solder (TCO wired on the bench first) | TCO body taped to the cell's side |
| W3 | TCO1 pin 2 | PB1 B+ (on many boards the same pad as P+) | BAT+ | 20 | red | solder to the board pad | 35E without PB1: TCO1 pin 2 straight to J1 female + |
| W3a | PB1 P+ | J1 female + | BAT+ | 20 | red | XT30 solder cup | Battery side = female, shrouded. Skip if B+ and P+ share the pad and W3 lands there |
| W4 | H1 - pin | PB1 B- | CELL- | 20 | black | solder to the board pad | Nothing else may touch the cell's minus: that would bypass PB1 |
| W4a | PB1 P- | J1 female - | BAT- | 20 | black | XT30 solder cup | 35E without PB1: H1 - pin straight to J1 female - |
| W5 | RT2 leads | J5 pigtail | NTC_CELL | NTC leads, extended in 26 | green + black | JST-XH 2-pin | Kapton over the bead at the can's mid-length |
| W6 | RT3 leads | U1 TS pads | TS | 26 | green + black | JST-XH 2-pin: socket soldered to U1's TS pads | Replaces U1's fixed TS resistor (Adafruit guide [recalled]); the socket lets test resistors in for stage 7 |
| **Power chain** | | | | | | | |
| W7 | J1 male + | SW1 pin 1 | BAT+ | 20 | red | solder | |
| W8 | SW1 pin 2 | BAT+ bus (terminal strip or perfboard bus) | BAT+ | 20 | red | screw or solder | |
| W9 | BAT+ bus | U2 VIN | BAT+ | 20 | red | solder | Keep under 100 mm. **With Q5 fitted:** BAT+ bus to Q5 source (W9a), Q5 drain to U2 VIN (W9b), both 20 AWG red, W9b labelled "switched" |
| W10 | BAT+ bus | U1 BAT pad | BAT+ | 22 | red | solder | Not via U1's JST-PH socket (a 2 A connector, K08; lead 9.6) |
| W11 | J1 male - | GND star (U2 GND) | GND | 20 | black | solder | |
| W12 | GND star | U1 GND / BAT- pad | GND | 22 | black | solder | |
| W13 | GND star | U3 GND | GND | 22 | black | solder | |
| W14 | U1 LOAD | U3 VIN | LOAD | 22 | red, labelled LOAD | solder | U3 EN left open (always on) |
| W15 | U3 VOUT | board +5 V (D1, D2 anodes) | +5V | 24 | white | solder | |
| W16 | GND star | board GND | GND | 22 | black | solder | |
| W17 | BAT+ bus | R8 | VBAT sense | 26 | red, labelled VSENSE | solder | |
| W18 | U1 input pad (5 V with USB in; see A9 stage 1) | R4 and R6 | VBUS | 26 | red, labelled VBUS | solder | |
| W19 | EN node | U2 EN (and Q6 gate if Q5 is fitted) | FAN_EN | 26 | grey | solder | |
| W20 | XIAO D4 | U1 CE pad | CHG_CE | 26 | grey, labelled CE | solder | **Fit it if U1 brings CE out** [recalled]; set `USE_CE_PIN = true`. With it a hot lid on the charger waits and starts charging by itself (lead 12.1 item 6), and charges at half the average current above 38 °C. Without it the firmware cannot stop charging outside 5-43 °C; the ring then tells you to unplug (A8) |
| W21 | U2 VOUT | J2-1 and J3-1 | +12V | 22 | orange | JST-XH | |
| W22 | GND star | J2-2 | GND | 22 | black | JST-XH | Fan return to the star, never switched for a 4-wire fan |
| W23 | XIAO D6 network (Q3 drain) | J2-4 | PWM | 26 | blue | JST-XH | |
| W24 | Tach node T | J2-3 | TACH | 26 | yellow | JST-XH | |
| W25 | Q4 drain | J3-2 | FAN- (switched) | 22 | black, **labelled "switched, not ground"** | JST-XH | V1 blower only |
| **Umbilical (Rev A and tethered Rev B), board to puck** | | | | | | | |
| W26 | J2-1 / J3-1 | TH1 terminal 1 | +12V | 22 | orange | crimp splice | No solder joint in hot air |
| W27 | TH1 terminal 2 | fan + lead (or ESC + input) | +12V_FAN | 22 | orange | crimp | Rev A: TH1 clipped to the metal inlet guard. Rev B: the strip thermostat clamped to the neck-foot plate (A7); its leads run up the neck with the umbilical |
| W28 | J2-2 | fan - lead (or ESC - input) | GND | 22 | black | crimp or the fan's plug | |
| W29 | J2-3 | fan tach lead | TACH | 26 | yellow | crimp | Fan lead colours [unverified]: read the datasheet drawing |
| W30 | J2-4 | fan PWM lead | PWM | 26 | blue | crimp | Not used with the ESC |
| W31 | J4 pigtail | RT1 leads | NTC_EXH | 26 | green + black | solder joint **above** the guard, in cool air, under heat-shrink and glass-fibre sleeve | PTFE or glass-fibre sleeve on the bead leads |
| W32 | J6-1 | HS1 VCC | 3V3 | 26 | white, labelled 3V3 | JST-XH 3-pin | |
| W33 | J6-2 | HS1 GND | GND | 26 | black | | |
| W34 | J6-3 | HS1 OUT | HALL | 26 | grey | | Hall node, D10, Q1 gate |
| - | C8 100 µF 25 V | across fan + and - at the puck end | - | - | - | solder at the splice | Supply stiffening on a long umbilical (K08) |
| W47 | J9-1 | ESC signal wire | ESC_SIG | 26 | white | servo plug or crimp | Rev B outrunner only (A6). Twist it with W48 |
| W48 | J9-2 | ESC signal ground | GND | 26 | black | | |
| - | ESC red (BEC +5 V) wire | **not connected**: cut and insulate, or pull its pin | - | - | - | - | A hobby ESC's 5 V output must not meet the XIAO or ring rails [recalled] |
| **Head (Rev B, tethered) or pod (Rev A)** | | | | | | | |
| W35 | J7-1 (after D2) | RING1 PWR / 5V | RING_VDD | 24 | white | JST-XH 3-pin | Rev B: runs up the umbilical to the looks-like head |
| W36 | J7-2 | RING1 GND | GND | 24 | black | | Twist with W37 |
| W37 | J7-3 (after R18) | RING1 Data In | DIN | 26 | purple | | Data In, not Data Out. 300-500 mm of twisted pair is fine at this data rate [recalled] |
| W38 | J8-1 (D9) | SW2 NO terminal | BTN | 26 | brown | JST-XH 2-pin | |
| W39 | J8-2 | SW2 C terminal | GND | 26 | black | | |
| **Bench-only fans** | | | | | | | |
| W40 | 12 V adapter + | in-line switch, TH1, then V1 red lead | 12V_BENCH | 22 | orange, labelled "bench 12 V" | crimp | V1 on a 12 V adapter or bench supply (A6). The adapter and the V1 stay **off the board** |
| W41 | 12 V adapter - | V1 black lead | 0V_BENCH | 22 | black | crimp | **Not to J3-2 or the GND star.** Through D3 the adapter would feed U2's output and the 12 V rail. Never connect an outside supply to J2, J3 or U2's output |
| - | (V1 under XIAO control) | J3, as W21 and W25 | | | | | Plug the V1 into J3 only when it runs from U2 (cell or bench supply on J1) |
| W42 | 24 V supply + | TH1, then Nidec + | +24V | 22 | orange, labelled 24 V | crimp | Nidec on the bench (A6) |
| W43 | 24 V supply - | GND star **and** Nidec GND | GND | 22 | black | | Common ground is required for PWM and encoder |
| W44 | J2-4 | Nidec PWM | PWM | 26 | blue | | |
| W45 | Tach node T (via a 10 k / 20 k divider if the encoder is 5 V push-pull) | Nidec encoder A | TACH | 26 | yellow | | Measure the encoder's output level first |
| W46 | Nidec direction and brake lines | per the seller's pinout | - | 26 | - | | Direction must suit the backward-curved wheel; brake = run [unverified] |

**XIAO pad map** (GPIO numbers are in the firmware; confirm against the Seeed pinout card [recalled]):
D0/A0 = GP26 exhaust NTC, D1/A1 = GP27 cell NTC, D2/A2 = GP28 cell voltage, D3/A3 = GP29 VBUS, D4 = GP6 charger CE, D5 = GP7 tach, D6 = GP0 fan PWM / 2-wire switch / ESC signal, D7 = GP1 fan rail enable, D8 = GP2 ring data, D9 = GP4 button, D10 = GP3 Hall. All eleven pads are used; there is no I²C, so the pressure sensor and thermocouples log on their own instruments and the logs are merged by time.

## A6. The prototype fans

Lead D6 and 9.7 set the order. Reach on the D3 stack comes from spec 4.4 (est.).

| | (a) V1 blower | (b) Same Sky CBM-7530BF-150-493-22 | (c) Printed 80 mm wheel on an outrunner + sensorless ESC | (d) Nidec 24H + printed 80 mm wheel |
|---|---|---|---|---|
| Role | Gate 0 bench flow tests | Rev A puck. Rev B fallback under the taller swap-in cap (+14 mm), so Rev B never waits on the wheel | **Rev B, the planned route** (lead 9.7) | Bench option for spinning the printed wheel |
| What it can do on the D3 stack | About 3.9 L/s cold, 2.55 L/s hot through the full stack: the Low and Medium cold-equivalent points, **not High** (spec 4.4) | Full speed: about 5.25 L/s cold and 3.9 L/s hot. Low and the 3.65 L/s Medium hot (about 92-94 % duty); **not 4.0 L/s hot and not High** | The production-like wheel; should reach High. Not yet measured | Up to about 6,100 rpm at 24 V [unverified, P01]; High needs 6,050 rpm hot, so probably not High |
| Supply | 12 V, 0.25 A rated (3 W); real input likely 3.5-4.5 W (P01 est.) | 12 V (10.8-13.2 V), 0.68 A typ / 0.82 A max at full speed [web, P01] | ESC on the 12 V rail through TH1 (a 3S-class ESC input [recalled]) | 12-24 V; run at 24 V for headroom (P01). Current not known [unverified] |
| Wires | 2: red +, black - | 4: +12 V, GND, tach, PWM. Colours [unverified]: read the datasheet drawing | ESC power pair; servo lead (signal, ground, red BEC wire **not connected**); three motor wires (swap any two to reverse the motor [recalled]) | Power, GND, PWM, direction, brake, encoder A/B. Pinout from the seller's photo [unverified, P01] |
| Power source | **Bench:** 12 V adapter or the bench supply wired straight to the fan (W40, W41; the voltage sets the speed). **On the cell:** U2 at a fixed 12 V, through J3 | **U2 (U3V70F12)** on the cell; the bench supply on J1 (at cell voltage) for first runs | U2 on the cell, as the 7530 (J2-1/J2-2 through TH1); signal on J9 | **24 V bench supply only.** No P03-confirmed 24 V boost |
| Control | On/off through Q4 (low-side). No tach. Do **not** PWM a 2-wire fan's supply (K08 5.7) | 25 kHz PWM through open-drain Q3; tach 2 pulses per revolution [recalled] | Servo pulses at 50 Hz: 1000 µs = stop, 2000 µs = full throttle [recalled]; 1000 µs for 3 s after the rail comes on so the ESC arms. No tach unless you add a Hall switch and a magnet on the hub (D5) | PWM through Q3; reported active-low [unverified]; frequency not confirmed. The firmware uses 20 kHz; one listing quoted in P01 used 1 kHz, so try `pwmHz = 1000` if the motor ignores 20 kHz. Encoder 100 lines = tach |
| Cell current (est.) | 1.4-1.8 A from a 3.0 V cell (3.5-4.5 W, U2 about 85 %) | LOW (77 %) about 1.2-1.6 A; MEDIUM at 4.0 L/s runs at full speed (100 %, lead 12.4), as HIGH: 2.7-3.4 A at 3.5-3.7 V (MEDIUM at 3.6-3.65 L/s, 92-93 %: about 2.0-2.7 A). The firmware allows HIGH only above 3.50 V | Not known; budget the same as the 7530 until E3 measures it | Not from the cell |
| Firmware | `FAN_TYPE = FAN_V1_2WIRE` | `FAN_TYPE = FAN_7530_4WIRE` (default) | `FAN_TYPE = FAN_OUTRUNNER_ESC`; `hasTach` true only if you add a sensor | `FAN_TYPE = FAN_NIDEC_24H`, then `CLOSED_LOOP_RPM = true` once the encoder count is confirmed |
| Thermostat TH1 | In the + lead | In the + lead at the puck | In the ESC + lead at the puck | In the 24 V + lead |
| Notes | 97 × 33 class body (P01 infers it from the ratings): it does not fit the Ø123 puck. On the cell it is one speed | Rated -10 to 70 °C, while the exhaust over a 230 °C pan is 73-78 °C: a consumable mule fan; keep hot runs short, electric or induction (spec Issue 18) | P01 lists a 2212-class 920 KV motor + 30 A ESC set [web, P01 §3.6]. It is larger than the production motor: check it fits the puck hub. **Six-step ESC drive whines (P01, K04):** use it for flow, pressure and heat, not for the noise sign-off (A5) | Fan-off on the bench is PWM "stop" plus the supply switch; the boost-enable interlocks do not act on a separate 24 V supply. Operator present at all times |

Only one fan is connected at a time, and `FAN_TYPE` must match it. With the 7530 profile the D6 pin carries 25 kHz PWM, which would chop a V1 blower left on J3. With the ESC profile D6 carries 50 Hz servo pulses: leave J2-4 and J3 empty.

**The Delta BFB1012VH-AF00 bench blower** (12 V, 1.5 A, 18 W, 486 Pa shut-off [web, P01]) is required for the filter rig (lead 9.7), because the V1 blower cannot reach the High-speed pressure. It runs from its own 12 V supply of at least 2 A, set by the supply voltage, and never connects to this board or to the cell.

## A7. Where the fuse, cut-offs and NTCs go

| Item | Where | Why |
|---|---|---|
| F1, 5 A fast blade fuse | In the + lead, **within 50 mm of the cell**, before anything else | Limits the energy of any short downstream (K11 layer 3). The 7530 draws up to about 3.4 A near full speed (A6, est.), two-thirds of the rating. A 4 A fuse (K08 §8.7) would run at 85 % of its rating in a warm pod. If the fuse opens without a fault, do not fit a bigger one: find out why. |
| PB1, 1S protection board (30Q only) | Beside the holder, on Kapton, at least 1 mm from the cell wrap (lead 9.5) | Over-current (5 A or more), over-discharge and over-charge protection for the bare 30Q. |
| TCO1, Bourns SC72AAA 72 °C | In series after F1, body taped with Kapton to the cell can at mid-length | Opens the cell circuit if the cell itself reaches 72 °C; resets at about 40 °C. With the 30Q the firmware stops discharge at 65 °C first (lead 9.5). With the 35E (60 °C rating) it protects nothing below 72 °C, so the firmware's 58 °C stop is the only lower layer (K11). |
| RT2, cell NTC to the XIAO | Under Kapton on the can, mid-length, opposite side from TCO1 | The firmware's cell rules: step-up one speed above 52 °C, back below 48 °C (lead 12.1, provisional); the 55 °C warning and abort event; the 60 °C hold (30Q); the 58 / 65 °C stops; the 5-43 °C charge window (held off with CE). **In Rev A and tethered Rev B, RT2 sits on the live cell in the pod, not in the head:** the step-up then reacts to the pod cell only, and the head temperature comes from the dummy-cell thermocouple (A10). Never move RT2 to the dummy cell: it protects the live cell. |
| RT3, cell NTC to the charger TS pad | Next to RT2 | Hardware charge window. With the recalled bq2407x thresholds a B3950 part gives about 3.5 to 47 °C (est.). Checked in stage 7. |
| RT1, exhaust glass-bead NTC | **Rev A (7530 on the adapter deck):** under the inlet guard, in the clean air just ahead of the blower inlet; bead in free air 5-10 mm from any surface, not touching plastic, shaded from the basket. **Rev B printed drum and production (lead 12.6 item 8, B2.7):** hanging from the roof of the seam passage on the top-skin side at 295 degrees, in the mixed stream leaving the wheel, leads up through the roof into the cap band's cavity | Over-temperature step-up, run-on, fire stop. Never upstream of the filter (it would sit in grease, K08). |
| TH1, NC fire thermostat | **Rev A:** a KSD-class 170 °C part clipped hard against the **metal** inlet guard ring, in series with the fan (or ESC) + lead; its wires run in the umbilical (the taller Rev A drum has room). **Rev B (lead 12.6 item 8, revised):** the production position. A strip-type bimetal (about 150 °C) clamped with paste onto the aluminium plate at the neck foot, the Rev B fan board or a stand-in plate (CAD C1, on the printed skin), in series with the fan + lead. **Production:** the same strip part on the fan board's plate (B6) | Hardware fire backstop that works when the firmware's fire stop does not, and the only fire cut during the A3 log-only gas run. On the guard it senses the unmixed gas after the carbon by contact; on the plate it senses the plate, which follows the fan-chamber gas with a time constant of about 1.2-2 minutes. Trip values are provisional until A3, A10 and S2 have measured the guard and plate temperatures (spec 5.3.1, K11 layer 6) |
| TG, TPL: guard and plate thermocouples (Rev A and Rev B, every heat test, A3, A10, S2, S3) | TG taped to the inlet guard beside TH1 (Rev A); TPL on the aluminium plate next to the plate thermostat (Rev B) | Give the margins for the trip value (at least 25 K above the highest measured) and the opening times in S3 |
| Dummy-cell thermocouple | In the grip-head position on the lid, with the 0.3 W heater RH beside it, the fan-board stand-in RF at the neck foot, the shield SH and the underside film UF (A10) | Maps the temperature the cell would see before a live cell goes there. Pass mark (S1, lead 12.1 revised): under 48 °C after a 20-minute cook at Medium, and under 55 °C after 60 minutes at any speed with the step-up applied by hand at 52 °C, still air. Its log also sets the 52 °C step-up threshold. |
| Make-up air thermocouple (Rev A, lead 12.1 items 4 and 7) | In the fresh-air inlet gap at the drum foot | Logs the air the lid breathes (about 37 °C at Medium in a 25 °C room, est.), with the exhaust and head temperatures, over a 20-minute sear and in the gas test. On its own logger (no free XIAO pin). |
| **TD, drum-top thermocouple** (Rev A and Rev B, every thermal test: lead 12.6 item 12) | Taped flat to the top of the drum (cap band) beside the neck, at r about 32 mm, on the −y side away from the USB-C; a fine (0.13-0.25 mm) type K junction under a 10 × 10 mm square of aluminium tape | The drum-top skin temperature: about 62-70 °C at Medium and 70-78 °C at Low by estimate (B7). It is the main source of the head's extra heat (Issue 37). |
| **TU, air under the head rim** (Rev A and Rev B, every thermal test: lead 12.6 item 12) | A bare fine junction in the air of the recess between the drum top and the head's underside, about 5 mm below the head rim at r about 31 mm, not touching either surface, held on a thin stiff wire | The air under the head: about 59-66 °C at Medium (central 63 °C) by estimate (exterior CFD warm-cap runs scaled to the drum-top temperature, B7). |
| TB, air beside the head (optional, S1 and S5) | A bare junction 5 mm out from the head's side at mid-height | The air beside the head (about 55-58 °C at Medium, est.) |

## A8. USB-C charging notes

- **What a USB-C charger needs to see.** A 5 V-only device must pull each CC pin to ground through its own 5.1 kΩ resistor. Without them, a C-to-C charger will not turn on VBUS. Never share one resistor between the two CC pins (K08 5.6).
- **The Adafruit board.** It has a USB-C socket, but P03 did not confirm that its CC resistors are fitted [recalled]. Test it in stage 1: if a C-to-C cable from a USB-C charger gives no power while an A-to-C cable does, the resistors are missing. Then charge with A-to-C cables only, and note it in the log.
- **No Power Delivery.** Any 5 V source works. The bq2407x input is rated for faults well above 5 V [recalled].
- **Charge current.** Set the board to about 1.0 A if it is adjustable (spec 5.3.1) [recalled: read the guide]. A 3.0 Ah cell then charges in about 3.3 h (spec 6.4). A laptop USB 2.0 port supplies less, so charging is slower.
- **The XIAO's own USB-C** is for programming and logging only. It never charges the cell; D1 blocks it from feeding the 5 V rail.
- **Fan and USB.** While USB is in the charger, Q2 holds the fan boost off and the firmware stops the fan and shows a moving segment. Do not charge on the stove.
- **Temperature window (lead 9.5: charging only at 5 to 43 °C).** Hardware: the charger's TS input with RT3 (about 3.5 to 47 °C, est.). The firmware narrows it to 5-43 °C, with 2 K of hysteresis: once it has stopped, charging starts again only between 7 and 41 °C.
- **"Waiting to charge" (lead 12.1 item 6; needs the CE wire W20).** After cooking the cell is often warmer than 43 °C: the air round the head is about 47 °C at Medium and 54 °C at Low (est.). A lid put on the charger then **waits**: the firmware holds charging off through CE, the ring shows **one white segment breathing slowly** (about 8 s per breath), and **charging starts by itself** once the cell has cooled to 41 °C (or warmed to 7 °C on the cold side). There is no red in this state, and nothing for you to do. The log shows `CHG_TEMP_WAIT` when it starts waiting, `CHG_TEMP_OK` when charging resumes, and `CHG_WAIT_USB_OUT` if the cable is pulled while it waits. With CE the firmware also ends the charge at 4.10 V (spec 5.3.1).
- **Half rate while the cell is warm (lead 12.1 item 5; needs the CE wire).** Above 38 °C the charge current folds back from 1.0 A to 0.5 A until the cell is below 36 °C, so the charger's own heat does not push the cell back out of the window. **What the prototype can do:** the Adafruit board's charge current is set by a fixed resistor [recalled] and every XIAO pad is already used, so the firmware cannot switch the current itself. With CE wired it halves the *average* current instead: charging is enabled for 30 s of every 60 s. The charger's heat is then on average the same as at 0.5 A, and the cell's minutes of thermal lag smooth out the 30 s steps. You will see the board's charge LED go off and on every 30 s; the ring keeps the moving segment, and the CSV column `chg_fold` reads 1 (events `CHG_FOLD_ON`, `CHG_FOLD_OFF`). **What it does not allow:** a true 0.5 A (the board still charges at its full set current in the on half), and the charger's own safety timer restarts at every CE switch-on [recalled]. So the firmware keeps its own limit: after 8 h of enabled charging on one cable without reaching full, it holds charging off (`CHG_TIMEOUT`) and one segment blinks red until you unplug. That should never happen with a healthy cell (a full charge takes about 3.3 h at 1.0 A, about 6.5 h if the whole charge were folded back); if it does, unplug, let the cell rest and check it before charging again. Production switches the current-set resistor instead (B2.2). The Rev A pod is on the counter, so there the fold-back will rarely act; it matters for the in-head board.
- **Charge time.** About 3.3 h from empty at 1.0 A in a cool room. Test E2 checks it, including **one warm start (about 50 °C) as a controlled exception to A11 rule 4**: power puck off the lid, in the charging bag, attended, only after S1 has passed (lead 12.5 item 8). After cooking or in a warm kitchen, waiting and the half rate stretch it: about 3.4-4.0 h from a 50 °C start in a 25 °C room, up to about 6 h in a 30 °C kitchen (est., B7).
- **Without the CE wire (prototype exception, lead 12.1 item 6).** The firmware cannot hold the charger off; the board charges to its own 4.2 V termination and its TS window (to about 47 °C) is the only temperature limit. So the old warning stays for that build only: **one segment blinks red instead of the moving segment while the cell is outside 5 to 43 °C. Unplug the charger when you see it**, and plug it in again when the lid has cooled.

## A9. Build and soldering sequence, with meter checks

Iron at 330-350 °C, leaded 0.8 mm flux-core solder, about 3 s per joint. Pre-tin wires. Heat-shrink every joint. **Never solder to a cell or near a cell.**

**Stage 0. Before you start**
- Clear non-flammable bench; tile or metal tray; charging bag; extinguisher; metal pot with lid within reach.
- Cells stay in their box until stage 6.

**Stage 1. Check each module alone (no cell anywhere)**
1. **U3 (U3V70F5):** bench supply 3.7 V, limit 0.3 A, to VIN and GND. VOUT should read 5.0 V (± 0.2 V). Jumper EN to GND and **record VOUT**: about 0 V means a true off; about 3.3 V means the input passes through when off (K08 VERIFY-NEXT 27).
2. **U2 (U3V70F12):** same, expect 12.0 V (± 0.5 V). Record VOUT with EN at GND.
   - **Rule (lead 9.6).** If U2's output with EN at GND is more than about 1 V (the cell voltage passed through, as K08's audit expects of Pololu boosts), the enable-based interlocks (no cartridge, USB, XIAO missing) and the firmware fire stop would leave the fan rail at about the cell voltage, not at 0 V. **Fit Q5, Q6, R19 and R20 (A4) and re-wire W9 as W9a and W9b.** The bench stages may go on, but **no cooking test (A10) until Q5 is in and stage 5 step 7 passes.**
   - Q5 at 3-4 A must be a power P-MOSFET with low on-resistance at 2.5 V of gate drive, not an AO3401-size part. The part is not chosen yet [unverified]; A3 gives the numbers to choose it by.
3. **U1 (charger):** no battery, USB-C from a 5 V charger with an A-to-C cable.
   - Measure LOAD to GND and **record it**. It feeds U3, so it must be **5.0 V or less**. (About 4.4 V is expected [recalled].)
   - Find and write down the pads: BAT, LOAD, GND, TS, CE, PGOOD, CHG and the input. With USB in, the input pad (or the DC-input + terminal) reads 5 V: that is the VBUS tap for W18.
   - Try a C-to-C cable from a USB-C charger (A8).
   - Read the guide for the charge-current setting and the TS resistor.
4. **XIAO:** install the tools (A12.1), compile, upload. The Serial Monitor at 115200 should show `#` configuration lines and then one CSV line per second. On a bare XIAO the analog pins float, so the temperature columns show nonsense and the fault column may show `NTC_EXH`, `NTC_CELL` or even `FIRE`: all expected here. A `FIRE` latch is kept in flash and is cleared in stage 3 step 3.

**Stage 2. Build the interface board, unpowered**
1. Fit the XIAO socket and the JST-XH headers first, then resistors, capacitors, diodes, FET adapters, Q4, JP1 and J9. Leave Q5's footprint empty unless stage 1 asked for it.
2. **Checks, XIAO out of its socket, nothing plugged in:**
   - Diode test: D1 and D3 forward 0.15-0.35 V, D2 0.5-0.7 V, all open in reverse.
   - Jumper off JP1 for these checks.
   - Socket 3V3 pin to GND: more than 50 kΩ (with JP1 fitted you read R3, 10 kΩ). +5 V input to GND: more than 50 kΩ.
   - EN node to GND: 4.7 kΩ. Socket D7 to EN node: 1.0 kΩ. (If EN reads much lower, Q1's gate is holding charge: touch Q1's gate to GND with a wire and measure again.)
   - Socket A0 to socket 3V3: 2.2 kΩ. A1 to 3V3: 10 kΩ. A2 to GND: 100 kΩ. A3 to GND: about 26 kΩ (R7 in parallel with R6 + R4 + R5).
   - Q3 gate and Q4 gate to GND: about 50 kΩ each (the two 100 k pull-downs are joined through R12, the D6 socket pin and R14). J9-1 to the D6 socket pin: 330 Ω.
   - With Q5 fitted: Q5 gate to source (BAT+ bus) 100 kΩ.
   - Continuity from every JST-XH pin to its socket pin, as in A5.
   - Look at every joint with a magnifier; meter adjacent socket pins for bridges.

**Stage 3. Interface board alone on 5 V**
Bench supply 5.0 V, limit 0.2 A, into the board's +5 V input. Set-up for stages 3 and 4:
- With no fan connected, upload the sketch with `FAN_TYPE = FAN_V1_2WIRE`. That profile has no tach, so the missing fan does not trigger stall retries. Switch back before stage 5.
- W17 is not connected yet: tie R8's free end to the +5 V input for this stage, so the firmware sees a full cell (it logs about 5 V) and does not refuse to start on "low battery".
- Keep a magnet at HS1 (or fit JP1) whenever you expect the fan rail to come on.
- **Switch the supply off before you plug or unplug the XIAO, the ring, the button, HS1 or a fan.** A module plugged in live can take its ground last and be damaged through its signal pins. Only the NTC plugs on J4 and J5 may be swapped live (stage 8).

1. Supply off, plug the XIAO in, supply on. Current should be roughly 20-60 mA (est.).
2. Measure the XIAO 3V3 pad: 3.30 ± 0.1 V. **Write the value into `ADC_VREF`.**
3. Plug the NTC test plug (table below) with 10 kΩ into J4 and J5: the CSV shows about 25 °C on both. Press once to clear the boot-time sensor fault, or a `FIRE` latch left over from stage 1: the log shows `FAULT_CLEARED`. The same press also tries to start the fan at MEDIUM. With JP1 fitted it starts (`ON_MEDIUM`): hold 1 s to switch it off. Without JP1 or a magnet the start is refused (`REFUSE_NO_CART`) and the unit stays OFF. Either is fine here.
4. Plug in the real NTCs: both read room temperature; warm RT2 in your fingers and watch it rise.
5. Supply off, plug in HS1, supply on. A magnet within 3 mm: CSV `cart` = 1. Magnet away: 0 after half a second.
6. Supply off, plug in the ring and the button, supply on. At switch-on the ring makes one white sweep, then one amber segment glows for 10 s (the new-cartridge window, A12.2). Magnet away: one amber segment blinks. Magnet back: a press gives two white segments (14 pixels) and `MEDIUM` in the CSV. Hold 1 s: off. Check that the dark pixels sit under the light guide's dividers; if not, change `RING_ROTATE`.
7. **EN node (U2 not connected):** OFF reads 0 V. MEDIUM with the magnet present reads about 2.7 V (est.). Magnet away: below 0.1 V. JP1 fitted: back to about 2.7 V. Remove JP1.
8. Connect the VBUS wire to the 5 V supply: CSV `V_bus` about 5.0, `usb` = 1, state `OFF`, moving segment on the ring. Press: nothing starts; the EN node stays below 0.1 V.

**Stage 4. The whole power chain on the bench supply (still no cell)**
Bench supply 3.7 V, limit 1.0 A, on a lead with a **female** XT30 (the battery-side half, from the second pair) into the board's J1. SW1 off. Remove the stage 3 tie and connect W17. The sketch still has the V1 profile.
1. SW1 off: BAT+ bus 0 V. SW1 on: BAT+ bus 3.7 V, U3 output 5.0 V, the XIAO runs. Supply current roughly 80-150 mA (est.). **Record it.**
2. Compare CSV `V_bat` with the meter on the BAT+ bus; set `VBAT_CAL` = meter ÷ log.
3. Fan unplugged. U2 output: in OFF it reads your stage 1 "EN low" value, or about 0 V with Q5 fitted; in MEDIUM, 12.0 V. Meter on the EN pin: OFF about 0.2 V, MEDIUM about 2.7 V (est.). If the boost does not start at 2.7 V, change R2 to 10 k: MEDIUM then gives about 3.0 V, but OFF rises to about 0.38 V with a full cell, just inside Pololu's 0.4 V limit, so check OFF again at 4.2 V. With Q5 fitted, also check Q5's drain: 0 V in OFF, the bus voltage in MEDIUM.
4. **Interlocks, with MEDIUM commanded and the meter on U2's output:**
   - Magnet away: output drops to the off value within 1 s.
   - USB into U1: output off.
   - **XIAO in reset:** with MEDIUM running, press and hold the XIAO's RESET (R) button: the output drops to the off value. Release: the XIAO restarts in OFF.
   - **XIAO erased:** hold its BOOT (B) button and tap RESET. It now runs no program (it shows up as a USB drive if a laptop is attached): the output stays off. Tap RESET to leave.
   - **XIAO missing:** SW1 off, lift the XIAO out of its socket, SW1 on: the output stays off. SW1 off again before you refit it. Never pull or plug the XIAO with power on.
   - These three are the "MCU erased" checks of test E1. (The ring may flicker with its data line floating; ignore it.) They prove a true off only if U2 reads about 0 V with EN low, either by itself (stage 1) or with Q5 fitted.
5. Derating: in HIGH, lower the supply slowly. Below 3.50 V for 5 s the ring drops to two segments; below 3.30 V, one; below 3.10 V the fan stops and one segment blinks red. Set 3.7 V again. If the log shows `BOOT` while the fan is running, the 5 V logic boost dropped out (it needs about 2.9 V in, P03): the supply leads, or later the cell, are too weak for that load. (A spent run-on reserve is kept in flash across such a reset, A12.2; it re-arms when the supply reads 3.60 V or more.)
5a. **Spec test E1, each speed at its lowest allowed voltage (lead 12.5 item 7).** Firmware 0.4 does not allow HIGH below 3.50 V, so the old "High at a 3.0 V cell" no longer applies. Set the bench supply so that the CSV's `V_bat` (the loaded bus voltage the firmware sees) reads:
   - HIGH: 3.52-3.55 V, just above the 3.50 V cap;
   - MEDIUM: 3.32-3.35 V, just above the 3.30 V cap;
   - LOW: 3.16-3.20 V, above the 3.10 V cut and the 3.15 V start margin.
   Run each for 5 minutes, current limit 4 A. Repeat with the cell later (after stage 6), discharged to near each voltage.
   Pass: the speed holds; the log shows no `BOOT` (logic boost brown-out); there is no protection or fuse trip (about 2.7-3.4 A at HIGH with the 7530 is well under PB1's 5 A); and the derating steps happen at 3.50 / 3.30 / 3.10 V after 5 s, as step 5.

**Stage 5. Fan on the bench supply**
Upload the sketch with `FAN_TYPE = FAN_7530_4WIRE` again. Raise the current limit to 4 A. SW1 off, plug the 7530 into J2 with TH1 in series, SW1 on. Wear safety glasses for this stage: a blower wheel that touches something can shed fragments.
1. Press: the fan starts; CSV `rpm` is plausible (about 5,000 at 100 % in free air, est.: with Medium at 4.0 L/s the 7530 runs flat out at Medium).
2. LOW must be slower than MEDIUM. If not, the PWM sense is inverted: flip `pwmInverted` for this fan.
3. Check the tach count once with a phone strobe app. If the CSV reads double, set `tachPpr` to 4 or 1 accordingly.
4. HIGH for 1 minute: supply current about 2.5-3.5 A at 3.7 V (est.). U2 warm, not hot.
5. Stall check (E10): at LOW, stop the wheel gently with a soft plastic rod through the inlet. The CSV shows `STALL_RETRY`, then `FAULT_STALL` after three retries. A press clears it and restarts at MEDIUM.
6. On the flow rig (test A1), use the serial commands `t<duty>` and `s` to find the duty for **3.0, 3.6, 4.0 and 6.0 L/s** with a clean cartridge, first cold, then on the hot run (230 °C pan). Put the **hot** values into the fan profile's `dutyPct` (LOW, MEDIUM at 3.6, MEDIUM at 4.0, HIGH) and the matching rpm into `rpmTarget`. The same duty moves about a quarter less air hot than cold (referred to 25 °C), so cold-rig duties under-deliver in cooking. The 7530 cannot reach 4.0 L/s hot or 6.0 L/s at all: leave those at 100 %. `MEDIUM_LPS_DEFAULT` is 4.00 L/s (lead 12.4); go lower only on measured data (A12.3).
7. **Leak check (pass needed before any cooking test).** State OFF, bench supply raised to 4.2 V (a full cell): the fan must not turn, not even slowly, and CSV `rpm` stays 0. Every interlock (USB, no cartridge, XIAO missing, fire stop) ends in this same EN-low state, so this one check covers them all. If the fan turns, or U2's output (or Q5's drain) is above about 1 V, fit Q5 or find out why it does not switch off.

**Stage 6. The battery assembly and the first cell connection**
Build the assembly: H1, F1, TCO1 (wired on the bench first), PB1 for the 30Q, J1 female, RT2 and RT3 taped where the cell will lie. Kapton or fish paper between PB1 and the cell: at least 1 mm (lead 9.5).

**Before a cell is ever connected, all of these must be true:**
- Stages 1 to 5 passed on the bench supply.
- F1 holds a 5 A fuse and sits within 50 mm of the holder's + pin.
- With no cell: continuity from the holder's + pin through F1 and TCO1 to PB1 B+, and from PB1 P+ to the XT30's + (red) contact. Holder - to PB1 B-; PB1 P- to the XT30's -. (35E without PB1: holder + through F1 and TCO1 to the XT30 +, holder - to the XT30 -.)
- The cell sits firmly in H1. If it is too long for the 1043, stop and get a holder made for that length.
- The 30Q goes in only with PB1 wired. **Never connect a bare 30Q straight to J1.**
- SW1 off.

Then:
1. Insert the cell with J1 unplugged. At the battery-side XT30: red to black reads + 3.5 to 4.1 V. A negative reading means the polarity is wrong: stop and fix it. A reading of 0 V with PB1 may mean the board is in its tripped state: some boards need a moment of charger voltage to wake [recalled]; check its instructions.
2. Meter on its 10 A range across SW1's two pins (SW1 still off), then plug J1 in. The meter now carries the idle current: expect about 80-150 mA (est.). More than 300 mA, or a blown meter fuse: unplug J1 and find out why.
3. Remove the meter. Set `CELL_TYPE` to match the cell and upload again. SW1 on.

**Stage 7. The first charge, attended**
1. On the tile or tray, away from the stove. Set a 15-minute timer.
2. SW1 on, USB-C in. Ring: moving segment. Board charge LED on. An in-line USB meter reads about 1 A at 5 V if the board is set to 1 A.
3. Every 15 minutes: CSV `T_cell` (expect under 35 °C at 1 A, est.) and `V_bat` rising. Unplug at once if the cell is hot to the touch or smells.
4. **Hardware window check, once, without heating the cell:** unplug RT3 from the TS pads (fit a 2-pin socket there when you wire W6) and plug test resistors in its place while charging. 10 kΩ (25 °C): charging. 3.3 kΩ (about 52 °C): charging stops. 33 kΩ (about 0 °C): charging stops. Expected trip points with the recalled thresholds are about 4.0 kΩ and 28 kΩ, which is about 47 °C and 3.5 °C on a B3950 NTC (est.). If charging does not stop, check the TS wiring before going on. Refit RT3.
5. **Firmware window check** (RT2 unplugged from J5, test plug in its place, while charging):
   - **3.9 kΩ (47.8 °C, too warm to charge):** the log shows `CHG_TEMP_WAIT`. With CE wired: charging stops (board charge LED off, USB meter current drops) and the ring shows one white segment breathing slowly; no red. Without CE: one segment blinks red (unplug).
   - **10 kΩ back in (25 °C):** with CE, charging **starts by itself** within a few seconds (`CHG_TEMP_OK`, moving segment). Without CE the red warning ends.
   - **33 kΩ (0.4 °C, too cold):** the same as 3.9 kΩ. Then 10 kΩ again: charging starts by itself.
   - **Fold-back (CE wired only):** 5.23 kΩ (40.3 °C): charging continues but the board's charge LED and the USB meter show it on for 30 s and off for 30 s; `chg_fold` = 1, `CHG_FOLD_ON`; the ring keeps the moving segment, no red. 5.9 kΩ (37.4 °C, inside the 36-38 °C band): no change. 10 kΩ: `CHG_FOLD_OFF`, steady charging. Without CE nothing changes.
   - Do not use the 2.2 kΩ plug here (revision 2 did): it reads 63.5 °C, which with the 35E profile is a CELL_HOT stop (58 °C, whole ring red), not a charge-window check.
   Refit RT2.
6. The charge ends at about 4.2 V (board LED off). With CE wired, the firmware stops it at 4.10 V.

**Stage 8. Fault checks with the cell (test E10)**
Use the NTC test plug in J4 (exhaust) or J5 (cell) instead of the real NTC. Values for the version 0.4 thresholds (lead 9.4, 9.5, 12.1). Temperatures are what the firmware reads on its default 10 k / B3950 curve (`e1_rev3_calcs.py`):

| Test plug | Reads as (B3950) | What should happen |
|---|---|---|
| 10 kΩ | 25.0 °C | Normal |
| 4.12 kΩ (new) | 46.4 °C | J5: below the 48 °C release: a cell step-up ends (after 10 s, and at least 60 s after it began) |
| 3.9 kΩ | 47.8 °C | J4: hold 1 s gives RUN_ON instead of OFF (above 45 °C, below the 50 °C wake). J5 on USB: outside the charge window (stage 7) |
| 3.3 kΩ | 52.2 °C | J4, in OFF: hot-lid wake starts RUN_ON (unless `g` has turned it off). Not for J5: only 0.2 K above the 52 °C step-up |
| 3.16 kΩ (new) | 53.4 °C | J5: above the 52 °C step-up, below the 55 °C abort: after 10 s the fan goes up one speed (`CELL_STEPUP_ON`), no other event |
| 2.7 kΩ | 57.7 °C | J5 with the 30Q profile: `CELL_55_ABORT_TEST` in the log, the lit segments blink red every 10 s, the fan keeps running one speed up (cell step-up) |
| 2.2 kΩ | 63.5 °C | J5 with the 35E profile: CELL_HOT (58 °C), fan off. With the 30Q profile: the fan is held at LOW or above (60 °C) and stepped up, no stop (1.5 K under 65 °C) |
| 1.8 kΩ | 69.3 °C | J5 with the 30Q profile: CELL_HOT (65 °C, lead 9.5), fan off |
| 1.0 kΩ | 87.7 °C | J4: after 60 s the ring shows one more segment (step-up at 85 °C) |
| 560 Ω | 107.9 °C | J4: below the 120 °C arming point of the rate trip: a quick swap to it does not trip |
| 330 Ω | 128.4 °C | J4: above the 120 °C arm, below the 150 °C level: used for the rate and sensor-loss checks |
| 180 Ω | 154.8 °C | J4: level trip: FAULT FIRE, fan off, whole ring red at 2 Hz |
| open / short | sensor fault | J4: exhaust-sensor fault: fan to HIGH, running segments blink red and white (lead 9.4); an open or short while the last reading was above 120 °C counts as fire. J5: cell-sensor fault |

Each value sits about 1.4 K or more from the threshold it tests. A 1 % plug against the 1 % pull-up is at most about 2 % in resistance ratio, which is about 0.5 K near 52 °C (`e1_rev3_calcs.py`), so the checks are not flaky. (The 2.2 kΩ plug is 1.5 K under the 30Q stop; if it trips CELL_HOT with the 30Q profile, check R11 and `ADC_VREF`.) The 3.16 kΩ plug has to fit between 52 and 55 °C, so it sits 1.4 K above one and 1.6 K below the other.

**The exact thresholds, if you want to see them switch** (not pass/fail checks: a plug right at a threshold may go either way): 52 °C is 3,328 Ω, nearest 1 % value **3.32 kΩ, which reads 52.1 °C**; 48 °C is 3,872 Ω, nearest 1 % value **3.83 kΩ, which reads 48.3 °C** (the next value up, 3.92 kΩ, reads 47.7 °C).

**How a plug swap looks to the firmware.** For up to 1 s with the plug out, the firmware holds the last reading. If the new plug goes in within that second, the reading jumps, and a jump into the range above 120 °C is a fast rise: the rate trip fires (that is correct behaviour). If the plug stays out for more than 1 s, the firmware declares an exhaust-sensor fault (fan to HIGH) and starts afresh on the new plug, with no rate trip. The fire checks below use this on purpose. Each fire stop logs its cause in `events` (`FIRE_LEVEL`, `FIRE_RATE` or `FIRE_SENSOR_LOST`); you should see all three once.

1. **Fire by level.** Run MEDIUM on 10 kΩ. Pull the plug and count three seconds: `NTC_EXH` fault, the fan goes to HIGH and the three segments blink red and white. Plug in 180 Ω: FAULT FIRE with `FIRE_LEVEL`, rail off. A press is refused (`CLEAR_REFUSED`). Plug 10 kΩ back in and press: the fault clears and the fan starts at MEDIUM (`FAULT_CLEARED;ON_MEDIUM`). Hold 1 s: off.
2. **Fire by rate.** Run MEDIUM on 1.0 kΩ. Swap to 330 Ω in under half a second: FAULT FIRE with `FIRE_RATE`. If the log shows `NTC_EXH` and no fire, the swap was too slow: press (the fault clears and the fan runs at MEDIUM), go back to 1.0 kΩ and try again.
3. **Fire by sensor loss.** Run MEDIUM on 10 kΩ. Pull the plug for three seconds (`NTC_EXH`, HIGH). Plug in 330 Ω and press once: `FAULT_CLEARED`, the fan runs at MEDIUM and the log reads about 128 °C. Pull the plug: FAULT FIRE with `FIRE_SENSOR_LOST`.
4. **Below the arming point.** Run MEDIUM on 10 kΩ. Swap to 560 Ω in under half a second: no fire stop (107.9 °C is below 120 °C). After 60 s the step-up adds a segment.
5. **The latch survives a reset.** While FAULT FIRE is showing, switch SW1 off and on: the ring is red again and the log shows `FIRE_LATCH_RESTORED`. Plug USB in and press: nothing (`REFUSE_USB`). Unplug USB, plug 10 kΩ in, press: MEDIUM. Hold 1 s: off.
6. **Exhaust-sensor fault (lead 9.4).** Unplug J4 while running on 10 kΩ: `NTC_EXH`, the fan goes to HIGH and the running segments blink red and white. A short press does nothing. Hold 1 s: the fan stops and the ring goes dark. Press: the fan runs at HIGH again (`SENSOR_FAULT_RUN_HIGH`). Plug USB in: the fan stops; unplug it: the fan stays off. Plug 10 kΩ in and press: MEDIUM.
7. Unplug J5: `NTC_CELL` fault; a running fan carries on at MEDIUM (a cell step-up that was active drops, `CELL_STEPUP_OFF`); hold 1 s to stop it.
8. 2.2 kΩ on J5 with the 35E profile (or 1.8 kΩ with the 30Q profile): CELL_HOT, fan off. Back to 10 kΩ and press: MEDIUM.
9. 2.7 kΩ on J5 with the 30Q profile: `CELL_55_ABORT_TEST`. In a real live-cell test this is where you stop (A11 rule 7).
9a. **Cell step-up (lead 12.1).** Run LOW on 10 kΩ in J5. Plug in 3.16 kΩ: about 10 s later the ring shows two segments, the CSV column `cell_stepup` reads 1 and the log shows `CELL_STEPUP_ON`. Press to MEDIUM: still two segments (the cell step-up stops at MEDIUM, lead 12.6 item 5); press to HIGH: three; press to LOW: two (LOW running MEDIUM). Plug in 4.12 kΩ: about 10 s later (at least 60 s after the step-up began) back to one segment for LOW, `CELL_STEPUP_OFF`. Swap the plug quickly (under 1 s) so the firmware does not declare a cell-sensor fault; if it does (`FAULT_NTC_CELL`, fan at MEDIUM), the step-up drops and a press clears the fault.
10. USB into U1 while running: the fan stops.
11. Type `gasA3` in the serial monitor: it must answer "refused" (the normal build has `ALLOW_GAS_SURVEY_MODE = false`).

**Stage 9. Finish**
Strain-relieve every lead within 20 mm of its joint. Kapton under the perfboard. Nothing may rub the cell wrap. Spray the interface board with acrylic conformal coat, masking the socket, headers and connectors, before the first steamy test. Rev B (tethered): after extending the umbilical with the ring and button wires, repeat stages 4, 6 and 8.

## A10. Rev A and Rev B: where things live

**Rev A (works-like mule, metal basting-cover dome).**
- All electronics and the **live cell sit in a printed pod on the counter**, joined to the lid by a 300-500 mm silicone umbilical in braided sleeve (W26-W34). This is K08's stage A.
- The lid carries the fan, TH1, RT1, HS1 and the **dummy cell with a thermocouple** in the grip-head position.
- The umbilical leaves the puck upward and away from the burner, with strain relief at both ends.
- The pod sits on the counter on a tile, never on the hob or the stove top, as far from the burner as the umbilical allows. Log `T_cell` on every run; the 55 °C abort rule (A11) applies to the pod too.
- **S1, the dummy-cell test in the head (lead 12.1 item 5, revised; set-up changed in revision 4).** Do it in still air: windows shut, no extractor hood, no fan blowing at the hob. **Revision 4:** run it in the production heat configuration, not the bare Rev B head. The production fan board sits at the foot of the neck and heats the head from below, while the heat shield and the reflective underside keep that heat out. A Rev B head without them under-represents one and over-represents the other. So fit all three before S1:
  - the fan-board stand-in RF on the drum top inside the neck foot, where the fan board goes (B6), powered for the speed being run: 0.3 W at Low, 0.5 W at Medium, 1.35 W at High;
  - the neck heat shield SH;
  - the low-emissivity film UF on the head underside.
  Change RF's voltage at the same moment as you step the speed up or down.
  1. **Heater.** The 82 Ω 2 W resistor RH (A3) stands in for the production head electronics. Glue or tie it to a scrap of FR-4 the size of one head-board half and fit that where the board half would be, **beside the dummy cell with a 1-2 mm gap, not touching it** (the real heat reaches the cell through air and plastic, not by contact). Run its 26 AWG silicone pair out through the neck with the umbilical. Feed it **4.95 V** from the bench supply's second channel or a 5 V USB supply: 4.95 V across 82 Ω is 0.30 W, about 60 mA. Measure the voltage at the resistor; a USB supply between 4.75 and 5.25 V gives 0.28-0.34 W, so prefer the bench supply. The heater runs for the whole test, from switch-on.
  2. **20-minute cook at Medium** (electric or induction, 230 °C pan, the dummy at room temperature at the start). Pass: the dummy cell stays **under 48 °C**.
  3. **60 minutes at Low, then at Medium, then at High**, one run each, each from room temperature. **Apply the step-up by hand, as firmware 0.4 does it (capped at Medium, lead 12.6 item 5):** in the Low run, when the dummy reads 52 °C, press once to go to Medium and change RF to 0.5 W; if it then falls below 48 °C, go back to Low (two presses: Medium, High, Low; set RF back to 0.3 W). In the Medium and High runs there is nothing to press: the step-up never goes above Medium. Note the times. Pass: the dummy stays **under 55 °C** in every run.
  4. Only when both pass does a live cell go in the head.
  5. **Expected (revision 4, est., `e1_rev3_calcs.py` sections R4-7 and R4-8).** The basis is a two-node head (K09's 110 J/K) that now includes the heat from the warm drum top: the neck wall, the air and radiation in the neck bore, radiation onto the head underside, and the warmer air beside and under the head from the exterior CFD's warm-cap runs. Figures are central, with the pessimistic bracket in brackets:
     - 20 minutes at Medium: about 43 °C (42-44). Limit 48 °C, margin about 5 K.
     - 60 minutes at Low with the step-up: the dummy reaches 52 °C after about 32-35 minutes, you step up to Medium, and it peaks at about 52.6 °C (54.4). Limit 55 °C, margin about 2.4 K (0.6 K). Without the step-up Low ends at about 56.5 °C (57.2) and fails.
     - 60 minutes at Medium: about 51.4 °C (53.1). Limit 55 °C, margin 3.6 K (1.9 K). With the cap there is no step to High; before the cap the pessimistic case stepped to High near the end and peaked at 52.6 °C, but production High is no cooler for the cell (B7).
     - 60 minutes at High: about 47 °C (50.5). Margin 7.8 K (4.5 K).
     - **On a bare Rev B head** (no stand-in, shield or film) the 60-minute Low run peaks at about 53.9 °C (56.5): a pass in the central case, a fail in the pessimistic one.
     - What sets the Low result is how warm the head settles at Medium, not when you step up. A lower step-up threshold (50 °C) would change the peak by less than 0.5 K.
     - The margins are first-order estimates and smaller than the model's uncertainty, so treat a pass at Low as likely but not certain.
  6. **Taped-seam experiment, spec test S5: run on Rev A in any case** (lead 12.6 item 6). The expected Low margin is under 3 K, which lead 12.5 item 5 calls marginal.
     - **Set-up:** three sectors of the seam shut, 25 to 30 degrees each (about 27-32 mm of arc on the drum face), 120 degrees apart. Use aluminium tape over the opening, or the printed shims pushed into the passage. Neither may touch the inlet gap.
     - **Run:** repeat the S1 Low run (60 minutes, with the hand step-up), on the same pan and hob at the same setting, straight after the untaped run on the same day. Also repeat the 20-minute Medium run.
     - **Record** (both taped and untaped, so they compare):
       - the dummy-cell temperature and the minute of the step-up;
       - the drum-top skin temperature, the air under the head rim and the air beside the head (thermocouples TD, TU and TB, A7);
       - the make-up air in the inlet gap;
       - the exhaust temperature;
       - the room temperature;
       - the RF and RH voltages;
       - smoke at the seam on each taped sector and between them (is the jet broken, does room air reach the pocket?);
       - a photo of the taping.
     - **Report:** the peak and the 60-minute dummy temperature, taped against untaped. A drop of 2 K or more at Low says the gaps work and is a lead decision for the design.
     - The 60-minute untaped runs also give the drum-top and under-rim temperatures for the head heat balance (B7, Issue 37).
- **Timing the two fire-thermostat positions (lead 12.6 item 8, revised; tests A10 and S3).** Rev A has TH1 on the inlet guard; Rev B has the production position, a strip thermostat on the neck-foot plate. Record the following, so the lead can confirm the plate position or fall back to the collector floor.
  - **A10, gas hob** (medium flame, 12 in and 10 in pans, dummy cell; firmware fire stop in the log-only mode of A12.4 only if A3's rules allow):
    - T_exh from the firmware's log;
    - TG on the guard (Rev A) and TPL on the plate (Rev B), plus the make-up air in the inlet gap and TD and TU;
    - each thermostat's contact state: a logger channel across its contacts with a 10 kΩ pull-up to 3.3-5 V reads 0 when closed and high when open;
    - the fan's rpm.
    - Result: the highest guard and plate temperatures on gas, for the trip margin (at least 25 K, K11).
  - **S2 hot soak, fan off:** TG and TPL, for the soak margin.
  - **S3, the lab fire test** (A11 rule 18). First run: normal firmware; the fan must stop within 3 s (R15). Then, if the lab agrees, one run per unit with the firmware's fire stop in log-only mode (build switch and `gasA3`), so that the thermostat under test is the only fire cut, as it would be if the exhaust NTC failed. Record:
    - the times from ignition and from T_exh passing 150 °C to the thermostat opening;
    - TG or TPL, T_exh, the fan's rpm and current, and video.
    - Where both positions can be fitted on one unit, wire the second one sensing-only (logger across its contacts, not in the fan supply), so both opening times come from the same fire.
    - Proposed pass: the hardware cut opens within 3 minutes of a sustained 250 °C exhaust. The estimate for the plate is 1.7-2.8 minutes (B6).
    - Report: both opening times, the plate's lag behind T_exh, and whether the plate thermostat reset during the test (the firmware's stall latch should hold the fan off).
- **The cell step-up in Rev A reacts to the pod cell, not the head.** RT2 is on the live cell in the pod, so on the counter the 52 °C step-up will rarely act. The head numbers that matter come from the dummy-cell thermocouple: log it, the make-up air in the inlet gap and the exhaust over a 20-minute sear (lead 12.1 item 7), and over 60 minutes at each speed for S1. The lead sets the step-up threshold from these logs. Rev A also checks the 30-degree seam: smoke at the seam with a thermocouple in the inlet gap, at switch-on and hot, and after waving a hand or a card past the drum; one 15-degree and one 30-degree seam insert (lead 12.1 item 7; `build_and_test_plan.md`).
- The protected 35E is acceptable in the pod for cold bench work; for runs where the pod gets warm, use the 30Q with PB1.

**Rev B (looks-like, works-like, clear PC dome, printed puck). Decided by lead 9.7.**
- **Rev B runs tethered from the Rev A electronics box until the in-head board arrives.** The looks-like head carries the ring, the button and the dummy cell with its thermocouple. The ring and button wires (W35-W39) join the umbilical with W26-W34, W47 and W48. The live cell stays in the pod.
- The module stack does not fit the Ø74 × about 23 mm head with the cell: the Keystone 1043 is about 77 mm long [recalled], and two Pololu boards, the charger board and the XIAO need roughly 15-25 cm² beside the cell (est.).
- Live-cell-in-head tests (S1, S2) wait for the in-head board (BOM RB-04, a first spin of Part B), and run only after the dummy cell has passed S1 in that position (A11 rule 6). Any live cell in the head is the 30Q class with its protection (lead 9.5). Only then does the cell step-up act on the cell in the head; the in-head board keeps its own heat within 0.3 W at Medium and 0.6 W at High, with the fan's power stage on the fan board at the neck foot, under the neck heat shield (lead 12.1; revision 4: B1, B6, B7). The Rev B in-head board (RB-04) must follow that split too.
- **Rev B fan (lead 9.7):** the printed 80 mm wheel on a small outrunner with a sensorless ESC is the planned route (`FAN_OUTRUNNER_ESC`, A6). The fallback is the 7530 under a taller swap-in cap (+14 mm), with the Rev A wiring and profile, so Rev B never waits on the wheel.
- The in-head board must drive whichever Rev B fan is chosen: the ESC and the 7530 both want 12 V (Issue 24).

## A11. Safety rules: lithium cells, hot surfaces, glass and fire

**Lithium cells**
1. Buy genuine cells only from a named specialist (18650BatteryStore, IMR Batteries; P03). Never marketplace cells with inflated capacity. A bare flat-top 30Q is always used with its protection board PB1 (lead 9.5).
2. Never solder to a cell. Use the holder. The cell goes in last, after stages 1-5.
3. The fuse sits within 50 mm of the cell's + terminal, first in line.
4. Charge only while you are in the room, on a tile or metal tray or in a charging bag, away from the stove, never on a warm lid, never overnight.
   - **One controlled exception (lead 12.5 item 8):** charging test E2 includes one warm start, to check "waiting to charge", the fold-back and the charge time from about 50 °C.
   - It runs once, only after S1 has passed, attended throughout.
   - Take the power puck off the lid and put it in the charging bag on the tile.
   - Every other charge follows the rule above.
5. Never charge a cell that is below 2.5 V, dented, or has a torn wrap: take it to a battery recycling point. Charge only at 5 to 43 °C (lead 9.5): with the CE wire the firmware waits by itself (white breathing segment); without it, unplug when one segment blinks red and wait until the lid has cooled (A8).
6. **Dummy cell first in every new thermal situation (lead 9.5; S1 as restated by lead 12.1 item 5).** A live cell goes into the head only after the dummy cell, with the 0.3 W heater beside it and **measured in still air**, has stayed:
   - **under 48 °C after a 20-minute cook at Medium**, and
   - **under 55 °C after 60 minutes at any speed** (Low, Medium and High, one run each), **with the step-up applied by hand** as the firmware does it: at Low go to Medium when the dummy reads 52 °C; at Medium and High nothing changes (capped at Medium, lead 12.6 item 5);
   - and, for the fan-off case S2, under 60 °C and never above 75 °C.
   Run it in the production heat configuration (revision 4): the fan-board stand-in heater at the neck foot, the neck heat shield and the reflective head underside. The procedure, the heaters and the expected results are in A10. Expected margins: about 5 K after 20 minutes at Medium; about 2.4 K at Low with the step-up (0.6 K in the pessimistic case); 3.6 K at Medium (1.9 K); 7.8 K at High (4.5 K). Low without the step-up fails by about 1.5 K. Because the Low margin is under 3 K (marginal, lead 12.5 item 5), the taped-seam experiment S5 runs on Rev A in any case (A10 step 6).
7. **Abort a live-cell test when the cell reads 55 °C (lead 9.5).** The log shows `CELL_55_ABORT_TEST` and the lit segments blink red. Turn off the heat; lift the lid off with oven gloves. Before that, from 52 °C, the firmware has already moved a fan at Low up to Medium (`CELL_STEPUP_ON`, lead 12.1, capped at Medium by 12.6 item 5): that is a cooling aid, not a warning and not a reason to stop. The firmware stops the fan at 58 °C with the 35E profile (P03 §3.1) and 65 °C with the 30Q profile (lead 9.5); the 72 °C TCO is the hardware layer.
8. Keep the wrap intact: no sharp printed ribs, no screws near the cell, Kapton or fish paper wherever anything touches it. At least 1 mm of insulation between the cell and any board (lead 9.5).
9. Plan for a venting cell: lift the item with tongs into the metal pot, put the lid on, take it outside if that is safe, ventilate, do not breathe the fumes. Plenty of water is acceptable on lithium-ion (K08).
10. Storage: SW1 off, J1 unplugged, and the cell out of the holder in its plastic case or the charging bag. The logic and ring draw roughly 80-150 mA (est.) and would flatten the cell in a day or two.
11. Do not short anything on purpose to "test" the fuse or the cell protection.

**Hot surfaces**
12. The metal basting cover, the basket and the pan exceed 100 °C. Use oven gloves. Route the umbilical up and away from the burner; it must never touch the pan or a burner. The same goes for the laptop's logging cable to the XIAO, and the laptop stays off the stove.
13. The puck and its wiring sit in 70-85 °C air (spec 6.3, est.). Only silicone wire and crimp splices there; solder joints stay in cool air.

**Clear PC dome (Rev B)**
14. Fan-on only, induction or electric, pan at 230 °C or below, never unattended (lead D1, K10). With the fan off it reaches 120-140 °C and sags (K10). **If the fan stops for a fault, low battery or USB, turn off the heat and take the lid off the pan with oven gloves.** **After a fire stop, or if you see flame, turn off the heat and leave the lid on** (rule 20), even if the PC dome distorts: lifting it feeds the fire.
15. Clean PC with water and mild soap only; alcohol and some degreasers craze it (K10).

**Glass samples**
16. Tempered glass can break without warning. Wear eye protection when glass is hot. The thermal-shock test (S4) runs behind a shield.

**Fire and gas**
17. Never leave the rig unattended on a hot stove.
18. The fire test S3 is a deliberate oil fire: never at home, never in any kitchen, and never run by you alone. It runs only at a test lab, by a trained operator in a fire-rated bay or outdoor fire-training area, after week 8 (`build_and_test_plan.md` S3 in section 4.5, and 4.9 for what the lab needs; D3's section 4.20 is now 4.9). At home you check the fire trips with controlled heat and no flame (build plan T16 in section 4.5; stage 8 test plugs).
19. **Gas (lead 9.4, 12.1 item 4).** The airflow study did not model gas: flame gases are expected to reach the fresh-air inlet more strongly than on electric hobs. Until the Rev A gas test has run, the lid counts as simulated for induction, ceramic and electric hobs only. That gas test logs the make-up air in the inlet gap, the exhaust and the head (dummy cell) on a medium flame with the 12 in pan and with the 10 in pan. No gas cooking with the fire stop enabled until test A3 has set the thresholds. The A3 gas run itself: the thermocouple survey with the dummy cell first (K11 P0); the fire stop in log-only mode (`ALLOW_GAS_SURVEY_MODE = true` and the serial command `gasA3`, A12.4), which lasts only until the next reset; TH1 in place; a second person at the hob with the fire kit; never on the PC dome. Set `ALLOW_GAS_SURVEY_MODE` back to false and upload again after A3.
20. In a pan fire: turn off the heat and leave the lid on (spec 8). The fan stops by itself (except in the A3 log-only mode, where TH1 is the cut: switch SW1 off).

## A12. Firmware

### A12.1 Install and settings

1. Install the Arduino IDE (2.x). In Boards Manager add the **"Raspberry Pi Pico/RP2040" core by Earle F. Philhower (arduino-pico)**; its installation notes give the package URL.
2. Library Manager: install **Adafruit NeoPixel**. EEPROM comes with the core.
3. Tools > Board: **Seeed XIAO RP2040**. Open `firmware/panhalo_proto/panhalo_proto.ino`. If the first upload does not find the board, hold the XIAO's BOOT button while plugging it in.
4. Edit section 1 of the sketch to match the build:

| Setting | Default | Change when |
|---|---|---|
| `FAN_TYPE` | `FAN_7530_4WIRE` | V1 blower, Nidec, or the Rev B outrunner (`FAN_OUTRUNNER_ESC`) connected |
| `CELL_TYPE` | `CELL_35E` (stricter, 58 °C stop) | The 30Q with PB1 is in the holder (65 °C stop) |
| `CLOSED_LOOP_RPM` | `false` | rpm targets are set from test A1; natural for the Nidec |
| `USE_HALL` | `true` | No Hall sensor fitted |
| `USE_CE_PIN` | `false` | W20 is wired to the charger's CE pad: set `true`. It gives "waiting to charge", the automatic start, the half-rate fold-back above 38 °C and the 8 h charge limit (lead 12.1 items 5 and 6) |
| `USE_VBUS_SENSE` | `true` | - |
| `HOT_LID_WAKE_DEFAULT` | `true` | It must be **off for the fan-off test S2** (K11): set `false` and upload again. Serial `g` toggles it only until the next reset, and a watchdog reset, a dip in the logic supply or SW1 would turn the wake back on in the middle of the test |
| `ALLOW_GAS_SURVEY_MODE` | `false` | **Only for the A3 gas run** (lead 9.4): allows the serial command `gasA3`. Back to false afterwards |
| `MEDIUM_LPS_DEFAULT` | 4.00 L/s | Lead 12.4: Medium is 4.0 L/s. Go lower (down to 3.60) only on measured data: noise at Medium above 45 dBA and, at the lower flow, exhaust 73 °C or less, S1 passing with 3 K or more to spare and the fog test passing. A value outside 3.60-4.00 does not compile |
| `NUM_PIXELS`, `RING_IS_RGBW`, `RING_ROTATE` | 24, true, 0 | 16-pixel or RGB ring; turn the pattern so the dark pixels sit under the dividers |

### A12.2 What the user sees (lead decisions, sections 3, 9.4 to 9.6 and 12.1)

| Action or event | Result | Ring |
|---|---|---|
| Short press from OFF | Fan on at MEDIUM (the cell step-up never lifts MEDIUM) | 2 white segments (3 amber pulses first if the filter is due) |
| Short press while running | MEDIUM -> HIGH -> LOW -> MEDIUM | 1 / 2 / 3 segments = the speed actually running |
| Hold 1 s while running | OFF, or RUN_ON if the exhaust is at or above 45 °C (or a 30Q cell is above 60 °C) | Dark, or slow breathing |
| Hold from OFF (outside the reset window), any length | Nothing. A cap held down (a lid resting on its head) never starts the fan and never resets the counter | - |
| Short press during RUN_ON | Back to MEDIUM | 2 segments |
| Hold during RUN_ON | Ignored: run-on is protective | - |
| Exhaust above 85 °C for 60 s (lead 9.4) | One speed up, silently; back after it falls below 82 °C (at least 30 s later) | Shows the higher speed |
| **Cell above 52 °C for 10 s (lead 12.1, provisional; capped at MEDIUM by lead 12.6 item 5)** | At LOW (or in run-on) the fan runs MEDIUM, silently; at MEDIUM and HIGH nothing changes. Back to LOW when the cell is below 48 °C for 10 s, and at least 60 s after it began. The exhaust step-up still adds one speed on top (LOW with both runs HIGH; MEDIUM with the exhaust step-up runs HIGH). The battery derating caps win. Not with the cell sensor faulty, not in a fault, not in the serial TEST state. It never starts the fan by itself; a lid switched on with a warm cell and set to LOW runs MEDIUM at once | Shows the speed actually running |
| OFF and exhaust 50 °C or more (hot-lid wake) | RUN_ON at LOW | Breathing |
| Exhaust sensor open or short (lead 9.4) | Fan to HIGH, or the highest speed the battery derating allows. Short press: nothing. Hold 1 s: fan off. From off, a press runs it at HIGH again. Sensor back plus a press: fault cleared, fan at MEDIUM. USB or removing the cartridge stops it; it does not restart by itself | The running segments blink red and white at 1 Hz; dark with the fan off |
| Fire stop: 150 °C, or 5 K/s above 120 °C, or the sensor lost above 120 °C (lead 9.4, provisional) | Fan off, latched. The latch is kept in flash, so a reset, SW1 or a new upload does not clear it. A press with the exhaust below 60 °C clears it and starts MEDIUM. Presses do nothing while USB power is in. The log names the cause (`FIRE_LEVEL`, `FIRE_RATE`, `FIRE_SENSOR_LOST`) | Whole ring red, 2 Hz |
| Cell too hot (58 °C 35E / 65 °C 30Q), fan stall | Fan off, latched. A press clears it once the cause has gone (cell below 50 °C) and starts MEDIUM | Whole ring red, 2 Hz |
| Low battery warning (under 3.45 V), or cell at 55 °C or more | Keeps running. At 55 °C the log shows `CELL_55_ABORT_TEST` (lead 9.5) | The lit segments blink red twice every 10 s; the count still shows the speed |
| Low battery cut (under 3.10 V for 5 s) | User speeds stop; run-on allowed down to 3.00 V. Once run-on has stopped at 3.00 V, no automatic wake until USB power is seen or the cell reads 3.60 V. This lockout is kept in flash | One segment red, 1 Hz, for 10 s |
| USB in the charger | Fan off, presses ignored. Cell outside 5-43 °C: with the CE wire, charging is held off and starts by itself inside 7-41 °C ("waiting to charge", lead 12.1); without it, the charger keeps charging and you should unplug. Cell above 38 °C (CE): half the average current until below 36 °C, silently. 8 h of charging without reaching full (CE): charging held off until unplugged | Moving segment (also at half rate); full ring for 10 s when charged. Waiting to charge (CE): **one white segment breathing slowly, no red**. One segment blinking red: no CE build with the cell outside the window, or the 8 h charge limit (CE) |
| No cartridge | Fan locked out in hardware; a press is refused | One amber segment blinks |
| A cartridge is fitted (Hall sees the magnet again), or switch-on | 10 s new-cartridge window | One white sweep, then one amber segment for 10 s |
| Hold 5 s, starting inside that window | Filter counter reset ("new cartridge") | 3 white pulses |
| Hold 5 s outside the window | Nothing (`RESET_IGNORED`) | - |
| Fire condition in the A3 log-only mode | Logged, fan not stopped | Whole ring red, 2 Hz, while it lasts |

Blinks are 2 Hz or slower and transitions fade over about 0.4 s (K14). **The ring always shows the speed actually running:** the number of lit segments is the running speed, including either step-up, and red is added by blinking those same segments. The only times a single red segment shows are with the fan stopped: the low-battery cut, a refused start on a low cell, and, in a build without the CE wire only, a cell outside the charge window on USB. Two breathing patterns exist: run-on breathes the running segments over 4 s with the fan on; waiting to charge breathes one segment over 8 s on USB, where the fan can never run. The ring patterns for the sensor fault, low battery, charging, the cartridge window and no cartridge are the spec's proposals (spec 5.3.4); U1 confirms them.

### A12.3 Thresholds and the test that sets each

All values are constants in sections 1, 3 and 4 of the sketch. Every one is provisional. Test IDs as in the tag note at the top.

| Constant | Value | What it does | Set or confirmed by |
|---|---|---|---|
| `MEDIUM_LPS_DEFAULT` (allowed `MEDIUM_LPS_MIN`-`MAX`) | **4.00 L/s** (3.60-4.00) | MEDIUM set-point (lead 9.3, 12.4; was 3.65 L/s in firmware 0.3). The 1-D model gives 46.9 dBA at 4.0 L/s and 45.4 dBA at 3.6 L/s, with about 4 dB of uncertainty (`v2_fix.md`): measure early. Serial `m3.80` tries another value until reset | A5 |
| `dutyPct` (7530) | 77 / 92 / 100 / 100 % | Open-loop duty for LOW / MEDIUM at 3.6 / MEDIUM at 4.0 / HIGH, hot. MEDIUM interpolates; at the 4.0 L/s default it is 100 %, the same as HIGH, because the 7530 cannot reach 4.0 L/s hot (Issue 25) | A1 (hot run) |
| `rpmTarget` (Nidec, outrunner) | 3,830 / 4,280 / 4,580 / 6,050 rpm | Closed-loop targets: spec D3 5.1 hot points (4,320 rpm at 3.65 L/s) | A1 |
| `dutyPct` (outrunner ESC) | 38 / 43 / 46 / 60 % throttle | Starting points for a motor that reaches about 10,000 rpm unloaded at 12 V (est.) | A1 |
| `T_STEPUP_ON_C` / `OFF` | 85 / 82 °C | One-step speed-up (lead 9.4). The hot-side parts are rated 120 °C continuous | A3 |
| `STEPUP_DELAY_MS`, `DWELL` | 60 s, 30 s | Delay before stepping up; minimum time stepped up | A3, A5 |
| `T_CELL_STEPUP_ON_C` / `OFF` | **52 / 48 °C** (new in 0.4) | Cell-temperature step-up (lead 12.1 item 5, provisional): LOW to MEDIUM. The exhaust step-up adds on top; the derating caps win | Rev A and Rev B head logs (dummy cell), S1 |
| `CELL_STEPUP_MAX_SPEED` | **MEDIUM** (1) | The cell step-up never lifts above MEDIUM (lead 12.6 item 5): a step from MEDIUM to HIGH does not reliably cool the cell (B7) | Lead decision; Rev B in-head logs |
| `CELL_STEPUP_DELAY_MS`, `CLEAR_MS`, `DWELL_MS` | 10 s, 10 s, 60 s | Above 52 °C for 10 s to step up; below 48 °C for 10 s, and at least 60 s stepped up, to step back. The cell changes over minutes, so this costs nothing and stops sensor noise from toggling the speed | S1, U1 |
| `T_RUNON_ENTER_C`, `EXIT` | 45 °C | Run-on after "off" while hot; ends below 45 °C after at least 60 s | A3, S1 |
| `RUNON_MAX_MS`, `_HOT_MS` | 10 min, 15 min above 60 °C | Run-on cap (long run-on desorbs odour) | F2 |
| `T_HOTLID_WAKE_C` | 50 °C | Hot-lid wake from OFF; extends run-on while above it | S1, S2 |
| `HOTLID_RATE_KPS` | 0.5 K/s for 20 s above 40 °C | "Rising fast" wake. The spec gives no number: placeholder | S2 |
| `T_FIRE_LEVEL_C` | **150 °C** | Fire stop by level (lead 9.4, provisional) | A3 (gas maximum), S3 |
| `FIRE_RATE_KPS`, `T_FIRE_RATE_ARM_C` | 5 K/s over 2 s, **armed above 120 °C** | Fire stop by rate of rise (lead 9.4). A sensor lost while it last read above 120 °C is also fire (Issue 19) | A3, S3 |
| `FIRE_CONFIRM_TICKS` | 3 (0.3 s) | Noise rejection | S3 |
| `T_FIRE_CLEAR_C` | 60 °C | Restart needs exhaust below this plus a press | S3 |
| `T_CELL_WARN_C` | 55 °C | Warning and `CELL_55_ABORT_TEST`: live-cell tests stop here (lead 9.5). A compile-time check keeps 48 < 52 < 55 °C < the stop | S1 |
| `T_CELL_HOLD_C` | 60 °C (30Q only) | Fan held at LOW or above: it cools the cell | S2 |
| `T_CELL_STOP_C` | 58 °C (35E, P03 §3.1) / **65 °C (30Q, lead 9.5)** | Stop discharging (latched fault, clears below 50 °C) | S2 |
| `T_CHG_MIN_C`, `MAX` | 5 / 43 °C, 2 K hysteresis | Charge window (lead 9.5). With CE: charging held off ("waiting to charge") and restarted by itself inside 7-41 °C (lead 12.1). Without CE: red warning only | E1, E6 |
| `T_CHG_FOLD_ON_C` / `OFF` | **38 / 36 °C** (new) | Charge-current fold-back (lead 12.1 item 5). CE build only | E6 |
| `CHG_FOLD_PERIOD_MS`, `CHG_FOLD_ON_MS` | 60 s, 30 s | Prototype fold-back: charging enabled 30 s of every 60 s, half the average current | E6 |
| `CHG_ON_LIMIT_MS` | 8 h | Firmware charge-time limit (CE build), because CE switching restarts the charger's own timer | E6 |
| `V_LOW_WARN` | 3.45 V | Low-battery warning | E2 |
| `V_CAP_MEDIUM`, `V_CAP_LOW` | 3.50 / 3.30 V | Derating: no HIGH below 3.50 V; LOW only below 3.30 V (spec's 8 / 5 / 3.5 W table as speed caps). Applies to the sensor-fault HIGH too | E9 |
| `V_CUT_USER`, `V_CUT_PROTECT` | 3.10 / 3.00 V, held 5 s | User speeds stop; run-on stops. The cell's own protection is the backstop | E9, E2 |
| `V_WAKE_REARM` | 3.60 V | After run-on stops at 3.00 V, automatic wakes stay off until USB power is seen or the cell reads this. Kept in flash across a reset | E9 |
| `V_CHG_FULL`, `RESUME` | 4.10 / 3.95 V | Firmware charge stop (needs CE) | E6 |
| `FILTER_DUE_WH` | 8.0 weighted hours | About 30 typical cooks: weights 0.6 / 1.0 / 1.5 per hour (spec 5.3.4) | F3 |
| `RESET_SWEEP_MS`, `RESET_WINDOW_MS` | 1 s, 10 s | New-cartridge window (spec 5.3.4, proposed) | U1 |
| `STALL_MS`, retries | 3 s, 3 retries 5 s apart | Locked rotor | E10 |
| `DUTY_SLEW_PCT_S`, `RPM_SLEW_PER_S` | 6 %/s, 300 rpm/s | Speed changes are not heard as steps | A5 |
| `RING_LEVEL` | 26 (about 10 %) | Ring brightness cap; a 24-pixel ring at full white can pull about 1.4 A (P03) | U1 |

Sensor faults: an open or shorted NTC for 1 s gives a sensor fault. With the exhaust sensor faulty the fan runs at HIGH (lead 9.4) and TH1 is the only fire protection, so stop the test and fix the sensor. An exhaust sensor that goes open or short while it last read above 120 °C is treated as fire. With the cell sensor faulty a running fan carries on at MEDIUM, the cell step-up does not act, and on USB charging is held off (with CE); the fan cannot be started at HIGH on an exhaust-sensor fault while the cell sensor is also faulty.

### A12.4 Log and bench commands

One CSV line per second on the USB serial port (115200). Use any serial terminal that saves to a file. Lines starting with `#` are comments. The configuration lines at the top give the fan, the cell, the Medium set-point with its duty and rpm, and every trip setting.

`t_s, state, user_spd, run_spd, stepup, cell_stepup, cap, rail, duty_pct, rpm, rpm_set, T_exh_C, dTdt_Kps, T_cell_C, V_bat, V_bus, usb, ce_inhibit, chg_fold, charged, cart, hotlid_wake, filter_wh, filter_due, fault, events`

`stepup` is the exhaust step-up (0 or 1) and `cell_stepup` the cell step-up (0 or 1, new in 0.4). `run_spd` is the speed actually running after both and after the derating cap `cap`. `ce_inhibit` is 1 while the firmware holds charging off (waiting to charge, charged, the off half of the fold-back, or the 8 h limit); `chg_fold` (new in 0.4) is 1 while the charge fold-back is active.

`events` lists what happened in that second, for example `BTN_SHORT;ON_MEDIUM`, `STEPUP_ON`, `CELL_STEPUP_ON`, `CELL_STEPUP_OFF`, `CHG_TEMP_WAIT`, `CHG_TEMP_OK`, `CHG_WAIT_USB_OUT`, `CHG_FOLD_ON`, `CHG_FOLD_OFF`, `CHG_TIMEOUT`, `FIRE_RATE;FAULT_FIRE`, `FIRE_LATCH_RESTORED`, `SENSOR_FAULT_RUN_HIGH`, `FAULT_FAN_OFF`, `CELL_55_ABORT_TEST`, `RESET_WINDOW`, `FILTER_RESET`, `RESET_IGNORED`, `MEDIUM_SETPOINT`, `WAKE_REARMED`, `WAKE_LOCKOUT_RESTORED`. Example from the desktop test run (firmware 0.4 with the cap at Medium, 7530 profile, Medium at 4.0 L/s, so 100 % duty; the user steps to LOW at second 2; a 3.16 kΩ cell plug, 53.4 °C, from about second 6; a 70 °C exhaust from second 18):

```
1,MEDIUM,M,M,0,0,H,1,100.0,990,0,25.0,0.00,25.0,3.900,0.00,0,0,0,0,1,1,0.000,0,,BOOT;RESET_WINDOW;BTN_SHORT;ON_MEDIUM
2,LOW,L,L,0,0,H,1,77.0,4770,0,25.0,0.00,25.0,3.900,0.00,0,0,0,0,1,1,0.000,0,,BTN_SHORT;BTN_SHORT
17,LOW,L,M,0,1,H,1,78.2,3870,0,25.0,0.00,53.4,3.900,0.00,0,0,0,0,1,1,0.003,0,,CELL_STEPUP_ON
23,RUN_ON,L,M,0,1,H,1,100.0,5010,0,70.0,0.00,53.4,3.900,0.00,0,0,0,0,1,1,0.005,0,,BTN_HOLD_1S;USER_OFF
```

Line 17: the user chose LOW, MEDIUM runs (cell step-up; the duty is still slewing up to MEDIUM's). Line 23: run-on (LOW) plus the cell step-up runs MEDIUM. With the user at MEDIUM the cell step-up would change nothing (capped at MEDIUM).

Serial commands (type, then Enter):
- `?` help; `c` print settings; `h` reprint the header; `g` toggle hot-lid wake (until reset).
- `t55` bench test at a fixed 55 % duty (`t0` or `x` ends it); `s` duty sweep 20-100 % in 10 % steps of 20 s (for test A1). TEST is a bench-only state reached only over serial; every protection still applies and a button press ends it.
- `m3.80` sets the Medium set-point (3.60 to 4.00 L/s) until the next reset, for the A5 noise runs. Values outside the range are refused. Write the chosen value into `MEDIUM_LPS_DEFAULT`.
- `gasA3` makes the fire stop log-only until the next reset, **for the A3 gas run only** (lead 9.4, spec 9.3 A3). It works only in a build with `ALLOW_GAS_SURVEY_MODE = true`. While it is on, every log line carries `FIRE_LOG_ONLY`, and a fire condition logs `FIRE_LEVEL` (or `FIRE_RATE`, `FIRE_SENSOR_LOST`) with `FIRE_NOT_STOPPED_LOG_ONLY` and blinks the ring red; the fan keeps running and TH1 (170 °C) is the only fire cut. Any reset returns to the normal fire stop.

### A12.5 Calibration

1. **`ADC_VREF`:** the measured XIAO 3V3 pad voltage (stage 3).
2. **`VBAT_CAL`, `VBUS_CAL`:** meter reading divided by logged reading (stage 4).
3. **NTC curves.** The sketch builds Steinhart-Hart coefficients at start-up from three (temperature, resistance) points per sensor. The defaults are the plain 10 k / B3950 curve, which the desktop test reproduces to 0.05 K from 0 to 170 °C. For better accuracy:
   - Exhaust: enter the ATH10K1R25 datasheet R-T values at 25, 100 and 150 °C, or measure your own bead's resistance (unplugged, with the meter) in ice water (0 °C), at room temperature next to a reference thermometer, and in boiling water (100 °C, minus about 1 K per 300 m of altitude). Hot water scalds: use tongs.
   - Cell: 0 / 25 / 60 °C points the same way.
4. The exhaust divider dissipates up to about 1.2 mW in the bead (est.), which may read about 1 K high in still air and less in moving air.

### A12.6 Status: not yet compiled for the target

- `arduino-cli` was not installed where this was written, and no web access was used, so **the sketch has not been compiled with the arduino-pico core and has not run on a XIAO.** This is still true for version 0.4: on 23 November 2026 the machine had no `arduino-cli`, no arduino-pico board package and no ARM compiler, and none was installed. The first real compile is still step 3 of "Do this first".
- What was done instead, for version 0.3:
  - A line-by-line desk check, and a desk check of every state transition and of the start-up defaults (A12.7).
  - A compile on a desktop PC (g++, `-Wall -Wextra`, no warnings from the sketch) against small stand-in headers for Arduino, NeoPixel, EEPROM and the pico-sdk PWM and clock calls, for the default build and eight variants (closed loop, V1, 30Q, CE, Nidec, outrunner ESC, gas-survey build, 16-pixel RGB ring).
  - A scripted test harness that drives the real state machine with simulated button presses, temperatures, voltages, USB, Hall and tach pulses: **52 scenario runs, 261 checks, all passing.** It covers the version 0.2 scenarios with their expectations moved to the new rules, plus new ones: the 150 °C level and 120 °C rate arm, the four stage-8 fire checks with their plug values, the exhaust-sensor fault at HIGH (hold to stop, press from off, USB and cartridge stops, derating, both sensors broken), the clear-and-start press, the Medium set-point and the `m` command, the 24-pixel segment map, the lit-segment red reminder, the charge-window ring, the 30Q 65 °C stop and the 55 °C event, amber for no cartridge, the reset window and a cap held for 60 s, the log-only gas mode and its refusal in the normal build, the ESC pulses and arming, the start-up defaults, and the wake lockout across a reset.
  - **Mutation checks:** each new rule was broken on purpose in a copy of the sketch (rate arm back to 100 °C, level back to 140 °C, sensor fault at MEDIUM, no USB stop for the fault fan, no derating in a fault, no reset window, 30Q stop at 70 °C, clear-to-off, 16 pixels, one-segment reminder, no cell-sensor check, red for no cartridge, a 3.70 L/s default, log-only ignored, the mode tag missing, the lockout in RAM only). The harness caught every one.
  - The harness is now kept next to the firmware: **`firmware/host_test/`** (`harness.cpp`, the stand-in headers in `mock/`, and `run.sh`). Run `firmware/host_test/run.sh` on any PC with g++: it builds the sketch and the eight variants in a temporary folder and prints one line per scenario and the total. It is not part of the sketch; the Arduino IDE ignores it. Re-run it after every firmware change.
- **Version 0.4** (lead 12.1 items 5 and 6), same method:
  - No compiler warnings from the sketch in any of the nine builds.
  - **77 scenario runs, 441 checks, all passing** (version 0.3: 52 runs, 261 checks). Revision 4: the Medium default moved to 4.00 L/s (lead 12.4), so scenario 60's default check was changed to the 4.0 L/s point and a check that `m3.65` still interpolates was added. Revision 4 amendment (lead 12.6 item 5, step-up capped at MEDIUM): scenarios 71, 74, 76, 77, 79, 80 and 82 expected MEDIUM plus the cell step-up to run HIGH; they now expect MEDIUM and test the step from LOW instead, and new scenario 90 checks the cap against the exhaust step-up (MEDIUM + cell stays MEDIUM, + exhaust reaches HIGH, run-on + cell = MEDIUM).
  - New scenarios: step-up enter and release with the 3.16 kΩ and 4.12 kΩ plug temperatures (no step before 10 s, held inside 48-52 °C, CSV column, ring), LOW to MEDIUM and the cap at MEDIUM, noise (51/53 °C and 47/49 °C alternating every 3 s change nothing), the 60 s dwell, both step-ups together (LOW runs HIGH, then each releases separately), the derating caps at 3.50 V and 3.30 V over one and two step-ups, HIGH stays HIGH, cell sensor open and shorted (step-up drops, the fault speed stays MEDIUM, a press after the sensor returns starts stepped up), the 55 °C event and the 58 / 65 °C stops still winning, run-on (stepped up, not extended), switch-on with a warm cell, a reset inside the 48-52 °C band, the `m` set-point under a step-up, presses during a step-up, the 30Q cell-hold run-on, waiting to charge with CE (held off, one white breathing segment, no red, hysteresis, automatic start on cooling and on the cold side, unplug event, an already-charged cell stays dark, a cell-sensor fault on USB holds charging off and shows the fault), the charge fold-back with CE (50 % CE duty at 40.3 °C, the moving segment through the off half, hysteresis at 37.4 °C, release at 30 °C, waiting overriding it, resuming at half rate from waiting, the charge-time counter running only while charging is enabled, unplug), the 8 h charge limit (held off, red segment, cleared by a new cable, waiting time not counted), no fold-back or limit without CE, and without CE (red stays; the 2.2 kΩ plug is a CELL_HOT stop with the 35E profile).
  - **Mutation checks, now scripted in `run.sh`: 31 of 31 caught.** Each breaks one new rule in a copy of the sketch: threshold 54.5 °C, no hysteresis, step-up not added, the cap removed, the cap constant set to HIGH, the exhaust step-up suppressed while the cell step-up is on, derating bypassed, HIGH wraps to LOW, acting with a faulty sensor, no entry delay, no dwell, no release delay, not in run-on, flag cleared at OFF, no ON event, wrong CSV column, red while waiting with CE, CE not held, no automatic start, no charge hysteresis, white without CE, breathing on an already-charged cell, no unplug event, fold-back at 40.5 °C, no fold-back hysteresis, fold-back without the off half, fold-back holding charging off entirely, no charge-time limit, waiting time counted toward the limit, the CE rules acting without CE, no fold-back event. `run.sh --quick` skips them. The version 0.3 mutations were run by hand and are not in the script. (Since the cap, the old mutant "step-up on a sensor-fault fan" is equivalent: fault speeds are MEDIUM or HIGH, where the capped step-up adds nothing. It was dropped.)
- What could still go wrong at the first real compile: library or core function names (`rp2040.wdt_begin`, `EEPROM.commit`, the pico-sdk `pwm_*` calls are as recalled), Arduino's automatic prototype generation, `static_assert` on `constexpr float`, and `isnan` visibility. Fix and note them.
- The fire latch, the wake lockout and the filter counter live in the flash-emulated EEPROM. An upload does not clear them; an "erase all flash" upload option does. After such an erase, re-run stage 8 step 5.
- First run on hardware: confirm the 25 kHz PWM (or the 50 Hz servo pulses for the ESC) with a multimeter's frequency range or a scope, the tach count, and that the dark pixels sit under the dividers (`RING_ROTATE`).

### A12.7 State machine desk check (versions 0.3 and 0.4)

Every state was checked against every event: short press, 1 s hold, 5 s hold, a cap held for 60 s, USB in and out, cartridge out and in, the step-up, run-on and wake temperatures, the three fire paths, both sensor faults, the cell limits, the four voltage limits, a stall, the serial commands, and a reset or power cycle in each state.

**Start-up defaults (any reset, brown-out or power-up):** the EN pin is driven low as the first line of `setup()` (R2 already holds it low); PWM 0 % for a 4-wire fan, Q4 off for the V1, no pulses for the ESC; state OFF; the next press starts MEDIUM; Medium set-point, hot-lid wake and the fire stop at their compiled defaults (the log-only mode is never on after a reset); no derating cap, no step-up; a button held through power-up is ignored until released; the watchdog restarts the loop after 4 s. Two things are restored from flash on purpose: a fire latch (the unit comes up in FAULT FIRE) and a spent run-on reserve (no automatic wake until 3.60 V or USB).

**What the check found and fixed in 0.3:**
1. Battery derating did not act on a fan that runs on a sensor fault: a press from off on a weak cell would have run HIGH. It now applies.
2. A sensor-fault fan stopped by USB or by taking the cartridge off would have restarted by itself when the cable or cartridge came back. It now stays off until a press (spec 5.3.4: "Asleep" after charging or refitting).
3. The low-battery wake lockout lived in RAM. A brown-out reset of the logic boost on a nearly flat cell would forget it, and the hot-lid wake could start, sag, reset and start again. It is now kept in flash.
4. With both NTCs broken, a press could have run the fan at HIGH with no cell temperature at all. It is now refused (`REFUSE_NO_CELL_NTC`), as a cell-sensor fault alone already was.
5. The serial `g` command toggled the hot-lid wake on any word starting with g, so `gasA3` would also have flipped it. Single-letter commands now must stand alone.

**Version 0.4: choices where lead 12.1 is silent** (each chosen to be the safest for the cell and the least surprising for the cook; each has a harness scenario):
1. **Noise and timing.** Step up after 10 s above 52 °C; step back after 10 s below 48 °C and at least 60 s after the step began. The cell's temperature moves over minutes, so the delays cost nothing, and the 4 K band plus the dwell stop the fan from hunting audibly.
2. **Switch-on with a warm cell.** The step-up flag follows the cell in every state, the fan off included. The first press always gives MEDIUM, which the capped step-up leaves alone. If the cook then chooses LOW with the cell still above the threshold, the fan runs MEDIUM at once (two segments) rather than LOW and then jumping 10 s later. The flag alone never starts the fan.
3. **Run-on.** The step-up applies in run-on, as the exhaust step-up already did in 0.3 (LOW run-on runs MEDIUM, two breathing segments). It does not extend run-on: run-on still ends on the exhaust rule, and the 30Q cell hold at 60 °C remains the only cell-driven run-on.
4. **Both step-ups:** the cell step-up lifts LOW to MEDIUM and no further (lead 12.6 item 5, `CELL_STEPUP_MAX_SPEED`); the exhaust step-up then adds one speed and may reach HIGH (LOW with both runs HIGH). The derating caps apply last. A sensor-fault fan (HIGH or MEDIUM) gets no step on top.
5. **Cell sensor faulty.** The flag drops at once (`CELL_STEPUP_OFF`) and the 0.3 cell-sensor fault takes over (running fan at MEDIUM). When the sensor returns, the flag is re-learnt from scratch (10 s above 52 °C).
6. **Reset.** The flag lives in RAM. After a reset it is re-learnt within 10 s; a cell left between 48 and 52 °C starts unstepped until it passes 52 °C. The 55 °C event and the 58 / 65 °C stops do not depend on it.
7. **The Medium set-point.** The step-up moves by speed, not by flow: LOW steps to the Medium set-point in use, including one set with `m` until reset; MEDIUM and HIGH are not changed by the cell step-up.
8. **Presses during a step-up** still move the chosen speed (MEDIUM, HIGH, LOW); the ring shows the running speed, so with the cell warm, pressing from MEDIUM the cook sees 2, 3, 2, 2 segments (MEDIUM, HIGH, LOW running MEDIUM, MEDIUM). The step-up cannot be pressed away; holding 1 s switches off as before.
9. **TEST state** (serial bench duty): no step-ups; the fixed duty is the point of the test. Every stop still applies.
10. **Waiting to charge, already charged.** With CE, if the cell was already full (`charged` = 1) the ring stays dark instead of breathing. A faulty cell sensor on USB holds charging off and shows the cell-sensor fault (whole ring red), not "waiting".
11. **Unplugging while waiting** is logged (`CHG_WAIT_USB_OUT`) so every entry into the waiting state has a matching exit in the log.

**Version 0.4, charge fold-back (lead 12.1 item 5 as revised):**
12. **How the prototype folds back.** The prototype charger's current is set by a fixed resistor and no XIAO pad is free, so the firmware halves the average current with CE: enabled 30 s of every 60 s, starting with the enabled half. Same average heat as 0.5 A; the cell's 10-20 minute time constant smooths it. Without CE it cannot act.
13. **Thresholds:** fold back above 38 °C, full rate below 36 °C. The fold-back state follows the cell while the cable is in, also while waiting, so charging that resumes at 41 °C starts at half rate.
14. **Safety timer.** Each CE switch-on restarts the charger's own timer [recalled], so the firmware counts enabled charging time per cable and holds charging off after 8 h without reaching full (`CHG_TIMEOUT`, one red segment). Waiting and the off halves do not count. A new cable starts a new count. 8 h covers a full charge folded back all the way (about 6.5 h).

### A12.8 Prototype runtime (rough)

The 7530 path is far less efficient than the production fan, and with Medium at 4.0 L/s (lead 12.4) it runs at full speed at Medium, the same as High. A cell step-up (lead 12.1) changes nothing on the 7530 at Medium, since Medium and High are both 100 %. From the 30Q (10.8 Wh, 80 % used = about 8.6 Wh): MEDIUM and HIGH both draw roughly 9-12 W from the cell (the 7530 flat out, 8-10 W at 12 V through U2 at about 85 %, plus about 0.5 W of logic, ring and U3 losses), so about 0.7-0.9 h. With Medium set lower by `m` (3.6-3.65 L/s, 92-93 %) it was about 7.5-10 W and 0.9-1.1 h. The 35E (12.6 Wh) gives about 15 % more. All (est.); test E3 measures it. The production numbers are in B7.

---

# Part B. Production electronics

## B1. Architecture

Revised by lead 12.1 item 5 (second wording) and, in revision 4, by CAD's hub-space study (`docs/_d4_pending/hub_space_from_cad.md`). **The heat-making power stage leaves the head; it sits at the foot of the neck, not on the outer deck.** The outer-deck board of revision 3 could not be reached: the wheel's back plate runs 0.3-1.2 mm under the cap-band skin and the outlet seam goes all the way round. Three boards and two flexes:
- **Head board** (Ø66 mm, 4 layers, two halves beside the cell [CAD V4]):
  - carries the pack (cell, protection, resettable cut-off, fuse), both cell NTCs, the charger and its power path, the MCU, the halo LEDs and the button;
  - carries one small **battery-rail switch** that feeds the fan board (B2.4; the switch position is a proposal, Issue 34);
  - **heat released in the head: at most 0.3 W at Medium (filter due included) and 0.6 W at High** (lead 12.1). Estimate: 0.18 W at Medium, 0.42 W at High (B7).
- **Fan board** (new position, B6). A Ø33 disc on an aluminium plate Ø40 × 1.5 that is insert-moulded flush as the centre of the cap-band skin (CAD variant C2), inside the foot of the neck.
  - It carries the TPS61022 5 V boost, the motor driver, the fan current sense, the fire thermostat clamped to the plate, and the joints for the five-trace tail (Hall switch, exhaust NTC).
  - Its heat goes down through the plate into the fan chamber, across the 1.1-1.2 mm gap over the rotating wheel back plate.
  - A heat shield across the neck bore above it keeps that heat out of the head.
- **Main flex** down the neck, about 12 mm wide and 19 mm drop (30 mm with an S-fold), soldered at both ends. It carries the switched battery rail and its return (up to 2.6 A) and the interlock and sensor signals.
- **Five-trace tail (lead 12.6 item 8, revised at 18:00):** one polyimide flex, about 1.8 mm wide, signals only: the Hall switch (3 traces) and the exhaust NTC (2 traces, joined in the cap band's cavity). It runs in a groove in the deck, up through one hollow service strut (2.0 × 0.4 mm slot, as CAD drew it) and in a groove in the underside of the cap-band skin to the fan board. No power crosses the seam. The Hall switch sits in a pocket in the deck's inner flange, 3.5 mm above one of **three magnets** in the chimney rim.
- **Fire thermostat on the fan board** (lead 12.6 item 8, revised): a strip-type bimetal clamped to the aluminium plate, in series with the fan supply where it is made (B6).
- **Motor leads:** three, straight up from the stator through a hollow stator stem and a potted Ø2.6 hole in the plate (motor maker to confirm; fallback in B6).

**Where the battery-rail switch sits: a deviation from the lead's wording (Issue 34).** Lead 12.1 moves "the fan boost converter and its load switch" out of the head. A load switch after the boost on the fan board would leave the flex and the boost's input connected to the cell at all times: asleep, while charging and in ship mode. That has three consequences:
- ship mode no longer isolates the boost;
- a damaged flex or a fault on the fan board becomes a live battery short at the hot neck foot;
- "off" would rest on the boost's EN pin over a flex.

**Smallest fix: the same switch at the head end of the battery rail**, driven by the same FAN_EN net. With it off, the flex, the boost and the driver have no supply at all, which is also the true off of lead 9.6. It releases about 6 mW at Medium and 34 mW at High in the head (8 mΩ, est.).

```
 HEAD BOARD (grip head)                                       MAIN FLEX (neck,          FAN BOARD (neck foot, Ø33 on the
                                                              12 mm, soldered)          Ø40 aluminium plate C2 in the skin)
 USB-C -- CC 5.1 k x2; ferrite + TVS >= 20 V + 1 uF 50 V
   | VBUS
 BQ24075 charger:  IN <- VBUS        PGOOD (low = USB) ----------------+
   OUT = VSYS --> MCU, halo LEDs, Hall supply                        |
   BAT <--+                          ISET: 1.78 k + 1.78 k switched   |
   TS  <- cell NTC 2                  by the MCU (1.0 A / 0.5 A)      |
   CE, CHG, SYSOFF <-> MCU                                            v
          |                                              FAN_EN net = MCU AND no-USB AND cartridge
 PACK: 30Q, protection >= 5 A, TCO 72-77 C, fuse 5 A,     (100 k pull-down in the head)
   cell NTC 1 (MCU) -> pack connector >= 3 A/contact            |
          | BAT (after the 5 A chip fuse)                       |
          +--> BATTERY-RAIL SWITCH (P-MOSFET <= 10 mOhm, soft start) <- FAN_EN
                         | VBAT_SW ======= 2 x 2.5 mm, 2.6 A ======> TPS61022 boost VIN
                         GND ============= 2 x 2.5 mm =============> GND (plate is NOT a conductor: anodised)
                         FAN_EN ---------------------------------> boost EN, driver EN (100 k pull-down here)
   Hall FET gate (4.7 M pull-up) <------- HALL_OUT <------------- joint <== five-trace tail (about 80 mm) ==> Hall switch
   VSYS -------------------------------- HALL_VDD -------------> joint                                    (deck flange,
   MCU ADC (divider switched in head) <-- NTC_EXH <------------- joint                                     3.5 mm over
   MCU PWM ------------------------------ PWM ------------------> driver                                    one of three
   MCU FG input <------------------------ FG <------------------- driver                                    magnets)
   MCU ADC <----------------------------- I_FAN <---------------- shunt + amplifier
                                                                   [exhaust NTC bead: seam roof, 295 deg; its leads join the tail in the cap-band cavity]
                                                                   boost +5V_FAN -> 150 C strip thermostat ON THE PLATE
                                                                   (on the fan board, clamped to the aluminium plate) ->
                                                                   +5V_MOTOR -> driver VCC -> U, V, W leads
                                                                   down the hollow stator stem -> motor
 [heat shield: aluminised polyimide across the neck bore at z about 35.5, between the fan board and the head]
```

**The fire thermostat sits on the fan board, clamped to the aluminium plate (lead 12.6 item 8, revised at 18:00).** CAD found two problems with the earlier routes: a standard thermostat body on the production inlet guard blocks part of the fan inlet, and a 4.6 mm tail does not fit the service strut (only 2.0 mm long radially). The thermostat is in series with the fan supply right where that supply is made, so no power loop crosses the seam and the tail stays at five signal traces. It senses the plate, which follows the gas in the fan chamber with a time constant of about 1.2-2 minutes. Its trip is set at about 150 °C, from measurement. The firmware's fire stop on the exhaust NTC stays the fast cut; the thermostat is the independent backup (B6). **Fallback:** a thermostat on the collector floor after the wheel, its loop through a second hollow strut. **Prototypes:** Rev A keeps TH1 on the inlet guard; Rev B tries the plate position. The exhaust NTC bead stays on the seam roof.

## B2. Block by block

### B2.1 USB-C input and protection
- 16-pin USB 2.0-type receptacle, sealed (O-ring or IPX7 type), at the back of the neck, invisible from the cook's position [CAD V4; spec 7.6]. D+ and D- unconnected.
- CC1 and CC2 each to GND through its own 5.1 kΩ. Optional: each CC through 100 kΩ to one MCU ADC pin to read the source's advertised current (K08 5.6).
- VBUS: ferrite bead (≥ 2 A), a TVS with **20 V or more stand-off** (spec 5.3.1; never a 5 V TVS, which would burn on a faulty 20 V source), 1 µF 50 V at the charger input.
- Low-capacitance ESD diodes on CC1, CC2 and the button line.

### B2.2 BQ24075 power-path charger with the NTC window (head board)
- **Charge current 1.0 A, folded back to 0.5 A while the cell is above 38 °C (back below 36 °C; lead 12.1 item 5).** ISET follows I = 890 / R [recalled, K08; P03 lists the constants as unconfirmed]. Fit **R_ISET1 = 1.78 kΩ** (0.50 A) permanently and **R_ISET2 = 1.78 kΩ** in parallel through a small N-MOSFET from an MCU pin: both together are 890 Ω, 1.00 A. The FET's 1-5 Ω on-resistance in series with R_ISET2 changes the current by under 0.3 % (est.). **With the MCU erased, resetting or asleep the pin is low and the charger runs at 0.5 A:** the slow, cool rate is the default. The firmware turns R_ISET2 on only below 36 °C (or below 38 °C if it never folded back). This keeps the charger's own safety timer running; the prototype has to use CE instead (A8), which restarts it.
- **Input limit.** ILIM 3.09 kΩ (about 0.5 A) with 1.91 kΩ switched in parallel by an MCU open-drain pin (about 1.3 A), chosen from the CC reading [recalled, K08].
- **TS window in hardware.** 10 kΩ NTC on the board directly under the cell. With the recalled TS current and trip voltages (75 µA, 0.3 V hot, 2.1 V cold), a B3435 part gives about 0-50 °C, B3950 about 3.5-47 °C, and **B about 4,250 K about 5-45.5 °C** (est., K11 audit). The firmware narrows it to **5-43 °C** (lead 9.5) through CE. Specify the NTC's B value once the TI datasheet thresholds are confirmed (Issue 12).
- **Safety timer** set by the TMR resistor (about 7.5 h with 56 kΩ [recalled]). A full charge folded back to 0.5 A all the way takes about 6.5 h (B7), close to that: confirm the timer formula and raise RTMR if needed so a slow, warm charge is not cut off [recalled: the timer scales with RTMR].
- **CE** driven by the MCU with a 100 kΩ pull-down, so a hung MCU leaves charging under hardware control. The firmware stops charging at 4.10 V (spec 5.3.1) and outside 5-43 °C (lead 9.5). **Waiting to charge (lead 12.1 item 6):** a lid put on the charger with the cell outside 5-43 °C (after cooking it is often 45-55 °C, est.) holds charging off through CE, shows one white segment breathing slowly, and starts charging by itself once the cell is inside 7-41 °C (2 K hysteresis), at the folded-back 0.5 A until the cell is below 36 °C. No red. Production always has CE wired, so the prototype's red "unplug" warning does not exist in production.
- **PGOOD** (open drain, low while input power is good [recalled]) goes straight onto the FAN_EN net (B2.4) and to an MCU input.
- **Ship mode** through SYSOFF (B5). The battery-rail switch (B2.4) is off in ship mode, so the flex and the fan board stay unpowered.
- **Power path.** The charger's system output (VSYS) now feeds only the MCU, the LEDs and the Hall supply. **The fan current no longer passes through the charger:** the battery rail to the fan board is taken from BAT after the fuse, before the charger (B2.4). That removes the old open question about the charger's battery-to-system FET carrying up to 2.6 A (K08 VERIFY 29). Spec R17 still bans the fan on USB (PGOOD on the FAN_EN net).
- Linear charging dissipates about (5 − 3.8) V × I: about 1.2 W at 1.0 A and 0.6 W at 0.5 A (est.), all in the head. Place the charger away from the cell and spread its heat into copper toward the cap. The fold-back halves it while the cell is warm.

### B2.3 Cell pack: protection, resettable cut-off, fuse, connector
Specified in spec 4.1 line 15 and 5.3.1 (lead 9.5, 9.6), from a pack house with UN 38.3 and IEC 62133-2 reports:
- 18650, 3.0 Ah, discharge rated to 75 °C (Samsung 30Q class).
- **Protection circuit:** over-current trip **5 A or more** (lead 9.5; the DW01 + single 8205A trips at 3.0-3.6 A, P03), under-voltage 2.8 V, over-voltage 4.25 V. If no protected 30Q-class cell can be bought, a flat-top cell plus a separate 1S protection board (lead 9.5).
- **Resettable 72-77 °C thermal cut-off** (Bourns SC72/SC77 class [web, P03]) taped to the cell, in series (lead 9.5). Check that it holds 3 A at 60 °C and its reset temperature (K11).
- **5 A fuse** inside the wrap (lead 9.5); a second 5 A 1206 chip fuse on the board next to the pack connector is cheap insurance against a short on the board (K08). The battery rail to the fan board is taken after this chip fuse.
- 10 kΩ NTC on the cell (third wire) for the MCU.
- **Connector (lead 9.6):** keyed, latching, **rated 3 A or more per contact, not JST-PH** (a 2 A-per-contact family, K08). The JST-XH class is rated about 3 A [recalled, K08]; with that rating, double the power pins for margin. Part not chosen [unverified].
- **Insulation:** at least 1 mm between the cell and the board (lead 9.5; 1.15 mm in CAD V4).
- **Battery access** (EU 2023/1542): CAD V4 uses a service top cap that unscrews with the halo and button; D2's side drawer does not fit. Still to be confirmed (spec Issue 12).
- The cell's own resistance is now the largest heat source in the head while the fan runs: about 26 mW at Medium and 0.19 W at High with the pack path at 55 mΩ (est., B7).

### B2.4 Battery-rail switch (head), TPS61022 5 V fan rail (fan board at the neck foot) and the enable gating
- **Battery-rail switch, head board** (the lead's load switch, moved to the head end; see B1). A logic-level P-MOSFET from BAT (after the chip fuse) to the flex's VBAT_SW conductor: **R_DS(on) 10 mΩ or less at V_GS = −2.5 V, 20 V or more, 6 A or more continuous**, gate pulled up to BAT (4.7 MΩ, so no sleep current flows through it) and pulled down by a small N-MOSFET from the FAN_EN net. **Soft start:** an RC on the gate so VBAT_SW rises over about 1 ms, and modest input capacitance on the fan board (about 2 × 22 µF), so the inrush does not trip the pack protection's short-circuit detection [recalled: typically tens of amperes for about 100-300 µs; check the chosen protector]. An integrated load switch or eFuse with current limiting (about 3.5-4 A) would also protect the flex against a resistive fault below the 5 A trip; use one if a part with 15 mΩ or less exists [unverified]. Part not chosen [unverified]; `BOM_and_cost.md` allows about $0.25 at 1k for the load switch.
- **TPS61022 synchronous boost, fan board (neck foot, B6),** VBAT_SW in, 5.0 V out. Size it from the **6.5 A minimum valley current limit** [web, P03], not the 8 A switch rating. At 8 W and 3.0 V in (about 2.95 V at the boost after the switch and the short flex, B6), the inductor carries about 3.0 A average plus ripple (K08). EN from FAN_EN through the flex, with its own **100 kΩ pull-down on the fan board**, so a broken FAN_EN conductor also turns it off.
- Inductor 1 µH, saturation 6-9 A or more, 15 mΩ or less, **rated 150 °C (AEC-Q200 grade 0 or 1) or at least 125 °C**. Output 3 × 22 µF 10 V, **X7S or X8R** preferred to X7R in the drum (B6); check the capacitance at 5 V bias and 120 °C. Feedback 732 kΩ / 100 kΩ for 5.0 V on a 0.6 V reference [recalled]. MODE strapped for automatic light-load operation.
- **FAN_EN net** = MCU request AND no USB AND cartridge present, formed in hardware **on the head board**:
  - MCU pin into the net through 10 kΩ; 100 kΩ pull-down, so the net is low with the MCU erased, resetting or unprogrammed. The 10 kΩ keeps the current small when PGOOD or the Hall FET pulls the net down against the MCU.
  - BQ24075 PGOOD (open drain, low while USB is present) wired straight onto the net.
  - An N-MOSFET from the net to GND whose gate is pulled up (4.7 MΩ from VSYS) and held low by the Hall switch while the magnet is present. The Hall switch sits in the deck flange; its output runs through the five-trace tail to the fan board and up the main flex as HALL_OUT. No cartridge, no Hall supply or a broken HALL_OUT conductor: the gate pull-up wins, the FET conducts and the net is low. Use 4.7 MΩ or more (under 1 µA, B5), not 100 kΩ (about 37 µA).
  - The net drives three things: the battery-rail switch (head), and through the flex the boost EN and the driver enable (fan board). Any one of them off stops the fan.

### B2.5 Motor driver, thermostat and current sense (fan board at the neck foot)
- **Driver:** sensorless sinusoidal or FOC three-phase driver for a 5 V motor (spec 5.3.1). Candidates: TI DRV10964 (2.1-5.5 V, sinusoidal, PWM input 15-100 kHz [web, P03]; FG speed output [recalled]; price about $0.5-1.2 [recalled]); MCF8315 class named in the spec ([unverified], not in P03). PWM above 25 kHz so the drive is not heard (spec 6.2).
- **On the fan board at the neck foot, next to the boost** (lead 12.1 item 5; revision 4 position). Its loss (6-12 % of the fan's input power: 0.17-0.33 W at Medium, est. [unverified]) stays out of the head. It goes down through the aluminium plate into the fan chamber (B6). The parts' temperature grades are in B6.
- **Motor leads:** three phase leads straight up from the stator through a hollow stator stem and a potted Ø2.6 hole in the plate's centre into the board's Ø3.0 centre hole. Phase current up to about 1.6 A rms at the 8 W limit: 26 AWG (0.4 mm) PTFE or polyimide-insulated leads. Whether the stem can be hollow is a question for the motor maker; the fallback is in B6.
- **Supply path:** the boost's +5V_FAN goes through the **normally-closed strip bimetal thermostat on the fan board** (opening about 150 °C, clamped to the aluminium plate through a window in the board) to the driver's VCC as +5V_MOTOR, all on the fan board (lead 12.6 item 8, revised). It cuts the motor with the MCU erased or the firmware's fire stop failing (K11 layer 6). Its trip is set from measurement, at least 25 K above the highest plate temperature measured in use, at the power limit, in a hot soak and on gas. Response, margins and placement: B6.
- **Speed loop** in firmware on the FG signal (spec 5.3.4); set-points per unit from the end-of-line test (B8). The Medium set-point is 4.0 L/s (lead 12.4 item 1); it moves toward 3.6 L/s only on measured data from test A5, under the conditions of that ruling.
- **Fan current sense** for the constant-flow estimate (spec 5.3.4: resistance from rpm and electrical power): 20 mΩ shunt in the driver return and a gain-50 amplifier, both on the fan board next to the driver, **powered from +5V_FAN** so it draws nothing in sleep (K08 audit). Its output goes up the flex to the MCU.
- Bulk 10 µF plus 100 nF at the driver. The driver's own locked-rotor protection is K11 layer 7.

### B2.6 MCU (lead 9.6: a 24- to 32-pin part)
- **Signals:** UPDI (or the part's own programming pins), button, Hall, CHG, PGOOD, CE, ILIM select, ISET select (charge fold-back, B2.2; new), SYS_ON, FAN_EN, driver PWM, FG, cell NTC, exhaust NTC, board NTC (optional), fan current, CC sense, NTC power switch, serial TX: about 19 signals before the LEDs. FAN_EN, PWM, FG, the exhaust NTC, the Hall output and the fan current reach the fan board through the flex (B6). The LEDs add 9 channels with per-segment control (B2.8), or 2 pins for an I²C LED driver.
- **Choice.** About 28 signals with direct LED channels fit a 32-pin part only. About 21 fit a 24-pin part if the LEDs go through an I²C driver.
  - **ATtiny3217** (24 pins, $0.97-1.02 at 1k [web, P03]): Arduino-programmable through megaTinyCore, real EEPROM for the counters and the fire latch, runs straight from VSYS, under 1 µA asleep [recalled]. At the bottom of the lead's range, and its 22 I/O are already full (K08): only with an I²C LED driver.
  - **A 32-pin part of the same family** (for example the ATmega4808 class, 28/32 pins, Arduino through MegaCoreX [recalled]; price not checked): drives the LED channels directly.
  - The **CH32V003** that the cost-down named comes in 20 pins or fewer [recalled], outside the lead's 24-32 pins. The cost-down needs a low-cost 24-32-pin part instead (`BOM_and_cost.md` already models that; its section 11 item 10; it was spec Issue 11 in D3).
- Watchdog on; brown-out at 2.6 V [recalled]; factory test mode on the TX pad (B8). The fire latch and the wake lockout live in EEPROM, as in the prototype firmware.

### B2.7 Sensors
- **Exhaust:** glass-bead 10 k NTC rated -40 to 270 °C (ATH10K1R25 class [web, P03]), 2.2 kΩ pull-up switched on only while sampling. **Revision 4 position (CAD hub study §6):** a Ø1.2 bead hanging from the seam passage roof just inside the entry at 295 degrees (r 56.6, z 19.44), in the fully mixed stream leaving the wheel, 6 degrees from the service strut. Its two Ø0.4 leads go up through a Ø0.7 hole in the roof into the cap band's cavity and join the five-trace tail. The firmware's thresholds (85 °C step-up, 150 °C fire level, 5 K/s rate above 120 °C) were set for an exhaust sensor; this position reads the exhaust after the wheel, so they stand. The rate trip's response time should be checked in A3/S3, because the bead now sits after the wheel rather than ahead of it (Issue 40).
- **Cell:** 10 k NTC in the pack (third wire), 10 kΩ pull-up, switched.
- **Board:** the TS thermistor serves the charger; a separate board NTC is optional (pin budget).
- **Cartridge (revision 4, CAD hub study §3-4):** micropower omnipolar Hall switch (X2SON class, 1.4 × 1.1 × 0.4 mm) potted in a pocket in the deck's inner flange at 289 degrees, r 34.25. The element sits 3.53 mm above the top face of one of **three N42SH magnets** (2.0 × 1.0 × 1.5 mm, at 49, 169 and 289 degrees in the chimney rim, because the cartridge locks in three positions). It feeds the FAN_EN net and the MCU (wake on change) through the five-trace tail, the fan board and the main flex. **It sits in the drum and must be rated for 125 °C ambient** (B6): the DRV5032 family that A3 names for the prototype is an 85 °C part in some variants [recalled]; a micropower Hall switch with a 125 °C rating has to be found [unverified] (Issue 35).
- The LIS2DH12 accelerometer is not in the baseline (lead section 3).

### B2.8 LED ring driver (lead 9.6)
- **12 white (3,500-4,000 K), 6 amber and 3 red side-view LEDs** on the board rim, under the opal chamfer ring: **4 white + 2 amber + 1 red per segment** (spec 7.7). Red-orange at 610-620 nm reads well (K14).
- **No dead-front icons** (lead 9.6). The ring's colours carry the battery and filter states.
- **Channels: 9 recommended,** one per colour per segment (white ×3, amber ×3, red ×3). That keeps every pattern of spec 5.3.4: the low-battery red blink on the lit segments only, one amber segment for no cartridge and for the reset window, three amber pulses for filter due, all three red for a fire stop. With 5 channels (white ×3, one amber, one red) the patterns must be simplified: low battery would blink all three reds.
- LED anodes on VSYS; each LED with its own resistor (330 Ω gives about 2.7 mA at 3.7 V, K08); each channel switched on the low side by a small N-MOSFET from an MCU PWM pin. Because the MCU runs from the same VSYS, there is no ghost glow on USB (K08 5.15). Or one I²C constant-current LED driver for all channels (part to choose at layout [unverified]); it also makes K14's 0.3-0.6 s fades easy.
- **Power:** 30 mW or less typical (spec 7.7); two brightness levels; brightness trimmed against VSYS. Blink 2 Hz or slower (K14). **No addressable LEDs in production:** they draw 0.3-1 mA each when dark (K08).
- **Waiting to charge (lead 12.1 item 6):** one white segment breathing slowly (about 8 s per breath, as the prototype). It needs PWM dimming on one white channel, which both the 9- and the 5-channel schemes have. It must look different from run-on (the running segments breathing over 4 s); it can never appear together with it, because the fan never runs on USB.

### B2.9 Button
Floating cap Ø44 over a snap dome (250-350 gf, 0.3 mm travel) at the board centre (spec 3.2). MCU input with pull-up, 100 nF and an ESD diode; wakes the MCU from sleep. The firmware acts on release, ignores a held cap, and resets the filter counter only inside the new-cartridge window (as the prototype firmware does, A12.2).

## B3. Key ICs and price class at 1,000 units

| Function | Part | Price at 1k | Status |
|---|---|---|---|
| Power-path charger | TI BQ24075RGTR | $0.47-0.56 (LCSC $0.558) | [web, P03] |
| (4.1 V alternative) | TI BQ24079RGTR | $1.34-2.00 | [web, P03] |
| 5 V boost (fan board) | TI TPS61022RWUR | about $0.86 (LCSC) | [web, P03]. Operating junction about −40 to 150 °C [recalled]; no automotive grade known [unverified]. Plate 79-108 °C running (B6), junction up to about 117 °C central and 142 °C in the pessimistic case at the 8 W limit |
| Battery-rail switch in the head (the lead 9.6 load switch, placed at the head end, B1) | P-MOSFET, R_DS(on) ≤ 10 mΩ at −2.5 V, ≥ 20 V, ≥ 6 A; or a current-limited load switch / eFuse of ≤ 15 mΩ | about $0.10-0.35 | [recalled]; part not chosen [unverified] |
| Charge fold-back | Second ISET resistor (1.78 kΩ) and a small N-MOSFET | about $0.01-0.02 | [recalled] |
| Fan board (neck foot) | Ø33 disc, 0.8 mm 2-layer, high-Tg FR-4 (Tg ≥ 170 °C), ENIG, silicone conformal coat; boost, inductor, driver, shunt and amplifier; bonded to the plate with a 0.2 mm insulating gap pad | not costed | [unverified]; for `BOM_and_cost.md` in D4 |
| Fan-board plate | Aluminium (6061 or 1050) Ø40 × 1.5, anodised, insert-moulded as the cap-band skin centre (CAD C2; +2.4 g net) | about $0.20-0.40 with insert moulding | [unverified] |
| Neck heat shield | Aluminised polyimide film (both sides) on a PPS ring, Ø46.5, about 0.4 g | about $0.05-0.15 | [unverified] |
| Head underside low-emissivity finish | Bright metallic finish: aluminised film or metallised coating, annulus r 25-37 (accepted, lead 12.6 item 3) | about $0.02-0.05 | [unverified] |
| Five-trace tail and main flex | Polyimide flex: tail about 80 × 1.8 mm (Hall 3, exhaust NTC 2; signals only), through the service strut's 2.0 × 0.4 slot; main flex 12 × 30 mm with 2.5 mm power traces | about $0.15-0.30 together | [unverified] |
| Motor driver (fan board) | TI DRV10964 class | about $0.5-1.2 | Specs [web], price [recalled] (P03 §2). Ambient to about 125 °C [recalled] |
| MCU, 24 pins | Microchip ATtiny3217 (with an I²C LED driver) | $0.97-1.02 | [web, P03] |
| MCU, 32 pins | ATmega4808 class | not checked | [recalled]; price [unverified] |
| LED driver (if used) | I²C constant-current, 9 channels or more | not checked | [unverified] |
| Pack cut-off | Bourns SC72AAA / SC77AAA | about $0.3-0.6 | Part [web], price [recalled] (P03) |
| Pack protection IC | Single-chip protector (XB8089D class, trip current not confirmed) or TI BQ2970x; trip 5 A or more | about $0.10-0.15 / $0.3-0.5 | [recalled] (P03) |
| Pack connector | Keyed, latching, ≥ 3 A per contact, not JST-PH | about $0.15-0.25 a pair | [recalled]; part not chosen |
| 18650 cell, bare | Samsung 30Q class | about $2.5-4.0; finished pack $3.80 to $3.92 (`BOM_and_cost.md`) | [recalled] |
| Hall switch (deck flange pocket) | micropower omnipolar, X2SON class, **125 °C ambient rating**, operate point low enough for about 7 mT at 120 °C (B6) | about $0.06-0.25 (a 125 °C micropower part may cost more) | [recalled, K08 LOW]; part not chosen |
| Cartridge magnets | N42SH 2.0 × 1.0 × 1.5 mm, three per cartridge | about $0.02-0.04 each | [recalled]; part of the cartridge cost |
| Sealed USB-C receptacle | 16-pin | about $0.45-1.10 | [recalled, K08 LOW] |
| Fire thermostat (fan board, on the plate) | Strip-type NC bimetal thermal protector in a metal can, about 15-20 × 5-6 × 2.5-3 mm, opening 150 ± 5 °C, auto-reset with a differential of 30 K or more, contacts ≥ 2 A at 5-12 V DC (lead 12.6 item 8, revised; B6). Fallback: a thermostat on the collector floor after the wheel (second hollow strut) | about $0.5-1.5 | Part class [recalled]; part not chosen [unverified] |
| Exhaust NTC on leads | glass bead | about $0.12-0.40 | [recalled, K08] |
| **Whole PCBA** | Ø66 4-layer in two halves, about 80 placements, with the red LEDs, the load switch and a 24-32-pin MCU | **about $6.65 at 1k, $4.90 at 10k** | `BOM_and_cost.md` line 16 (est., unverified). Predates the head / fan-board split: the fan board with its plate, the heat shield, the flex and the higher-temperature parts move the cost a little; re-cost in D4 |

## B4. The protection chain, hardware first

Every layer below works with the MCU erased (spec R23, 5.3.2). The fan-off tests (S2) must pass with the firmware's hot-lid wake disabled (K11).

| # | Layer | Hardware | Protects against | Verify |
|---|---|---|---|---|
| 1 | Cell | CID and vent inside the 18650 | Internal over-pressure; it is the last resort | Cell and pack reports |
| 2 | Protection circuit | Protector and FETs in the pack, trip ≥ 5 A (lead 9.5) | Over-charge (4.25 V), over-discharge (2.8 V), over-current, short circuit | E1, pack report |
| 3 | Fuse | 5 A in the pack (plus a chip fuse at the connector) | A short downstream if the protection fails | Inspection |
| 4 | Charger | BQ24075 TS window, safety timer, input over-voltage; 0.5 A default charge current (the 1.0 A resistor needs the MCU, B2.2) | Charging too hot or too cold, runaway charge, a faulty high-voltage source | E1, E6 |
| 5 | Cell cut-off | Resettable 72-77 °C TCO on the cell (lead 9.5) | Discharge of an overheated cell (fan-off steam or gas abuse); isolates the cell | S2 |
| 6 | Fire cut | Strip bimetal thermostat (about 150 °C) on the fan board, clamped to the aluminium plate, in series between the boost output and the driver (B6, lead 12.6 item 8) | The fan feeding a fire through the filters when the firmware's fire stop fails | S3, A3, A10 |
| 7 | USB interlock | PGOOD on the FAN_EN net, which opens the battery-rail switch in the head and drops the boost and driver enables on the fan board (lead 9.6) | The fan running with a cable across the hob; fan load during charging | E1 |
| 8 | Cartridge interlock | Hall switch in the deck flange, its output through the five-trace tail, the fan board and the main flex to the FET on the FAN_EN net: battery-rail switch, boost enable and driver enable | Running without the flame trap and filters (unfiltered, flame path open) | E1 |
| 9 | Guard | Fixed perforated guard | Fingers in the wheel (finger test passes with the puck off) | K11 §12.4 |
| - | MCU (comfort, early warning) | Firmware | Fire stop (150 °C; 5 K/s above 120 °C), step-up at 85 °C exhaust, step-up at 52 °C cell (back below 48 °C; lead 12.1, provisional), run-on, guardian, cell cut-off at 65 °C, charge window 5-43 °C with waiting to charge, charge fold-back above 38 °C, derating (outranks both step-ups), filter due | A3, S1-S3 |

**How each interlock reaches the power stage now that it sits in the drum** (lead 12.1 item 5). The FAN_EN net is formed in the head, where the MCU and PGOOD are; the Hall switch is in the drum. Every path fails safe when a flex conductor breaks or the MCU is missing:

| Interlock | Where it starts | How it gets to the power stage | Flex conductor broken | MCU erased, in reset, or missing |
|---|---|---|---|---|
| MCU request | MCU pin (head), 10 kΩ into FAN_EN, 100 kΩ pull-down | FAN_EN in the head opens the battery-rail switch; FAN_EN down the main flex to boost EN and driver enable on the fan board | FAN_EN open: the fan board's 100 kΩ pull-downs hold EN low; the head switch still follows the net | Net low: head switch off, flex unpowered |
| USB present | PGOOD (head), open drain on FAN_EN | Same net | (no flex path) | PGOOD still pulls the net low |
| Cartridge | Hall switch (deck flange pocket, one of three magnets under it) | Five-trace tail (through the service strut and the cap-band groove) to the fan board, then HALL_OUT up the main flex to the FET gate in the head (4.7 MΩ pull-up): no magnet, FET on, net low | HALL_OUT or HALL_VDD open anywhere along the tail or the flex: the gate pull-up wins, net low: fan off | Hardware only: still acts |
| Fire cut | Strip thermostat on the fan-board plate | Opens +5V_FAN to +5V_MOTOR on the fan board itself: no loop leaves the board | (no flex path) | Hardware only: still acts. With the MCU running, the fan stopping looks like a stall: the firmware retries three times and latches a STALL fault in about 40 s, so the fan does not restart when the thermostat resets |
| Firmware fire stop, cell stop | MCU | Drops FAN_EN | As MCU request | - |
| VBAT_SW or GND open | - | Boost has no input: fan stops; the MCU sees a stall (FG) | - | - |
| VBAT_SW shorted to GND | - | With the switch off (asleep, charging, any interlock open): no effect, the flex is unpowered. With the switch on: the pack protection (≥ 5 A, short-circuit detection) and the 5 A fuse act; a current-limited switch (B2.4) would act first | - | - |

**What the split does not break.** The hot-lid wake is unchanged: the MCU still samples the exhaust NTC asleep through its switched divider (the NTC hangs in the seam, its leads come through the five-trace tail, the fan board and the main flex), and a wake simply raises FAN_EN. Ship mode improves: the switch is off, so the flex and the fan board are unpowered. **What it changes:** the hot-lid wake can now start the boost and driver while the cap band and the plate are still hot from a fan-off soak (up to about 100-110 °C), so those parts must be rated to run at 125 °C ambient (B6, Issue 35). The inrush when the switch closes must not trip the pack protection (soft start, B2.4; E1 checks it).

## B5. Sleep current and ship mode

Target 15 µA or less (spec 5.3.1). Budget, with K08's audit corrections applied:

| Consumer | Typical | Note |
|---|---|---|
| Pack protection | 3 µA | [recalled] |
| BQ24075, battery side, no input | about 5 µA | [recalled, LOW] |
| TPS61022 (fan board) | 0 | Unpowered behind the battery-rail switch (it was about 0.5-1 µA in shutdown, and more when hot, when it sat on the always-on rail) |
| Battery-rail switch, off (head) | about 0.1-1 µA | [recalled]; P-MOSFET drain leakage at head temperature; its 4.7 MΩ gate pull-up carries no current while the switch is off |
| MCU asleep, waking every 8 s to sample the exhaust NTC | about 1.2 µA | (est., K08) |
| Hall switch, always on (deck flange, supplied through the flex and the five-trace tail) | about 1.5 µA | [recalled] at 25 °C; a 125 °C-rated micropower part may draw more and more when warm (Issue 35); or switch it from a pin |
| Hall interlock FET gate pull-up, cartridge fitted | about 0.8 µA | (est.) 3.7 V across 4.7 MΩ (B2.4) |
| Leakage (TVS, FETs, capacitors) | about 0.5 µA | [recalled] |
| **Total** | **about 12.5-14 µA** | Under the 15 µA target, with little margin. The head/deck split removes the boost's shutdown current; the Hall switch's grade is the open item |

Design rules that keep it there (K08 audit):
- The fan current-sense amplifier is powered from +5V_FAN, not the always-on rail. An INA180-class part would otherwise add about 200-260 µA [recalled].
- NTC dividers are powered from an MCU pin only while sampling.
- No addressable LEDs; no always-on dividers.
- The SYS_ON FET gate uses 4.7 MΩ to ground plus a 0.47-1 µF hold capacitor (not 100 kΩ, which costs about 40 µA). The capacitor also stops an MCU reset from disconnecting the battery and stopping the fan on a hot pan.
- The SYSOFF pull-up is the charger's internal one or 10 MΩ or more.

**Ship mode.** SYSOFF disconnects the cell from the system. The battery-rail switch is held off by its gate pull-up, so the flex and the fan board carry nothing. Only the pack protection, the charger and the switch's leakage remain (about 4-5 µA, [recalled]). The Hall switch is on VSYS, which SYSOFF also disconnects. The unit wakes the first time USB is plugged in. Ship at 30 % state of charge or less (K08 10.1). The same mechanism puts a flat unit (resting cell below 3.0 V) to sleep so it survives a year in a drawer.

**Shelf life.** At 15 µA the drain is about 131 mAh a year (est.). Self-discharge (about 0.5-1 % a month [recalled]) dominates, so expect roughly 2-3 years from 30 % to empty (K08 audit).

## B6. PCB notes: the head board, the fan board at the neck foot, the fire thermostat, the flex, the five-trace tail and the heat shield

**Head board.** Ø66 mm outline, 4 layers, 1.0 mm FR-4, ENIG, made as **two halves beside the cell**, with the pack passing between them (a 21.6 mm slot for the 19.3 mm pack in CAD V4).
- **L1 (top):** side-view LEDs at the rim, snap dome at the centre (on a bridge or a small daughter board across the cell, to be settled with the head CAD), only very low parts under the cap. The cap sits 0.40 mm above the pack in CAD V4.
- **L2:** solid ground.
- **L3:** BAT, VBAT_SW and VSYS pours. There is no 5 V fan rail in the head any more.
- **L4 (bottom):** tall parts (pack connector, flex termination) on the halves, away from the cell.
- **Cell clearance (lead 9.5):** at least 1 mm of insulation gap between the cell and any board copper or part (1.15 mm in CAD V4), with fish paper or Kapton; no pads and no through-hole tails on the edges facing the cell.
- Battery-positive to ground copper spacing 1 mm or more (spec 5.3.1). The path from the pack connector through the chip fuse and the battery-rail switch to the main flex's pads: 3 mm wide or more, or pours (it carries up to 2.6 A; K08 gives 1.4 mm for 3 A at a 10 K rise on a 1 oz outer layer). The flex pads are on L4 of the −y half, opposite the USB-C at +y.
- **Heat released in the head (lead 12.1 item 5): at most 0.3 W at Medium, filter due included, and 0.6 W at High.** What stays in the head is the cell and its protection path, the battery-rail switch, the flex's head end, the MCU and LEDs, and the charger (which only works with the fan off). Estimate (revision 4, new fan powers, short soldered flex): **0.14 W at Low, 0.18 W at Medium, 0.42 W at High and 0.59 W at the 8 W limit** (B7). The cell's own resistance is the largest part, so the head budget is set mostly by the cell current. **Heat that enters the head from the warm drum top below it is not in these limits but matters more** (B7: about 0.6-0.9 W at Medium).
- The charger (about 1.2 W at 1.0 A, 0.6 W at 0.5 A while charging) on the half away from the cell, with copper toward the cap.
- 5 A chip fuse next to the pack connector, before the battery-rail switch.
- PCB edge 3 mm or more from shell seams, or a grounded guard ring (ESD, K08).
- No electrolytic capacitors.
- Conformal coat, acrylic or silicone, **not fluorinated** (spec 5.3.1). Mask USB-C, the dome, connectors, test pads and LED faces.
- USB-C sits at the back of the neck [CAD V4], not on the board plane. It needs a short flex tail or a small daughter board: settle with the head CAD.
- Test pads on L4 (B8).

**Fan board at the foot of the neck (revision 4; CAD hub study variant C2).** The outer-deck board of revision 3 cannot be reached from the neck (B1).
- **Where:** a Ø33 disc (r 1.5 to 16.5) plus a short tongue to r 22 at 289 degrees for the five-trace tail's pads. It sits on an **aluminium plate Ø40 × 1.5 insert-moulded flush as the centre of the cap-band skin** (z 25.5-27.0), inside the neck foot.
  - Board z 27.20-28.00, on a 0.2 mm insulating gap pad on the plate; parts 3.0 mm high at most (top z 31.0).
  - 1.2 mm or more from the USB-C body; about 7.8 mm free above the parts to the cell pack. The heat shield sits at z 35.05-36.05 (below).
  - Mass: board and parts about 2.4 g, plate +2.36 g net. `docs/_d4_pending/fan_board_for_cad.md` is the drawing brief.
- **Heat path down:**
  - Board → 0.2 mm insulating gap pad → anodised plate.
  - The plate's underside is the skin underside: 1,257 mm² facing the 1.1-1.2 mm running gap over the rotating wheel back plate, which sits at about exhaust temperature.
  - Heat-transfer coefficient across that gap: **31-60 W/m²K, central 41** (est.). Basis: at r 20 mm the rotational Reynolds number is about 0.7-1.6 × 10⁴ and the gap is 6 % of the radius, so the gap is in the laminar merged-boundary-layer regime. Nu based on the gap is 1-2, giving k/gap × (1-2) = 26-52 W/m²K, plus about 5 W/m²K of radiation between the anodised plate and the back plate.
  - The plate conducts 0.039-0.075 W/K to the fan chamber (0.052 central).
- **Fan board losses** (est., `e1_rev3_calcs.py` R4-1):
  - Boost at 93 / 93 / 91 / 89 % [recalled]. Driver 6-12 % of fan power [unverified]. Shunt I²R.

  | | Low | Medium | High | 8 W limit |
  |---|---|---|---|---|
  | Fan power at the driver (1-D model) | 1.60 W | 2.77 W | 6.58 W | 8.00 W |
  | Boost loss | 0.12 W | 0.21 W | 0.65 W | 0.99 W |
  | Driver loss | 0.10-0.19 W | 0.17-0.33 W | 0.39-0.79 W | 0.48-0.96 W |
  | **Fan board total** | **0.22-0.31 W** | **0.38-0.55 W** | **1.08-1.48 W** | **1.52-2.00 W** |
  | Motor loss (stays in the hub, not on the board) | 0.30-0.49 W | 0.52-0.85 W | 1.24-2.03 W | 1.50-2.46 W |

- **Temperatures** (est., R4-6). Fan-chamber air at the exhaust temperature of the 1-D model (80 / 72 / 63 °C); shield fitted. Central, with the pessimistic bracket:

  | | Low | Medium | High | 8 W limit |
  |---|---|---|---|---|
  | Plate (C2) | 83 (86) | 79 (84) | 84 (97) | 92 (108) |
  | Plate if C1 (on top of the skin) | 83 (86) | 80 (85) | 87 (100) | 96 (111) |
  | Boost junction (25 K/W to the plate; 35 hot) | 86 (90) | 84 (91) | 101 (120) | 117 (142) |
  | Driver junction | 87 (93) | 86 (96) | 101 (125) | 112 (141) |
  | Inductor (plate + 12 K) | 95 (98) | 91 (96) | 96 (109) | 104 (120) |
  | Stator (motor) | 86 (90) | 82 (89) | 85 (103) | 90 (112) |

  - **Hot wake:** after a fan-off soak the plate starts at the cap band's soak temperature, up to about 100-110 °C (K09 fan deck 83-108 °C; lead 9.4 rating 120 °C). The fan then starts at Low and the junctions start at about 105-115 °C (127 °C from 120 °C), falling as the exhaust flushes the chamber.
  - The 25 K/W junction-to-plate figure is a design target: exposed pad soldered to an array of about 12 plated vias through the 0.8 mm board, a copper pour, and the 0.2 mm gap pad. It must be checked on the first board with a thermocouple on the plate and the IC case.
- **C2 or C1?** C1 (the plate sitting on top of the 1.5 mm PBT skin) adds 0.0054 m²K/W in the heat path. That costs 1-4 K on the plate (4 K at the 8 W limit) and puts the board 1.5 mm higher, nearer the shield and the cell. **C1 is thermally sufficient; C2 is better** (cooler, +2.4 g instead of +5.1 g, more room above). **Recommendation: C2.**
- **Plate and boss:** a full Ø40 disc with only the Ø2.6 lead hole, and the PBT boss ring moulded onto its underside. The ring covers about 11 % of the plate's underside, which costs about 1 K. An annulus with a Ø17 hole for a through-moulded boss would cost 1-5 K (`fan_board_for_cad.md`).
- **Stator mount:** making the plate the stator mount (stem screwed into the aluminium) ties the motor's 0.5-0.9 W at Medium to the plate. Centrally it changes little, because the stator runs at about plate temperature, but in the pessimistic case it adds up to about 5 K to the plate. **Keep the stem in a PBT boss** (as drawn); if the motor maker needs a metal mount, put a PBT or PPS bush between the stem and the plate.
- **Temperature grades (Issue 35, reassessed):**
  - The board's ambient is the plate: 79-92 °C running (central), up to about 108 °C in the pessimistic case at the 8 W limit, and up to 110-120 °C at a hot wake. So **125 °C-ambient (AEC-Q100 grade 1 or equivalent) parts are still needed**, and they are sufficient.
  - The boost and driver junctions stay under 150 °C (about 140 °C at worst, pessimistic and at the 8 W limit), so parts rated TJ 150 °C are needed. The thermal shutdown would be a soft stop (the firmware sees a stall).
  - Inductor: 125 °C minimum, 150 °C preferred. Capacitors: X7S or X8R preferred.
  - PCB high-Tg (170 °C or more); silicone conformal coat.
  - The Hall switch (not on this board, in the deck flange, at about exhaust temperature and up to 120 °C in a soak) still needs a 125 °C rating.
  - **Compared with the outer-deck board of revision 3 this is no worse:** the plate runs a little above the exhaust instead of in it, but the soak and hot-wake cases are the same.
- Keep the boost's hot loop within a few millimetres; thermal vias under the boost IC, the driver and the inductor into the bottom copper, which is bonded to the plate.
- The plate must not be a conductor: anodise it and use an insulating gap pad.
- Everything on the board is low profile (3.0 mm or less). The pad strip under the main flex (x ±6.5, y −16.5 to −14.5) has no parts.

**Heat shield in the neck bore (revision 4; the "thermal break").** The numbers decide its form. The 11.5 mm column of air in the Ø47 bore does not convect: Rayleigh number about 200 with the hot side below, against 1,708 for onset. So it conducts only about 0.004 W/K, and **radiation is the larger path (about 0.010 W/K)**.
- **Why a film and not a foam disc:** a 4 mm insulating foam disc spanning the bore (k 0.045) would conduct about 0.02 W/K, *more* than the still air it displaces. The right break is a radiation shield.
- **Specification:**
  - one disc of polyimide film, 25-50 µm, aluminised on both sides (ε 0.05 or less), rated 200 °C or more;
  - Ø46.5, bonded to a thin PPS-GF ring (OD 46.5, ID 43, 1.0 mm thick) that snaps into a 0.3 mm deep, 1.1 mm wide groove in the neck bore at **z 35.0-36.1**. That is above the USB-C body (top z 33.6) and the board's parts (z 30.8), and below the head shell floor (z 37.0) and the cell (z 38.8).
- **It must not block:** the main flex (a 13 × 1.5 mm slot at −y) and the USB-C socket's own connection to the head board (a notch at +y, sized by CAD); gaps round both 0.5 mm or less. It does not need to seal.
- **Effect:** it cuts the bore's radiation from about 0.010 to 0.0004 W/K; the air conduction (0.004 W/K) stays.
- **Mass and cost:** about 0.4 g; about $0.05-0.15 [unverified].
- **The second half of the break: a bright head underside** (spec 7.6 already asks for "low-emissivity foil under the head"). A low-emissivity bright metallic finish (ε 0.1 or less: aluminised film or a metallised coating) on the head's underside annulus (r 25-37) cuts the radiation from the 62-70 °C drum top onto the head from about 0.011 to 0.001 W/K. It is worth about 1.3-1.5 K on the cell (B7). **Accepted for styling by lead 12.6 item 3:** it is seen only from below and reads as a thin bright line.
- **Not worth it:** a thinner or lower-conductivity neck wall. The PBT wall conducts about 0.005 W/K, its root sits on the warm skin, and the neck is the lifting handle (U1).

**Main flex (head board to fan board).**
- **Geometry:** 12 mm wide, polyimide, adhesiveless; down the −y side of the neck, opposite the USB-C. A straight drop is about 20 mm (head board L4 z 47.95 to the fan board's top z 28.0); **give it one S-fold to about 30 mm**, which lowers the copper's heat conduction into the head by about a third. 90-degree bends onto solder pads at both ends; bend radius 1-2 mm (10 × the thickness) or more.
- **Soldered at both ends.** The fan board (Ø33) passes through the Ø47 neck bore, so the head board, the flex and the fan board go in as one soldered set, lowered through the neck onto the plate before the head is closed. The puck, neck and head come off as one unit (spec 1.1), so the joint never needs to be undone in service. No connector, so no contact resistance and no ZIF limit.
- **Conductors** (fits in 12 mm: 2 × 2.5 + 8 × 0.2 + gaps):

  | Conductor | Width at 1 oz | Note |
  |---|---|---|
  | VBAT_SW, switched battery rail | 2.5 mm | 6.7 mΩ for 30 mm at 60 °C |
  | GND, fan current return | 2.5 mm | Loop of both 13.4 mΩ: **35 mV and 0.09 W at 2.6 A**, 11 mW at Medium. A short trace soldered at both ends sheds its heat to the ends; the outer-layer rule (1.1 mm for a 10 K rise) applies better than the inner-layer one |
  | FAN_EN, HALL_OUT, HALL_VDD, NTC_EXH, signal ground, PWM, FG, I_FAN | 0.2 mm each | Keep FG and PWM away from NTC_EXH and HALL_OUT |

- **Heat it carries into the head:** about 0.23 mm² of copper over 30 mm conducts about 0.003 W/K. That is about 0.1 W for the 30 K between the fan board and the head. It is included in B7 (0.006 W/K for a straight 19 mm flex with 3 mm traces).
- **Voltage drop, cell to boost input, at 2.6 A:** switch about 8 mΩ, two solder joints about 2 mΩ, flex loop 13.4 mΩ: about 23 mΩ, **61 mV** (est.).

**The five-trace tail, the exhaust-NTC leads and the three magnets (CAD hub study §3-6; lead 12.6 item 8, revised at 18:00).**
- **The tail:** polyimide, signals only. 3 traces for the Hall switch (VDD, OUT, GND) from the flange pocket, joined in the cap band's cavity by the exhaust NTC's 2 leads; about 1.8 mm wide after the cavity, about 80 mm long. Its route, as CAD drew it:
  - out of the flange pocket at 289 degrees;
  - along a potted groove (2.0 × 0.3) in the deck top under the lower felt;
  - up the hollow service strut (2.0 × 0.4 slot);
  - through the roof sheet into the cap band's cavity, where the bead's leads join;
  - along a potted groove (2.0 × 0.5) in the cap-band skin underside to r 21.5;
  - up through a 2.0 × 0.4 slot in the skin to the fan board's tongue.
- **No power crosses the seam:** the fire thermostat is on the fan board (below).
- **Exhaust-NTC leads:** the bead's two Ø0.4 leads join the tail at pads in the cap band's cavity. The bead hangs from the seam roof at 295 degrees.
- **Electrical:** 0.2 mm × 18 µm traces over 80 mm are about 0.4 Ω each. That is nothing for the Hall (µA), and about 0.1 K of error on the NTC at 150 °C (bead about 200 Ω).
- **Materials:** the tail sees exhaust (about 80 °C) and a 120 °C soak. Use adhesiveless polyimide, and a potting compound rated 150 °C or more.
- **Magnets:**
  - Three N42SH blocks, 2.0 × 1.0 × 1.5 mm, at 49, 169 and 289 degrees, so that one is under the Hall in each of the cartridge's three locking positions. The guard between them must stay austenitic (non-magnetic) 304.
  - First-order dipole estimate at the Hall element (4.3 mm from the magnet's centre): about 8 mT at 25 °C and about 7 mT at 120 °C (est.; NdFeB loses about 0.12 %/K [recalled]). Micropower omnipolar switches operate at about 3-6 mT [recalled], so the margin is about 1.2-2 ×, too thin to trust on a dipole estimate.
  - **Measure it on Rev A with a gaussmeter, choose a Hall switch whose maximum operate point at 125 °C is 4 mT or less, or use a taller magnet (2.0 × 1.0 × 2.0 mm) if the chimney rim allows** (Issue 41).
  - The 0.25 mm magnet-pocket walls are a moulding risk (CAD): insert-moulding or a lug on the outer face.

**Motor leads (Issue 42).**
- **Baseline:** three phase leads up through a hollow stator stem (bore about Ø2), out of the stem top (z 24.8), through the potted Ø2.6 hole in the plate's centre into the board's Ø3.0 centre hole, and soldered to pads beside it.
- **Size:** 26 AWG (0.4 mm) with PTFE or polyimide insulation rated 200 °C. Phase current up to about 1.6 A rms at the 8 W limit; 3.8 mm of free run.
- **If the motor maker cannot offer a hollow stem,** in order of preference:
  - (1) The leads leave the stator's top face inside r 6 (the back plate's open centre, beside the stem: an annulus r 4.5-6) and rise through a 1.2 mm slot in the PBT boss into the plate's centre hole (enlarged to an oval). They are 1.5 mm or more from the rotating back plate's inner edge (r 6), held and potted in the slot.
  - (2) A three-pin header moulded into the stator's top, with a matching socket in the plate's centre (adds height in a 0.7 mm gap: probably does not fit).
  - (3) Motor-maker pigtails along the stem in a groove.
  - Every option keeps the leads inside r 6, where nothing rotates over them.

**Fire thermostat on the fan-board plate (lead 12.6 item 8, revised at 18:00; Issue 39).**
- **Part:** a standard strip-type normally-closed bimetal thermal protector in a metal can: about 15-20 × 5-6 × 2.5-3 mm [recalled]. Opening at **150 ± 5 °C**, **auto-reset with a differential of 30 K or more** (resets at about 120 °C or below), contacts rated 2 A or more at 5-12 V DC (the supply carries up to 1.6 A at the 8 W limit). Part not chosen [unverified].
- **Where:** on the fan board, in series between the boost output (+5V_FAN) and the driver's VCC (+5V_MOTOR).
  - Its can sits **directly on the aluminium plate through a window in the board**, with a thin layer of thermal paste (or a 0.1 mm insulating pad if the can is live) and a clip or the soldered leads holding it down. That way it reads the plate, not the board.
  - Place it on the side of the board away from the boost IC and inductor, **8 mm or more from them**, with its pads on separate copper. The plate itself is nearly isothermal: about 1 K/W of spreading resistance, under 2 K of gradient at 2 W. The board's copper near the boost runs 10-20 K above the plate and must not feed the thermostat's leads.
  - Height under 3.0 mm, inside the board's keep-out. The board area allows it: about 850 mm² against about 250 mm² of other parts.
- **Response to a fire** (`e1_rev3_calcs.py` R4-9; est.). The chain is gas → wheel back plate (time constant 10-30 s) → plate across the 1.1-1.2 mm gap → thermostat can (10-25 s). Plate time constant 1.2-2.1 minutes (central 97 s): 7-10 J/K against 0.07-0.10 W/K to the chamber, the neck, the skin and the stator. Time for a 150 °C thermostat to open after the fan-chamber gas steps from its running value, fan running, central (pessimistic):

  | Gas steps to | From Low | From Medium | From High |
  |---|---|---|---|
  | 180 °C | 219 (327) s | 214 (316) s | 177 (249) s |
  | 250 °C | 112 (170) s | 114 (170) s | 104 (148) s |
  | 350 °C | 77 (118) s | 79 (119) s | 74 (106) s |

  - A 140 °C trip would be about 15-30 % faster (250 °C: 99 / 148 s); a 160 °C trip about 15-45 % slower (250 °C: 130 / 194 s).
  - With the gas held at 180 °C the plate settles near 174 °C, so even a low fire trips it, after 3-5.5 minutes.
- **Margins to the 145 °C lower tolerance limit** (plate temperatures from B6 and the hub model; est.):

  | Condition | Plate | Margin |
  |---|---|---|
  | Running, central | 79-92 °C | 53 K or more |
  | High, pessimistic | 97 °C | 48 K |
  | 8 W limit, pessimistic | 108 °C, + under 2 K of gradient | about 35 K |
  | Hot soak, fan off (hot-side rating) | 100-120 °C | 25-45 K |
  | Gas hob (exhaust about 91-103 °C by estimate, plus board heat) | about 100-115 °C | 30-45 K |

  - The hot soak is the closest. A trip there is harmless: the fan is off, and the part resets as the plate cools.
  - K11 asks for the trip to be at least 25 K above the measured maximum, so **150 °C is the recommended starting value**, to be confirmed from A3, A10 and S2 measurements of the plate. A 140 °C trip would leave only 5-15 K over a hot soak.
- **Auto-reset is right here, because the firmware makes it latch.** When the thermostat opens with the MCU running, the fan stops and the tach falls to zero. The firmware treats that as a stall: it switches the rail off, retries three times 5 s apart, and latches a STALL fault after about 40 s. The fan then stays off until a press, even after the thermostat resets, and the plate cannot cool the 30 K reset differential in 40 s. With the MCU erased, FAN_EN is low and the fan is off anyway. A one-shot thermal fuse would also work, but a nuisance opening (a very hot gas hob, a soak near the rating) would end the product. A manual-reset bimetal cannot be reached inside the drum. **No firmware change is needed.**
- **What this position gives up:**
  - **(1) Speed:** it is a slow backup, 1.2-5.5 minutes. The firmware's fire stop on the exhaust NTC is the fast cut (0.3 s at 150 °C, or 5 K/s above 120 °C). R15's "fan stops within 3 s of a flare" is met by the firmware, not by this layer.
  - **(2) Independence of location:** it senses the mixed gas after the wheel, as the exhaust NTC does, so a local flare streak is diluted for both. The two layers are independent in mechanism (hardware against firmware) but not in what they sense. The fallback (collector floor) is also after the wheel; no production position before the wheel fits.
  - **(3) Coupling through the gap:** the coupling depends on the wheel turning. If the fan stops for another reason, the plate follows the gas more slowly, but then the fan is not feeding the fire.
  - These are acceptable for a second layer whose job is the case where the firmware runs but does not see the fire (an exhaust NTC that drifts low or is coated, a firmware fault, or the A3 log-only mode on a prototype). **Not unsound.** I recommend writing a backup requirement into the spec so S3 has a pass number: the hardware cut opens within 3 minutes of a sustained 250 °C exhaust (estimate 1.7-2.8 minutes).
- **Fallback (lead 12.6 item 8):** a thermostat on the collector floor after the wheel, its 1.6 A loop through a second hollow strut (net seam area 13.38 cm²). It senses the gas directly, so it responds faster than the plate (tens of seconds), but its loop crosses the seam.
- **Options no longer pursued:** the inlet guard (blocks the production fan inlet, and its loop does not fit the 2.0 mm strut); the seam roof (no slim 170 °C part confirmed).

## B7. Power budget and runtime from one 3.0 Ah cell

**Basis (revision 4): the 1-D model re-run on the final geometry** (`analysis/model/results/v2_fix.md`; lead 12.4). Clean cartridge, 230 °C pan, the lid breathing the warm make-up air (41 / 36.7 / 32.5 °C), Medium at 4.0 L/s. It replaces the D3 basis of revision 3.
- **Window (spec 6.4):** 85 % of 10.8 Wh usable = 9.18 Wh, of which 15 % (1.62 Wh) is the protected reserve for run-on and guardian: **7.56 Wh user-visible.** (The 1-D model also quotes an 80 % window.)

| Mode | Flow L/s | Fan W (band) | **Cell W** | Cell A | **Continuous on 7.56 Wh** | On an 80 % window | Exhaust |
|---|---|---|---|---|---|---|---|
| LOW | 3.0 | 1.60 (1.38-2.10) | **1.91** | 0.53 | **3.9 h** | 4.5 h | 80 °C |
| MEDIUM (lead 12.4) | 4.0 | 2.77 (2.38-3.65) | **3.21** | 0.89 | **2.3 h** | 2.7 h | 72 °C |
| HIGH | 6.0 | 6.58 (5.65-8.74) | **7.44** | 2.07 | **1.0 h** | 1.1 h | 63 °C |
| MEDIUM, filter due (speed cap: 3.60 L/s) | 3.6 | 3.12 | about 3.6 | about 1.0 | about 2.1 h | - | - |
| HIGH, filter due (would need 8.61 W; held at the 8 W limit) | a little under 6 | 8.00 | about 9.0 | 2.58 at 3.5 V | about 0.8 h | - | - |

**Per cook.** A typical cook (10 min MEDIUM + 2 min HIGH + 5 min run-on at LOW) takes **0.951 Wh**: **8.0 cooks per charge on the spec's window** (9.1 on 80 %), **6.4 with an aged cell** (v2_fix). The hard-cook figure (loaded filter) was not re-run; the D3 figure of revision 3 (about 6.5-6.9 cooks) is indicative only. The reserve runs LOW for about **51 minutes**.

**Worst case.** High with the filter due would need 8.61 W at the fan. The 8 W derating limit caps it at about **2.6 A** from the cell (8 W at 3.5 V, boost 88 %; spec 6.4). That current sizes the protection circuit (≥ 5 A), the fuse (5 A), the pack connector (≥ 3 A per contact), the battery-rail switch in the head and the main flex (B6). It does not pass through the charger (B2.2).

These numbers rest on the K04 fan target curve and the 24 % wire-to-air efficiency of the 1-D model. They are estimates until test E2 runs a scripted cook to cut-off. A cell step-up (lead 12.1) runs one speed faster while the cell is above 52 °C: a long Low session in still air steps up to Medium after about 40 minutes (below), so budget Low sessions at up to the Medium figures.

**Heat released in the head (revision 4 layout and powers).** Limits (lead 12.1): **0.3 W at Medium, filter due included; 0.6 W at High.** From `e1_rev3_calcs.py` R4-2. MCU, LEDs and sensing 0.12 W (a generous allowance), plus I² × (pack path 55 mΩ, battery-rail switch 8 mΩ, solder joints 2 mΩ, half of the main flex's loop 5 mΩ):

| | Low | Medium | High | 8 W limit |
|---|---|---|---|---|
| Cell current | 0.53 A | 0.89 A | 2.07 A | 2.58 A |
| **Heat released in the head** | **0.14 W** | **0.18 W** | **0.42 W** | **0.59 W** |
| of which the cell's own I²R (35 mΩ) | 0.01 W | 0.03 W | 0.15 W | 0.23 W |
| Fan board (at the neck foot, B6) | 0.22-0.31 W | 0.38-0.55 W | 1.08-1.48 W | 1.52-2.00 W |

All limits are met. The 8 W point is now 0.59 W against 0.6 W: just inside, because the short soldered flex has replaced the long flex with connector contacts. Medium with the filter due (about 1.0 A) is about 0.19 W.

**Head (cell) temperature: the heat balance redone (revision 4).**

*Answer to the lead's question.* **No: the head model of revision 3 left out the heat that enters the head from the drum top through the neck and from below.** It took the air round the head from the exterior CFD, in which the drum, neck and head were adiabatic and radiation was off, and added only the head's own heat (pocket + head W ÷ G). But the drum top is not adiabatic:
- the cap-band skin sits over the fan chamber, at about the exhaust temperature;
- through 1.5 mm of PBT, with the fan-chamber side well coupled and the outside in nearly still air, its outer surface runs at about **62-70 °C at Medium, 70-78 °C at Low and 53-60 °C at High** (est.: skin temperature = exhaust − f × (exhaust − air under the head), f = 0.10-0.43, from 1/h inside 0.005-0.038, the skin's 0.0054 and 1/h outside 0.06-0.10 m²K/W).

That warm drum heats the head four ways:
- **(1) through the neck:** the PBT wall about 0.005 W/K; the still air in the Ø47 bore 0.004 W/K (Ra about 200, so conduction only); radiation up the bore 0.010 W/K; with the fan board, the flex copper 0.003-0.006 W/K;
- **(2) radiation from the drum top onto the head underside:** 0.011 W/K (view factor 0.85, ε 0.9);
- **(3) warmer air beside and under the head;**
- **(4) radiation onto the lower head side.**

For (3), the exterior CFD's two warm-cap runs measure it directly:
- with the drum top, cap band and neck held at 60 °C (Medium) or 65 °C (Low), the air under the head rim rose from 47.4 to 58.5 °C (Medium) and from 54.5 to 63.8 °C (Low);
- the air beside the head rose by 6 K, while the air above the head did not change;
- that is 0.82 K under the head and 0.48 K beside it per kelvin of drum top above its adiabatic value.

Against that, the head also loses heat by radiation to the room (about 0.043 W/K at ε 0.9 from its top and upper side), which revision 3 also left out. **At Medium the head takes in about 0.6-0.9 W from below in total.** The neck's share (wall, air, radiation in the bore and the flex) is about 0.32 W in case (a), 0.46 W with the fan board and no break (b), and 0.29 W with the shield (c+). That agrees with the lead's 0.4-0.65 W for the neck path without a break.

*Model* (`e1_rev3_calcs.py` R4-3 to R4-8). Two nodes: the head interior (cell and head board, 60 J/K) and the head shell (50 J/K); K09 gives 110 J/K in total. Plus a quasi-steady node at the neck foot (the skin in case a; the fan board's plate in b and c). Conductances, central (range):

| Path | W/K | Basis |
|---|---|---|
| Head top + side, convection to the pocket air (9,650 mm²) | 0.058 (0.039-0.077) | h 6 (4-8) W/m²K, air at 0.2-0.8 m/s |
| Head top + upper side, radiation to the room at 25 °C | 0.043 | ε 0.9, view factor 0.9 top / 0.6 side |
| Head side, radiation to the drum top | 0.010 | 30 % of the side sees the drum |
| Head underside (2,340 mm²), convection to the air under the rim | 0.007 (0.005-0.009) | h 3 (2-4) W/m²K, nearly still air |
| Head underside, radiation to the drum top | 0.011 (0.001 with low-ε film) | view factor 0.85, ε 0.9 / 0.05 |
| Neck wall (PBT 1.5 mm, 11.5 mm high) | 0.005 (0.004-0.007) | k 0.2-0.3 W/mK |
| Still air in the Ø47 neck bore, 11.5 mm | 0.0042 (0.0038-0.0046) | conduction; Ra about 200 |
| Radiation up the bore | 0.010 (0.0004 with the shield) | ε 0.9, bore walls re-radiating; shield ε 0.05 |
| Main flex copper | 0 (a), 0.006 (b), 0.003 (c) | 0.28 mm², 19 mm straight; or 0.23 mm², 30 mm folded |
| Head interior to shell (cell, board, air gaps) | 0.16 (0.10-0.25) | est. |
| Fan-board plate to the fan chamber | 0.052 (0.039-0.075) | h 41 (31-60) W/m²K over 1,257 mm² (B6) |
| Stator to the rotor cup and exhaust; stator stem through the PBT boss | 0.07 (0.05-0.10); 0.02 (0.01-0.03) | est. |
| Skin top in the bore to the fan chamber (case a) | 0.058 | 1.5 mm PBT and h 41 |

Air round the head, adiabatic, scaled from the exterior CFD to the 1-D exhaust temperatures:
- **Low (80 °C exhaust, not the study's 75 °C):** about 55.0 / 57.2 / 57.5 °C (top / side / under); the shell mean was 53.6 °C at 75 °C, about 56.5 °C at 80 °C;
- **Medium:** 47.1 / 48.3 / 48.4 °C;
- **High:** 40.0 / 40.5 / 40.5 °C.

The warm-cap slopes are then added for the drum-top temperature above. The "central" case uses the central conductances and f = 0.25. The "pessimistic" bracket uses the low head conductances, the poor gap coefficient and the hottest drum top (f = 0.10); the "optimistic" one the opposite.

*Cases.* (a) CAD today: no fan board, no shield, no low-emissivity underside. (b) Fan board on the C2 plate with the revision-3 flex (3 mm traces, 19 mm straight), no shield. (c) As b, with the neck heat shield and the 2.5 mm, 30 mm folded flex. **(c+) As c, with the low-emissivity head underside: recommended.**

**Head interior (cell) temperature, still air, at a fixed speed with no step-up, from 25 °C with the pocket and the drum top at their running values from the start (conservative), °C:**

| Speed | Case | 20 min | 60 min | Steady (optimistic-pessimistic) | Heat entering from below, steady |
|---|---|---|---|---|---|
| LOW | a | 47.8 | 57.1 | **57.9** (56.4-59.9) | 0.85 W |
| LOW | b | 49.6 | 58.9 | **59.5** (57.6-62.2) | 0.95 W |
| LOW | c | 46.5 | 56.1 | **57.0** (55.5-58.8) | 0.80 W |
| LOW | **c+** | 44.9 | 54.4 | **55.5** (54.5-56.8) | 0.65 W |
| MEDIUM | a | 44.2 | 51.9 | **52.5** (50.5-55.3) | 0.74 W |
| MEDIUM | b | 46.2 | 54.1 | **54.6** (51.9-58.4) | 0.86 W |
| MEDIUM | c | 43.2 | 51.2 | **52.0** (49.9-54.7) | 0.71 W |
| MEDIUM | **c+** | 41.9 | 49.8 | **50.7** (49.0-53.1) | 0.58 W |
| HIGH | a | 42.4 | 49.2 | **49.8** (46.7-54.7) | 0.54 W |
| HIGH | b | 45.8 | 53.2 | **53.8** (49.1-60.9) | 0.76 W |
| HIGH | c | 42.4 | 49.7 | **50.4** (46.8-55.7) | 0.58 W |
| HIGH | **c+** | 41.4 | 48.8 | **49.6** (46.2-54.6) | 0.49 W |

The cell itself is the interior plus its own I²R through about 5 K/W: +0.05 K at Low, +0.14 K at Medium, +0.75 K at High (est.). For comparison, revision 3's basis (pocket + head W ÷ G) gave 57.3-58.1 / 48.9-49.9 / 42.6-45.0 °C (Low / Medium / High, with the new powers).

What the table says:
- **The drum top's heat puts the head about 3-4 K warmer at Medium and 4-7 K warmer at High than revision 3 said.** In case (a) the head sits about 5 K above the air above it, not 1-2 K.
- **The fan board without a break (b) adds a further 2 K at Medium and 4 K at High.**
- **The shield (c) takes that back, and the low-emissivity underside (c+) takes off another 1.3-1.5 K.**
- **At High the cell is no cooler than at Medium in case (c+) (49.6 against 50.7 °C), and in the pessimistic bracket it is warmer (54.6 against 53.1 °C):**
  - the cell's own I²R at 2 A and the hotter fan board offset the cooler pocket;
  - **so a Medium-to-High cell step-up does not reliably cool the cell; a Low-to-Medium step-up does, by about 5 K.**

**With the firmware's step-up, capped at Medium (lead 12.6 item 5: 52 °C lifts Low to Medium, 48 °C back; Medium and High unchanged), production cell, case c+, 60 minutes from 25 °C** (R4-8; central, pessimistic in brackets):
- **Low:** reaches 52 °C at about 39 (43) min and steps to Medium; peak 52.2 (52.9) °C; ends at Medium. Without the step-up Low would reach 54.4 (54.6) °C in the hour and about 55.5 °C steady: just over the 55 °C live-cell abort.
- **Medium:** peak 49.8 (51.1) °C; never reaches 52 °C.
- **High:** 48.8 (52.5) °C. In the pessimistic case the flag sets at about 55 minutes but changes nothing.
- **Case (b), no shield or film, for comparison:**
  - Low peaks at 54.5 (57.5) °C;
  - Medium at 54.1 (56.9) °C;
  - before the cap, Medium stepped to High at about 37 (32) minutes and got *warmer*: 53.6 (59.0) °C;
  - **without the break the cell approaches the 55 °C abort at Low and Medium.**

**Thresholds.** Keep 52 / 48 °C. In case (c+) Medium settles 1-3 K under 52 °C, so a Low session steps up once and stays at Medium (the 48 °C release is not reached). A lower threshold (50 / 46 °C) changes the Low peak by less than 0.5 K, because the peak is set by how warm the head settles at Medium, not by when the step happens. **The cap at Medium is now in firmware 0.4** (lead 12.6 item 5; `CELL_STEPUP_MAX_SPEED`). It changes nothing in the central case and avoids a useless (or, without the break, harmful) step to High.

**Uncertainty.** These are first-order estimates; the spread between the brackets is ±2-5 K. Three things would narrow it:
- a conjugate exterior CFD run with the drum shell, neck and head conducting and radiation on;
- the Rev B logs of the drum-top, under-rim air and dummy-cell temperatures (A10);
- the first in-head board measured in still air.

**Charge** (spec 6.4: 1.0 A to 4.10 V, about 3.3 h), with the waiting rule and the 38 / 36 °C fold-back (lead 12.1). First-order estimate from `e1_rev3_calcs.py`: lid off the pan, fan off, still air; the charger's heat (about (5 − 3.8) V × I) and the cell's own I²R stay in the head; empty to full, calibrated to 3.3 h at 1.0 A; G = head-to-air conductance with the fan off (K09: 0.09 W/K; 0.18 W/K as a bracket).

| Start | Room | G (W/K) | Waiting first | **Charge time with fold-back** | Peak cell while charging | Without fold-back (for comparison) |
|---|---|---|---|---|---|---|
| Cool, 25 °C | 25 °C | 0.09 | - | **3.6 h** | 38 °C | 3.3 h, 39.6 °C |
| Cool, 25 °C | 25 °C | 0.18 | - | **3.3 h** | 33 °C | 3.3 h, 33 °C |
| **Warm, 50 °C (straight after cooking)** | 25 °C | 0.09 | about 9 min | **4.0 h** | 41 °C | 3.5 h, 41 °C |
| **Warm, 50 °C** | 25 °C | 0.18 | about 5 min | **3.4 h** | 41 °C | 3.4 h, 41 °C |
| Cool, 25 °C | 30 °C kitchen | 0.09 | - | **5.5 h** | 38 °C | 3.5 h, but the cell reaches 43 °C and stops and starts on the window |
| **Warm, 50 °C** | 30 °C kitchen | 0.09 | about 13 min | **6.1 h** | 41 °C | 3.9 h, cycling at 43 °C |

(est., all.) What it says: at 1.0 A in still air the head would settle near 39.5 °C in a 25 °C room and 44.5 °C in a 30 °C room, so **without the fold-back a warm kitchen would push the cell out of the window during charging** and it would stop and start on the 2 K hysteresis; with the fold-back it settles at 38 °C and keeps charging, at the cost of time. In the low-conductance case the R17 limit of 3.5 h is missed after a warm start or in a warm room (Issue 32). The fold-back's two thresholds and the 0.5 A level are lead decisions; E6 measures the real times.

## B8. Production test points and end-of-line test

**Test pads.** Head board (L4, 1.0-1.5 mm, on a 2.54 mm grid for spring pins): VBUS, VSYS, BAT, VBAT_SW (after the battery-rail switch), GND (×2), VDD, the programming pins, TX, FAN_EN net, ISET select, TS, cell NTC, PGOOD, CHG, SYSOFF, the button, and the flex signals at the head end (PWM, FG, fan current, exhaust NTC, Hall OUT). Fan board (top side, reachable through the neck before the head is closed, or on its own in a fixture): VIN (VBAT_SW at the boost), +5V_FAN (boost output), +5V_MOTOR (after the plate thermostat), boost EN, the tail's Hall and NTC pads, GND. A thermocouple pad (copper, no parts) next to the boost for the first-article thermal check.

**End-of-line test**

| Step | Where | What | Pass |
|---|---|---|---|
| 1 | PCBA, bed of nails | Power BAT from a 3.7 V supply (current-limited); measure VSYS, VDD; program the MCU | Rails in tolerance; program verifies |
| 2 | PCBA | Sleep current after leaving ship mode | ≤ 15 µA |
| 3 | PCBA | 5 V on VBUS: PGOOD low; charge current into a 3.7 V battery simulator; TS replaced by 10 kΩ, then 33 kΩ, then 3.3 kΩ; ISET select on, then off; MCU in reset | About 1.0 A at 10 kΩ with ISET select on, about 0.5 A with it off and with the MCU in reset; no charge at 33 kΩ (cold) and 3.3 kΩ (hot). Recalled trip points about 28 kΩ and 4 kΩ; adjust when the TI values are confirmed |
| 4 | Fan board, soldered to the head board by the main flex (the set as it goes into the neck) | Boost on into a 1.6 A load; then VBAT_SW switched on with the fan board's capacitors discharged, from a pack (or a supply with the pack protector in line) | 5.0 V ± 5 %; the switch-on does not trip the pack protection (soft start, B2.4) |
| 5 | The board set, with the five-trace tail (Hall and NTC) on a fixture | **Interlocks with the MCU held in reset:** FAN_EN low, VBAT_SW and +5V_FAN at 0 V; with the MCU commanding on: VBUS present, no magnet, the five-trace tail opened, FAN_EN opened at the fan-board end each give +5V_FAN off; the plate thermostat's contacts opened by a fixture (or the board on a 160 °C hot plate, first articles only) give +5V_MOTOR off | All off, measured at VBAT_SW and +5V_FAN (lead 9.6) |
| 5a | First articles and pilot run only | Fan board thermal check: the puck at High on the hot run, thermocouples on the plate and the boost case. Thermostat opening and reset temperatures on a sample, on a controlled hot plate | Plate within the B6 estimate + 10 K; boost case 110 °C or less; thermostat opens at 150 ± 5 °C and resets 30 K or more lower |
| 6 | PCBA | NTC channels with fixed resistors (10 kΩ = 25 °C; 1.0 kΩ about 88 °C on the exhaust channel) | Within ± 1 K |
| 7 | PCBA | LEDs (camera or photodiode per channel: white ×3, amber, red, or all 9 channels), button by plunger | All channels light, including the three red; press detected |
| 8 | Puck, after assembly with the fan | Run on the reference orifice fixture at the three set-points (Medium at the A5 value); record rpm and electrical power; store them as the unit's clean curve (spec 5.3.4) | rpm and power inside the window set at the pilot run |
| 9 | Puck | Cartridge magnet fixture in each of the three locking positions, and out | Fan runs in all three positions, never without the cartridge |
| 10 | Puck | Noise and tone check at MEDIUM (spec 6.2, K04) | No tone above the pilot limit |
| 11 | Pack, incoming | Open-circuit voltage, internal resistance, NTC value, TCO continuity; protection trip on a sample (≥ 5 A) | Per pack specification |
| 12 | Final | Set state of charge to 30 % or less, enter ship mode | Wakes on USB |

EOL fixtures (flow, rpm, leak) are budgeted in `BOM_and_cost.md`.

---

## B9. Option recorded, not adopted: a motor with an integrated driver wound for the cell voltage

Lead request (revision 4): the fan maker supplies the motor with its driver built in and the winding made for the cell voltage (about 3.0-4.2 V), so there is no boost converter and no fan board. The battery-rail switch in the head would feed the motor directly through the flex, the thermostat loop and the hollow stem.

| | |
|---|---|
| **For** | No boost: its 7-11 % loss (0.21 W at Medium, 0.99 W at the 8 W limit) disappears, so about 7 % more runtime and 7 % less heat. |
| **For** | No fan board, no plate, no shield underneath it: about 5 g and the C2 insert saved; the neck foot stays empty, so the head is about 2 K cooler than case (b) and close to case (a). |
| **For** | The driver sits inside the hub in the airflow, cooled by the exhaust like the motor, not at the neck foot. |
| **For** | The cost-down already counts about −$0.90 for "motor wound for one cell + sine driver; delete the 5 V boost" (`BOM_and_cost.md`). |
| **Against** | About 1.4 × the current at the same power (5 V → 3.5 V): 2.3 A at High and 2.6-2.9 A at the 8 W limit through the flex and the stem. With no fan board, the fire thermostat needs a new home rated for that current (the plate goes with the fan board); the leads and flex get thicker. |
| **Against** | Flow must hold from 4.2 V down to the 3.1 V cut-off: the winding must reach High's 6,300 rpm under load at about 3.0 V. At 4.2 V the driver throttles back, so the motor runs a less efficient winding. |
| **Against** | The driver's whole loss and its own temperature limits now sit in the hub at exhaust temperature and in the 120 °C soak. A single-source custom part decides the hot-wake behaviour. |
| **Against** | The firmware's speed loop, stall detection and constant-flow estimate depend on the integrated driver's interface (PWM in, FG out, current reading?). A custom part limits second sources and changes. |
| **Against** | The true off (lead 9.6) is then only the battery-rail switch in the head plus the driver's enable; the boost EN as a third independent off is gone. |
| **Questions for the fan maker's quote** | Winding and Kv for 6,300 rpm at 216-283 Pa at 3.0 V; efficiency at the three points and at 3.0 / 3.7 / 4.2 V; the driver part, its ambient and junction ratings, and behaviour at 120 °C soak and hot start; interface (PWM frequency, FG pulses per revolution, current sense, enable, brake); locked-rotor and over-temperature protection; lead exit through a hollow stem; supply ripple and inrush; acoustic tone with sine commutation; unit price against the motor plus our boost and driver; MOQ and second source. |

---

## Issues found in the spec

Issues 1 to 16 were raised against spec draft D1. The lead's rulings of 23 November (section 9) closed most of them; each says so. Issues 17 to 28 came with revision 2 and the audit; 29 to 33 are new in revision 3 (lead 12.1).

1. **Red LEDs in the halo. Closed by lead 9.6:** 12 white + 6 amber + 3 red (B2.8). Still open: 9 or 5 LED channels (B2.8, Issue 10).
2. **Pack connector rating. Closed by lead 9.6:** rated 3 A or more per contact, not JST-PH (B2.3). The part is still to choose.
3. **Stopping the boost may not stop the motor. Closed by lead 9.6:** a load switch in the fan supply, driven by the hardware interlock chain (B2.4). E1 proves it with the MCU erased.
4. **Fire-stop thresholds and gas. Ruled by lead 9.4:** provisional 150 °C level, rate trip armed only above 120 °C, and no gas cooking with the fire stop enabled until A3 has set them. The D3 gas estimate (about 103 °C at Medium, 95.5 °C at High, LOW confidence, spec 6.3) is now below the arming point. K11 and K03 quote 117-153 °C on a high flame, so A3 may still move the level. The A3 run needs the log-only mode (A12.4; Issue 21).
5. **Clearance between the cell and the board. Ruled by lead 9.5:** at least 1 mm of insulation gap. CAD V4 gives 1.15 mm with the board in two halves beside the cell (B6).
6. **Rev B on modules does not fit the head. Closed by lead 9.7:** Rev B runs tethered from the Rev A box until the in-head board arrives (A10).
7. **No protected 30Q for sale. Closed by lead 9.5:** a flat-top 30Q plus a separate 1S protection board (A3, PB1). The board itself is not scouted [unverified].
8. **The R17 charge time is not met on every source.** R17 asks for 3.5 h or less from "any C-to-C or A-to-C source". Legacy A-to-C and default-current sources advertise only 0.5-0.9 A (K08 5.6, thresholds recalled), less than the 1.0 A charge plus the system load. Either rely on the charger's input-voltage regulation (not confirmed for the BQ24075) or accept about 6 h on such sources. Still open.
9. **The R16 runtime depends on the Medium set-point.** On the D3 basis continuous Medium is 3.1 h at 3.65 L/s (meets R16's 3 h) but 2.6 h at 4.0 L/s (misses). A5's choice of Medium decides it; E2 measures it. **Closed by lead 12.5 item 1 (cross-reference updated in the D4 audit):** R16 is now 2.3 h or more of continuous Medium on the spec's 70 % window and 8 or more typical cooks per charge; the D4 1-D model gives 2.34 h and 8.0 cooks at 4.0 L/s (`analysis/model/results/v2_fix.md`).
10. **MCU pin budget. Ruled by lead 9.6:** a 24-32-pin part. With 9 direct LED channels it must be a 32-pin part; a 24-pin ATtiny3217 needs an I²C LED driver (B2.6). The cost-down CH32V003 is outside the range (`BOM_and_cost.md` section 11 item 10; it was spec Issue 11 in D3).
11. **Dead-front icons. Closed by lead 9.6:** deleted; the ring's colours carry the battery and filter states.
12. **The hardware charge window needs a specified NTC.** The firmware window is now 5-43 °C (lead 9.5). The hardware TS window with a standard B3435 NTC is about 0-50 °C; about 5-45.5 °C needs B about 4,250 K (K11 audit estimate). Specify the NTC B value once the TI thresholds are confirmed. Still open.
13. **Hot-lid wake and the run-on cap interact** (spec Issue 19). The run-on cap (10/15 min) acts only between 45 and 50 °C, because the guardian restarts the fan whenever the exhaust is above 50 °C; the firmware extends the run-on instead of alternating. K11 requires the fan-off tests to pass with the wake disabled; the firmware has the switch. Still open for the lead.
14. **Prototype ring size. Closed by lead 9.6:** 24 pixels, 8 per segment (A12.1).
15. **The prototype budget.** About $290-370 for the electronics (A3, est.); `BOM_and_cost.md` section 3 is the authority.
16. **The prototype interlocks may not be a true off. Closed by lead 9.6:** if the Pololu boost passes voltage when disabled, a high-side P-MOSFET switch in its supply (Q5, A4). Stage 1 decides; the part is not chosen.
17. **The step-up rate trigger.** Spec 5.3.4 added "or rising faster than 1.5 K/s" to the 85 °C step-up and let the floor climb "one step per 60 s, High at most". Lead 3 and 9.4 say "step up one speed when the exhaust passes 85 °C". The firmware does one step at 85 °C (held 60 s) and no rate trigger: a 1.5 K/s trigger with no arming temperature would fire at every warm-up on a hot pan. The log's `dTdt` column will show in A3 whether a rate trigger is worth adding. **Spec aligned with the firmware by the audit of 23 November (spec Issue 29); lead to confirm.**
18. **Sensor fault and derating.** Spec 5.3.4 listed the exhaust-sensor fault (High) above the derating limit in its precedence. The firmware lets the battery derating cap the sensor-fault High, because derating protects the cell and keeps the current inside the fuse and the protection. **Spec precedence now matches the firmware (audit, spec Issue 29); lead to confirm.**
19. **A sensor lost while hot counts as fire.** Lead 9.4 says an open or short sensor runs the fan at High. The firmware keeps one exception from version 0.2: a sensor that goes open or short while it last read above 120 °C (above the parts' rating, inside the fire-trip zone) is treated as a fire stop, because the burnt-lead case is the one where High would feed a fire. **Now stated in spec 5.3.4 (audit, spec Issue 29); lead to confirm.**
20. **Prototype fuse rating. Closed by the audit of 23 November:** spec 4.4 now says 5 A, as lead 9.5, `BOM_and_cost.md` (RA-18), the build plan and A7 do. The 7530 near full speed draws up to about 3.4 A, 85 % of a 4 A fuse.
21. **Fire-stop test mode against the build plan. Closed:** `docs/build_and_test_plan.md` ("Rules for the hooks", T16) now carries the 150 / 120 °C values and the one exception for the A3 gas run, with the same conditions as this document (build switch, deliberate command, mode name on every CSV line, normal fire stop after any reset, TH1 as the fire cut, dummy cell, second person, never on the PC dome).
22. **The BOM lines. Closed by the audit of 23 November:** `BOM_and_cost.md` and `bom_prototype.csv` carry the 24-pixel ring (RA-21, RB-22), the fan-supply switch (RA-46), the Rev B printed wheel (RB-19) with its outrunner and ESC (RB-20) and the taller 7530 cap (RB-21); RA-46 now asks for a P-MOSFET rated at least 20 V and 8 A continuous with R_DS(on) 30 mΩ or less at −2.5 V, as Q5 in A3.
23. **Rev B noise.** The hobby ESC's six-step drive whines (P01, K04). A5 noise measured with it is an upper bound; the Medium set-point should be set from the 7530 on Rev A or from a quieter drive.
24. **What the in-head board must drive.** Part B is a 5 V fan rail with an on-board sensorless driver for the production motor. The Rev B fans (hobby ESC, 7530) need 12 V. The first in-head board (BOM RB-04 says "12 V boost for the ESC or the 7530") must choose before it is ordered.
25. **The 7530 cannot show Medium at 4.0 L/s hot.** It reaches about 3.7 L/s hot at full speed on the D4 path (spec 4.4 and 9.3; 1-D model, `v2_fix.md`). With Medium at 4.0 L/s (lead 12.4, firmware default since revision 4) the 7530 runs flat out at Medium, the same as High: Rev A cannot demonstrate Medium hot or a Medium-to-High difference; Rev B's wheel must.
26. **The reset window at power-up.** Spec 5.3.4 opens the new-cartridge window after the puck is refitted on a cartridge. The prototype also opens it at switch-on, because the founder changes cartridges with SW1 off. A held cap at switch-on is still ignored. Production (always asleep, never off) needs only the refit trigger. Confirm in U1.
27. **Charging-complete pattern.** Spec 5.3.4 proposes "dark when the charge is complete"; the firmware shows a full white ring for 10 s, then dark (K14). Minor; U1 decides.
28. **Lead section 10 (binding, after spec D3).** The section-10 nozzle adds about 9 Pa at Medium (dome suction about 20 Pa), and the one-drum puck moves the outlet to a 4 mm seam at z +19 to +23. B7's fan power, cell current and runtime are on the D3 budgets and will move with spec D4; the exhaust NTC stays in the clean air ahead of the fan. Nothing in the protection chain or the thresholds changes. Re-run B7 from the D4 sizing script. **Updated by lead 12 (revision 3):** the seam is now aimed 30 degrees up (lead 12.1 item 1), the lid breathes make-up air at about 37 °C at Medium (item 3), which will raise the exhaust temperatures that B7 and the 85 °C step-up see, and the cell gets its own step-up, the head heat limits (0.3 W at Medium, 0.6 W at High) with the power stage moved to the drum, and the charge fold-back (items 5 and 6; Issues 29 to 36). The B7 head-dissipation table is still on the D3 budgets. **Revision 4 (cross-reference updated in the D4 audit):** B7 now runs on the D4 1-D model (`v2_fix.md`; see the basis line of B7); the seam and nozzle as built are in spec 2.3 and 3.2.

29. **S1 at Low against the estimate. Answered by lead 12.1 (revised), re-estimated in revision 4.** S1 uses a 0.3 W heater beside the dummy cell: 48 °C after 20 minutes at Medium, 55 °C after 60 minutes at any speed with the step-up applied by hand at 52 °C. With the corrected heat balance (B7) and S1 run in the production heat configuration (fan-board stand-in at the neck foot, shield, low-emissivity underside; A10), the estimate gives about 43 °C after 20 minutes at Medium (5 K margin). At Low with the hand step-up the peak is 52.6 °C (54.4 pessimistic), a 2.4 K (0.6 K) margin. On a bare Rev B head the Low peak is 53.9 °C (56.5 pessimistic): marginal. The limits still make sense; keep them. The Low margin is small and set by how warm the head settles at Medium. The levers if it fails: the taped seam sectors (lead), the drum-top insulation (Issue 37), and lower head heat.
30. **Does MEDIUM to HIGH cool the cell? No, not reliably (revision 4); closed by the cap at Medium (Issue 38, lead 12.6 item 5).**
31. **Head heat limits (lead 12.1 revised: 0.3 W at Medium, filter due included; 0.6 W at High). Met (revision 4):** 0.14 / 0.18 / 0.42 W at Low / Medium / High and 0.59 W at the 8 W limit with the short soldered flex (B7). The cell's own I²R is the largest part at High. **But the limits do not cover the bigger head heat source, the warm drum top (Issue 37).**
32. **Charging heat in the head. Answered by lead 12.1 (revised): fold-back to 0.5 A above 38 °C (back below 36 °C).** Production switches a second ISET resistor (B2.2); the prototype halves the average current through CE and adds its own 8 h limit (A8). Estimate (B7): in a 25 °C room the charge takes 3.3-3.6 h from cool and 3.4-4.0 h from a 50 °C start; in a 30 °C kitchen 5.5-6.1 h, where without the fold-back the cell would reach 43 °C and stop and start. So **R17 (3.5 h or less) is missed after a warm start or in a warm kitchen** at the low conductance: lead to accept or to ask for a different fold-back level. Note the first-split concern was overstated: in a 25 °C room the charger alone would have taken the cell to about 41 °C, not over 43 °C.
33. **The prototype's step-up acts on the pod cell.** In Rev A and tethered Rev B the cell sensor RT2 is on the live cell in the pod, so the cell step-up reacts to the pod, not the head. The rule is exercised by the test plugs (A9 stage 8) and the desktop harness; in S1 it is applied by hand. Its thermal effect on a live cell in the head can only be seen with the in-head board.
34. **Battery-rail switch at the head end of the flex. Confirmed by the lead (12.1 item 5 (a), again in the revision-4 rulings).** With it off, the flex, the boost and the driver have no supply at all: the true off of lead 9.6, and ship mode isolates the fan board (B1, B2.4). Closed.
35. **Fan-board parts must run at 125 °C ambient (reassessed in revision 4).** On the plate at the neck foot (C2) the board's ambient is 79-92 °C running (central), up to about 108 °C in the pessimistic case at the 8 W limit, and 100-120 °C at a hot wake after a soak. Junctions stay under about 142 °C at worst with a 25-35 K/W path to the plate (B6). So: 125 °C-ambient parts (AEC-Q100 grade 1 or equivalent) with TJ 150 °C for the boost and driver; an inductor rated 125 °C at least, 150 °C preferred; X7S or X8R capacitors; high-Tg board; silicone coat. Not worse than the outer-deck board of revision 3. The TPS61022 has no automotive grade known [unverified]: confirm it, or choose a 125 °C-rated boost. The micropower Hall switch, now in the deck flange at exhaust temperature, still needs a 125 °C rating; if none exists, power it from an MCU pin and sample it.
36. **The main flex carries 2.6 A (revision 4: short and soldered).** 12 mm wide, 2 × 2.5 mm power traces, about 30 mm with an S-fold, soldered at both ends (the fan board passes through the Ø47 neck bore, so the board set goes in soldered). Loop 13.4 mΩ: 35 mV and 0.09 W at 2.6 A. No ZIF and no connector contacts (B6).
37. **The warm drum top heats the head (revision 4; the largest new finding).** The exterior CFD ran the drum, neck and head adiabatic with no radiation. In fact the cap-band skin runs at about 62-70 °C at Medium (70-78 °C at Low): it sits over the fan chamber, which is at about the exhaust temperature. That warms the head through the neck (about 0.3 W at Medium, 0.46 W with the fan board and no shield), by radiation onto its underside, and by warming the air beside and under it (the CFD's own warm-cap runs: +11 K under the rim, +6 K beside the head). In all the head takes in about 0.6-0.9 W from below at Medium. The head then settles about 3-4 K warmer at Medium and 4-7 K warmer at High than revision 3 estimated (B7). Mitigations in this revision: the neck heat shield and the low-emissivity head underside (case c+, together about 3 K at Medium against case b). A further lever, if Rev B shows it is needed: an insulating layer or air gap on the drum top outside the neck. There is no room for it over the wheel (the 1.0-1.2 mm running gap) without height. **Ask for a conjugate exterior CFD run (shell, neck and head conducting, radiation on) at Low and Medium**, and log the drum-top and under-rim air temperatures on Rev B.
38. **Cell step-up capped at Medium. Decided by lead 12.6 item 5 and implemented in firmware 0.4** (`CELL_STEPUP_MAX_SPEED`, scenario 90 and three mutation checks). With the corrected balance the cell at High is no cooler than at Medium in case (c+) (49.6 against 50.7 °C, steady) and warmer in the pessimistic bracket (54.6 against 53.1 °C). Without the break, a step from Medium to High made the cell 5 K warmer. The exhaust step-up may still reach High. Closed.
39. **Fire thermostat: on the fan-board plate. Decided by lead 12.6 item 8 (revised at 18:00); not unsound, with conditions.** CAD found that a standard body on the production inlet guard blocks part of the fan inlet, and that a 4.6 mm tail does not fit the 2.0 mm strut. So a strip bimetal sits on the fan board, clamped to the aluminium plate, in series with the fan supply where it is made. The tail stays at five signal traces. Estimate (B6, R4-9): plate time constant 1.2-2.1 minutes; a 150 °C thermostat opens 1.2-2 minutes after the gas steps to 350 °C, 1.7-2.8 minutes at 250 °C and 3-5.5 minutes at 180 °C. Margins: 35 K or more at the 8 W limit, 25-45 K in a hot soak. Conditions: 150 ± 5 °C auto-reset with a 30 K differential (the firmware's stall latch makes it latch in about 40 s); the can on the plate through a board window, 8 mm or more from the boost; trip set from measurement; a spec number for the backup (proposed: opens within 3 minutes of a sustained 250 °C exhaust). It is slow, and it senses the same mixed gas as the exhaust NTC. Fallback: the collector floor after the wheel, through a second hollow strut. Prototypes: Rev A on the guard, Rev B on the plate; A10 and S3 time both (A10 in Part A).
40. **The exhaust NTC moves to the seam roof (revision 4; confirmed by lead 12.6 item 8).** The bead hangs in the stream leaving the wheel (CAD 295 degrees), not under the inlet guard ahead of the fan. The 85 / 150 °C thresholds apply unchanged (same gas, after about +0.5 K of fan work). The rate trip's response (5 K/s over 2 s above 120 °C) should be confirmed in A3/S3 with the bead in this position. In production both fire cuts sense the mixed gas after the wheel: the firmware's fast cut on this bead, and the hardware backup through the plate, about 1.2-2 minutes behind (Issue 39). The prototype (A7) keeps the bead under the inlet guard, ahead of the 7530, until Rev B's printed puck has the seam position.
41. **Hall field margin with the small magnets (revision 4).** Three N42SH 2.0 × 1.0 × 1.5 mm blocks, element 3.5 mm from the top face: about 8 mT at 25 °C and 7 mT at 120 °C by a dipole estimate, against operate points of about 3-6 mT [recalled]. Measure on Rev A; choose a switch with a maximum operate point of 4 mT or less at 125 °C, or a 2.0 mm tall magnet if the rim allows (B6).
42. **Motor leads through a hollow stator stem (revision 4).** A question for the fan maker's quote. Fallback: leads from the stator's top face inside r 6 (where nothing rotates over them) through a slot in the PBT boss (B6).
43. **Option recorded, not adopted: a motor with an integrated driver wound for the cell voltage** (no boost, no fan board). See B9.

## Still to confirm

| Item | Why it matters | How |
|---|---|---|
| Adafruit 4755: pad names (TS, CE, PGOOD, CHG, input), default charge current, CC resistors on its USB-C, LOAD voltage on USB | Wiring W6, W18, W20; U3 input must stay at 5 V or less | Adafruit guide; stage 1 measurements |
| Pololu U3V70: EN "on" threshold; output with EN low; EN pull-up on the -F12 | Interface R2 value; whether Q5 is needed (lead 9.6) | Stage 1, 4 and 5 (step 7) measurements |
| Q5 P-MOSFET part: R_DS(on) at −2.5 V, current, package | High-side switch | Distributor search; datasheet |
| PB1 1S protection board: trip current ≥ 5 A, pad names | 30Q protection (lead 9.5) | Seller page or datasheet; stage 6 |
| Keystone 1043 with the flat-top 30Q (and the 35E) | Prototype fit | Stage 6 |
| 7530 -22: USD stock, lead colours, PWM input pull-up, tach pulses per revolution | Wiring and firmware constants | Datasheet; stage 5 |
| Hobby ESC: input voltage range at 12 V, 3.3 V signal level, arming sequence, throttle range, BEC wire, PWM frequency setting | Rev B fan (A6) | ESC manual; bench |
| Outrunner: KV, size against the puck hub, direction | Rev B fan; throttle points | Seller page; bench |
| Nidec 24H: pinout, PWM polarity and frequency (20 kHz or the 1 kHz one listing used), encoder output type, current at 24 V | Bench wiring | Seller photos and sheet; measure |
| 24-pixel ring current at `RING_LEVEL` 26 | D2 and U3 loading | Measure in stage 3 |
| Hall switch part and output polarity; the strip thermostat (150 ± 5 °C, auto-reset, ≥ 2 A DC, under 3 mm high) and its window in the fan board | Interlock and fire cut | Part selection; CAD; first-article hot-plate check |
| XIAO RP2040: pad-to-GPIO map; 5V pad tied straight to USB VBUS | Pin map; D1 | Seeed pinout card and schematic |
| arduino-pico function names used by the sketch | First compile | Compile (A12.6) |
| BQ24075 TS current and thresholds, ISET/ILIM constants, SYSOFF pull-up, battery-FET current, input-voltage regulation | Charger design, issues 8 and 12 | TI datasheet |
| TPS61022 valley limit and shutdown behaviour (from TI) | Load-switch sizing | TI datasheet |
| Load-switch IC; pack connector; I²C LED driver; 32-pin MCU price | Part B choices (lead 9.6) | Distributor search at schematic capture |
| DRV10964 / MCF8315 prices and minimum supply; ambient rating for the fan board at the neck foot (lead 12.1) | Driver choice and placement | Distributor, datasheet |
| Head-to-air thermal conductance with the fan running, and the head's measured dissipation at Low, Medium and High | The head steady states and S1 margins (B7, Issue 29); the 0.3 / 0.6 W limits (Issue 31) | In-head board, dummy then live cell, still air |
| Fan-board parts at 125 °C ambient: TPS61022 junction-to-plate path (25 K/W target), a 125 °C micropower Hall switch with operate point 4 mT or less, X7S/X8R capacitors | Issues 35, 41 | Datasheets; a hot-soak and hot-wake test of the first fan board; gaussmeter at the Hall position |
| Heat-transfer coefficient across the 1.1-1.2 mm gap over the back plate (31-60 W/m²K assumed) | Fan-board plate temperature (B6) | Plate thermocouple on Rev B or the first fan board, at each speed |
| Drum-top (cap-band) skin temperature and the air under the head rim | The head heat balance (B7, Issue 37) | Rev B thermocouples; a conjugate exterior CFD run |
| Hollow stator stem for the motor leads | Issue 42 | Fan maker's quote |
| Plate time constant and the gap coupling in a fire (1.2-2.1 minutes assumed) | The backup's opening time (Issue 39) | Rev B with TPL; S3 at the lab |
| Battery-rail switch part (≤ 10 mΩ at −2.5 V) or a current-limited switch; pack protector's short-circuit threshold and delay against the switch-on inrush | B2.4, Issue 34 | Distributor search; E1 inrush test |
| BQ24075 ISET formula and safety-timer formula (fold-back at 0.5 A needs about 6.5 h) | B2.2 | TI datasheet |
| Adafruit 4755: is the charge current set by a fixed resistor, and are ISET, EN1 and EN2 brought out? | Prototype fold-back (A8) | Adafruit guide |
| Cell step-up threshold (52 / 48 °C, provisional) | Firmware 0.4 constant | Rev A and Rev B head-temperature logs (lead 12.1 item 5) |
| Pack protection with a 5 A or higher trip; pack length with protection (spec allows 67 mm) | Pack RFQ | Pack house |
| USB-C sink voltage thresholds | CC sense | USB Type-C specification |

## Sources

- `docs/V2_lead_decisions.md` (binding): sections 2 (D1, D5, D6, D7), 3 (controls), 5, 6, 7, 8.5 (head height), 9.3 (Medium set-point), 9.4 (temperatures, fire trip, gas rule, sensor fault), 9.5 (cell), 9.6 (electronics), 9.7 (prototype route).
- `docs/V2_design_spec.md` (revision D3): 1.2, 1.3 (R13, R16, R17, R23, R27), 3.2, 4.1, 4.4, 5.1, 5.3.1 to 5.3.4, 6.3, 6.4, 7.6, 7.7, 9.3, Issues 11, 12, 17, 18, 19.
- `docs/design_facts.json` (D3 values) and `docs/BOM_and_cost.md` (cost authority; RA- and RB- lines).
- `research/P03_power_electronics_web.md` (modules, ICs, prices, cell ratings, corrections to K08).
- `research/P01_fans_web.md` (7530 family, V1 identity, Delta BFB1012VH, Nidec 24H, the 2212 outrunner and ESC set).
- `research/K08_battery_electronics.md` and its audit notes (topologies, charger and boost design, high-side switch, NTC tables, sleep budget, prototype wiring, safety rules).
- `research/K11_regulatory.md` sections 12.1 (protection layers) and 13.3 (dummy cell, fan-off tests), `K09` (neck conductance), `K10` (PC dome rules), `K14` section 4.3 (light states).
- `analysis/spec_v2/v3_spec_sizing.py` and `v3_spec_results.json` (fan modes and energy for B7).
- `docs/V2_lead_decisions.md` section 12.1 (revision 3): seam aim, make-up air as the design basis, gas not validated, battery in the grip head as revised the same day (S1 with a 0.3 W heater, cell step-up, head heat at most 0.3 W at Medium and 0.6 W at High, boost and driver in the drum, charge fold-back), waiting to charge, Rev A additions. Background: `analysis/cfd/fix/exterior_results.md` (head, hand and battery).
- `firmware/host_test/e1_rev3_calcs.py` (test-plug resistors, head and fan-board heat, the head heat balance R4-1 to R4-8, first-order cell temperatures, charge times).
- `docs/V2_lead_decisions.md` 12.3 and 12.4 (Medium 4.0 L/s; 1-D model numbers); `analysis/model/results/v2_fix.md`; `docs/_d4_pending/hub_space_from_cad.md` (fan board position, Hall, magnets, tail, NTC, motor leads); `analysis/cfd/fix/cases/fix_a30_warmcap` and `fix_a30_Q3_warmcap` (warm drum top).
- Firmware: `firmware/panhalo_proto/panhalo_proto.ino` (version 0.4).

## Review notes

Independent review, 23 Nov 2026 (of revision 1, which followed spec draft D1). Every number was checked against the lead decisions, spec D1, P01, P03, K08, K10, K11 and K14. The Part B power and runtime tables, the TS-window arithmetic, the NTC table and the divider values were recomputed: they reproduced. The firmware was rebuilt against the desktop stand-in headers and re-run. The 138 original checks passed, plus 17 new ones. It was still uncompiled for the XIAO.

What changed at that review:

1. **Fire latch lost on reset (firmware, safety).** After a fire stop, a watchdog reset, a low-cell brown-out or SW1 cleared the latch. With the exhaust still at 110 °C, the hot-lid wake then restarted the fan. The latch is now kept in flash and restored at boot (`FIRE_LATCH_RESTORED`). Stage 8 step 5 tests it.
2. **Fan PWM at 100 % while off (firmware, safety).** With the fan stopped, Q3 was off, so the 7530's PWM wire floated high (full speed). That matters if the Pololu boost leaks the cell voltage through. It now commands 0 %.
3. **Pololu "true off" not proven (document, safety).** Every hardware interlock and the fire stop act only on U2's EN pin. K08's audit expects Pololu boosts to pass the input through when disabled. Added a rule in stage 1, a fan leak check in stage 5 step 7 (to pass before any cooking), the K08 remedy, and Issue 16 (since closed by lead 9.6).
4. **Dummy cell (document, safety).** "Dead 18650" is removed: K11 13.3 requires an aluminium slug, never a dead Li-ion cell.
5. **Fire-stop instruction contradicted rule 20 (document, safety).** Rule 14 said to take the lid off whenever the fan stops, including after a fire stop. After a fire stop the lid now stays on and the heat goes off.
6. **Bench V1 wiring sneak path (document, safety).** W40/W41 let a 12 V adapter be wired to J3, which back-feeds U2's output through D3. The adapter now wires straight to the V1, off the board.
7. **Hot-plugging (document).** The XIAO was to be pulled out of its socket with power on, and the ring, button and HS1 plugged in live. Replaced with power-off plugging, plus reset-button and bootloader checks for "MCU erased".
8. **Wake cycling after the reserve is spent (firmware).** Once run-on stopped at 3.00 V, a cell that recovered at rest woke, sagged and stopped indefinitely (20 restarts in 20 test cycles). Wakes are now locked out until USB power is seen or the cell reads 3.60 V (`V_WAKE_REARM`).
9. **Stage 8 fire checks did not do what the table said (document).** The three fire paths are now tested separately, and the firmware logs the cause (`FIRE_LEVEL`, `FIRE_RATE`, `FIRE_SENSOR_LOST`). (The plug values have since moved with the D3 thresholds: 180 Ω, 330 Ω, 560 Ω.)
10. **35E stop 60 → 58 °C (firmware).** This follows the P03 §3.1 design rule: 2 K under the 35E's 60 °C discharge rating.
11. **S2 guardian switch (document).** The `g` toggle is lost at any reset. For S2, set `HOT_LID_WAKE_DEFAULT = false` and upload again.
12. **Meter readings in stage 2.** A3 to GND reads about 26 kΩ, not 33 kΩ. The Q3/Q4 gates read about 50 kΩ, not 100 kΩ. 3V3 to GND needs JP1 off. Stage 4's bench lead needs a female XT30, not a male one.
13. **Budget arithmetic.** The core modules came to about $130 only at one of each; at the listed quantities, with the interface parts, the total was about $270-350 (now about $290-370 with the 24-pixel ring, PB1 and Q5).
14. **Smaller fixes.** U2's EN pull-up tagged as assumed from the U3V70F5; the Nidec 1 kHz PWM note from P01 added; the Hall gate pull-up added to the sleep budget; the hard cook given on both bases; the load switch marked as proposed (since ruled by lead 9.6); Issue 5 noted lead 8.5's lower head; the "Do this first" step 12 wording corrected.

What that review left open, the alignment with the later spec (red LEDs, the 23 mm head, the derated worst-case current), is done in the revision below.

## Revision notes

**23 November 2026, revision 2 (spec D3; lead decisions sections 3, 9.3, 9.4, 9.5, 9.6 and 9.7).** Firmware version 0.3 with it.
- **Inputs and references** moved from spec draft D1 to spec D3, `design_facts.json` and `BOM_and_cost.md`; test IDs to D3 9.3 (F0 added).
- **Controls and ring (lead 3, 9.6):** 24-pixel ring with the segment map (7 lit + 1 dark pixel per segment, `RING_ROTATE`), brightness cap about 10 %; red used for low battery and faults, blinking the lit segments so the count always shows the running speed; amber for no cartridge; the new-cartridge reset window (white sweep, one amber segment for 10 s; a 5 s hold resets the counter only inside it); a held cap does nothing; charge window shown in red. A12.2 table rewritten.
- **Medium set-point (lead 9.3):** `MEDIUM_LPS_DEFAULT` 3.65 L/s within 3.60-4.00 (compile-time check); fan profiles carry LOW, MEDIUM 3.6, MEDIUM 4.0 and HIGH points; serial `m`; A1 duties taken from the hot run; 7530 starting duties 77 / 92 / 100 / 100 %; rpm targets from spec D3 5.1.
- **Temperatures (lead 9.4):** step-up at 85 °C with the 120 °C part rating; fire stop 150 °C level and 5 K/s above 120 °C; sensor-lost fire above 120 °C; gas rule; log-only mode for the A3 gas run (`ALLOW_GAS_SURVEY_MODE` plus `gasA3`, per boot); exhaust-sensor fault runs HIGH with a red blink, can be switched off, and can be restarted at HIGH; a clearing press starts MEDIUM. Stage 8 plug set and procedures rewritten (180 Ω, 330 Ω, 560 Ω, 1.8 kΩ, 2.7 kΩ added or changed; 1.5 kΩ and 220 Ω dropped).
- **Cell (lead 9.5):** flat-top 30Q with a separate 1S protection board PB1 (≥ 5 A) for everything near the lid; 35E for cold bench work only; firmware charge window 5-43 °C, discharge cut-off 65 °C (30Q), live-cell abort at 55 °C (`CELL_55_ABORT_TEST`); dummy cell first; at least 1 mm insulation between cell and board. Battery assembly, wiring W3-W4a, stage 6, A7 and A11 updated.
- **Electronics (lead 9.6):** prototype high-side P-MOSFET switch Q5 (with Q6, R19, R20) now part of the design, fitted when stage 1 shows pass-through; XT30 pack connector, never JST-PH; production load switch in the fan supply no longer "proposed"; 12 white + 6 amber + 3 red LEDs with 9 recommended channels; MCU in the 24-32-pin class (ATtiny3217 only with an I²C LED driver; CH32V003 outside the range); dead-front icons deleted.
- **Prototype route (lead 9.7):** Rev B tethered from the Rev A box until the in-head board arrives; Rev B fan = printed wheel on an outrunner with a sensorless ESC (new `FAN_OUTRUNNER_ESC` profile, J9, W47, W48, BEC wire not connected) or the 7530 under the +14 mm cap; Delta bench blower noted as required and off the board.
- **Part B to D3:** Ø66 board in two halves beside the cell, USB-C at the back of the neck, battery access by the service top cap; B7 rebuilt on the D3 script's basis (Low 1.45 W, Medium 2.10 W at 3.65 L/s and 2.50 W at 4.0 L/s, High 5.85 W; 9.7 / 7.4 cooks at 3.65 L/s, 8.9 / 6.7 at 4.0 L/s; continuous Medium 3.1 / 2.6 h, Low 4.3 h, High 1.1 h; reserve 56 min; worst case 2.6 A derated, 3.3 A unconstrained); PCBA price from `BOM_and_cost.md`; EOL steps check after the load switch and the red channels.
- **Firmware desk check (A12.7):** every state against every event and the start-up defaults; five fixes (derating for a sensor-fault fan, no self-restart after USB or cartridge removal, wake lockout in flash, no HIGH start without a cell sensor, bare-only single-letter commands). Desktop harness re-run and extended: 52 scenario runs, 261 checks, all passing, plus mutation checks; the harness is now kept in `firmware/host_test/` (A12.6).
- **Issues:** 1-3, 6, 7, 10, 11, 14 and 16 closed by the rulings; 4, 5 and 9 updated; 17-27 added (step-up rate trigger, sensor fault vs derating, sensor-lost fire, 4 A vs 5 A fuse, build-plan test-mode rule, BOM lines, ESC noise, what the in-head board drives, 7530 reach, reset window at power-up, charging-complete pattern).

**23 November 2026, cross-document consistency and safety audit.** No threshold or firmware change: the firmware 0.3 constants match lead 9.4 and 9.5 and now match spec D3 5.3.4 too.
- **Fire test S3** (A11 rule 18): a deliberate oil fire, lab only, by a trained operator, after week 8; never at home or by the founder alone (as `build_and_test_plan.md` S3 and 4.9, formerly 4.20, and spec 9.3 now say).
- **Fuse:** spec 4.4 now says 5 A; the references to "spec 4.4 says 4 A" in A3 and A7 corrected.
- **Issues:** 17 to 19 now stated in the spec for the lead to confirm (spec Issue 29); 20, 21 and 22 closed (spec fuse, build-plan thresholds and test-mode exception, BOM and CSV rows; RA-46 now asks for an 8 A P-MOSFET like Q5); new Issue 28 for lead section 10.

**23 November 2026, revision 3 (lead decisions 12.1 items 3 to 7, after the exterior airflow study; extended the same day after the lead revised item 5).** Firmware version 0.4 with it. Why: the clean-air outlet is now aimed 30 degrees up, which leaves a pocket of warm air round the grip head (about 47 °C at Medium, 40 °C at High, 54 °C at Low in still air, est.); the lead accepted the battery in the head with three changes.
- **Firmware 0.4:** cell-temperature step-up (above 52 °C for 10 s, one speed up; back below 48 °C for 10 s and after at least 60 s; adds to the exhaust step-up, capped at HIGH; derating outranks it; also in run-on; not with the cell sensor faulty; the 55 °C event and the 58 / 65 °C stops unchanged); waiting to charge with the CE wire (charging held off outside 5-43 °C, one white segment breathing, automatic start inside 7-41 °C, no red); the red single-segment warning kept only for builds without CE; new CSV column `cell_stepup`, new events `CELL_STEPUP_ON`, `CELL_STEPUP_OFF`, `CHG_WAIT_USB_OUT`. Pins unchanged. Still not compiled for the XIAO (no Arduino tools on the machine).
- **Plain-language summary** of what changed at the top of the document; "Do this first" steps 3 and 10.
- **A3, A9:** NTC test plug gains 3.16 kΩ (53.4 °C) and 4.12 kΩ (46.4 °C); exact-threshold values stated (3.32 kΩ = 52.1 °C, 3.83 kΩ = 48.3 °C); stage 8 table and new step 9a; stage 7 step 5 now uses 3.9 kΩ and 33 kΩ (the 2.2 kΩ plug it used is a CELL_HOT stop with the 35E profile, not a charge-window check).
- **A5 (W20), A8:** fit the CE wire if the board has the pad; waiting to charge explained; the no-CE warning kept as the prototype exception.
- **A7, A10:** RT2's rules listed; in Rev A and tethered Rev B the step-up reacts to the pod cell, the head is logged with the dummy-cell thermocouple; make-up air thermocouple and the Rev A seam checks.
- **A11 (first wording, superseded by the extension below):** rule 6 restated S1 (45 °C after 20 minutes at Medium, 52 °C after 60 minutes at any speed, still air) with an estimate showing Low is the hard case; rule 7 explains the step-up as a cooling aid; rule 5 charging; rule 19 gas not validated.
- **A12:** settings, user table, thresholds, CSV and events, harness status (73 runs, 406 checks, 22 of 22 scripted mutations caught), desk-check decisions for 0.4, runtime note.
- **Part B (first pass; superseded by the extension below):** motor driver and current sense on a deck board in the drum (B1, B2.5, B6 flex table: no phase traces in the flex); head dissipation budget 0.5 W at Medium with a new B7 table (0.40 W at Medium 3.65 L/s clean, est.); waiting to charge in B2.2 and B2.8; B4 MCU line.
- **Issues:** 28 updated; 29 (S1 at Low against the estimate), 30 (MEDIUM to HIGH may not cool the cell), 31 (0.5 W budget with the filter due), 32 (charging heat in the head), 33 (prototype step-up acts on the pod cell) added.
- **Extension, same day: lead 12.1 item 5 revised after the electronics review** (the first wording put the S1 limit, the step-up threshold and the predicted temperatures within 2 K of each other, and a Medium-to-High step would not have cooled the cell because the power stage heated the head):
  - **Part B split (deck-board position superseded by revision 4: fan board at the neck foot):** the boost moves to the deck board in the drum with the driver and current sense; the head keeps the pack, charger, MCU, LEDs and button; the flex carries the switched battery rail (2.6 A). New B1 diagram; B2.2 (fold-back by a switched ISET resistor, 0.5 A default; the fan no longer passes through the charger), B2.4 (battery-rail switch in the head with soft start: proposed deviation, Issue 34; boost on the deck with its own EN pull-down; FAN_EN formed in the head), B2.5, B2.6 (ISET select), B2.7 and B3 (125 °C Hall, deck board), B4 (interlock routing table; what the split breaks and does not), B5 (boost's shutdown current gone; 12.5-14 µA), B6 (head board, new deck-board section with temperature grades, flex table for 2.6 A: 3 mm at 1 oz, 0.13 V drop, no ZIF for power, flex not wires), B7 (head and deck-board heat table: Medium 0.16 W, High 0.43 W; steady states Low 54.8-55.6, Medium 47.9-48.8, High 42.4-44.7 °C; charge-time table with warm starts), B8 (test pads, ISET and inrush checks).
  - **S1 restated:** 0.3 W heater (82 Ω at 4.95 V) beside the dummy cell, 48 °C after 20 minutes at Medium, 55 °C after 60 minutes at any speed with the step-up applied by hand; procedure, predictions and the taped-sector experiment in A10; A7, A11 rule 6 and the summary updated.
  - **Charge fold-back** above 38 °C (back below 36 °C), firmware 0.4 with CE: 50 % CE duty, CSV `chg_fold`, events `CHG_FOLD_ON` / `CHG_FOLD_OFF`, firmware 8 h charge limit `CHG_TIMEOUT`; A8, A9 stage 7 (new 5.23 kΩ and 5.9 kΩ plugs), A12 tables and desk-check items 12-14.
  - **Harness:** 76 runs, 428 checks, all passing; 30 of 30 scripted mutations caught. Old scenarios 33 and 83 now also pass through the fold-back (charging resumes at 40 °C in the enabled half); their expectations did not need to change.
  - **Issues** 29-33 updated to the lead's answers; 34 (switch at the head end), 35 (deck-board temperature grades), 36 (2.6 A through the flex) added.

**23 November 2026, revision 4 (CAD's hub-space study; lead 12.3 and 12.4; the lead's request to re-check the head temperatures).** Firmware 0.4 with the Medium default at 4.0 L/s.
- **Why:**
  - CAD could not place the outer-deck board of revision 3: the wheel's back plate runs under the cap-band skin, and the seam goes all the way round.
  - The 1-D model was re-run on the final geometry: fan 1.60 / 2.77 / 6.58 W, exhaust 80 / 72 / 63 °C.
  - Lead 12.4 makes Medium 4.0 L/s.
  - The lead suspected a missing heat path into the head.
- **Head heat balance redone (B7):** revision 3 had left out the warm drum top. The new model adds the neck wall, the air and radiation in the neck bore, radiation onto the head underside, the warmer air beside and under the head (from the exterior CFD's warm-cap runs), and the head's own radiation to the room. Medium is about 3-4 K warmer and High 4-7 K warmer than revision 3. There is a three-case table, plus the recommended case (c+).
- **Fan board at the neck foot (B1, B6):** a Ø33 board on an aluminium plate Ø40 × 1.5 insert-moulded as the skin centre (C2, recommended over C1).
  - Heat goes down across the 1.1-1.2 mm gap over the back plate (h 31-60 W/m²K).
  - Losses 0.28 / 0.49 / 1.34 W (central) at Low / Medium / High, 1.84 W at the 8 W limit.
  - Plate 79-92 °C running (108 °C pessimistic at 8 W).
  - Junctions under about 142 °C.
  - Keep the stator stem in a PBT boss.
- **Thermal break (B6):** a radiation shield of aluminised polyimide across the neck bore at z 35-36 (not a foam disc, which would conduct more than the still air), plus a low-emissivity head underside.
- **Wiring (B1, B2, B6):**
  - The main flex is 12 mm wide with 2 × 2.5 mm power traces, about 30 mm with an S-fold, soldered at both ends (35 mV at 2.6 A).
  - Hall tail: 80 mm, 5 traces with the NTC leads.
  - Three magnets, with the field margin flagged.
  - Motor leads through a hollow stator stem, with a fallback.
  - The 170 °C thermostat needs a 1.6 A loop to the guard (options T1-T3).
  - The exhaust NTC moves to the seam roof.
- **Power numbers (B7)** moved to the 1-D model's final-geometry basis: Medium 4.0 L/s, 2.3 h continuous, 8.0 typical cooks on the spec window. Head heat 0.14 / 0.18 / 0.42 / 0.59 W.
- **S1 (A3, A7, A10, A11):** run in the production heat configuration, with a fan-board stand-in heater RF (22 Ω, 0.3 / 0.5 / 1.35 W), the neck shield and the low-emissivity underside. Expected about 43 °C after 20 minutes at Medium; Low with the step-up peaks at about 52.6 °C (54.4 pessimistic) against 55 °C. The limits and the 52 / 48 °C thresholds stay; a lower threshold would not help.
- **Firmware:**
  - `MEDIUM_LPS_DEFAULT` is 4.00 L/s (lead 12.4); on the 7530 profile Medium and High are then both 100 %. No other logic change.
  - Proposed but not implemented: cap the cell step-up at Medium (Issue 38).
  - Harness: 76 runs, 429 checks, all passing (scenario 60's default check changed to 4.0 L/s, plus one interpolation check); 30 of 30 mutations caught.
- **Part A:** "Do this first" step 7, A6, A9 stage 5, A12.1, A12.3, A12.4 sample log and A12.8 moved to Medium at 4.0 L/s; the summary at the top was rewritten.
- **New B9:** the integrated-driver motor option, recorded, not adopted.
- **Issues:** 25, 29, 30, 31, 34-36 updated; 37 (warm drum top), 38 (cap the cell step-up at Medium), 39 (thermostat loop), 40 (NTC in the seam), 41 (Hall field margin), 42 (motor leads), 43 (integrated-driver option) added.

**23 November 2026, revision 4 amended (lead 12.5 and 12.6, after revision 4 was accepted).** Firmware 0.4, amended (nothing has been flashed or released).
- **Cell step-up capped at Medium (12.6 item 5):**
  - Above 52 °C a fan at LOW (or in run-on) runs MEDIUM; MEDIUM and HIGH are unchanged. Release at 48 °C and the timing are unchanged.
  - The exhaust step-up may still reach HIGH; the voltage caps outrank both; the 65 °C stop is unchanged.
  - New constant `CELL_STEPUP_MAX_SPEED`.
  - Updated: A12.2, A12.3, A12.4 (sample log), A12.7 items 2, 4, 7 and 8, A9 stage 8 step 9a, A11 rules 6 and 7, B7, Issues 30 and 38 (closed).
  - Harness: 77 runs, 441 checks, all passing. 31 of 31 scripted mutations caught: new "cap removed" and "cap constant HIGH"; the "step-up on a sensor-fault fan" mutant was dropped as equivalent.
- **S1 with the cap (A10 step 5, A11 rule 6):** Low 52.6 (54.4) °C, Medium 51.4 (53.1) °C, High 47 (50.5) °C against 55 °C; 43 °C after 20 minutes at Medium against 48 °C.
  - The hand step-up in S1 now applies only in the Low run.
  - **The taped-seam experiment S5 runs on Rev A in any case** (12.6 item 6; 12.5 item 5: under 3 K is marginal), with what to record (A10 step 6).
- **Fire thermostat on the seam roof (12.6 item 8, route T3; superseded by the next entry, which puts it back on the inlet guard):**
  - Assumed part (B6): a slim bimetal protector, about 10-12 × 3 × 2.5 mm, 170 °C, at least 2 A; not confirmed. Fallbacks: a one-shot thermal fuse, or the second hollow strut.
  - The loop is in the upper tail (7 traces, 3.0 mm groove).
  - Trip behaviour after the wheel: the same temperature; slower on a partial flare (mixed gas); response no slower. 170 °C to be re-checked in A3/A10.
  - Updated: B1, B2.5, B3, B4, B6, A7 (Rev A and Rev B keep TH1 on the guard), Issue 39.
- **Two Rev B thermocouples in every thermal test (12.6 item 12):** TD on the drum top beside the neck, TU in the air under the head rim (A7); TB beside the head optional.
- **Confirmed by the lead:** the battery-rail switch at the head end (Issue 34, closed) and the bright head underside (B6, B3).
- **Wording:**
  - The exhaust NTC's Rev A spot is "under the inlet guard", not "clean plenum"; the production spot is the seam roof (A7, Issue 40).
  - A11 rule 18 and the audit note point to the build plan's S3 (section 4.5) and 4.9 (the lab table; formerly 4.20).
  - New A9 stage 4 step 5a: spec test E1 at each speed's lowest allowed voltage (12.5 item 7).
  - A11 rule 4 and A8: the one E2 warm-start charge as a controlled exception (12.5 item 8).

**23 November 2026, revision 4 amended again (lead 12.6 item 8 revised: the thermostat stays on the inlet guard).** No firmware change.
- **The fire thermostat (superseded by the next entry: on the fan-board plate):** the standard KSD-class part on the inlet guard in production, as in Rev A and Rev B (route T1). T3, a slim part on the seam roof, is only an option if such a part is confirmed. This supersedes the seam-roof thermostat in the previous amendment entry.
- **One seven-trace tail through the service strut (superseded by the next entry: five-trace tail, signals only):** about 4.6 mm wide, 2 oz copper; thermostat loop 2 × 0.9 mm, Hall 3 × 0.2, NTC 2 × 0.2; on edge in a 4.6 × 0.4 mm slot along the flow; grooves about 5 mm.
- **Loop:** about 90 mm each way; 61 mΩ in the traces (about 75 mΩ with contacts); 0.12 V and 0.19 W at the 8 W limit, 23 mW at Medium; about 8 K of self-heating at 1.6 A.
- **What the guard position means:** unmixed gas just after the pack and the carbon. The two fire cuts again sense different places; the trip is set from the prototypes' own guard measurements.
- **Updated:** B1, B2.5, B3, B4, B6, A7, W27; Issue 39 closed as T1; Issue 40.
- The exhaust NTC stays on the seam roof.

**23 November 2026, revision 4 amended a third time (lead 12.6 item 8 revised at 18:00, after CAD installed the fan board).** No firmware change.
- **What CAD found:** a standard thermostat body on the production inlet guard blocks part of the fan inlet, and a 4.6 mm tail does not fit the 2.0 mm service strut.
- **New baseline:** a strip-type bimetal thermostat on the fan board, clamped to the aluminium plate through a board window, in series with the fan supply where it is made. **The tail stays at five signal traces; no power crosses the seam.** This supersedes the seven-trace tail and the guard thermostat of the previous entry.
- **Recommendation:** 150 ± 5 °C, auto-reset with a 30 K differential (the firmware's stall latch makes it latch in about 40 s); 8 mm or more from the boost; trip confirmed from measurement.
- **Estimates (calc script R4-9):**
  - Plate time constant 1.2-2.1 minutes.
  - Opening 1.2-2 minutes after a step to 350 °C, 1.7-2.8 minutes at 250 °C, 3-5.5 minutes at 180 °C.
  - Margins: 35 K or more at the 8 W limit (pessimistic), 25-45 K in a hot soak, 30-45 K on gas.
- **Fallback:** the collector floor after the wheel, through a second hollow strut.
- **Prototypes:** Rev A keeps the guard; Rev B uses the plate position. A10, S2 and S3 record both (A10 in Part A); new TG and TPL thermocouples (A7).
- **Updated:** B1, B2.5, B3, B4 (both tables), B6, B8, B9, A7, W27, Issues 39 and 40, still to confirm.
- **Proposed:** a spec requirement for the backup's opening time.

**23 November 2026, D4 cross-document audit (terminology and cross-references only; no engineering value of revision 4 changed).**
- "Fan board" for the remaining "deck board" and "five-trace tail" for the remaining "Hall tail" in the running text (B2.4, B2.5, B2.7, B4, B5, B8); history entries keep the old names.
- Tags "[CAD v3]" on the head board, the cell clearance (1.15 mm), the pack slot (21.6 mm), the cap gap (0.40 mm), the service top cap and the USB-C position changed to "[CAD V4]": the values are unchanged in `cad/out_v4/checks.txt`.
- Test IDs at the top now list the spec D4 set (F0-F3, A1-A14, S1-S7, E1, E2, U1, G1); the status line says the spec is at D4.
- B2.5: the Medium set-point cited to lead 12.4 item 1 (4.0 L/s; toward 3.6 L/s only on measured data) instead of lead 9.3. Issue 9: closure by lead 12.5 item 1 (R16 restated). Issue 22: RB-19 is the printed wheel, RB-20 the outrunner and ESC. Issue 25: the 7530's hot reach quoted as spec 4.4 now gives it (about 3.7 L/s).
- Issue 28: a pointer added to B7's revision-4 basis (the D4 1-D model).
- B2.6 and Issue 10: the MCU cost-down is now cited to `BOM_and_cost.md` section 11 item 10 (spec D4's Issue 11 is the cartridge cost).
- Reported to the lead, not changed here (values, outside an audit's remit for this document): the magnets are still given as 2.0 × 1.0 × 1.5 mm and the bright ring under the head as r 25-37 mm (lead 12.7 item 5 settles 2 × 1 × 2 mm and r 25 to 35 mm, as CAD); the A6 fan table and the Nidec / outrunner rpm targets in A12.3 are the D3 hot points (firmware 0.4 carries them; the D4 model gives 3,976 / 4,741 / 6,277 rpm); the strip thermostat is described as about 15-20 × 5-6 × 2.5-3 mm (B3, B6) where lead 12.7 item 5 specifies 15 to 20 × 5 to 7.3 × 2.5 to 3.8 mm; the status line does not yet say that the independent review of the airflow simulation had not reported.
