export const meta = {
  name: 'panhalo-p1-lid-check',
  description: 'Independent check of the P1 lower-lid design definition (glass dome, rim, hub, nut, cartridge, basket) before it is modelled: recomputation and manufacture; use, heat and failure modes; web confirmation of JLC capabilities and bought parts',
  phases: [
    { title: 'Check', detail: 'two independent checkers and one web researcher, in parallel' },
  ],
}

const QUALITY = `WORK QUALITY: you are running on a model chosen so this job can be done thoroughly. Any remark you may see about saving budget applies to the coordinating session only. It does NOT mean you should shorten, skip or economise your own work. Do the whole job, and verify your own results before you report them. The founder will order these parts with long lead times (the glass dome takes 3 to 6 weeks) and needs them to fit and work the first time: an unchecked dimension is a failed order.
RULES: never write AI model names into files. SI units (pan sizes in inches). Mark every estimate and every unconfirmed fact. Write for the founder (a mechanical-engineering student): plain words first. You are a CHECKER: do not edit the author's files (P1_r2_lid_group.md, P1_r2_lid_checks.py, P1_r2_lid_figs.py, P1_glass_dome_RFQ.md, the figures); write only your own files under /home/user/panhalo/proto/docs/review/ (or /home/user/panhalo/proto/research/ for the researcher). Read anything under /home/user/panhalo. THIS MACHINE HAS RESTARTED WITHOUT WARNING DURING LONG JOBS: keep a short work log next to your report (same name with _WORKLOG.md), save to disk early and often; if your output files already exist when you start, read them and continue instead of starting again. Keep CPU and memory use modest (other jobs run beside you). Never put the company's name, the founder's name or a description of the product into a web search: search for parts and facts only.`

const CONTEXT = `CONTEXT. PanHalo is a fume-capturing pan lid: a glass dome that sits on a 10 to 12.5 inch pan, with a fan, filter and battery in a low "puck" (drum, neck, grip head) at the centre. Prototype P1 is being designed so that every custom part can be ordered from JLC (JLCCNC machining and sheet metal, JLC3DP printing, JLCPCB boards) or bought, and assembled by the founder with screws, snaps and plugs. The design is split in two definitions: the LOWER LID (this job) and the upper lid (drum, motor, neck, head, boards), which another engineer is finishing right now.

READ FIRST, IN FULL:
- /home/user/panhalo/proto/PROTO_BRIEF.md (binding; section 10 is the newest ruling and wins; inside it 10.7 wins over 10.2 to 10.5). Height limit: 133.0 mm from the pan-rim seat plane to the top of the grip head, target 128.
- /home/user/panhalo/proto/docs/P1_r2_lid_group.md: THE DOCUMENT UNDER CHECK. With it: P1_r2_lid_checks.py (the author's own check script; run it, but do not take its numbers as true), P1_r2_lid_numbers.json, P1_r2_lid_figs.py, P1_r2_lid_WORKLOG.md, P1_glass_dome_RFQ.md, and the figures /home/user/panhalo/proto/docs/fig/P1_r2_lid_section.svg, P1_r2_rim_detail.svg, P1_r2_hub_nozzle_detail.svg, P1_M-D01_glass_dome.svg and .pdf. To LOOK at an SVG, render it to PNG with the installed Chromium (node, require('playwright'), chromium.launch(), page.setContent with the svg text, element screenshot) and open the PNG.
- Sources it builds on: /home/user/panhalo/proto/research/R1_jlc_processes.md (JLC processes and design rules), R2_bought_parts.md with bought_parts.csv, R4_dome_sources.md and R4_dome_calc.py (glass: factories, tolerances, strength, rules), R5_hot_filter_and_fan.md; /home/user/panhalo/cad/PARAMS_v4.md and /home/user/panhalo/cad/out_v4/checks.txt (the reviewed production model CAD V4 and its flow areas); /home/user/panhalo/proto/cad/p1/DESIGN_NOTES.md (the machined basket, cited as [DN]); /home/user/panhalo/analysis/cfd/gas/gas_exterior.md (temperatures round the lid on a gas hob).
- The upper lid, as far as it exists: /home/user/panhalo/proto/docs/P1_architecture_r2.md may be unfinished or absent; /home/user/panhalo/proto/docs/P1_r2_arch_WORKLOG.md and P1_r2_checks.py show its locked decisions (neck dia 56, drum hooks, Hall and probe boards, load path). Use them for the interface only, and say what you could not check.
- If present: /home/user/panhalo/analysis/cfd/gas/gas_interior.md and /home/user/panhalo/proto/docs/P1_gas_thermal.md (temperatures inside the dome on gas; they may not exist yet).

THE LEAD'S PROVISIONAL RULINGS on the author's seven decisions (challenge any of them with evidence):
1. Mass: accept that a glass-and-aluminium P1 is over the 1,300 g target; ask factories for 3.0 or 3.2 mm glass first; take a saving only where it costs no function and no risk.
2. Glass drawing stays 68.3 +/-2.0; the head is held at the 128 mm target; the seat gasket is chosen per measured dome.
3. Cartridge on the nut and a floating nozzle ring: accepted IF this check finds the float, the springs and the bayonet sound.
4. Nozzle ring in PEEK if JLCCNC stocks it, one acetal ring as the induction spare.
5. Machined seat ring, not the sheet stack; web thickness to be confirmed by this check.
6. No holes in the glass other than the centre hole.
7. Drum side (foot height, Hall position, hooks, probe place): to be settled with the upper-lid definition.`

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
    answers_to_lead: { type: 'array', items: { type: 'string' } },
    opinion_on_rulings: { type: 'array', items: { type: 'string' } },
    could_not_check: { type: 'array', items: { type: 'string' } },
  },
  required: ['summary', 'report_file', 'findings', 'checked_and_right', 'answers_to_lead', 'opinion_on_rulings', 'could_not_check'],
}

const RESULT_SCHEMA = {
  type: 'object',
  properties: {
    summary: { type: 'string' },
    files_written: { type: 'array', items: { type: 'string' } },
    confirmed: { type: 'array', items: { type: 'string' } },
    contradicted: { type: 'array', items: { type: 'string' } },
    not_found: { type: 'array', items: { type: 'string' } },
    issues_for_lead: { type: 'array', items: { type: 'string' } },
  },
  required: ['summary', 'files_written', 'confirmed', 'contradicted', 'not_found', 'issues_for_lead'],
}

const checkA = `${CONTEXT}

YOUR JOB (checker A: geometry, tolerances, mechanics, manufacture). Report: /home/user/panhalo/proto/docs/review/P1_r2_lid_check_A.md, with your own recomputation script /home/user/panhalo/proto/docs/review/P1_r2_lid_check_A.py and its printed output saved beside it.

PART 1. Recompute, independently. Write your own script from the document's stated geometry (do not import or copy the author's script; compare your numbers with theirs only afterwards and list every difference over 1 % or 0.05 mm):
a. The dome: the sphere, the heights and slopes in the drawing's table, the edge points for an edge ground square to the glass, the full cap height, the mass at 3.0, 3.2, 4.0 and 4.2 mm, the hole-to-diameter ratio.
b. Every z and r of the rim stack and of the hub and nut stack, at nominal and at each end of the glass tolerances the brief allows (thickness 3.0 to 4.2, height +/-2, diameter +/-1, hole 1 off centre, edge not flat by +/-0.5), singly and in the worst combinations: seat plane, lid height with a head top at z 55.0, food room under the dish, thread engagement, clearances that must never close (collar to flange, posts to cap, spokes and bayonet ring to the hub, chimney top to the drum's guard at z 9.5).
c. The edge tube in its gland: draw the real cross-section (glass outer face and edge face, wall, top ring, seat gasket) and compute the free area of the gland against the tube's section at nominal and at every tolerance end. A squeeze quoted as a percentage of the diameter is not enough: is there room for the rubber, where does it bear, what force closes the top ring, what the 12 screws must pull, and at which glass the ring no longer closes or the tube no longer touches.
d. The nozzle: the 2.00 mm gap and its tolerance; the floating ring's travel against the worst-case and statistical stack; the pads' force from first principles (a tube pad squeezed across its diameter) with honest bounds; the leak past the ring's bore; whether the ring can cock or jam on its land (clearance, length-to-diameter ratio, thermal growth of PEEK and of acetal against the aluminium land, hot and cold).
e. The bayonet: pin, slot, detent and entry geometry, clearances, the cartridge's axial play, what holds it locked, the loads on the three pins.
f. Every flow area of section 6 against /home/user/panhalo/cad/out_v4/checks.txt.
g. The magnets' field at the Hall element (axial cylinder formula, with the temperature coefficient) at the positions given and at the positions the author asks for.
h. Masses, part by part (density times your own volume estimate from the profiles).
i. Strength and stiffness: the brim under a one-hand lift; the top ring between screws; the ring section's stiffness in twist AND in out-of-plane waviness; the M3 threads in 6061; the thread M87.6 x 1.5 (stripping load, engagement); the hub's well hanging on six 1.0 mm ribs; the 1.2 mm cone wall of the cap under the pads; the pins.
j. Heat growth, hot and cold: the aluminium rim against the glass edge (induction and gas values of section 8); the aluminium hub and nut in the glass hole (radial clearance 1.0); PEEK or acetal ring on the aluminium land; the cord's squeeze; the frame's band.

PART 2. Manufacture at JLC, part by part (seat ring, top ring, hub, clamp nut, cap with chimney, nozzle rings, frame, basket, mesh retainer, templates, spanners, dome gauge): tool access for every feature, the number of set-ups, thin walls (the 1.0 mm web over dia 329, the 1.2 x 8.5 wall, the 1.2 cone wall spanning 26 mm, the 1.5 chimney, the 0.4 lip edge), undercuts (does a dia 6 x 1.6 keyseat cutter reach the L-slots inside that bore, with what shank?), the large fine thread and its allowance for anodising (compute the pitch-diameter change for anodising of 5, 10 and 25 micrometres per surface; is 0.10 right; should the threads be left bare), the +/-0.05 callouts at these sizes, radial dia 2 H7 holes through a 1.5 mm wall, stock sizes and waste, turning diameters. For each part: what would make JLC's reviewer reject it or ask a question, the answer to prepare, and the list of drawing callouts that must be on its PDF drawing. Use R1 for JLC's rules and mark what R1 only has from memory.

PART 3. The dome drawing and the request for quotes, as papers that go to a glass factory. Render the drawing and look at it (the lead saw two notes overlapping near the hole). Is every needed dimension there, unambiguous, and equal to the design's number? Is the profile tolerance realistic for a pressed and tempered lid, would a lid factory understand the datum, what will they ask back? Does the request for quotes ask everything that the JLC order of the lower lid depends on? Which of our machined parts depend on the sphere's radius and would have to be re-cut if the factory offers its own mould (list them and the dimensions that change)? Write the corrected wording in your report.

PART 4. The lead's questions. Answer each with numbers and one recommendation:
Q1. The three bayonet ears are dia 2 m6 dowel pins in H7 holes through a 1.5 mm aluminium wall, held by a retaining compound that is near its rating on gas. What is that fit (range of clearance or interference)? What holds a pin if the compound fails? Compare ears that need no adhesive and cannot come out (an interference class, a knurled or grooved pin, a slotted spring pin in a plain drilled hole, a headed pin or rivet put in from inside, a screw from inside, ears machined on the chimney) and recommend one that JLC or the founder can do without special tools.
Q2. The three magnets (dia 3.18 x 1.59) sit in pockets open at the top, under the fan's rotor (a steel motor bell and a spinning wheel a few millimetres above), held by the same compound. Estimate the pull of nearby steel on a loose magnet against its weight, and say whether a loose magnet can leave its pocket in use, in washing or in handling. Propose a captive design that needs no adhesive, with tool access checked (for example a pocket closed at the top and loaded from below or from the side and trapped by the carbon plug; a staked rim; a retaining ring).
Q3. The seat ring's 1.0 mm web over dia 329, machined from 12 mm plate: expected distortion after machining, whether JLC will accept it, and what the lid does on a pan if the ring is 0.5 mm out of flat (the lid presses on the pan with its own weight only, about 14 N). Recommend the web thickness (1.0, 1.2 or 1.5) and the flatness callout, with the mass each costs.
Q4. The glass rests on its lower inner corner (a line) on a 1.6 mm silicone sheet. Contact pressure and edge stress under the tube's force plus the weight, under a hard set-down on a pan (take 1.45 kg dropped 20 mm, slowed by the two silicone layers), and under a one-hand lift at the brim. Is a flat land right, or should the land be cut to the slope of the edge face so that the face bears? What do lid makers do?
Q5. Can the dome leave the rim in any single-fault case (tube missing, softened or shrunk; one screw out; smallest glass; dome pushed sideways)? The top ring's inner edge overlaps the glass's outer corner by 0.9 mm at nominal.
Q6. The clamp nut is tightened by a quarter turn on soft gaskets, with no hard stop and no lock. Two bayonets put torque into this joint: the cartridge's (straight into the nut, which carries the bayonet ring) and the drum's (into the hub). Work out, for a right-hand thread, which way each unlocking and each locking turn acts on the nut relative to the hub; the torque needed to turn the nut after tightening (from the gasket friction radii and the thread) fresh and after the silicone has relaxed with heat; and the torque a hand can put in through a dia 147 basket or a dia 123 drum when a bayonet sticks or is turned the wrong way against its stop. If a hand can loosen the nut, design the cure and check it fits the geometry. Candidates the lead sees: a positive lock between nut and hub; three jacking set screws in the nut's spokes against the hub's sleeve end; a bead of the food-grade RTV on the thread; choosing the thread's hand and the bayonets' directions so that unlocking tightens; a painted witness mark. The requirement: no torque a hand can apply through the drum or the cartridge may loosen the nut, at any glass thickness, hot or cold, and the founder must still be able to take it apart.
Q7. The silicone spring elements work squeezed and hot for the life of the prototype: the edge tube (29 % across its diameter, up to about 137 C on gas), the six nozzle pads (33 %), the basket cord, the gaskets under the hub and nut. Using typical compression-set data for silicone, what force is left after 100 hours hot, and does each joint still work (glass held and centred, nozzle ring pressed on the glass, basket held, nut tight)?
Q8. Anodised aluminium on anodised aluminium: where does it slide or bear (thread, chimney in the well, frame in the skirt, basket on the cap), does the coating thickness fit the stated fits (0.1 to 0.2 per side), and is there any place where two aluminium parts can seize hot?

RETURN (through the structured output): summary; report_file; findings (each with severity blocker, major or minor, the part or place, what is wrong, the evidence in numbers, and a concrete fix the author can apply); checked_and_right (what you recomputed and found correct, with your number); answers_to_lead (Q1 to Q8, one entry each); opinion_on_rulings (on the lead's seven provisional rulings); could_not_check.

${QUALITY}`

const checkB = `${CONTEXT}

YOUR JOB (checker B: building it, using it, heat, safety, what happens when something goes wrong). Report: /home/user/panhalo/proto/docs/review/P1_r2_lid_check_B.md.

PART 1. Build it in your head, as the founder will, step by step (section 11 of the document), with only the tools it lists. For every step: can it be done as written; can it be done wrong (order, orientation, a part left out, the wrong side up) and would the mistake be noticed before power-on; does it need a third hand, a tool, a material or a skill that is not listed; is the check at the end of the step measurable with the listed tools, and is its pass band right. Look hard at: cutting the wide 2 mm silicone ring (dia 248 / 327) and the gaskets with a knife along laser-cut templates (what accuracy results, and is it enough); bonding the ring with RTV and the cure times; setting the glass into the rim and tightening twelve screws on a rubber tube; tightening the hub nut on glass by a quarter turn with two spanners (can the founder crack the glass, or leave it loose); pressing three dia 2 pins into a thin wall with pliers; magnets and their poles; the six pads and the snap-on nozzle ring; the pleat pack and its potting; the carbon plug; the basket's click. Then the cook's side: taking the cartridge and basket out for washing and putting them back (forces, grip, hot parts, which way to turn, what tells them it is locked), and every way it can be put back wrongly (cartridge not locked, nozzle ring left off, pads missing, frame upside down, basket without its mesh, cartridge 120 degrees round): is each one prevented by a key, detected by a sensor, or silent? A silent fault that changes the air path must be listed as a finding.

PART 2. A failure table for every part and joint of the lower lid. Single faults to cover at least: an ear pin works loose; a magnet comes unstuck (it sits under the fan's rotor); a pad or the cord is lost or hardens; the edge tube's joint opens; the pan silicone lets go at the hot outer edge; a rim screw backs out; the hub nut loosens with heat cycles, with fan vibration, or because a hand twists the drum or the cartridge against it; the glass breaks (tempered glass dices: what stays up, what falls into the pan, where the hub, drum and battery end up); the seat ring arrives warped; grease or burnt oil glues the nozzle ring or the bayonet; the carbon swells; water stays after washing (the rim's gland, the pad pockets, the cord groove, under the nut's lip, in the thread: where does it sit and where does it go when the lid heats up); corrosion (anodised 6061 with stainless screws and pins, salt water, heat); a dishwasher (alkaline detergent on anodised aluminium); a drop onto a tiled floor from counter height. For each: the effect, how the cook or the founder would notice, how bad, and the change to the design or to the instructions that removes or reduces it.

PART 3. Food and people. List every material that is above the food or touches a pan, with its temperature in use (induction, and gas at a medium flame from /home/user/panhalo/analysis/cfd/gas/gas_exterior.md and the interior study if it exists) against its rating, and say for each whether it is a food-contact grade, whether it can drip or shed into the pan, and whether it can smell (RTV, retaining compound, anodising dye, PEEK, acetal, the silicone grades, the potting compound, carbon). Touch temperatures: what does the cook's hand meet on the aluminium rim, the top ring and its screws, on induction and on gas (the production design had a silicone-covered rim; this one is bare metal out to dia 329)? Give the numbers and the instruction the founder needs (where to hold, what gloves, how long to wait).

PART 4. The binding brief and its rulings. List every ruling in /home/user/panhalo/proto/PROTO_BRIEF.md that concerns the lower lid (all sections) and mark each: met, knowingly departed from (and the document says so), or missed. In particular: the rim must seal pans of 10 to 12.5 inches (check the contact radii against real pan rims: flared and rolled rims, pouring lips, rivets, helper handles; does anything hard come below the seat plane or foul a handle; the two edge lips stop 1.0 mm above the seat plane: is that enough when the 2 mm silicone is pressed); the basket must not reach food above the pan rim (food room); washable parts come out without tools; nothing can be assembled the wrong way round; screws, snaps and plugs only; the look (flush, even, nothing stray: say honestly what the bare screws, the tube and the wide brim will look like).

PART 5. The interface upward (section 10 of the document) against the upper-lid work as far as it exists: lugs and hooks and the load on them now that the lower lid weighs 1.2 to 1.35 kg, the hub top, the annulus, the seal on the well rim, the chimney top against the guard for 3.0 and for 4.2 mm glass, the magnets against the Hall board's place, the intake-air probe's place, the drum foot. List each mismatch.

PART 6. The founder's papers. Read the request for quotes as the founder would send it and as a factory's sales clerk would read it: can it be sent today, is anything missing or confusing, is "what to do with the answers" complete? Which JLC parts must NOT be ordered before a factory has confirmed the dome's shape in writing (say it as a gate), and which can go ahead? Is the arrival check of the glass (section 11.1) something a student can do with calipers, a rule and the laser-cut gauge, and does the rule for choosing the seat gasket work at the ends of the tolerances?

RETURN (through the structured output): summary; report_file; findings (each with severity blocker, major or minor, the part or place, what is wrong, the evidence, and a concrete fix the author can apply); checked_and_right; answers_to_lead (use this for the six most important things the lead must decide or tell the founder); opinion_on_rulings (on the lead's seven provisional rulings); could_not_check.

${QUALITY}`

const research = `${CONTEXT}

YOUR JOB (researcher R9: confirm by web search what the lower-lid definition could not). The document's section 12.3 lists what nobody has checked. WebSearch is available (load it with ToolSearch if it is not in your tool list). Opening general web pages may be blocked from this machine: try, say plainly what you could open and what you only saw as a search-result snippet, and never guess a part number, a price or a rating. Read R1, R2 and R4 first and do not repeat them: add confirmations, corrections and listings. Write /home/user/panhalo/proto/research/R9_lid_parts_and_jlc.md, with /home/user/panhalo/proto/research/R9_parts.csv (one row per bought part: number, description, exact size, rating, seller, listing name or part number, price seen, date, what is confirmed) and /home/user/panhalo/proto/research/R9_search_log.txt (every query and what it gave). Tag every fact [web: page title or address as seen] or [memory, check].

1. JLCCNC machining, as far as it can be confirmed: the plastics offered (is PEEK stocked? acetal copolymer? in what bar or plate sizes), aluminium 6061 and stainless 304; finishes for aluminium (anodising: kinds, colours, coating thickness; bead blasting; whether threads and fits are anodised or can be masked; hard anodising); tolerance classes and what a drawing must carry; minimum wall; the largest part for milling and the largest diameter for turning; undercuts and T-slot or keyseat features; milled threads of a non-standard size such as M87.6 x 1.5 called out on a drawing; 4-axis work (radial holes in a tube); inspection reports; how a PDF drawing is attached. JLCCNC sheet metal: materials and thicknesses in 5052 and 304, laser tolerance, countersinks. Anything on how JLC reviews thin floors or walls.
2. A purchasable listing for each bought part of the lower lid, Amazon first, otherwise an industrial supplier (McMaster-Carr, Grainger, RS, DigiKey, MSC), with the exact size and the temperature rating as the seller states it:
   - silicone tubing 4 mm bore x 6 mm outside diameter, food grade, rated 200 C or more, hardness if stated (BP-43); and 2 mm bore x 3 mm outside (BP-44);
   - silicone sheet 1/32 inch (0.8 mm), 12 x 12 inch, FDA grade (BP-45); 1/16 inch, 12 x 12 inch (BP-08); 2 mm, at least 350 x 350 mm, rated 230 C, and any food-grade sheet rated 260 C (BP-07);
   - silicone O-ring cord 2.0 mm and 4.0 mm (BP-46);
   - stainless dowel pins dia 2 x 3 or 2 x 4 mm, ISO 2338 m6 (BP-47), and the alternatives: stainless slotted spring pins dia 2 x 4 (ISO 8752), stainless grooved pins, M2 screws with a low head;
   - a bonding or retaining compound that holds stainless and magnets in aluminium at 180 to 250 C (BP-49): the Loctite 648 class with its real temperature rating, and a two-part high-temperature epoxy sold on Amazon, with each maker's stated temperature limit and any food-contact statement;
   - disc magnets about dia 3.18 x 1.59 mm (1/8 x 1/16 inch) in a grade rated 150 C (SH) and in a hotter grade (UH or EH, 180 to 200 C) or samarium-cobalt of the same size;
   - M3 x 10 countersunk socket screws in A2 stainless (ISO 10642 / DIN 7991); M3 and M4 stainless set screws, flat or brass-tipped;
   - the food-grade one-part silicone adhesive already chosen (RTV108) with its rating and food statement, and a silicone-safe grease for the thread;
   - for the arrival checks: linear polarising film sheets, pin gauges 1.4, 1.5, 1.6 and 2.0 mm, a feeler gauge set.
3. Tempered glass lids, only what adds to R4: evidence of lid makers selling bare glass (no band, no knob hole) and tempering a large centre hole; the usual height of "high dome" 28 cm lids and the thicknesses offered; any stated limit on hole size or dome depth; how the edge of a lid glass is ground (C-edge, flat, pencil) before a band goes on. Do not contact anyone.

RETURN (through the structured output): summary; files_written; confirmed (facts now confirmed, each with its source); contradicted (anything in the definition or in R1, R2, R4 that the web contradicts); not_found; issues_for_lead.

${QUALITY}`

async function run(prompt, opts) {
  const r = await agent(prompt, opts)
  if (r) return r
  log(`retrying ${opts.label}`)
  return await agent(prompt, { ...opts, label: opts.label + ':retry' })
}

phase('Check')
const [a, b, r9] = await parallel([
  () => run(checkA, { label: 'lid check A: geometry and manufacture', phase: 'Check', schema: FINDINGS_SCHEMA }),
  () => run(checkB, { label: 'lid check B: use, heat, failure', phase: 'Check', schema: FINDINGS_SCHEMA, model: 'opus', effort: 'xhigh' }),
  () => run(research, { label: 'R9: JLC capabilities and lid bought parts', phase: 'Check', schema: RESULT_SCHEMA, model: 'opus', effort: 'xhigh' }),
])
return { checkA: a, checkB: b, research: r9 }
