# The lid printed in ABS: printing, building, using

**Read this first**

- **Nothing here has been printed or built yet.** Every fit was checked in the computer model only. Forces and strengths are calculated.
- **Not for a hot pan.** ABS goes soft at about 100 °C. Use this lid cold, on a cold pan, to show and try how it works.
- **Not food safe.** Do not cook or serve food under it.
- The circuit board has never been built, and its program (firmware) is not written. Without it there is no light, no fan and no charging. Everything mechanical works without the board.

## 1. What to print

16 files, 17 pieces: print `A1_dome-half.stl` twice and every other file once. The files are in `proto/cad/r5_abs/out/stl`.
Every file already lies the right way on the bed: **do not turn it**. Time and weight are PrusaSlicer estimates with the brim included; your printer will differ.

| File | Print | How it lies on the bed | Walls | Infill | Brim | Time | Weight | Breakaway piece |
|---|---|---|---|---|---|---|---|---|
| A1 dome half | **2** | standing on its cut face, 140 high | 4 | 30 % | 8 mm | 9 h 28 each | 113 g each | thin curved sheet in the half-round hole |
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

Print in a room with moving air; ABS smells and gives off fumes. Cut brims off with a sharp knife.

**Print A15, A16 and A14 first.** They are small, and A14 is a good size to measure: it must be 94.0 mm across. Print A15 together with A14 or A16, so that each of its tiny layers has time to cool.
If parts fit too tightly, your lines come out too wide: lower the flow a little before you print the big parts.

Color: any. For the dome a clear ABS gives a cloudy, see-through look, not glass.

## 3. What else you need

- Screws: **three M3 x 20** and **three M3 x 10**, both countersunk (flat head, 5.5 mm across); **four M2 x 5** and **two M2 x 4**, both pan head. The screws cut their own thread in the plastic.
- Motor (2004 size, 26 mm across), circuit board, two flat battery cells, 1 mm foam pad with foil, 1.5 mm soft heat pad, wire, insulating tape.
- Silicone tube 3 mm outside and 2 mm inside, 254 mm long. Silicone tube 4 mm outside and 3 mm inside, 448 mm long.
- Pleated filter, 134 mm across and 9.7 mm high, as two halves.
- ABS glue (or ABS dissolved in acetone) and neutral-cure silicone.
- Four 12 mm pieces cut from your own 1.75 mm filament.

## 4. Building it

"Clockwise" always means **seen from above**, unless it says otherwise. Try every joint dry before you use glue. Turn screws only until they are snug; the thread is plastic.

### Fan unit

1. **Board first.** Load its program over USB while no battery is connected. Put tape over the two lights beside the motor pads.
2. Take the breakaway pieces out of A11 and A13.
3. **Fan wheel:** lay A13 with its eleven blade feet up and glue A16 onto all eleven feet. Let it dry flat. Pull at the ring: it must hold at every blade.
4. **Motor:** put it up into A11 from below, wires through the hole beside it. Four M2 x 5 screws from above, through the neck. Close the hole round the wires with silicone.
5. **Wheel onto the motor** from below, two M2 x 4 screws. Turn it by hand: it must run free and without wobble.
6. **A10** up over the wheel. It fits one way only: its small pip goes into the pocket under A11. Then **A9** under it. Three M3 x 20 screws from below. If a screw stops before its head is down, file 0.5 mm off its tip.
7. **A12** onto the neck, one way only. Three M3 x 10 screws from inside the bowl.
8. **USB cover A15 now:** slide it into its groove from above, ridge outside. It cannot go in once the board is in.
9. Lay the motor wires into the trench in the floor. Foam pad on top, foil side down, then the battery.
10. **Wires.** Put three small dots of silicone on the board's seats. Hold the board above the bowl and solder the motor wires, then the battery wires in this order: minus, MID, plus. Follow `proto/pcb/r5_board/README.md`, section 5, and measure where it says so.
    **Battery wires are always live: wear glasses, tape every loose end, never let two touch.** Then lay the board down.
11. **Light holes (recommended):** lay A14 face down on a flat plate and fill the holes with clear hot glue. Without it you see the lights only from straight above.
12. **A14** on, turned 14 degrees counter-clockwise from home. Press lightly and turn clockwise until it clicks and stops.
13. Lay the 254 mm silicone tube into the groove at the lower end of A9, with a few dots of silicone.
14. Push the spring ring **A3** up over the tube, its slots over the three fins, until it stops.

### Dome and rim

15. Break the sheets out of both A1 halves. Put the four filament pieces into the holes of one half, spread **ABS glue** on the flat faces and press the halves together. The glue is needed: the filament only lines them up. Let it dry fully.
16. Lay A2 on the table, flat top up. Set the dome into its four openings, press lightly and turn the **dome** counter-clockwise until it clicks (about 30 mm at the edge).

### Cap, filter, basket

17. **A5 into A4** from below, dry first, until it clicks. Then again with ABS glue on the sloping cone only. **No glue on the two spring arms.** Run a thin blade through the gaps round the arms and check that both arms move.
18. Glue the two filter halves into **A6** at their edge with silicone. Glue the 448 mm silicone tube onto A6's lower flange.
19. Click the screen **A7** into the basket **A8**.
20. Put the fan unit down through the hole of the dome. It stands on the spring ring.
21. **Cap on:** hold it up from below, turned back by 20 degrees. Press both hooks inward, push up and turn it home. Seen from below you turn **clockwise**. Both catches click.
22. **Filter and basket on:** lay the filter into the basket and bring both up. Turn until the filter's middle wall slides in between the two pairs of ribs under the cap; from then on the filter stays still.
    Push the basket up and turn only the basket, clockwise seen from below, by 15 degrees. Let go: it drops 1 mm and is locked.
    If filter and basket will not go up, the cap is not locked. Turn it home first.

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
- The seam of the dome stays visible as a thin line from front to back.
- The spring ring will lose part of its push over months.
- The air path is a little narrower than in the real lid at the fresh-air ring (about 6 % less by calculation). Airflow was not simulated for this version.
- The head is not splash-tight. Do not rinse it.
