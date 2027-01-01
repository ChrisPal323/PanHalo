# Board 20 (R5): design note

*Designer's notes. Files named here that are not in your folder are in the repository; they are not needed to order or build the board.*

Status 31 December 2026, revision 3: schematic, layout and order files exist and pass their checks (`STATUS.md`). The board is **not built and not tested**. Sizes in mm. "Est." = my estimate. File names: `P1_R5_board20.*`.

It joins the two r4 boards into one: round, dia 88, 1.0 thick, 4 layers, **all 151 parts on top**, fitted by JLCPCB. Off the board: motor and cells only. As ruled: no fire part, no heat bead, no comparator or latch, no test mode, no beeper. Every warning is a light pattern.

## 1. Blocks

| Block | Main parts | What it does |
|---|---|---|
| A Cells | BT1 (three solder holes), U1 HY2120-CB, Q2/Q3 AO3400A, Q7/Q8 AO3400A in the middle wire, F1 3 A fuse, Q1 AO3401A | protects each cell; guards the board against a reversed pack |
| B USB | J1 socket (sunk 0.8), D1 SMF6.0A, U2 USBLC6-2SC6 | 5 V in, firmware loading |
| C Charger | U3 BQ25887 | makes 8.4 V (or 8.2 V) from 5 V, balances the cells, measures both cells and the currents |
| D 3.3 V | D2 BAT54C, U4 TPS62162 | always on, from cells or USB |
| E Controller | U5 ESP32-C3-MINI-1-H4X, SW1, RT2 | button, light, motor, charging, temperature |
| F Motor driver | U6 MCF8316A1 | runs the motor straight from the cells; **no step-up converter** |
| G Light | 36 LEDs, Q4/Q5/Q6 | three groups of 12, dimmed separately |

Kept from r4: controller, motor driver with its circuit, button, USB guard, 5.1 k CC resistors. New: charger (r4's was for one cell), protector, 3.3 V supply, USB socket, direct LED drive.

## 2. Cells: what to buy and how to connect

**Three plated holes, no plug.** A low 3-pin pack plug would tie the buyer to one maker's cable. The wires come up from below, just behind the cells, and are soldered on top. Hole 1.7, for wire up to about 20 AWG; two 22 AWG wires fit in the middle hole. `-` and `+` stand 5.1 apart with 2.5 between the pads and a printed line; `MID` stands on the other side of the socket, so a solder bridge between neighbours is unlikely.

| Hole | Printed | Two single cells | Ready 2S pack with a middle wire |
|---|---|---|---|
| 1, right of the socket, x 5.9 y 36.4 | `-` | minus of cell 1 | pack minus (black) |
| 2, **left** of the socket, x -6.8 y 36.4 | `MID` | plus of cell 1 **and** minus of cell 2 | middle wire |
| 3, right of `-`, x 11.0 y 36.2 | `+` | plus of cell 2 | pack plus (red) |

Buy two equal lithium-polymer cells of about 1,000 mAh, same batch, rated for 2 A discharge if you can get them. Both must fit the pocket (56.8 x 70.6 in the printed lid, at most 5.8 high). Chosen for the printed lid: Jauch LP523450JU with its own protection board, rated for only 1 A, so the firmware must hold the pack current at 0.95 A (`README.md`, section 4).

**Order of work**
1. Load the firmware over USB with no cells connected (section 6).
2. Measure each cell with a meter: 3.5 to 4.1 V, less than 0.05 V apart. Tape the bare ends.
3. With the USB cable out, solder in this order: `-`, then `MID` (both wires), then `+`. Tape over each loose end until its turn.
4. **Measure `+` against `-`: 7.0 to 8.2 V. `MID` against `-`: half of that.** If not, stop and unsolder.
5. Plug in USB once. The protector can stay asleep after the cells are first connected; the charger should wake it (section 3). If it does not: bridge the pads `WAKE` and `GND` for a moment with tweezers, USB cable out.

**What happens on a mistake (by reasoning, not tested)**

| Mistake | Result |
|---|---|
| Whole pack reversed | Q1 stays off, so the board behind it sees nothing. U1 sees about 20 mA backwards through R2 and may die |
| One cell reversed | The pack reads about 0 V, nothing starts. R3, R9 and R10 limit the current to about 10 to 40 mA. U1 or U3 may be damaged |
| `+` soldered before `MID` | No high current path; the IC pins sit behind 330 ohm |
| Short in the wiring to the cells | **Not covered by F1.** Tape the ends; cells with their own small protection board cover it |

## 3. Protection, three layers

| | Software (from U3 and RT2) | Charger U3 | Protector U1 + Q2/Q3, no software |
|---|---|---|---|
| Too full | 4.10 or 4.20 V per cell | ends the charge itself | 4.28 V per cell |
| Too empty | fan off at 3.2 V per cell | - | 2.90 V per cell |
| Too much current | driver's own limits | about 1.1 A from USB (R11) | 200 mV over Q2+Q3: about 5 A typical, 2.2 A worst case hot (est.) |
| Too hot | step-up 55, stop 58 | no charging above about 61 or below about 2 (calc, RT1) | - |
| Last resort | | | F1, 3 A |

RT1 (charger) and RT2 (controller) are two separate sensors on the same copper pad over the cells. The software also refuses to charge above 45.

**Middle wire (Q7, Q8).** Q2 and Q3 only cut the minus wire. Without Q7/Q8 the lower or upper cell could still be charged or emptied through the middle wire and U3 (about 40 mA), past an open protector. Q7 follows the protector's charge output, Q8 its discharge output, so the wire is cut together with the minus. U3 reads the middle through both switches.

**Waking the protector.** After a deep discharge, or when the cells are first connected, U1 can sleep with both switches open. U3 may then show a wrong lower cell. Rule for the firmware: USB present and (lower cell below 0.5 V, or pack below 5 V, or readings that do not fit together): set the lowest charge current, `CHG_CD` low for 1 s, high, read again; three tries, then the fault pattern. The first try charges against bad readings on purpose; the lowest current and one second limit it. Whether U3 agrees to start in that state is UNCONFIRMED. Fallback: `WAKE` to `GND`, which is what U1's datasheet asks for (CS to VSS).

## 4. Charger

- Voltage per cell is a register: 3.40 to 4.60 V in 5 mV steps. **After power-up the chip stands at 4.20 V and 1.5 A**, so it must not start by itself: R14 holds `CHG_CD` high (off). The controller writes 4.10 V (or 4.20 V) and 0.5 A first and then pulls `CHG_CD` low.
- The chip's watchdog returns to those defaults if the controller stops talking. Firmware must serve it, or switch it off and check the registers every minute.
- Input: 500 mA at first (PSEL high). 0.5 A into the cells needs about 0.85 A from USB; firmware may raise the input limit to 0.9 A only if the source allows it. About 2.5 hours for 1,000 mAh at 0.5 A (est.), longer from a 500 mA port.
- Balancing through R10: about 42 mA. TI's 300 ohm in the middle wire is 330 here (R9), a value already on the board.

## 5. Power and heat

Pack current from `R5_DESIGN.md`: 0.28 / 0.45 / 0.97 A at 7.4 V, 1.12 A at High on a nearly empty pack; peak taken as 1.2 A.

| Loss on the board at High (est.) | W |
|---|---|
| Fuse, Q1, Q2, Q3 (about 0.12 ohm in all) | 0.11 |
| Motor driver, own supply (11 mA) | 0.08 |
| Motor driver, bridge (depends on the motor current, not measured) | 0.2 to 0.4 |
| Controller and 3.3 V supply, radio off | 0.08 |
| Light at 40 % | 0.22 |
| **Sum** | **0.7 to 0.9** (budget 1.15) |

- **Light limit.** At full duty the whole ring takes 0.56 W at 7.4 V and 0.78 W at 8.4 V (2.2 k, calc). That is too much heat: firmware caps the duty at 40 % (about 0.85 mA mean per LED). Whether this is bright enough through the silicone is untried.
- Off: about 55 uA (est.): U4 17, U3 12, U1 5, U6 3, controller 5, RT2 divider 8 seen from the cells, rest 5. That is about two years for 1,000 mAh on paper; the cells' own discharge comes on top. **Only true if U6 really sleeps** (section 6, rule 8): awake it takes 8 to 15 mA and empties the cells in 3 to 5 days.
- The motor driver's own small converter uses a 22 uH coil instead of r4's 22 ohm resistor: 11 mA instead of 27 mA, about 0.12 W less heat.

## 6. Controller: pins, first loading, rules

| GPIO | Module pad | Net | Use |
|---|---|---|---|
| 0 | 12 | LED_G1 | light group 1, PWM |
| 1 | 13 | NTC_CELL | cell temperature, ADC; 100 k to 3.3 V, 100 k NTC B 4250; calc: 2.60 V at 0, 1.65 at 25, 0.957 at 45, 0.705 at 55, 0.642 at 58. With the 2 K of rule 4 the limits 45, 55 and 58 lie at 1.015, 0.750 and 0.683 |
| 2 | 5 | SCL | I2C, 4.7 k up (start-up pin, must be high) |
| 3 | 6 | LED_G2 | light group 2, PWM |
| 4 | 18 | BTN | button, low = pressed, wakes from sleep |
| 5 | 19 | VBUS_SNS | high = USB present, wakes from sleep |
| 6 | 20 | CHG_CD | low = charger on |
| 7 | 21 | FG_NFAULT | speed pulses; steady low = fault or driver asleep. Pulled up by R29 to the driver's own 3.3 V, so it takes nothing in sleep; internal pull-up off |
| 8 | 22 | SDA | I2C, 4.7 k up (start-up pin, must be high) |
| 9 | 23 | BOOT_N | loading pad (start-up pin) |
| 10 | 16 | DRVOFF | high = motor off; 10 k up to the driver's own 3.3 V, so the motor is off at reset. Never drive it high while the driver sleeps: set it to input |
| 18, 19 | 26, 27 | USB_DN, USB_DP | firmware loading |
| 20 | 30 | LED_G3 | light group 3, PWM |
| 21 | 31 | SPEED | wakes the driver. Chatters at reset (serial output); harmless while DRVOFF is high |

I2C: driver 0x01 (datasheet default). Charger 0x6A or 0x6B: TI's datasheet gives both (UNCONFIRMED), so firmware must try both.

**First loading:** connect USB with no cells. The chip has USB loading built in; a blank module normally shows up as a serial port by itself. If not: short pad `BOOT` to `GND`, tap `EN` to `GND`, release `BOOT`. No programmer needed.

**Rules the firmware must keep** (the hardware does not enforce the first three)
1. USB present: fan off.
2. Light duty never above 40 %.
3. Charger on only after both cells read 2.5 to 4.25 V and the voltage and current registers were read back. Only exception: the wake rule of section 3.
4. **Add 2 K to every RT2 reading** (estimate of `R5_DESIGN.md` section 8: the sensor reads about 2 K low even with the soft pad; measure it on the first board). With the 2 K added, cells at 55: Low goes to Medium. At 58, or RT2 open or shorted: fan off, hot pattern (whole ring, two quick flashes, pause, repeat). No charging above 45.
5. Battery low: the last lit part of the ring fades slowly. Empty (3.2 V per cell): fan off.
6. Stop the motor by letting it run out (DRVOFF high), never by braking into the cells.
7. Driver settings: 22 uH coil needs BUCK_CL = 1b (150 mA limit). Nothing else may be fed from that converter except the pull-ups R23 and R29.
8. Driver sleep: after each power-up or wake of U6 write DEV_MODE = 1b (sleep, not standby) and BUCK_CL = 1b, read both back, and only then allow `SPEED` low. Storing both once in its EEPROM is allowed on this board.

## 7. USB socket

SHOU HAN TYPE-C 16P CB0.8 073 (C2906289, 36,640 in stock, USD 0.10), sunk 0.8. Chosen because it is really sold and because its shell ends 0.8 below the board's top, inside the 1.0 board. It is rated 3 A. The pins A1 to B12 follow the maker's top view.

It replaces the drawn USB4105 shape. **What changes for the CAD model:** see STATUS.md section 4.

- Two front pegs stand outside the round board and are not soldered. Two rear pegs, 16 leads, the notch and the wall hold the socket.
- Copper starts 0.30 from the routed edge (house rule); the maker shows 0.10. The leads then lie on 0.30 of pad instead of 0.40.

## 8. Parts

`BOM_draft.csv`: 37 part numbers, 17 of them "extended" at JLC, about USD 17.70 of parts per board at small-quantity prices (no board, fitting or set-up fees). Every number was opened live on 31 December 2026: `reports/parts_lookup.txt`. Three things to watch: MCF8316A1 (1,109 in stock, no second source), BQ25887 (2,959), and two parts with no LCSC retail stock but large JLC assembly stock (C12891, C22984).

Rejected: TPS62172 and AP63203 (no stock), FS8205A (no stock; two AO3400A do the job and are already on the board), USB sockets with 1.1 or 1.6 sink (low stock, or 0.6 below the board).

## 9. Layout

| Layer | Use |
|---|---|
| Top | all parts, power areas, signals, GND between |
| 2 | solid GND |
| 3 | VBAT over the whole board |
| Bottom | GND, short signal links, no parts |

Four layers, because the motor current, the charger and 36 LED feeds need an unbroken return path; two layers were not tried.

- **Motor:** cells `+`, F1, Q1, VBAT area, layer 3, U6; back over layer 2, Q3, Q2, cells `-`. C23 to C26 sit at U6's supply pins with their own ground vias. The three motor areas run straight from U6 to the pads, no crossing. J2 order: W, V, U.
- **Heat:** 16 vias under U6, 9 under U3, 9 under U5, 2 under U4, to GND on layers 2 and 4.
- **Aerial:** no copper on any layer under it. In front of it, between module and board edge: three LEDs with their resistors, the group's cathode track on top and one 0.3 VBAT track on the bottom; no plane, no pour. **Do not rely on the radio.**
- **Charger:** the switching copper stays on the top. C6 stands on it; only its other end (BTST) crosses below, 1.28 from the middle-cell sense wire. R9 stands at the MID pin, so that wire is 1.8 long.
- **Motor driver's own converter:** feedback 0.5 wide from C18, a strip of GND between it and the switching track. C19 and C20 are 1.6 and 1.4 from their pins.
- **Cell temperature:** RT1 and RT2 share a copper island (about 10 x 8) on the bottom over the cells, cut out of the planes and joined to GND by one thin track. There is 1.0 of air to the cells: a soft heat-conducting pad 10 x 8 x 1.5, pressed to 1.0, must fill it (README section 4).
- **Vias:** none closer than 0.15 to a solder pad (hole edge), except the ones meant to be in the heat pads of U3 to U6.
- **Fingers off:** the bottom has bare metal only at the three cell holes and the socket's two shell legs. Trim the cell wires to 0.3 and tape over them.

## 10. Not proven

- Nothing was built or simulated. Losses, sleep current and the mistake table are estimates.
- The charger's behaviour with the protector asleep, and U1's survival after a reversed cell.
- U3's cell readings while running on cells only (datasheet says yes).
- Waking the protector through the charger; whether Q7/Q8 upset U3's reading of the middle.
- Radio range: LED copper has to pass in front of the aerial. The product does not use the radio in normal use.
- The land of U6 comes from r4, which was never built either.
- LED colour is 2,500 to 3,000 K by its datasheet; even light and brightness through silicone untried. The LED is rated to 85.
