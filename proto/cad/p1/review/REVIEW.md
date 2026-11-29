# P1 CAD package: independent review before the order

**This was a single review, with the corrections made by the reviewer, and no second check after it.** The reviewer built
none of the package. Every correction below was re-checked by the reviewer only (full `checks.py` run after the changes,
and measurements on the model and the re-exported STEP files). Nobody has checked the reviewer's own changes.

Date: 28 November 2026. Scope: `proto/cad/p1/` as released ("397 checks, 397 passed"), against brief 10.10 to 10.13, the
two closed design definitions, and the research files R1, R6, R7, R8, R9.

Plain summary for the founder:
- Eight findings (R-1 to R-8). The most serious: the fan board's link plug and wire link, without which the motor never
  runs, were not in the model (R-1, now modelled and checked), and the battery's 70 mm wires could not be connected the
  way the board was to be fitted (R-2, now drawn on their shortest route with a new fitting order, but still tight).
- Corrected in the model and files: R-1, R-3 (0.3 relief over the wheel in the drum top), R-4 (carbon and filter of
  brief 10.13; the coring jig no longer ordered), R-5, R-6, R-7, R-8 (drawings, order sheets, checks).
- Two things cannot be settled from here and stop part of the order until settled (O-1 the motor's screw pattern for the
  hat and hub cup; O-2 the Jauch pack's wire gauge and length). Both are checks you can do with a ruler and the data
  sheet; nothing needs calipers.
- The height is unchanged: 127.60 mm nominal, 132.98 mm worst case (limit 133.0).

## 1. What was checked and how

| Area | How | Result |
|---|---|---|
| Bought parts that made parts depend on (motor, Jauch pack, six-way plugs, push-in terminals, wires) | Read R6 sections 4-5 and 10, R7 8.3, R8 (WAGO 2060, PicoBlade), the board outline notes, `pcb/SIMPLIFIED_BUILD.md`, the purchase list; compared with `bought/`, `puck_fan.py`, `puck_head.py`, `harness.py`, `boards.py` | R-1, R-2, O-1, O-2, O-3 |
| JLC process rules (R1 section 6, R9 section 0) | Re-read the declared and measured wall, hole and size rows of every made part; recomputed the thin spots by hand (hat ceiling and countersinks, clamp ring, M-S01 and M-S02 walls 0.90, guard webs 0.50 on 0.5 sheet, drum-top skin after R-3); checked the thread call-outs on the drawings | R-5, R-6; the rest holds (section 3) |
| Fits | Measured on the model (BRep distance between solids) and recomputed the tolerance stacks of architecture 3.4; re-read the package's rows for the glass at 2.8 to 4.2 mm and dia 280 to 282, nut, lock screw, cartridge path, nozzle ring float and gap, basket, drum hooks and seal | R-3; the rest holds (section 3) |
| Height | Top of the model (M-G02 top ring, z 54.60) above the seat plane (S1 underside, z -73.00); layer table section 5 | 127.60 nominal, 132.98 worst |
| Assembly | Walked the order step by step against the model: which part goes where, from which side, which key reaches which screw; added two key-access rows | R-2 (order changed), R-7; section 6 |
| Leftovers of removed features | Searched the modules, order sheets, part list and purchase list for magnets, Hall, probes, thermostat, PEEK, dome gauge, hole saw | R-4 (coring jig still ordered) |

Tools: CadQuery 2.8 / OpenCascade (BRepExtrema distances, Boolean common volumes), the package's own check framework
for the re-run. No ray tracing.

**Final run after the corrections:** `python3 checks.py` 28 Nov 20:48: **402 checks, 402 ok, 0 FAILED, 0 open**
(`out/checks_p1.txt`; 5 rows more than the release: two key-access rows, three wire-length rows). `export.py` re-run:
80 STEP files (the J3 wire link is new) and the assembly; M-S01 and M-S02 STEP files checked unchanged (one solid each,
104.33 and 34.20 mm3). Measured on the re-exported STEP files: seat plane z -73.000, top ring top z 54.600, button cap
top z 54.400, height 127.600; wheel to drum top 1.400, to hat 1.400, to lower drum (bellmouth) 1.300; pack to head board
0.405, to shell 0.500; plugs on the fan board to the head shell 0.45. Mass 1,411.9 g (3.0 mm glass), 1,582.9 g (4.0 mm).

Files changed by the reviewer: `puck_top.py` (R-3), `boards.py` (R-1), `harness.py` (R-1, R-2), `checks.py` (R-1, R-7),
`puck_checks.py` (R-2, R-3), `lid_cartridge.py` (R-4 texts), `order.py` (R-4, R-6, R-8), `part_list.py` (R-4, R-1 texts),
`puck_drawings.py` (R-5, R-6); regenerated `out/`, `order/`, `PART_LIST.md`, the hat, hub cup and other puck drawings;
`proto/order/PURCHASE_LIST.md` line 18 (R-4); README note. Renders in `renders/` were not redrawn (the changes are a
0.3 mm relief and wires, not visible at that scale).

## 2. Findings and corrections

Severity: **A** = the part or the lid would not go together or not work; **B** = works but against a ruling or a rule,
or needs an unplanned trick; **C** = drawing or text only.

### R-1 (A) Fan board: the link plug in J5 and the wire link in J3 were missing from the model
Brief 10.13 item 1 and `pcb/SIMPLIFIED_BUILD.md`: the motor cannot run unless socket J5 holds a link plug (one wire looped
from cavity 2 to cavity 3) and terminal J3 holds a 30 mm wire link. The package's check row said "J5 and J6 carry nothing".
Nothing showed whether the plug and its loop fit under the head floor or past the neck.
- Change: `boards.py` now draws the link plug in J5 (5-way PicoBlade plug, wires bent R 2 down through notch N3);
  `harness.py` draws the J3 wire link (22 AWG silicone, 30 mm, 8 mm stripped each end, a U of R 2 on the board's top face);
  `checks.py` row rewritten.
- Proof: interference run (section 1 of `out/checks_p1.txt`): no overlap with the head floor, neck, hat, posts, pads or
  the head cable. Plug top z 35.20 against the head floor's foil at z 36.90 (1.70 free). Wire link: 11.9 mm of path +
  2 x 8 strip = 27.9 mm in 30 mm. The link wire comes from the supply-wire stock (purchase line 4).

### R-2 (A, partly open) The Jauch pack's two 70 mm wires: too short for the way the board was to be fitted
The pack's wires leave its -x end; the head board's terminal J2 is under the board at the back, with its wire entries
facing +x, so each wire must run past the entry and turn back into it. The old drawn route of the - wire was 58.1 mm:
with the 7 mm strip it left 4.9 mm, with the 16 mm folded strip of brief 10.11 item 3 (wire thinner than 24 AWG) it was
4 mm short. In both cases there was no slack at all to lift the board, and the definition's step C3 ("hold the board
tilted on its cables beside the head, then the pack's wires into E1-J2") cannot be done with 70 mm wires.
- Change: the - wire is drawn on its shortest route (from the pack's corner diagonally under J2's body, whose underside
  is at z 46.4, to the gap between J2 and J3, then up and back into its entry): 52.0 mm. The + wire stays 45.5 mm.
  The check now tests both strips (7 and 16). The assembly order (section 6, step U-17) is changed: the board is held
  tilted about 60 degrees on its back edge, resting on the head's rim, so that J2 stays low and close; the pack goes into
  its pocket and its wires go into J2 there; then the board is folded down.
- Proof: rows "Jauch pack wire +/- ... strip 7" and "... folded strip 16": spare 17.5 / 11.0 (strip 7) and 8.5 / 2.0
  (folded 16). With the board tilted 60 degrees on its back edge the straight distance from the pack's wire exit to the J2
  entry is 36 mm (+ about 6 mm for the turn back into the entry), shorter than the fitted route, so the step can be done.
- Still open (O-2): the Jauch wire gauge and its length tolerance are not on any sheet read so far. With a thin wire and
  a wire 2 mm shorter than 70 the - wire does not reach. Read the Jauch data sheet before ordering the pack.

### R-3 (B) Wheel back plate to the drum-top skin: 0.06 mm at the worst stack
The founder's rule for this review is 0.3 mm or more all round the wheel at the worst. At r 40 the back plate was
1.16 nominal; the definition's worst stack for that pair is 1.10, leaving 0.06. (The other wheel clearances: shroud lip
to bellmouth 0.30 at the worst, back plate to hat flange 0.60, clamp ring to hat 0.95: all 0.3 or more.)
- Change (M-T01 drum top, a printed part): a relief 0.30 mm deep in the skin's underside over the wheel, from r 26.2 to
  r 40.8, flat at z 25.56 (it was 25.40 at r 26.2 falling to 25.26 at r 40). The skin is 1.20 thick at r 40 (MJF rule
  1.0). The three crush ribs in the hat opening now start at z 25.56 (they were 0.11 mm taller); they still grip the
  hat flange over 1.44 mm. Declared wall of M-T01 1.3 -> 1.2. Nothing else on M-T01 moves; height unchanged.
- Proof: least distance wheel to drum top, measured on the re-exported STEP files: 1.40 (was 1.162), now set by the
  printed key at 180 deg (z 25.5, the hat flange's own level); over the skin it is 1.46. At the worst stack 1.10: 0.30
  (key) and 0.36 (skin). Check rows "wheel back plate to the skin ..." now require 0.30 at the worst. A first try left the
  crush ribs' lower ends at z 25.45 (0.25 at the worst); they were raised to the relief too.

### R-4 (B) First-build filter and carbon (brief 10.13 item 2) not taken into the model; the coring jig still ordered
The model still described the carbon plug as a honeycomb block cored with a 70 mm hole saw, and the order still had the
two-part carbon coring jig M-X04a/b (JLC3DP, 132 g of PA12) although brief 10.13 says the first plug is two 67 mm discs of
a 10 mm carbon pad cut with scissors and no step needs a hole saw.
The purchase list told the founder to "cut the pleated media out of a MERV 13 furnace filter and use it as the pleat
pack". That does not fit the filter frame M-C04: the frame holds 46 pleats at 3.0 mm pitch and 10 mm deep (its comb has
46 notches at 3.0 mm); a 1 inch furnace filter's own folds are about 20 mm deep at about 10 to 20 mm pitch (est.), and many
MERV 13 filters have a wire mesh glued to the media, which cannot be re-folded at 3 mm.
- Change: M-X04a/b taken out of the order (`order.py`; their two order sheets deleted; their STEP files stay for the later
  honeycomb upgrade). BP-06 and BP-05 texts in the model and the part list now say what is bought and done. Purchase
  line 18 now says: a MERV 13 filter WITHOUT wire backing, media cut off its frame, opened out flat and folded again in the
  pleating press M-X02 at 3.0 mm. The pleating press therefore stays in the order.
- Proof: `order/` has 34 sheets, no M-X04; `PART_LIST.md` regenerated; text search finds no hole saw step.
- Open for the lead (O-4): if brief 10.13 meant the furnace filter's folds to be used as they are, the filter frame,
  basket and cap would have to change (a 20 mm pack does not fit the 10 mm frame). The reviewer did not do that.

### R-5 (C) Hat drawing: the key notch's inside corners had no limit
The hat's key notch (3.8 wide x 1.2 deep) takes the drum top's printed key (3.0 wide, 1.0 proud). A cutter radius over
about 1.0 in the notch's bottom corners would stop the key. Drawing row H now says "inside corners R 0.5 max". Row F now
says "opposite holes 12.0 apart" for the motor holes so that JLCCNC and the founder read the pattern the same way.

### R-6 (B) Hub cup M-FW03: the "M2 nut" fall-back on the order sheet and drawing does not fit
The order sheet said "if M2 tapping is not offered: dia 2.4 through and we add M2 nuts". An M2 nut (4.0 across flats)
centred on the dia 34 circle reaches r 15.0 with its flat, which is the cup wall itself (its corner cuts 0.8 mm3 into the
wall), and the M2 x 4 screw would not reach through a nut anyway.
- Change: order sheet and drawing now say M2 threads are required; if JLCCNC does not offer M2 the part is not ordered
  and the lead is told (O-5).
- Proof: interference of three M2 nuts at r 17 under the flange: 0.78 mm3 into M-FW03 (reviewer's script).

### R-7 (C) Key access for the wheel's own screws was not checked
The clamp-ring screws (from above, with the cup off the motor) and the two bell-face screws (from below, through the
wheel's eye, lower drum off) had no key-access rows. Two rows added to `checks.py` KEYS; both clear (section 3 of the
checks).

### R-8 (B) Button cap: the worst case above 133.0 relied on a caliper check
DESIGN_NOTES 1.2 says a printed cap at its +0.3 limit could put the button top at 133.13, and the only guard was an arrival
check of the cap's centre thickness (1.00 to 1.05), which needs calipers (struck by brief 10.12).
- Change: the M-G03 order sheet's arrival check is now a ruler check: with the head assembled, the ruler's edge laid across
  the top ring must not be lifted by the cap; if it is, scrape or sand the cap's underside at its centre. That keeps the
  cap below the ring top, so the ring (worst 132.976) stays the head top. No part dimension changed.

## 3. What holds (checked, no change)

| Item | Reviewer's own figure | Rule |
|---|---|---|
| Motor in the hat: pocket dia 27.6 for a bell of 26.0 (26.6 worst) | 0.6 radial at the worst | >= 0.6 [arch 3.4] |
| Motor seat z 28.30 for H 13.5; ceiling 1.95 under the M2 countersinks (cone 90 deg to dia 4.4: 1.10 deep, 0.85 of plain hole below it) | 1.95 | >= 1.5 |
| M2 x 4 motor screws: tip 2.05 (flush head) to 2.35 (3.8 head, 0.3 under) into the base without shims; 1.55 with 0.5 shims | 1.55 to 2.35 | thread depth 2 to 3 expected (R6, UNCONFIRMED) |
| Motor leads at 0 deg: hat slot r 8-15 x 4.6, fan-board slot x 8-17, y -2.4 to 2.8, J1 entries at y 3.80 facing -y: a 90 deg bend of R 2 starting at z 31.85 | fits | lead OD 1.4 |
| Hub cup bore 1.50 H7 on the 1.48-1.50 stub; bell-face screws M2 x 3 enter the bell 1.4 | fits | bell-face depth UNCONFIRMED (O-1) |
| Shaft tip (stub 4.2 worst) above the guard | 0.60 | >= 0.5 |
| Wheel: lip to bellmouth 1.30 nominal, 0.30 at the worst stack 1.00 | 0.30 | >= 0.30 [10.10 item 8] |
| Wheel back plate to the hat flange 1.40, worst 0.60; clamp ring to hat 1.25, worst 0.95; hub cup floor to guard 3.60, worst 3.10; wheel tip to the column heads 7.0 radial; shroud to deck 1.42 | all >= 0.3 at the worst | 0.3 all round |
| Jauch pack 54.0 x 34.5 x 10.5 (listed) in its pocket 55.0 x 35.5: 0.5 per side; top 50.06 under the board's underside 50.90 (0.44 under the two 0402 thermistors at 50.50) | fits | class K pocket |
| Glass in the rim, 2.8 to 4.2 mm and dia 280 to 282, mould +-2: gland wall to the glass corner 3.3 to 4.3 (>= 1.5); room for S2 1.05 to 2.05 (the 1.6 sheet takes it; S3 holds the glass down); top ring to glass 2.05 nominal (>= 0.4); nut thread 4.27 turns (>= 3) | holds | lid 4.1, 4.4, 7.3 |
| Nut, lock screw, notches: thread engaged in the lump 2.68 to 3.0 (>= 2.5); dog 1.075 in the notch (>= 1.0); lock screw path for a 1.5 key from below clear | holds | lid 4.4 |
| Cartridge: ears through the entry legs into the locked position (turn 20 deg, then down; the same move without the turn collides) | clear path | lid 4.5 |
| Nozzle ring: gap at the crest 2.006 to 2.040 over every glass case; float -0.32 to +0.21 inside its travel 1.0 down / 1.2 up | holds | 2.00 +0.08 / -0.05 |
| Basket: on its cord, detent arcs, 7.48 to the glass | holds | >= 2.0 |
| Drum: hooks on the lugs z 3.0-4.2, foot z 0.30; fresh-air sponge r 35.5-37.0 over the well rim r 35.45-36.6 (1.1 overlap); press 0.5, turn 30 deg | holds | brief 10.8 |
| Head board on four posts dia 7.6 (M2 x 8 through the top ring into M2 nuts in the posts; tip below the nut); fan board on the three hat posts (M3 x 5 into 4.5 blind threads) | holds | - |
| Connectors: fan board J1 (motor), J2 (supply), J3 (link) are push-in with the button on top, reached from above inside the 52 mm neck; J4 and J5 side-entry, plugged horizontally from above with fingers or tweezers; head board J2, J3 (push-in, button facing down) and J5 (plug from below) only with the board tilted: see the order | reachable | brief 10.10 item 1 |
| Cables: six-wire 100 mm (path 19 + 62 lift = 81); supply wires 140 (paths 22 / 17); bends R 2 (28 AWG) and R 3 (22 AWG) | holds | path + 20 <= bought |
| Button: SW1 1.5 tall at the centre; the cap (1.0) rests on it, 0.2 under the ring; free 0.4 over the other top-face parts (1.1 tallest) and 0.5 up under the ring | holds | - |
| Process rules: every made part's thinnest wall and smallest hole against R1 section 6 (metal CNC 0.8, plastic CNC 1.5, MJF 1.0, sheet holes >= t); size envelopes; tapped holes modelled at tap-drill size and stated on the drawings; NO bead blasting written for every anodised part | holds, except R-5, R-6 and the accepted 1.13 lip root of the acetal nozzle ring (drawing remark, lower-lid ruling) | R1 6, R9 0 |
| M-S01 dia 5.0 x 9.0 and M-S02 dia 5.0 x 2.95, bore 3.2: wall 0.90 (metal >= 0.8); length +-0.05 on the drawing | holds | brief 10.11 item 1 |
| Removed features: no magnet, Hall, probe, thermostat, PEEK, dome gauge, sponge seat ring in the model, order sheets or part list (only "removed" notes) | clean, except R-4 | brief 10.12 |

## 4. Open items that stop or limit the order

| No. | What | Why it matters | What to do (basic tools only) | Holds back |
|---|---|---|---|---|
| O-1 | **Motor screw patterns.** The hat's 4 holes are on a 12.0 circle (R6 read "12 x 12" as holes 12 mm apart across the centre; a 12 mm square would be a 16.97 circle). The cup's two bell-face holes are 5.0 apart (T-mount reading). Neither is on a maker's drawing. Thread depths of base and bell face are not published either | A wrong reading makes the hat and the hub cup scrap | Buy the motor first (it is in stock and arrives in days). Ruler across the base: two OPPOSITE holes 12 mm apart centre to centre = as drawn; two NEIGHBOURING holes 12 mm apart = a square: stop and tell the lead. Bell face: the two holes either side of the shaft about 5 mm apart. Then order M-T02 and M-FW03 | M-T02, M-FW03 (and the wheel, which is clamped to the cup) |
| O-2 | **Jauch pack wires**: gauge and length tolerance not seen | With a thin wire (folded strip 16) the - wire has 2.0 mm to spare; a wire 2 mm short does not reach J2 | Read the Jauch data sheet (`R7` link) before ordering: 24 AWG or thicker leaves 11 mm; thinner and "70 +-5" means the pack may not connect | the pack line |
| O-3 | Motor taller than its estimated H 13.5 (the maker gives only 16.5 overall with the stub) | Shims only lower the wheel. A motor 0.3 taller puts the lip at 0.0 at the worst stack | If the wheel rubs at the BOTTOM (on the bellmouth) after assembly, put M2 shim washers between the bell face and the cup floor on the two bell-face screws (that raises the wheel); M2 x 3 then needs M2 x 4 | nothing (fix at assembly) |
| O-4 | Filter media for the first build (R-4): the lead's 10.13 item 2 read literally does not fit the 10 mm frame | A wire-backed or un-pleatable media leaves no first filter | Lead decides; the reviewer's reading (re-fold flat MERV 13 media in the press) is now on the purchase list | M-C04 is fine either way for the reviewer's reading |
| O-5 | M2 tapping at JLCCNC (hub cup flange, 3 x M2) | No buildable fall-back with nuts | Ask in the quote; if no M2, stop the hub cup and tell the lead | M-FW03 |
| O-6 | Pack swelling room: the Jauch at its listed 10.5 leaves 0.84 above it (0.44 under the thermistors), against the 1.5 the stack was laid out for with a 10.0 pack | A swollen pack presses on the board's underside | Accepted by brief 10.12 (no measuring gate). Retire the pack if the head board no longer sits flat on its posts | nothing |

## 5. Height, layer by layer

Measured on the model after the corrections (3.0 mm glass, dia 281, nominal mould; z = 0 is the glass's outer sphere at
r 46). The seat plane is the underside of S1 on the pan rim.

| Layer | z from | z to | Thickness | Above the seat plane |
|---|---|---|---|---|
| S1 pan silicone 2.0 | -73.00 | -71.00 | 2.00 | 2.00 |
| seat-ring web M-D02 | -71.00 | -69.80 | 1.20 | 3.20 |
| S2 glass seat 1.6, squeezed | -69.80 | -68.25 | 1.55 | 4.75 |
| glass dome, inner edge corner to the outer sphere at r 46 | -68.25 | 0.00 | 68.25 | 73.00 |
| lower drum + drum top to the neck (foot z 0.30 on the hub's lugs) | 0.00 | 27.00 | 27.00 | 100.00 |
| neck to the collar top | 27.00 | 37.00 | 10.00 | 110.00 |
| head floor 1.5, silicone 0.5, spreader 0.5 | 37.00 | 39.50 | 2.50 | 112.50 |
| pack room (Jauch 10.5 at z 39.56-50.06, 0.84 free above it) | 39.50 | 50.90 | 11.40 | 123.90 |
| head board M-E01 | 50.90 | 51.90 | 1.00 | 124.90 |
| top ring M-G02 on its bosses (1.2 + 1.5) | 51.90 | 54.60 | 2.70 | **127.60** |

- Nominal: **127.60 mm** (limit 133.0). The tallest solid in the model is the top ring and its flush screws at z 54.60;
  the button cap top is z 54.40. The reviewer's changes are all below z 37 (R-3) or are wires (R-1, R-2): no change.
- Worst case: lower lid +4.226 (glass 4.2 thick, mould +2.0, dia 282, edge +0.5, sheets) + hub 0.10 + lower drum 0.30 +
  drum top 0.30 + head shell 0.30 + board 0.10 + top ring 0.05 = +5.376: **132.976 mm** (margin 0.024). With the 3.0 to
  3.2 mm glass asked for first: 132.25. The button cap stays under the ring by the ruler check of R-8.

## 6. Assembly order, as reviewed

Tools: hex keys 1.3, 1.5, 2.0, 2.5; small flat screwdriver (2 mm, for the push-in buttons); scissors; knife; ruler;
multimeter; tweezers or fingers; the hub spanner M-X06a and the nut key M-X06b; the cutting templates and the pleating
press of the order. Every key reaches its screws straight (checks section 3). "Wrong way" is what can be done wrong and
what shows it.

Lower lid (lid definition 11.2, measuring struck):
1. L1: cut S1, S2, G1, G2 on the templates M-X03A-D, the mesh on M-X03E; cut G6, G7, G8, S3 890, S7 302, S4 6 x 8, S5 456 with the ruler.
2. L2: bond S1 into the seat ring's recess (RTV108, three beads). Wrong way: S1 upside down shows its lips on top.
3. L4: seat ring bosses up; S2 on the web.
4. L5: dome onto S2, hole up, centred by eye in the wall.
5. L6: edge tube S3 pressed into the groove all round (joined end to end first).
6. L7: top ring on the wall, 12 x M3 x 10 countersunk, star pattern (2.0 key from above). Shows: no gap ring to wall by eye.
7. L8: S7 and G1 under the hub's flange, grease on the thread, hub down through the hole.
8. L9: G6 on the nut's collar, G2 on the nut, nut on by hand from below (count about 4.3 turns to touch-down).
9. L10: hub spanner on the lugs from above, nut key on the posts from below; tighten by feel (firm one-hand pull).
10. L11: lock: line a sight notch up with a hub notch, M3 x 6 dog-point screw from below (1.5 key). Wrong way: screw stops proud = not in a notch.
11. L12: six pads S4 on the ledge; two 67 mm carbon-pad discs in the G8 wrap pushed up to the three plug stops.
12. L13: acetal nozzle ring snapped over the land. Shows: rests on all six pads without rocking.
13. L14: media folded in the press M-X02, cut on the disc guide M-X01, potted in the frame; G7 in its groove; frame into the skirt.
14. L15: mesh bonded inside the basket cone.
15. L16: cord S5 into the skirt's groove; basket on, notches to keys, until it clicks.
16. L17: cartridge into the lid: ears into the entry legs, push, turn 20 deg clockwise. Shows: the three sight marks meet; wrong turn = marks apart.

Upper lid (architecture 6.4, simplified by brief 10.12 and this review):
17. U1 (A4): wheel onto the hub cup's flange (pins into the notches), clamp ring on, 3 x M2 x 4 from above (1.3 key), threadlocker. The motor is not on yet, so the key reaches.
18. U2 (A3): cup with wheel onto the motor's bell: stub into the bore, 2 x M2 x 3 from below through the wheel's eye (1.3 key). Shows: wheel spins true by eye.
19. U3 (A2): thermal paste on the motor's base; leads through the hat's slot at 0 deg; 4 x M2 x 4 from above into the base (1.3 key). Wrong way: a screw that stops before its head is flush = too long for the base; stop (O-1). The bell must still turn freely.
20. U4 (B1): M3 nuts into the four column-head slots and the four collar pockets.
21. U5 (B2): four sponge pads on the pilasters.
22. U6 (A2/B4): drum top upside down on a cup or tin; the fan group into the skin's opening from below, notch on the key, until the flange is flush (crush ribs). Shows: the wheel turns by hand without a sound; if it rubs above, shims under the motor (purchase line 8); if it rubs below, O-3.
23. U7 (B4): thermal pad disc on the hat boss. Fan board over the neck, motor leads up through its slot; board onto the three posts, 3 x M3 x 5 with washers (2.0 key).
24. U8 (B4): motor leads bent over, cut so that 8 mm stripped reaches each J1 entry, pushed in with the button pressed (2 mm screwdriver), tug test.
25. U9 (B4, REVIEW R-1): the 30 mm wire link into J3 (both poles, button pressed); the link plug into J5, its loop down through notch N3. Wrong way: without them the fan never starts (the log says "fan board not responding").
26. U10 (B5): head cable plug into J4; supply wires (140 mm, red pole 1) into J2.
27. U11 (D1): lower drum upside down: silicone ring and guard into the recess, inlet sleeve onto its hooks, sponge seal ring on it.
28. U12 (D5): four steel sleeves M-S01 into the stubs; drum halves together; 4 x M3 x 12 from below (2.0 key).
29. U13 (C0): four M2 nuts into the head shell's post slots.
30. U14 (C1): foil tape under the head floor; shell onto the collar, supply wires up the back slot, head cable up the front slot; at each floor boss washer, silicone washer, spacer M-S02; 4 x M3 x 12 button (2.5 key).
31. U15 (C2): aerogel disc, silicone ring, spreader plate.
32. U16 (C3a): head board held tilted about 60 deg on its back edge (USB-C side) resting on the head's rim: supply wires into J3 (red pole 1, button pressed), head cable plug into J5 from below.
33. U17 (C3b, REVIEW R-2): meter the pack's wires first (red +). Pack into its pocket, wire end to the left (-x); if its wires leave at a corner of that end rather than the middle, lay the pack so that corner is at the back (+y, nearer J2). With the board still tilted, its two wires into J2 (red pole 1), stripped 8 mm, or 16 mm folded double if thinner than 24 AWG. Wrong way: a reversed pack = meter reads minus; never connect it with USB plugged in (brief 10.11 item 4).
34. U18 (C5): fold the board down onto the posts, the pack wires along the corridor beside the pack, nothing under the posts; fold the head cable's slack to the right (x > 0), away from the radio module's antenna at the left front (x -14 to -5.5, y below -22), and the supply wires' slack under J2 and J3 at the back; button cap onto the switch with its tabs in the board's slots; top ring on; 4 x M2 x 8 (1.3 key). Ruler check of R-8 on the cap.
35. U19 (D6): upper lid onto the lower lid: hooks beside the lugs, press 0.5, turn 30 deg clockwise (LOCK arrow).
36. U20: first power-on with USB-C only: light ring shows the battery; button steps Off, Low, Medium, High.

## 7. What the reviewer could not check

- Any maker's drawing: the motor (patterns, H, thread depths, lead exit), the Jauch pack (outline, wire gauge, wire
  length tolerance), the Molex PicoBlade plug length and bend, the WAGO 2060 largest insulation diameter. The model uses
  the research's readings and estimates; O-1 and O-2 are the two that can scrap or block parts.
- Shop pages and stock (no web access was used in this review).
- Board-side facts: pin orders, the link plug's cavities and the boards' own design (out of the CAD scope).
- Air flow and heat: the R-3 relief adds a 0.3 mm step in the passage ceiling only between r 40.0 and 40.8 (est. far under
  2 % of any flow area); no flow or heat model was re-run.
- The lower lid's measuring steps that brief 10.12 struck (dome height, sheet thickness, go/no-go pins): the order above
  relies on the tolerance cases of the model instead; the S2b shim ring stays an optional part.
- A second, independent check of these corrections: there is none.
