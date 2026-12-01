# PanHalo prototype P1: the JLC build package (brief from the lead engineer)

Date: 23 November 2026. This brief starts a new phase. It is binding for every agent that works on it.

## 1. What the founder asked for (their words, shortened only where marked)

"The biggest thing is this prototype. I'd rather have the model CAD'ed up along with a PCB designed etc. So we can outsource all of the parts to be manufactured and ordered with like JLC or something. That way, we just have to assemble the unit with screws or snap or whatever and do very little soldering or whatever. Also I think we would end up using glass but for now it would need to be manufacturable / outsourceable. I use mostly JLC which makes parts out of a ton of different materials so figure out what would be best. All of these parts will be ordered from JLC, even the PCB. Overall, this needs to be foolproof COMPLETELY. Parts need to fit perfectly, assemble perfectly, and function perfectly. As far as other parts like the filter, include a link where I can buy material for this ideally off of Amazon. The silicone ring will also need to be outsourced, so for now maybe there is a material that will work well for this from JLC. Again you need to do EVERYTHING from making sure the LED display is good and cheap, if you decide to use diffusive plastic and an LED to make that strip or whatever, to making sure the battery has a USB-C port for charging, to cheap temperature sensors, to how the silicone / whatever material lid lip mates with the dome shape, the fan shape and dimensions, making sure the filter doesn't choke out the fan etc, a motor driver on the PCB you design along with some sort of connecting point for the motor etc. Ideally the button is attached to the PCB or maybe it's an external button that connects to the board with jumpers. You need to also make sure the other components, like the motor, button, battery, filter, etc are purchasable with the dimensions that you put in the CAD. This CAD model needs to be pristine and DFM ready for this model. The CAD model should have everything from the parts you design, to the off-the-shelf components, to a 3D model of the PCB you design, to how everything is assembled etc. You should return this CAD model along with files for the PCB and anything else you see relevant. The PCB will probably have some microcontroller on it too and a way to flash software on it too! Ideally it's like a super cheap ESP32 or something even cheaper. No reason for a full Arduino or something! For the CAD design, use the best model you see fit for making functional but beautiful parts. Also be in mind how these parts will be manufactured and make sure they can be. When you're done I will also need you to tell me what process / material from JLC will be used to make each part. [...] We will need to have this work the first time the parts are ordered since lead times are long so you need to absolutely confirm everything is easy to assemble and FULLY functional."

The founder also said: the look of the design is "decent"; the sensing parts are welcome "if you can make it work". ("Motor" in their vocabulary means the blower fan.)

## 2. What P1 is

P1 is a prototype of the V2 design (review page, `docs/V2_design_spec.md`, CAD V4) re-engineered so that:
- every custom part is made by JLC (JLCPCB boards with assembly, JLC3DP prints, JLCCNC machined or sheet-metal parts);
- everything else is a standard part that can be bought, with a link, and its real dimensions are in the CAD;
- the founder assembles it with screws, snaps and plug-in connectors, and solders nothing (or close to nothing);
- it works the first time.

P1 keeps the V2 air path, because that is what the simulations support: fresh air in at the foot of the drum, down the hub, out of a 2.0 mm nozzle along the inside of the dome; fumes in through a perforated cone near the centre; flat pleated filter; carbon; fan; clean air out of a seam aimed 30 degrees up. Sizes that set the air path (CAD V4 `cad/out_v4/checks.txt`, `cad/PARAMS_v4.md`) are kept unless this brief says otherwise. Read decision record `docs/V2_lead_decisions.md` sections 10 to 12 for why the air path is what it is.

## 3. The lead's design directions for P1 (defaults; the research step confirms or corrects them with facts)

1. **Fan: a bought blower with its driver inside, not a custom wheel.** A 12 V centrifugal blower of the 75 to 76 mm x 30 mm class with PWM speed input and a tachometer output, chosen from a distributor's stock with a full datasheet and fan curve. It must reach the High point (about 216 Pa at 7.2 L/s of warm air) with margin and run quietly at part speed for Medium (125 Pa at 5.1 L/s) and Low (89 Pa at 4.0 L/s). It lies flat in the drum with its inlet down over the chimney and its outlet into the drum's collector; the 30-degree seam stays. The drum may grow in height and a little in diameter to take it; say by how much. Reason: it is the only way to be sure of the air on the first order. The custom 80 mm wheel is a later step with a fan maker.
2. **Electronics: two JLC-assembled boards and plug-in cables.**
   - Head board (in the grip head, cool): ESP32-C3 module (native USB, so the same USB-C socket charges the cell and flashes the firmware), USB-C socket on the board edge at the back of the head, single-cell charger with temperature cut-off, cell protection, 3.3 V supply that holds over the whole cell voltage range, the light ring's LEDs, the push button (a tactile switch under the top cap), reset and boot buttons, connectors for the cell and for two temperature probes.
   - Power board (at the foot of the neck on the aluminium plate, where the fan's air cools it): the 12 V boost converter with enable and soft start, the 4-pin blower connector, the exhaust temperature probe connector, terminals for the fire thermostat, the cartridge-presence switch input.
   - One pre-made cable between the boards. Every external part plugs in: cell pack with its own connector and protection, pre-wired temperature probes, the blower's own lead.
   - Parts chosen from JLC's assembly library (give LCSC numbers), basic parts where possible, nothing that needs a programmer other than USB.
   - Heat rule from decision record 12.6: the cell must not be heated by the electronics. Keep the boost converter out of the head.
3. **Light ring:** LEDs on the head board shining into a printed or machined diffusing ring; three segments for speed, plus amber and red states (decision record section 3 and firmware 0.4). Must work over the whole cell voltage range.
4. **Battery:** one 18650 cell pack with built-in protection and a plug (a standard pre-wired pack), 3,000 mAh class, able to give 2.6 A. USB-C charging on the head board. The prototype's firmware limits follow the bought cell's ratings (if it is rated to 60 C, the stop is at or below that).
5. **Dome:** clear polycarbonate machined by JLCCNC is the first choice (heat and visibility: the tests need to see the smoke). The research step confirms that JLC can make a 280 mm x 66 mm thin dome and what it costs, and names the fall-back (for example an MJF nylon dome). Glass comes later.
6. **Rim seal:** no JLC plastic survives a 200 C pan rim, so the soft part is a bought silicone sheet (food grade, 230 C) cut as one flat ring, clamped by screws to a rigid ring made by JLC (aluminium sheet or machined), with the dome bolted to that ring through a gasket. One flat seat for every pan from 10 to 12.5 in. The research step confirms materials and proposes the exact construction.
7. **Basket:** metal, not plastic (it sits over hot fat). First choice: laser-sintered stainless or aluminium from JLC3DP if they can print thin walls and 1.5 mm holes; otherwise sheet metal. Same inside shape as CAD V4 (drum, sloped flange, perforated cone, drip dish).
8. **Housings (hub, nut or clamp ring, cartridge frame and cap, drum, neck, head):** JLC MJF nylon unless the research step shows a better material; screws into captive nuts, no glue, no heat-set inserts unless unavoidable.
9. **Filter cartridge:** a disc cut from a bought mini-pleat filter panel with a printed cutting guide, held in a printed frame, plus bought activated-carbon material; give exact products and links, and check the pressure loss against the blower's curve.
10. **Fewer features where they add risk.** Keep: three speeds, light ring, button, charging, cell protection, cell and exhaust temperature limits, fire stop, cartridge-presence interlock (a reed switch is acceptable). Anything else waits.

## 4. What "foolproof" means here: how the package is verified before anything is ordered

1. Every bought part is in the CAD at its datasheet dimensions, with its tolerance, and has a link and a second source.
2. Every JLC part has: process, material, colour or finish, the process's design rules checked (minimum wall, hole, gap, text, thread, maximum size), tolerances and fits chosen from JLC's stated accuracy, and an order sheet ready to paste.
3. CAD checks: no interference; assembly sweeps for every part in assembly order; tool access for every screw; fit allowances by process; mass; the flow areas of CAD V4 preserved.
4. Boards: schematic review by a second engineer; ERC and DRC clean; power and thermal budgets; every connector pin-checked against the mating part's datasheet; Gerbers, BOM and placement files in JLC's format; a 3D model of each board in the CAD.
5. Firmware: built for the ESP32-C3 with the real pin map, and its logic tested on the host harness.
6. An assembly guide with pictures from the CAD, a first-power-on checklist, and a list of what is NOT verified (anything that could not be checked from here, such as live stock, prices and listings).

## 5. Limits of this workspace

- Web search is nearly used up for this project and pages cannot be fetched. Use searches only for facts that decide a choice (JLC capabilities, a blower's datasheet values, a part's dimensions), and mark everything that could not be confirmed. The founder will be asked to open each link and confirm stock before ordering.
- Never write AI model names into files. SI units; pan sizes in inches.
- Write for the founder: plain words first.

## 6. Folder layout for P1

`/home/user/panhalo/proto/`: this brief; `research/` (JLC processes, bought parts); `cad/` (CadQuery sources, STEP, drawings, order sheets); `pcb/` (KiCad projects, fabrication outputs); `firmware/`; `docs/` (architecture, assembly guide, order list, verification report).

## 7. Lead rulings after the groundwork (24 November; they replace section 3 where they differ)

The two research reports are in `research/` (R1 JLC processes, R2 bought parts). Read them in full. These rulings answer the decisions they put to the lead.

1. **Fan. The first order carries two fan modules, so that it cannot fail on the fan.** No blower that can be bought meets the design: the 75 mm class is loud at Medium (about 55 dBA, estimate) and weak at High (about 4.8 L/s instead of 6); the 97 mm class makes the drum 150 mm across. Noise and size were the founder's two main complaints about their first build, so a bought blower alone would prove the air path but not the product.
   - **Module B, the certain one:** the bought blower Same Sky CBM-7530BF-160-540-22 (75.7 x 75.7 x 30 mm, 12 V, PWM and tachometer) in its own drum (about 14 mm taller). It guarantees that the air tests can run. Its limits are stated plainly: louder, High weaker, shorter runtime, rated to 70 C (Low steps up to Medium above an exhaust of about 70 C; spare blowers are bought).
   - **Module W, the product's fan, to be proven:** the 80 mm backward-curved wheel of the V2 design, printed in MJF nylon, on a bought brushless outrunner motor, in the V2-size drum (or as close to it as the motor allows). Motor and driver are chosen for: no soldering (pre-fitted connectors), 80 C air and a 120 C soak (magnet grade, bearings), a speed signal for closed-loop control, headroom in speed (the wheel's real curve is unknown, so the firmware must be able to run it 30 % faster than the design speed), and parts whose dimensions are certain. The driver may be a bought speed controller plugged into the power board, or a driver chip on the power board if its datasheet supports this motor and it can be configured without a vendor tool; say which and why. The wheel's design (blade count, angles, widths, hub, balance features) is set out with its expected curve and the method used.
   - **Both drums mount on the same hub, neck and head, and the same two boards drive either module** (12 V for the blower's 4-pin header; whatever Module W needs).
   - If Module W cannot be made safe to order on the facts available, say so plainly and make it a documented second order; P1 then ships with Module B alone.
2. **Filter pack.** No bought panel with 10 mm pleats exists (R2). P1's pack is folded from bought low-resistance filter media on a pleating press that is part of the JLC order, together with the cutting guides and the frame. The architecture gives the pleat pitch options with the media area and pressure loss of each against each fan module's margin, and picks the coarsest pitch that the fans can carry, because coarse pleats are easier to fold well. The frame accepts a pack 10 to 12 mm deep. The food room under the basket (30 mm under the dish) may not shrink. A custom mini-pleat sample from a filter maker is an optional parallel enquiry, not part of the plan. Media rule: 46 Pa or less at 5.3 cm/s as a flat sheet; never glass-fibre H13.
3. **Carbon:** the 20 mm honeycomb block; the CAD adopts 20 mm.
4. **Battery:** the specialist's one-cell pack with protection board and bare leads (R2), into a pluggable screw terminal with reverse-polarity protection on the head board. P1's firmware stops discharge at 60 C and keeps the charge window of 5 to 43 C. Head cradle sized for 20 x 71 mm plus the lead bend.
5. **Bare-lead parts** (blower, battery, thermostat, reed switch) go into pluggable screw terminals. The founder solders nothing.
6. **Dome:** machined clear polycarbonate, with a quote requested before anything else is ordered. The fall-back, if the quote is unacceptable, is an MJF nylon dome with machined polycarbonate windows only if that is simple; otherwise a plain nylon dome for the first air tests.
7. **Basket:** laser-sintered 316L with the walls JLC advises. P1 is heavier than the design because of it; say by how much. The inside shape, the cone's open area and the drip dish stay as CAD V4.
8. **Seal stack at the dome's edge:** the seat plane and the food room are kept; the dome's edge is trimmed or the ring is shaped to pay for the stack.
9. **The cartridge's top cap** (it sets the 2.0 mm nozzle) is machined acetal; the light ring is machined frosted acrylic; housings are MJF nylon with 0.6 mm clearance per side on moving fits and coarse threads or screws only (R1 section 6).
10. **What P1 does not try to show:** the V2 runtime and the V2 noise with Module B; the glass dome; the production silicone rim; dishwasher life. The architecture says so on its first page.

## 8. Lead rulings on the P1 architecture (24 November; they amend `docs/P1_architecture.md`, which is otherwise accepted as the design to build)

The architecture's 21 questions (its section 9) are answered here by number. Where a ruling changes the architecture, the build jobs follow the ruling and say in their reports what they changed.

**Two things in the architecture are not accepted, because they work against what the founder asked this redesign for (smaller, quieter, lighter, not tall):**

- **Mass (question 10).** About 1.8 kg is not acceptable. **Target for P1 with Module B: 1,300 g or less, reported part by part.** To get there:
  - The basket is machined aluminium (6061, walls 1.0 to 1.2 mm, clear anodised), not printed stainless. The smoke inlet on the cone becomes radial slots 1.5 mm wide milled from above, with the same open area as CAD V4 (12.7 cm2 or more) and the same margins to the dish floor; the mesh sleeve and its retainer stay. If JLCCNC cannot make that shape, say exactly why and fall back to printed stainless at the thinnest wall JLC accepts. The hole test coupon is then not needed; a quote is.
  - The rim: seat ring 1.0 mm aluminium (the dome's bolted flange stiffens it; add a formed or bolted stiffener only if a calculation shows the ring needs one), silicone 2 mm, clamp bands and clamp ring 1.0 mm. Report the rim's mass.
- **Height of Module B (question 2).** A drum 28 mm taller is too much. **Module B has no distributing plenum:** the blower's outlet feeds a short diffuser to a seam over part of the drum's circumference (about 120 to 180 degrees, on the side away from the pan handle), aimed 30 degrees up, with the same sharp lower lip. The seam's net area is 13 cm2 or more. The rest of the circumference is closed. The drum is then about 17 to 18 mm taller than CAD V4, and 123 mm across if the blower's corners allow (131 mm at most). The full ring seam returns with Module W. Say in the documents that P1 with Module B does not test the ring seam of the simulations, and that the fresh-air gap opposite the outlet draws room air.
  - **Target: grip-head top no more than about 163 mm above the pan rim with Module B.** State the number reached.

**Answers by number:**
1. Module W as a documented second order: accepted. The first order carries its port, the cable, the firmware profile and every shared part. If time allows after everything for the first order is finished and verified, the Module W parts are designed up to "ready except for the motor's confirmation", with the list of facts the founder must confirm for two or three candidate motors.
2. See above (no plenum; partial seam).
3. Head up to 86 x 29.5 mm and neck up to 56 x 15 mm: accepted as upper limits; make them smaller where the parts allow.
4. Hall switch on a small third board instead of the reed switch: accepted.
5. Dome hole 99 mm for the polycarbonate dome: accepted.
6. Pleat pitch 3.0 mm, 46 pleats, 10 mm deep: accepted.
7. Head board assembled on both sides: accepted.
8. Basket on three snap fingers of the cap; nozzle preload from printed leaf springs in the hub slots; a spare hub with stiffer springs: accepted. With the aluminium basket, re-check the snap.
9. The taped-shut hole ring machined into the dome: include it.
10. See above (mass).
11. Head heat with Module B over the V2 limits: accepted for P1; rule S1 with P1's heater values decides.
12. Food cooked under P1 is not eaten: accepted; the assembly guide says so on its first page.
13. Seam lip as printed: accepted.
14. Low steps up to Medium above 72 C exhaust with Module B: accepted.
15. Logs to flash: accepted. A debug build in which the USB serial port works while the fan runs, with charging held off, is allowed and wanted for bench work.
16. Fire thermostat: in the exhaust gas after the blower where the drum allows it, otherwise against the aluminium plate; 150 C part.
17. Twelve-way cable: accepted.
18. Module W driver as a separate JLC board in the second order: accepted.
19. Order sequence with gates: accepted, updated for the aluminium basket (a quote instead of the coupon).
20. Rig-only interlock bypass jumper: accepted.
21. Ask for an acrylic quote alongside the polycarbonate dome: accepted.

**For every build job:**
- This machine has restarted without warning during long jobs. Save work to disk early and often; if your output files already exist when you start, read them and continue.
- No memory-heavy 3D ray-traced renders of boards. CAD pictures are rendered at modest quality.
- The look matters: P1 keeps the V2 design language (dark matte grip head with the light ring, neck, drum, clear dome, slim rim). The founder called the look "decent" and wants the model pristine.

## 9. New requirement from the founder (27 November) and what follows from it

The founder's words: "continue, and make sure that it will remove the heat! and not steam meat on gas too. Overall keep assembly as simple as possible and make the device well engineered while keeping cost reasonable for this prototype but make sure it is fully fleshed out."

1. **Gas hobs are now a requirement, not a later test.** On gas, well over half the burner's heat rises round the pan as hot combustion gas and passes the lid's rim, dome and puck. A gas study is running (`analysis/cfd/gas/`, `proto/docs/P1_gas_thermal.md`, `proto/docs/P1_gas_design.md`) and a second research round (`proto/research/R3` motor and driver, `R4` dome sources, `R5` heat-tolerant filter and fan). The lead rules on the gas design when they report; the mechanical build waits for that ruling. Until then, treat these as likely: a polycarbonate dome is not usable on gas (the dome for gas is glass); the bought blower (rated 70 C) is not the fan for gas, so the printed wheel on a heat-tolerant motor moves into the first order; the cartridge cap, the filter media and the battery pocket are designed for the gas temperatures.
2. **"Remove the heat" and "do not steam the meat"** are to be shown with numbers for four situations (open pan, plain lid, this lid on induction, this lid on gas) in the gas study's interior report, and the prototype's tests must measure them.
3. **Assembly as simple as possible:** fewer parts and fewer steps win over elegance of an individual part; every step is checked in the model; plug-in connections only.
4. **Cost reasonable for a prototype:** each expensive part (the dome, the basket, anything machined from a large block) needs a cheaper alternative considered and the choice justified.
5. **Fully fleshed out:** nothing is left as "to be designed". Where a fact cannot be confirmed from here, the document says exactly what the founder must check and where.

## 10. Low profile (founder, 28 November) and the gas ruling from the exterior study. This section wins over sections 3, 7, 8 and 9 and over `docs/P1_architecture.md` wherever they differ.

The founder's words, after being told the drum would grow about 15 mm: "This needs to be low profile!! Cant be taller than review page, if anything it must be shorter".

### 10.1 Height: binding numbers

Frame as before: z = 0 at the dome's top surface at the hole edge (r 46); the pans sit on the seat plane at z -73.0.

| | Review page (CAD V4) | P1 limit | P1 target |
|---|---|---|---|
| Pan-rim seat plane to the top of the grip head | 133.0 mm | **133.0 mm** (head top at z 60.0 or lower) | **128 mm** (head top at z 55.0 or lower) |
| Dome and rim, seat plane to hole plane | 73.0 | 73.0 (unchanged) | 73.0 |
| Drum | 0.3 to 27.0, dia 123 | unchanged | unchanged |
| Neck | 27.0 to 37.0, dia 50 | 10.0 high, dia 50 | 10.0 high, dia 50 |
| Grip head | 37.0 to 60.0, dia 74 | to z 60.0 at most, dia 80 at most | 37.0 to 55.0 (18.0 high) |

- No module, option or accessory of the first order may exceed the limit. Every report states the height reached.
- Withdrawn: section 8's "about 163 mm", the architecture's 155 to 173 mm, and its drum, neck and head sizes (its 3.1 to 3.3 and 3.6).
- **Not allowed as ways to save height,** because they carry the simulations and the founder's food-clearance rule: the food room (30 mm under the dish), the dome's shape and hole plane, and the drum's outside (dia 123, z 0.3 to 27.0, the fresh-air gap at its foot, the seam and its 30 degree angle).
- The neck stays 10 mm: it is the finger room under the head and the heat break above the drum.

### 10.2 The three things that made P1 tall, and what replaces each

**1. The fan. There is no bought blower in P1.** Module B is deleted (a 30 mm blower cannot fit a 27 mm drum, and it is rated to 70 C). The fan is the V2 wheel (80 mm, backward-curved, CAD V4 geometry) on a **flat brushless outrunner motor that sits wholly inside the wheel's hub cup**.
- The motor's mounting face bolts from above into a shallow aluminium hat: a pocket that rises at most 3.5 mm above the drum top, inside the neck, within r 17. The bell face then sits about where V4's hub nose is (z 14 to 15), and the short shaft stub ends above the inlet guard. The motor's leads leave upward through the hat. The drum does not grow.
- Envelope the motor must meet (research R6 finds the part): outside diameter 26 mm or less, 14.5 mm or less from mounting face to bell face, shaft stub 4.5 mm or less beyond the bell face, screw holes in the bell face for the hub, 1,500 to 3,000 rpm per volt, magnets rated 150 C (grade SH) or better stated by the maker or seller.
- The wheel fastens to the bell through a machined aluminium hub adapter that centres on the bell.
- Scorpion SII-2205 (23 mm long) is withdrawn: it needs a drum 15 mm taller.
- Because the wheel has never been run, the first order carries the V2 wheel, one spare of it, and one tuning variant with more pressure in the same envelope (the CAD job proposes it), all printed. The speed headroom of 30 % stays.

**2. The electronics. One main board, in the head. No board in the neck.**
- The power stage (step-up converter, electronic fuse, current measurement, the MCF8316A motor driver) moves onto the head board. The power board M-E02, the 12-way cable and every plug-in screw terminal (they stand 12 to 14 mm tall) are deleted. The Hall board M-E03 stays.
- The neck holds only the motor hat, the fire thermostat, the wires and the heat shield.
- Wire ends (the motor's three leads, the thermostat's two) go into push-in surface-mount terminals 5 mm tall or less; everything else plugs in. Still no soldering by the founder. Solder pads beside each terminal are the fall-back.
- **Supply voltage of the motor driver: as low as the chosen motor allows** with the 30 % speed headroom (expected 6 to 9 V; 12 V was the bought blower's need). Lower voltage means less heat in the head.
- Heat budget inside the head, to be shown by calculation: 0.60 W or less at Medium, 0.45 W or less at Low, everything counted. The parts that make the heat sit at the board's edge, on the top face, away from the cell.
- A place for a bought hobby speed controller (three pads: supply, ground, signal) stays as the fall-back if the driver chip cannot be made to run the motor.

**3. The battery. A flat pack under the board, not a round cell.**
- A lithium-polymer (or flat prismatic) pack 10.5 mm thick or less, with its own protection circuit and a factory-fitted plug, 2,500 mAh or more (3,000 mAh wanted), lying flat on the head's floor (research R7 finds the part and its real dimensions). It replaces the 18650 pack (19.5 mm thick, 71 mm long, stiff leads into a tall terminal).
- Stated consequence: flat packs are rated to 60 C in discharge; the round cell was rated to 75 C. P1's rules stay: stop at 60 C, charge only between 5 and 43 C, dummy-cell heat test (rule S1) before a live cell goes near a hot pan.
- The firmware holds the battery current at or under the plug's rating (2 A for the usual JST PH plug).

### 10.3 The head: target stack (z above the head's underside at 37.0)

| Layer | Thickness (mm) | Notes |
|---|---|---|
| Floor, nylon, bright foil on its inner face | 1.5 | Two kidney slots beside the cell bring the wires up from the neck |
| Pad | 0.5 to 1.0 | Soft, heat-insulating (aerogel or silicone foam sheet); 1.0 if the stack allows |
| Cell pack | 10.5 at most | Footprint about 40 x 62; nothing presses on it |
| Room for the cell to swell | 1.0 | |
| Main board | 1.0 | Four copper layers; carried on posts beside the cell, not by the cell |
| Parts on the board's top face | 2.0 at most | Light ring LEDs, the button's switch, flat chips |
| Clearance and top cap | 0.4 + 1.5 | Button cap and light ring as the V2 look; cap and top ring in black anodised aluminium (see below) |
| **Total** | **18.9 at most; aim for 18.0** | Head top at z 55.0 to 55.9 |

- Tall parts (inductors, the ESP32 module, connectors, the USB-C socket) hang from the board's underside in the two D-shaped spaces beside the cell. Connectors there are plugged with the board held beside the head, before it is lowered; the model must show the wire lengths and where the slack lies.
- The button: one cap, pressing a low switch on the board's top face (or three in parallel under three posts if one switch over the cell's span is not stiff enough). The board must not bend onto the cell: show the deflection under a 10 N press.
- Head diameter: as small as the pack allows, 80 mm at most.
- **Heat: an insulated floor and an open top.** Most of the heat that reaches the cell comes from below (the warm drum top and the warm air under the head). So the floor under the cell is insulated (foil and pad), and the parts that make heat on the board (step-up converter, motor driver) sit on its top face and are coupled by a thermal pad to a top cap and top ring of machined aluminium, anodised black, which shed it upward. First estimate with the heat model of `docs/electronics.md` B7: the cell settles near 51 C at Medium on induction with that coupling (the review-page design: 50.7 C) and near 56 C without it. The coupling is therefore part of the design, not an option.
- The motor's and thermostat's leads keep their full length (100 mm or more) between the hot hat and the board, so their copper does not carry the motor's heat into the head.

### 10.4 What stays, what goes

Stays from sections 7 to 9 and the architecture: the lid below the hole plane (rim stack idea, basket in machined aluminium with milled slots, mesh sleeve, cartridge layout, pleating press, 20 mm carbon, nozzle set by the cap's ribs); the Hall switch on its small board; the ESP32-C3, the light ring, one button, USB-C charging and flashing; the fire thermostat (150 C, in series with the motor driver's supply, on the aluminium hat); the exhaust temperature sensor; logs to flash; the mass target (1,300 g or less); the part-numbering scheme; the gates before ordering.

Goes: Module B and everything written for it (its drum, the partial seam, the 4-way blower terminal, the 70 C rules); the power board and the 12-way cable; the 18650 pack, its cradle and terminal; the polycarbonate dome and its bolted flange, clamp ring and 99 mm hole (10.5); the printed coarse thread on the nut (10.5).

`docs/P1_architecture.md` is now out of date in all of these. A second revision, `docs/P1_architecture_r2.md`, replaces it as the one design definition the build jobs follow; until it exists, this section governs.

### 10.5 Gas: what the exterior study found, and what P1 does about it

Source: `analysis/cfd/gas/gas_exterior.md` (model estimates for still air; not measured). The interior and part-temperature results are still to come and may tighten the material choices below.

**Findings.** On a gas hob about half of the burner's heat leaves under the pan as hot gas, climbs round the pan and then up the outside of the dome to the fresh-air gap, where the lid breathes it in.
- Air the lid breathes: 131 C at a medium flame (1.8 kW), 218 C at a high flame (3.5 kW); 37 C on induction.
- Exhaust (estimate): 172 C and 263 C; 71 C on induction. Air round the grip head: 130 C and 218 C; 47 C on induction.
- Outer glass up to 154 C and 215 C; gas at the rim 190 to 290 C; the silicone brim up to 244 C and 352 C (upper bound).
- That air is dry (dew point 27 to 32 C), so it does not steam the food.
- No rim deflector helped by more than about 10 K. A 250 mm "visor" disc round the drum brought the intake to 90 C at the medium flame, but it covers the glass; it is not part of P1.
- The model makes the hot gas a closed ring in still air, which is the worst case; a real kitchen is probably milder, by an amount only a test can give.

**What follows.**
1. No design of this lid can run for long over a medium or high gas flame in that worst case: the battery (60 C), the electronics (85 to 125 C) and plastics sit in air well above 100 C. P1 is therefore built to **survive gas, protect itself, and measure it**, and the founder is told so plainly, with the expected minutes of running.
2. **Dome: tempered glass, 3.0 mm, sphere R 172, hole dia 92, from a pan-lid factory to our drawing (R4).** It is the only dome of P1. No polycarbonate dome: it cannot stand the rim of a gas flame, and a second rim design is not worth its cost.
3. **Machined aluminium (6061, anodised) for the parts inside the dome's core that are clamped or set a gap:** the hub, the clamp nut (so the fine thread of V4 can be cut and the glass keeps its 92 mm hole), the cartridge's top cap (it sets the 2.0 mm nozzle), and the cartridge frame and chimney. The nozzle preload comes from a bought spring element (wave spring, O-ring or silicone foam ring), not from printed leaf springs.
4. **Drum, neck and head: printed nylon (MJF PA12),** which is quiet, light and close to the production plastic. Its limit is about 110 C continuous and 150 C for minutes; it melts at 187 C. Metal spacers under every screw that is loaded while hot. **P1 must not be used on a high gas flame;** the guide says so on its first page.
5. **Filter for gas:** glass-fibre media and silicone sealant (R5). The Amazon media is for induction and electric hobs only.
6. **Motor:** magnets of grade SH (150 C) or better; the hat conducts its heat to the drum top.
7. **Sensors:** exhaust air (seam roof), intake air (in the fresh-air path under the drum), cell, board, plus two spare probe sockets for tests (for example the air under the head's rim). All logged.
8. **Firmware rules for heat** (first values; the tests adjust them): exhaust 110 C or more for 60 s, go to High and show amber; exhaust 130 C or more, or intake 120 C or more, stop the fan and show red ("take the lid off the flame"); cell 55 C, step Low up to Medium; cell 60 C, stop. Every stop is written to the log with all temperatures.
9. **Electronics for heat:** parts on the main board rated to 105 C or more wherever the part exists in that grade (the ESP32-C3 module in its 105 C version); none under 85 C.
10. **The answer owed to the founder** (from the interior study when it reports): for an open pan, a plain lid, this lid on induction and this lid on gas, the air temperature and humidity over the food, and the minutes P1 can run on a gas flame before it protects itself.
11. **A test the founder can do now, before anything is ordered:** a plain glass lid on a 12 in pan on their own gas burner at their usual searing flame, an oven or meat thermometer probe held in the air 2 to 3 cm above the lid's knob for five minutes. Under about 60 C: P1's low head is fine on that stove. Over about 90 C: the head needs a heat buffer before gas use (10.6).

### 10.6 Kept in reserve, not in the first order

- A taller "gas head" (up to 21 mm, still under the limit) with a heat-storing layer round the cell.
- An aluminium drum set and wheel, if the gas tests show the nylon drum is the first thing to give up.
- The visor disc of the gas study as a clip-on test part.

### 10.7 Amendment after the third research round (28 November, later). Where it differs from 10.2 to 10.5 above, this wins.

Research R6 (motor), R7 (battery) and R8 (low board parts) are in `research/`. Three things follow.

**1. The fan's power stage goes back to the foot of the neck. Two boards, not one.** (This reverses 10.2 item 2 and the "open top" paragraph of 10.3.)
- Why: R6 puts the losses of the step-up converter and motor driver at about 0.44 W at Low and 0.63 W at Medium. With the heat model of `docs/electronics.md` B7, each watt released inside the head warms the cell by about 14 K, so that heat would put the cell near 54 C in a long cook at Medium, against a pack limit of 55 to 60 C (R7). The reviewed design already ruled this (lead decisions 12.1 and 12.6): the head's own heat stays at **0.3 W or less at Medium and 0.6 W or less at High**. That limit is restored.
- **Fan board (number M-E02, a new design):** a small round board on top of the motor's aluminium hat, inside the neck, bonded to the hat by a thermal pad so that its heat goes through the hat into the fan chamber. It carries the step-up converter (battery to a fixed 9.0 V), the electronic fuse, the current measurement, the MCF8316A motor driver, the push-in terminals for the motor's and the thermostat's leads and for the two supply wires from the head, the sockets for the sensor boards, a temperature sensor against the hat, and the analogue-to-digital converters for the probes. Everything on it fits under 4.5 mm above the board (hat top z 30.5, head floor z 37.0). If the board cannot be made to fit a 50 mm neck, the neck may grow to 56 mm across; its height stays 10 mm.
- **Head board (M-E01):** the battery side and the user side only: battery socket with reverse-polarity protection and fuse, USB-C and charger, 3.3 V supply, the ESP32-C3 module, light ring, button, accelerometer, the cell and board temperature sensors, the switch that feeds the fan board, test pads.
- **Between the two:** two supply wires (22 AWG silicone, push-in terminals at both ends) and one ready-made four-wire signal cable carrying 3.3 V, ground and the I2C bus. Speed and faults are read from the driver over I2C. The fan board's bus must not hang the head's bus when the fan board is unpowered (an isolator or a second pin pair: the board job decides).
- **A hardware interlock on the fan board:** the cartridge's Hall switch holds the motor driver off directly, without the firmware.
- **Sensors as small JLC boards with sockets, joined by ready-made cables; the founder crimps and solders nothing:** M-E03 in the lower drum (Hall switch, and a temperature bead standing in the fresh-air path), M-E04 at the seam roof (exhaust temperature), and spare M-E04 boards for test probes. Their wires cross the seam inside one widened service strut whose passage takes the cable's plug; the seam's net area stays 13.0 cm2 or more.
- **Connectors by heat:** the fan board runs at about 90 to 97 C on induction (the hat sits some 15 to 18 K above the exhaust). Its terminals and sockets must be rated 105 C: WAGO 2060 (three-pole, LCSC C2765056) for wires; for signals a 105 C family with ready-made cable assemblies (Molex PicoBlade through JLCPCB's parts sourcing is the lead's first choice; JST SH with a stated waiver if it cannot be had). Capacitors on the fan board X7R or better.
- **Fire thermostat:** 130 C, normally closed, automatic reset, on the hat, in series with the fan board's supply. It now also guards the motor's magnets and the board. The firmware stops the fan at 115 C on the hat sensor.
- Gas consequence, stated: with its electronics on the hat, P1 stops at about 100 C of exhaust rather than 130 C. In the simulated worst case it stops either way.
- With the power stage out of the head, the aluminium top cap is no longer needed for cooling. The insulated floor (foil and pad under the cell) stays. The top cap and top ring may be printed nylon or machined (the architect chooses for feel and cost).

**2. The motor (R6).**
- First choice: FlyFishRC Flash 2004 1800KV (26.0 mm across, 16.5 mm long with its 1.5 mm shaft stub, 4 x M2 base screws, 22 AWG leads 150 mm, N52SH magnets stated by the maker). Second source taken by the same parts: FlyFishRC Flash 1804 2450KV (23.8 mm across; sold on Amazon). Different-maker fall-back for induction only: T-Motor F2004 1700KV.
- The hat's ceiling underside at z 29.0, top at z 30.5; shims of 0 to 1.0 mm set the bell face; an aluminium hub cup centred on the shaft stub and held by the two bell-face screws carries the printed wheel on a flange. Balance weights go on the underside of the back plate.
- **Gate before any made part is ordered: buy three Flash 2004 and two Flash 1804, and measure the sixteen items of R6 section 10.** The hat, hub cup, shims and wheel are released only after that.
- Battery current is held at 2.0 A or less (the plug's rating), so High may fall a few per cent on a low battery.

**3. The battery (R7).**
- Pocket: 63.0 x 41.5 mm between ribs, 12.0 mm from the floor to the board's underside (pad 0.5, pack 10.0, room to swell 1.5). Head 80 mm across.
- Two packs fit it and both are bought (about $45 together): **Jauch LP103450JH+PCM+PTC** (1,920 mAh, rated to 60 C, bare wires into a push-in terminal, foam spacers in the pocket) for the first heat tests, and **US Electronics USE-104060-3K-PCBJST** (3,000 mAh, rated to 55 C, JST PH plug) for runtime once the dummy-cell test shows the head stays under 50 C. The head board has both a PH socket and a push-in terminal for the battery, and the firmware has a pack setting (stop at 60 C or 55 C; current limit).
- Plug polarity has no standard: the board is protected against a reversed pack, and the guide has the founder check each pack with a meter first.
- Recorded for the product decision after P1's measurements: the earlier research (K08) advised a hard-case cell, not a soft pouch, in a hot knob. No hard-case pack of this size with protection and leads could be bought. If P1 shows the head too warm for a pouch, the choices are a hard-case flat cell at about two thirds of the capacity, or the round cell in a head 5 mm taller.
- **Gas tests are run without a lithium cell:** a dummy cell with a temperature sensor in the pocket and power through the USB-C socket from a supply on the counter (bench mode). No live cell goes over a gas flame until those tests have shown the pocket temperature.

**4. Other rulings from R8.** The USB-C socket may be an 80 or 85 C part (it carries no current while the head is hot). The light ring is frosted polycarbonate or white nylon, not acrylic. The button's switch is the 1.5 mm TS-1187A class. The ESP32-C3-MINI-1 in its 105 C version. No through-hole part whose pins stand more than 2.0 mm above the head board's top face.

### 10.8 Rulings after the upper-lid definition, the lower-lid check, R9, R10 and the gas study (28 November, later still). Where it differs from anything above, this wins.

**1. Upper-lid definition (`docs/P1_architecture_r2.md`): its decisions D-1 to D-24 are accepted as recommended,** with these additions.
- D-12 (motor seat cut to the measured motor): the seat height is one named parameter. The CAD job exports the hat at the nominal motor height and at -0.4, -0.2, +0.2 and +0.4 mm, so that the founder measures the motor and picks a file. Nobody edits CAD to order a part.
- D-13 (mass): P1 is accepted at about 1.42 kg with 3.0 mm glass. The 1.3 kg target stays the product's target, not P1's.
- D-24 (heat rules): the gas study's values are accepted as firmware constants in one table (hat 105 C; exhaust 110 C for one minute or 125 C at once; gas mode from an intake of 55 C; cell warnings at 45 and 50 C; fan off at 58 C with the 60 C pack and 53 C with the 55 C pack; head board 85 C; no automatic restart; no charging while hot). **A buzzer goes on the head board** (free driver port). **Paraffin sachets and a battery tray are not in the first build** (they add loose parts and wax beside a lithium pack; they are reconsidered after the gas measurement). Foil tape and the aerogel floor stay as the definition has them. The 55 C pack is for induction only. **Glass-fibre filter media on both hobs; charged media is not used.**
- The head-heat model takes the outside heat-transfer values of the gas study's head simulations (about four times the earlier value with the fan running). The correction step re-states the induction pocket temperatures with them.

**2. The joint between the lower lid and the upper lid: binding for both definitions and for the CAD job.** Frame as section 10.1 (z = 0 at the glass top at the hole edge). Where an earlier text of either definition differs, these numbers win.
- Hub top z 3.7; drum lugs z 3.0 to 4.2, r 47.5 to 55.5, at 90, 205 and 330 degrees; chimney top z 8.25, outer r 35.25; well rim r 35.45 to 36.6; inlet guard z 9.5 to 10.0; drum foot z 0.30.
- **Magnets (changed by the lower-lid check): at r 32.1, top face z 7.45 with 3.0 mm glass, at 270, 30 and 150 degrees.** They sit in pockets cut from below with a closed roof, so that a magnet cannot leave towards the fan. **Hall element at r 32.1, z 11.5 or lower.** The field at the element must be at least 1.4 times the switch's highest operate point with 4.2 mm glass, hot; the upper-lid definition states its figure.
- The chimney top comes to within 0.6 mm of the guard with 2.8 mm glass and thin gaskets; the guard does not come lower than z 9.5.
- **The drum's fresh-air seal stands on the well rim:** the sleeve's foot and its sponge ring cover r 35.5 to 37.0 (not r 37.1 to 38.6), with the sponge's squeeze stated and a smoke check for a leak there in the first run.
- **Guard holes over r 29 to 35 are 2.5 mm or smaller.**
- **Turn directions stay as drawn, each clockwise to lock as the cook sees it:** the drum locks clockwise seen from above (30 degrees); the cartridge locks clockwise as the cook looks into the upturned lid (20 degrees). The hub thread is a normal right-hand thread. Both locking turns tighten the hub joint and both unlocking turns would loosen it, so **the clamp nut is locked to the hub by a screw in a notch** (10.9), and a paint mark across hub and glass shows any movement. An arrow and the word LOCK are engraved or printed on the drum top and on the cartridge.
- The hub is kept from turning in the glass hole by a rubber spring ring under its flange (about 1 N m greasy, 3 N m dry). The drum's bayonet must turn free with 0.5 N m or less; the guide says "if the drum does not turn, hold the basket".
- The intake probe is the probe board M-E04 under the deck, not a bought bead in the lower lid.
- One load case for the drum's hooks: the lower lid hanging from the drum when the lid is lifted by the head (lower lid up to 1.40 kg with 4.0 mm glass), with a shock factor of 3 and nylon at 130 C. The hooks are sized for 45 N and are nylon on anodised aluminium.
- The light ring blinks once when the cartridge sensor closes, so that the cook sees "locked".

**3. Gas: what P1 is, in the first order.**
- The inside-of-lid study (`analysis/cfd/gas/gas_interior.md`) and the heat study (`docs/P1_gas_thermal.md`) are accepted as the basis. On a gas flame the lid breathes flame gas (131 C at a medium flame in still air) because the heat rises outside the pan. **While the fan runs the meat is not steamed** (dew point about 60 C, glass clear). **The lid does not remove the heat on gas,** and in the model's worst case the fan electronics stop it after about 4 minutes on a medium flame.
- So: **P1 is built to work on induction and electric hobs, and to survive and measure on gas.** First gas tests are in bench mode with the dummy pack (10.7 item 3). P1 is never used on a high flame. When the ring turns red on gas, the cook lifts the lid off.
- The founder's thermometer test above a plain lid on their own hob comes before any gas use; `P1_gas_thermal.md` section 3.7 turns the reading into minutes.
- **A clip-on intake visor for gas tests** (the only change found that cools the lid's intake: about 81 C instead of 127 C) is modelled as an optional printed part if it fits the rules without touching any other part; it is not in the base order and never changes the base height.
- A lid that works through a whole cook on gas needs a different intake, the fan electronics off the motor's hat, metal in the drum and wheel and the battery out of the hot head. That is a later design, decided after P1's measurements.

**4. Boards: facts from R10 (`research/R10_mcf8316a_open_designs.md`) and R9.**
- The driver chip is MCF8316A1VRGFR exactly. **The first revision's footprint for it is mis-numbered and must not be reused:** pin 1 is on a 12-pad side (pins 1 to 12 long side, 13 to 20 short, 21 to 32 long, 33 to 40 short). The new footprint follows R10 section 2 (lands, the 5.7 x 3.7 mm pad, 16 plugged or tented vias, 12 paste windows), the circuit follows R10 section 3 (22 ohm buck resistor in size 1206, DIR by 10 k to AVDD, BRAKE by 10 k to ground, pins 22 to 25 and 36 to 39 open, a real pull-up on FG, nFAULT brought to the controller).
- **The bus to the driver is used only while the motor stands still.** Speed is commanded by a pulse signal on SPEED/WAKE and read back on FG. The firmware writes and reads back the settings after every power-up, never burns the chip's memory and never sets its self-test bit. Register names and values come from `research/R10_mcf8316a_regs.h`.
- The ESP32-C3-MINI-1 symbol and footprint come from the maker's own library.
- **Every symbol and footprint that is not from the installed KiCad library is checked against two independent sources, pad by pad, and the check is a table in the board's review file.** The placement preview at the order is checked for the pin-1 mark of every chip.
- JLCCNC facts for every machined drawing: no PEEK and no PTFE; anodising is Type II, 8 to 15 micrometres, and the remark "NO bead blasting" is written on thin-walled or finely threaded parts; a 2D drawing states every thread, with tapped holes modelled at tap-drill size; untoleranced sizes are ISO 2768-m; countersinks on laser-cut sheet are not relied on.

### 10.9 Lower lid: rulings after its two independent checks (`docs/review/P1_r2_lid_check_A.md`, `P1_r2_lid_check_B.md`) and R9. Where `docs/P1_r2_lid_group.md` differs, this wins.

The idea of the lower lid is accepted: a factory glass dome, a machined rim that takes up the glass's tolerances, the hub clamped through the one hole, the cartridge on the nut, a floating nozzle ring. **Every finding of the two checks is accepted unless a line below says otherwise.** The seven decisions: (1) mass accepted, 3.0 or 3.2 mm glass asked for first, no saving that costs function; (2) the drawing keeps height 68.3 +/-2.0 and the head stays at 127.6; (3) cartridge on the nut and floating ring accepted with the corrections below; (4) and (5) as below; (6) no hole in the glass but the centre hole; (7) settled in 10.8 item 2.

**The glass dome and its papers (first, because the founder sends them first).**
- The hole is dimensioned at its smallest diameter: "92.0 +0.5 / 0 at the inner face; a 92.0 plug passes", with the wall drawn square to the glass. The drawing's notes are replaced as check A Part 3.3 writes them (no overlapping text, one height value, edge type, flat edge within 0.5).
- The quote request's "option B" (the factory's own mould) becomes: "send us your section; we confirm in writing before samples are made", with heights within 1.5 mm at every radius of the table and the slope at the hole within 0.5 degree. First-article measurements and the highest service temperature are asked for in writing.
- The arrival check accepts 2.8 to 4.2 mm of thickness.
- **Gate: no machined part that follows the dome's shape is ordered before a factory has confirmed the section in writing** (check A Part 3.5 lists those parts).

**Rim.**
- Seat ring: web 1.2 mm everywhere, in one plane with the land; plate 6061-T651; flat within 0.3 when pressed down (not in the free state); the twelve M3 holes tapped right through; threads to gauge after coating; "Type II anodise, NO bead blasting".
- Top ring: bore 278.0 (the dome stays held by metal on gas with the smallest glass); lower inner edge rounded; countersinks sized so that a real M3 head sits between 0.1 proud and 0.5 under flush.
- Edge tube: the cure for finding A-04 is chosen so that the tube has one place it can be (it can neither drop beside the glass edge nor squeeze out past the top ring) at every glass the arrival check accepts, with no new bought part; its joint as finding A-17.
- Shims: the seat gasket is 1.6 mm, or 2.4 mm only under thin, narrow, low glass; the 3.2 mm gasket is deleted. A low dome is made up under the seat ring with 3.0 mm pan silicone.
- **The seat on the pan.** The pan silicone is solid 2.0 mm sheet. It cannot follow a pan that is not flat, so every air test measures and reports the rim leak (feeler and smoke). A softer ring of 3.0 mm closed-cell silicone sponge, cut with the same template, is bought as the alternative for induction if the leak spoils the air-wash. The factory is asked for an edge flat within 0.5.

**Hub and nut.**
- **Lock:** three lumps on the nut, each with an M3 thread and a bought M3 x 6 dog-point set screw, and twelve notches in the end of the hub's sleeve, as check A question 6 dimensions them. One screw is run into a notch after tightening. **Spring:** one ring of the 3 x 2 mm silicone tube in a groove under the hub flange beside a narrowed top gasket. The nut is tightened by feel to about 4 N m, not by a quarter turn; a paint mark is the check.
- The nut's key is a disc of 128 mm with a tongue bent down under the glass (finding A-10); the long flat handle is on the hub's spanner above the glass.
- 1.0 mm or more between the nut and the hub with 3.0 mm glass (finding A-06). Thread grease is a silicone-free food-grade PTFE grease.

**Cartridge.**
- **Ears machined on the chimney** (2.0 wide, 1.3 high, 1.1 proud): no pins, no retaining compound. Slots in the nut as finding A-02's set.
- **Magnets in pockets cut from below, closed on top** (r 32.1, roof 0.8), fixed with a dab of RTV108 and trapped by the carbon plug.
- **Nozzle ring spring: one full ring of the 3 x 2 mm tube in a turned groove,** not six pads in pockets. It also closes the gap under the ring. The push to lock the cartridge is kept to 40 N or less at the worst stack; if that cannot be met, six pads bonded on an open ledge are the fall-back and the definition says so with numbers. Every nozzle height is given for the locked state, with the lever and the sideways play in the float table and 1.0 mm of travel upward (finding A-03).
- **Nozzle ring material.** JLCCNC lists no PEEK. The ring is ordered from JLCCNC in acetal copolymer (POM-C) for induction and electric hobs, with its own bore and bead sizes for acetal's heat growth; the sealed tube ring is what makes acetal usable. A PEEK ring from another machining shop is the part for gas tests and is an optional order. A 1.5 mm nozzle version is ordered in acetal only.
- Basket: bead on three short arcs only, plain bore line to line with the cord, skirt 146.0, keys through the wall into the notches (findings A-08, F19). The flame-trap mesh is bonded into the basket at both edges with RTV108, with no open mesh within 1.0 mm of the dish floor (the earlier ruling that the trap must not be removable).
- Frame band and carbon wrap are slip fits; the basket's ledge holds the frame; three dabs of sealant hold the plug; the centring band is bonded to the collar.
- All ten thin walls of finding A-07 become 0.8 mm or more in metal and 1.5 mm or more in plastic.

**What the cook may take apart: the basket only.** The nozzle ring, its spring, the frame and the carbon are the founder's. Three marks on the nut's lip and on the cartridge's flange, seen through the glass, line up when the cartridge is locked.

**For the guide (the documents job writes it; the lower-lid definition lists the steps and tools):** the stand that holds the lid upside down (a bowl 20 to 26 cm across with a towel); every tool and material check B lists as missing; RTV in beads with 72 hours of cure; the nut re-checked after the first three heat cycles; and the cook's page: lift by the head only, the rim is bare hot metal (gloves on gas, wait 10 to 15 minutes), keep the lid level, hand wash only (anodised aluminium must not go in a dishwasher), what to do if the glass breaks. Food cooked under P1 is not eaten.

### 10.10 Rulings on the open points of the closed definitions and of the CAD skeleton (28 November, last). This section wins over everything above.

1. **B-0, the four sockets under the fan board (they cannot mate along the rim, and no radial placing fits the neck).** The fan board's designer decides the new socket layout, because the footprints decide it. Conditions: every plug mates fully and can be reached with fingers or tweezers at the step that plugs it; every cable bends at or above its smallest radius between the hat's boss and the neck wall; no part or plug stands higher than the definition's height limits; the neck stays 56 mm and the head stays where it is. In this order of preference: turn or move the sockets on the same face; put them on the board's other face with the cables coming through the lead slot; take the drum's sensor cable straight up to the head board through the wire slot so that fewer sockets are on the fan board. The designer writes the result with dimensions at the top of `pcb/board_interfaces.md` under "B-0 resolved" and into the board's outline note in `pcb/for_cad/`. **The CAD job models exactly what is written there** and until then keeps the ring under the fan board free. Neither job waits for the lead.
2. **Nozzle ring.** P1 must be buildable from the JLC orders alone: the acetal ring from JLCCNC (bore sized for 15 C as the lower-lid definition computes it) is the ring the first build uses on induction; its bypass of about 7 to 12 % (est.) is accepted and measured in the air test. The PEEK rings from an outside shop are an optional order: recommended, and required before any gas test. The order guide and the purchase list say exactly this. The 1.5 mm nozzle ring stays acetal.
3. The glass drawing's height reads 68.0 +/-2.0 at the hole's smallest-diameter edge. It is the same dome as 68.3 at r 46; confirmed.
4. **Tests without a lithium cell are fed at the pack terminal from a bench supply** (not through USB-C, which does not feed the fan's supply without a cell). A small bench supply is on the purchase list with the tools. The sentence of 10.7 that speed and faults are read over the bus is struck: 10.8 item 4 rules.
5. Height: the worst case of 132.98 mm is accepted. With 4.0 mm glass a dome more than 1.5 mm over height is kept as a spare; nothing is ever added to the head's stack.
6. Battery: a Jauch pack thicker than 10.34 mm when measured is not used (the gate's rule is accepted).
7. The drum's column screws clamp through the steel sleeves, which do not creep; the printed joint faces touch without carrying the clamp load.
8. The fan wheel's shroud lip must clear the bellmouth by 0.3 mm or more with every tolerance at its worst. The CAD job trims the lip or the bellmouth to reach that, keeps every flow area within 2 % and reports the change.
9. Part numbers used twice (BP-50, BP-51, BP-52, BP-42): the purchase list gives the lower lid's parts new numbers from BP-60 and shows the old number beside each. The definitions keep their text.
10. Chimney to guard: 0.55 mm at the least is accepted; the guard never comes below z 9.5.

### 10.11 Rulings after the board review and the purchase list (28 November, final). This section wins over everything above.

1. **Drum column sleeves (5 x 9 mm) and head-floor spacers (5 x 2.5 mm): no stock part exists, so they are made parts.** Turned at JLCCNC in stainless SUS304, bore 3.2, length tolerance +/-0.05, no finish. The 3D-model job adds them as made parts with STEP, drawing and order sheet (six of each ordered); the purchase list drops them as bought parts.
2. **The dummy pack's temperature in heat tests is read with the bought thermometer's thin probe** taped in the pocket and led out through the wire slot or the USB-C opening. No board input is needed for it; the deleted test socket E2-J7 is not replaced, and nothing is soldered.
3. Battery leads thinner than 24 AWG: strip 16 mm, fold the strands back double, twist, push in, and pull-test with 5 N. The founder measures the lead at the battery gate.
4. Accepted for P1 and written into the verification record as limits: the ready-made cables' 80 C wire (inspect after the first heat test); the foil tape rated 149 C; the reversed-pack protection that does not work while USB-C is plugged in (rule: connect a pack or a bench supply only with USB unplugged and after a meter check of its polarity); the fan speed signal on the controller's serial-output pin (firmware rule: console on USB only, speed signal at zero before the fan supply is switched on).
5. **The ready-made cables are bought first and their pin order checked with a meter before the boards are ordered.** The boards assume pin 1 to pin 1. If a cable is the reversed kind, the boards are not ordered until one socket's pin order has been changed in the board files.
6. The founder's datasheet checks F3, F4 and F5 of `pcb/REVIEW.md` (driver capacitor under bias, supply switch limit above 9.5 V, Hall switch pins and polarity) come before the board order; F4 and F5 stop the order if wrong.
7. The lower lid has three magnets, one per pocket; any other count in a parts note is a mistake to correct.

### 10.12 Simplification (founder, 28 November, evening). This section wins over everything above, in the brief and in both design definitions.

The founder's words, shortened: the purchase list is far too long; some listed parts were out of stock or their links failed; temperature sensing is not needed and only adds cost; features were added that the product does not need to do its job; every piece of electronics must be mounted on a circuit board, except the motor, the button and the battery; assembly must be very easy; no special tools (the founder has basic hand tools); simplify, keep it very functional and very compact; hurry.

**What P1 does, and nothing else:** it pulls the fumes through the filter with the air-wash keeping the glass clear; one button steps Off, Low, Medium, High; the light ring shows the speed and the battery state; USB-C charges it.

**Removed from the design:**
1. **All temperature sensing and everything built on it**, except one thermistor on the head board beside the battery (it costs cents, needs no assembly, and stops charging or the fan when the cell is too hot). Removed: the probe board M-E04, the exhaust, intake and deck sensors, the fire thermostat and its terminal, the dummy pack, thermometer tests, bench-supply tests, gas mode. The driver chip keeps its own built-in over-temperature stop.
2. **The cartridge sensor:** the Hall board M-E03, the three magnets and their pockets, the drum cable, the blink on locking. The inlet guard stays. The cartridge shows "locked" by its three sight marks.
3. The buzzer; the accelerometer and the wheel-balancing routine; the fall-back speed-controller pads' use.
4. **Variants and extras:** the second wheel design, the 1.5 mm nozzle ring, the PEEK rings (named only as what a gas test would need), the five hat files (one hat at the motor's published height; bought shim washers trim it if the wheel rubs), the soft seat ring, the dome gauge, the gas visor, the second battery pack (one pack: the Jauch 60 C pack).
5. **Tools and measuring gates:** no tools on the purchase list. Assumed in the house: hex keys, screwdrivers, scissors, a sharp knife, a ruler, a multimeter. No step may need calipers, gauge pins, feeler gauges, a bench supply, a thermometer or a scale. Parts are designed to the makers' published dimensions with clearance instead of being measured first.

**What the electronics are now:** two assembled boards, the head board and the fan board. Off the boards: the motor (its three leads push into the fan board's terminal), the battery (its two leads push into the head board's terminal), the button cap over the switch on the head board, and **one six-wire cable plus two supply wires between the two boards**. Nothing else is wired. The two boards are not laid out again: parts that only serve removed functions are left unplaced at assembly, and an input that a removed part used to drive is tied to its "run" state in the cheapest sure way (a part value in the parts list first; a wire link in a push-in terminal second). If the bought six-wire cable is the reversed kind, one plug is re-pinned with a needle; the boards do not change.

**What the mechanics lose:** the seats for the two sensor boards and the thermostat, the service channel and the cable groove across the drum top (the top is clean), the magnet pockets in the cartridge cap. Nothing else changes: height 127.6 mm, the air path, the glass dome, the rim, the hub, nut and lock, the cartridge and basket stay as closed.

**The purchase list:** only what is needed to build one lid, about 25 lines or fewer, no tools, fasteners from standard assortment kits where the sizes allow. Every line gives the maker's part number and a link that cannot go stale: a distributor's or Amazon's search link for that exact part number or specification, plus one named listing seen in stock today where one was found, and one alternate. The motor's availability is checked first, because the fan is designed round it.

### 10.13 Last rulings for the simplified build (they add to 10.12)

1. The fan board needs two tie-offs that the founder fits by hand, with no soldering: the link plug in socket J5 (one looped wire, cavity 2 to cavity 3) and a 30 mm wire link in the thermostat terminal J3. Both are in `pcb/SIMPLIFIED_BUILD.md` and the link plug is on the purchase list (line 3b). The assembly page shows both steps.
2. **First-build filter and carbon are parts in stock anywhere, cut with scissors:** the pleated media of a MERV 13 furnace filter as the pleat pack, and two 67 mm discs of a cut-to-fit activated-carbon pad about 10 mm thick as the carbon plug. The glass-fibre paper and the honeycomb carbon block are later upgrades by sample request; no step needs a hole saw.
3. The assembly page says which M2 screw length goes into the motor, taken from the motor maker's published thread depth.

### 10.14 Appearance corrections (founder, 29 November). This section adds to 10.12 and wins where it differs.

The founder looked at the assembly STEP and wrote (shortened): fix the hex holes on the drum top M-T01; make the ring section look prettier; the USB port looks really bad because it is just a square hole, so ideally cover it; the top section is completely transparent, and should look like one solid unit with slits for the LEDs to light up; fix all the model issues and return the CAD file. The founder also has an FDM printer at home.

**Rulings.**
1. **The head reads as one solid unit.** The pale polycarbonate top ring is replaced by an opaque cap in the same black nylon as the shell, with an even, narrow shadow line to the shell and to the button cap, and its outer edge rounded so that shell and cap read as one puck. **Light comes through narrow slits in the cap over the board's LEDs** (a segmented "halo" near the edge), backed by a thin translucent diffuser ring that is hidden under the cap, so that the slits glow evenly and nothing can get in. The diffuser is clamped by the cap, not glued. The cap's screws are flush and black, placed as part of the slit pattern. The head's height, diameter, button travel and the board do not change.
2. **The USB-C port is a designed port with a cover:** a clean rounded (stadium) opening large enough for a plug's body, centred on the socket, and a soft cover that sits flush with the head's side, cannot be lost (tethered) and can be opened with a fingernail. It may be printed at home (FDM, flexible filament) or ordered; the order sheet gives both.
3. **Drum top M-T01: no nut pocket or cut-off boss is visible from outside.** The collar's nut bosses are whole, smooth and blended; nuts go in through openings that are hidden once assembled and cannot fall out; the collar reads as a clean ring under the head. Finger room under the head stays 12 mm deep and at least 8 mm high on the two grip sides. Engraved text reads the right way round from the cook's side.
4. **The rim reads as one clean band, not a plate on posts.** The gap and the twelve posts between the top ring and the seat ring are closed from outside (an outer wall on the seat ring that the top ring sits flush on), with small even edge breaks and a soft root where the band meets the brim. The glass's seat, the tube's gland, the top ring's bore of 278.0, the screws, the pan range of 10 to 12.5 in and every tolerance the rim takes up stay exactly as closed. The rim gains no more than 40 g.
5. **Every other fault of looks or geometry an audit finds is corrected** the same way: no orphan or cut-off features, no stray holes, even gaps, broken edges where a hand goes, parts that are opaque shown opaque. The assembly STEP carries a sensible name and a true colour for every part (only the glass is see-through).
6. Nothing in this section may raise the height (127.6 mm nominal), change a board, change a flow area by more than 2 %, or add a step that needs more than basic hand tools.

### 10.15 Redesign round r4 (founder's notes of 29 November; lead's rulings of 30 November). Sections 10.15 to 10.22 win over everything above.

The founder's notes are in `HANDOFF.md` section 1, word for word, and they are the job. Every agent reads them first. The model revision that results is **r4**. The record of the round is `PROGRESS.md` at the top of the repository.

**What may not change:** the height (10.1: head top 127.6 mm nominal above the seat plane, 133.0 mm at most), the drum's outside (dia 123, z 0.3 to 27.0, the seam and its 30 degrees), the air path (every named flow section stays within 2 % of its r3 value or larger; a section that is not the smallest of its branch may fall by more only with the lead's written ruling), the glass dome and its drawing (already sent to factories), the two circuit boards (not laid out again), the motor, the battery, the simplification of 10.12 (no sensors, magnets or extras), basic hand tools only, no soldering.

**Height, open point P-14 of r3 (a printed cap put the worst case at 133.226): ruled.** The head top may be lowered by up to 0.3 (to z 54.3, nominal 127.3 mm) if the head's stack still holds every part with its clearances; nothing may be added to the stack. The worst case is stated with the design glass (3.0 to 3.2 mm) and with the most unfavourable glass; with the design glass it must be 133.0 or less with every printed tolerance at its worst.

**Structure and need (applies to every part).** Every part must be needed and must carry its load with margin: no cantilever in nylon under 2.0 mm thick that carries a service load, no load-carrying nylon section stressed over 3 MPa for long or over 12 MPa in a shock (shock factor 3, nylon at 110 C), root radii of 0.5 or more on every loaded corner, no wall under the process minimum. A part that only exists to hold a nut, hide a gap or fix an earlier mistake is designed out. Each definition lists the parts it deletes.

**Method.** A design definition with numbers (in `proto/docs/r4/`) comes before any change to the model; the model follows the definition; an independent engineer checks the exported files (STEP re-imported, every solid valid, sections measured, pictures viewed) and the corrections are made before the item is called done.

### 10.16 Filter, replacement cartridge, cleaning (founder: no glass fibre near food)

1. **No glass fibre, no mineral fibre and no material that sheds fibres or dust is used anywhere in the lid.** This strikes 10.5 item 5 and the sentence of 10.8 "Glass-fibre filter media on both hobs", and it applies to insulation as well (the aerogel disc in the head is replaced unless a sealed, dust-free, glass-free product is shown).
2. **Filter media: fully synthetic, thermally bonded fibres (polyester, polypropylene or PTFE membrane on a synthetic backing), with the maker's statement of what it is made of.** 46 Pa or less at 5.3 cm/s as a flat sheet (so the fan points do not move), usable at 100 C or more in continuous air (state the real limit and what happens above it). Two grades are named with exact products: one in stock today for the first build, and the grade a product would use. Efficiency is stated honestly, with and without electrostatic charge (cooking oil discharges charged media).
3. **Carbon cannot shed onto food:** it sits after the particle filter and is closed on both faces by mesh or scrim.
4. **The replacement filter cartridge is one unit** that holds the pleat pack and the carbon. The cook changes it with bare hands: pull the basket off, lift the cartridge out, drop a new one in (it goes in one way only), push the basket on. No tool, no sealant, no adhesive at a change. Its frame is a cheap printed part for P1 and a moulded part for the product; the definition shows what the product's cartridge looks like, what it is made of, how it is made, and what it should cost. P1's order carries three cartridges' worth of frames and media.
5. **How the founder makes a cartridge** for P1 is a written procedure with pictures (cutting guide, pleating press, potting with a food-grade silicone, cure time), and the cartridge's life is stated in hours of fan running, with the firmware counting them (a rule for the firmware job: after the stated hours the light shows "change filter").
6. **Everything that gets dirty can be cleaned, and the guide says how:** basket and grease mesh (which the fumes meet first), the glass and rim, the nut and cap faces under the glass, the nozzle ring, the drum's inlet and the fan wheel. For each: can it go in a dishwasher (anodised aluminium cannot; say what can), hand wash, or wipe only; how it comes off without tools; what must stay dry. A part that cannot be reached for cleaning is redesigned.

### 10.17 The twist-lock between the upper and the lower lid, and the fresh-air inlet

1. **The joint is rigid.** The hub's three thin lugs (1.2 mm) and the drum's 1.0 mm hook feet are replaced. Engaged sections are 3.0 mm thick or more in aluminium and in nylon, loaded in shear and bearing rather than in bending where the space allows, with root radii of 1.0 or more. The load case stays: the lower lid (1.40 kg) hanging from the head, shock factor 3, nylon at 130 C (45 N), and a new one is added: **a sideways push of 50 N on the head** with the lid on a pan must not open, rock or damage the joint.
2. **No play when locked.** Locked, the drum sits on a hard seat at three places on a wide base (r 42 or more) under an elastic preload of 25 N or more, so that it does not rock or rattle; the preload element does not creep (metal or silicone, not a nylon beam), and tolerances of ±0.35 mm in the joint's height are taken up by it.
3. **Easy to undo.** 30 degrees or less, clockwise to lock seen from above (as 10.8). A positive detent that can be felt and heard, a hard stop at the end, 0.3 to 0.8 N m to lock and to unlock, at room temperature and at 100 C, greasy or dry. Entry lead-ins so that the drum finds its place without looking. It cannot be fitted in a wrong position.
4. **The fresh-air inlet reads as a designed feature, and nothing ugly shows through it.** The gap keeps its free area (19.5 cm2, within 2 %) and the under-skirt path keeps its 17.9 cm2. The drum's foot gets a deliberate, even edge, and what is seen through the gap is a clean continuous dark base: no gasket edge, no hook, lug, screw head or rib is visible from outside at or above the level of the glass. The definition shows the view through the gap in a rendered picture from three heights.
5. The hub stays one machined aluminium part and the drum's halves stay printed nylon unless the definition shows why not.

### 10.18 Fasteners: none visible, no trapped nuts, the exact parts in the model

1. **No screw head, nut, nut pocket or screw end is visible on the assembled lid from any outside direction:** from above, from the side, looking into the exhaust seam, looking into the fresh-air inlet, under the head, under the rim, or with the USB cover open. Faces that are only seen after the upper lid has been twisted off (the underside of the drum's deck, the inside of the hub) may carry black screws sunk flush or under flush.
2. **The rim: the twelve screws come from below.** They pass through the seat ring into blind threads in bosses that are part of the top ring, and their heads are sunk flush in the seat ring's underside, where the bonded pan silicone covers them. The top ring's upper face is unbroken. The clamp still closes metal on metal; every size that holds the glass, the edge tube and the pan range stays as closed in 10.9 and 10.14 item 4.
3. **No trapped or slide-in nuts in printed parts.** Threads in nylon are brass heat-set inserts for plastics, installed with a soldering iron tip (a plain soldering iron is the one tool added to the founder's list; the order guide says so), each with the exact McMaster-Carr part number, hole size and depth from the maker's drawing. The seam's column heads are closed all round: nothing but smooth black nylon shows in the exhaust seam. Where a clamp must not relax when hot, the insert is loaded against steel or aluminium, not pulled out of the nylon.
4. **Every fastener in the STEP is the exact part that is bought:** head form, head diameter and height, drive, length and thread size from the supplier's drawing for that part number, named in the STEP with its part number. One supplier for all fasteners and inserts: McMaster-Carr, with part number, pack size and number of packs. Fastener assortment kits are no longer used.
5. As few different fasteners as the design allows; black-oxide or black-finished wherever one could be glimpsed.

### 10.19 The head: closure, button, light, USB port

1. **The head closes without visible fasteners and reads as one solid black unit.** The lead's first choice, to be confirmed or replaced with reasons by the head definition: the head board is screwed to the base's posts by its own four M2 screws into heat-set inserts (hidden); the cap is one cup (top and side wall, down to the head's underside) that is fitted from above and locked by a short twist, with lugs at its lower edge that hook under the base's floor (2.0 mm of overlap or more, in shear), a hard stop, and a positive latch that is part of the printed base and is released with a fingernail from under the head. The latch and the stop carry the torque of the drum's twist-lock (5 N m without damage, either direction). The grip sides keep 12 mm of finger room. Lifting the lid by the head can never pull the cap off.
2. **The button is small, recessed and guided.** A cap of 12 to 16 mm diameter in the centre of the head's top, its face 0.5 to 0.8 mm under the surrounding surface in a shallow dish, so that a flat object or another utensil in a drawer cannot press it. It must feel good: one clean click of the board's switch, 2 to 4 N, no side play that can be felt, no rattle when the lid is shaken, it cannot fall out or stick. It is held by a printed flexure or an equivalent guide that needs no sliding fit of printed parts; the gap round it is even and 0.5 or less. Firmware rule for the firmware job: from Off the fan starts only after the button has been held for 0.6 s; short presses step the speed; a 2 s hold switches off.
3. **The light is a lit 45 degree chamfer on the head's top outer edge, as on the V2 review page** (`page/assets/hero.webp`, `cad/PARAMS_v4.md` halo_w, halo_gap): a translucent ring that forms the chamfer and is lit from inside by the board's 18 LEDs in their three groups (right, left and front; the back, over the USB port, stays dark). No light slits in the top face. Each lit segment must glow evenly: no visible point of light, brightest to darkest along a lit segment within about 2 to 1 (estimate shown with the method), no light leaking through the cap or the shadow lines. The ring is one cheap printed part (SLA translucent resin, white nylon or home-printed natural PETG; the definition chooses by look, temperature and price), clamped, not glued. It costs no more than the three light arcs it replaces. The definition includes a bench test the founder can do with a phone torch before the boards arrive.
4. **The USB-C port shows nothing but black plastic and the socket's mouth when the cover is out:** a snug opening for the plug's body, and behind it a closed black shroud round the socket's shell (0.2 clearance or less to the shell, overlapping its front edge where a plug allows it), with no view of the board, its parts, the battery or the inside of the head from any angle. The cover stays tethered, flush and fingernail-opened; a plug of the largest standard overmould (12.35 x 6.5 mm) still seats fully.
5. The head's heat rules stay (10.7): 0.3 W or less of its own heat at Medium, insulated floor.

### 10.20 Circuit boards in the model

1. **True colours:** the head board has black solder mask, white print and gold (ENIG) pads; the fan board has green mask, white print, gold pads and its bare copper ring underneath. Parts carry their real body colours (black chips, white or tan connectors, metal shells, white and yellow LED lenses, grey inductors, brown capacitors, black resistors).
2. **Every placed part has a 3D body** at its datasheet size in the board's STEP and in the assembly STEP; where no model exists it is drawn from the datasheet's dimensions (the source is named in a table). Parts that are not placed in the simplified build (pcb/SIMPLIFIED_BUILD.md) are not shown.
3. The boards' outlines, holes, heights and positions do not change; the released fabrication files are not touched.

### 10.21 Purchase list

1. **Every line gives the exact product page** (not a search link): for Amazon the product's own page with its identifier, opened and confirmed to exist and to match the specification on the day; for McMaster-Carr the part number, the pack size and the number of packs; for distributors the product page of the exact part number. One alternate per line, also exact. Where a page could not be opened from here, the line says so in plain words.
2. **Best value that works:** for example the four-pack of the fan motor rather than single motors, if it is the same motor.
3. The list follows the r4 design (fasteners, inserts, filter media, light ring material) and drops everything r4 no longer uses.

### 10.22 Files and names for r4

Design definitions and work logs: `proto/docs/r4/`. Research: `proto/research/R11` (purchase links), `R12` (food-safe filter), `R13` (fasteners and inserts). Model: the same modules, part numbers kept where the part keeps its job, new numbers from M-G08, M-C10, M-F03 and BP-70 upward; revision tag r4 in `revision.py` and in exported names (`out/P1_assembly_r4.step`, zipped). The founder's guides: `proto/guide/ASSEMBLY.md`, `proto/guide/FILTER_CARTRIDGE.md` (new), `proto/guide/CLEANING.md` (new).

### 10.23 Fasteners and inserts: rulings on research R13 (30 November)

Facts: no shop page could be opened from the build machine; every part number below was read in search results (McMaster's own table rows, reseller listings of McMaster numbers, one copy of a McMaster drawing). `proto/research/R13_fasteners_inserts.md` says for each number how it was confirmed. The exact parts and their dimensions are in `proto/cad/p1/bought/fasteners.py`, which is the only source of fastener geometry for the model.

1. **Heat-set inserts: McMaster-Carr 94459A130** (brass, straight, M3 x 0.5, 4.3 mm installed length, for a 4.0 mm hole, pack of 50) **and 94459A120** (M2 x 0.4, 4.0 mm long, 3.3 mm hole). Modelled holes: 4.0 x 5.0 deep and 3.3 x 4.7 deep, printed straight; smallest boss 7.0 and 5.6 mm (1.5 mm of nylon round the knurl, est.). The tapered 94180A331 (5.05 hole, 8.5 boss) only where the definition shows why. Installation tips 92160A227 (M3) and 92160A311 (M2), 1/4 in shank, with a plain 40 W iron that takes that shank.
2. **Screws, 18-8 stainless, from these families only:** M3 flat head 92125A126 / A128 / A130 / A132 (6 / 8 / 10 / 12 mm overall; head 6.0 x 1.7, 2.0 key), M3 socket head 91292A111 / A112 / A113 (6 / 8 / 10; head 5.5 x 3.0, 2.5 key), M3 low socket head 92855A307 / A309 (6 / 8; head 5.5 x 2.0, 2.0 key), M3 button head 92095A177 / A179 / A181 / A182 (5 / 6 / 8 / 10), M2 socket head 91292A831 / A833 (6 / 10; 1.5 key), M2 flat head 92125A052 (6; 1.3 key). Washer M3 93475A210. A definition that needs another length names the gap; the part number is then confirmed before it enters the model.
3. **Black screws** (black-oxide alloy steel 91290A113, 91294A128 and their lengths) only in dry, hidden places inside the head or the neck: black-oxide steel rusts in steam. Anywhere wet or hot: stainless, hidden by the design, not by its colour.
4. **Two exceptions to the one-supplier rule, until their McMaster numbers are confirmed on the page:** the M3 x 6 dog-point set screw of the clamp nut's lock (ISO 4028, A2; Accu SSD-M3-6-A2 as in r3) and the M2 countersunk screws of the motor's base and bell face shorter than 6 mm (the motor's own screws where they fit, otherwise the r3 source). The purchase list says so in plain words.
5. **The M3 flat head is modelled 6.0 x 1.7** (McMaster's table), not 5.81; countersinks are sized so that this head sits 0 to 0.3 under flush.
6. The founder opens each McMaster page once before ordering and compares the page's dimensions with the list in the order guide; this is one of the "check before you pay" steps.

### 10.24 Filter media and carbon: rulings on research R12 (30 November)

1. **First-build media:** cut from a Filtrete MPR 1900 (MERV 13 class) 1 in furnace filter: polypropylene fibres, no glass fibre (maker's statement), in stock everywhere. Stated honestly: it is a charged media; cooking oil discharges it, and discharged it catches roughly a quarter to a third of the finest smoke (est.). Polypropylene softens above about 100 C: an oven check of one pleated sample (110 C for one hour: no shrinking, pleats stand) is part of the making procedure, and the pack is looked at after the first cook.
2. **Product-grade media, by sample request sent the same day:** Fibertex Pleatex E-Flow 100S35NP0 (polyester with a nanofibre layer, glass-free by the maker's statement, about 11 Pa at 5.3 cm/s, 55 to 60 % of the finest particle class measured discharged); alternate Ahlstrom Flow2Save F2S-PM170 / PM180. Gate before it is used hot: 24 h in a 120 C oven. Ahlstrom Trinitex is not used (glass core).
3. **Carbon:** first build, in stock: discs cut with scissors from a polyester activated-carbon pad about 10 mm thick, stacked to 20 mm, closed by scrim or mesh on both faces. Upgrade by request: mineral-bonded honeycomb carbon as a ready-made round disc (ask the maker for dia 66 x 20). No pellets (pressure loss), no carbon-fibre felt (brittle fibres).
4. **Sealant for the pleat pack: DOWSIL 748** (food-contact statement in its data sheet once cured; -55 to 177 C).
5. **Cartridge life: 20 hours of fan running** (est., range 10 to 40) as the firmware's first value; the counter is reset by a long press with the lid off the pan (the head definition gives the gesture).
6. Product frame: a heat-stabilised polypropylene or polyamide (the cartridge definition chooses and says why); P1's frame is printed.

### 10.25 The fan motor and the Amazon four-pack: ruling on research R11 (30 November)

Fact (R11, from search results; no shop page could be opened): the four-pack that an Amazon search for the motor's name shows first is very probably **not** the FlyFishRC Flash 2004. It is most likely the "2004 Plus 1800KV" sold under the names LANNRC and SparkHobby (ASIN B0D266RKY6, option "4pcs 2004 1800kv"): the same class of motor (20 x 4 mm stator, 12N14P, 1800KV, 12 x 12 mm base pattern, 22 AWG leads of 150 mm), but 25.7 x 15.5 mm against 26.0 x 16.5 mm, and its listings disagree about the shaft (1.5 mm stub on a 2.5 mm shaft, or 2.5 mm). No FlyFishRC Flash 2004 was found on amazon.com at all.

1. **The design stays on the FlyFishRC Flash 2004 1800KV**, whose dimensions the maker publishes and the hat and hub cup are drawn for. The purchase list's main line is the genuine motor, two pieces, from a named US shop (its page as the exact link), with a second exact source.
2. **The four-pack is listed as an option, with its real name and the reason in plain words:** cheaper, a different motor, about 1.0 mm shorter. It may be used only if three checks with a ruler pass on arrival: (a) the shaft end that sticks out of the bell is 1.5 mm thick (the hub cup's bore); (b) the bell face has two threaded M2 holes 5 mm apart; (c) the base has four M2 holes on a 12 mm square. It is then fitted with 1.0 mm of M2 washers between its base and the hat (so that the wheel sits at the drawn height) and motor screws 1 mm longer. The assembly guide carries this as a boxed note; nothing in the model changes for it.
3. The lead asks the founder for the link of the four-pack they saw, so that the next session can confirm which motor it is.

### 10.26 Board models: rulings on the independent check `docs/r4/boards_check.md` (30 November)

1. **Exposed pads: drawn.** The gold pads of footprints that are not placed in the simplified build, the test pads and the fan board's bare ring are inlaid in gold (thin, flush, no change of the outside), read from the board files. They are a visible feature of the real boards.
2. **White print: drawn if it is cheap, and said plainly if not.** If a gerber reader installs with pip and the released silkscreen layers can be inlaid as white faces within about half an hour of work and about 3 MB of STEP per board, the full print is drawn. Otherwise only the board's name and revision, the plus and minus marks and the pin-1 marks are drawn as simple white shapes, and the board-model table says that the rest of the print is not in the model. Either way 10.20 item 1 is then met as ruled here.
3. **Heights on the head board's top face are a contract for the head's design:** switch SW1 1.50 mm at the centre; inductor L1 1.20 mm at (x -10.5, y 22.7) (the outline note's "nothing over 1.1" was wrong about it, and in r3 it touched the cap); LEDs 1.10 mm allowed (0.8 nominal, UNCONFIRMED); the small transistors and U3 1.00 nominal, 1.10 at most. Every part of the head above the board clears each of these by 0.3 mm or more, checked as a smallest-distance row (not as "no overlap"). The board model keeps nominal bodies; the table lists nominal and largest height.
4. The parts drawn turned the wrong way (eleven three-lead transistors, fan-board U3), the USB-C shell's legs and the weak check rows are corrected as the check proposes. The USB-C socket's body is modelled to its shell (8.94 x 3.26 mm at the mouth), because the port's shroud is designed to it.
5. The single-board STEP files in the order package and in `out/step/` are the coloured ones (integration step). Mated plugs and wire ends that miss their sockets by tenths of a millimetre (harness and plug parts) are put right at integration with the head package's wiring.

### 10.27 Board models finished: white print is not drawn (30 November)

The corrections of the board models are in (`docs/r4/HANDOVER_boards.md`). The exposed gold pads are drawn from the released solder-mask layers (82 openings on the head board, 87 on the fan board). **The white print is not drawn, and this amends 10.20 item 1 and 10.26 item 2:** as solids it made the head board's STEP 145 MB and each build 90 s slower, for lettering nobody needs in the model. The board-model table `docs/r4/R4_board_models.md` says so. Open rows of `r4_checks_boards.py` that wait for the head package (clearance of L1, the small transistors and the LEDs to the head's parts; the J5 plug and the J3 wire ends) are closed by the head package and at integration.

### 10.28 Twist-lock: the lead's rulings on the joint definition `docs/r4/R4_joint.md` section 15 (30 November)

The definition's concept is accepted: three solid blocks on the hub with lugs 3.0 mm thick beyond the flange's edge; three closed claws inside the drum's skirt with feet 3.0 mm thick, a full-height stop web and a ring beam; the drum pushed up against the lugs by three ball spring plungers that also give the click; a continuous bevelled base ring on the hub whose lip hides the gasket; one wider block so that the drum fits in one position only; heat-set inserts in closed round columns, the screws clamping steel on brass. Its closing revision (`R4_joint_closing.md`) settles the reviews' findings. Rulings on its questions:

1. **Rigidity comes first (this amends 10.17 items 2 and 3).** The standard is the "rigid" setting: the downward stop of each claw is set once at assembly to 0.10 mm of play or less; no movement of the head up to 20 N at its top in any direction (so that carrying the lid by its head at any angle does not shift the joint); at 50 N no more than 0.15 mm at the head's top, no damage, no opening. The twist torque may be up to 1.0 N m at room temperature and 1.3 N m dry at 100 C. The preload is what that setting gives, 20 N or more.
2. Flow sections under the deck between r 45 and r 57 fall by 0.6 to 5.4 %: accepted; none is a named section or the smallest of its stretch.
3. The plungers are threaded straight into the nylon, without inserts: accepted.
4. The screws in the drum's pockets are 18-8 stainless (McMaster 91292A112), sunk under flush, not black oxide: the upper lid is wiped and rinsed.
5. The drum top's skin at the neck's foot is in the load path (up to 13.9 MPa under the sideways push with r3's R2 foot): the relief starts at r 33 and the foot radius becomes R3.5. Finger room on the grip sides is then 8 mm high to r 31.5 and 5 mm or more to r 28.5; this replaces the figure of 10.14 item 3.
6. Part numbers for bought parts used by several packages: **BP-70** = M3 heat-set insert McMaster 94459A130 (everywhere), **BP-71** = M2 heat-set insert 94459A120, **BP-72** = the ball spring plunger. Every screw set keeps the BP number its joint has in the part list and is named by its McMaster number.

### 10.29 Filter cartridge: the lead's rulings on `docs/r4/R4_cartridge.md` section 10.7 (30 November)

The definition's concept is accepted: one "top hat" unit (ring with the pleat pack, three spokes, a cup with the carbon that goes up into the cap's chimney), one printed frame M-C10 with a small bonded grid M-C11, lifted out by two finger tabs after the basket is pulled off; the cap M-C01 unchanged; the aluminium frame M-C04, the band G7 and the wrap G8 deleted. Its closing revision (`R4_cart_closing.md`) settles the reviews' findings. Rulings on its questions, unless a review proves one wrong:

1. Pleat pack dia 134 (not 138), because printed nylon grows about 0.5 mm in radius more than the aluminium skirt between 20 and 104 C: accepted (5.9 % less media, 1.5 Pa more at Medium).
2. A bending silicone lip as the outer seal instead of a flat band: accepted; the first frame is the test.
3. No soft seal on the cup (0.2 to 1.4 % of the air passes beside the carbon, 3.5 % at the worst): accepted.
4. Carbon dia 64 x 15.5 mm in P1 (27 % less than the r3 plug): accepted for P1; the honeycomb request of 10.24 item 3 becomes dia 64 x 16. The 20 fan hours of 10.24 item 5 stay as the first value.
5. Carbon face 2.9 % smaller and the plenum entry inside the cup 3.9 % smaller: accepted (neither is the smallest section of its branch).
6. No angular key: accepted. "One way only" (10.16 item 4) is met by the shape: cup first, any angle.
7. **"Cannot be left out unnoticed": for P1 the tell-tale is accepted** (through a notch in the basket's rim the cook sees the frame's grey band when a cartridge is in and a black hole when it is not), with a line in the guide and on the cook's page. Recorded for the product: a true interlock (a cartridge-carried feature without which the basket cannot be pushed home, on a moulded cap). Recorded for the firmware job as an idea to test, not a requirement: the fan runs measurably faster at a fixed drive without the cartridge's 44 Pa.
8. The cup's top grid is bonded when the cartridge is made, not snapped: accepted.
9. No comb bars; the pleat pitch is held by two sealant beads: accepted if the reviews confirm that the pleats stand under the High flow when the media is hot.
10. Frames printed in natural (undyed) grey nylon: accepted; it also keeps dye away from the food side.
11. Product frame in unfilled PBT: accepted as the recommendation on record.

### 10.30 Rim: the lead's rulings on the closed definition `docs/r4/R4_rim.md` revision B (30 November)

The closed definition is accepted as the design to model: twelve M3 x 8 flat-head screws (McMaster 92125A128) from below through countersinks dia 6.8 in the seat ring's pads into blind threads in twelve bosses of the top ring; stop webs so that the top ring is turned until it stops; the clamp metal on metal as in r3; the pan silicone S1 bonded last, over the heads. Rulings on `R4_rim_closing.md` section 2:

1. **The pan silicone S1 is opaque** (a transparent sheet would show the twelve heads from below) **and red**, as in r3 and in the model; two sheets of 350 mm or more are bought, so that one spare ring is in hand when the rim is opened. Food grade is wanted. If no opaque food-grade sheet of that size is found at a sensible price, a red high-temperature silicone sheet without a food statement is accepted for P1's pan seal (the food cooked under P1 is not eaten), and the purchase list says so in plain words.
2. The tolerances of +-0.05 mm on the two circles stay and are asked for in the quote; if the shop refuses, the channel faces are relaxed first, not the circles.
3. `bought/fasteners.py` `csk_seat()` is corrected (it left out the head's 0.2 mm band).
4. The blind thread in aluminium that gets hot on gas: accepted, with a check of the clamp after the first gas cooking.
5. The order guide tells the founder in one line what hiding the twelve heads costs on P1 (about USD 70 to 100, est.).
6. The closing revision's three own decisions (screw at the middle of the stadium boss; a flat-bottomed hole allowed; 0.85 mm at least under the seen face) are accepted.

### 10.31 Head: the lead's rulings on `docs/r4/R4_head.md` section 10.8 and `docs/r4/R4_head_light_port.md` section C8 (30 November)

Both definitions corrected the lead's baseline where it could not be built (the board is a full disc of r 37.3 that is in place before the cap goes on, so no lug of the cap can pass inside r 37.7; a nylon dish cannot click). Their concept is accepted and their closing revision (`R4_head_closing.md`) settles the reviews' findings. Rulings, unless a review proves one wrong:

1. **The lifting load does not go through the cap's lock.** The hidden base keeps a foot of the head's full diameter at the head's underside (as r3: z 37.0 to 38.5, rounded lower edge), and the cap's wall ends on it with an even 0.5 mm shadow line. Fingers under the head's rim lift on the base, which is screwed to the collar. The cap's lock then carries the cap and a hand that grips the head by its sides. With that, **the hooked overlap of 1.15 mm** (four keys of the base in pockets of the cap's wall; the most the space gives) **is accepted in place of the 2.0 mm of 10.19 item 1**, if the overlap stays 0.8 mm or more with both prints at their worst and the keys' bearing area is stated. The 0.8 mm skin outside the pockets is accepted (ask JLC3DP to confirm it).
2. The cap turns 12 degrees, **counter-clockwise to lock** (so unlocking the drum pushes the cap onto its hard stop), with one printed latch released by a fingernail: accepted.
3. **The button is a sealed soft insert of black TPU** pressed into the cap from above (visible disc about dia 25, button face dia 12 in a dish 0.5 deep, click at about 3 N): accepted. No gap, no wobble, nothing to fall out, and it can be wiped. It is ordered from JLC3DP in a flexible material if one is offered that gives an even matt face, and the home-printed version is the alternative (printed so that the seen face is the smooth one).
4. A 10 mm ball or a rod can still reach the button's face: accepted, because the firmware asks for a 0.6 s hold to start. **Added firmware rule:** the fan switches off by itself after 45 minutes without a button press (a first value), so that a lid started by accident in a drawer cannot empty its battery unnoticed.
5. **The top plate rests on pads of the light tray.** The requirement is: unloaded, 0.3 mm or more over every part of the board; under a 30 N press anywhere on the top, no contact with any part (0.1 mm or more left). The closing revision sets the fewest pads that meet this (the definition's "about 100" answered a stricter reading). Kept in reserve, not in the first order: a thin black-anodised aluminium disc as the top plate, if the printed cap's top proves too soft in the hand.
6. Height: 132.80 mm at the worst with the design glass is accepted (10.15). The collar's lobes go 1.0 mm deeper (to z 30.8) for the M3 inserts' blind holes: accepted. The posts' flats that leave 0.82 mm of nylon beside the M2 inserts: accepted, with a trial insert in a spare post as the check. Fits of 0.3 to 0.4 mm with the sanding remedies: accepted for P1; the guide says so.
7. **The head board is ordered with white solder mask** (and black print). It is an order option, not a new layout: the released files do not change; only the colour named in the order sheet and in the board's README does. Reason: the board's top face then is the light chamber's white floor: the tray needs no floor, the chamber is 1.6 mm high instead of 1.2, and the lit segments come out at about 2.0 to 1 between the brightest and the darkest place instead of 2.5 to 1 (est.). The board model's colour follows (white head board, green fan board). The strip of the board's underside that shows as two hairlines beside the USB socket is blackened with a permanent marker at assembly. The founder's "check before you pay" list gains one line: white mask chosen on the head board's order form.
8. **The light:** a white tray with a low baffle before each white LED, and three window segments whose wall is 1.2 mm thick before the white LEDs and 0.45 mm in the gaps: accepted, as are three segments instead of one ring, both parts home-printed in plain white PETG (purchase line 30 becomes one spool of it). Evenness of about 2 to 1 by calculation is accepted for the first build, **with the bench test as the gate before the cap is ordered**. White LEDs at 5 mA each for 5 s after a button press, then 2.5 mA: accepted as the firmware's first values.
9. The USB shroud's upper band of 0.75 mm: accepted.

### 10.32 Twist-lock: the lead's rulings on the closing note `docs/r4/R4_joint_closing.md` section 4 (30 November)

The three reviews showed that the first definition's locked drum was not held sideways and that its set-once down-stop jammed. Revision B of `docs/r4/R4_joint.md` answers both (a turned aluminium pilot sleeve on the hub's well rim locates the drum sideways; the cone seat was rejected because the nylon's heat growth would turn into height). It is accepted as the design to model. Rulings:

1. **Rigidity, as revision B reaches it, is accepted and replaces the figures of 10.28 item 1:** movement of the head's top of 0.10 mm or less up to 20 N in any direction and 0.20 mm or less at 50 N, no damage, no opening. Stronger plungers are not taken (they would push the twist over 1.0 N m).
2. The pilot's fit stays 0.05 to 0.10 mm radial with standard tolerances; JLCCNC is asked in the quote what it holds.
3. **The drum top's skin is 1.8 mm thick from r 28 to r 36** (9.6 MPa under 50 N on the head's top, est.); the drum-top engineer checks the 0.3 mm this takes against the fan wheel's back plate. The neck foot stays R3.5 (10.28 item 5).
4. **The hub gasket G1 is cut from black silicone sheet** (1.6 mm, 60 Shore A, 200 C; it lies on top of the glass, outside the dome, away from food), so that no pale edge can show in the inlet. One purchase line is added for it.
5. **The pilot sleeve is a new turned aluminium part** (about USD 12 to 20, est.): confirmed. Without it the drum's sideways location cannot be promised.
6. The founder opens the McMaster page of the ball plunger 85015A46 before the printed parts are paid for (force, travel, length, which end has the slot): a "check before you pay" step. The model carries the plunger as defined and marks its data UNCONFIRMED.
7. **Work for the other packages:** the head's cap gets a grip that a greasy hand can turn (fine vertical ribs or two shallow flats on its side: the head's model engineer chooses and shows it); the cartridge's model engineer adds the 1.0 x 30 degree lead-in on the top of the cap's chimney (the one change to M-C01); the joint's model engineer makes the hub, the black G1 (to r 53.7), the hub spanner's notches, the drum top's index mark, neck foot and columns.

### 10.33 Twist-lock: the rigidity figures corrected (30 November)

The closing engineer reported that the wording adopted in 10.32 item 1 was too favourable. The figures of revision B of `docs/r4/R4_joint.md` are (est.): the head's top moves 0.10 mm or less up to 13 N, 0.11 to 0.17 mm at 20 N and 0.14 to 0.19 mm at 50 N, against a hard stop, with no damage and no opening. **These figures are accepted and replace those of 10.32 item 1:** 0.10 mm or less up to 13 N, 0.17 mm or less at 20 N, 0.20 mm or less at 50 N. A fifth of a millimetre at the head's top cannot be felt as play. The model's check rows use these limits.

### 10.34 Filter cartridge: the lead's rulings on the closing note `docs/r4/R4_cart_closing.md` section 2 (30 November)

Revision B of `docs/r4/R4_cartridge.md` and `R4_cartridge_use.md` is accepted as the design to model and to write the guides from. Rulings:

1. **P1 with these cartridges is for induction and electric hobs only.** The glass-free media and the printed frame soften at the 160 to 166 C expected on a gas flame (est.). A gas test is a short measuring test (10.8 item 3); its cartridge is thrown away afterwards. The guides say so on their first page.
2. **The fan wheel's passages and the drum's inside:** they lie after the filter and the carbon and collect little. For P1 the founder looks through the inlet guard with a torch and, if a film shows (est. every three months), opens the drum with its four screws and washes the lower drum and the wheel by hand. This is the written exception to 10.16 item 6 for P1; "wheel or lower drum removable without tools" is recorded as a product requirement.
3. **The basket gets a turned hook band** on the outside of its rim (2 mm wide, 0.65 proud) so that a greasy hand can pull it off with a fingernail; the bead squeeze that holds the basket in a knock stays. Its clearance to the cap's shoulder, the nut and the glass is a model check.
4. **The filter-hours counter is weighted by speed** (Low 4, Medium 5, High 7 counts a second: a High-only cook changes after about 14 h, a Low-only cook after about 25 h).
5. Confirmed: (a) the tell-tale notch of 10.29 item 7 is deleted (two reviews showed it weak and leaky); "cannot be left out unnoticed" is met for P1 by sight each time the basket is off, with a line on the cook's page; the interlock stays a product item. (b) P1's carbon is the honeycomb disc, ordered dia 64.0 x 15.5 from the maker, with one pad disc as the stop-gap until it arrives (a pad stack could cost more pressure than the fan has); this replaces 10.24 item 3's first-build wording. The guide says honestly that with the stop-gap pad the smell is caught for under an hour (est.).
6. Rinsing the lower lid under the tap is allowed with the upper lid, the basket and the cartridge off; it is shaken out and left to dry (the rim's channel breathes through its slots), and the cap and chimney are dry before a cartridge goes in.

### 10.35 Head: the lead's rulings on the closing note `docs/r4/R4_head_closing.md` section 3 (30 November)

Revision B of `docs/r4/R4_head.md` and `R4_head_light_port.md` is accepted as the design to model, with one change that the lead adds here (item 2).

1. The cap's bolt under a 5 N m abuse twist (12.5 MPa nominal, 17.2 MPa with every size at its worst, at 60 to 70 C where the nylon yields at about 30 MPa): accepted.
2. **The light is made even at its source: all eighteen LEDs are white.** The closing revision is honest that with four white LEDs per group (gaps of 15 mm at the amber and the red LED) no chamber that fits in 2.7 mm gives an even band: the first build would show a beaded band, about 3 to 5 to 1. The six amber and red positions take the same white LED as the other twelve, and their six ballast resistors take the white positions' value. This is a parts-list change only (same footprints, same placement file, no new part number, no new layout, no cost): it is made as a new parts list for the head board (`..._bom_jlc_r4.csv`) beside the released one, and the order sheet names it. Each group then has six white LEDs at an even 7.6 mm pitch, and the same chamber is expected to give about 1.5 to 2 to 1 (est.; the head's model engineer re-runs the definition's light script with six LEDs per group and sets the baffles and the window wall from it: a baffle before every LED, an even or gently graded window). **What it costs: the amber and red colours.** The light shows its states by white patterns instead (charging: the segments fill one after the other; battery low: the front segment blinks twice every few seconds; change filter: all three pulse slowly for ten seconds at switch-on; fault: all three blink fast): first values for the firmware job. The founder is told this choice in the summary; the released parts list with amber and red stays in the repository as the alternative.
3. The bench test of 10.31 item 8 gates the cap's slots, the leaks and the look; the evenness is tuned on the first boards with the home-printed tray and window segments (ten-minute prints).
4. A 1.3 mm hex key goes on the purchase list (it drives the M2 flat heads and opens the head's bolt).
5. The switch SW1 is asked for in its 2.5 N grade as a parts-list value if that grade has a part number in the assembler's library (the board files and `research/R8` say; if it is not found, the 1.6 N grade stays and the button clicks at about 2 N). Fallback for the button on record: a hard button on a three-arm flexure, unsealed.
6. **The cap is held by a small separate sliding bolt M-G09, released with the 1.3 mm hex key** through a small hole under the head's left side, in place of the fingernail latch of 10.31 item 2: accepted (the base's foot leaves no path for a nail; the head is opened only to change the pack).
7. Two head bases are ordered (the M2 inserts sit beside 0.82 mm of nylon; the second is the spare for a spoiled insert).
8. The cap's side gets a grip for a greasy hand (10.32 item 7): the model engineer chooses fine vertical ribs or two shallow flats and shows it in a picture.

### 10.36 Drum top: where the thicker skin goes (30 November)

The joint's model shows that the 1.8 mm skin of 10.32 item 3, thickened downward, leaves the fan wheel's back plate only 0.90 mm nominal (r3: 1.40 with its 0.30 relief; 0.36 at the worst), so the wheel could rub at the worst stack. **The inside of the drum top stays exactly as r3 over the wheel** (the 0.30 relief and the r3 clearances are kept). **The extra 0.3 mm goes on the outside:** between the neck's foot radius and r 36 the top surface is raised by 0.3 mm, running out to nothing by r 38. It lies under the head, changes no flow section and not the height (the head's top is the highest point), and takes 0.3 mm of finger room. This is the one place where the drum's outside of 10.1 is changed, and only there. The row that measures skin to wheel uses the r3 limits.

Also recorded from the head board's parts-list check (`pcb/head_board/R4_PARTS_LIST_CHECK.md`): the switch SW1 stays as released (no part number for a 2.5 N grade could be confirmed); in the worst corner (lowest supply, highest LED voltage) a white LED cannot reach the 5 mA boost of 10.31 item 8 and is simply dimmer: the firmware treats 5 mA as "up to".

### 10.37 Twist-lock model: the lead's rulings on the independent check and the geometry audit (30 November)

Sources: `docs/r4/joint_check.md` (findings F1 to F11) and `docs/r4/joint_geometry_audit.md` (JP-1 to JP-11). The concept stands (solid 3.0 mm lugs and feet, clear bayonet path, cannot be fitted in a wrong place, one even black band in the inlet, no metal in the seam). The corrections engineer applies these rulings; each gets a check row so that it cannot come back.

1. **F1: the two drum halves must locate on each other with no play.** Accepted as proposed: each of the four sleeve holes in the lower drum gets three crush ribs that grip the steel sleeve's barrel (fit class R of `fits.py`). The ribs must still grip at the worst printing size (state the interference at both ends of the tolerance) and be slender enough to give way rather than split the stub. The screw still clamps metal only. New rows: sideways and twist play of the drum top on the lower drum 0.00 mm on the solids. The rigidity table also gets the give of the four RTV rings under the sleeve flanges when the head is pushed sideways (est.), and the total is compared with 10.33 again; if the total is over the limit, say so plainly with the number.
2. **F2: 10.36 stands** (inside as r3 over the wheel; the extra 0.3 mm on the outside from the neck's foot to r 36, out to nothing by r 38). The skin's stress estimate (6.5 to 12 MPa at 50 N, limit 12) is repeated for the corrected shape and stated with its range.
3. **F3: the stop faces.** The stop flank's top and bottom edges on the lugs are R0.3, and the block's face is extended so that each block bears over 7.5 mm2 or more (11 to 12 MPa at 5 N m on one block alone; it may also bear on the post if that is simple). F7: R1.0 upright at each stop block's wall corner.
4. **F4: the three plunger plugs M-F04 stay, but they must grip:** a pin with crush ribs pressed into the top of the plunger's hole, and a touch of RTV108 under the head when the plunger's setting is final. A plug must need a pick to come out. Row: interference of the pin.
5. **Thin walls (F5, JP-1, JP-4, JP-5, JP-6):** (a) the drum's three catches become 1.0 thick; (b) the pilot sleeve's rim becomes 0.8 thick with the catches moved to suit, and the three flats end in R1.0 so that no feather edge is left; (c) the pilot sleeve's skirt becomes 0.8 if that keeps every fresh-air area within 2 % of its r3 value; if it cannot, it stays 0.70 and the order guide's questions to the machining shop get the line "turned ring, wall 0.70 over 4 mm: confirm"; (d) the steel column sleeve's flange becomes 0.8 with the screw head still under flush and the stub's nylon inside the process rule; (e) the hub's ramps are clipped at the flange's relieved surface (no wall under 0.8 over the spring groove); (f) the hub's 1.04 mm over the spring groove between the blocks is the unchanged r3 wall and is accepted: the definition's "1.2 or more" is corrected to the true number; (g) the bellmouth's 0.95 mm place (r3 geometry) is thickened to 1.0 on the side away from the flow if nothing is in the way, otherwise left and listed.
6. **The pilot sleeve's seat in the nylon drum (F9):** accepted for P1 as designed: the rim centres the sleeve cold at assembly, the RTV108 bed holds it in use. Hot, the nylon land grows about 0.27 mm more than the aluminium rim (est.), so the cold fit loosens with time and the bed carries the location. The bed's area and its sideways stiffness (est.) go into the rigidity table, the first-fit check "the sleeve cannot be moved by hand after the cure" goes into the assembly guide, and "the pilot is part of the drum's own moulding, or sits on three radial keys" is recorded as a product item.
7. **The hub is a machined part and its STEP is the order file:** no flake, slit or sliver (JP-2, JP-3, F6), and every upright inside corner R0.5 or more (JP-9). The small cracks and edges of JP-7 and JP-8 are closed where it takes minutes.
8. **Numbers and words:** the practice block for inserts and the plunger thread is **M-X10** (M-X08 and M-X09 are the cartridge's tools); it is modelled (20 x 15 x 10 mm, two M3 insert holes, two M2 insert holes, one plunger hole) and ordered twice. Stale titles (JP-10) and the weak check rows (F10) are corrected. G1's black colour and the inserts' brass colour in the STEP are the integration engineer's (F11).
9. Nothing to change for F8; the cook's page says "set the upper lid down level, then turn".
10. **F12 (added 22:45), the four column screw heads seen from below through the glass with the upper lid on:** accepted as a fault against 10.18 item 1 (the founder turns the model and looks from below; bright stainless heads would catch the eye). Each pocket is made deeper and closed by a **black printed cap M-F05** (about dia 7.0 x 1.0, crush ribs, flush with the deck's underside, a small notch for a knife tip to take it out for service); four are fitted and four spares ordered. The nylon left over each pocket and its stress under the lift are stated. Rows: with the caps in, no ray from a screw head leaves the lid; the cap's press fit holds at the worst printing size. A cap that came loose would fall on the hub in the fresh-air channel, not into the fan.

### 10.38 Head model: the lead's rulings on the modeller's hand-over `docs/r4/HANDOVER_head.md` (30 November)

The head's model builds, turns on and locks with 0 overlap at every step, and its pictures show one black unit with no screw. Four things were left open; the corrections engineer finishes them as follows.

1. **The bolt's release (changes 10.35 item 6).** The hidden hole under the foot cannot work: a key pushed up at r 37 lifts the bolt, it does not drive it inward. New: **one small hole, dia 2.0, through the cap's side wall at the centre of the bolt's slot** (the cook's left, at the bolt's mid height). The 1.3 mm hex key or an opened paper clip goes straight in, pushes the bolt's tip in by 1.6 mm or more, and the hand turns the cap clockwise in the same movement; the tool turns with the cap and the bolt's tip then rides on the cap's inside. The hole in the foot, the bolt's tab and its ramp are deleted; the bolt is a plain block with a chamfered tip. Closing is unchanged (the bolt snaps in by itself). This pinhole is the only opening of the head besides the USB port; the bolt's tip closes it from inside. Rows: a dia 1.5 rod through the hole brings the tip inside the latch pad's face with 0.3 mm to spare; the cap turns open with the rod in place, 0 overlap; the wall round the hole 1.0 or more.
2. **The plate's support.** No spokes: the tray's floor becomes **one perforated sheet, 0.4 mm thick, lying on the board inside the light ring**, with a window round every part on the board's top face (0.4 mm clear all round, open over the switch and under the button), made by a script from the board model's part list so that it always follows the board. Pads (dia 2.0 or short ribs, tops 0.2 mm under the plate) stand on the sheet wherever it is whole, no more than 10 mm apart between r 14 and r 30. It prints flat on the bed with no support. Row HEAD-M14: the plate's sag under 30 N at the worst place between pads (est. from the plate formula at 60 C) is less than its clearance to the tallest part nearby.
3. **The front segment's evenness** (about 2.9 to 1 est., because the board has D14 at 249 degrees, not 252): accepted for the first build with three identical segments. The tray may carry different baffle lengths beside that wider gap if the estimate improves by it (the tray is a home print; the cap does not change). A graded front segment is the first tuning print of the bench test (10.35 item 3).
4. **To be drawn, because they carry load or hold a part:** root radii R0.5 or more on the keys, the cap's lips and the bolt's guide (10.15); whatever holds the three window segments in their slots without rattle (crush ribs or a ledge), so that a segment cannot fall out when the cap is off. Not drawn, and said so in the parts notes: the foil strips (cut by hand from the tape), 0.2 mm edge breaks. The "SLIDE" arrow is deleted with the tab. Slot ends square to the ring: accepted.
5. **Rows still to write:** the ray test of the open USB port on the exported solids (no ray from outside reaches the board, a part or the pack), the wall and rim clearances all round (HEAD-M09), the radii, and the rows the definition lists that are cheap to measure; rows that measure the wrong thing (HEAD-M03a, M11) are corrected, not deleted.
6. The supply wire that touches the shroud's cheek (0.29 mm3) is moved in `harness.py` by the corrections engineer if `harness.py` is in the package's files, otherwise at integration.

### 10.39 Cartridge model: the lead's rulings on the geometry audit and the modeller's two questions (30 November)

Sources: `docs/r4/cart_geometry_audit.md` (CG-1 to CG-7) and `docs/r4/HANDOVER_cart.md` section 3. The cartridge model passes its 61 rows and its STEP files read back clean.

1. **CG-1, the cap's thin neck (0.56 mm) and roof (0.60 mm), both r3 shapes:** nothing has been machined yet, so they are corrected now. Metal is added **on the outside only** (the side away from the cartridge and the clean plenum) until both are 0.8 mm or more; the skirt's bore, the frame's seat, the plenum and every flow area stay exactly where they are. The clearances to the glass, the nut, the basket's rim and its hook band get rows. If 0.8 cannot be reached without moving an inside face, the r3 shape stays and the order guide's questions to the machining shop get the line "ring section 0.56 between the skirt and the body: confirm".
2. **CG-4, the finger tabs' outer root: R0.5** (the tab is pulled by fingers every change; a sharp root in printed nylon is where it would tear). The 1.0 mm cold clearance to the basket's ledge is kept by moving the tab's outer face 0.5 mm inward. Only if that cannot be done: a 0.6 x 45 degree chamfer on the inner edge of the basket's ledge. Hot, the frame grows about 0.4 mm more in radius than the basket (est.): the row states the clearance cold and hot.
3. **The chimney's lead-in** is as modelled: 1.0 mm along the axis at 30 degrees to the axis (0.58 mm on the radius), which leaves a 0.9 mm land on top.
4. The lip G11 drawn folded and its 1.4 g: accepted; the definition's 1.0 g is corrected.
5. **Stray lines in the order files:** the frame's crescent slivers (CG-2) and the holding comb's cracks (CG-6) are removed. The pack BP-05 is made by hand and is not ordered from its STEP: its skins and wedges (CG-3) are cleaned only where it takes minutes. The pointed lands in the engraved letter (CG-5, r3) stay.
6. CG-7: the process "FDM" (home printing: wall 0.8, slot 0.5, hole 1.0 mm, est.) is added to `fits.PROCESS` by the integration engineer.
7. Findings of the independent check `docs/r4/cart_check.md` that arrive after this section: where the check proposes a correction that changes nothing outside the cartridge's own parts, the corrections engineer makes it; anything that would move a face of another package, change a flow area by more than 2 %, or change what is bought, is listed for the lead with its numbers and not made.
8. **Independent check `docs/r4/cart_check.md` (added 23:10), finding 1, the finger tabs:** as proposed and as item 2: tabs 20 mm long, outer face an arc at r 69.4, root R0.5; the row shows the tab under 12 MPa with the root's stress raiser counted.
9. **Finding 3, the open strip at the three web notches** (0.5 x 9 x 10 mm each, a path round the media): it is closed in the model (the potting fills each notch) and the making procedure gets the step "fill the three notches with sealant and look through them against a lamp". A filter with a path round its media is not accepted, however small.
10. **Finding 4, the clean plenum's sections with the two clean-face beads counted:** accepted in writing: 14.74 cm2 outside the cup (-1.9 %), 14.37 cm2 inside the cup wall (-4.5 %; this replaces the -3.9 % of 10.29 item 5), 15.15 cm2 under the flared mouth (-2.4 %). None is the smallest section of its branch (the basket's slots are, 12.89 cm2); the cost is a few tenths of a pascal (est.). The beads hold the pleats and are laid by hand, so they stay as they are. Rows K12a and K12b count the beads.
11. **Finding 5:** the cap's drawing gets the row "chimney bore dia 67.50 +0.10 / 0", so that the cup cannot be pinched hot. Finding 6 (the frame natural grey, the pack and lip in their true colours in the STEP) is the integration engineer's. The remaining minor findings where they take minutes.

### 10.40 Head model: the lead's rulings on the geometry audit `docs/r4/head_geometry_audit.md` (30 November)

These add to 10.38. The corrections engineer works in this order, with a commit after each: (1) the bolt and its release; (2) the open USB port (no line of sight to the board, a part or the pack: a founder's note); (3) the plate's support; (4) the button; (5) thin places, the sealed hollow, the fin; (6) radii and the segments' hold; (7) check rows; (8) documents.

1. **HG-1, the bolt's outward stop:** in the new plain bolt (10.38 item 1) the stop is a shoulder of the bolt against a wall of the guide that is 1.0 mm thick or more. No 0.40 ledge.
2. **HG-4, what keeps the button in:** the cap's three small lips are deleted. The TPU button is a plug with its own retaining bead (0.4 mm proud, 45 degree flanks) that snaps under the lower edge of the plate's hole, as a rubber grommet does; it must need a deliberate pull with a fingernail to come out (est. 5 N or more) and cannot be pushed through by a 30 N press (the cone seat carries that). At final assembly a film of RTV108 in the seat seals it. HG-7: the flexing ring is 0.45 mm as defined (the model has 0.30).
3. **HG-5, the foot's outer lip:** the groove on the foot becomes 0.5 wide (r 38.5 to 39.0, 0.5 deep), so the lip outside it is 1.0 wide.
4. **HG-2:** no sealed hollow: the port block is solid back to the web. **HG-3:** the brow's lead-in is a revolved cut, no fin. **HG-6:** the slit beside the spring tongue is 0.6 or more. **HG-8:** the cover's strap is 0.6 thick all over, bent to the cap's radius; **HG-11:** the open-cover variant is one body. HG-12 falls away with the foot hole (10.38). HG-9 and HG-10 where it takes minutes. HG-14: the silicone ring gets its row in the hand-over.
5. For the integration engineer: `fits.PROCESS` gets the home-printing processes (PETG, TPU; wall 0.8 and 0.6, slot 0.5, est.) (HG-13); every different bought screw has its own part number (HG-15).
6. Findings of the independent check `docs/r4/head_check.md`: as 10.39 item 7. A line of sight through the open port to the board or a part is a blocker and is closed by the shroud's shape, not by a darker colour; the ray test on the exported solids is its row.
7. **Check F2 (added 22:55): the pinhole release gets its margin.** The guide's outer face is cut back to r 36.90 from 165 to 181 degrees, z 43.0 to 46.5, so that the rod's tip at r 37.40 has 0.50 mm to the guide and holds the bolt 0.30 mm inside the pad's face while the cap turns. The spring tongue is drawn with its 0.4 mm of preload (about 0.3 N with the bolt out); row: the bolt comes fully out by the tongue's force against friction 0.3 (est.).
8. **Check F3, the open USB port:** accepted as proposed: cheeks, shelf and back web up to z 50.80 (0.10 under the board), two back fins behind the socket's rear, so that a line in a side slit ends on black nylon. The strip of the board's underside right beside the socket cannot be covered by the shroud (the socket is soldered there): it is the one place closed by colour, the black marker strip of the definition, now **10 mm wide** (x -5.0 to 5.0); the guide says so. Row: of all rays through the opening, none meets a part of the board, the pack or a wire; the bare board is met only inside the marked strip.
9. **Check F9, the locked cap's 0.3 mm of side play:** not accepted as it is. Crush ribs on the base's rim wall (three or four, 1.0 wide, 0.10 mm interference nominal, class R of `fits.py`) centre the cap; their places are chosen so that the turning-on sweep stays at 0 overlap. Row: side play of the locked cap 0.00 on the solids.
10. **Check F12, the grip:** the grooves in five patches read as irregular. New: **one even ring of fine raised ribs all round the cap's side** (0.25 proud, 0.7 wide, every 3 degrees, z 40.0 to 51.0), interrupted only at the USB port and by a plain disc of dia 4 round the pinhole. Raised ribs thin no skin, so they can run over the pockets.
11. **Check F13, the grey strip in the shadow line at the pack end:** a black skirt on the base (r 37.2 to 38.2, z 38.5 to 39.3, from -33 to +33 degrees) hides the silicone ring.

### 10.41 Cartridge: closing of the model package (1 December)

The cartridge's corrections are done (`docs/r4/HANDOVER_cart.md`): finger tabs 2.4 x 20 mm with R0.5 roots (9.5 MPa in the pull case x 3; 1.17 mm to the basket's ledge cold, 0.66 mm hot), cap neck 0.82 mm, web notches potted, slivers gone, chimney bore toleranced. Two points were left for the lead:

1. The two plenum rows with the clean beads counted (14.36 cm2 inside the cup, 15.15 cm2 at r 38): accepted by 10.39 item 10; the rows K12b and K12c carry the accepted figures as their limits (`r4_checks_cart.py`).
2. **The cap's roof stays 0.60 mm** (r 68.55 to 69.2): both its faces carry a function (the nozzle ring stops on the upper one, the cartridge's frame on the lower one), so no metal can be added. It is a turned ledge 0.65 mm wide between two thicker sections, lightly loaded (under 1 MPa, est.); the drawing and the order sheet ask the machining shop to confirm it. This is one of the listed exceptions to "no wall under the process rule".

### 10.42 Twist-lock: closing of the model package; two late changes made by the lead (1 December)

The twist-lock's corrections are done (`docs/r4/HANDOVER_joint.md` section 9): 101 check rows, none failing; crush ribs locate the drum halves (no play); stop faces 8.9 mm2; plugs that grip; walls at the process rule; hub without flakes or slits; practice block M-X10. Two points came back to the lead and are decided and modelled here:

1. **The drum top's skin is 1.8 mm again.** With the inside kept as r3 over the wheel (10.36) and only 0.3 mm added outside, the skin was 1.54 to 1.59 mm and its stress under the 50 N side push was 8.9 to 16.4 MPa (est.; limit 12). The outside is now raised **0.55 mm** from the neck's foot (r 31.5) to r 36, out to nothing by r 38: skin 1.79 to 1.84 mm, stress 6.5 to 12 MPa (est.; the upper figure assumes the skin is held only at the outer wall, which is the least favourable case). The room for fingers under the head's foot is 9.15 mm next to the neck and unchanged (9.70 mm) from r 38 outward.
2. **The column screws and their caps (replaces the cap's sizes in 10.37 item 10).** Moving the socket heads up would have left 0.70 mm of nylon round the pockets. Instead the four column screws become the **low-head screw McMaster-Carr 92855A309** (M3 x 8, 18-8 stainless, head 5.5 x 2.0, 2.0 mm key; same thread in the insert), which leaves 1.1 mm in each pocket's mouth for a **black cap M-F05** (disc dia 6.6 x 1.0 with three crush ribs in the dia 7.0 pocket, flush with the deck's underside). Nothing else of the column changes: pocket, sleeve, crush ribs and stub stay as corrected. Four caps are fitted, eight ordered. They are pressed in by thumb and taken out with a knife tip in the chamfer groove when the drum is opened. The collar screws in the head stay 91292A112.
3. Accepted as modelled: the R0.3 on the lug's lower flank edge stopping where the root round takes over; the eleven small faces left on the hub (0.03 mm wide: no slit, no flake); the spanner lying on the relieved flange.
4. The rigidity of the whole chain (hand-over 9.2) is an estimate; the first-fit checks of the definition (13.3, 13.4) are what prove it on the real parts.

### 10.43 Button and light: the last open rules for the firmware (1 December)

The guides' engineer listed four rules that no ruling had fixed (`firmware/REQUIREMENTS_r4.md`). They are:

1. After the 0.6 s hold the fan starts at **Low**. Short presses step Low, Medium, High, Low. **A short press never switches off**; Off is the 2 s hold or the 45-minute auto-off.
2. The filter counter's reset is confirmed by all three segments on for 1 s.
3. **Battery hot** (cell over 45 C): the right and the left segment blink in turn, once a second, until it has cooled; at 58 C the fan stops with the fault pattern as before. The battery-low pattern (front segment, two blinks every 4 s) is used only for a low battery.
4. The guard behind the bonded pilot sleeve is wiped in place (it cannot come out without breaking the sleeve's bed); this is part of the P1 cleaning exception of 10.34 item 2.

### 10.44 Head: the lead's rulings on the corrections' open points (`docs/r4/HANDOVER_head.md` 9.2) (1 December)

The head's corrections did the bolt and its pinhole release (0.5 mm clear while turning), the port's shroud (no ray reaches a part), the perforated floor sheet with 107 pads, the button's own bead and 0.45 mm ring, the foot groove, the radii and the black skirt. Rulings on what was left:

1. **Hairlines to the bare board through the open port** (0.05 and 0.15 mm gaps that the socket needs to slide in, all inside the 10 mm marker strip): accepted. They are the "closed by colour" strip of 10.40 item 8.
2. **The cap's 0.3 mm of side play (check F9) is not accepted, and ribs on the rim wall are not possible** (the pads sweep it). New: **four crush lands on the base, one behind each of the cap's four pads.** Each land stands on the stepped-in wall (r 37.4) where its pad sits when locked, about 1.3 mm inside the pad's leading edge, 1.0 mm wide, 0.40 proud (0.10 mm interference with the pad's face at r 37.7, class R of `fits.py`), with a 30 degree lead-in on the side the pad comes from. The pads ride onto the lands only in the last 2 degrees of the turn, so the cap goes on freely, tightens at the end and is centred at four places round the ring, whatever the keys' fit is. Rows: the turning-on sweep with the lands counted as designed contact only in the last 2 degrees; side play of the locked cap 0.00; the lands' interference at the worst printing sizes.
3. **The grip (check F12):** as 10.40 item 10: one even ring of fine raised ribs all round the cap's side (0.25 proud, 0.7 wide, every 3 degrees, z 40.0 to 51.0), interrupted only at the USB port and by a plain disc of dia 4 round the pinhole. The grooves in patches go.
4. **The plate between pads (HEAD-M14):** if the row shows the 30 N sag over the crowded strip at the back (y 24 to 30) larger than the clearance to the parts there, the plate is made 1.2 mm thick over that strip on its underside where the parts allow, or a pad is added on the nearest free place; the reserve aluminium disc of 10.31 item 5 stays the fallback on record.
5. Accepted as modelled: the pocket's back corner R0.2 (the key's own root has R0.5; lift stress 1.8 MPa, est.); the keys' bearing 6.0 mm2 each; the button's bead 0.3 proud over the three transistors.

### 10.45 Integration: the lead's rulings on `docs/r4/INTEGRATION_findings.md` (1 December)

1. **I-1, part numbers BP-16 and BP-59 each name several different screws:** for r4 they stay as **family numbers** (BP-16 = M3 machine screws, BP-59 = M2 machine screws). Each set is told apart by its name and its McMaster-Carr number, which stand in the STEP, in `out/fasteners_r4.csv`, in the purchase list and in the assembly guide's fastener table. Renumbering touches every check, sheet and guide and is not worth the risk at release; it is recorded for the next round. The check row lists the families and does not fail.
2. **I-2:** (a) the three fan-board screws are now the catalogued **McMaster-Carr 92095A177** (M3 x 5 button head, 18-8) with washers 93475A210 (`puck_fan.py`, changed by the lead; same size and place as before). (b) The three clamp-ring screws (M2 x 4 countersunk, A2) are the same screw as the four motor-base screws: the exception of 10.23 item 4 covers them, and they are bought on the same purchase line (seven used).
3. **I-3, height:** with the r4 head the worst case is **132.80 mm with the design glass** (limit 133.0: met) and 133.53 mm with the most unfavourable glass (stated, as 10.15 asks). Nominal 127.60 mm. `params.height_budget()` still prints the r3 stack; the figures of record are those of `checks.py` section 7.
4. **I-5, the bellmouth's 0.95 mm place** (r3 shape; MJF rule 1.0): stays, listed. **I-6, the cap's 0.55 mm lips** above and below the lit band: accepted as the head's closing accepted them (they are the two black lines of the chamfer; the window segments behind them carry the load); they are on the question list to JLC3DP with the 0.8 mm pocket skins.
5. **The listed exceptions to "no wall under the process rule" in release r4** are therefore: the cap M-C01's roof 0.60 (10.41), the head cap's pocket skins 0.80 and band lips 0.55 (10.31, this item), the bellmouth's 0.95 place, and whatever the order guide's questions to the suppliers name with a ruling. Every other wall meets its rule.
6. I-4 and I-7 are steps of the release (drawings and order sheets are regenerated by the order-package job; the export and the checks are run again after the head's follow-up).

### 10.46 Head: closing of the model package (1 December)

The head's follow-up is done (`docs/r4/HANDOVER_head.md` section 10): four crush lands on the base centre the locked cap (the pads ride onto them only in the last 2 degrees of the turn; side play of the locked cap 0.00 on the solids); the grip is one even ring of 113 fine raised ribs, open only at the USB port and round the pinhole; the top plate's sag under a 30 N press is 0.27 mm against 0.40 mm of clearance (est.).

1. **The lands bite 0.15 mm, not 0.10** (0.45 mm proud): with the printing tolerance a land of 0.10 could miss its pad by 0.05 mm; at 0.15 it still touches at the worst small size. If a print comes out large the cap is stiff in its last 2 degrees at the first fitting: the founder takes a few strokes of a fine file off each land (the assembly guide says so). A land that is too loose cannot be mended; one that is too tight can.
2. Not re-run after the follow-up, and therefore run again in the release's full check: the turning-on sweep and the ray test of the open port (the follow-up added material only on the base's rim wall and on the cap's outside).

### 10.47 Order package: the lead's rulings on the order engineer's three questions (1 December)

1. **The motor's base pattern** is read as the usual convention for these motors: four M2 holes on a 12 mm circle, so that opposite holes are 12 mm apart (as `bought/motor.py` has it). It stays UNCONFIRMED until a ruler is put on the motor; it is one of the three ruler checks before the hat is ordered (10.25).
2. **The light's bench test** is done with a home print of the cap M-G02 (any dark filament), because the test gates the cap's order (10.31 item 8).
3. **The pan silicone S1:** the purchase list's main line is the red 500 x 500 x 2 mm high-temperature sheet without a food statement, two pieces, as 10.30 item 1 allows for P1; the food-grade red sheet (FDA 21 CFR 177.2600) is listed beside it as the choice for anyone who wants it. The founder is told in START_HERE.

### 10.48 Final check: the lead's rulings on `docs/r4/FINAL_CHECK.md` (1 December)

The final check read the zip back (253 parts, 1,050 solids, every solid valid; 127.60 mm), found every fastener hidden from every outside direction except one, and nothing but black plastic, the socket's mouth and the marked strip through the open USB port. The corrections engineer makes the following; each model change gets a row and the affected ray test or sweep is run again.

1. **F1, the clamp nut's lock screw seen through the glass:** the nut M-H02's lump is made longer downward so that the set screw's back end sits 0.5 mm or more inside it when set, provided 1.0 mm or more stays to every part below it (state the number). The guide's check becomes "the screw's end is inside the lump". If there is no room, say so with the numbers and leave the nut as it is: the lead then rules.
2. **F2, the drum's foot edge (0.36 mm at its bottom, an r3 shape):** as proposed: the outside and the bottom face stay; the inner taper ends at r 60.5 so that the wall is 1.0 mm or more down to the bottom face. The under-skirt throat's row is run again (the change is about 0.8 %, est.; the rule allows 2 %).
3. **F5, thin places:** removed or brought to their rule where it takes minutes: the sliver in the head base's STEP; the window segments' feather ends (0.45 or more); the tray sheet's webs between two windows (a web under 0.8 mm is removed: the two windows become one); the latch bolt's stop lug 1.0; the cartridge frame's 0.96 place 1.0. Accepted and added to the list of 10.45 item 5: the screw caps M-F05 (a 1.0 mm disc whose crush ribs are 0.65 high) and the USB cover's 0.44 mm lower edge (soft part).
4. **F6, the grip ribs:** 0.25 mm could come out faint in the printing process. They become **0.40 proud and 0.80 wide** (same count and pitch); nothing gets thinner. The order guide's question list to JLC3DP names them with the 0.8 skins and the 0.55 lips.
5. **F4, F7, F8, F10, F11, F12 and the known items (F3):** corrected as the check proposes: guide step references and a "guide step" for each fastener line; the stale sentences (caps, side play); colours of the pads and silicone parts as bought; the button's off-centre test added to the gate before the cap is ordered (VERIFICATION and order guide); claims worded to their evidence (the filter media's line; START_HERE's "every screw", "cannot wobble", "nothing visible"); sizes in the names of the non-McMaster screw sets; the fan-board screws' file tag; one sentence about carbon fines.
6. **F9, the light:** START_HERE and the guide say "about 1.5 to 2.5 to 1 on the sides and about 3 to 1 at the front (est.)", and the graded front segment is the bench test's first print.
7. START_HERE's "Status" section is rewritten by the lead when the corrections are in.
