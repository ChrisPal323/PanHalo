# P1 interfaces: lid group, puck group and the three boards

Revision 1, 24 November 2026 (CAD skeleton job). **This file comes first: a change to any interface
below is written here before any part or board is changed**, with the date and the reason, in the change
list just below. Numbers are mm in the CAD frame unless a line says otherwise. Every value comes from
`proto/cad/p1/params.py` (the single source); where this file and params.py differ, params.py is wrong
and is fixed.

**CAD frame:** r from the lid's axis, z up, **z = 0 at the dome's outer surface at r 46** (the CAD V4 hole
edge; the P1 hole is larger, so the dome's top at its own hole edge, r 49.5, is at z -1.0). Angles are
measured from +x, counter-clockwise seen from above. +x points to the pan handle in the context model
(the seam faces away from it, at 180 degrees); +y is the back of the lid (USB-C).

**Locked state:** every part is drawn in its locked position. The drum unlocks by turning +30 degrees
(counter-clockwise seen from above) and lifting; the cartridge unlocks by turning -20 degrees and pulling
down (as CAD V4).

---

## Changes against the architecture (P1_architecture.md) and the lead's rulings: read first

Board designers: items B1 to B6 touch your boards. Each has a strong reason; nothing else moves.

| # | Change | Reason | Who it affects |
|---|---|---|---|
| B1 | **Power board: every connector is mated from above (vertical entry) or from the board's centre side, and every plug, wire and wire bend stays inside r 25.5 and below z 59.5.** No plug or wire may stand out beyond the board's edge. The architecture's "terminals round the rim, entries facing outward" and a right-angle plug overhanging a flat at the edge do not fit: the neck's bore is Ø52 and the board Ø50, so there is 1.0 mm outside the board's edge | Physical room in the neck (ruling 3 caps the neck at Ø56) | Power board job |
| B2 | **Power board outline: a wire notch 10.0 wide × 7.0 deep at 270 degrees (-y)** (the notch's bottom at r 18.0). All drum wires (blower, thermostat, exhaust probe, sensor-tab cable) come up through it. The three mounting holes stay Ø3.2 at r 21, placed at **90, 210 and 330 degrees** | The drum wires have no other way up past the board; the holes keep clear of the notch | Power board job |
| B3 | **Power board height and fixing:** bottom face z 45.9, top face z 47.5 (1.6 mm), on a 0.5 mm gap pad cut to the board's outline over a 2.0 mm aluminium plate. Mated parts **12.0 mm or less above the top face** (architecture: 11.0, est.). **Fixing: three M3 × 10 countersunk screws come UP from the plate's underside through the board's Ø3.2 holes; a nylon washer and a nylon-insert nut on the top face. Keep-out above the top face: no part within r 5.0 of a hole centre (a 5.5 mm nut driver)**; the board is screwed to the plate on the bench, then the pair goes into the drum top. The 12-way header E2-J1 sits near **+y** (its body inside y +9 to +16) so the cable rises straight into the head | The plate now lies on the blower's top face (no plenum, ruling 8 Module B); the head's floor is at z 60.0 | Power board job |
| B4 | **Sensor tab M-E03 lies on the drum's deck top, radially at 270 degrees, inner end r 30.0, outer end r 54.0. The Hall switch is on the top side at r 33.25 and its package is 0.6 mm tall or less** (X2SON or DFN class; a SOT-23 part, 1.1 mm, does not fit). Every top-side part inside r 39.5 is 0.6 mm tall or less (that zone is under the blower). The 3-way terminal E3-J1 sits inside r 43.5 to 53.5 (the drum's lobe). The Ø3.2 hole, at r 41.0, takes a printed locating peg, not a screw | The deck is covered by the blower (Module B): the tab lies in a 0.5 mm pocket (top face z 12.0) and the blower's bottom face can come down to z 12.82 (sponge stack-up, root-sum-square), so 0.8 mm is left above the tab | Hall board job |
| B5 | **Head board z:** bottom face z 84.0, top face z 85.6 (the architecture's 94.4 to 96.0 moved down 10.4 with the shorter drum). Nothing else on the head board moves: Ø82 with the flat at +y (y +40.6), four Ø3.2 holes at r 37 at 60/120/240/300 degrees, LEDs at r 39.5, button at the centre, top-side parts 1.5 mm or less | Height target of ruling 8 (163 mm); the board job's own choices are kept | Head board job (only the z in its STEP placement) |
| B6 | **Head board: the 12-way header E1-J2 (bottom side) sits near +y, its body inside y +14 to +22 and x -17 to +17**, mated from below; the cable passes the head floor through a slot x -10 to +10, y +13 to +22 | The cable's straight path from E2-J1; the pack strip is \|y\| < 11 | Head board job |
| B7 | **Head board: the USB-C receptacle's mouth at y +41.1, not beyond** (it overhangs the board's flat at y +40.6 by 0.5 mm) | A receptacle standing further out sits inside the shell's wall and the board could not be lowered into the head; the shell gets an outside counterbore for the plug instead | Head board job |
| M1 | **Module B has no plenum:** the blower lies on a 3.2 mm silicone sponge on the deck; its outlet feeds a diffuser and a seam over **120 degrees (120 to 240, centred at 180)**, 30 degrees up, net 13.1 cm². The drum's side is **+18.0 mm** taller than CAD V4 (cap-band edge at z 45.0), crowned to z 47.0 at the neck | Ruling 8 (height); DESIGN_NOTES section 1 | Puck group |
| M2 | **The blower is located by its body, not its inlet** (two datum ribs on +x, one on +y, sponge pads opposite). The drum stays **Ø123** whatever the inlet's offset; the deck hole (r 30.5) accepts an inlet up to Ø48 offset up to 6 mm | The inlet offset is UNCONFIRMED (gate G2); this removes the Ø131 case | Puck group |
| M3 | **Drum top and neck are one MJF part (M-T01)**; the plate M-T02 is Ø58 × 2.0 and sits on the blower's top face, held up into the drum top; the old neck part M-T04 is withdrawn | The skin rests on the blower; there is no room for nut pockets between the skin and the blower | Puck group |
| M4 | **Fire thermostat in the exhaust gas** (lying on the diffuser's ramp at 200 degrees, r 51.6), ruling 8.16; its leads must be **200 mm or longer** (buy the wired KSD9700; UNCONFIRMED that the R2 listing has them) | Ruling 16; no extension wire may be soldered | Puck group, bought parts |
| M5 | **Rim stack per ruling 8:** seat ring 1.0, silicone 2.0, bands and clamp ring 1.0; the dome's flange drops 2.0 mm (it now spans r 138.4 to 150); a stack of three M3 washers in the silicone at every screw is the hard stop | Ruling 8 (mass); DESIGN_NOTES section 3 | Lid group |
| M6 | **Basket machined 6061, wall 1.0, 114 radial slots 1.5 wide** (open area 12.8 cm² measured on the surface as V4 measured its holes); the flange is thickened on the food side (0.65 mm less headroom under the flange) | Ruling 8 (mass); DESIGN_NOTES section 2 | Lid group |

---

## 1. Lid group to puck group (the drum on the hub)

The lid group (dome, rim, hub and clamp nut, cartridge, basket) owns everything below the drum. The puck
group (lower drum, drum top with neck, plate, blower, power board, head) owns the drum and what it carries.
The boundary is the hub's top and lugs, the chimney's top and the cartridge's magnets.

### IF-1 Bayonet: hub lugs to drum hooks

| Item | Value | Owner |
|---|---|---|
| Lugs (three, on the hub) | angles 90, 205, 330 degrees (uneven: one orientation), each 20 degrees wide, r 47.5 to 55.5, z 3.0 to 4.2 [V4] | Lid |
| Hook feet (three, on the lower drum) | under the lugs in the locked state: top face z 2.4, bottom z 1.4, r 52.0 to 57.5; legs r 56.0 to 57.5 rising to the deck underside (z 10.2); class M (0.6 mm) to the lugs in every direction [R1 6.1, arch 3.5] | Puck |
| Unlock | turn the drum +30 degrees, lift [V4] | - |
| Load | 45 N pull (three times the lid's weight, est.) at 80 C, shared by three hooks (R-23) | Both |
| **Height limit on the hub under the hooks' path:** nothing of the hub (flange skirt, G1, nut) above **z 0.8** between r 51.4 and 58.1 over the whole 30-degree sweep | Hook feet 1.4 minus class M 0.6 | Lid |
| Detent at the end of the turn | on the hook (a 0.3 mm bump into a notch in the lug's underside, est.); designed by the puck group, notch cut by the lid group | Both |

### IF-2 Fresh-air path under the drum (areas of CAD V4, `cad/out_v4/checks.txt`)

| Item | Value | Owner |
|---|---|---|
| Dome's outer surface | sphere R 172 through z 0 at r 46 (V4 glass sphere, no frit layer on the PC) | Lid |
| Drum foot | z 0.14 at r 61.5 (V4: 0.30 over a frit 0.16 thick; same 5.24 mm vertical gap, **18.93 cm²**); inner chamfer from (61.0, 0.14) to (60.0, 2.14) | Puck |
| Hub top (make-up channel floor) | z 3.7, from the well rim to the flange step (r 36.5 to 50), R3 rounds as V4 | Lid |
| Deck underside | z 10.2 outboard of r 38.5: channel **6.5 mm, 17.15 cm² at r 42** [V4] | Puck |
| Fresh / clean separation (G3) | a silicone sponge ring on the drum (r 35.6 to 37.4) bearing on the hub's well rim top (z 3.7, flat land r 35.2 to 36.5). It slides 30 degrees when the drum is turned | Puck (ring), Lid (land) |

### IF-3 Clean side: chimney top, guard and the blower's inlet

| Item | Value | Owner |
|---|---|---|
| Carbon plug top | z 6.25 (Ø66 × 20, ruling 7.3) | Lid |
| Chimney top / magnet bosses | tube top z 8.25 at r 33.5 to 35.0; three bosses to z 8.85 reaching in to r 31.5 [arch 3.5] | Lid |
| Guard M-F01 | 304 0.5 mm, Ø73.9, z 9.5 to 10.0, Ø4 holes on 4.8 mm hexagonal pitch [V4] | Puck |
| Gap guard to carbon | 3.25 mm (0.65 at the bosses) | - |
| Guard clamp ring (on the drum, under the guard's rim) | inside r 35.6 nothing of the drum below z 9.5 (0.6 mm round the chimney's r 35.0 during the turn) | Puck |
| Deck hole under the blower | r 30.5; the blower's inlet (Ø43 to 48, offset up to 6 mm, UNCONFIRMED) always lies inside it | Puck |

### IF-4 Cartridge presence: chimney magnets to the sensor tab

| Item | Value | Owner |
|---|---|---|
| Magnets | three N42SH discs 3.18 × 1.59 (1/8 × 1/16 in, BP-11), axis vertical, centre r 33.25, top face z 7.9 (pockets open downward, closed by the carbon plug), **at 270, 30 and 150 degrees with the cartridge and the drum both locked** | Lid |
| Hall element (on M-E03) | r 33.25, 270 degrees, z 12.2; 4.3 mm above the magnet's top face: about 20 mT cold, 18 mT at 120 C (est.) against an operate point of 7 mT or less | Puck / Hall board |
| Unlocked cartridge | turned 20 degrees: the magnet is 11.5 mm away; the switch opens | - |

---

## 2. Puck group internal interfaces that the boards and bought parts depend on

### IF-5 Blower in the Module B drum (BP-01, Same Sky CBM-7530BF-160-540-22)

| Item | Value | Status |
|---|---|---|
| Body | 75.7 × 75.7 × 30.0 ±0.5 (est.), centred on the drum axis, sides along x and y | [R2] body confirmed; tolerance est. |
| Outlet | on the -x side, about 30 × 26 inside, at one end of the side (which end UNCONFIRMED: the diffuser accepts either) | UNCONFIRMED |
| Inlet | round, on the bottom face, Ø43 to 48, its centre up to 6 mm from the body centre | UNCONFIRMED |
| Bottom face | z 13.5 nominal, on a 3.2 mm closed-cell silicone sponge (compressed to 1.8; a ring r 31.5 to 35.5 round the inlet plus four corner pads) | decided here |
| Top face | z 43.5, pressed against the plate (r < 29) and four corner pads of the drum top | - |
| Location | datum ribs on the +x side (two) and +y side (one), class S (0.3 + the body tolerance); sponge pads on -y and at the -x top edge | decided here |
| Leads | four, about 300 mm, bare, exit UNCONFIRMED: routed in the lobes to the -y lobe, up into the crawl space under the drum top, through the plate and board notches at 270 degrees | UNCONFIRMED |

### IF-6 Plate M-T02 and power board M-E02

| Item | Value |
|---|---|
| Plate | 6061, **Ø58 × 2.0**, z 43.5 to 45.5, lying on the blower's top face; its rim (r 26.3 to 29) under the drum top's skin lip, held by three printed hooks on a 0.6 mm chamfer of its lower edge; wire notch 10 × 11 at 270 degrees (r 18 to 29); three Ø3.4 holes at r 21 at 90, 210, 330 degrees with 90-degree countersinks Ø6.9 from below (nothing stands below the plate) |
| Gap pad | BP-30, 0.5 mm, electrically insulating, rated 150 C or more, cut to the board's outline (notch and holes), compressed to 0.4 |
| Power board outline | Ø50.0 disc, 1.6 mm (1.44 to 1.76), centred on the axis, with the notch of B2 |
| Power board in the CAD frame | bottom face z 45.9, top face z 47.5. **KiCad frame: origin at the outline's bottom-left corner, so CAD x = X - 25.0, CAD y = Y - 25.0, top side up** |
| Mounting | three Ø3.2 plain holes at r 21 at 90, 210 and 330 degrees: KiCad (25.0, 46.0), (6.81, 14.5), (43.19, 14.5). No copper within 1.0 mm of a hole (on both faces: the countersunk screw's shank and the nut's washer); **no part within r 5.0 of a hole centre on the top face** (nut driver). Screws: M3 × 10 countersunk A2 from below, nylon washer, nylon-insert nut |
| Bottom side | no parts (Economic assembly, top side only); thermal vias under the boost |
| Top-side envelope | **cylinder r 25.5, z 47.5 to 59.5**: every part, mated plug, wire and wire bend inside it |
| Connectors | all mated from above or from the centre side (B1). E2-J1 12-way XH vertical near +y (B3). E2-J2 blower, E2-J3 thermostat, E2-J4 sensor tab, E2-J5 exhaust probe, E2-J6 Module W port, E2-JP1: anywhere inside the envelope; their wires arrive through the notch at 270 degrees |
| Neck bore | Ø52.0 (r 26.0) from z 45.5 to 60.0 |

### IF-7 Wire paths in the drum

| Wire | From | Path | Length needed (est.) |
|---|---|---|---|
| Blower, 4 leads | the blower (exit UNCONFIRMED) | lobes to the -y lobe (270), up, crawl space (z 43.5 to 45.5, r 29 to 40) at 270, notch | 220 mm |
| Fire thermostat, 2 leads | the diffuser ramp at 200 degrees | grommet in the diffuser's side wall at 240 degrees (r 52, z 25), -y lobe, crawl space, notch | 200 mm (M4) |
| Exhaust probe BP-04 | its bead at the seam entry (r 55.2, 180 degrees) | same as the thermostat; the plug end goes to E2-J5, the spare lead is coiled in the -y lobe | 1 m (as bought) |
| Sensor-tab cable, 3 wires (BP-34) | E3-J1 in the -y lobe | up, crawl space, notch | 120 mm |
| 12-way cable BP-35 | E2-J1 (+y) | straight up, head floor slot (+y), E1-J2 | 150 mm |
| Cell probe BP-04 | taped to the pack's middle | in the head beside the pack | 1 m (as bought, coiled) |

The crawl space is closed from the diffuser by a rib on the drum top's underside along the blower's -x top
edge, so the exhaust does not reach the neck.

---

## 3. Head (puck group) and the head board M-E01

| Item | Value |
|---|---|
| Head shell M-G01 | Ø86.0 outside, inside Ø83.0, underside z 60.0, side wall top z 86.4; top of the head (top cap and button) **z 89.5 = 162.5 above the pan rim** (target 163, ruling 8) |
| Neck to head | four M3 × 8 from inside the head, through the head floor, into captive nuts in four lugs of the neck at r 31, angles 45, 135, 225, 315 degrees, z 56 to 60 |
| Floor | z 60.0 to 61.5, with the cradle ribs and the cable slot x -10 to +10, y +13 to +22 (B6) |
| Battery pack BP-03 | envelope Ø20.0 × 71.0 along x from x -39.0 to +32.0, axis at y 0, z 72.5 (bottom z 62.5 on 1.0 mm foam); its leads leave the +x end and bend inside **x 32 to 40, \|y\| < 10** |
| Head board outline | Ø82.0 with a flat at y +40.6 (board job), 1.6 mm. **KiCad frame: CAD x = X - 41.0, CAD y = Y - 41.0, top side up** |
| Head board in the CAD frame | bottom face z 84.0, top face z 85.6 (B5) |
| Mounting | four Ø3.2 at r 37 at 60, 120, 240, 300 degrees (board job): KiCad (59.50, 73.04), (22.50, 73.04), (22.50, 8.96), (59.50, 8.96). Shell posts Ø7 under each hole, from the floor to z 84.0; keep-out Ø8 round each hole on both sides |
| Top side | parts 1.5 mm or less (z 87.1); the top cap's underside at z 88.0 |
| Bottom side over the pack | strip \|y\| < 11, x -40 to +41: no part except flat parts 0.5 mm or less and the board thermistor (on a 1.5 mm gap pad onto the pack); a polyimide sheet over the strip. Gap pack top to board 1.5 mm |
| Bottom side beside the pack | parts down to z 63.0 (21.0 mm below the board), clear of the shell posts and the cable slot; **over the four neck-screw heads (dia 8 at r 31, 45/135/225/315 degrees) parts 19.0 mm tall or less** (the heads stand to z 64.5) |
| USB-C E1-J4 | HRO TYPE-C-31-M-12 on the bottom side at +y, centred x 0; **its mouth at y +41.1** (it overhangs the flat by 0.5 mm and stays 0.16 mm inside the shell's bore at its corners, so the board drops straight in), its centre z 82.4 (1.6 below the board's bottom face). Opening in the shell wall: 9.6 × 3.9 with R1.9 ends, centred x 0, z 82.4, with a 13.0 × 7.0 × 1.0 counterbore on the outside for the plug's overmould (the plug's shell then reaches 0.9 mm past the mouth's plane, inside USB-C's tolerance; est.). The board is located by its posts, not by the opening [R1] |
| Battery terminal E1-J1 | bottom side, beside the pack, inside reach of the leads' bend zone; plug mated sideways or from below inside the head |
| Button | E1-SW1 at the centre (top side); button cap M-G03 Ø44, its post onto the switch's plunger; 0.6 mm round the cap (class M) |
| BOOT and RESET | top side near +y, reachable with the top cap off |
| Light ring M-G04 | three frosted PMMA arcs, r 38.5 to 43.0: flat bottom (light-entry face) at z 86.6, outer face r 43.0 from z 86.6 to 87.6, 45-degree chamfer from (r 43.0, z 87.6) to (r 41.1, z 89.5), top land r 38.5 to 41.1 at z 89.5 (the architecture's 4 mm chamfer leaves a 0.5 mm PMMA neck under z 89.5; PMMA needs 1.5); segment centres 270 (front), 30, 150 degrees; black dividers 4 degrees wide at 90, 210, 330 degrees. **LED centres at r 39.5 on the board's top face, parts 0.8 mm tall or less, inside ±56 degrees of a segment centre** |

---

## 4. Process allowances used at these interfaces

From `fits.py` (R1 section 6): MJF to MJF moving 0.6 per side, static 0.3, holes ±0.3, M3 clearance Ø3.5,
captive M3 nut pocket 5.8 across flats × 2.7 deep (nylon-insert nut 4.3 deep); machined parts ISO 2768-m
with critical callouts ±0.05; sheet parts M3 holes Ø3.4; boards 1.6 ±10 %, outline ±0.2 (JLCPCB, recalled).

## 5. Open interface items (each closes when its fact arrives)

1. Blower STEP and drawing (gate G2): outlet end and size, inlet diameter and offset, lead exit, true
   outline. The diffuser vanes (if test A7 asks for them) are drawn after G2.
2. Pluggable terminal heights with plug and wire (board jobs): the 12.0 mm envelope of B3.
3. KSD9700 lead length (M4).
4. Battery pack's real outline and lead exit (gate G3).
5. Module W (order 2): its lower drum and drum top are new parts; the plate, power board, neck-to-head,
   head and the lid-group interfaces IF-1 to IF-4 stay.
