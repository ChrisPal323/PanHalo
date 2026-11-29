export const meta = {
  name: 'panhalo-p1-cad-r2',
  description: 'Prototype P1 mechanical build, revision 2 (low profile, glass dome): CAD package with every made and bought part, DFM for JLC processes, assembly checks, drawings, order sheets, pictures; two independent reviews and a correction pass',
  phases: [
    { title: 'Skeleton', detail: 'CAD package, parameters, interfaces, bought-part models' },
    { title: 'Parts', detail: 'lower lid and puck in parallel', model: 'opus' },
    { title: 'Integrate', detail: 'assembly, checks, exports, drawings, order sheets, pictures', model: 'opus' },
    { title: 'Review', detail: 'two independent reviewers: manufacture and fit; assembly, wiring, air and heat', model: 'opus' },
    { title: 'Correct', detail: 'apply the findings, re-run every check, re-export' },
  ],
}

const QUALITY = `WORK QUALITY: you are running on a model chosen so this job can be done thoroughly. Any remark you may see about saving budget applies to the coordinating session only. It does NOT mean you should shorten, skip or economise your own work. Do the whole job, and verify your own results before you report them. The founder will order these parts with long lead times and needs them to fit and work the first time: an unchecked dimension is a failed order.
RULES: never write AI model names into files. SI units (pan sizes in inches). Mark every estimate and every unconfirmed fact. Write for the founder (a mechanical-engineering student): plain words first. Work only under /home/user/panhalo/proto/ (read anything under /home/user/panhalo). THIS MACHINE HAS RESTARTED WITHOUT WARNING DURING LONG JOBS: keep /home/user/panhalo/proto/cad/p1/STATUS.md current, save to disk early and often; if your output files already exist when you start, read them and continue instead of starting again. Keep CPU and memory use modest (other jobs run beside you): CAD pictures at modest quality.`

const BRIEF = `READ FIRST, IN FULL:
- /home/user/panhalo/proto/PROTO_BRIEF.md (binding). Section 10 is the newest ruling and wins; inside it, part 10.7 wins over 10.2 to 10.5. The prototype must be no taller than 133.0 mm from the pan-rim seat plane to the top of the grip head, with a target of 128.
- /home/user/panhalo/proto/docs/P1_architecture_r2.md: **the design definition of the fan drum, motor, neck, head and boards** (recomputed by two independent checkers; its last section records what they changed), with its check script P1_r2_checks.py and figures in /home/user/panhalo/proto/docs/fig/.
- /home/user/panhalo/proto/docs/P1_r2_lid_group.md: **the design definition of the lower lid** (glass dome, edge clamp and pan seal, hub, clamp nut, cartridge, basket), with P1_r2_lid_checks.py and the glass dome's request for quotes P1_glass_dome_RFQ.md.
  These two documents are what you model. Where they leave a choice they say so; where they do not, do not make one. If you find one wrong, or the two disagreeing at their interface, write it at the top of /home/user/panhalo/proto/cad/p1/INTERFACES.md under "Conflicts found", build the corrected thing, and report it.
- /home/user/panhalo/proto/research/R1_jlc_processes.md (JLC processes; its section 6 holds the design rules by process), R2_bought_parts.md with bought_parts.csv, R4_dome_sources.md (glass tolerances), R5_hot_filter_and_fan.md, R6_flat_motor.md (the motor's dimensions and their spread), R7_flat_battery.md (the packs), R8_low_profile_board_parts.md with R8_parts.csv (connector and part sizes).
- The reviewed production model this prototype derives from: /home/user/panhalo/cad/panhalo_v4.py, /home/user/panhalo/cad/PARAMS_v4.md, /home/user/panhalo/cad/out_v4/checks.txt (flow areas to keep). Tool: CadQuery 2.8 (python3; see how panhalo_v4.py builds, checks interference, sweeps removals and exports).
- The first revision of this CAD package, kept for reuse: /home/user/panhalo/proto/cad/p1_r1/ (lib.py, fits.py, checks.py, assembly.py, export.py, sketches.py: working scaffolding; lid_basket.py: the machined basket, still valid in shape; the rest was built for a withdrawn design).
- The boards: /home/user/panhalo/proto/pcb/for_cad/ will hold each board's STEP model and outline note when the board job (running beside you) releases them, and /home/user/panhalo/proto/pcb/board_interfaces.md any difference its designers found. Until a board's files are there, model it as the envelope the design definition gives (outline, thickness, the tallest parts with their positions, connectors with their wire directions).`

const PKG = `THE CAD PACKAGE lives in /home/user/panhalo/proto/cad/p1/: params.py (the single source of every dimension, each with a comment naming its source in the two design definitions or the research), fits.py (allowances by JLC process), bought/ (models of bought parts at their real dimensions, worst case where the research gives a spread), one module per group of made parts, assembly.py, checks.py, export.py; outputs in /home/user/panhalo/proto/cad/p1/out/ (STEP per part and of the whole assembly, masses, check reports), drawings in /home/user/panhalo/proto/cad/p1/drawings/, order sheets in /home/user/panhalo/proto/cad/p1/order/, pictures in /home/user/panhalo/proto/cad/p1/renders/. Interfaces between the groups and to the boards are written down in /home/user/panhalo/proto/cad/p1/INTERFACES.md; a change to an interface is made there first.`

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
          part_or_place: { type: 'string' },
          what: { type: 'string' },
          evidence: { type: 'string' },
          fix: { type: 'string' },
        },
        required: ['severity', 'part_or_place', 'what', 'evidence', 'fix'],
      },
    },
    checked_and_right: { type: 'array', items: { type: 'string' } },
  },
  required: ['summary', 'report_file', 'findings', 'checked_and_right'],
}

async function run(prompt, opts) {
  const o = { model: 'opus', effort: 'xhigh', ...opts }
  const r = await agent(prompt, o)
  if (r) return r
  log(`retrying ${opts.label}`)
  return await agent(prompt, { ...o, label: opts.label + ':retry' })
}

const pick = r => r && { key_results: r.key_results, changes: r.changes_to_design_definition, open_items: r.open_items, issues: r.issues_for_lead }

const skeletonPrompt = `${BRIEF}

${PKG}

YOUR JOB (CAD skeleton): set up the package so that two engineers can then build the two halves of the model in parallel without meeting each other.
1. Start the package from the first revision's scaffolding (copy lib.py, fits.py, checks.py, assembly.py, export.py and sketches.py from /home/user/panhalo/proto/cad/p1_r1/ and bring them up to date; do not copy its params or its part modules except lid_basket.py).
2. params.py: every dimension of P1 from the two design definitions, in their frame (r, z in mm; z = 0 at the dome's top surface at the hole edge; the pans sit on z -73.0). Each value carries a comment with its source (document and section). Where the two documents give the same interface dimension, assert that they agree; list every disagreement in INTERFACES.md under "Conflicts found" with the value you took and why.
3. INTERFACES.md: every interface between the lower lid (dome, edge clamp and seal, hub, clamp nut, cartridge, basket) and the puck (lower drum, drum top, hat, motor, wheel, neck, head), and between the mechanics and the four boards: board outlines, thickness, mounting, connector positions with wire directions and plug envelopes, keep-out volumes, cable and wire paths with lengths, the USB-C opening, the button, the light ring, the sensor boards' seats, the service strut's passage. The board designers work in parallel from the same design definition: do not move a board interface; if one cannot work, say so at the top of the file.
4. bought/: a model of every bought part that occupies space, at its researched dimensions with the tolerance or spread noted and the worst case modelled: the motor (first choice and second source from R6, with base, bell, shaft stub, lead exit and leads), the two battery packs of R7 with their leads and plug, the push-in terminals and sockets of R8 with a plugged cable bent to its smallest radius, the thermostat, magnets, the screws, nuts, spacers and shims of the screw family, the spring element, O-rings, the carbon block, the pleat pack, the silicone ring and gaskets as cut, the mesh, the ready-made cables. Each model's source line is in its docstring.
5. fits.py and the scaffolding: allowances by process from R1 section 6, the fastener library (clearance holes, captive-nut pockets, threads cut in aluminium, countersinks), and assembly.py, checks.py (interference between every pair, assembly and removal sweeps, minimum wall and hole by process, flow areas against CAD V4, mass, the height from the seat plane to the head top against 133.0 and 128) and export.py working on at least one real part of each group, so that the two halves only add parts.
6. A height and mass budget from params alone (before any part is modelled), written at the top of /home/user/panhalo/proto/cad/p1/DESIGN_NOTES.md: layer by layer from the seat plane to the head top, nominal and worst case.

RETURN: summary; files_written; key_results (the height budget nominal and worst case, the mass budget, the number of made and bought parts, every conflict found between the two design definitions); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

const PART_RULES = `For each part: follow the design rules of its JLC process (R1 section 6) and the fits of fits.py; keep the CAD V4 air path wherever the design definitions say so (compare with cad/out_v4/checks.txt and report each area); make it assemble in the design definition's order with a hex key (and the spanner it names); captive nuts or threads cut in aluminium; plug-in connections; no soldering; no glue unless the design definition names it; nothing that can be assembled the wrong way round (key it). Break every outside edge the hand or a pan can touch; the look matters (the founder wants the model pristine: clean splits, even gaps, no stray features). Add each part to assembly.py and run checks.py after each.`

const lidPrompt = `${BRIEF}

${PKG} The skeleton is done: read DESIGN_NOTES.md, INTERFACES.md, params.py, fits.py and the scaffolding before anything else, and build on them. Its author reports: SKELETON_REPORT

YOUR JOB (lower lid): model every made part of the lower lid to a state that can be ordered, with the bought parts in place, exactly as /home/user/panhalo/proto/docs/P1_r2_lid_group.md defines them:
- the tempered glass dome (as a model at nominal, and the checks at the ends of the factory's tolerances the definition lists: thickness, height, diameter, hole position);
- the edge clamp and the pan seal: every ring, the silicone ring and gaskets as cut, screws and spacers;
- the hub and the clamp nut with its thread, wrench features and hard stop; the spanner if the definition has one;
- the cartridge: top cap with the nozzle lip and 12 ribs, frame, chimney, the pleat pack and carbon plug as bought or folded parts, the magnets, the spring element, the bayonet ears, the seals;
- the machined aluminium basket with its slotted cone, drip dish, mesh sleeve and retainer, and its hold on the cap;
- the tools that are part of the JLC order: the pleating press, the cutting guides for the pleat disc, the silicone ring, the gaskets and the mesh.
${PART_RULES} Put a short note per part in /home/user/panhalo/proto/cad/p1/PARTS_LID.md: what it is, process and material, critical dimensions and their tolerances, how it is held, what was checked.

RETURN: summary; files_written; key_results (per part: mass, the critical fits, the flow areas against V4; the nozzle gap and the seat plane at each end of the glass tolerances); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

const puckPrompt = `${BRIEF}

${PKG} The skeleton is done: read DESIGN_NOTES.md, INTERFACES.md, params.py, fits.py and the scaffolding before anything else, and build on them. Its author reports: SKELETON_REPORT

YOUR JOB (puck): model every made part of the power puck to a state that can be ordered, with the bought parts and the four boards in place, exactly as /home/user/panhalo/proto/docs/P1_architecture_r2.md defines them:
- the lower drum with its deck, the fresh-air gap at its foot, the bellmouth, the inlet guard, the seat of the Hall-and-intake board, and its attachment to the hub;
- the drum top with the seam aimed 30 degrees up, its sharp lower lip, the struts and the widened service strut with its passage, the seat of the exhaust probe board, the joint to the lower drum;
- the aluminium hat with the motor, its shims and screws, the thermostat, the fan board on its pad;
- the hub cup and the two printed wheels (the V2 wheel and the tuning variant) with their balance ring and marks; show the wheel going on and coming off;
- the neck (or neck-and-head-shell if the definition makes them one part) with the wire paths and the heat shield;
- the grip head: shell and floor with the foil and pad, the pocket for both packs with its spacers, the head board on its posts, the wire slots, the USB-C opening, the button cap with its travel and stops, the light ring and how it is held and lit, the top ring and cap, the screws that open it.
${PART_RULES} Every connector reachable at the step that plugs it; every wire and cable modelled as a path with its length and bend radius, slack included. Keep the head as low and as small across as the parts allow inside the definition's limits, and report the height reached. Put a short note per part in /home/user/panhalo/proto/cad/p1/PARTS_PUCK.md: what it is, process and material, critical dimensions and tolerances, how it is held, what was checked.

RETURN: summary; files_written; key_results (head-top height nominal and worst case, head and neck sizes, seam area, areas along the exhaust and fresh-air paths, every clearance round the motor, wheel and hat with the tolerance case, masses); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`

phase('Skeleton')
const skel = await run(skeletonPrompt, { label: 'cad:skeleton', phase: 'Skeleton', schema: RESULT_SCHEMA , model: undefined, effort: undefined })
log(`skeleton: ${skel ? 'done' : 'FAILED'}`)
const skelText = JSON.stringify(pick(skel) || { failed: true }).slice(0, 12000)

phase('Parts')
const [lid, puck] = await parallel([
  () => run(lidPrompt.replace('SKELETON_REPORT', skelText), { label: 'cad:lid', phase: 'Parts', schema: RESULT_SCHEMA }),
  () => run(puckPrompt.replace('SKELETON_REPORT', skelText), { label: 'cad:puck', phase: 'Parts', schema: RESULT_SCHEMA , model: undefined, effort: undefined }),
])
log(`parts: lid ${lid ? 'done' : 'FAILED'}, puck ${puck ? 'done' : 'FAILED'}`)

phase('Integrate')
const integratePrompt = `${BRIEF}

${PKG} The skeleton, the lower lid and the puck are done. Their authors report: ${JSON.stringify({ skeleton: pick(skel), lid: pick(lid), puck: pick(puck) }).slice(0, 40000)}

YOUR JOB (integration): make the whole model one checked, order-ready package.
1. Build the complete assembly on the 12 in pan (and check the 10, 11 and 12.5 in pans on the seat). Swap in the real board models from /home/user/panhalo/proto/pcb/for_cad/ where they exist (read /home/user/panhalo/proto/pcb/board_interfaces.md first); where a board is not released yet, keep its envelope and say so plainly in the report.
2. Run and extend checks.py until it is clean, and write /home/user/panhalo/proto/cad/p1/out/CHECK_REPORT.md: interference between every pair of parts; the assembly sweeps in the design definition's order (every part can reach its place; every screw has tool access; every plug can be plugged; every wire has its length); removal sweeps for what the user takes apart (puck off the hub, cartridge and basket out, basket off the cartridge, head opened); clearances under 1 mm listed with the reason each is safe; minimum wall, hole, slot and gap of every part against its process's rules; fit allowances at both ends of each process's tolerance and of the glass's and the motor's spreads for the critical gaps (the 2.0 mm nozzle, the seam, the wheel's clearances, the bayonets, the basket's hold, the board mounts, the battery pocket, the button); flow areas along both air paths against CAD V4; mass by part and in total against 1,300 g (with 3.0, 3.2 and 4.0 mm glass); **the height from the seat plane to the head top, nominal and worst case, against the 133.0 limit and the 128 target.**
3. Exports in out/: one STEP per made part named by its part number, the whole assembly as one STEP with named parts (made, bought and boards), and the bought parts as STEP for reference.
4. drawings/: for every machined and sheet-metal part a dimensioned drawing (PDF or SVG) with the critical dimensions, tolerances, threads, finishes and the datum scheme, as JLCCNC wants beside an order; DXF for the laser-cut sheet parts; the glass dome's drawing as the lower-lid definition's request for quotes gives it (regenerate it from params so that it cannot disagree with the model).
5. order/: P1_JLC_order_sheet.md and .csv: for every made part its part number, file name, JLC service (3D printing, CNC machining, sheet metal), exact process and material names as JLC lists them, colour and finish, quantity (with spares where the definitions say), tolerance notes to paste into the order, an estimated price, and what to check in JLC's own preview before paying. Put the gates first (measure the motors and packs; the glass dome enquiry). A second sheet for everything bought elsewhere (motor, packs, glass, silicone sheet, filter media, carbon, sealant, screws, cables, thermostat, magnets, spring element, tape, pad and foil) with seller, link, quantity and price from the research.
6. Pictures in renders/ at modest quality: the assembled lid on a pan from the front and from three-quarters above, a side view with the height dimensioned against the reviewed design's outline (/home/user/panhalo/cad/out_v4 has the V4 model: show the two silhouettes at the same scale), a labelled cut-through, an exploded view, and one picture per sub-assembly as the assembly guide will need (look at how /home/user/panhalo/cad/make_renders_v4.py does it). Look at each picture and fix what misleads.
7. /home/user/panhalo/proto/cad/p1/README.md: how to rebuild everything with one command and where each output is.

RETURN: summary; files_written; key_results (check results, total mass, head-top height nominal and worst case, the flow areas that differ from V4, which boards are real models and which are envelopes); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`
const integ = await run(integratePrompt, { label: 'cad:integrate', phase: 'Integrate', schema: RESULT_SCHEMA })
log(`integration: ${integ ? 'done' : 'FAILED'}`)

phase('Review')
const REVIEW_COMMON = `${BRIEF}

${PKG} The model is built and integrated. Its integrator reports: ${JSON.stringify(integ ? { summary: integ.summary, ...pick(integ) } : { failed: true }).slice(0, 20000)}

You are an independent reviewer before the founder orders. You built none of this. Assume something is wrong and find it. Measure on the exported STEP files and recompute by hand or with your own script; do not trust the package's own checks. Do not edit the package: write your report and return your findings; a correction pass follows. For every finding give the severity (blocker: a part cannot be made, put in or work; major: likely trouble or a rule of the brief broken; minor), the part or place, what is wrong, your evidence (your number against theirs, or the source line), and the fix you propose. Also list what you checked and found right.`

const reviewAPrompt = `${REVIEW_COMMON}

YOUR SCOPE: manufacture, bought parts and fit.
1. Re-derive the dimensions of every bought part that a made part depends on from the research (R6 motor: both motors; R7 packs; R8 terminals, sockets and plugs; thermostat; magnets; spring element; O-rings; carbon block; glass tolerances from R4) and compare with the models in bought/.
2. Go through every made part against R1 section 6 for its process with your own measurements on its STEP file: minimum wall, hole, slot, gap, unsupported span, sharp internal corners for machining, tool reach and tool radius, undercuts, thread forms and reliefs, size against the machine envelope, flat patterns of sheet parts; whether the drawing carries every dimension and tolerance the fit needs; whether the order sheet names a process and material JLC really lists.
3. Tolerance stacks, by hand, at both ends of each process's tolerance and of the glass's and the motor's spreads: the 2.0 mm nozzle; the pan seat plane on each pan size; the clamp nut's travel; the cartridge's ears in the hub slots and its spring travel; the basket's hold; the puck's attachment to the hub; the wheel against the bellmouth, deck, skin and guard (axial and radial, with the shims); the shaft tip against the guard; the seam's width; the boards on their mounts with their connectors in their openings; both battery packs in the pocket with room to swell; the button's travel and stops; the light ring.
4. The height: from the seat plane to the head top, layer by layer, nominal and worst case, against 133.0 and 128.
5. Mass by part against the definitions' estimates; total with 3.0, 3.2 and 4.0 mm glass.
Report: /home/user/panhalo/proto/cad/p1/review/REVIEW_A_manufacture_fit.md (your script beside it).

RETURN: summary; report_file; findings; checked_and_right.

${QUALITY}`

const reviewBPrompt = `${REVIEW_COMMON}

YOUR SCOPE: assembly, wiring, air and heat.
1. Walk the assembly order of the two design definitions step by step in the model: at each step, can the part reach its place, can the named tool reach the screw (draw the tool), can a hand reach the plug, is the wire long enough with its slack stowed, is the step reversible, can it be done wrong (a part turned, a plug swapped, a pack reversed) and what stops that. Then the user's actions: lifting the lid by the head (the load path, with the screws and nylon at 130 C), taking the puck off, taking the cartridge and basket out with greasy hands, washing, opening the head, charging, pressing the button.
2. Every wire and cable in the model against the boards' connector positions (/home/user/panhalo/proto/pcb/for_cad/ and the design definition): which plug goes where, the pin-1 side, the wire's exit direction, the passage through the service strut with the plug that must pass it, bend radii, the push-in terminals' wire entry and the room for a finger or a tool to press their buttons.
3. The air path, measured on the model: every area from the fresh-air gap to the nozzle and from the basket's slots to the seam, against CAD V4's checks.txt and the definitions' tables; anything under 13 cm2 on the fume path or under 9 cm2 on the fresh-air path that is not the nozzle is a finding; steps, pockets and edges in the stream that V4 did not have; leaks between the fume side and the clean side (every joint: what closes it).
4. Heat: each part's material against the temperature the definitions and the gas study (/home/user/panhalo/analysis/cfd/gas/, /home/user/panhalo/proto/docs/P1_gas_thermal.md if present) give at its place, on induction and at the firmware's stop limits; expansion of the long fits when hot (aluminium against glass at the hub and nut, nylon against aluminium at the hat, the cartridge in the hub); what the hat's heat does to the nylon round it; the pocket's insulation as modelled.
5. Safety of the build: sharp edges, pinch points, the wheel's guard with the cartridge out (can a finger reach the wheel through any opening), the pack's protection from screws and edges, strain relief of its leads.
Report: /home/user/panhalo/proto/cad/p1/review/REVIEW_B_assembly_air_heat.md (your script beside it).

RETURN: summary; report_file; findings; checked_and_right.

${QUALITY}`

const reviews = (await parallel([
  () => run(reviewAPrompt, { label: 'cad:review A manufacture+fit', phase: 'Review', schema: FINDINGS_SCHEMA , model: undefined, effort: undefined }),
  () => run(reviewBPrompt, { label: 'cad:review B assembly+air+heat', phase: 'Review', schema: FINDINGS_SCHEMA }),
])).filter(Boolean)
log(`reviews: ${reviews.length} reports, ${reviews.reduce((n, r) => n + r.findings.length, 0)} findings`)

phase('Correct')
const correctPrompt = `${BRIEF}

${PKG} The model was built, integrated and then examined by two independent reviewers who did not edit it. Their reports are in /home/user/panhalo/proto/cad/p1/review/. Their findings, as returned:

${JSON.stringify(reviews.map(r => ({ summary: r.summary, report_file: r.report_file, findings: r.findings })), null, 1).slice(0, 70000)}

YOUR JOB: close the package.
1. Take every finding in turn and decide with evidence whether it is right (measure it yourself). If it is, correct it in the package: params first, then the part, then INTERFACES.md if an interface moves (and say so in /home/user/panhalo/proto/pcb/board_interfaces.md if a board is affected), then the drawing and the order sheet. If it is not, say why with your number. Blockers and majors must each end as corrected or as refuted with numbers. Do not weaken a rule of the brief to make a finding go away; if a finding shows that a design definition itself is wrong, say exactly what must change in it.
2. Swap in any board model that has been released since integration (/home/user/panhalo/proto/pcb/for_cad/).
3. Re-run every check until the package is clean, re-export every STEP, drawing, order sheet and picture that changed, and look at the pictures.
4. Write /home/user/panhalo/proto/cad/p1/REVIEW.md: one row per finding (what, where, verdict, what changed), what could not be fixed, the list of things only a real part can prove, and the final numbers: height from the seat plane to the head top (nominal, worst case), mass, part and screw counts, flow areas against CAD V4.

RETURN: summary (plain words: how many findings, how many corrected, how many refuted, what stays open); files_written; key_results (the final numbers); changes_to_design_definition; open_items; issues_for_lead.

${QUALITY}`
const fin = await agent(correctPrompt, { label: 'cad:correct', phase: 'Correct', schema: RESULT_SCHEMA })
return { skel, lid, puck, integ, reviews, final: fin }
