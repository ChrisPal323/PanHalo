# R10 work log (MCF8316A open designs)

Short running log so the job can be resumed after a machine restart.
Clones live in the session scratch directory, subfolder r10/ (the tools read its place from the environment variable R10_SCRATCH; it may be wiped by a restart: re-clone from R10_sources.csv with r10_tools/clone.sh). Netlists and parsed data: subfolder r10_work/.
Own scripts live in /home/user/panhalo/proto/research/r10_tools/.

## Log
- 2026-11-28 start. No R10 files existed. Created r10_tools/ and scratch r10/.
- Search phase 1 done (see R10_search_log.txt). Tools written: r10_tools/sexpr.py, kicad_sym_pins.py, kicad_fp_pads.py, ghsearch.sh, clone.sh.
- Cloned (list with commit hashes in r10_tools/clones.tsv): drivers (tettou771, pfostenberg, sqrtmo, Toxicable, hkesoglu, sdvcn, JuKimpfler, CrystalKeck27 [C variant], brown-studios x3 [D variant]),
  hardware (dfieschko, rich21044, dulatello08, AbhinavGarg90, steewbsd, williamthayer, benjibst, jnavudu2, UWMedTech, shobhitsinha04, murexrobotics, xxxlzjxxx, WROFutureEngineer, johntron, hyweric), others.
- NEXT: extract pin tables from each schematic/symbol (step 1), then footprints, then app circuit nets.
- KEY FINDING: copies of TI's own documents are inside the cloned repositories: datasheet MCF8316A SLLSFI0C (Rev. C, June 2023, 168 pages;
  identical SHA-256 eed08c89... in johntron, rich21044 (x2), sqrtmo; a Nov-2025 regenerated Rev. C copy in benjibst), tuning guide SLLU335A,
  EVM guide SLLU338, app notes SLLA575, SLLA621, SLLA662 (I2C programming, in JuKimpfler), MCF8316C-Q1 and MCF8316D datasheets.
  Text extracted to scratch r10_work/ds/*.txt (NOT copied into the project: copyright). Use them as the primary reference and cross-check designs/drivers against them.
- CRITICAL FINDING (datasheet Rev. C fig. 5-1 + RGF0040E drawing 4224999/B): package is 5 mm (x) by 7 mm (y); pins 1-12 are on a 7 mm LONG side,
  13-20 on a 5 mm short side, 21-32 long, 33-40 short. The first-revision footprint numbers 1-8 on a SHORT side (8/12/8/12): WRONG numbering (every pin shifted). Exposed pad 3.7 x 5.7 mm nominal
  (first revision assumed about 5.5 x 3.5). TI land: pads 0.6 x 0.25, pad-centre rectangle 4.8 x 6.8 mm, thermal land 3.7 x 5.7, paste 12 x (1.05 x 1.15), 69 %.
  Pin table 5-1: NC = 22-25, 36, 37, 39; SOX 38; DIR unused -> 10 k to AVDD; BRAKE unused -> 10 k to PGND. To be cross-checked against >= 3 open footprints.
- Tools added: ds_regs.py (datasheet register parser; scratch r10_work/ds/regs_A.json, regs_C.json, regs_D.json), ds_regs_dump.py, fp_summary.py, fp_sig.py, netlist_matrix.py.
- Netlists exported with kicad-cli from COPIES of the schematics (scratch r10_work/<design>/net.net, matrix.txt): dfieschko, murex, rich21044, sqrtmo, wro, neodrone, abhinav, shobhit, johntron, honiq, daisy, minuet4 (D variant). uwmtr = KiCad 10 file, not loadable.
- Findings so far: all library footprints (Ultra Librarian old/new, SamacSys, brown-studios) = 12/8/12/8 split, EP 3.7-3.8 x 5.7-5.8; only dulatello08/neodrone differs (10 per side: wrong).
  Pins 1-35, 40 agree everywhere. Pins 36-39: A production = NC,NC,SOX,NC (datasheet Rev C + UL + SamacSys); pre-release/EVM/MCT8316A/C/D differ (DACOUT/ALARM).
  EVM schematic (SLLU338): R9 22 ohm populated (L1 47uH, L2 22uH DNP), C2 22uF 10V, NC 22-25 tied to AGND, SCL/SDA 10k pull-ups to AVDD, FG 5.1k.
- NEXT: datasheet electrical chars + I2C + registers into CSV; drivers comparison; example configs; traps; other chips; report.
- Drivers read so far: MikroE Brushless 33 Click lib (MCF8316A, vendor-tested, MIT; full reg map + masks + default set for A2212/13T 1000KV; CRC on; 100 kHz std I2C),
  sqrtmo (MicroPython, 50 kHz, 200 us pauses; same A2212 motor; "chip defaults" read-back with parity bits), jnavudu2 (ESP-IDF, write-only, wrong DLEN/byte order: do not copy),
  tettou771 (says itself: untested draft), pfostenberg (JSON->C; README: A-variant silicon bug: I2C while spinning stops the driver, TI E2E thread 1085557, fixed in C).
- TI app note SLLA662: A variant has NO clock stretching (C/D have, 4.66 ms timeout); >= 100 us between bytes; NACK -> retry 5x; CRC poly 0x07 init 0xFF, test: 0x12 -> 0x8D; address change needs EEPROM burn + power cycle.
- GitHub issues cannot be listed per repo (API blocked) but REST search/issues works: found issue 72724 in the tracker of a command-line coding-assistant tool (user report: two MCF8316A chips died after EEPROM writes; self-test flag + gate-driver bit),
  esphome/esphome#10346 (ESP-IDF 5.4.2 I2C regression, NACKs with MCF8316D), JuKimpfler PRs (wake pulse on SPEED/WAKE; zero defaults), alaudequest notes (MCT8316 pins 26/27 swapped in their symbol).
- Datasheet defaults (table 8-3) decoded with regdecode.py: BUCK_SEL=5.0 V, BUCK_CL=600 mA, MAX_SPEED=0, SPEED_MODE=analog, DEV_MODE=standby, I2C addr 0x01, PWM 30 kHz, OCP 16 A retry.
- NEXT: remaining docs (minuet-firmware fan.h, ozealis, daliebaa, TI tuning guide/app notes), then write CSVs + header + report.
- Register cross-check done (scratch r10_work/drv_addrs_A.json, drv_fields_A.json, ds/variant_diff.json): MikroE 66/66 and sqrtmo 70/70 register addresses = datasheet;
  field masks: MikroE 237/242 agree (5 header typos), sqrtmo 272/273 agree (1 typo); tettou771 invents RAM registers (do not use); A vs C vs D: same shadow addresses, different fields,
  different control registers (A: DEV_CTRL 0xEA, ALGO_CTRL1 0xEC; C/D: ALGO_CTRL1 0xEA, ALGO_DEBUG1 0xEC) and different RAM variable addresses.
- Other chips: KiCad 9.0.7 installed has INA219, ADS1115 (extends ADS1015IDGS), BQ24075RGT, AW9523B; NOT: ESP32-C3-MINI-1 (Espressif official lib cloned: symbol+footprint),
  TPS61088 (3 open symbols = our symbol), TPS2596xx (newer KiCad lib mirror + IITB = our symbol), TPS63802 (3 open symbols agree), LIS2DH12 (2 agree, 1 swaps INT1/INT2).
  Fetched files listed in r10_tools/raw_files.tsv.
- TI tuning guide SLLU335A read: FG released high in sleep/standby (FG_CONFIG=0); recommended defaults table; MPET takes 10-15 s; fault handling.
- OUTPUT FILES WRITTEN (generated, can be regenerated): R10_mcf8316a_pins.csv (make_pins_csv.py), R10_mcf8316a_registers.csv + R10_mcf8316a_regs.h (make_regs.py; header compiles with gcc -Wall -Wextra -pedantic,
  CRC test vector 0x12 -> 0x8D OK, control-word examples OK). Example register sets in r10_tools/configs.py; proposed first-bench set in r10_tools/p1_start.py (ESTIMATES).
- Key facts for the report: factory EEPROM = datasheet table 8-3 (chip read-back in sqrtmo repo equals it; bit 31 = even parity kept by chip); MikroE runs A2212 at MAX_SPEED 1400 Hz, 25 kHz PWM;
  rich21044 changelog: no I2C ACK until FG pulled up; address 0x01 refused by Linux SMBus tools; jnavudu2: needed 100 % pulse on SPEED/WAKE; I2C only for configuration.
- STILL TO DO: R10_sources.csv (licences), main report R10_mcf8316a_open_designs.md, final checks, hand-back.
- fp_compare.py: our footprint's copper coincides with TI's land pattern (0.025 mm) when turned 90 deg, but our pad number = TI pin + 8 (or + 28): no pin matches. Fix = renumber + redo placement around U6.
- R10_sources.csv written (make_sources_csv.py). Licences from GitHub detection (scratch r10_work/repo_lic.tsv).
- NEXT: write R10_mcf8316a_open_designs.md (sections 0-9), then final review and hand-back.
- Report: sections 0-5 on disk (843 lines). Section 5 built from generated tables (scratch r10_work/sec5_tables.md, sec5_examples.md). NEXT: verify 5.3 bit positions by script, fix "buck factory value" wording, then sections 6 (traps T1-T24), 7 (other chips), 8 (founder's check table), 9 (files); final scan; hand-back.
- Report: section 6 (traps T1-T25) appended; buck resistor corrected to 1206/0.25 W; next: sections 7, 8, 9, header map line, final scan.
- Report: section 7 (other chips) appended. Next: section 8 (check table), 9 (files), header map line, final scan, hand-back.
- Report: section 8 (check table) appended. Next: section 9 (files/tools/limits), header map line, final scan, hand-back.
- Report: sections 0-9 complete (about 1240 lines). Remaining: full re-read for accuracy, name/path scan, regenerate CSV/header if tools changed, final hand-back.
- Final pass done: section 5.3 bit positions checked by script against the parsed datasheet (62 of 62); buck resistor size corrected to 1206 (0.11 W average at 9 V, estimate);
  traps T1-T25 written and re-checked against the source texts (EVM buck figure re-read as an image: R9 22 ohm fitted, L1/L2 DNP); motor figures aligned with research note R6
  (R 0.18 ohm cold = 0.27 ohm hot; VM needed 9.0 V at the 12,000 rpm point; driver loss 1.3 W at 2.06 A rms); other-chip pin lists re-read from the symbol files;
  sources file now 57 rows (added mverdon/kicad-library and the installed KiCad 9.0.7 library); header regenerated and recompiled (no warnings, CRC check value 0x8D).
- Table check (35 tables, all rows consistent), cross-reference check (all sections and T1-T25 resolve), name and path scan clean.
- JOB COMPLETE: deliverables are R10_mcf8316a_open_designs.md, R10_mcf8316a_pins.csv, R10_mcf8316a_registers.csv, R10_mcf8316a_regs.h, R10_sources.csv, R10_search_log.txt, r10_tools/.
