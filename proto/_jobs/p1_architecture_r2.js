export const meta = {
  name: 'panhalo-p1-architecture-r2',
  description: 'Prototype P1 design definition, revision 2 (low profile, gas): architect writes it, two independent checkers recompute it, architect corrects it',
  phases: [
    { title: 'Define', detail: 'one architect writes the design definition and its check script' },
    { title: 'Check', detail: 'two independent checkers: fit and assembly; power, heat and air', model: 'opus' },
    { title: 'Correct', detail: 'the architect applies the findings and closes the document' },
  ],
}

const QUALITY = `WORK QUALITY: this job decides whether parts ordered with long lead times fit and work the first time. Do the whole job thoroughly and verify your own numbers before you report; an unchecked dimension is a failed order. Any remark you may see about saving budget applies to the coordinating session only, not to you.
RULES: never write AI model names into files. SI units (pan sizes in inches). Mark every estimate and every unconfirmed fact. Write for the founder (a mechanical-engineering student): plain words first, a short "In plain words" section at the top, labels in everyday words. Work only under /home/user/panhalo/proto/ (read anything under /home/user/panhalo). You should not need the web. THIS MACHINE HAS RESTARTED WITHOUT WARNING DURING LONG JOBS: save to disk early and often; if your output files already exist when you start, read them and continue instead of starting again. Keep CPU and memory use modest (other jobs run beside you).`

const INPUTS = `READ FIRST, IN FULL:
- /home/user/panhalo/proto/PROTO_BRIEF.md. **Section 10 is the newest ruling (28 November: low profile, and gas) and wins over everything else; inside section 10, part 10.7 (written after the third research round) wins over 10.2 to 10.5:** two boards (a head board and a fan board on the motor's hat), the motor and battery choices, sensors as small boards. Sections 7 to 9 stand as amended by section 10.
- /home/user/panhalo/proto/docs/P1_architecture.md: the first architecture. Its structure, part numbering (M-xx made, BP-xx bought), fit classes, gates and risk register are kept wherever section 10 does not change them. It was written for a bought blower, a polycarbonate dome, a power board in the neck and a round cell: all withdrawn.
- The research: /home/user/panhalo/proto/research/R1_jlc_processes.md (what JLC makes; section 6 design rules), R2_bought_parts.md and bought_parts.csv, R3_fan_motor_driver.md (the MCF8316A driver and the fan's duty; its motor choice is withdrawn) with R3_motor_sizing.py, R5_hot_filter_and_fan.md, and the third round written for section 10: **R6_flat_motor.md** (the motor, with R6_motor_calc.py), **R7_flat_battery.md** (the pack), **R8_low_profile_board_parts.md** and R8_parts.csv (connectors and low parts with LCSC numbers).
- The lower lid, defined in parallel by another engineer: /home/user/panhalo/proto/docs/P1_r2_lid_group.md with P1_r2_lid_checks.py and the glass request P1_glass_dome_RFQ.md, if they exist yet. You do not redesign the lower lid; you take its interface table. If the file is not there or not finished, work to the CAD V4 interface (hub top, bayonet, fresh-air path, magnets) and list that as open.
- The reviewed production design: /home/user/panhalo/cad/PARAMS_v4.md, /home/user/panhalo/cad/out_v4/checks.txt and checks.json, /home/user/panhalo/cad/panhalo_v4.py (drum, deck, bellmouth, guard, wheel, seam, struts, neck, head: the exact geometry), /home/user/panhalo/docs/V2_lead_decisions.md sections 12.2 to 12.6.
- Electronics so far: /home/user/panhalo/proto/pcb/TOOLING.md; /home/user/panhalo/proto/pcb/head_board/DESIGN.md and STATUS.md and /home/user/panhalo/proto/pcb/power_board/DESIGN.md and STATUS.md (two schematics that pass their electrical rule checks; they are now merged into one board); /home/user/panhalo/docs/electronics.md part B (B6 and B7: the head's heat model and power budget) with its script /home/user/panhalo/firmware/host_test/e1_rev3_calcs.py; the firmware /home/user/panhalo/firmware/panhalo_proto/ (version 0.4) and architecture section 5.11.
- Gas: /home/user/panhalo/analysis/cfd/gas/gas_exterior.md; and, if they exist yet, /home/user/panhalo/analysis/cfd/gas/gas_interior.md, /home/user/panhalo/proto/docs/P1_gas_thermal.md and P1_gas_design.md (they were briefed before section 10 and assume the old head; use their temperatures, not their layout).
- What an interrupted CAD run left: /home/user/panhalo/proto/cad/p1/DESIGN_NOTES.md, INTERFACES.md, params.py, fits.py (reuse what still holds; much of it describes the withdrawn blower drum and tall head).`

const RESULT_SCHEMA = {
  type: 'object',
  properties: {
    summary: { type: 'string' },
    files_written: { type: 'array', items: { type: 'string' } },
    key_numbers: { type: 'array', items: { type: 'string' } },
    changes_to_brief_or_research: { type: 'array', items: { type: 'string' } },
    open_items: { type: 'array', items: { type: 'string' } },
    decisions_for_lead: { type: 'array', items: { type: 'string' } },
  },
  required: ['summary', 'files_written', 'key_numbers', 'changes_to_brief_or_research', 'open_items', 'decisions_for_lead'],
}

const FINDINGS_SCHEMA = {
  type: 'object',
  properties: {
    summary: { type: 'string' },
    report_file: { type: 'string' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          severity: { type: 'string', enum: ['blocker', 'major', 'minor'] },
          where: { type: 'string' },
          what: { type: 'string' },
          evidence: { type: 'string' },
          fix: { type: 'string' },
        },
        required: ['severity', 'where', 'what', 'evidence', 'fix'],
      },
    },
    numbers_recomputed: { type: 'array', items: { type: 'string' } },
  },
  required: ['summary', 'report_file', 'findings', 'numbers_recomputed'],
}

const definePrompt = `You are the system architect of a prototype ("P1") of a kitchen product: a glass pan lid with a battery fan and a filter in its knob. The founder orders every made part from JLC (JLCPCB assembled boards, JLC3DP printing, JLCCNC machining and sheet metal) plus one glass dome from a lid factory, assembles with screws and plugs, solders nothing, and needs it to work the first time. The lead engineer has ruled the architecture (brief section 10). Your job is to turn those rulings into the one design definition that the board job, the CAD job, the firmware job and the assembly guide are built from.

${INPUTS}

YOUR OUTPUT:
1. /home/user/panhalo/proto/docs/P1_architecture_r2.md. It replaces the first architecture completely for everything above the lower lid: a build job that reads only this file, the brief, the research and the lower-lid definition must build the right thing without making a design decision. Same section plan as the first architecture (1 P1 in one page; 2 part list; 3 the stack and every size; 4 the air path and the fan; 5 electronics; 6 assembly order, tools and first power-on; 7 risks, gates, cost and mass; 8 the work plan for the board, CAD, firmware and guide jobs with their acceptance checks; 9 decisions for the lead and what is not confirmed). Tables before prose. Do not carry over text about withdrawn things.
2. /home/user/panhalo/proto/docs/P1_r2_checks.py: a script that recomputes and asserts every number of the document that can be computed (run it; it must pass), and prints the tables the document quotes.
3. Section sketches as SVG made by a script, in /home/user/panhalo/proto/docs/fig/ (the whole stack; the drum with motor, hat, adapter and wheel; the neck; the head in two sections at right angles; each board's faces with zones).

THE LEAD'S DECISIONS YOU WORK OUT TO DIMENSIONS (do not reopen them; if one cannot be met, show why with numbers and put it under decisions for the lead with your recommendation):
A. **Height.** Limit 133.0 mm from the seat plane (z -73.0) to the head top; target 128. Give the stack layer by layer and the height reached with every tolerance at its worst (the glass dome's height tolerance comes from the lower-lid definition).
B. **Drum.** Outside and air path exactly as CAD V4 (dia 123, z 0.3 to 27.0, fresh-air gap, deck, bellmouth, inlet guard, wheel position, 30 degree seam, sharp lower lip). Printed nylon (MJF PA12): a lower drum and a drum top joined at the struts; say how (screw count, thickened struts or bosses) and show the seam's net area is 13.0 cm2 or more and the fresh-air path areas match CAD V4. One strut carries the wires of the Hall board and the intake-air probe from the lower drum to the neck: size the passage for real wires and plugs.
C. **Motor, hat, adapter, wheel.** The motor is R6's first choice, with its second source accepted by the same parts if R6 says that is possible. A machined aluminium hat set into the drum top (give its fixing and how the joint is closed to the exhaust): the motor's base bolts into it from above with the screw length that cannot reach the windings; the leads leave through it upward; the fire thermostat (130 C, strip type, brief 10.7) is clamped on it; the fan board sits on its top face. The hub cup as R6 designed it (machined aluminium, centred on the 1.5 mm shaft stub, held by the two bell-face screws, the printed wheel on its flange with screws into aluminium) unless you can show a better way: fits, runout budget, shims, how the wheel is put on and taken off through the drum. Start from R6's hat and hub-cup dimensions and its caliper list, and say which dimensions stay open until the motors are measured and how the order plan handles that. The wheel: CAD V4 blade geometry; give the hub region, the clearances to the bellmouth, deck and skin with the printed tolerances, and the balancing features. Two wheel designs in the order: the V2 wheel and one with more pressure in the same envelope (define it and say what it trades).
D. **Fan duty and supply.** With R6's motor data and R3's duty: speeds and torque at Low, Medium and High on the P1 air path (adapt /home/user/panhalo/proto/docs/P1_airpath_check.py: the path is CAD V4's with P1's pleat pack and basket slots), currents, losses, and the motor driver's supply (R6: a fixed 9.0 V takes both motors with the 30 % speed headroom; check it). The step-up converter and the MCF8316A settings follow from it. Battery current is held at 2.0 A or less: say what that does to High as the cell empties.
E. **Neck.** Dia 50 (up to 56 only if the fan board needs it, brief 10.7), 10 mm high, printed nylon; it may be one part with the head's lower shell if that removes a joint: how it fastens to the drum top and to the head so that every screw can be reached in the assembly order; the heat shield; the wire guide; the load path when the lid (up to about 1.5 kg with thick glass) is lifted by the head, checked for nylon at 130 C with a factor of at least 4.
F. **Head.** The stack of brief 10.3 with R7's pack and R8's parts; the pocket that takes R7's first choice and its alternates; the board's outline, mounting, and its two faces with zones and heights; the kidney slots and wire paths with lengths and where the slack lies; the button (one cap; stiffness and travel; the board must not touch the cell under a 10 N press); the light ring and its diffuser material (it must survive the head's gas temperatures: no acrylic); the USB-C opening; how the head is opened and closed (which screws, from where) with the lid assembled; the top cap. **Thermal concept: an insulated floor, and almost no heat made inside the head** (brief 10.7: the power stage is on the fan board, the head's own heat is 0.3 W or less at Medium and 0.6 W or less at High). Under the cell a bright foil and an insulating pad (aerogel or silicone foam sheet that can be bought). Choose the top cap's and top ring's material for feel and cost (printed nylon, or machined aluminium anodised black; say what an aluminium cap does to the radio). Redo the head heat balance of electronics.md B7 for this layout with its script (induction, Low, Medium and High, central and pessimistic; with the cell step-up rule) and state the cell temperature against both packs' limits (55 C and 60 C, brief 10.7). Then the gas case, for the record (gas tests run with a dummy cell and USB power): minutes from 25 C to 55 C and to 60 C in the pocket with the air round the head at 80, 100 and 130 C.
G. **Boards (brief 10.7).** Four designs: the head board M-E01, the fan board M-E02 on the motor's hat, the Hall-and-intake board M-E03 in the lower drum, and the small probe board M-E04 (exhaust, and spares for tests). Divide the two earlier schematics between M-E01 and M-E02 as 10.7 says. For each board give: outline, thickness, layers, mounting, its faces with zones and height limits, every part that matters with its LCSC number from R8, every connector with its part, position, mating part and the ready-made cable or wire that goes into it (length and where to buy), and what the board job keeps from the earlier schematics and what changes. For the whole: the block diagram; the ESP32-C3 pin map (few analogue inputs: say what is read where); the I2C bus with every address, its speed, the length of its cable, and how the fan board is kept from hanging the bus when it is unpowered; the power tree with currents and losses at each speed, and the heat released on each board against its limit; the fan board's temperature (the hat sits above the exhaust: compute it from electronics.md B6 and B7 for Low, Medium and High, and say how large the hat's plate must be to keep the board at 95 C or less on induction); the protections table (include: cartridge out, stalled wheel, shorted motor lead, reversed pack, flat pack, USB plugged in while hot, thermostat open, fan-board cable unplugged); the hardware interlock from the Hall switch to the driver; the fall-back pads for a bought speed controller; test pads; the accelerometer (in the head). Show that the fan board fits the neck: draw it to scale with the three-pole WAGO terminals and the sockets, and if it does not fit 44 mm, say what neck diameter it needs (56 mm at most).
H. **Sensors and firmware.** The rules of brief 10.5 item 8 worked into the firmware plan of the first architecture's 5.11: the motor profile (MCF8316A over I2C: set-up, self-measurement, speed loop on its speed signal, faults), the heat rules, logs, the bench commands over USB, the pack setting (60 C or 55 C stop, current limit), the bench mode that runs the fan from USB power with a dummy cell (for gas tests), and a **wheel-balancing routine** as R6 defined it (four runs, the size of the once-per-turn vibration from the head's accelerometer, weights of foil tape on the underside of the back plate): the firmware runs the wheel at a set speed, reports the vibration, and tells the founder the weight and the place. Say what the wheel needs for it (marks, a ring).
I. **Simple assembly.** Count the made parts, bought parts, screws and plugs, and cut them where you can. One screw family (M3 A2) plus the motor's M2 screws. Captive nuts or threads cut in aluminium; no heat-set inserts. Section 6 gives every step with its tool and check, including: measuring the motor and pack on arrival, fitting the motor and wheel, balancing, first power-on on the bench, the dummy-cell heat test before a live cell goes over a hot pan, and the gas test with its rules.
J. **Order plan with gates.** What is bought and measured first (motor, pack), the glass dome enquiry (the long-lead part), then the JLC orders; what each gate checks; cost and mass tables (mass target 1,300 g with 3.0 mm glass; say what it is with 4.0 mm).
K. **Honesty about what is not proven:** the wheel has never run; the driver chip's register set-up is known only from search results; the gas case is a model. For each, the fall-back that is already in the order.

RETURN: summary (plain words); files_written; key_numbers (height reached; head stack; head diameter; motor and supply voltage; speeds and powers; heat in the head and cell temperatures; minutes on gas; mass; cost; part and screw counts); changes_to_brief_or_research (anything you had to change, with the reason); open_items; decisions_for_lead.

${QUALITY}`

phase('Define')
const def = await agent(definePrompt, { label: 'architect: define', phase: 'Define', schema: RESULT_SCHEMA })
if (!def) { log('architect returned nothing'); return { def: null } }

const CHECK_COMMON = `You are an independent checker. Another engineer has written the design definition of a prototype kitchen product (a glass pan lid with a battery fan in its knob): /home/user/panhalo/proto/docs/P1_architecture_r2.md with its check script P1_r2_checks.py and figures in /home/user/panhalo/proto/docs/fig/. Parts will be ordered from it with long lead times and must fit and work the first time. Your job is to find what is wrong, missing or unproven in it, by recomputing from the sources, not by reading the author's script and agreeing. Assume there are errors; a clean report needs evidence.

${INPUTS}

Write your own check script (do not import the author's) and your report. For every finding give: severity (blocker: parts would not fit, assemble or work; major: likely trouble or a rule of the brief broken; minor), where in the document, what is wrong, the evidence (your number against theirs, or the source line), and the fix you propose. Also list the numbers you recomputed and found right. Do not edit the architecture file.`

const fitPrompt = `${CHECK_COMMON}

YOUR SCOPE: fit, assembly and manufacture.
- Recompute the height stack from the seat plane to the head top, layer by layer, at nominal and at worst-case tolerance; the head stack; the drum (motor, hat, adapter, wheel, guard, back plate, skin: every axial and radial clearance with printed-part tolerance of 0.3 mm and the motor's dimension spread from R6); the neck; the pack's pocket against R7's dimensions and tolerances; the head board against the head (outline, parts heights on both faces from R8, zones beside the pack, USB-C opening); the fan board against the hat, the neck bore and the head's floor (every part height from R8, the terminals' wire entry directions, the plugs with their cables bent); the sensor boards in their seats; the service strut's passage against the plug that must pass through it; wire and cable paths and lengths.
- Walk the assembly order step by step: can every part go in, can every screw be reached with the tool named, is any plug hidden or any wire too short, can the wheel be removed again, can the head be opened with the lid assembled? Is anything asked of the founder that needs soldering, crimping or a tool not listed?
- Check every made part against the JLC process rules of R1 section 6 (minimum wall, gaps on moving fits, holes, threads, tool reach) and the brief's material rulings (10.5); every bought part against a real part in R2, R6, R7 or R8.
- Check the interface with the lower lid (P1_r2_lid_group.md if present) dimension by dimension.
- Count parts and screws yourself; say what could still be removed.
Report: /home/user/panhalo/proto/docs/review/P1_r2_check_fit.md (script: P1_r2_check_fit.py in the same folder).

RETURN: summary; report_file; findings; numbers_recomputed.

${QUALITY}`

const powerPrompt = `${CHECK_COMMON}

YOUR SCOPE: power, heat, air and control.
- The fan: recompute the operating points on the air path (system curve from the areas and the filter, the wheel's estimated curve), speeds, shaft power, the motor's currents and losses from R6's data, the driver's supply voltage for 30 % headroom, the electrical frequency against the driver's limit.
- The power tree: every rail, current, loss and efficiency at Low, Medium and High and at the 8 W limit; the battery current against the pack's protection and its plug's rating; the charger and its temperature window; the fuse; reverse polarity; what happens with the cartridge out, a stalled wheel, a shorted motor lead, a flat battery, USB plugged in while hot.
- The ESP32-C3 pin map: boot-strapping pins, USB pins, analogue channels, I2C addresses of every device on the bus (both boards), the bus when the fan board is unpowered, how speed and faults reach the firmware, the hardware interlock; is any pin used twice or in a way the chip does not allow?
- The head heat balance: recompute it independently from electronics.md B7's conductances for the new layout (insulated floor, flat pack, the power stage on the fan board in the neck) and the fan board's own temperature on the hat for induction at Low, Medium and High, and the minutes to the 60 C stop on gas at 80, 100 and 130 C air; say whether the stated cell temperatures and margins hold.
- Temperatures of each material and part against its limit on induction and at the firmware's gas limits (exhaust 130 C, intake 120 C): nylon parts, motor magnets, bearings, wheel under centrifugal load, thermostat trip against normal running, electronics ratings.
- The firmware plan: do the heat rules, the stops and the balancing routine make sense and can they be implemented with the sensors and signals on the board?
Report: /home/user/panhalo/proto/docs/review/P1_r2_check_power.md (script: P1_r2_check_power.py in the same folder).

RETURN: summary; report_file; findings; numbers_recomputed.

${QUALITY}`

phase('Check')
const checks = (await parallel([
  () => agent(fitPrompt, { label: 'check: fit and assembly', phase: 'Check', schema: FINDINGS_SCHEMA, model: 'opus', effort: 'xhigh' }),
  () => agent(powerPrompt, { label: 'check: power, heat, air', phase: 'Check', schema: FINDINGS_SCHEMA, model: 'opus', effort: 'xhigh' }),
])).filter(Boolean)

const nFind = checks.reduce((n, c) => n + c.findings.length, 0)
log(`checkers returned ${checks.length} reports with ${nFind} findings`)

phase('Correct')
const correctPrompt = `You are the system architect who wrote /home/user/panhalo/proto/docs/P1_architecture_r2.md (with P1_r2_checks.py and the figures) for a prototype kitchen product. Two independent checkers have recomputed it. Their reports are in /home/user/panhalo/proto/docs/review/ (P1_r2_check_fit.md, P1_r2_check_power.md, with their scripts). Their findings, as returned:

${JSON.stringify(checks.map(c => ({ summary: c.summary, report_file: c.report_file, findings: c.findings })), null, 1).slice(0, 60000)}

${INPUTS}

YOUR JOB: close the document.
1. Take every finding in turn. Decide with evidence whether it is right. If it is, correct the document, the check script and the figures; if it is not, say why in the reply table. Blockers and majors must each end as corrected or as refuted with numbers. Do not weaken a rule of the brief to make a finding go away.
2. Read /home/user/panhalo/proto/docs/P1_r2_lid_group.md again (it may have been finished or changed since you wrote your file) and bring the interface between the two documents into exact agreement; list every value you changed and anything the lower-lid definition must change.
3. Re-run the check script until it passes. Add at the end of the document a section "Revision record" with a table: finding, verdict, what changed.
4. Write /home/user/panhalo/proto/docs/review/P1_r2_reply.md: one row per finding with your verdict and the change.

RETURN: summary (plain words: what changed, what the checkers got wrong, what stays open); files_written; key_numbers (the final ones); changes_to_brief_or_research; open_items; decisions_for_lead.

${QUALITY}`

const fin = await agent(correctPrompt, { label: 'architect: correct', phase: 'Correct', schema: RESULT_SCHEMA })
return { define: def, checks, final: fin }
