# The lid printed in ABS: printing, building, using

**Read this first**

- **Nothing here has been printed or built yet.** Every fit was checked in the computer model only. Forces and strengths are calculated.
- **Not for a hot pan.** ABS goes soft at about 100 °C. Use this lid cold, on a cold pan, to show and try how it works.
- **Not food safe.** Do not cook or serve food under it.
- The circuit board has never been built, and its program (firmware) is not written. Without it there is no light, no fan and no charging. Everything mechanical works without the board.

## 1. What to print

16 files, 17 pieces: print `A1_dome-half.stl` twice and every other file once. The files are in `proto/cad/r5_abs/out/stl` (in the package: `1_Print_files`).
Every file already lies the right way on the bed: **do not turn it**. Time and weight are PrusaSlicer estimates with the brim included; your printer will differ.

| File | Print | How it lies on the bed | Walls | Infill | Brim | Time | Weight | Breakaway piece |
|---|---|---|---|---|---|---|---|---|
| A1 dome half | **2** | standing on its cut face, 140 high | 4 | 30 % | 8 mm, outside only | 9 h 28 each | 113 g each | thin curved sheet in the half-round hole |
| A2 pan rim | 1 | upside down, flat top on the bed | 3 | 15 % | 8 mm, outside only | 9 h 58 | 130 g | none |
| A3 spring ring | 1 | upside down | **8** | 30 % | none | 0 h 48 | 7 g | none |
| A4 cap floor | 1 | upside down | 4 | 30 % | none | 3 h 28 | 45 g | none |
| A5 cap chimney | 1 | upside down | 4 | 30 % | 5 mm, outside only | 1 h 42 | 19 g | none |
| A6 filter frame | 1 | upright | 4 | 30 % | none | 1 h 41 | 17 g | none |
| A7 grease screen | 1 | flat | 4 | 30 % | none | 1 h 35 | 8 g | none |
| A8 basket | 1 | upright | 4 | 30 % | none | 4 h 52 | 55 g | none |
| A9 tube and skirt | 1 | upside down | 4 | 30 % | none | 2 h 54 | 33 g | none |
| A10 vent plate | 1 | upright | 4 | 30 % | none | 3 h 57 | 39 g | none |
| A11 roof and neck | 1 | upright | 4 | 30 % | none | 3 h 18 | 39 g | small round piece under the motor seat |
| A12 head bowl | 1 | upright | 4 | 30 % | none | 1 h 55 | 22 g | none |
| A13 fan wheel | 1 | upside down | 4 | 30 % | none | 1 h 25 | 12 g | round grid in the middle cup |
| A14 top plate with button | 1 | upside down, top face on the bed | 4 | 30 % | none | 1 h 20 | 14 g | none |
| A15 USB cover | 1 | standing | 4 | 30 % | 5 mm | 2 min | 0.4 g | none |
| A16 wheel ring | 1 | flat | 4 | 30 % | none | 0 h 15 | 2 g | none |

Together about 58 hours and 670 g.

**Taking the breakaway pieces out**
- **A1:** push the middle of the sheet toward the hollow side, then back the other way. It breaks off in one piece.
- **A11:** push the round piece out from the neck side, with a thin rod through the wire hole.
- **A13:** push a rod or hex key of 2 to 2.5 mm through each of the three holes in turn. Do this **before** you glue A16 on.

## 2. Slicer settings for ABS

| Setting | Value |
|---|---|
| Nozzle, layer, line width | 0.4 nozzle, 0.2 mm layers, 0.45 mm lines |
| Top and bottom | 5 layers each |
| Infill pattern | gyroid |
| Supports | **OFF for every part.** The slicer may advise supports for A11 and A13. Ignore it: what is needed is already in the files |
| Bed size | 350 x 350 mm. A2 is 327 mm across, about 343 mm with its brim |
| Heat | nozzle about 245 °C (follow your filament), bed 100 to 110 °C, closed warm printer without draught |
| Holding on the bed | ABS slurry or glue stick; let the bed cool before you take a part off |
| Shrinkage | ABS shrinks by 0.5 to 0.8 %. Start with 100.6 %, measure your first part and correct it |
| "Elephant foot" correction | 0.15 to 0.2 mm |
| Fan | off, or very low |
| Speed | the times in section 1 are for walls 50, outer wall 30, infill 80 and solid layers 60 mm/s. Slower settings take longer |

Print in a room with moving air; ABS smells and gives off fumes. Cut brims off with a sharp knife.

**Print A15, A16, A14 and A6 first.** They are small, and two of them are good to measure:
- A14 must be 94.0 mm across. If it is not, correct the shrinkage setting.
- The straight middle wall of A6 must be 3.0 mm thick. If it is over 3.2, your lines come out too wide: lower the flow a little, or parts will jam. The size of A14 alone does not show this.

Print A15 together with A14 or A16, so that each of its tiny layers has time to cool.

Color: any. For the dome a clear ABS gives a cloudy, see-through look, not glass.

## 3. What else you need

- Screws: **three M3 x 20** and **three M3 x 10**, both countersunk (flat head, 5 to 6 mm across); **four M2 x 5** and **two M2 x 4**, both pan head. The screws cut their own thread in the plastic.
- Motor (2004 size, 26 mm across), circuit board, two flat battery cells, 1 mm soft foam pad (56 x 69 mm), 1.5 mm soft heat pad (10 x 8 mm), wire, insulating tape.
- Silicone tube 3 mm outside and 2 mm inside, 254 mm long. Silicone tube 4 mm outside and 3 mm inside, 448 mm long.
- Filter cloth and carbon sheet, to be folded into two half-round packs (step 18).
- Thin ABS cement, and a little thick glue made of ABS scraps dissolved in acetone. Neutral-cure silicone.
- Voltmeter, soldering iron, side cutter, safety glasses, small screwdrivers, a 2 to 2.5 mm hex key, clear hot glue, sharp knife.
- Four 12 mm pieces cut from your own 1.75 mm filament.

## 4. Building it

"Clockwise" always means **seen from above**, unless it says otherwise. Try every joint dry before you use glue. Turn screws only until the head touches: they hold in 3 to 4 turns of plastic. If you put one back in, let it find its old thread.

### Fan unit

1. **Board first.** Load its program over USB while no battery is connected. Put tape over the two lights beside the motor pads.
2. Take the breakaway pieces out of A11 and A13.
3. **Fan wheel:** lay A13 with its eleven blade feet up and glue A16 onto all eleven feet. File the feet a little if they are tight. Let it dry flat. Pull at the ring: it must hold at every blade.
4. **Motor:** put it up into A11 from below, wires through the hole beside it. Four M2 x 5 screws from above, through the neck. Close the hole round the wires with silicone.
5. **Wheel onto the motor** from below, two M2 x 4 screws. Turn it by hand: it must run free and without wobble.
6. **A10** up over the wheel. It fits one way only: its small pip goes into the pocket under A11. Then **A9** under it. Three M3 x 20 screws from below. If their heads are smaller than 5.4 mm, they sink deeper: file 0.5 mm off the tips first. Do the same if a screw stops before its head is down.
7. Pull the three motor wires up through the neck. **A12** onto the neck, one way only. Three M3 x 10 screws from inside the bowl.
8. **USB cover A15 now:** slide it into its groove from above, ridge outside. It cannot go in once the board is in.
9. Cut the motor wires so that about 85 mm stand out above the motor, and strip 2 mm. Lay them into the trench in the floor. Foam pad on top.
   **Battery:** turn the USB opening away from you. Lay both cells side by side on the foam, their wire ends to the right. Lead the battery wires round the back right corner. Never force or bend a cell; if it is tight, scrape the corners of the pocket.
10. **Wires.** Hold the board above the bowl. Bring the motor wires up through the notch in its edge and solder them. Stick the 10 x 8 mm heat pad on the underside of the board, opposite the two small sensors just in front of the words `CELL SENSORS`. Then solder the battery wires in this order: minus, MID, plus. Follow `README.md` of the circuit board, section 5, and measure where it says so.
    **Battery wires are always live: wear glasses, tape every loose end, never let two touch.**
    When the measurements are right, put three tiny dots of silicone on the board's seats (left, right, front). Lay the board down, press it flat onto its seats and hold it there until the silicone has set. The heat pad must touch the battery; if it does not, lay a second piece of foam under the cells.
11. **Light holes (recommended):** lay A14 face down on a flat plate and fill the holes with clear hot glue. Without it you see the lights only from straight above.
12. **A14** on, turned 14 degrees counter-clockwise from home. Press lightly and turn clockwise until it clicks and stops. Press the button: you must feel the switch click and come back. If not, the board sits too high.
13. Lay the 254 mm silicone tube into the groove at the lower end of A9, with a few dots of silicone.
14. Push the spring ring **A3** up over the tube, flat side first and the three feet pointing down, its slots over the three fins, until it stops.

### Dome and rim

15. Break the sheets out of both A1 halves. Put the four filament pieces into the holes of one half and press the halves together dry. Let the thin ABS cement run into the seam from the inside, bit by bit along both arms, and hold for a minute. The cement is needed: the filament only lines them up. Let it dry fully.
16. Lay A2 on the table, flat top up. Set the dome into its four openings, press lightly and turn the **dome** counter-clockwise until it clicks (about 30 mm at the edge).

### Cap, filter, basket

17. Cut the brim out of **A5**, inside too, and through the gaps beside both teeth. **A5 into A4** from below, dry first, until it clicks. Then again with thick glue on the sloping cone only; thin cement can run to the arms. **No glue on the two spring arms.** Run a thin blade through the gaps round the arms and check that both arms move.
18. **Filter packs, two alike:** cut two strips of filter cloth 134 x 250 mm and two of carbon sheet 134 x 215 mm. Lay the carbon on the cloth and fold both together like a fan, folds 9.7 mm high and parallel to the 134 mm side: about 8 folds, 8 mm apart. (Cloth alone: 11 folds, 6 mm apart.) The pack is 65 mm deep; trim what is left over. Cut it to a half circle of 67 mm radius, straight side parallel to the folds.
    Glue both packs into **A6** at their edge with silicone, cloth down, carbon up. Glue the 448 mm silicone tube onto A6's lower flange.
19. Click the screen **A7** into the basket **A8**.
20. Stand the fan unit **upside down** on a roll of tape or a wide mug, so that it rests on the edge of its flat top and the button in the middle stays free. Lay the dome with its rim over it, also upside down, and turn it until the seam lies in line with the USB cover. The dome rests on the spring ring; steady it with one hand while you work. You now look into the lid from the pan side: steps 21 and 22 give the turning directions for this view.
21. **Cap on:** lay it over the tube, turned back by 20 degrees. Press both hooks inward, push the cap toward the table and turn it home, **clockwise** as you see it. Both catches click. Hold the fan unit by its sides, not by the top plate.
22. **Filter and basket on:** lay the filter into the basket and put both on together. Turn until the filter's middle wall slides in between the two pairs of ribs under the cap; from then on the filter stays still.
    Push the basket toward the table and turn only the basket, clockwise as you see it, by 15 degrees. Let go: the filter's seal pushes it back 1 mm and it is locked. If it does not move back, pull it lightly toward you.
    If filter and basket will not go in, the cap is not locked. Turn it home first.
23. Turn the lid over. Pull at the basket and at the fan unit before you use it: nothing may come loose.

## 5. Using it

- **Button:** press the round disc in the middle of the top. It moves about 0.35 mm.
- **Lights:** 36 small holes in a ring. The holes next to the USB socket will be dimmer.
- **USB port:** push the small ridge down with a fingernail until it clicks (7 mm). Plug in. Push it up again to close.
- **Pans:** the flat ring has four steps underneath, for 10, 11, 12 and 12.5 inch pans.
- **Basket off:** push up, turn 15 degrees (counter-clockwise seen from below), lower it. The filter comes straight down with it.
- **Fan unit off:** take basket and filter out first; the catches cannot be pressed while the filter is in. Reach up inside with two fingers, pull the two hooks toward each other and turn the cap counter-clockwise seen from below. Hold the fan unit with the other hand.
- **Hold the fan unit by the grips under the head or by its sides.** Do not twist the top plate: turned counter-clockwise it comes open.
- **Head open:** turn the top plate counter-clockwise until it lets go, then lift.
- **Rim off:** turn it back firmly against the click.

**Fan speed:** keep this printed wheel under about 8,000 turns a minute; the program must set that limit. For the first run, put the whole lid together and keep your face away from the vent.

## 6. Known weak points

- Clicks, button feel and wheel balance show only on the real parts.
- The USB cover is the tightest fit. If it sticks, rub its two side edges on fine sandpaper.
- The seam of the dome stays visible as a thin line, in line with the USB port.
- The spring ring will lose part of its push over months.
- The air path is a little narrower than in the real lid at the fresh-air ring (about 6 % less by calculation). Airflow was not simulated for this version.
- The head is not splash-tight. Do not rinse it.
