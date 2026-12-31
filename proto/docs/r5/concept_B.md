# Concept B, "Four lines": the product-studio redesign

STATUS: complete as a concept. Nothing here is built or measured. "est." = estimate, "calc" = worked out in `concept_B_calc.py`, UNCONFIRMED = nobody has checked it. r4 = the released model; its figures come from `R5_audit.md`.

Drawings (to scale): `concept_B_section.svg` (half section, numbers = part list below) and `concept_B_outside.svg` (outside). Both are drawn by the scripts of the same name.

| | r4 | Concept B | |
|---|---|---|---|
| Kinds of part | 73 | **21** | -71 % |
| Loose pieces | about 147 | **29** | -80 % |
| Made for us (glass and boards counted) | 32 | **11** | -66 % |
| Fasteners | 59 | **9, all hidden** | -85 % |
| Circuit boards | 2 | **1** | |
| Build steps | 84 | **16**, plus gluing the filter the day before | -80 % |
| Weight | 1,456 g | **about 1,100 g** (est.) | -24 % |
| Height on an 11 in pan (limit 133) | 127.6 | **126.6** | |
| One prototype | USD 2,500-4,900 | **USD 570-1,860** (est.) | |

## 1. The idea

1. **Every line you can see does a job: air in, air out, hand, light.** There is no other visible joint.
2. **The fan unit reaches through the glass and the filter cap below is the nut.** Hub, clamp nut and twist-lock are gone.
3. **The fan unit is two bodies, and their joint hides inside the exhaust.** The exhaust is a ring of 36 fine vanes.
4. **One soft silicone rim replaces two metal rings, 12 screws and three gaskets.** Four small steps in it centre the lid on the pan.
5. **One circuit board, and one soft part that is button, light and splash seal together.**

**How it looks.** A clear dome with a graphite rim. On it sits one dark, calm shape: a low drum, a slim neck, a round flat head.

- **Exhaust:** an even band 5.2 mm high all round the drum, 36 upright vanes 1.2 mm thick, set back 2 mm so the band reads as a shadow with a fine rhythm. The air leaves 30 degrees upwards, as in r4. No bolts, no caps, no columns.
- **Split lines:** lower to upper body: inside the exhaust. Cap to body: the light line. Fan unit to glass: the air-in gap. In the product, the upper body's mould leaves one fine vertical line on each side of the neck (it needs two side slides).
- **Grip:** the head is 94 mm across on a 66 mm neck. Fingers get 13 mm of height and 14 mm of depth, all the way round, with 6 mm radii.
- **Light:** the 45 degree edge round the top glows warm white. One third for Low, two thirds for Medium, the whole ring for High.
- **Button:** 14 mm across in the middle of the top, 0.5 mm below the surface. It is part of the soft seal, so it cannot wobble, and a drawer does not press it.
- **USB-C:** a sealed socket at the back of the head, in the shade of the light edge. No rubber cover.
- **Colours and finish:** bodies in graphite with a fine matt texture (VDI 24); rim in the same graphite; vanes in the same colour, which look black in the shadow; basket in plain steel, visible through the glass. A second colour for the product could be warm sand with a sand rim; the vanes stay dark.
- **Screws:** none visible, also not from below while basket and filter are in. With the filter out and the glass off you can see three.

## 2. The parts

Numbers as in the section drawing. "MJF" is the grey-black printed nylon JLC offers.

| No. | Part | Pcs | Prototype | Product | What it does | How it is held |
|---|---|---|---|---|---|---|
| 1 | Glass dome, dia 281, hole 92, 3.0 thick | 1 | r4 drawing unchanged, so the quote request that is out stays valid | same | see the food, carry the lid | between 9 and 4 |
| 2 | Rim, four steps | 1 | silicone cast in a printed mould (section 6), or fitted by the glass factory | moulded silicone | pan seal for 10 to 12.5 in, centring, soft edge | groove stretched over the glass edge |
| 3 | O-ring 100 x 4, silicone | 1 | bought | bought | the only gasket at the hole; also the spring of the clamp | in notches under the 12 ribs of 9 |
| 4 | Filter cap | 1 | MJF PA12 | PPSU, no glass fibre | nut, air nozzle, wall between fresh air and fume, filter housing | 30 degree turn into the tube of 9, click latch |
| 5 | Soft filter ring | 1 | MJF soft TPU | foamed on by the filter maker | seals the filter on both faces | pressed between 4 and 8 |
| 6 | Filter disc with carbon in the cloth, 13 deep | 1 | cut piece or maker's sample, glued into 5 | one bought unit with 5 | smoke and smell | in 5 |
| 7 | Flame mesh, steel, flat disc | 1 | cut | welded onto 8 | stops flames and fine grease | between 5 and 8 |
| 8 | Basket plate, 116 slots 1.5 x 7.4 | 1 | machined 6061 aluminium, or printed 316L steel | pressed 304 steel | catches grease, low fume entry, bottom cover | 15 degree turn, 3 lugs in the skirt of 4 |
| 9 | Lower body | 1 | MJF PA12 | PBT V-0, no glass fibre | shell, fan inlet, finger grille, 36 vanes, 12 ribs, tube through the glass | clamped to the glass by 4 |
| 10 | Upper body | 1 | MJF PA12 | PBT V-0 | exhaust roof, motor seat, neck, head | 3 screws (15) |
| 11 | Fan wheel, dia 80 | 1 | MJF PA12 | moulded | suction | 2 screws (14) into the motor bell |
| 12 | Motor (r4 type) | 1 | bought | same class | turns the wheel | 4 screws (13) |
| 13 | Screw M2 x 4 | 4 | bought | same | motor | hidden under the battery |
| 14 | Screw M2 x 3 | 2 | bought | same | wheel | hidden in the drum |
| 15 | Screw M3 x 10, thread-forming | 3 | bought | ultrasonic weld instead | join 9 and 10 | hidden under the deck |
| 16 | Fire sensor: glass bead on two wires | 1 | bought | same | stops the fan in a fire | in a slanted hole in the neck foot |
| 17 | Flat cell 52 x 34 x 5.2, 1,000 mAh, with protection | 2 | bought | same | energy, 7.4 V in series | on 18 |
| 18 | Foam pad 3 mm, self-adhesive, foil underside | 2 | cut | die-cut | holds the cells, keeps heat out | sticky |
| 19 | Circuit board, dia 89 | 1 | JLC, assembled | same | charging, control, motor driver, lights, button switch, USB-C | on ribs of 10, pressed down by 20 |
| 20 | Glow seal | 1 | translucent silicone, cast | moulded silicone | button, light ring, splash seal | pressed between 21 and 10 |
| 21 | Top cap | 1 | MJF PA12 | PBT V-0 | closes the head | 4 snaps; opens with a flat tool at the USB opening |

**Totals:** 21 kinds, 29 pieces. Made for us 11: No. 1, 2, 4, 5, 8, 9, 10, 11, 19, 20, 21. Fasteners 9 (No. 13, 14, 15). Cut by hand 3 kinds, 4 pieces (No. 6, 7, 18). One board. No build jigs; one mould set for the cast silicone parts.

**In the product:** filter ring and disc arrive as one unit, the mesh is on the basket, and the bodies are welded. That leaves **18 kinds, 24 pieces and 6 screws** (No. 5+6, 7+8 merged; 15 gone).

### Every r4 part and where it went

| r4 part (73 kinds) | Kinds | Now |
|---|---|---|
| **Kept as a part of its own** | **21** | |
| M-D01 glass; S1 pan silicone; G1 hub gasket | 3 | No. 1; No. 2; No. 3 |
| M-C01 cap; M-K01 basket; BP-28 mesh sleeve | 3 | No. 4; No. 8 (now a plate without a wall); No. 7 (now flat) |
| M-C10 cartridge frame; BP-05 pleats | 2 | No. 5; No. 6 |
| M-FW01 lower drum; M-T01 drum top; BP-16 column screws | 3 | No. 9; No. 10; No. 15 (3 instead of 4, out of sight) |
| BP-50 motor; BP-59 motor screws; M-FW02 wheel; BP-59 cup screws | 4 | No. 12; No. 13; No. 11; No. 14 |
| BP-55 wire link where the thermostat used to be | 1 | No. 16 fire sensor |
| BP-52 pack; BP-56 sponge disc; M-E01 head board | 3 | No. 17; No. 18; No. 19 |
| M-G06 light tray; M-G02 head cap | 2 | No. 20; No. 21 |
| **Merged into a neighbour** | **22** | |
| M-D02 seat ring, M-D05 top ring, S2 seat gasket, S3 edge tube | 4 | rim, No. 2 |
| M-H01 hub; M-F01 guard | 2 | lower body, No. 9 (tube and grille) |
| M-H02 clamp nut; M-C02 nozzle ring; S5 basket cord | 3 | filter cap, No. 4 (lugs, 12 ribs, bayonet slots) |
| S7 spring ring, G2 nut gasket, G6 centring band | 3 | O-ring, No. 3; the ribs of 9 centre the glass |
| G11 cartridge lip; BP-06 carbon honeycomb | 2 | filter ring, No. 5; filter cloth, No. 6 |
| M-FW03 hub cup; BP-50 motor leads | 2 | wheel, No. 11; the motor's own leads go straight to the board |
| M-T02 hat; M-G01 head base | 2 | upper body, No. 10 |
| M-E02 fan board; BP-52 pack wires | 2 | the one board, No. 19; the cells' own wires |
| M-G08 light windows; M-G03 button | 2 | glow seal, No. 20 |
| **Gone** | **30** | |
| BP-17 rim screws; BP-50 lock screw; S4 ring pads | 3 | no metal rings; the latch locks; no loose ring |
| M-C11 grid; BP-06 carbon cloths | 2 | no loose carbon |
| BP-57 guard ring; M-F02 pilot sleeve; BP-72 plungers; M-F04 plugs | 4 | no loose guard; no twist-lock |
| M-S01 sleeves; BP-70 column inserts; M-F05 screw caps; BP-70 collar inserts | 4 | no columns in the exhaust; neck and head are one body |
| M-FW05 clamp ring; BP-59 clamp screws; BP-30 thermal pad; BP-16 board screws | 4 | no cup; no hat; no second board |
| BP-54 cable; BP-55 supply wires; BP-54 link plug; BP-42 neck pads | 4 | one board |
| BP-16 collar screws; M-S02 spacers; BP-57 floor washers; M-G05 spreader; BP-57 head ring | 5 | one body; the foil pad does the heat job |
| BP-71 post inserts; BP-59 tray screws; M-G09 latch; M-G07 USB cover | 4 | board is pressed by the cap; cap snaps; socket is a sealed type |

21 + 22 + 30 = 73. The 14 r4 build tools and templates are gone too.

## 3. Stack, air and cleaning

### Height and widths (calc, mm)

Height is counted from the glass top at the hole (z 0).

| z | What |
|---|---|
| -73 | pan rim, 11 in step |
| -43 | underside of the basket: 30 free above the pan rim (r4: 30) |
| 0.3 to 18.5 | lower body, dia 123 |
| 18.5 to 23.7 | exhaust band |
| 27 to 40 | grip gap, neck dia 66 |
| 40 to 53.6 | head, dia 94 |

| Pan | 10 in | 11 in | 12 in | 12.5 in |
|---|---|---|---|---|
| Top above the pan rim (limit 133) | 128.6 | 126.6 | 124.6 | 122.6 |
| Room under the basket | 32 | 30 | 28 | 26 |

Inside the head: floor to 41.8, foam pad and cells to 47.4, 1.1 free, board to 49.5, switch and glow seal to 52.0, cap to 53.6. The foam pad lies in the open neck, so it adds no height. Overall the lid is 329 wide and 131 high on a table.

### Air path (calc)

| Opening | r4, cm2 | Concept B, cm2 | |
|---|---|---|---|
| Air-in gap at the foot | 19.5 | 19.5 | same |
| Way in under the drum | 17.7 or more | 24.0 | wider |
| Ring between tube and glass hole | 12.4 | 12.7 | kept on purpose: it makes the suction under the dome |
| Slot over the filter cap | 16.8 to 18.5 | 20.0 falling to 16.9 | close; needs a new flow run |
| **Nozzle on the glass, 2.0 mm at r 76** | 9.2 | 9.15 | same, set by 12 ribs that touch the glass |
| **Basket inlet, cone r 41 to 50** | 12.9 | 12.9 | same place, same closed flange |
| Flame mesh | 26 | 79 | wider |
| Space under the filter at r 50 | - | 7.2 | new; 41 % of the flow crosses it at 2.6 m/s |
| Filter cloth | 881 | about 656 | smaller, see below |
| Finger grille | 23.1 | 23.3 | same |
| **Exhaust, 30 degrees up** | 13.8 | 13.9 | same, 19 mm above the air-in gap |

The filter has less cloth, but the carbon now sits in the cloth and not in a small honeycomb plug. Filter and carbon together should cost about 22 Pa at Medium against 59 Pa in r4 (calc from makers' sheets; it assumes two layers, a carbon sheet and a fine polyester). So the fan has more reserve. Carbon: about 11 g against 14 g. The carbon sheet alone probably catches little fine smoke, so the second layer is needed; no maker has offered this pair as one pleated disc yet (UNCONFIRMED).

One earlier rejection should be reopened: R12 says a cabin-filter carbon sheet holds "about 1 g of carbon in 0.09 m2". That is a slip by a factor of ten: 0.09 m2 x 250 g/m2 x half carbon = 11 g.

A small leak passes between the chimney and the tube: about 0.17 L/s of 4 (4 %, calc, 0.3 mm gap).

### Changing the filter and washing

- **Filter (no tool, about 20 seconds, est.):** turn the lid over on the counter, turn the basket 15 degrees, lift it off, lift the old filter out by its soft ring, drop the new one in, basket back. An arrow on the ring shows which side goes down (the fine layer first).
- **Basket and mesh:** dishwasher, as often as you like.
- **Glass, rim and filter cap (when needed):** with the filter out, press the tab inside the chimney with one finger and turn the cap 30 degrees. Fan unit, bare glass with rim, and cap come apart. Glass, rim and product cap (PPSU) go in the dishwasher; the printed nylon cap is washed by hand.
- **Fan unit:** wipe only. It never meets unfiltered fume.

## 4. Assembly: 16 steps, one evening

Tools: one M2 driver, one M3 driver, a small flat tool, scissors, wire stripper. No soldering, no iron, no jigs. The glued filter (step 0) is made the day before, or bought.

0. (ahead) Glue the filter disc into its soft ring; let it cure 24 h. This is the only gluing job.
1. Motor into the upper body, leads up; 4 screws M2 x 4 from above.
2. Push the fire sensor through its slanted hole until the bead shows in the exhaust.
3. Wheel onto the motor; 2 screws M2 x 3. Spin it by hand: it must not touch.
4. Lower body on, vanes into the groove of the upper body; 3 screws M3 x 10 from below. Spin again.
5. Two foam pads into the head, foil side down.
6. Stick on the two cells.
7. Plug motor, sensor and both cells into the board (push-in terminals).
8. Lay the board on its ribs with the USB socket in its window.
9. Lay in the glow seal.
10. Press on the top cap: four clicks. Press the button: the light must come on.
11. Stretch the rim over the glass edge.
12. Press the O-ring into the notches of the 12 ribs.
13. Stand the fan unit on its head and lay the glass over the tube.
14. Put the filter cap into the tube and turn until it clicks and all 12 nozzle ribs touch the glass.
15. Filter in, mesh in, basket on with a 15 degree turn.
16. Turn the lid over, charge, run the three speeds.

**What can be done wrong, and what stops it**

| Mistake | Guard |
|---|---|
| Cell plugged in the wrong way round | reverse-polarity protection on the board; + and - printed large |
| Wheel rubs | hand spin in steps 3 and 4 |
| O-ring slips out | 12 notches hold it; the glass would sit visibly crooked |
| **Filter cap not turned to the click** | the cap would drop when the lid is turned over at the counter in step 16. Nothing else warns you: see risk 2 |
| Motor turns backwards | set once in firmware |

## 5. Safety and heat

### The five safety points

| Point | r4 | Concept B |
|---|---|---|
| **1. A pan fire keeps getting air** | nothing fast stops the fan; at Medium it feeds a fire of about 14 kW | A bead sensor in the exhaust stops the fan at more than 2 K/s rise or above 100 C. A comparator on the board cuts the motor at about 110 C even if the firmware hangs. A broken or missing sensor counts as "hot". Calculated reaction: 5.3 s for gas 150 K hotter, 3.3 s for 300 K hotter. With the fan off about 0.7 kW remains (audit calc). The aim of 3 s is only nearly met |
| **2. Handle too small** | 9.8 gap, 4.8 overhang | 13.0 gap, 14.0 overhang |
| **3. Twisting a stuck lid frees the hot glass** | same movement opens the lock | The lock can only be reached from below, with basket and filter out, and needs a pressed tab plus a turn. Twisting the head on a stuck lid just slips: on the pan at about 0.9 N m, or between body and glass at about 2.4 N m (calc) |
| **4. No room for the battery to swell** | less than 1 mm | 1.1 mm over 5.2 mm thick cells = 21 % (cell maker's rule: 15 %) |
| **5. Lid slides off the pan** | flat underside | Four steps, each 2.0 high: the lid can move only a few millimetres before a step meets the pan |

Point 1 brings back one temperature sensor. **Temperature sensing was struck on 28 November to save cost, so the founder has to confirm it returns** (about USD 0.30 in the product, est.).

### How hot things sit

| Place | Temperature, C | Material, and does it take it |
|---|---|---|
| Rim on the pan | 154, 182 on a very hot pan | silicone, good for 200 and more |
| Basket plate | 92 to 117, 128 with a leaky rim | metal |
| Filter | 77 to 88, 116 with a leaky rim | polyester cloth softens above about 100: as in r4, the leaky case is the limit |
| Filter cap | 86 at the top; its skirt perhaps 100 to 115 (est.) | prototype nylon: carries little load there, acceptable for tests; it burns, so no unattended use. Product PPSU: V-0, softens above 200 |
| Exhaust, vanes, bodies | 55 to 73, exhaust air 84 at worst | nylon and PBT |
| Wheel on the motor bell | about 75 | nylon; creep to be tested (risk 3) |
| **Battery pocket, Low / Medium / High** | **57 / 53 / 52** (calc) | r4: 56 / 53 / 53. Fan stops at 58; cells are rated to 60 |

**Why one board now works.** The audit warned that all electronics in the head would push the battery to 59 to 65 C. Three things avoid that (calc with a model that gives r4's own temperatures within 1.3 K):

- **Two cells in series give 7.4 V, so the 9 V step-up is not needed.** Less heat at the board: 0.54 W at Medium instead of 0.96 W.
- **The foam pad with foil halves the heat from below.** Without it, Low reaches 59.7 C and fails.
- The head is wider, so it sheds more heat.

Low is the tightest case, because little air moves. r4's rule stays: Low switches up to Medium when the cells reach 55 C. In practice a long cook on Low will end on Medium.

Running time (calc): 2.4 / 1.5 / 0.7 h against 2.0 / 1.2 / 0.7 h. High is no longer limited by the battery current.

## 6. How it is made, and what it costs

### The same shapes at JLC

| Shape | Prototype | What to watch |
|---|---|---|
| Lower and upper body, filter cap, wheel, top cap | MJF PA12, dyed black | walls 1.5 or more; ask for bead-blasting on the visible faces |
| Filter ring | MJF TPU | |
| Basket | machined 6061 from a 10 mm plate; or 316L print with walls and holes of 1.5 or more | the slot width of 1.5 is chosen so that both work |
| Board | one 4-layer board, assembled, sealed USB-C | |
| **Rim and glow seal** | JLC offers no silicone casting as far as I found | print the mould segments at JLC, pour two-part silicone at home (food-contact grade for the rim). Or buy the glass with its rim |

"Everything outsourced" (brief 10.54) is therefore met except for this one pour. The way round it is the glass factory: universal glass lids with stepped silicone rims for 11 to 12.5 in pans are sold in shops, so factories make them. Whether one will fit our glass is UNCONFIRMED.

### One prototype (all est., USD)

| Item | Low | High |
|---|---|---|
| Glass sample (No. 1) | 60 | 750 |
| Silicone and moulds for rim and glow seal | 60 | 110 |
| Printed parts (4, 5, 9, 10, 11, 21) | 70 | 240 |
| Basket | 60 | 280 |
| Board, two assembled | 200 | 290 |
| Motor, two | 44 | 44 |
| Cells, pads | 25 | 40 |
| Filter disc, mesh | 25 | 55 |
| Screws (three packs), O-ring, sensor | 23 | 50 |
| **Total** | **567** | **1,859** |
| r4, same basis | 2,500 | 4,900 |

About 62 to 77 % less. Most of it comes from the seven machined parts of r4's lower lid (USD 945 to 2,100), of which only the basket is left. Without the glass, whose price nobody knows yet, it is about USD 510 to 1,110.

### The product, materials for one lid at 1,000 a year (all est., USD)

r4 itself was never costed as a product. The comparison is with the earlier product design (`docs/BOM_and_cost.md`, section 4).

| Group | Earlier design | Concept B | Why |
|---|---|---|---|
| Glass | 3.35 | 3.35 | same |
| Rim | 3.64 | 3.30 | no steel band; more silicone |
| Hub, nut, gaskets | 2.26 | 0.08 | one O-ring |
| Basket with mesh | 4.73 | 2.90 | a flat plate, no wall |
| Filter | 3.06 | 1.50 | no hard frame, one maker |
| Plastic bodies, guard, light | 4.44 | 4.65 | fewer parts; the cap is dearer (PPSU) |
| Fan | 4.50 | 4.50 | same |
| Electronics | 9.01 | 5.90 | one board, no flex cable, no step-up |
| Battery | 3.92 | 2.90 | two standard flat cells |
| Sensor, screws, pads | - | 0.48 | |
| Packaging | 3.40 | 3.20 | |
| **Materials** | **42.31** | **32.76** | **-23 %** |

- With the same factory surcharge as before (x 1.28), that is about USD 42 instead of 54 ex works.
- Moulds: the earlier total was USD 99,800. The hub and nut tool (11,000) falls away; I expect the rest to balance out, so about 85,000 to 90,000 (est.).
- The electronics saving rests on my estimate of the smaller board and is the least certain line.

## 7. What it gives up, and the three biggest risks

**Given up against r4**

- **Quick removal of the fan unit.** In r4 you twist it off from above. Here the basket and filter come out first (about 30 seconds, est.). This is the price of safety point 3.
- **The play-free lock.** Expect a few tenths of soft movement on the O-ring.
- **A quarter of the filter cloth** and about 3 g of carbon. Filter life may be shorter (UNCONFIRMED).
- **A metal filter cap.** The nylon prototype cap can burn; only the PPSU product cap is self-extinguishing.
- **One seat height for all pans.** The top now sits 2 mm higher or lower per pan size.
- **Easy access to the electronics.** To reach the motor you lift board and cells out.

**Risks, and the test that settles each**

| | Risk | Test | Pass |
|---|---|---|---|
| 1 | **The rim.** Nobody has offered to make one for a single lid, and soft steps may leak or droop (calc: 0.9 mm on a 12.5 in pan) | Pour one rim in a printed mould, fit it to any 281 mm lid or a disc, set it on 10, 11, 12 and 12.5 in pans, measure the leak. At the same time ask the glass factory for glass with rim | under 0.1 L/s, never above 0.25; lid stays within 3 mm of centre |
| 2 | **Clamping the glass between two plastic parts.** If the click fails, the cap falls or the nozzle gap drifts and the glass fogs | Print parts 4 and 9, clamp the real glass, measure the gap at 12 places, lift with 45 N, twist with 5 N m, do 200 lock cycles. Repeat the computer flow run with the new slot and filter space | gap 1.8 to 2.2; no slip of the latch; weakest suction 5 Pa or more at Low |
| 3 | **Heat: battery at Low, and the nylon wheel on the warm motor.** The pocket is only 1 K below the stop | Printed head with dummy cells and heaters, 60 minutes each at Low and Medium over 80 C and 72 C air; wheel 10 h at High in 80 C air, then check balance | pocket 58 or less without switching up; wheel moved less than 0.1 |

**Smaller open points**

- Two cells with their own protection circuits in series: when one circuit opens it sees the voltage of both. The maker must confirm it is rated for that; otherwise buy a ready-made two-cell pack.
- A 100 x 4 silicone O-ring is a stock size, but food-contact approval for that exact ring is UNCONFIRMED. The ribs can also be drawn for 100 x 3.5 or 100 x 5.
- The small pocket behind the upper lip of the exhaust cannot be moulded straight. It must be filled or opened for the product tool.
- An even glow through a silicone ring has not been tried. 18 to 24 small LEDs are planned.
- 36 vanes near an 11-blade wheel can whistle. Listen to the first print.

**A tempting next step, not taken:** with the carbon plug and the hub gone, the drum could sink about 5 mm, to about 121 mm on the pan. The exhaust would then sit only 14 mm above the air-in gap, which needs its own flow run.

**Looked at and dropped:** battery in the neck (7 mm lower, but it would sit at 57 to 62 C); motor in the lower body (its wires would cross the exhaust); a bar handle (one more part, and higher).

## Sources

- Project: `R5_audit.md`; `docs/BOM_and_cost.md` 4 and 5; `proto/PROTO_BRIEF.md` 10.54; `proto/research/R12`.
- Cells: [Jauch LP523450JU](https://www.datasheets.com/jauch-quartz-gmbh/lp523450ju-pcm-2-wires-70mm) (52 x 34 x 5.2, 1,000 mAh; its temperature rating is UNCONFIRMED); [EEMB LP503450](https://www.eemb.com/product-138) (950 mAh, -20 to 60 C).
- Charger chip for two cells: [Injoinic IP2326](https://www.lcsc.com/product-detail/C2832094.html), about USD 0.29.
- Carbon sheet: [Ahlstrom cabin air sheet](https://www.ahlstrom.com/globalassets/products/filter-media/cabin_air_sell_sheet_a4_2022_web.pdf) (167 g/m2 carbon; 1,900 L/m2s at 200 Pa).
- Steel print limits: [JLC3DP 316L](https://jlc3dp.com/help/article/202-316L-Stainless-Steel).
- O-rings: [RS 100 inside, 108 outside](https://uk.rs-online.com/web/p/gaskets-o-rings/0772164); [Global O-Ring 100 x 3.5](https://www.globaloring.com/wp-content/uploads/2025/12/Product-Drawing-S3.50X100_1317442.pdf).
