# Board interfaces: what the boards need from the CAD, and where they differ from INTERFACES.md

This file answers `proto/cad/p1/INTERFACES.md` (revision 1, 24 November 2026) from the board side. Each board
job writes its own section; a section never edits another. Numbers are mm in the CAD frame of INTERFACES.md
(r from the lid's axis, z up, angles counter-clockwise from +x seen from above, +y = back of the lid).

---

## B-0 resolved (fan board M-E02, 28 November 2026; brief 10.10 item 1) - the CAD job models exactly this

**Ruling: no socket is left under the fan board.** A side-entry PicoBlade mates square to its own row, so no 5- or
6-way socket can mate along the rim on the underside, and no radial placing fits the neck (radial row 11.4 / 12.7 mm
against 8.8 mm of room). The sockets were moved to the board's **top face** (first preference of 10.10: same board,
turned and moved; the "other face" here is the top, with the wires passing through notches, not the lead slot). The
test-probe socket J7 is deleted. **The ring under the fan board carries no socket and no plug**; it carries only flat
small parts (1.75 mm or less) outside the cable bands below.

Frame: CAD frame of INTERFACES.md (mm; origin on the lid's axis; +y = back; seen from above). Board top face is up.
Source: the routed board `fan_board/P1_M-E02_fan-board.kicad_pcb` (KiCad (50 + x, 50 - y)), pad centres read from it.

| Socket | Part | Face | Body (x / y) | Mouth or wire entry | Pin 1 (pad centre) | Other pins | Wires go |
|---|---|---|---|---|---|---|---|
| J4 head cable, 6-way | Molex PicoBlade 53261-0671 (side entry) | top | x -2.58 to 10.17, y -16.35 to -11.95 (footprint body with fixing nails) | mouth at y -16.2 facing -y, centred x 3.8 | **(0.67, -11.20)** | pins 2-6 at +1.25 mm steps in +x (pin 6 at x 6.92) | plug y -16.2 to -20.6; wires rise from y about -22.6 into the head's front kidney slot |
| J5 drum cable, 5-way | Molex PicoBlade 53261-0571 | top | x 9.55 to 21.05, y -9.85 to -5.45 (body with nails) | mouth at y -9.7 facing -y, centred x 15.3 | **(12.80, -4.70)** | pins 2-5 at +1.25 mm in +x (pin 5 at x 17.80) | plug y -9.7 to -14.1; wires turn down through notch N3 (x 11.4 to 19.2, y -15.4 to the edge) to the hat flange, then to the neck's cable hole at 285.8 deg |
| J6 exhaust probe, 2-way | Molex PicoBlade 53261-0271 | top | x -18.85 to -14.45, y -3.88 to 3.88 (body with nails) | mouth at x -18.70 facing -x, centred y 0 | **(-13.70, +0.62)** | pin 2 at (-13.70, -0.62) | plug x -18.7 to -23.1; wires turn down through notch N4 (x -24.0 to the edge, y -2.8 to 2.8); under the board from 180 deg clockwise past the 255 deg post (2.75 mm gap to the hat's boss) to the cable hole at 285.8 deg; path about 99 mm: **150 mm 2-way cable** |
| J7 test probe | - | - | **deleted** | - | - | - | input ends on test pad TP18 "TEST" (top) |
| J1 motor U V W | WAGO 2060-453 (3-pole SMD push-in) | top | x 4.4 to 16.3, y 3.8 to 16.9 | wire entries at y 3.8 facing -y, over the lead slot | **pole 1 = U at x 14.35** (pads (14.35, 15.60) and (14.35, 6.35)) | pole 2 = V at x 10.35, pole 3 = W at x 6.35 | motor leads rise through the lead slot (x 8 to 17, y -2.4 to 2.8) and turn 90 deg towards +y into the entries |
| J2 supply in | WAGO 2060-452 (2-pole) | top | x -4.05 to 3.85, y 5.4 to 18.5 | entries at y 18.5 facing +y | **pole 1 = + (red) at x -2.10** (pads (-2.10, 15.95) and (-2.10, 6.70)) | pole 2 = - (black) at x 1.90 | straight down from the head's back kidney slot; no corridor |
| J3 thermostat | WAGO 2060-452 (2-pole) | top | x -14.7 to -6.8, y -16.6 to -3.4 | entries at y -3.4 facing +y | pole 1 at x -12.75 (pads (-12.75, -5.95) and (-12.75, -15.20)); not polarised | pole 2 at x -8.75 | leads rise through the slot's outer end (x 15.5 to 17), cross the top face along y -1 to -3 (over parts 1.8 mm or less), about 30 mm on the board + 25 mm spare |

Fixed features the sockets rely on: holes 3 x 3.4 mm at r 21, 15/135/255 deg; lead slot x 8 to 17, y -2.4 to 2.8;
notch N2 (chord at r 23.5, 231 to 239 deg, now spare); new notches N3 and N4 above.

Heights: top face: WAGO 4.50 above the board; PicoBlade 3.40, with plug 3.6 (est.); nothing on the top face is taller
than 4.50. Underside: small parts 1.75 or less (tallest C17, C21 1.60), none in the cable bands **r 15 to 18 from 176 to
292 deg (exhaust cable) and r 17 to 26 from 280 to 302 deg (drum cable)**, none within the thermostat (44 to 106 deg),
the posts or the pilasters; bare copper ring r 4 to 14.5 (vias in it tented).

Mating and reach (10.10 conditions): each plug mates horizontally on the top face with the board held above the neck:
J5 is plugged first with the board above the neck (its wires slide into the open notch N3 as the board goes down), J6
next (wires into N4), J4 last from the head side; each mouth has the 6.8 mm finger/tweezer reach in front of it
(PLUG_ZONE, `fan_board/layout_study.py`). The neck stays 56 mm and the head where it is. Full reasoning and the earlier
definition beside each line: the fan board section further down ("B-0 resolved: the sockets are now on the TOP face").
Outline note and STEP: `for_cad/P1_M-E02_fan-board_outline.txt`, `for_cad/P1_M-E02_fan-board.step` (STEP origin = CAD (-24.843, -25.000), z 0 = board underside at CAD z 30.6).

---

## Head board M-E01, revision B (27 November 2026)

Source of every number below: `proto/pcb/head_board/placement.py` and the board file
`P1_M-E01_head-board.kicad_pcb` (KiCad frame = CAD frame shifted by (41, 41)). The board's STEP model is
`proto/pcb/head_board/fab/P1_M-E01_head-board.step` once released (its origin is the KiCad frame's origin,
the bottom-left corner of the outline's box: CAD (-41, -41); its board body is the 1.51 mm dielectric only,
the real board is 1.6 mm +-10 %).

### Followed as INTERFACES.md gives them (no change)

| Item | INTERFACES | Board |
|---|---|---|
| Outline | Ø82.0 with a flat at y +40.6 | same |
| Board z (B5) | bottom face 84.0, top face 85.6 | same |
| Mounting holes | 4 × Ø3.2 at r 37, 60/120/240/300 degrees | same, plain holes; no copper within r 4.0 on the outer layers (r 2.6 on the inner layers); no part within r 4.0 (top) and r 4.5 (bottom, the shell's Ø8 posts) |
| USB-C (B7) | HRO TYPE-C-31-M-12 on the bottom at +y, centred x 0, mouth at y +41.1, centre z 82.4 | same: footprint origin (0, +37.40), mouth (body front) at y +41.10, 0.5 mm past the flat |
| Top-side parts | 1.5 mm or less | tallest top parts: the three tactile switches (1.5 mm envelope, recalled), 0805 capacitors (1.25 mm), SOT-23 (1.1 mm) |
| LEDs | centres at r 39.5, 0.8 mm or less, inside ±56 degrees of the segment centres 270, 30, 150 | 18 LEDs (0603, 0.8 mm or less) at r 39.5; offsets from each segment centre -49 (white), -41 (amber), -17 (white), +17 (white), +41 (red), +49 (white) degrees |
| Button | SW1 at the centre, top | same; the area r < 22.6 on top holds nothing else but flat test pads |
| BOOT and RESET | top side near +y | SW2 (BOOT) at (-8.6, +29.6), SW3 (RESET) at (0, +29.6) |
| Pack strip (bottom) | \|y\| < 11, x -40 to +41: only flat parts and the board thermistor | only TH1 (0603 NTC, 0.8 mm) at (-3.5, 0); vias and copper there are flat and covered by solder mask |
| Bottom parts beside the pack | 21.0 mm below the board or less; 19.0 mm over the neck-screw heads | tallest: J2 with its plug about 9.8 mm, J1 with its plug about 9.5 mm (est.), J3 with its plug about 9.8 mm, JP1 8.5 mm (+ shunt 2.5 mm), the module 3.2 mm, the inductor 3.0 mm |

### Changed by the board, with the reason (the CAD job updates these)

**HB-1. Cable header E1-J2 moved +5 mm in y (INTERFACES B6).**
- Board: J2 (JST B12B-XH-A, vertical, bottom side) pin row at **y +25.0**; pin 1 (VBAT_SW) at x +13.75, pin 12
  (+3V3_SW) at x -13.75 (2.5 mm pitch). Body (fabrication outline) **x -16.25 to +16.25, y +21.45 to +27.40**;
  its deep side (3.55 mm from the pins) faces -y. Mated from below; header 7.0 mm, header plus XHP-12 housing
  about 9.8 mm below the board.
- INTERFACES B6 asked for the body inside y +14 to +22.
- Reason: the header's pin tails stand 1.8 mm above the board's top face (3.4 mm tail through 1.6 mm, JST
  model). Inside r 22 they would sit under the Ø44 button cap, whose underside comes down to z 87.45 when the
  button is pressed (cap underside z 88.0, post gap 0.3, switch travel 0.25): tails at z 87.4 leave 0.05 mm.
  At y +25.0 every tail is at r 25 or more, under the fixed top cap (0.6 mm clearance). Second reason: J1's plug
  (HB-2) needs y +11 to +21 on that side.
- CAD change requested: the head floor's cable slot from y +13..+22 to **y +13..+28** (x -10..+10 can stay; the
  bundle is 12 loose wires). The 12-way cable slants about 12 mm in y over the 17 mm between the power board's
  plug top (z about 57.3) and the head board's plug bottom (z about 74.2). The CAD envelope of J2 in
  `puck_head.py` moves to y +21.45..+27.40.
- For an untwisted cable (both boards' pin k at the same x): the power board's E2-J1 should have **pin 1 at
  x +13.75** and its body's deep side facing **+y** (the opposite of the head's). If E2-J1 keeps pin 1 at -x,
  the founder inserts the wires so that pin k still meets pin k; the bundle then makes a half twist, which 150 mm
  of loose wire allows. The rule that matters is unchanged: pin 1 to pin 1, checked with a meter.

**HB-2. Battery terminal E1-J1 position and lead path (INTERFACES section 3: "beside the pack, inside reach of
the leads' bend zone").**
- Board: J1 = Kangnex WJ15EDGRC-3.81-02P (right-angle pluggable header, 3.81 mm, Phoenix MC 1,5 pattern), bottom
  side. **Pin 1 (BAT+, red) at (+31.0, +14.30), pin 2 (BAT-, black) at (+31.0, +18.11).** Header body
  x +22.5..+33.3, y +11.1..+21.2. The plug (WJ15EDGK-3.81-02P, BP-38) mates **toward -x**; mated, it occupies
  about x +13.3..+22.5, y +11.4..+21.0, z about 75..84 (est.: plug drawing not read), and its two wire entries
  face -x at about x +13.3.
- Lead path (for the CAD's model and the assembly guide): from the pack's +x end (x +32) the two 16 AWG leads
  turn in the bend zone, run back toward -x **under** the plug (z about 63..74, beside the pack, y +11..+20) to
  about x +4..+8, then turn up and enter the plug's wire face heading +x. The board keeps **x +4..+22.5,
  y +11..+21 on its underside free of parts**; the CAD keeps the same volume (z 62..84) free.
- Why not the vertical (plug-from-below) header of the earlier plan: header plus plug stand about 16-18 mm
  below the board (est.), leaving 4-6 mm above the head floor for the leads to turn up into it; 16 AWG needs
  more. Why not a header whose plug points toward +x: the plug's wire face would then be 3 mm from the head's
  wall.
- **Assembly change (architecture section 6.3, steps 36 and 38):** nothing on the board's underside can be
  reached once the board is in the head. So the battery is plugged in **before** the board is lowered: screw the
  pack's leads into the plug outside the head (red into the screw marked +), pack into its cradle, hold the
  board above the head, push the battery plug onto J1, the cell probe onto J3 and the 12-way cable onto J2,
  lower the board onto its posts, four screws. To unplug the battery for storage: top cap off (3 screws),
  board screws out (4), lift the board. The board is live while it is handled with the battery plugged in:
  hold it by its edge; the fan rail VBAT_SW stays off.

**HB-3. New bench jumper E1-JP1 (lead ruling 8.15).** The ruling wants a debug build in which USB works while
the fan runs. The head board blocks the fan in hardware whenever USB power is present. JP1 (2-pin 2.54 mm
header, bottom side, pins at (-20.6, +24.60) and (-20.6, +22.06), 8.5 mm tall, mated from below) takes that
block away when a standard 2.54 mm shunt is fitted. **Bench only; the shunt is stored off the board** (as the
power board's RIG ONLY jumper). It can only be fitted with the board lifted out of the head.

**HB-4. Module antenna at the front edge.** The ESP32-C3-WROOM-02 module (bottom side, 18.0 × 20.0 × 3.2 mm) lies
at x -9.0..+9.0, y -39.60..-19.50, its PCB antenna at the -y end (y -39.6..-33.5). Copper is kept out of the
board under the antenna on all four layers. For the radio (not used by default; an optional Bluetooth log
for the gas tests): keep metal (screws, nuts, foil tape) at least 10 mm from the head's front wall over
x -15..+15, z 78..86 where the design allows (not a hard rule).

**HB-5. LED angles.** `puck_head.py` draws the LEDs at offsets -52, -41, -16, +16, +41, +52 degrees; the board
has -49, -41, -17, +17, +41, +49 (the outer whites moved off the USB-C's shell legs, the inner whites off the
antenna). All are inside ±56 degrees.

### Revision B2 (27 November 2026, after the lead's note on gas and the fan driver)

No mechanical interface changes. For the CAD and the gas study:
- **Temperature:** every part on the head board is rated to 85 C ambient or more (module, charger, converter,
  LED driver, LEDs, JST XH contacts), except possibly the three tactile switches (rating to read on the day;
  DESIGN.md 3.12). The lead's working figure for the inside of the head on gas is 70 C: about 10 K of margin.
- **Battery header J1:** its pads on the top side are now 2.1 × 2.6 mm (were 2.1 × 3.6), same holes and
  positions; the pin tails stand where HB-2 says.
- **Test pad TP3** (BAT_P) moved to (+26.5, +23.5) on the top side, under the fixed top cap (flat copper).
- **The fan driver chip** (MCF8316A) is on the power board; the head board and the 12-way cable are unchanged.

### What the CAD should model or check from the board

| Item | Value |
|---|---|
| Pin tails on the top side (through-hole parts on the bottom) | 1.8 mm above the top face (z 87.4) at: J2 12 pins along y +25.0; J1 at (+31.0, +14.30) and (+31.0, +18.11); J3 at (-28.0, -17.0) and (-30.5, -17.0); JP1 1.4 mm (z 87.0) at (-20.6, +24.60) and (-20.6, +22.06); USB-C shell legs (short) at (±4.32, +34.27) and (±4.32, +38.45). All lie at r 23.3..37.7 under the fixed top cap (underside z 88.0): the cap's ribs and screw bosses must not land on them |
| Cell probe header E1-J3 | JST B2B-XH-A vertical, bottom side, pin 1 (NTC_CELL) at (-28.0, -17.0), pin 2 (GND) at (-30.5, -17.0); plug from below, about 9.8 mm with the plug; the probe's 1 m lead coils beside the pack |
| Board thermistor TH1 | 0603 at (-3.5, 0) on the underside, facing the pack's middle through a 1.5 mm gap pad (BP-30 class, about 5 × 5 mm); the polyimide sheet over the strip needs a hole there |
| Tallest parts on the underside, outside the strip | J2 + plug 9.8, J3 + plug 9.8, J1 + plug about 9.5 (est.), JP1 8.5 (+ shunt), U1 3.2, L1 3.0, USB-C 3.26 |
| Mass | about 18 g with parts (est.; 4 layers) |
| Heat into the head | while charging at 1.0 A: 1.0-2.0 W in the charger (top side, at (+24.6, +13.2)); while the fan runs: 0.2-0.4 W in the battery path on the board (DESIGN.md section 4) |

---

## Power board M-E02, revision C (28 November 2026)

Source of every number below: `proto/pcb/power_board/placement_c.py`, `islands.json` and the board file
`power_board.kicad_pcb` (KiCad page = (100 + x, 100 - y) of the CAD frame; the drill/place origin and the STEP
origin are the outline box's bottom-left corner, CAD (-25, -25), as IF-6 asks). Revision C adds the MCF8316A motor
driver and the 3-way motor terminal and removes the Module W port (lead's note of 27 November). Board: Ø50.0,
1.6 mm, **4 copper layers, parts on both sides**.

### Followed as INTERFACES.md gives them (no change)

| Item | INTERFACES | Board |
|---|---|---|
| Outline (B2, IF-6) | Ø50.0, wire notch 10.0 wide x 7.0 deep at 270 degrees (bottom at r 18.0) | same; the notch's two inside corners have 0.5 mm fillets inside the notch (a router cutter leaves them) |
| Holes (B2, IF-6) | 3 x Ø3.2 at r 21, 90/210/330 degrees | same: (0, +21.0), (-18.19, -10.5), (+18.19, -10.5); no copper within r 2.6 on any layer |
| Board z (B3) | bottom face 45.9, top face 47.5 | same (the board still rests on the gap pad at z 45.5 + 0.4; see PB-3 for where) |
| Top-side envelope (B1, IF-6) | every part, plug, wire and bend inside r 25.5, below z 59.5 (12.0 mm above the top face) | tallest top parts with their mates: J3/J7 headers with their plugs 11.7 mm (est.: plug drawing not read), J1 with the XHP-12 housing 9.8 mm (est.), J5 with XHP-2 9.8 mm (est.), J4 with PHR-3 7.4 mm (est.), L1/L2 3.0 mm; all inside r 25.5 (plug faces at y -21.0, r 24.1 at most). Exception: the bench-only headers J2/J8 (PB-4) |
| Connectors mated from above or the centre side (B1) | yes | J1, J2, J4, J5, J8 vertical (from above); J3 and J7 right-angle pluggable headers whose plugs point to the notch (toward -y), wire entries at y about -21 facing the notch |
| 12-way header E2-J1 near +y (B3) | body inside y +9 to +16 | JST B12B-XH-A, top side, pin row at y +12.5, **pin 1 (VBAT_SW) at x +13.75**, pin 12 (+3V3_SW) at x -13.75; body x -16.75..+16.75, y +9.6..+16.4 (courtyard); its deep side faces +y, as the head board asks (HB-1: untwisted cable) |

### Changed by the board, with the reason (the CAD job updates these)

**PB-1. Motor-lead slot (new).** A 3.0 x 5.0 mm slot with round ends, long axis along y, centred at
**(+11.8, -5.5)** (r 10.5 to 15.4), through the board.
- Why: the motor hangs under the plate at the axis (R3 5.1) and its three leads "go straight up through a hole in
  the plate" (R3 5.1) to the 3-way terminal E2-J7. The slot is the only free place on the board near the centre
  that is not under a part, a thermal island or a screw.
- CAD change requested: a matching lead hole in the plate under the slot (about Ø4 or a 4 x 6 slot, deburred,
  centred at (+11.8, -5.5); a grommet or sleeve if the plate's edge can cut the insulation).
- Lead path on the top side (for the CAD model and the assembly guide): up through the slot, along the top at
  x about +9..+11 toward -y (the strip between J7's plug, x -2.2..+8.3, and J4, x +13.4..+22.4, holds only flat test
  pads), a flat U-turn at y about -22..-24.5 (inside r 25.5), and into the plug's three wire entries
  (x -0.43 / +3.07 / +6.57, from -y). About 50 mm of lead above the motor's top face (est.; the lead length and
  gauge are UNCONFIRMED in R3: 18-22 AWG with ferrules, 1.5 mm² class terminal).

**PB-2. Mounting screws from the TOP (B3 and IF-6 changed).**
- Board: three **M3 pan-head screws from above** with a nylon washer (DIN 125 M3, Ø7 x 0.5), through the board's
  Ø3.2 holes into **tapped M3 holes in the plate**. Keep-out on the top face: no part within **r 3.75** of a hole
  centre (was r 5.0 for a nut driver); no copper within r 2.6 on all four layers; on the bottom face no part
  within r 4.5 (the plate's island round each hole, PB-3).
- INTERFACES B3/IF-6 had countersunk screws from below, a nylon washer and a nylon-insert nut on top, top
  keep-out r 5.0.
- Reason: the placement study (DESIGN.md 11) could not fit the parts with three r 5.0 keep-outs (222 mm² of the
  disc) once the motor driver came in; a nut on top needs the driver's 5.5 mm socket around it.
- CAD change requested: the plate's three holes become **M3 tapped** (no countersink from below); screw length =
  board 1.6 + gap pad 0.4 + washer 0.5 + thread in the plate. With a 3.0 mm plate, **M3 x 5** gives 2.5 mm of
  thread (5 turns, est. adequate for a 1.6 mm board at hand torque) and leaves the tip flush; nothing may stand
  below the plate there (IF-6). A 4 mm plate would allow M3 x 6.
- Assembly: the board is screwed to the plate on the bench as before, now from above.

**PB-3. Plate pockets and islands (IF-6 "Bottom side: no parts" changed).**
- Board: parts on **both sides** (JLC Standard assembly, two sides). Bottom-side parts stand **1.8 mm or less**
  below the bottom face (1206 capacitors 1.8 mm at most [rec]; SOT-23, VSSOP, 0402/0603 lower). The through-hole
  connectors' pin tails stand **about 2.0 mm** below the bottom face (XH 1.8, Phoenix MC about 1.9-2.0, pin
  headers about 1.4; est. from the KiCad models).
- The plate touches the board (through the gap pad) **only on islands**; everywhere else it is **pocketed 2.0 mm
  deep** under the board's outline:
  - island A under the motor driver U6: **x -3.5..+5.7, y +1.1..+7.8** (62 mm²);
  - island B under the boost U1 and its inductor L1: **x +10.2..+23.5, y -1.0..+8.2** (122 mm²; clipped by the
    board's edge);
  - a disc of **r 4.5** round each of the three holes (the tapped bosses of PB-2).
  The gap pad is cut to the islands (or the full outline with the pockets' area cut away).
- Why: the bottom parts need it, and so did revisions A/B: on a flat plate with a 0.4 mm gap pad the connector
  pin tails (about 2 mm) would have pressed through the pad onto the aluminium (a latent fault of the earlier
  interface: possible short of VBAT_SW to the plate).
- CAD change requested: **plate 3.0 mm thick or more** (IF-6 has 2.0; a 2.0 mm pocket needs a floor), the two
  islands and the three bosses at full height (z 45.5 top face), pocket floors at z 43.5. The motor's four
  screws (R3 5.1: from above into the motor) must be **countersunk flush or below** the plate's top face where
  they fall (under an island or a pocket floor). The plate's heat path is unchanged in kind: the hot parts sit on
  the islands (DESIGN.md 5: MCF8316A junction 137-145 C at a 125 C plate; boost about 140 C).

**PB-4. Heights above the top face, and the bench-only headers.**
- J2 (spare blower, 1 x 4 pin header 2.54 mm at x -15.05, y -3.4..+7.8, vertical) and J8 (ESC fall-back, 1 x 3
  pin header at y +18.3, x -13.3..-4.6) are 8.5 mm tall bare [rec]; **with their bench mates they exceed the
  12.0 mm envelope** (female jumper housings about 14 mm, a servo plug about 16-17 mm, est.). They are for the
  bench and the ESC fall-back only, used with the head off; the CAD models them bare.
- Tallest otherwise: J3/J7 with plugs 11.7 mm (est.; 0.3 mm under the limit: CHECK when the plugs arrive).

**PB-5. Wire paths on the top side (IF-7, for the CAD and the guide).**
- Drum wires come up through the notch (270 degrees) as IF-7 says. Thermostat leads: into J3's plug from -y
  (wire entries at x -10.05 / -6.55, y about -21). Exhaust probe: to J5 (JST XH vertical, left edge, pin 1 at
  (-20.85, +1.5), pin 2 at (-20.85, +4.0)), over the left crescent. Hall cable: to J4 (JST PH vertical, pins at
  (+15.9 / +17.9 / +19.9, -3.4)), along the right of the notch. Bench blower (if used): J2 from above.
- Motor leads: PB-1.
- The 12-way cable rises from J1 straight up (+y side) to the head's slot (HB-1).

### What the CAD should model or check from the board

| Item | Value |
|---|---|
| STEP | `proto/pcb/power_board/fab/power_board.step` once released: origin at CAD (-25, -25) (KiCad frame of IF-6); board body = the dielectric (1.51 mm in the model, 1.6 mm real) |
| Pin tails below the bottom face (all in pockets) | J1 12 pins along y +12.5 (x -13.75..+13.75); J3 (-10.05, -3.4), (-6.55, -3.4); J7 (-0.43 / +3.07 / +6.57, -3.4); J4 (+15.9 / +17.9 / +19.9, -3.4); J5 (-20.85, +1.5 / +4.0); J2 four pins at x -15.05; J8 three pins at y +18.3 |
| Bottom-side parts | U2 (eFuse), U3 (INA219), U5 (ADS1115), R14 (shunt), C10-C12, C30-C32, C40 (1206, 1.8 mm), Q1-Q5, 0402/0603 parts: all over the pockets (checked by `plot_placement.py`) |
| Heat into the plate | about 1.7 W at the 8 W cap (MCF8316A about 1.0 W, boost 0.35 W, inductor 0.2 W, the rest small; `reports/calcs.txt` section 16), almost all through islands A and B |
| Temperature | the board follows the plate (up to 125 C on gas): parts over their ratings at 125 C are listed in DESIGN.md 5 (connectors, eFuse, small ICs); this is an issue for the lead |
| Mass | about 12 g with parts (est.) |

---

## Hall board M-E03, revision C (28 November 2026)

Source: `proto/pcb/hall_board/make_board.py` and `fab/hall_board.step` (released 28 November; origin at the
outline's bottom-left corner; tab frame x along the tab from its inner end at r 30.0, y across it).

### Followed as INTERFACES.md gives them (no change)

| Item | INTERFACES B4, IF-4 | Board |
|---|---|---|
| Position | radial at 270 degrees, inner end r 30.0, outer end r 54.0, in a 0.5 mm pocket, top face z 12.0 | same, 24.0 mm long |
| Hall switch | top side, r 33.25, 0.6 mm or less | TMAG5231 X2SON-4, 0.4 mm, centred at x 3.25 (r 33.25) |
| Parts inside r 39.5 | 0.6 mm or less | U1 0.4 mm, C1 0.5 mm |
| Locating hole | Ø3.2 at r 41.0, printed peg | Ø3.2 plain (non-plated) at x 11.0 (r 41.0); no copper within 0.8 mm |
| Board | thin, flat bottom | 0.8 mm FR-4, 2 layers, no through-hole pins (bottom flat) |

### Changed by the board

**HB3-1. Tab width 12.0 mm (was 10.0).** The surface-mount connector JST S3B-PH-SM4-TB has fixing pads 1.5 x
3.4 mm at y ±4.35; they need 0.9 mm of laminate beyond them. CAD change: the deck pocket grows 1.0 mm per side
(12.0 + clearance).

**HB3-2. Connector at the outer end, cable leaving outward.** J1 occupies x 13.8..24.0 with its mated housing
(r 43.8..54.0; height about 4.9 mm above the tab, est., housing drawing not read). B4 asks for the terminal inside
r 43.5..53.5: the housing's back face reaches the tab's end at r 54.0 (0.5 mm beyond; est.). The cable leaves
toward the drum wall (+x of the tab) and turns up into the -y lobe (IF-7, 120 mm).

### What the CAD should model or check

| Item | Value |
|---|---|
| Tab | 24.0 x 12.0 x 0.8 mm, corners R1.0 |
| Tallest part | J1 with housing, about 4.9 mm (est.), at r 43.8..54.0 |
| Under Module W | the area inside r 39.5 must keep 0.6 mm or more above the tab under the wheel (Module W's CAD not drawn yet) |

---

## Head board M-E01, revision 2 (28 November 2026) - supersedes "Head board M-E01, revision B" above

Frame of the design definition `docs/P1_architecture_r2.md` 5.2 (mm from the board's centre, +x right, +y = back of
the head, seen from above; board z 50.9 to 51.9). Source of every number: `proto/pcb/head_board/placement.py` and the
board file; the STEP and a text summary are in `proto/pcb/for_cad/`. `proto/cad/p1/INTERFACES.md` (revision 2.0, written
08:49 on 28 November, after the design definition) appeared while this board was being laid out. Its section B1 repeats
the definition's 5.2 for this board number for number, so every difference below is a difference against both. Two
rows of INTERFACES.md that the definition does not state were checked against the board: the clear ring of dia 8 round
each hole on the top face (B1; nearest top-face courtyard 4.35 from a hole centre: met) and the kidney slots (B6; see
HB2-1 for the head cable's path to the front slot).

### Followed as the design definition gives them
| Item | Definition | Board |
|---|---|---|
| Outline | round dia 74.6 | same |
| Holes | 4 x dia 2.4 at (+-24.7, +-24.7), plain | same; no copper within r 1.9 |
| Slots | 3.4 wide, r 23.1 to 26.5, at 90, 210, 330 degrees | same (corners rounded 0.5 by the router bit) |
| Build | 4 layers, 1.0 mm | same |
| USB-C J4 | x +-4.5, y 30.2..38.0, mouth 0.5 inside the wall | body x -4.52..4.52, y 30.54..38.00 (mouth at y 38.0) |
| SW1 | (0, 0), top | same |
| LEDs | r 36.1, groups at 0 / 180 / 270 degrees | same, except D14 (C-9 below) |
| RT2 / TH1 | (18, -2) / (18, +2), underside | same |
| Top face heights | 1.1 (switch 1.5) | tallest: SW1 1.5, then SOD-323 1.1, SON 1.05 |
| Underside heights | D-zones 9, nothing over the pack but RT2/TH1 | tallest J1 5.5, J2/J3 4.5, J5 4.4 |

### Changed by the board (the CAD job updates these)
**HB2-1. Front D-zone re-arranged (FIT-32, open in the definition).**
- U1 ESP32-C3-MINI-1 body **x -10.9 to 5.7**, y -35.1 to -21.9 (was x -6.0 to 10.6); antenna at its -x end
  (x -10.9 to -5.5). Keep metal (screws, foil) away from x -14.3 to -5.5, y under -21.9 where the design allows.
- E1-J5 is now a **vertical** PicoBlade **53398-0671** (plug from below): body x 6.59 to 10.29 (copper 6.19 to 11.09),
  y -34.62 to -21.97, 4.4 mm tall; pin 1 at (10.44, -31.42), pin 6 at (10.44, -25.17); **the plug goes in from below** (straight up), the cable leaves the plug downward.
  The socket is NOT over the front kidney slot (B6: at x 6.6 to 10.3 the slot spans y -21.75 to about -24.6, the neck bore
  r 26; the socket's contacts are at y -25.2 to -31.4): the cable turns in the D-space (16.75 deep) and runs 1 to 7 mm
  toward the centre to the slot's outer edge. Keep free below the socket's underside about 7 mm for the plug and the
  bend (est.), and the strip from the socket to the slot for the six wires.
- E1-J1 (PH) moved +0.65 mm: body x 11.74 to 19.64, y -29.75 to -22.15; pin 1 (+) at x 16.69, mouth -y (5.3 mm to the wall on its centre).
**HB2-2. J2 and J3 moved 0.6 mm outward:** J2 body x -19.2 to -6.1, J3 x 6.1 to 19.2, y 22.2 to 30.1; wire entries
  at x -6.1 and +6.1 facing the middle (wire gap 12.2 mm). Pole 1 at y 24.15, pole 2 at y 28.15 for J2 (+ / -);
  for J3 pole 1 (VBAT_SW, red) at y 28.15 and pole 2 (GND, black) at y 24.15.
**HB2-3. Buzzer BZ1 in the front-left D-zone:** body x -20.05 to -14.55, y -27.75 to -22.75 (5.5 x 5.0 envelope,
  2.3 tall, sound hole on its underside face pointing down). Not beside the USB-C (no room for its pads).
**HB2-4. Underside small parts in the back strips:** D20 (SMA, 2.3 tall) x -11.6..-7.0, y 31.0..33.9; U5 (SOT-23-6,
  1.45) x 6.1..9.0, y 31.75..33.35; U7 (SOT-23-5, 1.45) x 11.2..12.8, y 30.75..33.65.
**HB2-5. Plated holes reaching the top face:** only J4's four shell legs (they end flush with the top face, R8 3.4).
**HB2-6. Recovery pads TP16-TP19** are on the underside over the pack at y 4 (flat); TP14 (EN) and TP15 (IO9) on the
  top face are the easier way (top ring off).

**HB2-7. Released 28 November 2026 (routing run 8, release script 44 PASS / 3 WARN / 0 FAIL):** no mechanical change
  against HB2-1 to HB2-6. Top face (not a CAD interface, recorded for completeness): the accelerometer U6 is at
  (-16.5, -3.0) (definition: r 15 to 30); no ground copper on any layer in the antenna keep-out extension.

### What the CAD should model or check
- The board STEP (`for_cad/P1_M-E01_head-board.step`): origin at the outline box's bottom-left corner, i.e. board
  centre at (37.3, 37.3); STEP z 0 is the underside of the dielectric (0.91 mm thick in the STEP); the real board is
  1.0 mm +-10 %; the STEP's box is 75.25 long in y because the USB-C mouth stands 0.7 beyond the edge.
- The top ring's bosses (dia 7 at the posts) sit on bare solder mask; no part within 3.7 mm of a post centre on top.
- The cap's tabs pass through the three slots; nothing on either face within 0.3 mm of a slot.

---

## Fan board M-E02, revision 1 of the new design (28 November 2026) - supersedes "Power board M-E02, revision C" above

Answers `docs/P1_architecture_r2.md` 3.4, 3.5, 5.3 and `cad/p1/INTERFACES.md` (rev 2.0, 28 Nov, B-0 and B2). Source of every
number: `proto/pcb/fan_board/placement.py`, `build_board.py` (outline) and the board file `P1_M-E02_fan-board.kicad_pcb`
(KiCad frame = CAD frame with x shifted +50 and y mirrored about 50: KiCad (50 + x, 50 - y)). STEP:
`proto/pcb/for_cad/P1_M-E02_fan-board.step` (origin = the outline box's bottom-left corner = CAD (-24.843, -25.000), since notch N4 cuts the circle's leftmost point; the board body
in the STEP is the dielectric only; the real board is 1.0 mm +-10 %). Outline, holes and tallest parts:
`proto/pcb/for_cad/P1_M-E02_fan-board_outline.txt`.

### B-0 resolved: the sockets are now on the TOP face (the definition is changed here; design note DESIGN.md C1)

The CAD job's finding B-0 is right: a side-entry PicoBlade mates square to its row, so no 5- or 6-way socket can sit
on the underside ring (radial plug: wall or boss in the way; radial row: 11.4 / 12.7 mm against 8.8). New layout:

| Item | Definition 5.3 | Now | Why / what the CAD changes |
|---|---|---|---|
| E2-J4 head cable (6) | underside 192-227 deg, plug from 243 deg, via notch N2 | **top face**, mouth at (3.8, -16.2) facing -y; the plug lies on the board's front edge (y -16.2 to -20.6), its six wires rise from the plug's rear at y about -22.6 straight into the head's **front kidney slot** | The head board's E1-J5 is a vertical socket in the front D-zone (head board rev 2): the cable drops straight down. No notch needed for it |
| E2-J5 drum cable (5) | underside 286-318 deg | **top face**, mouth at (15.3, -9.7) facing -y; plug y -9.7 to -14.1; its wires turn down through **notch N3** (x 11.4 to 19.2, y below -15.4) to the hat flange and run to the neck's cable hole at 285.8 deg | The drum cable comes up from the cable hole through N3: plug it into J5 with the board held above the neck, then lower the board (the wires slide into the open notch) |
| E2-J6 exhaust probe (2) | underside 338-359 deg | **top face**, mouth at (-18.70, 0) facing -x; plug x -18.7 to -23.1; wires turn down through **notch N4** (x below -24.0, y -2.8 to 2.8) at 174-186 deg | The exhaust cable runs under the board from the cable hole (285.8) clockwise past the 255 deg post **between the post and the hat's boss (2.75 mm gap)** to 180 deg: **path about 99 mm: buy the 150 mm 2-way cable** |
| E2-J7 test probe (2) | underside 152-174 deg | **deleted** | No place works: underside it meets the 135 deg post and the hat's boss, and its plug height (3.6 est.) equals the 3.6 mm gap; on top there is no room. The test-probe input (ADS1115 U5 AIN3, with its pull-up) ends on test pad TP18 "TEST" + any GND pad: a probe can be soldered there for tests. For the lead (definition D-9) |
| E2-J1 motor terminal | top, front row x 5.95..17.85, entries facing +y at y -3.4 | **top, back-right**: body x 4.4 to 16.3, y 3.8 to 16.9; **entries face -y at y 3.8**, right over the lead slot | J4 needs the front middle. The motor leads still rise through the same slot (x 8 to 17) and turn 90 deg into J1 (3.4 mm of turn room, as before, now towards +y) |
| E2-J2 supply terminal | top, front row middle (3-pole, poles 1 and 3) | **top, back-middle**, 2-pole WAGO 2060-452: body x -4.05 to 3.85, y 5.4 to 18.5; **entries face +y at y 18.5**, under the head's **back kidney slot** | The two supply wires drop straight from the back kidney slot into J2: **no corridor** (DEF's corridor x +-2.5, y 3.6 to 22 is gone). Red to pole 1 (+, x -2.1), black to pole 2 (-, x 1.9) |
| E2-J3 thermostat terminal | top, front row left (3-pole) | top, front-left, 2-pole: body x -14.7 to -6.8, y -16.6 to -3.4; entries face +y at y -3.4 | The thermostat leads rise through the slot's outer end (x 15.5 to 17) and lie across the board's top (over parts 1.8 mm or less tall) along y -1 to -3 to the entries at x -12.75 and -8.75. **Lead length on the board about 30 mm: keep 25 mm spare as before** |
| Lead slot | x 8 to 17, y -2.4 to 2.8 | unchanged | - |
| Holes | 3 x 3.4 at r 21, 15/135/255 deg | unchanged | - |
| Notch N1 / N2 | N1 deleted; N2 7.0 x 1.5 at 235 deg | N2 kept (chord at r 23.5 between 231 and 239 deg), now unused (spare cable passage) | - |
| New notches | - | **N3**: x 11.4 to 19.2, from y -15.4 to the edge; **N4**: x -24.0 to the edge, y -2.8 to 2.8 | Wire passages of J5 and J6 |
| Underside parts | sockets only (3.4) | small parts (0402-1206, SOT-23, VSSOP-10, SOT-23-8, 1.75 mm or less) on the ring r 15.5 to 24.3, outside the thermostat (44-106 deg), the posts and the pilasters; **cable band kept free: r 15 to 18 from 176 to 292 deg (exhaust cable), r 17 to 26 from 280 to 302 deg (drum cable)** | Needed for the electronics (DESIGN.md 11). The CAD should check the cable slack against these parts |
| Fall-back pads P1-P6 | top, zone Z4 | underside (2 x 3 mm) | Soldered only with the board out |
| Thermal pad area | bare copper r 4 to 14.5 underside | unchanged (vias in it tented) | - |
| Heights | top 4.5, underside 3.4 | top 4.5 (WAGO), PicoBlade 3.4 + its plug (3.6 est.); underside parts 1.75 or less | see `for_cad/P1_M-E02_fan-board_outline.txt` |

### Re-layout of 28 November afternoon (routing run 3 and 4): no mechanical change

The driver U1 moved 1.2 mm left inside the board and its small capacitors were re-placed; the step-up's small parts
were re-placed below it. Run 6 moved the probe ADC U5 and its ten small parts (all 1.2 mm or lower) from the underside to
the top face behind J1 (x 4 to 15, y 17.5 to 23), clear of the supply-wire corridor above J2, and put the step-up's
six small analog parts on the underside at x -18.5 to -15.3, y 3 to 9 (r 16 to 20, outside the boss). Outline, holes, notches, connector positions and entry directions, the bare ring and the
underside keep-outs are unchanged; the tallest parts are unchanged (top: J1 to J3 4.50; underside: C17, C21 1.60). The
STEP in `for_cad/` is re-issued with the release.

### What the CAD should model or check

- The three plugs on the top face (J4, J5, J6) with their wires: J4's wires rising into the front kidney slot (y below
  -21.75 beside |x| over 6, -21.25 inside); J5's through N3 to the flange; J6's through N4 between the pilasters at 171
  and 201.4 deg. The PLUG_ZONE item of INTERFACES (6.8 mm reach in front of a mouth) is satisfied for all three (study:
  `fan_board/layout_study.py`).
- The supply wires now drop into J2 at x -2.1 / 1.9, y 18.5 to 21 (back kidney slot), and the thermostat leads cross the
  top face to J3 (front-left). The motor leads turn into J1 at y 3.8 (towards +y).
- The exhaust cable is 150 mm (BP-54 changes) and runs under the board as stated; the test cable (300 mm) is not needed
  unless a probe is soldered to TP18.

---

## Hall board M-E03, revision 2 (28 November 2026) - supersedes "Hall board M-E03, revision C" above

Frame of the design definition `docs/P1_architecture_r2.md` 3.3 and 5.4: board x from the inner end (r 30.5) outward on
the 270 degree line, y across (+y with the swirl, = t); top face z 10.8. Source of every number: `proto/pcb/hall_board/
make_board.py` and the board file. STEP and outline note: `proto/pcb/for_cad/P1_M-E03_hall-board.step` and
`_outline.txt` (STEP origin = board (0, -6); x_CAD = STEP_Y - 6, y_CAD = -(30.5 + STEP_X), z_CAD = STEP_Z + 10.0).
`proto/cad/p1/INTERFACES.md` (rev 2.0) section B3 repeats the definition for this board; every difference below is a
difference against both.

### Followed as the definition gives them
| Item | Definition | Board |
|---|---|---|
| Outline | 26.0 x 12.0, R1, 0.8 thick, no holes | same |
| U1 | TMAG5231C1DQDMRR at x 1.6, y 0 (r 32.1) | same (chip centre) |
| RT1 | x 9.5, y 0 (r 40) | same |
| J1 | PicoBlade 53261-0571, x 12.5..23.9, y 1.8..6.0, mouth at +y | same (nails); contact 1 at x 20.70 |
| J2 | 53261-0271, x 12.5..20.15, y -6.0..-1.8, mouth at -y | same; contact 1 at x 15.70 |
| Faces | parts on top, vias tented | same; underside flat |
| Heights | sockets 3.4; nothing over 0.5 inboard of x 9.5 | sockets 3.40; U1 0.40, C1 / RT1 0.50 nominal (see HB2r-2) |

### Changed or made precise by the board (the CAD job updates these)
- **HB2r-1. Hall element height.** TI's data sheet (SLYS042D figure 8-6) puts the element 0.25 +-0.05 above the
  package's underside; with the solder joint (0.03 +-0.02, est.) the element is at **z 11.08 nominal, 11.15 at most**
  (the definition took 11.0). Field margin at the worst case 1.45 x (the brief asks 1.4 x): `hall_board/calcs.py`.
- **HB2r-2. C1 and RT1 are 0.5 +-0.05 tall:** z 11.30 nominal, **11.35 at most** (the definition says nothing above
  z 11.3). The wheel's swept volume starts at z 13.4: 2.05 mm clear.
- **HB2r-3. Break-off tab marks.** The board is delivered in a panel of three (JLCPCB's assembly rules): perforated tabs
  on both long edges at x 5.5..8.5 and on the outer end at y -1.5..+1.5. The holes sit 0.25 inside the outline:
  nothing stands proud of 26 x 12; the founder files rough spots flush. The pocket's crush ribs should not land exactly
  there (a scalloped edge, est. up to 0.25 deep).
- **HB2r-4. Socket order assumes a drum cable wired pin 1 to pin 1** (gate G4); a reversed cable needs a re-release of
  this board (one line in `make_schematic.py`).

---

## Probe board M-E04, revision 1 (28 November 2026)

Frame: board x from the neck's tip (0) to the body's free end (22), y across. Source: `proto/pcb/probe_board/
make_board.py`. STEP and outline note with the transforms for both mountings: `proto/pcb/for_cad/
P1_M-E04_probe-board.step` and `_outline.txt` (exhaust: t = STEP_X - 13, r = 51 + (STEP_Y - 4), z = 23.61 - STEP_Z;
intake: t = STEP_X - 36, r = 52 - (STEP_Y - 4), z = STEP_Z + 5.3).

### Followed as the definition gives them
| Item | Definition | Board |
|---|---|---|
| Outline | body 12.0 x 8.0, neck 2.0 x 10.0 from the middle of one short side, 22.0 long, 0.8 thick | same; body corners R0.5, the neck's two root corners R0.5 (router), tip square; no holes |
| RT1 | at the neck's tip | centre 1.2 from the tip, along the neck |
| J1 | 53261-0271 across the body's free end, mouth at the edge | body x 17.8..22.0, nails y -3.825..+3.825, mouth flush with x 22 |
| Neck | no copper but two tracks, one on each face | same (width: PB-1) |
| Heights | intake sensor z 6.1 to 6.6 | 6.60 nominal (6.65 at most); socket 3.40 above the parts face |

### Changed by the board
- **PB-1. Neck tracks 0.15 mm** (the definition: 0.10 to 0.13): the JLC rule file's 2-layer minimum. Reading error
  +1.3 to +2.3 points at fan speeds (est.; `probe_board/calcs.py`).
- **PB-2. The socket's two fixing-nail pads are trimmed** to keep copper 0.35 from the 8.0 mm body's edges (KiCad's land
  is 8.45 across). No mechanical change: the socket's body and nails are where the definition puts them.
- **PB-3. Break-off tab marks** (panel of four): both long edges of the body at x 11..13 and 15..17; holes 0.25 inside
  the outline, nothing proud. The rails' snap bumps should not land exactly there.
- **PB-4. Intake probe's plug height (for the CAD job to check):** socket top z 9.5, the mated plug about z 10.0 (est.,
  0.5 above the socket as the definition takes for M-E03), 0.2 under the deck's underside z 10.2.
- **For the lead:** the dummy-pack probe and the test probes plug into the fan board's E2-J7 in the definition (6.6,
  D-9); the fan board has deleted E2-J7 (its change C17). A probe board has nothing to plug into for those uses
  without soldering.
