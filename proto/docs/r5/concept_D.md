# R5 concept D: one power module, dropped into a simple lid

Written for redesign round r5. Nothing in r4 was changed.
Drawing: `concept_D_section.svg` (drawn by `concept_D_draw.py`). Numbers: `concept_D_numbers.py`; run it to get every calculated figure again.

**Words used.** est. = estimate. calc = worked out here by hand or in the script. UNCONFIRMED = nobody has checked it. No price here is a quote. Sizes in mm. "z" is the height above the top of the glass at the edge of its hole; the pan rim is 73.0 below that.

| | r4 | Concept D | Change |
|---|---|---|---|
| Kinds of part | 73 | **22** | -70 % |
| Pieces in one lid | 147 | **27** | -82 % |
| Parts made to our drawing (boards included) | 32 | **11** | -66 % |
| Fasteners | 59 | **6, all hidden** | -90 % |
| Circuit boards | 2 | **1** | |
| Build steps | 84 | **15** | -82 % |
| Build jigs | 14 | **0** (up to 2 for the first prototype, see 4) | |
| Height above the pan rim | 127.6 | **127.2** (limit 133) | |
| Mass | 1,456 g | about 1,130 g; about 1,270 g with a printed steel basket (est.) | |
| Prototype order | USD 2,500 to 4,900 (est.) | **about USD 560 to 2,300** (est.) | |

---

## 1. The idea

**In five lines**
1. Everything that costs money and must stay dry is **one sealed module**: battery, board, button, light, charging socket, motor and wheel. You never open it.
2. The module drops into the hole in the glass from above. One plastic cap comes from below and twists onto it. The glass is held softly between the two. **No hub, no nut, no thread.**
3. **Two flat cells in series** (7.4 V) replace one thick cell and its step-up converter. The electronics then make about half the heat, so **one board** can live in the head above the battery.
4. Head, neck, drum and exhaust ring are **one printed body**. The motor goes in from above, the wheel from below, and one grille plate closes it. There is no joint left to screw or to hide.
5. The lock between module and cap can only be opened **from inside the lid, with the filter out**. Nobody can twist the fan unit off by accident.

**What it looks like**
- A dark, matte, mushroom-shaped knob: a round head 94 across on a slim neck 44 across, on a low drum 123 across, on clear glass.
- **Exhaust:** one dark ring round the drum, 4.2 wide, aimed 30 degrees up. Inside it stand 24 thin slanted vanes, set 3 back from the face, so it looks like the edge of a small turbine and not like a slot with posts. Its two lips are the same body, so there is no split line and no step in it.
- **Split lines:** one. It is the hairline under the top cap, and that line is the light: a thin ring that glows all round.
- **Grip:** two finger scoops under the head, left and right.
- **Light and button:** the button is a soft disc in the middle of the top. It is the same piece of soft skin as the light ring. Off, Low, Medium, High show as nothing, one third, two thirds, full ring.
- **Screws:** none visible from any side. The six that exist sit inside the module.

![Section](concept_D_section.svg)

---

## 2. Part list

MJF = the black nylon powder print (PA12) that JLC3DP makes. The product column is the path to a moulded product.

| No. | Part | Pieces | Prototype | Product | What it does | How it is held |
|---|---|---|---|---|---|---|
| 1 | Glass dome, dia 281, hole dia 92 | 1 | tempered soda-lime glass 3.0, lid factory; **same drawing as r4** | same | See the food, carry the module | Between module and cap |
| 2 | Pan rim, four steps | 1 | silicone, fitted by the glass factory (UNCONFIRMED); fall-back: cast in a printed mould | silicone moulding | Seals 10 to 12.5 in pans, stops sliding | Grips the glass edge |
| 3 | Hole gasket | 1 | stock silicone U-strip for 3 mm edges, cut to about 289 long | moulded silicone ring | Soft bed above and below the glass; protects the hole edge | Pushed on the edge |
| 4 | Cap | 1 | MJF | PBT or PPSU without glass fibre | Chimney, floor of the air slot, 12 ribs that set the slot, seat of the filter, holder of the basket, two lock tabs | 3 lugs into the module, twist to a click |
| 5 | Basket | 1 | 316L steel, laser-sintered | drawn 304 steel, 0.4 | Catches grease; low inlet for the fumes | Quarter twist on the cap, sprung by part 9 |
| 6 | Flame mesh disc, dia 140 | 1 | 304 cloth, 2 x 40 mesh, cut | welded into the basket | Stops flames, catches fine grease | Lies in the basket |
| 7 | Filter frame with two posts | 1 | MJF | moulded polypropylene or PBT, part of the bought cartridge | Holds the filter; its posts block the lock tabs | Sits in the cap, pressed up by the basket |
| 8 | Pleated filter with carbon in the cloth | 1 | pleated pack, see 3.4 | ready cartridge from a converter | Takes out smoke and smell | Bonded into part 7 |
| 9 | Large O-ring, about dia 140 x 3 | 1 | bought silicone | same | Seals the filter; is also the spring of the basket twist | In the cap's skirt |
| 10 | Small O-ring, about dia 76 x 2 | 1 | bought silicone | same | Seals fresh air from filtered air; spring of the cap twist | In a groove of the cap |
| 11 | Body: head bowl, neck, drum, exhaust ring | 1 | MJF | PBT moulding with side slides | Everything you see and hold | Is the module |
| 12 | Grille plate: finger grille, fan inlet, spigot, 6 feet | 1 | MJF | PBT moulding | Closes the drum, guards the wheel, goes through the glass | Twists into the drum with a click |
| 13 | Fan wheel dia 80 | 1 | MJF | moulding | Suction | 2 screws on the motor bell |
| 14 | Motor, 26 x 16.5, 1800 KV | 1 | bought (Flash 2004, as r4) | same class, made to order | Turns the wheel | 4 screws |
| 15 | Motor screws M2 | 4 | bought | same | Hold the motor | In the neck, hidden |
| 16 | Wheel screws M2 | 2 | bought | same | Hold the wheel | Behind the grille, hidden |
| 17 | Flat cells 3.7 V, 1,000 mAh, 53 x 34.5 x 5.4 | 2 | Jauch LP523450JU with protection | one matched pair with one protection | Energy, 7.0 Wh (r4: 7.1) | Pocket, soft foam |
| 18 | Foam pad under the cells | 1 | cut | die-cut | Lets the cells swell, stops rattle | Loose |
| 19 | Board, round, dia 88 | 1 | JLCPCB, parts on one side | same | Charging, motor drive, control, light, button switch, USB-C | Clicks under hooks, held down by the top cap |
| 20 | Heat bead on two wires | 1 | bought | same | Stops the fan in a fire | Pushed into a hole in the exhaust roof |
| 21 | Soft skin: button, light ring, splash seal | 1 | soft clear TPU print | silicone moulding | Three jobs in one piece | Clamped under the top cap |
| 22 | Top cap | 1 | MJF | PBT moulding | Closes the head | Snap hooks; opened with a flat tool through the USB opening |

**Totals, counted from the table**

| Count | Number | Which |
|---|---|---|
| Kinds | 22 | 1 to 22 |
| Pieces | 27 | 19 single parts + 4 screws + 2 screws + 2 cells |
| Made to our drawing | 11 | 1, 2, 4, 5, 7, 11, 12, 13, 21, 22 and the board 19 |
| Fasteners | 6 | 15 and 16 |
| Cut pieces | 4 in the prototype (3, 6, 8, 18); 1 in the product (18) | |
| Boards | 1 | 19, about 70 parts (est.) against 180 on r4's two |

Not counted: one dab of silicone sealant where the wires pass from the drum into the neck, and the sealant that bonds the filter into its frame. In the product the mesh is part of the basket and the filter is part of the frame: **20 kinds, 25 pieces**.

### What happened to every r4 part

| r4 | Now |
|---|---|
| Glass M-D01 | Stays, same drawing. The running quote request stays valid |
| Seat ring M-D02, top ring M-D05, 12 rim screws, pan silicone S1, seat gasket S2, edge tube S3 | Merged into the rim (2) |
| Hub M-H01 | Merged into the grille plate's spigot (12) |
| Clamp nut M-H02, lock screw, cap M-C01, nozzle ring M-C02, 6 ring pads S4 | Merged into the cap (4) |
| Gaskets G1, G2, band G6, spring ring S7 | Merged into the hole gasket (3) |
| Basket M-K01, basket cord S5 | Basket (5); the large O-ring does the cord's job |
| Mesh sleeve BP-28 | Flat disc (6) |
| Cartridge frame M-C10, top grid M-C11, lip G11 | Frame (7); the O-ring (9) does the lip's job |
| Pleat pack, carbon honeycomb, 2 cloth discs | One cloth with carbon inside (8) |
| Lower drum M-FW01, inlet guard M-F01, guard ring | Grille plate (12) and the drum skirt of the body (11) |
| Pilot sleeve M-F02, 3 plungers, 3 plugs | Gone. The O-ring takes up the play |
| 4 column sleeves, 4 column screws, 4 inserts, 4 screw caps | Gone. The drum is one body, the vanes tie its two halves |
| Drum top M-T01, 4 collar inserts, 8 collar screws and washers, 4 spacers, 8 floor washers, head base M-G01 | Merged into the body (11) |
| Hub cup M-FW03, clamp ring M-FW05, 3 clamp screws | Merged into the wheel (13) |
| Hat M-T02, thermal pad, 6 fan-board screws and washers, 4 neck pads | Gone. No second board to cool |
| Fan board M-E02, six-wire cable, 2 supply wires, link plug, wire link | Merged into the one board (19) |
| Sponge disc, spreader plate, head silicone ring | Gone. The head floor is over a closed air space and no hot board sits below it |
| Battery pack 1,920 mAh | Two flat cells (17) |
| Head board M-E01, 4 post inserts, 4 tray screws | Board (19), clicked in |
| Light tray M-G06, 3 windows M-G08, button M-G03, USB cover M-G07 | Merged into the soft skin (21) and a splash-proof socket |
| Head cap M-G02, latch bolt M-G09 | Top cap (22) |
| New in D | Heat bead (20), small O-ring (10), foam pad (18) |
| 14 jigs and templates | Gone, or 2 for the first prototype |

---

## 3. The stack in numbers

### 3.1 Height

| Layer | Thickness | Top at z | Above the pan rim |
|---|---|---|---|
| Glass dome (unchanged) | 73.0 | 0.0 | 73.0 |
| Drum, neck, up to the underside of the head | 39.4 | 39.4 | 112.4 |
| Floor of the head | 1.6 | 41.0 | 114.0 |
| Cells: 5.4 thick in a pocket of 7.0 | 7.0 | 48.0 | 121.0 |
| Board | 1.0 | 49.0 | 122.0 |
| Room for the parts on the board | 3.0 | 52.0 | 125.0 |
| Soft skin | 0.8 | 52.8 | 125.8 |
| Top cap | 1.4 | 54.2 | **127.2** |

- On a 12.5 in pan the steps of the rim let the lid sit 3.6 lower: 123.6.
- Worst case with the tallest allowed glass (+4.2, from r4) and all prints at their limit (+1.0): **132.4**, inside the 133 limit by 0.6 (calc).
- The 3.0 above the board needs flat push-in terminals. r4's are 4.5 tall and do not fit. The flat type (WAGO 2059, 2.7 tall, 3 A, wire 26 to 22 AWG, from R8) does; the motor needs about 1 A per wire at High (est.). Its stock at LCSC is UNCONFIRMED. The USB socket must be the sunk type (GCT USB4715 class, sealed); its height is UNCONFIRMED.

### 3.2 Main diameters

| What | Size |
|---|---|
| Head | dia 94 (r4: 80). The two cells need a circle of dia 89.7; the bowl is dia 90.6 inside |
| Neck | dia 44 |
| Drum | dia 123, z 0.3 to 27, as r4 |
| Wheel | dia 80, inlet dia 52, as r4 |
| Spigot through the glass | outside dia 79.2, in a hole of dia 89 inside the gasket |
| Chimney | outside dia 74.0, inside dia 68.8 |
| Rim | dia 327 |

### 3.3 Air path

The outside, the inlet of the basket, the slot and the wheel keep their r4 sizes, so the airflow studies still apply to most of the path.

| Place | Area, cm2 | To keep |
|---|---|---|
| Under the foot of the drum | 19.7 | 19.5 in r4 |
| Under the deck, between the 6 feet | 26.7 | not the narrowest |
| **Ring between spigot and gasket, less 3 fins and 3 lock pockets** | **12.40** | 12.4: exactly on the limit, so the pockets may not grow |
| **2.0 mm slot, less 12 ribs** | **9.13** | 9.13 |
| Basket holes, in the slope between r 41 and r 50 | 12.9 | 12.9 |
| Filter to chimney, less the two posts | 12.0 for 74 % of the air, so it acts like 16.4 | about 14.4 to 15.0 in r4 |
| Chimney | 37.2 | not the narrowest |
| Finger grille at 60 % open | 23.1 | 23.1 |
| Wheel inlet | 14.2 | 14.2 |
| **Exhaust ring, less 24 vanes of 1.4** | **13.3** | 13.0 |

Do not open the ring at the hole any further: the slot and this ring set how hard the glass is washed, and the dome already runs at more suction than its target at Low.

**Leaks to watch** (calc, flat gap): filtered air past the edge of the grille plate 0.02 L/s at a gap of 0.1, 0.16 at 0.2, 0.5 at 0.3, out of 5.1 L/s at Medium. The plate must therefore sit flat within 0.2. Without the small O-ring the spigot joint would leak 0.07 L/s at a gap of 0.2 and 0.24 at 0.3.

### 3.4 Filter and carbon

- Pack: round, dia 134, 10 high, 22 pleats 6.0 apart, about 0.040 m2 of cloth. r4 has 0.088 m2 of thinner cloth plus a carbon plug.
- The carbon sits **inside the filter cloth**, as in car cabin filters. A maker's sheet (Ahlstrom SafeCabin S Carbon 440 Charge) gives 310 g of carbon per m2, 2.1 thick, 1,000 L/m2s at 200 Pa.
- With that cloth: **about 12.5 g of carbon** and **about 33 Pa at Medium**, 38 at High, when clean (calc). The project's airflow model used 43.8 for the pack and 12.9 for the plug, together 56.7. So the simpler filter does not need a stronger fan.
- Pleats 5.0 apart would be wrong: the thick cloth leaves channels of only 0.4 and the loss rises to about 95 Pa (calc).
- **Correction to R12.** It rejected this kind of cloth because it would hold "only about 1 g" of carbon, with the sum 0.09 x 0.25 x 0.5. That sum is 0.011 kg, so **about 11 g**, not 1 g. The main reason for the separate carbon plug falls away.
- **Two open points.** (a) That Ahlstrom cloth is built on a process whose other grades contain glass fibre (brief 10.24 rules one out). A written "no glass fibre" statement is needed, or another maker's cloth. (b) Its fine-dust layer is electrically charged. Cooking oil and heat take the charge away. The uncharged grades of the same family catch 18 to 40 % of 0.5 micrometre dust in the maker's test, the charged ones over 90 %.
- **First prototype:** r4's furnace-filter cloth pleated into the new frame, without carbon, is enough for the smoke and heat tests.

### 3.5 Changing the filter and washing

1. Lift the lid off, turn it over. Twist the basket a quarter turn and take it off.
2. The filter drops into your hand. Put the new one in, posts first. Twist the basket back on. **No tool, about 20 seconds (est.).**
3. **Basket and mesh:** dishwasher.
4. **Glass and rim:** with the filter out, reach into the chimney, pinch the two tabs, twist the cap. Module, cap and glass come apart. Glass with its rim: dishwasher. Cap: warm water by hand.
5. **Module:** wipe only. It never sees fat, because it sits behind the filter.

---

## 4. How it goes together

Tools: one small screwdriver or hex key, a knife, side cutters.

| Step | What you do |
|---|---|
| 1 | Push the heat bead into its hole in the exhaust roof. Lead its wires and the three motor wires up through the slot into the neck |
| 2 | Hold the motor in the neck, put in 4 screws from above through the open head |
| 3 | Close the wire slot with a dab of silicone sealant; let it set |
| 4 | Put the wheel on the motor from below, 2 screws, spin it by hand |
| 5 | Twist the grille plate into the drum until it clicks |
| 6 | Lay the foam pad and the two cells into the head |
| 7 | Push the wires of motor, bead and cells into the terminals; click the board in |
| 8 | Lay the soft skin on |
| 9 | Press the top cap on. **The module is finished** |
| 10 | Charge it and test the four speeds, the light and the fire stop |
| 11 | Pull the U-strip onto the edge of the glass hole (and the rim onto the glass, if it did not come fitted) |
| 12 | Lay the small O-ring and the large O-ring into the cap |
| 13 | Drop the module into the hole, bring the cap from below, push and twist to the click |
| 14 | Put the filter in, posts first. The lock is now blocked |
| 15 | Mesh into the basket, twist the basket on. Smoke test |

**Jigs.** None if the glass factory fits the rim and a converter makes the pleated pack. Otherwise two, both printed at home: a casting mould for the rim and a folding board for the pleats.

**What can be done wrong, and what stops it**

| Mistake | Answer |
|---|---|
| A cell wired the wrong way round | Terminals marked + and -. The board must be drawn to survive a reversed cell, and it tests each cell's voltage before it switches on. **The two cells must be fully charged before they are joined** |
| Motor wires in any order | Harmless: the direction is set once in software. The test in step 10 shows it |
| Motor screw too long, touches the winding | One length only, given in the kit |
| Wheel rubs | Seen in step 4, before anything is closed |
| Filter forgotten | The lid still works but the fan gets dirty. r4's switch for this is gone; see 7 |
| Filter upside down | Posts then hit the basket and the basket will not close |
| Cap not turned to the end | The filter posts do not go in, because the tabs still stand inward |

---

## 5. Safety and heat

### 5.1 The five findings

| Finding | Answer in D | Number |
|---|---|---|
| **1. Nothing fast stops the fan in a pan fire** | The heat bead sits in the exhaust behind the wheel. Above the trip point a small comparator on the board pulls the motor driver's off pin **by itself, without software**. The software reads the same bead and also stops the fan on a fast rise. The fan restarts only by the button, after cooling | Normal exhaust 84 C at most; trip at 110 to 130 C. Goal 3 s from the earlier specification; the bead's real speed is UNCONFIRMED. Fan on at Medium feeds about 14 kW of fire, fan off about 0.7 kW (audit) |
| **2. The only handle is a 9.8 gap** | The head overhangs the neck by **25**. Two finger scoops beside the battery | Finger height **19.6** in the scoops, 12.6 elsewhere; r4 had 9.8 and 4.8 overhang; the wish was 12 to 14 |
| **3. Twisting a stuck lid frees the fan unit** | The turn lock is held by two tabs that open only inward, inside the chimney. The two filter posts stand 0.5 behind them, so they cannot move while a filter is in. A twist turns module and cap together; at worst they slip on the glass | Tooth 1.5 deep, needs more than 0.5 of travel to open. At 5 N m each tooth sees 68 N, about 2.8 MPa; nylon takes 12 for a short time |
| **4. Pack has under 1 mm to swell** | Pocket 7.0 for a 5.4 cell with soft foam | 1.2 usable on delivery (22 %), 0.8 after the maker's own cycled maximum of 5.8. The cell maker's rule is 15 % |
| **5. Flat underside slides off** | Four seats in the rim, each 1.2 higher than the one inside it, with a slanted step just inside each pan size, and a lip 1.5 deep for the 10 in pan | The lid moves about 3 to 4 (est.), then a step stops it: it must be lifted to go further. A pan of an in-between size may sit on a step; test on four pans |

The founder struck temperature sensing on 28 November to save cost. **Finding 1 cannot be answered without one bead or thermostat in the exhaust (about USD 0.30 to 1, est.), so please confirm that it comes back.**

### 5.2 Why one board now works

r4 makes 9 V out of one cell. That step-up and the motor driver make 0.80 W at Medium on their own board, plus 0.32 W in the head. The audit found that all of this in one head gives 59 to 65 C, over the 58 C stop. D removes the step-up:

| | r4 | D |
|---|---|---|
| Battery voltage | 3.3 to 4.2 V, raised to 9 V | 6.6 to 8.4 V, used directly |
| Motor needs, at High with a clean filter / with 30 % reserve | | 5.1 / 6.8 V: covered |
| Battery current at Medium / High | 1.1 / 2.0 A | 0.45 / 0.97 A |
| Where the battery temperature is read | in the pack | by a sensor on the board, 1 above the cells |
| Heat in the head at Medium | 0.32 W, plus 0.80 W on the fan board | **0.55 W in all** (driver 0.35, cells 0.1, control and light 0.1) |
| Run time at Medium / High | 1.2 / 0.7 h | about 1.4 / 0.65 h (calc, on 70 % of the charge, as r4 counts) |

**Battery temperature** (simple head model, est.; it gives r4 54.3 C where the full r4 model says 53, and is corrected by that difference):

| Speed | D | Limit |
|---|---|---|
| Low | about 56 C | the lid steps up to Medium at 55, as r4 does |
| Medium | **about 53 C** | fan stops at 58, cell maker's limit 60 |
| High | about 53 C | |

So D is as warm as r4, not cooler. The gain is one board fewer, not a cooler battery. Bright tape under the head would give 0.6 K; it is left out.

### 5.3 What sits how hot

Temperatures from the project's own studies (induction and electric hobs).

| Part | Air or part at | Material | Takes |
|---|---|---|---|
| Rim | 154; 182 on a 260 C pan | silicone | about 200 to 230 (class value; ask the maker) |
| Glass | 87 to 104 | tempered glass | far more |
| Basket, mesh | 92 to 117; 128 in a leaky case | steel | far more |
| Filter cloth and frame | 77 to 88; 116 in a leaky case | polyester or polypropylene cloth, nylon frame | about 100 for long times. **The leaky case is over it, as in r4** |
| Cap | up to 86 | nylon; product PBT or PPSU | 100 to 110 |
| Wheel, motor, body at the exhaust | 68 to 84 | nylon | 100 to 110 |
| Hole gasket, spigot | 36 to 41 | silicone, nylon | far more |
| Head outside | air at 47 to 63 | nylon | 100 |

Only two things carry heat from the hot side to the head: the thin neck wall and five thin wires. Gas hobs stay excluded, as in r4.

---

## 6. Cost (all estimates)

### 6.1 Prototype

Two of each print and board, spare motor and cells.

| Item | USD |
|---|---|
| Glass dome, 1 to 3 samples | 60 to 750 |
| Rim, fitted by the factory or cast at home | 40 to 500 |
| U-strip, 1 m | 8 to 25 |
| Six MJF parts, two of each | 90 to 220 |
| Steel basket, one | 60 to 200 |
| Soft skin | 5 to 25 |
| Board, two assembled | 110 to 200 |
| Motors, two | 22 to 44 |
| Cells, four | 40 to 60 |
| Filter cloth, mesh, foam | 40 to 90 |
| O-rings, screws, beads, wire | 20 to 45 |
| Shipping | 60 to 140 |
| **Total** | **about 560 to 2,300** (r4: 2,500 to 4,900) |

- Why it falls: **no machined part is left.** r4's seven machined main parts cost 945 to 2,100, the small machined ones 220 to 520.
- The glass and the rim make the range so wide. Without them the rest is about USD 460 to 1,050.
- JLC cannot make the glass, the rim, the U-strip or good soft silicone. Those four are bought elsewhere.

### 6.2 Product, per lid at 1,000 pieces

r4 was never costed as a product. The base is the cost book for the earlier product design.

| Group | Before | D | Why |
|---|---|---|---|
| Glass | 3.35 | 3.35 | same |
| Rim | 3.64 | 3.80 | more silicone, no steel band |
| Hub, nut, gaskets | 2.26 | 0.20 | one U-strip |
| Cap | - | 1.10 | takes over hub, nut and filter cap |
| Basket and mesh | 4.73 | 4.20 | flat mesh disc instead of a welded cone |
| Filter cartridge | 3.06 | 2.10 | no cap, no chimney, no honeycomb, no magnets |
| Drum, band, guard | 2.68 | 1.70 | one body |
| Grille plate | - | 0.80 | new |
| Fan | 4.50 | 4.20 | plain motor |
| Head shell, light | 1.76 | 1.05 | cap and skin |
| Electronics, wiring | 9.01 | 7.00 | one board, no step-up, no flat cables; the charger chip is dearer |
| Cells | 3.92 | 4.00 | two small ones |
| Small parts | - | 0.55 | O-rings, screws, foam, bead |
| Packaging | 3.40 | 3.10 | |
| **Materials** | **42.31** | **about 37** | **-12 %** |
| **Factory price** | **54.31** | **about 47** | **-14 %**, with labour 3.00 to 1.80 |
| **Moulds and tools, once** | **99,800** | **about 75,000** | 12 tool groups fall away, 7 come |

**Said plainly:** the big saving is in the prototype, the tools and the assembly time. Per lid it is only about one eighth, because glass, basket, fan, battery and electronics are more than half of the material and D still needs all of them.

---

## 7. What it gives up, and the risks

**Given up against r4**
- **Fine smoke filtering.** Half the cloth area, and the best data are for charged cloth, which fades with oil.
- **Carbon:** about 12.5 g instead of 15 to 25 g. Smell will come back sooner; cartridge life must be measured.
- **The filter-missing switch.** The motor's power may show a missing filter, UNCONFIRMED.
- **Extra sensors, radio and data logging** of the prototype board. A test version can carry them on the same board outline.
- **Repair.** A broken body means a new body: drum, neck and head are one part. The cells can still be changed under the top cap.
- **A metal cap.** The nylon one is washed by hand, not in the dishwasher.
- **High at low battery.** At 7.16 W and under 7.2 V the cells reach their 1.0 A limit, so High drops a little as the battery empties.

**The three biggest risks**

| Risk | Why it matters | Test that settles it |
|---|---|---|
| **1. The one-piece silicone rim.** No factory has offered it for this glass | It replaces 6 kinds and 17 pieces of r4. Without it the design still works, but the first rim is cast at home. The outer seat hangs 18 beyond the glass and may sag about 0.7 (est.) | Ask the glass factory now. In parallel cast one in a printed mould; measure leak with smoke and the slide-off force, greasy, on four pans of 10 to 12.5 in, then 1 h at 180 C |
| **2. Battery and motor driver in one head.** 53 C is a hand model; the head is bigger than the one in the airflow study, and D depends on the two cells staying alike | At 58 C the fan stops. Mismatched series cells age early | Print the body, put a dummy battery and a 0.55 W and a 1.15 W heater in, run it 90 min over a hot pan. Pass: 55 C or less at Medium. Separately: 50 charge cycles of a cell pair, logging both voltages |
| **3. Glass clamped between two plastic parts.** The cap is also the spring, and warm nylon goes soft | The hanging 7.4 N bends the plain cap ring 0.5 cold and about 1.0 at 70 C (calc, without its stiffening skirt). If the clamp relaxes, the module rattles and air leaks | One set of prints on a flat test glass or resin dome: 24 h at 85 C clamped, then measure play (pass 0.3 or less), leak with smoke, 45 N pull, 5 N m twist, 50 N sideways |

Smaller open points:
- **Two cells with their own protection in series.** TI's sheet for the charger foresees two separate cells with a tap between them. A pair of protected cells should work but was not found confirmed. Ask the cell maker, or order one matched pair with one protection.
- Who pleats round discs of 134 x 10: no stock item was found.
- Parts to check in stock: charger chip BQ25887 (LCSC C2761614), driver MCF8316A (C3681167), flat terminals, sunk USB socket.
- The body needs side slides in the mould for the vanes and scoops. If a moulder refuses, the vanes move onto the grille plate and the body stays simple.

**Looked at and dropped**

| Idea | Why not |
|---|---|
| Bought blower | The 75 mm type gives at most 4.8 L/s at 8 W and makes the drum 14 taller; the 97 mm type needs a 150 mm drum and is rated for 70 C |
| Motor with its driver inside | None found that holds the speed and the heat (R3) |
| One cell and a faster motor, no step-up | Driver loss about 0.57 W, and the driver chip needs 4.5 V |
| One board with the step-up in the head | 59 to 65 C |
| Board under the drum in the fresh air | Cooler, but steam and splashes reach it when the fan is off, and it needs wires back to the head |

---

## 8. Sources

- Project: `R5_audit.md`; `P1_architecture_r2.md` 3.1, 3.2, 5.7 to 5.10; `fix_final.md`, `interior_results.md`, `exterior_results.md`, `winner_geometry.json` (air and heat); `R1`, `R3`, `R6`, `R7`, `R8`, `R12`; `docs/BOM_and_cost.md` 4 to 6.
- Cell: [Jauch LP523450JU data sheet](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5702/LP523450JU%20251555.pdf), [shop page](https://www.digikey.at/en/products/detail/jauch-quartz/LP523450JU-PCM-2-WIRES-70MM/13540156)
- Charger: [TI BQ25887](https://www.ti.com/lit/ds/symlink/bq25887.pdf), [LCSC](https://www.lcsc.com/product-detail/C2761614.html). Driver: [TI MCF8316A](https://www.ti.com/product/MCF8316A)
- Carbon cloth: [Ahlstrom molecular cabin air sheet](https://www.ahlstrom.com/globalassets/products/filter-media/ahlstrom-molecular-cabin-air-sell-sheet-a4_n.pdf)
- U-strip: [Polymax](https://www.polymax.co.uk/silicone-edging-strip-to-suit-3-0mm-black), [McMaster 3510K5](https://www.mcmaster.com/product/3510K5/)
- USB socket: [GCT USB4715](https://www.digikey.hk/en/product-highlight/g/gct/usb4715-type-c-connector)
- Lids with stepped silicone rims for 11 to 12.5 in are ordinary shop goods: [example](https://www.homedepot.com/p/Numhew-12-5-in-Universal-Tempered-Glass-Pot-Lid-with-Heat-Resistant-Silicone-Rim-for-11-in-12-in-12-5-in-Dia-Pots-and-Pans-X3L4T8O4/334726561)

**Not checked:** no quote, no CAD model, no airflow run and no print exists for this concept. All loads, leaks and temperatures of D are hand calculations.
