# P1 boards M-E01 to M-E04: independent review before the order

> **Simplified build (brief 10.12, 28 Nov 2026): read `SIMPLIFIED_BUILD.md` first; it wins over this review where they differ.**
> **Only the head board M-E01 and the fan board M-E02 are ordered; the Hall board M-E03 and the probe board M-E04 are not ordered.**
> Copper unchanged; parts left unplaced, tie-offs, cable pin table, order checklist, datasheet checks still in force (F3, F4; F5 dropped) and firmware pin map are there.

28 November 2026. Reviewer's scripts and raw outputs: `pcb/review/`.

**Read this first.**
- This was **one review by one reviewer, who also made any corrections. Nobody checked it after me.**
- I designed none of these boards. I assumed something was wrong and looked for it in this order: footprints, circuits, cables, order files.
- **I changed no board file.** I found no proven error in the copper, the footprints, the parts lists or the placement files. What I did find are:
  - one protection gap;
  - one firmware trap;
  - a list of facts that only the makers' PDFs or JLCPCB's website can settle.
  This machine has no web access (lcsc.com does not resolve), so I could not settle those. They are in section 9, and you must do them before you pay.
- **The firmware for these boards is not written yet.** You need it when the boards arrive, not to order them. Section 10 lists every pin, address and rule it will depend on.
- I re-ran the release checks on all four boards (section 7). The parts lists and placement files came out byte-identical to what was released.

## 1. What was checked and how

| Step | How | Script / output |
|---|---|---|
| Footprints in use, pad by pad | Pads read from the final `.kicad_pcb` of each board (what is really placed, not the library). Each custom footprint compared by script with an independent footprint: number, centre (0.02 mm) and size | `review/dump_pads.py`, `review/compare_fp.py`, `review/pads_*.json` |
| Symbols | Pin names of the symbol used compared with the maker's or KiCad's symbol, and pin-by-pin with the nets on the board | `review/netmap.py` |
| Circuits | Every net of the driver, the step-up converter, the e-fuse, the interlock, the charger, the battery path, the controller and the bus read from the final board and checked against R10 section 3 and definition section 5 | `review/netmap.py` |
| Cables | Pin positions and nets of every socket and terminal on the final layouts, at both ends; the silk-screen + and - against the pads | `review/abs_pads.py` |
| Thermal vias on the fan board | Every hole tested against the underside mask openings (the bare thermal-pad area) | `review/mask_vias.py`: 215 holes, 0 in an opening |
| Placement | For every chip and polarised part: where pin 1 lands, in the placement file's frame | `review/pin1_map.py`, `review/pin1_map.txt` |
| Release | `jlc_fab.py` (all four boards) and `panel_fab.py` (both sensor panels) re-run; parts lists and placement files compared byte by byte with the released ones | `review/rerun_release.sh`, `review/rerun_*.log` |

## 2. Findings

Severity: **A** = could break a board or a part, **B** = could stop the board working, **C** = a rule or note.

| # | Sev. | Finding | What I changed | Proof / what closes it |
|---|---|---|---|---|
| F1 | A | **The reversed-pack protection does not work while USB-C is plugged in.** Q2 (CSD17581Q3A, in the pack's minus lead) gets its gate from VBAT through R1, and the charger also drives VBAT. If you plug a reversed pack in with USB present, the charger lifts VBAT and Q2 turns on, so current can flow through the reversed pack. My estimate is that the charger's pre-charge current, about 0.09 A, with about 5 V across Q2 would warm Q2 and run the pack down, without destroying anything (UNCONFIRMED). With no USB plugged in, the protection works (head board test step 8). | No change: fixing it means a new protection circuit and a re-layout of the head board. | **Rule (add to the guide): connect a pack or the bench supply only with USB-C unplugged, and only after checking its polarity with the meter.** Proposed for the next revision: a gate driver that USB cannot lift. |
| F2 | B | **SPEED_PWM sits on GPIO21, the chip's serial-transmit pin (U0TXD).** At every start the chip's built-in start-up program (in its ROM) sends text on this pin, and between messages the pin rests high. A high SPEED line means "full speed". The hardware covers this: during start-up FAN_EN is held low by R34, and Q6 and Q5 can also hold it low, so the fan board has no supply. | No change (swapping GPIO20 and GPIO21 would mean re-routing the head board). | **Firmware rule R1 (section 10):** set the console to the built-in USB serial port only; set GPIO21 as the speed output, at 0 %, before FAN_EN goes high. Proposed for the next revision: swap the ACC_INT and SPEED_PWM pins. |
| F3 | B | **The driver's AVDD capacitor C24 has little margin.** It is 1 µF, 6.3 V, 0402 X7R (GRM155R70J105KA12D). TI asks for 0.7 to 1.3 µF *effective* at 3.3 V. My estimate is that a 0402 6.3 V part keeps only about 0.55 to 0.7 µF at 3.3 V (UNCONFIRMED). The definition (5.3) asks for a 10 V part. C19 (DVDD, 1.5 V) is fine. | No change. | **Datasheet check D3 (section 9).** If Murata's curve gives under 0.7 µF at 3.3 V, swap the LCSC number of C24 for a 0402 1 µF X7R rated 10 V or more whose curve gives 0.7 µF or more at 3.3 V. Same footprint, BOM edit only. |
| F4 | B | **e-fuse U3 (TPS259621): pin 8 (OVCSEL) is left open.** The designer's web source says open gives a 13.7 V clamp. If open instead gives a 5.7 V clamp, VM never reaches 9 V and the fan never runs. Nothing breaks. | No change. | **Datasheet check D4.** |
| F5 | B | **Hall switch U1 (TMAG5231C1DQDMRR) on M-E03.** Two things are taken on trust: the pinout (pin 1 GND, 2 NC, 3 OUT, 4 VCC, centre pad GND) and that the output goes **low** with the magnet present. If the output were active-high, the interlock would work backwards: the motor would be allowed with no cartridge. | No change. | **Datasheet check D5.** Also bench test 4 to 12 of the fan board README (VM must be 0 V with no Hall board or no magnet). |
| F6 | B | **Every LCSC number on all four boards is unverified** (release WARN "not marked verified"). Some are marked "recalled, LOW confidence" (for example fan board C8 C1546, C6/C7 C1532). | No change: I cannot reach lcsc.com from here. | **Order checklist step 0:** open every number on jlcpcb.com/parts. Each number must show the MPN printed in `fab/*_bom_full.csv`. |
| F7 | C | **The ready-made PicoBlade cables (Molex 15134 series) are assumed to join pin 1 to pin 1.** I traced a crossed cable (pin 1 to pin N) at all three cables. None of them should damage anything (estimate), but nothing works: no "fan board", or "no cartridge". The 2-way probe cables work either way, because the thermistor has no polarity. | No change. | Beep each cable (section 5) before plugging it in. This is gate G4 of the definition. |
| F8 | C | DRVOFF is pulled up to +3V3_SW (R14) rather than to AVDD as the definition says. This change is documented as C5 in the fan board's DESIGN.md: it stops current feeding back into an unpowered driver. The side effect: with the **head cable unplugged** the fan board has no 3.3 V, the Hall pull-up is gone, and so is the interlock. The motor still cannot start, because SPEED/WAKE is held low by R19 and there is no bus. | None. | Accepted. Never run the fan board on the bench with the head cable out and SPEED driven from elsewhere. |
| F9 | C | With the fan board's driver unpowered (no cartridge) but the head's 3.3 V on, the driver's DRVOFF, FG/nFAULT and SPEED pins see 3.3 V through 10 kΩ. That is under 0.5 mA in total. | None. | Datasheet check D2 (absolute-maximum ratings of the logic pins with VM = 0). |
| F10 | C | The probe board footprint `PicoBlade_53261-0271_EdgeMouth_W8` has narrower mounting-nail pads than KiCad's: 1.525 wide at x ±2.888, against KiCad's 2.1 at ±3.175. The inner edges are the same, so the board stays 8 mm wide. The signal pads are identical. | None. | Datasheet check D11 (Molex drawing: the nail must fit a 1.5 mm pad). |
| F11 | C | The WAGO 2060 footprints number the poles mirror-wise compared with one GitHub source (fgervais). The poles are identical and the silk-screen + and - match the nets (section 5), so this does not matter electrically. | None. | Section 5. |
| F12 | C | The definition (5.3) asks for "16 vias 0.2 mm, plugged or tented"; the driver footprint has 16 holes of 0.3 mm. They are tented on the underside: 0 of 215 holes sit in a bare-copper opening (`mask_vias.py`). On the top they sit in the thermal-pad opening, beside the 12 paste windows (0.95 x 1.05, about 56 % of the pad). | None. | Accepted. TI's own note asks only that vias under paste be filled or tented. |

## 3. Symbols and footprints (parts not from the installed KiCad library)

"Matches" means my script found every pad number, centre (0.02 mm) and size equal, unless the table says otherwise. A source marked *recalled* is the datasheet as I remember it. It is not a document I opened, so the founder confirms it in section 9.

| Part (board, ref) | Footprint in use | Source 1 | Source 2 | Result |
|---|---|---|---|---|
| **MCF8316A1VRGFR** (M-E02 U1) | `fb:TI_RGF0040E_MCF8316A` | R10 2.3: TI drawing RGF0040E. Lands 0.6 x 0.25 at 0.5 pitch, rows 4.8 and 6.8 apart; pad 3.7 x 5.7 | `R10_mcf8316a_pins.csv`: datasheet names agreed by up to 10 open designs | **Pass.** Pin 1 at (-2.4, -2.75), the top of a 12-pad long side. Pins 1-12 run down the long side, 13-20 left to right on the short side, 21-32 up the other long side, 33-40 right to left across the top. Thermal pad 3.7 x 5.7, 16 holes of 0.3 mm, 12 paste windows. All 41 pin names equal to the CSV, and every net is right: 9-11 VM, 13/14, 16/17, 19/20 outputs, 22-25, 36, 37 and 39 open, 38 to a test pad only. The first revision's mis-numbered `PWR_TI_RGF0040_...` is on **no** board (grep of all four `.kicad_pcb`) |
| ESP32-C3-MINI-1-H4X (M-E01 U1) | `e1r2:ESP32-C3-MINI-1` | Espressif's own KiCad footprint (`head_board/lib/sources`) | Espressif's own symbol block, plus the module datasheet pin table (*recalled*) | **Matches**, 61 of 61 pads. All 53 pin names equal to Espressif's symbol |
| TPS61088 step-up (M-E02 U2) | `fb:TPS61088_RHL-20` | KiCad 9 `Texas_VQFN-RHL-20` | R10 section 7 pin table (three symbols) | **Matches**, 25 of 25 pads. Nets: 1 VCC, 2 EN, 3 FSW, 4-7 SW, 8 BOOT, 9 VIN, 10 SS, 11-12 open, 13 MODE to GND, 14-16 VOUT, 17 FB, 18 COMP, 19 ILIM, 20 AGND |
| TPS259621 e-fuse (M-E02 U3) | `fb:TPS2596_DDA-8` | KiCad 9 `TI_SO-PowerPAD-8` | R10 section 7 (two symbols) | **Matches**, 12 of 12 pads. 1 GND, 2 dVdT open, 3 EN/UVLO, 4 IN, 5 OUT, 6 FLT, 7 ILM, 8 OVCSEL open (F4) |
| TPS63001 3.3 V converter (M-E01 U3) | `e1r2:Texas_DRC0010J_NoVias` | KiCad 9 `Texas_DRC0010J` | Datasheet pin table (*recalled*): 1 VOUT, 2 L2, 3 PGND, 4 L1, 5 VIN, 6 EN, 7 PS/SYNC, 8 VINA, 9 GND, 10 FB | **Matches**, 11 of 11 pads. FB is tied to VOUT by R23 (0 Ω); R24 is not fitted (absent from the JLC BOM) |
| BQ24075 charger (M-E01 U2) | `e1r2:VQFN-16_3x3_BQ24075_Vias` | KiCad 9 `VQFN-16-1EP_3x3mm_P0.5mm_EP1.6x1.6mm` | KiCad's `BQ24075RGT` symbol | **Matches**, 17 of 17 pads; centre pad 1.6 x 1.6 |
| Supply switch Q1 CSD25402Q3A (M-E01) | KiCad `VSON-8_3.3x3.3mm_P0.65mm_NexFET` (library) | Custom symbol `CSD25402Q3A_PadDrain`: 1-3 S, 4 G, pad D | TI NexFET pinout (*recalled*) | Pass. 1-3 VBAT, 4 gate, pad VBAT_SW |
| USB-C USB4105-GF-A (M-E01 J4) | KiCad library | - | - | Library part. CC1 and CC2 each have their own 5.1 kΩ; D+ and D- go to both rows |
| WAGO 2060-452 / -453 (head J2, J3; fan J1, J2, J3) | `WAGO_2060-45x_998-404` | WAGO's own footprint (`wago2060_sean_official`): pads 2 x 6 and 2 x 3.5, centres 9.25 apart, 4.0 pitch | fgervais GitHub footprint (same land, mirrored numbering, F11) | **Pass.** Same land turned 90°. Head and fan copies identical |
| PicoBlade 53261-0271/0571/0671 (fan J4-J6; hall J1, J2) | `fb:..._TightCrtYd`, `sensor:..._EdgeMouth` | KiCad 9 `Molex_PicoBlade_53261-0n71_..._Horizontal` | Molex drawing (*recalled*, 1.25 pitch) | **Matches** (pads); only the courtyard is redrawn |
| PicoBlade 53261-0271 narrow (probe J1) | `sensor:..._EdgeMouth_W8` | KiCad 9 as above | - | Signal pads match; nail pads narrowed (F10) |
| PicoBlade 53398-0671 vertical (head J5) | `e1r2:..._Vertical_TightCrtYd` | KiCad 9 `Molex_PicoBlade_53398-0671_..._Vertical` | - | **Matches**, 8 of 8 pads |
| JST PH S2B-PH-SM4-TB (head J1) | `e1r2:JST_PH_..._TightCrtYd` | KiCad 9 `JST_PH_S2B-PH-SM4-TB_..._Horizontal` | - | **Matches**, 4 of 4 pads |
| TMAG5231 Hall switch (M-E03 U1) | `sensor:TMAG5231_X2SON-4_DMR0004A` | KiCad 9 `Texas_X2SON-4-1EP_1.1x1.4mm_P0.5mm_EP0.8x0.6mm` | TI SLYS042D DMR0004A (designer's reading; not available to me) | **Pads match.** Pin functions UNCONFIRMED by me (F5, D5) |
| LIS2DH12 accelerometer (M-E01 U6) | KiCad `LGA-12_2x2mm_P0.5mm` (library); symbol KiCad `LIS2DE12` | KiCad symbol | ST pin table (*recalled*): 1 SCL, 2 CS, 3 SA0, 4 SDA, 5 to GND, 6-8 GND, 9 VDD, 10 VDD_IO, 11 INT2, 12 INT1 | Pass. CS high (I2C), SA0 high (0x19), **INT1 (pin 12) to GPIO20, INT2 (pin 11) open**. D9 confirms |
| AW9523B LED driver (M-E01 U4) | KiCad `QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm` (library) | KiCad `AW9523B` symbol | - | Library part. AD0 (18) and AD1 (24) to GND = 0x58 |
| TS-1187A button (M-E01 SW1) | `panhalo_p1:SW_Push_1P1T_XKB_TS-1187A` | KiCad 9 same name | - | **Matches**, 4 of 4 pads |
| Buzzer MLT-5020 (M-E01 BZ1) | `e1r2:Buzzer_5020_3pad` | Designer's land, "common to MLT-5020 and CMT-5023S" | none available to me | UNCONFIRMED: datasheet check D10 (pad 1 +, pad 2 -, pad 3 mechanical) |
| NTC 0402 (M-E03, M-E04) | `sensor:NTC_0402_NCU15` | KiCad `R_0402_1005Metric` | - | **Matches** |
| SN74LVC1G132 (M-E01 U7) | KiCad `SOT-23-5`; symbol `74LVC1G00` | KiCad symbol | TI DBV pinout (*recalled*): 1 A, 2 B, 3 GND, 4 Y, 5 VCC | Pass |
| DMG1013UW / 2N7002W (M-E01) | KiCad `SOT-323_SC-70`; symbols `AO3401A` / `2N7002` | KiCad symbols: 1 G, 2 S, 3 D | Diodes Inc. SOT-323 pinout (*recalled*): 1 G, 2 S, 3 D | Pass (D8 confirms) |

## 4. Circuits

**Motor driver (M-E02), against R10 section 3.** Every item passes, except where the table says otherwise.

| Item | R10 / definition | Board | Result |
|---|---|---|---|
| Buck | 22 Ω 1206 SW_BK to FB_BK; 22 µF 10 V or 2 x 10 µF 25 V to GND_BK | R13 22 Ω 1206 (C844025); C20 and C21 10 µF 25 V X7R 1206 (CL31B106KAHNNNE) | Pass |
| DIR | 10 k to AVDD | R16 10 k to DRV_AVDD | Pass |
| BRAKE | 10 k to GND | R17 10 k to GND | Pass |
| 22-25, 36-39 | open | open; 38 SOX to test pad TP14 only | Pass |
| FG | real pull-up | R20 10 k to +3V3_SW; FG and nFAULT joined (definition D-6), to cable pin 6 | Pass |
| nFAULT | to the controller | joined with FG, to GPIO7 | Pass |
| VM | 100 nF 50 V; 10 µF or more, rated twice VM | C15 100 nF 50 V X7R 0402; C16, C17 10 µF 25 V 1206 | Pass |
| CP, CPH-CPL | 1 µF 16 V or more; 47 nF 50 V | C23 1 µF 50 V 0805; C22 47 nF 50 V 0402 | Pass |
| AVDD, DVDD | 1 µF; 0.7 to 1.3 µF effective | C24, C19 1 µF 6.3 V 0402 | **F3** |
| SPEED/WAKE | 1-10 k series, 100 k to GND | 470 Ω (head) + R18 10 k + R19 100 k | Pass |
| EXT_WD, EXT_CLK | ground | ground | Pass |
| Bus | 4.7 k to AVDD, isolator | R21, R22 4.7 k to AVDD; Q1, Q2 2N7002 with gates on AVDD | Pass |

**Interlock (M-E02).** The Hall line holds the driver off in two independent ways, with no firmware involved. First, through R15 (1 kΩ) it pulls DRVOFF high, which stops the driver. Second, through Q3 it pulls the e-fuse's EN pin low, which cuts VM. The line is high with no cartridge, with the Hall board unplugged, or with a broken drum cable (R11 pulls it to 3.3 V). Pass. See F5 for the Hall switch's polarity and F8 for an unplugged head cable.

**Head board vetoes on FAN_EN.** R34 holds it low at reset. Q5 holds it low while USB power is present. Q6 holds it low while +3V3_SW is off. Pass.

**ESP32-C3: can it be flashed over USB-C the first time?** Yes. GPIO18 and GPIO19 go straight to D- and D+, with USBLC6 ESD protection. EN has 10 kΩ and 1 µF. The strapping pins sit at the right levels for a normal start:

| Strapping pin | Use | Held by |
|---|---|---|
| GPIO2 | SCL | 4.7 kΩ pull-up (high) |
| GPIO8 | SDA | 4.7 kΩ pull-up (high) |
| GPIO9 | boot | 10 kΩ pull-up, plus test pad TP16 BOOT for manual download mode |

A blank module starts its built-in USB serial port, and the flashing tool can put it into download mode through that port. Recovery: short TP16 to GND while touching TP18 (EN) to GND.

**Charger and battery.** BQ24075:
- SYSOFF is tied to ground.
- Charging is on by default: CE is held low by R17, and GPIO6 high switches charging off.
- Charge current 0.89 A, set by R12 1 kΩ (est. from KISET 890 AΩ).
- Input current limit by EN1/EN2 through Q10: 100 mA or 500 mA modes, or about 1.29 A from R15 1.2 kΩ. Standby can never be selected.
- TS pin on its own 10 kΩ thermistor TH1.

The reversed-pack FET is right for a pack alone (F1). Each pack input has its own 5 A fuse: F1 on the plug, F2 on the push-in terminal.

**Pull-ups, each present exactly once.**

| Bus segment | Pull-ups |
|---|---|
| Head main bus | R31, R32 4.7 k to +3V3 |
| Head cable side | R44, R45 4.7 k to +3V3_SW |
| Driver side | R21, R22 4.7 k to AVDD |

The fan board's cable-side bus has no pull-up of its own (correct: the head provides it). The head's isolator (Q12, Q13, gates on +3V3_SW) opens when +3V3_SW is off, so an unpowered fan board cannot hold the head's bus.

**I2C addresses: all unique.**

| Chip | Address | How it is set |
|---|---|---|
| MCF8316A | 0x01 | factory value |
| LIS2DH12 | 0x19 | SA0 = 1 |
| INA219 | 0x40 | A0 = A1 = GND |
| ADS1115 U5 | 0x48 | ADDR = GND |
| ADS1115 U6 | 0x49 | ADDR = VDD |
| AW9523B | 0x58 | AD0 = AD1 = GND |

**Supply chain (M-E02).** J2 (VBAT_SW) → step-up to +9V → e-fuse → 20 mΩ shunt → thermostat (J3) → VM. The thermostat is in series with the 9 V supply.

Divider checks:
- Step-up output: 1.212 V x (1 + 200 k / 30.9 k) = 9.06 V.
- VM sense: 9 V x 33 / 133 = 2.23 V at ADC2 AIN2.
- e-fuse turn-on point: 1.2 V x 122 / 22 = 6.6 V (est., EN threshold recalled).

## 5. Cables and wires, pin by pin (from the final layouts)

Board coordinates are each board's KiCad frame. "Pin 1 at" is the copper pad.

| Link | End A | End B | Assumed | What the founder checks with the meter |
|---|---|---|---|---|
| **Head cable** (PicoBlade 6-way, 100 mm, Molex 15134) | Head J5 (53398-0671 vertical, underside): 1 +3V3_SW (60.44, 81.42), 2 GND, 3 SDA_C, 4 SCL_C, 5 SPEED, 6 FG (60.44, 75.17), 1.25 pitch | Fan J4 (53261-0671, top): 1 +3V3_SW (50.67, 61.20), 2 GND, 3 SDA, 4 SCL, 5 SPEED, 6 FG_NFAULT (56.92, 61.20) | 1 to 1 (definition 5.5) | Beep plug A wire 1 to plug B wire 1, and so on for all six. If it is 1 to 6, the cable is "crossed": tell the board job before ordering (gate G4) |
| **Drum cable** (PicoBlade 5-way, 100 mm) | Fan J5 (53261-0571): 1 +3V3_SW (62.80, 54.70), 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK (67.80, 54.70) | Hall J1 (53261-0571): 1 +3V3_SW, 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK | 1 to 1 | As above. Crossed = "no cartridge" (fails safe) |
| **Exhaust probe** (PicoBlade 2-way, 150 mm) | Fan J6: 1 T_EXH (36.30, 49.38), 2 GND (36.30, 50.62) | Probe J1: 1 T_SENSE, 2 T_RETURN (thermistor between them) | either | None needed (the thermistor has no polarity) |
| **Intake probe** (PicoBlade 2-way, 50 mm) | Hall J2: 1 T_INTAKE, 2 GND | Probe J1 | either | None needed |
| **Fan supply** (2 x 22 AWG silicone, red and black) | Head J3 (underside): pole 1 VBAT_SW at y 21.85, silk "+"; pole 2 GND at y 25.85, silk "-" | Fan J2 (top): pole 1 VBAT_SW at x 47.90, silk "+"; pole 2 GND at x 51.90, silk "-" | red + to +, black - to - | **Critical.** Reversed, the 28 AWG signal-ground wire would carry the short. Check with the meter, before the first power-up, that head J3 "+" goes to fan J2 "+" |
| **Battery, plug** | Head J1 (PH 2-way, underside): pin 1 VBAT via F1 (66.69, 72.50), silk "+"; pin 2 minus (64.69, 72.50) | Pack plug (as bought) | no standard | Meter on the pack plug: plus must land on pin 1. With USB unplugged (F1) |
| **Battery, wires** | Head J2 (WAGO, underside): pole 1 + via F2 at y 25.85, silk "+"; pole 2 - at y 21.85, silk "-" | Pack wires | - | Meter on the pack: red is +. Use one pack input only ("ONE PACK ONLY") |
| **Motor** | Fan J1 (WAGO 3-pole): pole 1 U (x 64.35), 2 V (60.35), 3 W (56.35) | Motor leads | any order | If the wheel turns backwards, swap two leads |
| **Thermostat** | Fan J3: pole 1 TSTAT_OUT (x 37.25), pole 2 VM (x 41.25) | Thermostat leads | either | It has no polarity. Meter: continuity through it when cold |

## 6. Order files

The release script already proves the following for every board, and so did my re-run:
- the parts list, the placement file and the board hold the same parts;
- every part has an LCSC number;
- the Gerbers and drill files equal the board;
- the outline, the layer count and the 3D model are consistent.

For the panels, the panel parts list is the single board's list times 3 (Hall board) or times 4 (probe board), with the same rotations.

| Board | Outline (Gerber) | Layers | Thickness to order | Holes | Tallest part, top | Tallest part, underside | Definition / for_cad |
|---|---|---|---|---|---|---|---|
| M-E01 head | Ø74.6 (74.600 x 74.600) | 4 | 1.0 mm, TG155, ENIG, black | as drill file | SW1 1.50 (limit 2.0) | J1 5.50 (in the D-zones, off the pack; definition check ok) | agree |
| M-E02 fan | Ø50 with notches, 49.843 x 50.000 | 4 | 1.0 mm, TG170, ENIG | 215 plated | J1-J3 4.50 (limit 4.5) | C17, C21 1.60 (limit 3.4) | agree |
| M-E03 Hall | 26 x 12 (panel of 3) | 2 | 0.8 mm, ENIG, vias tented | - | J1 3.40 | none | agree |
| M-E04 probe | 22 x 8 (panel of 4) | 2 | 0.8 mm, ENIG | - | J1 3.40 | none | agree |

**Placement preview: pin 1 of every chip and polarised part** (from `review/pin1_map.txt`).
- Each entry says which side of the part pin 1 sits on, **seen from the top of the board**.
- For an underside part, look at it in JLCPCB's bottom view: there left and right swap.
- In the preview, JLC's pin-1 dot (or the diode's cathode bar) must be on that side.

| Board | Part (rotation in file) | Pin 1 must be at |
|---|---|---|
| M-E02 | **U1 MCF8316A** (top, 180) | **lower-right** corner (DVDD pad); the chip's long sides run up and down |
| M-E02 | U2 TPS61088 (top, 180) | bottom (VCC pad) |
| M-E02 | U3 TPS259621 (top, 90) | lower-left (GND pad) |
| M-E02 | U5 ADS1115 (top, 0) | upper-left |
| M-E02 | U4 INA219 (under, 0) | lower-left (seen from below: lower-right) |
| M-E02 | U6 ADS1115 (under, 270) | upper-left (seen from below: upper-right) |
| M-E02 | Q1 (under, 270) | upper-left (from below: upper-right) |
| M-E02 | Q2, Q3 (under, 180) | upper-right (from below: upper-left) |
| M-E02 | J4, J5 (top, 0), J6 (top, 270) | mouths at the board edge: J4, J5 facing the front edge, J6 the left notch. The placement centre is 0.6 mm off the pads (WARN): align the body on the pads |
| M-E02 | J1, J2, J3 WAGO | the wire entries, as on the fabrication drawing |
| M-E01 | **U1 ESP32-C3-MINI-1** (under, 270) | pin 1 upper-left (from below: upper-right). The antenna end where the fabrication drawing shows it. The placement centre is 2.7 mm off the pad centre: align the module outline on the silk outline |
| M-E01 | U2 BQ24075 (top, 0), U4 AW9523B (top, 0), U6 LIS2DH12 (top, 0) | upper-left |
| M-E01 | U3 TPS63001 (top, 90) | lower-left |
| M-E01 | U5 USBLC6 (under, 270) | upper-left (from below: upper-right) |
| M-E01 | U7 SN74LVC1G132 (under, 0) | lower-left (from below: lower-right) |
| M-E01 | Q1 CSD25402 (top, 90) | left (source pins) |
| M-E01 | Q2 CSD17581 (top, 270) | right |
| M-E01 | Q4, Q9, Q10, Q12, Q13 (top, 0) | upper-left (gate) |
| M-E01 | Q5, Q6, Q7, Q8 (top, 90) | lower-left (gate) |
| M-E01 | D20 SMAJ22A (under, 0) | cathode bar to the left (from below: right) |
| M-E01 | D21 1N4148WS (top, 0) | cathode bar to the left |
| M-E01 | BZ1 (under, 270) | + pad upper-right (from below: upper-left) |
| M-E01 | J1 PH (under, 180), J4 USB-C (under, 0), J5 PicoBlade (under, 90) | the mouths at the positions on the fabrication drawing. J4's and J5's placement centres are off the pads (WARN) |
| M-E01 | LEDs: cathode (pin 1) side | D1 lower-left; D2-D5 bottom; D6 lower-right; D7 upper-right; D8-D11 top; D12, D13 upper-left; **D14 right, D15 left, D16 right, D17 left**; D18 lower-left. The rotations alternate on the front group, so check every LED. Each cathode must sit on the pad wired to its 33 Ω or 68 Ω resistor |
| M-E03 | U1 TMAG5231 (180) | bottom (GND pad, pin 1) |
| M-E03 | J1 (180), J2 (0) | pin 1 of J1 at the right end, of J2 at the left; mouths as on the fabrication drawing |
| M-E04 | J1 (90) | mouth at the board's end |

## 7. Release checks re-run (28 November)

| Board | Result | Parts list and placement file vs released |
|---|---|---|
| M-E01 head (`--layers 4 --allow-bottom`) | 44 PASS, 3 WARN, 0 FAIL | identical |
| M-E02 fan (`--layers 4 --allow-bottom`) | 43 PASS, 3 WARN, 0 FAIL | identical |
| M-E03 Hall (`--layers 2`) + panel | 39 / 3 / 0; panel 20 / 1 / 0 | identical (single and panel) |
| M-E04 probe (`--layers 2`) + panel | 39 / 3 / 0; panel 20 / 1 / 0 | identical (single and panel) |

The WARNs on every board are the same three items, all for you to check on the website: unverified LCSC numbers (F6), placement centres off the pads, and orientation to check in the preview (section 6).

## 8. What I could not check, and what only a real board proves

**Not checkable here** (no web access, no PDFs):
- the makers' datasheets themselves (section 9);
- every LCSC number, stock and price;
- JLCPCB's own footprint orientations;
- the Molex cable drawings.

**Not re-done by me** (I relied on the designers' checks and the release script): copper spacing beyond DRC, the antenna keep-out of the ESP32 module, heat, the routing and the 3D fit.

**Only a real board proves:**
- the driver's buck and AVDD at temperature;
- I2C through the two isolators in series (the timing at 100 kHz);
- the Hall field at the switch with the glass;
- the thermal-pad contact on the hat;
- that the TPS61088 starts into the driver's capacitors;
- the e-fuse current limit;
- the boards' temperatures in a cook.

The bench order is in the boards' READMEs and R10 8.3.

## 9. Datasheet checks to do with the PDFs open, before paying

Start with the driver's open points from R10 section 8.

| # | Part | Check | Expected | If different |
|---|---|---|---|---|
| D1 | MCF8316A (TI SLLSFI0C or newer) | Figure 5-1 and table 5-1: pin 1 on a 12-pad side; 9-11 VM; 13-20 outputs and PGND; 22-25, 36, 37, 39 NC; 38 SOX. Drawing RGF0040E: body 5 x 7, pad 3.7 x 5.7, lands 0.6 x 0.25, rows 4.8 and 6.8 apart | as in section 3 | **Stop the order** |
| D1b | MCF8316A | R10 8.1 items 2-7: I2C only at standstill; buck 22 Ω with factory settings at 9 V; DRVOFF internal pull-down; an unpowered chip on the bus; reel pin-1 quadrant | as R10 | R10 says what to do for each |
| D1c | MCF8316A, LCSC C3681167 | It is MCF8316A**1V**RGFR (not -Q1, not C or D) and in stock | as written | Do not substitute any other variant |
| D2 | MCF8316A | Absolute maximum of DRVOFF, SPEED/WAKE, FG and nFAULT with VM = 0 | 3.3 V through 10 kΩ allowed (F9) | Tell the board job |
| D3 | Murata GRM155R70J105KA12D (C19, C24) | DC-bias curve at 3.3 V | 0.7 µF or more effective | F3: change C24's LCSC number to a 1 µF 0402 X7R, 10 V or more, with that curve |
| D4 | TPS259621 | Pin 8 OVCSEL left open: which clamp or OVP? EN/UVLO threshold; ILM 1.00 kΩ gives what current limit? | 13.7 V clamp; about 1.2 V EN threshold; limit at or above 2 A (est.) | **Stop the order** if open gives under 9.5 V |
| D5 | TMAG5231C1DQDMRR (TI SLYS042) | DMR pin table: 1 GND, 2 NC, 3 OUT, 4 VCC; output **low** with the magnet; push-pull or open drain; the "C1" operate point at 3.3 V | as stated | **Stop the order** (the interlock depends on it) |
| D6 | TPS61088 | Absolute maximum of VOUT and SW (R10 8.1 item 8); V_REF 1.212 V; R_ILIM 90.9 k and R_FSW 301 k values; MODE = GND meaning | 14.5 V or more; 9.06 V out | Tell the board job |
| D7 | BQ24075 | EN1/EN2 table (00 = 100 mA, 10 = 500 mA, 01 = ILIM resistor, 11 = suspend); K_ISET 890 AΩ; K_ILIM 1550 AΩ; TS window with a B3950 thermistor | as section 4 | Tell the board job |
| D8 | DMG1013UW-7, 2N7002W, CSD25402Q3A, CSD17581Q3A | Pinouts: SOT-323 1 G, 2 S, 3 D; NexFET 1-3 S, 4 G, pad D | as section 3 | **Stop the order** |
| D9 | LIS2DH12 | Pin 11 INT2, pin 12 INT1; pin 5 to GND | as section 3 | Tell the board job |
| D10 | MLT-5020 (C94598) | Pad positions and which pad is + | as the footprint's description | Tell the board job |
| D11 | Molex 53261 drawing | Nail width fits the 1.525 mm pad of the probe board; rating 105 °C | yes | Tell the board job |
| D12 | ESP32-C3-MINI-1-**H4X** (C41349510) | The 105 °C version, 4 MB flash | yes | Do not accept the 85 °C version (brief 10.7) |
| D13 | AW9523B | Power-up state of P1_3 (V3SW_EN_N), P1_4 (BUZ_EN) and P1_5 (ILIM_HI): input or output, and which level | input or high (R40 then keeps +3V3_SW off) | Firmware sets them first. No board change |

## 10. What the firmware will depend on (pins and addresses)

**Controller ESP32-C3-MINI-1 (M-E01 U1).**

| GPIO | Module pin | Net | Use |
|---|---|---|---|
| 0 | 12 | NTC_BOARD | Board thermistor RT1 (10 k B3950 to GND; 10 k 0.1 % to 3.3 V), analogue |
| 1 | 13 | NTC_CELL | Cell thermistor RT2, same divider, analogue |
| 2 | 5 | SCL | I2C clock (strapping pin, 4.7 k up) |
| 3 | 6 | BATSENSE | VBAT x 100 k / 200 k, analogue |
| 4 | 18 | BTN_IN | Button, active low (10 k up, 1 k series, 100 nF) |
| 5 | 19 | PGOOD_N | Charger: USB present (low) |
| 6 | 20 | CHG_CE | High = charging off (100 k pull-down) |
| 7 | 21 | FG_IN | Driver speed pulses wired with its fault flag (1 k / 1 nF; 100 k down; 10 k up on the fan board) |
| 8 | 22 | SDA | I2C data (strapping pin, 4.7 k up) |
| 9 | 23 | BOOT_N | Boot strap, TP16 |
| 10 | 16 | FAN_EN_MCU | Fan supply on (high), through 1 k; R34 pull-down; vetoes Q5 (USB present) and Q6 (+3V3_SW off) |
| 18, 19 | 26, 27 | USB D-, D+ | Flashing and console |
| 20 | 30 | ACC_INT | LIS2DH12 INT1 |
| 21 | 31 | SPEED_PWM | Speed to cable pin 5 (470 Ω), PWM about 5 kHz, duty = rpm / 12,000 |

**AW9523B (0x58) ports.**

| Port | Net | Use |
|---|---|---|
| P0_0, P0_1, P0_2 | LED_W_F, LED_W_R, LED_W_L | White LED groups (front, right, left) |
| P0_3, P0_5, P0_7 | LED_A_F, LED_A_L, LED_A_R | Amber LEDs |
| P1_0, P1_2, P1_6 | LED_R_F, LED_R_L, LED_R_R | Red LEDs |
| P0_6 | CHG_N | Charger status, input |
| P1_3 | V3SW_EN_N | Low = +3V3_SW on |
| P1_4 | BUZ_EN | Buzzer enable |
| P1_5 | ILIM_HI | High = 1.29 A input limit |
| P0_4, P1_1, P1_7 | - | Spare |

The reset pin has a 10 k pull-up; INT is not connected.

**Chips on the fan board.**
- **INA219 (0x40):** 20 mΩ shunt between the e-fuse and the thermostat; bus voltage is read at 9 V.
- **ADS1115 U5 (0x48):** AIN0 exhaust, AIN1 intake, AIN2 deck, AIN3 test pad TP18. Each is a probe (10 k B3380) with a 3.3 k pull-up to +3V3_SW and 100 nF; an open probe reads about 3.3 V.
- **ADS1115 U6 (0x49):**
  - AIN0: fan board thermistor RT1 (10 k B3380, 3.3 k pull-up);
  - AIN1: Hall level;
  - AIN2: VM x 33 / 133;
  - AIN3: +3V3_SW x 1/2.
- **MCF8316A (0x01):** behind its own isolator. Settings come from `research/R10_mcf8316a_regs.h`.

**Firmware rules this review adds or repeats.**
- **R1 (F2):** console on the built-in USB serial port only. GPIO21 is set as the speed output at 0 % before FAN_EN is set high. FAN_EN is never high while GPIO21 is not the speed output.
- **R2:** nine SCL clocks at start, and SDA/SCL are never driven low at reset (GPIO2 and GPIO8 are strapping pins).
- **R3:** the driver is talked to only at standstill, at 0x01, by a bit-banged routine. Write the settings and read them back after every fan power-up. Never burn its memory and never set its self-test bit (definition 5.11).
- **R4:** set the AW9523B's ports before switching +3V3_SW on (D13).
- **R5:** "fan board not found" means FAN_EN off within 1 s. FG low and steady for more than 50 ms means a fault: read the driver's registers after the stop.

## 11. Order checklist (one page, four boards)

0. **Before anything.**
   - Open every LCSC number of the four `fab/*_bom_jlc.csv` files on jlcpcb.com/parts. The MPN must equal the one in `fab/*_bom_full.csv`, and the part must be in stock.
   - Do datasheet checks D1 to D13 (section 9).
   - Beep the three ready-made multi-way cables (section 5; gate G4).
   - Stop if D1, D4, D5 or D8 fails.
1. **M-E01 head board.**
   - Upload `head_board/fab/P1_M-E01_head-board_gerbers.zip`.
   - 4 layers; 1.0 mm; FR-4 TG155; ENIG; black mask; via covering Tented; default stack-up; Confirm production file: Yes; PCB qty 5.
   - Assembly: Standard, **both sides**, qty 2, tooling holes by JLC (edge rails outside the round outline only), Confirm parts placement: Yes.
   - BOM `fab/P1_M-E01_head-board_bom_jlc.csv`, CPL `fab/P1_M-E01_head-board_cpl_jlc.csv`.
2. **M-E02 fan board.**
   - Upload `fan_board/fab/P1_M-E02_fan-board_gerbers.zip`.
   - 4 layers; **1.0 mm** (not 1.6); FR-4 **TG170** (or the highest offered); ENIG; Tented (take "epoxy filled and capped" if it is cheap); PCB qty 5.
   - Assembly: Standard, both sides, qty 2, Confirm parts placement: Yes.
   - BOM `fab/P1_M-E02_fan-board_bom_jlc.csv`, CPL `fab/P1_M-E02_fan-board_cpl_jlc.csv`.
3. **M-E03 Hall board (panel of 3).**
   - Upload `hall_board/panel/fab/P1_M-E03_hall-board_panel_gerbers.zip`.
   - 2 layers; 0.8 mm; ENIG; Tented; "Panel by Customer", 1 design; PCB qty 5.
   - Assembly: Economic, top, qty 2 panels, tooling holes by customer, Confirm parts placement: Yes.
   - `panel/fab/*_panel_bom_jlc.csv` and `*_panel_cpl_jlc.csv`.
4. **M-E04 probe board (panel of 4).**
   - Upload `probe_board/panel/fab/P1_M-E04_probe-board_panel_gerbers.zip`.
   - Same options as step 3.
   - Assembly qty 2 panels; panel BOM and CPL.
5. **Placement preview, every board.** Go through section 6's table. Above all:
   - the **MCF8316A pin-1 dot at the lower-right** of fan board U1;
   - the ESP32 module's outline and antenna end as on the drawing;
   - every LED's cathode;
   - every SOT-23 or SOT-323 gate pin;
   - TMAG5231 pin 1 at the bottom.
   If a part is turned, correct it in JLCPCB's preview, or set its `JLC_Rotation` field and re-run the release. **Never edit the CSV by hand.**
6. **Parts to confirm in stock, and the alternates.**

   | Parts | If out of stock |
   |---|---|
   | ICs: MCF8316A1VRGFR, TPS61088QRHLRQ1, TPS259621DDAR, INA219AIDCNR, ADS1115IDGSR, ESP32-C3-MINI-1-H4X, BQ24075RGTR, TPS63001DRCR, AW9523BTQR, LIS2DH12TR, TMAG5231C1DQDMRR, USBLC6-2SC6, SN74LVC1G132DBVR | No alternate without the board job. Order the same MPN through JLCPCB parts sourcing |
   | Connectors: Molex 53261-0271, -0571, -0671; 53398-0671; JST S2B-PH-SM4-TB; WAGO 2060-452 and -453; GCT USB4105-GF-A | Same MPN through parts sourcing. JST SH only with the lead's waiver (definition R-10) |
   | FETs | The same MPN (pinout D8) |
   | Passives | Any part of the same value and size, X7R or better, the same or a higher voltage. For the fan board, every part must be rated 105 °C or more |

7. **Keep** the uploaded files, `*/reports/fab_report.md` and this review together with the order confirmation.
