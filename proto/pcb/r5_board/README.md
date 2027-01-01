# Board 20: ordering and first use

This is the one circuit board of the R5 lid: button, light ring, USB-C charging, battery protection and motor driver. The printed ABS version and the silicone version use the same board.

**Read this first**
- **This board has never been built.** Computer checks find no open fault on the board. Nobody has powered it up.
- **Its firmware is not written.** Without firmware the board does nothing: no light, no fan, no charging.
- Order the smallest number, build one, and do the first tests below before you fit cells for good.

Sizes are in mm. "UNCONFIRMED" means that only the board house or a real board can answer it. Revision 3, 31 December 2026.

## 1. Files to upload

Choose one board house. The two sets of files are different on purpose; do not mix them.

| | JLCPCB | PCBWay |
|---|---|---|
| Board | `fab/P1_R5_board20_gerbers.zip` | the same file |
| Parts list (BOM) | `fab/P1_R5_board20_bom_jlc.csv` | `fab/P1_R5_board20_bom_pcbway.csv` |
| Placement (CPL / centroid) | `fab/P1_R5_board20_cpl_jlc.csv` | `fab/P1_R5_board20_pos_pcbway.csv` |

**JLCPCB is the better checked way:** its file was compared with the library drawings of all 37 part numbers. For PCBWay, also send `fab/plots/P1_R5_board20_board_fab.pdf` and write: "Angles are KiCad's own. All positions are the centre of the part's body."

## 2. Options to pick

The names on the web page may differ a little.

| Option | Choose |
|---|---|
| Material, layers | FR-4, **4 layers** |
| Size | 87.6 x 87.3, filled in from the file; single board, no panel |
| **Thickness** | **1.0** (not the usual 1.6: the USB socket and the lid need 1.0) |
| Surface | **ENIG** (gold; flat pads for the small chips) |
| Copper | 1 oz outside, 0.5 oz inside |
| Colour | any; green is usually cheapest |
| Vias | tented |
| Order number on the board | remove it, or on the underside |
| Confirm production file | **yes** |
| Assembly | **top side only**, all 151 parts; smallest quantity |
| Type of assembly | Economic if the page accepts this board, otherwise Standard |
| Confirm parts placement | **yes** |
| Edge rails or tooling holes, if asked | only outside the round outline |

Remark for the order: "The USB notch must be 9.24 wide, tolerance +-0.10. Please confirm. The USB socket is a sunk type and hangs in this notch; its two front pegs stand outside the board and are not soldered."

17 of the 37 part numbers cost a set-up fee each at JLCPCB. Parts for one board cost about USD 18, without board, fees and shipping.

## 3. Look at this before you pay

**a) Stock.** All parts must be found. Two have no second source: MCF8316A1 (C3681167) and BQ25887 (C2761614). Do not accept a substitute on the page.

**b) Preview.** Hold the board with the USB socket at the top. Every part must lie on its pads. Pin 1 (the dot or mark) must lie here:

| Part | Pin 1 | | Part | Pin 1 | Single leg |
|---|---|---|---|---|---|
| U1 | top left | | Q1, Q3 | bottom left | top |
| U2 | top right | | Q2 | top right | bottom |
| U3 | top left | | Q4 to Q7 | bottom right | left |
| U4 | bottom right | | Q8 | top left | right |
| U5 | bottom left; aerial end to the left edge | | D2 | bottom right | left |
| U6 | bottom right | | D1 | stripe on the left | |

- **36 LEDs:** the minus mark is at the counter-clockwise end of every LED.
- **J1:** the opening points up, out of the board, and the socket sits in the notch.
- **If a part is turned wrong: do not order.** The turn is then corrected in the design files (`JLC_Rotation` in `make_schematic.py`, in the repository) and new order files are made.

13 parts carry a turn correction for JLCPCB, and two parts a shifted centre. They come from JLC's part library, not from an upload. This preview is the first real proof.

## 4. Buy as well (not on the board)

| Part | Number | Note |
|---|---|---|
| Lithium-polymer cells, about 1,000 mAh | 2 equal | or one 7.4 V pack with a **middle wire**. Both must fit in 56.8 x 70.6. Take cells with the maker's own small protection board: it also covers a short in the cell wires, which the fuse on this board does not. Best found in small numbers: Jauch LP523450JU+PCM+2WIRES70MM, **rated for only 1 A**. The firmware must then hold the pack current at 0.95 A or less. Ask the maker whether two may be used in series |
| Soft heat-conducting pad, 10 x 8 x 1.5 | 1 | pressed to 1.0 to 1.4 between cells and board. Before you close the head, check that it touches the cell; if not, lay a second piece of the 1 mm foam under the battery. Without it the temperature reads late |
| Silicone wire 22 AWG, insulation at most 1.7 thick | about 0.3 m | cell wires |
| Polyimide tape, 10 wide | 1 roll | insulation |

The motor is in the lid's own parts list.

## 5. Putting it together

**A bare cell cannot be switched off. Wear glasses, tape every loose wire end, and never let two wires touch.**

1. Load the firmware over USB, with no cells connected (`DESIGN.md` section 6).
2. Put tape over the two LEDs beside the motor pads. Bring the three motor wires up through the notch in the board's edge at the back left and lay them inward onto the three pads marked `MOTOR`. Hold the iron from the middle of the board. Any order works.
3. Stick the soft pad on the underside, opposite the two small sensors that stand in front of the words `CELL SENSORS`.
4. Measure both cells: 3.5 to 4.1 V each, less than 0.05 V apart.
5. USB cable out. Bring the cell wires up from below, solder on top, in this order:
   - `-` (right of the socket): minus of cell 1
   - `MID` (left of the socket): plus of cell 1 **and** minus of cell 2
   - `+` (right of the line, next to `-`): plus of cell 2
6. Cut the wire ends that stand out **on top** of the board to 1 or less and tape over them. Do not cut anything on the underside: there the live wires run to the cells. The insulation must reach up to the board.
7. **Measure.** `+` to `-`: 7.0 to 8.2 V. `MID` to `-`: half of that. If not, stop and unsolder.
8. Plug in USB once. If the board stays dead on cells alone, pull the cable and touch `WAKE` and `GND` together with tweezers for a moment.

First tests, in this order: current with everything off (about 0.055 mA expected; 8 mA or more means that the motor driver does not sleep), charging watched from start to end, motor on Low, then High with a finger near U6 (hot is normal, painful is not).

## 6. What is not proven

- The board has never been built, simulated or uploaded to a board house. A second person has not looked at it.
- JLCPCB's angles and centres: compared with its library, but not seen in its preview. PCBWay's side: only compared with the KiCad file.
- Whether the charger wakes a sleeping battery protector, how the middle-wire switch behaves, and what happens with a reversed cell.
- Heat, brightness, running time, and how evenly the ring lights up. The LEDs beside the socket and beside the motor wires cannot stand at equal steps.
- Do not count on the radio. Light parts stand in front of the aerial. The lid does not need it.
- The fit in both lids (silicone version R5 and printed ABS version) is checked in the CAD models only.

More: `DESIGN.md` (how it works, rules for the firmware), `STATUS.md` (checks, faults, data for the CAD model).
