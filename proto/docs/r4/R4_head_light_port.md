# Round r4: the head's light and its USB-C port (design definition)

30 November 2026. Starts from the lead's baseline `R4_head_baseline.md`; every change of a baseline number is marked
**CHANGED** with its reason. Frame: lid frame of `proto/cad/p1/params.py`: r from the axis, z up, mm; angles
counter-clockwise from +x seen from above; +y (90 degrees) is the back with the USB-C port; 270 degrees faces the cook.
"(est.)" = estimate. "UNCONFIRMED" = nobody has confirmed it. Nothing here has been built. Status: finished for review (30 November 2026). Scripts, their outputs and
pictures: `proto/docs/r4/head/light_*` and `port_*`.

# Part A. The light

## A1. In plain words

- The light is a white band, 2.0 mm wide, on the 45 degree chamfer of the head's top edge: three arcs of 70 degrees
  (right, left, front), with a thin black line above and below each. The back, over the USB port, stays black.
- Under each arc the board's six LEDs sit in a shallow white trough (the **tray M-G06**, one white printed part screwed
  down with the board). The cap's top plate, lined with aluminium foil tape, is the trough's roof. The light leaves
  sideways through a **window segment M-G08**: a small milky-white printed bar pressed into a slot of the cap from inside.
- **The trough is only 1.2 mm high, so light does not travel far along it.** The script says: a plain trough would be
  about 15 times brighter at a white LED than half-way between two white LEDs (15 mm apart, where the amber and the red
  LED sit). The lead's first estimate of 3 to 1 was too kind.
- Two cheap measures bring this down to **about 2.5 to 1 (est.; 2.2 to 4.1 over the tolerances studied)**: a low white
  wall (baffle) between each white LED and the window, and a window wall that is 1.2 mm thick in front of the white LEDs
  and 0.45 mm thick in the gaps. **The target of 2 to 1 is not quite met in the calculation.** With a **white solder
  mask** on the head board (an order option, no new layout) the calculation gives 2.0 to 1. That is question 1 for the
  lead.
- The price of evenness is light: only about 2.6 % of the white LEDs' light leaves the window (est.). At the board's
  2.5 mA per LED the band has about 200 cd/m2 (like a phone screen at half brightness): clear indoors, weak beside a
  sunny window. Recommended: 5 mA per LED for 5 s after every button press, then 2.5 mA.
- Amber and red each show as a short soft dash (about 3 mm long at half brightness) in the middle of a gap.
- Both printed parts are home-printed in **plain white PETG** (one spool). JLC3DP has no process that makes a 0.4 mm
  white floor or a 0.45 mm milky wall and also stands 70 C (section A3).
- **CHANGED from the baseline:** the window is three identical segments, not one ring on a hoop (a ring cannot get into
  the cap: A2.4); the tray's inner wall stands at r 34.5 to 35.3, not r 33 (the ballast resistors are there: A2.2);
  baffles and a graded window are both needed, not either.

## A2. Section of the light chamber, the tray M-G06 and the window M-G08

### A2.1 What was measured on the model (`light_measure.py`, coloured board model)

| Item | Measured |
|---|---|
| LEDs D1 to D18 | centre r 36.10; body with pads 1.67 along the ring x 0.96 radial (r 35.62 to 36.58); modelled 1.10 tall (top z 53.00); 0.8 nominal UNCONFIRMED |
| LED angles | right 330, 342, 354, 6, 18, 30; left 150 to 210 the same way; front 240, **249**, 264, 276, 288, 300 |
| Ballast resistors R101 to R118 | 0603, 0.45 tall; centre r 33.30 (r 32.82 to 33.78), three at r 33.70 (R115, R116, R117: to r 34.18); R113 at 241.5 and R114 at 236.0 degrees |
| Other parts on the top face beyond r 32 | none |
| Board | top z 51.90, edge r 37.30 |

### A2.2 The section in a lit arc (r, z), stationary parts

| Part | r | z | Note |
|---|---|---|---|
| Tray inner wall | 34.5 to 35.3 | 51.9 to 53.2 | **CHANGED** (baseline: about r 33). The resistors lie at r 32.8 to 34.2; the wall stands in the 1.4 mm between them and the LEDs' pads. White face 0.3 behind the LEDs |
| Tray floor | 35.3 to 38.2 | 51.9 to 52.3 (0.4) | Overhangs the board's edge by 0.9; ends 0.3 inside the cap's bore |
| Openings in the floor | 35.3 to 36.9 | through | 2.3 along the ring x 1.6 radial at every LED (at 249 degrees for D14) |
| Baffle (new) | 36.9 to 37.5 | 52.3 to 53.2 | One in front of each white LED, 6.0 mm long (3.0 each side). None at amber and red |
| End walls | 34.5 to 37.5 | 51.9 to 53.2 | From 35.8 to 37.0 degrees each side of the group's centre; floor only from r 37.5 to 38.2 |
| Hoop between the chambers | 34.5 to 35.3 | 51.9 to 52.5 | Runs all round (also across the back): one closed ring |
| Four screw lugs | dia 6.5 at (+-24.7, +-24.7) | 51.9 to 53.2 (1.3) | Countersunk 90 degrees for the M2 x 6 flat head 92125A052 (head 4.0 x 1.2), head flush to 0.1 under; they sit on the hoop |

### A2.3 The section in a lit arc, parts that turn with the cap

| Part | Shape | Note |
|---|---|---|
| Foil roof | Aluminium foil tape on the plate's underside (z 53.6), about 0.1 thick (UNCONFIRMED), so the roof is at z 53.5; r 33.5 to 37.6, +-36 degrees | Three strips per cap |
| Window slot in the cap | A band on the chamfer face from 0.55 to 2.55 mm above the chamfer's lower edge (2.0 wide), +-35.0 degrees. Both long lips are square to the chamfer face: upper lip from (38.20, 54.20) to (37.60, 53.60); lower lip from (39.61, 52.79) to (38.50, 51.68) | The lower lip cuts a 0.72 x 0.72 corner off the top inside edge of the cap's wall in the lit arcs (request M-1) |
| Black lines | 0.55 of black chamfer below the band and 0.56 above | As the V2 picture's "shadow gaps" (halo_gap 0.6) |
| Window segment M-G08 | Outer face on the chamfer, 0.1 under flush. Inner face parallel to the chamfer at the wall thickness t: **1.2 mm, dipping to 0.45 mm at +-18 degrees** (cosine ramp, 10 degrees each side). Inside the bore (r under 38.5) nothing of it lies inside r 37.8 below the roof or below z 52.6 | Thickness measured square to the chamfer. Where the r 37.8 limit cuts it (the band's upper third in front of the white LEDs) the wall is 0.6 to 0.9: the band may be a little brighter along its upper edge there (est.) |
| Slot ends | Cut at 45 degrees, so the slot is longer inside than outside | The segment's ends seat on them: the stop that sets it 0.1 under flush |

Picture of both sections: `head/light_sketch_section.png`.

Chamfer (unchanged): 45 degrees x 2.2, from (40.0, 52.4) to (37.8, 54.6). The inside corner of the cap is only 0.21 mm
from the chamfer face at (38.5, 53.6): in the two bridges and at the back the corner needs a 45 degree fillet from
(37.39, 53.6) to (38.5, 52.49), which gives 1.0 mm of nylon (request M-2).

### A2.4 Why three segments and not one ring (CHANGED)

The window must cross the cap's wall: its outer face reaches r 40.0, but the cap's bore is r 38.5 and the wall stands
under it. A rigid ring cannot be lifted into the cup and cannot move outward at three places at once. A single segment
can: it goes in from inside, square to the chamfer (up and outward at 45 degrees), 1.6 mm of travel. So M-G08 is **three
identical, symmetric segments** (they fit any slot, either way round). They replace the three light arcs one for one.

### A2.5 Clearances (`light_section.py`: mock-up solids against the board model; smallest distances)

| Between | Distance | Limit |
|---|---|---|
| Tray and any LED (wall, floor opening, baffle) | 0.34 | 0.3 or more |
| Tray and any ballast resistor | 0.39 | 0.3 or more |
| Turning parts (foil roof, window) and any LED (1.10 tall) | 0.50 | 0.3 or more |
| Turning parts and the tray, all round (the cap turns over it) | 0.30 | 0.3 or more |
| Window's inner face and a baffle's outer face (r 37.8 / 37.5) | 0.30 | 0.3 or more |
| Tray floor's edge and the cap's bore (r 38.2 / 38.5) | 0.30 | 0.3 or more |
| Lug top and the plate's underside (z 53.2 / 53.6) | 0.40 | 0.3 or more |

No direct line runs from an LED's top to the window: a line over the baffle's two top corners would have to rise
1.25 mm per mm and meets the roof first (0.8 tall LED; a 1.1 tall LED is 0.2 under the baffle's top: still blocked).

## A3. Materials and processes

Head temperature: 60 to 70 C in use. Reflectance and transmission figures are estimates from general knowledge of
these materials (no data sheet was read here; no web search was allowed): all UNCONFIRMED until the bench test (A6).

**Tray M-G06 (white; thin floor 0.4, baffles 0.6, walls 0.8):**

| Option | Reflectance (est.) | Softens | Smallest wall | Price, one lid (est.) | Verdict |
|---|---|---|---|---|---|
| JLC3DP white nylon (laser-sintered PA12; listing UNCONFIRMED, research R1 found only grey and black nylon) | 0.80 to 0.85 where 1 mm thick; a 0.4 floor lets light through to the black board | above 140 C | 1.0 (R1 section 1.1) | 3 USD | Floor and baffles are under the smallest wall: **no** |
| JLC3DP white resin (SLA) | 0.80 | 45 to 70 C (R1 section 1.2) | 0.8 | 2 USD | Softens at the head's temperature under the screw heads: **no** |
| Home-printed white PETG | 0.85 where 0.8 thick; about 0.78 for the 0.4 floor on a black board | about 80 C (glass transition); creeps slowly under load from about 65 C | 0.4 (one bead) | 0.10 USD of filament | **Chosen.** Flat on the bed, no supports |
| Home-printed natural PETG | 0.3 (it is nearly clear) | as above | 0.4 | 0.10 USD | Not white: **no** |

Risk kept: the lugs are clamped under the four M2 screws at up to 70 C and PETG can creep there (C6 risk 3). The
heat-proof alternative is white ASA filament (softens near 100 C; needs a closed printer).

**Window segment M-G08 (must scatter, and its transmission must depend on thickness):**

| Option | Transmission at 0.45 / 1.2 mm (est.) | Softens | Smallest wall | Price, one lid | Verdict |
|---|---|---|---|---|---|
| JLC3DP translucent resin (8001, as the founder's clear lid) | 0.85 / 0.85: nearly clear, frosted faces | 45 to 70 C | 0.8 | 3 USD | Thickness does not grade it; the foil, the baffles and the LEDs' mirror images show through as shapes: **no** |
| JLC3DP white nylon, thin | 0.30 / 0.14 (not printable at 0.45) | above 140 C | 1.0 | 3 USD | Would be the best diffuser, but only 0.8 to 1.25 mm fits: grading 1.4 to 1 instead of 2.2 to 1, and half the brightness. **Fallback only** |
| Home-printed natural PETG | 0.85 / 0.80 | about 80 C | 0.3 | 0.05 USD | Too clear, as the resin: **no** |
| Home-printed white PETG | 0.36 / 0.16 (model: T = 1 / (1 + t / 0.25 mm)) | about 80 C; the part carries no load | 0.3 (two layers of 0.15) | 0.05 USD | **Chosen.** Printed with the chamfer face on the bed: the graded thickness is the number of layers (3 to 8 layers of 0.15) |

**Filament to buy (purchase list line 30): plain white PETG, 1.75 mm, 1 kg** (about 20 to 25 USD, est.). Solid opaque
white; not "translucent", "silk", "matte", "marble" or fibre-filled. Brands differ in how milky they are: the bench
test's step card (A6) sets the two thicknesses for the spool bought. Cost of the light's parts for one lid: under
1 USD against about 5 USD for the three r3 resin arcs (est.): the ruling "costs no more" is met.

## A4. The optics (Monte Carlo, `light_mc.py`)

**Method.** One LED group, unrolled along the ring. 100 000 rays leave the top of each lit LED as from a Lambertian
emitter. White faces reflect diffusely (0.85). The foil roof reflects 0.85, 60 % of it mirror-like. The floor's
openings show the black board (0.10); LED bodies 0.45; black nylon 0.05. Every clearance a turning cap needs (0.3
over the walls, 0.3 between floor and bore) is counted as lost light. The window sends on T = k / (1 + t / 0.25 mm),
sends the rest back diffusely, and its light is counted per mm of ring with a blur of half the wall thickness.
"Brightest to darkest" is taken between the outer white LEDs (+-30 degrees) after a 1 mm running mean. The model is
a ratio study: no part of it has been measured.

| Case | Light out (share of the LEDs' light) | Brightest : darkest | Brightest at / darkest at |
|---|---|---|---|
| 1 Plain chamber, 1.0 window, no baffle | 7.2 % | **14.5** | a white LED / mid-gap (amber, red) |
| 2 Baffles only | 2.7 % | 5.3 | white LED / mid-gap |
| **3 Chosen: baffles + window 1.2 / 0.45** | **2.6 %** | **2.5** | the middle pair of white LEDs / mid-gap |
| 3a tray reflectance 0.78 | 2.1 % | 2.8 | |
| 3b tray reflectance 0.90 | 3.1 % | 2.4 | |
| 3c roof 0.2 lower (chamber 1.0 high) | 2.1 % | 3.7 | |
| 3d roof 0.2 higher (chamber 1.4 high) | 3.2 % | 2.2 | |
| 3e LEDs 1.1 tall instead of 0.8 | 2.7 % | 4.1 | white LED: more light passes over the baffle |
| 3f window clearer (0.40 mm) / 3g milkier (0.15 mm) | 3.5 % / 1.8 % | 2.9 / 2.4 | |
| 3h roof painted white (0.75) instead of foil | 1.9 % | 3.1 | |
| 3i roof left black over the baffles | 1.3 % | 3.1 | tried, rejected |
| **4 Chosen + white solder mask, tray without floor (chamber 1.6 high)** | **3.0 %** | **2.0** | |

Picture: `head/light_mc_profile.png` (the profiles and the window's thickness along the arc).

**Honest result.** The chosen design gives about 2.5 to 1 (est.), not the 2 to 1 asked; within the tolerances studied
it lies between 2.2 and 4.1. What remains is a 2 mm long brighter place in front of each white LED (light that passes
over the baffle through the 0.3 turning clearance) on an otherwise flat band (the picture shows it). There is **no
point of light**: no LED is in direct view of the window and the wall is milky. The two things that hurt most are a
lower roof and a taller LED: the bench test and the first boards decide whether the baffles should grow to 53.3.
The chamber height is fixed by the head's height (top z 54.6, plate 1.0, board 51.9): it cannot grow in this design
except by the white solder mask (question 1).

**Share that leaves the chamfer: 2.6 %** (est.; 1.8 to 3.5 %). Where the rest goes: roof 21 %, tray 22 %, the gap over
the inner and end walls 20 %, floor openings 15 %, LED bodies 15 %, window and cap 5 %.

**Brightness in daylight (est.).** White LED KT-0603W: 360 mcd at 5 mA (R8 3.6), so about 180 mcd and 0.57 lm at
2.5 mA; four LEDs 2.26 lm; 2.6 % of it is 0.059 lm from a band of 47 x 2.0 mm = 95 mm2: about **200 cd/m2**. For
comparison, the unlit white band in a 500 lux kitchen shows about 60 to 80 cd/m2 and the black cap about 8: lit is
about 3.5 times unlit: plain to see. Beside a sunny window (5000 lux) lit is only 1.3 times unlit: hard to see.
**Recommended current: 5 mA per white LED (20 mA at the port, about 400 cd/m2) for 5 s after every button press or
change of state, then 2.5 mA.** Heat: one group at 5 mA is 66 mW, at 2.5 mA 33 mW; three groups held at 2.5 mA are
0.10 W, inside the head's 0.3 W (brief 10.19 item 5). The driver's limit and its headroom at 5 mA with the 33 ohm
ballasts are UNCONFIRMED (firmware job reads the AW9523B data sheet; C6 risk 5).

## A5. Amber and red, the look unlit, light leaks

**Amber and red** stand in the middle of the two gaps, behind the thinnest part of the window and without a baffle
(a baffle there would darken the white band's weakest place). Script cases 5 and 6: 11 % of the LED's light leaves; the
lit patch is **3.2 mm long at half brightness**, with a faint tail of about 8 mm. Brightness at 2.5 mA about 100 to
150 cd/m2 at the patch's centre (est.; the amber and red LEDs' intensities are UNCONFIRMED): about as bright as the
white band. What the cook sees:

| State | Light |
|---|---|
| Low / Medium / High | one / two / three white arcs: front first, then right, then left (firmware may choose the order) |
| Charging | a slow amber pulse of the front dash; all three amber dashes steady when full |
| Low battery | the front red dash, slow blink, over the white arcs |
| Change filter | three amber dashes, steady, for 10 s after switching on |
| Fault | three red dashes, fast blink; no white |

A dash is a short mark, not an arc: this is deliberate (status marks differ from speed arcs), and it is what one LED
can light.

**The look unlit.** Three white bands, 2.0 x 47 mm, each between two black lines, on the black chamfer; black bridges
of 20 degrees at 225 and 315 degrees and a black back of 110 degrees. They read as three segments, like the V2
picture's three-part halo. Decided: **white arcs where the light is, black where it is not.** The alternative, a
fourth unlit white band over the USB port to close the ring, is not taken: the port's opening cuts into the chamfer
there, the cap would lose the only quarter where its top plate is joined to the wall without a slot, and a band that
never lights looks broken beside three that do. A smoke-grey window that looks black when off would swallow most of
the light (2.6 % is all there is).

**Light leaks.**

| Path | Finding |
|---|---|
| Through the cap's top plate | 1.0 mm of black MJF nylon plus foil: opaque (est.; black MJF PA12 is carbon-loaded) |
| Through the thin tip of the plate's lip above the band | Black nylon down to about 0.3 mm at the tip: a faint glow line is possible (UNCONFIRMED); bench test step 5 looks for it |
| Over the end walls into the bridges, and on to the next (unlit) arc | 0.3 gap, then 12 mm of black channel and a second end wall: under 1 % of the lit arc's brightness (est.) |
| Down the 0.3 gap between tray and bore to the head's underside | 15 mm between two black walls: nothing visible (est.) |
| Out of the USB port | The lost light inside the head meets only black parts; the port is closed by its shroud (B2) |
| Into the window's slot lips | Black, absorbed; this is part of the 5 % "window and cap" loss |

## A6. Holding, printing, bench test

**Tray M-G06.** One closed ring: hoop, three chambers, four lugs, and the pads for the top plate on spokes (their
places come from the mechanics definition: request M-5). It is located by its four countersunk holes on the four M2
flat-head screws (the countersinks centre it within about 0.1) and held by them together with the board (lug 1.3 +
board 1.0, so 3.7 mm of thread in the insert, as the baseline). Printed flat, floor on the bed, 0.2 layers, no
supports; baffles are 0.6 wide (one wide bead or two thin ones). 0.33 cm3, 0.4 g.

**Window segments M-G08.** Each goes into its slot from inside the cap, before the cap goes on the head. It stops on
the slot's two 45 degree ends, 0.1 under flush. Two crush ribs (0.1 proud) on each long side grip the slot's lips.
Once the cap is on, the tray's floor and baffles stand 0.3 behind it: it cannot come out of its slot (it would need
1.6 mm). Not glued. Printed with the chamfer face down on a textured bed sheet (that face is the one seen), 0.15
layers, no supports. Keyed by shape: only the right way fits (the flat outer face is narrower than the inner).

**Bench test with a phone torch (before the boards arrive):**
1. Print the tray, three segments and the **step card** (a strip with fields 0.30, 0.45, 0.60, 0.90, 1.20 mm thick).
2. Make a small "LED": tape kitchen foil over the phone's torch and prick a 1.5 mm hole in it.
3. Step card on the hole, room dark: note the thinnest field through which the hole is no longer a point (expected
   0.45). Note the field that looks half as bright as the 0.45 field (expected about 1.2). If the spool differs, the
   two thicknesses of M-G08 are changed to these and the segments printed again (10 minutes).
4. Stick the foil strips into the cap, press the segments in, lay the tray on a black card with a 1.5 mm hole at a
   white LED's place, put the cap over it and hold the torch's hole under the card's hole.
5. Look at the chamfer from 40 cm: no point of light; the glow reaches 7 to 8 mm to each side; no glow line along the
   band's upper edge; no light from the bridges or under the head. Photograph it with the exposure locked for the record.
6. Move the hole to the amber LED's place: a soft dash about 3 mm long.

# Part B. The USB-C port

Facts (measured, `light_measure.json`): socket J4 shell x -4.47 to 4.47, z 47.59 to 50.90 (its top is the board's
underside), front at y 37.95; the board's edge at the port is y 37.3, so the socket's nose stands 0.65 in front of it.
The nose's corners are at r 38.21: **0.29 mm inside the cap's bore** (r 38.5), and the cap now turns past them
(request M-3).

## B1. The opening, the chamfer above it, the cover M-G07 and its tether

- **Opening in the cap's wall:** a stadium 13.2 wide x 7.3 tall, centred on the socket (z 49.25): z 45.6 to 52.9.
  That is the plug's largest body (12.35 x 6.5) plus 0.4 a side nominal, 0.25 with the print's tolerance
  (**CHANGED** from r3's 13.4 x 7.5: "snug", brief 10.19 item 4). Outer edge rounded R0.5 as r3.
- **A seated plug's body stops at the bore:** its face comes to y 38.5 (0.5 from the socket's front). So the plug's body
  needs room only in the wall's thickness; behind the wall only the plug's metal tongue goes on, into the socket.
- **Where it meets the chamfer:** the plug's body reaches z 52.5 and the chamfer starts at z 52.4, so the opening's top
  must run into the chamfer: 0.5 mm high over the middle 6 mm, less toward the round ends. It reads as the top of the
  port's rounded frame. The cover's face carries the same chamfer, so with the cover in the chamfer line is unbroken.
  The chamfer at the back is black nylon (no window, A5).
- **Cover M-G07 (TPU 95A, black):** a stopper 13.2 x 7.3 (printed 0.1 large a side) and 1.5 deep: exactly the wall's
  thickness. Its outer face follows the cylinder and the chamfer, 0.1 under flush. Its inner face is flush with the
  bore: **nothing of it reaches inside r 38.5** (**CHANGED**: the r3 stopper went 0.55 further in). Fingernail scallop
  6 x 1.0 x 0.8 in the top edge (**CHANGED** from the lower edge: the nail comes down the chamfer; the lower edge now
  carries the strap).
- **Tether:** a strap 4.0 x 0.5 x 7 from the stopper's lower inner edge lies in a **notch 4.4 wide x 2.5 deep in the
  opening's lower edge**; behind it an **anchor flange 8.4 x 3.0 x 0.45** lies in a **recess 9.0 x 3.4 x 0.5 deep in the
  wall's inner face** (1.0 mm of wall stays). The flange is wider than the notch: the cover cannot be lost. Open, the
  cover hangs under the port on its strap, clear of the plug. (**CHANGED**: the r3 toggle bar, 1.2 thick, lay behind the
  wall. On a cap that turns there is only 0.3 mm behind the wall.)
- **Must the cover be out while the cap turns? No.** Stopper, strap and flange lie wholly within the wall's 1.5 mm and
  turn with the cap. The cover is fitted into the cap on the bench and stays there. **A plugged-in cable must be out:**
  its tongue is in the socket (which stays) and its body in the opening (which turns), so the cap will not turn at
  all: this locks itself and cannot be got wrong. The assembly guide says "unplug before you open the head".

## B2. The shroud round the socket's shell, and the order of assembly

Picture: `head/port_sketch.png` (section at x = 0 and plan at the socket's height).

The shroud is one closed shape, part of the head base M-G01 (black MJF nylon):

| Feature | Size | Note |
|---|---|---|
| Front block | x -9.0 to 9.0; from y 34.5 to a front face on r 38.2 (0.3 inside the bore); from the base's floor (z 38.5) to the board's underside (z 50.9) | Its back stands 0.55 in front of the diode D20 and the chip U5 under the board (they end at y 33.95). Its face follows the bore, so the cap turns past it. It runs down to the floor because the strap notch would otherwise show the pack (B3, first run) |
| Channel for the shell | x -4.62 to 4.62 (shell 8.94 + 0.15 a side), from z 47.44 (0.15 under the shell) up, open at the top, from y 29.0 to the front | The board with its socket comes down into it; the board is its lid |
| Cheeks, shelf, back web | cheeks x 4.62 to 5.62 each side, y 28.0 to 34.5, to z 50.5; shelf 1.0 thick under the shell; back web y 28.0 to 29.0 | As r3, but the web stands 1.6 behind the socket's rear (y 30.6) so that the board can be lowered 1.2 forward. Clear of J2 and J3 (from x 6.1) by 0.48 |
| Upper band | r 37.45 to 38.2 (0.75 thick), z 50.9 to 53.3, x -9.0 to 9.0 | Stands 0.15 in front of the board's edge and hides it and everything above the board |
| Brow | the part of the upper band over the channel; its underside at z 50.90, the level of the posts' tops | Closes the window's top. With it the window is a closed frame 9.24 x 3.46 round the shell: 0.15 a side and below, 0 to 0.05 above. The socket's nose stands in the frame, 0.25 behind its face at the middle and level with it at the nose's corners |

**The order (this is how a closed frame and a board from above go together):**
1. Base, pack and wires as before. Plug the wires into the board's underside.
2. Lower the board **1.2 mm toward the front** of its final place (toward the cook's side) onto the four posts: the
   socket's nose comes down in the channel, **behind** the brow (0.65 mm clear of it at the middle, 0.43 at the corners).
3. Slide the board **back 1.2 mm** until the socket's nose is in the window and the four holes are over the inserts.
4. Tray on, four M2 screws in. The board's holes (dia 2.4) let it settle 0.2 mm each way to where the socket sits in
   its frame; the countersunk screws centre the tray.
5. Cap on from above and turned shut (mechanics definition).

`port_slide_check.py` moves the board model through this slide against the r3 base (old port surround removed) and
the pack: see B3 for its result. The base's new shapes must keep the slide free (request M-4).

The 0.75 mm upper band is under JLC3DP's recommended 1.0 mm wall for MJF. It carries no load, is 2.4 tall and stands
on the block along its whole length. Between the board's edge (r 37.3) and the bore (r 38.5) there is no room for more
with 0.15 and 0.3 of clearance. Question 2 for the lead.

## B3. Ray-cast: what can be seen through the open port (`port_raycast.py`, `port_slide_check.py`)

**Method.** The r4 shapes of this definition are built as mock-up solids (cap wall with opening and strap notch;
shroud with block, channel, cheeks, web, band and brow) and put together with the r3 solids of everything else: the
board with each of its 121 parts, the pack, the wires, the base without its r3 port surround, plate, spacers, screws.
Cover out, no plug. From 25 directions (straight on, 30 and 60 degrees to each side, each of them level, 30 and 60
degrees from above and from below) parallel lines of sight are sent through a 0.2 mm grid over the opening and the
strap notch: 92 750 lines. For each line the first solid met is recorded. A torch beside the eye lights exactly what
these lines meet, so the table serves for the torch too.

| First thing met | Lines | Share | |
|---|---|---|---|
| Cap (black nylon) | 49 217 | 53.06 % | allowed |
| Shroud (black nylon) | 25 694 | 27.70 % | allowed |
| Socket J4 (its mouth and front) | 12 088 | 13.03 % | allowed |
| Nothing: the line passes over the head, or only clips the opening's bite in the chamfer | 5 697 | 6.15 % | allowed |
| **Head board, bare underside** | **54** | **0.06 %** | **not allowed by the ruling's words** |
| Pack, wires, any part on the board, screws, base | 0 | 0 | |

**Honest result.** One thing other than the cap, the shroud and the socket is met: the board's underside, by 54 lines,
only from below (30 and 60 degrees up), through the two 0.15 mm slits beside the socket's shell. The slits are the
clearance the ruling allows (0.2 or less); the board lies on the shell, so the board itself is their roof and no shape
can hide it. What shows there is black solder mask: two black hairlines in a black frame. With a white solder mask
(question 1) they would be white: then 6 mm of the board's underside each side of the socket must be blackened with a
marker before assembly. Question 6 for the lead.

**What the first runs found and what was changed** (the script is the reason for these shapes):
- A block that began at z 44 let the strap notch show the pack, the wires, the module U1 and two collar screws: the
  block now stands on the base's floor.
- **Without the brow** (comparison case in `port_raycast_results.txt`): the board is met by 1 824 lines (1.97 %) and 30
  of its parts by another 596, among them the switch, the converter U3 and LEDs. The brow is what closes the port, and
  the brow is why the board must be slid in.
- Slide check (`port_slide_check.py`): the board model moved 1.2, 0.9, 0.6, 0.3 and 0 mm forward overlaps the r3 base
  and the pack by 0.000 mm3 at every step; pack 0.49 clear.

Not in the mock-up: the cover (it is out), the tray and segments (far from the port), and the r4 base's new posts
and latch (mechanics). The check must be repeated on the exported r4 solids (check LP-16).

# Closing sections

## C1. Parts new / changed / deleted

| Part | Status | What |
|---|---|---|
| M-G06 light tray | **new** (number reused; the r3 light arcs go) | White PETG, home-printed, 1 per lid (print 2) |
| M-G08 window segment | **new** | White PETG, home-printed, 3 identical per lid (print 8) |
| X-01 step card | **new, bench only** | Same filament; not part of the lid |
| M-G02 head cap | changed | Three window slots with 45 degree ends; corner relief and fillet (M-1, M-2); opening 13.2 x 7.3; strap notch; flange recess; foil strips |
| M-G01 head base | changed | Port shroud: block, channel, upper band with brow (replaces the r3 cheeks, web and face plate) |
| M-G07 USB cover | changed | Stopper 1.5 deep, nail scallop on top, strap with anchor flange instead of the toggle bar |
| Aluminium foil tape (purchase list) | used | Three strips 4 x 46 mm under the top plate |
| M-G06 light arcs (r3), translucent resin order | **deleted** | Replaced by the tray and the segments |

## C2. Parameter block for `proto/cad/p1/params_r4_head.py`

```python
"light_port": dict(
    # ---- light: tray M-G06 (white PETG, stationary, on the board)
    groups_deg=(0.0, 180.0, 270.0),        # centres of the three lit arcs (right, left, front)
    tray_wall_r=(34.5, 35.3),              # inner wall and hoop: between the ballast resistors (to r 34.18) and the LED pads (from r 35.62)
    tray_wall_z1=53.2,                     # top of walls, baffles, end walls: 0.3 under the foil roof (the cap turns over them)
    tray_hoop_z1=52.5,                     # the hoop between the chambers is only 0.6 tall
    tray_floor_r=(35.3, 38.2),             # floor: overhangs the board's edge (37.3), 0.3 inside the cap's bore
    tray_floor_t=0.4,                      # two printed layers; top at z 52.3
    tray_arc_half_deg=37.0,                # chamber with its end walls, each side of the group's centre
    tray_end_wall_deg=(35.8, 37.0),        # end wall, each side; full height only inside r 37.5
    led_opening=(2.3, 1.6),                # floor opening round each LED: along the ring x radial (0.3 round body and pads)
    led_r=36.1,                            # LED centres (board file)
    led_deg_front=(240.0, 249.0, 264.0, 276.0, 288.0, 300.0),   # D14 sits at 249, not 252 (board DESIGN C-9)
    baffle_r=(36.9, 37.5),                 # low wall between each WHITE LED and the window
    baffle_half_len=3.0,                   # mm each side of the LED along the ring (at r 36.1)
    white_led_deg=(-30.0, -6.0, 6.0, 30.0),   # from the group's centre; baffles stand here
    lug_d=6.5, lug_t=1.3,                  # four screw lugs at the board's holes (+-24.7, +-24.7), on the hoop
    lug_csk=(4.2, 90.0, 2.3),              # countersink dia, angle, through hole: M2 flat head 92125A052 flush to 0.1 under
    # ---- light: the cap's roof and window slots
    foil_t=0.1,                            # aluminium foil tape under the top plate (UNCONFIRMED thickness)
    foil_r=(33.5, 37.6), foil_half_deg=36.0,
    chamfer=(40.0, 52.4, 37.8, 54.6),      # r, z of its lower and upper edge (baseline, unchanged)
    win_band=(0.55, 2.55),                 # the slot on the chamfer face, mm from the chamfer's lower edge: 2.0 wide
    win_half_deg=35.0,                     # slot length at the outer face, each side of the group's centre
    win_end_taper_deg=45.0,                # slot ends: longer inside; the segment's stop
    wall_relief=0.72,                      # 45 degree cut on the wall's top inside edge in the lit arcs (the lower lip)
    corner_fillet=(37.39, 53.6, 38.5, 52.49),   # 45 degree fillet in the cap's inside corner where there is no slot: 1.0 of nylon under the chamfer
    # ---- light: window segment M-G08 (white PETG, 3 identical)
    seg_under_flush=0.1,                   # outer face under the chamfer
    seg_t_led=1.2,                         # wall thickness square to the chamfer, in front of the white LEDs
    seg_t_gap=0.45,                        # thinnest, at the dips
    seg_dip_deg=(-18.0, 18.0),             # dip centres from the group's centre (amber and red LED)
    seg_dip_half_deg=10.0,                 # cosine ramp each side of a dip
    seg_keepout=(37.8, 52.6, 38.5),        # inside the bore (r under 38.5): nothing of the segment inside r 37.8 below the roof, nothing below z 52.6
    seg_crush=(0.1, 2),                    # crush ribs: proud, number per long side
    # ---- port: opening, cover, tether
    port_open=(13.2, 7.3, 49.25),          # stadium width, height, centre z: plug body 12.35 x 6.5 + 0.4 a side
    port_edge_R=0.5,                       # round on the opening's outer edge
    cover_depth=1.5,                       # stopper = wall thickness; nothing inside r 38.5
    cover_fit=0.1,                         # printed large a side (TPU)
    cover_nail=(6.0, 1.0, 0.8),            # fingernail scallop in the TOP edge: width, height, depth
    strap=(4.0, 0.5, 7.0),                 # strap width, thickness, length
    strap_notch=(4.4, 2.5),                # notch in the opening's lower edge: width, depth
    anchor=(8.4, 3.0, 0.45),               # anchor flange behind the notch
    anchor_recess=(9.0, 3.4, 0.5),         # recess in the wall's inner face: 1.0 of wall stays
    # ---- port: shroud (part of the base M-G01)
    shroud_half_w=9.0,                     # x extent each side
    shroud_face_r=38.2,                    # front face follows the bore, 0.3 inside it
    shroud_z=(38.5, 53.3),                 # front block from the base's floor to the board's underside (50.9); band above to 53.3
    shroud_block_y0=34.5,                  # back of the front block: 0.55 in front of D20 and U5 (to y 33.95) under the board
    shroud_cheek=(1.0, 28.0, 50.5),        # cheeks beside the shell: thickness, back y, top z; shelf 1.0 under the shell
    shroud_web_y=(28.0, 29.0),             # back web: 1.6 behind the socket's rear, so the board can come down 1.2 forward
    shell=(8.94, 47.59, 50.90, 37.95),     # socket shell: width, z0, z1, front y (board model)
    shell_clear=0.15,                      # channel and window to the shell: each side and below (0.2 or less)
    band_r_in=37.45,                       # upper band's back face: 0.15 in front of the board's edge
    brow_z0=50.90,                         # brow underside = level of the posts' tops
    board_slide=1.2,                       # the board is lowered this far toward 270 degrees, then slid back
),
```

## C3. Checks the model must pass

| No. | What is measured (on the solids) | Limit |
|---|---|---|
| LP-01 | Smallest distance tray M-G06 to every part on the board's top face | 0.30 or more |
| LP-02 | Smallest distance of the cap, foil and segments to every board part and to the tray, at every 2 degrees of the cap's turn | 0.30 or more |
| LP-03 | Tray: smallest wall (floor 0.4, baffle 0.6, wall 0.8); one solid; all four lug holes over the board's holes within 0.05 | as stated |
| LP-04 | M2 flat head 92125A052 in the lug: head top 0.0 to 0.1 under the lug's top (z 53.2); thread in the insert | 3.5 or more |
| LP-05 | Segment M-G08 in its slot: outer face under the chamfer | 0.0 to 0.2 |
| LP-06 | Segment wall thickness square to the chamfer at 0, +-6, +-30 degrees / at +-18 degrees | 1.2 +-0.05 / 0.45 +-0.05 |
| LP-07 | Black chamfer below and above the band | 0.5 or more each |
| LP-08 | Cap, lit arcs: smallest nylon thickness round the slot; bridges and back: nylon under the chamfer | 1.0 or more (the two lip tips excepted) |
| LP-09 | No straight line from any LED's top face to any point of a segment (ray test) | none |
| LP-10 | Slot, segment and baffles identical in the three groups; a segment fits each slot both ways round | yes |
| LP-11 | Opening to the plug body 12.35 x 6.5 seated (face at y 38.5) | 0.35 or more all round |
| LP-12 | Cover closed: nothing of M-G07 inside r 38.5; outer face under flush | 0 inside; 0.05 to 0.15 |
| LP-13 | Shroud window to the socket's shell: sides, below / above | 0.10 to 0.20 / 0 to 0.10 |
| LP-14 | Shroud to the cap's bore at every angle of the turn; socket nose to the bore | 0.30 or more; 0.25 or more |
| LP-15 | Board lowered 1.2 mm forward and slid back in 0.3 steps: overlap with base, pack, wires, shroud | 0 at every step |
| LP-16 | Ray-cast of B3 on the exported STEP solids (25 directions, 0.2 grid) | only cap, shroud, base, socket met; the board's underside through the two slits beside the shell on 0.1 % of the lines or less |
| LP-17 | Wall left behind the anchor recess; under the strap notch | 1.0 or more |

## C4. Changed assembly steps

1. Cap, on the bench: stick three foil strips (4 x 46 mm) under the top plate over the three slots; press the three
   window segments into their slots from inside until they stop; fit the USB cover (flange through the opening, strap
   into the notch). 
2. Head: after the wires are plugged, lower the board 1.2 mm forward of its place and slide it back into the port's
   frame (B2). Lay the tray on it. Four M2 x 6 flat-head screws, gently (PETG): stop when the heads are flush.
3. Cap on and turned shut. No cable may be plugged in while the cap is turned.
4. Service: unplug, turn the cap open, lift it off. The cover and the segments stay in the cap.

## C5. Firmware rules that follow

1. White: ports LED_W_F, LED_W_R, LED_W_L. Hold level 10 mA per port (2.5 mA per LED). Show level 20 mA per port
   (5 mA per LED) for 5 s after a button press or change of state, then fade to hold in 0.5 s.
2. Amber and red: 2.5 mA each at most; never more than the white hold level, or the dash outshines the arcs.
3. Never light amber or red "to fill" a white arc: the colours do not mix in this chamber.
4. Patterns per state: table in A5. Low, Medium, High = 1, 2, 3 white arcs.
5. All LED currents fade over 0.2 s or more (a step looks harsh on a milky band).
6. Total LED heat with three arcs held: 0.10 W; never hold the show level for more than 10 s.

## C6. Risks and UNCONFIRMED

1. **Evenness 2.5 to 1 (est.), not 2 to 1**; 4.1 to 1 if the LEDs are 1.1 tall. Only a model. The bench test and the
   first boards decide; the segments and the tray can be reprinted in minutes with other thicknesses and baffles.
2. Every reflectance and transmission in A3 is an estimate. White PETG differs by brand: the step card settles it.
3. PETG lugs under the screws at up to 70 C may creep: check the four screws after the first hot run; white ASA if they
   loosen.
4. LED height (0.8 or 1.1) UNCONFIRMED (brief 10.26): with 1.1 the baffles should be 53.3 high if the stack allows 0.2.
5. AW9523B current steps and headroom at 20 mA per port with 33 ohm ballasts: UNCONFIRMED.
6. Foil tape thickness 0.1 and its reflectance 0.85: UNCONFIRMED.
7. JLC3DP's white nylon and its translucent resin's softening point: not in research R1; UNCONFIRMED.
8. The 0.75 mm upper band of the shroud is under the recommended MJF wall (question 2).
9. The socket's nose is 0.29 mm from the turning bore (M-3).
10. The plug body's largest size 12.35 x 6.5 is recalled from the USB Type-C cable specification, not re-read.
11. The slide of the board (1.2 mm) was checked against the r3 base only; the r4 base must keep it free (M-4).
12. The window's wall is thinner (0.6 to 0.9) along the band's upper third in front of the white LEDs (A2.3): the
    script does not model the band's width; the bench test shows whether the upper edge looks brighter.
13. The port's ray-cast used mock-up solids and the r3 base: it must be repeated on the r4 model (LP-16).

## C7. Requests to the other definition (mechanics)

- **M-1** In the three lit arcs (+-37 degrees) the cap's wall gets the 0.72 x 0.72 relief on its top inside edge and
  the slots of A2.3. The top plate is then joined to the wall only at the two 20 degree bridges and over the back
  110 degrees: the plate's support pads must carry a 30 N press near a slot.
- **M-2** A 45 degree fillet in the cap's inside corner, (37.39, 53.6) to (38.5, 52.49), in the bridges and at the back.
- **M-3** The socket's nose is at r 38.21: keep the bore at r 38.5 or more over the angles the port's wall sweeps, and
  say which way the cap turns (the shroud is symmetric; either way works).
- **M-4** Keep the board free to be lowered 1.2 mm toward 270 degrees and slid back: no post pin, rib or wall within
  1.5 mm in front of any underside part of the board above z 45, and flat post tops. The shroud's front block stands on
  the base's floor below z 44 (x -9 to 9, y 34.5 to r 38.2): keep that place free. The supply wires' path (r3: to
  y 28.7) must stay in front of the back web (y 28.0).
- **M-5** Give the places (r, angle, diameter) of the top plate's support pads; they hang on spokes 1.5 x 0.6 from the
  tray's hoop. Keep cap lugs, stop and latch out of the anchor recess (x -4.5 to 4.5, z 42.2 to 45.6 at the port).
- **M-6** Tray lug tops are at z 53.2 with the screw heads flush: the plate's underside (53.6) clears them by 0.4 while
  turning; nothing of the cap may hang lower over r 31.5 to 38.4 at 45, 135, 225, 315 degrees.

## C8. Questions for the lead

1. **White solder mask on the head board?** It is an order option (colour), not a new layout. The tray then needs no
   floor, the chamber is 1.6 instead of 1.2 high, and the calculation gives 2.0 to 1 and 3.0 % of the light (case 4)
   instead of 2.5 to 1 and 2.6 %. It changes the board model's colour again and the tray (parameter: no floor between
   wall and baffles). **Recommendation: yes, if the boards are not yet ordered**; the tray with a floor stays the design
   until the lead rules. One drawback: the board's underside would show white in the port's two hairline slits (question 6).
2. **The shroud's upper band is 0.75 mm thick** (MJF recommended 1.0). **Recommendation: accept** (no load, short,
   supported along its length). The alternative is a lintel on the cap, which leaves a 0.3 mm seam above the socket
   through which the board's edge can be seen (B3, comparison case).
3. **Three window segments instead of one ring** (A2.4), home-printed with the tray in white PETG instead of a JLC
   part. **Recommendation: accept**; the purchase list's line 30 becomes one spool of plain white PETG.
4. **Evenness of about 2.5 to 1 in the calculation.** **Recommendation: accept for the first build**, with the bench
   test as the gate before the cap is ordered: if the test shows worse than about 3 to 1, lengthen the dips or raise the
   baffles first; the cap's slots do not change.
5. **Higher white current for 5 s after a press (5 mA per LED).** **Recommendation: yes.**
6. **The board's underside shows as two 0.15 mm hairlines beside the socket, from below only** (B3: 54 of 92 750
   lines). **Recommendation: accept with the black solder mask** (black on black); it cannot be closed by shape while
   the ruling's 0.15 to 0.2 clearance to the shell stands. With a white mask: blacken that strip by hand.
