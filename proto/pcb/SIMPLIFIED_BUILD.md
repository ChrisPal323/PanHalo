# Simplified build of the two boards (brief 10.12)

28 November 2026. This page wins over the boards' READMEs and `REVIEW.md` where they differ.

**Only two boards are ordered:** the head board M-E01 and the fan board M-E02. The Hall board M-E03 and the probe board M-E04 are **not ordered**.

**No copper changed.** The boards were not laid out again.
- Parts that only served a removed function are simply not placed by JLCPCB. Their pads stay bare.
- The Gerber archives you upload are the released ones, byte for byte (section 7).

## 1. What the two boards do

| Board | Job |
|---|---|
| **Head board** (round, 74.6 mm) | Charges the pack from USB-C. Makes 3.3 V. Runs the controller (ESP32-C3). Reads the button. Drives the 18-LED light ring (speed and battery state). Watches the cell temperature with two thermistors over the pack: TH1 stops charging in hardware, and RT2 lets the firmware stop the fan. Switches the battery through to the fan board, but never while USB is plugged in |
| **Fan board** (round, 50 mm, on the motor's hat) | Steps the battery up to 9.0 V and passes it through an electronic fuse. Measures the fan's power (INA219), which the battery-current limit needs. Drives the three-lead motor with the MCF8316A |

## 2. Parts lists

The release script reads the field `JLC_Assemble = no` from `make_schematic.py` of each board. Parts with that field are left out of the JLC parts list and placement file.

### (a) Placed: what the product needs

**Head board (121 parts):**
- Power path: Q1, Q2, R1, R2, R5, R6, C4, Q8, F2, C1, C8, R7.
- Charger: U2, R12, R15, R16, R17, R18, R19, R20, R21, Q10, C6, C7, C9, and the charger's thermistor **TH1**.
- USB-C: J4, R8, R9, U5 (ESD), D20 (surge diode), Q5, R10, R11.
- 3.3 V converter: U3, L1, R22, R23, C10, C11, C12, C13.
- Controller: U1, R25, R26, C15, C14, C22, C23, C24.
- LED driver and ring: U4, R46, D1 to D18, R101 to R118.
- Button: SW1, R27, R28, C16.
- Cell thermistor **RT2** with R30 (value changed, see c) and C18.
- Battery sense: R3, R4, C3.
- Switched 3.3 V for the fan board: Q4, R40, R41, C21, Q7, R37, Q6, R43.
- Fan enable: R33, R34.
- Cable side: R38 (speed), R39 and R35 (speed pulses), C20, R31, R32, R44, R45, Q12, Q13 (I2C pull-ups and isolator).
- Terminals: J2 (pack), J3 (fan supply). Socket: J5 (six-way).

**Fan board (59 parts):**
- Step-up converter: U2, L1, C1 to C12, R1 to R6.
- Electronic fuse: U3, R7, R8, R9, R10, C13.
- Current sensing: U4 INA219, shunt R12, C14. The battery-current limit [PWR-5] is calculated from it.
- Motor driver, every part R10 section 3 asks for: U1, C15, C16, C17, C19 to C24, R13, R16 to R22, Q1, Q2.
- Switched 3.3 V input: C25.
- Interlock parts, kept so a missing link plug still stops the motor: R11, R14, R15, Q3.
- Terminals: J1 (motor), J2 (supply), J3 (wire link). Sockets: J4 (six-way) and J5 (link plug).

### (b) Not placed, one line of reason each

| Board | Parts | Why they can go |
|---|---|---|
| Head | BZ1, Q9, R49, D21, U7, R47, C28, R48, C27 | The buzzer and its oscillator, driver, clamp, enable pull-down and decoupling |
| Head | U6, R50, C25, C26 | The accelerometer, its address strap and its decoupling |
| Head | RT1, R29, C17 | The board thermistor. The cell is watched by TH1 and RT2 |
| Head | J1, F1 | The second pack input (PH plug) and its fuse. There is one pack (Jauch), and its wires go into J2. This also removes the "two packs at once" risk |
| Fan | U5, C26, J6, R23 to R26, C27 to C30 | The temperature converter for the probes, the exhaust-probe socket, the probe pull-ups and filters |
| Fan | U6, C31, RT1, R27, C32, R28, R29, C33, R30, R31, C34 | The second converter (board temperature, Hall level, voltage readings) with its thermistor, dividers and filters |

Already bare before this change and still bare: all test pads, the mounting holes, the fan board's fall-back pads P1 to P6, JP1, and the head board's R24.

### (c) Changed value

| Board | Part | Was | Now | Why |
|---|---|---|---|---|
| Head | R30 (RT2 pull-up) | 10 k 0.1 % thin film, C328421 (extended) | 10 k 1 % 0603, C25804 (basic, already used on the board) | One fewer extended part. The cell-temperature error stays under 0.5 C at 60 C (estimate) |

The value was changed in `make_schematic.py`. The same field values (Value, LCSC, MPN, maker, tier) were copied to R30 on the board. Those fields sit only on the fabrication layer, which is not part of the Gerbers.

### (d) Round r4: all eighteen LEDs white (brief 10.35 item 2)

| Board | Parts | Was | Now | Why |
|---|---|---|---|---|
| Head | D2, D8, D14 | amber, Everlight 19-217/Y5C, C72038 | white, KENTO KT-0603W, **C2290** (the part of the other twelve) | An even lit band: six white LEDs per segment at an even 7.6 mm pitch |
| Head | D5, D11, D17 | red, KENTO KT-0603R, C2286 | white, **C2290** | The same |
| Head | R102, R105, R108, R111, R114, R117 (their ballasts) | 68 ohm, C27592 | 33 ohm, **C23140** (the white positions' value) | The same current as a white position |

Unlike R30, this change is **not** made in `make_schematic.py` and the release script is not re-run: the released files stay untouched. It is a separate parts list, `head_board/fab/P1_M-E01_head-board_bom_jlc_r4.csv`, beside the released one. Same footprints, same placement file, no new part number. Line-by-line record and checks: `head_board/R4_PARTS_LIST_CHANGE.md`. The released list stays as **the alternative with amber and red**. The switch SW1 is not changed (2.5 N grade: part number UNCONFIRMED).

## 3. Tie-offs: inputs that a removed part used to drive

| Input | What drove it before | What drives it now | Level | What that level does |
|---|---|---|---|---|
| **Fan board HALL** (Q3 gate, R15 to DRVOFF) | The Hall switch on the drum, through J5 pin 3 | **The link plug in J5**: a 5-way PicoBlade housing with one wire looping from cavity 2 (GND) to cavity 3 (HALL) | 0 V | Q3 is off, so the e-fuse EN is set by R8/R9 (6.6 V turn-on point, estimate) and the 9 V reaches VM. **DRVOFF** = 3.3 V x 1 k / (10 k + 1 k) = **0.30 V**, which is low: the driver runs. These are the same levels the design had with a cartridge locked (review: 0.30 V) |
| HALL with the plug **missing** | - | R11 (10 k) and R14 + R15 to 3.3 V | 3.3 V | Fail-safe: Q3 pulls the e-fuse EN low (no 9 V), and DRVOFF is high (driver off). The firmware sees "fan board not found / no speed" |
| **Thermostat loop** (fan J3, TSTAT_OUT to VM) | The thermostat in series with the motor supply | **A wire link** in J3, pole 1 to pole 2 | VM = 9 V | The motor driver gets its supply. Nothing on the board bridges these two nets, so a link is the only way |
| Fan board I2C, ADS1115 addresses and ALERT pins | U5, U6 | Nothing: the chips are absent | - | The bus keeps its pull-ups (head side R44/R45, driver side R21/R22). No address pin is left that matters |
| Head GPIO20 (ACC_INT) | U6 INT1 | Nothing | Floats | The firmware sets GPIO20 as an input with its internal pull-up, or as an output low. Nothing on the board reads it |
| Head GPIO0 (NTC_BOARD) | RT1/R29 divider | Nothing | Floats | The firmware leaves GPIO0 unused (output low). Not a boot strap pin |
| Head AW9523B P1_4 (BUZ_EN) | Was an output to U7 | Nothing | - | The firmware keeps it as an output, low |
| Head U6 CS and SA0, U7 inputs | - | Chips absent | - | Nothing left floating that matters |

**Why there is no part-value fix for HALL:** no footprint on the fan board joins HALL or DRVOFF to GND. Their only footprints are R11, R14 and R15, which go to 3.3 V, and Q3. A part value alone cannot make "run", and the brief allows no soldering.

**Why not rely on the driver's internal pull-down:** the pull-down on DRVOFF is not confirmed (R10 pin table: "never leave floating"). The plug sets the level for certain and keeps the fail-safe.

## 4. What plugs or pushes in where

Board coordinates are in mm, in each board's own frame (origin at the bottom-left corner of the outline, as in the placement file).

**How every push-in terminal works (WAGO 2060):**
1. Press the terminal's button with a 2 mm screwdriver.
2. Push the stripped wire in.
3. Release the button.
4. Tug the wire gently: it must not move.

| What | Where | How | Colour |
|---|---|---|---|
| **Battery** (Jauch pack, 2 wires) | Head J2 (underside, back), marked `J2 PACK` | Red into the pole marked **+** (pole 1, y 25.85), black into **−** (pole 2, y 21.85). Strip 8 mm. A lead thinner than 24 AWG: strip 16 mm, fold the strands back double, twist (brief 10.11.3). **Connect only with USB-C unplugged, after checking the pack with the meter (red = +)** | red +, black − |
| **Two supply wires** (22 AWG silicone, 140 mm each) | From head J3 (underside, marked `J3 FAN`, + at y 21.85, − at y 25.85) to fan J2 (top, `SUPPLY IN`, + pole 1 at x 47.90, − pole 2 at x 51.90) | Strip 8 mm at all four ends. **Red joins + to +, black joins − to −.** Meter check before the first power-up: head J3 + beeps to fan J2 + | red +, black − |
| **Motor** (3 leads) | Fan J1 (top, `MOTOR U V W`): pole 1 U at x 64.35, pole 2 V at x 60.35, pole 3 W at x 56.35 | Any order. If the wheel turns the wrong way (it must turn counter-clockwise seen from above), swap any two leads, or set the driver's direction bit in the firmware | as the motor comes |
| **Wire link** (thermostat loop) | Fan J3 (top, marked `THERMOSTAT`), pole 1 at x 37.25 to pole 2 at x 41.25, 4.0 mm apart | Cut 30 mm off the **red 22 AWG supply wire** (it carries the motor current, up to about 2 A, estimate). Strip 8 mm at each end, twist each end's strands, bend the piece into a U and push one end into each pole. The insulated middle (about 14 mm) arches over the terminal | red |
| **Link plug** (cartridge "in") | Fan J5 (top, `DRUM CABLE`, 5-way), mouth at the front edge; pin 1 at x 62.80, pin 2 at 64.05, pin 3 at 65.30, pin 5 at 67.80 (y 54.70) | Push the plug in until it clicks. Pins 2 and 3 of the plug are joined by one wire | any |
| **Six-wire cable** | Head J5 (underside, vertical, marked `1`) to fan J4 (top, `HEAD CABLE`) | Section 5 | - |
| **Button cap** | Over SW1 on the head board's top face | Mechanical only | - |
| **USB-C** | Head J4 (back edge) | Charging and flashing | - |

**Making the link plug, about 3 minutes, needle only.** Two ways:
- **From a donor cable**: Molex 0151340501, a ready-made PicoBlade cable with 5 circuits and plugs at both ends.
  1. On plug A, lift the locking tab of each terminal with a sewing needle through the small window on the housing's face, and pull the wires out of cavities 1 to 5 one by one.
  2. Plug A is now an empty 5-way housing. Free one whole wire by pulling it out of plug B the same way: it now has a crimped terminal at each end.
  3. Before pushing a terminal back in, bend its tab back out slightly with the needle so it locks again.
  4. Push one end into cavity 2 of the empty housing and the other end into cavity 3, tab towards the window, until each clicks.
  5. Pull each one gently: it must hold.
  6. Beep cavity 2 to cavity 3 with the meter.
- **From parts**: an empty Molex 51021-0500 housing and one pre-crimped Molex 79758 PicoBlade lead (both ends crimped). Push one end into cavity 2 and the other into cavity 3.

**This plug is one bought line the short purchase list does not yet have.** Add it (open item 1).

## 5. The six-wire cable, E1-J5 to E2-J4

| Pin | Head J5 net | Fan J4 net | Job |
|---|---|---|---|
| 1 | +3V3_SW | +3V3_SW | switched 3.3 V for the fan board's logic |
| 2 | GND | GND | signal ground |
| 3 | SDA_C | SDA | I2C data |
| 4 | SCL_C | SCL | I2C clock |
| 5 | SPEED | SPEED | speed command (PWM) |
| 6 | FG | FG_NFAULT | speed pulses with the fault flag |

Pad positions:
- Head J5: pin 1 at (60.44, 81.42), pin 6 at (60.44, 75.17).
- Fan J4: pin 1 at (50.67, 61.20), pin 6 at (56.92, 61.20).
- Pitch 1.25 mm.

The cable is Molex 0151340601 (PicoBlade 6 circuits, 100 mm, plugs at both ends). The boards need **pin 1 joined to pin 1**.

**Check before anything else.** Beep the cable with the meter: plug A cavity 1 to plug B cavity 1, and so on for all six. If cavity 1 beeps to cavity 6, the cable is the reversed kind. DigiKey's listing calls this cable "Reversed", so expect it. Then fix it as follows.

**Two-minute fix: re-pin plug B only.** Plug A and the boards stay as they are.

```
Plug B, seen from the wire side, latch on top:

  as bought   cavity:  1   2   3   4   5   6
              wire  :  6   5   4   3   2   1    (wire n = the wire in plug A's cavity n)

  after fix   cavity:  1   2   3   4   5   6
              wire  :  1   2   3   4   5   6
```

1. Lift the tab through the window with the needle and pull out the wires in cavities 1 and 6. Bend each tab back out slightly. Put the wire that was in 1 into 6, and the wire that was in 6 into 1, tab towards the window, until each clicks.
2. Do the same for cavities 2 and 5.
3. Do the same for cavities 3 and 4.
4. Pull-test each wire gently, then beep all six again: 1 to 1, and so on to 6 to 6.

Swapping one pair at a time means there are never more than two wires loose.

## 6. Order checklist, two boards

**0. Before you pay**
- Beep the six-wire cable (section 5).
- Open every LCSC number of the two parts lists you upload (head board: `fab/P1_M-E01_head-board_bom_jlc_r4.csv`; fan board: `fab/P1_M-E02_fan-board_bom_jlc.csv`) on jlcpcb.com/parts. The part shown must match the MPN in `fab/*_bom_full.csv`, and it must be in stock. **None of the numbers is confirmed from here.**
- Head board: **white solder mask** (black print) chosen on the order form.
- Head board LEDs: the forward-voltage headroom check of `head_board/R4_PARTS_LIST_CHANGE.md` section 7 item 4 (UNCONFIRMED).
- Do the datasheet checks that still apply:
  - **F3 / D3.** The capacitor C24 at the driver's AVDD (Murata GRM155R70J105KA12D) must still give at least 0.7 µF at 3.3 V. If it does not, change C24's LCSC number in `fan_board/make_schematic.py` to a 1 µF 0402 X7R part rated 10 V or more, and re-run the release. Only the parts list changes.
  - **F4 / D4.** The e-fuse TPS259621 with pin 8 (OVCSEL) left open must not clamp below 9.5 V. **If it does, stop the order.**
  - F5 / D5 (the Hall switch) **no longer applies.**
  - D1, D1b and D1c (the driver's pins, its settings, and the exact variant MCF8316A1VRGFR).
  - D2 (the driver's logic pins when it is unpowered).
  - D6 (the step-up converter) and D7 (the charger's tables).
  - D8 (the transistor pinouts). **If this fails, stop.**
  - D12 (the ESP32-C3-MINI-1-H4X, the 105 C version) and D13 (the LED driver's ports at power-up).
  - D9, D10 and D11 no longer apply (accelerometer, buzzer, probe socket).

**1. Head board M-E01**
- Upload `head_board/fab/P1_M-E01_head-board_gerbers.zip`.
- 4 layers, 1.0 mm, FR-4 TG155, ENIG, **white solder mask, black silkscreen** (round r4, brief 10.31 item 7; was black), vias tented, default stack-up, 1 oz outer copper, Remove mark, Confirm production file: Yes, PCB quantity 5. If JLC's review cannot hold the white mask strips between fine-pitch pads, accept its default openings.
- PCB Assembly: Standard, **both sides**, quantity 2, tooling holes added by JLC, Confirm parts placement: Yes.
- BOM: **`head_board/fab/P1_M-E01_head-board_bom_jlc_r4.csv`** (121 parts, 38 lines; all 18 LEDs white; a copy is in `order/JLCPCB/head_board/`). CPL: `head_board/fab/P1_M-E01_head-board_cpl_jlc.csv`.
- The released `head_board/fab/P1_M-E01_head-board_bom_jlc.csv` (121 parts, 41 lines) is **the alternative with amber and red**. Upload one list, never both.

**2. Fan board M-E02**
- Upload `fan_board/fab/P1_M-E02_fan-board_gerbers.zip`.
- 4 layers, **1.0 mm**, FR-4 **TG170** (or the highest offered), ENIG, vias tented, PCB quantity 5.
- PCB Assembly: Standard, both sides, quantity 2, Confirm parts placement: Yes.
- BOM: `fan_board/fab/P1_M-E02_fan-board_bom_jlc.csv` (59 parts, 32 lines). CPL: `fan_board/fab/P1_M-E02_fan-board_cpl_jlc.csv`.

**3. Placement preview.** Use `REVIEW.md` section 6, but skip the parts that are no longer placed: head U6, U7, BZ1, D21, Q9, J1; fan U5, U6. Look above all at:
- fan board **U1 MCF8316A**: the pin-1 dot at the **lower-right**;
- head **U1**: the module outline and the antenna end as on the drawing;
- every LED's cathode;
- every gate pin of Q1 to Q13;
- the mouths of J4 and J5 on both boards.

The preview must show **no part** on the pads of the parts left out. If a part is turned, set its `JLC_Rotation` field and re-run the release. Never edit the CSV.

**4. Keep** the uploaded files, `*/reports/fab_report.md` and this page with the order confirmation.

## 7. Proof: copper unchanged, and the parts counts

**Copper.** The release script re-ran on both boards (`jlc_fab.py --layers 4 --allow-bottom`):
- head board: 44 PASS, 4 WARN, 0 FAIL;
- fan board: 43 PASS, 4 WARN, 0 FAIL.

The new fourth WARN on each board is "parts left out of JLC assembly", the list in section 2b.

The re-exported Gerber and drill files equal the released ones line for line, except the date stamp lines. The released archives were therefore kept, byte for byte:

| Archive | SHA-256 before = after |
|---|---|
| head `P1_M-E01_head-board_gerbers.zip` | 1d2fc4404a447e411e13f20c738eac41bf6ac69d2aa3ba2dfaf06abb3a23594e |
| fan `P1_M-E02_fan-board_gerbers.zip` | f21b54bad9e8567f9d3824d3fb95891879266bc02cbe82eea3fa1110da71c503 |

- `fan_board/*.kicad_pcb` is byte-identical to before.
- `head_board/*.kicad_pcb` differs only in six hidden fields of R30 (Value, LCSC, MPN, maker, tier, status).
- Both schematics differ from before only in the added fields (`JLC_Assemble`, `Build_Note`) and R30's fields. They were regenerated by `make_schematic.py`, with the symbol links to the board kept.

**Parts counts** (unique parts = lines in the JLC parts list; extended parts carry JLC's set-up fee, about USD 3 each, recalled):

| Board | Placed parts | Unique parts | Extended parts |
|---|---|---|---|
| Head, before → after | 139 → **121** | 49 → **40** | 21 → **16** |
| Head, r4 parts list (section 2d) | **121** | 40 → **37** (lines 41 → 38) | **16** (the three removed were basic) |
| Fan, before → after | 81 → **59** | 38 → **32** | 19 → **16** |
| Both | 220 → **180** | 87 → **72** | 40 → **32** |

## 8. What the firmware uses in this build

**ESP32-C3 (head board U1)**

| GPIO | Net | Use |
|---|---|---|
| 0 | NTC_BOARD | **Unused** (RT1 not placed). Set as output low |
| 1 | NTC_CELL | Cell thermistor RT2 (10 k B3950 to GND, 10 k 1 % to 3.3 V), analogue |
| 2 | SCL | I2C clock (boot strap pin: 4.7 k pull-up) |
| 3 | BATSENSE | VBAT x 100 k / 200 k, analogue |
| 4 | BTN_IN | Button, active low |
| 5 | PGOOD_N | USB present (low) |
| 6 | CHG_CE | High = charging off |
| 7 | FG_IN | Speed pulses joined with the driver's fault flag |
| 8 | SDA | I2C data (boot strap pin: 4.7 k pull-up) |
| 9 | BOOT_N | Boot strap, test pad TP16 |
| 10 | FAN_EN_MCU | Fan supply on (high). Vetoed while USB is present or +3V3_SW is off |
| 18, 19 | USB D−, D+ | Flashing and console |
| 20 | ACC_INT | **Unused** (accelerometer not placed). Input with pull-up |
| 21 | SPEED_PWM | Speed to cable pin 5, PWM about 5 kHz |

**I2C addresses:**
- **0x01**: MCF8316A driver, behind its isolator;
- **0x40**: INA219, fan power;
- **0x58**: AW9523B, LED driver.

0x19, 0x48 and 0x49 are gone.

**AW9523B ports:**
- Round r4 (all LEDs white, section 2d): each segment is three ports. Front: P0_0 (D13, D15, D16, D18), P0_3 (D14), P1_0 (D17). Right: P0_1 (D1, D3, D4, D6), P0_7 (D2), P1_6 (D5). Left: P0_2 (D7, D9, D10, D12), P0_5 (D8), P1_2 (D11). Currents and light patterns: `head_board/R4_PARTS_LIST_CHANGE.md` section 6.
- With the released parts list (the alternative): white P0_0, P0_1, P0_2; amber P0_3, P0_5, P0_7; red P1_0, P1_2, P1_6.
- P0_6: CHG_N input.
- P1_3: V3SW_EN_N (low = +3V3_SW on).
- P1_5: ILIM_HI.
- P1_4: unused, output low.
- Spare: P0_4, P1_1, P1_7.

**Rules that still hold** (`REVIEW.md` section 10):
- **R1:** console on USB only. GPIO21 is set as the speed output at 0 % before FAN_EN goes high.
- **R2:** nine SCL clocks at start.
- **R3:** the driver is talked to only at standstill, settings read back after every power-up, its memory never burned.
- **R4:** the AW9523B ports are set before +3V3_SW is switched on.
- **R5:** if the fan board is not found, FAN_EN goes off within 1 s.

New in this build:
- With the link plug missing, the fan board gets no 9 V. The firmware shows this as "fan board not responding". Check the plug.
- The cell-temperature limits use RT2 only.

## 9. Open items

1. **Purchase list: add the link plug.** Molex 0151340501 (PicoBlade 15134, 5 circuits, plugs at both ends), quantity 1. Alternate: Molex 51021-0500 housing plus one Molex 79758 pre-crimped lead. Its stock is not confirmed from here.
2. The wire link and the battery need no extra parts: the link is an offcut of the red 22 AWG supply wire.
3. The LCSC numbers, including C25804 (now used for R30 as well), are all unconfirmed until opened on jlcpcb.com/parts.
4. `REVIEW.md` sections 5 to 11 and the boards' READMEs still describe the four-board build. Where they differ, this page wins.
