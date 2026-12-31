# Concept C: keep the proven air path, change the rest

STATUS: complete as a concept. Nothing in r4 was changed. Nothing here has been built or measured.
How to read the marks: **[calc]** worked out in `concept_C_checks.py`; **[r4]** taken from the project's own files; **[est.]** estimate; **UNCONFIRMED** nobody has checked it. All money is an estimate in USD; no supplier has quoted.
Drawing: `concept_C_section.svg` (half section, to scale). It is drawn from the same geometry file as the numbers (`concept_C_geom.py`), so the two cannot disagree.

| | r4 | Concept C | Target in the audit |
|---|---|---|---|
| Kinds of part | 73 | **24** | 20 to 25 |
| Pieces | 147 | **30** | 25 to 35 |
| Fasteners | 59 | **9** (none can be seen) | 8 or fewer: one over |
| Circuit boards | 2 | **1** | 1 |
| Assembly steps | 84 | **18** | 20 or fewer |
| Tools made for the build | 14 | **1** (the pleating press r4 already has) | 0: missed, see section 7 |
| Height over the pan rim | 127.6 mm | **128.0 mm** | under 133 |
| Mass, prototype | 1,456 g | **about 1,310 g** [calc, est.] | lower |
| Prototype order | 2,500 to 4,900 | **about 890 to 2,450** [est.] | - |

## 1. The idea

1. **One screw joint holds the whole lid together.** The fan unit stands on the glass. The filter cap comes up from below through the glass hole and screws into it, like the lid of a jam jar. The glass is clamped between them.
2. **That one joint replaces the hub, the clamp nut, the nozzle ring, the twist-lock, the pilot sleeve, the plungers and all their screws.**
3. **The air path stays as the flow study proved it.** Twelve small ribs on the cap touch the glass and set the 2.0 mm nozzle; the low basket inlet and the 30 degree exhaust keep their place and size.
4. **Drum top, neck and head are one printed body,** with one circuit board under a metal top disc that is also its cooler.
5. **It can only be opened from inside, with the filter out.** Twisting the lid on a pan can never free the fan unit.

**What it looks like.** A satin black drum floats 5 mm above the clear glass. Round the drum runs one dark slot, 4.9 mm high, with 24 thin fins set 2.5 mm back in its shade: the exhaust, and the one thing that decorates the lid. Above it a slim neck and a wide flat head, 82 mm across, with a dark anodised metal top.

- **Grip:** you take the head from the side with your fingers under its edge: 12 mm of finger height and 14 mm of overhang (r4: 9.8 and 4.8).
- **Light and button:** a thin lit line runs round the edge of the metal top and shows the speed; the button is the small light disc in the centre.
- **Split lines:** two. One is hidden inside the exhaust slot, the other is the lit line.
- **Charging:** a black sealed USB-C socket in the back of the head, in the shade of its edge. No rubber cover.
- **Rim:** one matt silicone ring on the glass. No metal rings.
- **Screws:** none visible. The three that join the drum face down and are covered by the glass. Three 1.6 mm holes under the head, in the finger gap, let a pin open the head for a battery change.

## 2. Parts

"JLC" is the prototype maker. Class: M = made for this lid, C = cut by hand from stock, B = bought, F = fastener.

| No. | Part | Pcs | Class | Prototype | Product | What it does | How it is held |
|---|---|---|---|---|---|---|---|
| 1 | Glass dome, dia 281, hole 92 | 1 | M | tempered glass, 3.0 mm, glass factory; **same drawing as r4** | same | window; carries the lid | clamped between 4 and 5 |
| 2 | Silicone rim with four ridges | 1 | M | fitted by the glass factory (UNCONFIRMED); else cast on the glass from food-grade platinum silicone, 60 A, in a printed mould | moulded silicone, cored, about 120 g | pan seal, edge guard, finds the pan | grips the glass edge, bead of silicone sealant |
| 3 | Hole gasket, 289 mm of U strip | 1 | C | stock silicone channel for 3 mm (exact size UNCONFIRMED) | moulded ring | seals, cushions, centres; is the clamp's spring | pushed on the hole edge |
| 4 | Base | 1 | M | JLC nylon print (MJF PA12), black | two mouldings welded, PBT | drum side, fan inlet with finger grille, foot on the glass, threaded ring, lower lip of the exhaust | three screws 17 |
| 5 | Cap | 1 | M | JLC nylon print (MJF PA12) | moulded PBT or PPS | chimney, floor of the air slot, nozzle lip, 12 ribs, and the nut that clamps the glass | its own thread; a spring finger locks it |
| 6 | Ring seal, cord about 5 mm | 1 | C | silicone sponge cord | moulded ring | seals cartridge and basket to the cap, both at once | in a corner under the cap |
| 7 | Basket, 49 slots 3.0 x 9.4 | 1 | M | JLC steel print (SLM 316L), 1.2 to 1.5 mm wall; fallback machined aluminium | pressed 304 sheet, 0.35 mm | first grease catcher, drip dish, low inlet | 20 degree twist on the cap |
| 8 | Mesh disc, dia 146, flat | 1 | C | stainless wire cloth, cut with scissors | punched | flame trap, fine grease | lies between basket and cartridge |
| 9 | Cartridge frame with top grid | 1 | M | JLC nylon print (MJF PA12) | moulded | holds 10 and 11 as one change part | lies in the basket |
| 10 | Pleated filter, 878 cm2 | 1 | C | MERV 13 furnace filter, as r4 | polyester, factory pleated | takes out the smoke | bead of sealant in 9 |
| 11 | Carbon honeycomb, dia 64 | 1 | B | cut to order, as r4 | same or pad | smell | in the cup of 9, above the pleats, so crumbs cannot fall on food |
| 12 | Body: drum top, 24 fins, neck, head | 1 | M | JLC nylon print (MJF PA12), black | one moulding with side slides, PBT | roof of the fan, holds the motor, is the handle | - |
| 13 | Fan wheel, dia 80, with its cup | 1 | M | JLC nylon print (MJF PA12) | part of the bought fan | makes the suction | two screws 16 on the motor bell |
| 14 | Motor, 26 x 16.5, 1800 KV | 1 | B | as r4 | custom fan | turns the wheel | four screws 15 |
| 15 | Motor screws M2 | 4 | F | stainless | - | hold the motor | from above, through the neck |
| 16 | Wheel screws M2 | 2 | F | stainless | - | hold the wheel | from below |
| 17 | Drum screws, 3 mm, thread-forming | 3 | F | stainless, straight into nylon posts (pull-out UNCONFIRMED) | snap hooks | join base and body | from below through three holes in the foot, which the gasket closes |
| 18 | Temperature bead (glass, rated 300 C) | 1 | B | thermistor on two wires | same | stops the fan in a pan fire | in a groove under the drum top, dab of sealant |
| 19 | Battery pack 803860, 2,000 mAh | 1 | B | with protection board and plug, at most 8.5 x 38.5 x 62 | same | energy | between 20 and 21 |
| 20 | Foam, silicone, 1.5 | 1 | C | cut from sheet | die-cut | keeps the neck's heat off the battery; room to swell | loose |
| 21 | Circuit board, dia 75 | 1 | M | JLC, 4 layers, assembled; low chips on top, tall parts underneath beside the battery | same | charging, control, motor drive, light, button | on a ledge, held down by 22 |
| 22 | Light ring with button | 1 | M | JLC white nylon (SLS) | moulded, clear or white | lit line; button on one springy arm; holds 21 and 24 | three snap hooks |
| 23 | Gap pad, C-shaped, 25 cm2 | 1 | C | soft heat pad | die-cut | brings the board's heat to 24 | pressed |
| 24 | Top disc, dia 77 x 1.5 | 1 | M | JLC machined aluminium, anodised | punched | cooler and finish | snapped into 22 |

**Totals:** 24 kinds, 30 pieces: 11 made parts (one of them the board), 6 cut by hand, 4 bought, 9 fasteners of 3 kinds. Not counted, as in r4: sealant, one strip of thin soft tape on the battery, wire. If the glass factory cannot fit the rim, a casting mould is made once and used once.

### Where r4's 73 kinds went

| r4 parts (number of kinds, pieces) | In concept C |
|---|---|
| **Glass and rim (7, 18)** | **2 kinds, 2 pieces** |
| M-D01 glass | stays, same drawing |
| M-D02 seat ring, M-D05 top ring, S1 pan silicone, S2 seat gasket, S3 edge tube | merged into the rim (2) |
| BP-17 rim screws x12 | gone: nothing to screw |
| **Hub (7, 7)** | **1 kind, 1 piece** |
| M-H01 hub | merged into the base (4) as its threaded ring |
| M-H02 clamp nut | merged into the cap (5) |
| G1, G2, G6 gaskets, S7 spring ring | merged into the U strip (3) |
| BP-50 lock screw | gone: spring finger on the cap |
| **Slot, cap, basket (6, 11)** | **4 kinds, 4 pieces** |
| M-C01 cap | stays (5), printed instead of machined |
| M-C02 nozzle ring | merged into the cap: 12 ribs touch the glass |
| S4 ring pads x6 | gone: the hole gasket is the spring |
| M-K01 basket | stays (7), printed steel instead of machined |
| BP-28 mesh sleeve | becomes a flat disc (8): no cone, no sewing, no glue |
| S5 basket cord | becomes the ring seal (6), which now also does G11's job |
| **Cartridge (6, 7)** | **3 kinds, 3 pieces** |
| M-C10 frame, BP-05 pleats, BP-06 honeycomb | stay (9, 10, 11) |
| M-C11 top grid | merged into the frame |
| G11 cartridge lip | merged into the ring seal (6) |
| BP-06 cloth discs x2 | gone: grid above, pleats below hold the crumbs |
| **Drum and twist-lock (12, 31)** | **3 kinds, 5 pieces** |
| M-FW01 lower drum | is the base (4) |
| M-F01 inlet guard, BP-57 guard ring | merged into the base as a printed grille |
| M-T01 drum top with neck | is the body (12) |
| M-F02 pilot sleeve, BP-72 plungers x3, M-F04 plugs x3 | gone: no twist-lock |
| M-S01 sleeves x4, BP-16 screws x4, BP-70 inserts x4, M-F05 caps x4 | replaced by three hidden screws (17) |
| BP-70 collar inserts x4 | gone: neck and head are one part |
| **Fan and its electronics (17, 31)** | **5 kinds, 9 pieces** (one is the new bead; the board counts under Head) |
| BP-50 motor, BP-59 motor screws x4, M-FW02 wheel, BP-59 cup screws x2 | stay (14, 15, 13, 16) |
| M-FW03 cup, M-FW05 clamp ring, BP-59 clamp screws x3 | merged into the wheel, or gone |
| M-T02 hat, BP-30 pad, BP-16 board screws x3, washers x3, BP-42 neck pads x4 | gone with the second board |
| M-E02 fan board | merged into the one board (21) |
| BP-54 cable, BP-55 supply wires x2, BP-54 link plug | gone with the second board |
| BP-55 wire link in the thermostat's socket | replaced by a real fire stop: the bead (18) |
| **Head (18, 42)** | **6 kinds, 6 pieces** |
| BP-52 battery, M-E01 head board | stay (19, 21) |
| M-G01 head base | merged into the body (12) |
| M-G02 cap, M-G03 button, M-G06 light tray, M-G08 windows x3 | become the light ring with button (22) and the top disc (24) |
| BP-56 sponge, BP-57 head ring, M-G05 spreader plate | become one foam (20) under the battery and one heat pad (23) above the board |
| BP-16 collar screws x4 and washers x4, M-S02 spacers x4, BP-57 floor washers x8, BP-71 inserts x4, BP-59 tray screws x4 | gone: one body, snap ring |
| M-G09 latch, M-G07 USB cover | gone: snap hooks; sealed socket |
| **Sum: 73 kinds, 147 pieces** | **24 kinds, 30 pieces** |

## 3. The stack and the numbers

### Height

| From the pan rim up | mm | Sum |
|---|---|---|
| Pan rim to glass top at the hole | 73.0 | 73.0 |
| Drum | 27.0 | 100.0 |
| Finger gap | 12.0 | 112.0 |
| Head floor 1.5, foam 1.5, battery 8.5, tape 0.3, board 1.0, gap for chips and pad 1.7, metal top 1.5 | 16.0 | **128.0** |

- **Worst case 132.35 mm** with the glass as drawn (3.0 to 3.2 thick), so inside the 133 limit. With the thickest glass the drawing would accept (4.2) it is **133.08, or 0.08 over** [calc on r4 tolerances].
- That last case needs a decision: refuse glass over 4.0 mm, or accept it.
- Diameters: head 82, drum 123, cap 152, rim 329.

### Air path

The order is the same as in r4. Fresh air enters under the drum, goes down through the ring between base and cap, out over the cap and through the nozzle along the glass. Fume goes up through the basket cone, mesh, pleats and carbon to the fan, and out of the slot.

| Opening | To keep (cm2) | Concept C (cm2) [calc] | |
|---|---|---|---|
| Gap under the drum | 19.5 | 19.5 | same |
| Way in under the drum | 17.7 or more | 17.7 at the tightest place | same, no reserve |
| Ring down through the hole | 12.4 or more (r4 13.0, flow study 13.56) | 13.1, six ribs taken off | same |
| Slot over the cap | 16.8 in, 18.5 out | 26 in, 29 out | **wider: r4's nut was in this space** |
| **Nozzle, 2.0 mm at r 75.5** | 9.2 | 9.1 | same (-1 %) |
| **Basket inlet, cone r 41 to 50** | 12.9 | 12.9 | same place, same size |
| Mesh | 26 | 149 | bigger, less resistance |
| Pleats | 881 | 878 | same |
| Carbon | 32 to 33 | 32.1 | same |
| Way into the chimney | 13.5 in the flow study | 13.2 | -2 % |
| Grille at the fan | 23.1 | 25.4 | bigger; widest opening 5.4 mm |
| **Exhaust slot, 30 degrees up** | 13.8 | 13.8, 24 fins taken off | same angle and place; 4.2 mm wide instead of 3.9 to make up for the fins |

**One real change to the proven path: the nut is gone, so the slot before the nozzle is about 1.5 times wider.** The flow study had the nut in it. Slower air ahead of the same nozzle should do no harm [est.], but this is not proven: the flow model must be run once more before parts are ordered.

**The leak to watch** is fresh air slipping past the chimney thread straight to the fan. An open 0.3 mm gap would waste 0.46 L/s, over a tenth of the flow. The clamp presses the thread's faces together all the way round, which leaves about 0.04 L/s [calc, est.]. The thread must therefore be continuous, with the lock finger above it.

### Filter change and washing

Always turn the lid upside down on its flat metal top first, and steady it with one hand: it stands on a 77 mm disc. Then nothing can fall.

1. **Change the filter (one twist):** turn the basket 20 degrees and lift it off. Mesh and cartridge lie in it. Swap the cartridge, twist the basket back.
2. **Everyday wash:** basket and mesh go in the dishwasher (product: 304 steel).
3. **Full wash:** with the cartridge out, press the spring finger inside the chimney and unscrew the cap. Glass and rim lift off as one clean part for the dishwasher. The cap is washed by hand.
4. **The fan unit never gets wet:** wipe it.

## 4. How it goes together: 18 steps

Tools: one small screwdriver set (M2 and 3 mm), scissors, a knife, the pleating press, two 2.0 mm drill bits as gauges. No soldering iron if the motor wires use a small plug or push-in terminal (choice still open).

| Step | Do | What can go wrong |
|---|---|---|
| **The day before** | | |
| 1 | Cut the U strip, seal cord, mesh, foam and heat pad | strip too short: leak at the joint. Cut 1 mm long and press it in |
| 2 | Pleat the filter in the press, trim to dia 138 | uneven pleats; the slowest step |
| 3 | Carbon into the frame's cup, pleats in on a bead of sealant, leave overnight | a gap in the bead lets smoke past: hold it against a light |
| **Fan unit** | | |
| 4 | Motor into the body, four screws from above through the neck | screws too long touch the winding: use the length on the list |
| 5 | Bead into its groove, wires up the neck, dab of sealant | bead touching the skin reads slowly: it must hang free in the air |
| 6 | Wheel on the motor, two screws | tilted wheel shakes: tighten in turns |
| 7 | Spin by hand, then slowly with power; balance if it shakes | - |
| 8 | Base onto the body, three screws from below | nylon threads strip: tighten by hand only |
| **Head** | | |
| 9 | Foam in, battery on it | wires under the battery: lay them beside it |
| 10 | Plug in motor, bead and battery; board onto the battery | battery plug reversed: use a keyed plug |
| 11 | Metal disc into the light ring; heat pad on the board; snap the ring in | pad under the button arm blocks the button: it is C-shaped for that |
| 12 | Test button, light, motor; warm the bead with a hair dryer: the fan must stop | this test may not be skipped |
| **Lid** | | |
| 13 | U strip on the glass hole | twisted strip |
| 14 | Fan unit upside down on a towel, glass over it | glass knocked against the thread |
| 15 | Screw the cap in until all 12 ribs touch, then three clicks (about 45 N, 1.3 N m by hand) | too loose: nozzle uneven. Too tight: the glass takes it (3 MPa at 5 N m, against about 60 it can carry [est.]) |
| 16 | Check the nozzle: a 2.0 mm drill bit must just slide in between all ribs | - |
| 17 | Seal cord under the cap; mesh and cartridge into the basket; basket on, 20 degrees | cartridge forgotten: the basket then feels loose |
| 18 | Turn over, set on a pan, smoke test | - |

One wait overnight (the filter). A second one if the rim is cast (16 h cure).

## 5. Safety and heat

### The five safety points

| Finding | Answer | Number |
|---|---|---|
| **1. Nothing fast stops the fan in a pan fire** | A glass bead hangs in the exhaust air. It feeds the controller **and** a separate comparator on the board that cuts the fan's supply at about 110 C and keeps it off, even if the program hangs. A broken wire counts as a fire | normal exhaust 68 C, worst 84 [r4]. Bead responds in 2 to 4 s; in 200 C gas it trips in about 1 to 2 s [calc]. A normal thermostat in the drum top would need 50 to 100 s |
| **2. The handle is only a small gap** | The head is wider and higher | 12 mm finger height, 14 mm overhang (asked: 12 and 10) |
| **3. Twisting a stuck lid frees the fan unit** | There is no lock between fan unit and lid that a twist could open. The cap opens only when a finger inside the chimney is pressed, and the cartridge covers that finger | r4's lid turned on a pan at about 1.1 N m. Here the fan unit slips on the glass at about 2.0 N m [est.], and even then cap and base turn together and stay locked |
| **4. The battery has no room to swell** | Thinner battery, softer bed | 1.30 mm free with an 8.5 mm battery (15 % = 1.27) |
| **5. The flat underside slides off** | Four soft ridges, 2 mm high, one just inside each pan size. The seat stays one flat plane | about 54 N to push the lid over a ridge, 6 N without one [calc, friction est.] |

**Please confirm point 1.** Temperature sensing was taken out on 28 November to save cost. This brings one sensor back, for about USD 0.45 in production [est.], because it is what turns the lid into a fire blanket: with the fan on, a pan fire is fed; with it off, almost not.

### How hot, and what takes it

| Place | Temperature (Medium / worst) | Material | Verdict |
|---|---|---|---|
| Basket dish | 92 to 117 / 128 C [r4] | steel | fine |
| Rim on the pan | 154 / 182 C [r4] | silicone, good to 232 C (maker's sheet) | fine |
| Glass | 87 to 104 C [r4] | tempered glass, silicone strip | fine |
| Filter inlet | 77 to 88 / 116 C with a leaky rim [r4] | furnace filter softens above about 100 C | as r4: only a risk with a bad seal |
| Cap | 71 to 86 C [r4] | printed nylon | strength fine (2.8 MPa, long-term limit 3); **slow creep of the clamp is the question** |
| Threaded ring | 36 to 41 C [r4] | nylon | fine |
| Motor body | 84 to 88 / 92 C [calc] | nylon seat and wheel cup | to be tested; r4 had metal here |
| **Battery** | see below | limit 58 C, fan stops | **tight** |
| Metal top disc | 53 to 56 C [calc] | aluminium | warm but safe to touch briefly; the button is plastic |

**Battery with one board.** r4 needed two boards to keep heat away from the battery. Concept C uses one, and lets the metal top carry the heat off: the top is the best-cooled face of the head. Same heat model and outside values as r4:

| Speed | Battery, concept C | pessimistic | r4 | r4 pessimistic | C with a plastic top |
|---|---|---|---|---|---|
| Low | **57.6 C** | **58.5** | 56.0 | 57.5 | 65.0 |
| Medium | 55.3 | 56.7 | 53.1 | 54.9 | 63.3 |
| High | 56.1 | **58.9** | 52.6 | 55.3 | 67.4 |

- **It passes the 58 C limit by only 0.4 degrees at Low, and fails it by 0.5 to 0.9 degrees in the pessimistic case.** On paper this is not yet good enough. It is 1.6 to 3.5 degrees warmer than r4.
- The metal top is not decoration: without it the battery would be 65 C or more.
- **Way out, if the test confirms it:** two thin 4 mm cells in series instead of one 8 mm cell. The 9 V step-up then has far less to do, saving about 0.3 to 0.7 W, and the battery falls to 56.2 / 53.5 / 53.0 C (pessimistic 56.9 / 54.5 / 55.1) [calc on estimated savings]. It changes the charger circuit; a ready-made pack of that kind has not been looked for (UNCONFIRMED).

## 6. Cost

All estimates. Same basis as the audit: two of each made part, three cartridges, no shipping.

### Prototype order

| Group | r4 | Concept C | Why |
|---|---|---|---|
| Glass | 60 to 750 | 60 to 750 | same dome |
| Rim | 300 to 610 (two machined rings) plus silicone | 75 to 250 | one silicone part, fitted or cast |
| Hub, nut, cap, nozzle ring | 345 to 690 (machined) | 35 to 65 (cap; the hub is in the base) | printed |
| Basket | 300 to 800 | 120 to 400 for two | steel print instead of milling |
| Other printed parts | 90 to 220 | 137 to 255 (4, 9, 12, 13, 22) | fewer but bigger |
| Small metal parts | 220 to 520 | 25 to 60 (top disc) | the rest is gone |
| Boards | 365 to 480 | 190 to 290 | one design, one set-up |
| Bought parts and material | 809 | 245 to 382 | no inserts, plungers, sheets; 9 screws |
| **Order** | **2,500 to 4,900, middle 3,700** | **890 to 2,450, middle 1,670** | **about 55 % less** |

The glass price alone moves this by 690. Without the glass the order is about 830 to 1,700.

### Product, per unit at 1,000 pieces

Compared with the project's earlier product design (materials 42.31), because r4 itself was never priced as a product.

| | Earlier | Concept C | Why |
|---|---|---|---|
| Glass, rim | 6.99 | 6.04 | no steel trim band |
| Hub, nut, gaskets, guard, lower drum | 3.72 | 2.12 | one base, two small seals |
| Cap and cartridge | 3.06 | 3.30 | cap now stays in the lid; **the refill gets cheaper: about 2.20** |
| Basket and mesh | 4.73 | 3.95 | flat mesh disc, no welded ring |
| Drum top, head, light | 2.98 | 3.25 | one body, metal top, heat pad, foam |
| Fan | 4.50 | 4.60 | same fan, with nine screws in this count |
| Electronics and sensors | 9.01 | 6.75 | one board, no cable down the neck, one bead |
| Battery | 3.92 | 3.92 | same |
| Packaging | 3.40 | 3.40 | same |
| **Materials** | **42.31** | **37.33** | **about 5.0 less, 12 %** |

Assembly labour falls as well (18 steps against 84), but there is no r4 labour figure to compare with. The honest message: **the big saving is in the prototype; in production the fan, the board, the battery and the basket decide the price, and this concept only touches two of them.**

## 7. What it gives up, and the three biggest risks

**Given up against r4**

- The fan unit no longer comes off from above in one twist. It takes three moves with the lid upside down. The filter change stays a single twist.
- The two released boards cannot be used: one new board has to be laid out.
- The battery runs 1.6 to 3.5 degrees warmer.
- The nozzle is printed, not machined: 2.0 +-0.2 mm instead of closer [est.]. That moves the air speed between 3.9 and 4.75 m/s.
- The rubber cover on the USB socket.
- The filter is still pleated by hand, so one build tool and one overnight wait remain. Only a factory-made filter would remove them.

**Three biggest risks**

| Risk | Why it matters | The test that settles it |
|---|---|---|
| **1. The battery gets too warm with one board** | 0.4 degrees of margin on paper, none in the pessimistic case. If it fails, the battery type or the board changes, and both take the longest to redo | **Do this first, before any board is drawn.** Print body and light ring, fit the metal disc, a dummy battery and heating resistors (0.7, 1.0 and 1.95 W), stand it over 80 C air, measure for an hour. Below 56 C at all three: keep. Above: two thin cells in series |
| **2. One printed cap clamps the glass and sets the nozzle** | If nylon creeps at 70 to 86 C the clamp goes slack, the nozzle opens and the lid rattles. And the slot is wider than in the flow study | Print base and cap, clamp a glass dome, measure the nozzle at 12 places. One day at 80 C, measure again: gap 1.8 to 2.2 mm and at least 25 N of the 45 N left (lifting hard needs about 23). Then smoke. **Plus one new run of the flow model without the nut** |
| **3. The one-piece silicone rim** | Nobody has agreed to make it. It is the pan seal, and a leak of 0.75 L/s already weakens the glass wash. On a 12.5 in pan the glass sinks 0.4 mm under its own weight, 0.9 mm if pushed with 30 N [calc] | Ask the glass factory in the open quote request. At the same time cast one, and leak-test it on a 10 and a 12.5 in pan: 0.1 L/s or less |

Smaller open points: thread-forming screws in printed nylon (pull one out; needed about 11 N each); printed wheel straight on an 84 to 88 C motor (one day hot, then check balance); battery current (the maker's sheet says 2.0 A, one shop says 0.5 A: buy one and load it); 24 fins may whistle (listen to the first print).

## Sources

- Project files: `R5_audit.md` (counts, areas, r4 costs), `../P1_architecture_r2.md` and `../P1_r2_checks.py` (stack, heat model), `/home/user/panhalo/analysis/cfd/fix/fix_final.md` (flow study), `/home/user/panhalo/cad/PARAMS_v4.md` (silicone rim), `/home/user/panhalo/docs/BOM_and_cost.md` section 4 (product prices, themselves unconfirmed).
- Battery: maker's sheet for LP-803860 (at most 8.5 x 38.5 x 62 mm, 2,000 mAh, 2.0 A, use to 60 C, charge to 45 C), cdn-shop.adafruit.com/datasheets/LiIon2000mAh37V.pdf.
- Casting silicone: Smooth-Sil 960 product page, smooth-on.com (60 A, to 232 C, suitable for food related applications).
- U strip: McMaster-Carr 3510K5 and 3510K6 (to 204 C); Polymax silicone edging strip for 3 mm (200 C).
- Steel print: JLC3DP help pages (316L, wall 1.5 minimum on one page and 0.8 on another, +-0.3 mm). **A 1.2 mm wall needs their confirmation;** at 1.5 mm the basket weighs about 270 g instead of 227.
