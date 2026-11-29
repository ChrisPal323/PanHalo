#!/usr/bin/env python3
"""Write R10_sources.csv: repository, file, commit, licence, chip variant, what was taken, how far to trust it."""
import csv, sys, os
W = os.environ['R10_SCRATCH'] + '/r10_work'   # session scratch directory holding r10_work/
T = '/home/user/panhalo/proto/research/r10_tools'
commit = {}
for line in open(T + '/clones.tsv'):
    p = line.rstrip('\n').split('\t')
    commit[p[0]] = p[1]
for line in open(T + '/raw_files.tsv'):
    p = line.rstrip('\n').split('\t')
    commit.setdefault(p[0], p[2])
lic = {}
for line in open(W + '/repo_lic.tsv'):
    p = line.rstrip('\n').split('\t')
    lic[p[0]] = p[1] if len(p) > 1 else '?'
LIC_FIX = {'MikroElektronika/mikrosdk_click_v2': 'MIT-style text in LICENSE.md and in each file header',
           'tettou771/MCF8316A_I2C': 'LICENSE.md present but empty',
           'jeremie5/ozealis': 'CC BY-NC 4.0', 'espressif/kicad-libraries': 'CC-BY-SA 4.0 with KiCad library exception',
           'bdebyl/kicad-symbols': 'CC-BY-SA 4.0 with KiCad library exception (mirror of the KiCad library)',
           'KiCad/kicad-symbols': 'CC-BY-SA 4.0 with KiCad library exception (old archived mirror; not used)',
           'brown-studios/minuet': 'MIT (software, documents); CERN-OHL-S v2 (hardware)'}
commit['KiCad symbol library 9.0.7 as installed on this machine (not fetched from GitHub)'] = 'local installation, version 9.0.7'
LIC_FIX['KiCad symbol library 9.0.7 as installed on this machine (not fetched from GitHub)'] = 'CC-BY-SA 4.0 with KiCad library exception'
DS = 'TI document, copyright Texas Instruments: only facts (numbers, names, pin and register tables) were taken; the PDF is not copied into the project'
ROWS = [
 # repo, files, variant, what, trust
 ('sqrtmo/MCF8316A_test_PCB', 'doc/datasheets/mcf8316a.pdf', 'A', 'TI datasheet SLLSFI0C rev. C (June 2023), 168 pages, SHA-256 eed08c894d4fecfe1b660862b67045151dab0c543c15c25f143f52521ee2fa2c: pin figure 5-1 and table 5-1, RGF0040E outline/land/stencil drawings, electrical tables, application circuit, I2C protocol, register map, default values. ' + DS, 'PRIMARY. Same bytes found in 3 repositories (this one, johntron/astrophotography, rich21044 x2)'),
 ('johntron/astrophotography', 'telescope/tracking-mount/controller/docs/*.pdf', 'A', 'Same datasheet file (identical SHA-256); MCF8316AEVM user guide SLLU338 (Aug 2021: EVM schematic); tuning guide SLLU335A; application notes SLLA575, SLLA621. ' + DS, 'PRIMARY (TI documents). EVM guide is for the pre-production part'),
 ('rich21044/Openmower-for-Landroid-WR141E', 'Documents/mcf8316a.pdf; Hardware/MCF8316A/mcf8316a.pdf', 'A', 'Same datasheet file (identical SHA-256)', 'PRIMARY'),
 ('benjibst/equilibot', 'pcb/datasheets/mcf8316a.pdf', 'A', 'Datasheet rev. C as served in November 2025 (other bytes; text differs only in the orderable-parts addendum dated 9 Nov 2025): shows rev. C was still current then', 'PRIMARY'),
 ('devodog/stm32', 'Nucleo-F302R8/foc-i2c/mcf8316a.pdf', 'A', 'Datasheet rev. C (annotated copy); not used beyond the revision check', 'PRIMARY'),
 ('JuKimpfler/MCF8316_Lib', 'slla662.pdf; mcf8316c-q1.pdf; MCF8316_lib.cpp', 'C (and family)', 'TI application note SLLA662 (March 2025) "How to Program I2C for MCx83xx": clock stretching (not in the A), 100 us byte gap, NACK retries, CRC details, address change. MCF8316C-Q1 datasheet SLLSFV2 for the variant comparison. Code: C-variant driver, comments only. ' + DS, 'PRIMARY for the PDFs; the code is untested by its own pull-request texts'),
 ('Toxicable/esphome-components', 'components/mcf8316d/mcf8316d.pdf; components/mcf8316d/README.md, AGENTS_KNOWLEDGE.md; components/mcf8329a/notes', 'D (and MCF8329A)', 'MCF8316D datasheet SLLSFX9A for the variant comparison; bring-up notes for a low-inductance outrunner (start-up tune, forced MPET with zero parameters, buck current limit faults, 50 kHz bus speed)', 'PDF primary; notes are one developer\'s experience with the D variant'),
 ('MikroElektronika/mikrosdk_click_v2', 'clicks/brushless33/lib_brushless33/include/brushless33.h; src/brushless33.c; example/main.c; README.md', 'A', 'Vendor library of the Brushless 33 Click board (MCF8316A): control word, byte order, CRC-8, 16/32/64-bit transfers, fault read (64-bit at 0xE0), fault clear, register addresses and field masks, complete default register set for an A2212/13T 1000KV motor', 'HIGH: commercial board vendor, example written for real hardware. 5 mask typos found against the datasheet'),
 ('RRoSierra/Brushless-MIKROE-33-Click-Test-for-Arduino', 'brushless.h.txt; brushless.c.txt; main.txt', 'A', 'Arduino port of the MikroE library (same register table): note that the first read may be NACKed', 'Not independent of MikroE'),
 ('sqrtmo/MCF8316A_driver', 'MCF8316A_drv.py; regs.py; defaults.py; main.py', 'A', 'MicroPython driver (Raspberry Pi Pico): 50 kHz bus, 200 us pauses, read = write 3 bytes, stop, read 4; EEPROM write 0x8A500000 / read 0x40000000 with 100 ms waits; register addresses and bit layouts; factory register values read from a chip (with parity bits); register set for an A2212 1000KV motor', 'MEDIUM-HIGH: written with the test PCB; no statement of test results'),
 ('sqrtmo/MCF8316A_test_PCB', 'BLCD_BerdAir.kicad_sch; MCT8316AV.kicad_sch; BLCD_BerdAir.kicad_pcb; parts/; doc/motor_info.txt; README.md', 'A chip on an MCT8316A symbol', 'Pin numbers (sister-chip symbol), footprint (12/8/12/8), application circuit of a two-channel test board, motor data of the A2212 (13.8 uH, 0.110 ohm, 14 poles)', 'MEDIUM: symbol is the trapezoidal sister MCT8316A1VRGFR (pins 36-38 named DACOUT)'),
 ('pfostenberg/MCF8316Json2C', 'readme.md; mu_bldc_ti.h; MCF8316A_example.c', 'A (and MCT8316A)', 'Register addresses (A and MCT lists kept apart), example register set from the TI GUI, README warning: I2C traffic while the motor spins can stop the A variant (TI forum thread 1085557), fixed in the C variant', 'MEDIUM: tool author reports the bug second-hand with a link; the TI forum itself could not be opened from here'),
 ('hkesoglu/MCF8316A_GUI', 'src/main.cpp; README.md', 'A', 'ESP8266 Arduino register browser: address 0x01, control bytes 0x90/0x10 + 12-bit address, little-endian data, stop then read, no CRC; field layout of the shadow registers', 'MEDIUM: screenshots show it working'),
 ('sdvcn/mcf8316_gui_stm32', 'readme.md; i2ctools.c; crc8.c', 'A', 'STM32 rewrite of TI\'s MSP430 EVM firmware, works with TI GUI 1.1.8: repeated-start read, plain HAL transfers without byte gaps', 'MEDIUM'),
 ('jnavudu2/ECE445Battlebots', 'code/battle_bot/main/mcf8316a.c; includes/mcf8316a_config.h; i2c_esp.c; code/log.md; notebooks/*/notebook.md; boards/', 'A', 'ESP-IDF code (write only, 40 kHz) and lab notebooks of a board with three MCF8316A: no ACK until SPEED/WAKE was driven high, 100 % PWM pulse needed to start, same address 0x01 on all chips (I2C multiplexer), I2C used for configuration only', 'LOW for the code (wrong data length and byte order, a 9-digit constant); MEDIUM for the notebook observations (real hardware)'),
 ('tettou771/MCF8316A_I2C', 'README.md; src/MCF8316A_registers.h; src/MCF8316A_I2C.cpp', 'A', 'README notes (100 us byte gap, I2C unstable while spinning); shadow register addresses agree with the datasheet', 'LOW: its README says it is unfinished and untested; its RAM register list contradicts the datasheet (invented names and addresses)'),
 ('dfieschko/Breakouts', 'MCF8316A PCBA/MCF8316A.kicad_sch; MCF8316A.kicad_pcb; README.md', 'A', 'Hand-drawn symbol "Texas_Instruments:MCF8316A" and hand-made footprint (TI land pattern numbers): pin numbers, footprint', 'Pins: good. Circuit: buck pins left unconnected, DGND not grounded: do not copy'),
 ('murexrobotics/electrical', 'archives/MCF8316A/MCF8316A.kicad_sch', 'A', 'Same symbol as dfieschko; pin numbers only', 'Draft with shorted nets (VM on GND): symbol only'),
 ('rich21044/Openmower-for-Landroid-WR141E', 'Hardware/MCF8316A/MCF8316A Module/*.kicad_sch, *.kicad_sym, *.kicad_mod; Changelog', 'A', 'Ultra Librarian symbol and footprints (2023); module circuit (22 ohm buck, 22 uF, 1 uF, 47 nF, 5 k pull-ups); changelog: boards built, no I2C answer until FG was pulled up to AVDD, address 0x01 refused by Linux SMBus tools, motor never proven', 'Pins and footprint: good. Circuit: built, I2C answered, motor run not reported'),
 ('AbhinavGarg90/ece445-pcb', 'battlebot.kicad_sch; local_symbol.kicad_sym; local_footprints.pretty/RGF0040E-*.kicad_mod', 'A', 'Ultra Librarian symbol and RGF0040E footprints (2026): pin numbers, footprint geometry (IPC and manufacturer variants), circuit with ESP32-C3', 'Pins and footprint: good. Circuit has oddities (capacitor on SW_BK, NC pins grounded)'),
 ('shobhitsinha04/battlebot', 'hardware/battlebot.kicad_sch', 'A', 'Same project as AbhinavGarg90 (same library download): not counted separately', 'Not independent'),
 ('IaMaAVerYRANdOmPerSoN/WROFutureEngineer', 'EDA/EDA.kicad_sch; EDA/lib/MCF8316A/KiCADv6/*', 'A', 'Ultra Librarian symbol (named PMCF8316A1VRGFR, production pin names) and RGF0040E footprints', 'Pins and footprint: good. Circuit: FG, SDA and SCL share one net: do not copy'),
 ('UWMedTechRobotics/uwmtr-thruster-control-board', 'uwmtr-thruster-control-board-hw/*-custom-symbols.kicad_sym; *.kicad_pcb', 'A', 'Symbol and footprint (copy of the Ultra Librarian model). Schematic is a KiCad 10 file: netlist not extracted', 'Pins and footprint only'),
 ('steewbsd/honiq', 'fmu/motor1.kicad_sch; fmu/fmu.kicad_pcb', 'A', 'Ultra Librarian symbol (2024); four drivers on one I2C bus; 5.1 k pull-ups to AVDD', 'Pins: good. Buck with 2.2 uH and 1 uF is outside the datasheet: do not copy'),
 ('williamthayer/DaisyBoards', 'Daisy_Board_Brushless/Daisy_Board_Brushless.kicad_sch; .kicad_pcb', 'A', 'SamacSys symbol and footprint QFN50P500X700X100-41N-D: pin numbers, footprint', 'Pins and footprint: good (independent of Ultra Librarian). Circuit: buck pins and exposed pad unconnected: do not copy'),
 ('johntron/astrophotography', 'telescope/tracking-mount/controller/telescope.kicad_sch; symbols/PMCF8316A1VRGFR/*', 'A (pre-production library file)', 'Pre-production library file names pins 36-39 DACOUT2/SOx, DACOUT1, DACOUT2, ALARM; the schematic copy has the production names; 47 uH + 22 ohm buck footprints', 'Shows the pin 36-39 history. Symbol lacks pins 2, 18, 21, 26: do not copy'),
 ('dulatello08/neodrone', 'hardware/design/motor_esc1.kicad_sch; MCF8316A.pretty/*.kicad_mod; README.md', 'A', 'Hand-drawn symbol (pin numbers agree). Footprint with 10 pads per side and a 5.5 x 3.5 pad: contradicts TI\'s drawing', 'WARNING EXAMPLE: wrong footprint in a public design'),
 ('xxxlzjxxx/MotorDriver', 'HARDWARE/MCF8316A_V10_211228/SCH/allegro/pstchip.dat, pstxnet.dat, pstxprt.dat', 'A chip on an MCT8316A symbol', 'OrCAD/Allegro netlist: pin numbers, footprint name VQFN40-7R0X5R0X0R5-5R7X3R7 (exposed pad 5.7 x 3.7), 47 uH buck with 2 x 10 uF 25 V, 4.7 k pull-ups, 24 V design', 'MEDIUM: gerbers present; no test report'),
 ('comedy1982-spec/pcb-viewer', 'datasheets/records/MCF8316A.json; datasheets/db/MCF8316A.html', 'A', 'Machine-made summary of datasheet rev. C: pin list, external parts, buck table, application range; note that the first (advance) edition named pins 36-39 differently', 'Derived from the datasheet: not counted as independent'),
 ('brown-studios/minuet', 'hardware/minuet/v4/fan.kicad_sch, minuet.kicad_pcb, library/MCF8316D/*; v3 and v4 design-and-errata.md', 'D', 'Fan controller with MCF8316D and ESP32-C3 (v3) / ESP32-C6 (v4): footprint (TI land pattern, 16 vias), buck disabled with FB_BK on external 3.3 V (TI note SLLA643), watchdog errata, heat at 4 A, register layouts differ between A, C and D', 'HIGH for what it is (a D-variant product); never mix its register map with the A'),
 ('brown-studios/esphome-mcf8316', 'README.md; components/mcf8316/registers.h', 'D', 'D-variant register addresses (for the difference table); README: not compatible with A or C', 'D only'),
 ('brown-studios/minuet-firmware', 'config/minuet/fan.h', 'D', 'How a fan product drives the D variant (motor profile fields, limits)', 'D only'),
 ('daliebaa/mcf8315d-esp32c3-driver', 'README.md; docs/speed_pwm.md; docs/config_reference.md; src/mcf8315d.cpp; include/config.h', 'MCF8315D (sister, D generation)', 'ESP32-C3 driver for a 9 V, 7-pole-pair fan: bit-banged I2C with a 100 us byte gap, bus recovery, 5 NACK retries, PWM on SPEED at 5 kHz, sleep and reset-value traps, 55 kHz carrier needed for the low-inductance motor, parity bit kept by the chip', 'HIGH relevance (same controller family, same voltage, same pole count); registers are NOT the A layout'),
 ('jeremie5/ozealis', 'docs/rev3-motor-driver.md; firmware/Rev 2/ozealis/motor.cpp', 'D', 'Blower with MCF8316D: follows SLLA662, 100 us byte delays', 'D only; background'),
 ('CrystalKeck27/mcf8316c-rs', 'src/registers/*; src/protocol/*', 'C', 'C-variant driver: only to see that C differs from A', 'C only'),
 ('jagersefriz/Bodensee-Adler-2vs2-Vision-2026-Software', 'lib/MCF8316C-Q1/*', 'C', 'C-variant code: comparison only', 'C only'),
 ('ToGit09/Code-KarlGustavIII', 'test/ablage/debug/ConfigBLDC.cpp', 'C', 'Arduino code with 100 us delays between bytes', 'C only'),
 ('Averyy/pcbparts-mcp', 'data/catalog/parts/motor-driver-ics/1627.jsonl', 'A, D', 'Parts-catalogue snapshot: LCSC C3681167 = MCF8316A1VRGFR, VQFN-40 (5x7); C42453588 = MCF8316DVRGFR; C6589896 = MCF8315A1VRGFR', 'Snapshot of unknown date: confirms the part number, not stock or price'),
 ('espressif/kicad-libraries', 'symbols/Espressif.kicad_sym; footprints/Espressif.pretty/ESP32-C3-MINI-1.kicad_mod', '-', 'Official symbol and footprint of the ESP32-C3-MINI-1 (53 pads)', 'HIGH (manufacturer)'),
 ('golioth/elixir-hw', 'input/sch/ESP32-C3-MINI-1-N4.kicad_sym; input/sch/LIS2DH12.kicad_sym', '-', 'Second pin table for ESP32-C3-MINI-1 and LIS2DH12', 'MEDIUM'),
 ('bdebyl/kicad-symbols', 'Power_Management.kicad_symdir/TPS2596xx.kicad_sym', '-', 'TPS2596xx symbol of the current KiCad library (not in the installed 9.0.7)', 'HIGH (KiCad library mirror)'),
 ('Student-Satellite-IITB/Electrical-Power-System', 'Libraries/PDB_components/TPS259621DDAT/TPS259621DDAT.kicad_sym', '-', 'Second pin table for TPS259621', 'MEDIUM'),
 ('jacksterb1234/Portable_Charger', 'Charger_Kicad/Component Libraries/ul_TPS61088RHLR/KiCADv6/2026-02-10_20-55-32.kicad_sym', '-', 'TPS61088 pin table (Ultra Librarian)', 'MEDIUM-HIGH'),
 ('plus381-robotics/kicad-parts', 'symbols/Plus381_Power.kicad_symdir/TPS61088RHLT.kicad_sym', '-', 'TPS61088 pin table', 'MEDIUM'),
 ('RoboticsBrno/Robotarna_KiCad_Library', 'Robotarna_KiCad_Library/RKL-DcDcConverters.kicad_sym; RKL-MEMS.kicad_sym', '-', 'TPS61088 pin table; LIS2DH12 pin table (INT1/INT2 swapped against the three others)', 'MEDIUM; LIS2DH12 entry disagrees'),
 ('BlueJayRacing/23xt_kicad', 'WSG_1.0/WSG_1.0/ul_TPS63802DLAR/KiCADv6/tps63802dlar.kicad_sym', '-', 'TPS63802 pin table (Ultra Librarian)', 'MEDIUM-HIGH'),
 ('VJSchneid/kicad-components', 'power/tps63802.kicad_sym', '-', 'TPS63802 pin table', 'MEDIUM'),
 ('ISSUIUC/ISS-PCB', 'libs/symbols/Regulator_Texas.kicad_sym', '-', 'TPS63802 pin table', 'MEDIUM'),
 ('korken89/kicad_libs', 'symbols/imu.kicad_sym', '-', 'LIS2DH12 pin table', 'MEDIUM'),
 ('KiCad symbol library 9.0.7 as installed on this machine (not fetched from GitHub)', 'Sensor_Energy.kicad_sym; Analog_ADC.kicad_sym; Battery_Management.kicad_sym; Interface_Expansion.kicad_sym; Sensor_Motion.kicad_sym', '-', 'Pin tables of INA219 (SOT-23-8 and SOIC-8), ADS1115, BQ24075, AW9523B and of LIS2HH12 / LIS2DE12 (sister parts of the LIS2DH12)', 'HIGH (reviewed library)'),
 ('mverdon/kicad-library', 'symbols/Sensor_Motion.kicad_sym', '-', 'Third LIS2DH12 pin table: LIS2DH12 takes its pins from LIS2HH12 (11 INT2, 12 INT1), as the sister part LIS2DE12 does in the installed KiCad 9.0.7 library', 'MEDIUM (looks like a copy of a KiCad library file)'),
 ('murexrobotics/docs', 'pages/elec/notes/5-5-23.md', 'A', 'Mentions the EVM; nothing taken', '-'),
 ('timblakely/pino-rs', 'notes/ee_components.md', '-', 'Part-choice note; nothing taken', '-'),
 ('mwuerms/bldc-driver-pcbs', 'docs/drivers.md', '-', 'Part list; nothing taken', '-'),
 ('hyweric/Electronic-Volumetric-Display', 'Electronic-Hourglass.PrjPcb', 'A', 'Altium project (binary files): not parsed', '-'),
 ('ologush/MCF8315D; ologush/MCF8315D_Breakout_Bringup; Toxicable/MCF8316A; KiCad/kicad-symbols; devodog/stm32 (code); benjibst/equilibot (schematic)', '-', '-', 'Looked at; nothing taken', '-'),
 ('GitHub issue search (REST)', 'issue 72724 in the tracker of a command-line coding-assistant tool (title: "Unverified claims stated as fact; destructive EEPROM write on second chip ..."; find it with the query MCF8316A is:issue); esphome/esphome#10346; JuKimpfler/MCF8316_Lib pull requests 1-3; alaudequest/Robocon-2024 issues 1, 2, 10, 13', 'A, C, D, MCT', 'User report of two MCF8316A chips lost after EEPROM writes (self-test flag); ESP-IDF 5.4.2 I2C regression seen with an MCF8316D; wake pulse on SPEED/WAKE; MCT8316 symbol with pins 26/27 swapped', 'Anecdotes: each from one reporter'),
]
with open(sys.argv[1], 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['repository', 'files', 'commit', 'licence (GitHub detection or licence file)', 'chip_variant', 'what_was_taken', 'trust_note'])
    for repo, files, var, what, trust in ROWS:
        first = repo.split(';')[0].strip()
        w.writerow([repo, files, commit.get(first, ''), LIC_FIX.get(first, lic.get(first, '')), var, what, trust])
print('rows', len(ROWS))
missing = [r[0] for r in ROWS if not commit.get(r[0].split(';')[0].strip()) and not r[0].startswith('GitHub')]
print('no commit recorded for:', missing)
