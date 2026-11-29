# Fan board M-E02: design note

PanHalo P1, board revision 1 of this design (28 November 2026). Folder `proto/pcb/fan_board/`; KiCad project
`P1_M-E02_fan-board`. Inputs: `docs/P1_architecture_r2.md` (the design definition, "DEF"; mainly 3.4, 3.5, 5.3 to 5.11,
8.1), `PROTO_BRIEF.md` 10.7 and 10.8, research R6, R7, R8, R10, the first-revision power board (`_r1_power_board/`,
"R1"), `cad/p1/INTERFACES.md` (CAD's view, 28 Nov 08:49). Numbers come from `calcs.py` (output `reports/calcs.txt`).

**Tags.** [DEF x] design definition section x; [DS] the MCF8316A datasheet SLLSFI0C rev. C (June 2023), read here from
a copy in a public GitHub repository (the same file, SHA-256 eed08c89...2fa2c, that R10 used); [R10] research R10;
[R8] research R8; [R1] the first revision's notes (web-sourced there); [WEB] a web search result of 28 Nov 2026;
(est.) an estimate made here; **UNCONFIRMED** = not checked by anyone yet. Every LCSC number, stock figure and price is
UNCONFIRMED until it is opened on jlcpcb.com/parts on the day of the order (gate G4).

---

## 0. In plain words

- **What the board does.** It sits on the motor's aluminium hat at the foot of the neck. It takes the battery's
  3.0 to 4.2 V from the head board (two wires), raises it to 9.0 V, passes it through an electronic fuse, a current
  meter and the fire thermostat (on the hat, in series), and feeds the motor driver chip, which turns the fan motor.
  It also reads all the temperature probes and the cartridge switch and passes everything to the head board over one
  six-wire cable.
- **What you connect to it** (all on its top face, all without solder): the motor's three leads and the thermostat's
  two leads and the two supply wires into push-in terminals (press the orange button with a 2 mm screwdriver, push
  the stripped wire in, let go); the head cable, the drum cable and the exhaust probe as plugs. A test probe can be soldered to
  pad TP18 for tests (the spare socket did not fit).
- **What is different from the design definition, and why** (section 1 lists every change): the four sockets could
  not have worked on the underside (the CAD job found this, check B-0; confirmed here), so three of them moved to the
  top face, and the motor terminal and the supply terminal moved to the back half to make room. The heat parts
  still sit over the hat's boss. Nothing about the circuit's purpose changed.
- **The motor driver** (TI MCF8316A) is the part that must be right the first time. Its pin numbers were read
  directly from TI's datasheet here and agree with R10's sources and with an independent library footprint pad for
  pad (section 4). The first revision's footprint for it was wrong and is not used.
- **Heat.** On induction the board runs at about 90 to 100 C. Every part is rated 105 C or more (the connectors
  105 C, the chips 125 or 150 C, the capacitors X7R 125 C); section 7 gives each part's rating against its
  estimated temperature, also at 115 C.

---

## 1. Changes against the design definition (each also in `../board_interfaces.md` for the CAD job)

| No. | DEF says | Built here | Why |
|---|---|---|---|
| C1 | Sockets J4 to J7 (PicoBlade 53261) on the underside ring, "mating along the rim" [DEF 5.3] | **J4 (head, 6), J5 (drum, 5), J6 (exhaust, 2) on the TOP face; J7 (test, 2) deleted (C17)** | A side-entry header mates square to its row, so as placed every plug would enter radially: outward it hits the neck wall (plug and wire bend need r 29.7, bore r 26.0), inward the hat's boss (CAD INTERFACES B-0, confirmed with `layout_study.py`). Turned radially, a 5- or 6-way body (11.4 / 12.7 long) does not fit the 8.8 mm ring. The plug's height (3.6 est.) also equals the whole 3.6 mm gap under the board. On top: J4's plug lies over the board's front edge and its wires rise straight into the head's front kidney slot; J5's and J6's wires drop through edge notches N3 and N4 to the drum cable hole. See C17 for J7 |
| C2 | Terminals J3 / J2 / J1 in one row at the front, x -17.85 to 17.85, wire entries facing +y into a lane [DEF 5.3] | J1 motor (3 poles) back-right, entries facing -y at y 3.8 over the lead slot; J2 supply (2 poles) back-middle, entries facing +y under the back kidney slot; J3 thermostat (2 poles) front-left, entries facing +y at y -3.4 | J4 must sit at the front middle (only there can its wires rise into the front kidney slot, and right of the screw at 255 deg); that space was J2's and J1's. The motor leads still rise through the same slot and turn 90 deg into J1 (3.4 mm of turn room, as before). The supply wires now drop straight from the back kidney slot into J2 (no corridor) |
| C3 | WAGO 2060-453 (3 poles) for all three terminals, poles 1 and 3 used [DEF 5.3] | 2060-453 for the motor; **2060-452 (2 poles, C2765055)** for supply and thermostat | 4 mm narrower each: needed for the new layout. The head board already uses the 2-pole part, so no new part number. Stock is the risk (R8 saw 150 at LCSC): see section 13 |
| C4 | Step-up "switch-current limit set to about 3 A peak" [DEF 5.3, PWR-5] | **R_ILIM 90.9 k: 4.44 A typ, 2.94 A minimum** (TPS61088-Q1). If the commercial TPS61088 is fitted, **196 k** | TI gives the limit as 549 k / R - 1.6 A for the -Q1 and 1.19 M / R - 1.6 A for the commercial grade (forced PWM), with the worst case up to 1.5 A lower [WEB, TI datasheets]. A 3 A setting would fall to 1.5 A and stop Medium. The battery-current ceiling in hardware is the eFuse (0.82 to 1.01 A at 9 V = at most 2.6 to 3.4 A from the pack, falling with the cell voltage; section 5.4); the firmware's 2.0 A rule stays the normal limit |
| C5 | DRVOFF: "10 kOhm to AVDD (the driver's own 3.3 V), pulled low through 1 kOhm by the Hall output" [DEF 5.3] | **10 kOhm to +3V3_SW**; 1 kOhm from the Hall line as defined | With the pull-up on AVDD, a Hall line at 3.3 V (cartridge out) feeds about 0.3 mA through 11 kOhm into the AVDD pin of an unpowered driver (the eFuse is off then), which can lift AVDD and half-open the bus isolator whose gates sit on AVDD. +3V3_SW is always on when VM can be on (head-board veto), so DRVOFF is still high in every state where the driver could run |
| C6 | 22 Ohm buck resistor "size 1206" [DEF 5.3, brief 10.8] | 22 Ohm 1206 **high-power** grade (Vishay CRCW120622R0FKEAHP, C844025, 0.5 to 0.75 W) | A standard 0.25 W 1206 derated linearly from 70 C to 0 at 155 C allows 0.118 W at 115 C against 0.11 W here (94 %); the high-power 1206 runs at 31 to 47 % |
| C7 | NTC dividers "3.3 kOhm 0.1 %" [DEF 5.3] | 3.3 kOhm 1 % thick film (a basic part) | The error it adds is 0.12 K at 105 C (calcs 10: 1 % of the pull-up moves the reading by 0.22 % of the voltage, at 13 mV/K); the NTC's own 1 % costs more. One part number fewer |
| C8 | Fall-back pads P1 to P6 on the top face, zone Z4 [DEF 5.3] | On the underside (bare 2 x 3 mm pads) | No room on top. They are used only with the board out and a soldering iron (D-22) |
| C9 | (not in DEF) | **JP1 "ESC ONLY"**, a solder jumper that grounds the driver's SPEED/WAKE pin | With a bought speed controller soldered to P1 to P6, its motor outputs share the motor wires with the driver's outputs. Bridging JP1 keeps the driver in standby whatever its registers hold. One more solder joint in the fall-back case only |
| C10 | (not in DEF) | No clamp on VM; a TVS (SMAJ12A, 13.3 V breakdown) can be soldered across pads P4 (VM) and P5 (GND) if the bench shows VM rising more than 1 V during a stop (R10 T17) | No room for an unfitted footprint; the firmware's anti-voltage-surge setting and coast stop are the first defence |
| C11 | Notch N1 deleted; notch N2 7.0 x 1.5 at 235 deg for the head cable [DEF 5.3] | N2 kept as a spare cable passage (chord at r 23.5, 231 to 239 deg); **new edge notches N3 (front-right, J5's wires) and N4 (left, J6's wires)** | Section 2 |
| C12 | Exhaust cable 2-way 100 mm [DEF 2.4 BP-54] | **150 mm** | J6 is now at the left edge (180 deg): the cable runs under the board from the cable hole (285.8 deg) past the 255 deg post (between it and the boss, 2.75 mm) to notch N4: about 99 mm of path (est.), over the "bought - 20 mm" rule for 100 mm |
| C13 | Fan-board heat 0.60 / 0.80 / 1.34 W at Low / Medium / High [DEF 5.7] | 0.66 / 0.91 / 1.46 W (calcs 7) | 5.7's own columns do not balance (at High 6.63 W reach the board and 5.82 W leave at 9 V: the step-up and the eFuse/shunt take 0.76 W, not 0.65). +11 to 12 %, about +3.5 K at the hat at worst (still 4.5 K under the 105 C stop). For the lead |
| C14 | Supply wires: black to pole 3 of E2-J2 [DEF 5.5] | Red to pole 1, black to pole 2 at both ends | 2-pole terminal (C3) |
| C15 | Buck: "an unfitted 47 uH footprint in parallel" [DEF 5.3] | Not fitted on the board | A 47 uH part rated over 1 A is 5 x 5 mm; there is no room next to the driver. The high-power 22 Ohm resistor (C6) runs at 31 to 47 % of its derated rating, so the inductor option is not needed for heat. If the bench (R10 item 18) ever shows the buck misbehaving in resistor mode, the next board revision adds it |
| C16 | VM bulk "3 x 10 uF 25 V 1206" [DEF 5.3]; buck output 22 uF | 2 x 10 uF (C16 next to pins 9-11, C17 on the underside near the thermostat terminal) + 100 nF at the pins; buck output 2 x 10 uF 25 V (C20 at the chip, C21 on the underside) | Room. TI asks for 10 uF or more on VM [DS 5-1]; the step-up's 30 uF sit upstream. The buck in resistor mode feeds only the chip (27 mA), so the second capacitor's distance does not matter |
| C17 | Test-probe socket E2-J7 [DEF 5.3, D-9] | **Deleted**; the input (ADS1115 U5 AIN3 with its 3.3 k pull-up and 100 nF) ends on test pad TP18 "TEST" | No place works on either face (underside: post and boss in the way, plug height equal to the gap; top: full). For the lead: D-9 is not met; a probe can be soldered to TP18 and a GND pad for tests |
| C18 | Small parts on the top face; the eFuse in zone Z3 [DEF 5.3] | The eFuse U3 on the top face beside the thermostat terminal (it feeds it); the shunt, INA219, both ADS1115, the bus isolator and most dividers on the **underside ring** (1.75 mm or less), outside the thermostat, posts, pilasters and the cable bands | Room; heat: these parts lose 0.05 W or less together |

Nothing else in DEF 5.3 to 5.11 is changed: the circuit, the values, the addresses, the cable pin-outs, the
interlock and the protections are as defined.

---

## 2. Where it sits, the outline, and the faces

Frame: mm from the board's centre on the lid's axis, +x at 0 deg, **+y the back of the lid**, angles counter-clockwise
seen from above [DEF frame]. The KiCad files use the same orientation (KiCad's y axis points the other way; the
board files and `for_cad/` state the offset).

| Item | Value | Source |
|---|---|---|
| Outline | Round dia 50.0, 1.0 mm thick, 4 layers FR-4 TG170, 1 oz outer / 0.5 oz inner, ENIG, green mask | DEF 5.3 (green: hidden in the neck; finer mask webs than black) |
| Height in the lid | Underside z 30.6, top z 31.6; hat boss top z 30.25 with the 0.5 thermal pad squeezed to 0.35 | DEF 3.4, 3.5 |
| Holes | 3 x dia 3.4, plated, ground, at r 21.0, 15 / 135 / 255 deg (hat posts); M3 x 5 button head + washer dia 7 from the top | DEF 5.3 |
| Lead slot | 9.0 x 5.2, x 8.0 to 17.0, y -2.4 to 2.8 (motor leads up the hat's slot at r 8 to 15; thermostat leads at r 15.5 to 17) | DEF 5.3 |
| Notch N2 | Chord at r 23.5 from 231 to 239 deg (7.0 wide, 1.5 deep) | DEF 5.3 (kept as a spare cable passage; the test socket it served is deleted, C17) |
| Notch N3 (new) | Front-right edge cut x 11.4 to 19.2, from y -15.4 to the edge, under the rear of J5's plug, where its five wires turn down (section 2.1) | C1 |
| Notch N4 (new) | Left edge cut x -25 to -24, y -2.8 to 2.8 (174 to 186 deg), under the rear of J6's plug, where its wires turn down | C1 |
| Top face | Parts 4.5 at most (the WAGO terminals; 0.8 to the foil on the head's floor); the driver and step-up zones 2.0 except the inductor (3.0, MWSA0603S 2.8 by KiCad's model) | DEF 5.3 |
| Underside | Bare ground copper r 4.0 to 14.5 without mask on the thermal pad (vias tented); parts only on the ring r 15.5 to 24.3, 3.4 at most, not over the thermostat (44 to 106 deg), not within the posts' and pilasters' spaces | DEF 5.3 |

### 2.1 Connector positions (top face unless marked; centres in the board frame)

| Ref | Part | Position | Entry | How the wire or cable arrives |
|---|---|---|---|---|
| J1 | WAGO 2060-453 (3 poles) motor U V W | body x 4.4 to 16.3, y 3.8 to 16.9 | wire entries at y 3.8 facing -y (towards the lead slot) | motor leads up the hat's slot and the board's slot (x 8 to 15), turned 90 deg into the entries; strip 8 mm |
| J2 | WAGO 2060-452 (2 poles) supply in | body x -4.05 to 3.85, y 5.4 to 18.5 | entries at y 18.5 facing +y | red and black 22 AWG silicone wires straight down the head's back kidney slot (y 21.25 to 26) |
| J3 | WAGO 2060-452 (2 poles) thermostat | body x -14.7 to -6.8, y -16.5 to -3.4 | entries at y -3.4 facing +y | thermostat leads up the slot's outer end (x 15.5 to 17), along y -1 to -3 over the driver zone to the entries |
| J4 | PicoBlade 53261-0671 head cable | mouth (3.8, -16.2) facing -y; body x -2.9 to 10.5 (nails), y -16.2 to -12.0 | plug lies on the board's front edge (y -16.2 to -20.6) | cable from E1-J5 straight down the front kidney slot; its wires rise from the plug's rear at y about -22.6 (under the slot) |
| J5 | PicoBlade 53261-0571 drum cable | mouth (15.3, -9.7) facing -y; body x 9.2 to 21.4, y -9.7 to -5.5 | plug y -9.7 to -14.1 | drum cable from the neck's cable hole (285.8 deg) under the board, up through notch N3 into the plug's rear |
| J6 | PicoBlade 53261-0271 exhaust probe | mouth (-18.7, 0.0) facing -x; body x -18.7 to -14.5, y -4.2 to 4.2 | plug x -18.7 to -23.1 | exhaust cable (150 mm) from the cable hole under the board past the 255 deg post, up through notch N4 |

The exact coordinates of every part are in `reports/board_dump.json` (written by `build_board.py`) and in
`../for_cad/P1_M-E02_fan-board_outline.txt`.

---

## 3. Block by block: the parts and why

Designators are the board's own; in the project documents they carry the prefix E2- (E2-U1 ...).

### 3.1 Supply in (J2) and the 9.0 V step-up (U2, L1)

- **U2 TI TPS61088QRHLRQ1** (automotive grade 1: ambient to 125 C, junction 150 C), LCSC C1850341 [R1, about 10 in
  stock in a snapshot: **a stock risk**]. Second choice the commercial TPS61088RHLR, C87357 [R8], same pins and land,
  junction rated 125 C, **with R2 changed to 196 k** (its current-limit constant differs; C4).
- Pins (VQFN-20 RHL): 1 VCC, 2 EN, 3 FSW, 4-7 SW, 8 BOOT, 9 VIN, 10 SS, 11-12 NC, 13 MODE, 14-16 VOUT, 17 FB, 18 COMP,
  19 ILIM, 20 AGND, 21 PGND (pad) [R10 7: three agreeing sources]. Land: KiCad's Texas_VQFN-RHL-20 (library part).
- Output 9.00 V: FB 200 k / 30.9 k with VREF 1.204 V; 8.71 to 9.29 V over the reference's (est.) 1.5 % and the
  resistors' 1 % (calcs 1).
- L1 Sunlord MWSA0603S-3R3MT, 3.3 uH, Isat 9.5 A, DCR 22 mOhm, rated -55 to 125 C including self-heating, C408446 [R1].
  Ripple about 1.4 A peak to peak; the highest normal peak 2.85 A (High at 2.0 A, L -20 %) (calcs 2).
- Current limit R2 90.9 k 1 % 0402 (C4). R2, the feedback divider R3/R4 and the compensation R5/C7/C8 sit on the
  UNDERSIDE straight below the chip's left-hand pins (FB, COMP, ILIM each go through one via; R3's +9V end through a
  via on the +9V bar): on top, the +9V bar and C12 leave no room beside those pins. MODE to ground: forced PWM, no audible light-load bursts [WEB: MODE floating = PFM,
  grounded = forced PWM].
- FSW: R1 301 k from FSW to SW, about 500 kHz (the first revision's web figure for 3.6 to 12 V; at 9 V the frequency
  is UNCONFIRMED, checked on the bench by looking at SW; nothing else depends on it closely).
- Loop: R5 10 k + C7 22 nF from COMP to ground, C8 100 pF; crossover 8 to 11 kHz, at least 7 times under the
  right-half-plane zero (58 kHz at 3.0 V in at High) (calcs 3; the loop constants are the first revision's recalled
  values: the bench checks the step response).
- Soft start C6 22 nF: 5.3 ms. EN through R6 100 k to VBAT_SW: the head board switches the supply (its FAN_EN switch
  and three hardware vetoes), so this board has no enable wire.
- Capacitors: C1, C2 10 uF 25 V X7R 1206 + C3 100 nF 16 V X7R 0402 at VIN (above the chip, next to pin 9: L1's body
  overhangs the strip beside the right-hand pins, so nothing can sit there); C9 to C11 10 uF 25 V X7R + C12 100 nF on
  +9V; C4 2.2 uF 10 V on VCC, directly under pin 1 with its ground pad under the thermal pad's foot; C5 100 nF BOOT
  to SW, below L1 with its SW pad against L1's SW pad (BOOT reaches it through two vias and In2, about 8 mm: the
  strip beside the BOOT pin is under L1's body); C6 22 nF 16 V 0402 soft start next to pin 10. R6 (EN) and R1 (FSW)
  sit below the chip on lanes from pins 2 and 3; R6's VBAT end comes from the VIN lane through In2. The 10 uF 1206
  keeps about 60 % at 9 V (est.).

### 3.2 Electronic fuse (U3) and the Hall veto (Q3)

- **U3 TI TPS259621DDAR**, auto-retry, C2155774 [R8]. Pins (HSOIC-8 DDA): 1 GND, 2 dVdT, 3 EN/UVLO, 4 IN, 5 OUT,
  6 FLT, 7 ILM, 8 OVCSEL, pad GND [R10 7: two agreeing sources]. Land: KiCad's TI_SO-PowerPAD-8 (library part,
  no vias: it loses under 0.05 W).
- Limit R7 1.00 k: 0.913 A, 0.82 to 1.01 A [R1 data points 453 Ohm 2.01 A, 909 Ohm 1.01 A]; High needs 0.65 A (26 %
  margin to the lowest limit).
- **OVCSEL (pin 8) open: 13.7 V clamp.** Grounded it would clamp at 3.8 V and kill the 9 V rail [WEB, TI TPS25962x].
- EN/UVLO: R8 100 k from +9V and R9 22 k to ground (on at about 6.6 V, if the threshold is 1.2 V as recalled);
  **Q3 2N7002 pulls EN low when the Hall line is high** (no cartridge, Hall board unplugged, drum cable broken).
  R11 10 k pulls the Hall line high, so a missing Hall board reads "no cartridge".
- FLT through R10 100 k to +3V3_SW, to a test pad only. dVdT open (fastest ramp; the step-up's soft start shapes it).

### 3.3 Current measurement (R12, U4)

- R12 20 mOhm 1 % 1206 (TA-I RLS12FTCR020, C163047 [R1]) between the eFuse output and the thermostat terminal;
  **NT1, NT2 net ties** take the sense lines from the shunt's pads (a true Kelvin connection).
- U4 TI INA219AIDCNR at **0x40** (A0, A1 to ground), C87469 [R8]; PGA /1, CAL 0xA000 (current step 50 uA, 1.6 A
  range). It reads volts, amps and watts of the 9 V line before the thermostat.

### 3.4 Thermostat (J3) and VM

- J3 WAGO 2060-452: pole 1 TSTAT_OUT (after the shunt), pole 2 VM. The bought KSD9700-class thermostat (130 C,
  normally closed, on the hat [DEF 2.4 BP-12]) closes the loop. **An open thermostat removes VM** while U4 still
  reads the 9 V and U6 reads VM = 0: the firmware's "thermostat open" (DEF 5.10).
- VM: C15 100 nF 50 V X7R 0402 straight in front of pins 11 (VM) and 12 (PGND), as in TI's layout example [DS figure
  10-1]; C16 (top, 2 mm from the pins) and C17 (underside, beside the thermostat terminal) 10 uF 25 V X7R 1206 bulk
  (rated over twice VM, as TI asks [DS]). No surge clamp on the board (C10): a 12 V TVS (SMAJ12A class) can be soldered across P4/P5 if tests
  show VM spikes when the wheel is slowed.

### 3.5 The motor driver (U1) and its circuit: section 4

### 3.6 Bus isolation, speed and fault lines

- **Driver isolator Q1, Q2 (2N7002)**, gates on the driver's own AVDD, sources on the driver side (4.7 k pull-ups R21,
  R22 to AVDD), drains on the cable bus. With the driver unpowered (thermostat open, fan off, cartridge out) its side
  is cut off: an unpowered driver cannot hold the bus. The INA219 and the two ADS1115 are on the cable bus directly
  (powered by +3V3_SW like the bus itself). The head board's own isolator cuts this whole board off its bus when
  +3V3_SW is off [DEF 5.2, head board].
- **SPEED**: cable pin 5 through R18 10 k to SPEED/WAKE, R19 100 k to ground at the pin: no cable, no wake.
- **FG and nFAULT joined** (FG_NFAULT, both open drain), one pull-up R20 10 k to +3V3_SW, to cable pin 6. A driver
  fault holds the line low; pulses are speed (one per electrical cycle, 7 per turn) [DEF 5.5, R10 4.7]. The head
  board's 100 k pull-down sits against this pull-up: high level 3.0 V (over the 2.5 V input threshold).

### 3.7 Hardware interlock (two paths, no programmable part)

- Hall output (push-pull, low with a cartridge magnet under it, on +3V3_SW, on the Hall board) arrives on J5 pin 3.
  (1) Through R15 1 k to DRVOFF, which R14 10 k pulls up to +3V3_SW: cartridge in, DRVOFF at 0.3 V (driver may run);
  cartridge out, DRVOFF 3.3 V (all six switches off). (2) To Q3's gate: cartridge out, Q3 on, eFuse EN low, **no 9 V
  on VM and none on the fall-back pads**. A missing Hall board or a broken cable: R11 pulls the line high: both
  paths off. The Hall line's load: 0.63 mA when low (calcs 11).

### 3.8 Temperature and supply measurement (U5, U6)

| ADC | Address | AIN0 | AIN1 | AIN2 | AIN3 |
|---|---|---|---|---|---|
| U5 ADS1115IDGSR (C37593 [R8]) | 0x48 (ADDR to GND) | T_EXH (J6 pin 1) | T_INTAKE (J5 pin 4) | T_DECK (J5 pin 5) | T_TEST (test pad TP18) |
| U6 ADS1115IDGSR | 0x49 (ADDR to +3V3_SW) | T_BOARD (RT1) | HALL (logic level) | VM_SENSE = VM x 33/133 | REF_SENSE = +3V3_SW / 2 |

- Every NTC: 3.3 k 1 % to +3V3_SW, 100 nF at the ADC input; 0.78 V at 100 C, 13 to 14 mV/K there, about 100 LSB/K at
  the 4.096 V range (calcs 10). Ratiometric with REF_SENSE; a probe that is out reads near 3.3 V ("probe open").
- RT1 (fan-board sensor, top face at (-4, 3), between the driver and the inductor): Murata NCP15XH103F03RC 10 k B3380 0402 (rated 125 C; the 150 C NCU15XH103F6SRC is preferred
  if JLC stocks it, U-10), C77131 (recalled), on a ground copper island stitched to the underside pad area, between
  the driver and the inductor (it reads 2 to 6 K above the hat [DEF 5.8]).

### 3.9 Fall-back pads P1 to P6, JP1, test pads

- P1 to P6 (underside, 2 x 3 mm): MOT_U, MOT_V, MOT_W, VM, GND, SPEED. VM is after the eFuse and the thermostat, so
  the Hall veto also cuts a bought controller's supply [DEF 5.3, PWR-9]. Bridge JP1 when one is fitted (C9).
- Test pads (dia 1.5): VBAT_SW, +9V, 9V_FUSED, VM, GND (two), +3V3_SW, DRV_AVDD, SDA, SCL, FG_NFAULT, SPEED, DRVOFF,
  DRV_SOX, EFUSE_EN, HALL, DRV_BUCK (the buck's 5.0 V, R10 bench item 18), T_TEST (C17). Each is labelled on the
  silkscreen; the ones the founder needs with the board in the lid are on the top face (VBAT_SW, +9V, VM, GND,
  +3V3_SW, AVDD, FG, BUCK, HALL), the rest on the underside.

---

## 4. The motor driver U1: MCF8316A1VRGFR

**Order exactly MCF8316A1VRGFR** (LCSC C3681167 [R8/R10, from a catalogue snapshot], marked "MCF83 / 16A1V").
Never MCF8316C or MCF8316D: same package, other registers [R10 T3].

### 4.1 Footprint (new) and its two-source check

`lib/fb.pretty/TI_RGF0040E_MCF8316A`, drawn from TI's land pattern RGF0040E (drawing 4224999/B) in TI's orientation:
body 5 mm across x, 7 mm along y, **pin 1 at the top of the left LONG side; 1-12 down the left, 13-20 along the bottom,
21-32 up the right, 33-40 along the top**. Lands 0.6 x 0.25, rows 4.8 / 6.8 apart, thermal land 3.7 x 5.7 with TI's
16 via positions (x +-0.625 / +-1.6, y 0 / +-1.35 / +-2.6), 12 paste windows on TI's grid (trimmed to 0.95 x 1.05 so no
window touches a via; 57 % coverage), mask 0.05 larger than each land.

| Check | Result (`check_footprints.py`, `reports/footprint_check_mcf.txt`) |
|---|---|
| Against TI's drawing (figure 5-1 numbering, land dimensions) read from the datasheet copy | 40 of 40 lands at TI's positions and sizes; thermal land 3.7 x 5.7; 16 vias at TI's positions |
| Against an independent library footprint (Ultra Librarian RGF0040E-MFG, as found by R10 in a GitHub repository) | 40 of 40 pad centres equal (largest offset 0.000 mm), same orientation, same numbering; lands 0.6 x 0.25, pad 3.7 x 5.7 |
| Against the first revision's footprint | Not used: its numbers are TI's plus 8 [R10 2.3] |

Vias: 0.30 mm drill (JLC's standard; TI shows 0.20), at TI's positions, in the gaps between the paste windows. On
the underside they are **tented** (the mask stays over each via inside the bare-copper pad area), so no solder can
come through and lift the board off its thermal pad. Plugged vias (a paid JLC option) are not needed.

### 4.2 Every pin, what it is connected to, and the source

| Pin | Name [DS table 5-1] | Connected to (net) | Source of the connection |
|---|---|---|---|
| 1 | DVDD (1.5 V regulator) | C19 1 uF 6.3 V X7R 0402 to ground | DS 5-1: 1 uF X5R/X7R 6.3 V or more |
| 2 | DGND | GND | DS; R10 3.4 (one ground net) |
| 3 | FB_BK (buck output, the chip's own supply) | DRV_BUCK: R13 and C20, C21 (2 x 10 uF 25 V X7R 1206) | DS 5-1, R10 3.3 (22 uF 10 V or 2 x 10 uF 25 V) |
| 4 | GND_BK | GND | DS |
| 5 | SW_BK | DRV_BUCK_SW: R13 22 Ohm 1 % high-power 1206 to FB_BK (no inductor footprint: change C15 in section 1) | DEF 5.3, R10 3.3 (TI EVM fitting), brief 10.8 |
| 6, 7 | CPL, CPH | C22 47 nF 50 V X7R 0402 between them, straight in front of the two pins | DS 5-1 (47 nF, rated twice VM) |
| 8 | CP | C23 1 uF 50 V X7R 0805 to VM | DS 5-1 (1 uF 16 V or more, to VM) |
| 9, 10, 11 | VM | VM: C15 100 nF 50 V 0402 at the pins (its ground pad faces pin 12), C16 + C17 bulk | DS 5-1 |
| 12, 15, 18 | PGND | GND: each joined by a 0.3 mm stub to the thermal pad and its 16 vias (as pins 2, 4, 26, 32, 33); the VM capacitors' ground next to pin 12 | DS; R10 3.4 |
| 13, 14 | OUTA | MOT_U (J1 pole 1, P1) | DS |
| 16, 17 | OUTB | MOT_V (J1 pole 2, P2) | DS |
| 19, 20 | OUTC | MOT_W (J1 pole 3, P3) | DS |
| 21 | DRVOFF (high = coast) | R14 10 k to +3V3_SW; R15 1 k from HALL | DS 5-1; DEF 5.3 with change C5 |
| 22-25 | NC ("open") | open | DS 5-1; R10 T2 |
| 26 | AGND | GND | DS |
| 27 | AVDD (3.3 V, 20 mA out) | C24 1 uF 6.3 V X7R 0402 (its ground pad faces pin 26); R16, R21, R22, Q1/Q2 gates | DS 5-1 |
| 28 | SPEED/WAKE | R18 10 k from SPEED (cable pin 5), R19 100 k to ground; JP1 to ground (open) | DEF 5.3; R10 3.2 |
| 29 | FG (open drain) | FG_NFAULT, R20 10 k to +3V3_SW, cable pin 6 | DS 5-1 (pull-up 1.8 to 5 V); DEF 5.3; R10 T11 |
| 30 | SDA | DRV_SDA: R21 4.7 k to AVDD, Q1 to the bus | DEF 5.3 |
| 31 | SCL | DRV_SCL: R22 4.7 k to AVDD, Q2 to the bus | DEF 5.3 |
| 32 | EXT_WD | GND | DEF 5.3, R10 3.2 (watchdog unused, T20) |
| 33 | EXT_CLK | GND | DEF 5.3, R10 3.2 |
| 34 | DIR | R16 10 k to AVDD | DS 5-1 ("connect to AVDD via 10 k if not used") |
| 35 | BRAKE (high = brake) | R17 10 k to ground | DS 5-1 ("connect to PGND via 10 k if not used") |
| 36, 37, 39 | NC | open, never grounded | DS 5-1; R10 T2 |
| 38 | SOX | test pad TP14 only | DS 5-1; R10 |
| 40 | nFAULT (open drain) | FG_NFAULT (joined to FG), test pad | DEF 5.3, R10 4.7 |
| 41 | thermal pad | GND, soldered, 16 vias | DS ("must be connected to ground") |

Confirmed by this job: the pin table (DS table 5-1 and figure 5-1, read directly), the land pattern and stencil (DS
pages 165 to 167), the recommended parts on DVDD, AVDD, CP, CPH/CPL, VM, DIR and BRAKE (table 5-1 text). From R10
(which read the same datasheet and TI's EVM guide), not re-read here: the buck's three modes and table 7-1, the
logic thresholds, the I2C address 0x01 and frame, the electrical limits.

### 4.3 For the founder: check these against the datasheet PDF on ti.com before ordering (about 30 minutes)

| Pin or item | What the board does | Where to look in SLLSFI0C | If it differs |
|---|---|---|---|
| Revision | Built from rev. C (June 2023) | ti.com MCF8316A product page, the datasheet's front page | Tell the board designer |
| Pin 1 position and numbering | Pin 1 at the top of a LONG side; 1-12, 13-20, 21-32, 33-40 | Figure 5-1 (page 3) | Stop: do not order |
| Land pattern | Lands 0.6 x 0.25, rows 4.8 / 6.8, pad 3.7 x 5.7 | "RGF0040E" example board layout (page 166) | Stop |
| 9-11 VM, 12/15/18 PGND, 13-14/16-17/19-20 outputs | As 4.2 | Table 5-1 | Stop |
| 3 FB_BK, 5 SW_BK and the buck | 22 Ohm resistor mode, factory setting 5.0 V | Section 7.3.3 and table 7-1 (buck options) | Inductor mode would need a 47 uH part and a board change (no footprint: change C15 in section 1) |
| 21 DRVOFF | High = coast; pulled up, pulled low by the Hall line | Table 5-1; section 6.5 (any internal pull-down) | None for the board |
| 28 SPEED/WAKE | PWM in, 100 k to ground | Table 5-1; 7.3.8 (speed input modes) | None |
| 29 FG, 40 nFAULT | Joined, one 10 k pull-up to 3.3 V | Table 5-1 (open drain, 1.8-5 V pull-up) | None |
| 34 DIR, 35 BRAKE | 10 k to AVDD / 10 k to ground | Table 5-1 | None |
| 22-25, 36, 37, 39 | Open | Table 5-1 ("No connection, open") | Leave open in any case |
| I2C address | 0x01 | Section 7.6.2 | Firmware only |
| Thermal pad | Ground, 16 vias | Table 5-1 last row; package notes 4-5 | None |

---

## 5. Calculations (summary; full output `reports/calcs.txt`, all estimates)

| Item | Result |
|---|---|
| 9 V rail | 9.00 V nominal, 8.71 to 9.29 V over tolerances; the low corner keeps 26 % of the 30 % speed headroom (est.) |
| Battery current and step-up points | Low 0.67 A, Medium 1.01 to 1.25 A, High 2.00 A (DEF 5.7); duty 0.64 to 0.73; ripple 1.2 to 1.4 A p-p; highest normal peak 2.85 A |
| Step-up current limit | 4.44 A typ, 2.94 A min (R2 90.9 k, -Q1 grade); commercial grade 196 k |
| eFuse | 0.82 to 1.01 A at 9 V; the largest pack current it allows: 2.6 A at 4.1 V, 2.9 A at 3.7 V, 3.2 A at 3.3 V (est. efficiency 0.86) |
| Loop | Crossover 8 to 11 kHz, RHPZ 58 to 300 kHz; output ripple 16 to 51 mV |
| Driver loss | 0.28 / 0.34 / 0.44 W at Low / Medium / High (motor phase current 0.66 / 0.83 / 1.05 A rms, est.; DEF 5.7: 0.26 / 0.35 / 0.54) plus 0.11 W in R13; R10's pessimistic bound 1.5 W |
| Driver junction | Hat 97 C: about 102 C at High (115 C with R10's 1.5 W); hat 115 C: 120 C (133 C); rating 150 C, warning 160 C |
| Heat on the board | 0.66 W Low, 0.91 W Medium, 1.46 W High (C13) |
| Copper | VBAT_SW 2.6 A: 1.1 mm outer for 10 K rise; phases 2.1 A rms (R10 bound): 0.84 mm; 9 V/VM 1.0 A: 0.30 mm |
| I2C | Cable side 458 ns rise (4.7 k, 115 pF), driver side 60 ns; limit 1,000 ns at 100 kHz |
| Temperature inputs | 0.78 V at 100 C, about 100 LSB/K; open probe reads 3.3 V |
| Interlock | Cartridge in: DRVOFF 0.3 V (< 0.83 V low threshold [DS via R10]); out: 3.3 V (> 2.15 V); Hall load 0.63 mA |

---

## 6. Connectors: pin-out against the mating part and cable

| Ref | Pins (this board) | Mating part and cable | Source of the pin order |
|---|---|---|---|
| J1 motor (WAGO 2060-453) | 1 MOT_U, 2 MOT_V, 3 MOT_W | The motor's own three 22 AWG leads, stripped 8 mm (24-18 AWG accepted) | Any order; swapping two leads reverses the wheel (the firmware also sets the direction) [DEF 5.5] |
| J2 supply (2060-452) | 1 VBAT_SW (+), 2 GND (-) | Red and black 22 AWG silicone, 140 mm, red to pole 1 at both ends (E1-J3 pole 1 +) | DEF 5.5 with C14; head board E1-J3 |
| J3 thermostat (2060-452) | 1 TSTAT_OUT, 2 VM | The thermostat's two leads | Either way round [DEF 5.5] |
| J4 head cable (53261-0671) | 1 +3V3_SW, 2 GND, 3 SDA, 4 SCL, 5 SPEED, 6 FG_NFAULT | Molex 15134-series 6-way cable, 100 mm, to E1-J5 (53398-0671 vertical, head board) | DEF 5.5; the head board's generator uses the same order (checked: `head_board/make_schematic.py`, J5 pins 1-6). **Valid for a cable wired pin 1 to pin 1** |
| J5 drum cable (53261-0571) | 1 +3V3_SW, 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK | 5-way cable, 100 mm, to the Hall board E3-J1 | DEF 5.5. Pin 1 to pin 1 |
| J6 exhaust (53261-0271) | 1 T_EXH, 2 GND | 2-way cable, **150 mm** (C12), to the probe board M-E04 | DEF 5.5 |

**The bought cables decide the pin order** [DEF 5.5]: gate G4 beeps each cable. If a 6- or 5-way cable joins pin 1 to
pin N, the boards must not be ordered as they are (tell the board designer: the fix is to reverse the order on one
board's socket in the generator). What a reversed head cable would do: the fan board's +3V3_SW would come from the
head's FG input (nothing works) and the head's SPEED output would drive straight into ground; the head board's
470 Ohm series resistor limits that to 7 mA (no damage). A reversed 2-way cable only swaps the NTC and its ground:
the reading is wrong, nothing is damaged.

---

## 7. Temperatures and ratings, part by part

Board on induction: 89 to 93 C central, 94 to 97 C pessimistic (DEF 5.8, +up to 3.5 K by C13); the firmware stops the
fan at 105 C for 30 s or 110 C at once on RT1 (DEF 5.11); the task allows for 115 C before it acts. On gas after a
stop the board soaks above every rating until the lid is lifted (DEF 5.8): that is a stated limit of P1, not a design
case.

| Part | Rating | Estimated temperature at a 97 C hat / at 115 C | Margin at 115 C |
|---|---|---|---|
| U1 MCF8316A | TJ 150 C, TA 125 C [DS] | junction 102 / 120 C at High (115 / 133 C with R10's 1.5 W) | 17 to 30 K |
| U2 TPS61088-Q1 | TJ 150 C, TA 125 C (grade 1) | 108 / 126 C at High | 24 K |
| U3 TPS259621 | TJ 125 C [R1] | board + 2 K: 99 / 117 C | 8 K (the eFuse is the tightest chip; its loss is 0.05 W) |
| U4 INA219, U5/U6 ADS1115 | -40 to 125 C [R8] | board: 97 / 115 C | 10 K |
| Q1-Q3 2N7002 | TJ 150 C | board | 35 K |
| L1 MWSA0603S | 125 C incl. self-heating | 105 / 123 C at High | 2 K at High (the hat rule stops the fan before 115 C is reached at High) |
| R13 22 Ohm 1206 HP | 155 C film; 0.5-0.75 W | board + about 15 K | 31 to 47 % of its derated rating |
| Other resistors | thick film -55 to 155 C | board | 40 K |
| Capacitors | X7R -55 to 125 C (C8 C0G 125 C) | board | 10 K |
| RT1 NCP15XH103F03RC | -40 to 125 C | board | 10 K |
| J1-J3 WAGO 2060 | -60 to 105 C [R8] | board | **-10 K at 115 C; 8 K at 97 C** |
| J4-J6 PicoBlade 53261 | -40 to 105 C (Molex; some distributors list 85 C) [R8] | board | **-10 K at 115 C; 8 K at 97 C** |
| PCB FR-4 TG170 | TG 170 C | board | 55 K |

The connectors are the parts nearest their limit: rated 105 C, they would exceed it at a 115 C board. In normal use
(97 C) they keep 8 K; the hat rule stops the fan at 105 C on RT1, which reads 2 to 6 K above the hat [DEF 5.8], so
the board stays under 105 C except in the gas soak that DEF 5.8 already names. No 125 C push-in terminal or 1.25 mm
socket with ready-made cables was found in R8. For the lead (issues).

---

## 8. Copper widths and layers

Stack: F.Cu (power, parts), In1.Cu solid ground, In2.Cu power and signal with ground fill, B.Cu ground (the bare pad
area r 4 to 14.5) and signal in the ring. IPC-2221 (calcs 8):

| Path | Current | Drawn |
|---|---|---|
| J2 to C1/C2/L1/U2 VIN (VBAT_SW) and GND return | 2.0 A normal, 2.9 A at the eFuse ceiling | top pour 2.5 mm or more + In1 ground |
| L1 to U2 SW (SW_STEPUP) | 2.3 A rms | top copper 2.0 mm, as short as the parts allow |
| +9V, 9V_FUSED, TSTAT_OUT, VM | 0.65 A normal, 1.01 A max | All drawn by script (run 3): +9V 0.8 mm on F.Cu along the step-up's output capacitors, then In2 1.0 mm (about 30 mm) down the left edge to the eFuse; 9V_FUSED 0.6 mm on B.Cu (7 mm) to the shunt; TSTAT_OUT In2 0.8 / 1.0 mm (14 mm) to the thermostat terminal; VM In2 1.0 mm (about 28 mm) from the thermostat terminal over U1 to its right-hand side, 0.3 to 0.5 mm F.Cu in the last 5 mm at the chip. IPC-2221 (est.): outer 0.6 mm about 1 K at 0.65 A; internal 1.0 mm about 8 K at 0.65 A and 20 K at the eFuse's 1.0 A; internal 0.8 mm about 11 K (4 mm long). Conservative: the ground planes 0.2 mm away spread the heat |
| MOT_U, MOT_V, MOT_W | 1.05 A rms est., 2.1 A R10 bound | MOT_W 0.8 mm top; MOT_U and MOT_V one via each at the chip, In2 1.0 mm (12 to 13 mm), two vias each between J1's pads, then 1.0 mm top. IPC-2221's internal chart gives about 23 K at 1.05 A for the In2 runs (conservative; estimate) |
| Signals | under 20 mA | 0.2 mm |

---

## 9. Protections (DEF 5.10), traced to the parts of this board

| Event | On this board | Parts |
|---|---|---|
| Cartridge out or turned | DRVOFF high (coast) and eFuse EN low (no VM, no 9 V on P4) | R14, R15, Q3, R8/R9, U3; J5 pin 3 |
| Cartridge locked | HALL low: read as "in" by U6 AIN1 (the ring blinks: firmware) | U6 |
| Wheel stalled | Driver's lock detection and current limit; eFuse at 0.82-1.01 A | U1, U3 |
| Driver fault | FG_NFAULT held low; registers read after a stop | U1 pin 40, R20, J4 pin 6 |
| Motor lead shorted | Driver's over-current protection; behind it the eFuse; then the head's 5 A fuses | U1, U3 |
| Thermostat open | VM = 0 while U4 still reads 9 V: "thermostat open" | J3, U4, U6 AIN2 (R28/R29) |
| Head cable unplugged | SPEED/WAKE held low by R19: the driver does not start; +3V3_SW gone | R19 |
| Drum cable unplugged | HALL pulled high by R11: both interlock paths off; "no cartridge" | R11 |
| A supply wire out | No 9 V; U4 reads 0 V with FAN_EN on (firmware) | U4 |
| A probe unplugged | Reads about 3.3 V: "probe open" | R23-R27 |
| Fan board too hot | RT1 read by U6 AIN0 (firmware rules); thermostat at 130 C | RT1, J3 |
| Battery current over 2.0 A | eFuse ceiling (2.6 to 3.4 A at the pack); step-up limit 4.4 A typ peak | U3, U2 R2 |
| Controller erased or hung | SPEED pulled low by R19 (no PWM, no wake); a pin stuck high runs to MAX_SPEED: firmware sets MAX_SPEED just above High [R10 T15] | R18, R19 |
| VM surge when the wheel is slowed | Firmware: anti-voltage-surge on, coast stop [R10 T17]; a TVS can be soldered across P4/P5 (C10) | none fitted |
| Fall-back controller fitted | Its supply on P4 = VM: cut by the Hall veto; JP1 holds the driver off | P1-P6, JP1 |

---

## 10. What the firmware job needs from this board

| Item | Value |
|---|---|
| I2C chips on this board | INA219 0x40 (CAL 0xA000, 50 uA/bit, 20 mOhm shunt); ADS1115 0x48 and 0x49; MCF8316A 0x01 behind its isolator (only while the motor stands still) |
| ADS1115 channels | U5 0x48: AIN0 exhaust, AIN1 intake, AIN2 deck, AIN3 test probe (TP18). U6 0x49: AIN0 fan board (RT1), AIN1 Hall level (low = cartridge in), AIN2 VM x 33/133, AIN3 +3V3_SW / 2 |
| NTC conversion | V = 3.3 x R / (R + 3300); R = 10 k exp(3380 (1/T - 1/298.15)) (B 3380 for RT1; the probe boards' NTC per their own note) |
| Head cable pins | 1 +3V3_SW, 2 GND, 3 SDA, 4 SCL, 5 SPEED (PWM about 5 kHz into SPEED/WAKE), 6 FG_NFAULT (pulses: speed; low steady more than 50 ms: fault) |
| Driver set-up | DIR pin high (10 k to AVDD): direction from the register; BRAKE pin low; EXT_WD, EXT_CLK grounded; buck as delivered (5.0 V, resistor mode); never burn the EEPROM, never set the self-test bit (DEF 5.11 item 2) |
| Fall-back controller | `esc on` sends a servo pulse on SPEED; JP1 must be bridged on the board |

---

## 11. Layout

Made entirely by script: `build_board.py place` (outline from `build_board.outline_path()`, parts from
`placement.py`: fixed positions for the connectors, holes, chips and the driver's and step-up's own capacitors; the
small parts packed by a search inside named regions, kept off the scripted copper by keep-out boxes), `build_board.py route` (`fb_route.py`), `build_board.py finish`
(`fb_finish.py`, silkscreen). Picture of what plugs in where: `reports/fan_board_labelled.png`; placement:
`reports/placement.png`; copper: `reports/copper.png`.

**Board**: round 50.0 mm, 1.0 mm, 4 layers, outline as section 2 (one inner slot, three edge notches N2, N3, N4).

**Faces**:
- Top: the six connectors; U1 (driver, (-0.9, -2.4), turned 180 deg so its three outputs face J1) with its own
  capacitors laid out after TI's layout example [DS figure 10-1]: the small ones (0402) straight in front of their
  pins (C15 at pins 11/12, C22 at pins 6/7, C24 at pins 26/27), the larger ones one step out (C23 CP, C16 VM bulk,
  R13 and C20 for the buck, C19 DVDD round the corner); U2 (step-up) with L1, C1 to C12 (back-left; C3 and C6 above
  the chip because L1's body overhangs the strip beside its right-hand pins); U3 (eFuse, front-left, next to J3 which
  it feeds); JP1; RT1 (the board's own probe, beside U1); the 0402 resistors of the step-up, the driver's pins and
  the speed input.
- Underside (all 1.75 mm or lower, on the ring r 15.5 to 24.3 only): R12 shunt and NT1/NT2, U4 INA219, U6 ADS1115
  with its dividers and filters, the step-up's R2 to R5, C7, C8 (below its left-hand pins), Q1 to Q3, R7 to R11,
  R21, R22, C13, C14, C17, C21, C31 to C34; the fall-back pads P1 to P6 and a few test pads.
- Top, behind J1 (run 6): U5 (the probe ADC) with R23 to R26 and C26 to C30 (the underside below the step-up was
  needed for the step-up's own parts).
- Underside r 4.0 to 14.5: bare ground copper (no solder mask) for the thermal pad; no track of any other net
  (a rule area forbids it); the vias in it are tented.

**Layers**:
- F.Cu: parts, the scripted power copper, signals, ground pour.
- In1.Cu: solid ground plane (nothing else).
- In2.Cu: the scripted current paths (MOT_U, MOT_V, VM, +9V, TSTAT_OUT, 1.0 mm), signals placed by the router,
  ground pour.
- B.Cu: ground pour (the bare ring), 9V_FUSED (0.6 mm), the underside parts' signals.

**Current paths drawn by script first** (`fb_route.power_copper` and `fb_local.py`, all locked; checked by DRC on
their own before the router runs):
- MOT_W: F.Cu 0.8 mm from U1's pins 19/20 up to y 3.2 and across to J1 pole 3. MOT_V, MOT_U: 0.5 mm stubs, one via
  each (y 2.3), In2 1.0 mm for about 12 mm, two vias each between J1's pads, F.Cu 1.0 mm to poles 2 and 1.
- VBAT_SW: F.Cu 2.0 mm from J2 pole 1's long pad to L1 pin 1, under a VBAT_SW pour; 0.3 mm from L1 to U2's VIN pin
  through C3.
- SW_STEPUP: U2's four SW pins joined, 1.0 then 1.6 mm to L1 pin 2, under a pour (loop about 4 mm).
- +9V: a 0.8 mm bar across U2's VOUT pins to C12, C9, C11, C10; from C10 two vias to In2 1.0 mm down the left edge
  to a via at U3 pin 4 (IN).
- 9V_FUSED: U3 pin 5 (OUT), via, B.Cu 0.6 mm to the shunt R12 and the net tie NT1.
- TSTAT_OUT: R12 pad 2 and NT2, via, In2 0.8 / 1.0 mm under U3, via, J3 pole 1's front pad.
- VM: J3 pole 2, two vias, In2 1.0 mm to the left of U1, over U1's top between its pad vias and the phase vias, down
  its right side to two vias; F.Cu 0.3 to 0.5 mm from there to C23, C16, C15 and the bar on pins 9 to 11.
- U1's small nets: CP, CPH, CPL straight to C23 / C22; BUCK_SW (0.25 mm) and BUCK (0.4 mm, "as wide as possible"
  [DS 10.1]) in two lanes to R13 and C20, with pin 4 (ground) between them at the chip; DVDD round the corner to C19;
  AVDD and AGND straight to C24.
- Ground: 3 vias in U2's thermal pad; U1's eight ground lands joined to its thermal pad (16 vias in the pad, part
  of the footprint); then one via beside every other ground pad (`fanout_planes`, clear of the In2 paths) so that
  each reaches In1 directly.

**Then** Freerouting (F.Cu, In2.Cu, B.Cu; ground and the scripted copper fixed), the grid router `fb_maze.py` for
what Freerouting left, ground pours on all four layers, stitching vias on a 2.2 mm grid, and the B.Mask openings of
the bare ring (strips round every via, pad and track of another net).

**Result** (main board `P1_M-E02_fan-board.kicad_pcb`, from `route/final6k2.kicad_pcb` after six routing runs, grid-router
passes and six sets of hand patches, `reports/routing_log.txt`): 1,078 track pieces (F.Cu 595 mm, In2.Cu 622 mm, B.Cu 360 mm,
In1.Cu 7 mm: In1 is the ground plane), 196 vias (0.3 / 0.6 mm) plus U1's 16 pad vias, 0 unconnected, 0 copper findings.

**Heat path**: U1's thermal pad (3.7 x 5.7) with 16 vias of 0.3 mm to In1, In2 and the bare B.Cu ring; the ring
(r 4 to 14.5, about 590 mm2 of bare copper) lies on the 0.5 mm gap pad on the hat's boss (dia 30). U2's pad has 3
vias. Every ground pad has its own via; the stitching vias tie the four ground layers together.

**Test pads** (1.5 mm round; top: TP1 VBAT, TP2 9V, TP4 VM, TP5 GND, TP7 3V3, TP8 AVDD, TP11 FG, TP13 DRVOFF, TP14 SOX,
TP15 EFEN, TP16 HALL, TP17 BUCK, TP18 TEST; underside: TP3 9VF, TP6 GND, TP9 SDA, TP10 SCL, TP12 SPD). Most have their
name printed within 4 mm; **AVDD (TP8), SDA (TP9), DRVOFF (TP13), SOX (TP14) and HALL (TP16) have no printed name**
(no free spot within 4 mm; a name further away would point at the wrong pad): find them with
`reports/fan_board_labelled.png` or the README's table.

**Silkscreen** (`fb_finish.py`, `fb_silk.py`; every label at its spot or the nearest free one within 4 mm, `reports/silk_log.txt`):
J1, J2 with SUPPLY and + / -, J3, J4 HEAD, J5 DRUM, J6, each PicoBlade's pin 1 as "1" and J1's pole 1 as "1", JP1 "ESC",
the fall-back pads U V W VM G SPD and "ESC PADS" (underside), most test-pad names; underside "M-E02 rev 1" and
"2026-11-28". Text 1.0 mm high, 0.15 mm line. The connector names are short (J1, J3, J6) because the longer names
found no room near their parts; the parts' references are hidden. The silk outlines of J2, L1, U1 and U5 were moved to
the fabrication layer (they crossed pads or other silk); DRC therefore sees these four footprints differ from the
library ("lib_footprint_mismatch"), which is set to "ignore" in the project as on the head board: nothing else differs.

## 12. Checks before release (28 November, all on the main board)

| Check | Tool | Result |
|---|---|---|
| Schematic rule check (ERC), all severities | kicad-cli, `reports/erc.json` | 0 findings |
| Net by net: 51 intended nets against the exported netlist; 128 chip and connector pins against an independent pin table | `check_netlist.py`, `reports/netlist_check.txt` | 0 differences |
| Board rule check (DRC) with schematic parity, JLC 4-layer rules | kicad-cli, `reports/drc_final.json` | 0 errors, 0 unconnected, 0 parity differences (4 lib_footprint_mismatch warnings, see 11, then set to ignore) |
| Heights, keep-outs, cable bands, thermostat lane | `check_layout.py`, `reports/layout_check.txt` | PASS (test pads are judged by their copper, not their courtyard margin: TP3's copper ends at r 24.10, the pilaster sponge starts at r 24.2) |
| Cable pin order against the mating boards | read from all four board files | J4 = head E1-J5 pin for pin (+3V3_SW, GND, SDA, SCL, SPEED, FG); J5 = hall E3-J1 pin for pin (+3V3_SW, GND, HALL, T_INTAKE, T_DECK); J6 pin 1 T_EXH, pin 2 GND to the probe board's T_SENSE / T_RETURN. **Cables must be wired pin 1 to pin 1** |
| Release script with its checklist (TOOLING 9) | `../tools/jlc/jlc_fab.py --layers 4 --allow-bottom`, `reports/fab_report.md` | 43 PASS, 3 WARN, 0 FAIL |

Release fix: the drill and placement origin is the outline box's real bottom-left corner, x -24.843 (notch N4 cuts the
circle's leftmost point away), not x -25; the STEP and the placement file use it.

The three WARNs are closed only by the person who orders (gate G4), in JLC's web pages:
1. All 81 LCSC numbers (39 lines) are UNCONFIRMED: open each on jlcpcb.com/parts (section 13a).
2. J4, J5, J6: their footprint origin is not their pad centre (0.6 mm off, by design of the PicoBlade footprint); in JLC's
   placement preview each socket's body must sit on its pads with the mouth at the board's edge side named in 2.1.
3. Orientation of the 16 parts with a pin 1 or polarity (Q1 270, Q2 180, Q3 180, U4 0, U6 270, J1 270, J2 90, J3 90,
   J4 0, J5 0, J6 270, RT1 0, U1 180, U2 180, U3 90, U5 0 degrees in the placement file): in JLC's preview each pin-1
   dot must be on the pad marked "1" in `reports/fan_board_labelled.png`; for U1 that is the top of a long side as
   section 4.1 says. Fix with the JLC_Rotation field and re-run the release, never by editing the CSV.

---

## 13. Bought parts this board needs (not on the JLCPCB order)

Numbers are the design definition's [DEF 2.4]; every listing, price and temperature rating is UNCONFIRMED until the
founder opens it.

| Part | Into | Count per lid | Note |
|---|---|---|---|
| BP-54 PicoBlade ready-made cable, 6 circuits, 100 mm, plug at both ends | J4 HEAD, to the head board's J5 | 1 | Pin 1 to pin 1 (Molex 15134 series cables are wired straight through: check on the drawing, 6.1) |
| BP-54 PicoBlade cable, 5 circuits, 100 mm | J5 DRUM, from the Hall board M-E03 | 1 | Wires drop through notch N3 |
| BP-54 PicoBlade cable, 2 circuits, **150 mm** (the definition says 100) | J6 EXH, from the exhaust probe | 1 | Change C12: J6 now sits at the board's left edge, 30 to 40 mm further round than the definition's J6, so 100 mm leaves too little slack (estimate) |
| BP-55 silicone wire 22 AWG, red and black, 140 mm each | J2 SUPPLY | 1 each | Red into the "+" pole (pole 1), black into "-" (change C14) |
| BP-12 KSD9700 thermostat 130 C, metal can 20 x 7.4 x 3.6 | J3 THERMOSTAT | 1 | Either lead into either pole; its leads come up through the slot's outer end |
| The motor's own three leads (BP-50 Flash 2004) | J1 MOTOR | 1 motor | Cut to length, strip 8 mm; any order (two swapped = reverse) |
| BP-30 thermal gap pad 0.5 mm, disc diameter 30 with holes for the centre relief | Between the board's bare-copper ring (r 4 to 14.5, underside) and the hat boss | 1 | The ring is solder-mask free copper (ground), so the pad must be electrically insulating (it is, by its listing) |
| BP-16 to BP-19 M3 x 5 button head + ISO 7089 washer (outer diameter 7) | H1 to H3 into the hat posts | 3 | Washer covers the 6.2 mm copper ring; nothing else within r 3.5 of a hole centre on the top face |
| BP-42 silicone sponge 3.2 mm, four pads | Between the board's rim and the four pilasters | 4 | The underside is kept free of parts over the pilasters |
| Only if the fall-back is used: a model-shop brushless speed controller for 2S (7.4 to 9 V), about 10 A, with servo input | P1 to P6, soldered | 1 | Plus a solder bridge on JP1 "ESC ONLY" (holds U1 off). Not in the normal build (D-22) |
| Only if bench tests show VM spikes: SMAJ12A (12 V, 400 W) TVS | Soldered across P4 (+) and P5 (-), stripe to P4 | 1 | Change C10 |

### 13a. LCSC numbers: what to check first on jlcpcb.com/parts

**Every** LCSC number on this board is unconfirmed (each symbol's LCSC_Status field says where it came from: a web
search on 28 November 2026, research R1/R8/R10, or memory). None of the stock figures or prices has been checked.
The numbers below are of LOW confidence (written from the maker's numbering pattern, not seen anywhere): search the
MPN and put the number found into `make_schematic.py` (tables RES and RES4), then re-run the release.

| Refs | Value, size | MPN to search (UNI-ROYAL, 1 %) | Number written (LOW) |
|---|---|---|---|
| R1 | 301 k 0402 | 0402WGF3013TCE | C25772 |
| R2 | 90.9 k 0402 (step-up current limit: must be exactly this value, 1 %) | 0402WGF9092TCE | C25785 |
| C7 | 22 nF 16 V X7R 0402 (step-up compensation) | CL05B223KO5NNNC (Samsung) | C1532 |
| C8 | 100 pF 50 V C0G 0402 (step-up compensation) | CL05C101JB5NNNC (Samsung) | C1546 |
| R3 | 200 k 0402 (9 V divider, top) | 0402WGF2003TCE | C25764 |
| R4 | 30.9 k 0402 (9 V divider, bottom) | 0402WGF3092TCE | C25771 |
| R23 to R27 | 3.3 k 0402 (probe pull-ups) | 0402WGF3301TCE | C25890 |
| R29 | 33 k 0402 (VM divider) | 0402WGF3302TCE | C25779 |
| C6 | 22 nF 16 V X7R 0402 (soft start) | CL05B223KO5NNNC (Samsung) | C1532 |

Numbers SEEN in a web search on 28 November 2026 (the listing exists; stock and price still to be checked):
C15 C307331 (Samsung CL05B104KB54PNC, 0402 100 nF 50 V X7R), C22 C307339 (Samsung CL05B473KB5VPNC, 0402 47 nF 50 V
X7R), C19 and C24 C88945 (Murata GRM155R70J105KA12D, 0402 1 uF 6.3 V X7R). C3 is the basic 0402 100 nF 16 V X7R
C1525 (recalled; it also showed in that search).

Stock risks (from the research snapshots, UNCONFIRMED): U2 TPS61088QRHLRQ1 (about 10 seen; second choice the
commercial TPS61088RHLR C87357 **with R2 = 196 k**); J2/J3 WAGO 2060-452 (about 150 seen); U1 MCF8316A1VRGFR (check
that the number shows the "A1" part in the 40-pin RGF package, not the MCF8316C or a DRV8316).
