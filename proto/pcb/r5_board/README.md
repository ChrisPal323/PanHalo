# Board 20: ordering and first use

This is the one circuit board of the R5 lid: button, light ring, USB-C charging, battery protection and motor driver. The printed ABS version and the silicone version use the same board.

**Read this first**
- **This board has never been built.** Computer checks find no open fault on the board. Nobody has powered it up.
- **Its firmware is not written.** Without firmware the board does nothing: no light, no fan, no charging. The firmware has 36 rules to keep (`DESIGN.md` section 6).
- On 2 January 2027 other engineers read revision 3 against the makers' datasheets. They found no wrong pin and nothing that stops the board from working. They found one serious fault (the board could "see" a USB cable that is not there when it is hot) and some small points. Revision 4 is meant to correct the fault and most of the small points; whether it does is to be measured on the first board. The rest is work for the firmware. **Do not use the files of revision 3.**
- Order 5 boards, which is the smallest order, and have 2 of them assembled. Build one, and do the first tests below before you fit cells for good.
- What the order costs, and what could make it cheaper: `COST.md`.

Sizes are in mm. "UNCONFIRMED" means that only the board house or a real board can answer it. Revision 4, 2 January 2027.

## 1. Files to upload

Choose one board house. The two sets of files are different on purpose; do not mix them.

| | JLCPCB | PCBWay |
|---|---|---|
| Board | `fab/P1_R5_board20_gerbers.zip` | the same file |
| Parts list (BOM) | `fab/P1_R5_board20_bom_jlc.csv` | `fab/P1_R5_board20_bom_pcbway.csv` |
| Placement (CPL / centroid) | `fab/P1_R5_board20_cpl_jlc.csv` | `fab/P1_R5_board20_pos_pcbway.csv` |

**JLCPCB is the better checked way:** its file was compared with the library drawings of all 35 part numbers, and all prices in `COST.md` are JLCPCB's. For PCBWay, also send `fab/plots/P1_R5_board20_board_fab.pdf` and write: "Angles are KiCad's own. All positions are the centre of the part's body."

## 2. Options to pick

The names on the web page may differ a little.

| Option | Choose |
|---|---|
| Material, layers | FR-4, **4 layers** |
| Size | 87.6 x 87.3, filled in from the file; single board, no panel |
| **Number of boards** | **5** (the smallest order) |
| **Thickness** | **1.0** (not the usual 1.6: the USB socket and the lid need 1.0; it costs the same) |
| Surface | **ENIG**, gold 1 micro-inch. Keep it: the small chips and the hidden pads under the controller module need flat pads, and JLCPCB's own page calls the cheaper tin finish (HASL) "unsuitable for fine-pitch components" |
| Copper | 1 oz outside, 0.5 oz inside |
| Colour | green (black costs about USD 17 more) |
| Vias | tented. Leave "plugged" and "filled" unticked (about USD 17 more) |
| Gold thickness | leave at 1 micro-inch (2 costs about USD 17 more) |
| Order number on the board | remove it, or on the underside |
| Confirm production file | **yes** |
| Assembly | **top side only**, all 152 parts |
| **Number of boards to assemble** | **2 of the 5.** This is the one large saving that changes nothing on the board: about USD 60 less. The other three come as bare boards |
| Type of assembly | **Standard.** JLCPCB marks the sunk USB socket and the ESP32 module "Standard Only", and it does not offer "Economic" for a 1.0 board with ENIG |
| Confirm parts placement | **yes** |
| Edge rails | Standard assembly needs them. JLCPCB adds them, only outside the round outline, and sends the boards with the rails on: break them off and file the stubs |

**Remark for the order** (copy all of it):

> 1. USB notch: width 9.24 mm, tolerance +-0.10 mm. Depth as drawn, tolerance +0 / -0.10 mm: please do not cut it deeper. The copper of the 16 lands of J1 is 0.20 mm from the end of this notch; this is intended. Please confirm.
> 2. J1 (USB socket C2906289) is a sunk type and hangs in this notch. Its two front pegs stand outside the board and are not soldered. J1 projects 2.6 mm beyond the board outline. Please keep edge rails and break-off tabs at least 8 mm away from the notch on both sides, and do not put tabs inside the other notches of the rim.
> 3. J1 rests only on its two rear tabs and its leads; its front hangs over the board edge. Please support the shell from below during placement and reflow, or tell us before production if you cannot.

What may come back:
- JLCPCB's file check may remark that copper is only 0.20 from the board edge at the 16 small lands of the socket. That is intended, and 0.2 is JLCPCB's own stated limit: accept it. Nobody may make the notch deeper or wider.
- JLCPCB may decline the tolerance of point 1. It offers +-0.10 only as "high precision" routing, and that wants three tooling holes the board does not have. Its normal tolerance is +-0.2. The board as drawn should still do for a first build, but look at the notch when the boards arrive (section 5, step 1). A notch cut 0.2 too short pushes the socket 0.1 forward; each lead then still lies on 0.30 of its land. A notch cut 0.2 too deep reaches the copper of the 16 lands.
- If it cannot support the socket (point 3): leave J1 off the assembly, buy the socket loose (C2906289) and solder it by hand with the board lying flat on a plate.

In Standard assembly every part number costs the same loading fee, USD 1.53, whether JLCPCB calls the part "basic" or "extended". The board has 35 part numbers: about USD 54. Parts cost about USD 18 to 19 for each assembled board. The whole order: `COST.md`.

## 3. Look at this before you pay

**a) Stock.** All parts must be found. Two have no second source: MCF8316A1 (C3681167, 1,116 at JLCPCB on 2 January 2027) and BQ25887 (C2761614, 2,992). The controller module (C41349510) stood at 2,795. Do not accept a substitute on the page.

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
- Look hardest at U3, U6, U4, U1, U2, U5, D1 and two of the LEDs. On these a wrong turn is easy to miss, and U3 turned half round would very likely be destroyed at the first plug-in.
- **If a part is turned wrong: do not order.** The turn is then corrected in the design files (`JLC_Rotation` in `make_schematic.py`, in the repository) and new order files are made.

13 parts carry a turn correction for JLCPCB, and two parts a shifted centre. They come from JLC's part library, not from an upload. This preview is the first real proof.

**c) The quote.** Read these three lines before you pay. They decide whether the total is at the low or the high end of the range in `COST.md`.

| Line on the quote | Expect | If it is different |
|---|---|---|
| Loading fee ("feeders") | about 35 x 1.53 = USD 54 | if it is clearly different, the page counts the fee another way: ask before paying |
| Jig or "fixture" | nothing, or 2 x 8.21 = USD 16.42 for the sunk socket | UNCONFIRMED; JLCPCB's help pages name such a fee, no quote has shown it yet |
| X-ray | USD 1.64 for each assembled board (the controller module) | more if JLCPCB also X-rays the three chips without legs |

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

**Never fit cells to a board whose firmware is missing or does not run.** The motor driver then stays awake and empties the cells in 3 to 5 days.

1. **When the boards arrive.** Look at the USB notch from above: the 16 small lands behind its end must be whole, with a strip of bare board between their copper and the cut edge. If the cut touches the copper, set that board aside and ask before you use it. Break off the edge rails and file the stubs. Turn the board over: beside the socket are two small slots with bare metal, the socket's two rear pegs. Add solder to both with an iron. The machine fills them only in part, and until then a sideways pull on the cable may tear the socket off.
2. **First check, on USB only, no cells, no firmware needed.** Plug in and measure against the pad `GND`:
   - pad `3V3`: 3.3 V
   - pads `SDA` and `SCL`: 3.3 V each. If one of them is lower, stop: the motor driver is loading these lines, and the board needs a change
   - pad `VBUS`: about 5 V. The signal `VBUS_SNS` behind it should read about 3.3 V. It has no pad and the resistors carry no printed names. Hold the board with the socket at the top: two small resistors stand alone, one above the other, about 6 mm to the right of the controller module and level with the middle of the button. Measure at the left end of either one. Or let the firmware report it
3. Load the firmware over USB, still with no cells (`DESIGN.md` section 6). With firmware loaded, the charger should answer on USB alone.
4. Put tape over the two LEDs beside the motor pads. Bring the three motor wires up through the notch in the board's edge at the back left and lay them inward onto the three pads marked `MOTOR`. Hold the iron from the middle of the board. Any order works.
5. Stick the soft pad on the underside, opposite the two small sensors that stand in front of the words `CELL SENSORS`.
6. Measure both cells: 3.5 to 4.1 V each, less than 0.05 V apart.
7. USB cable out. Bring the cell wires up from below, solder on top, in this order:
   - `-` (right of the socket): minus of cell 1
   - `MID` (left of the socket): plus of cell 1 **and** minus of cell 2
   - `+` (right of the line, next to `-`): plus of cell 2
8. **Look at the three joints.** No strand of wire may stand out toward the socket's metal shell leg, on top or underneath, and none from `+` toward the LED beside it. A strand from `-` to the shell would switch the battery protection off without any sign.
9. Cut the wire ends that stand out **on top** of the board to 1 or less and tape over them. Do not cut anything on the underside: there the live wires run to the cells. The insulation must reach up to the board.
10. **Measure.** `+` to `-`: 7.0 to 8.2 V. `MID` to `-`: half of that. If not, stop and unsolder.
11. Plug in USB once. If the board stays dead on cells alone, pull the cable and touch `WAKE` and `GND` together with tweezers for a moment.

First tests, in this order:
- With the cable out, `VBUS` and `VBUS_SNS` should read close to 0 V, with the controller awake (light on) and asleep (some seconds after everything has gone off). Repeat once with the board warm: 60 to 70 degrees C, with a hair dryer.
- Current with everything off: 0.06 to 0.075 mA expected. 8 mA or more means that the motor driver does not sleep. How: cable out, unsolder the `+` wire and hold the meter between the wire and its pad, first on its mA range, then on its uA range. If the board is dead after that, touch `WAKE` and `GND` together as in step 11. Never plug in USB or start the fan with the meter in the line. Then measure the middle wire the same way, both `MID` wires together: up to about 0.015 mA expected there.
- Charging watched from start to end.
- Motor on Low, then High with a finger near U6 (hot is normal, painful is not). Then High for 20 minutes, and measure the board and the cells.

## 6. What is not proven

- The board has never been built or simulated. The parts list of revision 3 was uploaded to JLCPCB once and all 37 part numbers were found; the files of revision 4 have not been uploaded. Revision 3 was read by other engineers against the datasheets; they measured nothing. The nine changes of revision 4 have had the computer checks (`STATUS.md`).
- JLCPCB's angles and centres: compared with its library, but not seen in its preview. PCBWay's side: only compared with the KiCad file.
- The real price. The figures in `COST.md` come from JLCPCB's published tables, not from a quote for this board.
- The USB socket: whether it sits flat after soldering (it can tip nose-down in the oven if it is not supported), and how much pull it stands.
- Whether the charger wakes a sleeping battery protector, how the middle-wire switch behaves, and what happens with a reversed cell.
- Whether the sleeping motor driver leaves the two data lines it shares with the charger alone (step 2 above), and how smoothly it runs this motor.
- Heat, brightness, running time, and how evenly the ring lights up. By the review's estimate the board at High makes about 0.9 to 1.2 W of heat, against a budget of 1.15 W. The LEDs beside the socket and beside the motor wires cannot stand at equal steps.
- Do not count on the radio. Light parts stand in front of the aerial. The lid does not need it.
- The fit in both lids (silicone version R5 and printed ABS version) is checked in the CAD models only.

More: `DESIGN.md` (how it works, rules for the firmware, the full list of what is not proven), `COST.md` (what the order costs), `STATUS.md` (checks, faults, data for the CAD model).
