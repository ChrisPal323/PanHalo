# Power board M-E02: design note

PanHalo P1, **revision C, 28 November 2026**. Folder `proto/pcb/power_board/`. Revision A (24 November) and the
unfinished revision B (27 November) are superseded; section 14 lists what changed and why. The numbers behind
sections 3 to 9 come from `calcs.py` (output `reports/calcs.txt`, sections quoted as {calc 15}).

**How facts are tagged.**

| Tag | Meaning |
|---|---|
| [WEB] | Seen in a web-search result while this board was designed (24, 27 or 28 November 2026). Pages could not be opened from this machine (ti.com and mirrors are blocked), so only the search summaries were read |
| [R1] [R2] [R3] [ARCH] [BRIEF] [IF] | `proto/research/R1_jlc_processes.md`, `R2_bought_parts.md`, `R3_fan_motor_driver.md`, `proto/docs/P1_architecture.md`, `proto/PROTO_BRIEF.md`, `proto/cad/p1/INTERFACES.md` |
| [rec] | Recalled from memory, not checked here |
| (est.) | An estimate or calculation made here |
| **UNCONFIRMED** | Must be checked by the reviewer or the founder against the maker's document before ordering |

**Every LCSC number, price and stock figure is UNCONFIRMED** until the founder opens it on jlcpcb.com/parts on the
day of ordering, even those tagged [WEB]: a search result is a snapshot. Each symbol's `LCSC_Status` field says
where its number came from.

---

## 1. What the board does, in plain words

The power board is the round board (50 mm across) that sits on the small aluminium plate at the foot of the neck,
directly above the fan. It does five jobs:

1. **It makes 12 V for the fan.** The head switches the battery to this board only while the fan should run
   (3.0 to 4.2 V on two wires of the 12-way cable). A boost converter turns that into 12.15 V.
2. **It never lets the fan take more than about 9 W** (8.3 to 10.2 W with the part's tolerance), even if the
   firmware fails: an electronic fuse ("eFuse") limits the current. It also cuts the fan supply in microseconds
   when the head drops the enable wire.
3. **It runs the fire thermostat's loop.** The bought 150 C thermostat in the exhaust is wired in series with the
   fan's 12 V: a fire opens it and the fan stops with no firmware involved.
4. **It drives the fan motor.** The fan is now the printed wheel on a small brushless model-aircraft motor (the
   Scorpion SII-2205-1490KV of R3). A TI MCF8316A chip on this board spins it with smooth sine-shaped currents
   (quiet, no whine), finds the motor's own electrical values by itself, holds the speed the ESP32 asks for, and
   reports the speed and any fault. The ESP32 talks to it over the I2C wires that the cable already carries. The
   motor's three wires screw into a green plug-in terminal.
5. **It measures what the firmware needs to keep everything safe:** the fan's real power (volts and amps), the
   board's temperature, the exhaust probe (read here, so the fan's current in the cable cannot spoil it), the
   cartridge sensor (the Hall board in the drum), and the fan's speed.

It also keeps two **fall-backs that need no new board**: the 4-pin connection of the bought blower (a bench spare
now; the blower is no longer in the first order) and a 3-pin header for a bought model-aircraft speed controller
("ESC"), in case the MCF8316A cannot be made to run the motor.

Nothing on this board needs programming before use. Everything on it is unpowered whenever the fan is off,
except the small measuring chips (powered from the head's switched 3.3 V while the ESP32 is awake).

**What changed from the earlier revisions, in short** (section 14 has the full list): the motor driver and its
terminal were added; the separate "Module W" port and cable were removed; the board became a 4-layer board with
parts on **both** sides, because everything no longer fits on one side of a 50 mm disc; the aluminium plate under
it therefore needs pockets (it needed them anyway for the connectors' pins: see section 11 and
`../board_interfaces.md`).

## 2. Where it sits, and the temperatures it is designed for

- On the plate M-T02 at the foot of the neck, on a 0.5 mm insulating gap pad, held by three M3 screws [IF B3].
  The fan's air passes under the plate. With Module W the motor hangs from the plate's underside and its three
  leads come straight up through the plate and through a slot in this board (section 11).
- **Temperatures** (lead's working figures until the gas study reports): plate about 80 to 95 C on induction,
  110 C in the earlier pessimistic case and in a fan-off soak, and **up to about 125 C on gas** (27 November).
  The board cannot be cooler than the plate it sits on: its parts run at the plate temperature plus their own
  rise (1 to 20 K, section 7).
- So every part is chosen for a 125 C ambient where such a part exists in JLC's library: the power chips are
  rated for a 150 C junction (TPS61088-Q1 automotive grade 1, MCF8316A), every capacitor is X7R (125 C; never X5R,
  which stops at 85 C), every resistor is thick film (155 C). Where no such part could be confirmed (the eFuse,
  the three small measuring chips, the 3.3 uH inductor, and all the connectors), section 7 says by how much the
  gas case exceeds the rating and what the lead must decide.
- Laminate: FR-4 with a glass transition of 155 C or more (JLC's TG155 or TG170 option on a 4-layer board).

## 3. Block by block: the parts and why

Designators are the board's own (U1, J2 ...); in the project's documents they carry the board prefix (E2-U1).

### 3.1 Input from the cable (J1 pins 1-4)

- VBAT_SW arrives on two contacts and returns on two (JST XH, 3 A each [R2]). Worst normal current **2.97 A**
  (Medium with a due filter at a 3.3 V cell, pessimistic efficiency); worst fault current **4.47 A** (firmware cap
  lost, eFuse at its top limit, a 3.1 V cell) {calc 2}. The head's 5 A fuse is the backstop.
- Input capacitors: C1 (top) and C2 (bottom), 10 uF 25 V X7R 1206 each, plus C4 100 nF at U1's VIN pin. The cable's
  loop inductance (about 0.15 uH, est.) against them is damped by the path's 45 mOhm; the boost's negative input
  resistance (about -1.2 Ohm at 9 W) is far above the source's 0.06 Ohm: stable without a damping part (est.).
- No local reverse-polarity part: VBAT_SW comes from the head, which blocks a reversed cell.

### 3.2 12 V boost converter, U1 = TI TPS61088QRHLRQ1 (automotive grade 1)

- **Why:** 2.7 to 12 V in, up to 12.6 V out, synchronous, adjustable peak current limit, external soft start, enable
  pin, 500 kHz with one resistor [ARCH 5.4]. The automotive grade is rated for a 125 C ambient and a 150 C junction
  [WEB], which the gas case needs. **LCSC C1850341** [WEB, about 10 in stock in a snapshot: a stock risk]; second
  choice the commercial TPS61088RHLR, **LCSC C87357** [WEB, about 14,600], same pins and footprint, junction rated
  to 125 C only (it would run about 15 K over that at a 125 C plate: induction only).
- **Pins** (VQFN-20 RHL, 3.5 x 4.5 mm, thermal pad 21) [WEB, TI pin table in two summaries]: 1 VCC, 2 EN, 3 FSW, 4-7
  SW, 8 BOOT, 9 VIN, 10 SS, 13 MODE, 14-16 VOUT, 17 FB, 18 COMP, 19 ILIM, 20 AGND, 21 PGND. **Pins 11 and 12 are
  taken as NC by elimination (UNCONFIRMED: check on TI SLVSCM8)**. Footprint KiCad `Texas_VQFN-RHL-20` (RHL0020A)
  with 8 thermal vias added by the layout script.
- **Output:** FB 200 k / 22 k (1 %), VREF 1.204 V [WEB] -> **12.15 V** (11.75 to 12.56 V over tolerances) {calc 1}.
- **Frequency:** 300 k from FSW to SW -> about 500 kHz [WEB: 301 k for 500 kHz at 3.6 -> 12 V].
- **Inductor L1 = Sunlord MWSA0603S-3R3MT**, 3.3 uH, Isat 9.5 A, DCR 22 mOhm max, rated -55 to +125 C including
  self-heating [WEB DigiKey]; **LCSC C408446** [WEB]. 3.3 uH sits inside TI's 0.47-10 uH range; ripple 1.7-2.0 A
  peak to peak {calc 3}. Gas upgrade: a 150-165 C part of the same size (Coilcraft XAL6030-332 or Bourns SRP7028A
  class [rec]) needs a different land pattern: see section 7.
- **Current limit:** R_ILIM 150 k, MODE to GND (forced PWM, no audible bursts): peak limit 6.3 A typical, 5.0 A
  minimum, 7.4 A maximum [WEB: E2E form of TI's equation] {calc 3}. The highest normal peak is 4.0 A; the inductor
  saturates only above 9.5 A. **The 8 W hold is the eFuse's job (3.3)**: a limit on the input current cannot hold
  the output power across the cell's range.
- **Soft start:** 22 nF on SS, 5 uA [WEB] -> 5.3 ms. **Enable:** EN on FAN_EN (100 k pull-down here and at the head).
- **Compensation** (type II on COMP): 10 k + 22 nF to GND, 100 pF across; crossover 4 to 6.5 kHz, at least 6.8 times
  below the right-half-plane zero {calc 4}. The two loop constants used (current-sense gain 0.08 Ohm, error
  amplifier 190 uS) are recalled [rec]; the first power-on check looks at the 12 V under load.
- **Capacitors:** BOOT 100 nF, VCC 2.2 uF 10 V X7R, output 4 x 10 uF 25 V X7R 1206 (C13 at the chip, C10-C12 on the
  rail near the eFuse) plus 100 nF; ripple about 60 mV peak to peak {calc 4}.

### 3.3 The 8 W hold, U2 = TI TPS259621DDAR (eFuse)

- Between the boost output and the fire thermostat. **Current limit 0.76 A nominal (0.68 to 0.84 A)** with
  R_ILM 1.2 k, so the fan can never take more than **8.3 to 10.2 W** at 12.15 V {calc 5}. The firmware holds 8.0 W
  by measurement (INA219); the lowest hardware limit is above it, so the two never fight. It also gives fast
  short-circuit protection of the fan wiring with **automatic retry**, an output disconnect when FAN_EN is low (the
  boost has none), and a 13.7 V output clamp (OVCSEL open).
- Data [WEB]: 2.7-19 V, 89 mOhm, TJ -40 to +125 C; ILM points 453 Ohm -> 2.01 A, 909 Ohm -> 1.01 A, 7.87 k -> 0.13 A.
- **Pins** (HSOIC-8 DDA): 1 GND, 2 dVdT, 3 EN/UVLO, 4 IN, 5 OUT, 6 FLT, 7 ILM, 8 OVCSEL, pad GND [WEB: pins 1, 2, 8
  from TI's table; **pins 3-7 from one secondary source (a SparkFun kit manual): UNCONFIRMED, check on TI
  SLVSET8**]. dVdT open (fastest; the boost's soft start shapes the rise), FLT to a test pad with 100 k to
  +3V3_SW.
- **LCSC C2155774** [WEB; 220-697 in stock in two snapshots: a stock risk]; second choice TPS259620DDAR **C2155773**
  (latch-off instead of retry).
- On the **bottom** side over a plate pocket (its 0.06 W does not need the plate).
- **The motor's start and speed-up** take far less than the limit (start under 0.1 A from the 12 V rail); only a
  fast speed-up near the cap could touch it, so the chip's acceleration is limited (section 10) {calc 17}.

### 3.4 Fire thermostat loop, J3

- J3 pin 1 TSTAT_A (eFuse output), pin 2 TSTAT_B (to the shunt). The bought KSD9700 150 C, normally closed
  [R2 5.3], in the exhaust gas [IF M4], in series with the fan's 12 V. It opens with the firmware erased and
  resets at about 105 C; the firmware's stall latch keeps the fan off after that. Current 0.84 A at most; the
  KSD9700 is rated 5 A AC (its DC rating is UNCONFIRMED [R2]).
- **A missing or open thermostat means no fan** (it is in series), never a fan without protection.
- J3 = DEGSON 15EDGRC-3.5-02P plug-in header (**LCSC C5160225** [WEB]), plug 15EDGK-3.5-02P bought with the boards.

### 3.5 Fan power monitor, U3 = TI INA219AIDCNR, shunt R14 = 20 mOhm, Kelvin net ties NT1/NT2

- **LCSC C87469** [WEB], SOT-23-8, -40 to +125 C [rec]. Address **0x40**. Shunt between TSTAT_B and +12V_FAN, so the
  bus voltage it reads is the fan rail after the thermostat: **0 V with FAN_EN high = thermostat open or eFuse
  off**; the ADS1115 (3.8) and the current just before tell which (section 9).
- **New in rev C: NT1 and NT2** are copper-only "net ties" at the shunt's two pads. The INA219's inputs are separate
  nets (SENSE_P, SENSE_N) joined to the shunt exactly at its pads, so the autorouter can never send fan current
  through the thin sense lines (a true Kelvin connection). They are not assembled (no part).
- Shunt TA-I RLS12FTCR020, 20 mOhm 1 % 1206, **LCSC C163047** [WEB]; 13.2 mV and 9 mW at 8 W.
- Firmware settings: PGA /1, BRNG 16 V, Current_LSB 50 uA, **CAL 0xA000**, Power_LSB 1 mW {calc 8}.

### 3.6 Board temperature sensor, U4 = NXP LM75BDP,118 (TSSOP-8), top side

- **LCSC C33099** [WEB], -55 to +125 C [WEB]; address **0x48**. Second choice LM75BD,118 SOIC-8, **C34565** [WEB]
  (footprint change).
- Moved in rev C to the top side's left edge (the bottom has no room left near the hot parts). It reads the board
  about 1 to 3 K above the plate; the MCF8316A's junction is about 12 to 20 K above that reading at the 8 W cap
  (est., section 7): the firmware's thresholds use that offset.
- Its OS output is not connected (its 80 C power-up limit would block the fan in a hot wake, exactly when the fan
  must run to remove the heat); the firmware reads the temperature over I2C.

### 3.7 Fan motor driver, U6 = TI MCF8316A1VRGFR (new in rev C)

- **Why this chip** [R3 3.2-3.4]: sensorless field-oriented control in hardware ("code-free"), 4.5-35 V, 8 A peak,
  integrated switches (95 mOhm high plus low side [WEB-R3]), speed loop and motor-parameter measurement inside, set
  up over I2C with an EEPROM, no vendor tool needed; JLC can fit it. **LCSC C3681167** [WEB-R3: about 1,021 at
  JLCPCB, about $3]. Rated **TA -40 to +125 C, TJ -40 to +150 C** [WEB, datasheet table]. No drop-in second
  choice: the DRV10987 (C701770) is a different package and circuit (R3 3.3).
- **Supply:** VM = +12V_FAN, i.e. after the eFuse, the fire thermostat and the shunt, so the 8 W hold, the fire
  cut and the power measurement cover the motor exactly as they covered the blower. With FAN_EN low the chip has
  no supply at all.
- **Pin table** (VQFN-40 RGF, 7 x 5 mm, 0.5 mm pitch, thermal pad 41). The source of every pin is given;
  **every pin must be checked against TI's datasheet (SLLSFI0) and the footprint against TI's RGF0040E land
  pattern before ordering.**

  | Pin | Name | Connected to | Source of the pin number |
  |---|---|---|---|
  | 1 | DVDD (1.55 V digital regulator) | C38 1 uF X7R to GND | [WEB] datasheet table excerpt |
  | 2 | DGND | GND (stub to the thermal pad) | [WEB] |
  | 3 | FB_BK (buck feedback / output) | L2 and C39, C40 (2 x 10 uF) | [WEB] |
  | 4 | GND_BK | GND | [WEB] |
  | 5 | SW_BK (buck switch node) | L2 22 uH | [WEB] |
  | 6 | CPL | C36 47 nF 50 V to CPH | [WEB] |
  | 7 | CPH | C36 | [WEB] |
  | 8 | CP | C35 1 uF 50 V to VM | [WEB] (pin 8 = CP seen in a later search) |
  | 9, 10, 11 | VM | +12V_FAN; C33 100 nF at the pins, C34 100 nF under them, C30-C32 3 x 10 uF | [WEB] |
  | 12, 15, 18 | PGND | GND (stubs to the thermal pad) | [WEB] |
  | 13, 14 | OUTA | J7 pin 1 (U) | [WEB] |
  | 16, 17 | OUTB | J7 pin 2 (V) | [WEB] |
  | 19, 20 | OUTC | J7 pin 3 (W) | [WEB] |
  | 21 | DRVOFF (high = all six switches off, coast) | 10 k to AVDD; Q3 pulls it low while FAN_EN is high | [WEB] |
  | 22, 23, 24, 25 | NC | open | **[WEB] for the sister MCT8316A only: UNCONFIRMED for the MCF8316A** |
  | 26 | AGND | GND (stub to the thermal pad) | [WEB] |
  | 27 | AVDD (3.3 V regulator output) | C37 1 uF X7R; feeds the I2C isolator gates and the chip-side pull-ups | [WEB] |
  | 28 | SPEED/WAKE | FAN_PWM through R31 10 k; R32 100 k to GND | [WEB] |
  | 29 | FG (speed pulses, open drain) | FAN_TACH through R33 470 Ohm | [WEB] |
  | 30 | SDA | Q4 (isolator) to the cable's SDA; R39 4.7 k to AVDD | [WEB] |
  | 31 | SCL | Q5 (isolator) to the cable's SCL; R40 4.7 k to AVDD | [WEB] |
  | 32 | EXT_WD (external watchdog input) | tied to GND (unused) | [WEB] |
  | 33 | EXT_CLK (external clock input) | tied to GND (unused) | [WEB] |
  | 34 | DIR | tied to GND: the default direction; the wheel's direction is set by the order of the motor leads (or a register, UNCONFIRMED) | [WEB] |
  | 35 | BRAKE (active high [WEB]) | tied to GND (no brake) | [WEB] |
  | 36, 37, 39 | NC | open | [WEB] TI forum post quoting the datasheet; the EVM's schematic differs there: UNCONFIRMED |
  | 38 | SOX (current-sense amplifier output) | open | [WEB] same forum post: UNCONFIRMED |
  | 40 | nFAULT (open drain) | R34 10 k to AVDD, test pad TP12 | [WEB] |
  | 41 | thermal pad | GND, 24 vias to the inner planes and the bottom copper over the plate island | (footprint) |

  The pin numbering assumed for the drawn footprint is TI's usual counter-clockwise order with pins 1-8 on the
  left short side; it is the only split consistent with the pin groups found (VM, PGND and the three outputs are
  12 consecutive pins on one long side). The footprint (`../lib_power/pwr.pretty/PWR_TI_RGF0040_...`) has 0.25 x
  0.75 mm lands and a 5.3 x 3.3 mm thermal land, deliberately smaller than the about 5.5 x 3.5 mm exposed pad
  (UNCONFIRMED [WEB: "(3.5)" in the DRV8316C RGF0040E land drawing]).

- **Application circuit** (values [WEB] unless marked): CPH-CPL 47 nF X7R rated at least twice VM (50 V used); CP-VM
  1 uF 16 V or more (50 V used); AVDD and DVDD 1 uF X7R each (TI asks for 0.7-1.3 uF effective over temperature:
  about 0.85 uF at 3.3 V for these parts, est.); VM: 0.1 uF per pin group plus bulk (C33, C34 and 3 x 10 uF; ripple
  0.4-1.1 V peak to peak at 75-25 kHz PWM, est. {calc 18}).
- **Buck regulator:** TI says its parts "must be populated whether you use the buck or not" [WEB, TI forum]; it powers
  the chip's own circuits (an external 3.3 V can replace it). Options [WEB, TI FAQ]: 47 uH for 0-200 mA, **22 uH for
  0-50 mA (the datasheet says 20 mA)**, 22 Ohm for 0-40 mA. **22 uH is used** (Wuerth lists a 22 uH inductor for TI's
  evaluation board's buck [WEB]); nothing outside the chip draws from it. L2 = Sunlord SWPA4030S220MT 4 x 4 mm
  (LCSC number LOW confidence: search the MPN). The buck's output voltage and current-limit settings are register
  values (BUCK_SEL, current limit) that the firmware job must read in the datasheet; **one search summary marked
  47 uH "not supported" at 3.3 V and 4 V in some column**, which is why the smaller inductor is used.
- **Speed command:** FAN_PWM reaches SPEED/WAKE through 10 k (an unpowered chip then takes at most 0.26 mA from the
  ESP32, the head board's advice). The chip can take its speed from the PWM duty (SPEED_MODE = PWM) or from the
  I2C register DIGITAL_SPEED_CTRL (SPEED_MODE = I2C) [WEB]; **both are wired; the firmware chooses**. In I2C mode
  the SPEED pin still wakes the chip: if the EEPROM's DEV_MODE is "sleep", a SPEED pin held low longer than
  SLEEP_ENTRY_TIME puts the chip to sleep whatever the I2C command [WEB]; the factory default is standby [WEB,
  forum], in which I2C stays alive. The firmware therefore sets DEV_MODE = standby, or holds FAN_PWM high in I2C
  mode.
- **Enable (FAN_EN):** FAN_EN switches the chip's supply (boost, eFuse) and, through Q3, holds DRVOFF low; when
  FAN_EN falls, DRVOFF rises at once (pulled up to AVDD) and the bridge stops switching before VM has even decayed.
  A failed-open Q3 also means "bridge off" (fail-safe). DRVOFF does not put the chip to sleep [WEB].
- **I2C:** default 7-bit address **0x01** for production parts (0x60 on pre-release "APL" parts) [WEB, TI forum];
  no clash with 0x40, 0x48, 0x49 (this board) or 0x58 (the head's AW9523B). 24-bit control word: bit 23 read/write,
  22 CRC_EN, 21-20 DLEN (00 = 16-bit, 01 = 32-bit, 10 = 64-bit), 19-16 MEM_SEC, 15-12 MEM_PAGE, 11-0 MEM_ADDR [WEB, TI
  forum]. **The chip's SDA and SCL sit behind their own isolator (Q4, Q5, gates on AVDD):** whether an unpowered
  MCF8316A clamps the bus could not be confirmed, and the bus is live while the fan is off (the exhaust and board
  temperatures are read then). With VM off the isolator is open; with VM on it passes both directions (the head
  board's calculation of the same circuit gives a low level of about 0.1 V).
- **Speed pulse FG** onto FAN_TACH: section 3.9. **nFAULT:** the 12-way cable has no free wire (every pin is used,
  [ARCH 5.3]), so nFAULT goes to test pad TP12 only, and the ESP32 reads the same information from the chip's fault
  status registers over I2C.
- **Heat:** 0.5 W at the 8 W cap at 40 kHz PWM and 125 V/us slew, up to about 1.0 W at 75 kHz and 50 V/us {calc 15};
  24 vias under the thermal pad into the plate island: junction about 137 C (0.5 W) to 145 C (1.0 W) at a 125 C
  plate (est., limit 150 C) {calc 16}.

### 3.8 Motor terminal J7 (new in rev C)

- DEGSON 15EDGRC-3.5-03P plug-in header (**LCSC C5160226** [WEB]), plug 15EDGK-3.5-03P (bought with the boards,
  BP-38): 3.5 mm pitch, 8 A class, 28-16 AWG (Phoenix MC 1,5 class ratings [rec]); the Scorpion's leads are about
  20 AWG (UNCONFIRMED [R3 4.4]) and carry about 1.1 A rms at the 8 W cap, 1.4 A rms at the start-up limit {calc 19}.
  The plug's wire face points to the notch; the motor's leads come up through the board's slot beside it.
- Pin 1 U (OUTA), pin 2 V (OUTB), pin 3 W (OUTC). **Order does not matter**: a reversed rotation is corrected in a
  register or by swapping two leads [R3].

### 3.9 Speed signals: FG and the spare blower's tach share FAN_TACH (rebuilt in rev C)

- **The rev B circuit could not have read FG:** its inverting buffer (a 2N7002 with its gate pulled up) held
  FAN_TACH low whenever no blower was plugged in.
- **Rev C:** both sources are open drain and both are released when idle, joined on FAN_TACH (10 k pull-up here):
  - the spare blower's open-collector tach (J2 pin 3, TACH_RAW, 10 k pull-up) reaches FAN_TACH through **Q2 used as a
    level shifter** (gate on +3V3_SW, drain TACH_RAW, source FAN_TACH): a low passes, a high is restored by the
    pull-ups, and **12 V wired to TACH_RAW by mistake turns Q2 off**, so neither the ESP32 nor FG ever sees more
    than 3.3 V {calc 20};
  - FG reaches FAN_TACH through 470 Ohm: FG low gives 0.28 V, a valid low (ESP32 below 0.83 V [rec]).
- Only one fan module is connected at a time. With the motor fitted and no blower, TACH_RAW simply floats high.
  **One check for the firmware job:** if the chip's FG output idles LOW when the motor is stopped (its idle state
  could not be confirmed), it would mask the spare blower's tach on the bench; the blower profile then writes the
  chip's FG setting to idle high, or reads the blower's speed from its own pulses with the MCF8316A in DRVOFF and
  FG configured off.

### 3.10 Spare blower J2 and its PWM buffer Q1 (bench only)

- J2 = 1 x 4 pin header, 2.54 mm (**LCSC C124378**, LOW confidence: the head board uses C124375 for the 2-pin
  version of the same series [WEB]): 1 +12V_FAN, 2 GND, 3 TACH_RAW, 4 PWM (open drain). The blower's bare leads
  connect with four female jumper wires and lever connectors (bench use; R2's blower stays out of the first
  order). Its 12 V is behind the eFuse, the thermostat and the shunt like the motor's.
- Q1 2N7002 (**LCSC C8545**, JLC basic [rec]) open drain on the blower's PWM wire: FAN_PWM high = 0 % (inverted).

### 3.11 ESC fall-back header J8 (new in rev C)

- J8 = 1 x 3 pin header, 2.54 mm (**LCSC C124377**, LOW confidence): **pin 1 SIG** (FAN_PWM through R41 1 k),
  **pin 2 not connected**, **pin 3 GND**: the standard servo order (signal, +, -).
- **Why the middle pin is not 12 V (a deliberate change from the lead's note).** A model-aircraft ESC's 3-pin servo
  lead carries the ESC's *own* 5 V output (its "BEC") on its middle wire. A header with 12 V there would push 12 V
  into the ESC's 5 V circuits and destroy them; any other order puts 12 V on its signal or ground wire when the plug
  goes on one way or the other. With pin 2 open, the plug fits either way round without harm. **The ESC's power
  wires (red and black) take 12 V and ground from J2 pins 1 and 2** (jumper wires or the bought ESC's own leads in
  lever connectors), behind the eFuse, the thermostat and the shunt, so the 8 W hold and the fire cut still act.
- The ESC's motor wires join the motor's three leads with lever connectors (the motor's leads come out of J7's plug
  for this). The firmware drives FAN_PWM as a servo pulse (1-2 ms, 50-400 Hz) in the ESC profile.
- **Limits of the fall-back:** a servo plug on a vertical header stands about 16 mm above the board, over the neck's
  12 mm envelope, and the ESC itself has no room in the neck: the fall-back is for bench and rig runs with the head
  set beside the lid on its cable (or a printed spacer ring under the head: a CAD option). The ESC's own heat rating
  (typically 85 C, est.) also rules it out of gas runs.

### 3.12 Cartridge sensor path (CART), J4

- J4 = JST B3B-PH-K vertical (LCSC C131338, LOW confidence): pin 1 HALL_VCC (+3V3_SW through R13 100 Ohm), pin 2
  GND, pin 3 CART_IN (through R15 1 k to CART, cable pin 9; the 100 k pull-up is at the head). R13 limits a cable
  short to 33 mA. **No capacitor and no clamp on CART:** a shorted capacitor would read "cartridge present".
- **Bench interlock bypass ("RIG ONLY")**: a PH 3-way housing with one double-ended pre-crimped wire from position 2
  to position 3 pushed into J4 in place of the Hall cable makes CART read "present" for flow-rig runs [ARCH 5.3,
  BRIEF ruling 20]. It replaces revision A's 2-pin jumper (one fewer part on a full board) and cannot be left in
  by mistake: with it fitted the Hall board is unplugged. Stored off the board, labelled RIG ONLY.

### 3.13 Exhaust probe J5 and the ADS1115 (U5)

- J5 = JST B2B-XH-A (**LCSC C158012** [WEB]): pin 1 NTC_EXH (to cable pin 8), pin 2 GND. The probe's plug is said to
  be an XH-type 2-pin housing (UNCONFIRMED [R2 5.1]).
- U5 = TI ADS1115IDGSR (LCSC C37593 [rec]), address **0x49**: AIN0 = NTC_EXH and AIN1 = +3V3_SW both against this
  board's ground, so the probe's resistance is read ratiometrically and the 35-51 mV that the fan current lifts this
  board's ground above the head's cancels exactly {calc 11}; AIN2 = TSTAT_A x 0.18 (tells "thermostat open" from
  "eFuse off"); AIN3 = VBAT_SW / 2 (contact-resistance watch). The head reads NTC_EXH too, in sleep.

### 3.14 Cable header J1, +3V3_SW, I2C, test pads, mounting

- J1 = JST B12B-XH-A, **LCSC C158027** [WEB]; pin-out exactly the architecture's cable table (section 6), pin 1 at +x
  (head board HB-1). +3V3_SW (pin 12) feeds U3, U4, U5, the pull-ups, the Hall board (about 5 mA); C16 1 uF. I2C
  pull-ups are at the head (4.7 k to +3V3_SW). FAN_EN pull-down R1 100 k.
- 15 test pads (1.0 mm, bare copper), numbered on the silkscreen; the README's table gives each signal. The plug
  screws are probe points too.
- Three Ø3.2 holes at r 21 (90, 210, 330 degrees) [IF B2]; **screws from the top in rev C** (section 11).
- 4 layers, 1.6 mm FR-4 TG155 or higher, 1 oz outer and 0.5 oz inner copper (JLC's standard), ENIG, green or black
  mask, parts on both sides.

## 4. Currents along the chain (estimates, {calc 2})

Series resistance from the cell to the boost input 108 mOhm (cell 35, head 35, cable 33, this board 5).

| Case | Cell | Current | Boost input |
|---|---|---|---|
| Low, clean (3.1 W) | 3.7 V | 0.96 A | 3.60 V |
| Medium, clean (5.7 W) | 3.7 V | 1.81 A | 3.50 V |
| Medium, filter due (7.7 W), lowest cell allowed (3.3 V), pessimistic | 3.3 V | **2.97 A** | 2.98 V |
| High at the 8 W cap, lowest cell allowed (3.5 V), pessimistic | 3.5 V | 2.88 A | 3.19 V |
| Fault: firmware cap lost, eFuse at its top limit (10.2 W), 3.1 V cell | 3.1 V | **4.47 A** | 2.62 V |

With Module W the fan powers are lower than the blower's at Low and Medium (2.1 W and 3.3 W at the wire on
induction {calc 15}); the table above, written for the blower, is the worst case and still holds the 8 W cap.

## 5. Calculations behind the parts (summary)

- **Boost** {calc 3-4}: duty 0.74-0.80; ripple 1.7-2.0 A; peak 4.0 A at 8 W from 2.9 V, 5.1 A in the eFuse-fault
  corner; limits 5.0 / 6.3 / 7.4 A; Isat 9.5 A; output 12.15 V, ripple about 60 mV; crossover 4.2-6.5 kHz.
- **eFuse** {calc 5}: 0.68 / 0.76 / 0.84 A = 8.3 / 9.2 / 10.2 W; fast trip about 1.14 A; 39 mW at 8 W.
- **Motor and driver** {calc 15}: at the 8 W cap on gas (filter due) the wheel turns about 7,800 rpm with 5.4 W on
  the shaft, 1.1 A rms per phase, 0.5 W in the chip (40 kHz, 125 V/us) and 0.66 A from the 12 V rail.
- **Start and speed-up** {calc 17}: start under 0.1 A; a speed-up from 0 to 7,800 rpm needs J w alpha on top of the
  air's power: +10 W in 1 s, +1 W in 10 s, +0.5 W in 20 s: **closed-loop acceleration 400 rpm/s or slower near the
  top speed**, or the eFuse limits (no damage: VM sags, the eFuse heats and retries).
- **Regeneration** {calc 17}: the wheel holds about 5 J at 7,800 rpm; a fast commanded slow-down would pump it into
  VM. The chip's anti-voltage-surge must stay on, its over-voltage limit set to the lower choice, and deceleration
  slower than the wheel's own coast-down (section 10). VM's parts are rated 25 V or more; the INA219's inputs 26 V.
- **Supply capacitors** {calc 18}: VM ripple 0.38-1.14 V peak to peak (75-25 kHz); ripple current 0.6 A rms over
  three 1206 parts.
- **Pull-ups, levels** {calc 20-21}: FAN_TACH low 0.28 V with FG; SPEED high 2.99 V; DRVOFF low below 0.02 V with
  Q3 on; AVDD load 2.1 mA.
- **Dividers:** FB 200 k / 22 k; ADS1115 inputs 100 k / 22 k (TSTAT_A), 100 k / 100 k (VBAT_SW).
- **LED currents, charger settings, strapping pins:** none on this board (all on the head board).

## 6. Connectors: pin-out against the mating part

| Ref | Part on the board | Pin: signal | Mates with | Source of the mating part's pin order |
|---|---|---|---|---|
| J1 | JST B12B-XH-A, vertical, 12-way, top | 1 VBAT_SW, 2 VBAT_SW, 3 GND, 4 GND, 5 FAN_EN, 6 FAN_PWM, 7 FAN_TACH, 8 NTC_EXH, 9 CART, 10 SDA, 11 SCL, 12 +3V3_SW | BP-35: 12 pre-crimped XH wires and two XHP-12 housings, straight through to the head's E1-J2 | Architecture cable table [ARCH 5.3]; the head board uses the same order (its DESIGN.md 3.10). "Pin 1 to pin 1" is checked with a meter before plugging [R2 5.5] |
| J3 | DEGSON 15EDGRC-3.5-02P plug-in header, 3.5 mm | 1 TSTAT_A, 2 TSTAT_B | Plug 15EDGK-3.5-02P (BP-38) with the KSD9700's two leads screwed in | No polarity [R2 5.3] |
| J7 | DEGSON 15EDGRC-3.5-03P plug-in header, 3.5 mm | 1 U, 2 V, 3 W | Plug 15EDGK-3.5-03P (BP-38) with the Scorpion's three bare leads screwed in | Any order [R3 3.4]; rotation set in firmware |
| J4 | JST B3B-PH-K, vertical, 3-way | 1 HALL_VCC (3.3 V via 100 Ohm), 2 GND, 3 CART_IN | 3-wire cable (pre-crimped PH wires, PHR-3 housing) to the Hall board's E3-J1 | The Hall board uses the same order: 1 VCC, 2 GND, 3 OUT (`../hall_board/DESIGN.md`) |
| J5 | JST B2B-XH-A, vertical | 1 NTC_EXH, 2 GND | BP-04 100K probe's 2-pin plug | No polarity (a thermistor); that the plug is a true XH housing is UNCONFIRMED [R2 5.1] |
| J2 | 1 x 4 pin header 2.54 mm (bench spare) | 1 +12V_FAN, 2 GND, 3 TACH, 4 PWM | Four female jumper wires to the blower's bare leads (lever connectors) | Blower functions [R2 1.6]; wire colours from its drawing (UNCONFIRMED [R2]) |
| J8 | 1 x 3 pin header 2.54 mm (ESC fall-back) | 1 SIG, 2 not connected, 3 GND | A model-aircraft ESC's servo plug (signal, +5 V out, ground) | Common servo-lead order (JR/Futaba) [rec]; either way round is harmless (3.11) |

The plug halves of J3 and J7 are not fitted by JLC; the founder buys them with the boards (bought-parts list BP-38:
DEGSON 15EDGK-3.5-02P and -03P, or Phoenix MC 1,5/2-ST-3,5 and /3-ST-3,5, which fit the same headers [rec]).

## 7. Temperatures and ratings, part by part (estimates, {calc 16})

Plate 80 C (induction, typical), 110 C (earlier pessimistic case, fan-off soak), 125 C (gas, the lead's working
figure). The board's mean rise above the plate is about 1 K; the column gives each part's own temperature.

| Part | Loss at the 8 W cap | 80 C | 110 C | 125 C | Rating | Verdict at 125 C |
|---|---|---|---|---|---|---|
| U6 MCF8316A junction | 0.5-1.0 W, 17 K/W | 100 | 130 | 137-145 | TJ 150 C [WEB] | inside, 5-13 K margin |
| U1 TPS61088-Q1 junction | 0.35 W, 35 K/W | 95 | 125 | 140 | TJ 150 C (grade 1) [WEB] | inside, 10 K |
| L1 MWSA0603S-3R3MT body | 0.21 W, 35 K/W | 90 | 120 | 135 | 125 C incl. self-heating [WEB] | **10 K over** |
| U2 TPS259621 junction | 0.06 W | 85 | 115 | 130 | TJ 125 C [WEB] | **5 K over** |
| U3 INA219, U4 LM75B, U5 ADS1115 | mW | 83 | 113 | 128 | TA 125 C [rec, WEB] | **3 K over** |
| Q1-Q5 2N7002 | uW-mW | 83 | 113 | 128 | TJ 150 C [rec] | inside |
| X7R capacitors | small | 83 | 113 | 128 | 125 C | **3 K over** (capacitance about -15 %) |
| Thick-film resistors, shunt | small | 83 | 113 | 128 | 155 C [rec] | inside |
| L2 22 uH (buck) | about 0 | 83 | 113 | 128 | 125 C [rec] | **3 K over** |
| J3, J7 DEGSON 15EDGRC + plugs (PA66) | contacts mW | 83 | 113 | 128 | 105 C [WEB] | **23 K over** |
| J1, J5 JST XH; J4 JST PH | J1 contacts 80 mW | 83 | 113 | 128 | 85 C incl. self-heating [R2, rec] | **43 K over** |
| J2, J8 pin headers | - | 83 | 113 | 128 | 105 C [rec] | bench use only |
| FR-4 TG155/170 | - | - | - | about 130 locally | Tg 155-170 C | inside |

**What this means.** On induction (plate up to about 95 C) everything except the JST connectors is inside its
rating with 15 K or more to spare; the JST XH/PH connectors are over their 85 C rating already there, as revision A
reported. In the gas case the power chips stay inside their 150 C junction ratings, but the eFuse, the inductor, the
small chips and the X7R capacitors sit 3 to 10 K above their 125 C ratings, and every connector is 23 to 43 K above
its rating. Parts of this kind usually keep working a few kelvin over their rating for the tens of hours a
prototype runs, but **that is outside every maker's data**. The decision belongs to the lead after the gas study
(issue for the lead): either hold the plate at 110 C or less on gas (the fan's air path, or a cooler mounting), or
accept the excursion for the prototype, or fund 150 C parts (an automotive eFuse and inductor, X8R capacitors,
high-temperature connectors), most of which are not in JLC's library and would change footprints.

The firmware's board-temperature rule of the architecture (derate above 105 C, stop above 115 C on the LM75)
would stop the fan on gas exactly when it is needed most; it must be revisited with the gas study's numbers.

## 8. Copper widths and layers (IPC-2221; outer layers 1 oz, inner 0.5 oz)

| Path | Current | Width for a 10 K rise | Used |
|---|---|---|---|
| VBAT_SW in, GND return | 4.5 A design, 2.97 A worst normal | 2.4 mm outer | 2.0 mm tracks inside a poured area 4-8 mm wide (top), J1's two pins, the GND return on In1 (solid) and the top/bottom pours |
| Switch node (U1 to L1) | 7.4 A peak, about 4 A rms | 2.0 mm | 1.6 mm track inside a poured area 2-5 mm wide (top), as short as the parts allow |
| 12 V chain (+12V_BOOST, TSTAT_A/B, +12V_FAN) | 0.84 A max | 0.26 mm outer, 0.7 mm inner | 1.0 mm on the outer layers, 1.5 mm on In2 (the boost rail's run to the eFuse); branches to capacitors, dividers and test pads 0.3-0.5 mm (mA) |
| Motor phases | 1.1-1.4 A rms | 0.48 mm | 0.75 mm over the chip's pin pairs, then 1.0 mm |
| Motor chip's buck (SW_BK, FB_BK) | 20-50 mA | - | 0.3 mm, drawn by script |
| Signals, +3V3_SW (about 5 mA), HALL_VCC | under 10 mA | - | 0.2 mm (0.15 mm where the router necks into a 0.5 mm-pitch pin) |

Vias: 0.3 mm drill for signals and ground; 0.4 mm drill (0.8 mm pad) on the 12 V chain (about 1.5 A each [rec]).
Layers: F.Cu signals, power areas and ground pour; In1 solid ground plane; In2 signals, the boost rail and a
ground pour; B.Cu signals and ground pour.

## 9. Faults: what happens in each

| Fault | What happens | Why it is safe |
|---|---|---|
| **Reversed battery** (pack leads swapped at the head) | The head's reverse-polarity transistor leaves the head dead; VBAT_SW never comes on; this board stays unpowered | Nothing here sees it |
| **Shorted fan lead** (12 V to ground in the blower's wiring, or the ESC's) | The eFuse limits at 0.68-0.84 A, trips fast at about 1.1 A, heats, shuts down and retries; the INA219 shows the limit with the voltage collapsed; the firmware stops after its stall retries and latches a fault | Cell current under about 4.5 A; nothing to replace |
| **Shorted motor phase** (two phases together, or a phase to ground or to 12 V) | The MCF8316A's own over-current protection stops the bridge and sets nFAULT [WEB-R3, rec]; the eFuse is the backstop | Read from the chip's fault registers; TP12 shows it on the bench |
| Motor stalled or jammed (wheel rubbing) | The chip's lock detection stops and reports a fault [rec]; the firmware sees no FG pulses and stops after three retries | As above |
| **Probe unplugged** (J5 empty) or its lead broken | NTC_EXH floats to the head's pull-up: reads colder than any real exhaust; the ADS1115's ratio reads "open" at once; the firmware flags "probe open" | The hardware thermostat is independent of the probe |
| Probe lead shorted | Reads "very hot": the firmware's fire stop acts | Fail-safe |
| **USB plugged in while running** | The head pulls FAN_EN low: the boost and the eFuse switch off, Q3 releases DRVOFF so the bridge stops at once, the motor coasts | Nothing on this board runs from USB |
| **A cell at its low-voltage cut-off** | The pack's protection opens (or the firmware stops at 3.0-3.1 V first); VBAT_SW falls; the boost drops out below about 2.7 V; the MCF8316A's VM falls under its 4.5 V minimum and it stops | No partial-voltage state can drive the motor badly: the chip's under-voltage lock-out stops it [WEB-R3 4.5 V minimum] |
| Thermostat open (fire, or not fitted) | No 12 V reaches the fan rail; INA219 reads 0 V with FAN_EN high; ADS1115 AIN2 still sees the eFuse's 12 V: "TSTAT" | Fail-safe |
| Thermostat leads in the motor plug, motor leads in the thermostat plug | No fan (the 12 V loop is open through J3); the chip has no supply | Found at the first power-on |
| 12 V wired to TACH_RAW on J2 by mistake | Q2 turns off; FAN_TACH stays at 3.3 V; 0.87 mA flows back into +3V3_SW | Nothing damaged |
| ESC servo plug on J8 the wrong way round | Signal wire on ground, ground wire on the 1 k-fed signal pin: no start | No 12 V on the header |
| **MCF8316A unpowered while the I2C bus is live** (fan off, ESP32 reading the temperatures) | Q4/Q5 are off (no AVDD): the chip is isolated from the bus | The other chips stay readable |
| **Fast commanded slow-down** (energy pumped back into VM) | With the chip's anti-voltage-surge on and the deceleration limited (section 10) it cannot happen; if it did, the chip's over-voltage protection stops the bridge [WEB-R3, rec] | VM parts rated 25 V or more; INA219 inputs 26 V: keep the chip's OVP at its lower setting |
| FG idles low with no motor (bench, spare blower on J2) | FAN_TACH is held low: the blower's tach cannot be read | The firmware's blower profile sets the chip's FG idle state, or puts the chip in DRVOFF with FG off (3.9) |
| Hall cable shorted in the drum | R13 limits it to 33 mA; +3V3_SW stays up; CART reads "no cartridge" (fan blocked) | Rail protected |
| Hall output shorted to ground, or the RIG ONLY plug left in | CART reads "cartridge present": **the interlock is bypassed** | Not prevented by hardware; the first power-on test (magnet in, magnet out) and the assembled check find it [ARCH 6.2, 6.4] |
| 12-way cable made pin 1 to pin 12 | VBAT_SW would arrive on +3V3_SW | **Meter pin 1 to pin 1 before plugging** [R2 5.5]; the XH housings are keyed, so only a wrongly made cable can do it |
| Board overheats (blocked air path, fan-off soak then a start) | The LM75 reports it; the firmware derates or stops; the boost, the eFuse and the MCF8316A have their own thermal shutdowns [rec] | - |
| MCU erased, in reset or in download mode | FAN_EN held low by the pull-downs at both ends: no supply, DRVOFF high | [ARCH 5.10 item 8] |

## 10. What the firmware job needs from this board

- **I2C addresses:** INA219 0x40, LM75B 0x48, ADS1115 0x49, MCF8316A 0x01 (production default [WEB]; verify with a
  read of a known register at first power-on), AW9523B 0x58 at the head. Bus at 100 kHz (head board). 0x01 is in
  I2C's reserved block: address it directly, a generic scanner may skip it.
- **INA219:** CAL 0xA000, Current_LSB 50 uA, PGA /1, BRNG 16 V. Bus voltage under 1 V with FAN_EN high: if ADS1115
  AIN2 (TSTAT_A x 0.18) reads about 2.2 V, log "TSTAT" (thermostat open); if it reads 0 V, "OVERLOAD/eFuse".
- **LM75B:** read the 11-bit temperature; OS unused. Thresholds to set with the gas study (section 7).
- **ADS1115:** AIN0/AIN1 ratio for the exhaust probe (formula {calc 11}); AIN2, AIN3 as above.
- **MCF8316A start-up sequence** (R3 3.4, with this board's details):
  1. Drive FAN_PWM low (PWM speed mode) or high (I2C mode, to keep the SPEED/WAKE pin awake), then raise FAN_EN.
  2. Wait about 20 ms (boost soft start 5 ms, the chip's power-up and EEPROM load: the delay is UNCONFIRMED).
  3. Read the fault status registers; clear them.
  4. Write the register table (shadow registers): motor values from the bench measurement (MPET), PWM frequency
     25-40 kHz (75 kHz only if the motor's ripple needs it: it doubles the chip's loss, {calc 15}), slew 125 V/us
     or faster, current limits, start-up profile, **closed-loop acceleration 400 rpm/s or slower above 4,000 rpm**,
     deceleration slower than the coast-down, **anti-voltage-surge on**, over-voltage protection at its lower
     setting, maximum speed (TI's rule: register = electrical Hz x 6 [WEB-R3]), DEV_MODE = standby,
     SPEED_MODE = I2C or PWM, BRAKE_INPUT = "ignore the pin, no brake" (10b [WEB]), direction: the DIR pin is tied low, so swap two motor leads (or use a direction register if the chip has one, UNCONFIRMED) if the wheel turns the wrong way, FG
     divider so FAN_TACH gives one pulse per electrical cycle or fewer (the head's 100 us debounce), FG idle state
     high if that setting exists. Read back and compare.
  5. Command the speed (DIGITAL_SPEED_CTRL [WEB] or the PWM duty); close the outer loop on FAN_TACH.
  6. Keep the measured cap (INA219) at 8 W including the acceleration power.
- **Spare blower profile (bench):** FAN_PWM inverted (high = 0 %), 25 kHz; set the MCF8316A's FG idle state first (3.9).
- **ESC profile (fall-back):** FAN_PWM as a servo pulse, 1.0 ms = stop, 2.0 ms = full, 50-400 Hz; arm the ESC with
  1.0 ms for 2 s; FAN_TACH is not available (most ESCs have no speed output): use the INA219's power.
- **FAN_EN low** stops everything in hardware; the firmware keeps its own 0 % command too.

## 11. Layout

**Board:** Ø50.0 disc, 1.6 mm, 4 copper layers, wire notch 10 x 7 at 270 degrees [IF B2], three Ø3.2 holes at r 21
at 90, 210, 330 degrees [IF B2], plus a **motor-lead slot** 3.0 x 5.0 mm (rounded ends) centred at (11.8, -5.5),
r 10.5 to 15.4. KiCad frame = CAD frame + (25, 25) [IF IF-6]. Positions below are CAD (x right, y back of the lid).

**Top side (all the tall and hot parts):**
- J1 12-way at y +12.5 (pin row), pin 1 at x +13.75; J3 (thermostat, pins at (-10.05, -3.4) and (-6.55, -3.4))
  and J7 (motor, pins at (-0.43 / 3.07 / 6.57, -3.4)) side by side, their plugs pointing to the notch (plug faces
  at y about -21); J4 (Hall, pins (15.9-19.9, -3.4)) in the right lobe; J5 (probe) at the left edge; J2 (spare
  blower) beside J3; J8 (ESC) in the top-left crescent.
- U6 (MCF8316A) at (1.5, 4.6) with its power side facing J7; U1 (boost) at (12.6, 4.6), L1 at (19.8, 3.6); U4
  (LM75B) at the left edge (-19.0, 10.5).
- Test pads: TP1, TP2, TP3, TP4, TP5, TP7, TP14 in the top-right crescent (reachable with the plugs in); TP6, TP8,
  TP9, TP10, TP11, TP12, TP13, TP15 under the plug overhangs (reachable with the plugs out).

**Bottom side (small parts only, over pockets in the plate):** U2 (eFuse), R14 (shunt) and the net ties, U3
(INA219), U5 (ADS1115) with its parts, C10-C12 and C30-C32 (bulk capacitors), Q1-Q5 and the resistors.

**Plate islands and pockets (board_interfaces.md PB-3).** The plate touches the board (through the gap pad) only on
islands: under U6 (x -3.5..5.7, y 1.1..7.8), under U1 and L1 (x 10.2..23.5, y -1.0..8.2), and round each screw hole
(r 4.5). Everywhere else the plate is pocketed 2.0 mm deep: the bottom-side parts (up to 1.8 mm) and the
through-hole connectors' pin tails (up to about 2.0 mm below the board) sit there. No bottom part lies on an
island (checked by `plot_placement.py`).

**Copper** (`route_power.py`): the power paths of section 8 are drawn by script and locked, and so are the few
signal links that the routers could not reach (the boost's EN/FSW/VCC pins, the motor chip's buck and charge-pump
pins); ground is a solid In1 plane plus pours on the other three layers with a via beside every ground pad; the
remaining nets are routed by Freerouting on F.Cu, In2 and B.Cu, and what it leaves is finished by a grid router
(`maze_power.py`, the head board's router extended to three layers); no tracks on In2/B.Cu under the two thermal
pads; no ground pour round the LM75B's address pins (a 0.03 mm neck). Build: `kpython build_power_board.py`.

## 12. Check results (28 November 2026) and the release checklist (TOOLING.md section 9)

| Check | Result |
|---|---|
| ERC (`kicad-cli sch erc`) | 0 errors, 0 warnings |
| Placement study (`plot_placement.py`: courtyards on both sides, plate islands, hole keep-outs, plug envelopes, through-hole pad clearance) | 0 findings |
| DRC with schematic parity (JLC 4-layer rules + one project-only rule; rules guard and canary) | @DRC@ |
| Release (`../tools/jlc/jlc_fab.py power_board.kicad_pro --layers 4 --allow-bottom`) | @REL@ |
| Board | Ø50.0 mm disc, 1.6 mm, 4 copper layers, parts on both sides; @COUNTS@ |

**A. Schematic.**
1. ERC: clean (above).
2. Net-by-net review by a second engineer: **not done** (no second engineer in this job); sections 3 and 9 give,
   for each net, its driver, its default with the head's MCU erased (FAN_EN low: no 12 V, DRVOFF high) and the
   limits of its pins. Open item.
3. Each IC against its datasheet's circuit: U1, U2, U3, U4, U5 as revision B (datasheets read then); **U6
   (MCF8316A) from search snippets only** (pages could not be fetched): every pin and value in 3.7 carries its
   source; pin 8 (CP), the NC pins and the land pattern are marked UNCONFIRMED. Open item: compare with TI's
   datasheet and EVM before ordering.
4. ESP32 specifics: none on this board (head board).
5. Power tree: section 4 and {calc 2-5, 15-18}: the boost at 2.9-4.2 V in, 12.15 V out, 8 W cap by the eFuse;
   +3V3_SW comes from the head (about 5 mA here); the motor chip's 3.3 V AVDD is its own.
6. Protection chain: cell protection and reverse polarity at the head (3.1); eFuse limit and short-circuit retry;
   fire thermostat in series with the fan supply; FAN_EN pulled low at both ends (fan off until the firmware
   says); DRVOFF fail-safe (section 9).
7. Firmware pin map: the firmware job checks section 10 against the netlist.

**B. Layout.**
1. DRC: above.
2. Current paths: section 8 (widths and vias from the currents of section 4).
3. Switching converters: the boost as TI's layout (input capacitors at VIN, the switch node a short wide strip
   to L1 inside its own pour, feedback divider away from the switch node, solid ground In1 under it, 8 vias in the
   thermal pad); the motor chip's buck: L2 beside the chip, its switch pad facing the chip (0.3 mm, 6 mm), output
   capacitors C39/C40 at L2's far pad.
4. Thermal: section 7 (parts over their rating at a 125 C plate are listed; issue for the lead).
5. Radio: none on this board.
6. Mechanical fit: `../board_interfaces.md` PB-1 to PB-5 for the CAD job (STEP in `fab/`).
7. Connector pin check against the mating parts: section 6 (and what happens when reversed: section 9).
8. Silkscreen: every connector named with its pins (CABLE "1", TSTAT, MOTOR U V W, BLOWER +12 G T P, ESC S G,
   HALL 3V G O, PROBE), test pad numbers beside each pad, "M-E02 C" on top; name, revision and date on the bottom;
   text 1.0 mm. Labels are placed by `silk_power.py` (search for a free spot, real text outlines).
9. Test points: TP1-TP15 on every rail and the key signals (README table).

**C. Fabrication files.**
1. Release script: @REL@ (report `reports/fab_report.md`); the gerbv pictures and plots are in `fab/plots/`.
2. LCSC numbers on jlcpcb.com/parts: **to do by the founder on the order day** (all marked unverified).
3. Placement preview: README "What to check in JLC's preview"; rotations of U1, U6 and the bottom ICs to confirm.
4. Through-hole parts: JLC fits J1-J5, J7, J8 (Standard assembly); the two terminal plugs are bought separately.
5. Order options: README (4 layers, 1.6 mm, TG155+, ENIG, Standard PCBA both sides, quantity 2 of 5).
6. File hashes: `reports/fab_report.md`.

## 13. Bought parts this board needs (for the order list)

| Item | For | Note |
|---|---|---|
| DEGSON 15EDGK-3.5-02P plug (or Phoenix MC 1,5/2-ST-3,5) | J3 thermostat | 2 per lid incl. a spare (est.) |
| DEGSON 15EDGK-3.5-03P plug (or Phoenix MC 1,5/3-ST-3,5) | J7 motor | 2 per lid |
| JST XHP-2 housing comes with the probe; PHR-3 housing + 3 pre-crimped PH wires | J4 Hall cable | and one double-ended wire + a PHR-3 for the RIG ONLY plug |
| 12 pre-crimped XH wires + 2 XHP-12 housings | J1 cable (BP-35) | unchanged |
| M3 x 5 (plate 3 mm) pan-head screws, A2, 3 + 3 nylon washers DIN 125 M3 | mounting from the top (PB-2) | the screw length follows the plate's thickness (CAD) |
| Female jumper wires, lever connectors (WAGO 221 class) | J2 bench blower, ESC fall-back | bench only |

## 14. Changes against revision A/B and against the architecture

1. **MCF8316A motor driver, its parts and the 3-way motor terminal J7 added** (lead's note of 27 November).
2. **Module W port J6 and its cable removed** (no separate driver board).
3. **Blower terminal J2** became a 2.54 mm 4-pin header: the blower is now a bench spare.
4. **ESC header J8 added**, with its middle pin open and the ESC's power taken from J2 (3.11: a deliberate change
   from the note, for the ESC's safety).
5. **Tach path rebuilt** (3.9): revision B's buffer would have held FAN_TACH low without a blower.
6. **Kelvin net ties NT1/NT2** for the INA219 (3.5).
7. **4 copper layers and parts on both sides** (JLC Standard assembly, two sides: about $43 more set-up than
   Economic [R1]): a placement study with the real footprints showed that everything needs about 94 % of the usable
   top area of the 50 mm disc, which cannot be placed. The architecture's "Economic, top only" is changed.
8. **Plate pockets and islands** (PB-3): needed for the bottom parts and, already in revisions A/B, for the
   through-hole pin tails that would otherwise press through the 0.5 mm gap pad onto the plate (a latent fault of
   the earlier interface).
9. **Mounting screws from the top** into tapped plate holes (PB-2): frees the 5 mm nut-driver keep-outs.
10. **Motor-lead slot** in the board and a matching hole in the plate (PB-1).
11. LM75B to the top side; the boost's set-point resistors and the soft-start capacitor to 0402.
12. **Found while routing (28 November):** the unused logic inputs of the motor chip (EXT_WD, EXT_CLK, DIR, BRAKE)
    are tied straight to ground (their four 10 k pull-downs R35-R38 did not fit with their vias between the chip's
    top pins and the cable header); the eFuse U2 uses a footprint without vias in its thermal pad (they would be
    plated holes under J3's body; it loses under 0.07 W); the notch's corner fillets were drawn on the wrong side
    in revisions A/B (a 0.5 mm relief cut into the board at each corner): corrected; C13, C3, C7, C37, R2 and the
    logic resistors moved by 0.15-1.2 mm to open the boost's and the motor chip's signal escapes; +3V3_SW,
    HALL_VCC and the motor chip's buck nets moved from the Power class to the signal class (mA currents).
