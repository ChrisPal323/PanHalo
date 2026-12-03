export const meta = {
  name: 'proto-final',
  description: 'P1 printed test version: three independent audits of the whole printed lid, the founder\'s texts for BUILD_PROTO.md, and their check',
  phases: [
    { title: 'Audit', detail: 'three engineers who designed nothing, each with one lens, on the released STL files and the whole lid', model: 'opus' },
    { title: 'Texts', detail: 'assembly steps, fit test text and differences table for BUILD_PROTO.md', model: 'opus' },
    { title: 'Text check', detail: 'BUILD_PROTO.md read as the founder will use it', model: 'opus' },
  ],
}

const REPO = '/home/user/PanHalo'

const COMMON = `You are an engineer on a hardware project: prototype P1, a glass pan lid with a battery fume extractor on top (a fan in a drum pulls cooking fumes through a filter cartridge; a twist-off upper lid sits on a hub in the glass). The repository is ${REPO} (git, branch main). The released design "r4" (CadQuery 2 model in proto/cad/p1) is drawn for machined aluminium and sintered nylon. THIS ROUND makes a printed test version: every custom part redrawn so that the founder can print it in PLA on his own FDM printer (bed 350 mm class, nozzle 0.4, layer 0.2, slicer supports OFF) and assemble a working lid first try, to test fit and function with fake smoke before he orders the real parts. He buys the bought parts (screws, brass inserts, ball plungers, motor, battery, cables, the two assembled circuit boards).

BINDING, read first: proto/docs/proto_print/DEFINITION.md (rules, packages, interfaces, what is left out) and proto/docs/proto_print/LEAD_NOTES.md (the lead's rulings; the latest stand: ruling 69 made the fan wheel's cup a plain bore, ruling 71 (the wheel's two screw seats back to r4's height) is ruled but not yet in the files: do not report it again, check the rest). The seven packages' hand-overs proto/docs/proto_print/HANDOVER_<hubnut|drum|top|head|rim|cart|tools>.md say what each printed part is; their independent checks are CHECK_<name>.md. The released files: build_proto/stl/ (numbered STL files in print position, designed supports included), build_proto/print_table.json (one row per file), the solids of every printed part in its ASSEMBLED position in proto/cad/p1/fdm/out/brep/, pictures in proto/cad/p1/fdm/out/png/, the whole-lid report proto/cad/p1/fdm/out/integrate_report.txt. Tools: proto/cad/p1/fdm/printcheck.py and slicecheck.py (read their docstrings), proto/cad/p1/lib.py (common_volume, min_distance), review/r4_tools.py (build of r4 modules, picture), bought/ and boards.py (bought parts as solids). Frame: z up, z 0 = the glass's outer surface at r 46, the pan's seat plane z -73, angles counter-clockwise from +x seen from above, +y the back (USB), -y the cook.

RULES OF WORK
- Work from proto/cad/p1. Every python run: bash -c "ulimit -v 4500000; timeout <seconds> python3 ..." ; one python job at a time; never run checks.py, export.py or a ray test.
- You change no model file and no released file. Scratch scripts go under proto/cad/p1/fdm/out/audit_<your lens>/.
- Small steps, each result written into your file as you go. Measure on the solids and the STL files; never copy a number from a hand-over as your own finding.
- Plain words, short sentences, numbers with units. Mark estimates "(est.)". Never claim a check you did not run. Never write AI model names or AI tool names into any project file. No web searches.
- Commit your own files when done (git add <your files only>; git commit; if git reports index.lock wait five seconds and try again; do not push). Log line at start and end:  echo "- $(date -u +%H:%M) <job name>: <what>" >> ${REPO}/proto/docs/proto_print/LOG.md
- Your final message is read by the lead engineer: the verdict in one sentence, the count of findings by severity, the five most important findings with part and number.`

const LENS = {
  print: {
    title: 'printing: will every file print as it lies, and do the designed supports come off',
    todo: `1. Run fdm/printcheck.py on EVERY file of build_proto/stl/ yourself (--json into your scratch folder): 0 FAILED? Read the rows of each file: where are the bridges, ledges and on-gap areas; is any of them a functional face (seat, sliding face, clamp land, ball track, thread flank, fit bore)?
2. Draw every file in print position from above and from below (renders_simple.draw on the STL loaded with cadquery or on the print solids rebuilt by the package module) and LOOK at each picture. For every designed support: stands on the bed or on a declared shelf; 0.2 gap under the face it carries everywhere; 0.3 clear in plan; one piece; a real way out by hand or flat pliers; fins that stand while printing (a 0.5 fin taller than 40 mm must be tied); nothing trapped inside a closed space; the removal sentence in print_table.json is true and enough.
3. First layer and warping: area on the bed against the part's height and footprint (a tall part on a small foot tips; a 300 mm ring lifts at its edge): is a brim asked for where needed? Sharp bed-face edges at fits chamfered 0.4?
4. Thin and small: walls under 0.9, pins under dia 3, slots under 0.4 that close, engraved text (does LOCK still read in 0.2 layers?), holes with a horizontal axis over dia 6 without a roof.
5. Slice three files of your choice with the worst rows in PrusaSlicer by fdm/slicecheck.py --keep and read the G-code's first layers of the risky zone (travel over air?): does the slicer's picture agree with printcheck?
6. Sum the print table: hours and grams for one lid; the three longest prints; is any single print over 30 hours?`,
  },
  fit: {
    title: 'fits and assembly: do the printed parts go together, in order, with fingers and the listed keys, and stay together',
    todo: `1. Read the whole-lid report (integrate_report.txt). Then measure yourself, with your own code on the solids in fdm/out/brep/ and the bought parts: every interface of definition section 3 (the master's face against the adapting part): gap against its class of 2.5; overlap 0 except declared crush ribs and fasteners in their holes.
2. Walk the assembly in the order of BUILD.md section 3 with the changes the hand-overs list ("Assembly: what the founder does differently"): for every step, are the parts and bought parts there, can the tool reach (hex key path free on the solids), does the screw have its length (stack, thread engaged, tip not bottoming, head seated), is the insert's hole right (dia, depth, wall), do wires and plugs pass their slots, does the pack fit its pocket, do the boards sit on their posts with their screws?
3. The paths across packages, in steps, on the solids: the nut onto the hub's thread with the dome between; the cartridge cap's ears into the nut's slots and turned; the basket on and off; the upper lid lowered onto the hub at the entry angle and turned to lock (drum, drum top, fan, head as one body against hub, nut, dome, cap chimney); the head cap onto the base and turned home; the top ring onto the seat ring over the dome. 0 overlap at every step; smallest distance and where.
4. The same paths with one side grown or shifted by 0.15 (a printer that prints a little fat): which fit goes first? Is that fit in the fit test (files M-X20a, b, c)?
5. Taking it apart again (the test is dry: everything must come apart): any part that cannot be got out once in? And the other way: any part that lies loose (nothing holds it against lifting in the air stream or rattling when the lid is shaken: grids, plugs, the pack, the nozzle ring, the frame)?
6. Fasteners: build the list of every bought fastener and insert the printed lid uses (number, where, quantity) from the hand-overs and the solids; compare with BUILD.md's buy lines 5a to 6c: missing, surplus, a size nobody buys.`,
  },
  pla: {
    title: 'PLA and function: will it hold, and does the printed lid still do what the test is for',
    todo: `1. Strength by hand formulas with the numbers measured on the solids (PLA: E 3300 MPa; 20 MPa in the layer plane, 8 MPa across layers; strain limits of definition 2.7), layer direction taken from each part's print position: the twist-lock lugs and feet (lift of 100 N on one lug; a 5 N m twist against one stop), the printed thread (clamp force from a firm hand on the nut), the nut's key posts and the spanner, the cap's ears, the basket's hold, the frame's tabs, the head cap's keys and lips, the latch's spring arm (strain at rest and pushed, creep), the button, the columns and screw bosses of the drum, every self-cut thread (strip torque against "head seated plus one eighth of a turn"), the fan wheel at 8000 rpm (hoop stress, blade root, the shroud's staked joint, balance by symmetry). EVERY press fit (crush ribs, spring tongues, bumps: the hand-overs and fdm/integrate.py's DECLARED lists name them): work out the push force by formula (does the rib crush, or does the wall round it have to stretch?) for the nominal print and for a print 0.15 tight, and say what the force goes through: a press that loads the motor's bearing, a circuit board, the battery pack or a thin printed wall is a finding.
2. Heat: the motor's loss (a few watts, est.) into the printed hat and drum top: say what temperature rise is plausible (est.) and whether the note "ten minutes at the highest speed" is enough; the charger chip and LEDs on the head board under a PLA cap.
3. Function: follow the air on the solids: basket slots, cartridge frame, chimney, wheel, exhaust seam, and the fresh-air path (inlet gap under the drum, under the deck, hub annulus). Measure the smallest section of each path on the printed parts and compare with r4 (r4 numbers: INTERFACES.md and PARTS_*.md): has a printed change (thicker wall, absorbed part, a support that cannot come out, a filled recess) narrowed a path by more than 5 %? With no filter in the cartridge the flow is higher than in the real unit: say so.
4. Function of the head: the button reaches the switch and clicks (travel, rest gap, tilt in its hole); light from the 18 LEDs reaches the window segments (white PLA: note); the USB plug comes out and the cable goes in; the release pinhole works; the board cannot short on anything (no metal in the printed lid except screws and inserts: check distances to bare pads).
5. What the test can and cannot tell the founder about the real unit: five to eight plain lines for BUILD_PROTO.md's section "What is different from the real unit".`,
  },
}

function auditPrompt(k) {
  const L = LENS[k]
  return `${COMMON}

YOUR JOB (job name: A-${k} audit): you designed nothing of this. Audit the WHOLE printed lid with one lens: ${L.title}. Assume mistakes are there. Write proto/docs/proto_print/AUDIT_${k}.md as you go.

DO
${L.todo}

WRITE the audit file: a table of findings (id A-${k}-n, severity BLOCKER = will not print, not assemble, or break in the hand / MAJOR = likely trouble for the founder / MINOR, part and package, what, evidence with numbers and file names, proposed correction), then "Verified and found right" with the numbers, then "Not checked". No finding without evidence; no padding. Aim to finish in 50 minutes. Last log line: "A-${k} audit: FINISHED".`
}

const TEXTS = `${COMMON}

YOUR JOB (job name: T-texts): write the three hand-written texts that the generator build_proto/make_build_proto_md.py pastes into BUILD_PROTO.md, the ONE file the founder uses for the printed test (read the generator: it shows where each text goes and what the tables already say). The founder is not an engineer. He asked for SIMPLE: short numbered steps, plain words, no clicking around. BUILD.md (repository top) is his file for the real unit: keep its wording and order wherever a step is the same, so that the two files read alike; "#5a" means buy line 5a in both.

WRITE
1. build_proto/assembly_steps.md: section headings ("### ...") and steps (each step ONE line starting with "+ ", numbered through by the generator; a line starting "- " is an unnumbered note). Start with a short "### Tools" list (only what this test needs), then "### After printing" (take the designed supports off: one step per part that has them, with the print table's removal sentence made plain; fit the brass inserts with the soldering iron: which part, how many, which size; PLA melts lower than nylon: iron at about 200 C, est.), then the build in BUILD.md's order: lower lid, upper lid, head, first fitting, using it. Base: BUILD.md section 3, changed by every hand-over's section "Assembly: what the founder does differently from BUILD.md" and by the audits' accepted findings (AUDIT_*.md, LEAD_NOTES.md). The printed version is DRY: no silicone, sealant, gasket, tape, thread glue, paint; no filter cartridge to make (the frame drops in empty). Each printed part is named as in the print table with its file number ("hub (file 04)"). Keep every check ("Check: ...") that still applies. The firmware is not written: the power-on steps say so, as BUILD.md does. End with "### Using it": cold tests only (PLA softens at 55 C; never on a hot pan), fake smoke, ten minutes at the highest speed at most, how to twist the upper lid off, how to open the head.
2. build_proto/fit_test.md: five to nine plain lines under the bold line "**Print file 00 first (about half an hour).**": what the pieces are, how each must feel, and what to change in the slicer if it does not (from HANDOVER_tools.md); then one line on the dome's test slice if the rim package made one.
3. build_proto/differences.md: one markdown table "| Part | What is different from the real unit |" with a row per printed part or group that differs (plain, one sentence each, from the parts' "differs" texts and the audits), and under it three to six lines "What this test tells you" and "What it cannot tell you" (no filter: more air than the real unit; PLA is not aluminium or nylon: stiffness and feel differ; the dome is not see-through; heat is not tested).

THEN run  python3 proto/cad/p1/fdm/release.py  only if build_proto/print_table.json is missing (else leave it), and  python3 build_proto/make_build_proto_md.py ; read the BUILD_PROTO.md it writes from top to bottom as the founder would and correct your three texts until it reads simply and nothing is missing: every printed file of the table is used in a step, every bought line of section 1 is used in a step, no step names a part or a bought line that is not in the tables. Commit build_proto/assembly_steps.md, fit_test.md, differences.md and BUILD_PROTO.md. Aim to finish in 50 minutes. Last log line: "T-texts: FINISHED".`

const TEXTUPDATE = `${COMMON}

YOUR JOB (job name: T-update): the three hand-written texts of BUILD_PROTO.md exist as a first draft (build_proto/assembly_steps.md, fit_test.md, differences.md; the generator build_proto/make_build_proto_md.py pastes them into BUILD_PROTO.md, the ONE file the founder uses for the printed test). They were written BEFORE the three audits and before the last corrections of the parts. Bring them up to date. The founder is not an engineer and asked for SIMPLE: short numbered steps, plain words, one thing a step. Keep the draft's wording and order wherever nothing changed.

READ FIRST: LEAD_NOTES.md rulings 61 to the end (the rulings after the audits are the changes to make), the three audits AUDIT_print.md, AUDIT_fit.md, AUDIT_pla.md (accepted findings: as the rulings say), the hand-overs' sections "Assembly: what the founder does differently" and "Follow-up" of all seven packages as they stand NOW, and build_proto/print_table.json (parts, file numbers, "remove" and "notes" of every part as released).

CHANGES TO MAKE (each one checked off in your final message)
1. One tightening rule everywhere (ruling 74): "until the head sits and the screw stops turning easily, then stop"; next day "if one has gone slack, until its head sits again, then stop". The words "one eighth of a turn" appear nowhere in the texts any more (the Tools list, the practice block steps, the rim, the fan board, the next-day step).
2. Heat (ruling 75): the "ten minutes at the highest speed" line goes; in its place the three sentences of ruling 75; charging "with the head's cap off"; after the first run the two wheel screws are checked once.
3. Wheel (rulings 69 and 71), battery (72), top grid (70), basket (62 and 84: the removal direction), button ("press the button in its middle", 76), a loose plunger plug may be left out (77), the three loose parts and BUILD.md's "does not rock" check not used (79).
4. Fit test (ruling 78): the new press-fit sample on the plate (read HANDOVER_tools.md's follow-up for what it is and how it must feel) gets its line. Under the sentence that names PrusaSlicer's setting add one line for other slicers: "Bambu Studio and OrcaSlicer: two boxes, 'X-Y contour compensation' = the same value and 'X-Y hole compensation' = the same value with the sign turned round; Cura: 'Horizontal expansion' = the same value."
5. After printing: every part that has supports, ears or a brim in the released table has its step with the piece count of the table and the removal sentence as the part's "remove" text now reads (the filter frame has bed ears and a brim now; the dome's and the slice's web is stiffer; the basket's pieces pull straight away from the flange).
6. "Using it": the fake smoke line starts with the founder's own fake smoke ("a fog machine or a smoke pen aimed into the cold, empty pan; or a lit incense stick lying in it, its glowing tip at least 5 cm below the lid").
7. The ball plunger step (three plungers into the drum's bosses) is hard to read: rewrite it as two or three short steps that a person can follow, from HANDOVER_drum.md (which side they go in from, which end has the slot, which key or screwdriver, how far).
8. differences.md: rows and the two lists brought up to date (wheel: centred by its two screws, hums more; three parts lie loose and may tick when the lid is shaken; charging with the cap off; no filter: more air).
THEN run  python3 build_proto/make_build_proto_md.py  (it fails loudly on a broken link or a missing file; build_proto/print_table.json is the released table: do not run the release), read BUILD_PROTO.md from top to bottom as the founder would, and correct until: every printed file of the table is used in a step, every buy line of section 1 is used in a step, no step names a part, file number or buy line that is not in the tables, and no sentence needs to be read twice. Commit build_proto/assembly_steps.md, fit_test.md, differences.md and BUILD_PROTO.md. Aim to finish in 40 minutes. Last log line: "T-update: FINISHED". Final message: the eight changes checked off, anything you could not settle, and what the lead must rule.`

const TEXTFIX = `${COMMON}

YOUR JOB (job name: T-fix): the independent check of BUILD_PROTO.md is done (proto/docs/proto_print/CHECK_build_proto.md: findings T-1 to T-16, each with a corrected sentence). The lead accepts them all. Work them into the three hand-written texts (build_proto/assembly_steps.md, fit_test.md, differences.md), with these rulings where the lead decided the wording (LEAD_NOTES.md rulings 90 to 92, read them):
- T-1: steps as the check proposes: the cap is turned to its stop with the lid upside down and kept there; the lock check ("does not turn back without being lifted first") comes after the lid is turned right way up, with one hand holding the cap at its stop while turning over.
- T-2: ruling 91: the next day only the 12 rim screws. After the first run the drum is opened for the two wheel screws (the four drum screws are seated again when it is closed). The head, light tray, fan board and motor screws: "the first time that part is opened for another reason; or if something rattles or feels loose".
- T-3: as the check proposes (grease first; else open the drum as in the wheel-screw step, pull the three plugs with a pick, back each plunger out a quarter turn, plugs back, close). The plungers are set for good BEFORE the drum is closed: say so at the setting steps ("this is the last time you can reach them without opening the drum").
- Plunger setting: ruling 90 (slot at the back end: set from above through the hole with the drum on the hub; slot at the ball end: lift the drum off, turn from below a quarter turn, put it back, feel again), with T-7 and T-8.
- T-9, T-10 (say "with the iron, about 200 C (est.); the M3 insert tip is fine"), T-11, T-12, T-13 (the plain word once, at first use), T-14, T-15 (use the socket's name exactly as BUILD.md writes it for the same step; if BUILD.md gives none, write "socket J5 (the six-pin socket)"), T-4.
- T-16: one line in "Before you start": "Motor (#1): with the ruler: the four screw holes in its base are 12 mm apart across the middle (centre to centre), the two in the face of its turning can 5 mm apart, and the can is no more than 27 mm across. If not, stop and report before you print files 19 and 20."
- T-5 and T-6 are the lead's (table hint and one line in the generator): not yours.
Keep everything else word for word. Then run  python3 build_proto/make_build_proto_md.py , read BUILD_PROTO.md once from top to bottom as the founder would (step numbers run through; every file and buy line still used; a step never refers to another step by a number that has moved: check each "step N" reference against the generated file), and commit build_proto/assembly_steps.md, fit_test.md, differences.md and BUILD_PROTO.md. Aim to finish in 25 minutes. Last log line: "T-fix: FINISHED". Final message: each finding T-1 to T-16 with "done" or what you did instead, and anything left for the lead.`

const TEXTCHECK = `${COMMON}

YOUR JOB (job name: T-check): you wrote nothing of it. Read BUILD_PROTO.md (repository top) exactly as the founder will use it: he prints the files, buys the parts and builds the lid from this one page. Find what will stop or mislead him. Write proto/docs/proto_print/CHECK_build_proto.md.

DO
1. By script: every link resolves to a file; the zip build_proto/P1_proto_stl.zip holds exactly the files of the print table; every printed file is named in at least one step; every buy line of section 1 is named in at least one step and no step names a buy line or part that is not in the tables; step numbers run through; quantities in the steps (screws, inserts) add up to no more than the bought packs.
2. By reading against the hand-overs (HANDOVER_*.md), the audits (AUDIT_*.md), LEAD_NOTES.md and the solids: is each step true for the PRINTED parts (screw size, how many, which hole, which way round, which key); is any step of BUILD.md kept that no longer applies (gaskets, sealant, cure times, the filter); is any step missing that the printed parts need (a support to take off, an insert, a part that must go in before another); are the checks and warnings there (PLA and heat, cold tests only, firmware not written, the fit test first, the dome's long print)?
3. Simplicity: sentences a person outside engineering reads once; no part number without its plain name; no step that does two unrelated things; the page is one page, not a manual.
WRITE the check file: findings table (id T-n, severity BLOCKER / MAJOR / MINOR, where (section, step), what, evidence, the corrected sentence), then what you verified. Aim to finish in 35 minutes. Last log line: "T-check: FINISHED". Final message: verdict, counts, the five most important findings.`

const SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string' },
    blockers: { type: 'integer' },
    majors: { type: 'integer' },
    minors: { type: 'integer' },
    top_findings: { type: 'array', items: { type: 'string' } },
  },
  required: ['verdict', 'blockers', 'majors', 'minors'],
}

const flow = (args && args.flow) || 'audit'
if (flow === 'audit') {
  phase('Audit')
  const lenses = (args && args.only) || ['print', 'fit', 'pla']
  const res = await parallel(lenses.map(k => () =>
    agent(auditPrompt(k), { label: `A-${k} audit`, phase: 'Audit', model: 'opus', effort: 'high', schema: SCHEMA })))
  const out = {}
  lenses.forEach((k, i) => { out[k] = res[i] })
  return out
}
if (flow === 'texts-only') {
  phase('Texts')
  const t = await agent(TEXTS, { label: 'T-texts', phase: 'Texts', model: 'opus', effort: 'high' })
  return { texts: t }
}
if (flow === 'texts-update') {
  phase('Texts')
  const t = await agent(TEXTUPDATE, { label: 'T-update', phase: 'Texts', model: 'opus', effort: 'high' })
  phase('Text check')
  const c = await agent(TEXTCHECK, { label: 'T-check', phase: 'Text check', model: 'opus', effort: 'high', schema: SCHEMA })
  return { texts: t, check: c }
}
if (flow === 'texts-fix') {
  phase('Texts')
  const t = await agent(TEXTFIX, { label: 'T-fix', phase: 'Texts', model: 'opus', effort: 'high' })
  return { texts: t }
}
if (flow === 'check-only') {
  phase('Text check')
  const c = await agent(TEXTCHECK, { label: 'T-check', phase: 'Text check', model: 'opus', effort: 'high', schema: SCHEMA })
  return { check: c }
}
if (flow === 'texts') {
  phase('Texts')
  const t = await agent(TEXTS, { label: 'T-texts', phase: 'Texts', model: 'opus', effort: 'high' })
  phase('Text check')
  const c = await agent(TEXTCHECK, { label: 'T-check', phase: 'Text check', model: 'opus', effort: 'high', schema: SCHEMA })
  return { texts: t, check: c }
}
return { error: 'unknown flow ' + flow }
