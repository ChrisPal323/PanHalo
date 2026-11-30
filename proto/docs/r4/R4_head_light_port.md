# Round r4: the head's light and its USB-C port (design definition)

**Revision B, closed (30 November 2026).** Revision A went through three reviews (`R4_head_review.md`,
`R4_head_review_physics.md`, `R4_head_review_hands.md`); every finding is settled in `R4_head_closing.md` and the
lead's rulings of brief 10.31 (white solder mask, white PETG tray and segments, baffles and graded window, the bench
test, the 0.75 band) are applied. The model follows this revision. Nothing here has been built.

**What changed from revision A (short record):**

| Topic | Revision A | Revision B | Why |
|---|---|---|---|
| Board colour | black mask; tray with a 0.4 floor | **white solder mask** (10.31 item 7); the tray has **no floor**, only short floor strips that hold the baffles | 10.31 item 7 |
| Tray walls and baffles | to z 53.2 (0.3 under the foil) | **to z 53.4** (0.1 under the foil): the cap's plate rests on the same part's pads, so the gap over them need not be a printed fit | Recomputation: light lost over the walls falls from about 20 % to 8 % |
| Window segment | modelled 1.2 thick in front of the whites, 0.45 at the dips | its inner face at r 37.8 from **z 51.9** (no tray floor below it) to the roof: **0.68 to 1.81** square to the chamfer, as the slot really gives; dips **0.45** with a +-12 degree ramp | Physics F7: the slot cannot give a uniform 1.2 |
| Evenness stated | 2.5 to 1 (2.0 with the white mask) | **3 to 6 to 1 in the more pessimistic model, about 2 to 1 in the definition's; a beaded band is likely in the first build; tuned on the real board by reprinting the PETG parts** | Physics F7, general review 6, own recomputation (`head/light_mc_closing.py`) |
| Baffles | treated as opaque | 0.6 mm white PETG lets about 29 % through (est.): the model now counts it; a foil strip on their window side is the tuning option | Found in this revision |
| Brow over the socket | underside z 50.90 | **z 50.95** with a 0.3 x 45 degree lead-in on its back lower edge | General review 8 |
| Cover | notch under the opening stays open | the cover's face carries a **tongue** that fills the strap notch | General review 14, hands review 7 |
| USB-side mask strip | - | the board's underside strip and its edge over the socket blackened with a marker (white mask) | 10.31 item 7, general review 8 |
| TPU parts | "order sheet" | home prints only (JLC3DP's TPU smallest wall 1.2) | General review 13 |

Starts from the lead's baseline `R4_head_baseline.md`; every change of a baseline number is marked **CHANGED** with
its reason. Frame: lid frame of `proto/cad/p1/params.py`: r from the axis, z up, mm; angles counter-clockwise from +x
seen from above; +y (90 degrees) is the back with the USB-C port; 270 degrees faces the cook. "(est.)" = estimate.
"UNCONFIRMED" = nobody has confirmed it. Scripts, their outputs and pictures: `proto/docs/r4/head/light_*` and `port_*`
(revision B adds `light_mc_closing.py` and `light_mc_tune.py`).

# Part A. The light

## A1. In plain words

- The light is a white band, 2.0 mm wide, on the 45 degree chamfer of the head's top edge: three arcs of 70 degrees
  (right, left, front), with a thin black line above and below each. The back, over the USB port, stays black.
- Under each arc the board's six LEDs sit in a shallow channel: the board's own **white solder mask** is its floor
  (10.31 item 7), the white printed **tray M-G06** its inner wall, end walls and low baffles, and the cap's top plate,
  lined with aluminium foil tape, its roof. The light leaves sideways through a **window segment M-G08**: a milky white
  printed bar pressed into a slot of the cap from inside.
- **The channel is only 1.6 mm high, so light does not travel far along it.** Two independent Monte Carlo models
  disagree by a factor of two: the definition's gives about 2 to 1 between the brightest and the darkest place of a lit
  arc; the physics review's model, with the same white mask, gives 3 to 1 if the baffles were opaque and **5 to 6 to 1
  because 0.6 mm of white PETG lets about a third of the light through**. Honest expectation for the first build: **a
  band that is visibly brighter in front of each of the four white LEDs and dimmer between them**, "a string of soft
  beads", no point of light. The four white LEDs of a group also share one current source; their own spread can add
  up to about 1.3 times.
- **It is tuned on the real board, not by calculation:** the tray and the segments are home prints of ten minutes; a
  foil strip on the baffles' window side, the baffles' height and the dips' thickness move the brightest place from
  the LEDs to the gaps. The cap (the part that is ordered) does not change for this.
- At the board's 2.5 mA per LED the band shows about 160 to 500 cd/m2 (est., depending on the tuning): plain to see
  indoors, weak beside a sunny window. Recommended: 5 mA per LED for 5 s after every button press, then 2.5 mA
  (10.31 item 8).
- Amber and red each show as a short soft dash (about 2.5 to 3 mm long) in the middle of a gap. Set their currents by
  eye on the first board: per unit of light they are many times brighter per mm than the white band.
- Both printed parts are home-printed in **plain white PETG** (one spool).
- **CHANGED from the baseline:** three identical segments, not one ring (a ring cannot get into the cap: A2.4); the
  tray's inner wall stands at r 34.5 to 35.3, not r 33 (the ballast resistors are there); baffles and a graded window
  are both needed.

## A2. Section of the light chamber, the tray M-G06 and the window M-G08

### A2.1 What was measured on the model (`light_measure.py`, coloured board model)

| Item | Measured |
|---|---|
| LEDs D1 to D18 | centre r 36.10; body with pads 1.67 along the ring x 0.96 radial (r 35.62 to 36.58); modelled 1.10 tall (top z 53.00); 0.8 nominal UNCONFIRMED |
| LED angles | right 330, 342, 354, 6, 18, 30; left 150 to 210 the same way; front 240, **249**, 264, 276, 288, 300 |
| Ballast resistors R101 to R118 | 0603, 0.45 tall; centre r 33.30 (r 32.82 to 33.78), three at r 33.70 (R115, R116, R117: to r 34.18); R113 at 241.5 and R114 at 236.0 degrees |
| Other parts on the top face beyond r 32 | none |
| Board | top z 51.90, edge r 37.30 |

### A2.2 The section in a lit arc (r, z), stationary parts (revision B: white solder mask, no tray floor)

| Part | r | z | Note |
|---|---|---|---|
| Board's top face (white mask) | to 37.3 | 51.9 | The channel's floor (10.31 item 7). LED pads gold, LEDs' bodies as they are |
| Tray inner wall | 34.5 to 35.3 | 51.9 to **53.4** | Between the resistors (r 32.8 to 34.2) and the LEDs' pads (from r 35.62) |
| Floor strips | 35.3 to 36.9 | 51.9 to 52.3 | Two per baffle, 1.0 wide, at 2.0 to 3.0 mm each side of the white LED's centre: they tie the baffle to the inner wall (0.3 or more from every LED and pad) |
| Baffle | 36.9 to 37.5 | 51.9 to **53.4** | One in front of each white LED, 6.0 mm long (3.0 each side). None at amber and red. 0.6 white PETG lets about 29 % through (est.): the tuning option is a strip of the aluminium foil tape on its window side |
| End walls | 34.5 to 37.5 | 51.9 to **53.4** | From 35.8 to 37.0 degrees each side of the group's centre. With the baffles they back the cap's wall top through the window segments (pinch, general review 7) |
| Hoop between the chambers | 34.5 to 35.3 | 51.9 to 52.5 | Runs all round (also across the back): one closed ring |
| Four screw lugs | dia 6.5 at (+-24.7, +-24.7) | 51.9 to 53.2 (1.3) | Countersunk 90 degrees for the M2 x 6 flat head 92125A052, head flush to 0.1 under; on the hoop |
| Plate pads | 20 + 12, dia 2.0 (mechanics `mech_tray_pads.json`) | 51.9 to 53.4 / 53.6 / 53.8 | On spokes 1.5 x 0.6 from the hoop; the tray is printed in three pad heights (select fit, mechanics 3.7) |

### A2.3 The section in a lit arc, parts that turn with the cap

| Part | Shape | Note |
|---|---|---|
| Foil roof | Aluminium foil tape on the plate's underside (z 53.6), about 0.1 thick (UNCONFIRMED), so the roof is at z 53.5; r 33.5 to 37.6, +-36 degrees | Three strips per cap. The tray's walls stand 0.1 under it |
| Window slot in the cap | A band on the chamfer face from 0.55 to 2.55 mm above the chamfer's lower edge (2.0 wide), +-35.0 degrees. Both long lips square to the chamfer face: upper lip from (38.20, 54.20) to (37.60, 53.60); lower lip from (39.61, 52.79) to (38.50, 51.68) | The lips are 0.55 to 0.57 thick: on the JLC3DP question list with the skin (general review 7) |
| Black lines | 0.55 of black chamfer below the band and 0.56 above; drawn with a 0.2 edge break | As the V2 picture's "shadow gaps" (halo_gap 0.6) |
| Window segment M-G08 | Outer face on the chamfer, 0.1 under flush (r + z = 92.26). **Inner face at r 37.8 from z 51.9 up to the roof**: thickness square to the chamfer 1.81 at its foot, 1.32 at z 52.6, 0.68 at the roof (as the slot gives; revision A modelled a uniform 1.2). **Dips** to **0.45** at +-18 degrees (amber, red) with a cosine ramp of +-12 degrees: there the inner face is pocketed so the wall is 0.45 square to the chamfer | It turns with the cap. Below z 52.6 it lies outside the board (r 37.8 against 37.3) |
| Crush ribs | 0.1 proud, two on each long side | The segment carries the plate's edge to the wall in compression (general review 7, physics F8): it is structural; a press test on arrival (A6) |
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

### A2.5 Clearances (smallest distances; `light_section.py` for revision A, re-checked for B in HEAD-M29 and LP-02)

| Between | Distance | Limit |
|---|---|---|
| Tray and any LED (wall, floor strip, baffle) | 0.34 | 0.3 or more |
| Tray and any ballast resistor | 0.39 | 0.3 or more |
| Turning parts (foil roof, window) and any LED (1.10 tall) | 0.40 | 0.3 or more |
| Tray walls and baffles to the foil roof (the cap turns over them) | 0.1 (to the plate 0.2) | 0.1 or more: same part as the pads that carry the plate |
| Window's inner face and a baffle's outer face (r 37.8 / 37.5) | 0.30 | 0.3 or more |
| Window segment's foot to the board's edge (r 37.8 / 37.3) | 0.50 | 0.3 or more |
| Lug top and the plate's underside (z 53.2 / 53.6) | 0.40 | 0.3 or more |

No direct line runs from an LED's top to the window below the baffles' tops (z 53.4); over the baffle the 0.1 gap to the
foil passes only light that has bounced (a 1.1 tall LED is 0.4 under the baffle's top).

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

## A4. The optics (Monte Carlo: `light_mc.py` of revision A, `light_mc_closing.py` and `light_mc_tune.py` of revision B)

**Two models.** `light_mc.py` (this definition, revision A) and the physics review's `hp_light_mc.py`, written
independently, differ by a factor of about 1.3 to 1.6 on the same design (2.5 against 3.2 to 3.5 with the black mask;
2.0 against 2.65 with the white mask). Revision B uses the **more pessimistic** one unchanged and adds only what this
revision changes (`light_mc_closing.py`, its header lists the assumptions): the white mask (floor = board z 51.9,
reflectance 0.80, est.; light reaching z 51.9 outside r 37.3 is lost), the window's real thickness, the dips, walls to
53.4, and, new, **light passing through the 0.6 mm white PETG baffles** (Kubelka-Munk, the same material constants as
the window: 29 % through). All reflectances and transmissions are estimates; the result is a ratio study.

| Case (white mask in every case) | Light out | Brightest : darkest |
|---|---|---|
| R: as ruled in 10.31 item 8 and as both models assumed (opaque baffles, 1.2 / 0.45 uniform) | 2.2 % | **3.1** |
| R1: the same, the baffles let 29 % through | 3.6 % | 5.8 |
| S: real slot thickness, dips 0.30, baffles 29 %, walls 53.2 | 6.0 % | 6.0 |
| S1: the same with walls and baffles to 53.4 | 6.7 % | 5.1 |
| T1 to T3: baffles foil-backed (opaque), walls 53.4, dips 0.45 / 0.60 / 0.80 | 1.8 to 2.0 % | 4.5 to 5.8: now the GAPS are the brightest places |
| T4: as T2, LEDs 1.1 tall | 1.6 % | 4.0 |
| T7: plain baffles, walls 53.4, dips 0.60 | 6.5 % | 5.7 |
| K: black cap shutters in front of the whites instead of baffles | 1.3 % | 4.4 to 4.7 (gaps brightest) |
| B: thick window blocks (to r 36.9) in front of the whites instead of baffles | 9 to 11 % | 5.7 to 6.6 (whites brightest) |
| The definition's own model, white mask, opaque baffles (revision A case 4) | 3.0 % | 2.0 |

Noise: two seeds of the same case differ by up to 0.4 in the ratio (150 000 rays per LED); the ratio is taken between
the outer white LEDs after a 1 mm running mean, as both reviews did.

**What the numbers say.** With plain baffles the band is brightest in front of the white LEDs; with foil-backed
(opaque) baffles or black shutters the brightest place moves to the gaps. The even setting lies between the two and
depends on numbers nobody has measured (how milky the founder's spool is, how much the baffle lets through, the LED's
real height). No geometry tried in the model reaches 2 to 1 robustly; the best cases sit at 3 to 4 to 1, the
definition's own model at 2 to 1.

**Honest result for the founder.** The first build will most likely show a band with a soft brighter patch about 3 mm
long in front of each white LED and a dimmer stretch between them, 3 to 5 times as bright at the patch as at the
dimmest place (est.); no point of light. The four white LEDs of a group share one 10 mA port: with a forward-voltage
spread of +-0.05 V in one reel one LED can be 1.3 times brighter than its neighbour at 2.5 mA (about 1.15 at 5 mA)
(general review 6; `light_mc_closing.txt`). Getting closer to 2 to 1 is done on the real board, with home prints of
ten minutes each: a foil strip on the baffles' window side (or on their upper half), baffles 0.2 lower or higher, the
dips 0.15 thinner or thicker, a segment 0.3 thinner in front of a dim LED. The cap's slot does not change.

**Brightness in daylight (est.).** White LED KT-0603W: 360 mcd at 5 mA (R8 3.6), 0.57 lm at 2.5 mA. With 2 to 7 % of
it leaving a band of 47 x 2.0 mm: **about 160 to 500 cd/m2 at 2.5 mA** (case R 161, S1 about 490). Unlit white band
in a 500 lux kitchen about 60 to 80 cd/m2: lit is 2 to 7 times unlit indoors; beside a sunny window (5000 lux) it is
hard to see. **5 mA per white LED for 5 s after every press, then 2.5 mA** (10.31 item 8); at 5 mA the LEDs' spread
costs half as much. Heat at 2.5 mA, three groups: 0.10 W.

**Where the rest goes** (case S1): absorbed in the white faces and the foil about 60 %, lost over and past the walls
8 %, past the board's edge 6 %, LED bodies about 15 %.

**Alternative look, if the lead and the founder prefer it** (no change to the ordered cap): segments printed with an
opaque white block between the white LEDs make each arc four short lit dashes plus the two status dashes, a
deliberate "dotted" halo instead of a beaded band.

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

**Tray M-G06.** One closed ring: hoop, three chambers (inner wall, end walls, baffles, floor strips; no floor: the
white mask is the floor), four lugs, and the 20 + 12 pads for the top plate on spokes (`mech_tray_pads.json`). It is
located by its four countersunk holes on the four M2 flat-head screws (the countersinks centre it within about 0.1) and
held by them together with the board (lug 1.3 + board 1.0, so 3.7 mm of thread in the insert). Printed flat, hoop,
strips and spokes on the bed, 0.2 layers, no supports; baffles are 0.6 wide (one wide bead or two thin ones). Printed
three times, with pad tops at z 53.4, 53.6 and 53.8 (select fit, mechanics 3.7). About 0.3 g each.

**Window segments M-G08.** Each goes into its slot from inside the cap, before the cap goes on the head. It stops on
the slot's two 45 degree ends, 0.1 under flush. Two crush ribs (0.1 proud) on each long side grip the slot's lips.
Once the cap is on, the tray's baffles and end walls stand 0.3 behind it: it cannot come out of its slot (it would need
1.6 mm), and it carries the plate's edge to the wall in compression. Not glued. Printed with the chamfer face down on a textured bed sheet (that face is the one seen), 0.15
layers, no supports. Keyed by shape: only the right way fits (the flat outer face is narrower than the inner).

**Bench test with a phone torch (before the cap is ordered: it gates the slot's look and the leaks, not the evenness):**
1. Print the tray, three segments and the **step card** (a strip with fields 0.30, 0.45, 0.60, 0.90, 1.20 mm thick).
2. Make a small "LED": tape kitchen foil over the phone's torch and prick a 1.5 mm hole in it.
3. Step card on the hole, room dark: note the thinnest field through which the hole is no longer a point (expected
   0.45). Note the field that looks half as bright as the 0.45 field (expected about 1.2). If the spool differs, the
   dips are printed to these thicknesses.
4. Stick the foil strips into the cap, press the segments in, lay the tray on a **white card** (as the white mask)
   with a 1.5 mm hole at a white LED's place, put the cap over it and hold the torch's hole under the card's hole.
5. Look at the chamfer from 40 cm: no point of light; no glow line along the band's upper edge; no light from the
   bridges or under the head. Press 30 N with a thumb on the black line above the band: no click, no gap (the segment
   carries the plate's edge). Photograph it with the exposure locked for the record.
6. Repeat 4 and 5 with a strip of foil tape on the baffle's window side: note which looks more even (this is the first
   tuning step for the real board).
7. Move the hole to the amber LED's place: a soft dash about 3 mm long.

**On the first boards (the evenness gate):** lay a sheet of printer paper 5 mm over the bare board's LEDs in a dark
room at the hold level and note any white LED clearly dimmer than its neighbours (general review 6); lay the ruler's
edge across an LED and the switch to see whether the LEDs are 0.8 or 1.1 tall (physics F7). Then assemble the head and
tune with the home prints until the brightest to darkest place along an arc looks no worse than about 2 to 1 on a
photo with locked exposure, or the lead accepts what is reached.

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
- **Cover M-G07 (TPU 95A, black, home-printed):** a stopper 13.2 x 7.3 (printed 0.1 large a side) and 1.5 deep:
  exactly the wall's thickness. Its outer face follows the cylinder and the chamfer, 0.1 under flush, and carries a
  **tongue 4.0 x 2.3 that fills the strap notch** (0.1 under flush), so that the closed port reads as one flush stadium,
  not a keyhole (general review 14, hands review 7). Its inner face is flush with the bore: **nothing of it reaches
  inside r 38.5**. Fingernail scallop 6 x 1.0 x 0.8 in the top edge (the nail comes down the chamfer).
- **Tether:** a strap 4.0 x 0.5 x 7 from the tongue's inner face lies in a **notch 4.4 wide x 2.5 deep in the opening's
  lower edge**, behind the tongue; behind it an **anchor flange 8.4 x 3.0 x 0.45** lies in a **recess 9.0 x 3.4 x 0.5
  deep in the wall's inner face** (1.0 mm of wall stays). The flange is wider than the notch: the cover cannot be lost.
  Open, the cover hangs under the port on its strap, clear of the plug.
- **Plug test before ordering** (hands review 7): print a 1.5 mm plate with the 13.2 x 7.3 stadium and try the
  founder's own cables; the guide says "plug body up to 13 x 7 mm".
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
| Brow | the part of the upper band over the channel; **its underside at z 50.95** (revision A: 50.90) with a **0.3 x 45 degree lead-in** on its back lower edge | Closes the window's top. The window is a closed frame 9.24 x 3.51 round the shell: 0.15 a side and below, **0.05 to 0.10 above** (one MJF part sets both the brow and the posts' tops: +-0.1 to 0.2 between them, est.; general review 8). The socket's nose stands in the frame, 0.25 behind its face at the middle and level with it at the nose's corners. If the board will not slide home: two strokes of fine paper under the brow |

**The order (one text in both definitions and in the guide; hands review 4):**
1. Base, pack and wires as before. Blacken with a permanent marker the board's underside strip 6 mm each side of the
   socket and the board's edge 8 mm wide over the socket (white mask; 10.31 item 7, general review 8). Plug the wires
   into the board's underside.
2. **Lower the board 1.2 mm toward the cook** of its final place onto the four posts: the socket's nose comes down in
   the channel, **behind** the brow (0.60 mm clear of it at the middle, 0.38 at the corners).
3. **Slide the board back until it stops**: its edge meets the shroud's band (r 37.45, 0.15 in front of it). The four
   holes are then over the inserts; the 2.4 holes let it settle where the socket sits in its frame.
4. Tray on, four M2 screws in, flush, then stop. The tray carries an arrow and the word SLIDE near the back.
5. Cap on from above and turned shut (mechanics definition).
6. **To lift the board out: slide it 1.2 mm toward the cook first.** Lifted straight up, the socket's shell pries on
   the 0.75 band.
`port_slide_check.py` moves the board model through this slide against the r3 base (old port surround removed) and
the pack: see B3 for its result. The base's new shapes must keep the slide free (request M-4).

The 0.75 mm upper band is under JLC3DP's recommended 1.0 mm wall for MJF. It carries no load, is 2.4 tall and stands
on the block along its whole length. Between the board's edge (r 37.3) and the bore (r 38.5) there is no room for more
with 0.15 and 0.3 of clearance. Accepted (brief 10.31 item 9).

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
can hide it. With the **white solder mask** (10.31 item 7) that strip is **blackened with a permanent marker** at
assembly (step 1 above, and the board's edge over the socket, which a brow printed high would show): two black
hairlines in a black frame.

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
| M-G06 light tray | **new** (number reused; the r3 light arcs go) | White PETG, home-printed, **no floor** (white mask), walls and baffles to z 53.4, 20 + 12 plate pads; printed in **three pad heights** (select fit); 1 per lid (print 3 + spares) |
| M-G08 window segment | **new** | White PETG, home-printed, 3 identical per lid (print 8); inner face to z 51.9, dips 0.45 |
| X-01 step card | **new, bench only** | Same filament; not part of the lid |
| M-G02 head cap | changed | Three window slots with 45 degree ends; corner relief and fillet (M-1, M-2); opening 13.2 x 7.3; strap notch; flange recess; foil strips |
| M-G01 head base | changed | Port shroud: block, channel, upper band with brow at **z 50.95** and its lead-in |
| M-G07 USB cover | changed | Stopper 1.5 deep with the **notch-filling tongue**, nail scallop on top, strap with anchor flange; home-printed TPU |
| M-E01 head board | order option | **White solder mask**, black print (10.31 item 7); same files. White LEDs from one reel if JLCPCB will note it (UNCONFIRMED) |
| Aluminium foil tape (purchase list) | used | Three strips 4 x 46 mm under the top plate; optional short strips on the baffles (tuning) |
| Permanent marker (black) | used | The board's underside strip and edge over the socket |
| M-G06 light arcs (r3), translucent resin order | **deleted** | Replaced by the tray and the segments |

## C2. Parameter block for `proto/cad/p1/params_r4_head.py`

```python
"light_port": dict(
    # ---- light: board and tray M-G06 (white PETG, stationary, on the board)
    board_mask="white",                    # B: head board ordered with white solder mask (10.31 item 7): the channel's floor
    groups_deg=(0.0, 180.0, 270.0),        # centres of the three lit arcs (right, left, front)
    tray_wall_r=(34.5, 35.3),              # inner wall and hoop: between the ballast resistors (to r 34.18) and the LED pads (from r 35.62)
    tray_wall_z1=53.4,                     # B: top of walls, baffles, end walls: 0.1 under the foil roof (same part as the plate's pads)
    tray_hoop_z1=52.5,                     # the hoop between the chambers is only 0.6 tall
    tray_floor=None,                       # B: no floor (white mask)
    floor_strips=(35.3, 36.9, 0.4, 1.0, (2.0, 3.0)),   # B: strips tying each baffle to the inner wall: r from, r to, thickness, width, at these mm each side of the white LED's centre
    tray_arc_half_deg=37.0,                # chamber with its end walls, each side of the group's centre
    tray_end_wall_deg=(35.8, 37.0),        # end wall, each side; r 34.5 to 37.5
    led_r=36.1,                            # LED centres (board file)
    led_deg_front=(240.0, 249.0, 264.0, 276.0, 288.0, 300.0),   # D14 sits at 249, not 252 (board DESIGN C-9)
    baffle_r=(36.9, 37.5),                 # low wall between each WHITE LED and the window (0.6 white PETG: about 29 % passes, est.)
    baffle_half_len=3.0,                   # mm each side of the LED along the ring (at r 36.1)
    white_led_deg=(-30.0, -6.0, 6.0, 30.0),   # from the group's centre; baffles stand here
    lug_d=6.5, lug_t=1.3,                  # four screw lugs at the board's holes (+-24.7, +-24.7), on the hoop
    lug_csk=(4.2, 90.0, 2.3),              # countersink dia, angle, through hole: M2 flat head 92125A052 flush to 0.1 under
    pad_tops=(53.4, 53.6, 53.8),           # B: the plate's 20 + 12 pads (mech_tray_pads.json): three trays for the select fit
    slide_mark=True,                       # B: moulded arrow and "SLIDE" on the tray's top near the back (hidden)
    # ---- light: the cap's roof and window slots
    foil_t=0.1,                            # aluminium foil tape under the top plate (UNCONFIRMED thickness)
    foil_r=(33.5, 37.6), foil_half_deg=36.0,
    chamfer=(40.0, 52.4, 37.8, 54.6),      # r, z of its lower and upper edge (baseline, unchanged)
    win_band=(0.55, 2.55),                 # the slot on the chamfer face, mm from the chamfer's lower edge: 2.0 wide
    win_half_deg=35.0,                     # slot length at the outer face, each side of the group's centre
    win_end_taper_deg=45.0,                # slot ends: longer inside; the segment's stop
    wall_relief=0.72,                      # 45 degree cut on the wall's top inside edge in the lit arcs (the lower lip)
    corner_fillet=(37.39, 53.6, 38.5, 52.49),   # 45 degree fillet in the cap's inside corner where there is no slot: 1.0 of nylon under the chamfer
    line_edge_break=0.2,                   # B: edge break on the black lines' edges (MJF prints 0.3 to 0.5 radii)
    # ---- light: window segment M-G08 (white PETG, 3 identical)
    seg_under_flush=0.1,                   # outer face under the chamfer (r + z = 92.26)
    seg_inner_r=37.8,                      # B: inner face, from z 51.9 to the roof: 0.68 to 1.81 thick square to the chamfer
    seg_inner_z0=51.9,                     # B: was 52.6 (no tray floor any more)
    seg_t_gap=0.45,                        # thinnest, at the dips (square to the chamfer)
    seg_dip_deg=(-18.0, 18.0),             # dip centres from the group's centre (amber and red LED)
    seg_dip_half_deg=12.0,                 # B: cosine ramp each side of a dip (was 10)
    seg_crush=(0.1, 2),                    # crush ribs: proud, number per long side
    # ---- port: opening, cover, tether
    port_open=(13.2, 7.3, 49.25),          # stadium width, height, centre z: plug body 12.35 x 6.5 + 0.4 a side
    port_edge_R=0.5,                       # round on the opening's outer edge
    cover_depth=1.5,                       # stopper = wall thickness; nothing inside r 38.5
    cover_fit=0.1,                         # printed large a side (TPU)
    cover_nail=(6.0, 1.0, 0.8),            # fingernail scallop in the TOP edge: width, height, depth
    cover_tongue=(4.0, 2.3),               # B: tongue on the cover's face that fills the strap notch, 0.1 under flush
    strap=(4.0, 0.5, 7.0),                 # strap width, thickness, length (behind the tongue)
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
    band_r_in=37.45,                       # upper band's back face: 0.15 in front of the board's edge; the board's slide stops on it
    brow_z0=50.95,                         # B: brow underside (was 50.90): 0.05 to 0.10 over the shell
    brow_leadin=0.3,                       # B: 45 degree lead-in on the brow's back lower edge
    board_slide=1.2,                       # the board is lowered this far toward 270 degrees, then slid back
    marker_strip=(6.0, 8.0),               # B: blackened by hand: board underside each side of the socket; board edge over the socket (width)
),
```

## C3. Checks the model must pass

| No. | What is measured (on the solids) | Limit |
|---|---|---|
| LP-01 | Smallest distance tray M-G06 to every part on the board's top face | 0.30 or more |
| LP-02 | Smallest distance of the cap, foil and segments to every board part, at every 2 degrees of the cap's turn; to the tray | 0.30 or more; 0.10 or more (foil to wall tops), 0.30 (segments to baffles) |
| LP-03 | Tray: smallest wall (strip 0.4, baffle 0.6, wall 0.8); one solid; all four lug holes over the board's holes within 0.05; three pad heights | as stated |
| LP-04 | M2 flat head 92125A052 in the lug: head top 0.0 to 0.1 under the lug's top (z 53.2); thread in the insert | 3.5 or more |
| LP-05 | Segment M-G08 in its slot: outer face under the chamfer | 0.0 to 0.2 |
| LP-06 | Segment wall thickness square to the chamfer at its inner face, at 0, +-6, +-30 degrees: 1.81 at z 51.9, 1.32 at z 52.6, 0.68 at z 53.5 (+-0.05); at +-18 degrees | as stated; 0.45 +-0.05 |
| LP-07 | Black chamfer below and above the band | 0.5 or more each |
| LP-08 | Cap, lit arcs: smallest nylon thickness round the slot; bridges and back: nylon under the chamfer | 1.0 or more (the two lip tips excepted, 0.55) |
| LP-09 | No straight line from any LED's top face to any point of a segment below z 53.4 (ray test) | none |
| LP-10 | Slot, segment and baffles identical in the three groups; a segment fits each slot both ways round | yes |
| LP-11 | Opening to the plug body 12.35 x 6.5 seated (face at y 38.5) | 0.35 or more all round |
| LP-12 | Cover closed: nothing of M-G07 inside r 38.5; outer face and tongue under flush | 0 inside; 0.05 to 0.15 |
| LP-13 | Shroud window to the socket's shell: sides, below / above | 0.10 to 0.20 / 0.05 to 0.10 |
| LP-14 | Shroud to the cap's bore at every angle of the turn; socket nose to the bore while the cap is lowered and turned (with the mechanics' relief r 38.9, 94 to 110 degrees, z 39.0 to 51.2) | 0.30 or more; 0.40 or more |
| LP-15 | Board lowered 1.2 mm forward and slid back in 0.3 steps: overlap with base (r4: posts, keys, rim wall, bolt guide), pack, wires, shroud | 0 at every step |
| LP-16 | Ray-cast of B3 on the exported STEP solids (25 directions, 0.2 grid) | only cap, shroud, base, socket met; the board's underside through the two slits beside the shell on 0.1 % of the lines or less |
| LP-17 | Wall left behind the anchor recess; under the strap notch | 1.0 or more |
| LP-18 | Board model colour: head board white mask, black print, gold pads | yes (10.31 item 7) |
| LP-19 | Brow's lead-in present; the board's edge meets the band's back face when slid back | 0.3 x 45; yes |
| LP-20 | Cover's tongue fills the strap notch: gap round it | 0.10 to 0.20 |

## C4. Changed assembly steps

1. Cap, on the bench: stick three foil strips (4 x 46 mm) under the top plate over the three slots; press the three
   window segments into their slots from inside until they stop; fit the USB cover (flange through the opening, strap
   into the notch, tongue flush).
2. Head: blacken the board's underside strip and edge at the socket (B2 step 1); after the wires are plugged, lower the
   board 1.2 mm toward the cook and slide it back until it stops (B2). Lay the tray on it. Four M2 x 6 flat-head screws:
   flush, then stop (PETG).
3. Cap on and turned shut. No cable may be plugged in while the cap is turned.
4. Service: unplug, open the cap (hex key from below, mechanics 9), lift it off. The cover and the segments stay in it.
   Slide the board 1.2 mm toward the cook before lifting it.
5. First boards: the LED check and the tuning of A6.

## C5. Firmware rules that follow

1. White: ports LED_W_F, LED_W_R, LED_W_L. Hold level 10 mA per port (2.5 mA per LED). Show level 20 mA per port
   (5 mA per LED) for 5 s after a button press or change of state, then fade to hold in 0.5 s. Where the head's heat
   allows (0.3 W at Medium), a hold of 5 mA halves the LEDs' own spread (general review 6).
2. Amber and red: set by brightness on the first board, not by current: never brighter than the white band.
3. Never light amber or red "to fill" a white arc: the colours do not mix in this chamber.
4. Patterns per state: Low, Medium, High = 1, 2, 3 white arcs; status by blinking (mechanics 10.5 rule 6).
5. All LED currents fade over 0.2 s or more (a step looks harsh on a milky band).
6. Total LED heat with three arcs held: 0.10 W at 2.5 mA, 0.20 W at 5 mA; never hold the show level for more than 10 s
   unless the hold level is raised as in rule 1.

## C6. Risks and UNCONFIRMED

1. **Evenness: 3 to 6 to 1 in the more pessimistic model, about 2 to 1 in the definition's** (white mask). The first
   build will likely look beaded; tuning on the real board with home prints is the remedy; 2 to 1 is not promised.
2. Every reflectance and transmission in A3 and A4 is an estimate; the baffles' translucency (29 %) and the spool's
   milkiness decide the balance. The step card and the tuning settle them.
3. PETG lugs under the screws at up to 70 C may creep: check the four screws after the first hot run; white ASA if
   they loosen. PETG pads under the cap's preload: under 0.1 MPa.
4. LED height (0.8 or 1.1) UNCONFIRMED (brief 10.26): checked with a ruler on the first board.
5. AW9523B current steps and headroom at 20 mA per port with 33 ohm ballasts: UNCONFIRMED. White LEDs from one reel:
   UNCONFIRMED that JLCPCB will promise it.
6. Foil tape thickness 0.1 and its reflectance 0.85: UNCONFIRMED.
7. White solder mask with JLCPCB assembly at no extra lead time: UNCONFIRMED (the founder checks it on the order form).
8. The 0.75 mm upper band and the 0.55 slot lips are under the recommended MJF wall (band ruled; lips on the JLC3DP
   question list).
9. The brow's 0.05 to 0.10 over the shell rests on one MJF part's accuracy (+-0.1 to 0.2 est.): the sanding remedy.
10. The plug body's largest size 12.35 x 6.5 is recalled from the USB Type-C specification, not re-read; the plug test
    plate settles it for the founder's cables.
11. The window segments carry the plate's edge in compression (crush ribs): the press test of A6 step 5.
12. The port's ray-cast used mock-up solids and the r3 base: it must be repeated on the r4 model (LP-16).
13. The founder's printer must take TPU 95A for the cover (and the button): UNCONFIRMED.

## C7. Requests to the mechanics definition: settled

M-1 (slots and relief in the lit arcs), M-2 (corner fillet), M-3 (the bore over the socket: now a relief to r 38.9 and
the turn is counter-clockwise to lock), M-4 (the board's slide kept free: the rim wall ends at z 44.5, posts flat-
topped, the bolt guide is at 180 degrees, away from the port), M-5 (pad places: `mech_tray_pads.json`, 20 + 12), M-6
(lug tops 0.4 under the plate): all taken into `R4_head.md` revision B.

## C8. Questions of revision A: settled

1 (white mask: yes, 10.31 item 7), 2 (0.75 band: accepted, 10.31 item 9), 3 (three segments in white PETG: accepted),
4 (evenness: the bench test gates the cap; the evenness is now tuned on the real board, see `R4_head_closing.md`),
5 (5 mA for 5 s: accepted), 6 (the board's underside hairlines: blackened with a marker). What remains for the lead is
in `R4_head_closing.md`.
