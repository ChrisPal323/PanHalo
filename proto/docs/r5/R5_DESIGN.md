# R5 design definition: one power module through the glass

STATUS: **revision C** (31 December 2026) = revision B below **plus the changes of the next section, which win wherever the older text says something else**. The 3D model `../../cad/r5` and `R5_geom.py` are revision C. Nothing is built, quoted or measured yet.
Files in this folder: `R5_section.svg` / `.png` (half section, to scale), `R5_outside.svg` / `.png` (outside views, to scale), `R5_geom.py` (every size), `R5_numbers.py` (every calculated figure; run `python3 R5_numbers.py`; its section 11 holds the checks added in revision B), `R5_draw.py` (draws both pictures from the same sizes), `R5_challenge.md` and `R5_challenge_checks.py` (the challenge).

## Revision C: what changed

**Owner's rulings (31 December 2026).** No fire feature of any kind: the heat bead (part 21), its latch, test mode and rules are gone, and none replaces them. No beeper: warnings are light patterns. The USB port must have an easy cover. Everything below about the bead, the "fire stop" or "no rubber cover" is void.

| Subject | Now |
|---|---|
| Height | battery room 7.8 instead of 7.4; everything above it 0.4 higher. Top 127.6 above a 10 in pan, 132.4 worst case (limit 133.0) |
| Battery (18) | two cells for high temperature, each at most 52 x 34.5 x 6.2, about 1,100 mAh (VTCBATT VTC-LP603450H, discharge to 80 C by its data page; size, stock and full data UNCONFIRMED). Charged to 4.10 V a cell. No two-loose-cell fallback. **Solder and test first, stick the pack in last** |
| Battery temperature | measured by the sensor on the board over the pack. 55 C: Low goes to Medium. 60 C: light warning. 68 C: fan off, light warning carries on. High is held back above 45 C cell temperature until the cell maker allows more. Figures calc, to be set by a test |
| Light patterns | battery too hot: two quick flashes of the whole ring, pause, again and again; the instructions say "take the lid off the pan". Battery low: the last bit of the ring fades slowly in and out; the fan runs until the battery is empty, then stops |
| Tool slot | 3.2 x 1.2 under the head at 75 degrees, r 42.5, with a wall between it and the battery |
| Vent | closed over 70 degrees at each of the two grip sides, behind the same slats, so the band looks unbroken; the open parts are higher (6.9 instead of 4.5 square to the flow). Airflow check: see the README of the model |
| Basket stop | each hook slot ends in a pocket 1.0 deep: push up, turn, let go, and it drops in. Off: push up about 1.1, turn back |
| Filter | posts end at z 2.7, beam top z -18.5, so that the filter can rise with the basket. A ring rib with two gates on the cap lets the filter in one way only |
| Mesh (6) | one etched 304 stainless disc, 0.25 thick, 0.5 holes, **solid edge**, no wires |
| USB cover | a flap 17 wide, one piece with the glow seal (22), flush in the back wall, its lip plugs into the socket; pull at its lower edge. No added part |
| Food contact | steel, platinum-cured silicone and sealant with a written food statement. For the dyed nylon print none was found: do not eat what is cooked under the first prototype until the papers are there |
| Text in the instructions | not for gas flames, not for smothering fires; hold the lid at the two raised sides and lift it with the fan running; if the fan has stopped over boiling food, take the pan off the heat, wait, and use an oven mitt |
| Vent area | 22 open passages, 13.0 cm2 (keep 13.0); lower lip tip z 17.45, upper lip tip z 25.45 |
| Shapes | smooth S-shaped grip sides, tangent roof, one sweep on top of the rim, no swelling for the wires, no marks or ticks |

---

**Words used.** calc = worked out in `R5_numbers.py`. sim = from the airflow runs of the air judge (`judge_air,.md`). est. = estimate. UNCONFIRMED = nobody has checked it. No price is a quote. Sizes in mm. "r" is the distance from the centre line. "z" is the height above the glass top at the edge of its hole; the rim of a 10 in pan is 73.0 below that. r4 figures come from `R5_audit.md`. All temperatures of the battery are for a kitchen at 25 C unless another figure is given.

---

## 0. One page for the founder

**What it is.** The lid is now three things: a glass dome with one silicone rim; one sealed fan unit ("module") that drops through the hole in the glass from above; and one plastic cap that comes from below and turns onto the module's tube. The cap is the nut that holds the glass, the floor of the air slot and the housing of the filter. A steel basket turns onto the cap and holds the filter in. That is the whole lid.

**What you see.** A clear dome with a graphite rim. On it a low graphite drum, a slim neck and a round flat head. Four lines, and each has a job: the gap where fresh air goes in, one dark exhaust band with 36 fine equal vanes, the glowing 45 degree edge round the top, and the rim. No screw, no cap over a screw, no plug, no column, no rubber cover. The button is a small soft disc in the middle of the top, 0.6 below the surface.

| | r4 | R5 | Change |
|---|---|---|---|
| Kinds of part | 73 | **23** (20 as a product) | -68 % |
| Loose pieces in one lid | 147 | **29** (26 as a product) | -80 % |
| Parts made to our drawing (glass and boards counted) | 32 | **12** | -63 % |
| Fasteners (screws, inserts, washers, plungers) | 59 | **9 screws, all hidden** | -85 % |
| Pieces cut by hand | 10 or more | **5** (0 to 1 as a product) | |
| Circuit boards | 2 | **1** | |
| Build steps | 84, with 8 overnight waits and 14 jigs | **19**, one night of curing, 2 printed casting moulds | -77 % |
| Height above the pan rim | 127.6 | **127.2** on a 10 in pan, 126.0 / 124.8 / 123.6 on 11 / 12 / 12.5 in | |
| Height, worst case (limit 133.0) | 132.98 | **132.0** (calc) | |
| Mass | 1,456 g | **about 1,310 g** prototype, 1,160 g product (calc) | -10 % / -20 % |
| One prototype order (est.) | USD 2,500 to 4,900 | **USD 720 to 2,290** | less than half |
| The same, if the glass factory needs its own mould (est.) | 2,800 to 6,400 | 1,020 to 3,790 | |
| Product, material per lid at 1,000 (est., +-15 %) | 42.3 (earlier product design; r4 was never costed) | **about 39 to 40** | -5 to -8 % |
| Moulds and tools, once (est., +-30 %) | 99,800 | **80,000 to 92,000** | -8 to -20 % |

**Where the parts went.** r4 did not have too many parts because of the air or the filter. It had them because of joints: metal rings to hold the glass, a threaded hub and nut through the glass, a play-free twist-lock, columns bolted across the exhaust, a second board, a head built from layers. R5 removes the joints, so the parts that served them have no job left (list in section 12).

**What I chose, and why.** Two of the five concepts were level on the judges' points: D (21.5) and B (21.2). I started from **D**, because it won on the things that cannot be repaired later: the coolest battery, the best grip, and a lock that shows when it is not closed. D's one real fault was that its one-piece body cannot be moulded. The cure is **B's** fan unit: two bodies, with their joint hidden inside the exhaust band and the vanes standing on the lower one. So the design is D's layout with B's body split, B's glowing edge and soft button, and C's fire circuit. Concept E's low dome (20 mm lower) is left out: it runs 14 K hotter, its filter sees 123 C, and it needs a dome nobody has offered.

**What the challenge changed (revision B).** A second engineer attacked the first issue of this document. The idea, the counts, the height and the air openings held. Four places could not have worked with the sizes given, and all four are redrawn here without a new part and without a taller lid:
1. **The glass joint had no give.** Now three soft hollow silicone columns, part of the one gasket ring, are the spring (23 N, calc; 1.6 of travel). The cap's 12 ribs stay hard on the glass, so the 2.0 air nozzle does not depend on print or glass tolerance. The gasket is cast at home in a printed mould instead of being cut from a strip.
2. **The inner lock could not be opened by hand and could be closed wrongly without notice.** Each lock tab now has an ear to pull and a square ledge. If the lock is open, the ledge stands 1.4 over the end of the filter's post: the filter stays 4.2 proud and the basket cannot go on.
3. **The motor wires had no path and would have used the battery's swelling room.** They now run in a trench in the head floor. The push-in terminals do not fit anywhere in the head, so the five wires are **soldered** to the board.
4. **Filter, seal and basket clashed, and the seal needed 120 to 190 N.** The seals are now soft hollow silicone tube (21 N, calc), the basket hooks onto three pips of the cap, and the filter comes down lying in the basket.

**The five safety points** (section 9):
1. Fire: a heat bead in the exhaust stops the fan by a small circuit that needs no software (4 to 9 s after hot gas reaches the basket, calc; the 3 s goal is met only together with the software rule). A test mode proves the circuit itself at every build.
2. Handle: head overhangs by 25; 11.2 of finger height all round and 16.2 at the left and right sides.
3. Twist: the fan unit can only be unlocked from inside the lid with the filter out.
4. Swelling: the battery keeps 1.4 (26 %); no wire passes under or over it.
5. Sliding: four stepped seats in the rim. Pushed at rim height the lid must climb a step (24 N against 3.8 N flat, calc). Pushed at the head it tips first, at 13 to 17 N (calc).

**What you must decide or accept.**
1. **One temperature bead comes back** (struck on 28 November). Without it the fire point has no answer. About USD 0.30 in the product (est.).
2. **The fan unit no longer twists off from above.** Basket and filter come out first (about 30 s, est.), then the cap is unlocked from inside. That is the price of a lid that cannot drop its glass.
3. **It is not lower than r4 on a 10 in pan** (127.2 against 127.6). It is 1.6 to 4.0 lower on larger pans. A really lower lid needs new airflow runs first (section 13).
4. **Per lid the saving is small: 5 to 8 %, not one half.** Glass, basket, fan, battery and electronics are more than half of the material and are all still needed. The big savings are in the prototype order (less than half), in the build (19 steps instead of 84) and in the tools.
5. **The build needs a soldering iron for five wires,** and two small silicone castings the evening before.
6. **The battery is no cooler than in r4.** In a 25 C kitchen it reaches about 54 C at Medium; the fan stops at 58 C. In a kitchen of about 30 C a long cook at Medium reaches the stop (calc). r4 had the same limit. Low holds only for a short cook: the unit moves itself to Medium when the cells reach 55 C.

**Not proven yet, in order of weight:**
1. The one-piece silicone rim (no supplier has been asked; real pan rims have not been measured; 12 in and 12.5 in pans leave only 1.1 of play each).
2. The battery temperature in the head (a hand model, 2 to 3 K uncertain).
3. The glass joint: the spring force of home-cast silicone columns and the nozzle set by 12 printed ribs.
4. The lock check and the soft seals (calculated only).
5. The exact R5 shape has not been run in the airflow tool.
Four cheap tests settle 1 to 4 (section 14); the first costs about USD 45 to 80. **Do test 0 and ask three lid factories about the glass with a fitted stepped rim before any CAD.**

![Outside](R5_outside.png)

![Section](R5_section.png)

---

## 1. The decision in numbers

| Lens (judge) | A | B | C | D | E |
|---|---|---|---|---|---|
| Making and cost | 5.5 | 7 | 5 | 6 | 7.5 |
| Air, heat, safety | 5 | 7 | 6.5 | 8 | 3 |
| User and look | 5.8 | 7.2 | 5.9 | 7.5 | 6.6 |
| **Total of 30** | 16.3 | 21.2 | 17.4 | **21.5** | 17.1 |

**D against B, 0.3 points apart. What decides it:**

| Question | D | B | Taken |
|---|---|---|---|
| Battery pocket, Low / Medium / High (stop at 58 C; one model for all; 25 C kitchen) | 55.7 / 53.2 / 53.2 | 57.0 / 53.8 / 53.2 | D: slim neck dia 44, wide head |
| A cap that is not turned home | filter posts will not go in; the basket cannot be fitted | "nothing else warns you"; the glass can come loose | D's idea. As D drew it, it did not work (challenge B2); section 6 gives the shape that does |
| Finger room | 12.6, and 19.6 in two scoops, overhang 25 | 13 high, but a finger gets only 8 deep | D's overhang; the hidden scoops became an open raised side (16.2), see section 2 |
| Moulding the fan unit | cannot be moulded as drawn (24 vanes undercut up to 5.6) | straight pull, joint hidden in the vent | B's split |
| Light and button | 0.8 visible strip; button 0.2 recessed | lit 45 degree edge; soft button 0.5 recessed | B |
| Fire circuit | comparator, trip "110 to 130" | comparator, broken sensor counts as hot | C's latch, trip at 110, B's broken-wire rule |

D's faults were all shapes; B's worst fault (no warning for an open lock) is cured by the very thing that makes D what it is. So: **D's layout, B's bodies and top, C's fire latch.** After the opening of the head floor for moulding (section 11) D's battery advantage over B has shrunk to nothing at Medium (53.6 against 53.8); the choice now rests on the lock and the grip.

**Every fatal or serious flaw the judges found, and what removes it**

| Flaw (who had it) | Answer in R5 |
|---|---|
| One-piece body cannot be moulded (D) | Two bodies split inside the exhaust. 36 upright vanes on the lower body pull straight out |
| Grille plate must seal flat within 0.2 (D) | That sealing face no longer exists: skirt, deck and tube are one part |
| Turning gap 0.2 at the cap (D), 0.3 (B) | 0.4 on every turning fit between printed parts; a soft seal closes the gap |
| Fresh-air ring with no reserve, 12.40 (D) | 12.95 cm2: the lug pockets were moved below the glass, out of the ring |
| Vent 9 % smaller than r4 (D) | 4.5 wide, 13.85 cm2 (keep 13.0; r4 13.8) |
| Untested 20 degree vane twist (D) | Straight radial vanes |
| Basket hole size missing (D); webs 0.72 too thin (B) | 48 slots 3.0 x 9.6, webs 2.5 (C's idea); drawn 3.6 wide for the steel print, which closes them by up to 0.5 |
| Cells limited to 1.0 A, High needs up to 1.1 A (B, D) | One ready-made two-cell pack rated 2 A or more, with one protection board |
| Two loose protected cells in series (B, D) | Same pack: matched cells, one protection board, middle tap for balancing |
| Cell counted 5.2 thick (B) | 5.4 new and 5.8 used are in the stack; 1.4 and 1.0 free |
| Trip point "110 to 130" (D) | 110 C, fixed by two resistors |
| Light 0.8 strip, button 0.2 recessed (D) | B's glow seal: 45 degree edge 4.2 wide, button 0.6 recessed |
| Posts need a key (D) | The cross beam of the filter frame drops between two pairs of ribs under the cap; either of its two ways in is right |
| Scoops cut 7 mm notches into the head (D) | No scoops: the underside of the head rises 5.0 in a long arc at left and right |
| Cap not clicked: nothing warns (B) | Ledge on each lock tab: filter stays 4.2 proud, basket cannot go on |
| Basket and filter have nothing to grip (B, E) | Basket gripped by its slotted cone (dia 82 to 100) or its 14 high wall; filter lifted by its cross beam |
| Loose mesh disc in the dishwasher (B, C, D) | Mesh clipped under three hooks of the basket (product: welded) |
| Cap sags when warm: 1.6 plate (all) | 2.2 floor with 12 ribs under it, equal to a 3.3 plate (calc); PPSU in the product |
| Battery at the 58 C stop (A, C, E) | No step-up converter, slim neck, foil pad: about 56 / 54 / 54 (calc, est.) |
| Filter hot spot 123 C, vent at 15 degrees, exact dome needed (E) | r4's dome and r4's vent angle are kept |
| Stiff nylon-skin buttons, about 11 to 12 N (A, E) | Soft silicone button, about 3 N (est.) |
| Wide snap legs in the vent (A, E) | All 36 vanes equal, 1.2 thick; the bodies are joined by 3 screws sunk in three bosses under the deck |
| Hot metal top under the palm (C) | Plastic top |

---

## 2. The outside

- **Form.** Clear dome dia 281. Graphite rim dia 326.8. Drum dia 123, straight side, 18.2 high to the exhaust. Above the exhaust a soft shoulder (radius about 3) into a roof that rises 1.4 toward the neck, a neck dia 44 with fillets of about 4, and a round head dia 94 with a 3 radius on its lower edge. The head is 15.2 high at front and back and 10.2 at left and right, where its underside rises in a long arc.
- **Split lines, all of them** (assembled, seen from any side):
  1. Air in: an even gap of 5.0 between the drum's foot and the glass.
  2. Air out: the exhaust band. The joint between lower and upper body is inside it.
  3. Light: the glowing edge. Its two borders (head wall to seal, seal to top cap) are the only joints of the head.
  4. Rim to glass.
  In the moulded product the upper body shows one fine vertical line on each side of the neck (two mould slides). Nothing else.
- **Exhaust.** One dark band 5.2 high all round the drum, 18.1 above the air-in gap. 36 upright vanes, 1.2 thick, one every 10 degrees (10.7 apart at the face), all equal, set back 3.0 so they sit in shadow. Lips at 30 degrees, 6.5 long, lower lip sharp. No bolt, cap or column.
- **Grip.** Head overhangs the neck by 25. Finger height 11.2 all round (r4: 9.8, with 4.8 of overhang). At left and right the underside of the head rises by 5.0 over an arc about 70 long: 16.2 for the fingers there. Nothing is hidden behind the edge, so the shape comes out of a mould with two side slides. Given up against the first issue: hidden scoops 19.2 high (they could not be moulded) and 1.0 of height all round (the roof is thicker).
- **Under the head, not seen from the side or from above:** at the back a soft swell 13 wide and 1.6 deep from the neck to r 37 (the wire trench), and beside it a slot 3.2 x 1.2 for the tool that opens the top cap.
- **Light.** The 45 degree edge round the top, 4.2 wide on the slope (3.0 x 3.0), warm white (2,700 to 3,000 K). Off = dark, Low = one third, Medium = two thirds, High = full ring. Fire stop or fault = whole ring blinking. The joint between the end of the ring and its start is at the back, over the USB socket, where two lights have to stand 3 further apart.
- **Button.** Soft disc dia 14 in the middle of the top, 0.6 below the surface, same part as the lit edge, so it has no gap and cannot wobble. Press force about 3 N (est.; limit 2.5 to 4).
- **Charging.** USB-C in the side wall at the back, under the lit edge: a notch 9.6 wide in the top of the wall, closed above by the glow seal. Sealed socket, no rubber cover. Nothing of the board is visible through it.
- **Finishes.** Prototype: nylon prints dyed black and bead-blasted (ask for vapour smoothing on parts 12 and 23; UNCONFIRMED at JLC). Product: graphite (dark grey, not black), fine matt texture VDI 24, which hides fingerprints. Rim in the same graphite. Vanes the same colour; they read black in the shadow. Basket in plain steel, seen through the glass, with three small hook slots in its wall. Glow seal milky white when off.
- **Fasteners in sight: none.** 4 motor screws are under the battery, 2 wheel screws are inside the drum, 3 body screws are sunk head-down in three bosses under the deck, and the three spring columns of the gasket stand over them.

---

## 3. Part list

MJF = the black nylon powder print (PA12) of JLC3DP.

| No. | Part | Pcs | Prototype | Product | Job | Held by |
|---|---|---|---|---|---|---|
| 1 | Glass dome, dia 281, hole dia 92, 3.0 or 3.2 thick | 1 | tempered soda-lime glass from a lid factory; **r4 drawing unchanged**, so the quote request that is out stays valid | same | see the food; carries the lid | clamped between 3 and 4 |
| 2 | Rim with four stepped seats | 1 | silicone 60 A, fitted by the glass factory (UNCONFIRMED); else cast at home in a printed mould | moulded silicone | pan seal 10 to 12.5 in; stops sliding; soft edge | groove stretched over the glass edge |
| 3 | Hole gasket with three spring columns | 1 | silicone 40 A, cast at home in a printed mould, together with 22 | moulded silicone ring | soft bed on both faces of the glass; guards the hole edge; **its three hollow columns are the spring of the glass joint** | sits on the hole edge; columns in three bosses of 11 |
| 4 | Cap | 1 | MJF PA12 | PPSU, no glass fibre, self-extinguishing | nut; chimney; floor of the air slot; 12 nozzle ribs; filter seat; 3 pips for the basket; 2 lock tabs with ear and ledge | 3 lugs in the tube of 11, 20 degree turn, 2 teeth click |
| 5 | Basket | 1 | 316L steel print, wall 1.2 | drawn 304 steel, 0.4 | grease catcher, fat dish (10 ml), low fume inlet, cover; carries the filter | 3 hook slots on the pips of 4, 15 degree turn against seal 9 |
| 6 | Flame mesh disc, dia 140 | 1 | 304 wire cloth 40 mesh, wire 0.25, cut | welded into 5 | stops flames; fine grease | under 3 hooks of 5 |
| 7 | Filter frame with cross beam and 2 T-shaped posts | 1 | MJF PA12 | moulded PBT, part of the bought cartridge | holds the filter; its posts block the lock; its beam is the handle | lies in 5, pressed up against 4 |
| 8 | Pleated filter, dia 134 x 9.7 | 1 | pleated pack bonded into 7 (first build: r4's polyester pleats) | carbon-in-cloth pleats from a filter maker | smoke and smell | bonded into 7 |
| 9 | Filter seal: silicone tube 4 x 3, 454 long | 1 | bought tube, cut, bonded onto the flange of 7 | moulded lip, part of the cartridge | seals the filter to the cap; spring of the basket turn; renewed with every filter | bonded on 7 |
| 10 | Tube-end seal: silicone tube 3 x 2, 254 long | 1 | bought tube, cut, ends joined with a dab of sealant | moulded ring | keeps fresh air out of the chimney | groove in 4 under the flange of 11 |
| 11 | Lower body | 1 | MJF PA12 | PBT V-0, no glass fibre; straight pull | drum skirt, lower exhaust lip, 36 vanes, deck, bellmouth, finger grille, tube through the glass, 3 bosses | hangs in the lugs of 4; stands on the columns of 3 |
| 12 | Upper body | 1 | MJF PA12 | PBT V-0; two side slides | exhaust roof and upper lip, motor seat, neck, head bowl | 3 screws (17) from 11 |
| 13 | Fan wheel dia 80, 11 blades | 1 | MJF PA12, bore drilled | moulded | suction | 2 screws (16) on the motor bell |
| 14 | Motor 26 x 16.5, 1800 KV (r4 type) | 1 | bought | same class | turns the wheel | 4 screws (15) |
| 15 | Screw M2 x 5 | 4 | bought | same | motor | in the neck, under the battery |
| 16 | Screw M2 x 4 with washer head (dia 4.5 or more; stock UNCONFIRMED, else 2 washers) | 2 | bought | same | wheel | inside the drum |
| 17 | Screw for plastic 3 x 14 | 3 | bought | same (an ultrasonic weld is possible but would close the fan for good) | joins 11 and 12 | head-down in three bosses, under the columns of 3 |
| 18 | Battery pack, 2 cells in series, 7.4 V, 1,000 mAh, 2 A or more | 1 | ready-made pack, cells side by side (UNCONFIRMED); fallback two Jauch LP523450JU | same | energy, 7.0 Wh | stuck on 19 |
| 19 | Pad 1.0, soft foam with foil underside, sticky on both faces | 1 | cut | die-cut | cushion for swelling; heat shield over the open neck; holds the pack down | self-adhesive |
| 20 | Circuit board dia 88, parts on top only | 1 | JLCPCB, assembled | same | charging, control, motor drive, fire stop, light, switch, USB-C, fuse | on a ledge of 12, pressed down by 22 and 23 |
| 21 | Heat bead on two wires (glass, 100 kohm, rated 300 C) | 1 | bought | same | fire stop | clip in the roof of 12; wires sealed in a groove |
| 22 | Glow seal | 1 | translucent silicone 40 A, cast in a printed mould | moulded silicone | lit edge, button, splash seal, top of the USB notch | pressed between 12 and 23 |
| 23 | Top cap | 1 | MJF PA12 | PBT V-0 | closes the head | 1 hook in front, 3 snaps; opened with a 3 wide flat tool through a slot under the head |

**Counted from the table**

| Count | Prototype | Which | Product |
|---|---|---|---|
| Kinds | **23** | 1 to 23 | 20 (6 joins 5; 7, 8 and 9 are one bought cartridge) |
| Pieces | **29** | 20 single parts + 4 + 2 + 3 screws | 26 |
| Made to our drawing | **12** | 1, 2, 3, 4, 5, 7, 11, 12, 13, 20, 22, 23 | 12 |
| Fasteners | **9** | 15, 16, 17 | 9 (6 with a weld) |
| Cut by hand | 5 | 6, 8, 9, 10, 19 | 0 to 1 |
| Boards | 1 | 20, about 95 parts (est.; r4: 180 on two) | 1 |
| Casting moulds, jigs | 2 printed moulds | for 3 and 22; 2 more if the rim is cast and the pleats are folded at home | 0 |

Not counted as parts: the silicone sealant (one tube) that bonds the filter and its seal into the frame, joins the ends of seal 10, and closes the wire slot and the wire groove in the upper body. A rubber plug with five holes could replace the sealant in the wire slot: one more kind, one more piece, about USD 0.05 (est.), no curing. It is not taken, because the groove needs the sealant anyway.

---

## 4. Dimension table

All from `R5_geom.py`. Prints: general tolerance **+-0.3** up to 100 and +-0.3 % above (JLC MJF, R1). Every turning fit between printed parts has a gap of 0.4. Minimum printed wall 1.2.

### 4.1 The stack in z

| Level | z | Above the rim of a 10 in pan |
|---|---|---|
| Seat of a 10 in pan | -73.0 | 0 |
| Seats of 11 / 12 / 12.5 in pans | -71.8 / -70.6 / -69.4 | 1.2 / 2.4 / 3.6 |
| Basket dish, underside | -44.5 | 28.5 (room over a 10 in pan; 27.3 / 26.1 / 24.9 on the larger) |
| Basket flange (closed), top | -35.0 at r 50, -35.7 at r 74 | |
| Flame mesh | -34.9 to -34.3 | |
| Filter pack | -31.6 to -21.9; cross beam on top to -17.3 | |
| Cap skirt, lower end | -27.0 | |
| Cap floor (slot floor), top | -13.5 at r 42, -17.9 at r 74 | |
| Nozzle lip, top | -16.77 at r 75.5 (glass underside there -14.54) | |
| Tube of the lower body, end | -12.3; flange to r 42 up to -10.3 | |
| Lug of the cap, home | -10.3 to -8.1 | |
| Glass top at the hole | 0.0 | 73.0 |
| Drum foot | 0.3 | 73.3 |
| Gasket leg, top, at r 49.6 | 0.46 | |
| Boss face on the spring column | 7.66 (column 9.0 free, squeezed 1.8) | |
| Cap chimney, top | 7.5 | |
| Finger grille | 9.0 to 10.2 | |
| Deck | 10.2 to 11.7 | |
| Wheel | 13.6 to 24.3 | |
| Motor | 14.9 to 28.3 | |
| Lower exhaust lip, tip | 18.45 | 91.45 |
| Upper exhaust lip, tip | 23.65 | 96.65 |
| Roof, underside / top | 25.0 to 25.4 / 27.8 | 100.8 |
| Head underside | 39.0 at front and back, 44.0 at left and right | 112.0 |
| Head floor, top | 40.6 | 113.6 |
| Pad 0.6 (squeezed), cells 5.4, free 1.4 | 40.6 to 48.0 | |
| Board | 48.0 to 49.0 | 122.0 |
| Room for board parts (tallest 2.7) | 49.0 to 52.0 | 125.0 |
| Glow seal web | 52.0 to 52.8 | 125.8 |
| Top cap | 52.8 to **54.2** | **127.2** |
| Button top | 53.6 | 126.6 |

Worst case (calc): 127.2 + glass at its tallest 3.7 + lower body 0.3 + upper body 0.3 + cap and lugs 0.3 + top cap and seal 0.2 = **132.0** (limit 133.0). The glass figure is about 0.5 smaller than in the first issue because glass up to 4.2 thick is no longer accepted (est.).

### 4.2 Part by part

| No. | Part | Sizes |
|---|---|---|
| 1 | Glass | r4 drawing M-D01: outside sphere radius 172, hole dia 92.0 +0.5/0, edge dia 281, height 73.0 hole edge above pan seat with r4's rim. **Accepted: 3.0 or 3.2 thick, +-0.2 (2.8 to 3.4)**; dia 280 to 282; height +-2.0. The quote request allows 4.0 as well: a 4.0 glass needs a second gasket mould (columns 1.1 shorter) and a lower body with a 1.1 shorter skirt, not drawn here |
| 2 | Rim | outside dia 326.8; inner lip at r 119.0 to 120.5, 1.5 deep; seats r 120.5 to 132.8, 134.0 to 143.8, 145.0 to 153.5, 154.7 to 162.5; each seat 1.2 higher than the one inside it; steps slanted 45 degrees, 1.2 wide; groove for the glass edge 3.0 wide, 5 deep, stretched 2 %; section 199 mm2; about 206 g. **All seat radii are to be corrected after four real pans have been measured** |
| 3 | Hole gasket | closed ring, moulded at its own size (no stretch): web r 44.5 to 46.0 in the hole, upper and lower leg 1.5 thick out to r 54; 3 notches 2.0 wide x 0.8 deep in the bore for the fins of 11; **3 hollow columns** outside dia 8.6, inside dia 6.4, 9.0 high on the upper leg at r 49.6, at 60, 180 and 300 degrees |
| 4 | Cap | chimney bore dia 68.4, outside dia 73.4, from z -13.5 to 7.5; floor 2.2 thick (3.2 under the seal groove), top face flat to r 42 then falling 4.4 in 32 (7.8 degrees) to r 74; 12 stiffening ribs under it, 1.6 x 4.0 at r 44 to 46 falling to 2.0 at r 67; at 90 and 270 degrees the rib is a pair 4.6 apart for the filter's beam; nozzle lip at r 74 to 76.2; 12 nozzle ribs 1.5 thick at r 74.8 to 76.0, touching the glass; skirt dia 141.8 inside, 147.2 outside, down to z -27, its end unbroken; **3 pips** 6 wide x 1.3 proud x 1.4 high on the skirt's outer face at z -25.6 to -24.2; **3 lugs** 10 wide x 2.2 high x 1.6 proud at **0, 110 and 235 degrees**; **2 spring tabs** 12 wide x 16 long x 1.4 thick at 90 and 270 degrees, each with a tooth 2.4 proud outward at z 1 to 4, a ledge 1.0 proud inward at z 0 to 1.5 (square underside) and an ear 3.0 inward x 6 wide at z 4.5 to 7.5; groove 3.1 wide x 1.2 deep for seal 10 at r 38.9 to 42.0; one mark on the skirt edge |
| 5 | Basket | outside dia 150.4, wall 1.2 (product 0.4), wall from z -22.5 to -36.9 (14.4 high); closed flange r 50 to 74; slope from r 50, z -36 to r 41, z -43 with **48 slots 3.0 x 9.6**, round ends, webs 2.5 at the inner end (**print order: slots drawn 3.6 wide**, webs 1.9); closed dish r 0 to 40, floor 1.5 below the end of the slope; inner ledge at r 71.4 to 74.0, z -32.8 to -31.75; **3 hook slots** through the wall: entry 7 wide from the top edge to z -26.0, then 15 degrees sideways with a small bump at the end; 3 hooks 1.2 thick for the mesh |
| 6 | Mesh | dia 140, 40 mesh 304 cloth, wire 0.25 (37 % open) |
| 7 | Filter frame | ring r 67.3 to 70.4, z -31.6 to -21.6; flange to r 73.2, z -31.6 to -30.0; one cross beam 4.0 wide x 4.6 high on top, from ring to ring; 2 posts on the beam: flange 12 wide x 2.0 thick at r 30.7 to 32.7 with a rib 2.0 x 4.0 on its inner face, up to z 4.2, square end |
| 8 | Filter pack | dia 134 x 9.7; 22 pleats at 6.0 pitch, 390 cm2 of carbon cloth 2.1 thick; or r4's pleats, 878 cm2 of thin polyester |
| 9 | Filter seal | silicone tube 4.0 outside, 3.0 inside, on the flange of 7 at r 72.2; squeezed 1.0 against the end of the cap's skirt (0.4 to 1.6 with tolerances) |
| 10 | Tube-end seal | silicone tube 3.0 outside, 2.0 inside, at r 40.4; squeezed 0.6 (0.3 to 0.9) |
| 11 | Lower body | skirt dia 123 outside, 1.5 wall, z 0.3 to the lip; lower lip from r 55.87, z 15.20 to r 61.5, z 18.45 (30 degrees, 6.5 long, sharp); 36 vanes 1.2 thick, r 52.9 to 58.5, 6.0 high, tops 0.8 into a groove of 12; deck z 10.2 to 11.7 (12.0 inside r 38); bellmouth throat dia 52, top z 16.0, lip radius 5 about r 31, z 16 (as r4); grille z 9.0 to 10.2: inside r 24 rings 1.5 wide at 4.4 pitch with 6 spokes, from r 24 to 35 **36 radial ribs 1.5 thick that run up into the underside of the bellmouth**; tube inside dia 74.2, outside dia 79.0, down to z -12.3, with an end flange out to r 42, 2.0 high; 3 centring fins 1.6 thick in the ring, reaching 0.8 into the notches of 3; 3 lug pockets (entry slot 11 wide, run 20 degrees with a 0.6 ramp; wall left under the lug 2.0 at home, 1.4 at the start; housing 1.2 proud at z -12.3 to -6.5); 2 windows 12.6 x 3.4 for the lock teeth at z 1 to 4; **3 bosses** dia 12 under the deck at r 49.6, face at z 7.66 with a recess dia 9.0 x 1.0 for a column of 3, bored 3.4 with a counterbore dia 6.2 x 2.5 for the screw head; one mark at the drum foot |
| 12 | Upper body | upper lip from r 55.87, z 20.40 to r 61.5, z 23.65; **roof 2.4 thick** from r 22 to 50, thinning to 1.6 at the shoulder, underside z 25.0 to 25.4; groove 2.2 wide x 1.0 deep in the underside from the bead clip (r 43.3) to the wire slot; 3 posts dia 7 at r 49.6 down to the deck, pilot hole dia 2.5 x 13; motor plate z 28.3 to 31.3, 4 holes dia 2.3 on a dia 12 circle (measure the motor first; the other reading is a dia 17 circle), wire slot 3 x 8; neck dia 44 outside, dia 40 inside; head floor z 39.0 to 40.6, **open to dia 40**; wire trench 10 wide x 1.6 deep in the floor from the opening to r 36 at the back, with a swell of the same size under the head; bowl dia 90.0 inside, wall 2.0, top at z 51.2; board ledge at z 48.0; underside of the head 5.0 higher at left and right; USB notch 9.6 wide from z 47.7 to the wall top; slot 3.2 x 1.2 for the latch tool under the head at the back; 4 pockets 8 x 1.0 x 0.8 deep for the hook and snaps of the top cap (1.2 of wall left) |
| 13 | Wheel | r4's wheel A: dia 80, 11 blades, eye dia 54, exit width 8.5, lower shroud; hub screwed straight onto the motor bell: 2 holes dia 2.2 at 5.0 centres; **bore printed 1.2 and drilled 1.5**; 3 holes dia 3 in the hub so that air passes the motor |
| 14 | Motor | Flash 2004 class: dia 26, 16.5 long, mounting face at z 28.3, bell down; 3 leads 22 AWG, about 1.4 thick (R6) |
| 18 | Pack | 2 cells about 53 x 34.5 x 5.4 side by side plus a 3 mm protection strip: about 56 x 69 x 5.4; corner circle dia 89.3 in the dia 90.0 bowl; 3 wires (plus, middle, minus) |
| 19 | Pad | 56 x 69 x 1.0, foil down, sticky on both faces, covers the opening in the floor and the taped trench |
| 20 | Board | dia 88, 1.0 thick, 4 layers, all parts on top, tallest 2.7; notch for the USB socket; notch 8 x 2.5 at the back edge for the five wires, five solder pads beside it; 4 edge notches for the cap's hook and snaps |
| 22 | Glow seal | ring from r 45.0 to 47.0 on the wall top, 45 degree face from r 47.0, z 51.2 to r 44.0, z 54.2; a tongue down into the USB notch; web 0.8 under the top cap; button disc dia 10 x 1.4 on a flex ring 0.6 thick out to dia 14, plunger dia 5.2 down to the switch |
| 23 | Top cap | dia 87.2, 1.4 thick, hole dia 14.4 with a 0.4 chamfer; 1 fixed hook in front, 3 snap legs (left, right, back), 1.2 thick, through slits of the seal |

### 4.3 Fits and clearances

| Where | Number |
|---|---|
| Cap chimney in the tube | 0.4 radial |
| Spring columns of the gasket | squeezed 1.8 at nominal sizes; 1.0 to 2.6 over the likely tolerance of +-0.62 (design travel +-0.8); 0.2 to 3.4 in the worst case of +-1.58 |
| Filter post to the ledge of a lock tab | 0.5 clear when the lock is home; the tab needs 2.0 to open |
| Ledge over the end of the post when the lock is not home | 1.4, square on square |
| Lock tooth in its window | 2.0 engaged; 1.5 stays engaged with a filter in |
| Tab strain when it rides over | 1.64 % (calc); pull on each ear 6.0 N (calc) |
| Basket wall to cap skirt | 0.4 radial; pips reach 0.9 into the 1.2 wall |
| Wheel to roof / to bellmouth lip | 1.0 / 1.0 (as r4) |
| Wheel tip to posts | 6.1 |
| Vane tops in the roof groove | 0.8 deep, 0.3 side play |
| Pack to bowl | 0.35 on the corner circle |
| Pack free height | 1.4 new, 1.0 at the maker's used maximum; five wires 6.0 wide x 1.4 high lie in the 10 x 1.6 trench below the pad |
| Top cap in the glow seal | seal squeezed 0.2 on its edge |
| Fresh-air gap at the drum foot | 5.0 square to the glass at nominal sizes; it follows the glass and print tolerances (+-0.6 likely) |
| Nozzle | 2.00 square to the glass, set by 12 ribs that the spring holds on the glass. Rule: at least 9 of 12 ribs touch, gap 1.8 to 2.3 everywhere |

---

## 5. Air path

The slot floor, the nozzle, the basket inlet, the wheel, the bellmouth and the outside of the drum keep r4's sizes. The parts that changed around them are D's, whose slot was run in r4's airflow tool by the air judge and passed (jet on the glass to r 119, smoke at the glass 0.026 of the exhaust value, exhaust 68.9 C, weakest suction at Low 7.9 Pa; sim).

| Opening, in flow order | R5, cm2 (calc) | To keep | r4 |
|---|---|---|---|
| **Fresh air.** Gap at the drum foot, 5.0 | 19.5 | 19.5 | 19.5 |
| Under the deck, past 3 bosses | 26.9 | 17.7 or more | 17.7 |
| Ring between tube and gasket, less 3 fins | **12.95** | 12.4 or more, and not much more | 12.4 to 12.8 |
| Turn above the tube-end flange / entry of the slot under the gasket | 21.8 / 25.8 | 16.8 or more | 16.8 to 18.9 |
| **Nozzle 2.0 at r 75.5, less 12 ribs** | **9.13** | **9.1** | 9.2 |
| **Fumes.** Basket slots, 48 x 26.9 mm2, on the slope r 41 to 50 under the closed flange | **12.90** | **12.9** | 12.9 |
| Flame mesh, 37 % open, the part inside r 50 that lies over the slots | 28.9 | 26 or more | 26 |
| Spreading under the filter, 2.7 high at r 50 | 8.5 for 44 % of the air: acts like 19.1 | 12.9 or more | |
| Filter cloth | 390 (carbon cloth) or 878 (r4 pleats) | 881 with r4's cloth | 881 |
| Over the filter into the chimney, less 2 posts | 11.8 for 74 % of the air: acts like 16.0 | 14.4 | 14.4 to 15.0 |
| Chimney bore, less 2 posts, 2 ears, 2 ledges | 35.5 | not the narrowest | 34.2 |
| Finger grille | 25.3 | 23.1 | 23.1 |
| Wheel eye | 14.2 | 14.2 | 14.2 |
| **Exhaust, 4.5 wide at 30 degrees, less 36 vanes** | **13.85** | **13.0** (r4 13.8) | 13.8 |

- Speeds at Medium (calc): nozzle 4.4 m/s, exhaust 3.6 m/s.
- The exhaust's lower lip is 18.1 above the fresh-air gap (r4 18.2), both lips at 30 degrees and 6.5 long: the rule of the outside airflow study is met.
- **What differs from the simulated D slot:** nozzle 2.00 instead of D's drawn 2.1 (9.13 against 9.7 cm2), ring 12.95 instead of 12.40, vent 13.85 with straight vanes, a flange at the tube end, three columns instead of six feet. B's slot (nozzle 9.2, ring 12.7) also passed, so R5 lies between two shapes that passed. **A confirming run of the exact R5 shape is still owed** before the glass is ordered; I expect no change (est.).
- **Not simulated for any concept:** the 12 ribs, the outside air with the new neck, High, a 260 C pan, a 10 in pan, a leaky rim, and the dome sitting 1.2 to 3.6 lower on the larger pans.
- **Leaks.** Without seal 10 the 0.4 gap between chimney and tube would pass 0.55 L/s of 4 (calc); that is why the seal stays. The two lock windows pass about 0.10 L/s of clean air from the ring into the chimney (challenge, calc): 2.5 %, accepted. A gap of 0.2 at seal 9 would let about 10 % of the fume pass the filter (challenge, calc); that is why seal 9 is a soft tube with 1.0 of squeeze and not a hard ring with 0.3.
- **Filter loss at Medium:** carbon cloth 34 Pa (calc from a maker's sheet, UNCONFIRMED); r4's pleats 43.8 Pa (r4 model). r4's pack and plug together were 56.7 Pa, so the fan has more reserve, not less.
- **Steel-printed basket:** JLC's steel print can close openings by up to 0.5. Slots drawn 3.0 would give 10.3 cm2, drawn 3.4 would give 11.8, drawn 3.6 give 12.6 (calc). Order 3.6, measure, and file the last 2 % if needed.

---

## 6. Filter, lock, and how the user handles them

**The cartridge** is frame 7 with pack 8 bonded in and seal 9 bonded on: one piece in the hand. It holds 12 g of carbon inside the cloth (calc; r4's plug held 15 to 25 g). The frame is drawn so that **r4's own pleat pack (dia 134 x 10, polyester) also fits**. The first prototype uses that pack without carbon: it is the filter all r4 airflow numbers were made with.

**Changing the filter (no tool, about 30 s, est.)**
1. **Wait about 10 minutes after cooking** (est.): the steel basket is at 92 to 117 C when the hob is switched off.
2. Lift the lid by its head and hold it level over the pan or the sink. With the other hand grip the basket by its slotted cone, like a jar lid, turn it 15 degrees and lower it about 40. **The filter comes down lying in the basket.** The fat dish holds about 10 ml.
3. Put the lid down on its rim. On the table, lift the old filter out of the basket by its cross beam and lay the new one in.
4. Lift the lid, offer basket and filter up, posts first. Turn the filter a little until its beam drops between the ribs (two ways, both right). Turn the basket 15 degrees to the bump.

**Never turn the lid over with the basket on:** standing on its head it tips at a push of 5 N at the rim (calc), and the fat runs out. The user's page must say this.

**Washing.** Basket with its mesh: dishwasher. Glass, rim, gasket and (product) cap: dishwasher; the printed nylon cap by hand. Module: wipe only; it sits behind the filter and never meets unfiltered fume.

**Taking the lid apart for washing.** With basket and filter out, lay the lid on its head on a folded towel and hold the head. Reach into the chimney with thumb and finger, pull the two ears toward each other (2.0 each, 6.0 N each, calc), turn the cap 20 degrees and lift it out. Module, glass with rim and gasket, and cap are then three pieces. Putting it back: the cap goes in one way only (three lugs at 0, 110 and 235 degrees); press it down against the spring (about 43 N with the seal, calc; about 1.0 N m of turn, 1.8 at worst) and turn to the click. The mark on the cap's skirt then stands under the mark at the drum foot, seen through the glass.

**What the lock does by itself** (calc; test 0 must show it)
- **Cap not turned home:** the teeth ride on the bore of the tube and each tab leans 1.9 into the chimney at the height of its ledge. The ledge then stands 1.4 over the square end of the filter's post. The post is T-shaped, 22 times stiffer than the flat strip of the first issue, and buckles only above about 400 N. The filter stays 4.2 proud, the hook slots of the basket cannot reach the pips, the basket cannot be fitted.
- **Filter at the wrong angle:** its beam (top at z -17.3) stands on the ribs under the cap (lower edges at z -19.7 to -21.1): the filter stays 2.4 to 3.8 proud, the basket cannot be fitted.
- **Filter in:** the posts stand 0.5 behind the ledges. A tab needs 2.0 to open and can move 0.5: the lock cannot open, whatever is twisted or pulled, and 1.5 of each tooth stays in its window.
- **Filter forgotten:** the basket still hangs on its pips, but nothing presses it against its bumps, so it rattles and can be turned off with one finger. The lid works, but the fan gets dirty. r4's filter switch is gone. The cook's page must say "never without a filter".

---

## 7. How each part is held, with nothing in sight

| Joint | How | Load check (calc) |
|---|---|---|
| Rim on glass | groove stretched over the edge, as on shop lids | hangs 2 N |
| **Glass between module and cap** | from below, 12 rib tips of the cap touch the glass at r 75.5; from above, three hollow silicone columns of the gasket push the module up off the glass. The lugs of the cap stop that movement. So the ribs are always pressed on the glass, and the columns take up every tolerance | spring 13.0 N/mm (9.5 to 16.4 for silicone between 1.1 and 1.9 MPa, est.). Force 23 N at nominal sizes, 13 to 34 N over the likely tolerance. Module, cap, basket and filter weigh 5.4 N, so on a pan the ribs press on the glass with 8 to 28 N. Lifted, glass, rim and gasket (7.4 N) hang on the ribs: cap edge drops 0.06 cold, 0.14 at 75 C, 0.42 for a jerk of 3 times the weight at 75 C |
| Cap on the tube | 3 lugs, 20 degree turn up a 0.6 ramp to a stop; 2 teeth click into windows | lift of 3 times the weight, 38 N: lug bearing 1.1 MPa, lug shear 0.6 MPa, bending in the 2.0 wall under the lug 1.9 MPa (nylon: 12 short, 3 long); 10 MPa at 200 N. Twist of 5 N m: 68 N per tooth, 1.9 MPa |
| Basket on the cap | 3 hook slots on 3 pips, 15 degree turn, sprung by seal 9 | 3 N plus the seal: 21 N at nominal squeeze, 9 to 34 N over the tolerance; turn 0.6 N m, 1.0 at most (r4's rule for a push by hand: 40 N) |
| Filter | lies on the basket's ledge, pressed against the end of the cap's skirt through seal 9 | |
| Mesh | under 3 hooks of the basket | |
| Lower to upper body | vane tops in a groove; 3 screws for plastic up through three bosses into three posts | 13 N per screw at 3 times the weight (pull-out over 300 N, est.); 34 N each in shear at 5 N m. The roof that carries the posts is 2.4 thick: at 75 C it sags 0.07 to 0.17 at the wheel tip when the lid is held and 0.21 to 0.51 in a jerk of 3 times; the gap to the wheel is 1.0 |
| Motor | 4 x M2 from above through the neck | |
| Wheel | 2 x M2 with washer heads into the bell | motor and hub may reach 83 to 87 C, about 103 C with a full filter and the hottest exhaust (challenge, est., +-40 % on the rise); nylon is good for 100 to 110. Measure it (section 14) |
| Pack | stuck on the pad | cannot fall onto the board when the lid is turned over |
| Board | on its ledge, held down by seal and top cap; tied to the module by five soldered wires with 15 of slack | |
| Glow seal | between wall top and top cap | |
| Top cap | 1 hook in front, 3 snaps; a 3 wide flat tool through the slot under the head lifts the back snap | |
| Heat bead | clip in the roof; its wires lie in a groove under the roof, filled flush with sealant | the wires never cross the wheel in the open |

---

## 8. Electronics

**One board (20)**, dia 88, 4 layers, 1.0 thick, all parts on the top side (the cheaper assembly class), about 95 parts (est.). It is a new layout made from blocks of the two r4 boards; the step-up converter and everything struck on 28 November is left off.

| Block | Part (stock at LCSC UNCONFIRMED where said) | Note |
|---|---|---|
| USB-C socket | sealed, sunk type, GCT USB4715 class (height and shell size UNCONFIRMED) | 5 V only; sits in an open notch of the wall |
| Charger for 2 cells from 5 V, with balancing | TI BQ25887 (C2761614, UNCONFIRMED) | charges only at 0 to 45 C cell temperature |
| Fuse | one chip fuse 3 A at the pack input (type UNCONFIRMED) | the pack's own protection board (2 A or more) is not the only guard |
| Controller | ESP32-C3-MINI-1-H4X as r4 (C41349510) | keeps r4's planned firmware base |
| Motor driver | TI MCF8316A as r4 (C3681167) | runs straight from the pack, 6.0 to 8.4 V; no step-up |
| **Fire stop** | bead 21; dual comparator; one latch (flip-flop); one transistor and resistor for the test mode | see below |
| Light | 36 warm-white LEDs at r 41.4, three groups of 12, three transistors, **one resistor for each LED** | each LED alone on the pack voltage, so the ring does not fade below 6.6 V; brightness is levelled in software from the measured pack voltage. The two LEDs beside the USB socket stand 3 further apart |
| Button | one 1.6 N press switch in the centre | |
| Cell temperature | one sensor on the board over a copper pad, pack 1.4 below | reads about 2 K low (est.): **the software adds 2 K**, so the 58 C stop does not come at 60 C. To be set from test 2 |
| Connections | **five solder pads** at the back edge for 3 motor wires and 2 bead wires; one low 3-pin plug for the pack, 2 A or more (type UNCONFIRMED; else 3 more pads) | see "Why soldered" below |

**Off the board, as the brief allows:** motor, battery. The button's switch is on the board; the button itself is part of seal 22. The bead is the one sensor off the board.

**Why soldered.** The first issue named push-in terminals of the WAGO 2059 class (2.7 tall). Our own research R8 rejects them: they are made for solid wire and do not hold the motor's stranded leads. The type R8 recommends (2060) is 4.5 tall and 13.1 long. On top of the board there is 3.0 of room. Under the board the only free space is behind the pack: 10.25 deep in the middle, where the sunk USB socket has its notch (calc). Five poles do not fit anywhere. So the five wires come up behind the pack, pass a notch in the board's edge and are soldered to five pads. Height is not touched. The cost is a soldering iron in the tool list. For the product the motor maker fits a low plug (UNCONFIRMED).

**Where the wires run.** Motor leads and bead wires go up through the slot in the motor plate into the neck, through the open head floor at the back, along a trench 10 wide and 1.6 deep in the floor (closed with a strip of tape, then covered by the pad) and up behind the pack. The five wires need 6.0 x 1.4; nothing lies between pad and pack, so the 1.4 of swelling room is whole. The slot in the motor plate is closed with sealant (build step C): open, it would pass about 0.05 L/s of exhaust air with a dew point of about 57 C onto a battery at 54 C (challenge, est.).

**The fast fire cutoff**
- The bead hangs in the exhaust just outside the wheel (r 43.3, z 22.9), free in the air. Its two wires go straight up into a groove in the underside of the roof, run in it to the wire slot and are sealed in flush.
- Comparator A trips when the bead is above **110 C** (worst normal exhaust: 84 C). Comparator B trips when the bead reads open (broken or missing wire). A shorted bead reads as hot. Either sets the latch.
- The latch drives the driver's off pin (DRVOFF high = all six switches off) **directly, without the controller**. It stays set until the bead is below 60 C **and** the button is pressed.
- The controller reads the same bead and also stops the fan when the bead is above 85 C and rising faster than 2 K/s. The 85 C gate is needed because a cold lid on a hot pan also warms its exhaust at about 4 K/s.
- Seconds from hot gas at the basket to fan off (calc; includes about 9 s of delay in the filter):

| Gas | Circuit alone | With the software rule |
|---|---|---|
| 160 C | 8.7 | 4.2 |
| 200 C | 6.3 | 3.3 |
| 300 C | 4.2 | 2.3 |

- **The 3 s goal of the old specification is not met by the circuit alone.** A bead in front of the filter would take 0.6 to 1.8 s but sits in grease; it is not used. With the fan off, a pan fire gets air for about 0.7 kW instead of about 14 kW (audit, calc).
- **Test mode, so that the test proves the circuit and not the software.** A hair dryer gives only about 80 to 120 C (est., UNCONFIRMED): below 110 C the circuit can never trip, and above it the software rule would stop the fan first. So: hold the button while plugging in the charger. In test mode the software rule is off, and the controller switches one resistor onto comparator A that lowers its trip point to 70 C. If that transistor ever stuck on in normal use, the fan would stop too early, never too late. The light tells which path stopped the fan: fast blink = the latch (circuit), slow blink = software. Build step 7 uses it every time.

**Where the heat goes** (all for a 25 C kitchen; fan stops at 58 C, cells rated 60 C)

| | r4 | R5 |
|---|---|---|
| Heat made in the head at Low / Medium / High | 0.17 / 0.32 / 0.89 W, plus 0.80 W (Medium) on the fan board | **0.35 / 0.55 / 1.15 W in all** (est.) |
| Heat made by the motor itself, below the head | 0.72 / 0.99 / 1.73 W into an aluminium hat and cup | the same loss, between two nylon walls; three holes in the wheel hub let air pass the motor |
| Path out of the head | hat, pad, spreader, foam, washers | copper of the board to the top cap and the head wall; the head is dia 94 and stands on a dia 44 neck; the foil pad shields the pack from below |
| Battery pocket, Low / Medium / High | 56 / 53 / 53 C | **56.2 / 53.6 / 53.5 C** if the foil pad halves the heat that comes up the open neck (est.); 57.3 / 54.5 / 54.2 if it does nothing (calc, judge's model, good to 2 to 3 K) |
| The same with the head floor closed except a dia 22 hole (cannot be moulded; possible in a print) | | 55.7 / 53.2 / 53.2 |
| With a worn filter (losses +30 %, exhaust +5 K) | 57 / 55 / 53 | 59.3 / 56.8 / 57.0 |
| Kitchen at 30 C | not calculated | 60.3 / 57.7 / 57.6 |
| Kitchen at 35 C | not calculated | 64.4 / 61.8 / 61.8 |

- **What this means.** In a 25 C kitchen Medium and High have about 4.5 K to the stop. Medium reaches the stop in a kitchen of about 30 C (calc). r4 had the same weakness. If the motor makes the neck 15 K hotter than the model assumes, add 0.8 K (est.).
- **Low is a short-cook setting.** It settles at 56.2 C, above its own step-up at 55 C, already in a 24 C kitchen (calc). In a long cook the unit moves itself to Medium (the light then shows two thirds). "134 min at Low" is battery time, not a promise for one long cook.
- Rules kept from r4: Low steps up to Medium when the cells reach 55 C; the fan stops at 58 C; no charging above 45 C.
- Measures held in reserve if test 2 comes out hot: a bright foil under the head (about -0.6 K, concept D, est.); a foil disc on the motor plate; a closed head floor in the print (see the table).
- Pack current: 0.28 / 0.45 / 0.97 A at 7.4 V, 1.12 A at High on a nearly empty pack. Hence the pack rated 2 A.
- Run time on 70 % of the charge, as r4 counts: **134 / 85 / 40 min** (r4: 120 / 72 / 42).

---

## 9. The five safety points

| Point from the review | Answer | Numbers | State |
|---|---|---|---|
| **1. Nothing fast stops the fan in a pan fire** | Bead in the exhaust, comparator and latch on the driver's off pin, no software in the path; software rule on top; broken wire counts as fire; restart only by the button after cooling. Wires sealed in the roof; test mode at every build | trip 110 C; 4.2 to 8.7 s by the circuit, 2.3 to 4.2 s with software (calc); fire air 14 kW down to 0.7 kW. Product cap in PPSU, because a nylon cap melts at about 180 C and would let filter and basket fall | answered in principle; 3 s not met by the circuit alone; bead response and a real fire untested |
| **2. Handle is a 9.8 gap with 4.8 overhang** | Head dia 94 on a neck dia 44; underside raised at left and right | overhang 25; finger height 11.2 all round, 16.2 at the two sides over about 70 of arc | answered; dia 94 may be wide for small hands (K14: weaker above 85 to 90, low confidence): print it and try |
| **3. Twisting a stuck lid unlocks the fan unit** | There is no lock on the outside. The cap's lock is inside the chimney, behind basket and filter, and the filter's posts block it. A twist on the head turns module and cap together; they slip on the glass or the lid turns on the pan. A lock that is not home keeps the filter out | tooth engaged 2.0, free travel 0.5; 5 N m gives 1.9 MPa on the teeth; ledge 1.4 over the post; wall under each lug 2.0 | answered by calculation; test 0 must show that the filter cannot be fitted over an open lock with 50 N |
| **4. Pack has under 1 mm to swell** | Pocket 7.4 for a 5.4 pack on a soft pad; above it only the flat bare underside of the board; wires in a trench below the pad | 1.4 free new (26 %), 1.0 at 5.8 (19 %); maker's rule 15 % = 0.81 | answered |
| **5. Flat underside slides off a pan** | Four seats, each 1.2 above the one inside it, 45 degree steps; a 1.5 lip inside the 10 in seat | free shift before a step meets the pan: 3.5 (10 in), 2.7 (11 in), 1.1 (12 in), 1.1 (12.5 in); 2.8 / 3.0 / 2.0 / 2.3 on 26 / 28 / 30 / 32 cm pans (calc, rim 3 wide assumed). Pushed at rim height the lid must climb: about 24 N against 3.8 N for flat sliding (calc, friction 0.3). Pushed at the head it tips first, at 13 N (10 in) to 17 N (12.5 in) | mostly answered; pan sizes are assumed; test 1 |

Also kept: the flame mesh behind the basket slots. It is **one** flame barrier, not two: the slots are 3.0 wide, wider than the gap that stops a flame (about 2 to 2.5, recalled, UNCONFIRMED). r4 had 1.5 slots and two mesh layers. A second mesh disc would be one more piece. No glass fibre in any part; gas hobs stay excluded as in r4.

**What sits how hot** (r4 studies and the judge's runs of D's slot; induction and electric)

| Part | Temperature, C | Material | Takes |
|---|---|---|---|
| Rim | 154; 182 on a 260 C pan | silicone | 200 to 230 (ask the maker) |
| Glass | 86 to 104 | tempered glass | far more |
| Basket, mesh | 92 to 117; 128 with a leaky rim | steel | far more |
| Filter and frame | 77 to 88; 116 with a leaky rim | polyester or carbon cloth, nylon | about 100: the leaky case is over it, as in r4 |
| Cap | 77 to 86; 102 in r4's hottest pan case | nylon print; PPSU product | 100 to 110; over 200 |
| Wheel, bodies at the exhaust | 68 to 84 | nylon | 100 to 110 |
| Motor, wheel hub | 83 to 87; about 103 with a full filter (est., +-40 % on the rise) | nylon hub, steel screws with washer heads | 100 to 110: at the limit, measure |
| Gasket, columns, tube | 36 to 41 | silicone, nylon | far more |
| Head, outside | air at 47 to 63 | nylon | 100 |
| Pack | 54 to 56 (25 C kitchen) | | stop at 58, rated 60 |

---

## 10. Assembly: 19 steps, one night of curing, one evening

Tools: one driver for M2, one for the 3 mm screws, a 3 wide flat screwdriver, scissors or a knife, a wire stripper, a **soldering iron**, a 1.5 drill, a hair dryer, drills of 1.8 and 2.4 as gauges, a kitchen scale. Two printed casting moulds. One tube of silicone sealant, one two-part casting silicone.

**The evening before (everything here cures in the same night)**

A. Mix the casting silicone. Fill the mould of the glow seal (22) and the mould of the gasket (3). (Also the rim mould, if the rim did not come fitted.)
B. Bond the pleat pack into the frame (7) with a bead of sealant; hold it against a light: no gap. Bond the seal tube (9) onto the flange, joint closed with sealant. Close seal tube 10 into a ring with a dab of sealant.
C. Upper body (12): motor into its seat from below, 4 screws M2 x 5 from above through the open head. Lead its three wires up through the slot. Click the heat bead into its clip, press its two wires into the groove under the roof and lead them up the slot. Fill the groove flush with sealant and close the slot round the five wires.

**Module**
1. Drill the wheel's bore to 1.5. Wheel onto the motor from below; 2 screws M2 x 4. Spin it by hand: it must not touch the roof or the sealed groove.
2. Lower body on, vanes into the groove; 3 screws 3 x 14 up through the three bosses. Spin again.
3. Lay the five wires side by side in the trench of the head floor and tape over them. Stick the pad in, foil down. Stick the pack on it.
4. Stand the board on its back edge. Solder the five wires to their pads (motor in any order, bead in any order). Plug in the pack. Lay the board down on its ledge, USB socket in its notch, wires folded behind the pack.
5. Lay the glow seal on. Hook the top cap in at the front and press it down to three clicks.
6. Charge. Test Off, Low, Medium, High and the light. **Balance:** run at High and hold the head. If it buzzes, take the lower body off (3 screws), stick a small piece of tape on one blade, and try again; move the tape until it runs quiet.
7. **Fire stop.** Start in test mode (button held while plugging in). Blow the hair dryer into the exhaust: **the fan must stop within about 10 s and the ring must blink fast.** A slow blink or no stop means the circuit is dead. Do not skip this.

**Lid**
8. Push the gasket onto the edge of the glass hole. (Stretch the rim onto the glass if it did not come fitted.)
9. Lay seal 10 into its groove in the cap.
10. Stand the module on its head on a folded towel. Lay the glass over the tube and turn it until the three fins drop into the notches of the gasket and the three columns sit in their bosses. Put the cap in (one way only), press it down and turn it 20 degrees to the click. The two marks meet. Try to turn it back without touching the ears: it must not move.
11. Check the nozzle: at least 9 of the 12 ribs touch the glass (a strip of paper must not slide under them), and the shank of a 1.8 drill slides into the slot everywhere while a 2.4 one does not anywhere. Press the glass toward the head with the kitchen scale beside the drum until it leaves the ribs: the scale must show 6 to 27 N (the spring's 13 to 34 N less the 7.4 N that glass and rim weigh in this position).

**Filter**
12. Press the mesh disc under the three hooks of the basket.
13. Lay the cartridge into the basket.
14. Offer both up, posts first; turn the filter until it drops; turn the basket 15 degrees to the bump.
15. Once per build: take basket, filter and cap off again, put the cap in **without** turning it home, and try to fit the filter. It must stay about 4 proud. Then close everything properly.
16. Turn the lid over. Smoke test on a pan: the smoke must go to the centre and the glass must stay clear.

About 55 hand operations (est.; r4 had 84 steps with several operations each).

| Mistake | What stops it |
|---|---|
| Pack plug reversed | keyed plug; fuse; the board survives reversal and tests the cells before switching on |
| Motor wires in any order | harmless; the direction is set once in software and seen in step 6 |
| Motor screw too long | one length only in the kit |
| Wheel rubs or shakes | seen in steps 1, 2 and 6 |
| Bead touching the roof | the clip holds it 2 free in the air; step 7 shows a slow bead |
| Fire circuit dead, software alive | step 7: slow blink instead of fast |
| Gasket turned so that the columns miss the bosses | the fins do not enter the notches; the glass does not go down |
| Cap in at the wrong angle | impossible: uneven lugs |
| Cap not turned home | filter stays 4.2 proud, basket cannot go on (step 15 proves it once) |
| Filter at the wrong angle | beam on the ribs: 2.4 to 3.8 proud, basket cannot go on |
| Joint too loose or too tight | step 11, kitchen scale; cure: cast a gasket with taller or shorter columns |

---

## 11. Making it

| Part | Prototype source | Watch |
|---|---|---|
| 4, 7, 11, 12, 13, 23 | JLC3DP, MJF PA12, dyed black | walls 1.2 or more; tolerance +-0.3; moving gaps 0.4 (JLC asks 0.6 for parts printed together; these are printed apart); the cap is 152 wide and will bow 0.3 to 0.8: the spring columns take that up, and step 11 checks the result. Order part 12 once with the open head floor and once with a closed one (dia 22 hole) for test 2 |
| 5 | JLC3DP, 316L steel print | slots drawn 3.6 (section 5); ask for a 1.2 wall; at 1.5 it weighs about 280 g |
| 20 | JLCPCB, assembled, one side | chips to check in stock: charger, driver, sunk USB socket, fuse |
| 1 | pan-lid glass factory, r4 drawing | may need its own mould (USD 300 to 1,500, est.): no shop lid matches this dome. Ask for 3.0 or 3.2 |
| 2 | **first choice: the same factory fits a stepped silicone rim** (such lids are shop goods for 11 to 12.5 in). Otherwise cast at home: mould segments printed, two-part food-contact silicone | UNCONFIRMED; test 1 |
| 3, 22 | cast at home, each in a printed mould, silicone 40 A (22 translucent; 3 may be the same) | JLC does not cast silicone. The gasket mould has three parts: top, bottom and a ring for the glass groove; the columns are formed by three pins. Even light through 22 is untried. The spring force of 3 depends on the silicone: weigh it in test 0 and change the column wall if needed |
| 9, 10, 14 to 19, 21 | bought | silicone tube 4 x 3 and 3 x 2 are stock sizes (UNCONFIRMED at one seller). Pack: a two-cell 7.4 V 1,000 mAh pack of 523450 cells is listed by a pack maker; layout, plug, current and smallest order UNCONFIRMED |
| 6, 8 | cut from bought cloth and filter | |

**Path to a moulded product** (corrected after the challenge: three of the four mouldings did not come out of the simple moulds the first issue claimed)
- **11 lower body:** straight pull. The vanes stand upright on it. The outer band of the grille is now 36 radial ribs that run up into the bellmouth, so no hidden space is left between grille and bellmouth. The three lug pockets and two tooth windows in the tube need pass-through shut-offs or small lifters (to be agreed with the moulder).
- **12 upper body:** two side slides. The head floor is open to the full dia 40 bore of the neck, so the core of the neck pulls out upward. The underside of the head has no pocket behind its edge. No vane on it.
- **4 cap:** PPSU with **three slides** for lugs, pips and teeth. Not a straight pull.
- **11 to 12:** the three hidden screws stay. A weld would save 3 screws and close the fan for good.
- **5 basket:** one deep draw in 0.4 steel, slots pierced, hook slots pierced with a hemmed edge, mesh spot-welded.
- **2, 3, 22:** silicone mouldings. **7 + 8 + 9:** one bought cartridge.
- **Tools:** 80,000 to 92,000 (est., +-30 %; the challenger's figure, accepted), not 72,000.

---

## 12. r4 against R5, and the r4 parts that are gone

| | r4 | R5 prototype | R5 product |
|---|---|---|---|
| Kinds of part | 73 | 23 | 20 |
| Pieces | 147 | 29 | 26 |
| Made to our drawing | 32 (7 machined in the lower lid, about 10 small machined or laser-cut, 13 prints, 2 boards) | 12 (6 nylon prints, 1 steel print, glass, rim, gasket, glow seal, board) | 12 |
| Fasteners | 59: 37 screws, 12 melted-in threads, 7 washers, 3 spring plungers | 9 screws | 9 screws |
| Parts that only serve or hide fasteners | 15 | 0 | 0 |
| Cut silicone, sponge and cloth pieces | 10 or more | 5 (mesh, pleats, pad, two seal tubes) | 0 to 1 |
| Circuit boards / parts on them | 2 / 180 | 1 / about 95 | 1 |
| Wires and cables put in by hand | 6-wire cable (re-pinned), 2 supply wires, link plug, wire link | 5 wire ends soldered, 1 plug | 1 or 2 plugs |
| Build steps | 84 | 19 (3 the evening before, 16 on the day) | about 13 |
| Overnight waits | 8 | 1 night, in which 4 things cure side by side (5 with a home-cast rim) | 0 |
| Jigs, templates, special spanners | 14 | 2 printed casting moulds (4 if rim and pleats are made at home) | 0 |
| Tools | soldering iron, hex keys, spanners, templates | two drivers, flat tool, scissors, soldering iron, one drill | |
| Height on a 10 / 11 / 12 / 12.5 in pan | 127.6 on all | 127.2 / 126.0 / 124.8 / 123.6 | same |
| Height, worst case | 132.98 | 132.0 | |
| Mass | 1,456 g | 1,310 g | 1,160 g |
| Finger height under the head / overhang | 9.8 / 4.8 | 11.2 all round, 16.2 at two sides / 25 | same |
| Battery pocket at Low / Medium / High, 25 C kitchen | 56 / 53 / 53 C | 56.2 / 53.6 / 53.5 C (est.) | same |
| Run time Low / Medium / High | 120 / 72 / 42 min | 134 / 85 / 40 min | |
| Prototype order (est.) | USD 2,500 to 4,900 | USD 720 to 2,290 | |
| The same with an own glass mould (est.) | 2,800 to 6,400 | 1,020 to 3,790 | |
| Product material at 1,000 (est.) | 42.3 (earlier product design) | | 38.8 to 40.3 |
| Factory price (est.) | 54.3 | | 49.0 to 50.8 |
| Tools, once (est.) | 99,800 | | 80,000 to 92,000 |

**Every r4 part and why it could go**

| r4 parts | Kinds | Gone because | Job now done by |
|---|---|---|---|
| Seat ring M-D02, top ring M-D05, 12 rim screws, seat gasket S2, edge tube S3 | 5 | the glass is no longer clamped between metal rings | rim 2 grips the glass edge (S1 pan silicone became the rim) |
| Hub M-H01 | 1 | merged | tube of lower body 11 |
| Clamp nut M-H02, lock screw, nozzle ring M-C02, 6 ring pads S4 | 4 | the cap is the nut; its own ribs set the nozzle; a click replaces the lock screw. The nut's thread travel (1.25) and the loose nozzle ring took up tolerances in r4: **that job is now done by the spring columns of gasket 3** | cap 4 (M-C01 became the cap), gasket 3 |
| Hub spring ring S7, nut gasket G2, centring band G6 | 3 | one moulded gasket covers both faces and the hole edge, centres the module on three fins and carries the spring columns | gasket 3 (G1 became it) |
| Basket cord S5 | 1 | the basket turns onto the cap | hook slots of 5, pips of 4, seal 9 |
| Mesh sleeve BP-28 as a sewn cone | 0 (kept as a kind) | a flat disc behind the slots does the same | mesh 6 |
| Cartridge top grid M-C11, lip G11, carbon honeycomb, 2 carbon cloths | 4 | carbon sits in the filter cloth; a soft tube on the cartridge replaces the cut lip | pack 8, seal 9 |
| Inlet guard M-F01, guard ring | 2 | printed as part of the body | grille of 11 |
| Pilot sleeve M-F02, 3 ball plungers, 3 plunger plugs | 3 | no twist-lock on the outside | lugs and teeth of 4 |
| 4 column sleeves, 4 column inserts, 4 screw caps (4 column screws become 3 hidden body screws) | 3 | nothing is bolted across the exhaust any more | 3 screws 17 in the bosses |
| 4 collar inserts, 8 collar screws with 4 washers, 4 floor spacers, 8 floor washers, head base M-G01 | 5 | drum top, neck and head floor are one body | upper body 12 (M-T01 became it) |
| Hub cup M-FW03, clamp ring M-FW05, 3 clamp screws | 3 | wheel screwed straight onto the motor bell | wheel 13. Lost with them: the machined bore and the aluminium heat path (see section 13) |
| Hat M-T02, thermal pad, 6 fan-board screws and washers, 4 neck pads | 4 | no second board to hold and cool | - |
| Fan board M-E02, 6-wire cable, 2 supply wires, link plug | 4 | two cells in series: no step-up converter, so driver and control fit on one board | board 20 (the wire link in the old thermostat socket became heat bead 21) |
| Spreader plate, head silicone ring | 2 | the neck is slim and half the heat is made | pad 19 (the sponge disc became it) |
| 4 post inserts, 4 tray screws | 2 | board lies on a ledge under the cap | 22, 23 |
| 3 windows M-G08, button M-G03 | 2 | one soft part is light, button and seal | glow seal 22 (the light tray became it) |
| Latch bolt M-G09 | 1 | cap hooks in | top cap 23 |
| USB cover M-G07 | 1 | sealed socket in the shade of the lit edge | - |
| Motor leads and pack wires (listed as kinds in r4) | 2 | they come with the motor and the pack and go straight to the board | - |
| 14 jigs, templates and spanners; tape, foil, 12 paper squares, three sealants, paste, grease, threadlocker | - | almost every one existed because a part was cut, glued or tightened by hand | two casting moulds and one sealant remain |

Count: these rows remove 52 kinds. 21 kinds of r4 live on as R5 parts 1 to 8 and 11 to 23 (some much changed). 2 kinds are new: seals 9 and 10. 73 - 52 + 2 = 23.

---

## 13. Mass, cost, and what it gives up

**Mass (calc, g):** glass 543, rim 206, gasket 10, cap 53, basket 223 (printed; 74 drawn), mesh 24, cartridge with seal 52, seal 10 1, lower body 46, upper body 41, wheel 9, motor 16, pack 40, board 18, glow seal 9, top cap 9, screws, pad and bead 5. **Prototype about 1,310, product about 1,160** (r4 1,456).

**Prototype order (est., USD; two of each print and board, two motors, three filters, one basket)**

| Item | Low | High |
|---|---|---|
| Glass dome, 1 to 3 samples | 60 | 750 |
| Rim: fitted by the factory, or cast at home | 60 | 300 |
| Gasket: printed mould and silicone | 10 | 30 |
| Six nylon prints, two of each | 110 | 240 |
| Glow seal: mould and silicone | 15 | 50 |
| Steel basket | 60 | 200 |
| Board, two assembled | 170 | 260 |
| Motors, two | 22 | 44 |
| Packs, two | 40 | 70 |
| Filter cloth, mesh, pad | 40 | 90 |
| Seal tubes, screws, beads, wire, sealant | 30 | 60 |
| Shipping | 100 | 200 |
| **Total** | **717** | **2,294** |
| Without the glass | 657 | 1,544 |
| r4, same basis | 2,500 | 4,900 |
| **If the glass factory needs its own mould** (300 to 1,500, est.; r4 would need the same) | **1,017** | **3,794** |
| r4 with the same mould | 2,800 | 6,400 |
| The four tests of section 14, on top | about 355 | |

No machined part is left; r4's seven machined lower-lid parts alone were USD 945 to 2,100.

**Product, material per lid at 1,000 (est., USD, +-15 %)**

| Group | Earlier product design | R5 | Why |
|---|---|---|---|
| Glass | 3.35 | 3.35 | same |
| Rim | 3.64 | 3.90 | more silicone, no steel band |
| Hub, nut, gaskets | 2.26 | 0.30 | one moulded gasket with columns |
| Cap | - | 1.60 | new; PPSU |
| Basket and mesh | 4.73 | 4.00 | flat mesh disc, one draw |
| Filter cartridge | 3.06 | 2.50 to 4.00 | our own research R12 gives this range for a pleated cartridge with a soft lip at 1,000; the first issue's 2.10 was too low |
| Drum and guard / two bodies | 2.68 | 2.60 | |
| Fan | 4.50 | 4.20 | no cup |
| Head shell, light | 1.76 | 1.05 | top cap and seal |
| Electronics, wiring | 9.01 | 7.25 | one board, no step-up, no cable; fuse and 18 more resistors added |
| Battery | 3.92 | 4.30 | ready two-cell pack |
| Seals, screws, pad, bead | - | 0.65 | |
| Packaging | 3.40 | 3.10 | |
| **Material** | **42.31** | **38.8 to 40.3** | **-5 to -8 %** |
| **Factory price** (labour 3.00 down to 2.00) | 54.31 | 49.0 to 50.8 | -7 to -10 % |
| **Tools, once** | 99,800 | 80,000 to 92,000 (+-30 %) | -8 to -20 %. Hub and nut, band, guard, second-shot seals, honeycomb die and head family fall away; the cap needs three slides and the upper body two |

r4 itself was never costed as a product. The making judge's yardstick gave 35 to 39 for all five concepts, so no concept reaches the "30 %" some of them claimed.

**Plainly: the money is saved in the prototype order (less than half), in the build (19 steps against 84, no machined part) and in the tools (one tenth to one fifth). The parts of each sold lid cost only 5 to 8 % less.**

**Given up against r4**
- Taking the fan unit off from above in one twist. Now basket and filter first.
- A lock with no play at all. The module stands on three soft columns: pressed on the head, it gives up to about 1 against the glass.
- A fresh-air gap of exactly 5.0: it now follows the glass and print tolerances (+-0.6 likely). The 2.0 nozzle does not.
- A threaded nut that takes any glass from 2.8 to 4.2. R5 takes 2.8 to 3.4; a 4.0 glass needs two changed prints.
- Filter cloth area with the carbon cloth (390 against 881 cm2) and some carbon (12 g against 15 to 25 g). Life per cartridge may be shorter. r4's pleats still fit.
- A filter that stays in the lid when the basket comes off: it now comes down in the basket.
- The filter-missing switch.
- Two flame barriers: one mesh layer is left.
- One seat height for all pans: the dome sits 1.2 to 3.6 lower on larger pans, which leaves 24.9 of food room on a 12.5 in pan instead of 30; the deeper fat dish takes 1.5 on every pan.
- A metal cap and a metal top: the printed cap is washed by hand and is not for unattended cooking tests.
- The machined wheel bore and the aluminium round the motor: the wheel must be balanced by hand, and the hub runs warmer.
- A build without soldering was claimed in the first issue; five joints are needed (r4 needed an iron too).
- A head of dia 68 to 90 that small hands span easily: the head is dia 94.
- The two finished r4 board layouts and the extra sensors, radio use and logging of the prototype boards.
- About 30 % spare fan voltage: at High the fan slows a little as the pack empties (the motor needs 5.1 to 6.8 V at High; the pack gives 6.0 to 8.4 V).

**Not taken now, worth a later step:** sinking the drum by about 5 (to about 122 on a 10 in pan; the exhaust would then be 13 above the air-in gap) and a lower dome (up to 20 lower). Both need new airflow runs, and the low dome needs its heat problem solved first.

---

## 14. What is unproven, and the four tests

| Unproven | Why it matters |
|---|---|
| **One-piece silicone rim on this glass.** No factory has been asked. Pan rim sizes are assumed; 12 in and 12.5 in pans are only 6.35 apart on the radius, which leaves 1.1 of play for each | It is the pan seal, the visible edge and safety point 5. A step that lands on a pan rim lifts one side by up to 1.2, and r4's wash failed with a 0.75 gap all round |
| **Battery temperature in the head.** Hand model, 25 C kitchen; about 4.5 K under the stop at Medium; reaches the stop in a 30 C kitchen | at 58 C the fan stops while cooking |
| **The glass joint:** spring force of three home-cast columns (silicone stiffness est. +-25 %); nozzle set by 12 printed ribs on a cap that bows 0.3 to 0.8 | too weak: the ribs leave the glass and the nozzle opens; a wrong nozzle fogs the glass |
| **The lock check:** ledge against post, ears, uneven lugs. Calculated only | safety point 3 rests on it |
| **Soft tube seals:** force from a ring formula (est.); a butt joint in each | a leak at seal 9 lets fume pass the filter |
| Exact R5 slot in the airflow tool; outside air with the new neck; larger pans sitting lower | expected to pass (est.) |
| Motor and wheel hub temperature without the aluminium; balance of a printed wheel | hub at 83 to 103 C (est.); shaking in the handle |
| Carbon cloth: pressure from a maker's sheet; a written "no glass fibre"; who pleats dia 134 x 9.7; charged cloth fades with oil | first build uses r4's pleats |
| Ready-made flat two-cell pack with 2 A and a middle tap | fallback: two Jauch cells and High limited to 0.95 A |
| Bead response (3 s assumed); real pan fire; hair-dryer temperature | trip times are calculated |
| Even light through silicone with 36 LEDs and a wider gap at the USB socket; button force | look and feel |
| 36 vanes next to an 11-blade wheel | may whistle; listen to the first print |
| Motor screw circle (dia 12 or dia 17); USB socket shell size | measure before printing part 12 |
| Stock of charger, driver, sunk USB socket, washer-head screws, silicone tube | cannot be ordered otherwise |
| Mould cost of cap and upper body | 80,000 to 92,000 is an estimate without a moulder's word |
| Founder's yes to one temperature bead | safety point 1 |

**Test 0: joint, lock and seals, before anything else is printed (the challenger's proposal).** Print the tube end of part 11 with its bosses (a ring 30 high), the cap 4, the filter frame 7, a nylon ring in place of the basket wall with its three hook slots, and the gasket mould; cast one gasket; buy the two silicone tubes. Any 3 mm sheet with a dia 92 hole stands in for the glass. Measure and try: (a) force to lift the sheet off the ribs with a kitchen scale; (b) cap in at any other angle: must not go; (c) cap not turned home, filter pushed with 50 N: must stay about 4 proud; (d) lock home, filter in, twist the cap with 5 N m: must hold; (e) filter out, open by the ears; 200 times; (f) force to turn the basket ring home; smoke or a strip of paper round both seals; (g) hang 20 kg on the cap for a minute. **Pass:** (a) 13 to 34 N; (b) to (e) as said; (f) under 40 N of push and 1.0 N m; (g) nothing cracks. Cost: about USD 45 to 80 (est.).

**Test 1: the rim, on four real pans (10, 11, 12, 12.5 in).** First send one written question to three lid factories: this glass, with a stepped silicone rim fitted, a few pieces. In parallel **measure the four pan rims with a ruler and correct the seat radii**; then cast one rim in a home-printed mould and fit it to any dia 281 lid or disc. Then: smoke under the lid, fan at Low (a small USB fan is enough), lid centred and pushed 5 off centre; slide force with a greasy rim, by a kitchen scale pushed sideways **at the height of the rim**; the same push at the height of the head; 1 h at 180 C in the oven. **Pass:** no smoke leaves at the rim when centred; the lid cannot be pushed more than 3 off centre without lifting; at rim height over 15 N; at head height the lid tips at 12 N or more and does not slide before; no change after the oven. Cost: under USD 100.

**Test 2: heat in the head, and the fire stop.** Print parts 11, 12 (both floors) and 23. Put in a dummy pack with a temperature probe, the pad, and a dummy board with resistors making 0.35, 0.55 and 1.15 W. Run 90 min each over a hot pan with any fan blowing 3, 4 and 6 L/s through the unit; write down the kitchen temperature. With the real motor: a probe on the wheel hub, once with a filter taped half shut. **Pass, corrected to a 25 C kitchen:** pocket **53 C or less at Medium** and 55 C or less at High; hub 95 C or less. Low: note after how many minutes 55 C is reached. Note what the board's own sensor shows against the probe. Then, with the real board in test mode: hair dryer into the exhaust. **Pass:** fan off within 10 s, fast blink, stays off until cool and pressed. Cost: about USD 150.

**Test 3: the clamp and the nozzle on the real glass.** Parts 4, 11 and 3 on the real dome. Check the ribs and the slot as in build step 11. Leave it clamped 24 h at 85 C in the oven and check again, with the scale. Hang 4.6 kg on the rim for a minute; twist the head against the rim with 5 N m (5 kg on a 100 mm lever). Then a smoke test of the glass wash. **Pass:** at least 9 of 12 ribs touch before and after; slot 1.8 to 2.3; spring force still 13 N or more; no slip of the lock; glass clear. Cost: two prints, about USD 60.

Order of work after that: confirming airflow run of the R5 shape, CAD, board layout, firmware.

---

## 15. Sources

- This folder: `R5_audit.md`; `concept_A.md` to `concept_E.md`; `judge_making.md`, `judge_air,.md`, `judge_the.md`; `judge_air_flow_results.json` (slot runs); `R5_challenge.md`, `R5_challenge_checks.py`.
- Project: `proto/docs/P1_architecture_r2.md`, `P1_r2_lid_group.md`, `P1_glass_dome_request.txt`; `analysis/cfd/fix/fix_final.md`; `proto/research/R1`, `R6`, `R7`, `R8`, `R10`, `R12`; `research/K14_industrial_design.md`; `proto/cad/p1/params.py` (wheel, bellmouth, guard); `docs/BOM_and_cost.md`; `proto/PROTO_BRIEF.md` 10.12, 10.14, 10.19, 10.24, 10.56.
- Web (search-result text only, 31 December 2026): two-cell 7.4 V 1,000 mAh pack of 523450 cells, [pack maker's page](https://www.ufinebattery.com/products/7-4-v-1000mah-lithium-ion-battery-pack-523450-2s/); cell [Jauch LP523450JU](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5702/LP523450JU%20251555.pdf); charger [TI BQ25887](https://www.ti.com/lit/ds/symlink/bq25887.pdf); driver [TI MCF8316A](https://www.ti.com/product/MCF8316A); carbon cloth [Ahlstrom sheet](https://www.ahlstrom.com/globalassets/products/filter-media/ahlstrom-molecular-cabin-air-sell-sheet-a4_n.pdf); stepped-rim shop lid [example](https://www.homedepot.com/p/Numhew-12-5-in-Universal-Tempered-Glass-Pot-Lid-with-Heat-Resistant-Silicone-Rim-for-11-in-12-in-12-5-in-Dia-Pots-and-Pans-X3L4T8O4/334726561). The last four links were taken from the concepts and not opened again. No new web search was made for revision B.

**Not checked:** no quote, no CAD model, no print, no measurement. The airflow runs quoted are the air judge's runs of concept D's slot, not of the exact R5 shape. All loads, temperatures, masses and costs of R5 are calculations or estimates. The stiffness of silicone (1.5 MPa at 40 A, 3.6 MPa at 60 A) and of warm nylon (700 MPa at 75 C) are estimates; the spring and seal forces follow from them. The USB shell size, the flame gap and the hair-dryer temperature are recalled values, UNCONFIRMED.

---

## 16. Revision record

**Revision B, 31 December 2026.** Closes `R5_challenge.md`. I re-ran every calculation of the challenge (`python3 R5_challenge_checks.py`) and checked its sources (R1 for the print tolerance, R6 for the motor leads, R8 for the terminals, R12 for the cartridge price, the glass quote request for the thickness). All 4 blockers and all 11 majors were right in their finding. In 6 places I did not take the proposed fix as written, because it would not have worked or because a simpler shape does the job; the number is given each time. No part was added: 23 kinds, 29 pieces, 9 screws, as before. One more part is now made to our drawing (the gasket: 12 instead of 11). Height unchanged at 127.2; worst case 132.0.

| Finding | Verdict | What changed | Where |
|---|---|---|---|
| **B1** glass joint has 0.3 of give against +-0.62 likely | **Right.** Re-ran: strip 803 N/mm against cap 114 N/mm; +-0.62 / +-1.58; R1 says +-0.3 | Three hollow silicone columns on the gasket are the spring: 13.0 N/mm, 23 N nominal, 13 to 34 N over +-0.8. Ribs stay hard on the glass. Gasket cast as a closed ring (no 17 % stretch). Glass accepted 2.8 to 3.4 only. Rib rule: 9 of 12, gap 1.8 to 2.3. **Not taken: a continuous hollow bulb under six feet.** It would stand 5.4 high across the fresh-air path under the deck and leave 12.3 cm2 where 17.7 is to be kept (calc). Coned feet are no longer needed: nothing hard stands on the gasket leg | 3, 4.2, 4.3, 7 |
| **B2** lock cannot be opened; self-check fails with 0.3 N | **Right.** Re-ran: post 0.97 N/mm on a 6 degree slope; 1 of 3 ways in | Ear 3.0 inward on each tab; ledge 1.0 with a square underside, 1.4 over the post when the tab leans; tooth travel 2.0 (was 1.2); T-shaped post on a cross beam, 22 times stiffer; lugs at 0, 110, 235 degrees; marks; build step 15 and test 0. **Not taken: unequal post widths.** With two equal posts and two equal tabs both ways in are right; the angle is set by the beam between two pairs of ribs | 4.2, 6, 9, 10 |
| **B3** no wire path; wrong terminals; swelling room used | **Right** on all three. **The proposed terminal fix does not fit either:** a 2060 block is 13.1 long (R8); behind the pack there is 10.25, with the USB notch in the middle (calc) | Trench 10 x 1.6 in the head floor with a swell under the head at the back; five wires soldered to pads; board notch; pad sticky on both faces holds the pack (instead of two more foam pieces). Swelling room 1.4 kept | 4.2, 8, 10 |
| **B4** pips, flange, keys and ring seal clash; 118 to 194 N | **Right.** Re-ran the clash sizes and the force | Pips on the cap, hook slots in the basket wall; no keys; skirt end unbroken; seal 9 is a hollow tube 4 x 3 on the cartridge, 21 N (9 to 34); seal 10 is a hollow tube 3 x 2 with 0.6 of squeeze under a new flange at the tube end (a solid 2.0 cord would need 134 N at 15 %, calc; and the old place was cut by the three lug entries) | 3, 4.2, 5, 7 |
| **M1** bead wires cross the wheel; dryer test proves nothing | **Right** | Wires in a sealed groove under a 2.4 roof. Test mode: software rule off, trip lowered to 70 C by one switched resistor that fails to the safe side, blink code per path | 8, 10 |
| **M2** wall under the lug 0.2 to 0.8 | **Right** (22 MPa at 3 times the weight) | Lug 2.2 high, wall 2.0 at home and 1.4 at the start: 1.9 MPa, 10 MPa at 200 N | 4.2, 7 |
| **M3** roof sags toward the wheel | **Right** (0.70 to 1.72 in a jerk against a 1.0 gap) | Roof 2.4: 0.21 to 0.51. Costs 1.0 of finger height all round | 4.2, 7 |
| **M4** three mouldings not mouldable as claimed | **Right** | Head floor open to dia 40 (battery +0.5 to +1.6 K, calc); no hidden scoops, the underside of the head rises 5.0 instead (16.2 for the fingers, was 19.2); outer grille band made of 36 ribs joined to the bellmouth (no extra part); cap with three slides; tools 80,000 to 92,000 | 2, 4.2, 8, 11, 13 |
| **M5** wire slot never sealed | **Right** | Build step C with sealant, in the one night of curing. The plug (one more part, USD 0.05) is described and not taken | 3, 8, 10 |
| **M6** battery margin smaller than stated | **Right** | "25 C kitchen" on every table; 30 and 35 C rows; Low called a short-cook setting; sensor corrected by 2 K in software; pass mark 53 C at Medium; reserve measures listed. Founder's page item 6 | 0, 8, 14 |
| **M7** motor heat path and wheel balance lost | **Right** | Motor loss in the heat table; hub temperature in the hot-parts table and in test 2; bore drilled; washer-head screws (no extra piece); three hub holes; balancing in build step 6; listed under "given up" | 4.2, 7, 8, 10, 13 |
| **M8** head cannot be opened through the USB window | **Right** | USB opening is an open notch closed by the glow seal; own tool slot 3.2 x 1.2 under the head; one hook and three snaps | 2, 4.2, 7 |
| **M9** true 10 in pan has no play; lid tips before 24 N | **Right** | Inner lip moved to r 119.0 to 120.5; seats retuned to true inch and cm sizes (table in section 9); tip forces stated; push test at rim height and at head height. **New, found while retuning:** 12 in and 12.5 in pans get only 1.1 of play each | 4.2, 9, 14 |
| **M10** filter change does not work as written; dish holds 3 ml | **Right** | Steps rewritten: wait 10 min, filter comes down in the basket; dish 1.5 deeper, 10 ml; "never turn the lid over with the basket on"; finger bars dropped, the beam is the handle | 4.1, 4.2, 6 |
| **M11** cost claims | **Right** | Glass mould shown as its own line for r4 and R5; cartridge at R12's 2.50 to 4.00; material 38.8 to 40.3 (-5 to -8 %); tools as M4; tests listed; plain sentence for the founder | 0, 13 |
| m1 two flame barriers | Right | Stated as one | 9, 13 |
| m2, m3 mesh area, printed slots | Right | 28.9 cm2 with wire 0.25; slots drawn 3.6 for the print | 5 |
| m4, m5 lights | Right | Wider gap at the USB socket, placed at the joint of the ring; one resistor for each LED; software levelling | 2, 8 |
| m6 lock windows leak 0.10 L/s | Right; accepted as it is (2.5 %) | Stated | 5 |
| m7 thin walls | Right | Spokes replaced by the beam; hooks and snaps 1.2; pockets 0.8 deep | 4.2 |
| m8 three rigid hooks | Right | One hook, three snaps | 4.2, 7 |
| m9 weld ends access to the wheel | Right | The three hidden screws stay in the product: 9 fasteners, 26 pieces | 3, 11, 12 |
| m10 no fuse | Right | 3 A chip fuse on the board | 8 |
| m11 head dia 94 | Right; kept | Listed under "given up" and in safety point 2 | 9, 13 |
| Counts of jigs, waits, steps, product drawings | Right | 2 casting moulds; one night with 4 cures; 19 steps; 12 parts to our drawing | 0, 3, 10, 12 |

**Figures that changed between the first issue and revision B**

| | First issue | Revision B |
|---|---|---|
| Made to our drawing | 11 | 12 |
| Pieces as a product / fasteners as a product | 24 / 6 | 26 / 9 |
| Cut by hand | 4 | 5 |
| Build steps / waits / jigs | 16 / 1 / 0 | 19 / 1 night with 4 cures / 2 moulds |
| Height, worst case | 132.4 | 132.0 |
| Finger height all round / at the sides | 12.2 / 19.2 | 11.2 / 16.2 |
| Battery pocket, Low / Medium / High | 55.7 / 53.2 / 53.2 | 56.2 / 53.6 / 53.5 (est.) |
| Food room under the basket, 10 in pan | 30.0 | 28.5 |
| Prototype order | 710 to 2,280 | 720 to 2,290 |
| Product material | about 38 (-10 %) | 38.8 to 40.3 (-5 to -8 %) |
| Tools | about 72,000 | 80,000 to 92,000 |
| Soldering | none | five joints |

Both drawings were redrawn from the corrected sizes and looked at. The first issue's files were not kept in this folder; nothing in r4 was changed.
