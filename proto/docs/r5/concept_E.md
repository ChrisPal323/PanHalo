# R5 concept E: rethink the lid itself ("the plug lid")

STATUS: complete. Eight air simulations were run for this concept (3.4). They changed the design once and they left one open problem: heat at the battery (5.2).
Drawing: `concept_E_section.svg` (made by `concept_E_section.py`). Every calculated number: `concept_E_checks.py`, battery heat: `concept_E_heat.py`, air simulations: `concept_E_cfd_cases.py`.
"est." = my estimate. "calc" = worked out in the checks file. "UNCONFIRMED" = nobody has checked it. No supplier has quoted anything here.
Frame: r from the axis, z up, mm, z = 0 at the outer glass surface at r 46 (the project's frame).

## 1. The idea

1. **The lower lid is bought, not built:** a normal tempered pan-lid dome with its moulded, stepped silicone rim, as sold for 10 to 12.5 in pans. We change one thing: one 74 mm hole in the middle.
2. **The rest is a plug in that hole.** The fan unit sits on the glass from above, one plastic part ("core") comes up from below, and a 20 degree twist clamps the glass between them, with a silicone ring in between. No hub, no nut, no glue, no metal rim, no screw in the lower lid.
3. **The core is the filter housing.** One part does the work of r4's hub, clamp nut, air cap, nozzle ring and cartridge frame top. The filter cartridge drops into it, and one flat stainless grease plate closes it.
4. **The carbon moves into the filter cloth** (as in car cabin filters). The thick carbon plug goes, so the hole shrinks from 92 to 74 mm.
5. **The lock sits behind the filter.** With the lid on a pan nobody can reach it, so the fan unit cannot come loose while cooking.

**From outside.** A clear, flatter dome with a dark silicone rim. In its middle stands one matte black "hourglass": low drum (123 wide), slim neck (53), round head (80).

- **Exhaust:** one unbroken 4.8 mm slot all round the drum, with 24 fine upright vanes, like the edge of a turbine. The vanes are the look of the vent and also hold drum and roof together.
- **Split lines:** three, and all have a job: the fresh-air gap at the foot of the drum, the exhaust slot, and the light ring. Roof, neck and head are one part without a joint.
- **Grip:** the neck, under the head. 13.2 mm for the fingers and 13.5 mm of overhang (r4: 9.8 and 4.8).
- **Light:** a glowing chamfer round the top edge of the head. One third, two thirds or the full ring lit = Low, Medium, High.
- **Button:** a slightly sunk disc in the middle of the top, part of the cap itself. It cannot wobble or rattle, and a flat drawer bottom cannot press it.
- **USB-C:** a sealed socket in the back of the head, in the shade of the light ring, no rubber cover.
- **Screws:** none can be seen, not even with the lid turned over. All six are inside the closed fan unit.

## 2. The parts

### 2.1 The full list

| # | Part | Count | Material | Prototype | Product | Its job | Held by |
|---|---|---|---|---|---|---|---|
| 1 | Glass dome, 264 across, 4.0 thick (3.2 if offered), 45 high, one 74 mm hole | 1 | tempered soda-lime glass | pan-lid factory: stock mould, one changed hole | same | the lid, the window, the roof of the air jet | the rim and the clamp |
| 2 | Silicone rim, four steps for 10, 11, 12, 12.5 in | 1 | silicone | comes on the glass from the same factory | same | seals, centres, stops sliding | moulded or stretched on by the factory |
| 3 | Hole grommet (U-ring) | 1 | silicone, 40 Shore, food grade | cast in a printed mould | moulded | cushions and seals the glass edge, makes the clamp springy | stretched into the hole |
| 4 | **Core**: air cap, 2.0 mm nozzle with 12 ribs, chimney with finger guard, 28 cooling holes, filter housing, 6 posts, lock | 1 | nylon PA12; product: unfilled PPSU (no glass fibre) | JLC 3D print (MJF) | injection moulded | makes the air jet, carries filter and plate, clamps the glass | twist-lock into part 8 |
| 5 | Grease plate, 147 across, 0.8 thick, 1,700 holes of 1.0 at r 38 to 50 | 1 | stainless 304 | JLC laser-cut sheet | stamped | catches grease, first flame stop, low air inlet | quarter-turn hooks on the core |
| 6 | Cartridge frame | 1 | printed nylon ring with a silicone bead; product: soft moulded rim | JLC print | moulded on the cloth | seals the filter, lets you grab it | pressed up by the grease plate |
| 7 | Filter disc, pleated cloth with carbon inside, 138 x 14 | 1 | particle cloth + 9 to 21 g carbon (calc from maker figures) | cloth of a car cabin filter, folded again to 14 mm (bench tests only) | round pleated disc from a filter maker | smoke, oil mist, smell | bonded into part 6 |
| 8 | **Fan base**: floor, 6 feet, fresh-air skirt, 24 vanes | 1 | nylon PA12; product: PBT or PPSU, flame-retardant | JLC print | moulded | fan floor, lower half of the vent, lock partner of the core | 6 hidden snaps in the vane tops |
| 9 | **Body**: roof, neck and head cup | 1 | same | JLC print, dyed black | moulded, one side-slide pair | grip, fan roof, home of battery and board | the snaps of part 8 |
| 10 | Fan wheel, 80 across | 1 | nylon | JLC print | moulded | moves the air | 2 M2 screws on the motor |
| 11 | Motor, flat 2004 size as in r4 | 1 | bought | bought | bought | turns the wheel | 4 M2 screws from inside the neck |
| 12 | Motor screws M2 | 4 | steel | bought | bought | | |
| 13 | Wheel screws M2 | 2 | steel | bought | bought | | |
| 14 | Temperature bead in the exhaust | 1 | bought | bought | bought | fast fire stop, filter-full signal | groove under the roof |
| 15 | Thermal cut-off, 120 °C | 1 | bought | bought | bought | stops the fan without any software | same groove |
| 16 | Battery pack, two thin cells in series, about 69 x 25 x 11, 1,000 mAh | 1 | bought | bought | bought | 7.4 Wh | foam pad and board |
| 17 | Foam pad, 2.0 | 1 | silicone foam with foil face, adhesive | cut with scissors | die-cut | heat break and cushion under the battery | its own adhesive |
| 18 | Circuit board, one | 1 | | JLC, assembled | same | charger, motor driver, control, 6 to 8 lights, switch, USB-C | ledge in the head, held down by the cap |
| 19 | Light ring | 1 | clear or milky resin | JLC resin print | moulded | the light | between body and cap |
| 20 | Top cap with the button in one | 1 | nylon | JLC print | moulded | closes the head, is the button | 4 snaps |

### 2.2 Totals against r4

| | r4 | Concept E | Change |
|---|---|---|---|
| Kinds of part | 73 | **20** | -73 % |
| Pieces | 147 | **24** | -84 % |
| Made to our drawing | 32 | **11** (1, 3, 4, 5, 6, 8, 9, 10, 18, 19, 20) | -66 % |
| Fasteners | 59 | **6**, all hidden | -90 % |
| Cut pieces | sponge, gaskets, cloths, tapes | **2** (filter disc, foam pad) | |
| Boards | 2 | **1** | |
| Build jigs | 14 | **0** (1 mould for the grommet) | |
| Steps to build | 84 | **12**, plus 3 workshop steps for prototype parts | |

If the factory's stock rim does not fit and we must cast it, the made parts go up to 12 and the moulds to 2.

### 2.3 Line by line: where every r4 part went

| r4 parts | Became |
|---|---|
| M-D01 glass | part 1: flatter, hole 74 instead of 92 |
| M-D02, M-D05 rim rings, BP-17 (12 screws), S1, S2, S3 silicones | part 2, bought on the glass |
| M-H01 hub, M-H02 nut | gone: the core and the fan base grip the glass directly |
| G1, G2, G6, S7 (cut silicone at the hub); BP-50(lid) lock screw | part 3; no lock screw |
| M-C01 air cap with chimney, M-C02 nozzle ring, S4 pads (6) | part 4 (posts and ribs are moulded on) |
| M-K01 basket with 116 slots (dearest part of r4), BP-28 mesh sleeve, S5 cord | part 5, a flat plate; the basket's wall is now the skirt of the core |
| M-C10 frame, M-C11 top grid, G11 lip | part 6 |
| BP-05 pleats, BP-06 honeycomb, BP-06 cloths (2) | part 7, one cloth |
| M-FW01 lower drum, M-F02 pilot sleeve | part 8 |
| M-F01 inlet guard with 511 holes, BP-57 guard ring | a few spokes moulded into the chimney of part 4 |
| BP-72 ball plungers (3), M-F04 plugs (3), M-S01 sleeves (4), BP-16 column screws (4), BP-70 inserts (4 + 4), M-F05 screw caps (4) | gone: vanes with snaps, one lock |
| M-T01 drum top with neck, M-G01 head base, BP-16 collar screws and washers (8), M-S02 spacers (4), BP-57 washers (8), M-G05 spreader plate, BP-57 head ring | part 9 |
| BP-56 sponge disc | part 17 |
| BP-50 motor, leads, BP-59 (4) | parts 11 and 12 |
| M-FW02 wheel, M-FW03 cup, BP-59 (2), M-FW05 clamp ring, 3 clamp screws, M-T02 hat | parts 10 and 13 |
| M-E02 fan board, BP-16 board screws and washers (6), BP-30 pad, BP-54 cable, BP-54 plug, BP-55 wires and link (3), BP-42 pads (4) | gone: one board; the fire link became part 15 |
| BP-52 pack and wires | part 16 |
| M-E01 head board, BP-71 (4), BP-59 tray screws (4) | part 18, laid on a ledge |
| M-G06 light tray, M-G08 windows (3) | part 19 |
| M-G02 cap, M-G03 button, M-G09 latch | part 20 |
| M-G07 USB cover | gone: sealed socket |
| Nothing in r4 | part 14, the temperature bead |

## 3. The stack with numbers

### 3.1 Heights and diameters

| z, mm | What |
|---|---|
| 63.0 | top of the head (cap 1.5, switch gap 1.3) |
| 60.2 / 59.2 | board top / underside |
| 59.2 to 57.5 | **1.7 free for the battery to swell** (r4 0.84; 1.6 wanted) |
| 57.5 to 46.5 | battery, 11.0 with its wrap (est.) |
| 46.5 to 43.0 | foil-faced foam 2.0, head floor 1.5 |
| 43.0 to 29.8 | **13.2 grip gap** round the neck |
| 31.1 to 17.6 | motor, partly up in the neck |
| 26.1 to 21.3 | exhaust slot |
| 15.0 to 13.0 | fan floor |
| 13.0 to 3.8 | fresh air runs inwards over the grommet |
| 1.4 | lower edge of the drum, 5.4 above the glass |
| 1.8 to -2.3 | glass at the hole |
| -10.6 to -15.3 | air cap; nozzle 2.0 wide at r 76 |
| -17.8 to -31.8 | pleated filter |
| -36.8 to -37.6 | grease plate |
| -43.5 | rim of a 12 in pan |

**Height above the pan rim: 106.5 on a 12 in pan, 104.5 on 12.5 in, 108.5 on 11 in, 110.5 on 10 in** (calc). r4: 127.6. Limit: 133. So it is 17 to 23 mm lower although the finger gap grew by 3.4 mm.
Widths: rim 330, glass 264, drum 123, neck 53, head 80. **Mass about 1.23 kg** (est.; r4 1.456): glass 568 g at 4.0 mm (454 g at 3.2), rim 210, everything else about 455.

### 3.2 Air path

Fresh air: gap at the drum foot, inwards over the grommet, down between hole and chimney, outwards over the air cap, 2.0 mm nozzle, along the inside of the glass to the rim, over the food. Smoke: holes near the centre of the grease plate, filter, chimney, wheel, exhaust slot.

| Section | Concept E, cm² (calc) | To keep, cm² | |
|---|---|---|---|
| Fresh-air gap at the drum foot | 19.9 | 19.5 | ok |
| Under the fan floor, over the grommet, between 6 feet | 18.4 | 17.7 | ok |
| Down the hole, r 27.8 to 35.0 | 14.2 | 12.4 | ok |
| Slot at the grommet / between the posts | 14.9 / 14.4 | 16.8 (18.5) | 11 to 22 % under; costs about 2 Pa (est.) |
| Nozzle 2.0 mm at r 75, between 12 ribs | 9.06 | 9.2 | 1.5 % under |
| Holes of the grease plate (1,702 of 1.0 at 1.5 pitch) | 13.4 | 12.9 | ok, still at r ≤ 50 |
| Filter cloth (14 deep, folds every 6) | 698 | 881 | 21 % under, but the carbon plug is gone, see below |
| Chimney bore less lock tabs and finger guard | 17.9 | 14.2 (the wheel eye) | under r4's guard (23.1), still wider than the eye |
| Wheel eye | 14.5 | 14.2 | ok |
| Exhaust slot, net of 24 vanes | 13.9 | 13.8 | ok, 30 degrees up |
| Cooling holes in the chimney, 28 of 2.0 | 0.88 | new | let about 0.6 L/s of room air straight into the clean exhaust at 67 Pa (calc). Needs no part. See 5.2 |

The slot sits 20 mm above the fresh-air gap (r4 19), so the unit does not breathe its own exhaust more than before.
**Fan pressure.** In r4 the pleats, the carbon plug and its two cloths take 59 Pa of 136 at Medium [R4_cartridge]. One carbon cloth of this size should take 5 to 25 Pa (est.; a maker's sheet gives about 5 Pa at our 5.7 cm/s, UNCONFIRMED). The narrower chimney and the single plate cost about 17 Pa more (simulation). Together roughly 100 to 120 Pa at Medium (est.). The cooling holes make the fan move 15 % more air, so I claim no gain in noise or running time.

### 3.3 Filter, carbon and cleaning

- **Changing the filter (customer, no tools):** turn the cooled lid over so it stands on its flat head. Turn the grease plate a little and lift it off. Lift out the cartridge, drop in the new one (it fits either way up), turn the plate back on. The plate presses the cartridge's soft edge onto its seat; without a cartridge the plate has nothing to press on and rattles, so a forgotten filter is noticed.
- **Washing (after greasy meals):** grease plate into the dishwasher.
- **Washing everything (now and then):** plate and filter out, reach into the 52 mm chimney, pinch the two tabs, twist the core. Three things come apart: fan unit (wipe only, never under water), core (dishwasher), and the lid, which is now nothing but glass and silicone (dishwasher).
- **A slip found in our own notes.** `R12_food_safe_filter.md` threw out carbon cloth because it would hold "only about 1 g" of carbon: 0.09 m² x 0.25 kg/m² x 0.5. That product is **11 g**, not 1 g. The honeycomb holds 15 to 25 g. So carbon cloth is a fair swap and not a hopeless one; this concept rests on the corrected figure.

### 3.4 Does the flatter dome still keep its glass clear?

This claim decides the concept, so I ran the project's own air simulation on it. First r4's shape again, to prove the rebuilt tool: exhaust 68.4 °C, smoke at the glass 0.021, jet to r 118, dome dew point 58 °C, the same as the project's published figures. Then flatter domes with this concept's hole, core and flat plate. All: 12 in pan, dry floor at 230 °C, Medium.

| Dome height, plate position | Started from | Smoke at the glass (limit 0.1) | Jet holds to r (115 wanted) | Dew point, °C (60 max) | Exhaust, °C | |
|---|---|---|---|---|---|---|
| r4: 72 high | rest | 0.021 | 118 | 58 | 68 | ok |
| 52 high, plate -44 | rest | **1.54** | **98** | 63 | 66 | **fails** |
| 52 high, plate -44 | a good flow | 0.020 | 118 | 53 | 72 | ok |
| 52 high, plate -38 | rest | 0.010 | 119 | 46 | 79 | ok |
| 48.5 high, plate -37 | rest | **2.16** | **91** | 63 | 66 | **fails** |
| 45 high, plate -43 | rest | 0.007 | 118 | 46 | 82 | ok |
| 45 high, plate -43 | a bad flow | 0.014 | 118 | 48 | 78, still rising | ok, it healed itself |
| **45 high, plate -37 (chosen)** | rest | **0.008** | **118** | **45** | **83** | **ok** |

What this says, in plain words:

- **Between r4's tall dome and a flat one lies a zone where the air has two ways to flow**: along the glass (clear) or torn off it (glass smoky, 124 °C). My first layout, 52 high, fell into it. So "take any stock dome" is wrong.
- **45 high works in all three runs**, also when it starts from the bad flow (that run had the lower plate). It washes the glass better than r4 and keeps the air drier.
- **The price is heat.** The pan floor is closer (94 instead of 124 mm below the glass top), the jet sweeps it and brings back 221 W instead of 153. Exhaust 83 instead of 68 °C, grease plate 118 on average and 134 at the hottest spot instead of 92 and 100. It also takes that heat from the food.
- Not simulated: the chosen shape from a bad start, the cooling holes, Low and High, other pans, a pan full of food, the inner lip of the stepped rim (it may steer the jet), gas hobs.

## 4. How it goes together

Tools: one small hex driver (M2), scissors. No glue, no torque driver, no jig, no soldering (battery and sensors come with plugs, the three motor wires go into spring terminals).

1. Screw the wheel onto the motor (2 screws).
2. Put the motor into the body from below, wires up through the neck; 4 screws from inside the neck.
3. Lay the bead and the cut-off into the groove under the roof, wires up through the neck.
4. Stick the foam pad into the head and lay the battery on it.
5. Plug battery, motor and sensors into the board; lay the board on its ledge.
6. Drop in the light ring and press the cap on (4 clicks).
7. Switch on with the fan still open: direction right, light right. If it buzzes, stick a crumb of putty inside the wheel until it runs smoothly (r4 needs the same balancing).
8. Click the fan base onto the body (6 snaps). The fan is now closed.
9. Pull the silicone ring into the hole of the glass lid.
10. Stand the fan unit on the ring, bring the core up from below, twist until both tabs click. Pull hard once.
11. Drop the filter cartridge into the core.
12. Turn the grease plate on.

**12 steps** (r4: 84). Prototype only, 3 more: cast the grommet in a printed mould (overnight), cut the filter disc, seal its edge into the printed frame.

| What can go wrong | Guard against it |
|---|---|
| Two motor wires swapped: fan turns backwards | step 7 shows it; swap two wires or change it in the software |
| A lip of the grommet folded under | visible through the glass all round; lid then rocks |
| Core not turned home | two clicks, engraved mark, the pull test. The remaining risk of this concept's lock, see 7 |
| Base snaps are made to stay shut; opening for a repair can break one | the base costs about USD 15 as a print; print a spare |
| Glass thickness spread (3.7 to 4.3 est.) | the grommet takes it: 0.2 to 0.7 mm of squeeze gives 50 to 170 N of clamp and 0.4 to 1.6 N m of twist (calc, 40 Shore). At 1.6 the twist is stiff by hand; the first print sets the post height |

## 5. Safety and heat

### 5.1 The five points

1. **Nothing fast stops the fan in a pan fire.** At Medium the fan feeds a fire of about 14 kW; with the fan off, draught feeds about 0.7 kW [audit]. Two stops that do not depend on each other: (a) a thin temperature bead in the exhaust; the controller stops the fan on a fast rise or above a limit, target 3 s (est., to be tested); (b) a 120 °C cut-off in the motor's supply that works without software; when it has cooled the fan still stays off until someone presses the button. Normal exhaust is about 77 °C at Medium with the cooling holes (3.4, 5.2); r4's worst case was 16 above its normal, so about 93 here (est.). The grease plate is the first flame stop: holes of 1.0 mm in 0.8 mm steel are finer than the roughly 2 mm a cooking-gas flame needs to pass (textbook figure, est. for oil fire), but r4 had two layers of mesh and this is one layer of holes.
2. **Handle.** 13.2 mm gap, 13.5 mm overhang all round (r4 9.8 and 4.8). The head edge gets a 2 mm chamfer below.
3. **Twisting a stuck lid.** The two hooks are only released by pinching two tabs inside the chimney, behind the plate and the filter. Twisting the head turns the whole lid. A misuse twist of 5 N m puts 89 N on each hook, 5.6 MPa (calc; nylon allows 12 for a short time). So the glass stays clamped and cannot drop while somebody twists or pulls.
4. **Battery swelling.** 1.7 mm free above the pack (r4 0.84, wanted 1.6), and the pack has no screw or rib over it.
5. **Lid sliding off.** The rim is stepped. On every pan size the next smaller step hangs 2 mm down inside the pan rim (on a 10 in pan a 3 mm lip does it). The lid can shift about 4 mm and then stops. Better if the factory offers 3 mm steps.

### 5.2 How hot things get

Medium, dry pan floor at 230 °C, both columns from the same simulation unless marked.

| Place | r4 | Concept E | Material, and does it take it |
|---|---|---|---|
| Exhaust air | 68 | **83; about 77 with the cooling holes** (calc) | nylon or PBT body: yes |
| Filter inlet, average / hottest spot | 68 / 77 | **82 / 123** | the hot spot sits right behind the holes. Car filter cloth: short bench tests only. Product: polyester-only or other heat-proof cloth. This is worse than r4 |
| Grease plate, average / hottest | 92 / 100 | **118 / 134** | stainless: yes |
| Core, hottest (skirt foot, cap edge) | 86 | **99** | PA12 prints: yes for tests, at their edge with steam; PPSU in the product: yes, for years |
| Glass, hottest | 87 | 94 | tempered glass: yes |
| Silicone rim | 154 | 153 (182 on a 260 °C pan, r4 figure) | silicone 230: yes |
| Motor | 75 | about 85 (est.) | rated 120: yes |
| Battery at Medium | 53 (stops at 58, cell limit 60) | **56 to 57** (calc, give or take 3) | too close, see below |

**Can one board sit next to the battery?** r4 says no: 59 to 65 °C, because step-up converter and motor driver together make 0.8 W at Medium and 1.3 W at High on top of the head's own 0.32 and 0.89 W [audit]. E removes heat at its source instead of moving it down to the fan. Two cells in series give 6.0 to 8.4 V. By the project's own motor table (`R6_flat_motor.md` 6.2) the motor needs 3.7 V at Medium and 5.1 to 5.7 V at High on an induction hob, so **there is no step-up converter at all while cooking**. What stays is the driver (0.35 W at Medium, 0.64 W at High, same table), the controller and 6 to 8 lights: together about 0.55 W at Medium and 0.95 W at High (est.). So far so good: at r4's exhaust temperature one board would put the battery at 53 °C.
**But this lid's exhaust is hotter, and the head stands in it.** My small heat balance (`concept_E_heat.py`, set to match r4's published 56 / 53 / 53) gives at Medium 60 °C with 83 °C exhaust: too hot. Two things that need no extra part bring it back: 28 cooling holes that mix room air into the clean exhaust (77 °C) and a 2 mm foil-faced foam under the pack. Then: **56.6 °C at Medium, 55.4 at High, stop at 58.** At Low it would reach 61, so r4's rule stays: from 55 °C the fan steps up from Low to Medium by itself. This is the weakest point of the concept. There are 26 mm left to the height limit; lifting the head out of the exhaust by 5 to 10 mm is the first remedy to try.
Limit: on a gas hob at High with a full filter the motor would like 7.2 V. On a half-empty pack it then runs a little slower than asked. r4 has the same kind of limit at High.
Price: a charger chip that lifts 5 V from USB to 8.4 V. It only works with the lid off the stove. These are stock items: [IP2326](https://www.lcsc.com/product-detail/C2832094.html) at LCSC balances two cells itself; [MP2672A](https://cdn.sparkfun.com/assets/4/6/7/5/6/MP2672A_datasheet.pdf) likewise.
Pack: a ready 7.4 V, 1,000 mAh pack with protection circuit, 2 A and discharge up to 60 °C, 36 g, is [listed by one maker](https://www.ufinebattery.com/products/7-4-v-1000mah-high-rate-discharge-battery-522569-2s-2c). Its size is not on the page; the model number 522569 reads as two cells of 5.2 x 25 x 69. That is a strip of 73.4 mm corner to corner in a 76.4 mm bore, with the USB socket beside it. **Size, plug and smallest order are UNCONFIRMED.**

## 6. Cost (all estimates)

### 6.1 Prototype at JLC plus bought parts (two of each made part, three filters)

| Group | r4, USD [audit] | Concept E, USD (est.) | Why |
|---|---|---|---|
| Lower-lid metal (hub, nut, cap, nozzle ring, rim rings, basket) | 945 to 2,100 | **25 to 60** | one laser-cut disc is left. 1,700 holes are the cost driver |
| Glass and rim | 60 to 750 + about 224 silicone | **100 to 850** | 5 stock lids with the changed hole and rim on; own mould + 300 to 1,500 if no stock dome fits |
| Printed parts | 90 to 220, plus small metal parts 220 to 520 | **80 to 160** | core 25 to 50, body 18 to 35, base 12 to 25, six small ones |
| Circuit boards | 365 to 480 | **290 to 400** | one board, no cable between boards |
| Bought parts | 585 without the silicone sheets | **100 to 160** | motor, pack, 2 car filters, bead, cut-off, 6 screws, casting silicone |
| Shipping, duty | not listed separately | **60 to 150** | |
| **Total** | **2,500 to 4,900, middle 3,700** | **655 to 1,780, middle about 1,200** | **about a third of r4** |

### 6.2 Product at 1,000 pieces, USD per unit

Compared with the project's costed product design in `docs/BOM_and_cost.md` (materials 42.31, ex-works 54.31). r4 itself was never costed as a product and would be dearer.

| Line | Product design | Concept E (est.) | Reason |
|---|---|---|---|
| Glass | 3.35 | 3.10 | smaller, flatter, smaller hole |
| Rim and trim band | 3.64 | 2.40 | the factory's own rim, no band |
| Hub, nut, gaskets | 2.26 | 0.35 | grommet only |
| Core | in the cartridge and hub | 1.00 | one moulding |
| Basket and mesh | 4.73 | 0.90 | one stamped disc |
| Cartridge | 3.06 | 1.90 | one cloth, soft rim; also the price of every refill |
| Drum parts and guard | 2.68 | 0.90 | one base |
| Head, neck, cap, light | 1.76 | 1.70 | two mouldings and the ring |
| Fan and motor | 4.50 | 4.20 | no hub cup, no hat |
| Electronics and cable | 9.01 | 6.20 | one board, no step-up; includes bead and cut-off |
| Battery | 3.92 | 4.30 | two cells |
| Packaging | 3.40 | 2.90 | lower box |
| **Materials** | **42.31** | **29.85, say 27 to 34** | **about 30 % less** |
| **Ex-works** | **54.31** | **about 39** | 12 steps instead of a long build |

## 7. What it gives up, risks and other ways I looked at

### 7.1 Given up against r4

- **Room for food.** The grease plate hangs 6 mm above the rim of a 12 in pan (r4 30) and 56 mm above a 50 mm deep pan floor (r4 80). A tall roast or a heaped pan will touch it. This is the honest price of the lower lid.
- **Coolness.** Exhaust, filter and grease plate run 15 to 45 °C hotter than in r4, and the lid draws about 65 W more out of a dry hot pan.
- **Long cooking at Low** on a very hot pan: the fan will step up to Medium.
- **Drip dish and double mesh.** A flat plate lets caught fat drip straight back into the pan and stops flames with one layer instead of two.
- **Part of the carbon:** 9 to 21 g in the cloth against 15 to 25 g; smell will come through sooner.
- **Exact glass shape.** We depend on a stock dome. The nozzle must be trimmed to the glass that arrives, and only domes close to 45 high will do.
- **Taking the fan unit off from above.** It needs the filter out first (this is also what makes it safe).
- **Repair.** The fan is snapped shut.
- **Voltage reserve.** r4's 9 V left about 30 % spare fan speed; two cells leave that only while the pack is fairly full.
- **Finger guard when dismantled.** With the core off, the bottom of the wheel can be touched. The software must refuse to run when the motor feels no filter (est.: possible from the motor current; to be tested).
- **Hard side support.** The plug sits on silicone. A 50 N push at the head may move it 0.2 to 0.4 mm (est.; r4 allows 0.20).

### 7.2 The three biggest risks

| Risk | Why it matters | The test that settles it | If it fails |
|---|---|---|---|
| **1. The jet and the heat of a flat dome.** 45 high works in the simulation, 48.5 and one of two layouts at 52 fail from a cold start; exhaust 83 °C before the cooling holes | clear glass is the product; a hot exhaust stops the fan through the battery | first more simulation: chosen shape from a bad start, Low and High, 10 in pan, rim lip, cooling holes, 43 to 47 high (pass: smoke at the glass under 0.1 and exhaust under 78 °C at Medium). Then a printed core under a real lid on a hot pan, with fog for the jet and a dummy pack with 0.55 and 0.95 W in the head for 30 min (pass: under 57 °C) | go back to r4's proven dome shape with the 74 mm hole and the same plug. Expected: exhaust 68, battery 53, food room back to 30 mm (that dome with the smaller hole is not simulated yet). Height would be 136, so the head must lose 3 mm. Parts and cost stay almost the same |
| **2. A pan-lid factory will not sell a few lids with a 74 mm hole and its own stepped rim, or has no dome close to 45 high at 264 across** | the whole saving in the lower lid hangs on it, and the simulation allows little freedom in the shape | one written request with a drawing to three factories (Xiangxingfa, Master Xiao, Berrific) before other work. Pass: samples with hole 74 +0.5/0 and the inside height at r 100 within 2 mm of the drawing | own mould: + 300 to 1,500; rim cast by us in a printed mould: + 45 to 60 of silicone, one more made part |
| **3. The filter cloth.** Carbon cloth with a hot spot of 123 °C and hot oil, and its cut edge glued into a frame | a cloth that shrinks or opens at the edge lets fat into the fan | cloth 24 h at 100 °C and 1 h at 125 °C with oil on it, then weigh and look (pass: under 1 % shrink, no loose carbon); smoke test with and without the edge seal | polyester particle cloth with a separate thin carbon felt (+1 piece); more holes in the plate to spread the hot spot |

Smaller, but do not forget: the lock is a new part that carries 1.3 kg over hot food. Pull test with 200 N, 500 open-close turns, once hot, before anyone cooks with it.

### 7.3 Other lids I looked at and dropped

| Idea | Verdict |
|---|---|
| Stock lid with its knob hole, fan unit on top | No. The knob hole is 0.5 to 0.8 cm²; we need over 12 for fresh air and 14 for smoke |
| Stainless dome, cut at JLC or bought as a lid (USD 12 to 30) | Cheapest and unbreakable, but you cannot see the food. Good as a test dome for fire and air tests |
| Metal dome with a glass window | Window frame makes steps up to 4.8 mm inside and tears the air jet off; more parts, not fewer |
| Rim, dome and window in one silicone moulding | Too soft for 45 N of lift and 50 N of push |
| Flat tempered glass from a glazier | Easy to buy one of, but needs a 45 mm high silicone wall that wobbles, and the jet no longer follows a curve down to the pan |
| Throw-away cartridge as the structure | Fewest parts of all, but the customer would pay for the lid's skeleton at every filter change, and the lock would wear in the cheapest part. The core is the same idea with the cloth made replaceable |

### 7.4 What can be used even if another concept wins

The stock lid with a stepped rim and one hole, the silicone U-ring in the hole, the flat grease plate, carbon in the filter cloth, two cells without a step-up, vanes that are vent, support and snaps in one, and cooling holes that thin the hot exhaust. All of these should also work with r4's dome. The flat dome is the only risky step, and it can be taken or left on its own.
