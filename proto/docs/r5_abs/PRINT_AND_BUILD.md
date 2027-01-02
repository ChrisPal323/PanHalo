# The lid printed in ABS: printing, building, using

**Read this first**

- **Nothing here has been printed or built yet.** Every fit was checked in the computer model only. Forces and strengths are calculated.
- **Not for a hot pan.** ABS goes soft at about 100 °C. Use this lid cold, on a cold pan, to show and try how it works.
- **Not food safe.** Do not cook or serve food under it.
- The circuit board has never been built, and its program (firmware) is not written. Without it there is no light, no fan and no charging. Everything mechanical works without the board.
- **Do not connect the battery until the program is loaded.** A board without its program empties the cells within days and cannot charge them again (step 10).

## 1. What to print

18 files, 22 pieces, cut to fit a Creality K1 (bed 220 x 220 mm): the dome is four quarters and the pan rim is four quarters. **Print A1, A17, A2 and A18 twice each** and every other file once. In the package the files are in `1_Print_files`, and those four have `_PRINT-TWICE` at the end of their names (in the repository: `proto/cad/r5_abs/out/stl/`, without that ending).
Every file already lies the right way on the bed: **do not turn it**. Time and weight are PrusaSlicer estimates with the brim included; your printer will differ.

| File | Print | How it lies on the bed | Walls | Infill | Brim | Time | Weight | Breakaway piece |
|---|---|---|---|---|---|---|---|---|
| A1 dome quarter a | **2** | standing on its flat cut face, 140 high | 4 | 30 % | **15 mm**, outside only | 5 h 27 each | 61 g each | thin sheet under the edge of the hole; two fins on the hollow side |
| A17 dome quarter b | **2** | as A1 | 4 | 30 % | **15 mm**, outside only | 5 h 26 each | 61 g each | as A1 |
| A2 rim quarter with catch | **2** | upside down, flat top on the bed | 3 | 15 % | **none in the slicer**: it is in the file | 2 h 49 each | 34 g each | three thin strips round the part: its brim |
| A18 rim quarter, plain | **2** | as A2 | 3 | 15 % | **none in the slicer**: it is in the file | 2 h 48 each | 34 g each | as A2 |
| A3 spring ring | 1 | upside down | **8** | 30 % | none | 0 h 48 | 7 g | none |
| A4 cap floor | 1 | upside down | 4 | 30 % | none | 3 h 30 | 45 g | none |
| A5 cap chimney | 1 | upside down | 4 | 30 % | 5 mm, outside only | 1 h 40 | 18 g | two thin strips in the brim, in front of the two teeth |
| A6 filter frame | 1 | upright | 4 | 30 % | none | 1 h 42 | 17 g | none |
| A7 grease screen | 1 | flat | 4 | 30 % | none | 1 h 35 | 8 g | none |
| A8 basket | 1 | upright | 4 | 30 % | none | 4 h 54 | 55 g | none |
| A9 tube and skirt | 1 | upside down | 4 | 30 % | none | 2 h 54 | 33 g | none |
| A10 vent plate | 1 | upright | 4 | 30 % | none | 3 h 57 | 39 g | none |
| A11 roof and neck | 1 | upright | 4 | 30 % | none | 3 h 19 | 39 g | small round piece under the motor seat |
| A12 head bowl | 1 | upright | 4 | 30 % | none | 1 h 54 | 21 g | none |
| A13 fan wheel | 1 | upside down | 4 | 30 % | none | 1 h 25 | 12 g | round grid in the middle cup |
| A14 top plate with button | 1 | upside down, top face on the bed | 4 | 30 % | none | 1 h 22 | 14 g | none |
| A15 USB cover | 1 | standing | 4 | 30 % | 5 mm | 4 min | 0.5 g | none |
| A16 wheel ring (file: `wheel-shroud`) | 1 | flat | 4 | 30 % | none | 0 h 16 | 2 g | none |

Together about 62 hours and 695 g. The largest piece on the bed is a rim quarter, 192 x 178 mm; the tallest is a dome quarter, 140 mm.

![All 18 print files as they lie on the bed, with their sizes](parts_overview.png)

**Taking the breakaway pieces out**
- **A1 and A17 (dome quarters):** cut the brim off along the cut face. Push the middle of the thin sheet under the hole's edge toward the hollow side, then back the other way; it should break off in one piece. Bend each of the two fins to and fro until its four small necks break, then scrape the eight marks flush with a knife. On A1 only, a short strap stands over the wall beside the upright cut face: it must spring. If it sticks to the wall, slide a blade under it.
- **A2 and A18 (rim quarters):** the three thin strips are the brim, one layer thick and printed as one piece with the part. Cut them off with a knife: along the outer round edge, along the inner round edge, one straight cut along the end with the two sockets, and one straight cut across the tips of each pair of prongs. Cut, do not tear.
- **A11:** push the round piece out from the neck side, with a thin rod through the wire hole.
- **A13:** hold the wheel in your hand as it was printed, blade feet up. Push a rod or hex key of 2 to 2.5 mm down through each of the three round holes in turn, not through the slot in the middle; the grid falls out below. Do this **before** you glue A16 on.
- **A5:** the two strips are one layer thick and lie in the brim. Cut them off flush together with the brim (step 17).

## 2. Slicer settings for ABS

| Setting | Value |
|---|---|
| Nozzle, layer, line width | 0.4 nozzle, 0.2 mm layers (the first layer 0.2 mm too), 0.45 mm lines |
| Wall generator | **Arachne**, for all parts. With "Classic" a few tiny hidden spots are left out, and the USB cover can rub at the two lower corners of its opening |
| Top and bottom | 5 layers each |
| Infill pattern | gyroid |
| Supports | **OFF for every part.** The slicer may advise supports for A1, A17, A5, A11 and A13. Ignore it: what is needed is already in the files |
| Printer | Creality K1, bed 220 x 220 mm, 250 high. Every piece fits with its brim, also at 100.6 %: a rim quarter is then 193 x 179 mm, a dome quarter with its brim 126 x 179 mm and 141 high. Put each piece in the middle of the bed, one piece at a time for the eight quarters |
| Brim | as in the table of section 1. **A2 and A18: switch the slicer's brim off** (brim type "no brim", not "auto"). Their brim is drawn into the file; a slicer's brim would fill the groove the dome turns in. **A1 and A17: 15 mm**, because a dome quarter stands on a narrow face and leans |
| Skirt | off (0 loops) |
| Minimum layer time | **A1 and A17: 10 to 12 seconds, with "slow down for short layers" on.** Their last 4 mm are very small layers and should otherwise come out soft |
| Heat | nozzle about 245 °C (follow your filament), bed 100 °C (the K1's highest), lid on and door closed, no draught. Let the printer warm up for ten minutes before a dome quarter |
| Holding on the bed | ABS slurry or glue stick; let the bed cool before you take a part off |
| Shrinkage | ABS shrinks by 0.5 to 0.8 %. Start with 100.6 % in all three directions, measure your first part and correct it. Use the same value for every part |
| "Elephant foot" correction | 0.15 to 0.2 mm |
| Fan | off, or very low |
| Speed | the times in section 1 are for walls 50, outer wall 30, infill 80 and solid layers 60 mm/s. The K1's standard profiles are much faster and the times will then be shorter; for parts that must fit, a slow outer wall should give truer sizes |

Print in a room with moving air; ABS smells and gives off fumes. Cut brims off with a sharp knife.

**Print A15, A16, A14 and A6 first.** They are small, and two of them are good to measure:
- A14 must be 94.0 mm across. If it is not, correct the shrinkage setting.
- The straight middle wall of A6 must be 3.0 mm thick. If it is over 3.2, your lines come out too wide: lower the flow a little, or parts will jam. The size of A14 alone does not show this.

Print A15 together with A14 or A16, so that each of its tiny layers has time to cool.

**Then print one A2 and one A18 and try one joint dry** (step 16 shows how) before you print the other six quarters. The keys must go into the sockets with a light press of the thumbs and hold. If they need force, your lines are too wide: lower the flow a little. If they fall in and rattle, the lines are too thin; the glue will still hold them.

**Try the USB cover as soon as A12 is printed** (step 8 shows how; the end of A15 that lay on the bed points **up**). It must slide by hand, click twice and stop. If it is stiff, reduce the flow or the horizontal expansion by 0.05 mm and print the small A15 again (4 minutes). Do not force it. If it does not click at all although it is the right way up, your lines are too thin.

Color: any. For the dome a clear ABS gives a cloudy, see-through look, not glass.

## 3. What else you need

- Screws: **three M3 x 20** and **three M3 x 10**, both countersunk (flat head, 5 to 6 mm across); **four M2 x 5** and **two M2 x 4**, both pan head. The screws cut their own thread in the plastic.
- Motor (2004 size, 26 mm across), circuit board, two flat battery cells, 1 mm **soft** foam pad (56 x 69 mm), 1.5 mm soft heat pad (10 x 8 mm), thin silicone wire (22 AWG) to make battery leads longer, insulating tape.
- Silicone tube 3 mm outside and 2 mm inside, 254 mm long. Silicone tube 4 mm outside and 3 mm inside, 448 mm long.
- Filter cloth and carbon sheet, to be folded into two half-round packs (step 18).
- Thin ABS cement, and a little thick glue made of ABS scraps dissolved in acetone until it is like honey. Neutral-cure silicone. Paper tape (masking tape).
- Voltmeter, soldering iron and solder, side cutter, tweezers, safety glasses, small Phillips and slotted screwdrivers, a 2 to 2.5 mm hex key or rod, small file, fine sandpaper, scissors, sharp knife, hot-glue gun with clear glue, a USB-C cable whose plug body is at most 12.5 mm wide and 7 mm high.
- Ten 12 mm pieces cut from your own 1.75 mm filament (the pins of the dome).

## 4. Building it

"Clockwise" always means **seen from above**, unless it says otherwise. Try every joint dry before you use glue. Turn screws only until the head touches: they hold in 3 to 4 turns of plastic. If you put one back in, let it find its old thread.

### Fan unit

1. **Board first.** If you have the board's program, load it over USB while no battery is connected. The program is not written yet (see "Read this first"): until it is, build everything, but do **not** solder the battery wires in step 10. Put tape over the two lights beside the motor pads.
2. Take the breakaway pieces out of A11 and A13.
3. **Fan wheel:** lay A13 with its eleven blade feet up and put A16 on dry. File the feet a little if they are tight. Then let a drop of the thin ABS cement run into each of the eleven joints. Let it dry flat for a day before you mount the wheel. Pull at the ring: it must hold at every blade.
4. **Motor:** put it up into A11 from below, wires through the hole beside it. Four M2 x 5 screws from above, through the neck. Close the hole round the wires with silicone.
5. **Wheel onto the motor** from below, two M2 x 4 screws. Shaft and both screws sit in one slot in the wheel's middle, with 0.15 mm of play: before you tighten, push the wheel so that the gap between its middle cup and the motor is the same all round. Tighten by hand only. Turn it by hand: it must run free and without wobble.
6. **A10** up over the wheel. It fits one way only: its small pip goes into the pocket under A11. Then **A9** under it. Three M3 x 20 screws from below. If their heads are smaller than 5.4 mm, they sink deeper: file 0.5 mm off the tips first. Do the same if a screw stops before its head is down.
7. Pull the three motor wires up through the neck. **A12** onto the neck: turn it until its three screw holes lie over the three holes in the neck (one position only). Three M3 x 10 screws from inside the bowl.
8. **USB cover A15 now.** Turn it over first: the end that lay on the bed (where the brim was) points **up**, and the thinner, sloped end goes down into the slot first. The finger ridge then sits below the middle, 6 mm from the lower end. Slide it in from above, ridge outside, one tongue into the pocket on each side of the opening. It must click once right at the top, once more just before the end, and stop 7 mm down. If it clicks only once and does not stop, it is in upside down: lift it out and turn it end for end. Slide it through both clicks by hand: it must move freely. Only if it is the right way up and still clicks too hard, take a little off the two small ridges in the slot behind the cover with a knife. It cannot go in once the board is in.
9. Cut the motor wires so that about 60 mm stand out of the hole in the middle of the bowl floor (the way to their solder points is 40 mm), and strip 2 mm. Lay them into the trench in the floor; it runs to the back left.

   Lay the foam pad on the floor, mark where the trench runs under it, and cut a slot 6 mm wide into the pad there, from over the middle hole to the pad's edge. Lay the pad back in. The wires stand 0.4 mm out of their trench; without the slot they push the cells and the board up.

   **Battery. Its wires are always live: wear glasses, work on one lead at a time, never cut or strip two leads together, and tape each bare end before you touch the next.**

   Turn the USB opening away from you. Lay both cells side by side on the foam, in the middle of the pocket, their wire ends to the right. The cell next to the USB opening is cell 1, the one nearest you is cell 2.

   The leads of cell 2 are too short (70 mm; they need 70 and 100 mm). Make both longer with about 40 mm of the silicone wire, same color onto same color. Solder, then wrap each joint in tape by itself. Let the joints lie to the right of the cells, not in the corner. The leads of cell 1 only just reach (68 of 70 mm): if one does not reach without pulling, make it longer in the same way.

   Lead the four wires one above the other round the back right corner; there is room for wires up to 2 mm thick. Never force or bend a cell.
10. **Wires.** All solder points lie along the back edge of the board, beside the USB socket. Rest that edge on the back of the bowl and lift the front edge, like an open lid: so the wires reach. Bring the motor wires up through the notch in the board's edge and solder them to the three `MOTOR` pads. Stick the 10 x 8 mm heat pad on the underside of the board, its 10 mm side from left to right, opposite the two small sensors just in front of the words `CELL SENSORS`. It must cover both.

    **Battery wires: only if the program is loaded.** Without it, tape the end of every battery lead by itself, lay the leads to the right of the cells and go on; come back to this step when the program is there. A board without its program would empty the cells within days and could not charge them again.

    There are four wires for three holes, in this order: `-` takes minus of cell 1; `MID` takes plus of cell 1 **and** minus of cell 2, twisted together into the one hole; `+` takes plus of cell 2. Follow the circuit board's README (`3_Circuit_board`, section 5), measure where it says so, and do its first tests before you close the head for good.

    When the measurements are right, put three tiny dots of silicone on the board's seats (left, right, front). Lay the board down and press it flat onto its seats. Push the spare loop of the motor wires down at the back left, beside the cells. On top of the board no wire may lie except the ends on their solder points: the top plate's lugs run along the edge. Put the top plate on at once (steps 11 and 12): its four feet keep the board down while the silicone sets. Leave the head shut for a day.

    The heat pad must touch the battery. Only if it does not (cells thinner than 5.8 mm), lay a second piece of foam under the cells. The foam must be soft: a hard one pushes the middle of the board up toward the button.
11. **Light holes (recommended):** lay A14 face down on a flat plate and fill the holes with clear hot glue. Without it you see the lights only from straight above, and drops can fall through the holes onto the board. The three thin slits round the button stay open either way, so never wipe the top wet.
12. **A14** on: lay it on the bowl and turn it slowly, without pressing, until it drops in. There is only one such place; it is 14 degrees (about 11 mm at the edge) counter-clockwise of its closed position. Then press lightly and turn clockwise until it clicks and stops. If it turns hard, stop and do not force it: the board sits too high, or your lines are too wide. Under the plate are four lugs at the edge and four small feet that keep the board down; do not break the feet off.

    Press the button: it goes down about 0.5 mm freely, then you must feel the switch click and come back. If it clicks at once or not at all, the board sits too high.
13. Turn the fan unit upside down (step 20 shows how to stand it). Lay the 254 mm silicone tube into the groove at the lower end of A9, with a few dots of silicone. Let it set for a day before step 20.
14. Push the spring ring **A3** up over the tube, flat side first and the three feet pointing down, its slots over the three fins, until it stops.

### Dome and rim

15. **Dome: four quarters, two of each kind.** Take the breakaway pieces off all four (section 1). Each quarter has two flat cut faces: the wide one it stood on in print, and a narrower one that stood upright.

    a. **Pins.** Cut ten pieces of 1.75 mm filament, 12 mm long. Try one in every pin hole before any glue: each quarter has two holes in the face it stood on, one hole in the upright face, and two small slanted tubes on the hollow side. A pin must go in with the fingers. Only if one does not, turn a 2 mm drill through that hole by hand.

    b. **Two halves.** A half is **one A1 and one A17**, joined on the faces they stood on. Push two pins half way into the two holes of one face. Spread glue thinly on the whole face. Push the other quarter on until the faces touch.

    c. **Lock the half.** Look into the hollow side: beside the seam are two pairs of small slanted tubes, each pair in line across the seam. Lay a pin against the wall at the open end of each pair and push it in with a fingertip or the flat of a blade until it is level with the tube's end. Stop there; it can go 3 mm too deep. The half should now not come apart. Press the seam shut, feel with a fingernail that the outside is flush, and put two strips of tape across it on the outside.

    d. **Two halves into one dome.** Push one pin half way into the hole near the hole's edge, on each side. Spread glue thinly on both faces. **Hold one half in each hand**, faces parallel, and push them together. (A half cannot lie flat on the table: it stands on its two lugs and leans.) On each side a strap of A1 rides up over A17: push until **both straps click**. If one does not, lift its end a little with a fingernail and push again.

    e. **Tape it shut.** The straps only catch; they do not pull the seam tight. Press the seam fully shut, feel that the outside is flush, and tape across it in three places on each side of the hole. Wipe off any glue on the lowest 10 mm at the foot (the foot turns in the rim) and inside along the ring 80 mm from the middle (the cap slides there). Let it set overnight, standing on its foot.
16. **Pan rim: four quarters, two of each kind.** A2 has a small spring arm with a slot behind it; A18 has none. Cut the strips off all four (section 1).

    a. Lay one A2 on a flat table, **flat top down**. The kinds must alternate round the ring: A2, A18, A2, A18. Two of the same kind side by side would put the openings for the dome in the wrong places.

    b. Hold the next quarter over its place and press its two keys **straight down** into the two sockets of its neighbour until its top lies on the table. It should go with a light press of the thumbs. The last quarter goes down into both neighbours at once. **No glue yet.**

    c. Turn the ring over without bending it, flat top up. Set the finished dome into its four openings (it fits in two positions, half a turn apart), press it down firmly once all round, and turn the **dome** counter-clockwise until it stops and clicks (about 30 mm at the edge). Turn it open and shut once more: it must turn and click. The dome's foot now holds the four quarters at their right size.

    d. Turn rim and dome over together and stand them on the dome's top, on a towel. You see the stepped side of the rim. At each of the four joints put a small drop of **thick** glue on each of the two keys. **No glue in the narrow groove between the two keys**: the dome's foot turns in it, and thin glue would creep along the joint and glue the dome in. After two minutes and again after five, turn the dome a little way open and back to be sure it is free. Leave the dome locked in until the glue has set.

### Cap, filter, basket

17. Cut the brim off **A5** all round, flush with the wall. In front of each of the two teeth a thin strip, one layer thick, belongs to the brim: cut it off too. There is no brim inside. Check that both arms move. **A5 into A4** from below, dry first: turn it until its three keys drop in (one position only) and press until it clicks. Pull it out again with a firm pull. Then once more with thick glue on the sloping cone only; thin cement can run to the arms. **No glue on the two spring arms.** Run a thin blade through the gaps round the arms and check that both arms move. Let it dry for a day before step 21.
18. **Filter packs, two alike:** cut two strips of filter cloth 134 x 250 mm and two of carbon sheet 134 x 215 mm. Lay the carbon on the cloth and fold both together like a fan, folds 9.7 mm high and parallel to the 134 mm side: about 8 folds, 8 mm apart. (Cloth alone: 11 folds, 6 mm apart.) The pack is 65 mm deep; trim what is left over. Cut it to a half circle of 67 mm radius, straight side parallel to the folds.
    Glue both packs into **A6** at their edge with silicone, cloth down, carbon up. Glue the 448 mm silicone tube as a closed ring, ends butted, onto the upper face of A6's flange (the carbon side, which faces the cap), along its outer edge. Not under the flange and not on its rim: the screen lies under it.
19. Brush loose threads out of the slots of **A8**. Click the screen **A7** into the basket.
20. Stand the fan unit **upside down** on a roll of tape or a wide mug, so that it rests on the edge of its flat top and the button in the middle stays free. Lay the dome with its rim over it, also upside down, and turn it until the seam with the small slanted tubes lies in line with the USB cover; the seam with the two straps then lies across. The dome rests on the spring ring; steady it with one hand while you work. You now look into the lid from the pan side: steps 21 and 22 give the turning directions for this view.
21. **Cap on:** press both hooks inward and lower the cap over the tube. Turn it until its three lugs drop into the three openings inside the tube (one position only). Push the cap toward the table and turn it **clockwise** as you see it, by 20 degrees, to the stop. Let the hooks go: both catches click. From the moment the cap lies on the tube it holds the dome; hold the fan unit by its drum with your other hand, not by the top plate.
22. **Filter and basket on:** lay the filter into the basket and put both on together. Turn until the filter's middle wall slides in between the two pairs of ribs under the cap; from then on the filter stays still.
    Push the basket toward the table and turn only the basket, clockwise as you see it, by 15 degrees. Let go: the filter's seal pushes it back 1 mm and it is locked. If it does not move back, pull it lightly toward you.
    If filter and basket will not go in, the cap is not locked. Turn it home first.
23. Turn the lid over. Pull at the basket and at the fan unit before you use it: nothing may come loose.

## 5. Using it

**Cold only.** Never put this lid on a hot pan, on a pan that is heating, or beside a lit burner. ABS goes soft at about 100 °C and it burns, and there are two lithium cells in the head.

- **Button:** press the round disc in the middle of the top. It moves about 0.75 mm until the switch clicks. The first 0.5 mm is light and free; that is intended.
- **Lights:** 36 small holes in a ring. The holes next to the USB socket will be dimmer.
- **USB port:** push the small ridge down with a fingernail until it clicks (7 mm). Plug in. Push it up again to close. Use a cable whose plug body is at most 12.5 mm wide and 7 mm high; a thicker one touches the top plate. Do not force it.
- **Charging:** only where you can see it, on a surface that does not burn, away from the hob. Unplug it when it is full. Do not charge a lid that got wet or was dropped, or whose head bulges.
- **Children:** keep it out of their reach. The top plate opens without a tool, the cells under it are bare, and a small finger fits through the vent.
- **Pans:** the flat ring has four steps underneath, for 10, 11, 12 and 12.5 inch pans.
- **Basket off:** push up, turn 15 degrees (counter-clockwise seen from below), lower it. The filter comes straight down with it.
- **Fan unit off:** take basket and filter out first; the catches cannot be pressed while the filter is in. Reach up inside with two fingers, pull the two hooks toward each other and turn the cap counter-clockwise seen from below. Hold the fan unit with the other hand. Take the cap down, then lift the fan unit up out of the dome; the spring ring comes with it and is loose.
- **Hold the fan unit by the grips under the head or by its sides.** Do not twist the top plate: turned counter-clockwise it comes open.
- **Head open:** turn the top plate counter-clockwise until it lets go, then lift.
- **Rim off:** hold the dome and turn the rim firmly counter-clockwise seen from above (about 30 mm at the edge), against the click, then take it down.

**Fan speed:** keep this printed wheel under about 8,000 turns a minute; the program must set that limit. For the first run, put the whole lid together and keep your face away from the vent. Check the two wheel screws again after the first hour of running.

## 6. Known weak points

- Clicks, button feel and wheel balance show only on the real parts.
- The USB cover is the tightest fit. If it sticks, rub its two side tongues and its side edges on fine sandpaper. How hard it clicks depends much on your printer's line width.
- The dome's two seams stay visible as a thin cross, one in line with the USB port and one across. The rim shows four fine lines and the outlines of its keys.
- A dome quarter is the riskiest print of the set: 140 mm tall on a narrow face, and it leans. It relies on its 15 mm brim, a clean bed at 100 °C and the two fins. If one comes loose, use glue stick and a 20 mm brim; that still fits the bed.
- The rim's joints hold by a light press and by glue. How tight the press is depends on your printer's line width; that is why one joint is tried first and why the rim is glued with the dome locked in.
- Two dome quarters can stand up to 0.25 mm out of line at a seam before they are taped. Feel for it and press them flush; the cap slides across these seams.
- The spring ring will lose part of its push over months.
- The air path is a little narrower than in the real lid at the fresh-air ring (about 6 % less by calculation). Airflow was not simulated for this version.
- The head is not splash-tight. Do not rinse it.
