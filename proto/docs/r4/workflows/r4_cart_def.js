export const meta = {
  name: 'r4-cartridge-definition',
  description: 'P1 r4: the filter cartridge definition from the lead\'s baseline (design; making, use, cleaning and product version), then its reviews and closing revision',
  phases: [
    { title: 'Design', detail: 'the cartridge\'s design; making, use, cleaning, product version' },
    { title: 'Lens reviews', detail: 'three independent reviews', model: 'opus' },
    { title: 'Close', detail: 'closing revision' },
  ],
}

const PRE = `You are an engineer on a hardware project: prototype P1 of a glass pan lid with a battery fume extractor on top (redesign round r4). The repository is /home/user/PanHalo (git, branch main). Other engineers work in the same working tree at the same time.

READ FIRST, in this order and no more than this: HANDOFF.md (section 1 is the founder's notes word for word: they are the job; section 4 is how to work); proto/PROTO_BRIEF.md sections 10.15, 10.16, 10.23 and 10.24 (the lead engineer's rulings for this round; they are binding); proto/docs/r4/R4_cartridge_baseline.md (the lead's baseline design for the cartridge: your starting point); proto/docs/r4/LEAD_NOTES.md section C points 3 and 4; then the files your task names. Do not read whole large files: open the sections named, and use grep for the rest.

HOW TO WORK ON THIS JOB (important: an earlier engineer on it spent half an hour thinking without writing a line)
- Work in small written steps. Within ten minutes of starting, write your file's skeleton with the baseline's numbers in it and commit it. Then take one topic at a time: think briefly, write the decision with its numbers into the file, test it with a short script or a calculation, correct, commit; then the next. Do not try to settle everything in your head before you write. If a question is hard, write the two options down with numbers and let a script or a calculation decide.
- Start from the baseline. Change it only where a calculation or a measurement shows that it must change, and say why in one line.

RULES
- Write for the founder (a mechanical-engineering student): plain words, short sentences, numbers with units (SI). Mark estimates "(est.)" and anything nobody has confirmed "UNCONFIRMED". Say what you checked and how.
- Never write AI model names or AI tool names into project files. No web searches (the project's search allowance is used up): work from the repository's research files (proto/research/R12_food_safe_filter.md and R12_products.csv, R5_hot_filter_and_fan.md, R1_jlc_processes.md) and from calculation.
- Verify, do not assume: measure on the model (python3 with CadQuery 2.8; "cd proto/cad/p1 && python3 -c 'import assembly; parts, D, _ = assembly.build(verbose=False, only=[\\"lid_glass\\", \\"lid_hub_nut\\", \\"lid_cartridge\\", \\"lid_basket\\"])'" builds the lower lid's core in about 40 s; each part is a lib.Part with .pn, .name, .shape; proto/cad/p1/review/r4_tools.py has picture helpers).
- Do NOT edit the model modules (proto/cad/p1/*.py), the guides or the order files: a model engineer follows the definition next, after three reviewers and a closing revision. The files proto/docs/r4/R4_rim.md and proto/docs/r4/lid/rim_* and r4_lid_lib.py belong to another job: do not touch them.
- Commit after every finished section and at least every 15 minutes: "git add <your files>" (never "git add -A" or "git add ."), "git commit -m '<what; say unfinished if it is>'", then "git push origin main". If git says index.lock exists, wait a few seconds and retry. Never rebase, reset, stash, amend, switch branch or touch other people's uncommitted files. If the push is refused, leave it: the lead pushes.
- Append one line to proto/docs/r4/AGENT_LOG.md when you start, at each commit and when you finish:  echo "- $(date -u +%H:%M) <your job name>: <what is done, what is next>" >> proto/docs/r4/AGENT_LOG.md   and include that file in your commits.
- Your final message is read by the lead engineer: 150 to 300 words, facts only: what you delivered (file paths), the decisions with their key numbers, where you changed the baseline and why, what is unconfirmed, and what the lead must rule on.

`

const DESIGN = `YOUR JOB (name: D-cart design): write the design definition of the replacement filter cartridge: proto/docs/r4/R4_cartridge.md. Your scripts and sketches go under proto/docs/r4/lid/ with names beginning "cart_". Another engineer writes, at the same time, how the cartridge is made, changed and cleaned and what the product version is (proto/docs/r4/R4_cartridge_use.md): you give the part, they give the procedures.

Read as needed: proto/docs/P1_r2_lid_group.md sections 4.5 (cap), 4.7 (frame), 4.8 (basket), 6 (flow areas), 8 (temperatures), by grep for their headings; proto/cad/p1/lid_cartridge.py and lid_basket.py (only the functions you need: the cap's profile, the frame, the carbon plug, the basket's ledge and bead) and the lid rows of proto/cad/p1/params.py they use; proto/cad/p1/PARTS_LID.md sections on M-C01, M-C04, M-K01, BP-05, BP-06; proto/research/R12_food_safe_filter.md sections 1.4 (folding at 3 mm pitch), 3 (carbon), 6 (recommendation, pressure loss, temperatures); proto/research/R1_jlc_processes.md section 6.1 (MJF rules).

Sections to write, in this order, each with its numbers and its check:
1. In plain words (write it last, but leave the heading first).
2. The cartridge frame M-C10 as one printed part: ring, comb or pleat ribs, three spokes, cup with its floor grid and its snap-in top grid: every element as (r, z) points or sizes, wall thicknesses against the MJF rules, mass. A CadQuery mock-up script builds it against the r3 cap, nut, basket and glass (import the r3 modules) and prints every clearance and overlap; a section picture; look at it.
3. What sets the cartridge's height and what holds it: on the basket's ledge, against the cap; with the basket off and the lid turned over it must stay in by its bands' grip yet lift out with two fingers on the spokes (forces, est.).
4. Seals: the outer band against the skirt bore and the cup's seal in the chimney: sizes, squeeze over the print's tolerance (+-0.3 in a machined bore), the force to push the cartridge home and to pull it, the leak path lengths. No sealant at a change.
5. One way only, and "cannot be left out unnoticed" (brief 10.16 item 4): the key, and the interlock or tell-tale with the cap and the basket as they are or with the smallest change to the basket; say exactly what the cook sees or feels without a cartridge.
6. The pleat pack in the ring: pleat count, pitch, depth, the potting ring, the media strip (first build and product grade, brief 10.24), area; the carbon in the cup: the discs, the scrims, grams of carbon (first build pad discs and the honeycomb disc).
7. Flow and pressure: every flow area the cartridge touches against lid definition section 6 (the plenum entry with the spokes: the lead accepts up to 4 % less there), and the pressure loss of pack plus carbon at Low 4.0, Medium 5.1 and High 7.2 L/s with both media grades against the r3 basis (R12 section 6.3 has the pack model: recompute it).
8. Temperatures and materials: the frame's material against 87 to 104 C fumes (MJF PA12: what it can take, creep of the spokes and the snap grid), thermal growth of the printed ring in the aluminium skirt between 20 and 104 C (does it jam or loosen: numbers), the bands.
9. What changes on the cap M-C01, the basket M-K01 and any other part: face by face, or "nothing". Parts deleted (the aluminium frame M-C04, the wrap G8, the plug's sealant dabs) and new.
10. Closing sections: (1) parts new / changed / deleted with part numbers (new numbers from M-C10); (2) the parameter block for proto/cad/p1/params_r4_lid.py (a python dict literal, every value with a comment); (3) the checks the model must pass (rows: what is measured, limit); (4) changed assembly steps; (5) risks and UNCONFIRMED; (6) requests to the other definition (making and use); (7) questions for the lead, each with your recommendation.
Aim to finish in about 45 minutes.`

const USE = `YOUR JOB (name: D-cart making and use): write proto/docs/r4/R4_cartridge_use.md: how the replacement filter cartridge is made by the founder, how the cook changes it, how long it lasts, how every dirty part of the lid is cleaned, and what the product's cartridge would be and cost. Another engineer writes the cartridge's design at the same time (proto/docs/r4/R4_cartridge.md, from the same baseline): take the part as the baseline describes it (a printed "top hat": ring with the pleat pack, three spokes, a cup with the carbon) and do not wait for final dimensions; where you need a size that only the design will fix, write "(from the design)" and list it under "Requests to the other definition".

Read as needed: proto/research/R12_food_safe_filter.md in full (it is the basis: media, carbon, food-safety frame, how production cartridges are made and what they cost, the recommendation, life) and R12_products.csv; proto/order/PURCHASE_LIST.md lines 18 to 21 (to be completed from your file); proto/docs/P1_r2_lid_group.md section 11.2 (the r3 assembly steps of the lower lid, by grep) and proto/guide/ASSEMBLY.md (the r3 steps that make the pleat pack and fit the carbon: grep "pleat", "press", "carbon"); proto/cad/p1/PARTS_LID.md for the pleating press M-X02 and the cutting guide M-X01 (grep); proto/cad/p1/PARTS_PUCK.md for the inlet guard, sleeve and fan wheel (what the fumes reach after the filter); brief 10.8 item 2 and 10.9 (what the cook may take apart, hand wash only for anodised aluminium).

Sections to write, in this order:
1. In plain words (write it last, but leave the heading first).
2. What the cartridge is and why it is safe beside food: the materials one by one (frame, media, carbon, scrim, bands, sealant) with what the maker states and what is only expected; what "food-safe" honestly means here (R12 section 4); no glass fibre anywhere, and the lighter test for the first-build media.
3. Making one cartridge, step by step for a student at a kitchen table: tools (scissors, knife, ruler, the pleating press M-X02 and the cutting guide from the order, a tube of DOWSIL 748), cutting the media strip (150 x 940 mm from the furnace filter: the cutting plan from one 16 x 25 x 1 in filter), the oven check (110 C, one hour, what to look for), folding 46 pleats at 3 mm pitch on the press, setting the pack into the ring and potting its edge (bead size, how to keep sealant off the pleats, cure time before use: the sealant's data), cutting and stacking the carbon discs between two scrim discs and closing the cup, the bands; a check of the finished cartridge (hold it to a lamp: no gap at the edge; shake: nothing loose; weigh if a kitchen scale is at hand); time per cartridge; what three cartridges need in material (for the order and the purchase list: exact lines with quantities).
4. Changing the cartridge: the cook's steps with bare hands (basket off, cartridge out by two spokes, new one in the one way it goes, basket on), what tells them it is seated, what to do with the old one (household waste; do not wash and reuse the pleat pack), and how often: life in fan hours (brief 10.24: 20 h first value; give the reasoning from R12: grease load of the pack, carbon capacity, what shortens it), the signs before the counter says so (smell passing, fan sounding strained).
5. The firmware rule, exactly: what is counted (fan-on time, weighted by speed or not: decide and say why), at how many hours the light shows "change filter" and how (the light's pattern is the head definition's: say what you need from it), how the counter is reset after a change, what happens if the cook ignores it.
6. Cleaning (brief 10.16 item 6): one table row for EVERY part that gets dirty: the basket with its bonded mesh, the glass dome inside and out, the rim with its pan silicone, the nut's and cap's faces under the glass, the nozzle ring, the cartridge's outside (not washable: say so), the hub's top and lock features, the drum's inlet gap, guard and sleeve, the fan wheel, the drum's inside and exhaust seam, the head's outside: what it gets dirty with, how it comes off without tools (or that it stays on), dishwasher / hand wash / wipe only (anodised aluminium: not in a dishwasher, why; glass with its rim: say; printed nylon: say), what must stay dry (the upper lid: electronics), how often. Then the routine after each cook (two minutes) and the deeper clean (monthly). Name every place that CANNOT be reached for cleaning as a finding for the design.
7. The product's cartridge: what a factory-made one would be (frame material and why, how the pack is fixed and sealed, the media and carbon, seals moulded on, a pull tab, packaging), its estimated cost at 1,000 and 10,000 units and a sensible retail price for a pack of three (est., from R12 section 5), and what P1 must measure before that design is fixed.
8. Closing sections: (1) the purchase-list lines this needs, exact, with quantities for three cartridges; (2) changed assembly and use steps for the guides; (3) the firmware rule in one table; (4) risks and UNCONFIRMED; (5) requests to the other definition (design); (6) questions for the lead, each with your recommendation.
Aim to finish in about 40 minutes.`

phase('Design')
const [design, use] = await parallel([
  () => agent(PRE + DESIGN, { label: 'D-cart design', phase: 'Design', effort: 'xhigh' }),
  () => agent(PRE + USE, { label: 'D-cart making and use', phase: 'Design', model: 'opus', effort: 'xhigh' }),
])
log('cartridge definitions written; reviews and closing revision next')
const closed = await workflow({ scriptPath: '/home/user/PanHalo/proto/docs/r4/workflows/r4_close.js' }, { flow: 'cart' })
return { design, use, closed }
