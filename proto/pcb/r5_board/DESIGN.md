# Board 20 (R5): design note

*Designer's notes. Files named here that are not in your folder are in the repository; they are not needed to order or build the board.*

Status 2 January 2027, revision 4: schematic, layout and order files exist and pass their checks (`STATUS.md`). The board is **not built and not tested**, and its firmware is not written. Sizes in mm. "Est." = my estimate. File names: `P1_R5_board20.*`.

It joins the two r4 boards into one: round, dia 88, 1.0 thick, 4 layers, **all 152 parts on top**, fitted by JLCPCB. Off the board: motor and cells only. As ruled: no fire part, no heat bead, no comparator or latch, no test mode, no beeper. Every warning is a light pattern.

**What revision 4 changes.** On 2 January 2027 revision 3 was read against the makers' datasheets by five reviewers, and their findings were checked by two more. They found no wrong pin and nothing that stops the board from working. They found one serious fault (the "USB present" signal), some small points, and a long list for the firmware (section 6). Changed on the board:

| # | Change | Why | Section |
|---|---|---|---|
| 1 | R7 5.1 k, R8 10 k (were 100 k, 200 k) | "USB present" could read high with no cable when the board is hot | 7 |
| 2 | U2 pin 5 taken off the USB rail, left open | the controller's own pull-up fed the USB rail through U2 | 7 |
| 3 | 0.50 free round the three cell holes, on all four layers | hand-soldered pads, before fuse and protector | 2 |
| 4 | the 16 small lands of the USB socket 0.10 nearer the mouth | the maker's own place: 0.40 of each lead on its land, was 0.30 | 7 |
| 5 | L3 is FNR4020S220MT (1.05 A) | stands the current limit the driver chip is delivered with | 5 |
| 6 | R28 2.2 k (was 10 k) | light group 3 could glow faintly during start-up | 6 |
| 7 | new R30, 1 k, between button and controller | limits the current into the pin if a spark reaches the button | 6 |
| 8 | R17, R18 5.1 k (were 4.7 k) | one part number fewer | 6 |
| 9 | D2 listed as "preferred extended" | JLCPCB's tier for it today; the part is the same | 8 |

Not changed: outline, notch, socket body, button, LEDs, motor pads, cell holes and the sensor island are where they were in revision 3. The four chips and all other parts are the same.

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

Since revision 4 all copper of other nets keeps 0.50 from these three pads on all four layers (it was 0.22 to 0.26, under solder mask). These pads carry the bare cell voltages, before fuse and protector: a bridge from `-` to the ground copper would by-pass the protector without any sign. The nearest bare metal of other nets: the socket's shell leg, 1.3 from `-` and 1.5 from `MID`, and the two lands of LED D12, 1.3 from `+`.

| Hole | Printed | Two single cells | Ready 2S pack with a middle wire |
|---|---|---|---|
| 1, right of the socket, x 5.9 y 36.4 | `-` | minus of cell 1 | pack minus (black) |
| 2, **left** of the socket, x -6.8 y 36.4 | `MID` | plus of cell 1 **and** minus of cell 2 | middle wire |
| 3, right of `-`, x 11.0 y 36.2 | `+` | plus of cell 2 | pack plus (red) |

Buy two equal lithium-polymer cells of about 1,000 mAh, same batch, rated for 2 A discharge if you can get them. Both must fit the pocket (56.8 x 70.6 in the printed lid, at most 5.8 high). Chosen for the printed lid: Jauch LP523450JU with its own protection board, rated for only 1 A, so the firmware must hold the pack current at 0.95 A (`README.md`, section 4).

**Order of work**
1. Load the firmware over USB with no cells connected (section 6). **Never fit cells to a board whose firmware is missing or does not run:** the motor driver then stays awake at 8 to 15 mA and empties the cells in 3 to 5 days.
2. Measure each cell with a meter: 3.5 to 4.1 V, less than 0.05 V apart. Tape the bare ends.
3. With the USB cable out, solder in this order: `-`, then `MID` (both wires), then `+`. Tape over each loose end until its turn.
4. Look at each joint: no strand of wire may point toward the socket's shell leg or toward the LED beside `+`, or lie on the board.
5. **Measure `+` against `-`: 7.0 to 8.2 V. `MID` against `-`: half of that.** If not, stop and unsolder.
6. Plug in USB once. The protector can stay open after the cells are first connected; the firmware switches the charger on for a moment at every plug-in, which should close it (section 3). If it does not: bridge the pads `WAKE` and `GND` for a moment with tweezers, USB cable out.

**What happens on a mistake (by reasoning, not tested)**

| Mistake | Result |
|---|---|
| Whole pack reversed | Q1 stays off, so the board behind it sees nothing. U1 sees about 20 mA backwards through R2 and may die |
| One cell reversed | The pack reads about 0 V, nothing starts. R3, R9 and R10 limit the current to about 10 to 40 mA. U1 or U3 may be damaged |
| `+` soldered before `MID` | No high current path; the IC pins sit behind 330 ohm |
| Short in the wiring to the cells | **Not covered by F1.** Tape the ends; cells with their own small protection board cover it |
| Solder or a strand between two of the three cell pads | **Not covered by F1 or U1.** Same as above |

## 3. Protection, three layers

| | Software (from U3 and RT2) | Charger U3 | Protector U1 + Q2/Q3, no software |
|---|---|---|---|
| Too full | 4.10 V per cell, balancing on | ends the charge itself; its own stop per cell comes late, at 104 % | 4.28 V per cell (from 4.255), after 1 s |
| Too empty | fan off at 3.2 V per cell, and before 3.1 V under load | - | 2.90 V per cell (+-0.08), after 70 to 150 ms |
| Too much current | the driver's limits, burned into it (section 6, rule 21) | about 1.1 A from USB (R11) | 200 mV over Q2+Q3: about 4.8 A typical, 2.1 A worst case hot (est.) |
| Too hot | step-up 55, stop 58 | no charging above about 61 or below about 1 to 2 (calc, RT1) | - |
| Last resort | | | F1, 3 A |

RT1 (charger) and RT2 (controller) are two separate sensors on the same copper pad over the cells. The software also refuses to charge above 45.

**Middle wire (Q7, Q8).** Q2 and Q3 only cut the minus wire. Without Q7/Q8 the lower or upper cell could still be charged or emptied through the middle wire and U3 (about 40 mA), past an open protector. Q7 follows the protector's charge output, Q8 its discharge output, so the wire is cut together with the minus. U3 reads the middle through both switches.

**An open protector does not close by itself.** U1 can stand open in three cases: when the cells are first connected, after an over-current trip, and after a deep discharge. Its datasheet lets it close again only when the load is above about 450 k, or when charge current flows. The board is a load of about 135 k even asleep, so the lid stays dead on cells until it is charged. Plugging in USB does nothing by itself either, because R14 holds the charger off. So the firmware must switch the charger on for a moment at every plug-in (section 6, rules 14 to 16).

- After a deep discharge U1 closes only with both cells above 2.90 V (up to 2.98 V). Cells that lay empty for months need minutes at the lowest current for that, not seconds.
- While the protector is open and the charger pushes, board ground sits one diode below the cells' minus. U3 then reads the lower cell about 0.25 V and the upper about 0.4 V too high (est.). With the charger off and the protector open its readings mean nothing.
- Whether U3 agrees to start in that state is UNCONFIRMED (section 10). Fallback: `WAKE` to `GND`, which is what U1's datasheet asks for (CS to VSS).

**A trip while charging.** U1 looks at each cell, the charger regulates the sum. At a setting of 4.20 V per cell a difference of 55 mV between the cells is enough to trip U1. It then keeps the charge switch and the middle wire open, and U3's cell readings mean nothing until the trip is cleared. This is why the normal setting is 4.10 V with balancing on (rule 13), and why the firmware must know this state (rule 17).

## 4. Charger

- Voltage per cell is a register: 3.40 to 4.60 V in 5 mV steps. **After power-up the chip stands at 4.20 V and 1.5 A**, so it must not start by itself: R14 holds `CHG_CD` high (off). The controller writes 4.10 V and 0.5 A first, reads them back, and then pulls `CHG_CD` low.
- The chip's watchdog (40 s as delivered) returns it to 4.20 V, 1.5 A and "on" if the controller stops talking. R11 then still holds the input at about 1.1 A, which is at most about 0.8 A into an empty pack. Firmware must switch the watchdog off or serve it (rule 9).
- Input: 500 mA at first (PSEL high). The chip holds the input at 438 to 500 mA, so only about 0.25 A reaches the cells: a charge takes about 4.5 to 5 hours. The set 0.5 A needs about 0.9 A from USB and takes about 2.5 hours for 1,000 mAh (est.). The board cannot read the socket's CC pins, so it does not know what the source allows (rule 11).
- **The charger does not see the motor current.** It measures the USB current and the charge current only. Under 1 A of load it reads each cell about 60 to 80 mV low (est.), because the fuse and the switches lie between. While charging, the board's own 40 to 50 mA passes its sense resistor and counts as charge current (rule 12).
- Balancing through R10: 41.6 mA, 0.17 W in a 0.25 W part. Only while charging and above 3.7 V per cell; as delivered it starts at 80 mV between the cells and stops at 40 mV. TI's 300 ohm in the middle wire is 330 here (R9), a value already on the board.
- I2C address: **0x6A**. TI's datasheet prints 0x6A in section 8.3.11 and 0x6B in sections 8.3.11.5 and 8.5. TI's guide for its own test board (SLUUC12, section 2.2.2.1) says "specify the I2C Address as D4 (6A)", and D4 is 0x6A written with the read/write bit. Firmware uses 0x6A (rule 8).

## 5. Power and heat

Pack current from `R5_DESIGN.md`: 0.28 / 0.45 / 0.97 A at 7.4 V, 1.12 A at High on a nearly empty pack; peak taken as 1.2 A.

| Loss on the board at High (est.) | W |
|---|---|
| Fuse, Q1, Q2, Q3 (about 0.12 ohm in all) | 0.11 |
| Motor driver, own supply (11 mA) | 0.08 |
| Motor driver, bridge at 60 kHz (depends on the motor current, not measured) | 0.4 to 0.7 |
| Controller and 3.3 V supply, radio off | 0.08 |
| Light at 40 % | 0.22 |
| **Sum** | **about 0.9 to 1.2** (budget 1.15) |

- **Corrected in revision 4.** Revision 3 of this note gave 0.2 to 0.4 W for the bridge and 0.7 to 0.9 W in all. The review put the driver at 0.5 to 0.8 W in all at High (the higher figure when the filter is due): switch resistance 95 mohm typical, 1.31 to 1.54 A in each motor wire, and about 0.2 W of switching loss at 60 kHz. The rows add up to 0.9 to 1.2 W. **At the top of that range the board is over its own budget.** The chip itself has room (about 80 inside at 55 around it, 150 allowed, est.). What is open is the heat that reaches the cells: measure board and cell temperature at High for 20 minutes on the first board.
- **Light limit.** At full duty the whole ring takes 0.56 W at 7.4 V and 0.78 W at 8.4 V (2.2 k, calc). That is too much heat: firmware caps the duty at 40 % (about 0.85 mA mean per LED). Whether this is bright enough through the silicone is untried.
- **Off: 60 to 75 uA expected on the first board (est.).** The datasheets' typical figures at room temperature add up to about 51 uA: U4 17, U3 12, the 3.3 V loads 13 seen from the cells (controller 5, RT2 divider 16.5, R14 into the charger's CD pin 3.3), U1 5, U6 3, D2 0.6. On top can come: U3 at 20 instead of 12, up to 15 into its middle pin (from the lower cell only), D2's leakage of 4 to 30 on a hot board, and up to 10 into each I2C pin of the sleeping driver. The datasheets' worst figures add up to about 95. At 60 to 75 uA 1,000 mAh last about one and a half to two years on paper; the cells' own discharge comes on top. **Only true if U6 really sleeps** (section 6, rules 21 and 28): awake it takes 8 to 15 mA and empties the cells in 3 to 5 days.
- The motor driver's own small converter uses a 22 uH coil instead of r4's 22 ohm resistor: 11 mA instead of 27 mA, about 0.12 W less heat. **Revision 4:** the coil is FNR4020S220MT (1.05 A saturation, 0.455 ohm, 4.0 x 4.0 x 2.0). The chip is delivered with a current limit of 600 mA (360 to 910) for this converter; the old coil (0.52 A) could be driven past that, at least at every wake, until the firmware had lowered the setting. The new coil's 1.05 A is 15 % above the top end of that limit, but the maker states it at 20 degrees only and gives no figure for a hot coil. TI's table still allows 22 uH only with the 150 mA setting. So rule 21 stays.

## 6. Controller: pins, first loading, rules

| GPIO | Module pad | Net | Use |
|---|---|---|---|
| 0 | 12 | LED_G1 | light group 1, PWM |
| 1 | 13 | NTC_CELL | cell temperature, ADC; 100 k to 3.3 V, 100 k NTC B 4250; calc: 2.60 V at 0, 1.65 at 25, 0.957 at 45, 0.705 at 55, 0.642 at 58. With the 2 K of rule 31 the limits 45, 55 and 58 lie at 1.015, 0.750 and 0.683 |
| 2 | 5 | SCL | I2C, 5.1 k up (start-up pin, must be high) |
| 3 | 6 | LED_G2 | light group 2, PWM |
| 4 | 18 | BTN_PIN | button, low = pressed, wakes from sleep. R30 (1 k) lies between this pin and the net `BTN` with SW1, C16 and R19. The button has a brass plunger and a steel cover: if a spark reaches it, R30 holds the current into the pin to about 8 mA |
| 5 | 19 | VBUS_SNS | high = USB present, wakes from sleep. R7 5.1 k / R8 10 k: 3.31 V at 5.0 V, 3.64 V at 5.5 V; the pin's limit is the 3.3 V rail plus 0.3 V (section 7) |
| 6 | 20 | CHG_CD | low = charger on |
| 7 | 21 | FG_NFAULT | speed pulses; steady low = fault or driver asleep. Pulled up by R29 to the driver's own 3.3 V (AVDD), so it takes nothing in sleep; internal pull-up off. A fault hides the speed pulses: stop, then read the reason over I2C |
| 8 | 22 | SDA | I2C, 5.1 k up (start-up pin, must be high) |
| 9 | 23 | BOOT_N | loading pad (start-up pin) |
| 10 | 16 | DRVOFF | high = motor off; R23, 10 k, up to the driver's own 3.3 V (AVDD), so the motor is off at reset and whenever this pin is an input. Never drive it high while the driver sleeps: set it to input |
| 18, 19 | 26, 27 | USB_DN, USB_DP | firmware loading |
| 20 | 30 | LED_G3 | light group 3, PWM. This is the serial-input pin: the start-up program holds a pull-up of about 45 k on it. With R28 at 2.2 k the gate of Q6 then stands at 0.15 V (it was 0.60 V with 10 k; the transistor can begin to conduct from 0.65 V) |
| 21 | 31 | SPEED | PWM speed command to the driver, and its wake line. This is the serial-output pin: after every reset it goes high and sends the start-up text, so **the driver wakes at every reset of the controller** (2.96 V at its pin; waking needs 2.2 V). The motor should not turn from that: DRVOFF is high |

I2C: driver 0x01 (as delivered), charger 0x6A (section 4). Both chips share the two wires with the pull-ups R17 and R18 on the always-on 3.3 V. Board r4 had two transistors between the bus and the driver; board 20 has none, by ruling: TI's datasheet says the driver's pins do not load the bus when its own 3.3 V is off. It gives no measured figure (section 10).

The pull-ups R21, R23 and R29 hang on the driver's AVDD pin (3.3 V, under 1 mA in all, 20 mA allowed). Nothing hangs on its small converter but C18 and the chip itself. Revision 3 of this note had that wrong; the board was right.

**First loading:** connect USB with no cells. The chip has USB loading built in; a blank module normally shows up as a serial port by itself. If not: short pad `BOOT` to `GND`, tap `EN` to `GND`, release `BOOT`. No programmer needed.

**Rules the firmware must keep**

One list. It holds the eight rules of revision 3 and every firmware finding of the review of 2 January 2027; the finding's number stands in brackets. The hardware does not enforce rules 6, 10 and 29. Points that only a real board can settle are in section 10, not here.

*Start-up and pins*

1. First thing after every reset: GPIO20 to output low, GPIO21 to output low with its pull-up off, GPIO10 left as an input. Until then the start-up program holds a 45 k pull-up on GPIO20 and keeps GPIO21 high, which keeps the motor driver awake at 8 to 15 mA (C-4).
2. The firmware's own messages go to the chip's USB port (`CONFIG_ESP_CONSOLE_USB_SERIAL_JTAG`), never to UART0: its two pins are `SPEED` and light group 3 (C-4, F2).
3. Build with a current ESP-IDF 5.x. The module's chip is revision v1.1 and older versions refuse to run on it; the lowest version that works stands in Espressif's advisory, which nobody here has read yet (C-6).
4. Keep the radio off. On USB with no cells its 350 mA peaks put about 330 mA through D2 (rated 200 mA, 300 mA in repeated peaks) and bring U4 to the edge of its input range; if the radio is ever used, then only with cells fitted (C7).
5. A chip that does not answer on I2C is a normal state, never a reason to wait for ever: U6 is silent when asleep and when no cells are fitted (F3).

*USB and charging*

6. USB present: fan off.
7. Take "USB present" from `VBUS_SNS` high **and** from U3 reporting a good input, not from the pin alone. By its datasheet the pin reads low below 0.83 V and high above 2.48 V; in between it is undefined (C1, CHG-1).
8. The charger's address is 0x6A. If a real chip does not answer there, try 0x6B once and note it: TI's datasheet prints both (section 4) (CHG-4).
9. Before `CHG_CD` goes low: write 4.10 V per cell and 0.5 A, switch the watchdog off (REG05 bits 5:4 = 00) or serve it within its 40 s, and read all of it back. An unserved watchdog puts the chip back to 4.20 V and 1.5 A (CHG-4).
10. Charger on only after both cells read 2.5 to 4.25 V. Only exception: the wake rules 14 to 16.
11. Input limit: leave the 500 mA the chip sets itself unless the source is known to give more; the 4.3 V input-voltage limit is the only other guard. If it is raised, write it after `CHG_CD` is low and read it back: the chip sets it again from its PSEL pin when it starts (the reviewer's reading of the datasheet, not a stated sentence) (CHG-4).
12. End-of-charge current 100 mA or more, or the light kept low while charging. The board's own 40 to 50 mA counts as charge current, and with a 50 mA threshold the charge never ends (CHG-5).
13. Normal setting: 4.10 V per cell, balancing on. 4.20 V only after the balancing start is set to 40 mV (REG29 bits 3:0 = 0000): as delivered it starts at 80 mV, the higher cell can then stand at 4.26 V, and the protector trips from 4.255 V. Set the exit offset to 30 mV first (REG28 bits 7:5 = 000; 40 mV as delivered): TI's register table wants the offset below the start value. That last point is read from the table, not tried (C6, CHG-6).

*Protector: wake, trip, empty under load*

14. At every USB plug-in, and whenever the fan will not start on a pack that reads good: switch the charger on for a moment, even if the pack is full. After a first connection or an over-current trip U1 closes only when charge current flows (C3).
15. Waking after a deep discharge: lowest charge current, and some minutes of charging before the fault pattern is shown. U1 closes only with both cells above 2.90 V (up to 2.98 V), and three tries of 1 s at 100 mA are only 0.08 mAh (C4).
16. During that wake charge U3 reads the lower cell about 0.25 V and the upper about 0.4 V too high (est.): widen rule 10 by that much. Do not judge readings taken with the charger off while the protector is open; they mean nothing (C4).
17. "Charging stopped and the lower-cell reading jumps" means the protector has tripped. Set `CHG_CD` high, leave a small load on (light at a low level), wait, and read again; ask the user to pull the cable only if that does not clear it (C6, as corrected by the checker).
18. Empty: fan off at 3.2 V per cell. While the fan runs, judge by the voltage under load and step down or stop before a cell reads 3.1 V: the protector cuts at 2.90 V (+-0.08) after 70 to 150 ms, and that is a sudden loss of power that only a charge ends (C5).
19. U3's cell readings are about 60 to 80 mV low at 1 A of load (est.). Allow for it, or read with the motor off (CHG-5).
20. The limit for the pack current cannot come from U3, which does not see the motor. The driver's bus-current limit (rule 21) is only a backstop: its steps are 0.5, 1.0 and 1.5 A with nothing between, and it does not see the board's own 40 to 50 mA, so at the 1.0 A setting the pack can carry about 1.05 A. The 0.95 A for the Jauch cells has to come from a cap on speed or duty, found on the first board; High may have to be lowered on a low pack (section 5: 0.97 A at High, 1.12 A on a nearly empty pack). Or from cells rated above 1 A. In any case the pack must stay well below 2.1 A, where the protector can trip in the worst case (C3, CHG-5).

*Motor driver*

21. Burn the settings below into U6's memory **once**, at the first start with cells fitted, motor still and DRVOFF high. Write only what differs: TI states 1,000 write cycles. Without this, every wake of U6 and every reset of U6 alone (a dip of the cells below 4.2 V is enough) brings the delivered settings back, and a chip that was never burned cannot sleep at all if the firmware fails before it has written them (F1).

    | Setting (register) | Burn | As delivered |
    |---|---|---|
    | SPEED_MODE (PIN_CONFIG, 0xA4) | 01b: PWM on the `SPEED` pin | 00b: analogue. This board could then give only 0 V or 2.95 V (98 %) |
    | DEV_MODE (DEVICE_CONFIG2, 0xA8) | 1b: sleep | 0b: stand-by, 8 to 15 mA, never 3 uA |
    | BUCK_CL (GD_CONFIG2, 0xAE) | 1b: 150 mA | 0b: 600 mA |
    | BUCK_SEL (GD_CONFIG2, 0xAE) | leave at 5.0 V. Never 3.3 V together with BUCK_PS_DIS = 0 | 5.0 V |
    | PWM frequency and modulation (CLOSED_LOOP1, 0x88) | 60 to 75 kHz, continuous | 30 kHz |
    | MOTOR_RES, MOTOR_IND (CLOSED_LOOP2, 0x8A) and MOTOR_BEMF_CONST (CLOSED_LOOP3, 0x8C): motor resistance, inductance, back-EMF constant | measured on the motor, entered by hand | 0: the chip measures by itself |
    | MAX_SPEED (CLOSED_LOOP4, 0x8E) | a little above the highest speed used | 0: the motor stays stopped |
    | ILIMIT (FAULT_CONFIG1, 0x90) | set for this motor; the review names no figure | 3 A |
    | Bus-current limit (PERI_CONFIG1, 0xAA) | 1.0 A, enabled | 3 A, not enabled |
    | MIN_VM_MOTOR (FAULT_CONFIG2, 0x92, bits 10:8) | 4h: 6 V | 0h: no limit |
    | AVS_EN (CLOSED_LOOP1, 0x88, bit 3): TI's "anti voltage surge", meant to keep a slowing motor from pushing current back into the cells | 1b: on | 0b: off |
    | BUCK_PS_DIS (GD_CONFIG2, 0xAE, bit 24): whether the chip's 3.3 V regulator is fed from its small converter (0b) or from the cells (1b) | read it and leave it as found. Only if the chip's 3.3 V gives trouble on the first board: 1b | 0b by TI's table of delivered values (8-3), 1b by the reset value in its register map |

    On BUCK_PS_DIS TI's datasheet disagrees with itself. Its Table 7-1 calls the feed from the converter "not supported" for a 22 uH coil at 5 V; its text (7.3.3.4) says it is supported only at 5 V or 5.7 V. Nobody here has tried either value (section 10).

22. After every wake of U6 read these settings back, and only then drive GPIO10 low to release the bridge (F1, C-4).
23. Speed is commanded by PWM on GPIO21 and read from the pulses on GPIO7, not over I2C (F1, F3).
24. Talk to U6 with a bit-banged routine on GPIO2 and GPIO8 (or a very slow hardware bus) that waits 100 us after every byte, tries up to 5 times after a missing acknowledge and reads every write back. TI asks for the 100 us, and this chip cannot hold the clock; the controller's own I2C unit sends its bytes back to back (that last point from memory) (F3).
25. Talk to U6 only while the motor stands still. Its memory can be written and read only then (F3, F1).
26. Stop the motor by letting it run out: GPIO10 back to input, and R23 pulls DRVOFF high. Never by braking into the cells.
27. Never hold GPIO10 or GPIO21 high through sleep, and use no pad hold on them: R23 would feed the driver's dead 3.3 V rail with up to 0.33 mA, and `SPEED` high keeps the driver awake (C-4).
28. Going to sleep: read DEV_MODE = 1b back, set GPIO10 to input, drive GPIO21 low with its pull-up off, wait longer than SLEEP_ENTRY_TIME (200 ms as delivered), then deep sleep. In deep sleep GPIO6 to 21 float and R25 holds `SPEED` at 0 V by itself; the driver sleeps below 0.25 x AVDD (about 0.8 V) in PWM mode, and only below 40 mV in the delivered analogue mode (F2 as corrected by the checker, C-4).

*Light*

29. Light duty never above 40 %.
30. Battery low: the last lit part of the ring fades slowly.

*Temperature*

31. **Add 2 K to every RT2 reading** (estimate of `R5_DESIGN.md` section 8: the sensor reads about 2 K low even with the soft pad; measure it on the first board). With the 2 K added, cells at 55: Low goes to Medium. At 58, or RT2 shorted: fan off, hot pattern (whole ring, two quick flashes, pause, repeat). No charging above 45.
32. Read the three hot limits (1.015, 0.750, 0.683 V) in the converter's 6 dB range and average them. There it is good to +-10 mV, which is +-0.45 K at 55; in the 12 dB range it is +-35 mV, +-1.6 K (C-5).
33. The sensor's divider hangs on the 3.3 V supply, and that supply's tolerance of -3.5 / +4 % alone is +-1.3 K at 55. Store each board's measured 3.3 V once (pad `3V3`), or cross-check RT2 against U3's reading of RT1 on the same copper (C-5).
34. A reading above 2.5 V (colder than about +3) is "cold, not accurate", not "sensor open": an open sensor (3.3 V) and a very cold room (3.06 V at -20) look alike. To find an open sensor use the cross-check of rule 33, and leave the cold limit for charging to U3 and RT1. If RT1, read through U3, is cold as well, it is a cold room: the fan may run. If RT1 reads warm, or cannot be read, take RT2 as open: fan off and fault pattern, as revision 3 had it (C-5).

*Sleep and wake of the controller*

35. Wake from deep sleep on GPIO4 (button, low) and GPIO5 (`VBUS_SNS`, high), each pin with its own level, in two calls. While charging, wake on GPIO5 low instead (C-6).
36. Switch off `CONFIG_ESP_SLEEP_GPIO_ENABLE_INTERNAL_RESISTORS`. Both wake pins have their resistors on the board, and the automatic 45 k pull-down only lowers the plugged level on GPIO5 (to 3.08 V with R7 and R8 of revision 4). Keep the pull-up of GPIO7 off (C-6, C-1).

## 7. USB socket and the "USB present" signal

SHOU HAN TYPE-C 16P CB0.8 073 (C2906289, 37,056 in stock at JLCPCB on 2 January 2027, USD 0.10), sunk 0.8. Chosen because it is really sold and because its shell ends 0.8 below the board's top, inside the 1.0 board. It is rated 3 A. The pins A1 to B12 follow the maker's top view.

It replaces the drawn USB4105 shape. Revision 4 does not change the socket for the CAD model. L3, C18 and R30 changed: see `STATUS.md` section 4.

- Two front pegs stand outside the round board and are not soldered. Two rear pegs, 16 leads, the notch and the wall hold the socket. The socket's mouth stands about 2.5 beyond the board's outline.
- **Lands (changed in revision 4).** The 16 small lands now stand where the maker draws them: 4.70 to 5.70 behind the front pegs, which is 6.80 to 7.80 behind the mouth. They were 0.10 further back. Each lead lies on 0.40 of land, as the maker shows (revision 3: 0.30).
- **The notch did not move.** It ends 4.50 behind the front pegs; the maker draws 4.60. So there is 0.10 of air behind the socket's body (maker: 0.20). From these 16 lands to the routed edge there is now 0.20 of bare board, which is JLCPCB's limit. Everywhere else copper keeps the house rule of 0.30.
- If JLCPCB cuts the notch 0.2 short (its normal tolerance), the socket sits 0.1 forward and each lead still lies on 0.30.
- If JLCPCB cuts the notch deeper, the 0.20 of bare board shrinks: 0.10 is left at 0.1 too deep, and at 0.2 too deep the cutter reaches the copper of the 16 lands. So the order remark asks for "+0 / -0.10" on the depth (README section 2), and the lands are to be looked at when the boards arrive.
- The maker's drawing is for a board 0.80 thick with four slots. Here the board is 1.0 and only the two rear pegs are in slots; paste from the top fills them only in part (section 10).

**"USB present" (changed in revision 4).** The controller reads the USB rail through R7 and R8 on GPIO5. Two things could lift that pin with no cable in the socket:

- **Leakage of D2.** With the cable out, D2's USB half is held backwards by the cells, about 8 V. A warm Schottky diode leaks: about 0.6 uA at 25, 4.5 at 55, 34 at 85 (typical curve, at 8 V). The only load on the rail was R7 + R8 = 300 k: about 0.9 V at the pin at 55, more when hotter. The controller's datasheet promises "low" only below 0.83 V. Firmware rule 6 would then have stopped the fan on a hot board, and a sleeping lid would have woken by itself. With 5.1 k and 10 k, 34 uA gives 0.34 V. The ratio is almost the same (0.662, was 0.667): 3.31 V at 5.0 V. It costs 0.33 mA, from USB only.
- **The controller's own pull-up.** After reset the controller holds its USB pull-up from 3.3 V on the D+ line: 2.2 k by Espressif's reference manual (register USB_SERIAL_JTAG_CONF0); its datasheet gives no figure. U2 has a diode from each data line to its pin 5, and pin 5 was on the USB rail. That path alone would have held the pin near 1.6 V whenever the controller is awake, whatever the divider. Pin 5 is now left open. The data lines keep their guard: the clamp sits inside U2 between pins 5 and 2 (ST's functional diagram, page 1). The USB rail itself keeps D1. ST draws pin 5 on the supply and says nothing about an open pin 5, so this rests on reasoning and is to be measured (section 10).

**The pin's upper limit.** Espressif allows the 3.3 V rail plus 0.3 V at the pin. The rail is about 3.2 to 3.4 V, so the limit is about 3.5 to 3.7 V. The pin reads 3.48 V at 5.25 V on the USB rail and 3.64 V at 5.5 V, which a USB-C source may give: 0.04 V over at a nominal rail, up to 0.17 V over at the worst. That is too little to open the pin's own guard diode, so I expect no harm, but it is outside Espressif's table. Revision 3 had 3.67 V at 5.5 V. The ruling fixes 5.1 k and 10 k; measure the pin with the highest-voltage charger at hand (section 10).

## 8. Parts

`BOM_draft.csv`: 35 part numbers (revision 3: 37), 16 of them "extended" and one "preferred extended" (D2) at JLC. The 200 k and the 4.7 k resistors are gone; L3 has a new number; R30 uses the 1 k already on the board. Parts cost about USD 17.50 per board at 5 boards and 12.32 at 100 (JLC prices for the revision 3 list on 2 January 2027; revision 4 differs by a few cents). That is without board, fitting and set-up fees: see `COST.md`.

Three things to watch, stock at JLCPCB on 2 January 2027: MCF8316A1 (1,116, no second source), ESP32-C3-MINI-1-H4X (2,795), BQ25887 (2,992, no second source). The new coil FNR4020S220MT (C167838): 11,622. One part has no LCSC retail stock but large JLC assembly stock (C22984). All figures: `reports/parts_lookup.txt`.

JLCPCB fits this board only as "Standard" assembly: it marks the sunk socket and the controller module "Standard Only". Then every part number costs the same loading fee, "extended" or not (`COST.md`).

Rejected: TPS62172 and AP63203 (no stock), FS8205A (no stock; two AO3400A do the job and are already on the board), USB sockets with 1.1 or 1.6 sink (low stock, or 0.6 below the board). In revision 4: FNR3021S220MT, a 1.0 A coil of the old size (not in JLC's stock); TI's 22 ohm resistor in place of L3 (0.12 W more heat); 20 k for R8 (a new part number; 5.1 k and 10 k do the same).

## 9. Layout

| Layer | Use |
|---|---|
| Top | all parts, power areas, signals, GND between |
| 2 | solid GND |
| 3 | VBAT over the whole board |
| Bottom | GND, short signal links, no parts |

Four layers, because the motor current, the charger and 36 LED feeds need an unbroken return path; two layers were not tried.

- **Motor:** cells `+`, F1, Q1, VBAT area, layer 3, U6; back over layer 2, Q3, Q2, cells `-`. C23 to C26 sit at U6's supply pins with their own ground vias. The three motor areas run straight from U6 to the pads, no crossing. J2 order: W, V, U.
- **Cell holes (revision 4):** 0.50 to all other copper on all four layers. The filled areas drew back by themselves; three tracks that passed closer were moved.
- **Heat:** 16 vias under U6, 9 under U3, 9 under U5, 2 under U4, to GND on layers 2 and 4. They are 0.3 holes, open on top inside the pad and covered underneath, which TI's notes accept. Some solder can still run into them: look at the X-ray picture of U3 if JLCPCB sends one.
- **Aerial:** no copper on any layer under it. In front of it, between module and board edge: three LEDs with their resistors, the group's cathode track on top and one 0.3 VBAT track on the bottom; no plane, no pour. **Do not rely on the radio.**
- **Charger:** the switching copper stays on the top. C6 stands on it; only its other end (BTST) crosses below, 1.28 from the middle-cell sense wire. R9 stands at the MID pin, so that wire is 1.8 long. The ground ends of C8 and C9 each have their own track, 0.8 wide and 1.5 long, to two vias and the ground layer.
- **Motor driver's own converter:** feedback 0.5 wide from C18, a strip of GND between it and the switching track. C19 and C20 are 1.6 and 1.4 from their pins. L3 is larger now (body 4.0 x 4.0, two lands of 1.1 x 3.7); its neighbour C18 moved 0.8 for it; C21 stayed.
- **Button:** R30 stands near U5.
- **USB socket:** 0.20 from its 16 small lands to the notch edge; everywhere else 0.30 from copper to the board edge (section 7).
- **Cell temperature:** RT1 and RT2 share a copper island (about 10 x 8) on the bottom over the cells, cut out of the planes and joined to GND by one thin track. There is 1.0 of air to the cells: a soft heat-conducting pad 10 x 8 x 1.5, pressed to 1.0, must fill it (README section 4).
- **Vias:** none closer than 0.15 to a solder pad (hole edge), except the ones meant to be in the heat pads of U3 to U6.
- **Fingers off:** the bottom has bare metal only at the three cell holes and the socket's two shell legs. On top, cut the ends of the cell wires to 1 or less and tape over them (README section 5, step 9).

## 10. Not proven

Nothing was built or simulated. Losses, sleep current and the mistake table are estimates. The review of 2 January 2027 worked from datasheets and the board file; it measured nothing. These points only a real board, or the board house, can settle:

**Cells and protector**
- The state of U1 after the cells are soldered in the order `-`, `MID`, `+`, and whether the charger agrees to start and wakes it. With the protector open U3 sees the middle of the pack only through a diode of Q8.
- Current in the middle wire with Q2 open, and with Q3 open: 0 expected. Whether Q7/Q8 upset U3's reading of the middle.
- U1's charge output when it trips: its datasheet does not say against which pin "low" is meant. To try with a lab supply in place of the cells: raise one half above 4.28 V and see that Q3 and Q7 open and stay open.
- Whether the firmware can clear an over-charge trip by itself (rule 17). By reasoning yes; U1's datasheet asks for "charger removed, load connected".
- U1's survival after a reversed cell.

**USB and charger**
- `VBUS` and `VBUS_SNS` with no cable, controller awake and asleep, and again with the board at 60 to 70: both should stay near 0 V. This checks the two changes of section 7, and the open pin 5 of U2.
- `VBUS_SNS` with the highest-voltage charger at hand: at 5.5 V the pin stands at 3.64 V, a little over Espressif's limit of rail plus 0.3 V (section 7).
- U3's cell readings while running on cells only (datasheet says yes), and the size of their error under load and during a wake charge.
- Ringing at the charger's switching pin (rated 13 V, 8.4 V in use): look with a scope and a short ground spring at 0.5 A.
- The charger's address on a real chip (0x6A by TI's guide).

**Motor driver**
- Whether the sleeping or unpowered driver really leaves SDA and SCL alone. Both lines are also start-up pins of the controller. First bench step: on USB only, no cells, both should read 3.3 V and the charger should answer. If not, the board needs the two transistors of r4.
- Whether reading the charger while the motor turns disturbs the driver. Outside reports say that bus traffic to this chip itself can stop it; nobody has confirmed it. Test: High for ten minutes, charger read ten times a second, watch the speed pulses.
- How smoothly the chip runs this motor. The motor is inside every range the chip can be set to, but at the low end for inductance (about 10 to 30 uH, not published). Tuning is to be done with the real wheel; if it cannot be tuned, the way out is another motor, not another board.
- Whether a setting written to the chip's working copy takes effect at once (its datasheet does not say).
- BUCK_PS_DIS: which value the chip is delivered with, and whether its 3.3 V is steady with the 22 uH coil. TI's table and text disagree (rule 21).
- Heat of U6 and of the cells at High (section 5). The land of U6 comes from r4, which was never built either.
- Off current, total and in the middle wire (section 5); the voltage on `SPEED` in the off state.

**Controller, light, radio**
- The exact ESP-IDF calls and the lowest version for this chip revision (rule 3).
- Radio range: LED copper has to pass in front of the aerial. The product does not use the radio in normal use.
- LED colour is 2,500 to 3,000 K by its datasheet; even light and brightness through silicone untried. At the 40 % cap the ring is about as bright as an indicator (roughly 3 to 6 lm in all, est.), and it is 1.7 times brighter on a full pack than on an empty one. The LED is rated to 85.
- Whether a spark can reach the button through the top plate at all (R30 is there in case).

**Making the board**
- JLCPCB's turn of 13 parts and the shifted centre of two: they agree with its part library, but only its placement preview proves them (README section 3).
- The hold of the USB socket. It rests on its two rear tabs and its leads only; its weight hangs forward into the notch, so it may tip nose-down in the oven unless it is supported. After that it is held by two pegs that the paste fills only in part, and by its leads: a sideways pull on the cable may tear it off. README asks JLCPCB for support and asks you to add solder by hand.
- Whether JLCPCB keeps the notch depth to "+0 / -0.10". It offers +-0.10 only as "high precision" routing, which wants three tooling holes the board does not have: it may decline. The board as drawn should still do for a first build, but a notch cut 0.2 too deep reaches the copper of the socket's 16 lands (section 7): look at them on arrival.
