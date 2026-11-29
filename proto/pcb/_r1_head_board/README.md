# Head board M-E01 (PanHalo P1): what it is, how to order it, how to switch it on

Revision B2, 27 November 2026. For the founder. The engineering detail is in `DESIGN.md`; the release checks
are in `reports/fab_report.md` and in `DESIGN.md` section 10.

**Every part number, price and stock figure on this page is UNCONFIRMED** until you see it on jlcpcb.com on
the day you order (step 4 below).

---

## 1. What this board does

It is the round board (82 mm across) under the top cap of the grip head. It is the "brain and battery end" of
the lid:
- the **battery plugs into it** through a small green screw plug (a battery wired the wrong way round does no
  harm: nothing switches on);
- it **charges the battery from any USB-C charger**, and a computer can **load new firmware** through the same
  socket;
- it makes a **steady 3.3 V supply** for the controller and the lights, from a full battery to an empty one;
- it carries the **controller** (an ESP32-C3 module), the **push button** under the button cap, and two small
  service buttons, **BOOT** and **RESET**, which you reach with the top cap off;
- it lights the **light ring**: 18 small LEDs (white, amber and red) under the frosted ring;
- it **switches the battery to the fan**: the power board in the neck only gets battery power while the fan is
  meant to run;
- it **stops the fan by itself** (no software involved) whenever a USB cable is plugged in, the cartridge is
  out, the sensor supply is off, or the controller is not running.

The new fan (the printed wheel on the Scorpion motor, driven by a chip on the power board) needs nothing new
on this board: it uses the same wires as the bought blower did.

## 2. What plugs in where

![Head board: top and bottom, with every connector, button and test pad](docs/head_board_connections.png)

The picture shows the top (left, seen from above) and the bottom (right, **seen from below**, as you hold the
board when you plug things in).

| On the board | What plugs in | Which way round |
|---|---|---|
| **J1** battery, bottom side, right of centre (green right-angle header) | The battery pack's two wires, screwed into the green screw plug (bought part BP-38), then the plug pushed in toward the board's centre | **Pin 1 = + = red wire.** The silkscreen says "1 = + RED". Meter the pack first: red is +, 3.0 to 4.2 V. Wrong way round does no harm (nothing switches on), but nothing works either |
| **J2** 12-way cable to the power board, bottom side, back half (white JST XH header) | The 12-way cable (BP-35) | The plug only goes in one way. **Check with a meter that pin 1 at one end goes to pin 1 at the other end** before plugging. Pin 1 (VBAT_SW) is marked on both sides of the board |
| **J3** cell temperature probe, bottom side, left (2-way JST XH) | The 100K probe taped to the battery (BP-04) | Either way round |
| **J4** USB-C, back edge | A USB-C charger, or a computer with a USB 2.0 **data** cable for firmware | Either way round |
| **JP1** "BENCH ONLY", bottom side, back left | Nothing. For bench work only, a standard 2.54 mm jumper lets the fan run with USB plugged in (the debug firmware). **Never fit it for cooking**; store the jumper off the board | - |
| SW1 user button (top, centre) | Pressed by the button cap | - |
| SW2 BOOT and SW3 RESET (top, back) | Pressed with a pen tip, top cap off | - |

**Assembly note (changed from the architecture's steps 36 and 38):** nothing under the board can be reached
once it is in the head. So plug the battery plug, the cell probe and the 12-way cable into the board's
underside **before** you lower it onto its four posts. To unplug the battery for storage, take the top cap and
the four board screws off and lift the board. The board is live while you handle it with the battery plugged
in: hold it by its edge (the fan supply stays off).

## 3. The board in numbers

(Filled in from the release; see `DESIGN.md` sections 9 and 10.)

## 4. How to order it on JLCPCB, step by step

The files to upload are in `fab/` (made by the release script; do not edit them by hand):
- `P1_M-E01_head-board_gerbers.zip`: the board itself (Gerbers and drill files);
- `P1_M-E01_head-board_bom_jlc.csv`: the parts list;
- `P1_M-E01_head-board_cpl_jlc.csv`: where each part goes.

**A. Check the parts first (about 30 minutes, on the day you order).** Open `fab/P1_M-E01_head-board_bom_full.csv`.
For every line, search the LCSC number on jlcpcb.com/parts and check: it is the part named in the MPN column;
its package matches the footprint column; there are more in stock than you need (2 boards plus spares); basic
or extended. If a part is missing or out of stock, use the second choice named in `DESIGN.md` section 3 and tell
whoever keeps these files, so the schematic field is changed and the files are made again. Three things to read
in datasheets while you are there (section 7 below lists them).

**B. The board order** (jlcpcb.com, "Order now", upload the Gerber zip). Options to pick (option names as
remembered; check the page):

| Option | Choose | Why |
|---|---|---|
| Base material | FR-4 | - |
| Layers | **4** | the file has 4 copper layers |
| Dimensions | filled in from the files (about 82 × 81.6 mm) | - |
| PCB quantity | 5 (the minimum) | 2 get parts, 3 stay bare |
| Product type | Industrial / consumer electronics | - |
| Different design | 1 | - |
| Delivery format | Single PCB | the board is round; no panel |
| PCB thickness | **1.6 mm** | the head's posts and the CAD assume 1.6 mm |
| PCB colour | Green (cheapest and quickest); black is fine if you prefer it under the ring | - |
| Silkscreen | White | - |
| Surface finish | **ENIG** | flat pads for the fine-pitch chips (0.5 mm pins) |
| Outer copper weight | 1 oz | the battery-path copper is sized for 1 oz |
| Inner copper weight | 0.5 oz (the default) | the inner layers are the ground and 3.3 V planes |
| Via covering | Tented (the default) | - |
| Layer stack-up | the default one | no controlled impedance is needed |
| Min via hole size / diameter | 0.3 mm / 0.6 mm (the default) | the board uses 0.3 mm vias only |
| Board outline tolerance | ±0.2 mm (regular) | - |
| Confirm production file | Yes | JLC's engineers check the files and email you |
| Mark on PCB (order number) | **Remove mark** (small fee) | the silkscreen is full; a number printed in the wrong place could cover a label |
| Castellated holes, edge plating, gold fingers | No | - |

**C. The assembly order** (switch on "PCB Assembly" on the same page):

| Option | Choose | Why |
|---|---|---|
| PCBA type | **Standard** | parts on both sides need Standard; Economic places one side only |
| Assembly side | **Both sides** | |
| PCBA quantity | 2 | |
| Tooling holes | Added by JLCPCB. **If their engineer asks, accept edge rails (or tooling holes) outside the round outline only**: nothing may be drilled inside the board, the LEDs run round its edge | |
| Confirm parts placement | **Yes** | you check every part's position and rotation before they build |
| Through-hole parts | Let JLC fit them (J1, J2, J3, JP1 and the USB-C's legs) | "no soldering" for you; they are soldered by hand at JLC (a small fee per joint) |

Then upload the BOM and CPL files, and let the site match the parts. Any part it cannot match: stop and do step A
for it.

**D. JLC's own preview: what to check before paying** (this is the step that catches most mistakes). For every
part, it must sit on its pads, and these must face the right way:

| Part | Side | What to check in the preview |
|---|---|---|
| U1 ESP32-C3 module | bottom | the antenna end (the end with no pins) at the **front edge** of the board, away from the USB-C; pin 1 at the corner shown in the plot |
| U2 charger (BQ24075, 3 × 3 mm) | top | pin-1 dot at the corner shown in the plot `fab/plots` (near the right-hand edge of the chip's top row) |
| U3 3.3 V converter (TPS63001, 3 × 3 mm) | bottom | pin-1 dot as in the plot |
| U4 LED driver (AW9523B, 4 × 4 mm) | top | pin-1 dot at the top-left corner |
| U5 USB protection (6 pins) | bottom | pin-1 mark as in the plot |
| D1-D18 light-ring LEDs | top | the cathode mark (green or a notch) on the side of each LED's own small resistor |
| D20 surge diode (SMA) | bottom | the band (cathode) on the side toward J2, as in the plot |
| Q1, Q2 power transistors (3.3 × 3.3 mm) | Q1 bottom, Q2 top | the single gate pin and the big drain pad as in the plot |
| Q3-Q8, Q10-Q13 small transistors (SOT-23) | both | the single pin on the side shown in the plot |
| SW1-SW3 push buttons | top | **a 90° turn would make the button always closed**: the two pads of each pair must be along the same line as in the plot |
| J1 battery header | bottom | its opening (where the plug goes) toward the **board centre** |
| J2, J3 JST headers | bottom | pin 1 where the silkscreen says |
| J4 USB-C | bottom | its mouth flush with the back edge (it overhangs the flat by 0.5 mm, on purpose) |
| L1 inductor, capacitors, resistors, F1 fuse, TH1 | both | no polarity: only that they sit on their pads |

If a part is turned, do not fix it in the CSV: write the correction into the schematic's `JLC_Rotation` field for
that part and make the files again with the release script.

**E. Cost** (estimates, before shipping and import duty; JLC's page gives the real figure): see section 3.

**F. Firmware:** JLC does not load it. You load it over USB-C (the firmware job's instructions).

## 5. Things on this board nobody could confirm from here (read them before ordering)

1. **Q1's pin-out** (CSD25402Q3A): this board assumes the source on pins 1-3, the gate on pin 4 and the drain on
   the pad, against KiCad's own symbol. Check the pin drawing on page 1 of TI's datasheet. (If it were wrong,
   power-on check 6 shows it at once, before any harm.)
2. **The push buttons' temperature rating** (XKB TS-1187A-B-A-B): on gas the head may reach about 70 C inside.
   If their datasheet says +70 C, choose a +85 C button of the same 5.1 × 5.1 mm footprint instead.
3. **The ESP32-C3 module**: the -N4 version is rated 85 C. If JLC stocks the **-H4** version (rated 105 C, same
   pads), prefer it.
4. Every LCSC number (step A).

## 6. First power-on checks (on the bench, board out of the head)

You need: a bench power supply with a current limit (BP-39), a multimeter (BP-24), two short wires screwed into
a spare battery plug (red into "+"). Probe the **test pads on the top side** (the eleven round pads round the push
button, and TP3 beside the charger, each labelled on the silkscreen) and the **header pins** that show on the top side (J2's twelve pins are
labelled). Ground for the meter: any pad labelled GND (TP1, TP2, TP20) or J2 pin 3 or 4.

| # | Do | Expected | If not |
|---|---|---|---|
| 1 | Nothing connected. Meter on resistance from J1 pin 1 (BAT+) to GND | more than 100 kΩ after it settles (about 170 kΩ, est.) | a few ohms: a short; stop and look for solder bridges |
| 2 | Resistance from 3V3 (TP5) to GND; from VSYS (TP4) to GND; from VBUS (TP6) to GND | each more than 1 kΩ (VBUS about 30 kΩ) | a short on that rail |
| 3 | Bench supply **3.7 V, current limit 0.3 A**, into the battery plug (red to +). Plug it in | supply current 20-80 mA | more than 150 mA: unplug, look for heat |
| 4 | Voltages to GND: BAT (TP3) | 3.70 V | 0 V: fuse F1 open or Q2 not on |
| 5 | VSYS (TP4); 3V3 (TP5); RESET switch SW3, either pad on the left (EN) | about 3.65 V; **3.30 ± 0.10 V**; 3.3 V | 3V3 wrong: converter U3 |
| 6 | J2 pin 1 (VBAT_SW, the fan supply); J2 pin 12 (3V3_SW); J2 pin 5 (FAN_EN) | **0 V**; 0 V; 0 V | VBAT_SW not 0: Q1 is wrong (see section 5, item 1). Unplug at once |
| 7 | PGOOD (TP12), CHG (TP13); CE (TP11); J2 pins 8 (NTC_EX) and 9 (CART) | 3.3 V, 3.3 V; 0 V; 3.3 V and 3.3 V (nothing plugged into the cable) | - |
| 8 | Reverse the supply (current limit 0.1 A) | under 1 mA, nothing warm | current flows: Q2 is wrong |
| 9 | Later, with the fan running at Medium on the bench (architecture section 6.2, step 17): read the supply current I and measure J1 pin 1 to J2 pin 1 (V1) and J2 pin 3 to J1 pin 2 (V2), all on the pins that show on the top side | (V1 + V2) / I = the board's series path: **30-40 mΩ (est.)**, for example 60-80 mV in all at 2 A | more: a poor joint at J1, F1, Q1 or Q2 |
| 10 | USB-C charger in (bench supply still on at 3.7 V) | VBUS (TP6) 5.0 V; PGOOD (TP12) 0 V; TS (TP14) about 0.75 V at 20-25 C | TS 0 V or 3.3 V: board thermistor TH1 |
| 11 | USB-C data cable to a computer; load the firmware (firmware job) | the board appears as a USB serial port | hold BOOT, press and release RESET, release BOOT, try again |
| 12 | Plug the 12-way cable and the power board; follow the architecture's section 6.2 from step 12 | - | - |

(Expected values are estimates from `head_calcs.out`; small differences are normal.)

## 7. Files in this folder

| File | What it is |
|---|---|
| `README.md` | this page |
| `DESIGN.md` | the design note: every part and why, the calculations, connectors, faults, layout and release results |
| `STATUS.md` | the job's progress log |
| `fab/` | **the files for JLCPCB**, the 3D model `P1_M-E01_head-board.step` for the CAD, and `plots/` (board pictures) |
| `reports/` | ERC, DRC and release reports (`fab_report.md`), the router's log |
| `docs/head_board_connections.png` | the picture in section 2 |
| `P1_M-E01_head-board.kicad_*` | the KiCad 9 project (opens in KiCad 9.0 or later) |
| `make_schematic.py`, `make_board.py`, `placement.py`, `routing.py`, `maze.py`, `silk.py`, `make_e1_lib.py` | the scripts that make the schematic, the library parts and the board |
| `head_calcs.py`, `head_calcs.out` | the calculations behind the design note |
| `check_netlist.py`, `check_layout.py`, `board_dump.py`, `plot_board.py`, `founder_figure.py` | checks and pictures |
