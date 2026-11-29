# Hall board M-E03, revision 2: design note

PanHalo P1, 28 November 2026. Folder `proto/pcb/hall_board/`. The design definition is `docs/P1_architecture_r2.md`
[DEF], sections 3.3, 3.9, 5.4, 5.5 and 5.10; the brief is `PROTO_BRIEF.md` [BRIEF]. The first revision of this board
(`../_r1_hall_board/`, a 24 x 12 tab with a JST PH socket) is replaced; its Hall-switch circuit is kept.
Calculations: `calcs.py` (output `reports/calcs.txt`), cited as {calc n}. Tags: [DS] TI TMAG5231 data sheet SLYS042D
(Sept 2022, read from a copy in a public GitHub repository, SHA-256 10b58e0f...81069), [WEB] seen in a web-search
result on 28 Nov 2026, [R8] research R8, [FB] the fan board's design note `../fan_board/DESIGN.md`, (est.) estimate,
**UNCONFIRMED** to be checked before ordering. Every LCSC number and stock figure is unconfirmed until it is opened on
jlcpcb.com/parts on the day of the order (gate G4).

## 1. What it does, in plain words

The Hall board is a strip of circuit board 26 x 12 mm that lies in a pocket of the lower drum's deck, on the cook's
side (270 degrees), right above one of the three small magnets in the cartridge's chimney. It does three things:

1. **Cartridge sensor.** A magnetic switch (a Hall switch) sits over the magnet's circle. Cartridge in and locked: the
   magnet is under the switch and its output goes low ("cartridge in"). Cartridge out, or turned 20 degrees to unlock
   it: the output goes high. On the fan board this one wire holds the motor driver off and cuts the motor's 9 V, with
   no program in between [DEF 5.3]. A missing board, a broken wire or no supply all read "no cartridge".
2. **Deck temperature.** A small temperature sensor (an NTC thermistor: a resistor whose value falls as it warms) on the
   board's top face reads the drum's floor and the air over it, for the log.
3. **Socket for the intake probe.** The intake-air probe (a probe board M-E04 under the deck) plugs into this board,
   and its signal rides on to the fan board in the same 5-wire cable.

Nothing on it is set up or adjusted, and nothing on it gets warm (it uses a few microwatts).

## 2. Where it sits, and what fixes its shape [DEF 3.3, 5.4]

| Item | Value | Source |
|---|---|---|
| Outline | 26.0 x 12.0 mm, corners R1, 0.8 mm thick, 2 layers, FR-4 TG155, ENIG | DEF 5.4 |
| Frame used in every file | x from the board's inner end (r 30.5) outward along the 270 degree line; y across, +y with the swirl (counter-clockwise seen from above). CAD: x_CAD = y, y_CAD = -(30.5 + x) | DEF 3.3, 5.4 |
| Seat | Pocket of the deck 26.8 x 12.8 with two crush ribs and two snap tabs; floor z 9.0 to 10.0; **top face z 10.8**; inboard of r 38 (x < 7.5) a window through the deck that the board bridges. No holes in the board | DEF 3.3 |
| Seal | All vias tented (solder mask over both ends); a bead of sealant round the board's edge, so no fan air leaks through the window | DEF 3.3, 5.4 |
| Faces | All parts on the top face; the underside is flat (no part, no pin) | DEF 5.4 |
| Height limits | Nothing over 0.5 mm inboard of x 9.5 (under the wheel); the sockets 3.4 mm (top z 14.2, mated plug to about z 14.7) | DEF 3.3, 5.4 |

## 3. Parts and why

| Ref | Part | Why this part | LCSC (status) | Rating | Where it sits |
|---|---|---|---|---|---|
| U1 | **TI TMAG5231C1DQDMRR** Hall switch, X2SON-4 1.1 x 1.4 x **0.4 mm** | DEF 5.4. Omnipolar (either pole of the magnet), push-pull output active low, BOP 2.0 / 3.0 / 4.0 mT, BRP 1.2 / 2.2 / 3.2 mT (min / typ / max at 25 C; the typical curves are flat from -40 to 125 C), 20 Hz sampling, 2 uA [DS 5, 7.5, 7.6, fig 7-5]. A SOT-23 switch is 1.1 mm tall: over the 0.5 mm limit | **C5220594** [WEB: 150 in stock, minimum 5]; extended. Second choice **TMAG5231C1GQDMRR, C5220595** [WEB] (same pins and thresholds, 216 Hz, 16 uA) | -40 to +125 C ambient, junction 150 C [DS 7.1, 7.3] | x 1.6, y 0 (r 32.1, on the magnets' circle) |
| C1 | 100 nF 16 V X7R 0402 (Samsung CL05B104KO5NNNC) | TI asks 0.1 uF or more at VCC [DS 9.3]; X7R keeps about 85 % at 100 C | **C1525** (recalled, JLC basic) | -55 to +125 C | beside U1, at (1.6, -2.05) |
| RT1 | **Murata NCU15XH103F6SRC**, NTC 10 k 1 %, B25/50 3380 K 1 %, 0402 | DEF 5.3: "NTC 10 k, B about 3380, 0402, rated 150 C (Murata NCU15XH103 class)"; same B as the fan board's own sensor, so one table in the firmware | **C333993** [WEB: Murata, 0402, 3380 K; stock seen 840 and 49,620 on two pages]; extended. Second choice NCP15XH103F03RC (125 C), C77131 (recalled) | **-55 to +150 C** [WEB: DigiKey, Farnell; AEC-Q200] | x 9.5, y 0 (r 40) |
| J1 | **Molex PicoBlade 53261-0571**, 5 circuits, 1.25 mm, side entry, SMD, 3.4 mm tall | DEF 5.4, 5.5: the drum cable to the fan board's E2-J5; 105 C family with ready-made cables (BP-54) [BRIEF 10.7] | **C392176** [WEB, fan-board job 28 Nov]; extended. If LCSC has none: JLCPCB parts sourcing (Molex 53261-0571) | -40 to +105 C [R8: Molex sheet; some distributors say 85 C] | x 12.5 to 23.9 (nails), y 1.8 to 6.0, mouth at the +y edge |
| J2 | **Molex PicoBlade 53261-0271**, 2 circuits | DEF 5.4, 5.5: the intake probe's 50 mm cable | **C177225** [WEB, fan-board job]; extended | as J1 | x 12.5 to 20.15, y -6.0 to -1.8, mouth at the -y edge |
| TP1 to TP5 | Bare round pads 1.0 mm on the top face (no part) | Test pads for the founder [task] | - | - | section 9 |

Parts considered and not used: a series resistor or protection diode in the supply line (the definition lists none; a
short on the drum cable is upstream of this board anyway, section 7); conformal coating (the solder mask covers
every track; nothing on the board is high-impedance enough for a film of grease to matter: a 1 MOhm leak beside the
NTC moves its reading by 1 % at 25 C).

### 3.1 The Hall switch's pins: two sources agree, one disagrees

| Pin | [DS] table 6-1 and figure 6-2 (top view) | KiCad 9.0.7 `Texas_X2SON-4-1EP_1.1x1.4mm` land (drawn from TI's DMR drawing for the DRV5032) | RoFI's Ultra Librarian symbol `TMAG5231C1GQDMRR` |
|---|---|---|---|
| 1 | GND, top left (pins 1 and 4 share one 1.1 mm end, 0.5 apart) | pad 1 at (-0.25, -0.775): top left; pad 4 at (+0.25, -0.775) | 1 GND |
| 2 | NC (float or GND; soldered for strength), bottom left | (-0.25, +0.775) | 2 NC |
| 3 | OUT, bottom right | (+0.25, +0.775) | 3 OUT |
| 4 | VCC, top right | (+0.25, -0.775) | 4 VCC |
| 5 (pad) | no connect: float or GND; soldered | 0.8 x 0.6 centre pad | 5 PAD-NC |

The symbols agree pin for pin. **RoFI's Ultra Librarian footprint (X2SON_31H1DQDMRR_TEX) puts pins 1 and 2 at one
end**, which contradicts TI's drawing; it is not used (it is the reason the brief asks for two sources). The land
check, pad by pad, is in `reports/footprint_review.md`. The thermal pad is tied to ground here (TI allows either).

**What a 180-degree error at assembly would do.** The chip's GND and VCC are at one end, OUT and NC at the other. Turned
round, its VCC lands on the NC pad (the chip is unpowered) and its OUT on the ground pad; the board's HALL wire then
meets the chip's GND pin and is pulled to about 0.6 V through the chip's protection diode: **the fan board would read
"cartridge in" for ever.** So: the pin-1 mark is checked in JLCPCB's placement preview (README step 7), the
first-power-on test moves a magnet to and from the switch (README section 6, DEF 6.3), and the firmware job is asked
to treat a Hall level between 0.45 and 2.0 V as a fault (a true low is under 0.38 V and a true high about 3.3 V,
{calc 2}).

## 4. Calculations

**4.1 Field at the switch** {calc 1}. The definition placed the sensing element 0.2 mm above the board (UNCONFIRMED,
U-9). TI's drawing puts it **0.25 +-0.05 mm above the package's underside** [DS fig 8-6]; with a solder joint of
0.03 +-0.02 mm (est.) the element is at **z 11.08 nominal, 11.15 at most** (brief: 11.5 or lower: met). With the lower
lid's own field model, unchanged:

| Case | Gap to the magnet (mm) | Off axis (mm) | Field (mT) | x 4.0 mT (highest operate point) |
|---|---|---|---|---|
| 3.0 mm glass, cold, nominal | 3.63 | 0 | 26.4 | 6.6 |
| 4.2 mm glass, hot, every tolerance of both lids at its worst | 5.95 | 2.1 | **5.8** | **1.45** (the brief asks 1.4; the definition had 1.47) |
| 4.2 mm glass, hot, root sum of squares | 5.73 | 1.2 | 7.3 | 1.8 |
| Cartridge turned 20 degrees to unlock (magnet 11.1 mm along the rim) | - | - | 0.60 (z component, dipole, est.) | against the lowest release point 1.2 mT [DS]: 2.0 x margin |

The release point of the definition ("about 1.0 mT", UNCONFIRMED) is now read: 1.2 mT minimum [DS 7.6].

**4.2 Supply and output** {calc 2}. 2 uA average, 2 mA peaks for 75 us every 50 ms [DS 7.5], from +3V3_SW through the
drum cable (43 mOhm: 0.1 mV drop). Output low into the fan board's pull-ups (0.63 mA [FB]): 0.38 V at most against the
driver's DRVOFF low threshold 0.83 V and the 2N7002's 1 V gate threshold; 13 % of the pin's 5 mA rating.

**4.3 Deck sensor** {calc 3}. The NTC sits between T_DECK and ground; its pull-up (3.3 k 0.1 % to +3V3_SW) and filter
(100 nF) are on the fan board [FB]. 2.48 V at 25 C, 0.78 V at 100 C, 0.49 V at 125 C, 0.32 V at 150 C; 116 ADC steps
per kelvin at 100 C. Self-heating 0.3 to 0.8 mW: under 1 K (est.). The same holds for the intake probe on J2.

**4.4 Copper.** The largest current on the board is the switch's 2 mA peak: 0.2 mm tracks (ground 0.3 mm, the rule
file's floor for that net class) are hundreds of times what is needed.

## 5. Connectors: pin-out against the mating part and cable

| Ref | Pin: net | Mates with | Source of the pin order |
|---|---|---|---|
| E3-J1 (53261-0571) | **1 +3V3_SW, 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK** | Drum cable, PicoBlade 5-way ready-made, 100 mm (Molex 15134 series, BP-54), to the fan board's E2-J5 (53261-0571 with the same order: `../fan_board/make_schematic.py`, J5) | DEF 5.5. **Valid for a cable wired pin 1 to pin 1** (UNCONFIRMED for the 15134 series: gate G4 beeps each cable) |
| E3-J2 (53261-0271) | **1 T_INTAKE, 2 GND** | Intake cable, PicoBlade 2-way, 50 mm, to the intake probe M-E04's J1 (1 sensor, 2 return) | DEF 5.5. Either cable type works: the probe is a bare NTC, so swapping its two wires changes nothing |

**If the 5-way cable turns out to be wired pin 1 to pin 5** (seen at G4): do not order as it is. Change the one line
`J1_ORDER` in `make_schematic.py` to the reversed order and re-run the scripts and the release (the layout script routes
from the pin numbers; the routing table is in `make_board.py`). What a reversed cable would do to this board as it is:
the switch's supply would come from the fan board's T_DECK line and its ground from T_INTAKE; it would sit at about
0.7 V, stay off, and the HALL line would stay high: "no cartridge" (safe), the two temperatures would read nonsense.
Nothing is damaged (the fan board's 3.3 k pull-ups limit every current to 1 mA).

The pin 1 of each socket is marked on the silkscreen by KiCad's pin-1 line beside the first contact.

## 6. Temperatures

The board's top face is in the fan's discharge (62 to 80 C on induction [DEF 5.8]); its underside over the window is in
the fresh air (37 C on induction). The brief's design case is air of up to 100 C in normal use; on a gas flame the air
here can pass 130 C until the firmware stops the fan and the cook lifts the lid off [BRIEF 10.5, 10.8; DEF 5.8].
Nothing on the board makes heat.

| Part | Rating | At 100 C (normal use, design case) | On gas, 130 C and more | Note |
|---|---|---|---|---|
| U1 TMAG5231 | -40 to +125 C operating, 150 C storage | 25 K margin | over its operating range above 125 C: may switch wrongly; not damaged up to 150 C | A wrong "no cartridge" stops the fan (safe). A wrong "cartridge in" with the cartridge out cannot happen in use: the cartridge is in whenever the lid is on a pan |
| C1 X7R | -55 to +125 C | 25 K | over above 125 C (capacitance falls, no failure expected) | |
| RT1 NCU15 | -55 to +150 C | 50 K | to 150 C | Reads to 150 C, for the log (DECK_LOG_C 110 C [DEF 5.11]) |
| J1, J2 PicoBlade 53261 | -40 to +105 C (Molex; some distributors list 85 C) [R8] | **5 K margin** | **over its rating** | The tightest part; no 125 C 1.25 mm socket with ready-made cables exists [R8]. For the lead (section 12) |
| FR-4 TG155, ENIG, lead-free solder | glass transition 155 C; solder melts 217 C | 55 K | | |

## 7. Faults (DEF 5.10, the rows that pass through this board)

| Event | What this board does | Result |
|---|---|---|
| Cartridge out, or turned to unlock | Magnet away: HALL goes high within 50 ms (one sampling period, 77 ms at the slowest [DS 7.5]) | Fan board: DRVOFF high and the 9 V cut (hardware); firmware: "no cartridge" [DEF 5.10] |
| Cartridge locked | HALL low | The light ring blinks once [DEF 5.10] |
| Drum cable unplugged or a wire broken | +3V3_SW or GND missing: the switch cannot pull low; HALL wire broken: the fan board's 10 k (R11) pulls the line high | "No cartridge", fan held off [DEF 5.10] |
| Intake probe unplugged or broken | T_INTAKE floats up to 3.3 V through the fan board's pull-up | "Probe open"; the firmware may report "intake not fitted yet" [DEF 5.11 item 12] |
| Deck sensor open | T_DECK at 3.3 V | "Probe open" in the log |
| +3V3_SW shorted to GND on this board (a cracked C1) | Shorts the head board's switched 3.3 V rail through the cable | The head board's switched-rail transistor and its supply limit it; "no cartridge" (safe). The fan board has no series resistor on this line [FB] (not changed here) |
| Drum cable wired pin 1 to pin 5 | Section 5 | Safe: "no cartridge" |
| U1 fitted turned 180 degrees | Section 3.1 | **Unsafe: reads "cartridge in"** - caught by the preview check and the magnet test |
| Board on gas above 125 C | Section 6 | The switch may misread; the fan is stopped by the heat rules first [DEF 5.11] |

## 8. Order: a panel of three, five panels made, two assembled

JLCPCB's assembly lines take a single board of 10 x 10 mm or more, 0.8 to 1.6 mm thick, and want edge rails
[WEB: JLCPCB PCBA capabilities via a search on 28 Nov 2026; the page itself could not be opened from here]. The board
is 26 x 12 x 0.8 with both sockets' mouths flush with its long edges, so it is delivered as a **panel of three boards
with 5 mm rails** (`panel.py`): the boards break out at small perforated tabs ("mouse bites") on their short outer end
and on their long edges at x 5.5 to 8.5, away from the sockets and the Hall switch. The holes sit 0.25 mm inside the
board's outline, so nothing sticks out beyond the outline after breaking (sand any rough spot flush; the pocket has
0.4 mm of clearance all round).

**How many:** JLCPCB makes at least five panels (15 boards); **assemble two panels: six boards.** One goes in the drum,
one is the bench board of the first power-on (DEF 6.3, 6.5), and four are spares: a board sealed into its pocket is
broken when it is cut out again, and gas tests may cook one. The nine unassembled boards cost almost nothing (est.).

## 9. Layout

Script `make_board.py`; every track is drawn by the script (no autorouter: eight short nets). Board frame as section 2.

| Item | Where (board frame, mm) | Why |
|---|---|---|
| U1 | (1.6, 0), turned 180 degrees: GND and VCC pads toward -y, OUT and NC toward +y | r 32.1 [DEF]; its capacitor sits right under VCC |
| C1 | (1.6, -2.05), pad 1 (+3V3_SW) at x 1.12 | 1.3 mm from U1's VCC pad |
| RT1 | (9.5, 0), along y | r 40 [DEF] |
| J1 | origin (18.2, 3.4), turned 180: nails x 12.5 to 23.9, body y 1.8 to 6.0, mouth flush with the +y edge; contact 1 at x 20.70 | DEF 5.4 |
| J2 | origin (16.325, -3.4): nails x 12.5 to 20.15, body y -6.0 to -1.8, mouth flush with the -y edge; contact 1 at x 15.70 | DEF 5.4 |
| Vias | 0.3 / 0.6 mm, all tented; four under J1's body at y 2.45 (one above each contact that leaves it), the rest beside U1 and as ground stitching | The two sockets' contact rows face each other 0.4 mm apart: every signal leaves them through a via |
| Underside tracks | +3V3_SW along y -3.4 and HALL along y +3.4, 0.2 mm; T_INTAKE from J2 pin 1 to J1 pin 4 | |
| Ground | Poured on both faces, 0.3 mm from the edge, every ground pad joined solid; 10 stitching vias | |
| Keep-outs | No copper within 1.1 mm of the edge at the panel's break-off tabs (long edges x 5 to 9, outer end y -2 to +2) | Mouse-bite holes reach 0.5 mm into the board |
| Test pads | TP1 3V3 (2.0, -4.6), TP2 GND (6.4, -4.0), TP3 HALL (2.0, 4.6), TP4 DECK (10.8, 2.6), TP5 INTAKE (11.0, -2.6): round, 1.0 mm, top face | Labelled on the silkscreen |
| Silkscreen | Top: 3V3, G, HALL, DECK, INT, DRUM, INTAKE and the sockets' pin-1 lines. Underside: "M-E03 HALL R2" and "2026-11-28" | 1.0 mm text |

**Heights** (`reports/height_check.txt`, from the 3D models): U1 0.40, C1 0.50 (0.55 at the top of its tolerance), RT1
0.50 (0.55), J1 and J2 3.40. Inboard of x 9.5 nothing is over 0.5 nominal (0.55 at most: z 11.35); the underside is
flat. **Copper widths:** 0.2 mm signal, 0.3 mm ground (section 4.4).

## 10. Check results

| Check | Result |
|---|---|
| ERC | 0 errors, 0 warnings |
| Net-by-net check (`check_netlist.py`, an independent table from the data sheet and DEF 5.5) | 21 pins and 5 parts, 0 differences (`reports/netlist_check.txt`) |
| Footprints (`reports/footprint_review.md`) | U1 against TI's DMR0004A land and KiCad's X2SON-4: every pad in its corner, inner edges equal; RoFI's Ultra Librarian footprint disagrees (not used). J1, J2 against KiCad's, LCSC's (easyeda2kicad), SnapEDA's and Janelia's: equal pad for pad |
| DRC with schematic parity, JLC 2-layer rules, rules guard and canary | 0 findings, 0 unconnected, 0 differences |
| Release (`../tools/jlc/jlc_fab.py`) | **39 PASS, 3 WARN, 0 FAIL** (`reports/fab_report.md`). WARNs: LCSC numbers not verified on the website; J1/J2 origin is not their pad centre (KiCad's origin is used; see below); the orientation list for the preview |
| Panel (`../lib_sensor/make_panel.py`, `panel_fab.py`) | **20 PASS, 1 WARN, 0 FAIL** (`panel/reports/panel_report.md`): panel DRC with the JLC rules 0; 36 mouse-bite holes each 0.25 mm inside a board edge; Gerbers and drill read back; the panel's placement file equals the single board's three times |
| STEP | `fab/P1_M-E03_hall-board.step`, 6 solids, every part at its height; copy in `../for_cad/` |
| Whole flow from nothing | `run_all.sh` (about two minutes) |

**Socket centroids.** KiCad's PicoBlade footprint has its origin between the nail pads; LCSC's own footprint (as
easyeda2kicad converts it) has it 0.95 mm toward the contacts. If JLCPCB's preview shows J1 or J2 shifted about 0.95 mm
toward its mouth, that is this difference: ask JLCPCB to move it onto the pads, or set `JLC_Offset` to "0 -0.95" in
`make_schematic.py` and re-run (UNCONFIRMED until the preview is seen).

### TOOLING.md release checklist (section 9), answered

| Item | Answer |
|---|---|
| A1 ERC | Script: 0 / 0 |
| A2 Net-by-net review | `check_netlist.py` against an independent table; each net's driver and default state: +3V3_SW from the head board (off = switch unpowered = HALL high via the fan board's 10 k: "no cartridge"); HALL push-pull from U1; T_DECK and T_INTAKE pulled up on the fan board; with the controller erased or in reset the head board holds +3V3_SW off |
| A3 Each IC against its application circuit | U1: 0.1 uF at VCC, pad float or GND (ground), NC open [DS 6, 9.3]. No set-point resistors on this board |
| A4 ESP32-C3 | Not on this board |
| A5 Power tree | One rail, +3V3_SW, 2 uA average; 1.65-5.5 V allowed; no regulator here |
| A6 Protection chain | DEF 5.10 rows traced in section 7; the board adds no protection of its own (the definition lists none) |
| A7 Firmware pin map | Cable pins as DEF 5.5; firmware reads HALL on the fan board's ADS1115 no. 2 AIN1, T_INTAKE and T_DECK on no. 1 AIN1 / AIN2 [FB] |
| B1 DRC, rules guard, canary | Script: pass |
| B2 Current paths | 2 mA at most: 0.2 / 0.3 mm tracks (section 4.4) |
| B3 Switching converters | None on this board |
| B4 Thermal | Section 6: no heat made; ratings against 100 C air; the sockets are the tightest (5 K) |
| B5 Radio | None |
| B6 Mechanical fit | Outline, sockets, mouths, heights and the element height as DEF 3.3 / 5.4 (section 11 for the element); STEP and outline note in `../for_cad/` for the CAD job |
| B7 Connector pin check | Section 5: against the fan board's J5 (its generator), DEF 5.5, and what a reversed cable does |
| B8 Silkscreen | Pin-1 lines (KiCad's), every socket and test pad labelled, name, revision and date on the underside, 1.0 mm text |
| B9 Test points | TP1 to TP5: the rail, ground and every signal |
| C1 Release checks, pictures looked at | Script pass; Gerber pictures and `reports/hall_board_labelled.png` looked at by eye |
| C2 LCSC numbers on the day | **Founder** (README); none verified here |
| C3 Placement preview | **Founder** (README, `reports/footprint_review.md` last table) |
| C4 Through-hole parts | None |
| C5 Order options | README: 2 layers, 0.8 mm, 1 oz, ENIG, tented vias, panel by customer, economic assembly top side, 5 panels / 2 assembled, order number on the frame |
| C6 File hashes | `reports/fab_report.md` and `panel/reports/panel_report.md` list SHA-256 of every file |
| D After arrival | README "First power-on checks" |

## 11. Changes against the design definition

| No. | Definition says | Built | Why |
|---|---|---|---|
| H-1 | Hall element 0.2 above the board, z 11.0 (UNCONFIRMED) [DEF 3.3] | **0.25 +-0.05 above the package's underside** [DS fig 8-6], **z 11.08 nominal, 11.15 at most** with the solder joint | The data sheet. Field margin 1.45 x (was 1.47 x) at the worst case: the brief's 1.4 x still met; brief's z 11.5 met. The CAD's Hall element moves to z 11.08 |
| H-2 | Release point "about 1.0 mT", UNCONFIRMED [DEF 5.4] | 1.2 mT minimum at 25 C [DS 7.6]; unlocked field 0.6 mT (est.): 2.0 x | The data sheet |
| H-3 | (not stated) the thermal pad | Tied to ground | TI allows float or ground; ground gives the pour a solid joint |
| H-4 | "Five M-E03 are assembled" [DEF 5.4] | Delivered as a panel of 3; 2 panels (6 boards) assembled | JLCPCB's edge-rail rule (section 8) |
| H-5 | "Chip 0.4 and capacitor 0.5 tall: nothing stands above z 11.3" [DEF 3.3] | C1 and RT1 are 0.5 +-0.05: z 11.30 nominal, **11.35 at most** | 0402 thickness tolerance; the wheel's swept volume starts at z 13.4 [CAD INTERFACES B6]: 2.05 mm clear. The STEP carries the 0.55 maximum for RT1 |

## 12. Not confirmed, and issues for the lead

1. The Molex 15134 cables' pin order (pin 1 to pin 1 assumed, section 5): gate G4.
2. The PicoBlade 53261's rating: Molex says 105 C [R8], some distributors 85 C. At 100 C air it keeps 5 K; on gas it is
   over its rating until the lid is lifted. **For the lead:** accepted as the best socket with ready-made cables, or
   a waiver.
3. LCSC stock of the TMAG5231C1D (150 seen): order early; the C1G (C5220595) is a drop-in second choice.
4. JLCPCB's edge-rail and minimum-size rules are from a search summary (the capabilities page is blocked here): if
   JLCPCB accepts the single board without rails, the single-board files (`fab/`) can be ordered instead of the panel.
5. The firmware job: treat a Hall level between 0.45 and 2.0 V as a fault (section 3.1).
