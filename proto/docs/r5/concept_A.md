# Concept A: the fewest parts

STATUS: complete. This is a concept, not a released design. Nothing in r4 was changed. "est." = estimate, "calc" = worked out by `concept_A_checks.py` in this folder, "UNCONFIRMED" = nobody has checked it. No supplier has quoted anything here. Drawing: `concept_A_section.svg` (to scale; the numbers in the balloons are the part numbers below).

## 1. The idea in five lines

1. **The glass is squeezed between two parts, like the knob on a saucepan lid.** The fan unit has a tube that goes down through the glass hole; the filter cap twists onto that tube from below. This one joint replaces the hub, the nut, the twist-lock with its plungers, and the cartridge lock.
2. **The filter cap is also the air nozzle.** Its 12 small ribs touch the glass and set the 2.0 mm gap on any glass.
3. **The upper half is two printed parts that click together inside the exhaust slot,** so the joint cannot be seen and needs no screws.
4. **One circuit board beside the battery, one white top part** that is lid, light and button at once.
5. **One silicone rim** pulled over the glass edge replaces two metal rings, three soft parts and 12 screws.

**Result: 16 kinds of part, 21 pieces, 6 hidden screws, about 15 build steps** (r4: 73 kinds, 147 pieces, 59 fasteners, 84 steps). The audit's target was 20 to 25 kinds, 25 to 35 pieces, 8 fasteners or fewer and 20 steps or fewer.

### What it looks like

- **A black form in one piece:** low round drum, slim neck, round flat head. There is no joint line on it, because drum roof, neck and head are one part.
- **Exhaust:** one even dark line, 4 mm high, all the way round the drum. Twelve thin fins stand 4 mm behind the edge, evenly spaced, so the line reads as unbroken. No columns, no caps.
- **Second line:** the fresh-air gap at the foot of the drum (5.4 mm), as in r4.
- **Light:** the white top part shows only as a flat white disc with a 45 degree edge. The front half of that edge glows: one bar for Low, two for Medium, three for High. In the product the top is smoked clear plastic that looks black until it lights.
- **Button:** a shallow round dish, 28 mm across, on the front part of the top, 0.7 mm below the surface. It is part of the top: no gap, no wobble, and a table or drawer does not press it.
- **USB-C:** a small dark opening on the left side of the head.
- **Grip:** a real knob, 82 mm across, with 12 mm of finger height and 19 mm of depth under it (r4: 9.8 and 4.8).
- **Screws:** none visible, also not from below. All six are inside the closed fan unit.

## 2. The parts

| No. | Part | Pcs | Prototype | Product | What it does | How it is held |
|---|---|---|---|---|---|---|
| 1 | **Glass dome** | 1 | r4 drawing unchanged: dia 281, 3.0 mm, hole 92 (the quote request that is already out stays valid) | same factory | see the food; carries the lid | squeezed between 7 and 4 through 3 |
| 2 | **Silicone rim** | 1 | rim taken from a shop "universal" lid, or cast in a home-printed mould (section 6) | moulded silicone, fitted by the glass factory | pan seal, 10 to 12.5 in; centring fins; soft edge | groove stretched over the glass edge |
| 3 | **Hole grommet** | 1 | cast with the rim; else a U-shaped silicone edge strip, cut to length | moulded silicone, fitted by the glass factory | cushion, spring and air seal at the glass hole | sits over the hole edge |
| 4 | **Filter cap** | 1 | MJF nylon PA12 | PPSU plastic without fibre (dishwasher-safe) | wall between fresh air and fume; floor of the air slot; 2.0 mm nozzle; clamps the glass; holds filter and basket | 30 degree twist onto the tube of 7, with a click |
| 5 | **Filter** | 1 | sample pieces from a filter maker | same | pleats with a carbon layer in the cloth, soft moulded ring round it: smoke filter, smell filter and seal in one | lies in the basket, pressed against the cap |
| 6 | **Basket** | 1 | spun stainless cup, 0.4 mm, laser holes; fall-back: printed 316L steel | drawn stainless cup, laser holes | grease catcher, drip dish, first flame barrier, low fume entry | 15 degree twist on the cap (three dents in its wall) |
| 7 | **Fan floor** | 1 | MJF nylon PA12 | PBT plastic without fibre, V-0 grade | outside skirt, fan inlet with finger grille, lower lip of the exhaust, six feet on the glass, tube through the hole | six snap legs of 8 |
| 8 | **Body** | 1 | MJF nylon PA12, black | PBT, V-0 grade; tool with two side slides | drum roof, exhaust fins, motor seat, neck, head with grip | carries everything |
| 9 | **Fan wheel** | 1 | MJF nylon PA12 | moulded, supplied on the motor | suction; its hub cup is now part of it | two screws 11 into the motor |
| 10 | **Motor** | 1 | r4 motor (2004 size, 1800 KV) | same class | turns the wheel | four screws 11 |
| 11 | **Screw M2 x 4** | 6 | one shop pack | same (4 in the product) | 4 for the motor, 2 for the wheel | - |
| 12 | **Thermal cut-off, 115 C** | 1 | bought bimetal switch, 20 x 7.4 x 3.6 mm, on two wires | same | cuts the fan supply in a fire | clip in the roof of 8 |
| 13 | **Battery** | 1 | r4 pack, 1,920 mAh, 60 C grade | same class | energy: 2.0 / 1.2 / 0.7 h | stuck on 14, plugged into 15 |
| 14 | **Battery tape** | 1 | foam tape 1 mm, cut with scissors | die-cut pad | holds the battery, stops rattle | sticky |
| 15 | **Circuit board** | 1 | one 4-layer board, parts on both sides | same | charging, control, 9 V step-up, motor driver, button, lights, sealed USB-C socket | lies on ledges of 8, pressed down by 16 |
| 16 | **Top** | 1 | SLS nylon, white | smoked polycarbonate, V-0 grade | closes the head; spreads the light; button | snap edge; a coin slot inside the USB opening opens it |

**Totals**

| | r4 | Concept A | Change |
|---|---|---|---|
| Kinds of part | 73 | **16** | -78 % |
| Pieces | 147 | **21** | -86 % |
| Made for this product (glass, filter and boards counted) | 32 | **11** (No. 1 to 9, 15, 16) | -66 % |
| Circuit boards | 2 | **1** | |
| Fasteners | 59 | **6**, one kind, hidden | -90 % |
| Pieces cut to size by hand | about 38 | **1** (the tape) | |
| Build jigs and templates | 14 | **0** (one mould only if the rim is cast) | |
| Mass | 1,456 g | **about 1,100 g** (est.) | -24 % |

In the product the glass arrives with rim and grommet fitted, and the wheel arrives on the motor: then **13 kinds and 16 pieces** on the assembly line.

### Every r4 part and where it went (73 kinds)

| r4 parts | Now |
|---|---|
| M-D01 glass | No. 1, unchanged |
| M-D02 seat ring, M-D05 top ring, S1 pan silicone, S2 seat gasket, S3 edge tube | merged into No. 2 |
| BP-17 twelve rim screws | gone: nothing to clamp |
| M-H01 hub | merged into No. 7: the tube of the fan floor goes through the glass itself |
| M-H02 clamp nut | merged into No. 4: the filter cap is the nut |
| G1 hub gasket, S7 spring ring, G2 nut gasket, G6 centring band | merged into No. 3 |
| Lock screw M3 (lid) | gone: a springy tongue on the tube clicks into the cap |
| M-C01 cap | No. 4; its chimney became the tube of No. 7 |
| M-C02 nozzle ring, S4 ring pads | merged into No. 4: 12 ribs that touch the glass |
| M-K01 basket, BP-28 mesh sleeve, S5 cord | merged into No. 6: one cup with 1.0 mm holes and dents for the twist |
| M-C10 frame, M-C11 grid, G11 lip, BP-05 pleats, BP-06 carbon block, BP-06 carbon cloths | merged into No. 5 |
| M-FW01 lower drum, M-F01 guard, M-F02 pilot sleeve | merged into No. 7; small play is allowed and the grommet takes it up |
| BP-57 guard ring, BP-72 plungers, M-F04 plunger plugs | gone: no loose guard, no second twist-lock |
| M-S01 sleeves, BP-16 column screws, BP-70 column inserts, M-F05 screw caps | gone: six fins of No. 8 are snap legs |
| M-T01 drum top, M-G01 head base | merged into No. 8 |
| BP-70 collar inserts, collar screws with washers, M-S02 spacers, BP-57 floor washers | gone: neck and head are one part |
| BP-50 motor, motor leads | No. 10, leads plug straight into the board |
| BP-59 motor screws, cup screws | No. 11, one kind |
| M-FW02 wheel, M-FW03 hub cup | merged into No. 9 |
| M-FW05 clamp ring, clamp screws | gone: no cup |
| M-T02 hat, BP-30 thermal pad, fan-board screws, BP-42 neck pads | gone: no board in the hot neck |
| M-E01 head board, M-E02 fan board | merged into No. 15 |
| Six-wire cable, supply wires, link plug | gone: one board |
| Wire link in J3 | replaced by No. 12, the part it stood in for |
| BP-56 sponge disc, M-G05 heat plate, head silicone ring | gone; No. 14 is all that lies under the battery |
| BP-52 battery, battery wires | No. 13 |
| BP-71 post inserts, tray screws | gone: the top holds the board |
| M-G06 light tray, M-G08 windows, M-G02 head cap, M-G03 button | merged into No. 16 |
| M-G09 latch bolt | gone: snap edge |
| M-G07 USB cover | gone: sealed socket |

## 3. The stack, the air and the dirty parts

### 3.1 Height (z = 0 at the glass top at the hole; pan rim at z -73)

| Layer | mm | z at its top |
|---|---|---|
| Glass and rim | 73.0 | 0 |
| Drum (roof 2.0 thick, 0.5 more than r4) | 27.5 | 27.5 |
| Finger gap | 12.0 | 39.5 |
| Head floor | 1.5 | 41.0 |
| Battery tape | 1.0 | 42.0 |
| Battery | 10.5 | 52.5 |
| Room to swell | 1.6 | 54.1 |
| Top | 1.2 | 55.3 |
| **Above the pan rim** | **128.3** | limit 133; r4 127.6; plain sum of the worst cases 131.4 (est.) |

It is 0.7 mm taller than r4. All of that, and more, went into the grip (+2.2 mm) and the battery's room (+0.8 mm). Diameters: rim 329, drum 123, neck 44, head 82, basket 148.

**The head is not stacked any more.** The battery is moved 8 mm to the back; the board is D-shaped and lies in front of it, at the same height. That saves the 2.5 mm a board on top would need. The board area is small: about 13 cm2 per side for an estimated 130 parts (r4: 180 on two boards). Fall-back: a round board over the battery, 130.8 mm in all, still under the limit.

### 3.2 Air path

| Place | r4, to keep (cm2) | Concept A (cm2, calc) |
|---|---|---|
| Fresh-air gap at the drum foot | 19.5 | 19.3 |
| Way in under the drum, six feet | 17.7 | 22.5 |
| Ring between tube and grommet | 12.4 | 17.2 |
| Turn into the air slot | 16.8 | 17.2 |
| Air slot (the glass is now its roof) | 18.5 | 23.4 or more |
| **Nozzle, 2.0 mm at r 76** | **9.2** | **9.2**, same lip, same ribs |
| **Fume entry, same cone (r 41 to 50, z -36 to -43)** | **12.9** | **13.2**, about 1,700 holes of 1.0 mm |
| Fan inlet grille | 23.1 | 24.5 |
| **Exhaust slot, 30 degrees up** | **13.8** | **13.7** at the fins |

- The shapes that decide the clear glass (nozzle, basket cone, 30 degree slot, height of the slot over the inlet) are taken over. **Two shapes differ from the flow study:** the nut no longer hangs in the air slot (more room, so slower air before the nozzle), and the basket wall steps in by 3.5 mm under the filter. Both should be small; neither was simulated.
- **Filter resistance:** r4 spends 59 Pa on pleats and carbon block at Medium. The new filter has 660 cm2 of cloth at 4 mm pleat spacing; at an estimated 26 Pa per 5.33 cm/s it needs about 38 Pa (calc). So about 20 Pa are left for a denser cloth.
- **Joint between tube and cap:** a leak there can only pull clean fresh air into the clean side. It costs about 3 % of the fan flow in the bad case (calc: 1 % at the joint, 2 % at the slot round the tongue). The seal that matters, round the filter, is the filter's own soft ring, pressed between basket and cap.

### 3.3 Filter and washing

- **Change the filter:** twist the basket off, lift the filter out, lay a new one in, twist the basket on. No tool. The carbon is in the cloth, so there is nothing else to change.
- **Wash the basket:** same first move, then dishwasher.
- **Wash glass, rim and cap:** turn the lid upside down onto its flat head, take basket and filter out, press the tongue inside the tube, twist the cap off, lift the glass off. Glass with rim, cap and basket go into the dishwasher. The fan unit stays dry and is wiped; it has no opening on top.
- Basket and cap unlock in opposite directions, so opening one cannot loosen the other.

## 4. How it goes together

| Step | What | Tool |
|---|---|---|
| 1 | Push the cut-off into its clip; press its wires into the groove of the drum roof and up the neck | fingers |
| 2 | Feed the motor's three wires up the neck; set the motor in its seat | fingers |
| 3 | Four screws from the head side through the floor hole into the motor | small hex key |
| 4 | Wheel onto the motor, two screws from below; spin it by hand | small hex key |
| 5 | Press the fan floor onto the six snap legs until all click | hands |
| 6 | Tape into the head, battery onto the tape | scissors |
| 7 | Push five wires into the board's terminals (three motor, two cut-off) | fingers |
| 8 | Lay the board on its ledges; plug in the battery | fingers |
| 9 | Test: button, lights, fan, charging | - |
| 10 | Press the top on | hands |
| 11 | Pull the rim over the glass edge (warm water helps) | hands |
| 12 | Press the grommet over the hole edge | hands |
| 13 | Stand the fan unit on its head; lay the glass over the tube | hands |
| 14 | Filter cap on, turn until it clicks (about 1.4 N m, calc) | hands |
| 15 | Filter in, basket on; smoke test on a pan | hands |

**15 steps, one hex key and scissors, no glue, no soldering, no waiting time.** An evening's work. If the rim is cast at home, add one evening and one night for the mould, once.

| What can go wrong | What stops it |
|---|---|
| Two motor wires swapped: the fan turns backwards | firmware setting, found at step 9; nothing breaks |
| Cut-off wires in a motor place | five places in one row, cut-off places marked and set apart; the board can check that circuit before it starts |
| Snap leg not home | the exhaust slot is visibly uneven; six windows underneath show the hooks |
| Battery plug reversed | keyed plug; the polarity must still be measured once, as in r4 |
| Filter forgotten or upside down | marked TOP, but it seals and works either way round; without a filter the motor current changes, which the firmware can report |
| Cap not turned home | two marks line up and the tongue clicks; until then the glass is loose in the hand |
| Screws too long for the motor | one length only, M2 x 4; the thread depth of the motor is UNCONFIRMED (r4 gate) |

## 5. Safety and heat

### 5.1 The five findings

| Finding | Answer in concept A |
|---|---|
| **1. Nothing fast stops the fan in a pan fire** | Two stops, one extra part. **(a) Cut-off, No. 12:** a switch in the exhaust that breaks the supply of the motor driver, with no software in between. If the exhaust jumps to 200 to 300 C it opens after about 6 to 12 s, at 160 C after about 19 s (calc). **(b) The fan is its own thermometer:** hot gas is thin, so at the same speed the motor needs 18 % less torque at 150 C and 27 % less at 200 C (calc). The controller sees this in the motor current and stops. The filter's own heat delays both by about 9 s (calc). After a stop the controller stays off until the button is pressed, also when the switch closes again. UNCONFIRMED until a fire test |
| **2. Grip too small** | Knob 82 mm across, finger room 12 mm high and 19 mm deep all round. A shape, not a part |
| **3. Twisting a stuck lid frees the glass** | The only joint sits inside the lid, under the glass. It opens only after basket and filter are out and the tongue is pressed. The clamp holds the glass with about 2.0 N m, the lid turns on a pan at about 1.1 N m, so the lid moves first. The most the glass could put on the tongue is about 26 N or 1.8 MPa (limit 12) (calc) |
| **4. Battery needs room to swell** | 1.6 mm free above it (r4 0.84); nothing presses on it |
| **5. Lid slides off a pan** | Three soft fins, 3 mm high, at r 132, 143.5 and 154.5, and an edge at r 163. Each common pan size (rim at r 128, 139, 149, 158) sits just inside one of them and can move 4 to 5.5 mm. The flat seal is wide enough for that (r 122 to 163). A fin that lands on a pan rim of an odd size folds flat (est.) |

### 5.2 Heat

| Part | How hot in use | Material limit |
|---|---|---|
| Silicone rim | 154 C, 182 C on a 260 C pan [flow study] | silicone 230 C |
| Basket | 92 to 117 C, 128 C with a leaky rim [flow study] | steel |
| Filter | 77 to 88 C, 116 C with a leaky rim [flow study] | cloth softens above about 100 C, as in r4 |
| Filter cap | 86 C; 102 C on a 260 C pan [r4 figures] | PA12 about 100 to 110 C, prototype only just; PPSU about 180 C (product) |
| Tube, grommet, air slot | 36 to 41 C | any |
| Fan floor, drum roof | 68 to 80 C | PA12, PBT |
| Motor | 82 to 92 C (calc; r4 by the same model 83 to 90) | magnets 150 C; the nylon seat stays under 100 C |
| Circuit board | 68 to 80 C on average, more under the driver | parts 105 to 125 C; USB socket 85 C: keep it away from the power corner |
| **Battery, clean filter** | **57 / 55 / 57 C** at Low / Medium / High (r4 by the same project model: 56 / 53 / 53) | fan stops at 58 |
| **Battery, worn filter** | **59 / 58 / 57 C** (r4: 57 / 55 / 53) | **at the limit** |

**The one-board question** (the audit asks to settle it first). The audit expected 59 to 65 C. The project's own heat model gives less, for two reasons. The air round the head carries heat off better than the audit assumed (about 10 on the side and below and 25 W/m2K on top, from the gas study; in all about 0.25 W per degree, so the extra 0.8 W at Medium costs about 3 K). And the board lies beside the battery, so its heat goes mostly into the outer wall; in r4 the hot fan board sits right under the battery and puts 0.5 W straight into it. So one board in the head works on paper, with **3 K in hand on a clean filter and none on a worn one** (range of the model: 55 to 59 C). Two things help and are not counted: the new filter needs less pressure (less motor heat), and the r4 rule that goes from Low to Medium when the battery passes 55 C. If the test shows too little margin, a motor of the same size with 2,900 KV can run straight from the battery: no 9 V step-up, about half the electronics heat (est.), battery 53 to 56 C (calc). That needs another driver chip.

## 6. Cost (all estimates, no quotes)

### 6.1 One prototype

| Item | r4, USD | Concept A, USD | Why |
|---|---|---|---|
| Glass dome | 60-750 | 60-750 | same drawing |
| Rim | 390-700 | 20-120 | shop lids with a stepped silicone rim for 10 / 11 / 12 in exist (one seen at USD 59, others cheaper, est.); use that rim if it fits our glass, UNCONFIRMED. Else printed mould plus 0.5 kg of food-grade silicone |
| Hub, nut, gaskets, special tools | 260-450 | 5-15 | grommet only |
| Cap, nozzle ring | 155-310 | in printed parts | |
| Basket | 300-800 | 60-250 | single spun piece with a simple wooden or printed form, or 316L print (60-200) |
| Filters, three | about 176 with mesh and carbon | 60-200 | sample pieces from a filter maker |
| Printed parts | 90-220 | 104-264 | five designs, two sets |
| Small machined and cut metal, upper lid | 220-520 | 0 | none left |
| Boards | 365-480 | 230-330 | one design, two assembled |
| Motor (2), battery, cut-off, tape, screws | 61 plus 174 for fasteners | 83-89 | |
| Rest of r4's bought list (sheets, sealants, cables, keys) | about 400 | 0 | not used |
| **Whole order** | **about 2,500-4,900** | **about 620-2,020** | **roughly 60 to 75 % less** |

Without the glass, whose price is open in both, it is about 560 to 1,270 against 2,440 to 4,150. All printed parts, the board and the steel print can be ordered from JLC. Not from JLC: glass, silicone, filter, spun basket, bought parts.

### 6.2 One product at 1,000 pieces

Base: the project's earlier moulded design, USD 42.31 of material (`docs/BOM_and_cost.md` 4). r4's metal rings were never meant for production.

| Line | Earlier design | Concept A | Reason |
|---|---|---|---|
| Glass | 3.35 | 3.35 | same |
| Rim (and steel trim band) | 3.64 | 3.20 | more silicone, no trim band |
| Hub, nut, gaskets | 2.26 | 0.20 | grommet only |
| Basket and mesh | 4.73 | 3.30 | no second mesh, no welded ring |
| Cartridge | 3.06 | 1.80 filter + 1.40 cap | the cap stays with the lid, so **the replacement filter costs 1.80 instead of 3.06** |
| Lower drum and guard | 1.46 | 1.30 | grille moulded in |
| Drum cap, head, light | 2.98 | 1.30 body + 0.55 top | two parts, no metal plate |
| Fan | 4.50 | 4.50 | same |
| Boards | 7.64 | 6.00 | one board |
| Flexes, sensors, fixings | 1.37 | 0.36 | cut-off, tape, screws |
| Battery | 3.92 | 2.90 | flat pack, smaller |
| Box | 3.40 | 3.40 | same |
| **Material** | **42.31** | **33.56** | **-21 %** |
| **Leaving the factory** (project formula, labour 2.20 instead of 3.00) | **54.31** | **about 43** | **-21 %** |
| **Tools, one time** | **99,800** | **about 70,000** | no hub, nut, guard, trim band, light and honeycomb tools; the body's tool gets two slides |

## 7. What it gives up, and the three biggest risks

### 7.1 Given up against r4

- **The fan unit no longer comes off with one twist.** To wash the glass, basket and filter come out first. That is the price for one safe joint.
- **The second, finer flame and grease mesh.** 1.0 mm holes catch less fine grease than r4's double 40-mesh; the filter will load faster (UNCONFIRMED how much).
- **Contact time of the carbon:** about 6.5 ms instead of 12 ms (calc), with a similar mass (about 16 g at 250 g/m2, est.). Smell removal may be weaker.
- **About 2 to 4 K of battery margin.**
- **Light only on the front half** of the head, because the board ends there.
- **Repair:** the motor sits behind six snaps instead of screws. The battery stays easy to reach.
- **The two finished r4 boards.** They must be merged into one new layout.

### 7.2 The three biggest risks

| Risk | Why it matters | Test that settles it |
|---|---|---|
| **1. Battery heat with the board in the head** | calc says 55 C at Medium, 58 C with a worn filter, and the fan stops at 58 C | Print body, fan floor and top (about USD 35 to 90). Put a dummy battery and two resistors on a D-shaped plate in the head: 1.1 W, then 1.6 W, then 2.2 W. Run r4's motor from a bench supply on a 230 C pan for 60 minutes at each speed. **Pass: 55 C or less at Medium with 1.6 W** |
| **2. The one-piece silicone rim** | it is seal, glass holder and visible edge in one; nobody has offered it for 281 mm glass; without a metal ring it can sag or lift. At 1.5 L/s of leak the glass wash fails | Buy one shop lid with a stepped rim for 10 / 11 / 12 in, measure its glass groove, try the rim on a printed 281 mm ring. Then close the lid on four pans and draw air through it: **pass: 0.3 L/s or less at 12 Pa, and a 20 N sideways push does not take the lid off** |
| **3. The clamp through the glass sets the nozzle** | printed cap (can bow 0.3 to 0.8 mm), soft grommet, plastic under load at 86 to 102 C. If the 2.0 mm gap drifts, the glass fogs | Print fan floor and cap; clamp them on an acrylic or metal copy of the dome. Measure the gap at 12 places with a 2.0 mm drill shank, new and after 50 h at 100 C in an oven. **Pass: 1.85 to 2.15 mm everywhere, tongue still clicks.** Then a smoke test on the glass |

**Next in line:** a filter maker for a 143 mm round pleated piece with carbon cloth and soft ring in sample quantity (three web searches found possible makers, no exact match); the fire test of cut-off and torque watch; the button skin (0.6 mm: about 8 N to press flat, about 3 to 4 N with a ring fold, est.; order three thicknesses); whether about 130 parts fit on the D-shaped board.

### 7.3 If only one idea is taken over

Take the joint: **tube through the glass, cap as the nut.** It replaces 12 kinds of r4 part with one, the grommet (gone: hub, nut, four soft hub parts, lock screw, pilot sleeve, plungers, plugs, nozzle ring, ring pads), answers safety finding 3, and works with any head and any rim.

## Sources

`R5_audit.md`; `concept_A_checks.py` (areas, stack, heat, loads, mass, cost); `proto/docs/P1_r2_checks.py` (heat and motor model, used unchanged); `proto/docs/P1_architecture_r2.md` 4 and 5.7 to 5.9; `proto/cad/p1/params.py`; `analysis/cfd/fix/fix_final.md`; `proto/research/R1`, `R4`, `R7`, `R12`; `docs/BOM_and_cost.md` 4 to 6. Web, 31 December 2026, search-result text only: stepped-rim shop lids ([10 / 11 / 12 in](https://www.homedepot.com/p/Numhew-12-in-Universal-Tempered-Glass-Pot-Lid-with-Heat-Resistant-Silicone-Rim-for-10-in-11-in-12-in-Dia-Pots-and-Pans-J1E7N7N2/334726555), [three-step rim, 9.5 to 11 in](https://www.ikea.com/us/en/p/klockren-lid-glass-dark-gray-70635512/)); thermal cut-offs, normally closed, [110 C](https://www.neweggbusiness.com/p/9B-30D-007Z-001B7) and [115 C](https://www.newegg.ca/p/30D-007Z-001C3).
