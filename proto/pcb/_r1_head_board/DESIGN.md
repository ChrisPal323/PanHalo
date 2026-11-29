# M-E01 head board: design note

PanHalo prototype P1, board M-E01 (the round board in the grip head). **Revision B2, 27 November 2026.**
Revision A (24 November) was a 2-layer board that could not be routed; revision B is the 4-layer board with the
mechanical interface of `proto/cad/p1/INTERFACES.md`; B2 adds the checks the lead asked for on 27 November (the fan
driver chip MCF8316A on the power board, and a grip head at up to 70 C on gas). Numbers come from `head_calcs.py`
(run it with `python3`; its output is `head_calcs.out`, section numbers below in brackets as {calc 5}).

**How facts are tagged here**

| Tag | Meaning |
|---|---|
| [web] | Seen in a web search result during this job (an LCSC or JLCPCB page title or listing text); stock and price still unconfirmed |
| [P03], [R2], [R3], [arch], [IF] | From an earlier report: `research/P03_power_electronics_web.md`, `proto/research/R2_bought_parts.md`, `proto/research/R3_fan_motor_driver.md`, `proto/docs/P1_architecture.md`, `proto/cad/p1/INTERFACES.md` |
| [DS-recalled] | A datasheet value from memory; not read in this workspace. UNCONFIRMED |
| [recalled] | Any other fact from memory. UNCONFIRMED |
| (est.) | An estimate or calculation made here |

**Every LCSC number, price and stock figure below is UNCONFIRMED.** The founder checks each one on
jlcpcb.com/parts on the day of ordering (TOOLING section 9, item C2); the schematic's `LCSC_Status` field says
where each number came from.

---

## 1. In plain words

The head board is the round board under the top cap of the grip head. It is the "brain and battery end" of the
lid:
- **It holds the battery connection.** The battery pack's two bare wires are screwed into a small green plug,
  and the plug pushes into the board. If the wires are the wrong way round, nothing happens: a transistor
  blocks the current.
- **It charges the battery from a USB-C charger** and lets a computer load new firmware through the same socket.
- **It makes a steady 3.3 V supply** for the controller and the lights, from a full battery down to an empty one.
- **It carries the controller** (an ESP32-C3 module), the push button under the top cap, and two small service
  buttons (BOOT and RESET) that you reach with the top cap off.
- **It lights the ring:** 18 small LEDs under the frosted ring, in three segments (white, amber and red in each),
  driven by a chip that keeps their brightness the same whatever the battery voltage.
- **It switches the battery to the fan.** The power board at the foot of the neck only receives battery power
  while the fan is meant to run. With the fan off, the cable to the neck carries no power.
- **It stops the fan by hardware** whenever a USB cable is plugged in, the cartridge is out, the sensor supply is
  off, or the controller is not running: four independent ways, none of which needs the firmware.

**What the lead's note of 27 November changes on this board: nothing in its parts or wiring.** The fan is now
the printed wheel on a brushless motor, driven by a TI MCF8316A chip on the power board. That chip is spoken to
over the same wires the blower used: the enable wire (it gets power only while FAN_EN is high), the speed-pulse
wire (its pulse output is "open drain", exactly like the blower's) and the I²C wires (its address does not clash
with any other chip). Its speed input also accepts the PWM wire, but the speed is set over I²C by default.
Section 3.11 shows each check. On gas, the head may reach about 70 C inside: every part on this board is rated
to at least 85 C except possibly the three small push buttons, whose rating must be read on the day of the
order (section 3.12). Charging waits by itself while the head is warm (two independent checks), and starts when
it has cooled.

What is different from the architecture (section 8 lists every change with its reason):
- the controller module is the ESP32-C3-**WROOM-02** (complete in KiCad's library), not the MINI-1; it sits on
  the **underside**, with its antenna at the front edge of the board;
- 4 copper layers instead of 2;
- 18 LEDs instead of 15 (4 white per segment), so each segment is evenly lit around the screw holes;
- the PWM output and the charger-enable output swap pins (GPIO21 and GPIO6);
- one added safety gate: the fan is also blocked while the sensor supply (+3V3_SW) is off;
- one added bench jumper, JP1 "BENCH ONLY", for the debug build of ruling 8.15 (fan with USB in).

---

## 2. Where the board sits, and what touches it

From `proto/cad/p1/INTERFACES.md` section 3 (revision 1) and this board's answer in
`proto/pcb/board_interfaces.md` (items HB-1 to HB-5, where the board differs and why). CAD frame: x right,
+y = back of the lid (USB-C), seen from the top; the KiCad frame is the CAD frame shifted by (+41, +41).

- **Outline:** a disc of Ø82.0 mm with one flat at the back, y +40.6 (the USB-C's edge).
- **Board plane:** bottom face z 84.0, top face z 85.6; 1.6 mm FR-4, 4 copper layers.
- **The battery pack** lies under the board along x, from x -39 to +32, centred on y 0, 20 mm across; its top
  is 1.5 mm under the board. Its two leads leave at the +x end and bend in x +32 to +40.
  **Nothing is placed on the underside in the strip |y| < 11 mm** except the board thermistor TH1, which faces
  the pack through a 1.5 mm gap pad. A polyimide sheet covers the strip (with a hole at TH1).
- **Mounting:** four Ø3.2 mm plain holes on a circle r 37 at 60, 120, 240 and 300 degrees. No copper within
  r 4.0 of a hole centre on the outer layers (r 2.6 on the inner layers); no part within r 4.0 on the top
  (screw head and washer) and r 4.5 on the bottom (the shell's Ø8 posts).
- **Top side faces the top cap and button cap:** parts 1.5 mm tall or less. The user button is at the centre
  under the Ø44 button cap; the area r < 22.6 holds nothing else but flat test pads (and copper). The pin tails of the
  through-hole parts underneath stand 1.8 mm above the top face, so they all sit at r 23.3 to 37.7, under the
  fixed top cap, never under the pressable button cap.
- **Light ring:** the frosted acrylic segments sit over r 38.5 to 43.0; the LEDs face up at r 39.5, 0.8 mm tall
  or less, inside ±56 degrees of each segment centre (270, 30, 150 degrees).
- **Underside, beside the pack:** the battery terminal J1, the 12-way cable header J2, the cell-probe header J3,
  the bench jumper JP1, the USB-C socket J4 at the +y edge, the controller module U1 at the -y edge, the 3.3 V
  converter U3 and its inductor, the switches Q1, Q3-Q8, Q11-Q13 and the fuse F1.

---

## 3. Block by block: the part chosen and why

### 3.1 Controller: ESP32-C3-WROOM-02-N4 (U1)

| Item | Value |
|---|---|
| Part | Espressif ESP32-C3-WROOM-02-N4 (4 MB flash, PCB antenna), 18.0 × 20.0 × 3.2 mm, -40 to 85 C [DS-recalled] |
| LCSC | C2934560 [web, 27 Nov] |
| KiCad | `RF_Module:ESP32-C3-WROOM-02` symbol; footprint copied into `lib/e1_head.pretty` with its 0.2 mm thermal vias replaced by 0.3 mm ones (the JLC rules used here: 0.3 mm smallest drill) |
| Second choice | **ESP32-C3-WROOM-02-H4** (same pads, rated 105 C [DS-recalled]): the better part for gas if JLC stocks it on the day; or the WROOM-02U (u.FL antenna) |

Why not the MINI-1 that the architecture named: it is not in KiCad's library, so its land-grid footprint (pads
under the module, invisible after soldering) would have to be drawn from memory: a risk on a first order that
cannot be checked here. The WROOM-02's symbol, footprint and 3D model are complete in the library, and its pads
are at the module's edge, where JLC's inspection photos show them.

Why on the underside: the module is 3.2 mm tall; the top side has 1.5 mm under the top cap.

**Antenna:** the module lies at x -9.0 to +9.0, y -39.6 to -19.5, its PCB antenna at the -y end (the front edge
of the board, toward the cook). No copper on any of the four layers under the antenna and 5 mm round it inside
the board (x ±9.5, y < -33.55), no parts there on either side. The radio is off by default [arch 5.4]; an
optional Bluetooth log for the gas tests can use it. Keep metal at least 10 mm from the head's front wall there
where the design allows (not a hard rule; board_interfaces.md HB-4).

**Pin map** (one change from the architecture, GPIO6 and GPIO21 swapped):

| GPIO | Module pin | Net | Use | Note |
|---|---|---|---|---|
| 0 | 18 | NTC_EXH | Exhaust probe, ADC1 ch 0 | 47 k to +3V3, 100 nF |
| 1 | 17 | NTC_CELL | Cell probe, ADC1 ch 1 | 100 k to +3V3, 100 nF |
| 2 | 16 | SCL | I²C clock | Strapping pin: the 4.7 k pull-up holds it high at reset |
| 3 | 15 | BATSENSE | Cell voltage ÷ 2, ADC1 ch 3 | 100 k / 100 k from BAT_P, 100 nF |
| 4 | 3 | BTN_IN | User button | 10 k pull-up, 100 nF, 1 k series; low = pressed; wakes the chip |
| 5 | 4 | PGOOD_N | USB power present (low) | Charger's PGOOD, 100 k pull-up; wakes the chip |
| 6 | 5 | CHG_CE | Charger enable (high = charging held off) | 100 k pull-down: charging under hardware control when the controller is erased or in reset. **Was GPIO21 in the architecture** |
| 7 | 6 | TACH_IN | Fan speed pulses (cable pin 7) | 1 k + 1 nF filter |
| 8 | 7 | SDA | I²C data | Strapping pin: the 4.7 k pull-up holds it high at reset (needed for download mode) |
| 9 | 8 | BOOT_N | BOOT button | Strapping pin: 10 k pull-up; low at reset = download mode |
| 10 | 10 | FAN_EN_MCU | Fan request | 1 k into the FAN_EN net |
| 18 | 13 | USB_DN | USB D- | ESD array U5 |
| 19 | 14 | USB_DP | USB D+ | ESD array U5 |
| 20 | 11 | CART_IN | Cartridge present (low) | 1 k from the CART net |
| 21 | 12 | PWM_OUT | Fan PWM (cable pin 6) | 470 Ω series. **Was GPIO6 in the architecture** |
| EN | 2 | ESP_EN | Reset | 10 k pull-up, 1 µF (about 10 ms delay), RESET button |

Why GPIO6 and GPIO21 swap: GPIO21 is the chip's UART0 transmit pin. The boot ROM prints its messages on it, and
a chip with no program (as it comes from JLC) keeps rebooting and printing, idling high between messages
[recalled]. On CHG_CE that would hold charging off whenever the chip is erased or resetting, against the
architecture's rule that the charger then runs under hardware control. On the fan's PWM wire the same toggling
is harmless: at that moment FAN_EN is low, the battery rail to the power board is off and the boost converter
is off, so neither fan module has power (section 3.11 for the MCF8316A). The firmware attaches the LEDC output
to GPIO21 and never starts Serial0 (logs go to the USB port).

All 15 usable GPIOs of the module are used (GPIO 0-10 and 18-21).

### 3.2 USB-C socket, protection and charger

| Ref | Part | LCSC | Why |
|---|---|---|---|
| J4 | HRO TYPE-C-31-M-12, 16-pin USB 2.0 receptacle, on the underside at the +y edge, mouth at y +41.10 [IF B7] | C165948 [R2 recalled] | Carries D+ and D- for flashing; the shared project footprint has its 3D envelope |
| R8, R9 | 5.1 kΩ 1 % 0603 on CC1 and CC2 to GND | C23186 [recalled] | Any USB-C charger then switches on 5 V |
| D20 | SMAJ22A unidirectional TVS, 22 V stand-off, 400 W, SMA | C353464 [web, 27 Nov] (second: C5294341, C148220) | 20 V or more stand-off [arch 5.12]: a faulty 20 V source does not burn it; the charger input survives 28 V [DS-recalled] |
| U5 | ST USBLC6-2SC6, 2-line ESD array, SOT-23-6 | C7519 [recalled] | D+ and D- protection. **Its VBUS reference pin goes to +3V3, not to VBUS**: its internal clamp is about 6 V [DS-recalled] and would burn on a faulty 20 V source |
| U2 | TI BQ24075RGTR, linear charger with power path, VQFN-16 3 × 3, **top side** at (24.6, 13.2) | C15464 [P03 web] | As the architecture: hardware temperature window, safety timer, input current limit, power path. Its exposed pad has 4 board vias (0.3 mm) into the ground plane |

**No ferrite bead on VBUS** (electronics.md B2.1 listed one): the charger input needs up to 1.3 A through it,
and a bead of unknown rating is a risk; the 1 µF input capacitor and the TVS do the job.

**Revision B2 change:** the architecture's switched second ISET resistor (R13 with the transistor Q9 and its
pull-down R14, driven from LED-driver port P1_4) is gone. It could not be placed next to the charger's ISET pin
without boxing in the TMR and IN pins (the battery header's + pin sits 3 mm away), and it is not needed: the
same two charge rates come from the input limit that the board already switches. Low (the default, and on a
computer's port) = USB500 = about 0.41 A into the cell; high = 1.29 A input = the full 0.89 A set by R12.

**Charger settings** (BQ24075 constants [DS-recalled]: ISET 890 A·Ω, ILIM 1550 A·Ω, TMR 48 s/kΩ, TS current
75 µA, TS window 0.30-2.10 V; K08's audit agreed with these values) {calc 1}:

| Setting | Part | Value | Result |
|---|---|---|---|
| Charge current set point | R12 = 1.0 kΩ (basic part) | 890 / 1000 | **0.89 A**, reached only with the wall-charger input limit (ILIM_HI on), which the firmware allows only with the cell below 36 C |
| Input limit, default | EN2 = 0, EN1 = 1 (pull-down R18 on EN2, pull-up R19 on EN1) | USB500 | **0.5 A**: a laptop port is never overloaded. The cell then gets what the board leaves: **about 0.41 A** (the "half rate") |
| Input limit, wall charger | ILIM_HI = 1 sets EN2 = 1 and, through the inverter Q10, EN1 = 0; R15 = 1.2 kΩ | 1550 / 1200 | **1.29 A** (enough for 0.89 A of charge plus the board; the architecture asked 1.5 A, which is not needed) |
| Safety timer | R16 = 68 kΩ | 48 s/kΩ × 68 | precharge 54 min, fast charge **9.1 h** (rev A had 56 k and 7.5 h, too short for a 3 Ah cell charged at about 0.4 A, which takes about 7.5-8 h; the charger also slows its timer while the input limit holds the current down [DS-recalled]) |
| Temperature window | TH1, 10 kΩ NTC, B 3950, 0603, under the pack on the gap pad | 75 µA × R | charging allowed from **3.5 C to 47 C** in hardware; the firmware narrows it to 5-43 C with the cell probe |
| Charge enable | CE from GPIO6, R17 100 kΩ pull-down | - | charging runs when the controller is erased or in reset |
| System off | SYSOFF to GND | - | no ship mode in P1 (the battery plug is pulled for storage); the pin has an internal pull-up [DS-recalled], so it must not be left open |
| Status | PGOOD to GPIO5, CHG to the LED driver's input P0_6, 100 kΩ pull-ups R20, R21 | - | "USB present" and "charging" |

TH1 is the Fenghua CMFA103F3950HANT (0603, 10 kΩ 1 %, B25/50 3950 K, -40 to 125 C; LCSC C47118797 [web,
27 Nov]). The B value sets the window: B 3380 would give 0.2-51 C, B 4250 4.9-45.5 C. **Order a B 3950 part**
(the cell's charge limit is 45 or 50 C depending on the HG2 sheet [R2]).

Heat while charging (fan off): 1.25 W at 0.89 A with the cell at 3.6 V, up to 1.8 W at 3.0 V; about 0.6 W at 0.41 A
{calc 11b}. The charger's thermal regulation reduces the current if its junction reaches about 125 C
[DS-recalled]. It sits on the top side at the +x edge, away from the pack's middle, over the solid ground plane
with thermal vias under its pad.

### 3.3 Battery connection and reverse-polarity protection

| Ref | Part | LCSC | Why |
|---|---|---|---|
| J1 | Kangnex WJ15EDGRC-3.81-02P-14-00A, 2-way **right-angle** pluggable screw-terminal header, 3.81 mm (Phoenix MC 1,5/2-G-3.81 pattern), 8 A, 300 V, on the underside, plug mating toward -x | C8387 [web, 27 Nov] (second: MAX MX15EDGRC-3.81-02P-GN01-Cu-A, C5188157) | 8 A rating for a 3.1 A load; 16 AWG fits the plug's 1.5 mm² clamp. The footprint is KiCad's Phoenix one with the holes opened to Ø1.5 mm so clone pins of up to 1.0 mm square fit [recalled clone pin sizes] |
| Plug | Kangnex WJ15EDGK-3.81-02P-14-00A, 2-way screw plug, 3.81 mm | C8466 [web], **BP-38**, bought separately with the boards | The founder screws the tinned pack leads into it, red into pin 1 (+) |
| F1 | Littelfuse 0466005.NRHF, 1206 very-fast thin-film fuse, 5 A, 32 V, 50 A breaking | C57525 [web, 27 Nov] (second: TLC F12F5, C2924993) | The V2 rule: 5 A |
| Q2 | TI CSD17581Q3AT, N-MOSFET 30 V, SON 3.3 × 3.3, in the negative lead, top side | C2866708 [web] (JLC extended) | About 5 mΩ at 3.0-3.7 V of gate drive (est.: its datasheet rates 3.2 mΩ at 4.5 V per KiCad's library text) |
| R1, R2 | 10 kΩ from BAT_RAW_P to Q2's gate, 1 MΩ gate to ground | basic | Gate drive 99 % of the cell voltage |

**How Q2 works.** Q2 sits between the pack's negative wire (J1 pin 2) and the board's ground, with its gate fed
from the pack's positive wire through 10 kΩ. With the pack the right way round, the gate sees the cell voltage
and Q2 conducts both ways (discharge and charge). With the pack reversed, the gate sees minus the cell voltage,
Q2 stays off, and its internal diode points the blocking way: no current flows anywhere on the board.

**Why right-angle, plug toward -x** (board_interfaces.md HB-2): a vertical header with its plug hanging down
stands 16-18 mm below the board (est.) and leaves no room for 16 AWG leads to turn up into it; a plug toward +x
would put its wire face 3 mm from the head's wall. With the plug toward -x the leads come from the pack's +x
end, run back under the plug, and turn up into its wire face from -x. The underside volume x +4 to +22.5,
y +11 to +21 is kept free of parts for that.

### 3.4 Battery-rail switch to the power board (Q1)

| Ref | Part | LCSC | Why |
|---|---|---|---|
| Q1 | TI CSD25402Q3A, P-MOSFET -20 V, SON 3.3 × 3.3, bottom side | C111356 [web, search-result title only] | About 9-11 mΩ at the 2.7-3.4 V of gate drive this board gives (est.) |
| Q8 | AO3400A, N-MOSFET, SOT-23 (JLC basic) | C20917 [recalled] | Pulls Q1's gate down when FAN_EN is high; threshold 1.45 V or less [DS-recalled], so 3.2 V on FAN_EN turns it fully on |

**Pin-out warning (checked by reasoning, not by datasheet).** KiCad's own `CSD25402Q3A` symbol puts the drain on
pins 1-3 and the source on the exposed pad. Every other single MOSFET in this SON-8 3.3 × 3.3 package in
KiCad's library (CSD17581Q3A, CSD16327Q3, DMP3013SFV) and the physics of a vertical power MOSFET (the drain is
the back of the die, soldered to the pad) say the opposite: **source on pins 1-3, gate on pin 4, drain on pins
5-8 and the pad.** This board uses the second pin-out, through the corrected project symbol
`e1_head:CSD25402Q3A_PadDrain`. The founder (or the second engineer) must confirm it against the pin drawing on
page 1 of TI's CSD25402Q3A datasheet before ordering. If it were wrong, the switch would still turn on and off,
but its internal diode would leak the battery into the cable while the fan is off; first power-on check 6
(VBAT_SW = 0 V with the fan off) catches that before any harm.

**Gate drive and soft start** {calc 7}: R5 100 kΩ gate to source, R6 10 kΩ to the driver Q8, C4 47 nF gate to
drain. The gate drive is 91 % of the cell voltage (-2.73 V at 3.0 V, -3.36 V at 3.7 V). C4 makes VBAT_SW rise
at about 4.8 V/ms (a 0.8 ms ramp), so the power board's input capacitors charge at about 0.5 A for 100 µF: far
below the pack protection's trip. Turn-off takes about 5 ms; the boost converter stops at the same moment (it
shares FAN_EN), so Q1 carries no current while it turns off. With the fan off, the gate resistors carry no
current at all. R7 10 kΩ bleeds VBAT_SW, so "off" reads 0 V on a meter.

### 3.5 The FAN_EN net: four hardware vetoes, and the bench jumper

FAN_EN runs to cable pin 5 and enables both Q1 here and the boost converter on the power board (each end has a
100 kΩ pull-down). The controller drives it through 1 kΩ (R33); any one of four transistors pulls it to ground,
whatever the firmware does:

| Veto | Transistor | Gate signal | Fails safe because |
|---|---|---|---|
| USB plugged in | Q5, 2N7002 (±20 V gate) | VBUS through R10 10 k / R11 22 k: 3.4 V at 5 V, 13.8 V with a 20 V fault | It needs no firmware and no charger: VBUS itself turns it on |
| No cartridge | Q3, AO3400A | CART: R35 100 k pull-up to +3V3 here; the Hall switch on the sensor tab pulls it low only when it sees a magnet | A missing tab, a broken wire or no magnet leaves CART high |
| Sensor supply off | Q6, AO3400A, driven by Q7 | Q7 senses +3V3_SW; when that rail is below about 1.5 V, R37 (100 k) turns Q6 on | **Added here.** An unpowered Hall switch may hold CART low through its own protection diode (it then reads "cartridge in"); this gate blocks the fan whenever the tab's supply is off |
| Controller not running | (pull-downs) | FAN_EN_MCU high-impedance when erased, in reset or in download mode | 100 kΩ at each board end |

Levels: the controller high gives 3.24 V on the net; against a veto transistor its pin supplies 3.3 mA {calc 9}.

**JP1 "BENCH ONLY"** (lead ruling 8.15: a debug build with USB working while the fan runs). JP1 is a 2-pin
2.54 mm header (C124375 [web, 27 Nov]) from Q5's gate to ground on the underside. A standard 2.54 mm shunt on it
removes the USB veto (VBUS then sees 10 kΩ to ground: 0.5 mA). Bench only: the shunt is stored off the board, and
it can only be fitted with the board lifted out of the head. The firmware's debug build holds charging off (CE
high) while the fan runs.

### 3.6 3.3 V supply: TI TPS63001 buck-boost (U3)

| Ref | Part | LCSC | Why |
|---|---|---|---|
| U3 | TPS63001DRCR, fixed 3.3 V buck-boost, VSON-10 3 × 3, bottom side | C28060 [web] | Holds 3.3 V from 1.8 to 5.5 V in [DS-recalled]: the whole cell range (3.0-4.2 V) and USB (VSYS up to about 5 V). Symbol and footprint in KiCad's library (footprint copied with 0.3 mm vias; the 3D model is an envelope made here) |
| L1 | Sunlord SWPA4030S2R2NT, 2.2 µH shielded, 4 × 4 × 3 mm, 2.95 A rated, about 30 mΩ (listing) | C279948 [web, 27 Nov] (second: SWPA4030S2R2MT, C36409) | The datasheet's recommended value [DS-recalled]; well above the 1.7 A switch limit |
| C9, C11, C12 | 10 µF 25 V 0805 in; 2 × 22 µF 25 V 0805 out | C15850, C45783 [recalled] | Output about 20 µF after the DC-bias loss at 3.3 V (est.) {calc 11c} |
| R23, R24 | R23 0 Ω from FB to VOUT; R24 position (FB to GND) not fitted | C21189 [recalled] | Second source: a TPS63000 (adjustable, C24966 [web]) fits the same pads with 1 MΩ in R23 and 180 kΩ in R24 (3.28 V) |
| R22, C10 | 10 Ω + 100 nF on VINA | basic | Keeps switching noise off the control supply |

EN and PS/SYNC are tied to the input (always on, power-save mode at light load). Load: about 80 mA typical,
about 430 mA peak if the radio transmits (est.); the converter gives about 0.8 A in boost mode [DS-recalled]:
over 40 % margin {calc 12}. Inductor ripple 0.08-0.13 A in boost mode {calc 11c}.

### 3.7 Switched sensor supply +3V3_SW and the I²C isolator

| Ref | Part | Use |
|---|---|---|
| Q4 | AO3401A P-MOSFET, SOT-23 (C15127 [recalled], JLC basic) | +3V3 to +3V3_SW (cable pin 12: Hall tab, INA219, LM75B, ADS1115, tach pull-up, I²C pull-ups). Gate R40 100 k up, R41 10 k to driver Q11, C21 47 nF gate to drain: 0.7 ms ramp, 47 mA into 10 µF {calc 8} |
| Q11 | AO3400A | Driven by the LED driver's P1_3 (V3SW_EN), R42 100 k pull-down |
| Q12, Q13 | 2N7002, SOT-23 (C8545 [recalled], JLC basic) | The two-transistor I²C isolator: gates on +3V3_SW, sources on the cable side, drains on the controller side. With +3V3_SW off, unpowered chips on the power board cannot pull the controller's bus low. A controller-driven low reaches the cable side at about 0.11-0.13 V for any 2N7002 threshold up to 2.5 V {calc 14} |
| R31, R32, R44, R45 | 4.7 kΩ pull-ups on both sides (controller side to +3V3, cable side to +3V3_SW) | Rise times about 160 ns (controller side) and about 440 ns (cable side, with the MCF8316A): **run the bus at 100 kHz** {calc 10, 14} |

### 3.8 LED driver and light ring

| Ref | Part | LCSC | Why |
|---|---|---|---|
| U4 | Awinic AW9523BTQR, 16-port I²C LED driver and GPIO expander, TQFN-24 4 × 4, address 0x58 (AD0 = AD1 = GND), top side | C148077 [web] | 16 ports with a constant-current LED mode, 256 steps [DS-recalled]; symbol and footprint in KiCad's library |
| D1-D18 | 0603 LEDs, top side, r 39.5: 12 white (KT-0603W), 3 amber (Everlight 19-217/Y5C, 591 nm), 3 red (KT-0603R) | C2290, C72038, C2286 [recalled, JLC basic] | Cheap basic parts |
| R101-R118 | 33 Ω ballast on each white LED, 68 Ω on each amber and red | basic 0603 | Shares a white channel's current between its 4 LEDs and limits the current if a port powers up as a plain output |

**Ports:**

| Port (pin) | Net | Mode | Port (pin) | Net | Mode |
|---|---|---|---|---|---|
| P0_0 (5) | LED_W_F white, front segment | LED | P1_0 (1) | LED_R_F red, front | LED |
| P0_1 (6) | LED_W_R white, right segment | LED | P1_1 (2) | LED_R_R red, right | LED |
| P0_2 (7) | LED_W_L white, left segment | LED | P1_2 (3) | LED_R_L red, left | LED |
| P0_3 (8) | LED_A_F amber, front | LED | P1_3 (4) | V3SW_EN (+3V3_SW on) | GPIO out |
| P0_4 (10) | LED_A_R amber, right | LED | P1_4 (14) | not connected (rev B2) | out, low |
| P0_5 (11) | LED_A_L amber, left | LED | P1_5 (15) | ILIM_HI (1.29 A input) | GPIO out |
| P0_6 (12) | CHG_N (charger status, low = charging) | GPIO in | P1_6, P1_7 | not connected | out, low |
| P0_7 (13) | not connected | out, low | INTN (22) | not connected | - |

Segments seen from above, angles counter-clockwise from +x: front F centred at 270 degrees (-y, toward the
cook), right R at 30 degrees, left L at 150 degrees, the dividers at 90 (over the USB-C), 210 and 330 degrees. In
each segment, from its clockwise end: **white -49, amber -41, white -17, white +17, red +41, white +49 degrees**
from its centre (`reports/led_table.csv`). The outer whites moved from ±52 to ±49 to clear the USB-C's shell
legs; the inner whites from ±16 to ±17 to keep D16's ballast out of the antenna keep-out. The gap in the middle
of each segment is the room the screw holes need (the holes are 30 degrees from a segment's centre); the
frosted acrylic spreads the light over it.

**Current and brightness** {calc 11}. ISEL = 1/2 gives 18.5 mA full scale per port [DS-recalled: 37 mA × 1/2].
A white channel (4 LEDs) at 10 mA (DIM 138) is 2.5 mA per LED; amber and red at 2.5 mA (DIM 35). All 18 on:
45 mA, 150 mW. The supply is the regulated 3.3 V, so the ring looks the same from a full cell to an empty one.

**Headroom (risk R-17 of the architecture).** A white LED needs about 2.6-3.0 V at 2.5 mA (est.); with 33 Ω of
ballast, 0.22-0.62 V is left for the driver's current sink. The AW9523B's minimum headroom is not known here. If
it needs more than is left, the white LED runs at a lower current than set (the sink saturates): dimmer, never
damaged. The firmware has a per-channel trim. At 70 C the LEDs give about 10 % (white) to 30 % (red, amber) less
light (est.); the trim covers that too.

**Power-up default (unconfirmed, so the hardware is safe for every case).** Whether the AW9523B's ports start as
inputs, outputs low or outputs high is not confirmed here. Every port is wired so that each of the three is safe:
- LED ports: as plain outputs driven low, the ballast resistors limit an amber or red LED to about 13 mA and a
  white channel to about 9 mA (LED ratings 20 mA or more); as inputs or outputs high, the LEDs are off;
- V3SW_EN and ILIM_HI drive transistor gates with 100 kΩ pull-downs: low or floating gives the safe state
  (sensor supply off, 0.5 A input, about 0.41 A charge); high gives 1.29 A input and 0.89 A charge, both within
  the cell's and the charger's ratings (and the charger's input-voltage regulation protects a weak port
  [DS-recalled]);
- CHG_N is on a P0 port, which is open-drain by default [DS-recalled], so it cannot fight the charger's
  open-drain output.

The firmware sets everything at start-up (section 7).

### 3.9 Buttons

| Ref | Part | LCSC | Use |
|---|---|---|---|
| SW1 | XKB TS-1187A-B-A-B, 5.1 × 5.1 × 1.5 mm SMD tactile | C318884 [R2 recalled] | User button, board centre (top), under the button cap's post |
| SW2 | same | same | BOOT (GPIO9), top at (-8.6, +29.6), pressed with a pen tip with the top cap off |
| SW3 | same | same | RESET (EN), top at (0, +29.6) |

**Temperature rating of the switch: read it on the day** (section 3.12). If its datasheet says +70 C, the gas
case sits on its limit: choose a +85 C class 5.1 × 5.1 mm SMD tactile switch of the same footprint from JLC's
list instead.

### 3.10 Probes, cable header, test points

| Ref | Part | LCSC | Use |
|---|---|---|---|
| J2 | JST B12B-XH-A(LF)(SN), 12-way XH, 2.5 mm, vertical, through-hole, underside; pin 1 at (+13.75, +25.0), pins every 2.5 mm toward -x | C158027 [web, 27 Nov] | Cable BP-35 to the power board |
| J3 | JST B2B-XH-A(LF)(SN), 2-way XH, vertical, through-hole, underside; pin 1 at (-28.0, -17.0) | C158012 [recalled] | Cell probe BP-04 |
| TP1-TP6, TP11-TP14, TP20 | Eleven Ø1.5 mm test pads on the top side: GND (TP1, TP2, TP20), BAT_P (TP3, beside the charger), VSYS (TP4), +3V3 (TP5), VBUS (TP6), CHG_CE (TP11), PGOOD (TP12), CHG (TP13), TS (TP14); not ordered as parts | - | Every rail and the charger's signals (README section 6), reachable with the top cap off. Rev B2 removed the I²C, USB, reset, cell-voltage and enable pads (each was a long extra branch on a board that could not otherwise be routed); EN and BOOT are probed on the RESET and BOOT switch pads, the cable-side I²C on J2's pins |

The through-hole pins of J1, J2, J3 and JP1 show on the top side, each labelled on the silkscreen; they are the
test points for BAT_RAW_P/N, VBAT_SW, FAN_EN, FAN_PWM, FAN_TACH, NTC_EXH, CART, the cable-side I²C, +3V3_SW and
NTC_CELL.

### 3.11 The power board's fan driver (TI MCF8316A) against this board's wires (lead's note, 27 November)

The MCF8316A sits on the power board [R3 3.4]. This board does not touch it directly; it reaches it through
four cable wires that were designed for the bought blower. Each was checked {calc 14}:

| Wire (cable pin) | What this board does | What the MCF8316A needs | Result |
|---|---|---|---|
| **FAN_EN** (5) | Enables Q1 (battery rail) here and the boost on the power board; four hardware vetoes; 100 kΩ pull-downs at both ends | Its supply VM comes from the 12 V rail, which exists only while FAN_EN is high | **Suits.** Every veto (USB, cartridge, sensor supply, controller not running) cuts the MCF8316A's supply as it cut the blower's |
| **FAN_PWM** (6) | GPIO21, 3.3 V push-pull through 470 Ω | The SPEED pin accepts a PWM duty (about 0.3-95 kHz, logic high above about 1.5-2.2 V [DS-recalled, UNCONFIRMED]); R3 sets the speed over I²C and holds SPEED low with a pull-down, with a 0 Ω option to FAN_PWM | **Suits** (25 kHz, 3.3 V levels). One caution for the power board: GPIO21 idles high while the boot ROM prints (always, with an erased chip). VM is 0 V then, so the motor cannot turn, but an unpowered SPEED pin fed through only 470 Ω could take up to 5.7 mA; **fit 10 kΩ, not 0 Ω, in the power board's option position** (0.26 mA) |
| **FAN_TACH** (7) | 1 kΩ + 1 nF to GPIO7; the pull-up (10 kΩ to +3V3_SW) is on the power board | FG is an open-drain output [DS-recalled; R3: "to be confirmed"] | **Suits:** wired-OR with the blower's tach buffer, only one module connected. Rise time constant 11 µs against a half-period of 334 µs or more at the chip's 1.5 kHz electrical limit (12,850 rpm, 7 pole pairs); the firmware's 100 µs debounce stays valid if FG gives at most one pulse per electrical cycle (FG divider set to 1 or more) |
| **SDA, SCL** (10, 11) | The cable side of the isolator Q12/Q13, 4.7 kΩ pull-ups to +3V3_SW, live whenever +3V3_SW is on | 3.3 V open-drain I²C; default 7-bit address **0x01** [DS-recalled, R3; UNCONFIRMED], changeable in its EEPROM | **No address clash:** 0x01 against AW9523B 0x58 (this board), INA219 0x40, LM75B 0x48, ADS1115 0x49 (power board). With the MCF8316A the cable side carries about 110 pF: 440 ns rise with 4.7 kΩ, within standard mode (1,000 ns) but not fast mode (300 ns): **the firmware runs the bus at 100 kHz.** 0x01 is in I²C's reserved block, so a generic bus scanner may skip it; the firmware addresses it directly |

Two things only the power board can settle, written into the issues for the lead:
- **The MCF8316A is unpowered whenever the fan is off, but the cable-side I²C bus is live** (the exhaust ADC and
  the board thermometer are read in sleep for the hot-lid guardian). If the unpowered chip's SDA/SCL pins
  clamp to its own internal supply, it would hold the bus low with the fan off. Its logic pins are believed to be
  rated to 6 V independent of its supply [DS-recalled], which suggests they do not clamp; this must be read in
  the datasheet. If they do, the power board needs its own isolator for the chip, gated by the chip's 3.3 V
  regulator output. Nothing on this board changes either way.
- **The MCF8316A's sleep mode:** with SPEED held low, the chip may enter sleep and stop answering I²C, depending
  on its EEPROM setting [recalled]; the firmware job sets the "standby" behaviour so I²C stays alive while the
  fan is commanded.

### 3.12 Gas: the inside of the grip head at up to 70 C (lead's working figure, 27 November)

Each part's rated ambient against 70 C plus its own heating at the 8 W fan cap {calc 15}:

| Part | Temperature (est.) | Rating | Margin |
|---|---|---|---|
| U1 ESP32-C3-WROOM-02-N4 module | 75 C | 85 C [DS-recalled] | 10 K (the -H4 variant: 30 K) |
| U2 BQ24075 charger (never charges above 47 C; passes USB system current only) | 77 C | 85 C ambient [DS-recalled] | 8 K |
| U3 TPS63001 buck-boost | 73 C | 85 C [DS-recalled] | 12 K |
| U4 AW9523B LED driver | 71 C | 85 C [DS-recalled] | 14 K |
| LEDs (KENTO 0603, Everlight 19-217) | 71 C | 85 C [recalled] | 14 K; light output about 10-30 % lower (est.) |
| X5R capacitors | 70 C | 85 C [recalled] | 15 K (X7R parts 125 C) |
| J2, J3 JST XH (rating includes the contacts' own heating) | 77-78 C at 1.4-1.55 A per contact | 85 C [JST, recalled] | 7 K |
| J4 USB-C socket (no current while hot: the fan is blocked with USB in) | 70 C | 85 C [recalled] | 15 K |
| J1 Kangnex terminal | about 80 C | 105 C [recalled] | 25 K |
| F1 fuse | about 80 C | 125 C, **re-rated to about 90 % at 70 C** [DS-recalled] | at the 8 W cap it carries 2.8-3.1 A against 3.4 A continuous (75 % of the re-rated 4.5 A) |
| Q1, Q2 (junction 150 C), small MOSFETs, resistors, L1, TH1, U5, D20 | 70-80 C | 125-155 C | 45 K or more |
| **SW1-SW3 tactile switches** | 70 C | **UNCONFIRMED: -20 to +70 C or -25 to +85 C class** | 0 to 15 K: read the XKB datasheet on the day; if +70 C, choose a +85 C class switch with the same 5.1 × 5.1 mm footprint |

**So the board is an 85 C board with about 10 K of margin at 70 C** (limits: the module, the charger, the
converter, the LED driver, the LEDs and the XH contacts), apart from the switches to be checked.

**The fan power on gas is limited by this board's battery path, not by its temperature** {calc 15}. R3 puts
gas High at 10.2 W (clean filter) and 13.7 W (filter due) at the wire, against the architecture's 8 W cap. From a
3.3 V cell that is 3.6 A and 4.8 A. At 70 C, F1 (5 A, re-rated about 4.5 A) should carry 3.4 A or less
continuously: 3.6 A is just over, 4.8 A well over; at 4.8 A the XH cable contacts (2.4 A each) would also pass
their 85 C rating. **This board supports the 8 W cap (2.8-3.1 A) on gas; a higher cap needs a 7 A class fuse and
a cable with more wires for VBAT_SW and GND (a lead decision with the battery budget, R3 issue 2).**

**Warm head before charging (USB plugged in after a gas cook)** {calc 16}: two independent checks block
charging while the head is warm, and charging then starts by itself when it has cooled:
- the charger's own temperature input reads the board thermistor TH1 under the pack: at 70 C TS is 0.13 V,
  below the 0.30 V hot limit: **charging suspended in hardware, no firmware involved**, until TH1 is below 47 C;
- the firmware reads the cell probe: at 70 C NTC_CELL is 0.49 V, well inside the ADC range (14 mV/K of
  resolution), clearly apart from a shorted probe (0 V) and an open one (3.3 V); above 43 C it holds CE high and
  shows "waiting to charge".
- Meanwhile the board runs from USB through the charger's power path, and the fan stays blocked (USB veto).
- Charging itself warms the board: about 1.25 W in the charger at 0.89 A. TH1 is about 31 mm from the charger, so
  it reads a few kelvin above the cell (est. 5-8 K at 0.89 A). The firmware's half rate above 36 C keeps the hardware
  limit from cutting in during a normal charge.

---

## 4. Calculations (summary; all in `head_calcs.out`)

| Quantity | Value |
|---|---|
| Series path, battery plug to cable pins 1-2 {calc 5} | **32 mΩ with typical datasheet values, 40 mΩ with the conservative estimates used in the script** (J1 and its plug 6, F1 12, Q2 5, Q1 11, copper 5.2 as laid out {calc 6b}). Architecture limit 35, target 22: **the limit is met only at typical values**; the 22 needs a sub-5 mΩ P-MOSFET at 2.7 V of gate drive and an 8 mΩ fuse, neither confirmed in JLC's library. First power-on check 9 measures it |
| Heat in the board path {calc 13} | 0.18 W at Medium, 0.35 W at Medium with the filter due, 0.38 W at High (40 mΩ case); plus the cell's own 0.16-0.33 W and 0.11-0.18 W of electronics |
| Battery-path copper {calc 6} | 3.1 A needs 1.42 mm for a 10 K rise (IPC-2221, 1 oz outer); 5 A needs 2.8 mm. **Chosen: copper areas 2.4-4.7 mm wide** for BAT_RAW_P, BAT_P, VBAT_SW and BAT_RAW_N; the return through the solid ground plane In1 and both outer ground pours; 5.2 mΩ of copper in all |
| Charger {calc 1} | about 0.41 / 0.89 A charge (USB500 / wall-charger input limit), timers 54 min / 9.1 h, TS window 3.5-47 C, 1.25 W at 0.89 A and 3.6 V |
| Exhaust divider (47 k) {calc 2} | 2.43 V at 19 C (top of the ADC range), 0.86 V at 72 C, 0.62 V at 85 C, 0.13 V at 150 C |
| Cell divider (100 k) {calc 2, 16} | 2.38 V at 5 C, 1.06 V at 43 C, 0.66 V at 60 C, 0.49 V at 70 C |
| Cell voltage divider {calc 4} | 1.50-2.10 V for 3.0-4.2 V; 15-21 µA |
| Q1 soft start {calc 7} | 0.8 ms ramp, 0.5 A into 100 µF; gate drive -2.73 V at 3.0 V |
| +3V3_SW soft start {calc 8} | 0.7 ms ramp, 47 mA into 10 µF |
| FAN_EN high {calc 9} | 3.24 V |
| I²C {calc 10, 14} | 160 ns controller side, about 440 ns cable side with the MCF8316A: 100 kHz |
| LEDs {calc 11} | 2.5 mA each, 45 mA all on; 0.22-0.62 V of driver headroom on the white LEDs |
| 3.3 V load {calc 12} | 80 mA typical, 430 mA peak; converter rated about 0.8 A in boost mode |
| Gas, 70 C {calc 15} | every part 85 C or more except the switches (to read); fan power limited to the 8 W cap by F1 and the XH contacts |

**Exhaust reading error from the cable's ground** {calc 3}. The fan's 2-3 A return through the cable's two
ground wires (about 16 mΩ, est.) lifts the power board's ground by 35-51 mV against the head's. Read at the head
(GPIO0), the exhaust probe then reads low: a true 150 C reads about 135-139 C. The power board (revision B) now
reads the exhaust probe itself with an ADS1115 against its local ground, which removes the error; the head's
GPIO0 reading stays as a cross-check and for the time the power board's ADC is unpowered. The firmware uses the
power board's reading for the fire stop. The cell probe is grounded on this board and has no such error.

---

## 5. Connectors: pin-outs against the mating parts

| Connector | Pin: signal | Mating part and the source of its pin order | Wrong-way-round case |
|---|---|---|---|
| J1 battery | 1: BAT+ (red); 2: BAT- (black) | BP-03 pack, bare 16 AWG leads, red + and black - [R2: colours UNCONFIRMED]; screwed into the BP-38 plug (Kangnex WJ15EDGK-3.81-02P) by the founder, red into the screw at pin 1, marked "+" on the silkscreen | Reversed: Q2 blocks, no current. **Meter the pack's leads before screwing them in** |
| J2 cable | 1, 2: VBAT_SW; 3, 4: GND; 5: FAN_EN; 6: FAN_PWM; 7: FAN_TACH; 8: NTC_EXH; 9: CART; 10: SDA (cable side); 11: SCL (cable side); 12: +3V3_SW | BP-35, 12-way XH (XHP-12 housings) straight through, pin 1 to pin 1; order fixed by the architecture's cable table 5.3, which the power board uses too | The XH housing is keyed and cannot go in backwards. A cable wired pin 1 to pin 12 would put VBAT_SW on the power board's +3V3_SW pin: **check pin 1 to pin 1 with a meter before plugging** [R2]. Pin 1 is marked on both sides of this board |
| J3 cell probe | 1: NTC_CELL; 2: GND | BP-04 100K B3950 probe, 2-pin XH-type plug, no polarity [R2] | Either way round works (a thermistor has no polarity) |
| J4 USB-C | VBUS, GND, CC1/CC2 (5.1 k each to GND), D+ and D- (both rows joined), SBU open, shell to GND | Any USB-C charger; a USB 2.0 data cable (BP-25) for flashing | USB-C plugs either way round by design |
| JP1 bench jumper | 1: USB_GATE; 2: GND | A standard 2.54 mm shunt, bench only | Either way round |

---

## 6. What happens in each fault

| Fault | What happens | Firmware's part |
|---|---|---|
| **Battery wires reversed** (USB not plugged) | Q2's gate sees a negative voltage: off; its diode blocks. Nothing on the board receives power. No heat | - |
| Battery reversed **and** USB plugged (a double fault) | The charger lifts BAT_P a little, which can turn Q2 partly on; the reversed cell then holds Q2 in its linear region at about 5 V across it, carrying the charger's precharge current (about 50 mA): about 0.25 W in Q2, until the charger's 54 min precharge timer stops (est.) | The controller sees BATSENSE near 0.5 V with USB present: holds CE high (charging off), which removes the current, and shows all red |
| Battery missing, USB plugged | The charger powers the system from USB alone; the board runs and can be flashed | Shows "no battery" if the cell voltage stays near 4.2 V with no charge current |
| **Fan lead shorted** (blower lead, or a motor phase of Module W) | Blower: the boost's current limit (about 6 A at the cell, est.) and the power board's fuse act; Module W: the MCF8316A's own over-current protection stops the bridge and reports a fault [DS-recalled]. On this board F1 (5 A) opens in seconds to minutes if a large current lasts; the cable carries 3 A per ground wire at most | INA219 sees the fault (and the MCF8316A's fault register): FAN_EN low within milliseconds; Q1 and the boost turn off; stall logic latches after three retries |
| VBAT_SW shorted in the cable or the neck | Only possible while the fan runs (Q1 is off otherwise). The pack protection (15 A) or F1 (5 A) opens | Stall detection latches a fault |
| **A probe unplugged** | Its ADC input is pulled to 3.3 V, above the ADC's 2.45 V range | Cell probe: NTC_CELL fault at once (no fan, no charge); exhaust probe: "probe open" after 2 min of running (architecture 5.6), or at once from the power board's ADC |
| Board thermistor TH1 open | The charger's TS pin rises above 2.1 V: "too cold": charging stops in hardware | Shows "waiting to charge" |
| **USB plugged while the fan runs** | Q5 pulls FAN_EN low within microseconds: Q1 and the boost turn off; the fan stops (both modules) | PGOOD low: shows charging |
| **Cell at its low-voltage cut-off** | Above the protection's trip (about 2.5-2.8 V [recalled]) the 3.3 V rail still holds (the converter runs down to 1.8 V); Q1's gate drive at 3.0 V is -2.73 V. At the trip the pack disconnects: the board goes dark | User speeds stop at 3.10 V and run-on at 3.00 V, before the protection acts [arch 5.10] |
| **Head warm (about 70 C) when USB is plugged in** | TS below 0.30 V: charging suspended in hardware; the board runs from USB; fan blocked by the USB veto | NTC_CELL above 43 C: CE high, "waiting to charge"; charging starts by itself below 43 C (and TH1 below 47 C) |
| Cartridge removed while running | CART goes high: Q3 pulls FAN_EN low | One amber segment |
| Sensor tab unpowered or its wire broken | CART high (pull-up) or, if the Hall switch's diode clamps it, Q6 (sensor supply off) blocks the fan | "No cartridge" |
| Controller erased, in reset, or held in download mode | FAN_EN held low by the pull-downs; charging runs at about 0.41 A under hardware control (CE low, USB500) | - |
| Power board unplugged | CART floats high: fan blocked; VBAT_SW stays off | "No cartridge" |
| I²C bus held low by a dead power-board chip | Turning +3V3_SW off isolates the cable side; the LED driver keeps working | Retries, then switches +3V3_SW off and on |
| A 20 V USB source | The charger blocks above about 6.6 V [DS-recalled]; the TVS (22 V stand-off) does not conduct; Q5's gate sees 13.8 V (rated 20 V); the ESD array is referenced to +3V3 | - |
| JP1 shunt left on by mistake | The USB veto is gone: the fan can run with USB in | The firmware's normal build still refuses to start the fan with PGOOD low; the README says never to fit it for cooking |

---

## 7. What the firmware must do with this board (for the firmware job)

1. Pin map of section 3.1, including the GPIO6 / GPIO21 swap. Attach LEDC to GPIO21; never start Serial0.
2. AW9523B at 0x58 [DS-recalled register map, UNCONFIRMED]: soft reset (0x7F = 0x00); check the ID (0x10 = 0x23);
   GCR 0x11: keep P0 open-drain (bit 4 = 0), ISEL = 1/2 (bits 1:0 = 0b10); LED mode on P0_0-P0_5 and P1_0-P1_2
   (0x12 = 0xC0, 0x13 = 0xF8: 0 = LED mode); P0_6 input, P0_7 and P1_3-P1_7 outputs (0x04 = 0x40, 0x05 = 0x00);
   outputs: 0x02 = 0x00, 0x03 = V3SW_EN (bit 3), ILIM_HI (bit 5); bit 4 (P1_4) unused. DIM registers follow the
   package pins: P1_0-P1_3 at 0x20-0x23, P0_0-P0_7 at 0x24-0x2B, P1_4-P1_7 at 0x2C-0x2F.
3. Turn +3V3_SW on and wait 5 ms before reading CART or raising FAN_EN (Q6 blocks the fan until the rail is up
   anyway).
4. ILIM_HI (port P1_5) only after 2 s with no USB data host (a wall charger) **and** with the cell below 36 C
   (fold-back to USB500 above 38 C): it is now both the input limit and the full-rate switch. Port P1_4 is
   unused (rev B2: no ISET_HI).
5. **I²C at 100 kHz** (cable side about 440 ns rise). MCF8316A at 0x01 [UNCONFIRMED], addressed directly.
6. Exhaust reading: the power board's ADS1115 for the fire stop; GPIO0 as a cross-check.
7. Debounce the tach input (ignore edges closer than 100 µs); with Module W, set the MCF8316A's FG output to at
   most one pulse per electrical cycle.
8. Probe thresholds: 100K B3950 with the pull-ups of section 3.1. A cell probe reading between 0.25 and 0.7 V is
   a hot cell (50-80 C), not a fault.
9. Debug build with JP1 fitted (bench): CE held high while the fan runs.

---

## 8. Changes against the architecture (for the lead)

| # | Architecture | This board | Why |
|---|---|---|---|
| 1 | ESP32-C3-MINI-1-N4 on the top side, antenna edge at -y | ESP32-C3-WROOM-02-N4 on the underside, antenna at the -y edge | MINI-1 not in KiCad's library (hand-drawn LGA footprint risk); a 3.2 mm module does not fit under the top cap |
| 2 | GPIO6 FAN_PWM, GPIO21 CHG_CE | GPIO21 FAN_PWM, GPIO6 CHG_CE | UART0's boot output on GPIO21 would hold charging off while the chip is erased |
| 3 | 15 LEDs (3 white per segment) at r 40.5 | 18 LEDs (4 white) at r 39.5 | Even light around the screw holes; copper clearance to the edge |
| 4 | 4 holes at r 37 (angles not set) | 60, 120, 240, 300 degrees (as INTERFACES) | Clear of the lead-bend zone, the USB-C and the LEDs |
| 5 | Input limit 1.5 A | 1.29 A | Enough for 0.89 A of charge; less stress on a weak charger |
| 6 | FAN_EN vetoes: MCU, USB, cartridge | plus "+3V3_SW off" (Q6, Q7) | An unpowered Hall switch can read as "cartridge in" |
| 7 | AW9523B ports: 9 LEDs, ISET2, +3V3_SW, CHG, EN1, EN2 | EN1 and EN2 from one port through an inverter (Q10); no ISET2 port (16) | One port; the default (port low) is the safe 0.5 A input |
| 8 | VBUS ferrite bead | none | A bead's rating at 1.3 A is not confirmed |
| 9 | USBLC6 (VBUS pin to VBUS) | VBUS pin to +3V3 | A 20 V fault would burn it |
| 10 | Series path target 22 mΩ, limit 35 | 32-40 mΩ (est.) | Parts with lower resistance not confirmed in JLC's library |
| 11 | 2 layers (4 if needed) | 4 layers | The two-sided round board with the 22 mm pack strip did not route on 2 layers; 4 give the module, the converter and the 3 A ground return a solid reference |
| 12 | (none) | JP1 "BENCH ONLY" | Ruling 8.15's debug build: otherwise the hardware USB veto blocks the fan whenever USB is in |
| 13 | Safety timer about 7.5 h | 9.1 h | A 0.41 A charge of a 3 Ah cell takes about 7.5-8 h |
| 14 | 12-way header body inside y +14..+22 [IF B6] | pin row at y +25.0, body y +21.45..+27.40 | Pin tails must stay out from under the pressable button cap (board_interfaces.md HB-1) |
| 15 | Battery terminal "beside the pack, inside reach of the leads' bend zone" | right-angle header at x +31, plug toward -x; battery plugged before the board is lowered | board_interfaces.md HB-2; assembly steps 36 and 38 change |
| 16 | ISET 1.0 A with a switched second resistor, 0.5 A above 38 C | one fixed ISET resistor (0.89 A); the half rate (about 0.41 A) comes from the USB500 input limit | The switched resistor could not be placed beside the charger's pins (rev B2, section 3.2) |
| 17 | (none) | AW9523B port P1_4 unused; TP17 gone | follows from 16 |

---

## 9. Layout

(Filled in from the routed board: see below after the layout step.)

## 10. Release results

(Filled in after the release step.)
