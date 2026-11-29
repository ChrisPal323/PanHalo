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
