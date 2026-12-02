export const meta = {
  name: 'proto-print',
  description: 'P1 printed test version (FDM, PLA): redraw the packages of one side of the lid for printing, check each independently, correct it',
  phases: [
    { title: 'Model', detail: 'one engineer per package: printed parts, designed supports, STL files, check rows, hand-over', model: 'opus' },
    { title: 'Check', detail: 'an engineer who did not design the package tries to make it fail', model: 'opus' },
    { title: 'Correct', detail: 'findings corrected, package closed', model: 'opus' },
  ],
}

const REPO = '/home/user/PanHalo'

const COMMON = `You are an engineer on a hardware project: prototype P1, a glass pan lid with a battery fume extractor on top (a fan in a drum pulls cooking fumes through a filter cartridge; a twist-off upper lid sits on a hub in the glass). The repository is ${REPO} (git, branch main). The released design "r4" (CadQuery 2 model in proto/cad/p1) is drawn for machined aluminium and sintered nylon. THIS ROUND makes a printed test version: every custom part redrawn so that the founder can print it in PLA on his own FDM printer (bed 350 mm class, nozzle 0.4, layer 0.2, slicer supports OFF) and assemble a working lid first try. Other engineers work in the same working tree at the same time, each on another package.

BINDING, read first and in full: proto/docs/proto_print/DEFINITION.md (rules, packages, who is master at each interface, baseline for your package, what you deliver) and proto/docs/proto_print/LEAD_NOTES.md (read it again before each commit: the lead adds rulings). Then the docstrings of proto/cad/p1/fdm/tools.py and fdm/printcheck.py (the shared tools; do not edit them, fdm/slicecheck.py or the definition).

HOW THE MODEL WORKS: proto/cad/p1/lib.py (Part, ring, cylinder, box, sector, fuse_all, cut_all, common_volume, min_distance), assembly.py (module list; each r4 module has build(P) returning (parts, derived)), review/r4_tools.py (build(["module", ...]) gives the r4 parts of chosen modules; picture(), section_items()), bought/ (fasteners.py, hardware.py, motor.py, battery.py, connectors.py: the bought parts as solids), boards.py (the two circuit boards). Frame: z up, z 0 = the glass's outer surface at r 46, the pan's seat plane is z -73, angles counter-clockwise from +x seen from above, +y is the back (USB), -y is the cook. NOBODY EDITS THE r4 MODEL OR ITS PARAMETERS: your package module may call the r4 builders, override r4 parameters in its own process before building, and cut, add or replace geometry on the results.

RULES OF WORK
- Work from proto/cad/p1. Every python run: bash -c "ulimit -v 4500000; timeout <seconds> python3 ..." ; one python job at a time; never run checks.py, export.py, the whole assembly, a ray test or a whole-lid sweep.
- Small steps, each written down and tested before the next: do not think for long without writing. In the first ten minutes: read the binding files, build your r4 parts once, print their boxes, look at one picture each. Then ONE PART AT A TIME: (1) write five lines in your hand-over: print position, what hangs, what you change, which faces are functional; (2) model it; (3) run your package for that part with slicer=False until printcheck passes; (4) look at its picture (Read the PNG) and at a picture from below if it has supports; (5) add its check rows; (6) commit. Start with your simplest part so that the pipeline runs, then the hardest.
- Measure on the solids, never assume a number from a document: the r4 documents are background, the built r4 solids are the truth.
- Plain words, short sentences, numbers with units. Mark estimates "(est.)". Never claim a check you did not run. Never write AI model names or AI tool names into any project file. No web searches.
- Commit after each finished part: git add <your files only>; git commit -m "..."; do not push. Log line at start, at each commit and at the end:  echo "- $(date -u +%H:%M) <job name>: <what is done, what is next>" >> ${REPO}/proto/docs/proto_print/LOG.md  (include LOG.md in your commits).
- Your final message is read by the lead engineer, not by the founder: 150 to 250 words of facts (what was done with numbers, what was verified and how, what was NOT done or not checked, what the lead must rule on).`

const PK = {
  hubnut: {
    parts: 'M-H01 hub and M-H02 clamp nut',
    read: 'lid_hub_nut.py; params.py and params_r4_joint.py (hub and nut keys); PARTS_LID.md paragraphs "M-H01 hub", "M-H02 clamp nut", "G1, S7, G2, G6"; INTERFACES.md table "Round r4: twist-lock"; proto/docs/r4/HANDOVER_joint.md (sections on the hub); r4_checks_joint.py (its measuring helpers); pictures review/r4_png/joint_after_*.png and joint_fix_block_*.png; lid_tools.py (spanner and key, for what they hold on to)',
    special: `Your package is the centre of the lid and the master at four interfaces (definition section 3): keep the r4 faces there. Special points:
- The printed thread (definition 2.6). Write it as an importable function in your module, for example thread_ring(major_d, pitch, depth, flat, z0, z1, internal=False, radial_gap=0.0, lead_in=True) returning a solid, because the tools package builds a small test thread with it. A robust way in CadQuery: the plane cross-section of a single-start thread is one closed curve r(theta) = root radius + profile height at (theta / 360 x pitch); extrude it with a twist of 360 degrees per pitch (twistExtrude), or loft a stack of turned copies; check the result with isValid() and by slicing it. Prove the pair as 2.6 says (nut turned along the helix in 12 steps: overlap 0, nearest distance 0.2 or more) and state the engaged turns.
- Hub: the ball track, ramps, detent flanks, tongue tops, lug tops must be top faces. The lug undersides are the twist-lock's seat: fine designed support (fins at 1.5 pitch). State the lug's bending stress under a 100 N lift on one lug (PLA limits of 2.7) and the thread's shear.
- Nut: size the cartridge cap's bayonet for PLA (ears 6 to 8 mm wide instead of 2.0; entry legs to match; seat heights, angles, the 20 degree turn and the dip as r4) and WRITE THE EXACT NUMBERS of slots and ears into your hand-over under "For the cart package" (the cart engineer draws the ears from your text). Key posts stout enough for PLA: write their numbers under "For the tools package", with the hub's spanner seats.
- The lock: one M3 x 6 dog-point set screw (bought) cuts its thread in a dia 2.7 hole in a lump of the nut and enters one of the notches in the hub sleeve's end; check it on the solids.`,
  },
  drum: {
    parts: 'M-FW01 lower drum, M-F02 pilot sleeve, M-S01 column sleeves, M-F04 plunger plugs, M-F05 screw caps, M-F01 inlet guard',
    read: 'puck_drum.py; params_r4_joint.py; PARTS_PUCK.md blocks "M-FW01", "M-F04", "M-F05", "M-F02", "M-S01", "M-F01"; INTERFACES.md table "Round r4: twist-lock"; proto/docs/r4/HANDOVER_joint.md; r4_checks_joint.py (measuring helpers and the twist-lock sweep); pictures review/r4_png/joint_after_section_*.png; lid_hub_nut.py only for the hub solid (the r4 hub is your master: lugs 3.00 at z 5.3-8.3, register dia 72.50, tongues, ball track)',
    special: `The lower drum is the hardest part of your package: a deck with the twist-lock claws, feet, plunger bosses and catches under it and four column stubs on it. Compare the two print positions of the baseline on paper first (which faces become overhangs, how large the designed support is, how it comes out), choose, and write the choice into the hand-over before modelling. The feet's top faces are the twist-lock seat: they must be top faces or upright walls of the print, not supported faces.
- Twist-lock against the r4 hub (your master): every gap of the claw to the lug at least the "free" class at rest and through the whole path (lowered at 30 degrees, turned 30 to 0 in 1 degree steps: 0 overlap, smallest distance stated); the pilot bore dia 73.0 on the register dia 72.50; the three ball plungers (bought, bought/hardware.py) cut their thread in dia 3.6 holes: boss with three walls, state the ball's travel on the r4 track.
- Decide and write down for the top package ("For the top package"): the joint face, the four columns (sleeves absorbed or kept), screw passes, pockets for the screw heads, which screw (from BUILD.md's list) and how much thread it has in the drum top's insert.
- Pilot sleeve: absorb it into the drum if the drum then prints, else keep it with an FDM fit (no glue). Inlet guard: a printed perforated disc 0.6 thick (three layers) with webs of 0.9 or more, flat on the bed. Plugs and caps: crush ribs to the class of 2.5.`,
  },
  top: {
    parts: 'M-T01 drum top, M-T02 motor hat, M-FW02 fan wheel, M-FW03 hub cup, M-FW05 clamp ring',
    read: 'puck_top.py; puck_fan.py; params_r4_joint.py (neck, columns); PARTS_PUCK.md blocks for M-T01, M-T02, M-FW02, M-FW03, M-FW05; proto/docs/r4/HANDOVER_neck.md; bought/motor.py; INTERFACES.md rows "Drum halves", "Drum top to the fan wheel", "Drum top to the head", "Fan board on the hat"; proto/docs/proto_print/HANDOVER_drum.md section "For the top package" (the lower drum is your master at the joint; if that file is not finished yet, design to the r4 lower drum and say so)',
    special: `- Drum top: its outside (crown, neck, LOCK engraving) is what the founder sees and holds: it must be top layers, not a supported face. The baseline prints it right way up on its column ends with a designed support web under the skin. Mind the bed contact (four column ends are little): say what holds the part on the bed. M3 inserts (bought) in the four column ends and in the neck top's four holes as r4, hole sizes of 2.6.
- The neck top (z 37.0, r 35.2, insert holes at (+-16.0, +-26.5), wire slots) is the head package's master face: keep it as r4.
- Hat: the motor (bought/motor.py) is screwed to it with the bought M2 x 4 countersunk screws; the fan board's three M3 x 5 screws cut their thread in dia 2.7 holes; the hat presses into the drum top with crush ribs of the 2.5 class and a key. PLA softens at 55 C: keep air round the motor, add the note.
- Wheel: it spins at several thousand turns a minute. One printed piece (wheel with its hub) if a three-piece build is not sound in PLA; balance by symmetry; state the hoop stress at 8000 rpm (est.) and the clearance to the drum top and the lower drum (measure on the solids; r4 has 1.4). The shroud's free spans 10 mm or less (gussets at the blade tops) or a designed support that comes out between the blades.`,
  },
  head: {
    parts: 'M-G01 head base, M-G02 head cap, M-G03 button, M-G05 spreader plate, M-G06 light tray, M-G07 USB cover, M-G08 window segments, M-G09 latch bolt, M-S02 floor spacers',
    read: 'puck_head.py; params_r4_head.py; PARTS_PUCK.md head blocks; proto/docs/r4/HANDOVER_head.md and HANDOVER_small_parts.md; r4_checks_head.py (measuring helpers, the cap sweep: lowered at -12 degrees, turned home); boards.py and harness.py for the board, wires and pack; INTERFACES.md table "Round r4: head"; pictures review/r4_png/head_after_*.png, small_*.png',
    special: `- The head cap is what the founder looks at: print it top face down so that the seen top is the bed face; everything inside (pads, pockets, lips, window slots, USB opening) must then print without slicer supports: reshape or designed supports that come out.
- The cap's bayonet on the base (four keys, 20 degree cone, the 12 degree turn, the latch bolt, the release pinhole) must work in PLA: all gaps of the "free" class through the whole path (the cap lowered at -12 degrees and turned home in 1 degree steps against base, board, board parts, tray, pack: 0 overlap; smallest distances stated). The four centring lands: in PLA aim at 0.05 interference, and the cap must still turn home by hand.
- Latch: the bolt is pushed by a printed spring tongue in r4 (nylon). In PLA keep its strain within 2.7 (longer, thinner arm lying in the bed plane) or use a separate PLA spring; state strain at rest and when pushed in, and the force (est.).
- Button: rigid, floating, held under the plate, fitted from inside before the cap goes on; 0.3 in its hole; at rest 0.2 over the switch (bought board, boards.py); it must clear every board part when pressed 0.6. USB cover: a rigid push-in plug with a fingernail tab. No part may need TPU.
- Board, pack, wires, M2 inserts in the four posts, the M2 x 6 tray screws, the M3 x 8 base screws into the neck's inserts: as r4 (bought); the drum top's neck top is your master face.`,
  },
  rim: {
    parts: 'M-D01 dome (printed stand-in for the glass), M-D02 seat ring, M-D05 top ring',
    read: 'lid_rim.py; lid_glass.py; params_r4_rim.py; PARTS_LID.md paragraphs M-D01, M-D02, M-D05, "S1, S2, S2b, S3, BP-17", "G1, S7, G2, G6"; proto/docs/r4/HANDOVER_rim.md; r4_checks_rim.py; lid_hub_nut.py only for the r4 hub and nut solids and their gaskets (your masters at the dome hole); bought/soft.py',
    special: `- Seat ring (329 mm) and top ring (304 mm) are printed whole. Seat ring: underside down, flat to the seat plane z -73.0 (the pan seal's recess filled), the 12 screw heads sunk from below (counterbore, then the 90 degree countersink as a 45 degree roof). Top ring: seen face down, bosses up; each of the 12 bought M3 x 8 flat-head screws cuts its thread in a dia 2.7 hole in a boss: state the engaged length and the boss wall. The rings still go together as r4 (bosses into the bays, turned clockwise to the stop webs): gaps of the "free" class along that path.
- Also export the seat ring a second time, trimmed to dia 318 (file name ending _for-320-bed), for printers with a 320 mm deep bed.
- Dome: ONE piece, outside = the glass's outside (sphere R 172), 3.0 thick, printed convex up on a flat foot. Everything soft is gone: the dome's foot sits on the seat ring, is centred in the gland wall with the locating gap, and has 0.2 under the top ring; round the hole it carries the lands that replace the hub gasket (the hub's flange clamps on it), the nut gasket (the nut's cone clamps on it) and the collar band (the hole centres the nut's collar with the locating gap). Measure the r4 clamp stack on the r4 hub, nut and glass solids so that the hub sits at its r4 height. Its underside is flatter than 45 degrees inside about r 122: a designed support web under it (fins and tie rings standing on the bed, 0.2 under the dome, about 7.5 degrees apart or closer, one piece, pulls out downward) that leaves the hole's lands well carried (they are clamp faces: fins at 1.5 pitch there). State the web's volume and print time; keep it under about 100 cm3.
- State what holds each ring flat on the bed (PLA rings this large lift at the edge): a brim note if needed.`,
  },
  cart: {
    parts: 'M-C01 cartridge cap, M-C02 nozzle ring, M-K01 basket, M-C10 filter frame, M-C11 top grid',
    read: 'lid_cartridge.py; lid_basket.py; params_r4_lid.py; PARTS_LID.md block "Round r4: the replaceable filter cartridge" and paragraphs M-C01, M-C02, M-K01; proto/docs/r4/HANDOVER_cart.md; r4_checks_cart.py; proto/docs/proto_print/HANDOVER_hubnut.md section "For the cart package" (the nut sizes the bayonet slots AND your ears: draw the ears from it; the printed nut is in fdm/out/brep/M-H02_clamp-nut.brep)',
    special: `- The cap hangs on the nut by three ears in L-slots (lowered, pushed, turned 20 degrees, drops into the dip). Prove the path on the printed nut's solid in 1 degree steps (0 overlap, gaps of the "free" class), and the ears in PLA: shear and bending under a 20 N pull on the cap.
- No filter in the test: no pleat pack, carbon, mesh, lip, cord or pads. The frame still drops in and lifts out by its tabs (PLA strain within 2.7), the basket still goes on and comes off by hand: state how it is held without the cord (snap within the strain limits, or a twist / friction hold) and prove it.
- The basket's 116 slots: tops as 45 degree roofs if they would hang in your print position. The nozzle ring rests on rigid rests and keeps 0.3 to the dome (the printed dome's inside equals the glass's inside there; the dome is the rim package's).
- The chimney stays as r4 (the drum's pilot bore passes over it).`,
  },
  tools: {
    parts: 'M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test (new)',
    read: 'lid_tools.py (spanner, nut key); puck_drum.py practice_block(); proto/docs/proto_print/HANDOVER_hubnut.md sections "For the tools package" and the thread; fdm/pkg_hubnut.py (import its thread function; the printed hub and nut are in fdm/out/brep/)',
    special: `- Spanner and key in PLA, 5 to 6 mm thick, flat on the bed, shaped to the PRINTED hub and nut (gaps of the locating class); state the stress at a 3 N m twist.
- Practice block: holes for two M3 and two M2 inserts (sizes of 2.6), one M3 and one M2 self-cut hole, one dia 3.6 plunger hole.
- M-X20 fit test, the file the founder prints FIRST (about 30 minutes of printing, est.): a small bolt and ring with two turns of the hub/nut thread profile at about dia 30 (same pitch, depth, flank gap); a dia 20 pin with a dia 20.4 and a dia 20.6 hole (locating and free class); an M3 and an M2 insert hole; an M3 and an M2 self-cut hole; a 3.0 mm lug that slides into a 3.6 slot. Lay it out as two or three small pieces in ONE STL if they print side by side without touching, else separate files. Write, for the lead to paste, one plain sentence per feature on how it must feel ("the ring turns onto the bolt with two fingers and does not wobble by more than a hair") and what to change in the slicer if it does not (hole or outer-wall compensation by 0.05 to 0.1).`,
  },
}

function modelPrompt(k) {
  const p = PK[k]
  return `${COMMON}

YOUR JOB (job name: P-${k} model): package "${k}" of the printed test version: ${p.parts}. Your module is proto/cad/p1/fdm/pkg_${k}.py (you write it; give it a command-line filter such as  python3 fdm/pkg_${k}.py --only M-XXX [--fast]  where --fast means slicer=False). You may edit only: that module, files it writes under proto/cad/p1/fdm/out/, proto/docs/proto_print/HANDOVER_${k}.md, proto/docs/proto_print/LOG.md (append).

READ FOR YOUR PACKAGE (not the whole repository): ${p.read}.

YOUR PACKAGE IN PARTICULAR
${p.special}

DELIVER (definition section 6): the module ending with run_package("${k}", parts) and 0 FAILED in its report with the slicer on; your own check rows appended to fdm/out/${k}_report.txt by the same run (fits, motion paths in steps, PLA stress and strain: each row = id, what is measured, value, limit, ok); the pictures looked at; the hand-over with its four sections (per part: what differs and why, print position, supports and how they come off, fits with numbers; "Interfaces I changed"; "Assembly: what the founder does differently from BUILD.md" as numbered plain sentences; "Not checked / open for the lead") plus the "For the ... package" sections named above. Aim to finish in 70 minutes; if time runs short, finish and prove the parts you have and list what is left, rather than leaving every part half done. Your last log line must contain "P-${k} model: FINISHED".`
}

function checkPrompt(k) {
  const p = PK[k]
  return `${COMMON}

YOUR JOB (job name: P-${k} check): you did NOT design package "${k}" (${p.parts}). Another engineer has just finished it: proto/cad/p1/fdm/pkg_${k}.py, proto/docs/proto_print/HANDOVER_${k}.md, fdm/out/${k}_report.txt, fdm/out/${k}_parts.json, the STL files in fdm/out/stl/, the solids in fdm/out/brep/, the pictures in fdm/out/png/. Your task is to find what will go wrong when the founder prints these files with slicer supports off and puts the parts together, BEFORE he wastes filament. Assume the designer made mistakes. You change no model file: you write proto/docs/proto_print/CHECK_${k}.md (and scratch scripts under fdm/out/check_${k}/).

DO, in this order, writing each result into the check file as you go:
1. Run the package again from a clean start (bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_${k}.py"): does it reproduce 0 FAILED? Is every part of the package's list in the definition there (or stated as absorbed, with its reason)?
2. Printability, on the STL files themselves: run fdm/printcheck.py with --json and read the rows (every bridge, ledge and on-gap area: where is it, is it on a functional face?); draw each part in print position from above AND from below (review.r4_tools.picture or renders_simple.draw on the print solids) and LOOK at the pictures; for every designed support: does it stand on the bed, is the 0.2 gap there everywhere (not 0, not 0.4), is it 0.3 clear in plan, is it one piece, is there a way to get it out by hand without breaking the part, are fins thin enough to break yet standing (a 0.5 fin taller than 40 mm needs ties)? Thin walls under 0.9, pins under dia 3, text or engraving that will not print, first-layer area, parts that will tip or lift.
3. Fits, measured by YOUR OWN code on the solids in fdm/out/brep/ (not by the designer's functions): every fit in the hand-over's tables and any the designer forgot, against the classes of definition 2.5; overlaps of every pair in the package and with the r4 neighbours and bought parts (screws, inserts, plungers, motor, boards, pack as the package uses them) must be 0 except declared crush ribs; the master faces of definition section 3 unchanged against r4 (boolean difference in those zones) unless listed under "Interfaces I changed".
4. Motion: repeat the package's paths with your own stepping (thread, bayonets, twist-lock, cap, snaps) at finer steps; then at the unfavourable print sizes: grow one part's surfaces by 0.15 where you can (or shift it 0.15 in the worst direction) and see whether it still goes.
5. PLA: recompute stress and strain of every lug, ear, arm, snap, post, thread and screw boss by hand formulas against definition 2.7; screws: length against the stack, thread engaged, tip not bottoming, head seated; inserts: hole size, depth, wall round it.
6. The founder at the bench: walk through putting the package's parts together and taking them apart, in order, with fingers and the keys on BUILD.md's tool list. Anything he cannot reach, see, hold or that needs force he cannot judge?

WRITE the check file: a table of findings (id C-${k}-n, severity BLOCKER = will not print or not assemble or will break / MAJOR = likely trouble or wrong number in the hand-over / MINOR, part, what, evidence with numbers and file names, proposed correction), then "What I verified and found right" with the numbers, then "Not checked". Be exact and fair: no finding without evidence, no padding. Aim to finish in 45 minutes. Last log line: "P-${k} check: FINISHED". Your final message: the verdict in one sentence, the count of findings by severity, the three most important findings.`
}

function fixPrompt(k) {
  const p = PK[k]
  return `${COMMON}

YOUR JOB (job name: P-${k} correct): close package "${k}" (${p.parts}). It was modelled by one engineer (proto/cad/p1/fdm/pkg_${k}.py, proto/docs/proto_print/HANDOVER_${k}.md) and checked by another (proto/docs/proto_print/CHECK_${k}.md). Read the check file in full, then LEAD_NOTES.md (the lead may have ruled on open points). Correct every BLOCKER and MAJOR finding in the model, and every MINOR one that takes little; a finding you judge wrong: show why with a measurement. Then run the whole package with the slicer on to 0 FAILED, look at the pictures of every part you changed, and bring the hand-over up to date: numbers, pictures, and a table "finding -> what was done" at its end. The sections "For the ... package" and "Interfaces I changed" must be exact at the end: other engineers build on them. You may edit only: fdm/pkg_${k}.py, files it writes under fdm/out/, HANDOVER_${k}.md, LOG.md (append). Aim to finish in 45 minutes. Last log line: "P-${k} correct: FINISHED". Your final message: what was corrected (numbers), what was left and why, what the lead must rule on.`
}

const CHECK_SCHEMA = {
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

async function run(k) {
  const model = await agent(modelPrompt(k), { label: `P-${k} model`, phase: 'Model', model: 'opus', effort: 'high' })
  const check = await agent(checkPrompt(k), { label: `P-${k} check`, phase: 'Check', model: 'opus', effort: 'high', schema: CHECK_SCHEMA })
  let fix = null
  if (!check || (check.blockers + check.majors + check.minors) > 0) {
    fix = await agent(fixPrompt(k), { label: `P-${k} correct`, phase: 'Correct', model: 'opus', effort: 'high' })
  }
  log(`package ${k}: closed (${check ? check.blockers + ' blockers, ' + check.majors + ' major, ' + check.minors + ' minor' : 'check gave no result'})`)
  return { package: k, model, check, fix }
}

const flow = (args && args.flow) || 'A'
const only = args && args.only
if (only) {
  return { result: await run(only) }
}
if (flow === 'A') {
  const hubP = run('hubnut')
  const rimP = run('rim')
  const hub = await hubP
  const cartP = run('cart')
  const toolsP = run('tools')
  return { hubnut: hub, rim: await rimP, cart: await cartP, tools: await toolsP }
} else {
  const drumP = run('drum')
  const headP = run('head')
  const drum = await drumP
  const topP = run('top')
  return { drum, head: await headP, top: await topP }
}
