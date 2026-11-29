# Hall board M-E03 (revision 2): what it is and how to order it

## What it does

A small board (26 x 12 mm) that lies in a pocket of the lower drum's deck on the cook's side. It has three jobs:

1. **Cartridge sensor.** A magnetic switch (U1) sits right above one of the three little magnets in the cartridge.
   Cartridge in and locked: the switch's output (the HALL wire) is low. Cartridge out, or turned to unlock: it is
   high, and the fan board holds the motor off in hardware. A missing board or a broken wire also reads "no cartridge".
2. **Deck temperature.** A temperature sensor (RT1, a thermistor: a resistor that changes with temperature) for the log.
3. **Intake-probe socket.** The intake-air probe (an M-E04 under the deck) plugs into J2; its reading travels on to the
   fan board in the drum cable.

Nothing on it needs setting up. The design note with every calculation is `DESIGN.md`.

## What plugs in where

![Hall board, labelled](reports/hall_board_labelled.png)

| Socket | Cable | Other end | Pins |
|---|---|---|---|
| **J1 DRUM** (5 contacts, mouth on the long edge away from the INTAKE label) | Molex PicoBlade ready-made 5-way, 100 mm | Fan board E2-J5 | 1 3.3 V, 2 ground, 3 HALL, 4 intake sensor, 5 deck sensor |
| **J2 INTAKE** (2 contacts, mouth on the edge marked INTAKE) | PicoBlade 2-way, 50 mm | Intake probe M-E04 | 1 sensor, 2 return |

Before ordering, beep the 5-way cable with a meter: contact 1 at one end must reach contact 1 at the other (gate G4).
If it reaches contact 5, do not order: the pin order has to be reversed first (`DESIGN.md` section 5).

## How to order it from JLCPCB (assembled)

The board is too small for JLCPCB's assembly line on its own, so you order a **panel of three boards in a frame**
(40 x 54 mm). Upload the files from `panel/fab/`:

| Step | What to do |
|---|---|
| 1 | jlcpcb.com, "Order now", upload `panel/fab/P1_M-E03_hall-board_panel_gerbers.zip` |
| 2 | Base material **FR-4**; layers **2**; dimensions are read from the file (40 x 54 mm) |
| 3 | PCB qty **5** (JLCPCB's minimum; each is a panel of 3) |
| 4 | Delivery format **"Panel by Customer"**; different designs in the panel: **1** |
| 5 | PCB thickness **0.8 mm**; colour: any (green is cheapest); surface finish **ENIG**; outer copper **1 oz** |
| 6 | Material: **TG155** (or TG170) if the form offers it for 2 layers; the standard TG135 board is the fall-back (UNCONFIRMED which the form offers) |
| 7 | Via covering: **Tented** (the vias must be covered: the board bridges an air opening) |
| 8 | Remove order number: **"Specify a location"** (the frame carries JLCJLCJLCJLC for it) |
| 9 | Everything else as offered (no gold fingers, no castellated holes, no edge plating) |
| 10 | Tick **PCB Assembly**: PCBA type **Economic**; assembly side **Top**; PCBA qty **2** (two panels = six boards); tooling holes: **added by customer** (they are in the frame); confirm parts placement: **yes** |
| 11 | Upload the BOM `panel/fab/P1_M-E03_hall-board_panel_bom_jlc.csv` and the placement file `panel/fab/P1_M-E03_hall-board_panel_cpl_jlc.csv` |
| 12 | In the parts list check that every line found its part (table below). If a PicoBlade socket shows "out of stock", order it through JLCPCB's **parts sourcing** (global sourcing) under the same Molex number, and wait for it |
| 13 | Check the placement preview (next section), then pay |

| Ref | Part | LCSC | Check on the day |
|---|---|---|---|
| U1 | TI TMAG5231C1DQDMRR Hall switch, X2SON-4 | C5220594 | Stock was only 150: if it is short, use **C5220595** (TMAG5231C1GQDMRR, same pins) |
| C1 | 100 nF 16 V X7R 0402 | C1525 | basic part |
| RT1 | Murata NCU15XH103F6SRC thermistor 10 k, 0402, 150 C | C333993 | |
| J1 | Molex PicoBlade 53261-0571 | C392176 | |
| J2 | Molex PicoBlade 53261-0271 | C177225 | |

Every number above came from a web search or memory; open each on jlcpcb.com/parts and check the part, its package and
its stock before paying. Cost (estimate, not quoted): about USD 20 to 30 for the five bare panels with ENIG, plus about
USD 25 to 40 for assembling two panels (set-up, four extended-part fees, parts).

**How many and why:** six assembled boards: one goes in the drum, one is the bench board for the first power-on, and
four are spares (a board sealed into its pocket breaks when it is cut out; gas tests may cook one). The nine bare
boards come with the minimum order and can be thrown away.

## What to check in JLCPCB's placement preview

- **U1 (the tiny Hall switch): its pin-1 dot must be on pad 1.** With the board drawn as in the picture above (inner
  end at the left), pad 1 is the lower right of the four small pads (toward J2, away from the left end). **A switch
  turned round reads "cartridge in" for ever**: if the dot is anywhere else, ask JLCPCB to turn it.
- **J1 and J2:** each socket's open mouth lies on the board's long edge, J1 on the top edge, J2 on the bottom edge (the
  INTAKE side), with their contacts toward the middle of the board.
- C1 and RT1 have no polarity.
- If the preview shows J1 or J2 shifted about 0.95 mm toward its mouth, that is a known difference between KiCad's and LCSC's footprint origin for this socket (`DESIGN.md` checks): ask JLCPCB to move it onto its pads.

## When the boards arrive: break them out

Hold the frame, bend each board at its small perforated tabs (two on the long edges near the Hall switch, one on the
outer end) until it snaps; file any rough spot flush with a fine file. Do not bend near U1.

## First power-on checks (bench, DEF 6.3)

Plug the drum cable between J1 and the fan board's J5, with the head board running so that its switched 3.3 V
(+3V3_SW) is on (bench step E3 of the design definition). Measure with a meter on the round test pads (black probe on TP2 GND):

| Test pad | Expected | If not |
|---|---|---|
| TP1 3V3 | 3.2 to 3.35 V | Cable or fan-board supply |
| TP3 HALL, no magnet near | about 3.3 V | |
| TP3 HALL, a magnet (a cartridge magnet) held under the board at the Hall switch | under 0.4 V within a tenth of a second; back to 3.3 V when it is taken away | Stays at about 0.6 V or never changes: U1 is fitted the wrong way round. **Do not use the board** |
| TP4 DECK at room temperature | 2.36 V at 30 C to 2.59 V at 20 C (2.48 V at 25 C) | 3.3 V: sensor open; 0 V: shorted |
| TP5 INTAKE, intake probe plugged in | the same as TP4 | 3.3 V: probe or its cable not plugged |

With nothing plugged in, a meter on ohms between TP4 and TP2 reads about 10 k at 25 C (8.3 k at 30 C, 12.1 k at 20 C).

## Files

| File | What |
|---|---|
| `DESIGN.md` | Design note: parts, calculations, pin-outs, temperatures, faults, layout, checks |
| `panel/fab/` | **The files to order** (panel Gerbers zip, BOM, placement); `panel/reports/panel_report.md` their checks |
| `fab/` | The single board's files (STEP model, plots); order these only if JLCPCB accepts a 26 x 12 board alone |
| `reports/fab_report.md` | Release checks of the board; `reports/footprint_review.md` the footprint check table |
| `make_schematic.py`, `make_board.py`, `check_netlist.py`, `calcs.py` | The scripts that make and check everything |
