# P1 assembly (simplified build, brief 10.12; release r3 with brief 10.14)

28 November 2026; **release r3, 29 November 2026**: the black head cap with 18 light slits and three light arcs under it, the USB-C cover, black cap screws, the drum top's clean collar (nuts from inside the neck) and the rim's closed band (steps 3, 6, 11, 20, 29, 30, 34, 36). From the two design definitions' assembly sections, simplified by brief 10.12, in the order the CAD review checked (`cad/p1/review/REVIEW.md` section 6). Part numbers as in `cad/p1/PART_LIST.md`; purchase lines as in `order/PURCHASE_LIST.md`.

**Tools (all basic):** hex keys 1.3, 1.5, 2.0, 2.5 mm (the 1.3 usually comes with the M2 screw kit); a 2 mm flat screwdriver (presses the buttons of the push-in terminals); scissors; a sharp knife; a ruler; a multimeter; tweezers; a sewing needle. Made aids from the order: templates M-X03A to E, disc guide M-X01, pleating press M-X02a/b/c, hub spanner M-X06a, nut key M-X06b.
**Every key goes in straight from above or below; no step needs calipers, gauges, a bench supply, a thermometer or a scale.** Screws are stainless; "threadlocker" = Loctite 243 (line 27), one drop.

![Section](../cad/p1/renders/P1_section.png)

## Before you start

- **Six-wire cable (line 3):** beep cavity 1 to 1 ... 6 to 6 with the meter. If 1 beeps to 6, re-pin plug B with the needle as in `pcb/SIMPLIFIED_BUILD.md` section 5 (swap 1-6, 2-5, 3-4, one pair at a time).
- **Link plug (line 3b):** make it as in `SIMPLIFIED_BUILD.md` section 4: one wire looped from cavity 2 to cavity 3 of a 5-way plug. Meter: cavity 2 beeps to cavity 3.
- **Battery (line 2):** meter across its two wires: 3.0 to 4.2 V with red = plus. Keep it away from the lid until step 33.
- **Printing at home (optional, brief 10.14):** the light arcs M-G06 (natural PETG, line 30) and the USB-C cover M-G07 (black TPU 95A, line 29) can be printed on your FDM printer instead of ordered: the settings are on their order sheets (`order/JLC3DP/M-G06_light-arcs_order-sheet.md`, `M-G07_usb-cover_order-sheet.md`). Print a spare of each.
- **Push-in terminals (WAGO 2060, on both boards):** press the button with the 2 mm screwdriver, push the stripped wire in, release, tug gently: it must not move.

## Lower lid (the glass, rim, hub and cartridge)

![Lower lid](../cad/p1/renders/P1_lower_exploded.png)

1. **Cut the soft parts.** Lay template M-X03A on the 2.0 sheet (line 12) and run the knife round it for S1; M-X03B on the 1.6 sheet for S2; M-X03C for G1 (1.6; template C has no pin holes: hold it flat with your fingers while you cut); M-X03D for G2 (0.8 sheet); the 40-mesh (line 17) on M-X03E. With scissors and ruler: G6, G7, G8 from the 0.8 sheet; S3 edge tube 890 mm (line 14); S7 302 mm and S4 six pieces of 8 mm (2 x 3 tube, line 15); S5 cord 456 mm (line 16). Check: cut edges smooth, no nicks.
2. **S1 into the seat ring M-D02**, three thin beads of RTV108 (line 20) in the recess. Check: S1's lips point down (towards the pan).
3. Seat ring on the table with its band up (the side with the two walls and the twelve pockets); **S2 onto the web**, inside the inner wall.
4. **Dome M-D01 onto S2**, hole up, centred by eye in the wall.
5. **Edge tube S3** joined end to end, pressed into the groove all the way round.
6. **Top ring M-D05** onto the band, countersinks up; start all 12 x M3 x 10 countersunk screws loosely (2.0 key from above). Run a fingernail across the joint between ring and band at four places and nudge the ring until you feel no step, then tighten in a star pattern, firm by hand. Check: the joint is one even fine line all round, no gap and no step.
7. **Hub M-H01:** S7 and G1 under its flange, a film of PTFE grease (line 22) on the thread, hub down through the glass hole from above.
8. **Nut M-H02:** G6 on its collar, G2 on the nut; turn the lid over and run the nut on by hand from below, **clockwise** (right-hand thread), about 4.3 turns to touch-down.
9. Hub spanner M-X06a on the hub lugs from above, nut key M-X06b on the nut from below; **tighten clockwise by feel** (a firm one-hand pull). Check: the hub did not turn with the nut.
10. **Lock the nut:** line one sight notch of the nut up with a notch in the hub's sleeve; a dab of RTV108 on one M3 x 6 dog-point screw (line 6), run it in from below with the 1.5 key until it touches, back off a quarter turn. Check: the screw stands about 1 mm out of its lump; if it stands much further out it is on the sleeve's end, not in a notch. Paint a mark across hub and glass with the white paint pen (line 28).
11. **Cartridge cap M-C01:** first fill its three engraved lines, the word LOCK and the arrow with the white paint pen of step 10 (line 28), wipe the face and let it dry (black on black they hardly show through the glass). Then, cap upside down: the six S4 pads on the ledge; the two 67 mm discs cut from the carbon pad (line 19), in their G8 wrap, pushed up to the three plug stops.
12. **Nozzle ring M-C02** snapped over the cap's land. Check: it rests on all six pads without rocking.
13. **Filter:** cut the MERV 13 media (line 18) off its frame, open it flat, fold it at 3.0 mm in the press M-X02; cut the disc on the guide M-X01; pot its edge in the frame M-C04 with DOWSIL 748 (line 21); G7 in its groove; frame into the cap's skirt.
14. **Mesh** bonded inside the basket M-K01's cone (RTV108).
15. **Cord S5** into the skirt's groove; basket on, its notches over the keys, until it clicks.
16. **Cartridge into the lid**, lid upside down: ears into the entry legs, push, **turn 20 deg clockwise as you look into the upturned lid**, until it drops into the detent. Check: the three sight marks meet the three notches (seen through the glass).

## Upper lid (fan, drum and head)

![Upper lid](../cad/p1/renders/P1_upper_exploded.png)

17. **Wheel M-FW02 onto the hub cup M-FW03's flange** (pins into the notches), clamp ring M-FW05 on, 3 x M2 x 4 countersunk from above (1.3 key), threadlocker.
18. **Cup and wheel onto the motor's bell** (line 1): shaft stub into the bore, **2 x M2 x 3** countersunk from below through the wheel's eye (1.3 key). Check: the wheel spins true by eye.
19. **Motor into the hat M-T02:** a smear of thermal paste (line 26) on the motor's base; leads through the hat's slot; **4 x M2 x 4** countersunk from above into the base (1.3 key), threadlocker. **Screw lengths (brief 10.13 item 3):** the maker does not publish the thread depths; M2 x 4 leaves 2.05 to 2.35 mm in the base and M2 x 3 leaves 1.4 mm in the bell face (from the published 2 to 3 mm expected, unconfirmed). Check: each head goes flush; **a screw that stops before flush is too long: stop, do not force it** (it would press the windings). The bell still turns freely.
20. **M3 nuts** into the four column-head slots of the drum top M-T01, and four more into the **collar's slots from inside the neck**: hold the drum top upright, push each nut flat-side first along its slot (two front, two back) until it clicks past the two small bumps; turn the part over: they stay in.
21. **Four sponge pads** (line 13) on the pilasters.
22. **Fan group into the drum top:** drum top upside down on a mug; the hat into the opening from below, its notch on the key, pressed until the flange is flush (crush ribs). Check: the wheel turns by hand without a sound. If it rubs at the top: shim washers (line 8) under the motor. If it rubs at the bottom: shims between the bell face and the cup (then use M2 x 4 there).
23. **Fan board M-E02:** a 30 mm disc of thermal pad (line 25) on the hat boss; board over the neck, motor leads up through its slot; onto the three posts, 3 x M3 x 5 button with washers (2.0 key).
24. **Motor leads into fan J1** (marked MOTOR U V W): cut so 8 mm stripped reaches each pole, push in (any order), tug test.
25. **The two tie-offs (brief 10.13 item 1; the motor never runs without them):**
    - **Wire link in J3** (marked THERMOSTAT): 30 mm of the red 22 AWG wire (line 4), 8 mm stripped and twisted at each end, bent into a U, one end in each pole.
    - **Link plug in J5** (marked DRUM CABLE): push it in until it clicks, its loop down through notch N3.
26. **Head cable plug** (six-wire) into fan J4 (HEAD CABLE). **Supply wires** (2 x 140 mm, line 4, 8 mm stripped) into fan J2 (SUPPLY IN): **red into +, black into −**.
27. **Lower drum M-FW01 upside down:** silicone ring and guard M-F01 into the recess, inlet sleeve M-F02 onto its hooks, the sponge seal ring on it.
28. **Four steel sleeves M-S01** into the column stubs; drum halves together; 4 x M3 x 12 button from below (2.0 key), firm by hand.
29. **Four M2 nuts** into the head base M-G01's post slots (each clicks past two bumps).
30. **Head base:** foil tape (line 23) over the whole underside of its floor; base onto the collar, supply wires up the back slot, head cable up the front slot; drop a steel spacer M-S02 into each of the four floor bosses (it stands on the collar top), a silicone washer (0.5 sheet, two layers) on each boss, an M3 flat washer, then 4 x M3 x 8 socket cap down into the collar nuts (2.5 key), firm by hand.
31. **Aerogel disc** (53 mm, line 24, cut outside with gloves), silicone ring (0.5 sheet), spreader plate M-G05, in that order, in the head.
32. **Head board M-E01**, held tilted about 60 deg on its back edge (USB-C side) resting on the head's rim: supply wires into head J3 (FAN): **red into +, black into −**; head cable into head J5 from below. Meter: head J3 + beeps to fan J2 +.
33. **Battery, USB-C unplugged:** meter its wires once more (red = +). Pack into its pocket, wire end to the left; with the board still tilted, **red into head J2 + , black into −** (J2 PACK), 8 mm stripped; if the wire is thinner than 24 AWG, strip 16 mm, fold the strands back double, twist. Tug test.
34. **Close the head:** fold the board down onto its posts; pack wires beside the pack, nothing under the posts; head cable slack to the right, away from the antenna at the left front; button cap M-G03 onto the switch, tabs in the board's slots. **Light arcs:** press the three light arcs M-G06 into the three pockets under the head cap M-G02's slits, feet outward (towards you), the cut corner at the pocket's key: each goes in only one way and stays when the cap is turned over (no glue). **USB-C cover:** put the cover M-G07's toggle bar inside the cap, behind the wall under the USB-C opening, with the strap out through the opening. Lower the cap over the button cap onto the board (the USB-C opening over the socket, at the back) until it sits on its four bosses; 4 x **black** M2 x 8 countersunk (line 7b, 1.3 key), heads flush. Check: one even thin line all round between the cap and the base's foot, and round the button. **Ruler check:** a ruler laid across the head cap over the button cap lies flat; if the button cap lifts it, sand its underside centre. Push the USB-C cover's stopper into the opening last: it goes in flush; a fingernail in its lower scallop pulls it out.
35. **Upper lid onto the lower lid:** hooks down beside the hub lugs, press down about 0.5 mm, **turn 30 deg clockwise seen from above** (the LOCK arrow). Check: lifting by the head lifts the whole lid. (The arrow and LOCK on the drum top face the cook; the USB-C port is at the back.)
![The head, closed](../cad/p1/renders/P1_close_1_head_from_above.png)

36. **First power-on** (only once the firmware is flashed over USB-C): pull the USB-C cover out (it hangs on its strap below the port), plug in a 5 V charger; the light slits show the battery; unplug, press the button: Off, Low, Medium, High. The wheel must turn counter-clockwise seen from above; if not, swap two motor leads in J1.

![USB-C cover open](../cad/p1/renders/P1_close_3_usb_side_cover_open.png)

![The finished lid](../cad/p1/renders/P1_lid.png)

## Using it

- **Button:** each press steps Off, Low, Medium, High, Off. **The fan never runs while USB-C is plugged in.**
- **Light ring:** one, two or three white segments = Low, Medium, High. Amber and red show the battery state and faults (the exact pattern is set by the firmware, which is not written yet).
- **Lift it by the head only.** The rim, the seat ring and the glass are hot bare metal and glass after cooking.
- **Locking turns:** the drum locks with 30 deg clockwise seen from above (LOCK arrow); the cartridge locks with 20 deg clockwise as you look into the upturned lid (sight marks meet). Turn the other way to take them off.
- **Wash the basket by hand only** (no dishwasher). Keep water away from the head. If the rim got wet, stand the lid on its edge for a minute and let it dry: the rim's band is hollow and breathes through twelve small slots under the top ring's edge.
- **Charge with any 5 V USB-C phone charger.** Charging pauses while the cell is too hot.
- **Battery:** connect it only with USB unplugged and after checking its polarity with the multimeter (red = +). The board's reverse-pack protection does not work while USB-C is plugged in.
- **Built for induction and electric hobs. Never use it on a high gas flame.**
- **Food cooked under this prototype is not eaten.**
