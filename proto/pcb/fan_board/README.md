# Fan board M-E02: what it is and how to order it

Revision 1 of the new design, 28 November 2026. Design note: `DESIGN.md`. Release report: `reports/fab_report.md`.

## What it does

A round board, 50 mm across and 1.0 mm thick, screwed to the top of the motor's aluminium hat at the foot of the neck.
It takes the battery's 3 to 4.2 V from the head board (two wires), raises it to 9 V, passes it through an electronic
fuse, a current meter and the fire thermostat, and drives the fan motor with TI's MCF8316A chip. It reads every
temperature probe and the cartridge switch and talks to the head board over one six-wire cable. If the cartridge is out
or the drum cable is unplugged, its hardware switches the motor off by itself (no software involved).

![Fan board, top and underside](reports/fan_board_labelled.png)

## What plugs in where (all on the TOP face)

| Where | What | How |
|---|---|---|
| **J1 MOTOR** (printed "J1"; back-right, orange push-in terminal, 3 poles) | The motor's three leads, any order | Cut to length, strip 8 mm (cut off tinned ends first), press the orange button with a 2 mm screwdriver, push the wire in to the stop, let go, tug. Swapping two leads reverses the wheel |
| **J2 SUPPLY** (back-middle, 2 poles) | The red and black 22 AWG wires from the head board's J3, 140 mm | Red into pole "+" (the pole nearer the board's middle-left, x -2.1), black into "-". They come down the head's back slot straight into J2 |
| **J3 THERMOSTAT** (printed "J3"; front-left, 2 poles) | The fire thermostat's two leads | Either way round. The leads come up through the board's slot (its outer end) and lie across the board to J3 |
| **J4 HEAD** (front-middle, 6-way PicoBlade) | The 6-way ready-made cable to the head board's J5 | Plug pushed in from the board's front edge; its wires go straight up into the head's front slot |
| **J5 DRUM** (front-right, 5-way) | The 5-way cable from the Hall board (cartridge switch, intake and deck probes) | Plug it in with the board held above the neck, then lower the board: the wires slide into the notch under the plug |
| **J6 EXH** (printed "J6"; left edge, 2-way) | The exhaust probe's 2-way cable (**150 mm**) | As J5: its wires drop through the small notch at the left edge |

On the underside (only with the board out of the lid): six 2 x 3 mm pads **P1 to P6** for a bought model-shop speed
controller (fall-back only, soldered) and five test pads (9VF, GND, SDA, SCL, SPD); the other thirteen are on top. Pad **TP18 "TEST"** with any "GND" pad takes a
temperature probe soldered on for tests (the separate test socket of the design definition did not fit).

**Cables:** every PicoBlade cable must be wired **pin 1 to pin 1** (straight through). J4, J5 and J6 were checked pin for
pin against the head board's J5, the Hall board's J1 and the probe board's J1: same signal on the same pin number.

## How to order it at JLCPCB (with assembly)

All files are in `fab/` (made by `python3 ../tools/jlc/jlc_fab.py --layers 4 --allow-bottom P1_M-E02_fan-board.kicad_pro`: 43 checks passed, 0 failed, 3 for you to check below; the
report with every check and each file's SHA-256 is `reports/fab_report.md`).

1. jlcpcb.com, "Order now", upload `fab/P1_M-E02_fan-board_gerbers.zip`. JLC should read **4 layers, about
   50 x 50 mm** (the round board's box).
2. Board options:
   - base material FR-4, **4 layers**, **thickness 1.0 mm** (not the default 1.6: the board's height budget in the
     neck needs it), **TG170** (or the highest TG offered: the hat under the board reaches about 97 C in normal use and
     up to 115 C on gas);
   - JLC's default 4-layer stack-up for 1.0 mm; outer copper 1 oz, inner 0.5 oz (defaults);
   - surface finish **ENIG** (flat pads for the two 0.5 mm-pitch chips);
   - via covering **"Tented"** (the default). If "Epoxy filled and capped" is offered for little money, take it (the
     16 vias in the motor chip's centre pad then cannot drain solder); the board is designed to work without it;
   - colour green (any colour is fine), silkscreen white;
   - "Remove order number": choose the paid option that leaves it off, or "specify a location" if offered: the board
     has no free place for it on the top face (the underside label area "ESC PADS" is the least bad);
   - quantity 5.
3. Turn on **PCB Assembly**: **Standard** (Economic cannot do both sides), **"Assemble both sides" / "Top and
   Bottom"**, quantity **2** (or 5 if the price difference is small), tooling holes "Added by JLC", "Confirm parts
   placement": yes.
4. Upload `fab/P1_M-E02_fan-board_bom_jlc.csv` (BOM) and `fab/P1_M-E02_fan-board_cpl_jlc.csv` (placement).
5. On the parts page, check each line: the part behind the LCSC number, its package and its stock. **Look first at the
   lines listed in `DESIGN.md` section 13a** (numbers of LOW confidence: search jlcpcb.com/parts by the maker's part
   number in the BOM's MPN column and use the number shown there). If a part is out of stock, do not accept a silent
   substitute: `fab/P1_M-E02_fan-board_bom_full.csv` names a second choice; the step-up U2 has a second choice that
   **also needs R2 changed to 196 k** (DESIGN.md change C4). Changes go into `make_schematic.py`, then the release is
   re-run and the files uploaded again.
6. Nothing is through-hole: every part is surface-mount, so there are no hand-soldering fees.
7. Pay. Keep the uploaded files with `reports/fab_report.md`.

## What to check in JLC's preview before paying

- **Outline**: a 50 mm circle with one rectangular slot (9 x 5.2 mm) right of centre (the motor's and the
  thermostat's leads come up through it), three edge notches (left edge at the middle; front-right; a small one at
  the front-left, about 235 degrees) and three 3.4 mm holes.
- **Layers**: four copper layers; the second (In1) is almost solid copper (ground).
- **Top side**, zoom on each:
  - **U1** (motor chip, 5 x 7 mm, 40 pins, centre of the board): the board prints no outline or dot for it (no room);
    its pin 1 must be at the chip's **front-right corner** (pad 1 at x 1.5, y -5.15 mm from the board's centre), next
    to the small capacitor C19; the long sides run front to back; 16 vias
    in the centre pad;
  - **U2** (step-up, 3 x 4.5 mm, back-left) and **U3** (e-fuse, 8 pins with a pad, front-left): pin 1 at the
    silkscreen dot;
  - **J1, J2, J3** (orange WAGO push-in terminals): the wire openings face as the picture above shows: J1's toward
    the slot (front), J2's toward the back edge, J3's toward the back (up the picture, toward the slot's level). The orange release
    buttons are on the top;
  - **J4, J5, J6** (PicoBlade sockets): their openings face the board edge (J4 and J5 toward the front, J6 to the
    left); pin 1 at the silkscreen "1";
  - L1 (the big inductor, back-left) and all capacitors have no polarity.
- **U5** (ADS1115, top, back-right behind J1): no printed outline either; pin 1 at its back-left corner (x 5.8, y 21.5).
- **Underside** (JLC shows it from below): U4 (INA219) and U6 (ADS1115), Q1 to Q3: pin 1 at the silkscreen dot.
  Compare with `fab/plots/` bottom view. The bare copper ring (no solder mask, r 4 to 14.5 mm) is intended: the
  thermal pad presses on it.
- Parts JLC marks "not placed": only test pads, fall-back pads, holes, JP1 and the two net ties.
- **J4, J5, J6**: the release script warns that their footprint origin is 0.6 mm from their pad centre (normal for
  this PicoBlade footprint). In the preview each socket's body must sit squarely on its pads; if JLC's model sits
  0.6 mm off, ask JLC to correct it (or set JLC_Offset and re-run the release).

## What it costs (estimate, not a quote)

Every figure is an estimate from remembered JLCPCB prices and the first revision's notes (R1), not a quote; shipping
and taxes are extra. The price JLC shows after the BOM upload is the one that counts.

| Item | 2 assembled (of 5 bare) | 5 assembled |
|---|---|---|
| 5 bare boards: 4 layers, 1.0 mm, TG170, ENIG, 50 x 50 mm | about $30-50 | about $30-50 |
| Standard assembly set-up, both sides, and two stencils | about $65 | about $65 |
| Loading fee for 16 "extended" part types (about $3 each) | about $48 | about $48 |
| Parts (81 per board; the motor chip, step-up, two ADS1115 and the terminals are most of it) | about $40-50 | about $100-125 |
| **Total** | **about $185-215 (about $100 per board)** | **about $245-290 (about $50-58 per board)** |

The five "unassembled" bare boards of the first column are spares for the fall-back or for repairs. The bought
cables, the thermostat and the screws are not in this price (DESIGN.md section 13).

## First power-on checks (bench, before it goes into the lid)

You need: a bench supply with current limit, the head board on USB, the 6-way cable, a multimeter, a clip wire.
Ground for the meter: **TP5 "GND"** (top, back-right). Most test-pad names are printed beside the pads; AVDD, SDA, DRVOFF,
SOX and HALL are not (no room): find them in the picture above.

| Step | Do | Measure at | Expect |
|---|---|---|---|
| 1 | Nothing connected. Meter (resistance) across J2's two poles | J2 + to - | rises to more than 1 kOhm (the capacitors charge); under 10 Ohm = short, stop |
| 2 | Bench supply **3.7 V, limit 0.3 A**, into J2 (red +). Nothing else plugged in | TP1 VBAT | 3.7 V |
| 3 | | TP2 9V | **8.7 to 9.3 V** (9.0 V nominal). Supply current under 50 mA (est.) |
| 4 | | TP4 VM | 0 V: no Hall board, so the hardware treats it as "no cartridge" and holds the e-fuse off |
| 5 | Head board (on USB) to J4 with the 6-way cable | TP7 3V3 | 3.3 V |
| 6 | Clip wire from **TP16 HALL** to TP5 GND (pretends the cartridge is in). Thermostat (or a wire link) in J3 | TP4 VM | about 9 V (0.0 to 0.1 V below TP2). Without the thermostat: 0 V |
| 7 | | TP8 AVDD | 3.3 V (the motor chip is awake, in standby) |
| 8 | | TP17 BUCK | 5.0 V (4.6 to 5.4 V) |
| 9 | | C19's top pad (just below U1's right-hand corner) | DVDD about 1.5 V |
| 10 | | TP11 FG | 3.3 V (no fault; 0 V steady = the chip reports a fault) |
| 11 | | TP13 DRVOFF (top, left of U1) | about 0.3 V with the clip wire; 3.3 V with the clip removed (motor held off) |
| 12 | Remove the clip wire | TP4 VM | 0 V again within a second (the e-fuse is switched off by the Hall line) |
| 13 | Clip back. Head console: `i2c scan` | - | 0x40 (INA219), 0x48 and 0x49 (ADS1115) answer, and 0x01 (motor chip) |
| 14 | Head console: `temps` | - | the board's own probe RT1 reads room temperature; the unplugged probes read "open" |
| 15 | Raise the current limit to 3 A. Motor in J1; the firmware's motor bring-up at the lowest speed (DESIGN.md section 10) | TP11 FG | pulses; the wheel turns. If it turns backwards, swap two motor leads |

If step 3 fails: check U2's orientation and L1, then R3/R4 (the 9 V divider). If step 6 fails with step 3 good:
U3's orientation, R7, and the HALL level at TP16 (must be under 0.4 V). If step 7 fails with VM good: U1's
orientation, C19 to C23. If the supply current jumps with 0 V at TP2: a short on the 9 V side (C9 to C12).

## What is not confirmed

See `DESIGN.md`: section 4 (the motor chip's pins: read here from a copy of TI's datasheet revision C found in a public
repository, and checked against an independent library footprint and R10's pin table; check them once more against
the current PDF on ti.com with table 4.3 before ordering), section 7 (connectors rated 105 C, used up to 115 C on
gas), section 13a (LCSC numbers and stock), and section 1 (every change from the design definition).
