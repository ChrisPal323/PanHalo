# M-E01 head board, revision 2: design note

Board of P1's grip head (design definition `docs/P1_architecture_r2.md` section 5.2, brief 10.7 and 10.8). It
carries the battery side and the user side; the fan's power stage is on the fan board M-E02. Started from the first
revision (`../_r1_head_board/`), whose circuit blocks are kept where nothing below says otherwise.

Sources in brackets: [def] design definition, [R8] [R10] research reports, [r1] first revision (web or recalled
there), [web] a search result of 28 November 2026, [DS] a datasheet value as recalled (not read here), (est.) an
estimate. **Every LCSC number, price and stock figure is UNCONFIRMED until opened on jlcpcb.com/parts (gate G4).**
Calculations: `head_calcs.py` -> `head_calcs.out` (numbers below are quoted from it).

## 1. In plain words

- The pack plugs in underneath, either by its JST PH plug (J1, the 3,000 mAh USE pack) or by two bare wires in a
  push-in terminal (J2, the Jauch pack or the bench supply). Each has its own 5 A fuse; a transistor in the
  negative lead (Q2) stops anything happening if a pack is connected the wrong way round. **One pack only.**
- USB-C (J4) charges the pack through a charger chip (U2) with its own temperature sensor at the pack (TH1), and
  flashes the controller. While USB is plugged in, the fan cannot run (hardware).
- A 3.3 V converter (U3) runs the controller (ESP32-C3-MINI-1, U1, under the board at the front), the light-ring
  driver (U4), the accelerometer (U6) and a switched 3.3 V (Q4) for the fan board's measuring chips.
- The controller asks for the fan with FAN_EN; a transistor (Q1) then connects the battery to the two wires of the
  fan board (push-in terminal J3). Three hardware vetoes hold it off.
- A six-wire PicoBlade cable (J5) carries 3.3 V, ground, the I2C bus (through an isolator), the speed command and
  the speed/fault pulses to the fan board.
- 18 small LEDs at the rim light the frosted ring; a button (SW1) sits under the cap; a buzzer (BZ1) under the board.
- Four layers, 1.0 mm, round 74.6 mm, parts on both faces; nothing on the top face over 1.1 mm except the button
  (1.5 mm); nothing under the board over the pack except two flat temperature sensors.

## 2. Changes against the design definition (each also in the report to the lead)

| No. | Definition says | Built | Why |
|---|---|---|---|
| C-1 | E1-J5 PicoBlade 53261-0671 side entry, x -13.0..-8.8 (provisional, FIT-32) | **53398-0671 vertical** (plug from below, LCSC C277393 [web]) at x 6.0..11.0 (copper), y -21.5..-35.0 | A 6-way PicoBlade is 13.45 mm long with its tabs; along y only \|x\| <= 10.2 has that depth, and module + side-entry socket + plug room + PH socket do not fit there; to the left of x -11 it is 1.2 mm too long. The vertical socket needs no plug room in plan; the cable leaves it downward and turns in the D-space (16.75 deep) to the front kidney slot's outer edge 1-7 mm nearer the centre (the slot spans y -21.75 to about -24.6 there; CAD INTERFACES B6) |
| C-2 | U1 x -6.0..10.6 | **x -10.9..5.7** (antenna end -10.9), y -35.1..-21.9 as defined | Room for J5 (C-1); the antenna stays at the module's -x end, as defined |
| C-3 | Antenna keep-out x -11..-0.5 | Espressif's land-pattern keep-out (the module's antenna area, x -10.9..-5.5, all layers, from Espressif's footprint) **plus** an extension of 3.4 mm beyond the antenna end (x -14.3..-10.9) and the strip from the antenna to the board edge, on the inner layers and the underside (no copper, no parts); on the top face only the ring LED D14 and its two tracks enter the extension | Espressif's drawing (antenna at the edge, 15 mm clear round it, `esp-hardware-design-guidelines`) cannot be met inside an 80 mm head next to a metal-foil pack; the radio is optional (logs go to USB). Range is reduced; not measured |
| C-4 | J1 x 11.1..19.0 | x 11.6..19.6 (centre 15.64, +0.6 mm) | Room for J5. Mouth still to -y; 5.3 mm from the mouth to the wall on its centre line (definition: 5.7) |
| C-5 | J2 x -18.6..-5.5, J3 x 5.5..18.6 (entries at +-5.5) | x -19.2..-6.1 and 6.1..19.2 (entries at +-6.1) | Their courtyards and the USB-C's overlapped by 0.5 mm; the wire gap grows to 12.2 mm |
| C-6 | Buzzer 5 x 5 at x 5..10, y 30.4..35.4 | **BZ1 at x -20.3..-14.3, y -28.6..-21.9 (front-left D-zone)** | With its pads and courtyard (6.0 x 6.7) a 5020 transducer does not fit the strip beside the USB-C (under 5.4 mm deep). It sounds into the head's interior, not straight through the USB-C notch: loudness UNCONFIRMED |
| C-7 | Buzzer driven by a small N-MOSFET from P1_4; part "85 C or more, chosen at G4" | P1_4 gates a Schmitt-NAND RC oscillator (U7, SN74LVC1G132, about 4 kHz) driving a P-MOSFET (Q9) | No self-oscillating SMD buzzer of this size was found; the 5 x 5 class are 4 kHz transducers that need a tone, which an I2C port cannot make. **No 85 C 5 x 5 buzzer was found at LCSC** (70 C max seen): MLT-5020 (C94598) fitted, needs the lead's waiver; CUI CMT-5023S-SMT-TR (JLCPCB C5346326 [web]) fits the same land but is also rated -30 to +70 C [web: DigiKey, CUI datasheet copies] |
| C-8 | 3.3 V inductor 3 mm tall, underside D-zone | **Murata DFE252010F-2R2M (C488330 [web], 1.0 mm) on the top face beside U3** | No D-zone room (C-6); a short switching loop on one face is better anyway |
| C-9 | LED D14 (front amber) at 252 degrees | 249 degrees, and D14 and D16 turned 180 degrees | Keeps its pads and courtyard outside the antenna area (C-2); the two turned LEDs take +3.3 V from their neighbour's anode by a short track (D14 lies in the antenna keep-out, D16 over the module's pad row, so neither may have a via). Invisible behind the frosted ring |
| C-10 | Switched 3.3 V: AO3401A driven by P1_3 | DMG1013UW (SOT-323) driven **directly** by P1_3, **active low** | SOT-23 parts are too tall for the top face (FIT-31); the port's push-pull output needs no driver transistor. Firmware: P1_3 low = +3V3_SW on |
| C-11 | SOT-23 small transistors | SOT-323 (2N7002W C190607, DMG1013UW C211434 [web]) on the top face | 1.0 mm tall class; the underside zones are full |
| C-12 | TP_BOOT/TP_EN pads "back D-zone" | underside over the pack at y 4 (TP16-TP19) and on the top face (TP14 EN, TP15 IO9 beside TP1/TP12 GND) | The back D-zone is full; the pads are flat and reached with the board lifted (or the top ring off) |
| C-13 | Nets BAT_P etc. | VBAT, VBATN, VBAT1, VBAT2 | Net-class rule: a HighCurrent (0.8 mm) track cannot enter the charger's 0.25 mm pins; the battery copper is drawn by script instead |
| C-14 | (first revision) C5 10 uF on the switched battery rail | removed | No room beside Q1's drain with the soft-start parts; the fan board's input capacitors are at the other end of the 140 mm wires; R7 still bleeds the rail to 0 V |
| C-16 | (first revision's port map) amber right on P0_4, red right on P1_1 | **amber right on P0_7 (pin 13), red right on P1_6 (pin 16)** | U4's right side (pins 13-18) was free and faces the right LEDs; pins 2 and 10 could not get out between their neighbours (routing runs 5 to 7). Firmware: use this port table |
| C-17 | U6 within r 15 to 30 | U6 at (-16.5, -3.0), r 16.8 | Placed at r 13.3 first; moved to meet the definition (checked by `check_layout.py`) |
| C-18 | (first revision) charger footprint "with vias" | two 0.3 mm ground vias placed in U2's exposed pad | The footprint has no vias; the pad is the charger's ground and its heat path (up to 1.8 W while charging) |
| C-15 | TPS63001 footprint with two plated thermal vias [r1] | without them (KiCad's land) | It sits over J2's body on the other face; its pad is tied straight to its ground pins 3 and 9 (0.3 mm links), which have plane vias; loss under 0.02 W |

## 3. Blocks, parts and settings

### A. Pack inputs and reverse protection [def 5.2; r1 3.3]
| Ref | Part | LCSC | Notes |
|---|---|---|---|
| J1 | JST S2B-PH-SM4-TB, underside, mouth -y | C295747 [R8] | USE pack's PHR-2 plug; **pin 1 = +** [def 5.5]; 85 C incl. self-heating [R8]; footprint KiCad's, courtyard 0.25 (project copy) |
| J2 | WAGO 2060-452/998-404, 2 poles | C2765055 [R8] | Jauch pack wires or bench supply; pole 1 +, pole 2 -; 24-18 AWG, strip 7-9 mm; 105 C. Footprint drawn here (section 6) |
| F1, F2 | Littelfuse 0466005.NRHF, 1206, 5 A | C57525 [r1] | One per pack branch [PWR-26]: two packs (one reversed) blow the fuses |
| Q2 | TI CSD17581Q3AT N-MOSFET, VSON 3.3 | C2866708 [r1] | In the common negative lead (VBATN to GND); gate from VBAT through R1 10 k, R2 1 M to ground. Reversed pack: gate below source, body diode blocking, nothing powered |
| C1, R3/R4/C3 | 10 uF; 100 k / 100 k / 100 nF | basic [rec] | BATSENSE to GPIO3: 4.2 V -> 2.10 V |

### B. Fan supply switch [def 5.2; r1 3.4]
Q1 TI CSD25402Q3A (C111356 [r1]) P-MOSFET, VBAT to VBAT_SW, **project symbol with source on pins 1-3, gate 4,
drain 5-8 and pad** (KiCad's own symbol swaps D and S; the first revision found this; check TI's pin drawing at G4).
R5 100 k gate-source, C4 47 nF gate-drain (soft start about 1 ms, 0.24 A into the fan board's input capacitors, est.),
R6 10 k, Q8 2N7002W (gate = FAN_EN). R7 10 k bleeds VBAT_SW (C5 of the first revision removed, C-14). Output to J3 (WAGO 2060-452: pole 1 VBAT_SW,
pole 2 GND) [def 5.5]: red wire pole 1, black pole 2, 140 mm 22 AWG to E2-J2.

### C. FAN_EN vetoes [def 5.2]
R33 1 k from GPIO10; R34 100 k to ground (controller erased, in reset or hung: off). Q5 2N7002W with R10 10 k / R11
22 k from VBUS: USB present pulls FAN_EN low (3.4 V on its gate at 5 V, 13.8 V at a 20 V fault: rated 20 V). Q6/Q7 with
R37 100 k: +3V3_SW off pulls FAN_EN low. **The fan never runs with USB in** [PWR-1].

### D. USB-C and charger [def 5.2; r1 3.2]
| Ref | Part | LCSC | Setting |
|---|---|---|---|
| J4 | GCT USB4105-GF-A, underside, mouth at y 38.0 | C3020560 [R8] (may need parts sourcing) | CC1/CC2 5.1 k (R8/R9); 80-85 C allowed [brief 10.7] |
| D20 | SMAJ22A TVS, SMA | C353464 [r1] | 22 V stand-off on VBUS |
| U5 | ST USBLC6-2SC6 | C7519 [r1] | D+/D-; its VBUS reference on +3V3 (20 V fault) |
| U2 | TI BQ24075RGTR | C15464 [r1] | ISET R12 1.0 k: **0.89 A**; ILIM R15 1.2 k: **1.29 A** input (wall charger, firmware); default USB500 (**0.5 A** input, about 0.41 A to the cell); TMR R16 68 k: 54 min precharge, **9.1 h** fast charge; CE from GPIO6 with R17 100 k down (charges when the controller is erased); EN2 = ILIM_HI (AW P1_5) with R18 100 k down; EN1 by Q10 inverter, R19 100 k up; PGOOD -> GPIO5, CHG -> AW P0_6 (R20/R21 100 k); SYSOFF to ground |
| TH1 | RESI TCTR0402F10K0F3950T, 10 k 1 % B3950, 0402 | C525371 [web] | **TS on its own NTC at the pack** [PWR-2]: window **3.5 to 47.2 C** (75 uA x R between 0.30 and 2.10 V [DS]); firmware narrows to 5-43 C. At (18, +2) under the board with its own 6 x 6 pad (not touching the pack) |
Charger loss while charging at 0.89 A from 5 V: 1.25 W at 3.6 V (1.78 W at 3.0 V); its thermal regulation limits
it [DS]. The fan is off while charging.

### E. 3.3 V [def 5.2; r1 3.6]
U3 TI TPS63001DRCR (C28060 [r1]) fixed 3.3 V buck-boost from VSYS (1.8-5.5 V in [DS]); L1 Murata DFE252010F-2R2M=P2
2.2 uH, 2.3 A rated, 97 mOhm, 1.0 mm max (C488330 [web]) [C-8]; C9 10 uF in; C11/C12 22 uF 6.3 V 0603 out; R22 10 ohm
+ C10 100 nF on VINA; R23 0 ohm FB to VOUT (R24 not fitted: TPS63000 option). Load 80 mA typical, 0.35-0.43 A radio
peaks (est.); switch limit about 1.7 A [DS].

### F. Controller [def 5.2, 5.6]
U1 ESP32-C3-MINI-1-H4X (C41349510 [R8]; equal -H4 C2934569), symbol and land **from Espressif's KiCad library**
(github.com/espressif/kicad-libraries, commit d5b68fd); 10 uF + 100 nF at 3V3; EN R25 10 k + C15 1 uF; GPIO9 R26 10 k
up. Pin map exactly as the definition 5.6:

| GPIO | Module pad | Net | Use |
|---|---|---|---|
| 0 | 12 | NTC_BOARD | RT1, 10 k 0.1 % (C328421 [web]) to 3.3 V, 100 nF |
| 1 | 13 | NTC_CELL | RT2, same |
| 2 | 5 | SCL | 4.7 k up (strapping high) |
| 3 | 6 | BATSENSE | 100 k / 100 k |
| 4 | 18 | BTN_IN | SW1 via 1 k, 10 k up, 100 nF |
| 5 | 19 | PGOOD_N | charger |
| 6 | 20 | CHG_CE | charger enable (high = off) |
| 7 | 21 | FG_IN | cable pin 6 via 1 k + 1 nF; R35 100 k down: no fan board reads "fault" |
| 8 | 22 | SDA | 4.7 k up (strapping high) |
| 9 | 23 | BOOT_N | TP15 (top), TP16 (underside), 10 k up |
| 10 | 16 | FAN_EN_MCU | R33 1 k into FAN_EN |
| 18 / 19 | 26 / 27 | USB_DN / USB_DP | USB-C via U5 |
| 20 | 30 | ACC_INT | LIS2DH12 INT1 |
| 21 | 31 | SPEED_PWM | R38 470 ohm to cable pin 5 (boot messages toggle it while the fan board is unpowered: harmless) |
| EN | 8 | ESP_EN | TP14 (top), TP18 (underside) |
Ground pads 1, 2, 11, 14, 36-53; all other pads open (the netlist check proves both).

### G. Switched 3.3 V, isolator, head cable [def 5.2, 5.5, 5.6]
Q4 DMG1013UW from +3V3 to +3V3_SW, gate pulled up by R40 100 k, pulled low through R41 10 k by AW port P1_3 (active
low [C-10]); C21 47 nF soft start; C22 1 uF, R43 100 k bleed. Isolator Q12/Q13 2N7002W, gates on +3V3_SW, drains on
the controller side (SDA/SCL), sources on the cable side (SDA_C/SCL_C), 4.7 k pull-ups on both sides: with +3V3_SW off
an unpowered fan board cannot hold the controller's bus. Rise times 160 ns (controller side) and 460 ns (cable side,
115 pF): 100 kHz.
**J5 Molex PicoBlade 53398-0671 (vertical), pin order fixed by the definition: 1 +3V3_SW, 2 GND, 3 SDA_C, 4 SCL_C,
5 SPEED, 6 FG/nFAULT.**

### H. Light ring [def 5.2, 3.6; r1 3.8]
U4 AWINIC AW9523BTQR (C148077), address 0x58 (AD0 = AD1 = ground), RSTN 10 k up. Ports (**changed at layout, C-16**):

| Port (pin) | Net | Port (pin) | Net |
|---|---|---|---|
| P0_0 (5) | LED_W_F white front | P1_0 (1) | LED_R_F red front |
| P0_1 (6) | LED_W_R white right | P1_1 (2) | spare |
| P0_2 (7) | LED_W_L white left | P1_2 (3) | LED_R_L red left |
| P0_3 (8) | LED_A_F amber front | **P1_3 (4)** | V3SW_EN_N: +3V3_SW on when LOW |
| P0_4 (10) | spare | **P1_4 (14)** | BUZ_EN: sound when HIGH |
| P0_5 (11) | LED_A_L amber left | P1_5 (15) | ILIM_HI: 1.29 A input when HIGH |
| P0_6 (12) | CHG_N input (low = charging) | **P1_6 (16)** | **LED_R_R red right** |
| **P0_7 (13)** | **LED_A_R amber right** | P1_7 (17) | spare | LEDs D1-D18 0603 at r 36.1, tangential:
group R (0 degrees) D1-D6, L (180) D7-D12, F (270) D13-D18; in each from its clockwise end white -30, amber -18 (F:
-21, C-9), white -6, white +6, red +18, white +30 (`reports/led_table.csv`). KT-0603W C2290, Everlight 19-217/Y5C
C72038, KT-0603R C2286 (heights 0.8 UNCONFIRMED [R8 3.6]); ballast 33 ohm (white), 68 ohm (amber, red). White port
10 mA = 2.5 mA per LED; all on 45 mA. Every power-up state of the ports is safe (r1 3.8).

### I. Accelerometer
U6 ST LIS2DH12TR (C110926 [R8]), I2C 0x19 (SA0 up through R50 10 k), CS to 3.3 V (I2C), reserved pin 5 to ground,
INT1 (pin 12) to GPIO20, INT2 (pin 11) open. Symbol: KiCad's LIS2DE12 (same 12 pins; R10 7: pin 12 = INT1 by 3 of 4
sources). **Either reading works**: the firmware can read the FIFO by polling (32 samples at 400 Hz = every 80 ms),
so a swapped INT pin costs only the interrupt.

### J. Buzzer [C-6, C-7]
U7 SN74LVC1G132DBVR (C403723 [web]) NAND with Schmitt inputs: A = BUZ_EN (R48 100 k down), B = RC node (R47 56 k
from Y, C28 4.7 nF to ground): **about 4.0 kHz** (2.4-7.6 kHz over the threshold spread, est.). Y drives Q9
DMG1013UW (high-side; Y idles high = off). R49 22 ohm, D21 1N4148WS flyback. BZ1 Huaneng MLT-5020 (C94598 [web],
5 x 5 x 2, 4 kHz, externally driven; **70 C class, waiver**). Coil current about 87 mA peak, 43 mA average while
sounding (est.).

### K. Test pads
Top face, dia 1.5, r 29.6 (under the top ring, reachable with the ring off): TP1/TP2 GND, TP3 VBAT, TP4 VSYS, TP5
+3V3, TP6 VBUS, TP7 +3V3_SW, TP8 VBAT_SW, TP9 FAN_EN, TP10 SDA, TP11 SCL, TP12 SPEED, TP13 FG, TP14 EN, TP15 IO9.
Underside (board lifted): TP16 BOOT, TP17 GND, TP18 EN, TP19 GND.

## 4. Calculations (summary of head_calcs.out)
| Item | Result |
|---|---|
| Charge current / input limit / timer | 0.89 A (wall), 0.41 A (USB500); 1.29 A input; 9.1 h; TS window 3.5-47.2 C |
| Battery path on the board (fuse + Q1 + Q2 + copper), est. | Jauch 36.8 mOhm, USE 37.7 mOhm with cautious part values (fuse 11, Q1 10, Q2 4.6); about 33 with typical values. **The definition's 34 mOhm is met only with typical values (est.)**: the copper is 3.0-4.0 mm wide, 11-12 mOhm |
| Heat on the board | Low 0.10 W, Medium 0.14 W, High 0.26 W (path I^2 R + 0.08-0.12 W logic) - the definition's head totals (0.17 / 0.32 / 0.89 W) also count the cell, its leads and plug |
| Track width for 2.0 A, 10 K, 1 oz outer | 0.78 mm (IPC-2221); bands 3.0-4.0 mm, stubs 1.2-1.6 mm |
| Q1 soft start | about 1 ms, 0.24 A inrush into about 66 uF (est.) |
| NTC dividers | 0.76 V at 55 C, -21 mV/K; 0.32 V at 85 C |
| I2C rise | 160 ns / 460 ns |
| Buzzer | 4.0 kHz typical; 87 mA peak |
| 3.3 V inductor loss | 1 mW at 0.1 A; 18 mW at 0.43 A |

## 5. Connectors against their mating parts
| Ref | Pins (board) | Mating part | Source of the order | Wrong way round |
|---|---|---|---|---|
| J1 | 1 VBAT1 (+), 2 VBATN (-) | PHR-2 on the USE-104060-3K-PCBJST pack | [def 5.5] "PH plug: pin 1 +"; **pack polarity has no standard [R7]: meter it before the first connection (guide 6.2)** | Q2 blocks; nothing powered |
| J2 | pole 1 VBAT2 (+), pole 2 VBATN (-); silkscreen + and - | Jauch pack's bare wires, or the bench supply | [def 5.5] | Q2 blocks |
| J3 | pole 1 VBAT_SW (red), pole 2 GND (black) | 2 x 22 AWG to E2-J2 poles 1 and 3 | [def 5.5] | The fan board's own protection (its job) |
| J4 | USB-C 2.0 | any cable | standard | - |
| J5 | 1 +3V3_SW, 2 GND, 3 SDA, 4 SCL, 5 SPEED, 6 FG | ready-made PicoBlade 6-way 100 mm (51021-0600 housings) to E2-J4 (53261-0671) | [def 5.5]; a bought cable may be 1-1 or 1-6: beeped at G4, **the fan board's socket order is set to suit; the head's order is fixed** | Socket keyed |
| SW1 | - | the cap | - | - |

## 6. Footprints not from KiCad's installed library (pad-by-pad table in `reports/footprint_review.md`)
- ESP32-C3-MINI-1: Espressif's file, unchanged pads; compared pad by pad with KiCad's reviewed ESP32-C6-MINI-1 (same
  package): 53 pads, positions and sizes identical relative to pad 1 (only the first centre pad's chamfered shape
  differs). Pin names: Espressif's symbol and golioth/elixir-hw agree [R10 7].
- WAGO 2060-452/998-404: drawn here; equal to three GitHub footprints (dvisser/MHI-ESP-PCB, gilleshenrard/leany,
  sean618/MakerTiles "official"): 6.0 x 2.0 and 3.5 x 2.0 pads, centres 9.25 apart, 4.0 pitch; the EasyEDA land
  (jwise/x1-expander, LCSC's) differs (9.7 apart, 4.0 long short pad) and was not used. **Orientation from WAGO's own
  STEP model** (CADENAS, via GitHub nplan/HomeButtons): the wire enters at the end of the long tabs (x 2.68..6.40 in
  the footprint), so the long pads are at the wire-entry end.
- Buzzer 5020: drawn here, a land covering the Huaneng MLT-5020 (EasyEDA land via AmbireTech/ice) and the CUI
  CMT-5023S (two GitHub footprints).
- BQ24075 VQFN-16 and TPS63001 DRC0010J: KiCad's lands, from the first revision (neither carries vias: U2's two ground
  vias are board vias, C-18; U3's pad is tied to its ground pins, C-15).
- PH and PicoBlade: KiCad's lands, courtyards tightened to 0.25 mm (project copies).

## 7. Temperature ratings against where the parts sit
The head's air and board run near 50-60 C on induction (pocket 53-56 C [def 5.9]); the firmware stops the fan at 85 C
on RT1. Parts: ESP32-C3-MINI-1-H4X 105 C (H4: 105 C [R8]); BQ24075, TPS63001, AW9523B, LIS2DH12 85 C [DS]; WAGO 105 C;
PicoBlade 105 C (some distributors say 85 [R8]); JST PH 85 C; USB4105 85 C (allowed 80-85 [brief 10.7]); TS-1187A
85 C; LEDs 85 C; X5R capacitors 85 C; SN74LVC1G132 125 C; MOSFETs, fuse, TVS, resistors 125-155 C; **MLT-5020 70 C
(waiver)**. None other under 85 C.

## 8. Faults [def 5.10] traced to the parts
| Event | Hardware on this board | Firmware |
|---|---|---|
| Pack reversed | Q2 stays off (body diode blocks) | - |
| Two packs at once | F1 / F2 blow (5 A) | silkscreen ONE PACK ONLY |
| Pack flat | the pack's protection; U3 runs to 1.8 V | stops at 3.10 V etc. |
| USB in while hot | U2's TS window on TH1 (3.5-47 C); Q5 vetoes FAN_EN | CHG_CE high outside 5-43 C |
| USB in while the fan runs | Q5 pulls FAN_EN low within microseconds: Q1 off | shows charging |
| Controller erased / reset / hung | R34 holds FAN_EN low; R17 holds CE low (charger under its own limits) | watchdog |
| +3V3_SW off | Q7/Q6 hold FAN_EN low (an unpowered Hall switch may read "cartridge in") | - |
| Head cable unplugged | FG reads low through R35 | "fan board not found", FAN_EN off |
| Short on the fan supply wires | F1/F2 (5 A); the pack's protection | - |
| Head board too hot | RT1 | 80 C red, 85 C fan off |
| Bus held low by the fan board | +3V3_SW off opens the isolator | nine clocks, then +3V3_SW off and on |

## 9. Layout
Scripts: `placement.py` (every position), `build_board.py` (outline, parts, labels), `routing.py` (scripted power
copper, plane fan-out, Freerouting for the signals, fills), `maze.py` (a grid router that finishes what Freerouting
leaves, with rip-up), `check_layout.py` (faces, heights, zones, keep-outs; `reports/layout_check.txt`),
`check_definition.py` (the definition's own head-board test with the real positions; `reports/definition_check.txt`).

**Outline and fixed parts.** As the definition 5.2 (round 74.6, four plain holes dia 2.4 at (+-24.7, +-24.7), three
slots 3.4 wide r 23.1-26.5 at 90/210/330 degrees, corners R0.5), except C-1 to C-6 and C-9 above. Positions:
`../board_interfaces.md` (head board revision 2) and `../for_cad/P1_M-E01_head-board_outline.txt`.

**Layers.** F.Cu: top parts, the VBAT band (zone 3.2 mm wide, F2 -> Q1 -> F1), signals, ground fill. In1: solid
ground plane. In2: +3.3 V plane, with a few signal tracks. B.Cu: underside parts, the VBATN band (zone 4.8 mm wide,
J2 -> Q2 drain -> J1), signals, ground fill. Every ground and +3.3 V pin has its own via to its plane (scripted).

**Battery path (2.0 A held by the firmware, 5 A fuses).** IPC-2221 width for 2.0 A at 10 K rise on 1 oz outer copper
is 0.78 mm: the bands are 3.2 (VBAT) and 4.8 mm (VBATN), the stubs 1.0-1.6 mm; VBAT1 and VBAT2 change face through
two 0.3 mm vias each (about 1 A per via at 2 A; resistance about 0.5 mOhm per pair, est.); Q2's drain three vias, the
fan supply VBAT_SW 1.5 mm with four vias, J3's return 1.5 mm with three vias into the ground planes. Path resistance
33-38 mOhm (est., section 4).

**Heights** (`reports/layout_check.txt`): top face SW1 1.5, then D21 (SOD-323) 1.1 and Q1/Q2 (SON) 1.05 (limit 1.1,
switch 1.5); underside J1 5.5, J2/J3 4.5, J5 4.4, U1 2.4 (D-zone limit 9); over the pack only RT2 and TH1 (0402).

**Routing** (logs in `reports/`: `routing_log.txt`, `maze_log.txt`, `final_fix_log.txt`). Order: rule areas; the
battery copper by script (above); every ground and +3.3 V pin to its plane by a scripted via (120 vias); scripted
escapes for U4's top row (R46 turned 180 degrees so its reset pad faces pin 23; SDA from pin 20 up a channel between
C24 and C23 to a via) and U3's exposed pad tied to pins 3 and 9 (`routing.fixups`); Freerouting 2.5.0 (40 passes,
about 20 min) for the signals on F, In2 and B (39 connections left); the grid router `maze.py` joined the rest with
rip-up (two phases); last fixes (`routing.final_fixes`): two ground vias in U2's exposed pad, U1 pad 14 tied to the
module's centre ground pad, unused fan-out vias removed, then the grid router once more. Result: 310 vias (all
0.6 / 0.3 mm through vias), tracks 0.127 to 4.0 mm (signals 0.15-0.2, Power class 0.3 or more, the battery bands
zones of 3.2 and 4.8 mm), about 1.1 m of track on F.Cu, 1.5 m on In2, 0.8 m on B.Cu; In1 a solid ground plane.

**Found while routing, and fixed** (each would have cost an order):
- Freerouting's vias came back as *blind* vias spanning F.Cu-B.Cu (KiCad 9.0.8's import of a three-layer job):
  turned into through vias (`routing.through_vias`), so the drill file is one plain through-hole file.
- U2's exposed pad (the charger's ground and heat path) had no via: the first revision's footprint
  "VQFN-16_3x3_BQ24075_Vias" carries none despite its name. Two 0.3 mm ground vias are now in the pad, between J3's
  pole pads on the underside (C-18).
- U1 pad 14 (ground) and U3 pad 9 (ground) were islands of copper: tied by short scripted links.
- U6 sat at r 13.3 against the definition's 15 to 30 (C-17); U4's red and amber right-group ports moved (C-16).

**Via in pad.** U2's two ground vias are open in its exposed pad: a little solder wicks into them (usual for QFN
thermal pads); JLCPCB's filled-and-capped option is not needed. No other via lies in a pad.

**Antenna.** No copper and no parts on any layer in the antenna area (x -10.9..-5.5, y under -21.9); no copper on the
inner layers and the underside, and no ground pour on the top face, in the extension x -14.3..-10.9 and the strip to
the edge; only D14 and its two tracks enter it on top (C-3).

**Labels.** Every connector with its pin 1 or + / -, the 15 test pads, BOOT / G / EN / G, ONE PACK ONLY, BZ1, U1, and
the board's name, revision and date on both faces; all 1.0 mm high, 0.15 mm stroke, kept off pads and part bodies.

**DRC** against the JLCPCB 4-layer rule file, with schematic parity: **0 findings, 0 unconnected, 0 differences**
(`reports/drc_finish.json`; the release script repeats it with its rules guard and canary).

## 10. Release

Release script `../tools/jlc/jlc_fab.py --layers 4 --allow-bottom`, 28 November 2026 (`reports/fab_report.md`,
`reports/release_run2.log`): **44 PASS, 3 WARN, 0 FAIL, 2 INFO.**

| Item | Result |
|---|---|
| Board | round 74.6 mm, 4 layers, 1.0 mm; 139 assembled parts (127 on top, 12 underneath); 320 holes (314 plated, 6 plain), 4 plated slots (USB-C shell), smallest drill 0.3 mm |
| Rules, ERC, DRC | rules file equal to the master, canary caught; ERC 0; DRC 0, 0 unconnected, 0 parity differences |
| Gerbers re-read | outline 74.600 x 74.600 from (0, 0); copper 0.305 mm from the edge on all four layers; every hole matched in place, size and plating |
| BOM / CPL | 139 parts in 50 lines, each with an LCSC number; 28 basic lines, 22 extended; BOM, CPL and board hold the same parts |
| STEP | 8.0 MB, 538 solids, every part model over its place; box 74.60 x 75.25 x 8.08 mm (the USB-C mouth 0.7 beyond the edge); 1.58 mm above the top face (SW1 on the 0.91 mm dielectric), 5.59 mm below (J1) |
| WARN 1 | 139 LCSC numbers not yet verified on jlcpcb.com (README 2 A) |
| WARN 2 | J4, J5, U1: footprint origin is not the pad centre; the origin (the body centre) is used: check in JLCPCB's preview |
| WARN 3 | 50 parts with a polarity or pin 1 to confirm in JLCPCB's preview (README 3, `reports/orientation.md`) |

Files: `fab/P1_M-E01_head-board_gerbers.zip`, `..._bom_jlc.csv`, `..._cpl_jlc.csv`, `..._bom_full.csv`,
`P1_M-E01_head-board.step`, `fab/plots/` (top and bottom SVG, Gerber pictures, fabrication PDF, schematic PDF,
`connectors_labelled.png`). Copies for the CAD job in `../for_cad/`.

### 10.1 The release checklist of TOOLING section 9, item by item
| Item | Answer |
|---|---|
| A1 ERC | 0 errors, 0 warnings (release script) |
| A2 Net-by-net review | `check_netlist.py`: 427 intended pin connections against the exported netlist, 0 mismatches; an independent pin-function table from the makers' pin lists (180 pins of U1-U7, Q1-Q13, J1-J5, BZ1, D20, D21), 0 wrong (`reports/netlist_check.txt`). Default states with the controller erased or in reset: section 8 and the table of section 3 F (FAN_EN held low by R34, CE low by R17 = charging under the charger's own limits, EN2 low / EN1 high = 0.5 A input). A second engineer's review: not available here (the lead's checkers) |
| A3 Each IC against its application circuit | Section 3: charger (ISET, ILIM, TMR, TS, CE, EN1/EN2, SYSOFF, PGOOD, CHG recomputed in `head_calcs.out` 1), converter (VINA filter, fixed output, PS/SYNC and EN to VIN, L and C values 9), LED driver (address, RSTN, ports), accelerometer (CS high = I2C, SA0, reserved pin to ground), ESD array (reference on +3.3 V). Exposed pads: U2 pad 17, U3 pad 11, U4 pad 25 all to ground (netlist table). Ceramic DC-bias: 22 uF 6.3 V 0603 at 3.3 V keeps about 40 % (est.); two in parallel, about 18 uF, above the converter's minimum (DS recalled) |
| A4 ESP32-C3 | Strapping: GPIO2 (SCL) and GPIO8 (SDA) held high by the 4.7 k pull-ups, GPIO9 10 k up with BOOT pads TP15/TP16; native USB on GPIO18/19 (module pads 26/27); EN 10 k + 1 uF; 10 uF + 100 nF at the module plus 2 x 22 uF at the converter; NTC_BOARD, NTC_CELL and BATSENSE on GPIO0, 1, 3 = ADC1; recovery by pads instead of buttons (no room for buttons; definition 5.2) |
| A5 Power tree | VSYS: pack 3.0-4.2 V (or USB about 5 V through the charger); +3V3 from TPS63001 (1.8-5.5 V in): 80 mA typical, 0.43 A radio peaks (est.) against about 0.8 A available in boost at the cell's low end (DS recalled): margin over 30 %. 20 V USB fault: D20 (22 V stand-off) clamps, the charger's input is rated 28 V with 6.6 V over-voltage cut-off (DS recalled), Q5's gate sees 13.8 V (rated 20 V), U5's reference is on +3.3 V. Inrush: Q1 soft start about 1 ms, 0.24 A. Enables at power-up: U3 always on, charger CE low, FAN_EN low |
| A6 Protection chain | Pack's own protection (cell over-current, over- and under-voltage); Q2 reverse polarity; F1/F2 5 A per branch, against 3 mm bands and 22 AWG wire; the fire thermostat is in series on the fan board (its job); the fan supply held off by R34 until the firmware drives FAN_EN, and vetoed by USB (Q5) and by +3V3_SW off (Q6/Q7). Section 8 traces every row of definition 5.10 |
| A7 Firmware pin map | Definition 5.6 table = schematic (netlist table above); `reports/connector_pins.csv` lists every connector, test-pad and module pin with its net for the firmware job |
| B1 DRC | 0 findings, 0 unconnected, 0 parity differences; rules guard and canary pass |
| B2 Current paths | Section 9: 2.0 A battery path on 3.2 / 4.8 mm bands (IPC-2221 needs 0.78 mm), stubs 1.0-1.6 mm, two 0.3 mm vias per face change of a pack branch (about 1 A each; 0.9 mOhm and 1 mW per via, est.), three at Q2's drain, four on VBAT_SW, three on J3's return; charger 0.89 A on 0.3 mm or wider tracks (Power class) |
| B3 Switching converter | U3, L1, C9 (input), C11/C12 (output) on the top face within 4 mm; ground through the top fill and the In1 plane under it; fixed-output part, so no divider near the switch nodes (FB to VOUT through R23) |
| B4 Thermal | Charger 1.25 W at 0.89 A and 3.6 V (1.78 W at 3.0 V), fan off while charging, the charger's thermal regulation limits it; no charging while hot (brief D-24). Battery path 0.02-0.15 W; board totals 0.10 / 0.14 / 0.26 W (Low / Medium / High, section 4) |
| B5 Radio | Espressif's land-pattern keep-out met (no copper on any layer, no parts); the 15 mm clearance of Espressif's guide is not met (C-3, open for the lead) |
| B6 Mechanical fit | STEP and outline note in `../for_cad/`; the CAD job imports them; definition test repeated with the real positions (`reports/definition_check.txt`, all ok) |
| B7 Connector pins | Section 5; J5 order fixed by the definition, the fan board's socket order is set to suit |
| B8 Silkscreen | Every connector labelled with its pin 1 or poles, ONE PACK ONLY, every test pad labelled, board name, revision and date; text 1.0 mm high or more; DRC finds no silk over pads, holes or the edge |
| B9 Test points | All 15 of definition 5.2 on the top face (dia 1.5, r 29.6, labelled) and four recovery pads underneath |
| C1 Release checks | 44 PASS, 3 WARN (10, closed by the founder at the order), 0 FAIL; the Gerber pictures and SVG plots were looked at: outline, holes, copper and labels as intended |
| C2 LCSC numbers | Not opened on jlcpcb.com from here: every LCSC_Status is "unverified"; the founder checks them on the day (README 2 A) |
| C3 Placement preview | The founder, after upload (README 3, `reports/orientation.md`) |
| C4 Through-hole parts | Only J4's four shell pegs; JLCPCB solders them with the socket |
| C5 Order options | README 2 B and C |
| C6 File hashes | In `reports/fab_report.md` |
| D After arrival | README 4 |
