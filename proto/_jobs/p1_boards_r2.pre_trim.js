export const meta = {
  name: 'panhalo-p1-boards-r2',
  description: 'Prototype P1 electronics, revision 2: head board, fan board and two small sensor boards for JLCPCB (schematics, layout, rule checks, fabrication files, 3D models), three independent reviews, corrections, a closing verification, firmware built for the ESP32-C3, firmware review',
  phases: [
    { title: 'Boards', detail: 'head board; fan board; Hall and probe boards', model: 'opus' },
    { title: 'Review and firmware', detail: 'three independent board reviews (fan board, head board, system and files); firmware 1.0' },
    { title: 'Fix', detail: 'each board corrected from the findings and re-released', model: 'opus' },
    { title: 'Close', detail: 'every finding proven closed in the released files; order checklist' },
    { title: 'Firmware review', detail: 'independent firmware review against the released boards' },
  ],
}

const QUALITY = `WORK QUALITY: you are running on a model chosen so this job can be done thoroughly. Any remark you may see about saving budget applies to the coordinating session only. It does NOT mean you should shorten, skip or economise your own work. Do the whole job, and verify your own results before you report them. The founder will order these boards assembled, with long lead times, and needs them to work the first time: an unchecked pin is a failed order.
RULES: never write AI model names into files. SI units. Mark every estimate and every unconfirmed fact (every LCSC part number, price and stock figure is unconfirmed unless a research report confirmed it from a search result). Write for the founder (a mechanical-engineering student): plain words first. Work only under /home/user/panhalo/proto/ (read anything under /home/user/panhalo). Never put the founder's name, email or the product's name into a web search: search for parts and facts only. THIS MACHINE HAS RESTARTED WITHOUT WARNING DURING LONG JOBS: keep a STATUS.md in your folder current, save to disk early and often, and if your output files already exist when you start, read them and continue instead of starting again. Keep CPU and memory use modest (other jobs run beside you): no ray-traced board renders.`

const BRIEF = `READ FIRST, IN FULL:
- /home/user/panhalo/proto/PROTO_BRIEF.md (binding). Section 10 is the newest ruling and wins; inside it, part 10.7 wins over 10.2 to 10.5.
- /home/user/panhalo/proto/docs/P1_architecture_r2.md: **the design definition you build from** (it has been recomputed by two independent checkers; its last section records what they changed). Above all its section 5 (electronics: block diagram, the four boards with outlines, faces, zones and height limits, every connector with its part, pin-out and mating cable, the power tree, the ESP32-C3 pin map, the I2C bus, protections, the hardware interlock) and section 8 (the board job and the firmware job with their outputs and acceptance checks). Where it leaves you a choice it says so; where it does not, do not make one: if you find it wrong, say so in your report and in /home/user/panhalo/proto/pcb/board_interfaces.md, and build the corrected thing.
- /home/user/panhalo/proto/pcb/TOOLING.md (the proven board flow on this machine: KiCad 9 driven from Python, the JLCPCB rule files, the release script and its checklist; follow it exactly, including its warnings) with the worked example in /home/user/panhalo/proto/pcb/_flow_test/.
- /home/user/panhalo/proto/research/R8_low_profile_board_parts.md and R8_parts.csv (the low parts with LCSC numbers, heights and footprint sources), R6_flat_motor.md (the motor, its leads, its electrical data), R7_flat_battery.md (the two packs, their plugs and leads), R3_fan_motor_driver.md (what is known of the MCF8316A driver), R2_bought_parts.md and bought_parts.csv.
- /home/user/panhalo/proto/research/R10_mcf8316a_open_designs.md with R10_mcf8316a_pins.csv, R10_mcf8316a_registers.csv and R10_mcf8316a_regs.h: **the MCF8316A's pin-out, application circuit, I2C protocol, register map and known traps, extracted from several independent open designs and drivers on GitHub, with the confidence of each fact**, and a table of where to find the other chips' pin-outs. For the MCF8316A it replaces the first revision's search-snippet notes wherever they differ; where R10 marks a fact as in doubt, treat it as unconfirmed and design so that either reading works (a 0-ohm link or a solder-free option the founder can choose is better than a guess).
- The first revision of the electronics, kept for reuse: /home/user/panhalo/proto/pcb/_r1_head_board/ and /home/user/panhalo/proto/pcb/_r1_power_board/ (DESIGN.md, STATUS.md, the scripts that generate each schematic and layout, the local libraries in /home/user/panhalo/proto/pcb/lib and lib_power, the earlier web findings on pin-outs). Their schematics passed the electrical rule check; their layouts were for other outlines and are not reused. Background: /home/user/panhalo/docs/electronics.md and /home/user/panhalo/firmware (firmware 0.4 and its host test harness).
- If /home/user/panhalo/proto/cad/p1/INTERFACES.md exists and is dated after the design definition, it holds the CAD job's view of each board's mechanical side: where it differs from the design definition, the design definition wins; write the difference into /home/user/panhalo/proto/pcb/board_interfaces.md so the CAD job sees it.`

const RESULT_SCHEMA = {
  type: 'object',
  properties: {
    summary: { type: 'string' },
    files_written: { type: 'array', items: { type: 'string' } },
    key_results: { type: 'array', items: { type: 'string' } },
    changes_to_design_definition: { type: 'array', items: { type: 'string' } },
    open_items: { type: 'array', items: { type: 'string' } },
    issues_for_lead: { type: 'array', items: { type: 'string' } },
  },
  required: ['summary', 'files_written', 'key_results', 'changes_to_design_definition', 'open_items', 'issues_for_lead'],
}

async function run(prompt, opts) {
  const o = { model: 'opus', effort: 'xhigh', ...opts }
  const r = await agent(prompt, o)
  if (r) return r
  log(`retrying ${opts.label}`)
  return await agent(prompt, { ...o, label: opts.label + ':retry' })
}

const BOARD_DO = `FOR EACH BOARD, IN THIS ORDER:
1. A design note first (DESIGN.md in the board's folder): every block with the part chosen and why (prefer parts in KiCad's library and in JLCPCB's basic or preferred list; take the LCSC numbers from R8 and mark each as confirmed by R8 or unconfirmed), the calculations (currents, losses, temperature rise, inductor and capacitor values from the datasheet equations, divider values, LED currents, pull-ups, protection thresholds, the charger's settings, strapping pins), each connector's pin-out against its mating part and cable with the source of the pin order, each part's temperature rating against where it sits, and what happens in each fault of the design definition's protections table.
2. The schematic, generated by script as in TOOLING.md (reuse the first revision's generator where the circuit is unchanged), with the electrical rule check clean and every net named for what it does. A net-by-net check of the exported netlist against your intended connections, as the first revision did.
3. Footprints: for every part not in KiCad's library, get the footprint with easyeda2kicad from its LCSC number if the download works from here, otherwise draw it from the maker's drawing; either way measure the result against the datasheet's land pattern and record the check. Parts without a 3D model get a simple body of the right outline and height so that the board's STEP model is true to height.
4. The layout: outline, mounting holes, connector positions, entry directions and heights exactly as the design definition gives them; a height check of every part on each face against the face's limit; placement for the power paths first (short, wide, with the calculated copper width for the current and temperature rise); test pads for every rail and signal the founder may need to probe; labels on the silk for every connector and its pin 1; the board's name, revision and date. Route (Freerouting for the general nets is fine; power paths and anything sensitive by script), then the design rule check clean against the JLCPCB rule file, with the schematic-parity check.
5. Release with the release script: Gerbers, drill files, BOM and placement files in JLCPCB's columns, the STEP model of the populated board, 2D plots of both faces; then the checklist of TOOLING.md with every item answered. Copy the STEP model and a small text file of the board's outline, hole positions and tallest parts to /home/user/panhalo/proto/pcb/for_cad/ for the CAD job.
6. A page for the founder in the board's folder (README.md): what the board does, what plugs in where (a labelled plot), how to order it assembled on JLCPCB step by step with the options to tick (thickness, layers, finish, which sides are assembled, parts JLCPCB must source from outside its own stock), what to check in JLCPCB's own preview (rotations, polarity marks), and the first power-on checks with the expected voltages at the test pads.`

const headPrompt = `${BRIEF}

YOUR JOB: design the head board M-E01, revision 2 (in the grip head, over the flat battery pack): the battery side and the user side as the design definition's section 5 lists them. Folder: /home/user/panhalo/proto/pcb/head_board/ (new; start its scripts from /home/user/panhalo/proto/pcb/_r1_head_board/). You may use up to 12 web searches for pin tables and land patterns you cannot confirm from the earlier notes.

${BOARD_DO}

RETURN: summary; files_written; key_results (the parts chosen for each block, the check results, the board's size and layer count, the tallest part on each face, the heat released on the board at each speed, the estimated assembled price); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

const fanPrompt = `${BRIEF}

YOUR JOB: design the fan board M-E02 (on the motor's aluminium hat at the foot of the neck): the step-up converter to the motor driver's supply, the electronic fuse, the current measurement, the TI MCF8316A motor driver with its application circuit, the fire thermostat in series, the push-in terminals, the sockets for the sensor boards and for the cable to the head, the hat temperature sensor, the converters for the probes, the hardware interlock from the cartridge's Hall switch, the bus isolation, and the fall-back pads for a bought speed controller, as the design definition's section 5 lists them. Folder: /home/user/panhalo/proto/pcb/fan_board/ (new; start from /home/user/panhalo/proto/pcb/_r1_power_board/, whose notes hold the pin-outs already confirmed for the step-up converter, the electronic fuse and the current monitor, and whatever its last run confirmed of the MCF8316A). The board runs at 90 to 100 C on induction and may see 115 C before the firmware stops the fan: every part is chosen and derated for that, and the note gives each part's rating.

THE MOTOR DRIVER NEEDS SPECIAL CARE. Take the MCF8316A1VRGFR's pin-out and application circuit from R10 (several independent working designs), check the local symbol and footprint in lib_power against R10 pin by pin before you use them, and for whatever R10 leaves open work it out from datasheet facts you can confirm (you may use up to 20 web searches for the pin table, the application circuit, the buck regulator's modes and its external parts, the charge pump, the I2C address and electrical levels, the speed input modes, the DRVOFF and BRAKE pins, the fault output, the thermal pad). Write every pin and its source into DESIGN.md. Mark anything you could not confirm, so that the reviewer and the founder check it against the datasheet PDF before ordering; give the founder that check as a table (pin, what we connected, where to look in the datasheet).

${BOARD_DO}

RETURN: summary; files_written; key_results (the parts chosen for each block with temperature ratings, what is confirmed and unconfirmed about the motor driver, the check results, the board's size and layer count, the tallest part, the heat released at each speed, the estimated assembled price); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

const smallPrompt = `${BRIEF}

YOUR JOB: design the two small sensor boards of the design definition's section 5: M-E03 (in the lower drum: the Hall switch over the cartridge's magnets and the temperature bead that stands in the fresh-air path) and M-E04 (the probe board: a temperature sensor on a small board with a socket, used for the exhaust at the seam roof and as spare test probes). Folders: /home/user/panhalo/proto/pcb/hall_board/ and /home/user/panhalo/proto/pcb/probe_board/ (an earlier hall_board folder holds only a status note; replace it). Both sit in air of up to 100 C in normal use and more on gas: choose and derate every part for it. Keep both boards as small and as simple to place as the design definition's seats require, with their mounting features exactly as it gives them. JLCPCB makes at least five of each: say how many the founder should order and what the spares are for. You may use up to 8 web searches.

${BOARD_DO}

RETURN: summary; files_written; key_results; changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

phase('Boards')
const [head, fan, small] = await parallel([
  () => run(headPrompt, { label: 'pcb:head', phase: 'Boards', schema: RESULT_SCHEMA }),
  () => run(fanPrompt, { label: 'pcb:fan', phase: 'Boards', schema: RESULT_SCHEMA, model: undefined, effort: undefined }),
  () => run(smallPrompt, { label: 'pcb:hall+probe', phase: 'Boards', schema: RESULT_SCHEMA }),
])
log(`boards: head ${head ? 'done' : 'FAILED'}, fan ${fan ? 'done' : 'FAILED'}, small ${small ? 'done' : 'FAILED'}`)

const pick = r => r && { key_results: r.key_results, changes: r.changes_to_design_definition, open_items: r.open_items, issues: r.issues_for_lead }

phase('Review and firmware')
const designers = JSON.stringify({ head: pick(head), fan: pick(fan), small: pick(small) }).slice(0, 30000)

const REVIEW_RULES = `You designed none of this. Assume something is wrong and find it: a clean report is only believable if it lists what you checked and how. You are a REVIEWER: do NOT change the boards' folders (two other reviewers and the firmware writer are reading them at the same time; a correction pass follows yours). If you need to run a script or a check, copy the board's folder to a scratch directory under /home/user/panhalo/proto/pcb/review/scratch_<your name>/ and work there. Write your findings to your report file, each with: severity (blocker: the board would not work or would be damaged; major: a function or a protection fails, or the founder cannot assemble or order it; minor), the place (board, reference, net, pin, file and line), what is wrong, the evidence (the datasheet fact with its source, the measurement, the netlist line), and the exact correction. End with the list of what you checked and found right, and what you could not check.`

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
          board: { type: 'string' },
          place: { type: 'string' },
          what: { type: 'string' },
          evidence: { type: 'string' },
          fix: { type: 'string' },
        },
        required: ['severity', 'board', 'place', 'what', 'evidence', 'fix'],
      },
    },
    checked_and_right: { type: 'array', items: { type: 'string' } },
    could_not_check: { type: 'array', items: { type: 'string' } },
  },
  required: ['summary', 'report_file', 'findings', 'checked_and_right', 'could_not_check'],
}

const reviewFanPrompt = `${BRIEF}

The four boards are designed: /home/user/panhalo/proto/pcb/head_board/, fan_board/, hall_board/ and probe_board/. Their designers report: ${designers}

YOUR JOB: an independent review of THE FAN BOARD M-E02 before the founder orders it assembled. Report: /home/user/panhalo/proto/pcb/review/REVIEW_fan.md. You may use up to 20 web searches to check pin tables and land patterns.
1. The MCF8316A first: every one of its 40 pins and the pad, in the schematic's netlist and in the layout, against R10's pin table (and R10's confidence for that pin), the application circuit against R10's (every external part, value, voltage rating), the buck regulator's mode and its parts, the charge pump, AVDD and DVDD, the grounds and how they join, the I2C pins behind the isolating FETs, DRVOFF and the hardware interlock from the Hall switch (walk the truth table: cartridge out, cable unplugged, Hall board unpowered, controller in reset: the bridge must be off in each), BRAKE, SPEED/WAKE, FG, nFAULT, the unused pins. The footprint against R10's land pattern facts: measure it in the released board file (pad size, pitch, exposed pad, pin 1 corner against the silk mark and against JLCPCB's placement rotation).
2. Then every other part the same way, net by net against its datasheet facts: the step-up converter (pin-out, feedback divider for 9.0 V, compensation, current limit, soft start, inductor saturation current against the peak, diode or synchronous output, input and output capacitors at their DC bias, enable), the electronic fuse (limit setting, slew, under- and over-voltage pins), the current monitor (shunt value and power, the address pins), the two converters for the probes and their references, the hat temperature sensor, the thermostat's place in the power path and what its opening does to every chip, the fall-back pads for a bought speed controller and how the board is switched to them without soldering if the design definition asks for that.
3. Voltages and currents on every net in every state (off, asleep, running at each speed, High at the 2.0 A battery limit, stalled motor, shorted phase, thermostat open, cartridge out, supply wires reversed at the push-in terminals, the head cable unplugged while running, the motor wires in any order): is any pin's absolute maximum exceeded, does any protection fail to act, is anything back-powered through an I/O pin?
4. Heat: each part's loss and temperature at a hat of 90, 100 and 115 C against its rating; the copper path to the hat; the capacitor and connector ratings.
5. The layout: current paths and copper widths against the calculated currents, the switching loops of the step-up converter and of the driver, thermal vias, courtyard overlaps, the height of every part on each face against the design definition's limits, the outline, holes, terminal and socket positions and wire directions against the design definition and /home/user/panhalo/proto/pcb/for_cad/, silk labels, test pads the founder needs.

${REVIEW_RULES}

RETURN: summary (how many findings by severity, the most serious); report_file; findings; checked_and_right; could_not_check.

${QUALITY}`

const reviewHeadPrompt = `${BRIEF}

The four boards are designed: /home/user/panhalo/proto/pcb/head_board/, fan_board/, hall_board/ and probe_board/. Their designers report: ${designers}

YOUR JOB: an independent review of THE HEAD BOARD M-E01 before the founder orders it assembled. Report: /home/user/panhalo/proto/pcb/review/REVIEW_head.md. You may use up to 20 web searches to check pin tables and land patterns.
1. Net by net through the exported netlist against the datasheet facts of every part: the battery input (both packs of R7: plug, polarity as the pack is actually wired, the push-in terminal for the bare-wire pack; reverse-polarity protection; the fuse; what happens when a pack is plugged in backwards or while USB is connected), the USB-C socket (CC resistors, shield, data pins to the ESP32-C3's USB pins with their series parts and protection), the charger (programming resistors for the charge current, input limit, timer, the thermistor network for the 5 to 43 C window with the pack's own or the board's thermistor, status pins, power-path behaviour with the fan running), the 3.3 V supply over the whole cell range and at the fan's start, the ESP32-C3-MINI-1 (every pin used: strapping pins and their levels at reset, the pins the module does not allow, USB, the antenna end and its keep-out in copper and in parts on BOTH faces, decoupling, the reset and boot arrangement needed to flash it over USB the first time and to recover a board with bad firmware), the light ring's driver and LEDs (currents, the address, what they show at power-up before the firmware runs), the button (debounce, wake from sleep), the accelerometer (address, interrupt), the cell and board temperature sensors, the switch that feeds the fan board (current rating, gate drive, what it does in reset and with the controller unpowered, inrush into the fan board's capacitors).
2. Voltages and currents on every net in every state (shipping with no pack, pack only, USB only, both, charging while running, cell at 3.0 and 4.2 V, deep-discharged cell, the bench mode with a dummy cell that the brief describes for gas tests, the head cable unplugged, the supply wires to the fan board shorted): is any absolute maximum exceeded, can the cell be charged outside its window or discharged below its limit, what does the board draw asleep, and how many months does a full pack last on the shelf?
3. Heat: the loss on this board at each speed against the design definition's limit for the head (0.3 W at Medium, 0.6 W at High), part by part.
4. The layout: the antenna keep-out, current paths, the charger's thermal pad, courtyard overlaps, the height of every part on each face against the design definition's limits and zones (nothing tall over the pack), the outline, post holes, the USB-C socket's position and overhang against the shell wall, the button and LED positions against the top ring and light ring, the sockets' and terminals' wire directions, all against the design definition and /home/user/panhalo/proto/pcb/for_cad/; silk labels; test pads.

${REVIEW_RULES}

RETURN: summary (how many findings by severity, the most serious); report_file; findings; checked_and_right; could_not_check.

${QUALITY}`

const reviewSystemPrompt = `${BRIEF}

The four boards are designed: /home/user/panhalo/proto/pcb/head_board/, fan_board/, hall_board/ and probe_board/. Their designers report: ${designers}

YOUR JOB: an independent review of THE FOUR BOARDS AS ONE SYSTEM, of the two small sensor boards, and of the files that go to JLCPCB. Report: /home/user/panhalo/proto/pcb/review/REVIEW_system.md. Two other reviewers take the fan board's and the head board's circuits net by net; you take everything between and after. You may use up to 15 web searches.
1. Every cable and wire, pin by pin, at both ends: the physical position of pin 1 on each socket in the LAYOUT (not only the net names), the ready-made cable's wiring (straight or crossed: take it from R8 and the cable's listing), the result at the far end. A mirrored socket is the classic first-order failure: draw each link as a small table (signal, board A reference and pin and pad position, wire colour or position, board B reference and pin). The same for the two supply wires and the motor, thermostat and pack leads into the push-in terminals: wire gauge and strip length against what each terminal accepts, which hole is which on the silk, what happens if two are swapped.
2. The system's behaviour: the power-up and power-down order of the two boards, the I2C bus with every address (no clash), its pull-ups (one set, where), its length and capacitance against the speed chosen, what the bus does while the fan board is unpowered or the head cable is unplugged, grounds and return paths for the motor current against the signal ground of the sensors, the hardware interlock from the Hall board to the driver through every connector on the way, what the system draws asleep.
3. The two small boards M-E03 and M-E04 completely: circuit against the parts' datasheet facts, temperature ratings, the Hall switch's operate and release points against the magnets' field in the lower-lid definition (/home/user/panhalo/proto/docs/P1_r2_lid_group.md section 7.6), the element's position against the board's seat, the bead's place, sockets and their mating cables, mounting features against the design definition, how many to order.
4. Every connector against its mating part (R6, R7, R8): pitch, gender, key, locking, the height with the plug in and the cable bent, against the mechanics.
5. The fabrication files of all four boards: re-read the Gerbers and drill files with the independent reader of TOOLING.md and compare with the boards; the BOM and placement files line by line against the schematics and layouts (reference, value, footprint, LCSC number against R8 and the designers' notes, side, position, rotation); list every part whose rotation or polarity the founder must look at in JLCPCB's preview, with a picture or a plain description of what right looks like; the panel or single-board order settings; which parts JLCPCB must source from outside its stock and what to do if one is unavailable on the day (the named alternates).
6. Run the release script's checks again yourself on copies, including the deliberately-broken-copies test of TOOLING.md on one board.

${REVIEW_RULES}

RETURN: summary (how many findings by severity, the most serious); report_file; findings; checked_and_right; could_not_check.

${QUALITY}`

const fwPrompt = `${BRIEF}

The boards are designed (/home/user/panhalo/proto/pcb/head_board/, fan_board/, hall_board/, probe_board/, each with DESIGN.md and its netlist); three independent reviews of them run beside you and a correction pass follows, which may change a pin: read /home/user/panhalo/proto/pcb/review/ (REVIEW_fan.md, REVIEW_head.md, REVIEW_system.md) as far as they exist before you finish, list in your report every pin and address your code depends on so that the firmware reviewer can re-check them after the corrections, and take the pin map and the I2C addresses from the released schematics, not from memory. Their designers report: ${JSON.stringify({ head: pick(head), fan: pick(fan), small: pick(small) }).slice(0, 20000)}

YOUR JOB: firmware 1.0 for P1 (design definition section 5, its firmware plan, and section 8). Folder: /home/user/panhalo/proto/firmware/.
1. Port firmware 0.4 (/home/user/panhalo/firmware/panhalo_proto/) to the ESP32-C3 on the head board with the real pin map: one button; the light ring through its driver; three speeds; the motor through the MCF8316A over I2C (a small driver with every register value in one table with its source and meaning; a USB serial console that can read and write any register, run the chip's own motor measurement and print the result, so the founder can tune on the bench without rebuilding; the speed loop; every fault read and reported; register addresses and values you cannot confirm marked as such in the table and the README with the bench steps that confirm them); the fall-back for a bought speed controller behind a build option; the battery-current limit; the pack setting (60 C or 55 C stop); the charge rules (5 to 43 C; waiting to charge; the fold-back); the heat rules of brief 10.5 item 8 as amended by 10.7 (hat sensor stop at 115 C); the cartridge interlock; the thermostat's state; logging of every temperature and state to flash at 1 Hz with a way to read the log over USB; the bench mode that runs the fan from USB power with a dummy cell (for gas tests); the wheel-balancing routine of the design definition and R6 (accelerometer, four runs, the answer in plain words).
2. Keep the logic testable off the board: move the host test harness of firmware 0.4 across (/home/user/panhalo/firmware/host_test/), extend it for every new rule and for the balancing solver, and keep its mutation checks. Run it.
3. **Build it for the board, here.** GitHub can be reached from this machine (github.com, raw.githubusercontent.com, objects.githubusercontent.com) and so can PyPI; dl.espressif.com, downloads.arduino.cc and PlatformIO's registry cannot. So: get Espressif's tool chain for the ESP32-C3 from GitHub (ESP-IDF by git with its submodules, its tools installer told to fetch from GitHub, or the tool chain archives from the espressif/crosstool-NG releases), and build with ESP-IDF (plain ESP-IDF code is preferred over the Arduino layer if that is what builds here). Record every command in a script under /home/user/panhalo/proto/firmware/tools/ so that the build can be repeated, compile, record the size and every warning, and keep the binaries (bootloader, partition table, application) with their flash offsets. If the tool chain cannot be had from here, say exactly what was tried and what failed, and leave a build that the founder can run with one command on their own computer.
4. A page for the founder (README.md): how to flash the binaries over the USB-C socket the first time without installing a build system (esptool from PyPI with the exact command, and the buttons to hold if the board does not enter its loader by itself), how to read the log, what the light ring shows in each state, how to change the three speed settings, how to run the motor set-up and the balancing routine, and the bench checks in order with what to expect at each.

RETURN: summary; files_written; key_results (compiled or not and why, binary sizes, harness results, the pin map and addresses used, what about the motor driver is unconfirmed); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

const [revFan, revHead, revSystem, fw] = await parallel([
  () => agent(reviewFanPrompt, { label: 'pcb:review fan board', phase: 'Review and firmware', schema: FINDINGS_SCHEMA }),
  () => run(reviewHeadPrompt, { label: 'pcb:review head board', phase: 'Review and firmware', schema: FINDINGS_SCHEMA }),
  () => run(reviewSystemPrompt, { label: 'pcb:review system and files', phase: 'Review and firmware', schema: FINDINGS_SCHEMA }),
  () => run(fwPrompt, { label: 'fw:build', phase: 'Review and firmware', schema: RESULT_SCHEMA }),
])
const allFindings = [revFan, revHead, revSystem].filter(Boolean).flatMap(r => r.findings || [])
const count = sev => allFindings.filter(f => f.severity === sev).length
log(`board reviews: fan ${revFan ? 'done' : 'FAILED'}, head ${revHead ? 'done' : 'FAILED'}, system ${revSystem ? 'done' : 'FAILED'}; findings: ${count('blocker')} blocker, ${count('major')} major, ${count('minor')} minor; firmware: ${fw ? 'done' : 'FAILED'}`)

phase('Fix')
const fixPrompt = (which, folders) => `${BRIEF}

The four boards have been reviewed by three independent reviewers. Their reports: /home/user/panhalo/proto/pcb/review/REVIEW_fan.md, REVIEW_head.md and REVIEW_system.md. Their findings, as data: ${JSON.stringify(allFindings).slice(0, 60000)}

YOUR JOB: correct ${which} (folder${folders.length > 1 ? 's' : ''}: ${folders.join(', ')}). Two other engineers are correcting the other boards at the same time: change only your own folder${folders.length > 1 ? 's' : ''} and your board's files in /home/user/panhalo/proto/pcb/for_cad/; where a finding needs a change on both ends of a cable, make your end as the reviewer's correction says and write what the other end must be into /home/user/panhalo/proto/pcb/board_interfaces.md under "Corrections after review" (read that section before you finish and apply what the others wrote for your board).
1. Take every finding that concerns your board (also those in the system review). For each: check it yourself against the source (a reviewer can be wrong: if you reject a finding, write the evidence), then correct the design scripts, not the generated files.
2. Re-generate the schematic and layout, re-run the electrical rule check, the net-by-net check, the design rule check with the schematic-parity check, and the release script with its whole checklist. Refresh the STEP model and outline note in for_cad if anything mechanical changed, and say so loudly in your report (the CAD job models the board).
3. Write FIXES.md in your board's folder: each finding, accepted or rejected with the evidence, what was changed (file and line), and the check that proves it. Update DESIGN.md and the founder's README.md where the correction changes what they say.

RETURN: summary; files_written; key_results (findings accepted, rejected, corrected; every pin, connector position, outline or height that changed); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`
const [fixHead, fixFan, fixSmall] = await parallel([
  () => run(fixPrompt('the head board M-E01', ['/home/user/panhalo/proto/pcb/head_board/']), { label: 'pcb:fix head', phase: 'Fix', schema: RESULT_SCHEMA }),
  () => run(fixPrompt('the fan board M-E02', ['/home/user/panhalo/proto/pcb/fan_board/']), { label: 'pcb:fix fan', phase: 'Fix', schema: RESULT_SCHEMA }),
  () => run(fixPrompt('the two sensor boards M-E03 and M-E04', ['/home/user/panhalo/proto/pcb/hall_board/', '/home/user/panhalo/proto/pcb/probe_board/']), { label: 'pcb:fix hall+probe', phase: 'Fix', schema: RESULT_SCHEMA }),
])
log(`fixes: head ${fixHead ? 'done' : 'FAILED'}, fan ${fixFan ? 'done' : 'FAILED'}, small ${fixSmall ? 'done' : 'FAILED'}`)

phase('Close')
const closePrompt = `${BRIEF}

The four boards were reviewed by three independent reviewers (/home/user/panhalo/proto/pcb/review/REVIEW_fan.md, REVIEW_head.md, REVIEW_system.md) and corrected by three engineers (FIXES.md in each board's folder; cross-board notes in /home/user/panhalo/proto/pcb/board_interfaces.md under "Corrections after review"). The correctors report: ${JSON.stringify({ head: pick(fixHead), fan: pick(fixFan), small: pick(fixSmall) }).slice(0, 30000)}

YOUR JOB: close the review. You designed, reviewed and corrected none of this.
1. For EVERY finding in the three review reports: open the released files (netlist, board file, BOM, placement file, Gerbers) and prove for yourself that it is corrected, or that its rejection is right. A finding is closed only by evidence in the released files, never by a line in FIXES.md.
2. Because three people changed three folders at once: re-do the pin-by-pin table of every cable and wire link at both ends from the final layouts (physical pin 1 positions), re-check every I2C address, and re-check that every part height, outline, hole and connector position still matches the design definition and the files in /home/user/panhalo/proto/pcb/for_cad/.
3. Re-run the release script's checks on all four boards from their folders and the independent Gerber reader; confirm each board's release folder is complete and current (dates after the last change of its scripts).
4. Correct anything still open yourself (design scripts first, then re-generate and re-release), and re-verify.
5. Write /home/user/panhalo/proto/pcb/REVIEW.md for the founder and the lead: in plain words what was reviewed and what was found; the table of every finding with its state and evidence; what could not be fixed; what only a real board can prove and the bench step that proves it; **the table of datasheet checks the founder must do with the PDFs open before ordering** (part, pin or value, what we assumed, where to look), led by the MCF8316A items R10 left in doubt; and **a one-page order checklist for the four boards** (files to upload, options to tick, parts to confirm in stock with their alternates, what to look at in JLCPCB's placement preview, how many of each to order).
6. List every pin, address, connector position, outline or height that differs from what the boards' designers first reported, for the firmware reviewer and the CAD job.

RETURN: summary (findings in total, closed, rejected with reason, still open; the most serious); files_written; key_results (item 6 in full); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`
const closing = await agent(closePrompt, { label: 'pcb:close review', phase: 'Close', schema: RESULT_SCHEMA })

phase('Firmware review')
const fwReviewPrompt = `${BRIEF}

The boards have been reviewed and released (/home/user/panhalo/proto/pcb/REVIEW.md) and firmware 1.0 written (/home/user/panhalo/proto/firmware/). The engineer who closed the board review reports: ${JSON.stringify(pick(closing)).slice(0, 12000)}. The firmware's author reports: ${JSON.stringify(pick(fw)).slice(0, 12000)}

YOUR JOB: an independent review of the firmware against the released boards and the design definition, before the founder flashes it. You wrote none of it. Assume something is wrong and find it.
1. The pin map and every I2C address in the code against the released schematics of all four boards (after the review's changes), pin by pin: direction, pull-ups, active level, boot-strapping pins, the pins USB uses.
2. Every safety rule of the brief and the design definition against the code path that implements it and against a host test that would fail if it were removed (run the harness; add the missing tests; run the mutation checks): cell stop for both pack settings, charge window, battery-current limit, exhaust, intake and hat stops, cartridge interlock (hardware and firmware), stall and fault handling with retries and latch, the 8 W rule if kept, the bench mode's limits (it must not charge or discharge a cell while the dummy is fitted; say how the firmware knows), what happens on every sensor being unplugged or shorted, on brown-out, on a watchdog reset while the fan runs.
3. The motor driver: every register address and value in the table against a source; the start-up sequence; what the firmware does if the chip does not answer or reports a fault at start; the speed loop's stability with a polled speed reading (step it in the harness with a simple motor model).
4. The balancing routine: the solver against an independent calculation; what the founder is told if the readings are too noisy to use.
5. The build: repeat it from the recorded script in a clean directory; compare the binary; read every warning.
6. The founder's README: follow it literally as a newcomer would and fix what is unclear or wrong.
Fix what you find, re-run the harness and the build, and write /home/user/panhalo/proto/firmware/REVIEW.md: each finding (what, where, how found, what you changed), what only a real board can prove, and the bench sequence that proves it.

RETURN: summary (how many findings, how many fixed, the most serious); files_written; key_results; changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`
const fwReview = await agent(fwReviewPrompt, { label: 'fw:review', phase: 'Firmware review', schema: RESULT_SCHEMA })
return { head, fan, small, reviews: { fan: revFan, head: revHead, system: revSystem }, fixes: { head: fixHead, fan: fixFan, small: fixSmall }, closing, fw, fwReview }
