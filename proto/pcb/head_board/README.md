# Head board M-E01 (revision 2): what it is and how to order it

**What it does.** This round board sits in the grip head, under the light ring and the button cap, over the
battery pack. It charges the pack from USB-C, makes 3.3 V, runs the controller (ESP32-C3), lights the 18 LEDs of the
ring, reads the button, the accelerometer and two temperature sensors, beeps, and switches the battery through to
the fan board when the controller asks (never while USB is plugged in). Design note: `DESIGN.md`.

Board: round, 74.6 mm across, 1.0 mm thick, 4 copper layers, 139 parts (127 on top, 12 underneath). Checked and
released 28 November 2026: 0 design-rule findings, release checks 44 PASS / 3 WARN (the three items below for you) /
0 FAIL (`reports/fab_report.md`).

## 1. What plugs in where

![connectors](fab/plots/connectors_labelled.png)

Picture: `fab/plots/connectors_labelled.png`. Left: the top face seen from above. Right: the underside seen from
below, as you hold the board to plug things in (so left and right are swapped). Everything plugs in on the
**underside** (the face toward the pack):

| Socket | What goes in | How | Mark on the board |
|---|---|---|---|
| J1 (front, beside the module) | The USE 3,000 mAh pack's JST PH plug | Push the plug in from the front (toward the head's front wall) | `J1 PACK PH`, `+` at pin 1 |
| J2 (back) | The Jauch pack's two bare wires, or the bench supply | Press the terminal's push-button (on its face away from the board) with a 2 mm screwdriver, push the stripped wire (8 mm) in from the middle gap, release. **Red/+ in the pole marked +** | `J2 PACK`, `+` / `-` |
| J3 (back, other side) | The two 140 mm wires to the fan board (red +, black -) | As J2 | `J3 FAN`, `+` / `-` |
| J4 (back edge) | USB-C cable (charging, flashing, logs) | From outside the head | `J4 USB` |
| J5 (front, between J1 and the module) | The 6-wire PicoBlade cable to the fan board | **Push the plug in from below** (straight up into the board); pin 1 is marked `1` | `J5 HEAD CABLE`, `1` |

**ONE PACK ONLY**: never connect J1 and J2 at the same time (two fuses blow if you do). Before the first connection
of any pack, measure its plug with a meter: the PH plug's pin 1 (next to the `+` mark) must be the positive wire. A
reversed pack does no harm (the board stays dead) but nothing works.

## 2. Ordering at JLCPCB, step by step

The files to upload are in `fab/` (made by the release script; never edit them by hand):
- `P1_M-E01_head-board_gerbers.zip`: the board itself (Gerbers and drill files);
- **`P1_M-E01_head-board_bom_jlc_r4.csv`: the parts list to upload (round r4: all 18 LEDs white, all 18 LED resistors
  33 ohm; 38 lines, 121 parts).** It was made by hand from the released list, line by line: `R4_PARTS_LIST_CHANGE.md`;
- `P1_M-E01_head-board_bom_jlc.csv`: the released parts list, **the alternative with amber and red** LEDs (12 white,
  3 amber, 3 red, 68 ohm for the coloured ones; 41 lines, 121 parts). Do not upload both;
- `P1_M-E01_head-board_cpl_jlc.csv`: where each part goes (the same for both lists).

**A. Check the parts first (about 30 minutes, on the day you order).** Open `fab/P1_M-E01_head-board_bom_full.csv`.
With the r4 list, skip its AMBER, RED and 68 ohm lines (not used) and check C2290 and C23140 for 18 places each.
For every line, search the LCSC number on jlcpcb.com/parts and check: it is the part named in the MPN column; its
package matches the footprint column; there are more in stock than you need (2 boards plus spares); basic or
extended. **None of the LCSC numbers has been opened on JLCPCB's site from here (all UNCONFIRMED).** Parts most
likely to need JLCPCB's "parts sourcing" (bought in from outside JLCPCB's stock, a few days more):

| Part | LCSC | Why it may need sourcing | If it is not available |
|---|---|---|---|
| J4 USB-C GCT USB4105-GF-A | C3020560 | small LCSC stock seen in research (R8) | stop: the footprint is for this part only |
| J5 Molex PicoBlade 53398-0671 (vertical) | C277393 | not in JLCPCB's assembly library as far as known | stop: the footprint is for this part only |
| J2, J3 WAGO 2060-452/998-404 | C2765055 | LCSC stock was 150, minimum order 5 (cached page, R8) | buy 5 |
| U1 ESP32-C3-MINI-1-H4X | C41349510 | - | the -H4 (C2934569) has the same pads and rating |
| BZ1 Huaneng MLT-5020 | C94598 | rated 70 C only (see DESIGN C-7) | CUI CMT-5023S-SMT fits the same pads |

If a part is missing or out of stock, use the second choice named in `DESIGN.md` section 3 and have the schematic
field changed and the files made again; never swap a part in JLCPCB's page without that.

**B. The board order** (jlcpcb.com, "Order now", upload the Gerber zip). Option names as remembered; check the page:

| Option | Choose | Why |
|---|---|---|
| Base material | FR-4 (TG155 if offered for 4 layers; it is the 4-layer default as remembered) | design definition 5.2 |
| Layers | **4** | the file has 4 copper layers |
| Dimensions | filled in from the files (**74.6 x 74.6 mm**) | - |
| PCB quantity | 5 (the minimum) | 2 get parts, 3 stay bare |
| Delivery format | Single PCB | the board is round; no panel |
| PCB thickness | **1.0 mm** | the head's stack is built on 1.0 mm (definition 3.6) |
| PCB colour | **White** (round r4; was black) | the board's top face is the white floor of the light chamber (brief 10.31 item 7). If JLCPCB's review cannot hold the thin white mask strips between fine-pitch pads, accept its default openings |
| Silkscreen | **Black** (comes with white mask) | - |
| Surface finish | **ENIG** | flat pads for the module and the 0.5 mm-pitch chips |
| Outer copper weight | **1 oz** | the battery copper is sized for 1 oz |
| Inner copper weight | 0.5 oz (default) | inner layers are ground and 3.3 V planes |
| Via covering | Tented (default) | no via sits in a pad except the two ground vias in the charger's centre pad (U2), which are meant to be there |
| Min via hole size / diameter | 0.3 mm / 0.6 mm (default; the board uses only these) | - |
| Layer stack-up | default | no controlled impedance needed |
| Board outline tolerance | +-0.2 mm (regular) | - |
| Confirm production file | **Yes** | JLCPCB's engineers check the files and email you |
| Mark on PCB (order number) | **Remove mark** (small fee) | a number printed in the wrong place could cover a label or sit under the ring |
| Castellated holes, edge plating, gold fingers | No | - |

**C. The assembly order** (switch on "PCB Assembly" on the same page):

| Option | Choose | Why |
|---|---|---|
| PCBA type | **Standard** | parts on both faces need Standard; Economic places one side only |
| Assembly side | **Both sides** | |
| PCBA quantity | **2** | |
| Tooling holes | Added by JLCPCB. **If their engineer asks, accept edge rails outside the round outline only**: nothing may be drilled inside the board | |
| Confirm parts placement | **Yes** | you check every part's position and rotation before they build (section 3) |
| Parts sourcing | Allow it for the parts in the table above if JLCPCB asks | |

Then upload the r4 BOM (`..._bom_jlc_r4.csv`) and the CPL file and let the site match the parts. Any part it cannot match: stop and do step A
for it. The USB-C socket's four shell pegs are its only through-hole joints; JLCPCB solders them with the socket.

**D. Cost** (estimates from JLCPCB's fee schedule as remembered, before shipping and import duty; JLCPCB's page gives
the real figure; all UNCONFIRMED):

| Item | Estimate |
|---|---|
| 5 bare boards, 4 layers, 1.0 mm, ENIG, white mask (extra charge for white UNCONFIRMED) | $25 to 45 |
| Standard assembly set-up, both faces, and two stencils | $55 to 70 |
| Extended-part loading fee, 22 extended part numbers at about $3 | about $66 |
| Parts for 2 boards (about $14 per board, est.; module, charger, converter and the WAGO terminals are most of it) plus minimum quantities | $30 to 45 |
| Parts sourcing for J4 and J5, if needed | $0 to 20 |
| **Head board, 2 assembled (and 3 bare)** | **about $180 to 265** |

**E. Firmware:** JLCPCB does not load it. You load it over USB-C (the firmware job's instructions).

## 3. What to check in JLCPCB's own preview (before you pay)

For every part: it sits on its pads, and the marked pin is where `reports/orientation.md` puts it (that table
gives each part's pin-1 pad position on the board, seen from above). JLCPCB's preview shows the underside
mirrored when you flip the board, so compare where pin 1 lies **relative to the part's own centre**. The ones
that matter most:

| Part | Face | What to check |
|---|---|---|
| U1 ESP32-C3 module | underside | the antenna end (the end with no pads, 5.4 mm long) toward the buzzer BZ1, away from J5; pad 1 toward the board's centre side |
| U2 charger (3 x 3 mm), U3 3.3 V converter (3 x 3), U4 LED driver (4 x 4), U6 accelerometer (2 x 2) | top | pin-1 dot at the corner `reports/orientation.md` names |
| U5 USB protection, U7 tone gate (SOT-23) | underside | pin-1 mark as listed |
| Q1, Q2 power transistors (3.3 x 3.3) | top | the single gate pin (pin 4) on the side listed; the big pad under the body |
| Q4-Q10, Q12, Q13 small transistors (SOT-323) | top | the single pin (drain, pin 3) on the side opposite pin 1 |
| D1-D18 ring LEDs | top | the cathode mark (pin 1) on the side listed; every LED in a group points the same way except D14 and D16, which are turned on purpose (DESIGN C-9) |
| D20 surge diode (SMA) | underside | the band toward the USB-C's VBUS side (pin 1, -x) |
| D21 small diode (SOD-323) | top | the band at pin 1 as listed |
| SW1 button | top | **a 90 degree turn shorts the button**: its four legs as in the plot |
| J1 PH socket | underside | its mouth (where the plug goes) toward the **front edge** (-y), pins toward the board centre |
| J2, J3 WAGO terminals | underside | the wire holes face each other across the middle gap (J2 toward +x, J3 toward -x); push-buttons on the face away from the board |
| J4 USB-C | underside | its mouth at the back edge, overhanging the board edge by about 0.7 mm |
| J5 PicoBlade (vertical) | underside | the opening faces down (away from the board); pin 1 toward the front edge |
| BZ1 buzzer | underside | the chamfered corner at the free (padless) corner |
| L1, F1, F2, RT1, RT2, TH1, resistors, capacitors | both | no polarity: only that they sit on their pads |

If a part is turned, do not fix it in the CSV: the correction goes into the schematic's `JLC_Rotation` field for
that part and the files are made again with the release script.

## 4. First power-on checks (on the bench, board out of the head)

You need: a bench power supply with a current limit, a multimeter, and two short wires. The test pads (gold
dots in the picture of section 1) are on the **top face** under the top ring, each labelled; the four recovery pads
TP16-TP19 (BOOT, GND, EN, GND) are on the underside. Ground for the meter: TP1 or TP2 (GND).

| # | Do | Expected | If not |
|---|---|---|---|
| 1 | Nothing connected. Resistance from VBAT (TP3) to GND | more than 50 kOhm after it settles (est.) | a few ohms: a short; look for solder bridges |
| 2 | Resistance from 3V3 (TP5), VSYS (TP4) and VBUS (TP6) to GND | each more than 1 kOhm | a short on that rail |
| 3 | Bench supply **3.7 V, current limit 0.4 A**, into J2 (red into `+`) | supply current 20-80 mA; up to about 0.25 A if the ring LEDs come on before the firmware is loaded (est.) | over 0.3 A with the ring dark: unplug, look for heat |
| 4 | VBAT (TP3) to GND | 3.70 V | 0 V: fuse F2 open; about 3.0 V: Q2 not turned on (its diode conducts) |
| 5 | VSYS (TP4); 3V3 (TP5); EN (TP14); IO9 (TP15) | about 3.65 V; **3.30 +-0.07 V**; 3.3 V; 3.3 V | 3V3 wrong: the converter U3 or L1 |
| 6 | VBSW (TP8, the fan supply); FANEN (TP9) | **0 V**; 0 V | VBSW not 0 V: Q1 is wrong (DESIGN B: its pin-out). Unplug at once |
| 7 | SDA (TP10), SCL (TP11); 3V3SW (TP7); FG (TP13) | 3.3 V, 3.3 V; 0 V or 3.3 V (set by the LED driver's state, then by the firmware); 0 V (no fan board) | SDA/SCL low: a bridge on the bus |
| 8 | Reverse the supply at J2 (current limit 0.1 A) | under 1 mA, nothing warm | current flows: Q2 is wrong |
| 9 | USB-C charger in (bench supply still on at 3.7 V) | VBUS (TP6) 5.0 V; VSYS (TP4) rises to about 4.9 V (the charger passes USB through; est.); FANEN (TP9) stays 0 V | VBUS low: D20 or J4 |
| 10 | USB-C data cable to a computer; load the firmware (firmware job) | the board shows as a USB serial port; the ring lights as the firmware says; the button and the buzzer respond | no port: bridge TP16 (BOOT) to TP17 (GND), touch TP18 (EN) to TP19 (GND) and let go, remove the bridge, try again |
| 11 | With the head cable and the fan board connected, follow the design definition's section 6.3 | - | - |
| 12 | Later, with the fan at Medium: measure from J2 `+` to J3 `+` (V1) and J3 `-` to J2 `-` (V2) at current I | (V1 + V2) / I = the board's battery path: **about 33-38 mOhm (est.)**, so 70-80 mV in all at 2 A | more: a poor joint at J2, F2, Q1 or Q2 |

(Expected values are estimates from `head_calcs.out`; small differences are normal. Never connect the PH pack at J1
and the bench supply at J2 together.)

## 5. Files in this folder

| File | What it is |
|---|---|
| `README.md` | this page |
| `DESIGN.md` | the design note: every part and why, the calculations, connectors, faults, layout and release results |
| `STATUS.md` | the job's progress log |
| `fab/` | **the files for JLCPCB**, the 3D model `P1_M-E01_head-board.step`, and `plots/` (board pictures, this page's picture) |
| `reports/` | ERC, DRC and release reports (`fab_report.md`), `orientation.md` (pin 1 of every part), `connector_pins.csv` (every connector pin and its net), `footprint_review.md`, the router's logs |
| `P1_M-E01_head-board.kicad_*` | the KiCad 9 project (opens in KiCad 9.0 or later) |
| `make_schematic.py`, `make_lib.py`, `placement.py`, `build_board.py`, `routing.py`, `maze.py`, `silk.py` | the scripts that make the schematic, the library parts and the board |
| `head_calcs.py`, `head_calcs.out` | the calculations behind the design note |
| `check_netlist.py`, `check_layout.py`, `check_definition.py`, `footprint_review.py`, `orientation.py`, `connector_pins.py`, `plot_labelled.py`, `for_cad.py` | checks, tables and pictures |
