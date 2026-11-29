# R10. The MCF8316A fan-motor driver: what open designs, open drivers and copies of TI's documents on GitHub say

Revision 1, 28 November 2026. Research note for the PanHalo P1 fan board (MCF8316A1VRGFR driving a small
brushless outrunner, commanded by an ESP32-C3-MINI-1).

Files beside this one:

| File | What it holds |
|---|---|
| `R10_mcf8316a_pins.csv` | All 40 pins and the pad: name, function, the name each source gives, how many independent sources agree, what each open design connects, what we should connect |
| `R10_mcf8316a_registers.csv` | Every register and bit field of the A variant (366 rows): address, mask, value codes, which drivers agree, five example register sets and a proposed first-bench set |
| `R10_mcf8316a_regs.h` | C header draft (addresses, masks, commands, scaling, look-up table). Compiles; not yet run on hardware |
| `R10_sources.csv` | Every repository and file used: commit, licence, chip variant, what was taken, how far to trust it |
| `R10_search_log.txt` | Every search made, with its hits |
| `R10_WORKLOG.md` | Running work log (for restarts) |
| `r10_tools/` | The scripts that read the sources and wrote the CSV files and the header |

Marks used: **[DS]** = read in a copy of TI's datasheet SLLSFI0C (rev. C, June 2023); **[EVM]** = TI's evaluation-board
guide SLLU338; **[TG]** = TI's tuning guide SLLU335A; **[AN662]** = TI application note SLLA662; **[N src]** = agreed by N
independently drawn sources; **[1 src]** = seen once; **[est.]** = our estimate; **UNCONFIRMED** = not settled here.

Where the seven parts of the task are: pin-out and footprint = section 2; application circuit = 3; I2C protocol = 4;
register map = 5; known traps = 6; the other chips = 7; what is still not confirmed = 8. Section 0 is the summary.

---

## 0. In plain words

**The most important finding first: the footprint drawn for the first revision would have killed the board.**
The chip's body is 5 mm by 7 mm. TI numbers the pins so that pins 1 to 12 run along a 7 mm (long) side, 13 to 20
along a 5 mm (short) side, 21 to 32 along the other long side and 33 to 40 along the other short side. Our drawn
footprint starts pin 1 on a short side (8 pins), then 12, 8, 12. The copper pads are in the right places, but every
pad carries the wrong number: our pad number is TI's pin number plus 8 (or plus 28 the other way round), and no
rotation of the part makes even one pin match. With that footprint the supply pins of the chip would have landed on
motor-output and ground copper. The symbol (the pin names and numbers in the schematic) is right; the footprint and
the placement and routing round the chip must be redone (section 2.3).

**How this was found, and why it can be trusted.** Copies of TI's own documents sit inside several of the GitHub
repositories that use this chip: the full datasheet (168 pages, the same file byte for byte in three unrelated
repositories, and a November 2025 download in a fourth that differs only in its ordering page), TI's evaluation-board
guide with its schematic, TI's tuning guide and three application notes. The datasheet shows the pin drawing, the
pin table and the package and land-pattern drawings directly. Every open footprint found (two generations of TI's
CAD-partner library, a second CAD vendor, two hand-made ones) has the same 12-8-12-8 numbering. One public design
has a wrong footprint (10 pads on each side) and proves that open designs alone must not be trusted.

**The pin-out.** All 40 pins and the pad are agreed by at least three independently drawn sources (33 of them by
five). The only pins with a history are 36, 37 and 39: the production datasheet calls them "no connection", while
TI's 2021 evaluation board, a pre-production library file and the newer C and D chips use them as outputs
(two analogue monitor outputs and an alarm). Leave them open and never ground them. Pins 22 to 25 are "no
connection, open" in the datasheet; TI's own evaluation board ties them to ground, so either is harmless.

**The circuit round the chip.** The first-revision values are right (47 nF and 1 uF on the charge pump, 1 uF on each
of the two internal regulators, 100 nF plus 10 uF or more on the supply). Three things should change:
1. The chip's small internal step-down regulator ("buck") leaves the factory set to 5.0 V with a 0.6 A current
   limit. That setting is TI's choice for a 47 uH inductor, and TI's evaluation board runs its 22 ohm resistor
   with it; it does not suit the 22 uH inductor of the first revision (TI wants the lower 0.15 A limit for 22 uH,
   which only a register write can set). Fit the 22 ohm resistor that TI's evaluation board ships with, in size
   1206 because it carries about 0.1 W (or fit a 47 uH inductor); section 3.3.
2. Unused inputs: TI asks for 10 k to the 3.3 V pin on DIR and 10 k to ground on BRAKE.
3. Bring the fault output (nFAULT) to the controller if any wire can be found, because of the next point.

**Three more points for the board and its firmware** (section 6): the chip's own over-voltage guards start at
20 V, above what the step-up converter's output pin probably tolerates, so the settings that stop the motor from
feeding energy back into the 9 V rail matter (T17); the chip turns about 1.5 W into heat at the highest current,
more than the first-revision board note assumed (T16); and a controller pin stuck high means "full speed", so
the product firmware should set the chip's maximum speed only a little above the highest speed really used (T15).

**Talking to the chip.** The I2C protocol in the first-revision notes is right (address 0x01, a 24-bit control word,
data low byte first). Three things were not known:
1. The A variant cannot hold the clock line while it is busy ("clock stretching"); TI therefore asks for a pause of
   at least 100 microseconds between bytes and for retries when the chip does not acknowledge.
2. Several users, one of them citing TI's forum, report that I2C traffic **while the motor is turning** can stop
   the A variant, and that TI fixed this in the C variant. The safe way to use the A variant is the way the
   first-revision board is already wired: configure over I2C while the motor stands still, command the speed with
   a PWM signal on SPEED/WAKE, read the speed from the FG pulses, and read faults over I2C only after the motor
   has stopped.
3. The chip does not run a motor as delivered: its stored maximum speed is zero and its speed input is set to
   "analogue". The controller must write the settings (24 registers) after every power-up, or burn them once into
   the chip's memory. Writing them at every power-up and never burning is the safer choice (section 4.4).

**The registers.** The register map of the datasheet (70 registers, 366 bit fields) was read out by script and
compared with two independent drivers: all register addresses agree, and 237 of 242 and 272 of 273 bit fields
agree (the six differences are typing slips in the drivers). The C and D variants use the same addresses for the
settings registers but different bit fields, and different addresses for control and read-back: code written for
the D variant (the ESPHome component, the Minuet fan controller) must never be pointed at an A chip.

**What is still open** is listed in section 8: mainly things only the bench can answer (the motor's real
inductance and back-EMF constant, start-up settings, whether I2C really misbehaves with the motor turning) and a
short list of datasheet look-ups for the founder, the first being to compare one page of the datasheet on ti.com
with what is written here.

---

## 1. Sources, and how far each can be trusted

Three kinds of source were used; `R10_sources.csv` lists every file with its commit and licence.

1. **Copies of TI documents found inside GitHub repositories** (primary). The datasheet copy has SHA-256
   `eed08c89...2fa2c` in `sqrtmo/MCF8316A_test_PCB`, `johntron/astrophotography` and
   `rich21044/Openmower-for-Landroid-WR141E`; its front page reads "SLLSFI0C - AUGUST 2021 - REVISED JUNE 2023".
   A copy in `benjibst/equilibot` was generated by TI's site on 10 November 2025 and is still rev. C (only the
   ordering addendum differs), so rev. C was current a year ago. ti.com is blocked here, so **whether a later
   revision exists could not be checked** (section 8, item 1). The text was extracted for reading; the PDFs are
   not copied into the project (TI's copyright), only facts are.
2. **Open hardware** (KiCad, one OrCAD/Allegro netlist): used for pin numbers, footprints and as examples of the
   circuit. Schematics were copied to a scratch folder and their netlists exported with KiCad's command-line
   tool; nothing from the repositories was executed. Most of these boards are student or hobby work and several
   contain plain errors (listed in 3.6): they confirm pin numbers well and circuits badly.
3. **Open drivers**: used for the protocol as really implemented and for register sets that ran motors. The
   best is MikroElektronika's library for its "Brushless 33 Click" board, a commercial MCF8316A board.

"Independent" below means drawn by different people from the datasheet (TI's CAD partner Ultra Librarian, the
SamacSys library, two hand-drawn symbols), not copies of each other. Copies are counted once. All of them come
from TI's datasheet in the end; agreement among them guards against typing slips, and the datasheet copy guards
against a shared misunderstanding.

**Chip variants, never to be mixed:**

| Chip | What it is | Used here for |
|---|---|---|
| **MCF8316A1VRGFR** | Our chip (sensorless FOC, I2C). Datasheet SLLSFI0C rev. C | Everything |
| PMCF8316A1VRGFR / "MCF8316A0V" | TI's pre-production samples (2021 EVM, old library files): pins 36-39 named DACOUT2/SOx, DACOUT1, DACOUT2, ALARM | History of pins 36-39 only |
| MCT8316A1VRGFR | Trapezoidal sister chip, same package; pins 1-35 and 40 the same, 36-38 = DACOUT2/SOX, DACOUT1, DACOUT2 | Two boards carry an MCF8316A on this symbol (sqrtmo, xxxlzjxxx): pin numbers 1-35, 40 |
| MCF8316C-Q1, MCF8316D | Newer FOC chips, same package and pins 1-35, 40; 36 DACOUT1, 37 DACOUT2, 38 DACOUT2/SOX, 39 ALARM; clock stretching; **different register bit fields** | Footprint; traps; difference table |
| MCF8315D | Smaller sister (other package), D-generation registers | One very relevant ESP32-C3 fan driver (traps, I2C timing) |

GitHub's issue pages and per-repository issue lists are blocked from this machine; the issue **search** works and
was used (hits in the search log). TI's forum (e2e.ti.com) was not opened; forum threads are known here only
through the repositories that cite them.

---

## 2. Pin-out and footprint of the MCF8316A1VRGFR

### 2.1 In plain words

The package is TI's RGF0040E: a flat, leadless plastic body 5.0 mm by 7.0 mm and at most 1.0 mm high, 40 pads at
0.5 mm pitch and one large metal pad underneath that carries the heat away and must be soldered to ground.
Seen from above with the pin-1 corner at the top left and the body standing upright (5 mm wide, 7 mm tall):

```
            40 39 38 37 36 35 34 33          top short side (right to left: 33 ... 40)
          +--------------------------+
 DVDD   1 |o                         | 32  EXT_WD
 DGND   2 |                          | 31  SCL
 FB_BK  3 |                          | 30  SDA
 GND_BK 4 |                          | 29  FG
 SW_BK  5 |        pad 41            | 28  SPEED/WAKE
 CPL    6 |        (ground)          | 27  AVDD
 CPH    7 |      3.7 x 5.7 mm        | 26  AGND
 CP     8 |                          | 25  NC
 VM     9 |                          | 24  NC
 VM    10 |                          | 23  NC
 VM    11 |                          | 22  NC
 PGND  12 |                          | 21  DRVOFF
          +--------------------------+
            13 14 15 16 17 18 19 20          bottom short side (left to right)
            OA OA PG OB OB PG OC OC          OA/OB/OC = OUTA/OUTB/OUTC, PG = PGND
 top short side, pins 33..40: EXT_CLK, DIR, BRAKE, NC, NC, SOX, NC, nFAULT
```

So the supply and the chip's own small regulators are on the left long side, the three motor outputs leave from
the bottom short side, and the logic signals are on the right long side and the top short side. [DS figure 5-1,
table 5-1; RGF0040E package outline 4224999/B]

### 2.2 The pin table

Full detail (the name every source gives, and what ten open designs connect to each pin) is in
`R10_mcf8316a_pins.csv`. Summary:

| Pin | Name | What it is | Agreed by | TI's evaluation board connects [EVM] | Recommended on our board |
|---|---|---|---|---|---|
| 1 | DVDD | 1.5 V internal logic regulator output (1.55 V typ.) | 5 | 1 uF 6.3 V to ground | 1 uF X7R, 6.3 V or more, straight to pin 2 |
| 2 | DGND | Digital ground | 5 | ground | ground plane |
| 3 | FB_BK | Buck feedback = buck output; the chip feeds itself from here | 5 | buck output net, 22 uF 10 V | buck output: 22 uF 10 V (or 2 x 10 uF 25 V) to pin 4; nothing else (5.0 V!) |
| 4 | GND_BK | Buck ground | 5 | ground | ground at the buck capacitor |
| 5 | SW_BK | Buck switch node | 5 | 22 ohm fitted to the buck output (47 uH, 22 uH not fitted) | 22 ohm, size 1206 (0.25 W), to pin 3's net; optional unfitted 47 uH in parallel |
| 6 | CPL | Charge-pump capacitor, low end | 5 | 47 nF 50 V to pin 7 | 47 nF X7R 50 V to pin 7 |
| 7 | CPH | Charge-pump capacitor, high end | 5 | (same capacitor) | (same capacitor) |
| 8 | CP | Charge-pump output, about VM + 4.7 V | 5 | 1 uF 16 V to VM | 1 uF X7R 25 V or 50 V to VM |
| 9, 10, 11 | VM | Supply, 4.5 to 35 V | 5 | 10 uF 63 V + 100 nF 100 V | 9.0 V rail: 100 nF 50 V at the pins + 2 to 3 x 10 uF 25 V |
| 12, 15, 18 | PGND | Power ground | 5 | power ground | ground plane, vias at the pins |
| 13, 14 | OUTA | Motor phase A | 5 | motor terminal | motor U |
| 16, 17 | OUTB | Motor phase B | 5 | motor terminal | motor V |
| 19, 20 | OUTC | Motor phase C | 5 | motor terminal | motor W |
| 21 | DRVOFF | High = all six switches off (coast) | 5 | switch: 10 k to AVDD or 10 k to ground | 10 k to AVDD, pulled low by the enable transistor (as first revision) |
| 22-25 | NC | No connection, "open" [DS] | 3 (+2 consistent) | **tied to ground** | leave open |
| 26 | AGND | Analogue ground | 5 | ground | ground plane |
| 27 | AVDD | 3.3 V regulator output, 20 mA for outside parts | 5 | 1 uF 6.3 V to ground | 1 uF X7R 10 V to pin 26; pull-ups and isolator gates only |
| 28 | SPEED/WAKE | Speed command (PWM duty, analogue, frequency) and wake-up; 1 Mohm pull-down inside | 5 | potentiometer or external signal | PWM from the controller through 1 k to 10 k; 100 k to ground |
| 29 | FG | Speed pulses, open drain | 5 | 5.1 k to AVDD | to the controller; 4.7 k to 10 k pull-up to 3.3 V |
| 30 | SDA | I2C data | 5 | 10 k to AVDD, 0 ohm series | isolator; 4.7 k to AVDD |
| 31 | SCL | I2C clock (input) | 5 | 10 k to AVDD, 0 ohm series | isolator; 4.7 k to AVDD |
| 32 | EXT_WD | Watchdog input (optional) | 5 | test point | ground |
| 33 | EXT_CLK | Clock reference input (optional) | 5 | test point | ground |
| 34 | DIR | Direction: low = A-C-B, high = A-B-C | 5 | switch: 10 k to AVDD or 10 k to ground | 10 k to AVDD [DS: "if not used"]; direction then set in a register |
| 35 | BRAKE | High = brake | 5 | switch: 10 k to AVDD or 10 k to ground | 10 k to ground [DS: "if not used"] |
| 36 | NC | No connection, "open" [DS]. DACOUT on pre-production parts and on C/D | 3 (+2 consistent) | to the board's processor (as DACOUT2/SOx) | open (test pad allowed); never ground |
| 37 | NC | as 36 (DACOUT1 on pre-production parts) | 3 (+2 consistent) | to the processor | open; never ground |
| 38 | SOX | Current-sense amplifier output of one phase | 4 | to the processor (as DACOUT2/X2) | open or test pad |
| 39 | NC | No connection, "open" [DS]. ALARM on pre-production parts and on C/D | 3 (+2 consistent) | LED (as ALARM) | open; never ground |
| 40 | nFAULT | Fault flag, open drain, low = fault; low during power-up | 5 | LED and to the processor | 10 k to AVDD; to the controller if a wire is free; test pad |
| 41 | pad | Exposed metal pad, 3.7 x 5.7 mm | 5 | ground (AGND) | ground, soldered, thermal vias |

"Agreed by" counts independently drawn sources for the A variant: the datasheet copy, Ultra Librarian (five
downloads of two library generations, counted once), SamacSys, the hand-drawn symbol in `dfieschko/Breakouts`
(reused by `murexrobotics`), and the hand-drawn symbol in `dulatello08/neodrone`. "+2 consistent" means the two
hand-drawn symbols leave those pins unnamed or undrawn. **No source disagrees on any pin of the production A
chip.** The only differing names are those of other chips or of the pre-production part:

| Pins | Production MCF8316A [DS] | Pre-production A (EVM 2021, PMCF8316A1VRGFR library file) | MCT8316A (sister) | MCF8316C-Q1 / D |
|---|---|---|---|---|
| 36 | NC | DACOUT2/SOx | DACOUT2/SOX | DACOUT1 |
| 37 | NC | DACOUT1 (X1) | DACOUT1 | DACOUT2 |
| 38 | SOX | DACOUT2 (X2) | DACOUT2 | DACOUT2/SOX |
| 39 | NC | ALARM | NC | ALARM |
| 22-25 | NC, "open" | NC (grounded on the EVM) | NC | NC |

The A chip still has register bits for these outputs (for example ALARM_PIN_DIS, and the text "pins 36, 37
configuration" in the EEPROM procedure), which is one more reason to leave pins 36, 37 and 39 unconnected rather
than grounded.

Facts about the inputs that the first revision could not find [DS section 6.5]:
- Logic thresholds follow AVDD (3.3 V): low below 0.25 x AVDD (0.83 V), high above 0.65 x AVDD (2.15 V); I2C pins
  low below 0.3 x AVDD, high above 0.7 x AVDD (2.31 V). Inputs tolerate 5.5 V (absolute maximum 6 V).
- Internal pull-downs: the table gives one "input pull-down" of 100 kohm (90 to 110) for the logic-input group and
  1 Mohm (0.6 to 1.4) for SPEED/WAKE. The group heading names BRAKE, DIR, EXT_CLK, EXT_WD, SCL, SDA and SPEED; the
  table does not say pin by pin which inputs have the 100 kohm, and **DRVOFF is not named at all**, so keep an
  external resistor wherever the state matters.
- nFAULT and FG: open drain, 0.4 V at 5 mA, pull-up 1.8 to 5 V (5.5 V maximum).
- A footnote on the I2C pins says that with AVDD off the pins "must not obstruct" the bus. It is the standard I2C
  wording and no measured figure: **keep the two-FET isolator.**

### 2.3 Footprint: what the sources agree on, and every difference from ours

TI's drawings in the datasheet copy [DS, "RGF0040E", drawing 4224999/B, 06/2021]:

| Quantity | TI value |
|---|---|
| Body | 4.9-5.1 mm x 6.9-7.1 mm, 1.0 mm high at most |
| Pads | 40; pitch 0.5 mm; lead width 0.2-0.3 mm; lead length 0.3-0.5 mm |
| Exposed pad | 3.6-3.8 mm x 5.6-5.8 mm (nominal 3.7 x 5.7), corner chamfer marks pin 1 |
| Pin 1 | at the start of a 7 mm side; 12 pads on each 7 mm side, 8 on each 5 mm side |
| Land pattern example | lands 0.6 x 0.25 mm; land-centre rows 4.8 mm apart across the 5 mm width and 6.8 mm apart along the 7 mm length; thermal land 3.7 x 5.7 mm; solder mask 0.07 mm larger than the land |
| Vias in the thermal land | 16 shown, 0.2 mm drill; TI's note: vias under paste should be filled, plugged or tented |
| Stencil example | 0.125 mm thick; thermal land printed as 12 windows of 1.05 x 1.15 mm on a 1.25 x 1.35 mm grid, 69 % coverage |

The same numbers in the open footprints:

| Source | Pin order | Lands (mm) | Row spacing (mm) | Thermal land (mm) | Vias |
|---|---|---|---|---|---|
| Ultra Librarian "RGF0040E-MFG" (AbhinavGarg90, WROFutureEngineer, shobhitsinha04) | 12-8-12-8 | 0.6 x 0.25 | 4.8 x 6.8 | 3.7 x 5.7 | 16 x 0.2 |
| Ultra Librarian "RGF0040E-IPC_A/B/C" (same repositories, UWMedTech) | 12-8-12-8 | 0.91 / 0.81 / 0.71 x 0.24 | 5.0 / 4.9 / 4.8 x 7.0 / 6.9 / 6.8 | 3.8 x 5.8 | none |
| Ultra Librarian 2023 "VQFN40_RGF_TEX", "QFN_A1VRGFR_TEX" (rich21044, steewbsd, johntron) | 12-8-12-8 | 0.71 to 0.91 x 0.25 | 4.8 to 5.0 x 6.8 to 7.0 | 3.81 x 5.79 | none |
| SamacSys "QFN50P500X700X100-41N-D" (williamthayer, sqrtmo) | 12-8-12-8 | 0.8 x 0.3 | 5.0 x 7.0 | 3.8 x 5.8 | none |
| Hand-made "SMD:MCF8316A" (dfieschko) | 12-8-12-8 | 0.6 x 0.25 | 4.8 x 6.8 | 3.7 x 5.7 | none |
| Hand-made "MCF8316D" (brown-studios, D variant, a built product) | 12-8-12-8 | 0.6 x 0.25 | 4.8 x 6.8 | 3.7 x 5.7 | 16 x 0.3 |
| Allegro footprint name in xxxlzjxxx | - | - | - | "5R7X3R7" = 5.7 x 3.7 | - |
| **dulatello08/neodrone (WRONG)** | 10-10-10-10 | 0.6 x 0.25 | 7.6 x 5.6 | 5.5 x 3.5 | none |
| **Ours, first revision** | **8-12-8-12** | 0.75 x 0.25 | 4.85 x 6.85 | 3.3 x 5.3 | 24 x 0.3 |

**Every difference between our footprint
`pwr.pretty/PWR_TI_RGF0040_VQFN-40_7x5mm_P0.5mm_EP5.3x3.3mm_ThermalVias.kicad_mod` and TI's drawing:**

| # | Ours | TI / agreed sources | Consequence |
|---|---|---|---|
| F1 | Pin 1 starts an 8-pad (5 mm) side: 1-8, 9-20, 21-28, 29-40 | Pin 1 starts a 12-pad (7 mm) side: 1-12, 13-20, 21-32, 33-40 | **Fatal.** The script `r10_tools/fp_compare.py` laid TI's land pattern over ours: the copper coincides within 0.025 mm when turned a quarter turn, and our pad number = TI pin + 8 (or + 28). Not one pin matches in either orientation. Example: the chip's VM pins 9-11 would sit on our pads 17-19 |
| F2 | Drawn lying down (7 mm along x), pin 1 at the top of the left short side | TI and all libraries draw it upright (5 mm along x), pin 1 at the top left on the long side | Redraw in TI's orientation so that the JLCPCB rotation check compares like with like |
| F3 | Lands 0.75 x 0.25 mm, centres 3.425 / 2.425 mm from the middle | 0.6 x 0.25 mm, centres 3.4 / 2.4 mm | Harmless: ours reach 0.1 mm further out and 0.05 mm further in. Either is fine; TI's numbers are the safe default |
| F4 | Thermal land 5.3 x 3.3 mm, chosen smaller than an assumed 5.5 x 3.5 mm pad | The chip's pad is 5.7 x 3.7 mm nominal (5.6-5.8 x 3.6-3.8); TI's land is 5.7 x 3.7 mm | Not a fault: ours solders 83 % of the pad area [est.] and leaves 0.40 mm to the lands instead of TI's 0.25 mm. For heat, 5.5 x 3.5 mm (0.30 mm gap) or TI's 5.7 x 3.7 mm is better; check JLCPCB's solder-mask web rule for the chosen gap |
| F5 | 24 vias, 0.3 mm drill, 0.8 mm grid, open, partly under the paste windows | 16 vias of 0.2 mm in TI's example; "filled, plugged or tented" if under paste | Order plugged vias, or keep paste windows clear of the holes. More and larger vias are good for heat |
| F6 | Paste: 6 windows of 1.4 x 1.2 mm, 58 % | 12 windows of 1.05 x 1.15 mm, 69 %, 0.125 mm stencil | Acceptable; TI's pattern is the reference |
| F7 | Footprint text: "pad about 5.5 x 3.5 mm (UNCONFIRMED)", "8/12/8/12 split follows from the pin table" | - | Correct the text with the new footprint |

**The symbol `MCF8316A_RGF` in `pwr.kicad_sym`:** all 41 pin numbers and names agree with the datasheet (compared
by script, no difference). Only its description text needs updating: "22-25 NC (from the MCT8316A table)" and
"36/37/39 NC and 38 SOX (TI forum post)" are now confirmed by the datasheet itself.

**What the corrected pin order means for the layout.** The first revision placed the chip assuming that VM, the
grounds and the three outputs fill one long side. In fact:
- left long side, top to bottom: DVDD, DGND, FB_BK, GND_BK, SW_BK, CPL, CPH, CP, VM, VM, VM, PGND: the DVDD
  capacitor, the buck parts, both charge-pump capacitors and the VM decoupling all want to sit along this side,
  with the 100 nF VM capacitor between pins 9-11 and pin 12 at the corner;
- bottom short side: the three motor outputs with two PGND pins between them (only 4 mm of edge for the motor
  current);
- right long side, bottom to top: DRVOFF, four NC, AGND, AVDD (its capacitor here), SPEED/WAKE, FG, SDA, SCL,
  EXT_WD;
- top short side: EXT_CLK, DIR, BRAKE, NC, NC, SOX, NC, nFAULT.
TI's own layout picture [DS figure 10-1] shows exactly this arrangement.

### 2.4 The first-revision statements, checked one by one

Statements in `pcb/power_board/DESIGN.md` section 3.7 and `STATUS.md`, against the datasheet copy and the sources.

**Right (now confirmed):**

| Statement | Confirmed by |
|---|---|
| VQFN-40 RGF, 0.5 mm pitch, pad 41 is ground | DS drawings |
| All pin numbers and names of the table in 3.7 (1 DVDD ... 40 nFAULT) | DS table 5-1; 3 to 5 sources per pin |
| Pins 22-25 NC (was "unconfirmed, from the MCT8316A table") | DS table 5-1 |
| Pins 36, 37, 39 NC and 38 SOX (was "forum post; the EVM schematic differs") | DS table 5-1; the EVM is pre-production |
| DRVOFF high = all six switches off, the chip does not sleep | DS 7.3.2.1, 7.5.1 |
| BRAKE is active high | DS table 5-1 |
| FG and nFAULT are open-drain outputs needing pull-ups (1.8 to 5 V) | DS table 5-1, table 8-1 |
| CPH-CPL 47 nF rated twice VM; CP-VM 1 uF 16 V; AVDD and DVDD 1 uF with 0.7 to 1.3 uF effective (DVDD 0.6 to 1.3 uF) | DS table 8-1 |
| VM: 0.1 uF plus bulk of 10 uF or more | DS table 8-1 |
| The buck parts must be fitted; the chip takes its own supply from the buck output | DS 7.3.3.6: a buck under-voltage resets the chip |
| Buck options 47 uH, 22 uH, 22 ohm; output voltage and current limit are register settings | DS table 7-1; GD_CONFIG2 (BUCK_SEL, BUCK_CL, BUCK_PS_DIS, BUCK_DIS) |
| Speed by PWM duty or by I2C; with DEV_MODE = sleep a low SPEED pin puts the chip to sleep whatever I2C says; factory setting is standby | DS 7.3.8.3, 7.4.1, table 8-3 |
| I2C address 0x01; control word bit 23 read, 22 CRC, 21-20 length (00 = 16, 01 = 32, 10 = 64 bit), 19-16 section, 15-12 page, 11-0 address | DS 7.6.2.1, tables 7-8, 7-9; AN662; four drivers |
| Logic inputs 6 V absolute maximum, open-drain pull-up up to 5.5 V; TA -40 to 125 C, TJ -40 to 150 C | DS 6.1, 6.3 |
| 95 mohm high plus low side, 8 A peak, 4.5 to 35 V | DS 6.3, 6.5 (95 typ., 125 max. at 25 C; 140 typ., 185 max. at 150 C) |
| DVDD 1.55 V (1.4 to 1.65 V) | DS 6.5 |
| LCSC number C3681167 for MCF8316A1VRGFR | A parts-catalogue snapshot on GitHub (`Averyy/pcbparts-mcp`); stock and price not confirmed |
| Address 0x01 is in the reserved I2C range and scanners may skip it | A builder's log: Linux SMBus tools refuse it (`rich21044` changelog) |

**Wrong or to be changed:**

| Statement | What is true | Action |
|---|---|---|
| "Pins 1-8 on the left short side ... the only split consistent with the pin groups found" | Pins 1-12 are on a long side (F1 above) | Redraw the footprint; redo placement and routing round U6 |
| "about 5.5 x 3.5 mm exposed pad" | 5.7 x 3.7 mm nominal | Correct; choose the land (F4) |
| L2 = 22 uH on the buck | Allowed by TI only with the 0.15 A current limit (BUCK_CL = 1), but the chip leaves the factory with 0.6 A (BUCK_CL = 0) and 5.0 V | Fit 22 ohm (EVM default) or 47 uH; see 3.3 |
| "22 uH for 0-50 mA (the datasheet says 20 mA)"; "47 uH for 0-200 mA"; "22 ohm for 0-40 mA" | DS table 7-1: 47 uH 170 mA, 22 uH 20 mA, 22 ohm 10 mA, each minus the AVDD load | Use the datasheet numbers |
| "one search summary marked 47 uH 'not supported' at 3.3 V and 4 V in some column" | The column is "AVDD power sequencing" (feeding the 3.3 V regulator from the buck), not the inductor. The 22 uH and 22 ohm rows of that column look swapped in the datasheet itself | Leave BUCK_PS_DIS as the factory left it |
| DIR "tied to GND: the default direction" | DS: an unused DIR goes to AVDD through 10 k. Tied low it simply selects the order A-C-B | 10 k to AVDD; fix the direction with DIR_INPUT or by swapping two leads |
| BRAKE, EXT_WD, EXT_CLK tied straight to ground (R35-R38 removed) | DS: unused BRAKE through 10 k to ground. (The C and D datasheets allow a direct tie.) EXT_WD and EXT_CLK have no rule; they have 100 k pull-downs | Restore 10 k on BRAKE; EXT_WD, EXT_CLK may stay on ground |
| "internal pull-downs not found" | 100 kohm on the logic inputs, 1 Mohm on SPEED/WAKE; none stated for DRVOFF | Keep external resistors where the state matters |
| nFAULT only on a test pad, "the ESP32 reads the same information over I2C" | Reading over I2C while the motor turns is the one thing to avoid with the A variant (section 6, T4) | Bring nFAULT to the controller if possible; otherwise treat missing FG pulses as the fault signal and read the registers after stopping |
| AVDD capacitor "10 uF in one revision, 1 uF in another" | 1 uF (rev. C) | 1 uF |

**Still open:**

| Statement | State |
|---|---|
| "0x60 on pre-release 'APL' parts" | Not seen in any source here. Irrelevant for production parts; if 0x01 does not answer, scan all addresses [AN662] |
| "whether an unpowered MCF8316A clamps the bus" | Only the standard I2C footnote in the datasheet. Keep the isolator; measure once on the bench |
| "if the chip's FG output idles LOW when the motor is stopped" | TI's tuning guide: with FG_CONFIG = 0, FG is "released high" in sleep or standby; the datasheet: FG is high during a motor lock. So it should not mask the spare blower's tach. Check on the bench |
| Heat figures (0.5 to 1.0 W, junction 137 to 145 C at a 125 C plate) | Not re-checked here. New data for the calculation: junction-to-pad 2.0 K/W, junction-to-board 7.3 K/W, junction-to-air 25.7 K/W on TI's board; warning at 170 C typ. (160 min.), shutdown at 185 C typ. (175 min.) [DS 6.4, 6.5] |

---

## 3. The application circuit, as TI draws it and as the open designs build it

### 3.1 In plain words

The chip needs few outside parts: capacitors on its supply, two capacitors for its charge pump (which makes the
gate voltage for the upper switches), one capacitor on each of its two internal regulators (3.3 V "AVDD" for its
analogue side and for outside pull-ups; 1.5 V "DVDD" for its logic), and the parts of a small step-down regulator
("buck") which the chip uses to feed itself. Pull-up resistors go on the two I2C lines and on the two open-drain
outputs (FG, nFAULT). Everything else is optional.

TI's datasheet figure 8-1 and table 8-1 and TI's evaluation-board schematic are the references. Of the ten open
A-variant boards found, only a few follow them completely; the differences are instructive and are listed in 3.6.

### 3.2 Part by part

| Part | TI datasheet [DS table 8-1] | TI evaluation board [EVM] | Open designs (A variant) | For our board (VM = 9.0 V) |
|---|---|---|---|---|
| VM bypass | 0.1 uF X5R/X7R, rated twice VM, VM to PGND | 100 nF 100 V | 100 nF 50 V everywhere | 100 nF 50 V X7R 0402/0603 between pins 9-11 and pin 12 |
| VM bulk | 10 uF or more, rated twice VM | 10 uF 63 V (plus the supply's own) | 2 x 100 uF (xxxlzjxxx, 24 V), 330 uF 50 V (rich21044), 4 x 100 uF 16 V (sqrtmo), 3 x 10 uF + 0.1 uF per chip (steewbsd), 4 x 10 uF + 680 uF (Minuet, D) | 2 to 3 x 10 uF 25 V X7R 1206 within a few mm, plus the step-up converter's output capacitors. 25 V parts: the chip can lift VM when the motor is braked (section 6, T17) |
| Charge pump, CP to VM | 1 uF X5R/X7R 16 V | 1 uF 16 V | 1 uF (16 to 50 V) everywhere | 1 uF X7R 25 V or 50 V at pins 8-9 |
| Charge pump, CPH to CPL | 47 nF X5R/X7R, rated twice the pin voltage | 47 nF 50 V | 47 nF 50 V everywhere | 47 nF X7R 50 V at pins 6-7 |
| AVDD | 1 uF, 6.3 V or more; 0.7 to 1.3 uF effective at 3.3 V | 1 uF 6.3 V to AGND | 1 uF everywhere | 1 uF X7R 10 V or 16 V (0603) to pin 26 |
| DVDD | 1 uF, 4 V or more; 0.6 to 1.3 uF effective at 1.5 V | 1 uF 6.3 V | 1 uF everywhere | 1 uF X7R 6.3 V or more to pin 2 |
| Buck | inductor or resistor from SW_BK to the output; output capacitor to GND_BK; FB_BK on the output | 22 ohm fitted; 47 uH and 22 uH footprints empty; 22 uF 10 V; FB_BK joined to the output | see 3.3 | 22 ohm + 22 uF 10 V; see 3.3 |
| SDA, SCL pull-ups | 5.1 k to a 1.8 to 3.3 V supply | 10 k to AVDD, 0 ohm in series | to AVDD: 5 k (rich21044), 5.1 k (steewbsd), 10 k (sqrtmo); to an outside 3.3 V: 4.7 k (xxxlzjxxx), 3.3 k (Minuet, D) | 4.7 k to AVDD on the chip side of the isolator |
| FG, nFAULT pull-ups | 5.1 k to a 1.8 to 5 V supply | FG 5.1 k to AVDD; nFAULT through an LED and 1 k from the buck output | 4.7 k to 10 k to AVDD or to 3.3 V | FG: the 10 k of FAN_TACH (through the 470 ohm) is enough; nFAULT 10 k to AVDD |
| SPEED/WAKE | PWM, analogue voltage or frequency | potentiometer on AVDD or outside signal | straight from a processor pin, or through 100 ohm (sqrtmo); 10 k pull-down (Minuet) | controller PWM through 1 k to 10 k, 100 k to ground |
| DRVOFF | optional input | switch, 10 k to AVDD / 10 k to ground | to ground (steewbsd, Minuet); 10 k or 5.1 k to ground (sqrtmo, AbhinavGarg90, WRO); pull-up to 3.3 V with a processor pin (xxxlzjxxx 4.7 k, dulatello08 10 k); processor pin only; or left open (two boards) | 10 k to AVDD and the enable transistor to ground (first revision) |
| BRAKE | high = brake; unused: 10 k to PGND | switch | 10 k to ground (several boards), processor pin, or ground (Minuet) | 10 k to ground; override in the register (BRAKE_INPUT) |
| DIR | unused: 10 k to AVDD | switch | 10 k to AVDD (johntron), 10 k to ground (xxxlzjxxx), processor pin, ground (Minuet) | 10 k to AVDD; override in the register (DIR_INPUT) |
| EXT_CLK, EXT_WD | optional inputs | test points | open on most boards; EXT_CLK 10 k to ground (sqrtmo) or ground (Minuet); EXT_WD to a processor pin (Minuet uses the watchdog) | ground |
| SOX (38) | optional output | to the processor | open, header or test point | open or test pad |
| Pins 36, 37, 39 | NC, open | (DACOUT and ALARM on the pre-production board) | open on every production-symbol board | open |
| Pins 22-25 | NC, open | tied to AGND | open on most boards, grounded on two (AbhinavGarg90, Minuet) | open |
| Motor outputs | - | screw terminal | connector straight on the pins, no filter parts | wide copper from the short side to the motor pads |

### 3.3 The buck regulator: three modes, and which to build

What the buck is for: the chip's own low-voltage circuits are fed from the buck output (pin FB_BK). If that
voltage is missing or sags, the chip resets [DS 7.3.3.6, 7.3.3.7]. The parts are therefore not optional even if
nothing outside the chip uses the buck.

| Mode | Parts | Output current for outside loads [DS table 7-1] | Current-limit setting TI wants | Chip's own supply current at 24 V [DS 6.5] |
|---|---|---|---|---|
| Inductor 47 uH | 47 uH from SW_BK to the output, 22 uF to GND_BK | 170 mA minus the AVDD load | 600 mA (BUCK_CL = 0) | 8 mA standby, 11 mA running (typ.) |
| Inductor 22 uH | 22 uH, 22 uF | 20 mA minus the AVDD load | 150 mA (BUCK_CL = 1) | (as inductor) |
| Resistor 22 ohm | 22 ohm, 22 uF | 10 mA minus the AVDD load | 150 mA (BUCK_CL = 1) | 25 mA standby, 27 to 28 mA running (typ.) |
| Disabled, outside supply on FB_BK | - | - | - | Described by TI for the **D** variant only (note SLLA643, used by the Minuet board: FB_BK on its 3.3 V rail, SW_BK open). **Not established for the A variant: do not use** |

The settings that matter are in register GD_CONFIG2. **As delivered** [DS table 8-3; the same values were read back
from a real chip, section 5.4]: BUCK_SEL = 01b (5.0 V), BUCK_CL = 0 (0.6 A typ., 0.36 to 0.91 A), BUCK_DIS = 0
(enabled), BUCK_PS_DIS = 0. Output voltage choices: 3.3 V, 5.0 V, 4.0 V, 5.7 V. The buck regulates only with VM
above about 6 V (6.7 V for 5.7 V); below that the output follows VM [DS 6.5]. At 9.0 V there is headroom.

What each design does:

| Design | Buck parts | Comment |
|---|---|---|
| TI evaluation board | 22 ohm fitted, 47 uH / 22 uH optional, 22 uF 10 V | Works as delivered with the factory settings |
| rich21044 | 22 ohm, 22 uF 10 V | As the EVM |
| AbhinavGarg90 | 22 ohm, but the 1 uF capacitor sits on SW_BK and FB_BK has none | Looks like a drawing error |
| sqrtmo | resistor (value not written), 22 uF, 2-pin header on the output | As the EVM |
| xxxlzjxxx | 47 uH (SWPA5020S470), 2 x 10 uF 25 V, net named 5 V | TI's inductor mode |
| johntron | 47 uH and 22 ohm footprints in parallel, 22 uF 10 V | As the EVM |
| steewbsd, dulatello08 | 2.2 uH (and 1 uF) | Ten times below TI's smallest value: do not copy |
| WROFutureEngineer | 5.1 k from SW_BK to 3.3 V, FB_BK open | Wrong |
| dfieschko, murexrobotics, williamthayer | all three buck pins open | Against the datasheet |

**Recommendation.** Fit **22 ohm (1 %, size 1206, 0.25 W or more) from SW_BK to FB_BK and 22 uF 10 V X7R (or the first
revision's 2 x 10 uF 25 V) from FB_BK to GND_BK**, exactly TI's evaluation board (its drawing shows R9 = 22 ohm
fitted, both inductors marked "DNP", C2 = 22 uF 10 V), and leave GD_CONFIG2 at its factory value. Reasons:
- It is the combination TI ships, and two open boards use it; on both the chip answered over I2C (rich21044;
  sqrtmo, whose recorded register read-back equals the factory values).
- It needs no register write to be safe. TI's table asks for the 0.15 A limit with the resistor, and the chip
  arrives with 0.6 A; at VM = 9.0 V this does not matter, because the resistor itself cannot pass more than
  (9.0 V - 5.0 V) / 22 ohm = 0.18 A in regulation [calculation].
- There is no inductor to saturate (with the factory 0.6 A limit a small 22 uH part could).

The price is heat: the chip's own load of roughly 27 mA is dropped from 9 V to 5 V in the resistor, about
0.11 W on average [est.: 27 mA x 4 V; the 27 mA is TI's typical supply current in resistor mode at 24 V], in
pulses of up to 0.7 W. That is why the resistor should be a 1206 and not an 0402. If the heat matters, fit a
47 uH inductor with a saturation current of 1 A or more [est. from the 0.91 A maximum of the limit] instead; a
footprint that takes either part costs nothing. Keep the 22 uH only if the firmware is certain to write
BUCK_CL = 1 before the part can overheat, which nobody can promise for a first power-up.

The buck output is **5.0 V**: nothing else may hang on it unless it tolerates 5.7 V, and its capacitor must be a
10 V part or better. The first revision's "nothing outside the chip draws from it" is right.

### 3.4 Grounds

The chip has four kinds of ground pin (PGND 12, 15, 18; AGND 26; DGND 2; GND_BK 4) and the pad. The datasheet allows
at most 0.3 V between any of them [DS 6.1] and recommends [DS 10.1]: keep the power-stage return (PGND) apart from
the quiet circuits, connect "all non-power stage circuitry (including the thermal pad)" to AGND, optionally split
GND_BK, and join the grounds "through net-ties or wide resistors". TI's evaluation board has an AGND and a PGND
net joined at one point, with the pad on AGND. Most open designs simply use one ground net; a few use a second net
joined by a net-tie.

For our small four-layer board with a solid ground layer: one ground net; the pad and pins 2, 4, 26 tied to it at
the chip; pins 12, 15, 18 each with their own vias to the plane; and the VM capacitors returned next to pin 12 so
that the motor current loop stays out of the copper under the AVDD, DVDD and buck capacitors.

### 3.5 Supply range

- TI: 4.5 to 35 V operating, 40 V absolute maximum, 24 V typical; under-voltage lock-out rises at 4.4 V and falls
  at 4.2 V; the supply may not rise faster than 4 V per microsecond (absolute maximum) [DS 6.1, 6.3, 6.5].
- Open designs: 12 V nominal, 9 to 16 V (Minuet, D variant); 12 V (steewbsd); 12 to 16 V (sqrtmo, 16 V capacitors;
  jnavudu2 "16 V"); about 20 V battery (rich21044); 24 V (xxxlzjxxx, williamthayer). The closest case to ours is
  the MCF8315D fan driver of `daliebaa` at 9 V with a 7-pole-pair fan.
- **A fixed 9.0 V is inside every limit**: the 5.0 V buck needs more than 6 V; the switch resistance is at its
  normal value above 6 V; the 3.3 V controller's logic levels are valid on every input (high threshold 2.15 V,
  I2C 2.31 V) and the open-drain outputs may be pulled to 3.3 V.

### 3.6 What not to copy from the open designs

| Design | Fault found by reading its netlist |
|---|---|
| dulatello08/neodrone | Footprint with 10 pads per side (the chip has 12 + 8); 2.2 uH buck; I2C not connected |
| WROFutureEngineer | FG, SDA and SCL on one net; buck wired to 3.3 V through 5.1 k |
| williamthayer/DaisyBoards | Buck pins and the exposed pad unconnected |
| dfieschko/Breakouts, murexrobotics/electrical | Buck pins unconnected; DGND or VM nets wrong (murexrobotics is an archived draft with VM on ground) |
| johntron/astrophotography | Symbol without pins 2, 18, 21, 26 (those pads are unconnected); pull-ups marked "5R1" |
| steewbsd/honiq | 2.2 uH buck with 1 uF |
| AbhinavGarg90 (and shobhitsinha04) | Buck capacitor on the wrong side of the resistor; NC pins grounded (harmless) |
| rich21044 | FG and nFAULT drive LEDs from the 5 V buck output and had no pull-up to AVDD: the builder got no I2C answer until FG was pulled up (section 6, T11) |

None of these boards is reported, in its own repository, as running a motor well; the working references are TI's
evaluation board, the MikroElektronika click board (its schematic is not in the repository) and, for the D
variant, the Minuet fan controller.

---

## 4. The I2C protocol, as the working drivers implement it

### 4.1 In plain words

The chip does not use the common "register number, then data" style. Every message starts with the chip's
address and then **three bytes called the control word**, which say whether this is a read or a write, whether a
check byte (CRC) is used, how many data bytes follow (2, 4 or 8) and which memory location is meant. Data bytes
travel lowest byte first. To read, the controller sends address + control word, then starts again in read
direction and clocks the data out.

Settings live in two places: the **shadow registers** (working copies in the chip's RAM at 0x80 to 0xAE, lost when
power goes) and the **EEPROM** (permanent). At power-up the chip copies the EEPROM into the shadow registers. A
controller may write the shadow registers and run the motor from them without ever touching the EEPROM; a separate
command burns the shadow registers into the EEPROM.

### 4.2 The frame [DS 7.6.2; AN662]

| Item | Value |
|---|---|
| Target address | 7 bits, **0x01** as delivered (field I2C_TARGET_ADDR, DEVICE_CONFIG1 bits 26-20). A new address works only after it has been burned into the EEPROM **and** the chip has been power-cycled [AN662]. All chips answer at 0x01, so several chips on one bus need separate buses, a multiplexer, or one-by-one re-addressing |
| Control word | 24 bits, sent high byte first. Bit 23: 1 = read, 0 = write. Bit 22: CRC used. Bits 21-20: data length, 00 = 16 bit, 01 = 32 bit, 10 = 64 bit. Bits 19-16: memory section (0). Bits 15-12: memory page (0). Bits 11-0: address |
| Write | START, address + W, 3 control bytes, 2 / 4 / 8 data bytes **lowest byte first**, [CRC], STOP |
| Read | START, address + W, 3 control bytes, repeated START (or STOP and START), address + R, 2 / 4 / 8 data bytes lowest first, [CRC], STOP |
| 64-bit transfer | Two 32-bit registers in one message: the first four bytes belong to the address given, the next four to address + 2 |
| Addresses | Each address is a 16-bit location; 32-bit registers sit on even addresses 2 apart (0x80, 0x82, ...) |
| CRC | CRC-8, polynomial x^8 + x^2 + x + 1 (0x07), start value 0xFF, bits taken highest first, no final inversion. Over: the address byte with the write bit (address x 2), the 3 control bytes, the data; for a read also the address byte with the read bit (address x 2 + 1) before the data. Check value: the single byte 0x12 gives 0x8D [AN662]. A write with a wrong CRC is discarded by the chip |
| Examples [DS tables 7-10 to 7-12] | Write 0x1234ABCD to 0x80 with CRC: `02 50 00 80 CD AB 34 12 crc`. Read 0x80 with CRC: `02 D0 00 80`, restart, `03`, then `CD AB 34 12 crc`. Without CRC the first control byte is 0x10 (write) or 0x90 (read) |

The header `R10_mcf8316a_regs.h` reproduces these examples and the CRC check value in a compiled test.

### 4.3 Timing: the part that catches people

| Fact | Source |
|---|---|
| Standard mode (100 kHz) and fast mode (400 kHz) electrical timing are both specified | DS 6.6 |
| "For reliable communication, a 100-us delay should be used between every byte" | DS 7.6.2; AN662 (twice) |
| **The MCF8316A and MCT8316A do not support clock stretching**; all other chips of the family do (they hold the clock low for up to 4.66 ms) | AN662 section 3.1 |
| After the control word of a read, the chip needs time; the read request "may be NACK'd"; retry the read request alone, without resending the control word | DS 7.6.2.3 |
| On a NACK retry "a few times (recommended 5)" | AN662 |
| The chip buffers at most two requests; a third is NACK'd while it is busy | DS 7.6.2.5 |
| A 50 ns spike filter is always on; pin capacitance 10 pF; output fall time 250 ns at most | DS 6.5 |
| I2C works in standby (SPEED low, DEV_MODE = 0) and with DRVOFF high; it is **off in sleep mode**, together with AVDD | DS 7.4.1, 7.5.1 |

What this means: an ordinary I2C controller sends bytes back to back, with no pause. The newer chips cope by
stretching the clock; **the A variant cannot**, so the pause must come from the controller. Three ways are seen:

| Driver | Controller | Bus speed | Pause between bytes | Read method | CRC | Notes |
|---|---|---|---|---|---|---|
| MikroElektronika `brushless33.c` (A) | any mikroSDK board | 100 kHz | none | repeated START | on (default) | Verifies ISD_CONFIG by read-back; reads both fault registers with one 64-bit read at 0xE0 |
| `sdvcn/mcf8316_gui_stm32` (A; STM32 rewrite of TI's EVM firmware, works with TI's GUI) | STM32F401 | (project setting) | none (DMA transfers) | repeated START | optional | - |
| `hkesoglu/MCF8316A_GUI` (A) | ESP8266 (software I2C) | library default | none added | STOP, then read | off | - |
| `sqrtmo/MCF8316A_driver` (A) | RP2040, MicroPython | 50 kHz | 200 us between the write and the read; none inside a message | STOP, 200 us, read | off | 8-bit address only |
| `jnavudu2` (A) | ESP32-S3, ESP-IDF | 40 kHz | none | write only | off | Sends length code 00 with four bytes highest first: **wrong**, do not copy |
| `tettou771/MCF8316A_I2C` (A) | Arduino | - | 100 us (one place) | - | optional | Says itself: unfinished, untested |
| `daliebaa/mcf8315d-esp32c3-driver` (MCF8315D) | **ESP32-C3** | 80 kHz hardware, or bit-banged | bit-bang option with exactly 100 us after every byte | repeated START | optional | 5 retries; 9 clock pulses at boot to free a stuck bus; hardware-I2C timeout above 5 ms because the D chip stretches |
| `Toxicable` mcf8316d / mcf8329a notes (D) | ESP32, ESPHome | 50 kHz recommended | none possible with the framework | - | - | Notes rising NACK counts while the motor ramps |
| `ToGit09`, `jeremie5/ozealis` (C, D) | Teensy, ESP32 | - | 100 us after every byte | - | - | - |

So three A-variant drivers work with plain back-to-back bytes at 100 kHz or below, and TI nevertheless asks for
the pause. **For our firmware:** do the MCF8316A transfers with a small bit-banged routine on the same two pins
(the ESP32-C3 example above is a ready pattern): about 50 kHz, 100 us pause after every byte, CRC on, every
write read back and compared (ignoring bit 31, section 5.4), up to 5 retries on a NACK, and 9 clock pulses at
start-up if SDA is stuck low. Use the ESP32's hardware I2C for the other chips on the cable, never at the same
moment. This costs about 3 ms per transfer (about 0.15 s to write and read back all 24 settings registers) and removes the one timing risk TI names. **Whether plain 100 kHz
hardware I2C is reliable on our board is UNCONFIRMED** and worth five minutes on the bench.

Pull-ups: TI draws 5.1 k; the designs use 3.3 k to 10 k. With our isolator, 4.7 k to AVDD on the chip side and
4.7 k on the cable side give rise times inside the 1,000 ns of standard mode (the head board's figure: 440 ns
with 110 pF).

### 4.4 EEPROM: write, read back, burn [DS 7.6.1]

| Step | How |
|---|---|
| Change settings for this power cycle only | Write the shadow registers 0x80 to 0xAE (32 bit each). They act at once (MikroElektronika, sqrtmo and TI's GUI work this way). **Only with the motor stopped** |
| Burn shadow registers into the EEPROM | Write **0x8A500000** to register 0xEA (bit 31 EEPROM_WRT + key 0xA5 in bits 27-20), wait **100 ms** |
| Copy the EEPROM back into the shadow registers | Write **0x40000000** to register 0xEA (bit 30), wait 100 ms, then read 0x80 to 0xAE |
| Limits | "EEPROM write and read operations only when the motor is not spinning". Endurance 1,000 cycles over the full temperature range, 20,000 up to 85 C; retention 10 years at 150 C, 100 years at 25 C [DS 6.5] |
| Parity | Bit 31 of every shadow register is a parity bit. A factory chip read back by `sqrtmo` shows the datasheet's default values with bit 31 set wherever needed to make the number of ones even: **the chip keeps this bit itself**. TI's own example values are written with bit 31 = 0. When comparing a read-back with what was written, mask bit 31 |

Register 0xEA is called DEV_CTRL in the A datasheet, "ALGO_CTRL1" in TI's A tuning guide and in the C and D
datasheets; the address and the two commands are the same.

**Recommendation: do not burn the EEPROM at all in the product firmware.** The fan board's supply is switched off
whenever the fan is off, so the controller must talk to the chip after every power-up anyway. Let it write the 24
shadow registers each time (about 0.15 s) and leave the EEPROM as delivered. Advantages: the factory content has
MAX_SPEED = 0, and with MAX_SPEED = 0 the speed reference is clamped to zero whatever the SPEED pin does
[DS 7.3.8, note 2], so a chip that was never configured does not run the motor; nothing wears out; and a wrong value can never be made permanent (section 6, T8 reports two chips lost after EEPROM
writes). Burn the EEPROM only if stand-alone running without the controller is ever wanted.

### 4.5 Faults: read and clear

| Item | Value |
|---|---|
| Fault flag | nFAULT pin low (also low for a few ms at power-up and power-down) |
| Fault registers | GATE_DRIVER_FAULT_STATUS at 0xE0 (bit 31 = any driver fault; over-current per switch, over-voltage, over-temperature warning and shutdown, buck and charge-pump faults) and CONTROLLER_FAULT_STATUS at 0xE2 (bit 31 = any controller fault; motor lock kinds, current-limit locks, MPET and IPD faults, bus under- and over-voltage). One 64-bit read at 0xE0 returns both (MikroElektronika does this) |
| Clear | Write 0x20000000 (CLR_FLT, bit 29) to 0xEA; 0x10000000 (bit 28) also clears the retry counter. MikroElektronika writes 0x30000000 |
| What the chip does on a fault | Set per fault in FAULT_CONFIG1/2 and GD_CONFIG1: latch with the outputs off, retry after a time, or report only [DS table 7-5] |
| State of the algorithm | ALGORITHM_STATE at 0x210: 0 idle, 6 align, 7 open loop, 8 and 9 closed loop, 0xE fault, 0xF to 0x18 parameter measurement |

### 4.6 Speed command

| Way | How | Scaling |
|---|---|---|
| **PWM on SPEED/WAKE (recommended)** | PIN_CONFIG.SPEED_MODE = 1; PERI_CONFIG1.SPEED_RANGE_SEL = 0 for 325 Hz to 95 kHz input | Speed reference = duty x MAX_SPEED. Below 1 % the motor stops. Input resolution about 13 bits at 3.5 to 7 kHz, 9 bits at 60 to 95 kHz [DS 6.5]: use about 5 kHz. High level above 2.2 V |
| I2C | Either PIN_CONFIG.SPEED_MODE = 2 ("register override", permanent), or set bit 31 (OVERRIDE) of ALGO_CTRL1 at **0xEC**; the command is DIGITAL_SPEED_CTRL, bits 30-16 of 0xEC | 15 bits; full scale 32767 = 100 % (stated for the C and D chips; implied for the A: UNCONFIRMED in the A text) |
| Analogue | SPEED_MODE = 0 (the factory setting): 0 to 3 V on the pin | 3.0 V = 100 % |
| Frequency | SPEED_MODE = 3 | INPUT_MAXIMUM_FREQ = 100 % |

MAX_SPEED (CLOSED_LOOP4 bits 13-0) = electrical Hz x 6. Our fan: 4,300 to 6,750 rpm = 502 to 788 Hz electrical
(7 pole pairs); the 12,000 rpm test = 1,400 Hz. With MAX_SPEED = 9000 (1,500 Hz) these are 33.4 %, 52.5 % and 93.3 %
duty. TI's recommended range ends at 1,500 Hz [DS table 8-2] although the field could hold 2,730 Hz;
MikroElektronika's example runs an A2212 motor with MAX_SPEED = 1,400 Hz.

### 4.7 Speed read-back

| Way | How |
|---|---|
| **FG pin (recommended)** | One pulse per FG_DIV electrical cycles (CLOSED_LOOP1 bits 11-8; 0 and 1 both mean every cycle). With FG_DIV = 1 and 7 pole pairs: rpm = FG frequency x 60 / 7; with FG_DIV = 7: one pulse per turn. FG_SEL chooses whether pulses appear in open loop too (0), only in closed loop (1), or in open loop for the first start only (2). During a motor lock FG stays high; with FG_CONFIG = 0 it is released high in standby [TG] |
| I2C | SPEED_FDBK at 0x752 and FG_SPEED_FDBK at 0x216: speed in Hz = value / 2^27 x MAX_SPEED in Hz. Reference: SPEED_REF_CLOSED_LOOP at 0x5CC, same scaling |
| Other read-backs | VM_VOLTAGE at 0x478: volts = value x 60 / 2^27. BUS_CURRENT 0x410, phase currents 0x43E to 0x442, ID, IQ: amperes = value / 2^27 x 1.25 in the register text (no driver checks this against an instrument: section 6, T22). ALGO_STATUS 0xE4 bits 31-16: output voltage in % = value x 100 / 32767 |

These RAM addresses are for the **A variant only** (the C and D chips use others, section 5.2).

### 4.8 Motor-parameter measurement (MPET) [DS 7.3.13; TG]

What it is: the chip measures the motor's resistance, inductance and back-EMF constant itself, and estimates
speed-loop gains from the wheel's inertia. It does this before a start, whenever it is asked or whenever a needed
value is zero.

| Item | Value |
|---|---|
| Start by command | Write ALGO_CTRL2 at **0xEE**: bit 5 MPET_CMD together with bit 4 MPET_R, bit 3 MPET_L, bit 2 MPET_KE, bit 1 MPET_MECH (what to measure) |
| Start automatically | Any non-zero speed command while MOTOR_RES, MOTOR_IND, MOTOR_BEMF_CONST, SPD_LOOP_KP or SPD_LOOP_KI is zero. The factory content has all of these at zero |
| What happens | Short current pulses for R and L (the IPD routine), then an open-loop run to 15 to 50 % of MAX_SPEED (MPET_OPEN_LOOP_SPEED_REF) with a set current, then a coast during which the back-EMF is read. TI: "around 10-15 seconds". As delivered: 1 A, 25 % of MAX_SPEED, 20 Hz/s (the fastest choice), so the time grows with MAX_SPEED: about 19 s at 1,500 Hz [calculation] |
| Results | MTR_PARAMS at 0xE6: bits 31-24 resistance code, 23-16 back-EMF code, 15-8 inductance code (the same codes as the settings, section 5.3). ALGO_STATUS_MPET at 0xE8: bits 31-28 done flags for R, L, Ke, mechanics; bits 27-24 the PWM frequency the chip recommends. Gains: CURRENT_PI at 0xF0 and SPEED_PI at 0xF2 (bits 31-22 Kp, 21-12 Ki) |
| Use the results | Bit 0 of 0xEE (MPET_WRITE_SHADOW) copies them into the shadow registers; fields that were zero use the measured values anyway. Our firmware should read them once on the bench and then carry them as constants |
| Faults | MPET_IPD_FAULT (no motor, or MPET_IPD_CURRENT_LIMIT too low), MPET_BEMF_FAULT (the motor stalled in the open-loop run: raise MPET_OPEN_LOOP_CURR_REF, lower MPET_OPEN_LOOP_SLEW_RATE; or back-EMF below STAT_DETECT_THR in the coast) [TG 3.6] |

---

## 5. The register map

### 5.1 In plain words

The chip is set up through 24 settings registers of 32 bits each (the "shadow registers", addresses 0x80 to 0xAE,
backed by the EEPROM), is commanded through three control registers (0xEA, 0xEC, 0xEE), and reports through fault
and status registers (0xE0 to 0xE8, 0xF0, 0xF2) and a long list of read-only internal values (0x210 to 0x756).
Each settings register is cut into bit fields: one field for the PWM frequency, one for the maximum speed, and so
on. Most fields are small code numbers that stand for a value from a table (for example code 0xA = 60 kHz).

`R10_mcf8316a_registers.csv` lists all 70 registers and 366 fields with their codes; `R10_mcf8316a_regs.h` has
the same as C definitions. Both were produced by script from the register chapter of the datasheet copy and then
compared with the two drivers that define bit fields:

| Check | Result |
|---|---|
| Register addresses: datasheet against MikroElektronika (66 names) and sqrtmo (70 names) | all agree |
| Also against pfostenberg (A list), hkesoglu (26), jnavudu2 (24), tettou771 (shadow registers) | all agree |
| tettou771 RAM registers ("MOTOR_SPEED 0xEC", "DC_BUS_CURRENT 0xF0", "DEVICE_ID 0x1E2", run and brake bits in DEV_CTRL) | **contradict the datasheet**; that library calls itself untested. Do not use |
| Bit fields: MikroElektronika masks | 237 of 242 agree. Slips: CSA_GAIN mask 1 bit instead of 2; MIN_VM_MOTOR and MIN_VM_MODE merged; EXT_CLK_EN and EXT_CLK_CONFIG merged |
| Bit fields: sqrtmo layouts | 272 of 273 agree. Slip: INPUT_MAXIMUM_FREQ given as bits 36-30 |
| Factory content: datasheet table 8-3 against a chip read-back recorded by sqrtmo | all 24 registers equal in bits 30-0; bit 31 is the chip's own parity bit |

### 5.2 The registers, and how the A differs from C and D

| Address | Register | What it sets | Drivers that define it at this address | C variant | D variant |
|---|---|---|---|---|---|
| 0x80 | ISD_CONFIG | What to do if the motor is already turning at start (detect, resynchronise, brake, reverse) | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x80 other fields | 0x80 other fields |
| 0x82 | REV_DRIVE_CONFIG | Reverse-drive ramp and active-braking limits | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x82 other fields | 0x82 same fields |
| 0x84 | MOTOR_STARTUP1 | Start method (align, double align, IPD, slow first cycle), align time and current | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x84 other fields | 0x84 other fields |
| 0x86 | MOTOR_STARTUP2 | Open-loop current and ramp, hand-over to closed loop | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x86 other fields | 0x86 same fields |
| 0x88 | CLOSED_LOOP1 | Acceleration, PWM frequency and modulation, FG output, voltage-surge guard, dead-time compensation | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x88 other fields | 0x88 other fields |
| 0x8A | CLOSED_LOOP2 | Stop method, motor resistance and inductance codes | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x8A other fields | 0x8A same fields |
| 0x8C | CLOSED_LOOP3 | Back-EMF constant code, current-loop gains | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x8C other fields | 0x8C same fields |
| 0x8E | CLOSED_LOOP4 | Speed-loop gains, maximum speed | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x8E other fields | 0x8E same fields |
| 0x90 | FAULT_CONFIG1 | Current limits and what to do at a lock | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x90 other fields | 0x90 other fields |
| 0x92 | FAULT_CONFIG2 | Which lock detectors are on, supply voltage window, retry count | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0x92 other fields | 0x92 other fields |
| 0x94 | SPEED_PROFILES1 | Speed-profile tables (not needed: profile mode off) | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | named REF_PROFILES there | named REF_PROFILES there |
| 0x96 | SPEED_PROFILES2 | as above | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | named REF_PROFILES there | named REF_PROFILES there |
| 0x98 | SPEED_PROFILES3 | as above | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | named REF_PROFILES there | named REF_PROFILES there |
| 0x9A | SPEED_PROFILES4 | as above | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | named REF_PROFILES there | named REF_PROFILES there |
| 0x9C | SPEED_PROFILES5 | as above | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | named REF_PROFILES there | named REF_PROFILES there |
| 0x9E | SPEED_PROFILES6 | as above | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | named REF_PROFILES there | named REF_PROFILES there |
| 0xA0 | INT_ALGO_1 | Initial-speed-detect timing, auto hand-over, MPET settings | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xA0 other fields | 0xA0 other fields |
| 0xA2 | INT_ALGO_2 | Slow closed-loop ramp, braking slew, MPET selections | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xA2 other fields | 0xA2 other fields |
| 0xA4 | PIN_CONFIG | Speed input mode, BRAKE pin use | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xA4 other fields | 0xA4 other fields |
| 0xA6 | DEVICE_CONFIG1 | I2C address, pin 38 output, bus voltage range | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xA6 other fields | 0xA6 other fields |
| 0xA8 | DEVICE_CONFIG2 | Sleep or standby, clock source, watchdog | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xA8 other fields | 0xA8 other fields |
| 0xAA | PERI_CONFIG1 | Bus current limit, DIR pin use, PWM input range, spread spectrum, self test | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xAA other fields | 0xAA other fields |
| 0xAC | GD_CONFIG1 | Slew rate, over-voltage and over-current protection, current-sense gain | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xAC other fields | 0xAC other fields |
| 0xAE | GD_CONFIG2 | Buck regulator settings, driver delay compensation | MikroE, sqrtmo, pfostenberg, hkesoglu, jnavudu2, tettou771 | 0xAE other fields | 0xAE other fields |
| 0xE0 | GATE_DRIVER_FAULT_STATUS | Driver faults (read) | MikroE, sqrtmo, pfostenberg, tettou771 | 0xE0 other fields | 0xE0 other fields |
| 0xE2 | CONTROLLER_FAULT_STATUS | Controller faults (read) | MikroE, sqrtmo, pfostenberg, tettou771 | 0xE2 other fields | 0xE2 other fields |
| 0xE4 | ALGO_STATUS | Output voltage magnitude (read) | MikroE, sqrtmo, tettou771 | (not read out of the C text) | 0xE4 other fields |
| 0xE6 | MTR_PARAMS | Measured motor parameters (read) | MikroE, sqrtmo, tettou771 | (not read out of the C text) | 0xE6 same fields |
| 0xE8 | ALGO_STATUS_MPET | MPET done flags (read) | MikroE, sqrtmo, tettou771 | (not read out of the C text) | 0xE8 same fields |
| 0xEA | DEV_CTRL | EEPROM write and read commands, clear faults, watchdog tickle | MikroE, sqrtmo, pfostenberg, hkesoglu, tettou771 | 0xEA is named ALGO_CTRL1 there; other fields | as C |
| 0xEC | ALGO_CTRL1 | I2C speed command and debug forcing | MikroE, sqrtmo, pfostenberg, hkesoglu | 0xEC is named ALGO_DEBUG1 there; other fields | as C |
| 0xEE | ALGO_CTRL2 | MPET commands, debug forcing | MikroE, sqrtmo, pfostenberg | 0xEE is named ALGO_DEBUG2 there; other fields | as C |
| 0xF0 | CURRENT_PI | Current-loop gains in use (read) | MikroE, sqrtmo, pfostenberg | 0xF0 other fields | 0xF0 other fields |
| 0xF2 | SPEED_PI | Speed-loop gains in use (read) | MikroE, sqrtmo, pfostenberg | 0xF2 other fields | 0xF2 other fields |

Useful read-only values (the CSV has all 36); note that their addresses differ in every variant:

| RAM variable (read only) | A address | C address | D address |
|---|---|---|---|
| ALGORITHM_STATE | 0x210 | 0x190 | 0x18E |
| FG_SPEED_FDBK | 0x216 | 0x196 | 0x194 |
| BUS_CURRENT | 0x410 | 0x410 | 0x40C |
| PHASE_CURRENT_A | 0x43E | 0x440 | 0x444 |
| VM_VOLTAGE | 0x478 | 0x476 | 0x47C |
| ID | 0x4E4 | 0x4E2 | 0x4EC |
| IQ | 0x4E6 | 0x4E4 | 0x4EE |
| SPEED_REF_CLOSED_LOOP | 0x5CC | 0x5D4 | 0x5D2 |
| SPEED_FDBK | 0x752 | 0x75A | 0x782 |
| THETA_EST | 0x756 | 0x75E | 0x786 |

"Other fields" means that at least one bit field has another position, width or meaning (compared by script on
the three datasheets). **Rule: a driver or a register dump is usable only for the variant it was written for.**
The ESPHome component `brown-studios/esphome-mcf8316`, `Toxicable/esphome-components` and the Minuet firmware
are D-variant code; `CrystalKeck27/mcf8316c-rs`, `JuKimpfler`, `jagersefriz` and `ToGit09` are C-variant code.

### 5.3 The fields we need

Codes are in the CSV (column `value_codes`); the most used are given here. All [DS 7.7, 7.8].

| Purpose | Register.field (bits) | Notes and codes |
|---|---|---|
| **Motor resistance** | CLOSED_LOOP2.MOTOR_RES (15-8) | Table code for the resistance from one phase terminal to the star point = half the terminal-to-terminal value. 0 = measure by MPET. 0x01 = 0.006 ohm ... 0x3E = 0.135 ohm ... 0xFF = 20 ohm (256-step table in the header) |
| **Motor inductance** | CLOSED_LOOP2.MOTOR_IND (7-0) | Same table read in mH: 0x01 = 6 uH, 0x05 = 10 uH, 0x0A = 15 uH, 0x0F = 20 uH, 0x14 = 30 uH. Half the terminal-to-terminal value (measured at 1 kHz [TG]) |
| **Back-EMF constant** | CLOSED_LOOP3.MOTOR_BEMF_CONST (30-23) | Same table x 100 in mV/Hz: 0x01 = 0.6 ... 0x13 = 2.8 ... 0xFF = 2000. TI's definition: peak terminal-to-terminal back-EMF x electrical period / sqrt(3) |
| **Maximum speed** | CLOSED_LOOP4.MAX_SPEED (13-0) | Electrical Hz x 6. 100 % command = this speed. Many other settings are a percentage of it. 0 (factory) = motor never runs |
| **PWM frequency** | CLOSED_LOOP1.PWM_FREQ_OUT (18-15) | 0 = 10 kHz, then 5 kHz steps: 6 = 40, 8 = 50, 0xA = 60, 0xC = 70, 0xD = 75 kHz |
| Modulation | CLOSED_LOOP1.PWM_MODE (14) | 0 continuous (less ripple, more switching loss), 1 discontinuous |
| Dead time | not a setting in the A register map | Set by the slew rate: 500 ns typ. at 200 V/us, 650 ns at 125, 1100 ns at 50, 1800 ns at 25 [DS 6.5]. DEADTIME_COMP_EN (CLOSED_LOOP1 bit 2) corrects the distortion. (The tuning guide's "MCC_DEAD_TIME" is not in the rev. C map) |
| Slew rate | GD_CONFIG1.SLEW_RATE (27-26) | 0 = 25, 1 = 50, 2 = 125 (the register text says 150), 3 = 200 V/us |
| **Current limits** | FAULT_CONFIG1.ILIMIT (30-27), LOCK_ILIMIT (22-19), HW_LOCK_ILIMIT (26-23); MOTOR_STARTUP1.ALIGN_OR_SLOW_CURRENT_ILIMIT (20-17); MOTOR_STARTUP2.OL_ILIMIT (30-27); PERI_CONFIG1.BUS_CURRENT_LIMIT (25-22) with its enable bit 21 | One scale for all: 0 = 0.125 A, 1 = 0.25, 2 = 0.5, 3 = 1.0, 4 = 1.5, 5 = 2.0, 6 = 2.5, 7 = 3.0, 8 = 3.5, 9 = 4.0, A = 4.5, B = 5.0, C = 5.5, D = 6.0, E = 7.0, F = 8.0 A (peak phase current). Hardware over-current trip: 16 A typ. (GD_CONFIG1.OCP_LVL) |
| **Start-up method** | MOTOR_STARTUP1.MTR_STARTUP (30-29) | 0 align, 1 double align, 2 IPD (position found by current pulses), 3 slow first cycle. Align time (24-21): 0 = 10 ms ... 6 = 500 ms, 8 = 1 s, B = 3 s; align current ramp (28-25) |
| **Open-loop ramp** | MOTOR_STARTUP2.OL_ACC_A1 (26-23), OL_ACC_A2 (22-19), AUTO_HANDOFF_EN (18), OPN_CL_HANDOFF_THR (17-13) | A1: 6 = 25, 7 = 50, 8 = 75, 9 = 100, A = 250, B = 500 Hz/s. Hand-over to closed loop automatic (by back-EMF, minimum INT_ALGO_1.AUTO_HANDOFF_MIN_BEMF) or at a percentage of MAX_SPEED |
| **Closed-loop mode** | CLOSED_LOOP1.SPEED_LOOP_DIS (1); CL_ACC (29-25), CL_DEC (23-19), CL_DEC_CONFIG (24) | Speed loop on (0, normal) or off (1 = the command sets current, "torque mode"). The A has no power-control mode (the C and D have more modes). Acceleration codes: A = 100, B = 200, D = 400, 13 = 1000 Hz/s |
| Speed-loop gains | CLOSED_LOOP3.SPD_LOOP_KP (2-0) + CLOSED_LOOP4.SPD_LOOP_KP (30-24), SPD_LOOP_KI (23-14); current loop CLOSED_LOOP3.CURR_LOOP_KP (22-13), KI (12-3) | 0 = let the chip calculate. **Zero speed gains make the chip run its measurement routine at every start** |
| **FG output** | CLOSED_LOOP1.FG_SEL (13-12), FG_DIV (11-8), FG_CONFIG (7), FG_BEMF_THR (6-4) | See 4.7 |
| **Faults and retries** | FAULT_CONFIG1.MTR_LCK_MODE (6-3), LOCK_ILIMIT_MODE (18-15), LCK_RETRY (10-7), LOCK_ILIMIT_DEG (14-11); FAULT_CONFIG2.HW_LOCK_ILIMIT_MODE (18-15), HW_LOCK_ILIMIT_DEG (14-11), LOCK1/2/3_EN (30-28), AUTO_RETRY_TIMES (2-0), MIN_VM_MOTOR (10-8), MAX_VM_MOTOR (6-4); GD_CONFIG1.OCP_MODE (9-8), OVP_EN (18), OVP_SEL (19), OTW_REP (16) | Modes: 0-3 latch (outputs off, recirculate, high-side brake, low-side brake); 4-7 retry after LCK_RETRY up to AUTO_RETRY_TIMES, then latch; 8 report only; 9 and above disabled. Retries: 0 = no limit, 1 = 2, 2 = 3, 3 = 5 ... 7 = 20 |
| **Brake and stop** | PIN_CONFIG.BRAKE_INPUT (3-2), BRAKE_PIN_MODE (5); CLOSED_LOOP2.MTR_STOP (30-28), MTR_STOP_BRK_TIME (27-24), BRAKE_SPEED_THRESHOLD (19-16) | BRAKE_INPUT: 0 pin, 1 always brake, 2 never brake. MTR_STOP: 0 coast, 1 recirculate, 2 low-side brake, 3 high-side brake, 4 active spin-down, 5 align brake |
| DRVOFF | pin only | No register. High = coast; over-current protection is inactive meanwhile; I2C stays alive [DS 7.5.1] |
| Direction | PERI_CONFIG1.DIR_INPUT (20-19) | 0 pin, 1 A-B-C, 2 A-C-B |
| **Buck** | GD_CONFIG2.BUCK_SEL (22-21), BUCK_CL (23), BUCK_PS_DIS (24), BUCK_DIS (20), BUCK_SR (25) | 3.3 / 5.0 / 4.0 / 5.7 V = 0 / 1 / 2 / 3; limit 0 = 600 mA, 1 = 150 mA. Factory: code 1 = 5.0 V, 600 mA limit, buck on. Leave it there (section 3.3) |
| Speed input | PIN_CONFIG.SPEED_MODE (1-0); PERI_CONFIG1.SPEED_RANGE_SEL (9); DEVICE_CONFIG2.SLEEP_ENTRY_TIME (15-14), DEV_MODE (11) | See 4.6. SLEEP_ENTRY_TIME 0 = 50 us, 1 = 200 us, 2 = 20 ms, 3 = 200 ms: it must be longer than the longest low time of the PWM |
| Voltage surge guard | CLOSED_LOOP1.AVS_EN (3) | 1 = the chip slows a deceleration so that the motor does not push energy back into VM |
| Never touch | PERI_CONFIG1.SELF_TEST_ENABLE (17); reserved bits | See section 6, T8 |

### 5.4 Complete register sets found in the sources

Five complete sets of the 24 settings registers were found (file `r10_tools/configs.py` holds them with their
origin). The factory set is confirmed twice: the datasheet prints it, and `sqrtmo/MCF8316A_driver/defaults.py`
records the same values as read from a chip.

| Address | Register | Factory content [DS table 8-3; chip read-back] | TI tuning-guide start values [TG table 3-1] | MikroElektronika, A2212/13T 1000KV | sqrtmo base set, A2212 1000KV | pfostenberg example (motor not named) | **P1 first-bench proposal [est.]** |
|---|---|---|---|---|---|---|---|
| 0x80 | ISD_CONFIG | 0x64738C20 | 0x44638C20 | 0x74610C0E | 0x44638C20 | 0x44630C0E | **0x6472CC20** |
| 0x82 | REV_DRIVE_CONFIG | 0x28200000 | 0x283AF064 | 0x28300000 | 0x283AF064 | 0x283AF064 | **0x28200000** |
| 0x84 | MOTOR_STARTUP1 | 0x0B6807D0 | 0x0B6807D0 | 0x0F080DD0 | 0x4B688DC0 | 0x0B6807D0 | **0x0AC807D0** |
| 0x86 | MOTOR_STARTUP2 | 0x2306600C | 0x23066000 | 0x23066000 | 0x23066000 | 0x23066000 | **0x2C86600C** |
| 0x88 | CLOSED_LOOP1 | 0x0D3201B5 | 0x0C3181B0 | 0x1C9981B4 | 0x673181BC | 0x061981B4 | **0x175D113C** |
| 0x8A | CLOSED_LOOP2 | 0x1BAD0000 | 0x1AAD0000 | 0x4ADD320F | 0x1AAD430A | 0x4AFF4908 | **0x1BAD3E0A** |
| 0x8C | CLOSED_LOOP3 | 0x00000000 | 0x00000000 | 0x1800000A | 0x07800002 | 0x2480200A | **0x00000000** |
| 0x8E | CLOSED_LOOP4 | 0x00000000 | 0x0000012C | 0x218720D0 | 0x2B8AC708 | 0x2187CBB8 | **0x00002328** |
| 0x90 | FAULT_CONFIG1 | 0x3EC80106 | 0x5FE80206 | 0x1FE80206 | 0x5FF80206 | 0x1FE80206 | **0x47DA2926** |
| 0x92 | FAULT_CONFIG2 | 0x70D00888 | 0x74000000 | 0x74000000 | 0x7E000000 | 0x74000000 | **0x70C23C9A** |
| 0x94 | SPEED_PROFILES1 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | **0x00000000** |
| 0x96 | SPEED_PROFILES2 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | **0x00000000** |
| 0x98 | SPEED_PROFILES3 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | **0x00000000** |
| 0x9A | SPEED_PROFILES4 | 0x000D0000 | 0x00000000 | 0x00000000 | 0x000D0000 | 0x00000000 | **0x000D0000** |
| 0x9C | SPEED_PROFILES5 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | **0x00000000** |
| 0x9E | SPEED_PROFILES6 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | 0x00000000 | **0x00000000** |
| 0xA0 | INT_ALGO_1 | 0x2433407D | 0x00B3407D | 0x00B2407D | 0x00B163D5 | 0x00B3407D | **0x2433407D** |
| 0xA2 | INT_ALGO_2 | 0x000001A7 | 0x000001A7 | 0x000001A7 | 0x000001A7 | 0x000001A7 | **0x000001A7** |
| 0xA4 | PIN_CONFIG | 0x00000000 | 0x00000000 | 0x00000001 | 0x00000001 | 0x00000001 | **0x00000009** |
| 0xA6 | DEVICE_CONFIG1 | 0x00101462 | 0x00000000 | 0x00100000 | 0x00100000 | 0x00100000 | **0x00101460** |
| 0xA8 | DEVICE_CONFIG2 | 0x4000F00F | 0x0000B000 | 0x0000B000 | 0x0000B000 | 0x0000B000 | **0x4000F00F** |
| 0xAA | PERI_CONFIG1 | 0x41C01F00 | 0x40000000 | 0x40000000 | 0x40000000 | 0x40000000 | **0x41C81D00** |
| 0xAC | GD_CONFIG1 | 0x1C450100 | 0x00000100 | 0x00000100 | 0x00000100 | 0x00000100 | **0x1C4D0100** |
| 0xAE | GD_CONFIG2 | 0x00200000 | 0x00200000 | 0x00200000 | 0x00200000 | 0x00200000 | **0x00200000** |

The sqrtmo set is the base that its `main.py` then changes field by field for the same A2212 motor (13.8 uH and
0.110 ohm terminal to terminal, 14 poles, per its `motor_info.txt`): resistance code 0x42, inductance 0x0A,
back-EMF 0x0F, MAX_SPEED 2600 (433 Hz), IPD start with 2.5 A, closed-loop acceleration 1000 Hz/s, lock modes
"retry". The `jnavudu2` set is the factory set copied with typing errors (one value has nine hex digits) and is
left out. TI's tuning-guide set has the I2C address field at 0: **never burn it as it stands.**

The same sets decoded, for the fields that matter:

| Setting | Register.field | Factory | TI tuning guide | MikroE A2212 | sqrtmo A2212 (base) | pfostenberg | **P1 proposal [est.]** |
|---|---|---|---|---|---|---|---|
| Maximum speed | CLOSED_LOOP4.MAX_SPEED | 0 = 0 Hz | 300 = 50 Hz | 8400 = 1400 Hz | 1800 = 300 Hz | 3000 = 500 Hz | **9000 = 1500 Hz** |
| Motor resistance, phase to centre | CLOSED_LOOP2.MOTOR_RES | 0 (measure) | 0 (measure) | 0.09 ohm (0x32) | 0.16 ohm (0x43) | 0.19 ohm (0x49) | **0.135 ohm (0x3E)** |
| Motor inductance, phase to centre | CLOSED_LOOP2.MOTOR_IND | 0 (measure) | 0 (measure) | 20 uH (0x0F) | 15 uH (0x0A) | 13 uH (0x08) | **15 uH (0x0A)** |
| Back-EMF constant | CLOSED_LOOP3.MOTOR_BEMF_CONST | 0 (measure) | 0 (measure) | 8.6 mV/Hz (0x30) | 2 mV/Hz (0x0F) | 19 mV/Hz (0x49) | **0 (measure)** |
| Speed-loop Kp, lower 7 bits of the code (the upper 3 bits sit in CLOSED_LOOP3 and are 2 in the three working sets: Kp = 0.033, 0.043, 0.033) | CLOSED_LOOP4.SPD_LOOP_KP | 0x0 | 0x0 | 0x21 | 0x2B | 0x21 | **0x0** |
| Speed-loop Ki code (Ki = 0.028, 0.043, 0.031 in the three working sets) | CLOSED_LOOP4.SPD_LOOP_KI | 0x0 | 0x0 | 0x21C | 0x22B | 0x21F | **0x0** |
| PWM frequency | CLOSED_LOOP1.PWM_FREQ_OUT | 30 kHz | 25 kHz | 25 kHz | 25 kHz | 25 kHz | **60 kHz** |
| Modulation | CLOSED_LOOP1.PWM_MODE | continuous | continuous | continuous | continuous | continuous | **continuous** |
| Dead-time compensation | CLOSED_LOOP1.DEADTIME_COMP_EN | Enable | Disable | Enable | Enable | Enable | **Enable** |
| Slew rate | GD_CONFIG1.SLEW_RATE | 200 V/us | 25 V/us | 25 V/us | 25 V/us | 25 V/us | **200 V/us** |
| Speed input | PIN_CONFIG.SPEED_MODE | analogue | analogue | PWM duty | PWM duty | PWM duty | **PWM duty** |
| Start method | MOTOR_STARTUP1.MTR_STARTUP | Align | Align | Align | IPD | Align | **Align** |
| Align time | MOTOR_STARTUP1.ALIGN_TIME | 3 s | 3 s | 1 s | 3 s | 3 s | **500 ms** |
| Align current | MOTOR_STARTUP1.ALIGN_OR_SLOW_CURRENT_ILIMIT | 1.5 A | 1.5 A | 1.5 A | 1.5 A | 1.5 A | **1.5 A** |
| Align current ramp | MOTOR_STARTUP1.ALIGN_SLOW_RAMP_RATE | 25 A/s | 25 A/s | 100 A/s | 25 A/s | 25 A/s | **25 A/s** |
| Open-loop current | MOTOR_STARTUP2.OL_ILIMIT | 1.5 A | 1.5 A | 1.5 A | 1.5 A | 1.5 A | **2.0 A** |
| Open-loop ramp A1 | MOTOR_STARTUP2.OL_ACC_A1 | 25 Hz/s | 25 Hz/s | 25 Hz/s | 25 Hz/s | 25 Hz/s | **100 Hz/s** |
| Open-loop ramp A2 | MOTOR_STARTUP2.OL_ACC_A2 | 0.0 Hz/s^2 | 0.0 Hz/s^2 | 0.0 Hz/s^2 | 0.0 Hz/s^2 | 0.0 Hz/s^2 | **0.0 Hz/s^2** |
| Automatic hand-over to closed loop | MOTOR_STARTUP2.AUTO_HANDOFF_EN | on | on | on | on | on | **on** |
| Closed-loop acceleration | CLOSED_LOOP1.CL_ACC | 20 Hz/s | 20 Hz/s | 500 Hz/s | 1000 Hz/s | 5 Hz/s | **200 Hz/s** |
| Deceleration | CLOSED_LOOP1.CL_DEC_CONFIG | by CL_ACC | by CL_DEC | by CL_DEC | by CL_ACC | by CL_DEC | **by CL_ACC** |
| Voltage-surge guard (AVS) | CLOSED_LOOP1.AVS_EN | Disable | Disable | Disable | Enable | Disable | **Enable** |
| Stop method | CLOSED_LOOP2.MTR_STOP | recirculation | recirculation | active spin-down | recirculation | active spin-down | **recirculation** |
| Current limit (torque loop) | FAULT_CONFIG1.ILIMIT | 3.0 A | 5.0 A | 1.0 A | 5.0 A | 1.0 A | **3.5 A** |
| Lock current limit (measured) | FAULT_CONFIG1.LOCK_ILIMIT | 4.0 A | 6.0 A | 6.0 A | 8.0 A | 6.0 A | **5.0 A** |
| Lock current limit (comparator) | FAULT_CONFIG1.HW_LOCK_ILIMIT | 6.0 A | 8.0 A | 8.0 A | 8.0 A | 8.0 A | **8.0 A** |
| At a lock | FAULT_CONFIG1.MTR_LCK_MODE | latch | latch | latch | latch | latch | **retry, then latch** |
| Retry time | FAULT_CONFIG1.LCK_RETRY | 1 s | 3 s | 3 s | 3 s | 3 s | **1 s** |
| Retries | FAULT_CONFIG2.AUTO_RETRY_TIMES | No Limit | No Limit | No Limit | No Limit | No Limit | **3** |
| Abnormal back-EMF threshold | FAULT_CONFIG2.ABNORMAL_BEMF_THR | 40% | 10% | 10% | 10% | 10% | **40%** |
| FG output in | CLOSED_LOOP1.FG_SEL | open loop and closed loop | open loop and closed loop | open loop and closed loop | open loop and closed loop | open loop and closed loop | **only closed loop** |
| FG divider | CLOSED_LOOP1.FG_DIV | 0x1 | 0x1 | 0x1 | 0x1 | 0x1 | **0x1** |
| BRAKE pin | PIN_CONFIG.BRAKE_INPUT | pin | pin | pin | pin | pin | **ignore pin, no brake** |
| DIR pin | PERI_CONFIG1.DIR_INPUT | pin | pin | pin | pin | pin | **ignore pin, A-B-C** |
| PWM input range | PERI_CONFIG1.SPEED_RANGE_SEL | 10 Hz to 325 Hz | 325 Hz to 95 kHz | 325 Hz to 95 kHz | 325 Hz to 95 kHz | 325 Hz to 95 kHz | **325 Hz to 95 kHz** |
| Device mode | DEVICE_CONFIG2.DEV_MODE | standby | standby | standby | standby | standby | **standby** |
| Sleep or standby entry time | DEVICE_CONFIG2.SLEEP_ENTRY_TIME | 200 ms | 20 ms | 20 ms | 20 ms | 20 ms | **200 ms** |
| Over-voltage stop | GD_CONFIG1.OVP_EN | enabled | disabled | disabled | disabled | disabled | **enabled** |
| Over-voltage level | GD_CONFIG1.OVP_SEL | 34 V typ. | 34 V typ. | 34 V typ. | 34 V typ. | 34 V typ. | **22 V typ.** |
| Over-current | GD_CONFIG1.OCP_MODE | retry | retry | retry | retry | retry | **retry** |
| Buck voltage | GD_CONFIG2.BUCK_SEL | 5.0 V | 5.0 V | 5.0 V | 5.0 V | 5.0 V | **5.0 V** |
| Buck current limit | GD_CONFIG2.BUCK_CL | 600 mA | 600 mA | 600 mA | 600 mA | 600 mA | **600 mA** |
| I2C address | DEVICE_CONFIG1.I2C_TARGET_ADDR | 0x1 | 0x0 | 0x1 | 0x1 | 0x1 | **0x1** |


What the working sets teach:
- Everyone starts from TI's tuning-guide values and changes only the motor data, the speed input, the current
  limits and the ramps. All four keep the tuning guide's gate-driver word (GD_CONFIG1 = 0x00000100: slew rate
  25 V/us, over-voltage stop and temperature-warning flag off, and two reserved bits cleared that are set in the
  factory content) and the factory buck word (GD_CONFIG2 = 0x00200000).
- Our proposal keeps the **factory** gate-driver word instead (200 V/us, protections on, reserved bits as
  delivered), with only the over-voltage level lowered. Reason: at 60 kHz the period is 16.7 us, and the 25 V/us
  setting brings 1.8 us of dead time (3.4 us at most) against 0.5 us at 200 V/us [DS 6.5]. If radio interference
  from the fast edges is a problem, 125 V/us (0.65 us) is the next step.
- **MikroElektronika's example for an A2212 outrunner (12 slots, 14 poles, like our motor) is set up for
  MAX_SPEED = 1,400 Hz**, at 25 kHz PWM, with a 1 A torque limit. 1,400 Hz is that motor's no-load speed at 12 V
  and is our 12,000 rpm test point (the task sheet says 1,402 Hz); the repository does not say what speed was
  reached.
- The back-EMF constants entered for the same A2212 motor type differ by a factor of four (8.6 against
  2.0 mV/Hz; TI's formula with 1,000 rpm/V and 7 pole pairs gives 4.9 mV/Hz). The chip tolerates a wrong value
  badly (abnormal back-EMF faults): measure it.

### 5.5 Our motor, and a first-bench register set (proposal, untested)

Motor: FlyFishRC Flash 2004 1800KV, 12 slots, 14 poles (7 pole pairs), about 0.27 ohm terminal to terminal, tens of
microhenries, a light fan wheel; 4,300 to 6,750 rpm in use, 12,000 rpm test limit, 0.6 to 2.1 A rms; VM 9.0 V.

| Quantity | Value | How found |
|---|---|---|
| Electrical frequency | rpm x 7 / 60: 502 Hz at 4,300 rpm, 788 Hz at 6,750 rpm, 1,400 Hz at 12,000 rpm | calculation |
| MAX_SPEED | 9000 (1,500 Hz) for the test firmware; the commands are then 33.4 %, 52.5 %, 93.3 % | calculation; 1,500 Hz is the top of TI's recommended range |
| MOTOR_RES | 0x3E (0.135 ohm) in the proposal | Half of the task sheet's 0.27 ohm. Research note R6 estimates 0.18 ohm cold (0.15 to 0.22); copper gains 0.393 % per kelvin, so 0.18 ohm cold is 0.27 ohm about 125 K warmer [calculation]. **A cold motor on the bench will then need about 0x32 (0.090 ohm)**: enter half of what is measured at the temperature of the test, and for the product a value from the middle of the working temperature range (for example 0x39 = 0.110 ohm) |
| MOTOR_IND | about 0x05 to 0x14 (10 to 30 uH per phase); 0x0A (15 uH) in the proposal | GUESS (note R6 assumes about 37 uH between terminals = 18 uH per phase, also an estimate); measure with an LCR meter. TI's table starts at 6 uH per phase: a motor below that is outside the range |
| MOTOR_BEMF_CONST | about 0x13 (2.8 mV/Hz) | est.: 60 / (sqrt(3) x 1800 x 7) = 2.75 mV/Hz (2.9 with the six-step correction 1.047 used in note R6); inside TI's range (0.6 to 2000). Measure by MPET or with an oscilloscope |
| Peak phase current | 2.1 A rms = 3.0 A peak | calculation; ILIMIT 3.5 A (code 8) |
| Back-EMF against the supply | about 6.7 V terminal-to-terminal peak at 12,000 rpm, 3.8 V at 6,750 rpm [est. from 1800 rpm/V] | below 9.0 V, so a coasting motor cannot charge VM. For driving, a rough sum here gives about 7.5 V needed at 12,000 rpm and 3 A; the fuller calculation of research note R6 (cold magnets, supply path, 95 % of VM usable) gives **9.0 V: no margin at the test point**. A sagging supply shows first there. The chip has an over-modulation switch (CLOSED_LOOP1 bit 30, off as delivered) that yields up to about 10 % more voltage at the price of current distortion [est., textbook figure; untested] |
| Current ripple | of the order of 1 to 2 A peak to peak at 60 kHz if the phase inductance is 10 to 20 uH, and twice that at 30 kHz [est., rough: VM x PWM period / (7 x L)] | reason for 60 kHz or more and for a comparator limit (HW_LOCK_ILIMIT) well above the working current |
| FG frequency with FG_DIV = 1 | equal to the electrical frequency: rpm = FG x 60 / 7 | calculation |

The proposal below is the factory content with named fields changed (the script `r10_tools/p1_start.py` builds
it and prints every field; reserved bits keep their factory values). **It is a starting point for the bench, not
a tested configuration.** The values are in the tables of 5.4 (last column) and in the header as
`MCF8316A_P1_START_*`. The reasons:

| Choice | Why |
|---|---|
| PWM speed input, 325 Hz to 95 kHz range, standby mode, 200 ms entry time | Section 4.6; a low duty must not be taken for "stop" |
| BRAKE and DIR pins overridden in the registers | The pins then cannot upset the motor whatever they are wired to |
| Align start, 500 ms, 1.5 A; open loop 2.0 A, 100 Hz/s; automatic hand-over | TI: IPD suits heavy rotors, not light fan wheels [TG 4.3.4]; a similar 9 V fan needed a fast open-loop ramp (`daliebaa`: slow ramps slip) |
| 60 kHz, continuous modulation, 200 V/us | Low-inductance motor; `daliebaa`'s 7-pole-pair fan tripped the comparator limit below 50 kHz |
| Comparator limit 8 A with 7 us filter, measured lock limit 5 A with 2.5 ms filter | The factory filters (1 us, 0.05 ms) are tripped by ripple on low-inductance motors (`Toxicable` notes, D variant) |
| Locks: retry after 1 s, three tries, then latch with the outputs off | A blocked wheel must end in "off" |
| AVS on, recirculation stop, over-voltage stop at 22 V, VM window 6 to 20 V | The step-up converter cannot take energy back |
| FG only in closed loop, one pulse per electrical cycle | The controller sees "really running" on a wire |
| Motor resistance and inductance entered, back-EMF and loop gains zero | First run: the chip measures the back-EMF constant and the load (about 20 s with these settings, section 6, T14). Then read the results (4.8) and put them in as constants, so that later starts skip the measurement |
| Buck, speed profiles, watchdog, self test: untouched. Gate driver: the factory word with only the over-voltage level lowered | No working set changes the buck word; for the gate-driver word see the note under the tables of 5.4 |

Bench order: (1) read all 24 registers and compare with the factory column; (2) write the proposal, read back;
(3) SPEED at 20 % with a current-limited supply; (4) read faults and measured parameters after stopping;
(5) tune ramps and limits; only then (6) the wheel, and (7) the 12,000 rpm test.

---

## 6. Known traps

For each trap: what goes wrong, where it was seen and how sure it is, and what our board or firmware should do.
The numbers are fixed, because other sections cite them. [board] = a matter for the layout or schematic,
[firmware] = for the ESP32 code, [bench] = to be settled at the first power-up.

**T1. The pads are numbered from a long side.** [board]
- Goes wrong: a footprint that starts pin 1 on a short side has all copper in the right place and every number
  wrong. The chip is destroyed or dead at first power-up.
- Seen: our first revision (section 2.3, F1). One public design has another wrong footprint (`dulatello08/neodrone`:
  10 pads on each of the four sides). How sure: TI's drawing plus six footprint families from four makers.
- Do: redraw from TI's land pattern, re-place and re-route round the chip. In JLCPCB's placement preview check that
  the pin-1 dot of the chip picture lies on pad 1 and that pad 1 is the first pad of a **long** side. (TI's reel
  carries the part with pin 1 in tape quadrant 1 [DS]; assembly houses sometimes need a rotation correction.)

**T2. Pins 36, 37, 39 and 22 to 25 are "no connection", but not all of them are dead.** [board]
- Goes wrong: grounding them or using them as routing islands. On the 2021 evaluation board, on pre-production
  parts and on the C and D chips, 36, 37 and 39 are outputs (two analogue monitor outputs and an alarm). The A
  register map still has an "alarm pin disable" bit (PERI_CONFIG1 bit 8). It is set at the factory, but TI's
  tuning-guide values and all four working register sets clear it, that is, they switch the alarm pin on. Some
  of that circuit may therefore exist in our chip too.
- How sure: production datasheet table 5-1 + two library sources for "NC"; the history from four other sources.
- Do: no track on 36, 37, 39 (a test pad is allowed); pin 38 (SOX) open or a test pad, it has no signal assigned
  as delivered (PIN_38_CONFIG = 0). Pins 22 to 25: leave open as the datasheet says (TI's own board grounds them, so a
  solder bridge to the neighbouring ground pin 26 does no harm).

**T3. Three chip generations share the name and the package.** [purchasing, firmware]
- Goes wrong: an MCF8316C or MCF8316D is fitted, or code written for them is used. The pins fit, the registers do
  not: same addresses, other bit fields (section 5.2). The motor chip then gets nonsense settings.
- Seen: the Minuet fan controller ("not compatible with any other revisions of the MCF8316 chip because they
  have substantially different register layouts"); the ESPHome component's README says the same and points to a
  TI forum page on production parts (FAQ 1066777, not readable from here).
- Do: order exactly **MCF8316A1VRGFR** (LCSC C3681167 in a catalogue snapshot; the D chip is C42453588). The chip
  is marked "MCF83 / 16A1V" [DS packaging page]. Bench step 1 (read all 24 registers, compare with the factory
  column of 5.4) doubles as an identity check. Never paste register values from D-variant projects.

**T4. I2C traffic while the motor turns can stop the A variant.** [firmware, bench]
- Goes wrong: the motor stops, or the chip stops answering, when registers are read during running.
- Seen: `pfostenberg/MCF8316Json2C` readme (January 2024): "The MCF8316A has a silicon bug ... The only way reported
  is not to use I2C at all when the motor is spinning. No stable change of RPM via I2C", citing TI forum thread
  1085557 ("driver stops working while reading register with I2C") and a fix "with MCF8316C". A student team
  (`jnavudu2`): "After the chips start moving the motors, the I2C bus can't read without stopping the motors".
  `tettou771` repeats it (untested library). For the newer chips a tuning log notes missed acknowledges that rise
  while the motor ramps (`Toxicable`, MCF8329A). How sure: three repositories, none verified here; TI's forum
  could not be read. **UNCONFIRMED but cheap to respect.**
- Do: the first-revision wiring already suits it. Configure over I2C at standstill; command speed with PWM on
  SPEED/WAKE; read speed from FG; after a fault, stop, wait for standstill, then read the fault registers. On the
  bench, test it once on purpose (read 0xE0 ten times a second for ten minutes at speed) so that we know.
  If telemetry during running is ever needed, the D chip fits the same footprint with pins 36 to 39 open (to be
  checked against the D datasheet) but needs other firmware.

**T5. The A variant cannot stretch the clock.** [firmware]
- Goes wrong: bytes sent back to back are missed while the chip is busy; reads return a "not acknowledged".
- How sure: TI's note SLLA662 and the datasheet ("a 100-us delay should be used between every byte").
- Do: section 4.3 (pause of 100 us after every byte, or proof on the bench that plain 100 kHz works; CRC on; read
  back every write; five retries).

**T6. Address 0x01 is a reserved I2C address.** [firmware]
- Goes wrong: bus scanners and some libraries skip or refuse it; the chip seems absent. All chips of the family
  answer at 0x01, so two of them cannot share a bus as delivered.
- Seen: `rich21044` (Linux SMBus tools refuse 0x01); `jnavudu2` (three chips, needed a bus switch). ESP32 code
  works with it (`daliebaa` on an ESP32-C3; MikroElektronika on many controllers).
- Do: do not "scan"; probe by reading a register. Nothing on the board. Our other chips sit far away (INA219 from
  0x40, ADS1115 from 0x48, AW9523B from 0x58, LIS2DH12 0x18 or 0x19 [recalled, check each datasheet]).

**T7. The address is itself a setting.** [firmware]
- Goes wrong: DEVICE_CONFIG1 written without the address field. TI's tuning-guide table prints DEVICE_CONFIG1 =
  0x00000000, which means address 0; burned into the EEPROM and power-cycled, the chip would answer only at
  address 0x00.
- How sure: [DS] field I2C_TARGET_ADDR; [AN662]: a new address takes effect after an EEPROM write and a power cycle.
- Do: every value written to 0xA6 must contain 0x00100000 (the header's values do). Another reason never to burn.

**T8. EEPROM writes can end a chip.** [firmware]
- Goes wrong: (a) writing while the motor turns; (b) wearing the memory out: 1,000 write cycles guaranteed over
  the full temperature range, 20,000 up to 85 C [DS]; (c) a wrong value made permanent.
- Seen: a user report (issue 72724 in the tracker of a command-line coding-assistant tool, July 2026): two
  MCF8316A chips were lost during bring-up. The cause given there: the power-up self test, switched on by a flag
  in the EEPROM, set a fault that could not be cleared, and with one gate-driver setting the EEPROM was damaged by
  the next write. The same report corrects two wrong beliefs: MAX_SPEED is "raw / 6 = Hz" (as here), and a current
  limit read from a summary instead of the datasheet was wrong by a factor of 40. How sure: one user, mechanism
  not confirmed by TI. It costs nothing to respect.
- Do: no EEPROM burning in the product firmware (section 4.4). Never set PERI_CONFIG1.SELF_TEST_ENABLE. Change
  registers by read, modify, write, and keep reserved bits as read (the header has a RESERVED mask per register).
  Take every code from the CSV or the datasheet, never from memory.

**T9. A factory-fresh chip does not turn the motor.** [firmware]
- Goes wrong: PWM is applied and nothing happens.
- Why: as delivered MAX_SPEED = 0 (speed reference clamped to zero), the speed input is "analogue", the PWM input
  range is 10 to 325 Hz, and all motor data are zero [DS table 8-3, decoded; equal to a chip read-back].
- Seen: `JuKimpfler` ("motor unresponsive due to all-zero EEPROM defaults", C chip); `daliebaa` loads all settings
  at every power-up for this reason and notes that a PWM frequency outside the selected input range is ignored,
  "the most common reason for PWM applied, motor not turning" (translated).
- Do: write the 24 registers after every power-up, read them back, then start the PWM.

**T10. Standby, sleep and waking.** [firmware]
- Goes wrong: in sleep mode the 3.3 V regulator, the buck, the charge pump and the I2C interface are off; the
  chip does not answer until SPEED/WAKE goes high (3 to 5 ms) [DS 7.4.1, 6.5]. In PWM mode a low level longer
  than SLEEP_ENTRY_TIME counts as "stop".
- Seen: `jnavudu2`: no acknowledge at all, later "we needed to initialize the motor drivers by sending a pulse
  of 100% duty cycle to the Speed/Wake pin"; `JuKimpfler` (pulse SPEED/WAKE before PWM); `daliebaa` (the D-type
  chip sleeps after 200 ms of silence and I2C is lost; its firmware keeps 1 % duty to stay awake).
- Do: keep DEV_MODE = 0 (standby: I2C alive with SPEED low; the factory setting). Sleep would save nothing,
  because the fan board's supply is switched off with the fan. Keep SLEEP_ENTRY_TIME = 200 ms (factory). After
  the supply comes up wait about 50 ms [est.] before the first transfer, and retry.

**T11. FG must see a pull-up whenever the chip is powered.** [board]
- Goes wrong: a builder got no I2C answer at all, then wrote: "apparently FG needs to be pulled up to AVDD but
  thats not specifically mentioned in the Datasheet" (`rich21044` changelog, December 2023). His schematic has only
  a light-emitting diode with 1.5 k from the 5 V buck output on FG and on nFAULT, which cannot pull a pin fully
  high. The datasheet does list 5.1 k pull-ups on FG and nFAULT among the external parts [DS table 8-1].
- How sure: one report; why FG should matter for I2C is not explained anywhere.
- Do: the first revision already has it (FG through 470 ohm to FAN_TACH, 10 k to +3V3_SW). Keep +3V3_SW present
  whenever VM is present; never hang an LED or any load to ground on FG or nFAULT.

**T12. The buck regulator.** [board]
- Goes wrong: (a) parts left out: the chip resets, because it feeds itself from the buck output [DS]; three open
  boards leave the pins open and one ties them through 5.1 k. (b) A 22 uH part with the factory 0.6 A limit
  (TI: 0.15 A for 22 uH). (c) 2.2 uH copied from two open boards. (d) Selecting 5.7 V: the same datasheet gives
  FB_BK an absolute maximum of 5.75 V and the 5.7 V setting a tolerance up to 6.2 V. (e) Feeding other parts from
  the buck: it is 5.0 V as delivered and has 10 mA to spare with the resistor.
- Do: section 3.3 (22 ohm 1206 + 22 uF, factory settings; nothing else on that net).

**T13. Starting a low-inductance motor.** [firmware, bench]
- Goes wrong: the chip trips "hardware lock current limit" or "lock current limit" at start, because the current
  ripple of a low-inductance winding crosses the comparator; or the wheel slips during the open-loop ramp.
- Seen: `daliebaa` (9 V, fan with 7 pole pairs, the D-type chip): below 50 kHz the motor trips on ripple, 55 kHz
  is used; align 1 s, open loop 250 Hz/s, hand-over at 15 %, "open loop must be fast, slow ones slip".
  `Toxicable` (D): 60 kHz, comparator limit 8 A with 7 us filter, and "SLOW_FIRST_CYC_FREQ is a percentage of
  MAX_SPEED": raise MAX_SPEED and the first-cycle frequency rises with it. TI: "motors having lower L/R ratio
  require higher PWM switching frequency"; continuous modulation lowers ripple [DS 7.3.15, 7.3.16].
  As delivered: 30 kHz, filters of 1 us and 0.05 ms, 3 s align, 5 s brake before each start.
- Do: start from the proposal of section 5.5 (60 kHz, continuous, align 0.5 s, 100 Hz/s, limits 3.5 / 5 / 8 A with
  filters 2.5 ms and 7 us) and tune on the bench with a current-limited supply. Several settings are percentages
  of MAX_SPEED (hand-over threshold, first-cycle frequency, brake threshold): re-check them whenever MAX_SPEED
  changes.

**T14. The self-measurement (MPET) runs by itself.** [firmware, bench]
- Goes wrong: an unexpected run before the first start whenever resistance, inductance, back-EMF constant or
  the speed-loop gains are zero [DS figure 7-37]. With the factory measurement settings (1 A, up to 25 % of
  MAX_SPEED at 20 Hz/s, the fastest choice) and MAX_SPEED = 1,500 Hz the run climbs to 375 Hz and takes about 19 s
  [calculation], at every start as long as the speed gains stay zero.
- Also: the inductance is measured with short current pulses; with about 30 uH between terminals at 9 V a 1 A
  pulse takes about 3 us [est.], which may be too fast for a good reading ("TI recommends to run the MPET multiple
  times"). Faults and remedies: section 4.8.
- Do: measure R and L with instruments and enter them; let the chip measure the back-EMF constant and the gains
  once on the bench with the wheel fitted; read the results (4.8) and carry all of them as constants. The
  MikroElektronika and sqrtmo sets carry non-zero speed gains (Kp 0.033 and 0.043, Ki 0.028 and 0.043 by the
  datasheet's formula) for this reason.

**T15. Maximum speed is a limit in three ways.** [firmware]
- TI recommends at most 1,500 Hz electrical [DS table 8-2]; the field itself would take 2,730 Hz. Our 12,000 rpm
  test needs 1,400 Hz: inside, with 7 % to spare. MikroElektronika's example uses 1,400 Hz with a 14-pole motor.
- The chip reports "abnormal speed" above 130 % of MAX_SPEED (factory setting of LOCK_ABN_SPEED).
- 100 % duty means MAX_SPEED. **If the controller hangs with the PWM pin high, the motor goes to MAX_SPEED.**
- Do: test firmware MAX_SPEED = 9000 (1,500 Hz). Product firmware: set MAX_SPEED only a little above the highest
  speed the product uses, so that a stuck-high pin cannot overspeed the wheel [proposal]. Example: if 6,750 rpm
  is the highest speed, 5200 (867 Hz = 7,430 rpm, 10 % above). The 100 k pull-down on SPEED covers a floating
  or resetting controller pin.

**T16. Heat.** [board]
- Seen: Minuet v3 (D chip): "Some areas of the PCB reach over 50 C when operating the motor at 4 A peak per
  phase. At 4.5 A, we can see over-temperature warnings"; v4 went to four layers with copper pours and stitching
  vias "to improve thermal dissipation".
  `daliebaa`: "relies entirely on the bottom pad".
- Numbers [DS]: junction to pad 2.0 K/W, junction to board 7.3 K/W, junction to air 25.7 K/W on TI's test
  board; warning 170 C typ. (160 min.), shutdown 185 C typ.; the junction is rated to 150 C.
- Our case [est., TI's loss formulas, 9 V, 60 kHz, 200 V/us, hot chip]: about 0.35 W in the chip at 0.6 A rms;
  about 1.5 W at 2.1 A rms (0.9 W conduction, 0.2 W switching, 0.2 W dead time, 0.14 W own supply), and up to
  about 3 W if TI's conduction formula is read with the combined high-plus-low resistance and maximum values.
  Research note R6 has 1.3 W at 2.06 A rms, which agrees. The power-board note still carries 0.5 to 1.0 W
  from the first revision: redo its junction estimate with the new figure.
- Do: solder the full pad (TI's stencil pattern covers 69 %), vias under the pad into a ground plane, copper
  round the chip. Leave the over-temperature warning on nFAULT enabled (factory).

**T17. A step-up converter cannot take energy back.** [board, firmware]
- Goes wrong: when the chip slows the wheel actively, the wheel's energy flows into VM. A battery absorbs it; a
  step-up converter does not, and VM rises. The first revision knows this (anti-voltage-surge on, slow
  deceleration, 25 V parts).
- New here: the chip's own guards start at 20 V (lowest MAX_VM_MOTOR) and 22 V typ. (lower over-voltage setting,
  20 V min.) [DS]. **The step-up converter's output pin is probably the weakest part on the rail** (absolute
  maximum recalled as 14.5 V for the TPS61088: UNCONFIRMED, check its datasheet); the motor chip's guards are
  above that and do not protect it.
- Do: AVS_EN = 1; closed-loop deceleration no faster than the wheel coasts; stop mode "recirculation" or "Hi-Z",
  never "active spin-down"; all lock and fault modes with the outputs off, not braking; on the bench watch VM
  with an oscilloscope during the fastest commanded slow-down and during a fault at full speed. If VM moves by
  more than a volt, add a clamp. A coasting motor cannot lift VM: its back-EMF at 12,000 rpm is about 6.7 V
  [est.], below 9 V.

**T18. ESP32-C3 matters seen in these projects.** [firmware, head board]
- Strapping pins: `daliebaa` warns that GPIO9 (boot strap, high at power-up) must not drive BRAKE, and uses
  GPIO8 (also a strap pin) as SCL, where the pull-up keeps it high. Minuet v3: the boot loader switches on the
  pull-up of GPIO6 at reset and a load came on early. Do: FAN_EN and FAN_PWM on pins that are low or floating
  at reset (the pull-downs then decide).
- Minuet v3: the ESP32-C3 "spontaneously resets ... when a device connects to the WiFi in access point mode";
  lowering the transmit power cured it. Do: test radio at full power while the fan runs.
- A framework update broke I2C to an MCF8316D (ESPHome issue 10346, August 2025). Do: fix the framework version
  and repeat the I2C test after any update. A bit-banged routine (4.3) is immune to this.
- A stuck bus is freed with nine clock pulses at start-up (`daliebaa`).

**T19. nFAULT is low during power-up and power-down.** [firmware]
- "During power-up and power-down of the device, the nFAULT pin is held low as the internal regulators are
  disabled" [DS 7.4.1]. With OTW_REP = 1 (factory) the temperature warning also pulls it low.
- Do: ignore nFAULT for the first 50 ms [est.]. If no wire to the controller can be found, a possible trick
  [idea, not from a source]: let nFAULT pull FAN_TACH low through a small diode; "FAN_TACH low for a long time"
  then means fault, "high for a long time" means stopped.

**T20. The watchdog.** [firmware]
- The chip has a watchdog fed by a pin or over I2C (DEVICE_CONFIG2 bits 4-0; I2C feeding: DEV_CTRL bit 10). On
  the D chip TI has acknowledged a false watchdog fault with I2C feeding and braking (TI forum 1555307, cited by
  Minuet, which feeds by pin instead). On the A chip I2C feeding would also mean I2C traffic during running (T4).
- Do: leave it off (EXT_WD_EN = 0, the factory setting), pin 32 on ground. Our watchdog is the PWM itself: no
  pulses for 200 ms and the chip stops the motor.

**T21. The datasheet contradicts itself in places.** [founder]
- Slew-rate code 2: 150 V/us in the register table, 125 V/us in the electrical table and the text.
- Table 7-1, column "AVDD power sequencing": the 22 uH and 22 ohm rows read the opposite of the 47 uH rows and
  of the text ("supported only when buck output voltage is set to 5 V or 5.7 V").
- Buck 5.7 V setting against the 5.75 V absolute maximum of FB_BK (T12).
- Over-voltage levels: "20 V / 32 V" in the register table, 22 V / 34 V typ. in the electrical table.
- The register tables print reset values of zero; the real power-up content is the EEPROM default of table 8-3
  (for example BUCK_PS_DIS: "reset 1" in the register table, 0 in table 8-3 and in the chip read-back).
- TI's tuning guide calls register 0xEA "ALGO_CTRL1" (datasheet: DEV_CTRL) and names a dead-time setting that the
  rev. C map does not have.
- Do: where they differ, the electrical table and table 8-3 are taken here; none of these changes the board.

**T22. Read-back scalings are not proven.** [bench]
- Currents: "value / 2^27 x 1.25" amperes in the A register text; voltages "x 60 / 2^27"; speeds "x MAX_SPEED /
  2^27". No open driver checks them against an instrument; the C and D chips use other addresses.
- Do: compare once with a current probe and a voltmeter before trusting them. The INA219 on VM is the reference.

**T23. Open drivers contain slips.** [firmware]
- MikroElektronika: three slips touching five fields (CSA_GAIN one bit short; MIN_VM_MOTOR with MIN_VM_MODE and
  EXT_CLK_EN with EXT_CLK_CONFIG merged). sqrtmo: one wrong bit range. `tettou771`: control and read-back
  registers that do not exist. `jnavudu2`: a nine-digit constant, wrong length code and byte order. TI's
  tuning-guide table: address 0.
- Do: use `R10_mcf8316a_regs.h` (made from the datasheet by script and compared with both drivers) and the
  decoder `r10_tools/regdecode.py` on every value before it is written to a chip.

**T24. Converting "KV" into the back-EMF constant.** [bench]
- Two projects with the same 1,000 rpm/V, 14-pole motor type enter 8.6 mV/Hz (MikroElektronika) and 2.0 mV/Hz
  (sqrtmo); TI's definition (peak between two terminals x period / sqrt(3)) gives 4.9 mV/Hz. The chip reports
  "abnormal back-EMF" when the estimate falls below 40 % of the entered value [TG 3.6.3].
- Do: for our motor the calculation gives about 2.8 mV/Hz (code 0x13) [est.]. Measure it: by the chip (4.8) and
  once with an oscilloscope on two motor leads while the wheel is spun by hand or by a drill.

**T25. Braking this motor at speed.** [firmware, board]
- Goes wrong: braking shorts the windings through the low-side switches. At 6,750 rpm the back-EMF of about
  3.8 V over 0.25 to 0.3 ohm (resistance and inductance together) would drive roughly 12 to 15 A peak [est.],
  above the chip's 8 A rating; more at 12,000 rpm.
- The chip guards this itself for the BRAKE pin and for the "brake" stop modes: it first slows the motor to
  BRAKE_SPEED_THRESHOLD and only then brakes [DS 7.3.2.1, 7.3.19]. As delivered the threshold is 10 % of
  MAX_SPEED. The trap is to raise that threshold (code 0 means 100 %), or to choose a fault mode that brakes.
- Do: leave BRAKE_SPEED_THRESHOLD at 10 % or below; BRAKE pin on ground through 10 k and overridden in the
  register (BRAKE_INPUT = 2); every fault mode of the kind "outputs off"; DRVOFF (coast) as the hardware stop.
  Keep ISD_EN and RESYNC_EN on (factory): a restart while the wheel still turns forward is then caught on the
  fly; with RESYNC_EN off the start sequence would go on to its brake step at whatever speed the wheel has
  [DS, motor start sequence table in 7.3.10].

---

## 7. The other chips, briefly

Question asked: does a trustworthy open symbol (and footprint) exist, and how sure is the pin-out? "KiCad 9.0.7"
means the library installed on this machine (KiCad's own, reviewed library). Symbols were read by script
(`r10_tools/kicad_sym_pins.py`); the fetched files are listed in `r10_tools/raw_files.tsv` and `R10_sources.csv`.

| Chip | Package | Source of the pin-out | Agreement | Confidence |
|---|---|---|---|---|
| ESP32-C3-MINI-1 | Module with 53 pads underneath | **Espressif's own KiCad library** (`espressif/kicad-libraries`: symbol and footprint `ESP32-C3-MINI-1`, also a hand-soldering footprint); second symbol in `golioth/elixir-hw` | 2 of 2 on every signal pin | High (the maker's library). Not in KiCad 9.0.7 |
| TPS61088 | VQFN-20 "RHL", 3.5 x 4.5 mm, pad 21 | Three open symbols: an Ultra Librarian download (`jacksterb1234`), `plus381-robotics`, `RoboticsBrno` | 3 of 3, and equal to our own `TPS61088RHL` symbol pin for pin | High for names and numbers. **Pins 11 and 12 are NC in all three** (the first revision had them "by elimination") |
| TPS259621 | SO-8 with thermal pad "DDA", pad 9 | KiCad's newer library symbol `TPS2596xx` (mirror `bdebyl/kicad-symbols`) and `Student-Satellite-IITB` | 2 of 2, and equal to our own `TPS259621DDA` symbol | High. Pin 8 is OVLO on some family members and OVCSEL on the ...621 |
| INA219 | SOT-23-8 "DCN" (used on the power board); also SOIC-8 "D" | KiCad 9.0.7 `Sensor_Energy:INA219AxDCN` and `INA219AxD` | one reviewed library | High. **The two packages are numbered completely differently**: never swap the symbol |
| ADS1115 | VSSOP-10 "DGS" | KiCad 9.0.7 `Analog_ADC:ADS1115IDGS` (takes its pins from ADS1015IDGS) | one reviewed library | High |
| BQ24075 | VQFN-16 "RGT", 3 x 3 mm, pad 17 | KiCad 9.0.7 `Battery_Management:BQ24075RGT` | one reviewed library | High. Differs from the BQ24072 only in pin 15 (SYSOFF instead of TD) |
| TPS63802 | 10-pin "DLA" leadless package without thermal pad | Three open symbols: an Ultra Librarian download (`BlueJayRacing`), `VJSchneid`, `ISSUIUC` | 3 of 3 | High for the symbol. Not in KiCad 9.0.7; the unusual footprint must come from TI's drawing or Ultra Librarian (not compared here) |
| AW9523B | QFN-24, 4 x 4 mm, pad 25 | KiCad 9.0.7 `Interface_Expansion:AW9523B` | one reviewed library | High |
| LIS2DH12 | LGA-12, 2 x 2 mm | `golioth/elixir-hw`, `korken89/kicad_libs`, and `mverdon/kicad-library` (LIS2DH12 taken from LIS2HH12); KiCad 9.0.7 has the sister parts LIS2HH12 and LIS2DE12 with the same pins | 3 of 4: **`RoboticsBrno` swaps INT1 and INT2** | Medium to high: pin 11 = INT2, pin 12 = INT1 by the majority; confirm in ST's datasheet. KiCad's "LIS2DH" (14 pads) is a different part |

The pin lists as found (for a quick comparison with whatever symbol a schematic uses):

| Chip | Pins |
|---|---|
| ESP32-C3-MINI-1 | 3 3V3; 5 GPIO2; 6 GPIO3; 8 EN; 12 GPIO0; 13 GPIO1; 16 GPIO10; 18 GPIO4; 19 GPIO5; 20 GPIO6; 21 GPIO7; 22 GPIO8; 23 GPIO9; 26 GPIO18 (USB D-); 27 GPIO19 (USB D+); 30 GPIO20 (RXD0); 31 GPIO21 (TXD0); ground: 1, 2, 11, 14, 36 to 53 (49 is the centre pad, drawn as 9 small pads); all others NC |
| TPS61088 RHL | 1 VCC, 2 EN, 3 FSW, 4-7 SW, 8 BOOT, 9 VIN, 10 SS, 11 NC, 12 NC, 13 MODE, 14-16 VOUT, 17 FB, 18 COMP, 19 ILIM, 20 AGND, 21 PGND (pad) |
| TPS259621 DDA | 1 GND, 2 dVdT, 3 EN/UVLO, 4 IN, 5 OUT, 6 FLT (active low), 7 ILM, 8 OVCSEL, 9 pad (GND) |
| INA219 DCN (SOT-23-8) | 1 IN+, 2 IN-, 3 GND, 4 VS, 5 SCL, 6 SDA, 7 A0, 8 A1 |
| INA219 D (SOIC-8) | 1 A1, 2 A0, 3 SDA, 4 SCL, 5 VS, 6 GND, 7 IN-, 8 IN+ |
| ADS1115 DGS | 1 ADDR, 2 ALERT/RDY, 3 GND, 4 AIN0, 5 AIN1, 6 AIN2, 7 AIN3, 8 VDD, 9 SDA, 10 SCL |
| BQ24075 RGT | 1 TS, 2-3 BAT, 4 CE (active low), 5 EN2, 6 EN1, 7 PGOOD (active low), 8 VSS, 9 CHG (active low), 10-11 OUT, 12 ILIM, 13 IN, 14 TMR, 15 SYSOFF, 16 ISET, 17 pad (VSS) |
| TPS63802 DLA | 1 EN, 2 MODE, 3 AGND, 4 FB, 5 PG, 6 VOUT, 7 L2, 8 GND, 9 L1, 10 VIN |
| AW9523B | 1-4 P1_0 to P1_3, 5-8 P0_0 to P0_3, 9 GND, 10-13 P0_4 to P0_7, 14-17 P1_4 to P1_7, 18 AD0, 19 SCL, 20 SDA, 21 VCC, 22 INT (active low), 23 RST (active low), 24 AD1, 25 pad (GND) |
| LIS2DH12 | 1 SCL/SPC, 2 CS, 3 SDO/SA0, 4 SDA/SDI/SDO, 5 reserved, 6-8 GND, 9 VDD, 10 VDD_IO, 11 INT2, 12 INT1 |

Two remarks for the head board, which this note did not review:
- Its schematic at present uses the ESP32-C3-**WROOM-02** and the TPS63001 from KiCad's library, chosen because the
  MINI-1 footprint was thought to be unavailable. Espressif's own library removes that reason, should the MINI-1
  be wanted again; the pin numbers of the two modules are entirely different.
- None of these symbols were compared with the makers' datasheets here (the makers' sites are blocked). "High"
  means: the maker's own library, KiCad's reviewed library, or three independent drawings that agree.

---

## 8. What is still not confirmed: the check table

Nothing in this note was read on ti.com, lcsc.com or jlcpcb.com (all blocked here). The datasheet facts come from
copies inside GitHub repositories; they are almost certainly genuine (the same file in three unrelated places)
but one look at the maker's site closes the last gap.

### 8.1 For the founder: look-ups (about an hour)

| # | Check | Where | What this note assumes | If it differs |
|---|---|---|---|---|
| 1 | Is SLLSFI0C rev. C (June 2023) still the current MCF8316A datasheet? Compare figure 5-1 and table 5-1 (pin 1 on a 12-pad side; 9-11 VM; 13-20 outputs and PGND on a short side; 36, 37, 39 NC; 38 SOX) and the package drawing RGF0040E (body 5 x 7 mm, pad 3.7 x 5.7 mm, land pattern as in section 2.3) | ti.com, MCF8316A product page | As written in section 2 | Stop and tell the board designer |
| 2 | TI's forum: FAQ 1066777 ("production device information") and thread 1085557 ("driver stops working while reading register with I2C"). What does TI say about I2C during running on the A chip, and about differences between sample and production parts? | e2e.ti.com | I2C only at standstill (T4) | If TI gives conditions under which it is safe, telemetry becomes possible |
| 3 | Buck: table 7-1, column "AVDD power sequencing": which rows are really "supported"? Is 22 ohm with the factory setting (BUCK_CL = 0, 5.0 V) acceptable at 9 V? | Datasheet 7.3.3; TI forum | Yes: TI's evaluation board ships that way | Fit the 47 uH option instead |
| 4 | DRVOFF: has it an internal pull-down, and of what value? | Datasheet 6.5, "logic-level inputs" | Not stated; our 10 k to AVDD and the transistor define it | None for the board |
| 5 | Slew-rate code 2: 125 or 150 V/us? | Datasheet 6.5 against 7.8 | 125 (we use code 3 = 200 anyway) | None |
| 6 | Speed command over I2C on the A chip: is 32767 = 100 %? | Datasheet 7.8, ALGO_CTRL1 | Yes (stated for C and D only) | Only if I2C speed control is ever used |
| 7 | An unpowered chip on a live I2C bus: does it load the lines? | Datasheet 6.1, 6.5; TI forum | Unknown; the isolator makes it irrelevant | Keep the isolator in any case |
| 8 | TPS61088: absolute maximum of VOUT and SW | TPS61088 datasheet, absolute maximum ratings | 14.5 V (recalled, not read here) | Sets how far VM may ever rise (T17) |
| 9 | LIS2DH12: pin 11 = INT2, pin 12 = INT1? | ST datasheet, pin table | Yes (3 of 4 open symbols) | Swap in the symbol |
| 10 | The I2C addresses of the other chips on the cable against 0x01, and against each other (INA219 and ADS1115 share the range 0x48 to 0x4B [recalled]) | Their datasheets, the address pins on our schematics | No clash with 0x01 | Change address straps |
| 11 | The tape of the reel: pin 1 in quadrant 1, pocket 5.25 x 7.25 mm | Datasheet packaging pages | As in the copy | Matters only for the rotation at assembly |

### 8.2 For the order at JLCPCB

| # | Check | What this note assumes |
|---|---|---|
| 12 | LCSC C3681167 is MCF8316A1VRGFR (not ...C-Q1, not ...D), in stock, and assembled by JLCPCB as a standard or extended part | Number from a catalogue snapshot on GitHub; stock and price unknown |
| 13 | **Placement preview: the pin-1 dot of the chip lies on pad 1 of the new footprint, at the end of a long side.** Correct the rotation in the placement file if not | The classic assembly error for a rectangular QFN |
| 14 | The exposed-pad land (3.7 x 5.7 mm or a little smaller), the gap to the lands (0.25 mm in TI's pattern) and the vias under the pad against JLCPCB's rules for solder-mask slivers and via plugging | Section 2.3, F4 to F6 |
| 15 | Buck parts: 22 ohm 1 % in size 1206; 22 uF 10 V X7R (or 2 x 10 uF 25 V); optional 47 uH with 1 A saturation current as an unfitted alternative | Section 3.3 |
| 16 | Chip marking on the delivered boards: "MCF83" over "16A1V" | Datasheet packaging page |

### 8.3 For the bench: first power-up of the fan board, in this order

| # | Measure or try | Expect | Why |
|---|---|---|---|
| 17 | Before the chip is fitted (or on the bare board): continuity from the footprint's pads 9, 10, 11 to VM, pads 12, 15, 18 to ground, pads 13-14, 16-17, 19-20 to the three motor pads | As named | Last guard against T1 |
| 18 | Supply through a current-limited bench source at 9.0 V, SPEED low: current about 25 mA; AVDD 3.3 V; buck output 5.0 V (4.6 to 5.4); DVDD 1.55 V; CP about 4.7 V above VM; nFAULT high after start | Datasheet typical values | The chip is alive and the buck works with the resistor |
| 19 | Read the 24 registers 0x80 to 0xAE; compare with the factory column of 5.4 (bit 31 masked) | Equal | Right chip, right protocol |
| 20 | Count missed acknowledges over 1,000 transfers: plain hardware I2C at 100 kHz against the bit-banged routine with pauses | None with the pauses; plain I2C unknown | Decides T5 for our board |
| 21 | Motor alone: resistance between two leads with a four-wire meter; inductance at 1 kHz; back-EMF with an oscilloscope (peak between two leads x period / 1.73) | About 0.18 ohm cold (0.27 ohm hot); 20 to 60 uH; about 2.8 mV/Hz [all est.] | Halve R and L for the registers (5.3) |
| 22 | Write the first-bench set (5.5), read back, PWM at 20 %. Let the chip measure once with the wheel fitted (about 20 s); read 0xE6, 0xE8, 0xF0, 0xF2 after stopping | Values near those of row 21 | Constants for the firmware (T14) |
| 23 | One hundred starts; then ramps between 4,300 and 6,750 rpm; then the 12,000 rpm test | No lock faults; FG frequency x 60 / 7 = rpm | T13 |
| 24 | VM on an oscilloscope during the fastest commanded slow-down, during a stop from full speed, and during a forced fault at speed | VM stays within about 1 V of 9.0 V | T17 |
| 25 | Read 0xE0 ten times a second for ten minutes at speed | Either nothing happens or the motor stops: both are answers | T4 |
| 26 | FG level in standby, after a stop and during a latched fault | High (released) | The shared FAN_TACH line; first-revision question |
| 27 | BUS_CURRENT and VM_VOLTAGE read-backs against the INA219 and a meter | Within a few per cent | T22 |
| 28 | Chip temperature at 2.1 A rms after 15 minutes (thermocouple on the board next to the chip) | Rise in line with the junction estimate redone from T16 | T16 |
| 29 | Fan board unpowered, cable connected: do SDA and SCL on the cable side still reach 3.3 V, and do the other chips answer? | Yes (isolator off) | First-revision question |

---

## 9. How this was done, and its limits

**Method.** GitHub was searched for the part names only (45 searches: 40 for repositories and code, 5 for issues
and pull requests; `R10_search_log.txt`). Forty-four repositories were copied shallowly and read, never run;
single files (14) were fetched from twelve more. TI's
documents found inside them were converted to text. Three kinds of comparison were made by script:
- pins: the pin table of every symbol and the pad geometry of every footprint (`kicad_sym_pins.py`,
  `kicad_fp_pads.py`, `fp_summary.py`, `fp_compare.py`); the netlist of every KiCad schematic that loads
  (`netlist_pins.py`, `netlist_matrix.py`), exported from copies with KiCad's command-line tool;
- registers: the register chapter of the three datasheets (A, C-Q1, D) into tables (`ds_regs.py`), compared with
  the two drivers that define bit fields (`drv_addrs.py`, `drv_fields.py`) and with each other (`variant_diff.py`);
- values: every example register set decoded field by field (`regdecode.py`, `configs.py`, `cfg_compare.py`),
  and the proposed set built from the factory content (`p1_start.py`).

The CSV files and the header are written by `make_pins_csv.py`, `make_regs.py` and `make_sources_csv.py`; the header
was compiled with a C compiler (no warnings) and its CRC and control-word helpers reproduce TI's examples
(0x12 gives CRC 0x8D; control words 0x500080, 0xD00080, 0x600080).

**To repeat it:** the scratch copies of the repositories are not kept in the project. `r10_tools/clones.tsv` and
`raw_files.tsv` list every repository, commit and file; `clone.sh` fetches them again into a scratch folder named
by the environment variable R10_SCRATCH; the scripts read from there (run them with `python3 -I -B`).

**Licences.** Register names, addresses, pin numbers and component values are facts and are used freely. Short
quotations are marked. No source file, no datasheet page and no drawing was copied into the project; the header
and the CSV files were written from the datasheet's facts, not from any driver's code. `R10_sources.csv` records
each repository's licence (many have none, which means "all rights reserved": read, do not copy).

**Limits.**
- TI's site, LCSC, JLCPCB and EasyEDA could not be opened. The datasheet facts rest on copies (the same file in
  three unrelated repositories, and a 2025 download that differs only in its ordering page).
- GitHub's issue pages could not be opened, only searched; TI's forum was not opened at all. The reports behind
  traps T4, T8, T11 and T20 are known only as far as the repositories quote them.
- No hardware was touched. Every register value proposed here is untested; the header has not talked to a chip.
- Most open A-variant boards are student or hobby work, and none documents a motor running well; they were used
  for pin numbers and as examples of mistakes. The circuit recommendation rests on TI's datasheet and
  evaluation board.
- The head board and the other chips were not reviewed; section 7 only says where their pin-outs can be trusted.
