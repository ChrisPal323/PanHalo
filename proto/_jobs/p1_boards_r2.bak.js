export const meta = {
  name: 'panhalo-p1-boards-r2',
  description: 'Prototype P1 electronics, revision 2: head board, fan board and two small sensor boards for JLCPCB (schematics, layout, rule checks, fabrication files, 3D models), independent review with fixes, firmware built for the ESP32-C3, firmware review',
  phases: [
    { title: 'Boards', detail: 'head board; fan board; Hall and probe boards', model: 'opus' },
    { title: 'Review and firmware', detail: 'independent board review with fixes; firmware 1.0', model: 'opus' },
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

THE MOTOR DRIVER NEEDS SPECIAL CARE. Work the MCF8316A1VRGFR's pin-out and application circuit out from datasheet facts you can confirm (you may use up to 20 web searches for the pin table, the application circuit, the buck regulator's modes and its external parts, the charge pump, the I2C address and electrical levels, the speed input modes, the DRVOFF and BRAKE pins, the fault output, the thermal pad). Write every pin and its source into DESIGN.md. Mark anything you could not confirm, so that the reviewer and the founder check it against the datasheet PDF before ordering; give the founder that check as a table (pin, what we connected, where to look in the datasheet).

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
  () => run(fanPrompt, { label: 'pcb:fan', phase: 'Boards', schema: RESULT_SCHEMA }),
  () => run(smallPrompt, { label: 'pcb:hall+probe', phase: 'Boards', schema: RESULT_SCHEMA }),
])
log(`boards: head ${head ? 'done' : 'FAILED'}, fan ${fan ? 'done' : 'FAILED'}, small ${small ? 'done' : 'FAILED'}`)

const pick = r => r && { key_results: r.key_results, changes: r.changes_to_design_definition, open_items: r.open_items, issues: r.issues_for_lead }

phase('Review and firmware')
const boardReviewPrompt = `${BRIEF}

The four boards are designed: /home/user/panhalo/proto/pcb/head_board/, fan_board/, hall_board/ and probe_board/. Their designers report: ${JSON.stringify({ head: pick(head), fan: pick(fan), small: pick(small) }).slice(0, 30000)}

YOUR JOB: an independent review before the founder orders. You designed none of this. Assume something is wrong and find it. You may use up to 20 web searches to check pin tables and land patterns.
1. Net by net through each schematic against the datasheet of every part (pin numbers, pin functions, absolute maximum ratings, recommended circuits, enable and strapping levels, the USB-C socket's CC resistors and data pins, the charger's programming, the step-up converter's compensation and current limit, the ESP32-C3's boot strapping and the pins that must not be used, the MCF8316A's every pin).
2. The boards as one system: every cable pin by pin at both ends (a mirrored socket is the classic first-order failure: check the physical pin 1 positions in the layouts and the ready-made cable's wiring, not only the net names), the two supply wires, the grounds, the I2C bus with all addresses and what happens to it when the fan board is unpowered, the power-up sequence, the hardware interlock from the Hall switch, what the system draws asleep.
3. Every connector against its mating part (R6, R7, R8): pin order, pitch, gender, key, the wire gauge each push-in terminal accepts against the motor's, thermostat's and pack's leads, the direction the wire leaves against the mechanics.
4. The layouts: current paths and copper widths, thermal vias and the pad to the hat on the fan board, clearance round the ESP32 module's antenna, the footprints against the datasheets' land patterns (measure them), courtyard overlaps, the height of every part against its face's limit in the design definition, parts on the edge the mechanics need clear, silk legibility, test pads.
5. The fabrication files: re-read the Gerbers and drill files with the independent reader of TOOLING.md; the BOM and placement files line by line against the schematic and layout; the rotations JLCPCB is known to need for the footprints used (list every part the founder must check in the preview); every part's LCSC number against R8 and the designers' notes.
6. Run the release script's checks again yourself, including the deliberately-broken-copies test of TOOLING.md on one board.
Fix what you find in the design scripts, re-run and re-release (and refresh /home/user/panhalo/proto/pcb/for_cad/), and write /home/user/panhalo/proto/pcb/REVIEW.md: each finding (what, where, how found, what you changed), what you could not fix, what only a real board can prove, the table of datasheet checks the founder must do with the PDFs open before ordering, and a one-page order checklist for the four boards.

RETURN: summary (how many findings, how many fixed, the most serious); files_written; key_results; changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

const fwPrompt = `${BRIEF}

The boards are designed (/home/user/panhalo/proto/pcb/head_board/, fan_board/, hall_board/, probe_board/, each with DESIGN.md and its netlist); an independent review of them runs beside you and may change a pin: read /home/user/panhalo/proto/pcb/REVIEW.md if it exists before you finish, and take the pin map and the I2C addresses from the released schematics, not from memory. Their designers report: ${JSON.stringify({ head: pick(head), fan: pick(fan), small: pick(small) }).slice(0, 20000)}

YOUR JOB: firmware 1.0 for P1 (design definition section 5, its firmware plan, and section 8). Folder: /home/user/panhalo/proto/firmware/.
1. Port firmware 0.4 (/home/user/panhalo/firmware/panhalo_proto/) to the ESP32-C3 on the head board with the real pin map: one button; the light ring through its driver; three speeds; the motor through the MCF8316A over I2C (a small driver with every register value in one table with its source and meaning; a USB serial console that can read and write any register, run the chip's own motor measurement and print the result, so the founder can tune on the bench without rebuilding; the speed loop; every fault read and reported; register addresses and values you cannot confirm marked as such in the table and the README with the bench steps that confirm them); the fall-back for a bought speed controller behind a build option; the battery-current limit; the pack setting (60 C or 55 C stop); the charge rules (5 to 43 C; waiting to charge; the fold-back); the heat rules of brief 10.5 item 8 as amended by 10.7 (hat sensor stop at 115 C); the cartridge interlock; the thermostat's state; logging of every temperature and state to flash at 1 Hz with a way to read the log over USB; the bench mode that runs the fan from USB power with a dummy cell (for gas tests); the wheel-balancing routine of the design definition and R6 (accelerometer, four runs, the answer in plain words).
2. Keep the logic testable off the board: move the host test harness of firmware 0.4 across (/home/user/panhalo/firmware/host_test/), extend it for every new rule and for the balancing solver, and keep its mutation checks. Run it.
3. **Build it for the board, here.** GitHub can be reached from this machine (github.com, raw.githubusercontent.com, objects.githubusercontent.com) and so can PyPI; dl.espressif.com, downloads.arduino.cc and PlatformIO's registry cannot. So: get Espressif's tool chain for the ESP32-C3 from GitHub (ESP-IDF by git with its submodules, its tools installer told to fetch from GitHub, or the tool chain archives from the espressif/crosstool-NG releases), and build with ESP-IDF (plain ESP-IDF code is preferred over the Arduino layer if that is what builds here). Record every command in a script under /home/user/panhalo/proto/firmware/tools/ so that the build can be repeated, compile, record the size and every warning, and keep the binaries (bootloader, partition table, application) with their flash offsets. If the tool chain cannot be had from here, say exactly what was tried and what failed, and leave a build that the founder can run with one command on their own computer.
4. A page for the founder (README.md): how to flash the binaries over the USB-C socket the first time without installing a build system (esptool from PyPI with the exact command, and the buttons to hold if the board does not enter its loader by itself), how to read the log, what the light ring shows in each state, how to change the three speed settings, how to run the motor set-up and the balancing routine, and the bench checks in order with what to expect at each.

RETURN: summary; files_written; key_results (compiled or not and why, binary sizes, harness results, the pin map and addresses used, what about the motor driver is unconfirmed); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

const [boardReview, fw] = await parallel([
  () => run(boardReviewPrompt, { label: 'pcb:review', phase: 'Review and firmware', schema: RESULT_SCHEMA }),
  () => run(fwPrompt, { label: 'fw:build', phase: 'Review and firmware', schema: RESULT_SCHEMA }),
])
log(`board review: ${boardReview ? 'done' : 'FAILED'}; firmware: ${fw ? 'done' : 'FAILED'}`)

phase('Firmware review')
const fwReviewPrompt = `${BRIEF}

The boards have been reviewed and released (/home/user/panhalo/proto/pcb/REVIEW.md) and firmware 1.0 written (/home/user/panhalo/proto/firmware/). The board reviewer reports: ${JSON.stringify(pick(boardReview)).slice(0, 12000)}. The firmware's author reports: ${JSON.stringify(pick(fw)).slice(0, 12000)}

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
return { head, fan, small, boardReview, fw, fwReview }
