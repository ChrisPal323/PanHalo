export const meta = {
  name: 'r4-model',
  description: 'P1 r4: model one work package to its definition, check it independently on the exported files, correct it',
  phases: [
    { title: 'Model', detail: 'CadQuery model to the definition, own checks, STEP round trip, pictures', model: 'opus' },
    { title: 'Check', detail: 'independent check on the exported files' },
    { title: 'Correct', detail: 'corrections, re-verification, documents of the parts', model: 'opus' },
  ],
}

const PRE = `You are an engineer on a hardware project: prototype P1 of a glass pan lid with a battery fume extractor on top (redesign round r4). The repository is /home/user/PanHalo (git, branch main). Other engineers work in the same working tree at the same time.

READ FIRST, in this order: HANDOFF.md (section 1 is the founder's notes word for word: they are the job; section 4 is how to work); proto/PROTO_BRIEF.md sections 10.12 to the end (10.15 onward are the lead engineer's rulings for this round; they are binding; a later section wins over an earlier one and over every definition); PROGRESS.md; then the files your task names.

RULES
- Write for the founder (a mechanical-engineering student): plain words, short sentences, numbers with units (SI; pan sizes in inches). Mark estimates "(est.)" and anything nobody has confirmed "UNCONFIRMED". Say what you checked and how.
- Never write AI model names or AI tool names into project files. Never put the founder's name, e-mail address or the product's name into a web search or any request to an outside service.
- Verify on the files, not on intentions: build, export, read back, measure, render and LOOK at the pictures (open each PNG) before you report anything.
- If your output files already exist when you start (an earlier engineer on this job was interrupted), read them, read the last lines of proto/docs/r4/AGENT_LOG.md and "git log --oneline -15", and continue from where the work stops; do not start again.
- Save early and often. Commit after every finished part and at least every 20 minutes: "git add <your files>" (never "git add -A" or "git add ."), "git commit -m '<what; say unfinished if it is>'", then "git push origin main". Never commit a module that does not build. If git says index.lock exists, wait a few seconds and retry. Never rebase, reset, stash, amend, switch branch or touch other people's uncommitted files. If the push is refused, leave it: the lead pushes.
- Append one line to proto/docs/r4/AGENT_LOG.md when you start, at each commit and when you finish:  echo "- $(date -u +%H:%M) <your job name>: <what is done, what is next>" >> proto/docs/r4/AGENT_LOG.md   and include that file in your commits.
- Your final message is read by the lead engineer, not the founder: 150 to 300 words, facts only: what you delivered (file paths), the key numbers, what failed or is unfinished, and what the lead must rule on.

THE MODEL (proto/cad/p1, python3, CadQuery 2.8; read README.md, the last 40 lines of STATUS.md and the newest "Revision" sections of INTERFACES.md before you change anything)
- params.py holds every r3 dimension; lid_*.py is the lower lid, puck_*.py the upper lid, boards.py the boards, harness.py the wires; lib.py has the Part record and geometry helpers; fits.py the process rules (PROCESS: smallest wall, hole and gap for MJF, machined aluminium, sheet, ...) and fit classes; assembly.py builds everything ("python3 assembly.py", about 70 s; assembly.build(only=[modules]) for a few).
- Round r4 works in packages, each with its own files, so that engineers never edit the same file at the same time. You may edit ONLY the files your job lists as yours. Never edit: params.py (your new values go into your package's params_r4_<package>.py: R4 = new values, reached as P["r4_<package>"]; OVERRIDE = r3 keys of P whose value changes; SUPERSEDED = labels of params.check_sources() that r4 changes on purpose; "python3 params.py" must still pass), assembly.py, checks.py, lid_checks.py, puck_checks.py, export.py, part_style.py, revision.py, lib.py, fits.py, bought/fasteners.py. If one of them needs a change for your work, write the exact change into your hand-over note; the integration engineer makes it. order.py, lid_drawings.py and puck_drawings.py are edited only in the last step of a package and only in the rows or specs of your own parts, with small edits made right after re-reading the file.
- Fasteners: every screw, washer and threaded insert in the model is an exact bought part from proto/cad/p1/bought/fasteners.py (the catalogue keyed by McMaster-Carr part number, data from proto/research/R13_fasteners_inserts.md): take the solids and the hole and boss sizes from it; give each fastener set its part number in the Part's title and material. If the part you need is not in the catalogue, do not invent one: say so in your hand-over note and use the nearest catalogued part.
- Your package's checks live in your own module proto/cad/p1/r4_checks_<package>.py built with review/r4_tools.Rows (read the docstring of review/r4_tools.py): one row per check of the definition's list "checks the model must pass", measured on the real solids (boolean intersection volumes for overlaps, distances for clearances, section areas for flow, sweeps for moving parts), plus the height ("python3 params.py": nominal 127.60 or lower, worst case by brief 10.15) where your parts touch it.
- STEP round trip of every part you changed or added: "python3 review/r4_tools.py roundtrip <modules>" must end with 0 FAILED (every solid valid after reading the file back). Known pitfall: a curved face whose trimmed range crosses the seam of a periodic surface can come back inverted; the cure used before is in puck_top.lock_cutter (split the tool's curved faces at 90 degrees).
- Pictures with review/r4_tools.picture into proto/cad/p1/review/r4_png/<package>_*.png: "before" pictures first (of the r3 parts you will change), then "after" pictures from the same views, sections through every new feature, and one picture for each of the founder's notes your package answers, taken the way the founder would look at the STEP. Look at each one. Stray edges, cut-off features, loose bodies, slivers, visible fasteners, see-through parts that should be solid: fix the model, not the picture.
- Every made part must be one valid solid (unless it is a set of identical loose pieces), obey its process rules (fits.PROCESS), and be reachable for assembly in the order the definition gives.
- Other engineers edit their own modules in this same folder while you work. If a module that is not yours fails to import or build, its owner is probably in the middle of an edit: wait a minute and try again (up to five times); never edit or revert it. If it stays broken, work against the last committed state of the neighbours: "git worktree add --detach /tmp/claude-0/snap_<your package> HEAD", copy YOUR files of proto/cad/p1 over that copy, run your builds and checks there, and remove it afterwards with "git worktree remove --force"; say in your hand-over note that you did so.

`

const PKG = {
  cart: {
    name: 'cartridge',
    founder: 'no glass fibre near food; a replacement filter cartridge; dirty parts cleanable',
    defs: 'proto/docs/r4/R4_cartridge.md (the design: the part to model) and proto/docs/r4/R4_cartridge_use.md (making, changing, cleaning: read it for what the parts must allow)',
    review: 'proto/docs/r4/R4_cart_closing.md',
    mine: 'proto/cad/p1/lid_cartridge.py, lid_basket.py, lid_tools.py (all but the hub spanner function, which the joint engineer edits at the same time: keep your edits to that file small and re-read it right before each edit), params_r4_lid.py (block P["r4_lid"]), r4_checks_cart.py (new), review/r4_png/cart_*.png, proto/docs/r4/HANDOVER_cart.md',
    modules: 'lid_cartridge lid_basket lid_tools (neighbours to build for clearances: lid_hub_nut lid_glass)',
    extra: 'The cartridge is consumable: also export the replacement cartridge alone as one named assembly picture (exploded and assembled) for the founder\'s guide. If the definition changes a machined part (cap M-C01, basket M-K01, nut M-H02 faces), change only the faces it names. The nut M-H02 and hub M-H01 live in lid_hub_nut.py, which belongs to the joint engineer in this round: if the cartridge definition needs a change there, put it in your hand-over note under "for the joint engineer" and tell the lead in your final message.',
  },
  rim: {
    name: 'rim',
    founder: 'no visible bolt heads, especially around the rim; the exact bolts in the STEP',
    defs: 'proto/docs/r4/R4_rim.md (revision B, closed)',
    review: 'proto/docs/r4/R4_rim_closing.md',
    mine: 'proto/cad/p1/lid_rim.py, params_r4_rim.py (block P["r4_rim"]), r4_checks_rim.py (new), review/r4_png/rim_*.png, proto/docs/r4/HANDOVER_rim.md',
    modules: 'lid_rim lid_glass',
    extra: 'Views the founder will use: the rim from above (no screw, hole or mark on the top ring), from a low angle outside, from below with the pan silicone S1 shown and with S1 hidden (heads flush), and a section through a screw. Keep every size that holds the glass, the tube gland and the pan range; prove it with rows that compare the r3 and r4 solids in those regions (boolean difference volume 0 where nothing may change).',
  },
  joint: {
    name: 'twist-lock, fresh-air inlet and drum columns',
    founder: 'a rigid upper-lid twist-lock that will not break and is easy to undo; an intentional-looking fresh-air inlet; heat-set inserts instead of trapped nuts at the exhaust lip; no visible fasteners',
    defs: 'proto/docs/r4/R4_joint.md, and from proto/docs/r4/R4_head.md only its section on the heat-set inserts in the collar of the drum top (the collar is part of M-T01 in puck_top.py, which is yours; the head itself is another engineer\'s)',
    review: 'proto/docs/r4/R4_joint_closing.md',
    mine: 'proto/cad/p1/lid_hub_nut.py (the hub M-H01 and what the joint definition changes on it; leave the nut M-H02 alone unless a ruling says otherwise), puck_drum.py, puck_top.py, the hub spanner function in lid_tools.py (only that function; the cartridge engineer edits the rest of that file at the same time: small edits right after re-reading), params_r4_joint.py (block P["r4_joint"]), r4_checks_joint.py (new), review/r4_png/joint_*.png, proto/docs/r4/HANDOVER_joint.md',
    modules: 'lid_hub_nut puck_drum puck_top (neighbours: lid_glass lid_cartridge puck_fan puck_head)',
    extra: 'Do the hub first and commit it, then the drum top\'s columns and collar inserts, then the lower drum\'s lock features and foot, then the turn sweep: the drum turned from its entry position to locked in 1 degree steps with the overlap volume against the hub at every step (0 except where the definition says parts touch), and the same pressed down by the fitting travel. Views the founder will use: the upper lid seen from the side at glass level and at 20 and 45 degrees above it (what shows through the inlet gap), the lower lid alone from above (the hub\'s lock features: do they look like something that will break?), the upper lid alone from below, the exhaust seam looked into from outside at the column positions (nothing but smooth nylon), a section through a lug and a hook, and a section through a column with its insert, sleeve and screw.',
  },
  head: {
    name: 'head',
    founder: 'a smaller top button that feels good and cannot wobble or be pressed by accident; the LED light-up chamfer of the V2 design review; no visible bolt heads; a USB-C port that does not show the circuit board when the plug is out',
    defs: 'proto/docs/r4/R4_head.md (mechanics) and proto/docs/r4/R4_head_light_port.md (the light and the USB port), both closed',
    review: 'proto/docs/r4/R4_head_closing.md',
    mine: 'proto/cad/p1/puck_head.py, harness.py, params_r4_head.py (block P["r4_head"]), r4_checks_head.py (new), review/r4_png/head_*.png, proto/docs/r4/HANDOVER_head.md. The collar of the drum top (puck_top.py) is the joint engineer\'s and already carries the inserts for the head: build against it and report any mismatch; do not edit it',
    modules: 'puck_head harness boards (neighbours: puck_top puck_fan)',
    extra: 'Views the founder will use: the head from above on the cook\'s side (one black unit, the small recessed button, the chamfer ring), the same with the three lit segments shown in a light colour, from the side, from below (no fastener, the latch if there is one), the USB port with the cover open from straight on and from 30 degrees each side and above and below (nothing but black plastic and the socket\'s mouth: test it with rays or a picture at high resolution), sections through the button over the switch, through the chamfer ring over an LED and between two LEDs, through the closure, and through the port. Sweep the cap through its fitting move (down, then the turn if it turns) against the board and every part on it (the board\'s STEP is in boards.py): 0 overlap at every step.',
  },
  boards: {
    name: 'circuit boards in the model',
    founder: 'the PCB is not colour accurate; for PCBs make sure all the models are generated and if they do not have a model look at the drawing and make it',
    defs: 'brief 10.20 (there is no separate definition for this package)',
    review: 'none',
    mine: 'proto/cad/p1/boards.py, proto/cad/p1/board_models.py (new: the part bodies you draw), proto/cad/p1/r4_checks_boards.py (new), proto/pcb/for_cad/*_r4.step and notes (new files only: never change the released board files, the KiCad files or the fabrication outputs), review/r4_png/boards_*.png, proto/docs/r4/HANDOVER_boards.md, proto/docs/r4/R4_board_models.md (the table: every placed part of both boards, its package, body size, colour, the source of its 3D body). For this package you may also edit lib.py (to add an optional list of coloured sub-shapes to the Part record), export.py, part_style.py, renders_simple.py and step_readback.py, only as far as the assembly STEP and the pictures need to carry several colours inside one part; nobody else edits those files during your job. Keep every existing behaviour working (python3 export.py --only puck must still run)',
    modules: 'boards (neighbours: puck_head puck_fan puck_top harness)',
    extra: `What exists: proto/pcb/for_cad/P1_M-E01_head-board.step and P1_M-E02_fan-board.step were exported from the board program with a body for most parts and its default colours (green board); boards.py loads each as one lump and the assembly gives it one colour. The board program itself is not installed on this machine and must not be needed: work from the STEP files (read them with the XCAF reader so that each part keeps its name, position and colour: see step_readback.py), the placement files (proto/pcb/head_board/fab/*_cpl_jlc.csv, the same under fan_board), the bills of material (*_bom_jlc.csv), proto/pcb/head_board/reports/board_dump.json, and proto/pcb/SIMPLIFIED_BUILD.md (which parts are NOT placed in the simplified build: they must not be shown).
Do: (1) list every placed part of both boards and whether the STEP has a body for it at the right place and height; (2) for each part without a body, or with a wrong or placeholder body, draw one in CadQuery from the datasheet's package drawing (dimensions from the footprint name, the bill of material's part number and the datasheet values recorded in proto/research/R8_low_profile_board_parts.md and proto/pcb/*/DESIGN.md; name the source in the table; mark UNCONFIRMED where a dimension is an estimate); (3) true colours (brief 10.20): head board black solder mask with white print and gold pads, fan board green with its bare gold ring underneath, black chip bodies with silver or tinned leads, tan or brown ceramic capacitors, black resistors, the LEDs' white, yellow (amber) and clear-red lenses, the silver USB-C shell, the metal can of the radio module on its black carrier, white or natural connector housings (check each connector's real colour), grey or black inductors, the switch's silver frame and black button; pads as thin gold rectangles only where they are visible and cheap to draw (the LED ring, test pads, the bare ring): do not model every pad; (4) each board becomes one Part whose sub-shapes carry their own names and colours, exported into the assembly STEP as a small sub-assembly (board body, then each part by its reference, for example "U1 ESP32-C3-MINI-1"); the Part's overall shape, mass, position and envelope stay what the other modules and checks expect; (5) write P1_M-E01_head-board_r4.step and P1_M-E02_fan-board_r4.step with those names and colours and read them back (every solid valid, colours as written); (6) pictures of both boards, top and underside, and of the head with the cap removed. Heights matter: nothing may be taller than the outline notes state (the head has 2.7 mm above the board; the neck 4.5 mm above the fan board): add rows that compare every part's top with those limits.`,
  },
}

function modelPrompt(p) {
  return `YOUR JOB (name: M-${p.key} model): bring the CadQuery model of P1 to the r4 design of the work package "${p.name}".
The founder's notes this package answers: ${p.founder}.
The design: ${p.defs}. The definition was reviewed by three independent engineers and then closed: its closing note ${p.review} lists every finding and what was decided, and the definition's text already carries those decisions. The lead's rulings are in the brief (10.23 onward) and win where they differ from the definition.

Yours (you may edit only these): ${p.mine}.
Modules of this package: ${p.modules}.

Steps
1. Read the definition, its closing note and the rulings fully. Make "before" pictures of the r3 parts you will change.
2. Put the definition's parameter block (as corrected) into your params_r4 file; python3 params.py must pass.
3. Model part by part in the definition's order. After each part: its module builds, the part is one valid solid, the process rules hold; commit.
4. Write your r4_checks module (one row per check the definition lists, plus overlap rows against every neighbour and, for moving parts, the sweep). Run it until every row passes or is explained in your hand-over note with numbers.
5. STEP round trip of every part you changed or added: 0 FAILED.
6. "After" pictures and sections; look at each one; fix what looks wrong.
7. Write proto/docs/r4/HANDOVER_${p.key}.md: part by part what changed (r3 value to r4 value), parts new and deleted, masses, the check rows' result, the pictures, every place where the model differs from the definition and why, the exact changes needed in shared files (rows of checks.py, lid_checks.py or puck_checks.py that r4 changes on purpose and what they should become; names and colours for part_style.py; revision.py entries), and what is not done.
8. Append a dated block to proto/cad/p1/STATUS.md with echo (five lines at most).
${p.extra}
Aim to finish in about 50 minutes; a correct, verified part of the package is worth more than all of it unverified: if time runs short, finish and verify the parts in the definition's order and say exactly where you stopped.`
}

function checkPrompt(p) {
  return `YOUR JOB (name: V-${p.key} independent check): you are the independent engineer who checks the r4 model of the work package "${p.name}" before it is called done. You did not design it and you did not model it. The yardsticks: the founder's notes (${p.founder}), the rulings of brief 10.15 onward, and the definition (${p.defs}). The evidence: the exported files and what you measure and see yourself. Do not trust the modeller's hand-over note (proto/docs/r4/HANDOVER_${p.key}.md) or its check rows: test them.

Yours: proto/docs/r4/${p.key}_check.md and your scripts and pictures under proto/docs/r4/check/${p.key}/. You may NOT edit any model file, parameter file or document of the package: you report, another engineer corrects.

Do
1. Build the package's modules (${p.modules}); run "python3 review/r4_tools.py roundtrip ..." yourself: every part written to STEP, read back, every solid valid, body count and volume as the model's. Run the package's r4_checks module and read every row critically: does it measure what it says, on the real solids?
2. Measure with your own scripts: the smallest wall of every changed part (sections or offsets), every fit of the definition's fit table (smallest and largest clearance), overlap volumes against every neighbour in every state (for moving joints the whole movement in small steps), the flow areas the package touches, masses, the height. Recompute the strength figures from the real cross-sections in the solids (not from nominal numbers): stress with the load cases of brief 10.17 and 10.19 and the limits of 10.15.
3. Render and LOOK (review/r4_tools.picture; open every PNG): the views the founder will use on the STEP, from above, the sides, low angles and below, and sections. For each of the founder's notes this package answers: is it really fixed, as the founder would see it? Look for new faults: a fastener, insert or pocket that shows; a part that looks breakable; stray edges, steps, slivers, loose bodies, uneven gaps; text the wrong way round; anything that shows the circuit board; anything that cannot be cleaned.
4. Walk through assembly and use in the model: each part moved to its place along its direction in the stated order (overlap at each step), each screw reachable by its key along its axis, each heat-set insert reachable by a soldering iron along its axis before neighbouring parts are in, the cook's and the service steps.
5. Manufacture: process rules (fits.PROCESS; proto/research/R1_jlc_processes.md section 6; R9 for machined parts), undercuts and tool access on machined parts, trapped powder and thin fins on printed parts, tolerances at every fit.

Write proto/docs/r4/${p.key}_check.md: (1) a table "founder's note / ruling -> met, not met, partly -> evidence (picture, number)"; (2) findings numbered, each with class BLOCKER (does not work, breaks, or breaks a ruling) / MAJOR (must be fixed before ordering) / MINOR, the evidence and the fix you propose with numbers; (3) what you verified as correct, with the numbers; (4) your verdict: done / done after the listed corrections / not acceptable because ... . Keep it under 400 lines. Aim for about 30 minutes.`
}

function geoPrompt(p) {
  return `YOUR JOB (name: G-${p.key} geometry audit): audit the geometry of every part that the work package "${p.name}" changed or added in round r4, with the measuring tools the r3 audits used, so that the faults the founder saw in earlier revisions (cut-off features, loose bodies, slivers, knife edges, stray holes, text the wrong way round) cannot come back. Another engineer checks the design itself at the same time; you look at the solids only.

Yours: proto/docs/r4/${p.key}_geometry_audit.md and your scripts, numbers and pictures under proto/docs/r4/check/${p.key}_geo/. You may NOT edit any model file.

Tools: proto/cad/p1/review/geom_tools.py (analyse_solid: bodies, smallest wall and gap by rays, knife edges, sliver edges and faces, sharp inside corners; holes; section_png), review/lid_selfcheck.py and review/puck_selfcheck.py (how the r3 audits called them per part and the limits per process), review/audit_geometry.py and review/AUDIT_geometry.md (what the r3 audit found: the classes of fault to look for), review/r4_tools.py (STEP round trip, pictures). The package's modules: ${p.modules}. Which parts changed: proto/docs/r4/HANDOVER_${p.key}.md lists them (test that list against "git diff" of the modules: a part that changed without being listed is a finding).

Do, for every changed or new made part: valid, one body (or the stated number of loose pieces), the smallest wall and the smallest gap against the process rule (fits.PROCESS), knife edges, sliver faces and edges under 0.05 mm, sharp inside corners a cutter cannot make on machined parts, features that end in mid-air or are cut off by a neighbouring feature, holes that go nowhere, engraved or raised text (readable, the right way round from where it is read, stroke and depth within the process rule), and the STEP round trip (the solid as read back from its STEP file: valid, the same volume, the same number of faces within reason). For bought parts drawn in the package (fasteners, inserts): the solid is the catalogue's (proto/cad/p1/bought/fasteners.py) and sits where its hole is (axis and depth agree within 0.05 mm; a screw's thread reaches into its insert or tapped hole by the stated engagement and does not run out of its far end into another part). Make a close-up picture of every fault you report and look at it.

Write proto/docs/r4/${p.key}_geometry_audit.md: one table row per part (valid, bodies, smallest wall, smallest gap, knife edges, slivers, sharp corners, round trip) and the findings numbered with class BLOCKER (invalid solid, loose body, a wall under the process minimum on a loaded feature) / MAJOR / MINOR, each with the measured number, the place (r, angle, z) and the picture. Under 250 lines. Aim for about 25 minutes.`
}

function fixPrompt(p) {
  return `YOUR JOB (name: F-${p.key} corrections and documents): correct the r4 model of the work package "${p.name}" for every BLOCKER and MAJOR finding of the independent check proto/docs/r4/${p.key}_check.md and of the geometry audit proto/docs/r4/${p.key}_geometry_audit.md, and for the MINOR ones that take minutes; verify again; then bring the documents of the package's parts up to date. Where you think a finding is wrong, do not ignore it: show the measurement that proves it and say so in the hand-over note.

Yours (you may edit only these): ${p.mine}; and in this last step also: the rows and specs of your package's parts in proto/cad/p1/order.py, lid_drawings.py or puck_drawings.py (small edits right after re-reading the file), the section of your parts in proto/cad/p1/PARTS_LID.md or PARTS_PUCK.md, and a new section "Round r4: ${p.name}" at the top of the revision sections of proto/cad/p1/INTERFACES.md.
Modules of this package: ${p.modules}. The design: ${p.defs}; the modeller's note: proto/docs/r4/HANDOVER_${p.key}.md.

Steps
1. Read both reports' findings and the hand-over note. Correct the model finding by finding; after each: module builds, one valid solid, commit.
2. Re-run the package's r4_checks module (add a row for every finding you corrected, so that it cannot come back), the STEP round trip (0 FAILED) and the pictures of every view the check criticised; look at them.
3. Update proto/docs/r4/HANDOVER_${p.key}.md: a table "finding -> what was done -> evidence", and the final numbers (masses, clearances, flow areas, height).
4. Documents: the parts notes (what each part is, process, material, finish, critical sizes, how it is held, what was checked), the INTERFACES section (every interface to a neighbouring package with its numbers), the order-sheet rows (process, material, finish, the remarks the supplier needs, quantity) and the drawing specs of changed machined or sheet parts; run the drawing script for those parts only and look at one page of each.
5. Append a dated block to proto/cad/p1/STATUS.md with echo (five lines at most).
Aim to finish in about 40 minutes; corrections first, documents second.`
}

const flow = (args && args.flow) || 'none'
if (!PKG[flow]) throw new Error('pass args.flow = cart | rim | joint | head | boards')
const p = { key: flow, ...PKG[flow] }
const OPUS = { model: 'opus', effort: 'xhigh' }

const LEAD = (args && args.notes) ? `\n\nTHE LEAD'S NOTES FOR THIS JOB: ${args.notes}\n` : ''
const from = (args && args.from) || 'model'
const model = from === 'model' ? await agent(PRE + modelPrompt(p) + LEAD, { label: 'M-' + flow + ' model', phase: 'Model', ...OPUS }) : '(model stage already done)'
const [check, geo] = from === 'fix' ? ['(already written)', '(already written)'] : await parallel([
  () => agent(PRE + checkPrompt(p), flow === 'boards'
    ? { label: 'V-' + flow + ' check', phase: 'Check', ...OPUS }
    : { label: 'V-' + flow + ' independent check', phase: 'Check', ...OPUS }),
  () => agent(PRE + geoPrompt(p), { label: 'G-' + flow + ' geometry audit', phase: 'Check', ...OPUS }),
])
const fix = await agent(PRE + fixPrompt(p) + LEAD, { label: 'F-' + flow + ' corrections and documents', phase: 'Correct', ...OPUS })
return { package: flow, model, check, geo, fix }
